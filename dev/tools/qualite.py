#!/usr/bin/env python3
"""Contrôle qualité unique (v9.3) : une fonctionnalité n'est TERMINÉE que si tout passe, sur cette version exacte de l'appli.
  python3 dev/tools/qualite.py                 tout (environ 1 h 15)
  python3 dev/tools/qualite.py rapide          l'essentiel pendant le travail (environ 1 min) : ne suffit pas pour dire « terminé »
  python3 dev/tools/qualite.py robot lisible   seulement ces contrôles
  python3 dev/tools/qualite.py bilan           ce qui est passé, ce qui reste
  python3 dev/tools/qualite.py en-ligne        après publication : le site en ligne est identique et démarre
Chaque résultat est noté dans dev/qualite.json avec l'empreinte des fichiers publiés : on peut lancer les contrôles par morceaux, et le moindre
changement de l'appli remet tout à faire. Les tests tournent sur une copie figée du site (copie.py) : rien à démarrer avant.
Jamais couvert : un vrai iPhone, Safari. Tout est simulé dans Chromium et, pour les écrans et les gestes essentiels, dans WebKit (la famille de moteur
de Safari) ; la dernière minute se fait sur le téléphone."""
import sys,os,re,json,time,hashlib,subprocess,fcntl,shutil,tempfile,calendar,datetime as dt
from concurrent.futures import ThreadPoolExecutor
T=os.path.dirname(os.path.abspath(__file__));DEV=os.path.dirname(T);RAC=os.path.dirname(DEV);sys.path.insert(0,T)
import copie,perso
NOTE=os.path.join(DEV,'qualite.json');SITE='https://ardedi-pixel.github.io/Carnet/'
lis=lambda p:open(os.path.join(RAC,p),encoding='utf-8').read()
def empreinte():
    """tout ce qui est publié, pas seulement index.html : changer sw.js, une police ou _config.yml remet aussi les contrôles à faire"""
    h=hashlib.sha256()
    for f in sorted(copie.fichiers())+['_config.yml']:
        p=os.path.join(RAC,f);h.update(f.encode()+b'\0'+(hashlib.sha256(open(p,'rb').read()).digest() if os.path.isfile(p) else b'-'))
    return h.hexdigest()[:16]
def lance(cmd,cwd=RAC,**env):
    r=subprocess.run(cmd,cwd=cwd,env=dict(os.environ,**env),capture_output=True,text=True);return r.returncode,r.stdout+r.stderr
def py(*a,cwd=RAC,**env):return lance([sys.executable,*a],cwd,**env)
def fin(o,n=6):return ' | '.join([l.strip()[:220] for l in o.strip().split('\n') if l.strip()][-n:])
def fautes(o,n=8):
    L=[l.strip()[:220] for l in o.split('\n') if re.match(r'\s*(✗|FAIL|ÉCHEC|PROBLÈME|ERREUR|PARTIE \d+ arrêtée|[\w.]*(Error|Exception)\b)',l)];return ' | '.join(L[:n])+(' … (+%d)'%(len(L)-n) if len(L)>n else '') if L else fin(o)
# ---- chaque contrôle renvoie (True = passé, False = échec, None = impossible ici), détail
def installation():
    """images montrées ou posées à l'installation (manifestes d'Android, icônes et images de lancement d'iOS) : elles existent, à la taille annoncée. Sinon le téléphone les ignore sans rien dire"""
    from PIL import Image
    P=[];vues=set()
    def image(ou,f,taille,genre=None):
        p=os.path.join(RAC,f)
        if not os.path.isfile(p):P.append('%s : image %s absente'%(ou,f));return
        with Image.open(p) as i:t='%dx%d'%i.size;g='image/'+i.format.lower()
        vues.add(f)
        if taille!=t or genre and genre!=g:P.append('%s : %s annoncée %s, en réalité %s'%(ou,f,' '.join(filter(None,(taille,genre))),t+' '+g))
    for f in sorted(x for x in copie.fichiers() if x.endswith('.webmanifest') and '/' not in x):
        m=json.loads(lis(f))
        for x in [*m['icons'],*m['screenshots'],*(i for r in m['shortcuts'] for i in r['icons'])]:image(f,x['src'],x['sizes'],x['type'])
    h=lis('index.html')
    for t in re.findall(r'<link\b[^>]*rel="apple-touch-startup-image"[^>]*>',h):
        l,q,r=(int(re.search(r'\(%s: ?(\d+)'%k,t)[1]) for k in('device-width','device-height','-webkit-device-pixel-ratio'));image('index.html',re.search(r'href="([^"]+)"',t)[1],'%dx%d'%(l*r,q*r))
    for f in re.findall(r'<link\b[^>]*rel="(?:apple-touch-)?icon"[^>]*href="([^"]+)"',h):
        if not os.path.isfile(os.path.join(RAC,f)):P.append('index.html : image %s absente'%f)
    return P,len(vues)
