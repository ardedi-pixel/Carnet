# Graph Report - Carnet  (2026-12-26)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2213 nodes · 6748 edges · 90 communities (80 shown, 10 thin omitted)
- Extraction: 65% EXTRACTED · 35% INFERRED · 0% AMBIGUOUS · INFERRED: 2383 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `aadacbd1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- ico
- 56_ill7.js
- 15_backup.js
- 61_voix.mjs
- qualite.py
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- 74_install.js
- 59_mobile9.js
- 62_nutri.js
- 80_timers6.js
- 14_sur.mjs
- re
- json
- bkSnap
- Carnet de séances : instructions pour Claude Code
- 77_ana.js
- renderHome
- dataFix
- 81_defi.js
- 10_core6.js
- Corrigés
- trS
- Décisions de Diego (à respecter)
- Page
- P
- F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié]
- 68_graph.mjs
- plMoveTo
- sw.js
- 78_recov.js
- PLN
- v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)
- 64_notes.js
- 70_prog.mjs
- 71_jacket7.js
- chiffres.py
- Navigateur
- 88_coach.mjs
- 79_wod.js
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- chLt
- vdClean
- robot.py
- route
- bkTx
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- exOf
- badgeList
- lisible.py
- 94_dict.js
- session_start.sh
- 58_foods.js
- Inventaire par onglet
- 61_seance9.js
- ouverture.py
- 72_tests.mjs
- tour921.py
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- 67_plan.js
- PROMPT-REFONTE-9.md
- openSheet
- Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression
- time
- celebrate
- Bugs
- LISEZMOI.md
- toast
- bilData
- B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test]
- mobile92/LISEZMOI.md
- 60_voixmots.mjs
- snack
- app.js
- tmFin
- v6Init
- save
- 90_settings6.js
- concurrent_futures
- pickVoice
- 60_form6.js
- pieges.py
- exIdSync

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 196 edges
2. `Corrigés` - 112 edges
3. `ico()` - 83 edges
4. `save()` - 83 edges
5. `trS()` - 68 edges
6. `openSheet()` - 51 edges
7. `Inventaire par onglet` - 50 edges
8. `toast()` - 49 edges
9. `SP()` - 47 edges
10. `charSvg()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `B-084 Renommer : les défis ne suivaient jamais, et une séance en cours arrêtait tout au milieu [corrigé v9.3.0] [test]` --references--> `lbRename()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/79_lib.js
- `B-095 Renommer un exercice pouvait effacer des séries [corrigé v9.3.0] [test]` --references--> `lbRename()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/79_lib.js
- `v8.2.0 (28/11/2026) : PUBLIÉE (bibliothèque d'exercices, remplacements, lest et assistance, EMOM / AMRAP / For Time)` --references--> `mgOf()`  [INFERRED]
  dev/PLAN.md → dev/src/app.js
- `B-061 « Annuler » effaçait la récupération d'un autre jour [corrigé v9.3.0] [test]` --references--> `annule()`  [INFERRED]
  dev/brain/BUGS.md → dev/tools/surete.py

## Import Cycles
- None detected.

## Communities (90 total, 10 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.06
Nodes (66): Architecture, Architecture, Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Publier (seulement avec l'accord de Diego), Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test] (+58 more)

### Community 1 - "Modules importants"
Cohesion: 0.12
Nodes (52): Modules importants, B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], mgOf(), perfTxt() (+44 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (150): B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], ico(), SP(), SP_OK, spAdd() (+142 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.07
Nodes (75): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+67 more)

### Community 4 - "15_backup.js"
Cohesion: 0.21
Nodes (18): bkAfterLoad(), bkApply(), bkByDate(), bkById(), bkCopie(), bkDiff(), bkFile(), bkGet() (+10 more)

### Community 5 - "61_voix.mjs"
Cohesion: 0.11
Nodes (38): F-voix921 Dicter sa séance [fait v9.2.1], noRestRun(), v6Saved(), afterAdd(), helloPick(), MSG, msg2(), msg() (+30 more)

### Community 6 - "qualite.py"
Cohesion: 0.06
Nodes (37): Construire, tester, vérifier, copie(), fichiers(), Muet, site(), abime(), assez(), bilan() (+29 more)

### Community 7 - "20_chars.js"
Cohesion: 0.14
Nodes (43): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE (+35 more)

### Community 8 - "85_share6.js"
Cohesion: 0.13
Nodes (46): B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), deMot(), exportPDF(), fitTxt(), rrect(), seancesPdf() (+38 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.15
Nodes (27): B-070 « Comparer deux périodes » : barres invisibles [corrigé v9.3.0] [test], B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], exportCSV(), bilAv(), bilDays(), bilDraw(), bilHtml() (+19 more)

