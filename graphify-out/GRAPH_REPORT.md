# Graph Report - Carnet  (2026-12-27)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2284 nodes · 7058 edges · 87 communities (77 shown, 10 thin omitted)
- Extraction: 64% EXTRACTED · 36% INFERRED · 0% AMBIGUOUS · INFERRED: 2512 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c075d0b7`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- save
- 56_ill7.js
- 15_backup.js
- trS
- qualite.py
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- 10_core6.js
- 59_mobile9.js
- 62_nutri.js
- Décisions depuis la v8.8.0
- ref_app
- re
- json
- P
- 61_voix.mjs
- Carnet de séances : instructions pour Claude Code
- 90_settings6.js
- 14_sur.mjs
- shutil
- dataFix
- Corrigés
- maj.py
- 72_tests.mjs
- Page
- phrases.js
- surete.py
- Construire, tester, vérifier
- 20_chars.js
- sw.js
- Inventaire par onglet
- 74_install.js
- 66_mesures.js
- ouverture.py
- 70_prog.mjs
- Navigateur
- chiffres.py
- lisible.py
- submitForm
- tour921.py
- Préférences validées depuis la v8.8.0
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- 67_plan.js
- Deuxième cerveau du projet Carnet
- 64_notes.js
- route
- s9RecFix
- 62_nutri9.js
- r1
- Modules importants
- v6Init
- 94_dict.js
- session_start.sh
- 58_foods.js
- CoachOS, page « TNF Coaching App » (lue le 2026-12-05)
- Règles par module (texte d'origine)
- État du projet
- nutLoad
- 79_wod.js
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- PROMPT-REFONTE-9.md
- concurrent_futures
- snack
- pieges.py
- 61_seance9.js
- mobile91/LISEZMOI.md
- v9.3.0 (27/12/2026) : test max sans clavier, Progrès refait, ouverture sans écran blanc, audit et contrôle qualité ; **publiée** le 27/12/2026 sur demande du propriétaire (« effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »)
- css_mort.py
- mobile92/LISEZMOI.md
- 60_voixmots.mjs
- moteur
- plSave
- toast
- 82_find.js
- app.js
- 80_timers6.js
- build.py
- 70_stats6.js
- pieges.py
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
- `B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test]` --references--> `applyAcc()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/10_core6.js
- `Modules importants` --references--> `coachRange()`  [INFERRED]
  dev/brain/ARCHITECTURE.md → dev/src/js/88_coach.mjs
- `F-ouverture93 Ouverture de l'appli sans écran vide [fait v9.3.0]` --references--> `splKeep()`  [INFERRED]
  dev/brain/FEATURES.md → dev/src/js/99_boot6.js
