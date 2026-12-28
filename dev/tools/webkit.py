#!/usr/bin/env python3
"""L'appli dans WebKit, la famille de moteur de Safari (v9.3) : WebKitGTK sous Linux, présenté comme un iPhone.
  python3 dev/tools/webkit.py                 tout (environ 4 min ; serveur local déjà lancé, ou variable CARNET)
  python3 dev/tools/webkit.py stats records   seulement ces écrans (« gestes » : aussi le point 3)
1. les règles de lisible.py sur chaque écran, en 8 tailles d'écran et de texte : rien de coupé, rien qui déborde, rien hors d'atteinte, aucune erreur ;
2. même carnet, mêmes écrans : WebKit et Chromium affichent les mêmes textes, les mêmes champs et les mêmes courbes, en français et en anglais, et aucun
   morceau de page n'est effacé (une ombre, un flou ou un masque que WebKit dessine mal) ;
3. une séance notée, l'appli rouverte : elle est là ; sauvegarde automatique, sauvegarde avec mot de passe, restauration ; test max sans clavier.
Ni Safari ni un vrai iPhone : pas de doigt, d'encoche, de mise en veille ni d'appli installée. Moteur absent : code de sortie 3, et
  apt-get update, puis apt-get install -y --no-install-recommends webkit2gtk-driver gir1.2-webkit2-4.1 python3-gi libgl1-mesa-dri xvfb"""
import os,sys,json,time,base64
MOI=os.path.abspath(__file__)
def moteur(u,l,h):
    """partie lancée à part, avec le Python du système : une fenêtre WebKit invisible, commandée ligne par ligne (JSON) par l'entrée standard"""
    import gi
    gi.require_version('Gtk','3.0');gi.require_version('WebKit2','4.1')
    from gi.repository import Gtk,WebKit2,GLib
    d=json.loads(sys.stdin.readline());X=WebKit2.UserContentInjectedFrames.TOP_FRAME;I=WebKit2.UserScriptInjectionTime;m=WebKit2.UserContentManager()
    m.add_script(WebKit2.UserScript.new(d['avant'],X,I.START,None,None));m.add_script(WebKit2.UserScript.new(d['apres'],X,I.END,None,None))
    v=WebKit2.WebView(web_context=WebKit2.WebContext.new_ephemeral(),user_content_manager=m);r=v.get_settings();r.set_hardware_acceleration_policy(WebKit2.HardwareAccelerationPolicy.NEVER);r.set_user_agent(d['ua'])
    w=Gtk.OffscreenWindow();w.set_default_size(l,h);v.set_size_request(l,h);w.add(v);w.show_all()
    # comme sous Playwright : choix de fichier, question du navigateur, autorisation et téléchargement ne bloquent rien
    v.connect('run-file-chooser',lambda _,q:(q.cancel(),True)[1]);v.connect('script-dialog',lambda _,q:True);v.connect('permission-request',lambda _,q:(q.deny(),True)[1]);v.get_context().connect('download-started',lambda _,q:q.cancel())
    def dit(o):sys.stdout.write(json.dumps(o)+'\n');sys.stdout.flush()
    def recu(*_):
        t=sys.stdin.readline()
        if not t:Gtk.main_quit();return False
        o=json.loads(t)
        if 'url' in o:v.load_uri(o['url']);dit({'r':1});return True
        if 'image' in o:w.get_pixbuf().savev(o['image'],'png',[],[]);dit({'r':1});return True
        def fini(z,res):
            try:dit({'r':json.loads(z.call_async_javascript_function_finish(res).to_string())})
            except Exception as e:dit({'e':str(e)[:400]})
        v.call_async_javascript_function('const f=('+o['js'].strip().rstrip(';')+'\n);const r=typeof f==="function"?await f(JSON.parse(a)):await f;return JSON.stringify(r===undefined?null:r)',-1,GLib.Variant('a{sv}',{'a':GLib.Variant('s',json.dumps(o['arg']))}),None,None,None,fini);return True
    GLib.io_add_watch(GLib.IOChannel.unix_new(0),GLib.PRIORITY_DEFAULT,GLib.IOCondition.IN|GLib.IOCondition.HUP,recu);v.load_uri(u);dit({'r':1});Gtk.main()
