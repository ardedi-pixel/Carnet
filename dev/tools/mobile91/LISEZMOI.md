# Tests mobiles 9.1 (toucher simulé)

À lancer depuis ce dossier, serveur local sur le port 8768 à la racine du dépôt (`python3 -m http.server 8768 --bind 127.0.0.1`), après `python3 dev/build.py`.

| Script | Ce qu'il vérifie |
|---|---|
| `p1.py [profil…]` | éditeur et formulaire au doigt sur 5 profils (iPhone SE 3e gén., iPhone 15, iPhone 15 Pro Max, Pixel 7, Galaxy S24) : poignée, glisser jusqu'en bas, geste interrompu, virgule, double enregistrement, saut du champ « Ajouter », brouillon, aperçu |
| `audit.py [profil…]` | cibles sous 44 / 24 px par écran, déplacer un exercice, reporter une séance, bilan du mois ; écrit `audit.json` |
| `en91.py` | textes 9.1 en anglais (aucun texte français), point décimal |
| `caps91.py` | captures 390 × 844 et 375 × 667, 4 saisons + Nuit + Minimal, débordement, contraste AA, champs sous 16 px |
| `essai_chk.py` | version d'essai (`essai/`, retirée en 9.3.0 ; à relancer seulement pour un nouvel essai) : bandeau, version, données séparées, service worker, polices, fichiers manquants |

Le toucher passe par CDP (`Input.dispatchTouchEvent`) dans Chromium : ce n'est ni Safari ni un vrai téléphone. Résultats de la 9.1 : `dev/PLAN.md`, v9.1.0.
