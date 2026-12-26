# Graph Report - Carnet  (2026-12-26)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2225 nodes · 6796 edges · 88 communities (78 shown, 10 thin omitted)
- Extraction: 65% EXTRACTED · 35% INFERRED · 0% AMBIGUOUS · INFERRED: 2410 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `efa60dbd`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- ico
- 56_ill7.js
- bkSnap
- 61_voix.mjs
- qualite.py
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- time
- 59_mobile9.js
- 62_nutri.js
- Décisions depuis la v8.8.0
- Décisions de Diego (à respecter)
- re
- json
- 64_notes.js
- surete.py
- 77_ana.js
- 66_mesures.js
- 68_graph.mjs
- PLN
- 74_install.js
- Corrigés
- app.js
- trS
- webkit.py
- fxDraw
- P
- 14_sur.mjs
- phrases.js
- sw.js
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- 90_settings6.js
- 10_core6.js
- ouverture.py
- 70_prog.mjs
- save
- chiffres.py
- 70_stats6.js
- Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression
- tour921.py
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- plSt
- saveTests
- 25_icon6.js
- route
- Navigateur
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- 16_priv.mjs
- skTap
- lisible.py
- 94_dict.js
- session_start.sh
- 58_foods.js
- celebrate
- 71_jacket7.js
- secours
- toast
- 79_wod.js
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- dataFix
- Carnet de séances : instructions pour Claude Code
- PROMPT-REFONTE-9.md
- 61_seance9.js
- bkApply
- time
- bilData
- 88_coach.mjs
- LISEZMOI.md
- bkTx
- stickSheet
- 67_plan.js
- mobile92/LISEZMOI.md
- bkMerge
- 60_voixmots.mjs
- Bugs
- renderHome
- Inventaire par onglet
- v6Init
- 89_crypt.mjs
- 60_form6.js
- afterAdd
- pieges.py

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 196 edges
2. `Corrigés` - 116 edges
3. `save()` - 84 edges
4. `ico()` - 83 edges
5. `trS()` - 72 edges
6. `openSheet()` - 52 edges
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
- `v7.5.0 (28/11/2026) : PUBLIÉE (compléments alimentaires : cycles, routine, rappels, calendrier, historique)` --references--> `spIcsState()`  [INFERRED]
  dev/PLAN.md → dev/src/js/63_suppn.js
- `B-061 « Annuler » effaçait la récupération d'un autre jour [corrigé v9.3.0] [test]` --references--> `annule()`  [INFERRED]
  dev/brain/BUGS.md → dev/tools/surete.py

## Import Cycles
- None detected.

## Communities (88 total, 10 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.10
Nodes (39): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Outils (`dev/brain/tools/brain.py`), Règles d'écriture, Étiquettes de provenance (sur chaque entrée) (+31 more)

### Community 1 - "Modules importants"
Cohesion: 0.12
Nodes (52): Modules importants, B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test], B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], mgOf(), perfTxt(), renderGuideList() (+44 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (151): B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], ico(), SP(), SP_OK, spAdd() (+143 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.08
Nodes (70): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+62 more)

### Community 4 - "bkSnap"
Cohesion: 0.20
Nodes (17): B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], D-v7.6 évolution majeure par étapes, pas de cloud [décision], errHtml(), bkAfterSave(), bkBoot(), bkExport(), bkHist(), bkLs() (+9 more)

### Community 5 - "61_voix.mjs"
Cohesion: 0.15
Nodes (29): F-voix921 Dicter sa séance [fait v9.2.1], s9PyFrom(), draw(), fail(), glued(), halt(), index(), kbd() (+21 more)

### Community 6 - "qualite.py"
Cohesion: 0.09
Nodes (24): abime(), chiffres(), code(), fautes(), fin(), images(), iphone(), lance() (+16 more)

### Community 7 - "20_chars.js"
Cohesion: 0.11
Nodes (56): B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test], F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], applyAcc(), chCR(), chFit(), chRL(), CH_ANIM (+48 more)

### Community 8 - "85_share6.js"
Cohesion: 0.19
Nodes (36): B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], v6.2.0 (26/11/2026) : PUBLIÉE, deMot(), fitTxt(), rrect(), shareFile(), svgImg(), shownName() (+28 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.16
Nodes (24): B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], exportCSV(), bilAv(), bilDraw(), bilHtml(), BILK, bilKpi() (+16 more)

### Community 10 - "time"
Cohesion: 0.09
Nodes (16): Construire, tester, vérifier, copie(), fichiers(), Muet, Serveur, site(), copie(), essai() (+8 more)

