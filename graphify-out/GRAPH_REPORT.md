# Graph Report - Carnet  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1928 nodes · 5852 edges · 92 communities (81 shown, 11 thin omitted)
- Extraction: 65% EXTRACTED · 35% INFERRED · 0% AMBIGUOUS · INFERRED: 2061 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8be0af66`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- 79_lib.js
- ico
- illScene
- 15_backup.js
- route
- qualite.py
- 20_chars.js
- 90_settings6.js
- 81_bilan.js
- trS
- 61_seance9.js
- 62_nutri.js
- 61_voix.mjs
- 10_core6.js
- re
- json
- 56_ill7.js
- subprocess
- trS
- Modules importants
- 80_timers6.js
- submitForm
- 66_mesures.js
- Corrigés
- exIdSync
- Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression
- plSave
- pickVoice
- datetime
- 89_crypt.mjs
- 68_graph.mjs
- surete.py
- home72
- robot.py
- 81_defi.js
- w72
- 72_tests.mjs
- 70_prog.mjs
- chiffres.py
- 78_recov.js
- Deuxième cerveau du projet Carnet
- 77_ana.js
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- fxDraw
- tour921.py
- Décisions depuis la v8.8.0
- save
- 14_sur.mjs
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- 67_plan.js
- PLN
- skDetail
- 94_dict.js
- session_start.sh
- 58_foods.js
- voix921.py
- app.js
- lisible.py
- grandTxt
- 71_jacket7.js
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- dataFix
- 64_notes.js
- PROMPT-REFONTE-9.md
- Architecture
- sw.js
- maj.py
- seaNow
- Décisions de Diego (à respecter)
- LISEZMOI.md
- s9FromRun
- Inventaire par onglet
- mobile92/LISEZMOI.md
- Bugs
- 60_voixmots.mjs
- fitHead
- route5
- 87_effort.mjs
- afterAdd
- build.py
- hasard.py
- renderHome
- plMerge
- État du projet
- vitesse.py
- v6Init
- v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)
- 70_stats6.js

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 185 edges
2. `ico()` - 84 edges
3. `save()` - 75 edges
4. `Corrigés` - 63 edges
5. `openSheet()` - 51 edges
6. `trS()` - 50 edges
7. `Inventaire par onglet` - 49 edges
8. `SP()` - 47 edges
9. `toast()` - 47 edges
10. `charSvg()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande de Diego (« une fois tout ça de fait oui publie la 9.2.1 »)` --references--> `rep()`  [INFERRED]
  dev/PLAN.md → sw.js
- `Modules importants` --references--> `S()`  [INFERRED]
  dev/brain/ARCHITECTURE.md → dev/src/js/61_seance9.js
- `B-034 Séances prévues pas annoncées par le lecteur d'écran [corrigé v9.3.0] [test]` --references--> `plCellLab()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/67_plan.js
- `Règles d'écriture` --references--> `plMoveTo()`  [INFERRED]
  dev/brain/README.md → dev/src/js/67_plan.js

## Import Cycles
- None detected.

## Communities (92 total, 11 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.12
Nodes (33): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+25 more)

### Community 1 - "79_lib.js"
Cohesion: 0.07
Nodes (58): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], F-wod EMOM, AMRAP, For Time [fait v8.2.0], drawMeta5(), mgOf(), renderGuideList(), showGuide() (+50 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (148): D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], ico(), SP(), SP_OK, spAdd(), spAt() (+140 more)

### Community 3 - "illScene"
Cohesion: 0.30
Nodes (26): i7(), i7bandSvg(), i7basket(), i7bush(), i7cloud(), i7decoSvg(), i7fir(), i7flakes() (+18 more)

### Community 4 - "15_backup.js"
Cohesion: 0.12
Nodes (39): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], D-v7.6 évolution majeure par étapes, pas de cloud [décision], packData(), errHtml(), bkAfterLoad(), bkAfterSave(), bkApply(), bkBoot() (+31 more)

### Community 5 - "route"
Cohesion: 0.22
Nodes (12): goTo(), onbGo(), countUp(), helpify(), miniSync(), plxTick(), renderTabs(), rollNum() (+4 more)

### Community 6 - "qualite.py"
Cohesion: 0.12
Nodes (19): abime(), chiffres(), code(), fautes(), fin(), images(), iphone(), lance() (+11 more)

### Community 7 - "20_chars.js"
Cohesion: 0.11
Nodes (56): B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test], F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], applyAcc(), chCR(), chFit(), chRL(), CH_ANIM (+48 more)

