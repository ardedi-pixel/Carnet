# Graph Report - Carnet  (2026-12-13)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1475 nodes · 4671 edges · 59 communities (53 shown, 6 thin omitted)
- Extraction: 62% EXTRACTED · 38% INFERRED · 0% AMBIGUOUS · INFERRED: 1797 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `48e5efff`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- 61_seance9.js
- ico
- 56_ill7.js
- 15_backup.js
- Décisions de Diego (à respecter)
- 74_install.js
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- 77_ana.js
- app.js
- 62_nutri.js
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- trS
- rmOn
- route
- 66_mesures.js
- json
- Corrigés
- re
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- snack
- pickVoice
- plMoveTo
- ico
- 81_defi.js
- renderHome
- plSave
- 67_plan.js
- Faits utiles [code]
- route5
- 70_stats6.js
- Inventaire par onglet
- openSheet
- Modules importants
- 25_icon6.js
- P
- 71_jacket7.js
- 60_form6.js
- Deuxième cerveau du projet Carnet
- Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression
- badgeList
- Exigences et préférences de Diego
- PLN
- render
- load
- 89_crypt.mjs
- cross_file_calls
- renderHome
- vChart
- sw.js
- mem_mentions
- 94_dict.js
- session_start.sh
- 58_foods.js
- afterAdd
- 88_coach.mjs
- PROMPT-REFONTE-9.md

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 160 edges
2. `ico()` - 82 edges
3. `save()` - 71 edges
4. `SP()` - 48 edges
5. `openSheet()` - 46 edges
6. `toast()` - 46 edges
7. `Inventaire par onglet` - 43 edges
8. `charSvg()` - 41 edges
9. `trS()` - 40 edges
10. `spToday()` - 35 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test]` --references--> `dataFix()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/11_valid.mjs
- `F-accessibilite Accessibilité [fait v8.5.0]` --references--> `chartAria()`  [INFERRED]
  dev/brain/FEATURES.md → dev/src/app.js
- `D-v7.0 accueil minimaliste, onglet Nutrition [décision]` --references--> `renderHome()`  [INFERRED]
  dev/brain/DECISIONS.md → dev/src/js/40_home6.js
- `v7.7.0 (28/11/2026) : PUBLIÉE (planificateur : programmes, séances prévues, prévu / réalisé, détail par série)` --references--> `plBoot()`  [INFERRED]
  dev/PLAN.md → dev/src/js/67_plan.js

## Import Cycles
- None detected.

## Communities (59 total, 6 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.15
Nodes (29): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+21 more)

### Community 1 - "61_seance9.js"
Cohesion: 0.06
Nodes (73): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande de Diego (« que tu publies la mise à jour de production »), addExercise(), mgOf() (+65 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (148): D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], ico(), SP(), SP_OK, spAdd(), spAt() (+140 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.08
Nodes (79): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+71 more)

### Community 4 - "15_backup.js"
Cohesion: 0.13
Nodes (37): D-v7.6 évolution majeure par étapes, pas de cloud [décision], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], packData(), bkAfterLoad(), bkAfterSave(), bkApply(), bkApplyA(), bkBoot() (+29 more)

### Community 5 - "Décisions de Diego (à respecter)"
Cohesion: 0.06
Nodes (46): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-refonte-9 Refonte 9.0 : simplification extrême, publiée en une fois [décision] [fait v9.0.0] (+38 more)

### Community 6 - "74_install.js"
Cohesion: 0.20
Nodes (18): F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), isStandalone(), APP_URL, appShare(), i8hl(), i8icon(), i8page() (+10 more)

### Community 7 - "20_chars.js"
Cohesion: 0.06
Nodes (84): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), applyAcc(), chCR(), chFit(), chRL(), curTh() (+76 more)

### Community 8 - "85_share6.js"
Cohesion: 0.17
Nodes (37): v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), fitTxt(), rrect(), shareCard5(), shareFile(), svgImg(), shownName() (+29 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.17
Nodes (24): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], D-v8.3 bilans, comparaison, défis [décision], F-bilans Bilans et comparaison de périodes [fait v8.3.0], acc(), curAcc(), bilData(), bilDays(), bilDraw() (+16 more)

