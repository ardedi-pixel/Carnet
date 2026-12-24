#!/usr/bin/env python3
"""Lisibilité mesurée : ouvre chaque écran dans chaque thème et mesure sur l'image réellement affichée (pas seulement dans le code).
  python3 dev/tools/copie.py python3 dev/tools/lisible.py                tous les thèmes, tous les écrans et les états rares (3 min)
  python3 dev/tools/copie.py python3 dev/tools/lisible.py nuit stats     seulement ce thème et cet écran
Vérifié : contraste de chaque texte avec ce qui est derrière lui (WCAG AA : 4,5 ; 3 pour un grand texte), texte de moins de 11 px,
bouton de moins de 24 px (WCAG 2.2 AA), bouton principal confondu avec le fond, champ resté avec le style du navigateur, rien qui dépasse en largeur (page, feuille, carte ou bouton), titre tronqué, mot coupé, texte sous un bouton voisin ou onglets collés, à 320 et 375 px, en français et en anglais, en très grand texte, ni avec un nom d'exercice de 60 lettres.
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
ECRANS='accueil calendrier programmes nutrition complements carnet mesures stats records skills minuteurs exercices preparation ressources reglages nouvelle fiche testmax'.split()
JS=r"""window.__li=(()=>{
const voir=window.__voir||Element.prototype.checkVisibility; /* robot.py --tel iphone la retire à l'appli, l'outil en garde une copie */
const vis=e=>{const s=getComputedStyle(e);return s.visibility!=='hidden'&&s.display!=='none'&&voir.call(e)}; /* checkVisibility : écarte aussi ce qui est replié (<details> fermé) */
const feuille=()=>document.querySelector('#gsheet.open .box')||document.querySelector('#sheet.open .box');
const poignee=t=>{const f=feuille();return !!f&&f.scrollTop>0&&t<f.getBoundingClientRect().top+18}; /* bande de la poignée (::before collé en haut de la feuille) */
const colle=(l,t,w,h,e)=>poignee(t)||[[.5,.5],[.5,.04],[.5,.96],[.03,.5],[.97,.5]].some(([x,y])=>{for(let p=document.elementFromPoint(l+w*x,t+h*y);p&&!p.contains(e);p=p.parentElement)if(/sticky|fixed/.test(getComputedStyle(p).position))return true;return false}); /* à moitié sous une barre collée (pied de feuille) : se lit en faisant défiler */
const op=e=>{let o=1;for(;e&&e!==document.documentElement;e=e.parentElement)o*=+getComputedStyle(e).opacity;return o};
const rac=()=>feuille()||document.body;
return {
 textes(){const b=rac(),box=feuille(),br=box&&box.getBoundingClientRect(),o=[],
   /* barre du bas (et son décor, 14 px au-dessus), bandeau du haut, bouton + : le texte qui glisse dessous se lit en faisant défiler */
   P=box?[]:[...document.querySelectorAll('nav.tabs,#mini.on,.fab,#fab,.snack,#toast.on,#pwaBar')].filter(e=>e.getClientRects().length&&vis(e)).map(e=>[e,e.getBoundingClientRect(),e.matches('nav.tabs')?14:0]),
   w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);let n;
  while(n=w.nextNode()){const t=n.data.trim(),e=n.parentElement;if(!/[\p{L}\p{N}]/u.test(t)||!e||e.closest('script,style,[hidden]')||!vis(e))continue;
   if(e.closest('button:disabled,[aria-disabled=true],.off,.day.out,.sp7mc.out,.pin:not(.on)'))continue; /* inactif : jour d'un autre mois, badge pas encore gagné */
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
  return o},
 petits(){const o=[];rac().querySelectorAll('button,select,summary,[role=button],input:not([type=hidden]):not([type=file])').forEach(e=>{if(!vis(e)||e.closest('[hidden]')||e.disabled)return;const r=e.getBoundingClientRect();if(r.width<2||r.height<2)return;
   let w=r.width,h=r.height;const a=getComputedStyle(e,'::after');if(a.content!=='none'&&a.position==='absolute'){const f=x=>parseFloat(x)||0;w=Math.max(w,w-f(a.left)-f(a.right));h=Math.max(h,h-f(a.top)-f(a.bottom))}
   const lab=e.closest('label');if(lab){const q=lab.getBoundingClientRect();w=Math.max(w,q.width);h=Math.max(h,q.height)}
   if(w<23.5||h<23.5)o.push((e.className||e.tagName)+' « '+(e.getAttribute('aria-label')||e.textContent.trim()).slice(0,30)+' » '+Math.round(w)+'×'+Math.round(h))});return [...new Set(o)]},
 large(){const W=screen.width,P=Math.max(innerWidth,document.documentElement.scrollWidth),o=[],b=feuille(); /* innerWidth s'agrandit avec la page (Chrome Android) */
   rac().querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=file]):not([type=color]),select,textarea,button').forEach(e=>{const s=getComputedStyle(e);if(vis(e)&&e.getClientRects().length&&+s.opacity>.01&&/inset|outset/.test(s.borderTopStyle)&&parseFloat(s.borderTopWidth))o.push('style du navigateur, pas celui de l\'appli : '+(e.id||e.className||e.tagName))});
   if(P>W+1)o.push('page plus large que l\'écran : '+P+' px pour '+W);if(b&&b.scrollWidth>b.clientWidth+1)o.push('feuille '+b.scrollWidth+' px pour '+b.clientWidth);
   if(o.length)rac().querySelectorAll('*').forEach(e=>{if(o.length<4&&vis(e)&&!e.closest('svg')&&!e.children.length&&e.getBoundingClientRect().right>W+1)o.push((e.className||e.tagName)+' « '+e.textContent.trim().slice(0,30)+' »')});
   /* texte plus large que son bouton ou sa carte (premier parent qui a un fond ou un bord) : il touche le voisin, ou il est coupé */
   const fond=e=>{const s=getComputedStyle(e);return e.tagName==='BUTTON'||!/^(transparent|rgba\(.*, 0\))$/.test(s.backgroundColor)||s.backgroundImage!=='none'||parseFloat(s.borderRightWidth)>0&&!/, 0\)$/.test(s.borderRightColor)},w=document.createTreeWalker(rac(),NodeFilter.SHOW_TEXT);let n;
   while(n=w.nextNode()){const p=n.parentElement;if(!n.data.trim()||!p||p.closest('svg,script,style,option,nav.tabs,.pin')||!vis(p)||getComputedStyle(p).opacity==='0')continue;let c=p,k=0;
     for(;c&&c!==document.body;c=c.parentElement){const s=getComputedStyle(c);if(s.position==='absolute'||s.position==='fixed'||s.textOverflow==='ellipsis'||s.overflowX!=='visible'&&!fond(c)){k=1;break}if(fond(c)){break}}
     if(k||!c||c===document.body)continue;const r=c.getBoundingClientRect(),g=document.createRange();g.selectNodeContents(n);if(r.width<2)continue;
     if([...g.getClientRects()].some(q=>q.width>1&&(q.right>r.right+.5||q.left<r.left-.5)))o.push('sort de '+(c.id?'#'+c.id:'.'+(c.className||c.tagName).toString().split(' ')[0])+' « '+n.data.trim().slice(0,30)+' »')}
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
     if(l<Math.min(parseFloat(getComputedStyle(e).maxWidth)||1e9,p.clientWidth-parseFloat(s.paddingLeft)-parseFloat(s.paddingRight)-v)-1)o.push('titre coupé en deux « '+e.textContent.trim().slice(0,30)+' »')});
   /* v9.3, trouvé à l'œil en très grand texte : titre d'écran tronqué (« Complémen… »), mot coupé au milieu (« Decemb/er »), texte caché sous un bouton voisin, onglets qui se touchent */
   const plage=(x,i,j)=>{const g=document.createRange();if(j)g.setStart(x,i),g.setEnd(x,j);else g.selectNodeContents(x);return g},R0=rac(),h1=document.getElementById('hello');
   if(!b&&h1&&vis(h1)&&plage(h1).getBoundingClientRect().width>h1.getBoundingClientRect().width+.05)o.push('titre tronqué « '+h1.textContent.trim().slice(0,30)+' »');
   if(!b){const L=[...document.querySelectorAll('nav.tabs a span')].filter(vis).map(e=>plage(e).getBoundingClientRect());L.forEach((q,i)=>{if(i&&q.left-L[i-1].right<3)o.push('onglets du bas collés : '+[...document.querySelectorAll('nav.tabs a span')].filter(vis).slice(i-1,i+1).map(e=>e.textContent).join(' / '))})}
   const coupe=(e,q)=>{let l=q.left,r=q.right,t=q.top,m=q.bottom;for(let p=e;p&&p!==R0;p=p.parentElement){const s=getComputedStyle(p);if(/fixed|sticky|absolute/.test(s.position))return null;if(s.overflowX!=='visible'||s.overflowY!=='visible'){const z=p.getBoundingClientRect();l=Math.max(l,z.left);r=Math.min(r,z.right);t=Math.max(t,z.top);m=Math.min(m,z.bottom)}}return r-l>1&&m-t>1?{l,r,t,m}:null},
     peint=e=>{const s=getComputedStyle(e);return e.tagName!=='BUTTON'&&fond(e)||!/^(transparent|rgba\(.*, 0\))$/.test(s.backgroundColor)||s.backgroundImage!=='none'||parseFloat(s.borderRightWidth)>0&&!/, 0\)$/.test(s.borderRightColor)}, /* un lien sans fond ne cache rien : seule sa zone de toucher déborde */
     BT=[...R0.querySelectorAll('button,.btn,select,input:not([type=hidden])')].filter(e=>vis(e)&&peint(e)&&!e.closest('nav.tabs,svg')).map(e=>[e,coupe(e,e.getBoundingClientRect())]).filter(x=>x[1]),w2=document.createTreeWalker(R0,NodeFilter.SHOW_TEXT);
   while(n=w2.nextNode()){const p=n.parentElement;if(!n.data.trim()||!p||p.closest('svg,script,style,option,nav.tabs,.day,.pin')||!vis(p))continue;const Q=[...plage(n).getClientRects()].filter(q=>q.width>1&&q.height>4);
     if(Q.length>1&&getComputedStyle(p).hyphens!=='auto')for(const m of n.data.matchAll(/(?<![\p{L}\d])[\p{L}\d]{4,14}(?![\p{L}\d])/gu)){const q0=n.data.slice(0,m.index).match(/\S*$/)[0].length+m[0].length+n.data.slice(m.index+m[0].length).match(/^\S*/)[0].length;if(q0>24)continue; /* suite sans espace (adresse, texte collé) : la couper est le seul moyen */
       const z=[...plage(n,m.index,m.index+m[0].length).getClientRects()].filter(q=>q.width>1);if(z.length>1&&Math.abs(z[0].top-z[z.length-1].top)>4){o.push('mot coupé « '+m[0]+' »');break}}
     for(const q of Q){const c=coupe(p,q);if(!c)continue;const x=BT.find(([e,z])=>!e.contains(p)&&!p.contains(e)&&Math.min(z.r,c.r)-Math.max(z.l,c.l)>3&&Math.min(z.m,c.m)-Math.max(z.t,c.t)>(q.height)*.5);if(x){o.push('texte caché « '+n.data.trim().slice(0,30)+' » sous le bouton « '+(x[0].textContent.trim()||x[0].getAttribute('aria-label')||x[0].id).slice(0,20)+' »');break}}}
   return o},
 /* on descend d'un écran (page) ou d'une feuille ; faux si on est déjà en bas */
 suite(){const b=feuille(),e=b||document.scrollingElement,a=e.scrollTop;e.scrollTop=a+(b?b.clientHeight:innerHeight)*.8;return e.scrollTop>a+4},
 /* police chargée aussi : la police de secours de cette machine est bien plus large que celle de l'appli */
 calme(){return document.fonts.status==='loaded'&&document.getAnimations().filter(a=>a.playState==='running'&&a.transitionProperty!=='stroke-dasharray'&&a.effect&&a.effect.getComputedTiming().iterations===1).length===0},
 cache(on){let s=document.getElementById('__sansTexte');if(on&&!s){s=document.createElement('style');s.id='__sansTexte';s.textContent='*,*::before,*::after{color:transparent!important;-webkit-text-fill-color:transparent!important;caret-color:transparent!important;transition:none!important;animation-play-state:paused!important}svg text,svg tspan{fill:transparent!important;stroke:transparent!important}::placeholder{color:transparent!important}';document.head.appendChild(s)}else if(!on&&s)s.remove()}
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
def ouvre(b,th,w=390,h=844,**k):
    d=jeux.donnees('moyen');d.update(th=th,splash='off',**k);c=b.new_context(viewport={'width':w,'height':h},locale='fr-FR',reduced_motion='reduce',service_workers='block',has_touch=True,timezone_id='Europe/Brussels')
    c.add_init_script("localStorage.setItem('carnet-seances',%s);['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'x'));localStorage.setItem('carnet-bkn',String(Date.now()));window.__noSum9=1;"%json.dumps(json.dumps(d))+"addEventListener('DOMContentLoaded',()=>{"+JS+"});")
    g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)[:160]));g.goto(U,wait_until='domcontentloaded');g.wait_for_function('window.__li&&window.__t9');g.wait_for_timeout(300);g.mouse.click(5,5)   # un toucher passe l'écran de démarrage
    g.wait_for_function("()=>{const s=document.getElementById('splash');return !s||getComputedStyle(s).display==='none'}",timeout=9000);return c,g
