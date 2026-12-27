# Applications concurrentes : analyses et recommandations

Recommandations seulement : rien n'est appliqué à Carnet sans l'accord explicite du propriétaire. Carnet garde son identité : il enregistre, affiche et propose avec la raison ; ce n'est pas un coach. Provenance : `[source]` lu sur la page, `[code]` vérifié dans Carnet, `[envisagé]` proposition.

## CoachOS, page « TNF Coaching App » (lue le 2026-12-05)
Source : https://www.coachos-app.com/tnf (page marketing, environ 7 800 caractères, lue en entier ; rendu visuel non vu). Envoyée par le propriétaire comme inspiration, pas comme modèle.

### Ce que c'est `[source]`
- Application de musculation personnalisée pour l'athlète (pas d'outil pour coach), vendue au nom d'un coach (« TNF »). « AI-powered personalized programming & nutrition ».
- Public : débutants, intermédiaires bloqués, personnes pressées ; « natural lifters ».
- Fonctions annoncées : plan selon objectifs, niveau et matériel ; progression adaptative et « autoregulation » ; mises à jour hebdomadaires ; démonstrations vidéo ; minuteurs de repos ; suivi intégré et historique complet ; remplacement d'exercice ; notes d'exercice ; « Coach Notes » pendant la séance ; « Muscle Breakdown » après chaque séance ; feuille de route de l'entraînement.
- Parcours : quelques questions (objectifs, expérience, planning, matériel), puis semaine 1, puis adaptation selon ce qui a été réellement fait.
- Prix : abonnement (29,99 $/mois ou 199,99 $/an sur la page, chiffres contradictoires dans une fenêtre promotionnelle), garantie de 14 jours, paiement externe. Plateformes non indiquées. La nutrition est annoncée dans le titre mais aucune fonction n'est décrite.

### Comparaison avec Carnet `[code]`
| CoachOS | Carnet aujourd'hui |
|---|---|
| Remplacement d'exercice | Fait (F-remplacement, v8.2.0) |
| Notes d'exercice | Fait : notes du carnet liées à l'exercice (v8.6, `exNotesHtml`) |
| Minuteurs de repos | Fait (minuteur, EMOM / AMRAP / For Time) |
| Muscle Breakdown | Fait dans Stats : répartition musculaire (F-repartition, v7.9.0) |
| Autorégulation | Partiel, sans imposer : effort RPE / RIR facultatif et propositions expliquées (v8.8.0) |
| Historique, suivi | Fait (séances, records, bilans PDF, rapport pour un coach) |
| Questionnaire qui génère un plan | Absent, volontairement (Carnet ne crée ni ne modifie un programme sans validation) |
| Démonstrations vidéo | Absent (aucune ressource externe ; vidéos lourdes hors ligne) |
| Feuille de route | Partiel : planificateur (programmes, séances prévues) sans vue « semaines à venir » |

### Points forts à retenir
- Un démarrage guidé en trois ou quatre questions : la personne voit tout de suite quoi faire.
- Les consignes visibles pendant la séance, au moment où elles servent.
- Un bilan musculaire juste après la séance plutôt que seulement dans les statistiques.
- Une feuille de route qui montre où mène le programme.

### Limites observées
- Abonnement et prix contradictoires ; promesse d'IA sans explication de ce qu'elle fait.
- Plan imposé et adapté automatiquement, ce qui est contraire au principe de Carnet.
- Rien pour le street workout ni le garage ; aucune mention du hors-ligne ni de la propriété des données.

### Recommandations pour Carnet `[envisagé]` (par ordre de valeur pour l'effort)
1. **Démarrage guidé, sans coach** : trois questions (lieu : street, garage, salle ; matériel ; jours habituels), puis **proposition** de modèles de programme existants avec la raison (« 3 jours, barre et anneaux : modèle A »). Le propriétaire ou l'utilisateur valide ; rien n'est créé sans accord.
2. **Bilan de fin de séance** : à l'enregistrement, une carte courte avec les groupes musculaires travaillés (répartition déjà calculée), le volume et un record éventuel. Elle réutilise F-repartition, sans nouvelle donnée.
3. **Consignes techniques par exercice** (différence forte) : deux ou trois points techniques et une erreur fréquente, écrits par le propriétaire, affichés en mode séance (texte et petit schéma local, pas de vidéo externe).
4. **Feuille de route du planificateur** : vue des 4 à 8 semaines à venir du programme actif, avec les séances prévues et faites ; lecture seule.
5. **Autorégulation proposée, jamais imposée** : quand le RPE / RIR montre une séance très facile ou très dure, proposer d'ajuster la prochaine charge avec la raison ; l'utilisateur accepte ou refuse.

### À ne pas reprendre
L'abonnement, le plan généré par une IA, le ton commercial (« GET YOUR PLAN NOW »), la personnalisation au nom d'un coach.