- `B-106 Calendrier des compléments : légende fausse, changement de dose jamais affiché [corrigé v9.3.0] [test]` --references--> `spNext()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/63_supp.js

## Import Cycles
- None detected.

## Communities (87 total, 10 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.12
Nodes (34): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+26 more)

### Community 1 - "Modules importants"
Cohesion: 0.12
Nodes (47): B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], mgOf(), perfTxt(), renderGuideList(), showGuide(), tipsFor() (+39 more)

### Community 2 - "save"
Cohesion: 0.06
Nodes (157): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait v9.3.0], save(), ico() (+149 more)

### Community 3 - "56_ill7.js"
Cohesion: 0.05
Nodes (105): B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), v7.1.0 (27/11/2026) : système central d'illustrations de saison, calendrier en scènes, mesures, carnet nutrition (+97 more)

### Community 4 - "15_backup.js"
Cohesion: 0.13
Nodes (38): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], B-111 Téléphone neuf : une sauvegarde importée perdait les réglages et cachait Nutrition et Compléments [corrigé v9.3.0] [test], bkAfterLoad(), bkAfterSave(), bkApply(), bkBoot(), bkCopie() (+30 more)

### Community 5 - "trS"
Cohesion: 0.11
Nodes (25): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], exportCSV(), openSheet(), perfSets(), snackHide() (+17 more)

### Community 6 - "qualite.py"
Cohesion: 0.10
Nodes (22): abime(), chiffres(), code(), construit(), fautes(), fin(), images(), iphone() (+14 more)

### Community 7 - "20_chars.js"
Cohesion: 0.27
Nodes (26): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], chAnimalEyes(), charAnim(), charSvg(), chBeanieAnimal(), chBeanieHuman(), chC(), chDk() (+18 more)

### Community 8 - "85_share6.js"
Cohesion: 0.07
Nodes (75): Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test], F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0], v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), deMot() (+67 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.14
Nodes (35): B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], F-bilans Bilans et comparaison de périodes [fait v8.3.0], pfDelta(), pfMain(), pfTop(), pfTxt(), pfUnit() (+27 more)

### Community 10 - "10_core6.js"
Cohesion: 0.07
Nodes (41): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, AMB (+33 more)

### Community 11 - "59_mobile9.js"
Cohesion: 0.09
Nodes (34): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], B-064 Dernier mot tapé perdu si l'appli est quittée aussitôt [corrigé v9.3.0] [test], B-065 Corbeille touchée deux fois : deux lignes supprimées, sans « Annuler » [corrigé v9.3.0] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], B-107 Rangées qui défilent : rien ne montrait la suite, et le choix touché sortait de l'écran [corrigé v9.3.0] [test], B-108 Horloge du téléphone changée : plus de sauvegarde automatique, boutons muets, appli figée [corrigé v9.3.0] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1] (+26 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.20
Nodes (24): setHead(), dayHas(), dayTot(), itFood(), itName(), itQty(), itv(), kfmt() (+16 more)

### Community 13 - "Décisions depuis la v8.8.0"
Cohesion: 0.09
Nodes (29): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision] (+21 more)

### Community 14 - "ref_app"
Cohesion: 0.21
Nodes (10): F-coach Rapport pour un coach [fait v8.8.0], F-effort Effort RPE / RIR [fait v8.8.0], effMode(), effSum(), renderSeEd(), cO, coachRange(), coachSheet() (+2 more)

### Community 15 - "re"
Cohesion: 0.11
Nodes (19): found(), impossibles(), is_ui(), literals(), load_dict(), no_emo(), ouvrir(), phrases() (+11 more)

### Community 16 - "json"
Cohesion: 0.08
Nodes (8): missing(), norm(), mk(), controle(), one(), DD(), open_dev(), seed()

### Community 17 - "P"
Cohesion: 0.26
Nodes (5): P, pdfEnc(), pdfLen(), pdfTxt(), pdfW()

### Community 18 - "61_voix.mjs"
Cohesion: 0.14
Nodes (30): F-voix921 Dicter sa séance [fait v9.2.1], s9PyFrom(), s9RecAs(), draw(), fail(), glued(), halt(), index() (+22 more)

### Community 19 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 20 - "90_settings6.js"
Cohesion: 0.13
Nodes (31): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], curAcc(), applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles() (+23 more)

### Community 21 - "14_sur.mjs"
Cohesion: 0.20
Nodes (18): B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], load(), abimeKeep(), abimeSheet(), errHtml(), errLog(), fini() (+10 more)

### Community 22 - "shutil"
Cohesion: 0.09
Nodes (13): Muet, Serveur, site(), cle(), copie(), deja(), essai(), fichiers() (+5 more)

### Community 23 - "dataFix"
Cohesion: 0.26
Nodes (18): B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], dataFix(), VD_TEC, vdClean() (+10 more)

### Community 24 - "Corrigés"
Cohesion: 0.03
Nodes (61): B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test] (+53 more)

### Community 25 - "maj.py"
Cohesion: 0.10
Nodes (16): copie(), attend(), date(), derniere(), ecart(), ecrans(), essai(), garde() (+8 more)

### Community 26 - "72_tests.mjs"
Cohesion: 0.24
Nodes (16): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait v9.3.0], draft(), drop(), field(), graph(), keep() (+8 more)

### Community 27 - "Page"
Cohesion: 0.11
Nodes (7): graines(), main(), memes(), mesure(), Page, parcours(), python()

### Community 28 - "phrases.js"
Cohesion: 0.19
Nodes (15): acorn, chaine(), F, feuilles(), fs, lire(), liste(), mots() (+7 more)

### Community 29 - "surete.py"
Cohesion: 0.16
Nodes (30): B-110 Exercice renommé : la fusion écrasait les séances corrigées depuis, sans rien dire [corrigé v9.3.0] [test], donnees(), annule(), cas(), bientot(), coupee(), ctx(), double() (+22 more)

### Community 30 - "Construire, tester, vérifier"
Cohesion: 0.09
Nodes (17): Architecture, Architecture, Construire, tester, vérifier, Publier (seulement avec l'accord du propriétaire), Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], fichiers(), assez(), bilan() (+9 more)

### Community 31 - "20_chars.js"
Cohesion: 0.12
Nodes (24): CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE, CH_SHIRT (+16 more)

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "Inventaire par onglet"
Cohesion: 0.14
Nodes (15): D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision du propriétaire « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-outils Outils rangés et glossaire [fait v8.6.0], F-ouverture93 Ouverture de l'appli sans écran vide [fait v9.3.0], F-progres9 Progrès : 3 indicateurs [fait v9.0.0] (+7 more)

### Community 34 - "74_install.js"
Cohesion: 0.17
Nodes (24): B-112 iPhone, appli pas installée : l'effacement possible par Safari n'était pas dit, et l'appli installée repartait de zéro [corrigé v9.3.0] [test], B-113 Une feuille ouverte depuis une autre s'affichait au milieu ou tout en bas, titre caché [corrigé v9.3.0] [test], F-installation Installation, partage, iPhone et Android [fait v7.4.0], iPhone et Android, installation, partage (v7.4), showOnb(), isStandalone(), bkNudge(), APP_URL (+16 more)

### Community 35 - "66_mesures.js"
Cohesion: 0.13
Nodes (31): B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test], v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), relDay(), bwRefresh(), bwSheet(), bwSorted(), mzDelta(), sgn() (+23 more)

### Community 36 - "ouverture.py"
Cohesion: 0.16
Nodes (11): clair(), ctx(), donnees(), film(), gardee(), Lent, muet(), photo() (+3 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.08
Nodes (52): B-105 Bilan du mois : des barres sans date, dont la somme ne tombait pas sur le nombre de séances [corrigé v9.3.0] [test], D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], axis(), curve(), draw(), drawBars(), drawLine() (+44 more)

### Community 39 - "chiffres.py"
Cohesion: 0.08
Nodes (46): battus(), bilan(), carnet(), compare(), dates(), an(), mois(), duree() (+38 more)

### Community 40 - "lisible.py"
Cohesion: 0.18
Nodes (13): theme(), calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre() (+5 more)

### Community 41 - "submitForm"
Cohesion: 0.09
Nodes (35): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], Bilan final attendu par le propriétaire (+27 more)

### Community 42 - "tour921.py"
Cohesion: 0.25
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 43 - "Préférences validées depuis la v8.8.0"
Cohesion: 0.20
Nodes (9): Comment travailler avec le propriétaire, Exigences et préférences du propriétaire, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-qualite Contrôle qualité avant de dire « terminé » (2026-12-23) [demande] [fait v9.3.0] (+1 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions du propriétaire (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision du propriétaire : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "67_plan.js"
Cohesion: 0.09
Nodes (58): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], D-v7.7 planificateur [décision], F-planificateur Planificateur [fait v7.7.0], v7.7.0 (28/11/2026) : PUBLIÉE (planificateur : programmes, séances prévues, prévu / réalisé, détail par série), v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord du propriétaire, plAct(), plActivate() (+50 more)

### Community 46 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 47 - "64_notes.js"
Cohesion: 0.21
Nodes (13): B-103 Texte tapé perdu si l'appli était quittée avant de sortir de la case ; « Mon carnet » gardait l'ancienne note [corrigé v9.3.0] [test], exNotes(), nbDate(), nbGrow(), nbMatch(), NCATS, NCN, noteCard() (+5 more)

### Community 48 - "route"
Cohesion: 0.14
Nodes (18): B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test], B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test], actSheet(), goTo(), onbGo(), closeCtx(), countUp(), ctxMenu() (+10 more)

### Community 49 - "s9RecFix"
Cohesion: 0.15
Nodes (25): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait v9.3.0], F-records Records automatiques et objectifs [fait], autoRecs(), boomMsg() (+17 more)

### Community 50 - "62_nutri9.js"
Cohesion: 0.20
Nodes (17): n9Alias(), n9Calc(), n9Draw(), n9Food(), n9Go(), n9Item(), n9Norm(), n9Parse() (+9 more)

### Community 51 - "r1"
Cohesion: 0.23
Nodes (14): n9Add(), n9Html(), n9Qty(), n9Row(), gfmt(), nDayW(), nGrams(), nPush() (+6 more)

### Community 52 - "Modules importants"
Cohesion: 0.11
Nodes (38): Modules importants, B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], D-v7.8 mode séance, analyse par exercice [décision], D-v7.9 répartition, plateaux, surcharge [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0] (+30 more)

### Community 53 - "v6Init"
Cohesion: 0.24
Nodes (14): B-v8.5-1 Stats : deux cadres vides (capture du propriétaire) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), perfHas(), progList(), statSafe(), measureDyn() (+6 more)

### Community 57 - "CoachOS, page « TNF Coaching App » (lue le 2026-12-05)"
Cohesion: 0.22
Nodes (8): Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort), À ne pas reprendre

### Community 58 - "Règles par module (texte d'origine)"
Cohesion: 0.25
Nodes (7): Carnet de notes (v7.2, `src/js/64_notes.js`), Fonctionnalités, Mesures (v7.2, `src/js/66_mesures.js`), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande), Règles par module (texte d'origine), Voix (v7.2)

### Community 59 - "État du projet"
Cohesion: 0.29
Nodes (6): En attente du propriétaire, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`), Prochaines étapes proposées, Reprise rapide, État du projet

