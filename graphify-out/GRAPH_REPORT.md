# Graph Report - Carnet  (2026-11-30)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1407 nodes · 4549 edges · 61 communities (56 shown, 5 thin omitted)
- Extraction: 62% EXTRACTED · 38% INFERRED · 0% AMBIGUOUS · INFERRED: 1748 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `78f7b193`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- 79_lib.js
- 63_supp.js
- 56_ill7.js
- 15_backup.js
- Inventaire par onglet
- json
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- 68_live.js
- app.js
- 62_nutri.js
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- trS
- PLN
- route
- re
- charSvg
- Modules importants
- 66_mesures.js
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- Décisions de Diego (à respecter)
- pickVoice
- 74_install.js
- ico
- Inventaire par onglet
- 50_rewards6.js
- plMoveTo
- 67_plan.js
- 77_ana.js
- submitForm
- 70_stats6.js
- renderHome
- vChart
- 81_defi.js
- 60_form6.js
- 82_find.js
- 71_jacket7.js
- dataFix
- Deuxième cerveau du projet Carnet
- cross_file_calls
- mem_mentions
- Exigences et préférences de Diego
- Corrigés
- 10_core6.js
- pfPanel
- afterAdd
- render
- openSheet
- badgeList
- 25_icon6.js
- sw.js
- P
- 94_dict.js
- session_start.sh
- 58_foods.js
- rmOn
- save
- lbDoRepl
- obsList

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 164 edges
2. `ico()` - 81 edges
3. `save()` - 74 edges
4. `SP()` - 48 edges
5. `toast()` - 47 edges
6. `openSheet()` - 44 edges
7. `trS()` - 42 edges
8. `charSvg()` - 41 edges
9. `Inventaire par onglet` - 40 edges
10. `spToday()` - 35 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `B-v8.8-1 Mode séance : le bouton fixé en bas cachait le réglage d'effort [corrigé v8.8.0] [test]` --references--> `lvDraw()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/68_live.js
- `v8.2.0 (28/11/2026) : PUBLIÉE (bibliothèque d'exercices, remplacements, lest et assistance, EMOM / AMRAP / For Time)` --references--> `mgOf()`  [INFERRED]
  dev/PLAN.md → dev/src/app.js
- `v7.5.0 (28/11/2026) : PUBLIÉE (compléments alimentaires : cycles, routine, rappels, calendrier, historique)` --references--> `spIcsState()`  [INFERRED]
  dev/PLAN.md → dev/src/js/63_suppn.js
- `F-accessibilite Accessibilité [fait v8.5.0]` --references--> `chartAria()`  [INFERRED]
  dev/brain/FEATURES.md → dev/src/app.js

## Import Cycles
- None detected.

## Communities (61 total, 5 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.15
Nodes (29): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+21 more)

### Community 1 - "79_lib.js"
Cohesion: 0.14
Nodes (37): F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], mgOf(), perfSets(), perfTxt(), renderGuideList(), showGuide(), tipsFor(), anMap() (+29 more)

### Community 2 - "63_supp.js"
Cohesion: 0.06
Nodes (147): D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], SP(), SP_OK, spAdd(), spAt(), spById() (+139 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.07
Nodes (82): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+74 more)

### Community 4 - "15_backup.js"
Cohesion: 0.09
Nodes (57): D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], load(), packData(), toast(), bkAfterLoad(), bkAfterSave(), bkApply() (+49 more)

### Community 5 - "Inventaire par onglet"
Cohesion: 0.10
Nodes (29): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], Carnet de notes (v7.2, `src/js/64_notes.js`), F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Fonctionnalités, Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande) (+21 more)

### Community 6 - "json"
Cohesion: 0.16
Nodes (4): missing(), norm(), _dd(), mk()

### Community 7 - "20_chars.js"
Cohesion: 0.11
Nodes (26): chRL(), CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE (+18 more)

### Community 8 - "85_share6.js"
Cohesion: 0.16
Nodes (40): v6.2.0 (26/11/2026) : PUBLIÉE, fitTxt(), rrect(), shareCard5(), shareFile(), svgImg(), shownName(), myChar() (+32 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.18
Nodes (23): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], D-v8.3 bilans, comparaison, défis [décision], F-bilans Bilans et comparaison de périodes [fait v8.3.0], bilBest(), bilData(), bilDays(), bilDraw(), bilHtml() (+15 more)

### Community 10 - "68_live.js"
Cohesion: 0.24
Nodes (23): F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0], tmStop(), wakeOff(), lvAsOn(), lvBoot(), lvChip(), lvClock(), lvDone() (+15 more)

### Community 11 - "app.js"
Cohesion: 0.08
Nodes (34): addLink(), advHtml(), bestWStreak(), bilanData(), calStep(), deloadInfo(), emHtml(), exportPDF() (+26 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.07
Nodes (58): Architecture, F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], v6Load(), dayHas(), dayTot(), gfmt(), itFood(), itName() (+50 more)

### Community 13 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.10
Nodes (19): Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé, v7.0.0 (26/11/2026) : accueil minimaliste, univers de saison, module Nutrition (+11 more)

