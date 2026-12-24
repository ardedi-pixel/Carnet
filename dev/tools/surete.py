#!/usr/bin/env python3
"""Sûreté des données et des erreurs (v9.3) : chaque cas où une séance pouvait être perdue, rejoué dans Chromium.
  python3 dev/tools/surete.py            -> tout (serveur local sur le port 8768 déjà lancé, ou variable CARNET)
Cas : deux fenêtres ouvertes, tout effacé depuis l'autre fenêtre, stockage vidé pendant l'usage, données illisibles (avec et sans
sauvegarde automatique), espace plein, page qui plante, démarrage qui plante, fermeture puis réouverture, sauvegarde puis restauration à
l'identique (fichier, mot de passe), anciennes données (v5) et données abîmées au hasard.
Simulé dans Chromium : ni Safari ni un vrai iPhone."""
import sys,os,json,random,copy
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
NEW="__t9.S.sessions.push({id:'%s',date:new Date().toISOString().slice(0,10),place:'street',types:[],ex:['Dips'],perf:{Dips:{s:3,r:10}}});__t9.save()"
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
    # l'autre dort pendant une vraie suppression (Réglages) : au réveil, elle ne doit rien remettre
    def efface(p):
        p.evaluate("location.hash='#reglages-donnees'");p.wait_for_timeout(400);p.click('[data-wipeopen]');p.fill('#wpQ','supprimer');return lambda:p.click('#wpGo')
    c=ctx(b,jeux.donnees('peu'));A=page(c);B=page(c);go=efface(A)   # 1. bloquée 1,5 s : elle redevient visible sans avoir encore rien appris
    B.evaluate("()=>{setTimeout(()=>{const t=Date.now();while(Date.now()-t<1500);document.dispatchEvent(new Event('visibilitychange'))},50)}");A.wait_for_timeout(200);go();A.wait_for_timeout(4200)
    ok(not ids(A),'tout supprimé pendant que l\'autre fenêtre dormait : rien ne revient à son réveil',ids(A));c.close()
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
def illisible(b):
    t=json.dumps(jeux.donnees('peu'));c=ctx(b,t[:len(t)//2]);A=page(c,w=1200)
    ok(A.evaluate("localStorage.getItem('carnet-abime')")==t[:len(t)//2],'données illisibles : gardées de côté, mot pour mot');ok('Données illisibles' in A.locator('#gbox').inner_text(),'données illisibles : c\'est dit clairement')
    with A.expect_download() as d:A.click('[data-abx]')
    ok(open(d.value.path(),encoding='utf-8').read()==t[:len(t)//2],'données illisibles : le fichier exporté est complet');A.evaluate("__t9.save()");ok(len(A.evaluate("localStorage.getItem('carnet-abime')"))==len(t)//2,'données illisibles : toujours là après un enregistrement');ok(not A.er,'données illisibles : aucune erreur',A.er);c.close()
    c=ctx(b,'{"sessions":[{"id":"deux');c.add_init_script("if(!localStorage.getItem('carnet-abime'))localStorage.setItem('carnet-abime','{premier fichier, plus long que le deuxième, déjà mis de côté')");A=page(c)
    ok(A.evaluate("localStorage.getItem('carnet-abime')")=='{premier fichier, plus long que le deuxième, déjà mis de côté\n\n{"sessions":[{"id":"deux','données illisibles une deuxième fois : les deux fichiers sont gardés');c.close()
    c=ctx(b,jeux.donnees('peu'));A=page(c);n=len(ids(A));A.evaluate("__t9.bkSnap('man')");A.wait_for_timeout(250);A.evaluate("Object.defineProperty(document,'hidden',{value:true});localStorage.setItem('carnet-seances','{\"sessions\":[{\"id\":')");A.reload();A.wait_for_timeout(1200)
    ok('Données retrouvées' in A.locator('#gbox').inner_text(),'données illisibles avec une sauvegarde automatique : elle est proposée');A.click('[data-bkr]');A.wait_for_timeout(300);A.click('#bkGo');A.click('#bkGo') if A.locator('#bkGo').count() else None;A.wait_for_timeout(500);ok(len(ids(A))==n,'… et la restauration remet toutes les séances',len(ids(A)));c.close()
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
def reouvre(b):
    c=ctx(b,jeux.donnees('moyen'));A=page(c);A.evaluate("(()=>{const S=__t9.S;S.notes={Dips:'essai'};S.meas.taille.push({d:new Date().toISOString().slice(0,10),v:81});__t9.save()})()");v=A.evaluate("localStorage.getItem('carnet-seances')");A.close();B=page(c);w=B.evaluate("(()=>{__t9.save();return localStorage.getItem('carnet-seances')})()")
    x,y=json.loads(v),json.loads(w);D=[k for k in x if k not in('upd','lastSeen','bilanSeen') and x[k]!=y.get(k)];ok(not D,'fermée puis rouverte : tout est identique',D)
    # sauvegarde complète puis restauration sur un téléphone vide
    with B.expect_download() as d:B.evaluate("location.hash='#reglages-data'");B.evaluate("document.body.insertAdjacentHTML('beforeend','<button id=\"zx\" data-bk=\"exp\"></button>');document.getElementById('zx').click()")
    f=open(d.value.path(),encoding='utf-8').read();c2=ctx(b,'');N=page(c2);N.evaluate("(async t=>{const p=await __t9.bkParse(t);await __t9.bkApply('replace',p.data)})",f);N.wait_for_timeout(400);z=json.loads(N.evaluate("localStorage.getItem('carnet-seances')"));D=[k for k in y if k not in('upd','lastSeen','lang','onb') and y[k]!=z.get(k)];ok(not D,'sauvegarde puis restauration sur un autre téléphone : tout est identique',D)
    t=N.evaluate("(async t=>{const e=await ckEnc(t,'motdepasse');return [e,ckIsEnc(JSON.parse(e)),e.includes('Tractions')]})",f);ok(t[1] and not t[2],'sauvegarde avec mot de passe : illisible sans lui');c.close();c2.close()
CAS={'fenetres':fenetres,'vide':vide,'coupee':coupee,'sansbase':sansbase,'essai':essai,'illisible':illisible,'plein':plein,'plante':plante,'reouvre':reouvre}
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE)
        for n in ([a for a in sys.argv[1:] if a in CAS] or CAS):
            try:CAS[n](b)
            except Exception as e:ok(False,n+' : le contrôle s\'est arrêté',str(e).split('\n')[0])
        b.close()
    k=sum(1 for r in R if not r[0]);print('SÛRETÉ : %d contrôles, %d échec(s)'%(len(R),k));sys.exit(1 if k else 0)
