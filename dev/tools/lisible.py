#!/usr/bin/env python3
"""Lisibilité mesurée : ouvre chaque écran dans chaque thème et mesure sur l'image réellement affichée (pas seulement dans le code).
  python3 dev/tools/copie.py python3 dev/tools/lisible.py                tous les thèmes, tous les écrans et les états rares (3 min)
  python3 dev/tools/copie.py python3 dev/tools/lisible.py nuit stats     seulement ce thème et cet écran
Vérifié : contraste de chaque texte avec ce qui est derrière lui (WCAG AA : 4,5 ; 3 pour un grand texte), texte de moins de 11 px,
bouton de moins de 24 px (WCAG 2.2 AA), bouton principal confondu avec le fond, champ resté avec le style du navigateur, rien qui dépasse en largeur (page, feuille, carte ou bouton), titre tronqué, mot coupé, texte sous un bouton voisin ou onglets collés, deux textes qui se touchent, valeur choisie d'une liste ou date coupée, emblème de saison sur le voisin, de 320 à 430 px (360 compris : la largeur la plus courante sur Android), en français et en anglais, en très grand texte, et avec un nom d'exercice de 60 lettres.
États rares (r-…) : ce que les données d'essai ne montrent pas d'elles-mêmes : bandeaux « nouvelle version » et « enregistrement impossible », premier lancement,
carte du mois, nouveau record, minuteur plein écran ou réduit, séance non faite, défi en pause, compléments pris en retard ou ignorés, recherche.
Chromium simulé : ni Safari ni un vrai iPhone."""
import sys,os,json,time,base64
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import jeux
from playwright.sync_api import sync_playwright
U=os.environ.get('CARNET','http://127.0.0.1:8768/');CH='/opt/pw-browsers/chromium'
THEMES='hiver printemps ete automne nuit minimal neon beton craie sunset or aurore'.split()
ECRANS='accueil calendrier programmes nutrition complements carnet mesures stats records skills minuteurs exercices preparation ressources reglages nouvelle fiche testmax'.split()+['reglages-'+p for p in 'profil perso apparence accueil seance messages sons langue donnees'.split()]   # et les 9 pages des Réglages
JS=r"""window.__li=(()=>{
const voir=window.__voir||Element.prototype.checkVisibility; /* robot.py --tel iphone la retire à l'appli, l'outil en garde une copie */
const vis=e=>{const s=getComputedStyle(e);return s.visibility!=='hidden'&&s.display!=='none'&&voir.call(e)}; /* checkVisibility : écarte aussi ce qui est replié (<details> fermé) */
const choix=()=>{const e=document.querySelector('#s9pick:not([hidden])');return e&&e.getClientRects().length?e:null}; /* choix d'un exercice : posé sur la feuille de la séance */
const feuille=()=>document.querySelector('#gsheet.open .box')||choix()||document.querySelector('#sheet.open .box');
const poignee=t=>{const f=feuille();return !!f&&f.scrollTop>0&&t<f.getBoundingClientRect().top+18+(parseFloat(getComputedStyle(f).getPropertyValue('--d'))||0)}; /* bande de la poignée et de la croix (::before collé en haut de la feuille, --d : ce dont elle est descendue) */
const colle=(l,t,w,h,e)=>poignee(t)||[[.5,.5],[.5,.04],[.5,.96],[.03,.5],[.97,.5]].some(([x,y])=>{for(let p=document.elementFromPoint(l+w*x,t+h*y);p&&!p.contains(e);p=p.parentElement)if(/sticky|fixed/.test(getComputedStyle(p).position))return true;return false}); /* à moitié sous une barre collée (pied de feuille) : se lit en faisant défiler */
const op=e=>{let o=1;for(;e&&e!==document.documentElement;e=e.parentElement)o*=+getComputedStyle(e).opacity;return o};
const rac=()=>feuille()||document.body;
const pose=(y,e)=>{for(let p=y;p&&!p.contains(e);p=p.parentElement)if(getComputedStyle(p).position==='fixed')return true;return false}; /* posé par-dessus la page : message, bandeau, écran d'ouverture */
/* la fenêtre qui couvre tout l'écran, s'il y en a une (feuille, bilan, minuteur, message) : ce qui est derrière ne se touche pas */
const plein=()=>{let f=null;for(let e=document.elementFromPoint(innerWidth/2,innerHeight/2);e&&e!==document.body;e=e.parentElement)if(getComputedStyle(e).position==='fixed'){const r=e.getBoundingClientRect();if(r.width>=innerWidth*.9&&r.height>=innerHeight*.8)f=e}return f};
return {
 textes(){const b=rac(),box=feuille(),br=box&&box.getBoundingClientRect(),o=[],
   /* barre du bas (et son décor, 14 px au-dessus), bandeau du haut, bouton + : le texte qui glisse dessous se lit en faisant défiler */
   P=[...document.querySelectorAll(box?'.snack':'nav.tabs,#mini.on,.fab,#fab,.snack,#toast.on,#pwaBar')].filter(e=>e.getClientRects().length&&vis(e)).map(e=>[e,e.getBoundingClientRect(),e.matches('nav.tabs')?14:0]),
   w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);let n;
  while(n=w.nextNode()){const t=n.data.trim(),e=n.parentElement;if(!/[\p{L}\p{N}]/u.test(t)||!e||e.closest('script,style,[hidden]')||!vis(e))continue;
   if(e.closest('button:disabled,[aria-disabled=true],.off,.day.out,.sp7mc.out,.pin:not(.on),.om'))continue; /* inactif : jour d'un autre mois, badge pas encore gagné, .om : ombre ou halo sous le motif d'un pin's */
   const r=document.createRange();r.selectNodeContents(n);const L=[...r.getClientRects()].filter(q=>q.width>2&&q.height>4);if(!L.length)continue;
   const s=getComputedStyle(e),svg=!!e.closest('svg'),c=svg?s.fill:(s.webkitTextFillColor||s.color),k=op(e);if(k<.05||!/^rgb/.test(c))continue;
   for(const q of L.slice(0,3)){if(br&&(q.top<br.top||q.bottom>br.bottom||q.bottom>innerHeight||q.top<0))continue;
    if(!box&&(q.right<1||q.left>innerWidth-1||q.top<0||q.bottom>innerHeight))continue;
    if(P.some(([x,z,k])=>!x.contains(e)&&q.bottom>z.top-k&&q.top<z.bottom&&q.right>z.left&&q.left<z.right))continue;
    /* texte caché par défilement horizontal ou masqué par un ancêtre */
    let p=e,cache=0;while(p&&p!==b){const ps=getComputedStyle(p);if(ps.overflowX!=='visible'){const pr=p.getBoundingClientRect();if(q.right>pr.right+1||q.left<pr.left-1||q.bottom>pr.bottom+2||q.top<pr.top-2){cache=1;break}}p=p.parentElement}if(cache)continue;
    if(colle(q.left,q.top,q.width,q.height,e))continue;
    if(!e.closest('svg')){const h=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);if(h&&!e.contains(h)&&!h.contains(e))continue}
    o.push([Math.round(q.left),Math.round(q.top),Math.round(q.width),Math.round(q.height),c,k,parseFloat(s.fontSize)*(svg?(()=>{const v=e.closest('svg'),m=v.getScreenCTM&&e.getScreenCTM&&e.getScreenCTM();return m?m.a:1})():1),+s.fontWeight||400,t.slice(0,40),(e.className&&(e.className.baseVal??e.className)||e.tagName)+'',e.closest('.pin')?'pin':''])}}
  /* champs : valeur, ou texte d'aide quand c'est vide */
  b.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=file]):not([type=color]),textarea').forEach(e=>{const v=e.value||e.placeholder;if(!v||!vis(e)||e.disabled||e.closest('[hidden]'))return;const q=e.getBoundingClientRect(),s=getComputedStyle(e),f=parseFloat(s.fontSize),pl=parseFloat(s.paddingLeft)+parseFloat(s.borderLeftWidth),x=q.left+pl,y=e.tagName==='TEXTAREA'?q.top+parseFloat(s.paddingTop):q.top+q.height/2-f/2,l=Math.min(q.width-2*pl,v.length*f*.45);
   if(l<3||x<0||x+l>innerWidth||y<0||y+f>innerHeight||br&&(y<br.top||y+f>br.bottom)||P.some(([,z,k])=>y+f>z.top-k&&y<z.bottom&&x+l>z.left&&x<z.right)||document.elementFromPoint(x+l/2,y+f/2)!==e||colle(x,y,l,f,e))return;const h=e.value?s:getComputedStyle(e,'::placeholder'),k=op(e)*(e.value?1:+h.opacity);
   if(k>.05&&/^rgb/.test(h.color)&&!/, 0\)$/.test(h.color))o.push([Math.round(x),Math.round(y),Math.round(l),Math.round(f),h.color,k,f,+s.fontWeight||400,(e.value?'':'(aide) ')+v.slice(0,34),(e.className||e.id||e.tagName)+'',''])});
  /* bouton principal : son fond doit se détacher de ce qui l'entoure (v9.3 : « Fait » noir sur noir dans le minuteur du thème Minimal) */
  b.querySelectorAll(':is(.btn:not(.ghost),.tbtn.main,#updGo):not(:disabled)').forEach(e=>{if(!vis(e)||e.closest('[hidden]'))return;const q=e.getBoundingClientRect();if(q.width<30||q.left<9||q.top<0||q.bottom>innerHeight||br&&(q.top<br.top||q.bottom>br.bottom)||P.some(([x,z])=>!x.contains(e)&&q.bottom>z.top&&q.top<z.bottom)||document.elementFromPoint(q.left+q.width/2,q.top+q.height/2)!==e&&!e.contains(document.elementFromPoint(q.left+q.width/2,q.top+q.height/2)))return;
   o.push([Math.round(q.left)-8,Math.round(q.top+q.height/2)-2,24,4,'rgb(0,0,0)',1,20,800,'bouton « '+e.textContent.trim().slice(0,24)+' » confondu avec le fond',(e.className||e.tagName)+'','btn'])});
  /* iPhone à encoche, appli installée : l'heure et la batterie, toujours blanches, posées par le téléphone sur le haut de l'écran */
  const d=document.createElement('div');d.style.cssText='position:fixed;visibility:hidden;height:env(safe-area-inset-top,0px)';document.body.append(d);const H=d.offsetHeight;d.remove();
  if(H>40)o.push([44,Math.round(H/2)-9,42,15,'rgb(255,255,255)',1,24,700,'(heure du téléphone)','ios',''],[innerWidth-88,Math.round(H/2)-7,56,13,'rgb(255,255,255)',1,24,700,'(batterie du téléphone)','ios','']);
  return o},
 petits(){const o=[];rac().querySelectorAll('button,select,summary,[role=button],input:not([type=hidden]):not([type=file])').forEach(e=>{if(!vis(e)||e.closest('[hidden]')||e.disabled)return;const r=e.getBoundingClientRect();if(r.width<2||r.height<2)return;
   let w=r.width,h=r.height;const a=getComputedStyle(e,'::after');if(a.content!=='none'&&a.position==='absolute'){const f=x=>parseFloat(x)||0;w=Math.max(w,w-f(a.left)-f(a.right));h=Math.max(h,h-f(a.top)-f(a.bottom))}
   const lab=e.closest('label');if(lab){const q=lab.getBoundingClientRect();w=Math.max(w,q.width);h=Math.max(h,q.height)}
   if(w<23.5||h<23.5)o.push((e.className||e.tagName)+' « '+(e.getAttribute('aria-label')||e.textContent.trim()).slice(0,30)+' » '+Math.round(w)+'×'+Math.round(h))});return [...new Set(o)]},
 large(){const W=screen.width,P=Math.max(innerWidth,document.documentElement.scrollWidth),o=[],b=feuille(); /* innerWidth s'agrandit avec la page (Chrome Android) */
   rac().querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=file]):not([type=color]),select,textarea,button').forEach(e=>{const s=getComputedStyle(e);if(vis(e)&&e.getClientRects().length&&+s.opacity>.01&&/inset|outset/.test(s.borderTopStyle)&&parseFloat(s.borderTopWidth))o.push('style du navigateur, pas celui de l\'appli : '+(e.id||e.className||e.tagName))});
   /* barre ou dessin qui a une valeur mais aucune place : il est là, et personne ne le voit (barres de « Comparer deux périodes », 0 px) */
   rac().querySelectorAll('[style*="width:"],[style*="height:"],svg').forEach(e=>{if(!vis(e)||e.closest('[hidden]')||e.parentElement.closest('svg')||e.getAttribute('width')==='0'||e.querySelector('symbol'))return;const q=e.getBoundingClientRect(),s=e.getAttribute('style')||'',p=k=>+(new RegExp('(?:^|;)\\s*'+k+':\\s*([\\d.]+)%').exec(s)||[0,0])[1],svg=e.tagName.toLowerCase()==='svg';
     if((svg||p('width')>=2)&&q.width<1||(svg||p('height')>=2)&&q.height<1)o.push('graphique invisible ('+Math.round(q.width)+'×'+Math.round(q.height)+' px) .'+((e.parentElement.className.baseVal??e.parentElement.className)||e.parentElement.tagName))});
   /* barres d'une même liste : même longueur de piste, sinon une même valeur n'a pas la même longueur d'une ligne à l'autre */
   {const G={};rac().querySelectorAll('[style*="width:"]').forEach(e=>{const t=e.parentElement;if(!vis(e)||!/(^|;)\s*width:\s*[\d.]+%/.test(e.getAttribute('style'))||getComputedStyle(e).position==='absolute')return;const r=t.getBoundingClientRect();if(r.width<1)return;
     const c=t.className||t.tagName,b=t.closest('ul,ol,table,section,.box,main')||document.body,k=c+'|'+(b.id||b.className||b.tagName)+'|'+Math.round(b.getBoundingClientRect().top)+'|'+Math.round(r.left/3);(G[k]=G[k]||[]).push(r.width)}); /* même colonne : même bord gauche */
   Object.keys(G).forEach(k=>{const L=G[k],a=Math.min(...L),z=Math.max(...L);if(z-a>2)o.push('barres à des échelles différentes ('+Math.round(a)+' à '+Math.round(z)+' px) .'+k.split('|')[0])})}
   if(P>W+1)o.push('page plus large que l\'écran : '+P+' px pour '+W);if(b&&b.scrollWidth>b.clientWidth+1)o.push('feuille '+b.scrollWidth+' px pour '+b.clientWidth);{const f=plein();if(f&&f.scrollWidth>f.clientWidth+1)o.push('fenêtre '+f.scrollWidth+' px pour '+f.clientWidth)}
   if(o.length)rac().querySelectorAll('*').forEach(e=>{if(o.length<4&&vis(e)&&!e.closest('svg')&&!e.children.length&&e.getBoundingClientRect().right>W+1)o.push((e.className||e.tagName)+' « '+e.textContent.trim().slice(0,30)+' »')});
   /* texte plus large que son bouton ou sa carte (premier parent qui a un fond ou un bord) : il touche le voisin, ou il est coupé */
   const fond=e=>{const s=getComputedStyle(e);return e.tagName==='BUTTON'||!/^(transparent|rgba\(.*, 0\))$/.test(s.backgroundColor)||s.backgroundImage!=='none'||parseFloat(s.borderRightWidth)>0&&!/, 0\)$/.test(s.borderRightColor)},w=document.createTreeWalker(rac(),NodeFilter.SHOW_TEXT);let n;
   while(n=w.nextNode()){const p=n.parentElement;if(!n.data.trim()||!p||p.closest('svg,script,style,option,nav.tabs,.pin')||!vis(p)||getComputedStyle(p).opacity==='0')continue;let c=p,k=0;
     for(;c&&c!==document.body;c=c.parentElement){const s=getComputedStyle(c);if(s.position==='absolute'||s.position==='fixed'||s.textOverflow==='ellipsis'||s.overflowX!=='visible'&&!fond(c)){k=1;break}if(fond(c)){break}}
     if(k||!c||c===document.body)continue;const r=c.getBoundingClientRect(),g=document.createRange();g.selectNodeContents(n);if(r.width<2)continue;
     if([...g.getClientRects()].some(q=>q.width>1&&(q.right>r.right+.5||q.left<r.left-.5)))o.push('sort de '+(c.id?'#'+c.id:'.'+(c.className||c.tagName).toString().split(' ')[0])+' « '+n.data.trim().slice(0,30)+' »');
     else if(c.tagName==='BUTTON'){const f=parseFloat(getComputedStyle(p).fontSize)*.2;if([...g.getClientRects()].some(q=>q.width>1&&(q.bottom>r.bottom+f||q.top<r.top-f)))o.push('plus haut que son bouton « '+n.data.trim().slice(0,30)+' »')}}
   /* un bouton qui sort de sa carte (à gauche aussi : la page ne défile pas de ce côté) */
   rac().querySelectorAll('button,.btn,input,select').forEach(e=>{if(!vis(e)||e.closest('nav.tabs,svg'))return;const r=e.getBoundingClientRect();if(r.width<2)return;let c=e;
     for(;c&&c!==document.body;c=c.parentElement){const s=getComputedStyle(c);if(s.position==='absolute'||s.position==='fixed'||c!==e&&s.overflowX!=='visible'&&!fond(c))return;if(c!==e&&fond(c))break}
     const q=c&&c!==document.body?c.getBoundingClientRect():{left:0,right:W};if(r.right>q.right+.5||r.left<q.left-.5)o.push('bouton hors de sa carte « '+(e.textContent.trim()||e.getAttribute('aria-label')||e.id||e.className+'').slice(0,30)+' »')});
   /* un titre court coupé en deux lignes alors qu'il y a la place sur une seule */
   rac().querySelectorAll('h1,h2,h3').forEach(e=>{if(!vis(e)||!e.textContent.trim()||e.querySelector('br,div,p,small'))return;const y=[],t=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let m; /* le texte seulement : une icône à côté n'est pas une ligne */
     while(m=t.nextNode()){const g=document.createRange();g.selectNodeContents(m);[...g.getClientRects()].forEach(q=>{if(q.width>1)y.push(q.top+q.height/2)})}
     if(Math.max(...y)-Math.min(...y)<parseFloat(getComputedStyle(e).fontSize)*.8)return;const p=e.parentElement,s=getComputedStyle(p);if(/grid/.test(s.display))return;
     const a=e.style.cssText;e.style.cssText=a+';white-space:nowrap;position:absolute;width:max-content;max-width:none';const l=e.getBoundingClientRect().width;e.style.cssText=a;
     const v=/flex/.test(s.display)&&!/column/.test(s.flexDirection)?[...p.children].filter(x=>x!==e&&x.getClientRects().length).reduce((n,x)=>n+x.getBoundingClientRect().width+(parseFloat(s.columnGap)||0),0):0;
     if(l<Math.min(parseFloat(getComputedStyle(e).maxWidth)||1e9,p.clientWidth-parseFloat(s.paddingLeft)-parseFloat(s.paddingRight)-v-['marginLeft','marginRight'].reduce((n,k)=>n+Math.max(0,parseFloat(getComputedStyle(e)[k])||0),0))-1)o.push('titre coupé en deux « '+e.textContent.trim().slice(0,30)+' »')});
   /* v9.3, trouvé à l'œil en très grand texte : titre d'écran tronqué (« Complémen… »), mot coupé au milieu (« Decemb/er »), texte caché sous un bouton voisin, onglets qui se touchent */
   const plage=(x,i,j)=>{const g=document.createRange();if(j)g.setStart(x,i),g.setEnd(x,j);else g.selectNodeContents(x);return g},R0=rac(),h1=document.getElementById('hello');
   const seule=e=>{const a=e.style.cssText;e.style.cssText=a+';position:absolute;width:max-content;max-width:none';const l=e.getBoundingClientRect().width;e.style.cssText=a;return l}; /* largeur de tout le titre ; une plage de texte oublie la première lettre dans Safari */
   if(!b&&h1&&vis(h1)&&seule(h1)>h1.getBoundingClientRect().width+.05)o.push('titre tronqué « '+h1.textContent.trim().slice(0,30)+' »');
   if(!b){const L=[...document.querySelectorAll('nav.tabs a span')].filter(vis).map(e=>plage(e).getBoundingClientRect());L.forEach((q,i)=>{if(i&&q.left-L[i-1].right<3)o.push('onglets du bas collés : '+[...document.querySelectorAll('nav.tabs a span')].filter(vis).slice(i-1,i+1).map(e=>e.textContent).join(' / '))})}
   /* texte coupé par « … » : seuls des extraits ont le droit de l'être (résultats de recherche, adresse d'un lien, début d'une note, aliment à toucher d'un geste) */
   R0.querySelectorAll('*').forEach(e=>{if(e.tagName==='INPUT'||getComputedStyle(e).textOverflow!=='ellipsis'||e.closest('svg,.fd8r,.lkt,.lb8nbi,.nq8k')||!vis(e)||e.clientWidth<2)return;if(e.scrollWidth>e.clientWidth+1)o.push('texte coupé « '+e.textContent.trim().slice(0,40)+' »')});
   R0.querySelectorAll('*').forEach(e=>{const n=getComputedStyle(e).webkitLineClamp;if(n&&n!=='none'&&!e.closest('.lkt,.nb8p')&&!(e.matches('.w72v')&&e.textContent.trim().length>45)&&vis(e)&&e.scrollHeight>e.clientHeight+2)o.push('texte coupé après '+n+' lignes « '+e.textContent.trim().slice(0,40)+' »')});
   /* texte coupé net par un bloc plus petit que lui, qui ne défile pas (r-d : chiffres qui roulent, un seul visible exprès) */
   {const w=document.createTreeWalker(R0,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const p=n.parentElement;if(!n.data.trim()||!p||p.closest('svg,script,style,option,nav.tabs,r-d')||!vis(p)||getComputedStyle(p).opacity==='0')continue;const g=document.createRange();g.selectNodeContents(n);const Q=[...g.getClientRects()].filter(q=>q.width>1&&q.height>4);
     for(let c=p;c&&c!==R0;c=c.parentElement){const s=getComputedStyle(c),X=/hidden|clip/.test(s.overflowX),Y=/hidden|clip/.test(s.overflowY);if(/auto|scroll/.test(s.overflowX+s.overflowY)||s.textOverflow==='ellipsis'&&!/flex|grid/.test(s.display)||s.webkitLineClamp!=='none'&&s.webkitLineClamp)break; /* « … » ne s'affiche pas dans un bloc flex ou grid : le texte y est coupé net */if(!X&&!Y)continue;const z=c.getBoundingClientRect();if(z.width<3||z.height<3)break;
       if(Q.some(q=>X&&(q.right>z.right+2||q.left<z.left-2)||Y&&(q.bottom>z.bottom+q.height*.3||q.top<z.top-q.height*.3))){o.push('texte coupé net « '+n.data.trim().slice(0,40)+' » par .'+(c.className||c.id||c.tagName).toString().split(' ')[0]);break}}}}
   const coupe=(e,q)=>{let l=q.left,r=q.right,t=q.top,m=q.bottom;for(let p=e;p&&p!==R0;p=p.parentElement){const s=getComputedStyle(p);if(/fixed|sticky/.test(s.position))return null;if(s.overflowX!=='visible'||s.overflowY!=='visible'){const z=p.getBoundingClientRect();l=Math.max(l,z.left);r=Math.min(r,z.right);t=Math.max(t,z.top);m=Math.min(m,z.bottom)}}return r-l>1&&m-t>1?{l,r,t,m}:null},
     peint=e=>{const s=getComputedStyle(e);return e.tagName!=='BUTTON'&&fond(e)||!/^(transparent|rgba\(.*, 0\))$/.test(s.backgroundColor)||s.backgroundImage!=='none'||parseFloat(s.borderRightWidth)>0&&!/, 0\)$/.test(s.borderRightColor)}, /* un lien sans fond ne cache rien : seule sa zone de toucher déborde */
     BT=[...R0.querySelectorAll('button,.btn,select,input:not([type=hidden])')].filter(e=>vis(e)&&peint(e)&&getComputedStyle(e).opacity!=='0'&&!e.closest('nav.tabs,svg')).map(e=>[e,coupe(e,e.getBoundingClientRect())]).filter(x=>x[1]),w2=document.createTreeWalker(R0,NodeFilter.SHOW_TEXT);
   while(n=w2.nextNode()){const p=n.parentElement;if(!n.data.trim()||!p||p.closest('svg,script,style,option,nav.tabs,.day,.pin')||!vis(p))continue;const Q=[...plage(n).getClientRects()].filter(q=>q.width>1&&q.height>4);
     if(Q.length>1&&getComputedStyle(p).hyphens!=='auto')for(const m of n.data.matchAll(/(?<![\p{L}\d])[\p{L}\d]{4,14}(?![\p{L}\d])/gu)){const q0=n.data.slice(0,m.index).match(/\S*$/)[0]+m[0]+n.data.slice(m.index+m[0].length).match(/^\S*/)[0];if(q0.length>24||/[=<>]/.test(q0))continue; /* suite sans espace (adresse, texte collé, morceau de code) : la couper est le seul moyen */
       const z=[...plage(n,m.index,m.index+m[0].length).getClientRects()].filter(q=>q.width>1);if(z.length>1&&Math.abs(z[0].top-z[z.length-1].top)>4){o.push('mot coupé « '+m[0]+' »');break}}
     let z0=p;for(let i=0;i<3&&z0!==R0&&!/grid/.test(getComputedStyle(z0.parentElement).display);i++)z0=z0.parentElement; /* texte plus large que sa case de grille : il mord sur la colonne voisine (« Rép./min »). Coupé par une zone qui défile : normal */
     let zd=p;while(zd!==z0.parentElement&&!/auto|scroll/.test(getComputedStyle(zd).overflowX))zd=zd.parentElement; /* dans une rangée qui défile en largeur : normal aussi */
     if(z0!==R0&&zd===z0.parentElement&&/grid/.test(getComputedStyle(z0.parentElement).display)){const z=z0.getBoundingClientRect();if(z.width>2&&Q.map(q=>[q,coupe(p,q)]).some(([q,c])=>c&&q.right<=c.r+1&&q.left>=c.l-1&&(q.right>z.right+1.5||q.left<z.left-1.5)))o.push('texte plus large que sa colonne « '+n.data.trim().slice(0,30)+' »')}
     for(const q of Q){const c=coupe(p,q);if(!c)continue;const x=BT.find(([e,z])=>!e.contains(p)&&!p.contains(e)&&Math.min(z.r,c.r)-Math.max(z.l,c.l)>3&&Math.min(z.m,c.m)-Math.max(z.t,c.t)>(q.height)*.5);if(x){o.push('texte caché « '+n.data.trim().slice(0,30)+' » sous le bouton « '+(x[0].textContent.trim()||x[0].getAttribute('aria-label')||x[0].id).slice(0,20)+' »');break}}}
   /* la valeur choisie dans une liste se lit en entier (« 1 min 30 » s'affichait « 1 mi ») */
   R0.querySelectorAll('select').forEach(e=>{if(!vis(e)||!e.selectedOptions[0])return;const s=getComputedStyle(e),c=(window.__cv=window.__cv||document.createElement('canvas')).getContext('2d');c.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;c.letterSpacing=s.letterSpacing==='normal'?'0px':s.letterSpacing;const t=e.selectedOptions[0].textContent.trim(),l=c.measureText(t).width,p=e.clientWidth-parseFloat(s.paddingLeft)-parseFloat(s.paddingRight)-(s.appearance==='none'?0:Math.max(20,Math.trunc(parseFloat(s.fontSize)+parseFloat(s.borderTopWidth))));/* la flèche : 20 px au plus dans Chromium ; dans Safari sur iPhone, la taille du texte et le bord (RenderThemeIOS.mm) */if(l>p+.9)o.push('valeur de liste coupée « '+t.slice(0,30)+' » ('+Math.round(l)+' px pour '+Math.round(p)+')')});
   /* date ou heure coupée. Chromium : boîte interne lue une fois pour toutes (chiffres + 6 px, icône de la taille du texte + 4 px) ; WebKit n'a pas cette icône : la place qu'il faut est lue sur un double du champ laissé libre (iPhone : « 26 sept. 2026 » sans icône tient dans la même largeur) */
   R0.querySelectorAll('input[type=date],input[type=time]').forEach(e=>{if(!vis(e)||getComputedStyle(e).opacity==='0')return;const s=getComputedStyle(e),en=document.documentElement.lang==='en',c=(window.__cv=window.__cv||document.createElement('canvas')).getContext('2d');c.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;c.letterSpacing='0px';const t=e.type==='time'?(en?'10:00 AM':'10:00'):e.value?'00/00/0000':en?'dd/mm/yyyy':'jj/mm/aaaa';let l=c.measureText(t).width+10+parseFloat(s.fontSize),p=e.clientWidth-parseFloat(s.paddingLeft)-parseFloat(s.paddingRight);
    if('webkitConvertPointFromNodeToPage' in window){const k=e.cloneNode();k.value=e.value;Object.entries({position:'absolute',visibility:'hidden',width:'auto','min-width':'0','max-width':'none'}).forEach(q=>k.style.setProperty(q[0],q[1],'important'));e.after(k);l=k.getBoundingClientRect().width;p=e.getBoundingClientRect().width;k.remove()}
    if(l>p+.5)o.push('date coupée « '+t+' » ('+Math.round(l)+' px pour '+Math.round(p)+') '+(e.id?'#'+e.id:e.parentElement.className+' '+(e.getAttribute('aria-label')||'')))});
   /* rangée de puces qui défile en largeur : le choix actif est visible en entier */
   R0.querySelectorAll('[aria-pressed=true],.on').forEach(e=>{const r=e.parentElement;if(!r||!vis(e)||!/auto|scroll/.test(getComputedStyle(r).overflowX)||r.scrollWidth<=r.clientWidth+1)return;const a=e.getBoundingClientRect(),b=r.getBoundingClientRect();if(a.left<b.left-3||a.right>b.right+3)o.push('choix actif coupé « '+e.textContent.trim().slice(0,30)+' »')});
   /* ce qui reste caché dans une rangée qui défile se devine : bord estompé, ou une puce coupée par le bord (v9.3 : à 390 px, rien ne disait qu'il y avait d'autres thèmes) */
   R0.querySelectorAll('*').forEach(e=>{if(e.scrollWidth<=e.clientWidth+6||e.clientWidth<60||e.clientHeight<8||e.matches('input,textarea,pre'))return;const s=getComputedStyle(e);if(!/auto|scroll/.test(s.overflowX)||(s.maskImage||s.webkitMaskImage||'none')!=='none'||!vis(e))return;const r=e.getBoundingClientRect(),g=e.scrollLeft,F=[...e.querySelectorAll('button,a,label,td,th')].map(x=>x.getBoundingClientRect());
     if(e.scrollWidth-e.clientWidth-g>6&&!F.some(b=>b.left<r.right-9&&b.right>r.right+3)||g>6&&!F.some(b=>b.right>r.left+9&&b.left<r.left-3))o.push('la suite de la rangée ne se devine pas .'+[...e.classList].join('.')+' « '+e.textContent.trim().slice(0,24)+' »')});
   /* un titre qui se déplie a une marque (flèche, +, bouton) */
   R0.querySelectorAll('summary').forEach(e=>{const s=getComputedStyle(e);if(!vis(e)||s.display==='list-item'&&s.listStyleType!=='none'||e.querySelector('svg,.btn')||['::before','::after'].some(q=>{const z=getComputedStyle(e,q);return z.content!=='none'&&z.content!=='normal'&&z.display!=='none'}))return;o.push('titre qui se déplie sans rien qui le montre « '+e.textContent.trim().slice(0,30)+' »')});
   /* emblème de saison d'un titre (flocon, fleur…) : dans la carte, jamais sur le voisin */
   R0.querySelectorAll('h2.t').forEach(e=>{const s=getComputedStyle(e,'::after');if(!vis(e)||s.content==='none'||s.display==='none')return;const dern=()=>[...plage(e).getClientRects()].filter(q=>q.width>1).pop();let q=dern();if(!q)return;
     const P=[];if(q.top<0||q.bottom>innerHeight){for(let p=e.parentElement;p;p=p.parentElement)P.push([p,p.scrollLeft,p.scrollTop]);e.scrollIntoView({block:'center',behavior:'instant'});q=dern()} /* titre plus bas que l'écran : on y va (sinon elementsFromPoint ne voit rien), puis on revient */
     try{const f=parseFloat(s.fontSize),l=q.right+parseFloat(s.marginLeft),d=l+parseFloat(s.width),h=(q.top+q.bottom)/2;let c=e.parentElement;while(c&&c!==R0&&!parseFloat(getComputedStyle(c).paddingRight))c=c.parentElement;const z=(c||R0).getBoundingClientRect();
     if(d>z.right-4){o.push('emblème hors de la carte « '+e.textContent.trim().slice(0,30)+' »');return}const x=[(l+d)/2,d-2].flatMap(k=>document.elementsFromPoint(k,h)).find(y=>y!==e&&R0.contains(y)&&!y.contains(e)&&!e.contains(y)&&!pose(y,e));if(x)o.push('emblème sur le voisin « '+e.textContent.trim().slice(0,30)+' » / '+(x.textContent.trim()||x.className).toString().slice(0,20))}finally{P.forEach(([p,l,t])=>{p.scrollLeft=l;p.scrollTop=t})}});
   return o},
 /* tout doit pouvoir être atteint : on fait défiler comme un doigt (jamais un bloc overflow:hidden, qu'une personne ne peut pas faire défiler), puis le bouton doit
    recevoir le toucher et le texte être à l'écran. Trouvé ainsi : bilan du mois impossible à fermer sur petit écran ou en grand texte */
 atteint(){const f0=plein(),c0=choix(),R0=c0&&f0&&f0.contains(c0)?c0:f0||document.body,o=[],M=new Map(),S=document.scrollingElement,st=document.createElement('style');st.textContent='*{scroll-behavior:auto!important;scroll-snap-type:none!important}';document.head.appendChild(st);
   const note=c=>{if(!M.has(c))M.set(c,[c.scrollLeft,c.scrollTop])},nom=e=>(e.textContent.trim()||e.getAttribute('aria-label')||e.id||e.className+'').replace(/\s+/g,' ').slice(0,34);
   const mene=(e,f)=>{for(let c=e;c&&c!==document.body&&c!==S;c=c.parentElement){const s=getComputedStyle(c);if(c!==e||f){
       if(/auto|scroll/.test(s.overflowY)&&c.scrollHeight>c.clientHeight+1){note(c);const r=(f||(()=>e.getBoundingClientRect()))(),z=c.getBoundingClientRect();c.scrollTop+=r.top+r.height/2-(z.top+c.clientHeight/2)}
       if(/auto|scroll/.test(s.overflowX)&&c.scrollWidth>c.clientWidth+1){note(c);const r=(f||(()=>e.getBoundingClientRect()))(),z=c.getBoundingClientRect();c.scrollLeft+=r.left+r.width/2-(z.left+c.clientWidth/2)}}
     if(s.position==='fixed')return}
     note(S);const r=(f||(()=>e.getBoundingClientRect()))();S.scrollTop+=r.top+r.height/2-innerHeight/2};
   R0.querySelectorAll('button,a[href],input:not([type=hidden]),select,textarea,summary,[role=button]').forEach(e=>{if(!vis(e)||e.disabled||e.closest('svg,[inert],[aria-hidden=true]')||getComputedStyle(e).pointerEvents==='none')return;const a=e.getBoundingClientRect();if(a.width<2||a.height<2)return;
     mene(e);const r=e.getBoundingClientRect();if([[.5,.5],[.2,.5],[.8,.5],[.5,.2],[.5,.8]].some(([x,y])=>{const X=r.left+r.width*x,Y=r.top+r.height*y;if(X<0||Y<0||X>=innerWidth||Y>=innerHeight)return false;const t=document.elementFromPoint(X,Y);return t&&(t===e||e.contains(t)||t.closest('.snack,#toast,#upd,#sp7rb')||[...(e.labels||[])].some(l=>l.contains(t)))}))return;
     const t=document.elementFromPoint(Math.min(Math.max(r.left+r.width/2,0),innerWidth-1),Math.min(Math.max(r.top+r.height/2,0),innerHeight-1));o.push('bouton hors d\'atteinte « '+nom(e)+' »'+(r.top>=innerHeight||r.bottom<=0?' (hors de l\'écran)':t?' (derrière '+(t.id||(t.className&&t.className.baseVal===undefined?t.className:'')||t.tagName).toString().split(' ')[0]+')':''))});
   const w=document.createTreeWalker(R0,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const p=n.parentElement;if(!n.data.trim()||!p||p.closest('svg,script,style,option,r-d,nav.tabs,.top,#mini,.snack,#toast,#upd,.fd8r,.lkt,.lb8nbi,.nq8k')||!vis(p)||getComputedStyle(p).opacity==='0')continue;const g=document.createRange();g.selectNodeContents(n);const f=()=>g.getClientRects()[0]||g.getBoundingClientRect(),a=f();if(a.width<2||a.height<4)continue;
     mene(p,f);const r=f();if(r.top<-2||r.bottom>innerHeight+2||r.left<-2||r.right>innerWidth+2)o.push('texte hors d\'atteinte « '+n.data.trim().slice(0,34)+' »')}
   /* un bouton qui reste collé pendant que la feuille défile ne passe pas par-dessus les autres (v9.5 : la croix « × » se posait sur « Tout », sur la corbeille, sur « 5 ») */
   {const b=feuille();if(b&&b.scrollHeight>b.clientHeight+40)b.querySelectorAll('button').forEach(e=>{if(!vis(e)||!/sticky|fixed/.test(getComputedStyle(e).position))return;note(b);for(let y=0;y<=b.scrollHeight-b.clientHeight;y+=12){b.scrollTop=y;b.dispatchEvent(new Event('scroll')); /* le vrai événement n'arrive qu'à l'image suivante */const q=e.getBoundingClientRect(),P=document.elementsFromPoint(q.left+q.width/2,q.top+q.height/2),x=P.slice(0,P.indexOf(b)).find(z=>b.contains(z)&&!e.contains(z)&&!z.contains(e)&&z.closest('button,a,input,select,textarea,summary')); /* après la feuille elle-même (sa bande pleine) : caché, donc pas sous le doigt */if(x){o.push('bouton posé sur un autre en défilant « '+nom(e)+' » sur « '+nom(x.closest('button,a,input,select,textarea,summary'))+' »');break}}})}
   M.forEach(([x,y],c)=>{c.scrollLeft=x;c.scrollTop=y});st.remove();return [...new Set(o)]},
 /* appli installée sur un iPhone à encoche (ouvre(…, enc=1)) : rien à lire ni à toucher sous l'heure et la batterie, rien de touchable sous la barre d'accueil ;
    partout : ce qui défile ne ressort pas sous des boutons collés en bas (v9.3 : 34 px de séance visibles sous « Enregistrer la séance ») */
 encoche(){const d=document.createElement('div');d.style.cssText='position:fixed;visibility:hidden;height:env(safe-area-inset-top,0px);width:env(safe-area-inset-bottom,0px)';document.body.append(d);const c=getComputedStyle(d),H=parseFloat(c.height)||0,B=parseFloat(c.width)||0;d.remove();
   const o=[],b=rac(),m=document.getElementById('mini'),mp=m&&m.style.pointerEvents,nom=e=>(e.textContent.trim()||e.getAttribute('aria-label')||e.id||e.className+'').replace(/\s+/g,' ').slice(0,34),vu=(e,x,y)=>{const t=document.elementFromPoint(x,y);return !!t&&(t===e||e.contains(t))};
   b.querySelectorAll('*').forEach(e=>{const s=getComputedStyle(e);if(s.position!=='sticky'||s.bottom==='auto'||!vis(e)||!e.offsetHeight)return;let k=e.parentElement;while(k&&!/auto|scroll/.test(getComputedStyle(k).overflowY))k=k.parentElement;if(!k||k.scrollHeight<k.clientHeight+3)return;
     const y=k.scrollTop,bas=()=>k.getBoundingClientRect().top+k.clientTop+k.clientHeight-e.getBoundingClientRect().bottom;k.style.scrollBehavior='auto';k.scrollTop=1e6;const n=bas()-k.scrollTop;k.scrollTop=0;const g=Math.round(bas());k.scrollTop=y;k.style.scrollBehavior=''; /* n : sa place naturelle, tout en bas ; s'il y est déjà, rien ne glisse dessous, on ne voit que la marge de la feuille */if(g>2&&g>n+2)o.push(g+' px de contenu visibles sous les boutons collés « '+nom(e)+' »')});
   if(H||B){if(m)m.style.pointerEvents='auto'; /* le bandeau du haut laisse passer le doigt, mais il cache bien ce qui glisse dessous */
    const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const p=n.parentElement;if(!n.data.trim()||!p||p.closest('script,style,svg')||!vis(p)||op(p)<.05)continue;const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects())if(r.width>2&&r.height>4&&r.top<H-3&&r.bottom>3&&vu(p,r.left+r.width/2,Math.max(1,Math.min(H-1,r.top+r.height/2)))){o.push('texte sous l\'heure ou la batterie « '+n.data.trim().slice(0,34)+' »');break}}
    document.querySelectorAll('button,a[href],input,select,textarea,summary,[role=button]').forEach(e=>{if(!vis(e)||getComputedStyle(e).pointerEvents==='none')return;const r=e.getBoundingClientRect();if(r.width<2||r.height<2)return;const x=r.left+r.width/2,y=r.top+r.height/2;
      if(y<H+6&&r.bottom>3&&vu(e,x,Math.max(1,Math.min(H-1,y))))o.push('bouton sous l\'heure ou la batterie « '+nom(e)+' »');
      if(r.bottom>innerHeight-B+4&&r.top<innerHeight-2&&vu(e,x,Math.min(innerHeight-1,Math.max(y,innerHeight-B+1)))){let q=e;while(q&&q!==document.body&&!/fixed|sticky/.test(getComputedStyle(q).position))q=q.parentElement;let k=e.parentElement;while(k&&k!==q&&!/auto|scroll/.test(getComputedStyle(k).overflowY))k=k.parentElement;
        if(q&&q!==document.body&&(k===q&&!/auto|scroll/.test(getComputedStyle(q).overflowY)||q===e))o.push('bouton sous la barre d\'accueil « '+nom(e)+' »')}});
    if(m)m.style.pointerEvents=mp}
   return [...new Set(o)]},
 /* on descend d'un écran (page) ou d'une feuille ; faux si on est déjà en bas */
 /* deux éléments posés l'un sur l'autre sans aucun espace : un bouton collé au trait, à la carte ou au texte suivant (0 à 2 px) */
 serre(){const R0=plein()||document.querySelector('main'),o=[],al=c=>{const m=c.match(/[\d.]+/g);return !m?0:m.length>3?+m[3]:1},
   fixe=e=>{for(let p=e;p&&p!==R0;p=p.parentElement)if(/fixed|sticky|absolute/.test(getComputedStyle(p).position))return true;return false},
   /* la partie visible seulement (null : cachée par un bloc qui coupe) ; ct, cb : bord du haut ou du bas coupé par une zone qui défile, donc pas un vrai bord */
   voit=(e,r)=>{let t=r.top,b=r.bottom,l=r.left,d=r.right;for(let p=e;p&&p!==R0;p=p.parentElement){const s=getComputedStyle(p);if(s.overflow==='visible')continue;const q=p.getBoundingClientRect();t=Math.max(t,q.top);b=Math.min(b,q.bottom);l=Math.max(l,q.left);d=Math.min(d,q.right)}return b-t<4||d-l<4?null:{top:t,bottom:b,left:l,right:d,width:d-l,height:b-t,ct:t>r.top+.5,cb:b<r.bottom-.5}},
   pc=document.querySelectorAll('.pcard'), /* carte postale penchée : mesurée droite */
   nom=e=>(e.id?'#'+e.id:'.'+[...e.classList].join('.'))+' « '+e.textContent.trim().replace(/\s+/g,' ').slice(0,28)+' »',B=[],T=[];
  pc.forEach(e=>e.style.setProperty('transform','none','important'));
  R0.querySelectorAll('*').forEach(e=>{if(e.closest('svg,[hidden],r-d')||!vis(e)||op(e)<.05||fixe(e))return;const s=getComputedStyle(e),q0=e.getBoundingClientRect(),z0=s.backgroundClip==='content-box'?['Left','Top','Right','Bottom'].map(k=>parseFloat(s['padding'+k])):[0,0,0,0],r0=new DOMRect(q0.x+z0[0],q0.y+z0[1],q0.width-z0[0]-z0[2],q0.height-z0[1]-z0[3]),r=r0.width<4||r0.height<4?null:voit(e.parentElement,r0);if(!r)return; /* r-d : compteur animé, un seul chiffre visible */
   const b=['Top','Right','Bottom','Left'].map(k=>parseFloat(s['border'+k+'Width'])>0&&s['border'+k+'Style']!=='none'&&al(s['border'+k+'Color'])>.05),p=al(s.backgroundColor)>.05||s.backgroundImage!=='none'||s.boxShadow!=='none'||b.every(x=>x);
   if(p||b[0]||b[2])B.push({e,r,p,h:(p||b[0])&&!r.ct,b:(p||b[2])&&!r.cb});
   for(const n of e.childNodes)if(n.nodeType===3&&n.data.trim()){const q=document.createRange();q.selectNodeContents(n);for(const z of q.getClientRects()){const v=z.width>4&&voit(e,z);if(v)T.push({e,r:v})}}});
  pc.forEach(e=>e.style.removeProperty('transform'));
  const lx=(a,b)=>Math.min(a.right,b.right)-Math.max(a.left,b.left);
  for(const a of B)for(const b of B){if(a===b||!a.b||!b.h||!(a.p||b.p)||a.e.contains(b.e)||b.e.contains(a.e)||a.e.className===b.e.className||a.e.parentElement===b.e.parentElement&&a.e.closest('.sp7ml'))continue;const d=b.r.top-a.r.bottom; /* .sp7ml : les traits d'un jour, un par cycle, dessinés serrés */if(d>-3&&d<3&&lx(a.r,b.r)>8)o.push('collés ('+d.toFixed(0)+' px) '+nom(a.e)+' et '+nom(b.e))}
  for(const t of T)for(const a of B){if(!a.p||a.e.contains(t.e)||t.e.contains(a.e))continue;
    /* texte sorti de sa case, posé sur un élément voisin (« 19:30 » sous la pastille d'un complément en texte 150 %) */
    if(lx(a.r,t.r)>1.5&&Math.min(a.r.bottom,t.r.bottom)-Math.max(a.r.top,t.r.top)>Math.min(t.r.height,a.r.height)*.5){o.push('texte posé sur un voisin ('+lx(a.r,t.r).toFixed(0)+' px) '+nom(t.e)+' et '+nom(a.e));continue}
    if(lx(a.r,t.r)<8)continue;const u=a.r.cb||t.r.ct?99:t.r.top-a.r.bottom,v=a.r.ct||t.r.cb?99:a.r.top-t.r.bottom,d=Math.abs(u)<Math.abs(v)?u:v;if(d>-3&&d<2.5)o.push('texte collé ('+d.toFixed(0)+' px) '+nom(t.e)+' et '+nom(a.e))}
  /* deux textes d'une même ligne qui se touchent ou se chevauchent, chacun dans sa case (« RécupérationSommeil 4 / 5 » à 320 px, texte 125 %) */
  for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],b=T[j];if(a.e===b.e||Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top)<Math.min(a.r.height,b.r.height)*.5)continue;
    const d=Math.max(a.r.left,b.r.left)-Math.min(a.r.right,b.r.right);if(d>=2.5||a.e.contains(b.e)||b.e.contains(a.e))continue;let c=a.e;while(!c.contains(b.e))c=c.parentElement;
    if(d<-2||/flex|grid/.test(getComputedStyle(c).display))o.push('textes qui se touchent ('+d.toFixed(0)+' px) '+nom(a.e)+' et '+nom(b.e))}
  return [...new Set(o)]},
 suite(){const b=feuille(),e=b||document.scrollingElement,a=e.scrollTop;e.scrollTop=a+(b?b.clientHeight:innerHeight)*.8;return e.scrollTop>a+4},
 /* police chargée aussi : la police de secours de cette machine est bien plus large que celle de l'appli */
 calme(){return document.fonts.status==='loaded'&&document.getAnimations().filter(a=>a.playState==='running'&&a.transitionProperty!=='stroke-dasharray'&&a.effect&&a.effect.getComputedTiming().iterations===1).length===0},
 cache(on){let s=document.getElementById('__sansTexte');if(on&&!s){s=document.createElement('style');s.id='__sansTexte';s.textContent='*,*::before,*::after{color:transparent!important;-webkit-text-fill-color:transparent!important;caret-color:transparent!important;text-shadow:none!important;transition:none!important;animation-play-state:paused!important}svg text,svg tspan{fill:transparent!important;stroke:transparent!important}::placeholder{color:transparent!important}*::selection{color:transparent!important;background:transparent!important}.snack,#toast{box-shadow:none!important}';/* l'ombre du message du bas (quelques secondes) n'est pas le fond du texte voisin ; le texte sélectionné a les couleurs du téléphone, pas celles de l'appli */document.head.appendChild(s)}else if(!on&&s)s.remove()}
}})();"""
MES=r"""async([b64,T])=>{const im=new Image();im.src='data:image/png;base64,'+b64;await im.decode();const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0);
 const lin=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},lum=(r,g,b)=>.2126*lin(r)+.7152*lin(g)+.0722*lin(b),o=[];
 for(const [l,t,w,h,col,k,fs,fw,txt,cl,nav] of T){
  if(nav==='btn'){const m=(x0,n)=>{const d=x.getImageData(x0,t,n,h).data,s=[0,0,0];for(let i=0;i<4*n*h;i++)if(i%4<3)s[i%4]+=d[i]/(n*h);return s},a=m(l,4),b=m(l+16,6),A=lum(...a),B=lum(...b),v=Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])>60?9:(Math.max(A,B)+.05)/(Math.min(A,B)+.05); /* couleur bien différente : on le voit, même à clarté égale */
   o.push([+v.toFixed(2),1.3,20,txt,cl,nav,col,1]);continue}
  if(l<0||t<0||l+w>c.width||t+h>c.height||w<2||h<2)continue;const m=col.match(/[\d.]+/g).map(Number),a=(m.length>3?m[3]:1)*k,D=x.getImageData(l,t,w,h).data,R=[];
  const pas=Math.max(1,Math.floor(w*h/400));for(let i=0;i<w*h;i+=pas){const r=D[4*i],g=D[4*i+1],b=D[4*i+2],L1=lum(m[0]*a+r*(1-a),m[1]*a+g*(1-a),m[2]*a+b*(1-a)),L2=lum(r,g,b);R.push((Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05))}
  R.sort((p,q)=>p-q);const v=R[Math.floor(R.length*.1)],gd=fs>=24||fs>=18.66&&fw>=700;o.push([+v.toFixed(2),gd?3:4.5,+fs.toFixed(1),txt,cl,nav,col,+a.toFixed(2)])}
 return o}"""
