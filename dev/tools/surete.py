#!/usr/bin/env python3
"""Sûreté des données et des erreurs (v9.3) : chaque cas où une séance pouvait être perdue, rejoué dans Chromium.
  python3 dev/tools/surete.py            -> tout (serveur local sur le port 8768 déjà lancé, ou variable CARNET)
Cas : deux fenêtres ouvertes, tout effacé depuis l'autre fenêtre, stockage vidé pendant l'usage, données illisibles (avec et sans
sauvegarde automatique), espace plein, horloge du téléphone avancée puis remise à l'heure ou reculée, sauvegarde plus ancienne fusionnée, exercice renommé entre-temps, sauvegarde importée sur un téléphone neuf, iPhone où l'appli n'est pas installée, page qui plante, démarrage qui plante, code illisible ou page coupée en route, fermeture puis réouverture, sauvegarde puis restauration à
l'identique (fichier, mot de passe), anciennes données (v5) et données abîmées au hasard, « Annuler » après être passé à un autre jour ou dans
une saisie, double toucher sur une corbeille, appli quittée ou saisie fermée aussitôt la dernière lettre tapée.
Simulé dans Chromium : ni Safari ni un vrai iPhone."""
import sys,os,re,json,random,copy,urllib.request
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
    # un exercice renommé dans une fenêtre pendant une saisie dans l'autre
    c=ctx(b,jeux.donnees('moyen'));A=page(c,'',900);B=page(c,'',900);N="()=>{const D=JSON.parse(localStorage.getItem('carnet-seances')),n=x=>D.sessions.filter(s=>s.ex.includes(x)).length;return [n('Dips'),n('Dips barre'),D.recs.filter(r=>/^Dips/.test(r.name)).map(r=>r.name).join()]}";n=A.evaluate(N)[0]
    A.evaluate("__t9.openForm()");B.evaluate("()=>{lbRename('Dips','Dips barre',1);__t9.save()}");B.wait_for_timeout(250);v=B.evaluate(N);A.evaluate(NEW%'renomme');A.wait_for_timeout(250);r=A.evaluate(N)
    ok(v==[0,n,'Dips barre'] and r in ([n+1,0,'Dips'],[0,n+1,'Dips barre']) and not A.er+B.er,'deux fenêtres : un exercice renommé dans l\'une pendant une saisie dans l\'autre garde tout son historique',[n,v,r,A.er+B.er]);c.close()
def vide(b):
    c=ctx(b,jeux.donnees('peu'));A=page(c);n=len(ids(A));A.evaluate("localStorage.removeItem('carnet-seances');localStorage.removeItem('carnet-rev');document.dispatchEvent(new Event('visibilitychange'))");A.wait_for_timeout(200)
    ok(len(ids(A))==n,'stockage vidé pendant que l\'appli est ouverte : réécrit depuis la mémoire');c.close()
def coupee(b):
    # l'iPhone coupe parfois la base des sauvegardes automatiques quand l'appli passe en arrière-plan
    c=ctx(b,jeux.donnees('peu'));A=page(c);r=A.evaluate("async()=>{await __t9.bkSnap('man');(await bkDb()).close();const vu=(await bkList()).length;(await bkDb()).close();const id=await __t9.bkSnap('man');return [vu,!!id,(await bkList()).length]}")
    ok(r==[1,True,2],'connexion aux sauvegardes automatiques coupée : rouverte toute seule, rien ne manque',r);c.close()
