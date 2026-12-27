# Graph Report - Carnet  (2026-12-27)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2283 nodes · 7056 edges · 99 communities (88 shown, 11 thin omitted)
- Extraction: 64% EXTRACTED · 36% INFERRED · 0% AMBIGUOUS · INFERRED: 2511 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `42a74801`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- ico
- 56_ill7.js
- 15_backup.js
- openSheet
- qualite.py
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- 10_core6.js
- 59_mobile9.js
- 62_nutri.js
- Décisions depuis la v8.8.0
- 68_graph.mjs
- re
- json
- P
- 61_voix.mjs
- trS
- 90_settings6.js
- 14_sur.mjs
- maj.py
- dataFix
- Corrigés
- 25_icon6.js
- 72_tests.mjs
- Page
- phrases.js
- surete.py
- en_ligne
- 88_coach.mjs
- sw.js
- 78_recov.js
- 74_install.js
- 66_mesures.js
- ouverture.py
- 70_prog.mjs
- Navigateur
- chiffres.py
- lisible.py
- drawForm
- tour921.py
- Préférences validées depuis la v8.8.0
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- trS
- Deuxième cerveau du projet Carnet
- Inventaire par onglet
- route
- fxDraw
- checkGoals
- Bugs
- 77_ana.js
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- 94_dict.js
- session_start.sh
- 58_foods.js
- v6Init
- pickVoice
- pfRows
- voix921.py
- 79_wod.js
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- 64_notes.js
- PROMPT-REFONTE-9.md
- submitForm
- save
- Carnet de séances : instructions pour Claude Code
- pieges.py
- 61_seance9.js
- mobile91/LISEZMOI.md
- Décisions du propriétaire (à respecter)
- css_mort.py
- i7fam
- mobile92/LISEZMOI.md
- bkMerge
- 60_voixmots.mjs
- skTap
- B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test]
- 67_plan.js
- exOf
- lbRename
- loadExtra
- 82_find.js
- app.js
- PLN
- renderHome
- build.py
- 71_jacket7.js
- toast
- pieges.py
- CoachOS, page « TNF Coaching App » (lue le 2026-12-05)
- afterAdd
- 57_season7.js
- robot.py
- perso.py

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 196 edges
2. `Corrigés` - 127 edges
3. `ico()` - 84 edges
4. `save()` - 84 edges
5. `trS()` - 73 edges
6. `openSheet()` - 56 edges
7. `Inventaire par onglet` - 50 edges
8. `toast()` - 49 edges
9. `SP()` - 47 edges
10. `v9.3.0 (27/12/2026) : test max sans clavier, Progrès refait, ouverture sans écran blanc, audit et contrôle qualité ; **publiée** le 27/12/2026 sur demande du propriétaire (« effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »)` - 43 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test]` --references--> `m9Dec()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/59_mobile9.js
- `B-106 Calendrier des compléments : légende fausse, changement de dose jamais affiché [corrigé v9.3.0] [test]` --references--> `spNext()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/63_supp.js
- `B-061 « Annuler » effaçait la récupération d'un autre jour [corrigé v9.3.0] [test]` --references--> `annule()`  [INFERRED]
  dev/brain/BUGS.md → dev/tools/surete.py
- `B-051 « Remplacer » annonçait une sauvegarde automatique même quand elle était impossible [corrigé v9.3.0] [test]` --references--> `sansbase()`  [INFERRED]
  dev/brain/BUGS.md → dev/tools/surete.py

## Import Cycles
- None detected.

## Communities (99 total, 11 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.12
Nodes (34): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+26 more)

### Community 1 - "Modules importants"
Cohesion: 0.14
Nodes (40): B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], mgOf(), perfTxt(), renderGuideList(), showGuide(), tipsFor(), exPris(), LB() (+32 more)

### Community 2 - "ico"
Cohesion: 0.06
Nodes (152): B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], ico(), SP(), SP_OK, spAdd() (+144 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.06
Nodes (87): D-v7.1 système saison × activité [décision], D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], Carnet de notes (v7.2, `src/js/64_notes.js`), F-accueil Accueil immersif [fait v7.2.0], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Fonctionnalités (+79 more)

### Community 4 - "15_backup.js"
Cohesion: 0.13
Nodes (35): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], packData(), errHtml(), bkAfterLoad(), bkAfterSave(), bkBoot(), bkCopie() (+27 more)

### Community 5 - "openSheet"
Cohesion: 0.19
Nodes (12): F-confidentialite Confidentialité et suppression complète [fait v8.5.0], openSheet(), snackHide(), bkImport(), pvHtml(), pvSheet(), wipeOk(), wipeSheet() (+4 more)

