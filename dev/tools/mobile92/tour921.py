# 9.2.1 : bugs trouvés au tour complet (décembre 2026). À lancer depuis ce dossier, serveur local sur 8768 ; environ 1 min.
import sys,json,datetime as dt,threading,http.server,functools,time,os
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
RAC=os.environ.get('RAC') or os.path.abspath('../../..');U=os.environ.get('CARNET','http://127.0.0.1:8768/');L=[]
def ok(c,m,d=''):L.append(bool(c));print(('OK   ' if c else 'FAIL ')+m+(' : '+str(d) if d!='' else ''))
def D(n):return (dt.date.today()+dt.timedelta(days=n)).isoformat()
SEED=json.load(open('../../seed.json'));SEED.update(musSeen=2,bilanSeen=(dt.date.today().replace(day=1)-dt.timedelta(days=1)).isoformat()[:7],lastSeen=int(time.time()*1000))
def opn(b,data,w=390,h=844,lang='fr',url=U):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,locale='fr-BE' if lang=='fr' else 'en-GB')
    c.add_init_script('window.__noSum9=1;if(!sessionStorage.getItem("seeded")){localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(data))+');localStorage.setItem("carnet-info","x");localStorage.setItem("carnet-inst","1");localStorage.setItem("carnet-bkn",String(Date.now()));sessionStorage.setItem("seeded","1")}')
    pg=c.new_page();pg.er=[];pg.on('pageerror',lambda e:pg.er.append(str(e)));pg.goto(url);pg.wait_for_timeout(2400);return c,pg
def S3(L):return {'s':len(L),'r':max(L),'kg':0,'sec':0,'sets':[{'r':r,'kg':0,'sec':0} for r in L]}
def ses(i,n,perf):return dict(id=i,date=D(n),place='street',types=['force'],ex=list(perf),perf=perf,u=1)
def donnees(b):
    EM={'s':1,'r':81,'kg':0,'sec':0,'sets':[{'r':81,'kg':0,'sec':0}],'fm':'emom','em':{'n':0,'rpm':0,'tot':81}}
    PY=dict(S3([1,2,3,4,5,4,3,2,1]),fm='pyr',py={'L':[1,2,3,4,5,4,3,2,1],'b':5})
    d=dict(SEED,sessions=[ses('a',-100,{'Dips':S3([18]*3)}),ses('b',-10,{'Dips':S3([25,22,20])}),ses('c',-1,{'Dips':EM,'Tractions':PY})],recs=[{'name':'Dips','unit':'reps','hist':[{'d':D(-100),'v':18},{'d':D(-10),'v':25}]}],
      goals=[{'ex':'Dips','target':50,'unit':'reps','done':D(-1)}],chals=[{'id':'z','n':'40 dips','k':'max','x':'Dips','tgt':40,'d0':D(-30),'st':'on'},{'id':'t','n':'60 en une seance','k':'tot','x':'Dips','tgt':600,'d0':D(-30),'st':'on'}],fav=['Dips','Tractions'])
    c,pg=opn(b,d);E=pg.evaluate
    ok(E("goalCur(__t9.S.goals[0])")==25,'objectif « 50 dips » : EMOM de 81 ignoré',E("goalCur(__t9.S.goals[0])"))
    E("checkGoals()");ok(not E("__t9.S.goals[0].done"),'objectif marqué atteint à tort : rouvert')
    ok(E("chCur(__t9.S.chals[0])")==25,'défi « répétitions en une série » : EMOM ignoré');ok(E("chCur(__t9.S.chals[1])")==81,'défi « total en une séance » : EMOM compté')
    ok(E("bestIn('Dips','%s','%s')"%(D(-30),D(0)))==['reps',25],'« il y a 3 mois / aujourd\'hui » : EMOM ignoré')
    ok(E("bilData('%s','%s').prog.length"%(D(-5),D(0)))==0,'bilan et PDF : ni EMOM ni pyramide dans les performances')
    ok(E("shPerf(__t9.S.sessions[2].perf['Tractions'],'Tractions')")=='Pyramide 1→5→1 · 25 rép.','image partagée : pyramide',E("shPerf(__t9.S.sessions[2].perf['Tractions'],'Tractions')"))
    ok(E("shPerf(__t9.S.sessions[2].perf['Dips'],'Dips')")=='EMOM · 81 rép.','image partagée : EMOM');ok(E("shPerf(__t9.S.sessions[1].perf['Dips'],'Dips')")=='3 × 20–25','image partagée : séries inégales',E("shPerf(__t9.S.sessions[1].perf['Dips'],'Dips')"));ok(E("shPerf(__t9.S.sessions[0].perf['Dips'],'Dips')")=='3 × 18','image partagée : séries égales')
    mx="Math.max(...__t9.S.recs[0].hist.map(h=>h.v))"
    E("delSession('b')");pg.wait_for_timeout(300);ok(E(mx)==18,'séance supprimée : le record redescend',E(mx));pg.click('#undo');pg.wait_for_timeout(300);ok(E(mx)==25 and E("__t9.S.sessions.length")==3,'« Annuler » : séance et record reviennent')
    E("delSession('c')");pg.wait_for_timeout(300);ok(E(mx)==25,'supprimer un EMOM ne touche pas au record');ok(not pg.er,'aucune erreur',pg.er);c.close()
