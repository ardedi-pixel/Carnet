#!/usr/bin/env python3
"""Mise à jour d'un téléphone : la dernière version publiée est installée et remplie, puis remplacée par celle-ci, avec le vrai service worker.
  python3 dev/tools/maj.py            depuis la dernière version de main dont le numéro est différent
  python3 dev/tools/maj.py b32ba08    depuis ce commit (un téléphone pas ouvert depuis longtemps)
Contrôles : la nouvelle version s'ouvre du premier coup, aucune donnée ne change, chaque écran s'ouvre sans erreur, l'ancienne copie hors
ligne est effacée, l'appli s'ouvre sans réseau, et un retour à l'ancienne version (si la nouvelle posait problème) garde tout aussi. Un
téléphone neuf, ouvert une seule fois avec réseau, a la copie hors ligne complète et s'ouvre ensuite sans réseau. Puis la mise à jour suivante :
la copie du téléphone s'ouvre d'abord, sans attendre le site, et « Mettre à jour » installe la nouvelle version.
Simulé dans Chromium : ni Safari ni un vrai iPhone."""
import sys,os,io,re,json,time,shutil,subprocess,tarfile,tempfile,threading
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import copie,jeux
from hasard import PAGES
R=[]
def ok(c,t,x=''):R.append(bool(c));print(('  ok  ' if c else ' ÉCHEC ')+t+('' if c or not x else ' : '+str(x)[:300]),flush=True)
def git(*a):return subprocess.run(['git',*a],cwd=copie.RAC,capture_output=True,check=True).stdout
version=lambda c:json.loads(git('show',c+':version.json'))['v']
ICI=json.load(open(os.path.join(copie.RAC,'version.json')))['v']
def derniere():
    try:return next((c for c in git('log','--format=%H','origin/main','--','version.json').decode().split() if version(c)!=ICI),None)
    except subprocess.CalledProcessError:return None
def pose(c,d):
    """les fichiers publiés dans ce commit"""
    with tarfile.open(fileobj=io.BytesIO(git('archive','--format=tar',c,'.',':(exclude)dev',':(exclude)graphify-out',':(exclude)essai'))) as t:t.extractall(d,filter='data')
    date(d)
N=[0]
def date(d):
    """chaque mise en ligne est plus récente que la précédente (le petit serveur de test répond « pas changé » d'après la date des fichiers)"""
    N[0]+=1;t=time.time()+60*N[0]
    for r,_,F in os.walk(d):
        for f in F:os.utime(os.path.join(r,f),(t,t))
class Lent(copie.Muet):
    ATT=0
    def do_GET(s):time.sleep(Lent.ATT);super().do_GET()
class Site:
    """toujours la même adresse : c'est elle qui relie l'appli à ses données et à sa copie hors ligne"""
    def __init__(s,d):s.d=d;s.p=0
    def ouvre(s):s.s=copie.Serveur(('127.0.0.1',s.p),lambda *a,**k:Lent(*a,directory=s.d,**k));s.p=s.s.server_address[1];threading.Thread(target=s.s.serve_forever,daemon=True).start();return 'http://127.0.0.1:%d/'%s.p
    def ferme(s):s.s.shutdown();s.s.server_close()
LIRE="JSON.parse(localStorage.getItem('carnet-seances'))"
ETAT={'upd','lastSeen','bilanSeen','musSeen','ptab','xtab','ntab','tab'}   # heure et derniers onglets ouverts : changent en visitant les écrans
def garde(a,b):return all(k in b and (k in ETAT or garde(a[k],b[k])) for k in a) if isinstance(a,dict) and isinstance(b,dict) else a==b
def ecart(a,b):return [k for k in a if k not in ETAT and not garde(a[k],b.get(k))]   # un réglage ajouté par la nouvelle version n'est pas une perte
def attend(g,js,arg=None,t=12):
    """relit la page jusqu'à une réponse vraie : wait_for_function prend une promesse pour un oui, sans attendre sa réponse"""
    f=time.time()+t
    while time.time()<f:
        if g.evaluate(js,arg):return True
        g.wait_for_timeout(120)
    return False
