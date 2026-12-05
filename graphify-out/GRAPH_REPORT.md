# Graph Report - Carnet  (2026-12-05)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1410 nodes · 4570 edges · 53 communities (49 shown, 4 thin omitted)
- Extraction: 61% EXTRACTED · 39% INFERRED · 0% AMBIGUOUS · INFERRED: 1761 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a7179c4a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- 77_ana.js
- 63_supp.js
- 56_ill7.js
- 15_backup.js
- Inventaire par onglet
- json
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- Modules importants
- app.js
- 62_nutri.js
- PLN
- trS
- drawForm
- route
- re
- 74_install.js
- Corrigés
- 66_mesures.js
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- 71_jacket7.js
- pickVoice
- 25_icon6.js
- ico
- drawPerf
- 50_rewards6.js
- 78_recov.js
- 67_plan.js
- renderHome
- submitForm
- 70_stats6.js
- Décisions de Diego (à respecter)
- skDetail
- Inventaire par onglet
- Décisions depuis la v8.8.0
- 82_find.js
- rmOn
- vChart
- Deuxième cerveau du projet Carnet
- cross_file_calls
- mem_mentions
- Exigences et préférences de Diego
- countUp
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- badgeList
- afterAdd
- sw.js
- 94_dict.js
- session_start.sh
- 58_foods.js
- render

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

## Communities (53 total, 4 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.15
Nodes (29): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+21 more)

### Community 1 - "77_ana.js"
Cohesion: 0.18
Nodes (19): D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), anBody(), anEst(), ANG, anOver(), anOverHtml() (+11 more)

### Community 2 - "63_supp.js"
Cohesion: 0.06
Nodes (147): D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], SP(), SP_OK, spAdd(), spAt(), spById() (+139 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.07
Nodes (83): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+75 more)

### Community 4 - "15_backup.js"
Cohesion: 0.05
Nodes (80): D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], F-outils Outils rangés et glossaire [fait v8.6.0], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), actSheet(), load() (+72 more)

### Community 5 - "Inventaire par onglet"
Cohesion: 0.10
Nodes (30): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], Carnet de notes (v7.2, `src/js/64_notes.js`), F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Fonctionnalités, Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande) (+22 more)

### Community 6 - "json"
Cohesion: 0.16
Nodes (4): missing(), norm(), _dd(), mk()

### Community 7 - "20_chars.js"
Cohesion: 0.06
Nodes (85): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), acc(), applyAcc(), chCR(), chFit(), chRL() (+77 more)

### Community 8 - "85_share6.js"
Cohesion: 0.17
Nodes (37): v6.2.0 (26/11/2026) : PUBLIÉE, fitTxt(), rrect(), shareCard5(), shareFile(), svgImg(), shownName(), i7fam() (+29 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.11
Nodes (25): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], F-bilans Bilans et comparaison de périodes [fait v8.3.0], F-coach Rapport pour un coach [fait v8.8.0], bilBest(), bilData(), bilDays(), bilDraw(), bilHtml() (+17 more)

### Community 10 - "Modules importants"
Cohesion: 0.05
Nodes (107): Modules importants, D-v7.8 mode séance, analyse par exercice [décision], D-v8.2 fiches, remplacements, poids du corps, formats [décision], D-v8.3 bilans, comparaison, défis [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], F-defis Défis personnalisés [fait v8.3.0], F-effort Effort RPE / RIR [fait v8.8.0] (+99 more)

### Community 11 - "app.js"
Cohesion: 0.12
Nodes (20): addLink(), bestWStreak(), calStep(), emHtml(), exportPDF(), lestHtml(), linkHtml(), lkKeys() (+12 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (55): Architecture, setHead(), v6Load(), dayHas(), dayTot(), gfmt(), itFood(), itName() (+47 more)

### Community 13 - "PLN"
Cohesion: 0.27
Nodes (19): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plAct(), plActivate(), plBoot(), plDrop() (+11 more)

### Community 14 - "trS"
Cohesion: 0.05
Nodes (58): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+50 more)

### Community 15 - "drawForm"
Cohesion: 0.27
Nodes (14): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, drawForm(), openForm(), tmAct(), plFormClear() (+6 more)

### Community 16 - "route"
Cohesion: 0.19
Nodes (14): v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), goTo(), closeCtx(), miniSync(), plxTick(), renderTabs(), route(), sheetDrag() (+6 more)

### Community 17 - "re"
Cohesion: 0.17
Nodes (13): decls(), esm(), found(), is_ui(), literals(), load_dict(), no_emo(), scan() (+5 more)

### Community 18 - "74_install.js"
Cohesion: 0.20
Nodes (18): F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), isStandalone(), APP_URL, appShare(), i8hl(), i8icon(), i8page() (+10 more)

### Community 19 - "Corrigés"
Cohesion: 0.13
Nodes (14): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-v6.2-1 Démarrage animé qui ignorait le réglage avec « Réduire les animations » [corrigé v6.2.1] [test], B-v6.2-2 Minuteur illisible en thème clair [corrigé v6.2.0], B-v7.3-1 Le choix de la coupe ne changeait rien [corrigé v7.3.0], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], B-v8.7-2 L'accueil affichait encore « N semaines d'affilée » (oubli de la phase 2) [corrigé v8.7.0] (+6 more)

### Community 20 - "66_mesures.js"
Cohesion: 0.12
Nodes (34): F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), bwSheet(), bwSorted(), bwStatus(), bwTrend(), mzDelta(), poidsCard() (+26 more)

### Community 21 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.29
Nodes (14): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), loadExtra(), perfHas(), perfMax(), plTiles(), progData() (+6 more)

