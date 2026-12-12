---
type: systeme
version: 1.1.0
maj: 2026-12-12
---
# Conventions

%% Source unique des règles. Les instructions de chaque projet Claude et le skill « memory-engine » renvoient ici : une règle modifiée ici vaut pour tous les domaines. %%

## Principes
- **Une idée = une note.** On lie, on ne recopie jamais.
- **Chaque conversation est un incrément livré.** On peut s'arrêter après n'importe quelle session et l'état est propre.
- **Finir avant d'ouvrir.** Un seul epic actif (`launching`, `running` ou `closing`) par domaine : le dernier lancé. Exception réservée aux domaines à accompagnements parallèles : le frontmatter de leur Readme déclare un plafond, `max_epics_actifs: 2`. Les autres sont en collecte, en suivi ou abandonnés.
- **l'utilisateur valide chaque passage de phase.** Claude propose, l'utilisateur décide ; aucune phase ne change sans sa validation.
- **Faire sans attendre ce qui est évident et réversible.** Quand Claude est suffisamment sûr, il agit puis résume ce qu'il a fait : création d'un domaine ou d'une fiche en `collecting`, documents de `docs/`, retours d'usage, messages, petites maintenances. Tout est dans Git, donc réversible. N'attendent la validation de l'utilisateur que les passages de phase, les choix qui changent son objectif et ce qui ne se défait pas (suppression, envoi hors du dépôt).
- **La continuité est dans les fiches, pas dans les conversations.** Une conversation peut être abandonnée sans rien perdre.
- **Ce qui n'entre jamais dans la mémoire** : secrets (mots de passe, clés, jetons), données internes d'un employeur ou d'un client, données personnelles de tiers. Le dépôt est privé, mais il est copié sur chaque appareil et dans chaque session Claude. Le confidentiel nécessaire va dans le Drive, lié et jamais copié.
- **Pas d'inbox pour ce qui passe par Claude.** Une conversation range directement à sa place dans le domaine.
- **Claude tient la mémoire.** Claude écrit `domains/` et le cadre en suivant le rituel ; il récupère toujours `main` avant d'écrire et de pousser.
- **`linkedin/` est un point de stockage, à côté de `domains/`.** La collecte LinkedIn (agent `linkedin-collect`, lancé depuis la conversation HOME) y dépose les posts enregistrés, classés par domaine, et inscrit chacun au registre `linkedin/registre.md` : un post inscrit n'est jamais réimporté, même déplacé ou supprimé. Le HOME range ensuite un domaine, à la demande de l'utilisateur, dans `domains/<Domaine>/docs/biblio/` avec `_memory_engine/bin/linkedin.py move <Domaine>` (`pending` dit ce qui reste). Hors de la collecte et du rangement, Claude ne le lit pas à l'ouverture et n'y écrit pas ; on ne fait aucun lien vers `linkedin/`. La collecte ne remonte pas avant la première collecte : elle part des posts enregistrés les plus récents. Méthode : [[Méthode de rangement des sources]] ; voir aussi le Guide, section « Étendre le système ».

## Correspondances
| Claude | Dépôt |
|---|---|
| Projet Claude « X » | `domains/X/` (même nom exact) |
| Conversation « Y » | `domains/X/epics/Y.md` (même nom exact) |
| Conversation « HOME » | fichiers racine : `HOME.md`, `SESSIONS.md`, `README.md`, `CLAUDE.md` |

Exemple : le projet Claude « MyCareer » et sa conversation « 01-CV » correspondent à `domains/MyCareer/epics/01-CV.md`. Renommer l'un impose de renommer l'autre.

Une conversation ne traite qu'un seul epic. Si un epic se poursuit dans une nouvelle conversation, celle-ci reprend le même nom et `session` prend son lien.

`_memory_engine/` contient tout l'opérationnel du moteur : règles, skill et prompts, agents, scripts, modèle, historique des versions. Le travail sur le système (epics, apprentissages, manques, idées, conception, références) est un domaine comme les autres : [[domains/MyMemoryEngine/Readme|MyMemoryEngine]].

