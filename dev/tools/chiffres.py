#!/usr/bin/env python3
"""Les chiffres de Progrès recalculés à part (v9.3).
Des carnets tirés au hasard (échauffements, EMOM, pyramides, lest, assistance, vieilles séances sans détail, trous de plusieurs
semaines) sont ouverts dans l'appli ; ici, en Python, on refait les calculs d'après les RÈGLES ÉCRITES ci-dessous, sans regarder le
code de l'appli, puis on compare avec ce qui est affiché. Une différence = une erreur d'un côté ou de l'autre, à regarder.
  python3 dev/tools/copie.py python3 dev/tools/chiffres.py [nombre de carnets] [graine]
Règles : un échauffement ne compte nulle part (sauf si la personne n'a noté que ça) ; EMOM et pyramide n'entrent pas dans les
meilleures séries, mais leurs séries et leur volume comptent dans la régularité ; une période de N jours finit aujourd'hui et se
compare aux N jours d'avant ; sans période d'avant : les 3 dernières séances comparées à la première ; mesure d'un exercice :
secondes pour une tenue, charge si au moins la moitié des séances en ont une, sinon répétitions. Les dates aussi (fonction dates).
Pour un autre jour qu'aujourd'hui (nouvel an, changement d'heure, 29 février) : decale.py."""
import sys,os,re,json,math,random,datetime as dt
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
T=dt.date.today();K=lambda d:d.strftime('%Y-%m-%d');J=lambda n:K(T+dt.timedelta(days=n));D=lambda s:dt.date.fromisoformat(s)
EX={'Tractions':'r','Pompes':'r','Dips':'r','Bench press':'kg','Squat':'kg','Curl haltères':'kg','L-sit':'sec','Planche abdos':'sec','Chin-ups':'r','Muscle-up':'r','Montées de jambes':'r','Rowing à la barre':'kg','Dead hang':'sec',
    'Machine pectoraux':'kg','Développé incliné':'kg','Tirage vertical':'kg'}   # les trois derniers : ajoutés à la main, reconnus d'après leur nom (B-090)
PDC={'Tractions','Pompes','Dips','Chin-ups','Muscle-up','Montées de jambes'}   # poids du corps : la charge est un lest (« +10 kg »)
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
    R=random.Random(g);jours=R.choice([9,20,45,100,200,400,800]);nb=max(1,int(jours/7*R.choice([1,2,3.5])));S=[];X=R.sample(sorted(EX),R.randint(3,len(EX)));niv={x:R.uniform(.6,1.4) for x in X};lest={x:R.choice([0,0,.3,.8]) for x in sorted(PDC)}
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
            if len(H)>1 and R.random()<.4:H.append(H.pop(R.randrange(len(H)-1)))   # séance notée après coup : rangée en dernier, avec une date passée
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
HD=lambda r:sorted(r['hist'],key=lambda h:h['d'])
def battus(c,de,a='9'):
    out=[]
    for r in c['recs']:
        m=0
        for i,h in enumerate(HD(r)):
            if i and h['v']>m and de<=h['d']<=a:out.append((h['d'],r['name'],n1(h['v'])+' '+{'reps':'rép.','kg':'kg','sec':'s'}[r['unit']],'avant '+n1(m)))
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
def volmus(c,a,b,carte):
    V={}
    for s in c['sessions']:
        if a<=s['date']<=b:
            for x in s['ex']:
                p=s['perf'].get(x);q=1 if not p else len(travail(p)) if p.get('sets') else p.get('s') or 1
                for m,v in carte[x].items():V[m]=V.get(m,0)+q*(1 if v>=.9 else .5*min(1,v/.5))
    return {m:arr(v*10)/10 for m,v in V.items() if v>0}
def muscles(c,n,carte):
    S=c['sessions'];f0=min(s['date'] for s in S);de=max(J(-n+1),f0) if n else f0;nj=lambda a,b:(D(b)-D(a)).days+1;vol=lambda a,b:volmus(c,a,b,carte)
    A=vol(de,K(T));w=max(1,nj(de,K(T))/7);B=None
    if n and f0<J(-n+1):
        a=max(f0,J(-2*n+1));j=nj(a,J(-n))
        if j>=14:B,wb=vol(a,J(-n)),j/7
    def fl(m):
        if B is None:return ''
        x,y=A[m]/w,B.get(m,0)/wb;return '' if abs(x-y)<1 or abs(x-y)<.2*max(x,y) else '↑ ' if x>y else '↓ '
    return {m:fl(m)+n1(arr(v/w) if v/w>=9.95 else arr(v/w*10)/10) for m,v in A.items()}
