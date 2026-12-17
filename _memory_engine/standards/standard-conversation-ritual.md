---
type: standard
owner: user
method: lean
revision: 1
updated: 2026-12-17
---
# Standard : conduire une conversation avec l'utilisateur

%% Extrait des Conventions (v6.0.17), rituel de conversation. Forme : [[standard-standard]]. Sommaire : [[Conventions]]. Procédure : skill `memory-engine`. %%

## Objectif
Qu'une conversation soit un incrément livré : claire, courte, et sans rien perdre si on l'abandonne.

## Étapes
1. **Ouvrir le dépôt** avant de répondre sur le fond, et demander si la conversation est un projet (avec fiche) ou la Home de l'area, sans le deviner.
2. **Une question à la fois**, avec où l'on en est (« point 1/9 »), après avoir présenté le contexte en un bloc. Vaut pour le lancement, le check de cohérence et le closing.
3. **Faire sans attendre ce qui est évident et réversible** (fiche en `brainstorming`, documents de `docs/`, retours d'usage, messages, petites maintenances), puis résumer ; n'attendent l'utilisateur que les passages de phase, les choix qui changent son objectif et l'irréversible.
4. **Rester sur la demande en cours** : un point hors sujet se note en une ligne, sans relance.
5. **Un seul projet par conversation** : pour un autre projet, renvoyer vers sa conversation (lien dans `SESSIONS.md`), sans le traiter sur place.
6. **Une question hors projet** se termine par un document dans `docs/`, une idée dans le Readme, ou un projet en `brainstorming`.
7. **Ne stocker que la synthèse** : la conversation elle-même n'est jamais gardée, la fiche doit se suffire.

## Points clés
- **La continuité est dans les fiches.** Raison : une conversation peut être abandonnée sans rien perdre.
- **Ne pas réinventer la roue** : chercher d'abord dans `docs/` et `docs/resources/`, puis dehors, puis demander à l'utilisateur.

## À quoi ressemble « bon »
L'utilisateur répond à une seule question par message, voit où l'on en est, et une fiche à jour garde l'état de la conversation.

## Cas
- Phases : [[standard-project-lifecycle]].