### Community 10 - "77_ana.js"
Cohesion: 0.07
Nodes (48): D-v7.8 mode séance, analyse par exercice [décision], D-v7.9 répartition, plateaux, surcharge [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-progres9 Progrès : 3 indicateurs [fait v9.0.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), pf1rm() (+40 more)

### Community 11 - "app.js"
Cohesion: 0.10
Nodes (26): addLink(), bestWStreak(), checkUpd(), emHtml(), exportPDF(), lestHtml(), linkHtml(), lkKeys() (+18 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (58): setHead(), n9Add(), n9Alias(), n9Calc(), n9Draw(), n9Food(), n9Go(), n9Html() (+50 more)

### Community 13 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.07
Nodes (41): D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], F-outils Outils rangés et glossaire [fait v8.6.0], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être) (+33 more)

### Community 14 - "trS"
Cohesion: 0.06
Nodes (42): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+34 more)

### Community 15 - "rmOn"
Cohesion: 0.22
Nodes (15): v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, confetti(), showBilan5(), sWin(), rmOn(), rmSync(), charOf(), musLvl() (+7 more)

### Community 16 - "route"
Cohesion: 0.16
Nodes (17): v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), actSheet(), goTo(), closeCtx(), ctxMenu(), helpify(), miniSync(), plxTick() (+9 more)

### Community 17 - "66_mesures.js"
Cohesion: 0.12
Nodes (34): F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), bwSheet(), bwSorted(), bwStatus(), bwTrend(), mzDelta(), poidsCard() (+26 more)

### Community 18 - "json"
Cohesion: 0.16
Nodes (4): missing(), norm(), _dd(), mk()

### Community 19 - "Corrigés"
Cohesion: 0.11
Nodes (17): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-v6.2-1 Démarrage animé qui ignorait le réglage avec « Réduire les animations » [corrigé v6.2.1] [test], B-v6.2-2 Minuteur illisible en thème clair [corrigé v6.2.0], B-v7.3-1 Le choix de la coupe ne changeait rien [corrigé v7.3.0], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test] (+9 more)

### Community 20 - "re"
Cohesion: 0.17
Nodes (13): decls(), esm(), found(), is_ui(), literals(), load_dict(), no_emo(), scan() (+5 more)

### Community 21 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.32
Nodes (13): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), perfHas(), perfMax(), plTiles(), progData(), progList() (+5 more)

### Community 22 - "snack"
Cohesion: 0.40
Nodes (5): delSession(), sAct(), snack(), snackHide(), cdEnd()

### Community 23 - "pickVoice"
Cohesion: 0.22
Nodes (14): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], audioOn(), pickVoice(), say(), sGo(), sTest(), sTick() (+6 more)

### Community 24 - "plMoveTo"
Cohesion: 0.17
Nodes (16): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], D-v7.7 planificateur [décision], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), plDgEnd() (+8 more)

### Community 25 - "ico"
Cohesion: 0.17
Nodes (21): onbGo(), save(), showOnb(), instClose(), chips6(), icoWizard(), importCode(), LANGS (+13 more)

### Community 26 - "81_defi.js"
Cohesion: 0.30
Nodes (14): F-defis Défis personnalisés [fait v8.3.0], CH(), chCard(), chCur(), chEdit(), CHKD, chKind(), chMore() (+6 more)

### Community 27 - "renderHome"
Cohesion: 0.22
Nodes (10): advHtml(), deloadInfo(), noRestRun(), relDay(), renderAdv(), skNext(), relDay2(), renderHome() (+2 more)

### Community 28 - "plSave"
Cohesion: 0.27
Nodes (14): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plActivate(), plBoot(), plDow(), plDrop(), plEnd() (+6 more)

### Community 29 - "67_plan.js"
Cohesion: 0.16
Nodes (19): plAddX(), plDaysTxt(), PLDN, plEdDraw(), plEdit(), plExSum(), plId(), plK() (+11 more)

### Community 30 - "Faits utiles [code]"
Cohesion: 0.60
Nodes (5): F-effort Effort RPE / RIR [fait v8.8.0], effMode(), effOf(), effSum(), renderSeEd()

### Community 31 - "route5"
Cohesion: 0.14
Nodes (21): F-records Records automatiques et objectifs [fait], Faits utiles [code], autoRecs(), boomMsg(), celebrate5(), checkGoals(), close(), goalCur() (+13 more)

### Community 32 - "70_stats6.js"
Cohesion: 0.14
Nodes (19): maybeBilan(), prevMk(), stats(), emptyArt(), pr7Layout(), bestIn(), car6(), cmpCard() (+11 more)

### Community 33 - "Inventaire par onglet"
Cohesion: 0.05
Nodes (55): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre (+47 more)

### Community 34 - "openSheet"
Cohesion: 0.20
Nodes (13): D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], openSheet(), bkImport(), pvHtml(), pvSheet(), wipeAll(), wipeOk() (+5 more)