def construit(u):
    """Le code se construit, index.html correspond aux sources, les images d'installation sont là"""
    d=tempfile.mkdtemp();f=os.path.join(d,'index.html');c,o=py('dev/build.py',f)
    try:
        if c:return False,fin(o)
        if open(f,encoding='utf-8').read()!=lis('index.html'):return False,'index.html ne correspond pas aux sources : python3 dev/build.py'
        n=os.path.join(d,'notes.html');r=subprocess.run([sys.executable,'dev/build.py',n],cwd=RAC,env=dict(os.environ,CARNET_NOTES='1'),capture_output=True,text=True);memes=''
        if r.returncode:return False,fin(r.stdout+r.stderr)
        if shutil.which('eslint') and shutil.which('node'):   # la page publiée, sans ses notes de travail, dit exactement la même chose que les sources
            c,memes=lance(['node','dev/tools/memecode.js',n,f],cwd=RAC)
            if c:return False,'le retrait des commentaires a changé le code : '+fautes(memes)
        P,n=installation();return not P,' | '.join(P[:6]) if P else re.sub(r'^built (\d+)',lambda m:'%.2f Mo'%(int(m[1])/1e6),o.strip())+' · %d images d\'installation'%n+(' · '+memes.strip()[-160:] if memes else ' · retrait des commentaires pas vérifié (acorn absent)')
    finally:shutil.rmtree(d)
def code(u):
    """Aucun nom inconnu, aucun code mort, aucun bouton sans effet, aucune erreur d'écriture"""
    c,o=py('dev/tools/morts.py')
    if c:return False,fin(o)
    e=shutil.which('eslint')
    if not e:return None,'ESLint absent de cette machine'
    d=tempfile.mkdtemp()
    try:
        L=re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',lis('index.html'),re.S);noms=[]
        for i,s in enumerate(L):open(os.path.join(d,'s%d.js'%i),'w',encoding='utf-8').write(s)
        shutil.copy(os.path.join(T,'eslint.qualite.js'),os.path.join(d,'eslint.config.cjs'));big=max(range(len(L)),key=lambda i:len(L[i]))
        c,o=lance([e,'--no-config-lookup','-c','eslint.config.cjs','-f','json','s%d.js'%big],cwd=d)
        try:M=json.loads(o[o.index('['):o.rindex(']')+1])[0]['messages']
        except Exception:return False,fin(o)
        return not M,'%d lignes vérifiées'%L[big].count('\n') if not M else ' | '.join('ligne %d : %s'%(m['line'],m['message'][:120]) for m in M[:8])
    finally:shutil.rmtree(d)
def iphone(u):
    """Rien dans le code qu'un iPhone (iOS 16.2 et plus) ne connaisse pas"""
    c,o=py('dev/tools/iphone.py');return c==0,fin(o,1) if c==0 else fautes(o)
def version(u):
    """Même version dans l'appli, version.json et le cache hors ligne"""
    v=re.search(r"^const APP_V='([\d.]+)';",lis('dev/src/app.js'),re.M)[1];j=json.loads(lis('version.json'))['v'];c=re.search(r"const C='carnet-v([\d-]+)'",lis('sw.js'))[1].replace('-','.');p='## v'+v in lis('dev/PLAN.md') or 'v'+v in lis('dev/PLAN.md')
    return v==j==c and p,v if v==j==c and p else 'appli %s, version.json %s, cache %s%s'%(v,j,c,'' if p else ', absente de dev/PLAN.md')
def textes(u):
    """Chaque texte existe en français et en anglais"""
    c,o=py('dev/tools/i18n_static.py',CARNET=u);n=re.search(r'^total (\d+)',o,re.M);return bool(n) and n[1]=='0',fin(o)
