# Deuxième cerveau du projet Carnet

Mémoire détaillée et permanente du projet. Le point d'entrée court est `CLAUDE.md` (racine), chargé à chaque conversation. Ici, rien n'est résumé à la place du détail : les résumés renvoient vers le détail.

## Les 4 niveaux

| Niveau | Où | Rôle |
|---|---|---|
| 1. Synthèse | `CLAUDE.md` | identité, règles absolues, comment interroger la mémoire (court, chargé à chaque fois) |
| 2. Détail | `dev/brain/*.md` | exigences, décisions, fonctionnalités, architecture, bugs, état ; texte complet |
| 3. Graphe | `graphify-out/graph.json` (+ `graph.html`, `GRAPH_REPORT.md`) ; `dev/graph/` (graphe curé « Séances ») | relations code ↔ code et texte ↔ code, interrogeables |
| 4. Historique | `dev/PLAN.md` (journal par version), `git log`, `dev/brain/sync.json` | sources, dates, ce qui a changé et quand |

## Fichiers du niveau 2

| Fichier | Contenu |
|---|---|
| `STATE.md` | état réel : version, dernières tâches, en attente, prochaines étapes, envisagé, historique des versions |
| `REQUIREMENTS.md` | le propriétaire, façon de travailler, exigences et préférences validées |
| `DECISIONS.md` | décisions confirmées, par version, avec le code concerné |
| `FEATURES.md` | inventaire des fonctionnalités (statut, code) et règles de chaque module |
| `ARCHITECTURE.md` | construction, modules, données, traductions, tests, publication, outils de mémoire |
| `BUGS.md` | bugs ouverts et corrigés, avec la preuve |

Le CLAUDE.md complet d'avant le deuxième cerveau (39,7 Ko) : `git show 9080e96:CLAUDE.md`. Son introduction disait :

> Ce fichier est lu automatiquement au début de chaque session. Il résume tout ce qu'il faut savoir pour continuer le projet au même niveau. L'historique détaillé des versions est dans `dev/PLAN.md` ; en cas de doute, le code fait foi.

 Son contenu est conservé mot pour mot dans ces fichiers (contrôle : `python3 dev/brain/tools/brain.py check`).

## Étiquettes de provenance (sur chaque entrée)

- `[code]` vérifié dans le code (fichier, fonction ; commit indiqué en tête de fichier ou dans l'entrée)
- `[test]` vérifié par un test automatique ou une reproduction
- `[décision]` décision confirmée par le propriétaire
- `[demande]` demandé par le propriétaire : **pas fait** tant que `[fait …]` n'est pas ajouté
- `[fait vX.Y.Z]` terminé et publié dans cette version ; `[fait, non publié]` terminé mais pas sur `main`
- `[envisagé]` piste non décidée ; `[refusé]` écarté par le propriétaire ; `[retiré vX]` supprimé de l'appli
- `[hypothèse]` non vérifié
- `[obsolète depuis vX]` remplacé : garder le texte, ajouter la nouvelle information à côté

## Règles d'écriture

1. Ne jamais effacer une information détaillée parce qu'elle est résumée ailleurs. Obsolète : marquer `[obsolète depuis vX]` et écrire la nouvelle à côté.
2. Une information = un seul endroit détaillé ; ailleurs, un lien (« voir DECISIONS.md, D-v7.2 »).
3. Écrire les noms de code entre accents graves (`plMoveTo`, `67_plan.js`, `S.plan`) : le graphe relie le texte au code, et `brain.py check` signale un nom qui n'existe plus.
4. Une entrée = un titre (`##` ou `###`) avec un identifiant stable (`D-v8.8`, `B-001`, `F-planificateur`) : c'est un nœud du graphe, lisible avec `graphify section "<titre>"`.
5. Ne jamais transformer une demande en fonctionnalité terminée : `[demande]` reste tant que le code et un test ne le prouvent pas.

## Outils (`dev/brain/tools/brain.py`)

| Commande | Rôle |
|---|---|
| `status` | état court pour reprendre (aussi affiché au démarrage de chaque conversation par le hook) |
| `find "<termes>"` | recherche ciblée : sections de la mémoire + nœuds du graphe + descriptions curées |
| `build` | reconstruit le graphe (Graphify, sans IA, ~5 s) + appels entre fichiers |
| `check` | cohérence mémoire / code : noms de code, versions, contenu d'origine conservé, secrets, fraîcheur |
| `changes` | fichiers du code modifiés depuis la dernière synchronisation de la mémoire |
| `sync` | enregistre que la mémoire est à jour avec le code actuel (après `/cerveau-maj`) |
| `test` | les scénarios de continuité (voir STATE.md) |

Commandes Graphify utiles : `graphify query "<question>"`, `graphify explain "plMoveTo()"`, `graphify path "A" "B"`, `graphify affected "plOnSave()"`, `graphify section "B-001 …"`, `graphify god-nodes`.

## Mise à jour

- Pendant le travail : rien à faire (le graphe se reconstruit au démarrage s'il est en retard).
- Après une modification importante, ou en fin de session : `/cerveau-maj` (STATE.md + fichiers concernés, puis `brain.py build`, `check`, `sync`). Le hook de fin de tour le rappelle une fois si le code a changé sans mise à jour de la mémoire.
- À chaque version publiée : aussi `dev/PLAN.md` (section « vX.Y.Z »).
