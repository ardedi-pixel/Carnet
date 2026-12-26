# Vérifie dans le CODE que chaque texte affiché a sa traduction EN (v7.6 ; néerlandais retiré en v9.0).
#   python3 dev/tools/i18n_static.py                 -> liste les textes complets sans traduction
#   python3 dev/tools/i18n_static.py --frag          -> ajoute les morceaux de phrase (texte collé à une variable)
#   python3 dev/tools/i18n_static.py --json f.json   -> écrit {texte: ""} pour les textes manquants (à traduire puis i18n_set.py)
# Avec l'adresse de l'appli dans CARNET (python3 dev/tools/copie.py python3 dev/tools/i18n_static.py ; contrôle « textes ») : chaque texte complet
# et chaque phrase composée (phrases.js) passent en plus par la vraie fonction de traduction de l'appli, trS() : ce qui reste en français est compté (v9.3).
# Complète i18n_full.py (parcours de l'appli) : ici on lit toutes les chaînes du code, même celles d'écrans rarement ouverts.
# Le code est lu sans l'exécuter : commentaires et expressions régulières sont sautés ; dans une chaîne qui contient
# du HTML, seuls les textes entre balises et les attributs placeholder / aria-label / title / alt sont vérifiés.
import re,json,sys,os
from pathlib import Path
DEV=Path(__file__).resolve().parents[1];SRC=DEV/'src'
FILES=[SRC/'app.js']+sorted(p for p in list((SRC/'js').glob('*.js'))+list((SRC/'js').glob('*.mjs')) if p.name not in ('94_dict.js','60_voixmots.mjs'))  # v8.7 : modules isolés .mjs compris
def load_dict():
    s=open(SRC/'js'/'94_dict.js',encoding='utf-8').read();dec=json.JSONDecoder()
    i0=s.index('const DICT_EN=')+len('const DICT_EN=');en,_=dec.raw_decode(s,i0)
    return en
KW={'return','typeof','case','in','of','new','delete','void','throw','else','do','instanceof'}
def literals(src):
    """(début, fin, valeur brute) de chaque chaîne '...' ou "..." du code"""
    out=[];i=0;n=len(src);prev='';pw=''
    while i<n:
        c=src[i]
        if c in ' \t\r\n':i+=1;continue
        if c=='/' and src[i+1:i+2]=='/':j=src.find('\n',i);i=n if j<0 else j;continue
        if c=='/' and src[i+1:i+2]=='*':j=src.find('*/',i+2);i=n if j<0 else j+2;continue
        if c in '\'"':
            j=i+1
            while j<n and src[j]!=c:
                if src[j]=='\\':j+=2;continue
                if src[j]=='\n':break
                j+=1
            out.append((i,j+1,src[i+1:j]));i=j+1;prev='"';pw='';continue
        if c=='/' and (prev=='' or prev in '(,=:[!&|?{};+-*%<>~^' or pw in KW):
            j=i+1;cls=False
            while j<n:
                ch=src[j]
                if ch=='\\':j+=2;continue
                if ch=='[':cls=True
                elif ch==']':cls=False
                elif ch=='/' and not cls:break
                elif ch=='\n':break
                j+=1
            j+=1
            while j<n and src[j].isalpha():j+=1
            i=j;prev='/';pw='';continue
        if c.isalnum() or c in '_$':
            j=i
            while j<n and (src[j].isalnum() or src[j] in '_$'):j+=1
            pw=src[i:j];prev='a' if pw not in KW else '(';i=j;continue
        prev=c;pw='';i+=1
    return out
ESC={'n':'\n','t':'\t','r':'','\\':'\\',"'":"'",'"':'"','0':'\0','b':'','f':'','v':''}
def unesc(s):
    def f(m):
        x=m.group(1)
        if x[0]=='u':return chr(int(x[1:5],16))
        if x[0]=='x':return chr(int(x[1:3],16))
        return ESC.get(x[0],x[0])
    return re.sub(r'\\(u[0-9a-fA-F]{4}|x[0-9a-fA-F]{2}|.)',f,s)
