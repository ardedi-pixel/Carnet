#!/usr/bin/env python3
"""Sûreté des données et des erreurs (v9.3) : chaque cas où une séance pouvait être perdue, rejoué dans Chromium.
  python3 dev/tools/surete.py            -> tout (serveur local sur le port 8768 déjà lancé, ou variable CARNET)
Cas : deux fenêtres ouvertes, tout effacé depuis l'autre fenêtre, stockage vidé pendant l'usage, données illisibles (avec et sans
sauvegarde automatique), espace plein, page qui plante, démarrage qui plante, code illisible ou page coupée en route, fermeture puis réouverture, sauvegarde puis restauration à
l'identique (fichier, mot de passe), anciennes données (v5) et données abîmées au hasard, « Annuler » après être passé à un autre jour ou dans
une saisie, double toucher sur une corbeille, appli quittée ou saisie fermée aussitôt la dernière lettre tapée.
Simulé dans Chromium : ni Safari ni un vrai iPhone."""
import sys,os,json,random,copy,urllib.request
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright
import jeux
U=os.environ.get('CARNET','http://127.0.0.1:8768/')+'index.html';EXE='/opt/pw-browsers/chromium';R=[]
def ok(c,t,x=''):R.append((bool(c),t));print(('  ok  ' if c else ' ÉCHEC ')+t+('' if c or not x else ' : '+str(x)[:300]),flush=True)
def ctx(b,d,**kw):
    c=b.new_context(viewport={'width':390,'height':844},service_workers='block',locale='fr-FR',**kw);t=d if isinstance(d,str) else json.dumps(d)
    c.add_init_script("if(!localStorage.getItem('graine')){localStorage.setItem('graine','1');"+("localStorage.setItem('carnet-seances',%s);"%json.dumps(t) if t else '')+"['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'1'));localStorage.setItem('carnet-bkn',String(Date.now()))}window.__noSum9=1")
    return c
def page(c,h='',w=700):
    p=c.new_page();p.er=[];p.on('pageerror',lambda e:p.er.append(str(e)));p.goto(U+h);p.wait_for_timeout(w);return p
