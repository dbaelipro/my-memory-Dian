# Main

<!-- Tableau de bord de la conversation Main, qui le tient. Ce fichier pointe, il ne recopie pas : l'état et la prochaine action vivent dans les fiches. Un projet hors des priorités ne se travaille pas tant qu'elles ne sont pas réglées. Dans le modèle, les priorités ci-dessous sont des exemples. -->

## Priorités
1. [MyCareer / 02-Objectifs2027](areas/MyCareer/projects/02-Objectifs2027.md) — objectifs prêts pour l'entretien annuel de janvier, en `running`.
2. [PersonalTrips / 02-Ete2027](areas/PersonalTrips/projects/02-Ete2027.md) — Japon à confirmer, vols à réserver avant le 31 janvier.
3. [TechEngineering / 01-AgentsDeCode](areas/TechEngineering/projects/01-AgentsDeCode.md) — une tâche par semaine.

**À ne pas travailler tant que les priorités ne sont pas réglées** : [TechEngineering / 02-OpenTelemetry](areas/TechEngineering/projects/02-OpenTelemetry.md).

**Areas en sommeil** (aucun projet ; sujet suivant à définir au réveil, dans leur Readme) : aucun.

## Projets continus
<!-- Sans fin prévue, mais avec un rythme : ils ne prennent pas de rang dans les priorités. La date du prochain rendez-vous vit dans la fiche du projet. -->
- Aucun pour l'instant.

## Inbox
<!-- Ce qui n'est pas encore rangé dans une area : ni area ni projet. Chaque ligne a un sort (une area, un projet, une idée, ou rien) et sort de la liste quand il est décidé ; la cérémonie du samedi la vide jusqu'à zéro. Ce n'est pas un sas pour ce qui passe par Claude : une conversation range directement dans son area. -->
- Un sujet qui vous intéresse et qui n'a pas encore d'area, en une ligne.

## Réglages personnels
<!-- Tout ce qui vous est propre dans le moteur est dans un seul fichier : remplacez-le à l'installation, le reste se met à jour sans adaptation. -->
- [settings](_memory_engine/settings.md) : propriétaire, dépôt, langue, skills, tâches planifiées.
- Votre pratique des méthodes : les Gap analysis de [standard-gtd-practice](areas/MyMemoryEngine/docs/standards/standard-gtd-practice.md) et [standard-second-brain-practice](areas/MyMemoryEngine/docs/standards/standard-second-brain-practice.md), vierges au départ.

## Accès
- [Projets en cours et leurs sessions Claude](SESSIONS.md)
- [Description de la mémoire](README.md)
- [Areas](areas/)
- Rouvrir la session Claude « Main » : collez ici son lien.
- [Règles](_memory_engine/Conventions.md)
- [Modèle d'area](_memory_engine/model/example/Readme.md)

## Limites de Claude à connaître
- Claude ne voit pas le nom de la conversation : lancez chaque conversation par `/memory-engine <projet>`, avec le nom exact du projet.
- Claude ne peut pas archiver une conversation : à la fin d'une session de closing, il vous demande de le faire.
- Le skill existe en deux copies, dans le dépôt et sur le compte Claude : après chaque changement, réinstallez-le sur le compte.

## Messages
<!-- Messages reçus par Main, une ligne chacun : `- AAAA-MM-JJ — de X/Y : message`. Claude les présente un par un à chaque reprise de Main, et efface chacun une fois traité. Les cinq ci-dessous sont les messages de bienvenue : leur détail est dans la section « Premiers pas » de README.md. -->
- 2026-12-11 — de MyMemoryEngine : Bienvenue 1/5, vos areas, une à la fois : créer la première, épingler son projet Claude, redire la règle des noms, puis demander s'il en faut une autre (ce message reste tant que vous en ajoutez).
- 2026-12-11 — de MyMemoryEngine : Bienvenue 2/5, Google Drive (option) : connecteur, un dossier par area, lien dans le Bon à savoir, un document lu pour tester.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 3/5, collecte LinkedIn (option) : Claude dans Chrome, règles de classement pour vos areas, première collecte, rangée directement dans `docs/resources/` de vos areas.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 4/5, un message entre areas : Main écrit à une area, vous l'ouvrez et traitez le message.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 5/5, bilan : areas, options, premier projet, une ou deux priorités, et la revue hebdomadaire (option : préparation planifiée le samedi, puis `/memory-engine revue`).
