---
type: doc
area: "[[areas/TechEngineering/Readme|TechEngineering]]"
updated: 2026-12-11
---
# Tests d'abord, puis l'agent

%% Note de concept du modèle : une idée, avec mes mots, et une ligne par source qui la soutient. Elle naît quand une idée revient dans au moins deux sources de `docs/resources/`. %%

Avant de confier une tâche à un agent de code, j'écris le test qui dira qu'elle est finie. Le test sert de critère d'arrêt à l'agent et raccourcit ma relecture. Sans test, le temps gagné à l'écriture se reperd à la relecture.

## Sources
- [[2026-11-20-donner-un-critere-d-arret-a-un-agent]] (Alex Martin) : le critère d'arrêt compte plus que la longueur de la consigne.
- [[2026-12-02-ecrire-les-tests-avant-de-deleguer]] (Sam Leroy) : la même tâche, avec et sans test préalable.

## Liens
- Mis à l'épreuve dans : [[01-AgentsDeCode]], troisième essai (tests du module de facturation).
