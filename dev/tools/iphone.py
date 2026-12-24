#!/usr/bin/env python3
"""iPhone : aucun Safari n'est disponible ici, alors le code lui-même est vérifié : rien que Safari ne connaisse pas.
  python3 dev/tools/iphone.py
Version la plus ancienne visée : iOS 16.2 (décembre 2022, iPhone 8 et suivants), à cause des mélanges de couleurs (color-mix).
Une fonction plus récente, ou absente de Safari, est acceptée si le code vérifie d'abord qu'elle existe.
SANS (utilisé par robot.py --tel iphone) retire du navigateur simulé ce qu'un iPhone n'a pas : une fonction appelée sans vérifier se voit tout de suite.
Ne remplace pas un essai sur un vrai iPhone : le dessin, le clavier et les gestes de Safari ne sont pas simulés."""
import re,sys,os
RAC=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
# ce qu'un iPhone n'a pas (ou pas avant la version indiquée, ou seulement dans l'appli installée)
ABSENT={'window':['Notification','PushManager','CompressionStream','DecompressionStream','OffscreenCanvas','requestIdleCallback','cancelIdleCallback','BeforeInstallPromptEvent','showSaveFilePicker','showOpenFilePicker','showDirectoryPicker','EyeDropper','BarcodeDetector','launchQueue','scheduler','trustedTypes','navigation','documentPictureInPicture','Highlight','IdleDetector','NDEFReader'],
 'navigator':['vibrate','wakeLock','userAgentData','connection','getBattery','setAppBadge','clearAppBadge','keyboard','virtualKeyboard','windowControlsOverlay','usb','bluetooth','serial','hid','presentation','scheduling','deviceMemory','getInstalledRelatedApps','contacts'],
 'Element.prototype':['requestFullscreen','checkVisibility','showPopover','hidePopover','togglePopover'],'Document.prototype':['startViewTransition','exitFullscreen'],'ScreenOrientation.prototype':['lock'],'HTMLInputElement.prototype':['showPicker'],'HTMLSelectElement.prototype':['showPicker'],
 'Object':['groupBy'],'Map':['groupBy'],'Promise':['withResolvers','try'],'Array':['fromAsync'],'URL':['canParse','parse'],'AbortSignal':['any'],'RegExp':['escape'],'String.prototype':['isWellFormed','toWellFormed'],'Set.prototype':['union','intersection','difference','symmetricDifference','isSubsetOf','isSupersetOf','isDisjointFrom'],'Intl':['DurationFormat']}