# des noms longs comme dans un vrai carnet (l'essai « nom de 60 lettres » vérifie l'extrême, celui-ci l'ordinaire)
NOMS={'Développé militaire':'Développé couché haltères prise neutre','Curl haltères':'Extension triceps à la poulie haute','Rowing haltère':'Rowing buste penché à la barre','Magnésium':'Magnésium bisglycinate 300','Poulet et riz':'Poulet rôti, riz basmati et haricots verts','Street et salle':'Programme street workout et salle','Jambes':'Bas du corps et gainage','Mes repères':'Mes repères techniques pour les tractions','100 tractions':'100 tractions par semaine en décembre'}
# des noms courts dont un mot est long (12 à 14 lettres) : en grand texte, il se coupait en deux au lieu de prendre la place des chiffres
MOTS={'Poulet et riz':'Pamplemousse vinaigrette','Pâtes bolognaise':'Champignons et concombres','Skyr':'Cacahuètes caramélisées','Magnésium':'Multivitamines électrolytes','Street et salle':'Hypertrophie préparatoire','Tirage':'Renforcement','Poussée':'Étirements respiratoires','Jambes':'Quadriceps ischiojambiers','Mes repères':'Performances personnelles','100 tractions':'Respirations quotidiennes','Curl haltères':'Rapprochements pectoraux','Rowing haltère':'Extensions unilatérales','Bench press':'Soulèvements australiens'}
def longs(d,noms):
    t=json.dumps(d,ensure_ascii=False)
    for x,y in noms.items():
        if '"%s"'%x not in t:raise SystemExit('nom absent des données d\'essai : '+x)
        t=t.replace('"%s"'%x,'"%s"'%y)
    d=json.loads(t);d['name']='Maximilien';return d
