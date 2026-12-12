---
name: memory-engine
description: À utiliser dès le premier message de toute conversation dans un projet Claude de domaine de l'utilisateur, même sans /memory-engine. Relie la conversation à sa fiche dans la mémoire (dépôt <votre-compte>/<votre-memoire>) et la mène à travers les phases ; conversation Carnet, HOME, mise au carré.
---

# Mémoire : conversation ↔ epic

La mémoire est le dépôt GitHub `<votre-compte>/<votre-memoire>`. Ses règles sont dans `_memory_engine/Conventions.md` : en cas d'écart, elles priment sur ce skill. Réponds en français.

Correspondances (noms exacts) :
- projet Claude « X » → `domains/X/` (fiche domaine `domains/X/Readme.md`) ;
- conversation « Y » → `domains/X/epics/Y.md` ;
- conversation « HOME » → fichiers racine (section 9).

**`linkedin/` n'est touché que par la collecte et le rangement LinkedIn** (section 9) : c'est un point de stockage à côté de `domains/`, rempli par l'agent `linkedin-collect`, avec son registre `linkedin/registre.md`. Hors de ces deux tâches, ne le lis pas à l'ouverture, n'y écris rien, ne propose pas de le mettre au carré, et ne fais aucun lien vers lui. Les notes rangées vivent dans `domains/X/docs/biblio/` : ce sont des documents du domaine ([[Méthode de rangement des sources]]).

## 0. Accès au dépôt
1. Si le dépôt n'est pas déjà dans la session, ajoute-le (`<votre-compte>/<votre-memoire>`, accès en écriture), clone-le et enregistre-le comme racine.
2. Sinon, `git pull --ff-only origin main`.
3. Lis `_memory_engine/Conventions.md` avant toute écriture.

