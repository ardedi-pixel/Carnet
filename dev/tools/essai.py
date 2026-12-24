# Version d'essai (v9.1, décision de Diego du 2026-12-13 : « Version d'essai ») :
#   python3 dev/tools/essai.py N [9.1.0] -> écrit essai/ à partir de l'index.html construit (N = numéro de l'essai : 1, 2, 3…)
# Copie de l'appli à l'adresse …/Carnet/essai/, pour tester sur de vrais téléphones avant de publier pour tout le monde.
#   - données séparées : toutes les clés de stockage « carnet-… » deviennent « carnet-essai-… » (localStorage, IndexedDB,
#     caches) ; les vraies données de …/Carnet/ ne sont ni lues ni modifiées. Les noms de fichiers exportés et l'identifiant
#     des sauvegardes (« carnet-de-seances ») ne changent pas : une sauvegarde de l'appli normale s'importe dans l'essai.
#   - son propre service worker (portée …/Carnet/essai/, caches « carnet-essai-… » seulement), son manifeste
#     (nom « Carnet essai »), son version.json (mise à jour proposée à chaque nouvel essai).
#   - un bandeau « ESSAI » toujours visible.
# Rien n'est modifié à la racine (appli publiée).
import re,json,sys,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'essai'
n=int(sys.argv[1]) if len(sys.argv)>1 else 1
html=(ROOT/'index.html').read_text(encoding='utf-8')
m=re.search(r"const APP_V='([^']+)'",html);base=m.group(1);V='%s-essai.%d'%(sys.argv[2] if len(sys.argv)>2 else base,n)
# 1. stockage séparé (pas les noms de fichiers ni l'identifiant des sauvegardes)
html,k=re.subn(r"""(['"`])carnet-(?!de-seances|seances-|sauvegarde-|rapport-|bilan-|essai-)""",r"\1carnet-essai-",html)
# « Supprimer toutes mes données » : les clés de l'essai seulement (v9.3 : il effaçait aussi celles de la vraie appli)
html,w=re.subn(r'/\^carnet/i','/^carnet-essai-/i',html);assert w==1 and not re.search(r'/\^carnet(?!-essai-)',html),'suppression : clés de la vraie appli visées'
# 2. images, polices et icônes : celles de l'appli, un dossier au-dessus
html,a=re.subn(r"""(["'(])(fonts/|icon-|apple-touch-icon|splash-|preview\.webp|sc-(?:plus|emom|pyr)\.png|screen-\d)""",r"\1../\2",html)
# 3. version propre à l'essai (APP_V) : la mise à jour est proposée à chaque nouvel essai
html=html.replace("const APP_V='%s'"%base,"const APP_V='%s'"%V)
# 4. titre et bandeau
html=re.sub(r'<title>([^<]*)</title>',r'<title>ESSAI · \1</title>',html,count=1)
html=re.sub(r'(<meta name="apple-mobile-web-app-title" content=")[^"]*"',r'\1Carnet essai"',html)
BAN=('<div id="essai9" aria-label="Version d\'essai : données séparées de l\'appli normale">ESSAI · données séparées</div>'
     '<style>#essai9{position:fixed;left:50%;top:calc(env(safe-area-inset-top,0px) + 2px);transform:translateX(-50%);z-index:2147483000;'
     'pointer-events:none;background:#ff5a1f;color:#111;font:800 11px/1 system-ui,sans-serif;letter-spacing:.06em;padding:4px 10px;border-radius:99px;'
     'box-shadow:0 2px 8px rgba(0,0,0,.35)}</style>')
html=re.sub(r'(<body[^>]*>)',lambda mm:mm.group(1)+BAN,html,count=1)
OUT.mkdir(exist_ok=True)
(OUT/'index.html').write_text(html,encoding='utf-8')
# 5. manifestes : nom, portée et icônes de l'essai
for f in ROOT.glob('manifest*.webmanifest'):
    j=json.loads(f.read_text(encoding='utf-8'))
    j['name']='Carnet essai';j['short_name']='Carnet essai';j['id']='./';j['start_url']='./';j['scope']='./'
    for key in ('icons','screenshots'):
        for it in j.get(key,[]):it['src']='../'+it['src'].lstrip('./')
    for sc in j.get('shortcuts',[]):
        for it in sc.get('icons',[]):it['src']='../'+it['src'].lstrip('./')
    (OUT/f.name).write_text(json.dumps(j,ensure_ascii=False),encoding='utf-8')
# 6. service worker de l'essai
sw=(ROOT/'sw.js').read_text(encoding='utf-8')
sw=re.sub(r"const C='[^']+'","const C='carnet-essai-v%s'"%V.replace('.','-'),sw,count=1)
sw=re.sub(r"'\./(fonts/|icon-|apple-touch-icon)",r"'../\1",sw)
sw=sw.replace("k.filter(x=>x!==C&&x!=='carnet-ics')","k.filter(x=>x.startsWith('carnet-essai-')&&x!==C&&x!=='carnet-essai-ics')").replace("k.filter(x=>x!==C&&x.startsWith('carnet-v'))","k.filter(x=>x.startsWith('carnet-essai-')&&x!==C&&x!=='carnet-essai-ics')")
sw=sw.replace("'carnet-ics'","'carnet-essai-ics'").replace("'carnet-sw'","'carnet-essai-sw'")
assert "startsWith('carnet-essai-')" in sw,'filtre des caches non remplacé'
(OUT/'sw.js').write_text(sw,encoding='utf-8')
(OUT/'version.json').write_text(json.dumps({'v':V}),encoding='utf-8')
(OUT/'LISEZMOI.txt').write_text('Version d\'essai de Carnet (%s), produite par dev/tools/essai.py : ne pas modifier à la main.\n'%V,encoding='utf-8')
print('essai %s · %d clés de stockage renommées · %d chemins de fichiers'%(V,k,a))
