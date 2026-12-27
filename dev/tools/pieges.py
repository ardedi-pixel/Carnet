#!/usr/bin/env python3
"""Sauvegarde piégée (v9.3) : un carnet reçu de quelqu'un ne doit rien pouvoir glisser dans la page.
  1. Chaque champ du carnet (textes, nombres, noms de clés) reçoit, par petits groupes, un texte qui referme la balise et insère une image
     numérotée. Toutes les pages et toutes les feuilles sont ouvertes : aucune image ne doit apparaître (chercher l'image, et pas seulement le
     code exécuté : la page refuse déjà de l'exécuter). Le personnage gardé pour l'ouverture suivante est vérifié aussi.
  2. L'appli démarrée refuse tout code glissé dans la page (7 façons), et un lien « javascript: » n'est jamais un vrai lien.
  3. Le nettoyage ne touche à rien de ce qu'une personne écrit : apostrophes, guillemets, « < » et « & » ressortent identiques.
  python3 dev/tools/pieges.py [graine]     adresse de l'appli dans CARNET ; même graine = mêmes groupes"""
import sys,os,json,re,copy,random,time
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
U=os.environ.get('CARNET','http://127.0.0.1:8768/')+'index.html';EXE='/opt/pw-browsers/chromium';GR=12
PAGES='accueil calendrier programmes nutrition complements carnet mesures stats records skills outils minuteurs exercices preparation ressources tutos reglages reglages-data reglages-look reglages-perso'.split()
A='__t9.S.sessions[__t9.S.sessions.length-1]';X=A+'.ex[0]'
FEUILLES=['__t9.openForm()','__t9.openForm(%s.id)'%A,'__t9.openForm(__t9.S.sessions[__t9.S.sessions.length-2].id)','actSheet(%s.id)'%A,'s9Sum(%s,[])'%A,'s9PastSheet()','exSheet(%s)'%X,'showGuide(%s)'%X,'lbEdit(%s)'%X,'lbMore(%s)'%X,
 "plEdit(__t9.S.plan.progs[0].id)",'plMore(__t9.S.plan.it[0].id)','plPMore(__t9.S.plan.progs[0].id)','plMoveSheet(__t9.S.plan.it[0].id)','spEdit(__t9.S.supp.list[0].id)','spEdit(__t9.S.supp.list[1].id)','spPauseSheet(__t9.S.supp.list[0].id)','spResumeSheet(__t9.S.supp.list[1].id)',
 'spRefill(__t9.S.supp.list[0].id)','spIntake(Object.keys(__t9.S.supp.log)[0],Object.keys(Object.values(__t9.S.supp.log)[0])[0])','spSettings()','spAgenda()','noteOpen(__t9.S.carnet[0].id)','nutGoalSheet()',"nutEdit('b',0)",'mzEdit(__t9.S.bw[__t9.S.bw.length-1].d)','rcSheet()',
 'chEdit(__t9.S.chals[0].id)','chMore(__t9.S.chals[0].id)','chalPick()','bilDraw()','cmpDraw()','fdOpen()',"sharePick('sess',%s.id)"%A,'stickSheet()','(()=>{const b=document.createElement("button");b.dataset.coach=1;document.body.append(b);b.click();b.remove()})()','bwSheet()','bkImport()','bkPreview({data:JSON.parse(JSON.stringify(packData())),meta:{at:"2026-12-01T10:00:00Z",v:"<b>9</b>"}})',
 # v9.4 : badges, qui citent des noms d'exercices, d'objectifs et de skills : la liste ouverte, puis l'écran d'un badge et celui de plusieurs
 "(()=>{bdgClose();location.hash='#records';renderBadges();const m=document.getElementById('bdMore');if(m.getAttribute('aria-expanded')!=='true')m.click()})()"]+["bdgShow(['%s'],null,1)"%k for k in ('R','LE','OB','100')]+["bdgShow(['R','LE','OB','100'],null,1)","bdgClose()"]
