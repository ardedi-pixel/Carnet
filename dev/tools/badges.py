#!/usr/bin/env python3
"""Badges (v9.4) : chacun se gagne au bon moment, s'affiche dans tous les thèmes, et son écran marche sur tous les téléphones.
  python3 dev/tools/badges.py            -> tout (serveur local sur le port 8768 déjà lancé, ou variable CARNET ; environ 1 min)
  python3 dev/tools/badges.py seuils dessins ecrans ouverture seance record minuteur calme gestes
seuils  : pour chacun des 32 badges, un carnet juste en dessous (pas gagné) et un carnet juste au seuil (gagné) ; variantes faciles et volumes d'EMOM exclus
dessins : 12 thèmes, 32 badges gagnés et à gagner : aucun lien cassé, motif lisible sur l'émail (4,5:1), matière propre à chaque thème, détail de la saison de la veste,
          pin's posés sur la veste sans se recouvrir
ecrans  : l'écran « Nouveau badge » en 12 thèmes et 6 tailles (320 px, couché, grand texte) : rien de coupé, boutons entiers, le pin's arrive bien à sa place
les autres : parcours réels dans l'appli (première ouverture, fin de séance, record, minuteur, animations réduites, doigt et bouton Retour).
Simulé dans Chromium ; l'écran est aussi ouvert dans WebKit par webkit.py. Ni Safari ni un vrai iPhone."""
import sys,os,json,copy,datetime as dt
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
import jeux
U=os.environ.get('CARNET','http://127.0.0.1:8768/')+'index.html';EXE='/opt/pw-browsers/chromium';R=[];T=dt.date.today()
TH=['nuit','neon','beton','craie','minimal','sunset','or','aurore','printemps','ete','automne','hiver'];SAI={'printemps':'spring','ete':'summer','automne':'autumn','hiver':'winter'}
J=lambda n:(T+dt.timedelta(days=n)).isoformat()
def ok(c,t,x=''):R.append((bool(c),('  ok  ' if c else ' ÉCHEC ')+t+('' if c or x in('',None) else ' : '+str(x)[:300])))
def page(b,d,w=390,h=844,auto=True,**kw):
    """auto : l'appli annonce les badges toute seule (les autres tests coupent cette annonce avec __noSum9)"""
    d=dict(d,splash='off');c=b.new_context(viewport={'width':w,'height':h},has_touch=True,locale='fr-FR',service_workers='block',**kw)
    c.add_init_script("if(!sessionStorage.getItem('g')){sessionStorage.setItem('g','1');localStorage.setItem('carnet-seances',%s);['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'x'));localStorage.setItem('carnet-bkn',String(Date.now()))}%s"%(json.dumps(json.dumps(d)),'' if auto else 'window.__noSum9=1'))
    p=c.new_page();p.set_default_timeout(4000);p.er=[];p.on('pageerror',lambda e:p.er.append(str(e)));p.goto(U);p.wait_for_function('()=>window.CARNET_OK');p.wait_for_timeout(500);return p
def carnet(jeu='peu',**k):return dict(jeux.donnees(jeu),lang='fr',**{**{'cnt':{'bd':32}},**k})
VIDE=dict(sessions=[],recs=[],goals=[],tests={},chals=[],skills={},bdSeen=[])
# ---- un carnet juste en dessous, un carnet juste au seuil
def S(ex=None,i=0,place='street',date=None,wod=None):
    """ex : {nom: [séries]} ou {nom: performance}"""
    P={x:(v if isinstance(v,dict) else {'s':len(v),'r':max(z.get('r',0) for z in v),'kg':max(z.get('kg',0) for z in v),'sec':0,'sets':v}) for x,v in (ex or {'Dips':[{'r':3,'kg':0}]}).items()}
    s={'id':'s%d'%i,'date':date or J(-i-1),'place':place,'types':[],'ex':list(P),'perf':P};return dict(s,wod=wod) if wod else s
def serie(x,n,**k):return {'sessions':[S({x:[{'r':n,'kg':0,**k}]})]}
def rec(n,x='Dips',u='reps'):return {'recs':[{'name':x,'unit':u,'hist':[{'d':J(-60+i),'v':5+i} for i in range(n+1)]}]}
def defis(n):return {'chals':[{'id':'c%d'%i,'k':'ex','ex':'Dips','n':10,'st':'done','a':J(-20),'b':J(-10),'done':J(-12)} for i in range(n)]}
def etapes(n):
    L=[('traction',8),('dips',6),('muscleup',8),('lsit',5),('poirier',6)];o={}
    for k,m in L:
        for i in range(m):
            if n:o.setdefault(k,{})[str(i)]=J(-3);n-=1
    return {'skills':o}