# bilan d'une semaine ou d'un mois. Semaines entières, du lundi au dimanche, même à cheval sur deux mois ; pas celles à venir ; celle en cours ne
# compte pour l'objectif que s'il est déjà atteint. Une performance : même mesure que dans Progrès, comparée à la meilleure de toutes celles d'avant
s_=lambda n:'s' if n>1 else ''
def meil(c,a,b):
    """{exercice : (mesure, meilleure de la période, meilleure d'avant)}, dans l'ordre où les exercices apparaissent"""
    o={}
    for x in dict.fromkeys(x for s in c['sessions'] if a<=s['date']<=b for x in s['ex']):
        L=lignes(c,x);C=[l for l in L if a<=l['d']<=b];m=mesure(x,C) if C else '';B=meilleur(m,C) if C else None
        if B:o[x]=(m,B,meilleur(m,[l for l in L if l['d']<a]))
    return o
def bilan(c,a,b,carte):
    S=[s for s in c['sessions'] if a<=s['date']<=b];sem=dt.timedelta(days=7);d=D(a)-dt.timedelta(days=D(a).weekday());W=[]
    while K(d)<=b and d<=T:W.append((sum(K(d)<=s['date']<K(d+sem) for s in c['sessions']),d+sem>T,d));d+=sem
    but=[n for n,cours,_ in W if not cours or n>=c['goal']];h=sum(n>=c['goal'] for n in but);j=len({s['date'] for s in S});dur=sum(s['dur'] for s in S);v=arr(sum(F['vol'](s) for s in S));N={}
    for s in S:
        for x in s['ex']:N[x]=N.get(x,0)+1
    P=[]
    for x,(m,B,A) in meil(c,a,b).items():
        e=ecart(m,A,B)[0] if A else 2;P.append(({1:0,2:1,0:2,-1:3}[e],[x,texte(m,x,B),{2:'Première fois',1:'Progrès (avant : %s)',0:"Égal au meilleur d'avant",-1:"En dessous du meilleur d'avant (%s)"}[e]%(() if e in(0,2) else texte(m,x,A))]))
    o={'k':[str(len(S)),duree(dur) if dur else '–',milliers(v) if v else '–',str(len(battus(c,a,b)))],'w':['%d %d/%d %s'%(n,l.day,l.month,'oui' if n>=c['goal'] else 'sous') for n,_,l in W] if len(W)>1 else [],
       'r':' · '.join(['%d jour%s actif%s'%(j,s_(j),s_(j))]+(['%d semaine%s sur %d avec l\'objectif atteint'%(h,s_(h),len(but))] if len(W)>1 else [])),
       'ex':[[x,'%d fois'%n] for x,n in sorted(N.items(),key=lambda z:-z[1])],'pf':[z for _,z in sorted(P,key=lambda z:z[0])],'pft':[z for _,z in P],'mu':sorted(([m,n1(v)] for m,v in volmus(c,a,b,carte).items()),key=lambda z:-float(z[1].replace(',','.')))}
    return o
def compare(c,p):
    """« Comparer deux périodes » : ce mois et le mois d'avant, cette semaine et celle d'avant, 4 semaines et les 4 d'avant"""
    un=dt.timedelta(days=1);l=T-un*T.weekday();m1=T.replace(day=1);A,B={'4w':((J(-27),J(0)),(J(-55),J(-28))),'w':((K(l),K(l+un*6)),(K(l-un*7),K(l-un))),'m':((K(m1),K((m1+un*31).replace(day=1)-un)),(K((m1-un).replace(day=1)),K(m1-un)))}[p];R=[]
    for a,b in(A,B):
        S=[s for s in c['sessions'] if a<=s['date']<=b];sem=max(1,((min(D(b),T)-D(a)).days+1)/7);R.append([n1(len(S)),n1(len({s['date'] for s in S})),n1(arr(len(S)/sem*10)/10),duree(sum(s['dur'] for s in S)),milliers(sum(F['vol'](s) for s in S)),n1(len(battus(c,a,b)))])
    MA,MB=meil(c,*A),meil(c,*B);return [list(z) for z in zip(*R)],[[x,ecart(m,MB[x][1],V)[1],'A '+texte(m,x,V)+' · B '+texte(m,x,MB[x][1])] for x,(m,V,_) in MA.items() if x in MB and MB[x][0]==m]
