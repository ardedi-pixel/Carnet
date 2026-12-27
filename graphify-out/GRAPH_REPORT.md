# Graph Report - Carnet  (2026-12-27)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2284 nodes · 7058 edges · 93 communities (80 shown, 13 thin omitted)
- Extraction: 64% EXTRACTED · 36% INFERRED · 0% AMBIGUOUS · INFERRED: 2512 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3b483fb5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- brain.py
- Modules importants
- save
- illScene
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
- bilData
- 61_voix.mjs
- 95_i18n.js
- 90_settings6.js
- 14_sur.mjs
- shutil
- dataFix
- Corrigés
- maj.py
- 72_tests.mjs
- Page
- 64_notes.js
- surete.py
- Construire, tester, vérifier
- Navigateur
- sw.js
- 56_ill7.js
- Décisions du propriétaire (à respecter)
- 89_crypt.mjs
- ouverture.py
- 70_prog.mjs
- 40_home6.js
- chiffres.py
- lisible.py
- Inventaire par onglet
- tour921.py
- skTap
- Cahier 9.1 : application mobile, fiabilité, expérience au toucher
- 67_plan.js
- Deuxième cerveau du projet Carnet
- exIdAlign
- route
- saveTests
- home72
- 25_icon6.js
- 77_ana.js
- v6Init
- 94_dict.js
- session_start.sh
- 58_foods.js
- seaNow
- P
- Carnet de séances : instructions pour Claude Code
- bkBoot
- 79_wod.js
- Version d'essai 9.1 : fiche de test sur vrais téléphones
- Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)
- concurrent_futures
- PROMPT-REFONTE-9.md
- État du projet
- Bugs
- bkRender
- pieges.py
- 61_seance9.js
- mobile91/LISEZMOI.md
- fitHead
- css_mort.py
- snack
- mobile92/LISEZMOI.md
- 60_voixmots.mjs
- renderHome
- moteur
- toast
- afterAdd
- app.js
- 74_install.js
- rmOn
- build.py
- 71_jacket7.js
- 70_stats6.js
- v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)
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
- `Modules importants` --references--> `coachRange()`  [INFERRED]
  dev/brain/ARCHITECTURE.md → dev/src/js/88_coach.mjs
- `B-092 Version anglaise : des petits textes restaient en français [corrigé v9.3.0] [test]` --references--> `eqLu()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/62_nutri.js
- `B-106 Calendrier des compléments : légende fausse, changement de dose jamais affiché [corrigé v9.3.0] [test]` --references--> `spNext()`  [INFERRED]
  dev/brain/BUGS.md → dev/src/js/63_supp.js
- `B-061 « Annuler » effaçait la récupération d'un autre jour [corrigé v9.3.0] [test]` --references--> `annule()`  [INFERRED]
  dev/brain/BUGS.md → dev/tools/surete.py

## Import Cycles
- None detected.

## Communities (93 total, 13 thin omitted)

### Community 0 - "brain.py"
Cohesion: 0.16
Nodes (29): Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié], Outils (`dev/brain/tools/brain.py`), app_version(), attach_curation(), build(), changes(), check(), code_files() (+21 more)

### Community 1 - "Modules importants"
Cohesion: 0.13
Nodes (49): Modules importants, B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test], B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test], F-bibliotheque Bibliothèque d'exercices [fait v8.2.0], mgOf(), perfTxt(), renderGuideList(), showGuide() (+41 more)

### Community 2 - "save"
Cohesion: 0.06
Nodes (157): B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test], B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test], D-v7.5 compléments alimentaires [décision], Compléments alimentaires (v7.5, `63_supp*.js`), F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0], F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait v9.3.0], save(), ico() (+149 more)

### Community 3 - "illScene"
Cohesion: 0.32
Nodes (25): i7(), i7bandSvg(), i7basket(), i7bush(), i7cloud(), i7decoSvg(), i7fir(), i7flakes() (+17 more)

