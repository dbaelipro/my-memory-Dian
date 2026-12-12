---
type: domaine
langue: fr
maj: 2026-12-11
---
# TechEngineering

%% Domaine d'exemple du modèle : apprentissage technique, un sujet à la fois. %%

## 1. État de l'art
**Raison d'être** : rester capable de juger une technologie par la pratique, pas par les articles.

**Situation** : évaluation des agents de code en cours, sur un vrai petit epic.

**Epics**

| Epic | Phase | Prochaine action | Maj |
|---|---|---|---|
| [[01-AgentsDeCode]] | running | Faire écrire les tests du module de facturation par l'agent | 2026-12-11 |
| [[02-OpenTelemetry]] | collecting | — | 2026-12-06 |

**Next** : OpenTelemetry, quand l'évaluation des agents est close.

## 2. Manques et idées
**Manques** (laissés ouverts ; sévérité : haute, moyenne, basse)

| Manque | Sévérité |
|---|---|
| Pas d'epic bac à sable commun : chaque apprentissage repart de zéro | Moyenne |

**Idées** (difficulté : faible, moyenne, forte ; incrément au format PDCA : Plan → Do → Check → Act)

| Idée | Difficulté | Incrément PDCA |
|---|---|---|
| Dépôt bac à sable personnel | Faible | Choisir une petite application → la publier en privé → la réutiliser pour deux sujets → garder ou abandonner |
| Rust en un mois | Forte | Choisir un outil en ligne de commande → le réécrire → comparer temps et confort → continuer ou s'arrêter |

## 3. Bon à savoir
- Un sujet à la fois ; chaque apprentissage se termine par une note dans `docs/` qui dit quand utiliser la technologie, et quand ne pas l'utiliser.
- Documents clés : [[Agents de code - notes d'évaluation]], [[Tests d'abord, puis l'agent]] (note de concept).
- Sources externes rangées dans `docs/biblio/`, consolidées seulement quand un epic s'en sert (méthode Building a Second Brain, skill `second-brain`).
- Sources : [[domains/TechEngineering/docs/References|Références TechEngineering]].