# ---------- ce que l'appli affiche
LIRE="""()=>{const t=e=>e?e.textContent:'',q=(s,b)=>[...(b||document).querySelectorAll(s)],m=document.querySelector('#stE [data-evm]');if(m&&/Voir/.test(m.textContent))m.click();
 const E={k:q('#stE [data-evf] b').map(b=>+b.textContent),L:q('#stE [data-fx]').map(b=>[b.dataset.fx,t(b.querySelector('.rw9n small')),t(b.querySelector('.rw9d b')),/ up/.test(b.querySelector('.rw9d').className)?1:/ dn/.test(b.querySelector('.rw9d').className)?-1:0])};
 const R={n:+t(document.querySelector('#stC .st9h b'))||0,L:q('#stC [data-fx]').map(b=>[b.dataset.fx,t(b.querySelector('.rw9n small')),t(b.querySelector('.rw9d b')),t(b.querySelector('.rw9d small'))])},G={};
 for(const k of ['st','dur','vol','n']){document.querySelector('#stR [data-evo="'+k+'"]').click();const c=document.getElementById('stRc');G[k]={b:t(document.querySelector('#stR .st9b b')),em:t(document.querySelector('#stR .st9b em')),but:q('#stR .st9n').map(t).filter(x=>/^Objectif/.test(x))[0]||'',barres:c&&c._g?c._g.P.map(p=>p.v):null}}
 return {E,R,G,M:Object.fromEntries(q('#an7 .mu9l li').map(l=>[l.querySelector('span').textContent,t(l.querySelector('b'))]))}}"""
FICHE="""x=>{exSheet(x);const t=e=>e?e.textContent:'',o={h:t(document.querySelector('#fx9 .fx9h .st9n')),per:(document.querySelector('#fx9 [data-fxp][aria-pressed=true]')||{dataset:{}}).dataset.fxp,ev:{},mm:[...document.querySelectorAll('#fx9 .fx9l')[0]?.querySelectorAll('li')||[]].map(l=>[l.querySelector('span').firstChild.textContent,t(l.querySelector('small')),t(l.querySelector('b'))])};
 const M=[...document.querySelectorAll('#fx9 [data-fxm]')].map(b=>b.dataset.fxm);for(const k of M.length?M:['']){if(k)document.querySelector('#fx9 [data-fxm="'+k+'"]').click();o.ev[k]=[t(document.querySelector('#fx9 .fx9d b')),t(document.querySelector('#fx9 .fx9d span')),!!document.querySelector('#fx9 .gr9 svg')]}return o}"""
BILAN="""([k,d])=>{bilSheet(k,d);const t=e=>e.textContent,q=s=>[...document.querySelectorAll('#gbox '+s)].map(t),l=n=>{const h=[...document.querySelectorAll('#gbox .bil8b h5')].find(h=>t(h)===n);const o=[];for(let e=h&&h.nextElementSibling;e&&e.tagName!=='H5';e=e.nextElementSibling)o.push(...e.querySelectorAll('li'));return o.map(li=>[...li.querySelectorAll('span,b,small')].map(t))};
 return {k:q('.bil8k b'),r:q('.bil8p')[0]||'',w:(b=>b&&b._g?b._g.P.map(p=>p.v+' '+p.l+(p.hi===false?' sous':' oui')):[])(document.getElementById('bilW')),ex:l('Exercices'),pf:l('Performances'),mu:l('Groupes musculaires')}}"""
COMPARE="""p=>{cmpSheet(p);const t=e=>e.textContent;return [[...document.querySelectorAll('#gbox .cmp8t tbody tr')].slice(0,6).map(r=>[...r.querySelectorAll('td')].slice(0,2).map(t)),[...document.querySelectorAll('#gbox .bil8l li')].map(li=>[...li.children].map(t))]}"""
# les deux PDF (bilan, rapport du coach) : chaque texte écrit, avec sa police, sa taille et sa place
PDF="""async k=>{const B=k==='ses'?seancesPdf():k==='coach'?coachPdf(coachRange(),{ses:true,mz:true,rc:true,no:true}):bilPdfDoc(bilRange(k[0],k[1])),u=new Uint8Array(await B.arrayBuffer());let t='';for(const c of u)t+=String.fromCharCode(c);
 return [...t.matchAll(/BT \\/(F\\d) ([\\d.]+) Tf [\\d. ]+ rg ([\\d.-]+) ([\\d.-]+) Td \\(((?:\\\\.|[^\\\\)])*)\\) Tj ET/g)].map(m=>[m[1],+m[2],+m[3],+m[4],m[5].replace(/\\\\(.)/g,'$1')])}"""
