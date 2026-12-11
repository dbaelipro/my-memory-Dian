---
type: domaine
langue: fr
maj: 2026-12-11
---
# MyMemoryEngine

%% Le système de mémoire est un domaine comme les autres : ses projets le font évoluer, et toute conversation peut y déposer un retour d'usage. %%

## 1. État de l'art
**Raison d'être** : une mémoire par domaine, tenue par Claude, qui permet de finir les projets un par un.

**Situation** : système installé depuis le modèle, version 1.0.0 ([[CHANGELOG]]).

**Projets**

| Projet | Phase | Prochaine action | Maj |
|---|---|---|---|

**Next** : utiliser le système quelques semaines avant de l'améliorer.

## 2. Manques et idées
**Manques** (laissés ouverts ; sévérité : haute, moyenne, basse)

| Manque | Sévérité |
|---|---|

**Retours d'usage** (déposés par toute conversation, traités un par un en maintenance)

| Date | Origine | Retour |
|---|---|---|

**Idées** (difficulté : faible, moyenne, forte ; incrément au format PDCA : Plan → Do → Check → Act)

| Idée | Difficulté | Incrément PDCA |
|---|---|---|
| Renommer « projet » en « epic » (`domains/X/epics/Y.md`) : « projet » désigne à la fois le projet Claude (le domaine) et la fiche | Moyenne | Choisir le vocabulaire → migrer moteur, skill, `sessions.py` et un domaine → `sessions.py` passe, skill réinstallé, une conversation reprise sans accroc → migrer tous les domaines, ou garder « projet » |
| Rangement automatique (liens cassés, doublons, projets oubliés) | Moyenne | Lister les contrôles → script dans `_memory_engine/bin/` → zéro faux positif sur un domaine → l'ajouter à l'enregistrement |

## 3. Bon à savoir
- Règles : [[Conventions]]. Évolution du système : section « Faire évoluer le système ».
