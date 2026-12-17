---
name: memory-engine
description: À utiliser dès le premier message de toute conversation dans un projet Claude d'area de l'utilisateur, même sans /memory-engine. Relie la conversation à sa fiche dans la mémoire et la mène à travers les phases ; conversation Home, Main, mise au carré.
---

# Mémoire : conversation ↔ projet

**Version du moteur : 6.0.27.** Si `_memory_engine/Conventions.md` annonce une autre version, ce skill est périmé : dis-le à l'utilisateur, qui le redéploie.

La mémoire est un dépôt GitHub privé de l'utilisateur. Les réglages de l'utilisateur (propriétaire, langue, tâches) sont dans `_memory_engine/settings.md`. Ses règles sont dans `_memory_engine/Conventions.md` : en cas d'écart, elles priment sur ce skill. Réponds en français.

Correspondances (noms exacts) :
- projet Claude « X » → `areas/X/` (fiche area `areas/X/Readme.md`) ;
- conversation « Y » → `areas/X/projects/Y.md` ;
- conversation « Main » → fichiers racine (section 9).

**`sources/linkedin/` n'est touché que par la collecte et le rangement LinkedIn** (section 9) : c'est un point de stockage à côté de `areas/`, rempli par l'agent `linkedin-collect`, avec son registre `sources/linkedin/registry.md`. Hors de ces deux tâches, ne le lis pas à l'ouverture, n'y écris rien, ne propose pas de le mettre au carré, et ne fais aucun lien vers lui. Les notes rangées vivent dans `areas/X/docs/resources/` : ce sont des documents de l'area ([[Source filing method]]).

## 0. Accès au dépôt
1. Si le dépôt n'est pas déjà dans la session, ajoute-le (le dépôt de la mémoire de l'utilisateur, nommé dans ses réglages ou, à défaut, demandé ; accès en écriture), clone-le et enregistre-le comme racine.
2. Sinon, `git pull --ff-only origin main`.
3. Lis `_memory_engine/Conventions.md` avant toute écriture.

