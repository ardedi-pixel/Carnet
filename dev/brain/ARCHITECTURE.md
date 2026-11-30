# Architecture

> Détail technique, texte d'origine du CLAUDE.md (v8.8.0) conservé mot pour mot, plus les outils de mémoire. Vérifié dans le code au commit 9080e96 [code] sauf mention. Étiquettes : voir `dev/brain/README.md`.

## Architecture
- Appli en **un seul fichier** : `index.html` à la racine est **généré**. Ne jamais le modifier à la main : modifier `dev/src/` puis lancer `python3 dev/build.py`.
- **Modules isolés (v8.7)** : écrire les nouveaux modules en `src/js/NN_nom.mjs` avec `import { a, b } from './app'` (noms utilisés, vérifiés à la construction) et `export function / const` (seuls noms visibles ailleurs ; les fonctions exportées restent globales et testables). Convertir un `.js` en `.mjs` quand on le modifie beaucoup. `build.py` arrête la construction en cas de nom déclaré deux fois ou d'import introuvable.
- `dev/build.py` assemble : `src/head.html` + `src/style.css` + `src/css/*.css` (ordre alphabétique) + `src/body.html` + `src/app.js`, où les modules `src/js/*.js` et `*.mjs` (ordre alphabétique ; chaque `.mjs` dans sa propre fonction) sont insérés au marqueur `/*@@MODS@@*/`.
- Tout le JavaScript est dans **un seul bloc `{ … }`** : les `const`/`let` d'un module sont visibles des autres modules, mais pas depuis la console ou `page.evaluate` ; les déclarations `function` deviennent globales (testables depuis Playwright). Les `const` d'un module ne sont prêts qu'une fois ce module exécuté : à l'appel au chargement, attention à l'ordre des fichiers.
- État : objet `S` dans `localStorage` (clé `carnet-seances`). Toute nouvelle clé doit être ajoutée à `EXTRA` (`src/js/10_core6.js`). Version des données `S.v` = 11 (migrations dans `v6Load`, `10_core6.js` ; v11 : message d'ouverture coupé, sections facultatives `suppOn`, encouragements `cheer`).
- Service worker `sw.js` : cache `carnet-v8-8-0`, à changer à chaque version (le cache `carnet-ics`, fichier d'agenda des compléments, est gardé).
- Polices (v8.5) : hébergées dans `fonts/` (woff2 latin, licence OFL), déclarées dans `src/css/83_v85.css` ; **aucune requête vers un service externe** (plus de Google Fonts). Ne pas réintroduire de ressource externe.
- Onglets : Accueil · Calendrier (Mois, Semaine, Compléments ; page Programmes `#programmes`) · Nutrition (Repas, Compléments ; **facultative**, masquée pour un nouvel utilisateur) · Outils (v8.6 : Minuteurs, Exercices = bibliothèque, Préparation = échauffement + programmes, Ressources = conseils, glossaire, tutos et liens, carnet) · Progrès (Mesures, Stats, Records, Skills) + Carnet (`notes`, masqué par défaut, donc lien en haut d'Outils) (`TABS6`, `src/js/30_ui6.js`). Sections facultatives (Réglages > Accueil et onglets) : Nutrition (`S.tabs.off` contient `nut`) et Compléments (`S.suppOn`).

### Modules importants
| Fichier | Rôle |
|---|---|
| `src/app.js` | routeur, calendrier (vues mois et semaine, détail du jour), formulaire de séance ; `scene()` délègue à `illScene()` |
| `src/js/10_core6.js` | thèmes (`THEMES`, dont les 4 saisons), `applyAcc()`, migrations, `EXTRA` |
| `src/js/87_effort.mjs` | **effort et propositions (v8.8)** : `effMode()` (`S.eff` : '', 'rpe', 'rir'), `effOf(set)`, `effSum(sets)`, Réglages > Séance `renderSeEd()` (`#seEd`), proposition de la première série `lvSugg(e)` / `lvSuggHtml(e)` (`S.sugg`, « Utiliser » → `lvSetVals`), « Ce qui a changé » `pfWhy(x)` |
| `src/js/88_coach.mjs` | **rapport pour un coach (v8.8)** : `coachSheet()` (`[data-coach]`), `coachRange()`, `coachPdf(R,o)` (moteur `pdfDoc` de 81_bilan.js) |
| `src/js/89_crypt.mjs` | **sauvegarde chiffrée (v8.8)** : `ckEnc(text,pw)` / `ckDec(env,pw)` (AES-GCM, PBKDF2 310 000), `ckIsEnc()`, export `ckSheet()` (`[data-ckexp]`), import `ckAsk(env)` (appelé par `bkPick` / `bkFromText` quand `bkParseA` renvoie `{enc}`) |
| `src/js/13_exid.mjs` | **identifiants d'exercices (v8.7)** : `exIdSync()` (au démarrage et à chaque enregistrement), `exId(x)`, `exById(id)`, `exIdAlign(inc)` (fusion : exercice renommé ailleurs reconnu) ; `lbRename` déplace l'identifiant |
| `src/js/11_valid.mjs` | **validation des données (v8.5)** : `dataFix()` (appelée par `loadExtra()`, avant les migrations, donc aussi à l'import) répare listes, nombres, identifiants ; séances sans date valide et records sans valeur mis de côté dans `S.bad` (jamais supprimés) ; `vdClean()` retire les clés dangereuses d'un import |
| `src/js/84_gloss.mjs` | **glossaire (v8.6)** : `GLOSS`, `glSheet(k)`, bouton « ? » `glQ(k)` (`[data-gl]`) |
| `src/js/86_saisie.mjs` | **saisie (v8.6)** : « Reprendre la dernière fois » `pfReprise(x)` (`[data-pfre]`) ; notes du carnet liées à un exercice `exNotesOf()` / `exNotesHtml()` (fiche d'exercice) |
| `src/js/16_priv.mjs` | **confidentialité (v8.5)** : `pvSheet()` (politique, Réglages > Mes données et accueil des nouveaux), `wipeSheet()` / `wipeAll()` (suppression complète après « SUPPRIMER » : stockage, sauvegardes, agenda ; plus aucune écriture ensuite) |
| `src/js/15_backup.js` | **sauvegarde (v7.6)** : sauvegardes automatiques IndexedDB `carnet-bk` (`bkSnap()`, `bkList()`, `bkGet()`, `bkPrune()`), export `.json` (`bkExport()`), import avec aperçu (`bkParse()`, `bkPreview()`), **fusion** `bkMerge()` (rien supprimé, le plus récent gagne si connu par `u`/`t`, sinon ce téléphone ; langue du téléphone gardée), `bkApply('merge'|'replace')` annulable, alerte d'échec d'écriture `bkSaveFail()`, données retrouvées au démarrage `bkBoot()` |
| `src/js/12_plat.js` | **iPhone / Android** : `PLAT` (ios, and, br, inapp), `isStandalone()`, classes `html.ios`/`html.android`, long appui bloqué hors champs, bouton Retour d'Android qui ferme les feuilles |
| `src/js/20_chars.js` | moteur des persos (style « Athlète ») : `charSvg()`, poses `CH_POSE`, primitives `chLimb`, `chP`… ; `charAnim(o,dur,p1,p2,once)` (once = une répétition lancée par `beginElement()`) ; jambes libres `P.lp` + chaussure tournée `chShoeR` (hip thrust) |
| `src/js/25_icon6.js` | `charOf()` / `myChar()` (perso de l'utilisateur), `seaOf()` (tenue de saison) ; coupe par perso `S.char.hsp[homme|femme]` |
| `src/js/40_home6.js`, `41_home7.js` | accueil : cartes `HCARDS`, carte « Mesures » (`poidsCard`, `bwSheet` = feuille « Nouvelle mesure »), poids (`bwTrend`, `bwStatus`), icônes `note`, `pin` |
| `src/js/43_home72.js` | accueil v7.2 : scène de saison avec le perso, 3 chiffres, semaine en petites scènes, widgets Mesures / Nutrition / Carnet / Progrès (`home72()`, `w72()`) ; `renderHome()` (40_home6.js) n'ajoute que les cartes optionnelles |
| `src/js/56_ill7.js` | **système central des illustrations de saison** (voir plus bas) |
| `src/js/57_season7.js` | décor au trait des thèmes de saison (glyphes, liseré de la barre du bas), particules `#fx7`, `sea7Sync()` |
| `src/js/58_foods.js` | base d'aliments (100 aliments, valeurs pour 100 g CIQUAL/USDA, portions) : aide à la saisie et lecture des anciennes entrées |
| `src/js/62_nutri.js` | nutrition « carnet » (v7.2) |
| `src/js/63_supp.js` | **compléments (moteur)** : données `S.supp` (champs décrits en tête), `SP()`, phases `spPh()` (modes, cycles `spCyc`, programmes `spProg`), prises `spDay()`/`spLog()`/`spSet()`, stats `spStats()`, stock `spStock()`, conflits `spConf()`, `spCycleSet()`, `spProgSet()`, `spPause()`/`spResume()` |
| `src/js/63_suppn.js` | compléments : rappels `spTick()` (bandeau `spBanner()`, notification `spNotify()`), actions du service worker `spDrain()`, agenda `.ics` (`spIcs()`, `spIcsOpen()`, `spIcsState()`) |
| `src/js/63_suppui.js`, `63_suppv.js` | compléments : écrans (`renderSupp()`, Aujourd'hui, Mes compléments, Cycles, `spHome()` de l'accueil), calendrier `spCalHtml()`, historique, fiche `spEdit()`, prise `spIntake()`, réglages `spSettings()`, agenda `spAgenda()` |
| `src/js/67_plan.js` | **planificateur (v7.7)** : `S.plan` = `progs` (programmes, séances types `ts` avec jours `dow` et exercices) + `it` (séances prévues : `d`, `d0` date d'origine, `st` plan/skip, `sid` séance faite, `sn` copie du prévu) ; `plGen()` (6 semaines devant, jamais dans le passé), `plActivate()`, `plStop()`, `plRegen()`, statut `plSt()` (prévue, reportée, faite, incomplète, non faite, manquée), `plOnSave()`/`plOnDel()` (liaison), propositions `plProps()`, `plMoveTo()` (échange si occupé), page `plPage()`, éditeur `plEdit()`, carte du jour `plDayHtml()`, formulaire prérempli `plFormOpen()`, détail par série (`perf[x].sets`, `plSetRows()`) |
| `src/js/68_live.js` | **mode séance (v7.8)** : `S.run` (séance en cours : exercices, prévu `p`, séries faites, exercice en cours `i`, pauses) ; `lvStart()`, `lvFromPlan()`, `lvFromForm()`, écran `#ses7` (`lvDraw()`), `lvDone()` (série + repos sur le minuteur, `TM.lv`), `lvFinish()` (séance normale reliée au planning), petite barre `#ses7chip`, reprise `lvBoot()` |
| `src/js/69_perf.js` | **analyse par exercice (v7.8)** : `pfPanel()` (mesure `S.pfm`, période `S.pfp`, courbe, comparaison, records, dernières séances), `pfRows()`, 1RM estimé `pf1rm()` (Epley, 1 à 12 rép.) |
| `src/js/77_ana.js` | **analyses (v7.9)** : répartition musculaire `anVol()` / `anPanel()` (pondération des secondaires `S.anw`, période `S.anp`, jambes détaillées `anMap()`, silhouette `anBody()`), plateaux `anPlateau()` (6 séances, 5 semaines, jamais après deux mauvaises séances), surcharge progressive `anOver()` / `anOverHtml()` (propositions à valider, `p.ov` = « garder ») |
| `src/js/78_recov.js` | **journal de récupération (v8.0)** : `S.recov[date] = {sq, sh, en, fa, so, mo, st, rc, mu, u}` ; feuille `rcSheet()`, ligne d'accueil `rcHome()`, panneau `rcPanel()` (moyennes, courbe `S.rcc`, tendances descriptives seulement) |
| `src/js/72_skills.js` | **Skills (v8.1, sans jeu)** : `SKILLS` (app.js : nom, étapes) + `SKD` (description `d`, prérequis `pre` en texte ou `[skill, étape]` lu dans l'autre skill, points techniques `tk`, exercices utiles `ex`) ; `renderSkills()`, `skTop()`, `skDetail()`, `skTap()` (valider = les précédentes aussi, annuler = les suivantes aussi, message annulable) ; plus d'XP, de niveaux, de médailles ni de carte |
| `src/js/79_lib.js` | **bibliothèque d'exercices (v8.2)** : `S.lib[nom]` (mp, ms, eq, ty, dif, d, tk, er, par = variante de, u), `lbMus()`, `lbEq()`, `lbTy()`, `lbTips()`, fiche `lbCard()` (appelée par `showGuide()`), éditeur `lbEdit()` / `lbSave()`, renommage avec historique `lbRename()`, filtres de la liste `lbFilterHtml()` / `lbPass()`, remplacements `lbAlts()` / `lbReplSheet()` / `lbDoRepl()` (formulaire : `form.rp`, mode séance : `e.rf`, séance : `rp`) ; `S.eqOk` = matériel disponible |
| `src/js/79_wod.js` | **EMOM / AMRAP / For Time (v8.2)** : séance `wod` = {k, n, min, rd, rpm, tot, xr, t, rl} ; saisie `wodForm()` (formulaire > Détails), `wodHtml()`, comparaison `wodPanel()` (Progrès > Stats, `#wod8`), `wodTot()`, `wodReg()` |
| `src/js/81_bilan.js` | **bilans (v8.3)** : `bilRange()`, `bilData(from,to)` (séances, temps, volume, records, régularité, exercices, performances, muscles, récupération, mensurations ; rien d'inventé), feuille `bilSheet()` / `bilDraw()`, rapport PDF `bilPdfDoc()` (petit moteur PDF `pdfDoc()` : texte, rectangles, lignes), comparaison `cmpSheet()` / `cmpDraw()` |
| `src/js/81_defi.js` | **défis (v8.3)** : `S.chals` = [{id, n, d, k (tot, max, kg, sec, ses, man), x, tgt, cur, d0, d1, st (on, pause, done, stop), dn, u}] ; valeur actuelle `chCur()` depuis les séances, réussite `chSync()` (après chaque séance), panneau `chPanel()` (Records, `#ch8`), éditeur `chEdit()` |
| `src/js/82_find.js` | **recherche globale (v8.4)** : `fdOpen()` (loupe `#srch` dans l'en-tête, `.h72q` sur l'accueil ; ouverture en capture, avant la scène), `fdRun(q)` (exercices, séances, records, mesures, objectifs, défis, compléments, notes, programmes), dates `fdDate()`, filtres `fdF` |
| `src/js/82_obs.js` | **observations d'équilibre (v8.4)** `obsList(days)` / `obsHtml()` (muscles opposés, peu travaillés, fréquence, gauche / droite ; null si pas assez de données) ; affichées dans Stats > Répartition musculaire. L'assistant de séance a été retiré en v8.5 (demande de Diego) |
| `src/js/64_notes.js` | Carnet de notes (`#carnet`) |
| `src/js/66_mesures.js` | page Mesures (`#mesures`, 1er sous-onglet de Progrès) : poids, tour de taille, **bras G/D, distance claviculaire, taille (m)** ; champs partagés `mzFields`/`mzRead`/`mzWrite` |
| `src/js/70_stats6.js` | Progrès, « Poids et mensurations » (`renderBW`, consigne `#mzTip`) ; badges en pin's sur la veste (`renderJacket`, `PIN_C`) ; liste des badges : `badgeList()` dans `app.js` (32, étiquette `l`) |
| `src/js/71_jacket7.js` | veste des badges, **une par saison** (`jacketSvg(saison)` : doudoune, bomber, coupe-vent, velours ; emplacements `JK_XY`) |
| `src/js/74_install.js` | **tutoriel d'installation** (`instShow()`, `instKind()`, illustrations `i8svg()`, `beforeinstallprompt`), partage de l'appli (`appShare()`, `APP_URL`) |
| `src/js/80_timers6.js` | minuteurs v6 + **minuteur indépendant (v7.4)** : `tmShow(full)`, mini-lecteur `tmMiniSync()`, `tmSave()`/`tmRestore()` (`localStorage carnet-tm`), `tmResync()`, arrêt annulable `tmStopU()`, notification au choix |
| `src/js/85_share6.js` | cartes de partage, `exFam()` / `mainEx()` (famille d'exercice) |
| `src/js/94_dict.js`, `95_i18n.js` | traductions EN/NL |
| `src/css/66_v7.css`, `67_nutri.css`, `68_v71.css`, `70_v72.css`, `71_v73.css`, `72_v74.css`, `73_v75.css`, `74_v76.css`, `75_v77.css`, `76_v78.css`, `77_v79.css`, `78_v80.css`, `79_v81.css`, `80_v82.css`, `81_v83.css`, `82_v84.css`, `83_v85.css`, `84_v86.css` | styles v7 (saisons, nutrition, scènes, mesures, carnet, réglages compacts, été v7.2, veste et pin's v7.3, tutoriel d'installation v7.4, compléments v7.5 : préfixe `sp7`, sauvegarde v7.6 : préfixe `bk7`, planificateur v7.7 : préfixe `pl7`, mode séance v7.8 : `ses7`, analyse : `pf7`, analyses v7.9 : `an7`, récupération v8.0 : `rc7`, v8.1 : Skills `sk8`, détails repliés `fdet` / `addf` / `an7wd`, lignes d'exercice `pl7er` / `.pf .pfn`, v8.2 : bibliothèque `lb8`, formats `wod8`, remplaçant `rp8`, v8.3 : bilans `bil8`, comparaison `cmp8`, défis `ch8`, v8.4 : recherche `fd8`, v8.5 (`83_v85.css`) : polices locales, champs 16 px, `.rdx`, confidentialité `pv8`, grand texte `html.fs-l` ; attention : `h72s` est la scène de l'accueil) |

## Traductions (EN / NL)
- Le français est la source. Un `MutationObserver` traduit les nœuds de texte et les attributs (`placeholder`, `aria-label`, `title`) avec `trS()`.
- `shape()` remplace dans la clé : le prénom par `{N0}`, les noms de mois et de jours par `{M0}`/`{D0}`, les nombres par `{0}`, `{1}`… Exemple de clé : `"Reste {0} g"`.
- `trS()` (v7.6) cherche dans l'ordre : texte exact ; clé mise en forme avec puis **sans** le prénom (un texte qui contient « Diego » doit aussi exister tel quel) ; **modèles à trou** `{*}` (ex. `"Pyramide « {*} » prête"`) : la phrase est traduite et le trou à part (nom d'exercice traduit, même en minuscules ; texte de l'utilisateur gardé) ; enfin « A · B » partie par partie. Résultats mis en mémoire. Dans un modèle à trou, écrire les nombres `{*}` aussi (leur numéro dépend de ce qui précède).
- Même mot français, deux sens (ex. « Réduire » un écran / une liste) : clé de contexte `<span class="notr" data-tri="Réduire l'écran">Réduire</span>` (v7.8).
- Une phrase construite par morceaux : préférer un modèle à trou `{*}`, ou mettre chaque morceau dans son propre élément, ou ajouter la phrase complète avec toutes ses variantes de signe (`+`, `−`, `±`).
- Textes hors de la page (PDF, CSV, partage, notifications, agenda) : passer par `trS()` explicitement.
- **Vérification du code** : `python3 dev/tools/i18n_static.py` (lit toutes les chaînes du code et de `body.html`, même des écrans rarement ouverts ; doit afficher `total 0`) ; `--frag` liste aussi les morceaux à vérifier. (La compétition de l'époque claude.ai a été supprimée en v8.5.)
- Néerlandais : vrais termes (optrekken, opdrukken, uitvalspassen, sportschool…), pas d'anglais quand un mot néerlandais existe ; noms de skills internationaux gardés (front lever, L-sit…).
- Parcours de l'appli : `NAME=Isabel python3 dev/tools/i18n_full.py en` (un autre prénom que Diego) (parcourt chaque écran, chaque guide d'exercice, le tutoriel sur iPhone/Android) ; pour tout attraper, `ALL=1` en `fr` puis `en` et comparer : un texte identique dans les deux langues n'est pas traduit (sauf noms anglais, unités, dates).
- Les zones de texte (`textarea`) : seul leur texte d'aide (`placeholder`) est traduit, jamais leur contenu.
- Ajouter : un fichier JSON `{"texte FR": ["EN", "NL"]}` puis `python3 dev/tools/i18n_set.py fichier.json` (ajoute ou corrige dans `src/js/94_dict.js` et `dev/i18n/extra.json`). Vérifier : `python3 dev/tools/i18n_collect.py dev/tools/out/manque.json` (parcourt l'appli en anglais et liste les textes restés en français ; « Comté » est normal).
- Anglais américain (fiber, color, favorite). Guillemets “ ” dans les traductions.

## Construire, tester, vérifier
```bash
python3 dev/build.py                                    # génère index.html
python3 -m http.server 8768 --bind 127.0.0.1            # à la racine du dépôt, dans un autre terminal
cd dev && python3 t16.py                                # tests Playwright (~6 min), voir le total dans dev/PLAN.md
```
- Playwright (Python) : `pip install playwright` puis `playwright install chromium` si aucun Chrome n'est installé ; les outils utilisent `/usr/bin/google-chrome` s'il existe.
- Captures (dans `dev/tools/out/`, ignoré par git) : `python3 dev/tools/shots_seasons.py 390 844 printemps ete automne hiver nuit` (planche par thème : accueil, calendrier, nutrition, outils, progrès, idées) ; `python3 dev/tools/shots_calendar.py 375 667` (calendrier mois, repos, semaine) ; `python3 dev/tools/preview_scenes.py` (planche de toutes les scènes par saison).
- Toujours vérifier en **390 x 844 et 375 x 667**, dans les 4 saisons et en Nuit / Minimal, puis regarder les images.
- Les tests utilisent la date du jour (`TK0`, `TK`) : plus de date en dur.
- Captures : `shots_seasons.py` montre accueil, calendrier, nutrition, mesures, carnet, outils et la veste des badges.

## Publier (seulement avec l'accord de Diego)
1. Monter la version à 4 endroits : `APP_V` (`dev/src/app.js`), `APP6` (`dev/src/js/10_core6.js`), `version.json`, cache `C` de `sw.js` (`carnet-vX-Y-Z`).
2. `python3 dev/build.py`, tests, captures ; supprimer les `dev/t16_*.png`.
3. Ajouter une section à `dev/PLAN.md`.
4. Commit en français, puis `git push origin main` (ne pas ajouter `dev/art/icons/`, dossier intermédiaire non suivi).
5. Vérifier `https://ardedi-pixel.github.io/Carnet/version.json?v=<aléatoire>` (le cache de github.io peut être en retard), puis donner le lien et la version entre guillemets.
- Sur iPhone, l'appli se met à jour en la fermant puis en la rouvrant.

## Outils de mémoire (deuxième cerveau, 2026-11-29) [fait, non publié]

- `dev/brain/tools/brain.py` : `status`, `find`, `build`, `check`, `changes`, `sync`, `test` (voir `dev/brain/README.md`).
- `dev/brain/tools/session_start.sh` : lancé par le hook SessionStart (`.claude/settings.json`) ; installe Graphify s'il manque (`pip install graphifyy==0.9.123`), reconstruit le graphe s'il est en retard sur le code, affiche `brain.py status`.
- Hook Stop (`brain.py stop-hook`) : une fois par session, si le code (`dev/src`, `dev/build.py`, `sw.js`, `version.json`) a changé depuis la dernière synchronisation de la mémoire (`dev/brain/sync.json`), demande à Claude de mettre la mémoire à jour (`/cerveau-maj`).
- Hooks Graphify (`graphify hook-guard`) : avant le premier Grep / Read d'une session, rappelle d'interroger le graphe et donne les nœuds trouvés ; après une compaction, redonne le graphe en une ligne.
- Graphe : `graphify-out/graph.json` construit par `graphify update .` (AST sans IA ; périmètre dans `.graphifyignore` : `dev/src`, `dev/brain`, `dev/build.py`, `dev/tools`, `dev/PLAN.md`, `CLAUDE.md`, `sw.js`), puis `brain.py build` ajoute les appels entre fichiers. Tout le JavaScript partage une portée et `build.py` refuse un nom déclaré deux fois : un appel `nom(` vers une fonction déclarée dans un autre fichier est donc sans ambiguïté (liens marqués `INFERRED`, `resolver: global-name`). Les titres Markdown de la mémoire sont des nœuds ; un nom de code entre accents graves crée un lien `references` vers le code.
- Graphe curé « Séances » : `dev/graph/` (`index.html`, `data.json`, `curation.json` : ce que fait chaque fonction, pourquoi, piège ; commit 9080e96). Ses descriptions sont montrées par `brain.py find`.
