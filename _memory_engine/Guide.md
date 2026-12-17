---
type: system
updated: 2026-12-17
---
# Guide

%% Le détail derrière le README : comment ça marche, la structure, les choix d'architecture, les extensions et les limites. Les règles elles-mêmes sont dans [[Conventions]]. %%

## 1. Ce que ça fait

Les conversations avec une IA produisent beaucoup de contexte, et presque tout s'évapore : la conversation suivante repart de zéro, les décisions se perdent, les projets restent ouverts. MyMemoryEngine part d'une idée simple : **la continuité vit dans des fichiers, pas dans les conversations.**

- Chaque **area** (une passion, une compétence, un sujet au long cours) a sa fiche : où on en est, ce qu'on a appris, ce qui manque, les idées.
- Chaque **projet** a sa fiche : objectif, critères de succès, état, une seule prochaine action, un journal.
- Chaque **conversation Claude** est reliée à un projet. Elle charge le minimum de contexte à l'ouverture, écrit sa synthèse à chaque grande étape, et peut être abandonnée sans rien perdre.
- Les **sources externes** (articles, talks, posts) se rangent dans `docs/resources/` de l'area où elles servent, selon Building a Second Brain : rien n'est résumé d'avance, un projet qui se sert d'une note y ajoute une couche (gras, surlignage, résumé), et une idée qui revient dans plusieurs sources devient une note de concept.
- Un projet ne se ferme jamais sans **closing** : mesure du succès, apprentissages, manques, mise à jour de la fiche de l'area. C'est là que la mémoire se consolide.

## 2. Comment ça marche

### Trois correspondances

| Dans Claude | Dans le dépôt |
|---|---|
| Un projet Claude « X » | Une area : `areas/X/` |
| Une conversation « Y » dans ce projet | Une fiche projet : `areas/X/projects/Y.md` |
| La conversation « Main » | Les fichiers racine : `MAIN.md` (tableau de bord), `SESSIONS.md`, `README.md`, `CLAUDE.md` |

Les noms sont identiques des deux côtés : c'est le seul lien, et il suffit. Claude ne voit pas le nom de la conversation, donc chaque conversation démarre par la commande du skill suivie du nom du projet (par exemple `/memory-engine 01-PremierProjet`).

### Le cycle de vie d'un projet

```mermaid
flowchart LR
  C["brainstorming · réunir le contexte, rédiger le brief"] --> L["organizing · objectif, critères, prochaine action, check de cohérence"]
  L --> R["running · travailler, un commit par grande étape"]
  R --> CL["closing · succès, apprentissages, manques, consolidation"]
  CL --> M["monitoring · terminé, petite maintenance"]
  CL --> X["cancelled · abandonné, avec sa raison"]
  CL -. "mis en attente" .-> C
  CL -. "manque du projet" .-> R
```

- **Vous validez chaque passage de phase.** Claude propose, vous décidez.
- **Les phases suivent le Natural Planning Model de GTD** : réunir les idées (`brainstorming`), poser raison d'être, résultat visé et critères (`organizing`), puis faire.
- **Un seul projet actif par area** (organizing, running ou closing). Finir avant d'ouvrir.
- **En attente de quelqu'un** : `waiting_for` et `waiting_since` sur la fiche ; la revue hebdomadaire relance après sept jours.
- **Une question à la fois** : quand Claude a besoin de précisions, il pose une seule question et annonce où il en est (« point 2/5 »).

### Ce qui se passe à chaque grande étape

1. Claude met à jour la fiche projet (état, prochaine action, journal) et, si besoin, la fiche de l'area.
2. Il régénère `SESSIONS.md` avec `_memory_engine/bin/sessions.py`, qui vérifie aussi la mémoire (un seul projet actif par area, lien de session renseigné, tableaux lisibles).
3. Il récupère `main`, fait un commit dont le message se termine par le lien de la session Claude, et pousse.

La conversation elle-même n'est jamais stockée : seule la synthèse compte, et elle doit se suffire.

### Les areas se parlent sans se mélanger

Une area peut lire les autres, en lecture seule. Pour leur écrire, elle ajoute une ligne dans la section **Messages** en fin du Readme du destinataire (ou de `MAIN.md` pour Main). À la reprise suivante dans cette area, Claude présente chaque message, vous décidez de ce qu'il devient, et il est retiré. Main veille à l'équilibre et au focus d'ensemble ; chaque area s'occupe d'elle-même.

### Ce que vous voyez

- `MAIN.md` : vos priorités, vos accès et les messages reçus, tenus par la conversation Main. `README.md` décrit la mémoire.
- `SESSIONS.md` : les projets en cours, triés par `weight` (0 = le plus important), avec un lien pour rouvrir la session Claude de chacun, et les conversations Home des areas.
- `REVUE.md` : la revue hebdomadaire du samedi, si vous l'avez planifiée.
- `areas/X/Readme.md` : la fiche d'une area, en trois parties (état de l'art, manques et idées, bon à savoir).

## 3. Structure du dépôt

