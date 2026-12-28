#!/usr/bin/env python3
"""Ouverture de l'appli : ni écran blanc, ni saut, ni attente du réseau (v9.3, demande du propriétaire : « des flash d'écrans blancs » avant l'animation).
  python3 dev/tools/copie.py python3 dev/tools/ouverture.py            environ 40 s
  python3 dev/tools/copie.py python3 dev/tools/ouverture.py photos dossier   garde aussi les images ; premiere, film, muet, tete, jour : une partie seulement
Vérifié, dans 6 thèmes clairs et foncés, en français et en anglais :
1. la toute première image dessinée est déjà l'écran d'ouverture complet (fond, titre, personnage), sans attendre le code de l'appli ;
2. son fond et son titre sont ceux de l'image de lancement de l'iPhone (splash-*.png), au même endroit, sur les 12 tailles d'écran ;
3. film de l'ouverture (processeur ralenti 6 fois) : jamais une image vide (blanche ou d'une seule couleur) ou en partie composée avant que l'accueil apparaisse ;
4. copie déjà sur le téléphone et site muet : l'appli s'ouvre quand même tout de suite ;
5. les réglages « Logo » et « Aucun », et la toute première ouverture ;
6. (v9.5) l'écran d'ouverture tient dans les 24 premiers Ko de la page, avant les styles et les polices, avec de quoi « compter » pour WebKit ; le début de page seul l'affiche déjà, dans WebKit s'il est installé ;
7. (v9.5) appli restée ouverte et retrouvée le lendemain : elle passe de l'accueil d'hier à l'ouverture sans rien de vide, jamais pendant une saisie.
Simulé dans Chromium : ni Safari ni un vrai iPhone. Sur iPhone, le téléphone peut laisser lui-même quelques images blanches entre son image de
lancement et la première image de la page (défaut connu de WebKit, https://bugs.webkit.org/show_bug.cgi?id=311569) : l'appli n'y peut rien."""
import sys,os,io,re,json,time,base64,threading,functools
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import copie,jeux
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
U=os.environ.get('CARNET','http://127.0.0.1:8768/');CH='/opt/pw-browsers/chromium';FOND=(11,11,12);PH=sys.argv[2] if len(sys.argv)>2 and sys.argv[1]=='photos' else None
# les 12 images de lancement déclarées dans la page : largeur, hauteur, échelle, fichier
IMGS=[(int(a),int(b),int(c),f) for a,b,c,f in re.findall(r'\(device-width: ?(\d+)px\) and \(device-height: ?(\d+)px\) and \(-webkit-device-pixel-ratio: ?(\d)\)[^>]*href="(splash-[^"]+)"',open(os.path.join(copie.RAC,'index.html'),encoding='utf-8').read())]
# le code de l'appli est retenu : ce qu'on photographie est ce que le téléphone dessine avant lui
TENU="(()=>{const r=requestAnimationFrame.bind(window),s=setTimeout.bind(window);let n=0;window.requestAnimationFrame=f=>window.__va?r(f):0;window.setTimeout=(f,t,...a)=>window.__va?s(f,t,...a):0})();"
DEP="if(location.protocol!=='about:'&&!localStorage.getItem('carnet-seances')){localStorage.setItem('carnet-seances',%s);['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'1'));localStorage.setItem('carnet-bkn',String(Date.now()))}window.__noSum9=1;"
def ctx(b,w,h,e=1,d=None,sw='block',**k):
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=e,is_mobile=True,has_touch=True,locale='fr-FR',service_workers=sw,**k)
    if d is not None:c.add_init_script(DEP%json.dumps(json.dumps(d)))
    return c
def donnees(**k):d=jeux.donnees('moyen');d.update({'splash':'anim','onb':1,**k});return d
def pret(g):g.wait_for_function("()=>window.CARNET_OK===1||!!window.__t9&&performance.now()-(window.__p0=window.__p0||performance.now())>1500",timeout=15000)   # __t9 seul : versions d'avant la 9.3
def gardee(g):
    """la copie du téléphone (sw.js) est là, en entier"""
    for _ in range(60):
        if g.evaluate("async()=>{const r=await navigator.serviceWorker.getRegistration(),k=(await caches.keys()).find(k=>/^carnet-v/.test(k));return !!(r&&r.active&&k&&(await (await caches.open(k)).keys()).length>=15)}"):return True
        g.wait_for_timeout(200)
    return False
