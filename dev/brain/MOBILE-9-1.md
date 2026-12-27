# Cahier 9.1 : application mobile, fiabilité, expérience au toucher

> Demande du propriétaire du 2026-12-13, après la publication de la 9.0.0. Texte gardé mot pour mot ci-dessous [demande]. Étiquettes : voir `README.md`.

## Décisions du propriétaire (2026-12-13) [décision]
- Vrais téléphones : **version d'essai** à une adresse séparée (`…/Carnet/essai/`), données séparées des vraies données, bandeau « ESSAI » ; le propriétaire et un proche testent sur leurs téléphones ; publication pour tous seulement après son feu vert. L'adresse resservira pour les versions suivantes. (Essai terminé, retiré du site en v9.3.0 : D-2026-12-27-publie-93.)
- Face ID / empreinte (7D) : **étude seulement**, pas de code.
- Pas de nouvel onglet ; pas de nouvelle fonction parallèle ; l'architecture (PWA) est gardée.

## Ordre de priorité (mot pour mot)

Ordre de priorité à respecter
Je recommande de demander à ton développeur de respecter cet ordre :
Fiabilisation de l'éditeur d'exercices et des programmes.
Optimisation complète de la navigation et des interactions mobiles.
Amélioration de la stabilité et des enregistrements.
Optimisation tactile des espaces Progression et Nutrition.
Tests complets sur de vrais téléphones.
Publication de la version corrigée pour tous les comptes.
La direction finale : moins de complexité, moins de manipulations, moins de bugs et une qualité d'exécution nettement supérieure.

## Texte complet (mot pour mot)

COMPLÉMENT MAJEUR AU PROMPT MASTER — OPTIMISATION MOBILE, FIABILITÉ ET EXCELLENCE DE L’EXPÉRIENCE UTILISATEUR

1. EXIGENCE FONDAMENTALE : UNE VÉRITABLE APPLICATION MOBILE

Je souhaite que tu prennes en compte une exigence fondamentale dans toute la refonte : mon produit est une application mobile, et non un site web.

Je ne veux pas d’une interface de site internet simplement réduite aux dimensions d’un téléphone.

Toutes les décisions de conception, de navigation, de développement et d’ergonomie doivent être pensées prioritairement pour une application mobile.

Tu dois travailler sur l’application mobile existante, en conservant son architecture et ses technologies lorsqu’elles sont adaptées.

Ne crée pas une nouvelle version web, un tableau de bord desktop ou une interface destinée principalement aux ordinateurs.

Ne remplace pas l’application existante par un site encapsulé dans une WebView simplement pour faciliter le développement.

L’objectif est d’obtenir une expérience mobile naturelle, fluide, performante et cohérente avec les habitudes d’utilisation d’iOS et d’Android, selon les plateformes réellement prises en charge.

Le téléphone doit être considéré comme le support principal de conception, et non comme une version secondaire de l’application.

2. NAVIGATION ET ERGONOMIE MOBILE

Je souhaite que tu réalises un audit spécifique de la navigation actuelle et que tu améliores son ergonomie sans ajouter de nouveaux onglets inutiles.

A. Navigation

1. Navigation principale en bas de l’écran : étudier une barre de navigation inférieure permettant d’accéder facilement aux espaces principaux déjà existants.
2. Navigation accessible avec le pouce : placer les actions principales dans des zones facilement accessibles lorsque l’utilisateur tient son téléphone d’une seule main.
3. Actions contextuelles : afficher les actions principales en bas de l’écran lorsqu’elles sont nécessaires, sans multiplier les boutons permanents.
4. Fenêtres adaptées au téléphone : privilégier de petits panneaux remontant depuis le bas plutôt que des fenêtres superposées conçues pour ordinateur.
5. Navigation native : respecter les comportements de retour d’iOS et d’Android.
6. Navigation peu profonde : éviter de devoir ouvrir plusieurs sous-menus pour accéder à une fonctionnalité courante.

Ne crée pas de nouveaux onglets simplement pour organiser les améliorations. Conserve une navigation claire et peu encombrée.

