# Graph Report - Carnet  (2026-12-13)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1549 nodes · 4837 edges · 64 communities (59 shown, 5 thin omitted)
- Extraction: 62% EXTRACTED · 38% INFERRED · 0% AMBIGUOUS · INFERRED: 1843 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `00a8730e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- 63_supp.js
- 56_ill7.js
- 15_backup.js
- 71_jacket7.js
- 80_timers6.js
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- pfPanel
- app.js
- 62_nutri.js
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- trS
- plSave
- json
- 66_mesures.js
- 77_ana.js
- 61_seance9.js
- Carnet de séances : instructions pour Claude Code
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- re
- pickVoice
- Corrigés
- ico
- changes
- Inventaire par onglet
- 59_mobile9.js
- 67_plan.js
- Faits utiles [code]
- bkMerge
- 70_stats6.js
- 64_notes.js
- save
- 78_recov.js
- PLN
- openSheet
- skDetail
- plMoveTo
- Deuxième cerveau du projet Carnet
- submitForm
- plMerge
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- render
- countUp
- common.py
- 60_form6.js
- renderHome
- Décisions depuis la v8.8.0
- sw.js
- 88_coach.mjs
- 94_dict.js
- session_start.sh
- 58_foods.js
- afterAdd
- 82_find.js
- Décisions de Diego (à respecter)
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- dataFix
- PROMPT-REFONTE-9.md
- exIdSync
- LISEZMOI.md

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 167 edges
2. `ico()` - 82 edges
3. `save()` - 71 edges
4. `SP()` - 48 edges
5. `openSheet()` - 46 edges
6. `toast()` - 46 edges
7. `Inventaire par onglet` - 44 edges
8. `charSvg()` - 41 edges
9. `trS()` - 40 edges
10. `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test]` --references--> `s9Sum()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/61_seance9.js
- `v7.5.0 (28/11/2026) : PUBLIÉE (compléments alimentaires : cycles, routine, rappels, calendrier, historique)` --references--> `spIcsState()`  [INFERRED]
  dev/PLAN.md → dev/src/js/63_suppn.js
- `F-accessibilite Accessibilité [fait v8.5.0]` --references--> `chartAria()`  [INFERRED]
  dev/brain/FEATURES.md → dev/src/app.js
- `Modules importants` --references--> `m9Num()`  [INFERRED]
  dev/brain/ARCHITECTURE.md → dev/src/js/59_mobile9.js

## Import Cycles
- None detected.

## Communities (64 total, 5 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.16
Nodes (27): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), build(), changes(), check(), code_files() (+19 more)

### Community 1 - "Modules importants"
Cohesion: 0.32
Nodes (13): Modules importants, toast(), vdClean(), bkFromText(), bkParse(), bkParseA(), bkPick(), bkPreview() (+5 more)

### Community 2 - "63_supp.js"
Cohesion: 0.06
Nodes (149): D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], exportCSV(), SP(), SP_OK, spAdd(), spAt() (+141 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.07
Nodes (83): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+75 more)

### Community 4 - "15_backup.js"
Cohesion: 0.17
Nodes (29): packData(), bkAfterLoad(), bkAfterSave(), bkApply(), bkApplyA(), bkBoot(), bkCount(), bkDb() (+21 more)

### Community 5 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 6 - "80_timers6.js"
Cohesion: 0.10
Nodes (30): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], Carnet de notes (v7.2, `src/js/64_notes.js`), F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Fonctionnalités, Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande) (+22 more)

### Community 7 - "20_chars.js"
Cohesion: 0.06
Nodes (83): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), applyAcc(), chCR(), chFit(), chRL(), curTh() (+75 more)