SANS="(()=>{window.__voir=Element.prototype.checkVisibility;const A=%s;for(const k in A){let o;try{o=k.split('.').reduce((a,x)=>a[x],window)}catch(e){continue}if(!o)continue;for(const n of A[k])for(let p=o;p&&p!==Object.prototype;p=Object.getPrototypeOf(p))try{delete p[n]}catch(e){}}})();"%repr(ABSENT)
# écriture que Safari ne sait pas lire : toute l'appli s'arrêterait
ECRIT={r'\(\?<[=!]':'recherche arrière dans une expression régulière (iOS 16.4)',r'\bstatic\s*\{':'bloc static (iOS 16.4)',r'/[dgimsuy]*v[dgimsuy]*(?=\.(?:test|exec)\b|\s*[,;)\]])(?<=[^\w\s<>/]/v)':'drapeau v (iOS 17)',r'\bawait\s+using\b':'using',r'\bimport\s*\([^)]*,\s*\{\s*with':'import with'}
# style : préfixe obligatoire, ou valeur inconnue qui ferait tomber toute la règle
PREF={'backdrop-filter':'iOS 18','user-select':'toujours','text-size-adjust':'toujours','hyphens':'iOS 17','box-decoration-break':'toujours'}
CSS={r'[{;}]\s*&|\{[^{}]*;\s*&':'règles imbriquées (iOS 16.5)',r'light-dark\(':'light-dark() (iOS 17.5)',r'(?<![-\w])linear\(':'courbe linear() (iOS 17.2)',r'@starting-style|transition-behavior|interpolate-size|calc-size\(':'transitions récentes (iOS 17.5 ou jamais)',r'animation-timeline|view-timeline|scroll-timeline':'animation liée au défilement (iOS 26)',r'(?:rgb|hsl|oklch|lab|lch|oklab)a?\(\s*from\b':'couleur relative (iOS 16.4)',r'@property\b':'@property (iOS 16.4)',r'anchor\(|anchor-name|position-area':'ancres (iOS 26)',r'field-sizing':'field-sizing (absent)',r'@scope\b':'@scope (iOS 17.4)',r':user-(?:in)?valid':':user-valid (iOS 16.5)'}
def controle(h):
    P=[];css=re.sub(r'/\*.*?\*/','','\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',h,re.S)),flags=re.S);js='\n'.join(re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',h,re.S));js=re.sub(r'(?<![\w\'"])/\*.*?\*/','',js,flags=re.S);vu=0   # sans les commentaires
    ou=lambda s,m:s[max(0,m.start()-30):m.end()+30].replace('\n',' ')
    for r,n in ECRIT.items():
        for m in re.finditer(r,js):P.append('%s : …%s…'%(n,ou(js,m)))
    for o,N in ABSENT.items():
        for n in N:
            if o in('window','navigator'):
                pre=r'(?<![\w$.\'"-])(?:window\.)?' if o=='window' else r'navigator\.'
                L=[m for m in re.finditer(pre+re.escape(n)+(r'(?=\s*[.(;,)])' if o=='window' else r'(?![\w$\'":-])'),js) if n not in('navigation','scheduler') or m[0].startswith('window.')]   # « navigation » est aussi un mot des textes
                if not L:continue
                vu+=1;garde=re.search(r"['\"]%s['\"]\s+in\s+%s|(?:window|navigator)\.%s\s*(?:&&|\)|\?|;)|typeof\s+%s|!\s*(?:window|navigator)\.%s"%(n,o,n,n,n),js)
                if not garde and n!='DecompressionStream':P.append(   # va avec CompressionStream : sans elle, rien n'est jamais compressé
                    '%s.%s utilisé sans vérifier qu\'il existe : …%s…'%(o,n,ou(js,L[0])))
            else:
                if n in('parse','any','try','lock','escape','difference','union','intersection'):pat=(r'\b%s\.%s\('%(o,n)) if '.' not in o else r'(?!)'
                else:pat=(r'\b%s\.%s\b'%(o,n)) if '.' not in o else r'\.%s\b'%n
                for m in re.finditer(pat,js):
                    if not re.search(r'\.%s\s*(?:&&|\?|\))|[\'"]%s[\'"]\s+in'%(n,n),js):P.append('%s.%s absent des iPhone un peu anciens : …%s…'%(o,n,ou(js,m)));break
    for r,n in CSS.items():
        for m in re.finditer(r,css):P.append('style : %s : …%s…'%(n,ou(css,m)))
    for p,n in PREF.items():
        for m in re.finditer(r'\{([^{}]*)\}',css):
            d=m[1]
            if re.search(r'(?<![\w-])%s\s*:'%p,d) and not re.search(r'-webkit-%s\s*:'%p,d):P.append('style : -webkit-%s manque (%s) : …%s…'%(p,n,css[max(0,m.start()-40):m.start()].strip()[-40:]))
    # hauteur d'écran : dans Safari, 100vh compte la place cachée derrière la barre d'adresse ; dvh (iOS 15.4) suit ce qui est vraiment visible
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}',css):
        if re.search(r'(?<![\w-])(?:max-)?height\s*:\s*(?:calc\(\s*)?(?:[89]\d|100)vh',m[2]) and 'dvh' not in m[2] and not re.search(r'#fx7|#detail',m[1]):P.append('hauteur en vh sans dvh (dépasse sous la barre de Safari) : '+m[1].strip()[-60:])   # exceptions : décor de fond, colonne d'ordinateur
    # champ de saisie sous 16 px : l'iPhone zoome tout seul quand on le touche (en petit texte, 83_v85.css remet --fs à 1 dans les champs)
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}',css):
        if not any(re.search(r'(?:^|[\s>+~])(?:input|select|textarea)(?!\w)[^\s>+~]*$',x.strip()) and not re.search(r'type=["\']?(?:checkbox|radio|range|file|color)|::|(?<!-)placeholder',x) for x in m[1].split(',')):continue
        v=re.findall(r'(?<![\w-])font(?:-size)?\s*:\s*([^;]+)',m[2])
        if not v or 'max(16px' in v[-1] or m[1].strip()=='button,input':continue   # remise à zéro, corrigée ensuite par la règle générale des champs
        n=re.search(r'([\d.]+)px',v[-1])
        if (n and float(n[1])<16) or (not n and 'inherit' in v[-1]):P.append('champ sous 16 px (la page zoome) : %s {%s}'%(m[1].strip()[-50:],v[-1][:40]))
    # texte sous 11 px : trop petit sur un téléphone. À part : les épingles de la veste (leur nom est écrit dessous) et les dessins, agrandis avec l'image
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}',css):
        for v in re.findall(r'(?<![\w-])font(?:-size)?\s*:\s*([^;]+)',m[2]):
            n=re.search(r'(?<![\w.])([\d.]+)px',v)
            if n and 0<float(n[1])<11 and not re.search(r'\.pin(?![\w-])|\btext(?![\w-])',m[1]):P.append('texte sous 11 px : %s {%s}'%(m[1].strip()[-50:],v[:40]))
    for x,n in (('viewport-fit=cover','bords de l\'écran'),('apple-mobile-web-app-capable','plein écran'),('rel="apple-touch-icon"','icône')):
        if x not in h:P.append('réglage iPhone absent : '+n)
    if js.count('Notification')and re.search(r'(?<![\w$.\'"])Notification\.requestPermission\(\s*[^)\s]',js):P.append('requestPermission avec fonction de retour')
    return P,vu
if __name__=='__main__':
    P,n=controle(open(os.path.join(RAC,'index.html'),encoding='utf-8').read())
    for x in P:print(' ✗',x)
    print('IPHONE : %d fonction(s) absentes de certains iPhone, toutes vérifiées avant usage, écriture et styles compris par iOS 16.2'%n if not P else 'IPHONE : %d problème(s)'%len(P));sys.exit(1 if P else 0)