### Community 6 - "qualite.py"
Cohesion: 0.08
Nodes (32): Construire, tester, vérifier, abime(), assez(), bilan(), chiffres(), code(), construit(), empreinte() (+24 more)

### Community 7 - "20_chars.js"
Cohesion: 0.14
Nodes (44): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE (+36 more)

### Community 8 - "85_share6.js"
Cohesion: 0.22
Nodes (31): B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], v6.2.0 (26/11/2026) : PUBLIÉE, deMot(), fitTxt(), rrect(), shareFile(), svgImg(), shownName() (+23 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.13
Nodes (36): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-070 « Comparer deux périodes » : barres invisibles [corrigé v9.3.0] [test], B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], B-105 Bilan du mois : des barres sans date, dont la somme ne tombait pas sur le nombre de séances [corrigé v9.3.0] [test], F-bilans Bilans et comparaison de périodes [fait v8.3.0], exportCSV() (+28 more)

### Community 10 - "10_core6.js"
Cohesion: 0.09
Nodes (32): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), AMB, ambCls() (+24 more)

### Community 11 - "59_mobile9.js"
Cohesion: 0.12
Nodes (28): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], B-107 Rangées qui défilent : rien ne montrait la suite, et le choix touché sortait de l'écran [corrigé v9.3.0] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande du propriétaire : « publie tout »), après la version d'essai `…/Carnet/essai/`, rowSel(), sheetDrag(), hap9() (+20 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.08
Nodes (61): B-032 Textes coupés ou chevauchés sur petit écran et en anglais [corrigé v9.3.0] [test], B-092 Version anglaise : des petits textes restaient en français [corrigé v9.3.0] [test], fitHead(), setHead(), n9Add(), n9Alias(), n9Calc(), n9Draw() (+53 more)

### Community 13 - "Décisions depuis la v8.8.0"
Cohesion: 0.11
Nodes (17): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+9 more)

### Community 14 - "68_graph.mjs"
Cohesion: 0.25
Nodes (21): axis(), curve(), draw(), drawBars(), drawLine(), FS(), goalLine(), grBars() (+13 more)

### Community 15 - "re"
Cohesion: 0.12
Nodes (18): found(), impossibles(), is_ui(), literals(), load_dict(), no_emo(), ouvrir(), phrases() (+10 more)

### Community 16 - "json"
Cohesion: 0.06
Nodes (15): missing(), norm(), _dd(), mk(), theme(), controle(), one(), DD() (+7 more)

### Community 17 - "P"
Cohesion: 0.26
Nodes (5): P, pdfEnc(), pdfLen(), pdfTxt(), pdfW()

### Community 18 - "61_voix.mjs"
Cohesion: 0.12
Nodes (34): F-voix921 Dicter sa séance [fait v9.2.1], helloPick(), MSG, msg2(), msg(), msgBank(), msgFill(), draw() (+26 more)

### Community 19 - "trS"
Cohesion: 0.17
Nodes (22): Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0], dateNames(), dnCache, DNE, DOWI(), fillT() (+14 more)

### Community 20 - "90_settings6.js"
Cohesion: 0.19
Nodes (19): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], curAcc(), curTh(), chips6(), codeBtn(), copyTxt(), icoWizard(), LANGS (+11 more)

### Community 21 - "14_sur.mjs"
Cohesion: 0.20
Nodes (19): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], load(), abimeKeep(), abimeSheet(), errLog(), fini() (+11 more)

### Community 22 - "maj.py"
Cohesion: 0.06
Nodes (28): copie(), Muet, Serveur, site(), cle(), copie(), deja(), essai() (+20 more)

### Community 23 - "dataFix"
Cohesion: 0.33
Nodes (15): B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], dataFix(), VD_TEC, vdDate(), vdDV(), vdNum() (+7 more)

### Community 24 - "Corrigés"
Cohesion: 0.04
Nodes (53): B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test], B-019 Réseau qui ne répond pas : l'appli installée restait blanche [corrigé v9.2.1] [test] (+45 more)

### Community 25 - "25_icon6.js"
Cohesion: 0.31
Nodes (12): applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles(), isDefIcon(), musLvl() (+4 more)

### Community 26 - "72_tests.mjs"
Cohesion: 0.24
Nodes (16): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait v9.3.0], draft(), drop(), field(), graph(), keep() (+8 more)

### Community 27 - "Page"
Cohesion: 0.09
Nodes (11): graines(), main(), memes(), mesure(), moteur(), dit(), recu(), fini() (+3 more)