### Community 8 - "85_share6.js"
Cohesion: 0.10
Nodes (54): bilanData(), fitTxt(), rrect(), shareCard5(), shareFile(), svgImg(), shownName(), myChar() (+46 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.11
Nodes (26): D-v8.3 bilans, comparaison, défis [décision], F-bilans Bilans et comparaison de périodes [fait v8.3.0], acc(), curAcc(), bilBest(), bilData(), bilDays(), bilDraw() (+18 more)

### Community 10 - "pfPanel"
Cohesion: 0.21
Nodes (16): D-v7.8 mode séance, analyse par exercice [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), pf1rm(), pfBW(), pfMetrics(), PFP, pfPanel() (+8 more)

### Community 11 - "app.js"
Cohesion: 0.07
Nodes (43): F-records Records automatiques et objectifs [fait], addLink(), advHtml(), badgeList(), boomMsg(), calStep(), celebrate5(), checkGoals() (+35 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (61): setHead(), snack(), snackHide(), n9Add(), n9Alias(), n9Calc(), n9Draw(), n9Food() (+53 more)

### Community 13 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.11
Nodes (18): Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé, v7.0.0 (26/11/2026) : accueil minimaliste, univers de saison, module Nutrition (+10 more)

### Community 14 - "trS"
Cohesion: 0.11
Nodes (25): Architecture, Construire, tester, vérifier, Publier (seulement avec l'accord de Diego), Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0], noEmo(), dateNames() (+17 more)

### Community 15 - "plSave"
Cohesion: 0.21
Nodes (16): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], v7.7.0 (28/11/2026) : PUBLIÉE (planificateur : programmes, séances prévues, prévu / réalisé, détail par série), v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plBoot(), plDow(), plDrDel(), plEnd() (+8 more)

### Community 16 - "json"
Cohesion: 0.15
Nodes (3): missing(), norm(), mk()

### Community 17 - "66_mesures.js"
Cohesion: 0.12
Nodes (33): F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), bwSheet(), bwSorted(), bwStatus(), bwTrend(), mzDelta(), poidsCard() (+25 more)

### Community 18 - "77_ana.js"
Cohesion: 0.18
Nodes (19): D-v7.9 répartition, plateaux, surcharge [décision], F-propositions Propositions de charge [fait v7.9.0, v8.8.0], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), anBody(), anEst(), ANG, anMap() (+11 more)

### Community 19 - "61_seance9.js"
Cohesion: 0.06
Nodes (72): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande de Diego (« que tu publies la mise à jour de production »), mgOf(), perfSets() (+64 more)

### Community 20 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 21 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.19
Nodes (19): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), bChart(), chartAria(), lineChart(), perfHas(), perfMax() (+11 more)

### Community 22 - "re"
Cohesion: 0.15
Nodes (13): decls(), esm(), found(), is_ui(), literals(), load_dict(), no_emo(), scan() (+5 more)

### Community 23 - "pickVoice"
Cohesion: 0.19
Nodes (15): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], audioOn(), pickVoice(), say(), sGo(), sTest(), sTick() (+7 more)

### Community 24 - "Corrigés"
Cohesion: 0.11
Nodes (18): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-v6.2-1 Démarrage animé qui ignorait le réglage avec « Réduire les animations » [corrigé v6.2.1] [test] (+10 more)

### Community 25 - "ico"
Cohesion: 0.06
Nodes (73): F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), v6.2.0 (26/11/2026) : PUBLIÉE, v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), actSheet(), onbGo(), renderSet25() (+65 more)

### Community 26 - "changes"
Cohesion: 0.20
Nodes (6): bodies(), cross_file_calls(), func_hashes(), local_decl(), rel(), strip_js()

### Community 27 - "Inventaire par onglet"
Cohesion: 0.29
Nodes (7): F-accessibilite Accessibilité [fait v8.5.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-outils Outils rangés et glossaire [fait v8.6.0], F-progres9 Progrès : 3 indicateurs [fait v9.0.0], Inventaire par onglet

### Community 28 - "59_mobile9.js"
Cohesion: 0.15
Nodes (22): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **en essai** (`…/Carnet/essai/`), pas encore publiée pour tous, hap9(), keep(), m9Dec(), m9En() (+14 more)

### Community 29 - "67_plan.js"
Cohesion: 0.14
Nodes (27): plEd(), plActivate(), plAddX(), plChanged(), plCmp(), plDaysTxt(), plDiff(), PLDN (+19 more)

### Community 30 - "Faits utiles [code]"
Cohesion: 0.24
Nodes (13): D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-effort Effort RPE / RIR [fait v8.8.0], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], effMode(), effOf(), effSum(), lvSugg(), renderSeEd() (+5 more)

### Community 31 - "bkMerge"
Cohesion: 0.39
Nodes (8): D-v7.6 évolution majeure par étapes, pas de cloud [décision], bkByDate(), bkById(), bkDiff(), bkJ(), bkMerge(), bkTs(), bkUnion()

### Community 32 - "70_stats6.js"
Cohesion: 0.15
Nodes (18): favList(), stats(), emptyArt(), pr7Layout(), bestIn(), car6(), cdEnd(), cmpCard() (+10 more)

### Community 33 - "64_notes.js"
Cohesion: 0.09
Nodes (28): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre (+20 more)

### Community 34 - "save"
Cohesion: 0.26
Nodes (16): F-defis Défis personnalisés [fait v8.3.0], addExercise(), save(), CH(), chCard(), chCur(), chEdit(), CHKD (+8 more)

### Community 35 - "78_recov.js"
Cohesion: 0.33
Nodes (10): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+2 more)

### Community 36 - "PLN"
Cohesion: 0.42
Nodes (9): B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-planificateur Planificateur [fait v7.7.0], v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, plAct(), plOnSave(), plPick(), plPickDraw() (+1 more)