### Community 8 - "90_settings6.js"
Cohesion: 0.08
Nodes (47): F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), curAcc(), curTh(), isStandalone(), applyIcon(), charOf(), iconDoc() (+39 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.12
Nodes (24): D-v8.3 bilans, comparaison, défis [décision], F-bilans Bilans et comparaison de périodes [fait v8.3.0], bilBest(), bilData(), bilDays(), bilDraw(), bilHtml(), BILK (+16 more)

### Community 10 - "trS"
Cohesion: 0.07
Nodes (73): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+65 more)

### Community 11 - "61_seance9.js"
Cohesion: 0.11
Nodes (42): F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], perfSets(), perfTxt(), S(), s9Card(), s9Copy(), s9Day(), s9Delta() (+34 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.09
Nodes (56): setHead(), n9Add(), n9Alias(), n9Calc(), n9Draw(), n9Food(), n9Go(), n9Html() (+48 more)

### Community 13 - "61_voix.mjs"
Cohesion: 0.15
Nodes (29): F-voix921 Dicter sa séance [fait v9.2.1], form(), draw(), fail(), glued(), halt(), index(), kbd() (+21 more)

### Community 14 - "10_core6.js"
Cohesion: 0.09
Nodes (32): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], v6.1 (26/11/2026), v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, AMB, ambCls(), ambDpr(), ambGo(), ambOn() (+24 more)

### Community 15 - "re"
Cohesion: 0.12
Nodes (20): anime(), coupe(), noms(), traite(), utile(), vivant(), found(), impossibles() (+12 more)

### Community 16 - "json"
Cohesion: 0.10
Nodes (7): missing(), norm(), _dd(), mk(), one(), lit(), note()

### Community 17 - "56_ill7.js"
Cohesion: 0.13
Nodes (23): F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), v7.3.0 (27/11/2026) : PUBLIÉE (répétition au toucher, hip thrust, coupe, veste de saison, badges), mascRep(), I7ALT, I7APPLE, i7bench(), I7BLOOM (+15 more)

### Community 18 - "subprocess"
Cohesion: 0.09
Nodes (13): copie(), fichiers(), Muet, Serveur, site(), copie(), essai(), bilan() (+5 more)

### Community 19 - "trS"
Cohesion: 0.14
Nodes (28): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], F-planificateur Planificateur [fait v7.7.0], render(), renderDetail(), plCell(), plCellLab() (+20 more)

### Community 20 - "Modules importants"
Cohesion: 0.15
Nodes (23): Modules importants, B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], openSheet(), vdClean(), bkFromText(), bkImport() (+15 more)

### Community 21 - "80_timers6.js"
Cohesion: 0.16
Nodes (23): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], tmStart(), wakeOn(), PLAT, finSum6(), stairs6(), tm6Post() (+15 more)

### Community 22 - "submitForm"
Cohesion: 0.17
Nodes (20): B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, hap9(), keep(), m9Dec(), m9En(), m9Saved() (+12 more)

### Community 23 - "66_mesures.js"
Cohesion: 0.25
Nodes (16): mzChart(), mzD(), mzDl(), mzEdit(), MZF, mzFmt(), MZKEY, mzPut() (+8 more)

### Community 24 - "Corrigés"
Cohesion: 0.06
Nodes (33): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test] (+25 more)

### Community 25 - "exIdSync"
Cohesion: 0.16
Nodes (15): Architecture, B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande de Diego (« une fois tout ça de fait oui publie la 9.2.1 »), dayTurn(), loadExtra() (+7 more)

### Community 26 - "Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression"
Cohesion: 0.29
Nodes (6): Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte, Tests obligatoires (Playwright `dev/t16.py` + nouveaux)

### Community 27 - "plSave"
Cohesion: 0.23
Nodes (16): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plActivate(), plBoot(), plDow(), plDrDel(), plDrop() (+8 more)

### Community 28 - "pickVoice"
Cohesion: 0.13
Nodes (15): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], Carnet de notes (v7.2, `src/js/64_notes.js`), F-voix Voix du minuteur [fait v7.2.0], Fonctionnalités, Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande) (+7 more)

### Community 29 - "datetime"
Cohesion: 0.18
Nodes (10): DD(), open_dev(), seed(), tap(), editor(), form_drag(), T(), DD() (+2 more)

### Community 30 - "89_crypt.mjs"
Cohesion: 0.19
Nodes (13): D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-coach Rapport pour un coach [fait v8.8.0], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], cO, coachRange(), coachSheet(), CP, opt() (+5 more)

### Community 31 - "68_graph.mjs"
Cohesion: 0.25
Nodes (21): axis(), curve(), draw(), drawBars(), drawLine(), FS(), goalLine(), grBars() (+13 more)

### Community 32 - "surete.py"
Cohesion: 0.31
Nodes (14): donnees(), seances(), coupee(), ctx(), essai(), fenetres(), illisible(), ok() (+6 more)

