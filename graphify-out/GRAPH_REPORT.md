# Graph Report - Carnet  (2027-01-01)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2426 nodes · 7465 edges · 95 communities (86 shown, 9 thin omitted)
- Extraction: 65% EXTRACTED · 35% INFERRED · 0% AMBIGUOUS · INFERRED: 2647 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f7bbafa8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- ico
- 56_ill7.js
- 15_backup.js
- 74_install.js
- qualite.py
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- maj.py
- 71_pins.mjs
- 62_nutri.js
- badges.py
- Décisions du propriétaire (à respecter)
- re
- json
- phrases.js
- 61_voix.mjs
- 68_graph.mjs
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- Navigateur
- time
- Inventaire par onglet
- Corrigés
- 59_mobile9.js
- 72_tests.mjs
- 14_sur.mjs
- 64_notes.js
- donnees
- P
- Page
- sw.js
- s9RecFix
- dataFix
- toast
- ouverture.py
- 70_prog.mjs
- Préférences validées depuis la v8.8.0
- chiffres.py
- lisible.py
- Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression
- 95_i18n.js
- robot.py
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- renderHome
- 67_plan.js
- 72_badges.mjs
- route
- fxDraw
- afterAdd
- 10_core6.js
- fxDraw
- 25_icon6.js
- 94_dict.js
- session_start.sh
- 58_foods.js
- 78_recov.js
- 16_priv.mjs
- 71_jacket7.js
- PLN
- perso.py
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- Carnet de séances : instructions pour Claude Code
- moteur
- PROMPT-REFONTE-9.md
- i7hip
- État du projet
- exNotesHtml
- Architecture
- 61_seance9.js
- mobile91/LISEZMOI.md
- save
- 12_plat.js
- mobile92/LISEZMOI.md
- tour921.py
- 60_voixmots.mjs
- 82_find.js
- plMerge
- submitForm
- bkMerge
- app.js
- 66_mesures.js
- 70_stats6.js
- render
- 60_form6.js
- CoachOS, page « TNF Coaching App » (lue le 2026-12-05)
- exIdAlign
- 90_settings6.js
- v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande du propriétaire (« Modifie ça et poste le direct »)
- 50_rewards6.js
- bilData
- Modules importants

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 206 edges
2. `Corrigés` - 132 edges
3. `save()` - 89 edges
4. `ico()` - 85 edges
5. `trS()` - 75 edges
6. `openSheet()` - 57 edges
7. `Inventaire par onglet` - 51 edges
8. `toast()` - 49 edges
9. `SP()` - 47 edges
10. `v9.3.0 (27/12/2026) : test max sans clavier, Progrès refait, ouverture sans écran blanc, audit et contrôle qualité ; **publiée** le 27/12/2026 sur demande du propriétaire (« effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »)` - 43 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `B-084 Renommer : les défis ne suivaient jamais, et une séance en cours arrêtait tout au milieu [corrigé v9.3.0] [test]` --references--> `lbRename()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/79_lib.js
- `B-095 Renommer un exercice pouvait effacer des séries [corrigé v9.3.0] [test]` --references--> `lbRename()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/79_lib.js
- `D-v7.8 mode séance, analyse par exercice [décision]` --references--> `pf1rm()`  [INFERRED]
  dev/brain/DECISIONS.md → dev/src/js/69_perf.js
- `v8.2.0 (28/11/2026) : PUBLIÉE (bibliothèque d'exercices, remplacements, lest et assistance, EMOM / AMRAP / For Time)` --references--> `mgOf()`  [INFERRED]
  dev/PLAN.md → dev/src/app.js

## Import Cycles
- None detected.

## Communities (95 total, 9 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.10
Nodes (37): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+29 more)