def horloge(b):
    # date du téléphone avancée (certains jeux s'y prêtent) puis remise à l'heure. Les deux attentes de l'appli (4 s, 5 s) sont raccourcies
    c=ctx(b,jeux.donnees('moyen'));c.add_init_script("(()=>{const s=setTimeout;window.setTimeout=(f,ms,...a)=>s(f,ms===4000||ms===5000?60:ms,...a);if(!localStorage.getItem('futur')){localStorage.setItem('futur','1');['carnet-bkt','carnet-bkx'].forEach(k=>localStorage.setItem(k,String(Date.now()+400*864e5)))}})()")
    A=page(c,'#reglages-sauve',900);N="async()=>(await bkList()).filter(o=>o.k==='auto').length";t=A.locator('#bk7 .bk7st').inner_text();n1=A.evaluate(N)
    A.evaluate("localStorage.setItem('carnet-bkt',String(Date.now()+400*864e5))");A.evaluate(NEW%'apres');A.wait_for_timeout(600);n2=A.evaluate(N)
    ok(n1>=1 and n2>n1 and not re.search(r'20\d\d|il y a -',t) and not A.er,'horloge avancée puis remise à l\'heure : les sauvegardes automatiques continuent, aucune date à venir affichée',[n1,n2,t,A.er])
    A.evaluate("async()=>{const d=Date.now;Date.now=()=>d()+400*864e5;await __t9.bkSnap('man');Date.now=d}");A.evaluate(NEW%'recente');A.evaluate("async()=>{await __t9.bkSnap('man')}");n=len(ids(A))
    A.evaluate("Object.defineProperty(document,'hidden',{value:true});localStorage.removeItem('carnet-seances')");A.reload();r=bientot(A,"()=>/Données retrouvées/.test(document.getElementById('gbox').innerText)");t=A.locator('#gbox').inner_text()
    ok(r and '%d séances'%n in t,'… et la sauvegarde proposée est la plus récente, pas celle datée de l\'an prochain',[n,t[:160]]);c.close()
    # horloge reculée d'une heure pendant que l'appli est ouverte (réglage de l'heure, réseau retrouvé) : les boutons répondent toujours
    c=ctx(b,jeux.donnees('moyen'),reduced_motion='reduce');A=page(c,'#nutrition',900);A.evaluate("()=>{document.getElementById('nt9in').value='2 oeufs, 200 g de riz, 150 g de poulet';document.querySelector('[data-nt9=\"go\"]').click()}")
    n=lambda:A.locator('[data-nt9rm]').count();RECULE="()=>{const d=Date.now;Date.now=()=>d()-36e5}";q=vise(A,'[data-nt9rm]');n0=n();A.mouse.click(*q);A.wait_for_timeout(500);n1=n();A.evaluate(RECULE);A.mouse.click(*vise(A,'[data-nt9rm]'));A.wait_for_timeout(300);n2=n()
    ok([n0,n1,n2]==[3,2,1] and not A.er,'horloge reculée pendant l\'usage : les corbeilles répondent toujours',[n0,n1,n2,A.er]);c.close()
    c=ctx(b,jeux.donnees('moyen'),reduced_motion='reduce');A=page(c,'#calendrier',900);A.locator('#grid .has').last.click();A.wait_for_timeout(300);A.locator('#detail .sess').first.scroll_into_view_if_needed();q=A.locator('#detail .sess').first.bounding_box();A.mouse.move(q['x']+40,q['y']+30);A.mouse.down();A.wait_for_timeout(650);A.mouse.up();A.wait_for_timeout(200);m=A.locator('#ctx').count()
    A.evaluate("()=>closeCtx()");A.wait_for_timeout(700);A.evaluate(RECULE);A.click('nav [href="#progres"]',timeout=2500);A.wait_for_timeout(300);h=A.evaluate('location.hash')
    ok(m==1 and h=='#progres' and not A.er,'horloge reculée après un appui long : l\'appli n\'est pas figée',[m,h,A.er]);c.close()