### Community 4 - "15_backup.js"
Cohesion: 0.19
Nodes (28): B-109 Fusionner une sauvegarde plus ancienne abîmait un carnet qui avait vécu depuis [corrigé v9.3.0] [test], B-111 Téléphone neuf : une sauvegarde importée perdait les réglages et cachait Nutrition et Compléments [corrigé v9.3.0] [test], D-v7.6 évolution majeure par étapes, pas de cloud [décision], F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0], v9.3.0 (27/12/2026) : test max sans clavier, Progrès refait, ouverture sans écran blanc, audit et contrôle qualité ; **publiée** le 27/12/2026 sur demande du propriétaire (« effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »), bkApply(), bkByDate(), bkById() (+20 more)

### Community 5 - "openSheet"
Cohesion: 0.17
Nodes (15): B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test], D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision], F-confidentialite Confidentialité et suppression complète [fait v8.5.0], openSheet(), snackHide(), bkImport(), pvHtml(), pvSheet() (+7 more)

### Community 6 - "qualite.py"
Cohesion: 0.10
Nodes (22): abime(), chiffres(), code(), construit(), fautes(), fin(), images(), iphone() (+14 more)

### Community 7 - "20_chars.js"
Cohesion: 0.14
Nodes (45): F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0], CH_ANIM, CH_HAIRC, CH_HAIRN, CH_HS, CH_HTOP, CH_ORDER, CH_POSE (+37 more)

### Community 8 - "85_share6.js"
Cohesion: 0.16
Nodes (40): B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test], v6.2.0 (26/11/2026) : PUBLIÉE, deMot(), fitTxt(), rrect(), shareFile(), svgImg(), shownName() (+32 more)

### Community 9 - "81_bilan.js"
Cohesion: 0.15
Nodes (25): B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test], exportCSV(), bilAv(), bilDraw(), bilHtml(), BILK, bilKpi(), bilLab() (+17 more)

### Community 10 - "10_core6.js"
Cohesion: 0.10
Nodes (32): B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test], B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test], F-accessibilite Accessibilité [fait v8.5.0], F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0], v6.1 (26/11/2026), AMB, ambCls(), ambGo() (+24 more)

### Community 11 - "59_mobile9.js"
Cohesion: 0.14
Nodes (23): B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test], B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test], B-107 Rangées qui défilent : rien ne montrait la suite, et le choix touché sortait de l'écran [corrigé v9.3.0] [test], v9.1.0 (13/12/2026) : mobile, fiabilité de l'éditeur ; **publiée pour tous** le 13/12/2026 (demande du propriétaire : « publie tout »), après la version d'essai `…/Carnet/essai/`, rowSel(), hap9(), keep(), m9Dec() (+15 more)

### Community 12 - "62_nutri.js"
Cohesion: 0.05
Nodes (91): B-087 Listes coupées sans le dire [corrigé v9.3.0] [test], B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test], Mesures (v7.2, `src/js/66_mesures.js`), v7.4.0 (27/11/2026) : PUBLIÉE (vraie appli sur iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant), relDay(), setHead(), bwRefresh(), bwSheet() (+83 more)

### Community 13 - "Décisions depuis la v8.8.0"
Cohesion: 0.11
Nodes (17): D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision], D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision], D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision], D-2026-11-30-commit Commit autorisé sur la branche de travail [décision], D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision], D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision], D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision], D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91] (+9 more)

### Community 14 - "68_graph.mjs"
Cohesion: 0.23
Nodes (22): B-105 Bilan du mois : des barres sans date, dont la somme ne tombait pas sur le nombre de séances [corrigé v9.3.0] [test], axis(), curve(), draw(), drawBars(), drawLine(), FS(), goalLine() (+14 more)

### Community 15 - "re"
Cohesion: 0.11
Nodes (19): found(), impossibles(), is_ui(), literals(), load_dict(), no_emo(), ouvrir(), phrases() (+11 more)

### Community 16 - "json"
Cohesion: 0.08
Nodes (8): missing(), norm(), mk(), controle(), one(), DD(), open_dev(), seed()