def complet():
    """un carnet où chaque partie est remplie, dans les formes que l'appli écrit"""
    import jeux
    d=jeux.donnees('moyen');k,k0=d['sessions'][-1]['date'],d['sessions'][-9]['date'];t=1798000000000
    s=d['sessions'][-1];q=s['perf'].setdefault(s['ex'][0],{});s.update(note='note',tod='soir',feel=3);q['n']='remarque';q['sets']=(q.get('sets') or [{'r':8}])+[{'r':5,'t':'w'},{'r':4,'t':'d'}]
    s=d['sessions'][-2];s.update(note='autre',plan='i1',rp={s['ex'][0]:'Pompes'},wod={'k':'amrap','n':'Cindy','min':12,'rd':5,'xr':3,'tot':60,'rl':[8,8,7]});s['perf'][s['ex'][0]]={'fm':'emom','em':{'tot':20,'n':10,'rpm':2,'t':10,'kg':5}}
    if len(s['ex'])>1:s['perf'][s['ex'][1]]={'fm':'pyr','py':{'st':1,'top':5,'sh':'ud','L':'1 2 3','kg':5}}
    d['lib']={'Tractions':{'mp':['Dos'],'ms':['Biceps'],'eq':['Barre fixe'],'ty':'pdc','dif':'Débutant','d':'description','tk':['consigne'],'er':['erreur'],'par':'Pompes','u':1},'Dips':{'mp':['Pectoraux'],'par':'Tractions','u':1}};d['eqOk']=['Barre fixe']
    m=d['supp'];x=m['list'][0];x.update(b='Marque',rn='règle',no='note',pr='prescrit',far=['s2'],farH=2,d0=k0,dz=[{'d':k,'q':2}],hist=[{'to':k0,'mode':'cont','cy':[],'pw':[],'pd':[]}],tkh=[{'to':k0,'tk':[{'m':'m','t':'07:30'}]}],sus=[{'a':k,'b':k}],stock={'on':True,'q':40,'su':'gélules','pi':1,'at':k0,'low':7,'add':[{'d':k,'q':30}]})
    m['list']+=[dict(x,id='s2',n='Zinc',mode='cyc',cy=[{'f':k0,'a':k0,'on':28,'off':7}],far=['s1'],sus=[],hist=[]),dict(x,id='s3',n='Vitamine D',mode='def',sus=[],hist=[]),dict(x,id='s4',n='Oméga 3',mode='ponc',pw=[1,3,5],pd=[k],sus=[],hist=[],tk=[{'m':'a','t':'10:00'}])]
    m['log'][k]={'s1|s':{'s':'ok','t':t,'n':'Magnésium','q':1,'un':'gélule','m':'s','h':'19:30'},'s9|m':{'s':'late','t':t,'n':'Ancien','q':2,'un':'mg','m':'m','h':'08:00'},'s1|x1':{'s':'ok','t':t,'n':'Magnésium','q':1,'un':'gélule','m':'a','h':'12:00'}}
    m['ev']=[{'t':t,'id':'s1','n':'Magnésium','x':'dose'},{'t':t,'id':'s1','n':'Magnésium','x':'end','k':'off','len':7}];m['nt']={k:['s1|s']};m['ics']={'at':k,'sig':'abc','to':k};m['cf']='s1'
    d['chalH']=[{'m':'2026-11','k':'tot','ex':'Tractions','t':100,'done':True}];d['chal']={'m':k[:7],'k':'reps','ex':'Tractions','t':300,'won':False};d['chals']+=[{'id':'c2','n':'Défi fait','d':'détail','k':'rec','x':'Dips','tgt':30,'cur':0,'d0':k0,'d1':k,'dn':k,'st':'done','u':1},{'id':'c3','n':'À la main','d':'','k':'man','x':'','tgt':30,'cur':4,'d0':k0,'d1':'','st':'on','u':1}]
    d['skills']={'planche':{'0':k,'1':k},'front':{'0':k}};d['char']={'hc':'#222222','sh':'#ff0000','col':{'homme':2},'hsp':{'homme':'court'}};d['accX']='#ff8800';d['photo']='data:image/png;base64,AAAA';d['useP']=True;d['nick']='Didi';d['goalT']='Mon but';d['wuNote']='note';d['voiceU']=d['voiceN']='Voix'
    d['recov'][k]=dict(next(iter(d['recov'].values())),mu=['dos'],no='fatigué');d['deloads']=[k];d['bad']=[{'k':'session','x':{'date':'?','ex':['A']}}];d['restAck']=k;d['tests'][k[:7]]={'Tractions':22,'Dips':30}
    v=[100,3,0,0,0];n=d['nut'];n.update(my=[{'id':'m1','n':'Mon plat','k':200,'p':20,'v':[200,20,0,0,0],'por':[['1 part',150]]}],fav=['m1'],rec=['m1'],meals=[{'id':'r1','n':'Repas','it':[{'f':'q','n':'Riz','q':'100 g','g':100,'v':v,'t':1}]}]);n['days'].setdefault(k,{})['b']=[{'f':'m1','g':150,'t':1,'n':'Tartine','q':'150 g','v':v}]
    p=d['plan']['progs'][0];d['plan']['it']=[{'id':'i%d'%i,'d':k,'pid':p['id'],'tid':'t1','sn':copy.deepcopy(dict(p['ts'][0],pl='salle')),'st':z,'d0':k0,'u':1} for i,z in enumerate(['skip','plan','done'],1)]
    d['tpls']=[{'id':'t1','n':'Modèle','ex':['Tractions'],'place':'street','types':['Tirage']}];d['presets']=[{'id':'p1','k':'emom','name':'Mon EMOM','c':{'emN':10,'emI':60,'emT':'','emEx':'Tractions'}},{'id':'p2','k':'pyr','name':'Ma pyramide','c':{'pyEx':'Dips','pyStart':1,'pyTop':5,'pyStep':1,'pyShape':'ud','pyMode':'prog','pyFix':30,'pyR':[{'b':5,'x':15,'y':30}]}}]
    d['bdSeen']=['1','R'];d['cnt']={'emom':1,'pyr':1,'pyr10':1,'def':1,'obj':1,'bd':32};d['goals']=(d.get('goals') or [])+[{'id':'g9','ex':'Dips','unit':'reps','target':5,'done':k}]   # badges déjà vus et compteurs (v9.4)
    d['links']=[{'id':'l1','t':'Vidéo','u':'https://exemple.org/a','c':'note','k':'','d':k},{'id':'l2','t':'Autre','u':'https://exemple.org/b','c':'ex','k':'Tractions','d':k}];return d