B. Utilisation tactile

7. Zones tactiles suffisamment grandes : éviter les boutons minuscules et les éléments trop rapprochés.
8. Réorganisation tactile : prévoir des poignées de déplacement clairement identifiables pour les exercices et les autres éléments réorganisables.
9. Alternative au glisser-déposer : proposer également une méthode simple pour déplacer un élément vers le haut ou vers le bas.
10. Protection des actions destructrices : ne jamais supprimer un exercice ou une séance simplement parce que l’utilisateur effectue un balayage accidentel.
11. Retour tactile discret : utiliser les vibrations natives lors de certaines actions importantes lorsque le système le permet.
12. Pas de fonctionnalités dépendantes du survol : toutes les informations et actions doivent être accessibles au toucher.
13. Pas de défilement imbriqué inutile : éviter les écrans où plusieurs zones défilent indépendamment.
14. Mode portrait prioritaire : concevoir les écrans pour une utilisation verticale naturelle.
15. Animations légères : privilégier la fluidité et éviter les animations qui ralentissent les manipulations.

C. Adaptation de l’affichage

16. Respecter les zones système, l’encoche, la barre d’état et la zone inférieure du téléphone.
17. Adapter la hauteur des composants aux différentes tailles d’écran.
18. Adapter automatiquement les textes et les composants aux paramètres d’accessibilité.
19. Conserver une interface lisible lorsque l’utilisateur augmente la taille de police du système.
20. Éviter les tableaux nécessitant un défilement horizontal.
21. Utiliser des présentations verticales et compactes lorsque la largeur de l’écran est limitée.
22. Ne jamais couper un bouton, un nom d’exercice ou une information importante.
23. Préserver la position de défilement lorsque l’utilisateur modifie un élément.
24. Lorsque le clavier apparaît, faire défiler automatiquement l’écran si nécessaire afin que le champ actif et les commandes utiles restent accessibles.

3. CLAVIERS ET SAISIE MOBILE

Je souhaite une saisie particulièrement fluide et adaptée au téléphone.

Afficher automatiquement le clavier approprié selon le type de données.

Par exemple :

* Charges : clavier numérique avec décimales.
* Répétitions : clavier numérique.
* Quantités alimentaires : clavier numérique.
* Notes : clavier textuel.
* Dates : sélecteurs adaptés au système mobile.

Utiliser la convention française pour les nombres et les unités.

Prévoir :

* Le passage rapide d’un champ au suivant.
* La possibilité de fermer facilement le clavier.
* Une gestion correcte des virgules décimales.
* La conservation du champ actif.
* L’absence de masquage des boutons importants.
* La conservation de la position de défilement.
* Des modifications directes sans ouverture de formulaires supplémentaires.

Ne force pas l’ouverture automatique du clavier lorsque cela n’est pas pertinent.

L’objectif est que l’utilisateur puisse effectuer ses saisies rapidement, sans lutter contre le clavier ou devoir déplacer manuellement l’écran à chaque modification.

4. FIABILITÉ DE L’ÉDITEUR D’EXERCICES ET DES PROGRAMMES

C’est l’une de mes trois priorités absolues.

Je souhaite que tu réalises une vérification approfondie de la stabilité de l’éditeur d’exercices et de la gestion des programmes.

J’ai déjà rencontré des problèmes où :

* Les noms d’exercices trop longs compliquent leur manipulation.
* Le déplacement des exercices ne fonctionne pas correctement.
* L’ajout d’un programme bouleverse la présentation de l’écran.
* Certains éléments changent de position de manière inattendue.
* La réaffectation des séances est compliquée.
* La modification d’une partie du programme perturbe les autres éléments.

Ces problèmes doivent être traités comme des priorités de fiabilité, pas comme de simples détails esthétiques.

A. Gestion des exercices

