# Lance t16.py en N parties simultanées (mêmes tests, plus rapide) : cd dev && python3 t16_par.py [N] [étape]
# Avec une étape (ex. R4), seuls les blocs qui la contiennent sont lancés.
# Chaque partie garde toutes les définitions et données, et n'exécute que ses blocs (un bloc = de mk(...) à ctx.close()).
import ast,re,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));N=int(sys.argv[1]) if len(sys.argv)>1 else 4
SRC=open(H+'/t16.py',encoding='utf-8').read();TR=ast.parse(SRC);W=next(n for n in TR.body if isinstance(n,ast.With));seg=lambda n:ast.unparse(n)
blocs=[[]]
for n in W.body[1:]:
    blocs[-1].append(n)
    if seg(n)=='ctx.close()':blocs.append([])
fin=[n for n in blocs[-1] if seg(n)=='b.close()'];blocs[-1]=[n for n in blocs[-1] if seg(n)!='b.close()'];blocs=[x for x in blocs if x]
# noms qui touchent la page (pg, ctx…) : une définition est gardée partout, son exécution seulement dans la partie du bloc
sale={'pg','ctx','step','ok','mk','mku'};NOM=lambda n:{x.id for x in ast.walk(n) if isinstance(x,ast.Name)};DEF=set()
for x in blocs:
    for n in x:
        d=isinstance(n,ast.FunctionDef);lam=isinstance(n,ast.Assign) and isinstance(n.value,ast.Lambda)
        if d or lam:
            DEF.add(id(n));nm=[n.name] if d else [t.id for t in n.targets if isinstance(t,ast.Name)]
            if NOM(n)&sale:sale|=set(nm)
        elif NOM(n)&sale:
            if isinstance(n,ast.Assign):sale|={t.id for q in n.targets for t in ast.walk(q) if isinstance(t,ast.Name)}-{'d','S','s'}
SALE=frozenset(sale)
agit=lambda n:id(n) not in DEF and not isinstance(n,(ast.Import,ast.ImportFrom)) and bool(NOM(n)&SALE)
if len(sys.argv)>2:
    seul={i for i,x in enumerate(blocs) if any("step('%s',"%sys.argv[2] in seg(n) for n in x)}
    if not seul:sys.exit('étape inconnue : '+sys.argv[2])
    N=1
else:seul=None
poids=[len(''.join(seg(n) for n in x)) for x in blocs];part=[0]*len(blocs);tot=[0]*N
for i in sorted(range(len(blocs)),key=lambda i:-poids[i]):
    if seul is not None:part[i]=0 if i in seul else -1;continue
    k=tot.index(min(tot));part[i]=k;tot[k]+=poids[i]
def run(k):
    corps=[W.body[0]]+[n for i,x in enumerate(blocs) for n in x if part[i]==k or not agit(n)]+fin
    m=ast.Module(body=[ast.With(items=W.items,body=corps) if n is W else n for n in TR.body],type_ignores=[]);f=H+'/.t16_%d_p%d.py'%(os.getpid(),k)
    open(f,'w',encoding='utf-8').write(ast.unparse(ast.fix_missing_locations(m)))
    try:return subprocess.run([sys.executable,f],cwd=H,capture_output=True,text=True)
    finally:os.remove(f)
import builtins
for k in range(N):
    vus=set(dir(builtins))|{'p','__file__'}
    for n in TR.body+[W.body[0]]+[n for i,x in enumerate(blocs) for n in x if part[i]==k or not agit(n)]:
        if n is W:continue
        noms={x.id for x in ast.walk(n) if isinstance(x,ast.Name) and isinstance(x.ctx,ast.Store)}|{a.asname or a.name for x in ast.walk(n) if isinstance(x,(ast.Import,ast.ImportFrom)) for a in x.names}|{x.name for x in ast.walk(n) if isinstance(x,(ast.FunctionDef,ast.ExceptHandler)) and x.name}
        if id(n) not in DEF and not isinstance(n,ast.FunctionDef) and not(isinstance(n,ast.Assign) and isinstance(n.value,ast.Lambda)):
            m={x.id for x in ast.walk(n) if isinstance(x,ast.Name) and isinstance(x.ctx,ast.Load)}-vus-noms-{x.arg for x in ast.walk(n) if isinstance(x,ast.arg)}
            if m:sys.exit('Découpage impossible : '+str(m)+' manque (partie %d) : '%k+seg(n)[:120])
        vus|=noms
with ThreadPoolExecutor(N) as ex:R=list(ex.map(run,range(N)))
a=b=mort=0;err=[]
for k,r in enumerate(R):
    m=re.search(r'^TOTAL (\d+) / (\d+)$',r.stdout,re.M);e=re.search(r'^ERRORS (.*)$',r.stdout,re.M)
    if not m:print('PARTIE',k,'arrêtée :',r.stderr[-600:]);mort+=1;continue
    a+=int(m[1]);b+=int(m[2]);err+=[e[1]] if e and e[1]!='[]' else [];[print(l) for l in r.stdout.splitlines() if l.startswith('FAIL')]
print('TOTAL',a,'/',b,'·',len(blocs),'blocs en',N,'parties');print('ERRORS',err);sys.exit(1 if a!=b or err or mort else 0)