# un carnet qui n'a fait que vivre depuis la sauvegarde (chaque pas date ce qu'il change, comme l'appli) : la fusionner ne doit rien changer du tout
VIE=[('séance ajoutée',"D.sessions.push({id:'z1',date:TK,place:'street',types:[],ex:['Dips'],perf:{Dips:{s:3,r:10}},u:t})"),('séance modifiée',"const s=D.sessions[3];s.note='changée';s.u=t"),('séance déplacée',"const s=D.sessions[4];s.date=TK;s.u=t"),
 ('jour de repos',"D.rest.push('2026-01-04')"),('repos devenu séance',"D.rest=D.rest.filter(k=>k!=='2026-01-04');D.sessions.push({id:'z2',date:'2026-01-04',place:'street',types:[],ex:['Dips'],perf:{},u:t})"),('record battu',"const r=D.recs[0];r.hist.push({d:TK,v:999});r.beat=(r.beat||0)+1"),
 ('poids noté',"D.bw.unshift({d:'2020-01-05',v:80.5})"),('poids corrigé',"D.bw[0].v=81"),('mesure',"D.meas.taille=[{d:'2020-01-05',v:85}].concat(D.meas.taille||[])"),('note',"const n=D.carnet[0];n.b='autre';n.u=t"),('note d\'exercice',"D.notes.Tractions='prise large'"),
 ('objectif ajouté',"D.goals.push({ex:'Tractions',target:30,unit:'reps',by:'',done:''})"),('objectif atteint',"D.goals[D.goals.length-1].done=TK"),('défi du mois noté',"D.chalH.push({m:'2020-11',k:'n',ex:'',t:9,done:false})"),('défi du mois corrigé',"D.chalH[D.chalH.length-1].done=true"),
 ('étape de skill',"D.skills.frontlever={0:TK}"),('test max',"D.tests['2020-12']={Dips:33}"),('test max corrigé',"D.tests['2020-12'].Dips=30"),('aliment',"D.nut.days['2020-01-05']={d:[{f:'q',n:'Riz',q:'100 g',g:100,v:[130,3,0,0,0],t:1234}]}"),('aliment, quantité',"Object.assign(D.nut.days['2020-01-05'].d[0],{q:'200 g',v:[260,6,0,0,0]})"),
 ('aliment renommé',"D.nut.days['2020-01-05'].d[0].n='Riz basmati'"),('objectifs de nutrition',"D.nut.kG=2222;D.nut.pG=111"),('complément',"const x=D.supp.list[0];x.q=3;x.up=t"),('prise',"D.supp.log[TK]={'s1@08:00':{s:'ok',t,n:'Magnésium',q:1,un:'g',m:'',h:'08:00'}}"),('prise corrigée',"Object.assign(D.supp.log[TK]['s1@08:00'],{s:'late',t})"),
 ('récupération',"const k=Object.keys(D.recov)[0];D.recov[k]=Object.assign({},D.recov[k],{sq:1,u:t})"),('défi',"const c=D.chals[0];c.cur=5;c.u=t"),('programme modifié',"const p=D.plan.progs[0];p.ts[0].dow=[1,2,3];p.u=t;plRegen(p)"),('séance prévue reportée',"const i=D.plan.it.find(i=>i.d>TK&&i.st==='plan');i.d='2027-05-05';i.u=t"),
 ('séance prévue faite',"const i=D.plan.it.find(i=>i.d>=TK&&i.st==='plan'&&i.d===i.d0);i.sid='z1';i.d=TK;i.u=t"),('séance prévue passée',"const i=D.plan.it.find(i=>i.d>TK&&i.st==='plan'&&!i.sid&&i.d===i.d0);i.st='skip';i.u=t"),('programme arrêté',"plStop(D.plan.progs[0].id)"),('exercice ajouté',"D.exg[0][1].push('Essai')"),
 ('exercice changé de groupe',"D.exg[0][1].pop();D.exg[1][1].push('Essai')"),('exercice en secondes',"D.tset.Essai=1"),('lien',"D.links.push({id:'k1',t:'Lien',u:'https://exemple.org',c:'note',k:'',d:TK})"),('favori',"D.fav.push('Dips')"),('semaine légère',"D.deloads.push('2026-02-02')"),('réglage de minuteur',"D.presets.push({id:'q1',k:'emom',name:'EMOM',c:{emN:10}})"),
 ('réglage de minuteur changé',"D.presets[D.presets.length-1].c.emN=12"),('fiche d\'exercice',"D.lib.Dips={mp:['Triceps'],u:t}"),('réglages',"D.th='minimal';D.fsz=1.25;D.name='Autre'")]
