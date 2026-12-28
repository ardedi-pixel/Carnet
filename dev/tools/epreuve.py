#!/usr/bin/env python3
"""Le contrôle qualité est-il fiable ? Chaque contrôle reçoit une version de l'appli abîmée exprès et doit la refuser, pour la bonne raison.
  python3 dev/tools/epreuve.py                les contrôles rapides (environ 4 min)
  python3 dev/tools/epreuve.py lisible robot  ceux-là (les longs : badges majour ouverture film film2 attente chiffres abime pieges vitesse lisible webkit robotwk images robot mobile regressions)
À refaire quand un outil de contrôle change. Tout se passe dans une copie temporaire : le projet n'est jamais touché.
Une version refusée est notée (dev/.t16_epreuve.json, jamais publié) : relancée après une coupure, l'épreuve reprend où elle en était, tant que ni l'appli ni les outils n'ont changé."""
import os,sys,re,json,shutil,hashlib,subprocess,tempfile,threading,time
from concurrent.futures import ThreadPoolExecutor
RAC=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
J='dev/src/js/'
# contrôle, ce qui est abîmé, fichier, texte d'origine, texte abîmé, ce que le refus doit dire (précis : ce défaut-là et pas un autre)
CAS=[
 ('construit','index.html retouché à la main','index.html','</body>','<!-- à la main --></body>','ne correspond pas'),
 ('construit','une capture d\'installation annoncée à une mauvaise taille (Android ne la montre plus, sans rien dire)','manifest.webmanifest','"screen-2.jpg","sizes":"1080x2340"','"screen-2.jpg","sizes":"1080x1920"','annoncée 1080x1920'),
 ('construit','un retrait de commentaires qui emporte du code (« image/* »)','dev/build.py','(?:(?<=[;,{}()\\[\\]>&|?:=+])|(?<=[ \\t]))[ \\t]*/\\*','[ \\t]*/\\*','a changé le code'),
 ('code','un nom qui n\'existe pas','dev/src/app.js',"const APP_V='","function epreuveX(){return nomInconnu(1)}\nconst APP_V='",'nomInconnu'),
 ('code','une fonction qui ne sert plus','dev/src/app.js',"const APP_V='","function epreuveX(){return 1}\nconst APP_V='",'epreuveX'),
 ('code','un bouton que rien n\'écoute',J+'70_prog.mjs','data-stf="open"','data-epreuve="1" data-stf="open"','data-epreuve'),
 ('code','un point-virgule oublié qui colle deux lignes',J+'79_lib.js',"forEach(e=>{if(e.x===a)e.x=b}); /* v9.3 : ce point-virgule","forEach(e=>{if(e.x===a)e.x=b}) /* v9.3 : ce point-virgule",'newline'),
 ('version','cache hors ligne d\'une autre version','sw.js',"const C='carnet-v","const C='carnet-v0-",'cache 0'),
 ('textes','une traduction oubliée',J+'94_dict.js','"Comment c\'était ?": "How was it?",','','total 1'),
 ('iphone','une écriture que Safari ne sait pas lire','dev/src/app.js','const buzz=p=>{','const sg=/(?<=a)b/;const buzz=p=>{if(sg.test(p))return;','recherche arrière'),
 ('iphone','une fonction absente de Safari, sans vérifier','dev/src/app.js','const buzz=p=>{','const buzz=p=>{requestIdleCallback(()=>{});','requestIdleCallback'),
 ('iphone','un préfixe oublié','dev/src/css/90_v93.css','','\n.gr9r{user-select:none}','-webkit-user-select'),
 ('iphone','un champ de saisie trop petit : l\'iPhone zoome','dev/src/css/73_v75.css','font:inherit;font-size:max(16px,1em);max-width:150px','font:inherit;max-width:150px','champ sous 16 px'),
 ('iphone','un texte de 9 px','dev/src/css/90_v93.css','','\n.gr9r{font-size:9px}','texte sous 11 px'),
 ('iphone','une fenêtre plus haute que la partie visible de Safari','dev/src/style.css','max-height:92vh;max-height:92dvh;','max-height:92vh;','hauteur en vh'),
 ('textes','une clé de traduction qui ne peut jamais servir',J+'94_dict.js','{*} {0} jours par semaine ou plus','{*} 3 jours par semaine ou plus','total'),
 ('textes','une phrase composée qui reste en français (« 3 restants · fin 10:45 »)',J+'94_dict.js','"{0} restants":"{0} left",','','restants'),
 ('textes','une phrase oubliée dont les mots existent aussi en anglais (« Format : Dips »)',J+'94_dict.js','"Format : {*}":"Format: {*}",','','Format :'),
 ('textes','une traduction rangée sous un texte que l\'appli n\'affiche pas tel quel (émoji)',J+'94_dict.js','"Test max enregistré !": ','"Test max enregistré ! 📈": ','Test max enregistré'),
 ('style','une règle de style morte','dev/src/style.css','','\n.jamaisvu{color:red}','jamaisvu'),
 ('securite','un script extérieur','dev/src/head.html','</title>','</title><script src="https://exemple.org/x.js"></script>','exemple.org'),
 ('securite','une image extérieure','dev/src/body.html','<main','<img src="//exemple.org/x.png" alt=""><main','exemple.org'),
 ('securite','une protection affaiblie','dev/src/head.html',"connect-src 'self'","connect-src 'self' https://exemple.org",'CSP'),
 ('securite','le code écrit dans une balise de nouveau permis','dev/src/head.html'," script-src-attr 'none';",'','CSP affaiblie : script-src-attr'),
 ('securite','une adresse e-mail publiée','dev/PLAN.md','# ','# quelquun'+'@'+'gmail.com ','adresse e-mail'),
 ('securite','une clé publiée','dev/PLAN.md','# ','# ghp'+'_'+'A1b2C3d4E5f6G7h8 ','clé secrète'),
 ('securite','un détail personnel remis dans les notes','dev/PLAN.md','# ','# mot'+'dessai ','détail personnel dans dev/PLAN.md'),
 ('securite','les notes de projet servies comme pages web','_config.yml','  - dev/\n','','pages web : dev/'),
 ('securite','une sauvegarde personnelle oubliée à côté de l\'appli','carnet-sauvegarde.json','','{"app":"carnet-de-seances"}','serait publié : carnet-sauvegarde.json'),
 ('surete','une connexion coupée à la première ouverture, sans rien dire','dev/src/head.html','setTimeout(vu,7000);','','connexion coupée dans le code'),
 ('surete','un message « connexion coupée » pendant que la page arrive','dev/src/head.html','if(l===n)secours(1)','secours(1)','réseau très lent mais la page avance'),
 ('surete','deux fenêtres qui s\'écrasent',J+'14_sur.mjs','export function revJoin(){','export function revJoin(){if(1)return false;','deux fenêtres'),
 ('surete','une fenêtre qui enregistre à son réveil avant d\'avoir lu l\'autre',J+'14_sur.mjs','export const reveil=f=>setTimeout(()=>{if(!document.hidden)f()},300);','export const reveil=f=>f();','toujours là après son réveil'),
 ('surete','des données illisibles écrasées',J+'14_sur.mjs','export function abimeKeep(raw){','export function abimeKeep(raw){if(1)return;','illisible'),
 ('surete','des données effacées qui reviennent',J+'16_priv.mjs','  marque(); /*','  /*','dormait'),
 ('surete','des données effacées réécrites par une fenêtre qui recharge',J+'14_sur.mjs',"function repart(){window.CARNET_WIPED=1;try{Storage.prototype.setItem=function(){}}catch(e){}location.reload()}",'function repart(){location.reload()}','une par une'),
 ('surete','les sauvegardes automatiques arrêtées par une coupure',J+'15_backup.js','if(re||window.CARNET_WIPED)throw e;','throw e;','coupée'),
 ('surete','les sauvegardes automatiques muettes après une horloge avancée',J+'15_backup.js','return passe(t)?t:0};','return t};','horloge avancée puis remise'),
 ('surete','une vieille sauvegarde proposée, datée de l\'an prochain',J+'15_backup.js','o=P.find(x=>passe(x.t))||P[0];','o=P[0];','est la plus récente'),
 ('surete','des boutons muets après une horloge reculée',J+'59_mobile9.js','function once9(k,ms){const n=performance.now(),','function once9(k,ms){const n=Date.now(),','les corbeilles répondent'),
 ('surete','l\'appli figée après un appui long et une horloge reculée',J+'30_ui6.js',"lpFired=performance.now();ctxMenu(id,x0,y0)},470)});\ndocument.addEventListener('click',e=>{if(performance.now()-lpFired","lpFired=Date.now();ctxMenu(id,x0,y0)},470)});\ndocument.addEventListener('click',e=>{if(Date.now()-lpFired",'n\'est pas figée'),
 ('surete','une fusion qui ramène l\'objectif atteint',J+'15_backup.js','m.goals=bkCible(','m.goals=bkUnion(','objectif atteint'),
 ('surete','une fusion qui double les séances prévues',J+'15_backup.js','!(nu(i)&&ua[i.pid]>=ub[i.pid])','true','programme modifié'),
 ('surete','une fusion qui garde les séances d\'un programme arrêté',J+'15_backup.js',"!(off.has(i.pid)&&!i.sid&&i.d>=TK&&['plan','skip'].includes(i.st))",'true','dans la sauvegarde'),
 ('surete','une fusion qui compte deux fois un aliment renommé',J+'15_backup.js','||seul(L,e)&&seul(y[mo],e)','','aliment renommé'),
 ('surete','une fusion qui liste deux fois un exercice changé de groupe',J+'15_backup.js','.filter(e=>!h.has(e)&&h.add(e))','.filter(e=>!(x&&x[1].includes(e)))','changé de groupe'),
 ('surete','une fusion qui écrase les séances corrigées quand un exercice a été renommé',J+'13_exid.mjs','if(u===undefined)delete o.u;else o.u=u','','ne sont pas écrasées'),
 ('surete','un exercice renommé dans une fenêtre, historique coupé en deux dans l\'autre',J+'14_sur.mjs','exIdAlign(o)).data','o).data','garde tout son historique'),
 ('surete','une sauvegarde importée sur un téléphone neuf sans ses réglages',J+'15_backup.js','vide=bkVide(cur)','vide=false','téléphone neuf'),
 ('surete','des repas et des prises fusionnés dans une page qui reste masquée',J+'15_backup.js','if((j||c)&&vu&&m.tabs)','if(0)','reviennent avec leurs données'),
 ('surete','un minuteur créé ici remplacé sans demander à l\'import',J+'15_backup.js','&&!arr(d.presets).some(p=>p&&!/^px\\d$/.test(p.id))','','la moindre chose créée ici'),
 ('surete','iPhone, appli pas installée : le risque d\'effacement passé sous silence',J+'74_install.js','function instRisk(){return PLAT.ios&&','function instRisk(){return false&&','iPhone, pas installée'),
 ('surete','l\'introduction promet que les séances restent, alors que l\'iPhone peut les effacer','dev/src/app.js','(PLAT.ios&&!inst?\'Touche « Noter','(false?\'Touche « Noter','iPhone, pas installée'),
 ('surete','à la fin de l\'installation, un bouton « Copier mon code » qui ne copie rien',J+'74_install.js',"if(w)codeBtn($('i8code'))",'','suit dans l\'appli installée'),
 ('surete','une étape d\'installation ouverte au milieu, titre caché (grand texte, petit écran)',J+'74_install.js',"innerHTML=instHtml();o.scrollTop=0}","innerHTML=instHtml()}",'chaque étape s\'ouvre en haut'),
 ('surete','l\'appli installée qui demande encore de l\'installer',J+'74_install.js','PLAT.ios&&!isStandalone()&&!bkVide','PLAT.ios&&!bkVide','jamais dans l\'appli installée'),
 ('surete','le rappel d\'installer à chaque ouverture',J+'15_backup.js','if(w?now-r<7*864e5:','if(w?false:','une fois par semaine au plus'),
 ('surete','la fin de l\'essai qui oublie ce qui y a été noté','essai/index.html',"raw=localStorage.getItem('carnet-essai-seances')||''","raw=''",'fin de l\'essai'),
 ('surete','la fin de l\'essai qui ne mène pas à l\'appli','essai/index.html',"else location.replace('../')","",'tout droit à la vraie appli'),
 ('surete','« Effacer le ressenti » qui laisse l\'ancien dans le brouillon',J+'61_seance9.js',"s9DraftSave()},true);","s9DraftSave()});",'effacé aussi dans le brouillon'),
 ('surete','un test sauté sans le dire','dev/tools/surete.py',"def ok(c,t,x=''):R.append(","def ok(c,t,x=''):\n    if len(R)>20:return\n    R.append(",'n\'a pas tourné'),
 ('annuler','un aliment annulé qui revient dans le mauvais jour',J+'62_nutri.js','nDayW(day)[m].splice(+i,0,rm)','nDayW(nutD)[m].splice(+i,0,rm)','il revient dans son jour'),
 ('annuler','une récupération annulée qui efface un autre jour',J+'78_recov.js','()=>{if(bk)RC()[day]=bk;else delete RC()[day];','()=>{if(bk)RC()[rcK]=bk;else delete RC()[rcK];','l\'autre jour n\'est pas touché'),
 ('annuler','un exercice remplacé dont les séries prévues ne reviennent pas',J+'79_lib.js','bk.forEach(([o,k,v])=>{if(v===undefined)delete o[k];else o[k]=v});','','les séries prévues reviennent'),
 ('annuler','le même exercice deux fois dans une séance',J+'79_lib.js','if(f.ex.some(z=>norm(z)===norm(y))){','if(0){','ni proposé, ni accepté'),
 ('annuler','le dernier mot perdu quand l\'appli est quittée aussitôt',J+'59_mobile9.js','if(document.hidden&&!window.CARNET_WIPED)TARD','if(0)TARD','une note : l\'appli quittée aussitôt'),
 ('annuler','le dernier chiffre perdu quand la saisie est fermée aussitôt','dev/src/app.js','function close(){tardNow(s9DraftNow);','function close(){','saisie fermée aussitôt le dernier chiffre tapé'),
 ('annuler','un double toucher qui supprime deux objectifs','dev/src/app.js',"if(!g||!once9('rm',450))return;","if(!g)return;",'double toucher pour supprimer un objectif'),
 ('annuler','un double toucher qui tombe sur ce qui vient de s\'ouvrir',J+'59_mobile9.js','q.t-p.t<350','q.t-p.t<0','double toucher, le « + » du calendrier'),
 ('annuler','un double toucher qui confirme une suppression',J+'59_mobile9.js','JSON.stringify(b.dataset)+','','double toucher pour supprimer un lien'),
 ('annuler','une étape de skill validée puis annulée par un double toucher',J+'72_skills.js',"if(!once9('sk'+v,350))return;",'','double toucher, une étape de skill'),
 ('annuler','deux tranches de pyramide supprimées par un double toucher','dev/src/app.js',"R.length>1&&once9('rm',450)",'R.length>1','double toucher, une tranche de pyramide'),
 ('annuler','l\'écran de secours caché derrière l\'écran d\'ouverture','dev/src/head.html','body>:not(#splash,#secours,#vne)','body>:not(#splash,#vne)','code illisible par le téléphone'),
 ('annuler','l\'écran de secours qui attend que la page soit commencée','dev/src/head.html','(document.body||document.documentElement).appendChild(d)','document.body.appendChild(d)','connexion coupée dans les styles'),
 ('annuler','le message « connexion coupée » qui reste sur l\'appli démarrée','dev/src/tail.html','if(z)z.remove();','','page arrêtée longtemps, puis repartie'),
 ('annuler','l\'écran d\'ouverture qui s\'efface pendant que la page arrive encore','dev/src/head.html','html:not(.dem) #splash{animation','#splash{animation','réseau très lent mais la page avance'),
 ('annuler','le curseur du ressenti qui s\'élargit sous le doigt','dev/src/css/62_feat.css','.feel6.unset .fclr{visibility:hidden}','.feel6.unset .fclr{display:none}','double toucher, « Effacer le ressenti »'),
 ('majour','une donnée oubliée à la mise à jour',J+'10_core6.js','function v6Load(){','function v6Load(){delete S.tests;','donnée'),
 ('majour','un vieux défi réussi qui se rouvre tout seul après la mise à jour',J+'81_defi.js','if(was&&was.includes(c.id)&&chCur(c)',"if(c.st==='done'&&c.k!=='man'&&chCur(c)",'chals'),
 ('majour','une copie hors ligne incomplète','sw.js',"'./icon-192.png',","'./absent.png',",'hors ligne'),
 ('majour','une ancienne copie hors ligne jamais effacée','sw.js',"x.startsWith('carnet-v')","x.startsWith('carnet-jamais')",'copie hors ligne remplacée'),
 ('majour','une page coupée en route gardée à la place de l\'appli','sw.js',"||!h.trimEnd().endsWith('</html>')",'','page coupée en route'),
 ('majour','la page d\'un wifi public gardée à la place de l\'appli','sw.js',"!h.includes(\"const APP_V='\")",'0','wifi public'),
 ('majour','« Mettre à jour » qui rouvre l\'ancienne version','dev/src/app.js',"location.replace('?maj='+Date.now()+location.hash)",'location.reload()','la nouvelle version, tout de suite'),
 ('majour','une page plus récente jamais cherchée derrière','sw.js',"dort(4000).then(()=>page())","dort(4000)",'prise derrière'),
 ('chiffres','les échauffements comptés comme de vraies séries',J+'67_plan.js',"const W=p.sets.filter(z=>z&&z.t!=='w');",'const W=p.sets;','affiché'),
 ('chiffres','une période décalée d\'un jour',J+'70_prog.mjs','from:n?key(add(T,-n+1))','from:n?key(add(T,-n))','affiché'),
 ('chiffres','le jour du changement d\'heure compté comme un jour de moins','dev/src/app.js',"const jEntre=(a,b)=>Math.round(","const jEntre=(a,b)=>Math.floor(",'semaine du programme commencé le'),
 ('chiffres','un défi de 33 séances proposé le 1er du mois',J+'50_rewards6.js','proj=v=>T.getDate()<7?0:','proj=v=>','défi du mois'),
 ('chiffres','« 14 juillet » compris comme le 14 juin dans la recherche',J+'82_find.js','some(y=>y.startsWith(w))','some(y=>y.startsWith(w.slice(0,3)))','recherche « '),
 ('chiffres','le rapport du coach lit une valeur qui n\'existe plus',J+'88_coach.mjs','row(p.x,pfTxt(p.m,p.x,p.b),bilAv(p))',"row(p.x,p.b.v+' '+p.b.u,bilAv(p))",'PDF du coach, mise en page'),
 ('chiffres','un long détail du rapport du coach imprimé sur le bas de page',J+'81_bilan.js','P.wrap(c,8.5,cw,0,n).forEach(l=>{P.need(12);','P.wrap(c,8.5,cw,0,n).forEach(l=>{','longues notes, mise en page'),
 ('chiffres','une semaine à cheval sur deux mois comptée à moitié dans le bilan du mois',J+'81_bilan.js','n:S.sessions.filter(s=>s.date>=w','n:ss.filter(s=>s.date>=w','séances par semaine : affiché'),
 ('chiffres','les records comptés dans l\'ordre d\'arrivée au lieu de l\'ordre des dates','dev/src/app.js',"const recH=r=>arr(r.hist).slice().sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:0);",'const recH=r=>arr(r.hist);','records battus'),
 ('chiffres','les barres du bilan du mois datées une semaine trop tard',J+'81_bilan.js','l:dShort(w.w),a:','l:dShort(key(add(parse(w.w),7))),a:','séances par semaine'),
 ('abime','des données abîmées plus réparées',J+'11_valid.mjs','export function dataFix(){','export function dataFix(){if(1)return;','TypeError'),
 ('pieges','un identifiant reçu qui glisse du code dans la page',J+'11_valid.mjs',"const VD_TEC=['id',","const VD_TEC=[",'chals.*.id'),
 ('pieges','un nombre reçu en texte, écrit tel quel dans la page',J+'11_valid.mjs',"return vdNums(c,['tgt','cur'])",'return c','chals.*.tgt'),
 ('pieges','la page démarrée qui accepte encore du code',J+'99_boot6.js',"m.content=\"script-src 'self'\"","m.content=\"script-src 'self' 'unsafe-inline'\"",'du code glissé dedans : cadre'),
 ('pieges','un lien « javascript: » reçu et posé tel quel','dev/src/app.js','esc(urlOf(l.u))','esc(l.u)','est posé comme un vrai lien'),
 ('pieges','un nom d\'objectif reçu, écrit tel quel dans la liste des badges',J+'72_badges.mjs',"+esc(x.on?x.w||'débloqué':x.h)+","+(x.k==='OB'?x.w:esc(x.on?x.w||'débloqué':x.h))+",'goals.*.ex : inséré dans la page'),
 ('pieges','un nom d\'exercice reçu, écrit tel quel dans l\'écran d\'un badge',J+'72_badges.mjs',"'</h2><p class=\"bgw\">'+esc(w)+","'</h2><p class=\"bgw\">'+(seul&&x.k==='R'?w:esc(w))+",'bdgShow → bdgs : '),
 ('pieges','les apostrophes d\'une note effacées au chargement',J+'11_valid.mjs',"'dur','feel'];","'dur','feel','note'];",'texte modifié au chargement : sessions'),
 ('vitesse','une page trop lourde à télécharger','dev/build.py','out=re.sub(','_=re.sub(','fichier : 480 Ko'),
 ('vitesse','un décor qui ne s\'arrête jamais',J+'10_core6.js','&&Date.now()<AMB.fin','','repos'),
 ('vitesse','un écran lent',J+'70_prog.mjs','export function renderStatsPage(){','export function renderStatsPage(){for(const t=performance.now();performance.now()-t<350;);','stats'),
 ('lisible','un texte trop pâle','dev/src/css/90_v93.css','','\n.rw9b small{opacity:.3}','× 0.30'),
 ('lisible','un bouton qui sort de sa carte','dev/src/css/90_v93.css','','\n.acts{flex-wrap:nowrap!important}.acts .btn{white-space:nowrap!important;min-width:260px!important}','bouton hors de sa carte'),
 ('lisible','un libellé coupé en bas de son bouton (« Enregistrer la séance » en très grand texte)','dev/src/style.css','.box>.acts .btn{flex:1 1 auto;height:auto;min-height:52px;','.box>.acts .btn{flex:1 1 auto;height:52px;','plus haut que son bouton « Enregistrer'),
 ('lisible','la croix d\'une feuille par-dessus les boutons qui défilent','dev/src/style.css','#gbox::before{height:calc(17px + var(--d,0px));margin-bottom:calc(0px - var(--d,0px))}','','posé sur un autre en défilant « Fermer'),
 ('lisible','un titre d\'écran coupé par « … »','dev/src/app.js','if(w<=l+.05)return;','if(w<=l+9e9)return;','titre tronqué'),
 ('lisible','un mot coupé en deux en grand texte','dev/src/css/90_v93.css','','\n.rw9n{max-width:52px}','mot coupé'),
 ('lisible','un texte illisible dans un écran rare (nouvelle version)','dev/src/style.css','.upd button{border:0;background:var(--on-lead,#101010);color:var(--lead);','.upd button{border:0;background:#101010;color:var(--hi);','bouton « Mettre à jour » confondu'),
 ('lisible','un bouton noir sur fond noir (minuteur, thème Minimal)','dev/src/css/64_v62.css','--lead:var(--lead-dk);--acct','--acct','bouton « Terminer le repos » confondu'),
 ('lisible','le minuteur en pause blanc sur blanc (thèmes clairs)','dev/src/style.css','.tmo{position:fixed;inset:0;z-index:45;','[data-theme=light] .tmo{background:rgba(243,243,239,.98)}\n.tmo{position:fixed;inset:0;z-index:45;','r-pause'),
 ('lisible','le nom d\'un complément écrasé par son état','dev/src/css/90_v93.css','.sp7rn b,.tpt #tpL','.tpt #tpL','texte coupé « Magnésium'),
 ('lisible','la date et le prénom de l\'accueil sous la loupe','dev/src/css/90_v93.css','calc(max(4vw,16px) + 102px) 0 max(4vw,18px)','76px 0 max(4vw,18px)','sous le bouton « Rechercher »'),
 ('lisible','un en-tête plus large que sa colonne (EMOM, pyramide)','dev/src/css/90_v93.css','.s9ef2 small{font-size:min(calc(12px*var(--fs,1)),3.5vw);overflow:visible}html.fs-l .s9em{grid-template-columns:repeat(2,minmax(0,1fr))}','.s9ef2 small{overflow:visible}','plus large que sa colonne'),
 ('lisible','un nom d\'exercice coupé par le bouton de son format','dev/src/css/90_v93.css','.s9top b{flex:1 1 auto;width:min-content;','.s9top b{flex:1 1 0;min-width:0;','mot coupé « Rétractions »'),
 ('lisible','un aliment coupé en morceaux dans la phrase à vérifier (grand texte)','dev/src/css/68_v71.css','.nl7n{flex:1 1 0px;min-width:auto;','.nl7n{flex:1 1 0px;min-width:0;','r-phrase'),
 ('lisible','un champ laissé avec le style du navigateur','dev/src/css/90_v93.css','','\n#fNote{border:2px inset gray!important}','fNote'),
 ('images','le personnage dessiné par-dessus les chiffres du mois',J+'85_share6.js','sz=Math.min(560,H-106-y-ht)','sz=900','caché par un autre dessin'),
 ('lisible','le bilan du mois impossible à fermer sur un petit écran','dev/src/css/90_v93.css','','\n.pcard{overflow:hidden}','hors d\'atteinte « Continuer'),
 ('lisible','les exercices coupés dans la semaine du calendrier','dev/src/css/90_v93.css','','\n.wex{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}','r-semcal'),
 ('lisible','un nom d\'exercice coupé après deux lignes sur l\'accueil','dev/src/css/90_v93.css','','\n.w72v{-webkit-line-clamp:2}','coupé après 2 lignes'),
 ('lisible','le numéro du jour coupé par sa case en grand texte','dev/src/css/90_v93.css','','\n.day .n{font-size:calc(17px*var(--fs,1))}','par .day'),
 ('lisible','un exercice coupé dans la fenêtre de choix','dev/src/css/90_v93.css','','\n#s9pick .chip[data-ex^="Tra"]{max-width:84px;overflow:hidden;white-space:nowrap}','r-choix'),
 ('lisible','les barres de « Comparer deux périodes » invisibles','dev/src/css/81_v83.css','.cmp8m li i{grid-column:2}','','graphique invisible'),
 ('lisible','des barres dont l\'échelle change d\'une ligne à l\'autre','dev/src/css/81_v83.css','grid-template-columns:110px 1fr 2.8em','grid-template-columns:110px 1fr auto','échelles différentes'),
 ('lisible','la séance visible sous « Enregistrer la séance » (iPhone à encoche)','dev/src/css/90_v93.css','.box>.acts{bottom:calc(-12px - env(safe-area-inset-bottom,0px));','.box>.acts{','de contenu visibles sous les boutons collés'),
 ('lisible','le titre de la page sur les collines du décor (iPhone à encoche)','dev/src/css/66_v7.css','calc(22% + .78*env(safe-area-inset-top,0px))','22%','(il faut 3) « Calendrier »'),
 ('lisible','l\'heure du téléphone, blanche sur un ciel clair (iPhone à encoche)','dev/src/css/90_v93.css','body::after{content:"";','body::after{content:none;','(heure du téléphone)'),
 ('lisible','le motif de saison du mois sur le bouton voisin (téléphone)','dev/src/css/90_v93.css','@media(max-width:430px){html[data-season] #month::after{display:none}}','@media(max-width:430px){html[data-season] #month::after{margin-left:96px}}','emblème'),
 ('lisible','un nom d\'exercice très long qui sort de sa puce','dev/src/css/90_v93.css','.chips .chip,.lb8kids .chip{overflow-wrap:anywhere}','','sort de .chip « W'),
 ('lisible','la quantité d\'un aliment coupée dans son raccourci','dev/src/css/70_v72.css','.nq8k>span small{flex:none;','.nq8k>span small{','1 plate'),
 ('lisible','la suite d\'une rangée qui défile, que rien ne montre',J+'59_mobile9.js',"r.classList.toggle('rgD',","r.classList.toggle('rgD',false&&",'la suite de la rangée ne se devine pas'),
 ('lisible','un titre qui se déplie, sans flèche','dev/src/css/90_v93.css',':is(.bk,.sp7fin,.sp7evs>details,.sp7more2)>summary::after{content:"";',':is(.bk,.sp7fin,.sp7evs>details,.sp7more2)>summary::after{','titre qui se déplie sans rien qui le montre'),
 ('lisible','le choix actif d\'une rangée à moitié hors de l\'écran','dev/src/app.js','function rowSel(r){','function rowSel(r){return;','choix actif coupé'),
 ('lisible','une charge écrite avec une virgule en anglais','dev/src/app.js',"const numL=v=>String(+String(v).replace(',','.')||0).replace('.',DEC());","const numL=v=>String(+String(v).replace(',','.')||0).replace('.',',');",'87,5 kg'),
 ('lisible','le titre d\'un volet qui mord sur son résumé en grand texte','dev/src/css/79_v81.css','.sk8x>summary>span{flex:1 1 0px;min-width:min-content}','.sk8x>summary>span{flex:1}','textes qui se touchent'),
 ('lisible','l\'heure d\'une prise sous la pastille du complément en grand texte','dev/src/css/90_v93.css','.sp7ht{width:calc(44px*var(--fs,1))}','','texte posé sur un voisin'),
 ('lisible','le texte d\'un rappel de compléments qui sort de son bandeau','dev/src/css/73_v75.css','.sp7bnt small{color:var(--mute);','.sp7bnt small{white-space:nowrap;color:var(--mute);','r-rappel'),
 ('lisible','les étapes pour emporter ses séances plus larges que l\'écran',J+'74_install.js','commence vide.</p><ol class="steps6">','commence vide.</p><ol class="steps6" style="min-width:420px">','r-emporter'),
 ('lisible','les noms de six onglets collés dans la barre du bas',J+'30_ui6.js',"vis.length>5?'auto':'1fr'","'1fr'",'onglets du bas collés'),
 ('images','les couleurs brutes du thème sur les images partagées',J+'85_share6.js','at:chFit(a,fonds,!L),','at:a,','peu lisible'),
 ('robot','un bouton qui plante',J+'70_prog.mjs',"const d=b.dataset;","const d=b.dataset;if(d.evo)throw new Error('panne exprès');",'panne exprès'),
 ('robot','un écran trop large seulement sur le plus petit téléphone','dev/src/css/90_v93.css','','\n@media(max-width:330px){.gr9r{min-width:420px}}','largeur 320 px'),
 ('robot','un texte trop pâle dans une feuille ouverte','dev/src/css/90_v93.css','','\n.box .gr9r{opacity:.25}','lisibilité'),
 ('robot','un champ trop petit pour un iPhone','dev/src/css/90_v93.css','','\n#cPerf .s9r input{font-size:12px!important}','champ de 12'),
 ('robot','une ligne à toucher que Safari ignore',J+'70_prog.mjs',"'<div class=\"rw9\">'+shown.map(","'<div class=\"rw9\"><p data-fx=\"Dips\">Dips</p>'+shown.map(",'toucher ignoré par Safari'),
 ('robot','un changement affiché mais jamais écrit sur le téléphone',J+'70_prog.mjs','S.db9p=d.st9;save();','S.db9p=d.st9;','pas enregistré : db9p'),
 ('robot','un chiffre tapé perdu si l\'appli est quittée avant la case','dev/src/app.js',"  if(['wuW','emT','emEx','pyEx'].includes(t.id))tard(save,500);",'','pendant la frappe, pas enregistré : wuW'),
 ('robot','un objectif ajouté que la page ne montre qu\'en y revenant','dev/src/app.js',"$('gMsg').textContent='';save();renderGoals();return}","$('gMsg').textContent='';save();return}",'page pas à jour'),
 ('robot','un bouton fait d\'un seul dessin, muet pour un lecteur d\'écran',J+'70_prog.mjs',' data-stf="open" aria-label="Filtrer par lieu ou par type">',' data-stf="open">','sans nom pour un lecteur d'),
 ('robot','un « Annuler » qui ne remet pas tout',J+'67_plan.js','return()=>{S.plan=bk;save();plRefresh()}','return()=>{save();plRefresh()}','« Annuler » ne remet pas tout'),
 ('robot','un « Annuler » qui ne remet pas toute la saisie',J+'79_lib.js','bk.forEach(([o,k,v])=>{if(v===undefined)delete o[k];else o[k]=v});','','« Annuler » ne remet pas la saisie'),
 ('robot','un « Annuler » oublié dans le brouillon du programme',J+'67_plan.js','t.ex.splice(Math.min(j,t.ex.length),0,e);plEdDraw();plDrSave()','t.ex.splice(Math.min(j,t.ex.length),0,e);plEdDraw()','brouillon de programme pas à jour'),
 ('robot','la page qui remonte toute seule quand on valide une étape',J+'59_mobile9.js','rgRO.observe(r);rowSel(r)}',"rgRO.observe(r);const a=r.querySelector('[aria-pressed=\"true\"],.on');if(a)a.scrollIntoView({block:'nearest',inline:'center'})}",'[data-sk='),
 ('robot','la page des réglages qui remonte quand on touche un choix','dev/src/app.js','function rowSel(r){requestAnimationFrame(()=>{','function rowSel(r){(f=>f())(()=>{','[data-c6='),
 ('robot','« 1 min 30 » coupé dans la liste du repos prévu',J+'67_plan.js',"v?v<60?v+' s':mmss(v):'–'","v?mmssL(v):'–'",'valeur de liste coupée'),
 ('robot','une carte redessinée qui déplie toutes ses explications',J+'59_mobile9.js','if(neuf)helpify()','','explication dépliée toute seule'),
 ('robot','un message caché derrière le « i » alors que sa zone est vide','dev/src/app.js','<p class="note" data-h="1">Entre ta charge de travail','<p class="note">Entre ta charge de travail','sa zone paraît vide'),
 ('robot','changer la date d\'une mesure efface les autres mesures du jour d\'arrivée, sans rien dire',J+'66_mesures.js','(x.d!==nd||vide&&nd!==od)','x.d!==nd','donnée disparue sans « Annuler »'),
 ('robot','« Choisis un exercice… » coupé dans « + Ajouter un record »','dev/src/css/90_v93.css','.addf .fld>select:first-child{flex:1 0 100%;','.addf .fld>select:first-child{flex:1;min-width:0;','coupée « Choisis un exercice'),
 ('robot','la date d\'un objectif coupée par l\'icône du calendrier en grand texte','dev/src/css/90_v93.css','.dlab{flex-wrap:wrap}.dlab input{flex:1 0 calc(40px + 120px*var(--fs,1));max-width:100%}','','date coupée'),
 ('robot','un long lien collé dans une note, qui sort de sa carte','dev/src/css/90_v93.css',':where(.notr,.snote,.sp7nt,.sp7rb,.pl7strip,.pl7tl,.h72o,.tlab,#setMain){overflow-wrap:break-word}','','sort de .pl7p'),
 ('robot','une feuille ouverte depuis une autre, au milieu, titre caché','dev/src/app.js','if(!o||!t||t!==gTit){g.scrollTop=g._d=0;g.style.setProperty(\'--d\',\'0px\')}','','feuille ouverte au milieu'),
 ('robot','le titre d\'une feuille collé contre son premier choix','dev/src/css/90_v93.css','#gbox h3+:is(.pl7opts,.seg),','','texte collé ('),
 ('mobile','le test max rouvre le clavier',J+'72_tests.mjs',"if(b.dataset.tstv){sel=b.dataset.tstv;","if(b.dataset.tstv){sel=b.dataset.tstv;ed=true;renderTests();document.querySelector('[data-tst]').focus();return;",'clavier'),
 ('regressions','l\'objectif écrit caché sous la carte de l\'accueil en grand texte','dev/src/css/90_v93.css','.h72h{height:auto;min-height:clamp(250px,40vh,330px)}','','objectif écrit, texte à 150 %'),
 ('regressions','l\'écran qui remonte quand on crée une sauvegarde',J+'15_backup.js',"el._open&&$('bk7l')?$('bk7l').innerHTML:",'','créer une sauvegarde'),
 ('regressions','une explication qui s\'ouvre trois écrans plus bas que son « i »',J+'30_ui6.js','.pop();if(!h)return;let b','[0];if(!h)return;let b','explication s\'ouvre juste en dessous'),
 ('regressions','un lien en forme de bouton, tout plat','dev/src/css/90_v93.css','a.btn{display:inline-flex;align-items:center;justify-content:center;text-decoration:none}','','pas de bouton plat'),
 ('regressions','la quantité par jour d\'un complément laissée en français en anglais',J+'63_suppv.js',"n>1?spS(n+' ×')+' '+spS(spU(f.q,f.u))+' = '+spS(spU(Math.round(f.q*n*1000)/1000,f.u))","n>1?spS(n+' × '+spU(f.q,f.u)+' = '+spU(Math.round(f.q*n*1000)/1000,f.u))",'chaque unité traduite'),
 ('regressions','les séances d\'un programme nommées en français en anglais',J+'67_plan.js',"const s=trS('Séance')+' ';","const s='Séance ';",'noms créés par l'),
 ('regressions','la note d\'un exercice perdue si l\'appli est quittée pendant la frappe','dev/src/app.js',"S.notes[guideFor]=t.value;tard(noteFiche,500);return","S.notes[guideFor]=t.value;return",'gardée à la fin de la frappe'),
 ('regressions','la liste de « Mon carnet » qui garde l\'ancienne note',J+'64_notes.js',"function noteFiche(){save();if(curV==='notes')renderNotes()}","function noteFiche(){save()}",'montre le nouveau texte'),
 ('regressions','le nom d\'un complément coupé en deux par « En pause »','dev/src/css/90_v93.css','flex:1 1 0px;min-width:auto;max-width:100%;overflow-wrap:break-word}.sp7cn small','flex:1 1 0px;max-width:100%;overflow-wrap:break-word}.sp7cn small','en pause garde ses mots entiers'),
 ('regressions','« Multivitamines » coupé en deux dans l\'historique','dev/src/css/90_v93.css','minmax(min-content,40%) minmax(0,1fr) auto','40% minmax(0,1fr) auto','« Multivitamines » en un seul morceau'),
 ('regressions','un exercice coupé en deux dans l\'éditeur de programme','dev/src/css/90_v93.css','.pl7mv{flex:0 1 auto;flex-wrap:wrap;justify-content:flex-end;min-width:44px}','','« Hyperextensions » en un seul mot'),
 ('regressions','la catégorie d\'un exercice coupée dans sa liste','dev/src/css/90_v93.css','.pl7f2:has(#lbC){grid-template-columns:repeat(auto-fit,minmax(min(100%,calc(200px*var(--fs,1))),1fr))}','','la catégorie se lit en entier'),
 ('regressions','un programme dont les jours changent sans que le calendrier suive',J+'67_plan.js','function plRegen(p){','function plRegen(p){if(1)return;','jour habituel changé'),
 ('regressions','un programme dont les exercices changent sans que les séances prévues suivent',J+'67_plan.js','function plFresh(pid){','function plFresh(pid){if(1)return 0;','suivent la modification'),
 ('pieges','un prénom glissé dans le dessin gardé pour l\'ouverture suivante',J+'99_boot6.js',"const splHtml=()=>'<div class=\"lg'","const splHtml=()=>'<div title=\"'+S.name+'\" class=\"lg'",'dessin gardé'),
 ('ouverture','le personnage absent de la première image','dev/src/head.html','if(p&&localStorage.getItem("carnet-splash")!=="off"){','if(0){','personnage absent de la première image'),
 ('ouverture','le titre pas à la même place que sur l\'image de lancement','dev/src/head.html','top:calc(50% + 54.47px)','top:calc(50% + 58px)','titre différent de l\'image de lancement'),
 ('ouverture','un écran d\'ouverture de la couleur du thème','dev/src/head.html','#splash{position:fixed;inset:0;z-index:100;background:#0b0b0c;','#splash{position:fixed;inset:0;z-index:100;background:var(--bg);','fond différent de l\'image de lancement'),
 ('ouverture','une page montrée à moitié composée','dev/src/head.html','html.dem body>:not(#splash,#secours,#vne){display:none!important}','','page en partie composée'),
 ('ouverture','plus assez de lettres pour que Safari dessine sans attendre la page','dev/src/head.html','.'*240,'.'*24,'pas plus de 200 lettres'),
 ('ouverture','une police demandée avant l\'écran d\'ouverture','dev/src/head.html','<span id="vne"','<link rel="preload" href="fonts/inter.woff2" as="font" type="font/woff2" crossorigin>\n<span id="vne"','demandé avant l\'écran d\'ouverture'),
 ('ouverture','l\'accueil d\'hier rechargé sans rideau','dev/src/app.js','rideau(()=>location.reload())','location.reload()','lendemain'),
 ('ouverture','une ouverture qui attend le réseau','sw.js','if(!n)return c||fetch(q);','if(!n)return fetch(q).catch(()=>c);','site muet'),
 ('attente','le code de l\'appli lancé avant la première image','dev/src/tail.html','requestAnimationFrame(function(){setTimeout(va,0)});','va();','passe avant la première image'),
 ('film','un écran vide entre l\'ouverture et l\'accueil',J+'99_boot6.js',"sp.classList.add('out');setTimeout(splFin,420)","document.body.style.visibility='hidden';splFin();setTimeout(()=>{document.body.style.visibility=''},300)",'écran vide'),
 ('film2','une image noire, sans titre, avant l\'ouverture (Chrome)','dev/src/head.html','l.rel="expect"','l.rel="rien"','le titre change pendant l\'ouverture'),
 ('regressions','Progrès qui ne repart pas de Stats à la réouverture de l\'appli',J+'99_boot6.js',"S.ptab='stats';","",'rouverte repart de Stats'),
 ('regressions','un texte anglais traduit une deuxième fois',J+'95_i18n.js','n._tr===n.data||','','chacun traduit une seule fois'),
 ('regressions','un record faux qui reste après avoir été corrigé',J+'73_records.mjs','r.hist=H.filter(h=>h.v<=v);','r.hist=H.slice();','ajusté à 13'),
 ('regressions','un record qui garde l\'ancienne date d\'une séance déplacée',J+'61_seance9.js','if(ss&&vn===vo){r.hist[i].d=ss.date;r.hist=recH(r);return}','','séance déplacée'),
 ('regressions','un défi réussi à cause d\'une valeur corrigée depuis',J+'81_defi.js',"if(was&&was.includes(c.id)&&chCur(c)<c.tgt){c.st='on';c.u=Date.now();ch=1}",'','séance supprimée'),
 ('regressions','un message en retard qui remplace « Annuler »',J+'61_seance9.js','s.id===ss.id);if(!ss||undoOn())return;','s.id===ss.id)||ss;','juste après un enregistrement'),
 ('regressions','un défi enregistré sous le texte tapé',J+'81_defi.js',"addExercise(exOf(xs,c&&c.x))","xs",'il avance'),
 ('regressions','les séries tapées effacées quand on renomme leur exercice',J+'79_lib.js',"if(!a||!b||a===b)return;fmRen(a,b);","if(!a||!b||a===b)return;",'les séries déjà tapées restent'),
 ('regressions','l\'apostrophe de l\'iPhone pas reconnue','dev/src/app.js',""".replace(/[’‘ʼ]/g,\"'\")""",'','trouvé sans accent, sans tiret'),
 ('regressions','en anglais, un objectif gardé sous le nom traduit',J+'95_i18n.js',"p.value=p.text;","",'relié aux séances'),
 ('regressions','les noms restés à côté de la liste jamais rattachés',J+'99_boot6.js','[exFix,lbFix,','[lbFix,','rejoignent Tractions et Pompes'),
 ('regressions','une recherche en anglais qui ne connaît que les noms français',J+'82_find.js','allEx().filter(x=>exHit(x,q))','allEx().filter(x=>has(x))','AK recherche en anglais'),
 ('regressions','un bilan coupé après huit exercices, sans le dire',J+'81_bilan.js',"</span></summary>'+o+L.slice(n).map(f).join('')+c+'</details>'","</span></summary></details>'",'tous dans le bilan'),
 ('regressions','les aliments favoris coupés à douze à la réouverture',J+'62_nutri.js',"n.pins=arr(n.pins).filter(x=>x&&x.n)}","n.pins=arr(n.pins).filter(x=>x&&x.n).slice(0,12)}",'13 aliments favoris'),
 ('regressions','une longue note coupée à la réouverture',J+'64_notes.js','.slice(0,NBMAX)','.slice(0,20000)','entière après réouverture'),
 ('regressions','un développé pris pour du vélo',J+'79_lib.js','|corde a sauter|saut a la corde|','|velo|corde a sauter|saut a la corde|','exercices courants reconnus'),
 ('regressions','une machine comptée comme des tractions','dev/src/app.js','pull[- ]?up|\\bchin|chest to bar/','pull[- ]?up|chin|chest to bar/','AL muscles travaillés'),
 ('regressions','un « même mouvement » entre exercices sans rapport',J+'79_lib.js',"fam&&fam!=='_'&&","fam&&",'AL remplacements'),
 ('regressions','un nouvel exercice enregistré « poids du corps » sans l\'avoir demandé',J+'79_lib.js',"(isNew?'':lbTy(x))","(isNew?'pdc':lbTy(x))",'AL nouvel exercice'),
 ('regressions','une fiche enregistrée avant, fausse pour toujours',J+'99_boot6.js','lbFix,rmSync,','rmSync,','AL fiches enregistrées avant'),
 ('regressions','un « poids du corps » choisi exprès, effacé à la mise à jour',J+'79_lib.js','&&!/squat|fente|lunge|mollet|calf|thrust|step|duct|kick/.test(t)','','AL mise à jour : un choix possible'),
 ('regressions','une dictée qui perd le lest',J+'61_voix.mjs','if(LEST.test(w)){lest();continue}','','AL dictée'),
 ('regressions','« Défi de octobre », « La séance de Émilie »','dev/src/app.js','function deMot(x){return (/^','function deMot(x){return (0&&/^','AM fr'),
 ('regressions','les jours passés d\'un complément qui changent quand on ajoute une prise',J+'63_supp.js','const spTk=(x,k)=>((x.tkh&&x.tkh.find(h=>k<=h.to))||x).tk;','const spTk=(x,k)=>x.tk;','AO ajouter « Midi »'),
 ('regressions','des séries perdues en renommant un exercice',J+'79_lib.js','if(i<0||p[a]&&p[b])return;','if(i<0)return;','AO renommer vers'),
 ('regressions','des tractions en L-sit créées en secondes','dev/src/app.js',"if(isTimed(n)&&REPS_RE.test(norm(n)))S.tset[n]=0;",'','AL « Tractions L-sit »'),
 # défauts qui n'existent pas dans Chromium (webkitRequestFileSystem n'existe que là) : seul le passage dans WebKit peut les voir
 ('webkit','un titre que seule la famille de moteur de l\'iPhone coupe','dev/src/app.js',"const w=L();h.style.cssText='';return w};","const g=document.createRange();g.selectNodeContents(h);const w=g.getBoundingClientRect().width;h.style.cssText='';return w};",'titre tronqué'),
 ('webkit','une erreur qui n\'arrive pas dans Chromium','dev/src/app.js','function fitHead(){',"function fitHead(){if(!window.webkitRequestFileSystem)setTimeout(()=>{throw new Error('épreuve')},0);",'erreur dans la page'),
 ('regressions','une mesure déplacée qui efface celles du jour d\'arrivée',J+'66_mesures.js','(x.d!==nd||vide&&nd!==od)','x.d!==nd','le reste de ce jour ne disparaît pas'),
 ('regressions','un partage annulé compté comme une sauvegarde','dev/src/app.js',"if(e&&e.name==='AbortError')return false}","if(e&&e.name==='AbortError')return true}",'partage annulé : rien n\'est noté'),
 ('regressions','« Code copié » alors que rien n\'est copié',J+'90_settings6.js',"catch(e){}a.remove();return ok}","catch(e){}a.remove();return true}",'copié pour de vrai'),
 ('regressions','une fiche fermée en touchant à côté qui perd la saisie sans rien dire','dev/src/app.js',"  if(t)gReprend(()=>","  if(0)gReprend(()=>",'AR complément fermé en touchant à côté'),
 ('regressions','en anglais, la fiche d\'un aliment restée en français',J+'62_nutri.js',"esc(trS(itQty(it)))","esc(itQty(it))",'AK aliment : cases en anglais'),
 ('regressions','un programme laissé en route dont la page ne dit rien',J+'67_plan.js',"const ch=plChanged(plEd);plRefresh();","const ch=plChanged(plEd);",'AR programme fermé en touchant à côté'),
 ('regressions','« Dans 10 min » d\'un rappel à l\'écran, qui ne revient pas 10 minutes après',J+'63_suppn.js',"spSet(k,it,'snz',{u:now+600000,","spSet(k,it,'snz',{u:now+6000000,",'N bandeau : « Fermer »'),
 ('regressions','« J\'ai un code » qui remplace tout sans demander',J+'90_settings6.js',"if(showOnb.re||!bkVide(packData())){","if(0){",'rien n\'est remplacé sans demander'),
 ('regressions','le filtre touché en bout de rangée, hors de l\'écran',J+'59_mobile9.js','rgRO.observe(r);rowSel(r)}','rgRO.observe(r)}','filtre touché en bout de rangée'),
 ('regressions','la légende du calendrier des compléments, toujours la même',J+'63_suppv.js',"SPLG.filter(z=>new RegExp('class=\"[^\"]*\\\\b'+z[0]+'\\\\b').test(M)).map(","SPLG.slice(0,5).map(",'N légende du mois'),
 ('regressions','un changement de dose, invisible le jour même',J+'63_supp.js',"x.dz.forEach(z=>{if(z.d===k)E.push(","x.dz.forEach(z=>{if(z.d===k&&n>0)E.push(",'N nouvelle dose : visible'),
 ('regressions','la semaine que montre une barre du bilan, jamais dite',J+'81_bilan.js',"'semaine du '+dLong(w.w),hi:","'semaine',hi:",'V bilan du mois : une barre par semaine'),
 ('webkit','un nombre affiché autrement que dans Chromium',J+'62_nutri.js','gfmt=v=>fmtN(r1(v))','gfmt=v=>fmtN(r1(v)+(window.webkitRequestFileSystem?0:1))','affiché autrement'),
 ('webkit','un coin de page effacé par l\'ombre d\'un dessin','dev/src/css/71_v73.css','','\n.jkt>svg{filter:drop-shadow(0 6px 10px rgba(0,0,0,.18))}','effacé dans WebKit'),
 ('webkit','une séance notée qui n\'est pas enregistrée','dev/src/app.js','async function save(){if(window.CARNET_WIPED)return;','async function save(){if(window.CARNET_WIPED||!window.webkitRequestFileSystem&&S.sessions.length===9)return;','une séance notée est enregistrée'),
 ('webkit','une date coupée dans la famille de moteur de l\'iPhone','dev/src/css/90_v93.css','','\n.sp7go input{max-width:70px!important}','date coupée'),
 ('robotwk','un bouton qui ne plante que dans la famille de moteur de l\'iPhone',J+'66_mesures.js',"[data-mzx],[data-mza]');if(!b)return;const d=b.dataset;","[data-mzx],[data-mza]');if(!b)return;const d=b.dataset;if(d.mzp&&!window.webkitRequestFileSystem)throw new Error('panne dans WebKit');",'panne dans WebKit'),
 ('badges','un badge donné une répétition trop tôt',J+'72_badges.mjs',"STAT,L.T,10,","STAT,L.T,9,",'badge « T10 » : pas gagné juste en dessous'),
 ('badges','des tractions avec élastique comptées comme de vraies tractions',J+'72_badges.mjs',"|assist|elast|","|assist|",'Tractions élastique : ne compte pas'),
 ('badges','un écran de badge par-dessus une saisie',J+'72_badges.mjs',"if(!libre()){bdgSoon(700);return}","",'jamais pendant une saisie'),
 ('badges','le résumé ouvert sans attendre le badge',J+'72_badges.mjs',"if(!L.length)return g&&g();S.cnt=obj(S.cnt);","return g&&g();S.cnt=obj(S.cnt);",'fin de séance : le résumé attend'),
 ('badges2','la question « C\'était un EMOM ? » recouverte par un badge',J+'72_badges.mjs',"||form||['sheet','gsheet'].some(i=>$(i).classList.contains('open'))","",'reste devant, aucun badge par-dessus'),
 ('badges','un record corrigé encore annoncé dans le résumé',J+'61_seance9.js',"q&&recMax(q)>=r.v}","1}",'puis le résumé, sans le record corrigé'),
 ('badges','« Annuler » perdu sous l\'écran du badge',J+'72_badges.mjs',"if(undoOn()){annul=1;clearTimeout($('snack')._t)}","",'étape touchée par erreur'),
 ('badges','un thème sans sa propre matière',J+'71_pins.mjs'," hiver:{m:"," hivver:{m:",'une matière différente dans chacun'),
 ('badges','un motif illisible sur l\'émail',J+'71_pins.mjs',"'#fff6e8');while(ctr(e,g)<4.6)","'#c07a6a');while(0)",'motif lisible sur chaque couleur'),
 ('badges','des boutons trop petits pour un doigt','dev/src/css/91_v94.css',".bgin .acts .btn{flex:1;height:52px}",".bgin .acts .btn{flex:1;height:36px;min-height:0;padding:0}",'bouton Continuer'),
]
# contrôles longs : tous leurs défauts dans une même version abîmée, un seul passage de l'outil, et chaque défaut doit être vu
GROUPE={'badges':[],'badges2':['record'],'annuler':['annule','double','frappe','secours'],'ouverture':['premiere','muet','tete','jour'],'film':['film'],'film2':['film'],'attente':['premiere'],'pieges':['7'],'lisible':[],'images':[],'webkit':['gestes','stats','records','nutrition','r-histo'],'robotwk':'--moteur webkit --n 1 --jeu moyen --partage 1 --tel iphone mesures'.split(),'regressions':['6'],'robot':'--n 4 --jeu moyen --partage 1 --tel iphone --contraste 6 --tailles 1 --graine 7 stats records nouvelle programmes skills reglages preparation mesures'.split()}
OUTIL={'regressions':'dev/t16_par.py','annuler':'dev/tools/surete.py','film':'dev/tools/ouverture.py','film2':'dev/tools/ouverture.py','badges2':'dev/tools/badges.py','attente':'dev/tools/ouverture.py','robotwk':'dev/tools/robot.py'}   # les autres : dev/tools/<contrôle>.py ; « annuler » : une partie du contrôle surete ; « film » et « attente » : une partie du contrôle ouverture ; « robotwk » : le robot dans WebKit, une partie du contrôle webkit
RAPIDES=['construit','code','iphone','version','textes','style','securite','surete','annuler']
def fichiers():
    L=subprocess.run(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=RAC,capture_output=True,text=True,check=True).stdout.split('\0')
    return sorted(f for f in L if f and not f.startswith(('graphify-out/','dev/brain/','dev/graph/')) and os.path.isfile(os.path.join(RAC,f)))