1. Stabilité de la structure : ajouter un exercice ne doit pas déplacer des éléments sans raison.
2. Gestion des noms longs : les noms d’exercices doivent rester entièrement accessibles et leur longueur ne doit jamais empêcher leur déplacement, leur modification ou leur sélection.
3. Hauteur dynamique : adapter automatiquement la hauteur des lignes lorsque les noms sont longs.
4. Déplacement fiable : garantir que la réorganisation au toucher fonctionne avec les exercices courts comme avec les exercices longs.
5. Modification indépendante : modifier un exercice ne doit pas modifier involontairement les autres exercices.
6. Réorganisation sans perte de données : le déplacement ne doit jamais entraîner la disparition d’un exercice, de ses séries ou de ses paramètres.
7. Position stable : les éléments ne doivent pas changer de position sans raison pendant une modification.

B. Gestion des programmes et des séances

8. Ajouter un programme ne doit pas bouleverser la présentation de l’écran.
9. Les boutons et informations ne doivent pas changer de position sans raison.
10. L’ordre des exercices doit rester stable.
11. La modification d’un programme ne doit pas modifier les anciennes séances enregistrées.
12. Édition d’un programme en place : pouvoir modifier son contenu sans devoir recréer toute la programmation.
13. Réaffectation simplifiée : déplacer une séance vers un autre jour doit nécessiter le moins de manipulations possible.
14. Réaffectation sans duplication : déplacer une séance programmée doit éviter de créer deux occurrences involontaires.
15. Prévisualisation des changements : pouvoir vérifier une modification importante de programme avant de la confirmer.
16. Gestion des modifications successives : les modifications d’un programme doivent rester cohérentes même lorsque plusieurs exercices sont ajoutés, supprimés ou déplacés successivement.
17. Conserver les liens entre les routines, les exercices et les séances réalisées.
18. Ne jamais modifier rétroactivement les performances historiques lors d’une modification de routine.

C. Sécurité des modifications et enregistrements

19. Verrouillage logique de la structure pendant une modification : éviter les déplacements ou suppressions involontaires pendant une opération en cours.
20. Récupération après fermeture : retrouver les modifications non finalisées après une fermeture accidentelle de l’application.
21. Préservation des brouillons : conserver les informations saisies même lorsque l’utilisateur quitte temporairement l’application.
22. Prévention des doubles enregistrements : empêcher qu’un double toucher ou une opération relancée crée deux séances identiques.
23. Contrôle de cohérence : vérifier qu’une séance créée est bien présente dans l’historique après son enregistrement.
24. Gestion des erreurs : fournir un retour compréhensible lorsqu’une opération échoue.
25. Annulation des modifications : permettre de revenir sur une opération accidentelle lorsque cela est techniquement possible.

5. PROGRESSION : UNE EXPÉRIENCE GRAPHIQUE PENSÉE POUR LE MOBILE

L’espace Progression est déjà prévu dans le prompt master. Je ne demande donc pas de recréer ses fonctionnalités, mais d’améliorer considérablement la façon dont elles sont présentées et utilisées sur téléphone.

A. Graphiques

1. Graphiques pleine largeur adaptés au mobile : utiliser intelligemment la largeur disponible sans créer de graphiques trop petits.
2. Interaction au toucher : pouvoir toucher un point, une barre ou une zone du graphique pour afficher les valeurs correspondantes.
3. Détails contextuels : afficher les informations précises d’une séance lorsqu’on sélectionne une donnée.
4. Navigation entre exercices : passer rapidement d’une fiche d’exercice à une autre.
5. Une visualisation principale à la fois : éviter de présenter trop de graphiques simultanément sur un petit écran.
6. Sélecteurs de période compacts : pouvoir modifier rapidement la période d’analyse.
7. Comparaisons lisibles : afficher clairement les anciennes et nouvelles valeurs sans tableaux trop larges.
8. Historique vertical : privilégier une chronologie naturelle plutôt que des colonnes multiples.
9. Conservation des filtres : revenir à un graphique sans perdre la période et l’exercice précédemment sélectionnés.
10. Graphiques interactifs : permettre la sélection des valeurs, le déplacement dans le temps et le zoom lorsque cela apporte une réelle utilité.
11. Affichage des valeurs : rendre les données importantes compréhensibles sans obliger l’utilisateur à interpréter seul le graphique.
12. Adaptation aux écrans étroits : éviter les légendes, échelles et étiquettes qui se chevauchent.

