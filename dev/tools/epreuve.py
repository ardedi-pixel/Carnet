#!/usr/bin/env python3
"""Le contrôle qualité est-il fiable ? Chaque contrôle reçoit une version de l'appli abîmée exprès et doit la refuser, pour la bonne raison.
  python3 dev/tools/epreuve.py                les contrôles rapides (environ 1 min)
  python3 dev/tools/epreuve.py lisible robot  ceux-là (les longs : majour chiffres abime vitesse lisible images robot mobile regressions)
À refaire quand un outil de contrôle change. Tout se passe dans une copie temporaire : le projet n'est jamais touché."""
import os,sys,re,shutil,subprocess,tempfile,time
from concurrent.futures import ThreadPoolExecutor
RAC=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
J='dev/src/js/'
# contrôle, ce qui est abîmé, fichier, texte d'origine, texte abîmé, ce que le refus doit dire (précis : ce défaut-là et pas un autre)
CAS=[
 ('construit','index.html retouché à la main','index.html','</body>','<!-- à la main --></body>','ne correspond pas'),
 ('code','un nom qui n\'existe pas','dev/src/app.js',"const APP_V='","function epreuveX(){return nomInconnu(1)}\nconst APP_V='",'nomInconnu'),
 ('code','une fonction qui ne sert plus','dev/src/app.js',"const APP_V='","function epreuveX(){return 1}\nconst APP_V='",'epreuveX'),
 ('code','un bouton que rien n\'écoute',J+'70_prog.mjs','data-stf="open"','data-epreuve="1" data-stf="open"','data-epreuve'),
 ('version','cache hors ligne d\'une autre version','sw.js',"const C='carnet-v","const C='carnet-v0-",'cache 0'),
 ('textes','une traduction oubliée',J+'94_dict.js','"Comment c\'était ?": "How was it?",','','total 1'),
 ('iphone','une écriture que Safari ne sait pas lire','dev/src/app.js','const buzz=p=>{','const sg=/(?<=a)b/;const buzz=p=>{if(sg.test(p))return;','recherche arrière'),
 ('iphone','une fonction absente de Safari, sans vérifier','dev/src/app.js','const buzz=p=>{','const buzz=p=>{requestIdleCallback(()=>{});','requestIdleCallback'),
 ('iphone','un préfixe oublié','dev/src/css/90_v93.css','','\n.gr9r{user-select:none}','-webkit-user-select'),
 ('iphone','un champ de saisie trop petit : l\'iPhone zoome','dev/src/css/73_v75.css','font:inherit;font-size:max(16px,1em);max-width:150px','font:inherit;max-width:150px','champ sous 16 px'),
 ('iphone','un texte de 9 px','dev/src/css/90_v93.css','','\n.gr9r{font-size:9px}','texte sous 11 px'),
 ('iphone','une fenêtre plus haute que la partie visible de Safari','dev/src/style.css','max-height:92vh;max-height:92dvh;','max-height:92vh;','hauteur en vh'),
 ('textes','une clé de traduction qui ne peut jamais servir',J+'94_dict.js','{*} {0} jours par semaine ou plus','{*} 3 jours par semaine ou plus','total'),
 ('style','une règle de style morte','dev/src/style.css','','\n.jamaisvu{color:red}','jamaisvu'),
 ('securite','un script extérieur','dev/src/head.html','</title>','</title><script src="https://exemple.org/x.js"></script>','exemple.org'),
 ('securite','une image extérieure','dev/src/body.html','<main','<img src="//exemple.org/x.png" alt=""><main','exemple.org'),
 ('securite','une protection affaiblie','dev/src/head.html',"connect-src 'self'","connect-src 'self' https://exemple.org",'CSP'),
 ('securite','une adresse e-mail publiée','dev/PLAN.md','# ','# quelquun'+'@'+'gmail.com ','adresse e-mail'),
 ('securite','une clé publiée','dev/PLAN.md','# ','# ghp'+'_'+'A1b2C3d4E5f6G7h8 ','clé secrète'),
 ('securite','les notes de projet servies comme pages web','_config.yml','  - dev/\n','','pages web : dev/'),
 ('surete','deux fenêtres qui s\'écrasent',J+'14_sur.mjs','export function revJoin(){','export function revJoin(){if(1)return false;','deux fenêtres'),
 ('surete','des données illisibles écrasées',J+'14_sur.mjs','export function abimeKeep(raw){','export function abimeKeep(raw){if(1)return;','illisible'),
 ('surete','des données effacées qui reviennent',J+'16_priv.mjs',"localStorage.setItem('carnet-gen',Math.random().toString(36).slice(2))",'0','dormait'),
 ('surete','les sauvegardes automatiques arrêtées par une coupure',J+'15_backup.js','if(re||window.CARNET_WIPED)throw e;','throw e;','coupée'),
 ('surete','une version d\'essai qui efface la vraie appli','essai/index.html','/^carnet-essai-/i','/^carnet/i','version d\'essai'),
 ('surete','un test sauté sans le dire','dev/tools/surete.py',"def ok(c,t,x=''):R.append(","def ok(c,t,x=''):\n    if len(R)>20:return\n    R.append(",'n\'a pas tourné'),
 ('majour','une donnée oubliée à la mise à jour',J+'10_core6.js','function v6Load(){','function v6Load(){delete S.tests;','donnée'),
 ('majour','une copie hors ligne incomplète','sw.js',"'./index.html',","'./absent.html',",'hors ligne'),
 ('chiffres','les échauffements comptés comme de vraies séries',J+'67_plan.js',"const W=p.sets.filter(z=>z&&z.t!=='w');",'const W=p.sets;','affiché'),
 ('chiffres','une période décalée d\'un jour',J+'70_prog.mjs','from:n?key(add(T,-n+1))','from:n?key(add(T,-n))','affiché'),
 ('abime','des données abîmées plus réparées',J+'11_valid.mjs','export function dataFix(){','export function dataFix(){if(1)return;','TypeError'),
 ('vitesse','un décor qui ne s\'arrête jamais',J+'10_core6.js','&&Date.now()<AMB.fin','','repos'),
 ('vitesse','un écran lent',J+'70_prog.mjs','export function renderStatsPage(){','export function renderStatsPage(){for(const t=performance.now();performance.now()-t<350;);','stats'),
 ('lisible','un texte trop pâle','dev/src/css/90_v93.css','','\n.rw9b small{opacity:.3}','× 0.30'),
 ('lisible','un bouton qui sort de sa carte','dev/src/css/90_v93.css','','\n.acts{flex-wrap:nowrap!important}.acts .btn{white-space:nowrap!important;min-width:260px!important}','bouton hors de sa carte'),
 ('lisible','un titre d\'écran coupé par « … »','dev/src/app.js','if(w>l+.05)h.style','if(w>l+9e9)h.style','titre tronqué'),
 ('lisible','un mot coupé en deux en grand texte','dev/src/css/90_v93.css','','\n.rw9n{max-width:52px}','mot coupé'),
 ('lisible','un texte illisible dans un écran rare (nouvelle version)','dev/src/style.css','.upd button{border:0;background:var(--on-lead,#101010);color:var(--lead);','.upd button{border:0;background:#101010;color:var(--hi);','bouton « Mettre à jour » confondu'),
 ('lisible','un bouton noir sur fond noir (minuteur, thème Minimal)','dev/src/css/64_v62.css','--lead:var(--lead-dk);--acct','--acct','bouton « Terminer le repos » confondu'),
 ('lisible','un champ laissé avec le style du navigateur','dev/src/css/90_v93.css','','\n#fNote{border:2px inset gray!important}','fNote'),
 ('images','le personnage dessiné par-dessus les chiffres du mois',J+'85_share6.js','sz=Math.min(560,H-106-y-ht)','sz=900','caché par un autre dessin'),
 ('images','les couleurs brutes du thème sur les images partagées',J+'85_share6.js','at:chFit(a,fonds,!L),','at:a,','peu lisible'),
 ('robot','un bouton qui plante',J+'70_prog.mjs',"const d=b.dataset;","const d=b.dataset;if(d.evo)throw new Error('panne exprès');",'panne exprès'),
 ('robot','un écran trop large seulement sur le plus petit téléphone','dev/src/css/90_v93.css','','\n@media(max-width:330px){.gr9r{min-width:420px}}','largeur 320 px'),
 ('robot','un texte trop pâle dans une feuille ouverte','dev/src/css/90_v93.css','','\n.box .gr9r{opacity:.25}','lisibilité'),
 ('robot','un champ trop petit pour un iPhone','dev/src/css/90_v93.css','','\n#cPerf .s9r input{font-size:12px!important}','champ de 12'),
 ('robot','une ligne à toucher que Safari ignore',J+'70_prog.mjs',"'<div class=\"rw9\">'+shown.map(","'<div class=\"rw9\"><p data-fx=\"Dips\">Dips</p>'+shown.map(",'toucher ignoré par Safari'),
 ('mobile','le test max rouvre le clavier',J+'72_tests.mjs',"if(b.dataset.tstv){sel=b.dataset.tstv;","if(b.dataset.tstv){sel=b.dataset.tstv;ed=true;renderTests();document.querySelector('[data-tst]').focus();return;",'clavier'),
 ('regressions','un programme dont les jours changent sans que le calendrier suive',J+'67_plan.js','function plRegen(p){','function plRegen(p){if(1)return;','jour habituel changé'),
 ('regressions','un programme dont les exercices changent sans que les séances prévues suivent',J+'67_plan.js','function plFresh(pid){','function plFresh(pid){if(1)return 0;','suivent la modification'),
]
# contrôles d'affichage, longs : tous leurs défauts dans une même version abîmée, un seul passage de l'outil, et chaque défaut doit être vu
GROUPE={'lisible':[],'images':[],'robot':'--n 4 --jeu moyen --partage 1 --tel iphone --contraste 6 --tailles 1 --graine 7 stats records nouvelle programmes'.split()}
RAPIDES=['construit','code','iphone','version','textes','style','securite','surete']
def copie(d,k):
    L=subprocess.run(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=RAC,capture_output=True,text=True,check=True).stdout.split('\0')
    for f in L:
        if not f or f.startswith(('graphify-out/','dev/brain/','dev/graph/')) or not os.path.isfile(os.path.join(RAC,f)):continue
        t=os.path.join(d,f);os.makedirs(os.path.dirname(t),exist_ok=True);shutil.copy2(os.path.join(RAC,f),t)
    subprocess.run(['git','init','-q'],cwd=d,check=True)
    # la version publiée : le contrôle « majour » part d'elle
    if k=='majour':subprocess.run(['git','fetch','-q',RAC,'refs/remotes/origin/main:refs/remotes/origin/main'],cwd=d,check=True)
