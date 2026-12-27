#!/usr/bin/env python3
"""Robot : touche tous les boutons de l'appli, écran par écran, feuille par feuille, et vérifie après chaque geste que rien n'est cassé.
À lancer avec python3 dev/tools/copie.py python3 dev/tools/robot.py … (copie figée et serveur le temps de la commande), ou avec un
serveur local sur le port 8768.
  robot.py                     tous les écrans (jeux « moyen » et « vide »), 6 à la fois
  robot.py stats records       seulement ces écrans
  robot.py --lang en           en plus : aucun texte français resté à l'écran (hors textes de l'utilisateur)
  robot.py --graine 12         autre ordre de touchers (même graine = mêmes touchers : une erreur trouvée se rejoue)
  robot.py --tel iphone        se fait passer pour un iPhone (nom du navigateur, et sans les fonctions absentes de Safari : iphone.py), ou --tel android
  robot.py --moteur webkit     dans WebKit, la famille de moteur de Safari (webkit.py ; sans --tailles, --contraste ni --css)
  robot.py --css ancien.html   en plus : compare le style de chaque élément avec celui d'une autre version
  robot.py --contraste 2       en plus : contraste et taille de chaque texte dans 2 thèmes tirés au sort pour chaque affichage (12 = tous)
  robot.py --tailles 1         en plus : chaque affichage mesuré sur place en 6 tailles (320 à 430 px, texte de 90 à 150 %)
  robot.py --max 30            au plus 30 touchers par écran (un échantillon) ; sans cette option, jusqu'au bout
  robot.py --noms 1            carnet aux noms les plus longs (exercices, compléments, programme, prénom) ; 2 : noms courts avec un mot long
  robot.py --photos dossier    une photo de chaque affichage différent, pour les regarder soi-même
  robot.py --partage 1         un même bouton est touché une fois pour toute l'appli, pas une fois par écran : le passage complet
Vérifié à chaque étape : deux pièges de Safari sur iPhone (champ de moins de 16 px, élément qui ne reçoit pas le toucher), chaque bouton et chaque champ a un nom pour un lecteur d'écran, aucune erreur de code (même rattrapée par l'appli : journal CARNET_ERR), rien qui dépasse en largeur ni ne sort de sa carte ou de son bouton, aucun « undefined » ou « NaN » affiché, aucun
identifiant en double, aucune requête vers l'extérieur, un texte piégé n'est jamais exécuté, aucune explication dépliée toute seule ni message caché, les séances sont toujours là, tout changement est écrit sur le téléphone tout de suite (un texte tapé : dès la fin de la frappe, sans attendre que la case soit quittée), la page affichée est à jour (la même que si on y revenait), « Annuler » remet le carnet et la saisie en cours exactement comme avant.
Chaque formulaire est aussi rempli en entier (« (tout remplir) » dans le chemin ; une date devient celle d'un jour déjà noté) puis chacun de ses boutons touché, et sa date seule changée puis enregistrée : rien de ce que la personne a noté ne doit disparaître
sans « Annuler » ni deuxième toucher de confirmation, et aucun brouillon ne doit rester quand rien n'a changé.
Chromium simulé (390 × 844) : ni Safari ni un vrai iPhone."""
import json,sys,os,re,time,random,threading,signal
from concurrent.futures import ProcessPoolExecutor,as_completed
from multiprocessing import Manager
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import jeux,lisible,iphone,i18n_static,webkit
from playwright.sync_api import sync_playwright
U=os.environ.get('CARNET','http://127.0.0.1:8768/');CH='/opt/pw-browsers/chromium'
ECRANS=['accueil','calendrier','reglages','complements','skills','stats','records','carnet','programmes','minuteurs','nutrition','mesures','nouvelle','exercices','preparation','ressources']   # les plus longs d'abord : le passage dure moins longtemps
AILLEURS=ECRANS+['progres','outils','plus','repas','graphiques','seance']   # les mêmes écrans, sous un autre nom
TEL={'iphone':'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1','android':'Mozilla/5.0 (Linux; Android 15; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36'}
PIEGE='\'"><img src=x onerror="window.__xss=1">'
AIDE=r"""
window.__rb=(()=>{
/* dans un volet fermé, un élément a une taille mais personne ne le voit : seul le titre du volet se touche */
const plie=e=>{const t=e.closest('summary');for(let d=e.closest('details:not([open])');d;d=d.parentElement&&d.parentElement.closest('details:not([open])'))if(!t||t.parentElement!==d)return true;return false};
const vis=e=>{if(e.closest('[hidden]')||plie(e))return false;const r=e.getBoundingClientRect();if(r.width<2||r.height<2)return false;const s=getComputedStyle(e);return s.visibility!=='hidden'&&s.pointerEvents!=='none'&&s.display!=='none'};
const box=()=>{const q=s=>[...document.querySelectorAll(s)].filter(vis).pop();return q('#boom.on')||q('#gsheet.open .box')||q('#s9pick')||q('#sheet.open .box')||q('#tmo')||document.body};
/* sorte d'un bouton (sig) : deux boutons de la même sorte font la même chose, le robot n'en touche que deux. Un lien se distingue par son adresse (9 pages de Réglages), un volet par son titre, un champ par son nom.
   ce que dit la valeur d'un bouton, sans les numéros : « arch:p123 » et « del:p123 » sont deux sortes, « del:p123 » et « del:p456 » une seule ; « -1 » et « 1 » sont deux sortes */
const sens=v=>{if(/^([a-z]|[a-z]{2,7}\d?)$/.test(v))return '='+v;const k=v.split(/[:|~]/).map(t=>/^[a-z]{1,12}$/.test(t)?t:/^-\d/.test(t)?'-':'').filter(Boolean).join(':');return k&&'='+k};
const sig=e=>{const at=[...e.attributes].filter(a=>a.name.startsWith('data-')).map(a=>a.name+sens(a.value)).sort().join(',');
  return e.tagName.toLowerCase()+(e.type&&e.tagName==='INPUT'?':'+e.type:'')+'.'+[...e.classList].filter(c=>c!=='on').slice(0,2).join('.')+(e.id&&!/\d{2,}/.test(e.id)?'#'+e.id:'')+(e.tagName==='A'?e.getAttribute('href'):e.tagName==='SUMMARY'?'='+e.firstChild.textContent.replace(/\d.*/s,'').trim().slice(0,24):'')+'['+at+']'};
/* formulaire entier : une sorte de geste à part ouvre les volets fermés de la feuille et remplit tous les champs (pour une date, le jour déjà noté qui contient le plus de données ; un long lien dans chaque note), puis chaque bouton du
   formulaire est touché de nouveau (sorte suivie de §) : sans elle, « Enregistrer » n'était touché que sur un formulaire tel qu'il s'ouvre.
   formulaire avec une date : un deuxième geste ne change que la date, puis enregistre (§d) : c'est ainsi qu'une mesure déplacée effaçait celles du jour d'arrivée (B-101) */
let plein=null,date=0;const champs=b=>[...(b===document.body?document.querySelector('main'):b).querySelectorAll('input,textarea,select')].filter(vis).filter(e=>!e.disabled&&!/^(file|checkbox|radio|button|submit|range|color|search)$/.test(e.type));
const list=()=>{const b=box(),L=touches();if(plein&&plein!==b)plein=null;
  if(plein)return L.filter(x=>!/^(INPUT|TEXTAREA|SELECT)$/.test(x.e.tagName)&&(b!==document.body||x.e.closest('form,details,section')&&champs(b).some(c=>x.e.closest('form,details,section').contains(c)))&&(!date||x.e.matches('#ok,[type=submit],.btn:not(.ghost)'))).map(x=>({...x,s:x.s+(date?'§d':'§')}));
  const C=champs(b);if(C.length){const n=(b===document.body?location.hash:'')+C.map(e=>e.id.replace(/\d+/g,'')||[...e.attributes].filter(a=>a.name.startsWith('data-')).map(a=>a.name).join()||e.className).filter((x,i,T)=>T.indexOf(x)===i).join(',').slice(0,160);
    L.push({s:'§remplir '+n,i:0,t:'(tout remplir)',e:null});if(C.length>1&&C.some(e=>e.type==='date'))L.push({s:'§dater '+n,i:0,t:'(changer seulement la date)',e:null})}return L};
const touches=()=>{const n={},b=box();return [...b.querySelectorAll('button,summary,select,input,textarea,a[href^="#"],[role=button],[data-x]:not(button *)')].filter(vis).filter(e=>b!==document.body||window.__tout||e.closest('main')&&!e.closest('#progSeg,#plusSeg,#nutSeg,#calSeg')).filter(e=>!e.disabled&&e.type!=='file'&&!(e.tagName==='INPUT'&&e.type==='date'&&!e.value)).map(e=>{const s=sig(e);n[s]=(n[s]||0)+1;return {s,i:n[s]-1,t:(e.getAttribute('aria-label')||e.textContent||e.placeholder||'').trim().replace(/\s+/g,' ').slice(0,40),e}})};
/* deux différences de Safari sur iPhone que Chromium ne montre pas : la page zoome quand on touche un champ de moins de 16 px ; un élément qui n'est
   ni un bouton, ni un lien, ni un champ ne reçoit pas le toucher écouté sur document, sauf s'il a cursor:pointer */
let SEL=null;const sels=()=>{if(SEL)return SEL;const L=new Set(),o=Element.prototype.closest,e=document.createElement('i');document.body.appendChild(e);Element.prototype.closest=function(s){L.add(s);return null};try{e.dispatchEvent(new MouseEvent('click',{bubbles:true}))}finally{Element.prototype.closest=o;e.remove()}return SEL=[...L]};
const nom=e=>'« '+(e.getAttribute('aria-label')||e.placeholder||e.textContent||e.id||'').trim().replace(/\s+/g,' ').slice(0,40)+' » .'+(e.className.baseVal??e.className);
const iph=()=>{const b=box(),o=[];b.querySelectorAll('input,select,textarea').forEach(e=>{if(!vis(e)||/^(checkbox|radio|range|file|color|button|submit)$/.test(e.type))return;const f=parseFloat(getComputedStyle(e).fontSize);if(f<15.95)o.push('iPhone : champ de '+f.toFixed(1)+' px (moins de 16 : la page zoome) '+nom(e))});
  sels().forEach(s=>b.querySelectorAll(s).forEach(e=>{if(vis(e)&&!e.closest('a[href],button,input,select,textarea,label,summary')&&getComputedStyle(e).cursor!=='pointer')o.push('iPhone : toucher ignoré par Safari (ni bouton ni cursor:pointer) '+nom(e))}));return [...new Set(o)]};
/* lecteur d'écran (VoiceOver, TalkBack) : un bouton fait d'un seul dessin, sans aria-label, s'annonce « bouton » ; une case sans étiquette ni exemple s'annonce « champ de texte » */
const muet=()=>{const o=new Set();box().querySelectorAll('button,a[href],[role=button],summary,input:not([type=hidden]),select,textarea').forEach(e=>{if(!vis(e)||e.closest('[aria-hidden=true]'))return;const ch=/^(INPUT|SELECT|TEXTAREA)$/.test(e.tagName),
  t=[e.getAttribute('aria-label'),...(e.getAttribute('aria-labelledby')||'').split(' ').map(i=>i&&(document.getElementById(i)||{}).textContent),...(ch?[...(e.labels||[])].map(l=>l.textContent):[e.innerText,...[...e.querySelectorAll('[aria-label],svg title')].map(x=>x.getAttribute('aria-label')||x.textContent)]),e.placeholder,e.title,/^(button|submit)$/.test(e.type)&&ch?e.value:''].join(' ');
  if(!/[\p{L}\p{N}]/u.test(t))o.add('sans nom pour un lecteur d\'écran : '+e.tagName.toLowerCase()+(e.id?'#'+e.id.replace(/\d+/g,''):'')+'.'+(e.className.baseVal??e.className)+' '+[...e.attributes].filter(x=>x.name.startsWith('data-')).map(x=>x.name).join())});return [...o]};
/* déplacements voulus : un jour de nutrition s'ouvre en haut de la page ; l'exercice déplacé dans un programme reste sous le doigt ; une fiche à laquelle il manque le nom montre ce champ ; « Voir l'analyse » ouvre une autre feuille au même titre ; un autre onglet de Compléments s'ouvre en haut */
const VOULU=[/data-ple=(up|dn)|data-pfmv/,/data-(spf|lba|pla)=save/,/data-lbstats/,/=day(,|\])/,/data-spt=/];
const fixe=e=>{for(let p=e;p&&p!==document.body;p=p.parentElement)if(/fixed|sticky/.test(getComputedStyle(p).position)&&!p.matches('.box,.sheet,#sheet,#gsheet'))return true;return false};
const find=(s,i)=>{const L=list().filter(x=>x.s===s);return L[i]||null};
return {
 vis,box,
 list:()=>list().map(({s,i,t,e})=>({s,i,t,n:!!e&&!e.closest('main,.sheet,#sheet,#gsheet')||!!(e&&e.closest('#progSeg,#plusSeg,#nutSeg,#calSeg'))})), /* n : navigation, mène à un autre écran */
 act(s,i,piege){this.quitte();const x=find(s,i);if(!x)return 0;const e=x.e;if(!e){this.q0=null;this.g0=s;this.r0=null;this.v0=null;this.sur=false;return this.remplir(piege,s.startsWith('§dater'))}e.scrollIntoView({block:'center'});this.q0=this.ou();this.g0=s;this.i0=i;this.r0=fixe(e)?null:e.getBoundingClientRect().top;const v=e.closest('details[open]>:not(summary)');this.v0=v&&v.parentElement.querySelector('summary');this.w0=this.v0&&this.v0.getBoundingClientRect().top;this.sur=!!e.dataset.sure;
   if(e.tagName==='SELECT'){/* la valeur la plus longue : c'est elle qui risque d'être coupée (le formulaire entier prend la dernière) */e.selectedIndex=[...e.options].map((o,i)=>[i===e.selectedIndex?-1:o.textContent.trim().length,i]).sort((a,b)=>b[0]-a[0])[0][1];for(const k of ['input','change'])e.dispatchEvent(new Event(k,{bubbles:true}));return 1}
   if(e.tagName==='TEXTAREA'||e.tagName==='INPUT'&&!/^(checkbox|radio|button|submit)$/.test(e.type)){e.focus();
     if(e.type==='range')e.value=e.max;else if(e.type==='number'||/decimal|numeric/.test(e.inputMode||''))e.value='12';else if(e.type==='date'||e.type==='time'||e.type==='month'||e.type==='color'){}else e.value=piege;
     e.dispatchEvent(new Event('input',{bubbles:true}));if(/^(range|date|time|month|color)$/.test(e.type)){e.dispatchEvent(new Event('change',{bubbles:true}));e.blur()}else this.tape=e;return 1}
   e.click();return 1},
 /* un texte tapé reste en cours de frappe (« input » sans « change ») : le téléphone peut être verrouillé, l'appli fermée. La case est quittée après les contrôles, ou au toucher suivant */
  quitte(){const e=this.tape;this.tape=null;if(!e||!e.isConnected)return;e.dispatchEvent(new Event('change',{bubbles:true}));e.blur()},
  remplir(p,dat){const b=box(),S=__t9.S,J={};if(!dat&&b!==document.body)for(let i=0;i<8;i++){const d=[...b.querySelectorAll('details:not([open])')].find(d=>!d.__ro&&vis(d.firstElementChild)&&d.querySelector('input,textarea,select'));if(!d)break;d.__ro=1;d.firstElementChild.click()} /* les volets fermés d'une feuille aussi (description, plus d'options) */
   [...S.bw,...Object.values(S.meas||{}).flatMap(L=>Array.isArray(L)?L:[])].forEach(x=>{J[x.d]=(J[x.d]||0)+1});S.sessions.forEach(s=>{J[s.date]=(J[s.date]||0)+1});const D=Object.keys(J).sort((a,b)=>J[b]-J[a]||(a<b?1:-1));
   for(let i=0;i<80;i++){const e=champs(b)[i];if(!e)break;const v=e.value,mn=parseFloat(e.min),mx=parseFloat(e.max);if(dat&&e.type!=='date')continue; /* relu à chaque champ : la feuille peut être redessinée en route */
     if(e.tagName==='SELECT')e.selectedIndex=e.options.length-1;
     else if(e.type==='date'){const d=D.find(d=>d!==v&&(!e.max||d<=e.max)&&(!e.min||d>=e.min))||e.min||e.max;if(!d)continue;e.value=d}
     else if(e.type==='time')e.value='07:35';else if(e.type==='month')continue;
     else if(e.type==='number'||/decimal|numeric/.test(e.inputMode||'')){const x=parseFloat(v.replace(',','.')),y=x>0?x+1:mn>=0&&mx>mn?Math.ceil(mn+(mx-mn)*.2):12;e.value=String(mx&&y>mx?mx:y)}
     else{const q=e.tagName==='TEXTAREA'?p+' https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=PLx0sYbCqOb8TBPRdmBHs':p; /* une note contient souvent un long lien */e.value=e.maxLength>0?q.slice(0,e.maxLength):q}
     for(const k of ['input','change'])e.dispatchEvent(new Event(k,{bubbles:true}))}
   if(typeof plRead==='function')plRead(); /* l'éditeur de programme ne lit ses champs qu'au toucher : sans cela, « Annuler » serait comparé à une saisie pas encore lue */
   plein=b;date=dat;return 1},
 /* ce que la personne a noté, une ligne par donnée ; une ligne disparue sans « Annuler » ni deuxième toucher de confirmation est une perte silencieuse */
 lignes(v){const A=x=>Array.isArray(x)?x.filter(Boolean):[],O=x=>x&&typeof x==='object'&&!Array.isArray(x)?x:{},o=[],n={},m=k=>{n[k]=(n[k]||0)+1;o.push(k+(n[k]>1?' ×'+n[k]:''))},t=x=>String(x||'').trim();
   A(v.sessions).forEach(s=>m('séance '+s.id));A(v.bw).forEach(x=>m('poids du '+x.d));for(const k in O(v.meas))A(v.meas[k]).forEach(x=>m('mesure '+k+' du '+x.d));
   A(v.recs).forEach(r=>m('record '+r.name));A(v.goals).forEach(g=>m('objectif '+g.ex));A(v.carnet).forEach(c=>{if(t(c.t)+t(c.b))m('note '+c.id)});for(const k in O(v.notes))if(t(v.notes[k]))m('consigne '+k);
   const N=O(v.nut),P=O(v.plan);for(const d in O(N.days))for(const s in O(N.days[d]))A(N.days[d][s]).forEach(x=>m('aliment du '+d));['pins','meals','my'].forEach(k=>A(N[k]).forEach(()=>m('nutrition '+k)));
   A(O(v.supp).list).forEach(x=>m('complément '+x.id));A(P.progs).forEach(p=>m('programme '+p.id));A(P.it).forEach(i=>{if(i.sid)m('séance prévue faite '+i.id)});for(const d in O(v.recov))m('récupération du '+d);
   A(v.chals).forEach(c=>m('défi '+c.id));A(v.links).forEach(l=>m('lien '+l.id));A(v.presets).forEach(p=>m('pyramide '+p.id));A(v.exg).forEach(g=>A(g[1]).forEach(()=>m('exercice de la liste')));for(const k in O(v.tests))for(const x in O(v.tests[k]))m('test max '+k+' '+x);return o},
 perte(){if(this.un||this.bouton()||this.sur)return [];const v0=this.lignes(JSON.parse(this.a0)),v1=this.lignes(JSON.parse(JSON.stringify(packData()))),A=new Set(v0),B=new Set(v1),k=x=>x.replace(/\d{4}-\d\d(-\d\d)?/g,'(date)').replace(/ ×\d+$/,''),G=v1.filter(x=>!A.has(x)).map(k); /* G : déplacée à une autre date, pas perdue */
   return v0.filter(x=>!B.has(x)).map(k).filter(x=>{const i=G.indexOf(x);if(i<0)return true;G.splice(i,1);return false}).slice(0,3).map(x=>'donnée disparue sans « Annuler » : '+x)},
 /* l'écran ne saute pas quand on touche un bouton : même page (ou même feuille), même titre, et pourtant l'affichage est ailleurs. Page devenue plus courte : normal */
 ou(){const b=box(),p=b===document.body,s=p?document.scrollingElement:b;return {b,h:location.hash,t:p?'':(b.querySelector('h3,h2')||{}).textContent,y:s.scrollTop,m:s.scrollHeight-s.clientHeight}},
 saut(){const a=this.q0,z=this.ou();if(a&&z.y>1&&(z.b.id==='gbox'?(a.b!==z.b||a.t!==z.t)&&!a.b.matches('#boom,#tmo'):z.b.id==='s9pick'?a.b!==z.b:z.b.matches('#sheet .box')&&a.b===document.body)&&!/data-gl|#undo/.test(this.g0))return ['feuille ouverte au milieu, '+Math.round(z.y)+' px sous son titre ('+this.g0+')']; /* sauf le glossaire, ouvert exprès sur un mot, et « Reprendre », qui rouvre la fiche telle quelle ; revenir à une feuille restée dessous n'est pas l'ouvrir */
   if(!a||a.b!==z.b||a.h!==z.h||a.t!==z.t)return [];const x=this.r0==null?null:find(this.g0,this.i0);if(x&&x.e&&Math.abs(x.e.getBoundingClientRect().top-this.r0)<=60)return []; /* le bouton touché n'a pas bougé sous le doigt : la page a suivi une liste qui grandit au-dessus */if(this.v0&&this.v0.isConnected&&Math.abs(this.v0.getBoundingClientRect().top-this.w0)<=60)return []; /* pareil quand le bouton était dans un volet qui se referme après l'ajout : c'est le titre du volet qui ne doit pas bouger */const d=Math.round(z.y-a.y);
   /* voulu aussi : le geste met le curseur dans un champ qui était caché, et la page va le chercher (« Noter décembre » sur un petit écran). Un champ déjà visible, ou qui avait déjà le curseur, n'excuse rien */
   const f=document.activeElement,c=this.c0||{};if(f&&/^(INPUT|TEXTAREA)$/.test(f.tagName)&&f!==c&&!(f.id&&f.id===c.id)){const k=f.getBoundingClientRect(),q=z.b===document.body?[60,innerHeight-60]:[z.b.getBoundingClientRect().top,z.b.getBoundingClientRect().bottom];if(k.top+d<q[0]||k.bottom+d>q[1])return []}
   return (d>60||d<-60&&z.y<z.m-2)&&!VOULU.some(r=>r.test(this.g0))?['l\'écran saute de '+d+' px au toucher ('+this.g0+')']:[]},
 etat(){const b=box(),de=document.documentElement,p=[];
   if(Math.max(innerWidth,de.scrollWidth)>screen.width+1){/* innerWidth s'agrandit avec la page (Chrome Android) : seule la largeur de l'écran est sûre */const l=[...document.querySelectorAll('main *')].filter(vis).filter(e=>e.getBoundingClientRect().right>screen.width+1).pop();p.push('page plus large que l\'écran ('+Math.max(innerWidth,de.scrollWidth)+' px pour '+screen.width+') '+(l?l.tagName+'.'+l.className:''))}
   if(b!==document.body&&b.scrollWidth>b.clientWidth+1&&getComputedStyle(b).overflowX!=='hidden'){const l=[...b.querySelectorAll('*')].filter(vis).filter(e=>e.getBoundingClientRect().right>b.getBoundingClientRect().right+1).pop();p.push('feuille trop large ('+b.scrollWidth+'>'+b.clientWidth+') '+(l?l.tagName+'.'+(l.className.baseVal??l.className):''))}
   const w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(/\b(undefined|NaN|null|Infinity)\b|\[object /.test(n.data)&&n.parentElement&&!/^(SCRIPT|STYLE)$/.test(n.parentElement.tagName)&&vis(n.parentElement)){p.push('texte « '+n.data.trim().slice(0,60)+' »');break}}
   const nb=document.querySelector('nav');if(nb&&vis(nb)&&Math.abs(nb.getBoundingClientRect().bottom-innerHeight)>1||visualViewport.offsetTop>1)p.push('barre du bas décalée');
   const ids={};document.querySelectorAll('[id]').forEach(e=>{if(e.closest('#splash'))return;if(ids[e.id])ids[e.id]++;else ids[e.id]=1});const du=Object.keys(ids).filter(k=>ids[k]>1);if(du.length)p.push('identifiant en double : '+du.slice(0,3).join(', '));
   /* une carte redessinée doit ranger de nouveau ses longues explications derrière leur « i » (helpify) : sinon elles se déplient toutes seules et poussent les boutons */
   document.querySelectorAll('main section.panel p.findsub:not([id]):not([data-h]),main section.panel p.note:not([id]):not([data-h])').forEach(e=>{const t=e.textContent.trim();if(t.length>=56&&vis(e)&&!e.closest('#sheet,#gsheet,.onb,.hbx')&&e.closest('section').querySelector('h2,h3'))p.push('explication dépliée toute seule : « '+t.slice(0,50)+'… »')});
   /* à l'inverse, un message seul dans sa zone (consigne, résultat) ne se range pas : la zone paraîtrait vide. « Mes objectifs » sans objectif : son bouton suffit */
   document.querySelectorAll('main section.panel p.hlp:not(.open)').forEach(e=>{const z=e.parentElement;if(z.matches('section,.panel,#goalList')||z.closest('details:not([open]),[hidden]')||!vis(z.closest('section'))||[...z.childNodes].some(n=>n!==e&&(n.nodeType===3?n.data.trim():n.nodeType===1&&vis(n))))return;p.push('message caché, sa zone paraît vide : « '+e.textContent.trim().slice(0,50)+'… »')});
   if(window.__xss)p.push('TEXTE PIÉGÉ EXÉCUTÉ');else if(document.querySelector('img[src="x"]'))p.push('TEXTE PIÉGÉ INSÉRÉ DANS LA PAGE');
   for(const m of (window.CARNET_ERR||[]).splice(0))p.push('erreur rattrapée : '+m.slice(0,200));
   try{const d=JSON.parse(localStorage.getItem('carnet-seances')||'{}');if(!Array.isArray(d.sessions))p.push('données illisibles')}catch(e){p.push('données illisibles')}
   return p.concat(iph(),muet())},
 /* appli en anglais : textes affichés qui contiennent encore des mots français (sauf ce que la personne a écrit) */
 fr(){const R=/(^|[^\p{L}])(le|la|les|des|du|de|une|un|et|ou|où|avec|sans|dans|ton|ta|tes|mes|cette|ces|cet|ce|mois|semaines?|séances?|depuis|avant|après|jours?|séries?|aucune?|est|sont|au|aux|tout|toutes|tous|noter|ajouter|voir|répétitions?|hier|aujourd|rien|pas|pour|sur|une)(?![\p{L}])|[a-z][éèêàçùœ]|[éèêàçùœ][a-z]/iu,V=new Set(),lire=(x,V)=>{if(typeof x==='string'){if(x.length>3&&!__dico.has(x))V.add(x)}else if(x&&typeof x==='object')for(const k in x){if(k.length>3&&!__dico.has(k)&&/[^a-z0-9]/i.test(k))V.add(k);lire(x[k],V)}};lire(__t9.S,V);((__t9.S.plan||{}).it||[]).forEach(i=>i.sn&&i.sn.n&&V.add(i.sn.n)); /* nom de séance écrit par la personne : lu tel quel dans le calendrier */const mots=V=>[...V].sort((a,b)=>b.length-a.length).map(v=>new RegExp('(?<![\\p{L}\\d])'+v.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'(?![\\p{L}\\d])','gu')),L=mots(V),o=[],ok=(t,L)=>{t=t.trim();if(/^Français(, English)?$/.test(t))return;let k=t;for(const v of L)k=k.replace(v,' ');if(k.trim().length<3||!R.test(k)&&!(k.toLowerCase().match(/\p{L}{2,}/gu)||[]).some(w=>__frv.has(w)))return;o.push(t.slice(0,160))};
   /* texte marqué « écrit par la personne » (.notr) ou déjà rempli dans une case : pareil, sauf ce qu'elle a vraiment écrit (noms et notes des données de départ). L'appli y laissait « Séance A », « 100 tractions en une séance » */
   if(!this.P){const P=new Set(),D=JSON.parse(this.s0),noms=x=>{if(x&&typeof x==='object')for(const k in x)if(typeof x[k]==='string'){if(/^(n|ds|no|d|b|t|rn|un|pr|name|note)$/.test(k)&&x[k].length>3)P.add(x[k])}else noms(x[k])};lire(D,P);noms(D);this.P=mots(P)}
   const w=document.createTreeWalker(box(),NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement;if(e&&!e.closest('script,style,textarea,.snote')&&vis(e))ok(n.data,e.closest('.notr')?this.P:L)}
   box().querySelectorAll('input:not([type]),input[type=text],input[type=search],textarea').forEach(e=>{if(vis(e)&&e.value.length>3&&!e.value.includes('<img')&&!/^(\{"|CARNET6)/.test(e.value))ok(e.value,this.P)}); /* code de transfert : les données telles quelles */
   box().querySelectorAll('[aria-label],[placeholder],[title]').forEach(e=>{if(!e.closest('.notr')&&vis(e))['aria-label','placeholder','title'].forEach(a=>{if(e.hasAttribute(a))ok(e.getAttribute(a),L)})});return [...new Set(o)]},
 /* retour à l'écran de départ sans recharger : seulement si l'affichage ET les données sont exactement comme au départ */
 /* différences entre deux états du carnet, champ par champ. Écartés, rien n'est perdu : dernier onglet ouvert et jour affiché (écrits au prochain changement),
    introduction revue (l'ancien réglage est gardé exprès), début de palier (recalculé), heure d'écriture et identifiants d'exercices (complétés par save) */
 ecart(a,b,quoi){const O=x=>x&&typeof x==='object',vide=x=>x===undefined||x===null||x===''||x===0||x===false||O(x)&&!Object.keys(x).length,t=x=>x===undefined?'(rien)':JSON.stringify(x).slice(0,70),o=[];
   (function d(x,y,p){if(/^(upd|exid|xtab|ptab|ntab|onb|supp\.cd|tmc\.pyR\.\d+\.a)$|\.(u|up)$/.test(p))return;if(O(x)&&O(y)&&Array.isArray(x)===Array.isArray(y)){new Set([...Object.keys(x),...Object.keys(y)]).forEach(k=>d(x[k],y[k],p+(p?'.':'')+k));return}
     if(JSON.stringify(x)!==JSON.stringify(y)&&!(vide(x)&&vide(y)))o.push(quoi+p.replace(/\d{4}-\d\d(-\d\d)?/g,'(date)')+' : '+t(x)+' → '+t(y))})(a,b,'');return o},
 lu(){try{return JSON.parse(localStorage.getItem('carnet-seances')||'{}')}catch(e){return {}}},
 ecrit(){return this.ecart(this.lu(),JSON.parse(JSON.stringify(packData())),'pas enregistré : ').concat(this.brouillon())},   /* tout changement est écrit tout de suite */
 /* brouillons : la séance ou le programme à l'écran est écrit, ou le sera à la fin de la frappe ; sinon il serait perdu si l'appli était fermée */
 brouillon(){const n=x=>JSON.parse(JSON.stringify(x||{},(k,v)=>/^(s9|_)|^(pick|drafted)$/.test(k)?undefined:v)),lis=k=>{try{return JSON.parse(localStorage.getItem(k)||'null')||{}}catch(e){return {}}},f=__t9.form,p=__t9.plEd,o=[];if(typeof s9DraftNow!=='function')return o;
   if(f&&!s9DraftNow._t&&(f.ex.length||String(f.note||'').trim()))o.push(...this.ecart(n(lis('carnet-draft9').f),n(f),'brouillon de séance pas à jour : '));
   if(p&&!plDrNow._t&&document.getElementById('plN')&&document.getElementById('gsheet').classList.contains('open')){if(plChanged(p))o.push(...this.ecart(n(lis('carnet-pldraft9').p),n(p),'brouillon de programme pas à jour : '));else if(localStorage.getItem('carnet-pldraft9'))o.push('brouillon de programme pas à jour : gardé alors que rien n\'a changé')}
   if(f&&!s9DraftNow._t&&!f.ex.length&&!String(f.note||'').trim()&&localStorage.getItem('carnet-draft9'))o.push('brouillon de séance pas à jour : gardé alors que la saisie est vide');return o},
 avant(){this.c0=document.activeElement;const s=document.getElementById('snack');if(s){s.hidden=true;this.garde(s)}this.un=0;this.a0=JSON.stringify(packData());this.r1=this.don();this.f0=this.saisie()},   /* le bandeau d'un geste précédent est retiré : le suivant est bien né du dernier geste */
 bouton(){return [...document.querySelectorAll('.snack button')].filter(vis).find(e=>/^(Annuler|Undo)$/.test(e.textContent.trim()))},
 /* un « Annuler » affiché reste à l'écran : mesurer l'affichage prend plus de temps que les 4 s du bandeau, et la vérification était sautée sans le dire */
 garde(s){if(s._ob)return;s._ob=new MutationObserver(()=>{if(!s.hidden&&!s.classList.contains('off')&&this.bouton()){this.un=1;clearTimeout(s._t)}});s._ob.observe(s,{attributes:true,childList:true,subtree:true})},
 annule(){const e=this.bouton(),t=e&&document.getElementById('snackT').textContent;if(e)e.click();return e?t.replace(/\d+/g,'9')||'?':this.un?-1:0},   /* le message annulé ; -1 : affiché après le geste, puis disparu */
 /* saisies en cours (séance, programme) : tout, sauf ce qui ne décrit que l'affichage (carte ouverte, menu, panneau) */
 saisie(){return JSON.stringify([__t9.form,__t9.plEd],(k,v)=>/^(s9|_)|^(pick|drafted)$/.test(k)?undefined:v)},
 remis(){const a=JSON.parse(this.a0),b=this.lu();[a,b].forEach(x=>{if(x.supp)delete x.supp.nt});   /* sans « nt » : à l'heure d'un rappel (19:30 dans le carnet d'essai), l'appli note qu'elle l'a montré ; ce n'est pas le geste */
  return this.ecart(a,b,'« Annuler » ne remet pas tout : ').concat(this.ecart(JSON.parse(this.f0),JSON.parse(this.saisie()),'« Annuler » ne remet pas la saisie : ')).concat(this.brouillon())},   /* « Annuler » remet le carnet exactement comme avant le geste */
 base(){SP();PLN();__t9.save();this.h0=this.hash();this.s0=JSON.stringify(__t9.S)},
 /* la page montre-t-elle déjà ce qu'elle montrerait en y revenant ? Regardé tout de suite si aucune feuille n'est ouverte, puis (fin) la feuille fermée, « Annuler » touché : une note corrigée dans une feuille restait
   l'ancienne dans la liste (B-103). La phrase d'accueil est tirée au sort : laissée de côté ; un chiffre qui défile compte pour sa valeur finale */
 don(){return JSON.stringify(packData(),(k,v)=>k==='nt'?undefined:v)},   /* sans « nt » : les rappels déjà montrés aujourd'hui, notés par l'appli une seconde après l'ouverture */
 textes(sauf){const o=[],V=new Set();document.querySelectorAll('main>*').forEach(s=>{if(s.hidden||!s.offsetWidth)return;const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement,c=e.closest('[data-n]'),t=c?V.has(c)?'':c.dataset.n:n.data.trim().replace(/\s+/g,' ');if(c)V.add(c);if(t&&!plie(e)&&!e.closest('script,style,.hmsg'+(sauf?','+sauf:'')))o.push(t)}});return o},
 /* un volet ouvert à la main se referme quand la page est redessinée de zéro : ce n'est pas un retard, il est remis comme il était avant de comparer */
 volets(O){const n={},L=[...document.querySelectorAll('main details')].map(d=>{const k=[(d.closest('section')||{}).id,d.id,(d.querySelector('summary')||d).textContent.trim()].join('|');n[k]=(n[k]||0)+1;return [k+'#'+n[k],d]});if(!O)return Object.fromEntries(L.map(([k,d])=>[k,d.open]));const c=L.filter(([k,d])=>k in O&&d.open!==O[k]);c.forEach(([k,d])=>{d.open=O[k]});return c.length},
 async perime(fin,un){const g=document.getElementById('gsheet'),D=this.don(),P=t=>new Promise(r=>setTimeout(r,t));if(D===this.r1&&!un||__t9.S.lang!==document.documentElement.lang)return []; /* langue choisie à l'instant : l'appli se recharge toute seule 0,7 s après */if(fin&&g&&g.classList.contains('open')){g.click();await P(40)}if(box()!==document.body)return [];this.r1=D;
   /* la sauvegarde automatique (5 s après un changement) met son bloc à jour toute seule, sa ligne puis son historique : finie pendant la comparaison ou juste avant, ce bloc est laissé de côté (deux fausses alertes le 2026-12-27) ; il est comparé tout le reste du temps */
   const t0=Date.now(),A0=[this.textes(),this.textes('#bk7')],O=this.volets();route();await P(160);if(this.volets(O))await P(80);const sv=+localStorage.getItem('carnet-bkt')>t0-2000?1:0,A=A0[sv],B=this.textes(sv?'#bk7':'');
   const m=(x,y)=>{const c={};y.forEach(t=>c[t]=(c[t]||0)+1);return x.filter(t=>!(c[t]>0&&c[t]--))},a=m(A,B),b=m(B,A),k=L=>'« '+L.slice(0,4).map(t=>t.slice(0,60)).join(' | ')+' »';return a.length||b.length?['page pas à jour : affiche '+k(a)+' au lieu de '+k(b)]:[]},
 async retour(){plein=null;const g=document.getElementById('gsheet');if(g&&g.classList.contains('open')){g.querySelector('.box').scrollTop=1e6;/* lue jusqu'en bas : la suivante doit quand même s'ouvrir en haut */g.click();await new Promise(r=>setTimeout(r,40))}window.__xss=0;scrollTo(0,0);return this.hash()===this.h0&&JSON.stringify(__t9.S)===this.s0&&!document.querySelector('.snack:not([hidden]),#toast.on')},
 hash(){const b=box();return (b.id||'page')+(plein===b?'§':'')+'|'+location.hash+'|'+list().map(x=>x.s).join()},
 css(old){const P=['display','position','width','height','top','left','right','bottom','margin','padding','color','backgroundColor','backgroundImage','border','borderRadius','boxShadow','font','letterSpacing','textAlign','textTransform','textDecorationLine','textOverflow','whiteSpace','overflow','flex','flexDirection','flexWrap','alignItems','alignSelf','justifyContent','justifySelf','gridTemplateColumns','gridTemplateRows','gridColumn','gridAutoFlow','gap','zIndex','fill','stroke','strokeWidth','strokeDasharray','listStyle','cursor','pointerEvents','visibility','touchAction','verticalAlign','content','filter','clipPath','aspectRatio','minHeight','maxHeight','minWidth','maxWidth','order','outline','textShadow','wordBreak','overflowWrap','transform','opacity'];
   const Q=['animationName','animationDuration','transitionProperty'];const E=[...document.querySelectorAll('body,body *')].filter(e=>!/^(SCRIPT|STYLE|DEFS|STOP)$/i.test(e.tagName)&&e.getClientRects().length);
   const st=document.querySelectorAll('style'),gel=document.createElement('style');gel.textContent='*,*::before,*::after{animation:none!important;transition:none!important}';document.head.appendChild(gel);
   const lit=()=>E.map(e=>['','::before','::after'].map(p=>{const c=getComputedStyle(e,p||undefined);return p&&c.content==='none'?'':P.map(k=>c[k]).join('\u0001')})),li2=()=>E.map(e=>{const c=getComputedStyle(e);return Q.map(k=>c[k]).join('\u0001')});
   const cur=st[0].textContent,A=lit();gel.disabled=true;const A2=li2();st[0].textContent=old;const B2=li2();gel.disabled=false;const B=lit();st[0].textContent=cur;gel.remove();
   const out=[];E.forEach((e,i)=>{if(A2[i]!==B2[i])out.push(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+'.'+(e.className.baseVal??e.className)+' : animation '+B2[i].replace(/\u0001/g,' ')+' → '+A2[i].replace(/\u0001/g,' '));for(let k=0;k<3;k++)if(A[i][k]!==B[i][k]){const a=A[i][k].split('\u0001'),b=B[i][k].split('\u0001'),d=P.map((p,j)=>a[j]!==b[j]?p+' '+(b[j]||'∅').slice(0,60)+' → '+(a[j]||'∅').slice(0,60):'').filter(Boolean);out.push(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+'.'+(e.className.baseVal??e.className)+['','::before','::after'][k]+' : '+d.slice(0,3).join(' ; '));break}});
   return out}
}})();
"""
def graine(jeu,**k):
    d=jeux.donnees(jeu);n=k.pop('noms',0);d=lisible.longs(d,lisible.MOTS if n==2 else lisible.NOMS) if n else d;d.update(k)
    return "try{localStorage.clear();sessionStorage.clear();localStorage.setItem('carnet-seances',%s);localStorage.setItem('carnet-info','x');localStorage.setItem('carnet-inst','1');localStorage.setItem('carnet-bkn',String(Date.now()))}catch(e){}window.__noSum9=1;window.print=()=>{};window.open=()=>null;navigator.share=async()=>{};window.confirm=()=>true;"%json.dumps(json.dumps(d))