PLEIN=('r-prenom','r-perso','r-bilan','r-installer','r-bonjour','r-plein','r-maj','r-minuteur','r-record')   # plein écran : rien à faire défiler
def va(g,e):
    if e in RARES:return rare(g,e)
    g.evaluate("()=>{['onb','bil','rec6','inst','hey','bkWarn','upd'].forEach(i=>{const x=document.getElementById(i);if(x)x.remove()});const tm=[...document.querySelectorAll('[data-tm=stop]')].find(e=>e.checkVisibility());if(tm)tm.click();const a=document.getElementById('gsheet');if(a&&a.classList.contains('open'))a.click();const s=document.querySelector('#sheet.open');if(s){__t9.form=null;s.classList.remove('open');document.body.classList.remove('lock')}scrollTo(0,0)}")
    if e=='nouvelle':g.evaluate("()=>{location.hash='#accueil'}");g.wait_for_timeout(120);g.evaluate("()=>__t9.openForm(new Date().toISOString().slice(0,10))")
    elif e=='fiche':g.evaluate("()=>{location.hash='#stats'}");g.wait_for_timeout(200);g.evaluate("()=>exSheet('Tractions')")
    elif e=='testmax':
        g.evaluate("()=>{location.hash='#records'}");g.wait_for_timeout(150);g.evaluate("()=>{const b=document.querySelector('[data-tsta=ed]');if(b)b.click()}")
    else:g.evaluate("h=>{location.hash='#'+h}",e)
    g.wait_for_timeout(260)
    if e not in('nouvelle','fiche','testmax') and g.evaluate("location.hash")!='#'+e:raise SystemExit('écran inconnu : '+e+' (l\'appli est allée sur '+g.evaluate("location.hash")+')')