### Community 37 - "openSheet"
Cohesion: 0.15
Nodes (16): D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], openSheet(), bkImport(), pvHtml(), pvSheet(), wipeAll(), wipeOk() (+8 more)

### Community 38 - "skDetail"
Cohesion: 0.35
Nodes (11): D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], renderSkills(), skBar(), skCur(), SKD, skDetail(), skN() (+3 more)

### Community 39 - "plMoveTo"
Cohesion: 0.21
Nodes (13): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], D-v7.7 planificateur [décision], Dernières tâches (plus récentes d'abord), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), plDgEnd(), plFree(), plMoveSheet() (+5 more)

### Community 40 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 41 - "submitForm"
Cohesion: 0.17
Nodes (19): F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Faits utiles [code], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte (+11 more)

### Community 42 - "plMerge"
Cohesion: 0.40
Nodes (5): B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), plKeep(), plLog(), plMerge()

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.22
Nodes (8): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-style Réponses en mode caveman [décision]

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "render"
Cohesion: 0.20
Nodes (18): delSession(), render(), renderDetail(), sAct(), plCell(), plCellLab(), plDayHtml(), plDone() (+10 more)

### Community 46 - "countUp"
Cohesion: 0.40
Nodes (5): maybeBilan(), prevMk(), showBilan5(), countUp(), showBilan()

### Community 47 - "common.py"
Cohesion: 0.24
Nodes (13): _dd(), editor(), formdrag(), move(), screens(), DD(), drag(), open_dev() (+5 more)

### Community 48 - "60_form6.js"
Cohesion: 0.14
Nodes (22): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], fDetSum(), EG_C, egHtml(), feel6(), feel6r(), kbOpen() (+14 more)

### Community 49 - "renderHome"
Cohesion: 0.11
Nodes (30): confetti(), noRestRun(), reward5(), skNext(), sWin(), tone(), hcard(), icBox() (+22 more)

### Community 51 - "Décisions depuis la v8.8.0"
Cohesion: 0.15
Nodes (12): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] (+4 more)

### Community 52 - "sw.js"
Cohesion: 0.67
Nodes (3): F, spAct(), spQueue()

### Community 53 - "88_coach.mjs"
Cohesion: 0.33
Nodes (6): F-coach Rapport pour un coach [fait v8.8.0], cO, coachRange(), coachSheet(), CP, opt()

### Community 58 - "afterAdd"
Cohesion: 0.18
Nodes (16): bestWStreak(), checkUpd(), maybeHello5(), showHello(), wStreak(), wStreakFrom(), emo(), v6Saved() (+8 more)

### Community 59 - "82_find.js"
Cohesion: 0.31
Nodes (10): D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdDate(), fdDraw(), fdHay(), FDK, fdOpen(), fdRun() (+2 more)

### Community 60 - "Décisions de Diego (à respecter)"
Cohesion: 0.25
Nodes (9): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], Décisions de Diego (à respecter), F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], renderJacket() (+1 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "dataFix"
Cohesion: 0.61
Nodes (8): dataFix(), vdDate(), vdDV(), vdNum(), vdObj(), vdPerf(), vdSess(), vdStrs()

### Community 66 - "exIdSync"
Cohesion: 0.18
Nodes (16): Architecture, D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), load(), loadExtra(), v6Load(), exById() (+8 more)

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `63_supp.js`, `56_ill7.js`, `15_backup.js`, `80_timers6.js`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `pfPanel`, `app.js`, `plSave`, `66_mesures.js`, `77_ana.js`, `61_seance9.js`, `ico`, `59_mobile9.js`, `67_plan.js`, `Faits utiles [code]`, `bkMerge`, `70_stats6.js`, `64_notes.js`, `save`, `78_recov.js`, `PLN`, `openSheet`, `skDetail`, `plMoveTo`, `render`, `60_form6.js`, `renderHome`, `88_coach.mjs`, `afterAdd`, `82_find.js`, `Décisions de Diego (à respecter)`, `dataFix`, `exIdSync`?**
  _High betweenness centrality (0.307) - this node is a cross-community bridge._
- **Are the 166 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 166 INFERRED edges - model-reasoned connections that need verification._
- **Should `63_supp.js` be split into smaller, more focused modules?**
  _Cohesion score 0.058737530099759204 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `plMoveTo` to `brain.py`, `56_ill7.js`, `PLN`, `plSave`?**
  _High betweenness centrality (0.118) - this node is a cross-community bridge._
- **Are the 81 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 81 INFERRED edges - model-reasoned connections that need verification._
- **Should `56_ill7.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06923282544774124 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `brain.py` to `plMoveTo`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._