def skill(k,*i):return {'skills':{k:{str(x):J(-3) for x in i}}}
def wod(k,**w):return {'sessions':[S(wod=dict(k=k,**w))]}
def em(fm,**k):return {'sessions':[S({'Tractions':dict(s=1,r=5,kg=0,sec=0,fm=fm,sets=[{'r':5,'kg':0}],**k)})]}
SA=[dt.date(T.year-1,m,10).isoformat() for m in(1,4,7,10)]
SEUILS={'1':({},{'sessions':[S()]}),'R':(rec(0),rec(1)),'DF':(defis(0),defis(1)),'3L':({'sessions':[S(i=i,place=p) for i,p in enumerate(['street','salle','street'])]},{'sessions':[S(i=i,place=p) for i,p in enumerate(['street','salle','garage'])]}),
 'EM':(wod('amrap',tot=40),wod('emom',tot=40)),'T10':(serie('Tractions',9),serie('Tractions',10)),'S1':({},etapes(1)),'PY':(em('emom',em={'tot':20}),em('pyr',py={'b':4})),
 'OB':({'goals':[{'ex':'Dips','target':20,'unit':'reps'}]},{'goals':[{'ex':'Dips','target':20,'unit':'reps','done':J(-1)}]}),'LE':(serie('Tractions',5),serie('Tractions',5,kg=5)),
 'X2':({'recs':[{'name':'Dips','unit':'reps','hist':[{'d':J(-9),'v':10},{'d':J(-2),'v':19}]}]},{'recs':[{'name':'Dips','unit':'reps','hist':[{'d':J(-9),'v':10},{'d':J(-2),'v':20}]}]}),
 'MU':(skill('muscleup',0,1,2,3,4,5),skill('muscleup',6)),'10R':(rec(9),rec(10)),'4sa':({'sessions':[S(i=i,date=d) for i,d in enumerate(SA[:3])]},{'sessions':[S(i=i,date=d) for i,d in enumerate(SA)]}),
 'AM':(wod('emom',tot=40),wod('amrap',tot=40)),'D20':(serie('Dips',19),serie('Dips',20)),'S10':(etapes(9),etapes(10)),'FT':(wod('amrap',tot=9),wod('ft',tot=90)),'P50':(serie('Pompes',49),serie('Pompes',50)),
 '10↑':(em('pyr',py={'b':9}),em('pyr',py={'b':10})),'TM':({'tests':{T.isoformat()[:7]:{}}},{'tests':{T.isoformat()[:7]:{'Tractions':4}}}),'PO':(skill('poirier',0,1,2),skill('poirier',3)),'25R':(rec(24),rec(25)),
 'E100':(wod('emom',tot=99),wod('emom',tot=100)),'100':(serie('Bench press',5,kg=97.5),serie('Bench press',1,kg=100)),'★':(skill('dips',0,1,2,3,4),skill('dips',0,1,2,3,4,5)),
 'DR':(skill('drapeau',0,1,2,3),skill('drapeau',4)),'FL':(skill('frontlever',0,1,2,3),skill('frontlever',4)),'S25':(etapes(24),etapes(25)),'25E':({'sessions':[S({'Exercice %d'%i:[{'r':5,'kg':0}]},i) for i in range(24)]},{'sessions':[S({'Exercice %d'%i:[{'r':5,'kg':0}]},i) for i in range(25)]}),
 '5D':(defis(4),defis(5)),'T20':(serie('Tractions',19),serie('Tractions',20))}
