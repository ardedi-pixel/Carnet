#!/usr/bin/env python3
"""Règles de style qui ne servent plus : aucune classe ni identifiant correspondant dans le code (JS, HTML).
  python3 dev/tools/css_mort.py            liste ; code 1 s'il en reste
  python3 dev/tools/css_mort.py --retirer  les enlève des fichiers dev/src (puis python3 dev/build.py)
Un nom est gardé s'il est écrit en entier dans le code, ou s'il est fabriqué par morceaux ('st-'+etat, 's'+i)."""
import re,glob,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src')
CODE='\n'.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob(R+'/**/*',recursive=True)) if f.endswith(('.js','.mjs','.html')))
# noms de classe qui existent dans le code pour autre chose (icône, variable) mais plus jamais comme classe : vérifiés à la main
MORTS=set('bar bars places chart leg hm comp ch pl crown race vs thumb prog pr hist status code rc rn smile pt sw week podium who find lrest nq pfmv pn pw7 rcm skc body rl perf tpls steps sets ntab emo pu'.split())
MOTS=set(re.findall(r'[A-Za-z][\w-]*',CODE))-MORTS
STYLE='\n'.join(open(f,encoding='utf-8').read() for f in [R+'/style.css']+sorted(glob.glob(R+'/css/*.css')))
def anime(n):return n in MOTS or len(re.findall(r'(?<![\w-])'+re.escape(n)+r'(?![\w-])',re.sub(r'@keyframes\s+[\w-]+','',STYLE)))>0
def vivant(n):
    if n in MOTS:return True
    m=re.match(r'^(.*?-)[^-]+$',n) or re.match(r'^([A-Za-z]+)\d+$',n)
    return bool(m and re.search(r'(?<![A-Za-z-])'+re.escape(m.group(1))+r"(?:['\"`]\s*\+|\$\{)",CODE))
def noms(sel):return re.findall(r'[.#]([A-Za-z_][\w-]*)',re.sub(r'\[[^\]]*\]|url\([^)]*\)','',sel))
def coupe(sel):
    """sépare « a, b:is(c, d) » sur les virgules de premier niveau"""
    L=[];p=0;d=0
    for i,c in enumerate(sel):
        if c in '([':d+=1
        elif c in ')]':d-=1
        elif c==',' and not d:L.append(sel[p:i]);p=i+1
    return L+[sel[p:]]
def utile(sel):
    """un sélecteur est mort si un nom obligatoire est mort (les noms dans :not() n'obligent à rien, :is() garde s'il en reste un)"""
    s=re.sub(r':not\((?:[^()]|\([^()]*\))*\)','',sel)
    for m in re.findall(r':(?:is|where|has)\(((?:[^()]|\([^()]*\))*)\)',s):
        if not any(all(vivant(n) for n in noms(x)) for x in coupe(m)):return False
    return all(vivant(n) for n in noms(re.sub(r':(?:is|where|has)\((?:[^()]|\([^()]*\))*\)','',s)))
def traite(css,morts):
    out=[];i=0;n=len(css)
    while i<n:
        if css.startswith('/*',i):j=css.index('*/',i)+2;out.append(css[i:j]);i=j;continue
        m=re.compile(r'[^{}/]*(?:/(?!\*)[^{}/]*)*').match(css,i);j=m.end()
        if css.startswith('/*',j):out.append(css[i:j]);i=j;continue
        if j>=n or css[j]!='{':out.append(css[i:j+1]);i=j+1;continue
        tete=css[i:j];k=j;d=0
        while True:
            c=css[k]
            if css.startswith('/*',k):k=css.index('*/',k)+2;continue
            if c=='{':d+=1
            elif c=='}':
                d-=1
                if not d:break
            k+=1
        corps=css[j+1:k];t=tete.strip()
        if t.startswith('@'):
            if re.match(r'@(media|supports|container|layer)',t):
                b=traite(corps,morts)
                if b.strip() or not corps.strip():out.append(tete+'{'+b+'}')
            elif re.match(r'@keyframes\s+([\w-]+)',t) and not anime(re.match(r'@keyframes\s+([\w-]+)',t).group(1)):morts.append(t);out.append('\n' if '\n' in tete[:len(tete)-len(tete.lstrip())] else '')
            else:out.append(css[i:k+1])
        else:
            L=coupe(tete);g=[x for x in L if utile(x)]
            if len(g)==len(L):out.append(css[i:k+1])
            else:
                morts+=[x.strip() for x in L if x not in g];av=tete[:len(tete)-len(tete.lstrip())]
                if g:out.append(av+','.join(x.strip() if a else x.lstrip() for a,x in enumerate(g)).rstrip()+'{'+corps+'}')
                else:out.append(av if '\n' in av else '')
        i=k+1
    return ''.join(out)
if __name__=='__main__':
    tot=av=ap=0
    for f in [R+'/style.css']+sorted(glob.glob(R+'/css/*.css')):
        s=open(f,encoding='utf-8').read();M=[];nu=re.sub(r'/\*.*?\*/','',s,flags=re.S)
        if '/*' in nu or '*/' in nu or nu.count('{')!=nu.count('}') or re.search(r'/\*(?:(?!\*/).)*/\*',s,re.S):print('ABÎMÉ :',os.path.relpath(f,R),'(commentaire ou accolade non fermés)');sys.exit(2)
        r=traite(s,M);av+=len(s)
        if M:r=re.sub(r'\n[ \t]*(?=\n)','',r)
        ap+=len(r);tot+=len(M)
        if M:print('%-28s %3d sélecteurs, %5d octets : %s'%(os.path.relpath(f,R),len(M),len(s)-len(r),' | '.join(M[:400 if '--tout' in sys.argv else 6])))
        if M and '--retirer' in sys.argv:open(f,'w',encoding='utf-8').write(r)
    print('css_mort :',tot,'sélecteurs morts,',av-ap,'octets sur',av);sys.exit(1 if tot and '--retirer' not in sys.argv else 0)
