# Construit ../index.html (l'appli en un seul fichier) depuis dev/src. Lancer : python3 dev/build.py
# v8.7 (audit, architecture) :
#  - modules indépendants « .mjs » : `import { a, b } from './x'` et `export function / const`. Chaque module .mjs est
#    enfermé dans sa propre fonction : seuls les noms exportés sont visibles des autres modules. Les imports sont vérifiés
#    (le nom doit être déclaré au niveau principal d'un autre fichier) : une dépendance manquante arrête la construction.
#  - contrôle des collisions : un même nom déclaré au niveau principal de deux fichiers arrête la construction
#    (avant : la dernière fonction écrasait l'autre sans rien dire, ou la page restait blanche).
#  - les anciens modules « .js » restent dans un seul bloc, dans l'ordre alphabétique (migration progressive).
import sys,os,re
H=os.path.dirname(os.path.abspath(__file__));D=H+'/src/'
R=lambda f:open(D+f,encoding='utf-8').read()
ERR=[]
ID=r'[A-Za-z_$][\w$]*'
def decls(src):
    """noms déclarés au niveau principal (lignes qui commencent en colonne 0) : function, class, et tous les noms
    d'une déclaration const / let / var (« const a=1,b=2;let c=3 »), en sautant ce qui est entre parenthèses, crochets,
    accolades et guillemets"""
    out=re.findall(r'^(?:async\s+)?function\s*\*?\s*('+ID+')',src,re.M)+re.findall(r'^class\s+('+ID+')',src,re.M)
    for m in re.finditer(r'^(?:const|let|var)\s',src,re.M):
        i=m.start();n=len(src);dep=0;q='';exp_name=True
        while i<n:
            c=src[i]
            if q:
                if c=='\\':i+=2;continue
                if c==q:q=''
                i+=1;continue
            if c in '\'"`':q=c;i+=1;continue
            if src.startswith('/*',i):i=src.find('*/',i)+2;continue   # v9.3 : commentaires et expressions régulières sautés (un guillemet dedans décalait toute la lecture)
            if src.startswith('//',i):i=src.find('\n',i);continue
            if c=='/' and re.search(r'(?:[(,=:\[!&|?{};+>]|\breturn)\s*$',src[max(0,i-12):i]):
                j=i+1;cl=False
                while src[j]!='/' or cl:
                    if src[j]=='\\':j+=1
                    elif src[j]=='[':cl=True
                    elif src[j]==']':cl=False
                    j+=1
                i=j+1;continue
            if c in '([{':dep+=1
            elif c in ')]}':dep-=1
            elif dep==0 and c=='\n':break
            elif dep==0 and c==';':
                k=re.match(r';\s*(?:const|let|var)\s',src[i:])
                if not k:break
                i+=k.end();exp_name=True;continue
            elif dep==0 and c==',':exp_name=True;i+=1;continue
            if exp_name:
                k=re.match(r'(?:const|let|var)\s+',src[i:])
                if k:i+=k.end();continue
                k=re.match(ID,src[i:])
                if k and dep==0:out.append(k.group(0));exp_name=False;i+=k.end();continue
                exp_name=False
            i+=1
    return out
def esm(name,src,known):
    """module .mjs → fonction isolée ; renvoie (code, noms exportés, imports)"""
    imp=[];exp=[]
    def imp_rep(m):
        for part in m.group(1).split(','):
            n=part.strip().split(' as ')[0].strip()
            if n:imp.append(n)
        return ''
    src=re.sub(r'^import\s*\{([^}]*)\}\s*from\s*[\'"][^\'"]+[\'"]\s*;?[ \t]*$',imp_rep,src,flags=re.M)
    def exp_rep(m):
        exp.append(m.group(2));return m.group(1)
    src=re.sub(r'^export\s+((?:async\s+)?function\s*\*?\s*('+ID+r')|(?:const|let|class)\s+('+ID+r'))',lambda m:(exp.append(m.group(2) or m.group(3)),m.group(1))[1],src,flags=re.M)
    if re.search(r'^\s*export\b',src,re.M):ERR.append(name+' : seul « export function / const / let / class » est pris en charge')
    for n in imp:
        if n not in known:ERR.append(name+' : « '+n+' » importé mais déclaré nulle part avant ce module')
    v='__m_'+re.sub(r'\W','_',name.split('.')[0])
    body='const '+v+'=(()=>{\n'+src+'\nreturn {'+','.join(exp)+'}})();\n'
    # noms exportés visibles des autres modules (les fonctions restent globales, donc testables)
    for n in exp:
        isfn=re.search(r'^(?:async\s+)?function\s*\*?\s*'+re.escape(n)+r'\b',src,re.M)
        body+=('function '+n+'(...a){return '+v+'.'+n+'(...a)}\n') if isfn else ('const '+n+'='+v+'.'+n+';\n')
    return body,exp,imp
