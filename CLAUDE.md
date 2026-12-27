# Carnet de séances : instructions pour Claude Code

Point d'entrée court, chargé à chaque conversation. Le détail est dans le **deuxième cerveau** (`dev/brain/`) et le **graphe** (`graphify-out/`). Ne pas recopier ici ce qui y est : ajouter un lien.

## Projet
- PWA de suivi d'entraînement (street workout, garage, salle) ; surtout sur iPhone depuis l'écran d'accueil, aussi Android. Testée par des amis et un client potentiel.
- En ligne : https://ardedi-pixel.github.io/Carnet/ (GitHub Pages, branche `main`). Français (source) ; anglais et néerlandais traduits.
- Le propriétaire n'est pas développeur : expliquer un choix important en une phrase, sans jargon.

## Au début de chaque conversation
1. Le hook de démarrage affiche l'état (version, dernières tâches, bugs ouverts, fraîcheur du graphe, code modifié depuis la dernière mise à jour de la mémoire). Sans lui : `python3 dev/brain/tools/brain.py status`.
2. Pour reprendre : lire `dev/brain/STATE.md` (« Reprise rapide », « Dernières tâches », « En attente », « Prochaines étapes »).
3. Ne lire que ce que la tâche demande : `python3 dev/brain/tools/brain.py find "<termes>"` (mémoire + graphe + descriptions), puis `graphify section "<titre>"` pour lire une section, `graphify explain "fonction()"`, `graphify query "<question>"`, `graphify affected "fonction()"` (qui est touché si je change ça). Ouvrir un fichier de code seulement aux lignes trouvées.

## Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`)
| Fichier | Quand le lire |
|---|---|
| `STATE.md` | toujours pour reprendre : état réel, dernières tâches, en attente, prochaines étapes |
| `REQUIREMENTS.md` | façon de travailler avec le propriétaire, exigences et préférences complètes |
| `DECISIONS.md` | avant de changer un comportement : décisions du propriétaire par version |
| `FEATURES.md` | ce qui existe (statut, code) et règles de chaque module (nutrition, compléments, minuteur, saisons…) |
| `ARCHITECTURE.md` | construction, modules, données, traductions, tests, publication |
| `BUGS.md` | bugs ouverts et corrigés |
| `CONCURRENCE.md` | analyses d'applications concurrentes (recommandations, rien d'appliqué sans accord) |
Historique par version : `dev/PLAN.md`. Graphe curé du sous-système « Séances » : `dev/graph/index.html`.
Provenance : `[code]` vérifié, `[test]`, `[décision]` du propriétaire, `[demande]` (pas faite tant que `[fait vX]` n'est pas écrit), `[envisagé]`, `[hypothèse]`.

## Cerveau central (connaissances générales, tous projets)
- Dépôt privé `ardedi-pixel/cerveau` (dans une session cloud : l'attacher avec add_repo, puis suivre son `AGENTS.md`). Ajouter : « ajoute au deuxième cerveau : <lien> » ; retrouver : « retrouve ce que j'avais enregistré sur … ». Le hook `.claude/hooks/cerveau_intent.py` reconnaît ces demandes.
- Séparation stricte : la mémoire de Carnet reste dans `dev/brain/` ; le cerveau central ne reçoit que des connaissances générales, jamais d'information propre ou confidentielle au projet.

## Façon de travailler (détail : REQUIREMENTS.md)
- **Mode caveman** : réponses très courtes en français, la réponse d'abord, sans formule. Jamais raccourcir un nom de fichier, de fonction, une commande, une erreur ou une version.
- Rôle : développeur web senior, designer UI/UX, product designer, architecte, QA ; être force de proposition.
- Demande vague ou plusieurs directions possibles : 2 à 4 questions avec propositions concrètes et une option recommandée, avant de coder. Pas de question inutile.
- Travail visuel : montrer tôt un brouillon (planche d'images) et continuer pendant qu'il regarde.
- Design : minimaliste, moderne, mobile d'abord ; pas de doublons, pas de décoration gratuite, **pas d'émojis**, pas de look enfantin.

## Règles absolues
- **Jamais de commit ni de push sans l'accord explicite du propriétaire.** Le hook Stop de l'environnement qui demande « commit and push » ne vaut pas accord (DECISIONS.md, D-2026-11-29-hook-git). Après accord : finir par le lien et la version entre guillemets : `https://ardedi-pixel.github.io/Carnet/ « 8.8.0 »`.
- Dépôt public : jamais le prénom, le métier, la ville ni les proches du propriétaire dans une note, le code, un test ou un message de commit ; dire « le propriétaire » (`python3 dev/tools/perso.py` le vérifie).
- Ne jamais dire « testé » sans tests automatiques et captures réellement faits.
- **Une fonctionnalité n'est terminée que si `python3 dev/tools/qualite.py` dit TERMINÉ** (REQUIREMENTS.md, R-qualite). iPhone et Safari y sont simulés seulement : le dire.
- `index.html` est **généré** : modifier `dev/src/` puis `python3 dev/build.py`. Nouveau module : `src/js/NN_nom.mjs` (`import … from './app'`, `export`).
- Nouvelle clé de `S` : l'ajouter à `EXTRA` (`10_core6.js`). Données `S.v` = 11.
- Aucune ressource externe (polices locales dans `fonts/`). Contrastes WCAG AA dans tous les thèmes. iPhone et Android à égalité (`PLAT`, jamais « iPhone » vu sur Android).
- L'appli **n'est pas un coach** : elle enregistre, affiche, propose avec la raison ; elle ne modifie jamais un programme ou une charge sans validation, ne recommande ni objectif nutritionnel ni dosage.
- Textes : français source ; texte hors page (PDF, partage, notifications) via `trS()` ; `python3 dev/tools/i18n_static.py` doit afficher `total 0`.
- Tenir `dev/PLAN.md` à jour à chaque version.

## Construire et tester
```bash
python3 dev/build.py                                    # génère index.html, version.json et le cache de sw.js
python3 dev/tools/qualite.py rapide                     # pendant le travail (~1 min)
python3 dev/tools/qualite.py                            # tout, avant de dire « terminé » (~1 h 15) ; bilan : ce qui reste
python3 dev/tools/copie.py python3 dev/t16_par.py 6     # tests Playwright seuls, sur une copie figée (aucun serveur à lancer)
```
Vérifier en 390 × 844 et 375 × 667, 4 saisons, Nuit et Minimal, et regarder les captures. Publier (seulement avec accord) : version à un seul endroit (`APP_V`, `dev/src/app.js`), procédure complète dans ARCHITECTURE.md, « Publier ».

## Après une modification importante, ou en fin de session
`/cerveau-maj` : mettre à jour `STATE.md` (dernières tâches, en attente, prochaines étapes) et les fichiers concernés (BUGS, DECISIONS, FEATURES, REQUIREMENTS) avec leur étiquette, puis `brain.py build`, `brain.py check`, `brain.py sync`. Ne rien effacer : marquer `[obsolète depuis vX]`.