# ce qui ne doit pas compter, et les autres chemins qui comptent
PIEGES=[('T10',0,serie('Traction australienne',30),'traction australienne'),('T10',0,serie('Tractions',12,**{'as':20}),'tractions avec assistance'),*[('T10',0,serie(x,40),x) for x in('Tractions négatives','Traction excentrique','Tractions élastique','Tractions scapulaires','Tractions sautées','Tirage poulie')],*[('P50',0,serie(x,90),x) for x in('Pompes au mur','Pompes inclinées','Pompes mains sur banc')],*[('D20',0,serie(x,60),x) for x in('Dips machine','Dips négatifs','Bench dips')],*[(k,1,serie(x,n),x) for k,x,n in(('T10','Chin-up',10),('T10','Tractions prise neutre',10),('D20','Dips aux anneaux',20),('P50','Pompes diamant',50),('P50','Push-ups',50),('MU','Muscle-up aux anneaux',1))],('T10',0,{'sessions':[S({'Tractions':{'s':1,'r':60,'kg':0,'sec':0,'fm':'emom','em':{'tot':60},'sets':[{'r':60,'kg':0}]}})]},'total d\'un EMOM'),
 ('T10',1,serie('Pull-up',10),'nom anglais'),('T10',1,{'tests':{'2026-10':{'Tractions':11}}},'test max'),('T10',1,{'recs':[{'name':'Tractions','unit':'reps','hist':[{'d':J(-5),'v':10}]}]},'record noté à la main'),
 ('D20',0,serie('Dips sur banc',40),'dips sur banc'),('P50',0,serie('Pompes sur les genoux',70),'pompes sur les genoux'),('LE',0,serie('Bench press',5,kg=60),'charge d\'un exercice de salle'),('100',0,serie('Tractions',1,kg=100),'lest aux tractions'),
 ('MU',1,serie('Muscle-up',1),'muscle-up dans une séance'),('MU',0,serie('Muscle-up élastique',5),'muscle-up avec élastique'),('E100',1,em('emom',em={'tot':100}),'EMOM d\'un exercice'),('EM',1,{'cnt':{'emom':1,'bd':32}},'EMOM fini au minuteur'),('PY',1,{'cnt':{'pyr':1,'bd':32}},'pyramide au minuteur'),
 ('10↑',1,{'cnt':{'pyr10':1,'bd':32}},'pyramide jusqu\'à 10 au minuteur'),('OB',1,{'cnt':{'obj':1,'bd':32}},'objectif atteint puis supprimé'),('DF',1,{'cnt':{'def':1,'bd':32}},'défi réussi puis supprimé')]
LUS="D=>{const S=__t9.S;for(const k of ['sessions','recs','goals','chals'])S[k]=[];S.tests={};S.skills={};S.cnt={bd:32};S.chalH=[];S.chal=null;Object.assign(S,D);return badgeList().map(b=>[b.k,b.on,b.n,b.m,b.w])}"
def seuils(b):
    p=page(b,carnet(**VIDE),auto=False);L=p.evaluate(LUS,{});ok(len(L)==32 and set(SEUILS)=={x[0] for x in L},'32 badges, chacun avec ses deux carnets d\'essai',set(SEUILS)^{x[0] for x in L});ok(not any(x[1] for x in L),'carnet vide : aucun badge')
    for k,(a,z) in SEUILS.items():
        A={x[0]:x for x in p.evaluate(LUS,a)}[k];Z={x[0]:x for x in p.evaluate(LUS,z)}[k];ok(not A[1] and Z[1] and A[2]<A[3] and Z[2]==Z[3],'badge « %s » : pas gagné juste en dessous, gagné au seuil'%k,[A,Z])
        ok(Z[4]=='' or not any(m in Z[4] for m in('undefined','NaN','null','rép. rép.')),'badge « %s » : précision propre'%k,Z[4])
    for k,v,d,t in PIEGES:
        X={x[0]:x for x in p.evaluate(LUS,d)}[k];ok(bool(X[1])==bool(v),'badge « %s », %s : %s'%(k,t,'compte' if v else 'ne compte pas'),X)
    # textes : ni émoji, ni fréquence ou série d'affilée (décision v8.6), un seul nom par badge
    t=p.evaluate("()=>badgeList().map(b=>[b.t,b.h])");ok(len({x[0] for x in t})==32 and not any(ord(c)>0x1F000 for x in t for c in x[0]+x[1]),'32 noms différents, sans émoji');ok(not p.er,'seuils : aucune erreur',p.er);p.context.close()