### Community 60 - "nutLoad"
Cohesion: 0.33
Nodes (6): B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], v6Load(), nutLoad(), nutOld(), notesLoad()

### Community 61 - "79_wod.js"
Cohesion: 0.25
Nodes (15): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], wodClean(), wodForm(), wodHtml(), WODK, wodN(), wodOf() (+7 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.07
Nodes (26): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord du propriétaire), Décisions du propriétaire (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être) (+18 more)

### Community 66 - "concurrent_futures"
Cohesion: 0.36
Nodes (4): ouvre(), poids(), repos(), temps()

### Community 67 - "snack"
Cohesion: 0.19
Nodes (21): B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], D-v8.3 bilans, comparaison, défis [décision], F-defis Défis personnalisés [fait v8.3.0], addExercise(), exOf(), snack(), addAll(), lbDoRepl() (+13 more)

### Community 69 - "pieges.py"
Cohesion: 0.25
Nodes (9): complet(), lire(), main(), nom(), ouvre(), page(), piege(), pose() (+1 more)

### Community 70 - "61_seance9.js"
Cohesion: 0.08
Nodes (50): B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], close(), PLAT (+42 more)

### Community 72 - "v9.3.0 (27/12/2026) : test max sans clavier, Progrès refait, ouverture sans écran blanc, audit et contrôle qualité ; **publiée** le 27/12/2026 sur demande du propriétaire (« effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »)"
Cohesion: 0.16
Nodes (23): B-109 Fusionner une sauvegarde plus ancienne abîmait un carnet qui avait vécu depuis [corrigé v9.3.0] [test], D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.6 évolution majeure par étapes, pas de cloud [décision], D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], Décisions du propriétaire (à respecter) (+15 more)