B. Fiches de progression

Chaque fiche d’exercice doit rester facilement consultable sur téléphone.

Je souhaite :

* Une présentation verticale claire.
* Les indicateurs principaux en haut de l’écran.
* Un graphique principal occupant une place suffisante.
* Un historique accessible en faisant défiler naturellement la page.
* Des commandes de période simples.
* Une navigation rapide vers les autres exercices.
* Une possibilité de retrouver la séance correspondant à une performance.

Ne multiplie pas les fenêtres et les menus.

6. EXPÉRIENCE NUTRITIONNELLE MOBILE

La philosophie de la nutrition demeure strictement celle du prompt master : calories et protéines uniquement.

Je ne souhaite pas développer un système nutritionnel complexe.

Je veux simplement améliorer les interactions mobiles suivantes :

1. Ajout express : ajouter un aliment depuis l’écran nutrition sans multiplier les étapes.
2. Correction au toucher : modifier une quantité en touchant directement sa valeur.
3. Clavier adapté : faciliter l’entrée des grammages et des décimales.
4. Panneau d’ajout rapide : rechercher et sélectionner un aliment sans quitter complètement la journée en cours.
5. Validation des estimations : présenter clairement les valeurs proposées avant leur enregistrement, notamment lorsque les quantités sont approximatives.
6. Historique journalier fluide : passer d’une journée à une autre avec une présentation compacte.

Ces améliorations ne doivent pas entraîner la création de catégories nutritionnelles supplémentaires, d’indicateurs complexes ou de nouvelles contraintes de saisie.

7. INTÉGRATION AUX FONCTIONNALITÉS NATIVES DU TÉLÉPHONE

Étudier les possibilités d’intégration suivantes lorsqu’elles apportent une réelle valeur ajoutée.

A. Partage natif

Utiliser la feuille de partage native d’iOS ou d’Android pour exporter des données ou transmettre un rapport.

Ne pas créer un système de partage propriétaire inutilement complexe.

B. Permissions contextuelles

Ne demander l’accès au microphone, aux photos ou aux données de santé que lorsqu’une fonctionnalité nécessite réellement cette autorisation.

Expliquer clairement la raison de chaque demande d’autorisation.

Ne jamais demander toutes les permissions dès le premier lancement de l’application.

C. Notifications facultatives

Permettre de configurer ses propres rappels si l’utilisateur le souhaite.

Aucune notification quotidienne ne doit être imposée.

Éviter les notifications répétitives ou les sollicitations inutiles.

D. Protection biométrique facultative

Étudier l’utilisation de Face ID ou de l’authentification biométrique compatible avec le système pour protéger l’accès à l’application.

Cette fonctionnalité doit rester facultative et ne pas gêner l’accès quotidien.

E. Reprise après interruption

Conserver le contexte lorsqu’on quitte temporairement l’application pour consulter une autre application.

Par exemple :

* Revenir sur une séance sans perdre les informations en cours d’encodage.
* Reprendre une modification de programme.
* Retrouver un champ nutritionnel non finalisé.
* Conserver la position de l’utilisateur dans une liste ou un historique.

L’application ne doit pas réinitialiser inutilement les écrans après un changement d’application.

8. COMPATIBILITÉ ET QUALITÉ DE L’EXPÉRIENCE MOBILE

Toutes les améliorations doivent être testées sur de véritables environnements mobiles et pas uniquement dans un navigateur ou sur un aperçu de développement.

Vérifier notamment :

