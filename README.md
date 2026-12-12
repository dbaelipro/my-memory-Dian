# MyMemoryEngine

Une mémoire personnelle tenue par Claude, rangée par domaine, pour finir ses epics un par un. Un dépôt GitHub privé en Markdown, des règles écrites dans le dépôt, un skill Claude qui les applique : pas de serveur, pas de base de données.

**Pourquoi** : chaque conversation avec une IA produit du contexte, des décisions et des apprentissages, et presque tout s'évapore à la conversation suivante. Les sujets s'éparpillent, les travaux restent ouverts. Ici, la continuité vit dans des fichiers versionnés que Claude lit et tient à jour, pas dans les conversations : on peut en abandonner une sans rien perdre, et on finit ce qu'on commence.

```mermaid
flowchart LR
  subgraph CL["Claude · ordinateur et mobile"]
    H["Conversation HOME · tableau de bord"]
    P["Projet Claude = domaine"]
    C["Conversation = epic"]
    P --> C
  end
  subgraph GH["Dépôt GitHub privé · source unique, historique Git"]
    HM["HOME.md · SESSIONS.md"]
    D["domains/X/ · Readme, epics, docs"]
    E["_memory_engine/ · règles, skill, agents"]
  end
  H <--> HM
  C <-- "lit · écrit · commit" --> D
  C -. "suit les règles" .-> E
  D -. "lien, jamais copie" .-> DR["Google Drive · documents lourds"]
```

> **La règle à bien comprendre**
> - **1 projet Claude = 1 domaine** : le dossier `domains/X/`, au même nom exact.
> - **1 conversation Claude = 1 epic du domaine** : sa fiche `domains/X/epics/Y.md`, au même nom exact. Un epic est un travail avec un objectif, des critères de succès et une fin.
>
> - En option, **1 conversation Home par domaine**, hors epic, pour les questions et les notes sans fiche : son lien va dans le champ `home` du Readme du domaine. À ne pas confondre avec **HOME**, la conversation d'accueil de toute la mémoire.
>
> Tout le système tient sur ces correspondances.

Au début de chaque conversation, Claude charge sa fiche, puis il la met à jour à chaque étape et fait un commit.