### Community 35 - "Modules importants"
Cohesion: 0.35
Nodes (12): Modules importants, toast(), vdClean(), bkFromText(), bkGet(), bkParse(), bkParseA(), bkPick() (+4 more)

### Community 36 - "25_icon6.js"
Cohesion: 0.32
Nodes (11): renderSet25(), applyIcon(), iconDoc(), iconPng(), iconSvg(), iconTiles(), isDefIcon(), myIconHtml() (+3 more)

### Community 38 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 39 - "60_form6.js"
Cohesion: 0.13
Nodes (24): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], drawMeta5(), fDetSum(), drawMeta(), EG_C, egHtml(), feel6() (+16 more)

### Community 40 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 41 - "Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression"
Cohesion: 0.29
Nodes (6): Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte, Tests obligatoires (Playwright `dev/t16.py` + nouveaux)

### Community 42 - "badgeList"
Cohesion: 0.28
Nodes (9): D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), ctxSnap(), recN(), renderBadges5(), renderBadges(), renderJacket() (+1 more)

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.22
Nodes (8): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-style Réponses en mode caveman [décision]

### Community 44 - "PLN"
Cohesion: 0.19
Nodes (23): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, drawForm(), drawPerf(), openForm() (+15 more)

### Community 45 - "render"
Cohesion: 0.28
Nodes (13): calStep(), render(), renderDetail(), plCell(), plCellLab(), plDayHtml(), plDone(), plExDone() (+5 more)

### Community 46 - "load"
Cohesion: 0.29
Nodes (7): Architecture, load(), loadExtra(), v6Load(), bkNorm(), bkWith(), notesLoad()

### Community 47 - "89_crypt.mjs"
Cohesion: 0.52
Nodes (6): D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], b64(), ckDec(), ckEnc(), kdf(), unb64()

### Community 48 - "cross_file_calls"
Cohesion: 0.33
Nodes (3): cross_file_calls(), local_decl(), strip_js()

### Community 49 - "renderHome"
Cohesion: 0.14
Nodes (22): favList(), reward5(), hcard(), icBox(), afterRewards(), chalCard(), chalLab(), chalPick() (+14 more)

### Community 50 - "vChart"
Cohesion: 0.40
Nodes (6): bChart(), chartAria(), lineChart(), renderBW5(), vChart(), chart6()

### Community 52 - "sw.js"
Cohesion: 0.67
Nodes (3): F, spAct(), spQueue()

### Community 58 - "afterAdd"
Cohesion: 0.24
Nodes (13): renderStats(), wStreak(), v6Saved(), flame(), ring(), afterAdd(), helloPick(), MSG (+5 more)

### Community 59 - "88_coach.mjs"
Cohesion: 0.33
Nodes (6): F-coach Rapport pour un coach [fait v8.8.0], cO, coachRange(), coachSheet(), CP, opt()

## Knowledge Gaps
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `61_seance9.js`, `ico`, `56_ill7.js`, `15_backup.js`, `Décisions de Diego (à respecter)`, `74_install.js`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `77_ana.js`, `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)`, `rmOn`, `66_mesures.js`, `plMoveTo`, `81_defi.js`, `renderHome`, `plSave`, `67_plan.js`, `Faits utiles [code]`, `70_stats6.js`, `Inventaire par onglet`, `openSheet`, `60_form6.js`, `badgeList`, `PLN`, `render`, `load`, `afterAdd`, `88_coach.mjs`?**
  _High betweenness centrality (0.276) - this node is a cross-community bridge._
- **Are the 159 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 159 INFERRED edges - model-reasoned connections that need verification._
- **Should `61_seance9.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06315789473684211 - nodes in this community are weakly interconnected._
- **Why does `save()` connect `ico` to `61_seance9.js`, `ico`, `15_backup.js`, `Décisions de Diego (à respecter)`, `85_share6.js`, `77_ana.js`, `app.js`, `62_nutri.js`, `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)`, `rmOn`, `route`, `66_mesures.js`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `snack`, `pickVoice`, `plMoveTo`, `81_defi.js`, `plSave`, `67_plan.js`, `Faits utiles [code]`, `route5`, `70_stats6.js`, `Inventaire par onglet`, `25_icon6.js`, `badgeList`, `PLN`, `renderHome`, `afterAdd`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._
- **Are the 81 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 81 INFERRED edges - model-reasoned connections that need verification._
- **Should `ico` be split into smaller, more focused modules?**
  _Cohesion score 0.0600383408853259 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `plMoveTo` to `brain.py`, `56_ill7.js`, `plSave`, `PLN`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._