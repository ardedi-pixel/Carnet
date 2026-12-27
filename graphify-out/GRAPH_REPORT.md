# Graph Report - Carnet  (2026-12-27)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2262 nodes · 6950 edges · 90 communities (78 shown, 12 thin omitted)
- Extraction: 65% EXTRACTED · 35% INFERRED · 0% AMBIGUOUS · INFERRED: 2466 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ade376e2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- 79_lib.js
- 63_supp.js
- illScene
- 15_backup.js
- datetime
- qualite.py
- 20_chars.js
- 85_share6.js
- 81_bilan.js
- 80_timers6.js
- 59_mobile9.js
- 62_nutri.js
- Décisions depuis la v8.8.0
- 68_graph.mjs
- re
- json
- Inventaire par onglet
- 61_voix.mjs
- 56_ill7.js
- ico
- 14_sur.mjs
- PLN
- dataFix
- Corrigés
- trS
- save
- P
- 64_notes.js
- surete.py
- plMoveTo
- home72
- sw.js
- robot.py
- v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)
- 66_mesures.js
- ouverture.py
- 70_prog.mjs
- Navigateur
- chiffres.py
- lisible.py
- Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression
- tour921.py
- Préférences validées depuis la v8.8.0
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- render
- 78_recov.js
- bilData
- voix921.py
- F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0]
- 71_jacket7.js
- webkit.py
- Modules importants
- pieges.py
- 94_dict.js
- session_start.sh
- 58_foods.js
- Carnet de séances : instructions pour Claude Code
- i7hip
- drawForm
- État du projet
- 79_wod.js
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- seaNow
- PROMPT-REFONTE-9.md
- 61_seance9.js
- reseau
- time
- build.py
- Bugs
- mobile91/LISEZMOI.md
- snack
- fitHead
- vitesse.py
- mobile92/LISEZMOI.md
- 72_tests.mjs
- 60_voixmots.mjs
- skTap
- 67_plan.js
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
- app.js
- 60_form6.js
- moteur
- s9Card
- maj.py
- afterAdd
- pieges.py

## God Nodes (most connected - your core abstractions)
1. `Modules importants` - 196 edges
2. `Corrigés` - 125 edges
3. `save()` - 84 edges
4. `ico()` - 84 edges
5. `trS()` - 73 edges
6. `openSheet()` - 55 edges
7. `Inventaire par onglet` - 50 edges
8. `toast()` - 49 edges
9. `SP()` - 47 edges
10. `charSvg()` - 38 edges

## Surprising Connections (you probably didn't know these)
- `Règles absolues` --references--> `trS()`  [INFERRED]
  CLAUDE.md → dev/src/js/95_i18n.js
- `Minuteur (v7.4)` --references--> `tmRestore()`  [INFERRED]
  dev/brain/FEATURES.md → dev/src/js/80_timers6.js
- `Modules importants` --references--> `coachRange()`  [INFERRED]
  dev/brain/ARCHITECTURE.md → dev/src/js/88_coach.mjs
- `v7.5.0 (28/11/2026) : PUBLIÉE (compléments alimentaires : cycles, routine, rappels, calendrier, historique)` --references--> `spIcsState()`  [INFERRED]
  dev/PLAN.md → dev/src/js/63_suppn.js
- `v7.7.0 (28/11/2026) : PUBLIÉE (planificateur : programmes, séances prévues, prévu / réalisé, détail par série)` --references--> `plBoot()`  [INFERRED]
  dev/PLAN.md → dev/src/js/67_plan.js

## Import Cycles
- None detected.

## Communities (90 total, 12 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.12
Nodes (33): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), bodies(), build(), changes(), check() (+25 more)

### Community 1 - "79_lib.js"
Cohesion: 0.07
Nodes (71): B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-084 Renommer : les défis ne suivaient jamais, et une séance en cours arrêtait tout au milieu [corrigé v9.3.0] [test], B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], B-095 Renommer un exercice pouvait effacer des séries [corrigé v9.3.0] [test], B-113 Une feuille ouverte depuis une autre s'affichait au milieu ou tout en bas, titre caché [corrigé v9.3.0] [test], D-v8.4 recherche, observations, assistant [décision] (+63 more)

### Community 2 - "63_supp.js"
Cohesion: 0.06
Nodes (151): B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], SP(), SP_OK, spAdd(), spAt() (+143 more)

### Community 3 - "illScene"
Cohesion: 0.34
Nodes (24): i7(), i7bandSvg(), i7basket(), i7bush(), i7cloud(), i7decoSvg(), i7fir(), i7flakes() (+16 more)

