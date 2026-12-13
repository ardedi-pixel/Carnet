# Graph Report - Carnet  (2026-12-13)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1550 nodes · 4838 edges · 69 communities (63 shown, 6 thin omitted)
- Extraction: 62% EXTRACTED · 38% INFERRED · 0% AMBIGUOUS · INFERRED: 1843 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5abb9038`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- 79_lib.js
- Modules importants
- 56_ill7.js
- 15_backup.js
- Décisions de Diego (à respecter)
- 80_timers6.js
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- pfPanel
- route5
- 62_nutri.js
- 10_core6.js
- trS
- plSave
- json
- 66_mesures.js
- 77_ana.js
- 61_seance9.js
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- re
- pickVoice
- Corrigés
- ico
- changes
- 88_coach.mjs
- 59_mobile9.js
- 67_plan.js
- Faits utiles [code]
- 81_defi.js
- 70_stats9.js
- 64_notes.js
- celebrate
- 78_recov.js
- plPick
- P
- Inventaire par onglet
- PLN
- Deuxième cerveau du projet Carnet
- snack
- plMerge
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- lbTy
- app.js
- common.py
- 60_form6.js
- renderHome
- r1
- Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression
- sw.js
- pickVoice
- 94_dict.js
- session_start.sh
- 58_foods.js
- 62_nutri9.js
- afterAdd
- vChart
- 70_stats6.js
- route
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- badgeList
- nf
- PROMPT-REFONTE-9.md
- CoachOS, page « TNF Coaching App » (lue le 2026-12-05)
- rmOn
- LISEZMOI.md

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 167 edges
2. `ico()` - 82 edges
3. `save()` - 71 edges
4. `SP()` - 48 edges
5. `toast()` - 46 edges
6. `openSheet()` - 46 edges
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
- `Comparaison avec Carnet `[code]`` --references--> `exNotesHtml()`  [INFERRED]
  dev/brain/CONCURRENCE.md → dev/src/js/86_saisie.mjs
- `Modules importants` --references--> `m9Num()`  [INFERRED]
  dev/brain/ARCHITECTURE.md → dev/src/js/59_mobile9.js

## Import Cycles
- None detected.

## Communities (69 total, 6 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.16
Nodes (27): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), build(), changes(), check(), code_files() (+19 more)

### Community 1 - "79_lib.js"
Cohesion: 0.10
Nodes (45): D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], v8.2.0 (28/11/2026) : PUBLIÉE (bibliothèque d'exercices, remplacements, lest et assistance, EMOM / AMRAP / For Time), v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), mgOf(), renderGuideList(), showGuide() (+37 more)

### Community 2 - "Modules importants"
Cohesion: 0.06
Nodes (150): Modules importants, D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], openSheet(), SP(), SP_OK, spAdd() (+142 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.07
Nodes (84): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+76 more)

### Community 4 - "15_backup.js"
Cohesion: 0.07
Nodes (69): D-v7.6 évolution majeure par étapes, pas de cloud [décision], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], addLink(), delSession(), load(), onbGo(), packData() (+61 more)

### Community 5 - "Décisions de Diego (à respecter)"
Cohesion: 0.06
Nodes (54): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+46 more)

### Community 6 - "80_timers6.js"
Cohesion: 0.07
Nodes (49): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], Carnet de notes (v7.2, `src/js/64_notes.js`), F-installation Installation, partage, iPhone et Android [fait v7.4.0], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Fonctionnalités, iPhone et Android, installation, partage (v7.4), Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4) (+41 more)

### Community 7 - "20_chars.js"
Cohesion: 0.12
Nodes (51): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE (+43 more)

### Community 8 - "85_share6.js"
Cohesion: 0.10
Nodes (55): v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), fitTxt(), renderSet25(), rrect(), shareCard5(), shareFile(), svgImg() (+47 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.19
Nodes (22): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], F-bilans Bilans et comparaison de périodes [fait v8.3.0], F-coach Rapport pour un coach [fait v8.8.0], bilData(), bilDays(), bilDraw(), bilHtml(), BILK (+14 more)

### Community 10 - "pfPanel"
Cohesion: 0.29
Nodes (12): D-v7.8 mode séance, analyse par exercice [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], pf1rm(), pfBW(), pfMetrics(), PFP, pfPanel(), PFPL (+4 more)

### Community 11 - "route5"
Cohesion: 0.19
Nodes (13): F-records Records automatiques et objectifs [fait], boomMsg(), celebrate5(), checkGoals(), goalCur(), renderGoals(), renderRecs(), renderSet() (+5 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.17
Nodes (28): setHead(), dayHas(), dayTot(), itFood(), itName(), itQty(), itv(), kfmt() (+20 more)

### Community 13 - "10_core6.js"
Cohesion: 0.12
Nodes (26): F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), applyAcc(), chCR(), chFit(), chRL(), curTh(), FONTS (+18 more)

### Community 14 - "trS"
Cohesion: 0.06
Nodes (54): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+46 more)

### Community 15 - "plSave"
Cohesion: 0.21
Nodes (16): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], v7.7.0 (28/11/2026) : PUBLIÉE (planificateur : programmes, séances prévues, prévu / réalisé, détail par série), v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plBoot(), plDow(), plDrDel(), plEnd() (+8 more)

### Community 16 - "json"
Cohesion: 0.15
Nodes (3): missing(), norm(), mk()

### Community 17 - "66_mesures.js"
Cohesion: 0.11
Nodes (38): v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), relDay(), relDay2(), bwRefresh(), bwSheet(), bwSorted(), bwStatus(), bwTrend() (+30 more)

### Community 18 - "77_ana.js"
Cohesion: 0.17
Nodes (20): D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), anBody(), anEst(), ANG, anOver(), anOverHtml() (+12 more)

### Community 19 - "61_seance9.js"
Cohesion: 0.14
Nodes (24): F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], form(), s9Card(), s9Copy(), s9Day(), s9DraftGet(), s9DraftSave(), s9Draw() (+16 more)

### Community 20 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.11
Nodes (17): Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé, v7.0.0 (26/11/2026) : accueil minimaliste, univers de saison, module Nutrition (+9 more)

### Community 21 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.32
Nodes (13): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), perfHas(), perfMax(), plTiles(), progData(), progList() (+5 more)

### Community 22 - "re"
Cohesion: 0.15
Nodes (13): decls(), esm(), found(), is_ui(), literals(), load_dict(), no_emo(), scan() (+5 more)

### Community 23 - "pickVoice"
Cohesion: 0.20
Nodes (14): audioOn(), confetti(), reward5(), say(), sGo(), sTest(), sTick(), sWin() (+6 more)

### Community 24 - "Corrigés"
Cohesion: 0.12
Nodes (15): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-v6.2-1 Démarrage animé qui ignorait le réglage avec « Réduire les animations » [corrigé v6.2.1] [test], B-v6.2-2 Minuteur illisible en thème clair [corrigé v6.2.0], B-v7.3-1 Le choix de la coupe ne changeait rien [corrigé v7.3.0] (+7 more)

### Community 25 - "ico"
Cohesion: 0.21
Nodes (19): curAcc(), ico(), bkImport(), cmpCard(), cmpHtml(), chips6(), icoWizard(), LANGS (+11 more)

### Community 26 - "changes"
Cohesion: 0.20
Nodes (6): bodies(), cross_file_calls(), func_hashes(), local_decl(), rel(), strip_js()

### Community 27 - "88_coach.mjs"
Cohesion: 0.18
Nodes (11): F-outils Outils rangés et glossaire [fait v8.6.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), glHtml(), GLOSS, glQ(), glSheet(), cO, coachRange() (+3 more)

### Community 28 - "59_mobile9.js"
Cohesion: 0.15
Nodes (22): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, hap9(), keep(), m9Dec(), m9En() (+14 more)

### Community 29 - "67_plan.js"
Cohesion: 0.12
Nodes (30): plEd(), plActivate(), plAddX(), plChanged(), plCmp(), plDayHtml(), plDaysTxt(), plDiff() (+22 more)

### Community 30 - "Faits utiles [code]"
Cohesion: 0.60
Nodes (5): F-effort Effort RPE / RIR [fait v8.8.0], effMode(), effOf(), effSum(), renderSeEd()

### Community 31 - "81_defi.js"
Cohesion: 0.28
Nodes (15): D-v8.3 bilans, comparaison, défis [décision], F-defis Défis personnalisés [fait v8.3.0], CH(), chCard(), chCur(), chEdit(), CHKD, chKind() (+7 more)

### Community 32 - "70_stats9.js"
Cohesion: 0.21
Nodes (15): F-progres9 Progrès : 3 indicateurs [fait v9.0.0], db9Area(), db9Bars(), db9Best(), db9Evo(), DB9G, db9More(), DB9P (+7 more)

### Community 33 - "64_notes.js"
Cohesion: 0.14
Nodes (20): D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], lastPerfOf(), exNotes(), nbDate(), nbGrow(), nbMatch() (+12 more)

### Community 34 - "celebrate"
Cohesion: 0.29
Nodes (7): maybeBilan(), prevMk(), showBilan5(), countUp(), rollNum(), celebrate(), showBilan()

### Community 35 - "78_recov.js"
Cohesion: 0.33
Nodes (10): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+2 more)

### Community 36 - "plPick"
Cohesion: 0.26
Nodes (13): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, plAct() (+5 more)

### Community 38 - "Inventaire par onglet"
Cohesion: 0.20
Nodes (10): F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], Inventaire par onglet, s9Pick() (+2 more)

### Community 39 - "PLN"
Cohesion: 0.16
Nodes (22): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], plCell(), plCellLab(), plDgEnd(), plFormClear(), plFormOpen() (+14 more)

### Community 40 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 41 - "snack"
Cohesion: 0.18
Nodes (20): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], Audit (2026-12-13, version 8.8.3) [code], Faits utiles [code], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande de Diego (« que tu publies la mise à jour de production »), addExercise(), autoRecs() (+12 more)

### Community 42 - "plMerge"
Cohesion: 0.40
Nodes (5): B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), plKeep(), plLog(), plMerge()

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.22
Nodes (8): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-style Réponses en mode caveman [décision]

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "lbTy"
Cohesion: 0.48
Nodes (7): perfSets(), perfTxt(), s9Delta(), s9SetsOf(), s9Sum(), lbTy(), shareCard()

### Community 46 - "app.js"
Cohesion: 0.10
Nodes (24): actSheet(), advHtml(), bestWStreak(), deloadInfo(), emHtml(), exportPDF(), lestHtml(), linkHtml() (+16 more)

### Community 47 - "common.py"
Cohesion: 0.24
Nodes (13): _dd(), editor(), formdrag(), move(), screens(), DD(), drag(), open_dev() (+5 more)

### Community 48 - "60_form6.js"
Cohesion: 0.13
Nodes (24): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], drawMeta5(), fDetSum(), drawMeta(), EG_C, egHtml(), feel6() (+16 more)

### Community 49 - "renderHome"
Cohesion: 0.17
Nodes (20): hcard(), icBox(), renderHome(), afterRewards(), chalCard(), chalLab(), chalPick(), chalProg() (+12 more)

### Community 50 - "r1"
Cohesion: 0.29
Nodes (10): n9Add(), nDayW(), nGrams(), nPush(), nqAdd(), nqFill(), nSave(), nutRefresh() (+2 more)

### Community 51 - "Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression"
Cohesion: 0.29
Nodes (6): Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte, Tests obligatoires (Playwright `dev/t16.py` + nouveaux)

### Community 52 - "sw.js"
Cohesion: 0.67
Nodes (3): F, spAct(), spQueue()

### Community 53 - "pickVoice"
Cohesion: 0.47
Nodes (6): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], pickVoice(), voiceList(), voiceScore(), voiceSel()

### Community 57 - "62_nutri9.js"
Cohesion: 0.20
Nodes (18): n9Alias(), n9Calc(), n9Draw(), n9Go(), n9Html(), n9Item(), n9Norm(), n9Parse() (+10 more)

### Community 58 - "afterAdd"
Cohesion: 0.20
Nodes (15): checkUpd(), maybeHello5(), noRestRun(), showHello(), wStreak(), emo(), v6Saved(), afterAdd() (+7 more)

### Community 59 - "vChart"
Cohesion: 0.33
Nodes (6): F-accessibilite Accessibilité [fait v8.5.0], bChart(), chartAria(), renderBW5(), renderTests(), vChart()

### Community 60 - "70_stats6.js"
Cohesion: 0.17
Nodes (14): favList(), stats(), emptyArt(), pr7Layout(), bestIn(), car6(), cdEnd(), cmpData() (+6 more)

### Community 61 - "route"
Cohesion: 0.17
Nodes (16): v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), goTo(), measureDyn(), closeCtx(), helpify(), miniSync(), plxTick(), renderTabs() (+8 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "badgeList"
Cohesion: 0.40
Nodes (5): badgeList(), ctxSnap(), recN(), renderBadges5(), renderBadges()

### Community 64 - "nf"
Cohesion: 0.40
Nodes (5): n9Food(), nf(), nfMap(), nutLoad(), nutOld()

### Community 69 - "CoachOS, page « TNF Coaching App » (lue le 2026-12-05)"
Cohesion: 0.22
Nodes (8): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre

### Community 70 - "rmOn"
Cohesion: 0.21
Nodes (11): v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, lineChart(), acc(), rmOn(), rmSync(), fx7P, fx7Step(), fx7Sync() (+3 more)

## Knowledge Gaps
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `79_lib.js`, `56_ill7.js`, `15_backup.js`, `Décisions de Diego (à respecter)`, `80_timers6.js`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `pfPanel`, `10_core6.js`, `trS`, `plSave`, `66_mesures.js`, `77_ana.js`, `88_coach.mjs`, `59_mobile9.js`, `67_plan.js`, `Faits utiles [code]`, `81_defi.js`, `70_stats9.js`, `64_notes.js`, `78_recov.js`, `plPick`, `Inventaire par onglet`, `PLN`, `snack`, `lbTy`, `60_form6.js`, `renderHome`, `afterAdd`, `badgeList`, `rmOn`?**
  _High betweenness centrality (0.270) - this node is a cross-community bridge._
- **Are the 166 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 166 INFERRED edges - model-reasoned connections that need verification._
- **Should `79_lib.js` be split into smaller, more focused modules?**
  _Cohesion score 0.10175763182238667 - nodes in this community are weakly interconnected._
- **Why does `save()` connect `15_backup.js` to `79_lib.js`, `Modules importants`, `Décisions de Diego (à respecter)`, `80_timers6.js`, `85_share6.js`, `pfPanel`, `route5`, `plSave`, `66_mesures.js`, `77_ana.js`, `61_seance9.js`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `pickVoice`, `ico`, `67_plan.js`, `Faits utiles [code]`, `81_defi.js`, `70_stats9.js`, `64_notes.js`, `celebrate`, `78_recov.js`, `PLN`, `snack`, `app.js`, `renderHome`, `r1`, `pickVoice`, `afterAdd`, `70_stats6.js`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 81 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 81 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.06043629573041338 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `plPick` to `brain.py`, `56_ill7.js`, `PLN`, `plSave`?**
  _High betweenness centrality (0.097) - this node is a cross-community bridge._