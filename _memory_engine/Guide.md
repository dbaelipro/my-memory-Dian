---
type: systeme
maj: 2026-12-11
---
# Guide

%% Le détail derrière le README : comment ça marche, la structure, les choix d'architecture, les extensions et les limites. Les règles elles-mêmes sont dans [[Conventions]]. %%

## 1. Ce que ça fait

Les conversations avec une IA produisent beaucoup de contexte, et presque tout s'évapore : la conversation suivante repart de zéro, les décisions se perdent, les epics restent ouverts. MyMemoryEngine part d'une idée simple : **la continuité vit dans des fichiers, pas dans les conversations.**

- Chaque **domaine** (une passion, une compétence, un sujet au long cours) a sa fiche : où on en est, ce qu'on a appris, ce qui manque, les idées.
- Chaque **epic** a sa fiche : objectif, critères de succès, état, une seule prochaine action, un journal.
- Chaque **conversation Claude** est reliée à un epic. Elle charge le minimum de contexte à l'ouverture, écrit sa synthèse à chaque grande étape, et peut être abandonnée sans rien perdre.
- Les **sources externes** (articles, talks, posts) se rangent dans `docs/biblio/` du domaine où elles servent, selon Building a Second Brain : rien n'est résumé d'avance, un epic qui se sert d'une note y ajoute une couche (gras, surlignage, résumé), et une idée qui revient dans plusieurs sources devient une note de concept.
- Un epic ne se ferme jamais sans **closing** : mesure du succès, apprentissages, manques, mise à jour de la fiche du domaine. C'est là que la mémoire se consolide.

## 2. Comment ça marche

### Trois correspondances

| Dans Claude | Dans le dépôt |
|---|---|
| Un projet Claude « X » | Un domaine : `domains/X/` |
| Une conversation « Y » dans cet epic | Une fiche epic : `domains/X/epics/Y.md` |
| La conversation « HOME » | Les fichiers racine : `HOME.md` (tableau de bord), `SESSIONS.md`, `README.md`, `CLAUDE.md` |

Les noms sont identiques des deux côtés : c'est le seul lien, et il suffit. Claude ne voit pas le nom de la conversation, donc chaque conversation démarre par la commande du skill suivie du nom de l'epic (par exemple `/memory-engine 01-PremierProjet`).

### Le cycle de vie d'un epic

```mermaid
flowchart LR
  C["collecting · réunir le contexte, rédiger le brief"] --> L["launching · objectif, critères, prochaine action, check de cohérence"]
  L --> R["running · travailler, un commit par grande étape"]
  R --> CL["closing · succès, apprentissages, manques, consolidation"]
  CL --> M["monitoring · terminé, petite maintenance"]
  CL -. "mis en attente" .-> C
  CL -. "manque de l'epic" .-> R
```

- **Vous validez chaque passage de phase.** Claude propose, vous décidez.
- **Un seul epic actif par domaine** (launching, running ou closing). Finir avant d'ouvrir.
- **Une question à la fois** : quand Claude a besoin de précisions, il pose une seule question et annonce où il en est (« point 2/5 »).

### Ce qui se passe à chaque grande étape

1. Claude met à jour la fiche epic (état, prochaine action, journal) et, si besoin, la fiche du domaine.
2. Il régénère `SESSIONS.md` avec `_memory_engine/bin/sessions.py`, qui vérifie aussi la mémoire (un seul epic actif par domaine, lien de session renseigné, tableaux lisibles).
3. Il récupère `main`, fait un commit dont le message se termine par le lien de la session Claude, et pousse.

La conversation elle-même n'est jamais stockée : seule la synthèse compte, et elle doit se suffire.

### Les domaines se parlent sans se mélanger

Un domaine peut lire les autres, en lecture seule. Pour leur écrire, il ajoute une ligne dans la section **Messages** en fin du Readme du destinataire (ou de `HOME.md` pour HOME). À la reprise suivante dans ce domaine, Claude présente chaque message, vous décidez de ce qu'il devient, et il est retiré. HOME veille à l'équilibre et au focus d'ensemble ; chaque domaine s'occupe de lui-même.

### Ce que vous voyez

- `HOME.md` : vos priorités, vos accès et les messages reçus, tenus par la conversation HOME. `README.md` décrit la mémoire.
- `SESSIONS.md` : les epics en cours, triés par `poids` (0 = le plus important), avec un lien pour rouvrir la session Claude de chacun, et les conversations Carnet des domaines.
- `REVUE.md` : la revue hebdomadaire du samedi, si vous l'avez planifiée.
- `domains/X/Readme.md` : la fiche d'un domaine, en trois parties (état de l'art, manques et idées, bon à savoir).

## 3. Structure du dépôt