def fusion(b):
    c=ctx(b,jeux.donnees('moyen'));A=page(c,'',900);W="const TK=new Date().toLocaleDateString('sv-SE'),J=x=>JSON.parse(JSON.stringify(x)),D=__t9.S;"
    r=A.evaluate("()=>{"+W+"""const R=[],T=x=>Array.isArray(x)?x.map(T):x&&typeof x==='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,T(x[k])])):x,Z=d=>{const x=J(d);delete x.upd;delete x.lastSeen;return JSON.stringify(T(x))},d0=J(packData());
      if(Z(bkMerge(d0,d0).data)!==Z(d0))R.push('la même sauvegarde');let t=Date.now();const P=["""+','.join('[%s,()=>{%s}]'%(json.dumps(n),f) for n,f in VIE)+"""];
      for(const [n,f] of P){const a=J(packData());t+=5;f();const z=J(packData());if(Z(a)===Z(z))R.push(n+' (rien de changé)');else if(Z(bkMerge(z,a).data)!==Z(z))R.push(n)}return R}""")
    ok(not r and not A.er,'fusionner une sauvegarde plus ancienne ne change rien à un carnet qui a vécu depuis (%d changements, un par un)'%len(VIE),[r,A.er]);c.close()
    # exercice renommé puis séance corrigée depuis la sauvegarde
    c=ctx(b,jeux.donnees('moyen'));A=page(c,'',900);r=A.evaluate("async()=>{"+W+"const w=ms=>new Promise(r=>setTimeout(r,ms)),a=J(packData());await w(5);lbRename('Dips','Dips barre',1);await w(5);const s=D.sessions.find(s=>s.ex.includes('Dips barre'));s.note='corrigée depuis';s.perf['Dips barre']={s:1,r:42};s.u=Date.now();__t9.save();const z=J(packData());await w(5);await __t9.bkApply('merge',a);const T=x=>Array.isArray(x)?x.map(T):x&&typeof x==='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,T(x[k])])):x,K=Object.keys(z).filter(k=>!['upd','lastSeen'].includes(k)&&JSON.stringify(T(z[k]))!==JSON.stringify(T(packData()[k])));return [K,D===__t9.S?0:__t9.S.sessions.find(x=>x.id===s.id).note]}")
    ok(r==[[],'corrigée depuis'] and not A.er,'fusion après un exercice renommé : les séances corrigées depuis ne sont pas écrasées, l\'ancien nom ne revient pas',[r,A.er]);c.close()
    # séances prévues : [jours où une séance est prévue, le plus par jour, programme en cours]
    c=ctx(b,jeux.donnees('peu'));A=page(c,'',900);r=A.evaluate("()=>{"+W+"""const R={},V=d=>{const o={};d.plan.it.filter(i=>i.d>=TK&&!i.sid).forEach(i=>{o[i.d]=(o[i.d]||0)+1});return [Object.keys(o).length,Math.max(0,...Object.values(o)),d.plan.progs.filter(p=>p.act).map(p=>p.id).join()]};
      let t=Date.now()+5;const p=(id,dow)=>({id,n:id,wk:0,d0:TK,act:false,arch:false,ts:[{id:id+'t',n:id,pl:'street',dow,ex:[{x:'Tractions',s:4,r:8}]}],u:1}),base=()=>{D.plan={progs:[p('A',[1,3,5]),p('B',[2,4])],it:[]};plActivate('A');return J(packData())},
        va=f=>{const q=plProg('A');f(q);q.u=t+=5;plRegen(q);return J(packData())},M=(n,x,y)=>{R[n]=[V(x),V(bkMerge(x,y).data)]};
      let a=base();M('exercice changé',va(q=>{q.ts[0].ex[0].s=5}),a);a=base();M('jours changés',va(q=>{q.ts[0].dow=[2,4]}),a);a=base();const z=va(q=>{q.ts[0].dow=[2,4]});R['sauvegarde plus récente']=[V(z),V(bkMerge(a,z).data)];
      a=base();plStop('A');M('arrêté',J(packData()),a);a=base();plActivate('B');plProg('B').u=t+=5;M('autre programme',J(packData()),a);const y=J(packData());R['autre programme, dans la sauvegarde']=[V(y),V(bkMerge(a,y).data)];a=base();const w=J(a);w.plan.it.forEach(i=>{i.id='z'+i.id});M('prévu sur deux téléphones',w,a);
      a=base();const v=J(a);v.plan={progs:[],it:[]};R['téléphone neuf']=[V(a),V(bkMerge(v,a).data)];
      a=base();const F=a.plan.it.filter(i=>i.d>TK);Object.assign(F[0],{id:'dep',d:'2027-06-01'});Object.assign(F[1],{id:'fait',sid:'s'});const k=J(packData());k.plan.progs[0].u=t+9;const I=bkMerge(k,a).data.plan.it;R['déplacée, faite']=[2,['dep','fait'].filter(i=>I.some(x=>x.id===i)).length];return R}""")
    f={k:v for k,v in r.items() if v[0]!=v[1]};ok(len(r)==9 and not f and r['exercice changé'][0][0]>10 and not A.er,'fusion : ni deux séances prévues le même jour, ni programme arrêté qui revient ; celles déplacées ou faites restent (%d cas)'%len(r),[f,A.er]);c.close()
