#!/usr/bin/env python3
"""Données abîmées au hasard (v9.3) : prend un jeu de données réaliste, casse 1 à 4 valeurs (vide, texte, négatif, énorme, absent,
liste à la place d'un objet, code HTML…), puis ouvre toutes les pages. Aucune ne doit planter ni exécuter de code.
  python3 dev/tools/hasard.py [nombre par processus=120] [processus=4] [graine=1]
Le hasard est fixe : même graine = mêmes essais. Affiche chaque erreur une fois, avec la valeur qui l'a provoquée."""
import sys,os,json,random,copy,time
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
U=os.environ.get('CARNET','http://127.0.0.1:8768/')+'index.html';EXE='/opt/pw-browsers/chromium'
PAGES='accueil calendrier programmes nutrition complements carnet mesures stats records skills outils preparation ressources tutos reglages reglages-data reglages-look'.split()
XSS='\'"><img src=x onerror="window.PIEGE=1">'
VAL=[None,'','abc',-1,0,1e9,1.5,True,[],{},[None],XSS,'2026-13-45','__DEL__']
def chemins(o,p=(),out=None):
    out=[] if out is None else out
    if p:out.append(p)
    if isinstance(o,dict):
        for k in o:chemins(o[k],p+(k,),out)
    elif isinstance(o,list):
        for i in range(len(o)):chemins(o[i],p+(i,),out)
    return out
def casse(d,P,R):
    d=copy.deepcopy(d);quoi=[]
    for _ in range(R.randint(1,4)):
        top=R.choice(sorted({str(p[0]) for p in P}));C=[p for p in P if str(p[0])==top];p=R.choice(C);v=R.choice(VAL);o=d
        try:
            for k in p[:-1]:o=o[k]
            if v=='__DEL__':
                if isinstance(o,dict):o.pop(p[-1],None)
                else:del o[p[-1]]
            else:o[p[-1]]=copy.deepcopy(v)
            quoi.append('/'.join(map(str,p))+' = '+('absent' if v=='__DEL__' else json.dumps(v)[:24]))
        except Exception:pass
    return d,quoi
JS="""([L,P])=>{const E=[];window.CARNET_ERR=[];
 for(let i=0;i<L.length;i++){window.CARNET_ERR.length=0;const vu=(ou,e)=>E.push([i,ou,String(e&&(e.stack||e)||e).split('\\n').slice(0,3).join(' | ').replace(/https?:[^\\s)]*\\//g,'').slice(0,260)]);
  try{load(JSON.parse(L[i]),1)}catch(e){vu('chargement',e);continue}
  for(const h of P){history.replaceState(null,'','#'+h);window.CARNET_ERR.length=0;try{route()}catch(e){vu(h,e)}if(document.querySelector('img[src="x"]'))vu(h,'texte des données inséré comme du code');for(const m of window.CARNET_ERR)vu(h,m)}
  try{__t9.openForm()}catch(e){vu('nouvelle séance',e)}try{const s=__t9.S.sessions[__t9.S.sessions.length-1];if(s)__t9.openForm(s)}catch(e){vu('modifier la séance',e)}
  document.querySelector('#sheet').classList.remove('open');__t9.form=null;
  try{packData();JSON.stringify(packData())}catch(e){vu('enregistrement',e)}}
 return E}"""
def lot(a):
    n,seed=a;from playwright.sync_api import sync_playwright;import jeux
    R=random.Random(seed);d=jeux.donnees('moyen');d['sessions']=d['sessions'][-24:];P=chemins(d);T=[];Q=[]
    for _ in range(n):
        m,q=casse(d,P,R);T.append(json.dumps(m));Q.append(q)
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE);c=b.new_context(viewport={'width':390,'height':844},service_workers='block',locale='fr-FR')
        c.add_init_script("localStorage.setItem('carnet-seances',%s);['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'1'));localStorage.setItem('carnet-bkn',String(Date.now()));window.__noSum9=1"%json.dumps(json.dumps(d)))
        g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U);g.wait_for_timeout(900)
        for i in range(0,n,10):
            for k,ou,m in g.evaluate(JS,[T[i:i+10],PAGES]):out.append((ou,m,Q[i+k]))
            if g.evaluate("window.PIEGE"):out.append(('sécurité','du code contenu dans les données a été exécuté',Q[i:i+10]));break
        g.wait_for_timeout(400)
        if g.evaluate("window.PIEGE"):out.append(('sécurité','du code contenu dans les données a été exécuté',['dernier lot']))
        for e in er:out.append(('après coup',e[:260],[]))
        b.close()
    return n,out
if __name__=='__main__':
    A=[int(x) for x in sys.argv[1:4]];n,k,s=(A+[120,4,1][len(A):]);t=time.time()
    with Pool(k) as p:RES=p.map(lot,[(n,s*100+i) for i in range(k)])
    vus={}
    for _,o in RES:
        for ou,m,q in o:vus.setdefault((m.split(' | ')[0]+' | '+(m.split(' | ')[1] if ' | ' in m else '')),[0,ou,m,q])[0]+=1
    for c,(x,ou,m,q) in sorted(vus.items(),key=lambda z:-z[1][0]):print(' ÉCHEC ×%d'%x,'·',ou,'·',m[:230],'· données :',q)
    print('HASARD : %d jeux abîmés × %d pages, %d erreur(s) différente(s), %d s'%(sum(r[0] for r in RES),len(PAGES)+2,len(vus),time.time()-t));sys.exit(1 if vus else 0)
