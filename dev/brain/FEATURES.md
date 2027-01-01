# Fonctionnalités

> Inventaire de ce qui existe dans l'appli, avec le statut et le code concerné. Seul ce qui est marqué `[fait vX]` est terminé ; les noms de code sont vérifiés par `brain.py check` (commit 9080e96). Puis les règles détaillées de chaque module (texte d'origine du CLAUDE.md, mot pour mot). Étiquettes : voir `dev/brain/README.md`.

## Inventaire par onglet

### F-accueil Accueil immersif [fait v7.2.0]
Scène de saison avec le perso au lieu le plus fréquent (`homePlace`, réglage `S.hscn`), 3 chiffres, semaine en petites scènes, widgets Mesures, Nutrition, Carnet, Progrès (`home72`, `w72`, `43_home72.js`) ; cartes optionnelles (`renderHome`, `HCARDS`). Plus de message automatique à l'ouverture [retiré v8.6.0].

### F-repetition Toucher le perso : une répétition [fait v7.3.0]
Traction, dips, squat, développé couché ; perso « Femme » à la salle : hip thrust (`mascRep`, `i7hip`, `illScene`).

### F-recherche Recherche globale [fait v8.4.0]
Exercices, séances, records, mesures, objectifs, défis, compléments, notes, programmes, avec filtres (`fdOpen`, `fdRun`, `82_find.js`).
- Dates depuis v9.3 (B-076, `fdDate`) : mois en entier, en français ou en anglais ; sans année, la dernière fois où il y a une séance à cette date, sinon la plus récente ; un jour à venir est accepté jusqu'à 31 jours d'avance ; l'année est écrite dès que ce n'est pas celle en cours ; un jour qui n'existe pas ne donne rien. [fait v9.3.0]

### F-calendrier Calendrier mois et semaine [fait v7.1.0]
Vues Mois et Semaine, détail du jour, cases illustrées selon la saison (`render`, `illTile`, `illDay`).