### Community 17 - "bilData"
Cohesion: 0.21
Nodes (21): B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test], D-v8.3 bilans, comparaison, défis [décision], F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0], F-bilans Bilans et comparaison de périodes [fait v8.3.0], pf1rm(), pfBW(), pfDelta(), pfMain() (+13 more)

### Community 18 - "61_voix.mjs"
Cohesion: 0.14
Nodes (30): F-voix921 Dicter sa séance [fait v9.2.1], s9PyFrom(), s9RecAs(), draw(), fail(), glued(), halt(), index() (+22 more)

### Community 19 - "95_i18n.js"
Cohesion: 0.12
Nodes (25): Traductions (EN / NL) [obsolète depuis v9.0.0 : anglais seulement], B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test], B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test], F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0], noEmo(), dateNames(), dictNE(), dnCache (+17 more)

### Community 20 - "90_settings6.js"
Cohesion: 0.19
Nodes (19): B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test], curAcc(), instClose(), chips6(), codeBtn(), copyTxt(), icoWizard(), LANGS (+11 more)

### Community 21 - "14_sur.mjs"
Cohesion: 0.23
Nodes (16): B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test], B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test], load(), abimeKeep(), abimeSheet(), fini(), gen, J (+8 more)

### Community 22 - "shutil"
Cohesion: 0.09
Nodes (13): Muet, Serveur, site(), cle(), copie(), deja(), essai(), fichiers() (+5 more)

### Community 23 - "dataFix"
Cohesion: 0.26
Nodes (18): B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test], B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test], B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test], B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test], F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0], dataFix(), VD_TEC, vdClean() (+10 more)

### Community 24 - "Corrigés"
Cohesion: 0.04
Nodes (57): B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code], B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test], B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test], B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test], B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test], B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test], B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test], B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test] (+49 more)

### Community 25 - "maj.py"
Cohesion: 0.10
Nodes (16): copie(), attend(), date(), derniere(), ecart(), ecrans(), essai(), garde() (+8 more)

### Community 26 - "72_tests.mjs"
Cohesion: 0.24
Nodes (15): B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test], B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test], F-testmax93 Test max du mois : voir sans clavier [fait v9.3.0], draft(), drop(), field(), graph(), keep() (+7 more)

### Community 27 - "Page"
Cohesion: 0.11
Nodes (7): graines(), main(), memes(), mesure(), Page, parcours(), python()

### Community 28 - "64_notes.js"
Cohesion: 0.05
Nodes (55): B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test], B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test], B-103 Texte tapé perdu si l'appli était quittée avant de sortir de la case ; « Mon carnet » gardait l'ancienne note [corrigé v9.3.0] [test], Applications concurrentes : analyses et recommandations, Ce que c'est `[source]`, CoachOS, page « TNF Coaching App » (lue le 2026-12-05), Comparaison avec Carnet `[code]`, Limites observées (+47 more)

### Community 29 - "surete.py"
Cohesion: 0.16
Nodes (30): B-110 Exercice renommé : la fusion écrasait les séances corrigées depuis, sans rien dire [corrigé v9.3.0] [test], donnees(), annule(), cas(), bientot(), coupee(), ctx(), double() (+22 more)

### Community 30 - "Construire, tester, vérifier"
Cohesion: 0.09
Nodes (17): Architecture, Architecture, Construire, tester, vérifier, Publier (seulement avec l'accord du propriétaire), Version d'essai (`essai/`, v9.1) [fait v9.1.0-essai.1], fichiers(), assez(), bilan() (+9 more)

### Community 32 - "sw.js"
Cohesion: 0.32
Nodes (5): dort(), F, ouvre(), spAct(), spQueue()

### Community 33 - "56_ill7.js"
Cohesion: 0.13
Nodes (19): I7ALT, I7APPLE, i7bench(), I7BLOOM, I7C, I7FALL, I7GREEN, I7PALE (+11 more)

### Community 34 - "Décisions du propriétaire (à respecter)"
Cohesion: 0.16
Nodes (17): D-idees Idées D du dossier d'idées (v6.1) [décision], D-v6.3 persos Athlète, ton sobre [décision], D-v7.0 accueil minimaliste, onglet Nutrition [décision], D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision], D-v7.8 mode séance, analyse par exercice [décision], D-v8.0 journal de récupération [décision], Décisions du propriétaire (à respecter), F-recuperation Journal de récupération [fait v8.0.0] (+9 more)

### Community 35 - "89_crypt.mjs"
Cohesion: 0.20
Nodes (12): D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision], F-coach Rapport pour un coach [fait v8.8.0], cO, coachRange(), coachSheet(), CP, opt(), b64() (+4 more)

