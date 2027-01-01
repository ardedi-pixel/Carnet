# Reprise : finir et publier la 9.5.0

> Écrit le 2027-01-01 pour une nouvelle conversation. Fiche provisoire : la marquer [obsolète depuis v9.5.0] une fois la version publiée.

## Où on en est
- **En ligne : 9.3.0** (`main`, commit c075d0b ; `version.json` relu le 2027-01-01) [test]
- **Prête, pas publiée : 9.5.0**, sur la branche `claude/determined-hawking-qaqngc`. Contient : interface refaite sur tous les écrans, flash blanc à l'ouverture corrigé, 32 badges et leur animation (la 9.4.0 n'est jamais sortie seule). Aucun code connu à écrire ; il reste à comprendre deux refus du contrôle.
- **Accord de publication sur `main` : donné le 2026-12-28 pour la 9.5.0 seule**, et seulement si `qualite.py` dit TERMINÉ [décision]
- **Identité « manga seinen » : en pause**, rien dans la 9.5. Ne rien reprendre sans nouvelle demande (D-2026-12-28-seinen).

## Contrôle complet du 2026-12-28 : pas terminé
- **Passés sur la version exacte (16)** : construit, code, iphone, version, textes, style, securite, surete 86/86, chiffres, badges, abime, pieges, lisible, images, mobile, regressions 896/896 [test]
- **Refusé, `robot`** : 1291 touchers, 0 problème, mais « 1 sorte vue mais jamais touchée ». Dans un passage complet, `robot()` de `qualite.py` exige zéro. Le nom de ce bouton n'a pas été gardé : relancer `robot.py` directement et lire la ligne « vus mais jamais touchés (1) ». Seul le premier des quatre passages a tourné [test]. Cause inconnue
- **Refusé, `webkit`** : 66 écrans et 6 parcours, 0 problème ; c'est son robot qui s'est arrêté : « jamais vrai : ()=>!!(window.__rb&&window.__t9) · Calendrier > Semaine ». Page pas prête à temps, sans doute la machine chargée par deux contrôles à la fois [hypothèse] : le relancer seul
- **À refaire, `majour`** : il est passé (22/22), mais depuis la 9.2.1, car la copie de travail avait un `origin/main` en retard. Son résultat est retiré de `dev/qualite.json`. Faire `git fetch origin main` d'abord et vérifier que la ligne dit « 9.3.0 vers 9.5.0 »
- **Pas lancés sur cette version : `ouverture` et `vitesse`** (réussis sur une version précédente seulement) ; les lancer seuls, ils mesurent des temps

Les résultats sont liés aux fichiers publiés : changer `dev/src` puis reconstruire les annule tous ; changer `dev/tools`, `dev/brain` ou `dev/PLAN.md` n'annule rien.

## Ce qui reste, dans l'ordre
1. `git fetch origin main claude/determined-hawking-qaqngc`, se placer sur la branche, vérifier que `git show origin/main:version.json` dit 9.3.0.
2. `python3 dev/tools/qualite.py bilan`, puis `majour`, `robot`, `webkit`, puis `ouverture vitesse`, les longs un par un (robot environ 20 min par passage, webkit environ 20 min). Variables : `PYTHONDONTWRITEBYTECODE=1 TZ=Europe/Paris`. Lancer en arrière-plan.
3. Modifiés le 28, preuves pas relancées : `python3 dev/tools/epreuve.py surete` (nouveau cas), `epreuve.py film film2 attente` (`film_wk.py` changé), `epreuve.py robot`.
4. Quand c'est TERMINÉ : mettre à jour `STATE.md` (résultat, publication), `brain.py build`, `check`, `sync`, commit, pousser la branche.
5. Publier : pousser le même commit sur `main` (avance simple, jamais de force), `python3 dev/tools/qualite.py en-ligne`, relire `version.json` en ligne.
6. Message au propriétaire : lien et « 9.5.0 », ce qui a bougé (ci-dessous), simulé seulement (jamais un vrai iPhone ni Safari), puis lui demander écran par écran ce qui ne lui plaît toujours pas. Il a dit « j'aime pas mon appli comme elle est » en regardant la 9.3.0.

Un refus se dit tout de suite au propriétaire : deux fois, il n'a pas été prévenu.

## Ce qui bouge dans la 9.5 (à lui dire)
Croix de fermeture toujours visible sur chaque feuille ; chiffres de l'accueil sans icône ni anneau ; prochaine séance prévue en une ligne ; « + Nouveau programme » en bas ; Programmes devient une page avec flèche retour ; « Jour de repos » sous le jour ; « Dupliquer » et « Déplacer la séance » dans des lignes à ouvrir ; onglets masqués en bas d'Outils ; Nutrition : saisie juste sous les compteurs, journal après ; Skills : « n/total » seulement ; « Revoir l'introduction » dans Réglages ; un seul titre par page ; neuf tailles de texte. Détail : D-2026-12-28-publie-95 et `dev/PLAN.md` v9.5.0.

## Flash blanc à l'ouverture (signalé trois fois, B-116)
- Corrigé dans la 9.5 (fond noir dès le premier dessin) ; il reste visible tant que la 9.3 est en ligne, et peut revenir une fois à la première ouverture après la mise à jour.
- S'il reste ensuite : 1) iPhone en mode sombre, fermer puis rouvrir : plus de blanc = écran vide de l'iPhone lui-même, qu'on peut seulement raccourcir [hypothèse] ; 2) Réglages, toucher la ligne de version tout en bas : deux temps en ms à envoyer (`opnMs`, `90_settings6.js`) ; 3) enregistrement d'écran ; 4) icône installée avant la v6.3.0 : exporter une sauvegarde, ajouter l'appli une deuxième fois, importer, vérifier, et seulement alors supprimer l'ancienne icône (la supprimer efface ses données).

## À savoir
- Poids : 443 943 octets compressés pour une limite de 445 000 (`vitesse.py`) : presque plus de marge.
- Prochain numéro de bug : B-121. Décisions et exigences : `DECISIONS.md`, `REQUIREMENTS.md`.
- `qualite.py` ne montre qu'une partie des refus : lancer l'outil lui-même pour la liste entière. Entre deux touchers au même endroit dans un test, attendre au moins 450 ms.
- En attente du propriétaire, sans urgence : retours sur vrais téléphones, « Parler » dans l'appli installée sur iPhone, les 81 dips à corriger en EMOM, EMOM et Pyramide au même endroit, choix dans `CONCURRENCE.md`.