### Community 11 - "59_mobile9.js"
Cohesion: 0.10
Nodes (33): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, boomMsg(), close(), submitForm() (+25 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (61): B-032 Textes coupés ou chevauchés sur petit écran et en anglais [corrigé v9.3.0] [test], B-092 Version anglaise : des petits textes restaient en français [corrigé v9.3.0] [test], fitHead(), setHead(), n9Add(), n9Alias(), n9Calc(), n9Draw() (+53 more)

### Community 13 - "Décisions depuis la v8.8.0"
Cohesion: 0.12
Nodes (16): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+8 more)

### Community 14 - "Décisions de Diego (à respecter)"
Cohesion: 0.16
Nodes (17): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], D-v8.0 journal de récupération [décision], D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], Décisions de Diego (à respecter) (+9 more)

### Community 15 - "re"
Cohesion: 0.06
Nodes (30): decls(), esm(), anime(), coupe(), noms(), traite(), utile(), vivant() (+22 more)

### Community 16 - "json"
Cohesion: 0.08
Nodes (11): missing(), norm(), mk(), one(), DD(), open_dev(), seed(), ouvre() (+3 more)

### Community 17 - "64_notes.js"
Cohesion: 0.07
Nodes (41): B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], B-103 Texte tapé perdu si l'appli était quittée avant de sortir de la case ; « Mon carnet » gardait l'ancienne note [corrigé v9.3.0] [test], Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées (+33 more)

### Community 18 - "surete.py"
Cohesion: 0.25
Nodes (21): B-065 Corbeille touchée deux fois : deux lignes supprimées, sans « Annuler » [corrigé v9.3.0] [test], B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], donnees(), annule(), cas(), coupee(), ctx(), double() (+13 more)

### Community 19 - "77_ana.js"
Cohesion: 0.19
Nodes (17): B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), anBody(), anEst(), ANG, anOver() (+9 more)

