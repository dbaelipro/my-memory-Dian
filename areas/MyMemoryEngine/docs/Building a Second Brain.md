---
type: doc
area: "[[areas/MyMemoryEngine/Readme|MyMemoryEngine]]"
updated: 2026-12-13
verified: 2026-12-13
---
# Building a Second Brain : la méthode et son auteur

%% Fiche descriptive de la théorie. Elle décrit la méthode telle que Tiago Forte l'enseigne ; son application au brain est dans [[Source filing method]]. Liens seulement, pas de copie des documents. Ce qui n'a pas été vérifié sur le texte du livre est marqué « à vérifier ». %%

## L'auteur : Tiago Forte
- Fondateur de **Forte Labs**, créateur de la méthode *Building a Second Brain* (BASB). Avant : microfinance en Amérique latine, Peace Corps en Ukraine, conseil en développement de produits à San Francisco ([Forte Labs, About](https://fortelabs.com/about)).
- Enseigne la méthode en cours en ligne depuis 2017 ; plus de 5 000 diplômés du cours selon Forte Labs.
- Livres :
  - *Building a Second Brain* (14 juin 2022, Simon & Schuster) : la méthode complète, CODE et PARA ([éditeur](https://www.simonandschuster.com/books/9781982167387)) ;
  - *The PARA Method* (15 août 2023, Simon & Schuster) : le rangement seul, en détail ([éditeur](https://www.simonandschuster.com/books/The-PARA-Method/Tiago-Forte/9781668045572)) ;
  - *Life in Perspective* : cité par l'éditeur, hors du sujet (date à vérifier).
- 2026 : formation *The AI Second Brain* (mars 2026). Il y parle de **Personal Context Management** à la place de Personal Knowledge Management : le goulot n'est plus de garder l'information, mais de donner le bon contexte à l'IA au bon moment ; l'IA amplifie le jugement, elle ne le remplace pas ([Introducing the AI Second Brain](https://fortelabs.com/blog/introducing-the-ai-second-brain/)). C'est très exactement la raison d'être du brain.

## L'idée centrale
Un second cerveau est un dépôt numérique de confiance de ce qu'on a appris, **tourné vers l'action** : on garde pour produire (finir des projets), pas pour collectionner. On range par **actionnabilité**, pas par sujet. La valeur se mesure à ce qui en sort (Express), pas à ce qui y entre.

## Pourquoi ça marche, et pourquoi PARA et CODE sont deux choses
%% Sources : [BASB overview](https://fortelabs.com/blog/basboverview/), qui contient les visuels officiels de Forte, et sa [présentation de 45 minutes](https://fortelabs.com/blog/building-a-second-brain-a-45-minute-presentation/) (vidéo, 2019). %%

**Le pourquoi** (Forte) : « nos cerveaux sont faits pour avoir des idées, pas pour les stocker ». Le second cerveau garde à notre place, pour que la tête serve à relier et à créer. Il est jugé à ce qu'il produit : « une usine, pas un entrepôt » (visuel *It's not a Warehouse*).

**PARA n'est pas à côté de CODE : PARA est le O de CODE.**
- **CODE est le processus** : des verbes, ce qu'on *fait* d'une information, de l'entrée à la production.
- **PARA est la structure** : des lieux, où l'information *attend* entre deux gestes.
- Forte les sépare parce qu'ils répondent à deux questions différentes : « que dois-je faire de ceci ? » (CODE) et « où le retrouverai-je quand j'en aurai besoin ? » (PARA). On peut changer de structure sans changer de processus, et l'inverse.

**Pourquoi chaque pièce marche**
- **Capture ce qui résonne** : on garde peu, donc le stock reste utilisable ; la résonance est un filtre plus rapide que le jugement.
- **Ranger par actionnabilité** (visuel *Organize by Actionability*) : on range selon **quand on s'en servira** (projet, area, ressource, archive), pas selon le sujet ; ce qui sert maintenant est sous la main, le reste ne gêne pas. Le classement par sujet oblige à décider d'avance une taxonomie, qui ne finit jamais.
- **Distiller à l'usage** (*Progressive Summarization*) : l'effort n'est dépensé que sur ce qui a prouvé sa valeur ; chaque couche rend la note plus vite relue par le « moi futur » (visuel *Note-taking as time travel*).
- **Exprimer en petits paquets** (*Intermediate Packets*) : une production se monte à partir de briques déjà prêtes ; c'est ce qui transforme le stock en résultats, et ce qui donne la boucle de retour : on voit ce qui a servi.

```mermaid
flowchart LR
  subgraph CODE["CODE : le processus (ce qu'on fait)"]
    direction LR
    C["Capture<br/>garder ce qui résonne"] --> O["Organize<br/>ranger par usage"] --> D["Distill<br/>couches, à l'usage"] --> E["Express<br/>produire en petits paquets"]
  end
  subgraph PARA["PARA : la structure (où ça attend)"]
    direction TB
    P["Projects<br/>actif, avec une fin"]
    A["Areas<br/>responsabilité durable"]
    R["Resources<br/>pourrait servir"]
    X["Archives<br/>inactif, gardé"]
  end
  O -- "range dans" --> PARA
  P -- "le projet appelle la note" --> D
  E -- "les paquets produits redeviennent des ressources" --> R
  P -- "projet fini" --> X
```

Lecture du schéma : CODE avance de gauche à droite ; PARA ne sert qu'à l'étape Organize, puis c'est un **projet actif** qui va chercher une note et déclenche la distillation. Sans projet, une note dort, et c'est normal.

## CODE : le flux
1. **Capture** : ne garder que ce qui **résonne** (surprend, sert, touche), pas tout. Outil de Forte pour filtrer : la liste de ses **12 problèmes favoris** (questions ouvertes qu'on poursuit longtemps).
2. **Organize** : ranger avec **PARA**, par actionnabilité (« où vais-je m'en servir ? »), juste à temps.
3. **Distill** : extraire l'essentiel **au moment où l'on s'en sert**, par **consolidation progressive** (*Progressive Summarization*). Écrire pour son « moi futur ».
4. **Express** : montrer son travail plus tôt et en petits morceaux. Notions du livre (à vérifier sur le texte) : **Intermediate Packets** (briques réutilisables : notes, brouillons, schémas), **Archipel d'idées** (rassembler les briques avant d'écrire), **Pont d'Hemingway** (finir une séance en notant où reprendre), **réduire la portée** plutôt que repousser.

## PARA : le rangement
| Catégorie | Définition de Forte | Règle |
|---|---|---|
| **Projects** | Ce sur quoi on travaille activement, avec une fin | Seule catégorie actionnable : à séparer du reste |
| **Areas** | Responsabilités tenues dans la durée, avec un standard à maintenir, sans fin | L'information personnelle va ici |
| **Resources** | Sujets d'intérêt qui pourraient servir un jour | L'information générale, partageable, va ici |
| **Archives** | Ce qui est inactif dans les trois autres | On archive, on ne supprime pas |

Règles de fonctionnement ([PARA part 2, just-in-time organization](https://every.to/forte-labs/para-part-2-just-in-time-organization-850888)) :
- **Flux** : un élément change de catégorie au fil du temps (un projet devient une ressource, une archive revient dans un projet).
- **Juste à temps** : on réorganise par petits lots, quand on tombe dessus, pas par grand rangement planifié.
- **Imparfait, c'est normal** : pas d'état « fini » ; la recherche rattrape ce qui est mal rangé.
- PARA est **à plat et commun à tous les outils** : les quatre mêmes catégories partout (notes, fichiers, mails).

## Consolidation progressive (Distill)
Couches successives sur une même note, chacune ajoutée seulement quand on revient sur la note pour un usage ([Progressive Summarization](https://fortelabs.com/blog/progressive-summarization-a-practical-technique-for-designing-discoverable-notes/)) :
- couche 0 : la source complète (livre, article) ;
- couche 1 : les passages capturés dans la note ;
- couche 2 : les meilleurs passages en **gras** ;
- couche 3 : l'essentiel du gras **surligné** ;
- couche 4 : un **résumé** en tête, avec ses mots ;
- couche 5 : un **remix**, une production à soi (déjà de l'Express).

Principes : ne jamais résumer d'avance ; chaque couche doit rendre la note plus **découvrable** pour le moi futur ; garder le contexte (on ne jette pas les couches basses).

## Pas d'index de sources par area
À ma connaissance, ni PARA ni CODE ne prévoient un fichier d'index des sources d'une Area (je ne l'ai pas trouvé dans les pages officielles lues ; le livre n'est pas relu ligne à ligne). Une source est une **note** : dans **Resources** si elle pourrait servir un jour, dans le **Project** ou l'**Area** qui s'en sert si elle sert maintenant. Ce qu'on en retient (couches de consolidation, note de concept) est écrit **là où on s'en sert**, au bon moment, pas dans une liste centrale qu'il faudrait tenir à jour. Dans le brain : une fiche par source dans `docs/resources/`, et les documents qui s'en servent la citent par un lien. La démo publique reprend ce point à sa prochaine synchronisation.

## Ce que la méthode n'est pas
- **Pas Zettelkasten** : Zettelkasten (Luhmann, Ahrens) construit de bas en haut un réseau de notes atomiques réécrites avec ses mots, reliées entre elles ; BASB range par projet et ne réécrit qu'à l'usage. Les deux vocabulaires (fleeting, literature, permanent notes vs couches, PARA) ne se mélangent pas dans le brain.
- **Pas GTD**, mais compatible : GTD (David Allen) gère les actions, BASB les connaissances. Le brain prend GTD pour les projets et BASB pour les connaissances.

## Critiques à connaître
- **Collector's fallacy** : la méthode peut donner bonne conscience à accumuler sans produire ([Curtis McHale](https://curtismchale.ca/2022/07/30/building-a-second-brain-gives-you-permission-to-fall-into-collectors-fallacy)). Parade de Forte : Express et les 12 problèmes favoris ; parade du brain : un projet actif par area.
- **Consolidation progressive contestée** : le surlignage n'aide pas à penser, il faut reformuler ([Nick Milo](https://medium.com/@nickmilo22/why-progressive-summarization-must-die-c2635d1f79f1)). Réponse de Forte : la couche 4 et le remix sont des reformulations.
- Mythes listés par Forte lui-même : [The 9 Biggest Myths and Misconceptions about Building a Second Brain](https://www.goodreads.com/author_blog_posts/21243783-the-9-biggest-myths-and-misconceptions-about-building-a-second-brain).

## Recherche documentaire
- Site officiel : [buildingasecondbrain.com](https://buildingasecondbrain.com/) et [PARA](https://buildingasecondbrain.com/para).
- [Forte Labs](https://fortelabs.com/) et son blog ; [PARA, introduction](https://every.to/praxis/para-an-introduction-827085) ; [PARA, part 2](https://every.to/forte-labs/para-part-2-just-in-time-organization-850888).
- [Progressive Summarization](https://fortelabs.com/blog/progressive-summarization-a-practical-technique-for-designing-discoverable-notes/) et [ses principes](https://every.to/forte-labs/progressive-summarization-vi-core-1534225).
- [Why the most successful people sharpen their memory (CODE, CNBC)](https://fortelabs.com/blog/why-the-most-successful-people-sharpen-their-memory-power-cnbc-oped/).
- [Introducing the AI Second Brain](https://fortelabs.com/blog/introducing-the-ai-second-brain/) (2026).
- Mises en œuvre avec un agent, à comparer : [para-second-brain (OpenClaw)](https://raw.githubusercontent.com/LeoYeAI/openclaw-master-skills/main/skills/para-second-brain/SKILL.md), [PARA Programming](https://brian-lai.github.io/PARA-Programming), [obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain).