### Community 10 - "74_install.js"
Cohesion: 0.18
Nodes (20): F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), onbGo(), isStandalone(), APP_URL, appShare(), i8hl(), i8icon() (+12 more)

### Community 11 - "59_mobile9.js"
Cohesion: 0.14
Nodes (23): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, sheetDrag(), hap9(), keep(), m9Dec() (+15 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (59): B-032 Textes coupés ou chevauchés sur petit écran et en anglais [corrigé v9.3.0] [test], fitHead(), setHead(), n9Add(), n9Alias(), n9Calc(), n9Draw(), n9Food() (+51 more)

### Community 13 - "80_timers6.js"
Cohesion: 0.18
Nodes (22): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], tmStart(), wakeOn(), finSum6(), stairs6(), tm6Post(), tmAdj() (+14 more)

### Community 14 - "14_sur.mjs"
Cohesion: 0.19
Nodes (20): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], load(), abimeKeep(), abimeSheet(), errLog(), fini() (+12 more)

### Community 15 - "re"
Cohesion: 0.06
Nodes (28): decls(), esm(), anime(), coupe(), noms(), traite(), utile(), vivant() (+20 more)

### Community 16 - "json"
Cohesion: 0.09
Nodes (7): missing(), norm(), mk(), one(), DD(), open_dev(), seed()

### Community 17 - "bkSnap"
Cohesion: 0.20
Nodes (17): B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], D-v7.6 évolution majeure par étapes, pas de cloud [décision], errHtml(), bkAfterSave(), bkBoot(), bkExport(), bkHist(), bkLs() (+9 more)

### Community 18 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 19 - "77_ana.js"
Cohesion: 0.16
Nodes (20): B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], D-v7.9 répartition, plateaux, surcharge [décision], F-outils Outils rangés et glossaire [fait v8.6.0], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), plSets(), anBody(), anEst() (+12 more)

### Community 20 - "renderHome"
Cohesion: 0.07
Nodes (52): B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), favList(), relDay(), skNext(), hcard(), icBox(), renderHome() (+44 more)

### Community 21 - "dataFix"
Cohesion: 0.33
Nodes (15): B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], dataFix(), VD_TEC, vdDate(), vdDV(), vdNum() (+7 more)

### Community 22 - "81_defi.js"
Cohesion: 0.27
Nodes (15): D-v8.3 bilans, comparaison, défis [décision], F-defis Défis personnalisés [fait v8.3.0], CH(), chCard(), chCur(), chEdit(), CHKD, chKind() (+7 more)

### Community 23 - "10_core6.js"
Cohesion: 0.07
Nodes (45): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test], B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, showHello() (+37 more)

### Community 24 - "Corrigés"
Cohesion: 0.04
Nodes (45): B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test], B-019 Réseau qui ne répond pas : l'appli installée restait blanche [corrigé v9.2.1] [test], B-023 Bandeau du bas : texte coupé sous le bouton [corrigé v9.2.1] [test], B-029 Calendrier : numéro du jour posé sur la tête du personnage [corrigé v9.3.0] [test] (+37 more)

### Community 25 - "trS"
Cohesion: 0.22
Nodes (18): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], render(), renderDetail(), plCell(), plCellLab(), plDayHtml(), plDone(), plExDone() (+10 more)

### Community 26 - "Décisions de Diego (à respecter)"
Cohesion: 0.07
Nodes (36): B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision] (+28 more)

### Community 27 - "Page"
Cohesion: 0.09
Nodes (11): graines(), main(), memes(), mesure(), moteur(), dit(), recu(), fini() (+3 more)

### Community 28 - "P"
Cohesion: 0.26
Nodes (5): P, pdfEnc(), pdfLen(), pdfTxt(), pdfW()

### Community 29 - "F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié]"
Cohesion: 0.23
Nodes (11): B-064 Dernier mot tapé perdu si l'appli est quittée aussitôt [corrigé v9.3.0] [test], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié], close(), PLAT, tard(), tardNow(), form(), s9Cancel() (+3 more)

### Community 30 - "68_graph.mjs"
Cohesion: 0.26
Nodes (20): axis(), curve(), draw(), drawBars(), drawLine(), FS(), goalLine(), grDates() (+12 more)