# états rares : les données d'essai ne les montrent pas d'elles-mêmes (v9.3 : douze textes trop pâles s'y cachaient)
RARES='r-prises r-semaine r-mois r-defis r-nonfaite r-recherche r-bravo r-prenom r-perso r-bilan r-installer r-bonjour r-plein r-maj r-minuteur r-pastille r-record r-jour r-avert'.split()
ETATS="""()=>{if(window.__rares)return;window.__rares=1;const S=__t9.S,j=k=>{const x=new Date();x.setDate(x.getDate()+k);return x.toLocaleDateString('sv-SE')},t=j(0),b=S.supp.list[0];
 S.supp.list=['Magnésium','Oméga 3','Vitamine D','Créatine','Zinc'].map((n,i)=>({...b,id:'s'+(i+1),n,tk:[{m:'s',t:''}],mode:i===4?'ponc':b.mode}));
 const R=spDay(t);['ok','late','skip'].forEach((e,i)=>{const it=R.find(r=>r.x.id==='s'+(i+1));if(it)spSet(t,it,e)}); /* prise, prise en retard, ignorée, à prendre, à la demande */
 S.chals.push({...S.chals[0],id:'c2',n:'Défi en pause',st:'pause'},{...S.chals[0],id:'c3',n:'Défi réussi',st:'done',dn:t});
 const P=S.plan;P.it=P.it.filter(i=>i.d>j(1));[['skip',0],['plan',-1],['plan',1]].forEach(([st,k],i)=>P.it.push({id:'z'+i,pid:'p1',tid:'t1',d:j(k),d0:j(k),st,sid:'',u:1,sn:{n:'Tirage',pl:'street',no:'Sans élan',ex:P.progs[0].ts[0].ex}}));__t9.save()}"""
