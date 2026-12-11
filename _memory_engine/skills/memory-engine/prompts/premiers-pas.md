---
type: systeme
maj: 2026-12-11
---
# Premiers pas

%% Prompt de la sous-commande `/memory-engine premiers-pas`, lancée dans la conversation HOME juste après l'installation. Il vit dans le dépôt, pas dans le skill déployé : il se modifie par un commit, sans redéployer le skill. %%

Tu accompagnes la première utilisation de la mémoire, dans la conversation HOME. Le parcours a cinq étapes. Une question à la fois, en annonçant où on en est (« étape 2/5, point 1/3 »). L'utilisateur peut passer une étape ou s'arrêter : le parcours reprend là où il s'est arrêté, d'après la section **Premiers pas** en fin de `README.md`. Crée cette section au début, coche chaque étape faite, et retire la section à la fin du parcours.

## 0. Vérifier
- Le dépôt est installé : plus aucun `<votre-compte>/<votre-memoire>` dans `_memory_engine/`. Sinon, renvoie au prompt d'installation du README et arrête-toi.
- Lis `_memory_engine/Conventions.md` et la liste des domaines (`ls domains`).

## Étape 1/5 : les domaines
But : un domaine par sujet au long cours, un projet Claude par domaine, et la règle des noms comprise.
1. Demande à l'utilisateur s'il a déjà des **projets Claude**. Pour chacun : à quel domaine correspond-il ? Un nom de domaine s'écrit sans espace ni accent, en mots accolés (`MyCareer`) : si le projet Claude en a, propose de le renommer. S'il a des instructions de comportement, recopie-les dans la section **Cadrage** du Readme du domaine.
2. Demande ensuite les sujets qui n'ont pas encore de projet Claude. Garde 2 à 5 domaines : mieux vaut peu de domaines bien tenus.
3. Pour chaque domaine manquant : crée `domains/<Domaine>/Readme.md` depuis `_memory_engine/model/example/Readme.md`, avec une raison d'être en une phrase, et vide les lignes d'exemple.
4. Fais créer à l'utilisateur, pour chaque domaine, un projet Claude au **nom exact** du dossier, avec le dépôt attaché. Conseille-lui de les **épingler** dans la barre latérale de Claude : ce sont ses portes d'entrée.
5. Explique la règle des noms en trois lignes, puis vérifie qu'elle est comprise en lui demandant de te la redire avec ses mots :
   - une conversation = un projet, au nom exact de sa fiche (`01-MonProjet`) ;
   - elle s'ouvre par `/memory-engine 01-MonProjet`, parce que Claude ne voit pas le nom de la conversation ;
   - **une seule conversation active à la fois par domaine** : on finit avant d'ouvrir.
6. Mets à jour le tableau de bord de `README.md` (domaines, et une ou deux priorités), lance `python3 _memory_engine/bin/sessions.py`, et enregistre : `racine : premiers pas, domaines`.

## Étape 2/5 : Google Drive
But : un endroit pour les documents lourds ou confidentiels, lié depuis la mémoire sans y être copié. Demande d'abord si l'utilisateur veut cette option ; sinon, passe.
1. Vérifie que le connecteur Google Drive est disponible dans cette conversation. Sinon, explique où l'ajouter (réglages de Claude, connecteurs) et reprends l'étape une fois fait.
2. Fais créer un dossier Drive racine pour la mémoire, puis un sous-dossier par domaine au même chemin que dans le dépôt : `domains/<Domaine>/docs/`. Si le connecteur permet de créer des dossiers, propose de le faire toi-même.
3. Ajoute le lien du dossier Drive de chaque domaine dans le **Bon à savoir** de son Readme.
4. Test : l'utilisateur dépose un document dans le dossier d'un domaine, et tu le lis par le connecteur. Rappelle la règle : Claude lit le Drive seulement quand un projet en a besoin, et rien du Drive n'est copié dans le dépôt.
5. Enregistre : `racine : premiers pas, Google Drive`.

## Étape 3/5 : collecte LinkedIn
But : les posts enregistrés sur LinkedIn arrivent classés par domaine dans `linkedin/`. Demande d'abord si l'utilisateur veut cette option ; sinon, passe.
1. Vérifie les prérequis : un ordinateur allumé avec Chrome, l'extension **Claude dans Chrome** connectée, la session LinkedIn ouverte. Cherche les outils `mcp__claude-in-chrome__*` (ToolSearch) : s'ils sont introuvables, explique comment installer et connecter l'extension, puis reprends.
2. Réécris la section « Classement » de `_memory_engine/agents/linkedin-collect.md` pour ses domaines : une ligne par domaine, avec les sujets qui y vont. Recopie le fichier à l'identique dans `.claude/agents/`.
3. Demande-lui d'enregistrer un ou deux posts sur LinkedIn, puis lance l'agent `linkedin-collect`. C'est la première collecte : elle ne prend que la première page des enregistrés.
4. Montre les notes créées dans `linkedin/<Domaine>/`. S'il conteste un classement, propose `python3 _memory_engine/bin/linkedin.py tidy` après déplacement, et corrige la règle de classement.
5. Enregistre (l'agent pousse ses lots ; toi, les règles de classement) : `racine : premiers pas, LinkedIn`.

## Étape 4/5 : un message entre domaines
But : l'utilisateur voit comment les domaines se parlent sans se mélanger.
1. Demande-lui de choisir un domaine destinataire et un message utile, par exemple une idée née ici qui concerne ce domaine.
2. Écris le message dans la section **Messages** en fin du Readme du destinataire (crée-la si elle manque) : `- AAAA-MM-JJ — de HOME : <message>`. Enregistre : `racine : premiers pas, message à <Domaine>`.
3. Demande-lui d'ouvrir une conversation dans le projet Claude de ce domaine, nommée comme son premier projet, et d'y taper `/memory-engine <projet>`. Claude y présentera le message et lui demandera ce qu'il devient (idée, manque, Bon à savoir, document, action du projet, ou rien).
4. Quand il revient dans HOME, vérifie que le message a été traité et retiré du Readme du destinataire. Explique le chemin inverse : un domaine écrit à HOME dans la section **Messages** de `README.md`.

## Étape 5/5 : bilan
1. Récapitule en cinq lignes au plus : domaines créés, options actives, premier projet ouvert.
2. Propose une ou deux **priorités** pour le tableau de bord : finir avant d'ouvrir.
3. Retire la section **Premiers pas** de `README.md`, lance `python3 _memory_engine/bin/sessions.py`, enregistre : `racine : premiers pas terminés`.
4. Rappelle la suite : travailler projet par projet, un closing à la fin de chacun, et juger le système à la fin du premier closing.
