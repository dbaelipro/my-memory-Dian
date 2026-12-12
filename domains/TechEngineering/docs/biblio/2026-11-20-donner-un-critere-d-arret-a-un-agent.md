---
type: source
source: web
url: https://example.com/blog/critere-d-arret-agent
titre: Donner un critère d'arrêt à un agent de code
auteur: Alex Martin
date: 2026-11-18
saved: 2026-11-20
domaine: "[[domains/TechEngineering/Readme|TechEngineering]]"
---
# Donner un critère d'arrêt à un agent de code

%% Source fictive du modèle, pour montrer la consolidation progressive : l'epic 01-AgentsDeCode s'en est servi, d'où le résumé, le gras et le surlignage. Le texte de l'auteur n'est jamais modifié. %%

## Résumé
Un agent de code s'arrête bien quand on lui dit à quoi ressemble « fini » : des tests qui passent valent mieux qu'une longue description. Confirmé par mes deux premiers essais.

## Texte source
Source : https://example.com/blog/critere-d-arret-agent

Après six mois à confier des tâches à des agents de code, une règle ressort. **La qualité du résultat dépend moins de la longueur de la consigne que de la clarté du critère d'arrêt.** Une consigne de trois lignes qui dit « les tests du module passent et le linter ne signale rien » produit un diff plus propre qu'une page de description.

<mark>**Un agent sans critère d'arrêt continue d'« améliorer » le code bien après le moment où il fallait s'arrêter.**</mark> Il renomme, il déplace, il ajoute des abstractions. Chaque modification est défendable, mais l'ensemble devient impossible à relire.

Ma pratique aujourd'hui : écrire d'abord le test qui doit passer, puis demander à l'agent de le faire passer sans toucher au reste. **La relecture tient alors en quelques minutes.**
