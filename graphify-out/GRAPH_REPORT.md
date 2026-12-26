# Graph Report - Carnet  (2026-12-26)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2218 nodes · 6770 edges · 95 communities (84 shown, 11 thin omitted)
- Extraction: 65% EXTRACTED · 35% INFERRED · 0% AMBIGUOUS · INFERRED: 2396 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d20e71d0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- 79_lib.js
- ico
- 56_ill7.js
- openSheet
- 61_voix.mjs
- qualite.py
- 20_chars.js
- sessAnim
- 81_bilan.js
- trS
- 59_mobile9.js
- 62_nutri.js
- Décisions de Diego (à respecter)
- 80_timers6.js
- re
- json
- 64_notes.js
- surete.py
- 77_ana.js
- 66_mesures.js
- dataFix
- 10_core6.js
- myChar
- Corrigés
- plSt
- renderHome
- time
- Navigateur
- save
- 68_graph.mjs
- 85_share6.js
- sw.js
- 79_wod.js
- 90_settings6.js
- 62_nutri9.js
- 82_find.js
- 70_prog.mjs
- P
- chiffres.py
- recEv
- submitForm
- checkGoals
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- 67_plan.js
- saveTests
- robot.py
- route
- 50_rewards6.js
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- Architecture
- r1
- lisible.py
- 94_dict.js
- session_start.sh
- 58_foods.js
- openSheet
- PLN
- ouverture.py
- secours
- tour921.py
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- css_mort.py
- voix921.py
- PROMPT-REFONTE-9.md
- 61_seance9.js
- main
- time
- Carnet de séances : instructions pour Claude Code
- pieges.py
- LISEZMOI.md
- exIdSync
- mobile91/common.py
- exOf
- mobile92/LISEZMOI.md
- État du projet
- 60_voixmots.mjs
- fxDraw
- moteur
- app.js
- build.py
- v6Init
- Inventaire par onglet
- illDay
- ref_app
- lbReplSheet
- 60_form6.js
- Bugs
- afterAdd
- lbTy
- concurrent_futures
- pieges.py

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 196 edges
2. `Corrigés` - 114 edges
3. `save()` - 84 edges
4. `ico()` - 83 edges
5. `trS()` - 70 edges
6. `openSheet()` - 51 edges
7. `Inventaire par onglet` - 50 edges
8. `toast()` - 49 edges
9. `SP()` - 47 edges
10. `charSvg()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `v7.5.0 (28/11/2026) : PUBLIÉE (compléments alimentaires : cycles, routine, rappels, calendrier, historique)` --references--> `spIcsState()`  [INFERRED]
  dev/PLAN.md → dev/src/js/63_suppn.js
- `B-061 « Annuler » effaçait la récupération d'un autre jour [corrigé v9.3.0] [test]` --references--> `annule()`  [INFERRED]
  dev/brain/BUGS.md → dev/tools/surete.py
- `B-051 « Remplacer » annonçait une sauvegarde automatique même quand elle était impossible [corrigé v9.3.0] [test]` --references--> `sansbase()`  [INFERRED]
  dev/brain/BUGS.md → dev/tools/surete.py
