#!/usr/bin/env python3
"""Régénère SESSIONS.md (racine) et vérifie la mémoire.

Usage, depuis n'importe où :  python3 _memory_engine/bin/sessions.py

- SESSIONS.md : une ligne par projet en collecte ou actif, avec sa phase et le lien de sa session Claude ;
  puis, dans « En maintenance », les projets en monitoring qui ont un lien de session.
  Le fichier n'est réécrit (et `maj` changé) que si son contenu change.
- Vérifications (code retour 1 si l'une échoue) :
  - aucune ligne de tableau ne contient un lien à alias `[[chemin|texte]]`
    (la barre verticale coupe la colonne) ;
  - un seul projet actif (launching, running, closing) par domaine, sauf plafond déclaré par
    `max_projets_actifs: N` dans le frontmatter du Readme du domaine ;
  - chaque projet listé a un lien `session` ;
  - chaque agent de `_memory_engine/agents/` est déployé à l'identique dans `.claude/agents/`.
Le dossier `linkedin/` n'est jamais lu.
"""
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
SESSIONS = ROOT / "SESSIONS.md"
LISTED = ["collecting", "launching", "running", "closing"]
MAINTENANCE = "monitoring"
ACTIVE = {"launching", "running", "closing"}
PIPED_LINK = re.compile(r"\[\[[^\]\n]*(?<!\\)\|[^\]\n]*\]\]")


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    pairs = re.findall(r"^(\w+):[ \t]*(.*)$", m.group(1), re.M) if m else []
    return {k: v.strip().strip("\"'") for k, v in pairs}


def cell(text):
    """Texte sûr pour une cellule : pas de lien wiki, pas de barre verticale nue."""
    text = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", text)
    return text.replace("\\|", "|").replace("|", "\\|").strip() or "—"


def link(label, path):
    return f"[{label}]({quote(path.relative_to(ROOT).as_posix())})"


def open_projects(phases=LISTED):
    """Projets des phases données, par domaine : (domaine, fiche, frontmatter)."""
    out = []
    for domain in sorted((ROOT / "domains").iterdir(), key=lambda p: p.name.lower()):
        if not (domain / "projects").is_dir():
            continue
        for f in sorted(domain.glob("projects/*.md"), key=lambda p: p.name.lower()):
            meta = frontmatter(f.read_text(encoding="utf-8"))
            if meta.get("phase") in phases:
                out.append((domain.name, f, meta))
    order = ["launching", "running", "closing", "collecting", MAINTENANCE]
    out.sort(key=lambda p: (p[0].lower(), order.index(p[2]["phase"]), p[1].name.lower()))
    return out


def max_active(domain):
    """Plafond de projets actifs du domaine : `max_projets_actifs` de son Readme, 1 par défaut."""
    readme = ROOT / "domains" / domain / "Readme.md"
    value = frontmatter(readme.read_text(encoding="utf-8")).get("max_projets_actifs", "1") if readme.is_file() else "1"
    return int(value) if value.isdigit() and int(value) > 0 else 1


def has_session(meta):
    return meta.get("session", "").startswith("https://")


def render(maj, projects, maintained):
    table = ["| Domaine | Projet | Phase | Session Claude | Maj |", "|---|---|---|---|---|"]
    for domain, f, meta in projects:
        session = f"[rouvrir]({meta['session']})" if has_session(meta) else "—"
        table.append(f"| {domain} | {link(cell(f.stem), f)} | {meta['phase']} | {session} | {meta.get('maj', '—')} |")
    if not projects:
        table.append("| — | Aucun projet en cours | — | — | — |")
    if maintained:
        table += ["", "## En maintenance", "", "| Domaine | Projet | Session Claude | Maj |", "|---|---|---|---|"]
        for domain, f, meta in maintained:
            table.append(f"| {domain} | {link(cell(f.stem), f)} | [rouvrir]({meta['session']}) | {meta.get('maj', '—')} |")
    return "\n".join([
        "---", "type: racine", f"maj: {maj}", "---", "# Sessions", "",
        "<!-- Généré par _memory_engine/bin/sessions.py (ouverture, grande étape, fermeture) : "
        "ne pas modifier à la main. Une ligne par projet en collecte ou actif, avec sa phase et le lien de sa session Claude ; "
        "les projets en maintenance à part. -->",
        "", *table, ""])


def check(projects):
    problems = []
    per_domain = {}
    for domain, f, meta in projects:
        if meta["phase"] in ACTIVE:
            per_domain.setdefault(domain, []).append(f.stem)
        if not has_session(meta):
            problems.append(f"{f.relative_to(ROOT)} : projet {meta['phase']} sans lien `session`")
    for domain, names in per_domain.items():
        limit = max_active(domain)
        if len(names) > limit:
            problems.append(f"domains/{domain} : {len(names)} projets actifs ({', '.join(names)}) ; "
                            f"{'un seul attendu' if limit == 1 else f'{limit} au plus'}")
    for src in sorted((ROOT / "_memory_engine" / "agents").glob("*.md")):
        dst = ROOT / ".claude" / "agents" / src.name
        if not dst.is_file() or dst.read_text(encoding="utf-8") != src.read_text(encoding="utf-8"):
            problems.append(f"{dst.relative_to(ROOT)} : agent non déployé, copier {src.relative_to(ROOT)}")
    files = [ROOT / "README.md", SESSIONS, *(ROOT / "_memory_engine").rglob("*.md")]
    for pattern in ("*/Readme.md", "*/References.md", "*/projects/*.md"):
        files += (ROOT / "domains").glob(pattern)
    for f in files:
        if not f.is_file():
            continue
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("|") and PIPED_LINK.search(line):
                problems.append(f"{f.relative_to(ROOT)}:{n} : lien à alias dans une ligne de tableau "
                                "(mettre un lien Markdown standard)")
    return problems


def main():
    today = datetime.now(ZoneInfo("Europe/Paris")).date().isoformat()
    projects = open_projects()
    maintained = [p for p in open_projects([MAINTENANCE]) if has_session(p[2])]
    old = SESSIONS.read_text(encoding="utf-8") if SESSIONS.exists() else ""
    old_maj = frontmatter(old).get("maj", today)
    if render(old_maj, projects, maintained) == old:
        print("SESSIONS.md : inchangé")
    else:
        SESSIONS.write_text(render(today, projects, maintained), encoding="utf-8")
        print("SESSIONS.md : mis à jour")
    problems = check(projects)
    if problems:
        print("À corriger avant le commit :")
        print("\n".join(f"- {p}" for p in problems))
        return 1
    print("Vérifications : projets actifs sous le plafond de chaque domaine, sessions renseignées, tableaux corrects")
    return 0


if __name__ == "__main__":
    sys.exit(main())