app=R('app.js')
MARK='/*@@MODS@@*/'
assert MARK in app,'marker missing'
pre,post=app.split(MARK)
files=sorted(f for f in os.listdir(D+'js') if f.endswith('.js') or f.endswith('.mjs'))
FN_ALL=set(re.findall(r'^(?:async\s+)?function\s*\*?\s*('+ID+')',app,re.M))
for f in files:FN_ALL|=set(re.findall(r'^(?:export\s+)?(?:async\s+)?function\s*\*?\s*('+ID+')',R('js/'+f),re.M))
owner={}
def own(names,where):
    for n in names:
        if n in owner and owner[n]!=where:ERR.append('« '+n+' » déclaré deux fois : '+owner[n]+' et '+where)
        owner.setdefault(n,where)
own(decls(pre),'app.js');later=decls(post)
# noms qu'un module peut importer : tout ce qui est déclaré au niveau principal quelque part (utilisé à l'exécution, après le démarrage)
ALL=set(decls(app))|FN_ALL
for f in files:ALL|=set(decls(R('js/'+f)))|set(re.findall(r'^export\s+(?:async\s+)?(?:function\s*\*?|const|let|class)\s*('+ID+')',R('js/'+f),re.M))
mods=[]
for f in files:
    src=R('js/'+f)
    if f.endswith('.mjs'):
        code,exp,imp=esm(f,src,ALL)
        own(exp,f);mods.append('/* ---- module '+f+' ---- */\n'+code)
    else:
        own(decls(src),f);mods.append(src)
own(later,'app.js (fin)')
if ERR:
    print('ERREUR de construction :');[print('  -',e) for e in ERR];sys.exit(1)
js=pre+'\n'.join(mods)+post
css=R('style.css')+''.join(R('css/'+f) for f in sorted(os.listdir(D+'css')) if f.endswith('.css'))
out=R('head.html')+'<style>'+css+R('body.html')+js+R('tail.html')
# v9.3 : un commentaire seul sur ses lignes reste dans les sources, pas dans la page publiée : 10 % de moins à télécharger, et pas de notes de travail chez les gens
# v9.4 : ceux du milieu et du bout de ligne aussi (encore 11 Ko de moins). Seulement là où un commentaire peut commencer : après un espace ou un signe, jamais
# dans « image/* ». « dev/tools/memecode.js » vérifie mot par mot que le code n'a pas changé (contrôle « construit »). CARNET_NOTES=1 garde tout, pour comparer.
if not os.environ.get('CARNET_NOTES'):
    out=re.sub(r'^[ \t]*(?:/\*(?:(?!\*/).)*\*/|<!--(?:(?!-->).)*-->)[ \t]*\n','',out,flags=re.M|re.S)
    out=re.sub(r'(?:(?<=[;,{}()\[\]>&|?:=+])|(?<=[ \t]))[ \t]*/\*(?:(?!\*/).)*\*/([ \t]*$)?',lambda m:'' if m[1] is not None else ' ' if m[0][:1] in ' \t' else '',out,flags=re.M|re.S)
    out=re.sub(r'(?<=[;,{}()])[ \t]+// [^\n]*$','',out,flags=re.M)
    out=re.sub(r'^[ \t]+|[ \t]+$|\n(?=\n)','',out,flags=re.M)   # espaces de début et de fin de ligne, lignes vides
# v9.3 : la version s'écrit à un seul endroit, APP_V dans src/app.js ; version.json (« nouvelle version disponible ») et le nom du cache
# de sw.js suivent tout seuls. Avec une adresse de sortie en argument, seul ce fichier est écrit.
V=re.search(r"^const APP_V='(\d+\.\d+\.\d+)';",R('app.js'),re.M)
RAC=os.path.join(H,'..');SW=open(os.path.join(RAC,'sw.js'),encoding='utf-8').read();SWC=re.findall(r"^const C='carnet-v[\d-]+';",SW,re.M)
if not V or len(SWC)!=1:
    print('ERREUR de construction : version introuvable (APP_V dans src/app.js) ou cache introuvable (const C dans sw.js)');sys.exit(1)
def ecr(p,t):
    if not os.path.exists(p) or open(p,encoding='utf-8').read()!=t:open(p,'w',encoding='utf-8').write(t)
if len(sys.argv)>1 and sys.argv[1].startswith('-'):sys.exit('ERREUR : option inconnue '+sys.argv[1])   # sinon la page serait écrite dans un fichier de ce nom, publié avec le site
if len(sys.argv)>1:ecr(sys.argv[1],out)
else:
    ecr(os.path.join(RAC,'index.html'),out);ecr(os.path.join(RAC,'version.json'),'{"v":"%s"}'%V.group(1))
    ecr(os.path.join(RAC,'sw.js'),SW.replace(SWC[0],"const C='carnet-v%s';"%V.group(1).replace('.','-')))
print('built',len(out),'·',sum(1 for f in files if f.endswith('.mjs')),'modules isolés · version',V.group(1))
