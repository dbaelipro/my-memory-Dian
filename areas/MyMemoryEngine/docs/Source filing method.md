---
type: doc
area: "[[areas/MyMemoryEngine/Readme|MyMemoryEngine]]"
updated: 2026-12-12
---
# Source filing method

%% Le brain combine GTD pour les projets (une prochaine action, un projet actif par area) et Building a Second Brain pour les connaissances, comme méthode unique. Vaut pour toutes les sources : LinkedIn, pages web, Google Docs, PDF, livres, vidéos. Le skill `second-brain` l'applique. %%

## La méthode : Building a Second Brain (Tiago Forte)
Une seule méthode, trois pièces qui s'emboîtent :
- **PARA** pour ranger ;
- **CODE** pour le flux (Capture, Organize, Distill, Express) ;
- **Progressive Summarization** pour consolider, couche par couche, au moment où une note sert.

Zettelkasten n'est pas retenu : pas de second vocabulaire.

## PARA dans le brain
| PARA | Dans le brain |
|---|---|
| Projects | Fiches de `areas/X/projects/` en phase active |
| Areas | Areas (`areas/X/`) |
| Resources | `areas/X/docs/resources/` : sources externes de l'area (LinkedIn d'abord) |
| Archives | Fiches en `monitoring` ou `cancelled`, `docs/archives/` ; Drive partagé pour ce qui sort d'une area |

## CODE : le flux d'une source
1. **Capture** : pour LinkedIn, l'utilisateur enregistre un post ; la collecte (agent `linkedin-collect`, depuis Main) l'écrit directement dans `docs/resources/` de son area (depuis 6.0.7), avec son URL, et l'inscrit au registre `sources/linkedin/registry.md` : il n'est jamais réimporté.
2. **Organize** : la note est déjà à sa place, telle quelle (texte source et URL) ; seules d'anciennes notes restées dans `sources/linkedin/` se rangent depuis Main (`linkedin.py move <Area>`). Un post, une area. Pas de résumé à ce stade. Les autres sources sont rangées dès la capture (voir ci-dessous).
3. **Distill** : quand un projet utilise une note, il ajoute une couche de consolidation progressive.
4. **Express** : ce que produisent les projets (documents de `docs/`, livrables) ; si une source change l'orientation de l'area, le Readme est mis à jour.

## Les sources, une par une
Une **source** est un contenu écrit par quelqu'un d'autre, gardé pour ce qu'il apprend. Une note écrite par l'utilisateur n'est pas une source : elle va dans `docs/`, pas dans `docs/resources/`.

| Source | Capture | Où vit le contenu | Note dans `docs/resources/` |
|---|---|---|---|
| Post LinkedIn | l'utilisateur enregistre le post ; collecte par l'agent `linkedin-collect` depuis Main | `docs/resources/` de l'area, écrit par la collecte | La note elle-même, texte source intact |
| Page web, article, newsletter (Substack…) | l'utilisateur donne l'URL dans une conversation de l'area | Dans la note : texte de l'article, ou extraits si la page ne se lit pas en entier | Une note par page |
| Google Doc, Sheet, Slides | Lien donné par l'utilisateur ; lu par le connecteur Google Drive | Dans le Drive, jamais copié dans le dépôt | Fiche : lien, ce que c'est, pourquoi on le garde ; les couches s'ajoutent sur la fiche |
| PDF, livre, document lourd ou « ne pas diffuser » | Fichier déposé dans le Drive partagé, au chemin `areas/<Area>/docs/` | Dans le Drive | Fiche : lien Drive, références (auteur, année, pages utiles) |
| Vidéo, podcast, talk | URL | Chez l'hébergeur | Fiche : lien, durée, transcription ou notes si disponibles |

**Frontmatter d'une note de source** : `type: source`, `source` (linkedin, web, gdoc, drive, video…), `url`, `title`, `author`, `date` (publication), `saved` (capture), `area`, et `id` pour LinkedIn. Un post LinkedIn garde son `type: linkedin-post`.

**Règles communes**
- Une source, une area : celui où elle sert le plus. Un autre area y renvoie par un lien.
- Avant d'écrire, chercher l'URL dans les `docs/resources/` de tous les areas (et le registre pour LinkedIn) : jamais de doublon.
- Pas d'inbox : une source donnée dans une conversation est rangée tout de suite dans son area. Dans Main ou sans area clair, Claude demande l'area, puis range.
- Pas de résumé à la capture, sauf si le projet en cours s'en sert tout de suite : alors une première couche.

## Consolidation progressive
Chaque couche s'ajoute sur la note elle-même, seulement quand elle sert :
1. La note brute : texte source intact, URL.
2. Passages clés en **gras**.
3. Parmi eux, l'essentiel surligné avec `<mark>` (HTML standard, rendu par GitHub et Obsidian).
4. Un résumé en tête de note, avec les mots de l'utilisateur, dans une section « Résumé » séparée du texte source (pour une fiche de Google Doc ou de PDF, le résumé est la couche principale).
5. Une note de concept dans `docs/` quand plusieurs sources se rejoignent (regroupement par concept, TechEngineering d'abord) ; elle renvoie aux notes de `docs/resources/`.

On ne résume rien d'avance : une note jamais retouchée reste brute, et c'est normal.

## Chercher
Dans le dépôt cloné de la conversation, plein texte, d'abord dans `docs/` de l'area (`docs/resources/` compris), puis dans les autres areas si besoin ; jamais par l'API de recherche de GitHub, qui ne voit pas le dépôt privé (testé le 2026-12-12). Pas de script tant que la recherche de Claude suffit. Procédure dans le skill `second-brain`.

## Règles qui en découlent
- Le texte source reste dans la note, dans git : la consolidation se superpose à lui. Le Drive ne sert qu'aux archives.
- Aucun lien vers `sources/linkedin/` : c'est un point de stockage, pas une référence.
- `References.md` ne liste pas les notes de `docs/resources/` une par une : il y renvoie.
- Pas de champ d'intérêt : l'utilisateur n'enregistre que des posts utiles.
