---
description: Interroger le deuxième cerveau (mémoire + graphe) sur une partie du projet
argument-hint: "<question ou nom de fonction>"
allowed-tools: Bash(python3 dev/brain/tools/brain.py:*), Bash(graphify:*), Read
---

Question : $ARGUMENTS

1. Lance `python3 dev/brain/tools/brain.py find "$ARGUMENTS"`.
2. Lis seulement les sections utiles avec `graphify section "<titre exact>"` (ou les lignes indiquées), et `graphify explain "<fonction>()"` / `graphify affected "<fonction>()"` pour les liens de code.
3. N'ouvre un fichier de code qu'aux lignes trouvées. Réponds court (mode caveman), avec fichiers, fonctions et étiquettes de provenance ([code], [décision], [demande], [envisagé]…). Si la mémoire ne sait pas, dis-le au lieu de deviner.