### Community 4 - "15_backup.js"
Cohesion: 0.06
Nodes (76): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], B-109 Fusionner une sauvegarde plus ancienne abîmait un carnet qui avait vécu depuis [corrigé v9.3.0] [test], B-111 Téléphone neuf : une sauvegarde importée perdait les réglages et cachait Nutrition et Compléments [corrigé v9.3.0] [test], D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision] (+68 more)

### Community 5 - "datetime"
Cohesion: 0.13
Nodes (14): dates(), an(), mois(), main(), DD(), open_dev(), seed(), tap() (+6 more)

### Community 6 - "qualite.py"
Cohesion: 0.07
Nodes (31): Construire, tester, vérifier, abime(), assez(), bilan(), chiffres(), code(), construit(), empreinte() (+23 more)

### Community 7 - "20_chars.js"
Cohesion: 0.05
Nodes (91): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, AMB (+83 more)

### Community 8 - "85_share6.js"
Cohesion: 0.07
Nodes (70): B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], v6.2.0 (26/11/2026) : PUBLIÉE, bilanData(), deMot(), favList(), fitTxt(), noRestRun() (+62 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.17
Nodes (23): B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], B-105 Bilan du mois : des barres sans date, dont la somme ne tombait pas sur le nombre de séances [corrigé v9.3.0] [test], grBars(), bilAv(), bilDraw(), bilHtml(), BILK, bilKpi() (+15 more)

### Community 10 - "80_timers6.js"
Cohesion: 0.21
Nodes (19): D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], tmStart(), wakeOn(), stairs6(), tm6Post(), tmDesc(), tmHM(), tmLoop() (+11 more)

### Community 11 - "59_mobile9.js"
Cohesion: 0.12
Nodes (28): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], B-107 Rangées qui défilent : rien ne montrait la suite, et le choix touché sortait de l'écran [corrigé v9.3.0] [test], B-108 Horloge du téléphone changée : plus de sauvegarde automatique, boutons muets, appli figée [corrigé v9.3.0] [test], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande de Diego : « publie tout »), après la version d'essai `…/Carnet/essai/`, rowSel() (+20 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.09
Nodes (57): setHead(), n9Add(), n9Alias(), n9Calc(), n9Draw(), n9Food(), n9Go(), n9Html() (+49 more)

### Community 13 - "Décisions depuis la v8.8.0"
Cohesion: 0.12
Nodes (16): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+8 more)

### Community 14 - "68_graph.mjs"
Cohesion: 0.28
Nodes (19): axis(), curve(), draw(), drawBars(), drawLine(), FS(), goalLine(), grDates() (+11 more)

### Community 15 - "re"
Cohesion: 0.10
Nodes (24): anime(), coupe(), noms(), traite(), utile(), vivant(), found(), impossibles() (+16 more)

### Community 16 - "json"
Cohesion: 0.09
Nodes (7): missing(), norm(), _dd(), mk(), one(), lit(), note()

### Community 17 - "Inventaire par onglet"
Cohesion: 0.09
Nodes (25): F-coach Rapport pour un coach [fait v8.8.0], F-effort Effort RPE / RIR [fait v8.8.0], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision de Diego « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0], F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0], F-outils Outils rangés et glossaire [fait v8.6.0], F-progres9 Progrès : 3 indicateurs [fait v9.0.0], F-propositions Propositions de charge [fait v7.9.0, v8.8.0] (+17 more)

### Community 18 - "61_voix.mjs"
Cohesion: 0.15
Nodes (29): F-voix921 Dicter sa séance [fait v9.2.1], s9PyFrom(), draw(), fail(), glued(), halt(), index(), kbd() (+21 more)

### Community 19 - "56_ill7.js"
Cohesion: 0.12
Nodes (17): I7ALT, I7APPLE, I7BLOOM, I7C, I7FALL, I7GREEN, I7PALE, i7picnic() (+9 more)

### Community 20 - "ico"
Cohesion: 0.05
Nodes (82): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], B-104 Fiche fermée en touchant à côté : ce qui était tapé disparaissait sans un mot [corrigé v9.3.0] [test], B-112 iPhone, appli pas installée : l'effacement possible par Safari n'était pas dit, et l'appli installée repartait de zéro [corrigé v9.3.0] [test], F-installation Installation, partage, iPhone et Android [fait v7.4.0], F-ouverture93 Ouverture de l'appli sans écran vide [fait, non publié], iPhone et Android, installation, partage (v7.4), v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), gFerme() (+74 more)

### Community 21 - "14_sur.mjs"
Cohesion: 0.14
Nodes (24): B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait, non publié], v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande de Diego (« une fois tout ça de fait oui publie la 9.2.1 »), dayTurn(), load() (+16 more)