def sur(f):
    """un contrôle qui s'arrête est un problème de plus, pas la fin des autres"""
    @functools.wraps(f)
    def g(a):
        try:return f(a)
        except Exception as e:
            r=['%s %s : contrôle arrêté : %s'%(f.__name__,' '.join(map(str,a)) if isinstance(a,tuple) else '',str(e).split('\n')[0][:120])];return (r,[0,0,0]) if f.__name__=='film' else r
    return g
def photo(g,nom=None):
    a=Image.open(io.BytesIO(g.screenshot())).convert('RGB')
    if PH and nom:os.makedirs(PH,exist_ok=True);a.save(os.path.join(PH,nom+'.png'))
    return a
def clair(a):return np.asarray(a.convert('L')).astype(int)>60
@sur
def premiere(a):
    """la toute première image, code de l'appli retenu : thème, langue, réglage, taille"""
    th,la,sp,w,h,e,f=a;out=[];n='%s %s %s %d×%d'%(th,la,sp,w,h)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH);c=ctx(b,w,h,e,donnees(th=th,lang=la,splash=sp));g=c.new_page();g.goto(U);pret(g);g.wait_for_timeout(300)   # une première fois, normalement
        c.add_init_script(TENU);g=c.new_page();g.goto(U);g.wait_for_timeout(250);a=photo(g,'premiere_'+n.replace(' ','_')+'@%d'%e);q=np.asarray(a).astype(int);tot=g.evaluate('()=>!!(window.CARNET_OK||window.__t9)');b.close()
    if tot:out.append(n+' : le code de l\'appli passe avant la première image (sur iPhone : écran vide pendant tout le démarrage)')
    if sp=='off':   # réglage « Aucun » : le fond du thème (un dégradé), sans aucun contour, jusqu'à ce que l'accueil soit prêt
        if max(abs(np.diff(q,axis=k)).max() for k in(0,1))>24:out.append(n+' : page en partie composée')
        return out
    if abs(q[2:12]-FOND).max()>3 or abs(q[-12:-2]-FOND).max()>3:out.append(n+' : fond différent de l\'image de lancement (%s)'%q[5,5].tolist())
    if not f:return out
    L=np.asarray(Image.open(os.path.join(copie.RAC,f)).convert('RGB')).astype(int)
    if L.shape!=q.shape:return [n+' : image de lancement de %s, écran de %s'%(L.shape[:2],q.shape[:2])]
    y=np.where((L.max(axis=2)>60).any(axis=1))[0];z=slice(max(0,y[0]-8*e),y[-1]+8*e)   # la bande du titre
    if la=='fr':
        x=np.where((L[z].max(axis=2)>60).any(axis=0))[0];g=slice(x[0]-9,x[-1]+10);m=max(1,round(e*2/3));T=L[z][:,g].max(axis=2);W=q.max(axis=2)   # même dessin, au même endroit à 2/3 de point près (Chromium arrondit la place d'une image au point entier)
        d=min((abs(T-W[z.start+j:z.stop+j,g.start+i:g.stop+i])>110).sum() for i in range(-m,m+1) for j in range(-m,m+1))/max(1,(T>60).sum())
        if d>.03:out.append(n+' : titre différent de l\'image de lancement (%d %% de ses points)'%round(100*d))
    haut=(q[:y[0]-10*e].max(axis=2)>60).sum()/e/e;mini=9000 if sp=='anim' else 4000
    if haut<mini*(.6 if w<360 else 1):out.append(n+' : personnage absent de la première image (%d points)'%haut)
    return out