def encoche(c,g,haut=59,bas=34):
    """appli installée sur un iPhone à encoche : l'heure et la batterie se posent sur les 59 px du haut, la barre d'accueil sur les 34 px du bas"""
    c.new_cdp_session(g).send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':haut,'topMax':haut,'bottom':bas,'bottomMax':bas,'left':0,'leftMax':0,'right':0,'rightMax':0}})
# à l'heure d'une prise du carnet d'essai (19:30, puis 20 minutes), le rappel se poserait sur tous les écrans : noté comme déjà montré ; il a son propre écran, r-rappel
RAPPEL="()=>{spTick();const b=document.getElementById('sp7rb');if(b)b.remove()}"
def ouvre(b,th,w=390,h=844,**k):
    d=jeux.donnees('moyen');enc=k.pop('enc',0)
    n=k.pop('noms',0)
    if n:d=longs(d,MOTS if n==2 else NOMS)
    d.update(th=th,splash='off',**k);c=b.new_context(viewport={'width':w,'height':h},locale='fr-FR',reduced_motion='reduce',service_workers='block',has_touch=True,timezone_id='Europe/Paris')
    c.add_init_script("localStorage.setItem('carnet-seances',%s);['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'x'));localStorage.setItem('carnet-bkn',String(Date.now()));window.__noSum9=1;"%json.dumps(json.dumps(d))+("Object.defineProperty(navigator,'standalone',{value:true});" if enc else '')+"addEventListener('DOMContentLoaded',()=>{"+JS+"});")
    g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)[:160]))
    if enc:encoche(c,g)
    g.goto(U,wait_until='domcontentloaded');g.wait_for_function('()=>!!(window.__li&&window.__t9)');g.wait_for_timeout(300);g.mouse.click(5,5)   # un toucher passe l'écran de démarrage
    g.wait_for_function("()=>{const s=document.getElementById('splash');return !s||getComputedStyle(s).display==='none'}",timeout=9000)
    g.evaluate(RAPPEL);return c,g