### Community 1 - "Modules importants"
Cohesion: 0.14
Nodes (32): F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], perfSets(), perfTxt(), tipsFor(), s9FmTxt(), LB(), lbAltHtml(), lbAlts() (+24 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (155): B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], actSheet(), openSheet(), ico(), bkImport() (+147 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.17
Nodes (41): i7(), I7ALT, I7APPLE, i7bandSvg(), i7basket(), I7BLOOM, i7bush(), I7C (+33 more)

### Community 4 - "15_backup.js"
Cohesion: 0.12
Nodes (41): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], B-111 Téléphone neuf : une sauvegarde importée perdait les réglages et cachait Nutrition et Compléments [corrigé v9.3.0] [test], B-112 iPhone, appli pas installée : l'effacement possible par Safari n'était pas dit, et l'appli installée repartait de zéro [corrigé v9.3.0] [test], D-v7.6 évolution majeure par étapes, pas de cloud [décision], v9.3.0 (27/12/2026) : test max sans clavier, Progrès refait, ouverture sans écran blanc, audit et contrôle qualité ; **publiée** le 27/12/2026 sur demande du propriétaire (« effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »), bkAfterSave(), bkBoot() (+33 more)

### Community 5 - "74_install.js"
Cohesion: 0.18
Nodes (21): B-113 Une feuille ouverte depuis une autre s'affichait au milieu ou tout en bas, titre caché [corrigé v9.3.0] [test], F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), onbGo(), showOnb(), isStandalone(), APP_URL, appShare() (+13 more)

### Community 6 - "qualite.py"
Cohesion: 0.07
Nodes (36): Construire, tester, vérifier, Contrôle complet du 2026-12-28 : pas terminé, abime(), assez(), badges(), bilan(), chiffres(), code() (+28 more)

### Community 7 - "20_chars.js"
Cohesion: 0.14
Nodes (44): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE (+36 more)

### Community 8 - "85_share6.js"
Cohesion: 0.16
Nodes (41): B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), deMot(), fitTxt(), rrect(), shareFile(), svgImg() (+33 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.13
Nodes (31): B-070 « Comparer deux périodes » : barres invisibles [corrigé v9.3.0] [test], B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], B-105 Bilan du mois : des barres sans date, dont la somme ne tombait pas sur le nombre de séances [corrigé v9.3.0] [test], B-119 Anglais : « Reste 800 kcal » en français, « 0 session », « record beaten » [corrigé v9.5.0] [test], exportCSV(), grBars(), bilAv() (+23 more)

### Community 10 - "maj.py"
Cohesion: 0.10
Nodes (15): attend(), date(), derniere(), ecart(), ecrans(), essai(), garde(), git() (+7 more)

### Community 11 - "71_pins.mjs"
Cohesion: 0.10
Nodes (26): D-2026-12-27-badges-94 Version 9.4 : 32 badges, animation « Épinglé sur ta veste », look selon thème et saison [décision] [fait v9.5.0], blanc(), ctr(), detail(), DYN, fin(), G, gly() (+18 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (57): n9Add(), n9Alias(), n9Calc(), n9Draw(), n9Food(), n9Go(), n9Html(), n9Item() (+49 more)

### Community 13 - "badges.py"
Cohesion: 0.10
Nodes (29): attend(), calme(), carnet(), dessins(), ecrans(), em(), gestes(), lance() (+21 more)

### Community 14 - "Décisions du propriétaire (à respecter)"
Cohesion: 0.05
Nodes (55): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+47 more)

### Community 15 - "re"
Cohesion: 0.06
Nodes (28): decls(), esm(), anime(), coupe(), noms(), traite(), utile(), vivant() (+20 more)

### Community 16 - "json"
Cohesion: 0.07
Nodes (14): casse(), chemins(), lot(), missing(), norm(), _dd(), mk(), DD() (+6 more)

### Community 17 - "phrases.js"
Cohesion: 0.09
Nodes (22): a, [A,B], b, cp, fs, P, path, acorn (+14 more)

### Community 18 - "61_voix.mjs"
Cohesion: 0.16
Nodes (28): F-voix921 Dicter sa séance [fait v9.2.1], draw(), fail(), glued(), halt(), index(), kbd(), keep (+20 more)

### Community 19 - "68_graph.mjs"
Cohesion: 0.28
Nodes (19): axis(), curve(), draw(), drawBars(), drawLine(), FS(), goalLine(), grDates() (+11 more)