### Community 33 - "home72"
Cohesion: 0.21
Nodes (13): F-accueil Accueil immersif [fait v7.2.0], Historique des versions (résumé ; détail dans `dev/PLAN.md`), animRings(), HCARDS, hdr6(), homeMsg(), mascScene(), mascState() (+5 more)

### Community 34 - "robot.py"
Cohesion: 0.11
Nodes (9): controle(), contrastes(), dico(), Garde, graine(), lance(), parcours(), neuf() (+1 more)

### Community 35 - "81_defi.js"
Cohesion: 0.32
Nodes (13): F-defis Défis personnalisés [fait v8.3.0], CH(), chCard(), chCur(), chEdit(), CHKD, chKind(), chPanel() (+5 more)

### Community 36 - "w72"
Cohesion: 0.23
Nodes (13): F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), relDay(), bwSheet(), bwSorted(), mzDelta(), sgn(), spark7() (+5 more)

### Community 37 - "72_tests.mjs"
Cohesion: 0.31
Nodes (13): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], draft(), drop(), field(), graph(), keep(), lab(), mk() (+5 more)

### Community 38 - "70_prog.mjs"
Cohesion: 0.17
Nodes (21): big(), evo(), filt(), first(), okF(), PER, places(), prBuckets() (+13 more)

### Community 39 - "chiffres.py"
Cohesion: 0.16
Nodes (18): battus(), carnet(), duree(), ecart(), evolution(), jour(), lignes(), main() (+10 more)

### Community 40 - "78_recov.js"
Cohesion: 0.29
Nodes (11): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+3 more)

### Community 41 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 42 - "77_ana.js"
Cohesion: 0.23
Nodes (15): D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], anBody(), anEst(), ANG, anMap(), anPanel(), anPlateau() (+7 more)

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.20
Nodes (9): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-qualite Contrôle qualité avant de dire « terminé » (2026-12-23) [demande] [fait, non publié] (+1 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "fxDraw"
Cohesion: 0.17
Nodes (22): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], D-v7.8 mode séance, analyse par exercice [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait, non publié], pf1rm(), pfBW(), pfDelta(), pfMain() (+14 more)

### Community 46 - "tour921.py"
Cohesion: 0.21
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 47 - "Décisions depuis la v8.8.0"
Cohesion: 0.12
Nodes (15): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+7 more)

### Community 48 - "save"
Cohesion: 0.12
Nodes (24): B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], actSheet(), addExercise(), boomMsg(), delSession(), sAct(), save() (+16 more)

### Community 49 - "14_sur.mjs"
Cohesion: 0.24
Nodes (15): B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], load(), abimeKeep(), abimeSheet(), errLog(), fini(), gen (+7 more)

### Community 50 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.10
Nodes (19): Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé, v7.0.0 (26/11/2026) : accueil minimaliste, univers de saison, module Nutrition (+11 more)

### Community 51 - "67_plan.js"
Cohesion: 0.13
Nodes (24): plEd(), plAddX(), plChanged(), plCmp(), plDaysTxt(), plDiff(), PLDN, plDone() (+16 more)

### Community 52 - "PLN"
Cohesion: 0.19
Nodes (24): D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Faits utiles [code], Dernières tâches (plus récentes d'abord), v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, close(), drawForm() (+16 more)

### Community 53 - "skDetail"
Cohesion: 0.35
Nodes (11): D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], renderSkills(), skBar(), skCur(), SKD, skDetail(), skN() (+3 more)

### Community 57 - "voix921.py"
Cohesion: 0.51
Nodes (10): android(), dictee(), form(), ok(), opn(), pannes(), run(), sans() (+2 more)

### Community 58 - "app.js"
Cohesion: 0.10
Nodes (37): addLink(), audioOn(), calStep(), confetti(), emHtml(), emPrev(), exportPDF(), lestHtml() (+29 more)

### Community 59 - "lisible.py"
Cohesion: 0.20
Nodes (11): theme(), calme(), lance(), largeur(), mesure(), ouvre(), prise(), rare() (+3 more)

### Community 60 - "grandTxt"
Cohesion: 0.67
Nodes (3): B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], grandTxt()

### Community 61 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "dataFix"
Cohesion: 0.44
Nodes (10): B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], dataFix(), vdDate(), vdDV(), vdNum(), vdObj(), vdPerf() (+2 more)

### Community 64 - "64_notes.js"
Cohesion: 0.06
Nodes (40): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre (+32 more)

