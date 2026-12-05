# Graph Report - Carnet  (2026-12-05)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1419 nodes · 4579 edges · 57 communities (53 shown, 4 thin omitted)
- Extraction: 62% EXTRACTED · 38% INFERRED · 0% AMBIGUOUS · INFERRED: 1762 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b567b3b7`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- 79_lib.js
- ico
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
- toast
- trS
- PLN
- countUp
- re
- Modules importants
- dataFix
- 66_mesures.js
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- plSave
- pickVoice
- 64_notes.js
- 90_settings6.js
- Inventaire par onglet
- lbTy
- 78_recov.js
- 67_plan.js
- vChart
- submitForm
- 70_stats6.js
- 60_form6.js
- skDetail
- plSt
- Corrigés
- 77_ana.js
- 71_jacket7.js
- exIdSync
- Deuxième cerveau du projet Carnet
- cross_file_calls
- mem_mentions
- Exigences et préférences de Diego
- 88_coach.mjs
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- Décisions de Diego (à respecter)
- Décisions depuis la v8.8.0
- drawPerf
- badgeList
- 89_crypt.mjs
- lbDoRepl
- sw.js
- 94_dict.js
- session_start.sh
- 58_foods.js
- save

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
- `v7.5.0 (28/11/2026) : PUBLIÉE (compléments alimentaires : cycles, routine, rappels, calendrier, historique)` --references--> `spIcsState()`  [INFERRED]
  dev/PLAN.md → dev/src/js/63_suppn.js
- `B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0]` --references--> `pickVoice()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/app.js
- `v7.7.0 (28/11/2026) : PUBLIÉE (planificateur : programmes, séances prévues, prévu / réalisé, détail par série)` --references--> `plBoot()`  [INFERRED]
  dev/PLAN.md → dev/src/js/67_plan.js

## Import Cycles
- None detected.

## Communities (57 total, 4 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.15
Nodes (29): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+21 more)

### Community 1 - "79_lib.js"
Cohesion: 0.15
Nodes (34): F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], mgOf(), renderGuideList(), showGuide(), tipsFor(), anMap(), LB(), lbAltHtml() (+26 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (147): D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], ico(), SP(), SP_OK, spAdd(), spAt() (+139 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.07
Nodes (79): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+71 more)

### Community 4 - "15_backup.js"
Cohesion: 0.14
Nodes (36): D-v7.6 évolution majeure par étapes, pas de cloud [décision], packData(), bkAfterLoad(), bkAfterSave(), bkApplyA(), bkBoot(), bkByDate(), bkById() (+28 more)

### Community 5 - "Inventaire par onglet"
Cohesion: 0.11
Nodes (29): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], Carnet de notes (v7.2, `src/js/64_notes.js`), F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Fonctionnalités, Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande) (+21 more)

### Community 6 - "json"
Cohesion: 0.16
Nodes (4): missing(), norm(), _dd(), mk()

### Community 7 - "20_chars.js"
Cohesion: 0.06
Nodes (89): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, applyAcc(), chCR(), chFit(), chRL() (+81 more)

### Community 8 - "85_share6.js"
Cohesion: 0.06
Nodes (87): v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), checkUpd(), confetti(), fitTxt(), maybeHello5(), noRestRun(), relDay() (+79 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.09
Nodes (38): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], D-v8.3 bilans, comparaison, défis [décision], F-bilans Bilans et comparaison de périodes [fait v8.3.0], F-defis Défis personnalisés [fait v8.3.0], bilData(), bilDays(), bilDraw(), bilHtml() (+30 more)

### Community 10 - "68_live.js"
Cohesion: 0.24
Nodes (23): tmStop(), wakeOff(), lvAsOn(), lvBoot(), lvChip(), lvClock(), lvDone(), lvDraw() (+15 more)

### Community 11 - "app.js"
Cohesion: 0.09
Nodes (29): addLink(), advHtml(), bestWStreak(), calStep(), deloadInfo(), emHtml(), exportPDF(), lestHtml() (+21 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.12
Nodes (40): setHead(), dayHas(), dayTot(), gfmt(), itFood(), itName(), itQty(), itv() (+32 more)

### Community 13 - "toast"
Cohesion: 0.16
Nodes (19): actSheet(), openSheet(), showOnb(), toast(), bkFromText(), bkImport(), bkParse(), bkParseA() (+11 more)

### Community 14 - "trS"
Cohesion: 0.08
Nodes (35): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+27 more)