### Community 20 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.05
Nodes (49): Architecture, B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], B-116 Flash blanc à l'ouverture, encore, sur le vrai iPhone [corrigé v9.5.0] [test], F-ouverture93 Ouverture de l'appli sans écran vide [fait v9.3.0], Ce qui bouge dans la 9.5 (à lui dire), Ce qui reste, dans l'ordre, Flash blanc à l'ouverture (signalé trois fois, B-116) (+41 more)

### Community 22 - "time"
Cohesion: 0.07
Nodes (21): copie(), fichiers(), Muet, Serveur, site(), cle(), copie(), deja() (+13 more)

### Community 23 - "Inventaire par onglet"
Cohesion: 0.10
Nodes (19): D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-coach Rapport pour un coach [fait v8.8.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision du propriétaire « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-outils Outils rangés et glossaire [fait v8.6.0], F-progres9 Progrès : 3 indicateurs [fait v9.0.0] (+11 more)

### Community 24 - "Corrigés"
Cohesion: 0.04
Nodes (54): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test], B-019 Réseau qui ne répond pas : l'appli installée restait blanche [corrigé v9.2.1] [test], B-023 Bandeau du bas : texte coupé sous le bouton [corrigé v9.2.1] [test] (+46 more)

### Community 25 - "59_mobile9.js"
Cohesion: 0.11
Nodes (28): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], B-107 Rangées qui défilent : rien ne montrait la suite, et le choix touché sortait de l'écran [corrigé v9.3.0] [test], B-108 Horloge du téléphone changée : plus de sauvegarde automatique, boutons muets, appli figée [corrigé v9.3.0] [test], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande du propriétaire : « publie tout »), après la version d'essai `…/Carnet/essai/`, rowSel(), sheetDrag() (+20 more)

### Community 26 - "72_tests.mjs"
Cohesion: 0.20
Nodes (18): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait v9.3.0], boomMsg(), draft(), drop(), field() (+10 more)

### Community 27 - "14_sur.mjs"
Cohesion: 0.17
Nodes (22): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], load(), abimeKeep(), abimeSheet(), errHtml(), errLog() (+14 more)

### Community 28 - "64_notes.js"
Cohesion: 0.23
Nodes (12): B-103 Texte tapé perdu si l'appli était quittée avant de sortir de la case ; « Mon carnet » gardait l'ancienne note [corrigé v9.3.0] [test], exNotes(), nbDate(), nbGrow(), nbMatch(), NCATS, NCN, noteCard() (+4 more)

### Community 29 - "donnees"
Cohesion: 0.16
Nodes (30): B-110 Exercice renommé : la fusion écrasait les séances corrigées depuis, sans rien dire [corrigé v9.3.0] [test], donnees(), annule(), cas(), bientot(), coupee(), ctx(), double() (+22 more)

### Community 30 - "P"
Cohesion: 0.26
Nodes (5): P, pdfEnc(), pdfLen(), pdfTxt(), pdfW()

### Community 31 - "Page"
Cohesion: 0.15
Nodes (3): mesure(), Page, parcours()

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "s9RecFix"
Cohesion: 0.18
Nodes (24): B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], D-v8.3 bilans, comparaison, défis [décision], F-defis Défis personnalisés [fait v8.3.0], delSession(), goalKeep(), sAct(), s9RecBest() (+16 more)

### Community 34 - "dataFix"
Cohesion: 0.26
Nodes (18): B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], dataFix(), VD_TEC, vdClean() (+10 more)

### Community 35 - "toast"
Cohesion: 0.20
Nodes (17): B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], toast(), bkFromText(), bkParse(), bkPick(), b64(), ckAsk() (+9 more)

### Community 36 - "ouverture.py"
Cohesion: 0.14
Nodes (13): clair(), ctx(), donnees(), film(), gardee(), jour(), Lent, muet() (+5 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.17
Nodes (22): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], big(), evo(), filt(), first(), okF(), PER, places() (+14 more)

### Community 38 - "Préférences validées depuis la v8.8.0"
Cohesion: 0.11
Nodes (24): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], Comment travailler avec le propriétaire, Exigences et préférences du propriétaire, Le projet et la personne, Préférences validées depuis la v8.8.0, R-badges Badges : en créer plus, et une animation quand on en gagne un [demande] [fait v9.5.0] (+16 more)

