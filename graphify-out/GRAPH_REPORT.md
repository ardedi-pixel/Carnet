# Graph Report - Carnet  (2026-12-25)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2112 nodes · 6526 edges · 79 communities (70 shown, 9 thin omitted)
- Extraction: 64% EXTRACTED · 36% INFERRED · 0% AMBIGUOUS · INFERRED: 2333 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8f2db6e2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- ico
- 56_ill7.js
- 15_backup.js
- 61_voix.mjs
- qualite.py
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- PLN
- 59_mobile9.js
- 62_nutri.js
- plSt
- robot.py
- re
- json
- 90_settings6.js
- saveTests
- 72_tests.mjs
- Carnet de séances : instructions pour Claude Code
- openSheet
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- fxDraw
- Corrigés
- 77_ana.js
- Décisions depuis la v8.8.0
- voix921.py
- surete.py
- 79_wod.js
- main
- 10_core6.js
- sw.js
- close
- secours
- route
- T
- 70_prog.mjs
- 70_stats6.js
- chiffres.py
- v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)
- CoachOS, page « TNF Coaching App » (lue le 2026-12-05)
- Bugs
- Exigences et préférences de Diego
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- 67_plan.js
- tour921.py
- save
- hasard.py
- lisible.py
- 94_dict.js
- session_start.sh
- 58_foods.js
- ouverture.py
- 99_boot6.js
- dataFix
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- plSave
- PROMPT-REFONTE-9.md
- 80_timers6.js
- Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression
- maj.py
- pieges.py
- LISEZMOI.md
- 64_notes.js
- 82_find.js
- mobile92/LISEZMOI.md
- 60_voixmots.mjs
- 61_seance9.js
- app.js
- Inventaire par onglet
- 60_form6.js
- Deuxième cerveau du projet Carnet
- vitesse.py
- css_mort.py
- Décisions de Diego (à respecter)
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 195 edges
2. `Corrigés` - 103 edges
3. `ico()` - 83 edges
4. `save()` - 83 edges
5. `trS()` - 66 edges
6. `openSheet()` - 51 edges
7. `Inventaire par onglet` - 50 edges
8. `toast()` - 49 edges
9. `SP()` - 47 edges
10. `charSvg()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `B-084 Renommer : les défis ne suivaient jamais, et une séance en cours arrêtait tout au milieu [corrigé v9.3.0] [test]` --references--> `lbRename()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/79_lib.js
- `B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test]` --references--> `plOnSave()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/67_plan.js
- `B-034 Séances prévues pas annoncées par le lecteur d'écran [corrigé v9.3.0] [test]` --references--> `plCellLab()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/67_plan.js
- `Règles d'écriture` --references--> `plMoveTo()`  [INFERRED]
  dev/brain/README.md → dev/src/js/67_plan.js

## Import Cycles
- None detected.

## Communities (79 total, 9 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.13
Nodes (33): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+25 more)

