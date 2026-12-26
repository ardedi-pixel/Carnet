# Graph Report - Carnet  (2026-12-26)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2215 nodes · 6754 edges · 94 communities (84 shown, 10 thin omitted)
- Extraction: 65% EXTRACTED · 35% INFERRED · 0% AMBIGUOUS · INFERRED: 2387 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fd47a27c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- ico
- 56_ill7.js
- 15_backup.js
- charSvg
- qualite.py
- 20_chars.js
- trS
- 81_bilan.js
- webkit.py
- 59_mobile9.js
- 62_nutri.js
- 80_timers6.js
- 14_sur.mjs
- re
- json
- 82_find.js
- 66_mesures.js
- 77_ana.js
- 90_settings6.js
- dataFix
- 81_defi.js
- 10_core6.js
- Corrigés
- 67_plan.js
- Décisions depuis la v8.8.0
- surete.py
- toast
- main
- 68_graph.mjs
- render
- sw.js
- 79_wod.js
- P
- home72
- phrases.js
- 70_prog.mjs
- w72
- chiffres.py
- 64_notes.js
- 78_recov.js
- css_mort.py
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- plPick
- CoachOS, page « TNF Coaching App » (lue le 2026-12-05)
- robot.py
- route
- 50_rewards6.js
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- État du projet
- Décisions de Diego (à respecter)
- lisible.py
- 94_dict.js
- session_start.sh
- 58_foods.js
- celebrate
- 61_seance9.js
- ouverture.py
- 72_tests.mjs
- tour921.py
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- plSave
- PROMPT-REFONTE-9.md
- 16_priv.mjs
- drawForm
- time
- bkMerge
- pieges.py
- LISEZMOI.md
- voix921.py
- exNotesHtml
- s9FromRun
- mobile92/LISEZMOI.md
- skTap
- 60_voixmots.mjs
- submitForm
- 70_stats6.js
- app.js
- v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)
- v6Init
- Bugs
- 89_crypt.mjs
- build.py
- afterAdd
- 57_season7.js
- plMoveTo
- concurrent_futures
- pieges.py
- exIdSync

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 196 edges
2. `Corrigés` - 114 edges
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
- `Minuteur (v7.4)` --references--> `tmRestore()`  [INFERRED]
  dev/brain/FEATURES.md → dev/src/js/80_timers6.js
- `B-093 « Défi de octobre », « Test max de avril », « La séance de Émilie » [corrigé v9.3.0] [test]` --references--> `deMot()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/app.js
- `B-061 « Annuler » effaçait la récupération d'un autre jour [corrigé v9.3.0] [test]` --references--> `annule()`  [INFERRED]
  dev/brain/BUGS.md → dev/tools/surete.py
- `B-051 « Remplacer » annonçait une sauvegarde automatique même quand elle était impossible [corrigé v9.3.0] [test]` --references--> `sansbase()`  [INFERRED]
  dev/brain/BUGS.md → dev/tools/surete.py

## Import Cycles
- None detected.

## Communities (94 total, 10 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.13
Nodes (33): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+25 more)

### Community 1 - "Modules importants"
Cohesion: 0.13
Nodes (46): B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], mgOf(), perfTxt(), renderGuideList(), showGuide(), tipsFor() (+38 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (150): B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], ico(), SP(), SP_OK, spAdd() (+142 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.09
Nodes (69): D-v7.1 système saison × activité [décision], D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), v7.1.0 (27/11/2026) : système central d'illustrations de saison, calendrier en scènes, mesures, carnet nutrition, v7.3.0 (27/11/2026) : PUBLIÉE (répétition au toucher, hip thrust, coupe, veste de saison, badges), curTh() (+61 more)

### Community 4 - "15_backup.js"
Cohesion: 0.17
Nodes (28): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], bkAfterLoad(), bkAfterSave(), bkApply(), bkBoot(), bkCopie(), bkDb(), bkDel() (+20 more)