ATTR=re.compile(r'\b(placeholder|aria-label|title|alt)="([^"<>]*)"')
def segments(v):
    """[(texte, ouvert_gauche, ouvert_droite)] : un côté « ouvert » touche le bord de la chaîne sans balise entre les deux"""
    out=[]
    for m in ATTR.finditer(v):out.append((m.group(2),False,False))
    if not re.search(r'<[a-zA-Z/!]|^[^<]*["\']\s*/?>',v):return [(v,True,True)]
    s=v;lt=False;rt=False
    g=s.find('>');l=s.find('<')
    if g!=-1 and (l==-1 or g<l):s=s[g+1:];lt=True
    l=s.rfind('<');g=s.rfind('>')
    if l!=-1 and l>g:s=s[:l];rt=True
    parts=re.split(r'<[^>]*>',s)
    for k,p in enumerate(parts):
        out.append((p,k==0 and not lt,k==len(parts)-1 and not rt))
    return out
CODE=re.compile(r'^[#.\[]|data-|https?:|\.(html|js|png|jpg|json|svg|css|ics)\b|=>|&&|\|\||\(\)|^[\w-]+:\S|;\s*[\w-]+:|^[A-Z]?[\d\s.,MLHVCSQTAZmlhvcsqtaz-]+$')
# Code mort (compétition de l'époque claude.ai, jamais affichée : vCo toujours masqué) et textes propres à une langue : ignorés
IGN=re.compile(r"Personne n'a encore de séance cette semaine|compétition|Compétition|claude\.ai|compte Claude|Tes compétitions|Premier à 5 points|Gagné par|ton adversaire|Personne n'a encore rejoint|Égalité|Tu mènes|mène\. À toi|Séances cette semaine\.|Copier le code|^Quitter$|^Actualiser$|^Membre$|^Code :|Impossible de partager tes scores|Sur l'année · séances par mois|Le premier mois n'est pas encore|Aucune compétition|Crée-en une|^Cette semaine$|Créée ! Envoie|Le code fait 12|Rejoint\. Le créateur|Hors ligne : enregistré|synchronisation dès que possible|Three, two|Drie, twee|Trois, deux|^Language: |^Taal: ")
# Morceaux vérifiés dans l'appli (phrase complète, modèle {*} ou clé avec nombres) : voir trtest dans dev/PLAN.md v7.6
SKIP_FRAG={', séance','secondes de','· réussi !','sans OFF',"Fin de l'échauffement à",'Fin du repos à','Modifier ·','· filtre actif','Pyramide ·','· rang maximum, respect ! 👑','Séance dupliquée le','· répétitions','· secondes'}
SKIP={'Haut du corps','Bas du corps','Tout le corps','Poussée','Tirage','Content-Type','Content-Security-Policy',"script-src 'self'",'AbortError','MacIntel','Escape','Enter','Firefox','Edge','Samsung Internet','Safari','Chrome','Zoom','Notification','Archivo','Inter','Helvetica'}
FRW=re.compile(r"\b(de|la|le|les|des|du|et|ou|en|au|aux|sans|avec|pour|par|sur|un|une|ton|ta|tes|mon|ma|mes)\b")
def is_ui(t):
    if len(t)<2 or not re.search(r'[A-Za-zÀ-ÿ]{2}',t):return False
    if t in SKIP or t in SKIP_FRAG or CODE.search(t) or IGN.search(t):return False
    if re.search(r'gradient\(|rgba?\(|cubic-bezier|sans-serif|system-ui|<<|%PDF|\d(px|s|ms|%)\b',t):return False
    if re.fullmatch(r'[a-z0-9 _-]+',t) and not FRW.search(t):return False  # liste de classes CSS
    if re.fullmatch(r'[a-z][\w-]*',t):return False      # identifiant ou mot isolé en minuscules : vérifié par le parcours
    if re.fullmatch(r'[\w-]+(\s+[\w-]+)*',t) and not re.search(r'[A-ZÀ-ÿ]',t) and ' ' not in t:return False
    return bool(re.search(r'[À-ÿœŒ’]',t) or re.search(r'[A-Za-z]{3,}\s+\S',t) or re.match(r'[A-ZÀ-Ý][a-zà-ÿ]{2,}',t))
# exactement noEmo() de l'appli (10_core6.js) : l'espace avant « ! » part avec l'émoji. v9.3 : cette règle était approchée ici, « Test max enregistré ! »
# passait pour traduit (la clé avait encore son émoji) et restait en français
EMO=re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF\U0001F1E6-\U0001F1FF\u2B50\u2B06\u2194-\u21AA\u231A-\u23FF]|\uFE0F|\u200D')
def no_emo(t):return re.sub(r'\s{2,}',' ',re.sub(r'\s+([!?.,”])',r'\1',EMO.sub('',t))).strip()
def shaped(t,name='Diego'):
    ks=[]
    for nm in (False,True):
        k=t
        if nm:
            if name not in k:continue
            k=k.replace(name,'\x01')
        i=[0]
        def num(m):
            r='{%d}'%i[0];i[0]+=1;return r
        k=re.sub(r'\d+(?:[.,]\d+)?',num,k).replace('\x01','{N0}')
        ks.append(k)
    return ks