### Community 14 - "trS"
Cohesion: 0.08
Nodes (34): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+26 more)

### Community 15 - "PLN"
Cohesion: 0.30
Nodes (16): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, drawForm(), openForm(), tmAct(), plAct() (+8 more)

### Community 16 - "route"
Cohesion: 0.19
Nodes (14): v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), goTo(), closeCtx(), miniSync(), plxTick(), renderTabs(), route(), sheetDrag() (+6 more)

### Community 17 - "re"
Cohesion: 0.17
Nodes (13): decls(), esm(), found(), is_ui(), literals(), load_dict(), no_emo(), scan() (+5 more)

### Community 18 - "charSvg"
Cohesion: 0.27
Nodes (26): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], chAnimalEyes(), charAnim(), charSvg(), chBeanieAnimal(), chBeanieHuman(), chC(), chDk() (+18 more)

### Community 19 - "Modules importants"
Cohesion: 0.21
Nodes (19): Modules importants, D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], lvFromForm(), lvFromPlan(), lvStart(), wodClean(), wodForm() (+11 more)

### Community 20 - "66_mesures.js"
Cohesion: 0.13
Nodes (33): v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), bwSheet(), bwSorted(), bwStatus(), bwTrend(), mzDelta(), poidsCard(), sgn() (+25 more)

### Community 21 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.29
Nodes (14): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), loadExtra(), perfHas(), perfMax(), plTiles(), progData() (+6 more)

### Community 22 - "Décisions de Diego (à respecter)"
Cohesion: 0.08
Nodes (36): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-idees Idées D du dossier d'idées (v6.1) [décision] (+28 more)

### Community 23 - "pickVoice"
Cohesion: 0.20
Nodes (15): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], audioOn(), pickVoice(), say(), sGo(), sTest(), sTick() (+7 more)

### Community 24 - "74_install.js"
Cohesion: 0.20
Nodes (18): F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), isStandalone(), APP_URL, appShare(), i8hl(), i8icon(), i8page() (+10 more)

### Community 25 - "ico"
Cohesion: 0.16
Nodes (24): onbGo(), showOnb(), ico(), photoCrop(), photoPick(), helpify(), instClose(), chips6() (+16 more)

### Community 26 - "Inventaire par onglet"
Cohesion: 0.16
Nodes (17): D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-accessibilite Accessibilité [fait v8.5.0], F-effort Effort RPE / RIR [fait v8.8.0], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], Inventaire par onglet (+9 more)

### Community 27 - "50_rewards6.js"
Cohesion: 0.19
Nodes (17): afterRewards(), chalCard(), chalLab(), chalPick(), chalProg(), chalSugg(), chalSync(), goalBlocks() (+9 more)

### Community 28 - "plMoveTo"
Cohesion: 0.16
Nodes (18): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], D-v7.7 planificateur [décision], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego) (+10 more)

### Community 29 - "67_plan.js"
Cohesion: 0.11
Nodes (34): B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], drawPerf(), plActivate(), plAddX(), plDaysTxt(), PLDN, plDone(), plDow() (+26 more)

### Community 30 - "77_ana.js"
Cohesion: 0.23
Nodes (16): D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), anBody(), anEst(), ANG, anOver(), anOverHtml() (+8 more)

### Community 31 - "submitForm"
Cohesion: 0.19
Nodes (15): F-records Records automatiques et objectifs [fait], autoRecs(), boomMsg(), celebrate5(), checkGoals(), close(), ctxSnap(), goalCur() (+7 more)

### Community 32 - "70_stats6.js"
Cohesion: 0.16
Nodes (17): favList(), stats(), emptyArt(), pr7Layout(), bestIn(), car6(), cmpCard(), cmpData() (+9 more)

### Community 33 - "renderHome"
Cohesion: 0.33
Nodes (7): noRestRun(), relDay(), skNext(), relDay2(), renderHome(), bwRefresh(), mzRefresh()

### Community 34 - "vChart"
Cohesion: 0.40
Nodes (6): bChart(), chartAria(), lineChart(), renderBW5(), vChart(), chart6()

### Community 35 - "81_defi.js"
Cohesion: 0.30
Nodes (14): F-defis Défis personnalisés [fait v8.3.0], CH(), chCard(), chCur(), chEdit(), CHKD, chKind(), chMore() (+6 more)

### Community 36 - "60_form6.js"
Cohesion: 0.22
Nodes (10): drawMeta5(), fDetSum(), drawMeta(), EG_C, egHtml(), feel6(), feel6r(), kbOpen() (+2 more)

### Community 37 - "82_find.js"
Cohesion: 0.31
Nodes (10): D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdDate(), fdDraw(), fdHay(), FDK, fdOpen(), fdRun() (+2 more)

### Community 38 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 39 - "dataFix"
Cohesion: 0.10
Nodes (32): B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], F-outils Outils rangés et glossaire [fait v8.6.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique) (+24 more)

### Community 40 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 41 - "cross_file_calls"
Cohesion: 0.33
Nodes (3): cross_file_calls(), local_decl(), strip_js()

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.22
Nodes (8): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-style Réponses en mode caveman [décision]