@sur
def film(a):
    """le film complet, processeur ralenti : chaque image, de la première dessinée jusqu'à l'accueil"""
    th,la,vide=a;n='film %s %s%s'%(th,la,', première ouverture' if vide else '');out=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH);c=ctx(b,390,844,1,None if vide else donnees(th=th,lang=la),sw='block' if vide else 'allow')
        c.add_init_script("(()=>{let v=0;window.__t={};Object.defineProperty(window,'CARNET_OK',{configurable:true,get:()=>v,set:x=>{v=x;window.__t.pret=performance.now()}});new MutationObserver((l,o)=>{if(!document.documentElement.classList.contains('dem')){window.__t.code=performance.now();o.disconnect()}}).observe(document,{attributes:true,subtree:true,attributeFilter:['class']})})()")
        if not vide:g=c.new_page();g.goto(U);pret(g);gardee(g) or out.append(n+' : copie hors ligne jamais installée');g.close()
        g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]));s=c.new_cdp_session(g);I=[]
        def recu(m):
            I.append((m['metadata']['timestamp'],m['data']))
            try:s.send('Page.screencastFrameAck',{'sessionId':m['sessionId']})
            except Exception:pass   # le navigateur se ferme
        g.goto('about:blank');s.send('Emulation.setCPUThrottlingRate',{'rate':6});s.on('Page.screencastFrame',recu);s.send('Page.startScreencast',{'format':'png','everyNthFrame':1});g.goto(U,wait_until='commit');pret(g)
        for _ in range(60):
            if vide or not g.evaluate("()=>!!document.getElementById('splash')"):break
            g.wait_for_timeout(200)
        g.wait_for_timeout(300);t=g.evaluate("()=>[(performance.getEntriesByName('first-contentful-paint')[0]||{}).startTime||0,__t.code,__t.pret]");s.send('Page.stopScreencast');b.close()
    if er:out.append(n+' : erreur '+er[0])
    if not t[0] or t[0]>t[1]+30:out.append(n+' : le code de l\'appli passe avant la première image (image à %d ms, code à %d ms)'%(t[0],t[1]))
    F=[np.asarray(Image.open(io.BytesIO(base64.b64decode(x))).convert('RGB').resize((195,422))).astype(int) for _,x in sorted(I,key=lambda x:x[0])]
    while F and F[0].std()<1.5 and F[0].mean()>250:F.pop(0)   # la page d'avant (about:blank)
    if PH:
        os.makedirs(PH,exist_ok=True)
        for k,a in enumerate(F):Image.fromarray(a.astype('uint8')).save(os.path.join(PH,'%s_%03d.png'%(n.replace(' ','_'),k)))
    if len(F)<(3 if vide else 8):out.append(n+' : film trop court (%d images)'%len(F));return out,t
    bord=lambda a:np.concatenate([a[3:30].reshape(-1,3),a[-60:-6].reshape(-1,3)]);sombre=[abs(bord(a)-FOND).max()<14 for a in F];fin=next((i for i,x in enumerate(sombre) if not x),len(F))
    if not sombre[0]:out.append(n+' : la première image n\'est pas l\'écran d\'ouverture (couleur moyenne %s)'%F[0].reshape(-1,3).mean(axis=0).round().tolist())
    if any(sombre[fin:]) and not vide:out.append(n+' : l\'écran d\'ouverture revient après avoir disparu (images %s : %s)'%(len(F),''.join('o' if x else '-' for x in sombre)))
    if fin==len(F) and not vide and th not in('nuit',):out.append(n+' : l\'accueil n\'apparaît jamais')
    if fin and not vide:
        pts=[(a[80:290].max(axis=2)>60).sum() for a in F[:fin]];tit=[(a[236:250].max(axis=2)>150).sum() for a in F[:fin]]
        if min(pts)<.8*max(pts):out.append(n+' : le personnage manque ou change de place pendant l\'ouverture (%d à %d points)'%(min(pts),max(pts)))
        if max(tit)-min(tit)>12:out.append(n+' : le titre change pendant l\'ouverture (%d à %d points)'%(min(tit),max(tit)))
    for i,a in enumerate(F):   # blanc, ou tout d'une couleur : c'est le « flash » que le propriétaire voyait
        if a.mean()>248 or a.std()<2:out.append(n+' : écran vide (n° %d sur %d, couleur %s)'%(i+1,len(F),a.reshape(-1,3).mean(axis=0).round().astype(int).tolist()));break
    return out,t
