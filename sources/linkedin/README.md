# LinkedIn

Point de stockage de la collecte LinkedIn. La collecte (agent [`linkedin-collect`](../../.claude/agents/linkedin-collect.md), lancé depuis la conversation Main ; scripts `_memory_engine/bin/linkedin.py` et `linkedin-browser.js`) range chaque post enregistré directement dans `areas/<Area>/docs/resources/`. Ici ne restent que :
- [`registry.md`](registry.md) : une ligne par post déjà vu (importé ou ignoré) ; un post inscrit n'est jamais réimporté, même déplacé ou supprimé ;
- `Autres/` : les posts qui ne relèvent d'aucune area.

On ne fait pas de lien vers ce dossier. Méthode : [Source filing method](../../areas/MyMemoryEngine/docs/Source%20filing%20method.md).