Deux méthodes connues, une par usage : **GTD** pour les epics (une prochaine action, un epic actif par domaine) et **Building a Second Brain** (Tiago Forte) pour les connaissances (les sources externes rangées par domaine, consolidées au moment où un epic s'en sert).

## La mémoire en un coup d'œil

| Fichier | Rôle |
|---|---|
| `README.md` | Ce fichier : ce qu'est la mémoire et comment elle marche |
| `HOME.md` | Le tableau de bord de la conversation **HOME** : priorités, accès, limites, messages reçus |
| `SESSIONS.md` | Les epics en cours, triés par `poids`, et le lien de leur session Claude (généré) |
| `REVUE.md` | La revue hebdomadaire, réécrite chaque samedi (option) |
| `domains/<Domaine>/README` | Chaque domaine a le sien, `Readme.md` : raison d'être, état de l'art, epics, manques et idées |
| `domains/<Domaine>/epics/` | Une fiche par epic |
| `domains/<Domaine>/docs/` | Tout le reste du domaine, dont `References.md` et les notes de concept |
| `domains/<Domaine>/docs/biblio/` | Les sources externes du domaine (articles, talks, posts LinkedIn), une note par source |
| `_memory_engine/` | Le moteur : [Conventions](_memory_engine/Conventions.md), skill, agents, scripts, [Guide](_memory_engine/Guide.md) |

**HOME** est la conversation d'accueil, hors domaine : elle installe le système, puis veille à l'équilibre et au focus d'ensemble. Les domaines lui écrivent, et elle leur écrit, par la section **Messages** de leurs fichiers.

## Ce qui n'entre jamais dans la mémoire

Pas de secrets (mots de passe, clés, jetons), pas de données internes d'un employeur ou d'un client, pas de données personnelles de tiers. Le dépôt est privé, mais il est copié sur chaque appareil et dans chaque session Claude. Le confidentiel nécessaire va dans le Drive, lié depuis la mémoire et jamais copié.

## Ce qu'il faut côté Claude

| Élément | Requis | Où l'installer |
|---|---|---|
| Claude Code (web, ordinateur ou mobile) | Oui | Inclus dans les abonnements Claude payants |
| Application GitHub de Claude, sur votre dépôt | Oui | [github.com/apps/claude](https://github.com/apps/claude) |
| Skill `memory-engine` | Oui | claude.ai, **Plugins**, **Add**, **Upload** (ou **Customize**, **Skills**, **+**, **Upload a skill**) : le ZIP que fabrique le prompt d'installation |
| Skill `second-brain` | Recommandé | Comme `memory-engine`, avec le second ZIP que fabrique le prompt d'installation |
| Connecteur Google Drive | Option Drive | Réglages de Claude, connecteurs |
| Claude dans Chrome (extension) | Option collecte LinkedIn | Chrome Web Store, sur l'ordinateur qui fait la collecte |
| Skill `content-review` | Option relecture | Comme `memory-engine`, avec le ZIP de `_memory_engine/skills/content-review/` |

Les skills du compte suivent dans Claude Code : ils sont synchronisés au démarrage de chaque session.

## Installation minimale

1. **Créez un dépôt GitHub vide et privé** pour votre mémoire (par exemple `ma-memoire`), sans README ni licence. Ne clonez ni ne forkez ce modèle : Claude y copie ce qu'il faut à l'étape 3, sans les domaines d'exemple.
2. **Installez l'application GitHub de Claude** sur ce dépôt.
3. **Ouvrez la conversation HOME** : une session Claude Code nommée `HOME`, avec votre dépôt attaché ([claude.ai/code](https://claude.ai/code)). Collez-y le prompt d'installation ci-dessous.
4. **Ajoutez les ZIP des skills** que Claude vous donne à votre compte Claude (tableau ci-dessus).
5. **Revenez dans HOME** et tapez `/memory-engine HOME` : la suite se fait par les premiers pas ci-dessous.

### Prompt d'installation

```text
Cette conversation est HOME. Installe MyMemoryEngine dans ce dépôt vide, sans rien me demander :
1. Clone https://github.com/dbaelipro/my-memory-Dian à côté, et copie son contenu dans ce dépôt, sauf .git/, LICENSE, CHANGELOG.md (les notes de version du modèle) et les domaines d'exemple (domains/MyCareer, domains/TechEngineering, domains/PersonalTrips).
2. Remplace partout <votre-compte>/<votre-memoire> par le nom complet de ce dépôt (propriétaire/nom), puis <votre-memoire> seul par son nom.
3. Dans HOME.md, vide les priorités d'exemple et la ligne « À ne pas travailler », et mets le lien de cette session dans « Accès ». Dans README.md, retire la ligne des domaines d'exemple de « Pour aller plus loin ». Lance python3 _memory_engine/bin/sessions.py, fais un commit sur main et pousse.
4. Fabrique un ZIP par skill : _memory_engine/skills/memory-engine/ (en memory-engine/ à la racine du ZIP) et _memory_engine/skills/second-brain/ (en second-brain/), et donne-les-moi à télécharger.
Termine en me disant d'ajouter ces ZIP à mon compte Claude, puis de revenir ici taper /memory-engine HOME.
```

## Premiers pas

Au premier `/memory-engine HOME`, Claude trouve dans la section **Messages** de `HOME.md` cinq messages de bienvenue. Il les présente un par un, une question à la fois, et efface chacun une fois traité. Les options peuvent être passées, et le parcours reprend là où il s'est arrêté.

1. **Vos domaines, un à la fois.** Choisissez un domaine : un projet Claude existant ou un nouveau sujet, au nom sans espace ni accent (`MyCareer`). Claude crée son `Readme.md` depuis le modèle, avec la langue des documents et une raison d'être en une phrase, et recopie les instructions du projet Claude dans la section **Cadrage**. Vous créez ou renommez le projet Claude au nom exact du dossier, avec le dépôt attaché, et vous l'**épinglez** dans la barre latérale. Puis vous redites la règle : une conversation par epic, au nom exact de sa fiche, ouverte par `/memory-engine <epic>`, et une seule conversation active à la fois par domaine. Ensuite seulement, Claude demande s'il faut un autre domaine.
2. **Google Drive (option).** Voir [Google Drive](#google-drive) : connecteur, un dossier par domaine, lien dans le Bon à savoir, un document lu pour tester.
3. **Collecte LinkedIn (option).** Voir [Collecte LinkedIn](#collecte-linkedin) : Claude dans Chrome, règles de classement réécrites pour vos domaines, un ou deux posts enregistrés, première collecte, puis rangement d'un domaine dans `docs/biblio/`.
4. **Un message entre domaines.** HOME écrit une idée dans la section **Messages** du Readme d'un domaine. Vous ouvrez votre premier epic dans ce domaine avec `/memory-engine <epic>` : Claude vous présente le message, vous décidez ce qu'il devient, et il est effacé. Retour dans HOME pour le vérifier.
5. **Bilan.** Domaines créés, options actives, premier epic ouvert, une ou deux priorités dans `HOME.md`, et, si vous le voulez, la [revue hebdomadaire](#revue-hebdomadaire) planifiée. Jugez le système à la fin de votre premier closing, pas avant.

### Vérifier votre installation

- [ ] **Votre dépôt GitHub existe**, en privé, et l'application GitHub de Claude y est installée : Claude peut le lire et y pousser.
- [ ] **Vous savez lire votre mémoire sans Claude** : sur GitHub (web ou mobile), ou dans Obsidian en ouvrant le dépôt cloné comme coffre, avec le plugin Git pour le tenir à jour.
- [ ] **Un projet Claude par domaine**, au nom exact du dossier `domains/<Domaine>/` (sans espace ni accent).
- [ ] **Une conversation par epic**, au nom exact de sa fiche (`01-MonEpic`), ouverte par `/memory-engine 01-MonEpic` : Claude ne voit pas le nom de la conversation, c'est cet argument qui fait le lien. Renommer l'un impose de renommer l'autre.
- [ ] **Une conversation HOME**, hors domaine, pour le tableau de bord, avec son lien dans « Accès » de `HOME.md`.
- [ ] **Les skills sont installés** : `/memory-engine` et `/second-brain` sont proposés quand vous tapez `/` dans une conversation.

## Vos sources : la méthode second brain

Un article, un talk, un Google Doc ou un post qui vous apprend quelque chose est une **source**. Donnez-la à Claude dans une conversation du domaine où elle servira : le skill `second-brain` la range tout de suite dans `domains/<Domaine>/docs/biblio/`, sans la résumer. Pas d'inbox, pas de liste de liens à lire.

- **Capture et rangement** : une note par source, avec son URL et son texte (ou une fiche avec le lien, pour un Google Doc ou un PDF qui reste dans le Drive). Une source, un domaine.
- **Consolidation progressive** : quand un epic se sert d'une note, Claude y ajoute une couche, et une seule à la fois : les passages clés en gras, puis l'essentiel surligné, puis un résumé avec vos mots. Une note jamais utilisée reste brute, et c'est normal.
- **Notes de concept** : quand une idée revient dans au moins deux sources, Claude propose une note de concept dans `docs/`, avec vos mots et un lien vers chaque source.
- **Chercher** : « que sait ce domaine sur X ? » ; Claude cherche dans le dépôt cloné, d'abord dans le domaine, puis dans les autres.

Exemple dans TechEngineering : une [source consolidée](https://github.com/dbaelipro/my-memory-Dian/blob/main/domains/TechEngineering/docs/biblio/2026-11-20-donner-un-critere-d-arret-a-un-agent.md), une [source brute](https://github.com/dbaelipro/my-memory-Dian/blob/main/domains/TechEngineering/docs/biblio/2026-12-02-ecrire-les-tests-avant-de-deleguer.md) et la [note de concept](https://github.com/dbaelipro/my-memory-Dian/blob/main/domains/TechEngineering/docs/Tests%20d'abord%2C%20puis%20l'agent.md) qui les relie. La méthode complète : [Méthode de rangement des sources](domains/MyMemoryEngine/docs/M%C3%A9thode%20de%20rangement%20des%20sources.md).

## Options

Chacune s'ajoute quand le besoin se présente, dans n'importe quel ordre.

| Option | Ce qu'elle apporte | Mise en place |
|---|---|---|
| **Google Drive pour les documents lourds** | PDF, documents confidentiels, fichiers partagés, sans les mettre dans Git | Voir ci-dessous |
| **Collecte LinkedIn** | Vos posts enregistrés, collectés dans `linkedin/` puis rangés dans `docs/biblio/` de leur domaine | Voir ci-dessous |
| **Revue hebdomadaire planifiée** | Chaque samedi, un `REVUE.md` : messages en attente, epics actifs, avancées, dispersion | Voir ci-dessous |
| **Skill de relecture** | Relire un talk ou un long contenu avec une grille, et préparer des retours pour l'auteur | Ajoutez le ZIP de `content-review` à votre compte |
| **Lecture dans Obsidian** | Graphe, rétroliens, recherche | Ouvrez le dépôt cloné comme coffre Obsidian, avec le plugin Git |

### Google Drive

Le dépôt ne garde que du Markdown. Ce qui est lourd, confidentiel ou partagé vit dans un dossier Google Drive :

1. **Créez un dossier Drive** pour la mémoire, qui reproduit le chemin du dépôt : `domains/<Domaine>/docs/`.
2. **Connectez Google Drive à Claude** (connecteur Google Drive, dans les réglages de Claude), et attachez-le aux projets Claude qui en ont besoin.
3. **Liez, ne copiez pas** : un fichier Drive utilisé par un epic est lié depuis la section **Documents** de sa fiche, et le lien du dossier Drive du domaine va dans le **Bon à savoir** de son Readme.

Claude ne lit pas le Drive à l'ouverture d'une conversation : il l'ouvre par le connecteur seulement quand un epic en a besoin. Rien du Drive n'est copié dans le dépôt.

### Collecte LinkedIn

Les posts que vous enregistrez sur LinkedIn arrivent dans `linkedin/<Domaine>/`, une note Markdown par post, classée par domaine. `linkedin/` est un point de stockage : la collecte n'écrit jamais dans `domains/`, et rien ne fait de lien vers lui. Ensuite, depuis HOME, vous rangez un domaine à la fois dans `domains/<Domaine>/docs/biblio/`, où les notes deviennent des sources comme les autres.

**Prérequis**
- Un ordinateur allumé avec Chrome, l'extension **Claude dans Chrome** installée et connectée à votre compte Claude, et votre session LinkedIn ouverte dans ce Chrome.
- La conversation HOME doit voir les outils de Claude dans Chrome : vérifiez-le en lui demandant d'ouvrir un onglet.

**Installation**
1. Adaptez les règles de classement de l'agent à vos domaines (section « Classement » de `_memory_engine/agents/linkedin-collect.md`, recopiée à l'identique dans `.claude/agents/`). Le message de bienvenue 3/5 le fait avec vous.
2. Dans HOME, demandez : « Lance la collecte LinkedIn ».
3. Puis, quand vous le voulez : « Range les notes LinkedIn de TechEngineering » (`linkedin.py pending` dit ce qui reste à ranger, `linkedin.py move <Domaine>` déplace les notes, texte intact).

**Fonctionnement**
- L'agent `linkedin-collect` tourne sur Haiku, un modèle léger : la tâche est mécanique. Il lit la page de vos posts enregistrés, **en lecture seule**, puis importe par lots de 10 avec un commit par lot.
- `_memory_engine/bin/linkedin.py` écrit les notes. Il refuse les doublons, et tout lot dont un texte recopié n'a pas la longueur relevée dans le navigateur.
- Chaque post vu est inscrit au registre `linkedin/registre.md`, importé ou ignoré (sans texte, retiré) : il n'est jamais réimporté, même une fois rangé dans un domaine ou supprimé. Un échec réseau (statut autre que 200) arrête la collecte sans rien écrire : relancez-la plus tard.
- La **première collecte** ne prend que la première page de vos enregistrés. Les suivantes s'arrêtent dès qu'elles retrouvent dix posts déjà importés.
- Entretien : `linkedin.py drop <id>` retire un post, `linkedin.py tidy` réaligne les notes déplacées d'un domaine à l'autre, `linkedin.py last` donne l'âge de la dernière collecte (revue hebdomadaire dans HOME).

**Limites** : LinkedIn ne donne pas la date d'enregistrement, donc une note porte la date de publication du post. Rien ne tourne ordinateur éteint. Restez dans un usage personnel, conforme aux conditions de LinkedIn.

### Revue hebdomadaire

Une tâche planifiée Claude Code relit la mémoire chaque samedi matin et écrit `REVUE.md` : messages en attente par domaine, epics actifs dans l'ordre du `poids`, avancées de la semaine d'après les commits, activité comparée aux priorités de `HOME.md`, dispersion, signaux (collecte LinkedIn en retard, notes à ranger, retours d'usage). Elle constate et ne décide rien.

**Mise en place** : sur [claude.ai/code](https://claude.ai/code), créez une tâche planifiée hebdomadaire (samedi, 8 h) avec votre dépôt attaché et ce prompt : « Lis et suis `_memory_engine/skills/memory-engine/prompts/revue-hebdomadaire.md`. » Le prompt vit dans le dépôt : il se modifie par un commit, sans toucher à la tâche. Vous pouvez aussi demander la revue à la main dans HOME.

## Mettre à jour le moteur

Le modèle évolue. Votre copie, elle, ne bouge pas toute seule. Pour récupérer une nouvelle version, collez ce prompt dans HOME :

```text
Mets à jour le moteur de ma mémoire depuis le modèle https://github.com/dbaelipro/my-memory-Dian. Clone-le à côté, compare sa version (_memory_engine/CHANGELOG.md) à la mienne, lis ses notes de version (CHANGELOG.md à la racine du modèle) et suis leurs étapes de passage, puis présente-moi les différences de _memory_engine/, .claude/agents/ et CLAUDE.md, une par une. Garde mes adaptations : le nom de mon dépôt, mes règles de classement LinkedIn, et tout ce que mes epics de MyMemoryEngine ont changé. Ne touche jamais à domains/, HOME.md, SESSIONS.md ni linkedin/. Une fois mes choix faits, lance python3 _memory_engine/bin/sessions.py, fais un commit « systeme : mise à jour du moteur v<N> » et pousse. Si un skill a changé, fabrique son ZIP pour que je le réinstalle.
```

## Tester et faire un retour

Le premier test est réussi si une personne qui découvre le dépôt va, **sans aide**, d'un compte Claude vierge à son premier epic en `running`, en moins de 30 minutes, et sait ensuite retrouver la conversation HOME et rouvrir son epic.

Notez au fil de l'eau chaque endroit où vous hésitez, attendez ou devinez, puis ouvrez une [issue](https://github.com/dbaelipro/my-memory-Dian/issues) : ce qui était clair, ce qui ne l'était pas, ce qui a bloqué.

## Pour aller plus loin

- [Guide](_memory_engine/Guide.md) : comment ça marche, structure, architecture, extensions, limites.
- [Conventions](_memory_engine/Conventions.md) : les règles, qui priment sur le skill.
- [Notes de version](https://github.com/dbaelipro/my-memory-Dian/blob/main/CHANGELOG.md) : les grandes étapes du modèle et comment passer de l'une à l'autre.
- Les domaines d'exemple, absents de votre copie : [MyCareer](domains/MyCareer/Readme.md), [TechEngineering](https://github.com/dbaelipro/my-memory-Dian/blob/main/domains/TechEngineering/Readme.md), [PersonalTrips](domains/PersonalTrips/Readme.md), et le [tableau de bord HOME](HOME.md) qui va avec.

## Licence

Apache 2.0, voir [LICENSE](LICENSE).