class Lent(copie.Muet):
    ATT=0
    def do_GET(s):time.sleep(Lent.ATT);super().do_GET()
def muet(_):
    """copie sur le téléphone, puis site qui met 6 s à répondre : rien ne doit l'attendre"""
    import tempfile,shutil
    out=[];d=tempfile.mkdtemp(prefix='carnet-ouv-');copie.copie(d)
    if 'CARNET' in os.environ:   # la même version que celle qui est contrôlée
        import urllib.request
        for f in('index.html','sw.js'):open(os.path.join(d,f),'wb').write(urllib.request.urlopen(U+f,timeout=20).read())
    s=copie.Serveur(('127.0.0.1',0),lambda *a,**k:Lent(*a,directory=d,**k));threading.Thread(target=s.serve_forever,daemon=True).start();u='http://127.0.0.1:%d/'%s.server_address[1]
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path=CH);c=ctx(b,390,844,1,donnees(th='ete'),sw='allow');g=c.new_page();g.goto(u);pret(g)
            if not gardee(g):out.append('copie hors ligne jamais installée')
            g.close();Lent.ATT=6;g=c.new_page();t0=time.time();g.goto(u,wait_until='commit');pret(g);t=time.time()-t0;g.wait_for_function("()=>performance.getEntriesByName('first-contentful-paint').length",timeout=9000);x=g.evaluate("()=>[performance.getEntriesByName('first-contentful-paint')[0].startTime,!!navigator.serviceWorker.controller]")
            if t>2.5 or x[0]>1500:out.append('site muet : l\'appli attend le réseau (première image à %d ms, prête en %.1f s)'%(x[0],t))
            if not x[1]:out.append('site muet : la copie du téléphone n\'a pas servi')
            b.close()
    except Exception as e:out.append('site muet : l\'appli attend le réseau (%s)'%str(e).split('\n')[0][:90])
    finally:s.shutdown();s.server_close();shutil.rmtree(d,ignore_errors=True)
    return out
def tete(_):
    """le début de la page : tout ce que l'iPhone attend avant de remplacer son propre écran vide"""
    import subprocess,urllib.request
    b=urllib.request.urlopen(U,timeout=20).read();out=[];i=b.find(b'id="splash"');v=re.search(rb'<span id="vne"[^>]*>([^<]*)</span>',b);fin=b.find(b'</script>',b.find(b'carnet-spl"'))
    if not v or len(re.sub(rb'\s',b'',v[1]))<=200 or v.start()>i:out.append('début de page : pas plus de 200 lettres avant l\'écran d\'ouverture, Safari peut attendre toute la page pour dessiner')
    if not 0<fin<24*1024:out.append('début de page : l\'écran d\'ouverture est complet après %d Ko (24 au plus)'%(fin/1024))
    if re.search(rb'<link[^>]*rel="(preload|stylesheet)"',b[:fin]):out.append('début de page : une police ou un style à télécharger est demandé avant l\'écran d\'ouverture')
    r=subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'film_wk.py'),'retenue',U],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=60)
    if r.returncode==1:out+=[l.strip(' ✗') for l in r.stdout.split('\n') if '✗' in l] or ['début de page seul : contrôle arrêté : '+r.stdout.strip()[-120:]]
    return out
