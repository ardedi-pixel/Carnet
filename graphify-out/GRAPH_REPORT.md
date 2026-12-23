# Graph Report - Carnet  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1681 nodes · 5197 edges · 70 communities (63 shown, 7 thin omitted)
- Extraction: 62% EXTRACTED · 38% INFERRED · 0% AMBIGUOUS · INFERRED: 1967 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fd185d80`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- 79_lib.js
- 63_supp.js
- 56_ill7.js
- 15_backup.js
- Décisions depuis la v8.8.0
- 74_install.js
- 20_chars.js
- 61_voix.mjs
- 81_bilan.js
- trS
- 70_stats6.js
- 62_nutri.js
- save
- 85_share6.js
- route
- json
- 70_stats9.js
- 77_ana.js
- 61_seance9.js
- 25_icon6.js
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- re
- pickVoice
- Corrigés
- Inventaire par onglet
- rmOn
- ico
- 59_mobile9.js
- 67_plan.js
- B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test]
- 71_jacket7.js
- pfPanel
- badgeList
- 78_recov.js
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- drawForm
- Deuxième cerveau du projet Carnet
- vChart
- skDetail
- 64_notes.js
- loadExtra
- glQ
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- tour921.py
- app.js
- datetime
- 60_form6.js
- 50_rewards6.js
- dataFix
- render
- 94_dict.js
- session_start.sh
- 58_foods.js
- voix921.py
- ref_app
- CoachOS, page « TNF Coaching App » (lue le 2026-12-05)
- plMerge
- renderHome
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- PROMPT-REFONTE-9.md
- sw.js
- afterAdd
- 60_form6.js
- LISEZMOI.md
- 87_effort.mjs
- mobile92/LISEZMOI.md
- 60_voixmots.mjs

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 171 edges
2. `ico()` - 84 edges
3. `save()` - 75 edges
4. `SP()` - 48 edges
5. `toast()` - 48 edges
6. `openSheet()` - 48 edges
7. `Inventaire par onglet` - 46 edges
8. `trS()` - 42 edges
9. `charSvg()` - 41 edges
10. `Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)` - 38 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande de Diego (« une fois tout ça de fait oui publie la 9.2.1 »)` --references--> `rep()`  [INFERRED]
  dev/PLAN.md → sw.js
- `v7.5.0 (28/11/2026) : PUBLIÉE (compléments alimentaires : cycles, routine, rappels, calendrier, historique)` --references--> `spIcsState()`  [INFERRED]
  dev/PLAN.md → dev/src/js/63_suppn.js
