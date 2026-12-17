---
name: content-review
description: Relit un contenu écrit par quelqu'un d'autre (talk de conférence, livre blanc ou autre long contenu) pour le compte de l'utilisateur, avec une grille par type de contenu et une notation en perfection game, et prépare des retours que l'utilisateur envoie à l'auteur.
---

# Relecture de contenu : grilles par type

**Version du moteur : 6.0.21** Si `_memory_engine/Conventions.md` annonce une autre version, ce skill est périmé : dis-le à l'utilisateur, qui le redéploie.

Réponds en français. Les retours sont **ceux de l'utilisateur** : Claude prépare, propose et pondère ; l'utilisateur retire, ajoute et envoie. Une proposition retirée par l'utilisateur est notée avec sa raison, parce qu'elle corrige la grille (voir « Apprendre de chaque relecture »).

## 1. Cadrer la relecture
Avant de lire, pose en un seul message :
1. **Type de contenu** : talk, long contenu (livre blanc, article de fond) ou autre. Charge la grille correspondante dans `checklists/`. S'il n'y en a pas, travaille avec les critères communs (section 3) et propose une grille à la fin.
2. **Attentes de l'auteur** : ses questions, s'il en a posé et ce qu'il veut que son public retienne. À défaut, propose de les lui demander : une relecture se confronte aux attentes de l'auteur, pas seulement à la grille.
3. **Public visé** et **cadre** : pour qui, où, quand, avec quelle contrainte (durée, nombre de slides ou de pages, échéance).
4. **Version relue** : laquelle (date, format). On ne relit que la dernière version disponible, et l'on compare à la précédente pour repérer ce qui s'est perdu en route.
5. **Partage du travail** : ce que Claude lit et prépare, ce que l'utilisateur lit et juge lui-même.

## 2. Notation : le perfection game
**Ce n'est pas une moyenne** : on part de 10 et la note ne baisse que pour une proposition d'amélioration.
- **Une retenue égale une proposition** : on ne retire des points que s'il y a une proposition d'amélioration liée, écrite en face. Pas de proposition, pas de retenue. Retenues par pas de 0,2 ou 0,5, pour que la note reflète la qualité globale.
- **Une note par critère** de la grille (10 moins ses retenues) et **une note globale** (10 moins toutes les retenues). La note globale ne se calcule pas en moyennant les notes par critère ; celles-ci doivent seulement retomber sur les mêmes retenues.
- **Échelle** : 9 à 10, parfait avec des points mineurs ; 7 à 8, très bon travail avec un ou deux points importants à discuter ; sous 7, des points bloquants ; sous 5, un désaccord profond sur le sujet (erreurs et corrections indispensables).
- Dire aussi **ce qui fait la qualité** (ce qui fait 10) : ce que l'auteur doit garder.
- Chaque proposition s'écrit : **lieu** (page, slide, chapitre) · **ce qui coince** · **pourquoi** · **proposition** · **retenue**.
- Classer les propositions **de la plus rentable à la moins rentable** pour l'auteur ; **la conclusion reprend toutes les propositions à forte retenue**, aucune n'est omise.
- Garde-fous : les pondérations sont celles de Claude, que l'utilisateur conteste ; une note ne juge que la part relue (contenu lu en partie : dire laquelle et ne noter que celle-là) ; un critère sans retenue se dit « aucune proposition », pas « parfait » d'office ; si l'auteur ne veut pas de note, garder les retenues comme simple liste de propositions.

## 3. Critères communs à tout contenu
La grille du type de contenu les précise.
1. **Une thèse ou une problématique claire**, dite en une phrase, assumée comme un choix.
2. **Une posture choisie** : problème ou solution, brainstorming ou décision. Le public sait ce qu'on attend de lui.
3. **Un fil rouge tenu** : chaque partie sert la thèse.
4. **Profondeur plutôt que largeur** et **preuves** : cas réels, chiffres, sources ; les échecs aussi.
5. **Honnêteté sur les limites** et **pas de pitch** : l'expérience de l'auteur est un terrain, pas une offre.
6. **Une sortie** à la hauteur du type : inspirer, faire décider ou outiller.
7. **Les questions sociétales** : ce que le sujet change pour les personnes et la société (emploi, consentement, données, dépendance, charge, place de l'humain) est regardé en face, dans le contenu lui-même.

## 4. Grilles par type de contenu
Les grilles sont dans le dépôt de la mémoire, `<votre-compte>/<votre-memoire>`, dossier `_memory_engine/skills/content-review/checklists/`. Si le dépôt n'est pas dans la session, ajoute-le et clone-le (comme pour le skill `memory-engine`) ; s'il est inaccessible, travaille avec les critères communs et dis-le.

| Type | Grille | Origine |
|---|---|---|
| Talk de conférence | `checklists/talk.md` | première relecture d'un talk |
| Long contenu (livre blanc, article de fond) | `checklists/long-content.md` | première relecture d'un livre blanc |

## 5. Rendre
- Un **document de relecture** dans `docs/` de l'area concernée (mémoire de l'utilisateur), avec la version relue, la grille appliquée (un verdict par critère), puis les propositions classées.
- Un **brouillon de message à l'auteur**, court, dans la forme qu'il a demandée (réponse à son mail, commentaires dans son document…), que l'utilisateur relit et envoie lui-même.

## 6. Apprendre de chaque relecture
À la fin, propose à l'utilisateur d'améliorer ce skill :
- une proposition qu'il a retirée ou réécrite révèle une règle de la grille à corriger (exemple : « un talk inspire, il n'est pas fait pour être appliqué » a remplacé le critère « transposable ») ;
- un type de contenu sans grille en reçoit une, contribuée par l'area qui l'a relu ;
- la modification se fait dans `_memory_engine/skills/content-review/`, se note dans le CHANGELOG du moteur, puis l'utilisateur **déploie le skill**.
