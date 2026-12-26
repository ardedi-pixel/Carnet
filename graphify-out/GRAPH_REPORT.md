# Graph Report - Carnet  (2026-12-27)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2251 nodes · 6905 edges · 105 communities (94 shown, 11 thin omitted)
- Extraction: 64% EXTRACTED · 36% INFERRED · 0% AMBIGUOUS · INFERRED: 2458 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8baf1c98`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- ico
- 56_ill7.js
- 15_backup.js
- 10_core6.js
- qualite.py
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- 80_timers6.js
- submitForm
- 62_nutri.js
- Décisions depuis la v8.8.0
- tard
- re
- json
- 68_graph.mjs
- 61_voix.mjs
- 74_install.js
- 66_mesures.js
- 14_sur.mjs
- plSave
- save
- Corrigés
- 89_crypt.mjs
- 95_i18n.js
- dataFix
- phrases.js
- surete.py
- home72
- 64_notes.js
- sw.js
- P
- 25_icon6.js
- renderHome
- ouverture.py
- 70_prog.mjs
- 78_recov.js
- chiffres.py
- Navigateur
- Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression
- tour921.py
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- drawForm
- voix921.py
- build.py
- route
- afterAdd
- 71_jacket7.js
- webkit.py
- bilData
- lisible.py
- 94_dict.js
- session_start.sh
- 58_foods.js
- 70_stats6.js
- bkMerge
- i7hip
- robot.py
- Modules importants
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- 90_settings6.js
- PROMPT-REFONTE-9.md
- 61_seance9.js
- Carnet de séances : instructions pour Claude Code
- time
- 77_ana.js
- Inventaire par onglet
- LISEZMOI.md
- snack
- Architecture
- trS
- mobile92/LISEZMOI.md
- 72_tests.mjs
- 60_voixmots.mjs
- skTap
- 16_priv.mjs
- 67_plan.js
- Modules importants
- v6Init
- 82_find.js
- concurrent_futures
- bkPreview
- dayTurn
- app.js
- exIdAlign
- fxDraw
- 88_coach.mjs
- État du projet
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- bkTx
- CoachOS, page « TNF Coaching App » (lue le 2026-12-05)
- 60_form6.js
- datetime
- hasard.py
- exNotesHtml
- moteur
- gFerme
- Bugs
- Deuxième cerveau du projet Carnet

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 196 edges
2. `Corrigés` - 124 edges
3. `ico()` - 84 edges
4. `save()` - 84 edges
5. `trS()` - 73 edges
6. `openSheet()` - 52 edges
7. `Inventaire par onglet` - 50 edges
8. `toast()` - 49 edges
9. `SP()` - 47 edges
10. `charSvg()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `v7.5.0 (28/11/2026) : PUBLIÉE (compléments alimentaires : cycles, routine, rappels, calendrier, historique)` --references--> `spIcsState()`  [INFERRED]
  dev/PLAN.md → dev/src/js/63_suppn.js
- `B-069 Bilan du mois impossible à fermer sur un petit écran ou en grand texte [corrigé v9.3.0] [test]` --references--> `showBilan()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/70_stats6.js
- `Modules importants` --references--> `coachRange()`  [INFERRED]
  dev/brain/ARCHITECTURE.md → dev/src/js/88_coach.mjs
- `B-106 Calendrier des compléments : légende fausse, changement de dose jamais affiché [corrigé v9.3.0] [test]` --references--> `spNext()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/63_supp.js

## Import Cycles
- None detected.

## Communities (105 total, 11 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.12
Nodes (33): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+25 more)

### Community 1 - "Modules importants"
Cohesion: 0.16
Nodes (33): B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], mgOf(), perfTxt(), tipsFor(), anMap(), LB(), lbAltHtml(), lbAlts() (+25 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (154): B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], openSheet(), ico(), isStandalone(), SP() (+146 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.18
Nodes (38): i7(), I7ALT, I7APPLE, i7bandSvg(), i7basket(), I7BLOOM, i7bush(), I7C (+30 more)

### Community 4 - "15_backup.js"
Cohesion: 0.15
Nodes (27): B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], B-108 Horloge du téléphone changée : plus de sauvegarde automatique, boutons muets, appli figée [corrigé v9.3.0] [test], D-v7.6 évolution majeure par étapes, pas de cloud [décision], errHtml(), bkAfterLoad(), bkAfterSave(), bkBoot(), bkDel() (+19 more)

### Community 5 - "10_core6.js"
Cohesion: 0.08
Nodes (33): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test], v6.1 (26/11/2026), v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, AMB, ambCls(), ambDpr(), ambGo() (+25 more)