- `B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test]` --references--> `s9Sum()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/61_seance9.js
- `Minuteur (v7.4)` --references--> `tmRestore()`  [INFERRED]
  dev/brain/FEATURES.md → dev/src/js/80_timers6.js

## Import Cycles
- None detected.

## Communities (70 total, 7 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.13
Nodes (32): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+24 more)

### Community 1 - "79_lib.js"
Cohesion: 0.15
Nodes (34): F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], mgOf(), renderGuideList(), showGuide(), tipsFor(), anMap(), LB(), lbAltHtml() (+26 more)

### Community 2 - "63_supp.js"
Cohesion: 0.06
Nodes (147): D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], SP(), SP_OK, spAdd(), spAt(), spById() (+139 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.11
Nodes (61): D-v7.1 système saison × activité [décision], D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), v7.1.0 (27/11/2026) : système central d'illustrations de saison, calendrier en scènes, mesures, carnet nutrition, v7.3.0 (27/11/2026) : PUBLIÉE (répétition au toucher, hip thrust, coupe, veste de saison, badges), myChar() (+53 more)

### Community 4 - "15_backup.js"
Cohesion: 0.06
Nodes (77): D-v7.6 évolution majeure par étapes, pas de cloud [décision], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-coach Rapport pour un coach [fait v8.8.0], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], load(), openSheet() (+69 more)

### Community 5 - "Décisions depuis la v8.8.0"
Cohesion: 0.13
Nodes (14): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+6 more)

### Community 6 - "74_install.js"
Cohesion: 0.20
Nodes (18): F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), APP_URL, appShare(), i8hl(), i8icon(), i8page(), i8svg() (+10 more)

### Community 7 - "20_chars.js"
Cohesion: 0.06
Nodes (85): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), acc(), applyAcc(), chCR(), chFit(), chRL() (+77 more)

### Community 8 - "61_voix.mjs"
Cohesion: 0.16
Nodes (28): F-voix921 Dicter sa séance [fait v9.2.1], draw(), fail(), glued(), halt(), index(), kbd(), keep (+20 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.12
Nodes (24): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], D-v8.3 bilans, comparaison, défis [décision], F-bilans Bilans et comparaison de périodes [fait v8.3.0], bilData(), bilDays(), bilDraw(), bilHtml(), BILK (+16 more)

### Community 10 - "trS"
Cohesion: 0.07
Nodes (39): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+31 more)

### Community 11 - "70_stats6.js"
Cohesion: 0.12
Nodes (21): favList(), maybeBilan(), prevMk(), stats(), emptyArt(), pr7Layout(), bestIn(), car6() (+13 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (60): setHead(), n9Add(), n9Alias(), n9Calc(), n9Draw(), n9Food(), n9Go(), n9Html() (+52 more)

### Community 13 - "save"
Cohesion: 0.25
Nodes (17): F-defis Défis personnalisés [fait v8.3.0], addExercise(), save(), addAll(), CH(), chCard(), chCur(), chEdit() (+9 more)

### Community 14 - "85_share6.js"
Cohesion: 0.15
Nodes (41): v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), fitTxt(), rrect(), sAct(), shareCard5(), shareFile(), svgImg() (+33 more)

### Community 15 - "route"
Cohesion: 0.18
Nodes (16): v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), actSheet(), closeCtx(), ctxMenu(), helpify(), miniSync(), plxTick(), renderTabs() (+8 more)

### Community 16 - "json"
Cohesion: 0.10
Nodes (5): missing(), norm(), _dd(), mk(), one()

### Community 17 - "70_stats9.js"
Cohesion: 0.21
Nodes (15): F-progres9 Progrès : 3 indicateurs [fait v9.0.0], db9Area(), db9Bars(), db9Best(), db9Evo(), DB9G, db9More(), DB9P (+7 more)

### Community 18 - "77_ana.js"
Cohesion: 0.14
Nodes (23): D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plPerfPlan(), plRefresh(), plRx(), plSets(), anBody(), anEst() (+15 more)

### Community 19 - "61_seance9.js"
Cohesion: 0.05
Nodes (73): B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »), close() (+65 more)

### Community 20 - "25_icon6.js"
Cohesion: 0.26
Nodes (14): renderSet25(), applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles(), isDefIcon() (+6 more)

### Community 21 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.32
Nodes (13): B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), perfHas(), perfMax(), plTiles(), progData(), progList() (+5 more)

### Community 22 - "re"
Cohesion: 0.14
Nodes (14): local_decl(), decls(), esm(), found(), is_ui(), literals(), load_dict(), no_emo() (+6 more)

### Community 23 - "pickVoice"
Cohesion: 0.19
Nodes (17): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], audioOn(), pickVoice(), say(), sGo(), sTest(), sTick() (+9 more)

### Community 24 - "Corrigés"
Cohesion: 0.08
Nodes (24): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test] (+16 more)

### Community 25 - "Inventaire par onglet"
Cohesion: 0.21
Nodes (12): D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], Inventaire par onglet (+4 more)

### Community 26 - "rmOn"
Cohesion: 0.27
Nodes (12): v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, confetti(), reward5(), showBilan5(), sWin(), rmOn(), rmSync(), countUp() (+4 more)

### Community 27 - "ico"
Cohesion: 0.24
Nodes (17): onbGo(), showOnb(), ico(), chips6(), icoWizard(), LANGS, packCode(), renderApEd() (+9 more)

### Community 28 - "59_mobile9.js"
Cohesion: 0.13
Nodes (25): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, submitForm(), hap9(), keep() (+17 more)

### Community 29 - "67_plan.js"
Cohesion: 0.12
Nodes (41): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plAct(), plActivate(), plAddX(), plBoot() (+33 more)

### Community 30 - "B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test]"
Cohesion: 0.24
Nodes (12): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], F-records Records automatiques et objectifs [fait], autoRecs(), boomMsg(), celebrate5(), checkGoals(), goalCur(), renderGoals() (+4 more)

### Community 31 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 32 - "pfPanel"
Cohesion: 0.19
Nodes (20): D-v7.8 mode séance, analyse par exercice [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0], perfSets(), perfTxt(), s9Delta(), s9SetsOf(), s9Sum() (+12 more)

### Community 33 - "badgeList"
Cohesion: 0.32
Nodes (8): F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), ctxSnap(), recN(), renderBadges5(), renderBadges(), renderJacket(), jacketSvg()

### Community 34 - "78_recov.js"
Cohesion: 0.33
Nodes (10): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+2 more)

### Community 35 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.10
Nodes (19): Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé, v7.0.0 (26/11/2026) : accueil minimaliste, univers de saison, module Nutrition (+11 more)

### Community 36 - "drawForm"
Cohesion: 0.14
Nodes (23): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Faits utiles [code] (+15 more)

### Community 37 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 38 - "vChart"
Cohesion: 0.22
Nodes (11): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], F-accessibilite Accessibilité [fait v8.5.0], bChart(), chartAria(), lineChart(), renderBW5(), renderTests(), tstCurve() (+3 more)

### Community 39 - "skDetail"
Cohesion: 0.35
Nodes (12): Modules importants, D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], renderSkills(), skBar(), skCur(), SKD, skDetail() (+4 more)

### Community 40 - "64_notes.js"
Cohesion: 0.13
Nodes (23): D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], exNotes(), nbDate(), nbGrow(), nbMatch(), NCATS, NCN (+15 more)

### Community 41 - "loadExtra"
Cohesion: 0.15
Nodes (12): Architecture, Architecture, Construire, tester, vérifier, Publier (seulement avec l'accord de Diego), Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande de Diego (« une fois tout ça de fait oui publie la 9.2.1 ») (+4 more)

### Community 42 - "glQ"
Cohesion: 0.38
Nodes (6): F-outils Outils rangés et glossaire [fait v8.6.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), glHtml(), GLOSS, glQ(), glSheet()

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.22
Nodes (8): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-style Réponses en mode caveman [décision]

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "tour921.py"
Cohesion: 0.18
Nodes (13): D(), donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte() (+5 more)

### Community 46 - "app.js"
Cohesion: 0.09
Nodes (30): F-seance9 Séance après coup, tableau de séries [fait v9.0.0], addLink(), advHtml(), calStep(), deloadInfo(), emHtml(), emPrev(), exportPDF() (+22 more)

### Community 47 - "datetime"
Cohesion: 0.18
Nodes (10): DD(), open_dev(), seed(), tap(), editor(), form_drag(), T(), DD() (+2 more)

### Community 48 - "60_form6.js"
Cohesion: 0.26
Nodes (15): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], fDetSum(), wodForm(), wodHtml(), WODK, wodN(), wodOf() (+7 more)

### Community 49 - "50_rewards6.js"
Cohesion: 0.19
Nodes (17): afterRewards(), chalCard(), chalLab(), chalPick(), chalProg(), chalSugg(), chalSync(), goalBlocks() (+9 more)

### Community 50 - "dataFix"
Cohesion: 0.61
Nodes (8): dataFix(), vdDate(), vdDV(), vdNum(), vdObj(), vdPerf(), vdSess(), vdStrs()

### Community 53 - "render"
Cohesion: 0.18
Nodes (23): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], render(), renderDetail(), plCell(), plCellLab(), plDayHtml(), plDgEnd() (+15 more)

### Community 57 - "voix921.py"
Cohesion: 0.51
Nodes (10): android(), dictee(), form(), ok(), opn(), pannes(), run(), sans() (+2 more)

### Community 58 - "ref_app"
Cohesion: 0.31
Nodes (9): D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], v8.7.0 (29/11/2026) : audit correctif, phase 3 (consolidation technique), exById(), exId(), exIdAlign(), exIdSync(), isObj() (+1 more)

### Community 59 - "CoachOS, page « TNF Coaching App » (lue le 2026-12-05)"
Cohesion: 0.22
Nodes (8): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre

### Community 60 - "plMerge"
Cohesion: 0.22
Nodes (9): B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), plEd(), plDrSave(), plKeep(), plMerge(), plRead() (+1 more)

### Community 61 - "renderHome"
Cohesion: 0.05
Nodes (68): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], Décisions de Diego (à respecter), F-accueil Accueil immersif [fait v7.2.0], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], En attente de Diego (+60 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 66 - "sw.js"
Cohesion: 0.32
Nodes (6): B-019 Réseau qui ne répond pas : l'appli installée restait blanche [corrigé v9.2.1] [test], copie(), F, rep(), spAct(), spQueue()

### Community 69 - "afterAdd"
Cohesion: 0.14
Nodes (20): bestWStreak(), checkUpd(), maybeHello5(), renderStats(), showHello(), wStreak(), wStreakFrom(), emo() (+12 more)

### Community 70 - "60_form6.js"
Cohesion: 0.19
Nodes (9): F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], drawMeta5(), snack(), drawMeta(), EG_C, egHtml(), feel6(), feel6r() (+1 more)

### Community 72 - "87_effort.mjs"
Cohesion: 0.60
Nodes (5): F-effort Effort RPE / RIR [fait v8.8.0], effMode(), effOf(), effSum(), renderSeEd()

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

## Knowledge Gaps
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `skDetail` to `79_lib.js`, `63_supp.js`, `56_ill7.js`, `15_backup.js`, `74_install.js`, `20_chars.js`, `61_voix.mjs`, `81_bilan.js`, `70_stats6.js`, `save`, `85_share6.js`, `70_stats9.js`, `77_ana.js`, `61_seance9.js`, `25_icon6.js`, `Corrigés`, `Inventaire par onglet`, `59_mobile9.js`, `67_plan.js`, `pfPanel`, `badgeList`, `78_recov.js`, `drawForm`, `64_notes.js`, `loadExtra`, `60_form6.js`, `dataFix`, `render`, `ref_app`, `renderHome`, `afterAdd`, `60_form6.js`, `87_effort.mjs`?**
  _High betweenness centrality (0.293) - this node is a cross-community bridge._
- **Are the 170 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `loadExtra()`) actually correct?**
  _`Modules importants` has 170 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12653061224489795 - nodes in this community are weakly interconnected._
- **Why does `Dernières tâches (plus récentes d'abord)` connect `67_plan.js` to `brain.py`, `drawForm`, `61_seance9.js`, `render`, `pickVoice`, `Corrigés`, `renderHome`?**
  _High betweenness centrality (0.166) - this node is a cross-community bridge._
- **Are the 83 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 83 INFERRED edges - model-reasoned connections that need verification._
- **Should `63_supp.js` be split into smaller, more focused modules?**
  _Cohesion score 0.059514348785871966 - nodes in this community are weakly interconnected._
- **Why does `main()` connect `brain.py` to `67_plan.js`?**
  _High betweenness centrality (0.162) - this node is a cross-community bridge._