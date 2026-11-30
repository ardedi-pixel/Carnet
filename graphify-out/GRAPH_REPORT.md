# Graph Report - Carnet  (2026-11-30)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1401 nodes · 4515 edges · 42 communities (38 shown, 4 thin omitted)
- Extraction: 62% EXTRACTED · 38% INFERRED · 0% AMBIGUOUS · INFERRED: 1729 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `52c1f5a9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- 63_supp.js
- 56_ill7.js
- 15_backup.js
- Inventaire par onglet
- json
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- 78_recov.js
- app.js
- 62_nutri.js
- trS
- 70_stats6.js
- route
- re
- Décisions depuis la v8.8.0
- pickVoice
- ico
- rmOn
- 50_rewards6.js
- save
- 67_plan.js
- ico
- save
- 71_jacket7.js
- 64_notes.js
- plMoveTo
- 60_form6.js
- 77_ana.js
- Deuxième cerveau du projet Carnet
- cross_file_calls
- mem_mentions
- Exigences et préférences de Diego
- Corrigés
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- 40_home6.js
- sw.js
- 94_dict.js
- session_start.sh
- 58_foods.js

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 164 edges
2. `ico()` - 81 edges
3. `save()` - 74 edges
4. `SP()` - 48 edges
5. `toast()` - 47 edges
6. `openSheet()` - 44 edges
7. `trS()` - 41 edges
8. `charSvg()` - 41 edges
9. `Inventaire par onglet` - 40 edges
10. `spToday()` - 35 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `v7.5.0 (28/11/2026) : PUBLIÉE (compléments alimentaires : cycles, routine, rappels, calendrier, historique)` --references--> `spIcsState()`  [INFERRED]
  dev/PLAN.md → dev/src/js/63_suppn.js
- `B-v8.8-1 Mode séance : le bouton fixé en bas cachait le réglage d'effort [corrigé v8.8.0] [test]` --references--> `lvDraw()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/68_live.js
- `v7.7.0 (28/11/2026) : PUBLIÉE (planificateur : programmes, séances prévues, prévu / réalisé, détail par série)` --references--> `plBoot()`  [INFERRED]
  dev/PLAN.md → dev/src/js/67_plan.js
- `D-v7.0 accueil minimaliste, onglet Nutrition [décision]` --references--> `renderHome()`  [INFERRED]
  dev/brain/DECISIONS.md → dev/src/js/40_home6.js

## Import Cycles
- None detected.

## Communities (42 total, 4 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.15
Nodes (29): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+21 more)

### Community 1 - "Modules importants"
Cohesion: 0.06
Nodes (100): Modules importants, D-v7.8 mode séance, analyse par exercice [décision], D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], F-effort Effort RPE / RIR [fait v8.8.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0] (+92 more)

### Community 2 - "63_supp.js"
Cohesion: 0.06
Nodes (147): D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], SP(), SP_OK, spAdd(), spAt(), spById() (+139 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.08
Nodes (74): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.1 système saison × activité [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], Décisions de Diego (à respecter), F-accueil Accueil immersif [fait v7.2.0] (+66 more)

### Community 4 - "15_backup.js"
Cohesion: 0.08
Nodes (56): D-v7.6 évolution majeure par étapes, pas de cloud [décision], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], openSheet(), bkAfterLoad(), bkAfterSave(), bkApply(), bkBoot() (+48 more)

### Community 5 - "Inventaire par onglet"
Cohesion: 0.06
Nodes (51): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], Carnet de notes (v7.2, `src/js/64_notes.js`), F-installation Installation, partage, iPhone et Android [fait v7.4.0], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], Fonctionnalités (+43 more)

### Community 6 - "json"
Cohesion: 0.16
Nodes (4): missing(), norm(), _dd(), mk()

### Community 7 - "20_chars.js"
Cohesion: 0.06
Nodes (84): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), applyAcc(), chCR(), chFit(), chRL(), curTh() (+76 more)

### Community 8 - "85_share6.js"
Cohesion: 0.11
Nodes (54): v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), fitTxt(), renderSet25(), rrect(), shareCard5(), shareFile(), svgImg() (+46 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.07
Nodes (45): B-004 Tests des bilans qui échouaient le lundi [corrigé, non publié] [test], D-v8.3 bilans, comparaison, défis [décision], F-bilans Bilans et comparaison de périodes [fait v8.3.0], F-coach Rapport pour un coach [fait v8.8.0], F-defis Défis personnalisés [fait v8.3.0], curAcc(), bilData(), bilDays() (+37 more)

### Community 10 - "78_recov.js"
Cohesion: 0.33
Nodes (10): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+2 more)

### Community 11 - "app.js"
Cohesion: 0.07
Nodes (45): F-records Records automatiques et objectifs [fait], addLink(), advHtml(), autoRecs(), badgeList(), bestWStreak(), boomMsg(), celebrate5() (+37 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.06
Nodes (74): v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), bwRefresh(), bwSheet(), bwSorted(), bwStatus(), bwTrend(), mzDelta(), poidsCard() (+66 more)

### Community 14 - "trS"
Cohesion: 0.08
Nodes (34): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+26 more)

### Community 15 - "70_stats6.js"
Cohesion: 0.10
Nodes (34): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), bChart(), chartAria(), lineChart(), perfHas() (+26 more)

### Community 16 - "route"
Cohesion: 0.22
Nodes (13): v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), helpify(), miniSync(), plxTick(), renderTabs(), route(), sheetDrag(), TABS6 (+5 more)