* Les différentes tailles d’écran prises en charge.
* La navigation au toucher.
* L’affichage du clavier.
* Les champs numériques.
* La gestion des longs noms d’exercices.
* Le déplacement des exercices.
* L’ajout et la modification des programmes.
* La réaffectation des séances lorsqu’elle est disponible.
* La conservation des données après fermeture de l’application.
* La reprise après une interruption.
* Le fonctionnement hors connexion lorsque l’architecture le permet.
* La fluidité des graphiques.
* La stabilité des interfaces après ajout ou suppression d’éléments.
* La compatibilité avec les comptes existants.
* La cohérence entre les différentes plateformes mobiles maintenues.

Effectue les tests en utilisant réellement l’application comme un utilisateur.

Ne valide pas une interface uniquement parce que son code ne présente aucune erreur.

Vérifie que les interactions sont intuitives et que les opérations sont réellement réalisables au doigt.

9. TROIS PRIORITÉS ABSOLUES POUR LA PHASE DE REFACTORISATION

Je souhaite que tu accordes une importance particulière aux trois chantiers suivants.

PRIORITÉ 1 — FIABILISER TOTALEMENT L’ÉDITEUR D’EXERCICES ET DE PROGRAMMES

C’est une priorité majeure.

Je veux que tu règles durablement les problèmes de déplacement, de manipulation des exercices, de noms trop longs, de réorganisation des écrans et de réaffectation des séances.

Il faut garantir qu’ajouter, déplacer ou modifier un élément ne casse jamais l’organisation de l’écran.

Une opération simple doit rester fiable, même lorsqu’un programme contient beaucoup d’exercices et de séries.

La stabilité de l’éditeur doit être vérifiée techniquement et visuellement.

PRIORITÉ 2 — CONSTRUIRE UNE EXPÉRIENCE ENTIÈREMENT PENSÉE POUR LE POUMCE ET LE TÉLÉPHONE

Ne te contente pas de réduire les dimensions des interfaces existantes.

Les tableaux, menus, formulaires, graphiques et commandes doivent être repensés pour le toucher.

Je veux une utilisation naturelle :

* Les actions principales sont faciles à atteindre.
* Les champs sont faciles à modifier.
* Les déplacements sont intuitifs.
* Les menus sont simples.
* Les informations restent lisibles.
* Les écrans ne sont jamais surchargés.

L’utilisateur doit pouvoir effectuer les actions principales rapidement, même en tenant son téléphone d’une seule main.

PRIORITÉ 3 — TESTER LES VÉRITABLES PARCOURS SUR TÉLÉPHONE

Je veux que tu réalises de véritables tests d’utilisation.

Ne te limite pas à vérifier que les boutons fonctionnent individuellement.

Effectue des parcours complets :

1. Ouvrir l’application.
2. Ajouter ou modifier une séance.
3. Déplacer plusieurs exercices.
4. Ajouter et modifier des séries.
5. Enregistrer l’entraînement.
6. Modifier un programme.
7. Réaffecter une séance.
8. Enregistrer des aliments.
9. Consulter les graphiques.
10. Fermer puis relancer l’application.
11. Vérifier la conservation des données.

Réalise ces tests sur différents appareils et différentes dimensions d’écran compatibles.

L’objectif est de détecter les difficultés invisibles lorsqu’on examine uniquement le code.

10. CONVICTION ET PHILOSOPHIE FINALE DE DÉVELOPPEMENT

Je souhaite que tu comprennes parfaitement la direction que je veux donner à ce projet.

Il faut maintenant arrêter d’empiler les fonctionnalités et se concentrer sur la construction d’un produit mobile extrêmement bien exécuté.

Je ne cherche pas à avoir l’application qui possède le plus de boutons, le plus grand nombre de menus ou le plus de fonctionnalités sur le marché.

Je cherche une application qui fait parfaitement les choses essentielles.

La différence doit se faire sur :

* La rapidité des manipulations.
* La stabilité des interfaces.
* La fiabilité de l’enregistrement.
* La simplicité de navigation.
* La précision des données.
* La qualité des graphiques.
* La facilité à consulter son historique.
* La cohérence de l’expérience sur téléphone.
* Le plaisir d’utiliser quotidiennement l’application.