NEW="__t9.S.sessions.push({id:'%s',date:new Date().toLocaleDateString('sv-SE'),place:'street',types:[],ex:['Dips'],perf:{Dips:{s:3,r:10}}});__t9.save()"
ids=lambda p:p.evaluate("(JSON.parse(localStorage.getItem('carnet-seances')||'{}').sessions||[]).map(s=>s.id)")
def fenetres(b):
    c=ctx(b,jeux.donnees('peu'));A=page(c);B=page(c);n=len(ids(A));A.evaluate(NEW%'dansA');B.wait_for_timeout(250)
    ok('dansA' in B.evaluate("__t9.S.sessions.map(s=>s.id)"),'deux fenêtres : la séance ajoutée dans l\'une apparaît dans l\'autre sans rien toucher')
    # la deuxième est figée pendant une saisie : elle ne reprend pas les données, mais réunit au moment d'enregistrer
    B.evaluate("__t9.openForm()");A.evaluate(NEW%'pendant');B.wait_for_timeout(250);ok('pendant' not in B.evaluate("__t9.S.sessions.map(s=>s.id)") and B.locator('#sheet.open').count()==1,'deux fenêtres : une saisie en cours n\'est pas dérangée')
    B.evaluate(NEW%'dansB');I=ids(B);ok(len(I)==n+3 and {'dansA','pendant','dansB'}<=set(I),'deux fenêtres : les séances des deux sont gardées à l\'enregistrement',I[-4:])
    ok(not A.er+B.er,'deux fenêtres : aucune erreur',A.er+B.er)
    B.evaluate("document.querySelector('#sheet').classList.remove('open')");A.evaluate("Object.keys(localStorage).filter(k=>/^carnet/.test(k)).forEach(k=>localStorage.removeItem(k))");B.wait_for_timeout(900)
    ok(not ids(B),'tout effacé dans une fenêtre : l\'autre ne remet pas les données');c.close()
    # l'autre dort pendant que la première note une séance ; à son réveil elle enregistre toute seule (« bon retour ») : elle doit d'abord avoir lu
    c=ctx(b,jeux.donnees('peu'));A=page(c);B=page(c);B.evaluate("()=>{setTimeout(()=>{const t=Date.now();while(Date.now()-t<700);window.name=String(t);document.dispatchEvent(new Event('visibilitychange'))},50)}");A.wait_for_timeout(150);A.evaluate(NEW%'veille');A.wait_for_timeout(1900)
    V=[ids(A)]+[p.evaluate("__t9.S.sessions.map(s=>s.id)") for p in (A,B)];ok(all('veille' in v for v in V) and B.evaluate("__t9.S.lastSeen>+window.name"),'séance notée pendant que l\'autre fenêtre dormait : toujours là après son réveil',[v[-2:] for v in V]);c.close()
    # l'autre dort pendant une vraie suppression (Réglages) : au réveil, elle ne doit rien remettre
    def efface(p):
        p.evaluate("location.hash='#reglages-donnees'");p.wait_for_timeout(400);p.click('[data-wipeopen]');p.fill('#wpQ','supprimer');return lambda:p.click('#wpGo')
    c=ctx(b,jeux.donnees('peu'));A=page(c);B=page(c);go=efface(A)   # 1. bloquée 1,5 s : elle redevient visible sans avoir encore rien appris
    B.evaluate("()=>{setTimeout(()=>{const t=Date.now();while(Date.now()-t<1500);document.dispatchEvent(new Event('visibilitychange'))},50)}");A.wait_for_timeout(200);go();A.wait_for_timeout(4200)
    ok(not ids(A),'tout supprimé pendant que l\'autre fenêtre dormait : rien ne revient à son réveil',ids(A));c.close()
    # les deux moments où cela arrivait encore (une fois sur trente), provoqués à coup sûr : clés retirées l'une après l'autre pendant qu'elle dort, et ordre des écritures de la suppression
    c=ctx(b,jeux.donnees('peu'));A=page(c);B=page(c);B.evaluate("()=>{setTimeout(()=>{const t=Date.now();while(Date.now()-t<600);},50)}");A.wait_for_timeout(150)
    A.evaluate("['carnet-seances','carnet-rev'].forEach(k=>localStorage.removeItem(k))");A.wait_for_timeout(1700);ok(not ids(A),'… même si elle voit les données disparaître une par une : elle ne réécrit rien avant de repartir de zéro',ids(A));c.close()
    c=ctx(b,jeux.donnees('peu'));A=page(c);go=efface(A)
    A.evaluate("()=>{const P=Storage.prototype,s=P.setItem,r=P.removeItem;window.name='';P.setItem=function(k,v){window.name+='+'+k+' ';return s.call(this,k,v)};P.removeItem=function(k){window.name+='-'+k+' ';return r.call(this,k)}}");go();A.wait_for_timeout(900);o=A.evaluate('window.name').split()
    ok(o[:1]==['+carnet-gen'] and '-carnet-seances' in o and '-carnet-gen' not in o,'… la marque « tout est effacé », que l\'autre fenêtre lira même si elle dormait, est posée avant la première suppression',o[:4]);c.close()
    c=ctx(b,jeux.donnees('peu'));c.add_init_script("addEventListener('storage',e=>e.stopImmediatePropagation())");A=page(c);B=page(c);go=efface(A);go();A.wait_for_timeout(3200)   # 2. réveillée plus tard, un nouveau carnet déjà commencé
    A.evaluate(NEW%'apres');A.wait_for_timeout(200);B.evaluate("document.dispatchEvent(new Event('visibilitychange'))");B.wait_for_timeout(1500);B.evaluate("__t9.save()");B.wait_for_timeout(200)
    ok(ids(A)==['apres'] and B.evaluate("__t9.S.sessions.map(s=>s.id)")==['apres'],'… même si un nouveau carnet a été commencé entre-temps : lui seul est gardé',ids(A));c.close()
def vide(b):
    c=ctx(b,jeux.donnees('peu'));A=page(c);n=len(ids(A));A.evaluate("localStorage.removeItem('carnet-seances');localStorage.removeItem('carnet-rev');document.dispatchEvent(new Event('visibilitychange'))");A.wait_for_timeout(200)
    ok(len(ids(A))==n,'stockage vidé pendant que l\'appli est ouverte : réécrit depuis la mémoire');c.close()
def coupee(b):
    # l'iPhone coupe parfois la base des sauvegardes automatiques quand l'appli passe en arrière-plan
    c=ctx(b,jeux.donnees('peu'));A=page(c);r=A.evaluate("async()=>{await __t9.bkSnap('man');(await bkDb()).close();const vu=(await bkList()).length;(await bkDb()).close();const id=await __t9.bkSnap('man');return [vu,!!id,(await bkList()).length]}")
    ok(r==[1,True,2],'connexion aux sauvegardes automatiques coupée : rouverte toute seule, rien ne manque',r);c.close()
def sansbase(b):
    # base des sauvegardes impossible (navigation privée, téléphone plein) : « Remplacer » doit le dire avant d'agir
    c=ctx(b,jeux.donnees('peu'));c.add_init_script("IDBFactory.prototype.open=function(){throw new Error('non')}");A=page(c,'#reglages-donnees',900);n=len(ids(A))
    A.click('[data-bk="imp"]');A.fill('#bk7c',json.dumps({'sessions':[]}));A.click('[data-bk="code"]');A.click('[data-bkm="replace"]');A.click('#bkGo');A.wait_for_timeout(300)
    t=A.locator('#bkGo').inner_text();ok(t=='Remplacer sans sauvegarde' and len(ids(A))==n,'remplacer sans sauvegarde possible : c\'est dit avant, rien n\'est encore changé',[t,len(ids(A))])
    A.click('#bkGo');A.wait_for_timeout(500);v=len(ids(A));A.click('#snack button');A.wait_for_timeout(400);ok(v==0 and len(ids(A))==n,'… et « Annuler » remet les données d\'avant',[v,len(ids(A))]);c.close()
