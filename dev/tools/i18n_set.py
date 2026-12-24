# Remplace (ou ajoute) des traductions existantes : python3 i18n_set.py fichier.json  (format {FR:EN} ou {FR:[EN,…]} ; v9.0 : néerlandais retiré)
import os,sys
from pathlib import Path
DEV=Path(__file__).resolve().parents[1]
OUT=DEV/'tools'/'out';OUT.mkdir(exist_ok=True)
CHROME={'executable_path':'/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}
sys.path.insert(0,str(DEV/'tools'))
import json,sys
D=str(DEV)
new=json.load(open(sys.argv[1],encoding='utf-8'))
p=D+'/src/js/94_dict.js';s=open(p,encoding='utf-8').read()
dec=json.JSONDecoder()
def objs(s):
    i0=s.index('const DICT_EN=')+len('const DICT_EN=');en,e1=dec.raw_decode(s,i0)
    return en,i0,e1
J=lambda x:json.dumps(x,ensure_ascii=False)
rep=add=0
for k,ve in new.items():
    for v in ((ve[0] if isinstance(ve,list) else ve),):
        d,a,b=objs(s)
        if k in d:
            if d[k]==v:continue
            seg=s[a:b];old=next((o for o in (J(k)+': '+J(d[k]),J(k)+':'+J(d[k])) if seg.count(o)==1),None)   # le dictionnaire a les deux écritures
            if not old:print('SKIP (encodage)',k);continue
            s=s[:a]+seg.replace(old,J(k)+':'+J(v))+s[b:];rep+=1
        else:
            s=s[:b-1]+','+J(k)+':'+J(v)+s[b-1:];add+=1
open(p,'w',encoding='utf-8').write(s)
x=json.load(open(D+'/i18n/extra.json',encoding='utf-8'))
for k,v in new.items():x[k]=v
json.dump(x,open(D+'/i18n/extra.json','w',encoding='utf-8'),ensure_ascii=False)
print('remplacées',rep,'ajoutées',add)
