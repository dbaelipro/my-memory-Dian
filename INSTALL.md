# Installation par Claude

Ce fichier s'adresse à Claude. L'utilisateur a ouvert sa conversation **Main** sur son dépôt mémoire, vide et privé, puis a écrit une seule ligne : cloner ce modèle et suivre ce fichier. Fais tout, sans rien lui demander.

1. **Copie le modèle.** Ce dépôt est cloné à côté du dépôt mémoire. Copie son contenu dans le dépôt mémoire, sauf `.git/`, `LICENSE`, `CHANGELOG.md` (les notes de version du modèle), `INSTALL.md` et les areas d'exemple (`areas/MyCareer`, `areas/TechEngineering`, `areas/PersonalTrips`).
2. **Personnalise.** Remplace partout `<votre-compte>/<votre-memoire>` par le nom complet du dépôt mémoire (propriétaire/nom), puis `<votre-memoire>` seul par son nom. Dans `_memory_engine/settings.md`, ajuste la langue si l'utilisateur ne parle pas français.
3. **Nettoie les exemples.** Dans `MAIN.md`, vide les priorités d'exemple, la ligne « À ne pas travailler » et l'Inbox d'exemple, et mets le lien de cette session dans « Accès ». Dans `README.md`, retire la ligne des areas d'exemple de « Pour aller plus loin ».
4. **Enregistre.** Lance `python3 _memory_engine/bin/sessions.py` (il doit passer sans erreur), fais un commit sur `main` et pousse.
5. **Fabrique les skills.** Un ZIP par skill : `_memory_engine/skills/memory-engine/` (en `memory-engine/` à la racine du ZIP) et `_memory_engine/skills/second-brain/` (en `second-brain/`). Donne-les à télécharger.
6. **Termine** en disant à l'utilisateur, en deux lignes : ajouter ces ZIP à son compte Claude (claude.ai, **Customize**, **Skills**, **+**, **Upload a skill**), puis revenir ici taper `/memory-engine Main`. Les messages de bienvenue de `MAIN.md` font la suite.