def wild_res(D):
    res=[]
    for k in D:
        if '{*}' in k:
            p=re.escape(k).replace(r'\{\*\}',r'([\s\S]+?)')
            p=re.sub(r'\\\{\d+\\\}',r'(\\d+(?:[.,]\\d+)?)',p)
            res.append(re.compile('^'+p+'$'))
    return res
NE={}
def found(t,D,W):
    x=t.strip()
    if id(D) not in NE:NE[id(D)]={no_emo(k) for k in D}   # une seule fois (v9.3 : refait à chaque texte, 38 s perdues)
    ne=NE[id(D)]
    if not x or x in D or x in ne or any(k in D or k in ne for k in shaped(x)):return True
    for r in W:
        m=r.match(x)
        if m and all(found(g,D,W) or not is_ui(g.strip()) for g in m.groups() if not re.fullmatch(r'\d+(?:[.,]\d+)?',g)):return True
    return False
def variants(v):
    if not re.search(r'\{[nkgdts]\}',v):return v.split('|') if '|' in v and '<' not in v else [v]
    out=[]
    for n in ('',' Diego'):
        for k in (1,3):
            x=v.replace('{n}',n)
            for c in 'kgd':x=x.replace('{'+c+'}',str(k))
            x=x.replace('{s}','s' if k>1 else '').replace('{t}','1 h 35')
            out.extend(x.split('|'))
    return list(dict.fromkeys(out))
VUS={}   # tous les textes complets trouvés, pour vrai()
def scan(frag=False):
    en=load_dict();W=wild_res(en);miss={}
    for f in FILES:
        src=open(f,encoding='utf-8').read()
        # v9.0 : zone /*i18n-off*/ … /*i18n-on*/ = chaînes jamais affichées (alias de recherche, par exemple)
        OFF=[(m.start(),src.find('/*i18n-on*/',m.start()) if src.find('/*i18n-on*/',m.start())>=0 else len(src)) for m in re.finditer(re.escape('/*i18n-off*/'),src)]
        for a,b,raw in literals(src):
            if any(x<=a<y for x,y in OFF):continue
            v=unesc(raw)
            j=b
            while j<len(src) and src[j] in ' \t':j+=1
            right=src[j:j+1]=='+' and src[j:j+2]!='++'
            j=a-1
            while j>=0 and src[j] in ' \t':j-=1
            left=j>=0 and src[j]=='+' and src[j-1:j+1]!='++'
            for t,lo,ro in [sg for vv in variants(v) for sg in segments(vv)]:
                tt=t.strip()
                if not is_ui(tt):continue
                isfrag=(lo and left and t[:1] in ' :,') or (ro and right and t[-1:] in ' :,(') or (lo and left and not t[:1].isupper()) or (ro and right)
                if isfrag and not frag:continue
                line=src.count('\n',0,a)+1
                if not isfrag:VUS.setdefault(tt,(f.name,line))
                if found(tt,en,W):continue
                miss.setdefault(tt,[]).append((f.name,line,'morceau' if isfrag else 'complet'))
    # v8.1 : body.html aussi (textes entre balises et attributs), sauf les blocs <script> et <style>
    hb=open(SRC/'body.html',encoding='utf-8').read()
    hb2=re.sub(r'<(script|style)\b[\s\S]*?</\1>',lambda m:'\n'*m.group(0).count('\n'),hb)
    for t,lo,ro in segments(hb2):
        tt=t.strip()
        if not is_ui(tt):continue
        k=hb2.find(t);line=hb2.count('\n',0,k)+1 if k>=0 else 0;VUS.setdefault(tt,('body.html',line))
        if found(tt,en,W):continue
        miss.setdefault(tt,[]).append(('body.html',line,'complet'))
    return miss
MOTS=lambda t:re.findall(r"[^\W\d_]{2,}|\b[àj]\b",t.lower())
def seuls_fr(D):
    """Mots du dictionnaire qu'aucune traduction n'emploie : en voir un dans l'appli en anglais, c'est un texte oublié (« Mar » : mars, en anglais aussi)"""
    return {w for k in D for w in MOTS(k)}-{w for v in D.values() for w in MOTS(v)}-{'mar'}
