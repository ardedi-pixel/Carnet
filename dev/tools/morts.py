#!/usr/bin/env python3
# Restes d'anciennes versions, invisibles pour ESLint (v9.3) : un bouton que plus rien n'écoute, une écoute dont le bouton n'existe plus,
# un identifiant cherché mais jamais créé, une icône jamais montrée.   python3 dev/tools/morts.py   -> « total 0 »
import re,os,glob
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'src','')
lis=lambda f:open(f,encoding='utf-8').read()
F=[R+x for x in('app.js','body.html','tail.html','head.html')]+[f for f in sorted(glob.glob(R+'js/*.*js')) if '94_dict' not in f]
T={os.path.basename(f):re.sub(r"/\*.*?\*/",'',lis(f),flags=re.S) for f in F};A='\n'.join(T.values());CSS=lis(R+'style.css')+'\n'.join(map(lis,sorted(glob.glob(R+'css/*.css'))))
TE='\n'.join(map(lis,[R+'../t16.py']+glob.glob(R+'../tools/mobile92/*.py')))      # un attribut lu seulement par un test est utile aussi
cam=lambda s:re.sub(r'-([a-z0-9])',lambda m:m[1].upper(),s);tir=lambda s:re.sub(r'([A-Z])',lambda m:'-'+m[1].lower(),s);P=[]
# attributs data-… : écrits d'un côté, lus de l'autre
hors=re.sub(r"\[data-[^\]]*\]",'',A)
ecrits=set(re.findall(r"\bdata-([a-z0-9-]+)(?=[=\s>'\"])",hors))|{tir(x) for x in re.findall(r"dataset\.([a-zA-Z0-9]+)\s*=[^=]",A)}
dyn=[t for t in T.values() if "data-'+" in t]                      # nom fabriqué : data-'+act+'  (le nom est alors un texte du même fichier)
ecoutes=set(re.findall(r"\[data-([a-z0-9-]+)",A))|{tir(x) for x in re.findall(r"dataset\.([a-zA-Z0-9]+)\b(?!\s*=[^=])",A)}
for d in sorted(ecoutes-ecrits):
    if not any("'"+d+"'" in t for t in dyn):P.append('écoute sans bouton : data-%s (%s)'%(d,', '.join(n for n in T if '[data-'+d in T[n] or 'dataset.'+cam(d) in T[n])))
for d in sorted(set(re.findall(r"(?<!\[)\bdata-([a-z0-9-]+)=",A))|{tir(x) for x in re.findall(r"dataset\.([a-zA-Z0-9]+)\s*=[^=]",A)}):
    if not(re.search(r"\."+cam(d)+r"\b(?!\s*=[^=])",A) or '[data-'+d in A+CSS+TE or "getAttribute('data-"+d in A):P.append('attribut que rien ne lit : data-%s (%s)'%(d,', '.join(n for n in T if 'data-'+d in T[n] or 'dataset.'+cam(d) in T[n])))
# identifiants cherchés mais jamais créés (préfixe fabriqué accepté : id="mz_'+k)
ids=set(re.findall(r"\bid=\\?[\"']([A-Za-z][\w-]*)",A))|set(re.findall(r"\.id=['\"]([A-Za-z][\w-]*)",A));pre=set(re.findall(r"\bid=\\?[\"']([A-Za-z][\w-]*)'\+",A))
for i in sorted((set(re.findall(r"\$\('([A-Za-z][\w-]*)'\)",A))|set(re.findall(r"getElementById\('([A-Za-z][\w-]*)'\)",A))|set(re.findall(r"(?<!typeof )\b\w+\.id==='([A-Za-z][\w-]*)'",A)))-ids-{'string'}):
    if not any(i.startswith(p) for p in pre):P.append('identifiant jamais créé : '+i)
# icônes de la liste ICO
m=re.search(r"const ICO=\{(.*?)\n\};",T['10_core6.js'],re.S)
for n in re.findall(r"(?:^|[,\n])\s*(\w+):'",m[1]):
    if not re.search(r"['\"`]"+n+r"['\"`]",A.replace(m[1],'')):P.append('icône jamais montrée : '+n)
print('\n'.join(P+['total %d'%len(P)]))
raise SystemExit(1 if P else 0)