### Community 6 - "qualite.py"
Cohesion: 0.07
Nodes (33): Construire, tester, vérifier, abime(), assez(), bilan(), chiffres(), code(), construit(), empreinte() (+25 more)

### Community 7 - "20_chars.js"
Cohesion: 0.10
Nodes (58): B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test], F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], applyAcc(), chCR(), chFit(), chRL(), curTh() (+50 more)

### Community 8 - "85_share6.js"
Cohesion: 0.14
Nodes (44): B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), deMot(), fitTxt(), rrect(), shareFile(), svgImg() (+36 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.15
Nodes (26): B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], B-105 Bilan du mois : des barres sans date, dont la somme ne tombait pas sur le nombre de séances [corrigé v9.3.0] [test], exportCSV(), curAcc(), grBars(), bilAv(), bilDraw() (+18 more)

### Community 10 - "80_timers6.js"
Cohesion: 0.12
Nodes (28): Carnet de notes (v7.2, `src/js/64_notes.js`), F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Fonctionnalités, Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande), Règles par module (texte d'origine), Voix (v7.2) (+20 more)

### Community 11 - "submitForm"
Cohesion: 0.12
Nodes (27): B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], B-107 Rangées qui défilent : rien ne montrait la suite, et le choix touché sortait de l'écran [corrigé v9.3.0] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, rowSel(), hap9(), keep() (+19 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (60): B-032 Textes coupés ou chevauchés sur petit écran et en anglais [corrigé v9.3.0] [test], fitHead(), setHead(), n9Add(), n9Alias(), n9Calc(), n9Draw(), n9Food() (+52 more)

### Community 13 - "Décisions depuis la v8.8.0"
Cohesion: 0.12
Nodes (16): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+8 more)

### Community 14 - "tard"
Cohesion: 0.28
Nodes (9): F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié], tard(), tardNow(), plEd(), plChanged(), plCmp(), plDrDel(), plDrNow() (+1 more)

### Community 15 - "re"
Cohesion: 0.09
Nodes (25): anime(), coupe(), noms(), traite(), utile(), vivant(), found(), impossibles() (+17 more)

### Community 16 - "json"
Cohesion: 0.09
Nodes (8): missing(), norm(), _dd(), mk(), one(), DD(), open_dev(), seed()

### Community 17 - "68_graph.mjs"
Cohesion: 0.25
Nodes (21): axis(), curve(), draw(), drawBars(), drawLine(), FS(), goalLine(), grDates() (+13 more)

### Community 18 - "61_voix.mjs"
Cohesion: 0.15
Nodes (29): F-voix921 Dicter sa séance [fait v9.2.1], s9PyFrom(), draw(), fail(), glued(), halt(), index(), kbd() (+21 more)

### Community 19 - "74_install.js"
Cohesion: 0.18
Nodes (22): B-112 iPhone, appli pas installée : l'effacement possible par Safari n'était pas dit, et l'appli installée repartait de zéro [corrigé v9.3.0] [test], D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), bkNudge(), APP_URL, appShare(), i8hl() (+14 more)

### Community 20 - "66_mesures.js"
Cohesion: 0.14
Nodes (30): B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], Mesures (v7.2, `src/js/66_mesures.js`), v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), bwSheet(), bwSorted(), mzDelta(), sgn() (+22 more)

### Community 21 - "14_sur.mjs"
Cohesion: 0.20
Nodes (19): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], load(), abimeKeep(), abimeSheet(), errLog(), fini() (+11 more)

### Community 22 - "plSave"
Cohesion: 0.14
Nodes (26): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plActivate(), plAddX(), plBoot(), plDow() (+18 more)

### Community 23 - "save"
Cohesion: 0.15
Nodes (28): B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], D-v8.3 bilans, comparaison, défis [décision], F-defis Défis personnalisés [fait v8.3.0], actSheet(), addExercise(), exOf(), exVus(), save() (+20 more)

### Community 24 - "Corrigés"
Cohesion: 0.04
Nodes (51): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test] (+43 more)

### Community 25 - "89_crypt.mjs"
Cohesion: 0.18
Nodes (18): B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], packData(), bkFromText(), bkParse(), bkPick(), b64(), ckAsk() (+10 more)

### Community 26 - "95_i18n.js"
Cohesion: 0.22
Nodes (14): dateNames(), dictNE(), dnCache, DNE, fillT(), reEsc(), shape(), TRAT (+6 more)

### Community 27 - "dataFix"
Cohesion: 0.33
Nodes (15): B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], dataFix(), VD_TEC, vdDate(), vdDV(), vdNum() (+7 more)