def style(u):
    """Aucune règle de style qui ne sert plus"""
    c,o=py('dev/tools/css_mort.py');css=re.search(r'<style[^>]*>(.*?)</style>',lis('index.html'),re.S)[1];n=re.sub(r'/\*.*?\*/|"[^"]*"|\'[^\']*\'','',css,flags=re.S);eq=n.count('{')==n.count('}')
    return c==0 and eq,fin(o,3) if eq else 'accolades du style mal fermées'
PUBLIE=r'(?:essai/)?(?:index\.html|sw\.js|version\.json|LISEZMOI\.txt|manifest(?:-[a-z]+)?\.webmanifest)|fonts/[\w-]+\.(?:woff2|txt)|(?:icon-[\w-]+|sc-[a-z]+|splash-\d+x\d+|apple-touch-icon|og-image)\.png|screen-\d\.jpg|preview\.webp'
def securite(u):
    """Rien d'extérieur, protections en place, rien de personnel publié"""
    h=lis('index.html');P=[]
    m=re.search(r'http-equiv="Content-Security-Policy" content="([^"]*)"',h)
    if not m:P.append('protection CSP absente')
    else:
        for x in("default-src 'self'","connect-src 'self'","object-src 'none'","base-uri 'none'","frame-src 'none'","script-src-attr 'none'","form-action 'none'"):
            if x not in m[1]:P.append('CSP affaiblie : '+x)
        ext=set(re.findall(r'https?://[^\s;]+',m[1]))-{'https://i.ytimg.com'}
        if ext:P.append('CSP ouverte vers '+', '.join(ext))
    propre='<link rel="canonical" href="%s">'%SITE   # l'adresse de l'appli elle-même, pour les moteurs de recherche : rien n'est chargé
    for t in re.findall(r'<(?:script|link|img|iframe|source|video|audio)\b[^>]*\b(?:src|href)=["\'](?:https?:)?//([^"\'/]+)',h.replace(propre,'')):
        if t!='i.ytimg.com':P.append('ressource extérieure : '+t)
    s=re.sub(r'/\*.*?\*/','',h,flags=re.S)
    for x in(r'\beval\(',r'\bnew Function\(',r'document\.write\(',r'@import\s+url\(\s*["\']?https?:',r'url\(\s*["\']?(?:https?:)?//'):
        if re.search(x,s):P.append('à éviter dans l\'appli : '+x.replace('\\',''))
    L=subprocess.run(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=RAC,capture_output=True,text=True).stdout.split('\0')
    for f in L:
        p=os.path.join(RAC,f)
        if not f or not os.path.isfile(p) or re.search(r'\.(png|jpe?g|woff2|ico|pyc)$',f):continue
        t=open(p,encoding='utf-8',errors='ignore').read()
        for n,x in(('adresse e-mail',r'[\w.+-]+@(?:gmail|hotmail|outlook|yahoo|icloud|skynet|proximus)\.\w+'),('clé secrète',r'\b(?:ghp_|github_pat_|sk-ant-|sk-proj-|AKIA)[A-Za-z0-9_-]{12,}|-----BEGIN [A-Z ]*PRIVATE KEY')):
            if re.search(x,t):P.append(n+' dans '+f)
    P+=['détail personnel dans '+x for x in perso.cherche()[:6]]   # dépôt public : ni prénom, ni métier, ni ville du propriétaire (perso.py)
    c=re.findall(r'^\s*-\s*(\S+)\s*$',lis('_config.yml'),re.M) if os.path.exists(os.path.join(RAC,'_config.yml')) else []
    P+=['notes de projet servies comme pages web : '+x for x in('CLAUDE.md','dev/','graphify-out/') if x not in c]
    # tout fichier posé à côté de l'appli part sur le site avec elle : une sauvegarde personnelle, un essai, une copie oubliée. Un nouveau genre de fichier s'ajoute exprès à PUBLIE
    P+=['fichier inattendu, il serait publié : '+f for f in copie.fichiers() if not re.fullmatch(PUBLIE,f)]
    return not P,'aucune requête extérieure, CSP stricte, ni adresse, ni clé, ni détail personnel dans le dépôt public, notes de projet hors du site, aucun fichier inattendu' if not P else ' | '.join(P[:8])
