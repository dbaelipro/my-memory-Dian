# MyMemoryEngine

Une mémoire personnelle tenue par Claude, rangée par domaine, pour finir ses projets un par un.

Pas de serveur, pas de base de données, pas d'application à installer : un dépôt GitHub privé en Markdown, des règles écrites dans le dépôt, et un skill Claude qui les applique. Claude lit la mémoire au début de chaque conversation, la met à jour à chaque étape et fait un commit. Vous retrouvez tout dans Git, sur ordinateur comme sur mobile, avec ou sans Claude.

> Ce dépôt est un **modèle** : l'architecture vide, trois domaines d'exemple pour un CTO (`MyCareer`, `TechEngineering`, `PersonalTrips`) et le tableau de bord de la conversation Master, en fin de page. Créez le vôtre avec « Use this template », gardez-le privé, puis suivez « Démarrer » ci-dessous.

---

## 1. Ce que ça fait

Les conversations avec une IA produisent beaucoup de contexte, et presque tout s'évapore : la conversation suivante repart de zéro, les décisions se perdent, les projets restent ouverts. MyMemoryEngine part d'une idée simple : **la continuité vit dans des fichiers, pas dans les conversations.**

- Chaque **domaine** (une passion, une compétence, un sujet au long cours) a sa fiche : où on en est, ce qu'on a appris, ce qui manque, les idées.
- Chaque **projet** a sa fiche : objectif, critères de succès, état, une seule prochaine action, un journal.
- Chaque **conversation Claude** est reliée à un projet. Elle charge le minimum de contexte à l'ouverture, écrit sa synthèse à chaque grande étape, et peut être abandonnée sans rien perdre.
- Un projet ne se ferme jamais sans **closing** : mesure du succès, apprentissages, manques, mise à jour de la fiche du domaine. C'est là que la mémoire se consolide.

## 2. Comment ça marche

### Trois correspondances

| Dans Claude | Dans le dépôt |
|---|---|
| Un projet Claude « X » | Un domaine : `domains/X/` |
| Une conversation « Y » dans ce projet | Une fiche projet : `domains/X/projects/Y.md` |
| La conversation « Master » | Les fichiers racine : `README.md`, `SESSIONS.md`, `CLAUDE.md` |

Les noms sont identiques des deux côtés : c'est le seul lien, et il suffit. Claude ne voit pas le nom de la conversation, donc chaque conversation démarre par la commande du skill suivie du nom du projet (par exemple `/memory-engine 01-PremierProjet`).

### Le cycle de vie d'un projet

```mermaid
flowchart LR
  C["collecting · réunir le contexte, rédiger le brief"] --> L["launching · objectif, critères, prochaine action, check de cohérence"]
  L --> R["running · travailler, un commit par grande étape"]
  R --> CL["closing · succès, apprentissages, manques, consolidation"]
  CL --> M["monitoring · terminé, petite maintenance"]
  CL -. "mis en attente" .-> C
  CL -. "manque du projet" .-> R
```

- **Vous validez chaque passage de phase.** Claude propose, vous décidez.
- **Un seul projet actif par domaine** (launching, running ou closing). Finir avant d'ouvrir.
- **Une question à la fois** : quand Claude a besoin de précisions, il pose une seule question et annonce où il en est (« point 2/5 »).

### Ce qui se passe à chaque grande étape

1. Claude met à jour la fiche projet (état, prochaine action, journal) et, si besoin, la fiche du domaine.
2. Il régénère `SESSIONS.md` avec `_memory_engine/bin/sessions.py`, qui vérifie aussi la mémoire (un seul projet actif par domaine, lien de session renseigné, tableaux lisibles).
3. Il récupère `main`, fait un commit dont le message se termine par le lien de la session Claude, et pousse.

La conversation elle-même n'est jamais stockée : seule la synthèse compte, et elle doit se suffire.

### Ce que vous voyez

- `README.md` : vos priorités et vos domaines, tenus par la conversation Master.
- `SESSIONS.md` : les projets en cours, avec un lien pour rouvrir la session Claude de chacun.
- `domains/X/Readme.md` : la fiche d'un domaine, en trois parties (état de l'art, manques et idées, bon à savoir).

## 3. Démarrer

Prérequis : un compte GitHub, un abonnement Claude qui donne accès à Claude Code (web, ordinateur ou mobile) avec le dépôt attaché, et l'application GitHub de Claude installée sur votre dépôt.

