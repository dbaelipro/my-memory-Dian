---
type: standard
owner: user
method: gtd
revision: 4
updated: 2026-12-17
---
# Standard : structure du dépôt, nommage et correspondances

%% Fusion de `standard-naming` dans la structure (v6.0.21) : une area est un périmètre avec focus (GTD), son nom et sa place se décident ensemble. Forme : [[standard-standard]]. Sommaire : [[Conventions]]. %%

## Objectif
Qu'on sache où chercher, où ranger et comment nommer : le moteur d'un côté, le contenu des areas de l'autre, et un nom qui dit où est la chose, dans le dépôt comme dans Claude.

## Étapes
1. **Racine** : `README.md` (la mémoire), `MAIN.md` (tableau de bord de Main), `SESSIONS.md` (généré), `REVUE.md` (réécrit chaque samedi), `CLAUDE.md` (contrat court).
2. **`_memory_engine/`** : tout l'opérationnel, rien du contenu des areas : `Conventions.md`, `settings.md`, `CHANGELOG.md`, `skills/`, `agents/`, `bin/`, `model/example/`, `standards/`, `tests/`.
3. **`areas/<Area>/`**, un par projet Claude, même nom exact : `Readme.md` (seul fichier lu au démarrage), `projects/` (un fichier par projet, nom de sa conversation, rien d'autre), `docs/` (`resources/`, `standards/`, `archives/`). Tout sauf la fiche se crée au premier besoin. La conversation « Main » correspond aux fichiers racine. **Home** : la conversation d'une area hors projet (champ `home` du Readme), toujours écrite « Home » ; le fil d'amélioration du moteur est la Home de MyMemoryEngine. **Main** : la conversation de la racine. `README.md` et `MAIN.md` sont en majuscules (racine), `Readme.md` en casse mixte (area).
4. **`sources/`** : sources brutes à côté de `areas/` (`sources/linkedin/` et son `registry.md`).
5. **Noms** : un nom d'area sans espace ni accent, mots accolés (`MyCareer`) ; renommer côté Claude impose de renommer côté dépôt. Dossiers, fichiers du système, champs et valeurs du frontmatter en anglais ; noms d'areas, de projets et contenu dans la langue de l'utilisateur. Un nom de projet : `NN-MotsAccolés`, sans espace ni accent. Un titre de document en clair, avec espaces, dans la langue du document. `type` du frontmatter : `area`, `project`, `doc`, `standard`, `source`, `linkedin-post`, `linkedin-registry`, `system` ou `root` (`sessions.py` le vérifie). `updated` à chaque modification.
6. **Readme d'une area** en trois parties : **1. État de l'art** (raison d'être, situation, apprentissages, projets, Next), **2. Manques et idées** (sévérité ; difficulté et incrément PDCA), **3. Bon à savoir**. Frontmatter : `type: area`, `home`, `language`, `updated`. **Cadrage** facultatif en tête, **Messages** en fin.
7. **Entre areas** : lecture seule de toutes ; pour écrire, une ligne `- AAAA-MM-JJ — de X/Y : message` dans les Messages du destinataire. Une question sur tout le brain va à Main.

## Points clés
- **Une correspondance exacte Claude ↔ dépôt.** Raison : aucune table de traduction.
- **Les noms de fichiers sont uniques dans le dépôt** (sauf `Readme.md`). Raison : les liens `[[Nom]]` n'ont pas de chemin.
- **Seuls les projets ont leur répertoire, et le moteur ne contient pas le contenu des areas.** Raison : une area se lit en deux dossiers et le moteur s'extrait sans perte.

## À quoi ressemble « bon »
`areas/MyCareer/projects/01-CV.md` correspond au projet Claude « MyCareer » et à sa conversation « 01-CV » ; un Readme en trois parties ; aucun champ en français ; `sessions.py` passe.

## Cas
- [[standard-documents]], [[standard-project-lifecycle]].
