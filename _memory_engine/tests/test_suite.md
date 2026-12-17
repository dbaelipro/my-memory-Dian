---
type: system
updated: 2026-12-18
---
# Test suite : un prompt pour rejouer tous les scénarios

%% Prompt à donner au coordinateur d'un projet Claude (ou à toute session capable d'ouvrir plusieurs fils). Les scénarios sont dans [[scenarios.json]], la procédure à la main dans le README de ce dossier. Limite connue : un fil de projet ne charge pas les skills déployés du compte, il lit les `SKILL.md` du dépôt ; la campagne teste donc le texte des skills, pas leur déclenchement automatique. %%

## Le prompt
Rejoue la suite de test du moteur. Pour chaque scénario de `_memory_engine/tests/scenarios.json`, ouvre un fil séparé avec cette consigne :

1. Clone le dépôt de la mémoire, lis `_memory_engine/Conventions.md` puis le `SKILL.md` du skill indiqué par le scénario (`skill`).
2. Copie `_memory_engine/model/example/` dans un dossier de test jetable (`/tmp/test-<id>/`), jamais dans `areas/`.
3. Joue le `prompt` du scénario en suivant le skill, dans le dossier de test seulement.
4. Vérifie chaque ligne de `expect` dans le dossier de test et lance `python3 _memory_engine/bin/sessions.py` sur la copie.
5. **N'écris rien dans `areas/` ni ailleurs dans le dépôt, ne commite pas, ne pousse rien.**
6. Rapporte, ligne par ligne, OK ou KO avec la preuve (chemin, extrait), et les cas où le skill est ambigu ou muet.

Puis rassemble les écarts de tous les fils dans un seul message : un écart par ligne, avec le scénario, la ligne `expect` en défaut et la règle du skill concernée. Ne dépose aucun retour d'usage toi-même : l'utilisateur décide de ce que devient chaque écart.

## Après la campagne
- L'utilisateur relit le rapport ; chaque écart retenu devient un retour d'usage (section 6 de `memory-engine`).
- La preuve de maîtrise reste à lui : rejouer au moins un scénario seul, dans une conversation d'area où les skills déployés se déclenchent.