def regressions(u):
    """Les anciennes fonctions marchent toujours (t16)"""
    c,o=py('t16_par.py','6',cwd=DEV,CARNET=u);m=re.search(r'^TOTAL (\d+) / (\d+)',o,re.M);ok=bool(m) and m[1]==m[2] and re.search(r'^ERRORS \[\]$',o,re.M) and 'arrêtée' not in o
    return bool(ok),'%s / %s'%(m[1],m[2]) if ok else (m[0]+' · ' if m else '')+fautes(o)
def mobile(u):
    """Saisie, EMOM, pyramide, dictée, test max au toucher (mobile92)"""
    D=os.path.join(T,'mobile92');R=[]
    def un(*a):
        c,o=py(*a,cwd=D,CARNET=u);m=re.findall(r'(?:^|TOTAL )(\d+) / (\d+)\s*$',o,re.M);R.append((a,bool(m) and m[-1][0]==m[-1][1] and c==0,m[-1] if m else None,o))
    # les suites sensibles au temps (saisie rapide, réseau lent) tournent seules
    for lot in([('voix921.py',),('voix921_an.py',)],[('emom92.py',),('pyr92.py','fr'),('pyr92.py','en')],[('tour921.py',)],[('saisie92.py',)]):
        with ThreadPoolExecutor(len(lot)) as ex:list(ex.map(lambda a:un(*a),lot))
    return all(r[1] for r in R),' · '.join('%s %s'%(' '.join(a).replace('.py',''),'/'.join(m) if m else 'arrêté') for a,_,m,_ in R)+''.join(' | '+fautes(o,4) for a,k,_,o in R if not k)
def surete(u):
    """Données gardées : fermeture, deux fenêtres, espace plein, pannes, sauvegarde et restauration"""
    c,o=py('dev/tools/surete.py',CARNET=u);n=len(re.findall(r'^\s*ok\s',o,re.M));k=len(re.findall(r'^\s*ÉCHEC',o,re.M));return c==0 and n>0 and not k,'%d / %d'%(n,n+k)+('' if not k and not c else ' · '+fautes(o))
def majour(u):
    """Un téléphone passe de la version publiée à celle-ci : rien n'est perdu, l'appli s'ouvre aussi sans réseau"""
    c,o=py('dev/tools/maj.py');return (None if c==3 else c==0),fin(o,1) if c in(0,3) else fautes(o)
def ouverture(u):
    """Ouverture : écran complet dès la première image, jamais de blanc ni de saut, sans attendre le réseau"""
    c,o=py('dev/tools/ouverture.py',CARNET=u);return c==0,fin(o,1) if c==0 else fautes(o)
def chiffres(u):
    """Progrès et dates : chaque chiffre affiché est le même que celui recalculé à part, aujourd'hui et trois jours pièges"""
    y=dt.date.today().year+1;J=['%d-01-01 00:10'%y,'%d-04-02'%y,'%d-02-29'%next(a for a in range(y,y+9) if calendar.isleap(a))]   # nouvel an, après le passage à l'heure d'été, 29 février
    L=[py('dev/tools/chiffres.py',CARNET=u)]+[py('dev/tools/decale.py',j,'dev/tools/chiffres.py','6',CARNET=u) for j in J];n=[re.search(r'^CHIFFRES : (\d+) carnets.*?(\d+) comparaisons, 0 diff',o,re.M) for _,o in L]
    if all(c==0 for c,_ in L) and all(n):return True,'%d comparaisons, 0 différence ; %d carnets au hasard, aujourd\'hui et %d jours pièges (%s)'%(sum(int(m[2]) for m in n),sum(int(m[1]) for m in n),sum(int(m[2])>1000 for m in n[1:]),', '.join(j[:10] for j in J))
    return False,' | '.join(fautes(o) for (c,o),m in zip(L,n) if c or not m)
def abime(u):
    """Données abîmées au hasard : l'appli s'ouvre quand même"""
    g=dt.date.today().toordinal();c,o=py('dev/tools/hasard.py','40','4',str(g),CARNET=u);return c==0,'graine %d · '%g+(fin(o,1) if c==0 else fautes(o))
def pieges(u):
    """Une sauvegarde piégée ne peut rien glisser dans la page, et les textes normaux ressortent identiques"""
    c,o=py('dev/tools/pieges.py',str(dt.date.today().toordinal()),CARNET=u);return c==0,fin(o,1) if c==0 else fautes(o)