def neuf(b):
    # téléphone neuf : rien à fusionner. « Fusionner », coché d'avance, laissait de côté thème, taille du texte, objectif… et cachait Nutrition et Compléments
    d=jeux.donnees('moyen');d.update(th='minimal',fsz=1.25,goal=5,name='Alex',acc='vert',icon='femme',vol=.4);c=ctx(b,d);v=page(c,'',900).evaluate("()=>JSON.parse(JSON.stringify(packData()))");c.close()
    c=ctx(b,'');A=page(c,'',900);A.evaluate("()=>{const o=document.getElementById('onb');if(o)o.remove();__t9.S.onb=true;__t9.save();location.hash='#reglages-donnees'}");A.wait_for_selector('[data-bk="imp"]')
    A.click('[data-bk="imp"]');A.fill('#bk7c',json.dumps(v));A.click('[data-bk="code"]');A.wait_for_selector('#bkGo');A.wait_for_timeout(450);t=A.locator('#gbox').inner_text();A.click('#bkGo');bientot(A,'n=>__t9.S.sessions.length===n',len(v['sessions']));A.wait_for_timeout(200)
    e=A.evaluate("v=>{const T=x=>Array.isArray(x)?x.map(T):x&&typeof x==='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,T(x[k])])):x,f=packData();return [...new Set([...Object.keys(v),...Object.keys(f)])].filter(k=>!['upd','lastSeen','lang'].includes(k)&&JSON.stringify(T(v[k]))!==JSON.stringify(T(f[k])))}",v)
    ok(not e and 'Fusionner' not in t and not A.er,'téléphone neuf : une sauvegarde importée remet tout, réglages compris, en un toucher',[e,t[-120:],A.er])
    A.click('#snack button');A.wait_for_timeout(400);ok(ids(A)==[],'… et « Annuler » le remet vide',len(ids(A)))
    # la moindre chose créée ici suffit pour redemander « Fusionner » ou « Remplacer »
    e=A.evaluate("()=>{const V=o=>bkVide(Object.assign(JSON.parse(JSON.stringify(packData())),o)),n=packData().nut;return [V({}),...[{presets:[{id:'x',k:'emom'}]},{tpls:[1]},{tmH:[{n:1}]},{chal:{m:'2026-12'}},{fav:['Dips']},{notes:{Dips:'x'}},{tests:{'2026-12':{Dips:9}}},{carnet:[{id:'n'}]},{bw:[{d:'2026-12-01',v:70}]},{plan:{progs:[{id:'p'}],it:[]}},{nut:{...n,my:[{id:'a'}]}},{nut:{...n,meals:[{id:'a'}]}}].map(V)]}")
    ok(e==[True]+[False]*12,'… et la moindre chose créée ici (minuteur, modèle, défi, note, mesure, aliment…) redemande comment importer',e)
    # une séance déjà notée avant d'importer : on fusionne ; les deux pages facultatives, encore masquées, reviennent avec leurs données
    e=A.evaluate("v=>{const D=__t9.S,J=x=>JSON.parse(JSON.stringify(x)),V=d=>[!d.tabs.off.includes('nut'),d.suppOn!==false];D.sessions=[{id:'un',date:new Date().toLocaleDateString('sv-SE'),place:'street',ex:['Dips'],perf:{}}];const a=J(packData()),w=J(v);w.suppOn=false;w.tabs.off=['notes','nut'];const u=J(a);u.nut=J(v.nut);u.supp=J(v.supp);return [V(a),V(bkMerge(a,v).data),V(bkMerge(a,w).data),V(bkMerge(u,v).data)]}",v)
    ok(e==[[False,False],[True,True],[False,False],[False,False]] and not A.er,'fusion : Nutrition et Compléments, masqués et vides, reviennent avec leurs données ; masqués exprès, ils le restent',[e,A.er]);c.close()