def touche(g,s):
    if not g.evaluate("s=>{const e=[...document.querySelectorAll(s)].find(b=>(window.__voir||Element.prototype.checkVisibility).call(b));if(!e)return 0;e.click();return 1}",s):raise RuntimeError('état introuvable, bouton absent : '+s)   # jamais mesurer un autre écran sans le dire
    g.wait_for_timeout(300)
def rare(g,e):
    g.evaluate(ETATS);va(g,{'r-prises':'complements','r-semaine':'complements','r-mois':'complements','r-defis':'records','r-nonfaite':'calendrier','r-jour':'calendrier','r-avert':'programmes','r-minuteur':'minuteurs','r-pastille':'minuteurs'}.get(e,'accueil'))
    if e in('r-semaine','r-mois'):touche(g,'[data-spt=cal]');touche(g,'[data-spcv=%s]'%('w' if e=='r-semaine' else 'm'))
    elif e=='r-defis':g.evaluate("()=>document.querySelector('.ch8c.st-pause').scrollIntoView({block:'center'})")
    elif e=='r-nonfaite':g.evaluate("()=>document.querySelector('.pl7card.st-skip').scrollIntoView({block:'center'})")
    elif e=='r-recherche':g.evaluate("()=>{fdOpen();const i=document.getElementById('fdQ');i.value='tra';i.dispatchEvent(new Event('input',{bubbles:true}))}");g.wait_for_timeout(250)
    elif e=='r-bravo':g.evaluate("()=>{window.__noSum9=0;const s=__t9.S.sessions.filter(s=>s.ex.length>1).pop();s9Sum(s,[{name:s.ex[0],v:30,prev:12,unit:'reps'}]);window.__noSum9=1}")
    elif e in('r-prenom','r-perso'):g.evaluate("n=>showOnb(n)",0 if e=='r-prenom' else 1)
    elif e=='r-bilan':g.evaluate("()=>{const d=new Date();d.setDate(0);showBilan(d.toLocaleDateString('sv-SE').slice(0,7))}");g.wait_for_timeout(1100)
    elif e=='r-installer':g.evaluate("()=>instShow()")
    elif e=='r-bonjour':g.evaluate("()=>showHello()")
    elif e=='r-plein':g.evaluate("()=>bkSaveFail({name:'QuotaExceededError'})")
    elif e=='r-maj':g.evaluate("()=>{const f=window.fetch;window.fetch=(u,o)=>/version/.test(u)?Promise.resolve({ok:true,json:async()=>({v:'99.0.0'})}):f(u,o);document.dispatchEvent(new Event('visibilitychange'))}");g.wait_for_selector('#upd')
    elif e in('r-minuteur','r-pastille'):
        g.evaluate("()=>document.querySelector('[data-rsec=\"90\"]').click()");g.wait_for_timeout(200)
        if e=='r-pastille':g.evaluate("()=>document.querySelector('[data-tm=min]').click()");g.wait_for_timeout(200)
    elif e=='r-jour':g.evaluate("()=>{const S=__t9.S,s=S.sessions[S.sessions.length-1];s.date=new Date().toLocaleDateString('sv-SE');s.types=['classique','pyramide','emom','controle','explo','force'];__t9.save();render();document.querySelector('#detail .stickers').scrollIntoView({block:'center'})}")   # une journée avec les six types
    elif e=='r-avert':touche(g,'[data-pla=new]');touche(g,'.sheet.open [data-pla=addt]');g.evaluate("()=>document.querySelector('.pl7warn').scrollIntoView({block:'center'})")
    elif e=='r-record':g.evaluate("()=>{celebrate('Tractions',14,'reps',13)}");g.wait_for_timeout(1300)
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
        b=p.chromium.launch(executable_path=CH);c,g=ouvre(b,th);m=b.new_context().new_page()
        for e in ecrans:
            va(g,e);calme(g);P=g.evaluate('__li.petits()')
            for v,mini,fs,t,cl,nav,col,al in mesure(g,m,1 if e in PLEIN else 8):
                if v<mini-.05:out.append((e,'contraste','%.2f (il faut %s) « %s » .%s %.0f px %s'%(v,mini,t,cl[:40],fs,col+('' if al==1 else ' × %.2f'%al)),v))
                if fs<10.95 and nav!='pin':out.append((e,'petit texte','%.1f px « %s » .%s'%(fs,t,cl[:40]),fs))
            for t in P:out.append((e,'petit bouton',t,0))
            for t in g.er:out.append((e,'erreur',t,0))
            g.er.clear()
        b.close()
    return th,out