PLEIN=('r-prenom','r-perso','r-bilan','r-installer','r-emporter','r-bonjour','r-plein','r-maj','r-minuteur','r-record','r-depart','r-emom','r-dernier','r-go','r-pause','r-fin','r-pyramide','r-rappel')   # plein écran : rien à faire défiler
def va(g,e):
    if e in RARES:return rare(g,e)
    f=g.evaluate("()=>{const n=document.querySelectorAll('#gsheet.open,#sheet.open').length;if(window.__dn)Date.now=__dn;const o=document.getElementById('tmo');if(o)o.style.animation='';['onb','bil','rec6','inst','hey','bkWarn','upd','sp7rb'].forEach(i=>{const x=document.getElementById(i);if(x)x.remove()});document.querySelectorAll('[data-seul]').forEach(x=>{x.style.visibility='';delete x.dataset.seul});const tm=[...document.querySelectorAll('[data-tm=stop]')].find(e=>e.checkVisibility());if(tm)tm.click();const a=document.getElementById('gsheet');if(a&&a.classList.contains('open'))a.click();const s=document.querySelector('#sheet.open');if(s){__t9.form=null;s.classList.remove('open');document.body.classList.remove('lock')}scrollTo(0,0);return n}")
    if f:g.wait_for_timeout(80)   # l'appli retire sa ligne d'historique (retour d'une page) : changer de page dans les 3 ms qui suivent serait annulé
    if e=='nouvelle':g.evaluate("()=>{location.hash='#accueil'}");g.wait_for_timeout(120);g.evaluate("()=>__t9.openForm(new Date().toLocaleDateString('sv-SE'))")
    elif e=='fiche':g.evaluate("()=>{location.hash='#stats'}");g.wait_for_timeout(200);g.evaluate("()=>exSheet('Tractions')")
    elif e=='testmax':
        g.evaluate("()=>{location.hash='#records'}");g.wait_for_timeout(150);g.evaluate("()=>{const b=document.querySelector('[data-tsta=ed]');if(b)b.click()}")
    else:g.evaluate("h=>{location.hash='#'+h}",e)
    g.wait_for_timeout(260)
    if e not in('nouvelle','fiche','testmax') and g.evaluate("location.hash")!='#'+e:raise SystemExit('écran inconnu : '+e+' (l\'appli est allée sur '+g.evaluate("location.hash")+')')
