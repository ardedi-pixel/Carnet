# Version d'essai 9.1 : fiche de test sur vrais téléphones

> **Essai terminé le 2026-12-27** (D-2026-12-27-publie-93) : retiré du site avec la 9.3.0. Son adresse montre une page de fin ; s'il y reste des séances, elle les donne en fichier : dans l'appli, Réglages, Mes données, Importer. La suite est gardée pour un prochain essai. [obsolète depuis v9.3.0]

Décision du propriétaire (2026-12-13) : « Version d'essai (Recommandé) ». La 9.1 se teste d'abord sur de vrais téléphones, puis elle est publiée pour tout le monde seulement après le feu vert du propriétaire. [décision]

## Adresse et données
- Version d'essai : https://ardedi-pixel.github.io/Carnet/essai/ (un bandeau orange « ESSAI · données séparées » reste en haut de l'écran).
- L'appli normale (https://ardedi-pixel.github.io/Carnet/) reste en 9.0.0 et ses données ne sont ni lues ni modifiées par l'essai.
- L'essai démarre vide. Pour tester avec tes vraies séances : dans l'appli normale, Réglages, bouton « Exporter » ; puis dans l'essai, Réglages, bouton « Importer », et choisir ce fichier. Ça copie les données dans l'essai seulement.
- Pour l'ajouter à l'écran d'accueil : ouvrir l'adresse de l'essai dans Safari (iPhone) ou Chrome (Android), puis « Sur l'écran d'accueil ». Il s'appelle « Carnet essai » et ne remplace pas l'icône de l'appli normale.
- Chaque nouvel essai (après tes retours) s'annonce par « Nouvelle version disponible » dans l'essai.

## Parcours à faire (cocher ce qui marche, noter ce qui gêne)
1. Ouvrir l'essai depuis l'écran d'accueil.
2. Noter une séance : « Ma dernière séance » ou ajouter 5 exercices ou plus, dont un nom long.
3. Déplacer plusieurs exercices avec la poignée (les 6 points à gauche du nom) : la liste devient compacte pendant le geste ; aller jusqu'en bas en gardant le doigt près du bord de l'écran.
4. Commencer un déplacement puis être interrompu (appel, notification, retour à l'accueil) : rien ne doit bouger.
5. Modifier des séries : charge avec virgule (ex. 72,5), répétitions, ajouter et supprimer une série ; le bouton « Enregistrer la séance » doit rester visible au-dessus du clavier.
6. Enregistrer (toucher deux fois vite exprès) : une seule séance doit apparaître.
7. Programmes : modifier un programme, ajouter 3 exercices (le champ « Ajouter » ne doit plus sauter), glisser le dernier en premier, Enregistrer : lire le récapitulatif « Avant d'enregistrer », puis Confirmer.
8. Fermer l'appli en plein milieu d'une modification de programme, la rouvrir : Programmes affiche « Modification non enregistrée · Reprendre ».
9. Calendrier : toucher un jour prévu, « Reporter… », choisir un jour : pas de doublon.
10. Nutrition : écrire un repas en phrase, corriger une valeur, ajouter au jour.
11. Progrès : glisser le doigt le long des petits graphiques (la semaine et sa valeur s'affichent dessous) ; changer la période.
12. Fermer et rouvrir l'appli : vérifier que tout est encore là.

## À noter pour chaque problème
Téléphone (modèle), écran concerné, ce que tu as fait, ce qui s'est passé, une capture d'écran si possible.

## Testé par Claude avant l'essai (simulation, pas un vrai téléphone)
Voir `dev/PLAN.md`, section v9.1.0 « Tests ». Safari (WebKit) ne peut pas être lancé dans l'environnement de Claude : seul un vrai iPhone vérifie le comportement exact de Safari. [code]

> 2026-12-24 (v9.3.0) : essai corrigé, « 9.1.0-essai.3 » : « Supprimer toutes mes données » effaçait aussi les données de la vraie appli (B-048). En ligne seulement avec la publication de la 9.3.0. Essai plus ancien que la version publiée : retrait proposé au propriétaire, accepté le 2026-12-27 ; « 9.1.0-essai.3 » n'a jamais été publié. [obsolète depuis v9.3.0]
