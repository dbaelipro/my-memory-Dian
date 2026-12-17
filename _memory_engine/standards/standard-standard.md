---
type: standard
owner: user
method: lean
revision: 1
updated: 2026-12-11
---
# Standard : écrire un standard

%% Premier standard du moteur, à éprouver à l'usage. Il s'applique à lui-même : une page, un propriétaire, une révision. Règle d'emploi : [[standard-documents]] (Conventions : [[Conventions]]). %%

## Objectif
Écrire la meilleure façon connue aujourd'hui de faire une tâche, pour que chacun la refasse pareil, voie un écart et l'améliore (base du kaizen).

## Étapes
1. **Nommer la tâche** : un geste répété, assez précis pour être observé (« relire un talk », pas « organiser un événement »). Fichier `standard-<tâche>.md` dans `docs/` de l'area.
2. **L'écrire avec ceux qui la font** : partir de la dernière fois où la tâche a bien marché, pas d'un idéal.
3. **Poser l'objectif** en une phrase : le résultat attendu de la tâche.
4. **Lister les étapes dans l'ordre**, une ligne chacune, au verbe d'action.
5. **Donner les points clés** de chaque étape qui en a : qualité, sécurité ou facilité, chacun avec sa **raison**.
6. **Montrer à quoi ressemble « bon »** : un résultat attendu, un exemple ou un critère visible, pour qu'un écart se voie et qu'on tire l'andon.
7. **Sortir les cas** : applications, notations, historique et notes vont dans d'autres documents, liés depuis une section « Cas ».
8. **Signer** : frontmatter `type: standard`, `owner`, `method` (`gtd`, `second-brain`, `lean` ou `software` : un seul cadre à la fois), `revision` (1 au départ), `updated`.

## Points clés
- **Une page au plus** : au-delà, ce n'est plus un geste, c'est un manuel. Raison : un standard se lit au moment de faire.
- **Le geste, pas la théorie** : pas de justification générale, seulement les raisons des points clés. Raison : la raison permet d'adapter sans trahir.
- **Révisé par PDCA** : un écart constaté (le standard n'a pas suffi, ou on a trouvé mieux) déclenche une révision ; `revision` +1, `updated` mis à jour, une ligne au Journal du projet qui l'a constaté. Raison : un standard figé n'est plus la meilleure façon connue.

## À quoi ressemble « bon »
Ce fichier : une page, un objectif, des étapes ordonnées, des points clés avec leur raison, un « bon » visible, un propriétaire et une révision, aucun cas mélangé.

## Cas
- Un exemple de standard d'area : `areas/MyCareer/docs/standards/standard-preparer-un-entretien-annuel.md`.