def contrastes(g,m,n,H):
    """contraste de ce qui est affiché, dans n thèmes : le thème change sur place, sans toucher au reste"""
    out=[];av=g.evaluate('__t9.S.th');haut=g.evaluate("()=>{const e=document.querySelector('#gsheet.open .box,#sheet.open .box');return e?e.scrollTop:null}")
    for th in (H or random).sample(lisible.THEMES,min(n,12)):
        g.evaluate("t=>{__t9.S.th=t;applyAcc();const e=document.querySelector('#gsheet.open .box,#sheet.open .box');if(e)e.scrollTop=0}",th)
        for v,mini,fs,t,cl,nav,col,al in lisible.mesure(g,m,1 if haut is None else 6):
            if v<mini-.05:out.append(((t[:30],cl[:30]),v,mini,th))
            if fs<10.95 and nav!='pin':out.append((('petit texte : '+t[:30],cl[:30]),fs,11,th))
    g.evaluate("([t,h])=>{__t9.S.th=t;applyAcc();const e=document.querySelector('#gsheet.open .box,#sheet.open .box');if(e&&h!==null)e.scrollTop=h}",[av,haut]);return out
IMAGES='()=>new Promise(r=>{let n=4;const f=()=>--n?requestAnimationFrame(f):r();requestAnimationFrame(f)})'   # quatre images affichées : les calculs faits à l'image suivante sont finis
TAILLES=[(320,568,1),(320,568,1.25),(360,640,1.12),(375,667,1),(375,667,1.5),(430,932,.9)]
def tailles(g,w,h):
    """le même écran, sur place, en d'autres largeurs et tailles de texte : rien ne doit sortir ni se couper"""
    out=[];av=g.evaluate('__t9.S.fsz');haut=g.evaluate("()=>{const e=document.querySelector('#gsheet.open .box,#sheet.open .box');return e?e.scrollTop:null}")
    for W,Z,f in TAILLES:
        g.set_viewport_size({'width':W,'height':Z});g.evaluate("f=>{__t9.S.fsz=f;applyAcc();dispatchEvent(new Event('resize'))}",f);g.evaluate(IMAGES)   # l'appli recalcule (titre, graphiques) au changement de taille
        out+=[('%d px, texte %d %% : '%(W,f*100))+m for m in g.evaluate('__li.large()')+g.evaluate('__li.serre()')+g.evaluate('__li.atteint()') if not m.startswith('choix actif coupé')]   # rangée pas redessinée quand la taille change sur place : cas qu'un téléphone n'a jamais ; vérifié à la taille de départ et par lisible.py
    g.set_viewport_size({'width':w,'height':h});g.evaluate("([f,t])=>{__t9.S.fsz=f;applyAcc();dispatchEvent(new Event('resize'));const e=document.querySelector('#gsheet.open .box,#sheet.open .box');if(e&&t!==null)e.scrollTop=t}",[av,haut]);g.evaluate(IMAGES);return out