if __name__=='__main__' and sys.argv[1:2]==['--moteur']:moteur(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]));sys.exit()
import subprocess,shutil,collections,functools,glob,select,tempfile
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(MOI))
import lisible as L,jeux
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
# hasard identique dans les deux moteurs (suite fixe) ; les phrases tirées au hasard : voir UNE
GRAINES="{const o=%s;for(const k in o)if(localStorage.getItem(k)===null)localStorage.setItem(k,o[k]);window.__noSum9=1;window.__er=[];addEventListener('error',e=>__er.push(String(e.message)));addEventListener('unhandledrejection',e=>__er.push(String(e.reason)));let k=.5;Math.random=()=>k=(k+.6180339887)%%1}"
def graines(d):return GRAINES%json.dumps({'carnet-seances':json.dumps(d),'carnet-info':'x','carnet-inst':'x','carnet-bkn':str(int(time.time()*1000))})
PROPRE=lambda **k:dict({a:b for a,b in os.environ.items() if a!='PYTHONPATH'},**k)
@functools.lru_cache
def python():
    """le Python du système qui sait ouvrir WebKit (rarement celui des tests), None s'il n'y en a pas"""
    for p in sorted(x for x in glob.glob('/usr/bin/python3*') if x.rsplit('python',1)[1].replace('.','').isdigit()) if shutil.which('Xvfb') else ():
        if not subprocess.run([p,'-c',"import gi;gi.require_version('Gtk','3.0');gi.require_version('WebKit2','4.1');from gi.repository import WebKit2"],capture_output=True,env=PROPRE()).returncode:return p