DESS="""th=>{const S=__t9.S;S.th=th;applyAcc();pinDefs();const o=document.createElement('div'),B=badgeList(),sea=seaNow(),E=[];o.style.cssText='position:fixed;left:0;top:0;width:360px;z-index:999;background:#777';document.body.append(o);
 o.innerHTML='<div class="jkt" data-jk="'+sea+'">'+jacketSvg(sea).replace(/\\bjk/g,'zz')+B.map((b,i)=>'<div class="pin on" data-z="'+i+'" style="'+document.querySelectorAll('#bdJkt .pin')[i].getAttribute('style')+'">'+pinSvg(b)+'</div>').join('')+'</div>'+B.map(b=>pinOff(b)+pinOff(b,1)+pinCoin(b,'27 déc. 2026')).join('');
 const h=o.innerHTML,ids=new Set([...document.querySelectorAll('[id]')].map(e=>e.id)),ref=[...new Set([...h.matchAll(/url\\(#(pn[^)]+)\\)/g)].map(m=>m[1]).concat([...document.getElementById('pnDefs').innerHTML.matchAll(/url\\(#([^)]+)\\)/g)].map(m=>m[1])))].filter(x=>!ids.has(x));if(ref.length)E.push('liens cassés : '+ref);
 const L=h=>{const c=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255).map(v=>v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4));return .2126*c[0]+.7152*c[1]+.0722*c[2]},C=(a,b)=>{const x=L(a),y=L(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
 const K=['r','f','k','t','d','p'].map(f=>{const c=pinCol(f);return [f,C(c.g,c.e),C(c.g,c.h)]});
 const J=o.querySelector('.jkt').getBoundingClientRect(),P=[...o.querySelectorAll('[data-z]')].map(e=>[(e.offsetLeft)/J.width*320,(e.offsetTop)/J.width*320]);let proche=[99];P.forEach((a,i)=>P.forEach((b,j)=>{if(j>i){const d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d<proche[0])proche=[d,B[i].k,B[j].k]}}));
 const svg=B.map(b=>pinSvg(b)).join('');const r={sea,E,K,proche,svg,nan:/NaN|undefined/.test(h+document.getElementById('pnDefs').innerHTML),def:document.getElementById('pnDefs').innerHTML,n:o.querySelectorAll('.pin svg').length};o.remove();return r}"""
def dessins(b):
    p=page(b,carnet('moyen'),auto=False);p.evaluate("()=>{location.hash='#records'}");p.wait_for_selector('#bdJkt .pin');V={}
    for th in TH:
        r=p.evaluate(DESS,th);V[th]=r;bas=[k for k in r['K'] if k[1]<4.5 or k[2]<3];ok(not r['E'] and not r['nan'] and r['n']==32,'dessins, %s : 32 pin\'s, aucun lien cassé'%th,[r['E'],r['nan'],r['n']]);ok(not bas,'dessins, %s : motif lisible sur chaque couleur'%th,bas)
        ok(r['proche'][0]>30,'dessins, %s : les pin\'s ne se recouvrent pas sur la veste'%th,r['proche'])
        if th in SAI:ok(r['sea']==SAI[th],'dessins, %s : la veste et le détail de sa saison'%th,r['sea'])
    ok(len({V[t]['svg']+V[t]['def'] for t in TH})==12,'dessins : une matière différente dans chacun des 12 thèmes')
    dét={t:V[t]['svg'].count('<g transform="translate(21 21)">') for t in TH};ok(all((V[t]['svg'].count('pnS')>=32)==(V[t]['sea']=='winter' and t!='minimal') for t in TH),'dessins : neige avec la veste d\'hiver seulement, rien en Minimal',dét)
    ok(not p.er,'dessins : aucune erreur',p.er);p.context.close()
# à la fin de l'animation : tout tient dans l'écran, ou se fait défiler ; boutons entiers ; le pin's gagné est à sa place
FIN="""()=>{const o=document.getElementById('bdgs'),W=innerWidth,P=[],r=e=>e.getBoundingClientRect(),h2=o.querySelector('h2'),B=[...o.querySelectorAll('.acts button')];if(o.scrollWidth>W+1)P.push('dépasse en largeur '+o.scrollWidth);o.scrollTop=0;
 const t=r(o.querySelector('.bgt')),v=r(o.querySelector('.jkt')),n=r(o.querySelector('.bgn')),a=r(o.querySelector('.acts'));if(t.top<0||t.left<0||t.right>W+1)P.push('titre coupé');if(v.top<t.bottom-1)P.push('veste sous le titre '+Math.round(t.bottom-v.top));if(v.bottom>n.top+2)P.push('veste sur le compte '+Math.round(v.bottom-n.top));if(n.bottom>a.top+1)P.push('compte sous les boutons '+Math.round(n.bottom-a.top));
 if(v.width<150)P.push('veste minuscule '+Math.round(v.width));o.scrollTop=1e5;const z=r(o.querySelector('.acts'));if(z.bottom>innerHeight+1)P.push('boutons hors écran');B.forEach(b=>{const q=r(b);if(q.height<44||b.scrollWidth>b.clientWidth+1||q.left<0||q.right>W+1)P.push('bouton '+b.textContent+' '+Math.round(q.width)+'×'+Math.round(q.height));const e=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);if(!b.contains(e))P.push('bouton caché : '+b.textContent)});
 if(o.querySelector('.bgc'))P.push('le pin\\'s vole encore');return {P,on:o.querySelectorAll('.pin.on .pnoff').length,sv:o.scrollHeight-innerHeight}}"""