### Community 73 - "css_mort.py"
Cohesion: 0.33
Nodes (6): anime(), coupe(), noms(), traite(), utile(), vivant()

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 79 - "moteur"
Cohesion: 0.60
Nodes (4): moteur(), dit(), recu(), fini()

### Community 82 - "plSave"
Cohesion: 0.15
Nodes (18): B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], B-092 Version anglaise : des petits textes restaient en français [corrigé v9.3.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), plEd(), eqLu() (+10 more)

### Community 86 - "toast"
Cohesion: 0.19
Nodes (18): B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], packData(), toast(), bkFromText(), bkParse(), bkPick(), b64() (+10 more)

### Community 87 - "82_find.js"
Cohesion: 0.22
Nodes (15): B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], D-v8.4 recherche, observations, assistant [décision], F-recherche Recherche globale [fait v8.4.0], fdAn(), fdDate(), fdDraw(), fdHay() (+7 more)

### Community 88 - "app.js"
Cohesion: 0.08
Nodes (50): B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], addLink(), advHtml(), audioOn(), calStep(), confetti(), deloadInfo() (+42 more)

### Community 89 - "80_timers6.js"
Cohesion: 0.16
Nodes (26): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Minuteur (v7.4), Dernières tâches (plus récentes d'abord), v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande du propriétaire (« Modifie ça et poste le direct »), tmStart(), wakeOn(), s9FromTimer() (+18 more)

### Community 96 - "70_stats6.js"
Cohesion: 0.14
Nodes (24): D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), ctxSnap(), bestIn(), cmpCard(), cmpData(), cmpHtml() (+16 more)