def ouvrir(u,suite):
    """L'appli elle-même, en anglais : suite(traduire), où traduire(liste) renvoie [[traduction, clé mise en forme, connue sans émoji], …]"""
    from playwright.sync_api import sync_playwright
    import lisible as L
    L.U=u
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=L.CH);c,g=L.ouvre(b,'hiver',lang='en')
        def traduire(T):return [x for k in range(0,len(T),4000) for x in g.evaluate("A=>{const N=dictNE();return A.map(t=>[trS(t),shape(t)[0],N[t]!==undefined])}",T[k:k+4000])]
        try:return suite(traduire)
        finally:b.close()
def vrai(tr):
    """Les textes complets du code que l'appli laisse en français (la règle ci-dessus, found, est une copie : elle peut se tromper)"""
    D=load_dict();T=list(VUS);return [t for t,(v,k,n) in zip(T,tr(T)) if v==t and not n and t not in D and k not in D]
# Phrases dont les trous n'acceptent pas n'importe quoi, ou début d'une phrase finie ailleurs : de vraies phrases, demandées à l'appli elles aussi
EXEMPLES={'# / # # · encore # #':['12 / 20 rép. · encore 8 rép.','60 / 80 kg · encore 20 kg'],'# / # # · encore # # · J-#':['12 / 20 rép. · encore 8 rép. · J-5'],
 '# / # # · encore # # · échéance passée':['12 / 20 rép. · encore 8 rép. · échéance passée'],"# / # # · encore # # · échéance aujourd'hui":["12 / 20 rép. · encore 8 rép. · échéance aujourd'hui"],
 '# kg de lest':['+5 kg de lest par rapport à la dernière fois','−2.5 kg de lest par rapport à la dernière fois'],'Ton mois ##':['Ton mois de December',"Ton mois d'April"],'Bras — / — cm':['Bras 36 / 37 cm','Bras — / 37 cm'],
 'comparé # (#)':["comparé au mois d'avant (12 rép.)","comparé aux 3 mois d'avant (12 rép.)","comparé aux 6 mois d'avant (60 kg)","comparé à l'année d'avant (12 rép.)"],
 'Aucune voix # sur cet appareil : seul le bip sera joué.':['Aucune voix anglaise sur cet appareil : seul le bip sera joué.'],'Défi lancé : # 💪':['Défi lancé : 300 tractions 💪','Défi lancé : 12 séances 💪','Défi lancé : 300 curl haltères 💪','Défi lancé : 40 secondes de l-sit 💪','Défi lancé : 1 h 30 💪'],'# : options':['Squat · série 1 : options'],
 **{t+' #':[t+' Touche le texte, puis le micro de ton clavier : ça marche pareil.'] for t in ('Pas de réseau pour écouter.','Micro non autorisé.',"L'écoute ne marche pas ici.")},
 '# exercice · # série · # soulevés · #':['1 exercice · 1 série · 850 kg soulevés · 45 min'],'# exercices · # séries · # soulevés · #':['4 exercices · 12 séries · 2,350 kg soulevés · 1 h 10'],
 'Séance #':['Séance A'],'Pyramide ·':['Pyramide · Marche 3/9'],'pareil':['pareil que la dernière fois'],
 '# (meilleurs de la période).':['Curl (G) : 4 rép. ; Curl (D) : 8 rép. (meilleurs de la période).']}