def jour(b):
    NUIT="()=>{const R=Date,add=26*3600e3,N=function(...a){return a.length?new R(...a):new R(R.now()+add)};N.prototype=R.prototype;N.now=()=>R.now()+add;N.parse=R.parse;N.UTC=R.UTC;window.Date=N;window.__av=1}"
    for nom,pre,att in (('accueil','1',True),('formulaire ouvert','__t9.openForm()',False),('minuteur en cours',"tmStart({k:'emom',n:3,iv:60,target:8,ex:''})",False)):
        c,pg=opn(b,SEED);pg.evaluate(pre);pg.wait_for_timeout(400);pg.evaluate(NUIT);pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))");pg.wait_for_timeout(2500)
        ok((pg.evaluate("window.__av")!=1)==att,'lendemain, '+nom+' : '+('page rechargée' if att else 'rien n\'est interrompu'))
        if nom.startswith('form'):pg.evaluate("close()");pg.wait_for_timeout(500);pg.evaluate("dayTurn()");pg.wait_for_timeout(2000);ok(pg.evaluate("window.__av")!=1,'formulaire fermé : page rechargée ensuite')
        c.close()
    c,pg=opn(b,SEED);pg.evaluate("window.__av=1;document.dispatchEvent(new Event('visibilitychange'))");pg.wait_for_timeout(1200);ok(pg.evaluate("window.__av")==1,'même jour : pas de rechargement');c.close()
def ecrans(b):
    for w,h,lang in ((390,844,'fr'),(375,667,'fr'),(320,568,'fr'),(390,844,'en'),(375,667,'en')):
        c,pg=opn(b,dict(SEED,lang=lang,th='hiver'),w,h,lang);pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(700);bad=[]
        for i in range(12):
            r=pg.evaluate("(()=>{const H=document.querySelector('.calhead'),n=document.querySelector('#next').getBoundingClientRect(),h=H.querySelector('h2'),t=document.querySelector('#today').getBoundingClientRect(),g=document.createRange();g.selectNodeContents(h);const q=g.getBoundingClientRect();return [h.textContent,n.right<=H.getBoundingClientRect().right+1&&n.width>=40,q.right<=t.left+1]})()")
            if not(r[1] and r[2]):bad.append(r)
            pg.click('#prev');pg.wait_for_timeout(60)
        ok(not bad,'calendrier %d px %s : flèches dans le cadre sur 12 mois'%(w,lang),bad or '')
        pg.evaluate("location.hash='#conseils'");pg.wait_for_timeout(600);ok(pg.evaluate("(L=>L.length>2&&L.every(b=>{const r=b.getBoundingClientRect(),z=b.closest('.panel').getBoundingClientRect();return r.left>=z.left+8&&r.right<=z.right-8}))([...document.querySelectorAll('.adv .btn')])"),'ressources %d px %s : boutons dans leur carte'%(w,lang))
        if w==390:
            pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(500);t=pg.evaluate("(()=>{const h=document.querySelector('.dh h3');return [h.textContent,getComputedStyle(h).textTransform]})()");ok(t[1]=='none','date du jour sans majuscule au mois (%s)'%lang,t[0])
            pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(500);ok(pg.evaluate("getComputedStyle(document.querySelector('.btn .pl6 .plus')).color===getComputedStyle(document.querySelector('.btn .pl6').parentElement).color"),'« + » du bouton principal : couleur du texte')
            pg.evaluate("__t9.openForm()");pg.wait_for_timeout(400);t=pg.inner_text('.s9empty');ok(t==('Ajoute les exercices que tu as faits, puis note tes séries.' if lang=='fr' else 'Add the exercises you did, then log your sets.'),'formulaire vide : texte juste (%s)'%lang,t)
        c.close()