BILAN_ROBOT=r'^ROBOT : (\d+) touchers, (\d+) problème\(s\), (\d+) sortes de boutons touchées, (\d+) en attente, (\d+) « Annuler » vérifiés, (\d+) sortes vues mais jamais touchées'
def passage(u,a):
    """un passage du robot (10 à 15 min). Réussi sur ces fichiers exacts, avec ce robot et ce tirage, il est noté tout de suite et n'est pas refait : un contrôle interrompu (session cloud redémarrée) reprend où il en était"""
    h=hashlib.sha256(' '.join(a).encode())
    for f in('robot','jeux','lisible','iphone','i18n_static','webkit'):h.update(open(os.path.join(T,f+'.py'),'rb').read())
    e=empreinte();k=e+' '+h.hexdigest()[:16];vus=lambda:{x:y for x,y in (lit().get('passages') or {}).items() if x.startswith(e)}
    if '--graine' in a and k in vus():return 0,vus()[k]
    c,o=py('dev/tools/robot.py','--n','4',*a,CARNET=u);m=re.search(BILAN_ROBOT,o,re.M)
    if '--graine' in a and c==0 and m and empreinte()==e:note('passages',{**vus(),k:m[0]})
    return c,o
def robot(u,court=False):
    """Un robot touche chaque sorte de bouton de l'appli : aucune erreur, rien qui dépasse, rien d'illisible, rien d'extérieur, pas de français en anglais"""
    g=str(dt.date.today().toordinal());S=[]
    # les deux premiers sont complets (--partage : chaque sorte de bouton de l'appli, une fois) et mesurent chaque affichage en 6 tailles d'écran et de
    # texte (--tailles), le premier avec les noms les plus longs, le deuxième avec un mot très long (--noms) ; les deux derniers sont des échantillons, différents chaque jour, en grand texte et avec un carnet vide
    P=[['--jeu','moyen','--max','14','--tel','iphone','accueil','stats','records','nouvelle','programmes','nutrition']] if court else [
        ['--jeu','moyen','--partage','1','--tel','iphone','--contraste','2','--tailles','1','--noms','1','--graine',g],['--jeu','moyen','--partage','1','--tel','android','--lang','en','--contraste','1','--tailles','1','--noms','2','--graine',g],
        ['--jeu','moyen','--max','14','--w','375','--h','667','--fsz','1.5','--graine',g],['--jeu','vide','--max','18','--w','320','--h','568','--fsz','1.25','--graine',g]]
    for a in P:
        c,o=passage(u,a);m=re.search(BILAN_ROBOT,o,re.M)
        S.append((c==0 and bool(m) and not('--partage' in a and (int(m[4]) or int(m[6]))),m,o))   # passage complet : aucun bouton laissé de côté
        if not S[-1][0]:break   # déjà refusé : la réponse tout de suite, pas après les passages suivants
    return all(k for k,_,_ in S),'%d touchers, %d « Annuler » vérifiés'%tuple(sum(int(m[i]) for _,m,_ in S if m) for i in(1,5))+''.join(', %s sortes de boutons en %s'%(m[3],'anglais' if 'en' in a else 'français') for a,(_,m,_) in zip(P,S) if m and '--partage' in a)+', graine '+g+''.join(' | '+fautes(o) for k,_,o in S if not k)
def lisible(u):
    """Contraste, taille, largeur : 12 thèmes, 320 à 430 px, grand texte"""
    c,o=py('dev/tools/lisible.py',CARNET=u);return c==0,fin(o,1) if c==0 else fautes(o)
def webkit(u):
    """Dans WebKit, la famille de moteur de Safari : rien de coupé, les mêmes textes et courbes que dans Chromium, une séance notée reste après fermeture, chaque bouton touché par le robot"""
    c,o=py('dev/tools/webkit.py',CARNET=u)
    if c==3:return None,fin(o,1)
    k,t=passage(u,['--moteur','webkit','--tel','iphone','--jeu','moyen','--partage','1','--graine',str(dt.date.today().toordinal())]);m=re.search(BILAN_ROBOT,t,re.M)
    k=k==0 and bool(m) and not int(m[4]) and not int(m[6]);return c==0 and k,(fin(o,1) if c==0 else fautes(o))+(' · robot : %s touchers, %s sortes de boutons, %s « Annuler »'%m.group(1,3,5) if k else ' | robot : '+fautes(t))