- `B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test]` --references--> `applyAcc()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/10_core6.js

## Import Cycles
- None detected.

## Communities (95 total, 11 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.13
Nodes (33): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+25 more)

### Community 1 - "79_lib.js"
Cohesion: 0.16
Nodes (27): B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test], B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], renderGuideList(), showGuide(), exFix(), exPris() (+19 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (151): B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], ico(), SP(), SP_OK, spAdd() (+143 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.14
Nodes (49): F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), v7.3.0 (27/11/2026) : PUBLIÉE (répétition au toucher, hip thrust, coupe, veste de saison, badges), mascRep(), i7(), I7ALT, I7APPLE, i7bandSvg() (+41 more)

### Community 4 - "openSheet"
Cohesion: 0.05
Nodes (92): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], D-v7.6 évolution majeure par étapes, pas de cloud [décision], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision] (+84 more)

### Community 5 - "61_voix.mjs"
Cohesion: 0.16
Nodes (28): F-voix921 Dicter sa séance [fait v9.2.1], draw(), fail(), glued(), halt(), index(), kbd(), keep (+20 more)

### Community 6 - "qualite.py"
Cohesion: 0.09
Nodes (25): Construire, tester, vérifier, abime(), chiffres(), code(), construit(), fautes(), fin(), images() (+17 more)

### Community 7 - "20_chars.js"
Cohesion: 0.14
Nodes (45): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE (+37 more)

### Community 8 - "sessAnim"
Cohesion: 0.31
Nodes (21): B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], deMot(), fitTxt(), rrect(), svgImg(), shownName(), charImg(), drawScene() (+13 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.14
Nodes (28): B-070 « Comparer deux périodes » : barres invisibles [corrigé v9.3.0] [test], B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], D-v8.3 bilans, comparaison, défis [décision], exportCSV(), bilAv(), bilDays(), bilDraw() (+20 more)

### Community 10 - "trS"
Cohesion: 0.16
Nodes (24): Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], B-092 Version anglaise : des petits textes restaient en français [corrigé v9.3.0] [test], F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0], dateNames(), dictNE(), dnCache, DNE (+16 more)

### Community 11 - "59_mobile9.js"
Cohesion: 0.13
Nodes (25): B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, hap9(), keep(), m9Dec(), m9En() (+17 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.16
Nodes (27): B-032 Textes coupés ou chevauchés sur petit écran et en anglais [corrigé v9.3.0] [test], fitHead(), setHead(), dayHas(), dayTot(), itName(), itQty(), itv() (+19 more)

### Community 13 - "Décisions de Diego (à respecter)"
Cohesion: 0.06
Nodes (46): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+38 more)

### Community 14 - "80_timers6.js"
Cohesion: 0.18
Nodes (24): F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Dernières tâches (plus récentes d'abord), v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »), tmStart(), wakeOn(), s9FromTimer(), finSum6(), stairs6() (+16 more)

### Community 15 - "re"
Cohesion: 0.11
Nodes (20): found(), impossibles(), is_ui(), literals(), load_dict(), no_emo(), ouvrir(), phrases() (+12 more)

### Community 16 - "json"
Cohesion: 0.08
Nodes (8): missing(), norm(), _dd(), mk(), one(), DD(), open_dev(), seed()

### Community 17 - "64_notes.js"
Cohesion: 0.06
Nodes (51): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir (+43 more)

### Community 18 - "surete.py"
Cohesion: 0.26
Nodes (20): B-065 Corbeille touchée deux fois : deux lignes supprimées, sans « Annuler » [corrigé v9.3.0] [test], donnees(), annule(), cas(), coupee(), ctx(), double(), doigt() (+12 more)

### Community 19 - "77_ana.js"
Cohesion: 0.17
Nodes (19): B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), plSets(), anBody(), anEst(), ANG (+11 more)

### Community 20 - "66_mesures.js"
Cohesion: 0.13
Nodes (32): B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], Mesures (v7.2, `src/js/66_mesures.js`), v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), relDay(), bwRefresh(), bwSheet(), bwSorted() (+24 more)

### Community 21 - "dataFix"
Cohesion: 0.26
Nodes (18): B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], dataFix(), VD_TEC, vdClean() (+10 more)

### Community 22 - "10_core6.js"
Cohesion: 0.07
Nodes (51): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, v7.1.0 (27/11/2026) : système central d'illustrations de saison, calendrier en scènes, mesures, carnet nutrition, AMB (+43 more)

### Community 23 - "myChar"
Cohesion: 0.43
Nodes (7): renderStats(), wStreak(), wStreakFrom(), myChar(), flame(), stickMake(), stickSheet()

### Community 24 - "Corrigés"
Cohesion: 0.04
Nodes (52): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test] (+44 more)

### Community 25 - "plSt"
Cohesion: 0.13
Nodes (25): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée) (+17 more)

### Community 26 - "renderHome"
Cohesion: 0.18
Nodes (17): F-accueil Accueil immersif [fait v7.2.0], v7.2.0 (27/11/2026) : PUBLIÉE, skNext(), animRings(), hcard(), HCARDS, hdr6(), homeMsg() (+9 more)

### Community 27 - "time"
Cohesion: 0.11
Nodes (7): graines(), main(), memes(), mesure(), Page, parcours(), python()

### Community 29 - "save"
Cohesion: 0.12
Nodes (39): B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], F-defis Défis personnalisés [fait v8.3.0], actSheet(), addExercise(), calStep() (+31 more)

### Community 30 - "68_graph.mjs"
Cohesion: 0.15
Nodes (30): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], axis(), curve(), draw(), drawBars(), drawLine(), FS() (+22 more)

### Community 31 - "85_share6.js"
Cohesion: 0.22
Nodes (16): v6.2.0 (26/11/2026) : PUBLIÉE, i7fam(), albumCard(), albumTitle(), EXFAM, exFam(), EXVB, FMT6 (+8 more)

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "79_wod.js"
Cohesion: 0.17
Nodes (22): Architecture, Modules importants, B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], loadExtra(), v6Load(), S() (+14 more)

### Community 34 - "90_settings6.js"
Cohesion: 0.07
Nodes (55): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], Carnet de notes (v7.2, `src/js/64_notes.js`), F-installation Installation, partage, iPhone et Android [fait v7.4.0], Fonctionnalités, iPhone et Android, installation, partage (v7.4), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande) (+47 more)

### Community 35 - "62_nutri9.js"
Cohesion: 0.19
Nodes (18): n9Alias(), n9Calc(), n9Draw(), n9Food(), n9Go(), n9Item(), n9Norm(), n9Parse() (+10 more)

### Community 36 - "82_find.js"
Cohesion: 0.22
Nodes (15): B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdAn(), fdDate(), fdDraw(), fdHay() (+7 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.16
Nodes (23): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], grBars(), big(), evo(), filt(), first(), okF(), PER (+15 more)

### Community 38 - "P"
Cohesion: 0.26
Nodes (5): P, pdfEnc(), pdfLen(), pdfTxt(), pdfW()

### Community 39 - "chiffres.py"
Cohesion: 0.12
Nodes (28): battus(), bilan(), carnet(), compare(), dates(), an(), mois(), duree() (+20 more)

### Community 40 - "recEv"
Cohesion: 0.22
Nodes (9): B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], bilanData(), recEv(), countUp(), rollNum(), mascState(), recs(), showBilan() (+1 more)

### Community 41 - "submitForm"
Cohesion: 0.11
Nodes (26): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Faits utiles [code], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression (+18 more)

### Community 42 - "checkGoals"
Cohesion: 0.26
Nodes (15): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait, non publié], F-records Records automatiques et objectifs [fait], boomMsg(), checkGoals(), goalCur(), goalKeep() (+7 more)

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.20
Nodes (9): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-qualite Contrôle qualité avant de dire « terminé » (2026-12-23) [demande] [fait, non publié] (+1 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "67_plan.js"
Cohesion: 0.12
Nodes (29): plEd(), plChanged(), plCmp(), plDaysTxt(), plDiff(), PLDN, plDrDel(), plDrGet() (+21 more)

### Community 46 - "saveTests"
Cohesion: 0.24
Nodes (16): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait, non publié], draft(), drop(), field(), graph(), keep() (+8 more)

### Community 47 - "robot.py"
Cohesion: 0.14
Nodes (6): contrastes(), Garde, graine(), lance(), parcours(), tailles()

### Community 48 - "route"
Cohesion: 0.19
Nodes (13): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test], closeCtx(), helpify(), miniSync(), plxTick(), renderTabs(), route() (+5 more)

### Community 49 - "50_rewards6.js"
Cohesion: 0.23
Nodes (15): B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], confetti(), reward(), sWin(), celebrate(), chalCard(), chalLab(), chalPick() (+7 more)

### Community 50 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.10
Nodes (20): Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé, v7.0.0 (26/11/2026) : accueil minimaliste, univers de saison, module Nutrition (+12 more)

### Community 51 - "Architecture"
Cohesion: 0.50
Nodes (3): Architecture, Publier (seulement avec l'accord de Diego), Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1]

### Community 52 - "r1"
Cohesion: 0.21
Nodes (15): n9Add(), n9Html(), n9Qty(), n9Row(), gfmt(), nDayW(), nl7x(), nPush() (+7 more)

### Community 53 - "lisible.py"
Cohesion: 0.18
Nodes (13): theme(), calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre() (+5 more)

### Community 57 - "openSheet"
Cohesion: 0.33
Nodes (8): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], pvHtml(), pvSheet(), wipeAll(), wipeOk(), wipeSheet()

### Community 58 - "PLN"
Cohesion: 0.18
Nodes (26): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-planificateur Planificateur [fait v7.7.0], v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plAct(), plActivate() (+18 more)

### Community 59 - "ouverture.py"
Cohesion: 0.15
Nodes (13): eg(), clair(), ctx(), donnees(), film(), gardee(), Lent, muet() (+5 more)

### Community 60 - "secours"
Cohesion: 0.20
Nodes (6): B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test], B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test], checkUpd(), bientot(), secours(), arrive()

### Community 61 - "tour921.py"
Cohesion: 0.25
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "css_mort.py"
Cohesion: 0.33
Nodes (6): anime(), coupe(), noms(), traite(), utile(), vivant()

### Community 64 - "voix921.py"
Cohesion: 0.51
Nodes (10): android(), dictee(), form(), ok(), opn(), pannes(), run(), sans() (+2 more)

### Community 66 - "61_seance9.js"
Cohesion: 0.09
Nodes (45): B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], goTo(), perfSets(), s9Card(), s9Copy(), s9Day() (+37 more)

### Community 67 - "main"
Cohesion: 0.24
Nodes (7): assez(), bilan(), empreinte(), lit(), main(), fait(), note()

### Community 68 - "time"
Cohesion: 0.06
Nodes (23): copie(), fichiers(), Muet, Serveur, site(), copie(), essai(), attend() (+15 more)

### Community 69 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 70 - "pieges.py"
Cohesion: 0.25
Nodes (9): complet(), lire(), main(), nom(), ouvre(), page(), piege(), pose() (+1 more)

### Community 72 - "exIdSync"
Cohesion: 0.48
Nodes (6): D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), exIdAlign(), exIdSync(), isObj(), newId()

### Community 73 - "mobile91/common.py"
Cohesion: 0.33
Nodes (6): DD(), open_dev(), seed(), tap(), editor(), form_drag()

### Community 74 - "exOf"
Cohesion: 0.23
Nodes (12): B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), exOf(), exVus(), plAddX() (+4 more)

### Community 76 - "État du projet"
Cohesion: 0.29
Nodes (6): En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`), Prochaines étapes proposées, Reprise rapide, État du projet

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 78 - "fxDraw"
Cohesion: 0.17
Nodes (25): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], D-v7.8 mode séance, analyse par exercice [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bilans Bilans et comparaison de périodes [fait v8.3.0], pf1rm(), pfBW(), pfDelta() (+17 more)

### Community 79 - "moteur"
Cohesion: 0.60
Nodes (4): moteur(), dit(), recu(), fini()

### Community 80 - "app.js"
Cohesion: 0.07
Nodes (54): B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test], v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande de Diego (« une fois tout ça de fait oui publie la 9.2.1 »), addLink(), advHtml(), audioOn(), dayTurn(), deloadInfo() (+46 more)