### Community 22 - "PLN"
Cohesion: 0.18
Nodes (24): B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], F-planificateur Planificateur [fait v7.7.0], v8.8.3 (30/11/2026) : séances prévues à jour après une modification du programme, publiée avec l'accord de Diego, plAct(), plActivate(), plBoot(), plDow(), plDrop() (+16 more)

### Community 23 - "dataFix"
Cohesion: 0.12
Nodes (30): Architecture, Architecture, Publier (seulement avec l'accord de Diego), Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test] (+22 more)

### Community 24 - "Corrigés"
Cohesion: 0.04
Nodes (53): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test], B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test] (+45 more)

### Community 25 - "trS"
Cohesion: 0.14
Nodes (26): Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test], B-092 Version anglaise : des petits textes restaient en français [corrigé v9.3.0] [test], F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0], eqLu(), dateNames(), dictNE() (+18 more)

### Community 26 - "save"
Cohesion: 0.14
Nodes (34): B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test], F-defis Défis personnalisés [fait v8.3.0], addExercise(), addLink(), delSession(), sAct() (+26 more)

### Community 27 - "P"
Cohesion: 0.26
Nodes (5): P, pdfEnc(), pdfLen(), pdfTxt(), pdfW()

### Community 28 - "64_notes.js"
Cohesion: 0.07
Nodes (40): B-103 Texte tapé perdu si l'appli était quittée avant de sortir de la case ; « Mon carnet » gardait l'ancienne note [corrigé v9.3.0] [test], Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées, Points forts à retenir, Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort) (+32 more)

### Community 29 - "surete.py"
Cohesion: 0.16
Nodes (30): B-110 Exercice renommé : la fusion écrasait les séances corrigées depuis, sans rien dire [corrigé v9.3.0] [test], donnees(), annule(), cas(), bientot(), coupee(), ctx(), double() (+22 more)

### Community 30 - "plMoveTo"
Cohesion: 0.14
Nodes (16): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], D-v7.7 planificateur [décision], Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée) (+8 more)

### Community 31 - "home72"
Cohesion: 0.23
Nodes (13): F-accueil Accueil immersif [fait v7.2.0], v7.2.0 (27/11/2026) : PUBLIÉE, animRings(), HCARDS, hdr6(), homeMsg(), mascScene(), ring() (+5 more)

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "robot.py"
Cohesion: 0.10
Nodes (8): controle(), seances(), contrastes(), Garde, lance(), parcours(), neuf(), tailles()

### Community 34 - "v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)"
Cohesion: 0.19
Nodes (16): F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0], Dernières tâches (plus récentes d'abord), v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »), confetti(), reward(), sWin(), tmFin() (+8 more)

### Community 35 - "66_mesures.js"
Cohesion: 0.10
Nodes (37): B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test], Carnet de notes (v7.2, `src/js/64_notes.js`), F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], Fonctionnalités, Mesures (v7.2, `src/js/66_mesures.js`), Minuteur (v7.4), Nutrition « carnet » (v7.2, `src/js/62_nutri.js`), Retirés (ne pas réintroduire sans demande) (+29 more)

### Community 36 - "ouverture.py"
Cohesion: 0.17
Nodes (11): clair(), ctx(), donnees(), film(), gardee(), Lent, muet(), photo() (+3 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.14
Nodes (26): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], recEv(), mascState(), big(), evo(), filt(), first() (+18 more)

### Community 39 - "chiffres.py"
Cohesion: 0.15
Nodes (22): battus(), bilan(), carnet(), compare(), duree(), ecart(), enpdf(), evolution() (+14 more)

### Community 40 - "lisible.py"
Cohesion: 0.15
Nodes (15): B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test], theme(), calme(), encoche(), lance(), largeur(), longs(), mesure() (+7 more)

### Community 41 - "Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression"
Cohesion: 0.29
Nodes (6): Bilan final attendu par Diego, Décisions de Diego (2026-12-13) [décision], Plan (ordre imposé par Diego), Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression, Suivi de la refonte, Tests obligatoires (Playwright `dev/t16.py` + nouveaux)

### Community 42 - "tour921.py"
Cohesion: 0.38
Nodes (10): jour(), D(), donnees(), ecrans(), jour(), ok(), opn(), run() (+2 more)