```
README.md                  description de la mémoire : ce qu'elle est, installation, premiers pas, options
MAIN.md                    tableau de bord de la conversation Main : priorités, Inbox, accès, limites, messages
SESSIONS.md                projets en cours, triés par weight, et lien de leur session Claude (généré)
REVUE.md                   revue hebdomadaire : préparée le samedi, puis cérémonie avec vous dans Main (option)
CLAUDE.md                  contrat court, lu par Claude à chaque session
_memory_engine/            le moteur : rien de votre contenu
  Conventions.md           les principes et le renvoi vers chaque standard ; elles priment sur le skill
  settings.md              vos réglages : propriétaire, dépôt, langue, tâches ; seul fichier personnel du moteur
  Guide.md                 ce guide
  CHANGELOG.md             historique des versions du moteur
  skills/memory-engine/    source du skill principal, à installer sur votre compte Claude
  skills/second-brain/     skill des sources : capture, rangement dans docs/resources/, consolidation, recherche
  skills/personal-monitoring/  veille quotidienne : au plus trois sujets utiles aux projets en cours (option)
  skills/content-review/   skill consommateur d'exemple : relecture de contenus avec une grille
  agents/                  agents (linkedin-collect), copiés dans .claude/agents/ pour Claude Code
  bin/sessions.py          génère SESSIONS.md et vérifie la mémoire
  standards/               un standard par geste : conversation, structure, documents, projet, moteur, et standard-standard
  tests/                   scénarios de test des skills
  bin/linkedin*.{py,js}    scripts de la collecte LinkedIn
  model/example/           area d'exemple : modèle et espace de test
areas/
  MyMemoryEngine/          le système lui-même : ses projets, ses retours d'usage, ses idées
  <Area>/
    Readme.md              fiche de l'area (seul fichier lu au démarrage)
    projects/              une fiche par projet, rien d'autre
    docs/                  tout le reste : vos notes, notes de concept, documents produits
      resources/           sources externes de l'area, une note par source (Resources de PARA)
      standards/           standards de l'area : la meilleure façon connue de faire une tâche
      archives/            ce qui ne sert plus, gardé et retrouvable (Archives de PARA)
sources/
  linkedin/                registry.md (posts déjà vus) et Autres/ (posts sans area)
```

Tout est en Markdown standard, avec les métadonnées dans le frontmatter YAML et des liens `[[Nom de la note]]`. Obsidian, GitHub web ou un futur site statique lisent le dépôt sans migration.

## 4. Pourquoi cette architecture

```mermaid
flowchart TD
  subgraph CL["Claude · mobile et ordinateur"]
    DOM["Projet Claude = area"]
    CONV["Conversation = projet · skill"]
    DOM --> CONV
  end

  subgraph GH["Dépôt GitHub privé · source unique, historique Git"]
    REG["CLAUDE.md · _memory_engine/ : Conventions, skill, scripts"]
    SES["SESSIONS.md · généré"]
    MD["areas/ · Readme, projects, docs"]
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
- **Pas de RAG pour l'instant** : à cette échelle, une fiche d'area bien tenue charge mieux le contexte qu'un index.

## 5. Étendre le système

Trois rôles, pour étendre sans toucher au noyau :

| Rôle | Ce qu'il fait | Où il écrit |
|---|---|---|
| Noyau | Claude, avec le skill : tient la mémoire | `areas/` et les fichiers racine, seul |
| Source | Alimente la mémoire (posts enregistrés, articles, marque-pages) | Son propre dossier, point de stockage à côté de `areas/` ; ou directement `docs/resources/` de l'area, comme la collecte LinkedIn |
| Skill consommateur | Utilise la mémoire pour une tâche (revue, rédaction) | Rien, ou via le rituel de grande étape |

Une source qui disparaît laisse la mémoire intacte. Une source peut tourner sur un agent à modèle léger, avec son prompt versionné dans le dépôt.

Trois extensions sont livrées en exemple :
- **La collecte LinkedIn** (source) : l'agent `linkedin-collect`, lancé depuis la conversation Main, lit vos posts enregistrés par Claude dans Chrome (ordinateur allumé), les classe par area et les range directement dans `docs/resources/` de l'area, une note par post ; il inscrit chaque post vu au registre `sources/linkedin/registry.md` pour ne jamais le réimporter. Ce qui n'a pas d'area reste dans `sources/linkedin/Autres/`.
- **Les sources** (skill `second-brain`) : capture et rangement d'un article, d'un talk, d'un Google Doc ou d'un PDF, consolidation progressive, recherche dans une area.
- **La relecture de contenus** (skill consommateur) : `content-review` relit un talk ou un long contenu avec une grille par type et prépare des retours pour l'auteur.

Pour faire évoluer le moteur : tester dans `_memory_engine/model/`, mettre à jour les Conventions, noter la version dans le CHANGELOG, puis réinstaller le skill.

## 6. Limites connues

- Chaque conversation doit être une session avec le dépôt attaché : pas de mémoire en chat simple.
- Claude ne voit pas le nom de la conversation : il faut le donner en argument de la commande.
- Le skill existe en deux copies (dépôt et compte Claude) : chaque changement est à réinstaller.
- Deux conversations qui écrivent en même temps doivent rejouer leurs commits avant de pousser.
- Une conversation ne voit pas les autres : une clôture oubliée se rattrape grâce à `SESSIONS.md`, pas automatiquement.
- La lecture confortable (recherche, graphe) passe par GitHub ou Obsidian ; rien de dédié.
- Pas de rangement automatique (liens cassés, doublons, projets oubliés) : c'est la prochaine étape naturelle.
- Usage personnel uniquement : rien ici ne protège des données de tiers.
