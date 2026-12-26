"""Jeux de données réalistes pour les tests et le contrôle qualité, toujours calés sur aujourd'hui (le hasard est fixe : même
jeu à chaque lancement). donnees('vide' | 'peu' | 'moyen' | 'gros' | 'enorme') renvoie le contenu de la clé « carnet-seances ».
  peu : 2 semaines · moyen : 6 mois, avec tous les modules remplis · gros : 3 ans (environ 500 séances) · enorme : 10 ans (environ 1 600)"""
import json,random,datetime as dt
k=lambda d:d.strftime('%Y-%m-%d')
BASE={'Tractions':('r',8,.16),'Dips':('r',10,.2),'Pompes':('r',18,.25),'Bench press':('kg',50,.7),'Squat':('kg',60,1.0),'Rowing haltère':('kg',20,.25),'Développé militaire':('kg',30,.3),'Curl haltères':('kg',10,.12),'Soulevé de terre':('kg',70,1.1),'Planche (gainage)':('sec',40,.9)}
SEANCES=[(['Tractions','Dips','Pompes','Planche (gainage)'],'street',['force']),(['Bench press','Rowing haltère','Développé militaire','Curl haltères'],'salle',['force']),(['Squat','Soulevé de terre','Tractions'],'salle',['force']),(['Tractions','Pompes','Dips'],'garage',['emom'])]
SEM={'vide':0,'peu':2,'moyen':26,'gros':160,'enorme':520}
def seances(weeks,per=3.2,seed=7,today=None):
    R=random.Random(seed);T=today or dt.date.today();S=[];d=T-dt.timedelta(days=weeks*7);d0=d;i=0
    pente=26/max(26,weeks)
    while weeks and d<=T:
        w=(d-d0).days/7*pente
        repos=R.random()<.06
        if R.random()<per/7 and not repos:
            ex,pl,ty=SEANCES[i%len(SEANCES)];i+=1;perf={}
            for x in ex:
                u,b,g=BASE[x];lvl=b+g*w*(.9 if (d-d0).days/7<weeks*.7 else .75)+R.gauss(0,b*.035);ns=R.choice([3,3,4]);sets=[]
                for q in range(ns):
                    if u=='r':sets.append({'r':max(1,round(lvl-q*R.choice([0,1,1,2]))),'kg':0})
                    elif u=='kg':sets.append({'r':R.choice([10,8,8,6])-(1 if q==ns-1 and R.random()<.4 else 0),'kg':round(lvl/2.5)*2.5})
                    else:sets.append({'sec':max(10,round(lvl-q*4)),'r':0,'kg':0})
                p={'s':ns,'r':max(z.get('r',0) for z in sets),'kg':max(z.get('kg',0) for z in sets),'sets':sets}
                if u=='sec':p['sec']=max(z['sec'] for z in sets)
                perf[x]=p
            S.append({'id':'v'+k(d).replace('-','')+pl,'date':k(d),'place':pl,'types':ty,'ex':ex,'dur':R.choice([45,50,60,60,70,75]),'tod':R.choice(['matin','midi','soir','soir']),'perf':perf,'feel':R.choice([1,2,2,3])})
        d+=dt.timedelta(days=1)
    return S