### Community 36 - "ouverture.py"
Cohesion: 0.16
Nodes (11): clair(), ctx(), donnees(), film(), gardee(), Lent, muet(), photo() (+3 more)

### Community 37 - "70_prog.mjs"
Cohesion: 0.14
Nodes (29): B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test], big(), evo(), filt(), first(), okF(), PER, places() (+21 more)

### Community 38 - "40_home6.js"
Cohesion: 0.18
Nodes (13): renderStats(), wStreak(), wStreakFrom(), animRings(), emptyArt(), flame(), HCARDS, hdr6() (+5 more)

### Community 39 - "chiffres.py"
Cohesion: 0.08
Nodes (46): battus(), bilan(), carnet(), compare(), dates(), an(), mois(), duree() (+38 more)

### Community 40 - "lisible.py"
Cohesion: 0.18
Nodes (13): theme(), calme(), encoche(), lance(), largeur(), longs(), mesure(), ouvre() (+5 more)

### Community 41 - "Inventaire par onglet"
Cohesion: 0.06
Nodes (46): B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test], B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test], B-065 Corbeille touchée deux fois : deux lignes supprimées, sans « Annuler » [corrigé v9.3.0] [test], F-effort Effort RPE / RIR [fait v8.8.0], F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2], F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision du propriétaire « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire], F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0], F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1] (+38 more)

### Community 42 - "tour921.py"
Cohesion: 0.25
Nodes (12): donnees(), ecrans(), jour(), ok(), opn(), reseau(), compte(), do_GET() (+4 more)

### Community 43 - "skTap"
Cohesion: 0.13
Nodes (22): B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test], D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision], F-skills Skills sans jeu [fait v8.1.0], Comment travailler avec le propriétaire, Exigences et préférences du propriétaire, Le projet et la personne, Préférences validées depuis la v8.8.0, R-badges Badges : en créer plus, et une animation quand on en gagne un [demande] (+14 more)

### Community 44 - "Cahier 9.1 : application mobile, fiabilité, expérience au toucher"
Cohesion: 0.33
Nodes (5): Cahier 9.1 : application mobile, fiabilité, expérience au toucher, Décisions du propriétaire (2026-12-13) [décision], Ordre de priorité (mot pour mot), Texte complet (mot pour mot), Étude : déverrouillage par Face ID / empreinte (décision du propriétaire : « Étude seulement (Recommandé) », aucun code) [envisagé]

### Community 45 - "67_plan.js"
Cohesion: 0.07
Nodes (86): B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test], B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test], B-092 Version anglaise : des petits textes restaient en français [corrigé v9.3.0] [test], B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test], B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test], D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2], D-v7.7 planificateur [décision], F-planificateur Planificateur [fait v7.7.0] (+78 more)

### Community 46 - "Deuxième cerveau du projet Carnet"
Cohesion: 0.29
Nodes (6): Deuxième cerveau du projet Carnet, Fichiers du niveau 2, Les 4 niveaux, Mise à jour, Règles d'écriture, Étiquettes de provenance (sur chaque entrée)

### Community 47 - "exIdAlign"
Cohesion: 0.29
Nodes (9): B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test], D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision], loadExtra(), v6Load(), exIdAlign(), exIdSync(), isObj(), newId() (+1 more)

### Community 48 - "route"
Cohesion: 0.14
Nodes (18): B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test], B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test], B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test], B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test], B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test], checkUpd(), goTo(), countUp() (+10 more)