DATE=re.compile(r'^\d{4}-\d\d(-\d\d)?$')
def nom(ch):return '.'.join('*' if isinstance(x,int) or DATE.match(str(x)) or str(x)[:1].isupper() or '|' in str(x) or i and re.match(r'^[a-z]+\d+$',str(x)) else str(x) for i,x in enumerate(ch))
def lire(o,ch=(),out=None):
    """nom du champ → ses chemins ; « CLÉ … » quand c'est le nom de la clé lui-même (exercice, jour, prise)"""
    out={} if out is None else out
    for x,v in (o.items() if isinstance(o,dict) else enumerate(o)):
        c=ch+(x,)
        if isinstance(o,dict) and nom(c).endswith('*'):out.setdefault('CLÉ '+nom(c),[]).append(c)
        if isinstance(v,(dict,list)):lire(v,c,out)
        elif not isinstance(v,bool) and v is not None:out.setdefault(nom(c),[]).append(c)
    return out
def pose(d,champ,chs,plus):
    for ch in sorted(chs,key=len,reverse=True)[:400]:
        o=d
        try:
            for x in ch[:-1]:o=o[x]
            if champ.startswith('CLÉ '):o[ch[-1]+plus]=o.pop(ch[-1])
            else:o[ch[-1]]=str(o[ch[-1]])+plus
        except (KeyError,IndexError,TypeError):pass
def piege(n):return '\'"><img src=x class=pie data-n=%d onerror="window.PIEGE=%d">'%(n,n)
VOIR="()=>[...document.querySelectorAll('img.pie')].map(e=>{const q=e.closest('[id]');return [+e.dataset.n,(q?q.id:'?')+' : '+(e.parentElement.outerHTML||'').replace(/data:image\\/svg[^\"]*/g,'…').slice(0,150)]})"
FACONS={'image':'<img src=x onerror="window.X=1">','détails':'<details open ontoggle="window.X=1">a</details>','cadre':'<iframe srcdoc="<script>parent.X=1</script>"></iframe>','cadre javascript':'<iframe src="javascript:parent.X=1"></iframe>',
 'lien javascript':'<a id="pgc" href="javascript:window.X=1">x</a>','formulaire':'<form action="javascript:window.X=1"><button id="pgc">x</button></form>','script':None}
