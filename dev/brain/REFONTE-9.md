# Refonte 9.0 : carnet après séance, mémoire, nutrition minimale, progression

Demande du propriétaire reçue le 2026-12-13 [demande]. Rien n'est encore codé [obsolète depuis v9.0.0 : tout est codé, voir « Suivi de la refonte » et `dev/PLAN.md`]. Ce fichier est le cahier de la refonte : le lire en entier avant de commencer.

## Décisions du propriétaire (2026-12-13) [décision]
- **Principe général** : une fonction « intelligente » n'existe que si elle simplifie l'usage. Le préremplissage doit réduire la saisie. La nutrition se limite aux calories et aux protéines. Le tableau de bord Progression montre 3 indicateurs essentiels, pas une accumulation de statistiques.
- **Langues** : garder le français et l'anglais, **retirer le néerlandais** partout (interface, PDF, partage, notifications, réglages, dictionnaire `94_dict.js`, `95_i18n.js`, `10_core6.js`, `90_settings6.js`). Un utilisateur réglé en néerlandais passe en français à l'ouverture (migration) [obsolète depuis v9.0.0 : il passe en **anglais**, choix de Claude à confirmer par le propriétaire, voir DECISIONS D-2026-12-13-refonte-9].
- **Mode séance en direct** (`68_live.js`) : **retiré** du parcours. Le minuteur indépendant (`80_timers6.js`) reste dans Outils. Une séance en direct en cours au moment de la mise à jour doit être récupérée dans le formulaire, sans perte.
- **Publication** : **tout en une fois**, version 9.0.0 sur `main`, après tous les tests. Accord de publier donné par la demande elle-même (« que tu publies la mise à jour de production »).
- **Où** : refonte faite dans une nouvelle conversation (celle-ci était trop longue).

## Faits utiles [code]
- PWA statique sur GitHub Pages (`main`). **Pas de serveur ni de compte** : chaque téléphone garde ses données en local (`localStorage`). « Le compte » d'un proche = son propre téléphone. Ses données restent privées par construction ; elle reçoit la mise à jour quand le service worker voit la nouvelle version (`version.json`, cache de `sw.js`). Ne jamais dire « disponible » avant d'avoir vérifié en ligne `version.json` et le cache.
- Pas de magasin d'applications : aucune étape de store.
- Données `S.v` = 11 ; nouvelle clé de `S` → `EXTRA` (`10_core6.js`). Toute migration : ajouter une étape, la tester sur une copie de vraies données (sauvegarde v8.8.3) avant publication.
- Nutrition actuelle (`62_nutri.js`, `58_foods.js`) : déjà kcal + protéines, objectifs saisis, favoris `S.nut.pins`, base d'aliments locale pour préremplir. Anciennes clés (glucides, etc.) gardées dans les données. Manque : **saisie en texte naturel**.
- Formulaire de séance : `openForm`, `drawForm`, `drawPerf`, `submitForm`, `showRecap6` (ordre v8.8.2 dans FEATURES.md F-formulaire), séries `plSetRows`, `perfSets`, reprise `pfReprise` (`86_saisie.mjs`), effort `87_effort.mjs` (`effMode`, `renderSeEd`), records `autoRecs`, analyse `69_perf.js` (`pfPanel`), `77_ana.js`, stats `70_stats6.js` (`renderStatsPage`, `chart6`, `cmpPanel`), bilans `81_bilan.js`, propositions `anOver` (jamais appliquées seules).
- Trouver le reste : `python3 dev/brain/tools/brain.py find "<termes>"`, `graphify explain "fonction()"`, `graphify affected "fonction()"`.

