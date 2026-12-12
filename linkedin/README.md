# LinkedIn

Posts LinkedIn enregistrés par l'utilisateur, une note par post, classés par domaine. Point de stockage : la collecte y écrit, puis `linkedin.py move <Domaine>`, lancé depuis la conversation HOME, range les notes dans `domains/<Domaine>/docs/biblio/` (`linkedin.py pending` dit ce qui reste). On ne fait pas de lien vers ce dossier. Méthode : [Méthode de rangement des sources](../domains/MyMemoryEngine/docs/M%C3%A9thode%20de%20rangement%20des%20sources.md).
Collecte : agent [`linkedin-collect`](../.claude/agents/linkedin-collect.md), lancé depuis la conversation HOME ; scripts `bin/linkedin.py` et `bin/linkedin-browser.js`.
Registre : [`registre.md`](registre.md), une ligne par post déjà vu (importé ou ignoré) : un post inscrit n'est jamais réimporté, même si sa note a été déplacée dans un domaine (`docs/biblio/`) ou supprimée.