class Garde:
    """page figée (vu une fois : changement de taille jamais confirmé par le Chromium simulé, page au repos) : après 90 s sans réponse, son navigateur est arrêté.
    Le geste est rejoué dans un navigateur neuf ; figée deux fois au même endroit, c'est un vrai problème de l'appli"""
    def __init__(self,s=90):self.s=s;self.coupe=False;self.t=None
    def debut(self):self.coupe=False;self.t=threading.Timer(self.s,self.arret);self.t.daemon=True;self.t.start()
    def fin(self):self.t.cancel()
    def arret(self):
        self.coupe=True;F={}
        for d in filter(str.isdigit,os.listdir('/proc')):
            try:F.setdefault(int(open('/proc/%s/stat'%d).read().rsplit(')',1)[1].split()[1]),[]).append(int(d))
            except OSError:pass
        L=[os.getpid()]
        for x in L:L+=F.get(x,[])
        for x in L[1:]:
            try:
                if b'--type=' not in open('/proc/%d/cmdline'%x,'rb').read() and 'chrom' in os.readlink('/proc/%d/exe'%x):os.kill(x,signal.SIGKILL)
            except OSError:pass
def parcours(arg):
    """un écran : explore en largeur (chemin de touchers), au plus 2 éléments semblables, 4 touchers d'affilée"""
    ecran,jeu,opt=arg;t0=time.time();pb=[];vus={};etapes=0;etats=set();ext=set();diff={};fr={};ct={};old=opt.get('css');nmax=opt.get('max',900);H=random.Random('%s %s %s'%(opt['graine'],ecran,jeu)) if opt.get('graine') else None
    VU=opt.get('_vu');prises=set();sortes=set();dep='accueil' if ecran=='nouvelle' else ecran   # VU : sortes de boutons déjà prises, tous écrans réunis (--partage)
    er=[];garde=Garde();fige=set();annules={}
    def neuf(p):
        """un navigateur neuf : la page de l'appli, et une page à part pour mesurer les couleurs"""
        b=p.chromium.launch(executable_path=CH)
        c=b.new_context(viewport={'width':opt.get('w',390),'height':opt.get('h',844)},is_mobile=True,has_touch=True,locale='en-GB' if opt.get('lang')=='en' else 'fr-BE',reduced_motion='reduce',service_workers='block',timezone_id='Europe/Brussels',**({'user_agent':TEL[opt['tel']]} if opt.get('tel') else {}))
        if opt.get('tel')=='iphone':c.add_init_script(iphone.SANS)   # sans ce que Safari n'a pas
        if opt.get('lang')=='en':D=i18n_static.load_dict();c.add_init_script('window.__dico=new Set(%s);window.__frv=new Set(%s);'%(json.dumps(list(D)),json.dumps(sorted(i18n_static.seuls_fr(D)))))
        c.add_init_script(graine(jeu,**{k:v for k,v in opt.items() if k in('th','lang','fsz','dens','noms')},**({'splash':'off'} if opt.get('photos') else {}))+('window.__tout=1;' if ecran=='accueil' else ''));c.add_init_script(AIDE.replace('window.__rb=','addEventListener("DOMContentLoaded",()=>{window.__rb=',1).rstrip().rstrip(';')+'});'+'addEventListener("DOMContentLoaded",()=>{'+lisible.JS+'});')
        def reseau(r):
            u=r.request.url
            if u.startswith(U) or u.startswith(('data:','blob:')):r.continue_()
            else:ext.add(u.split('?')[0]);r.abort()
        c.route(re.compile('^(?!'+re.escape(U)+'|data:|blob:|about:)'),reseau)
        g=c.new_page();g.set_default_timeout(6000);mes=b.new_context().new_page() if opt.get('contraste') else None
        g.on('pageerror',lambda e:er.append(str(e)[:200]));g.on('console',lambda m:er.append('console : '+m.text[:200]) if m.type=='error' and 'ERR_FAILED' not in m.text and 'net::' not in m.text else None)
        g.on('dialog',lambda d:d.accept());return b,g,mes
    cle=lambda ch:tuple((x['s'],x['i']) for x in ch)
    with (webkit.Navigateur() if opt.get('moteur')=='webkit' else sync_playwright()) as p:
        b,g,mes=neuf(p);file=[[]];propre=False;recharge=0;hist=[];av={}   # hist : chemins joués depuis le dernier chargement ; av : ceux d'avant chaque bouton trouvé
        def charge():
            g.goto('about:blank');g.goto(U+'#'+dep,wait_until='domcontentloaded')
            g.wait_for_function('()=>!!(window.__rb&&window.__t9)',timeout=6000)
            if ecran=='nouvelle':g.evaluate('__t9.openForm(new Date().toLocaleDateString(\'sv-SE\'))')
            g.wait_for_timeout(60);g.evaluate('__rb.base()');hist.clear()
        def joue(ch):
            for x in ch:
                if x is ch[-1]:g.evaluate('__rb.avant()')
                for _ in range(8):   # certains boutons n'arrivent qu'un instant après le geste (recherche, feuille qui s'ouvre)
                    if g.evaluate('([s,i,p])=>__rb.act(s,i,p)',[x['s'],x['i'],PIEGE]):break
                    g.wait_for_timeout(80)
                else:return False
                g.wait_for_timeout(70)
                if 'data-shf=anim' in x['s']:   # la vidéo d'une séance se fabrique en 4 s ou plus : attendre sa feuille, sinon elle s'ouvre au milieu d'un autre geste
                    for _ in range(80):
                        if g.evaluate("()=>!window.MediaRecorder||!!document.getElementById('vidShare')"):break
                        g.wait_for_timeout(150)
            return True
        while file and etapes<nmax:
            ch=file.pop(0);etapes+=1;er.clear();nom=' > '.join(x['t'] or x['s'] for x in ch) or '(ouverture)';h=None;garde.debut()
            try:
                if not propre:recharge+=1;charge()
                propre=False;ok=joue(ch)
                if not ok and av.get(cle(ch)):   # bouton né de ce qui a été fait avant (brouillon repris, recherche gardée) : la même suite de gestes, depuis une page neuve
                    L=av.pop(cle(ch));recharge+=1;charge()
                    for z in L:
                        joue(z);g.wait_for_timeout(500)   # le temps que les brouillons s'écrivent (fin de la frappe)
                        if g.evaluate('__rb.annule()'):g.wait_for_timeout(150)
                        g.evaluate('__rb.retour()')
                    ok=joue(ch)
                hist.append(ch)
                if not ok:continue
                if ch:sortes.add(ch[-1]['s'])
                g.wait_for_timeout(30)
                tape=ch and g.evaluate('!!__rb.tape')
                for fin in (False,True)[:1+bool(tape)]:   # texte tapé : contrôlé pendant la frappe, puis une fois la case quittée
                    if fin:g.evaluate('__rb.quitte()');g.wait_for_timeout(30)
                    for m in g.evaluate('__rb.etat()'):pb.append((nom,m))
                    if ch:
                        for m in g.evaluate('__rb.saut()')+g.evaluate('__rb.perte()'):pb.append((nom,m))
                    if ch and g.evaluate('__rb.ecrit()'):   # certaines écritures attendent la fin de la frappe : deuxième lecture un peu plus tard
                        g.wait_for_timeout(1300)
                        for m in g.evaluate('__rb.ecrit()'):pb.append((nom,('pendant la frappe, ' if tape and not fin else '')+m))
                h=g.evaluate('__rb.hash()')
                if h not in etats or ch and ch[-1]['s'].endswith('§'):   # formulaire rempli puis enregistré : les mêmes boutons qu'avant, mais de longs textes à mesurer
                    etats.add(h)
                    for _ in range(25):   # une fois l'animation finie (mois du calendrier qui glisse, feuille qui monte)
                        if g.evaluate('__li.calme()'):break
                        g.wait_for_timeout(40)
                    if opt.get('photos'):g.screenshot(path=os.path.join(opt['photos'],'%s_%s_%03d.png'%(ecran,jeu,len(etats))))
                    for m in g.evaluate('__li.large()')+g.evaluate('__li.serre()'):pb.append((nom,'largeur : '+m))
                    if opt.get('tailles'):
                        for m in tailles(g,opt.get('w',390),opt.get('h',844)):pb.append((nom,'largeur '+m))
                    if opt.get('lang')=='en':
                        for m in g.evaluate('__rb.fr()'):fr.setdefault(m,nom)
                    if mes:
                        for k,v,mini,th in contrastes(g,mes,opt['contraste'],H):
                            z=ct.setdefault(k,[v,mini,[],nom]);z[2]+=[th]*(th not in z[2])
                            if v<z[0]:z[0]=v
                    if old:
                        for m in g.evaluate('o=>__rb.css(o)',old):diff.setdefault(m,nom)
                    if len(ch)<opt.get('prof',6):   # assez pour ouvrir un volet, une feuille, la remplir et l'enregistrer
                        L=g.evaluate('__rb.list()');par={}
                        if VU is not None:   # un autre écran de la liste : il a son propre passage, seule sa navigation est touchée ici
                            ici=g.evaluate("(__rb.box()===document.body)&&location.hash.slice(1)")
                            if ici and ici!=dep and ici in AILLEURS:L=[x for x in L if x['n']]
                        if H:H.shuffle(L)
                        for x in L:par.setdefault(x['s'],[]).append(x)
                        for s,M in par.items():
                            if VU is not None and s not in prises:
                                if VU.setdefault(s,ecran)!=ecran:continue
                            prises.add(s);lim=2 if not ch else 1
                            for x in (M if len(M)<2 else [M[0],M[-1]]):
                                if vus.get(s,0)<lim:vus[s]=vus.get(s,0)+1;file.append(ch+[x]);av[cle(ch+[x])]=hist[:-1]
                if ch and not er:
                    for m in g.evaluate('__rb.perime()'):pb.append((nom,m))
                un=g.evaluate('__rb.annule()') if ch else 0
                if un==-1:pb.append((nom,'« Annuler » affiché puis disparu : pas vérifié'))
                elif un:
                    annules[un]=annules.get(un,0)+1;g.wait_for_timeout(150)
                    if g.evaluate('__rb.remis()'):
                        g.wait_for_timeout(1300)
                        for m in g.evaluate('__rb.remis()'):pb.append((nom,m))
                if ch and not er:
                    for m in g.evaluate('u=>__rb.perime(1,u)',bool(un)):pb.append((nom,m))
                propre=g.evaluate('__rb.retour()') if not er else False
            except Exception as e:
                propre=False
                if garde.coupe:
                    b,g,mes=neuf(p);er.clear();etats.discard(h);etapes-=1
                    if nom in fige:pb.append((nom,'page figée deux fois de suite'))
                    else:fige.add(nom);file.insert(0,ch);print('    (%s : page figée, rejouée · %s)'%(ecran,nom[:120]),flush=True)
                    continue
                pb.append((nom,'robot : '+str(e).split('\n')[0][:160]))
            finally:garde.fin()
            for e in er:pb.append((nom,'ERREUR '+e))
        b.close()
    for (t,cl),(v,mini,T,nom) in ct.items():pb.append((nom,'lisibilité : %.2f (il faut %s) « %s » .%s [%s]'%(v,mini,t,cl,', '.join(T))))
    return dict(ecran=ecran,jeu=jeu,etapes=etapes,recharge=recharge,etats=len(etats),pb=pb,ext=sorted(ext),diff=diff,fr=fr,s=time.time()-t0,reste=len(file),sortes=len(sortes),annules=annules,jamais=sorted(x for x in prises-sortes if '#undo' not in x))