### Community 31 - "plMoveTo"
Cohesion: 0.19
Nodes (15): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], D-v7.7 planificateur [décision], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), plDgEnd() (+7 more)

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "78_recov.js"
Cohesion: 0.33
Nodes (10): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+2 more)

### Community 34 - "PLN"
Cohesion: 0.26
Nodes (19): D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Faits utiles [code], v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, drawForm(), drawPerf(), openForm() (+11 more)

### Community 35 - "v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)"
Cohesion: 0.29
Nodes (8): B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »), autoRecs(), s9Last(), s9Pick(), s9PickN(), s9RecAsk()

### Community 36 - "64_notes.js"
Cohesion: 0.06
Nodes (51): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir (+43 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.17
Nodes (21): grBars(), big(), filt(), first(), okF(), PER, places(), prBuckets() (+13 more)

### Community 38 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 39 - "chiffres.py"
Cohesion: 0.05
Nodes (70): B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], battus(), bilan(), carnet(), compare(), dates(), an(), mois() (+62 more)

### Community 41 - "88_coach.mjs"
Cohesion: 0.29
Nodes (7): D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-coach Rapport pour un coach [fait v8.8.0], cO, coachRange(), coachSheet(), CP, opt()

### Community 42 - "79_wod.js"
Cohesion: 0.30
Nodes (13): F-wod EMOM, AMRAP, For Time [fait v8.2.0], wodForm(), wodHtml(), WODK, wodN(), wodOf(), wodPanel(), wodParts() (+5 more)

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.20
Nodes (9): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-qualite Contrôle qualité avant de dire « terminé » (2026-12-23) [demande] [fait, non publié] (+1 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "chLt"
Cohesion: 0.43
Nodes (7): chBlob(), chCols(), chHairFront(), chHex(), chLt(), chLum(), chMix()

### Community 46 - "vdClean"
Cohesion: 0.33
Nodes (6): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], vdClean(), wipeAll()

### Community 47 - "robot.py"
Cohesion: 0.14
Nodes (6): contrastes(), Garde, graine(), lance(), parcours(), tailles()

### Community 48 - "route"
Cohesion: 0.20
Nodes (13): B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test], goTo(), countUp(), helpify(), miniSync(), plxTick(), renderTabs(), rollNum() (+5 more)

### Community 49 - "bkTx"
Cohesion: 0.47
Nodes (6): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], bkDb(), bkDel(), bkList(), bkPrune(), bkTx()

### Community 50 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.08
Nodes (24): B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques (+16 more)

### Community 51 - "exOf"
Cohesion: 0.50
Nodes (5): B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], addExercise(), exOf(), exVus(), addAll()

### Community 52 - "badgeList"
Cohesion: 0.32
Nodes (8): D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), ctxSnap(), renderBadges(), renderJacket(), jacketSvg()

### Community 53 - "lisible.py"
Cohesion: 0.18
Nodes (13): theme(), calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre() (+5 more)

### Community 57 - "Inventaire par onglet"
Cohesion: 0.16
Nodes (15): F-effort Effort RPE / RIR [fait v8.8.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-ouverture93 Ouverture de l'appli sans écran vide [fait, non publié], F-progres9 Progrès : 3 indicateurs [fait v9.0.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0] (+7 more)

### Community 58 - "61_seance9.js"
Cohesion: 0.10
Nodes (42): B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], perfSets(), S(), s9Card() (+34 more)

### Community 59 - "ouverture.py"
Cohesion: 0.14
Nodes (12): Serveur, clair(), ctx(), donnees(), film(), gardee(), Lent, muet() (+4 more)

### Community 60 - "72_tests.mjs"
Cohesion: 0.24
Nodes (15): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait, non publié], draft(), drop(), field(), graph(), keep() (+7 more)

### Community 61 - "tour921.py"
Cohesion: 0.23
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.29
Nodes (10): B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), loadExtra(), perfHas(), progList(), statSafe() (+2 more)

### Community 64 - "67_plan.js"
Cohesion: 0.09
Nodes (44): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-065 Corbeille touchée deux fois : deux lignes supprimées, sans « Annuler » [corrigé v9.3.0] [test], B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], v7.7.0 (28/11/2026) : PUBLIÉE (planificateur : programmes, séances prévues, prévu / réalisé, détail par série), v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plEd(), plActivate(), plAddX() (+36 more)

### Community 66 - "openSheet"
Cohesion: 0.15
Nodes (14): F-confidentialite Confidentialité et suppression complète [fait v8.5.0], openSheet(), bkImport(), pvHtml(), pvSheet(), wipeOk(), wipeSheet(), s9PastSheet() (+6 more)

