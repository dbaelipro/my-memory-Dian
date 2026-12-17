# MyMemoryEngine

Une mémoire personnelle que Claude tient à votre place, pour finir vos projets un par un au lieu de les laisser s'éparpiller.

## Le problème

Vous travaillez avec Claude sur plusieurs sujets : votre carrière, un outil technique, un voyage. Chaque conversation produit du contexte, des décisions et des apprentissages. Puis la conversation s'allonge, vous en ouvrez une nouvelle, et presque tout est à réexpliquer. Les sujets se mélangent, les travaux restent ouverts, et rien ne dit lequel avancer aujourd'hui.

## L'idée en cinq principes

1. **La mémoire est un dépôt, pas une conversation.** Tout ce qui compte vit dans un dépôt GitHub privé, en fichiers Markdown versionnés. Claude les lit au début de chaque conversation et les met à jour par un commit à chaque étape. Une conversation devient jetable : on peut la quitter sans rien perdre.
2. **Tout est rangé par area.** Une area est un domaine durable de votre vie (`MyCareer`, `TechEngineering`, `PersonalTrips`). Elle contient des projets, des documents et des sources. Un projet, lui, a un objectif, des critères de succès et une fin.
3. **Une conversation, un projet.** Chaque projet a une fiche (`areas/X/projects/Y.md`) qui dit où il en est et quelle est sa prochaine action. Ouvrir la conversation du projet, c'est reprendre exactement là où vous vous étiez arrêté.
4. **Le focus est une règle, pas un effort.** Un seul projet actif par area, une seule prochaine action par projet, une revue chaque semaine. La conversation **Main** est le tableau de bord : elle montre les priorités et vous dit quoi faire ensuite.
5. **Les règles sont dans le dépôt.** Les [Conventions](_memory_engine/Conventions.md) et des standards d'une page décrivent chaque geste ; un skill Claude les applique. Pour changer le comportement de Claude, on modifie un fichier et on fait un commit. Pas de serveur, pas de base de données.

Ces principes viennent de méthodes connues : Getting Things Done pour les projets, Building a Second Brain pour les connaissances, le Lean pour l'amélioration continue et les pratiques du génie logiciel pour la fiabilité (détail plus bas).

## Comment ça s'articule

```mermaid
flowchart LR
  subgraph CL["Claude · ordinateur et mobile"]
    H["Conversation Main · tableau de bord"]
    P["Projet Claude = area"]
    C["Conversation = projet"]
    P --> C
  end
  subgraph GH["Dépôt GitHub privé · source unique, historique Git"]
    HM["MAIN.md · SESSIONS.md"]
    D["areas/X/ · Readme, projets, docs"]
    E["_memory_engine/ · règles, skill, agents"]
  end
  H <--> HM
  C <-- "lit · écrit · commit" --> D
  C -. "suit les règles" .-> E
  D -. "lien, jamais copie" .-> DR["Google Drive · documents lourds"]
```

> **La règle à bien comprendre**
> - **1 projet Claude = 1 area** : le dossier `areas/X/`, au même nom exact.
> - **1 conversation Claude = 1 projet de l'area** : sa fiche `areas/X/projects/Y.md`, au même nom exact. Un projet est un travail avec un objectif, des critères de succès et une fin.
>
> - En option, **1 conversation Home par area**, hors projet, pour les questions et les notes sans fiche : son lien va dans le champ `home` du Readme de l'area. À ne pas confondre avec **Main**, la conversation d'accueil de toute la mémoire.
>
> Tout le système tient sur ces correspondances.

## Les méthodes qui l'ont inspiré