Une fonctionnalité qui fonctionne techniquement mais qui rend l’application plus compliquée ne doit pas automatiquement être considérée comme une amélioration.

Chaque évolution doit être évaluée selon son utilité réelle.

Je préfère une application avec moins de fonctionnalités, mais parfaitement réalisées, qu’une application avec cinquante fonctionnalités supplémentaires mal intégrées.

Ne modifie pas une partie de l’application sans examiner les conséquences sur les autres espaces.

Ne déplace pas des éléments uniquement pour donner l’impression d’une nouvelle interface.

Ne crée pas de nouveaux onglets sans nécessité.

Ne multiplie pas les paramètres.

Ne sacrifie jamais la fluidité pour une fonctionnalité secondaire.

11. MÉTHODE DE VALIDATION AVANT DE CONSIDÉRER LE TRAVAIL TERMINÉ

Avant de considérer cette refonte comme terminée, effectue une comparaison entre l’ancienne et la nouvelle expérience.

Vérifie notamment :

* Le nombre de manipulations nécessaires pour déplacer un exercice.
* La facilité de modification des exercices aux noms longs.
* Le temps nécessaire pour modifier une routine.
* La facilité de réaffectation d’une séance.
* La facilité d’utilisation des graphiques sur téléphone.
* Le nombre d’étapes nécessaires pour enregistrer un aliment.
* La stabilité de l’interface après plusieurs modifications successives.
* La récupération des données après interruption.
* Le fonctionnement réel sur plusieurs comptes.

Identifie les régressions éventuelles et corrige-les avant publication.

Ne présente pas une fonction comme terminée tant que son comportement n’a pas été vérifié dans l’application.

Fournis un bilan indiquant les problèmes identifiés, les corrections effectuées et les tests réalisés.

12. RÉSULTAT FINAL RECHERCHÉ

Je veux obtenir une véritable application mobile de suivi sportif :

* Simple à manipuler avec les doigts.
* Entièrement pensée pour les smartphones.
* Lisible et agréable sur les différentes tailles d’écran.
* Extrêmement stable.
* Fiable dans l’enregistrement des données.
* Fluide dans les manipulations.
* Cohérente entre tous ses espaces.
* Agréable à utiliser quotidiennement.
* Axée sur l’entraînement et la progression.

Les fonctionnalités déjà définies dans le prompt master restent les fondations du produit. Le présent complément doit les renforcer, améliorer leur ergonomie et corriger leurs éventuels problèmes, sans créer de fonctionnalités parallèles ou de doublons.

Ma priorité n’est plus d’augmenter le nombre de fonctionnalités de l’application. Ma priorité est d’atteindre un niveau d’exécution, de simplicité et de fiabilité extrêmement élevé sur mobile.

---

## Étude : déverrouillage par Face ID / empreinte (décision du propriétaire : « Étude seulement (Recommandé) », aucun code) [envisagé]
- Possible dans une appli web installée : WebAuthn (clé d'accès, « passkey ») demande Face ID, Touch ID ou l'empreinte Android. Safari le permet depuis iOS 16, Chrome Android aussi.
- Limite principale : Carnet n'a ni compte ni serveur. Sans serveur, la vérification se fait seulement sur le téléphone : c'est un verrou de confort (comme un écran de code), pas une vraie protection. Les données restent lisibles par quelqu'un qui débloque le téléphone et ouvre les outils du navigateur.
- Vraie protection = chiffrer les données avec une clé tirée de Face ID (extension PRF de WebAuthn, iOS 18 et Android récents). Risque : clé d'accès supprimée, nouveau téléphone ou bug du système = données illisibles pour toujours. Il faudrait une sauvegarde chiffrée de secours (le fichier « Exporter avec un mot de passe » existe déjà).
- Recommandation : ne pas le faire maintenant. Le verrouillage du téléphone protège déjà l'appli ; l'export avec mot de passe protège les fichiers. À reconsidérer seulement si un utilisateur le demande (données sensibles sur un téléphone partagé), d'abord comme simple verrou facultatif, désactivé par défaut.
