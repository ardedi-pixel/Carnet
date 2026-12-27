---
description: Reprendre le développement à partir du deuxième cerveau
allowed-tools: Bash(python3 dev/brain/tools/brain.py:*), Bash(graphify:*), Bash(git status:*), Bash(git log:*), Read
---

Nous continuons le développement. $ARGUMENTS

1. `python3 dev/brain/tools/brain.py status` (déjà affiché au démarrage si le hook a tourné : ne pas le relancer).
2. Lis `dev/brain/STATE.md` en entier (court), puis seulement ce que la prochaine tâche demande via `brain.py find` / `graphify section`.
3. Résume en 8 lignes maximum : version ; dernières tâches ; bugs ouverts et derniers corrigés ; décisions et exigences qui encadrent la prochaine tâche (avec leur identifiant, ex. D-v7.7) ; en attente du propriétaire ; prochaine tâche proposée. Puis continue la prochaine tâche, ou pose la question si elle attend l'accord du propriétaire (commit, push, choix).
4. Si la mémoire contredit le code ou git, dis-le et corrige la mémoire (`/cerveau-maj`), sans effacer l'historique.