# états rares : les données d'essai ne les montrent pas d'elles-mêmes (v9.3 : douze textes trop pâles s'y cachaient)
RARES='r-prises r-semaine r-mois r-defis r-nonfaite r-recherche r-bravo r-prenom r-perso r-bilan r-installer r-emporter r-bonjour r-plein r-maj r-minuteur r-pastille r-record r-badge r-badges r-jour r-avert'.split()
TMO={'r-depart':'prep','r-emom':'work','r-dernier':'work last','r-go':'go','r-pause':'pause','r-fin':'fin','r-pyramide':'work'};RARES+=TMO;RARES+=['r-formats','r-choix','r-cycles','r-histo','r-semcal','r-rapport','r-comp','r-phrase','r-rappel','r-six']   # les états du minuteur (data-ph)
ETATS="""()=>{if(window.__rares)return;window.__rares=1;const S=__t9.S,j=k=>{const x=new Date();x.setDate(x.getDate()+k);return x.toLocaleDateString('sv-SE')},t=j(0),b=S.supp.list[0];
 S.supp.list=['Magnésium','Oméga 3','Vitamine D','Créatine','Zinc'].map((n,i)=>({...b,id:'s'+(i+1),n,tk:[{m:'s',t:''}],mode:i===4?'ponc':b.mode}));
 const R=spDay(t);['ok','late','skip'].forEach((e,i)=>{const it=R.find(r=>r.x.id==='s'+(i+1));if(it)spSet(t,it,e)}); /* prise, prise en retard, ignorée, à prendre, à la demande */
 S.chals.push({...S.chals[0],id:'c2',n:'Défi en pause',st:'pause'},{...S.chals[0],id:'c3',n:'Défi réussi',st:'done',dn:t});
 const P=S.plan;P.it=P.it.filter(i=>i.d>j(1));[['skip',0],['plan',-1],['plan',1]].forEach(([st,k],i)=>P.it.push({id:'z'+i,pid:'p1',tid:'t1',d:j(k),d0:j(k),st,sid:'',u:1,sn:{n:'Tirage',pl:'street',no:'Sans élan',ex:P.progs[0].ts[0].ex}}));__t9.save();spTick()}"""