def reseau(b):
    MUET={'on':False,'err':False};VU=[]
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a):pass
        def end_headers(self):self.send_header('Cache-Control','no-store');super().end_headers()  # sinon le navigateur répond depuis son propre cache et le test ne prouve rien
        def compte(self):VU.append((MUET['on'],self.path))
        def do_GET(self):
            self.compte()
            if MUET['on']:time.sleep(12)
            if MUET['err']:self.send_response(503);self.end_headers();return
            try:super().do_GET()
            except Exception:pass
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=RAC));s.daemon_threads=True;threading.Thread(target=s.serve_forever,daemon=True).start();V='http://127.0.0.1:%d/'%s.server_port
    def t(c):
        q=c.new_page();t0=time.time();q.goto(V,wait_until='domcontentloaded',timeout=11000);q.wait_for_function('()=>window.CARNET_OK',timeout=9000);z=time.time()-t0   # prête à servir, pas seulement affichée (le code vient après la première image)
        v=q.evaluate("typeof openForm==='function'?document.title:''");q.close();return z,v
    for nom,k in (('réseau normal',None),('réseau muet','on'),('serveur en panne (503)','err')):
        c=b.new_context(locale='fr-BE');pg=c.new_page();pg.goto(V);pg.evaluate("navigator.serviceWorker.ready");pg.wait_for_timeout(1500);pg.close()
        if k:MUET[k]=True
        try:
            z,v=t(c);ok(z<3.2 and 'Carnet' in v,'%s : appli ouverte'%nom,'%.1f s'%z)
            if k=='on':
                t1=time.time()
                while not any(m for m,_ in VU) and time.time()-t1<9:time.sleep(.2)   # la copie s'ouvre d'abord ; la page n'est redemandée au site que 4 s plus tard (sw.js)
                ok(any(m for m,_ in VU),'réseau muet : la demande est bien partie vers le serveur')
        except Exception as e:ok(False,nom+' : reste blanche',str(e)[:60])
        if k:MUET[k]=False
        c.close()
    c=b.new_context(locale='fr-BE');pg=c.new_page();pg.goto(V);pg.evaluate("navigator.serviceWorker.ready");pg.wait_for_timeout(1500);s.shutdown();s.server_close()
    try:z,v=t(c);ok(z<3 and 'Carnet' in v,'sans réseau du tout : appli ouverte','%.1f s'%z)
    except Exception as e:ok(False,'sans réseau',str(e)[:80])
    c.close()
def run(f):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        try:f(b)
        except Exception as e:ok(False,f.__name__+' : exception',str(e)[:200])
        b.close()
with ThreadPoolExecutor(4) as ex:list(ex.map(run,[reseau] if 'reseau' in sys.argv else [donnees,jour,ecrans,reseau]))
print('TOTAL',sum(L),'/',len(L))