def images(u):
    """Images à partager : rien de caché, rien de coupé, texte lisible dans les 12 thèmes, en français et en anglais"""
    c,o=py('dev/tools/images.py',CARNET=u);return c==0,fin(o,1) if c==0 else fautes(o)
def badges(u):
    """Les 32 badges : gagnés juste au seuil, annoncés au bon moment, lisibles et différents dans les 12 thèmes, écran entier sur 6 tailles de téléphone"""
    c,o=py('dev/tools/badges.py',CARNET=u);return c==0,fin(o,1) if c==0 else fautes(o)
def vitesse(u):
    """Rapide avec 10 ans de séances sur un téléphone 4 fois plus lent"""
    c,o=py('dev/tools/vitesse.py',CARNET=u);return c==0,fin(o,1) if c==0 else fautes(o)
ORDRE=[construit,code,iphone,version,textes,style,securite,surete,majour,ouverture,chiffres,badges,abime,pieges,vitesse,lisible,webkit,images,robot,mobile,regressions];CLE={f.__name__:f for f in ORDRE};RAPIDE=['construit','code','iphone','version','textes','style','securite','surete']
# un contrôle qui réussit doit aussi avoir fait tout son travail : nombre de vérifications lu dans son compte rendu, minimum attendu
# (un test sauté sans erreur passerait sinon inaperçu). À relever quand des tests sont ajoutés, à baisser seulement si un test est retiré exprès.
MINI={'code':[(r'(\d+) lignes',4800)],'textes':[(r'(\d+) textes et',2300),(r'(\d+) phrases composées',1200)],'surete':[(r'(\d+) / ',85)],'majour':[(r'(\d+) / ',22)],'ouverture':[(r'(\d+) premières images',20),(r'(\d+) films',6)],'chiffres':[(r'(\d+) comparaisons',22600),(r'(\d+) jours pièges',3)],'badges':[(r'(\d+) / ',201)],'abime':[(r'(\d+) jeux',160)],'pieges':[(r'(\d+) champs piégés',377),(r'(\d+) textes libres gardés',44)],'lisible':[(r'(\d+) écrans',66)],'webkit':[(r'(\d+) écrans',64),(r'(\d+) textes comparés',19300),(r'(\d+) parcours',6),(r'(\d+) sortes de boutons',1100)],'images':[(r'(\d+) images',169)],'robot':[(r'(\d+) sortes de boutons',2400),(r'(\d+) « Annuler »',200)],'mobile':[(r'(\d+)/\d+',205)],'regressions':[(r'(\d+) / ',896)]}
def assez(k,det):
    for motif,mini in MINI.get(k,()):
        n=sum(map(int,re.findall(motif,det)))
        if n<mini:return False,'un test n\'a pas tourné : %d vérifications au lieu de %d au moins · '%(n,mini)+det
    return True,det
def note(k,v):
    with open(NOTE+'.verrou','w') as l:
        fcntl.flock(l,fcntl.LOCK_EX);d=lit();d[k]=v;t=json.dumps(d,ensure_ascii=False,indent=1,sort_keys=True)
        with open(NOTE+'.tmp','w',encoding='utf-8') as f:f.write(t)
        os.replace(NOTE+'.tmp',NOTE)
    try:os.remove(NOTE+'.verrou')
    except OSError:pass
def lit():
    try:return json.load(open(NOTE,encoding='utf-8'))
    except Exception:return {}
def bilan(muet=False):
    """(tout est passé sur cette version, texte court)"""
    e=empreinte();d=lit();R={k:d.get(k) if (d.get(k) or {}).get('empreinte')==e else None for k in CLE};ko=[k for k in R if R[k] and R[k]['ok'] is False];na=[k for k in R if R[k] and R[k]['ok'] is None];reste=[k for k in R if not R[k]]
    if not muet:
        for k in CLE:print(' %s %-12s %s'%('✓' if R[k] and R[k]['ok'] else '✗' if k in ko else '?' if k in na else '·',k,CLE[k].__doc__+(' : '+R[k]['detail'][:400] if R[k] else ' : pas encore fait')))
    if ko:return False,'PAS TERMINÉ : %s'%', '.join(ko)
    if reste:return False,'PAS TERMINÉ : reste %s'%', '.join(reste)
    return True,'TERMINÉ : %d contrôles passés%s. Pas couvert : vrai iPhone, Safari.'%(len(CLE)-len(na),' ; impossible ici : '+', '.join(na) if na else '')
