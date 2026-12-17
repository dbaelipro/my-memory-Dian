#!/usr/bin/env python3
"""Usage : python3 _memory_engine/bin/test_linkedin.py — vérifie, sur une copie temporaire du dépôt, qu'un post déplacé, rangé (move) ou supprimé n'est jamais réimporté (registre de linkedin.py)."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def run(copy, *args):
    out = subprocess.run([sys.executable, "-I", str(copy / "_memory_engine/bin/linkedin.py"), *args],
                         capture_output=True, text=True)
    return out.stdout + out.stderr


def main():
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "repo"
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git"))
        run(copy, "register")
        text = "Un texte de test assez long pour passer le seuil des quarante caractères."
        post = {"id": "1000000000000000001", "url": "https://www.linkedin.com/feed/update/urn:li:activity:1000000000000000001",
                "date": "2026-01-01", "status": 200, "title": "Test | Auteur", "text": text,
                "length": len(text), "area": "MyMemoryEngine"}
        lot = Path(tmp) / "lot.json"
        lot.write_text(json.dumps([post]), encoding="utf-8")
        checks = []
        checks.append(("premier import", "Écrites : 1" in run(copy, "write", str(lot))))
        resources = copy / "areas/MyMemoryEngine/docs/resources"
        note = next(resources.glob("2026-01-01-un-texte-de-test*.md"))
        checks.append(("note écrite directement dans docs/resources/", not (copy / "sources/linkedin/MyMemoryEngine").exists()))
        checks.append(("note déjà rangée, pas de réimport", "Écrites : 0" in run(copy, "write", str(lot))))
        (resources / note.name).unlink()
        checks.append(("note supprimée, pas de réimport", "Écrites : 0" in run(copy, "write", str(lot))))
        checks.append(("registre idempotent", "Lignes ajoutées au registre : 0" in run(copy, "register")))
        lot2 = Path(tmp) / "lot2.json"
        post2 = dict(post, id="1000000000000000002", url=post["url"].replace("0001", "0002"))
        lot2.write_text(json.dumps([post2]), encoding="utf-8")
        run(copy, "write", str(lot2))
        old = copy / "sources/linkedin/MyMemoryEngine"
        old.mkdir(parents=True, exist_ok=True)
        next(resources.glob("2026-01-01-un-texte-de-test*.md")).rename(old / "ancienne-note.md")
        moved = run(copy, "move", "MyMemoryEngine")
        left = list(old.glob("*.md")) if old.exists() else []
        checks.append(("move range d'anciennes notes", "Rangées :" in moved and not left))
        checks.append(("note rangée, pas de réimport", "Écrites : 0" in run(copy, "write", str(lot2))))
        checks.append(("pending ne compte plus l'area", "MyMemoryEngine" not in run(copy, "pending")))
    for name, ok in checks:
        print(("OK    " if ok else "ÉCHEC ") + name)
    return 0 if all(ok for _, ok in checks) else 1


if __name__ == "__main__":
    sys.exit(main())