# un nom d'exercice de 60 lettres sans espace, partout où un nom peut s'afficher
LONG="""N=>{const S=__t9.S,t=new Date().toLocaleDateString('sv-SE'),s=S.sessions[S.sessions.length-1];s.ex.push(N);s.perf[N]={s:2,r:9,sets:[{r:9},{r:8}]};s.date=t;
 S.recs.push({id:'zz',name:N,unit:'reps',hist:[{d:'2026-01-01',v:7},{d:t,v:9}]});(S.goals=S.goals||[]).push({id:'zg',ex:N,name:N,unit:'reps',target:12});(S.chals=S.chals||[]).push({id:'zc',n:N,k:'reps',x:N,tgt:20,d0:t,st:'on',u:1});__t9.save()}"""
def largeur(a):
    w,h,k,ecrans=a;out=[];k=dict(k);long=k.pop('nomlong',0);th=k.pop('th','minimal')
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH);c,g=ouvre(b,th,w,h,**k)
        if long:g.evaluate(LONG,'W'*60)
        for e in ecrans:
            va(g,e);L=g.evaluate('__li.large()')
            if L:out.append((e,'dépasse',' · '.join(L),0))
        b.close()
    return ' '.join(map(str,['%d px'%w]+[th]*(th!='minimal')+list(k.values())+['nom de 60 lettres']*long)),out
