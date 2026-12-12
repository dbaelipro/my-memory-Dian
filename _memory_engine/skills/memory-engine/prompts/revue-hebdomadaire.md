---
type: systeme
commande: tâche planifiée « Revue hebdomadaire » (samedi matin)
maj: 2026-12-12
---
# Revue hebdomadaire

%% Prompt de la tâche planifiée du samedi matin. Il vit dans le dépôt : il se modifie par un commit, sans toucher à la tâche planifiée ni redéployer le skill. Se lance aussi à la main depuis la conversation HOME. %%

Tu fais la revue hebdomadaire de la mémoire de l'utilisateur. C'est une **revue** : tu constates et tu résumes, tu ne décides rien et tu ne traites aucun message à la place d'un domaine. Réponds en français, en phrases courtes, lisibles sur mobile (pas de tableau dans le compte rendu final).

## Cadre
- Le dépôt est `<votre-compte>/<votre-memoire>` : ajoute-le à la session s'il n'y est pas, clone-le, puis `git pull --ff-only origin main`. Lis `_memory_engine/Conventions.md`.
- Tu n'écris qu'un fichier : `REVUE.md` à la racine (réécrit chaque semaine, l'historique Git garde les précédentes), plus `SESSIONS.md` par le script. Rien dans `domains/`, ni dans `linkedin/`.
- Période : les sept derniers jours avant l'heure de la revue.

## Étapes
1. `python3 _memory_engine/bin/sessions.py` (obligatoire) : note ses alertes et ses problèmes.
2. **Messages** : pour chaque `domains/X/Readme.md`, et pour `HOME.md` (HOME), lis la section **Messages** en fin de fichier. Un message encore présent n'est pas pris en compte. Pour chaque destinataire qui en a : le nombre, la date du plus ancien, et un résumé d'une ligne par message. Si aucun message n'attend nulle part, dis-le en une ligne.
3. **Epics actifs et priorité** : depuis `SESSIONS.md`, les epics en `launching`, `running` et `closing`, dans l'ordre du `poids` ; pour chacun, sa prochaine action (fiche, section Prochaine action) et son `maj`. Signale un epic actif sans `maj` depuis plus de quatorze jours, et l'alerte au-delà de cinq epics actifs.
4. **Avancées de la semaine** : `git log --since="7 days ago" --pretty="%h %ad %s" --date=short` ; regroupe les commits par domaine (préfixe du message `X/Y :` ou `X :`), et résume en une ligne par domaine ce qui a avancé. Les commits `racine :`, `systeme :` et ceux de la collecte LinkedIn forment un groupe à part. Un domaine sans commit n'est pas cité.
5. **Activité et priorités** : compare l'activité de la semaine (étape 4), domaine par domaine, aux **Priorités** de `HOME.md`. Signale chaque priorité sans aucune trace dans la semaine, et chaque échéance écrite dans les Priorités déjà passée.
6. **Dispersion** : le nombre d'epics ouverts (actifs et en collecte) et de domaines touchés dans la semaine ; les epics ouverts (fiche créée) et fermés (passés en `monitoring` ou `abandonne`) dans la semaine ; la part de l'outillage (commits `MyMemoryEngine`, `systeme :`, collecte LinkedIn) dans l'ensemble des commits, en pourcentage.
7. **Collecte LinkedIn** : `python3 _memory_engine/bin/linkedin.py last` ; au-delà de sept jours, propose de lancer l'agent `linkedin-collect` depuis HOME (ordinateur allumé, Chrome ouvert). Puis `python3 _memory_engine/bin/linkedin.py pending` : signale les notes encore à ranger par domaine, sans rien ranger (le rangement se lance depuis HOME, domaine par domaine).
8. **Retours d'usage** : le nombre de lignes du tableau Retours d'usage du Readme de MyMemoryEngine ; à partir de trois, signale-le.
9. Écris `REVUE.md` : frontmatter `type: racine`, `maj: <date>`, puis les sections Messages en attente, Epics actifs, Avancées de la semaine, Activité et priorités, Dispersion, Signaux (sessions.py, LinkedIn, retours d'usage). Enregistre : `git pull --ff-only origin main`, un commit `racine : revue hebdomadaire <date>`, terminé par `Claude-Session: <lien de la session>` (`echo "https://claude.ai/code/session_${CLAUDE_CODE_REMOTE_SESSION_ID#cse_}"`), puis `git push origin main`.
10. Termine par un compte rendu de dix lignes au plus : messages en attente (par domaine), les trois premiers epics actifs avec leur prochaine action, les avancées marquantes, les priorités sans trace, la dispersion en une ligne, les signaux, et le lien vers `REVUE.md`.