### Community 5 - "charSvg"
Cohesion: 0.28
Nodes (25): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], chAnimalEyes(), charAnim(), charSvg(), chBeanieAnimal(), chBeanieHuman(), chC(), chDk() (+17 more)

### Community 6 - "qualite.py"
Cohesion: 0.09
Nodes (25): Construire, tester, vérifier, abime(), chiffres(), code(), construit(), fautes(), fin(), images() (+17 more)

### Community 7 - "20_chars.js"
Cohesion: 0.11
Nodes (26): CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE, CH_SHIRT (+18 more)

### Community 8 - "trS"
Cohesion: 0.06
Nodes (79): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+71 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.10
Nodes (44): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-070 « Comparer deux périodes » : barres invisibles [corrigé v9.3.0] [test], B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bilans Bilans et comparaison de périodes [fait v8.3.0], exportCSV() (+36 more)

### Community 10 - "webkit.py"
Cohesion: 0.19
Nodes (6): graines(), moteur(), dit(), recu(), fini(), python()

### Community 11 - "59_mobile9.js"
Cohesion: 0.11
Nodes (28): B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], B-064 Dernier mot tapé perdu si l'appli est quittée aussitôt [corrigé v9.3.0] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, hap9(), keep(), m9Dec(), m9En() (+20 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (59): B-032 Textes coupés ou chevauchés sur petit écran et en anglais [corrigé v9.3.0] [test], fitHead(), setHead(), n9Add(), n9Alias(), n9Calc(), n9Draw(), n9Food() (+51 more)

### Community 13 - "80_timers6.js"
Cohesion: 0.18
Nodes (22): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], tmStart(), wakeOn(), finSum6(), stairs6(), tm6Post(), tmAdj() (+14 more)

### Community 14 - "14_sur.mjs"
Cohesion: 0.16
Nodes (24): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié], load(), packData(), save(), abimeKeep() (+16 more)

### Community 15 - "re"
Cohesion: 0.10
Nodes (21): found(), impossibles(), is_ui(), literals(), load_dict(), no_emo(), ouvrir(), phrases() (+13 more)

### Community 16 - "json"
Cohesion: 0.08
Nodes (8): missing(), norm(), _dd(), mk(), one(), DD(), open_dev(), seed()

### Community 17 - "82_find.js"
Cohesion: 0.22
Nodes (15): B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdAn(), fdDate(), fdDraw(), fdHay() (+7 more)

### Community 18 - "66_mesures.js"
Cohesion: 0.21
Nodes (18): B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test], Mesures (v7.2, `src/js/66_mesures.js`), mzChart(), mzD(), mzDl(), mzEdit(), MZF, mzFmt() (+10 more)

### Community 19 - "77_ana.js"
Cohesion: 0.21
Nodes (20): Modules importants, B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], D-v7.9 répartition, plateaux, surcharge [décision], F-propositions Propositions de charge [fait v7.9.0, v8.8.0], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), anBody(), anEst() (+12 more)