def lance(themes=THEMES,ecrans=ECRANS,n=4,larg=True):
    with ProcessPoolExecutor(n) as ex:
        A=[ex.submit(theme,(t,ecrans)) for t in themes]
        if larg:A+=[ex.submit(largeur,x) for x in ((320,568,{},ecrans),(320,568,{'lang':'en'},ecrans),(375,667,{},ecrans),(375,667,{'lang':'en'},ecrans),(375,667,{'fsz':1.5},ecrans),(320,568,{'fsz':1.25,'lang':'en'},ecrans),(320,568,{'fsz':1.5},ecrans),(375,667,{'th':'hiver'},ecrans),(375,667,{'th':'printemps','fsz':1.5},ecrans),(375,667,{'nomlong':1},ecrans))]
        return [f.result() for f in A]
if __name__=='__main__':
    a=sys.argv[1:];th=[x for x in a if x in THEMES] or THEMES;ec=[x for x in a if x in ECRANS+RARES] or ECRANS+RARES;t=time.time();G={}
    for q,L in lance(th,ec,larg=not a or 'larg' in a):
        for e,k,m,v in L:G.setdefault((k,e,m if k!='contraste' else m.split('«',1)[-1]),[]).append((q,m,v))
    for (k,e,_),L in sorted(G.items(),key=lambda x:(x[0][0],x[0][1])):print('  ✗ %-12s %-11s %s   [%s]'%(k,e,min(L,key=lambda x:x[2])[1],', '.join(dict.fromkeys(x[0] for x in L))))
    print('LISIBLE :',len(th),'thèmes,',len(ec),'écrans,',len(G),'problème(s), %.0f s'%(time.time()-t));sys.exit(1 if G else 0)
