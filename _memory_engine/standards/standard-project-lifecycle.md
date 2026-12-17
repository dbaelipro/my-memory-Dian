---
type: standard
owner: user
method: gtd
revision: 2
updated: 2026-12-17
---
# Standard : mener un projet de la collecte au suivi

%% Extrait des Conventions (v6.0.17). Forme : [[standard-standard]]. Sommaire : [[Conventions]]. Déroulé : skill `memory-engine`. Pratique : [[standard-gtd-practice]]. %%

## Objectif
Finir les projets un par un, chaque phase validée par l'utilisateur, la continuité vivant dans la fiche.

## Étapes
1. **Une fiche dès le premier travail** (sinon `sessions.py` ne voit pas le projet) ; une conversation ne traite qu'un projet.
2. **Fiche** (modèle `Example project.md`) : Objectif, Critères de succès, Cohérence, État, Prochaine action (une seule), Journal, Documents, puis Bilan et Annexe au closing. Frontmatter : `type: project`, `area`, `phase`, `weight` (0 à 1000, 0 = le plus important), `updated`, `session`, et si besoin `version` (MyMemoryEngine), `language`, `waiting_for`, `waiting_since`.
3. **`brainstorming`** : réunir le contexte, rédiger le brief. Sortie : l'utilisateur demande le lancement.
4. **`organizing`** : état de l'area, projet actif, raison d'être, résultat visé et critères, prochaine action, check de cohérence. Sortie : tout validé par l'utilisateur.
5. **`running`** : une grande étape à chaque décision ou résultat. Sortie : objectif atteint, ou arrêt demandé.
6. **`closing`** : huit étapes d'apprentissage (succès, apprentissages, manques, raison d'être, Readme, récolte, outillage, décision). Sortie : `monitoring`, `cancelled` ou `brainstorming` (en attente).
7. **`monitoring`** : petites évolutions, chacune validée avant son commit. **`cancelled`** : arrêt décidé, raison au Journal.

## Points clés
- **Finir avant d'ouvrir** : un seul projet actif (`organizing`, `running`, `closing`) par area, sauf plafond `max_active_projects` du Readme ; alerte, sans blocage, au-delà de cinq actifs. Raison : l'ordre (`weight`) compte plus qu'un plafond.
- **L'utilisateur valide chaque changement de phase.** Un closing interrompu par un manque du projet revient en `running`.
- **`SESSIONS.md`** est généré, jamais écrit à la main.

## À quoi ressemble « bon »
Fiche à jour, prochaine action unique, poids et session renseignés ; `sessions.py` passe.

## Cas
- [[standard-conversation-ritual]], [[standard-engine]].