# calendrier du mois : un cycle, une pause et un changement de dose, pour que chaque signe et sa légende soient mesurés
CYCLES="""()=>{const s=__t9.S.supp,j=k=>{const x=new Date();x.setDate(x.getDate()+k);return x.toLocaleDateString('sv-SE')},t=j(0),m=t.slice(0,8),L=s.list;window.__spl=JSON.stringify(L);
 L[1].mode='cyc';L[1].cy=[{f:L[1].d0,a:m+'05',on:6,off:4}];L[2].sus=[{a:m+'10',b:m+'13'}];L[3].dz=[{d:m+'15',q:2}]}"""
def touche(g,s):
    if not g.evaluate("s=>{const e=[...document.querySelectorAll(s)].find(b=>(window.__voir||Element.prototype.checkVisibility).call(b));if(!e)return 0;e.click();return 1}",s):raise RuntimeError('état introuvable, bouton absent : '+s)   # jamais mesurer un autre écran sans le dire
    g.wait_for_timeout(300)
def rare(g,e):
    g.evaluate(ETATS);va(g,{'r-prises':'complements','r-semaine':'complements','r-mois':'complements','r-defis':'records','r-nonfaite':'calendrier','r-jour':'calendrier','r-avert':'programmes','r-minuteur':'minuteurs','r-pastille':'minuteurs','r-formats':'nouvelle','r-choix':'nouvelle','r-cycles':'complements','r-histo':'complements','r-semcal':'calendrier','r-rapport':'stats','r-comp':'stats','r-phrase':'nutrition'}.get(e,'accueil'))
    if e in('r-semaine','r-mois'):
        if e=='r-mois':g.evaluate(CYCLES)
        touche(g,'[data-spt=cal]');touche(g,'[data-spcv=%s]'%('w' if e=='r-semaine' else 'm'))
        if e=='r-mois':g.evaluate("()=>{const n=document.querySelectorAll('.sp7lg span').length;if(n<7)throw new Error('légende incomplète : '+n);__t9.S.supp.list=JSON.parse(window.__spl)}")   # les écrans suivants gardent les cinq compléments simples
    elif e in('r-cycles','r-histo'):touche(g,'[data-spt=%s]'%('cyc' if e=='r-cycles' else 'hist'))
    elif e=='r-semcal':touche(g,'[data-cal=w]')
    elif e=='r-choix':touche(g,'#s9add')
    elif e=='r-six':g.evaluate("()=>{__t9.S.tabs.off=[];renderTabs()}")   # Carnet affiché en plus dans la barre du bas ; en dernier : la barre reste ainsi
    elif e in('r-rapport','r-comp'):g.evaluate("()=>bilSheet('m')" if e=='r-rapport' else "()=>cmpSheet('m')");g.wait_for_timeout(300)
    elif e=='r-phrase':   # Nutrition : la phrase comprise, à vérifier avant d'ajouter (trouvé : ce qui y était écrit en grand texte ne se lisait pas, « Cha/mpi/gno/ns », et « 12,6 » s'affichait « 1… »)
        touche(g,'[data-nt=meal]')   # Nutrition rouvre l'onglet vu en dernier (Repas ou Compléments)
        g.evaluate("()=>{document.getElementById('nt9in').value='250 g de champignons, 2 pamplemousses, 180 g de pâtes bolognaise, une banane, du riz'}");touche(g,'[data-nt9=go]')
        n=g.evaluate("()=>[document.querySelectorAll('.nt9r').length,document.querySelectorAll('.nt9r.need').length,document.querySelectorAll('.nt9e').length,document.querySelectorAll('.nt9q').length]")
        if n[0]!=5 or not(n[1] and n[2] and n[3]):raise RuntimeError('phrase : lignes, à préciser, estimations, questions = '+str(n))
    elif e=='r-rappel':   # rappel à l'écran, seul : dans l'appli il ne vient que dans les 20 minutes après l'heure d'une prise ; quatre compléments, l'un en reprise après une pause
        g.evaluate("""()=>{const j=k=>{const x=new Date();x.setDate(x.getDate()+k);return x.toLocaleDateString('sv-SE')},t=j(0),L=spDay(t),x=L[0].x;
          L[0]={...L[0],x:{...x,mode:'cyc',d0:j(-14),cy:[{f:j(-14),a:j(-14),on:7,off:7}]}};spBanner(t,L);if(L.length<4||!document.querySelector('#sp7rb.on small+small'))throw new Error('rappel incomplet');
          [...document.body.children].forEach(e=>{if(e.id!=='sp7rb'&&!/^(SCRIPT|STYLE)$/.test(e.tagName)){e.dataset.seul=1;e.style.visibility='hidden'}})}""")
    elif e=='r-defis':g.evaluate("()=>document.querySelector('.ch8c.st-pause').scrollIntoView({block:'center'})")
    elif e=='r-nonfaite':g.evaluate("()=>document.querySelector('.pl7card.st-skip').scrollIntoView({block:'center'})")
    elif e=='r-recherche':g.evaluate("()=>{fdOpen();const i=document.getElementById('fdQ');i.value='tra';i.dispatchEvent(new Event('input',{bubbles:true}))}");g.wait_for_timeout(250)
    elif e=='r-bravo':g.evaluate("()=>{window.__noSum9=0;const s=__t9.S.sessions.filter(s=>s.ex.length>1).pop();s9Sum(s,[{name:s.ex[0],v:30,prev:12,unit:'reps'}]);window.__noSum9=1}")
    elif e in('r-prenom','r-perso'):g.evaluate("n=>showOnb(n)",0 if e=='r-prenom' else 1)
    elif e=='r-bilan':g.evaluate("()=>{const d=new Date();d.setDate(0);showBilan(d.toLocaleDateString('sv-SE').slice(0,7))}");g.wait_for_timeout(1100)
    elif e=='r-installer':g.evaluate("()=>instShow()")
    elif e=='r-emporter':g.evaluate("()=>{instShow();instFin(1)}")   # iPhone : emporter ce qui est noté dans Safari vers l'appli installée
    elif e=='r-bonjour':g.evaluate("()=>showHello()")
    elif e=='r-plein':g.evaluate("()=>bkSaveFail({name:'QuotaExceededError'})")
    elif e=='r-maj':g.evaluate("()=>{const f=window.fetch;window.fetch=(u,o)=>/version/.test(u)?Promise.resolve({ok:true,json:async()=>({v:'99.0.0'})}):f(u,o);document.dispatchEvent(new Event('visibilitychange'))}");g.wait_for_selector('#upd')
    elif e in('r-minuteur','r-pastille'):
        g.evaluate("()=>document.querySelector('[data-rsec=\"90\"]').click()");g.wait_for_timeout(200)
        if e=='r-pastille':g.evaluate("()=>document.querySelector('[data-tm=min]').click()");g.wait_for_timeout(200)
    elif e=='r-formats':   # saisie : les quatre formats, avec des noms dont un mot est vraiment long
        g.evaluate("""()=>{const f=__t9.form;f.perf={};f.ex=[['Hyperextensions','max'],['Développé militaire','emom'],['Rétractions scapulaires','pyr'],['Mountain climbers',''],['Planche (gainage)','']].map(([x,fm])=>{f.perf[x]={s:1,r:5,kg:0,sec:0,fm,sets:[{r:5,kg:0,sec:0}]};return x});drawForm()}""")
    elif e in TMO:   # chaque état du minuteur a son fond : comme une appli fermée puis rouverte en plein minuteur, l'heure arrêtée sur l'état à mesurer
        g.evaluate("""e=>{window.__dn=window.__dn||Date.now;const n=__dn.call(Date),E={'r-emom':-65,'r-pause':-65,'r-fin':-181,'r-depart':8,'r-dernier':-57.5};
          const t=e==='r-pyramide'?{k:'pyr',steps:[1,2,3,2,1],name:'Tractions',i:1,phase:'work',end:0,rt:1,reps:1,ls:-1}:e==='r-go'?{k:'rest',end:n+1,total:90,lab:'Repos',next:'Ensuite : dips',ls:-1}:{k:'emom',n:3,iv:60,target:5,start:n+E[e]*1000,ls:-1,lr:1};
          if(e==='r-pause')t.pausedAt=n-2000;localStorage.setItem('carnet-tm',JSON.stringify({tm:t,run:{k:t.k,start:t.start||n-60000,name:t.name||'',steps:t.steps||null,n:t.n||0,iv:t.iv||0,target:t.target||0,ex:'Tractions'},full:true,at:n}));
          Date.now=()=>n;if(!tmRestore())throw new Error('minuteur non repris');Date.now=()=>n+2}""",e);g.wait_for_timeout(700)
        if e=='r-dernier':g.evaluate("()=>document.getElementById('tmo').style.setProperty('animation','lastp 1s -.5s infinite paused','important')")   # le rouge le plus vif, arrêté
        v=g.evaluate("document.getElementById('tmo').dataset.ph")
        if v!=TMO[e]:raise RuntimeError('minuteur : état %s au lieu de %s'%(v,TMO[e]))
    elif e=='r-jour':g.evaluate("()=>{const S=__t9.S,s=S.sessions[S.sessions.length-1];s.date=new Date().toLocaleDateString('sv-SE');s.types=['classique','pyramide','emom','controle','explo','force'];__t9.save();render();document.querySelector('#detail .stickers').scrollIntoView({block:'center'})}")   # une journée avec les six types
    elif e=='r-avert':touche(g,'[data-pla=new]');touche(g,'.sheet.open [data-pla=addt]');g.evaluate("()=>document.querySelector('.pl7warn').scrollIntoView({block:'center'})")
    elif e=='r-record':g.evaluate("()=>{celebrate('Développé militaire',142.5,'kg',137.5)}");g.wait_for_timeout(1300)
    elif e in('r-badge','r-badges'):   # l'écran « Nouveau badge », pin's déjà épinglé ; puis plusieurs badges d'un coup
        g.evaluate("([un])=>{const K=badgeList().filter(b=>b.on).map(b=>b.k);__t9.S.anim='os';window.matchMedia=(f=>q=>/reduced-motion/.test(q)?{matches:true,addEventListener(){},addListener(){}}:f.call(window,q))(window.matchMedia);bdgShow(un?['3L']:K,null,1,'Grâce à ce que tu as déjà noté')}",[e=='r-badge'])
    g.wait_for_timeout(260)
