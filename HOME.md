# HOME

<!-- Tableau de bord de la conversation HOME, qui le tient. Ce fichier pointe, il ne recopie pas : l'état et la prochaine action vivent dans les fiches. Un epic hors des priorités ne se travaille pas tant qu'elles ne sont pas réglées. Dans le modèle, les priorités ci-dessous sont des exemples. -->

## Priorités
1. [MyCareer / 02-Objectifs2027](domains/MyCareer/epics/02-Objectifs2027.md) — objectifs prêts pour l'entretien annuel de janvier, en `running`.
2. [PersonalTrips / 02-Ete2027](domains/PersonalTrips/epics/02-Ete2027.md) — Japon à confirmer, vols à réserver avant le 31 janvier.
3. [TechEngineering / 01-AgentsDeCode](domains/TechEngineering/epics/01-AgentsDeCode.md) — une tâche par semaine.

**À ne pas travailler tant que les priorités ne sont pas réglées** : [TechEngineering / 02-OpenTelemetry](domains/TechEngineering/epics/02-OpenTelemetry.md).

**Domaines en sommeil** (aucun epic ; sujet suivant à définir au réveil, dans leur Readme) : aucun.

**Sujets à explorer** (ni domaine ni epic ; à reprendre par la conversation HOME au moment de choisir l'epic suivant) :
- Un sujet qui vous intéresse, en une ligne.

## Accès
- [Epics en cours et leurs sessions Claude](SESSIONS.md)
- [Description de la mémoire](README.md)
- [Domaines](domains/)
- Rouvrir la session Claude « HOME » : collez ici son lien.
- [Règles](_memory_engine/Conventions.md)
- [Modèle de domaine](_memory_engine/model/example/Readme.md)

## Limites de Claude à connaître
- Claude ne voit pas le nom de la conversation : lancez chaque conversation par `/memory-engine <epic>`, avec le nom exact de l'epic.
- Claude ne peut pas archiver une conversation : à la fin d'une session de closing, il vous demande de le faire.
- Le skill existe en deux copies, dans le dépôt et sur le compte Claude : après chaque changement, réinstallez-le sur le compte.

## Messages
<!-- Messages reçus par HOME, une ligne chacun : `- AAAA-MM-JJ — de X/Y : message`. Claude les présente un par un à chaque reprise de HOME, et efface chacun une fois traité. Les cinq ci-dessous sont les messages de bienvenue : leur détail est dans la section « Premiers pas » de README.md. -->
- 2026-12-11 — de MyMemoryEngine : Bienvenue 1/5, vos domaines, un à la fois : créer le premier, épingler son projet Claude, redire la règle des noms, puis demander s'il en faut un autre (ce message reste tant que vous en ajoutez).
- 2026-12-11 — de MyMemoryEngine : Bienvenue 2/5, Google Drive (option) : connecteur, un dossier par domaine, lien dans le Bon à savoir, un document lu pour tester.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 3/5, collecte LinkedIn (option) : Claude dans Chrome, règles de classement pour vos domaines, première collecte, puis rangement d'un domaine dans `docs/biblio/`.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 4/5, un message entre domaines : HOME écrit à un domaine, vous l'ouvrez et traitez le message.
- 2026-12-11 — de MyMemoryEngine : Bienvenue 5/5, bilan : domaines, options, premier epic, une ou deux priorités, et la revue hebdomadaire planifiée (option).