def pdf(L):
    """({titre de section: [[libellé, valeur, détail]]}, chiffres clés du haut, défauts de mise en page)"""
    R={};sec='';cle=[];ko=[]
    for f,z,x,y,s in L:
        if re.search(r'undefined|NaN|\[object|null',s):ko.append(s[:60])
        if y<40 and y!=22:ko.append('sous la marge du bas : '+s[:40])
        if x<39:ko.append('hors de la page à gauche : '+s[:40])
        if len(s)*z*.2>535:ko.append('trop long pour la page : '+s[:40])
        if y==22:continue
        if f=='F2' and z==13:sec=s;R[sec]=[]
        elif f=='F2' and z==18:cle.append(s)
        elif not sec:continue
        elif z==10.5 and f=='F1':R[sec].append([s,'',''])
        elif z==10.5 and R[sec]:R[sec][-1][1]=s
        elif z==8.5 and R[sec]:R[sec][-1][2]=(R[sec][-1][2]+' '+s).strip()
    return R,cle,ko
def enpdf(s):
    for a,b in(('−','-'),('–','-'),('’',"'"),('œ','oe')):s=s.replace(a,b)
    return s.replace('\u202f',' ').replace('\xa0',' ')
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
                    h=max(HD(rc),key=lambda h:h['v'])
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
            for h in HD(r):
                if h['v']>m:a,m,d=m,h['v'],h['d']
            W[r['name']]=[jour(d),n1(m)+' '+{'reps':'rép.','kg':'kg','sec':'s'}[r['unit']],'avant '+n1(a) if a else '']
        eg('page Records',A,W)
        # le nombre de records battus est le même partout : carte du mois, récap de la semaine, bilan sur une période, accueil
        H=[h['d'] for r in c['recs'] for h in r['hist']];rr=random.Random(g+7)
        for d in [rr.choice(H) for _ in range(4)] if H else []:
            l=D(d)-dt.timedelta(days=D(d).weekday());m=d[:7];z=[m,K(l),d,K(T)]
            eg('records battus, mois %s, semaine du %s, depuis le %s'%(m,K(l),d),q.evaluate("([m,w,a,b])=>[bilanData(m).recs,weekData(w).recs,bilData(a,b).recs.length]",z),[len(battus(c,m+'-01',m+'-31')),len(battus(c,K(l),K(l+dt.timedelta(days=6)))),len(battus(c,d,K(T)))])
        if H:
            w=q.evaluate("(()=>{const d=document.createElement('div');d.innerHTML=w72('prog');return [d.querySelector('.w72v').textContent,d.querySelector('small span').textContent]})()")
            eg('accueil, dernier record',propre(w[1]),next((W[x][1] for x in W if x==w[0]),'?'))
        # bilans (semaine et mois) et comparaison de deux périodes
        DS=[z['date'] for z in c['sessions']];net=lambda o:[net(z) for z in o] if isinstance(o,list) else propre(o)
        for d in [rr.choice(DS) for _ in range(5)]:   # carte du mois et récap de la semaine (images à partager, bilan qui s'ouvre le 1er du mois)
            l=D(d)-dt.timedelta(days=D(d).weekday());M=[s for s in c['sessions'] if s['date'][:7]==d[:7]];W=[s for s in c['sessions'] if K(l)<=s['date']<=K(l+dt.timedelta(days=6))];nx={};ns={}
            for s in M:
                ns[D(s['date']).isocalendar()[1]]=ns.get(D(s['date']).isocalendar()[1],0)+1
                for x in s['ex']:nx[x]=nx.get(x,0)+1
            som=lambda S,m:arr(sum(F[m](s) for s in S))
            eg('carte du mois %s et semaine du %s'%(d[:7],K(l)),q.evaluate("([m,w])=>{const M=bilanData(m),W=weekData(w);return [M.n,M.dur,M.days,Math.round(M.vol),M.exN,M.bw,W.n,W.dur,Math.round(W.vol)]}",[d[:7],K(l)]),
                [len(M),som(M,'dur'),len({s['date'] for s in M}),som(M,'vol'),max(nx.values()),max(ns.values()),len(W),som(W,'dur'),som(W,'vol')])
        for k,d in [('m',K(T)),('w',K(T))]+[(k,rr.choice(DS)) for k in 'mmww']:
            z=D(d);a,f=(z.replace(day=1),(z.replace(day=1)+dt.timedelta(days=31)).replace(day=1)-dt.timedelta(days=1)) if k=='m' else (z-dt.timedelta(days=z.weekday()),z+dt.timedelta(days=6-z.weekday()))
            v=q.evaluate(BILAN,[k,d]);w=bilan(c,K(a),K(f),carte)
            if w['k'][0]=='0':continue   # « Rien de noté sur cette période »
            for y,nom in(('k','chiffres clés'),('r','régularité'),('w','séances par semaine'),('ex','exercices'),('pf','performances')):eg('bilan du %s au %s, %s'%(K(a),K(f),nom),net(v[y]),net(w[y]))
            eg('bilan du %s au %s, muscles'%(K(a),K(f)),sorted(net(v['mu'])),sorted(net(w['mu'])));eg('bilan du %s au %s, ordre des muscles'%(K(a),K(f)),[x[1] for x in net(v['mu'])],[x[1] for x in net(w['mu'])])
        for k in(['m',K(T)],['m',rr.choice(DS)],'coach'):   # les PDF disent la même chose que l'écran, et rien n'y déborde
            a,f=(J(-27),J(0)) if k=='coach' else (K(D(k[1]).replace(day=1)),K((D(k[1]).replace(day=1)+dt.timedelta(days=31)).replace(day=1)-dt.timedelta(days=1)))
            R,cle,ko=pdf(q.evaluate(PDF,k));W=bilan(c,a,f,carte);nom='PDF '+('du coach' if k=='coach' else 'du mois '+k[1][:7]);eg(nom+', mise en page',ko,[]);eg(nom+', performances',sorted(R.get('Performances',[])),sorted([enpdf(y) for y in x] for x in W['pft']))
            hauts=[enpdf(x) for x in W['k']];vus=cle if cle else [dict((x[0],x[1]) for x in R['Résumé']).get(x,'-') for x in('Séances','Temps total','Volume')];eg(nom+', chiffres clés',vus,hauts[:len(vus)])
        for k in('m','w','4w'):v=q.evaluate(COMPARE,k);w=compare(c,k);eg('comparer deux périodes (%s), tableau'%k,net(v[0]),net(w[0]));eg('comparer deux périodes (%s), performances'%k,net(v[1]),net(w[1]))
        L=q.evaluate(PDF,'ses');SS=sorted(c['sessions'],key=lambda s:s['date'],reverse=True);eg('PDF des séances, mise en page',pdf(L)[2],[]);eg('PDF des séances, nombre',sum(z==10.5 for _,z,_,_,_ in L),len(SS))
        eg('PDF des séances, volumes',sorted(s[9:] for _,z,_,_,s in L if z==9.5 and s.startswith('Volume : ')),sorted(enpdf(milliers(v)) for v in(arr(F['vol'](s)) for s in SS) if v))
        for lg in range(3,9):   # longues notes : un détail trop long continue sur la page suivante au lieu de passer sur le bas de page
            eg('PDF du coach, longues notes, mise en page',pdf(q.evaluate("async n=>{__t9.S.sessions.slice(-12).forEach((s,i)=>{s.note='Une note assez longue pour prendre plusieurs lignes dans le rapport, '.repeat(n+i%3)});return await("+PDF+")('coach')}",lg))[2],[])
        eg('erreurs de page',E,[]);b.close()
    return n[0],P