def prise(g,m,att=0):
    T=g.evaluate('__li.textes()');g.evaluate('__li.cache(1)')
    if att:g.wait_for_timeout(att)
    sh=g.screenshot();g.evaluate('__li.cache(0)');return m.evaluate(MES,[base64.b64encode(sh).decode(),T])
def calme(g):
    """attend la fin des animations d'entrée (un badge mesuré en plein mouvement paraît minuscule)"""
    for _ in range(25):
        if g.evaluate('__li.calme()'):break
        g.wait_for_timeout(60)
def mesure(g,m,pas=8):
    """contraste et taille de chaque texte, en descendant l'écran ou la feuille : [(mesuré, minimum, taille, texte, classe, badge, couleur, opacité)]"""
    out=[]
    for _ in range(pas):   # une fois les animations d'entrée finies
        calme(g);R=prise(g,m)
        if any(x[0]<x[1]-.05 for x in R):g.wait_for_timeout(150);R=prise(g,m,150)   # photo prise avant la fin du dessin (texte pas encore caché, lu sur lui-même) : un vrai défaut est encore là à la 2e
        out+=R
        if not g.evaluate('__li.suite()'):break
        g.wait_for_timeout(90)
    return out
def theme(a):
    th,ecrans=a;out=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH);c,g=ouvre(b,th,393,852,enc=1);m=b.new_context().new_page()   # appli installée, iPhone à encoche : le haut de la page est plus grand et l'heure du téléphone s'y pose
        c2,g2=ouvre(b,th);HAUT=[e for e in ecrans if e in ECRANS and e not in('nouvelle','fiche','testmax')]   # puis le haut de chaque page sans encoche (Android, navigateur)
        for g,e,pas in [(g,e,1 if e in PLEIN else 8) for e in ecrans]+[(g2,e,1) for e in HAUT]:
            va(g,e);calme(g);P=g.evaluate('__li.petits()')
            for v,mini,fs,t,cl,nav,col,al in mesure(g,m,pas):
                if v<mini-.05:out.append((e,'contraste','%.2f (il faut %s) « %s » .%s %.0f px %s'%(v,mini,t,cl[:40],fs,col+('' if al==1 else ' × %.2f'%al)),v))
                if fs<10.95 and nav!='pin':out.append((e,'petit texte','%.1f px « %s » .%s'%(fs,t,cl[:40]),fs))
            for t in P:out.append((e,'petit bouton',t,0))
            for t in g.er:out.append((e,'erreur',t,0))
            g.er.clear()
        b.close()
    return th,out
