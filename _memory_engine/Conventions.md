---
type: system
version: 6.0.0
updated: 2026-12-16
---
# Conventions

%% Source unique des règles. Les instructions de chaque projet Claude et le skill « memory-engine » renvoient ici : une règle modifiée ici vaut pour toutes les areas. %%

## Principes
- **Une idée = une note.** On lie, on ne recopie jamais.
- **Ne pas réinventer la roue.** Avant de concevoir une méthode, un outil ou un skill, on se demande « suis-je en train de réinventer la roue ? » : on cherche d'abord dans `docs/` et `docs/resources/` de l'area, puis dehors (méthodes, outils, skills existants), et l'on demande à l'utilisateur s'il n'y a rien.
- **Chaque conversation est un incrément livré.** On peut s'arrêter après n'importe quelle session et l'état est propre.
- **Finir avant d'ouvrir.** Un seul projet actif (`organizing`, `running` ou `closing`) par area : le dernier lancé. Exception réservée aux areas à accompagnements parallèles : le frontmatter de leur Readme déclare un plafond, `max_active_projects: 2`. Les autres sont en collecte, en suivi ou abandonnés.
- **l'utilisateur valide chaque passage de phase.** Claude propose, l'utilisateur décide ; aucune phase ne change sans sa validation.
- **Faire sans attendre ce qui est évident et réversible.** Quand Claude est suffisamment sûr, il agit puis résume ce qu'il a fait : création d'une area ou d'une fiche en `brainstorming`, documents de `docs/`, retours d'usage, messages, petites maintenances. Tout est dans Git, donc réversible. N'attendent la validation de l'utilisateur que les passages de phase, les choix qui changent son objectif et ce qui ne se défait pas (suppression, envoi hors du dépôt).
- **Pas de projet sans fiche.** Une conversation qui travaille sur un projet crée sa fiche dès son premier travail ; un projet sans fiche échappe à `sessions.py` et à la règle « un projet actif par area ».
- **La continuité est dans les fiches, pas dans les conversations.** Une conversation peut être abandonnée sans rien perdre.
- **Ce qui n'entre jamais dans la mémoire** : secrets (mots de passe, clés, jetons), données internes d'un employeur ou d'un client, données personnelles de tiers. Le dépôt est privé, mais il est copié sur chaque appareil et dans chaque session Claude. Le confidentiel nécessaire va dans le Drive, lié et jamais copié.
- **Pas d'inbox pour ce qui passe par Claude.** Une conversation range directement à sa place dans l'area.
- **Claude tient la mémoire.** Claude écrit `areas/` et le cadre en suivant le rituel ; il récupère toujours `main` avant d'écrire et de pousser.
- **`sources/` est le point de stockage des sources brutes, à côté de `areas/` ; `sources/linkedin/` en est la première (d'autres suivront).** La collecte LinkedIn (agent `linkedin-collect`, lancé depuis la conversation Main) range chaque post enregistré directement dans `areas/<Area>/docs/resources/` (area `Autres` : `sources/linkedin/Autres/`) et l'inscrit au registre `sources/linkedin/registry.md` : un post inscrit n'est jamais réimporté, même déplacé ou supprimé. `linkedin.py move <Area>` et `pending` ne servent plus qu'à ranger d'anciennes notes restées dans `sources/linkedin/`. Hors de la collecte et du rangement, Claude ne le lit pas à l'ouverture et n'y écrit pas ; on ne fait aucun lien vers `sources/linkedin/`. La collecte ne remonte pas avant la première collecte : elle part des posts enregistrés les plus récents. Méthode : [[Source filing method]] ; voir aussi le Guide, section « Étendre le système ».

## Correspondances
| Claude | Dépôt |
|---|---|
| Projet Claude « X » | `areas/X/` (même nom exact) |
| Conversation « Y » | `areas/X/projects/Y.md` (même nom exact) |
| Conversation « Main » | fichiers racine : `MAIN.md`, `SESSIONS.md`, `CLAUDE.md` (et `README.md`, qui décrit la mémoire) |

Exemple : le projet Claude « MyCareer » et sa conversation « 01-CV » correspondent à `areas/MyCareer/projects/01-CV.md`. Renommer l'un impose de renommer l'autre.

Une conversation ne traite qu'un seul projet. Si un projet se poursuit dans une nouvelle conversation, celle-ci reprend le même nom et `session` prend son lien.

`_memory_engine/` contient tout l'opérationnel du moteur : règles, skill et prompts, agents, scripts, modèle, historique des versions. Le travail sur le système (projets, apprentissages, manques, idées, conception, références) est une area comme les autres : [[areas/MyMemoryEngine/Readme|MyMemoryEngine]].

## Structure complète
```
README.md                    racine : ce qu'est cette mémoire et comment elle marche (entrée du dépôt)
MAIN.md                      racine : tableau de bord de Main (priorités, projets continus, accès, limites, Messages, Inbox, lien vers la session Main)
SESSIONS.md                  racine : projets en cours et lien vers leur session Claude, généré par script
REVUE.md                     racine : revue hebdomadaire, réécrite chaque samedi par la tâche planifiée
CLAUDE.md                    contrat court, lu à chaque session
_memory_engine/              le moteur : tout l'opérationnel, rien du contenu des areas
  Conventions.md             règles, source unique
  CHANGELOG.md               historique des versions du moteur
  skills/memory-engine/      source du skill (SKILL.md, prompts/ des sous-commandes), à déployer sur le compte
  skills/content-review/  skill métier de relecture (SKILL.md, grilles dans checklists/), en inner-sourcing
  skills/second-brain/    skill métier des sources de connaissance (Building a Second Brain), en inner-sourcing
  skills/personal-monitoring/  skill métier de la veille quotidienne (au plus trois sujets, lecture seule), en inner-sourcing
  agents/                    source des agents (linkedin-collect), à déployer dans .claude/agents/
  bin/                       scripts des opérations régulières (sessions.py génère SESSIONS.md)
  model/example/             area de référence et espace de test
  standards/                 standards du moteur (standard-standard.md : écrire un standard)
areas/
  <Area>/                 un par projet Claude
    Readme.md                fiche area
    projects/
    docs/
  MyMemoryEngine/            le système lui-même, première area
sources/                     points de stockage des sources brutes, à côté de areas/
  linkedin/                  posts LinkedIn par area (agent linkedin-collect) et registry.md, rangés ensuite dans docs/resources/
.claude/agents/              agents déployés (copie de _memory_engine/agents/, emplacement imposé par Claude Code)
```

## Structure d'une area
```
areas/<Area>/
  Readme.md                  fiche area (seul fichier lu au démarrage ; affichée par GitHub)
  projects/                  un fichier par projet, rien d'autre
    <Conversation>.md
  docs/                      tous les autres documents, bruts ou générés
    resources/               sources externes, une fiche par source (post LinkedIn, page web, lien), consolidées progressivement
```
Tout sauf la fiche est créé au premier besoin. Une area réduit à sa fiche est un état valide.

La fiche area sert à l'utilisateur et à Claude pour lancer un projet et mesurer l'atteinte des objectifs. Frontmatter : `type: area`, `home` (facultatif : lien de la **conversation Home** de l'area, conversation Claude hors projet où l'utilisateur pose ses questions et prend ses notes sans fiche ; listée dans [[SESSIONS]]), `language` (langue des documents écrits par Claude dans `docs/` : `fr` par défaut, `en`…), `updated`. En tête, une section **Cadrage** facultative : les instructions de comportement pour Claude dans tout projet de l'area, en copie des instructions du projet Claude (les deux textes changent ensemble) ; elle est lue et appliquée avant le reste. Puis trois parties :
1. **État de l'art** : raison d'être, situation, apprentissages par projet avec leurs remarques annexes (une revue facultative peut produire un document dans `docs/`), tableau des projets (phase, prochaine action), et une ligne **Next** pour le projet suivant. C'est ce que le lancement présente.
2. **Manques et idées** : manques de l'area avec leur sévérité (haute, moyenne, basse), laissés ouverts ; idées en une ligne chacune, avec leur difficulté (faible, moyenne, forte) et un incrément au format PDCA (Plan → Do → Check → Act).
3. **Bon à savoir** : le minimum à ne pas ignorer (règles, limites, cadre, documents clés, lien vers `docs/resources/`) ; pas fait pour être lu.

En fin de Readme, une section **Messages** reçoit les messages des autres areas et de Main (voir « Relations entre areas ») ; elle est créée au premier message et retirée quand elle est vide.

**Relations entre areas**
- **Lecture** : toute area peut lire les autres, en lecture seule ; Claude le dit en une ligne quand il le fait.
- **Message** : Main, une area ou un projet peut écrire à une autre area, et une area à Main, par une ligne dans la section **Messages** en fin du Readme du destinataire (`MAIN.md` racine pour Main) : `- AAAA-MM-JJ — de X/Y : message`. Pas d'inbox ailleurs ; rien d'autre n'est modifié chez le destinataire.
- **Lecture obligatoire** : à chaque reprise de conversation dans un projet de l'area (et dans Main pour `MAIN.md`), Claude lit la section Messages et présente chaque message ; l'utilisateur décide de ce qu'il devient (idée, manque, Bon à savoir, document, action du projet, ou rien) ; le message traité est retiré de la section.
- **Rôles** : Main s'occupe de l'équilibre et du focus global ; chaque area s'occupe d'elle-même. Une question sur l'ensemble du brain (priorités, activité, dispersion, équilibre entre areas) relève de Main et de la revue hebdomadaire : dans une conversation d'area, Claude la renvoie à Main en une ligne, avec le lien vers `REVUE.md`, et n'y répond sur place que si l'utilisateur insiste.

Cette forme est un prérequis du closing : à la fin d'un closing, le Readme de l'area la respecte. Le modèle [[_memory_engine/model/example/Readme|Exemple]] sert de référence.

### Version du système
- **Seul le système porte une version**, `majeur.mineur.correctif`, dans le frontmatter de ce fichier et dans [[CHANGELOG]]. Les areas n'ont pas de version : ni dans leur Readme, ni dans leur tableau de projets.
- Au lancement d'un projet de MyMemoryEngine, Claude propose la version du système visée (correctif, mineur ou v6, voir « Faire évoluer le système ») ; elle va dans le frontmatter de la fiche (`version`). Les projets des autres areas n'ont pas de `version`.
- À la fin d'un closing de projet MyMemoryEngine (passage en `monitoring`), le système prend la version du projet : `version` de ce fichier et ligne du CHANGELOG.
- Une maintenance publiée incrémente le correctif (5.0 → 5.0.1) de la même façon. Un projet repart du mineur ou du majeur suivant (5.0.1 → 5.1).

## Documents (docs/)
- **Seuls les projets ont leur répertoire** (`projects/`) ; tout le reste de l'area va dans `docs/`.
- `docs/` accepte les documents tels quels, bruts (notes importées, articles, images) ou générés par Claude ; sous-dossiers permis.
- **Écrire dans `docs/` sans validation de phase** : `docs/` est la mémoire de l'area. La validation de phase couvre la fiche projet et le Readme, pas `docs/`. Dès que la fiche existe (`brainstorming` ou après), Claude crée ou enrichit un document de `docs/` quand l'utilisateur le demande ou que le travail le produit, le commite et le signale en une ligne.
- **Standards** : un standard est la meilleure façon connue de faire une tâche, au sens Lean. Il s'écrit en suivant [[standard-standard]] (`_memory_engine/standards/`), qui sert aussi de modèle : une page, le geste, un « bon » visible, un propriétaire, révisé par PDCA, sans les cas. Fichier `standard-<tâche>.md` dans `docs/standards/` de l'area (le modèle générique reste dans `_memory_engine/standards/`, avec les standards du moteur) ; frontmatter `type: standard`, `owner`, `revision` (pas `version`, réservée au système), `updated`.
- **Pratiques de référence** : une **pratique** est un standard qui décrit comment l'utilisateur applique une méthode, avec un Gap analysis (*In place*, *Partial*, *Not in place*) ; une area qui veut décrire la sienne part de ces modèles au lieu de réinventer la roue. Elles vivent dans `areas/MyMemoryEngine/docs/standards/` : [[standard-gtd-practice]] (GTD : capturer, clarifier, organiser, réfléchir, s'engager ; un projet par area, une prochaine action, revue du samedi, Natural Planning Model pour organiser) et [[standard-second-brain-practice]] (Building a Second Brain : PARA pour ranger, CODE pour le flux, couches progressives, usine plutôt qu'entrepôt). Une area écrit sa pratique dans son `docs/standards/` et la cite dans la section « Bon à savoir » de son Readme.
- **Import de contexte brut** : l'utilisateur peut déposer des fichiers dans `docs/`. Ce n'est pas une inbox : Claude les prend comme des documents de l'area, sans les trier ni les signaler.
- **Resources (`docs/resources/`)** : les sources externes de l'area, une fiche par source (pas de fichier d'index des sources : PARA n'en prévoit pas ; ce qu'on retient d'une source vit dans les documents qui s'en servent), rangées depuis un point de stockage (aujourd'hui `sources/linkedin/`), texte source et URL intacts, un post dans une seule area. Méthode Building a Second Brain ([[Source filing method]]) : rien n'est résumé au rangement ; un projet qui se sert d'une note y ajoute une couche de consolidation progressive (gras, `<mark>`, résumé en tête séparé du texte source), et une note de concept dans `docs/` quand plusieurs sources se rejoignent. `Sources.md` renvoie à `docs/resources/` sans lister ses notes.
- Un document généré dans un projet est lié depuis la section **Documents** de la fiche projet.
- Frontmatter recommandé pour les documents écrits par Claude : `type: doc`, `area`, `updated`, et `verified: AAAA-MM-JJ` pour les faits qui vieillissent (matériel, prix, règles, versions). Les documents bruts restent tels quels.
- Jamais de doublon : on enrichit un document existant plutôt que d'en créer un second sur le même sujet.

## Fiche projet
Sections fixes, dans l'ordre du modèle (`_memory_engine/model/example/projects/Example project.md`, qui fait foi) : **Objectif** (une phrase, résultat visible) · **Critères de succès** (2 à 4 critères vérifiables, posés au lancement, vérifiés au closing) · **Cohérence** (verdict du check de cohérence au lancement, une ligne par point tranché) · **État** (où on en est) · **Prochaine action** (une seule, physique, faisable en une session) · **Journal** (une ligne datée par conversation) · **Documents** (documents de `docs/` produits ou utilisés) · **Bilan** (ajouté à la session de closing : mesure du succès, issue, renvoi aux sections Apprentissages et Manques du Readme) · **Annexe : mémoire de la session** (ajoutée au closing, en fin de fiche : besoin, décisions et raisons, mise en œuvre, points ouverts). Une fiche peut ajouter ses propres sections (brief de collecte, décisions) entre État et Journal.

Frontmatter : `type: project`, `area`, `phase`, `weight` (rang du projet parmi tous ceux du brain, entier de 0 à 1000, 0 = le plus important, à la façon du rank de Jira : on laisse de l'espace, 100, 200, 300…, pour insérer un projet entre deux ; obligatoire en collecte et en phase active, [[SESSIONS]] est trié dessus), `version` (seulement pour un projet de MyMemoryEngine : version du système visée), `language` (seulement si les livrables du projet ne sont pas dans la langue de l'area), `updated: AAAA-MM-JJ`, `session` (lien pour rouvrir la dernière session Claude qui a porté le projet, `https://claude.ai/code/session_…` ; vide tant qu'aucune session ne l'a ouvert).

La session se retrouve de trois façons : `session` dans la fiche, [[SESSIONS]] pour les projets en cours, et la ligne `Claude-Session:` en fin de chaque message de commit.

### Cycle de vie d'un projet
Chaque phase se termine par une validation obligatoire de l'utilisateur.

| Phase | Ce qu'on y fait | Validation de l'utilisateur pour en sortir |
|---|---|---|
| `brainstorming` | Réunir le contexte, rédiger le brief et les questions de lancement ; pour un projet déjà avancé, état reconstitué et inventaire des livrables existants ; rien d'autre n'est modifié | Le brief est complet ; il demande le lancement |
| `organizing` | Présenter l'état de l'art de l'area, vérifier le projet actif, situer le projet parmi les idées ou le challenger, poser objectif, critères de succès et prochaine action (et version du système visée pour un projet de MyMemoryEngine) ; check de cohérence area ↔ projet | Objectif, critères, prochaine action, version visée (MyMemoryEngine) et verdict de cohérence validés |
| `running` | Travailler ; une grande étape à chaque décision, résultat ou nouvelle prochaine action | L'objectif semble atteint, ou il demande d'arrêter : passage au closing |
| `closing` | Session d'apprentissage en sept étapes (voir Rituel) | Chaque étape, puis la décision finale |
| `monitoring` | Projet terminé ; petites évolutions de maintenance sur demande | Chaque micro-évolution avant son commit |
| `cancelled` | Hors cycle : arrêt décidé, raison notée au Journal | Décision de l'utilisateur |

- Projets actifs : voir le principe « Finir avant d'ouvrir ». Plusieurs projets peuvent être en `brainstorming` ou en `monitoring`. Sur tout le brain, il n'y a pas de plafond fort : c'est l'ordre des projets entre eux (`weight`) qui compte ; `_memory_engine/bin/sessions.py` alerte, sans bloquer, au-delà de cinq projets actifs.
- Un closing interrompu par un manque du projet revient en `running` ; un projet mis en attente revient en `brainstorming`.
- [[SESSIONS]] liste les projets en `brainstorming`, `organizing`, `running` et `closing`, puis, à part, ceux en `monitoring` (section « En maintenance »).

## Rituel de conversation
Le déroulé est dans le skill, source unique de la procédure : `_memory_engine/skills/memory-engine/SKILL.md` (démarrage, brainstorming, organizing et check de cohérence, running, closing en huit étapes (projet, récolte selon Building a Second Brain, étape outillage, décision), maintenance, retours d'usage, conversation Main, revue hebdomadaire, sous-commandes). Les règles de ce fichier priment sur lui. Trois règles de conduite s'y ajoutent :
- **Une question à la fois** : quand Claude a besoin de précisions, il pose une seule question par message, en annonçant où on en est (« point 1/9 »). Il peut présenter d'abord tout le contexte en un bloc, mais ne pose ensuite qu'une question. Cela vaut aussi pour le lancement, le check de cohérence et le closing.
- **Toute conversation passe par le dépôt** : toute conversation dans un projet Claude d'area se gère avec le dépôt, sauf refus de l'utilisateur. À l'ouverture, Claude demande si c'est un projet (avec fiche) ou la Home de l'area, sans le deviner. Une conversation hors projet qui ne passerait pas par le dépôt n'existerait pas pour la mémoire.
- **Une conversation, un seul projet** : une conversation ne traite que le projet auquel elle est rattachée. Quand l'utilisateur veut finir, clore ou faire avancer un autre projet depuis une conversation qui n'est pas la sienne, Claude lui demande d'aller le faire dans la conversation de ce projet (lien dans `SESSIONS.md`) et ne le traite pas sur place ; il peut lister ce qui reste ouvert et ce qu'il faut y apporter.
- **Rester sur la demande en cours** : Claude n'incite pas l'utilisateur à changer de sujet. Une proposition hors sujet (message en attente, autre tâche, suite possible) se note en une ligne, sans question ni relance, et l'on reste sur la demande en cours.
- **Ce qui n'est pas stocké** : la conversation elle-même. Seule la synthèse compte ; elle doit se suffire sans le fil.
- **Hors projet** : une question posée dans une area sans projet se termine par un document dans `docs/`, une idée dans la fiche area, ou la création d'un projet en `brainstorming`.

## Nommage
- Dossiers de structure en anglais et en minuscules : `areas/`, `projects/`, `docs/`, `_memory_engine/`, `_memory_engine/bin/`, `sources/`.
- Fichiers de structure aux noms fixes : `Readme.md` à la racine de chaque area ; `README.md`, `MAIN.md`, `SESSIONS.md` et `CLAUDE.md` à la racine.
- Un dossier d'area porte exactement le nom de son projet Claude. Ce nom s'écrit sans espace ni accent, en mots accolés avec majuscules (`TechEngineering`) : si le projet Claude a une espace, on le renomme avant de créer le dossier.
- Une fiche projet porte exactement le nom de sa conversation Claude (par exemple `01-CV.md`) ; son Objectif dit le résultat attendu.
- Documents de `docs/` : nom libre pour les documents importés ; pour ceux que Claude écrit, un titre en clair, dans la langue du document, avec espaces et majuscule initiale (`Coherence review v5.0.md`).
- Langue : les fiches (Readme, fiches projet) sont toujours en français ; un document écrit par Claude suit la `language` de la fiche projet, sinon celle du Readme, sinon `fr`. Les documents bruts gardent leur langue.
- Frontmatter `updated` à chaque modification.

## Format ouvert
Pour qu'un site statique ou une application de lecture puisse s'ajouter plus tard sans migration :
- Markdown standard, une note par fichier, extension `.md`.
- **Arborescence en anglais** (v6.0.3) : dossiers, fichiers du système, modèles (`Example project`…) et sources (`registry.md`) ; les noms d'areas et de projets (dans la langue de l'utilisateur) et les documents de l'utilisateur restent libres.
- **Noms de champs et valeurs en anglais** (v6.0.2, valeurs en v6.0.12) : `maj`→`updated`, `titre`→`title`, `poids`→`weight`, `langue`→`language`, `verifie`→`verified`, `statut`→`status`, `max_projets_actifs`→`max_active_projects`.
- Métadonnées uniquement dans le frontmatter YAML (`type`, `area`, `phase`, `version`, `language`, `updated`, `verified`, `session`, `weight`, `waiting_for`, `waiting_since`, `tags` ; pour un standard, `owner` et `revision`).
- `tags` : facultatif, pour les documents de `docs/` seulement (pas les fiches ni les Readme, déjà classés par phase et area) ; liste YAML de mots en minuscules (`tags: [lean, organisation]`), lue par Obsidian et par un futur site statique ; chaque area choisit ses tags, sans vocabulaire commun imposé.
- Liens entre notes en `[[Nom de la note]]`, sans chemin ; les noms de fichiers sont donc uniques dans tout le dépôt. Exception : `Readme.md`, présent dans chaque area, se lie par son chemin : `[[areas/X/Readme|X]]`. `MAIN.md` et `README.md` de la racine se citent en clair ou par un lien Markdown standard.
- **Jamais de `|` dans une cellule de tableau** : la barre coupe la colonne et rend le tableau illisible. Dans une ligne de tableau, pas de lien à alias `[[chemin|texte]]` : écrire un lien Markdown standard, `[X](areas/X/Readme.md)` (chemin relatif au fichier, espaces en `%20`). Un `|` de texte s'écrit `\|`. Le script `_memory_engine/bin/sessions.py` le vérifie.
- Pas de syntaxe propre à un outil (requêtes de plugin, blocs spéciaux) dans le contenu.
- **Documents lourds dans Google Drive** : le dépôt ne garde que du markdown (et de petites images si besoin). Ce qui est lourd ou n'a pas sa place dans GitHub (PDF, documents « ne pas diffuser », raccourcis vers des fichiers partagés) vit dans le Drive partagé de la mémoire, au même chemin que dans le dépôt (`areas/<Area>/docs/`), et n'est jamais copié dans le dépôt. Chaque fichier Drive utilisé par un projet est lié depuis la section **Documents** de sa fiche ; le lien vers le dossier Drive de l'area va dans le **Bon à savoir** du Readme. Le Drive n'est pas lu au démarrage : Claude l'ouvre, par le connecteur Google Drive, seulement quand un projet en a besoin.

## Rangement
- Deux tâches planifiées : la **revue hebdomadaire**, le samedi matin (ci-dessous), et la **veille quotidienne** du matin, qui suit le skill `personal-monitoring` (lecture seule : un message, rien dans le dépôt). Pour le reste, [[SESSIONS]] est régénéré par chaque session, à chaque changement de phase et à chaque grande étape, avec `_memory_engine/bin/sessions.py` (jamais à la main).
- **Revue de cohérence des areas** (à la demande, sous-commande `/memory-engine revue-areas`) : déroulé dans le prompt `_memory_engine/skills/memory-engine/prompts/revue-areas.md` ; décisions notées dans `areas/MyMemoryEngine/docs/Cohérence des areas.md`, créé à la première revue ; une fusion, un renommage ou une création d'area devient une idée de MyMemoryEngine, jamais un projet.
- **Revue hebdomadaire** (tâche planifiée du samedi matin, ou à la demande depuis Main) : déroulé dans le prompt `_memory_engine/skills/memory-engine/prompts/revue-hebdomadaire.md`. Elle constate sans décider : messages encore en attente par area, résumés ; projets actifs dans l'ordre du poids ; avancées de la semaine d'après les commits ; activité comparée aux priorités ; dispersion ; signaux (`sessions.py`, collecte LinkedIn, notes LinkedIn à ranger, retours d'usage). Elle écrit `REVUE.md` à la racine, réécrit chaque semaine.
- La mise au carré d'une area se fait à la demande, dans une conversation de cette area.
- Le rangement automatique (liens cassés, doublons, projets sans mise à jour, documents à revérifier) est une piste de [[areas/MyMemoryEngine/Readme|MyMemoryEngine]].

## Faire évoluer le système
1. Tester la modification dans `_memory_engine/model/`.
2. Mettre à jour ce fichier et incrémenter `version` :
   - **correctif** (5.1.3 → 5.1.4) pour tout ce qui se traite sans projet : maintenance, refactoring ou petite fonction nouvelle, jusqu'à une dizaine de commits et sans recherche ;
   - **mineur** (5.2…) pour une évolution compatible qui demande un projet, de la recherche et plus d'une dizaine de commits (par exemple la collecte LinkedIn) : les areas existantes restent valides sans modification ; les étapes ne sont pas planifiées à l'avance ;
   - **v6** pour ce que la 5 ne peut pas porter : un changement de structure, de noms ou de méthode qui oblige à migrer les areas (par exemple renommer le dossier des areas, changer GTD ou Building a Second Brain, ajouter un autre cadre) ; et tout ce qui touche des tiers (multi-utilisateurs, agent qui parle à quelqu'un d'autre) et exige une vraie protection des données.
3. Noter l'évolution dans `_memory_engine/CHANGELOG.md`, seul historique des versions.
4. Propager aux areas dans un commit dédié, préfixé `systeme : v<N>`, qui ne contient que les adaptations de forme et jamais de changement de contenu.
5. Mettre à jour le skill dans `_memory_engine/skills/memory-engine/`, puis le **déployer** : Claude présente la mise à jour, l'utilisateur l'accepte, et le skill déployé est utilisable par Claude. C'est le seul terme employé, jamais « carte » ni « proposition de skill ».
6. Un agent se modifie dans `_memory_engine/agents/`, puis se **déploie** par copie à l'identique dans `.claude/agents/` (emplacement imposé par Claude Code), dans le même commit ; `_memory_engine/bin/sessions.py` refuse un agent non déployé.
7. **Inner-sourcing des skills métier** : toute area peut contribuer à un skill métier de `_memory_engine/skills/` (aujourd'hui `content-review`), à la demande de l'utilisateur, avec ce qu'il a appris lui-même. La contribution ajoute une ligne au Journal de `_memory_engine/CHANGELOG.md` (date, origine `X/Y`, ce qui change), ne change pas la version du moteur, et se termine par une demande de déploiement du skill : l'utilisateur le revoit à ce moment-là. Le moteur (`memory-engine`, ce fichier, `bin/`, `agents/`, `model/`) reste réservé aux projets de MyMemoryEngine.