### Community 28 - "phrases.js"
Cohesion: 0.19
Nodes (15): acorn, chaine(), F, feuilles(), fs, lire(), liste(), mots() (+7 more)

### Community 29 - "surete.py"
Cohesion: 0.16
Nodes (28): B-110 Exercice renommé : la fusion écrasait les séances corrigées depuis, sans rien dire [corrigé v9.3.0] [test], donnees(), annule(), cas(), bientot(), coupee(), ctx(), double() (+20 more)

### Community 30 - "home72"
Cohesion: 0.23
Nodes (15): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], v7.1.0 (27/11/2026) : système central d'illustrations de saison, calendrier en scènes, mesures, carnet nutrition, v7.2.0 (27/11/2026) : PUBLIÉE, seasonKind(), home72(), homeFam() (+7 more)

### Community 31 - "64_notes.js"
Cohesion: 0.21
Nodes (13): B-103 Texte tapé perdu si l'appli était quittée avant de sortir de la case ; « Mon carnet » gardait l'ancienne note [corrigé v9.3.0] [test], exNotes(), nbDate(), nbGrow(), nbMatch(), NCATS, NCN, noteCard() (+5 more)

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "P"
Cohesion: 0.26
Nodes (5): P, pdfEnc(), pdfLen(), pdfTxt(), pdfW()

### Community 34 - "25_icon6.js"
Cohesion: 0.31
Nodes (12): applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles(), isDefIcon(), musLvl() (+4 more)

### Community 35 - "renderHome"
Cohesion: 0.11
Nodes (28): B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], favList(), recEv(), relDay(), skNext(), animRings(), hcard() (+20 more)

### Community 36 - "ouverture.py"
Cohesion: 0.17
Nodes (11): eg(), clair(), ctx(), donnees(), film(), gardee(), photo(), premiere() (+3 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.17
Nodes (22): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], big(), filt(), first(), okF(), PER, places(), prBuckets() (+14 more)

### Community 38 - "78_recov.js"
Cohesion: 0.15
Nodes (18): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.8 mode séance, analyse par exercice [décision], D-v8.0 journal de récupération [décision], Décisions de Diego (à respecter), F-recuperation Journal de récupération [fait v8.0.0] (+10 more)

### Community 39 - "chiffres.py"
Cohesion: 0.13
Nodes (28): battus(), bilan(), carnet(), compare(), dates(), an(), mois(), duree() (+20 more)

### Community 41 - "Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression"
Cohesion: 0.29
Nodes (6): Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte, Tests obligatoires (Playwright `dev/t16.py` + nouveaux)

### Community 42 - "tour921.py"
Cohesion: 0.23
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.20
Nodes (9): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-qualite Contrôle qualité avant de dire « terminé » (2026-12-23) [demande] [fait, non publié] (+1 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "drawForm"
Cohesion: 0.17
Nodes (24): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], F-planificateur Planificateur [fait v7.7.0], Audit (2026-12-13, version 8.8.3) [code], Faits utiles [code], Dernières tâches (plus récentes d'abord) (+16 more)

### Community 46 - "voix921.py"
Cohesion: 0.51
Nodes (10): android(), dictee(), form(), ok(), opn(), pannes(), run(), sans() (+2 more)

### Community 48 - "route"
Cohesion: 0.16
Nodes (15): B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test], goTo(), onbGo(), showOnb(), closeCtx(), countUp(), helpify(), miniSync() (+7 more)

### Community 49 - "afterAdd"
Cohesion: 0.27
Nodes (12): showHello(), emo(), noEmo(), afterAdd(), helloPick(), MSG, msg2(), msg() (+4 more)

### Community 50 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 51 - "webkit.py"
Cohesion: 0.11
Nodes (7): graines(), main(), memes(), mesure(), Page, parcours(), python()

### Community 52 - "bilData"
Cohesion: 0.15
Nodes (26): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-070 « Comparer deux périodes » : barres invisibles [corrigé v9.3.0] [test], B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], D-v7.9 répartition, plateaux, surcharge [décision], F-bilans Bilans et comparaison de périodes [fait v8.3.0], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], pfBW(), pfDelta() (+18 more)

### Community 53 - "lisible.py"
Cohesion: 0.17
Nodes (13): theme(), calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre() (+5 more)

### Community 57 - "70_stats6.js"
Cohesion: 0.19
Nodes (13): D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), ctxSnap(), bestIn(), cmpCard(), cmpData(), cmpHtml() (+5 more)

