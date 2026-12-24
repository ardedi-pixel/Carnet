#!/usr/bin/env python3
"""Mise à jour d'un téléphone : la dernière version publiée est installée et remplie, puis remplacée par celle-ci, avec le vrai service worker.
  python3 dev/tools/maj.py            depuis la dernière version de main dont le numéro est différent
  python3 dev/tools/maj.py b32ba08    depuis ce commit (un téléphone pas ouvert depuis longtemps)
Contrôles : la nouvelle version s'ouvre du premier coup, aucune donnée ne change, chaque écran s'ouvre sans erreur, l'ancienne copie hors
ligne est effacée, l'appli s'ouvre sans réseau, et un retour à l'ancienne version (si la nouvelle posait problème) garde tout aussi. Un
téléphone neuf, ouvert une seule fois avec réseau, a la copie hors ligne complète et s'ouvre ensuite sans réseau.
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
class Site:
    """toujours la même adresse : c'est elle qui relie l'appli à ses données et à sa copie hors ligne"""
    def __init__(s,d):s.d=d;s.p=0
    def ouvre(s):s.s=copie.Serveur(('127.0.0.1',s.p),lambda *a,**k:copie.Muet(*a,directory=s.d,**k));s.p=s.s.server_address[1];threading.Thread(target=s.s.serve_forever,daemon=True).start();return 'http://127.0.0.1:%d/'%s.p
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
LISTE=[f.strip("'") for f in re.search(r'const F=\[([^\]]*)\]',open(os.path.join(copie.RAC,'sw.js'),encoding='utf-8').read())[1].split(',')]   # ce que sw.js garde sur le téléphone
ENTIERE="async([n,L])=>{if(!await caches.has(n))return false;const U=(await (await caches.open(n)).keys()).map(q=>q.url),r=await navigator.serviceWorker.getRegistration();return !!(r&&r.active)&&L.every(f=>U.includes(new URL(f,location.href).href))}"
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
                g=x.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));g.goto(U);g.wait_for_function("window.__t9||typeof renderHome=='function'",timeout=15000);g.wait_for_timeout(900);return g
            num=lambda g:g.evaluate(copie.VERSION)
            g=ouvre();ok(num(g)==va and not g.er,'%s : installée et ouverte'%va,(num(g),g.er))
            g.evaluate("()=>{const t=window.__t9;if(!t)return;const S=t.S,j=new Date().toISOString().slice(0,10);S.sessions.push({id:'avantmaj',date:j,place:'street',types:['force'],ex:['Dips'],perf:{Dips:{s:2,r:12,sets:[{r:12,kg:0},{r:9,kg:0}]}},note:'écrite avant la mise à jour'});S.tests[j.slice(0,7)]={Tractions:13,Pompes:38,Dips:22};t.save()}")
            ok(attend(g,"async n=>await caches.has(n)&&(await (await caches.open(n)).keys()).length>=10",cache(va)),'copie hors ligne de la %s en place'%va);avant=g.evaluate(LIRE);g.close()
            copie.copie(d);date(d);g=ouvre();ok(num(g)==ICI,'la %s s\'ouvre dès la première fois'%ICI,num(g))
            ok(not ecart(avant,g.evaluate(LIRE)),'aucune donnée changée à l\'ouverture (%d séances)'%len(avant['sessions']),ecart(avant,g.evaluate(LIRE)))
            P=ecrans(g);ok(not P and not g.er,'%d écrans ouverts sans erreur'%len(PAGES),P or g.er)
            if g.evaluate("!!window.__t9"):g.evaluate("__t9.save()")
            apres=g.evaluate(LIRE);ok(not ecart(avant,apres),'aucune donnée changée après un enregistrement',ecart(avant,apres))
            z=attend(g,"([n,a])=>caches.keys().then(k=>k.includes(n)&&(n===a||!k.includes(a)))",[cache(ICI),cache(va)]) and attend(g,ENTIERE,[cache(ICI),LISTE])
            ok(z,'copie hors ligne remplacée, complète (%d fichiers)'%len(LISTE),g.evaluate("caches.keys()"));g.close()
            y=b.new_context(viewport={'width':390,'height':844},locale='fr-FR');h=y.new_page();h.goto(U);ok(attend(h,ENTIERE,[cache(ICI),LISTE]),'téléphone neuf : copie hors ligne complète dès la première ouverture');h.close()
            W.ferme();h=y.new_page();h.goto(U)
            try:h.wait_for_function("window.__t9",timeout=8000);z=num(h)==ICI
            except Exception:z=False
            ok(z,'téléphone neuf : s\'ouvre ensuite sans réseau');y.close()
            g=ouvre();ok(num(g)==ICI and not ecart(apres,g.evaluate(LIRE)) and not g.er,'sans réseau : la %s s\'ouvre avec toutes les données'%ICI,(num(g),g.er));g.close()
            pose(c,d);W.ouvre();g=ouvre()
            if num(g)!=va:g.close();g=ouvre()   # réseau lent (plus de 2 s) : la copie du téléphone d'abord, la version en ligne à l'ouverture suivante
            P=ecrans(g);z=g.evaluate(LIRE);ok(num(g)==va and not P and not g.er and not ecart(avant,z),'retour à la %s : tout s\'ouvre, rien n\'est perdu'%va,(num(g),P,g.er,ecart(avant,z)));b.close()
    finally:
        try:W.ferme()
        except Exception:pass
        shutil.rmtree(d,ignore_errors=True)
if __name__=='__main__':
    c=sys.argv[1] if len(sys.argv)>1 else derniere()
    if not c:print('MISE À JOUR : version publiée introuvable ici (git fetch origin main)');sys.exit(3)
    try:essai(c)
    except Exception as e:ok(False,'le contrôle s\'est arrêté',str(e).split('\n')[0])
    print('MISE À JOUR : %s vers %s, %d / %d'%(version(c),ICI,sum(R),len(R)));sys.exit(0 if all(R) else 1)