### F-planificateur Planificateur [fait v7.7.0]
Programmes (séances types, jours, exercices), séances prévues 6 semaines devant, prévu / réalisé, reporter par propositions, glisser une séance prévue (`67_plan.js`, `plGen`, `plSt`, `plOnSave`, `plProps`, `plMoveTo`). B-001 corrigé [fait v8.8.1].
Jours du programme = repères [fait v8.8.2] : n'importe quelle séance du programme peut être faite n'importe quel jour depuis le formulaire (`plPick`) ; la séance prévue de ce type la plus proche (7 jours) est marquée faite et passe au vrai jour, `d0` garde la date d'origine, les jours `dow` ne changent pas ; « Séance libre » ne se rattache à rien (`form.planFree`) ; un programme choisi ne se rattache qu'à son type (`form.planTs`).
Programme modifié [fait v8.8.3] : les séances prévues non faites suivent la nouvelle version (`plFresh`, à l'enregistrement et au démarrage) ; les séances faites gardent leur copie.

### F-formulaire Formulaire de séance [fait v6.0.0, revu v8.1.0, ordre rétabli v8.8.2]
Lieu, exercices, performances, détails repliés [obsolète depuis v8.8.2], récap avant d'enregistrer, ordre des exercices (`openForm`, `drawForm`, `drawPerf`, `submitForm`, `showRecap6`).
Ordre depuis v8.8.2 (celui d'avant la v8.1) [obsolète depuis v9.0.0, voir F-seance9] : jour, « Séance du programme » (`#cPlanPick`, `plPickDraw`, caché sans programme actif ou en modification), lieu, type de séance, moment et durée, format, exercices, performances, ressenti. Plus de « Détails » repliés.

### F-mobile9 Mobile 9.1 : gestes, clavier, enregistrement sûr [fait v9.1.0-essai.1]
- Déplacer un exercice au doigt avec la poignée (formulaire et éditeur de programme) : liste compacte pendant le geste, défilement automatique près du bord, ligne d'arrivée, geste interrompu (appel, notification, appli quittée) = rien ne bouge. Boutons Monter / Descendre gardés dans le menu ⋯ (accessibilité). [code] `59_mobile9.js` (`r9Drag`), `61_seance9.js`, `67_plan.js`
- Champs de nombres : clavier décimal, virgule française acceptée et affichée (« 72,5 »), touche Suivant d'un champ à l'autre, toucher ailleurs ferme le clavier, feuille ajustée au-dessus du clavier (le champ actif et le bouton Enregistrer restent visibles). [code] `59_mobile9.js` (`m9Dec`, `kb9`)
- Enregistrement : double toucher sans doublon (`once9`), séance relue après l'écriture (`m9Saved`, message si le téléphone n'a pas pu l'écrire), message d'erreur « Ta saisie n'est pas perdue ». [code] `app.js` (`submitForm`)
- Éditeur de programme : le champ « Ajouter » ne saute plus (0 px au lieu de 92 à 110), brouillon gardé 14 jours (`carnet-pldraft9`, « Reprendre » dans Programmes), « Avant d'enregistrer » liste les changements importants et le nombre de séances à venir touchées (« Les séances déjà faites ne changent pas »), « Annuler » après abandon. [code] `67_plan.js` (`plDiff`, `plPrevShow`, `plDrSave`)
- Progrès : glisser le doigt sur les petits graphiques affiche la semaine (ou le mois) et sa valeur. [code] `70_stats9.js` (`db9Pick`) [obsolète depuis v9.3.0 : graphiques touchables et lisibles au clavier : `68_graph.mjs`]
- Zones tactiles 44 px (boutons petits, segments, liens, poignées), bilan du mois en 2 × 2 sur petit écran. [code] `86_v91.css`

### F-formats92 Formats d'exercice : séries, EMOM, pyramide, test de max [fait v9.2.0]
- Bouton sous le nom de chaque exercice du formulaire : « Séries » (par défaut), « EMOM » (minutes, rép. par min, total réel, lest), « Pyramide » (départ, sommet, pas, forme, aperçu des marches), « Test de max ». Données `perf[x].fm`, `perf[x].em` et le champ « py » de `perf[x]` ; séries écrites aussi (une par minute ou par marche). [code] `61_seance9.js` (`S9F`, `s9EmHtml`, `s9PyHtml`, `s9FmOut`, `s9FmTxt`)
- Règle : EMOM et pyramide ne comptent jamais pour les records, la progression, les propositions ni l'analyse ; « Dernière fois » et la comparaison restent dans le même format. [code] `app.js` (`noMax`), `69_perf.js`, `s9Last`, `s9Delta`
- Correction après coup : « C'était un EMOM ou une pyramide ? » sur l'écran du record et dans le résumé quand le saut dépasse +50 % ; changer le format d'une ancienne séance corrige aussi le record. [code] `s9RecAsk`, `s9RecFix`, `celebrate`
- Saisie : colonnes vides, une ligne au départ ; « + Série » recopie la ligne d'avant ; touche OK du clavier sur le dernier champ. [code] `s9Fill`, `s9Draw`
- v9.2.1 : la même règle (`noMax`) vaut aussi pour les objectifs, le défi « répétitions en une série », « il y a 3 mois », les bilans, le PDF du coach et les propositions du programme ; l'image partagée écrit le format (`shPerf`) [fait v9.2.1] (B-020).

### F-voix921 Dicter sa séance [fait v9.2.1]
- Bouton « Dicter » à côté de « + Ajouter un exercice ». On parle (ou on écrit), les exercices apparaissent en direct dans l'ordre, avec séries, répétitions, charge ou durée ; on décoche ce qui est faux, puis « Ajouter à ma séance » ; « Annuler » remet tout. [code] `61_voix.mjs` (`voxOpen`, `voxParse`), vocabulaire `60_voixmots.mjs`
- Compris : « 4 séries de 12 », « 4 fois 12 », « 4x12 », « 8, 8 et 7 », « à 10 kilos », « à 60, 65 et 70 kilos », « 1 minute 30 », « EMOM 10 minutes, 8 par minute », « pyramide de 1 à 5 », « 5 tours de… », nombres en lettres, temps de repos ignoré ; français et anglais. [test] `voix921_an.py`
- v9.3 : « lesté » (avant ou après le nom) fait de « à 20 » une charge ; une machine, une poulie ou une barre aussi (B-091) [fait v9.3.0]
- Exercice inconnu : marqué « nouveau », ajouté à « Mes exercices » seulement à la validation ; variante (« dips aux anneaux ») : bouton « Plutôt Dips ».
- Micro : service vocal du téléphone (`SpeechRecognition`). S'il manque, refuse ou se tait : message et micro du clavier, même résultat. Dans l'appli installée sur iPhone, l'écoute directe dépend de la version d'iOS (https://bugs.webkit.org/show_bug.cgi?id=225298) [hypothèse : pas essayé sur un vrai iPhone]. Le son passe par Apple ou Google, écrit dans l'écran et dans Confidentialité.

### F-seance9 Séance après coup, tableau de séries [fait v9.0.0]
Pensé pour remplir la séance après l'entraînement (`61_seance9.js`). Ordre : jour, « Séance du programme », puis tout de suite le tableau Série · Charge · Répétitions · RIR ; lieu, type, moment et durée suivent, visibles (D-2026-12-13-refonte-9, à confirmer par le propriétaire). Ajouter, supprimer, dupliquer une série ; ajouter (`#s9add`, sélecteur `s9Pick`), retirer, réordonner les exercices ; préremplissage depuis la dernière fois [obsolète depuis v9.2.0 : colonnes vides, voir F-formats92] ; « Partir de » une séance passée ; techniques avancées (lest, assistance, échauffement, dégressive, échec) repliées ; RPE / RIR facultatifs ; note par exercice ; brouillon automatique (`carnet-draft9`, « Reprendre ma saisie »). Les échauffements ne comptent pas dans le résumé (séries, répétitions, charge) ; RPE, RIR et type de série sont gardés à l'enregistrement (B-008). Résumé après enregistrement `s9Sum()` : faits seulement, jamais par-dessus un formulaire ouvert (B-011).

### F-detail-serie Détail par série, lest et assistance [fait v7.7.0, v8.2.0]
Séries une par une ; poids du corps, lest et assistance distingués (`plSetRows`, `plSum`, `perfSets`). [obsolète depuis v9.0.0 pour `plSetRows` : remplacé par le tableau de séries, voir F-seance9]

### F-reprise « Reprendre la dernière fois » [fait v8.6.0]
Copie la dernière performance d'un exercice dans le formulaire en un geste (`pfReprise`). [obsolète depuis v9.3.0 : `pfReprise` retiré, plus appelé ; les séries reprises sont dans `61_seance9.js` (`s9Fill`, « Partir d'une séance passée »)]

### F-live Mode séance [fait v7.8.0, repères v8.6.0, zone de commande v8.8.0] [obsolète depuis v9.0.0 : retiré, décision du propriétaire « Retirer, garder minuteur » ; une séance en cours devient un brouillon du formulaire]
Série par série, repos automatique sur le minuteur indépendant, reprise après fermeture (`68_live.js`, `lvStart`, `lvDone`, `lvFinish`, `lvRef`). [obsolète depuis v9.0.0 : fichier supprimé]

### F-effort Effort RPE / RIR [fait v8.8.0]
Facultatif, par série (`effMode`, `effOf`, `effSum`, `renderSeEd`). [obsolète depuis v9.3.0 : seulement pour `effOf`, jamais appelé, retiré]

### F-propositions Propositions de charge [fait v7.9.0, v8.8.0]
Surcharge progressive à valider (`anOver`) ; proposition expliquée pour la première série en mode séance (`lvSugg`, `lvSuggHtml`). Jamais appliquées seules. [obsolète depuis v9.0.0 pour `lvSugg` : retiré avec le mode séance ; le préremplissage depuis la dernière fois le remplace]

### F-wod EMOM, AMRAP, For Time [fait v8.2.0]
Saisie et comparaison aux tentatives précédentes (`wodForm`, `wodPanel`, `79_wod.js`).

### F-remplacement Remplacement temporaire d'un exercice [fait v8.2.0]
Garde les résultats de l'exercice d'origine, enregistre ceux du remplaçant à part (`lbReplSheet`, `lbDoRepl`).

### F-records Records automatiques et objectifs [fait]
Record battu détecté à l'enregistrement (`autoRecs`), page Records et objectifs (`renderRecs`, `renderGoals`, `checkGoals`).

### F-nutrition9 Nutrition kcal et protéines, saisie en texte [fait v9.0.0]
Seulement calories et protéines (`62_nutri9.js`). Saisie en texte libre d'abord (« 3 oeufs, 1 banane et 200 g de riz ») : quantités et unités comprises, question quand un aliment est ambigu, revue en grammes modifiables avant d'enregistrer. Saisie manuelle et favoris toujours là (`62_nutri.js`), saisie manuelle repliée. Objectifs facultatifs, jamais proposés par l'appli.

### F-nutrition Nutrition « carnet » [fait v7.2.0, facultative v8.6.0]
Pas un coach (voir § Nutrition « carnet » plus bas) ; masquée pour un nouvel utilisateur (`S.tabs.off`) (`62_nutri.js`).

### F-complements Compléments alimentaires [fait v7.5.0, facultatifs v8.6.0]
Cycles ON/OFF, routine, rappels, calendrier, historique, stock, agenda du téléphone (`63_supp.js`, `spPh`, `spTick`, `spIcs`, `spCalHtml`) ; section activable (`S.suppOn`).
- Calendrier du mois depuis v9.3 (B-106) : la légende (`SPLG`, `63_suppv.js`) montre exactement les signes affichés, jamais une liste fixe ; un changement de dose se voit le jour même et s'annonce dès la veille dans « Prochains changements » (`spNext`). [fait v9.3.0]

### F-minuteurs Minuteurs et minuteur indépendant [fait v7.4.0]
EMOM et autres, mini-lecteur sur toutes les pages, reprise exacte (`80_timers6.js`, `tmShow`, `tmRestore`).
- v9.2 : l'EMOM s'arrête tout seul, « Bien joué ! » et total ajustable, « N rép. faites sur T » à chaque intervalle, champ « Exercice », « Noter dans la séance » ajoute l'exercice au format EMOM ou pyramide (`tmFin`, `finSum6`, `tmAdj`, `s9FromTimer`) [fait v9.2.0]

### F-bibliotheque Bibliothèque d'exercices [fait v8.2.0]
Fiches, variantes, matériel, renommage avec historique (`79_lib.js`, `lbCard`, `lbEdit`, `lbRename`).
- Règle des noms depuis v9.3 (B-079 à B-085) : tout champ où l'on tape un exercice passe par `exOf` (`app.js`) avant d'enregistrer, et propose `exOpts` ; toute recherche passe par `exHit`. Accents, majuscules, tirets et apostrophe de l'iPhone ne comptent pas ; en anglais, le nom affiché mène au nom français enregistré. Une liste déroulante garde le nom français comme valeur (`trNode`, `95_i18n.js`) [fait v9.3.0]
- Renommer (fiche ou « Modifier la liste », `lbRenList`) suit partout, séance en cours comprise (`fmRen`) ; `exFix` rattache au démarrage un nom resté à côté de la liste, jamais si une même séance contient les deux [fait v9.3.0]
- Type, matériel et muscles d'un exercice ajouté à la main sont devinés de son nom, par mots entiers (`EXDB`, `LBN`, B-090) ; un nom inconnu n'a pas de type, sa charge s'affiche telle quelle. La fiche ne garde que ce qui est choisi (`lbSave`, `lbDev`) : ajouter un mot à `LBN` ou `EXDB` corrige donc aussi les fiches existantes. Tout nouveau mot : l'ajouter au tableau de `t16.py`, étape AL [fait v9.3.0]

### F-outils Outils rangés et glossaire [fait v8.6.0]
Minuteurs, Exercices, Préparation, Ressources ; glossaire avec bouton « ? » (`84_gloss.mjs`, `GLOSS`, `glSheet`, `glQ`).

### F-carnet Carnet de notes [fait v7.2.0, notes liées v8.6.0]
Bloc-notes par catégories (`64_notes.js`, `noteOpen`) ; notes liées à un exercice dans sa fiche (`exNotesOf`, `exNotesHtml`).

### F-mesures Mesures [fait v7.2.0, nouvelles mensurations v7.4.0]
Poids, tour de taille, bras G/D, distance claviculaire, taille (`66_mesures.js`, `mzFields`, `bwSheet`).

### F-progres93 Progrès : une page courte, un seul moteur de graphiques [fait v9.3.0]
S'ouvre sur Stats à chaque ouverture de l'appli (`v6Init`), puis garde le dernier sous-onglet touché ; ordre : Mesures, Stats, Records, Skills (D-2026-12-27-publie-93).
Stats (`70_prog.mjs`, `renderStatsPage`) : une seule période pour toute la page (`S.db9p`), puis Évolution (une ligne par exercice, `prEvo`), Records battus, Régularité, Muscles ; le reste (lieux et types, récupération, EMOM / AMRAP / For Time, bilans, rapport) dans des lignes à ouvrir. Toucher un exercice ouvre sa fiche (`71_fiche.mjs`, `exSheet` : valeur, courbe, période, écart, plateau, records à ajuster, dernières séances). Records (`73_records.mjs`) : une ligne par record. Graphiques : `68_graph.mjs`, règles de lecture en tête du fichier. Règles de calcul : en tête de `dev/tools/chiffres.py`. Faits seulement, jamais de conseil ; 1RM toujours « ≈ ».
Records : une seule lecture pour toutes les pages, dans l'ordre des dates (`recTop`, `recEv`, `app.js`, B-054). « Ajuster le record » : vers le haut = un record noté aujourd'hui ; vers le bas = une erreur corrigée, la bonne valeur garde sa date et le test max du même mois suit ; « Annuler » remet tout, objectifs compris (`setRec`, `goalKeep`, B-053).

### F-testmax93 Test max du mois : voir sans clavier [fait v9.3.0]
`72_tests.mjs` (`renderTests`) : toucher Tractions, Pompes ou Dips montre la courbe ; « Noter décembre » ou « Modifier décembre » ouvre la saisie ; ce qui est tapé reste tapé jusqu'à l'enregistrement. Demande du propriétaire (2026-12-23), D-2026-12-23-progres-93.
Une valeur baissée ou retirée corrige aussi le record qu'elle avait donné ; tout vider retire le test du mois, avec « Annuler » (B-053). Un de ces trois exercices renommé dans la bibliothèque garde sa case et ses résultats (`names`, B-056).

### F-progres9 Progrès : 3 indicateurs [fait v9.0.0]
Premier écran (`70_stats9.js`, `#vGr`) : Évolution générale (exercices en progrès, stables, en baisse ; séries par semaine, échauffements exclus), Records personnels (battus sur la période, avant / après), Régularité (séances par semaine, comparaison avec la période d'avant). Période 1 mois, 3 mois, 1 an (`S.db9p`). Faits seulement, aucun conseil. Le reste (Stats, analyse par exercice, répartition, récupération, bilans…) est dans « Analyses détaillées » replié (`db9More`, `carnet-db9m`). [obsolète depuis v9.3.0 : remplacé par F-progres93]

### F-stats Stats [fait, robuste v8.5.0]
Panneaux isolés : une erreur ne vide plus les autres (`statSafe`, `renderStatsPage5`, `progList`, `progData`). [obsolète depuis v9.3.0 : la page est dessinée par `70_prog.mjs` ; `statSafe` existe toujours]

### F-analyse Analyse par exercice [fait v7.8.0, « Ce qui a changé » v8.8.0]
Mesure, période, courbe, records, 1RM estimé (`pfPanel`, `pfRows`, `pf1rm`, `pfWhy`). [obsolète depuis v9.3.0 : `pfPanel` remplacé par la fiche d'exercice `exSheet` (`71_fiche.mjs`) ; les calculs restent dans `69_perf.js`]

### F-repartition Répartition musculaire et observations d'équilibre [fait v7.9.0, v8.4.0]
Silhouette, pondération des secondaires, observations descriptives (`anVol`, `anPanel`, `anBody`, `obsList`). Plateaux prudents (`anPlateau`).

### F-recuperation Journal de récupération [fait v8.0.0]
Sommeil, énergie, fatigue, courbatures, motivation, stress, récupération de 1 à 5 (`78_recov.js`, `rcSheet`, `rcPanel`).

### F-defis Défis personnalisés [fait v8.3.0]
Avancent seuls avec les séances ; pause, modification, fin, historique (`81_defi.js`, `chSync`, `chPanel`, `chEdit`).

### F-bilans Bilans et comparaison de périodes [fait v8.3.0]
Semaine et mois, rapport PDF, comparaison sans interprétation (`81_bilan.js`, `bilData`, `bilPdfDoc`, `cmpSheet`).
- Règles de calcul depuis v9.3 (B-077) : semaines entières, du lundi au dimanche, même à cheval sur deux mois ; aucune semaine à venir ; la semaine en cours ne compte pour l'objectif que s'il est déjà atteint ; une performance est mesurée comme dans Progrès (`pfMain`, `pfTop`, `pfTxt`) et comparée à la meilleure de toutes celles d'avant la période ; une période en cours s'arrête aujourd'hui et l'écrit, « séances par semaine » ne divise que par les jours déjà passés ; dans la comparaison, l'écart d'abord, les deux valeurs dessous. « Régularité » : une barre par semaine, datée de son lundi, même graphique que dans Stats (`grBars`, B-105). [fait v9.3.0]

### F-coach Rapport pour un coach [fait v8.8.0]
PDF créé sur le téléphone, période et contenu choisis (`88_coach.mjs`, `coachSheet`, `coachPdf`).
- Règles de tous les fichiers à transmettre depuis v9.3 (B-078 : rapport, bilans, séances en PDF et en CSV) : langue de l'appli pour les exercices, les charges et les dates ; une note reste mot pour mot, sur ses lignes ; rien sous le bas de page ; pages numérotées ; les mêmes chiffres qu'à l'écran. [fait v9.3.0]

### F-skills Skills sans jeu [fait v8.1.0]
Étapes, prérequis, points techniques, exercices utiles ; plus d'XP ni de médailles (`72_skills.js`, `skDetail`, `skTap`).

### F-badges Badges de progression et veste de saison [fait v7.3.0, 12 badges v8.6.0] [32 badges et animation : fait v9.5.0]
`badgeList`, `jacketSvg`, `renderBadges` (`renderJacket` [obsolète depuis v9.4.0]).
- **Liste** (`72_badges.mjs`, `badgeList`) : records 4, force 6, skills 8, minuteurs 6, défis et objectifs 4, découverte 4 ; calculée à chaque affichage sur les données déjà notées, avec la valeur atteinte et le seuil. Un badge peut donc se perdre si la séance qui l'a donné est corrigée ou supprimée ; exceptions : compteurs `S.cnt` (minuteurs, défis réussis, objectifs atteints).
- **Pin's** (`71_pins.mjs`, `pinSvg`, `pinOff`, `pinDefs`) : une forme et une couleur par famille ; matière selon le thème (12), détail selon la saison de la veste (`seaNow`), rien en Minimal.
- **Annonce** : `save()` appelle `bdgSync` (page des badges à jour) et `bdgSoon` ; `bdgAfter` enchaîne record, badge, résumé après une séance ; attend la fin d'une saisie ou d'un minuteur ; « Annuler » attend sous l'écran du badge puis reprend 4 s. Déjà vus : `S.bdSeen` et la première ouverture de la 9.4 montre d'un coup tout ce qui était déjà mérité.
- **Réglage** : Réglages > Messages > « Animation des badges » (`S.bdAn`).
- **Contrôle** : `dev/tools/badges.py`, dans `qualite.py`.

### F-interface95 Interface : une règle par élément [fait v9.5.0]
Feuilles fermées par la croix `.shx` (`data-shx`, `gFerme`, `app.js`), aussi par un glissement, un toucher à côté ou Échap ; en défilant, une bande pleine descend derrière la croix (`--d`, `59_mobile9.js`), le contenu passe dessous ; tailles de texte et look de « choisi » communs (`style.css`, `css/*.css`) ; Accueil : trois chiffres nus, `.h72l`, prochaine séance prévue `data-goday` (`plHomeLine`, `67_plan.js`) ; Programmes : `.pl7new` en bas ; onglets masqués : `#hidT`, en bas d'Outils (`30_ui6.js`). Règles à suivre pour tout nouvel écran : D-2026-12-28-publie-95.

### F-themes Thèmes, saisons, contrastes [fait, contrastes AA v8.5.0]
`THEMES`, `applyAcc`, `chFit`, `seaNow`, `sea7Sync`.

### F-sauvegarde Sauvegarde, import, fusion, chiffrement [fait v7.6.0, chiffrée v8.8.0]
Sauvegardes automatiques IndexedDB, fichier, aperçu, fusion sans écraser (`15_backup.js`, `bkSnap`, `bkMerge`, `bkPreview`, `bkApply`) ; export avec mot de passe (`89_crypt.mjs`, `ckEnc`, `ckDec`). Règles de la fusion (v9.3, B-109 à B-111) : fusionner une sauvegarde plus ancienne ne change rien à ce qui a bougé depuis ; les séances prévues viennent du côté dont le programme est le plus récent (`bkPlan`), celles faites, déplacées ou passées restent ; un seul programme en cours ; même objectif = même exercice, unité et cible, atteint d'un côté = atteint (`bkCible`) ; un exercice renommé est suivi, les séances gardent leurs dates (`exIdAlign`). Téléphone où rien n'est noté (`bkVide`) : un seul bouton « Restaurer », réglages compris [fait v9.3.0]

### F-surete93 Ne rien perdre : deux fenêtres, données illisibles, erreurs [fait v9.3.0]
`14_sur.mjs` : deux fenêtres ouvertes réunies avant d'écrire, rien d'écrit tout seul au réveil d'une fenêtre avant 300 ms (`reveil`), données illisibles mises de côté au lieu d'être écrasées, journal des 8 dernières erreurs sans donnée personnelle (Réglages > Mes données, à copier). Écran de secours si l'appli ne démarre pas (`head.html`, `secours()`, `#secours`) : code que le téléphone ne sait pas lire, erreur au démarrage, page coupée en route (plus rien n'arrive depuis 8 s ; jamais tant qu'elle avance, même lentement) : « Réessayer », et « Récupérer mes données » s'il y en a ; il s'efface tout seul si la page finit par arriver. Il est tout en haut de la page pour servir même si la suite manque. Tout supprimer dans une fenêtre : les autres repartent de zéro (`fini`, marque `carnet-gen`). Connexion aux sauvegardes automatiques rouverte seule si le téléphone la coupe ; « Remplacer » dit si la sauvegarde d'avant est impossible (`15_backup.js`). Règle « Annuler » : garder l'état d'avant et le rendre tel quel (`plUndo`, `goalKeep`, `spEv`), jamais refaire l'action à l'envers, et retenir le jour, la séance ou l'exercice au moment du geste, jamais au moment d'« Annuler » (B-061 à B-063) ; aucun message en retard ne prend sa place (`undoOn`). Ce qui est tapé est écrit à la fin de la frappe, ou tout de suite si l'appli est quittée ou la séance fermée (`tard`, `tardNow`, `59_mobile9.js`, B-064). Tout calcul passe avant `save()` : rien n'attend le changement suivant pour être écrit. Un double toucher sur une corbeille ne retire qu'une ligne (`once9('rm',450)`) ; un deuxième toucher qui tombe sur un autre bouton est ignoré pendant 350 ms (`59_mobile9.js`, B-067). Une sauvegarde reçue de quelqu'un ne peut pas lancer de code (`vdTec`, règle posée après le démarrage, B-066). Bugs B-024, B-025, B-048 à B-051, B-057, B-059 à B-067 ; contrôles `surete` (59 vérifications), `pieges` (chaque champ du carnet piégé) et `robot` (écriture et « Annuler », après chaque toucher). Texte tapé : écrit pendant la frappe (`tard`, `59_mobile9.js`, B-103) ; fiche fermée par erreur : « Pas encore enregistré · Reprendre » (`gFerme`, `app.js`, B-104).

### F-ouverture93 Ouverture de l'appli sans écran vide [fait v9.3.0]
Image de lancement du téléphone, écran d'ouverture et animation (une traction et demie, 1,6 s) s'enchaînent sur le même fond noir, même titre à la même place, dans tous les thèmes. Personnage de la dernière fois gardé pour la première image (`splKeep`, `99_boot6.js`, clé `carnet-spl`, jamais dans une sauvegarde, effacée par « Supprimer toutes mes données »). Réglage « Aucun » : fond du thème, puis l'accueil. La copie du téléphone s'ouvre même si le site ne répond pas (`sw.js`). Depuis la v9.5, l'écran d'ouverture est tout en haut de la page (`head.html`), avant les styles et les polices, avec `#vne` (240 points invisibles) pour que Safari le dessine sans attendre la suite ; appli retrouvée un autre jour : `rideau()` le pose avant de recharger (B-116) [fait v9.5.0]. Pendant l'ouverture, tout est caché sauf `#splash`, `#vne` et `#secours` (`html.dem`, `head.html` ; avant la v9.5, `61_ui.css`) : ne jamais cacher l'écran de secours, sinon une appli qui ne démarre pas reste bloquée sur l'écran d'ouverture. Contrôle `ouverture` ; B-073, D-2026-12-25-ouverture-93. Depuis la 9.5.0 : toucher la ligne de version, en bas de Réglages, affiche le temps de la dernière ouverture (`opnMs`, `90_settings6.js`, B-116) [fait, non publié].

### F-donnees Validation des données et identifiants d'exercices [fait v8.5.0, v8.7.0]
`dataFix`, `vdClean`, `S.bad` ; `exIdSync`, `exId`, `S.exid`. [obsolète depuis v9.3.0 : seulement pour `exId`, jamais appelé, retiré]

### F-confidentialite Confidentialité et suppression complète [fait v8.5.0]
`16_priv.mjs`, `pvSheet`, `wipeSheet`, `wipeAll`.

### F-traductions Traductions FR / EN [fait v7.4.0, sûres v7.6.0, néerlandais retiré v9.0.0]
`trS`, `shape`, `94_dict.js`, `95_i18n.js`.

### F-installation Installation, partage, iPhone et Android [fait v7.4.0]
`instShow`, `instKind`, `appShare`, `PLAT`, `isStandalone`, `12_plat.js`.

### F-accessibilite Accessibilité [fait v8.5.0]
Zoom, champs 16 px, grand texte (`html.fs-l`), graphiques décrits (`chartAria`), textes à lire sélectionnables (`.rdx`). [obsolète depuis v9.3.0 : `chartAria` remplacé par la description écrite dans chaque graphique de `68_graph.mjs`]
Depuis la 9.3 : texte agrandi jusqu'à 150 % sans mot coupé ni libellé caché (classe `fs-l`, `grandTxt`), séances prévues annoncées (`plCellLab`), description des graphiques lue par VoiceOver et TalkBack, contrastes mesurés à l'écran dans les 12 thèmes (`dev/tools/lisible.py`). [fait v9.3.0]

### F-persos Persos « Athlète » et illustrations de saison [fait v6.3.0, v7.1.0]
`20_chars.js`, `charSvg`, `charAnim`, `56_ill7.js`, `illScene`, `illGround`. [obsolète depuis v9.3.0 : seulement pour `illGround`, jamais appelé, retiré]

### F-voix Voix du minuteur [fait v7.2.0]
`pickVoice` (jamais par le nom de la voix).

## Retirés (ne pas réintroduire sans demande)

- Mode séance en direct (`68_live.js`) [retiré v9.0.0] (décision du propriétaire ; le minuteur reste)
- Néerlandais [retiré v9.0.0] (demande du propriétaire ; appareils en néerlandais passés en anglais)
- Assistant de séance [retiré v8.5.0] (demande du propriétaire)
- Compétition (dépendait de claude.ai) et synchronisation « compte Claude » [retiré v8.5.0]
- Badges de fréquence, de séries d'affilée, récompenses surprises, perso musclé [retiré v8.6.0]
- XP, niveaux, médailles, carte de jeu des Skills [retiré v8.1.0]
- Accessoires à débloquer [retiré v7.3.0] ; robot et ninja [retiré v6.3.0]
- Calculs de besoins, idées de repas, conseils automatiques de nutrition [retiré v7.2.0]

## Règles par module (texte d'origine)

### Système d'illustrations de saison (v7.1, `src/js/56_ill7.js`)
- `seaNow()` = saison active : celle du thème de saison (`printemps`, `ete`, `automne`, `hiver`, ou « Selon la saison ») ; avec un autre thème (Nuit, Minimal…), la **saison réelle** (déc.-fév. hiver, mars-mai printemps, juin-août été, sept.-nov. automne). Choix du propriétaire.
- `illScene(lieu,{who,fam})` : décor large 160 x 100 (cartes de séance, semaine, accueil, partages). Street propre à chaque saison ; garage et salle montrent la saison par la porte ou les fenêtres. `who:1` ajoute le perso.
- `illTile('train'|'rest',{place,fam})` : scène portrait 48 x 88 des cases du calendrier, servie en `<img>` (data URL mise en cache par clé saison | type | lieu | exercice | perso).
- `illDay(k)` : séance → entraînement (tractions, dips, squat ; **salle = développé couché**, pose `CH_POSE.bench`) ; repos → transat (été), **pique-nique** (printemps), couverture et feuilles (automne), sac de couchage près d'un bonhomme de neige (hiver), avec « Zzz » ; jour vide → rien.
- Accueil (v7.3) : **toucher le perso = une répétition** de l'exercice montré (`illScene(…,{rep:1})`, `mascRep()` dans `40_home6.js`) : traction, dips, squat, développé couché (barre à la poitrine) ; perso « Femme » à la salle : **hip thrust** (`i7hip()`, aussi dans le calendrier). `.who7` porte `data-ex` et `data-rd`. Dans Chrome chaque `<svg>` imbriqué a sa propre horloge SMIL (pour figer une image : pause + heure sur chaque `<svg>`).
- `illGround()` (sol du perso de l'accueil), `i7bandSvg()` (paysage coloré au-dessus de la barre d'onglets, variable CSS `--sband`). [obsolète depuis v9.3.0 : seulement pour `illGround`, retiré]
- Règle : **aucun dessin ne dépend de la date de la séance** ; tout passe par `seaNow()`. Chaque élément porte `data-sea` (utilisé par les tests).
- Printemps varié (demande du propriétaire) : pommiers en fleurs, arbres verts, tulipes, papillons, pas seulement des cerisiers.
- L'attribut `html[data-season]` n'existe qu'avec un thème de saison (jamais vide : les règles CSS testent sa présence).

### Nutrition « carnet » (v7.2, `src/js/62_nutri.js`)
- Principe du propriétaire : **l'appli n'est pas un coach**. Elle enregistre et affiche ; elle ne calcule ni ne recommande d'objectif. Ne pas réintroduire de calcul de besoins, d'idées de repas, de conseils automatiques ni de phrases « dans ta cible ».
- Page : jour (flèches + sélecteur de date), compteurs Kcal et Prot (mangé / objectif / reste, deux barres), journal (toucher = modifier, retirer avec annulation), ajout rapide (nom, quantité, kcal, prot ; la base d'aliments ne sert qu'à préremplir selon les grammes), raccourcis en un geste (favoris, repas enregistrés v7.0, récents), jours précédents (7 ou 30 j + moyenne), boutons « Mes objectifs » et « Carnet nutrition ». v9.3 : la base (`58_foods.js`) ne garde que ce qui sert, kcal, protéines et portions ; glucides, lipides, fibres et micronutriments, plus affichés depuis la 9.0, sont dans le commit 3470f4d [code] [fait v9.3.0].
- Données `S.nut` : `kG`, `pG` (objectifs saisis, 0 = aucun), `days[date] = {b,l,d,s,w}` (rangement par moment, non affiché), `pins` (favoris `{n,q,k,p}`). Entrée : `{f:'q', n, q, g:100, v:[kcal, prot, 0, 0, 0], t}`. Les anciennes clés (goal, sex, age, ht, act, tf, auto, tgt, fav, my, meals, rec) restent dans les données.
- Pas d'API externe (choix du propriétaire : marche hors ligne).

### Carnet de notes (v7.2, `src/js/64_notes.js`)
- `S.carnet = [{id, c, t, b, pin, d, u}]`, catégories `nut`, `train`, `ex`, `prog`, `misc`. Aussi simple qu'un bloc-notes : créer, modifier, supprimer (annulation), épingler, filtrer, rechercher. Enregistrement pendant la frappe et à la fermeture de la feuille. Les notes du guide des exercices (`S.notes[exercice]`) s'affichent dans « Exercices » sans être copiées. Ne pas en faire un système complexe.

### Mesures (v7.2, `src/js/66_mesures.js`)
- Poids dans `S.bw`, tour de taille dans `S.meas.taille`, bras `S.meas.brasG` / `brasD`, distance claviculaire `S.meas.clav` (cm), taille `S.meas.haut` (m) (`[{d, v}]`). « Taille (hauteur) » ≠ « Tour de taille » (clés de traduction distinctes). Page Mesures (1er sous-onglet de Progrès, `#mesures`) : derniers chiffres, « Nouvelle mesure », consigne exacte « Pèse-toi le matin à jeun, après être allé aux toilettes et avant de manger ou de boire. », courbe à l'échelle du temps, historique modifiable. Carte « Mesures » de l'accueil → `#mesures`. Aucun conseil automatique. v9.3 : une mesure dont on change la date ne remplace que la même mesure du jour d'arrivée, le reste de ce jour est gardé, avec « Annuler » (`mzWrite`, B-101) [fait v9.3.0]

### iPhone et Android, installation, partage (v7.4)
- L'appli vise **iPhone et Android à égalité** (PWA, pas de store). Ne jamais écrire « iPhone » dans un texte vu sur Android : utiliser `PLAT` (`12_plat.js`) ou un texte neutre (« le téléphone »).
- Première ouverture d'un **nouvel utilisateur sur téléphone, pas encore installée** : `instShow()` avant l'accueil des nouveaux (`instFirst()`, clé `localStorage carnet-inst`). Variantes par appareil dans `instKind()` / `instSteps()`. Réglages : « Installer l'appli » (masqué une fois installée) et « Partager l'appli ». iPhone pas installée (v9.3, B-112, `instRisk`) : le risque d'effacement par Safari est dit dans l'introduction, le résumé de séance et « Mes données », rappelé une fois par semaine au plus, et la dernière étape de l'installation (`instFin`) propose d'emporter ce qui est déjà noté avec le code de transfert [fait v9.3.0].
- Sur iPhone, l'appli installée et Safari n'ont pas les mêmes données : installer d'abord, puis faire l'accueil dans l'appli installée.
- Aperçu du lien : balises `og:` dans `src/head.html` + `og-image.png` ; captures des manifestes `screen-1..3.jpg`. Refaire avec `python3 dev/tools/pwa_assets.py` (serveur local lancé) si l'apparence change. Depuis v9.3 : `python3 dev/tools/copie.py python3 dev/tools/pwa_assets.py` (aucun serveur à lancer) refait les captures (accueil, Progrès, calendrier), avec `apercu` l'image du lien aussi ; elles montraient encore la v7.4, « semaines d'affilée » et l'ancien Progrès compris [fait v9.3.0].
- Feuilles (`#gsheet`, `#sheet`) : le bouton Retour d'Android les ferme (historique géré dans `12_plat.js`) ; ne pas appeler `history.back()` ailleurs pour les fermer.

### Minuteur (v7.4)
- Le minuteur (`TM`, `app.js` + `80_timers6.js`) ne dépend d'aucun écran : temps calculé sur l'heure réelle, état gardé dans `localStorage carnet-tm`, repris au démarrage (`tmRestore()` dans `v6Init`). Ne jamais l'arrêter en changeant de page.
- Écran plein (`#tmo`, la barre d'onglets reste au-dessus) ou mini-lecteur (`#tpill`) sur toutes les pages ; bouton Retour d'Android = réduire.
- Notifications : seulement ce que le téléphone permet (Android ; iPhone si l'appli est installée) ; elles ne se mettent pas à jour en direct, et les bips ne sonnent pas appli fermée. Ne pas prétendre le contraire.

### Compléments alimentaires (v7.5, `63_supp*.js`)
- Même principe que la nutrition : **pas un coach**. L'appli organise et enregistre ce que la personne saisit ; elle n'invente, ne calcule ni ne conseille aucun dosage, cycle ou supplémentation, ne suppose aucune compatibilité, et ne conseille jamais de doubler une dose oubliée. Avertissement « outil d'organisation » visible.
- Nutrition > Compléments (`#complements`, `S.ntab`), bloc d'accueil (`supp` dans `HCARDS`), 3e choix « Compléments » du Calendrier (`S.calMode='c'`, `#calSp`).
- Quatre modes distincts : `cont`, `cyc`, `ponc` (jours, dates ou à la demande), `def` (à définir : jamais en OFF, aucun rappel) ; la suspension (`sus`) est à part et ne touche pas au cycle.
- Le passé ne bouge jamais : durée de cycle modifiée = nouveau segment `cy` à partir d'aujourd'hui ; changement de mode = ancien programme dans `hist`. Jours comptés en UTC (`spDn`/`spDk`), heures en heure locale. Une prise non validée n'est jamais comptée comme prise ; le journal garde nom, dose et heure (historique juste même si la fiche change). Moment de prise ajouté ou retiré = anciens moments dans `tkh` (v9.3, B-094).
- Rappels : seulement quand l'appli tourne (bandeau, ou notification Android / iPhone installé) ; appli fermée = agenda du téléphone (`.ics`, calendrier séparé « Compléments alimentaires », alarmes). Ne pas prétendre à des notifications programmées appli fermée : il faudrait un serveur (Web Push), non retenu.
- Fonctions `async` non visibles depuis Playwright : `spDrain()` et `spIcsOpen()` sont des fonctions normales qui renvoient une promesse.

### Voix (v7.2)
- Ne jamais retrouver une voix par son nom : sur iPhone, les mêmes noms existent dans plusieurs langues (cause des voix allemandes). Toujours `pickVoice()` (`app.js`) : voix de la langue de l'appli seulement, identifiant `S.voiceU` (voiceURI), sinon meilleure voix ; texte dit passé par `trS()`.