1. **Créez votre dépôt** depuis ce modèle, en **privé**.
2. **Installez le skill** : téléversez `_memory_engine/skills/memory-engine/` dans les skills de votre compte Claude. Les sessions chargent les skills du compte, pas ceux du dépôt.
3. **Créez un projet Claude par domaine**, avec un nom sans espace ni accent (`MyCareer`, `TechEngineering`). Attachez-y votre dépôt.
4. **Ouvrez une première conversation** dans ce projet, nommée comme le projet que vous voulez mener (`01-PremierProjet`), et lancez `/memory-engine 01-PremierProjet`. Claude propose de créer le domaine à partir de `_memory_engine/model/example/`, puis la fiche projet en `collecting`.
5. **Ouvrez une conversation « Master »** pour tenir `README.md` : demandez-lui de retirer cette présentation, de supprimer les trois domaines d'exemple, et de garder le tableau de bord en fin de page avec vos propres priorités.

Commencez par un seul domaine et un seul projet. Le système se juge à la fin du premier closing, pas avant.

## 4. Structure du dépôt

```
README.md                  cette présentation, puis le tableau de bord (tenu par la conversation Master)
SESSIONS.md                projets en cours et lien de leur session Claude (généré)
CLAUDE.md                  contrat court, lu par Claude à chaque session
_memory_engine/            le moteur : rien de votre contenu
  Conventions.md           les règles, source unique ; elles priment sur le skill
  CHANGELOG.md             historique des versions du moteur
  skills/memory-engine/    source du skill principal, à installer sur votre compte Claude
  skills/content-review/   skill consommateur d'exemple : relecture de contenus avec une grille
  agents/                  agents (linkedin-collect), copiés dans .claude/agents/ pour Claude Code
  bin/sessions.py          génère SESSIONS.md et vérifie la mémoire
  bin/linkedin*.{py,js}    scripts de la collecte LinkedIn
  model/example/           domaine d'exemple : modèle et espace de test
domains/
  MyMemoryEngine/          le système lui-même : ses projets, ses retours d'usage, ses idées
  <Domaine>/
    Readme.md              fiche du domaine (seul fichier lu au démarrage)
    References.md          sources externes
    projects/              une fiche par projet, rien d'autre
    docs/                  tout le reste : notes, documents produits, imports bruts
linkedin/                  source brute : posts LinkedIn enregistrés, classés par domaine
```

Tout est en Markdown standard, avec les métadonnées dans le frontmatter YAML et des liens `[[Nom de la note]]`. Obsidian, GitHub web ou un futur site statique lisent le dépôt sans migration.

## 5. Pourquoi cette architecture

```mermaid
flowchart TD
  subgraph CL["Claude · mobile et ordinateur"]
    DOM["Projet Claude = domaine"]
    CONV["Conversation = projet · skill"]
    DOM --> CONV
  end

  subgraph GH["Dépôt GitHub privé · source unique, historique Git"]
    REG["CLAUDE.md · _memory_engine/ : Conventions, skill, scripts"]
    SES["SESSIONS.md · généré"]
    MD["domains/ · Readme, projects, docs"]
  end

  subgraph LEC["Consultation · facultative"]
    APP["GitHub web et mobile"]
    OBS["Obsidian · plugin Git"]
  end

  DRV["Google Drive · documents lourds ou confidentiels"]

  CONV -. "lit les règles" .-> REG
  CONV <-- "lit · écrit · commit sur main" --> MD
  CONV -- "phase du projet" --> SES
  MD --> APP
  MD <--> OBS
  CONV -. "lit à la demande" .-> DRV
```

Les contraintes de départ : pas de serveur à maintenir, tout depuis Claude y compris sur mobile, l'historique de chaque modification avec retour arrière, un format ouvert lisible sans Claude.

Six options ont été étudiées avant de retenir la plus simple :

| Option | Pourquoi elle a été écartée |
|---|---|
| Obsidian au centre, serveur MCP local | L'ordinateur doit rester allumé, rien sur mobile, pas d'historique |
| Obsidian Sync et pont Git sur l'ordinateur | L'ordinateur reste le pont ; deux synchronisations à faire cohabiter |
| Serveur MCP distant sur une petite VM | Une machine à maintenir et à sécuriser |
| Cloud Function ou Cloud Run comme serveur MCP | Un serveur à écrire, sans gain sur l'accès direct de Claude au dépôt |
| Base de données ou stockage cloud | Perte de l'historique d'ensemble et du format ouvert ; une mémoire de quelques centaines de notes n'a pas besoin de requêtes à grande échelle |
| **Dépôt GitHub privé, Claude écrit directement** | **Retenue** |