Rien n'est inventé ici : le système assemble des méthodes éprouvées, et en reprend le vocabulaire pour que vous puissiez lire les originaux.
- **Getting Things Done** (David Allen) pour les projets : une seule prochaine action, un projet actif par area, une revue chaque semaine. Les phases d'un projet suivent son Natural Planning Model : `brainstorming`, `organizing`, `running`, `closing`, puis `monitoring` (terminé) ou `cancelled`. Un projet bloqué par quelqu'un porte `waiting_for`.
- **Building a Second Brain** (Tiago Forte) pour les connaissances : PARA pour ranger (Projects, Areas, Resources, Archives), CODE pour le flux (Capture, Organize, Distill, Express), consolidation progressive au moment où un projet se sert d'une note.
- **Le Lean** pour l'amélioration : chaque conversation vise un objectif d'apprentissage, comme un A3 ; chaque geste est décrit par un standard d'une page (standardized work) et s'améliore par petits pas (kaizen), en cycle PDCA (Plan, Do, Check, Act) ; chaque projet se ferme par un closing qui capture ce qu'on a appris.
- **Les pratiques du génie logiciel** pour la fiabilité : tout changement est un commit Git, le moteur a un numéro de version et un CHANGELOG, et un script (`sessions.py`) vérifie la mémoire comme un test.
- **Un emprunt plus ponctuel** : avant de lancer un projet, Claude vous interroge une question à la fois pour vérifier sa cohérence avec l'area, à la manière du skill « grill-me » de Matt Pocock.

Deux pratiques de référence décrivent comment le système applique chaque méthode : [standard-gtd-practice](areas/MyMemoryEngine/docs/standards/standard-gtd-practice.md) et [standard-second-brain-practice](areas/MyMemoryEngine/docs/standards/standard-second-brain-practice.md), avec un Gap analysis à remplir pour votre propre pratique. La théorie : [Building a Second Brain](areas/MyMemoryEngine/docs/Building%20a%20Second%20Brain.md).

L'arborescence, les noms de champs et leurs valeurs sont en anglais (`areas/`, `updated`, `weight`, `type: project`) ; le contenu des fiches et les noms d'areas et de projets restent dans votre langue.

## Les règles : des Conventions aux standards

Les règles se lisent du plus court au plus détaillé.

1. **[Conventions](_memory_engine/Conventions.md)** : les principes qui valent partout et le renvoi vers chaque standard. C'est le point d'entrée.
2. **Les standards du moteur** (`_memory_engine/standards/`) : un par geste, une page, avec son « bon » visible.
3. **Les pratiques de référence** (`areas/MyMemoryEngine/docs/standards/`) : comment le système applique GTD et Second Brain, avec un Gap analysis à remplir pour votre pratique. Une area écrit les siens dans son `docs/standards/`.
4. **Les skills** (`_memory_engine/skills/`) appliquent ces règles et portent la version du moteur, que `sessions.py` contrôle.

Chaque standard relève d'une seule méthode (champ `method` de son en-tête) :

| Standard | GTD | Second Brain | Lean | Software Engineering |
|---|---|---|---|---|
| [standard-conversation-ritual](_memory_engine/standards/standard-conversation-ritual.md) | | | A3 : une conversation, un objectif d'apprentissage | |
| [standard-repository-structure](_memory_engine/standards/standard-repository-structure.md) | Areas of focus | | | |
| [standard-documents](_memory_engine/standards/standard-documents.md) | | Organize, Resources | | |
| [standard-project-lifecycle](_memory_engine/standards/standard-project-lifecycle.md) | Project, Natural Planning, Waiting For | | | |
| [standard-gtd-practice](areas/MyMemoryEngine/docs/standards/standard-gtd-practice.md) | Les cinq étapes, Weekly review | | | |
| [standard-second-brain-practice](areas/MyMemoryEngine/docs/standards/standard-second-brain-practice.md) | | PARA et CODE | | |
| [standard-standard](_memory_engine/standards/standard-standard.md) | | | Standardized work, kaizen, PDCA | |
| [standard-engine](_memory_engine/standards/standard-engine.md) | | | | Tout changement commité, versionnement, CHANGELOG |

Tout ce qui vous est propre (propriétaire, dépôt, langue, tâches planifiées) est dans un seul fichier, [`_memory_engine/settings.md`](_memory_engine/settings.md).

## La mémoire en un coup d'œil