def en_ligne():
    """Le site publié est identique, fichier par fichier, et démarre"""
    import urllib.request,urllib.error
    d=tempfile.mkdtemp();P=[]
    def un(f):
        try:
            with urllib.request.urlopen(urllib.request.Request(SITE+f+'?t=%d'%time.time(),headers={'Cache-Control':'no-cache'}),timeout=40) as r:t=r.read()
        except Exception as e:P.append(f+' : '+str(e)[:80]);return
        if t!=open(os.path.join(RAC,f),'rb').read():P.append(f+' : différent')
        q=os.path.join(d,f);os.makedirs(os.path.dirname(q),exist_ok=True);open(q,'wb').write(t)
    try:
        L=copie.fichiers()
        with ThreadPoolExecutor(8) as ex:list(ex.map(un,L))
        for f in('CLAUDE.md','CLAUDE.html','dev/brain/STATE.md','dev/brain/STATE.html'):
            try:urllib.request.urlopen(SITE+f+'?t=%d'%time.time(),timeout=40).close();P.append(f+' : note de projet servie comme page web')
            except urllib.error.HTTPError as e:
                if e.code!=404:P.append(f+' : réponse %d'%e.code)
        for f in('essai/sw.js','essai/version.json','essai/manifest.webmanifest'):   # l'essai 9.1 est terminé : il ne reste que sa page de fin
            if not os.path.exists(os.path.join(RAC,f)):
                try:urllib.request.urlopen(SITE+f+'?t=%d'%time.time(),timeout=40).close();P.append(f+' : ancien essai encore en ligne')
                except urllib.error.HTTPError as e:
                    if e.code!=404:P.append(f+' : réponse %d'%e.code)
        if P:return False,'%d fichiers, %d problème(s) : '%(len(L),len(P))+' | '.join(P[:6])
        from playwright.sync_api import sync_playwright
        with copie.site(d) as u,sync_playwright() as p:
            b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');g=b.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(u);g.wait_for_function('()=>window.CARNET_OK',timeout=8000);v=g.evaluate(copie.VERSION);b.close()
        return not er and v==json.loads(lis('version.json'))['v'],'%d fichiers identiques, la version %s démarre'%(len(L),v) if not er else er[0]
    finally:shutil.rmtree(d,ignore_errors=True)
def main(a):
    if a==['bilan']:ok,t=bilan();print(t);return 0 if ok else 1
    if a==['en-ligne']:ok,t=en_ligne();print(('✓ ' if ok else '✗ ')+t);return 0 if ok else 1
    r=a==['rapide'];K=RAPIDE if r else a or list(CLE);x=[k for k in K if k not in CLE]
    if x:print('contrôle inconnu : '+', '.join(x)+'\n'+__doc__);return 2
    e=empreinte();nb=0;t0=time.time()
    with copie.site() as u:
        def fait(k,f):
            t=time.time()
            try:
                ok,det=f(u)
                if ok:ok,det=assez(k,det)
            except Exception as z:ok,det=False,'contrôle arrêté : '+str(z)[:300]
            print(' %s %-12s %s (%.0f s)\n     %s'%('✓' if ok else '?' if ok is None else '✗',k,f.__doc__,time.time()-t,det),flush=True);return ok,det
        for k in K:
            ok,det=fait(k,CLE[k]);nb+=ok is False
            if empreinte()==e:note(k,{'ok':ok,'detail':det[:1500],'empreinte':e,'date':dt.datetime.now().isoformat(timespec='minutes')})
        if r:
            f=lambda u:robot(u,True);f.__doc__='Robot, version courte : écrans principaux';ok,_=fait('robot court',f);nb+=not ok
    if empreinte()!=e:print('l\'appli a changé pendant le contrôle : à refaire');return 1
    print('%s · %.0f s'%('%d contrôle(s) en échec'%nb if nb else 'Tout ce qui a été lancé est passé',time.time()-t0));ok,t=bilan(True);print(t);return 1 if nb else 0
if __name__=='__main__':sys.exit(main(sys.argv[1:]))