### Community 66 - "Architecture"
Cohesion: 0.40
Nodes (4): Architecture, Publier (seulement avec l'accord de Diego), Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1]

### Community 67 - "sw.js"
Cohesion: 0.32
Nodes (6): B-019 Réseau qui ne répond pas : l'appli installée restait blanche [corrigé v9.2.1] [test], copie(), F, rep(), spAct(), spQueue()

### Community 68 - "maj.py"
Cohesion: 0.12
Nodes (13): Construire, tester, vérifier, attend(), date(), derniere(), ecart(), ecrans(), essai(), garde() (+5 more)

### Community 69 - "seaNow"
Cohesion: 0.33
Nodes (9): D-v7.1 système saison × activité [décision], F-calendrier Calendrier mois et semaine [fait v7.1.0], v7.1.0 (27/11/2026) : système central d'illustrations de saison, calendrier en scènes, mesures, carnet nutrition, v7.2.0 (27/11/2026) : PUBLIÉE, seasonKind(), illDay(), illDeco(), illTile() (+1 more)

### Community 70 - "Décisions de Diego (à respecter)"
Cohesion: 0.40
Nodes (5): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], Décisions de Diego (à respecter)

### Community 72 - "s9FromRun"
Cohesion: 0.50
Nodes (4): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande de Diego (« que tu publies la mise à jour de production »), lvBoot(), s9FromRun()

### Community 74 - "Inventaire par onglet"
Cohesion: 0.14
Nodes (15): D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-progres9 Progrès : 3 indicateurs [fait v9.0.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0] (+7 more)

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 79 - "route5"
Cohesion: 0.20
Nodes (12): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], F-records Records automatiques et objectifs [fait], advHtml(), checkGoals(), deloadInfo(), goalCur(), pageErr(), renderAdv() (+4 more)

### Community 80 - "87_effort.mjs"
Cohesion: 0.27
Nodes (9): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], F-effort Effort RPE / RIR [fait v8.8.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0], Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), effLab(), effMode(), effSum(), lvSugg() (+1 more)

### Community 81 - "afterAdd"
Cohesion: 0.20
Nodes (15): checkUpd(), noRestRun(), showHello(), emo(), v6Saved(), mascSay(), afterAdd(), helloPick() (+7 more)

### Community 83 - "hasard.py"
Cohesion: 0.47
Nodes (3): casse(), chemins(), lot()

### Community 86 - "renderHome"
Cohesion: 0.22
Nodes (17): favList(), skNext(), hcard(), icBox(), renderHome(), bwRefresh(), chalCard(), chalLab() (+9 more)

### Community 87 - "plMerge"
Cohesion: 0.50
Nodes (4): B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), plKeep(), plMerge()

### Community 88 - "État du projet"
Cohesion: 0.33
Nodes (5): En attente de Diego, Envisagé, jamais fait (non décidé), Prochaines étapes proposées, Reprise rapide, État du projet

### Community 90 - "vitesse.py"
Cohesion: 0.43
Nodes (4): ouvre(), poids(), repos(), temps()

### Community 91 - "v6Init"
Cohesion: 0.21
Nodes (13): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), perfHas(), progList(), statSafe() (+5 more)

### Community 92 - "v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)"
Cohesion: 0.29
Nodes (10): B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »), autoRecs(), s9FromTimer(), s9PyFrom(), s9RecAs(), s9RecAsk(), s9RecBest() (+2 more)

### Community 93 - "70_stats6.js"
Cohesion: 0.13
Nodes (18): D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), ctxSnap(), maybeBilan(), prevMk(), recN(), bestIn() (+10 more)

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `79_lib.js`, `ico`, `illScene`, `15_backup.js`, `20_chars.js`, `90_settings6.js`, `81_bilan.js`, `trS`, `61_seance9.js`, `61_voix.mjs`, `10_core6.js`, `trS`, `80_timers6.js`, `submitForm`, `66_mesures.js`, `exIdSync`, `plSave`, `89_crypt.mjs`, `68_graph.mjs`, `home72`, `81_defi.js`, `w72`, `72_tests.mjs`, `70_prog.mjs`, `78_recov.js`, `77_ana.js`, `fxDraw`, `save`, `14_sur.mjs`, `67_plan.js`, `PLN`, `skDetail`, `grandTxt`, `dataFix`, `64_notes.js`, `s9FromRun`, `87_effort.mjs`, `afterAdd`, `renderHome`, `v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)`, `70_stats6.js`?**
  _High betweenness centrality (0.345) - this node is a cross-community bridge._
- **Are the 184 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 184 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._
- **Why does `Architecture` connect `Architecture` to `brain.py`, `exIdSync`, `maj.py`?**
  _High betweenness centrality (0.159) - this node is a cross-community bridge._
- **Are the 83 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 83 INFERRED edges - model-reasoned connections that need verification._
- **Should `79_lib.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07219662058371736 - nodes in this community are weakly interconnected._
- **Why does `Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié]` connect `brain.py` to `Architecture`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._