def copie(d,k):
    for f in fichiers():
        t=os.path.join(d,f);os.makedirs(os.path.dirname(t),exist_ok=True);shutil.copy2(os.path.join(RAC,f),t)
    subprocess.run(['git','init','-q'],cwd=d,check=True)
    # la version publiée : le contrôle « majour » part d'elle
    if k=='majour':subprocess.run(['git','fetch','-q',RAC,'refs/remotes/origin/main:refs/remotes/origin/main'],cwd=d,check=True)
def essai(L):
    """L : un ou plusieurs défauts du même contrôle, dans la même version abîmée (voir GROUPE)"""
    k=L[0][0];d=tempfile.mkdtemp(prefix='carnet-epreuve-');t0=time.time();R=lambda ok,t:[(k,c[1],ok,t) for c in L]
    try:
        copie(d,k);construire=lambda:subprocess.run([sys.executable,'dev/build.py'],cwd=d,capture_output=True,text=True,check=True)
        apres=L[0][2] in('index.html','sw.js')   # fichiers écrits par build.py : abîmés après la construction
        if apres:construire()
        for _,quoi,f,a,b,_ in L:
            p=os.path.join(d,f);s=open(p,encoding='utf-8').read() if os.path.exists(p) else ''
            if a and a not in s:return R(None,'texte à abîmer introuvable dans '+f+' : '+quoi)
            open(p,'w',encoding='utf-8').write(s.replace(a,b,1) if a else s+b)
        if not apres:construire()
        if len(L)>1 or k in OUTIL:   # l'outil lui-même, pour lire toute sa réponse (le contrôle n'en montre que le début)
            r=subprocess.run([sys.executable,'dev/tools/copie.py',sys.executable,os.path.join(d,OUTIL.get(k,'dev/tools/%s.py'%k)),*GROUPE[k]],cwd=d,capture_output=True,text=True);o=r.stdout+r.stderr
            V=[l.strip() for l in o.split('\n') if '✗' in l or 'ÉCHEC' in l or l.startswith('FAIL')];Z=[]
            for c in L:   # chaque défaut a sa propre ligne : une même ligne ne prouve pas deux défauts
                l=next((l for l in V if c[5] in l),None);Z.append((k,c[1],r.returncode==1 and bool(l),(l or 'pas vu : '+c[5])[:200]+' (%.0f s)'%(time.time()-t0)))
                if l:V.remove(l)
            return Z
        r=subprocess.run([sys.executable,'dev/tools/qualite.py',k],cwd=d,capture_output=True,text=True);o=r.stdout+r.stderr;m=re.search(r'^ ✗ %s\b.*\n\s*(.*)'%k,o,re.M)
        return [(k,L[0][1],bool(m) and r.returncode==1 and L[0][5] in m[1],(m[1] if m else o.strip()[-300:])[:260]+' (%.0f s)'%(time.time()-t0))]
    except subprocess.CalledProcessError as e:return R(None,'construction impossible : '+(e.stdout+e.stderr)[-200:])
    finally:shutil.rmtree(d,ignore_errors=True)
