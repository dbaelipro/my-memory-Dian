# MyMemoryEngine

Une mémoire personnelle tenue par Claude, rangée par domaine, pour finir ses projets un par un. Un dépôt GitHub privé en Markdown, des règles écrites dans le dépôt, un skill Claude qui les applique : pas de serveur, pas de base de données.

> **La règle à bien comprendre**
> - **1 projet Claude = 1 domaine** : le dossier `domains/X/`, au même nom exact.
> - **1 conversation Claude = 1 conversation du domaine** : sa fiche `domains/X/projects/Y.md`, au même nom exact.
>
> Tout le système tient sur ces deux correspondances.

Chaque **domaine** (`domains/X/`) correspond à un projet Claude, chaque **projet** (`domains/X/projects/Y.md`) à une conversation. Claude charge la fiche au début, la met à jour à chaque étape et fait un commit. Le détail est dans le [Guide](_memory_engine/Guide.md).

## Ce qu'il faut côté Claude

| Élément | Requis | Où l'installer |
|---|---|---|
| Claude Code (web, ordinateur ou mobile) | Oui | Inclus dans les abonnements Claude payants |
| Application GitHub de Claude, sur votre dépôt | Oui | [github.com/apps/claude](https://github.com/apps/claude) |
| Skill `memory-engine` | Oui | claude.ai, **Plugins**, **Add**, **Upload** (ou **Customize**, **Skills**, **+**, **Upload a skill**) : le ZIP que fabrique le prompt d'installation |
| Connecteur Google Drive | Option Drive | Réglages de Claude, connecteurs |
| Claude dans Chrome (extension) | Option collecte LinkedIn | Chrome Web Store, sur l'ordinateur qui fait la collecte |
| Skill `content-review` | Option relecture | Comme `memory-engine` |

Les skills du compte suivent dans Claude Code : ils sont synchronisés au démarrage de chaque session.

## Installation minimale

1. **Créez un dépôt GitHub vide et privé** pour votre mémoire (par exemple `ma-memoire`), sans README ni licence. Vous ne clonez ni ne forkez ce modèle : Claude y copie ce qu'il faut à l'étape 3, sans les domaines d'exemple.
2. **Installez l'application GitHub de Claude** sur ce dépôt.
3. **Ouvrez la conversation HOME** : une session Claude Code nommée `HOME`, avec votre dépôt attaché ([claude.ai/code](https://claude.ai/code)). C'est votre conversation d'accueil, hors domaine : elle installe le système, puis tient le tableau de bord (`README.md`). Collez-y le prompt d'installation ci-dessous : Claude copie le modèle, l'adapte avec vous une question à la fois, puis vous donne le ZIP du skill.
4. **Ajoutez le ZIP du skill** à votre compte Claude (tableau ci-dessus).
5. **Créez un projet Claude** par domaine, avec le nom exact du dossier (`MyCareer`, par exemple) et le dépôt attaché. Ouvrez-y une conversation nommée comme votre premier projet, puis tapez `/memory-engine 01-MonProjet`.
6. **Faites les premiers pas** : revenez dans HOME et tapez `/memory-engine HOME`. Claude vous présente, un par un, les messages de bienvenue de la section **Messages** en fin de ce README : vos domaines et vos projets Claude, Google Drive, la collecte LinkedIn, un premier message entre domaines, puis un bilan. Chaque message est effacé une fois traité ; les options peuvent être passées.

Jugez le système à la fin de votre premier projet, pas avant.

### Vérifier votre installation

- [ ] **Votre dépôt GitHub existe**, en privé, et l'application GitHub de Claude y est installée : Claude peut le lire et y pousser.
- [ ] **Vous savez lire votre mémoire sans Claude** : sur GitHub (web ou mobile), ou dans Obsidian en ouvrant le dépôt cloné comme coffre, avec le plugin Git pour le tenir à jour.
- [ ] **Un projet Claude par domaine**, au nom exact du dossier `domains/<Domaine>/` (sans espace ni accent).
- [ ] **Une conversation par projet**, au nom exact de sa fiche (`01-MonProjet`), ouverte par `/memory-engine 01-MonProjet` : Claude ne voit pas le nom de la conversation, c'est cet argument qui fait le lien. Renommer l'un impose de renommer l'autre.
- [ ] **Une conversation HOME**, hors domaine, pour le tableau de bord, avec son lien dans « Accès ».
- [ ] **Le skill est installé** : `/memory-engine` est proposé quand vous tapez `/` dans une conversation.

### Prompt d'installation

```text
Cette conversation est HOME, la conversation d'accueil de ma mémoire : installe MyMemoryEngine dans ce dépôt, qui est vide.
0. Clone le modèle public https://github.com/dbaelipro/my-memory-Dian à côté, puis copie dans ce dépôt tout son contenu sauf .git/, LICENSE et les domaines d'exemple (domains/MyCareer, domains/TechEngineering, domains/PersonalTrips). Lis README.md, _memory_engine/Guide.md et _memory_engine/Conventions.md.
Ensuite, pose-moi une seule question à la fois, en annonçant où on en est (point n/N), et ne modifie rien d'autre avant d'avoir mes réponses.
1. Remplace <votre-compte>/<votre-memoire> par le nom de ce dépôt (et /home/claude/<votre-memoire> par son chemin de clone) dans _memory_engine/ et .claude/. Demande-moi mon prénom pour remplacer « l'utilisateur » dans les règles et le skill, en gardant une phrase correcte (« d'Alex », pas « de Alex »).
2. Demande-moi la langue de mes documents (fr par défaut), puis mon premier domaine, un seul, sans espace ni accent (les autres viendront avec les messages de bienvenue). Crée-le depuis _memory_engine/model/example/Readme.md, avec une raison d'être en une phrase, en vidant les lignes d'exemple (apprentissages, projets, manques, idées).
3. Réduis README.md au titre, à la présentation en deux phrases, aux liens vers le Guide et les Conventions, puis au tableau de bord réécrit avec mes domaines et le lien de cette session dans « Accès ». Garde à l'identique la section Messages en fin de README : ce sont les messages de bienvenue. Aucun lien ne doit viser un domaine d'exemple.
4. Demande-moi quelles options j'active : Google Drive, collecte LinkedIn, skill de relecture. Pour la collecte LinkedIn, réécris les règles de classement de l'agent pour mes domaines, dans _memory_engine/agents/ et à l'identique dans .claude/agents/.
5. Lance python3 _memory_engine/bin/sessions.py, fais un commit sur main et pousse.
6. Fabrique un ZIP par skill (memory-engine, et content-review si je l'active), chaque dossier de skill à la racine de son ZIP, et donne-les-moi à télécharger.
Termine en passant avec moi la liste « Vérifier votre installation » du README, point par point, puis par ce qui me reste à faire : ajouter les ZIP à mon compte Claude, puis revenir dans HOME taper /memory-engine HOME pour traiter les messages de bienvenue. Ensuite, cette conversation HOME reste celle du tableau de bord.
```

## Options

Chacune s'ajoute quand le besoin se présente, dans n'importe quel ordre.

| Option | Ce qu'elle apporte | Mise en place |
|---|---|---|
| **Google Drive pour les documents lourds** | PDF, documents confidentiels, fichiers partagés, sans les mettre dans Git | Voir ci-dessous |
| **Collecte LinkedIn** | Vos posts enregistrés, classés par domaine dans `linkedin/` | Voir ci-dessous |
| **Skill de relecture** | Relire un talk ou un long contenu avec une grille, et préparer des retours pour l'auteur | Ajoutez le ZIP de `content-review` à votre compte |
| **Lecture dans Obsidian** | Graphe, rétroliens, recherche | Ouvrez le dépôt cloné comme coffre Obsidian, avec le plugin Git |

### Google Drive

Le dépôt ne garde que du Markdown. Ce qui est lourd, confidentiel ou partagé vit dans un dossier Google Drive :

1. **Créez un dossier Drive** pour la mémoire, qui reproduit le chemin du dépôt : `domains/<Domaine>/docs/`.
2. **Connectez Google Drive à Claude** (connecteur Google Drive, dans les réglages de Claude), et attachez-le aux projets Claude qui en ont besoin.
3. **Liez, ne copiez pas** : un fichier Drive utilisé par un projet est lié depuis la section **Documents** de sa fiche, et le lien du dossier Drive du domaine va dans le **Bon à savoir** de son Readme.

Claude ne lit pas le Drive à l'ouverture d'une conversation : il l'ouvre par le connecteur seulement quand un projet en a besoin. Rien du Drive n'est copié dans le dépôt.

### Collecte LinkedIn

Les posts que vous enregistrez sur LinkedIn arrivent dans `linkedin/<Domaine>/`, une note Markdown par post, classée par domaine. C'est une source brute : elle n'écrit jamais dans `domains/`.

**Prérequis**
- Un ordinateur allumé avec Chrome, l'extension **Claude dans Chrome** installée et connectée à votre compte Claude, et votre session LinkedIn ouverte dans ce Chrome.
- La conversation HOME doit voir les outils de Claude dans Chrome : vérifiez-le en lui demandant d'ouvrir un onglet.

**Installation**
1. Adaptez les règles de classement de l'agent à vos domaines (section « Classement » de `_memory_engine/agents/linkedin-collect.md`, recopiée à l'identique dans `.claude/agents/`). Le prompt d'installation le fait pour vous si vous activez l'option.
2. Dans HOME, demandez : « Lance la collecte LinkedIn ».

**Fonctionnement**
- L'agent `linkedin-collect` tourne sur Haiku, un modèle léger : la tâche est mécanique. Il lit la page de vos posts enregistrés, **en lecture seule**, puis importe par lots de 10 avec un commit par lot.
- `_memory_engine/bin/linkedin.py` écrit les notes. Il refuse les doublons, et tout lot dont un texte recopié n'a pas la longueur relevée dans le navigateur.
- Un post sans texte va dans `linkedin/ignores.md` et ne revient jamais. Un échec réseau (statut autre que 200) arrête la collecte sans rien écrire : relancez-la plus tard.
- La **première collecte** ne prend que la première page de vos enregistrés. Les suivantes s'arrêtent dès qu'elles retrouvent dix posts déjà importés.
- Entretien : `linkedin.py drop <id>` retire un post, `linkedin.py tidy` réaligne les notes déplacées d'un domaine à l'autre, `linkedin.py last` donne l'âge de la dernière collecte (revue hebdomadaire dans HOME).

**Limites** : LinkedIn ne donne pas la date d'enregistrement, donc une note porte la date de publication du post. Rien ne tourne ordinateur éteint. Restez dans un usage personnel, conforme aux conditions de LinkedIn.

## Pour aller plus loin

- [Guide](_memory_engine/Guide.md) : comment ça marche, structure, architecture, extensions, limites.
- [Conventions](_memory_engine/Conventions.md) : les règles, qui priment sur le skill.
- Les domaines d'exemple : [MyCareer](domains/MyCareer/Readme.md), [TechEngineering](domains/TechEngineering/Readme.md), [PersonalTrips](domains/PersonalTrips/Readme.md).

## Licence

Apache 2.0, voir [LICENSE](LICENSE).

---

# Tableau de bord

<!-- Tenu par la conversation HOME. Ce fichier pointe, il ne recopie pas : l'état et la prochaine action vivent dans les fiches. Un projet hors de cette liste ne se travaille pas tant que les priorités au-dessus ne sont pas réglées. Les lignes ci-dessous sont des exemples. -->

## Priorités
1. [MyCareer / 02-Objectifs2027](domains/MyCareer/projects/02-Objectifs2027.md) — objectifs prêts pour l'entretien annuel de janvier, en `running`.
2. [PersonalTrips / 01-Ete2027](domains/PersonalTrips/projects/01-Ete2027.md) — vols à réserver avant le 31 janvier.
3. [TechEngineering / 01-AgentsDeCode](domains/TechEngineering/projects/01-AgentsDeCode.md) — une tâche par semaine.

**À ne pas travailler tant que les priorités ne sont pas réglées** : [TechEngineering / 02-OpenTelemetry](domains/TechEngineering/projects/02-OpenTelemetry.md).

**Domaines en sommeil** (aucun projet ; sujet suivant à définir au réveil, dans leur Readme) : aucun.

**Sujets à explorer** (ni domaine ni projet ; à reprendre par la conversation HOME au moment de choisir le projet suivant) :
- Un sujet qui vous intéresse, en une ligne.

## Accès
- [Projets en cours et leurs sessions Claude](SESSIONS.md)
- [Domaines](domains/)
- Rouvrir la session Claude « HOME » : collez ici son lien.
- [Règles](_memory_engine/Conventions.md)
- [Modèle de domaine](_memory_engine/model/example/Readme.md)

## Limites de Claude à connaître
- Claude ne voit pas le nom de la conversation : lancez chaque conversation par `/memory-engine <projet>`, avec le nom exact du projet.
- Claude ne peut pas archiver une conversation : à la fin d'une session de closing, il vous demande de le faire.
- Le skill existe en deux copies, dans le dépôt et sur le compte Claude : après chaque changement, réinstallez-le sur le compte.

## Messages
<!-- Messages reçus par HOME, une ligne chacun : `- AAAA-MM-JJ — de X/Y : message`. Claude les présente un par un à chaque reprise de HOME, et retire chacun une fois traité. Les cinq ci-dessous sont les messages de bienvenue, à traiter dans l'ordre juste après l'installation. -->
- 2026-12-11 — de MyMemoryEngine : Bienvenue 1/5, vos domaines. Un seul domaine à la fois : choisissez-en un (un projet Claude existant ou un nouveau sujet ; nom sans espace ni accent, instructions du projet recopiées dans la section Cadrage), créez son Readme depuis le modèle, épinglez son projet Claude dans la barre latérale, et redites-moi la règle : une conversation par projet, au nom exact de sa fiche, ouverte par `/memory-engine <projet>`, et une seule conversation active à la fois par domaine. Ensuite seulement, je vous demande s'il en faut un autre, et on recommence ; ce message reste tant que vous en ajoutez.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 2/5, Google Drive (option). Connecteur Google Drive ajouté, un dossier par domaine au chemin `domains/<Domaine>/docs/`, son lien dans le Bon à savoir de chaque Readme, puis un document déposé que Claude lit pour tester. Rien du Drive n'est copié dans le dépôt.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 3/5, collecte LinkedIn (option). Claude dans Chrome connecté et session LinkedIn ouverte, règles de classement de l'agent `linkedin-collect` réécrites pour vos domaines (dans `_memory_engine/agents/` et à l'identique dans `.claude/agents/`), un ou deux posts enregistrés, puis une première collecte.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 4/5, un message entre domaines. Choisissez un domaine et une idée qui le concerne : HOME lui écrit dans la section Messages de son Readme, vous ouvrez votre première conversation dans ce domaine avec `/memory-engine <projet>`, Claude vous présente le message, vous décidez ce qu'il devient, puis vous revenez ici vérifier qu'il a été retiré.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 5/5, bilan. Récapitulez domaines, options actives et premier projet, posez une ou deux priorités dans ce tableau de bord, et jugez le système à la fin de votre premier closing.
