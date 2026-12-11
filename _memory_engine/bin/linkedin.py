#!/usr/bin/env python3
"""Écrit dans linkedin/ les notes des posts LinkedIn relevés par Claude dans Chrome.

Usage, depuis n'importe où :
  python3 _memory_engine/bin/linkedin.py known                 identifiants importés ou ignorés, séparés par des virgules
  python3 _memory_engine/bin/linkedin.py write lot.json        écrit une note par post du lot, sans doublon
  python3 _memory_engine/bin/linkedin.py write lot.json --dry-run   montre ce qui serait écrit
  python3 _memory_engine/bin/linkedin.py drop <id> [raison]    supprime la note d'un post et l'ignore à l'avenir
  python3 _memory_engine/bin/linkedin.py tidy                  aligne le champ `domaine` de chaque note sur son dossier
  python3 _memory_engine/bin/linkedin.py last                  date de la dernière collecte et jours écoulés (revue hebdomadaire)

Le lot est une liste JSON produite par _memory_engine/bin/linkedin-browser.js, complétée par Claude :
  id       identifiant d'activité LinkedIn (chaîne de chiffres)
  url      lien du post
  date     date du post, AAAA-MM-JJ
  status   statut HTTP de la page du post (200 attendu)
  title    balise og:title de la page du post
  text     balise og:description, espaces déjà normalisés par le navigateur
  length   longueur du texte normalisé relevée dans le navigateur (garde-fou de recopie)
  domaine  nom exact d'un dossier de domains/, ou « Autres »

Les espaces du texte recopié sont normalisés comme dans le navigateur avant la
comparaison des longueurs : un espace double ou insécable perdu à la recopie ne bloque
plus rien. Un texte raccourci ou allongé fait toujours refuser le lot entier.

Un post sans texte, ou une page d'inscription à LinkedIn enregistrée par erreur, n'est
pas écrit : il rejoint linkedin/ignores.md et n'est plus jamais relevé. Seul un post de
statut 200 peut être ignoré : un post sans texte dont le statut n'est pas 200 (429, mur
de connexion, statut absent) est un échec réseau transitoire, et fait refuser le lot
entier, à relancer plus tard.

Une note va dans linkedin/<domaine>/AAAA-MM-JJ-<slug>.md. Un post dont l'identifiant
figure déjà dans une note de linkedin/ ou dans ignores.md n'est jamais réécrit.
"""
import json
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
LINKEDIN = ROOT / "linkedin"
DOMAINS = ROOT / "domains"
IGNORES = LINKEDIN / "ignores.md"
NOT_NOTES = {"README.md", "linkedin-links.md", "ignores.md"}
FALLBACK = "Autres"
ACTIVITY = re.compile(r"urn:li:[A-Za-z]+:(\d+)")
ID_LINE = re.compile(r"^id:\s*\"?(\d+)\"?\s*$", re.M)
IGNORED_LINE = re.compile(r"^- (\d+)\b", re.M)
DOMAIN_LINE = re.compile(r"^domaine:.*$", re.M)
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


def ignored_ids():
    return set(IGNORED_LINE.findall(IGNORES.read_text(encoding="utf-8"))) if IGNORES.exists() else set()


def known_ids():
    """Identifiants des notes de linkedin/ (ancien et nouveau format) et des posts ignorés."""
    ids = ignored_ids()
    for note in notes():
        ids |= ids_of(note)
    return ids


def ignore(post_id, reason):
    if post_id in ignored_ids():
        return
    if not IGNORES.exists():
        IGNORES.write_text(
            "---\ntype: linkedin-ignores\n---\n# Posts ignorés\n\n"
            "Posts enregistrés sur LinkedIn mais jamais importés : sans texte, page "
            "d'inscription, ou retirés par l'utilisateur. Tenu par `_memory_engine/bin/linkedin.py`.\n\n",
            encoding="utf-8")
    with IGNORES.open("a", encoding="utf-8") as f:
        f.write(f"- {post_id} — {TODAY} — {reason}\n")


def allowed_domains():
    return {d.name for d in DOMAINS.iterdir() if d.is_dir()} | {FALLBACK}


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
domaine: {post['domaine']}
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
    known, domains = known_ids(), allowed_domains()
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
            missing = [k for k in ("url", "date", "text", "length", "domaine") if not post.get(k)]
            copied = js_length(normalize(post.get("text")))
            if missing:
                errors.append(f"{post['id']} : champ manquant {', '.join(missing)}")
            elif post["domaine"] not in domains:
                errors.append(f"{post['id']} : domaine inconnu « {post['domaine']} »")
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
        target = LINKEDIN / post["domaine"] / name
        if target.exists():
            target = target.with_name(f"{target.stem}-{post['id'][-6:]}.md")
        if not dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(body, encoding="utf-8")
        known.add(post["id"])
        written.append(target.relative_to(ROOT).as_posix())
    verb = "À écrire" if dry_run else "Écrites"
    print(f"{verb} : {len(written)} · déjà présentes : {len(skipped)} · ignorées : {len(ignored)}")
    for path in written:
        print("  " + path)
    for line in ignored:
        print("  ignorée : " + line)
    return 0


def drop(post_id, reason):
    removed = [n for n in notes() if post_id in ids_of(n)]
    for note in removed:
        note.unlink()
        print("Supprimée : " + note.relative_to(ROOT).as_posix())
    ignore(post_id, reason)
    print(f"Ignorée à l'avenir : {post_id}")
    return 0


def tidy():
    changed = 0
    for note in notes():
        folder = note.parent.name
        text = note.read_text(encoding="utf-8")
        head = frontmatter(text)
        if not head or note.parent == LINKEDIN:
            continue
        if DOMAIN_LINE.search(head):
            new_head = DOMAIN_LINE.sub(f"domaine: {folder}", head, count=1)
        else:
            new_head = re.sub(r"^(tags:.*)$", f"domaine: {folder}\n\\1", head, count=1, flags=re.M)
            if new_head == head:
                new_head = head + f"\ndomaine: {folder}"
        if new_head != head:
            note.write_text(text.replace(head, new_head, 1), encoding="utf-8")
            changed += 1
    print(f"Notes mises à jour : {changed}")
    return 0


def last():
    dates = []
    for note in notes():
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
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