# un nom d'exercice de 60 lettres sans espace, partout où un nom peut s'afficher
LONG="""N=>{addExercise(N);const S=__t9.S,t=new Date().toLocaleDateString('sv-SE'),s=S.sessions[S.sessions.length-1];s.ex.push(N);s.perf[N]={s:2,r:9,sets:[{r:9},{r:8}]};s.date=t;
 S.recs.push({id:'zz',name:N,unit:'reps',hist:[{d:'2026-01-01',v:7},{d:t,v:9}]});(S.goals=S.goals||[]).push({id:'zg',ex:N,name:N,unit:'reps',target:12});(S.chals=S.chals||[]).push({id:'zc',n:N,k:'reps',x:N,tgt:20,d0:t,st:'on',u:1});__t9.save()}"""
# un mot technique, ou en anglais une virgule française (« 52,5 kg »), quelque part à l'écran, dans un texte lu à voix haute ou dans un champ
TEXTE="""en=>{const o=new Set(),w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),R=en?/\\d,\\d{1,2}(?!\\d)|undefined|NaN|\\[object|Infinity/:/undefined|NaN|\\[object|Infinity/;let n;
 while(n=w.nextNode()){const e=n.parentElement;if(!e||e.closest('script,style,noscript,template,#splash')||!e.checkVisibility())continue;if(R.test(n.nodeValue))o.add('texte : '+n.nodeValue.trim().slice(0,60))}
 document.querySelectorAll('[aria-label],[title],[placeholder]').forEach(e=>{for(const a of['aria-label','title','placeholder']){const v=e.getAttribute(a)||'';if(R.test(v))o.add('texte lu : '+v.slice(0,60))}});
 document.querySelectorAll('input').forEach(e=>{if(R.test(e.value))o.add('champ : '+e.value.slice(0,40))});return [...o].slice(0,5)}"""
def largeur(a):
    w,h,k,ecrans=a;out=[];k=dict(k);long=k.pop('nomlong',0);th=k.pop('th','minimal');noms=k.get('noms',0)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH);c,g=ouvre(b,th,w,h,**k)
        if long:g.evaluate(LONG,'W'*60)
        for e in ecrans:
            va(g,e)
            if noms and e=='accueil':g.evaluate("t=>document.querySelector('.h72t .kick').textContent=t",'Wednesday 23 September' if k.get('lang')=='en' else 'mercredi 23 septembre')   # la date la plus longue de l'année
            L=g.evaluate('__li.large()')+g.evaluate('__li.serre()')+g.evaluate('__li.atteint()')+g.evaluate('__li.encoche()')
            if L:out.append((e,'dépasse',' · '.join(L),0))
            for z in g.evaluate(TEXTE,k.get('lang')=='en'):out.append((e,'écriture',z,0))
        b.close()
    return ' '.join(map(str,['%d px'%w]+[th]*(th!='minimal')+[v for x,v in k.items() if x not in('noms','enc')]+['encoche']*k.get('enc',0)+['noms longs']*(noms==1)+['mots longs']*(noms==2)+['nom de 60 lettres']*long)),out
def lance(themes=THEMES,ecrans=ECRANS,n=4,larg=True):
    with ProcessPoolExecutor(n) as ex:
        A=[ex.submit(theme,(t,ecrans)) for t in themes]
        if larg:A+=[ex.submit(largeur,x) for x in ((320,568,{'th':'ete'},ecrans),(320,568,{'lang':'en'},ecrans),(375,667,{},ecrans),(375,667,{'lang':'en','th':'automne'},ecrans),(375,667,{'fsz':1.5},ecrans),(320,568,{'fsz':1.25,'lang':'en'},ecrans),(320,568,{'fsz':1.5,'noms':2},ecrans),(390,844,{'fsz':1.25,'noms':2,'th':'hiver'},ecrans),(375,667,{'th':'hiver'},ecrans),(375,667,{'th':'printemps','fsz':1.5},ecrans),(375,667,{'nomlong':1},ecrans),(375,667,{'noms':1},ecrans),(320,568,{'noms':1,'lang':'en'},ecrans),(360,740,{'noms':1,'fsz':1.25,'th':'automne'},ecrans),(390,844,{'noms':1,'fsz':1.5,'lang':'en'},ecrans),(360,740,{'th':'hiver'},ecrans),(360,640,{'lang':'en','th':'printemps'},ecrans),
            (393,852,{'enc':1,'th':'hiver'},ecrans),(430,932,{'enc':1,'th':'ete','fsz':1.5},ecrans),(375,812,{'enc':1,'th':'automne','lang':'en','noms':1},ecrans),(430,932,{'enc':1,'th':'printemps','noms':1},ecrans))]
        return [f.result() for f in A]
if __name__=='__main__':
    a=sys.argv[1:];th=[x for x in a if x in THEMES] or THEMES;ec=[x for x in a if x in ECRANS+RARES] or ECRANS+RARES;t=time.time();G={}
    for q,L in lance(th,ec,larg=not a or 'larg' in a):
        for e,k,m,v in L:G.setdefault((k,e,m if k!='contraste' else m.split('«',1)[-1]),[]).append((q,m,v))
    for (k,e,_),L in sorted(G.items(),key=lambda x:(x[0][0],x[0][1])):print('  ✗ %-12s %-11s %s   [%s]'%(k,e,min(L,key=lambda x:x[2])[1],', '.join(dict.fromkeys(x[0] for x in L))))
    print('LISIBLE :',len(th),'thèmes,',len(ec),'écrans,',len(G),'problème(s), %.0f s'%(time.time()-t));sys.exit(1 if G else 0)