LISTE=['./']+[f.strip("'") for f in re.search(r'const F=\[([^\]]*)\]',open(os.path.join(copie.RAC,'sw.js'),encoding='utf-8').read())[1].split(',')]   # ce que sw.js garde sur le téléphone
ENTIERE="async([n,L])=>{if(!await caches.has(n))return false;const U=(await (await caches.open(n)).keys()).map(q=>q.url),r=await navigator.serviceWorker.getRegistration();return !!(r&&r.active)&&L.every(f=>U.includes(new URL(f,location.href).href))}"
PARTIE="([n,a])=>caches.keys().then(k=>k.includes(n)&&(n===a||!k.includes(a)))"   # la nouvelle copie a pris la relève, l'ancienne est effacée
def ecrans(g):
    """ouvre chaque écran ; renvoie ceux qui posent problème"""
    P=[]
    for p in PAGES:
        n=len(g.er);g.evaluate("h=>{location.hash='#'+h}",p);g.wait_for_timeout(110)
        if len(g.er)>n or g.locator('#pageErr').count():P.append(p+' '+' '.join(g.er[n:])[:120])
    g.evaluate("location.hash='#accueil'");g.wait_for_timeout(150);return P
def essai(c):
    from playwright.sync_api import sync_playwright
    d=tempfile.mkdtemp(prefix='carnet-maj-');W=Site(d);va=version(c);cache=lambda v:'carnet-v'+v.replace('.','-')
    try:
        pose(c,d);U=W.ouvre()
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');x=b.new_context(viewport={'width':390,'height':844},locale='fr-FR')
            x.add_init_script("if(!localStorage.getItem('graine')){localStorage.setItem('graine','1');localStorage.setItem('carnet-seances',%s);['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'1'));localStorage.setItem('carnet-bkn',String(Date.now()))}window.__noSum9=1"%json.dumps(json.dumps(jeux.donnees('moyen',splash='off'))))
            def ouvre():
                g=x.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));g.goto(U);g.wait_for_function("()=>window.__t9||typeof renderHome=='function'",timeout=15000);g.wait_for_timeout(900);return g
            num=lambda g:g.evaluate(copie.VERSION)
            g=ouvre();ok(num(g)==va and not g.er,'%s : installée et ouverte'%va,(num(g),g.er))
            g.evaluate("()=>{const t=window.__t9;if(!t)return;const S=t.S,j=new Date().toLocaleDateString('sv-SE');S.sessions.push({id:'avantmaj',date:j,place:'street',types:['force'],ex:['Dips','Pompes'],perf:{Dips:{s:2,r:12,sets:[{r:12,kg:0},{r:9,kg:0}]},Pompes:{s:1,r:20,kg:0,sec:0,sets:[{r:72,kg:0,t:'w'},{r:20,kg:0}]}},note:'écrite avant la mise à jour'});S.chals=(S.chals||[]).concat([['ve','70 pompes d’affilée','max','Pompes',70,'2025-12-31'],['vf','75 pompes d’affilée','max','Pompes',75,''],['vm','10 km','man','',10,'2025-06-30']].map(([id,n,k,x,tgt,d1])=>({id,n,d:'',k,x,tgt,cur:0,d0:'2025-01-01',d1,st:'done',dn:'2025-06-01',u:1})));S.goals.push({ex:'Dips',target:12,unit:'reps',by:'',done:'2025-05-02'});S.tests[j.slice(0,7)]={Tractions:13,Pompes:38,Dips:22};t.save()}")
            ok(attend(g,"async n=>await caches.has(n)&&(await (await caches.open(n)).keys()).length>=10",cache(va)),'copie hors ligne de la %s en place'%va);avant=g.evaluate(LIRE);g.close()
            copie.copie(d);date(d);g=ouvre();ok(num(g)==ICI,'la %s s\'ouvre dès la première fois'%ICI,num(g))
            ok(not ecart(avant,g.evaluate(LIRE)),'aucune donnée changée à l\'ouverture (%d séances)'%len(avant['sessions']),ecart(avant,g.evaluate(LIRE)))
            P=ecrans(g);ok(not P and not g.er,'%d écrans ouverts sans erreur'%len(PAGES),P or g.er)
            if g.evaluate("!!window.__t9"):g.evaluate("__t9.save()")
            apres=g.evaluate(LIRE);ok(not ecart(avant,apres),'aucune donnée changée après un enregistrement',ecart(avant,apres))
            L=[cache(ICI),cache(va)]
            if not attend(g,PARTIE,L):g.close();g=ouvre()   # une fois sur cinquante, le navigateur garde l'ancienne copie tant que l'appli reste ouverte, sans qu'aucune demande de l'appli soit en cours : elle doit partir à l'ouverture suivante
            z=attend(g,PARTIE,L) and attend(g,ENTIERE,[cache(ICI),LISTE])
            ok(z,'copie hors ligne remplacée au plus tard à la deuxième ouverture, complète (%d fichiers)'%len(LISTE),g.evaluate("caches.keys()"));g.close()
            y=b.new_context(viewport={'width':390,'height':844},locale='fr-FR');h=y.new_page();h.goto(U);ok(attend(h,ENTIERE,[cache(ICI),LISTE]),'téléphone neuf : copie hors ligne complète dès la première ouverture');h.close()
            W.ferme();h=y.new_page();h.goto(U)
            try:h.wait_for_function("()=>window.__t9",timeout=8000);z=num(h)==ICI
            except Exception:z=False
            ok(z,'téléphone neuf : s\'ouvre ensuite sans réseau');y.close()
            g=ouvre();ok(num(g)==ICI and not ecart(apres,g.evaluate(LIRE)) and not g.er,'sans réseau : la %s s\'ouvre avec toutes les données'%ICI,(num(g),g.er));g.close()
            pose(c,d);W.ouvre();g=ouvre()
            if num(g)!=va:attend(g,PARTIE,[cache(va),cache(ICI)],20);g.close();g=ouvre()   # depuis la 9.3 : la copie du téléphone d'abord, la version en ligne à l'ouverture suivante
            P=ecrans(g);z=g.evaluate(LIRE);ok(num(g)==va and not P and not g.er and not ecart(avant,z),'retour à la %s : tout s\'ouvre, rien n\'est perdu'%va,(num(g),P,g.er,ecart(avant,z)));b.close()
    finally:
        try:W.ferme()
        except Exception:pass
        shutil.rmtree(d,ignore_errors=True)