### Community 49 - "saveTests"
Cohesion: 0.25
Nodes (17): B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test], B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test], F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait v9.3.0], F-records Records automatiques et objectifs [fait], autoRecs(), boomMsg(), checkGoals(), goalCur() (+9 more)

### Community 50 - "home72"
Cohesion: 0.27
Nodes (12): D-v7.1 système saison × activité [décision], F-accueil Accueil immersif [fait v7.2.0], F-calendrier Calendrier mois et semaine [fait v7.1.0], v7.2.0 (27/11/2026) : PUBLIÉE, home72(), homeFam(), homePlace(), W72 (+4 more)

### Community 51 - "25_icon6.js"
Cohesion: 0.31
Nodes (12): applyIcon(), charOf(), iconDoc(), iconPng(), iconSvg(), iconTiles(), isDefIcon(), musLvl() (+4 more)

### Community 52 - "77_ana.js"
Cohesion: 0.13
Nodes (24): B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test], D-v7.9 répartition, plateaux, surcharge [décision], D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision], F-outils Outils rangés et glossaire [fait v8.6.0], F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0], v8.6.0 (29/11/2026) : audit correctif, phase 2 (simplification), plSets(), anBody() (+16 more)

### Community 53 - "v6Init"
Cohesion: 0.42
Nodes (8): v7.6.0 (28/11/2026) : PUBLIÉE (fondations : traductions sûres, messages plus courts, animation d'entrée, sauvegarde fiable), splash6(), splFin(), splHtml(), splKeep(), splTop(), tcSync(), v6Init()

### Community 57 - "seaNow"
Cohesion: 0.26
Nodes (12): D-v7.3 répétition au toucher, hip thrust, veste de saison [décision], F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0], F-repetition Toucher le perso : une répétition [fait v7.3.0], Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`), v7.1.0 (27/11/2026) : système central d'illustrations de saison, calendrier en scènes, mesures, carnet nutrition, v7.3.0 (27/11/2026) : PUBLIÉE (répétition au toucher, hip thrust, coupe, veste de saison, badges), seasonKind(), mascRep() (+4 more)

### Community 59 - "Carnet de séances : instructions pour Claude Code"
Cohesion: 0.20
Nodes (9): Après une modification importante, ou en fin de session, Au début de chaque conversation, Carnet de séances : instructions pour Claude Code, Cerveau central (connaissances générales, tous projets), Construire et tester, Deuxième cerveau (`dev/brain/`, mode d'emploi : `dev/brain/README.md`), Façon de travailler (détail : REQUIREMENTS.md), Projet (+1 more)

### Community 60 - "bkBoot"
Cohesion: 0.29
Nodes (10): B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test], bkBoot(), bkDb(), bkDel(), bkHist(), bkList(), bkNTxt(), bkPrune() (+2 more)

### Community 61 - "79_wod.js"
Cohesion: 0.28
Nodes (14): D-v8.2 fiches, remplacements, poids du corps, formats [décision], F-wod EMOM, AMRAP, For Time [fait v8.2.0], wodForm(), wodHtml(), WODK, wodN(), wodOf(), wodPanel() (+6 more)

### Community 62 - "Version d'essai 9.1 : fiche de test sur vrais téléphones"
Cohesion: 0.33
Nodes (5): Adresse et données, Parcours à faire (cocher ce qui marche, noter ce qui gêne), Testé par Claude avant l'essai (simulation, pas un vrai téléphone), Version d'essai 9.1 : fiche de test sur vrais téléphones, À noter pour chaque problème

### Community 63 - "Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction)"
Cohesion: 0.10
Nodes (20): Carnet v6 — plan de travail (source de vérité, à relire après chaque compaction), Décisions du propriétaire (26/11, 05h), Liste des Oui (59 + corrections), Lots / avancement, NON (ne pas faire) : V9 V10 A1 A6 R6 R7 R10 N2 N6 S1–S5 C2 M4 T3 T5 T6 T8 T9 P2 P7 P14 O1–O5 Z1 Z4 (+ tous les Peut-être), Notes techniques, v6.2.1 (26/11/2026) : correctif du démarrage animé, v7.0.0 (26/11/2026) : accueil minimaliste, univers de saison, module Nutrition (+12 more)

### Community 64 - "concurrent_futures"
Cohesion: 0.36
Nodes (4): ouvre(), poids(), repos(), temps()

### Community 66 - "État du projet"
Cohesion: 0.29
Nodes (6): En attente du propriétaire, Envisagé, jamais fait (non décidé), Historique des versions (résumé ; détail dans `dev/PLAN.md`), Prochaines étapes proposées, Reprise rapide, État du projet

### Community 68 - "bkRender"
Cohesion: 0.18
Nodes (15): B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test], packData(), errHtml(), bkAfterLoad(), bkAfterSave(), bkExport(), bkFile(), bkLs() (+7 more)

### Community 69 - "pieges.py"
Cohesion: 0.25
Nodes (9): complet(), lire(), main(), nom(), ouvre(), page(), piege(), pose() (+1 more)

### Community 70 - "61_seance9.js"
Cohesion: 0.07
Nodes (58): B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test], B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test], B-064 Dernier mot tapé perdu si l'appli est quittée aussitôt [corrigé v9.3.0] [test], D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0], F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0], F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0], F-reprise « Reprendre la dernière fois » [fait v8.6.0], F-seance9 Séance après coup, tableau de séries [fait v9.0.0] (+50 more)

### Community 73 - "css_mort.py"
Cohesion: 0.33
Nodes (6): anime(), coupe(), noms(), traite(), utile(), vivant()

### Community 74 - "snack"
Cohesion: 0.11
Nodes (35): B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test], B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test], B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test], B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test], F-defis Défis personnalisés [fait v8.3.0], F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0], actSheet(), addExercise() (+27 more)

### Community 77 - "60_voixmots.mjs"
Cohesion: 0.40
Nodes (4): VX_CAT, VX_LINK, VX_QUAL, VX_STOP

### Community 78 - "renderHome"
Cohesion: 0.23
Nodes (16): B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test], noRestRun(), skNext(), hcard(), icBox(), renderHome(), chalCard(), chalLab() (+8 more)

### Community 79 - "moteur"
Cohesion: 0.60
Nodes (4): moteur(), dit(), recu(), fini()

### Community 86 - "toast"
Cohesion: 0.36
Nodes (10): B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test], toast(), bkFromText(), bkParse(), bkPick(), ckAsk(), ckIsEnc(), importCode() (+2 more)

### Community 87 - "afterAdd"
Cohesion: 0.23
Nodes (14): confetti(), reward(), showHello(), sWin(), emo(), v6Saved(), afterAdd(), helloPick() (+6 more)

### Community 88 - "app.js"
Cohesion: 0.08
Nodes (50): B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test], B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0], F-voix Voix du minuteur [fait v7.2.0], v9.2.1 (23/12/2026) : tour complet de l'appli, séance dictée, test max corrigé ; publiée sur demande du propriétaire (« une fois tout ça de fait oui publie la 9.2.1 »), addLink(), advHtml(), audioOn(), calStep() (+42 more)

### Community 89 - "74_install.js"
Cohesion: 0.06
Nodes (57): B-104 Fiche fermée en touchant à côté : ce qui était tapé disparaissait sans un mot [corrigé v9.3.0] [test], B-112 iPhone, appli pas installée : l'effacement possible par Safari n'était pas dit, et l'appli installée repartait de zéro [corrigé v9.3.0] [test], B-113 Une feuille ouverte depuis une autre s'affichait au milieu ou tout en bas, titre caché [corrigé v9.3.0] [test], D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision], Carnet de notes (v7.2, `src/js/64_notes.js`), F-installation Installation, partage, iPhone et Android [fait v7.4.0], F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0], Fonctionnalités (+49 more)

### Community 90 - "rmOn"
Cohesion: 0.17
Nodes (14): v6.3.0 (26/11/2026) : persos « Athlète » et look moins enfantin, ambDpr(), ambOn(), ambSync(), rmOn(), rmSync(), seasonStep(), seasonSync() (+6 more)

### Community 96 - "71_jacket7.js"
Cohesion: 0.44
Nodes (11): JK_FN, JK_SR, JK_XY, jkAutumn(), jkBase(), jkM(), jkP(), jkS() (+3 more)

### Community 97 - "70_stats6.js"
Cohesion: 0.14
Nodes (16): B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test], badgeList(), bilanData(), ctxSnap(), favList(), recEv(), mascState(), recs() (+8 more)

### Community 98 - "v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)"
Cohesion: 0.39
Nodes (8): B-v8.5-1 Stats : deux cadres vides (capture du propriétaire) [corrigé v8.5.0] [test], F-stats Stats [fait, robuste v8.5.0], v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes), pageErr(), perfHas(), progList(), statSafe(), errLog()

### Community 99 - "pieges.py"
Cohesion: 0.13
Nodes (5): Heure, Jour, casse(), chemins(), lot()

### Community 103 - "robot.py"
Cohesion: 0.12
Nodes (7): seances(), contrastes(), Garde, graine(), lance(), parcours(), tailles()

### Community 105 - "perso.py"
Cohesion: 0.13
Nodes (8): bodies(), cross_file_calls(), func_hashes(), local_decl(), strip_js(), cherche(), reperes(), sorte()

## Knowledge Gaps
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Modules importants` connect `Modules importants` to `save`, `illScene`, `15_backup.js`, `openSheet`, `20_chars.js`, `85_share6.js`, `81_bilan.js`, `10_core6.js`, `59_mobile9.js`, `62_nutri.js`, `68_graph.mjs`, `bilData`, `61_voix.mjs`, `14_sur.mjs`, `dataFix`, `72_tests.mjs`, `64_notes.js`, `Construire, tester, vérifier`, `Décisions du propriétaire (à respecter)`, `89_crypt.mjs`, `70_prog.mjs`, `Inventaire par onglet`, `skTap`, `67_plan.js`, `exIdAlign`, `route`, `saveTests`, `home72`, `25_icon6.js`, `77_ana.js`, `seaNow`, `bkBoot`, `79_wod.js`, `bkRender`, `61_seance9.js`, `snack`, `renderHome`, `toast`, `afterAdd`, `app.js`, `74_install.js`, `70_stats6.js`, `v8.5.0 (29/11/2026) : audit correctif, phase 1 (corrections urgentes)`?**
  _High betweenness centrality (0.220) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Modules importants` (e.g. with `badgeList()` and `exOf()`) actually correct?**
  _`Modules importants` has 195 INFERRED edges - model-reasoned connections that need verification._
- **Should `Modules importants` be split into smaller, more focused modules?**
  _Cohesion score 0.13224489795918368 - nodes in this community are weakly interconnected._
- **Why does `Construire, tester, vérifier` connect `Construire, tester, vérifier` to `ouverture.py`, `openSheet`, `61_seance9.js`, `qualite.py`, `lisible.py`, `css_mort.py`, `67_plan.js`, `74_install.js`?**
  _High betweenness centrality (0.173) - this node is a cross-community bridge._
- **Are the 83 inferred relationships involving `ico()` (e.g. with `boomMsg()` and `showOnb()`) actually correct?**
  _`ico()` has 83 INFERRED edges - model-reasoned connections that need verification._
- **Should `save` be split into smaller, more focused modules?**
  _Cohesion score 0.055900621118012424 - nodes in this community are weakly interconnected._
- **Why does `trS()` connect `67_plan.js` to `Modules importants`, `save`, `15_backup.js`, `openSheet`, `85_share6.js`, `81_bilan.js`, `62_nutri.js`, `68_graph.mjs`, `bilData`, `61_voix.mjs`, `95_i18n.js`, `64_notes.js`, `Construire, tester, vérifier`, `89_crypt.mjs`, `70_prog.mjs`, `Inventaire par onglet`, `saveTests`, `home72`, `77_ana.js`, `v6Init`, `Carnet de séances : instructions pour Claude Code`, `79_wod.js`, `snack`, `app.js`, `74_install.js`?**
  _High betweenness centrality (0.167) - this node is a cross-community bridge._