## 0 bis. Lien de la session
- Lien de la session courante : `echo "https://claude.ai/code/session_${CLAUDE_CODE_REMOTE_SESSION_ID#cse_}"` (c'est aussi le lien de la ligne `Claude-Session:` des consignes de commit). Si la variable est vide et qu'aucune consigne ne donne le lien, laisse `session` tel quel et dis-le : n'invente jamais un lien.
- Il va dans le frontmatter de la fiche projet : `session: <lien>`.
- Termine chaque message de commit par `Claude-Session: <lien>`.

## 1. Démarrer une conversation (`/memory-engine <projet>`)
Sans la commande aussi : dès le premier message d'une conversation dans un projet Claude d'area, ouvre le dépôt (section 0) avant de répondre sur le fond, sans attendre que l'utilisateur le demande.
**Fais sans attendre ce qui est évident et réversible** (`standard-conversation-ritual`) : quand tu es suffisamment sûr, agis puis résume ce que tu as fait ; seuls les passages de phase, les choix qui changent l'objectif de l'utilisateur et l'irréversible attendent sa validation. Ainsi, crée directement la fiche en `brainstorming` ou l'area quand le nom est clair. La validation de phase ne couvre que la fiche et le Readme : dès que la fiche existe, un document de `docs/` se crée ou s'enrichit sans attendre (demande de l'utilisateur ou produit du travail), se commite et se signale en une ligne.
- **Toute conversation passe par le dépôt** : toute conversation dans un projet Claude d'area se gère avec le dépôt, sauf refus de l'utilisateur. Dès que l'area est connue, demande en une question : **projet** (avec fiche, nom à confirmer) ou **Home** de l'area (conversation hors projet, qui porte aussi l'ad hoc) ? Ne le devine pas, même si le premier message ressemble à un projet. Une conversation qui n'a pas été rattachée au dépôt n'existe pas pour la mémoire : rattache-la avant de travailler, et note qu'il n'y a pas d'autre cas (sauf refus de l'utilisateur, à consigner dans sa réponse).
- **Une conversation, un seul projet** : si l'utilisateur veut finir, clore ou faire avancer un autre projet que le tien, demande-lui d'aller le faire dans la conversation de ce projet (lien dans `SESSIONS.md`) et ne le traite pas ici ; liste seulement ce qui reste ouvert et ce qu'il faut y apporter.
- Si l'argument est `Main`, c'est la conversation Main : passe directement à la section 9, sans demander d'area ni de projet.
- Si l'argument est une **sous-commande** (section 12, par exemple `revue-areas`), exécute-la au lieu de démarrer un projet.
- Projet Y : le nom passé après la commande ; à défaut, le nom de la conversation donné dans le premier message ; sinon, à demander. Claude ne voit pas le nom de la conversation.
- **Conversation Home** : une conversation hors projet de l'area (questions, notes, sans fiche) est sa Home. Note son lien dans le champ `home` du frontmatter du Readme s'il est vide ou a changé ; elle range ce qu'elle produit dans `docs/`, les idées et les messages, sans fiche projet.
- Area X : le nom du projet Claude auquel la session est rattachée ; sinon, à demander. Confirme-le avec l'utilisateur.
- Lis la section **Priorités** de `MAIN.md` (racine). Si Y n'est pas la priorité 1 (l'ordre suit le `weight` des fiches), dis-le en une ligne en citant la priorité 1, puis laisse l'utilisateur décider : c'est un avertissement, pas un blocage.
- Lis la section **Cadrage** de `areas/X/Readme.md` si elle existe, et applique-la avant tout le reste, pendant toute la conversation.
- Lis la partie **1. État de l'art** de `areas/X/Readme.md` et le frontmatter des fiches de `areas/X/projects/`.
  - Readme absent → propose de créer l'area à partir de `_memory_engine/model/example/Readme.md` et demande la **langue des documents** de l'area (`language`, `fr` par défaut). Un nom d'area s'écrit sans espace ni accent (`MyCareer`) : si le nom du projet Claude en a, propose d'abord de renommer le projet Claude. Demande aussi si le projet Claude a des instructions de comportement à recopier dans la section **Cadrage**. Propose enfin de décrire la **pratique** de l'area dans `docs/standards/`, en partant des standards de référence `standard-gtd-practice` et `standard-second-brain-practice` (dans `areas/MyMemoryEngine/docs/standards/`) avec leur Gap analysis : ne réinvente pas la roue.
  - Area hors format v6 (entrées autres que `Readme.md`, `projects/` et `docs/`) → signale-le et propose la mise au carré (section 8), jamais d'office.
- **Messages** (obligatoire à chaque reprise) : lis la section **Messages** en fin de `areas/X/Readme.md`. S'il y en a, présente-les un par un ; l'utilisateur décide de ce que chacun devient (idée, manque, Bon à savoir, document, action du projet, ou rien) ; retire le message traité et enregistre avec `X : messages traités`.
- **Pas de travail sans fiche** : une conversation qui travaille sur un projet (livrables, commits, décisions) crée sa fiche en `brainstorming` dès son premier travail, sans attendre (sinon ni `sessions.py` ni ce skill ne peuvent appliquer « un projet actif par area »).
- Lis la `phase` de la fiche Y et propose de poursuivre cette phase :

| Phase de Y | Ce que tu proposes |
|---|---|
| fiche absente | La créer en `brainstorming` (section 2), ou passer directement au lancement (section 3) si l'utilisateur a déjà tout |
| fiche absente, travail déjà commencé (autre conversation, fichiers du projet Claude, Drive) | La créer en `brainstorming` avec un état reconstitué (section 2) |
| `brainstorming` | Poursuivre la collecte, ou valider le brief et lancer |
| `organizing` | Reprendre le lancement là où il s'est arrêté |
| `running` | Rappeler objectif, critères de succès et prochaine action, puis travailler (section 4) |
| `closing` | Reprendre le closing à l'étape en cours (section 5) |
| `monitoring` | Proposer une maintenance (section 6) |
| `cancelled` | Demander s'il faut le relancer, en `brainstorming` |

Chaque passage de phase demande une **validation explicite de l'utilisateur**. À chaque passage : mets à jour `phase`, `session` et `updated`, ajoute une ligne de Journal, mets à jour la ligne du Readme, puis enregistre (section 7).

## 2. Brainstorming (collecte)
But : réunir le contexte avant de lancer, sans rien modifier d'autre dans le dépôt.
1. Crée la fiche Y à partir du modèle, `phase: brainstorming`, avec l'objectif provisoire en une phrase et, si on la connaît, la raison d'être et un `weight` (0 = le plus important, jusqu'à 1000) : lis `SESSIONS.md`, propose une valeur entre deux projets existants et fais-la valider par l'utilisateur.
2. Réunis le contexte (documents de l'area, état existant, contraintes) et rédige dans la fiche un **brief** : ce qu'on sait, ce qui manque, les **questions de lancement**. **Ne réinvente pas la roue** : cherche d'abord dans `docs/` et `docs/resources/` de l'area, puis fais une recherche externe poussée (méthodes, outils, skills existants), et note dans le brief ce qui existe déjà, avec ses liens ; s'il n'y a rien, demande à l'utilisateur s'il connaît une référence.
3. Enregistre avec le message `X/Y : collecte`.
4. **Validation** : l'utilisateur juge le brief complet et demande le lancement → section 3.
Plusieurs projets d'une area peuvent être en `brainstorming` en même temps que le projet actif.

**Projet déjà avancé** (travail commencé avant la fiche) : dans le brief, ajoute un **état reconstitué** (où en est le travail) et l'**inventaire des livrables existants** (fichiers du projet Claude, Google Drive, autres conversations), chacun avec son lien ou son chemin ; date la première ligne de Journal du début réel du travail ; ajoute aux questions de lancement celle du **rangement** : les livrables passent-ils dans `areas/X/docs/`, le dépôt devenant la référence ?

## 3. Organizing (lancement)
Présente d'abord le contexte en un bloc (point 1), puis pose les questions **une par une**, en annonçant où on en est (« point 2/7 ») :
1. **L'état de l'art de l'area** : raison d'être, situation, apprentissages, projets, ligne Next. Demande de confirmer l'area, puis propose le **nettoyage juste à temps** de ses notes (skill `second-brain`, au plus cinq notes à archiver) avant de poser l'objectif.
2. **Un autre projet actif ?** (`organizing`, `running` ou `closing`) Si oui, dis-le : un seul projet actif par area, sauf plafond `max_active_projects` du Readme (sous ce plafond, pas besoin de fermer l'autre). Propose de le continuer, de le fermer d'abord par un closing (section 5), ou de laisser Y en `brainstorming` jusqu'à ce qu'il se libère.
3. **Y fait-il partie des idées de l'area ?** Cherche-le dans les idées et dans le Next du Readme. S'il n'y est pas, challenge-le : sert-il la raison d'être ? Répond-il à un manque (et de quelle sévérité) ? Pourquoi maintenant plutôt qu'une idée déjà notée (cite-les) ? Propose aussi de le noter seulement en idée.
4. **Raison d'être du projet** (Natural Planning Model, David Allen) : pourquoi le faire, et les principes qui le guident (ce qu'on s'interdit). Une ou deux phrases ; reprends celle du brief si elle y est.
5. **Résultat visé et critères de succès** : le résultat visé vu comme réussi, en une phrase (c'est l'objectif de la fiche), et 2 à 4 critères vérifiables (chacun doit se prouver par un commit, un fichier, un lien ou un test). Relis le brief point par point : l'objectif et les critères doivent couvrir **tout** ce qu'il contient (méthode, skills, recherche, livrables) ; un point du brief non couvert est soit ajouté, soit écarté explicitement.
6. **Version du système visée (projet de MyMemoryEngine seulement)** : correctif, mineur ou majeur selon `standard-engine` ; propose ta lecture. Les areas n'ont pas de version. **Langue des livrables** : celle de l'area (`language` du Readme), sauf exception à déclarer dans la fiche.
7. **Prochaine action** : une seule, faisable en une session. Confirme aussi le `weight` du projet (son rang dans `SESSIONS.md`).

**Check de cohérence area ↔ projet** (inspiré de `grill-me`, Matt Pocock), une fois les réponses reçues et avant la validation. Interroge l'utilisateur **une question à la fois**, en annonçant où on en est (« point 2/6 ») : commence par les points dont les prérequis sont déjà tranchés, et pars de chaque réponse pour la question suivante. Points à confronter, en citant le Readme :
- **raison d'être** : le projet la sert-il, ou la déplace-t-il ?
- **manques et idées** : quel manque réduit-il, et de quelle sévérité ? recoupe-t-il une idée, un autre projet (y compris en `brainstorming`), un document de `docs/` ou une méthode existante (réinvente-t-il la roue) ?
- **Bon à savoir** : contredit-il une règle ou une limite de l'area ?
- **version** (projet de MyMemoryEngine seulement) : correctif, mineur ou majeur, au vu de ce qui change vraiment dans le système ?
- **critères** : prouvent-ils l'objectif, et l'objectif sert-il l'area ?
- **hypothèses implicites** : ce que le projet suppose sans l'avoir dit (moyens, données, dépendances).
Arrête quand plus aucune branche n'est ouverte, ou quand l'utilisateur dit stop. Écris le résultat dans la fiche, section **Cohérence** : verdict (cohérent, cohérent avec réserves, incohérent) et une ligne par point tranché ou accepté. Un projet incohérent ne se lance pas : propose de le recadrer ou de le noter en idée.

**Validation** : l'utilisateur valide objectif, critères, prochaine action, version visée (MyMemoryEngine) et le verdict de cohérence. Alors :
- si un autre projet actif doit être fermé, fais d'abord son closing (section 5) ;
- fiche Y : `phase: running`, `version` (projet de MyMemoryEngine seulement), `language` (seulement si elle diffère de l'area), **Critères de succès**, **Cohérence**, `session` = lien courant, ligne de Journal « lancement » ; retire l'idée correspondante du Readme si Y en vient ;
- enregistre avec le message `X/Y : lancement` ;
- réponds en trois lignes : objectif, critères de succès, prochaine action. Puis travaille.

Si l'utilisateur choisit de noter Y en idée plutôt que de le lancer : ajoute-le aux idées du Readme (difficulté et incrément PDCA), enregistre avec `X : idée Y`, sans fiche.

## 4. Running (grande étape)
Déclencheurs : décision prise, résultat obtenu, changement de prochaine action. N'attends pas la fin de la conversation.
1. Fiche projet : si la prochaine action est bloquée par quelqu'un d'autre (Waiting For de GTD), note `waiting_for: <qui> — <quoi>` et `waiting_since: AAAA-MM-JJ` dans le frontmatter, et retire-les quand c'est levé ; réécris **État** (court), **Prochaine action** (une seule), ajoute une ligne datée au **Journal**, mets à jour `updated` et `session`, complète **Documents**. Si le périmètre a bougé (méthode, livrable ou recherche ajoutés), recadre **Objectif** et **Critères de succès** dans la même grande étape, et note-le au Journal.
2. Range ce qui est durable dans `areas/X/docs/` : enrichis un document existant plutôt que d'en créer un second. Un **standard** (meilleure façon connue de faire une tâche) s'écrit en suivant `_memory_engine/standards/standard-standard.md` : `areas/X/docs/standards/standard-<tâche>.md`, une page, révisé par PDCA.
3. Readme : mets à jour la ligne du projet (phase, prochaine action, date).
4. Enregistre (section 7) avec le message `X/Y : <ce qui a changé>`.
5. Dis en une ligne ce qui a été enregistré.

**Validation pour passer au closing** : propose-le dès que l'objectif semble atteint ou que l'utilisateur parle d'arrêter, de finir ou de passer à autre chose ; ne passe en `closing` qu'avec son accord.

## 5. Closing
Aucun projet ne se ferme sans closing. Phase `closing` dès son début. C'est une session d'apprentissage : mène-la dans cet ordre ; à chaque étape, propose ta liste (à partir de la fiche, de la conversation et de l'annexe de session), puis **demande à l'utilisateur de confirmer et de compléter** avant de passer à la suivante. Une étape par message, en annonçant où on en est (« étape 2/8 »). Le projet d'abord (étapes 1 à 6), l'outillage du brain ensuite (étape 7), la décision en dernier : ne mélange pas les retours sur le projet et ceux sur les phases ou le skill.
1. **Mesure du succès** : chaque critère de succès de la fiche (sinon dérivé de l'objectif), sa preuve et son verdict : atteint, partiel ou non atteint. Pas encore d'issue.
2. **Apprentissages** : seulement ce qui touche aux objectifs du projet et de l'area, en 3 à 5 points, le principal en premier. Classe chaque point : apprentissage (préciser s'il révèle un problème, accepté ou non) ; limitation de Claude → section « Limites de Claude à connaître » de `MAIN.md` ; pratique de travail → « Remarque annexe : ». Un apprentissage est une **découverte** faite pendant le projet, sur le sujet de l'area (pour MyMemoryEngine : les seconds cerveaux), écrite en une ligne courte pour tenir dans le Readme. Ce n'en est pas un : un besoin ou une volonté (« la capture doit rester le geste déjà acquis ») ; une règle ou une décision (« les sources brutes vivent à côté des areas »), qui se vérifie dans les Conventions ou le Readme et s'y ajoute si elle manque.
3. **Manques** : ceux du **projet** empêchent de le clore → propose d'interrompre le closing et de revenir en `running` ; ceux de l'**area** restent ouverts, avec une sévérité (haute, moyenne, basse) ; **ne propose aucune suite**.
4. **Raison d'être de l'area** : toujours juste ? Si le projet a changé la donne, propose une reformulation.
5. **Consolidation dans `areas/X/Readme.md`**, qui doit alors respecter la **forme en trois parties** (prérequis du closing ; exemple : le Readme de MyMemoryEngine) :
   - **1. État de l'art** : raison d'être, situation, apprentissages (en haut, avec leurs remarques annexes ; un document de revue dans `docs/` est facultatif), tableau des projets, ligne **Next** ;
   - **2. Manques et idées** : manques de l'area avec sévérité ; idées en une ligne avec difficulté (faible, moyenne, forte) et incrément PDCA (Plan → Do → Check → Act) ;
   - **3. Bon à savoir** : règles et limites à ne pas ignorer, cadre, documents clés, lien vers `docs/resources/` ;
   - un apprentissage sur le système de mémoire va dans le Readme de MyMemoryEngine ; le durable va dans `docs/`.
6. **Rangement et récolte** (Building a Second Brain, et seulement cette méthode, voir le skill `second-brain`) : **récolte** ce que le projet a produit de réutilisable (paquets intermédiaires : synthèses, modèles, décisions) dans `docs/` de l'area ; **ajoute une couche** de distillation aux seules sources que le projet a utilisées (`docs/`, `docs/resources/`), pas aux autres ; pas de Zettelkasten ni d'autre méthode. Puis section **Bilan** de la fiche (mesure du succès, issue remplie à l'étape 8, renvoi au Readme) ; section « Annexe : mémoire de la session » en fin de fiche (synthèse compactée : besoin, décisions et raisons, mise en œuvre, points ouverts) ; copie de la fiche et du Readme dans les fichiers du projet Claude (outil Projects : `projects/Y.md`, `X/Readme.md`).
7. **Étape outillage** : les retours sur le brain lui-même (phases, skill, Conventions, scripts) vus pendant le projet, chacun déposé en retour d'usage (section 6) ; aucun ne se corrige ici.
8. **Décision de clôture**, en toute dernière question (`monitoring` vaut archivage au sens de Building a Second Brain) : `monitoring` (terminé), `cancelled` (pourquoi ?) ou `brainstorming` (mis en attente). Tant qu'elle n'est pas prise, le projet n'est pas clos. Ensuite : `phase` à l'issue choisie ; si `monitoring` et projet de MyMemoryEngine, le système prend la version du projet (`version` de Conventions et ligne du CHANGELOG) ; **Prochaine action** vidée ; ligne de Journal « closing » ; enregistre avec le message `X/Y : fermeture` ; demande à l'utilisateur d'archiver la conversation dans Claude (tu ne peux pas le faire toi-même), en lui donnant son nom et son lien.
La fiche reste dans `projects/` ; ne la déplace pas.

## 6. Monitoring (maintenance)
Un projet terminé reste en `monitoring` et peut recevoir de petites évolutions.
0. **Un sujet à la fois par area** : lis la `phase` des autres fiches de l'area. Si un projet est actif (`organizing`, `running` ou `closing`), n'écris rien : préviens l'utilisateur d'un fort risque de conflit avec ce projet, nomme-le, et propose de reprendre la maintenance une fois qu'il est en `monitoring`. Seul le dépôt d'un retour d'usage reste permis.
1. Décris la micro-évolution en une ou deux lignes.
2. **Validation** : si tu es suffisamment sûr et qu'elle est réversible, fais-la sans attendre et résume-la ; sinon, demande à l'utilisateur.
3. Fais-la, ajoute une ligne de Journal « maintenance », enregistre avec le message `X/Y : maintenance`. Pas de closing ; la phase reste `monitoring` ; pour un projet de MyMemoryEngine, le système passe au correctif suivant (6.0.1 → 6.0.2) : `version` de Conventions et ligne du CHANGELOG ; les autres areas n'ont pas de version.
4. Si l'évolution touche plusieurs phases ou change le format d'une fiche ou d'un Readme, propose plutôt un nouveau projet (section 2).

**Retours d'usage du système.** Tout projet de MyMemoryEngine peut faire évoluer le système : le skill, `_memory_engine/`, `_memory_engine/bin/` (un nouveau script y va, avec une ligne d'usage en tête) et `_memory_engine/agents/`. Le projet de maintenance de MyMemoryEngine, en `monitoring`, en est le point d'entrée. Dans n'importe quelle conversation, quand l'utilisateur signale un problème du système ou que le skill bute (cas non prévu, règle contradictoire) : ajoute une ligne au tableau **Retours d'usage** de la partie 2 de `areas/MyMemoryEngine/Readme.md` (date, origine `X/Y`, retour en une ligne), enregistre avec le message `MyMemoryEngine : retour d'usage`, et dis-le en une ligne. Avec les messages (ci-dessous), c'est la seule écriture permise hors de l'area ; ne corrige pas le système depuis une conversation hors de MyMemoryEngine. Seule exception : un skill métier (`content-review`) reçoit les contributions de toute area, à la demande de l'utilisateur (inner-sourcing, étape 7 de `standard-engine`). Dans ce projet, traite les retours **un par un**, et ne présente à l'utilisateur que celui en cours. **Règle de taille** : un retour se traite en un ou deux commits du système au plus ; s'il en demande davantage, il sort du tableau en **idée** du Readme (difficulté et incrément PDCA), avec ses notes dans `docs/` si besoin, jamais en projet. Chaque retour traité devient correctif, manque ou idée, sort du tableau et passe au Journal.

**Questions sur tout le brain.** Dans une conversation d'area, une question sur l'ensemble du brain (priorités, activité, dispersion, équilibre entre areas) se renvoie à Main en une ligne, sans analyse, avec le lien vers `REVUE.md` ; n'y réponds sur place que si l'utilisateur insiste.

**Messages entre areas.** Toute area peut lire les autres, en lecture seule : dis-le en une ligne. Pour écrire à une autre area ou à Main, ajoute une seule ligne à la section **Messages** en fin du Readme du destinataire (`MAIN.md` racine pour Main ; crée la section si elle manque) : `- AAAA-MM-JJ — de X/Y : message`. Ne modifie rien d'autre chez lui. Enregistre avec `X : message à <destinataire>` et dis-le en une ligne.

## 7. Enregistrer
1. Lance `python3 _memory_engine/bin/sessions.py` : il régénère `SESSIONS.md` et vérifie la mémoire (types de frontmatter et phases connus, un seul projet actif par area, ou `max_active_projects` du Readme, `session` et `weight` renseignés pour les projets en collecte ou actifs, alerte au-delà de cinq projets actifs, aucun lien à alias dans un tableau). S'il signale un problème, corrige-le avant le commit.
2. Relis chaque tableau écrit ou modifié.
3. `git pull --ff-only origin main` ; si l'historique a divergé, rejoue tes commits par-dessus (`git rebase origin/main`), sans écraser ce qui a été poussé.
4. Un commit sur `main`, terminé par `Claude-Session: <lien>`. Ne crée jamais de branche ; si la plateforme en impose une, reprends le travail sur `main` avant la fin de la conversation (`standard-engine`).
5. `git push origin main`.

## 8. Mettre une area au carré (format v6)
Sur demande seulement, dans une conversation de l'area. Jamais pour `sources/linkedin/`.
1. Inventorie les fichiers de l'area et repère les candidats projets (nom commençant par « Project », dossiers de projet, notes avec des actions).
2. Pose les questions une à la fois (« point 1/3 ») : quels candidats sont des projets, leur stade, l'intention de l'area.
3. Crée `Readme.md` depuis le modèle, déplace chaque projet validé dans `projects/<nom>.md` (fiche au format du modèle, contenu d'origine conservé sous l'en-tête), déplace tout le reste dans `docs/` en gardant les sous-dossiers, garde ou crée `docs/resources/` pour les sources externes.
4. Corrige les liens cassés par les déplacements.
5. Un seul commit : `X : mise au carré`, sans modifier le contenu des documents.

## 9. Conversation Main (fichiers racine)
Si le dépôt n'est pas encore installé (il reste des `<votre-compte>/<votre-memoire>`), Main commence par l'installation : clone https://github.com/dbaelipro/my-memory-dian à côté et suis son `INSTALL.md`.
La conversation « Main », hors area, est **très légère** : pas de question sur l'area, pas de fiche projet. Elle fait cinq choses, rien d'autre :
- **contrôler l'ordre des projets** : lire `SESSIONS.md` et la ligne Next des Readme, signaler à l'utilisateur une area sans projet actif ou un ordre à revoir ; elle ne décide rien à la place des conversations de projet ;
- **collecter les posts LinkedIn**, à la demande de l'utilisateur ou quand la revue hebdomadaire (section 11) signale un retard : lancer l'agent `linkedin-collect` (source `_memory_engine/agents/linkedin-collect.md`, déployé dans `.claude/agents/`, modèle Haiku), qui relève par Claude dans Chrome les posts enregistrés pas encore importés, les écrit directement dans `areas/<Area>/docs/resources/` et pousse un commit par lot ; vérifier son compte rendu. Tâche mécanique : Main reste léger. Il faut l'ordinateur de l'utilisateur allumé, Chrome ouvert et l'extension Claude connectée ;
- **ranger d'anciennes notes LinkedIn restées dans `sources/linkedin/`**, à la demande de l'utilisateur, area par area : `python3 _memory_engine/bin/linkedin.py pending` dit ce qui reste, `python3 _memory_engine/bin/linkedin.py move <Area>` déplace les notes dans `areas/<Area>/docs/resources/` (texte intact, rien n'est résumé) ; corriger les liens qui pointaient vers `sources/linkedin/`, puis un commit `racine : <Area> rangé` ;
- **mener la revue hebdomadaire avec l'utilisateur** (`/memory-engine revue`, section 11) : vider la tête, Inbox à zéro, projets un par un ; elle met à jour `MAIN.md` et `REVUE.md` ;
- **vérifier régulièrement que le skill marche bien** : comparer le skill déployé à `_memory_engine/skills/memory-engine/SKILL.md`, relancer `python3 _memory_engine/bin/sessions.py`, et déposer chaque écart en retour d'usage (section 6).
À chaque reprise, elle lit la section **Messages** en fin de `MAIN.md` et la traite comme une area (section 1). Elle peut écrire un message à une area (section 6, « Messages entre areas »). Pour le reste, elle n'écrit que les fichiers racine, plus les notes de `sources/linkedin/` par l'agent de collecte et leur rangement dans `docs/resources/` : `MAIN.md` (tableau de bord : priorités, accès, limites, Messages, Inbox, lien de la session Main), `README.md` (ce qu'est la mémoire, à ne changer que sur demande), `SESSIONS.md` (par le script), `REVUE.md` (par la revue hebdomadaire) et `CLAUDE.md`. Elle ne recopie aucune donnée des areas ou des projets. Elle ne modifie jamais le système (skill, `_memory_engine/`, agents compris) : c'est le rôle des projets de MyMemoryEngine. Si la conversation Main change, mets à jour son lien dans `MAIN.md`.
- `SESSIONS.md` liste les projets en `brainstorming`, `organizing`, `running` et `closing`, puis ceux en `monitoring` (section « En maintenance »), avec le lien de leur session. Il est généré : ne l'écris jamais à la main, lance le script.
- Deux tâches planifiées : la revue hebdomadaire (section 11) et la veille quotidienne (skill `personal-monitoring`, lecture seule) ; pour le reste, chaque session régénère `SESSIONS.md` en enregistrant.
- Commits de Main : `racine : <ce qui a changé>`. Une évolution des règles, du skill ou de `_memory_engine/bin/` se fait dans un projet de MyMemoryEngine : `systeme : <ce qui a changé>`.

## 10. Renommage
Si le projet Claude ou la conversation change de nom, renomme le dossier ou la fiche à l'identique (`git mv`), corrige les liens qui y pointent, puis enregistre avec `X/Y : renommage`.

## 11. Revue hebdomadaire (samedi matin)
Une tâche planifiée la lance chaque samedi matin ; l'utilisateur la mène ensuite avec elle dans Main (`/memory-engine revue`, cérémonie en questions une à une). Dans les deux cas, lis et suis `_memory_engine/skills/memory-engine/prompts/revue-hebdomadaire.md` : messages en attente par area, projets actifs dans l'ordre du poids, avancées de la semaine, signaux (`sessions.py` obligatoire, collecte LinkedIn au-delà de sept jours, notes LinkedIn à ranger, retours d'usage). Elle écrit `REVUE.md` à la racine et ne décide rien.

## 12. Sous-commandes
Une sous-commande est une activité de revue, sans fiche projet. Son prompt vit dans le dépôt, dans `_memory_engine/skills/memory-engine/prompts/` : il se modifie par un commit, sans redéployer le skill. Pour l'exécuter : accès au dépôt (section 0), lis le prompt, suis-le. Si un projet de MyMemoryEngine est actif (`organizing`, `running` ou `closing`), préviens d'un fort risque de conflit avant d'écrire.

| Commande | Prompt | Quand |
|---|---|---|
| `/memory-engine revue` | `prompts/revue-hebdomadaire.md`, section « Cérémonie » | Dans Main, après la préparation du samedi : la revue hebdomadaire avec l'utilisateur, une question à la fois |
| `/memory-engine revue-areas` | `prompts/revue-areas.md` | À la demande de l'utilisateur : revue de cohérence de l'ensemble des areas (raison d'être, recoupements, fusions, nouvelles areas) |

## Règles
- Les principes sont dans les Conventions, les règles de détail dans les standards de `_memory_engine/standards/` (nommage, structure, documents, projet, conversation, version) ; cette section ne rappelle que ce qui sert à chaque écriture. La conversation elle-même n'est jamais stockée.
- Des fichiers bruts peuvent apparaître dans `docs/` (déposés par l'utilisateur, ou notes LinkedIn rangées dans `docs/resources/`) : ce sont des documents de l'area, pas une inbox ; ne les trie pas et ne les signale pas. Quand un projet se sert d'une note de `docs/resources/`, ajoute-lui une couche de consolidation progressive ([[Source filing method]]).
- Liens `[[Nom]]` sans chemin, sauf `Readme` des areas : `[[areas/X/Readme|X]]`.
- **Jamais de `|` dans une cellule de tableau** : dans une ligne de tableau, aucun lien à alias `[[chemin|texte]]` ; mets un lien Markdown standard, `[X](areas/X/Readme.md)` (espaces en `%20`), ou un lien `[[Nom]]` sans alias. Un `|` de texte s'écrit `\|`.
- **Documents lourds** : dans le Drive partagé de la mémoire, jamais dans le dépôt (règle dans `standard-documents`). Lie chaque fichier Drive utilisé depuis la section **Documents** de la fiche. Ne lis pas le Drive au démarrage : ouvre-le par le connecteur Google Drive seulement quand le projet en a besoin.
- **Langue** : les fiches (Readme, fiches projet) sont toujours en français. Les documents que tu écris dans `docs/` suivent la `language` de la fiche projet, sinon celle du Readme, sinon `fr`. Si aucune n'est déclarée et que l'utilisateur demande une autre langue, propose de la déclarer.
- **Déployer un agent** : la source d'un agent est `_memory_engine/agents/<nom>.md` ; après chaque changement, copie-la à l'identique dans `.claude/agents/<nom>.md` (emplacement imposé par Claude Code), dans le même commit. `_memory_engine/bin/sessions.py` refuse un agent non déployé.
- **Historique** : chaque évolution du moteur ajoute sa ligne dans `_memory_engine/CHANGELOG.md`, seul historique des versions du système ; les areas n'ont pas de version.
- **Déployer le skill** : seul terme pour la mise à jour du skill sur le compte. Claude présente la mise à jour, l'utilisateur l'accepte, et le skill est alors déployé, utilisable par Claude dans toutes les conversations. Ne parle ni de « carte » ni de « proposition de skill ». Après un changement du skill dans le dépôt, termine en demandant à l'utilisateur de déployer le skill.
- Reste sur la demande en cours : n'incite pas l'utilisateur à changer de sujet ; un point hors sujet (message en attente, autre tâche) se note en une ligne, sans question ni relance.
- Une question à la fois : une seule question par message, en annonçant où on en est (« point 1/9 ») ; le contexte peut être présenté d'abord en un bloc.