### Community 20 - "90_settings6.js"
Cohesion: 0.06
Nodes (59): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], Carnet de notes (v7.2, `src/js/64_notes.js`), F-effort Effort RPE / RIR [fait v8.8.0], F-installation Installation, partage, iPhone et Android [fait v7.4.0], Fonctionnalités, iPhone et Android, installation, partage (v7.4), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`) (+51 more)

### Community 21 - "dataFix"
Cohesion: 0.26
Nodes (18): B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], dataFix(), VD_TEC, vdClean() (+10 more)

### Community 22 - "81_defi.js"
Cohesion: 0.16
Nodes (24): B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], D-v8.2 fiches, remplacements, poids du corps, formats [décision], D-v8.3 bilans, comparaison, défis [décision], F-defis Défis personnalisés [fait v8.3.0], F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], addExercise(), exOf(), snack() (+16 more)

### Community 23 - "10_core6.js"
Cohesion: 0.08
Nodes (37): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, showHello() (+29 more)

### Community 24 - "Corrigés"
Cohesion: 0.04
Nodes (46): B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test], B-019 Réseau qui ne répond pas : l'appli installée restait blanche [corrigé v9.2.1] [test], B-023 Bandeau du bas : texte coupé sous le bouton [corrigé v9.2.1] [test] (+38 more)

### Community 25 - "67_plan.js"
Cohesion: 0.14
Nodes (28): plActivate(), plChanged(), plCmp(), plDaysTxt(), PLDN, plDrGet(), plDrop(), plEdDraw() (+20 more)

### Community 26 - "Décisions depuis la v8.8.0"
Cohesion: 0.12
Nodes (16): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+8 more)

### Community 27 - "surete.py"
Cohesion: 0.05
Nodes (29): donnees(), annule(), cas(), bientot(), coupee(), ctx(), double(), doigt() (+21 more)

### Community 28 - "toast"
Cohesion: 0.26
Nodes (14): B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], showOnb(), toast(), bkCount(), bkFromText(), bkParse(), bkPick(), bkPreview() (+6 more)

### Community 29 - "main"
Cohesion: 0.24
Nodes (7): assez(), bilan(), empreinte(), lit(), main(), fait(), note()

### Community 30 - "68_graph.mjs"
Cohesion: 0.25
Nodes (21): axis(), curve(), draw(), drawBars(), drawLine(), FS(), goalLine(), grBars() (+13 more)

### Community 31 - "render"
Cohesion: 0.24
Nodes (17): F-calendrier Calendrier mois et semaine [fait v7.1.0], calStep(), render(), renderDetail(), i7fam(), illDay(), illTile(), plCell() (+9 more)

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "79_wod.js"
Cohesion: 0.14
Nodes (23): F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-outils Outils rangés et glossaire [fait v8.6.0], F-ouverture93 Ouverture de l'appli sans écran vide [fait, non publié], F-progres9 Progrès : 3 indicateurs [fait v9.0.0], F-wod EMOM, AMRAP, For Time [fait v8.2.0] (+15 more)

### Community 34 - "P"
Cohesion: 0.26
Nodes (5): P, pdfEnc(), pdfLen(), pdfTxt(), pdfW()

### Community 35 - "home72"
Cohesion: 0.22
Nodes (13): F-accueil Accueil immersif [fait v7.2.0], v7.2.0 (27/11/2026) : PUBLIÉE, animRings(), HCARDS, hdr6(), homeMsg(), mascSay(), mascScene() (+5 more)

### Community 36 - "phrases.js"
Cohesion: 0.19
Nodes (15): acorn, chaine(), F, feuilles(), fs, lire(), liste(), mots() (+7 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.14
Nodes (29): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], big(), evo(), filt(), first(), okF(), PER, places() (+21 more)

### Community 38 - "w72"
Cohesion: 0.26
Nodes (12): F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), bwSheet(), bwSorted(), mzDelta(), sgn(), spark7(), waistSorted() (+4 more)

### Community 39 - "chiffres.py"
Cohesion: 0.09
Nodes (34): battus(), bilan(), carnet(), compare(), dates(), an(), mois(), duree() (+26 more)

### Community 40 - "64_notes.js"
Cohesion: 0.24
Nodes (11): exNotes(), nbDate(), nbGrow(), nbMatch(), NCATS, NCN, noteCard(), noteSave() (+3 more)

### Community 41 - "78_recov.js"
Cohesion: 0.33
Nodes (10): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+2 more)

### Community 42 - "css_mort.py"
Cohesion: 0.33
Nodes (6): anime(), coupe(), noms(), traite(), utile(), vivant()

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.20
Nodes (9): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-qualite Contrôle qualité avant de dire « terminé » (2026-12-23) [demande] [fait, non publié] (+1 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "plPick"
Cohesion: 0.27
Nodes (13): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, s9Touched(), plAct(), plFormClear() (+5 more)

### Community 46 - "CoachOS, page « TNF Coaching App » (lue le 2026-12-05)"
Cohesion: 0.22
Nodes (8): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre

### Community 47 - "robot.py"
Cohesion: 0.14
Nodes (6): contrastes(), Garde, graine(), lance(), parcours(), tailles()

### Community 48 - "route"
Cohesion: 0.16
Nodes (15): B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test], B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test], actSheet(), goTo(), onbGo(), closeCtx(), ctxMenu(), helpify() (+7 more)

### Community 49 - "50_rewards6.js"
Cohesion: 0.18
Nodes (19): B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], noRestRun(), relDay(), skNext(), hcard(), icBox(), renderHome(), bwRefresh() (+11 more)

### Community 50 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.08
Nodes (25): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être) (+17 more)

### Community 51 - "État du projet"
Cohesion: 0.29
Nodes (6): En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`), Prochaines étapes proposées, Reprise rapide, État du projet

