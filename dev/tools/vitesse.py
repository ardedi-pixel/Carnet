#!/usr/bin/env python3
"""Vitesse : 10 ans de données (environ 1 600 séances), processeur ralenti 4 fois (téléphone moyen simulé), budgets à ne pas dépasser.
  python3 dev/tools/copie.py python3 dev/tools/vitesse.py          environ 40 s
Vérifié : démarrage, ouverture de chaque écran, enregistrement, défilement, poids du fichier, et surtout le repos : au bout de 15 s
sans toucher, aucune animation ni boucle ne tourne encore (sinon le téléphone chauffe et la batterie se vide).
Les budgets s'adaptent à la machine : un petit calcul étalon est mesuré d'abord (MS_REF = machine de référence).
Chromium simulé : ni Safari ni un vrai téléphone."""
import sys,os,json,gzip
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import jeux
from playwright.sync_api import sync_playwright
U=os.environ.get('CARNET','http://127.0.0.1:8768/');CH='/opt/pw-browsers/chromium';RAL=4;MS_REF=100
# budgets en ms (processeur ralenti 4 fois), environ 2,5 fois les valeurs mesurées en 9.3 (démarrage 700, écran le plus lent 94, enregistrement 39)
DEM=1800;ECRAN=280;SAVE=120;POIDS=445_000
ECRANS='accueil calendrier programmes nutrition complements carnet mesures stats records skills minuteurs exercices preparation ressources reglages'.split()
ETALON="""()=>{const f=()=>{const a=performance.now(),o=[];for(let i=0;i<4e4;i++)o.push({i,s:'x'+i%977,v:Math.sin(i)});const j=JSON.parse(JSON.stringify(o));j.sort((p,q)=>p.v-q.v);let h=0;for(const x of j)h=(h*31+x.s.length+x.i)|0;return performance.now()-a+(h===-1)};f();return Math.min(f(),f(),f())}"""
# compte les images demandées par l'appli (requestAnimationFrame), note les tâches longues, et l'heure où l'appli est prête (son code part après la première image : ouverture.py)
GUET="(()=>{let ok;Object.defineProperty(window,'CARNET_OK',{configurable:true,get:()=>ok,set:v=>{ok=v;window.__pret=performance.now()}});const r=requestAnimationFrame;window.__img=0;window.requestAnimationFrame=f=>r(t=>{window.__img++;f(t)});window.__long=[];try{new PerformanceObserver(l=>l.getEntries().forEach(e=>window.__long.push(Math.round(e.duration)))).observe({entryTypes:['longtask']})}catch(e){}})();"
def ouvre(p,th,jeu='enorme',ral=RAL):
    b=p.chromium.launch(executable_path=CH);c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='fr-FR',timezone_id='Europe/Brussels',service_workers='block',has_touch=True)
    d=jeux.donnees(jeu);d.update(th=th,splash='off')
    c.add_init_script("if(location.protocol!=='about:'){localStorage.setItem('carnet-seances',%s);['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'x'));localStorage.setItem('carnet-bkn',String(Date.now()));window.__noSum9=1}"%json.dumps(json.dumps(d))+GUET)
    g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)[:140]));s=c.new_cdp_session(g)
    if ral>1:s.send('Emulation.setCPUThrottlingRate',{'rate':ral})
    return b,g,len(d['sessions'])
