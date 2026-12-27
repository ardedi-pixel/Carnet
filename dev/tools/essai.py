# Version d'essai (v9.1, décision du propriétaire du 2026-12-13 : « Version d'essai ») :
#   python3 dev/tools/essai.py N [9.1.0] -> écrit essai/ à partir de l'index.html construit (N = numéro de l'essai : 1, 2, 3…)
# Copie de l'appli à l'adresse …/Carnet/essai/, pour tester sur de vrais téléphones avant de publier pour tout le monde.
#   - données séparées : toutes les clés de stockage « carnet-… » deviennent « carnet-essai-… » (localStorage, IndexedDB,
#     caches) ; les vraies données de …/Carnet/ ne sont ni lues ni modifiées. Les noms de fichiers exportés et l'identifiant
#     des sauvegardes (« carnet-de-seances ») ne changent pas : une sauvegarde de l'appli normale s'importe dans l'essai.
#   - son propre service worker (portée …/Carnet/essai/, caches « carnet-essai-… » seulement), son manifeste
#     (nom « Carnet essai »), son version.json (mise à jour proposée à chaque nouvel essai).
#   - un bandeau « ESSAI » toujours visible.
# Rien n'est modifié à la racine (appli publiée).
#   python3 dev/tools/essai.py fin -> l'essai est terminé : il ne reste qu'une page, qui mène à l'appli et rend ce qui a été noté dans l'essai
import re,json,sys,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'essai'
# Dossier simplement supprimé : un téléphone qui avait installé l'essai tombait sur « 404 », avec ses séances enfermées dedans.
FIN='''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline';script-src 'unsafe-inline';base-uri 'none';form-action 'none'">
<meta name="robots" content="noindex"><meta name="theme-color" content="#0b0b0c"><title>Carnet : essai terminé</title>
<style>html{background:#0b0b0c;color:#f4f4f5;font:17px/1.5 system-ui,-apple-system,sans-serif}
body{margin:0;min-height:100vh;min-height:100dvh;box-sizing:border-box;display:grid;place-items:center;padding:max(24px,env(safe-area-inset-top)) 24px max(24px,env(safe-area-inset-bottom))}
main{max-width:22em}h1{font-size:1.6em;line-height:1.2;margin:0 0 .4em}p{margin:0 0 1.2em;color:#c9c9cf}
a,button{display:block;width:100%;box-sizing:border-box;margin:0 0 12px;padding:14px 18px;border:0;border-radius:14px;background:#e6ff1a;color:#111;font:inherit;font-weight:700;text-align:center;text-decoration:none;cursor:pointer}
[hidden]{display:none}button~a{background:#26262a;color:#f4f4f5}button[hidden]~a{background:#e6ff1a;color:#111}</style></head>
<body><main><h1>L'essai est terminé</h1><p id="t">La vraie appli est plus récente et plus complète.</p>
<button type="button" id="s" hidden>Enregistrer mes données</button><a href="../">Ouvrir Carnet</a></main>
<script>/* page produite par dev/tools/essai.py ; rien n'est effacé ici : les données de l'essai restent sur le téléphone */
(()=>{const $=i=>document.getElementById(i),seul=navigator.standalone===true||matchMedia('(display-mode:standalone)').matches;let raw='',d=null;
try{raw=localStorage.getItem('carnet-essai-seances')||'';d=JSON.parse(raw||'null')}catch(e){}
if(!raw){ /* rien à garder : la copie hors ligne de l'essai s'en va, et on va directement dans l'appli */
  const S=navigator.serviceWorker;if(S)S.getRegistrations().then(L=>L.forEach(r=>{if(/\\/essai\\/$/.test(r.scope))r.unregister()})).catch(()=>{});
  if(window.caches)caches.keys().then(L=>L.forEach(k=>{if(k.startsWith('carnet-essai-'))caches.delete(k)})).catch(()=>{});
  if(seul)$('t').textContent+=" Tu peux retirer cette icône de ton écran d'accueil.";else location.replace('../');return}
const n=d&&Array.isArray(d.sessions)?d.sessions.length:0;
$('t').textContent=(n?'Tu y as noté '+n+(n>1?' séances':' séance')+'.':'Ce que tu y as noté est toujours là.')+' Enregistre le fichier, puis dans Carnet : Réglages, Mes données, Importer.';$('s').hidden=false;
$('s').onclick=async()=>{const nom='carnet-sauvegarde-essai.json',b=new Blob([d?JSON.stringify({app:'carnet-de-seances',format:1,exported:new Date().toISOString(),appV:'9.1.0-essai',data:d}):raw],{type:'application/json'});
  try{const f=new File([b],nom,{type:b.type});if(navigator.canShare&&navigator.canShare({files:[f]})){await navigator.share({files:[f],title:nom});return}}catch(e){if(e&&e.name==='AbortError')return}
  const u=URL.createObjectURL(b),a=document.createElement('a');a.href=u;a.download=nom;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),5000)}})()</script></body></html>
'''
if sys.argv[1:]==['fin']:
    for f in OUT.glob('*'):f.unlink()
    OUT.mkdir(exist_ok=True);(OUT/'index.html').write_text(FIN,encoding='utf-8');print('essai terminé : il ne reste que essai/index.html');sys.exit()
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