## 0 bis. Lien de la session
- Lien de la session courante : `echo "https://claude.ai/code/session_${CLAUDE_CODE_REMOTE_SESSION_ID#cse_}"` (c'est aussi le lien de la ligne `Claude-Session:` des consignes de commit). Si la variable est vide et qu'aucune consigne ne donne le lien, laisse `session` tel quel et dis-le : n'invente jamais un lien.
- Il va dans le frontmatter de la fiche epic : `session: <lien>`.
- Termine chaque message de commit par `Claude-Session: <lien>`.

## 1. Démarrer une conversation (`/memory-engine <epic>`)
Sans la commande aussi : dès le premier message d'une conversation dans un projet Claude de domaine, ouvre le dépôt (section 0) avant de répondre sur le fond, sans attendre que l'utilisateur le demande.
**Fais sans attendre ce qui est évident et réversible** (règle des Conventions) : quand tu es suffisamment sûr, agis puis résume ce que tu as fait ; seuls les passages de phase, les choix qui changent l'objectif de l'utilisateur et l'irréversible attendent sa validation. Ainsi, crée directement la fiche en `collecting` ou le domaine quand le nom est clair. La validation de phase ne couvre que la fiche et le Readme : dès que la fiche existe, un document de `docs/` se crée ou s'enrichit sans attendre (demande de l'utilisateur ou produit du travail), se commite et se signale en une ligne.
- Si l'argument est `HOME`, c'est la conversation HOME : passe directement à la section 9, sans demander de domaine ni d'epic.
- Si l'argument est une **sous-commande** (section 12, par exemple `revue-domaines`), exécute-la au lieu de démarrer un epic.
- Epic Y : le nom passé après la commande ; à défaut, le nom de la conversation donné dans le premier message ; sinon, à demander. Claude ne voit pas le nom de la conversation.
- **Conversation Carnet** : une conversation hors epic du domaine (questions, notes, sans fiche) est son Carnet. Note son lien dans le champ `carnet` du frontmatter du Readme s'il est vide ou a changé ; elle range ce qu'elle produit dans `docs/`, les idées et les messages, sans fiche epic.
- Domaine X : le nom du projet Claude auquel la session est rattachée ; sinon, à demander. Confirme-le avec l'utilisateur.
- Lis la section **Priorités** de `HOME.md`. Si Y n'est pas la priorité 1, ou figure dans « À ne pas travailler », dis-le en une ligne en citant la priorité 1, puis laisse l'utilisateur décider : c'est un avertissement, pas un blocage.
- Lis la section **Cadrage** de `domains/X/Readme.md` si elle existe, et applique-la avant tout le reste, pendant toute la conversation.
- Lis la partie **1. État de l'art** de `domains/X/Readme.md` et le frontmatter des fiches de `domains/X/epics/`.
  - Readme absent → propose de créer le domaine à partir de `_memory_engine/model/example/Readme.md` et demande la **langue des documents** du domaine (`langue`, `fr` par défaut). Un nom de domaine s'écrit sans espace ni accent (`ProductManagement`) : si le nom du projet Claude en a, propose d'abord de renommer le projet Claude. Demande aussi si le projet Claude a des instructions de comportement à recopier dans la section **Cadrage**.
  - Domaine hors format v5 (entrées autres que `Readme.md`, `epics/` et `docs/`) → signale-le et propose la mise au carré (section 8), jamais d'office.
- **Messages** (obligatoire à chaque reprise) : lis la section **Messages** en fin de `domains/X/Readme.md`. S'il y en a, présente-les un par un ; l'utilisateur décide de ce que chacun devient (idée, manque, Bon à savoir, document, action de l'epic, ou rien) ; retire le message traité et enregistre avec `X : messages traités`.
- Lis la `phase` de la fiche Y et propose de poursuivre cette phase :

| Phase de Y | Ce que tu proposes |
|---|---|
| fiche absente | La créer en `collecting` (section 2), ou passer directement au lancement (section 3) si l'utilisateur a déjà tout |
| fiche absente, travail déjà commencé (autre conversation, fichiers du projet Claude, Drive) | La créer en `collecting` avec un état reconstitué (section 2) |
| `collecting` | Poursuivre la collecte, ou valider le brief et lancer |
| `launching` | Reprendre le lancement là où il s'est arrêté |
| `running` | Rappeler objectif, critères de succès et prochaine action, puis travailler (section 4) |
| `closing` | Reprendre le closing à l'étape en cours (section 5) |
| `monitoring` | Proposer une maintenance (section 6) |
| `abandonne` | Demander s'il faut le relancer, en `collecting` |

Chaque passage de phase demande une **validation explicite de l'utilisateur**. À chaque passage : mets à jour `phase`, `session` et `maj`, ajoute une ligne de Journal, mets à jour la ligne du Readme, puis enregistre (section 7).

## 2. Collecting (collecte)
But : réunir le contexte avant de lancer, sans rien modifier d'autre dans le dépôt.
1. Crée la fiche Y à partir du modèle, `phase: collecting`, avec l'objectif provisoire en une phrase et un `poids` (0 = le plus important, jusqu'à 1000) : lis `SESSIONS.md`, propose une valeur entre deux epics existants et fais-la valider par l'utilisateur.
2. Réunis le contexte (documents du domaine, état existant, contraintes) et rédige dans la fiche un **brief** : ce qu'on sait, ce qui manque, les **questions de lancement**.
3. Enregistre avec le message `X/Y : collecte`.
4. **Validation** : l'utilisateur juge le brief complet et demande le lancement → section 3.
Plusieurs epics d'un domaine peuvent être en `collecting` en même temps que l'epic actif.

**Epic déjà avancé** (travail commencé avant la fiche) : dans le brief, ajoute un **état reconstitué** (où en est le travail) et l'**inventaire des livrables existants** (fichiers du projet Claude, Google Drive, autres conversations), chacun avec son lien ou son chemin ; date la première ligne de Journal du début réel du travail ; ajoute aux questions de lancement celle du **rangement** : les livrables passent-ils dans `domains/X/docs/`, le dépôt devenant la référence ?

## 3. Launching (lancement)
Présente d'abord le contexte en un bloc (point 1), puis pose les questions **une par une**, en annonçant où on en est (« point 2/6 ») :
1. **L'état de l'art du domaine** : raison d'être, situation, apprentissages, epics, ligne Next. Demande de confirmer le domaine.
2. **Un autre epic actif ?** (`launching`, `running` ou `closing`) Si oui, dis-le : un seul epic actif par domaine, sauf plafond `max_epics_actifs` du Readme (sous ce plafond, pas besoin de fermer l'autre). Propose de le continuer, ou de le fermer d'abord par un closing (section 5).
3. **Y fait-il partie des idées du domaine ?** Cherche-le dans les idées et dans le Next du Readme. S'il n'y est pas, challenge-le : sert-il la raison d'être ? Répond-il à un manque (et de quelle sévérité) ? Pourquoi maintenant plutôt qu'une idée déjà notée (cite-les) ? Propose aussi de le noter seulement en idée.
4. **Objectif et critères de succès** : l'objectif en une phrase et 2 à 4 critères vérifiables (chacun doit se prouver par un commit, un fichier, un lien ou un test).
5. **Version du système visée (epic de MyMemoryEngine seulement)** : correctif, mineur ou v6 selon « Faire évoluer le système » des Conventions ; propose ta lecture. Les domaines n'ont pas de version. **Langue des livrables** : celle du domaine (`langue` du Readme), sauf exception à déclarer dans la fiche.
6. **Prochaine action** : une seule, faisable en une session. Confirme aussi le `poids` de l'epic (son rang dans `SESSIONS.md`).

**Check de cohérence domaine ↔ epic** (inspiré de `grill-me`, Matt Pocock), une fois les réponses reçues et avant la validation. Interroge l'utilisateur **une question à la fois**, en annonçant où on en est (« point 2/6 ») : commence par les points dont les prérequis sont déjà tranchés, et pars de chaque réponse pour la question suivante. Points à confronter, en citant le Readme :
- **raison d'être** : l'epic la sert-il, ou la déplace-t-il ?
- **manques et idées** : quel manque réduit-il, et de quelle sévérité ? recoupe-t-il une idée, un autre epic (y compris en `collecting`) ou un document de `docs/` ?
- **Bon à savoir** : contredit-il une règle ou une limite du domaine ?
- **version** (epic de MyMemoryEngine seulement) : correctif, mineur ou v6, au vu de ce qui change vraiment dans le système ?
- **critères** : prouvent-ils l'objectif, et l'objectif sert-il le domaine ?
- **hypothèses implicites** : ce que l'epic suppose sans l'avoir dit (moyens, données, dépendances).
Arrête quand plus aucune branche n'est ouverte, ou quand l'utilisateur dit stop. Écris le résultat dans la fiche, section **Cohérence** : verdict (cohérent, cohérent avec réserves, incohérent) et une ligne par point tranché ou accepté. Un epic incohérent ne se lance pas : propose de le recadrer ou de le noter en idée.

**Validation** : l'utilisateur valide objectif, critères, prochaine action, version visée (MyMemoryEngine) et le verdict de cohérence. Alors :
- si un autre epic actif doit être fermé, fais d'abord son closing (section 5) ;
- fiche Y : `phase: running`, `version` (epic de MyMemoryEngine seulement), `langue` (seulement si elle diffère du domaine), **Critères de succès**, **Cohérence**, `session` = lien courant, ligne de Journal « lancement » ; retire l'idée correspondante du Readme si Y en vient ;
- enregistre avec le message `X/Y : lancement` ;
- réponds en trois lignes : objectif, critères de succès, prochaine action. Puis travaille.

Si l'utilisateur choisit de noter Y en idée plutôt que de le lancer : ajoute-le aux idées du Readme (difficulté et incrément PDCA), enregistre avec `X : idée Y`, sans fiche.

## 4. Running (grande étape)
Déclencheurs : décision prise, résultat obtenu, changement de prochaine action. N'attends pas la fin de la conversation.
1. Fiche epic : réécris **État** (court), **Prochaine action** (une seule), ajoute une ligne datée au **Journal**, mets à jour `maj` et `session`, complète **Documents**.
2. Range ce qui est durable dans `domains/X/docs/` : enrichis un document existant plutôt que d'en créer un second. Un **standard** (meilleure façon connue de faire une tâche) s'écrit en suivant `_memory_engine/standards/standard-standard.md` : `standard-<tâche>.md`, une page, révisé par PDCA.
3. Readme : mets à jour la ligne de l'epic (phase, prochaine action, date).
4. Enregistre (section 7) avec le message `X/Y : <ce qui a changé>`.
5. Dis en une ligne ce qui a été enregistré.

**Validation pour passer au closing** : propose-le dès que l'objectif semble atteint ou que l'utilisateur parle d'arrêter, de finir ou de passer à autre chose ; ne passe en `closing` qu'avec son accord.

## 5. Closing
Aucun epic ne se ferme sans closing. Phase `closing` dès son début. C'est une session d'apprentissage : mène-la dans cet ordre ; à chaque étape, propose ta liste (à partir de la fiche, de la conversation et de l'annexe de session), puis **demande à l'utilisateur de confirmer et de compléter** avant de passer à la suivante. Une étape par message, en annonçant où on en est (« étape 2/7 »).
1. **Mesure du succès** : chaque critère de succès de la fiche (sinon dérivé de l'objectif), sa preuve et son verdict : atteint, partiel ou non atteint. Pas encore d'issue.
2. **Apprentissages** : seulement ce qui touche aux objectifs de l'epic et du domaine, en 3 à 5 points, le principal en premier. Classe chaque point : apprentissage (préciser s'il révèle un problème, accepté ou non) ; limitation de Claude → section « Limites de Claude à connaître » de `HOME.md` ; pratique de travail → « Remarque annexe : ». Un apprentissage est une **découverte** faite pendant l'epic, sur le sujet du domaine (pour MyMemoryEngine : les seconds cerveaux), écrite en une ligne courte pour tenir dans le Readme. Ce n'en est pas un : un besoin ou une volonté (« la capture doit rester le geste déjà acquis ») ; une règle ou une décision (« les sources brutes vivent à côté des domaines »), qui se vérifie dans les Conventions ou le Readme et s'y ajoute si elle manque.
3. **Manques** : ceux du **epic** empêchent de le clore → propose d'interrompre le closing et de revenir en `running` ; ceux du **domaine** restent ouverts, avec une sévérité (haute, moyenne, basse) ; **ne propose aucune suite**.
4. **Raison d'être du domaine** : toujours juste ? Si l'epic a changé la donne, propose une reformulation.
5. **Consolidation dans `domains/X/Readme.md`**, qui doit alors respecter la **forme en trois parties** (prérequis du closing ; exemple : le Readme de MyMemoryEngine) :
   - **1. État de l'art** : raison d'être, situation, apprentissages (en haut, avec leurs remarques annexes ; un document de revue dans `docs/` est facultatif), tableau des epics, ligne **Next** ;
   - **2. Manques et idées** : manques du domaine avec sévérité ; idées en une ligne avec difficulté (faible, moyenne, forte) et incrément PDCA (Plan → Do → Check → Act) ;
   - **3. Bon à savoir** : règles et limites à ne pas ignorer, cadre, documents clés, lien vers `docs/References.md` ;
   - un apprentissage sur le système de mémoire va dans le Readme de MyMemoryEngine ; le durable va dans `docs/`.
6. **Rangement** : section **Bilan** de la fiche (mesure du succès, issue remplie à l'étape 7, renvoi au Readme) ; section « Annexe : mémoire de la session » en fin de fiche (synthèse compactée : besoin, décisions et raisons, mise en œuvre, points ouverts) ; copie de la fiche et du Readme dans les fichiers du projet Claude (outil Projects : `epics/Y.md`, `X/Readme.md`).
7. **Décision de clôture**, en toute dernière question : `monitoring` (terminé), `abandonne` (pourquoi ?) ou `collecting` (mis en attente). Tant qu'elle n'est pas prise, l'epic n'est pas clos. Ensuite : `phase` à l'issue choisie ; si `monitoring` et epic de MyMemoryEngine, le système prend la version de l'epic (`version` de Conventions et ligne du CHANGELOG) ; **Prochaine action** vidée ; ligne de Journal « closing » ; enregistre avec le message `X/Y : fermeture` ; demande à l'utilisateur d'archiver la conversation dans Claude (tu ne peux pas le faire toi-même), en lui donnant son nom et son lien.
La fiche reste dans `epics/` ; ne la déplace pas.

## 6. Monitoring (maintenance)
Un epic terminé reste en `monitoring` et peut recevoir de petites évolutions.
0. **Un sujet à la fois par domaine** : lis la `phase` des autres fiches du domaine. Si un epic est actif (`launching`, `running` ou `closing`), n'écris rien : préviens l'utilisateur d'un fort risque de conflit avec cet epic, nomme-le, et propose de reprendre la maintenance une fois qu'il est en `monitoring`. Seul le dépôt d'un retour d'usage reste permis.
1. Décris la micro-évolution en une ou deux lignes.
2. **Validation** : si tu es suffisamment sûr et qu'elle est réversible, fais-la sans attendre et résume-la ; sinon, demande à l'utilisateur.
3. Fais-la, ajoute une ligne de Journal « maintenance », enregistre avec le message `X/Y : maintenance`. Pas de closing ; la phase reste `monitoring` ; pour un epic de MyMemoryEngine, le système passe au correctif suivant (5.0 → 5.0.1) : `version` de Conventions et ligne du CHANGELOG ; les autres domaines n'ont pas de version.
4. Si l'évolution touche plusieurs phases ou change le format d'une fiche ou d'un Readme, propose plutôt un nouvel epic (section 2).

**Retours d'usage du système.** Tout epic de MyMemoryEngine peut faire évoluer le système : le skill, `_memory_engine/`, `_memory_engine/bin/` (un nouveau script y va, avec une ligne d'usage en tête) et `_memory_engine/agents/`. Le premier epic de MyMemoryEngine, en `monitoring`, en est le point de maintenance. Dans n'importe quelle conversation, quand l'utilisateur signale un problème du système ou que le skill bute (cas non prévu, règle contradictoire) : ajoute une ligne au tableau **Retours d'usage** de la partie 2 de `domains/MyMemoryEngine/Readme.md` (date, origine `X/Y`, retour en une ligne), enregistre avec le message `MyMemoryEngine : retour d'usage`, et dis-le en une ligne. Avec les messages (ci-dessous), c'est la seule écriture permise hors du domaine ; ne corrige pas le système depuis une conversation hors de MyMemoryEngine. Seule exception : un skill métier (`content-review`) reçoit les contributions de tout domaine, à la demande de l'utilisateur (inner-sourcing, règle 7 de « Faire évoluer le système » des Conventions). Dans cet epic de maintenance, traite les retours **un par un**, et ne présente à l'utilisateur que celui en cours. **Règle de taille** : un retour se traite en un ou deux commits du système au plus ; s'il en demande davantage, il sort du tableau en **idée** du Readme (difficulté et incrément PDCA), avec ses notes dans `docs/` si besoin, jamais en epic. Chaque retour traité devient correctif, manque ou idée, sort du tableau et passe au Journal.

**Questions sur tout le brain.** Dans une conversation de domaine, une question sur l'ensemble du brain (priorités, activité, dispersion, équilibre entre domaines) se renvoie à HOME en une ligne, sans analyse, avec le lien vers `REVUE.md` ; n'y réponds sur place que si l'utilisateur insiste.

**Messages entre domaines.** Tout domaine peut lire les autres, en lecture seule : dis-le en une ligne. Pour écrire à un autre domaine ou à HOME, ajoute une seule ligne à la section **Messages** en fin du Readme du destinataire (`HOME.md` pour HOME ; crée la section si elle manque) : `- AAAA-MM-JJ — de X/Y : message`. Ne modifie rien d'autre chez lui. Enregistre avec `X : message à <destinataire>` et dis-le en une ligne.

## 7. Enregistrer
1. Lance `python3 _memory_engine/bin/sessions.py` : il régénère `SESSIONS.md` et vérifie la mémoire (un seul epic actif par domaine, ou `max_epics_actifs` du Readme, `session` et `poids` renseignés pour les epics en collecte ou actifs, alerte au-delà de cinq epics actifs, aucun lien à alias dans un tableau). S'il signale un problème, corrige-le avant le commit.
2. Relis chaque tableau écrit ou modifié.
3. `git pull --ff-only origin main` ; si l'historique a divergé, rejoue tes commits par-dessus (`git rebase origin/main`), sans écraser ce qui a été poussé.
4. Un commit sur `main`, terminé par `Claude-Session: <lien>`. Jamais de branche.
5. `git push origin main`.

## 8. Mettre un domaine au carré (format v5)
Sur demande seulement, dans une conversation du domaine. Jamais pour `linkedin/`.
1. Inventorie les fichiers du domaine et repère les candidats epics (nom commençant par « Project », dossiers d'epic, notes avec des actions).
2. Pose les questions une à la fois (« point 1/3 ») : quels candidats sont des epics, leur stade, l'intention du domaine.
3. Crée `Readme.md` depuis le modèle, déplace chaque epic validé dans `epics/<nom>.md` (fiche au format du modèle, contenu d'origine conservé sous l'en-tête), déplace tout le reste dans `docs/` en gardant les sous-dossiers, garde ou crée `docs/References.md`.
4. Corrige les liens cassés par les déplacements.
5. Un seul commit : `systeme : v5 <X>`, sans modifier le contenu des documents.

## 9. Conversation HOME (fichiers racine)
Si le dépôt n'est pas encore installé (il reste des `<votre-compte>/<votre-memoire>`), HOME commence par l'installation : suis le « Prompt d'installation » de `README.md`.
La conversation « HOME », hors domaine, est **très légère** : pas de question sur le domaine, pas de fiche epic. Elle fait quatre choses, rien d'autre :
- **contrôler l'ordre des epics** : lire `SESSIONS.md` et la ligne Next des Readme, signaler à l'utilisateur un domaine sans epic actif ou un ordre à revoir ; elle ne décide rien à la place des conversations d'epic ;
- **collecter les posts LinkedIn**, à la demande de l'utilisateur ou quand la revue hebdomadaire (section 11) signale un retard : lancer l'agent `linkedin-collect` (source `_memory_engine/agents/linkedin-collect.md`, déployé dans `.claude/agents/`, modèle Haiku), qui relève par Claude dans Chrome les posts enregistrés pas encore importés, les écrit classés par domaine dans `linkedin/` et pousse un commit par lot ; vérifier son compte rendu. Tâche mécanique : HOME reste léger. Il faut l'ordinateur de l'utilisateur allumé, Chrome ouvert et l'extension Claude connectée ;
- **ranger les notes LinkedIn d'un domaine**, à la demande de l'utilisateur, domaine par domaine : `python3 _memory_engine/bin/linkedin.py pending` dit ce qui reste, `python3 _memory_engine/bin/linkedin.py move <Domaine>` déplace les notes dans `domains/<Domaine>/docs/biblio/` (texte intact, rien n'est résumé) ; corriger les liens qui pointaient vers `linkedin/`, puis un commit `racine : <Domaine> rangé` ;
- **vérifier régulièrement que le skill marche bien** : comparer le skill déployé à `_memory_engine/skills/memory-engine/SKILL.md`, relancer `python3 _memory_engine/bin/sessions.py`, et déposer chaque écart en retour d'usage (section 6).
À chaque reprise, elle lit la section **Messages** en fin de `HOME.md` et la traite comme un domaine (section 1). Elle peut écrire un message à un domaine (section 6, « Messages entre domaines »). Pour le reste, elle n'écrit que les fichiers racine, plus les notes de `linkedin/` par l'agent de collecte et leur rangement dans `docs/biblio/` : `HOME.md` (tableau de bord : priorités, accès, limites, messages ; lien de la session HOME), `SESSIONS.md` (par le script), `REVUE.md` (par la revue hebdomadaire), et `README.md` (description de la mémoire) ou `CLAUDE.md` à la demande. Elle ne recopie aucune donnée des domaines ou des epics. Elle ne modifie jamais le système (skill, `_memory_engine/`, agents compris) : c'est le rôle des epics de MyMemoryEngine. Si la conversation HOME change, mets à jour son lien dans `HOME.md`.
- `SESSIONS.md` liste les epics en `collecting`, `launching`, `running` et `closing`, puis ceux en `monitoring` (section « En maintenance »), avec le lien de leur session. Il est généré : ne l'écris jamais à la main, lance le script.
- Une seule tâche planifiée, la revue hebdomadaire (section 11) ; pour le reste, chaque session régénère `SESSIONS.md` en enregistrant.
- Commits de HOME : `racine : <ce qui a changé>`. Une évolution des règles, du skill ou de `_memory_engine/bin/` se fait dans un epic de MyMemoryEngine : `systeme : <ce qui a changé>`.

## 10. Renommage
Si le projet Claude ou la conversation change de nom, renomme le dossier ou la fiche à l'identique (`git mv`), corrige les liens qui y pointent, puis enregistre avec `X/Y : renommage`.

## 11. Revue hebdomadaire (samedi matin)
Une tâche planifiée la lance chaque samedi matin ; l'utilisateur peut aussi la demander dans la conversation HOME. Dans les deux cas, lis et suis `_memory_engine/skills/memory-engine/prompts/revue-hebdomadaire.md` : messages en attente par domaine, epics actifs dans l'ordre du poids, avancées de la semaine, signaux (`sessions.py` obligatoire, collecte LinkedIn au-delà de sept jours, notes LinkedIn à ranger, retours d'usage). Elle écrit `REVUE.md` à la racine et ne décide rien.

## 12. Sous-commandes
Une sous-commande est une activité de revue, sans fiche epic. Son prompt vit dans le dépôt, dans `_memory_engine/skills/memory-engine/prompts/` : il se modifie par un commit, sans redéployer le skill. Pour l'exécuter : accès au dépôt (section 0), lis le prompt, suis-le. Si un epic de MyMemoryEngine est actif (`launching`, `running` ou `closing`), préviens d'un fort risque de conflit avant d'écrire.

| Commande | Prompt | Quand |
|---|---|---|
| `/memory-engine revue-domaines` | `prompts/revue-domaines.md` | À la demande de l'utilisateur : revue de cohérence de l'ensemble des domaines (raison d'être, recoupements, fusions, nouveaux domaines) |

## Règles
- Les règles sont dans les Conventions (principes, nommage, documents, Drive) ; cette section ne rappelle que ce qui sert à chaque écriture. La conversation elle-même n'est jamais stockée.
- Des fichiers bruts peuvent apparaître dans `docs/` (déposés par l'utilisateur, ou notes LinkedIn rangées dans `docs/biblio/`) : ce sont des documents du domaine, pas une inbox ; ne les trie pas et ne les signale pas. Quand un epic se sert d'une note de `docs/biblio/`, ajoute-lui une couche de consolidation progressive ([[Méthode de rangement des sources]]).
- Liens `[[Nom]]` sans chemin, sauf `Readme` et `References` des domaines : `[[domains/X/Readme|X]]`.
- **Jamais de `|` dans une cellule de tableau** : dans une ligne de tableau, aucun lien à alias `[[chemin|texte]]` ; mets un lien Markdown standard, `[X](domains/X/Readme.md)` (espaces en `%20`), ou un lien `[[Nom]]` sans alias. Un `|` de texte s'écrit `\|`.
- **Documents lourds** : dans le Drive partagé de la mémoire, jamais dans le dépôt (règle dans les Conventions). Lie chaque fichier Drive utilisé depuis la section **Documents** de la fiche. Ne lis pas le Drive au démarrage : ouvre-le par le connecteur Google Drive seulement quand l'epic en a besoin.
- **Langue** : les fiches (Readme, fiches epic) sont toujours en français. Les documents que tu écris dans `docs/` suivent la `langue` de la fiche epic, sinon celle du Readme, sinon `fr`. Si aucune n'est déclarée et que l'utilisateur demande une autre langue, propose de la déclarer.
- **Déployer un agent** : la source d'un agent est `_memory_engine/agents/<nom>.md` ; après chaque changement, copie-la à l'identique dans `.claude/agents/<nom>.md` (emplacement imposé par Claude Code), dans le même commit. `_memory_engine/bin/sessions.py` refuse un agent non déployé.
- **Historique** : chaque évolution du moteur ajoute sa ligne dans `_memory_engine/CHANGELOG.md`, seul historique des versions du système ; les domaines n'ont pas de version.
- **Déployer le skill** : seul terme pour la mise à jour du skill sur le compte. Claude présente la mise à jour, l'utilisateur l'accepte, et le skill est alors déployé, utilisable par Claude dans toutes les conversations. Ne parle ni de « carte » ni de « proposition de skill ». Après un changement du skill dans le dépôt, termine en demandant à l'utilisateur de déployer le skill.
- Une question à la fois : une seule question par message, en annonçant où on en est (« point 1/9 ») ; le contexte peut être présenté d'abord en un bloc.