### Community 15 - "PLN"
Cohesion: 0.22
Nodes (21): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, drawForm() (+13 more)

### Community 16 - "countUp"
Cohesion: 0.33
Nodes (6): maybeBilan(), prevMk(), showBilan5(), countUp(), rollNum(), showBilan()

### Community 17 - "re"
Cohesion: 0.17
Nodes (13): decls(), esm(), found(), is_ui(), literals(), load_dict(), no_emo(), scan() (+5 more)

### Community 18 - "Modules importants"
Cohesion: 0.26
Nodes (16): Modules importants, D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], spProg(), wodForm(), wodHtml(), WODK, wodN() (+8 more)

### Community 19 - "dataFix"
Cohesion: 0.39
Nodes (11): B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], dataFix(), vdClean(), vdDate(), vdDV(), vdNum(), vdObj() (+3 more)

### Community 20 - "66_mesures.js"
Cohesion: 0.12
Nodes (34): F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), bwSheet(), bwSorted(), bwStatus(), bwTrend(), mzDelta(), poidsCard() (+26 more)

### Community 21 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.32
Nodes (13): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), perfHas(), perfMax(), plTiles(), progData(), progList() (+5 more)

### Community 22 - "plSave"
Cohesion: 0.22
Nodes (17): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plActivate(), plBoot(), plDow(), plDrop(), plEnd() (+9 more)

### Community 23 - "pickVoice"
Cohesion: 0.22
Nodes (14): F-voix Voix du minuteur [fait v7.2.0], audioOn(), pickVoice(), say(), sGo(), sTest(), sTick(), tmFin() (+6 more)

### Community 24 - "64_notes.js"
Cohesion: 0.07
Nodes (37): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre (+29 more)

### Community 25 - "90_settings6.js"
Cohesion: 0.05
Nodes (65): F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), close(), goTo(), onbGo(), renderSet25(), measureDyn() (+57 more)

### Community 26 - "Inventaire par onglet"
Cohesion: 0.24
Nodes (12): F-effort Effort RPE / RIR [fait v8.8.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0], Inventaire par onglet, lvSetVals(), effMode(), effOf() (+4 more)

### Community 27 - "lbTy"
Cohesion: 0.24
Nodes (16): D-v7.8 mode séance, analyse par exercice [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], perfSets(), perfTxt(), lvRef(), pf1rm(), pfBW(), pfMetrics() (+8 more)

### Community 28 - "78_recov.js"
Cohesion: 0.33
Nodes (10): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+2 more)

### Community 29 - "67_plan.js"
Cohesion: 0.16
Nodes (19): plAddX(), plDaysTxt(), PLDN, plEdDraw(), plEdit(), plExSum(), plId(), plK() (+11 more)

### Community 30 - "vChart"
Cohesion: 0.25
Nodes (9): F-accessibilite Accessibilité [fait v8.5.0], bChart(), chartAria(), lineChart(), renderBW5(), renderTests(), vChart(), acc() (+1 more)

### Community 31 - "submitForm"
Cohesion: 0.23
Nodes (12): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], F-records Records automatiques et objectifs [fait], autoRecs(), boomMsg(), celebrate5(), checkGoals(), goalCur(), renderGoals() (+4 more)

### Community 32 - "70_stats6.js"
Cohesion: 0.16
Nodes (17): favList(), stats(), emptyArt(), pr7Layout(), bestIn(), car6(), cmpCard(), cmpData() (+9 more)

### Community 33 - "60_form6.js"
Cohesion: 0.24
Nodes (9): drawMeta5(), fDetSum(), drawMeta(), EG_C, egHtml(), feel6(), feel6r(), kbOpen() (+1 more)

### Community 34 - "skDetail"
Cohesion: 0.35
Nodes (11): D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], renderSkills(), skBar(), skCur(), SKD, skDetail(), skN() (+3 more)

### Community 35 - "plSt"
Cohesion: 0.22
Nodes (16): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], renderDetail(), plCell(), plCellLab(), plDayHtml(), plDgEnd(), plDone() (+8 more)

### Community 36 - "Corrigés"
Cohesion: 0.15
Nodes (12): B-v6.2-1 Démarrage animé qui ignorait le réglage avec « Réduire les animations » [corrigé v6.2.1] [test], B-v6.2-2 Minuteur illisible en thème clair [corrigé v6.2.0], B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], B-v7.3-1 Le choix de la coupe ne changeait rien [corrigé v7.3.0], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], B-v8.7-2 L'accueil affichait encore « N semaines d'affilée » (oubli de la phase 2) [corrigé v8.7.0], B-v8.8-1 Mode séance : le bouton fixé en bas cachait le réglage d'effort [corrigé v8.8.0] [test], Bugs (+4 more)

