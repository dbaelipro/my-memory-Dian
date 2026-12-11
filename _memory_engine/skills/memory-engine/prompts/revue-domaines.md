---
type: systeme
commande: /memory-engine revue-domaines
maj: 2026-11-16
---
# Revue de cohérence des domaines

%% Prompt de la sous-commande `/memory-engine revue-domaines`. Il vit dans le dépôt, pas dans le skill déployé : il se modifie par un commit, sans redéployer le skill. %%

Tu fais la revue de cohérence de l'ensemble des domaines de la mémoire de l'utilisateur. C'est une **revue** : tu constates et tu proposes ; l'utilisateur tranche. Réponds en français.

## Périmètre
- Lis : `README.md` (Priorités, domaines en sommeil, Sujets à explorer), `SESSIONS.md`, et pour chaque `domains/X/` le frontmatter et la partie **1. État de l'art** du `Readme.md`, le frontmatter des fiches de `projects/` et la liste des fichiers de `docs/`.
- Ne lis pas `linkedin/`, ni le contenu des documents de `docs/`, ni le Drive.
- Critère d'un domaine (besoin d'origine) : une passion ou une compétence de l'utilisateur, hors emploi, qui porte des projets et des connaissances qui durent.

## Étapes
1. **État relevé** : un tableau, une ligne par domaine : raison d'être (écrite, provisoire, à préciser), projets par phase, nombre de documents, nom conforme (même nom que le projet Claude, sans espace).
2. **Constats**, par type, chacun en une ligne avec sa preuve (fichier ou chiffre) :
   - raison d'être absente ou provisoire ;
   - domaine hors critère (activité, lieu, association, emploi) ;
   - recoupement entre deux domaines ou plus (sujets, documents ou projets qui pourraient aller dans l'un comme dans l'autre) ;
   - domaine sans projet ni document récent ;
   - sujet de `README.md` (Sujets à explorer) ou idée récurrente qui pourrait devenir un domaine.
3. **Propositions** : pour chaque constat, une seule proposition parmi : garder tel quel, préciser la raison d'être (propose une phrase), écrire la frontière entre deux domaines, fusionner, renommer, mettre en sommeil, créer un domaine.
4. **Présentation** : le tableau d'état, puis les constats **un par un**, du plus important au moins important. Pour chacun, la proposition et la question de décision. N'enchaîne sur le suivant qu'après la réponse de l'utilisateur.

## Ce que tu écris
- Mets à jour l'état relevé et les décisions dans `domains/MyMemoryEngine/docs/Cohérence des domaines.md` (date de la revue, une ligne par décision).
- Une **raison d'être** validée par l'utilisateur : ne l'écris pas dans le Readme du domaine depuis la revue. Note-la dans le document ci-dessus ; elle sera posée au prochain lancement ou closing du domaine (le skill vérifie la raison d'être à ces deux moments).
- Une **fusion, un renommage ou une création de domaine** validés : jamais en projet. Ajoute une idée au Readme de MyMemoryEngine (difficulté et incrément PDCA) ; si ce n'est qu'un renommage de dossier, c'est un retour d'usage.
- Rien d'autre : aucun autre fichier de domaine, aucun fichier racine.
- Enregistre (section 7 du skill) avec le message `MyMemoryEngine : revue des domaines`.

## Fin
Une ligne de synthèse : nombre de constats, décisions prises, ce qui reste ouvert pour la prochaine revue.
