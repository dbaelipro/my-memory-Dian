# MyMemoryEngine

Une mémoire personnelle tenue par Claude, rangée par domaine, pour finir ses projets un par un. Un dépôt GitHub privé en Markdown, des règles écrites dans le dépôt, un skill Claude qui les applique : pas de serveur, pas de base de données.

Chaque **domaine** (`domains/X/`) correspond à un projet Claude, chaque **projet** (`domains/X/projects/Y.md`) à une conversation. Claude charge la fiche au début, la met à jour à chaque étape et fait un commit. Le détail est dans le [Guide](_memory_engine/Guide.md).

## Installation minimale

Il faut un compte GitHub et un abonnement Claude avec Claude Code (web, ordinateur ou mobile).

1. **Créez votre dépôt** avec « Use this template », en **privé**.
2. **Donnez-y accès à Claude** : connectez GitHub à Claude et installez l'application GitHub de Claude sur ce dépôt.
3. **Installez le skill** : ajoutez le dossier `_memory_engine/skills/memory-engine/` aux skills de votre compte Claude.
4. **Créez un projet Claude** nommé comme votre premier domaine, sans espace ni accent (`MyCareer`), avec le dépôt attaché.
5. **Ouvrez une conversation** dans ce projet, nommée comme votre premier projet, et tapez `/memory-engine 01-MonProjet`. Claude crée le domaine depuis le modèle, puis la fiche projet, et vous guide de phase en phase.

C'est tout. Supprimez les trois domaines d'exemple (`MyCareer`, `TechEngineering`, `PersonalTrips`) quand vous n'en avez plus besoin, et jugez le système à la fin de votre premier projet.

## Options

Chacune s'ajoute quand le besoin se présente, dans n'importe quel ordre.

| Option | Ce qu'elle apporte | Mise en place |
|---|---|---|
| **Conversation Master** | Un tableau de bord : priorités, domaines en sommeil, ce qu'il ne faut pas travailler. Il est en fin de ce README | Une conversation « Master », hors domaine, qui tient `README.md`. Collez son lien dans « Accès » |
| **Google Drive pour les documents lourds** | PDF, documents confidentiels, fichiers partagés, sans les mettre dans Git | Voir ci-dessous |
| **Collecte LinkedIn** | Vos posts enregistrés, classés par domaine dans `linkedin/` | Claude dans Chrome sur votre ordinateur. Lancez l'agent `linkedin-collect` depuis la conversation Master, puis adaptez ses règles de classement à vos domaines |
| **Skill de relecture** | Relire un talk ou un long contenu avec une grille, et préparer des retours pour l'auteur | Ajoutez `_memory_engine/skills/content-review/` aux skills de votre compte |
| **Lecture dans Obsidian** | Graphe, rétroliens, recherche | Ouvrez le dépôt cloné comme coffre Obsidian, avec le plugin Git |

### Google Drive

Le dépôt ne garde que du Markdown. Ce qui est lourd, confidentiel ou partagé vit dans un dossier Google Drive :

1. **Créez un dossier Drive** pour la mémoire, qui reproduit le chemin du dépôt : `domains/<Domaine>/docs/`.
2. **Connectez Google Drive à Claude** (connecteur Google Drive, dans les réglages de Claude).
3. **Liez, ne copiez pas** : un fichier Drive utilisé par un projet est lié depuis la section **Documents** de sa fiche, et le lien du dossier Drive du domaine va dans le **Bon à savoir** de son Readme.

Claude ne lit pas le Drive à l'ouverture d'une conversation : il l'ouvre par le connecteur seulement quand un projet en a besoin. Rien du Drive n'est copié dans le dépôt.

## Pour aller plus loin

- [Guide](_memory_engine/Guide.md) : comment ça marche, structure, architecture, extensions, limites.
- [Conventions](_memory_engine/Conventions.md) : les règles, qui priment sur le skill.
- Les domaines d'exemple : [MyCareer](domains/MyCareer/Readme.md), [TechEngineering](domains/TechEngineering/Readme.md), [PersonalTrips](domains/PersonalTrips/Readme.md).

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
