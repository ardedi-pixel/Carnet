# Décisions du propriétaire

> Décisions confirmées, à respecter. Texte d'origine du CLAUDE.md (v8.8.0) conservé mot pour mot, une décision par version (titre = nœud du graphe), avec le code concerné (vérifié par `brain.py check`). Nouvelles décisions : en haut, avec la date et la raison. Étiquettes : voir `dev/brain/README.md`.

## Décisions depuis la v8.8.0

### D-2026-12-28-seinen Identité visuelle « manga seinen » (après la 9.5) : en pause [demande] [décision]
- Demande du propriétaire (2026-12-28, douze puis onze images à l'appui) : « Je ne veux pas d'une simple application noire avec quelques images de mangas ajoutées. Je veux une véritable identité artistique cohérente, reconnaissable et travaillée. » Inspiration : Baki, Vinland Saga, seinen réalistes ; personnages athlétiques et expressifs, encre, ombres et textures ; noir, blanc, gris et quelques couleurs d'accent ; ambiance mature, intense, parfois contemplative. Illustrations fortes sur les écrans importants, interface sobre là où on lit et où on note.
- Trois niveaux de liberté posés par le propriétaire : « Liberté maximale : direction artistique, illustrations, composition, typographie, couleurs et présentation. Liberté encadrée : ergonomie et navigation visuelle. Autorisation obligatoire : architecture, logique métier, fonctionnalités, stockage et structure des données. » Pour ces derniers : dire quoi, pourquoi et les risques, puis attendre son accord. Rien de ce qui existe ne disparaît.
- Ses images servent de base, toutes ; pas d'image générée, pas de recherche d'images libres de droits.
- Dépôt et site publics : **aucune de ces images n'y entre, jamais**. Elles restent sur son téléphone [hypothèse : fichier à part, ouvert une fois dans Réglages ; à lui proposer, parce que cela ajoute une fonction et un stockage].
- Ordre voulu : la 9.5 d'abord, publiée ; « après seulement tu commences à regarder pour la nouvelle DA ». Une nouvelle publication demandera un nouvel accord.
- **En pause depuis le 2026-12-28** : « Pour l'instant, on met en pause le projet truc animé, là finalement j'aime pas mon appli comme elle est. » Rien n'en est publié ni poussé ; ne rien reprendre sans une nouvelle demande. [décision]

### D-2026-12-28-publie-95 Version 9.5 : interface refaite, flash blanc corrigé, badges, publication [décision] [fait v9.5.0]
- Demandes du propriétaire : 2026-12-27, « retravaille l'entièreté de l'appli sur ces deux trucs-là [UI et UX] pour les perfectionner en fonction des besoins de l'appli et de comment elle pourrait être optimisée pour être prise au sérieux » ; 2026-12-28, « [les] deux petits flashs blancs […] avant l'animation du loup pour l'ouverture de l'appli est revenu. Corrige. », puis « publie d'abord tout ce qu'il y avait à faire avant mes prompts sur la nouvelle idée de DA […]. Une fois que tout ça c'est fait, tu publies ». Accord de publication sur `main` pour la 9.5.0 seulement : badges de la 9.4, interface 9.5, flash corrigé.
- Règles de l'interface depuis la 9.5 (à garder pour tout nouvel écran) :
  - neuf tailles de texte, pas d'autre : 12, 13, 15, 16, 18, 20, 24, 28, 34 px ;
  - une page = un titre, et c'est le nom de son onglet ou de son lien ;
  - un seul look pour « choisi » : fond de la couleur du texte, texte de la couleur du fond ;
  - un seul bouton plein par écran, l'action principale ; les autres en contour ;
  - une feuille se ferme par la croix en haut à droite, plus de « Fermer » ou « OK » seul en bas ;
  - pas d'icône à côté d'un chiffre qui se comprend seul, pas deux fois la même information sur un écran ;
  - « Comme il y a 12 j » au lieu de « +0 kg en 12 j ».
- Déplacé, rien de supprimé : Nutrition, la saisie passe juste sous les compteurs et le journal après ; Programmes, « + Nouveau programme » en bas de la liste ; Calendrier, « Jour de repos » sous le jour touché, « Dupliquer la séance » et « Déplacer la séance » dans des lignes à ouvrir ; onglets masqués, en bas d'Outils ; « Revoir l'introduction », dans Réglages avec « Partager l'appli ».
- Choix faits sans question, dans cette liberté ; le propriétaire peut refuser n'importe lequel.

### D-2026-12-27-badges-94 Version 9.4 : 32 badges, animation « Épinglé sur ta veste », look selon thème et saison [décision] [fait v9.5.0]
- Demandes du propriétaire (2026-12-27) : « Dans l'idée, créer plus de badges. Et quand on en débloque une animation plus cool visuellement pour l'utilisateur » ; puis, après la maquette (trois animations, 32 badges) et la question « Je code l'animation A et les 32 badges dans l'appli (version 9.4, sans la publier) ? » : « Ok, vérifie que tout est bien, que tu as tout bien fait, et que du coup, par exemple, les badges changent un peu de gueule en fonction de la saison ou du thème de l'appli utilisé. Rappelle-toi que là, la veste dans les screens […] c'est la veste du thème hiver de l'appli ». Accord pour coder, pas pour publier.
- La matière du pin's suit le thème, un petit détail suit la saison de la veste ; la forme, la couleur et le dessin de chaque badge ne changent jamais, pour qu'on le reconnaisse (`pinSvg`, `pinCol`).
- Choix faits sans question : aucun badge de fréquence, de série d'affilée ni de volume cumulé (D-v8.6 respectée) ; aucun texte de félicitation enfantin, pas d'émoji ; plusieurs badges d'un coup = un seul écran ; jamais pendant une saisie ni un minuteur ; un réglage à part, « Animation des badges » (`S.bdAn`, allumé par défaut) ; un badge gagné par un défi ou un objectif reste si on supprime ce défi ou cet objectif ; variantes faciles et totaux d'EMOM exclus de « 10 tractions en une série ».
- Code concerné : `71_pins.mjs`, `72_badges.mjs` (`badgeList`, `bdgShow`, `bdgAfter`, `bdgSync`), `91_v94.css`, `dev/tools/badges.py`

### D-2026-12-27-publie-93 Version 9.3 : publication, après quatre derniers points [décision] [fait v9.3.0]
- Demande du propriétaire (2026-12-27), en réponse à la liste « Encore conseillé » : « effectue tout ce que tu as dit dans Encore conseiller et ensuite publie. » Accord de commit et de publication sur `main` pour la 9.3.0 seulement.
- Progrès s'ouvre sur Stats, plus sur Mesures, à chaque ouverture de l'appli ; tant qu'elle reste ouverte, il garde le dernier sous-onglet touché. Ordre inchangé : Mesures, Stats, Records, Skills (`v6Init`).
- Version d'essai 9.1 retirée du site. À son adresse, une seule page dit que l'essai est terminé et mène à l'appli ; s'il reste des séances notées dans l'essai, elle les donne en fichier à importer. Rien n'est effacé (`dev/tools/essai.py`, commande `fin`).
- Dépôt public : plus de prénom, de métier, de ville ni de proche du propriétaire dans les notes, le code, les tests et le graphe. Écrire « le propriétaire » ; prénom d'exemple « Sacha ». `dev/tools/perso.py` le vérifie, `qualite.py` et `brain.py check` refusent sinon.
- L'historique git d'avant garde ces détails : pas réécrit. Passer le dépôt en privé demanderait un abonnement GitHub pour garder le site [envisagé].
- Publier avant le 1er janvier 2027 : ce jour-là le bilan du mois s'ouvre seul et, en 9.2.1, ne peut pas être fermé sur un petit écran (B-069).

### D-2026-12-23-progres-93 Version 9.3 : Progrès refait, audit complet, contrôle qualité [décision] [fait v9.3.0]
- Demande du propriétaire (2026-12-23) : test max du mois « Faire en sorte que je puisse cliquer sans que ça ouvre pour mon clavier » ; Progrès « c'est l'onglet le plus long alors et le moins bien fait, le plus que j'utilise le moins, alors que c'est censé être le plus important de cette application. Donc corrige la lisibilité, l'efficacité des graphiques et la pertinence. » ; puis un audit en 6 domaines (code, usage, performances, sécurité et fiabilité, tests, automatisation) avec « une liberté d'initiative ».
- Règles posées par le propriétaire pour cet audit : « Implémente directement les optimisations pertinentes et suffisamment sûres. » ; « Pour les changements importants, risqués ou susceptibles de modifier profondément le fonctionnement, présente d'abord ta recommandation. » ; « Ne modifie pas inutilement les fonctionnalités déjà opérationnelles » ; « Ton objectif n'est pas de rendre le projet plus gros, mais de le rendre meilleur. » ; « Si un contrôle échoue, la fonctionnalité ne doit pas être déclarée terminée. » (règle durable : REQUIREMENTS.md, R-qualite).
- Choix faits sans question, dans cette liberté :
  - test max : toucher Tractions, Pompes ou Dips montre la courbe, la saisie a son propre bouton (« Noter décembre ») ;
  - Stats : une seule période pour toute la page, une ligne par exercice, le reste (lieux et types, récupération, EMOM / AMRAP / For Time, bilans, rapport) dans des lignes à ouvrir ; Records : une ligne par record ; la fiche d'un exercice s'ouvre en le touchant ;
  - un échauffement ne compte nulle part dans Progrès ni dans les propositions (sauf si la personne n'a noté que ça) ;
  - le décor animé s'arrête 12 s après l'ouverture d'un écran (batterie) ; cartes, feuilles et barres deviennent opaques (lisibilité) ;
  - ressenti « Bof », « Bien », « Au top » sans émoji ; la ligne « Séance prévue » disparaît quand une pastille la montre déjà ; « + » seul à la place de « + Nouveau » sur un très petit écran ou en très grand texte ;
  - les notes de projet (`CLAUDE.md`, `dev/`, `graphify-out/`) ne sont plus servies comme pages web (`_config.yml`).
- Gardé tel quel, décisions plus anciennes : Mesures en premier sous-onglet de Progrès (D-v7.2 ; depuis le 2026-12-27 Progrès s'ouvre pourtant sur Stats, D-2026-12-27-publie-93), 1RM toujours présenté comme une estimation (D-v7.8), silhouette et plateaux seulement avec assez de données (D-v7.9), récupération facultative et descriptive (D-v8.0).
- Pas d'accord de publication dans ce message : la 9.3.0 reste sur la branche de travail tant que le propriétaire n'a pas dit oui. Accord donné le 2026-12-27 (D-2026-12-27-publie-93).

### D-2026-12-25-ouverture-93 Ouverture sans écran vide (9.3) [décision] [fait v9.3.0]
- Demande du propriétaire (2026-12-25) : « Régle aussi le problème que quand j'ouvre ou mes amis ouvrent l'appli, avant l'animation de traction ya une seconde où y'a des flash à l'écran genre des flash d'écrans blancs ». Cause et mesures : B-073.
- Choix faits pour y répondre :
  - l'écran d'ouverture est noir dans tous les thèmes : c'est la couleur de l'image de lancement du téléphone, figée au moment de l'installation ; le thème arrive avec l'accueil ;
  - la copie gardée sur le téléphone s'ouvre d'abord, le site est consulté derrière. Conséquence : après une publication, la première ouverture montre encore l'ancienne version avec le message « Nouvelle version disponible » (son bouton l'installe aussitôt), la suivante montre la nouvelle. De la 9.2.1 à la 9.3.0, la nouvelle s'ouvre encore du premier coup.
- Gardé : l'animation d'une traction et demie, 1,6 s (D-v7.6), et le réglage « Aucun » (pas d'écran d'ouverture, fond du thème tout de suite).
- Pas d'accord de publication dans ce message ; donné le 2026-12-27 (D-2026-12-27-publie-93).

### D-2026-12-23-voix-921 Version 9.2.1 : test max corrigé, séance dictée, publication [décision] [fait v9.2.1]
- Demande du propriétaire (2026-12-23) : test max du mois « ça supprime tout donc n'en laisse que un » ; « rajoute l'option de saisie vocal intelligente (la personne explique à voix haute les exos fait (les exos s'ajoute à la liste dexos si pas disponible dans propositions de base) dans l'ordre avec rep et set si nécessaire et ça le met tout seul) une fois tout ça de fait oui publie la 9.2.1 ».
- Choix faits sans question : « n'en laisse que un » compris comme une seule rangée Tractions / Pompes / Dips ; la compréhension de la phrase se fait sur le téléphone, sans serveur ni IA payante ; un aperçu à cocher avant l'ajout (l'appli n'enregistre rien sans validation) ; un nom inconnu est signalé « nouveau » et créé à l'ajout ; l'échauffement est reconnu mais décoché.
- Accord de commit et de publication sur `main` pour cette version seulement. Pas de test sur vrais téléphones ni Safari.

### D-2026-12-19-saisie-92 Version 9.2 : colonnes vides, formats d'exercice, records séparés, publiée directement [décision] [fait v9.2.0]
- Demande du propriétaire (2026-12-19) : « Modifie ça et poste le direct » ; EMOM qui s'arrête tout seul avec « bien joué » et le total, répétitions à chaque intervalle ; « que tu saches faire la différence entre les répétitions d'un EMOM, d'une pyramide, et les répétitions d'une tentative de maximum de dips » (81 rép. en EMOM ne doit pas remplacer son record de 25) ; « toute la colonne de série, de répétition et de poids soit vide et qu'il n'y ait pas la donnée de la dernière fois » ; alléger clavier et « Enregistrer ».
- Choix faits sans question (raison donnée au propriétaire) : une seule ligne vide au départ même avec un programme (le prévu reste en texte) ; « Dernière fois » gardé en une petite ligne, du même format seulement ; seuls « Séries » et « Test de max » comptent pour les records ; un EMOM est écrit en séries d'une minute (volume et anciens écrans inchangés) ; bouton flottant du clavier retiré. Code : `noMax`, `s9Fill`, `S9F`, `s9FmOut`, `s9RecFix`, `tmFin`, `finSum6`.
- « Poste le direct » vaut accord de commit et de publication sur `main` pour cette version seulement ; pas de test sur vrais téléphones ni Safari.

### D-2026-12-13-publie-91 Publier la 9.1.0 pour tous [décision] [fait v9.1.0]
- Demande du propriétaire (2026-12-13) : « publie tout ». La 9.1.0 part sur `main` sans attendre les tests sur vrais téléphones prévus par D-2026-12-13-essai-91 ; la version d'essai reste en ligne.

### D-2026-12-13-essai-91 Version 9.1 : d'abord une version d'essai sur vrais téléphones [décision] [fait v9.1.0-essai.1] [remplacé en partie par D-2026-12-13-publie-91]
- Demande du propriétaire (2026-12-13, ordre de priorité) : « Fiabilisation de l'éditeur d'exercices et des programmes. Optimisation complète de la navigation et des interactions mobiles. Amélioration de la stabilité et des enregistrements. Optimisation tactile des espaces Progression et Nutrition. Tests complets sur de vrais téléphones. Publication de la version corrigée pour tous les comptes. » Texte complet : `dev/brain/MOBILE-9-1.md`.
- Réponse du propriétaire : « Version d'essai (Recommandé) ». Une copie à l'adresse `…/Carnet/essai/`, données séparées (clés `carnet-essai-*`), bandeau « ESSAI ». Le propriétaire et un proche testent sur leurs téléphones ; publication pour tous seulement après son feu vert. Fiche de test : `dev/brain/ESSAI-9-1.md`.
- Pendant l'essai, `main` garde l'appli normale en 9.0.0 : seul le dossier `essai/` y est poussé (généré par `dev/tools/essai.py`).
- Essai terminé, retiré du site avec la 9.3.0 (D-2026-12-27-publie-93).
- Au moment de publier la 9.1 pour tous : le `sw.js` de production ne doit plus effacer les caches de l'essai (filtre `x.startsWith('carnet-v')`).

### D-2026-12-13-faceid Face ID : étude seulement [décision]
- Réponse du propriétaire : « Étude seulement (Recommandé) ». Aucun code. Étude : `dev/brain/MOBILE-9-1.md`, fin du fichier (sans serveur, un verrou Face ID ne protège pas vraiment les données ; un vrai chiffrement par passkey risque une perte définitive). Recommandation : pas maintenant.

### D-2026-12-13-refonte-9 Refonte 9.0 : simplification extrême, publiée en une fois [décision] [fait v9.0.0]
- Le propriétaire (2026-12-13) : « les fonctionnalités intelligentes sont désormais conditionnelles à leur utilité ergonomique » ; préremplissage pour réduire l'encodage ; nutrition limitée aux calories et protéines ; Progrès = 3 indicateurs (Évolution générale, Records personnels, Régularité), détails sur demande ; l'appli n'est pas un coach ; protéger tout l'historique.
- Réponses du propriétaire : langues « Français + anglais » ; mode direct « Retirer, garder minuteur » ; publication « Tout en une fois ».
- Choix de Claude, à confirmer par le propriétaire : un utilisateur réglé en néerlandais passe en **anglais** (et non en français comme écrit d'abord dans REFONTE-9.md), langue plus proche pour un néerlandophone. [obsolète depuis le 2026-12-13 : réglé par le propriétaire, ci-dessous]
- Le propriétaire (2026-12-13) : « je veux qu'il n'y ai que francais et anglais en langue disponibles, je souhaite juste retirer neerlandais rien de compliquer ». Langues : français et anglais seulement ; un téléphone réglé en néerlandais reste sur l'anglais (rien de plus). Dernières traces retirées en 9.1 : sous-titre « Français, English, Nederlands » de Réglages > Langue, phrase d'essai de voix en néerlandais [décision] [fait v9.1.0-essai.2]
- Remplace en partie D-2026-11-30-jours-reperes : dans le formulaire, le tableau des séries vient juste après le jour et le choix de programme ; lieu, type de séance, moment et durée suivent (toujours visibles, pas repliés). Les jours du programme restent des repères (inchangé). À signaler au propriétaire.
- Cahier : `dev/brain/REFONTE-9.md`. Notes de version : `dev/PLAN.md` (v9.0.0).

### D-2026-11-30-jours-reperes Jours du programme = repères ; formulaire dans l'ordre d'avant la v8.1 [décision] [fait v8.8.2]
- Le propriétaire (2026-11-30, « PRIORITÉ ABSOLUE ») : les jours d'un programme sont des recommandations, pas des restrictions. On doit pouvoir faire A (prévue le lundi) un jeudi, B (prévue le jeudi) un samedi, depuis « Ajouter une séance ». Ne jamais modifier les jours habituels du programme ; enregistrer la vraie date ; pas de doublon ni de mauvaise attribution ; garder l'historique.
- Le propriétaire (même message) : remettre l'encodage dans l'ordre d'avant la v8.1, avec le type de séance (« forces ») en haut, plus caché dans « Détails » en bas. Garder les améliorations utiles venues après ; pas de refonte graphique. Le planificateur reste indépendant de l'encodage libre.
- Remplace en partie D-v8.1 (« sections repliables ») pour le formulaire de séance seulement.
- Code concerné : `plPick`, `plPickDraw`, `plPickTs`, `plOnSave`, `plFormClear`, `drawForm`
- Test : section AC de `t16.py`.

### D-2026-11-30-cerveau-central Cerveau central dans un dépôt GitHub privé séparé [décision]
- Le propriétaire (2026-11-30, réponse à la question « Où héberger le cerveau central ? ») : dépôt privé `ardedi-pixel/cerveau`, distinct de Carnet (public, publié sur GitHub Pages).
- Raison : connaissances personnelles portables (Markdown, sources originales, index), indépendantes de Claude Code et de tout projet ; séparation stricte avec la mémoire de chaque projet.
- Code concerné : `cerveau_intent.py` (hook de Carnet) ; outil du cerveau : `cerveau.py` (dépôt séparé).

### D-2026-11-30-reseau Accès réseau complet pour l'environnement cloud [décision]
- Le propriétaire (2026-11-30) : accès réseau complet (au lieu de seulement YouTube) pour pouvoir ajouter vidéos et articles. Fait le 2026-11-30 (environnement « Default »).
- Constat : même avec ce réseau, YouTube refuse les serveurs cloud (contrôle anti-robots) ; le contourner a été refusé par la sécurité de Claude Code et ne doit pas être tenté.

### D-2026-11-30-watch Plugin watch-video proposé à l'installation [décision]
- Le propriétaire (2026-11-30) : oui à watch-video (yt-dlp, transcription Whisper, images clés). Carte d'installation affichée ; l'installation se fait de son côté [demande : installation à confirmer].

### D-2026-11-30-publication Publier la 8.8.1 et fusionner dans main [décision]
- Le propriétaire (2026-11-30) : « fais toutes ces étapes à ma place » après la proposition de publier B-001 en 8.8.1.

### D-2026-11-30-commit Commit autorisé sur la branche de travail [décision]
- Le propriétaire (2026-11-30) : commit et push sur `claude/determined-hawking-qaqngc` ; `main` et le site ne bougent pas.

### D-2026-11-29-cerveau Mémoire du projet à niveaux, sans résumé destructif [décision]
- Le propriétaire (2026-11-29) : deuxième cerveau permanent : `CLAUDE.md` court + mémoire détaillée `dev/brain/` + graphe Graphify + historique ; les résumés sont des index, jamais des remplacements ; provenance de chaque information (voir REQUIREMENTS.md, R-cerveau).
- Raison : reprendre le développement dans une nouvelle conversation sans tout réexpliquer, en dépensant moins de tokens.
- Code concerné : `brain.py`, `session_start.sh`, `.graphifyignore`

### D-2026-11-29-hook-git Le hook Stop « commit and push » de l'environnement ne vaut pas accord [décision]
- L'environnement cloud ajoute un hook Stop (`~/.claude/stop-hook-git-check.sh`, non modifiable) qui demande de commiter et pousser les fichiers non suivis. La règle du propriétaire prime : jamais de commit ni de push sans son accord explicite. Répondre au hook en le signalant, sans commiter.

## Décisions du propriétaire (à respecter)

Texte d'origine, décisions jusqu'à la v8.8.0.

### D-v8.8 effort facultatif, propositions expliquées, rapport coach, sauvegarde chiffrée, synchronisation étudiée [décision]
- v8.8 : effort facultatif (RPE ou RIR) ; propositions toujours expliquées et jamais appliquées seules ; analyse = faits observés, jamais de cause ; rapport coach choisi par la personne, créé sur le téléphone ; sauvegarde chiffrée par mot de passe (non conservé) ; synchronisation seulement étudiée (rester sur le téléphone d'abord, étude RGPD avant toute commercialisation).
- Code concerné : `87_effort.mjs` (`effMode`, `lvSugg`, `pfWhy`), `88_coach.mjs` (`coachSheet`), `89_crypt.mjs` (`ckEnc`, `ckDec`)

### D-v8.7 modules isolés, identifiants d'exercices, pas d'IndexedDB principal [décision]
- v8.7 : migration progressive vers des modules isolés (pas de framework) ; identifiants permanents d'exercices sans changer le format lisible des séances ; IndexedDB comme stockage principal écarté tant que les mesures ne le justifient pas.
- Code concerné : `build.py` (modules `.mjs`), `13_exid.mjs` (`exIdSync`, `exIdAlign`), `15_backup.js`

### D-v8.6 Outils, glossaire, sections facultatives, messages, badges [décision]
- v8.6 : Outils = Minuteurs, Exercices, Préparation, Ressources ; glossaire ; Nutrition et Compléments facultatifs (masqués pour les nouveaux) ; deux tons de messages (Sobre, Détendu), jamais d'émojis ni de série « d'affilée », pas de message automatique à l'ouverture, encouragements réglables ; 12 badges de progression seulement, plus de récompense surprise ni de perso musclé ; animations « Toujours » par défaut gardées (v6.3).
- Code concerné : `84_gloss.mjs` (`glSheet`), `86_saisie.mjs` (`pfReprise`, `exNotesHtml`), `TABS6`, `S.suppOn`, `lvRef`, `badgeList` [obsolète depuis v9.0.0 pour `lvRef` : mode séance retiré]

### D-v8.5 audit en 4 phases, retraits, accessibilité, aucune ressource externe [décision]
- v8.5 (audit correctif en 4 phases) : publier chaque phase testée ; assistant de séance retiré ; compétition retirée (dépendait de claude.ai) ; badges : garder seulement la progression réelle (records, skills, défis, lieux, saisons), retirer fréquence, séries d'affilée et récompenses surprises (phase 2) ; Nutrition et Compléments masqués par défaut pour les nouveaux, activables (phase 2) ; sélection de texte seulement dans les textes à lire ; zoom autorisé ; aucune ressource externe ; contrastes WCAG AA dans tous les thèmes.
- Code concerné : `statSafe`, `11_valid.mjs` (`dataFix`, `vdClean`), `16_priv.mjs` (`pvSheet`, `wipeAll`), `83_v85.css`

### D-v8.4 recherche, observations, assistant [décision]
- v8.4 (demande d'origine, parties 9.4, 9.7, 9.9) : recherche globale rapide avec filtres ; observations d'équilibre sans prétendre diagnostiquer ; assistant de séance qui propose une structure à partir de la bibliothèque, facultative et modifiable, sans reproduire le volume déjà prévu.
- Code concerné : `82_find.js` (`fdOpen`, `fdRun`), `82_obs.js` (`obsList`)

### D-v8.3 bilans, comparaison, défis [décision]
- v8.3 (demande d'origine, parties 7, 8, 9.8) : bilans de la semaine et du mois avec rapport PDF soigné ; jamais de statistique quand les données manquent ; comparaison de deux périodes sans interprétation ; défis chiffrés qui avancent tout seuls avec les séances, avec pause, modification, fin et historique.
- Code concerné : `81_bilan.js` (`bilData`, `bilPdfDoc`, `cmpSheet`), `81_defi.js` (`chSync`, `chPanel`)

### D-v8.2 fiches, remplacements, poids du corps, formats [décision]
- v8.2 (demande d'origine, parties 3, 6, 9.6) : fiches d'exercices complètes et variantes avec leur propre historique ; remplacement temporaire qui garde les résultats de l'exercice d'origine et enregistre ceux du remplaçant à part ; poids du corps : poids corporel, lest et assistance distingués ; résultats EMOM, AMRAP et For Time comparés aux tentatives précédentes.
- Code concerné : `79_lib.js` (`lbCard`, `lbReplSheet`, `lbDoRepl`), `79_wod.js` (`wodForm`, `wodPanel`)

### D-v8.1 exercices illimités, ordre fiable, Skills sans jeu, simplification [décision]
- v8.1 : nombre d'exercices illimité, rien perdu en modifiant ; monter / descendre toujours disponibles et fiables (la ligne déplacée reste sous le doigt), noms longs affichés en entier (jusqu'à 80 caractères) ; Skills sans aucune gamification (ni XP, ni points, ni niveaux, ni médailles, ni carte de jeu) : nom, description, étapes et leur statut, prérequis, points techniques, exercices utiles, progression = étapes validées / restantes, ton sportif et pédagogique ; simplification : moins de boutons visibles, actions secondaires dans « ⋯ » ou des sections repliables, toute la précision gardée (séries, répétitions, charges, repos, consignes, jours, lieu, ordre).
- Code concerné : `72_skills.js` (`skDetail`, `skTap`), `plKeep`, `plMerge`, `plRead`

### D-v8.0 journal de récupération [décision]
- v8.0 : journal de récupération noté de 1 à 5, tout facultatif ; tendances seulement descriptives, jamais de cause ni de diagnostic.
- Code concerné : `78_recov.js` (`rcSheet`, `rcPanel`)

### D-v7.9 répartition, plateaux, surcharge [décision]
- v7.9 : répartition musculaire pondérée (secondaires réglables) avec silhouette ; plateaux seulement sur assez de données (jamais après deux mauvaises séances), sans diagnostic ; surcharge progressive = propositions, jamais appliquées sans validation.
- Code concerné : `77_ana.js` (`anVol`, `anPlateau`, `anOver`)

### D-v7.8 mode séance, analyse par exercice [décision]
- v7.8 : mode séance plein écran avec repos automatique sur le minuteur indépendant, reprise après fermeture ; analyse par exercice dans Progrès > Stats (pas de nouvel onglet) ; 1RM toujours présenté comme une estimation.
- Code concerné : `68_live.js` (`lvStart`, `lvDone`), `69_perf.js` (`pfPanel`, `pf1rm`) [obsolète depuis v9.0.0 pour `68_live.js` : mode séance retiré]

### D-v7.7 planificateur [décision]
- v7.7 : planificateur dans le Calendrier (pas de nouvel onglet) ; le prévu n'est jamais remplacé par le réalisé ; reporter = propositions à valider, jamais automatique ; détail par série facultatif (la saisie rapide reste).
- Code concerné : `67_plan.js` (`plProps`, `plSt`, `plSetRows`) [obsolète depuis v9.0.0 pour `plSetRows` : remplacé par le tableau de `61_seance9.js`]

### D-v7.6 évolution majeure par étapes, pas de cloud [décision]
- v7.6 (« évolution majeure » en 14 parties) : avancer **par étapes**, fondations d'abord ; **publier chaque étape testée** (accord donné pour ce chantier) ; **pas de cloud pour l'instant** (sauvegardes sur le téléphone + fichier, fusion sans écraser) ; **pas de journal photo** ; messages de confirmation courts avec annulation ; animation d'entrée = une traction et demie ; l'appli analyse et propose, ne modifie jamais un programme ou une charge sans validation.
- Code concerné : `15_backup.js` (`bkSnap`, `bkMerge`), `trS`

### D-v7.5 compléments alimentaires [décision]
- v7.5 : module compléments alimentaires complet (fiches, cycles ON/OFF automatiques, calendrier dédié, rappels, routine du jour cochable, historique et statistiques, stock, frise, oublis, conflits d'horaires, décalage de routine) ; intégré au design existant ; aucune supposition médicale.
- Code concerné : `63_supp.js` (`spPh`), `63_suppn.js` (`spTick`, `spIcs`)

### D-v7.4 mensurations, minuteur, aspect appli, iPhone et Android, installation, traductions [décision]
- v7.4 : nouvelles mensurations (bras gauche et droit, distance claviculaire, taille) ; minuteur EMOM utilisable en naviguant partout, avec un mini-lecteur permanent et une reprise exacte ; pas de sélection de texte (aspect appli) ; iPhone et Android à égalité ; partage par simple lien ; tutoriel d'installation à la première ouverture, adapté à l'appareil, passable, une seule fois (à retrouver dans Réglages) ; tout traduit en FR et EN (NL gardé).
- Code concerné : `66_mesures.js`, `80_timers6.js` (`tmShow`, `tmRestore`), `74_install.js` (`instShow`), `12_plat.js` (`PLAT`)

### D-v7.3 répétition au toucher, hip thrust, veste de saison [décision]
- v7.3 : toucher le perso = une répétition (développé couché, traction…) ; perso « Femme » = hip thrust à la place du développé couché ; plus d'accessoires à débloquer ; plus de badges ; veste des badges différente par saison (suit le thème, saison réelle avec un thème sans saison).
- Code concerné : `mascRep`, `i7hip`, `71_jacket7.js` (`jacketSvg`)

### D-v7.2 accueil immersif, pas de coach, carnet, mesures [décision]
- v7.2 : accueil = piste C « Immersif » (scène de saison avec le perso, au lieu où la personne s'entraîne le plus : street, garage ou salle, réglable) + widgets de la piste B (Mesures, Nutrition, puis Carnet, Progrès) ; printemps personnalisé (arbres en fleurs, verts, pommiers, buissons) ; appli personnelle, pas de coach : objectifs nutrition saisis par l'utilisateur (Kcal et Prot seulement) ; carnet de notes ; Mesures en 1er sous-onglet de Progrès avec la consigne de pesée ; Outils et Réglages gardés tels quels ; été plus « mer et soleil », hiver inchangé ; nouvel accueil seulement après validation d'une des maquettes.
- Depuis la v9.3.0, Progrès s'ouvre sur Stats ; Mesures reste le premier sous-onglet (D-2026-12-27-publie-93).
- Code concerné : `43_home72.js` (`home72`), `62_nutri.js`, `64_notes.js`, `66_mesures.js`

### D-v7.1 système saison × activité [décision]
- v7.1 : système central saison × activité ; thème sans saison = saison réelle ; salle = développé couché ; repos du printemps = pique-nique ; printemps varié ; nutrition en carnet simple ; mesures (poids + tour de taille) mises en avant.
- Code concerné : `56_ill7.js` (`seaNow`, `illScene`, `illDay`)

### D-v7.0 accueil minimaliste, onglet Nutrition [décision]
- v7.0 : accueil minimaliste sans répétitions (perso, Mesures, Nutrition du jour, une seule carte « À la une » ; les autres cartes restent activables dans Réglages) ; onglet Nutrition à la place de « Plus » ; décor de saison « Mix ».
- Code concerné : `40_home6.js` (`HCARDS`, `renderHome`)

### D-v6.3 persos Athlète, ton sobre [décision]
- v6.3 : persos en style « Athlète » (adultes, sobres, contour fin) ; robot et ninja retirés ; animaux gardés en version adulte ; animations toujours actives par défaut ; ton « Sobre » sans émojis ; pas de vibrations.
- Code concerné : `20_chars.js` (`charSvg`)

### D-idees Idées D du dossier d'idées (v6.1) [décision]
- Idées D (dossier d'idées) : oui pour D1, D3, D7, D9, D10, D13, D14 ; non pour D2, D4, D5, D6, D8, D11, D12.
- Statut : D1, D3, D7, D9, D10, D13, D14 faites en v6.1 (voir `dev/PLAN.md`, section v6.1) [fait v6.1.0]
