# Bugs

> Ouverts d'abord, puis corrigés (plus récents en haut). Chaque bug : où (code entre accents graves), preuve, cause, correction. Étiquettes : voir `dev/brain/README.md`.

## Ouverts

_Aucun bug de l'appli ouvert connu au 2026-12-23 (v9.2.1)._

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-12-19 (v9.2.0). » [obsolète depuis v9.2.1]_

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-12-13 (v9.1.0-essai.1). » [obsolète depuis v9.2.0]_ 

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-12-13 (v9.0.0). » [obsolète depuis v9.1.0-essai.1]_

_Ancien : « Aucun bug de l'appli ouvert connu au 2026-11-30. » [obsolète depuis v9.0.0]_


## Corrigés

### B-022 Test max du mois : la saisie s'effaçait en touchant Pompes ou Dips [corrigé v9.2.1] [test]
- Où : `renderTests` (`app.js`), Progrès > Records, en 9.2.0 et avant.
- Preuve : signalé par Diego avec une capture (13 / 50 / 25 tapés, puis effacés).
- Cause : les boutons Tractions / Pompes / Dips sous les champs (choix de la courbe) redessinaient toute la carte avec les valeurs enregistrées.
- Correction : une seule rangée de noms (« n'en laisse que un ») : toucher une case montre sa courbe (`tstCurve`) sans redessiner les champs ; ce qui est tapé est gardé jusqu'à l'enregistrement, même si l'appli se recharge (`tstKeep`). Test : `voix921.py`.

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
- Où : `goalCur` (objectifs), `chCur` (défi « répétitions en une série »), `bestIn` (il y a 3 mois), `bilBest` (bilans et PDF du coach), `anOver` (propositions du programme), image partagée, en 9.2.0. Suite de B-017.
- Effet : un EMOM de 81 dips marquait un objectif « 50 dips » comme atteint et donnait « 81 rép., progrès » dans le bilan ; l'image partagée écrivait « 9 × 5 » pour une pyramide 1→5→1.
- Correction : `noMax` partout où une meilleure série est cherchée ; `checkGoals` rouvre un objectif marqué atteint à tort ; `shPerf` écrit « EMOM 10 min · 81 rép. », « Pyramide 1→5→1 · 25 rép. », « 3 × 20–25 ». Un défi « total en une séance » compte toujours l'EMOM. Test : `tour921.py`.

### B-021 Séance supprimée : son record restait [corrigé v9.2.1] [test]
- Où : `delSession` (`app.js`), en 9.2.0 et avant.
- Correction : le record venu de cette séance est corrigé (`s9RecFix`), « Annuler » remet la séance et le record. Test : `tour921.py`.

### B-017 Répétitions d'un EMOM comptées comme record [corrigé v9.2.0] [test]
- Où : `autoRecs`, `progData`, `pfRows0` (toute série comptait pour le record de répétitions), en 9.1.0.
- Preuve : signalé par Diego (EMOM de 10 min à 81 rép. noté en série : record de dips passé de 25 à 81) ; reproduit par `dev/tools/mobile92/saisie92.py`.
- Correction : formats d'exercice (`perf[x].fm`), `noMax` exclut EMOM et pyramide des records, de la progression et des propositions ; correction après coup « C'était un EMOM ou une pyramide ? » (`s9RecAsk`, `s9RecFix`). Après : record revenu à 25, EMOM noté à 81 sans toucher au record.

### B-016 Le bouton flottant du clavier couvrait « Enregistrer la séance » [corrigé v9.2.0] [test]
- Où : `#kbNext` (« Suivant › / OK ✓ », `60_form6.js`), fixé en bas à droite au-dessus du clavier, en 9.1.0.
- Effet : il fallait fermer le clavier, toucher le bouton de l'appli, puis « Enregistrer » (signalé par Diego).
- Correction : bouton retiré ; la touche du clavier du dernier champ devient « OK » (`enterkeyhint`), RIR/RPE et assistance sautés par Suivant (`tabindex`). Test : `saisie92.py` (bouton absent), t16.

### B-015 Exercice ajouté par « Modifier la liste » impossible à cocher [corrigé v9.2.0] [test]
- Où : sélecteur d'exercices du formulaire (`s9Pick`, `data-addx` dans `app.js`), en 9.1.0.
- Preuve : signalé par Diego (« je suis obligé d'enregistrer la séance puis aller de remodifier la séance ») ; cause trouvée à la lecture : le mode « Modifier la liste » restait ouvert après « Terminé », la liste rouverte n'avait ni cases ni recherche.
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
- Décision de Diego (2026-12-13) : garder français et anglais seulement. À l'ouverture, `S.lang==='nl'` devient `'en'` (`10_core6.js`). Vérifié avec de vraies données de la 8.8.3 réglée en néerlandais (script temporaire de la session, non gardé).

### B-008 Effort (RPE / RIR) des séries perdu à l'enregistrement [corrigé v9.0.0] [test]
- Où (8.8.3) : `submitForm` (`app.js`) ne gardait que répétitions, charge, durée et assistance ; la fin du mode direct (`68_live.js`) aussi. Vérifié en rejouant la 8.8.3 : RPE 7 noté en direct, absent de la séance enregistrée. [obsolète depuis v9.0.0 pour `68_live.js` : fichier supprimé]
- Effet : l'effort noté disparaissait ; une séance modifiée perdait aussi son effort.
- Correction : `submitForm` garde `rpe` / `rir` et le type de série `t` (échauffement, dégressive, échec) ; les échauffements ne comptent pas dans le résumé (records). Une séance en direct en cours au moment de la mise à jour devient un brouillon avec son effort (`s9FromRun`).
- Tests : `dev/t16.py` (AA1, Q2) et migration réelle 8.8.3 → 9.0 (script temporaire de la session, non gardé : 23/23).

### B-007 Programme modifié : la séance appliquée un autre jour reprenait l'ancienne version [corrigé v8.8.3] [test]
- Signalé par Diego le 2026-11-30.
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

### B-v8.5-1 Stats : deux cadres vides (capture de Diego) [corrigé v8.5.0] [test]
- Cause : un exercice noté sans chiffres (ex. « Tractions » sans répétitions) arrêtait l'affichage avant la répartition musculaire et la récupération.
- Correction : `progList` garde seulement les exercices avec au moins un chiffre ; `progData` lit aussi le détail par série (`perfHas`, `perfMax`) ; chaque panneau isolé (`statSafe`). Test : section X de `t16.py`.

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