def donnees(jeu='moyen',today=None,**kw):
    T=today or dt.date.today();weeks=SEM[jeu];R=random.Random(11);S=seances(weeks,today=T);J=lambda n:k(T+dt.timedelta(days=n));ms=int(dt.datetime.now().timestamp()*1000)
    recs=[]
    for x,(u,b,g) in BASE.items():
        best=0;h=[]
        for s in S:
            p=s['perf'].get(x);v=0 if not p else p.get('kg') if u=='kg' else p.get('sec') if u=='sec' else p.get('r')
            if v and v>best:best=v;h.append({'d':s['date'],'v':v})
        if h:recs.append({'name':x,'unit':{'r':'reps','kg':'kg','sec':'sec'}[u],'hist':h})
    d=dict(v=5,sessions=S,rest=[],comps=[],decoys=[],recs=recs,demo=False,upd=1,name='Diego',onb=True,goal=3,skills={},fav=['Tractions','Bench press'],th='hiver',musSeen=2,
      bilanSeen=k(T.replace(day=1)-dt.timedelta(days=1))[:7],lastSeen=ms,bw=[],tests={},goals=[])
    if weeks:
        d['bw']=[{'d':J(-7*j),'v':round(74+R.gauss(0,.4)+j*.06,1)} for j in range(min(weeks,60),-1,-1)]
        y,m=T.year,T.month
        for j in range(min(12,max(1,weeks//4)),-1,-1):
            yy,mm=y,m-j
            while mm<1:mm+=12;yy-=1
            d['tests']['%d-%02d'%(yy,mm)]={'Tractions':13-j//2,'Pompes':38-j*2,'Dips':22-j}
        d['rest']=[J(-2)] if J(-2) not in [s['date'] for s in S] else []
    if weeks>=26: # tous les modules facultatifs remplis
        EX=lambda x,s,r,kg=0:{'x':x,'s':s,'r':str(r),'kg':kg,'sec':0,'rest':90,'no':''}
        d['plan']={'progs':[{'id':'p1','n':'Street et salle','ds':'Trois séances par semaine','d0':J(-21),'wk':8,'act':True,'arch':False,'u':ms,'ts':[{'id':'t1','n':'Tirage','dow':[1],'pl':'street','no':'Sans élan','ex':[EX('Tractions',4,'8-12'),EX('Rowing haltère',3,10,22.5)]},{'id':'t2','n':'Poussée','dow':[3],'pl':'salle','no':'','ex':[EX('Bench press',4,8,60),EX('Dips',3,'max')]},{'id':'t3','n':'Jambes','dow':[5],'pl':'salle','no':'','ex':[EX('Squat',4,8,80)]}]}],'it':[]}
        d['meas']={'taille':[{'d':J(-60),'v':84},{'d':J(-30),'v':83.2},{'d':J(-2),'v':82.5}],'brasG':[{'d':J(-60),'v':35},{'d':J(-2),'v':36}],'brasD':[{'d':J(-60),'v':35.5},{'d':J(-2),'v':36.4}],'haut':[{'d':J(-60),'v':1.78}]}
        d['nut']={'kG':2400,'pG':140,'days':{J(-i):{'b':[{'f':'q','n':'Skyr','q':'200 g','g':100,'v':[126,22,0,0,0],'t':ms}],'l':[{'f':'q','n':'Poulet et riz','q':'1 assiette','g':100,'v':[650,48,0,0,0],'t':ms}],'d':[{'f':'q','n':'Pâtes bolognaise','q':'1 assiette','g':100,'v':[890,42,0,0,0],'t':ms}],'s':[],'w':0} for i in range(0,9)},'pins':[{'n':'Skyr','q':'200 g','k':126,'p':22}],'fav':[],'my':[],'meals':[]}
        d['carnet']=[{'id':'n1','c':'train','t':'Mes repères','b':'Coudes serrés, épaules basses.','pin':True,'d':ms-864e5*9,'u':ms-864e5*3},{'id':'n2','c':'misc','t':'Idées','b':'Tester le muscle-up au printemps','pin':False,'d':ms-864e5*5,'u':ms-864e5*5}]
        d['notes']={'Tractions':'Prise largeur d’épaules'}
        d['supp']={'list':[{'id':'s1','n':'Magnésium','b':'','q':1,'u':'gélule','tk':[{'m':'s','t':''}],'r':'indif','rn':'','mode':'cont','d0':J(-40),'d1':'','cy':[],'pw':[],'pd':[],'sus':[],'dz':[],'no':'','pr':'','c':'','far':[],'farH':0,'hist':[]}],'log':{}}
        d['recov']={J(-i):{'sq':3+i%3,'sh':7+(i%3)*.5,'en':3,'fa':2+i%2,'so':2,'mo':4,'st':2,'rc':3,'mu':[],'u':ms} for i in range(1,24,2)}
        d['goals']=[{'ex':'Tractions','target':20,'unit':'reps'},{'ex':'Bench press','target':90,'unit':'kg'}]
        d['chals']=[{'id':'c1','n':'100 tractions','d':'','k':'tot','x':'Tractions','tgt':100,'cur':0,'d0':J(-20),'d1':J(20),'st':'on','u':ms}]
        S[-1]['wod']={'k':'emom','n':'','min':10,'rd':10,'rpm':6,'tot':60}
        if len(S)>4:S[-5]['wod']={'k':'emom','n':'','min':10,'rd':10,'rpm':5,'tot':50}
    d.update(kw);return d
if __name__=='__main__':
    for n in SEM:x=donnees(n);print('%-7s %5d séances %8d octets'%(n,len(x['sessions']),len(json.dumps(x))))