| Fichier | Rôle |
|---|---|
| `README.md` | Ce fichier : ce qu'est la mémoire et comment elle marche |
| `MAIN.md` | Le tableau de bord de la conversation **Main** : priorités, Inbox (ce qui n'a pas encore d'area), accès, limites, messages reçus |
| `SESSIONS.md` | Les projets en cours, triés par `weight`, et le lien de leur session Claude (généré) |
| `REVUE.md` | La revue hebdomadaire, réécrite chaque samedi (option) |
| `areas/<Area>/README` | Chaque area a le sien, `Readme.md` : raison d'être, état de l'art, projets, manques et idées |
| `areas/<Area>/projects/` | Une fiche par projet |
| `areas/<Area>/docs/` | Tout le reste de l'area : vos notes, notes de concept, documents produits |
| `areas/<Area>/docs/resources/` | Les sources externes de l'area (articles, talks, posts LinkedIn), une note par source |
| `areas/<Area>/docs/standards/` | Les standards de l'area : la meilleure façon connue de faire une tâche |
| `areas/<Area>/docs/archives/` | Ce qui ne sert plus, gardé et retrouvable |
| `sources/` | Points de stockage des sources brutes (`sources/linkedin/`) |
| `_memory_engine/` | Le moteur : [Conventions](_memory_engine/Conventions.md), skill, agents, scripts, [Guide](_memory_engine/Guide.md) |

**Main** est la conversation d'accueil, hors area : elle installe le système, puis veille à l'équilibre et au focus d'ensemble. Les areas lui écrivent, et elle leur écrit, par la section **Messages** de leurs fichiers.

## Ce qui n'entre jamais dans la mémoire

Pas de secrets (mots de passe, clés, jetons), pas de données internes d'un employeur ou d'un client, pas de données personnelles de tiers. Le dépôt est privé, mais il est copié sur chaque appareil et dans chaque session Claude. Le confidentiel nécessaire va dans le Drive, lié depuis la mémoire et jamais copié.

## Ce qu'il faut côté Claude