TXT=' d\'été, l’« ami » "5 < 10" & <3 > 2'
LIBRE='name nick goalT wuNote notes.* sessions.*.note sessions.*.perf.*.n sessions.*.ex.* sessions.*.wod.n recs.*.name goals.*.ex carnet.*.t carnet.*.b exg.*.* links.*.t tpls.*.n tpls.*.ex.* presets.*.name presets.*.c.emEx chals.*.n chals.*.d plan.progs.*.n plan.progs.*.ds plan.progs.*.ts.*.n plan.progs.*.ts.*.no plan.progs.*.ts.*.ex.*.x plan.progs.*.ts.*.ex.*.no plan.it.*.sn.n plan.it.*.sn.no supp.list.*.n supp.list.*.b supp.list.*.no supp.list.*.pr supp.list.*.rn supp.list.*.u nut.days.*.b.*.n nut.days.*.b.*.q nut.pins.*.n nut.my.*.n nut.meals.*.n lib.*.d lib.*.tk.* lib.*.er.* recov.*.no'.split()
# le personnage gardé pour la première image de l'ouverture suivante : écrit dans la page avant que l'appli ne tourne, donc avant ses protections
DESSIN="()=>{const r=[],m=__t9.S.splash;for(const k of ['anim','logo']){__t9.S.splash=k;splKeep();const t=document.createElement('template');t.innerHTML=localStorage.getItem('carnet-spl')||'';if(!t.content.querySelector('.lg svg,.lg img.phi,img.pie'))throw new Error('dessin gardé absent : contrôle à revoir');r.push(...[...t.content.querySelectorAll('img.pie')].map(e=>+e.dataset.n))}__t9.S.splash=m;return r}"
DEPLIE="()=>{const L=[...document.querySelectorAll('#gsheet.open [aria-expanded=false],#sheet.open [aria-expanded=false]')].slice(0,8);L.forEach(e=>{if(e.isConnected)e.click()});return L.length}"   # ce qui est replié dans la feuille
def page(b,d,**kw):
    c=b.new_context(viewport={'width':390,'height':844},service_workers='block',locale='fr-BE',reduced_motion='reduce',**kw)
    c.add_init_script("localStorage.setItem('carnet-inst','1');localStorage.setItem('carnet-info','x');localStorage.setItem('carnet-bkn',String(Date.now()));if(!localStorage.getItem('carnet-seances'))localStorage.setItem('carnet-seances',%s)"%json.dumps(json.dumps(d)))
    g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)[:160]));g.goto(U,wait_until='load')
    try:g.wait_for_function('()=>window.CARNET_OK',timeout=9000)
    except Exception:g.er.append("l'appli n'a pas démarré")
    g.wait_for_timeout(300);return c,g
def ouvre(g,note):
    note('démarrage')
    for h in PAGES:g.evaluate("h=>{location.hash='#'+h}",h);g.wait_for_timeout(50);note(h)
    for j in FEUILLES:
        g.evaluate("()=>{try{%s}catch(e){}}"%j);g.wait_for_timeout(45);note(j.split('(')[0])
        if g.evaluate(DEPLIE):g.wait_for_timeout(45);note(j.split('(')[0]+' déplié')
        g.evaluate("()=>{try{closeSheet()}catch(e){}const s=document.getElementById('sheet');if(s)s.classList.remove('open')}")
def un(a):
    lot,d=a;from playwright.sync_api import sync_playwright;vus={};er=[];champs={n:c for groupe in lot for n,c,_ in groupe}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE)
        for groupe in lot:
            m=copy.deepcopy(d)
            for n,champ,chs in sorted(groupe,key=lambda x:x[1].startswith('CLÉ ')):pose(m,champ,chs,piege(n))   # les clés en dernier : renommer une clé casse les chemins qui passent dessous
            c,g=page(b,m)
            def note(ou):
                for n,t in g.evaluate(VOIR):vus.setdefault(n,[]).append(ou+' → '+t)
            ouvre(g,note)
            for n in g.evaluate(DESSIN):vus.setdefault(n,[]).append('dessin gardé pour l\'ouverture suivante → '+champs[n])
            n=g.evaluate('window.PIEGE||0')
            if n:vus.setdefault(n,[]).insert(0,'CODE EXÉCUTÉ')
            er+=[(e,[x[1] for x in groupe]) for e in g.er[:2]];c.close()
        b.close()
    return vus,er