def essai(b):
    # la version d'essai (essai/) partage le stockage du site : « Supprimer toutes mes données » ne doit toucher que ses propres clés
    c=ctx(b,jeux.donnees('peu'));A=page(c);n=len(ids(A));A.close();B=c.new_page();B.goto(U.replace('index.html','essai/'));B.wait_for_timeout(2500);B.evaluate("()=>{for(const s of ['#onb','#inst','#splash']){const e=document.querySelector(s);if(e)e.remove()}location.hash='#reglages-donnees'}");B.wait_for_timeout(500)
    v=B.evaluate("Object.keys(localStorage).filter(k=>/^carnet-essai-/.test(k)).length");B.evaluate("document.querySelector('[data-wipeopen]').click()");B.fill('#wpQ','supprimer');B.evaluate("document.getElementById('wpGo').click()");B.wait_for_timeout(2600)
    ok(v>0 and n>0 and len(ids(B))==n,'version d\'essai : supprimer ses données ne touche pas à celles de la vraie appli',[v,n,len(ids(B))]);c.close()
def bientot(p,js,arg=None,ms=9000):
    """attend un résultat au lieu d'une durée fixe : sur une machine chargée, une restauration prend plus d'une demi-seconde"""
    try:p.wait_for_function(js,arg=arg,timeout=ms);return True
    except Exception:return False