### Community 20 - "66_mesures.js"
Cohesion: 0.07
Nodes (58): B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test], Carnet de notes (v7.2, `src/js/64_notes.js`), F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Fonctionnalités, Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`) (+50 more)

### Community 21 - "68_graph.mjs"
Cohesion: 0.25
Nodes (21): axis(), curve(), draw(), drawBars(), drawLine(), FS(), goalLine(), grBars() (+13 more)

### Community 22 - "PLN"
Cohesion: 0.19
Nodes (24): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], F-planificateur Planificateur [fait v7.7.0], Audit (2026-12-13, version 8.8.3) [code], Faits utiles [code], Dernières tâches (plus récentes d'abord), v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1 (+16 more)

### Community 23 - "74_install.js"
Cohesion: 0.19
Nodes (19): F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), isStandalone(), APP_URL, appShare(), i8hl(), i8icon(), i8page() (+11 more)

### Community 24 - "Corrigés"
Cohesion: 0.04
Nodes (47): B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test], B-019 Réseau qui ne répond pas : l'appli installée restait blanche [corrigé v9.2.1] [test] (+39 more)

### Community 25 - "app.js"
Cohesion: 0.08
Nodes (49): B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test], B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], addLink(), advHtml(), audioOn(), calStep(), deloadInfo() (+41 more)

### Community 26 - "trS"
Cohesion: 0.16
Nodes (23): Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0], dateNames(), dnCache, DNE, DOWI(), fillT() (+15 more)

### Community 27 - "webkit.py"
Cohesion: 0.09
Nodes (11): graines(), main(), memes(), mesure(), moteur(), dit(), recu(), fini() (+3 more)

### Community 28 - "fxDraw"
Cohesion: 0.20
Nodes (11): F-outils Outils rangés et glossaire [fait v8.6.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), pfMetrics(), fxDate(), fxDraw(), rows(), UK, glHtml() (+3 more)

### Community 29 - "P"
Cohesion: 0.26
Nodes (5): P, pdfEnc(), pdfLen(), pdfTxt(), pdfW()

### Community 30 - "14_sur.mjs"
Cohesion: 0.20
Nodes (19): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], load(), abimeKeep(), abimeSheet(), errLog(), fini() (+11 more)

### Community 31 - "phrases.js"
Cohesion: 0.19
Nodes (15): acorn, chaine(), F, feuilles(), fs, lire(), liste(), mots() (+7 more)

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.13
Nodes (18): Architecture, Architecture, Publier (seulement avec l'accord de Diego), Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0] (+10 more)

### Community 34 - "90_settings6.js"
Cohesion: 0.20
Nodes (18): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], curAcc(), curTh(), chips6(), copyTxt(), icoWizard(), LANGS, packCode() (+10 more)

### Community 35 - "10_core6.js"
Cohesion: 0.09
Nodes (32): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test], v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, AMB, ambCls(), ambDpr(), ambGo(), ambOn() (+24 more)

### Community 36 - "ouverture.py"
Cohesion: 0.17
Nodes (10): clair(), ctx(), donnees(), film(), gardee(), Lent, photo(), premiere() (+2 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.17
Nodes (23): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], big(), evo(), filt(), first(), okF(), PER, places() (+15 more)

### Community 38 - "save"
Cohesion: 0.11
Nodes (39): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], D-v8.3 bilans, comparaison, défis [décision], F-defis Défis personnalisés [fait v8.3.0], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande de Diego (« que tu publies la mise à jour de production »), actSheet() (+31 more)

### Community 39 - "chiffres.py"
Cohesion: 0.07
Nodes (49): B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], battus(), bilan(), carnet(), compare(), dates(), an() (+41 more)

### Community 40 - "70_stats6.js"
Cohesion: 0.11
Nodes (22): B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), bilanData(), ctxSnap(), favList(), maybeBilan() (+14 more)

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

### Community 45 - "plSt"
Cohesion: 0.17
Nodes (23): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], render(), renderDetail(), plCell(), plCellLab(), plDayHtml(), plDgEnd() (+15 more)

### Community 46 - "saveTests"
Cohesion: 0.14
Nodes (30): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait, non publié], F-records Records automatiques et objectifs [fait], F-testmax93 Test max du mois : voir sans clavier [fait, non publié], checkGoals() (+22 more)

### Community 47 - "25_icon6.js"
Cohesion: 0.31
Nodes (12): applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles(), isDefIcon(), musLvl() (+4 more)

### Community 48 - "route"
Cohesion: 0.17
Nodes (14): B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test], v6.1 (26/11/2026), goTo(), onbGo(), helpify(), miniSync(), plxTick(), renderTabs() (+6 more)

### Community 50 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.08
Nodes (26): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement (+18 more)

### Community 51 - "16_priv.mjs"
Cohesion: 0.17
Nodes (15): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], openSheet(), snackHide(), bkImport(), pvHtml(), pvSheet() (+7 more)

### Community 52 - "skTap"
Cohesion: 0.38
Nodes (10): F-skills Skills sans jeu [fait v8.1.0], renderSkills(), skBar(), skCur(), SKD, skDetail(), skN(), skPre() (+2 more)

### Community 53 - "lisible.py"
Cohesion: 0.08
Nodes (19): theme(), calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre() (+11 more)

### Community 57 - "celebrate"
Cohesion: 0.22
Nodes (9): confetti(), countUp(), rollNum(), celebrate(), DEC(), monthCard(), recordCard(), sharePick() (+1 more)

### Community 58 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 59 - "secours"
Cohesion: 0.20
Nodes (6): B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test], B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test], checkUpd(), bientot(), secours(), arrive()

### Community 60 - "toast"
Cohesion: 0.19
Nodes (21): B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], packData(), showOnb(), toast(), bkCopie(), bkCount(), bkDiff(), bkFile() (+13 more)

### Community 61 - "79_wod.js"
Cohesion: 0.28
Nodes (14): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], wodForm(), wodHtml(), WODK, wodN(), wodOf(), wodPanel() (+6 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "dataFix"
Cohesion: 0.26
Nodes (18): B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], dataFix(), VD_TEC, vdClean() (+10 more)

### Community 64 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 66 - "61_seance9.js"
Cohesion: 0.09
Nodes (48): B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »), autoRecs(), perfSets() (+40 more)

### Community 67 - "bkApply"
Cohesion: 0.33
Nodes (8): D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), exIdAlign(), exIdSync(), isObj(), newId(), bkAfterLoad(), bkApply()

### Community 68 - "time"
Cohesion: 0.10
Nodes (15): attend(), date(), derniere(), ecart(), ecrans(), essai(), garde(), git() (+7 more)

### Community 69 - "bilData"
Cohesion: 0.21
Nodes (20): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-070 « Comparer deux périodes » : barres invisibles [corrigé v9.3.0] [test], B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], D-v7.8 mode séance, analyse par exercice [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bilans Bilans et comparaison de périodes [fait v8.3.0], pf1rm(), pfBW() (+12 more)

### Community 70 - "88_coach.mjs"
Cohesion: 0.33
Nodes (6): F-coach Rapport pour un coach [fait v8.8.0], cO, coachRange(), coachSheet(), CP, opt()

### Community 72 - "bkTx"
Cohesion: 0.47
Nodes (6): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], bkDb(), bkDel(), bkList(), bkPrune(), bkTx()

### Community 73 - "stickSheet"
Cohesion: 0.40
Nodes (6): renderStats(), wStreak(), wStreakFrom(), flame(), ring(), stickSheet()

### Community 74 - "67_plan.js"
Cohesion: 0.09
Nodes (47): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié], v7.7.0 (28/11/2026) : PUBLIÉE (planificateur : programmes, séances prévues, prévu / réalisé, détail par série), v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, tard(), plEd() (+39 more)

### Community 76 - "bkMerge"
Cohesion: 0.60
Nodes (6): bkByDate(), bkById(), bkJ(), bkMerge(), bkTs(), bkUnion()

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 79 - "renderHome"
Cohesion: 0.15
Nodes (22): noRestRun(), relDay(), skNext(), hcard(), HCARDS, homeMsg(), icBox(), mascSay() (+14 more)

### Community 80 - "Inventaire par onglet"
Cohesion: 0.14
Nodes (17): B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-effort Effort RPE / RIR [fait v8.8.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-ouverture93 Ouverture de l'appli sans écran vide [fait, non publié] (+9 more)

### Community 82 - "v6Init"
Cohesion: 0.18
Nodes (14): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-104 Fiche fermée en touchant à côté : ce qui était tapé disparaissait sans un mot [corrigé v9.3.0] [test], v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), gFerme(), measureDyn(), PLAT, sheetDrag(), splash6() (+6 more)

### Community 83 - "89_crypt.mjs"
Cohesion: 0.31
Nodes (10): D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], bkParse(), b64(), ckDec(), ckEnc(), ckIsEnc(), kdf() (+2 more)

### Community 84 - "60_form6.js"
Cohesion: 0.31
Nodes (6): drawMeta5(), drawMeta(), EG_C, egHtml(), feel6(), feel6r()

### Community 86 - "afterAdd"
Cohesion: 0.23
Nodes (13): showHello(), emo(), noEmo(), v6Saved(), afterAdd(), helloPick(), MSG, msg2() (+5 more)

### Community 99 - "pieges.py"
Cohesion: 0.09
Nodes (14): Heure, Jour, casse(), chemins(), lot(), complet(), lire(), main() (+6 more)

## Knowledge Gaps
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `ico`, `56_ill7.js`, `bkSnap`, `61_voix.mjs`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `59_mobile9.js`, `Décisions de Diego (à respecter)`, `64_notes.js`, `77_ana.js`, `66_mesures.js`, `68_graph.mjs`, `PLN`, `74_install.js`, `app.js`, `fxDraw`, `P`, `14_sur.mjs`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `10_core6.js`, `70_prog.mjs`, `save`, `70_stats6.js`, `plSt`, `saveTests`, `25_icon6.js`, `route`, `16_priv.mjs`, `skTap`, `toast`, `79_wod.js`, `dataFix`, `61_seance9.js`, `bkApply`, `bilData`, `88_coach.mjs`, `bkTx`, `67_plan.js`, `bkMerge`, `renderHome`, `Inventaire par onglet`, `89_crypt.mjs`, `afterAdd`?**
  _High betweenness centrality (0.256) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 195 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09966329966329966 - nodes in this community are weakly interconnected._
- **Why does `trS()` connect `trS` to `Modules importants`, `ico`, `56_ill7.js`, `bkSnap`, `61_voix.mjs`, `85_share6.js`, `81_bilan.js`, `time`, `62_nutri.js`, `64_notes.js`, `77_ana.js`, `66_mesures.js`, `68_graph.mjs`, `PLN`, `74_install.js`, `app.js`, `70_prog.mjs`, `save`, `plSt`, `saveTests`, `16_priv.mjs`, `79_wod.js`, `Carnet de séances : instructions pour Claude Code`, `61_seance9.js`, `bilData`, `67_plan.js`, `v6Init`, `89_crypt.mjs`?**
  _High betweenness centrality (0.197) - this node is a cross-community bridge._
- **Are the 72 inferred relationships involving `save()` (e.g. with `B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test]` and `B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test]`) actually correct?**
  _`save()` has 72 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.12119013062409288 - nodes in this community are weakly interconnected._
- **Why does `Construire, tester, vérifier` connect `time` to `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `qualite.py`, `re`, `lisible.py`, `trS`?**
  _High betweenness centrality (0.140) - this node is a cross-community bridge._