def essai(L):
    """L : un ou plusieurs défauts du même contrôle, dans la même version abîmée (voir GROUPE)"""
    k=L[0][0];d=tempfile.mkdtemp(prefix='carnet-epreuve-');t0=time.time();R=lambda ok,t:[(k,c[1],ok,t) for c in L]
    try:
        copie(d,k);construire=lambda:subprocess.run([sys.executable,'dev/build.py'],cwd=d,capture_output=True,text=True,check=True)
        apres=L[0][2] in('index.html','sw.js')   # fichiers écrits par build.py : abîmés après la construction
        if apres:construire()
        for _,quoi,f,a,b,_ in L:
            p=os.path.join(d,f);s=open(p,encoding='utf-8').read()
            if a and a not in s:return R(None,'texte à abîmer introuvable dans '+f+' : '+quoi)
            open(p,'w',encoding='utf-8').write(s.replace(a,b,1) if a else s+b)
        if not apres:construire()
        if len(L)>1:   # l'outil lui-même, pour lire toute sa réponse (le contrôle n'en montre que le début)
            r=subprocess.run([sys.executable,'dev/tools/copie.py',sys.executable,'dev/tools/%s.py'%k,*GROUPE[k]],cwd=d,capture_output=True,text=True);o=r.stdout+r.stderr
            V=[l.strip() for l in o.split('\n') if '✗' in l];Z=[]
            for c in L:   # chaque défaut a sa propre ligne : une même ligne ne prouve pas deux défauts
                l=next((l for l in V if c[5] in l),None);Z.append((k,c[1],r.returncode==1 and bool(l),(l or 'pas vu : '+c[5])[:200]+' (%.0f s)'%(time.time()-t0)))
                if l:V.remove(l)
            return Z
        r=subprocess.run([sys.executable,'dev/tools/qualite.py',k],cwd=d,capture_output=True,text=True);o=r.stdout+r.stderr;m=re.search(r'^ ✗ %s\b.*\n\s*(.*)'%k,o,re.M)
        return [(k,L[0][1],bool(m) and r.returncode==1 and L[0][5] in m[1],(m[1] if m else o.strip()[-300:])[:260]+' (%.0f s)'%(time.time()-t0))]
    except subprocess.CalledProcessError as e:return R(None,'construction impossible : '+(e.stdout+e.stderr)[-200:])
    finally:shutil.rmtree(d,ignore_errors=True)
if __name__=='__main__':
    assert all(c[5] for c in CAS),'un cas accepterait n\'importe quel refus'
    K=sys.argv[1:] or RAPIDES;L=[c for c in CAS if c[0] in K];n=0;lot=[[c] for c in L if c[0] not in GROUPE]+[[c for c in L if c[0]==k] for k in GROUPE]
    with ThreadPoolExecutor(3 if set(K)<=set(RAPIDES) else 1) as ex:
        for Z in ex.map(essai,[x for x in lot if x]):
            for k,quoi,ok,det in Z:n+=ok is not True;print(' %s %-12s %s\n     %s'%('refusé ' if ok else '???    ' if ok is None else 'PASSÉ À TORT',k,quoi,det),flush=True)
    print('ÉPREUVE : %d version(s) abîmée(s), %d non refusée(s)'%(len(L),n));sys.exit(1 if n else 0)