### Community 28 - "phrases.js"
Cohesion: 0.19
Nodes (15): acorn, chaine(), F, feuilles(), fs, lire(), liste(), mots() (+7 more)

### Community 29 - "surete.py"
Cohesion: 0.16
Nodes (30): B-110 Exercice renommé : la fusion écrasait les séances corrigées depuis, sans rien dire [corrigé v9.3.0] [test], donnees(), annule(), cas(), bientot(), coupee(), ctx(), double() (+22 more)

### Community 30 - "en_ligne"
Cohesion: 0.20
Nodes (4): fichiers(), en_ligne(), installation(), securite()

### Community 31 - "88_coach.mjs"
Cohesion: 0.33
Nodes (6): F-coach Rapport pour un coach [fait v8.8.0], cO, coachRange(), coachSheet(), CP, opt()

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "78_recov.js"
Cohesion: 0.33
Nodes (10): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], RC(), rcDay(), RCF, rcHome(), rcPanel(), rcRead() (+2 more)

### Community 34 - "74_install.js"
Cohesion: 0.08
Nodes (46): B-112 iPhone, appli pas installée : l'effacement possible par Safari n'était pas dit, et l'appli installée repartait de zéro [corrigé v9.3.0] [test], B-113 Une feuille ouverte depuis une autre s'affichait au milieu ou tout en bas, titre caché [corrigé v9.3.0] [test], D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], F-installation Installation, partage, iPhone et Android [fait v7.4.0], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], iPhone et Android, installation, partage (v7.4), tmStart(), wakeOn() (+38 more)

### Community 35 - "66_mesures.js"
Cohesion: 0.13
Nodes (31): B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], Mesures (v7.2, `src/js/66_mesures.js`), v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), relDay(), bwSheet(), bwSorted(), mzDelta() (+23 more)

### Community 36 - "ouverture.py"
Cohesion: 0.15
Nodes (13): eg(), clair(), ctx(), donnees(), film(), gardee(), Lent, muet() (+5 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.17
Nodes (23): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], big(), evo(), filt(), first(), okF(), PER, places() (+15 more)

### Community 39 - "chiffres.py"
Cohesion: 0.09
Nodes (34): battus(), bilan(), carnet(), compare(), dates(), an(), mois(), duree() (+26 more)

### Community 40 - "lisible.py"
Cohesion: 0.21
Nodes (12): calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre(), prise() (+4 more)

### Community 41 - "drawForm"
Cohesion: 0.19
Nodes (15): B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Bilan final attendu par le propriétaire, Décisions du propriétaire (2026-12-13) [décision], Faits utiles [code], Plan (ordre imposé par le propriétaire), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression (+7 more)

### Community 42 - "tour921.py"
Cohesion: 0.25
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 43 - "Préférences validées depuis la v8.8.0"
Cohesion: 0.20
Nodes (9): Comment travailler avec le propriétaire, Exigences et préférences du propriétaire, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-qualite Contrôle qualité avant de dire « terminé » (2026-12-23) [demande] [fait v9.3.0] (+1 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions du propriétaire (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision du propriétaire : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "trS"
Cohesion: 0.18
Nodes (23): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], render(), renderDetail(), plCell(), plCellLab(), plDayHtml() (+15 more)

### Community 46 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 47 - "Inventaire par onglet"
Cohesion: 0.15
Nodes (16): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-effort Effort RPE / RIR [fait v8.8.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision du propriétaire « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-progres9 Progrès : 3 indicateurs [fait v9.0.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0] (+8 more)

### Community 48 - "route"
Cohesion: 0.13
Nodes (20): B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test], v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, actSheet(), onbGo(), rmOn(), rmSync(), closeCtx(), countUp() (+12 more)

### Community 49 - "fxDraw"
Cohesion: 0.20
Nodes (17): B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait v9.3.0], recEv(), recTop(), mascState(), prPer(), recs(), exSheet() (+9 more)

### Community 50 - "checkGoals"
Cohesion: 0.14
Nodes (16): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], F-records Records automatiques et objectifs [fait], bilanData(), checkGoals(), favList(), goalCur(), maybeBilan(), prevMk() (+8 more)

### Community 52 - "77_ana.js"
Cohesion: 0.19
Nodes (20): Modules importants, D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plRefresh(), plSets(), plUndo(), anBody(), anEst() (+12 more)

### Community 53 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.24
Nodes (12): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], B-v8.5-1 Stats : deux cadres vides (capture du propriétaire) [corrigé v8.5.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), perfHas() (+4 more)

