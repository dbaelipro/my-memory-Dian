---
type: systeme
maj: 2026-12-12
---
# CHANGELOG

%% Historique des versions du moteur, seule source. Une ligne par version : ce qui change, et pourquoi. %%

| Version | Date | Changement |
|---|---|---|
| 1.1.0 | 2026-12-12 | Synchronisé sur le moteur source 5.2 : méthode Building a Second Brain pour les sources (skill `second-brain`, `docs/biblio/`, consolidation progressive, notes de concept, [[Méthode de rangement des sources]]) ; collecte LinkedIn en point de stockage avec registre `linkedin/registre.md` et rangement par domaine (`linkedin.py move`, `pending`) ; revue hebdomadaire planifiée (`REVUE.md`) ; conversation Home facultative par domaine (champ `home`), distincte de HOME ; faire sans attendre ce qui est évident et réversible ; exemples de sources et de note de concept dans TechEngineering |
| 1.0.1 | 2026-12-12 | Synchronisé sur le moteur source 5.1.20 : `poids` de 0 à 1000 sur chaque epic et tri de `SESSIONS.md` dessus, alerte au-delà de cinq epics actifs, standards (`_memory_engine/standards/standard-standard.md`), `tags` facultatifs sur les documents ; correctif : `sessions.py` lit bien `epics/` (SESSIONS.md restait vide) |
| 1.0.0 | 2026-12-11 | Modèle initial : moteur, skill `memory-engine` avec sa sous-commande `revue-domaines`, messages entre domaines, section Cadrage, messages de bienvenue dans HOME, collecte LinkedIn, skill `content-review`, trois domaines d'exemple |

## Journal
%% Contributions aux skills métier (inner-sourcing) : une ligne par contribution, `AAAA-MM-JJ — de X/Y : ce qui change`. Elles ne changent pas la version du moteur. %%