### Community 99 - "pieges.py"
Cohesion: 0.13
Nodes (5): Heure, Jour, casse(), chemins(), lot()

### Community 103 - "robot.py"
Cohesion: 0.12
Nodes (7): seances(), contrastes(), Garde, graine(), lance(), parcours(), tailles()

### Community 105 - "perso.py"
Cohesion: 0.33
Nodes (3): cherche(), reperes(), sorte()

## Knowledge Gaps
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `Modules importants`, `save`, `56_ill7.js`, `15_backup.js`, `trS`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `10_core6.js`, `59_mobile9.js`, `Décisions depuis la v8.8.0`, `ref_app`, `P`, `61_voix.mjs`, `90_settings6.js`, `14_sur.mjs`, `dataFix`, `72_tests.mjs`, `Construire, tester, vérifier`, `74_install.js`, `66_mesures.js`, `70_prog.mjs`, `submitForm`, `67_plan.js`, `route`, `s9RecFix`, `79_wod.js`, `snack`, `61_seance9.js`, `v9.3.0 (27/12/2026) : test max sans clavier, Progrès refait, ouverture sans écran blanc, audit et contrôle qualité ; **publiée** le 27/12/2026 sur demande du propriétaire (« effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »)`, `toast`, `82_find.js`, `80_timers6.js`, `70_stats6.js`?**
  _High betweenness centrality (0.194) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 195 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11918367346938775 - nodes in this community are weakly interconnected._
- **Why does `Construire, tester, vérifier` connect `Construire, tester, vérifier` to `ouverture.py`, `trS`, `qualite.py`, `lisible.py`, `css_mort.py`, `59_mobile9.js`, `Corrigés`?**
  _High betweenness centrality (0.189) - this node is a cross-community bridge._
- **Are the 83 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 83 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._
- **Why does `trS()` connect `trS` to `Modules importants`, `save`, `56_ill7.js`, `85_share6.js`, `81_bilan.js`, `62_nutri.js`, `61_voix.mjs`, `Carnet de séances : instructions pour Claude Code`, `72_tests.mjs`, `Construire, tester, vérifier`, `74_install.js`, `66_mesures.js`, `70_prog.mjs`, `submitForm`, `67_plan.js`, `Modules importants`, `v6Init`, `Règles par module (texte d'origine)`, `79_wod.js`, `snack`, `v9.3.0 (27/12/2026) : test max sans clavier, Progrès refait, ouverture sans écran blanc, audit et contrôle qualité ; **publiée** le 27/12/2026 sur demande du propriétaire (« effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »)`, `plSave`, `toast`, `82_find.js`, `app.js`, `80_timers6.js`?**
  _High betweenness centrality (0.168) - this node is a cross-community bridge._