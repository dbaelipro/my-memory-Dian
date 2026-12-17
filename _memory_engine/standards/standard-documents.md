---
type: standard
owner: user
method: second-brain
revision: 2
updated: 2026-12-17
---
# Standard : écrire et ranger les documents d'une area

%% Extrait des Conventions (v6.0.17). Forme : [[standard-standard]]. Sommaire : [[Conventions]]. Sources : [[Source filing method]]. %%

## Objectif
Que tout ce que l'area sait soit retrouvable, sans doublon, lisible par l'utilisateur, par Claude et par un futur site statique.

## Étapes
1. **Écrire dans `docs/` sans validation de phase** dès que la fiche existe, puis commiter et signaler en une ligne. Raison : `docs/` est la mémoire de l'area.
2. **Jamais de doublon** : enrichir le document existant ; lier chaque document produit depuis la section **Documents** de la fiche.
3. **Frontmatter** d'un document de Claude : `type: doc`, `area`, `updated`, `verified` pour les faits qui vieillissent, `tags` facultatif. Les documents bruts restent tels quels.
4. **Standards et pratiques** dans `docs/standards/` ([[standard-standard]], [[standard-gtd-practice]], [[standard-second-brain-practice]]) : on part d'elles au lieu de réinventer la roue.
5. **Resources** : `docs/resources/`, une fiche par source externe, texte et URL intacts, sans index ni résumé ; un projet qui s'en sert ajoute une couche.
6. **Markdown ouvert** : une note par fichier, métadonnées en frontmatter, liens `[[Nom]]` sans chemin (sauf `[[areas/X/Readme|X]]`), aucune syntaxe propre à un outil.
7. **Jamais de `|` dans une cellule de tableau** : un lien Markdown `[X](areas/X/Readme.md)` ; un `|` de texte s'écrit `\|`. `sessions.py` le vérifie.
8. **Documents lourds dans le Drive partagé**, même chemin que dans le dépôt, jamais copiés ; liés depuis la section Documents de la fiche ; le Drive ne s'ouvre qu'au besoin.

## Points clés
- **Pas d'inbox pour ce qui passe par Claude** : on range à sa place. Raison : la capture se fait où l'on se trouve.
- **Un dépôt de markdown seulement.** Raison : aucune migration vers un site de lecture.

## À quoi ressemble « bon »
Un seul document par sujet, lié depuis sa fiche ; aucun fichier lourd dans le dépôt ; `sessions.py` ne signale rien.

## Cas
- [[standard-repository-structure]].