TAILLES=[(390,844,1),(375,667,1),(320,568,1),(320,568,1.5),(844,390,1),(430,932,1.5)]
def ecrans(b,part=0,sur=1):
    for w,h,fs in TAILLES[part::sur]:
        p=page(b,carnet('moyen',fsz=fs),w,h,auto=False);G=p.evaluate("()=>badgeList().filter(b=>b.on).map(b=>b.k)")
        # le nom le plus long, dans le thème le plus large ; puis tous d'un coup dans un autre thème
        for i,(th,q) in enumerate([(TH[(TAILLES.index((w,h,fs))*2+j)%12],q) for j,q in enumerate(['un','tous'])]):
            p.evaluate("th=>{__t9.S.th=th;applyAcc()}",th);p.evaluate("([k])=>bdgShow(k,null,1,'Grâce à ce que tu as déjà noté')",[['3L'] if q=='un' else G]);p.wait_for_timeout(300);m=p.evaluate("()=>document.getElementById('bdgs').scrollWidth<=innerWidth+1")
            p.wait_for_timeout(1300);c=p.evaluate("()=>{const c=document.querySelector('.bgc');if(!c)return null;const a=c.getBoundingClientRect(),t=document.querySelector('.bgt').getBoundingClientRect(),b=document.querySelector('#bdgs .acts').getBoundingClientRect();return [a.top>=-2,t.top>=a.bottom-a.height*.12,t.bottom<=b.top+1]}") if q=='un' else None
            p.wait_for_timeout(3700 if q=='un' else 2700);r=p.evaluate(FIN);ok(m and not r['P'] and not r['on'] and c in(None,[True]*3) and not p.er,'écran %d × %d%s, %s, %s'%(w,h,' en grand texte' if fs>1 else '',th,'un badge' if q=='un' else '%d badges'%len(G)),[r,c,p.er]);p.evaluate("()=>bdgClose()");p.wait_for_timeout(250)
        p.context.close()
# ---- parcours
OUV="()=>{const o=document.getElementById('bdgs');return !o.hidden&&o.classList.contains('on')}"
vu=lambda p:p.evaluate("()=>{const o=document.getElementById('bdgs');return o.hidden?'':o.querySelector('h2').textContent}")
def attend(p,f,t=4000):
    try:p.wait_for_function(f,timeout=t);return True
    except Exception:return False
RES="()=>document.getElementById('gsheet').classList.contains('open')"
def saisie(p,x,r):p.evaluate("([x,r])=>{__t9.openForm();const f=__t9.form;f.place='street';f.ex=[x];f.perf={[x]:{s:1,r,kg:0,sec:0,sets:[{r,kg:0,sec:0}]}};submitForm()}",[x,r])
def ouverture(b):
    d=carnet();d.pop('cnt');d.pop('bdSeen',None);d['bdSeen']=['1','R'];p=page(b,d);ok(attend(p,OUV) and vu(p)=='4 badges gagnés' and 'déjà noté' in p.inner_text('#bdgs'),'première ouverture : les nouveaux badges déjà mérités arrivent ensemble, sans ceux déjà vus',vu(p));p.wait_for_timeout(2600);ok('6 badges sur 32' in p.inner_text('#bdgs'),'première ouverture : le compte est juste',p.inner_text('#bdgs')[-60:])
    p.click('#bdgOk');p.wait_for_timeout(400);ok(vu(p)=='','première ouverture : « Continuer » ferme');p.reload();p.wait_for_function('()=>window.CARNET_OK');p.wait_for_timeout(2200);ok(vu(p)=='','deuxième ouverture : rien');ok(not p.er,'première ouverture : aucune erreur',p.er);p.context.close()
    p=page(b,dict(d,bdAn=False));p.wait_for_timeout(1800);a=vu(p);p.evaluate("()=>{location.hash='#records'}");p.wait_for_selector('#bdJkt .pin.on');ok(a=='' and p.locator('.pin.new').count()==4 and len(p.evaluate('()=>__t9.S.bdSeen'))==6,'animation coupée dans les réglages : pas d\'écran, les pin\'s arrivent sur la veste',[a,p.locator('.pin.new').count()])
    p.evaluate("()=>{location.hash='#reglages-messages'}");p.wait_for_selector('[data-t6="bdAn"]');p.click('[data-t6="bdAn"]');ok(p.evaluate("()=>__t9.S.bdAn")==True,'réglage « Animation des badges » : rallumé au toucher');p.reload();p.wait_for_function('()=>window.CARNET_OK');ok(p.evaluate("()=>__t9.S.bdAn")==True,'réglage gardé après fermeture');p.context.close()
    p=page(b,dict(jeux.donnees('vide'),lang='fr'));p.wait_for_timeout(1800);ok(vu(p)=='' and p.evaluate("()=>badgeList().every(b=>!b.on)") and not p.er,'carnet vide : aucun écran, aucune erreur',p.er);p.context.close()
