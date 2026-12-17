#!/usr/bin/env python3
"""Régénère SESSIONS.md (racine) et vérifie la mémoire.

Usage, depuis n'importe où :  python3 _memory_engine/bin/sessions.py

- SESSIONS.md : une ligne par projet en collecte ou actif, triée par `weight` (0 = le plus important, jusqu'à 1000),
  avec sa phase et le lien de sa session Claude ;
  puis, dans « En maintenance », les projets en monitoring qui ont un lien de session ;
  puis, dans « Conversations Home », le lien `home` du Readme de chaque area qui en a un.
  Le fichier n'est réécrit (et `updated` changé) que si son contenu change.
- Vérifications (code retour 1 si l'une échoue) :
  - aucune ligne de tableau ne contient un lien à alias `[[chemin|texte]]`
    (la barre verticale coupe la colonne) ;
  - un seul projet actif (organizing, running, closing) par area, sauf plafond déclaré par
    `max_active_projects: N` dans le frontmatter du Readme de l'area ;
  - chaque projet listé a un lien `session` et un `weight` entier de 0 à 1000 ;
  - chaque agent de `_memory_engine/agents/` est déployé à l'identique dans `.claude/agents/` ;
  - `waiting_for` (qui, quoi) exige `waiting_since` ; SESSIONS.md l'affiche dans la colonne « En attente » ;
  - chaque skill porte la version du moteur des Conventions (ligne « Version du moteur ») ;
  - le `type` du frontmatter est de la liste TYPES et la `phase` d'une fiche de la liste PHASES ;
  - alerte, sans bloquer : un nom de projet qui n'est pas de la forme `NN-MotsAccolés`.
- Alerte, sans bloquer : plus de MAX_ACTIVE_ALERT projets actifs sur tout le brain.
Le dossier `sources/linkedin/` n'est jamais lu.
"""
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
SESSIONS = ROOT / "SESSIONS.md"
LISTED = ["brainstorming", "organizing", "running", "closing"]
MAINTENANCE = "monitoring"
ACTIVE = {"organizing", "running", "closing"}
MAX_ACTIVE_ALERT = 5
PHASES = {"brainstorming", "organizing", "running", "closing", "monitoring", "cancelled"}
TYPES = {"area", "project", "doc", "standard", "source", "linkedin-post", "linkedin-registry", "system", "root"}
PROJECT_NAME = re.compile(r"^\d{2}-[A-Za-zÀ-ÿ0-9\-]+$")
NO_WEIGHT = 10_000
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
    """Projets des phases données, par area : (area, fiche, frontmatter)."""
    out = []
    for area in sorted((ROOT / "areas").iterdir(), key=lambda p: p.name.lower()):
        if not (area / "projects").is_dir():
            continue
        for f in sorted(area.glob("projects/*.md"), key=lambda p: p.name.lower()):
            meta = frontmatter(f.read_text(encoding="utf-8"))
            if meta.get("phase") in phases:
                out.append((area.name, f, meta))
    out.sort(key=lambda p: (weight(p[2]), p[0].lower(), p[1].name.lower()))
    return out


def weight(meta):
    """`weight` du projet (0 = le plus important) ; absent ou invalide : en fin de liste."""
    value = meta.get("weight", "")
    return int(value) if value.isdigit() and int(value) <= 1000 else NO_WEIGHT


def max_active(area):
    """Plafond de projets actifs de l'area : `max_active_projects` de son Readme, 1 par défaut."""
    readme = ROOT / "areas" / area / "Readme.md"
    value = frontmatter(readme.read_text(encoding="utf-8")).get("max_active_projects", "1") if readme.is_file() else "1"
    return int(value) if value.isdigit() and int(value) > 0 else 1


def has_session(meta):
    return meta.get("session", "").startswith("https://")


def homes():
    """Conversations Home des areas : (area, Readme, lien), d'après le champ `home` du Readme."""
    out = []
    for readme in sorted((ROOT / "areas").glob("*/Readme.md"), key=lambda p: p.parent.name.lower()):
        url = frontmatter(readme.read_text(encoding="utf-8")).get("home", "")
        if url.startswith("https://"):
            out.append((readme.parent.name, readme, url))
    return out