### Community 1 - "Modules importants"
Cohesion: 0.13
Nodes (50): Modules importants, B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], exOf(), mgOf(), perfTxt() (+42 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (148): D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], ico(), SP(), SP_OK, spAdd(), spAt() (+140 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.05
Nodes (99): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`) (+91 more)

### Community 4 - "15_backup.js"
Cohesion: 0.06
Nodes (80): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], D-v7.6 évolution majeure par étapes, pas de cloud [décision], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié] (+72 more)

### Community 5 - "61_voix.mjs"
Cohesion: 0.15
Nodes (29): F-voix921 Dicter sa séance [fait v9.2.1], s9PyFrom(), draw(), fail(), glued(), halt(), index(), kbd() (+21 more)

### Community 6 - "qualite.py"
Cohesion: 0.10
Nodes (22): abime(), chiffres(), code(), construit(), fautes(), fin(), images(), iphone() (+14 more)

### Community 7 - "20_chars.js"
Cohesion: 0.13
Nodes (50): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE (+42 more)

### Community 8 - "85_share6.js"
Cohesion: 0.08
Nodes (65): B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test], v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), fitTxt(), renderStats(), rrect() (+57 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.11
Nodes (27): B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], bilAv(), bilDraw(), bilHtml(), BILK, bilKpi(), bilLab() (+19 more)

### Community 10 - "PLN"
Cohesion: 0.24
Nodes (21): D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Faits utiles [code], Dernières tâches (plus récentes d'abord), v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, drawForm(), drawPerf() (+13 more)

### Community 11 - "59_mobile9.js"
Cohesion: 0.16
Nodes (21): B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, hap9(), keep(), m9Dec(), m9En(), m9Saved() (+13 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.05
Nodes (89): B-032 Textes coupés ou chevauchés sur petit écran et en anglais [corrigé v9.3.0] [test], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), fitHead(), relDay(), setHead(), bwRefresh(), bwSheet() (+81 more)

### Community 13 - "plSt"
Cohesion: 0.16
Nodes (25): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], render(), renderDetail(), plCell(), plCellLab(), plDayHtml() (+17 more)

### Community 14 - "robot.py"
Cohesion: 0.13
Nodes (8): contrastes(), dico(), Garde, graine(), lance(), parcours(), neuf(), tailles()

### Community 15 - "re"
Cohesion: 0.11
Nodes (16): decls(), esm(), found(), impossibles(), is_ui(), literals(), load_dict(), no_emo() (+8 more)

### Community 16 - "json"
Cohesion: 0.08
Nodes (8): missing(), norm(), _dd(), mk(), one(), DD(), open_dev(), seed()

### Community 17 - "90_settings6.js"
Cohesion: 0.13
Nodes (29): onbGo(), showOnb(), applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles() (+21 more)

### Community 18 - "saveTests"
Cohesion: 0.23
Nodes (19): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait, non publié], F-records Records automatiques et objectifs [fait], autoRecs(), boomMsg(), checkGoals() (+11 more)

### Community 19 - "72_tests.mjs"
Cohesion: 0.24
Nodes (15): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait, non publié], draft(), drop(), field(), graph(), keep() (+7 more)

### Community 20 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 21 - "openSheet"
Cohesion: 0.18
Nodes (15): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0], exportCSV(), pvHtml(), pvSheet() (+7 more)

### Community 22 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.07
Nodes (26): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être) (+18 more)

### Community 23 - "fxDraw"
Cohesion: 0.15
Nodes (29): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-070 « Comparer deux périodes » : barres invisibles [corrigé v9.3.0] [test], B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], D-v8.3 bilans, comparaison, défis [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bilans Bilans et comparaison de périodes [fait v8.3.0], pf1rm(), pfBW() (+21 more)

### Community 24 - "Corrigés"
Cohesion: 0.05
Nodes (42): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test] (+34 more)

### Community 25 - "77_ana.js"
Cohesion: 0.18
Nodes (18): B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), anBody(), anEst(), ANG, anMap() (+10 more)

### Community 26 - "Décisions depuis la v8.8.0"
Cohesion: 0.12
Nodes (16): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+8 more)

### Community 27 - "voix921.py"
Cohesion: 0.51
Nodes (10): android(), dictee(), form(), ok(), opn(), pannes(), run(), sans() (+2 more)

### Community 28 - "surete.py"
Cohesion: 0.19
Nodes (25): B-051 « Remplacer » annonçait une sauvegarde automatique même quand elle était impossible [corrigé v9.3.0] [test], B-061 « Annuler » effaçait la récupération d'un autre jour [corrigé v9.3.0] [test], B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-065 Corbeille touchée deux fois : deux lignes supprimées, sans « Annuler » [corrigé v9.3.0] [test], donnees(), annule(), cas(), bientot() (+17 more)

### Community 29 - "79_wod.js"
Cohesion: 0.25
Nodes (15): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], wodClean(), wodForm(), wodHtml(), WODK, wodN(), wodOf() (+7 more)

### Community 30 - "main"
Cohesion: 0.24
Nodes (7): assez(), bilan(), empreinte(), lit(), main(), fait(), note()

### Community 31 - "10_core6.js"
Cohesion: 0.07
Nodes (44): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test], B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, AMB, ambCls() (+36 more)

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "close"
Cohesion: 0.31
Nodes (9): B-064 Dernier mot tapé perdu si l'appli est quittée aussitôt [corrigé v9.3.0] [test], close(), tard(), tardNow(), form(), s9Cancel(), s9DraftDel(), s9DraftNow() (+1 more)

### Community 34 - "secours"
Cohesion: 0.25
Nodes (4): B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test], B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test], checkUpd(), secours()

### Community 35 - "route"
Cohesion: 0.24
Nodes (11): goTo(), countUp(), helpify(), miniSync(), plxTick(), renderTabs(), rollNum(), route() (+3 more)

### Community 36 - "T"
Cohesion: 0.33
Nodes (7): DD(), open_dev(), seed(), tap(), editor(), form_drag(), T()

### Community 37 - "70_prog.mjs"
Cohesion: 0.07
Nodes (58): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], recEv(), mascState(), axis(), curve() (+50 more)

### Community 38 - "70_stats6.js"
Cohesion: 0.12
Nodes (27): B-069 Bilan du mois impossible à fermer sur un petit écran ou en grand texte [corrigé v9.3.0] [test], D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), ctxSnap(), favList(), bestIn(), cmpCard() (+19 more)

### Community 39 - "chiffres.py"
Cohesion: 0.11
Nodes (29): B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], battus(), bilan(), carnet(), compare(), dates(), an() (+21 more)

### Community 40 - "v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)"
Cohesion: 0.21
Nodes (12): B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »), tmAct(), tmFin(), tmLoop5(), tmStop(), wakeOff() (+4 more)

### Community 41 - "CoachOS, page « TNF Coaching App » (lue le 2026-12-05)"
Cohesion: 0.22
Nodes (8): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre

### Community 43 - "Exigences et préférences de Diego"
Cohesion: 0.20
Nodes (9): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-qualite Contrôle qualité avant de dire « terminé » (2026-12-23) [demande] [fait, non publié] (+1 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "67_plan.js"
Cohesion: 0.10
Nodes (33): B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], plEd(), plAddX(), plChanged(), plCmp(), plDaysTxt(), plDiff() (+25 more)

### Community 49 - "tour921.py"
Cohesion: 0.23
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 50 - "save"
Cohesion: 0.13
Nodes (36): B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], F-defis Défis personnalisés [fait v8.3.0], actSheet(), addExercise(), delSession(), sAct(), save() (+28 more)

### Community 51 - "hasard.py"
Cohesion: 0.13
Nodes (5): Heure, Jour, casse(), chemins(), lot()

### Community 53 - "lisible.py"
Cohesion: 0.17
Nodes (13): theme(), calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre() (+5 more)

### Community 59 - "ouverture.py"
Cohesion: 0.15
Nodes (13): eg(), clair(), ctx(), donnees(), film(), gardee(), Lent, muet() (+5 more)

### Community 60 - "99_boot6.js"
Cohesion: 0.22
Nodes (13): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], F-ouverture93 Ouverture de l'appli sans écran vide [fait, non publié], showHello(), measureDyn(), sheetDrag(), maybeHello(), splash6(), splFin() (+5 more)

### Community 61 - "dataFix"
Cohesion: 0.28
Nodes (17): B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], dataFix(), VD_TEC, vdClean(), vdDate() (+9 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 64 - "plSave"
Cohesion: 0.32
Nodes (13): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], F-planificateur Planificateur [fait v7.7.0], v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plActivate(), plBoot(), plDrop(), plEnd(), plFresh() (+5 more)

### Community 66 - "80_timers6.js"
Cohesion: 0.07
Nodes (49): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], Carnet de notes (v7.2, `src/js/64_notes.js`), F-installation Installation, partage, iPhone et Android [fait v7.4.0], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Fonctionnalités, iPhone et Android, installation, partage (v7.4), Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4) (+41 more)

### Community 67 - "Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression"
Cohesion: 0.29
Nodes (6): Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte, Tests obligatoires (Playwright `dev/t16.py` + nouveaux)

### Community 68 - "maj.py"
Cohesion: 0.06
Nodes (23): copie(), fichiers(), Muet, Serveur, site(), copie(), essai(), attend() (+15 more)

### Community 69 - "pieges.py"
Cohesion: 0.25
Nodes (9): complet(), lire(), main(), nom(), ouvre(), page(), piege(), pose() (+1 more)

### Community 72 - "64_notes.js"
Cohesion: 0.13
Nodes (25): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], rowSel(), exNotes(), nbDate(), nbGrow() (+17 more)

### Community 73 - "82_find.js"
Cohesion: 0.24
Nodes (14): B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdAn(), fdDate(), fdDraw(), fdHay(), fdJour() (+6 more)

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 78 - "61_seance9.js"
Cohesion: 0.09
Nodes (41): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande de Diego (« que tu publies la mise à jour de production »), lvBoot(), S(), s9Card() (+33 more)

### Community 80 - "app.js"
Cohesion: 0.08
Nodes (46): addLink(), advHtml(), audioOn(), calStep(), confetti(), deloadInfo(), emHtml(), emPrev() (+38 more)

### Community 82 - "Inventaire par onglet"
Cohesion: 0.12
Nodes (21): B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-effort Effort RPE / RIR [fait v8.8.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-progres9 Progrès : 3 indicateurs [fait v9.0.0] (+13 more)

### Community 84 - "60_form6.js"
Cohesion: 0.31
Nodes (6): drawMeta5(), drawMeta(), EG_C, egHtml(), feel6(), feel6r()

### Community 86 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 87 - "vitesse.py"
Cohesion: 0.43
Nodes (4): ouvre(), poids(), repos(), temps()

### Community 88 - "css_mort.py"
Cohesion: 0.15
Nodes (11): Architecture, Construire, tester, vérifier, Publier (seulement avec l'accord de Diego), Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], anime(), coupe(), noms() (+3 more)

### Community 90 - "Décisions de Diego (à respecter)"
Cohesion: 0.09
Nodes (25): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.8 mode séance, analyse par exercice [décision], D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], Décisions de Diego (à respecter) (+17 more)

### Community 94 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.17
Nodes (15): Architecture, B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande de Diego (« une fois tout ça de fait oui publie la 9.2.1 »), dayTurn() (+7 more)

## Knowledge Gaps
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `ico`, `56_ill7.js`, `15_backup.js`, `61_voix.mjs`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `PLN`, `59_mobile9.js`, `62_nutri.js`, `plSt`, `90_settings6.js`, `saveTests`, `72_tests.mjs`, `openSheet`, `fxDraw`, `77_ana.js`, `79_wod.js`, `10_core6.js`, `70_prog.mjs`, `70_stats6.js`, `67_plan.js`, `save`, `dataFix`, `plSave`, `80_timers6.js`, `64_notes.js`, `82_find.js`, `61_seance9.js`, `app.js`, `Inventaire par onglet`, `Décisions de Diego (à respecter)`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`?**
  _High betweenness centrality (0.307) - this node is a cross-community bridge._
- **Are the 194 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 194 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12585034013605442 - nodes in this community are weakly interconnected._
- **Why does `secours()` connect `secours` to `15_backup.js`, `surete.py`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`?**
  _High betweenness centrality (0.166) - this node is a cross-community bridge._
- **Are the 82 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 82 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.12941176470588237 - nodes in this community are weakly interconnected._
- **Why does `Architecture` connect `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)` to `Modules importants`, `secours`, `css_mort.py`, `99_boot6.js`, `dataFix`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._