def seance(b):
    p=page(b,carnet(**VIDE));p.wait_for_timeout(1300);a=vu(p);saisie(p,'Tractions',12);ok(a=='' and attend(p,OUV) and vu(p)=='2 badges gagnés','fin de séance : un seul écran pour deux badges',[a,vu(p)]);ok(not p.evaluate(RES),'fin de séance : le résumé attend');p.wait_for_timeout(1800);p.click('#bdgOk');ok(attend(p,RES),'fin de séance : puis le résumé s\'ouvre')
    p.evaluate("()=>document.querySelector('#gbox .acts .btn:last-child').click()");p.wait_for_timeout(1800);ok(vu(p)=='','badge annoncé une seule fois')
    # séance corrigée : le badge se perd, puis se regagne et il est annoncé de nouveau
    p.evaluate("()=>{const s=__t9.S.sessions[0];s.perf.Tractions.r=8;s.perf.Tractions.sets[0].r=8;__t9.S.recs=[];__t9.save()}");p.wait_for_timeout(1500);a=[vu(p),p.evaluate("()=>__t9.S.bdSeen.includes('T10')")];p.evaluate("()=>{const s=__t9.S.sessions[0];s.perf.Tractions.r=11;s.perf.Tractions.sets[0].r=11;__t9.save()}")
    ok(a==['',False] and attend(p,OUV) and vu(p)=='10 tractions en une série','séance corrigée : badge retiré sans bruit, annoncé de nouveau quand il est regagné',[a,vu(p)]);ok(not p.er,'fin de séance : aucune erreur',p.er);p.context.close()
def record(b):
    d=carnet(**dict(VIDE,**{'sessions':[S({'Dips':[{'r':9,'kg':0}]})],'recs':[{'id':'r1','name':'Dips','unit':'reps','hist':[{'d':J(-1),'v':9}]}],'bdSeen':['1']}));p=page(b,d);p.wait_for_timeout(1300);a=vu(p);saisie(p,'Dips',11);p.wait_for_timeout(700)
    ok(a=='' and p.locator('#rec6').count()==1 and vu(p)=='','record battu : d\'abord l\'écran du record',vu(p));p.click('#recX');ok(attend(p,OUV) and vu(p)=='Premier record battu' and 'Dips : 11 rép.' in p.inner_text('#bdgs .bgw'),'puis le badge, avec le record',vu(p));p.keyboard.press('Escape');ok(attend(p,RES),'puis le résumé (Échap ferme le badge)');ok(not p.er,'record : aucune erreur',p.er);p.context.close()
    p=page(b,dict(d,cheer=False));p.wait_for_timeout(1300);saisie(p,'Dips',12);ok(attend(p,OUV) and p.locator('#rec6').count()==0,'encouragements coupés : le badge s\'affiche quand même',vu(p));p.click('#bdgOk');ok(attend(p,RES),'encouragements coupés : puis le résumé');p.context.close()
    # un record invraisemblable : la question posée depuis l'écran du record reste visible, la réponse compte, le résumé ne l'annonce plus (B-117)
    p=page(b,dict(d,bdSeen=[]));p.wait_for_timeout(1300);F=lambda:(vu(p) and p.click('#bdgOk'),p.wait_for_timeout(400));F();saisie(p,'Dips',24);p.wait_for_selector('#rec6 [data-s9rf]');p.wait_for_timeout(900);p.click('#rec6 [data-s9rf]');p.wait_for_timeout(5200)
    a=[vu(p),p.locator('[data-s9ra="emom"]').count(),p.evaluate("()=>{const b=document.querySelector('[data-s9ra=\"emom\"]');if(!b)return 0;const r=b.getBoundingClientRect();return document.elementFromPoint(r.left+r.width/2,r.top+r.height/2)===b}")];ok(a==['',1,True],'record trop beau : « C\'était un EMOM ? » reste devant, aucun badge par-dessus',a)
    if a[1]:p.click('[data-s9ra="emom"]')
    p.wait_for_timeout(1500);F();o=attend(p,RES);t=p.inner_text('#gbox') if o else '';ok(o and p.evaluate("()=>__t9.S.recs[0].hist.length")==1 and 'EMOM' in t and 'Record' not in t,'puis le résumé, sans le record corrigé',[o,t[:200]])
    # une autre fiche ouverte pendant l'attente : ni badge ni résumé par-dessus
    p.click('#gsheet .shx');p.wait_for_timeout(500);p.evaluate("()=>{__t9.S.bdSeen=['1'];__t9.S.sessions=[];__t9.save()}");p.wait_for_timeout(300);saisie(p,'Tractions',12);p.evaluate("()=>showGuide('Tractions')");p.wait_for_timeout(4200);a=[vu(p),'Tractions' in p.inner_text('#gbox')];p.click('#gsheet .shx');ok(a==['',True] and attend(p,OUV),'une fiche ouverte après l\'enregistrement : le badge attend qu\'elle soit fermée',a);ok(not p.er,'record corrigé : aucune erreur',p.er);p.context.close()