UA_SAF='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
UA_AND='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36'
def navigateur(b):
    # iPhone, appli ouverte dans Safari sans être installée : Safari efface tout après 7 jours sans l'ouvrir, et l'appli installée commence vide. Chemin réel, du premier jour à l'appli installée
    def tel(ua,data=None,inst=False,vp=(390,664)):
        c=b.new_context(viewport={'width':vp[0],'height':vp[1]},service_workers='block',locale='fr-FR',user_agent=ua,has_touch=True,is_mobile=True,permissions=['clipboard-read','clipboard-write'])
        if inst:c.add_init_script("Object.defineProperty(navigator,'standalone',{value:true})")
        if data:c.add_init_script("if(!localStorage.getItem('carnet-seances'))localStorage.setItem('carnet-seances',%s)"%json.dumps(json.dumps(data)))
        c.add_init_script("localStorage.setItem('carnet-info','1');window.__noSum9=1");return c,page(c,'',1900)
    def va(A,s,ms=460):A.click(s,timeout=4000);A.wait_for_timeout(ms)   # 460 ms : un deuxième toucher au même endroit avant 350 ms ne compte pas (B-067)
    c,A=tel(UA_SAF,vp=(320,568));A.evaluate("()=>{__t9.S.fsz=1.5;__t9.save();applyAcc()}");haut=[]   # le plus petit iPhone, le plus grand texte
    def pas(s,o):va(A,s);haut.append(A.evaluate("i=>{const o=document.getElementById(i);return [o.scrollTop,o.scrollHeight>o.clientHeight]}",o))
    va(A,'#inst .i8l');A.fill('#onbName','Alex');pas('[data-onb="1"]','onb');pas('[data-onb="2"]','onb');t=A.locator('#onb').inner_text();avant=A.evaluate('instWarn()');va(A,'[data-onb="done"]')
    A.evaluate(NEW%'safari');A.evaluate("()=>{window.__noSum9=0;s9Sum(__t9.S.sessions[0],[])}");A.wait_for_timeout(460);r=A.locator('#gbox').inner_text()
    ok('7 jours' in t and not avant and '7 jours' in r,'iPhone, pas installée : le risque d\'effacement est dit avant de commencer, puis dès la première séance notée',[t[-160:],avant,r[-160:]])
    va(A,'#gbox [data-inst="open"]');ok(A.evaluate("()=>{const e=document.elementFromPoint(160,300);return !!(e&&e.closest('#inst'))&&!document.querySelector('#gsheet.open')}"),'… « Installer l\'appli » ouvre les étapes, devant tout le reste')
    for k in('next','next','fin'):pas('#inst [data-inst="%s"]'%k,'inst')
    ok(all(x[0]==0 for x in haut) and sum(x[1] for x in haut)>2,'… chaque étape s\'ouvre en haut, titre visible, même en grand texte sur un petit écran',haut)
    va(A,'#i8code');code=A.evaluate('navigator.clipboard.readText()');v=A.evaluate("()=>[__t9.S.name,__t9.S.sessions]");e=A.er;c.close()
    c,B=tel(UA_SAF,inst=True);vide=ids(B);va(B,'[data-onbcode]');B.evaluate('t=>navigator.clipboard.writeText(t)',code);va(B,'#onbP');va(B,'#onbI');bientot(B,"()=>__t9.S.sessions.length>0")
    ok(code.startswith('CARNET6') and not vide and B.evaluate("()=>[__t9.S.name,__t9.S.sessions]")==v and B.locator('#onb,#inst').count()==0 and not e+B.er,'… et ce qui est noté suit dans l\'appli installée, avec le code proposé à la fin de l\'installation',[code[:12],vide,B.er]);c.close()
    # rappel à l'ouverture : iPhone pas installée seulement, une fois par semaine au plus
    d=jeux.donnees('peu');d['sessions']=d['sessions'][-2:];N=[]
    for ua,inst in((UA_SAF,False),(UA_SAF,True),(UA_AND,False)):
        c,A=tel(ua,d,inst);n=[]
        for j in(0,6,8):A.evaluate("j=>{localStorage.setItem('carnet-bkn',j?String(Date.now()-j*864e5):'');snackHide()}",j);A.wait_for_timeout(260);A.evaluate('bkNudge()');A.wait_for_timeout(60);n.append(A.locator('#snack').is_visible() and 'Installe' in A.locator('#snack').inner_text())
        N.append(n+[bool(A.evaluate('instWarn()'))]);c.close()
    ok(N==[[True,False,True,True]]+[[False]*4]*2,'… rappelé une fois par semaine au plus ; jamais dans l\'appli installée ni sur Android',N)
