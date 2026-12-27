#!/usr/bin/env python3
"""Dépôt public : aucun détail personnel (prénom, métier, ville, proches du propriétaire) dans les notes, le code, les tests ni le graphe.
  python3 dev/tools/perso.py        -> liste « fichier:ligne », code 1 s'il en reste
Les mots ne sont pas écrits ici non plus : ils sont reconnus à leur empreinte. Dire « le propriétaire » ; prénom d'exemple : Sacha.
Un légume porte le nom de la ville : permis à côté de « chou » ou « sprout ». L'historique git d'avant la 9.3.0 en contient encore : il n'est pas réécrit."""
import hashlib,os,re,subprocess,sys,unicodedata
RAC=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JAMAIS={'6ba348fa0343','96dca2e26cef','279c8adaf5e9','97181df5e60e','2af4baa5e657','01832ca60307','5fb56ab54e0e','b5e58935445e','68cec7e94956','4074405f30da','342380b98576'}   # la dernière : un mot d'essai, pour vérifier ce contrôle (epreuve.py)
VILLE={'9e32f27e3405','e0bc0b6f18ac','8ee8f936b5e1','d7e82325d263'}
VU={}
def sorte(m):
    """0 : mot permis, 1 : jamais, 2 : ville"""
    if m not in VU:
        e=hashlib.sha256(('carnet-perso'+''.join(c for c in unicodedata.normalize('NFD',m.lower()) if unicodedata.category(c)!='Mn')).encode()).hexdigest()[:12];VU[m]=1 if e in JAMAIS else 2 if e in VILLE else 0
    return VU[m]
def reperes(t):
    """positions des détails personnels dans un texte"""
    return [m.start() for m in re.finditer(r'[^\W\d_]{4,}',t) if (k:=sorte(m[0])) and not(k==2 and re.search('chou|sprout',t[max(0,m.start()-40):m.end()+40],re.I))]
def cherche():
    R=[]
    for f in subprocess.run(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=RAC,capture_output=True,text=True).stdout.split('\0'):
        p=os.path.join(RAC,f)
        if not f or not os.path.isfile(p):continue
        if reperes(f):R.append(f+' (nom du fichier)')
        if re.search(r'\.(png|jpe?g|webp|woff2|ico|pyc)$',f):continue
        t=open(p,encoding='utf-8',errors='ignore').read();R+=['%s:%d'%(f,t.count('\n',0,i)+1) for i in reperes(t)]
    return R
if __name__=='__main__':
    R=cherche();print('\n'.join(R[:60]));print('DÉTAILS PERSONNELS : %d'%len(R));sys.exit(1 if R else 0)