### Community 57 - "v6Init"
Cohesion: 0.21
Nodes (13): F-ouverture93 Ouverture de l'appli sans écran vide [fait v9.3.0], v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), showHello(), emo(), noEmo(), dictNE(), maybeHello(), splash6() (+5 more)

### Community 58 - "pickVoice"
Cohesion: 0.33
Nodes (7): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], Voix (v7.2), pickVoice(), voiceList(), voiceScore(), voiceSel()

### Community 59 - "pfRows"
Cohesion: 0.29
Nodes (10): D-v7.8 mode séance, analyse par exercice [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], pf1rm(), pfBW(), pfDelta(), pfMetrics(), pfRows(), pfRows0() (+2 more)

### Community 60 - "voix921.py"
Cohesion: 0.51
Nodes (10): android(), dictee(), form(), ok(), opn(), pannes(), run(), sans() (+2 more)

### Community 61 - "79_wod.js"
Cohesion: 0.15
Nodes (20): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], drawMeta5(), drawMeta(), EG_C, egHtml(), feel6(), feel6r() (+12 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.10
Nodes (19): Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions du propriétaire (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé, v7.0.0 (26/11/2026) : accueil minimaliste, univers de saison, module Nutrition (+11 more)

### Community 64 - "64_notes.js"
Cohesion: 0.18
Nodes (16): F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], exNotes(), nbDate(), nbGrow(), nbMatch(), NCATS, NCN, noteCard() (+8 more)

### Community 66 - "submitForm"
Cohesion: 0.19
Nodes (15): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], B-064 Dernier mot tapé perdu si l'appli est quittée aussitôt [corrigé v9.3.0] [test], B-103 Texte tapé perdu si l'appli était quittée avant de sortir de la case ; « Mon carnet » gardait l'ancienne note [corrigé v9.3.0] [test], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait v9.3.0], close(), submitForm(), tard() (+7 more)

### Community 67 - "save"
Cohesion: 0.11
Nodes (39): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], D-v8.3 bilans, comparaison, défis [décision], F-defis Défis personnalisés [fait v8.3.0], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande du propriétaire (« que tu publies la mise à jour de production ») (+31 more)

### Community 68 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 69 - "pieges.py"
Cohesion: 0.25
Nodes (9): complet(), lire(), main(), nom(), ouvre(), page(), piege(), pose() (+1 more)

### Community 70 - "61_seance9.js"
Cohesion: 0.09
Nodes (49): B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande du propriétaire (« Modifie ça et poste le direct »), autoRecs() (+41 more)

### Community 72 - "Décisions du propriétaire (à respecter)"
Cohesion: 0.12
Nodes (19): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.6 évolution majeure par étapes, pas de cloud [décision], D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], Décisions du propriétaire (à respecter) (+11 more)

### Community 73 - "css_mort.py"
Cohesion: 0.33
Nodes (6): anime(), coupe(), noms(), traite(), utile(), vivant()

### Community 74 - "i7fam"
Cohesion: 0.36
Nodes (8): i7fam(), exFam(), mainEx(), monthCard(), sessAnimSvg(), sessArt(), sharePick(), weekCard()

### Community 76 - "bkMerge"
Cohesion: 0.28
Nodes (16): B-109 Fusionner une sauvegarde plus ancienne abîmait un carnet qui avait vécu depuis [corrigé v9.3.0] [test], B-111 Téléphone neuf : une sauvegarde importée perdait les réglages et cachait Nutrition et Compléments [corrigé v9.3.0] [test], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], bkApply(), bkByDate(), bkById(), bkCible(), bkCount() (+8 more)

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 78 - "skTap"
Cohesion: 0.33
Nodes (11): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], F-skills Skills sans jeu [fait v8.1.0], renderSkills(), skBar(), skCur(), SKD, skDetail(), skN() (+3 more)

### Community 79 - "B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test]"
Cohesion: 0.67
Nodes (3): B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test], B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test], checkUpd()

### Community 80 - "67_plan.js"
Cohesion: 0.10
Nodes (32): plEd(), plAddX(), plChanged(), plCmp(), plDaysTxt(), plDiff(), PLDN, plDone() (+24 more)

### Community 82 - "exOf"
Cohesion: 0.24
Nodes (10): B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), plKeep(), plLog(), plMerge() (+2 more)

### Community 84 - "lbRename"
Cohesion: 0.36
Nodes (11): B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], v9.3.0 (27/12/2026) : test max sans clavier, Progrès refait, ouverture sans écran blanc, audit et contrôle qualité ; **publiée** le 27/12/2026 sur demande du propriétaire (« effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »), gFerme(), exFix(), fmRen(), lbBack() (+3 more)