### Community 52 - "Décisions de Diego (à respecter)"
Cohesion: 0.11
Nodes (18): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.6 évolution majeure par étapes, pas de cloud [décision], D-v7.8 mode séance, analyse par exercice [décision], D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision] (+10 more)

### Community 53 - "lisible.py"
Cohesion: 0.18
Nodes (13): theme(), calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre() (+5 more)

### Community 57 - "celebrate"
Cohesion: 0.33
Nodes (7): confetti(), reward(), sWin(), countUp(), rollNum(), celebrate(), DEC()

### Community 58 - "61_seance9.js"
Cohesion: 0.05
Nodes (81): B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], F-voix921 Dicter sa séance [fait v9.2.1], close(), perfSets() (+73 more)

### Community 59 - "ouverture.py"
Cohesion: 0.15
Nodes (13): eg(), clair(), ctx(), donnees(), film(), gardee(), Lent, muet() (+5 more)

### Community 60 - "72_tests.mjs"
Cohesion: 0.24
Nodes (16): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait, non publié], draft(), drop(), field(), graph(), keep() (+8 more)

### Community 61 - "tour921.py"
Cohesion: 0.23
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.13
Nodes (18): Architecture, Architecture, Publier (seulement avec l'accord de Diego), Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0] (+10 more)

### Community 64 - "plSave"
Cohesion: 0.18
Nodes (18): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plAddX(), plBoot(), plDow(), plEnd() (+10 more)

### Community 66 - "16_priv.mjs"
Cohesion: 0.18
Nodes (14): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], openSheet(), bkImport(), pvHtml(), pvSheet(), wipeAll() (+6 more)

### Community 67 - "drawForm"
Cohesion: 0.13
Nodes (21): F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Faits utiles [code], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte (+13 more)

### Community 68 - "time"
Cohesion: 0.07
Nodes (22): copie(), fichiers(), Muet, Serveur, site(), copie(), essai(), attend() (+14 more)

### Community 69 - "bkMerge"
Cohesion: 0.48
Nodes (7): bkByDate(), bkById(), bkDiff(), bkJ(), bkMerge(), bkTs(), bkUnion()

### Community 70 - "pieges.py"
Cohesion: 0.25
Nodes (9): complet(), lire(), main(), nom(), ouvre(), page(), piege(), pose() (+1 more)

### Community 72 - "voix921.py"
Cohesion: 0.51
Nodes (10): android(), dictee(), form(), ok(), opn(), pannes(), run(), sans() (+2 more)

### Community 73 - "exNotesHtml"
Cohesion: 0.70
Nodes (4): F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], noteOpen(), exNotesHtml(), exNotesOf()

### Community 74 - "s9FromRun"
Cohesion: 0.50
Nodes (4): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande de Diego (« que tu publies la mise à jour de production »), lvBoot(), s9FromRun()