def minuteur(b):
    p=page(b,carnet(**VIDE));p.wait_for_timeout(1200);F=lambda:(p.click('#bdgOk'),p.wait_for_timeout(350))
    for t,js,nom in [('EMOM fini',"__t9.S.cnt.emom=1;__t9.save()",'Premier EMOM terminé'),('étape de skill',"location.hash='#skills';setTimeout(()=>skTap('dips:0'),350)",'Première étape de skill'),('test max',"__t9.S.tests={'2026-12':{Tractions:4}};__t9.save()",'Premier test max')]:
        p.evaluate('()=>{%s}'%js);ok(attend(p,OUV) and vu(p)==nom,t+' : badge annoncé',vu(p));F()
    # une étape touchée par erreur : « Annuler » est encore là après l'écran du badge, et retire le badge
    p.evaluate("()=>skTap('lsit:0')");p.wait_for_timeout(1500);p.evaluate("()=>{__t9.S.skills={};__t9.S.bdSeen=__t9.S.bdSeen.filter(k=>k!=='S1');__t9.save()}");p.wait_for_timeout(5200);p.evaluate("()=>{location.hash='#skills'}");p.wait_for_timeout(300);p.evaluate("()=>skTap('lsit:0')");o=attend(p,OUV);p.wait_for_timeout(3600);p.click('#bdgOk');p.wait_for_timeout(500)
    a=p.evaluate("()=>{const s=document.getElementById('snack');return !s.hidden&&!s.classList.contains('off')&&document.getElementById('undo').offsetWidth>0}");p.evaluate("()=>document.getElementById('undo').click()");p.wait_for_timeout(300);ok(o and a and p.evaluate("()=>[!Object.keys(__t9.S.skills.lsit||{}).length,badgeList().find(b=>b.k==='S1').on]")==[True,False],'étape touchée par erreur : « Annuler » attend sous l\'écran du badge et retire les deux',[o,a]);p.wait_for_timeout(1200);ok(vu(p)=='' and not p.evaluate("()=>__t9.S.bdSeen.includes('S1')"),'étape annulée : badge retiré sans bruit',vu(p))
    p.evaluate("()=>{__t9.S.goals=[{ex:'Dips',target:20,unit:'reps',done:'%s'}];__t9.openForm();__t9.save()}"%J(-1));p.wait_for_timeout(1900);a=vu(p);p.evaluate("()=>document.getElementById('cancel').click()");ok(a=='' and attend(p,OUV) and vu(p)=='Premier objectif atteint','jamais pendant une saisie, mais juste après',[a,vu(p)]);F()
    p.evaluate("()=>{location.hash='#minuteurs'}");p.wait_for_timeout(300);p.evaluate("()=>{const i=document.createElement('input');i.id='zz';document.body.append(i);i.focus();__t9.S.cnt.pyr=1;__t9.save()}");p.wait_for_timeout(1900);a=vu(p);p.evaluate("()=>document.getElementById('zz').remove()");ok(a=='' and attend(p,OUV),'jamais pendant qu\'un champ est ouvert, mais juste après',[a,vu(p)]);F();ok(not p.er,'minuteur, skill, test, objectif : aucune erreur',p.er);p.context.close()