## Structure complète
```
README.md                    racine : description de la mémoire, ce qu'elle est et comment elle marche
HOME.md                      racine : tableau de bord de la conversation HOME (priorités, accès, limites, messages)
SESSIONS.md                  racine : epics en cours et lien vers leur session Claude, généré par script
REVUE.md                     racine : revue hebdomadaire, réécrite chaque samedi par la tâche planifiée
CLAUDE.md                    contrat court, lu à chaque session
_memory_engine/              le moteur : tout l'opérationnel, rien du contenu des domaines
  Conventions.md             règles, source unique
  CHANGELOG.md               historique des versions du moteur
  skills/memory-engine/      source du skill (SKILL.md, prompts/ des sous-commandes), à déployer sur le compte
  skills/content-review/  skill métier de relecture (SKILL.md, grilles dans checklists/), en inner-sourcing
  skills/second-brain/    skill métier des sources de connaissance (Building a Second Brain), en inner-sourcing
  agents/                    source des agents (linkedin-collect), à déployer dans .claude/agents/
  bin/                       scripts des opérations régulières (sessions.py génère SESSIONS.md)
  model/example/             domaine de référence et espace de test
  standards/                 standards du moteur (standard-standard.md : écrire un standard)
domains/
  <Domaine>/                 un par projet Claude
    Readme.md                fiche domaine
    epics/
    docs/
  MyMemoryEngine/            le système lui-même, premier domaine
linkedin/                    point de stockage des posts LinkedIn par domaine (agent linkedin-collect) et registre.md, rangés ensuite dans docs/biblio/
.claude/agents/              agents déployés (copie de _memory_engine/agents/, emplacement imposé par Claude Code)
```

## Structure d'un domaine
```
domains/<Domaine>/
  Readme.md                  fiche domaine (seul fichier lu au démarrage ; affichée par GitHub)
  epics/                  un fichier par epic, rien d'autre
    <Conversation>.md
  docs/                      tous les autres documents, bruts ou générés, dont References.md (sources externes du domaine)
    biblio/                  sources externes rangées (posts LinkedIn), consolidées progressivement
```
Tout sauf la fiche est créé au premier besoin. Un domaine réduit à sa fiche est un état valide.

