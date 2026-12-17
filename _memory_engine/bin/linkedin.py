#!/usr/bin/env python3
"""Écrit dans sources/linkedin/ les notes des posts LinkedIn relevés par Claude dans Chrome.

Usage, depuis n'importe où :
  python3 _memory_engine/bin/linkedin.py known                 identifiants importés ou ignorés, séparés par des virgules
  python3 _memory_engine/bin/linkedin.py write lot.json        écrit une note par post du lot, sans doublon
  python3 _memory_engine/bin/linkedin.py write lot.json --dry-run   montre ce qui serait écrit
  python3 _memory_engine/bin/linkedin.py drop <id> [raison]    supprime la note d'un post et l'ignore à l'avenir
  python3 _memory_engine/bin/linkedin.py tidy                  aligne `area` sur le dossier et harmonise l'ancien frontmatter (sources/linkedin/ et docs/resources/)
  python3 _memory_engine/bin/linkedin.py last                  date de la dernière collecte et jours écoulés (revue hebdomadaire)
  python3 _memory_engine/bin/linkedin.py move <Area>        range les notes de sources/linkedin/<Area>/ dans areas/<Area>/docs/resources/ (git mv)
  python3 _memory_engine/bin/linkedin.py pending               notes encore à ranger, par area
  python3 _memory_engine/bin/linkedin.py register              complète le registre depuis les notes présentes (migration, sans effet si à jour)

Le lot est une liste JSON produite par _memory_engine/bin/linkedin-browser.js, complétée par Claude :
  id       identifiant d'activité LinkedIn (chaîne de chiffres)
  url      lien du post
  date     date du post, AAAA-MM-JJ
  status   statut HTTP de la page du post (200 attendu)
  title    balise og:title de la page du post
  text     balise og:description, espaces déjà normalisés par le navigateur
  length   longueur du texte normalisé relevée dans le navigateur (garde-fou de recopie)
  area  nom exact d'un dossier de areas/, ou « Autres »

Les espaces du texte recopié sont normalisés comme dans le navigateur avant la
comparaison des longueurs : un espace double ou insécable perdu à la recopie ne bloque
plus rien. Un texte raccourci ou allongé fait toujours refuser le lot entier.

Le registre sources/linkedin/registry.md garde une ligne par post déjà vu, importé ou ignoré :
c'est lui qui empêche un réimport, que la note soit encore dans sources/linkedin/, déplacée dans
une area (docs/resources/) ou supprimée. Une ligne de registre ne s'efface jamais.

Un post sans texte, ou une page d'inscription à LinkedIn enregistrée par erreur, n'est
pas écrit : il est inscrit au registre comme ignoré et n'est plus jamais relevé. Seul un post de
statut 200 peut être ignoré : un post sans texte dont le statut n'est pas 200 (429, mur
de connexion, statut absent) est un échec réseau transitoire, et fait refuser le lot
entier, à relancer plus tard.

Une note va directement dans areas/<Area>/docs/resources/AAAA-MM-JJ-<slug>.md (area « Autres » :
sources/linkedin/Autres/, faute d'area). Un post dont l'identifiant figure au registre ou dans une
note n'est jamais réécrit. `move` et `pending` ne servent plus qu'à ranger d'anciennes notes.
"""
import json
import re
import subprocess
import sys
import unicodedata
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
LINKEDIN = ROOT / "sources" / "linkedin"
AREAS = ROOT / "areas"
REGISTRE = LINKEDIN / "registry.md"
LEGACY_IGNORES = LINKEDIN / "ignores.md"   # avant la 5.2, fusionné dans le registre par `register`
NOT_NOTES = {"README.md", "linkedin-links.md", "ignores.md", "registry.md"}
FALLBACK = "Autres"
ACTIVITY = re.compile(r"urn:li:[A-Za-z]+:(\d+)")
ID_LINE = re.compile(r"^id:\s*\"?(\d+)\"?\s*$", re.M)
REGISTRE_LINE = re.compile(r"^- (\d+) — (\d{4}-\d{2}-\d{2}) — (importé|ignoré)\b", re.M)
LEGACY_LINE = re.compile(r"^- (\d+) — (\d{4}-\d{2}-\d{2}) — (.*)$", re.M)
AREA_LINE = re.compile(r"^area:.*$", re.M)
COMMENTS = re.compile(r"\s*\|\s*\d+\s+(commentaires?|comments?)(\s+(sur|on)\s+LinkedIn)?\s*$", re.I)
COUNT_PART = re.compile(r"^\d+\s+(commentaires?|comments?)$", re.I)
SIGNUP = re.compile(r"^\s*(S[’']inscrire|Sign up|Join LinkedIn|Rejoindre LinkedIn)\b.*\|\s*LinkedIn\s*$", re.I)
TODAY = datetime.now(ZoneInfo("Europe/Paris")).strftime("%Y-%m-%d")