Les principes qui en découlent :
- **Le dépôt est la source unique.** Tout le reste (GitHub, Obsidian, fichiers du projet Claude) est une vue.
- **Claude tient la mémoire**, en suivant les règles écrites dans le dépôt.
- **Les règles voyagent avec la mémoire** : `CLAUDE.md` est chargé à chaque session et renvoie aux Conventions.
- **Le lourd va ailleurs** (Google Drive, au même chemin que dans le dépôt), lu à la demande.
- **Pas de RAG pour l'instant** : à cette échelle, une fiche de domaine bien tenue charge mieux le contexte qu'un index.

## 6. Étendre le système

Trois rôles, pour étendre sans toucher au noyau :

| Rôle | Ce qu'il fait | Où il écrit |
|---|---|---|
| Noyau | Claude, avec le skill : tient la mémoire | `domains/` et les fichiers racine, seul |
| Source | Alimente la mémoire (posts enregistrés, articles, marque-pages) | Son propre dossier, à côté de `domains/`, jamais dedans |
| Skill consommateur | Utilise la mémoire pour une tâche (revue, rédaction) | Rien, ou via le rituel de grande étape |

Une source qui disparaît laisse la mémoire intacte. Une source peut tourner sur un agent à modèle léger, avec son prompt versionné dans le dépôt.

Deux extensions sont livrées en exemple :
- **La collecte LinkedIn** (source) : l'agent `linkedin-collect`, lancé depuis la conversation Master, lit vos posts enregistrés par Claude dans Chrome (ordinateur allumé), les classe par domaine et les dépose dans `linkedin/`, une note par post. Ce qui est jeté est tracé dans `linkedin/ignores.md` pour ne jamais revenir.
- **La relecture de contenus** (skill consommateur) : `content-review` relit un talk ou un long contenu avec une grille par type et prépare des retours pour l'auteur.

Pour faire évoluer le moteur : tester dans `_memory_engine/model/`, mettre à jour les Conventions, noter la version dans le CHANGELOG, puis réinstaller le skill.

## 7. Limites connues

- Chaque conversation doit être une session avec le dépôt attaché : pas de mémoire en chat simple.
- Claude ne voit pas le nom de la conversation : il faut le donner en argument de la commande.
- Le skill existe en deux copies (dépôt et compte Claude) : chaque changement est à réinstaller.
- Deux conversations qui écrivent en même temps doivent rejouer leurs commits avant de pousser.
- Une conversation ne voit pas les autres : une clôture oubliée se rattrape grâce à `SESSIONS.md`, pas automatiquement.
- La lecture confortable (recherche, graphe) passe par GitHub ou Obsidian ; rien de dédié.
- Pas de rangement automatique (liens cassés, doublons, projets oubliés) : c'est la prochaine étape naturelle.
- Usage personnel uniquement : rien ici ne protège des données de tiers.

## Licence

Apache 2.0, voir [LICENSE](LICENSE).

---

# Tableau de bord

<!-- Tenu par la conversation Master. Ce fichier pointe, il ne recopie pas : l'état et la prochaine action vivent dans les fiches. Un projet hors de cette liste ne se travaille pas tant que les priorités au-dessus ne sont pas réglées. Les lignes ci-dessous sont des exemples. -->

## Priorités
1. [MyCareer / 02-Objectifs2027](domains/MyCareer/projects/02-Objectifs2027.md) — objectifs prêts pour l'entretien annuel de janvier, en `running`.
2. [PersonalTrips / 01-Ete2027](domains/PersonalTrips/projects/01-Ete2027.md) — vols à réserver avant le 31 janvier.
3. [TechEngineering / 01-AgentsDeCode](domains/TechEngineering/projects/01-AgentsDeCode.md) — une tâche par semaine.

**À ne pas travailler tant que les priorités ne sont pas réglées** : [TechEngineering / 02-OpenTelemetry](domains/TechEngineering/projects/02-OpenTelemetry.md).

**Domaines en sommeil** (aucun projet ; sujet suivant à définir au réveil, dans leur Readme) : aucun.

**Sujets à explorer** (ni domaine ni projet ; à reprendre par la conversation Master au moment de choisir le projet suivant) :
- Un sujet qui vous intéresse, en une ligne.

## Accès
- [Projets en cours et leurs sessions Claude](SESSIONS.md)
- [Domaines](domains/)
- Rouvrir la session Claude « Master » : collez ici son lien.
- [Règles](_memory_engine/Conventions.md)
- [Modèle de domaine](_memory_engine/model/example/Readme.md)

## Limites de Claude à connaître
- Claude ne voit pas le nom de la conversation : lancez chaque conversation par `/memory-engine <projet>`, avec le nom exact du projet.
- Claude ne peut pas archiver une conversation : à la fin d'une session de closing, il vous demande de le faire.
- Le skill existe en deux copies, dans le dépôt et sur le compte Claude : après chaque changement, réinstallez-le sur le compte.