DATES="""([rel,sem,ref,mots])=>{const q=s=>[...document.querySelectorAll('#grid '+s)],o={rel:rel.map(relDay),sem:sem.map(d0=>plWeekOf({d0})),prec:prevMk(),suite:wStreak(),defi:chalSugg().map(d=>[d.k,d.t]),mois:[],semaines:[],
  bil:ref.map(k=>['w','m'].map(z=>[-1,0,1].map(n=>{const R=bilShift(bilRange(z,k),n);return R.from+' '+R.to})))};
 const lire=l=>{l.push([document.getElementById('month').firstChild.textContent,q('[data-k]').map(b=>b.dataset.k),q('.wn').map(b=>+b.textContent),q('.today').map(b=>b.dataset.k)]);calStep(1)};
 for(let i=0;i<15;i++)calStep(-1);for(let i=0;i<30;i++)lire(o.mois);for(let i=0;i<15;i++)calStep(-1);
 __t9.S.calMode='w';for(let i=0;i<40;i++)calStep(-1);for(let i=0;i<80;i++)lire(o.semaines);
 o.cherche=mots.map(m=>{const d=fdDate(m);return d&&(d.d||d.m)});return o}"""
def dates():
    """les dates, refaites à part : semaine d'un programme, bilans, mois et numéros de semaine du calendrier, semaines d'affilée, défi du mois.
    Règle du défi : 2 séances de plus que le mois dernier, ou que le rythme de ce mois-ci à partir du 7, sans dépasser le nombre de jours du
    mois ; jamais moins de 8, ni moins que ce qui est déjà fait + 2. Un exercice : 15 % de plus que le mois dernier, 10 % de plus que le
    rythme de ce mois-ci à partir du 7, 20 % de plus que ce qui est déjà fait ; arrondi à la dizaine du dessus"""
    from playwright.sync_api import sync_playwright
    P=[];n=[0];R=random.Random(T.toordinal());sem=dt.timedelta(weeks=1);un=dt.timedelta(days=1);lun=lambda d:d-un*d.weekday()
    def eg(ou,vu,att):
        n[0]+=1
        if vu!=att:P.append('dates, %s : affiché %r, attendu %r'%(ou,vu,att))
    def mois(d,k=0):m=d.year*12+d.month-1+k;return dt.date(m//12,m%12+1,1)
    fin=lambda d:mois(d,1)-un;J1=lambda i:lun(T)-sem*i+un*(R.randint(0,6) if i else T.weekday())
    c=dict(v=11,onb=True,name='A',goal=3,upd=1,fav=['Tractions'],th='hiver',splash='off',bilanSeen=K(mois(T)-un)[:7],musSeen=2,lastSeen=int(dt.datetime.now().timestamp()*1000),recs=[],
      sessions=[{'id':'c%d'%i,'date':K(J1(i)),'place':'street','types':[],'ex':['Tractions'],'perf':{'Tractions':{'s':5,'r':12,'kg':0}}} for i in range(75)])
    # la recherche : un mois ou un jour tapé sans année = la dernière fois où il y a une séance à cette date, sinon la plus récente (un jour : jusqu'à 31 jours devant)
    EN=['January','February','March','April','May','June','July','August','September','October','November','December'];DS=[z['date'] for z in c['sessions']];Q=[]
    def an(k):
        C=[]
        for y in range(T.year+1,T.year-11,-1):
            try:d=dt.date.fromisoformat('%d-%s'%(y,k if len(k)>2 else k+'-01'))
            except ValueError:continue
            if d<=(T+un*31 if len(k)>2 else mois(T)):C.append(K(d)[:10 if len(k)>2 else 7])
        return next((x for x in C if any(s.startswith(x) for s in DS)),C[0])
    for i in range(12):
        k='%02d'%(i+1);Q+=[(MOIS[i],an(k)),(EN[i],an(k)),(MOIS[i].upper()+' 2025','2025-'+k)]
    for z in [T,T+un*20,T+un*40,T-un*40]+[D(R.choice(DS)) for _ in range(20)]+[T-un*R.randint(1,360) for _ in range(12)]:
        k=K(z)[5:];Q+=[('%d %s'%(z.day,MOIS[z.month-1]),an(k)),('%d %s'%(z.day,EN[z.month-1][:3 if z.month not in(6,7) else 4]),an(k)),(z.strftime('%d/%m'),an(k)),(z.strftime('%d/%m/%Y'),K(z)),(z.strftime('%d.%m.%y'),K(z)),(K(z),K(z))]
    Q+=[('31/02',None),('30 février 2026',None),('45/13',None),('2026-13-01',None),('tractions',None),('ma',None)]
    F=lambda m:[z for z in c['sessions'] if z['date'][:7]==m];ici,av=len(F(K(T)[:7])),len(F(K(mois(T)-un)[:7]));nj=fin(T).day;ry=ici*nj/T.day if T.day>=7 else 0
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');q=b.new_context(viewport={'width':390,'height':844},service_workers='block',locale='fr-FR').new_page();E=[];q.on('pageerror',lambda e:E.append(str(e)[:200]))
        q.add_init_script("localStorage.setItem('carnet-info','1');localStorage.setItem('carnet-inst','1');localStorage.setItem('carnet-bkn',String(Date.now()));localStorage.setItem('carnet-seances',%s);window.__noSum9=1"%json.dumps(json.dumps(c)))
        q.goto(os.environ.get('CARNET','http://localhost:8768/')+'#calendrier');q.wait_for_function("()=>window.CARNET_OK");L=list(range(-3,430));B=[T+un*R.randint(-800,400) for _ in range(40)]
        o=q.evaluate(DATES,[[J(-i) for i in range(7)],[J(-i) for i in L],[K(d) for d in B],[a for a,_ in Q]]);b.close()
    eg('jours passés',o['rel'],['aujourd\'hui','hier']+['il y a %d jours'%i for i in range(2,7)])
    for i,v in zip(L,o['sem']):eg('semaine du programme commencé le '+J(-i),v,i//7+1 if i>=0 else 0)
    for d,(w,m) in zip(B,o['bil']):eg('semaines autour du '+K(d),w,[K(lun(d)+sem*k)+' '+K(lun(d)+sem*k+un*6) for k in(-1,0,1)]);eg('mois autour du '+K(d),m,[K(mois(d,k))+' '+K(fin(mois(d,k))) for k in(-1,0,1)])
    eg('mois précédent',o['prec'],K(mois(T)-un)[:7]);eg('semaines d\'affilée',o['suite'],75)
    eg('défi du mois (séances)',dict(o['defi']).get('n'),max(8,ici+2,min(nj,max(av,math.ceil(ry))+2)));eg('défi du mois (tractions)',o['defi'][0],['ex',math.ceil(max(av*60*1.15,ry*60*1.1,ici*60*1.2)/10)*10])
    for i,(t,D1,W,auj) in enumerate(o['mois']):
        m=mois(T,i-15);C=[lun(m)+un*k for k in range(42)];C=C[:35]+[d for d in C[35:] if d.month==m.month];ou='calendrier, '+K(m)[:7]
        eg(ou+', titre',t,'%s %d'%(MOIS[m.month-1],m.year));eg(ou+', jours',D1,[K(d) for d in C]);eg(ou+', numéros de semaine',W,[d.isocalendar()[1] for d in C[::7]]);eg(ou+', aujourd\'hui',auj,[K(T)] if T in C else [])
    for i,(t,D1,_,auj) in enumerate(o['semaines']):
        m=lun(T)+sem*(i-40);eg('calendrier, semaine du '+K(m),[t,D1,auj],['Semaine %d'%m.isocalendar()[1],[K(m+un*k) for k in range(7)],[K(T)] if lun(T)==m else []])
    for (m,att),v in zip(Q,o['cherche']):eg('recherche « %s »'%m,v,att)
    eg('erreurs de page',E,[]);return n[0],P
def main():
    a=[int(x) for x in sys.argv[1:] if x.isdigit()];nb=a[0] if a else 24;g=a[1] if len(a)>1 else T.toordinal()*10   # graine du jour : d'autres carnets demain
    with ProcessPoolExecutor(4) as ex:f=ex.submit(dates);R=list(ex.map(un,range(g,g+nb)));R.insert(0,f.result())
    P=[p for r in R for p in r[1]]
    V={}   # un exemple par sorte de différence
    for p in P:V.setdefault(re.sub(r'« [^»]*»|\d+|street|garage|salle|'+'|'.join(map(re.escape,EX)),'#',p.split(' : ')[0]),[]).append(p)
    for L in list(V.values())[:25]:print('✗',L[0]+(' (et %d de la même sorte)'%(len(L)-1) if len(L)>1 else ''))
    print('CHIFFRES : %d carnets au hasard (graine %d), %d comparaisons, %d différence(s)'%(nb,g,sum(r[0] for r in R),len(P)));return 1 if P else 0
if __name__=='__main__':sys.exit(main())