### Community 86 - "loadExtra"
Cohesion: 0.15
Nodes (12): Architecture, Architecture, Publier (seulement avec l'accord du propriétaire), Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande du propriétaire (« une fois tout ça de fait oui publie la 9.2.1 »), dayTurn() (+4 more)

### Community 87 - "82_find.js"
Cohesion: 0.24
Nodes (14): B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdAn(), fdDate(), fdDraw(), fdHay(), fdJour() (+6 more)

### Community 88 - "app.js"
Cohesion: 0.08
Nodes (46): B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test], addLink(), advHtml(), audioOn(), calStep(), deloadInfo(), emHtml(), emPrev() (+38 more)

### Community 89 - "PLN"
Cohesion: 0.25
Nodes (22): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-planificateur Planificateur [fait v7.7.0], Dernières tâches (plus récentes d'abord), v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord du propriétaire, plAct(), plActivate() (+14 more)

### Community 90 - "renderHome"
Cohesion: 0.23
Nodes (16): B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], skNext(), hcard(), renderHome(), bwRefresh(), chalCard(), chalLab(), chalPick() (+8 more)

### Community 96 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 97 - "toast"
Cohesion: 0.20
Nodes (17): B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], showOnb(), toast(), bkFromText(), bkParse(), bkPick(), b64() (+9 more)

### Community 99 - "pieges.py"
Cohesion: 0.13
Nodes (5): Heure, Jour, casse(), chemins(), lot()

### Community 100 - "CoachOS, page « TNF Coaching App » (lue le 2026-12-05)"
Cohesion: 0.22
Nodes (8): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre

### Community 101 - "afterAdd"
Cohesion: 0.17
Nodes (13): badgeList(), boomMsg(), confetti(), ctxSnap(), noRestRun(), reward(), sWin(), tone() (+5 more)

### Community 102 - "57_season7.js"
Cohesion: 0.16
Nodes (14): B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test], ambDpr(), ambOn(), ambSync(), seasonStep(), seasonSync(), seaTop(), svgUrl() (+6 more)

### Community 103 - "robot.py"
Cohesion: 0.13
Nodes (6): contrastes(), Garde, lance(), parcours(), neuf(), tailles()

### Community 105 - "perso.py"
Cohesion: 0.36
Nodes (3): cherche(), reperes(), sorte()

## Knowledge Gaps
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `77_ana.js` to `Modules importants`, `ico`, `56_ill7.js`, `15_backup.js`, `openSheet`, `20_chars.js`, `81_bilan.js`, `10_core6.js`, `59_mobile9.js`, `68_graph.mjs`, `P`, `61_voix.mjs`, `14_sur.mjs`, `dataFix`, `25_icon6.js`, `72_tests.mjs`, `88_coach.mjs`, `78_recov.js`, `74_install.js`, `66_mesures.js`, `70_prog.mjs`, `drawForm`, `trS`, `Inventaire par onglet`, `route`, `fxDraw`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `pfRows`, `79_wod.js`, `64_notes.js`, `save`, `61_seance9.js`, `Décisions du propriétaire (à respecter)`, `i7fam`, `bkMerge`, `skTap`, `67_plan.js`, `lbRename`, `loadExtra`, `82_find.js`, `app.js`, `PLN`, `renderHome`, `toast`, `afterAdd`, `57_season7.js`?**
  _High betweenness centrality (0.240) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 195 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11755102040816326 - nodes in this community are weakly interconnected._
- **Why does `Construire, tester, vérifier` connect `qualite.py` to `submitForm`, `ouverture.py`, `openSheet`, `lisible.py`, `css_mort.py`, `trS`, `lbRename`, `loadExtra`, `en_ligne`?**
  _High betweenness centrality (0.172) - this node is a cross-community bridge._
- **Are the 83 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 83 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.14146341463414633 - nodes in this community are weakly interconnected._
- **Why does `trS()` connect `trS` to `Modules importants`, `ico`, `56_ill7.js`, `openSheet`, `qualite.py`, `85_share6.js`, `81_bilan.js`, `62_nutri.js`, `68_graph.mjs`, `61_voix.mjs`, `72_tests.mjs`, `74_install.js`, `66_mesures.js`, `70_prog.mjs`, `drawForm`, `trS`, `77_ana.js`, `v6Init`, `pickVoice`, `79_wod.js`, `64_notes.js`, `save`, `Carnet de séances : instructions pour Claude Code`, `61_seance9.js`, `Décisions du propriétaire (à respecter)`, `67_plan.js`, `lbRename`, `82_find.js`, `app.js`, `PLN`, `toast`?**
  _High betweenness centrality (0.123) - this node is a cross-community bridge._