### Community 39 - "chiffres.py"
Cohesion: 0.08
Nodes (46): battus(), bilan(), carnet(), compare(), dates(), an(), mois(), duree() (+38 more)

### Community 40 - "lisible.py"
Cohesion: 0.18
Nodes (13): theme(), calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre() (+5 more)

### Community 41 - "Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression"
Cohesion: 0.29
Nodes (6): Bilan final attendu par le propriétaire, Décisions du propriétaire (2026-12-13) [décision], Plan (ordre imposé par le propriétaire), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte, Tests obligatoires (Playwright `dev/t16.py` + nouveaux)

### Community 42 - "95_i18n.js"
Cohesion: 0.14
Nodes (26): Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test], F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0], noEmo(), dateNames(), dictNE(), dnCache (+18 more)

### Community 43 - "robot.py"
Cohesion: 0.08
Nodes (8): Heure, Jour, contrastes(), Garde, graine(), lance(), parcours(), tailles()

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions du propriétaire (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision du propriétaire : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "renderHome"
Cohesion: 0.14
Nodes (22): F-accueil Accueil immersif [fait v7.2.0], Historique des versions (résumé ; détail dans `dev/PLAN.md`), noRestRun(), renderStats(), skNext(), wStreak(), wStreakFrom(), animRings() (+14 more)

### Community 46 - "67_plan.js"
Cohesion: 0.10
Nodes (46): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord du propriétaire, plEd(), plActivate(), plAddX(), plBoot(), plChanged() (+38 more)

### Community 47 - "72_badges.mjs"
Cohesion: 0.17
Nodes (23): an(), boucle(), brille(), clac(), doigt(), ECL, eclat(), freine() (+15 more)

### Community 48 - "route"
Cohesion: 0.18
Nodes (14): B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test], B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test], goTo(), countUp(), helpify(), miniSync(), plxTick(), renderTabs() (+6 more)

### Community 49 - "fxDraw"
Cohesion: 0.16
Nodes (22): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait v9.3.0], F-records Records automatiques et objectifs [fait], checkGoals(), goalCur(), recEv(), recTop() (+14 more)

### Community 50 - "afterAdd"
Cohesion: 0.19
Nodes (15): B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test], B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test], checkUpd(), showHello(), emo(), v6Saved(), mascSay(), afterAdd() (+7 more)

### Community 51 - "10_core6.js"
Cohesion: 0.06
Nodes (54): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test], D-v7.1 système saison × activité [décision], F-accessibilite Accessibilité [fait v8.5.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin (+46 more)

### Community 52 - "fxDraw"
Cohesion: 0.17
Nodes (19): B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), plSets(), anBody(), anEst(), ANG (+11 more)

### Community 53 - "25_icon6.js"
Cohesion: 0.31
Nodes (12): applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles(), isDefIcon(), musLvl() (+4 more)

### Community 57 - "78_recov.js"
Cohesion: 0.29
Nodes (11): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], grLine(), RC(), rcDay(), RCF, rcHome(), rcPanel() (+3 more)

### Community 58 - "16_priv.mjs"
Cohesion: 0.33
Nodes (8): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], pvHtml(), pvSheet(), wipeAll(), wipeOk(), wipeSheet()

### Community 59 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 60 - "PLN"
Cohesion: 0.18
Nodes (26): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Faits utiles [code], Dernières tâches (plus récentes d'abord), v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1 (+18 more)

### Community 61 - "perso.py"
Cohesion: 0.26
Nodes (15): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], lu(), wodForm(), wodHtml(), WODK, wodN(), wodOf() (+7 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 64 - "moteur"
Cohesion: 0.60
Nodes (4): moteur(), dit(), recu(), fini()

### Community 66 - "i7hip"
Cohesion: 0.43
Nodes (8): F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), v7.3.0 (27/11/2026) : PUBLIÉE (répétition au toucher, hip thrust, coupe, veste de saison, badges), mascRep(), i7bench(), i7hip(), i7plate(), I7REP()