### Community 44 - "Corrigés"
Cohesion: 0.14
Nodes (13): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-v6.2-1 Démarrage animé qui ignorait le réglage avec « Réduire les animations » [corrigé v6.2.1] [test], B-v6.2-2 Minuteur illisible en thème clair [corrigé v6.2.0], B-v7.3-1 Le choix de la coupe ne changeait rien [corrigé v7.3.0], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], B-v8.7-2 L'accueil affichait encore « N semaines d'affilée » (oubli de la phase 2) [corrigé v8.7.0], B-v8.8-1 Mode séance : le bouton fixé en bas cachait le réglage d'effort [corrigé v8.8.0] [test] (+5 more)

### Community 45 - "10_core6.js"
Cohesion: 0.12
Nodes (28): F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), acc(), applyAcc(), chCR(), chFit(), curAcc(), curTh() (+20 more)

### Community 46 - "pfPanel"
Cohesion: 0.29
Nodes (12): D-v7.8 mode séance, analyse par exercice [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], pf1rm(), pfBW(), pfMetrics(), PFP, pfPanel(), PFPL (+4 more)

### Community 47 - "afterAdd"
Cohesion: 0.16
Nodes (20): checkUpd(), confetti(), maybeHello5(), reward5(), showHello(), sWin(), wStreak(), emo() (+12 more)

### Community 48 - "render"
Cohesion: 0.33
Nodes (13): render(), renderDetail(), plCell(), plCellLab(), plDayHtml(), plExDone(), plHomeLine(), plOn() (+5 more)

### Community 49 - "openSheet"
Cohesion: 0.18
Nodes (11): F-coach Rapport pour un coach [fait v8.8.0], actSheet(), openSheet(), bkImport(), nutGoalSheet(), lbMore(), cO, coachRange() (+3 more)

### Community 50 - "badgeList"
Cohesion: 0.32
Nodes (8): D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), recN(), renderBadges5(), renderBadges(), renderJacket(), jacketSvg()

### Community 51 - "25_icon6.js"
Cohesion: 0.29
Nodes (12): renderSet25(), applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles(), isDefIcon() (+4 more)

### Community 52 - "sw.js"
Cohesion: 0.67
Nodes (3): F, spAct(), spQueue()

### Community 57 - "rmOn"
Cohesion: 0.25
Nodes (9): v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, rmOn(), rmSync(), rollNum(), fx7P, fx7Step(), fx7Sync(), SEA7 (+1 more)

### Community 58 - "save"
Cohesion: 0.33
Nodes (9): delSession(), sAct(), save(), snack(), ctxMenu(), plBoot(), plOnDel(), cdEnd() (+1 more)

### Community 59 - "lbDoRepl"
Cohesion: 0.50
Nodes (4): F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], addExercise(), lbDoRepl(), lbUndoLv()

### Community 60 - "obsList"
Cohesion: 0.67
Nodes (3): obsHtml(), obsList(), OBSP

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `79_lib.js`, `63_supp.js`, `56_ill7.js`, `15_backup.js`, `Inventaire par onglet`, `85_share6.js`, `81_bilan.js`, `68_live.js`, `62_nutri.js`, `PLN`, `charSvg`, `66_mesures.js`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `Décisions de Diego (à respecter)`, `74_install.js`, `Inventaire par onglet`, `plMoveTo`, `67_plan.js`, `77_ana.js`, `70_stats6.js`, `renderHome`, `81_defi.js`, `82_find.js`, `dataFix`, `10_core6.js`, `pfPanel`, `render`, `openSheet`, `badgeList`, `25_icon6.js`, `rmOn`, `save`, `lbDoRepl`, `obsList`?**
  _High betweenness centrality (0.301) - this node is a cross-community bridge._
- **Are the 163 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 163 INFERRED edges - model-reasoned connections that need verification._
- **Should `79_lib.js` be split into smaller, more focused modules?**
  _Cohesion score 0.14366998577524892 - nodes in this community are weakly interconnected._
- **Why does `save()` connect `save` to `79_lib.js`, `63_supp.js`, `15_backup.js`, `Inventaire par onglet`, `85_share6.js`, `68_live.js`, `app.js`, `62_nutri.js`, `PLN`, `Modules importants`, `66_mesures.js`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `Décisions de Diego (à respecter)`, `pickVoice`, `ico`, `Inventaire par onglet`, `50_rewards6.js`, `plMoveTo`, `67_plan.js`, `77_ana.js`, `submitForm`, `70_stats6.js`, `81_defi.js`, `dataFix`, `pfPanel`, `afterAdd`, `badgeList`, `lbDoRepl`?**
  _High betweenness centrality (0.118) - this node is a cross-community bridge._
- **Are the 80 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `drawPerf()`) actually correct?**
  _`ico()` has 80 INFERRED edges - model-reasoned connections that need verification._
- **Should `63_supp.js` be split into smaller, more focused modules?**
  _Cohesion score 0.059514348785871966 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `plMoveTo` to `brain.py`, `56_ill7.js`, `PLN`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._