def normalize(text):
    """Espaces normalisés, à l'identique de `norm` dans _memory_engine/bin/linkedin-browser.js."""
    text = (text or "").replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[   \t ]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip(" \n")


def js_length(text):
    """Longueur au sens de JavaScript (unités UTF-16), comme `text.length` dans Chrome."""
    return len(text.encode("utf-16-le")) // 2


def notes():
    return [n for n in LINKEDIN.rglob("*.md") if n.name not in NOT_NOTES]


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return match.group(1) if match else ""


def ids_of(note):
    head = frontmatter(note.read_text(encoding="utf-8"))
    return set(ACTIVITY.findall(head)) | set(ID_LINE.findall(head))


def registre():
    """Lignes du registre : liste de (id, date, état)."""
    if not REGISTRE.exists():
        return []
    return REGISTRE_LINE.findall(REGISTRE.read_text(encoding="utf-8"))


def registered_ids():
    return {line[0] for line in registre()}


def legacy_ignored():
    """Lignes de l'ancien sources/linkedin/ignores.md, tant qu'il n'est pas fusionné."""
    if not LEGACY_IGNORES.exists():
        return []
    return LEGACY_LINE.findall(LEGACY_IGNORES.read_text(encoding="utf-8"))


def known_ids():
    """Identifiants du registre, des notes de sources/linkedin/ et de l'ancien ignores.md."""
    ids = registered_ids() | {line[0] for line in legacy_ignored()}
    for note in notes():
        ids |= ids_of(note)
    return ids


def register(post_id, state, detail, date=TODAY):
    """Inscrit un post au registre (état « importé » ou « ignoré »), une seule fois par état."""
    if (post_id, state) in {(i, e) for i, _, e in registre()}:
        return
    if not REGISTRE.exists():
        REGISTRE.write_text(
            "---\ntype: linkedin-registry\n---\n# Registre des posts LinkedIn\n\n"
            "Une ligne par post enregistré sur LinkedIn et déjà vu par la collecte : importé "
            "(chemin de la note à l'import) ou ignoré (raison). Un post inscrit ici n'est "
            "jamais réimporté, même si sa note a été déplacée ou supprimée. Tenu par "
            "`_memory_engine/bin/linkedin.py` : ne pas modifier à la main, ne jamais effacer une ligne.\n\n",
            encoding="utf-8")
    with REGISTRE.open("a", encoding="utf-8") as f:
        f.write(f"- {post_id} — {date} — {state} — {detail}\n")


def ignore(post_id, reason):
    register(post_id, "ignoré", reason)


def allowed_areas():
    return {d.name for d in AREAS.iterdir() if d.is_dir()} | {FALLBACK}


def author_of(og_title):
    parts = [p.strip() for p in (og_title or "").split(" | ")]
    parts = [p for p in parts if p and not COUNT_PART.match(p)]
    return parts[-1] if len(parts) >= 2 else "Inconnu"


def clean_text(text):
    return COMMENTS.sub("", normalize(text)).strip()


def title_of(text):
    first = next((line.strip() for line in text.split("\n") if line.strip()), "Sans titre")
    first = re.sub(r"\s+", " ", first)
    return first if len(first) <= 100 else first[:97].rstrip() + "…"


def slug_of(title):
    plain = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")[:50].strip("-")
    return slug or "post"


def yaml_str(value):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def note_of(post):
    text = clean_text(post["text"])
    title = title_of(text)
    author = author_of(post.get("title"))
    body = f"""---
type: linkedin-post
source: linkedin
id: "{post['id']}"
url: {post['url']}
author: {yaml_str(author)}
date: {post['date']}
saved: {TODAY}
area: {post['area']}
tags: [linkedin]
---

# {title}

**Auteur :** {author}
**Date :** {post['date']}
**Source :** {post['url']}

---

{text}
"""
    return f"{post['date']}-{slug_of(title)}.md", body


def skip_reason(post):
    """Raison de ne pas importer un post, ou None."""
    if SIGNUP.match(post.get("title") or ""):
        return "page d'inscription à LinkedIn, pas un post"
    if not clean_text(post.get("text")) or js_length(clean_text(post.get("text"))) < 40:
        return "post sans texte utile"
    return None