def calme(b):
    p=page(b,carnet(anim='os'),375,667,reduced_motion='reduce',auto=False);p.evaluate("()=>bdgShow(['1'],null,1)");p.wait_for_timeout(120);ok(p.locator('.bgc').count()==0 and p.locator('#bdgRe').count()==0 and p.locator('#bdgs .pin.on .pnoff').count()==0,'animations réduites : badge déjà posé, rien ne bouge');p.click('#bdgOk');p.wait_for_timeout(80);ok(vu(p)=='' and not p.er,'animations réduites : fermé tout de suite',p.er);p.context.close()
def gestes(b):
    p=page(b,carnet(),auto=False);p.evaluate("()=>{location.hash='#records'}");p.wait_for_selector('#bdJkt .pin.on');p.locator('#bdJkt .pin.on').first.click(force=True);p.click('[data-bdre]');p.wait_for_timeout(1500);p.mouse.move(195,304);p.mouse.down();p.mouse.move(330,320,steps=6);p.wait_for_timeout(2000);f=p.evaluate("()=>document.querySelector('.bgc .in').style.transform")
    ok(p.evaluate("()=>document.querySelector('.bgv').style.visibility")=='hidden' and 'rotateY(84' in f,'le pin\'s tourne au doigt, la veste attend',f);p.mouse.up();p.wait_for_timeout(2500);ok(p.locator('.bgc').count()==0,'lâché : il s\'épingle')
    p.keyboard.press('Tab');a=p.evaluate("()=>document.activeElement.id");p.keyboard.press('Tab');z=p.evaluate("()=>document.activeElement.id");p.keyboard.press('Tab');ok([a,z,p.evaluate("()=>document.activeElement.id")]==['bdgRe','bdgOk','bdgRe'],'clavier : Tab reste dans l\'écran',[a,z])
    p.click('#bdgRe');p.wait_for_timeout(250);p.click('#bdgOk');p.wait_for_timeout(1900);ok(vu(p)=='' and p.evaluate("()=>document.activeElement.hasAttribute('data-bdre')"),'« Continuer » ferme en plein mouvement, rien ne revient, retour au bouton touché');p.evaluate("()=>bdgShow(['1'],null,1)");p.wait_for_timeout(200);p.go_back();p.wait_for_timeout(400);ok(vu(p)=='' and p.evaluate("()=>location.hash")=='#records','bouton Retour du téléphone : ferme l\'écran, reste sur la page',p.evaluate("()=>location.hash"));
    a=p.text_content('#bdSub');p.evaluate("()=>{__t9.S.tests['2020-01']={Tractions:21};__t9.save()}");p.wait_for_timeout(120);z=p.text_content('#bdSub');ok(a!=z and p.evaluate("()=>[...document.querySelectorAll('#bdJkt .pin')].pop().classList.contains('on')"),'badge gagné sur la page des badges : veste et compte à jour tout de suite',[a,z])
    ok(not p.er,'gestes : aucune erreur',p.er);p.context.close()
CAS={f.__name__:f for f in(seuils,dessins,ouverture,seance,record,minuteur,calme,gestes)};CAS.update({'ecrans':ecrans})
def lance(t):
    n,a=t[0],t[1:]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=EXE)
        try:CAS[n](b,*a)
        except Exception as e:ok(False,n+' : le contrôle s\'est arrêté',' '.join(str(e).split('\n')[:3]))
        b.close()
    L=list(R);R.clear();return L
if __name__=='__main__':
    N=[a for a in sys.argv[1:] if a in CAS] or list(CAS);L=[(n,) for n in N if n!='ecrans'];E=[('ecrans',i,3) for i in range(3)] if 'ecrans' in N else []
    with ProcessPoolExecutor(4) as ex:R=[r for x in ex.map(lance,E+L) for r in x]
    for c,t in R:print(t)
    k=sum(1 for r in R if not r[0]);print('BADGES : %d / %d contrôles, %d échec(s)'%(len(R)-k,len(R),k));sys.exit(1 if k or not R else 0)