PONCT=re.compile(r'\s[:;!?](?=\s|$)|[«»]')   # ponctuation à la française : rien de tel ne doit rester en anglais
VALEURS=['7','7','7','1','+2','Dips','Dips','3 March 2026','December','Diego','10:45','10:45:30','12 rép.','60 kg','850 kg','45 min','14 j','Hiver','4.5']
def phrases(tr):
    """Les phrases composées (phrases.js) : celles qui gardent un mot seulement français quoi qu'on mette dans leurs trous. {phrase : (fichier, ligne)}"""
    import subprocess,random
    D=load_dict();fr=seuls_fr(D);Q={};Z={}
    for f,l,P in json.loads(subprocess.run(['node',str(Path(__file__).with_name('phrases.js'))],capture_output=True,text=True,check=True).stdout):
        for t,_,_ in segments(''.join({1:'\1',2:'\2'}.get(x,x) if isinstance(x,int) else x for x in P)):
            t=re.sub('(?<=[\\w.!?)])\1$','',t.strip())   # trou collé à la fin d'un mot : un « s », un bouton
            if len(t)<500 and not CODE.search(t.replace('\1','7')) and not re.search(r'\w="|\bT[fjd]\b|\.(pdf|csv)$|^[a-z0-9\1]+(-[a-z0-9\1]*)+$',t):
                if any(w in fr for w in MOTS(t)):Q.setdefault(t,(f,l))
                elif MOTS(t) and PONCT.search(t) and D.get(t)!=t:Z.setdefault(t,(f,l))   # mots communs aux deux langues (« Format : Dips ») : seule la ponctuation trahit une phrase oubliée
    def reste(E):
        """E : {phrase : exemples} ; celles dont aucun exemple n'est entièrement traduit"""
        T=[x for t in E for x in E[t]];V=iter(tr(T));return [t for t in E if all([any(w in fr for w in MOTS(next(V)[0])) for _ in E[t]])]
    def remplir(t,val):
        k=[-1]
        def f(m):k[0]+=1;return val(k[0])
        return re.sub('\1',f,t).replace('\2','Zorp')
    a=[('7','7'),('Dips','Dips'),('Dips','7'),('7','Dips'),('12 March','12 March'),('7','12 March'),('45 min','45 min')]
    B=reste({t:[remplir(t,lambda k:x if k==0 else y) for x,y in a] if '\1' in t else [remplir(t,str)] for t in Q});h=random.Random(1)
    B=reste({t:[remplir(t,lambda k:h.choice(VALEURS)) for _ in range(1000)] for t in B if '\1' in t})+[t for t in B if '\1' not in t];n=lambda t:t.replace('\1','#').replace('\2','§')
    E=[(t,x) for t in Z for x in EXEMPLES.get(n(t)) or [remplir(t,lambda k:v) for v in ('Développé militaire','7','Diego','12 March')]];C={t for (t,_),r in zip(E,tr([x for _,x in E])) if PONCT.search(r[0])};Q.update(Z)
    return len(Q),{n(t):Q[t] for t in [t for t in B if n(t) not in EXEMPLES or reste({x:[x] for x in EXEMPLES[n(t)]})]+sorted(C)}
MOIS='janvier février mars avril mai juin juillet août septembre octobre novembre décembre janv févr avr juil sept oct nov déc lundi mardi mercredi jeudi vendredi samedi dimanche lun mar mer jeu ven sam dim'.split()
def impossibles(D):
    """Clé à trous qui garde un chiffre, un mois ou un jour en toutes lettres : le texte affiché est d'abord mis en forme ({0}, {M0}, {D0}),
    la phrase resterait donc en français (v9.3, trouvé par le robot : « Fréquence : … 3 jours par semaine ou plus »)."""
    out=[]
    for k in D:
        nu=re.sub(r'\{[A-Z]?\d*\*?\}',' ',k)
        if nu!=k and (re.search(r'\d',nu) or any(m.lower() in MOIS for m in re.findall(r'[^\W\d_]+',nu))):out.append(k)
    return out
if __name__=='__main__':
    frag='--frag' in sys.argv
    miss=scan(frag);IMP=impossibles(load_dict())
    if IMP:
        print('== Clés de traduction impossibles',len(IMP))
        for k in IMP:print('  %r'%k)
    full={k:v for k,v in miss.items() if any(x[2]=='complet' for x in v)}
    part={k:v for k,v in miss.items() if k not in full}
    for title,grp in (('Textes complets sans traduction',full),('Morceaux de phrase (collés à une variable)',part)):
        if not grp:continue
        print('==',title,len(grp))
        for k,v in sorted(grp.items(),key=lambda x:(x[1][0][0],x[1][0][1])):print('  %s:%d  %r'%(v[0][0],v[0][1],k))
    RESTE=[]
    if os.environ.get('CARNET'):
        V,(NP,PH)=ouvrir(os.environ['CARNET'],lambda tr:(vrai(tr),phrases(tr)));RESTE=[(*VUS[t],t) for t in V if t not in miss]+[(*PH[t],t) for t in PH if t not in miss]
        print(len(VUS),'textes et',NP,'phrases composées demandés à l\'appli')
        if RESTE:
            print('== Textes que l\'appli laisse en français',len(RESTE))
            for x in RESTE:print('  %s:%d  %r'%x)
    if '--json' in sys.argv:
        out=sys.argv[sys.argv.index('--json')+1];json.dump({k:'' for k in miss},open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print('total',len(miss)+len(IMP)+len(RESTE))