| Élément | Requis | Où l'installer |
|---|---|---|
| Claude Code (web, ordinateur ou mobile) | Oui | Inclus dans les abonnements Claude payants |
| Application GitHub de Claude, sur votre dépôt | Oui | [github.com/apps/claude](https://github.com/apps/claude) |
| Skill `memory-engine` | Oui | claude.ai, **Plugins**, **Add**, **Upload** (ou **Customize**, **Skills**, **+**, **Upload a skill**) : le ZIP que fabrique Claude à l'installation |
| Skill `second-brain` | Recommandé | Comme `memory-engine`, avec le second ZIP |
| Connecteur Google Drive | Option Drive | Réglages de Claude, connecteurs |
| Claude dans Chrome (extension) | Option collecte LinkedIn | Chrome Web Store, sur l'ordinateur qui fait la collecte |
| Skill `personal-monitoring` | Option veille | Comme `memory-engine` : au plus trois sujets par jour, d'après vos projets en cours |
| Skill `content-review` | Option relecture | Comme `memory-engine`, avec le ZIP de `_memory_engine/skills/content-review/` |

Les skills du compte suivent dans Claude Code : ils sont synchronisés au démarrage de chaque session.

## Installation minimale

1. **Créez un dépôt GitHub vide et privé** pour votre mémoire (par exemple `ma-memoire`), sans README ni licence, et **installez-y l'application GitHub de Claude**. Ne clonez ni ne forkez ce modèle : Claude y copie ce qu'il faut, sans les areas d'exemple.
2. **Ouvrez la conversation Main** : une session Claude Code nommée `Main`, avec votre dépôt attaché ([claude.ai/code](https://claude.ai/code)). Collez-y cette seule ligne :

```text
Clone https://github.com/dbaelipro/my-memory-dian à côté et suis son INSTALL.md.
```

3. **Suivez ce que Claude vous dit à la fin** : ajouter les deux ZIP de skills à votre compte, puis revenir dans Main taper `/memory-engine Main`.

Tout ce que Claude fait est écrit dans [INSTALL.md](INSTALL.md) : copie du modèle, personnalisation, nettoyage des exemples, premier commit et fabrication des ZIP.

## Premiers pas

Au premier `/memory-engine Main`, Claude trouve dans la section **Messages** de `MAIN.md` cinq messages de bienvenue. Il les présente un par un, une question à la fois, et efface chacun une fois traité. Les options peuvent être passées, et le parcours reprend là où il s'est arrêté.

1. **Vos areas, une à la fois.** Choisissez une area : un projet Claude existant ou un nouveau sujet, au nom sans espace ni accent (`MyCareer`). Claude crée son `Readme.md` depuis le modèle, avec la langue des documents et une raison d'être en une phrase, et recopie les instructions du projet Claude dans la section **Cadrage**. Vous créez ou renommez le projet Claude au nom exact du dossier, avec le dépôt attaché, et vous l'**épinglez** dans la barre latérale. Puis vous redites la règle : une conversation par projet, au nom exact de sa fiche, ouverte par `/memory-engine <projet>`, et une seule conversation active à la fois par area. Ensuite seulement, Claude demande s'il faut une autre area.
2. **Google Drive (option).** Voir [Google Drive](#google-drive) : connecteur, un dossier par area, lien dans le Bon à savoir, un document lu pour tester.
3. **Collecte LinkedIn (option).** Voir [Collecte LinkedIn](#collecte-linkedin) : Claude dans Chrome, règles de classement réécrites pour vos areas, un ou deux posts enregistrés, première collecte.
4. **Un message entre areas.** Main écrit une idée dans la section **Messages** du Readme d'une area. Vous ouvrez votre premier projet dans cette area avec `/memory-engine <projet>` : Claude vous présente le message, vous décidez ce qu'il devient, et il est effacé. Retour dans Main pour le vérifier.
5. **Bilan.** Areas créées, options actives, premier projet ouvert, une ou deux priorités dans `MAIN.md`, et, si vous le voulez, la [revue hebdomadaire](#revue-hebdomadaire) planifiée. Jugez le système à la fin de votre premier closing, pas avant.

### Vérifier votre installation

- [ ] **Votre dépôt GitHub existe**, en privé, et l'application GitHub de Claude y est installée : Claude peut le lire et y pousser.
- [ ] **Vous savez lire votre mémoire sans Claude** : sur GitHub (web ou mobile), ou dans Obsidian en ouvrant le dépôt cloné comme coffre, avec le plugin Git pour le tenir à jour.
- [ ] **Un projet Claude par area**, au nom exact du dossier `areas/<Area>/` (sans espace ni accent).
- [ ] **Une conversation par projet**, au nom exact de sa fiche (`01-MonProjet`), ouverte par `/memory-engine 01-MonProjet` : Claude ne voit pas le nom de la conversation, c'est cet argument qui fait le lien. Renommer l'un impose de renommer l'autre.
- [ ] **Une conversation Main**, hors area, pour le tableau de bord, avec son lien dans « Accès » de `MAIN.md`.
- [ ] **Les skills sont installés** : `/memory-engine` et `/second-brain` sont proposés quand vous tapez `/` dans une conversation.

## Vos sources : la méthode second brain

Un article, un talk, un Google Doc ou un post qui vous apprend quelque chose est une **source**. Donnez-la à Claude dans une conversation de l'area où elle servira : le skill `second-brain` la range tout de suite dans `areas/<Area>/docs/resources/`, sans la résumer. Pas de liste de liens à lire : l'Inbox de `MAIN.md` ne reçoit que ce qui n'a pas encore d'area, et se vide à chaque revue.

- **Capture et rangement** : une note par source, avec son URL et son texte (ou une fiche avec le lien, pour un Google Doc ou un PDF qui reste dans le Drive). Une source, une area.
- **Consolidation progressive** : quand un projet se sert d'une note, Claude y ajoute une couche, et une seule à la fois : les passages clés en gras, puis l'essentiel surligné, puis un résumé avec vos mots. Une note jamais utilisée reste brute, et c'est normal.
- **Notes de concept** : quand une idée revient dans au moins deux sources, Claude propose une note de concept dans `docs/`, avec vos mots et un lien vers chaque source.
- **Chercher** : « que sait cette area sur X ? » ; Claude cherche dans le dépôt cloné, d'abord dans l'area, puis dans les autres.

Exemple dans TechEngineering : une [source consolidée](https://github.com/dbaelipro/my-memory-dian/blob/main/areas/TechEngineering/docs/resources/2026-11-20-donner-un-critere-d-arret-a-un-agent.md), une [source brute](https://github.com/dbaelipro/my-memory-dian/blob/main/areas/TechEngineering/docs/resources/2026-12-02-ecrire-les-tests-avant-de-deleguer.md) et la [note de concept](https://github.com/dbaelipro/my-memory-dian/blob/main/areas/TechEngineering/docs/Tests%20d'abord%2C%20puis%20l'agent.md) qui les relie. La méthode complète : [Source filing method](areas/MyMemoryEngine/docs/Source%20filing%20method.md) ; la pratique : [standard-second-brain-practice](areas/MyMemoryEngine/docs/standards/standard-second-brain-practice.md) et [standard-gtd-practice](areas/MyMemoryEngine/docs/standards/standard-gtd-practice.md).

## Options

Chacune s'ajoute quand le besoin se présente, dans n'importe quel ordre.

| Option | Ce qu'elle apporte | Mise en place |
|---|---|---|
| **Google Drive pour les documents lourds** | PDF, documents confidentiels, fichiers partagés, sans les mettre dans Git | Voir ci-dessous |
| **Collecte LinkedIn** | Vos posts enregistrés, rangés directement dans `docs/resources/` de leur area | Voir ci-dessous |
| **Revue hebdomadaire** | Chaque samedi, une préparation (`REVUE.md`) puis une cérémonie GTD avec vous dans Main | Voir ci-dessous |
| **Veille quotidienne** | Chaque matin, au plus trois sujets utiles à vos projets en cours | Skill `personal-monitoring` et une tâche planifiée |
| **Skill de relecture** | Relire un talk ou un long contenu avec une grille, et préparer des retours pour l'auteur | Ajoutez le ZIP de `content-review` à votre compte |
| **Lecture dans Obsidian** | Graphe, rétroliens, recherche | Ouvrez le dépôt cloné comme coffre Obsidian, avec le plugin Git |

### Google Drive

Le dépôt ne garde que du Markdown. Ce qui est lourd, confidentiel ou partagé vit dans un dossier Google Drive :

1. **Créez un dossier Drive** pour la mémoire, qui reproduit le chemin du dépôt : `areas/<Area>/docs/`.
2. **Connectez Google Drive à Claude** (connecteur Google Drive, dans les réglages de Claude), et attachez-le aux projets Claude qui en ont besoin.
3. **Liez, ne copiez pas** : un fichier Drive utilisé par un projet est lié depuis la section **Documents** de sa fiche, et le lien du dossier Drive de l'area va dans le **Bon à savoir** de son Readme.

Claude ne lit pas le Drive à l'ouverture d'une conversation : il l'ouvre par le connecteur seulement quand un projet en a besoin. Rien du Drive n'est copié dans le dépôt.

### Collecte LinkedIn

Les posts que vous enregistrez sur LinkedIn arrivent directement dans `areas/<Area>/docs/resources/`, une note Markdown par post, classée par area : ce sont des sources comme les autres. Ce qui ne relève d'aucune area reste dans `sources/linkedin/Autres/`, un point de stockage vers lequel rien ne fait de lien.

**Prérequis**
- Un ordinateur allumé avec Chrome, l'extension **Claude dans Chrome** installée et connectée à votre compte Claude, et votre session LinkedIn ouverte dans ce Chrome.
- La conversation Main doit voir les outils de Claude dans Chrome : vérifiez-le en lui demandant d'ouvrir un onglet.

**Installation**
1. Adaptez les règles de classement de l'agent à vos areas (section « Classement » de `_memory_engine/agents/linkedin-collect.md`, recopiée à l'identique dans `.claude/agents/`). Le message de bienvenue 3/5 le fait avec vous.
2. Dans Main, demandez : « Lance la collecte LinkedIn ».

**Fonctionnement**
- L'agent `linkedin-collect` tourne sur Haiku, un modèle léger : la tâche est mécanique. Il lit la page de vos posts enregistrés, **en lecture seule**, puis importe par lots de 10 avec un commit par lot.
- `_memory_engine/bin/linkedin.py` écrit les notes. Il refuse les doublons, et tout lot dont un texte recopié n'a pas la longueur relevée dans le navigateur.
- Chaque post vu est inscrit au registre `sources/linkedin/registry.md`, importé ou ignoré (sans texte, retiré) : il n'est jamais réimporté, même une fois rangé dans une area ou supprimé. Un échec réseau (statut autre que 200) arrête la collecte sans rien écrire : relancez-la plus tard.
- La **première collecte** ne prend que la première page de vos enregistrés. Les suivantes s'arrêtent dès qu'elles retrouvent dix posts déjà importés.
- Entretien : `linkedin.py drop <id>` retire un post, `linkedin.py tidy` réaligne les notes déplacées d'une area à l'autre, `linkedin.py last` donne l'âge de la dernière collecte (revue hebdomadaire dans Main).

**Limites** : LinkedIn ne donne pas la date d'enregistrement, donc une note porte la date de publication du post. Rien ne tourne ordinateur éteint. Restez dans un usage personnel, conforme aux conditions de LinkedIn.

### Revue hebdomadaire

La revue de GTD, en deux temps :
1. **Préparation**, seule, le samedi matin : une tâche planifiée écrit `REVUE.md` (messages en attente, projets actifs dans l'ordre du `weight`, projets en attente de quelqu'un depuis plus de sept jours, avancées de la semaine, activité comparée aux priorités, dispersion, signaux) et ajoute un message dans `MAIN.md`. Elle constate et ne décide rien.
2. **Cérémonie**, avec vous, dans Main : tapez `/memory-engine revue`. Claude pose une question à la fois : vider la tête, Inbox à zéro, messages, projets un par un, priorités, LE projet de la semaine, recul. Vos décisions vont dans `MAIN.md`.

**Mise en place** : sur [claude.ai/code](https://claude.ai/code), créez une tâche planifiée hebdomadaire (samedi, 8 h) avec votre dépôt attaché et ce prompt : « Lis et suis `_memory_engine/skills/memory-engine/prompts/revue-hebdomadaire.md`, partie Préparation. » Le prompt vit dans le dépôt : il se modifie par un commit, sans toucher à la tâche.

## Mettre à jour le moteur

Le modèle évolue. Votre copie, elle, ne bouge pas toute seule. Pour récupérer une nouvelle version, collez ce prompt dans Main :

```text
Mets à jour le moteur de ma mémoire depuis le modèle https://github.com/dbaelipro/my-memory-dian. Clone-le à côté, compare sa version (_memory_engine/CHANGELOG.md) à la mienne, lis ses notes de version (CHANGELOG.md à la racine du modèle) et suis leurs étapes de passage, puis présente-moi les différences de _memory_engine/, .claude/agents/ et CLAUDE.md, une par une. Garde mes adaptations : le nom de mon dépôt, mes règles de classement LinkedIn, et tout ce que mes projets de MyMemoryEngine ont changé. Ne touche jamais au contenu de areas/, ni à MAIN.md, SESSIONS.md ou sources/, sauf pour suivre une étape de passage des notes de version. Une fois mes choix faits, lance python3 _memory_engine/bin/sessions.py, fais un commit « systeme : mise à jour du moteur v<N> » et pousse. Si un skill a changé, fabrique son ZIP pour que je le réinstalle.
```

## Tester et faire un retour

Le premier test est réussi si une personne qui découvre le dépôt va, **sans aide**, d'un compte Claude vierge à son premier projet en `running`, en moins de 30 minutes, et sait ensuite retrouver la conversation Main et rouvrir son projet.

Notez au fil de l'eau chaque endroit où vous hésitez, attendez ou devinez, puis ouvrez une [issue](https://github.com/dbaelipro/my-memory-dian/issues) : ce qui était clair, ce qui ne l'était pas, ce qui a bloqué.

## Pour aller plus loin

- [Guide](_memory_engine/Guide.md) : comment ça marche, structure, architecture, extensions, limites.
- [Conventions](_memory_engine/Conventions.md) : les règles, qui priment sur le skill.
- [Notes de version](https://github.com/dbaelipro/my-memory-dian/blob/main/CHANGELOG.md) : les grandes étapes du modèle et comment passer de l'une à l'autre.
- Les areas d'exemple, absentes de votre copie : [MyCareer](areas/MyCareer/Readme.md), [TechEngineering](https://github.com/dbaelipro/my-memory-dian/blob/main/areas/TechEngineering/Readme.md), [PersonalTrips](areas/PersonalTrips/Readme.md), et le [tableau de bord Main](MAIN.md) qui va avec.

## Licence

Apache 2.0, voir [LICENSE](LICENSE).