def main(graine):
    from playwright.sync_api import sync_playwright
    t0=time.time();P=[];base=complet()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE);c,g=page(b,base)
        faux=g.evaluate("L=>L.filter(f=>{try{return typeof window[f]!=='function'}catch(e){return true}})",sorted({j.split('(')[0] for j in FEUILLES if j[0].isalpha()}))
        if faux:P.append('feuille inconnue : '+', '.join(faux))
        ouvre(g,lambda ou:None)
        if g.er:P.append('erreur avec un carnet normal : '+g.er[0])
        d=g.evaluate("()=>JSON.parse(JSON.stringify(packData()))")
        for f,h in FACONS.items():   # 2. code glissé dans la page démarrée
            x=g.evaluate("""async h=>{window.X=0;const z=document.createElement('div');document.body.prepend(z);if(h)z.innerHTML=h;else{const s=document.createElement('script');s.textContent='window.X=1';z.append(s)}
              await new Promise(r=>setTimeout(r,60));const c=document.getElementById('pgc');if(c)c.click();await new Promise(r=>setTimeout(r,60));z.remove();return window.X}""",h)
            if x:P.append('la page a exécuté du code glissé dedans : '+f)
        c.close()
        G=lire(d);m=copy.deepcopy(d);abs_=[k for k in LIBRE if k not in G]   # 3. textes libres intacts
        if abs_:P.append('champ absent du carnet d\'essai : '+', '.join(abs_))
        for k in LIBRE:
            for ch in G.get(k,()):
                o=m
                for x in ch[:-1]:o=o[x]
                o[ch[-1]]=str(o[ch[-1]])+TXT
        m['links'].append({'id':'l9','t':'Lien piégé','u':'javascript:window.X=1','c':'note','k':'','d':'2026-12-01'})
        c,g=page(b,m);r=g.evaluate("()=>JSON.parse(JSON.stringify(packData()))");vu=[]
        for h in PAGES:g.evaluate("h=>{location.hash='#'+h}",h);g.wait_for_timeout(40);vu.append(g.evaluate("()=>[document.body.textContent.includes('Lien piégé'),[...document.querySelectorAll('a[href],iframe[src]')].some(e=>/^\\s*javascript:/i.test(e.getAttribute('href')||e.getAttribute('src')))]"))
        if not any(a for a,_ in vu):P.append('le lien piégé n\'est affiché nulle part : contrôle à revoir')
        if any(x for _,x in vu):P.append('un lien « javascript: » du carnet est posé comme un vrai lien')
        c.close();b.close()
        for k in LIBRE:
            for ch in G.get(k,()):
                o,w=r,m
                try:
                    for x in ch:o,w=o[x],w[x]
                except (KeyError,IndexError,TypeError):o=None
                if o!=w:P.append('texte modifié au chargement : %s « %s » → « %s »'%(k,str(w)[-44:],str(o)[-44:]));break
    L=[(i,k,v) for i,(k,v) in enumerate(sorted(G.items()),1)];R=random.Random(graine);R.shuffle(L);gr=[L[i:i+GR] for i in range(0,len(L),GR)];noms={i:k for i,k,_ in L};vus={}
    with Pool(4) as po:
        for v,er in po.map(un,[(gr[i::4],d) for i in range(4)]):
            for k,x in v.items():vus.setdefault(k,[]).extend(x)
            for e,g_ in er:P.append('erreur '+e+' avec '+', '.join(g_))
    P+=['%s : %s%s'%(noms.get(k,k),'CODE EXÉCUTÉ, ' if 'CODE EXÉCUTÉ' in v else 'inséré dans la page, ',next((x for x in v if x.startswith('dessin gardé')),None) or next((x for x in v if '→' in x),'')) for k,v in sorted(vus.items())]
    for x in P:print(' ÉCHEC · '+x[:330])
    print('PIÈGES : %d champs piégés dans %d pages et feuilles, %d façons de glisser du code, %d textes libres gardés, %d problème(s), graine %d, %d s'%(len(L),len(PAGES)+len(FEUILLES)+1,len(FACONS),len(LIBRE)-len(abs_),len(P),graine,time.time()-t0));return 1 if P else 0
if __name__=='__main__':sys.exit(main(int((sys.argv+['1'])[1])))