def lance(ecrans=None,jeux_=('moyen','vide'),n=6,**opt):
    with Manager() as M:
        if opt.pop('partage',0):opt['_vu']=M.dict()
        A=[(e,j,opt) for j in jeux_ for e in (ecrans or ECRANS)]
        with ProcessPoolExecutor(n) as ex:
            for f in as_completed([ex.submit(parcours,a) for a in A]):yield f.result()
if __name__=='__main__':
    a=sys.argv[1:];opt={};jx=('moyen','vide')
    while a and a[0].startswith('--'):
        k=a.pop(0)[2:];v=a.pop(0)
        if k=='css':opt['css']=re.search(r'<style[^>]*>(.*?)</style>',open(v,encoding='utf-8').read(),re.S).group(1)
        elif k=='jeu':jx=tuple(v.split(','))
        else:opt[k]=int(v) if v.isdigit() else v
    if opt.get('moteur')=='webkit' and (not webkit.python() or {'css','tailles','contraste'}&set(opt)):sys.exit('--moteur webkit : WebKit absent de cette machine (webkit.py dit comment l\'installer), ou utilisé avec --css, --tailles ou --contraste')
    t=time.time();R=[];nb=0;D={};F={}
    for r in lance(a or None,jx,int(opt.pop('n',6)),**opt):   # chaque écran s'affiche dès qu'il est fini
        R.append(r);vu={}
        for nom,m in r['pb']:vu.setdefault(m,[]).append(nom)
        nb+=len(vu);print('%-12s %-6s %4d touchers, %3d sortes de boutons touchées, %2d « Annuler » vérifiés, %3d affichages différents, %3d rechargements, %3.0f s%s%s'%(r['ecran'],r['jeu'],r['etapes'],r['sortes'],sum(r['annules'].values()),r['etats'],r['recharge'],r['s'],' (arrêté, %d en attente)'%r['reste'] if r['reste'] else '','  OK' if not vu else ''),flush=True)
        for m,N in vu.items():print('    ✗',m,'·',N[0][:150],'(+%d)'%(len(N)-1) if len(N)>1 else '')
        if r['jamais'] and not r['reste']:print('    vus mais jamais touchés (%d) :'%len(r['jamais']),' · '.join(r['jamais'])[:700])
        for m,nom in r['diff'].items():D.setdefault(m,r['ecran']+' : '+nom)
        for m,nom in r['fr'].items():F.setdefault(m,r['ecran']+' : '+nom)
        if r['ext']:print('    requêtes vers l\'extérieur (bloquées) :',', '.join(r['ext'])[:200]);nb+=1
    print('« Annuler » vérifiés :',' · '.join(sorted({m for r in R for m in r['annules']})))
    if 'css' in opt:
        print('style différent :',len(D))
        for m,nom in list(D.items())[:60]:print('    ',m[:260],'·',nom[:90])
    if opt.get('lang')=='en':
        print('textes français en anglais :',len(F));nb+=len(F)
        for m,nom in F.items():print('     «',m,'»  ',nom[:110])
    print('ROBOT :',sum(r['etapes'] for r in R),'touchers,',nb,'problème(s), %d sortes de boutons touchées, %d en attente, %d « Annuler » vérifiés, %d sortes vues mais jamais touchées, %.0f s'%(sum(r['sortes'] for r in R),sum(r['reste'] for r in R),sum(sum(r['annules'].values()) for r in R),sum(len(r['jamais']) for r in R),time.time()-t));sys.exit(1 if nb or D else 0)
