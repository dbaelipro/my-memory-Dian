---
type: system
command: tâche planifiée « Revue hebdomadaire » (samedi matin)
updated: 2026-12-17
---
# Revue hebdomadaire

%% Prompt de la tâche planifiée du samedi matin, décidée par l'utilisateur. Il vit dans le dépôt : il se modifie par un commit, sans toucher à la tâche planifiée ni redéployer le skill. Se lance aussi à la main depuis la conversation Main. %%

Tu fais la revue hebdomadaire de la mémoire de l'utilisateur, en **deux temps** (la revue de GTD est une cérémonie qu'il fait lui-même, avec toi) :
- **Préparation** (seul, le samedi à 8 h 40) : les étapes 1 à 9 ci-dessous, qui constatent et résument ; tu ne décides rien et tu ne traites aucun message à la place d'une area. Tu écris `REVUE.md`, puis tu ajoutes une ligne à la section Messages de `MAIN.md` : `- AAAA-MM-JJ — revue hebdomadaire prête : lance /memory-engine revue dans Main`. Le fil « Revue hebdomadaire » reçoit le compte rendu de la préparation.
- **Cérémonie** (avec l'utilisateur, dans la conversation Main, lancée par `/memory-engine revue`) : voir la section « Cérémonie » plus bas. Tu poses **une question à la fois**, tu attends sa réponse, tu notes ses décisions.

Pendant la préparation, c'est une **revue** : tu constates et tu résumes, tu ne décides rien et tu ne traites aucun message à la place d'une area. Réponds en français, en phrases courtes, lisibles sur mobile (pas de tableau dans le compte rendu final).

## Cadre
- Le dépôt de la mémoire est indiqué dans `_memory_engine/settings.md` : ajoute-le à la session s'il n'y est pas, clone-le, puis `git pull --ff-only origin main`. Lis `_memory_engine/Conventions.md`.
- Pendant la préparation, tu n'écris qu'un fichier : `REVUE.md` à la racine (réécrit chaque semaine, l'historique Git garde les précédentes), plus `SESSIONS.md` par le script. Rien dans `areas/`, ni dans `sources/linkedin/`. Pendant la cérémonie, tu écris aussi `MAIN.md` (Priorités, Inbox, Messages), selon les décisions de l'utilisateur.
- Période : les sept derniers jours avant l'heure de la revue.

## Étapes
1. `python3 _memory_engine/bin/sessions.py` (obligatoire) : note ses alertes et ses problèmes.
2. **Messages** : pour chaque `areas/X/Readme.md`, et pour `MAIN.md` (Main), lis la section **Messages** en fin de fichier. Un message encore présent n'est pas pris en compte. Pour chaque destinataire qui en a : le nombre, la date du plus ancien, et un résumé d'une ligne par message. Si aucun message n'attend nulle part, dis-le en une ligne.
3. **Projets actifs et priorité** : depuis `SESSIONS.md`, les projets en `organizing`, `running` et `closing`, dans l'ordre du `weight` ; pour chacun, sa prochaine action (fiche, section Prochaine action) et son `updated`. Signale un projet actif sans `updated` depuis plus de quatorze jours, et l'alerte au-delà de cinq projets actifs. Relance chaque projet dont `waiting_for` date de plus de sept jours (`waiting_since`) : qui attend-on, que faire ?
4. **Avancées de la semaine** : `git log --since="7 days ago" --pretty="%h %ad %s" --date=short` ; regroupe les commits par area (préfixe du message `X/Y :` ou `X :`), et résume en une ligne par area ce qui a avancé. Les commits `racine :`, `systeme :` et ceux de la collecte LinkedIn forment un groupe à part. Une area sans commit n'est pas cité.
5. **Activité et priorités** : compare l'activité de la semaine (étape 4), area par area, aux **Priorités** de `MAIN.md`. Signale chaque priorité sans aucune trace dans la semaine, et chaque échéance écrite dans les Priorités déjà passée.
6. **Dispersion** : le nombre de projets ouverts (actifs et en collecte) et d'areas touchés dans la semaine ; les projets ouverts (fiche créée) et fermés (passés en `monitoring` ou `cancelled`) dans la semaine ; la part de l'outillage (commits `MyMemoryEngine`, `systeme :`, collecte LinkedIn) dans l'ensemble des commits, en pourcentage.
7. **Collecte LinkedIn** : `python3 _memory_engine/bin/linkedin.py last` ; au-delà de sept jours, propose de lancer l'agent `linkedin-collect` depuis Main (ordinateur allumé, Chrome ouvert). Puis `python3 _memory_engine/bin/linkedin.py pending` : signale les notes encore à ranger par area, sans rien ranger (le rangement se lance depuis Main, area par area).
8. **Retours d'usage** : le nombre de lignes du tableau Retours d'usage du Readme de MyMemoryEngine ; à partir de trois, signale-le.
9. Écris `REVUE.md` : frontmatter `type: root`, `updated: <date>`, puis les sections Messages en attente, Projets actifs, Avancées de la semaine, Activité et priorités, Dispersion, Signaux (sessions.py, LinkedIn, retours d'usage). Enregistre : `git pull --ff-only origin main`, un commit `racine : revue hebdomadaire <date>`, terminé par `Claude-Session: <lien de la session>` (`echo "https://claude.ai/code/session_${CLAUDE_CODE_REMOTE_SESSION_ID#cse_}"`), puis `git push origin main`.
10. Termine par un compte rendu de dix lignes au plus : messages en attente (par area), les trois premiers projets actifs avec leur prochaine action, les avancées marquantes, les priorités sans trace, la dispersion en une ligne, les signaux, et le lien vers `REVUE.md`.

## Cérémonie (avec l'utilisateur, dans Main, une question à la fois)
Elle se lance par `/memory-engine revue` dans la conversation Main, après la préparation : lis `REVUE.md`, retire de `MAIN.md` la ligne « revue hebdomadaire prête », puis déroule les points.
Les trois temps de GTD (*get clear*, *get current*, *get creative*). Annonce où on en est (« point 2/9 »), une seule question par message, courtes phrases, sans tableau. Ce que l'utilisateur décide est écrit tout de suite (commit `racine : revue <date>` pour `MAIN.md` ; les décisions d'une area passent par un message à son Readme, jamais par une écriture directe dans l'area).
1. **Vider la tête** (*get clear*) : « Qu'est-ce qui te trotte dans la tête ? » Chaque réponse est une ligne de l'Inbox de `MAIN.md`, une idée de Readme, ou rien ; demande lequel, une ligne à la fois, jusqu'à « rien d'autre ».
2. **Vider l'Inbox jusqu'à zéro** : reprends les lignes de l'Inbox de `MAIN.md`, une par une : ranger dans une area (source dans `docs/resources/`, idée dans un Readme, message), en faire un projet (`brainstorming`), ou supprimer. Zéro ligne à la fin.
3. **Messages en attente** : pour chaque area qui en a, ce que chaque message devient.
4. **Mettre à jour** (*get current*), projet par projet, dans l'ordre du `weight` : sa prochaine action est-elle juste ? bloqué par quelqu'un (`waiting_for`) ? Une question par projet : continuer, passer en attente, rebasculer en `brainstorming`, ou fermer (closing).
5. **Priorités** de `MAIN.md` : à jour avec les poids ? une échéance passée ? un seul ordre pour tous les projets.
6. **Une semaine à venir** : quel est LE projet de la semaine, et sa première action ? Une seule réponse.
7. **Prendre du recul** (*get creative*) : une idée du Readme à promouvoir, un projet à abandonner (`cancelled`), une area sans projet à réveiller. Une seule suggestion à la fois, sans insister.
8. **Clôture** : mets à jour `MAIN.md` (Priorités, Inbox, Messages) et `REVUE.md`, enregistre, et résume en cinq lignes ce qui a été décidé.
L'utilisateur peut dire « stop » à tout moment : ce qui est décidé est déjà écrit, le reste attend la semaine suivante.