### Community 58 - "bkMerge"
Cohesion: 0.38
Nodes (11): B-109 Fusionner une sauvegarde plus ancienne abîmait un carnet qui avait vécu depuis [corrigé v9.3.0] [test], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], bkByDate(), bkById(), bkCible(), bkDiff(), bkJ(), bkMerge() (+3 more)

### Community 59 - "i7hip"
Cohesion: 0.29
Nodes (11): F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), v7.3.0 (27/11/2026) : PUBLIÉE (répétition au toucher, hip thrust, coupe, veste de saison, badges), mascRep(), i7bench(), i7hip(), i7plate(), I7REP() (+3 more)

### Community 60 - "robot.py"
Cohesion: 0.12
Nodes (7): controle(), contrastes(), Garde, graine(), lance(), parcours(), tailles()

### Community 61 - "Modules importants"
Cohesion: 0.25
Nodes (15): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], wodClean(), wodForm(), wodHtml(), WODK, wodN(), wodOf() (+7 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.10
Nodes (20): Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé, v7.0.0 (26/11/2026) : accueil minimaliste, univers de saison, module Nutrition (+12 more)

### Community 64 - "90_settings6.js"
Cohesion: 0.21
Nodes (17): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], instClose(), chips6(), codeBtn(), copyTxt(), icoWizard(), LANGS, renderApEd() (+9 more)

### Community 66 - "61_seance9.js"
Cohesion: 0.10
Nodes (43): D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], perfSets(), form(), s9Card(), s9Copy(), s9Day(), s9Delta() (+35 more)

### Community 67 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 68 - "time"
Cohesion: 0.06
Nodes (25): copie(), fichiers(), Muet, Serveur, site(), copie(), essai(), attend() (+17 more)

### Community 69 - "77_ana.js"
Cohesion: 0.29
Nodes (9): B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], plRefresh(), plSets(), plUndo(), anEst(), ANG, anOver(), anOverHtml() (+1 more)

### Community 70 - "Inventaire par onglet"
Cohesion: 0.09
Nodes (24): B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-effort Effort RPE / RIR [fait v8.8.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-progres9 Progrès : 3 indicateurs [fait v9.0.0] (+16 more)

### Community 72 - "snack"
Cohesion: 0.10
Nodes (43): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait, non publié] (+35 more)

### Community 73 - "Architecture"
Cohesion: 0.22
Nodes (8): Architecture, Architecture, Publier (seulement avec l'accord de Diego), Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], loadExtra(), v6Load(), notesLoad()

### Community 74 - "trS"
Cohesion: 0.27
Nodes (11): Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test], B-092 Version anglaise : des petits textes restaient en français [corrigé v9.3.0] [test], eqLu(), DOWI(), i18nStart(), trAt() (+3 more)

### Community 76 - "72_tests.mjs"
Cohesion: 0.24
Nodes (15): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait, non publié], draft(), drop(), field(), graph(), keep() (+7 more)

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 78 - "skTap"
Cohesion: 0.23
Nodes (15): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), plKeep(), renderSkills(), skBar() (+7 more)

### Community 79 - "16_priv.mjs"
Cohesion: 0.36
Nodes (7): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], pvHtml(), pvSheet(), wipeAll(), wipeOk(), wipeSheet()

### Community 80 - "67_plan.js"
Cohesion: 0.12
Nodes (37): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], renderDetail(), plCell(), plCellLab(), plDayHtml(), plDaysTxt(), plDgEnd() (+29 more)

### Community 81 - "Modules importants"
Cohesion: 0.25
Nodes (16): Modules importants, B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], renderGuideList(), showGuide(), S(), exFix(), exPris() (+8 more)

### Community 82 - "v6Init"
Cohesion: 0.21
Nodes (14): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test], B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test], F-ouverture93 Ouverture de l'appli sans écran vide [fait, non publié], checkUpd(), renderTabs(), sheetDrag(), splash6() (+6 more)

### Community 83 - "82_find.js"
Cohesion: 0.22
Nodes (15): B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdAn(), fdDate(), fdDraw(), fdHay() (+7 more)

### Community 84 - "concurrent_futures"
Cohesion: 0.31
Nodes (4): ouvre(), poids(), repos(), temps()

### Community 86 - "bkPreview"
Cohesion: 0.43
Nodes (7): B-111 Téléphone neuf : une sauvegarde importée perdait les réglages et cachait Nutrition et Compléments [corrigé v9.3.0] [test], bkCopie(), bkCount(), bkNorm(), bkPreview(), bkVide(), bkWith()

### Community 87 - "dayTurn"
Cohesion: 0.50
Nodes (4): B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande de Diego (« une fois tout ça de fait oui publie la 9.2.1 »), dayTurn(), saisie()

