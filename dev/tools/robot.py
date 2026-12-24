#!/usr/bin/env python3
"""Robot : touche tous les boutons de l'appli, écran par écran, feuille par feuille, et vérifie après chaque geste que rien n'est cassé.
À lancer avec python3 dev/tools/copie.py python3 dev/tools/robot.py … (copie figée et serveur le temps de la commande), ou avec un
serveur local sur le port 8768.
  robot.py                     tous les écrans (jeux « moyen » et « vide »), 6 à la fois
  robot.py stats records       seulement ces écrans
  robot.py --lang en           en plus : aucun texte français resté à l'écran (hors textes de l'utilisateur)
  robot.py --graine 12         autre ordre de touchers (même graine = mêmes touchers : une erreur trouvée se rejoue)
  robot.py --tel iphone        se fait passer pour un iPhone (nom du navigateur, et sans les fonctions absentes de Safari : iphone.py), ou --tel android
  robot.py --css ancien.html   en plus : compare le style de chaque élément avec celui d'une autre version
  robot.py --contraste 2       en plus : contraste et taille de chaque texte dans 2 thèmes tirés au sort pour chaque affichage (12 = tous)
  robot.py --tailles 1         en plus : chaque affichage mesuré sur place en 5 tailles (320 à 430 px, texte de 90 à 150 %)
  robot.py --max 30            au plus 30 touchers par écran (un échantillon) ; sans cette option, jusqu'au bout
  robot.py --partage 1         un même bouton est touché une fois pour toute l'appli, pas une fois par écran : le passage complet
Vérifié à chaque étape : deux pièges de Safari sur iPhone (champ de moins de 16 px, élément qui ne reçoit pas le toucher), aucune erreur de code (même rattrapée par l'appli : journal CARNET_ERR), rien qui dépasse en largeur ni ne sort de sa carte ou de son bouton, aucun « undefined » ou « NaN » affiché, aucun
identifiant en double, aucune requête vers l'extérieur, un texte piégé n'est jamais exécuté, les séances sont toujours là.
Chromium simulé (390 × 844) : ni Safari ni un vrai iPhone."""
import json,sys,os,re,time,random,threading,signal
from concurrent.futures import ProcessPoolExecutor,as_completed
from multiprocessing import Manager
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import jeux,lisible,iphone
from playwright.sync_api import sync_playwright
U=os.environ.get('CARNET','http://127.0.0.1:8768/');CH='/opt/pw-browsers/chromium'
ECRANS=['accueil','calendrier','programmes','nutrition','complements','carnet','mesures','stats','records','skills','minuteurs','exercices','preparation','ressources','reglages','nouvelle']
AILLEURS=ECRANS+['progres','outils','plus','repas','graphiques','seance']   # les mêmes écrans, sous un autre nom
TEL={'iphone':'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1','android':'Mozilla/5.0 (Linux; Android 15; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36'}
PIEGE='<img src=x onerror="window.__xss=1">'
AIDE=r"""
window.__rb=(()=>{
const vis=e=>{if(e.closest('[hidden]'))return false;const r=e.getBoundingClientRect();if(r.width<2||r.height<2)return false;const s=getComputedStyle(e);return s.visibility!=='hidden'&&s.pointerEvents!=='none'&&s.display!=='none'};
const box=()=>{const q=s=>[...document.querySelectorAll(s)].filter(vis).pop();return q('#boom.on')||q('#gsheet.open .box')||q('#s9pick')||q('#sheet.open .box')||q('#tmo')||document.body};
const sig=e=>{const at=[...e.attributes].filter(a=>a.name.startsWith('data-')).map(a=>a.name+(/^[a-z][a-z0-9]{0,7}$/.test(a.value)?'='+a.value:'')).sort().join(',');
  return e.tagName.toLowerCase()+(e.type&&e.tagName==='INPUT'?':'+e.type:'')+'.'+[...e.classList].filter(c=>c!=='on').slice(0,2).join('.')+(e.id&&!/\d{2,}|_/.test(e.id)?'#'+e.id:'')+'['+at+']'};
const list=()=>{const n={},b=box();return [...b.querySelectorAll('button,summary,select,input,textarea,a[href^="#"],[role=button],[data-x]:not(button *)')].filter(vis).filter(e=>b!==document.body||window.__tout||e.closest('main')&&!e.closest('#progSeg,#plusSeg,#nutSeg,#calSeg')).filter(e=>!e.disabled&&e.type!=='file'&&!(e.tagName==='INPUT'&&e.type==='date'&&!e.value)).map(e=>{const s=sig(e);n[s]=(n[s]||0)+1;return {s,i:n[s]-1,t:(e.getAttribute('aria-label')||e.textContent||e.placeholder||'').trim().replace(/\s+/g,' ').slice(0,40),e}})};
/* deux différences de Safari sur iPhone que Chromium ne montre pas : la page zoome quand on touche un champ de moins de 16 px ; un élément qui n'est
   ni un bouton, ni un lien, ni un champ ne reçoit pas le toucher écouté sur document, sauf s'il a cursor:pointer */
let SEL=null;const sels=()=>{if(SEL)return SEL;const L=new Set(),o=Element.prototype.closest,e=document.createElement('i');document.body.appendChild(e);Element.prototype.closest=function(s){L.add(s);return null};try{e.dispatchEvent(new MouseEvent('click',{bubbles:true}))}finally{Element.prototype.closest=o;e.remove()}return SEL=[...L]};
const nom=e=>'« '+(e.getAttribute('aria-label')||e.placeholder||e.textContent||e.id||'').trim().replace(/\s+/g,' ').slice(0,40)+' » .'+(e.className.baseVal??e.className);
const iph=()=>{const b=box(),o=[];b.querySelectorAll('input,select,textarea').forEach(e=>{if(!vis(e)||/^(checkbox|radio|range|file|color|button|submit)$/.test(e.type))return;const f=parseFloat(getComputedStyle(e).fontSize);if(f<15.95)o.push('iPhone : champ de '+f.toFixed(1)+' px (moins de 16 : la page zoome) '+nom(e))});
  sels().forEach(s=>b.querySelectorAll(s).forEach(e=>{if(vis(e)&&!e.closest('a[href],button,input,select,textarea,label,summary')&&getComputedStyle(e).cursor!=='pointer')o.push('iPhone : toucher ignoré par Safari (ni bouton ni cursor:pointer) '+nom(e))}));return [...new Set(o)]};
const find=(s,i)=>{const L=list().filter(x=>x.s===s);return L[i]||null};
return {
 vis,box,
 list:()=>list().map(({s,i,t,e})=>({s,i,t,n:!e.closest('main,.sheet,#sheet,#gsheet')||!!e.closest('#progSeg,#plusSeg,#nutSeg,#calSeg')})), /* n : navigation, mène à un autre écran */
 act(s,i,piege){const x=find(s,i);if(!x)return 0;const e=x.e;e.scrollIntoView({block:'center'});
   if(e.tagName==='SELECT'){e.selectedIndex=e.options.length-1;e.dispatchEvent(new Event('change',{bubbles:true}));return 1}
   if(e.tagName==='TEXTAREA'||e.tagName==='INPUT'&&!/^(checkbox|radio|button|submit)$/.test(e.type)){e.focus();
     if(e.type==='range')e.value=e.max;else if(e.type==='number'||/decimal|numeric/.test(e.inputMode||''))e.value='12';else if(e.type==='date'||e.type==='time'||e.type==='month'||e.type==='color'){}else e.value=piege;
     for(const k of ['input','change'])e.dispatchEvent(new Event(k,{bubbles:true}));e.blur();return 1}
   e.click();return 1},
 etat(){const b=box(),de=document.documentElement,p=[];
   if(Math.max(innerWidth,de.scrollWidth)>screen.width+1){/* innerWidth s'agrandit avec la page (Chrome Android) : seule la largeur de l'écran est sûre */const l=[...document.querySelectorAll('main *')].filter(vis).filter(e=>e.getBoundingClientRect().right>screen.width+1).pop();p.push('page plus large que l\'écran ('+Math.max(innerWidth,de.scrollWidth)+' px pour '+screen.width+') '+(l?l.tagName+'.'+l.className:''))}
   if(b!==document.body&&b.scrollWidth>b.clientWidth+1&&getComputedStyle(b).overflowX!=='hidden'){const l=[...b.querySelectorAll('*')].filter(vis).filter(e=>e.getBoundingClientRect().right>b.getBoundingClientRect().right+1).pop();p.push('feuille trop large ('+b.scrollWidth+'>'+b.clientWidth+') '+(l?l.tagName+'.'+(l.className.baseVal??l.className):''))}
   const w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(/\b(undefined|NaN|null|Infinity)\b|\[object /.test(n.data)&&n.parentElement&&!/^(SCRIPT|STYLE)$/.test(n.parentElement.tagName)&&vis(n.parentElement)){p.push('texte « '+n.data.trim().slice(0,60)+' »');break}}
   const ids={};document.querySelectorAll('[id]').forEach(e=>{if(e.closest('#splash'))return;if(ids[e.id])ids[e.id]++;else ids[e.id]=1});const du=Object.keys(ids).filter(k=>ids[k]>1);if(du.length)p.push('identifiant en double : '+du.slice(0,3).join(', '));
   if(window.__xss)p.push('TEXTE PIÉGÉ EXÉCUTÉ');
   for(const m of (window.CARNET_ERR||[]).splice(0))p.push('erreur rattrapée : '+m.slice(0,200));
   try{const d=JSON.parse(localStorage.getItem('carnet-seances')||'{}');if(!Array.isArray(d.sessions))p.push('données illisibles')}catch(e){p.push('données illisibles')}
   return p.concat(iph())},
 /* appli en anglais : textes affichés qui contiennent encore des mots français (sauf ce que la personne a écrit) */
 fr(){const R=/(^|[^\p{L}])(le|la|les|des|du|de|une|un|et|ou|où|avec|sans|dans|ton|ta|tes|mes|cette|ces|cet|ce|mois|semaines?|séances?|depuis|avant|après|jours?|séries?|aucune?|est|sont|au|aux|tout|toutes|tous|noter|ajouter|voir|répétitions?|hier|aujourd|rien|pas|pour|sur|une)(?![\p{L}])|[a-z][éèêàçùœ]|[éèêàçùœ][a-z]/iu,V=new Set(),lire=x=>{if(typeof x==='string'){if(x.length>3&&!__dico.has(x))V.add(x)}else if(x&&typeof x==='object')for(const k in x){if(k.length>3&&!__dico.has(k)&&/[^a-z0-9]/i.test(k))V.add(k);lire(x[k])}};lire(__t9.S);const L=[...V].sort((a,b)=>b.length-a.length).map(v=>new RegExp('(?<![\\p{L}\\d])'+v.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'(?![\\p{L}\\d])','gu')),o=[],ok=t=>{t=t.trim();if(/^Français(, English)?$/.test(t))return;let k=t;for(const v of L)k=k.replace(v,' ');if(k.trim().length<3||!R.test(k))return;o.push(t.slice(0,160))};
   const w=document.createTreeWalker(box(),NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement;if(e&&!e.closest('script,style,textarea,.notr,.snote')&&vis(e))ok(n.data)}
   box().querySelectorAll('[aria-label],[placeholder],[title]').forEach(e=>{if(!e.closest('.notr')&&vis(e))['aria-label','placeholder','title'].forEach(a=>{if(e.hasAttribute(a))ok(e.getAttribute(a))})});return [...new Set(o)]},
 /* retour à l'écran de départ sans recharger : seulement si l'affichage ET les données sont exactement comme au départ */
 base(){this.h0=this.hash();this.s0=JSON.stringify(__t9.S)},
 async retour(){const g=document.getElementById('gsheet');if(g&&g.classList.contains('open')){g.click();await new Promise(r=>setTimeout(r,40))}window.__xss=0;scrollTo(0,0);return this.hash()===this.h0&&JSON.stringify(__t9.S)===this.s0&&!document.querySelector('.snack:not([hidden]),#toast.on')},
 hash(){const b=box();return (b.id||'page')+'|'+location.hash+'|'+list().map(x=>x.s).join()},
 css(old){const P=['display','position','width','height','top','left','right','bottom','margin','padding','color','backgroundColor','backgroundImage','border','borderRadius','boxShadow','font','letterSpacing','textAlign','textTransform','textDecorationLine','textOverflow','whiteSpace','overflow','flex','flexDirection','flexWrap','alignItems','alignSelf','justifyContent','justifySelf','gridTemplateColumns','gridTemplateRows','gridColumn','gridAutoFlow','gap','zIndex','fill','stroke','strokeWidth','strokeDasharray','listStyle','cursor','pointerEvents','visibility','touchAction','verticalAlign','content','filter','clipPath','aspectRatio','minHeight','maxHeight','minWidth','maxWidth','order','outline','textShadow','wordBreak','overflowWrap','transform','opacity'];
   const Q=['animationName','animationDuration','transitionProperty'];const E=[...document.querySelectorAll('body,body *')].filter(e=>!/^(SCRIPT|STYLE|DEFS|STOP)$/i.test(e.tagName)&&e.getClientRects().length);
   const st=document.querySelectorAll('style'),gel=document.createElement('style');gel.textContent='*,*::before,*::after{animation:none!important;transition:none!important}';document.head.appendChild(gel);
   const lit=()=>E.map(e=>['','::before','::after'].map(p=>{const c=getComputedStyle(e,p||undefined);return p&&c.content==='none'?'':P.map(k=>c[k]).join('\u0001')})),li2=()=>E.map(e=>{const c=getComputedStyle(e);return Q.map(k=>c[k]).join('\u0001')});
   const cur=st[0].textContent,A=lit();gel.disabled=true;const A2=li2();st[0].textContent=old;const B2=li2();gel.disabled=false;const B=lit();st[0].textContent=cur;gel.remove();
   const out=[];E.forEach((e,i)=>{if(A2[i]!==B2[i])out.push(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+'.'+(e.className.baseVal??e.className)+' : animation '+B2[i].replace(/\u0001/g,' ')+' → '+A2[i].replace(/\u0001/g,' '));for(let k=0;k<3;k++)if(A[i][k]!==B[i][k]){const a=A[i][k].split('\u0001'),b=B[i][k].split('\u0001'),d=P.map((p,j)=>a[j]!==b[j]?p+' '+(b[j]||'∅').slice(0,60)+' → '+(a[j]||'∅').slice(0,60):'').filter(Boolean);out.push(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+'.'+(e.className.baseVal??e.className)+['','::before','::after'][k]+' : '+d.slice(0,3).join(' ; '));break}});
   return out}
}})();
"""
def dico():
    s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','js','94_dict.js'),encoding='utf-8').read();m='const DICT_EN=';return list(json.JSONDecoder().raw_decode(s,s.index(m)+len(m))[0])