NOTE=os.path.join(RAC,'dev','.t16_epreuve.json');VERROU=threading.Lock()
def deja():
    try:return json.load(open(NOTE,encoding='utf-8'))
    except Exception:return {}
def cle(L):
    """l'appli, les outils et le défaut, à l'octet près (sans les notes de version, les résultats du contrôle, les autres défauts de ce fichier, ni qualite.py quand l'outil est lancé sans lui)"""
    h=hashlib.sha256(repr(L).encode())
    for f in fichiers():
        if f not in('CLAUDE.md','dev/PLAN.md','dev/qualite.json','dev/tools/epreuve.py')+('dev/tools/qualite.py',)*(L[0][0] in GROUPE):h.update(f.encode()+b'\0'+hashlib.sha256(open(os.path.join(RAC,f),'rb').read()).digest())
    return h.hexdigest()[:24]
def un(L):
    k=cle(L);Z=deja().get(k)
    if Z:return Z
    Z=essai(L)
    if all(z[2] is True for z in Z) and cle(L)==k:
        with VERROU:
            d=deja();d[k]=Z;open(NOTE+'.tmp','w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False));os.replace(NOTE+'.tmp',NOTE)
    return Z
if __name__=='__main__':
    assert all(c[5] for c in CAS),'un cas accepterait n\'importe quel refus'
    K=sys.argv[1:] or RAPIDES;L=[c for c in CAS if c[0] in K];n=0;lot=[[c] for c in L if c[0] not in GROUPE]+[[c for c in L if c[0]==k] for k in GROUPE]
    with ThreadPoolExecutor(3 if set(K)<=set(RAPIDES) else 1) as ex:
        for Z in ex.map(un,[x for x in lot if x]):
            for k,quoi,ok,det in Z:n+=ok is not True;print(' %s %-12s %s\n     %s'%('refusé ' if ok else '???    ' if ok is None else 'PASSÉ À TORT',k,quoi,det),flush=True)
    print('ÉPREUVE : %d version(s) abîmée(s), %d non refusée(s)'%(len(L),n));sys.exit(1 if n else 0)
