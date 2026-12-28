# Bugs

> Ouverts d'abord, puis corrigés (plus récents en haut). Chaque bug : où (code entre accents graves), preuve, cause, correction. Étiquettes : voir `dev/brain/README.md`.

## Ouverts

_Aucun bug de l'appli ouvert connu au 2026-12-28 (v9.5.0)._

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-12-27 (v9.3.0, en ligne). » [obsolète depuis v9.5.0 : B-116, signalé le 2026-12-28]_

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-12-23 (v9.2.1). » [obsolète depuis v9.3.0]_

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-12-19 (v9.2.0). » [obsolète depuis v9.2.1]_

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-12-13 (v9.1.0-essai.1). » [obsolète depuis v9.2.0]_ 

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-12-13 (v9.0.0). » [obsolète depuis v9.1.0-essai.1]_

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-11-30. » [obsolète depuis v9.0.0]_


## Corrigés

> B-024 à B-115 : trouvés par l'audit des 2026-12-23 au 27 (B-073 signalé par le propriétaire), présents en 9.2.1, corrigés dans la 9.3.0.

> B-117 à B-119 : trouvés en relisant la 9.5 écran par écran avant de la publier (2026-12-28). B-120 : trouvé par le contrôle complet de la 9.5.

### B-120 « Effacer le ressenti » : l'ancien ressenti revenait avec « Reprendre ma saisie » [corrigé v9.5.0] [test]
- Où : formulaire de séance, 9.3.0 et avant. Le bouton est remplacé par son propre geste (`feel6r`, `60_form6.js`) : quand `61_seance9.js` regardait si le toucher venait de la feuille, il n'y était plus, et le brouillon gardait l'ancienne valeur. Visible seulement si l'appli se fermait juste après, sans autre toucher ; une séance enregistrée normalement n'a jamais été fausse.
- Correction : le brouillon écoute les touchers avant les autres (phase de capture), pour la séance comme pour un programme (`67_plan.js`) : vaut pour tout bouton qui se remplace lui-même.
- Trouvé par le robot dans WebKit. Tests : `surete.py` (86 vérifications), version abîmée dans `epreuve.py`.

### B-117 L'écran d'un badge recouvrait la question « C'était un EMOM ou une pyramide ? » [corrigé v9.5.0] [test]
- Jamais publié (9.4 seulement) : après une séance avec un record trop beau pour être une série, la question s'ouvre 60 ms après l'écran « Nouveau record » ; `bdgAfter` (`72_badges.mjs`) voyait l'écran libre entre les deux et posait le badge par-dessus. Et le résumé de la séance (`s9Sum`, `61_seance9.js`) annonçait encore le record que la réponse venait de corriger.
- Correction : l'écran doit être libre deux fois de suite avant le badge ; le résumé relit les records au moment de s'afficher.
- Tests : `badges.py` (201 vérifications, dont ce parcours), version abîmée `badges2` de `epreuve.py`, refusée.

### B-118 Petit écran (320 px) : la liste « Unité » dépassait de la fiche d'un complément [corrigé v9.5.0] [test]
- Fiche « Modifier le complément », ligne dose et unité : la liste gardait sa largeur naturelle et sortait de la feuille. `.nrow2` (`72_v74.css`) la laisse maintenant rétrécir. Vu avec la page et la feuille mesurées à 320 × 568.

### B-119 Anglais : « Reste 800 kcal » en français, « 0 session », « record beaten » [corrigé v9.5.0] [test]
- « Reste {0} kcal » manquait au dictionnaire ; zéro se met au pluriel en anglais (`EN0`, `95_i18n.js` ; `zPl`, `81_bilan.js`), pas en français ; « record battu » se dit « record broken ».

### B-116 Flash blanc à l'ouverture, encore, sur le vrai iPhone [corrigé v9.5.0] [test]
- Signalé par le propriétaire (2026-12-28, 9.3.0 sur son iPhone) : « le bug des deux images, enfin des deux petits flashs blancs là pendant une demi-seconde avant l'animation du loup pour l'ouverture de l'appli est revenu ». Suite de B-073, dont la correction était incomplète.
- Cause, lue dans le code public de WebKit : tant que la page n'a encore rien dessiné, l'iPhone montre son propre écran vide, blanc si le téléphone est en mode clair, noir en mode sombre (WKWebViewIOS.mm, scrollViewBackgroundColor). La page n'y peut rien : elle peut seulement dessiner plus tôt. D'où « revenu » : la durée est la même, mais il se voit de jour (mode clair) et pas le soir (mode sombre) [hypothèse pour le téléphone du propriétaire].
- Ce qui faisait durer ce vide dans l'appli : l'écran d'ouverture venait après 250 Ko de page, dont tous les styles ; deux polices étaient demandées avant lui ; et WebKit ne laisse passer la première image qu'une fois plus de 200 lettres ou une vraie image mises en page (LocalFrameView.cpp, checkAndDispatchDidReachVisuallyNonEmptyState), sinon il attend la page entière et ses polices. L'écran d'ouverture n'est fait que de tracés : essayé ici, un dessin de taille fixe compte dans WebKitGTK 2.52.6, mais pas dans le code le plus récent.
- Correction : écran d'ouverture, son style et son script en tête de page (`head.html`, dans les 16 premiers Ko), 240 points invisibles pour compter (`#vne`, retiré par `tail.html`), polices demandées juste après. Appli laissée ouverte et retrouvée le lendemain : `rideau()` (`99_boot6.js`) pose l'écran d'ouverture sur l'accueil d'hier avant de recharger (`dayTurn`).
- Mesuré dans WebKit sous Linux : première image à 117 ms au lieu de 150 à 167 ; processeur ralenti 4 fois, 500 à 517 ms au lieu de 617 à 650 (une page presque vide : 383 à 400, le reste est le démarrage du moteur). Page reçue seulement jusqu'à 24 Ko : la 9.3 et la 9.4 restent blanches, la 9.5 montre l'ouverture. Lendemain : ouverture affichée en 33 ms au lieu de 100.
- Android et ordinateur (Chrome) : trouvé en contrôlant la correction, une image noire sans titre passait avant l'écran d'ouverture, parce que Chrome dessinait une page à moitié lue. Le début de page lui demande d'attendre que l'ouverture soit complète (`<link rel="expect" href="#vu" blocking="render">`, ajouté par script pour Chrome seulement ; `#vu` est le script vide posé après l'écran d'ouverture).
- Reste possible, hors de portée de l'appli : le temps que l'iPhone lance le moteur, avant notre première image (défauts WebKit 311569 et 215479, toujours ouverts). L'image de lancement noire le couvre, mais iOS ne la lit qu'à l'ajout à l'écran d'accueil : une icône ajoutée avant la v6.3.0 (26/11/2026) n'en a pas [hypothèse]. Dans ce cas : exporter une sauvegarde, ajouter l'appli une deuxième fois à l'écran d'accueil, y importer la sauvegarde, vérifier, et seulement ensuite retirer l'ancienne icône (la retirer efface ses données).
- Demandé à nouveau le 2026-12-28 (9.3.0 toujours en ligne) : « quand j'ouvre l'appli, il y a des mini flash blancs pendant 1 seconde et ensuite l'animation de mon carnet ». Relu avant de publier : aucun rechargement au lancement, page et fond noirs du premier dessin à la fin de l'animation. Ajouté : l'écran d'ouverture déborde de 99 px tout autour, au cas où l'iPhone donne quelques instants une page plus courte que l'écran [hypothèse]. Raccourci pour sauter le réveil de la copie hors ligne (addRoutes) : pas dans Safari, même 26.5, rien à y gagner.
- Mesure cachée, pour ne plus deviner : dans Réglages, toucher la ligne « Carnet de séances · version … » tout en bas affiche « Ouverture : page reçue à … ms, première image à … ms » (`opnMs`, `90_settings6.js` ; chiffres du navigateur, rien n'est gardé ni envoyé). Demander ces deux chiffres au propriétaire s'il voit encore du blanc : seul temps réel d'un vrai iPhone ; ce qui vient avant (lancement du moteur) n'y est pas compté.
- À faire essayer s'il reste du blanc : iPhone en mode sombre, appli fermée puis rouverte ; plus de blanc = c'est l'écran vide de l'iPhone, que l'appli ne peut que raccourcir [hypothèse].
- Tests : contrôle `ouverture`, parties `tete` et `jour` ; `film_wk.py retenue` (début de page seul, dans WebKit) ; quatre versions abîmées de plus dans `epreuve.py` (`film`, `film2`, `attente`, `ouverture`). La 9.3.0 y est refusée. Jamais vérifié sur un vrai iPhone.

### B-024 Deux fenêtres ouvertes : une séance pouvait disparaître [corrigé v9.3.0] [test]
- Où : `save` (`app.js`), en 9.2.1 et avant. Onglet et appli installée ouverts ensemble (Android, ordinateur) : la dernière fenêtre à enregistrer effaçait ce que l'autre venait d'ajouter.
- Correction : `revJoin`, `revNew` (`14_sur.mjs`) : une marque change à chaque enregistrement ; si elle vient d'ailleurs, les deux versions sont réunies avant d'écrire (`bkMerge`). Test : `dev/tools/surete.py`.
- Deuxième cause, vue par le contrôle qualité le 2026-12-24 : en redevenant visible, une fenêtre enregistre toute seule (`maybeHello`, message « bon retour » ; `spTick`, rappels de compléments), et le navigateur lui donne ce que l'autre a écrit seulement un court instant après. Fenêtre bloquée pendant que l'autre note une séance : séance perdue 14 fois sur 14 en 9.2.1, 0 sur 15 maintenant. Correction : `reveil` (`14_sur.mjs`), rien n'est écrit tout seul pendant les 300 premières millisecondes (mesuré sur 19 écrans). Fenêtre gelée comme le fait Android en arrière-plan (simulé) : rien de perdu en 9.3.0, déjà avant `reveil`.
- Reste (mesuré le 2026-12-24) : deux fenêtres qui enregistrent à moins de 5 ms d'écart, l'une des deux séances se perd ; à 20 ms, rien ne se perd. Pas possible en usage normal : sur 19 écrans, l'autre fenêtre n'enregistre jamais toute seule quand la première note, corrige ou supprime. Un EMOM ou une pyramide qui se termine pendant qu'une fenêtre est bloquée écrit encore tout de suite à son réveil. Laissé tel quel pour ne pas compliquer le code.

### B-025 Données illisibles au démarrage : écrasées au premier enregistrement [corrigé v9.3.0] [test]
- Où : chargement dans `app.js`, en 9.2.1 et avant : l'appli repartait vide sans rien dire, puis écrivait par-dessus.
- Correction : `abimeKeep` met ces données de côté (`carnet-abime`), `abimeSheet` le dit et propose de les récupérer. Tests : `dev/tools/surete.py`, `dev/tools/hasard.py` (contrôle `abime`).

### B-026 Échauffements comptés comme de vraies séries [corrigé v9.3.0] [test]
- Où : `plSets` (`67_plan.js`) et ce qui l'utilise : meilleures séries, volume, séries par semaine, propositions. Un échauffement plus léger suffisait à faire disparaître une proposition.
- Correction : un échauffement ne compte nulle part, sauf si la personne n'a noté que ça. Test : `dev/tools/chiffres.py` (mêmes chiffres recalculés à part).

### B-027 Filtre oublié dans Progrès : il changeait aussi le reste de l'appli [corrigé v9.3.0] [test]
- Où : l'ancien `fS` (`app.js`, retiré) et `pfRows` (`69_perf.js`), en 9.2.1 : un filtre « Street » laissé dans Progrès s'appliquait aussi aux propositions, aux plateaux, aux défis, aux bilans et au rapport pour un coach.
- Correction : le filtre ne touche que la page Stats (`prL`, `prRows` dans `70_prog.mjs`).

### B-028 Décor animé sans fin : téléphone occupé au repos [corrigé v9.3.0] [test]
- Où : neige, vagues, « aujourd'hui » qui respire, personnage. Sans toucher l'écran, 98 % d'un cœur de processeur sur l'accueil en hiver, 103 % sur le calendrier, 51 % sur Stats (Chromium simulé).
- Correction : le décor s'arrête 12 s après l'ouverture d'un écran (`ambGo`, `10_core6.js`) ; ensuite plus rien ne tourne. Test : `dev/tools/vitesse.py` (15 s de repos).

### B-029 Calendrier : numéro du jour posé sur la tête du personnage [corrigé v9.3.0] [test]
- Cause : une ancienne règle (`.day>.n`, position relative) annulait le placement dans le coin. Règle retirée.

### B-030 Calendrier : la grille sautait d'un mois à l'autre [corrigé v9.3.0] [test]
- Cause : un mois au nom long passait sur deux lignes et poussait la grille. Correction : taille du titre selon l'écran, hauteur fixe en grand texte (`88_v921.css`, `90_v93.css`).

### B-031 Textes trop pâles et page visible à travers les feuilles [corrigé v9.3.0] [test]
- Où : titres crème sur doré dans le thème Or (contraste 1,3), petits textes bleus en Été, textes sur les collines en hiver, feuilles et barres translucides.
- Correction : couleurs du thème Or et de l'Été, cartes, feuilles et barres opaques. Test : `dev/tools/lisible.py` (contraste mesuré sur l'image, 12 thèmes).

### B-032 Textes coupés ou chevauchés sur petit écran et en anglais [corrigé v9.3.0] [test]
- Mesuré sur la 9.2.1 avec les contrôles d'aujourd'hui, à taille de texte normale : 4 écrans en anglais à 375 et 390 px (« Measurements » sous « Stats », « Your performances » coupé), 5 en français à 360 px (« Tes performances » coupé), 11 en français à 320 px.
- Correction : `fitHead` (`app.js`) compare les largeurs exactes (un demi-pixel de trop suffisait pour « … »), onglets et rangées de boutons qui passent à la ligne. Test : `dev/tools/lisible.py`.
- Suite (2026-12-26) : dans WebKit (la famille de moteur de Safari), le titre restait coupé (« Tes performan… », même en taille normale) : la première lettre, dessinée à part pour la majuscule (`::first-letter`), n'était pas mesurée. `fitHead` mesure maintenant la boîte entière, puis vérifie que le titre tient. Test : contrôle `webkit` (`dev/tools/webkit.py`), une version abîmée dans `epreuve.py`.

### B-033 Texte agrandi : mots coupés, libellés sous un bouton, onglets collés [corrigé v9.3.0] [test]
- Mesuré sur la 9.2.1 : 11 écrans à 375 px avec le texte à 150 %, 16 à 320 px à 125 % en anglais.
- Correction : règles `html.fs-l` de `90_v93.css`, classe posée par `grandTxt` (`10_core6.js`) selon la taille du texte et la largeur de l'écran. Tests : `dev/tools/lisible.py`, `dev/tools/robot.py` avec `--fsz`.

### B-034 Séances prévues pas annoncées par le lecteur d'écran [corrigé v9.3.0] [test]
- Où : cases du calendrier : le repère visuel existait, pas le texte. Correction : `plCellLab` (`67_plan.js`).

### B-035 Fausse promesse de thèmes à débloquer [corrigé v9.3.0] [test]
- « Les thèmes Or et Aurore se débloquent en récompense surprise » restait affiché alors que tout est ouvert depuis la v8.6. Texte et code retirés.

### B-036 Notes de projet servies comme des pages web [corrigé v9.3.0] [test]
- GitHub Pages servait aussi `CLAUDE.md`, `dev/` et `graphify-out/`. Correction : `_config.yml`. Le dépôt reste public : ces fichiers restent lisibles sur github.com. Test : contrôle `securite` ; en ligne, à vérifier après publication.