### Community 17 - "re"
Cohesion: 0.17
Nodes (13): decls(), esm(), found(), is_ui(), literals(), load_dict(), no_emo(), scan() (+5 more)

### Community 21 - "Décisions depuis la v8.8.0"
Cohesion: 0.20
Nodes (9): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], Décisions de Diego (+1 more)

### Community 23 - "pickVoice"
Cohesion: 0.19
Nodes (16): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], audioOn(), pickVoice(), say(), sGo(), sTest(), sTick() (+8 more)

### Community 25 - "ico"
Cohesion: 0.17
Nodes (20): onbGo(), showOnb(), thOk(), chips6(), icoWizard(), importCode(), LANGS, onbCode() (+12 more)

### Community 26 - "rmOn"
Cohesion: 0.17
Nodes (18): v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, checkUpd(), confetti(), maybeBilan(), prevMk(), reward5(), showBilan5(), sWin() (+10 more)

### Community 27 - "50_rewards6.js"
Cohesion: 0.17
Nodes (22): skNext(), ico(), hcard(), renderHome(), afterRewards(), chalCard(), chalLab(), chalPick() (+14 more)

### Community 28 - "save"
Cohesion: 0.38
Nodes (10): F-skills Skills sans jeu [fait v8.1.0], renderSkills(), skBar(), skCur(), SKD, skDetail(), skN(), skPre() (+2 more)

### Community 29 - "67_plan.js"
Cohesion: 0.14
Nodes (28): plAct(), plActivate(), plAddX(), plBoot(), plDaysTxt(), PLDN, plDow(), plDrop() (+20 more)

### Community 30 - "ico"
Cohesion: 0.17
Nodes (20): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé, non publié] [test], plCell(), plCellLab(), plDayHtml(), plDone(), plExDone(), plFormClear(), plFormOpen() (+12 more)

### Community 31 - "save"
Cohesion: 0.11
Nodes (31): F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0], actSheet(), addExercise(), calStep(), close(), delSession(), goTo(), load() (+23 more)

### Community 32 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 33 - "64_notes.js"
Cohesion: 0.09
Nodes (32): Architecture, D-v8.4 recherche, observations, assistant [décision], D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], F-recherche Recherche globale [fait v8.4.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], v6Load(), exNotes() (+24 more)

### Community 35 - "plMoveTo"
Cohesion: 0.11
Nodes (22): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], D-v7.7 planificateur [décision], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+14 more)

### Community 36 - "60_form6.js"
Cohesion: 0.18
Nodes (13): drawForm(), drawMeta5(), drawPerf(), favList(), fDetSum(), lastPerfOf(), drawMeta(), EG_C (+5 more)

### Community 37 - "77_ana.js"
Cohesion: 0.17
Nodes (20): D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), anBody(), anEst(), ANG, anOver(), anOverHtml() (+12 more)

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
Cohesion: 0.11
Nodes (20): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé, non publié] [code], B-v6.2-1 Démarrage animé qui ignorait le réglage avec « Réduire les animations » [corrigé v6.2.1] [test], B-v6.2-2 Minuteur illisible en thème clair [corrigé v6.2.0], B-v7.3-1 Le choix de la coupe ne changeait rien [corrigé v7.3.0], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], B-v8.7-2 L'accueil affichait encore « N semaines d'affilée » (oubli de la phase 2) [corrigé v8.7.0] (+12 more)

### Community 45 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.06
Nodes (51): B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], F-outils Outils rangés et glossaire [fait v8.6.0], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h) (+43 more)

### Community 46 - "40_home6.js"
Cohesion: 0.13
Nodes (22): relDay(), renderStats(), wStreak(), v6Saved(), animRings(), HCARDS, hdr6(), homeMsg() (+14 more)

### Community 52 - "sw.js"
Cohesion: 0.67
Nodes (3): F, spAct(), spQueue()

## Knowledge Gaps
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `63_supp.js`, `56_ill7.js`, `15_backup.js`, `Inventaire par onglet`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `78_recov.js`, `app.js`, `62_nutri.js`, `70_stats6.js`, `50_rewards6.js`, `save`, `67_plan.js`, `ico`, `save`, `64_notes.js`, `plMoveTo`, `77_ana.js`, `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)`?**
  _High betweenness centrality (0.277) - this node is a cross-community bridge._
- **Are the 163 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 163 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.05531135531135531 - nodes in this community are weakly interconnected._
- **Why does `plMoveTo()` connect `plMoveTo` to `Modules importants`, `Deuxième cerveau du projet Carnet`, `67_plan.js`, `ico`, `save`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Are the 80 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `drawPerf()`) actually correct?**
  _`ico()` has 80 INFERRED edges - model-reasoned connections that need verification._
- **Should `63_supp.js` be split into smaller, more focused modules?**
  _Cohesion score 0.059514348785871966 - nodes in this community are weakly interconnected._
- **Why does `save()` connect `save` to `Modules importants`, `63_supp.js`, `56_ill7.js`, `15_backup.js`, `Inventaire par onglet`, `85_share6.js`, `81_bilan.js`, `78_recov.js`, `app.js`, `62_nutri.js`, `70_stats6.js`, `pickVoice`, `ico`, `rmOn`, `50_rewards6.js`, `save`, `67_plan.js`, `64_notes.js`, `plMoveTo`, `77_ana.js`, `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)`, `40_home6.js`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._