# Tests 9.2 (EMOM, pyramide, saisie, records)

À lancer depuis ce dossier, serveur local sur le port 8768 à la racine du dépôt, après `python3 dev/build.py`. Captures dans `out/` (non suivi par git).

| Script | Ce qu'il vérifie |
|---|---|
| `saisie92.py` | colonnes vides à chaque séance, 81 dips notés en série puis corrigés depuis l'écran du record (le record revient à 25), EMOM noté directement (10 lignes, total 81, record inchangé), pyramide 1→5→1, ajout d'un exercice depuis « Modifier la liste » puis cochable, bouton flottant retiré, « + Série » recopie |
| `emom92.py` | minuteur EMOM (horloge avancée) : total pendant la préparation, « 8 rép. faites sur 24 », dernier intervalle, arrêt tout seul, « Bien joué ! », total ajustable, « Noter dans la séance » |
| `pyr92.py [fr|en]` | champ « Exercice » de l'EMOM, pyramide au minuteur notée dans la séance, 390 et 375 px |
| `tour921.py` | bugs du tour complet 9.2.1 : EMOM hors objectifs, défis, bilans et image partagée ; record après suppression ; changement de jour ; réseau muet, 503 et absent ; calendrier sur 12 mois en 390, 375 et 320 px ; environ 30 s |
| `voix921_an.py` | 77 phrases dictées (`voix921_phrases.json`) : exercices, séries, charges, EMOM, pyramide ; environ 10 s |
| `voix921.py` | test max du mois (saisie gardée, une seule rangée) et dictée avec un faux micro : ajout, annulation, enregistrement, refus, silence, pas de réseau, micro absent, Android, anglais ; environ 30 s |
| `capsvoix.py` | captures du bouton, du panneau et du test max, 6 thèmes, 390 et 375 px ; débordement et contraste |

Toucher simulé par CDP dans Chromium : ni Safari ni un vrai téléphone.
