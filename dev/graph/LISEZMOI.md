# Graphe du code : séances

Ouvrir `index.html` dans un navigateur (aucune connexion nécessaire).

- Périmètre : saisie d'une séance (formulaire d'`app.js`, `60_form6.js`), planificateur (`67_plan.js`), mode séance (`68_live.js`), analyse par exercice (`69_perf.js`), effort et propositions (`87_effort.mjs`), saisie rapide et notes (`86_saisie.mjs`), plus 6 fonctions communes d'`app.js` (groupe 0).
- `data.json` : nœuds et liens extraits du code (AST graphify pour les appels dans un fichier, appels entre fichiers retrouvés par nom). Rien d'ajouté à la main.
- `curation.json` : ce que fait chaque nœud, pourquoi, et le piège à connaître, écrits en lisant le code au commit `9080e96`, mis à jour le 2026-11-30 (B-001 corrigé, needPlace retiré ; v8.8.2 : choix de la séance du programme, 7 fiches relues ou ajoutées ; v8.8.3 : plFresh ajoutée, plSave, plBoot, plPick relues) ; chaque entrée garde l'empreinte (`sha`) du fichier lu : `brain.py check` signale un fichier modifié depuis. Champ `issue` : `bug`, `dead` (code mort) ou `duplicate` (un seul au 2026-11-30 : `fDetSum`, code mort depuis v8.8.2).
- Le graphe ne se met pas à jour tout seul : si l'un de ces fichiers change, relire les fonctions touchées et corriger leur description.
- **v9.0.0 (2026-12-13)** [obsolète en partie depuis v9.0.0] : le mode séance (`68_live.js`), le récapitulatif avant enregistrement et le détail par série du planificateur ont été retirés. Leurs 28 descriptions sont déplacées, intactes, dans `curation_retired.json` (champ `retire`). `index.html` et `data.json` restent la photo du 2026-11-30 et montrent encore ces nœuds. Pas encore décrits : `61_seance9.js` (nouvelle saisie de séance), `62_nutri9.js`, `70_stats9.js` [demande : à curer en lisant le code].