def sansbase(b):
    # base des sauvegardes impossible (navigation privée, téléphone plein) : « Remplacer » doit le dire avant d'agir
    c=ctx(b,jeux.donnees('peu'));c.add_init_script("IDBFactory.prototype.open=function(){throw new Error('non')}");A=page(c,'#reglages-donnees',900);n=len(ids(A))
    A.click('[data-bk="imp"]');A.fill('#bk7c',json.dumps({'sessions':[]}));A.click('[data-bk="code"]');A.click('[data-bkm="replace"]');A.click('#bkGo');A.wait_for_timeout(600) # un second toucher trop rapide au même endroit est ignoré exprès (B-067)
    t=A.locator('#bkGo').inner_text();ok(t=='Remplacer sans sauvegarde' and len(ids(A))==n,'remplacer sans sauvegarde possible : c\'est dit avant, rien n\'est encore changé',[t,len(ids(A))])
    A.click('#bkGo');A.wait_for_timeout(500);v=len(ids(A));A.click('#snack button');A.wait_for_timeout(400);ok(v==0 and len(ids(A))==n,'… et « Annuler » remet les données d\'avant',[v,len(ids(A))]);c.close()
def essai(b):
    # la version d'essai 9.1 est terminée : à son adresse (essai/), une seule page. Ce qui y a été noté se récupère dans la vraie appli, que cette page ne touche pas
    E=jeux.donnees('moyen');[x.update(id='e%d'%i) for i,x in enumerate(E['sessions'])];n=len(E['sessions']);X=U.replace('index.html','essai/')
    c=ctx(b,jeux.donnees('peu'));A=page(c,'#reglages-donnees',900);v=ids(A);A.evaluate("t=>localStorage.setItem('carnet-essai-seances',t)",json.dumps(E));B=c.new_page();B.goto(X);t=B.inner_text('main');ok('%d séances'%n in t and B.is_visible('#s') and ids(A)==v,'fin de l\'essai : la page dit combien de séances y sont, la vraie appli ne change pas',[B.url,t,len(ids(A))])
    if not B.is_visible('#s'):c.close();return
    with B.expect_download() as d:B.click('#s')
    f=open(d.value.path(),encoding='utf-8').read();B.close();A.click('[data-bk="imp"]');A.fill('#bk7c',f);A.click('[data-bk="code"]');A.wait_for_timeout(500);A.click('#bkGo');A.wait_for_timeout(900);w=ids(A);ok(set(w)==set(v)|{x['id'] for x in E['sessions']} and not A.er,'… son fichier s\'importe dans la vraie appli : toutes les séances, aucune perdue',[len(v),n,len(w),A.er]);c.close()
    c=ctx(b,jeux.donnees('peu'));B=c.new_page();B.goto(X);bien=bientot(B,"()=>!location.pathname.includes('essai')&&window.CARNET_OK");ok(bien and len(ids(B))==len(v),'… rien n\'y a été noté : elle mène tout droit à la vraie appli',B.url);c.close()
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
    ok('Données retrouvées' in A.locator('#gbox').inner_text(),'données illisibles avec une sauvegarde automatique : elle est proposée');A.click('[data-bkr]');A.wait_for_selector('#bkGo');A.wait_for_timeout(450);A.click('#bkGo') # rien à perdre : un seul toucher
    bientot(A,'n=>__t9.S.sessions.length===n',n);A.wait_for_timeout(200);ok(len(ids(A))==n,'… et la restauration remet toutes les séances',len(ids(A)));c.close()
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
    # un bouton qui se remplace lui-même (« Effacer le ressenti ») : le brouillon doit suivre, sinon l'ancienne valeur revient avec « Reprendre ma saisie » (B-120)
    c=ctx(b,jeux.donnees('moyen'),reduced_motion='reduce');A=page(c,'',900);A.evaluate("()=>{__t9.openForm();document.getElementById('redo').click();const e=document.getElementById('fFeel');e.value=3;e.dispatchEvent(new Event('input',{bubbles:true}))}");A.wait_for_timeout(500)
    lu="()=>(JSON.parse(localStorage.getItem('carnet-draft9')||'{}').f||{}).feel";r=[A.evaluate(lu)];A.click('.fclr');A.wait_for_timeout(500);r+=[A.evaluate(lu),A.evaluate('()=>__t9.form.feel')]
    ok(r==[3,0,0] and not A.er,'« Effacer le ressenti » : effacé aussi dans le brouillon',[r,A.er]);c.close()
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
CAS={'fenetres':fenetres,'vide':vide,'coupee':coupee,'horloge':horloge,'fusion':fusion,'neuf':neuf,'navigateur':navigateur,'sansbase':sansbase,'essai':essai,'illisible':illisible,'plein':plein,'plante':plante,'secours':secours,'reouvre':reouvre,'annule':annule,'double':double,'frappe':frappe}
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE)
        for n in ([a for a in sys.argv[1:] if a in CAS] or CAS):
            try:CAS[n](b)
            except Exception as e:ok(False,n+' : le contrôle s\'est arrêté',str(e).split('\n')[0])
        b.close()
    k=sum(1 for r in R if not r[0]);print('SÛRETÉ : %d contrôles, %d échec(s)'%(len(R),k));sys.exit(1 if k else 0)
