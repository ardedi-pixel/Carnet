---
description: Mettre à jour le deuxième cerveau après une modification importante ou en fin de session
allowed-tools: Bash(python3 dev/brain/tools/brain.py:*), Bash(git status:*), Bash(git diff:*), Bash(git log:*), Read, Edit
---

Mets la mémoire du projet à jour avec ce qui a été fait. $ARGUMENTS

Objectif : une mise à jour courte et ciblée (une dizaine d'actions), sans relire le projet. Règles d'écriture : `dev/brain/README.md` (déjà connues : ne pas le relire sauf doute).

1. `python3 dev/brain/tools/brain.py changes` : fonctions modifiées, ajoutées ou supprimées, et les entrées de la mémoire qui les citent. Pour le détail d'un changement : `git diff -- <fichier>` (pas de lecture complète des fichiers).
2. Modifie seulement ce qui est concerné, avec `Edit` sur les lignes utiles (lire une entrée : `graphify section "<titre>"`) :
   - `dev/brain/STATE.md` (toujours) : « Reprise rapide », nouvelle entrée datée en haut de « Dernières tâches » avec son étiquette, « En attente du propriétaire », « Prochaines étapes ».
   - Les entrées listées par `changes` : `BUGS.md` (bug trouvé `[ouvert]` avec preuve, ou corrigé `[corrigé …]` avec cause, correction et test), `FEATURES.md`, `DECISIONS.md` (nouvelle décision du propriétaire : date et raison), `REQUIREMENTS.md`, `ARCHITECTURE.md` (structure, `S`, `EXTRA`, construction).
   - Ne rien effacer : une information dépassée devient `[obsolète depuis …]` avec la nouvelle à côté. Une demande non faite reste `[demande]`. `[test]` seulement si des tests ont vraiment tourné. Noms de code entre accents graves.
3. Si `changes` liste des descriptions curées : corrige-les dans `dev/graph/curation.json` (champ `what` / `gotcha`, et `sha` du fichier).
4. `python3 dev/brain/tools/brain.py build`, puis `check` (corriger toute ERREUR), puis `sync`.
5. Réponds en 3 lignes : ce qui a été enregistré, ce qui reste en attente. Ne commite pas sans l'accord du propriétaire.