### Community 82 - "v6Init"
Cohesion: 0.23
Nodes (15): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), perfHas(), progList(), statSafe(), measureDyn() (+7 more)

### Community 83 - "Inventaire par onglet"
Cohesion: 0.11
Nodes (22): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-effort Effort RPE / RIR [fait v8.8.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-ouverture93 Ouverture de l'appli sans écran vide [fait, non publié] (+14 more)

### Community 84 - "illDay"
Cohesion: 0.67
Nodes (4): D-v7.1 système saison × activité [décision], F-calendrier Calendrier mois et semaine [fait v7.1.0], illDay(), illTile()

### Community 86 - "ref_app"
Cohesion: 0.40
Nodes (4): F-outils Outils rangés et glossaire [fait v8.6.0], glHtml(), GLOSS, glSheet()

### Community 87 - "lbReplSheet"
Cohesion: 0.50
Nodes (4): lbAltHtml(), lbChips(), lbReplSheet(), lbRpHtml()

### Community 88 - "60_form6.js"
Cohesion: 0.31
Nodes (6): drawMeta5(), drawMeta(), EG_C, egHtml(), feel6(), feel6r()

### Community 90 - "afterAdd"
Cohesion: 0.42
Nodes (8): v6Saved(), afterAdd(), helloPick(), MSG, msg2(), msg(), msgBank(), msgFill()

### Community 93 - "lbTy"
Cohesion: 0.28
Nodes (18): mgOf(), perfTxt(), tipsFor(), anMap(), lbAlts(), lbCard(), lbCat(), lbDif() (+10 more)

### Community 98 - "concurrent_futures"
Cohesion: 0.36
Nodes (4): ouvre(), poids(), repos(), temps()

### Community 99 - "pieges.py"
Cohesion: 0.13
Nodes (5): Heure, Jour, casse(), chemins(), lot()

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `79_wod.js` to `79_lib.js`, `ico`, `56_ill7.js`, `openSheet`, `61_voix.mjs`, `20_chars.js`, `81_bilan.js`, `59_mobile9.js`, `Décisions de Diego (à respecter)`, `80_timers6.js`, `64_notes.js`, `77_ana.js`, `66_mesures.js`, `dataFix`, `10_core6.js`, `myChar`, `plSt`, `renderHome`, `save`, `68_graph.mjs`, `85_share6.js`, `90_settings6.js`, `82_find.js`, `70_prog.mjs`, `P`, `submitForm`, `checkGoals`, `67_plan.js`, `saveTests`, `route`, `openSheet`, `PLN`, `61_seance9.js`, `exIdSync`, `exOf`, `fxDraw`, `app.js`, `Inventaire par onglet`, `lbReplSheet`, `afterAdd`, `lbTy`?**
  _High betweenness centrality (0.265) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 195 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12585034013605442 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `80_timers6.js` to `qualite.py`, `État du projet`, `app.js`, `Inventaire par onglet`, `plSt`, `PLN`, `save`?**
  _High betweenness centrality (0.140) - this node is a cross-community bridge._
- **Are the 72 inferred relationships involving `save()` (e.g. with `B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test]` and `B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test]`) actually correct?**
  _`save()` has 72 INFERRED edges - model-reasoned connections that need verification._
- **Should `ico` be split into smaller, more focused modules?**
  _Cohesion score 0.05865102639296188 - nodes in this community are weakly interconnected._
- **Why does `webkit()` connect `qualite.py` to `80_timers6.js`, `re`?**
  _High betweenness centrality (0.137) - this node is a cross-community bridge._