def graine(jeu,**k):
    d=jeux.donnees(jeu);d.update(k)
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
TAILLES=[(320,568,1),(320,568,1.25),(360,640,1.12),(375,667,1.5),(430,932,.9)]
def tailles(g,w,h):
    """le même écran, sur place, en d'autres largeurs et tailles de texte : rien ne doit sortir ni se couper"""
    out=[];av=g.evaluate('__t9.S.fsz');haut=g.evaluate("()=>{const e=document.querySelector('#gsheet.open .box,#sheet.open .box');return e?e.scrollTop:null}")
    for W,Z,f in TAILLES:
        g.set_viewport_size({'width':W,'height':Z});g.evaluate("f=>{__t9.S.fsz=f;applyAcc();dispatchEvent(new Event('resize'))}",f);g.evaluate(IMAGES)   # l'appli recalcule (titre, graphiques) au changement de taille
        out+=[('%d px, texte %d %% : '%(W,f*100))+m for m in g.evaluate('__li.large()')]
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
    er=[];garde=Garde();fige=set()
    def neuf(p):
        """un navigateur neuf : la page de l'appli, et une page à part pour mesurer les couleurs"""
        b=p.chromium.launch(executable_path=CH)
        c=b.new_context(viewport={'width':opt.get('w',390),'height':opt.get('h',844)},is_mobile=True,has_touch=True,locale='en-GB' if opt.get('lang')=='en' else 'fr-BE',reduced_motion='reduce',service_workers='block',timezone_id='Europe/Brussels',**({'user_agent':TEL[opt['tel']]} if opt.get('tel') else {}))
        if opt.get('tel')=='iphone':c.add_init_script(iphone.SANS)   # sans ce que Safari n'a pas
        if opt.get('lang')=='en':c.add_init_script('window.__dico=new Set(%s);'%json.dumps(dico()))
        c.add_init_script(graine(jeu,**{k:v for k,v in opt.items() if k in('th','lang','fsz','dens')})+('window.__tout=1;' if ecran=='accueil' else ''));c.add_init_script(AIDE.replace('window.__rb=','addEventListener("DOMContentLoaded",()=>{window.__rb=',1).rstrip().rstrip(';')+'});'+'addEventListener("DOMContentLoaded",()=>{'+lisible.JS+'});')
        def reseau(r):
            u=r.request.url
            if u.startswith(U) or u.startswith(('data:','blob:')):r.continue_()
            else:ext.add(u.split('?')[0]);r.abort()
        c.route(re.compile('^(?!'+re.escape(U)+'|data:|blob:|about:)'),reseau)
        g=c.new_page();g.set_default_timeout(6000);mes=b.new_context().new_page() if opt.get('contraste') else None
        g.on('pageerror',lambda e:er.append(str(e)[:200]));g.on('console',lambda m:er.append('console : '+m.text[:200]) if m.type=='error' and 'ERR_FAILED' not in m.text and 'net::' not in m.text else None)
        g.on('dialog',lambda d:d.accept());return b,g,mes
    with sync_playwright() as p:
        b,g,mes=neuf(p);file=[[]];propre=False;recharge=0
        while file and etapes<nmax:
            ch=file.pop(0);etapes+=1;er.clear();nom=' > '.join(x['t'] or x['s'] for x in ch) or '(ouverture)';h=None;garde.debut()
            try:
                if not propre:
                    recharge+=1;g.goto('about:blank');g.goto(U+'#'+dep,wait_until='domcontentloaded')
                    g.wait_for_function('window.__rb&&window.__t9',timeout=6000)
                    if ecran=='nouvelle':g.evaluate('__t9.openForm(new Date().toISOString().slice(0,10))')
                    g.wait_for_timeout(60);g.evaluate('__rb.base()')
                ok=1;propre=False
                for x in ch:
                    ok=g.evaluate('([s,i,p])=>__rb.act(s,i,p)',[x['s'],x['i'],PIEGE])
                    if not ok:break
                    g.wait_for_timeout(70)
                if not ok:continue
                if ch:sortes.add(ch[-1]['s'])
                g.wait_for_timeout(30)
                for m in g.evaluate('__rb.etat()'):pb.append((nom,m))
                h=g.evaluate('__rb.hash()')
                if h not in etats:
                    etats.add(h)
                    for _ in range(25):   # une fois l'animation finie (mois du calendrier qui glisse, feuille qui monte)
                        if g.evaluate('__li.calme()'):break
                        g.wait_for_timeout(40)
                    for m in g.evaluate('__li.large()'):pb.append((nom,'largeur : '+m))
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
                    if len(ch)<opt.get('prof',4):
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
                                if vus.get(s,0)<lim:vus[s]=vus.get(s,0)+1;file.append(ch+[x])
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
    return dict(ecran=ecran,jeu=jeu,etapes=etapes,recharge=recharge,etats=len(etats),pb=pb,ext=sorted(ext),diff=diff,fr=fr,s=time.time()-t0,reste=len(file),sortes=len(sortes))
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
    t=time.time();R=[];nb=0;D={};F={}
    for r in lance(a or None,jx,int(opt.pop('n',6)),**opt):   # chaque écran s'affiche dès qu'il est fini
        R.append(r);vu={}
        for nom,m in r['pb']:vu.setdefault(m,[]).append(nom)
        nb+=len(vu);print('%-12s %-6s %4d touchers, %3d sortes de boutons touchées, %3d affichages différents, %3d rechargements, %3.0f s%s%s'%(r['ecran'],r['jeu'],r['etapes'],r['sortes'],r['etats'],r['recharge'],r['s'],' (arrêté, %d en attente)'%r['reste'] if r['reste'] else '','  OK' if not vu else ''),flush=True)
        for m,N in vu.items():print('    ✗',m,'·',N[0][:150],'(+%d)'%(len(N)-1) if len(N)>1 else '')
        for m,nom in r['diff'].items():D.setdefault(m,r['ecran']+' : '+nom)
        for m,nom in r['fr'].items():F.setdefault(m,r['ecran']+' : '+nom)
        if r['ext']:print('    requêtes vers l\'extérieur (bloquées) :',', '.join(r['ext'])[:200]);nb+=1
    if 'css' in opt:
        print('style différent :',len(D))
        for m,nom in list(D.items())[:60]:print('    ',m[:260],'·',nom[:90])
    if opt.get('lang')=='en':
        print('textes français en anglais :',len(F));nb+=len(F)
        for m,nom in F.items():print('     «',m,'»  ',nom[:110])
    print('ROBOT :',sum(r['etapes'] for r in R),'touchers,',nb,'problème(s), %d sortes de boutons touchées, %d en attente, %.0f s'%(sum(r['sortes'] for r in R),sum(r['reste'] for r in R),time.time()-t));sys.exit(1 if nb or D else 0)