### Community 67 - "État du projet"
Cohesion: 0.33
Nodes (5): En attente du propriétaire, Envisagé, jamais fait (non décidé), Prochaines étapes proposées, Reprise rapide, État du projet

### Community 68 - "exNotesHtml"
Cohesion: 0.70
Nodes (4): F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], noteOpen(), exNotesHtml(), exNotesOf()

### Community 69 - "Architecture"
Cohesion: 0.50
Nodes (3): Architecture, Publier (seulement avec l'accord du propriétaire), Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1]

### Community 70 - "61_seance9.js"
Cohesion: 0.09
Nodes (42): D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], form(), s9Card(), s9Copy(), s9Day(), s9Delta() (+34 more)

### Community 72 - "save"
Cohesion: 0.23
Nodes (21): F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0] [32 badges et animation : fait v9.5.0], audioOn(), save(), noteSave(), jacketSvg(), pinOff(), badgeList(), bdgAfter() (+13 more)

### Community 73 - "12_plat.js"
Cohesion: 0.50
Nodes (3): snackHide(), PLAT, bdgClose()

### Community 76 - "tour921.py"
Cohesion: 0.25
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 78 - "82_find.js"
Cohesion: 0.24
Nodes (14): B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdAn(), fdDate(), fdDraw(), fdHay(), fdJour() (+6 more)

### Community 79 - "plMerge"
Cohesion: 0.33
Nodes (6): B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), plKeep(), plMerge(), plSum()

### Community 80 - "submitForm"
Cohesion: 0.13
Nodes (19): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], B-064 Dernier mot tapé perdu si l'appli est quittée aussitôt [corrigé v9.3.0] [test], B-065 Corbeille touchée deux fois : deux lignes supprimées, sans « Annuler » [corrigé v9.3.0] [test], B-104 Fiche fermée en touchant à côté : ce qui était tapé disparaissait sans un mot [corrigé v9.3.0] [test], F-interface95 Interface : une règle par élément [fait v9.5.0], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait v9.3.0] (+11 more)

### Community 84 - "bkMerge"
Cohesion: 0.38
Nodes (11): B-109 Fusionner une sauvegarde plus ancienne abîmait un carnet qui avait vécu depuis [corrigé v9.3.0] [test], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], bkByDate(), bkById(), bkCible(), bkDiff(), bkJ(), bkMerge() (+3 more)

### Community 88 - "app.js"
Cohesion: 0.07
Nodes (54): B-032 Textes coupés ou chevauchés sur petit écran et en anglais [corrigé v9.3.0] [test], B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], B-v8.5-1 Stats : deux cadres vides (capture du propriétaire) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], F-voix Voix du minuteur [fait v7.2.0], v7.2.0 (27/11/2026) : PUBLIÉE, v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), addLink() (+46 more)

### Community 89 - "66_mesures.js"
Cohesion: 0.12
Nodes (33): B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], Mesures (v7.2, `src/js/66_mesures.js`), v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), relDay(), bwRefresh(), bwSheet(), bwSorted() (+25 more)

### Community 91 - "70_stats6.js"
Cohesion: 0.24
Nodes (9): favList(), maybeBilan(), prevMk(), bestIn(), cmpCard(), cmpData(), cmpHtml(), showBilan() (+1 more)

### Community 92 - "render"
Cohesion: 0.11
Nodes (31): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-034 Séances prévues pas annoncées par le lecteur d'écran [corrigé v9.3.0] [test], B-057 « Annuler » ne remettait pas tout [corrigé v9.3.0] [test], D-v7.7 planificateur [décision], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-planificateur Planificateur [fait v7.7.0], Deuxième cerveau du projet Carnet, Fichiers du niveau 2 (+23 more)

### Community 93 - "60_form6.js"
Cohesion: 0.27
Nodes (7): B-120 « Effacer le ressenti » : l'ancien ressenti revenait avec « Reprendre ma saisie » [corrigé v9.5.0] [test], drawMeta5(), drawMeta(), EG_C, egHtml(), feel6(), feel6r()