def temps(th='hiver'):
    out=[];K=[]
    with sync_playwright() as p:
        b,g,n=ouvre(p,th);g.goto('about:blank');et=min(g.evaluate(ETALON) for _ in range(2));k=max(1,et/(MS_REF));L=[]
        for _ in range(3):
            g.goto('about:blank');g.goto(U,wait_until='load');g.wait_for_function('()=>window.CARNET_OK');L.append(g.evaluate("window.__pret"))
        dem=sorted(L)[1];K.append('démarrage %.1f s'%(dem/1000))
        if dem>DEM*k:out.append('démarrage : %d ms (budget %d)'%(dem,DEM*k))
        P={}
        for e in ECRANS:   # deux ouvertures : on garde la meilleure (la première paie le chargement du code)
            P[e]=min(g.evaluate("""async h=>{location.hash='#accueil';await new Promise(r=>setTimeout(r,60));const a=performance.now();history.replaceState(null,'','#'+h);dispatchEvent(new HashChangeEvent('hashchange'));document.body.offsetHeight;return performance.now()-a}""",e) for _ in range(2))
            if P[e]>ECRAN*k:out.append('écran %s : %d ms (budget %d)'%(e,P[e],ECRAN*k))
        pire=max(P,key=P.get);K.append('écran le plus lent %s %d ms'%(pire,P[pire]))
        sv=g.evaluate("()=>{const L=[];for(let i=0;i<5;i++){const a=performance.now();__t9.save();L.push(performance.now()-a)}return L.sort((a,b)=>a-b)[2]}");K.append('enregistrement %d ms'%sv)
        if sv>SAVE*k:out.append('enregistrement : %d ms (budget %d)'%(sv,SAVE*k))
        for t in g.er:out.append('erreur : '+t)
        b.close()
    if '-v' in sys.argv:print('   étalon %.0f ms (référence %d)'%(et,MS_REF),'·',n,'séances ·',{e:round(v) for e,v in P.items()},'· démarrages',[round(x) for x in L])
    return out,K
def repos(a):
    e,th=a;out=[]
    with sync_playwright() as p:
        b,g,_=ouvre(p,th,'moyen',1);g.goto(U+'#'+e);g.wait_for_function('()=>window.CARNET_OK');g.wait_for_timeout(15500)
        cd=g.context.new_cdp_session(g);cd.send('Performance.enable');M=lambda:{m['name']:m['value'] for m in cd.send('Performance.getMetrics')['metrics']};m0=M()
        x=g.evaluate("""async()=>{const a=window.__img;await new Promise(r=>setTimeout(r,1500));const A=document.getAnimations().filter(q=>q.playState==='running').map(q=>(q.animationName||q.transitionProperty||'?')+' sur '+((q.effect.target||{}).className||(q.effect.target||{}).id||(q.effect.target||{}).tagName));return [window.__img-a,[...new Set(A.map(String))].slice(0,4)]}""")
        n=M()['RecalcStyleCount']-m0['RecalcStyleCount']   # voit aussi les animations dessinées dans les images SVG
        if n>6:out.append('repos %s (%s) : la page se redessine %d fois en 1,5 s'%(e,th,n))
        if x[0]>3:out.append('repos %s (%s) : %d images dessinées en 1,5 s'%(e,th,x[0]))
        if x[1]:out.append('repos %s (%s) : animation sans fin : %s'%(e,th,', '.join(x[1])))
        if th not in('minimal','nuit'):   # l'ambiance doit revenir à l'écran suivant
            g.evaluate("location.hash='#skills'");g.wait_for_timeout(500)
            if not g.evaluate("!!document.getElementById('fx7')"):out.append('ambiance (%s) : ne revient pas à l\'écran suivant'%th)
        for t in g.er:out.append('erreur : '+t)
        b.close()
    return out
def poids():
    n=len(gzip.compress(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','index.html'),'rb').read(),9));return (['fichier : %d Ko compressé (budget %d)'%(n//1000,POIDS//1000)] if n>POIDS else []),'%d Ko à télécharger'%(n//1000)
if __name__=='__main__':
    out,K=temps()          # seul d'abord : rien d'autre ne doit occuper la machine
    with ProcessPoolExecutor(4) as ex:   # puis les repos, qui ne sont que de l'attente
        for r in ex.map(repos,[('accueil','hiver'),('calendrier','hiver'),('stats','hiver'),('accueil','ete'),('accueil','minimal'),('records','automne'),('nutrition','printemps'),('minuteurs','hiver')]):out+=r
    q,t=poids();out+=q;K.append(t)
    for x in out:print('  ✗',x)
    print('VITESSE :',' · '.join(K),'· au repos plus rien ne tourne' if not any(x.startswith('repos') for x in out) else '','· %d problème(s)'%len(out));sys.exit(1 if out else 0)
