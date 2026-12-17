---
type: system
updated: 2026-12-17
---
# CHANGELOG

%% Historique des versions du moteur, seule source. Une ligne par version : ce qui change, et pourquoi. %%

| Version | Date | Changement |
|---|---|---|
| 6.0.24 | 2026-12-17 | Synchronisé sur le moteur source 6.0.24 : skills alignés sur la 6.0 (priorité 1 selon le `weight`, « À ne pas travailler » retiré de `MAIN.md`, version « majeur », règle de branche de `standard-engine`, commit `X : mise au carré`, `docs/archives/` dans les Archives PARA) ; installation en une ligne avec `INSTALL.md` |
| 6.0.23 | 2026-12-17 | Synchronisé sur le moteur source 6.0.23 : le skill `memory-engine` ne cite plus les projets continus dans `MAIN.md` |
| 6.0.22 | 2026-12-17 | Synchronisé sur le moteur source 6.0.22 : notes d'origine neutres, vocabulaire unique (area, Main, Home) avec glossaire, types du frontmatter unifiés et contrôlés par `sessions.py` avec les phases, règles de version et de branche précisées, projets continus supprimés (section retirée de `MAIN.md`) |
| 6.0.21 | 2026-12-17 | Synchronisé sur le moteur source 6.0.21, dont la démo prend désormais le numéro. Moteur neutre : tout ce qui est propre à l'utilisateur est dans `_memory_engine/settings.md` ; les Conventions orchestrent six standards du moteur (`standard-conversation-ritual`, `standard-repository-structure`, `standard-documents`, `standard-project-lifecycle`, `standard-standard`, `standard-engine`), chacun avec son champ `method` ; section « Réglages personnels » dans `MAIN.md` ; tableau des standards par méthode dans le README |
| 6.0.0 | 2026-12-17 | Synchronisé sur le moteur source 6.0.16, et la numérotation de la démo rejoint celle du moteur. Vocabulaire des méthodes : « domaine » devient **area** (`areas/`), « epic » redevient **projet** (`projects/`), HOME devient **Main** (`MAIN.md`, avec une Inbox et des projets continus) ; phases du Natural Planning Model de GTD (`brainstorming`, `organizing`, `running`, `closing`, `monitoring`, `cancelled`) ; `waiting_for` et `waiting_since` ; arborescence, champs et valeurs du frontmatter en anglais ; `docs/biblio/` devient `docs/resources/`, `References.md` disparaît, `docs/standards/` et `docs/archives/` par area ; `linkedin/` devient `sources/linkedin/` (registre `registry.md`) et la collecte range directement dans `docs/resources/` ; revue hebdomadaire en deux temps (préparation, puis cérémonie `/memory-engine revue`) ; skill `personal-monitoring` (veille) ; version du moteur dans chaque skill, vérifiée par `sessions.py` ; pratiques de référence GTD et Second Brain (`areas/MyMemoryEngine/docs/standards/`, Gap analysis à remplir) ; scénarios de test (`_memory_engine/tests/`) |
| 1.1.0 | 2026-12-12 | Synchronisé sur le moteur source 5.2 : méthode Building a Second Brain pour les sources (skill `second-brain`, `docs/biblio/`, consolidation progressive, notes de concept, [[Source filing method]]) ; collecte LinkedIn en point de stockage avec registre `linkedin/registre.md` et rangement par domaine (`linkedin.py move`, `pending`) ; revue hebdomadaire planifiée (`REVUE.md`) ; conversation Home facultative par domaine (champ `home`), distincte de HOME ; faire sans attendre ce qui est évident et réversible ; exemples de sources et de note de concept dans TechEngineering |
| 1.0.1 | 2026-12-12 | Synchronisé sur le moteur source 5.1.20 : `poids` de 0 à 1000 sur chaque epic et tri de `SESSIONS.md` dessus, alerte au-delà de cinq epics actifs, standards (`_memory_engine/standards/standard-standard.md`), `tags` facultatifs sur les documents ; correctif : `sessions.py` lit bien `epics/` (SESSIONS.md restait vide) |
| 1.0.0 | 2026-12-11 | Modèle initial : moteur, skill `memory-engine` avec sa sous-commande `revue-domaines`, messages entre domaines, section Cadrage, messages de bienvenue dans HOME, collecte LinkedIn, skill `content-review`, trois domaines d'exemple |

## Journal
%% Contributions aux skills métier (inner-sourcing) : une ligne par contribution, `AAAA-MM-JJ — de X/Y : ce qui change`. Elles ne changent pas la version du moteur. %%
