# Tests de MyMemoryEngine

Capturent ce que les skills doivent savoir faire. Format inspiré de l'eval du skill-creator : chaque scénario a une consigne, un état de départ et des attentes vérifiables.

## Rejouer
Tous les scénarios d'un coup : voir `test_suite.md`. À la main, un par un :
1. Copier `_memory_engine/model/example/` dans un dossier de test (jamais dans `areas/`).
2. Pour chaque scénario de `scenarios.json`, donner `prompt` à Claude avec les skills déployés.
3. Vérifier chaque ligne de `expect` dans le dossier de test ; lancer `python3 _memory_engine/bin/sessions.py`.
4. Un écart devient un retour d'usage (section 6 de `memory-engine`).

Preuve de maîtrise : rejouer ces scénarios seul dans une autre area, et savoir réexpliquer la méthode.