### Community 22 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 23 - "pickVoice"
Cohesion: 0.22
Nodes (14): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], audioOn(), pickVoice(), say(), sGo(), sTest(), sTick() (+6 more)

### Community 24 - "25_icon6.js"
Cohesion: 0.26
Nodes (14): renderSet25(), applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles(), isDefIcon() (+6 more)

### Community 25 - "ico"
Cohesion: 0.18
Nodes (22): onbGo(), showOnb(), ico(), helpify(), instClose(), chips6(), icoWizard(), importCode() (+14 more)

### Community 26 - "drawPerf"
Cohesion: 0.18
Nodes (13): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], D-v7.7 planificateur [décision], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), drawPerf(), lastPerfOf(), plPerfExtra() (+5 more)

### Community 27 - "50_rewards6.js"
Cohesion: 0.16
Nodes (20): favList(), hcard(), icBox(), afterRewards(), chalCard(), chalLab(), chalPick(), chalProg() (+12 more)

### Community 28 - "78_recov.js"
Cohesion: 0.33
Nodes (10): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+2 more)

### Community 29 - "67_plan.js"
Cohesion: 0.13
Nodes (21): plAddX(), plDaysTxt(), PLDN, plDow(), plEdDraw(), plEdit(), plEnd(), plExSum() (+13 more)

### Community 30 - "renderHome"
Cohesion: 0.16
Nodes (14): advHtml(), deloadInfo(), noRestRun(), relDay(), renderAdv(), renderSet(), renderWU(), route5() (+6 more)

### Community 31 - "submitForm"
Cohesion: 0.21
Nodes (14): F-records Records automatiques et objectifs [fait], autoRecs(), boomMsg(), celebrate5(), checkGoals(), close(), ctxSnap(), goalCur() (+6 more)

### Community 32 - "70_stats6.js"
Cohesion: 0.17
Nodes (16): stats(), emptyArt(), pr7Layout(), bestIn(), car6(), cmpCard(), cmpData(), cmpHtml() (+8 more)

### Community 33 - "Décisions de Diego (à respecter)"
Cohesion: 0.22
Nodes (10): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], D-v7.6 évolution majeure par étapes, pas de cloud [décision], Décisions de Diego (à respecter), F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0] (+2 more)

### Community 34 - "skDetail"
Cohesion: 0.35
Nodes (11): D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], renderSkills(), skBar(), skCur(), SKD, skDetail(), skN() (+3 more)

### Community 35 - "Inventaire par onglet"
Cohesion: 0.24
Nodes (11): D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-accessibilite Accessibilité [fait v8.5.0], F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], Inventaire par onglet, noteOpen() (+3 more)

### Community 36 - "Décisions depuis la v8.8.0"
Cohesion: 0.20
Nodes (9): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], Décisions de Diego (+1 more)

### Community 37 - "82_find.js"
Cohesion: 0.31
Nodes (10): D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdDate(), fdDraw(), fdHay(), FDK, fdOpen(), fdRun() (+2 more)

### Community 38 - "rmOn"
Cohesion: 0.33
Nodes (10): v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, confetti(), reward5(), sWin(), rmOn(), rmSync(), rollNum(), celebrate() (+2 more)

### Community 39 - "vChart"
Cohesion: 0.33
Nodes (7): bChart(), chartAria(), lineChart(), renderBW5(), renderTests(), vChart(), chart6()

### Community 40 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 41 - "cross_file_calls"
Cohesion: 0.33
Nodes (3): cross_file_calls(), local_decl(), strip_js()

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.22
Nodes (8): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-style Réponses en mode caveman [décision]

### Community 44 - "countUp"
Cohesion: 0.40
Nodes (6): bilanData(), maybeBilan(), prevMk(), showBilan5(), countUp(), showBilan()

### Community 45 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.08
Nodes (38): B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être) (+30 more)

### Community 46 - "badgeList"
Cohesion: 0.50
Nodes (4): badgeList(), recN(), renderBadges5(), renderBadges()

### Community 47 - "afterAdd"
Cohesion: 0.22
Nodes (14): checkUpd(), maybeHello5(), showHello(), wStreak(), emo(), v6Saved(), afterAdd(), helloPick() (+6 more)

### Community 52 - "sw.js"
Cohesion: 0.67
Nodes (3): F, spAct(), spQueue()

### Community 58 - "render"
Cohesion: 0.17
Nodes (23): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], delSession(), render(), renderDetail(), sAct(), ctxMenu(), plCell(), plCellLab() (+15 more)

## Knowledge Gaps
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `77_ana.js`, `63_supp.js`, `56_ill7.js`, `15_backup.js`, `Inventaire par onglet`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `62_nutri.js`, `PLN`, `trS`, `drawForm`, `74_install.js`, `66_mesures.js`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `25_icon6.js`, `drawPerf`, `78_recov.js`, `67_plan.js`, `renderHome`, `70_stats6.js`, `Décisions de Diego (à respecter)`, `skDetail`, `Inventaire par onglet`, `82_find.js`, `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)`, `badgeList`, `render`?**
  _High betweenness centrality (0.278) - this node is a cross-community bridge._
- **Are the 163 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 163 INFERRED edges - model-reasoned connections that need verification._
- **Should `63_supp.js` be split into smaller, more focused modules?**
  _Cohesion score 0.059514348785871966 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `PLN` to `brain.py`, `56_ill7.js`, `drawPerf`, `drawForm`, `render`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._
- **Are the 80 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `drawPerf()`) actually correct?**
  _`ico()` has 80 INFERRED edges - model-reasoned connections that need verification._
- **Should `56_ill7.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07030205827318899 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `brain.py` to `PLN`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._