### Community 43 - "Préférences validées depuis la v8.8.0"
Cohesion: 0.20
Nodes (9): Comment travailler avec Diego, Exigences et préférences de Diego, Le projet et la personne, Préférences validées depuis la v8.8.0, R-cerveau-central Cerveau central personnel, multimodal et permanent (2026-11-30) [demande] [fait, non publié], R-cerveau Deuxième cerveau permanent (2026-11-29) [demande] [fait, non publié], R-plugins Outils demandés [demande], R-qualite Contrôle qualité avant de dire « terminé » (2026-12-23) [demande] [fait, non publié] (+1 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions de Diego (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision de Diego : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "render"
Cohesion: 0.22
Nodes (17): render(), renderDetail(), emo(), noEmo(), plCell(), plCellLab(), plDayHtml(), plDone() (+9 more)

### Community 46 - "78_recov.js"
Cohesion: 0.26
Nodes (12): D-v8.0 journal de récupération [décision], F-recuperation Journal de récupération [fait v8.0.0], grLine(), RC(), rcDay(), RCF, rcHome(), rcPanel() (+4 more)

### Community 47 - "bilData"
Cohesion: 0.20
Nodes (21): B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], D-v8.3 bilans, comparaison, défis [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bilans Bilans et comparaison de périodes [fait v8.3.0], pf1rm(), pfBW(), pfDelta(), pfMain() (+13 more)

### Community 48 - "voix921.py"
Cohesion: 0.51
Nodes (10): android(), dictee(), form(), ok(), opn(), pannes(), run(), sans() (+2 more)

### Community 49 - "F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0]"
Cohesion: 0.22
Nodes (13): D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], s9EmHtml(), s9Fill(), s9Fld(), s9FmOut(), s9FmVol() (+5 more)

### Community 50 - "71_jacket7.js"
Cohesion: 0.21
Nodes (19): D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], badgeList(), ctxSnap(), renderBadges(), renderJacket(), jacketSvg() (+11 more)

### Community 51 - "webkit.py"
Cohesion: 0.11
Nodes (7): graines(), main(), memes(), mesure(), Page, parcours(), python()

### Community 52 - "Modules importants"
Cohesion: 0.17
Nodes (25): Modules importants, B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], D-v7.9 répartition, plateaux, surcharge [décision], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], plSets(), pfMetrics(), prPer(), exSheet() (+17 more)

### Community 53 - "pieges.py"
Cohesion: 0.25
Nodes (9): complet(), lire(), main(), nom(), ouvre(), page(), piege(), pose() (+1 more)

### Community 57 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 58 - "i7hip"
Cohesion: 0.36
Nodes (9): F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), v7.3.0 (27/11/2026) : PUBLIÉE (répétition au toucher, hip thrust, coupe, veste de saison, badges), mascRep(), mascSay(), i7bench(), i7hip(), i7plate() (+1 more)

### Community 59 - "drawForm"
Cohesion: 0.17
Nodes (20): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], Audit (2026-12-13, version 8.8.3) [code], v8.1.0 (28/11/2026) : PUBLIÉE (corrections, Skills sans jeu, interface simplifiée), v8.8.2 (30/11/2026) : séances du programme au choix, formulaire dans l'ordre d'avant la v8.1, drawForm() (+12 more)