### Community 88 - "app.js"
Cohesion: 0.07
Nodes (54): B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test], addLink(), advHtml(), audioOn(), confetti(), deloadInfo(), drawMeta5(), emHtml() (+46 more)

### Community 89 - "exIdAlign"
Cohesion: 0.48
Nodes (6): D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), exIdAlign(), exIdSync(), isObj(), newId()

### Community 90 - "fxDraw"
Cohesion: 0.16
Nodes (17): D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-outils Outils rangés et glossaire [fait v8.6.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), pfRows(), prPer(), exSheet(), fxDate() (+9 more)

### Community 91 - "88_coach.mjs"
Cohesion: 0.33
Nodes (6): F-coach Rapport pour un coach [fait v8.8.0], cO, coachRange(), coachSheet(), CP, opt()

### Community 92 - "État du projet"
Cohesion: 0.29
Nodes (6): En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`), Prochaines étapes proposées, Reprise rapide, État du projet

### Community 93 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.31
Nodes (10): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), perfHas(), progList() (+2 more)

### Community 95 - "bkTx"
Cohesion: 0.40
Nodes (6): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], bkDb(), bkGet(), bkRestore(), bkTx(), bkUnzip()

### Community 96 - "CoachOS, page « TNF Coaching App » (lue le 2026-12-05)"
Cohesion: 0.22
Nodes (8): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre

### Community 97 - "60_form6.js"
Cohesion: 0.38
Nodes (4): EG_C, egHtml(), feel6(), feel6r()

### Community 98 - "datetime"
Cohesion: 0.33
Nodes (6): DD(), open_dev(), seed(), tap(), editor(), form_drag()

### Community 99 - "hasard.py"
Cohesion: 0.09
Nodes (14): Heure, Jour, casse(), chemins(), lot(), complet(), lire(), main() (+6 more)

### Community 100 - "exNotesHtml"
Cohesion: 0.70
Nodes (4): F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], noteOpen(), exNotesHtml(), exNotesOf()

### Community 101 - "moteur"
Cohesion: 0.60
Nodes (4): moteur(), dit(), recu(), fini()

### Community 102 - "gFerme"
Cohesion: 0.50
Nodes (3): B-104 Fiche fermée en touchant à côté : ce qui était tapé disparaissait sans un mot [corrigé v9.3.0] [test], gFerme(), PLAT

### Community 104 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `Modules importants`, `ico`, `56_ill7.js`, `15_backup.js`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `80_timers6.js`, `submitForm`, `68_graph.mjs`, `61_voix.mjs`, `74_install.js`, `66_mesures.js`, `14_sur.mjs`, `plSave`, `save`, `89_crypt.mjs`, `dataFix`, `home72`, `P`, `25_icon6.js`, `renderHome`, `70_prog.mjs`, `78_recov.js`, `drawForm`, `route`, `afterAdd`, `bilData`, `70_stats6.js`, `bkMerge`, `Modules importants`, `61_seance9.js`, `77_ana.js`, `Inventaire par onglet`, `snack`, `Architecture`, `72_tests.mjs`, `skTap`, `16_priv.mjs`, `67_plan.js`, `82_find.js`, `bkPreview`, `app.js`, `exIdAlign`, `fxDraw`, `88_coach.mjs`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `bkTx`, `exNotesHtml`?**
  _High betweenness centrality (0.227) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 195 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._
- **Why does `trS()` connect `trS` to `Modules importants`, `ico`, `15_backup.js`, `qualite.py`, `85_share6.js`, `81_bilan.js`, `80_timers6.js`, `62_nutri.js`, `68_graph.mjs`, `61_voix.mjs`, `74_install.js`, `66_mesures.js`, `plSave`, `save`, `89_crypt.mjs`, `95_i18n.js`, `home72`, `70_prog.mjs`, `drawForm`, `bilData`, `Modules importants`, `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)`, `61_seance9.js`, `Carnet de séances : instructions pour Claude Code`, `Inventaire par onglet`, `snack`, `16_priv.mjs`, `67_plan.js`, `Modules importants`, `82_find.js`, `app.js`, `exNotesHtml`?**
  _High betweenness centrality (0.160) - this node is a cross-community bridge._
- **Are the 83 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 83 INFERRED edges - model-reasoned connections that need verification._
- **Should `ico` be split into smaller, more focused modules?**
  _Cohesion score 0.05740546641941466 - nodes in this community are weakly interconnected._
- **Why does `Construire, tester, vérifier` connect `qualite.py` to `time`, `gFerme`, `Architecture`, `trS`, `tard`, `re`, `lisible.py`?**
  _High betweenness centrality (0.155) - this node is a cross-community bridge._