def write(lot_path, dry_run):
    posts = json.loads(Path(lot_path).read_text(encoding="utf-8"))
    known, areas = known_ids(), allowed_areas()
    errors, written, skipped, ignored = [], [], [], []
    for post in posts:
        if not post.get("id"):
            errors.append("post sans identifiant")
        elif post["id"] in known:
            continue
        elif skip_reason(post):
            if str(post.get("status")) != "200":
                errors.append(f"{post['id']} : sans texte avec le statut HTTP {post.get('status') or 'absent'}, "
                              "échec réseau probable, relancer la collecte plus tard")
        else:
            missing = [k for k in ("url", "date", "text", "length", "area") if not post.get(k)]
            copied = js_length(normalize(post.get("text")))
            if missing:
                errors.append(f"{post['id']} : champ manquant {', '.join(missing)}")
            elif post["area"] not in areas:
                errors.append(f"{post['id']} : area inconnu « {post['area']} »")
            elif copied != int(post["length"]):
                errors.append(f"{post['id']} : texte recopié de {copied} caractères, "
                              f"{post['length']} relevés dans le navigateur")
    if errors:
        print("Lot refusé, rien n'est écrit :", *errors, sep="\n  ")
        return 1
    for post in posts:
        if post["id"] in known:
            skipped.append(post["id"])
            continue
        reason = skip_reason(post)
        if reason:
            if not dry_run:
                ignore(post["id"], reason)
            known.add(post["id"])
            ignored.append(f"{post['id']} ({reason})")
            continue
        name, body = note_of(post)
        folder = LINKEDIN / post["area"] if post["area"] == FALLBACK else AREAS / post["area"] / "docs" / "resources"
        target = folder / name
        if target.exists():
            target = target.with_name(f"{target.stem}-{post['id'][-6:]}.md")
        if not dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(body, encoding="utf-8")
            register(post["id"], "importé", target.relative_to(ROOT).as_posix())
        known.add(post["id"])
        written.append(target.relative_to(ROOT).as_posix())
    verb = "À écrire" if dry_run else "Écrites"
    print(f"{verb} : {len(written)} · déjà présentes : {len(skipped)} · ignorées : {len(ignored)}")
    for path in written:
        print("  " + path)
    for line in ignored:
        print("  ignorée : " + line)
    return 0


def resource_notes():
    return [n for n in AREAS.glob("*/docs/resources/**/*.md")]


def drop(post_id, reason):
    removed = [n for n in notes() + resource_notes() if post_id in ids_of(n)]
    for note in removed:
        note.unlink()
        print("Supprimée : " + note.relative_to(ROOT).as_posix())
    ignore(post_id, reason)
    print(f"Ignorée à l'avenir : {post_id}")
    return 0


OLD_SOURCE = re.compile(r"^source:\s*(https?://\S+)\s*$", re.M)


def harmonize(head):
    """Ancien format (URL dans `source:`, sans `id`) vers le format courant : source, id, url."""
    m = OLD_SOURCE.search(head)
    if not m:
        return head
    url = m.group(1)
    found = ACTIVITY.findall(url)
    lines = "source: linkedin\n" + (f'id: "{found[0]}"\n' if found else "") + f"url: {url}"
    return head[:m.start()] + lines + head[m.end():]


def tidy():
    """Aligne `area` sur le dossier et harmonise l'ancien frontmatter, dans sources/linkedin/ et docs/resources/."""
    changed = 0
    for note in notes() + resource_notes():
        resources = note.parent.name == "resources" or "resources" in note.parts
        folder = note.relative_to(AREAS).parts[0] if resources else note.parent.name
        text = note.read_text(encoding="utf-8")
        head = frontmatter(text)
        if not head or note.parent == LINKEDIN or "type: linkedin-post" not in head:
            continue
        head_before, head = head, harmonize(head)
        text = text.replace(head_before, head, 1)
        if AREA_LINE.search(head):
            new_head = AREA_LINE.sub(f"area: {folder}", head, count=1)
        else:
            new_head = re.sub(r"^(tags:.*)$", f"area: {folder}\n\\1", head, count=1, flags=re.M)
            if new_head == head:
                new_head = head + f"\narea: {folder}"
        if new_head != head_before:
            note.write_text(text.replace(head, new_head, 1), encoding="utf-8")
            changed += 1
    print(f"Notes mises à jour : {changed}")
    return 0