### Community 67 - "Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression"
Cohesion: 0.29
Nodes (6): Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte, Tests obligatoires (Playwright `dev/t16.py` + nouveaux)

### Community 68 - "time"
Cohesion: 0.10
Nodes (15): attend(), date(), derniere(), ecart(), ecrans(), essai(), garde(), git() (+7 more)

### Community 69 - "celebrate"
Cohesion: 0.67
Nodes (4): confetti(), reward(), sWin(), celebrate()

### Community 72 - "toast"
Cohesion: 0.19
Nodes (20): B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], packData(), showOnb(), toast(), bkCount(), bkFromText(), bkParse() (+12 more)

### Community 73 - "bilData"
Cohesion: 0.17
Nodes (27): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bilans Bilans et comparaison de périodes [fait v8.3.0], pf1rm(), pfBW(), pfDelta() (+19 more)

### Community 74 - "B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test]"
Cohesion: 0.67
Nodes (3): B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test], B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test], checkUpd()

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 78 - "snack"
Cohesion: 0.19
Nodes (22): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait, non publié], F-records Records automatiques et objectifs [fait], boomMsg(), checkGoals(), goalCur() (+14 more)

### Community 80 - "app.js"
Cohesion: 0.09
Nodes (35): B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande de Diego (« une fois tout ça de fait oui publie la 9.2.1 »), addLink(), advHtml(), calStep(), dayTurn(), deloadInfo(), emHtml() (+27 more)

### Community 81 - "tmFin"
Cohesion: 0.31
Nodes (11): audioOn(), say(), sGo(), sTest(), sTick(), tmAct(), tmFin(), tmLoop5() (+3 more)

### Community 82 - "v6Init"
Cohesion: 0.36
Nodes (9): v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), measureDyn(), splash6(), splFin(), splHtml(), splKeep(), splTop(), tcSync() (+1 more)

### Community 83 - "save"
Cohesion: 0.16
Nodes (21): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande de Diego (« que tu publies la mise à jour de production »), actSheet(), delSession() (+13 more)

### Community 84 - "90_settings6.js"
Cohesion: 0.14
Nodes (30): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], curAcc(), curTh(), applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg() (+22 more)

### Community 94 - "concurrent_futures"
Cohesion: 0.21
Nodes (6): copie(), essai(), ouvre(), poids(), repos(), temps()

### Community 95 - "pickVoice"
Cohesion: 0.13
Nodes (15): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], Carnet de notes (v7.2, `src/js/64_notes.js`), F-voix Voix du minuteur [fait v7.2.0], Fonctionnalités, Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande) (+7 more)

### Community 98 - "60_form6.js"
Cohesion: 0.31
Nodes (6): drawMeta5(), drawMeta(), EG_C, egHtml(), feel6(), feel6r()

### Community 99 - "pieges.py"
Cohesion: 0.09
Nodes (14): Heure, Jour, casse(), chemins(), lot(), complet(), lire(), main() (+6 more)

### Community 100 - "exIdSync"
Cohesion: 0.48
Nodes (6): D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), exIdAlign(), exIdSync(), isObj(), newId()

## Knowledge Gaps
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `brain.py`, `ico`, `56_ill7.js`, `15_backup.js`, `61_voix.mjs`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `74_install.js`, `59_mobile9.js`, `80_timers6.js`, `14_sur.mjs`, `bkSnap`, `77_ana.js`, `renderHome`, `dataFix`, `81_defi.js`, `10_core6.js`, `trS`, `Décisions de Diego (à respecter)`, `P`, `68_graph.mjs`, `plMoveTo`, `78_recov.js`, `PLN`, `64_notes.js`, `70_prog.mjs`, `88_coach.mjs`, `79_wod.js`, `vdClean`, `route`, `bkTx`, `exOf`, `badgeList`, `Inventaire par onglet`, `61_seance9.js`, `72_tests.mjs`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `67_plan.js`, `openSheet`, `toast`, `bilData`, `snack`, `save`, `90_settings6.js`, `exIdSync`?**
  _High betweenness centrality (0.306) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 195 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05574229691876751 - nodes in this community are weakly interconnected._
- **Why does `secours()` connect `chiffres.py` to `brain.py`, `B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test]`, `F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié]`?**
  _High betweenness centrality (0.144) - this node is a cross-community bridge._
- **Are the 82 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 82 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.12264150943396226 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `plMoveTo` to `67_plan.js`, `PLN`, `56_ill7.js`, `qualite.py`, `80_timers6.js`, `tmFin`, `save`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._