def illisible(b):
    t=json.dumps(jeux.donnees('peu'));c=ctx(b,t[:len(t)//2]);A=page(c,w=1200)
    ok(A.evaluate("localStorage.getItem('carnet-abime')")==t[:len(t)//2],'données illisibles : gardées de côté, mot pour mot');ok('Données illisibles' in A.locator('#gbox').inner_text(),'données illisibles : c\'est dit clairement')
    with A.expect_download() as d:A.click('[data-abx]')
    ok(open(d.value.path(),encoding='utf-8').read()==t[:len(t)//2],'données illisibles : le fichier exporté est complet');A.evaluate("__t9.save()");ok(len(A.evaluate("localStorage.getItem('carnet-abime')"))==len(t)//2,'données illisibles : toujours là après un enregistrement');ok(not A.er,'données illisibles : aucune erreur',A.er);c.close()
    c=ctx(b,'{"sessions":[{"id":"deux');c.add_init_script("if(!localStorage.getItem('carnet-abime'))localStorage.setItem('carnet-abime','{premier fichier, plus long que le deuxième, déjà mis de côté')");A=page(c)
    ok(A.evaluate("localStorage.getItem('carnet-abime')")=='{premier fichier, plus long que le deuxième, déjà mis de côté\n\n{"sessions":[{"id":"deux','données illisibles une deuxième fois : les deux fichiers sont gardés');c.close()
    c=ctx(b,jeux.donnees('peu'));A=page(c);n=len(ids(A));A.evaluate("__t9.bkSnap('man')");A.wait_for_timeout(250);A.evaluate("Object.defineProperty(document,'hidden',{value:true});localStorage.setItem('carnet-seances','{\"sessions\":[{\"id\":')");A.reload();A.wait_for_timeout(1200)
    ok('Données retrouvées' in A.locator('#gbox').inner_text(),'données illisibles avec une sauvegarde automatique : elle est proposée');A.click('[data-bkr]');A.wait_for_selector('#bkGo');A.wait_for_timeout(450);A.click('#bkGo')
    bientot(A,"()=>/Confirmer/.test((document.getElementById('bkGo')||{}).textContent||'')");A.wait_for_timeout(450);A.click('#bkGo');bientot(A,'n=>__t9.S.sessions.length===n',n);A.wait_for_timeout(200);ok(len(ids(A))==n,'… et la restauration remet toutes les séances',len(ids(A)));c.close()
def plein(b):
    c=ctx(b,jeux.donnees('peu'));A=page(c);A.evaluate("(()=>{const o=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='carnet-seances'&&!window.LIBRE)throw new DOMException('plein','QuotaExceededError');return o.call(this,k,v)}})()");A.evaluate(NEW%'plein');A.wait_for_timeout(250)
    ok(A.locator('#bkWarn').count()==1 and 'plein' in A.evaluate("__t9.S.sessions.map(s=>s.id)"),'espace plein : signalé, la séance reste en mémoire');A.evaluate("window.LIBRE=1;__t9.save()");A.wait_for_timeout(150);ok('plein' in ids(A) and A.locator('#bkWarn').count()==0,'place libérée : enregistrée, l\'alerte disparaît');c.close()
def plante(b):
    c=ctx(b,jeux.donnees('peu'));A=page(c);A.evaluate("window.__rm=__t9.S;Object.defineProperty(__t9.S,'skills',{get(){throw new Error('essai')},configurable:true})");A.evaluate("location.hash='#skills'");A.wait_for_timeout(300)
    ok(A.locator('#pageErr').is_visible(),'page qui plante : message clair au lieu d\'un écran vide');A.evaluate("location.hash='#accueil'");A.wait_for_timeout(300);ok(A.locator('#pageErr').count()==0 and A.locator('#vHome').is_visible() and len(A.locator('#vHome').inner_text())>40,'page qui plante : les autres pages marchent toujours')
    ok('essai' in (A.evaluate("localStorage.getItem('carnet-err')") or ''),'l\'erreur est notée sur le téléphone (rapport technique)')
    A.evaluate("setTimeout(()=>{throw new TypeError(\"Cannot read properties of undefined (reading 'Tractions de Paul') of 'perf' \\\"Ma note\\\"\")},0)");A.wait_for_timeout(120);j=A.evaluate("localStorage.getItem('carnet-err')")
    ok("'perf'" in j and 'Paul' not in j and 'Ma note' not in j,'rapport technique : ni nom d\'exercice ni texte de la personne',j[-160:]);A.reload();A.wait_for_timeout(600);A.evaluate("location.hash='#reglages-sauve'");A.wait_for_timeout(300);c.close()
    c=ctx(b,jeux.donnees('peu'));c.route('**/index.html',lambda r:(lambda x:r.fulfill(response=x,body=x.text().replace("load(local,1);if(!S.onb","throw new Error('démarrage');load(local,1);if(!S.onb")))(r.fetch()));A=page(c)
    ok(A.locator('#secours').is_visible() and 'Récupérer mes données' in A.locator('#secours').inner_text(),'démarrage qui plante : écran de secours')
    with A.expect_download() as d:A.click('#secours button:nth-of-type(2)')
    j=json.load(open(d.value.path(),encoding='utf-8'));ok(j['app']=='carnet-de-seances' and len(j['data']['sessions'])==8,'écran de secours : les données récupérées sont une sauvegarde complète');c.close()
def secours(b):
    """rien ne doit laisser l'écran d'ouverture affiché sans fin : code que le téléphone ne sait pas lire, page coupée (le navigateur le signale, ou pas), page très lente"""
    VU="()=>{const e=document.getElementById('secours');return !!e&&e.checkVisibility()&&e.innerText}"
    c=ctx(b,jeux.donnees('peu'));c.route('**/index.html',lambda r:(lambda x:r.fulfill(response=x,body=x.text().replace("const APP_V='","const const APP_V='",1)))(r.fetch()));A=page(c);v=A.evaluate(VU)
    ok(v and 'Récupérer mes données' in v,'code illisible par le téléphone : écran de secours visible, avec les données',v);c.close()
    import http.server,threading,time
    H=urllib.request.urlopen(U).read();ETAT={}
    class Q(http.server.BaseHTTPRequestHandler):
        def log_message(s,*a):pass
        def do_GET(s):
            if s.path!='/':s.send_error(404);return
            s.send_response(200);s.send_header('Content-Type','text/html; charset=utf-8');s.send_header('Content-Length',str(len(H)));s.end_headers();i=0
            for n,pause in ETAT['envoi']:s.wfile.write(H[i:n]);s.wfile.flush();i=n;time.sleep(pause)
    W=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=W.serve_forever,daemon=True).start();LG="document.documentElement.textContent.length"
    def arrive(*envoi):   # la page arrive par morceaux (octets, puis attente) ; la montre de la page est avancée à la main
        ETAT['envoi']=envoi;c=ctx(b,'');A=c.new_page();A.er=[];A.on('pageerror',lambda e:A.er.append(str(e)));A.clock.install();A.goto('http://127.0.0.1:%d/'%W.server_address[1],wait_until='commit');bientot(A,"()=>typeof window.secours==='function'");A.wait_for_timeout(400);return c,A
    def passe(A,s):
        try:A.clock.fast_forward(s*1000)
        except Exception as e:A.er.append(str(e).split('\n')[0])
        A.wait_for_timeout(120);return A.evaluate(VU)
    for t,n in [('dans le code',len(H)//2),('dans les styles',60000)]:
        c,A=arrive((n,0));x=passe(A,8);y=passe(A,8);ok(not x and y and 'Réessayer' in y and 'données' not in y and not A.er,'connexion coupée '+t+', à la toute première ouverture : « Réessayer » quand plus rien n\'arrive depuis 8 s, sans parler de données à qui n\'en a pas',[x,y,A.er]);c.close()
    c,A=arrive((len(H)//2,3),(len(H),0));passe(A,8);y=passe(A,8);z=bientot(A,"()=>window.CARNET_OK===1&&!document.getElementById('secours')");ok(y and z and A.locator('#onb').is_visible() and not A.er,'page arrêtée longtemps, puis repartie : le message s\'efface dès que l\'appli est arrivée en entier',[y,z,A.er]);c.close()
    # réseau très lent, mais la page avance : l'écran d'ouverture reste là (ni message, ni écran vide), même après une minute
    m=len(H)//10;c,A=arrive(*[(m*k,.4) for k in range(1,10)],(len(H),0));V=[];n=0
    for _ in range(7):
        if not bientot(A,"n=>"+LG+">n",n):V.append('page arrêtée');break
        n=A.evaluate(LG);v=passe(A,8);V.append(v or not A.evaluate("()=>{const e=document.getElementById('splash');e.getAnimations().forEach(a=>a.finish());const s=getComputedStyle(e);return !window.CARNET_FIN&&s.opacity==='1'&&s.visibility==='visible'&&e.checkVisibility()}"))
    z=bientot(A,"()=>window.CARNET_OK===1");ok(not any(V) and z and not A.er,'réseau très lent mais la page avance : l\'écran d\'ouverture reste, sans message ni écran vide, puis l\'appli s\'ouvre',[V,z,A.er]);c.close();W.shutdown();W.server_close()
def reouvre(b):
    c=ctx(b,jeux.donnees('moyen'));A=page(c);A.evaluate("(()=>{const S=__t9.S;S.notes={Dips:'essai'};S.meas.taille.push({d:new Date().toLocaleDateString('sv-SE'),v:81});__t9.save()})()");v=A.evaluate("localStorage.getItem('carnet-seances')");A.close();B=page(c);w=B.evaluate("(()=>{__t9.save();return localStorage.getItem('carnet-seances')})()")
    x,y=json.loads(v),json.loads(w);D=[k for k in x if k not in('upd','lastSeen','bilanSeen') and x[k]!=y.get(k)];ok(not D,'fermée puis rouverte : tout est identique',D)
    # sauvegarde complète puis restauration sur un téléphone vide
    with B.expect_download() as d:B.evaluate("location.hash='#reglages-data'");B.evaluate("document.body.insertAdjacentHTML('beforeend','<button id=\"zx\" data-bk=\"exp\"></button>');document.getElementById('zx').click()")
    f=open(d.value.path(),encoding='utf-8').read();c2=ctx(b,'');N=page(c2);N.evaluate("(async t=>{const p=await __t9.bkParse(t);await __t9.bkApply('replace',p.data)})",f);N.wait_for_timeout(400);z=json.loads(N.evaluate("localStorage.getItem('carnet-seances')"));D=[k for k in y if k not in('upd','lastSeen','lang','onb') and y[k]!=z.get(k)];ok(not D,'sauvegarde puis restauration sur un autre téléphone : tout est identique',D)
    t=N.evaluate("(async t=>{const e=await ckEnc(t,'motdepasse');return [e,ckIsEnc(JSON.parse(e)),e.includes('Tractions')]})",f);ok(t[1] and not t[2],'sauvegarde avec mot de passe : illisible sans lui');c.close();c2.close()
# « Annuler » : le carnet et la saisie en cours, avant le geste et après l'annulation (cas à cas : le robot touche « Annuler » tout de suite, jamais après être passé à un autre jour)
# nouvelle séance libre, même un jour où le programme en prévoit une : le résultat ne dépend pas du jour où le contrôle est lancé
LIBRE="__t9.openForm();{const l=document.querySelector('[data-plclr],#cPlanPick [data-plpick=\"\"][aria-pressed=\"false\"]');if(l)l.click()}"
ETAT="()=>{const f=__t9.form,p=JSON.parse(JSON.stringify(packData()));return JSON.stringify([p.nut&&p.nut.days,p.recov,p.exg,f&&[f.ex,f.pl||{},f.rp||{},f.ex.map(x=>{const q=f.perf[x]||{};return [q.sets,q.pre||0]})]])}"
HIER="(()=>{const d=new Date();d.setDate(d.getDate()-1);return d.toLocaleDateString('sv')})()"
def annule(b):
    CL="s=>{const e=[...document.querySelectorAll(s)].filter(e=>e.getClientRects().length)[0];if(!e)throw Error('absent : '+s);e.click()}"
    def cas(h,avant,geste,entre,t):
        c=ctx(b,jeux.donnees('moyen'),reduced_motion='reduce');A=page(c,h,900)
        def va(L):
            for x in L:
                if x.startswith('('):A.evaluate(x)
                elif '=' in x and x[0]=='#' and ' ' not in x.split('=')[0]:A.fill(*x.split('=',1))
                else:A.evaluate(CL,x)
                A.wait_for_timeout(250)
        va(avant);a=A.evaluate(ETAT);va(geste);z=A.evaluate(ETAT);va(entre);A.click('#undo',timeout=2500);A.wait_for_timeout(250);r=A.evaluate(ETAT)
        a,z,r=map(json.loads,(a,z,r));ok(z!=a and r==a and not A.er,t,['rien n\'a changé avant « Annuler »' if z==a else [[x,y] for x,y in zip(a,r) if x!=y],A.er]);return c,A
    ouvre="(()=>{const i=PLN().it.find(i=>i.st==='plan'&&!i.sid&&i.sn.ex.length>1);plLog(i.id)})()"
    cas('#nutrition',[],['[data-ne]','#gbox [data-eq="del"]'],['[data-nu="prev"]'],'aliment retiré, jour d\'avant ouvert, puis « Annuler » : il revient dans son jour')[0].close()
    cas('',['(()=>{rcSheet(%s)})()'%HIER,'#gbox [data-rcf="mo:4"]','#gbox [data-rca="ok"]','(()=>{rcSheet()})()'],['#gbox [data-rcf="mo:2"]','#gbox [data-rca="ok"]'],['(()=>{rcSheet(%s)})()'%HIER],'récupération notée, autre jour ouvert, puis « Annuler » : l\'autre jour n\'est pas touché')[0].close()
    cas('',[ouvre],['[data-lbrepl]','#lbRq=Dips lestés','[data-lbpickq]'],[],'exercice remplacé dans une séance prévue, puis « Annuler » : les séries prévues reviennent, l\'exercice créé repart')[0].close()
    c=ctx(b,jeux.donnees('moyen'),reduced_motion='reduce');A=page(c,'',900);A.evaluate(ouvre);A.wait_for_timeout(250);A.evaluate(CL,'[data-lbrepl]');A.wait_for_timeout(250)
    L0=A.evaluate("()=>__t9.form.ex.slice()");P=A.evaluate("()=>[...document.querySelectorAll('[data-lbpick]')].map(e=>e.dataset.lbpick)");A.fill('#lbRq',L0[1].lower());A.evaluate(CL,'[data-lbpickq]');A.wait_for_timeout(250);L=A.evaluate("()=>__t9.form.ex")
    ok(L==L0 and P and not set(P)&set(L0),'remplacer par un exercice déjà dans la séance : ni proposé, ni accepté (il était compté deux fois)',[L,P]);c.close()
    cas('',['(()=>{'+LIBRE+'})()','#redo'],['[data-s9m="0:0"]','[data-s9del="0:0"]'],[],'série supprimée d\'une séance reprise, puis « Annuler » : tout revient')[0].close()
def frappe(b):
    # l'appli passe en arrière-plan juste après la dernière lettre, avant la fin de la frappe : ce qui est tapé doit déjà être écrit
    F="""([s,v,k])=>{const e=document.querySelector(s);e.focus();e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));const a=(localStorage.getItem(k)||'').includes(v);
      Object.defineProperty(document,'hidden',{get:()=>true,configurable:true});document.dispatchEvent(new Event('visibilitychange'));return [a,(localStorage.getItem(k)||'').includes(v)]}"""
    for t,h,ouvre,s,v,k in [('une note','#carnet',"noteOpen('')",'#nbB','dernier mot','carnet-seances'),('une séance','',"__t9.openForm();document.getElementById('redo').click()",'#cPerf input[data-pk="r"]','8641','carnet-draft9'),('un programme','#programmes','plEdit()','#plN','Programme du soir','carnet-pldraft9')]:
        c=ctx(b,jeux.donnees('moyen'),reduced_motion='reduce');A=page(c,h,900);A.evaluate("()=>{%s}"%ouvre);A.wait_for_timeout(600);r=A.evaluate(F,[s,v,k]);ok(r==[False,True] and not A.er,t+' : l\'appli quittée aussitôt la dernière lettre tapée, rien n\'est perdu',[r,A.er]);c.close()
    # saisie fermée (toucher à côté) aussitôt le dernier chiffre tapé : « Reprendre ma saisie » doit le retrouver
    c=ctx(b,jeux.donnees('moyen'),reduced_motion='reduce');A=page(c,'',900);A.evaluate("()=>{__t9.openForm();document.getElementById('redo').click()}");A.wait_for_timeout(600)
    r=A.evaluate("()=>{const e=document.querySelector('#cPerf input[data-pk=\"r\"]');e.focus();e.value='8641';e.dispatchEvent(new Event('input',{bubbles:true}));document.getElementById('sheet').click();return [!__t9.form,(localStorage.getItem('carnet-draft9')||'').includes('8641')]}")
    ok(r==[True,True] and not A.er,'une séance : saisie fermée aussitôt le dernier chiffre tapé, le brouillon l\'a gardé',[r,A.er]);c.close()
# le milieu du bouton, seulement s'il est vraiment sous le doigt (rien par-dessus)
VISE="s=>{for(const e of document.querySelectorAll(s)){e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2,o=document.elementFromPoint(x,y);if(r.width&&o&&(o===e||e.contains(o)))return [x,y]}return null}"
def vise(A,s):
    for _ in range(15):   # la feuille monte, la liste s'affiche
        A.wait_for_timeout(200);q=A.evaluate(VISE,s)
        if q:return q
# double toucher sur une corbeille (geste courant au pouce) : une seule ligne part, et « Annuler » la rend
def double(b):
    D=jeux.donnees('moyen');D['goals']=[{'ex':x,'target':99,'unit':'reps','by':'','done':''} for x in ('Tractions','Dips','Pompes')]
    TOUT="()=>{const p=JSON.parse(JSON.stringify(packData())),e=__t9.plEd;return [p.goals,p.exg,(__t9.form||{}).ex||0,e?e.ts.map(t=>[t.n,t.dow||0,t.ex.map(z=>[z.x,z.s||0,z.r||0])]):0]}"
    for t,h,ouvre,s,n,un in [
        ('un objectif','#progres',"__t9.S.ptab='records';__t9.save();route()",'[data-gdel]','__t9.S.goals.length',1),
        ('un exercice de ma liste','',"__t9.openForm();s9Pick(1);document.getElementById('edit').click()",'[data-rm]','__t9.S.exg.flatMap(g=>g[1]).length',1),
        ('une séance d\'un programme','#programmes','plEdit(__t9.S.plan.progs[0].id)','[data-plt-rm]','__t9.plEd.ts.length',1),
        ('un aliment compris, pas encore ajouté','#nutrition',"document.getElementById('nt9in').value='2 oeufs, 200 g de riz, 150 g de poulet';document.querySelector('[data-nt9=\"go\"]').click()",'[data-nt9rm]','document.querySelectorAll("[data-nt9rm]").length',0)]:
        c=ctx(b,D,reduced_motion='reduce');A=page(c,h,900);A.evaluate('()=>{%s}'%ouvre)
        q=vise(A,s);a=A.evaluate(TOUT);n0=A.evaluate('()=>'+n)
        if q:A.mouse.click(*q);A.wait_for_timeout(70);A.mouse.click(*q);A.wait_for_timeout(300)
        n1=A.evaluate('()=>'+n);r=a
        if un:
            try:A.click('#undo',timeout=1500);A.wait_for_timeout(250);r=A.evaluate(TOUT)
            except Exception:r='pas de « Annuler »'
        ok(bool(q) and n1==n0-1 and r==a and not A.er,'double toucher pour supprimer '+t+' : un seul part'+(', « Annuler » le rend' if un else ''),[bool(q),n0,n1,r if isinstance(r,str) else r==a,A.er]);c.close()
    # vrais touchers sur écran tactile : le deuxième tombe sur ce que le premier vient d'ouvrir, de fermer ou d'armer. Il ne doit rien faire
    def doigt(h,ouvre,s,n=2,ms=90):
        c=ctx(b,D,reduced_motion='reduce',has_touch=True,is_mobile=True);A=page(c,h,700);A.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove();%s}"%ouvre);q=vise(A,s)
        for i in range(n if q else 0):
            if i:A.wait_for_timeout(ms)
            A.touchscreen.tap(*q)
        A.wait_for_timeout(500);A.q=q;return A
    FEU="document.getElementById('gsheet').classList.contains('open')"
    for t,h,ouvre,s,bon in [
        ('le « + » du calendrier : aucun type de séance coché tout seul','#calendrier',"__t9.S.plan.it=[];__t9.save();route()",'#fab',"__t9.form&&!__t9.form.types.length"),
        ('fermer la dictée : rien de coché dessous','',"__t9.openForm();document.getElementById('s9vox').click()",'[data-vx=close]',"__t9.form&&!__t9.form.types.length&&!"+FEU),
        ('« Une autre… » : aucune séance recopiée toute seule','',LIBRE,'#s9past','!__t9.form.ex.length&&'+FEU),
        ('« Reporter… » : la séance prévue n\'est pas passée','#calendrier',"plMore(__t9.S.plan.it.find(i=>i.st==='plan').id)",'[data-pla^="move"]',"__t9.S.plan.it.some(i=>i.st==='plan')&&!__t9.S.plan.it.some(i=>i.st==='skip')&&"+FEU),
        ('une étape de skill : les étapes validées restent','#skills',"document.querySelector('[data-sksel=backlever]').click()",'[data-sk="backlever:4"]','Object.keys(__t9.S.skills.backlever||{}).length===5'),
        ('une tranche de pyramide : une seule part','#minuteurs',"Object.assign(__t9.S.tmc,{pyTop:10,pyR:[{a:1,b:4,x:10,y:20},{a:5,b:8,x:25,y:40},{a:9,b:10,x:60,y:90}]});document.querySelector('[data-tmtab=pyr]').click()",'[data-rdl]','__t9.S.tmc.pyR.length===2'),
        ('« Effacer le ressenti » : effacé, rien de noté à la place','',"const z=__t9.S.sessions.filter(x=>x.feel).pop();__t9.openForm(z.date,z.id);for(let e=document.getElementById('cFeel');e;e=e.parentElement)if(e.tagName==='DETAILS')e.open=true;const f=document.getElementById('fFeel');f.value=3;f.dispatchEvent(new Event('input',{bubbles:true}))",'[data-fclr]','!__t9.form.feel'),
        ('agenda des compléments : rien d\'exporté tout seul','#complements','spSettings()','[data-sp=agenda]','!(__t9.S.supp.ics||{}).at&&'+FEU)]:
        A=doigt(h,ouvre,s);ok(A.q and A.evaluate('()=>!!(%s)'%bon) and not A.er,'double toucher, '+t,[bool(A.q),A.er]);A.context.close()
    # « touche encore pour confirmer » : un double toucher ne confirme pas ; un deuxième toucher voulu, si
    for t,h,ouvre,s,n in [
        ('supprimer un réglage de minuteur','#minuteurs',"__t9.S.presets=['a','b'].map(i=>({id:i,k:'emom',name:'EMOM '+i,c:{emN:10,emI:60,emT:'',emEx:''}}));document.querySelector('[data-tmtab=emom]').click()",'[data-predel]','__t9.S.presets.length'),
        ('supprimer un lien','#ressources',"__t9.S.links=['a','b'].map(i=>({id:i,t:'Lien '+i,u:'https://exemple.org/'+i,c:'note',k:'',d:'2026-12-01'}));route()",'[data-lkdel]','__t9.S.links.length'),
        ('supprimer un programme archivé','#programmes',"const p=__t9.S.plan.progs[0];p.act=false;p.arch=true;route();document.querySelector('.pl7arch').open=true",'[data-pla^="del"]','__t9.S.plan.progs.length'),
        ('remplacer toutes les données','#reglages',"const d=JSON.parse(JSON.stringify(packData()));d.sessions=d.sessions.slice(0,3);bkPreview({data:d,meta:{}});document.querySelector('[data-bkm=replace]').click()",'#bkGo','__t9.S.sessions.length')]:
        A=doigt(h,ouvre,s,0);n0=A.evaluate('()=>'+n)
        if A.q:A.touchscreen.tap(*A.q);A.wait_for_timeout(90);A.touchscreen.tap(*A.q);A.wait_for_timeout(500)
        n1=A.evaluate('()=>'+n);q=vise(A,s)
        if q:A.touchscreen.tap(*q);A.wait_for_timeout(900)
        n2=A.evaluate('()=>'+n);ok(A.q and n1==n0 and n2<n0 and not A.er,'double toucher pour '+t+' : pas confirmé ; le toucher suivant, si',[n0,n1,n2,A.er]);A.context.close()
    A=doigt('#minuteurs',"document.querySelector('[data-tmtab=emom]').click()",'[data-stp="emN:1"]',6,60);n=A.evaluate('()=>__t9.S.tmc.emN');ok(A.q and n==16,'« + » touché six fois très vite : les six comptent',n);A.context.close()
    # une photo supprimée revient avec « Annuler »
    c=ctx(b,dict(D,photo='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==',useP=True));A=page(c,'#reglages-perso',900);P="()=>[(__t9.S.photo||'').length,!!__t9.S.useP]";a=A.evaluate(P);A.evaluate("()=>document.querySelector('[data-ph6=del]').click()");A.wait_for_timeout(200);z=A.evaluate(P)
    try:A.click('#undo',timeout=1500);A.wait_for_timeout(300)
    except Exception:pass
    ok(a[0]>99 and a[1] and z==[0,False] and A.evaluate(P)==a and not A.er,'photo supprimée puis « Annuler » : elle revient, toujours affichée',[a,z,A.evaluate(P),A.er]);c.close()
CAS={'fenetres':fenetres,'vide':vide,'coupee':coupee,'sansbase':sansbase,'essai':essai,'illisible':illisible,'plein':plein,'plante':plante,'secours':secours,'reouvre':reouvre,'annule':annule,'double':double,'frappe':frappe}
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE)
        for n in ([a for a in sys.argv[1:] if a in CAS] or CAS):
            try:CAS[n](b)
            except Exception as e:ok(False,n+' : le contrôle s\'est arrêté',str(e).split('\n')[0])
        b.close()
    k=sum(1 for r in R if not r[0]);print('SÛRETÉ : %d contrôles, %d échec(s)'%(len(R),k));sys.exit(1 if k else 0)
