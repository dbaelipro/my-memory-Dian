---
type: standard
owner: user
method: software
revision: 2
updated: 2026-12-17
---
# Standard : faire évoluer le système et sa version (développement)

%% Extrait des Conventions (v6.0.17) : version du système et évolution. Forme : [[standard-standard]]. Sommaire : [[Conventions]]. %%

## Objectif
Qu'une évolution du moteur soit testée, versionnée, historisée et déployée de la même façon à chaque fois.

## Étapes
1. **Tester** la modification dans `_memory_engine/model/`.
2. **Choisir la version** : **correctif** (6.0.1 → 6.0.2) pour ce qui se traite sans projet (jusqu'à une dizaine de commits, sans recherche) ; **mineur** (6.1) pour une évolution compatible qui demande un projet et de la recherche ; **majeur** pour un changement de structure, de noms ou de méthode (renommer le dossier des areas, changer GTD ou Building a Second Brain, ajouter un autre cadre) et tout ce qui touche des tiers (multi-utilisateurs, agent qui parle à quelqu'un d'autre).
3. **Mettre à jour `version`** de `Conventions.md` et ajouter la ligne de `_memory_engine/CHANGELOG.md`, seul historique des versions.
4. **Propager aux areas** dans un commit dédié `systeme : v<N>`, adaptations de forme seulement, jamais de changement de contenu.
5. **Mettre à jour les skills** (chacun porte la ligne « Version du moteur », que `sessions.py` contrôle), puis les **déployer** : Claude présente la mise à jour, l'utilisateur l'accepte. Seul terme : « déployer le skill », jamais « carte » ni « proposition ».
6. **Déployer un agent** : copie à l'identique de `_memory_engine/agents/` dans `.claude/agents/`, dans le même commit ; `sessions.py` refuse un agent non déployé.
7. **Inner-sourcing des skills métier** : toute area peut contribuer à un skill métier, à la demande de l'utilisateur ; ligne au Journal du CHANGELOG, sans changer la version du moteur, puis demande de déploiement.
8. **Seul le système porte une version** (pas les areas). Un projet de MyMemoryEngine propose la version visée au lancement ; à son passage en `monitoring`, le système la prend ; une maintenance incrémente le correctif.

## Points clés
- **Tout changement est commité dans le dépôt**, sur `main` : le dépôt est la seule source de vérité du moteur, rien ne se change ailleurs (ni dans un skill déployé seul, ni dans un fichier local). Raison : un changement non commité n'existe pas, et l'historique git est le journal du moteur. Si la plateforme impose une branche de travail à un fil, le changement n'est fini qu'une fois repris sur `main` (récupérer `main`, fusionner, pousser) avant la fin du fil, et le fil le dit.
- **Le moteur est réservé aux projets de MyMemoryEngine** (skill `memory-engine`, Conventions, `bin/`, `agents/`, `model/`). Raison : une seule main sur les règles.
- **Gel du système** : pendant un gel, on utilise la mémoire sans l'améliorer.

## À quoi ressemble « bon »
Une ligne de CHANGELOG, une version cohérente entre `Conventions.md` et les skills, `sessions.py` au vert, skills déployés.

## Cas
- Phases d'un projet : [[standard-project-lifecycle]].