LENDEMAIN="()=>{const R=Date,add=26*3600e3,N=function(...a){return a.length?new R(...a):new R(R.now()+add)};N.prototype=R.prototype;N.now=()=>R.now()+add;N.parse=R.parse;N.UTC=R.UTC;window.Date=N;window.__hier=1;addEventListener('pagehide',()=>{const e=document.elementFromPoint(innerWidth/2,innerHeight/2),s=e&&e.closest('#splash');sessionStorage.setItem('__jour',JSON.stringify([!!s,!!(s&&s.querySelector('.lg svg')),!!(s&&s.querySelector('.spt')),getComputedStyle(document.documentElement).backgroundColor]))});document.dispatchEvent(new Event('visibilitychange'))}"
def jour(_):
    """l'appli retrouvée le lendemain : l'ouverture recouvre l'accueil d'hier avant de recharger ; rien pendant une saisie ; réglage « Aucun » respecté"""
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH)
        for th,sp,avant,att in(('minimal','anim','1',[True,True,True,'rgb(11, 11, 12)']),('ete','logo','1',[True,True,True,'rgb(11, 11, 12)']),('hiver','off','1',False),('hiver','anim','__t9.openForm()',None),('hiver','anim',"document.getElementById('splash')||document.body.insertAdjacentHTML('beforeend','<input id=__i>'),document.getElementById('__i').focus()",None)):
            n='lendemain %s %s%s'%(th,sp,'' if avant=='1' else ', saisie en cours');c=ctx(b,390,844,1,donnees(th=th,splash=sp));g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]));g.goto(U);pret(g);g.wait_for_function("()=>!document.getElementById('splash')",timeout=9000)
            nb=g.evaluate("()=>__t9.S.sessions.length");g.evaluate(avant);g.wait_for_timeout(350);g.evaluate(LENDEMAIN);g.wait_for_timeout(900);r=g.evaluate("()=>[window.__hier===1,JSON.parse(sessionStorage.getItem('__jour')||'null')]")
            if att is None:
                if r[0] is not True or g.evaluate("()=>!!document.getElementById('splash')"):out.append(n+' : l\'appli s\'est rechargée ou couverte pendant une saisie')
            elif r[0]:out.append(n+' : l\'appli reste sur le jour d\'avant')
            else:
                pret(g)
                if (r[1]!=att if att else r[1][0]):out.append(n+' : au moment de recharger, [ouverture visible, personnage, titre, fond] = %s, attendu %s'%(r[1],att or 'aucune ouverture'))
                if g.evaluate("()=>__t9.S.sessions.length")!=nb:out.append(n+' : des séances manquent après le rechargement')
            out+=[n+' : erreur '+x for x in er];c.close()
        b.close()
    return out
if __name__=='__main__':
    P=[x for x in sys.argv[1:] if x in('premiere','film','muet','tete','jour')] or ['premiere','film','muet','tete','jour'];out=[];K=[0]
    T=[(th,la,'anim',390,844,3,'splash-1170x2532.png') for th,la in(('hiver','fr'),('ete','fr'),('minimal','fr'),('nuit','en'))]+[('automne','fr','logo',390,844,3,'splash-1170x2532.png'),('ete','fr','off',390,844,1,''),('printemps','fr','off',390,844,1,''),('neon','fr','anim',320,568,2,''),('nuit','fr','anim',844,390,1,'')]
    T+=[('hiver','fr','anim',w,h,e,f) for w,h,e,f in IMGS if (w,h)!=(390,844)];V=[('hiver','fr',0),('ete','fr',0),('printemps','en',0),('minimal','fr',0),('nuit','fr',0),('hiver','fr',1)]
    if len(IMGS)<12:out.append('images de lancement : %d trouvées dans la page, 12 attendues'%len(IMGS))
    with ProcessPoolExecutor(4) as x:
        A=x.map(premiere,T) if 'premiere' in P else ();D=[x.submit(f,0) for f in(muet,tete,jour) if f.__name__ in P]
        for r in A:out+=r
        for f in D:out+=f.result()
    if 'film' in P:
        with ProcessPoolExecutor(2) as x:   # films : deux à la fois, le ralentissement simulé doit rester réaliste
            K=[]
            for r,t in x.map(film,V):out+=r;K.append(t[0])
    for t in out:print(' ✗ '+t)
    print('OUVERTURE : %d premières images et %d films, première image à %d ms (processeur ralenti 6 fois) · %s'%(len(T) if 'premiere' in P else 0,len(V) if 'film' in P else 0,sorted(K)[len(K)//2],'%d problème(s)'%len(out) if out else 'aucun problème'));sys.exit(1 if out else 0)