def render(maj, projects, maintained):
    table = ["| Poids | Area | Projet | Phase | En attente | Session Claude | Maj |", "|---|---|---|---|---|---|---|"]
    for area, f, meta in projects:
        session = f"[rouvrir]({meta['session']})" if has_session(meta) else "—"
        weight = meta.get("weight") or "—"
        waiting = f"{cell(meta['waiting_for'])} (depuis {meta.get('waiting_since', '?')})" if meta.get("waiting_for") else "—"
        table.append(f"| {weight} | {area} | {link(cell(f.stem), f)} | {meta['phase']} | {waiting} | {session} | {meta.get('updated', '—')} |")
    if not projects:
        table.append("| — | — | Aucun projet en cours | — | — | — | — |")
    if maintained:
        table += ["", "## En maintenance", "", "| Area | Projet | Session Claude | Maj |", "|---|---|---|---|"]
        for area, f, meta in maintained:
            table.append(f"| {area} | {link(cell(f.stem), f)} | [rouvrir]({meta['session']}) | {meta.get('updated', '—')} |")
    home_rows = homes()
    if home_rows:
        table += ["", "## Conversations Home", "", "| Area | Session Claude |", "|---|---|"]
        for area, readme, url in home_rows:
            table.append(f"| {link(area, readme)} | [rouvrir]({url}) |")
    return "\n".join([
        "---", "type: root", f"updated: {maj}", "---", "# Sessions", "",
        "<!-- Généré par _memory_engine/bin/sessions.py (ouverture, grande étape, fermeture) : "
        "ne pas modifier à la main. Une ligne par projet en collecte ou actif, triée par poids (0 = le plus important), avec sa phase et le lien de sa session Claude ; "
        "les projets en maintenance à part. -->",
        "", *table, ""])


def check(projects):
    problems = []
    per_area = {}
    for area, f, meta in projects:
        if meta["phase"] not in PHASES:
            problems.append(f"{f.relative_to(ROOT)} : phase `{meta['phase']}` inconnue")
        if meta.get("waiting_for") and not meta.get("waiting_since"):
            problems.append(f"{f.relative_to(ROOT)} : `waiting_for` sans `waiting_since` (AAAA-MM-JJ)")
        if meta["phase"] in ACTIVE:
            per_area.setdefault(area, []).append(f.stem)
        if not has_session(meta):
            problems.append(f"{f.relative_to(ROOT)} : projet {meta['phase']} sans lien `session`")
        if weight(meta) == NO_WEIGHT:
            problems.append(f"{f.relative_to(ROOT)} : `weight` absent ou invalide (entier de 0 à 1000, 0 = le plus important)")
    for area, names in per_area.items():
        limit = max_active(area)
        if len(names) > limit:
            problems.append(f"areas/{area} : {len(names)} projets actifs ({', '.join(names)}) ; "
                            f"{'un seul attendu' if limit == 1 else f'{limit} au plus'}")
    engine = re.search(r"(?m)^version:\s*(\S+)", (ROOT / "_memory_engine" / "Conventions.md").read_text(encoding="utf-8"))
    for sk in sorted((ROOT / "_memory_engine" / "skills").glob("*/SKILL.md")):
        m = re.search(r"Version du moteur : ([0-9]+(?:\.[0-9]+)*)", sk.read_text(encoding="utf-8"))
        if not m or (engine and m.group(1) != engine.group(1)):
            problems.append(f"{sk.relative_to(ROOT)} : version du moteur {m.group(1) if m else 'absente'}, Conventions {engine.group(1) if engine else '?'}")
    for src in sorted((ROOT / "_memory_engine" / "agents").glob("*.md")):
        dst = ROOT / ".claude" / "agents" / src.name
        if not dst.is_file() or dst.read_text(encoding="utf-8") != src.read_text(encoding="utf-8"):
            problems.append(f"{dst.relative_to(ROOT)} : agent non déployé, copier {src.relative_to(ROOT)}")
    files = [ROOT / "README.md", ROOT / "MAIN.md", SESSIONS, *(ROOT / "_memory_engine").rglob("*.md")]
    for pattern in ("*/Readme.md", "*/projects/*.md"):
        files += (ROOT / "areas").glob(pattern)
    docs = [f for area in (ROOT / "areas").iterdir() for f in area.rglob("*.md")]
    for f in {*files, *docs}:
        if not f.is_file():
            continue
        kind = frontmatter(f.read_text(encoding="utf-8")).get("type")
        if kind and kind not in TYPES:
            problems.append(f"{f.relative_to(ROOT)} : type `{kind}` inconnu (types : {', '.join(sorted(TYPES))})")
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
    old_maj = frontmatter(old).get("updated", today)
    if render(old_maj, projects, maintained) == old:
        print("SESSIONS.md : inchangé")
    else:
        SESSIONS.write_text(render(today, projects, maintained), encoding="utf-8")
        print("SESSIONS.md : mis à jour")
    active = [f"{d}/{f.stem}" for d, f, meta in projects if meta["phase"] in ACTIVE]
    if len(active) > MAX_ACTIVE_ALERT:
        print(f"Alerte : {len(active)} projets actifs sur tout le brain (plus de {MAX_ACTIVE_ALERT}) : {', '.join(active)}")
    for area, f, meta in open_projects(PHASES):
        if not PROJECT_NAME.match(f.stem):
            print(f"Alerte : nom de projet hors forme NN-MotsAccolés : {area}/{f.stem}")
    problems = check(projects)
    if problems:
        print("À corriger avant le commit :")
        print("\n".join(f"- {p}" for p in problems))
        return 1
    print("Vérifications : projets actifs sous le plafond de chaque area, sessions et poids renseignés, tableaux corrects")
    return 0


if __name__ == "__main__":
    sys.exit(main())