def last():
    dates = [date for _, date, state in registre() if state == "importé"]
    for note in notes() + resource_notes():
        m = re.search(r"^saved:\s*(\d{4}-\d{2}-\d{2})\s*$", frontmatter(note.read_text(encoding="utf-8")), re.M)
        if m:
            dates.append(m.group(1))
    if not dates:
        print("Aucune collecte : lancer l'agent linkedin-collect.")
        return 0
    latest = max(dates)
    days = (datetime.strptime(TODAY, "%Y-%m-%d") - datetime.strptime(latest, "%Y-%m-%d")).days
    late = " : en retard, lancer l'agent linkedin-collect" if days > 7 else ""
    print(f"Dernière collecte : {latest}, il y a {days} jour(s){late}.")
    return 0


def backfill():
    """Migration : inscrit au registre les notes présentes et l'ancien ignores.md, puis le retire."""
    added = 0
    seen = registered_ids()
    for note in sorted(notes() + resource_notes()):
        head = frontmatter(note.read_text(encoding="utf-8"))
        saved = re.search(r"^saved:\s*(\d{4}-\d{2}-\d{2})\s*$", head, re.M)
        for post_id in sorted(ids_of(note) - seen):
            register(post_id, "importé", note.relative_to(ROOT).as_posix(), saved.group(1) if saved else TODAY)
            seen.add(post_id)
            added += 1
    for post_id, date, reason in legacy_ignored():
        if post_id not in seen:
            register(post_id, "ignoré", reason, date)
            seen.add(post_id)
            added += 1
    if LEGACY_IGNORES.exists():
        LEGACY_IGNORES.unlink()
        print("Ancien sources/linkedin/ignores.md fusionné dans le registre et retiré.")
    print(f"Lignes ajoutées au registre : {added} · posts au registre : {len(registered_ids())}")
    return 0


def move(area):
    """Range une area : sources/linkedin/<Area>/*.md vers areas/<Area>/docs/resources/, texte intact."""
    source, target_dir = LINKEDIN / area, AREAS / area / "docs" / "resources"
    if not (AREAS / area).is_dir():
        print(f"Area inconnue : {area}")
        return 1
    todo = sorted(n for n in source.glob("*.md") if n.name not in NOT_NOTES) if source.is_dir() else []
    if not todo:
        print(f"Rien à ranger dans sources/linkedin/{area}/.")
        return 0
    target_dir.mkdir(parents=True, exist_ok=True)
    in_git = subprocess.run(["git", "-C", str(ROOT), "rev-parse"], capture_output=True).returncode == 0
    for note in todo:
        target = target_dir / note.name
        if target.exists():
            ids = sorted(ids_of(note))
            target = target.with_name(f"{note.stem}-{(ids[0] if ids else 'x')[-6:]}.md")
        if in_git and subprocess.run(["git", "-C", str(ROOT), "ls-files", "--error-unmatch", str(note)],
                                     capture_output=True).returncode == 0:
            subprocess.run(["git", "-C", str(ROOT), "mv", str(note), str(target)], check=True)
        else:
            note.rename(target)
    if source.is_dir() and not any(source.iterdir()):
        source.rmdir()
    print(f"Rangées : {len(todo)} notes de sources/linkedin/{area}/ vers areas/{area}/docs/resources/")
    return tidy()


def pending():
    counts = {}
    for note in notes():
        if note.parent != LINKEDIN:
            counts[note.parent.name] = counts.get(note.parent.name, 0) + 1
    if not counts:
        print("Rien à ranger : sources/linkedin/ ne garde que le registre.")
    for area, count in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"{area} : {count} note(s) à ranger")
    return 0


def main(argv):
    if len(argv) >= 2 and argv[1] == "known":
        print(",".join(sorted(known_ids())))
        return 0
    if len(argv) >= 3 and argv[1] == "write":
        return write(argv[2], "--dry-run" in argv)
    if len(argv) >= 3 and argv[1] == "drop":
        return drop(argv[2], " ".join(argv[3:]) or "retiré par l'utilisateur")
    if len(argv) >= 2 and argv[1] == "tidy":
        return tidy()
    if len(argv) >= 2 and argv[1] == "last":
        return last()
    if len(argv) >= 3 and argv[1] == "move":
        return move(argv[2])
    if len(argv) >= 2 and argv[1] == "pending":
        return pending()
    if len(argv) >= 2 and argv[1] == "register":
        return backfill()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