## Plan (ordre imposé par le propriétaire)
1. **Audit** (avant de coder) : parcours actuels et nombre de touchers pour : ajouter un exercice, saisir une séance complète, saisir un aliment, modifier charge et répétitions, retrouver une ancienne séance, voir ses progrès. Noter les chiffres « avant » (ils servent au bilan final). Lister boutons et menus redondants onglet par onglet. Risques de perte de données.
2. **Entraînement post-séance** :
   - une seule page de saisie : routine (programme) ou séance vierge, ou « dupliquer une séance passée » ;
   - par exercice, **tableau de séries éditable** (Série · Charge · Répétitions · RIR, RPE en option) : + série, dupliquer, supprimer (avec annulation), valeurs modifiables sur place ;
   - exercices réordonnés par glisser-déposer (et boutons haut/bas pour l'accessibilité) ;
   - techniques avancées conservées dans une option secondaire par série ou exercice : échauffement, pyramide, dégressive, superset, échec ; lest et assistance conservés ;
   - RPE et RIR facultatifs, saisie en un toucher (puces), expliqués en une ligne ;
   - notes facultatives ; durée facultative ;
   - brouillon enregistré automatiquement (reprise après fermeture) ;
   - modifier une séance enregistrée depuis l'historique ;
   - séance improvisée possible.
3. **Mémoire des exercices** (automatique, sans réglage) : en ajoutant un exercice, préremplir séries, charges, répétitions, RIR/RPE de la dernière fois (valeurs grisées ou modifiables directement), afficher « dernière fois : … » et l'écart avec la séance précédente.
4. **Nutrition minimale** : total du jour kcal et protéines, liste des aliments, ajouter/modifier/supprimer, objectifs saisis par l'utilisateur (facultatifs), favoris. **Saisie naturelle hors ligne** : analyser « 3 œufs, une boîte de sardines et un sandwich au poulet » avec une table locale d'aliments courants (valeurs de référence type CIQUAL, portions types), montrer l'estimation ligne par ligne **avant** d'enregistrer, demander une précision quand la quantité ou l'aliment est ambigu (jamais inventer), tout reste modifiable. Saisie manuelle nom + kcal + protéines. Retirer de l'écran tout ce qui n'est pas kcal/protéines (garder les anciennes données).
5. **Progression** : premier écran = 3 cartes : **Évolution générale**, **Records personnels** (nouveaux et améliorations), **Régularité** (fréquence sur la période). Détail à la demande : choisir un exercice, période (7 j, 1 mois, 3, 6, 12 mois, tout), type de graphique proposé selon la donnée (courbe/barres pour l'évolution, aire pour le volume, anneau pour une répartition seulement), comparaisons factuelles (« Développé couché : +5 kg par rapport à la séance précédente »), charges, répétitions, volume, séries, fréquence, records, poids du corps. Repères automatiques seulement s'ils sont vrais (charge en hausse, plus de répétitions à charge égale, volume en hausse, record, régularité), jamais de conclusion que les données ne permettent pas.
6. **Résumé après enregistrement** : exercices, séries, volume, records, écart avec la séance précédente, durée si saisie.
7. **Interface générale** : revue onglet par onglet, regrouper, retirer les doublons, fonctions avancées en second niveau sans disparaître. Respecter `REQUIREMENTS.md` (minimaliste, pas d'émojis, contrastes AA, iPhone et Android égaux).
8. **Néerlandais retiré**, anglais à jour pour tous les nouveaux textes (`i18n_static.py` → `total 0`).
9. **Tests et publication** : voir ci-dessous, puis 9.0.0 aux 4 endroits (`APP_V`, `APP6`, `version.json`, cache `sw.js`), `dev/PLAN.md`, mémoire (`/cerveau-maj`), push `main`, vérifier en ligne.

## Tests obligatoires (Playwright `dev/t16.py` + nouveaux)
Ajout/suppression d'exercices ; modification répétitions et charges ; ajout, suppression, duplication de séries ; tableau de séries ; pyramide, dégressive, superset, échauffement, échec conservés ; préremplissage ; duplication d'une séance ; enregistrement post-séance ; modification d'une ancienne séance ; brouillon récupéré ; séance en direct en cours récupérée ; nutrition (texte naturel, ambiguïté demandée, correction manuelle, favoris, totaux exacts) ; graphiques (valeurs exactes, changement de type) ; tableau de bord Progression ; historique cohérent ; **migration de vraies anciennes données sans perte** (séances, routines, records, nutrition, notes, mesures, réglages) ; utilisateur en néerlandais migré ; aucun texte néerlandais ; deux profils (deux contextes de navigateur) indépendants ; version en ligne après déploiement. Tailles 390 × 844 et 375 × 667, 4 saisons, Nuit et Minimal.

## Bilan final attendu par le propriétaire
Espaces refondus ; simplifications ; nouveautés ; avancé conservé ; problèmes corrigés ; tests et résultats ; nombre de touchers avant/après ; risques et limites ; comment la mise à jour arrive aux autres téléphones ; ce qui reste. Ne jamais dire « fini » ou « publié » sans l'avoir vérifié.

## Audit (2026-12-13, version 8.8.3) [code]
- **Saisie de séance** (`#sheet`, `openForm`/`drawForm`/`drawPerf`/`submitForm`, séries `plSetRows` dans `67_plan.js`) : formulaire de 2 119 px avant le premier exercice (date, lieu en grandes images, 7 types, moment, durée, catalogue complet d'exercices en puces). Par exercice : une ligne résumé (séries, rép., kg) puis « Détail par série » à ouvrir (une série à la fois, « + Série » vide, pas de dupliquer, pas de suppression d'une série précise). RPE/RIR seulement si activé dans Réglages. « Reprendre la dernière fois » = un bouton par exercice. Récap « Vérifie avant de coller » = une étape de plus. Bouton « Faire la séance en direct » au-dessus des performances.
- Parcours mesuré à la main (avant) pour 1 exercice, 3 séries de charges différentes : environ 20 actions (ouvrir, défiler, toucher l'exercice, ouvrir le détail, 2 × « + Série », 12 touchers/saisies, coller, confirmer).
- **Mode direct** (`68_live.js`, `lvStart`, état dans le stockage) : entrées : bouton du formulaire, « Commencer » de l'accueil (`plHomeLine`), programme.
- **Nutrition** (`62_nutri.js`) : déjà kcal + protéines, objectifs saisis, favoris `S.nut.pins`, base `58_foods.js` (100 aliments, portions). Ajouter un aliment : nom, quantité, kcal, prot, Ajouter (7 à 9 actions). Pas de saisie en texte libre.
- **Progrès > Stats** (3 593 px) : filtres lieu/type, carte du mois, bilans, rapport coach, « il y a 3 mois », 12 semaines, progression par exercice, répartition musculaire, récupération, lieux et types : tout au même niveau, aucun résumé en tête.
- **Langues** : `94_dict.js` (500 Ko, anglais + néerlandais), `95_i18n.js`, réglage de langue dans `90_settings6.js`.
- **Risques** : format des séances (`perf[x].sets`) lu par records, analyses, bilans, défis, partage, sauvegarde/fusion : garder le même format, ajouter seulement des champs facultatifs (`t` type de série, `sup` superset). Mode direct en cours au moment de la mise à jour : à convertir en brouillon. Utilisateurs en néerlandais : à basculer.

## Suivi de la refonte
- [x] Saisie de séance · [x] Résumé après enregistrement · [x] Mode direct retiré · [ ] Nutrition texte libre · [ ] Progrès 3 cartes · [ ] Néerlandais retiré · [ ] Tests · [ ] Publication
- Fait (2026-12-13, non commité) [code] :
  - `dev/src/js/61_seance9.js` : tableau de séries (s9Draw, s9Card, s9Row), mémoire (s9Fill, s9Last), menus série/exercice, glisser, superset, note, copie de séance (s9Copy, s9PastSheet), brouillon `carnet-draft9` (s9DraftSave/Get/Del, s9Open), Annuler avec retour (s9Cancel), panneau de choix `#s9pick`, résumé après enregistrement (s9Sum, s9Delta), conversion de `S.run` en brouillon (s9FromRun, lvBoot), `window.__t9` pour les tests.
  - `68_live.js` supprimé (copie dans le scratchpad) ; `run` gardé dans EXTRA (61_seance9) pour la migration ; 79_lib (branche 'lv' retirée), 67_plan (« Commencer » → « Noter », plSetRows/plPerfExtra retirés, s9Touched), 87_effort (RIR par défaut, imports live retirés), 60_form6 (récap avant enregistrement retiré), 45_msg6 (s9Sum), app.js (drawPerf, submitForm B-008, openForm, close, autoRecs.all), body.html (ordre du formulaire), `css/85_v90.css`.
  - Essais Playwright faits (scratchpad s9/s9.py, s9b.py) : ajout, préremplissage, échauffement, RIR, enregistrement, brouillon, Annuler, résumé, modification, copie, séance en direct convertie. Pas encore : t16, EN, captures 375, saisons.