```
README.md                  description de la mémoire : ce qu'elle est, installation, premiers pas, options
HOME.md                    tableau de bord de la conversation HOME : priorités, accès, limites, messages
SESSIONS.md                epics en cours, triés par poids, et lien de leur session Claude (généré)
REVUE.md                   revue hebdomadaire, réécrite chaque samedi par la tâche planifiée (option)
CLAUDE.md                  contrat court, lu par Claude à chaque session
_memory_engine/            le moteur : rien de votre contenu
  Conventions.md           les règles, source unique ; elles priment sur le skill
  Guide.md                 ce guide
  CHANGELOG.md             historique des versions du moteur
  skills/memory-engine/    source du skill principal, à installer sur votre compte Claude
  skills/second-brain/     skill des sources : capture, rangement dans docs/biblio/, consolidation, recherche
  skills/content-review/   skill consommateur d'exemple : relecture de contenus avec une grille
  agents/                  agents (linkedin-collect), copiés dans .claude/agents/ pour Claude Code
  bin/sessions.py          génère SESSIONS.md et vérifie la mémoire
  standards/               standards du moteur (standard-standard.md : écrire un standard)
  bin/linkedin*.{py,js}    scripts de la collecte LinkedIn
  model/example/           domaine d'exemple : modèle et espace de test
domains/
  MyMemoryEngine/          le système lui-même : ses epics, ses retours d'usage, ses idées
  <Domaine>/
    Readme.md              fiche du domaine (seul fichier lu au démarrage)
    epics/                 une fiche par epic, rien d'autre
    docs/                  tout le reste : notes, notes de concept, documents produits, et References.md
      biblio/              sources externes du domaine, une note par source
linkedin/                  point de stockage des posts LinkedIn collectés, et registre.md ; rangés ensuite dans docs/biblio/
```

Tout est en Markdown standard, avec les métadonnées dans le frontmatter YAML et des liens `[[Nom de la note]]`. Obsidian, GitHub web ou un futur site statique lisent le dépôt sans migration.

## 4. Pourquoi cette architecture

```mermaid
flowchart TD
  subgraph CL["Claude · mobile et ordinateur"]
    DOM["Projet Claude = domaine"]
    CONV["Conversation = epic · skill"]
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
  CONV -- "phase de l'epic" --> SES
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

## 5. Étendre le système

Trois rôles, pour étendre sans toucher au noyau :

| Rôle | Ce qu'il fait | Où il écrit |
|---|---|---|
| Noyau | Claude, avec le skill : tient la mémoire | `domains/` et les fichiers racine, seul |
| Source | Alimente la mémoire (posts enregistrés, articles, marque-pages) | Son propre dossier, point de stockage à côté de `domains/` ; le rangement, lancé depuis HOME, le verse ensuite dans `docs/biblio/` |
| Skill consommateur | Utilise la mémoire pour une tâche (revue, rédaction) | Rien, ou via le rituel de grande étape |

Une source qui disparaît laisse la mémoire intacte. Une source peut tourner sur un agent à modèle léger, avec son prompt versionné dans le dépôt.

Trois extensions sont livrées en exemple :
- **La collecte LinkedIn** (source) : l'agent `linkedin-collect`, lancé depuis la conversation HOME, lit vos posts enregistrés par Claude dans Chrome (ordinateur allumé), les classe par domaine et les dépose dans `linkedin/`, une note par post, et inscrit chaque post vu au registre `linkedin/registre.md` pour ne jamais le réimporter. Le rangement (`linkedin.py move <Domaine>`) les déplace ensuite dans `docs/biblio/`, où ils deviennent des sources comme les autres.
- **Les sources** (skill `second-brain`) : capture et rangement d'un article, d'un talk, d'un Google Doc ou d'un PDF, consolidation progressive, recherche dans un domaine.
- **La relecture de contenus** (skill consommateur) : `content-review` relit un talk ou un long contenu avec une grille par type et prépare des retours pour l'auteur.

Pour faire évoluer le moteur : tester dans `_memory_engine/model/`, mettre à jour les Conventions, noter la version dans le CHANGELOG, puis réinstaller le skill.

## 6. Limites connues

- Chaque conversation doit être une session avec le dépôt attaché : pas de mémoire en chat simple.
- Claude ne voit pas le nom de la conversation : il faut le donner en argument de la commande.
- Le skill existe en deux copies (dépôt et compte Claude) : chaque changement est à réinstaller.
- Deux conversations qui écrivent en même temps doivent rejouer leurs commits avant de pousser.
- Une conversation ne voit pas les autres : une clôture oubliée se rattrape grâce à `SESSIONS.md`, pas automatiquement.
- La lecture confortable (recherche, graphe) passe par GitHub ou Obsidian ; rien de dédié.
- Pas de rangement automatique (liens cassés, doublons, epics oubliés) : c'est la prochaine étape naturelle.
- Usage personnel uniquement : rien ici ne protège des données de tiers.