### Community 94 - "CoachOS, page « TNF Coaching App » (lue le 2026-12-05)"
Cohesion: 0.22
Nodes (8): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre

### Community 95 - "exIdAlign"
Cohesion: 0.29
Nodes (9): B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], loadExtra(), v6Load(), exIdAlign(), exIdSync(), isObj(), newId() (+1 more)

### Community 98 - "90_settings6.js"
Cohesion: 0.14
Nodes (24): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], F-effort Effort RPE / RIR [fait v8.8.0], packData(), curAcc(), instClose(), effMode(), effSum(), renderSeEd() (+16 more)

### Community 102 - "v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande du propriétaire (« Modifie ça et poste le direct »)"
Cohesion: 0.17
Nodes (13): B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], B-117 L'écran d'un badge recouvrait la question « C'était un EMOM ou une pyramide ? » [corrigé v9.5.0] [test], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande du propriétaire (« Modifie ça et poste le direct »), autoRecs(), closeCtx(), ctxMenu() (+5 more)

### Community 104 - "50_rewards6.js"
Cohesion: 0.21
Nodes (16): B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], confetti(), reward(), sWin(), celebrate(), chalCard(), chalLab(), chalPick() (+8 more)

### Community 105 - "bilData"
Cohesion: 0.26
Nodes (17): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bilans Bilans et comparaison de périodes [fait v8.3.0], pf1rm(), pfBW(), pfDelta(), pfMain() (+9 more)

### Community 106 - "Modules importants"
Cohesion: 0.18
Nodes (28): Modules importants, B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], addExercise(), exOf() (+20 more)

## Knowledge Gaps
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `Modules importants`, `ico`, `56_ill7.js`, `15_backup.js`, `74_install.js`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `71_pins.mjs`, `Décisions du propriétaire (à respecter)`, `61_voix.mjs`, `68_graph.mjs`, `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)`, `Inventaire par onglet`, `59_mobile9.js`, `72_tests.mjs`, `14_sur.mjs`, `P`, `s9RecFix`, `dataFix`, `toast`, `70_prog.mjs`, `Préférences validées depuis la v8.8.0`, `renderHome`, `67_plan.js`, `route`, `fxDraw`, `afterAdd`, `10_core6.js`, `fxDraw`, `25_icon6.js`, `78_recov.js`, `16_priv.mjs`, `PLN`, `perso.py`, `exNotesHtml`, `61_seance9.js`, `save`, `12_plat.js`, `82_find.js`, `submitForm`, `bkMerge`, `app.js`, `66_mesures.js`, `render`, `exIdAlign`, `90_settings6.js`, `v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande du propriétaire (« Modifie ça et poste le direct »)`, `bilData`?**
  _High betweenness centrality (0.203) - this node is a cross-community bridge._
- **Are the 205 inferred relationships involving `Modules importants` (e.g. with `exOf()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 205 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09618874773139746 - nodes in this community are weakly interconnected._
- **Why does `Construire, tester, vérifier` connect `qualite.py` to `ico`, `ouverture.py`, `Architecture`, `lisible.py`, `95_i18n.js`, `re`, `submitForm`?**
  _High betweenness centrality (0.158) - this node is a cross-community bridge._
- **Are the 77 inferred relationships involving `save()` (e.g. with `B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test]` and `B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test]`) actually correct?**
  _`save()` has 77 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.13825757575757575 - nodes in this community are weakly interconnected._
- **Why does `trS()` connect `95_i18n.js` to `Modules importants`, `ico`, `15_backup.js`, `74_install.js`, `qualite.py`, `85_share6.js`, `81_bilan.js`, `62_nutri.js`, `Décisions du propriétaire (à respecter)`, `61_voix.mjs`, `68_graph.mjs`, `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)`, `Corrigés`, `72_tests.mjs`, `s9RecFix`, `toast`, `70_prog.mjs`, `67_plan.js`, `fxDraw`, `16_priv.mjs`, `PLN`, `perso.py`, `Carnet de séances : instructions pour Claude Code`, `exNotesHtml`, `82_find.js`, `app.js`, `66_mesures.js`, `render`, `bilData`, `Modules importants`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._