La fiche domaine sert à l'utilisateur et à Claude pour lancer un epic et mesurer l'atteinte des objectifs. Frontmatter : `type: domaine`, `carnet` (facultatif : lien de la **conversation Carnet** du domaine, conversation Claude hors epic où l'utilisateur pose ses questions et prend ses notes sans fiche ; listée dans [[SESSIONS]]), `langue` (langue des documents écrits par Claude dans `docs/` : `fr` par défaut, `en`…), `maj`. En tête, une section **Cadrage** facultative : les instructions de comportement pour Claude dans tout epic du domaine, en copie des instructions du projet Claude (les deux textes changent ensemble) ; elle est lue et appliquée avant le reste. Puis trois parties :
1. **État de l'art** : raison d'être, situation, apprentissages par epic avec leurs remarques annexes (une revue facultative peut produire un document dans `docs/`), tableau des epics (phase, prochaine action), et une ligne **Next** pour l'epic suivant. C'est ce que le lancement présente.
2. **Manques et idées** : manques du domaine avec leur sévérité (haute, moyenne, basse), laissés ouverts ; idées en une ligne chacune, avec leur difficulté (faible, moyenne, forte) et un incrément au format PDCA (Plan → Do → Check → Act).
3. **Bon à savoir** : le minimum à ne pas ignorer (règles, limites, cadre, documents clés, lien vers `docs/References.md`) ; pas fait pour être lu.

En fin de Readme, une section **Messages** reçoit les messages des autres domaines et de HOME (voir « Relations entre domaines ») ; elle est créée au premier message et retirée quand elle est vide.

**Relations entre domaines**
- **Lecture** : tout domaine peut lire les autres, en lecture seule ; Claude le dit en une ligne quand il le fait.
- **Message** : HOME, un domaine ou un epic peut écrire à un autre domaine, et un domaine à HOME, par une ligne dans la section **Messages** en fin du Readme du destinataire (`HOME.md` pour HOME) : `- AAAA-MM-JJ — de X/Y : message`. Pas d'inbox ailleurs ; rien d'autre n'est modifié chez le destinataire.
- **Lecture obligatoire** : à chaque reprise de conversation dans un epic du domaine (et dans HOME pour `HOME.md`), Claude lit la section Messages et présente chaque message ; l'utilisateur décide de ce qu'il devient (idée, manque, Bon à savoir, document, action de l'epic, ou rien) ; le message traité est retiré de la section.
- **Rôles** : HOME s'occupe de l'équilibre et du focus global ; chaque domaine s'occupe de lui-même. Une question sur l'ensemble du brain (priorités, activité, dispersion, équilibre entre domaines) relève de HOME et de la revue hebdomadaire : dans une conversation de domaine, Claude la renvoie à HOME en une ligne, avec le lien vers `REVUE.md`, et n'y répond sur place que si l'utilisateur insiste.

Cette forme est un prérequis du closing : à la fin d'un closing, le Readme du domaine la respecte. Le modèle [[_memory_engine/model/example/Readme|Exemple]] sert de référence.

### Version du système
- **Seul le système porte une version**, `majeur.mineur.correctif`, dans le frontmatter de ce fichier et dans [[CHANGELOG]]. Les domaines n'ont pas de version : ni dans leur Readme, ni dans leur tableau d'epics.
- Au lancement d'un epic de MyMemoryEngine, Claude propose la version du système visée (correctif, mineur ou v6, voir « Faire évoluer le système ») ; elle va dans le frontmatter de la fiche (`version`). Les epics des autres domaines n'ont pas de `version`.
- À la fin d'un closing d'epic MyMemoryEngine (passage en `monitoring`), le système prend la version de l'epic : `version` de ce fichier et ligne du CHANGELOG.
- Une maintenance publiée incrémente le correctif (5.0 → 5.0.1) de la même façon. Un epic repart du mineur ou du majeur suivant (5.0.1 → 5.1).

## Documents (docs/)
- **Seuls les epics ont leur répertoire** (`epics/`) ; tout le reste du domaine va dans `docs/`.
- `docs/` accepte les documents tels quels, bruts (notes importées, articles, images) ou générés par Claude ; sous-dossiers permis.
- **Écrire dans `docs/` sans validation de phase** : `docs/` est la mémoire du domaine. La validation de phase couvre la fiche epic et le Readme, pas `docs/`. Dès que la fiche existe (`collecting` ou après), Claude crée ou enrichit un document de `docs/` quand l'utilisateur le demande ou que le travail le produit, le commite et le signale en une ligne.
- **Standards** : un standard est la meilleure façon connue de faire une tâche, au sens Lean. Il s'écrit en suivant [[standard-standard]] (`_memory_engine/standards/`), qui sert aussi de modèle : une page, le geste, un « bon » visible, un propriétaire, révisé par PDCA, sans les cas. Fichier `standard-<tâche>.md` dans `docs/` du domaine ; frontmatter `type: standard`, `proprietaire`, `revision` (pas `version`, réservée au système), `maj`.
- **Import de contexte brut** : l'utilisateur peut déposer des fichiers dans `docs/`. Ce n'est pas une inbox : Claude les prend comme des documents du domaine, sans les trier ni les signaler.
- **Bibliographie (`docs/biblio/`)** : les sources externes du domaine, rangées depuis un point de stockage (aujourd'hui `linkedin/`), texte source et URL intacts, un post dans un seul domaine. Méthode Building a Second Brain ([[Méthode de rangement des sources]]) : rien n'est résumé au rangement ; un epic qui se sert d'une note y ajoute une couche de consolidation progressive (gras, `<mark>`, résumé en tête séparé du texte source), et une note de concept dans `docs/` quand plusieurs sources se rejoignent. `References.md` renvoie à `docs/biblio/` sans lister ses notes.
- Un document généré dans un epic est lié depuis la section **Documents** de la fiche epic.
- Frontmatter recommandé pour les documents écrits par Claude : `type: doc`, `domaine`, `maj`, et `verifie: AAAA-MM-JJ` pour les faits qui vieillissent (matériel, prix, règles, versions). Les documents bruts restent tels quels.
- Jamais de doublon : on enrichit un document existant plutôt que d'en créer un second sur le même sujet.

## Fiche epic
Sections fixes, dans l'ordre du modèle (`_memory_engine/model/example/epics/Exemple d'epic.md`, qui fait foi) : **Objectif** (une phrase, résultat visible) · **Critères de succès** (2 à 4 critères vérifiables, posés au lancement, vérifiés au closing) · **Cohérence** (verdict du check de cohérence au lancement, une ligne par point tranché) · **État** (où on en est) · **Prochaine action** (une seule, physique, faisable en une session) · **Journal** (une ligne datée par conversation) · **Documents** (documents de `docs/` produits ou utilisés) · **Bilan** (ajouté à la session de closing : mesure du succès, issue, renvoi aux sections Apprentissages et Manques du Readme) · **Annexe : mémoire de la session** (ajoutée au closing, en fin de fiche : besoin, décisions et raisons, mise en œuvre, points ouverts). Une fiche peut ajouter ses propres sections (brief de collecte, décisions) entre État et Journal.

Frontmatter : `type: epic`, `domaine`, `phase`, `poids` (rang de l'epic parmi tous ceux du brain, entier de 0 à 1000, 0 = le plus important, à la façon du rank de Jira : on laisse de l'espace, 100, 200, 300…, pour insérer un epic entre deux ; obligatoire en collecte et en phase active, [[SESSIONS]] est trié dessus), `version` (seulement pour un epic de MyMemoryEngine : version du système visée), `langue` (seulement si les livrables de l'epic ne sont pas dans la langue du domaine), `maj: AAAA-MM-JJ`, `session` (lien pour rouvrir la dernière session Claude qui a porté l'epic, `https://claude.ai/code/session_…` ; vide tant qu'aucune session ne l'a ouvert).

La session se retrouve de trois façons : `session` dans la fiche, [[SESSIONS]] pour les epics en cours, et la ligne `Claude-Session:` en fin de chaque message de commit.

### Cycle de vie d'un epic
Chaque phase se termine par une validation obligatoire de l'utilisateur.

| Phase | Ce qu'on y fait | Validation de l'utilisateur pour en sortir |
|---|---|---|
| `collecting` | Réunir le contexte, rédiger le brief et les questions de lancement ; pour un epic déjà avancé, état reconstitué et inventaire des livrables existants ; rien d'autre n'est modifié | Le brief est complet ; il demande le lancement |
| `launching` | Présenter l'état de l'art du domaine, vérifier l'epic actif, situer l'epic parmi les idées ou le challenger, poser objectif, critères de succès et prochaine action (et version du système visée pour un epic de MyMemoryEngine) ; check de cohérence domaine ↔ epic | Objectif, critères, prochaine action, version visée (MyMemoryEngine) et verdict de cohérence validés |
| `running` | Travailler ; une grande étape à chaque décision, résultat ou nouvelle prochaine action | L'objectif semble atteint, ou il demande d'arrêter : passage au closing |
| `closing` | Session d'apprentissage en sept étapes (voir Rituel) | Chaque étape, puis la décision finale |
| `monitoring` | Epic terminé ; petites évolutions de maintenance sur demande | Chaque micro-évolution avant son commit |
| `abandonne` | Hors cycle : arrêt décidé, raison notée au Journal | Décision de l'utilisateur |

- Epics actifs : voir le principe « Finir avant d'ouvrir ». Plusieurs epics peuvent être en `collecting` ou en `monitoring`. Sur tout le brain, il n'y a pas de plafond fort : c'est l'ordre des epics entre eux (`poids`) qui compte ; `_memory_engine/bin/sessions.py` alerte, sans bloquer, au-delà de cinq epics actifs.
- Un closing interrompu par un manque de l'epic revient en `running` ; un epic mis en attente revient en `collecting`.
- [[SESSIONS]] liste les epics en `collecting`, `launching`, `running` et `closing`, puis, à part, ceux en `monitoring` (section « En maintenance »).

## Rituel de conversation
Le déroulé est dans le skill, source unique de la procédure : `_memory_engine/skills/memory-engine/SKILL.md` (démarrage, collecting, launching et check de cohérence, running, closing en sept étapes, maintenance, retours d'usage, conversation HOME, revue hebdomadaire, sous-commandes). Les règles de ce fichier priment sur lui. Trois règles de conduite s'y ajoutent :
- **Une question à la fois** : quand Claude a besoin de précisions, il pose une seule question par message, en annonçant où on en est (« point 1/9 »). Il peut présenter d'abord tout le contexte en un bloc, mais ne pose ensuite qu'une question. Cela vaut aussi pour le lancement, le check de cohérence et le closing.
- **Ce qui n'est pas stocké** : la conversation elle-même. Seule la synthèse compte ; elle doit se suffire sans le fil.
- **Hors epic** : une question posée dans un domaine sans epic se termine par un document dans `docs/`, une idée dans la fiche domaine, ou la création d'un epic en `collecting`.

## Nommage
- Dossiers de structure en anglais et en minuscules : `domains/`, `epics/`, `docs/`, `_memory_engine/`, `_memory_engine/bin/`, `linkedin/`.
- Fichiers de structure aux noms fixes : `Readme.md` et `docs/References.md` dans chaque domaine ; `README.md`, `HOME.md`, `SESSIONS.md` et `CLAUDE.md` à la racine.
- Un dossier de domaine porte exactement le nom de son projet Claude. Ce nom s'écrit sans espace ni accent, en mots accolés avec majuscules (`ProductManagement`) : si le projet Claude a une espace, on le renomme avant de créer le dossier.
- Une fiche epic porte exactement le nom de sa conversation Claude (par exemple `01-CV.md`) ; son Objectif dit le résultat attendu.
- Documents de `docs/` : nom libre pour les documents importés ; pour ceux que Claude écrit, un titre en clair, dans la langue du document, avec espaces et majuscule initiale (`Revue de cohérence v5.0.md`).
- Langue : les fiches (Readme, fiches epic) sont toujours en français ; un document écrit par Claude suit la `langue` de la fiche epic, sinon celle du Readme, sinon `fr`. Les documents bruts gardent leur langue.
- Frontmatter `maj` à chaque modification.

## Format ouvert
Pour qu'un site statique ou une application de lecture puisse s'ajouter plus tard sans migration :
- Markdown standard, une note par fichier, extension `.md`.
- Métadonnées uniquement dans le frontmatter YAML (`type`, `domaine`, `phase`, `version`, `langue`, `maj`, `verifie`, `session`, `poids`, `tags` ; pour un standard, `proprietaire` et `revision`).
- `tags` : facultatif, pour les documents de `docs/` seulement (pas les fiches ni les Readme, déjà classés par phase et domaine) ; liste YAML de mots en minuscules (`tags: [lean, organisation]`), lue par Obsidian et par un futur site statique ; chaque domaine choisit ses tags, sans vocabulaire commun imposé.
- Liens entre notes en `[[Nom de la note]]`, sans chemin ; les noms de fichiers sont donc uniques dans tout le dépôt. Exception : `Readme.md` et `References.md`, présents dans chaque domaine, se lient par leur chemin : `[[domains/X/Readme|X]]`. Le `README.md` de la racine se cite en clair ou par un lien Markdown standard.
- **Jamais de `|` dans une cellule de tableau** : la barre coupe la colonne et rend le tableau illisible. Dans une ligne de tableau, pas de lien à alias `[[chemin|texte]]` : écrire un lien Markdown standard, `[X](domains/X/Readme.md)` (chemin relatif au fichier, espaces en `%20`). Un `|` de texte s'écrit `\|`. Le script `_memory_engine/bin/sessions.py` le vérifie.
- Pas de syntaxe propre à un outil (requêtes de plugin, blocs spéciaux) dans le contenu.
- **Documents lourds dans Google Drive** : le dépôt ne garde que du markdown (et de petites images si besoin). Ce qui est lourd ou n'a pas sa place dans GitHub (PDF, documents « ne pas diffuser », raccourcis vers des fichiers partagés) vit dans le Drive partagé de la mémoire, au même chemin que dans le dépôt (`domains/<Domaine>/docs/`), et n'est jamais copié dans le dépôt. Chaque fichier Drive utilisé par un epic est lié depuis la section **Documents** de sa fiche ; le lien vers le dossier Drive du domaine va dans le **Bon à savoir** du Readme. Le Drive n'est pas lu au démarrage : Claude l'ouvre, par le connecteur Google Drive, seulement quand un epic en a besoin.

## Rangement
- Une seule tâche planifiée : la **revue hebdomadaire**, le samedi matin (ci-dessous). Pour le reste, [[SESSIONS]] est régénéré par chaque session, à chaque changement de phase et à chaque grande étape, avec `_memory_engine/bin/sessions.py` (jamais à la main).
- **Revue de cohérence des domaines** (à la demande, sous-commande `/memory-engine revue-domaines`) : déroulé dans le prompt `_memory_engine/skills/memory-engine/prompts/revue-domaines.md` ; décisions notées dans `domains/MyMemoryEngine/docs/Cohérence des domaines.md`, créé à la première revue ; une fusion, un renommage ou une création de domaine devient une idée de MyMemoryEngine, jamais un epic.
- **Revue hebdomadaire** (tâche planifiée du samedi matin, ou à la demande depuis HOME) : déroulé dans le prompt `_memory_engine/skills/memory-engine/prompts/revue-hebdomadaire.md`. Elle constate sans décider : messages encore en attente par domaine, résumés ; epics actifs dans l'ordre du poids ; avancées de la semaine d'après les commits ; activité comparée aux priorités ; dispersion ; signaux (`sessions.py`, collecte LinkedIn, notes LinkedIn à ranger, retours d'usage). Elle écrit `REVUE.md` à la racine, réécrit chaque semaine.
- La mise au carré d'un domaine se fait à la demande, dans une conversation de ce domaine.
- Le rangement automatique (liens cassés, doublons, epics sans mise à jour, documents à revérifier) est une piste de [[domains/MyMemoryEngine/Readme|MyMemoryEngine]].

## Faire évoluer le système
1. Tester la modification dans `_memory_engine/model/`.
2. Mettre à jour ce fichier et incrémenter `version` :
   - **correctif** (5.1.3 → 5.1.4) pour tout ce qui se traite sans epic : maintenance, refactoring ou petite fonction nouvelle, jusqu'à une dizaine de commits et sans recherche ;
   - **mineur** (5.2…) pour une évolution compatible qui demande un epic, de la recherche et plus d'une dizaine de commits (par exemple la collecte LinkedIn) : les domaines existants restent valides sans modification ; les étapes ne sont pas planifiées à l'avance ;
   - **v6** pour ce que la 5 ne peut pas porter : tout ce qui touche des tiers (multi-utilisateurs, agent qui parle à quelqu'un d'autre) et exige une vraie protection des données ; structure, noms ou outillage à migrer dans les domaines.
3. Noter l'évolution dans `_memory_engine/CHANGELOG.md`, seul historique des versions.
4. Propager aux domaines dans un commit dédié, préfixé `systeme : v<N>`, qui ne contient que les adaptations de forme et jamais de changement de contenu.
5. Mettre à jour le skill dans `_memory_engine/skills/memory-engine/`, puis le **déployer** : Claude présente la mise à jour, l'utilisateur l'accepte, et le skill déployé est utilisable par Claude. C'est le seul terme employé, jamais « carte » ni « proposition de skill ».
6. Un agent se modifie dans `_memory_engine/agents/`, puis se **déploie** par copie à l'identique dans `.claude/agents/` (emplacement imposé par Claude Code), dans le même commit ; `_memory_engine/bin/sessions.py` refuse un agent non déployé.
7. **Inner-sourcing des skills métier** : tout domaine peut contribuer à un skill métier de `_memory_engine/skills/` (aujourd'hui `content-review`), à la demande de l'utilisateur, avec ce qu'il a appris lui-même. La contribution ajoute une ligne au Journal de `_memory_engine/CHANGELOG.md` (date, origine `X/Y`, ce qui change), ne change pas la version du moteur, et se termine par une demande de déploiement du skill : l'utilisateur le revoit à ce moment-là. Le moteur (`memory-engine`, ce fichier, `bin/`, `agents/`, `model/`) reste réservé aux epics de MyMemoryEngine.