### Community 60 - "État du projet"
Cohesion: 0.29
Nodes (6): En attente de Diego, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`), Prochaines étapes proposées, Reprise rapide, État du projet

### Community 61 - "79_wod.js"
Cohesion: 0.25
Nodes (15): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], wodClean(), wodForm(), wodHtml(), WODK, wodN(), wodOf() (+7 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.09
Nodes (22): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Deuxième cerveau et correctif B-001 (30/11/2026) : non publié, non commité (attend l'accord de Diego), Décisions de Diego (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques (+14 more)

### Community 64 - "seaNow"
Cohesion: 0.47
Nodes (6): D-v7.1 système saison × activité [décision], F-calendrier Calendrier mois et semaine [fait v7.1.0], v7.1.0 (27/11/2026) : système central d'illustrations de saison, calendrier en scènes, mesures, carnet nutrition, illDay(), illTile(), seaNow()

### Community 66 - "61_seance9.js"
Cohesion: 0.12
Nodes (23): B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], B-064 Dernier mot tapé perdu si l'appli est quittée aussitôt [corrigé v9.3.0] [test], v9.0.0 (13/12/2026) : refonte « simplification extrême », publiée sur demande de Diego (« que tu publies la mise à jour de production »), close(), tard(), tardNow(), form(), lvBoot() (+15 more)

### Community 67 - "reseau"
Cohesion: 0.47
Nodes (4): reseau(), compte(), do_GET(), end_headers()

### Community 68 - "time"
Cohesion: 0.10
Nodes (11): copie(), fichiers(), Muet, Serveur, site(), copie(), essai(), fenetre() (+3 more)

### Community 72 - "snack"
Cohesion: 0.23
Nodes (19): B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait, non publié], F-records Records automatiques et objectifs [fait], autoRecs(), boomMsg(), checkGoals() (+11 more)

### Community 74 - "vitesse.py"
Cohesion: 0.43
Nodes (4): ouvre(), poids(), repos(), temps()

### Community 76 - "72_tests.mjs"
Cohesion: 0.24
Nodes (15): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait, non publié], draft(), drop(), field(), graph(), keep() (+7 more)

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 78 - "skTap"
Cohesion: 0.31
Nodes (12): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], renderSkills(), skBar(), skCur(), SKD, skDetail() (+4 more)

### Community 80 - "67_plan.js"
Cohesion: 0.11
Nodes (28): B-065 Corbeille touchée deux fois : deux lignes supprimées, sans « Annuler » [corrigé v9.3.0] [test], B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], exOf(), exVus(), plEd(), plAddX(), plChanged() (+20 more)

### Community 83 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.29
Nodes (10): B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), loadExtra(), perfHas(), progList(), statSafe() (+2 more)

### Community 88 - "app.js"
Cohesion: 0.07
Nodes (54): B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test], B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], actSheet(), advHtml(), audioOn(), calStep(), deloadInfo() (+46 more)

### Community 89 - "60_form6.js"
Cohesion: 0.31
Nodes (6): drawMeta5(), drawMeta(), EG_C, egHtml(), feel6(), feel6r()

### Community 93 - "moteur"
Cohesion: 0.60
Nodes (4): moteur(), dit(), recu(), fini()

### Community 95 - "s9Card"
Cohesion: 0.13
Nodes (23): B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], perfSets(), s9Card(), s9Copy(), s9Day(), s9Delta() (+15 more)

### Community 97 - "maj.py"
Cohesion: 0.10
Nodes (15): attend(), date(), derniere(), ecart(), ecrans(), essai(), garde(), git() (+7 more)

### Community 98 - "afterAdd"
Cohesion: 0.42
Nodes (8): v6Saved(), afterAdd(), helloPick(), MSG, msg2(), msg(), msgBank(), msgFill()

### Community 99 - "pieges.py"
Cohesion: 0.13
Nodes (5): Heure, Jour, casse(), chemins(), lot()

## Knowledge Gaps
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `79_lib.js`, `63_supp.js`, `illScene`, `15_backup.js`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `80_timers6.js`, `59_mobile9.js`, `68_graph.mjs`, `Inventaire par onglet`, `61_voix.mjs`, `ico`, `14_sur.mjs`, `PLN`, `dataFix`, `save`, `P`, `64_notes.js`, `plMoveTo`, `home72`, `v9.2.0 (19/12/2026) : EMOM, pyramide, records séparés, saisie allégée ; publiée directement sur demande de Diego (« Modifie ça et poste le direct »)`, `66_mesures.js`, `70_prog.mjs`, `render`, `78_recov.js`, `bilData`, `F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0]`, `71_jacket7.js`, `drawForm`, `79_wod.js`, `61_seance9.js`, `snack`, `72_tests.mjs`, `skTap`, `67_plan.js`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`, `app.js`, `s9Card`, `afterAdd`?**
  _High betweenness centrality (0.239) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 195 INFERRED edges - model-reasoned connections that need verification._
- **Should `brain.py` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._
- **Why does `Construire, tester, vérifier` connect `qualite.py` to `79_lib.js`, `61_seance9.js`, `ouverture.py`, `lisible.py`, `re`, `ico`, `dataFix`, `trS`?**
  _High betweenness centrality (0.175) - this node is a cross-community bridge._
- **Are the 72 inferred relationships involving `save()` (e.g. with `B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test]` and `B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test]`) actually correct?**
  _`save()` has 72 INFERRED edges - model-reasoned connections that need verification._
- **Should `79_lib.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06963470319634703 - nodes in this community are weakly interconnected._
- **Why does `trS()` connect `trS` to `79_lib.js`, `63_supp.js`, `15_backup.js`, `qualite.py`, `85_share6.js`, `81_bilan.js`, `80_timers6.js`, `62_nutri.js`, `68_graph.mjs`, `61_voix.mjs`, `ico`, `PLN`, `dataFix`, `save`, `64_notes.js`, `home72`, `66_mesures.js`, `70_prog.mjs`, `render`, `bilData`, `Modules importants`, `Carnet de séances : instructions pour Claude Code`, `drawForm`, `79_wod.js`, `snack`, `67_plan.js`, `app.js`, `s9Card`?**
  _High betweenness centrality (0.157) - this node is a cross-community bridge._