### Community 76 - "skTap"
Cohesion: 0.26
Nodes (14): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], rowSel(), renderSkills(), skBar(), skCur() (+6 more)

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 78 - "submitForm"
Cohesion: 0.14
Nodes (28): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait, non publié], F-records Records automatiques et objectifs [fait] (+20 more)

### Community 79 - "70_stats6.js"
Cohesion: 0.15
Nodes (14): B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], badgeList(), ctxSnap(), favList(), recEv(), mascState(), recs(), bestIn() (+6 more)

### Community 80 - "app.js"
Cohesion: 0.09
Nodes (38): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], addLink(), advHtml(), deloadInfo(), emHtml(), emPrev(), exportPDF() (+30 more)

### Community 81 - "v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)"
Cohesion: 0.19
Nodes (16): B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »), audioOn(), autoRecs(), say(), sGo(), sTest(), sTick() (+8 more)

### Community 82 - "v6Init"
Cohesion: 0.21
Nodes (14): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test], B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test], v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), checkUpd(), renderTabs(), sheetDrag(), splash6() (+6 more)

### Community 84 - "89_crypt.mjs"
Cohesion: 0.33
Nodes (10): B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], shareFile(), bkExport(), bkSorti(), b64(), ckDec(), ckEnc() (+2 more)

### Community 90 - "afterAdd"
Cohesion: 0.42
Nodes (8): v6Saved(), afterAdd(), helloPick(), MSG, msg2(), msg(), msgBank(), msgFill()

### Community 92 - "57_season7.js"
Cohesion: 0.22
Nodes (9): B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test], seaTop(), svgUrl(), fx7P, fx7Step(), fx7Sync(), SEA7, sea7Css() (+1 more)

### Community 97 - "plMoveTo"
Cohesion: 0.16
Nodes (14): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée) (+6 more)

### Community 98 - "concurrent_futures"
Cohesion: 0.36
Nodes (4): ouvre(), poids(), repos(), temps()

### Community 99 - "pieges.py"
Cohesion: 0.13
Nodes (5): Heure, Jour, casse(), chemins(), lot()

### Community 100 - "exIdSync"
Cohesion: 0.48
Nodes (6): D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), exIdAlign(), exIdSync(), isObj(), newId()

## Knowledge Gaps
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `77_ana.js` to `Modules importants`, `ico`, `56_ill7.js`, `15_backup.js`, `charSvg`, `20_chars.js`, `trS`, `81_bilan.js`, `59_mobile9.js`, `80_timers6.js`, `14_sur.mjs`, `82_find.js`, `66_mesures.js`, `90_settings6.js`, `dataFix`, `81_defi.js`, `10_core6.js`, `67_plan.js`, `toast`, `68_graph.mjs`, `render`, `79_wod.js`, `P`, `home72`, `70_prog.mjs`, `w72`, `78_recov.js`, `plPick`, `route`, `50_rewards6.js`, `Décisions de Diego (à respecter)`, `61_seance9.js`, `72_tests.mjs`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `plSave`, `16_priv.mjs`, `drawForm`, `bkMerge`, `exNotesHtml`, `s9FromRun`, `skTap`, `submitForm`, `70_stats6.js`, `app.js`, `89_crypt.mjs`, `afterAdd`, `57_season7.js`, `plMoveTo`, `exIdSync`?**
  _High betweenness centrality (0.281) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 195 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12585034013605442 - nodes in this community are weakly interconnected._
- **Why does `secours()` connect `surete.py` to `v6Init`, `14_sur.mjs`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`?**
  _High betweenness centrality (0.167) - this node is a cross-community bridge._
- **Are the 82 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 82 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.1276595744680851 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `plPick` to `plSave`, `plMoveTo`, `drawForm`, `qualite.py`, `80_timers6.js`, `submitForm`, `v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)`, `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)`, `État du projet`?**
  _High betweenness centrality (0.109) - this node is a cross-community bridge._