### B-037 Petits défauts d'affichage des minuteurs [corrigé v9.3.0] [test]
- Chiffres du minuteur qui sortaient du rond, bouton « + » de Pyramide hors de sa carte, « 0 set » au lieu de « 0 sets » en anglais. Trouvés par `dev/tools/robot.py` et à l'œil sur les captures.

### B-038 iPhone : l'écran zoomait en touchant certains champs [corrigé v9.3.0] [test]
- Où : 12 règles de champs à moins de 16 px (Compléments, dates du planificateur et de la comparaison, défi noté à la main, filtres d'exercices, objectifs de nutrition) : Safari agrandit alors la page.
- Correction : `font-size:max(16px,…)` partout. Test : `dev/tools/iphone.py` (style) et `dev/tools/robot.py` (champ mesuré à l'écran). Pas vérifié sur un vrai iPhone.

### B-039 iPhone : toucher le message du bas ne le fermait pas [corrigé v9.3.0] [test]
- Cause : Safari ignore un toucher sur un élément qui n'est ni un bouton ni en `cursor:pointer` ; `#snackT` était en `cursor:default`. Test : `dev/tools/robot.py --tel iphone`.

### B-040 Safari : le bas d'une fenêtre pouvait passer derrière la barre d'adresse [corrigé v9.3.0] [test]
- Où : `.box` et la liste d'exercices (`#s9pick`) mesuraient `92vh`, hauteur qui compte aussi la place cachée par la barre. Appli installée : pas concernée.
- Correction : `92dvh` (hauteur vraiment visible), `92vh` gardé avant pour un navigateur trop ancien. Test : `dev/tools/iphone.py` (style seulement : la barre de Safari ne se simule pas ici).

### B-041 Boutons noirs sur fond noir en thème Minimal [corrigé v9.3.0] [test]
- Où : « Mettre à jour » (nouvelle version), minuteur (« Fait », « Terminer le repos », anneau).
- Correction : `--lead-dk` et `--on-dk` (`applyAcc`, `10_core6.js`) : la couleur du thème éclaircie sur les fonds toujours sombres. Test : `dev/tools/lisible.py` (états rares).

### B-042 Textes trop pâles hors des écrans ordinaires [corrigé v9.3.0] [test]
- Où : indications dans les champs, états des compléments, séance manquée (« Non faite »), mini-minuteur, bouton « Exporter » du bandeau « stockage plein » en Été, avertissement de l'éditeur de programme (2,15:1), étiquettes de type d'une séance en blanc (Classique 2,2, EMOM 2,9, Explosivité 3,1, Contrôle 3,4, Pyramide 4,3), petites icônes et images à partager comprises.
- Correction : `--mute` et `--bad` ajustés à 4,5:1 sur chaque fond, plus d'`opacity` sur un texte ; `tyF` (`app.js`) donne la couleur du texte posé sur chaque couleur de type. Tests : `dev/tools/lisible.py`, `dev/tools/robot.py --contraste`.

### B-043 Fenêtres qui laissaient voir la page derrière [corrigé v9.3.0] [test]
- Où : écran « Nouveau record », carte de bienvenue, texte qui passait à travers la poignée des feuilles, cadre coupé à la première ouverture.
- Correction : fonds opaques, poignée posée sur un fond plein. Test : captures regardées, `dev/tools/lisible.py`.

### B-044 Petit écran ou texte agrandi : mots coupés et boutons hors de leur carte, dans les feuilles aussi [corrigé v9.3.0] [test]
- Où : tableau « Comparer deux périodes » coupé à 360 px et moins ou en grand texte (en anglais aussi à 375 px) ; titre de colonne « Assist. » hors de la carte à 320 px en grand texte ; « Dupliquer le » et « Déplacer au » sous la date à 320 px ; messages limités à la moitié de l'écran ; boutons des réglages hors de leur carte à 360 px avec le texte à 112 % ; « Rép. par min » sous « − » (EMOM) à 320 px ; noms des onglets sous « Monter ».
- Correction : règles de `90_v93.css`, `85_v90.css`, `81_v83.css`, `62_feat.css`, `style.css`. Test : `dev/tools/robot.py --tailles 1` (chaque affichage mesuré en 5 tailles).

### B-045 Petits défauts d'affichage [corrigé v9.3.0] [test]
- Chiffre du sommet de la pyramide coupé et chiffres de 9 px, quatre champs avec le style du navigateur, titres collés au premier champ, cadre gris dans « Séance enregistrée », une phrase française restée en anglais, trait à droite de « Enregistrer la séance » en 375 × 667, « Reste 1624 » sans espace des milliers, jour de Nutrition coupé dans le titre à 320 px en anglais et écrit sans majuscule, fond qui s'arrêtait net sous une page courte (visible surtout en Été), mention des Compléments posée sur le décor (2,7:1 en Automne), « Understated » hors de son bouton en grand texte, nom d'un défi coupé (« paus / e ») par l'étiquette « En pause » en très grand texte, nom d'exercice sans espace qui élargissait la fenêtre « Séance enregistrée », quatre étiquettes de 10 px (« Hiver en ce moment », champs EMOM, type d'une série, calendrier des compléments) passées à 11 px, espace avant un guillemet fermant en anglais. Trouvés à l'œil sur les captures, par `dev/tools/robot.py`, `lisible.py` et `iphone.py` (texte sous 11 px refusé).

### B-046 Android : après « Mois suivant », la page restait un peu plus large que l'écran [corrigé v9.3.0] [test]
- Effet : page rétrécie de 2 %, barre du bas en partie hors de l'écran, jusqu'à la page suivante. Mesuré : 399 px pour un écran de 390.
- Cause : le mois qui arrive glisse depuis la droite (`swL`) ; Chrome pour Android agrandit alors la page et ne revient pas. Correction : `overflow-x:clip` sur `main` (`style.css`).
- Le contrôle ne le voyait pas : il comparait la page à `innerWidth`, qui s'agrandit avec elle. `dev/tools/robot.py` et `dev/tools/lisible.py` comparent maintenant à la largeur de l'écran (`screen.width`).

### B-047 Images à partager : textes cachés, coupés ou trop pâles [corrigé v9.3.0] [test]
- Où : bilan du mois (un mois sur six semaines passait sous les chiffres ; signature de la carte postale posée sur la photo), semaine en carré (main du personnage sur « record »), record en carré (titre collé au logo) et long record en story (caché par le personnage), séance en carte postale (nom long touché par le résultat), durée coupée (« 24 h… »), pochette d'album en anglais (titre plus large que la pochette), autocollant « DONE » collé au bord. Existait déjà en 9.2.1.
- Couleurs : texte dans la couleur du thème trop pâle sur les thèmes clairs (Été 1,5:1, Printemps et Béton 2,7 à 3,7), texte gris du thème 2,6 à 4,4, « RECORD » blanc sur or 2,8.
- Anglais : noms d'exercices raccourcis avant d'être traduits (donc laissés en français), « SALLE » sur la photo, liste de la pochette.
- Correction : `shTheme` (`85_share6.js`) reprend les couleurs ajustées de l'appli (4,5:1, 3:1 pour les très grands chiffres), `fitTxt` (`app.js`) traduit avant de raccourcir, tailles calculées sur la place qui reste. Test : `dev/tools/images.py` (169 images, 12 thèmes, français et anglais, données longues), planches regardées.

### B-048 Version d'essai : « Supprimer toutes mes données » effaçait aussi la vraie appli [corrigé v9.3.0] [test]
- Où : `wipeAll` dans `essai/index.html` (9.1.0-essai.1 et 2), en ligne depuis le 2026-12-13 et jusqu'à la publication de la 9.3.0.
- Preuve : 8 séances dans la vraie appli, 0 après la suppression dans l'essai. Ses sauvegardes automatiques restaient (base séparée) [code].
- Cause : les deux applis sont sur le même site, donc le même stockage. `dev/tools/essai.py` renommait les clés écrites entre guillemets, pas le filtre `/^carnet/i` de la suppression.
- Correction : filtre `/^carnet-essai-/i` dans l'outil, qui s'arrête si une clé de la vraie appli est encore visée. L'essai corrigé (« 9.1.0-essai.3 ») n'a jamais été publié : le 2026-12-27, l'essai est retiré du site, remplacé par une page de fin qui rend les séances notées (D-2026-12-27-publie-93). Test : `dev/tools/surete.py`, cas `essai` (la vraie appli ne change pas, le fichier s'importe en entier).

### B-049 Sauvegardes automatiques arrêtées si le téléphone coupait la connexion à leur base [corrigé v9.3.0] [test]
- Où : `bkDb`, `bkTx` (`15_backup.js`), depuis la 7.6 : une seule connexion, gardée ouverte. Une fois coupée (connu sur iPhone quand l'appli passe en arrière-plan), chaque sauvegarde échouait sans rien dire et l'historique paraissait vide, jusqu'au prochain démarrage.
- Correction : connexion rouverte toute seule, un deuxième essai. Test : `dev/tools/surete.py`, cas `coupee` (coupée exprès dans Chromium ; pas reproduit sur un vrai iPhone ; en 9.2.1, vu dans le code seulement).

### B-050 Tout supprimer pendant qu'une autre fenêtre dormait : les données revenaient [corrigé v9.3.0] [test]
- Où : `save` et `revPull` : à son réveil, l'autre fenêtre réécrivait ce qu'elle avait en mémoire, avant d'apprendre l'effacement. Rare (deux fenêtres). Rejoué sur la 9.2.1 : les 8 séances reviennent.
- Correction : `wipeAll` laisse une marque (`carnet-gen`, un nombre au hasard) ; `fini` (`14_sur.mjs`) la lit avant toute écriture, au réveil et avant d'ouvrir la base des sauvegardes, puis relance l'appli à zéro. Test : `dev/tools/surete.py`, cas `fenetres` (quatre scénarios, qui échouent sans la correction).
- Première correction incomplète, vue par le contrôle qualité (une fois sur trente) : la marque était posée après les suppressions, et la fenêtre qui voyait les données disparaître les réécrivait avant d'être rechargée. Maintenant la marque passe en premier (`wipeAll`), une fenêtre qui repart de zéro n'écrit plus rien (`repart`) et une fenêtre qui se réveille lit avant d'écrire (`reveil`, B-024).

### B-051 « Remplacer » annonçait une sauvegarde automatique même quand elle était impossible [corrigé v9.3.0] [test]
- Où : import et restauration (`15_backup.js`), rejoué sur la 9.2.1. La sauvegarde d'avant est maintenant faite au premier toucher ; si elle est impossible, c'est dit et le bouton devient « Remplacer sans sauvegarde ». Test : `dev/tools/surete.py`, cas `sansbase`.

### B-052 Minuteur EMOM en pause illisible dans les thèmes clairs (Printemps, Été, Minimal) [corrigé v9.3.0] [test]
- Où : `.tmo` (`style.css`), mesuré aussi sur la 9.2.1 en ligne : en pause, fond clair et écritures blanches (chrono, « Réduire », « Arrêter »). Les autres états du minuteur ont leur propre fond sombre. Écran « Bien joué » : sous-titre trop pâle dans 6 thèmes, boutons − et + hors de leur carte à 320 px en grand texte.
- Correction : fond sombre dans tous les thèmes, sous-titre dans la couleur du texte, carte plus large. Trouvé par `dev/tools/robot.py` ; test : `dev/tools/lisible.py`, les 9 états du minuteur (`TMO`, `r-minuteur`, `r-pastille`).

### B-053 Une valeur fausse corrigée restait dans les records [corrigé v9.3.0] [test]
- Où : `saveTests` (`72_tests.mjs`), rejoué sur la 9.2.1 en ligne : 130 tapé pour 13 dans « Test max du mois », puis corrigé en 13, le record restait 130. « Ajuster le record » vers le bas : la fiche disait 13, la liste et les objectifs gardaient 130. La liste des records et les objectifs de la page ne suivaient pas un test max.
- Correction : une valeur baissée ou retirée corrige le record qu'elle avait donné (`s9RecFix`, qui relit aussi les tests max) ; tout vider retire le test du mois, avec « Annuler ». `setRec` (`73_records.mjs`) : vers le haut = record du jour ; vers le bas = erreur corrigée, la bonne valeur garde sa date et le test max du même mois suit ; plusieurs touches de suite repartent de l'état de départ, « Annuler » le remet. Supprimer une séance ou un record rouvre l'objectif atteint ; « Annuler » lui rend sa date (`goalKeep`).
- Tests : `dev/t16.py`, étape AF2 ; version abîmée dans `dev/tools/epreuve.py`. Reste : si l'erreur est dans une séance, c'est la séance qu'il faut corriger.

### B-054 « Records battus » : pas le même nombre d'une page à l'autre [corrigé v9.3.0] [test]
- Où : six calculs séparés (carte du mois, récapitulatif de la semaine, rapport, accueil, Stats, fiche). Après une séance notée en retard, ils se contredisaient ; la carte du mois comptait tout changement, même un record baissé.
- Correction : une seule lecture, dans l'ordre des dates : `recTop`, `recEv` (`app.js`). Tests : `dev/tools/chiffres.py` (carnets au hasard avec des séances notées en retard : 16 différences avant, 0 après), `dev/t16.py` AF2, version abîmée dans `epreuve.py`.

### B-055 Anglais : un texte déjà traduit l'était une deuxième fois [corrigé v9.3.0] [test]
- Où : `trNode` (`95_i18n.js`) relisait ses propres traductions. En 9.2.1 en ligne : « Continue » affiché « Continuous ». Quatre autres étaient arrivés avec les textes de la 9.3 (« updated record » pour « Record updated »), vus sur les captures avant publication.
- Correction : un texte écrit par le traducteur est laissé tel quel (`n._tr`, `trAt`). Tests : `dev/t16.py`, étape AG (tous les textes du dictionnaire affichés, chacun traduit une fois), version abîmée dans `epreuve.py`.

### B-056 Exercice de base renommé : ses tests max du mois n'étaient plus affichés [corrigé v9.3.0] [test]
- Où : « Test max du mois » cherchait toujours les noms Tractions, Pompes et Dips. « Dips » renommé dans la bibliothèque : case « pas encore » alors que les résultats étaient gardés sous le nouveau nom, et perdus pour le mois en cours si on enregistrait un nouveau test. Même code en 9.2.1 (lu, pas rejoué).
- Correction : `names` (`72_tests.mjs`) suit le nouveau nom ; un résultat sans case à l'écran est gardé à l'enregistrement. Test : `dev/t16.py`, étape AF2.

### B-057 « Annuler » ne remettait pas tout [corrigé v9.3.0] [test]
- Où : Programmes (`67_plan.js`), rejoué sur la 9.2.1 en ligne : archiver le programme en cours puis « Annuler » le laissait arrêté, avec toutes ses séances prévues effacées ; l'arrêter puis « Annuler » perdait les séances reportées ou marquées non faites ; supprimé puis remis, il passait en fin de liste. Compléments : la ligne « Terminé » ou « Supprimé » restait dans l'historique. Calendrier : une séance glissée sur un jour de repos puis « Annuler » : le jour de repos n'était pas rendu (vu dans le code et en test, pas rejoué en ligne).
- Correction : `plUndo` garde le planning tel quel et le rend ; `spEv` rend de quoi retirer la ligne de l'historique.
- Tests : `dev/t16.py`, étapes AH et B4. Et pour toute l'appli : le robot (`dev/tools/robot.py`) touche « Annuler » dès qu'il apparaît et compare le carnet entier avec son état d'avant ; version abîmée dans `epreuve.py`.

### B-058 Séance corrigée, déplacée ou supprimée : le record et le défi ne suivaient pas [corrigé v9.3.0] [test]
- Où : rejoué sur la 9.2.1 en ligne : une séance avec un record faux (50 tractions), déplacée de deux jours puis supprimée : le record de 50 restait, à l'ancienne date, et le défi « 50 tractions » restait « Réussi ».
- Correction : le record suit la date de sa séance (`s9RecFix`, appelé aussi par « Déplacer » et par le glisser du calendrier) ; si la correction fait passer un défi réussi sous sa cible, il se rouvre (`chWon` avant, `chSync` après) ; « Annuler » lui rend sa date (`goalKeep`). Un défi ne se rouvre jamais tout seul : un vieux défi réussi avec une ancienne façon de compter (échauffement, EMOM) reste réussi.
- Tests : `dev/t16.py`, étapes AF2 et B4 ; `dev/tools/maj.py` (défis et objectif déjà réussis avant la mise à jour, échauffement noté) ; trois versions abîmées dans `epreuve.py`.

### B-059 Deux changements écrits en retard sur le téléphone [corrigé v9.3.0] [test]
- Où : objectif atteint en modifiant une séance (`submitForm`), et ligne « Routine décalée » de l'historique des compléments (`63_suppv.js`) : écrits seulement au changement suivant, donc perdus si l'appli se fermait avant. Même code en 9.2.1 (lu, pas rejoué).
- Correction : le calcul passe avant `save()`. Contrôle pour toute l'appli : après chaque toucher, le robot compare ce que l'appli a en mémoire et ce qui est écrit sur le téléphone ; version abîmée dans `epreuve.py`.

### B-060 Résumé de séance affiché par-dessus « Annuler » [corrigé v9.3.0] [test]
- Où : rejoué sur la 9.2.1 en ligne : une séance enregistrée, puis une séance supprimée dans les 3 secondes : le résumé « Séance enregistrée » s'ouvrait par-dessus « Annuler », même pour la séance qui venait d'être supprimée. Si une autre feuille était ouverte, il devenait un message qui remplaçait « Annuler » : la suppression ne se rattrapait plus.
- Correction : un message arrivé en retard ne prend jamais la place d'« Annuler » (`undoOn`, `snack`, `app.js`) ; pas de résumé pour une séance déjà supprimée (`s9Sum`).
- Trouvé en rejouant les mêmes carnets et les mêmes gestes en 9.2.1 et en 9.3.0, données comparées. Test : `dev/t16.py`, étape AH ; version abîmée dans `epreuve.py`.

### B-061 « Annuler » effaçait la récupération d'un autre jour [corrigé v9.3.0] [test]
- Où : `78_recov.js`, rejoué sur la 9.2.1 en ligne : noter la récupération d'un jour, ouvrir un autre jour dans les secondes qui suivent, puis « Annuler » : c'est l'autre jour qui était effacé, et le premier restait. Depuis la v8.0.0 (création du journal de récupération).
- Cause : le message « Annuler » lisait le jour affiché au moment du toucher, pas celui du geste.
- Correction : le jour est retenu au moment du geste (`const day=rcK`).
- Trouvé en relisant les 44 endroits de l'appli qui proposent « Annuler ». Tests : `dev/tools/surete.py`, groupe `annule` ; version abîmée dans `epreuve.py` (contrôle `annuler`).

### B-062 Repas : « Annuler » remettait l'aliment dans le mauvais jour [corrigé v9.3.0] [test]
- Où : `62_nutri.js` (« Retiré du journal »), rejoué sur la 9.2.1 en ligne, même cause que B-061 : un aliment retiré d'hier, puis aujourd'hui ouvert, puis « Annuler » : l'aliment revenait dans aujourd'hui. Vient de la v7.0.0.
- Correction : le jour est retenu au moment du geste (`const day=nutD`). Tests : comme B-061.

### B-063 « Remplacer » un exercice : séries prévues perdues, même exercice deux fois [corrigé v9.3.0] [test]
- Où : `79_lib.js`, rejoué sur la 9.2.1 en ligne. « Annuler » après un remplacement ne rendait pas les séries prévues par le programme et laissait dans la liste l'exercice créé pour l'occasion. On pouvait aussi remplacer un exercice par un autre déjà dans la séance : la séance était enregistrée avec « Dips, Dips » et ses séries comptées deux fois.
- Correction : `lbDoRepl` rend tout ce qu'il a changé (séries, proposition, séries prévues, ordre, liste d'exercices) ; un exercice déjà dans la séance n'est plus proposé et est refusé (« Déjà dans cette séance »). Une séance déjà enregistrée en double se répare toute seule à l'ouverture (`dataFix`, `11_valid.mjs`).
- Au passage : une série supprimée puis remise perdait la mention « Reprise de la dernière séance » (`61_seance9.js`).
- Tests : `surete.py`, groupe `annule` ; versions abîmées dans `epreuve.py` ; le robot compare maintenant aussi la saisie en cours après chaque « Annuler ».

### B-064 Dernier mot tapé perdu si l'appli est quittée aussitôt [corrigé v9.3.0] [test]
- Où : note, brouillon de séance, brouillon de programme (`64_notes.js`, `61_seance9.js`, `67_plan.js`), rejoué sur la 9.2.1 en ligne : ce qui est tapé n'était écrit qu'un quart à une demi-seconde après la dernière lettre ; l'appli quittée avant (retour à l'écran d'accueil, puis fermée par le téléphone) perdait ces lettres. Même chose pour une séance fermée d'un toucher à côté dans le quart de seconde : « Reprendre ma saisie » n'avait pas le dernier chiffre.
- Correction : `tard(f,ms)` (`59_mobile9.js`) écrit à la fin de la frappe, ou tout de suite (`tardNow`) quand l'appli passe en arrière-plan ou que la séance est fermée (`close`, `app.js`). Le volume et la couleur au curseur gardent l'ancienne façon : un réglage, pas une donnée.
- Tests : `surete.py`, groupe `frappe` ; version abîmée dans `epreuve.py`.

### B-065 Corbeille touchée deux fois : deux lignes supprimées, sans « Annuler » [corrigé v9.3.0] [test]
- Où : rejoué sur la 9.2.1 en ligne : double toucher (70 ms) sur la corbeille d'un objectif (`app.js`), d'un exercice dans « Modifier la liste » (`app.js`), d'une séance dans l'éditeur de programme (`67_plan.js`) : deux supprimés sur trois. Ces trois suppressions, et celle de la photo de profil (`90_settings6.js`), étaient les seules de l'appli sans « Annuler » ni confirmation. Même double effet sur une ligne pas encore enregistrée : aliment compris (`62_nutri9.js`), date ou dose d'un complément (`63_suppv.js`).
- Correction : un seul retrait par double toucher (`once9('rm',450)`) ; « Annuler » ajouté aux quatre, comme partout ailleurs. « Annuler » dans l'éditeur de programme réécrit aussi le brouillon (`plDrSave`).
- Tests : `surete.py`, groupe `double` ; le robot compare le brouillon à l'écran après chaque geste ; versions abîmées dans `epreuve.py`.

### B-066 Une sauvegarde reçue de quelqu'un pouvait lancer du code dans l'appli [corrigé v9.3.0] [test]
- Où : import d'une sauvegarde ou d'un code de transfert. Les textes libres étaient protégés (`esc`), pas les champs que l'appli écrit elle-même : identifiants (défi, lien, programme, séance prévue, complément), lieu, durée et ressenti d'une séance, photo, nombres des programmes et des défis reçus en texte, jours du journal des compléments, adresse d'un lien. Une sauvegarde faite par l'appli n'a jamais ce problème ; il fallait en restaurer une fabriquée par quelqu'un d'autre.
- Pourquoi pas vu avant : le contrôle `abime` et le robot piégeaient les textes avec une balise qui ne pouvait pas sortir d'un attribut.
- Correction : `dataFix` (`11_valid.mjs`, `vdTec`, `vdNums`, `vdPEx`) nettoie ces champs et remet les nombres en nombres ; photo gardée seulement si c'est une image (`10_core6.js`) ; lien posé seulement en https:// ou note (`linkHtml`) ; en plus, la page démarrée refuse tout code ajouté après coup (règle posée par `99_boot6.js`, `script-src-attr 'none'` et `form-action 'none'` dans `head.html`).
- Tests : contrôle `pieges` (`dev/tools/pieges.py`) : chaque champ d'un carnet complet est piégé (359), toutes les pages et feuilles ouvertes, rien ne doit entrer dans la page ; les textes normaux (apostrophes, guillemets, « < ») ressortent identiques ; versions abîmées dans `epreuve.py`.

### B-067 Un double toucher déclenchait un autre bouton [corrigé v9.3.0] [test]
- Où : toute l'appli, rejoué sur la 9.2.1 avec de vrais touchers simulés (90 ms). Le deuxième toucher tombait sur ce que le premier venait d'ouvrir ou de fermer : « + » du calendrier cochait « Pyramide » dans la nouvelle séance, « Une autre… » recopiait une séance, « Reporter… » marquait la séance prévue non faite, une étape de skill effaçait celles qui venaient d'être validées. Il confirmait aussi à la place de la personne : réglage de minuteur, lien ou programme archivé supprimé, et toutes les données remplacées par une sauvegarde.
- Correction : une seule garde pour toute l'appli (`59_mobile9.js`) : pendant 350 ms, au même endroit, un deuxième toucher ne compte que sur le même bouton (mêmes données, même libellé, chiffres à part). Un « + » touché vite compte à chaque fois.
- Vérifié sur 684 gestes de l'appli : 181 touchers répétés comptent toujours ; 181 seraient tombés sur autre chose et sont ignorés, lus un par un, aucun n'était voulu.
- Suite (2026-12-25), chaque bouton de chaque écran touché deux fois : trois gestes doublés sur le même bouton, que cette garde laisse passer, abîmaient encore quelque chose. Une étape de skill validée puis aussitôt annulée (`skTap`, `72_skills.js`) ; deux plages de pyramide supprimées au lieu d'une (`app.js`) ; « Effacer le ressenti » qui remettait un ressenti : le bouton disparaissait sous le doigt et le curseur s'élargissait à sa place (`60_form6.js`, `62_feat.css` : le bouton garde sa place, invisible). Tout le reste : boutons « + » et « − » et interrupteurs, où toucher deux fois est voulu.
- Tests : `surete.py`, groupe `double` (vrais touchers) ; versions abîmées dans `epreuve.py`.

### B-068 Textes écrasés par leur voisin, surtout en grand texte [corrigé v9.3.0] [test]
- Où : le nom d'un complément réduit à « M… » par « Pas encore validée » (`.sp7rn`) ; le nom d'un exercice coupé au milieu d'un mot par le bouton « Pyramide » ou « Test de max » (`.s9top`, dès 360 px en texte normal pour un nom long) ; la date longue ou un long prénom sous la loupe de l'accueil (`.h72t`) ; les en-têtes « Minutes » et « Rép./min » des cases EMOM et pyramide tronqués (`.s9ef2`) ; les deux lignes du mini-lecteur du minuteur (`.tpt`) ; le nom d'un programme au calendrier (`.pl7strip`) ; en anglais, « Measuremen… » sur l'accueil.
- Pourquoi pas vu avant : le contrôle `lisible` ne regardait pas les textes finis par « … », ni les blocs posés sur un décor, et le carnet d'essai n'avait que des noms courts. Le robot est tombé dessus par hasard.
- Correction : `90_v93.css` : le texte va à la ligne ou l'élément voisin passe dessous ; le libellé anglais devient « Measures ». Deux indications de champ raccourcies pour tenir en entier (« Chercher ou ajouter… », « 3 œufs, 100 g de riz »).
- Tests : `lisible` vérifie maintenant ces trois choses, plus un carnet aux noms longs, la date la plus longue de l'année et les quatre formats de saisie (`r-formats`), de 320 à 390 px, en français et en anglais ; versions abîmées dans `epreuve.py`.
- Suite, trouvée par le robot avec des noms longs : en-têtes et noms de la frise des Cycles (deux mois écrits l'un sur l'autre, `spCycV`), barre de régularité de l'Historique des compléments (`.sp7reg`), exercices de la semaine du calendrier (`.wex`, « +1 » caché même en texte normal), noms de l'accueil (`.w72v`), numéro du jour (`.day .n`) et étiquette du lieu (`.tagp`) en grand texte, titre du premier écran, minuteur réduit (`.tpt`), muscles de la comparaison de périodes ; sous 375 px, nom d'un complément dans la journée du calendrier (`.sp7rs`) et noms des onglets du bas quand Carnet est affiché en plus (`renderTabs`). Le message « Nouvelle version disponible » couvrait Rechercher et Réglages sans fin : il part seul après 15 secondes et revient au retour suivant dans l'appli (`checkUpd`).
- Suite, trouvée à l'œil sur 285 captures du robot : « 1 min 30 » coupé en « 1 mi » dans la liste du repos prévu (`67_plan.js`, « 1:30 » maintenant), « Repos 1 / min 30 » coupé en deux lignes, quantité d'un aliment coupée dans son raccourci (`.nq8k`), nom d'un complément sur trois lignes à cause de son état (`.sp7rb`), emblème de saison d'un titre à moitié sous le bouton voisin ou hors de la feuille, note de la dictée sous les boutons, « Modifier / Partager / Fermer » sur deux lignes, « surélevées » coupé en très grand texte, explication collée au champ dans « Remplacer », « (copie) » pas traduit en anglais. `lisible` vérifie depuis : valeur choisie d'une liste lisible en entier, choix actif d'une rangée visible en entier, emblème dans sa carte, texte coupé net dans un bloc flex.
- Suite, trouvée par le robot dans 5 tailles d'écran (2026-12-25), dans les formulaires : date et durée d'un programme (`.pl7f2`, 320 px en 125 %), repos d'un exercice prévu (`.pl7er2`, 375 px en 150 %), catégorie d'une nouvelle variante (« Poids du corps » coupé à 320 px en texte normal), « Ce qui compte » d'un défi (libellé raccourci : « Total de rép. par séance »), total des kcal (`.nl7s`, 150 %). Deux champs ne restent côte à côte que s'ils y tiennent en entier.
- Suite, trouvée par le robot le 2026-12-26 : à partir de 1 000 kcal par jour, le total du journal et du mois débordait de sa colonne en 150 %, et le grand chiffre du jour sortait de sa carte à 320 px (`.nl7s`, `.nc7v`) ; le carnet d'essai n'avait que des journées de 776 kcal, il a maintenant un vrai dîner (1 666 kcal, `jeux.py`).
- Suite, trouvée par `lisible` le 2026-12-26 (« bolognaise » coupé en deux), puis cherchée partout avec des mots longs, présente en 9.2.1 : en grand texte, la phrase à vérifier avant d'ajouter un repas était illisible (« Cha / mpi / gno / ns », 12,6 affiché « 1… ») et un mot long était coupé en deux dans le journal de Nutrition, Records, Progrès, le bilan du mois et la liste des muscles. Cause : `min-width:0` posé sur tous les éléments (`style.css`) laisse une colonne de noms devenir plus étroite que son mot le plus long. Correction : le nom garde la largeur de ce mot, les chiffres passent dessous seulement si la place manque (`.nl7n`, `.nl7x`, `.rw9n`, `.bil8l`) ; en texte normal, mêmes captures au pixel près sur 8 écrans (seule la phrase à vérifier change). `lisible` : écran `r-phrase` et noms courts contenant un mot long (`MOTS`) ; une version abîmée dans `epreuve.py`.
- Suite, trouvée par le robot le 2026-12-26 en remplissant tout le formulaire : dans la liste du repos prévu, la flèche cachait le dernier chiffre, « 5:00 » à 390 px et même « 1:30 » à 375 px (iPhone SE et mini). La colonne du repos est plus large, celle des séries plus étroite (`.pl7er2`). Le robot ne mesurait pas 375 px en texte normal : sixième taille ajoutée à `TAILLES`. Même passage : une quantité d'aliment longue (30 lettres permises, « 2 tranches de pain complet ») débordait de son raccourci sur le voisin ; elle finit par « … » au-delà de 60 % de la largeur (`.nq8k`). Bibliothèque : « Barres parallèles » coupé dans le filtre à 375 et 390 px (`.lb8f`), vu en comptant la place de la flèche comme Safari.
- Suite, trouvée par le robot le 2026-12-26 en ouvrant chaque volet à toutes les tailles : Stats > Récupération, « Récupération » coupé dans sa case en texte 150 %, « Noter aujourd'hui » collé au volet suivant (`.rc7t`, `#rc7`), et à 320 px en texte 125 % le titre du volet mordait sur « Sommeil 4 / 5 » (`.sk8x`). Ce dernier échappait aux contrôles : `serre()` regarde maintenant aussi deux textes posés sur la même ligne, sur les 62 écrans et dans le robot.
- Suite, trouvée par le robot et `lisible` le 2026-12-26 avec cette règle : une étiquette posée sur le nom en grand texte (programme actif `.pl7ph`, séance prévue `.pl7h`, complément `.sp7ph`, prise de l'historique `.sp7hr` dès 125 % à 320 px, sauvegarde `.bk7row`) ; « Choisis un exercice… » et les noms longs coupés dans « + Ajouter un record » et « + Nouvel objectif » dès 390 px en texte normal (`.addf`) ; la fin d'une date cachée par l'icône du calendrier (changement de dose dès 390 px, copier ou déplacer une séance à 375 px, deux dates côte à côte à 320 px, « Reporter la séance » en grand texte : `.sp7add3`, `.arow`, `.nrow2`, `.cmp8f`, `.pl7od`, `.dlab`) ; un long lien collé dans une note, une consigne d'exercice, un programme ou un défi, qui sortait de sa carte ou élargissait la feuille (`:where(.notr,.snote…)` dans `90_v93.css` : textes écrits par la personne seulement ; la même règle sur toute la page couperait « reps » ou « Volume » en grand texte). L'étiquette, ou la deuxième date, va à la ligne quand la place manque. `lisible` mesure maintenant aussi la place d'une date et un texte sorti de sa case, et le robot ouvre les volets fermés d'une feuille avant de la remplir et met un long lien dans chaque note, puis mesure toujours la page qui suit un formulaire rempli (mêmes boutons qu'avant, donc prise pour déjà vue) ; cinq versions abîmées de plus dans `epreuve.py`. Vu en même temps : l'objectif écrit de l'accueil passait sous la carte de la semaine (375 × 667, texte à 150 %, ou prénom très long) ; le bandeau grandit maintenant avec son texte (`.h72h`, `.h72t`). Un nom d'exercice très long sortait aussi de l'écran dans le minuteur lancé (`.tlab`).
- Suite, trouvée par le robot le 2026-12-26 lors de ses premiers passages complets avec des noms longs, puis avec des mots longs : « Haltères & charges » coupé dans la catégorie d'une fiche d'exercice à 375 et 390 px en texte normal (`.pl7f2`, présent en 9.2.1 : 136 px pour 129) ; « Multivitamines » coupé en deux dans l'historique des compléments à 320 px en texte normal (`.sp7regs`, colonnes à la place d'une largeur fixe de 40 %, barres toujours alignées) ; « bisglycinate » coupé par « En pause » dans « Mes compléments » à 320 px en 125 % (`.sp7card`) ; « Soulèvements », « Hyperextensions » coupés en deux dans l'éditeur de programme à 320 px, et à 375 px en 150 % (`.pl7ern` : les flèches Monter et Descendre passent l'une sous l'autre quand le mot a besoin de la place, elles gardent 44 px) ; en anglais, sur la fiche d'un skill à 320 px en 125 %, « Handstand » touchait « Not completed yet » (`.sk8p` : c'est l'état qui passe à la ligne). Tests : `t16.py` AP, quatre versions abîmées dans `epreuve.py` ; les 10 fiches de skill mesurées en 7 tailles et dans les deux langues. Fausse alerte écartée au même moment : le texte sélectionné (« Copier ma sauvegarde ») a les couleurs du téléphone, sa lisibilité n'est plus mesurée (`cache`, `lisible.py`).
- Même passage, à l'œil : « Nouvel exercice » et « Ajouter une séance » montraient une grille au lieu d'un « + » ; « Aucun exercice avec ces filtres » écrit dans un tiers de la largeur ; nom d'un programme dupliqué coupé au milieu d'un mot ; copie d'un exercice nommée « (copie) » en anglais.
- Éléments collés, sans aucun espace : « + Ajouter une tranche » et « + Nouvelle » contre la carte d'une pyramide, « + Note dans le carnet » contre le trait suivant, titre du jour contre la séance prévue, titre d'une feuille contre son premier choix. `lisible.serre()` les cherche (0 à 2 px), appelé par le robot sur chaque affichage.
- Pastilles de couleur du personnage : « Noir » invisible sur les thèmes sombres, et l'anneau autour de la couleur choisie prenait cette même couleur, donc invisible aussi. Bord fin et anneau dans la couleur du texte (`.acsw`).

### B-069 Bilan du mois impossible à fermer sur un petit écran ou en grand texte [corrigé v9.3.0] [test]
- Où : `showBilan` (`70_stats6.js`, carte `.pcard`), en 9.2.1 et avant. Il s'ouvre tout seul au premier lancement de chaque mois ; « Partager » et « Continuer » étaient coupés sous le bas de l'écran et rien ne défilait. Mesuré : 320 px, français et anglais, texte normal ; 375 px à partir de 125 % ; 390 px à 150 %. Seule issue : fermer l'appli et la rouvrir.
- Cause : fenêtre centrée (`align-content:center`) et carte avec `overflow:hidden` : elle prenait la hauteur de l'écran au lieu de la sienne.
- Correction : fenêtres plein écran centrées par leurs marges (`.onb`, `.pcard`), donc toujours défilables jusqu'en haut et jusqu'en bas. Même défaut corrigé dans l'écran de record (`.rec6`, à 320 px en texte 150 %).
- Tests : `lisible` (`atteint`) amène chaque bouton et chaque texte à l'écran en défilant comme un doigt, puis vérifie qu'il reçoit le toucher ; le robot aussi, dans 5 tailles.

### B-070 « Comparer deux périodes » : barres invisibles [corrigé v9.3.0] [test]
- Où : `cmpDraw` (`81_bilan.js`), liste `.cmp8m` des groupes musculaires : la légende « A, B » était là, les barres faisaient 0 px de large en texte normal (mesuré en 9.2.1 ; même style depuis la 8.3.0).
- Cause : la case des chiffres prenait la colonne prévue pour les barres (placement automatique de la grille).
- Correction : colonnes fixées (`81_v83.css`). Deuxième défaut au même endroit et dans le bilan (`.bil8m`) : la piste changeait de longueur d'une ligne à l'autre selon le chiffre écrit à côté, donc une même valeur n'avait pas la même longueur ; elle est la même partout maintenant.
- Tests : `lisible` refuse tout dessin ou barre de 0 px, et toute colonne de barres dont l'échelle change ; écrans `r-rapport` et `r-comp`.

### B-071 iPhone à encoche : titres sur le décor, heure illisible, contenu sous les boutons [corrigé v9.3.0] [test]
- Où : l'appli installée sur un iPhone à encoche, en 9.2.1 et avant. Elle dessine jusqu'en haut, sous l'heure et la batterie, que le téléphone écrit toujours en blanc.
  - Le titre de chaque page tombait sur les collines du décor au lieu du ciel ; en automne, presque illisible (contraste 2,9).
  - L'heure et la batterie étaient invisibles sur un décor clair : contraste de 1,0 à 2,1 dans 6 thèmes sur 12 (Printemps, Été, Automne, Minimal, Coucher de soleil, Or).
  - 34 px de la feuille défilaient encore sous « Enregistrer la séance » et les autres boutons collés en bas.
  - La lune d'hiver n'était qu'un trait coincé entre deux boutons.
- Pourquoi pas vu avant : captures et contrôles se faisaient sans encoche (bords de 0 px).
- Correction : le décor descend de la hauteur de l'encoche (`66_v7.css`) et le haut prend la couleur du ciel (`seaTop`, `10_core6.js`) ; une ombre douce derrière l'heure, de hauteur nulle partout ailleurs (`body::after`, `90_v93.css`) ; les boutons collés descendent jusqu'au bord (`.box>.acts`) ; lune déplacée.
- Tests : `lisible.ouvre(…, enc=1)` simule l'encoche (59 px en haut, 34 en bas) ; les 12 thèmes sont mesurés ainsi, heure et batterie comprises, plus 4 tailles d'écran ; `encoche()` refuse un texte ou un bouton sous l'heure, et ce qui dépasse sous des boutons collés. L'ombre des titres ne compte plus dans la mesure du contraste : elle faisait passer le titre d'automne. Simulé : pas vérifié sur un vrai iPhone.

### B-072 La page remontait toute seule en validant une étape de skill [corrigé v9.3.0] [test]
- Où : `renderSkills` (`72_skills.js`), en 9.2.1 et avant : la page passait de 561 à 222 px (390 × 664) et de 620 à 219 px (375 × 560) ; on perdait l'étape qu'on venait de valider. Même cause, plus discrète, en cochant un complément.
- Cause : `scrollIntoView`, appelé pour montrer la puce choisie d'une rangée, fait aussi défiler la page.
- Correction : `rowSel` (`app.js`) déplace seulement la rangée ; utilisé partout où une puce choisie doit rester visible (skills, compléments, mesures, notes, fiche d'exercice, apparence).
- Suite (2026-12-25) : « Ajouter un complément » remontait en haut de la feuille si un choix était touché dans le quart de seconde après l'ouverture : le champ Nom prenait la main en retard. Il la prend maintenant sans faire défiler (`spEdit`, `focus({preventScroll:true})`).
- Suite (2026-12-25, trouvé par le robot en anglais) : dans Réglages > Apparence, toucher un choix faisait remonter la page de 66 à 81 px sur Android. Défaut de la 9.3 seulement, jamais en ligne : `rowSel` mesurait la rangée avant que les longues explications soient repliées (`helpify`) et avant la traduction ; Chrome garde sa place par rapport à cette page plus longue, et la page remonte quand elle raccourcit. `rowSel` mesure maintenant juste avant l'affichage (`requestAnimationFrame`).
- Suite (2026-12-26, trouvé par le robot) : dans Réglages > Mes données, « Créer une sauvegarde maintenant » faisait remonter l'écran (620 px avec sept copies) : la liste était remplacée un instant par « Chargement… », la page raccourcissait. L'ancienne liste reste affichée le temps de relire (`bkRender`) ; test : `t16.py`, étape AQ.
- Tests : le robot compare la position de la page avant et après chaque toucher (`saut()`), et `lisible` vérifie que la puce choisie est visible en entier ; versions abîmées dans `epreuve.py`. Déplacements voulus, listés dans `robot.py` (`VOULU`) : jour de nutrition et onglet de Compléments ouverts en haut, exercice déplacé qui reste sous le doigt, champ Nom manquant montré.

### B-073 Écrans vides, blancs ou noirs, avant l'animation d'ouverture [corrigé v9.3.0] [test]
- Signalé par le propriétaire (2026-12-25) : « quand j'ouvre ou mes amis ouvrent l'appli, avant l'animation de traction ya une seconde où y'a des flash à l'écran genre des flash d'écrans blancs ».
- Où : à chaque ouverture, en 9.2.1 et avant. Filmé image par image dans Chromium et dans WebKit sous Linux (même famille de moteur que Safari, pas un iPhone) : après l'image de lancement noire du téléphone, un écran vide, puis un écran d'ouverture de la couleur du thème, presque blanc dans les thèmes clairs et sans personnage, puis d'un coup le personnage et un titre un peu différent.
- Causes : `sw.js` demandait la page au site avant de montrer la copie du téléphone (jusqu'à 2 s) ; l'écran d'ouverture était vide dans la page et rempli par le code, donc après l'exécution de toute l'appli ; il prenait la couleur du thème alors que l'image de lancement d'iOS est toujours noire ; son titre attendait la police.
- Correction : la page contient déjà l'écran d'ouverture complet (`body.html`) : fond noir et titre dessinés à la place exacte de l'image de lancement, personnage gardé du dernier usage (`splKeep`, `99_boot6.js`, clé `carnet-spl`) ; le code de l'appli attend que cette première image soit dessinée (`tail.html`, `va()`) ; `sw.js` ouvre la copie du téléphone tout de suite et cherche la nouvelle version derrière.
- Mesuré (WebKit sous Linux, personnage à l'écran) : 785 à 816 ms avant, 207 à 247 ms après ; mauvais réseau : 1 658 ms avant, 324 à 334 ms après.
- [obsolète depuis v9.5.0 : la correction ne suffisait pas sur le vrai iPhone, voir B-116] Reste : environ 0,1 s vide au tout début, le temps de lire la page. Sur iPhone, iOS peut laisser lui-même quelques images blanches entre son image de lancement et la première image de la page (défauts WebKit 311569 et 215479). Pas vérifié sur un vrai iPhone.
- Suite, en relisant cette correction (jamais publiée) : l'écran de secours apparaissait après 15 s même si la page arrivait encore, sur un réseau très lent, et « Réessayer » la reprenait du début ; il n'apparaît plus que si rien n'arrive depuis 8 s (`secours()`, `head.html`), et l'écran d'ouverture ne s'efface plus avant que le code ait démarré (`61_ui.css`). Le message « Nouvelle version disponible » ne disparaît plus pendant que la mise à jour se fait (`checkUpd`, `app.js`). Tests : contrôle `surete`, partie `secours`.
- Tests : contrôle `ouverture` (`dev/tools/ouverture.py`) : 20 premières images comparées à l'image de lancement, 6 ouvertures filmées (aucun écran vide, rien qui bouge ou revient), site qui ne répond pas ; versions abîmées dans `epreuve.py`. La 9.2.1 y est refusée pour ces raisons.

### B-074 Changement d'heure : semaine du programme et moyennes fausses au printemps [corrigé v9.3.0] [test]
- Où : le nombre de jours entre deux dates était recopié à chaque endroit, parfois arrondi vers le bas. Or le jour du passage à l'heure d'été ne dure que 23 h : il manquait une heure, donc un jour.
- Effet en 9.2.1 : du passage à l'heure d'été jusqu'à celui d'hiver, le premier jour de chaque semaine d'un programme commencé avant affiche encore la semaine d'avant (`plWeekOf` : programme commencé le 1er mars 2027, le lundi 5 avril dit « semaine 5 » au lieu de 6). Dans la 9.3.0 en préparation, jamais publiée : volume, séries et durée « par semaine » de Progrès décalés (6 au lieu de 7).
- Correction : un seul calcul dans toute l'appli, `jEntre(a,b)` (`app.js`), arrondi au jour ; plus aucune copie.
- Pourquoi jamais vu : les tests tournaient à l'heure universelle, sans changement d'heure. `copie.py` met maintenant tous les tests à l'heure de Paris, et `dev/tools/decale.py` rejoue un contrôle comme si on était un autre jour ; le contrôle `chiffres` le fait à chaque fois pour trois jours pièges (1er janvier à 0 h 10, 2 avril, prochain 29 février).
### B-075 Défi du mois impossible le premier jour du mois [corrigé v9.3.0] [test]
- Où : `chalSugg` (`50_rewards6.js`), carte facultative « Défi du mois » de l'accueil, présente en 9.2.1.
- Effet : le rythme du mois était calculé dès le premier jour : une séance notée le 1er proposait « 33 séances » (plus que de jours dans le mois) et « 2 050 tractions ».
- Correction : le rythme du mois ne compte qu'à partir du 7 ; jamais plus de séances que de jours. Test : fonction `dates` de `chiffres.py`, versions abîmées dans `epreuve.py`.
### B-076 Recherche par date : « 14 juillet » ouvrait le 14 juin, « décembre » cherchait dans le futur en janvier [corrigé v9.3.0] [test]
- Où : `fdDate` (`82_find.js`), présent en 9.2.1.
- Effet : un jour suivi du mois était compris d'après les 3 premières lettres, donc juillet devenait juin ; sans année, l'année en cours était prise même pour une date à venir (le 3 janvier 2027, « 28 décembre » cherchait le 28 décembre 2027 : rien trouvé) ; en anglais, « March 2026 », pourtant donné en exemple, n'était pas compris ; « 31/02 » ouvrait un jour qui n'existe pas.
- Correction : mois en entier, en français ou en anglais ; sans année, la dernière fois où il y a une séance à cette date ; l'année est écrite dans les résultats dès que ce n'est pas celle en cours. Tests : `dates` de `chiffres.py`, `W dates` dans `t16.py`.
### B-077 Bilan du mois et « Comparer deux périodes » : chiffres trompeurs [corrigé v9.3.0] [test]
- Où : `bilData` et `cmpDraw` (`81_bilan.js`), `obsList` (`82_obs.js`), présents en 9.2.1.
- Effet : une semaine à cheval sur deux mois n'était comptée qu'à moitié, donc « objectif atteint » était sous-évalué, et les semaines à venir comptaient comme manquées (« 0 semaine sur 5 » le 2 du mois) ; « séances par semaine » du mois en cours divisé par le mois entier (0,2 au lieu de 1 le 5 janvier) ; une seule série lestée faisait comparer les tractions en kilos alors que Progrès les compare en répétitions ; gauche / droite comparés sans unité.
- Correction : semaines entières, du lundi au dimanche ; la semaine en cours ne compte que si l'objectif est déjà atteint ; la période en cours s'arrête aujourd'hui et l'écrit ; même mesure et même écriture que Progrès (`pfMain`, `pfTop`, `pfTxt`), avec les répétitions pour une charge ; l'écart est mis en avant, les deux valeurs dessous.
- Test : les bilans, la comparaison, la carte du mois et le récap de la semaine sont recalculés à part par `chiffres.py` sur des carnets au hasard.
### B-078 Fichiers à transmettre (PDF, CSV) : exercices en français dans une appli en anglais, texte hors de la page, mots collés [corrigé v9.3.0] [test]
- Où : rapport du coach (`coachPdf`, `88_coach.mjs`), bilans (`bilPdfDoc`, `81_bilan.js`), séances en PDF et en CSV (`seancesPdf`, `exportCSV`, `app.js`), historique à l'écran (`perfSets`) ; en 9.2.1 et avant.
- Effet : appli en anglais, les séances détaillées gardaient « Soulevé de terre », « Tractions » et « 52,5 kg » ; une note personnelle pouvait être traduite (« Repos » devenait « Rest ») ; une note écrite sur deux lignes avait ses mots collés (« sensibledemain ») ; dans le rapport du coach, une séance avec une longue note continuait par-dessus le bas de page, parfois hors de la feuille ; valeurs de droite mal alignées (largeur des lettres estimée) ; « 27373 kg » sans espace dans les bilans ; dans un tableur, une note qui commence par « - » ou « + » affichait une erreur.
- Correction : noms et charges traduits un par un, virgule ou point selon la langue (`numL`), notes jamais traduites ; un seul moteur pour tous les PDF (`pdfDoc`, `81_bilan.js` ; avant : deux copies), largeur exacte des lettres (`pdfW`), lignes coupées par `P.wrap` (retour à la ligne gardé, lien trop long coupé), `P.sec` et `P.row` partagés : un long détail continue sur la page suivante, un titre n'est jamais seul en bas de page ; pages numérotées aussi dans l'export des séances.
- Vitesse, 1 538 séances (10 ans), processeur ralenti 4 fois : export PDF 1,1 s en français comme en 9.2.1, 1,2 s en anglais au lieu de 2,7 s.
- Trouvé en relisant B-077 : le rapport du coach lisait encore l'ancienne forme des performances et aurait écrit « 11 undefined » (jamais publié). Aucun test ne lisait le contenu des PDF.
- Tests : `t16.py`, étape AI ; `chiffres.py` compare les trois PDF aux chiffres recalculés à part et vérifie les marges ; `lisible.py` refuse une virgule française en anglais et tout mot technique à l'écran ; versions abîmées dans `epreuve.py`.

### B-079 Défi sur un exercice tapé sans accent ou en minuscules : il restait à 0 [corrigé v9.3.0] [test]
- Où : `chSave` (`81_defi.js`), en 9.2.1 et avant : le texte tapé était enregistré, pas le nom de la liste. Mesuré : « tractions » 0, « Tractions » 39.
- Correction : `exOf` (`app.js`), une seule règle pour tous les champs où l'on tape un exercice : nom de la liste, sinon des séances passées, sinon nouveau. Au démarrage, `exFix` (`79_lib.js`) rattache les noms restés à côté de la liste (objectifs, records, défis, programmes, séances), jamais si une même séance contient les deux ; deux records du même exercice sont réunis ; une copie d'avant est gardée dans les sauvegardes automatiques (« Avant de réunir des noms d'exercices »). Test : `t16.py`, étape AJ.

### B-080 Anglais : la recherche ne trouvait aucun exercice sous son nom affiché [corrigé v9.3.0] [test]
- Où : `fdRun` (`82_find.js`), recherche de la saisie (`drawForm`) et de la bibliothèque (`renderGuideList`), en 9.2.1 et avant. « pull-ups », « push-ups », « deadlift » : rien ; la saisie proposait de créer un double.
- Correction : `exHit`, `exNoms` (`app.js`) : le nom français et le nom affiché ; pareil pour les notes du carnet montrées dans la fiche d'un exercice (`86_saisie.mjs`). Test : `t16.py`, étape AK.

### B-081 Renommer un exercice dans « Modifier la liste » effaçait les séries tapées et coupait l'historique [corrigé v9.3.0] [test]
- Où : `app.js` (champ d'un nom dans la liste de la saisie), en 9.2.1 et avant. Mesuré : séries 12 et 11 perdues, 56 séances passées restées à l'ancien nom, absent de la liste.
- Correction : `lbRenList` (`79_lib.js`) renomme partout, comme la fiche ; `fmRen` garde les séries en cours de saisie ; « Annuler » remet tout sauf ce qui a été tapé depuis. Test : `t16.py`, étape AJ.

### B-082 Anglais : objectif, record, catégorie, défi du mois et unité de stock enregistrés sous le nom traduit [corrigé v9.3.0] [test]
- Où : listes déroulantes dont les choix n'avaient pas de valeur propre : la traduction changeait donc aussi ce qui était enregistré ; en 9.2.1 et avant. Un objectif « Pull-ups » ne suivait aucune séance de Tractions ; une catégorie « Body weight » naissait à côté de « Poids du corps ».
- Correction : `trNode` (`95_i18n.js`) garde la valeur française du choix avant de traduire (une seule correction pour les cinq listes) ; données existantes réparées par `exFix`. Test : `t16.py`, étape AK.

### B-083 Programme : un exercice tapé à la main coupait son historique en deux [corrigé v9.3.0] [test]
- Où : `plRead`, `plAddX` (`67_plan.js`), en 9.2.1 et avant : « tractions » restait tel quel dans le programme, puis dans les séances.
- Correction : `exOf` ; champs et propositions sous le nom affiché (`exOpts`), aussi pour l'EMOM, la pyramide, la variante, le remplacement et le défi. Tests : `t16.py`, étapes AJ et AK.

### B-084 Renommer : les défis ne suivaient jamais, et une séance en cours arrêtait tout au milieu [corrigé v9.3.0] [test]
- Où : `lbRename` (`79_lib.js`), depuis la 8.7. Cause : un point-virgule manquant collait deux lignes ; sans séance en cours la ligne des défis était sautée, avec une séance en cours elle provoquait une erreur (« S.run.ex.forEach(...) is not a function ») : renommage à moitié fait, fiche bloquée ouverte.
- Correction : point-virgule ; défi du mois, défis passés, EMOM et résultats de minuteur suivent aussi ; corriger seulement un accent ou une majuscule est possible (avant : « existe déjà »). Règle `no-unexpected-multiline` ajoutée au contrôle `code` : c'était le seul endroit de l'appli. Test : `t16.py`, étape AJ.

### B-085 « l'ours » tapé sur un iPhone ne trouvait pas « l'ours » [corrigé v9.3.0] [test]
- Où : `norm` (`app.js`), en 9.2.1 et avant : le clavier de l'iPhone écrit une apostrophe courbe ; « l sit » ne trouvait pas non plus « L-sit ». Un double était proposé.
- Correction : apostrophes, tirets et espaces ne comptent plus (sauf entre deux chiffres), œ vaut oe : `norm`, `mots`, `exK`. Test : `t16.py`, étape AJ.

### B-086 Note de plus de 20 000 caractères coupée à l'ouverture suivante, sans le dire [corrigé v9.3.0] [test]
- Où : `notesLoad` (`64_notes.js`), en 9.2.1 et avant : le champ n'avait pas de limite, l'ouverture si.
- Correction : `NBMAX` (100 000), la même limite au clavier et à l'ouverture. Test : `t16.py`, étape AJ.

### B-087 Listes coupées sans le dire [corrigé v9.3.0] [test]
- Où, en 9.2.1 et avant : bilans (8 exercices, 10 performances, 8 muscles), leur PDF (12, 14, 10), rapport du coach (15, 18), « Comparer deux périodes » (10), EMOM dans Stats (6), consignes d'une fiche (12), image partagée, recherche (60), notes d'un exercice (4), aliments d'une phrase (20) ; et les favoris de nutrition au-delà de 12 : le plus ancien disparaissait à l'ouverture suivante (`nutLoad`, `62_nutri.js`).
- Correction : PDF complets ; à l'écran, le reste s'ouvre sous « +N autres » (`plusL`, `81_bilan.js`) ; favoris sans limite ; image partagée : « +N autres » à la dernière ligne (`shLig`) ; recherche : « 60 premiers sur N ». Test : `t16.py`, étape AJ.

### B-088 Petit écran et grand texte : deux textes serrés [corrigé v9.3.0] [test]
- Où : écran de 320 px, texte à 125 % : « Comment c'était ? » plus large que sa place (saisie) ; en anglais, la date collée à « Day without doses » (historique des compléments).
- Correction : `90_v93.css`. Trouvé et revérifié par `dev/tools/robot.py`.
- Suite (2026-12-26) : le nom d'un record battu était coupé en plein mot dans l'écran « Nouveau record » (« Rapprochement / s » à 320 px, ou en grand texte jusqu'à 375 px) : titre un peu plus petit sur ces écrans (`61_ui.css`).

### B-089 Le flocon d'un titre sur l'icône voisine, un nom très long hors de sa puce [corrigé v9.3.0] [test]
- Constat (robot, dernier passage) : à 360 px, largeur la plus courante sur Android, l'emblème de saison du titre « Historique » (Compléments) se posait sur l'icône du calendrier. Un nom de plus de 25 lettres sans espace sortait de sa puce dans la liste des exercices, et la feuille devenait plus large que l'écran.
- Correction : plus d'emblème sur un titre qui partage sa ligne avec un bouton ou une date (`.sp7lh`) ; à côté d'un nombre, il garde sa place dans la rangée (`.st9h`) ; un nom trop long passe à la ligne dans toutes les puces (`90_v93.css`).
- Angle mort du contrôle, corrigé aussi : `lisible` ne vérifiait l'emblème que pour les titres déjà à l'écran, et seulement en son milieu ; il va maintenant à chaque titre. Deux passages à 360 px ajoutés, et le nom de 60 lettres est aussi dans la liste des exercices. Deux versions abîmées dans `epreuve.py`.

### B-090 Exercices de salle ajoutés à la main, mal devinés d'après leur nom [corrigé v9.3.0] [test]
- Où : `EXDB` (`app.js`), `lbTy`, `lbEq` (`79_lib.js`), en 9.2.1 et avant : le nom était comparé à des bouts de mots. « développé » contient « velo », « machine » contient « chin » (chin-ups).
- Constat : « Machine pectoraux » passait pour des tractions (image, conseils « menton au-dessus de la barre », dos et biceps dans « Muscles travaillés », « +50 kg » de lest, charge totale avec le poids du corps) ; tous les « Développé… » étaient du cardio, « Développé nuque » avait les conseils du vélo ; « Tirage vertical », « Hip thrust », « Écartés »… affichaient un lest ; beaucoup de noms courants n'avaient aucun muscle ; « Remplacements possibles » disait « Même mouvement » entre des exercices sans rapport.
- Correction : des mots entiers (`EXDB`, `LBN`), plus de noms connus en français et en anglais ; un nom inconnu n'a plus de type (sa charge s'affiche telle quelle) au lieu de « poids du corps » ; « Tractions L-sit » et « Dips sur chaise » créés en répétitions (`REPS_RE`).
- Fiches déjà enregistrées : l'ancien formulaire enregistrait aussi « Poids du corps » et « Aucun » cochés d'office, et ce qui était mal deviné. `lbFix`, au démarrage, oublie ce qui contredit le nom, jamais ce qui a pu être choisi (« Squat » au poids du corps, « Dos » pour une machine, « Pull over » à la barre fixe) ; `lbSave` ne garde plus que ce qui est choisi (`lbDev` : ce que l'appli devine sans la fiche ; `k` : fiche enregistrée depuis la 9.3).
- Test : `t16.py`, étape AL (153 noms ; avant la correction, aucun des contrôles de l'étape ne passait) ; `chiffres.py` tire aussi des exercices de salle ; huit versions abîmées dans `epreuve.py`.

### B-091 Dictée : la charge perdue quand « lesté » est dit sans « kilos » [corrigé v9.3.0] [test]
- Où : `61_voix.mjs`, en 9.2.1. « Dips lestés 3 fois 6 à 20 » donnait 3 × 6 sans les 20 kg, sans le dire (« 6 à 20 » compris comme une fourchette) ; pareil pour « machine … à 50 » (B-090).
- Correction : « lesté », avant ou après le nom, ou dans le nom de l'exercice, dit que « à 20 » est une charge ; « tractions 8 à 10 » reste une fourchette. Test : `t16.py`, étape AL.

### B-092 Version anglaise : des petits textes restaient en français [corrigé v9.3.0] [test]
- Où, en 9.2.1 et avant : « hier » et « aujourd'hui » seuls (carte des records), « Test max enregistré ! » et les noms d'exercices de ce message, « Objectif atteint ✓ », « J-5 » (objectif avec une date), « +2 séances » (bilan du mois), « +5 kg de lest par rapport à la dernière fois » (résumé de séance), « 3 restants · fin 10:45 » (petit minuteur), les marches de la pyramide, « Ma note », « Ma pyramide », « Ex. Dips », « Automatique (…) » (voix), « Fin de l'échauffement à 10:45:30 », « Supprimer … » lu par VoiceOver, « Erreur : … », « Format : … » lu par VoiceOver, « Défi lancé : 40 secondes de l-sit ».
- Cause : la clé du dictionnaire gardait un émoji que l'appli n'affiche plus ; ou un mot seul, ou une phrase composée avec une valeur, n'avait pas de clé. Le contrôle comparait les textes complets du code à une copie des règles de traduction, plus tolérante que l'appli.
- Correction : 26 clés ajoutées (`94_dict.js`), `trS` autour des noms du message (`72_tests.mjs`).
- Contrôle `textes` refait : `i18n_static.py` demande maintenant à l'appli elle-même de traduire les 2 506 textes complets, puis les 1 353 phrases composées du code (`dev/tools/phrases.js` les reconstruit, branche par branche, et met des valeurs réelles dans les trous) ; refusé si un mot seulement français reste, ou la ponctuation française quand tous les mots existent aussi en anglais (« Format : Dips »). Le robot reçoit la même liste de mots. Il passe de 45 s à 13 s (les clés sans émoji étaient recalculées à chaque texte). Trois versions abîmées de plus dans `epreuve.py` ; `t16.py`, étape AG.
- Suite, trouvée par le robot le 2026-12-26, présente en 9.2.1 : dans le formulaire d'un complément en anglais, la quantité par jour restait en français pour toutes les unités (« Per day · 3 × 12 gélules = 36 gélules »). Une phrase par quantité maintenant, écrite à un seul endroit au lieu de deux (`spDayT`, `63_suppv.js`) ; « 1 dose » disait « 1 scoop » et « 2 doses » disait « 2 doses » : « dose » partout. `t16.py`, étape AM, les 11 unités ; une version abîmée dans `epreuve.py`.
- Suite, trouvée le même jour en relisant tous les textes que l'appli crée elle-même et garde dans le carnet, présente en 9.2.1 : en anglais, une nouvelle séance de programme s'appelait « Séance A », le défi proposé « 100 tractions en une séance », le réglage EMOM « 10 rép. », le rappel à l'écran disait « 2 gélules », et le menu d'un exercice et « Remplacer » gardaient son nom français. Ces noms passent maintenant par `trS` au moment où ils sont créés (`plTs` dans `67_plan.js`, `81_defi.js`, `app.js`, `63_suppn.js`, `79_lib.js`). Vu en même temps : retirer la première séance puis en ajouter une donnait deux « Séance B » ; `plTs` prend la première lettre libre. Un nom déjà enregistré en français par une version précédente reste tel quel : il fait partie des textes de la personne. Cause du retard : le robot ne lisait pas les textes marqués « écrits par la personne » (classe `notr`) ni les champs déjà remplis ; il les lit maintenant et ne tolère que ce que le carnet de départ contenait. `t16.py`, étape AM ; une version abîmée dans `epreuve.py`.
- Suite, trouvée par le robot le même jour, présente en 9.2.1 : la liste de Nutrition disait « 1 plate », mais la fiche de l'aliment ouvrait avec « 1 assiette » et le nom français. Les cases montrent maintenant la même chose que la liste ; pas touchées, elles restent enregistrées telles quelles (`eqLu`, `62_nutri.js`). « Spaghetti bolognese », « lasagna » et « cereal » sont reconnus, et « the » n'est plus pris pour du thé (`62_nutri9.js`). `t16.py`, étape AK ; une version abîmée dans `epreuve.py`.

### B-093 « Défi de octobre », « Test max de avril », « La séance de Émilie » [corrigé v9.3.0] [test]
- Où : `40_home6.js`, `50_rewards6.js` (accueil, trois mois par an : avril, août, octobre), `85_share6.js` (images à partager : séance, semaine, mois, record), `app.js` (titre du PDF), `61_seance9.js`, en 9.2.1 et avant.
- Cause : « de » collé au mot suivant sans regarder sa première lettre ; seul le bilan du mois le faisait.
- Correction : `deMot` (`app.js`), une seule fonction pour tous : « d'octobre », « d'Émilie », « d'Yves », mais « de Yann », « de Hip thrust ». Test : `t16.py`, étape AM (accueil un 5 octobre et textes dessinés sur les images, en français et en anglais) ; une version abîmée dans `epreuve.py`.

### B-094 Ajouter ou retirer une prise d'un complément changeait tous les jours passés [corrigé v9.3.0] [test]
- Où : `spDay` (`63_supp.js`), `spSave` (`63_suppv.js`), depuis la v7.5. La règle du module (« Le passé ne bouge jamais ») n'était pas tenue pour les moments de prise.
- Constat : prise matin et soir, tout coché depuis dix jours ; on ajoute « Midi » : chaque jour passé montre « midi pris, soir oublié » et la régularité tombe de 100 à 67 %. Les prises déjà cochées aujourd'hui changeaient aussi de moment.
- Cause : une prise notée est rangée par numéro (1re, 2e…) et les jours passés étaient relus avec la liste de moments du jour.
- Correction : les moments d'avant sont gardés avec leur dernier jour (`tkh`, `spTk`) ; les prises cochées aujourd'hui suivent leur moment (`spTkChg`) ; une prise notée dont le moment est retiré reste dans l'historique et reprend sa place si on le remet.
- Limite : un changement fait avant la 9.3 ne peut pas être réparé (l'ancienne liste n'était pas gardée). Test : `t16.py`, étape AO, avec la vraie fiche et une réouverture ; une version abîmée dans `epreuve.py`.

### B-095 Renommer un exercice pouvait effacer des séries [corrigé v9.3.0] [test]
- Où : `lbRename` (`79_lib.js`), en 9.2.1 et avant. Cas rare : le nouveau nom est celui d'un exercice retiré de la liste, et une même séance contient les deux ; les séries de l'exercice renommé disparaissaient de cette séance.
- Correction : cette séance garde l'ancien nom et toutes ses séries ; les autres suivent. Test : `t16.py`, étape AO ; une version abîmée dans `epreuve.py`.

### B-096 Records : un coin de page effacé dans WebKit [corrigé v9.3.0] [test]
- Où : `.jkt>svg` (`71_v73.css`), Progrès > Records, depuis la v7.3. L'ombre posée sur le dessin de la veste des badges efface un rectangle de 44 × 56 px bien plus haut dans la page : le coin gauche de la carte « Test max du mois » et le « T » du titre (thème Hiver), le coin en haut à gauche de l'écran (thème Été).
- Preuve : captures dans WebKit sous Linux, avec et sans l'ombre. Chromium dessine bien : rien ne le montrait avant. Pas confirmé sur un vrai iPhone.
- Correction : ombre retirée (la veste a déjà son contour ; aucune différence visible en thème sombre, presque rien en thème clair). Reste une lueur du même genre, autour de l'anneau de la semaine quand l'objectif est atteint (`.ring.full`, `61_ui.css`) : regardée dans WebKit à trois hauteurs de page, elle n'efface rien.
- Test : `dev/tools/webkit.py` compare les points d'un noir absolu des 62 écrans avec Chromium ; une version abîmée dans `epreuve.py` (l'ombre remise).

### B-097 Une explication se dépliait toute seule et poussait les boutons [corrigé v9.3.0] [test]
- Où : `helpify` (`30_ui6.js`), en 9.2.1 et avant. Les longues explications sont rangées derrière un « i », mais seulement à l'ouverture d'une page. Une carte redessinée ensuite les montrait en entier : « Mes données » quand la sauvegarde automatique se termine (« Exporter » descendait de 90 px sous le doigt), Skills (étape touchée), Records (« Noter décembre »), Préparation, Conseils, Personnage.
- Trouvé en comparant les images de WebKit et de Chromium : la sauvegarde ne finissait pas au même moment.
- Correction : le guetteur de `59_mobile9.js`, qui voit déjà passer tout ce qui est redessiné, range aussi les explications ; une explication ouverte par la personne reste ouverte. Valable pour toutes les cartes, présentes et futures.
- À l'inverse, une consigne ou un résultat seul dans sa zone reste toujours visible (`data-h` dans le texte source) : « Entre ta charge de travail… » (Préparation, caché dès l'ouverture en 9.2.1 : la zone paraissait vide), « Entre ton poids du corps… » (Minuteurs, Lest), historique des sauvegardes vide, ligne de chaque objectif.
- Test : `t16.py`, étape AP ; règles du robot après chaque toucher (« explication dépliée toute seule », « message caché, sa zone paraît vide ») ; deux versions abîmées dans `epreuve.py`.

### B-098 « J'ai un code » pouvait remplacer tout le carnet sans demander [corrigé v9.3.0] [test]
- Où : Réglages, « Revoir l'introduction », puis « J'ai un code de transfert » (`onbCode`, `importCode`, `90_settings6.js`), en 9.2.1 et avant. L'écran est prévu pour un téléphone neuf ; revu sur un téléphone déjà utilisé, il remplaçait tout, sans question ni « Annuler » (75 séances devenaient 2). Il ne restait que l'historique des sauvegardes.
- Correction : si le téléphone a déjà servi, même aperçu que pour tout import (`bkFromText`) : « Fusionner » par défaut, « Remplacer » confirmé. Sur un téléphone neuf, rien ne change.
- Test : `t16.py`, étape AQ ; une version abîmée dans `epreuve.py`.

### B-099 « Copier mon code » disait « copié » sans avoir copié (iPhone) [corrigé v9.3.0] [test]
- Où : assistant « Nouvelle icône » (`icoWizard`, `90_settings6.js`), en 9.2.1 et avant. Le code était préparé après le toucher ; Safari refuse une copie faite après une attente, et la solution de secours disait « Code copié ✓ » sans regarder le résultat. L'étape suivante demande de coller ce code, la dernière de supprimer l'ancienne icône.
- Correction : code prêt avant le toucher, `copyTxt` rend vrai seulement si c'est copié ; sinon le code s'affiche, à copier à la main. Refus de Safari simulé, pas vu sur un vrai iPhone.
- Test : `t16.py`, étape AQ ; une version abîmée dans `epreuve.py`.

### B-100 Un partage annulé comptait comme une sauvegarde faite [corrigé v9.3.0] [test]
- Où : « Exporter » (`bkExport`, `15_backup.js`) et « Exporter avec un mot de passe » (`89_crypt.mjs`), en 9.2.1 et avant : fenêtre de partage ouverte puis fermée, « Dernier fichier exporté : aujourd'hui » s'affichait, et le rappel mensuel se taisait. Même chose pour l'agenda des compléments (« À jour » sans rien d'ajouté, `spIcsOpenA`).
- Correction : `shareFile` rend vrai seulement si le fichier est parti ; `bkSorti` note la date dans ce cas seulement.
- Test : `t16.py`, étape AQ ; une version abîmée dans `epreuve.py`.

### B-101 Changer la date d'une mesure effaçait les autres mesures du jour d'arrivée [corrigé v9.3.0] [test]
- Où : `mzWrite` (`66_mesures.js`), Progrès > Mesures, en 9.2.1 et avant. Un poids du 10 déplacé au 12 effaçait le tour de taille noté le 12, sans message ni « Annuler ».
- Trouvé en relisant tous les endroits du code qui retirent ou remplacent une donnée (150 passages).
- Correction : seule la même mesure est remplacée, le reste du jour d'arrivée est gardé ; si une valeur est remplacée, le bandeau le dit et « Annuler » la rend.
- Test : `t16.py`, étape AQ ; une version abîmée dans `epreuve.py`.

### B-102 Bouton « i » touché : l'explication s'ouvrait jusqu'à trois écrans plus bas [corrigé v9.3.0] [test]
- Où : `helpify` (`30_ui6.js`), en 9.2.1 et avant : le « i » allait toujours sur le premier titre de la carte. Onze explications s'ouvraient de 350 à 1 550 px plus bas (Skills, Conseils, Préparation, Mes données, Apparence, Accueil, Personnage, repos de la Pyramide) : on touchait, rien ne semblait se passer. Dans Préparation, il était même posé sur « 5 min de vélo ».
- Trouvé en regardant pourquoi le robot signalait un « i » collé à un texte.
- Correction : le « i » va sur le titre juste au-dessus de son texte ; la consigne des Skills est passée au-dessus des étapes et celle des repos de la Pyramide au-dessus des tranches (`rangesHtml`) ; un texte dans un volet déjà ouvert et le nombre de semaines sans allègement restent visibles. Le « i » est aligné sur le titre (il était 6 px trop haut et décalait le titre), et son rond, ouvert, ne mord plus sur les textes voisins (`90_v93.css`).
- Vu en même temps : « Ouvrir les programmes » et « Ouvrir le carnet » étaient des boutons tout plats, 22 px de haut et soulignés (`a.btn`).
- Test : `t16.py`, étape AP (25 « i » sur 13 pages, distance mesurée ; aucun lien en forme de bouton sous 40 px) ; deux versions abîmées dans `epreuve.py`.

### B-103 Texte tapé perdu si l'appli était quittée avant de sortir de la case ; « Mon carnet » gardait l'ancienne note [corrigé v9.3.0] [test]
- Où, en 9.2.1 et avant : la note d'un exercice (sa fiche, ouverte depuis « Mon carnet » ou Exercices), la charge de travail de Préparation, les répétitions et l'exercice de l'EMOM, l'exercice de la Pyramide (`app.js`).
- Preuve : sur la version publiée 9.2.1, taper puis quitter l'appli sans toucher ailleurs : les quatre textes essayés étaient perdus. Une note corrigée depuis « Mon carnet » était bien écrite avec « OK », mais la liste derrière la fiche montrait l'ancien texte jusqu'au passage suivant sur la page.
- Cause : l'écriture attendait que la case soit quittée ; fermer une feuille ne redessine pas la page derrière.
- Correction : `tard` (`59_mobile9.js`) écrit une demi-seconde après la dernière lettre, et tout de suite si l'appli passe en arrière-plan ; `noteFiche` (`64_notes.js`) écrit la note et redessine la liste.
- Le robot ne voyait ni l'un ni l'autre : il tape maintenant sans quitter la case, vérifie que c'est écrit, puis la quitte ; et après chaque changement il compare la page affichée à ce qu'elle montre quand on y revient (`perime`, `robot.py`).
- Suite (2026-12-26), trouvée par ce même contrôle : « Dupliquer » un exercice (Exercices, fiche, « Autres actions »), puis fermer la fiche sans rien changer : la copie était bien enregistrée, mais absente de la liste jusqu'au passage suivant. La liste est redessinée tout de suite (`79_lib.js`). Prouvé avant et après sur la même suite de touchers.
- Test : `t16.py`, étape AQ ; trois versions abîmées dans `epreuve.py`.

### B-104 Fiche fermée en touchant à côté : ce qui était tapé disparaissait sans un mot [corrigé v9.3.0] [test]
- Où, en 9.2.1 et avant : les fiches qui ont un bouton « Enregistrer » (complément, exercice, poids, mesure, défi, objectifs de nutrition, aliment, récupération). Un doigt à côté, la feuille tirée vers le bas ou le bouton retour d'Android : tout était à refaire. L'éditeur de programme, lui, gardait son brouillon, mais la page ne proposait « Reprendre » qu'au passage suivant : la modification semblait perdue.
- Trouvé par le robot (`perime`), sur l'éditeur de programme ; les autres fiches ont été essayées ensuite une par une sur la 9.2.1 publiée : tout était perdu, sans message.
- Correction : `gFerme` (`app.js`) : si quelque chose a été changé, « Pas encore enregistré · Reprendre » rouvre la fiche telle quelle ; rien n'a changé, ou « Annuler » touché exprès : aucun message. Programme : la page derrière montre tout de suite « Reprendre » (`67_plan.js`), et « Annuler » efface aussi ce bandeau.
- Vu en même temps, par le nouveau contrôle `muet` : six champs sans nom pour un lecteur d'écran (cycle ON / OFF d'un complément, dates de « Comparer deux périodes »).
- Test : `t16.py`, étape AR ; deux versions abîmées dans `epreuve.py`.

### B-105 Bilan du mois : des barres sans date, dont la somme ne tombait pas sur le nombre de séances [corrigé v9.3.0] [test]
- Où : `bilHtml` (`81_bilan.js`), feuille « Bilan », depuis la v8.3. Sous « Régularité », des barres 2, 2, 5, 3 sans aucune légende : rien ne disait que ce sont des semaines, ni que la première commence le 30 novembre (12 séances dans les barres, « 11 séances » en haut).
- Correction : même graphique que « Régularité » dans Stats (`grBars`, `68_graph.mjs`) : date du lundi sous chaque barre, trait de l'objectif, semaines sous l'objectif plus claires, et toucher une barre dit laquelle (« 2 séances, semaine du 30 novembre »). C'était le dernier graphique fait à part.
- Trouvé en relisant une à une les captures de Progrès, pas par un contrôle : tous mesuraient les textes présents, aucun ne disait qu'il en manquait un. Test : valeurs, dates et teintes comparées au calcul indépendant (`dev/tools/chiffres.py`), `t16.py` étape V1 ; deux versions abîmées dans `epreuve.py`.

### B-106 Calendrier des compléments : légende fausse, changement de dose jamais affiché [corrigé v9.3.0] [test]
- Où : `63_suppv.js` et `spNext` (`63_supp.js`), depuis la v7.5. Au mois, la légende montrait toujours les cinq mêmes signes : « Reprise » en rond alors que c'est un trait, et rien pour « pris en partie », « rien de pris » et « à prendre », les plus fréquents. Un changement de dose programmé n'apparaissait dans aucun calendrier le jour même, et celui du lendemain manquait dans « Prochains changements ». En grand texte, le point du jour se posait sur le chiffre.
- Correction : `SPLG` : la légende montre exactement les signes affichés ce mois-là ; l'état du jour est aussi dit au lecteur d'écran ; la nouvelle dose se voit au mois, à la semaine et au jour ; le point est sous le chiffre.
- Test : `t16.py`, étape N4 ; deux versions abîmées dans `epreuve.py` ; mois avec cycle, pause et changement de dose mesuré dans les 12 thèmes (`lisible.py`, `r-mois`).

### B-107 Rangées qui défilent : rien ne montrait la suite, et le choix touché sortait de l'écran [corrigé v9.3.0] [test]
- Où : les huit rangées de puces de l'appli (filtres de Compléments, Carnet et Mesures, saisie rapide de Nutrition, skills, thèmes, couleurs et tailles de texte dans Apparence), depuis la v7.2. Selon la largeur du téléphone, la dernière puce visible s'arrêtait pile au bord : à 390 px, rien ne disait qu'il y avait d'autres thèmes ni la saison « Hiver » ; à 430 px, deux onglets de Compléments restaient cachés. Dans le calendrier et l'historique des compléments, le filtre touché en bout de rangée repartait hors de l'écran.
- Correction, au même endroit pour toutes (`RANG`, `rgBd`, `rang`, `59_mobile9.js`) : le bord s'estompe du côté où il reste quelque chose, et toute rangée redessinée montre son choix actif (`rowSel` n'est plus à appeler écran par écran).
- Vus en même temps : quatre titres qui se déplient sans aucune marque (« Code de transfert », « Terminés », « Modifications des programmes », « Plus d'options ») ont maintenant une flèche ; dans Réglages > Langue, « Français » et « English » sont l'un sous l'autre ; « 120 g » ne se coupe plus entre le chiffre et le g.
- Test : deux contrôles ajoutés à `large()` (`lisible.py`), pour tous les écrans et toutes les largeurs ; `t16.py`, étape N4 ; trois versions abîmées dans `epreuve.py`.

### B-108 Horloge du téléphone changée : plus de sauvegarde automatique, boutons muets, appli figée [corrigé v9.3.0] [test]
- Où : `15_backup.js`, `once9` (`59_mobile9.js`), appui long (`30_ui6.js`, `67_plan.js`, `70_stats6.js`), en 9.2.1 et avant.
- Effet : horloge avancée (certains jeux s'y prêtent) puis remise à l'heure : aucune sauvegarde automatique jusqu'à cette date, sans rien dire ; « Dernier fichier exporté : il y a -400 jours » ; après une perte de données, la sauvegarde proposée était celle datée de l'an prochain, pas la dernière. Horloge reculée pendant l'usage : les corbeilles ne répondaient plus ; après un appui long, plus aucun toucher de l'appli.
- Correction : une date à venir compte pour rien (`bkT`) ; les délais se mesurent avec `performance.now()`, qui ne dépend pas de l'horloge.
- Test : `surete.py`, cas `horloge` (quatre contrôles, tous en échec avant la correction) ; quatre versions abîmées dans `epreuve.py`.

### B-109 Fusionner une sauvegarde plus ancienne abîmait un carnet qui avait vécu depuis [corrigé v9.3.0] [test]
- Où : `bkMerge` (`15_backup.js`), « Fusionner » (choix coché d'avance à l'import) et deux fenêtres ouvertes, en 9.2.1 et avant.
- Effet : un objectif atteint depuis revenait en double, « pas atteint » ; un programme changé avait deux séances prévues par jour ; un programme arrêté revenait avec ses séances ; un aliment renommé comptait deux fois ; un exercice changé de groupe était listé deux fois ; un exercice en secondes revenait en répétitions.
- Correction : les séances prévues suivent la version du programme qui est gardée, la plus récente (`bkPlan`) ; objectifs et défis du mois reconnus par ce qu'ils visent (`bkCible`) ; aliments reconnus par leur heure ; mes aliments et mes repas réunis par identifiant.
- Test : `surete.py`, cas `fusion` : 42 changements faits un par un, et fusionner la sauvegarde d'avant ne doit rien changer (cinq se faisaient abîmer en 9.2.1) ; neuf cas de programme ; cinq versions abîmées dans `epreuve.py`.

### B-110 Exercice renommé : la fusion écrasait les séances corrigées depuis, sans rien dire [corrigé v9.3.0] [test]
- Où : `exIdAlign` (`13_exid.mjs`), depuis la v8.7 ; rejoué par les vrais écrans sur la 9.2.1.
- Cause : pour suivre le nouveau nom, la sauvegarde était renommée elle aussi, et renommer date chaque séance d'aujourd'hui : ses vieilles séances passaient pour les plus récentes et remplaçaient les corrections (note et séries perdues). Autre effet, deux fenêtres ouvertes : exercice renommé dans l'une pendant une saisie dans l'autre, historique coupé en deux noms.
- Correction : les séances de la sauvegarde gardent leurs dates ; `revJoin` (`14_sur.mjs`) reconnaît aussi un exercice renommé.
- Test : `surete.py`, cas `fusion` et `fenetres` ; deux versions abîmées dans `epreuve.py`.

### B-111 Téléphone neuf : une sauvegarde importée perdait les réglages et cachait Nutrition et Compléments [corrigé v9.3.0] [test]
- Où : `bkPreview` (`15_backup.js`), en 9.2.1 et avant ; rejoué par les vrais écrans. « Fusionner », coché d'avance, garde les réglages de ce téléphone : thème, taille du texte, objectif de la semaine et minuteurs repartaient de zéro ; Nutrition et Compléments, masqués au départ, le restaient avec leurs données dedans, rappels compris.
- Correction : rien de noté sur le téléphone (`bkVide`) = un seul bouton, « Restaurer », et tout revient, réglages compris. Quelque chose de déjà noté = les deux choix comme avant, mais une page facultative jamais utilisée ici revient si la sauvegarde la montre.
- Test : `surete.py`, cas `neuf` (dont : la moindre chose créée ici, même un minuteur, redemande comment importer) ; trois versions abîmées dans `epreuve.py`.

### B-112 iPhone, appli pas installée : l'effacement possible par Safari n'était pas dit, et l'appli installée repartait de zéro [corrigé v9.3.0] [test]
- Où : `showOnb` (`app.js`), `instFin` (`74_install.js`), en 9.2.1 et avant. Safari efface ce qu'un site garde sur l'iPhone après 7 jours d'utilisation de Safari sans toucher ce site, sauvegardes automatiques comprises ; un site mis sur l'écran d'accueil n'est pas concerné (https://webkit.org/tracking-prevention/). C'est le cas d'un ami qui essaie avec le lien. L'appli ne le disait que dans la page Confidentialité ; l'introduction disait même « Tes séances restent sur ce téléphone ». Et ce qui est noté dans Safari ne suit pas dans l'appli installée : rien ne prévenait.
- Correction, iPhone pas installée seulement (`instRisk`, `instWarn`) : dit dans l'introduction, dans le résumé de séance et dans « Mes données », avec « Installer l'appli » ; rappel à l'ouverture, une fois par semaine au plus (`bkNudge`) ; à la fin de l'installation, « Emporte ce que tu as noté » copie le code de transfert (`codeBtn`, commun avec la nouvelle icône) à coller dans l'appli installée. Rien de noté : rien n'est affiché.
- Test : `surete.py`, cas `navigateur` (le chemin réel, de Safari à l'appli installée ; jamais sur Android ni dans l'appli installée) ; écran `r-emporter` dans `lisible.py` ; six versions abîmées dans `epreuve.py`. Simulé dans Chromium : l'effacement par Safari lui-même n'est pas rejoué.

### B-113 Une feuille ouverte depuis une autre s'affichait au milieu ou tout en bas, titre caché [corrigé v9.3.0] [test]
- Où : `openSheet` (`app.js`), en 9.2.1 et avant : la boîte des feuilles gardait la position de la précédente, même fermée. Mesuré en 390 × 844, bilan du mois lu jusqu'en bas : « Comparer deux périodes » s'ouvre 1 113 px sous son titre, « Modifier la fiche » 878 px. Pareil pour la fiche d'un exercice ouverte depuis une autre (`showGuide` remplissait la feuille à la main), pour le choix d'exercices rouvert (`s9Pick`, champ de recherche caché), pour l'introduction et les étapes d'installation en grand texte sur un petit écran.
- Correction : une autre feuille s'ouvre en haut ; la même, redessinée (même titre), ne bouge pas. `showGuide` passe par `openSheet` ; un « Reprendre » affiché s'en va donc aussi quand elle s'ouvre (il restait à l'écran et ne faisait plus rien). `showOnb`, `instRender` et `instFin` : chaque étape s'ouvre en haut.
- Test : `robot.py` lit chaque feuille jusqu'en bas avant de la fermer et refuse une feuille ouverte au milieu ; `surete.py`, cas `navigateur`, pour l'introduction et les étapes ; deux versions abîmées dans `epreuve.py`.

### B-114 Vidéo d'une séance : « Création de la vidéo… », puis plus rien sur un téléphone qui la refuse [corrigé v9.3.0] [test]
- Où : `sessAnim` (`85_share6.js`), en 9.2.1 et avant. Quand l'enregistreur vidéo existe mais refuse de démarrer (`rec.start` lève `NotSupportedError`), l'erreur arrivait dans une attente que rien ne surveillait : la feuille se fermait, le message restait, rien ne suivait. Les autres refus donnaient déjà l'image à la place.
- Correction : tous les refus passent par le même endroit, « Vidéo impossible sur cet appareil : voici l'image. »
- Test : `t16.py`, étape B12b (« vidéo refusée par le téléphone »), refusé sur la version d'avant la correction, bon après ; vu par le robot dans WebKit, qui n'a pas d'encodeur vidéo ici. Pas su si un vrai iPhone est concerné.

### B-115 Réglages : un long prénom coupé en deux en très grand texte [corrigé v9.3.0] [test]
- Où : `.prof6` (`62_feat.css`), écran de 320 px, texte à 150 % : « Maximilien » passait à la ligne avant sa dernière lettre, vu dans WebKit.
- Correction : la taille du prénom suit la largeur de l'écran au-delà d'un certain point.
- Test : `webkit.py` (écran `reglages`, noms longs).

### B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test]
- Où : `renderTests` (`app.js`), Progrès > Records, en 9.2.0 et avant.
- Preuve : signalé par le propriétaire avec une capture (13 / 50 / 25 tapés, puis effacés).
- Cause : les boutons Tractions / Pompes / Dips sous les champs (choix de la courbe) redessinaient toute la carte avec les valeurs enregistrées.
- Correction : une seule rangée de noms (« n'en laisse que un ») : toucher une case montre sa courbe (`tstCurve`) sans redessiner les champs ; ce qui est tapé est gardé jusqu'à l'enregistrement, même si l'appli se recharge (`tstKeep`). Test : `voix921.py`. [obsolète depuis v9.3.0 : saisie et courbe séparées dans `72_tests.mjs`, `tstCurve` et `tstKeep` n'existent plus]

### B-023 Bandeau du bas : texte coupé sous le bouton [corrigé v9.2.1] [test]
- Où : `.snack` (`style.css`), en 9.2.0 et avant. « Pense à exporter une sauvegarde » passait sous « Exporter » sur 375 et 390 px.
- Correction : le texte passe à la ligne (`89_voix.css`). Vu sur les captures de `capsvoix.py`.

### B-018 Appli restée ouverte la nuit : la séance était datée de la veille [corrigé v9.2.1] [test]
- Où : `TK` (aujourd'hui), fixé une seule fois au démarrage dans `app.js`, en 9.2.0 et avant.
- Effet : sur iPhone, l'appli reste souvent en mémoire ; le lendemain, « Aujourd'hui », le calendrier, la nutrition et une nouvelle séance gardaient la date de la veille.
- Preuve : trouvé au tour complet du 2026-12-23, horloge avancée de 26 h (date du formulaire inchangée).
- Correction : `dayTurn` recharge la page au changement de jour (retour dans l'appli, ou contrôle chaque minute) ; jamais pendant un formulaire, une fenêtre, un champ actif ou un minuteur. Test : `tour921.py`.

### B-019 Réseau qui ne répond pas : l'appli installée restait blanche [corrigé v9.2.1] [test]
- Où : `sw.js`, réseau d'abord sans limite d'attente, en 9.2.0 et avant.
- Effet : dans une salle ou un sous-sol (le réseau accepte la demande sans répondre), plus de 20 s de page blanche alors qu'une copie est sur le téléphone. Le mode avion marchait.
- Correction : `rep` attend 2 s au plus puis sert la copie, mise à jour derrière ; une erreur 5xx du serveur sert aussi la copie. Test : `tour921.py` (réseau muet, 503, sans réseau).

### B-020 EMOM et pyramide encore comptés hors des records [corrigé v9.2.1] [test]
- Où : `goalCur` (objectifs), `chCur` (défi « répétitions en une série »), `bestIn` (il y a 3 mois), `bilBest` (bilans et PDF du coach), `anOver` (propositions du programme), image partagée, en 9.2.0. Suite de B-017. [obsolète depuis v9.3.0 : `bilBest` remplacée par `pfTop`, B-077]
- Effet : un EMOM de 81 dips marquait un objectif « 50 dips » comme atteint et donnait « 81 rép., progrès » dans le bilan ; l'image partagée écrivait « 9 × 5 » pour une pyramide 1→5→1.
- Correction : `noMax` partout où une meilleure série est cherchée ; `checkGoals` rouvre un objectif marqué atteint à tort ; `shPerf` écrit « EMOM 10 min · 81 rép. », « Pyramide 1→5→1 · 25 rép. », « 3 × 20–25 ». Un défi « total en une séance » compte toujours l'EMOM. Test : `tour921.py`.

### B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test]
- Où : `delSession` (`app.js`), en 9.2.0 et avant.
- Correction : le record venu de cette séance est corrigé (`s9RecFix`), « Annuler » remet la séance et le record. Test : `tour921.py`.

### B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test]
- Où : `autoRecs`, `progData`, `pfRows0` (toute série comptait pour le record de répétitions), en 9.1.0. [obsolète depuis v9.3.0 : `progData` n'existe plus]
- Preuve : signalé par le propriétaire (EMOM de 10 min à 81 rép. noté en série : record de dips passé de 25 à 81) ; reproduit par `dev/tools/mobile92/saisie92.py`.
- Correction : formats d'exercice (`perf[x].fm`), `noMax` exclut EMOM et pyramide des records, de la progression et des propositions ; correction après coup « C'était un EMOM ou une pyramide ? » (`s9RecAsk`, `s9RecFix`). Après : record revenu à 25, EMOM noté à 81 sans toucher au record.

### B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test]
- Où : `#kbNext` (« Suivant › / OK ✓ », `60_form6.js`), fixé en bas à droite au-dessus du clavier, en 9.1.0.
- Effet : il fallait fermer le clavier, toucher le bouton de l'appli, puis « Enregistrer » (signalé par le propriétaire).
- Correction : bouton retiré ; la touche du clavier du dernier champ devient « OK » (`enterkeyhint`), RIR/RPE et assistance sautés par Suivant (`tabindex`). Test : `saisie92.py` (bouton absent), t16.

### B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test]
- Où : sélecteur d'exercices du formulaire (`s9Pick`, `data-addx` dans `app.js`), en 9.1.0.
- Preuve : signalé par le propriétaire (« je suis obligé d'enregistrer la séance puis aller de remodifier la séance ») ; cause trouvée à la lecture : le mode « Modifier la liste » restait ouvert après « Terminé », la liste rouverte n'avait ni cases ni recherche.
- Correction : le mode se ferme à la sortie du sélecteur, l'exercice créé est ajouté tout de suite à la séance, bouton « Valider la liste ». Test : `saisie92.py` (coché, puis cochable après réouverture).

### B-014 Saisie d'un nombre avec une virgule française [corrigé v9.1.0-essai.1] [test]
- Où : champs `type="number"` de toute l'appli (séries, mesures, nutrition, programmes).
- Effet : un champ `type="number"` peut refuser « 72,5 » ou le lire comme vide selon le navigateur et la langue du téléphone [hypothèse : comportement connu des navigateurs, non reproduit sur un vrai téléphone] ; pas de touche « Suivant » vers le champ d'après [code].
- Correction : champs texte à clavier décimal (`inputmode="decimal"`), virgule acceptée et affichée (`m9Dec`, `59_mobile9.js`), valeur enregistrée 72.5 ; `enterkeyhint="next"`. Test : `p1.py` (5 téléphones simulés) et t16 (G, M).

### B-013 Éditeur de programme : le champ « Ajouter un exercice » sautait après chaque ajout [corrigé v9.1.0-essai.1] [test]
- Où : `plAct('addx')` (`67_plan.js`), en 9.0.0.
- Preuve : audit au toucher, 92 à 110 px de saut par ajout sur 5 tailles d'écran.
- Correction : la position du champ est gardée au pixel près (`scrollTop` corrigé après le redessin), plus de `scrollIntoView`. Après : 0 px sur les 5 tailles.

### B-012 Déplacer un exercice au doigt s'arrêtait aux cartes visibles [corrigé v9.1.0-essai.1] [test]
- Où : glisser-déposer du formulaire (`61_seance9.js`, en 9.0.0 ; ancien code retiré en 9.1) ; l'éditeur de programme n'avait que des flèches (7 à 8 touchers pour monter le dernier exercice).
- Effet : impossible d'amener le 1er exercice en dernier d'un seul geste quand la liste dépasse l'écran ; il fallait 5 touchers par le menu ⋯.
- Correction : `r9Drag` (`59_mobile9.js`) commun au formulaire et à l'éditeur : liste compacte pendant le geste, défilement automatique près des bords, geste interrompu = rien ne bouge ; la feuille ne se ferme plus en tirant une poignée (`sheetDrag`, `30_ui6.js`). Après : 1 geste, sur les 5 tailles.

### B-011 Le résumé de séance pouvait s'ouvrir par-dessus un nouveau formulaire [corrigé v9.0.0] [test]
- Trouvé pendant les essais de la 9.0 (pas en ligne avant).
- Où : `s9Sum` (`61_seance9.js`) : le résumé s'affiche 2,7 à 4,6 s après l'enregistrement.
- Effet : en rouvrant tout de suite un formulaire, le résumé le recouvrait.
- Correction : si une feuille est déjà ouverte (`#gsheet.open`, `#sheet.open`), un simple message remplace le résumé.

### B-010 Libellés de portions et « Partir de » jamais traduits en anglais [corrigé v9.0.0] [test]
- Où : portions de la base d'aliments (`58_foods.js`, 49 libellés, ex. « 1 œuf moyen », manquants depuis la 7.x) ; « Partir de » écrit par CSS (`content:attr()`), que la traduction ne voit pas.
- Correction : traductions ajoutées (`94_dict.js`) ; « Partir de » est maintenant un vrai texte (`.s9fl`). Contrôle : parcours complet en anglais (script temporaire de la session, non gardé).

### B-009 Langue néerlandaise retirée : utilisateurs basculés en anglais [corrigé v9.0.0] [test]
- Décision du propriétaire (2026-12-13) : garder français et anglais seulement. À l'ouverture, `S.lang==='nl'` devient `'en'` (`10_core6.js`). Vérifié avec de vraies données de la 8.8.3 réglée en néerlandais (script temporaire de la session, non gardé).

### B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test]
- Où (8.8.3) : `submitForm` (`app.js`) ne gardait que répétitions, charge, durée et assistance ; la fin du mode direct (`68_live.js`) aussi. Vérifié en rejouant la 8.8.3 : RPE 7 noté en direct, absent de la séance enregistrée. [obsolète depuis v9.0.0 pour `68_live.js` : fichier supprimé]
- Effet : l'effort noté disparaissait ; une séance modifiée perdait aussi son effort.
- Correction : `submitForm` garde `rpe` / `rir` et le type de série `t` (échauffement, dégressive, échec) ; les échauffements ne comptent pas dans le résumé (records). Une séance en direct en cours au moment de la mise à jour devient un brouillon avec son effort (`s9FromRun`).
- Tests : `dev/t16.py` (AA1, Q2) et migration réelle 8.8.3 → 9.0 (script temporaire de la session, non gardé : 23/23).

### B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test]
- Signalé par le propriétaire le 2026-11-30.
- Où : copie `sn` de chaque séance prévue (`plGen`) ; `plDrop` / `plRegen` ne recréaient que les séances futures jamais touchées ; `plPick` reprenait la copie d'une séance prévue proche.
- Effet : après modification du programme, les séances manquées, déplacées ou passées non faites gardaient les anciens exercices ; choisir « Séance A » dans le formulaire les reprenait.
- Correction : `plFresh` remet à jour toutes les séances prévues non faites (appelée par `plSave` et `plBoot`) ; `plPick` part toujours du programme actuel. Séances faites : copie gardée.
- Test de non-régression : section AD de `dev/t16.py` (échoue sur le code de la 8.8.2).

### B-006 Séance libre rattachée à tort à la séance prévue du jour [corrigé v8.8.2] [test]
- Où : `plOnSave` (`67_plan.js`).
- Effet : une séance encodée librement le jour d'une séance prévue était marquée comme cette séance prévue dès qu'un seul exercice était commun (ex. Tractions dans A et B) : mauvaise attribution, historique faussé.
- Correction : « Séance libre » (`form.planFree`) ne se rattache à rien ; une séance du programme choisie (`form.planTs`) ne se rattache qu'à une séance prévue de son type.
- Test de non-régression : section AC de `dev/t16.py`.

### B-005 Test T2 (séance à 19 exercices) qui échouait le lundi et le jeudi [corrigé v8.8.1] [test]
- Où : `dev/t16.py`, section T (`T2`).
- Effet : « Locator.click: Timeout » le lundi 2026-11-30, aussi avec le code d'origine 9080e96 (vérifié : même échec), donc défaut du test, pas de l'appli.
- Cause : `T1` crée « Gros programme » (jours lundi et jeudi) ; ces jours-là, le formulaire ouvert par `T2` est prérempli par la séance prévue (`plFormOpen`), l'ordre attendu des exercices change.
- Correction : `T2` clique « Ne pas l'utiliser » (`[data-plclr]`, `plFormClear`) quand le formulaire est prérempli.

### B-004 Tests des bilans qui échouaient le lundi [corrigé v8.8.1] [test]
- Où : `dev/t16.py`, section V (`V1` « bilan de la semaine : chiffres clés », `V3` « bilan en anglais »).
- Effet : 2 échecs le lundi 2026-11-30 ; l'appli était juste (semaine en cours vide : « Rien de noté sur cette période », aucun chiffre inventé, comme D-v8.3 le demande).
- Preuve : même résultat avec le code d'origine 9080e96 et avec le code actuel (`bilData`, données de la section V) : défaut du test, pas de l'appli.
- Correction : si la semaine en cours est vide, le test vérifie qu'aucun chiffre n'est inventé puis passe à la semaine précédente (`[data-bilnav="-1"]`).

### B-001 Reporter une séance manquée renvoie l'autre séance dans le passé [corrigé v8.8.1] [test]
- Où : `plMoveTo` (`67_plan.js`, ligne 168), appelée par `plDgEnd` (glisser une séance prévue) et par l'action `mvd` de la feuille `plMoveSheet` (« Choisir un jour »).
- Effet : déplacer une séance prévue **manquée** (date passée) vers un jour qui a déjà une séance prévue échange les deux : l'autre part à la date passée et devient « Manquée » (`plSt` renvoie `miss`).
- Preuve : reproduit le 2026-11-29 dans l'appli (Playwright) : séance B prévue le 2026-12-01 renvoyée au 2026-11-26, statut `miss`.
- Cause : `other.d=from` sans vérifier que `from` est avant aujourd'hui (`TK`).
- Correction proposée au départ : placer l'autre au prochain jour libre (`plNextFree`) ou refuser [obsolète depuis le 2026-11-30 : voir ci-dessous].
- Correction faite le 2026-11-30 : si la séance déplacée est passée (`from < TK`) et que le jour choisi a déjà une séance prévue, l'échange est refusé avec le message « Ce jour a déjà une séance prévue : choisis un autre jour » (traduit EN / NL) ; rien ne bouge. Le placement automatique au prochain jour libre a été écarté : il déplacerait une séance sans validation, contraire à DECISIONS.md, D-v7.7 (trouvé en consultant le deuxième cerveau).
- Test de non-régression : section AB de `dev/t16.py` (refus sur jour occupé, l'autre reste prévue ; jour libre : déplacée).
- Trouvé par : graphe curé « Séances » (`dev/graph/`).

### B-002 « needPlace » (retirée) n'est jamais appelée (code mort) [corrigé v8.8.1] [code]
- Où : « needPlace » (retirée) dans `app.js` (formulaire de séance).
- Constat : aucun appel dans `dev/src` ni dans les tests ; `submitForm` met « street » quand aucun lieu n'est choisi, donc le message « Touche un des trois lieux » ne s'affiche jamais par elle.
- Correction faite le 2026-11-30 : fonction retirée de `app.js` (aucun appelant, confirmé par le graphe) ; `#plHint` reste utilisé par le choix du lieu.

### B-003 `effLab` signalée à tort comme code mort [corrigé : faux défaut, 2026-11-30] [test]
- Où : `effLab` exportée par `87_effort.mjs`.
- Constat du 2026-11-29 [obsolète depuis le 2026-11-30] : « aucun appel dans le code ni dans les tests ; les libellés « RPE » / « RIR » sont écrits ailleurs ».
- Vérification du 2026-11-30 : faux. `effLab` est appelée par `plSetRows` (`67_plan.js`, détail par série avec l'effort activé). Le constat venait d'une sortie de recherche tronquée à 120 caractères ; le graphe du deuxième cerveau, lui, montre l'appel (`graphify affected "effLab()"`). Une suppression a été tentée puis annulée avant tout test : elle aurait cassé le détail par série en mode RPE / RIR. [obsolète depuis v9.0.0 pour `plSetRows` : retiré ; `effLab` reste utilisée ailleurs]
- Leçon : `brain.py check` vérifie maintenant qu'un « code mort » signalé n'a aucun appelant dans le graphe.


### B-v8.8-1 Mode séance : le bouton fixé en bas cachait le réglage d'effort [corrigé v8.8.0] [test]
- Correction : proposition, réglages (répétitions, charge, effort) et « Série faite » regroupés en bas (`.ses7ctl`, `lvDraw`) ; vérifié en 390 × 844 et 375 × 667. [obsolète depuis v9.0.0 : mode séance retiré]

### B-v8.7-1 Panneaux vides avec des défis, un journal de récupération ou des notes abîmés [corrigé v8.7.0] [test]
- Correction : validation étendue (`dataFix`) ; test de robustesse : 32 types de données abîmées, chaque écran ouvert, aucune erreur.

### B-v8.7-2 L'accueil affichait encore « N semaines d'affilée » (oubli de la phase 2) [corrigé v8.7.0]
- Correction : remplacé par « séances ce mois ».

### B-v8.5-1 Stats : deux cadres vides (capture du propriétaire) [corrigé v8.5.0] [test]
- Cause : un exercice noté sans chiffres (ex. « Tractions » sans répétitions) arrêtait l'affichage avant la répartition musculaire et la récupération.
- Correction : `progList` garde seulement les exercices avec au moins un chiffre ; `progData` lit aussi le détail par série (`perfHas`, `perfMax`) ; chaque panneau isolé (`statSafe`). Test : section X de `t16.py`. [obsolète depuis v9.3.0 : `progData` et `perfMax` n'existent plus]

### B-v8.5-2 L'appli pouvait planter sur des données abîmées ou un import piégé [corrigé v8.5.0] [test]
- Correction : `dataFix` (au démarrage et à l'import, avant les migrations), `vdClean` (clés dangereuses), fichier de plus de 40 Mo refusé ; séances sans date valide gardées dans `S.bad`.

### B-v8.1-A Enregistrement avec beaucoup d'exercices [corrigé v8.1.0] [test]
- Récap qui dépassait l'écran sans défiler ; exercice tapé sans « Ajouter » perdu dans l'éditeur de programme (`plSave`) ; erreur de l'éditeur hors de vue ; nom d'exercice vidé qui supprimait l'exercice (`plRead` garde l'ancien) ; noms coupés à 40 caractères (80 maintenant) ; résumé ignoré quand un détail par série existait (`plSum`) ; mode séance : même exercice deux fois = séries perdues (`lvFinish` les réunit) ; exercice en double dans une séance prévue (`plMerge`). Test : section T de `t16.py` (23 exercices).

### B-v8.1-B Noms longs coupés, ordre des exercices peu fiable [corrigé v8.1.0] [test]
- Correction : nom entier sur plusieurs lignes, monter / descendre fiables, la ligne déplacée reste sous le doigt (`plKeep`).

### B-v7.3-1 Le choix de la coupe ne changeait rien [corrigé v7.3.0]
- Cause : les puces écrivaient `S.hs` (jamais lu). Correction : coupe enregistrée par perso (`S.char.hsp`, `data-hs6`).

### B-v7.2-1 Voix allemandes sur iPhone [corrigé v7.2.0]
- Cause : la voix était retrouvée par son nom ; sur iPhone les mêmes noms existent dans plusieurs langues. Correction : `pickVoice` (langue de l'appli, identifiant `S.voiceU`).

### B-v6.2-1 Démarrage animé qui ignorait le réglage avec « Réduire les animations » [corrigé v6.2.1] [test]
- Correction : le démarrage suit le réglage de l'appli ; section E de `t16.py`.

### B-v6.2-2 Minuteur illisible en thème clair [corrigé v6.2.0]
- Correction : couleurs sombres forcées pendant les phases du minuteur.

Autres corrections plus anciennes ou mineures : voir `dev/PLAN.md` (rechercher « Correctif », « corrigé », « bug »).
