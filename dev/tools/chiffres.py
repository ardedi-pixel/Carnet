#!/usr/bin/env python3
"""Les chiffres de Progrès recalculés à part (v9.3).
Des carnets tirés au hasard (échauffements, EMOM, pyramides, lest, assistance, vieilles séances sans détail, trous de plusieurs
semaines) sont ouverts dans l'appli ; ici, en Python, on refait les calculs d'après les RÈGLES ÉCRITES ci-dessous, sans regarder le
code de l'appli, puis on compare avec ce qui est affiché. Une différence = une erreur d'un côté ou de l'autre, à regarder.
  python3 dev/tools/copie.py python3 dev/tools/chiffres.py [nombre de carnets] [graine]
Règles : un échauffement ne compte nulle part (sauf si la personne n'a noté que ça) ; EMOM et pyramide n'entrent pas dans les
meilleures séries, mais leurs séries et leur volume comptent dans la régularité ; une période de N jours finit aujourd'hui et se
compare aux N jours d'avant ; sans période d'avant : les 3 dernières séances comparées à la première ; mesure d'un exercice :
secondes pour une tenue, charge si au moins la moitié des séances en ont une, sinon répétitions."""
import sys,os,re,json,math,random,datetime as dt
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
T=dt.date.today();K=lambda d:d.strftime('%Y-%m-%d');J=lambda n:K(T+dt.timedelta(days=n));D=lambda s:dt.date.fromisoformat(s)
EX={'Tractions':'r','Pompes':'r','Dips':'r','Bench press':'kg','Squat':'kg','Curl haltères':'kg','L-sit':'sec','Planche abdos':'sec'}
PDC={'Tractions','Pompes','Dips'}   # poids du corps : la charge est un lest (« +10 kg »)
MOIS=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
PER={'30':30,'91':91,'182':182,'365':365,'0':0}
# ---------- écriture des nombres, comme en français
arr=lambda x:math.floor(x+.5)
def n1(v):v=arr(v*10)/10;return str(int(v) if v==int(v) else v).replace('.',',')
milliers=lambda v:re.sub(r'(?<=\d)(?=(\d{3})+$)',' ',str(arr(v)))+' kg'
def duree(m):m=arr(m);return '0 min' if m<=0 else '%d min'%m if m<60 else '%d h'%(m//60)+(' %02d'%(m%60) if m%60 else '')
gros=lambda v:n1(v/1000)+' t' if v>=1000 else '%d kg'%arr(v)
def jour(s,an=False):d=D(s);return '%d %s'%(d.day,MOIS[d.month-1])+(' %d'%d.year if an or d.year!=T.year else '')
propre=lambda t:re.sub(r'\s+',' ',(t or '').replace('\u202f',' ').replace('\u00a0',' ').replace('1er ','1 ')).strip()
# ---------- un carnet au hasard
def carnet(g):
    R=random.Random(g);jours=R.choice([9,20,45,100,200,400,800]);nb=max(1,int(jours/7*R.choice([1,2,3.5])));S=[];X=R.sample(sorted(EX),R.randint(3,8));niv={x:R.uniform(.6,1.4) for x in X};lest={x:R.choice([0,0,.3,.8]) for x in PDC}
    dates=sorted(R.randint(-jours+1,0) for _ in range(nb));trou=R.choice([None,None,(-jours//2-20,-jours//2+20)]);dates=[d for d in dates if not(trou and trou[0]<=d<=trou[1])] or [0];pris={}
    for i,d in enumerate(dates):
        dispo=[x for x in X if x not in pris.setdefault(d,set())]
        if not dispo or len(pris[d])>4:continue
        ex=R.sample(dispo,min(len(dispo),R.randint(1,4)));pris[d]|=set(ex);perf={};av=1+(d+jours)/max(60,jours)*.5
        for x in ex:
            u=EX[x];h=R.random();base={'r':12,'kg':60,'sec':40}[u]*niv[x]*av
            def serie(f=1):
                if u=='sec':return {'r':0,'kg':0,'sec':max(3,int(base*f*R.uniform(.7,1.1)))}
                if u=='kg':return {'r':R.randint(1,15),'kg':round(base*f*R.uniform(.75,1.1)/2.5)*2.5,'sec':0}
                z={'r':max(1,int(base*f*R.uniform(.6,1.15))),'kg':round(R.uniform(2,20)/1.25)*1.25 if R.random()<lest.get(x,0) else 0,'sec':0}
                if x=='Tractions' and not z['kg'] and R.random()<.12:z['as']=R.choice([5,10,15])
                return z
            if h<.07:continue                                              # coché, sans aucun chiffre
            if h<.15:z=serie();z.pop('as',None);perf[x]=dict(z,s=R.randint(1,5));continue   # vieille séance : un résumé, pas de détail
            if h<.22 and u!='sec':
                if R.random()<.5:n,q=R.choice([8,10]),R.randint(4,12);perf[x]={'fm':'emom','em':{'n':n,'rpm':q,'tot':n*q},'sets':[{'r':q,'kg':0,'sec':0} for _ in range(n)],'s':n,'r':q,'kg':0,'sec':0}
                else:m=R.randint(4,20);L=list(range(1,m+1))+list(range(m-1,0,-1));perf[x]={'fm':'pyr','py':{'L':L,'b':m},'sets':[{'r':r,'kg':0,'sec':0} for r in L],'s':len(L),'r':m,'kg':0,'sec':0}
                continue
            L=[serie() for _ in range(R.randint(1,5))]
            for z in L:
                if R.random()<.1:z['t']=R.choice('df')
            if R.random()<.3:   # échauffements, parfois plus longs que les séries de travail
                for _ in range(R.randint(1,2)):
                    z=serie(.5)
                    if u=='r':z['r']=int(z['r']*R.choice([1,4]))
                    if u=='sec':z['sec']=int(z['sec']*R.choice([1,4]))
                    L.insert(0,dict(z,t='w'))
            if R.random()<.03:L=[dict(z,t='w') for z in L]
            W=[z for z in L if z.get('t')!='w'] or L
            perf[x]={'sets':L,'s':len(W),'r':max(z['r'] for z in W),'kg':max(z['kg'] for z in W),'sec':max(z['sec'] for z in W)}
        S.append({'id':'c%d_%d'%(g,i),'date':J(d),'place':R.choice(['street','garage','salle']),'types':R.choice([[],['force'],['force','emom']]),'ex':ex,'perf':perf,'dur':R.choice([0,30,45,60,75,90]),'note':''})
    recs=[]
    for x in X:
        if R.random()<.7:
            v=R.randint(5,40);H=[]
            for d in sorted(R.sample(range(-max(jours,12)+1,1),R.randint(1,6))):H.append({'d':J(d),'v':v});v=max(1,v+R.choice([-2,1,2,2.5,5]))
            recs.append({'id':'r'+str(len(recs)),'name':x,'unit':{'r':'reps','kg':'kg','sec':'sec'}[EX[x]],'hist':H})
    bw=[{'d':J(d),'v':round(R.uniform(70,80),1)} for d in sorted(R.sample(range(-jours,1),min(jours,R.choice([0,1,6]))))]
    return dict(v=5,sessions=S,rest=[],comps=[],decoys=[],recs=recs,demo=False,upd=g+1,name='',onb=True,goal=R.randint(1,5),skills={},fav=[],th='minimal',splash='off',musSeen=2,bw=bw,tests={},goals=[],sugg=False,seas=False,
        bilanSeen=K(T.replace(day=1)-dt.timedelta(days=1))[:7],lastSeen=int(dt.datetime.now().timestamp()*1000))
# ---------- les règles
def travail(p):
    L=p.get('sets') or [];W=[z for z in L if z.get('t')!='w']
    return W or L or [{k:p.get(k,0) for k in('r','kg','sec')}]*(p.get('s') or 1)
chiffre=lambda p:any(z.get(k,0)>0 for z in (p.get('sets') or [p]) for k in('r','kg','sec'))
def lignes(c,x):
    out=[]
    for s in sorted(c['sessions'],key=lambda s:s['date']):
        p=s['perf'].get(x)
        if not p or p.get('fm') or not chiffre(p):continue
        W=travail(p);b=[w['v'] for w in c['bw'] if w['d']<=s['date']];As=[z['as'] for z in W if z.get('as')]
        out.append({'d':s['date'],'W':W,'r':max(z['r'] for z in W),'kg':max(z['kg'] for z in W),'sec':max(z['sec'] for z in W),'vol':sum(z['r']*z['kg'] for z in W),'as':min(As) if As else 0,
            'rm':max(z['kg']*(1+z['r']/30) if z['kg']>0 and 1<=z['r']<=12 else 0 for z in W),'eff':max(b[-1]+z['kg']-z.get('as',0) for z in W) if b and x in PDC else 0})
    return out
def mesure(x,L):
    if EX[x]=='sec' and any(l['sec']>0 for l in L):return 'sec'
    k=sum(l['kg']>0 for l in L);return 'kg' if k and k*2>=len(L) else 'r' if any(l['r']>0 for l in L) else 'kg' if k else 'sec'
def meilleur(m,L):
    """(valeur, répétitions à cette charge, date de la première fois)"""
    C=[(z[m],z['r'],l['d']) for l in L for z in l['W'] if z.get(m,0)>0] if m in('kg','r','sec') else [(l[m],0,l['d']) for l in L if l[m]>0]
    if not C:return None
    v=min(c[0] for c in C) if m=='as' else max(c[0] for c in C);r=max(c[1] for c in C if c[0]==v) if m=='kg' else 0
    return v,r,min(c[2] for c in C if c[0]==v and (m!='kg' or c[1]==r))
UN={'kg':'kg','rm':'kg','as':'kg','eff':'kg','r':'rép.','sec':'s'}
def texte(m,x,b):return ('≈ ' if m=='rm' else '+' if m=='kg' and x in PDC else '')+(milliers(b[0]) if m=='vol' else n1(b[0])+' '+UN[m])+(' × %d'%b[1] if m=='kg' and b[1] else '')
def ecart(m,A,B):
    d=arr((B[0]-A[0])*10)/10
    if d:return (-1 if m=='as' else 1)*(1 if d>0 else -1),('+' if d>0 else '−')+(milliers(abs(d)) if m=='vol' else n1(abs(d))+' '+UN[m])
    if m=='kg' and A[1]!=B[1] and A[1] and B[1]:return (1 if B[1]>A[1] else -1),('+' if B[1]>A[1] else '−')+'%d rép.'%abs(B[1]-A[1])
    return 0,'stable'
def evolution(c,x,n,m=None):
    L=lignes(c,x);de=J(-n+1) if n else '';C=[l for l in L if l['d']>=de]
    if not C:return None
    m=m or mesure(x,C);av=lambda Q:[l for l in Q if l[m]>0];c1=av(C);a=av([l for l in L if J(-2*n+1)<=l['d']<de]) if n else []
    if not c1:return None
    e={'x':x,'m':m,'n':len(C),'d':C[-1]['d'],'B':meilleur(m,c1),'ref':'','s':0,'t':'nouveau'}
    if a:e['A']=meilleur(m,a);e['ref']='p'
    elif len(c1)>1:e['A']=meilleur(m,c1[:1]);e['B']=meilleur(m,c1[1:][-3:]);e['ref']='f'
    if 'A' in e:e['s'],e['t']=ecart(m,e['A'],e['B'])
    return e
def battus(c,de):
    out=[]
    for r in c['recs']:
        m=0
        for i,h in enumerate(r['hist']):
            if i and h['v']>m and h['d']>=de:out.append((h['d'],r['name'],n1(h['v'])+' '+{'reps':'rép.','kg':'kg','sec':'s'}[r['unit']],'avant '+n1(m)))
            m=max(m,h['v'])
    return sorted(out,key=lambda z:z[0],reverse=True)
F={'n':lambda s:1,'dur':lambda s:s['dur'],'st':lambda s:sum(len([z for z in travail(p) if z['r'] or z['kg'] or z['sec']]) if p.get('sets') else p.get('s',0) for p in s['perf'].values()),
   'vol':lambda s:sum(z['r']*z['kg'] for p in s['perf'].values() for z in (travail(p) if p.get('sets') else [p]*(p.get('s') or 1)))}
def regularite(c,n,m):
    f=F[m];S=c['sessions'];f0=min(s['date'] for s in S);de=max(J(-n+1),f0) if n else f0;som=lambda a,b:sum(f(s) for s in S if a<=s['date']<=b);sem=lambda a,b:max(1,((D(b)-D(a)).days+1)/7);tot=som(de,K(T));av=tot/sem(de,K(T));o={}
    dit={'n':lambda v:n1(v)+' séance'+('s' if v>=2 else ''),'st':lambda v:'%d série%s'%(arr(v),'s' if v>=2 else ''),'dur':duree,'vol':gros}[m]
    o['b']=n1(arr(av*10)/10) if m=='n' else str(arr(av)) if m=='st' else dit(av)
    o['em']=''
    if n and f0<J(-n+1):
        a=max(f0,J(-2*n+1));e=J(-n);w=((D(e)-D(a)).days+1)/7
        if w>=2:
            p=som(a,e)/w;d=av-p;q=arr(d*10)/10 if m=='n' else arr(d)
            if p or tot:o['em']=('+' if q>0 else '−')+{'n':n1,'st':n1,'dur':duree,'vol':gros}[m](abs(q)) if q else "pareil qu'avant"
    if not tot:return o
    j=(T-D(de)).days+1;g='w' if j<=190 else 'm' if j<=930 else 'q';lundi=lambda d:d-dt.timedelta(days=d.weekday())
    cle=lambda d:K(lundi(d)) if g=='w' else (d.year,d.month if g=='m' else (d.month-1)//3);B={};d=D(de)
    while d<=T:B.setdefault(cle(d),0);d+=dt.timedelta(days=1)
    for s in S:
        if de<=s['date']<=K(T):B[cle(D(s['date']))]+=f(s)
    o['barres']=list(B.values())
    if m=='n' and g=='w':
        P=[v for q,v in B.items() if q!=cle(T) or v>=c['goal']];h=sum(v>=c['goal'] for v in P)
        if len(P)>1:o['but']='Objectif de %d atteint %d semaine%s sur %d.'%(c['goal'],h,'s' if h>1 else '',len(P))
    return o
# carte des muscles : lue dans l'appli (ce sont des données) ; le calcul est refait ici : principal = 1 série, secondaire = jusqu'à ½ série
def muscles(c,n,carte):
    S=c['sessions'];f0=min(s['date'] for s in S);de=max(J(-n+1),f0) if n else f0;nj=lambda a,b:(D(b)-D(a)).days+1
    def vol(a,b):
        V={}
        for s in S:
            if a<=s['date']<=b:
                for x in s['ex']:
                    p=s['perf'].get(x);q=1 if not p else len(travail(p)) if p.get('sets') else p.get('s') or 1
                    for m,v in carte[x].items():V[m]=V.get(m,0)+q*(1 if v>=.9 else .5*min(1,v/.5))
        return {m:arr(v*10)/10 for m,v in V.items() if v>0}
    A=vol(de,K(T));w=max(1,nj(de,K(T))/7);B=None
    if n and f0<J(-n+1):
        a=max(f0,J(-2*n+1));j=nj(a,J(-n))
        if j>=14:B,wb=vol(a,J(-n)),j/7
    def fl(m):
        if B is None:return ''
        x,y=A[m]/w,B.get(m,0)/wb;return '' if abs(x-y)<1 or abs(x-y)<.2*max(x,y) else '↑ ' if x>y else '↓ '
    return {m:fl(m)+n1(arr(v/w) if v/w>=9.95 else arr(v/w*10)/10) for m,v in A.items()}
# ---------- ce que l'appli affiche
LIRE="""()=>{const t=e=>e?e.textContent:'',q=(s,b)=>[...(b||document).querySelectorAll(s)],m=document.querySelector('#stE [data-evm]');if(m&&/Voir/.test(m.textContent))m.click();
 const E={k:q('#stE [data-evf] b').map(b=>+b.textContent),L:q('#stE [data-fx]').map(b=>[b.dataset.fx,t(b.querySelector('.rw9n small')),t(b.querySelector('.rw9d b')),/ up/.test(b.querySelector('.rw9d').className)?1:/ dn/.test(b.querySelector('.rw9d').className)?-1:0])};
 const R={n:+t(document.querySelector('#stC .st9h b'))||0,L:q('#stC [data-fx]').map(b=>[b.dataset.fx,t(b.querySelector('.rw9n small')),t(b.querySelector('.rw9d b')),t(b.querySelector('.rw9d small'))])},G={};
 for(const k of ['st','dur','vol','n']){document.querySelector('#stR [data-evo="'+k+'"]').click();const c=document.getElementById('stRc');G[k]={b:t(document.querySelector('#stR .st9b b')),em:t(document.querySelector('#stR .st9b em')),but:q('#stR .st9n').map(t).filter(x=>/^Objectif/.test(x))[0]||'',barres:c&&c._g?c._g.P.map(p=>p.v):null}}
 return {E,R,G,M:Object.fromEntries(q('#an7 .mu9l li').map(l=>[l.querySelector('span').textContent,t(l.querySelector('b'))]))}}"""
FICHE="""x=>{exSheet(x);const t=e=>e?e.textContent:'',o={h:t(document.querySelector('#fx9 .fx9h .st9n')),per:(document.querySelector('#fx9 [data-fxp][aria-pressed=true]')||{dataset:{}}).dataset.fxp,ev:{},mm:[...document.querySelectorAll('#fx9 .fx9l')[0]?.querySelectorAll('li')||[]].map(l=>[l.querySelector('span').firstChild.textContent,t(l.querySelector('small')),t(l.querySelector('b'))])};
 const M=[...document.querySelectorAll('#fx9 [data-fxm]')].map(b=>b.dataset.fxm);for(const k of M.length?M:['']){if(k)document.querySelector('#fx9 [data-fxm="'+k+'"]').click();o.ev[k]=[t(document.querySelector('#fx9 .fx9d b')),t(document.querySelector('#fx9 .fx9d span')),!!document.querySelector('#fx9 .gr9 svg')]}return o}"""
NOM={'r':'Répétitions max','sec':'Durée max','vol':'Volume max (séance)','rm':'1RM estimé max','as':'Assistance la plus faible'}
def un(g):
    """un carnet : renvoie (nombre de comparaisons, différences)"""
    from playwright.sync_api import sync_playwright
    c=carnet(g);P=[];n=[0];u=os.environ.get('CARNET','http://localhost:8768/')
    def eg(ou,vu,att):
        n[0]+=1;vu=propre(vu) if isinstance(vu,str) else vu;att=propre(att) if isinstance(att,str) else att
        if vu!=att:P.append('carnet %d, %s : affiché %r, attendu %r'%(g,ou,vu,att))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');x=b.new_context(viewport={'width':390,'height':844},service_workers='block',locale='fr-FR');q=x.new_page();E=[];q.on('pageerror',lambda e:E.append(str(e)[:200]))
        q.add_init_script("localStorage.setItem('carnet-info','1');localStorage.setItem('carnet-inst','1');localStorage.setItem('carnet-bkn',String(Date.now()));localStorage.setItem('carnet-seances',%s);window.__noSum9=1"%json.dumps(json.dumps(c)))
        q.goto(u+'#stats');q.wait_for_selector('#stR [data-evo]',timeout=20000);tous=[z for z in EX if lignes(c,z)];carte=q.evaluate("L=>Object.fromEntries(L.map(x=>[x,anMap(x)]))",sorted(EX));tout=c;lieu=random.Random(g).choice(c['sessions'])['place']
        for k,nj,filtre in [(k,n,0) for k,n in PER.items()]+[('91',91,1),('0',0,1)]:
            if filtre and c is tout:   # deux derniers tours : page filtrée sur un lieu
                q.click('#stP [data-stf="open"]');q.click('#gbox [data-fpl="%s"]'%lieu);q.click('#gbox [data-stf="ok"]');q.wait_for_timeout(120);c=dict(tout,sessions=[z for z in tout['sessions'] if z['place']==lieu])
            q.click('#stP [data-st9="%s"]'%k);r=q.evaluate(LIRE);ou='période %s, '%k+('lieu %s, '%lieu if c is not tout else '')
            W={z:e for z in EX for e in [evolution(c,z,nj)] if e};cp=[e for e in W.values() if e['ref']=='p']
            eg(ou+'compteurs progrès / stable / baisse',r['E']['k'],[sum(e['s']==s for e in cp) for s in(1,0,-1)] if cp else [])
            eg(ou+'exercices listés',sorted(l[0] for l in r['E']['L']),sorted(W));nb=[W[l[0]]['n'] for l in r['E']['L'] if l[0] in W];eg(ou+'ordre (les plus travaillés d\'abord)',nb,sorted(nb,reverse=True))
            for l in r['E']['L']:
                e=W.get(l[0])
                if e:eg(ou+l[0]+', meilleure série',l[1],texte(e['m'],l[0],e['B']));eg(ou+l[0]+', évolution',l[2],e['t']);eg(ou+l[0]+', sens',l[3],e['s'])
            R=battus(c,J(-nj+1) if nj else '');eg(ou+'records battus',r['R']['n'],len(R));A=[(jour(d,False).rsplit(' ',1)[0] if D(d).year!=T.year else jour(d),a,v,w) for d,a,v,w in R]
            for l in r['R']['L']:eg(ou+'record '+l[0],(propre(l[1]),l[0],propre(l[2]),propre(l[3])) in A,True)
            for m in F:
                o=regularite(c,nj,m);v=r['G'][m];eg(ou+m+' par semaine',v['b'],o['b']);eg(ou+m+' comparé',re.sub(r' par rapport.*','',propre(v['em'])),o['em']);eg(ou+m+' objectif',v['but'],o.get('but',''));eg(ou+m+' barres',v['barres'] or [],o.get('barres',[]))
            eg(ou+'muscles',{a:propre(b) for a,b in r['M'].items()},muscles(c,nj,carte))
        c=tout;q.click('#stP [data-stf="0"]')
        q.click('#stP [data-st9="%s"]'%random.Random(g).choice(list(PER)));per=q.evaluate("document.querySelector('#stP [aria-pressed=true]').dataset.st9")
        for z in tous:
            f=q.evaluate(FICHE,z);L=lignes(c,z);ou='fiche %s, '%z;eg(ou+'séances',f['h'],'%d séance%s notée%s depuis le %s'%(len(L),'s' if len(L)>1 else '','s' if len(L)>1 else '',jour(L[0]['d'],True)))
            nj=PER[per];pr='0' if nj and sum(l['d']>=J(-nj+1) for l in L)<2 else per;eg(ou+'période ouverte',f['per'],pr)
            rc=next((r for r in c['recs'] if r['name']==z),None);V=[];rk=rc and {'reps':'r','kg':'kg','sec':'sec'}[rc['unit']]
            for m in('kg','r','sec','rm','vol','as'):
                t=meilleur(m,L)
                if rc and m==rk:
                    h=max(rc['hist'],key=lambda h:h['v'])
                    if not t or h['v']>t[0]:t=(h['v'],0,h['d'])
                if t:V.append([('Lest max' if z in PDC else 'Charge max') if m=='kg' else NOM[m],jour(t[2]),texte(m,z,t)])
            eg(ou+'meilleures valeurs',[[propre(a) for a in l] for l in f['mm']],[[propre(a) for a in l] for l in V])
            for m,(t,s,gr) in f['ev'].items():
                nj=PER[pr];e=evolution(c,z,nj,m or (EX[z] if EX[z]=='sec' else 'r'))
                if not e:eg(ou+(m or 'mesure')+' sans valeur',gr,False);continue
                eg(ou+(m or 'mesure')+', évolution',t,e['t'] if 'A' in e else '')
                if 'A' in e:eg(ou+(m or 'mesure')+', valeur de départ',re.search(r'\((.*)\)\s*$',propre(s))[1] if '(' in s else s,texte(e['m'],z,e['A']))
            q.keyboard.press('Escape')
        q.wait_for_timeout(150);q.evaluate("location.hash='#records'");q.wait_for_timeout(250);q.evaluate("(document.querySelector('[data-rcall]')||{click(){}}).click()");A={}
        for l in q.evaluate("[...document.querySelectorAll('#rList [data-fx]')].map(b=>[b.dataset.fx,b.querySelector('.rw9n small').textContent,b.querySelector('.rw9d b').textContent,(b.querySelector('.rw9d small')||{}).textContent||''])"):A[l[0]]=[propre(a) for a in l[1:]]
        W={}
        for r in c['recs']:
            m=a=0;d=''
            for h in r['hist']:
                if h['v']>m:a,m,d=m,h['v'],h['d']
            W[r['name']]=[jour(d),n1(m)+' '+{'reps':'rép.','kg':'kg','sec':'s'}[r['unit']],'avant '+n1(a) if a else '']
        eg('page Records',A,W);eg('erreurs de page',E,[]);b.close()
    return n[0],P
def main():
    a=[int(x) for x in sys.argv[1:] if x.isdigit()];nb=a[0] if a else 24;g=a[1] if len(a)>1 else T.toordinal()*10   # graine du jour : d'autres carnets demain
    with ProcessPoolExecutor(4) as ex:R=list(ex.map(un,range(g,g+nb)))
    P=[p for r in R for p in r[1]]
    for p in P[:25]:print('✗',p)
    print('CHIFFRES : %d carnets au hasard (graine %d), %d comparaisons, %d différence(s)'%(nb,g,sum(r[0] for r in R),len(P)));return 1 if P else 0
if __name__=='__main__':sys.exit(main())