def suivante():
    """de cette version à la prochaine (la même, renumérotée) : la copie du téléphone s'ouvre tout de suite, même si le site ne répond pas ; la mise à jour est
    proposée, un toucher l'installe ; une page coupée en route ou la page d'un wifi public ne remplace jamais l'appli"""
    from playwright.sync_api import sync_playwright
    d=tempfile.mkdtemp(prefix='carnet-maj2-');W=Site(d);V1=V=None
    def publie(v,page=None,seule=False):
        """seule : la page est à jour chez l'hébergeur, pas encore sw.js"""
        vieux=open(os.path.join(d,'sw.js'),encoding='utf-8').read() if seule else '';copie.copie(d);f=os.path.join(d,'index.html');h=open(f,encoding='utf-8').read().replace("const APP_V='%s'"%ICI,"const APP_V='%s'"%v);open(f,'w',encoding='utf-8').write(page(h) if page else h)
        open(os.path.join(d,'version.json'),'w').write('{"v":"%s"}'%v);s=os.path.join(d,'sw.js');k=open(s,encoding='utf-8').read().replace("const C='carnet-v%s'"%ICI.replace('.','-'),"const C='carnet-v%s'"%v.replace('.','-'));open(s,'w',encoding='utf-8').write(vieux or k);date(d)
    try:
        copie.copie(d);date(d);U=W.ouvre()
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');x=b.new_context(viewport={'width':390,'height':844},locale='fr-FR')
            x.add_init_script("if(!localStorage.getItem('graine')){localStorage.setItem('graine','1');localStorage.setItem('carnet-seances',%s);['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'1'));localStorage.setItem('carnet-bkn',String(Date.now()))}window.__noSum9=1"%json.dumps(json.dumps(jeux.donnees('moyen',splash='off'))))
            def ouvre(att=700):
                g=x.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));t=time.time();g.goto(U,wait_until='commit');g.wait_for_function("()=>window.CARNET_OK===1",timeout=20000);g.t=time.time()-t;g.wait_for_timeout(att);return g
            num=lambda g:g.evaluate(copie.VERSION);cache=lambda v:'carnet-v'+v.replace('.','-')
            def maj(g):
                """touche « Mettre à jour » et attend la page suivante"""
                g.wait_for_selector('#updGo',timeout=9000);g.evaluate("window.__avant=1");g.click('#updGo');g.wait_for_function("()=>!window.__avant&&window.CARNET_OK===1",timeout=25000);g.wait_for_timeout(500)
            g=ouvre();ok(attend(g,ENTIERE,[cache(ICI),LISTE],20),'prochaine mise à jour : copie hors ligne de la %s en place'%ICI);avant=g.evaluate(LIRE);g.close()
            Lent.ATT=5;g=ouvre();ok(num(g)==ICI and g.t<2.5,'site qui met 5 s à répondre : l\'appli s\'ouvre quand même tout de suite','%.1f s'%g.t);g.close();time.sleep(5.2);Lent.ATT=0
            publie('99.0.0',lambda h:h[:len(h)//2]);g=ouvre();maj(g);ok(num(g)==ICI and not g.er and g.evaluate("!location.search"),'page coupée en route pendant « Mettre à jour » : la copie du téléphone reste, l\'appli marche',(num(g),g.er));g.close()
            publie('99.0.0',lambda h:'<!DOCTYPE html><html><head><title>Connexion au wifi</title></head><body>Accepter</body></html>');g=ouvre(5200);z=num(g)==ICI;g.close();W.ferme();g=ouvre();ok(z and num(g)==ICI,'page d\'un wifi public à la place de l\'appli : jamais gardée',num(g));g.close();W.ouvre()
            publie('99.0.1');g=ouvre();ok(num(g)==ICI,'nouvelle version publiée : la copie du téléphone s\'ouvre d\'abord',num(g))
            maj(g);ok(num(g)=='99.0.1' and not g.er and g.evaluate("!location.search&&!document.getElementById('upd')"),'« Mettre à jour » : la nouvelle version, tout de suite',(num(g),g.er));ok(not ecart(avant,g.evaluate(LIRE)),'aucune donnée changée',ecart(avant,g.evaluate(LIRE)));g.close()
            g=ouvre();ok(num(g)=='99.0.1','… et aux ouvertures suivantes',num(g));attend(g,PARTIE,[cache('99.0.1'),cache(ICI)],20);g.close()
            publie('99.0.2');g=ouvre();a=num(g);z=attend(g,ENTIERE,[cache('99.0.2'),LISTE],20) and attend(g,PARTIE,[cache('99.0.2'),cache('99.0.1')],20);g.close();g=ouvre();ok(z and a=='99.0.1' and num(g)=='99.0.2','sans toucher « Mettre à jour » : la nouvelle version à l\'ouverture suivante',(a,num(g)));g.close()
            publie('99.0.3',seule=True);g=ouvre(5500);a=num(g);g.close();g=ouvre();ok(a=='99.0.2' and num(g)=='99.0.3','page publiée avant sw.js (délai de l\'hébergeur) : prise derrière, à l\'ouverture suivante aussi',(a,num(g)));g.close()
            W.ferme();g=ouvre();ok(num(g)=='99.0.3' and not g.er and not ecart(avant,g.evaluate(LIRE)),'… et sans réseau',(num(g),g.er));b.close()
    finally:
        Lent.ATT=0
        try:W.ferme()
        except Exception:pass
        shutil.rmtree(d,ignore_errors=True)
if __name__=='__main__':
    c=sys.argv[1] if len(sys.argv)>1 else derniere()
    if not c:print('MISE À JOUR : version publiée introuvable ici (git fetch origin main)');sys.exit(3)
    for f in(lambda:essai(c),suivante):
        try:f()
        except Exception as e:ok(False,'le contrôle s\'est arrêté',str(e).split('\n')[0])
    print('MISE À JOUR : %s vers %s, %d / %d'%(version(c),ICI,sum(R),len(R)));sys.exit(0 if all(R) else 1)
