# État du projet

> Source de vérité pour reprendre le travail. Mis à jour le 2026-12-28 (v9.5.0). Plus récent en haut. Étiquettes : voir `dev/brain/README.md`.

## Reprise rapide

- **À lire d'abord pour finir la 9.5.0 : `dev/brain/REPRISE-9-5.md`** (ce qui reste, dans l'ordre ; refus du contrôle du 2026-12-28) [code]
- **Version 9.5.0 : contrôle complet en cours le 2026-12-28, PAS ENCORE publiée** ; en ligne : 9.3.0 (interface refaite sur tous les écrans, flash blanc à l'ouverture corrigé, 32 badges et leur animation ; demande du propriétaire : « publie d'abord tout ce qu'il y avait à faire avant mes prompts sur la nouvelle idée de DA »), https://ardedi-pixel.github.io/Carnet/ [fait v9.5.0] ; D-2026-12-28-publie-95, D-2026-12-27-badges-94, B-116 ; vérification en ligne : voir « Dernières tâches ». Simulée dans Chromium et WebKit, jamais essayée sur un vrai téléphone ni dans Safari
- **Identité « manga seinen » : en pause** depuis le 2026-12-28 (« Pour l'instant, on met en pause le projet truc animé, là finalement j'aime pas mon appli comme elle est ») ; rien n'en est publié, ne rien reprendre sans nouvelle demande ; ses images ne vont ni dans le dépôt ni sur le site (D-2026-12-28-seinen) [demande]
- Version précédente : **9.3.0** sur `main` le 2026-12-27 (Progrès refait et ouvert sur Stats, test max au toucher, ouverture sans écran blanc, audit complet, contrôle qualité, essai 9.1 retiré ; demande du propriétaire : « effectue tout ce que tu as dit dans Encore conseiller et ensuite publie »), https://ardedi-pixel.github.io/Carnet/ [fait v9.3.0] ; D-2026-12-23-progres-93, D-2026-12-25-ouverture-93, D-2026-12-27-publie-93 ; vérification en ligne : voir « Dernières tâches ». Simulée dans Chromium et WebKit, jamais essayée sur un vrai téléphone ni dans Safari [obsolète depuis v9.5.0]
- **Version 9.4.0 prête sur la branche de travail, pas publiée** : 32 badges en pin's, animation « Épinglé sur ta veste », look selon le thème et la saison (D-2026-12-27-badges-94, F-badges, `dev/PLAN.md` v9.4.0) [fait, non publié] [obsolète depuis v9.5.0 : publiée avec elle]
- Pour la prochaine version : `python3 dev/tools/qualite.py` doit dire TERMINÉ ; publier seulement après un « oui » du propriétaire, étapes dans ARCHITECTURE.md, « Publier », puis `python3 dev/tools/qualite.py en-ligne`
- Version précédente : **9.2.1** sur `main` le 2026-12-23 (tour complet de l'appli, séance dictée, test max corrigé ; demande du propriétaire : « une fois tout ça de fait oui publie la 9.2.1 »), https://ardedi-pixel.github.io/Carnet/ [fait v9.2.1] ; vérification en ligne : voir « Dernières tâches ». Pas testée sur vrais téléphones ni Safari [obsolète depuis 9.3.0]
- Version précédente : **9.2.0** sur `main` le 2026-12-19 (EMOM qui s'arrête seul, formats Séries / EMOM / Pyramide / Test de max, records séparés, colonnes vides ; demande du propriétaire : « Modifie ça et poste le direct »), https://ardedi-pixel.github.io/Carnet/ [fait v9.2.0] ; vérification en ligne : voir « Dernières tâches ». Pas testée sur vrais téléphones ni Safari [obsolète depuis 9.2.1]
- Version précédente : **9.1.0** sur `main` le 2026-12-13 (mobile, éditeur fiable, français et anglais seulement ; demande du propriétaire : « publie tout »), https://ardedi-pixel.github.io/Carnet/ [fait v9.1.0] ; vérification en ligne : voir « Dernières tâches ». Pas testée sur vrais téléphones ni Safari avant publication (choix du propriétaire) [obsolète depuis 9.2.0]
- Version d'essai : https://ardedi-pixel.github.io/Carnet/essai/ « 9.1.0-essai.2 », gardée en ligne, données séparées [fait v9.1.0-essai.2] [obsolète depuis v9.3.0 : essai retiré, une page de fin rend les séances notées, D-2026-12-27-publie-93 ; sa suppression des données effaçait aussi la vraie appli, B-048]
- **Version 9.1 en essai** (mobile, éditeur fiable) : https://ardedi-pixel.github.io/Carnet/essai/ « 9.1.0-essai.2 », données séparées, bandeau « ESSAI » ; l'appli normale reste en 9.0.0. Publication pour tous seulement après les retours du propriétaire sur vrais téléphones (D-2026-12-13-essai-91, fiche `ESSAI-9-1.md`, notes `dev/PLAN.md` v9.1.0) [fait v9.1.0-essai.1] [obsolète depuis 9.1.0]
- Version précédente : 9.0.0 (commit 00a8730, refonte « simplification extrême ») [obsolète depuis 9.1.0]
- Version précédente : 8.8.3 (commit 31e3f9a, programme modifié pris en compte partout, B-007) [obsolète depuis 9.0.0]
- Version précédente : 8.8.2 (commit a40e0bd, séances du programme au choix n'importe quel jour, formulaire dans l'ordre d'avant la v8.1) [obsolète depuis 8.8.3]
- Version précédente : 8.8.1 (commit 163e063, correctif B-001) [obsolète depuis 8.8.2]
- Version précédente : 8.8.0 (commit 9080e96) [obsolète depuis 8.8.1]
- Branche de travail de Claude : `claude/determined-hawking-qaqngc`. `main` n'a pas bougé depuis 8.8.0 [code]
- Chantier « audit correctif » (phases 8.5 à 8.8) : **terminé** [fait v8.8.0]
- Travail sur la branche de travail (commit autorisé le 2026-11-30) : deuxième cerveau, graphe curé « Séances », correction de B-001, retrait de « needPlace », tests réparés [fait, non publié sur `main`]
- Cerveau central personnel : dépôt privé `ardedi-pixel/cerveau` poussé le 2026-12-05 (commits 2c769d5, d0fe0ed, db83e06), vue https://claude.ai/artifact/DLpYMjH9HeKby9JZzCSAS1 (carte des idées) [fait]
- Bugs ouverts : aucun connu (B-001, B-002, B-006 corrigés le 2026-11-30, B-003 était un faux défaut) : voir `BUGS.md`
- Tests : `t16.py` 738/738 le 2026-11-30 (dont sections AC et AD, iPhone et Android) [test] [obsolète depuis 9.0.0 : voir la ligne v9.0.0 de `dev/PLAN.md`]
- Refonte 9.0 : cahier `REFONTE-9.md`, décision D-2026-12-13-refonte-9, bugs B-008 à B-011, modules `61_seance9.js`, `62_nutri9.js`, `70_stats9.js`, `85_v90.css` [code] [obsolète depuis v9.3.0 : `70_stats9.js` remplacé par `70_prog.mjs`]
- Scripts de vérification de la refonte (migration réelle 8.8.3 → 9.0, deux comptes, captures, avant/après) : dans le dossier temporaire de la session, non gardés ; la méthode est décrite dans `dev/PLAN.md` v9.0.0 [hypothèse : à recréer si besoin]
- Prochaine tâche proposée : sécuriser l'accès GitHub au dépôt `cerveau` (« Only select repositories »), puis pousser le cerveau central et reprendre son développement [obsolète depuis le 2026-12-05]
- Projet JARVIS (assistant personnel, hors de Carnet) : audit, architecture et console 3D v0 dans le dépôt `cerveau` (`jarvis/`), console https://claude.ai/artifact/Kfeec3AQkX8v1T7mTSdKMS [fait, non poussé tant que le propriétaire n'a pas dit oui]
- Analyse concurrente CoachOS : `CONCURRENCE.md`, 5 recommandations [envisagé], rien appliqué à Carnet

## Dernières tâches (plus récentes d'abord)

1. **2026-12-28 : v9.5.0, interface refaite, flash blanc corrigé, badges, publication** (demandes du propriétaire : « retravaille l'entièreté de l'appli sur ces deux trucs-là », « [les] deux petits flashs blancs […] est revenu. Corrige. », « publie d'abord tout ce qu'il y avait à faire avant ») [test] [fait v9.5.0]
   - Interface : mêmes règles sur tous les écrans, liste dans D-2026-12-28-publie-95 et `dev/PLAN.md` v9.5.0 ; rien de supprimé (285 sortes d'actions et 925 fonctions comparées à la 9.4) [code]
   - Ouverture : écran d'ouverture en tête de page, B-116 ; bugs B-117 à B-119 trouvés en relisant, corrigés avant publication [code]
   - Contrôle complet : en cours au moment de ce commit, résultat à noter ici [test]
   - Publiée sur `main` : pas encore, seulement si le contrôle dit TERMINÉ
1. **2026-12-27 : v9.4.0, 32 badges et leur animation** (demandes du propriétaire : « créer plus de badges. Et quand on en débloque une animation plus cool visuellement », puis « les badges changent un peu de gueule en fonction de la saison ou du thème ») [test] [fait v9.5.0]
   - Modules `71_pins.mjs` (dessins) et `72_badges.mjs` (liste, page, annonces), styles `91_v94.css`, réglage « Animation des badges » (`S.bdAn`) [code]
   - Nouveau contrôle `dev/tools/badges.py`, 197 vérifications, branché dans `qualite.py` (21 contrôles) ; `epreuve.py badges` : 8 versions abîmées, toutes refusées [test]
   - Trouvés et corrigés en vérifiant : « Annuler » caché par l'écran du badge, veste pas à jour après un test max, contraste en Aurore [test]
   - Contrôle complet : en cours au moment de ce commit, résultat à noter ici ; ne pas publier avant TERMINÉ [obsolète depuis v9.5.0 : 18 contrôles sur 21, les 3 refus corrigés dans la 9.5]
1. **2026-12-27 : v9.3.0, Progrès refait, ouverture sans écran blanc, audit complet, contrôle qualité** (demandes du propriétaire : « corrige la lisibilité, l'efficacité des graphiques et la pertinence », « Sois autonome, critique et exigeant », puis « Régle aussi le problème que quand j'ouvre ou mes amis ouvrent l'appli, avant l'animation de traction ya une seconde où y'a des flash ») [test] [fait v9.3.0]
   - Test max du mois au toucher, sans clavier (F-testmax93) ; Progrès : Stats, Records, fiche d'exercice, un seul moteur de graphiques (F-progres93) [code]
   - Ouverture : écran noir complet dès la première image, copie du téléphone d'abord (`sw.js`), code après la première image (F-ouverture93, B-073) [code]
   - Bugs corrigés : B-024 à B-115 (`BUGS.md`) ; sûreté des données (F-surete93) ; code mort et styles inutiles retirés ; page à télécharger 7 % plus légère (`dev/build.py` : commentaires gardés dans les sources seulement) [code]
   - Les quatre points « encore conseillé », demandés le 2026-12-27 avant de publier (D-2026-12-27-publie-93) : Progrès s'ouvre sur Stats ; version d'essai 9.1 retirée du site (page de fin, `dev/tools/essai.py fin`) ; prénom, métier, ville et proches du propriétaire retirés du dépôt public (`dev/tools/perso.py` les refuse) ; publication avant le 1er janvier [code]
   - Contrôle qualité : `dev/tools/qualite.py`, 20 contrôles, dont `webkit` depuis le 2026-12-26 (la famille de moteur de Safari, sous Linux : écrans, textes, gestes essentiels et chaque bouton) ; `dev/tools/epreuve.py` prouve qu'il refuse des versions cassées exprès (R-qualite) ; trois tests fragiles réparés le 2026-12-26 (date de Londres entre minuit et 1 h, appli regardée avant d'être prête), et un fichier inattendu à la racine est maintenant refusé [code]
   - Contrôle complet du 2026-12-27 sur la version exacte (avec les quatre points « encore conseillé ») : 20 contrôles sur 20, TERMINÉ (1 h 30, dont WebKit refait après une fausse alerte : phrase d'accueil tirée au hasard, `webkit.py` compare maintenant toujours la même ; téléphone avec l'ancien essai installé : page de fin et séances gardées, 6 vérifications sur 6) [test]
   - Tests, mesures et limites : `dev/PLAN.md` v9.3.0 [test]. Simulé dans Chromium et WebKit, ni Safari ni vrai téléphone
   - Publiée sur `main` (commit 42a7480) le 2026-12-27 ; `python3 dev/tools/qualite.py en-ligne` à 13 h 46, heure de Paris : 85 fichiers identiques à ceux du dépôt, la version 9.3.0 démarre, anciens fichiers de l'essai, `CLAUDE.md` et `dev/` plus servis (404) [test] ; site ouvert comme un visiteur : séances lues, Progrès sur Stats, aucune requête extérieure, ouverture sans réseau, ancienne adresse de l'essai qui mène à l'appli, 7 sur 7 [test]
1. **2026-12-23 : v9.2.1 publiée, séance dictée et test max** (demande du propriétaire : « oui publie la 9.2.1 ») [fait v9.2.1]
   - « Dicter » dans le formulaire (F-voix921, D-2026-12-23-voix-921), test max (B-022), bandeau (B-023) [code]
   - Tests : `dev/PLAN.md` v9.2.1 ; poussé sur `main` (commit fd185d8). Vérification en ligne (2026-12-23) : `version.json` 9.2.1, `index.html` identique à celui du dépôt, `sw.js` cache `carnet-v9-2-1`, essai toujours `9.1.0-essai.2` [test]. Pas de test sur vrais téléphones ni Safari
1. **2026-12-23 : v9.2.1, tour complet de l'appli** (demande du propriétaire : « refais un tour de l'appli voir si il n'y a pas des choses à améliorer/optimiser ») [test] [fait v9.2.1]
   - Bugs corrigés : B-018 (changement de jour), B-019 (réseau muet), B-020 (EMOM et pyramide hors objectifs, défis, bilans, image partagée), B-021 (record d'une séance supprimée) ; finitions visuelles dans `88_v921.css` [code]
   - Mesuré, rien à faire : démarrage, ouverture des écrans, mémoire (chiffres dans `dev/PLAN.md` v9.2.1) [test]
   - Tests : `dev/t16_par.py` (nouveau : `t16.py` en parties simultanées, environ 3 min au lieu de 12) ; `dev/tools/mobile92/tour921.py` (nouveau) ; le contrôle R4 avait vieilli (séances de `seed.json` hors des 4 semaines affichées, échec identique sur la 9.2.0), données de test corrigées [test]
   - Proposé au propriétaire, rien de codé : EMOM et pyramide au même endroit du formulaire (3 aujourd'hui) ; séance en une phrase écrite ou dictée (« dips 4x12 10 kg, tractions 8 8 7 ») [envisagé]
1. **2026-12-19 : v9.2.0, EMOM, pyramide, records séparés, saisie allégée** (demande du propriétaire : « Modifie ça et poste le direct ») [fait v9.2.0]
   - EMOM : arrêt tout seul, « Bien joué ! » et total, « N rép. faites sur T » à chaque intervalle, total ajustable, champ « Exercice », « Noter dans la séance » (`tmFin`, `finSum6`, `tmAdj`, `s9FromTimer`) [code]
   - Formats d'exercice et records : `perf[x].fm` ; EMOM et pyramide hors records (`noMax`) ; « C'était un EMOM ou une pyramide ? » corrige un record (`s9RecFix`) ; F-formats92, D-2026-12-19-saisie-92, B-015 à B-017 [code]
   - Saisie : colonnes vides, « + Série » recopie, touche OK du clavier, bouton flottant retiré ; exercice ajouté par « Modifier la liste » cochable tout de suite [code]
   - Tests : ligne « Tests » de `dev/PLAN.md` v9.2.0 (t16, `dev/tools/mobile92/`, captures 4 saisons + Nuit + Minimal) [test]. Les 81 dips déjà enregistrés par le propriétaire : il ouvre la séance, Dips, « Séries » → EMOM, Enregistrer (ou « C'était un EMOM ? » sur l'écran du record) [hypothèse : sa séance est bien notée en série dans ses données]
   - Poussé sur `main` (commit 937f8f2). Vérification en ligne (2026-12-19) : `version.json` 9.2.0, `index.html` `APP_V='9.2.0'` et `APP6='9.2.0'`, `sw.js` cache `carnet-v9-2-0` ; essai toujours `9.1.0-essai.2` ; ouverture dans Chromium (iPhone 13 simulé, français et anglais) : fonctions 9.2 présentes, styles `87_v92.css` chargés, bouton flottant absent, 0 erreur, 0 réponse 4xx [test]. Pas de test sur vrais téléphones ni Safari
1. **2026-12-13 : v9.1.0 publiée pour tous** (demande du propriétaire : « publie tout ») [fait v9.1.0]
   - Version aux 4 endroits ; `sw.js` n'efface plus que les anciens `carnet-v…` (contrôlé dans Chromium : `carnet-v9-0-0` et `carnet-v8-8-3` effacés, `carnet-ics` et caches de l'essai gardés) ; `dev/tools/essai.py` suit ce filtre [test]
   - `dev/t16.py` sur la version 9.1.0 : **745/745**, ERRORS [] ; `i18n_static.py` total 0 [test]
   - Pas de test sur vrais téléphones ni Safari : choix du propriétaire (« publie tout »)
   - Poussé sur `main` (commit 854ea68). Vérification en ligne (2026-12-13) : `version.json` 9.1.0, `index.html` `APP_V='9.1.0'` et `APP6='9.1.0'`, `sw.js` cache `carnet-v9-1-0` ; essai toujours `9.1.0-essai.2` ; ouverture dans Chromium (iPhone 13 simulé, français et anglais) : titre juste, pas de bandeau d'essai, service worker à la racine, 0 erreur, 0 fichier manquant, pas de débordement [test]
1. **2026-12-13 : v9.1 en essai, optimisation mobile et fiabilité** (demande du propriétaire : « Complément majeur au prompt master », ordre de priorité respecté ; réponses : « Version d'essai (Recommandé) », Face ID « Étude seulement (Recommandé) ») [fait v9.1.0-essai.1]
   - Déplacer au doigt (formulaire et éditeur), clavier décimal à virgule, éditeur sans saut, brouillon de programme, « Avant d'enregistrer », double enregistrement bloqué, séance relue après l'écriture, Progrès au toucher, cibles de 44 px ; détail : `dev/PLAN.md` v9.1.0, `FEATURES.md` (F-mobile9), bugs B-012 à B-014.
   - Tests : ligne « Tests » de `dev/PLAN.md` v9.1.0 [test]. Scripts gardés dans `dev/tools/mobile91/` (toucher simulé `p1.py`, `audit.py`, `en91.py`, `caps91.py`, `essai_chk.py`) [code].
   - Version d'essai générée par `dev/tools/essai.py` ; seul le dossier `essai/` est poussé sur `main`.
   - En ligne (commit 8fef4a2 sur `main`, 2026-12-13) : `essai/version.json` renvoie 9.1.0-essai.1, `version.json` de la racine toujours 9.0.0 ; essai ouvert en ligne dans Chromium (profil iPhone 15) : titre « ESSAI · Carnet de séances », bandeau visible, clés `carnet-essai-*`, service worker limité à `/essai/`, 0 erreur, 0 fichier manquant [test]. Branche de travail : commit 4729776.
   - Essai 2 (néerlandais retiré de Réglages > Langue, décision du propriétaire « que francais et anglais ») : commit 3bb6a8e sur `main` ; en ligne `essai/version.json` = 9.1.0-essai.2, racine toujours 9.0.0 ; t16 745/745 [test].
1. **2026-12-13 : v9.0.0, refonte « simplification extrême »** (demande du propriétaire : « que tu publies la mise à jour de production » ; réponses : français + anglais, retirer le mode direct et garder le minuteur, tout en une fois) [fait v9.0.0]
   - Séance notée après coup (tableau de séries, préremplissage, « Partir de », brouillon), nutrition kcal + protéines en texte libre, Progrès à 3 cartes, mode direct et néerlandais retirés ; détail : `dev/PLAN.md` v9.0.0, `FEATURES.md` (F-seance9, F-nutrition9, F-progres9).
   - Bugs corrigés : B-008 (effort RPE / RIR perdu en 8.8.3), B-009, B-010, B-011.
   - Tests : voir la ligne « Tests » de `dev/PLAN.md` v9.0.0 [test].
   - Publiée : commit b32ba08 poussé sur `main` le 2026-12-13 à 03 h 37 (UTC) ; en ligne à 03 h 38 : `version.json` renvoie 9.0.0, `APP_V` et `APP6` 9.0.0, cache `carnet-v9-0-0` [test]. [obsolète depuis v9.3.0 : `APP6` n'existe plus, la version est à un seul endroit, `APP_V`]
   - Mise à jour d'un vrai appareil vérifiée (navigateur Chromium, profil gardé entre deux ouvertures, vraie 8.8.3 en ligne avant la publication avec 30 séances, une séance en direct en cours et le néerlandais) : à la réouverture, 9.0.0 chargée, 30 séances gardées, anglais, séance en cours reprise en brouillon (« Resume my entry »), cache hors ligne 9.0.0 : 4/4 [test]. Pas testé sur un vrai iPhone ni un vrai Android.
1. **2026-12-05 : analyse CoachOS (« TNF Coaching App »)** : page lue en entier, comparaison avec Carnet, 5 recommandations (démarrage guidé sans coach, bilan de fin de séance, consignes techniques, feuille de route, autorégulation proposée) dans `CONCURRENCE.md` ; aucune modification de l'application [envisagé]
1. **2026-12-05 : projet JARVIS (dépôt `cerveau`, pas Carnet)** : 7 captures d'inspiration ajoutées comme fiches, audit, architecture, persona, console 3D publiée ; tests Playwright de la console à 1280, 390 et 720 px ; non testé : `sample`, voix et `db` réels dans claude.ai, vrais appareils [fait]
1. **2026-12-05 : cerveau central publié** : accès GitHub ouvert par le propriétaire (dépôts choisis), dépôt `cerveau` poussé, tests 15/15, nouvelle vue (carte des idées, recherche, lecture) publiée au même lien, README « Accéder au cerveau » [fait]
1. **2026-11-30 : v8.8.3 publiée** (accord du propriétaire : « Oui ») : B-007 corrigé (`plFresh`, `plPick`), test AD, `t16.py` 738/738 ; `version.json` en ligne renvoie 8.8.3 (vérifié) [fait v8.8.3]
1. **2026-11-30 : v8.8.2 publiée** (demande « PRIORITÉ ABSOLUE », publication autorisée « dès que les vérifications sont concluantes ») [fait v8.8.2]
   - Jours du programme = repères : bloc « Séance du programme » en haut du formulaire (A, B… avec leur jour habituel, « Séance libre ») ; A faite un jeudi = vraie date, séance prévue A la plus proche marquée faite, `d0` gardé, jours `dow` inchangés, pas de doublon (`plPick`, `plOnSave`). Voir DECISIONS.md, D-2026-11-30-jours-reperes.
   - Formulaire dans l'ordre d'avant la v8.1 : type de séance juste après le lieu, plus de « Détails » repliés en bas.
   - B-006 corrigé : une séance libre était rattachée à la séance prévue du jour dès qu'un exercice était commun.
   - Piège trouvé : l'identifiant `cProg` existait déjà (panneau Progrès des stats) ; conteneur nommé `cPlanPick`. [obsolète depuis v9.3.0 : le panneau `cProg` n'existe plus]
   - Tests : `t16.py` 726/726 ; captures 390 × 844 et 375 × 667, thèmes Nuit, Minimal, Craie [test].
1. **2026-11-30 : v8.8.1 publiée** (accord du propriétaire : « fais toutes ces étapes ») : B-001, branche de travail fusionnée dans `main` [fait v8.8.1]
   - En ligne : https://ardedi-pixel.github.io/Carnet/version.json renvoie 8.8.1 (vérifié) [test].
   - Cerveau central : dépôt privé `ardedi-pixel/cerveau` créé par le propriétaire, mais pas accessible à Claude (l'application GitHub de Claude ne l'a pas dans sa liste) : push impossible pour l'instant. Commits locaux 2c769d5, d0fe0ed ; sauvegarde vérifiée envoyée au propriétaire. Vue du cerveau : https://claude.ai/artifact/DLpYMjH9HeKby9JZzCSAS1 (privée).
2. **2026-11-30 : cerveau central personnel et ajout multimodal** [fait, non publié]
   - Demande du propriétaire (voir REQUIREMENTS.md, R-cerveau-central) : mémoire globale indépendante des projets, ajout de vidéos, liens, images, documents ; Watch, Graphify, Caveman ensemble.
   - Fait : dépôt séparé `cerveau` (fiches Markdown + sources originales + index + graphe), outil `cerveau.py` (add, note, finish, find, show, related, remove, check, build, backup, restore, test : 15/15), consignes `AGENTS.md` pour tout assistant, commandes `/ajoute` et `/cherche`, hook `cerveau_intent.py` dans Carnet.
   - Ressources réelles ajoutées : conférence TED de Tim Urban (transcription datée), documentation Claude Code sur la mémoire, matrice urgent / important (schéma), étiquette nutritionnelle FDA (image avec texte) ; doublon et lien Instagram correctement refusés.
   - Limites vérifiées : YouTube refuse les serveurs cloud (contournement interdit) ; Instagram exige une connexion ; Wikimedia limite le débit (nouvel essai automatique).
   - Tests réels en session neuve (`claude -p`) : autre projet (« salle de sport ») qui retrouve les connaissances du cerveau central avec horodatages et zones d'image, 5 tours, 0,24 $ ; continuité de Carnet sur le commit 4ff1ca5, 6 tours, 0,25 $ [test].
   - Page de démonstration : https://claude.ai/artifact/6ij3gH8BWapoYjZEspEeHc (privée).
3. **2026-11-30 : tests réparés, 701/701** [fait, non publié] [test] : T2 (B-005) et bilans (B-004) dépendaient du jour de la semaine ; vérifié aussi sur le code d'origine.
4. **2026-11-30 : B-001 corrigé avec le deuxième cerveau** [fait, non publié] [test]
   - `plMoveTo` refuse d'échanger une séance manquée avec une séance prévue (message traduit EN / NL) ; option « prochain jour libre » écartée car contraire à D-v7.7, trouvée par `brain.py find` / `graphify section`.
   - « needPlace » retirée (B-002, aucun appelant confirmé par le graphe) ; B-003 (`effLab`) était un faux défaut : rétablie, et `brain.py check` détecte désormais un « code mort » qui a des appelants.
   - Test AB ajouté à `dev/t16.py` ; graphe curé `dev/graph/` mis à jour (142 nœuds).
5. **2026-11-29 : deuxième cerveau** [fait, non publié]
   - Demande du propriétaire : mémoire à 4 niveaux, Graphify, Caveman, hooks, mise à jour automatique, test de continuité dans une deuxième conversation (voir REQUIREMENTS.md, R-cerveau).
   - Fait : `CLAUDE.md` allégé (39,7 Ko → index court), mémoire détaillée `dev/brain/` (contenu d'origine conservé mot pour mot, contrôlé), graphe Graphify `graphify-out/`, outil `dev/brain/tools/brain.py`, hooks `.claude/settings.json` (démarrage, fin de tour, Graphify), commandes `/cerveau`, `/cerveau-maj`, `/reprise`.
   - Constat : le Caveman installé (plugin 1.3.2) est une consigne de style seulement : pas de moteur, pas de proxy, pas de statistiques, pas de récupération des originaux [code].
   - Mesures réelles (sessions neuves, Opus 5.5) : contexte de départ 21 179 → 6 430 tokens ; 3 questions types 446 454 → 324 586 tokens d'entrée, 1,08 $ → 0,60 $ ; Caveman : sortie 4 594 → 2 799 tokens sur une question ouverte ; une `/cerveau-maj` à froid dans une session neuve : 1,06 $ (47 tours), puis 0,86 $ (40 tours) une fois ciblée par `brain.py changes` [test].
   - Test de continuité dans une session indépendante (`claude -p`, copie neuve, message du propriétaire) : réussi [test]. Scénarios `brain.py test` : 10/10 [test].
6. **2026-11-29 : graphe curé « Séances »** (`dev/graph/index.html`) [fait, non publié]
   - 143 nœuds décrits à la lecture du code (formulaire, planificateur, mode séance, analyse, effort, saisie rapide), 301 liens.
   - 3 défauts signalés : B-001 (bug confirmé par un test), B-002 (code mort), B-003 (faux défaut, voir BUGS.md).
7. **2026-11-29 : plugins** : Caveman, context-keep et code-graph installés par le propriétaire depuis les cartes ; « ponytail », « omniroute » et un plugin « graphify » absents du catalogue ; le paquet Python Graphify (`graphifyy` 0.9.123) est utilisé directement [fait].
8. **2026-11-29 : v8.8.0 publiée** : effort RPE / RIR, propositions expliquées, « Ce qui a changé », rapport pour un coach, sauvegarde chiffrée, étude de synchronisation ; t16.py 699/699 [fait v8.8.0] [test]
9. **2026-11-29 : v8.7.0, v8.6.0, v8.5.0 publiées** (audit correctif, phases 1 à 3) [fait v8.7.0] : détail dans `dev/PLAN.md`.

## En attente du propriétaire

- ~~Choisir l'animation des badges~~ : animation A faite avec les 32 badges, publiée avec la 9.5.0 [obsolète depuis v9.5.0]
- ~~Accord pour publier la 9.4.0 sur `main`~~ : donné le 2026-12-28 avec celui de la 9.5.0 [obsolète depuis v9.5.0]
- Retours sur la 9.5 au téléphone : flash blanc à l'ouverture disparu ou non (sinon : enregistrement d'écran, et icône ajoutée une deuxième fois, B-116), ce qui a changé de place, animation des badges [demande en cours]
- ~~Accord pour publier la 9.3.0 sur `main`~~ : donné et fait le 2026-12-27 [obsolète depuis v9.3.0]
- Retours sur la 9.3 au téléphone : ~~ouverture sans flash blanc~~ (revenu le 2026-12-28, B-116), Progrès sur Stats, test max au toucher ; et la page de fin de l'essai si des séances y avaient été notées [demande en cours]
- Son avis sur la planche avant / après de Progrès (envoyée le 2026-12-23) et sur celle de l'ouverture (envoyée le 2026-12-25) ; planche finale envoyée le 2026-12-27 [demande en cours]
- ~~Accord pour publier la 9.2.1 sur `main`~~ : donné le 2026-12-23 [obsolète depuis v9.2.1]
- Essayer « Dicter » sur son iPhone (appli installée) : est-ce que le bouton « Parler » écoute, ou faut-il le micro du clavier ? [demande en cours]
- Choix : regrouper EMOM et pyramide à un seul endroit du formulaire [envisagé] ; ~~saisie d'une séance en une phrase~~ : fait [obsolète depuis v9.2.1]
- Corriger ses 81 dips déjà enregistrés (séance → Dips → « Séries » → EMOM → Enregistrer) et dire si le record revient bien à 25 [demande en cours]
- Retours sur la 9.2 au téléphone : colonnes vides, formats, fin de l'EMOM, clavier (touche OK) [demande en cours]
- ~~Accord pour commiter~~ : donné le 2026-11-30 pour la branche de travail (D-2026-11-30-commit) [obsolète depuis le 2026-11-30]
- ~~Donner à l'application GitHub de Claude l'accès au dépôt `cerveau`~~ fait le 2026-12-05 [obsolète depuis le 2026-12-05] (https://claude.ai/connect-github, ou github.com > Settings > Applications > Claude > Configure > Repository access), puis Claude pousse les commits locaux [demande en cours]
- Installer watch-video depuis la carte affichée (pas encore installé le 2026-11-30 à 11 h 20) [demande en cours]
- ~~Publier la correction de B-001 en 8.8.1~~ : fait [obsolète depuis 8.8.1]

- Choisir les recommandations de `CONCURRENCE.md` à faire (aucune n'est décidée) [demande en cours]
- Accord pour pousser le dépôt `cerveau` (JARVIS, 7 fiches) [demande en cours]
- ~~Tester la version d'essai sur de vrais téléphones et donner le feu vert pour publier la 9.1~~ : le propriétaire a demandé « publie tout » le 2026-12-13 sans test sur téléphone [obsolète depuis 9.1.0]
- Retours du propriétaire sur vrais téléphones (iPhone et Android) après la 9.1.0 : glisser au doigt, clavier à virgule, éditeur [demande en cours]
- ~~Confirmer : néerlandais → anglais~~ : le propriétaire veut seulement français et anglais, « rien de compliqué » ; anglais gardé pour un téléphone en néerlandais (D-2026-12-13-refonte-9) [obsolète depuis le 2026-12-13]
- Confirmer : dans le formulaire, tableau des séries juste après le jour et la séance du programme ; lieu, type, moment et durée ensuite (remplace en partie D-2026-11-30-jours-reperes) [demande en cours]
- Copies d'écran du manifeste (`screen-*.jpg`, aperçu d'installation Android) : montrent encore l'ancienne interface ; à refaire si le propriétaire le souhaite [envisagé] [obsolète depuis v9.3.0 : refaites]

## Prochaines étapes proposées

- ~~Après publication de la 9.3.0 : vérifier le site et que `CLAUDE.md` et `dev/` ne s'y ouvrent plus (B-036)~~ : fait le 2026-12-27 [obsolète depuis v9.3.0]
- Recommandé, pas fait (audit du 2026-12-23) : isoler peu à peu les anciens modules `.js` en `.mjs` ; trier environ 800 traductions anglaises qui ne servent peut-être plus ; dépôt public : `CLAUDE.md` et `dev/brain/` restent lisibles sur github.com, sans détail personnel, mais l'historique git d'avant la 9.3.0 en garde (dépôt privé : abonnement GitHub) [envisagé]
- Limites connues de la 9.3.0, sans gravité, pas corrigées (audit du 2026-12-27) [envisagé] :
  - carte du bilan du mois : « 0 min temps total » quand aucune durée n'est notée (`70_stats6.js`), alors que le bilan détaillé écrit « – » (vu sur le site le 2026-12-27) ;
  - deux fenêtres ouvertes : une séance supprimée dans l'une peut revenir si l'autre enregistre ensuite, un exercice renommé peut reprendre son ancien nom de la même façon, et deux enregistrements dans la même milliseconde peuvent encore en perdre un ;
  - fusionner une sauvegarde plus ancienne ramène ce qui a été supprimé depuis ; les sauvegardes d'avant la 8.7 n'ont pas d'identifiants d'exercices, reconnus alors par leur nom ;
  - un record baissé à la main dans une version d'avant est à corriger une fois de plus ; des moments de prise changés avant la 9.3 gardent un historique faux ; un nom déjà enregistré en français par une version d'avant reste en français pour quelqu'un qui utilise l'appli en anglais ;
  - code de transfert compressé illisible sur iOS 16.2 et 16.3 ; sur iPhone, un autocollant est sans doute partagé au lieu d'être copié [hypothèse] ;
  - détails : textes des épingles de badges entre 8 et 10 px, croix du bandeau de rappel à 36 px, tous les boutons « i » s'appellent « Aide » pour un lecteur d'écran, « -2 séances » avec un tiret court sur la carte du mois, échauffements pas signalés dans le texte d'une séance de l'historique.
0. Après les retours sur la version d'essai : corriger, régénérer l'essai (`python3 dev/tools/essai.py 2 9.1.0`), puis, au feu vert, publier la 9.1.0 pour tous (4 endroits de version ; `sw.js` de production : n'effacer que les caches `carnet-v…` pour garder ceux de l'essai) [demande]
1. ~~8.8.1 sur `main`~~ (fait) ; 8.8.2 publiée le 2026-11-30 [obsolète depuis 8.8.2]
4. Cerveau central : accès GitHub limité aux dépôts choisis, push des commits locaux, reprise du développement [demande]
2. ~~Corriger B-001~~ et ~~retirer le code mort~~ : faits le 2026-11-30 [obsolète depuis le 2026-11-30]
3. À chaque modification : `/cerveau-maj` puis, pour une version, `dev/PLAN.md` [décision]
6. Graphe curé « Séances » (`dev/graph/`) : ~~relire `app.js`, `60_form6.js`, `67_plan.js`, `87_effort.mjs`~~ (fait le 2026-12-23) ; décrire `61_seance9.js` et les nouveaux modules de Progrès en lisant le code [demande]
5. Retours du propriétaire et de ses testeurs sur la 9.0 (saisie après coup, phrase de nutrition, 3 cartes) ; ajuster sans réintroduire ce qui a été retiré [demande]

## Envisagé, jamais fait (non décidé)

- T7 « paysage / iPad deux colonnes (CSS) » : case non cochée depuis la v6 (`dev/PLAN.md` ligne 58) [envisagé] [hypothèse : toujours pas fait]
- V5 « écrans vides illustrés : calendrier, records, liens (emptyArt) — à brancher » (`dev/PLAN.md` ligne 59) [hypothèse : état à vérifier]
- Synchronisation entre appareils : étudiée en v8.8, piste 3 (stockage tiers chiffré, facultatif) si besoin ; rester sur le téléphone d'abord ; étude RGPD avant toute commercialisation (voir DECISIONS.md, D-v8.8) [envisagé]
- Stockage principal IndexedDB : à revoir au-delà d'environ 8000 séances ou avec des photos (v8.7) [envisagé]

## Historique des versions (résumé ; détail dans `dev/PLAN.md`)

- **v8.8.0** : audit correctif, phase 4 (effort RPE / RIR facultatif, propositions expliquées en mode séance, « Ce qui a changé » dans Stats, rapport pour un coach en PDF, sauvegarde chiffrée par mot de passe, étude de synchronisation) : fin du chantier « audit correctif ». **v8.7.0** : audit correctif, phase 3 (modules isolés `.mjs` et contrôle des collisions à la construction, identifiant permanent de chaque exercice `S.exid`, validation étendue, performance mesurée et optimisée : 3000 séances = 1,6 Mo, ouverture 1,1 s sur téléphone modeste). **v8.6.0** : audit correctif, phase 2 (Outils rangés, glossaire, Nutrition et Compléments facultatifs, messages sobres réglables, badges de progression seulement, mode séance avec repères, « Reprendre la dernière fois », notes liées aux exercices). **v8.5.0** : audit correctif, phase 1 (Stats robuste, assistant de séance retiré, accessibilité : zoom, contrastes, grand texte, graphiques décrits ; polices locales ; compétition retirée ; validation des données ; confidentialité et suppression complète). Chantier « audit correctif » en 4 phases (8.5 à 8.8, voir `dev/PLAN.md`). v8.4.0 (recherche globale, observations d'équilibre ; fin du chantier « évolution majeure ») ; v8.3.0 (bilans de la semaine et du mois avec rapport PDF, comparaison de deux périodes, défis personnalisés) ; v8.2.0 (bibliothèque d'exercices avec fiches et variantes, remplacements, lest et assistance par série, résultats EMOM / AMRAP / For Time) ; v8.1.0 (corrections : enregistrement avec beaucoup d'exercices, noms longs, monter / descendre fiables ; Skills sans XP ni médailles, avec prérequis et points techniques ; interface simplifiée : actions secondaires dans « ⋯ », détails repliés) ; v8.0.0 (journal de récupération : sommeil, énergie, fatigue, courbatures, motivation, stress, récupération de 1 à 5) ; v7.9.0 (répartition musculaire avec silhouette, plateaux prudents, propositions de surcharge progressive à valider) ; v7.8.0 (mode séance série par série avec repos automatique et reprise ; analyse par exercice : mesures, périodes, records, 1RM estimé) ; v7.7.0 (planificateur : programmes, séances prévues dans le calendrier, reporter, prévu / réalisé, détail par série) ; v7.6.0 (fondations : traductions sûres et vérifiées dans le code, néerlandais sans anglais, messages plus courts, animation d'entrée raccourcie, sauvegarde automatique avec historique, fichier, aperçu et fusion) ; chantier « évolution majeure » mené par étapes de v7.6.0 à v8.4.0 (voir `dev/PLAN.md`) ; v7.5.0 : compléments alimentaires (cycles ON/OFF automatiques, routine du jour, rappels, calendrier dédié, historique, stock, agenda du téléphone) ; v7.4.0 : plus de sélection de texte, iPhone et Android, tutoriel d'installation, partage par lien, traductions complètes, nouvelles mensurations, minuteur indépendant ; détails dans `dev/PLAN.md`. Accueil choisi par le propriétaire : piste C « Immersif » + widgets de la piste B (`43_home72.js`) ; la scène suit le lieu le plus fréquent (`homePlace()`, réglage `S.hscn`).
