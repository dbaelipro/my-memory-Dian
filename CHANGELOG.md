# Notes de version

Les grandes étapes du modèle MyMemoryEngine, pour celles et ceux qui l'utilisent. Le détail version par version, correctifs compris, est dans [`_memory_engine/CHANGELOG.md`](_memory_engine/CHANGELOG.md). Pour mettre votre mémoire à jour, voir [Mettre à jour le moteur](README.md#mettre-à-jour-le-moteur).

## 6.0 — Le vocabulaire des méthodes (2026-12-17)

Versions 6.0.0, 6.0.21, 6.0.22, 6.0.24, 6.0.26 et 6.0.27. La démo prend le vocabulaire de GTD et de Building a Second Brain, comme le moteur dont elle est tirée, et sa numérotation rejoint la sienne (d'où le saut de 1.1 à 6.0).

**Nouveautés**
- **Areas, projets, Main.** Une area par projet Claude (`areas/<Area>/`), un projet par conversation (`areas/<Area>/projects/`), et la conversation **Main** pour le tableau de bord `MAIN.md`. Les mots « domaine », « epic » et HOME disparaissent.
- **Une Inbox dans `MAIN.md`** pour ce qui n'a pas encore d'area, vidée à chaque revue.
- **Phases du Natural Planning Model** (GTD) : `brainstorming`, `organizing`, `running`, `closing`, puis `monitoring` ou `cancelled`.
- **En attente** : `waiting_for` et `waiting_since` sur une fiche projet, colonne « En attente » dans `SESSIONS.md`, relance par la revue après sept jours.
- **Tout en anglais dans l'arborescence** : dossiers, fichiers du système, champs et valeurs du frontmatter (`updated`, `weight`, `type: project`). Le contenu reste dans votre langue.
- **PARA complet par area** : `docs/resources/` (ex-`docs/biblio/`), `docs/standards/`, `docs/archives/`. `References.md` disparaît : chaque source est une fiche.
- **Collecte LinkedIn directe** : les posts vont directement dans `docs/resources/` de leur area ; `sources/linkedin/` ne garde que le registre et les posts sans area.
- **Revue hebdomadaire en deux temps** : préparation seule le samedi, puis cérémonie avec vous dans Main (`/memory-engine revue`).
- **Veille quotidienne (option)** : skill `personal-monitoring`, au plus trois sujets par jour d'après vos projets en cours.
- **Pratiques de référence** : `standard-gtd-practice` et `standard-second-brain-practice`, avec un Gap analysis à remplir pour votre propre pratique.
- Chaque skill porte la version du moteur ; `sessions.py` signale un skill périmé.

**6.0.21 — un moteur neutre et ses standards**
- **Un seul fichier personnel** : `_memory_engine/settings.md` (propriétaire, dépôt, langue, skills, tâches planifiées). Le reste du moteur dit « l'utilisateur » et se met à jour sans adaptation. `MAIN.md` y renvoie depuis sa section « Réglages personnels ».
- **Des Conventions aux standards** : les Conventions gardent les principes et renvoient à six standards du moteur, un par geste, chacun rattaché à une méthode (GTD, Second Brain, Lean, Software Engineering). Le README les présente dans un tableau.

**6.0.22 — un vocabulaire unique**
- Les notes d'origine des skills, standards et prompts sont neutres ; « domaine », Master et HOME disparaissent du moteur au profit d'**area**, **Main** et **Home** (la conversation hors projet d'une area), avec un glossaire.
- Les types du frontmatter sont unifiés, et `sessions.py` contrôle les types et les phases.
- Les règles de version et de branche du moteur sont précisées (`standard-engine`).
- La notion de projet continu disparaît : un projet a une fin ; ce qui n'en a pas est une area.

**6.0.24 — des skills cohérents et une installation en une ligne**
- Les skills suivent la 6.0 : la priorité 1 se lit dans l'ordre des `weight`, la ligne « À ne pas travailler » de `MAIN.md` disparaît, et `docs/archives/` compte dans les Archives de PARA.
- L'installation tient en une ligne à coller dans Main ; tout ce que Claude fait est dans `INSTALL.md`.

**6.0.26 — une suite de test en un prompt**
- `_memory_engine/tests/test_suite.md` rejoue tous les scénarios, chacun dans son fil et sa copie jetable, sans rien pousser, puis rassemble les écarts.
- Le modèle d'exemple passe `sessions.py`, et les skills sont précisés sur les écarts trouvés.

**6.0.27 — archiver sans rien perdre**
- Le skill `second-brain` sait archiver une note : `git mv` dans `docs/archives/` de l'area, liens corrigés, jamais de suppression.
- Au lancement d'un projet, il propose un nettoyage juste à temps : au plus cinq notes de l'area qui n'aident pas ce projet, archivées après validation.

**Pour passer de 1.1 à 6.0**
- Lancez le prompt [Mettre à jour le moteur](README.md#mettre-à-jour-le-moteur) dans votre conversation HOME, puis renommez-la **Main**.
- Renommez : `domains/` en `areas/`, chaque `epics/` en `projects/`, chaque `docs/biblio/` en `docs/resources/`, `HOME.md` en `MAIN.md` (ajoutez-y une section Inbox), `linkedin/` en `sources/linkedin/` et `registre.md` en `registry.md`. Supprimez les `References.md` après avoir fait une fiche de `docs/resources/` pour chaque source qui compte.
- Frontmatter : `maj` → `updated`, `poids` → `weight`, `langue` → `language`, `verifie` → `verified`, `domaine` → `area`, `max_epics_actifs` → `max_active_projects` ; `type: domaine` → `area`, `type: epic` → `project`, `type: racine` → `root` ; phases `collecting` → `brainstorming`, `launching` → `organizing`, `abandonne` → `cancelled`.
- Remplissez `_memory_engine/settings.md` (copié du modèle) avec votre dépôt et vos réglages.
- Réinstallez tous les skills, et ajoutez `personal-monitoring` si vous voulez la veille. Lancez `python3 _memory_engine/bin/sessions.py` : il signale ce qui reste.

**Exemples** : PersonalTrips montre un projet en attente (`waiting_for`), MyCareer un standard d'area, TechEngineering une archive.

## 1.1 — Le second cerveau (2026-12-12)

Version 1.1.0. La mémoire ne suit plus seulement vos epics : elle garde aussi ce que vous apprenez des autres.

**Nouveautés**
- **Vos sources, rangées par domaine.** Un article, un talk, un Google Doc ou un post qui vous apprend quelque chose se range dans `domains/<Domaine>/docs/biblio/`, une note par source, sans résumé à la capture. C'est la méthode Building a Second Brain (Tiago Forte) : GTD pour les epics, le second cerveau pour les connaissances.
- **Consolidation progressive.** Quand un epic se sert d'une note, Claude y ajoute une couche, une seule à la fois : gras, puis surlignage, puis résumé avec vos mots. Une idée qui revient dans plusieurs sources devient une note de concept dans `docs/`.
- **Nouveau skill `second-brain`** : capture, rangement, consolidation et recherche dans un domaine. La méthode complète est dans `domains/MyMemoryEngine/docs/Méthode de rangement des sources.md`.
- **Collecte LinkedIn en deux temps.** La collecte dépose les posts dans `linkedin/`, un point de stockage. Ensuite, depuis HOME, vous rangez un domaine à la fois dans son `docs/biblio/`. Le registre `linkedin/registre.md` garantit qu'un post vu n'est jamais réimporté.
- **Revue hebdomadaire planifiée (option).** Chaque samedi, une tâche Claude Code écrit `REVUE.md` : messages en attente, epics actifs, avancées de la semaine, dispersion, signaux.
- **Conversation Home d'un domaine (option).** Une conversation hors epic pour les questions et les notes sans fiche, avec son lien dans le champ `home` du Readme. Elle est distincte de HOME, l'accueil de toute la mémoire.
- **Poids des epics.** Chaque epic porte un `poids` de 0 à 1000 (0 = le plus important). `SESSIONS.md` est trié dessus, et une alerte se déclenche au-delà de cinq epics actifs.
- **Standards.** `_memory_engine/standards/standard-standard.md` explique comment écrire la meilleure façon connue de faire une tâche.
- Claude fait sans attendre ce qui est évident et réversible, puis le résume. Seuls les passages de phase et les choix qui changent votre objectif attendent votre accord.

**Pour passer de 1.0 à 1.1**
- Lancez le prompt [Mettre à jour le moteur](README.md#mettre-à-jour-le-moteur) dans HOME.
- Ajoutez le skill `second-brain` à votre compte, et réinstallez `memory-engine`, qui a changé.
- Donnez un `poids` à chacun de vos epics en cours ou en collecte : `sessions.py` le demande.
- Si vous utilisez la collecte LinkedIn, lancez `python3 _memory_engine/bin/linkedin.py register` une fois : l'ancien `linkedin/ignores.md` est alors fusionné dans le registre.

**Exemples** : TechEngineering montre une source consolidée, une source brute et la note de concept qui les relie.

## 1.0 — Le modèle initial (2026-12-11)

Versions 1.0.0 et 1.0.1. La première version publique.

- **Un domaine par projet Claude, un epic par conversation.** Chaque epic a sa fiche, avec un objectif, des critères de succès, une seule prochaine action et un journal. Il passe par les phases `collecting`, `launching`, `running`, `closing` et `monitoring`, chacune validée par vous.
- **Un closing obligatoire** : mesure du succès, apprentissages, manques. C'est là que le Readme du domaine se consolide.
- **La conversation HOME** : le tableau de bord (`HOME.md`) avec vos priorités, vos accès et les messages reçus. Elle installe le système, puis veille au focus d'ensemble.
- **Des messages entre domaines**, par la section Messages des Readme et de `HOME.md`.
- **L'installation par un prompt**, puis cinq messages de bienvenue dans HOME : domaines, Google Drive, LinkedIn, message entre domaines, bilan.
- **Des options** : Google Drive pour les documents lourds, collecte LinkedIn par Claude dans Chrome, skill de relecture `content-review`, lecture dans Obsidian.
- **Trois domaines d'exemple fictifs** : MyCareer, TechEngineering et PersonalTrips.