class Page:
    """les mêmes gestes qu'une page Playwright (evaluate, wait_for_timeout, wait_for_selector), pour que les règles de lisible.py servent telles quelles"""
    def __init__(s,d,l=390,h=844,scripts=None):
        r,w=os.pipe();s.x=subprocess.Popen(['Xvfb','-displayfd',str(w),'-screen','0','%dx%dx24'%(l,h),'-nolisten','tcp'],pass_fds=(w,),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);os.close(w)
        with os.fdopen(r) as f:n=f.readline().strip()
        s.p=subprocess.Popen([python(),MOI,'--moteur',L.U,str(l),str(h)],env=PROPRE(DISPLAY=':'+n,GDK_BACKEND='x11',NO_AT_BRIDGE='1'),stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
        try:   # attendre sa réponse : la ligne suivante resterait sinon dans son tampon de lecture
            s.demande({'avant':scripts or graines(d),'apres':'0' if scripts else L.JS,'ua':UA})
            if not scripts:s.pret();s.evaluate(L.RAPPEL);time.sleep(1.2)   # l'accueil redessiné : ses chiffres remontent de 0
        except BaseException:s.close();raise
    def demande(s,o):
        try:s.p.stdin.write(json.dumps(o)+'\n');s.p.stdin.flush();t=select.select([s.p.stdout],[],[],25)[0] and s.p.stdout.readline()
        except OSError:t=''   # fenêtre déjà fermée
        if not t:s.close();raise RuntimeError('WebKit ne répond plus : '+str(o.get('js'))[:120])   # fermée : une réponse en retard serait prise pour la suivante
        r=json.loads(t)
        if 'e' in r:raise RuntimeError(r['e'])
        return r['r']
    def pret(s,ms=20000):
        if not s.attend("!!(window.CARNET_OK&&window.__t9&&!window.__vieux)",ms):raise RuntimeError('WebKit : l\'appli n\'a pas démarré')
    def attend(s,js,ms=5000):
        t=time.time()
        while time.time()-t<ms/1000:
            try:
                if s.evaluate(js):return True
            except RuntimeError:pass   # page en train de changer
            time.sleep(.1)
        return False
    def evaluate(s,js,arg=None):return s.demande({'js':js,'arg':arg})
    def screenshot(s,path=None):
        p=path or os.path.join(tempfile.gettempdir(),'carnet-webkit-%d.png'%os.getpid());s.demande({'image':p});b=open(p,'rb').read()
        if not path:os.remove(p)
        return b
    def wait_for_timeout(s,ms):time.sleep(ms/1000)
    def wait_for_selector(s,q,timeout=9000):
        if not s.attend('()=>{const e=document.querySelector(%s);return !!(e&&e.getClientRects().length)}'%json.dumps(q),timeout):raise RuntimeError('jamais vu : '+q)
    def rouvre(s):s.evaluate("()=>{window.__vieux=1;setTimeout(()=>location.reload(),50)}");time.sleep(.3);s.pret()
    def close(s):
        for p in(s.p,s.x):p.kill();p.wait()
class Onglet:
    """la page que robot.py commande (--moteur webkit)"""
    ERREURS="window.__er=[];addEventListener('error',e=>__er.push(e.message+' '+String(e.error&&e.error.stack||'').split('\\n').slice(0,2).join(' ')));addEventListener('unhandledrejection',e=>__er.push('promesse : '+e.reason));\n"
    def __init__(s,scripts):s.scripts=s.ERREURS+'\n;'.join(scripts);s.p=None;s.quand=[]
    def set_default_timeout(s,ms):pass
    def on(s,quoi,f):
        if quoi=='pageerror':s.quand.append(f)
    def goto(s,u,wait_until=None):
        if not s.p or s.p.p.poll() is not None:s.p=Page(None,scripts=s.scripts)
        s.p.demande({'url':u})
        if u=='about:blank':s.p.attend("location.href==='about:blank'")
    def wait_for_function(s,js,timeout=6000):
        if not s.p.attend(js,max(timeout,30000)):raise RuntimeError('jamais vrai : '+js[:80])   # 30 s : machine chargée ; la vitesse est mesurée ailleurs (ouverture, vitesse)
    def wait_for_timeout(s,ms):time.sleep(ms/1000)
    def screenshot(s,path=None):return s.p.screenshot(path)
    def evaluate(s,js,arg=None):
        v=s.p.evaluate(js,arg)
        if 'etat()' in js or 'retour()' in js:   # les erreurs de la page, après chaque geste
            for e in s.p.evaluate('window.__er.splice(0)'):
                for f in s.quand:f(e)
        return v
class Navigateur:
    """ce que robot.py demande à Playwright, avec WebKit derrière"""
    def __init__(s):s.chromium=s;s.onglets=[];s.scripts=[]
    def __enter__(s):return s
    def __exit__(s,*_):s.close()
    def launch(s,**_):return s
    def new_context(s,**_):s.scripts=[];return s
    def add_init_script(s,t):s.scripts.append(t)
    def route(s,*_):pass
    def new_page(s):s.onglets.append(Onglet(s.scripts));return s.onglets[-1]
    def close(s):
        for o in s.onglets:
            if o.p:o.p.close()
TAILLES=[(390,844,'minimal',1,'fr',0),(320,568,'hiver',1.5,'fr',2),(375,667,'ete',1.25,'en',0),(375,667,'automne',1,'fr',1),(390,844,'printemps',1.12,'fr',1),(320,568,'ete',1,'en',2),(430,932,'nuit',1.5,'fr',1),(393,852,'automne',1.25,'en',2)]
def mesure(a):
    (l,h,th,f,lg,n),E=a;d=jeux.donnees('moyen');o=[]
    if n:d=L.longs(d,L.MOTS if n==2 else L.NOMS)
    d.update(th=th,splash='off',fsz=f,lang=lg);g=Page(d,l,h)
    try:
        for e in E:
            try:L.va(g,e);o+=[(e,m) for m in g.evaluate('__li.large()')+g.evaluate('__li.atteint()')]
            except Exception as x:o.append((e,'ERREUR '+str(x)[:200]))
        o+=[('*','erreur dans la page : '+x[:200]) for x in g.evaluate('window.__er')]
    finally:g.close()
    return '%d×%d %s %s %s'%(l,h,th,('%g'%(f*100)+' %'),lg),o
VU="""()=>{const o=[],w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement;if(!e||!n.data.trim()||e.closest('script,style,#snack'))continue;const r=document.createRange();r.selectNodeContents(n);if(r.getClientRects().length&&e.checkVisibility({opacityProperty:true,visibilityProperty:true}))o.push(n.data)}
 document.querySelectorAll('input,textarea,select').forEach(e=>{if(e.getClientRects().length)o.push('['+(e.type==='checkbox'?e.checked:e.value)+'|'+(e.placeholder||'')+']')});
 document.querySelectorAll('main svg path,main svg polyline').forEach(e=>{if(e.getClientRects().length&&!e.closest('defs,clipPath,mask,symbol'))o.push('~'+(e.getAttribute('d')||e.getAttribute('points')||''))});
 return o.map(t=>t.replace(/\\s+/g,' ').replace(/\\d\\d:\\d\\d/g,'hh:mm').replace(/\\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun), (?=\\d)/g,'$1 ').trim())}"""   # l'heure avance entre les deux ; la virgule de « Sat, 26 Dec » dépend de l'âge du moteur
# attendre la fin des animations qui ont une fin : un chiffre en train d'apparaître serait lu dans un moteur et pas dans l'autre
FINI="()=>Promise.race([Promise.allSettled(document.getAnimations().filter(a=>a.playState==='running'&&a.effect&&a.effect.getComputedTiming().endTime!==Infinity).map(a=>a.finished)),new Promise(r=>setTimeout(r,1500))]).then(()=>0)"
# points d'un noir absolu : dans une fenêtre WebKit, ce qui n'est pas peint est noir (thème Été, où ce noir n'existe presque pas)
NOIR="async b=>{const i=new Image();i.src='data:image/png;base64,'+b;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const x=c.getContext('2d');x.drawImage(i,0,0);const d=x.getImageData(0,0,c.width,c.height).data;let n=0;for(let k=0;k<d.length;k+=4)if(!(d[k]|d[k+1]|d[k+2]))n++;return n}"
# l'appli tire une phrase au hasard (cinq au plus par message) : toujours la première pour comparer, un moteur plus lent n'en est pas au même tirage (2026-12-27)
UNE="()=>{const h=Math.random;Math.random=()=>h()*.19;renderHome()}"
def memes(a):
    lg,E=a;d=jeux.donnees('moyen');d.update(th='ete',splash='off',lang=lg);R={};I={};o=[];n=0
    def tour(g):
        g.evaluate(UNE)
        for e in E:
            try:L.va(g,e);g.wait_for_timeout(250);g.evaluate(FINI);R.setdefault(e,[]).append(g.evaluate(VU));I.setdefault(e,[]).append(base64.b64encode(g.screenshot()).decode())
            except Exception as x:R.setdefault(e,[]).append(['ERREUR '+str(x)[:200]])
    g=Page(d)
    try:tour(g)
    finally:g.close()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=L.CH);c=b.new_context(viewport={'width':390,'height':844},locale='fr-FR',user_agent=UA,service_workers='block',timezone_id='Europe/Paris')
        c.add_init_script(graines(d)+"addEventListener('DOMContentLoaded',()=>{"+L.JS+"})");q=c.new_page();q.goto(L.U,wait_until='domcontentloaded');q.wait_for_function('()=>!!(window.CARNET_OK&&window.__li&&window.__t9)');q.evaluate(L.RAPPEL);q.wait_for_timeout(1200);tour(q)
        for e,J in I.items():
            if len(J)==2:
                w,k=(q.evaluate(NOIR,x) for x in J)
                if w>k+300:o.append((e,'un morceau de page effacé dans WebKit : %d points noirs, %d dans Chromium'%(w,k)))
        b.close()
    for e,(x,y) in R.items():
        n+=len(x);X,Y=collections.Counter(x),collections.Counter(y);S,C=list((X-Y).elements()),list((Y-X).elements())
        if S or C or len(x)<8:o.append((e,'affiché autrement : WebKit %s, Chromium %s'%([t[:70] for t in S[:4]],[t[:70] for t in C[:4]])))
    return lg,o,n
