---
type: system
command: /memory-engine revue-areas
updated: 2026-11-16
---
# Revue de cohérence des areas

%% Prompt de la sous-commande `/memory-engine revue-areas`. Il vit dans le dépôt, pas dans le skill déployé : il se modifie par un commit, sans redéployer le skill. %%

Tu fais la revue de cohérence de l'ensemble des areas de la mémoire de l'utilisateur. C'est une **revue** : tu constates et tu proposes ; l'utilisateur tranche. Réponds en français.

## Périmètre
- Lis : `MAIN.md` (Priorités, areas en sommeil, Inbox), `SESSIONS.md`, et pour chaque `areas/X/` le frontmatter et la partie **1. État de l'art** du `Readme.md`, le frontmatter des fiches de `projects/` et la liste des fichiers de `docs/`.
- Ne lis pas `sources/linkedin/`, ni le contenu des documents de `docs/`, ni le Drive.
- Critère d'une area (besoin d'origine) : une passion ou une compétence de l'utilisateur, hors emploi, qui porte des projets et des connaissances qui durent.

## Étapes
1. **État relevé** : un tableau, une ligne par area : raison d'être (écrite, provisoire, à préciser), projets par phase, nombre de documents, nom conforme (même nom que le projet Claude, sans espace).
2. **Constats**, par type, chacun en une ligne avec sa preuve (fichier ou chiffre) :
   - raison d'être absente ou provisoire ;
   - area hors critère (activité, lieu, association, emploi) ;
   - recoupement entre deux areas ou plus (sujets, documents ou projets qui pourraient aller dans l'un comme dans l'autre) ;
   - area sans projet ni document récent ;
   - sujet de `MAIN.md` (Inbox) ou idée récurrente qui pourrait devenir une area.
3. **Propositions** : pour chaque constat, une seule proposition parmi : garder tel quel, préciser la raison d'être (propose une phrase), écrire la frontière entre deux areas, fusionner, renommer, mettre en sommeil, créer une area.
4. **Présentation** : le tableau d'état, puis les constats **un par un**, du plus important au moins important. Pour chacun, la proposition et la question de décision. N'enchaîne sur le suivant qu'après la réponse de l'utilisateur.

## Ce que tu écris
- Mets à jour l'état relevé et les décisions dans `areas/MyMemoryEngine/docs/Cohérence des areas.md` (date de la revue, une ligne par décision).
- Une **raison d'être** validée par l'utilisateur : ne l'écris pas dans le Readme de l'area depuis la revue. Note-la dans le document ci-dessus ; elle sera posée au prochain lancement ou closing de l'area (le skill vérifie la raison d'être à ces deux moments).
- Une **fusion, un renommage ou une création d'area** validés : jamais en projet. Ajoute une idée au Readme de MyMemoryEngine (difficulté et incrément PDCA) ; si ce n'est qu'un renommage de dossier, c'est un retour d'usage.
- Rien d'autre : aucun autre fichier d'area, aucun fichier racine.
- Enregistre (section 7 du skill) avec le message `MyMemoryEngine : revue des areas`.

## Fin
Une ligne de synthèse : nombre de constats, décisions prises, ce qui reste ouvert pour la prochaine revue.