### Community 37 - "77_ana.js"
Cohesion: 0.18
Nodes (19): D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), anBody(), anEst(), ANG, anOver(), anOverHtml() (+11 more)

### Community 38 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 39 - "exIdSync"
Cohesion: 0.19
Nodes (15): D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), load(), loadExtra(), v6Load(), exById(), exId() (+7 more)

### Community 40 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 41 - "cross_file_calls"
Cohesion: 0.33
Nodes (3): cross_file_calls(), local_decl(), strip_js()

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.22
Nodes (8): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-style Réponses en mode caveman [décision]

### Community 44 - "88_coach.mjs"
Cohesion: 0.33
Nodes (6): F-coach Rapport pour un coach [fait v8.8.0], cO, coachRange(), coachSheet(), CP, opt()

### Community 45 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.08
Nodes (26): F-outils Outils rangés et glossaire [fait v8.6.0], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé (+18 more)

### Community 46 - "Décisions de Diego (à respecter)"
Cohesion: 0.19
Nodes (12): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], Décisions de Diego (à respecter), F-confidentialite Confidentialité et suppression complète [fait v8.5.0], pvHtml() (+4 more)

### Community 47 - "Décisions depuis la v8.8.0"
Cohesion: 0.20
Nodes (9): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], Décisions de Diego (+1 more)

### Community 48 - "drawPerf"
Cohesion: 0.28
Nodes (9): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], drawPerf(), lastPerfOf(), plPerfExtra(), plPerfHead(), plSetRows(), plSum() (+1 more)

### Community 49 - "badgeList"
Cohesion: 0.28
Nodes (9): D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), ctxSnap(), recN(), renderBadges5(), renderBadges(), renderJacket() (+1 more)

### Community 50 - "89_crypt.mjs"
Cohesion: 0.39
Nodes (8): D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], bkApply(), b64(), ckDec(), ckEnc(), kdf(), unb64()

### Community 51 - "lbDoRepl"
Cohesion: 0.50
Nodes (4): F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], addExercise(), lbDoRepl(), lbUndoLv()

### Community 52 - "sw.js"
Cohesion: 0.67
Nodes (3): F, spAct(), spQueue()

### Community 58 - "save"
Cohesion: 0.28
Nodes (13): Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), delSession(), render(), sAct(), save(), setRec(), snack(), ctxMenu() (+5 more)

## Knowledge Gaps
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `79_lib.js`, `ico`, `56_ill7.js`, `15_backup.js`, `Inventaire par onglet`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `68_live.js`, `toast`, `trS`, `PLN`, `dataFix`, `66_mesures.js`, `plSave`, `64_notes.js`, `90_settings6.js`, `Inventaire par onglet`, `lbTy`, `78_recov.js`, `67_plan.js`, `70_stats6.js`, `skDetail`, `plSt`, `77_ana.js`, `exIdSync`, `88_coach.mjs`, `Décisions de Diego (à respecter)`, `drawPerf`, `badgeList`, `lbDoRepl`, `save`?**
  _High betweenness centrality (0.269) - this node is a cross-community bridge._
- **Are the 163 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 163 INFERRED edges - model-reasoned connections that need verification._
- **Should `ico` be split into smaller, more focused modules?**
  _Cohesion score 0.06066225165562914 - nodes in this community are weakly interconnected._
- **Why does `save()` connect `save` to `79_lib.js`, `ico`, `15_backup.js`, `Inventaire par onglet`, `85_share6.js`, `81_bilan.js`, `68_live.js`, `app.js`, `62_nutri.js`, `toast`, `PLN`, `countUp`, `66_mesures.js`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `plSave`, `pickVoice`, `64_notes.js`, `90_settings6.js`, `Inventaire par onglet`, `lbTy`, `78_recov.js`, `67_plan.js`, `submitForm`, `70_stats6.js`, `skDetail`, `77_ana.js`, `exIdSync`, `badgeList`, `lbDoRepl`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Are the 80 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `drawPerf()`) actually correct?**
  _`ico()` has 80 INFERRED edges - model-reasoned connections that need verification._
- **Should `56_ill7.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07375844842785777 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `PLN` to `brain.py`, `56_ill7.js`, `drawPerf`, `plSave`, `save`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._