def parcours():
    """les gestes d'une personne, par les vrais boutons de l'appli"""
    R=[];d=jeux.donnees('peu');d.update(th='ete',splash='off');g=Page(d);D="JSON.parse(localStorage.getItem('carnet-seances')).sessions";SAC="async()=>(await bkList()).length"
    def ok(c,t,x=''):R.append((bool(c),t,x))
    def touche(q,ms=350):g.evaluate("q=>{const e=[...document.querySelectorAll(q)].find(e=>e.getClientRects().length);if(!e)throw Error('absent : '+q);e.click()}",q);g.wait_for_timeout(ms)
    def tape(q,t,ms=300):g.evaluate("([q,t])=>{const e=document.querySelector(q);if(!e)throw Error('absent : '+q);e.focus();e.value=t;e.dispatchEvent(new Event('input',{bubbles:true}))}",[q,t]);g.wait_for_timeout(ms)
    def notee(s):return s and s.get('ex')==['Dips'] and (s['perf']['Dips'].get('sets') or [{}])[0].get('r')==17
    try:
        n=g.evaluate(D+'.length');g.evaluate("()=>{__t9.openForm();const l=document.querySelector('[data-plclr],#cPlanPick [data-plpick=\"\"][aria-pressed=\"false\"]');if(l)l.click()}");g.wait_for_timeout(300)
        g.evaluate("()=>s9Pick(1)");g.wait_for_timeout(400);touche('#s9pick [data-ex="Dips"]');g.evaluate("()=>document.getElementById('gsheet').click()");g.wait_for_timeout(400);tape('#cPerf input[data-pk="r"]','17');touche('#ok',900)
        ok(g.evaluate(D+'.length')==n+1 and notee(g.evaluate(D+'.at(-1)')),'une séance notée est enregistrée',json.dumps(g.evaluate(D+'.at(-1)'))[:300])
        g.evaluate("()=>__t9.bkSnap('man')");k=g.evaluate(SAC);g.rouvre()
        ok(g.evaluate(D+'.length')==n+1 and notee(g.evaluate("__t9.S.sessions.at(-1)")),'l\'appli rouverte : la séance est toujours là');ok(k>0 and g.evaluate(SAC)>=k,'… et la sauvegarde automatique aussi',[k,g.evaluate(SAC)])
        t=g.evaluate("()=>ckEnc(JSON.stringify({app:'carnet-de-seances',format:1,data:JSON.parse(JSON.stringify(packData()))}),'motdepasse')");g.evaluate("()=>{__t9.S.sessions=[];__t9.save();location.hash='#reglages-donnees'}");g.wait_for_timeout(500);v=g.evaluate(D+'.length')
        touche('[data-bk="imp"]');tape('#bk7c',t);touche('[data-bk="code"]');tape('#ckP','pas le bon');touche('[data-ckopen]',1500);faux=g.evaluate("document.getElementById('ckE').textContent");tape('#ckP','motdepasse');touche('[data-ckopen]',1800)
        touche('[data-bkm="replace"]');touche('#bkGo',700);g.evaluate("()=>{const e=document.getElementById('bkGo');if(e)e.click()}");g.wait_for_timeout(900)
        ok('Dips' not in t and v==0 and faux=='Mot de passe incorrect.' and g.evaluate(D+'.length')==n+1 and notee(g.evaluate(D+'.at(-1)')),'sauvegarde avec mot de passe : illisible sans lui, et tout revient avec lui',[v,faux,g.evaluate(D+'.length')])
        # demande du propriétaire : dans « Test max du mois », toucher un exercice montre sa courbe sans ouvrir le clavier (aucun champ ne prend la main)
        g.evaluate("()=>{location.hash='#records'}");g.wait_for_timeout(600);V=[]
        for x in g.evaluate("[...document.querySelectorAll('[data-tstv]')].map(e=>e.dataset.tstv)"):touche('[data-tstv="%s"]'%x);V.append([x]+g.evaluate("()=>[(document.activeElement||{}).tagName,document.querySelectorAll('[data-tstv][aria-pressed=\"true\"],[data-tstv][aria-expanded=\"true\"],[data-tstv].on').length]"))
        ok(len(V)>2 and all(t!='INPUT' and n==1 for _,t,n in V),'test max du mois : toucher un exercice montre sa courbe, sans clavier',V)
        E=g.evaluate('window.__er');ok(not E,'aucune erreur pendant ces gestes',E)
    except Exception as x:ok(0,'parcours interrompu',str(x)[:300])
    finally:g.close()
    return R
def main(a):
    if not python():print('impossible ici : WebKit absent de cette machine (apt-get update, puis apt-get install -y --no-install-recommends webkit2gtk-driver gir1.2-webkit2-4.1 python3-gi libgl1-mesa-dri xvfb)');return 3
    t=time.time();E=[e for e in a if e in L.ECRANS+L.RARES] or L.ECRANS+L.RARES;G=collections.defaultdict(list);nt=0;P=[]
    with ProcessPoolExecutor(4) as ex:
        A=[ex.submit(mesure,(c,E)) for c in TAILLES];B=[ex.submit(memes,(lg,E[i::2])) for lg in('fr','en') for i in(0,1) if E[i::2]];C=ex.submit(parcours) if not a or 'gestes' in a else None
        for f in A:
            q,o=f.result()
            for x in o:G[x].append(q)
        for f in B:
            q,o,n=f.result();nt+=n
            for x in o:G[x].append(q)
        if C:P=C.result()
    for (e,x),Q in sorted(G.items()):print(' ✗ %-18s %s  [%s]'%(e,x[:300],', '.join(Q[:4])))
    for c,x,y in P:print(('  ok ' if c else ' ✗ ')+x+('' if c else ' : '+str(y)))
    b=len(G)+sum(not c for c,_,_ in P);print('WEBKIT : %d écrans en %d tailles, %d textes comparés avec Chromium, %d parcours, %d problème(s) (%.0f s)'%(len(E),len(TAILLES),nt,len(P),b,time.time()-t));return 1 if b else 0
if __name__=='__main__':sys.exit(main(sys.argv[1:]))
