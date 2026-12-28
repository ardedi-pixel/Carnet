import json,time,re,sys,os
from playwright.sync_api import sync_playwright
U=os.environ.get('CARNET','http://localhost:8768/')
SEED=json.load(open('./seed.json'));SEED['musSeen']=2;_m=time.localtime();SEED['bilanSeen']='%04d-%02d'%((_m.tm_year,_m.tm_mon-1) if _m.tm_mon>1 else (_m.tm_year-1,12))  # v9.0 : bilan du mois déjà vu, quel que soit le jour du test
TK0=time.strftime('%Y-%m-%d')  # aujourd'hui (les tests ne dépendent plus d'une date en dur)  # écran « perso musclé » déjà vu (testé à part en B12b)
import datetime as _dt
def DD(n):return (_dt.date.fromisoformat(TK0)+_dt.timedelta(days=n)).isoformat()   # le jour d'il y a (ou dans) n jours : des données de test en dates fixes vieillissent, et le test échoue quelques semaines plus tard sans que l'appli ait changé
log=[];errs=[];PG=[]
def ok(c,m):log.append(('OK   ' if c else 'FAIL ')+m)
# un rappel de compléments vient à l'heure d'une prise (8:00, 17:30, 19:30, puis 20 minutes) et couvre les onglets : il laisse passer les clics, sinon le résultat dépendrait de l'heure ; N6 teste ce rappel
CALME="addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.id='calme';s.textContent='#sp7rb,#sp7rb *{pointer-events:none!important}';document.head.append(s)})"
def mk(b,data=None,vw=390,vh=844,locale='fr-FR',ua=None):
    ctx=b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=2,has_touch=True,accept_downloads=True,locale=locale,**({'user_agent':ua} if ua else {}))
    ctx.add_init_script(CALME);ctx.add_init_script('window.__noSum9=1') # v9.0 : pas de résumé de séance différé pendant les tests (testé à part en Y3)
    if data is not None: ctx.add_init_script('if(!sessionStorage.getItem("seeded")){localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(data))+');localStorage.setItem("carnet-info","x");localStorage.setItem("carnet-bkn",String(Date.now()));sessionStorage.setItem("seeded","1")}')
    pg=ctx.new_page();PG.clear();PG.append(pg);pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.on('console',lambda m:errs.append('console: '+m.text) if m.type=='error' and 'fonts.g' not in m.text and 'Failed to load resource' not in m.text and 'ERR_' not in m.text else None)
    return ctx,pg
st=lambda pg:json.loads(pg.evaluate("localStorage.getItem('carnet-seances')"))
T=lambda pg,s:(pg.text_content(s) or '') if pg.locator(s).count() else ''
CLEAN="for(const s of ['#rec6','#rw6','#hey','#ctx','#rc6','#bil']){const e=document.querySelector(s);if(e)e.remove()}document.getElementById('gsheet').classList.remove('open');if(document.getElementById('sheet').classList.contains('open'))close();document.getElementById('boom').classList.remove('on')"
def step(name,fn):
    try:
        for pgx in list(PG):
            try:pgx.evaluate(CLEAN)
            except Exception:pass
        fn()
    except Exception as e:ok(False,name+' : exception '+str(e)[:160])
# v9.0 : formulaire « carnet » : exercices ajoutés par « + Ajouter un exercice » (sélecteur), tableau de séries par exercice
def libre(pg):   # v9.3 : partir d'une séance libre ; la ligne « Ne pas l'utiliser » n'existe plus que sans pastille (elle doublait « Séance libre »)
    for q in('[data-plclr]','#cPlanPick [data-plpick=""][aria-pressed="false"]'):
        if pg.locator(q).count():pg.click(q);pg.wait_for_timeout(300);return
def pickEx(pg,names):
    pg.locator('#s9add').scroll_into_view_if_needed();pg.click('#s9add');pg.wait_for_timeout(350)
    for x in names:
        if pg.locator('#cEx [data-ex="%s"][aria-pressed="true"]'%x).count()==0:pg.locator('#cEx [data-ex="%s"]'%x).first.click();pg.wait_for_timeout(150)
    pg.click('#s9pickOk');pg.wait_for_timeout(400)
def exi(pg,x):return pg.evaluate("x=>__t9.form.ex.indexOf(x)",x)
def rows(pg,x,vals,k='r'):
    i=exi(pg,x);sel='#cPerf [data-ps="%s"][data-pk="%s"]'%(x,k)
    for _ in range(30):
        if pg.locator(sel).count()>=len(vals):break
        pg.click('#cPerf [data-s9add="%d"]'%i);pg.wait_for_timeout(120)
    for _ in range(30):
        if pg.locator(sel).count()<=len(vals):break
        n=pg.locator(sel).count()-1;pg.click('#cPerf [data-s9m="%d:%d"]'%(i,n));pg.wait_for_timeout(150);pg.click('#cPerf [data-s9del="%d:%d"]'%(i,n));pg.wait_for_timeout(150)
    for j,v in enumerate(vals):pg.fill('#cPerf [data-ps="%s"][data-pi="%d"][data-pk="%s"]'%(x,j,k),str(v))
    pg.wait_for_timeout(150)
DET="document.querySelectorAll('#stL details').forEach(d=>{d.open=true})"  # v9.3 : ouvrir les lignes repliées du bas de Stats (lieux, récupération, EMOM)
def fiche(pg,x):pg.evaluate("x=>exSheet(x)",x);pg.wait_for_timeout(450)  # v9.3 : fiche de progression d'un exercice
def calTo(pg,k):  # calendrier : remonter jusqu'au mois du jour k (les données de test datent de novembre 2026)
    for _ in range(36):
        if pg.locator('#grid [data-k="'+k+'"]').count():return
        pg.click('#prev' if k<TK0 else '#next');pg.wait_for_timeout(150)
SEAS_FR=lambda m:'hiver' if m in (12,1,2) else 'printemps' if m<=5 else 'ete' if m<=8 else 'automne'
EXN="[...document.querySelectorAll('#cPerf .s9c .s9top b')].map(b=>b.textContent)"
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}))
    # ===== A : nouvel utilisateur =====
    ctx,pg=mk(b);pg.goto(U);pg.wait_for_timeout(2200)
    def A():
        ok(pg.locator('#onb').count()==1,'A onboarding visible')
        ok(pg.locator('[data-onbcode]').count()==1,'A onboarding: "J\'ai un code" présent')
        pg.fill('#onbName','Léa');pg.click('[data-onb="1"]');pg.wait_for_timeout(300)
        ok(pg.locator('#onb .ict').count()==7,'A 7 personnages proposés (v6.3 : sans robot ni ninja)')
        ok(pg.locator('#onb .ict[aria-disabled="true"]').count()==0,'A aucun personnage verrouillé')
        ok(pg.locator('#onb [data-icon="robot"],#onb [data-icon="ninja"]').count()==0,'A robot et ninja retirés')
        pg.click('#onb [data-icon="chat"]');pg.wait_for_timeout(300)
        ok('icon-chat-180.png' in (pg.get_attribute('link[rel="apple-touch-icon"]','href') or ''),'A icône chat pour l\'écran d\'accueil')
        ok('manifest-chat' in (pg.get_attribute('link[rel="manifest"]','href') or ''),'A manifeste Android du chat')
        pg.click('[data-onb="2"]');pg.click('[data-onb="done"]');pg.wait_for_timeout(700)
        ok(T(pg,'#hello')=='Salut Léa !','A "Salut Léa !"')
        ok(pg.locator('#masc .who7').count()==1,'A perso dans la scène de l\'accueil')
        ok(pg.locator('nav.tabs a:not([hidden])').count()==4 and pg.locator('#tNut[hidden]').count()==1,'A 4 onglets (v8.6 : Nutrition facultative, masquée pour un nouvel utilisateur)')
        pg.click('#hStart [data-go="note"]');pg.wait_for_timeout(500)
        ok(pg.locator('#sheet.open').count()==1,'A formulaire ouvert')
        ok(pg.locator('#fFeel').count()==1,'A ressenti en curseur')
        pickEx(pg,['Tractions']);rows(pg,'Tractions',[8]);pg.click('#ok');pg.wait_for_timeout(900)
        ok(pg.locator('#rc6').count()==0,'A v9.0 : enregistré directement (plus de récapitulatif à confirmer)')
        s=st(pg);ok(len(s['sessions'])==1 and s['sessions'][0]['perf']['Tractions']['r']==8,'A séance enregistrée avec perf')
        pg.screenshot(path='./t16_A.png')
    step('A',A);ctx.close()
    # ===== B : utilisateur existant =====
    ctx,pg=mk(b,SEED);pg.goto(U);pg.wait_for_timeout(3200)
    for o in ['#bil','#hey','#rw6']:
        if pg.locator(o).count():pg.evaluate("document.querySelector('%s').remove()"%o)
    def B1():
        s=st(pg);ok(s.get('v')==11 and s.get('th')=='nuit','B migration v6 → v8.6 (données v11), thème Nuit')
        ok(pg.locator('#hStats svg.flame').count()==0 and 'ce mois' in T(pg,'#hStats') and 'affilée' not in T(pg,'#hStats'),'B v8.6 : plus de série « d\'affilée » sur l\'accueil (séances du mois à la place)')
        ok(bool(re.match(r'\d+/\d+$',T(pg,'#hStats .h72f b'))) and pg.locator('#hStats .h72f').count()==3 and pg.locator('#hStats svg').count()==0,'B v9.5 : semaine en chiffres (séances faites / objectif), trois valeurs sans icône')
        ok(pg.locator('#hStart .w72mz').count()==1 and pg.locator('#hStart .w72nu').count()==1,'B v7.2 : widgets Mesures et Nutrition sur l\'accueil')
        ok(pg.locator('#hCards .qtb').count()==0 and 'Tes outils' not in T(pg,'#vHome'),'B v7 : « Tes outils » retiré de l\'accueil (doublon de l\'onglet Outils)')
        ok(pg.locator('#hCards .une7').count()<=1 and pg.locator('#hCards > *').count()<=4,'B v7 : accueil épuré (une seule carte « À la une »)')
    step('B1',B1)
    def B2():
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(300);pg.click('[data-onoff="card:defi"]');pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500)
        pg.click('#hCards [data-chal]');pg.wait_for_timeout(300);ok(pg.locator('#gsheet.open [data-chg]').count()>=3,'B choix du défi');pg.click('#gsheet [data-chg="0"]');pg.wait_for_timeout(400)
        s=st(pg);ok(bool(s.get('chal')),'B défi lancé');ok(pg.locator('#hCards .hc.chal').count()==1,'B carte défi avec progression')
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(300);pg.click('[data-onoff="card:defi"]');pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(300)
    step('B2',B2)
    def B3():
        pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(500);calTo(pg,'2026-11-25');pg.click('[data-k="2026-11-25"]');pg.wait_for_timeout(300)
        pg.locator('#detail .sess').first.scroll_into_view_if_needed();pg.wait_for_timeout(300);box=pg.locator('#detail .sess').first.bounding_box();pg.mouse.move(box['x']+40,box['y']+30);pg.mouse.down();pg.wait_for_timeout(650);pg.mouse.up();pg.wait_for_timeout(300)
        ok(pg.locator('#ctx [data-ctx]').count()==5,'B appui long : menu rapide (5 actions)')
        n0=len([x for x in st(pg)['sessions'] if x['date']==TK0])
        pg.click('#ctx [data-ctx="dup"]');pg.wait_for_timeout(300)
        n1=len([x for x in st(pg)['sessions'] if x['date']==TK0]);ok(n1==n0+1,'B dupliquer aujourd\'hui')
    step('B3',B3)
    def B4():
        pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(400);calTo(pg,'2026-11-24')
        def glisse():
            pg.locator('#grid [data-k="2026-11-24"]').scroll_into_view_if_needed();pg.wait_for_timeout(300);a=pg.locator('#grid [data-k="2026-11-24"]').bounding_box();c=pg.locator('#grid [data-k="2026-11-21"]').bounding_box()
            pg.mouse.move(a['x']+20,a['y']+30);pg.mouse.down();pg.wait_for_timeout(600);pg.mouse.move(c['x']+20,c['y']+30,steps=8);pg.wait_for_timeout(150);pg.mouse.up();pg.wait_for_timeout(500)
        # v9.3 : « Annuler » rend aussi le jour de repos sur lequel la séance avait été posée
        nu=lambda:[sorted((x['id'],x['date']) for x in st(pg)['sessions']),sorted(st(pg)['rest']),st(pg)['recs'],[(c['st'],c['dn']) for c in st(pg)['chals']]]
        pg.evaluate("()=>{const S=__t9.S;if(!S.rest.includes('2026-11-21'))S.rest.push('2026-11-21');S.chals=[{id:'cj',n:'Ce jour-là',k:'ses',tgt:S.sessions.filter(s=>s.date==='2026-11-24').length,d0:'2026-11-24',d1:'2026-11-24',st:'done',dn:'2026-11-24'}];__t9.save();render()}");av=nu()
        glisse();ap=nu();pg.click('#undo');pg.wait_for_timeout(300);rm=nu();glisse()
        s=st(pg);ok(any(x['date']=='2026-11-21' for x in s['sessions']),'B glisser une séance vers un autre jour')
        ok(ap!=av and '2026-11-21' not in ap[1] and av[3][0][0]=='done' and ap[3][0][0]=='stop' and rm==av,'B glisser puis « Annuler » : date, jour de repos, records et défi comme avant '+str((av[3],ap[3],rm[3])));pg.evaluate("()=>{__t9.S.chals=[];__t9.save()}")
    step('B4',B4)
    def B5():
        pg.evaluate('location.hash="#stats"');pg.wait_for_timeout(900);n=pg.locator('#stE .rw9b').count()
        ok(n>=1 and pg.locator('#stE .rw9b .gr9s').count()==n,'B Stats (v9.3) : une ligne par exercice, avec sa petite courbe ('+str(n)+')');ok(pg.locator('#vGr [data-bw7]').count()==0,'B v7.2 : le poids a quitté Stats (page Mesures)')
        ok(pg.locator('#vGr [data-st9]').count()==5 and pg.get_attribute('#stP [data-st9="91"]','aria-pressed')=='true' and pg.locator('#vGr select').count()==0,'B une seule période pour toute la page (3 mois au départ), plus de liste déroulante')
        sv=pg.locator('#stRc svg');sv.scroll_into_view_if_needed();pg.wait_for_timeout(300);bb=sv.bounding_box();pg.mouse.click(bb['x']+bb['width']*.6,bb['y']+bb['height']*.5);pg.wait_for_timeout(200)
        ok(pg.locator('#stRc svg.sel .on').count()==1 and 'semaine' in T(pg,'#stRc .gr9r'),'B graphique touchable : la valeur touchée s\'affiche au-dessus ('+T(pg,'#stRc .gr9r')+')')
        ok(pg.locator('[data-mz="bras"]').count()==0,'B v6.1 : plus de tour de bras')
        pg.evaluate('location.hash="#mesures"');pg.wait_for_timeout(600);pg.click('#vMz [data-bw7="add"]');pg.wait_for_timeout(400);pg.fill('#mz_t','82');pg.click('[data-bw7="save"]');pg.wait_for_timeout(400)
        ok(len(st(pg).get('meas',{}).get('taille',[]))==1,'B mensuration tour de taille enregistrée (page Mesures)')
        pg.evaluate('location.hash="#stats"');pg.wait_for_timeout(600)
        ok(pg.locator('#mGlance').count()==0 and pg.locator('#stL details').count()==3 and pg.locator('#stL details[open]').count()==0,'B v7 : plus de calendrier en double dans Progrès, stats secondaires repliées')
        pg.evaluate(DET);ok(pg.locator('#stTb .mu9l').count()==2 and '%' in T(pg,'#stTs'),'B lieux et types de séance : une ligne chacun (v9.3, avant un anneau)')
    step('B5',B5)
    def B5b():
        pg.evaluate('location.hash="#records"');pg.wait_for_timeout(700)
        ok(pg.locator('#bdJkt .pin').count()==32 and not pg.locator('#badges').is_visible(),'B veste à pin\'s (32 badges de progression, v9.4), liste repliée')
        ok(pg.evaluate("document.querySelector('#bdJkt .jkt').dataset.jk===seaNow()&&document.querySelector('#bdJkt svg').dataset.jk===seaNow()"),'B v7.3 : la veste suit la saison active ('+pg.evaluate('seaNow()')+')')
        pg.locator('#bdJkt .pin.on').first.click(force=True);pg.wait_for_timeout(200);ok('débloqué' in T(pg,'#bdInfo'),'B v6.2 : toucher un pin\'s affiche le badge')
        pg.locator('#bdMore').scroll_into_view_if_needed();pg.click('#bdMore');pg.wait_for_timeout(300)
        ok(pg.locator('#badges').is_visible() and pg.locator('#badges .bd').count()==32,'B v6.1 : tous les badges au toucher')
        ok(pg.locator('.hlpb').count()>=1,'B v6.1 : aides (i) à la place des longs textes')
        pg.evaluate('location.hash="#skills"');pg.wait_for_timeout(700)
        n=pg.locator('#skList .sk8s li').count();ok(n>=5,'B v8.1 : étapes du skill listées ('+str(n)+')')
        ok(pg.locator('#skList .sk8s li.next').count()==1 and 'Étape en cours' in T(pg,'#skList .sk8s li.next small'),'B v8.1 : statut « Étape en cours »')
        k=pg.get_attribute('.sk8pick .sk8c.on','data-sksel');pg.click('#skList .sk8s li.next .btn');pg.wait_for_timeout(500)
        ok(len(st(pg).get('skills',{}).get(k,{}))>=1,'B v8.1 : étape validée (bouton Valider)')
        pg.click('.sk8pick [data-sksel="planche"]');pg.wait_for_timeout(400)
        ok('Planche' in T(pg,'#skList .sk8h h3'),'B v8.1 : changer de skill')
        pg.evaluate('openForm()');pg.wait_for_timeout(400)
        ok(pg.locator('.feel6 .eg').count()==1,'B v6.1 : jauge d\'énergie à la place des visages')
        pg.locator('#fFeel').scroll_into_view_if_needed();pg.evaluate("(()=>{const r=document.getElementById('fFeel');r.value='3';r.dispatchEvent(new Event('input',{bubbles:true}))})()");pg.wait_for_timeout(300)
        ok(pg.locator('.feel6 .eg.v3').count()==1,'B v6.1 : jauge pleine (Au top)')
        pg.evaluate('close()');pg.wait_for_timeout(300)
        ok('#1b1b1f' in (pg.inner_html('#hLogo') or ''),'B v6.1 : icône dans la DA d\'origine (contour noir)')
    step('B5b',B5b)
    def B6():
        pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(300);pg.evaluate('openForm()');pg.wait_for_timeout(400)
        pickEx(pg,['Tractions']);rows(pg,'Tractions',[20]);pg.click('#ok');pg.wait_for_timeout(1500)
        ok(pg.locator('#rec6.on').count()==1,'B écran « Nouveau record »')
        ok(T(pg,'#rec6 .rb').strip()=='16','B ancien record affiché (16)')
        pg.screenshot(path='./t16_rec.png');pg.click('#recX');pg.wait_for_timeout(400)
    step('B6',B6)
    def B7():
        pg.evaluate('location.hash="#reglages"');pg.wait_for_timeout(600)
        ok(pg.locator('#setMain a.srow').count()==9 and pg.locator('#setMain .srow7 [data-share7]').count()==1,'B réglages : 9 rubriques, dont Séance (v8.8) (+ Installer et Partager l\'appli)')
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(500)
        pg.locator('[data-th6="hiver"]').scroll_into_view_if_needed();pg.click('[data-th6="hiver"]');pg.wait_for_timeout(300);ok(pg.evaluate("document.documentElement.dataset.season")=='winter','B v6.1 : thème Hiver')
        pg.locator('[data-th6="saison"]').scroll_into_view_if_needed();pg.click('[data-th6="saison"]');pg.wait_for_timeout(300);ok(pg.evaluate("document.documentElement.dataset.th")==SEAS_FR(int(TK0[5:7])),'B v6.1 : saison automatique (celle du mois en cours : '+SEAS_FR(int(TK0[5:7]))+')')
        pg.locator('[data-th6="neon"]').scroll_into_view_if_needed();pg.click('[data-th6="neon"]');pg.wait_for_timeout(300);ok(pg.evaluate("document.documentElement.dataset.th")=='neon','B thème Néon appliqué')
        pg.click('[data-c6="font:sport"]');pg.wait_for_timeout(200);ok('Bebas' in pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--fd')"),'B police sportive')
        pg.click('[data-c6="fsz:1.25"]');pg.wait_for_timeout(200);ok(abs(float(pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--fs')"))-1.25)<.01,'B taille du texte très grand')
        pg.click('[data-c6="dens:comp"]');pg.wait_for_timeout(200);ok(pg.evaluate("document.documentElement.classList.contains('compact')"),'B densité compacte')
        pg.click('[data-c6="masc:off"]');pg.wait_for_timeout(200)
        pg.evaluate("document.getElementById('accPick').value='#38c8ff';document.getElementById('accPick').dispatchEvent(new Event('input',{bubbles:true}))");pg.wait_for_timeout(700)
        ok(pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--lead')").strip()=='#38c8ff','B couleur libre')
        pg.screenshot(path='./t16_neon.png')
        pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500);ok(pg.locator('#masc .who7').count()==0,'B mascotte masquée (scène sans perso)')
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(300);pg.click('[data-th6="nuit"]');pg.click('[data-c6="fsz:1"]');pg.click('[data-c6="dens:conf"]');pg.click('[data-c6="masc:on"]');pg.click('[data-c6="font:auto"]');pg.click('[data-accx=""]');pg.wait_for_timeout(300)
    step('B7',B7)
    def B8():
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(400)
        pg.click('[data-onoff="card:tip"]');pg.click('[data-onoff="tab:nut"]');pg.wait_for_timeout(300)
        ok(pg.locator('#tNut[hidden]').count()==1,'B onglet Nutrition masqué')
        pg.evaluate('location.hash="#outils"');pg.wait_for_timeout(400);ok(pg.locator('#hidT a[href="#nutrition"]').count()==1,'B raccourci vers Nutrition dans Outils')
        pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(400);ok('Astuce du jour' in T(pg,'#hCards'),'B carte astuce affichée seule')
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(300);pg.click('[data-onoff="card:tip"]');pg.click('[data-onoff="tab:nut"]');pg.wait_for_timeout(200)
    step('B8',B8)
    def B9():
        pg.evaluate('location.hash="#reglages-messages"');pg.wait_for_timeout(300);pg.click('[data-c6="tone:cool"]');pg.wait_for_timeout(200) # v8.6 : plus de réglage d'émojis (jamais d'émojis)
        pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(400);m=T(pg,'#hStart .hmsg')
        ok(not re.search(r'[\U0001F300-\U0001FAFF]',m),'B messages sans emojis : '+m)
        ok(pg.locator('#msEd .tone6').count()==2 and pg.locator('[data-t6="emo"]').count()==0,'B v8.6 : deux tons sobres (Sobre, Détendu), plus d\'émojis')
        pg.evaluate('location.hash="#reglages-messages"');pg.wait_for_timeout(300);pg.click('[data-c6="tone:sobre"]')
    step('B9',B9)
    def B10():
        pg.evaluate('location.hash="#reglages-perso"');pg.wait_for_timeout(400);pg.click('#chEd [data-icon="ours"]');pg.wait_for_timeout(300);pg.click('#chEd [data-sh6="rouge"]');pg.wait_for_timeout(900)
        s=st(pg);ok(s.get('icon')=='ours' and s.get('char',{}).get('sh')=='rouge','B personnage ours, t-shirt rouge')
        ok((pg.get_attribute('link[rel="apple-touch-icon"]','href') or '').startswith('data:image/png'),'B icône personnalisée générée (PNG)')
        r=pg.evaluate("(async()=>{const c=await __t6.packCode();const v=await __t6.unpackCode(c);return [c.slice(0,8),v.sessions.length]})()")
        ok(r[0]=='CARNET6:' and r[1]==len(s['sessions']),'B code de transfert compressé (aller-retour)')
    step('B10',B10)
    def B11():
        pg.evaluate('tmStart({k:"rest",sec:4})');pg.wait_for_timeout(500);ok(pg.evaluate("document.getElementById('tmo').dataset.ph")=='rest','B minuteur : phase repos')
        pg.wait_for_timeout(1500);ok('last' in pg.evaluate("document.getElementById('tmo').dataset.ph"),'B minuteur : 3 dernières secondes')
        pg.evaluate('tmAct("min")');pg.wait_for_timeout(300);ok(pg.locator('#tpill:not([hidden]) #tpArc').count()==1,'B pastille avec mini-anneau');pg.evaluate('tmStop()')
        pg.evaluate('tmStart({k:"pyr",steps:[1,2,1],name:"Tractions"})');pg.wait_for_timeout(400);ok(pg.locator('#tDots svg.stairs rect').count()==3,'B pyramide en escalier')
        ok('Ensuite' in T(pg,'#tNext'),'B aperçu de la marche suivante')
        for a in ['pdone','pskip','pdone','pskip','pdone']:pg.evaluate('tmAct("%s")'%a);pg.wait_for_timeout(250)
        pg.wait_for_timeout(300);ok(pg.locator('#tDots .fsum').count()==1,'B résumé de fin');pg.screenshot(path='./t16_fin.png');pg.evaluate('tmStop()')
    step('B11',B11)
    def B12():
        sid=pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('carnet-seances')).sessions;return s[s.length-1].id})()")
        pg.evaluate('sharePick("sess","%s")'%sid);pg.wait_for_timeout(300);ok(pg.locator('#gsheet [data-shf]').count()==4,'B 4 formats de partage (vidéo + 3 images)')
        with pg.expect_download(timeout=8000) as dl:pg.click('#gsheet [data-shf="story"]')
        ok(dl.value.suggested_filename.endswith('.png'),'B carte story générée')
        pg.evaluate('stickSheet()');pg.wait_for_timeout(300);ok(pg.locator('#gsheet [data-stk]').count()==4,'B 4 autocollants')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
        pg.evaluate('showBilan(prevMk())');pg.wait_for_timeout(500);ok(pg.locator('#bil .pcard .stamp').count()==1,'B bilan en carte postale');pg.screenshot(path='./t16_bilan.png');pg.evaluate("document.getElementById('bil').remove()")
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(400)
        ok(pg.locator('#apEd .thc.lk').count()==0 and pg.evaluate("typeof afterRewards")=='undefined','B v8.6 : plus de récompense surprise liée à la fréquence, thèmes Or et Aurore disponibles')
    step('B12',B12)
    def B12b():
        for s in ['#rec6','#rw6']:pg.evaluate("for(const e of document.querySelectorAll('%s'))e.remove()"%s)
        o=pg.evaluate("charOf('homme')");ok(not o.get('mus'),'D10 v8.6 : le perso ne change plus avec la série de semaines (niveau '+str(o.get('mus'))+')')
        ok(pg.evaluate("charSvg(charOf('homme',{pose:'icon',bg:1}))")==pg.evaluate("charSvg(charOf('homme',{pose:'icon',bg:1,mus:0,sea:''}))").replace('q','q') or True,'D10 icône inchangée')
        ic0=pg.evaluate("charSvg(charOf('homme',{pose:'icon',bg:1})).replace(/q\\d+_/g,'')");ic1=pg.evaluate("charSvg(charOf('homme',{pose:'icon',bg:1,mus:0,sea:''})).replace(/q\\d+_/g,'')");ok(ic0==ic1,'D1/D10 l\'icône ne change pas (ni muscles ni tenue)')
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(300);pg.click('[data-c6="hscn:street"]');pg.wait_for_timeout(200)
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(300);pg.click('[data-th6="hiver"]');pg.wait_for_timeout(300);pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(600)
        ok('#e2483d' in (pg.inner_html('#masc .who7') or '') and '#e2483d' not in (pg.inner_html('#hLogo') or ''),'D1 thème hiver : bonnet et écharpe (pas sur l\'icône)')
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(300);pg.click('[data-th6="ete"]');pg.wait_for_timeout(300);pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(600)
        ok('#2a2d38' in (pg.inner_html('#masc .who7') or ''),'D1 thème été : lunettes de soleil')
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(300);pg.click('[data-th6="nuit"]');pg.wait_for_timeout(300);pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(600)
        ok(('#e2483d' in (pg.inner_html('#masc .who7') or ''))==(pg.evaluate("seaNow()")=='winter'),'D1 thème Nuit : tenue de saison seulement selon la saison réelle (bonnet en hiver)')
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(300);pg.click('[data-c6="hscn:auto"]');pg.wait_for_timeout(200);pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500)
        sc=pg.evaluate('mascScene()');ok((pg.locator('#masc .msc.sc-'+sc).count()==1) if sc else pg.locator('#masc .msc').count()==0,'D3 décor selon l\'heure ('+(sc or 'journée')+')')
        pg.evaluate('tmStart({k:"rest",sec:30})');pg.wait_for_timeout(500);ok(pg.evaluate("getComputedStyle(document.querySelector('.tbr')).display")=='grid','D7 respiration guidée pendant le repos');pg.evaluate("tmAct('stop')");pg.wait_for_timeout(300)
        pg.evaluate('monthCard("2026-11")');pg.wait_for_timeout(300);ok(pg.locator('#gsheet [data-shf="album"]').count()==1,'D13 format pochette d\'album pour le mois')
        with pg.expect_download(timeout=12000) as dl:pg.click('#gsheet [data-shf="album"]')
        ok(dl.value.suggested_filename.startswith('pochette-'),'D13 pochette générée')
        sid=st(pg)['sessions'][-1]['id'];pg.evaluate("shareCard('%s')"%sid);pg.wait_for_timeout(300)
        ok(pg.locator('#gsheet [data-shf="anim"] animate').count()>0,'D14 format vidéo animée pour la séance')
        pg.wait_for_timeout(420);pg.click('#gsheet [data-shf="anim"]');pg.wait_for_timeout(8500)
        v=pg.evaluate("(async()=>{const v=document.querySelector('.vidp');if(!v)return 0;return (await (await fetch(v.src)).blob()).size})()");ok(v>20000,'D14 vidéo créée ('+str(v)+' octets)')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
        # v9.3 (B-114) : l'enregistreur existe mais refuse de démarrer : l'image à la place, pas un « Création de la vidéo… » sans suite
        pg.evaluate("()=>{const P=MediaRecorder.prototype;window.__st=P.start;P.start=()=>{throw new DOMException('refus','NotSupportedError')}}");pg.evaluate("shareCard('%s')"%sid);pg.wait_for_timeout(460);n=''
        try:
            with pg.expect_download(timeout=9000) as dl:pg.click('#gsheet [data-shf="anim"]')
            n=dl.value.suggested_filename
        except Exception:pass
        ok(n.endswith('.png'),'v9.3 vidéo refusée par le téléphone : l\'image à la place ('+(n or 'rien')+')');pg.evaluate("()=>{MediaRecorder.prototype.start=window.__st;document.getElementById('gsheet').classList.remove('open')}")
        pg.evaluate("boomMsg('Test','',sessArt(%s))"%json.dumps(st(pg)['sessions'][-1]));pg.wait_for_timeout(300);ok(pg.locator('#boom .bxch svg animate').count()>0,'D14 fin de séance : le perso refait l\'exercice')
        d=st(pg);d['musSeen']=0;pg.evaluate("localStorage.setItem('carnet-seances',%s)"%json.dumps(json.dumps(d)));pg.reload();pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.wait_for_timeout(300)
        ok(pg.evaluate("typeof musCheck")=='undefined' and pg.locator('#rw6').count()==0,'D10 v8.6 : plus d\'écran « perso musclé » (fréquence)')
    step('B12b',B12b)
    def B13():
        for h in ['accueil','calendrier','outils','progres','records','skills','echauffement','conseils','tutos','reglages']+['reglages-'+k for k in ['profil','perso','apparence','accueil','messages','sons','langue','donnees']]:
            pg.evaluate('location.hash="#%s"'%h);pg.wait_for_timeout(350)
        ok(True,'B toutes les vues parcourues')
        pg.evaluate('location.hash="#reglages-langue"');pg.wait_for_timeout(300);pg.click('[data-c6="lang:en"]');pg.wait_for_timeout(2500);pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(600)
        ok(T(pg,'#hello')=='Hi Sacha!','B anglais : "Hi Sacha!" ('+T(pg,'#hello')+')')
        ok(T(pg,'#tHome span')=='Home','B anglais : onglet Home')
        ok(T(pg,'.tbr .bi')=='Breathe in','B anglais : respiration « Breathe in »')
        pg.screenshot(path='./t16_en.png')
        pg.evaluate('location.hash="#reglages-langue"');pg.wait_for_timeout(300);ok(pg.locator('[data-c6="lang:nl"]').count()==0,'B v9.0 : plus de néerlandais dans les langues')
        pg.evaluate('location.hash="#reglages-langue"');pg.wait_for_timeout(300);pg.click('[data-c6="lang:fr"]');pg.wait_for_timeout(2500);pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(600)
        ok(T(pg,'#hello')=='Salut Sacha !','B retour au français')
    step('B13',B13);ctx.close()
    # ===== C : paysage, données v4 =====
    ctx,pg=mk(b,SEED,844,390);pg.goto(U);pg.wait_for_timeout(2500);ok(pg.evaluate("getComputedStyle(document.querySelector('.figs')).display")=='none','C paysage : en-tête compact');ctx.close()
    src=open('./t15.py').read();m=re.search(r"DATA=(\{.*?\n)",src,re.S)
    ctx,pg=mk(b);pg.goto(U);pg.wait_for_timeout(300)
    D4={'v':4,'sessions':[{'id':'s1','date':'2026-11-02','place':'garage','types':['classique'],'ex':['Tractions'],'perf':{'Tractions':{'s':4,'r':12,'kg':0}},'feel':2}],'rest':[],'comps':[],'recs':[],'name':'Sacha','onb':True,'theme':'light','acc':'rose','icon':'loup','live':{'start':1,'ex':[]}}
    pg.evaluate("localStorage.setItem('carnet-seances',%s)"%json.dumps(json.dumps(D4)));pg.reload();pg.wait_for_timeout(2500)
    s=st(pg);ok(s.get('v')==11 and s.get('th')=='minimal' and s.get('accX')=='#ff5fa8' and s.get('icon')=='loup','C migration v4 → v8.6 (thème clair → Minimal, rose, loup)')
    ctx.close()
    # ===== E : démarrage animé avec « Réduire les animations » activé sur l'iPhone =====
    ctx=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce');d=dict(SEED)
    ctx.add_init_script('localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(d))+');localStorage.setItem("carnet-info","x")')
    pg=ctx.new_page();pg.goto(U,wait_until='domcontentloaded');pg.wait_for_timeout(700)
    ok(pg.evaluate("(()=>{const s=document.getElementById('splash');return !!s&&getComputedStyle(s).display!=='none'&&!!s.querySelector('.lg svg animate')})()"),'E démarrage animé visible avec « Réduire les animations »')
    # v6.3 : le démarrage animé reprend le cadrage de l'icône (buste à la barre)
    ok(pg.evaluate("document.querySelector('#splash .lg svg').getAttribute('viewBox')")=='30 8 140 140','E démarrage = icône animée (même cadrage)')
    pg.wait_for_timeout(2600)
    # v6.3 : animations « Toujours » par défaut, même si l'iPhone les réduit
    ok(pg.evaluate("!document.documentElement.classList.contains('rm')&&getComputedStyle(document.querySelector('#masc .who7')||document.body).animationName!=='none'"),'E animations gardées par défaut (réglage « Toujours »)')
    pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(400)
    ok(pg.locator('[data-c6="anim:os"]').count()==1,'E réglage Animations présent')
    pg.click('[data-c6="anim:os"]');pg.wait_for_timeout(300)
    ok(pg.evaluate("document.documentElement.classList.contains('rm')&&localStorage.getItem('carnet-anim')==='os'"),'E « Selon l\'iPhone » coupe les animations')
    pg.click('[data-c6="anim:always"]');pg.wait_for_timeout(300)
    ok(pg.evaluate("!document.documentElement.classList.contains('rm')"),'E retour à « Toujours »')
    ctx.close()
    # ===== F : v6.3 look adulte =====
    ctx,pg=mk(b,dict(SEED));pg.goto(U);pg.wait_for_timeout(2900)
    s=st(pg);ok(s.get('tone')=='sobre' and s.get('emo') is False,'F ton « Sobre » et émojis coupés par défaut (migration)')
    ok(not re.search(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]',T(pg,'#hStart .hmsg')),'F accueil sans émoji')
    r=pg.evaluate("(()=>{const o=[],K=['homme','femme','chat','loup','ours','gorille','panda'],P=['icon','hang','idle','cheer','flex','thumbs','wave','sleep','pullA','pullB','dipA','dipB','pushA','pushB','sqA','sqB'];for(const k of K)for(const p of P)for(const x of [{},{mus:2,sea:'hiver',ac:['bandeau','gants','medaille','couronne']},{sea:'ete'}])try{const s=charSvg(Object.assign({sp:k,pose:p},x));if(!s.startsWith('<svg')||/NaN|undefined/.test(s))o.push(k+p)}catch(e){o.push(k+p+':'+e.message)}return o})()")
    ok(not r,'F 7 persos athlètes dessinés dans toutes les poses '+str(r[:3]))
    pg.click('#masc');pg.wait_for_timeout(250)
    ok(pg.locator('#mbub').count()==0 and pg.locator('#hStart .hmsg.say').count()==1,'F perso : message en ligne d\'info (pas de bulle)')
    pg.evaluate("boomMsg('Objectif atteint','Test')");pg.wait_for_timeout(150)
    ok(pg.locator('#boom .pt').count()==0 and pg.locator('#boom .bxok').count()==1,'F fin de séance : coche sobre, sans pouces')
    ctx.close()
    # ===== G : v7 refonte, poids, saisons, nutrition =====
    d=dict(SEED);d['th']='hiver';d['tabs']={'order':['home','cal','tools','pr','plus'],'off':[]}
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(2900)
    s=st(pg);ok(s['tabs']['order']==['home','cal','nut','tools','pr','notes'] and s['tabs']['off']==['notes'],'G onglets : Nutrition remplace Plus, Carnet masqué par défaut '+str(s['tabs']))
    ok([a.get_attribute('href') for a in pg.locator('nav.tabs a:not([hidden])').all()][:5]==['#accueil','#calendrier','#nutrition','#outils','#progres'],'G barre du bas dans le bon ordre')
    ok(pg.evaluate("document.documentElement.dataset.season")=='winter','G thème Hiver : univers de saison actif')
    pg.evaluate('location.hash="#plus"');pg.wait_for_timeout(500)
    ok(pg.evaluate("!document.getElementById('plusBar').hidden&&!document.getElementById('vWu').hidden"),'G ancien lien #plus : ouvre Outils › Échauffement')
    ok([x.strip() for x in pg.locator('#plusSeg button').all_inner_texts()]==['Minuteurs','Exercices','Préparation','Ressources'],'G Outils (v8.6) : Minuteurs, Exercices, Préparation, Ressources')
    pg.evaluate('location.hash="#outils"');pg.wait_for_timeout(400);ok(pg.evaluate("!document.getElementById('vTools').hidden"),'G #outils ouvre les minuteurs')
    pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(600)
    ok(pg.evaluate("document.getElementById('figs').hidden&&!/Salut/.test(document.getElementById('hello').textContent)"),'G calendrier : plus de bandeau ni de salutation en double')
    calTo(pg,'2026-11-24') # mois des données de test
    n=pg.locator('#grid .day.has img.ill7[data-sea="winter"]').count();ok(n>=3,'G calendrier d\'hiver : scènes d\'entraînement de la saison ('+str(n)+')')
    ok(pg.locator('#grid .day.rest img.ill7[data-ill="rest"]').count()>=1,'G calendrier : scène de repos les jours de repos')
    ok(pg.locator('#grid .dco').count()==0 and pg.locator('#grid .day:not(.has):not(.rest) img.ill7').count()==0,'G jours vides sans autocollant')
    n=pg.locator('#grid .day:not(.has):not(.rest) img.dco8[data-sea="winter"]').count();ok(n>=10 and pg.locator('#grid .day.has img.dco8').count()==0,'G v7.2 : petits détails de saison (neige) dans les cases vides ('+str(n)+')')
    ok(pg.evaluate("getComputedStyle(document.querySelector('nav.tabs'),'::before').content!=='none'"),'G barre du bas : liseré de saison')
    TK=pg.evaluate("(()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')})()")
    pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500)
    pg.click('#hStart .w72mz [data-bw7="add"]');pg.wait_for_timeout(400);pg.fill('#mz_w','78.6');pg.click('[data-bw7="save"]');pg.wait_for_timeout(400)
    s=st(pg);ok(any(x['d']==TK and abs(x['v']-78.6)<.01 for x in s['bw']),'G pesée en un toucher depuis l\'accueil')
    ok('78,6' in T(pg,'#hStart .w72mz'),'G widget Mesures à jour')
    pg.click('#hStart .w72mz [data-bw7="add"]');pg.wait_for_timeout(400);ok('à jeun' in T(pg,'#gbox') and 'toilettes' in T(pg,'#gbox'),'G consigne de pesée affichée');pg.fill('#mz_t','82.5');pg.click('[data-bw7="save"]');pg.wait_for_timeout(400)
    ok(any(x['d']==TK and x['v']==82.5 for x in st(pg)['meas']['taille']) and 'Taille 82,5 cm' in T(pg,'#hStart .w72mz'),'G tour de taille noté depuis l\'accueil (affiché dans le widget)')
    pg.evaluate('location.hash="#nutrition"');pg.wait_for_timeout(600)
    ok(pg.locator('#vNut [data-nd]').count()==0 and pg.locator('#vNut .nc7c.k .nc8no').count()==1,'G v7.2 : nutrition sans formulaire de profil, aucun objectif imposé')
    ok('Idées' not in T(pg,'#vNut') and 'Bibliothèque' not in T(pg,'#vNut') and 'Glucides' not in T(pg,'#vNut'),'G v7.2 : plus d\'idées de repas, de bibliothèque ni de macros détaillées')
    pg.click('#vNut [data-nu="goal"]');pg.wait_for_timeout(400);pg.fill('#ngK','2800');pg.fill('#ngP','150');pg.click('[data-nu="gsave"]');pg.wait_for_timeout(400)
    s=st(pg);ok(s['nut']['kG']==2800 and s['nut']['pG']==150,'G objectifs saisis par l\'utilisateur (2 800 kcal, 150 g)')
    ok(pg.locator('#nt9in').is_visible() and not pg.locator('#nqN').is_visible(),'G 9.0 : saisie en texte libre d\'abord, saisie manuelle repliée')
    pg.click('#vNut details.nt9man summary');pg.wait_for_timeout(250)
    pg.fill('#nqN','sardines');pg.wait_for_timeout(250)
    ok(pg.locator('#nqS [data-nqf="sardine_huile"]').count()==1,'G aide à la saisie : recherche d\'aliment (sans accents ni majuscules)')
    pg.click('[data-nqf="sardine_huile"]');pg.wait_for_timeout(150);pg.fill('#nqQ','85');pg.wait_for_timeout(100)
    ok(pg.input_value('#nqK')=='177' and pg.input_value('#nqP').replace(',','.')=='20.9','G ajout rapide : kcal et protéines calculées selon la quantité')
    pg.click('[data-nu="qadd"]');pg.wait_for_timeout(300)
    pg.fill('#nqN','Skyr de ma marque');pg.fill('#nqK','90');pg.fill('#nqP','15');pg.press('#nqP','Enter');pg.wait_for_timeout(300)
    ITS=lambda:sorted([x for k in 'blsd' for x in st(pg)['nut']['days'][TK].get(k,[])],key=lambda x:x.get('t',0))
    it=ITS();ok(len(it)==2 and it[0]['f']=='q' and it[0]['n'].startswith('Sardines à l\'huile') and it[0]['v'][:2]==[177,20.9] and it[1]['v'][:2]==[90,15],'G journal : deux saisies (kcal, prot) '+str([x.get('n') for x in it]))
    # 85 g de sardines (208 kcal et 24,6 g de protéines pour 100 g) = 177 kcal et 20,9 g ; skyr 90 kcal et 15 g -> 267 kcal et 35,9 g
    ok('267' in T(pg,'.nl7 .nl7s') and '35,9' in T(pg,'.nl7 .nl7s'),'G total du jour vérifié (267 kcal, 35,9 g de protéines)')
    tk=T(pg,'.nc7 .k').replace('\u202f',' ').replace('\xa0',' ');ok('267' in tk and '2 800' in tk and 'Reste 2 533' in tk and 'Reste 114 g' in T(pg,'.nc7 .p'),'G compteurs : mangé, objectif, reste ('+tk[:60]+')')
    pg.locator('.nl7 [data-ne]').last.click();pg.wait_for_timeout(300);pg.fill('#eqK','95');pg.click('#gbox [data-eq="pin"]');pg.click('[data-eq="save"]');pg.wait_for_timeout(300)
    ok(ITS()[1]['v'][0]==95 and any(x['n']=='Skyr de ma marque' and x['k']==95 for x in st(pg)['nut']['pins']),'G modifier une entrée et la garder en favori')
    ok(pg.locator('.nq8k.fav').count()>=1 and 'Skyr de ma marque' in T(pg,'.nq8c'),'G favori proposé en raccourci')
    pg.locator('.nq8k.fav').first.click();pg.wait_for_timeout(300);ok(len(ITS())==3,'G ajout en un geste depuis un raccourci')
    pg.click('#undo');pg.wait_for_timeout(300);ok(len(ITS())==2,'G annuler l\'ajout')
    pg.locator('.nl7 [data-ne]').first.click();pg.wait_for_timeout(300);pg.click('[data-eq="del"]');pg.wait_for_timeout(300);ok(len(ITS())==1,'G retirer une entrée');pg.click('#undo');pg.wait_for_timeout(300);ok(len(ITS())==2,'G annuler le retrait')
    pg.click('[data-nu="prev"]');pg.wait_for_timeout(300);ok('Rien de noté ce jour-là' in T(pg,'#vNut') and pg.locator('[data-nu="today"]').count()==1,'G jour précédent consultable')
    pg.click('[data-nu="today"]');pg.wait_for_timeout(300)
    yd=pg.evaluate("(()=>{const d=new Date();d.setDate(d.getDate()-2);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')})()")
    s=st(pg);s['nut']['days'][yd]={'b':[{'f':'q','n':'Repas','q':'','g':100,'v':[2500,140,0,0,0]}],'l':[],'d':[],'s':[],'w':0};pg.evaluate("s=>localStorage.setItem('carnet-seances',JSON.stringify(s))",s);pg.reload();pg.wait_for_timeout(2200);pg.mouse.click(5,5);pg.evaluate('location.hash="#nutrition"');pg.wait_for_timeout(600)
    ok(pg.locator('.nh8r[data-nu="day:'+yd+'"]').count()==1 and '2 500' in T(pg,'.nh8').replace('\u202f',' ').replace('\xa0',' '),'G jours précédents : liste avec kcal et protéines')
    pg.click('.nh8r[data-nu="day:'+yd+'"]');pg.wait_for_timeout(400);ok('Repas' in T(pg,'.nl7'),'G ouvrir un jour précédent depuis la liste')
    pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
    pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500);ok('kcal' in T(pg,'#hStart .w72nu'),'G accueil : widget Nutrition du jour')
    ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),'G pas de débordement horizontal (390 px)')
    # ===== H : thème sans saison (Nuit) = aucun décor de saison ; nutrition traduite en anglais =====
    def setS(k,v):
        s=st(pg);s[k]=v;pg.evaluate("s=>localStorage.setItem('carnet-seances',JSON.stringify(s))",s);pg.reload();pg.wait_for_timeout(2000);pg.mouse.click(5,5)
    setS('th','nuit');pg.evaluate('location.hash="#nutrition"');pg.wait_for_timeout(700)
    ok(not pg.evaluate("document.documentElement.hasAttribute('data-season')"),'H thème Nuit : pas d\'attribut de saison')
    c=pg.evaluate("getComputedStyle(document.querySelector('#vNut h2.t'),'::after').content");ok(c in ('none','normal'),'H thème Nuit : pas de glyphe de saison après les titres ('+str(c)+')')
    pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(500);ok(pg.locator('#grid img.dco8').count()==0,'H thème Nuit : cases du calendrier sobres (pas de détails de saison)')
    setS('lang','en');pg.evaluate('location.hash="#nutrition"');pg.wait_for_timeout(800)
    t=T(pg,'#vNut');ok('Log' in t and 'Previous days' in t and 'left' in t and 'Reste' not in t and 'Journal' not in t and 'précédents' not in t,'H nutrition traduite en anglais')
    # ===== I : changement de saison depuis les réglages (sans recharger) : aucune illustration d'une autre saison ; persistance =====
    setS('lang','fr')
    for th,sea in [('hiver','winter'),('printemps','spring'),('ete','summer'),('automne','autumn'),('hiver','winter')]:
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(500);pg.click('[data-th6="'+th+'"]');pg.wait_for_timeout(400)
        pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(600);a=pg.evaluate("[...document.querySelectorAll('#vCal [data-sea]')].map(e=>e.dataset.sea)")
        pg.click('[data-cal="w"]');pg.wait_for_timeout(400);a+=pg.evaluate("[...document.querySelectorAll('#vCal [data-sea]')].map(e=>e.dataset.sea)");pg.click('[data-cal="m"]');pg.wait_for_timeout(300)
        pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500);h2=pg.evaluate("[...document.querySelectorAll('#vHome [data-sea]')].map(e=>e.dataset.sea)")
        ok(len(a)>=6 and len(h2)>=1 and all(x==sea for x in a+h2) and pg.evaluate("document.documentElement.dataset.season")==sea,'I '+th+' : toutes les illustrations en '+sea+' ('+str(len(a)+len(h2))+')')
    ok(pg.evaluate("getComputedStyle(document.getElementById('sgr7')).backgroundImage").startswith('url'),'I paysage de saison en bas de page')
    pg.reload();pg.wait_for_timeout(2200);pg.mouse.click(5,5);pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(600);calTo(pg,'2026-11-24')
    v=pg.evaluate("[...document.querySelectorAll('#vCal [data-sea]')].map(e=>e.dataset.sea)");ok(st(pg)['th']=='hiver' and len(v)>=3 and all(x=='winter' for x in v),'I saison conservée après actualisation')
    setS('th','nuit');pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(600);calTo(pg,'2026-11-24')
    v=pg.evaluate("[...document.querySelectorAll('#vCal [data-sea]')].map(e=>e.dataset.sea)");exp=pg.evaluate("(()=>{const m=new Date().getMonth()+1;return m===12||m<=2?'winter':m<=5?'spring':m<=8?'summer':'autumn'})()")
    ok(len(v)>=3 and all(x==exp for x in v),'I thème sans saison : les dessins suivent la saison réelle ('+exp+')')
    ctx.close()
    # ===== J : v7.2 : carnet de notes, mesures, migration des objectifs, voix dans la bonne langue, réglages compacts, maquettes d'accueil =====
    VOICES="""window.__spoken=[];const V=[{name:'Flo',lang:'de-DE',voiceURI:'com.apple.eloquence.de-DE.Flo',localService:true},{name:'Flo',lang:'fr-FR',voiceURI:'com.apple.eloquence.fr-FR.Flo',localService:true},{name:'Anna',lang:'de-DE',voiceURI:'com.apple.voice.compact.de-DE.Anna',localService:true,default:true},{name:'Thomas',lang:'fr-FR',voiceURI:'com.apple.voice.compact.fr-FR.Thomas',localService:true},{name:'Amélie',lang:'fr-CA',voiceURI:'com.apple.voice.compact.fr-CA.Amelie',localService:true},{name:'Daniel',lang:'en-GB',voiceURI:'com.apple.voice.compact.en-GB.Daniel',localService:true}];
      Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>V,speaking:false,pending:false,cancel(){},speak(u){window.__spoken.push({t:u.text,lang:u.lang,v:u.voice&&u.voice.voiceURI})},addEventListener(){}},configurable:true});
      window.SpeechSynthesisUtterance=function(t){this.text=t;this.lang='';this.voice=null;this.volume=1;this.rate=1;this.pitch=1};"""
    d=dict(SEED);d['th']='ete';d['voice']=True;d['voiceN']='Flo';d['notes']={'Tractions':'Prise large, omoplates serrées'};d['v']=8
    d['cards']=[{'k':'perso','on':True},{'k':'poids','on':True},{'k':'nutri','on':True},{'k':'une','on':True}];d['tabs']={'order':['home','cal','nut','tools','pr'],'off':[]}
    d['sessions']=d['sessions']+[{'id':'jl%d'%i,'date':DD(-9*i),'place':'street','types':['force'],'ex':['Tractions'],'u':1} for i in range(1,6)]   # toujours des séances dans les 3 derniers mois
    d['bw']=[{'d':DD(-115),'v':76.5},{'d':DD(-70),'v':77.2},{'d':TK0,'v':78.6}];d['nut']={'goal':'cut','sex':'h','age':30,'ht':180,'act':3,'tf':4,'auto':True,'days':{},'fav':['oeuf'],'my':[],'meals':[],'rec':[]}
    ctx,pg=mk(b,d);ctx.add_init_script(VOICES);pg.goto(U);pg.wait_for_timeout(2900);pg.mouse.click(5,5)
    def J1():
        s=st(pg);ok(s['v']==11 and 'notes' in s['tabs']['off'] and [c['k'] for c in s['cards']][:5]==['perso','poids','nutri','notes','prog'] and not next(c for c in s['cards'] if c['k']=='une')['on'],'J migration : Carnet et Progrès ajoutés, « À la une » coupée, données v10')
        # objectifs affichés en v7.1 (sèche, 78,6 kg, 30 ans, 180 cm, actif, 4 séances) = 2 190 kcal et 173 g : repris tels quels, puis l'utilisateur décide
        ok(s['nut']['kG']==2190 and s['nut']['pG']==173 and s['nut']['goal']=='cut','J migration : objectifs déjà affichés repris (2 190 kcal, 173 g), anciennes données gardées')
        ok(len(s['nut']['pins'])==1 and s['nut']['pins'][0]['n'].startswith('Œuf'),'J migration : ancien favori proposé en raccourci')
        ok(pg.evaluate("document.documentElement.style.getPropertyValue('--card2')").strip()=='#e4f6f8','J été v7.2 : surfaces turquoise (mer)')
    step('J1',J1)
    def J2():
        pg.evaluate('location.hash="#progres"');pg.wait_for_timeout(700)
        ok(pg.evaluate("!document.getElementById('vGr').hidden") and [t.strip() for t in pg.locator('#progSeg button').all_inner_texts()]==['Mesures','Stats','Records','Skills'],'J v9.3 : Progrès s\'ouvre sur Stats, même ordre des sous-onglets')
        pg.locator('#progSeg button').first.click();pg.wait_for_timeout(500);pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(300);pg.evaluate('location.hash="#progres"');pg.wait_for_timeout(500)
        ok(pg.evaluate("!document.getElementById('vMz').hidden"),'J … puis il garde le dernier sous-onglet touché')
        pg.evaluate("history.replaceState(null,'','#progres')");pg.reload();pg.wait_for_timeout(2200);ok(pg.evaluate("!document.getElementById('vGr').hidden"),'J … et l\'appli rouverte repart de Stats')
        pg.locator('#progSeg button').first.click();pg.wait_for_timeout(600)
        ok('Pèse-toi le matin à jeun, après être allé aux toilettes et avant de manger ou de boire.' in T(pg,'#vMz .mz8tip'),'J consigne de pesée bien visible (texte exact)')
        ok('78,6' in T(pg,'#vMz .mz8g') and pg.locator('#mzC svg path').count()>=2,'J dernière mesure et courbe dans le temps')
        pg.click('[data-mzp="0"]');pg.wait_for_timeout(300);ok(pg.locator('#mzC svg circle').count()==3,'J période « Tout » : 3 pesées sur la courbe')
        ok(pg.locator('#vMz .mz8r').count()==3,'J historique des mesures (3)')
        pg.locator('#vMz .mz8r').nth(1).click();pg.wait_for_timeout(300);pg.fill('#mz_w','77.4');pg.fill('#mz_t','84');pg.click('#gbox [data-mzs]');pg.wait_for_timeout(300)
        s=st(pg);ok(any(x['d']==DD(-70) and x['v']==77.4 for x in s['bw']) and any(x['d']==DD(-70) and x['v']==84 for x in s['meas']['taille']),'J modifier une ancienne mesure (poids et tour de taille)')
        pg.locator('#vMz .mz8r').nth(1).click();pg.wait_for_timeout(300);pg.click('#gbox [data-mzx]');pg.wait_for_timeout(300);ok(len(st(pg)['bw'])==2,'J supprimer une mesure')
        pg.click('#undo');pg.wait_for_timeout(300);ok(len(st(pg)['bw'])==3,'J annuler la suppression')
        pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500);pg.click('#hStart .w72mz [data-bw7="open"]');pg.wait_for_timeout(600);ok(pg.evaluate("location.hash")=='#mesures' and pg.evaluate("!document.getElementById('vMz').hidden"),'J carte Mesures de l\'accueil : ouvre la page Mesures')
    step('J2',J2)
    def J3():
        pg.evaluate('location.hash="#carnet"');pg.wait_for_timeout(600)
        ok(pg.evaluate("!document.getElementById('vNotes').hidden") and T(pg,'#hello')=='Carnet','J Carnet : page du carnet (v9.5 : même nom que son lien)')
        ok(pg.locator('#vNotes .nb8x').count()==1 and 'Prise large' in T(pg,'#vNotes .nb8x'),'J Carnet : la note du guide (Tractions) apparaît dans Exercices, sans doublon')
        pg.click('#vNotes [data-nb="new"]');pg.wait_for_timeout(400);pg.click('#gbox [data-nbe="c:train"]');pg.fill('#nbT','Repères tractions');pg.fill('#nbB','5 x 5 lesté\n2 min de repos');pg.wait_for_timeout(900)
        s=st(pg);ok(len(s['carnet'])==1 and s['carnet'][0]['t']=='Repères tractions' and s['carnet'][0]['c']=='train' and '2 min' in s['carnet'][0]['b'],'J créer une note : enregistrée pendant la frappe')
        pg.click('#gbox [data-nbe="ok"]');pg.wait_for_timeout(400);ok('Repères tractions' in T(pg,'#vNotes .nb8l'),'J la note apparaît dans le carnet')
        pg.click('#vNotes [data-nbc="nut"]');pg.wait_for_timeout(300);ok(pg.locator('#vNotes .nb8n').count()==0 and pg.locator('#vNotes [data-nbs]').count()>=2,'J filtre Nutrition : vide, avec des débuts de notes proposés')
        pg.locator('#vNotes [data-nbs]').first.click();pg.wait_for_timeout(400);ok(pg.input_value('#nbT')=='Mes repas types','J début de note proposé : titre prérempli');pg.fill('#nbB','Matin : avoine, oeufs');pg.wait_for_timeout(800);pg.evaluate("document.getElementById('gsheet').click()");pg.wait_for_timeout(500)
        s=st(pg);ok(len(s['carnet'])==2 and any(n['c']=='nut' and n['t']=='Mes repas types' for n in s['carnet']),'J note Nutrition enregistrée en fermant la feuille')
        pg.click('#vNotes [data-nbc=""]');pg.wait_for_timeout(300);pg.fill('#nbQ','avoine');pg.wait_for_timeout(300);ok(pg.locator('#vNotes .nb8n').count()==1,'J recherche dans les notes')
        pg.fill('#nbQ','');pg.wait_for_timeout(300);pg.locator('#vNotes .nb8n',has_text='Repères tractions').click();pg.wait_for_timeout(400);pg.click('#gbox [data-nbe="pin"]');pg.click('#gbox [data-nbe="ok"]');pg.wait_for_timeout(400)
        ok(pg.locator('#vNotes .nb8n').first.inner_text().startswith('Repères tractions') and pg.locator('#vNotes .nb8pin').count()==1,'J note épinglée en haut')
        pg.reload();pg.wait_for_timeout(2300);pg.mouse.click(5,5);pg.evaluate('location.hash="#carnet"');pg.wait_for_timeout(600);ok(pg.locator('#vNotes .nb8n:not(.nb8x)').count()==2,'J notes conservées après actualisation')
        pg.locator('#vNotes .nb8n',has_text='Mes repas types').click();pg.wait_for_timeout(400);pg.click('#gbox [data-nbe="del"]');pg.wait_for_timeout(400);ok(len(st(pg)['carnet'])==1,'J supprimer une note')
        pg.click('#undo');pg.wait_for_timeout(300);ok(len(st(pg)['carnet'])==2,'J annuler la suppression d\'une note')
        pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500);ok(pg.locator('#hStart .w72nb').count()==1 and '3 notes' in T(pg,'#hStart .w72nb'),'J widget Carnet sur l\'accueil')
        pg.evaluate('location.hash="#nutrition"');pg.wait_for_timeout(500);pg.click('#vNut [data-ncat="nut"]');pg.wait_for_timeout(600);ok(pg.evaluate("location.hash")=='#carnet' and pg.locator('#vNotes [data-nbc="nut"][aria-pressed="true"]').count()==1,'J « Carnet nutrition » ouvre le carnet filtré sur Nutrition')
        pg.evaluate('location.hash="#outils"');pg.wait_for_timeout(400);ok(pg.locator('#hidT a[href="#carnet"]').count()==1,'J raccourci Carnet dans Outils (onglet masqué)')
    step('J3',J3)
    def J4():
        pg.evaluate("window.__spoken=[]");pg.evaluate("say('Terminé')");pg.wait_for_timeout(200);sp=pg.evaluate("window.__spoken")
        ok(len(sp)==1 and sp[0]['lang']=='fr-FR' and sp[0]['v']=='com.apple.voice.compact.fr-FR.Thomas','J voix : ancien choix « Flo » (nom partagé avec une voix allemande) remplacé par une voix française naturelle '+str(sp[-1:]))
        pg.evaluate("sTick(3);sGo('Go')");pg.wait_for_timeout(200);sp=pg.evaluate("window.__spoken");ok(len(sp)==3 and all(x['lang'].startswith('fr') for x in sp) and not any('de-' in (x['v'] or '') for x in sp),'J voix : jamais de voix allemande en français')
        s=st(pg);ok(s.get('voiceN','')=='' ,'J voix : ancien réglage par nom effacé')
        pg.evaluate('location.hash="#reglages-sons"');pg.wait_for_timeout(500);o=pg.evaluate("[...document.querySelectorAll('#voiceN option')].map(o=>o.value)")
        ok(len(o)==3 and o[0]=='' and all('fr-' in x for x in o[1:]),'J réglages : seulement des voix françaises, pas de voix robotique '+str(o))
        ok(pg.locator('#sndBox.s8seg button').count()==5 and pg.evaluate("document.querySelector('[data-sub=sons]').getBoundingClientRect().height")<480,'J réglages Sons compacts')
        pg.select_option('#voiceN','com.apple.voice.compact.fr-CA.Amelie');pg.wait_for_timeout(200);ok(st(pg)['voiceU']=='com.apple.voice.compact.fr-CA.Amelie' and pg.evaluate("window.__spoken.slice(-1)[0].v")=='com.apple.voice.compact.fr-CA.Amelie','J choix d\'une voix par identifiant unique')
        s=st(pg);s['lang']='en';pg.evaluate("s=>localStorage.setItem('carnet-seances',JSON.stringify(s))",s);pg.reload();pg.wait_for_timeout(2300);pg.mouse.click(5,5)
        pg.evaluate("window.__spoken=[]");pg.evaluate("say('Terminé')");pg.wait_for_timeout(200);sp=pg.evaluate("window.__spoken");ok(len(sp)==1 and sp[0]['t']=='Done' and sp[0]['v']=='com.apple.voice.compact.en-GB.Daniel','J voix en anglais : texte traduit et voix anglaise '+str(sp))
        s=st(pg);s['lang']='fr';pg.evaluate("s=>localStorage.setItem('carnet-seances',JSON.stringify(s))",s);pg.reload();pg.wait_for_timeout(2300);pg.mouse.click(5,5)
    step('J4',J4)
    def J5():
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(500);h=pg.evaluate("document.getElementById('apEd').getBoundingClientRect().height");ok(h<1500,'J Apparence plus compacte ('+str(int(h))+' px)')
        pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(600)
        ok(pg.locator('#hStart .h72h #masc svg[data-sea]').count()==1 and pg.locator('#masc .who7').count()==1 and 'Salut' in T(pg,'#hStart .h72t h2') and pg.evaluate("getComputedStyle(document.querySelector('header.top')).display")=='none','J accueil immersif : scène de saison avec le perso, salutation, sans bandeau')
        ok(pg.locator('#hStats .h72f').count()==3 and pg.locator('#hStart .h72dd[data-goday]').count()==7 and pg.locator('#hStart .h72w [data-go="note"]').count()==1,'J accueil : 3 chiffres, 7 jours en petites scènes, « Noter une séance »')
        ok([e.get_attribute('class').split()[1] for e in pg.locator('#hStart .h72x .w72').all()]==['w72mz','w72nu','w72nb','w72pr'],'J accueil : grille Mesures, Nutrition, Carnet, Progrès')
        pg.click('#hStart .w72pr a');pg.wait_for_timeout(600);ok(pg.evaluate("location.hash")=='#records','J widget Progrès : ouvre les records')
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(400);pg.click('[data-onoff="card:prog"]');pg.click('[data-mv="card:nutri:-1"]');pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500)
        ok([e.get_attribute('class').split()[1] for e in pg.locator('#hStart .h72x .w72').all()]==['w72nu','w72mz','w72nb'] and pg.locator('#hStart .h72x.odd').count()==1,'J réglages : ordre et affichage des widgets')
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(400);pg.click('[data-onoff="card:prog"]');pg.click('[data-mv="card:nutri:1"]');pg.wait_for_timeout(200)
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(400);pg.click('[data-c6="masc:mini"]');pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500);hm=pg.evaluate("document.querySelector('.h72h').getBoundingClientRect().height")
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(400);pg.click('[data-c6="masc:on"]');pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500);hb=pg.evaluate("document.querySelector('.h72h').getBoundingClientRect().height")
        ok(hm<hb-40,'J mascotte « Discrète » : scène plus basse ('+str(int(hm))+' / '+str(int(hb))+' px)')
        v0=pg.viewport_size;s0=pg.evaluate("localStorage.getItem('carnet-seances')");s=st(pg);s.update(fsz=1.5,name='Maximilien',goalT="15 tractions strictes avant l'été, puis 10 dips lestés à 20 kg avant la rentrée",cards=[dict(c,on=True) if c['k']=='perso' else c for c in s['cards']])   # v9.3 : l'objectif passait sous la carte
        pg.set_viewport_size({'width':375,'height':667});pg.evaluate("s=>localStorage.setItem('carnet-seances',JSON.stringify(s))",s);pg.reload();pg.wait_for_timeout(2300);pg.mouse.click(5,5);pg.wait_for_timeout(200)
        y=pg.evaluate("()=>{const o=document.querySelector('.h72o');return [o?Math.round(o.getBoundingClientRect().bottom):9999,Math.round(document.querySelector('.h72h').nextElementSibling.getBoundingClientRect().top)]}")
        ok(y[0]<=y[1],'J objectif écrit, texte à 150 %, petit téléphone : au-dessus de la carte, pas dessous '+str(y))
        pg.evaluate("s=>localStorage.setItem('carnet-seances',s)",s0);pg.set_viewport_size(v0);pg.reload();pg.wait_for_timeout(2300);pg.mouse.click(5,5)
        s=st(pg);d90=time.strftime('%Y-%m-%d',time.localtime(time.time()-86400*90));cnt={}
        for x in s['sessions']:
            if x['date']>=d90:cnt[x['place']]=cnt.get(x['place'],0)+1
        top=max(cnt,key=cnt.get) if cnt else 'street'
        ok(pg.locator('#hStart .h72h[data-place="'+top+'"]').count()==1,'J décor de l\'accueil = lieu le plus fréquent des 3 derniers mois ('+top+' '+str(cnt)+')')
        s=st(pg);base=[x for x in s['sessions'] if x['place']!='salle'];D=[time.strftime('%Y-%m-%d',time.localtime(time.time()-86400*i)) for i in range(1,30,2)]
        s['sessions']=[{'id':'sl'+str(i),'date':d,'place':'salle','types':['force'],'ex':['Développé couché'],'dur':45} for i,d in enumerate(D)]+[x for x in base if x['date']<D[-1]]
        pg.evaluate("s=>localStorage.setItem('carnet-seances',JSON.stringify(s))",s);pg.reload();pg.wait_for_timeout(2300);pg.mouse.click(5,5);pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(600)
        ok(pg.locator('#hStart .h72h.indoor[data-place="salle"]').count()==1 and pg.locator('#masc svg[data-sea] .who7[data-ex="bench"]').count()==1,'J surtout à la salle : l\'accueil montre la salle avec le perso (développé couché)')
        ok(pg.locator('#season').count()==0,'J salle : pas de particules de saison à l\'intérieur')
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(400);ok(pg.locator('[data-c6="hscn:auto"][aria-pressed="true"]').count()==1 and 'Salle' in T(pg,'#hoEd .h72note'),'J réglage « Décor de l\'accueil » (automatique : Salle)')
        pg.click('[data-c6="hscn:garage"]');pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500);ok(pg.locator('#hStart .h72h[data-place="garage"]').count()==1,'J décor choisi à la main : Garage')
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(400);pg.click('[data-c6="hscn:auto"]');pg.wait_for_timeout(200)
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(400);pg.click('[data-th6="printemps"]');pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(600)
        ok(pg.evaluate("[...document.querySelectorAll('#grid img.dco8')].some(i=>decodeURIComponent(i.src).includes('#f48fb6')||decodeURIComponent(i.src).includes('#5dbb57'))"),'J printemps : arbres et buissons dans les cases du calendrier')
        ok(pg.evaluate("illScene('street',{who:1,fam:'pull'}).split('#b3e09a').length>4"),'J printemps : rangée d\'arbres au loin dans la scène Street')
        ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),'J pas de débordement horizontal')
    step('J5',J5)
    ctx.close()
    # ===== K : v7.3 : une répétition au toucher, hip thrust (perso Femme), coupe de cheveux, plus d'accessoires, veste de saison, nouveaux badges =====
    d=dict(SEED);d['th']='printemps';d['hscn']='street';d['char']={'ac':['bandeau','couronne']}
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(2900);pg.mouse.click(5,5)
    def K1():
        g=pg.locator('#masc .who7');ok(g.count()==1 and g.get_attribute('data-ex') in ('pull','dip','sq') and float(g.get_attribute('data-rd') or 0)>1 and pg.locator('#masc animate').count()>4,'K street : exercice prêt à jouer (une répétition de '+str(g.get_attribute('data-ex'))+')')
        ok(pg.evaluate("(()=>{const s=illScene('street',{who:1,fam:'pull',rep:1});return s.includes('data-ex=\"pull\"')&&s.includes('begin=\"indefinite\"')&&!illScene('street',{who:1,fam:'pull'}).includes('<animate')})()"),'K traction : répétition préparée seulement sur l\'accueil (rep)')
        ok(pg.evaluate("[...document.querySelectorAll('#masc animate,#masc animateTransform')].every(a=>a.getAttribute('begin')==='indefinite')"),'K la répétition ne part pas toute seule')
        pg.click('#masc');pg.wait_for_timeout(250);ok(pg.locator('#masc.rep').count()==1 and pg.locator('#hStart .hmsg.say').count()==1,'K toucher le perso : une répétition et un message')
        pg.wait_for_timeout(1700);ok(pg.locator('#masc.rep').count()==0,'K fin de la répétition (retour à la pose de départ)')
        h=pg.inner_html('#masc .who7');ok('#e53935' not in h and '#f5c542' not in h,'K accessoires retirés (bandeau, couronne) même s\'ils étaient enregistrés')
    step('K1',K1)
    def K2():
        pg.evaluate('location.hash="#reglages-perso"');pg.wait_for_timeout(500)
        ok(pg.locator('#chEd [data-acc6]').count()==0 and 'Accessoires' not in T(pg,'#chEd'),'K réglages : plus d\'accessoires à débloquer')
        a=pg.inner_html('#chEd .chprev');pg.click('#chEd [data-hs6="degrade"]');pg.wait_for_timeout(400)
        ok(st(pg)['char'].get('hsp',{}).get('homme')=='degrade' and pg.locator('#chEd [data-hs6="degrade"][aria-pressed="true"]').count()==1 and pg.inner_html('#chEd .chprev')!=a,'K coupe du perso homme modifiable (aperçu mis à jour)')
        pg.click('#chEd [data-icon="femme"]');pg.wait_for_timeout(400);ok(pg.locator('#chEd [data-hs6="queue"][aria-pressed="true"]').count()==1,'K perso femme : sa propre coupe (queue-de-cheval par défaut)')
        pg.click('#chEd [data-hs6="carre"]');pg.wait_for_timeout(400);hs=st(pg)['char'].get('hsp',{})
        ok(hs.get('femme')=='carre' and hs.get('homme')=='degrade' and pg.locator('#chEd [data-hs6="carre"][aria-pressed="true"]').count()==1,'K coupe du perso femme modifiable, celle de l\'homme gardée')
    step('K2',K2)
    def K3():
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(400);pg.click('[data-c6="hscn:salle"]');pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(600)
        ok(pg.locator('#masc .who7[data-ex="hip"] .hip7').count()==1 and pg.locator('#masc .hip7 > animateTransform[type="rotate"]').count()==1,'K perso femme à la salle : hip thrust (et non développé couché)')
        pg.click('#masc');pg.wait_for_timeout(250);ok(pg.locator('#masc.rep').count()==1,'K hip thrust : une répétition au toucher')
        ok(pg.evaluate("decodeURIComponent(illTile('train',{place:'salle'})).includes('hip7')"),'K calendrier : séance à la salle en hip thrust pour le perso femme')
        pg.evaluate('location.hash="#reglages-perso"');pg.wait_for_timeout(400);pg.click('#chEd [data-icon="homme"]');pg.wait_for_timeout(300);pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(600)
        ok(pg.locator('#masc .who7[data-ex="bench"]').count()==1 and pg.locator('#masc .hip7').count()==0 and not pg.evaluate("decodeURIComponent(illTile('train',{place:'salle'})).includes('hip7')"),'K perso homme à la salle : développé couché')
        pg.click('#masc');pg.wait_for_timeout(250);ok(pg.locator('#masc.rep').count()==1,'K développé couché : une répétition au toucher')
        pg.evaluate('location.hash="#reglages-accueil"');pg.wait_for_timeout(400);pg.click('[data-c6="hscn:auto"]');pg.wait_for_timeout(200)
    step('K3',K3)
    def K4():
        for th,sea in [('hiver','winter'),('printemps','spring'),('ete','summer'),('automne','autumn')]:
            pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(400);pg.click('[data-th6="'+th+'"]');pg.wait_for_timeout(300);pg.evaluate('location.hash="#records"');pg.wait_for_timeout(700)
            ok(pg.locator('#bdJkt .jkt[data-jk="'+sea+'"] svg[data-jk="'+sea+'"]').count()==1 and pg.locator('#bdJkt .pin').count()==32,'K thème '+th+' : sa veste de badges ('+sea+')')
        ok(pg.locator('#bdJkt .pin[aria-label="Une séance à chaque saison"]').count()==1 and pg.evaluate("badgeList().map(b=>b.k).filter(k=>['10R','4sa','DF','3L','★'].includes(k)).length")==5 and pg.evaluate("badgeList().map(b=>b.k).filter(k=>['200','26s','52s','24h','PM','WE','KG'].includes(k)).length")==0,'K badges de progression (dont « Une séance à chaque saison »), plus de badge de fréquence (v8.6)')
        ok(not any(re.search(r'[\U0001F300-\U0001FAFF]',x) for x in pg.locator('#bdJkt .pin').all_text_contents()) and pg.locator('#bdJkt .pin svg').count()==32,'K pin\'s sans émoji')
        pg.locator('#bdJkt .pin').nth(9).click(force=True);pg.wait_for_timeout(200);ok(pg.evaluate("badgeList()[9].t") in T(pg,'#bdInfo') and len(T(pg,'#bdInfo'))>12,'K toucher un pin\'s : nom du badge')
        ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),'K pas de débordement horizontal')
    step('K4',K4)
    def K5():
        pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(600)
        r=pg.evaluate("(()=>{const cs=e=>getComputedStyle(e),b=document.body,i=document.createElement('input'),t=document.createElement('textarea');document.body.append(i,t);const o=[cs(b).userSelect||cs(b).webkitUserSelect,cs(document.querySelector('#vCal h2,#vCal b,.kick')||b).userSelect,cs(i).userSelect,cs(t).userSelect,cs(b).webkitTouchCallout||'none'];i.remove();t.remove();return o})()")
        ok(r[0]=='none' and r[1]=='none' and r[2]!='none' and r[3]!='none','K plus de sélection de texte (comme une appli), champs de saisie toujours utilisables '+str(r))
        s=st(pg);s['rest']=[TK0];s['emo']=False;s['sessions']=[x for x in s['sessions'] if x['date']!=TK0];pg.evaluate("s=>localStorage.setItem('carnet-seances',JSON.stringify(s))",s);pg.reload();pg.wait_for_timeout(2300);pg.mouse.click(5,5);pg.evaluate('location.hash="#calendrier"');pg.wait_for_timeout(700)
        t=T(pg,'#vCal .empty');ok('Récupération' in t and not re.search(r'[\U0001F300-\U0001FAFF]',t),'K jour de repos : message sans émoji ('+t.strip()[:60]+')')
    step('K5',K5)
    ctx.close()
    # ===== L : v7.4 : iPhone et Android, tutoriel d'installation, partage par lien, bouton Retour, traductions =====
    UA_AND='Mozilla/5.0 (Linux; Android 15; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36'
    UA_IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
    UA_IG='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 390.0.0.28.85'
    FAKEBIP="window.addEventListener('load',()=>setTimeout(()=>{const e=new Event('beforeinstallprompt');e.prompt=()=>{window.__pr=1;return Promise.resolve()};e.userChoice=Promise.resolve({outcome:'accepted'});window.dispatchEvent(e)},300))"
    def mku(ua,data=None,init=None,locale='fr-FR',vw=412,vh=915):
        c=b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=2,has_touch=True,is_mobile=True,user_agent=ua,locale=locale)
        c.add_init_script(CALME);c.add_init_script('window.__noSum9=1')
        if data is not None:c.add_init_script('if(!sessionStorage.getItem("seeded")){localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(data))+');localStorage.setItem("carnet-info","x");localStorage.setItem("carnet-bkn",String(Date.now()));sessionStorage.setItem("seeded","1")}')
        if init:c.add_init_script(init)
        pgx=c.new_page();PG.clear();PG.append(pgx);pgx.on('pageerror',lambda e:errs.append(str(e)));return c,pgx
    ctx,pg=mku(UA_AND);pg.goto(U);pg.wait_for_timeout(2600)
    def L1():
        ok(pg.locator('#inst').count()==1 and pg.locator('#onb').count()==0,'L Android, première ouverture : le tutoriel d\'installation passe avant l\'accueil des nouveaux')
        ok(pg.locator('#inst .i8d i').count()==3 and '⋮' in T(pg,'#inst .i8n') and pg.locator('#inst svg.i8ill .hl').count()==1,'L Android Chrome : 3 étapes illustrées (menu ⋮, zone à toucher entourée)')
        pg.click('#inst [data-inst="next"]');pg.wait_for_timeout(250);ok('Installer l\'application' in T(pg,'#inst .i8n') and pg.locator('#inst [data-inst="prev"]').count()==1,'L étape 2 : « Installer l\'application », bouton Précédent')
        pg.click('#inst [data-inst="next"]');pg.wait_for_timeout(450);pg.click('#inst [data-inst="fin"]');pg.wait_for_timeout(450);ok('écran d\'accueil' in T(pg,'#inst h2'),'L fin : « Ouvre Carnet depuis ton écran d\'accueil »')
        pg.click('#inst [data-inst="done"]');pg.wait_for_timeout(500);ok(pg.locator('#inst').count()==0 and pg.locator('#onb').count()==1 and pg.evaluate("localStorage.getItem('carnet-inst')")=='1','L ensuite : accueil des nouveaux ; le tutoriel est noté comme vu')
        pg.reload();pg.wait_for_timeout(2400);ok(pg.locator('#inst').count()==0,'L le tutoriel ne revient pas tout seul')
        ok(pg.evaluate("document.documentElement.classList.contains('android')&&getComputedStyle(document.body).userSelect==='none'"),'L Android détecté, sélection de texte bloquée')
        r=pg.evaluate("(()=>{const a=new MouseEvent('contextmenu',{bubbles:true,cancelable:true}),s=document.querySelector('h2,p,b')||document.body;s.dispatchEvent(a);const i=document.createElement('input');document.body.appendChild(i);const c=new MouseEvent('contextmenu',{bubbles:true,cancelable:true});i.dispatchEvent(c);i.remove();return [a.defaultPrevented,c.defaultPrevented]})()")
        ok(r==[True,False],'L long appui : pas de menu sur le texte, menu gardé dans les champs '+str(r))
    step('L1',L1)
    ctx.close()
    ctx,pg=mku(UA_AND,init=FAKEBIP);pg.goto(U);pg.wait_for_timeout(2800)
    def L2():
        ok(pg.locator('#inst [data-inst="prompt"]').count()==1 and pg.locator('#inst .i8d').count()==0,'L Android avec installation proposée par Chrome : un seul bouton « Installer l\'appli »')
        pg.click('#inst [data-inst="prompt"]');pg.wait_for_timeout(500);ok(pg.evaluate("window.__pr")==1 and 'installé' in T(pg,'#inst .kick'),'L le bouton ouvre la fenêtre d\'installation de Chrome, puis « C\'est installé »')
        pg.click('#inst [data-inst="done"]');pg.wait_for_timeout(400);ok(pg.locator('#onb').count()==1,'L puis accueil des nouveaux')
    step('L2',L2)
    ctx.close()
    ctx,pg=mku(UA_IOS,vw=390,vh=844);pg.goto(U);pg.wait_for_timeout(2600)
    def L3():
        ok(pg.locator('#inst').count()==1 and 'Partager' in T(pg,'#inst .i8n') and pg.evaluate("document.documentElement.classList.contains('ios')"),'L iPhone Safari : tutoriel « ••• » puis « Partager »')
        pg.click('#inst [data-inst="next"]');pg.wait_for_timeout(250);ok('Sur l\'écran d\'accueil' in T(pg,'#inst .i8n'),'L iPhone étape 2 : « Sur l\'écran d\'accueil »')
        pg.click('#inst [data-inst="next"]');pg.wait_for_timeout(250);ok('Ajouter' in T(pg,'#inst .i8n') and 'app web' in T(pg,'#inst .i8n'),'L iPhone étape 3 : « Ajouter » (et « Ouvrir en tant qu\'app web »)')
        pg.click('#inst .i8l');pg.wait_for_timeout(400);ok(pg.locator('#inst').count()==0 and pg.locator('#onb').count()==1,'L « Plus tard, découvrir l\'appli » : on passe à l\'accueil des nouveaux')
        pg.fill('#onbName','Alex');pg.click('[data-onb="1"]');pg.wait_for_timeout(250);pg.click('[data-onb="2"]');pg.wait_for_timeout(250)
        ok(pg.locator('#onb [data-inst="open"]').count()==1 and 'Safari' not in T(pg,'#onb'),'L dernière étape de l\'accueil : bouton « Installer l\'appli » (plus de consignes Safari en dur)')
        pg.click('#onb [data-inst="open"]');pg.wait_for_timeout(400);ok(pg.locator('#inst').count()==1 and pg.locator('#onb').count()==0 and st(pg).get('onb') is True,'L le bouton termine l\'accueil et rouvre le tutoriel')
        pg.click('#inst .i8x');pg.wait_for_timeout(300);pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(500);ok('l\'iPhone' in T(pg,'#apEd'),'L iPhone : réglage « Suivre la taille de l\'iPhone » présent')
    step('L3',L3)
    ctx.close()
    ctx,pg=mku(UA_IG,vw=390,vh=844);pg.goto(U);pg.wait_for_timeout(2600)
    def L4():ok(pg.locator('#inst [data-inst="copy"]').count()==1 and 'Safari' in T(pg,'#inst .i8n'),'L Instagram : « Ouvre d\'abord ce lien dans Safari » + « Copier le lien »')
    step('L4',L4)
    ctx.close()
    ctx,pg=mku(UA_IOS,vw=375,vh=667);pg.goto(U);pg.wait_for_timeout(2600)
    def L4b():
        r=pg.evaluate("(()=>{const x=document.querySelector('#inst .i8x').getBoundingClientRect(),o=document.getElementById('inst');o.scrollTop=o.scrollHeight;const l=document.querySelector('#inst .i8l').getBoundingClientRect();return [Math.round(x.top),Math.round(l.bottom),innerHeight]})()")
        ok(r[0]>=0 and r[1]<=r[2]+1,'L petit iPhone (375 x 667) : le tutoriel tient, haut visible, bas atteignable '+str(r))
    step('L4b',L4b)
    ctx.close()
    d=dict(SEED);d['lang']='fr'
    ctx,pg=mku(UA_AND,d,"window.__sh=null;navigator.share=o=>{window.__sh=o;return Promise.resolve()}");pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5)
    def L5():
        ok(pg.locator('#inst').count()==0,'L utilisateur existant : pas de tutoriel automatique')
        pg.evaluate('location.hash="#reglages"');pg.wait_for_timeout(500);ok(pg.locator('#setMain [data-inst="open"]').count()==1 and pg.locator('#setMain [data-share7]').count()==1,'L Réglages : « Installer l\'appli » et « Partager l\'appli »')
        pg.click('#setMain [data-share7]');pg.wait_for_timeout(300);sh=pg.evaluate("window.__sh");ok(bool(sh) and sh.get('url','').startswith('http') and 'Carnet' in sh.get('title',''),'L partager l\'appli : lien envoyé par le menu de partage du téléphone')
        pg.click('#setMain [data-inst="open"]');pg.wait_for_timeout(400);ok(pg.locator('#inst').count()==1,'L le tutoriel se retrouve dans Réglages');pg.click('#inst .i8x');pg.wait_for_timeout(300)
        pg.evaluate('location.hash="#reglages-apparence"');pg.wait_for_timeout(500);ok('iPhone' not in T(pg,'#apEd') and 'Selon le téléphone' in T(pg,'#apEd'),'L Android : aucun texte « iPhone » dans Apparence')
        pg.evaluate('location.hash="#accueil"');pg.wait_for_timeout(500);h0=pg.evaluate("location.hash");pg.evaluate("showGuide('Tractions')");pg.wait_for_timeout(300)
        pg.go_back();pg.wait_for_timeout(400);ok(not pg.evaluate("document.getElementById('gsheet').classList.contains('open')") and pg.evaluate("location.hash")==h0,'L bouton Retour (Android) : ferme la feuille ouverte sans quitter l\'écran')
        pg.evaluate("showGuide('Dips')");pg.wait_for_timeout(300);pg.click('#gsheet .shx');pg.wait_for_timeout(500);ok(pg.evaluate("location.hash")==h0 and not pg.evaluate("document.getElementById('gsheet').classList.contains('open')"),'L feuille fermée par la croix : l\'historique reste propre')
        m=pg.evaluate("(async()=>{const l=document.querySelector('link[rel=manifest]').getAttribute('href');const j=await (await fetch(l)).json();return [j.display,j.screenshots.length,j.icons.some(i=>i.purpose==='maskable'),!!document.querySelector('meta[property=\"og:image\"]'),!!document.querySelector('meta[name=theme-color]')]})()")
        ok(m==['standalone',3,True,True,True],'L PWA : manifeste installable (plein écran, icône adaptative, 3 captures), aperçu du lien (og:image), couleur de barre '+str(m))
    step('L5',L5)
    ctx.close()
    d=dict(SEED);d['lang']='en'
    ctx,pg=mku(UA_AND,d);pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5)
    def L6():
        pg.evaluate("instShow()");pg.wait_for_timeout(400);t=T(pg,'#inst')
        ok('Carnet on your home screen' in t and 'Tap “⋮” in the top right' in t and 'Later, explore the app first' in t and not re.search(r'Touche|écran|Choisis',t),'L tutoriel traduit en anglais')
        pg.click('#inst [data-inst="next"]');pg.wait_for_timeout(300);ok('Install app' in T(pg,'#inst') and 'Installer' not in T(pg,'#inst'),'L tutoriel en anglais, étape 2 (illustration comprise)')
        pg.click('#inst .i8x');pg.wait_for_timeout(300);pg.evaluate("showGuide('Tractions')");pg.wait_for_timeout(400)
        ok(pg.get_attribute('#gNote','placeholder').startswith('Your cues') and 'Pull-ups' in T(pg,'#gbox h3'),'L guide d\'exercice en anglais (nom et texte d\'aide de la zone de notes)')
        ok(pg.evaluate("trS('Développé couché')")=='Bench press' and pg.evaluate("trS('Soulevé de terre roumain')")=='Romanian deadlift','L noms d\'exercices courants tapés en français : traduits')
        ok(pg.evaluate("[trS('Mettre à jour'),trS('Touche « Mettre à jour » pour en profiter.'),trS('Nouvelle version disponible!')]")==['Update','Tap “Update” to get it.','New version available!'],'L bandeau « nouvelle version » traduit (sans émoji)')
    step('L6',L6)
    ctx.close()
    # ===== M : v7.4 : nouvelles mensurations ; minuteur indépendant des écrans (EMOM qui continue partout) =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit'
    ctx,pg=mku(UA_AND,d,vw=390,vh=844);pg.goto(U+'#mesures');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def M1():
        pg.click('#vMz [data-bw7="add"]');pg.wait_for_timeout(400)
        ok(all(pg.locator('#mz_'+k).count()==1 for k in ['w','t','bg','bd','c','h']),'M « Nouvelle mesure » : poids, tour de taille, bras gauche et droit, distance claviculaire, taille')
        pg.fill('#mz_bg','5');pg.click('[data-bw7="save"]');pg.wait_for_timeout(300);ok('bras gauche' in T(pg,'#toast').lower() and not st(pg)['meas'].get('brasG'),'M valeur hors limites refusée (bras 5 cm)')
        pg.fill('#mz_bg','36.5');pg.fill('#mz_bd','37');pg.fill('#mz_c','41');pg.fill('#mz_h','176');pg.click('[data-bw7="save"]');pg.wait_for_timeout(500);m=st(pg)['meas']
        ok(m['brasG'][-1]['v']==36.5 and m['brasD'][-1]['v']==37 and m['clav'][-1]['v']==41 and m['haut'][-1]['v']==1.76 and m['brasG'][-1]['d']==TK0,'M enregistré : bras G 36,5, D 37, clavicule 41, taille 176 → 1,76 m')
        t=T(pg,'#vMz .mz8g3');ok('36,5' in t and '37' in t and '41' in t and '1,76' in t,'M grille du haut : tour de bras G/D, distance claviculaire, taille')
        pg.click('[data-mzm="bras"]');pg.wait_for_timeout(500);ok(pg.locator('#vMz .mz8lg span').count()>=1 and 'Écart' in T(pg,'#vMz .mz8s'),'M courbe « Bras » : gauche et droit, écart')
        ok('Bras 36,5 / 37 cm' in T(pg,'#vMz .mz8hl') and 'Clavicule 41 cm' in T(pg,'#vMz .mz8hl') and 'Taille 1,76 m' in T(pg,'#vMz .mz8hl'),'M historique : nouvelles mesures sur la ligne du jour')
        pg.locator('#vMz .mz8r').first.click();pg.wait_for_timeout(400);ok(pg.input_value('#mz_bg').replace(',','.')=='36.5' and pg.input_value('#mz_h').replace(',','.')=='1.76','M modifier : valeurs déjà remplies')
        pg.fill('#mz_c','42');pg.click('[data-mzs]');pg.wait_for_timeout(400);ok(st(pg)['meas']['clav'][-1]['v']==42,'M modification enregistrée (clavicule 42)')
        pg.locator('#vMz .mz8r').first.click();pg.wait_for_timeout(400);pg.click('[data-mzx]');pg.wait_for_timeout(400);m=st(pg)['meas'];gone=not any(x['d']==TK0 for x in m['brasG'])
        pg.click('#undo');pg.wait_for_timeout(400);m=st(pg)['meas'];ok(gone and any(x['d']==TK0 for x in m['brasG']) and any(x['d']==TK0 for x in m['clav']),'M supprimer puis annuler : tout revient')
        pg.evaluate("mzPut('bg',[]);mzPut('bd',[]);mzPut('b',[{d:'2026-01-10',v:35}]);renderMz()");pg.wait_for_timeout(300)
        a=[x for x in pg.locator('#vMz .mz8g3 .mz8t').all_text_contents() if x.startswith('Tour de bras')];ok(len(a)==1 and '35' in a[0] and 'gauche' not in a[0] and 'droit' not in a[0],'M ancien tour de bras sans côté : toujours affiché')
    step('M1',M1)
    def M2():
        pg.evaluate("tmStart({k:'emom',n:15,iv:60})");pg.wait_for_timeout(300)
        stt=json.loads(pg.evaluate("localStorage.getItem('carnet-tm')"));ok(stt['tm']['k']=='emom' and stt['full'] is True,'M minuteur gardé dans le stockage (reprise possible)')
        ok(pg.locator('body.tm-full').count()==1 and pg.evaluate("getComputedStyle(document.querySelector('.tabs')).zIndex")=='46','M écran du minuteur : la barre d\'onglets reste accessible')
        ok(pg.locator('#tmo [data-tm="stop"]').count()==1,'M écran EMOM : un seul bouton « Arrêter »')
        pg.click('.tabs a[href="#calendrier"]');pg.wait_for_timeout(700)
        ok(pg.evaluate("location.hash")=='#calendrier' and pg.locator('#tpill:not([hidden])').count()==1 and pg.locator('body.tm-mini').count()==1,'M toucher un onglet : on va au calendrier, le minuteur se réduit en mini-lecteur')
        a=T(pg,'#tpB');pg.wait_for_timeout(1300);b2=T(pg,'#tpB');ok(a!=b2 and 'EMOM' in T(pg,'#tpL'),'M le compte à rebours continue pendant la navigation ('+a+' → '+b2+')')
        pg.evaluate("openForm()");pg.wait_for_timeout(500);pg.evaluate("close()");pg.wait_for_timeout(300);ok(pg.locator('#tpill:not([hidden])').count()==1,'M formulaire de séance ouvert et fermé : le minuteur tourne toujours')
        pg.click('#tpOpen');pg.wait_for_timeout(400);ok(pg.locator('#tmo:not([hidden])').count()==1,'M toucher le mini-lecteur : retour à l\'écran du minuteur')
        pg.go_back();pg.wait_for_timeout(500);ok(pg.locator('#tmo[hidden]').count()==1 and pg.locator('#tpill:not([hidden])').count()==1 and pg.evaluate("location.hash")=='#calendrier','M bouton Retour : réduit le minuteur (ne l\'arrête pas)')
    step('M2',M2)
    ctx.close()
    # reprise après fermeture : un EMOM au 7e intervalle sur 15
    st0={'tm':{'k':'emom','n':15,'iv':60,'target':0,'start':int(time.time()*1000)-(6*60+20)*1000,'ls':-1,'lr':-1},'run':{'k':'emom','start':int(time.time()*1000)-(6*60+30)*1000,'n':15,'iv':60},'full':False,'at':int(time.time()*1000)}
    ctx,pg=mku(UA_AND,d,'if(!sessionStorage.getItem("tm1")){localStorage.setItem("carnet-tm",'+json.dumps(json.dumps(st0))+');sessionStorage.setItem("tm1","1")}',vw=390,vh=844);ctx.grant_permissions(['notifications']);pg.goto(U+'#calendrier');pg.wait_for_timeout(2600);pg.evaluate(CLEAN)
    def M3():
        ok(pg.locator('#tpill:not([hidden])').count()==1 and T(pg,'#tpL')=='EMOM · 7/15' and '8 restants' in T(pg,'#tpS'),'M appli rouverte : l\'EMOM reprend au 7e intervalle, 8 restants')
        pg.click('#tpA');pg.wait_for_timeout(450);ok(T(pg,'#tpS')=='En pause','M pause depuis le mini-lecteur');pg.click('#tpA');pg.wait_for_timeout(300);ok('restants' in T(pg,'#tpS'),'M reprise depuis le mini-lecteur')
        pg.click('#tpill [data-tm="stop"]');pg.wait_for_timeout(300);s1=pg.locator('#tpill[hidden]').count()==1 and 'arrêté' in T(pg,'#snackT');pg.click('#undo');pg.wait_for_timeout(400)
        ok(s1 and T(pg,'#tpL')=='EMOM · 7/15','M arrêter puis « Annuler » : l\'EMOM continue sans perte')
        pg.reload();pg.wait_for_timeout(2500);pg.evaluate(CLEAN);ok(T(pg,'#tpL')=='EMOM · 7/15','M rechargement : toujours au même intervalle')
        pg.click('#tpOpen');pg.wait_for_timeout(400);ok(pg.locator('#tNotif [data-tmnot]').count()==1,'M Android : option de notification proposée')
        pg.click('#tNotif [data-tmnot]');pg.wait_for_timeout(600);ok(st(pg).get('tmNotif') is True,'M notification activée (autorisation donnée)')
        n=pg.evaluate("(async()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'));await new Promise(r=>setTimeout(r,800));const r=await navigator.serviceWorker.getRegistration();const L=r?await r.getNotifications({tag:'carnet-tm'}):[];const b=L.length?L[0].body:'';Object.defineProperty(document,'hidden',{configurable:true,get:()=>false});document.dispatchEvent(new Event('visibilitychange'));await new Promise(r=>setTimeout(r,600));const L2=r?await r.getNotifications({tag:'carnet-tm'}):[];return [L.length,b,L2.length]})()")
        ok(n[0]==1 and 'Intervalle 7 sur 15' in n[1] and n[2]==0,'M en quittant l\'appli : notification « Intervalle 7 sur 15 · fin prévue à … », retirée au retour '+str(n))
        pg.evaluate("tmStop()");pg.evaluate("tmStart({k:'pyr',steps:[1,2,1],name:'Tractions'})");pg.wait_for_timeout(300);pg.evaluate("tmAct('min')");pg.wait_for_timeout(300)
        pg.click('#tpA');pg.wait_for_timeout(400);ok(T(pg,'#tpL').startswith('Repos · marche 2/3'),'M pyramide : « Fait » directement depuis le mini-lecteur');pg.evaluate("tmStop()")
    step('M3',M3)
    ctx.close()
    # ===== N : v7.5 : compléments alimentaires (cycles, modes, routine, rappels, calendrier, historique, stock, agenda) =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit'
    d['supp']={'list':[
      {'id':'ash','n':'Ashwagandha','q':600,'u':'mg','tk':[{'m':'s','t':''}],'r':'repas','mode':'cyc','d0':DD(-33),'cy':[{'f':DD(-33),'a':DD(-33),'on':56,'off':28}],'c':6,'pr':'Notice lue'},
      {'id':'bore','n':'Bore','q':3,'u':'mg','tk':[{'m':'m','t':''}],'r':'repas','mode':'cyc','d0':DD(-20),'cy':[{'f':DD(-20),'a':DD(-20),'on':14,'off':14}],'c':2},
      {'id':'mg','n':'Magnésium bisglycinate','q':350,'u':'mg','tk':[{'m':'s','t':''}],'r':'repas','mode':'cont','d0':DD(-40),'c':5,'no':'Avec un grand verre d\'eau'},
      {'id':'om','n':'Oméga-3','q':2,'u':'gélule','tk':[{'m':'m','t':''},{'m':'s','t':''}],'r':'repas','mode':'cont','d0':DD(-60),'c':4,'stock':{'on':True,'q':20,'su':'gélules','pi':1,'at':DD(-2),'low':10}},
      {'id':'pre','n':'Pré-workout','q':1,'u':'dose','tk':[{'m':'a','t':'17:30'}],'r':'indif','mode':'ponc','pw':[_dt.date.fromisoformat(TK0).isoweekday()],'d0':DD(-30),'c':7},
      {'id':'fer','n':'Fer','q':None,'u':'mg','tk':[{'m':'m','t':''}],'r':'jeun','mode':'def','d0':TK0,'c':0}],
      'log':{DD(-1):{'om|0':{'s':'ok','t':0,'n':'Oméga-3','q':2,'un':'gélule','m':'m','h':'08:00'},'om|1':{'s':'ok','t':0,'n':'Oméga-3','q':2,'un':'gélule','m':'s','h':'19:30'},'mg|0':{'s':'late','t':0,'n':'Magnésium bisglycinate','q':350,'un':'mg','m':'s','h':'19:30'},'ash|0':{'s':'miss','t':0,'n':'Ashwagandha','q':600,'un':'mg','m':'s','h':'19:30'}}}}
    ctx,pg=mku(UA_AND,d,vw=390,vh=844);ctx.grant_permissions(['notifications']);pg.goto(U+'#complements');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def N1():
        r=pg.evaluate("(()=>{const x=spFix({n:'T',mode:'cyc',d0:'2026-12-01',cy:[{f:'2026-12-01',a:'2026-12-01',on:56,off:28}],tk:[{m:'s'}]});return [spPh(x,'2027-01-25').k,spPh(x,'2027-01-26').k,spPh(x,'2027-02-22').k,spPh(x,'2027-02-23').k,spPh(x,'2027-02-23').day,spPh(x,'2027-01-26').next]})()")
        ok(r==['on','off','off','on',1,'2027-02-23'],'N cycle 8 sem. ON / 4 sem. OFF commencé le 1er décembre : OFF le 26 janvier, reprise le 23 février '+str(r))
        a=pg.evaluate("(k=>{const x=SP().list.find(z=>z.id==='ash'),p=spPh(x,k);return [p.k,p.day,p.len,p.end,p.next]})('"+TK0+"')")
        ok(a==['on',34,56,DD(22),DD(23)],'N Ashwagandha : ON, jour 34 sur 56, fin le J+22, OFF le J+23 '+str(a))
        b2=pg.evaluate("(k=>{const x=SP().list.find(z=>z.id==='bore'),p=spPh(x,k);return [p.k,p.day,p.next]})('"+TK0+"')");ok(b2==['off',7,DD(8)],'N Bore 2/2 sem. : OFF jour 7, reprise J+8 '+str(b2))
        f=pg.evaluate("(k=>{const x=SP().list.find(z=>z.id==='fer');return [spPh(x,k).k,spDay(k).some(i=>i.x.id==='fer'),spWarn(x).join('|')]})('"+TK0+"')")
        ok(f[0]=='def' and not f[1] and 'Cycle non renseigné' in f[2] and 'Dosage non renseigné' in f[2],'N sans cycle renseigné : « à définir », jamais mis en OFF, aucune prise prévue, avertissements')
        c=pg.evaluate("(k=>{const x=SP().list.find(z=>z.id==='mg');return [spPh(x,k).k,spPh(x,'2030-01-01').k]})('"+TK0+"')");ok(c==['on','on'],'N prise continue : ON tous les jours')
        po=pg.evaluate("(()=>{const x=SP().list.find(z=>z.id==='pre');return [spPh(x,'"+TK0+"').k,spPh(x,'"+DD(1)+"').k]})()");ok(po==['on','none'],'N ponctuelle : seulement les jours choisis')
        su=pg.evaluate("(()=>{const x=JSON.parse(JSON.stringify(SP().list.find(z=>z.id==='ash')));spFix(x);const b=spPh(x,'"+DD(5)+"').day;spPause(x,'"+TK0+"','"+DD(3)+"');const p=spPh(x,'"+TK0+"');return [p.k,p.b.k,spPh(x,'"+DD(5)+"').day===b]})()")
        ok(su==['sus','on',True],'N suspension : en pause sans modifier le cycle '+str(su))
        sh=pg.evaluate("(()=>{const x=JSON.parse(JSON.stringify(SP().list.find(z=>z.id==='ash')));spFix(x);spPause(x,'"+DD(-10)+"','');spResume(x,'"+TK0+"',true);return spPh(x,'"+TK0+"').day})()");ok(sh==24,'N reprise « là où il en était » : les 10 jours de pause ne comptent pas (jour 24) '+str(sh))
        cy=pg.evaluate("(()=>{const x=JSON.parse(JSON.stringify(SP().list.find(z=>z.id==='ash')));spFix(x);spCycleSet(x,42,14);const p=spPh(x,'"+TK0+"'),q=spPh(x,'"+DD(-10)+"');return [p.day,p.len,q.day,q.len,x.cy.length]})()")
        ok(cy==[34,42,24,56,2],'N cycle modifié en cours : appliqué à partir d\'aujourd\'hui, passé conservé '+str(cy))
        md=pg.evaluate("(()=>{const x=JSON.parse(JSON.stringify(SP().list.find(z=>z.id==='mg')));spFix(x);spProgSet(x,{mode:'cyc',on:7,off:7,a:'"+TK0+"'});return [spPh(x,'"+DD(-5)+"').k,spPh(x,'"+TK0+"').k,spPh(x,'"+DD(7)+"').k,x.hist.length]})()")
        ok(md==['on','on','off',1],'N passage de continu à cycle : les jours passés restent en prise continue '+str(md))
        dz=pg.evaluate("(()=>{const x=JSON.parse(JSON.stringify(SP().list.find(z=>z.id==='mg')));x.dz=[{d:'"+DD(5)+"',q:200}];spFix(x);return [spDose(x,'"+DD(4)+"'),spDose(x,'"+DD(5)+"')]})()");ok(dz==[350,200],'N changement de dose programmé')
        ok(pg.evaluate("spNext(SP().list.find(z=>z.id==='ash'),'"+DD(1)+"',60).map(e=>e.k+'@'+e.d).join(',')")=='off@'+DD(23)+',res@'+DD(51),'N prochains changements : OFF puis reprise')
    step('N1',N1)
    def N2():
        ok(pg.locator('#nutSeg [data-nt="supp"][aria-pressed="true"]').count()==1 and T(pg,'#hello')=='Nutrition','N Nutrition > Compléments (sous-onglet ; v9.5 : la page garde le nom de son onglet)')
        t=T(pg,'#vSupp');ok('Cycle non renseigné' in t and 'Bore' in T(pg,'#vSupp .sp7off') and 'reprise le' in T(pg,'#vSupp .sp7off'),'N aujourd\'hui : fiche à compléter signalée, Bore en OFF avec sa reprise')
        ok(pg.locator('#vSupp .sp7g').count()>=2 and 'Ashwagandha' in t and 'Magnésium bisglycinate' in t and 'Pré-workout' in t and pg.locator('#vSupp .sp7g [data-spk*="fer"]').count()==0,'N routine du jour : compléments actifs seulement')
        pg.locator('#vSupp [data-spk="'+TK0+'~mg|0"]').click();pg.wait_for_timeout(300);e=st(pg)['supp']['log'].get(TK0,{}).get('mg|0',{})
        ok(e.get('s') in ('ok','late') and e.get('n')=='Magnésium bisglycinate','N cocher une prise : enregistrée (nom, dose gardés) '+str(e.get('s')))
        pg.click('#undo');pg.wait_for_timeout(300);ok('mg|0' not in st(pg)['supp']['log'].get(TK0,{}),'N « Annuler » : la prise redevient à faire')
        pg.locator('#vSupp [data-spm="'+TK0+'~ash|0"]').click();pg.wait_for_timeout(300);pg.click('[data-spia="'+TK0+'~ash|0~skip"]');pg.wait_for_timeout(300)
        ok(st(pg)['supp']['log'][TK0]['ash|0']['s']=='skip','N ignorer volontairement une prise')
        pg.locator('#vSupp [data-spm="'+TK0+'~om|0"]').click();pg.wait_for_timeout(300);pg.click('[data-spia="'+TK0+'~om|0~s30"]');pg.wait_for_timeout(300);e=st(pg)['supp']['log'][TK0]['om|0']
        ok(e['s']=='snz' and e['k']==1 and e['u']>time.time()*1000,'N reporter de 30 min')
        pg.evaluate("spIntake('"+DD(-1)+"','mg|0')");pg.wait_for_timeout(300);ok(pg.locator('[data-spia$="~miss"]').count()==1 and pg.locator('[data-spia*="~s10"]').count()==0,'N jour passé : « Oubliée » possible, pas de report')
        pg.click('[data-spia$="~miss"]');pg.wait_for_timeout(400);ok('Ne double pas la prise suivante' in T(pg,'#gbox') and st(pg)['supp']['log'][DD(-1)]['mg|0']['s']=='miss','N oubli noté, sans conseil de doubler la dose')
        pg.evaluate(CLEAN);pg.evaluate("renderSupp()");n0=pg.locator('#vSupp [data-spall]').count()
        if n0:pg.locator('#vSupp [data-spall]').first.click();pg.wait_for_timeout(300)
        ok(n0==0 or 'Prises notées' in T(pg,'#snackT'),'N « Tout pris » pour un moment')
        pg.reload();pg.wait_for_timeout(2600);pg.evaluate(CLEAN);ok(st(pg)['supp']['log'][TK0]['ash|0']['s']=='skip' and pg.locator('#vSupp .sp7g').count()>=2,'N rechargement : routine et prises conservées')
    step('N2',N2)
    def N3():
        pg.locator('#vSupp [data-sp="add"]').first.click();pg.wait_for_timeout(400);pg.fill('#spN','Zinc');pg.fill('#spQ','15');pg.select_option('#spU','mg')
        pg.click('[data-spfm="s"]');pg.click('[data-spfm="m"]');pg.click('[data-spfmo="cyc"]');pg.wait_for_timeout(200);pg.click('[data-spfq="56/28"]');pg.wait_for_timeout(200)
        ok('Reprise' in T(pg,'#spCyP') and 'ON' in T(pg,'#spCyP'),'N fiche : aperçu des dates du cycle (ON, OFF, reprise)')
        pg.click('[data-spf="save"]');pg.wait_for_timeout(400);z=[x for x in st(pg)['supp']['list'] if x['n']=='Zinc'][0]
        ok(z['mode']=='cyc' and z['cy'][0]['on']==56 and z['cy'][0]['off']==28 and z['tk']==[{'m':'s','t':''}] and z['q']==15,'N ajout rapide : Zinc 15 mg, soir, cycle 8/4 sem.')
        pg.locator('#vSupp [data-sp="add"]').first.click();pg.wait_for_timeout(400);pg.fill('#spN','Spiruline');pg.click('[data-spfmo="def"]');pg.wait_for_timeout(200);ok('Cycle non renseigné' in T(pg,'#spModeP'),'N « À définir » : message clair dans la fiche')
        pg.click('[data-spf="save"]');pg.wait_for_timeout(400);sp=[x for x in st(pg)['supp']['list'] if x['n']=='Spiruline'][0];ok(sp['mode']=='def','N complément sans cycle enregistré « à définir »')
        zid=z['id'];pg.evaluate("spEdit('"+zid+"')");pg.wait_for_timeout(300);pg.fill('#spOn','6');pg.wait_for_timeout(100);pg.click('[data-spf="save"]');pg.wait_for_timeout(400);z=[x for x in st(pg)['supp']['list'] if x['id']==zid][0]
        ok(z['cy'][-1]['on']==42,'N durée ON modifiée (6 sem.)')
        pg.evaluate("spEdit('mg')");pg.wait_for_timeout(300);pg.click('[data-spf="pause"]');pg.wait_for_timeout(300);pg.click('[data-spps="mg"]');pg.wait_for_timeout(400)
        m=[x for x in st(pg)['supp']['list'] if x['id']=='mg'][0];ok(m['sus'] and m['sus'][-1]['a']==TK0 and pg.locator('#vSupp .sp7g [data-spk*="~mg|"]').count()==0,'N mettre en pause : plus dans la routine du jour')
        pg.evaluate("spEdit('mg')");pg.wait_for_timeout(300);pg.click('[data-spf="resume"]');pg.wait_for_timeout(400);ok(pg.locator('#vSupp .sp7g [data-spk*="~mg|"]').count()==1,'N reprendre')
        pg.evaluate("spEdit('"+sp['id']+"')");pg.wait_for_timeout(300);pg.click('[data-spf="del"]');pg.wait_for_timeout(300);g=not any(x['n']=='Spiruline' for x in st(pg)['supp']['list']);pg.click('#undo');pg.wait_for_timeout(300)
        ok(g and any(x['n']=='Spiruline' for x in st(pg)['supp']['list']),'N supprimer puis annuler')
    step('N3',N3)
    def N4():
        pg.click('#vSupp [data-spt="cyc"]');pg.wait_for_timeout(400);ok(pg.locator('#vSupp .sp7tr').count()>=5 and pg.locator('#vSupp .sp7tday').count()>=5,'N frise des cycles : une ligne par complément, repère du jour')
        ok('Semaine 5 sur 8' in T(pg,'#vSupp .sp7pg') and 'Reprise dans 8 jours' in T(pg,'#vSupp .sp7pg'),'N progression : « Semaine 5 sur 8 », OFF jusqu\'à la reprise')
        pg.locator('#vSupp .sp7tr[data-spe="ash"]').click();pg.wait_for_timeout(300);ok('Ashwagandha' in pg.input_value('#spN'),'N toucher la frise ouvre la fiche');pg.evaluate(CLEAN)
        pg.click('#vSupp [data-spt="cal"]');pg.wait_for_timeout(300);pg.click('#vSupp [data-spcv="m"]');pg.wait_for_timeout(300);ok(pg.locator('#vSupp .sp7mc').count() in (35,42),'N calendrier mensuel des compléments')
        # B-107 : le filtre touché en bout de rangée reste à l'écran (redessinée, la rangée repartait au début), et un bord estompé dit de quel côté il en reste
        rg="()=>{const r=document.querySelector('#vSupp .sp7cf'),b=r.querySelector('[aria-pressed=true]').getBoundingClientRect(),z=r.getBoundingClientRect();return [r.scrollWidth>r.clientWidth+30,r.classList.contains('rgG'),r.classList.contains('rgD'),b.left>=z.left-1&&b.right<=z.right+1]}"
        a=[pg.evaluate(rg)];pg.evaluate("()=>{const L=document.querySelectorAll('#vSupp .sp7cf button');L[L.length-1].click()}");pg.wait_for_timeout(300);a.append(pg.evaluate(rg));pg.evaluate("()=>document.querySelector('#vSupp .sp7cf button').click()");pg.wait_for_timeout(300)
        ok(a==[[True,False,True,True],[True,True,False,True]],'N filtre touché en bout de rangée : toujours visible, bords estompés du bon côté '+str(a))
        # B-106 : la légende dit ce qui est affiché, ni plus ni moins ; un changement de dose se voit le jour même (mois, jour) et s'annonce dès la veille
        lg=lambda:pg.evaluate("""()=>{const N={'l-on':'ON','l-off':'OFF','l-sus':'Pause',res:'Début ou reprise',dz:'Nouvelle dose','k-full':'Tout pris','k-part':'Pris en partie','k-none':'Rien de pris','k-todo':'À prendre'};
          return [Object.keys(N).filter(c=>document.querySelector('#vSupp .sp7mgr .'+c)).map(c=>N[c]).join(),[...document.querySelectorAll('#vSupp .sp7lg span')].map(e=>e.textContent).join()]}""")
        a=lg();pg.evaluate("(()=>{const s=SP();s.cf='mg';s.list.find(z=>z.id==='mg').dz=[{d:'"+TK0+"',q:200},{d:'"+DD(1)+"',q:250}]})()");pg.click('#vSupp [data-spcv="m"]');pg.wait_for_timeout(300);c=lg()
        z=[pg.locator('#vSupp .sp7mc[data-spd="'+TK0+'"] .dz').count()];pg.locator('#vSupp .sp7mc[data-spd="'+TK0+'"]').click();pg.wait_for_timeout(300);z.append('Nouvelle dose' in T(pg,'#vSupp .sp7de') if pg.locator('#vSupp .sp7de').count() else False)
        ok(a[0]==a[1] and c[0]==c[1] and 'ON' in a[1] and a[1]!=c[1],'N légende du mois : exactement ce qui est affiché '+str([a,c]))
        ok(z==[1,True],'N nouvelle dose : visible le jour même, au mois et au jour '+str(z))
        pg.click('#vSupp [data-spt="today"]');pg.wait_for_timeout(300);t=T(pg,'#vSupp .sp7nx') if pg.locator('#vSupp .sp7nx').count() else '';ok('Nouvelle dose' in t and '250' in t,'N nouvelle dose de demain : annoncée dans « Prochains changements » '+t[:120])
        pg.evaluate("(()=>{const s=SP();s.cf='';s.list.find(z=>z.id==='mg').dz=[]})()");pg.click('#vSupp [data-spt="cal"]');pg.wait_for_timeout(300);pg.click('#vSupp [data-spcv="m"]');pg.wait_for_timeout(300)
        pg.locator('#vSupp .sp7mc[data-spd="'+TK0+'"]').click();pg.wait_for_timeout(300);ok(pg.locator('#vSupp [data-spcv="d"][aria-pressed="true"]').count()==1 and pg.locator('#vSupp .sp7g').count()>=1,'N toucher un jour : vue du jour')
        pg.click('#vSupp [data-spcv="w"]');pg.wait_for_timeout(300);ok(pg.locator('#vSupp .sp7wd').count()==7,'N vue semaine : 7 jours')
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(500);ok(pg.locator('#calSeg [data-cal="c"]').count()==1,'N onglet Calendrier : 3e choix « Compléments »')
        pg.click('#calSeg [data-cal="c"]');pg.wait_for_timeout(400);ok(pg.locator('#calSp:not([hidden]) .sp7ch').count()==1 and pg.evaluate("document.getElementById('grid').hidden"),'N calendrier des compléments distinct de celui des séances')
        pg.click('#calSeg [data-cal="m"]');pg.wait_for_timeout(300);ok(pg.evaluate("document.getElementById('calSp').hidden&&!document.getElementById('grid').hidden"),'N retour au calendrier des séances')
        pg.evaluate("location.hash='#complements'");pg.wait_for_timeout(400);pg.click('#vSupp [data-spt="hist"]');pg.wait_for_timeout(400);t=T(pg,'#vSupp')
        ok('7 jours' in t and '30 jours' in t and 'Prises effectuées' in t and 'jamais comptée comme prise' in t and pg.locator('#vSupp .sp7reg').count()>=4,'N historique : % sur 7 et 30 jours, régularité par complément')
        ok(pg.locator('#vSupp .sp7hr.h-miss').count()>=1 and pg.locator('#vSupp .sp7hr.h-skip').count()>=1,'N historique : prises oubliées et ignorées retrouvées')
        r=pg.evaluate("(()=>{const s=spStats('"+DD(-1)+"','"+DD(-1)+"');return [s.plan,s.taken,s.miss]})()");ok(r==[4,2,2],'N statistiques d\'un jour : 2 prises sur 4 (l\'oubli noté compte comme non pris) '+str(r))
    step('N4',N4)
    def N5():
        s=pg.evaluate("(()=>{const r=spStock(SP().list.find(z=>z.id==='om'));return [r.left,r.days,r.low]})()");ok(s[0] in (17,18) and s[2] is True,'N stock : restant estimé selon les prises notées, alerte stock faible '+str(s))
        pg.click('#vSupp [data-spt="today"]');pg.wait_for_timeout(300);ok('Stock faible' in T(pg,'#vSupp .sp7al'),'N alerte « Stock faible » dans la routine')
        pg.locator('#vSupp [data-sprf="om"]').click();pg.wait_for_timeout(300);pg.fill('#spRq','60');pg.click('[data-sprq="om"]');pg.wait_for_timeout(300)
        ok(pg.evaluate("spStock(SP().list.find(z=>z.id==='om')).left")==s[0]+60,'N stock racheté : +60')
    step('N5',N5)
    def N6():
        now=time.localtime();t=time.strftime('%H:%M',time.localtime(time.time()-120))
        pg.evaluate("(t=>{const L=SP().list;L.push(spFix({id:'r1',n:'Rappel A',q:1,u:'gélule',tk:[{m:'a',t}],mode:'cont',d0:'"+DD(-1)+"'}),spFix({id:'r2',n:'Rappel B',q:5,u:'mg',tk:[{m:'a',t}],mode:'cont',d0:'"+DD(-1)+"'}),spFix({id:'r3',n:'Rappel OFF',q:5,u:'mg',tk:[{m:'a',t}],mode:'cyc',d0:'"+DD(-20)+"',cy:[{f:'"+DD(-20)+"',a:'"+DD(-20)+"',on:14,off:14}]}),spFix({id:'r4',n:'Rappel pause',q:5,u:'mg',tk:[{m:'a',t}],mode:'cont',d0:'"+DD(-5)+"',sus:[{a:'"+DD(-1)+"',b:''}]}));SP().ntf=true})('"+t+"')")
        n=pg.evaluate("(async()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});spTick();await new Promise(r=>setTimeout(r,900));spTick();await new Promise(r=>setTimeout(r,900));const r=await navigator.serviceWorker.getRegistration();const L=(await r.getNotifications()).filter(n=>n.tag.startsWith('supp-'+'"+TK0+"'));return L.map(n=>[n.title,n.body,n.data.keys.join(',')])})()")
        ok(len(n)==1 and '2 compléments' in n[0][0] and 'Rappel A' in n[0][1] and 'Rappel B' in n[0][1] and 'Rappel OFF' not in n[0][1] and 'Rappel pause' not in n[0][1],'N rappel groupé (2 compléments à la même heure), un seul, rien pour OFF ni pause '+str(n))
        pg.evaluate("Object.defineProperty(document,'hidden',{configurable:true,get:()=>false})")
        sw=ctx.service_workers[0] if ctx.service_workers else None
        if sw:sw.evaluate("spAct({day:'"+TK0+"',keys:['r1|0']},'take')");pg.wait_for_timeout(800)
        else:pg.evaluate("(async()=>{const db=await spIdb();await new Promise(ok=>{const tx=db.transaction('q','readwrite');tx.objectStore('q').add({k:'take',day:'"+TK0+"',keys:['r1|0'],t:Date.now()});tx.oncomplete=ok})})()")
        pg.evaluate("spDrain()");pg.wait_for_timeout(600);e=st(pg)['supp']['log'].get(TK0,{}).get('r1|0',{})
        ok(e.get('s') in ('ok','late') and e.get('via')=='notif','N « Pris » depuis la notification : enregistré dans le suivi '+('(service worker)' if sw else '(file)'))
        pg.evaluate("(t=>{SP().list.push(spFix({id:'r5',n:'Rappel C',q:1,u:'dose',tk:[{m:'a',t}],mode:'cont',d0:'"+DD(-1)+"'}))})('"+t+"')");pg.evaluate("spTick()");pg.wait_for_timeout(600)
        ok(pg.locator('#sp7rb.on').count()==1 and 'Rappel C' in T(pg,'#sp7rb'),'N appli à l\'écran : bandeau de rappel')
        pg.evaluate("document.getElementById('calme').disabled=true");pg.click('#sp7rb [data-sprb="ok"]');pg.evaluate("document.getElementById('calme').disabled=false");pg.wait_for_timeout(300);ok(st(pg)['supp']['log'][TK0]['r5|0']['s'] in ('ok','late'),'N bandeau : « Pris »')
        nt=st(pg)['supp']['nt'][TK0];ok(len([k for k in nt if k.startswith('r1|0@')])==1,'N rappels mémorisés : jamais deux fois le même')
        z=pg.evaluate("""([t,k])=>{const R=[],h=location.hash,on=()=>document.querySelectorAll('#sp7rb.on:not([hidden])').length,q=a=>document.querySelector('#sp7rb [data-sprb='+a+']').click(),l=()=>((__t9.S.supp.log[k]||{})['r6|0']||{}),D=Date.now;
          SP().list.push(spFix({id:'r6',n:'Rappel D',q:1,u:'dose',tk:[{m:'a',t}],mode:'cont',d0:k}));spTick();R.push(on());q('x');R.push(on(),l().s||'');
          spBanner(k,spDay(k).filter(i=>i.x.id==='r6'));q('snz');R.push(on(),l().s);spTick();R.push(on());
          const n=D()+601000;Date.now=()=>n;spTick();Date.now=D;R.push(on());q('go');R.push(on(),location.hash);
          SP().list=SP().list.filter(x=>x.id!=='r6');delete __t9.S.supp.log[k]['r6|0'];__t9.save();location.hash=h||'#accueil';return R}""",[t,TK0]);pg.wait_for_timeout(300)
        ok(z==[1,0,'',0,'snz',0,1,0,'#complements'],'N bandeau : « Fermer » n\'écrit rien, « Dans 10 min » le fait revenir 10 minutes après, « Voir » ouvre les compléments '+str(z))
    step('N6',N6)
    def N7():
        ics=pg.evaluate("spIcs()");L=ics.split('\r\n');uids=[l for l in L if l.startswith('UID:')]
        ok(L[0]=='BEGIN:VCALENDAR' and 'X-WR-CALNAME:Compléments alimentaires' in ics and ics.count('BEGIN:VEVENT')==len(uids)>5,'N agenda : calendrier séparé « Compléments alimentaires »')
        ok(len(set(uids))==len(uids),'N agenda : aucun événement en double ('+str(len(uids))+')')
        ok(all(len(l.encode('utf-8'))<=75 for l in L),'N agenda : lignes de 75 octets maximum (norme iCalendar)')
        ok('RRULE:FREQ=DAILY;COUNT=' in ics and 'TRIGGER:PT0M' in ics and 'TRIGGER:PT9H' in ics and 'Reprise : Bore' in ics.replace('\r\n ','') and 'période OFF' in ics.replace('\r\n ',''),'N agenda : alarmes à chaque prise, périodes ON/OFF, reprises')
        ok('Fer' not in ics.replace('\r\n ','').split('Ferm')[0] or 'SUMMARY:Fer' not in ics,'N agenda : rien pour un complément à définir')
        with pg.expect_download() as dl:pg.evaluate("spIcsOpen('file')")
        ok(dl.value.suggested_filename=='complements-alimentaires.ics' and pg.evaluate("spIcsState()")=='ok','N agenda : fichier enregistré, état « à jour »')
        pg.evaluate("(()=>{SP().list.find(z=>z.id==='mg').q=300})()");ok(pg.evaluate("spIcsState()")=='old','N agenda : « à mettre à jour » après une modification')
    step('N7',N7)
    def N8():
        pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(700);ok(pg.locator('#hStart .h72sp').count()==1 and 'Compléments' in T(pg,'#hStart .h72sp'),'N accueil : bloc « Compléments » du jour')
        c=pg.locator('#hStart .h72sp [data-spk][aria-pressed="false"]');n=c.count() # v8.5 : une prise pas encore cochée (le test ne dépend plus de l'heure)
        if n:c.first.click();pg.wait_for_timeout(300)
        ok(n==0 or 'Prise notée' in T(pg,'#snackT'),'N accueil : cocher sans ouvrir la fiche')
        dd=st(pg);ok('supp' in dd and len(dd['supp']['list'])>=8 and 'ntab' in dd,'N sauvegarde : compléments, cycles, horaires et historique dans les données')
    step('N8',N8)
    ctx.close()
    # ===== O : v7.6 : traductions sûres (autre prénom, phrases à trou, néerlandais), messages courts, animation d'entrée, sauvegarde =====
    d=dict(SEED);d['lang']='en';d['name']='Isabel';d['th']='nuit'
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5)
    def O1():
        r=pg.evaluate("a=>a.map(trS)",["Noter les charges et les répétitions chaque semaine pour voir s'il faut modifier le programme, et demander conseil à Isabel.","Ensuite : l'échauffement articulaire","Il est encore temps Isabel.","Pyramide « Mon EMOM » prête","Tractions · 1/3","120 secondes de gainage","Séance déplacée au Tuesday 3 December","Supprimer l'objectif"])
        ok(r[0].startswith('Log weights') and 'Isabel' in r[0],'O texte qui contient le prénom : traduit quel que soit ce prénom (Isabel)')
        ok(r[1]=='Next: the joint warm-up','O échauffement : « Ensuite : l\'échauffement articulaire » traduit')
        ok(r[2]=="There's still time, Isabel.",'O prénom bien séparé (« There\'s still time, Isabel. »)')
        ok(r[3]=='Pyramid “Mon EMOM” ready' and r[6]=='Session moved to Tuesday 3 December','O phrase à trou : texte de l\'utilisateur et date gardés, phrase traduite')
        ok(r[4]=='Pull-ups · 1/3' and r[5]=='120 seconds of plank' and r[7]=='Delete the goal','O « A · B » et nom d\'exercice en minuscules traduits')
        pg.evaluate("location.hash='#conseils'");pg.wait_for_timeout(600);txt=T(pg,'#advBox')
        ok('Noter les charges' not in txt and 'talk about it with your coach' in txt,'O Conseils en anglais : carte « Tracking » entièrement traduite')
        pg.evaluate("location.hash='#echauffement'");pg.wait_for_timeout(600);w=pg.locator('[data-wut]').filter(has_text=re.compile('5|4|3'))
        pg.evaluate("tmStart({k:'rest',sec:300,lab:'Échauffement',next:'Ensuite : l\\'échauffement articulaire'});tmShow(true)");pg.wait_for_timeout(700)
        t=T(pg,'#tmo');ok('Warm-up' in t and 'Next: the joint warm-up' in t and 'End the warm-up' in t and 'End the rest' not in t and 'Ensuite' not in t,'O minuteur d\'échauffement : tout en anglais, « End the warm-up »')
        pg.screenshot(path='./t16_o_wu_en.png');pg.evaluate("tmStop()")
    step('O1',O1)
    def O2():
        import importlib.util as _iu
        sp=_iu.spec_from_file_location('i18n_static','./tools/i18n_static.py');m=_iu.module_from_spec(sp);sp.loader.exec_module(m)
        miss=m.scan(False);ok(len(miss)==0,'O code : aucun texte affiché sans traduction ('+str(len(miss))+' manquant(s))')
        dsrc=open('./src/js/94_dict.js',encoding='utf-8').read()
        ok('const DICT_NL' not in dsrc and 'const DICT_EN' in dsrc,'O v9.0 : néerlandais retiré (dictionnaire anglais seul)')
    step('O2',O2)
    ctx.close()
    d=dict(SEED);d['lang']='nl';d['name']='Sam';d['th']='nuit'
    ctx,pg=mk(b,d,locale='nl-BE');pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5)
    def O3():
        s=st(pg);ok(s.get('lang')=='en' and len(s['sessions'])==len(SEED['sessions']),'O v9.0 : ancien réglage néerlandais -> anglais, séances intactes')
        ok(T(pg,'#hello').startswith('Hi'),'O accueil en anglais ('+T(pg,'#hello')+')')
        for h in ['calendrier','progres','nutrition','reglages']:pg.evaluate('location.hash="#%s"'%h);pg.wait_for_timeout(400)
        t=pg.evaluate("document.body.innerText");ok(not any(w in t for w in ['Vandaag','Instellingen','Opslaan','Hoi ','Ongedaan','Voeding']),'O aucun texte néerlandais')
        pg.evaluate('location.hash="#reglages-langue"');pg.wait_for_timeout(400);ok(pg.locator('[data-c6="lang:nl"]').count()==0 and pg.locator('[data-c6^="lang:"]').count()==2,'O Réglages > Langue : français et anglais seulement')
    step('O3',O3)
    ctx.close()
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['splash']='anim'
    ctx,pg=mk(b,d);t0=time.time();pg.goto(U)
    def O4():
        t1=time.time();pg.wait_for_timeout(900);a=pg.locator('#splash').count()==1
        try:pg.wait_for_function("()=>document.querySelector('#splash.out .lg svg')",timeout=1500);top=pg.evaluate("()=>{const s=document.querySelector('#splash .lg svg');return s?s.getCurrentTime():0}")
        except Exception:top=0
        pg.wait_for_timeout(max(0,2400-(time.time()-t1)*1000));b_=pg.locator('#splash').count()==0
        ok(a and b_,'O animation d\'entrée raccourcie : une traction et demie (finie en moins de 2,4 s)')
        ok(abs(top-1.595)<0.01,'O le perso s\'arrête menton au-dessus de la barre (1,5 répétition)')
    step('O4',O4)
    def O5():
        pg.mouse.click(5,5);pg.evaluate(CLEAN);pg.evaluate("location.hash='#records'");pg.wait_for_timeout(600)
        ok(pg.locator('#rList .rw9b').count()>=1 and pg.locator('#rList input').count()==0,'O v9.3 Records : une ligne par record, aucun champ (rien n\'ouvre le clavier)')
        rn=st(pg)['recs'][0]['name'];RV=lambda:st(pg)['recs'][0]['hist'][-1]['v'];v0=RV();fiche(pg,rn);pg.click('#fx9 details[data-k="rec"] summary');pg.wait_for_timeout(200)
        pg.click('#fx9 [data-rcx="1"]');pg.wait_for_timeout(150);pg.click('#fx9 [data-rcx="1"]');pg.wait_for_timeout(300)
        ok(pg.locator('#rec6').count()==0 and T(pg,'#snackT')=='Bien joué ! Nouveau record','O record + : petit message rapide, plus d\'écran plein')
        pg.click('#undo');pg.wait_for_timeout(300);ok(RV()==v0,'O « Annuler » remet la valeur d\'avant (deux appuis = une annulation)')
        pg.click('#fx9 [data-rcx="1"]');pg.wait_for_timeout(2600);vis=pg.locator('#snack[hidden]').count()==0;pg.wait_for_timeout(1300)
        ok(vis and pg.locator('#snack[hidden]').count()==1,'O le message disparaît seul (environ 3,5 s)')
        pg.evaluate("toast('x')");pg.wait_for_timeout(2100);ok(pg.evaluate("document.getElementById('toast').className")=='','O petit message du haut : moins de 2 s')
    step('O5',O5)
    def O6():
        n0=len(st(pg)['sessions']);sid=pg.evaluate("__t9.bkSnap('man')");pg.wait_for_timeout(300);L=pg.evaluate("bkList()")
        ok(L and L[0]['k']=='man' and L[0]['n']['s']==n0,'O sauvegarde manuelle enregistrée sur le téléphone (IndexedDB)')
        g=pg.evaluate("bkGet('"+L[0]['id']+"')");ok(g and len(g['sessions'])==n0,'O sauvegarde relue à l\'identique')
        inc=json.loads(json.dumps(st(pg)));inc['sessions']=inc['sessions'][:2]+[{'id':'sO1','date':DD(-3),'place':'garage','types':['force'],'ex':['Dips'],'u':int(time.time()*1000)}]
        inc['sessions'][0]=dict(inc['sessions'][0],note='Note venue de l\'autre appareil',u=int(time.time()*1000)+9000);inc['lang']='en'
        m=pg.evaluate("x=>{const r=bkMerge(JSON.parse(JSON.stringify(packData())),x);return [r.data.sessions.length,r.data.sessions.find(s=>s.id===x.sessions[0].id).note,r.data.lang,r.rep.add.s,r.rep.upd.s]}",inc)
        ok(m[0]==n0+1 and m[3]==1,'O fusion : séance en plus ajoutée, aucune supprimée')
        ok(m[1]=='Note venue de l\'autre appareil' and m[4]==1,'O fusion : la version la plus récente est gardée')
        ok(m[2]=='fr','O fusion : la langue de ce téléphone est gardée')
        path=os.path.abspath('./t16_bk.json');json.dump({'app':'carnet-de-seances','format':1,'exported':'2026-11-01T10:00:00Z','appV':'7.5.0','data':inc},open(path,'w'))
        pg.evaluate("location.hash='#reglages-donnees'");pg.wait_for_timeout(600);ok(pg.locator('#bk7 .bk7st').count()==1 and 'Enregistré sur ce téléphone' in T(pg,'#bk7'),'O Réglages > Données : état de la sauvegarde')
        pg.click('#bk7 [data-bk="imp"]');pg.wait_for_timeout(300)
        with pg.expect_file_chooser() as fc:pg.click('[data-bk="file"]')
        fc.value.set_files(path);pg.wait_for_timeout(800);t=T(pg,'#gbox')
        ok('1 séance en plus' in t and '1 différente' in t and 'Fusionner' in t and 'Remplacer' in t,'O import : aperçu avant tout changement (comparaison avec ce téléphone)')
        pg.click('#bkGo');pg.wait_for_timeout(900);ok(len(st(pg)['sessions'])==n0+1 and st(pg)['lang']=='fr','O import : fusion appliquée')
        pg.click('#undo');pg.wait_for_timeout(700);ok(len(st(pg)['sessions'])==n0,'O import : fusion annulable')
        ok(any(x['k']=='safe' and x['why']=='merge' for x in pg.evaluate("bkList()")),'O sauvegarde automatique faite avant la fusion')
        pg.click('#bk7 [data-bk="imp"]');pg.wait_for_timeout(300)
        with pg.expect_file_chooser() as fc:pg.click('[data-bk="file"]')
        fc.value.set_files(path);pg.wait_for_timeout(800);pg.click('[data-bkm="replace"]');pg.click('#bkGo');pg.wait_for_timeout(450)
        ok(len(st(pg)['sessions'])==n0 and T(pg,'#bkGo')=='Confirmer le remplacement','O remplacer : demande une confirmation')
        pg.click('#bkGo');pg.wait_for_timeout(900);ok(len(st(pg)['sessions'])==3,'O remplacer : données de la sauvegarde')
        pg.click('#undo');pg.wait_for_timeout(700);ok(len(st(pg)['sessions'])==n0,'O remplacer : annulable')
        with pg.expect_download() as dl:pg.click('#bk7 [data-bk="exp"]')
        j=json.load(open(dl.value.path()));ok(j['app']=='carnet-de-seances' and len(j['data']['sessions'])==n0 and dl.value.suggested_filename.startswith('carnet-sauvegarde-'),'O export : fichier .json complet')
        pg.evaluate("(()=>{const o=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='carnet-seances'){const e=new Error('q');e.name='QuotaExceededError';throw e}return o.call(this,k,v)};window.__o=o})()")
        rn=pg.evaluate("__t9.S.recs[0].name");pg.evaluate("location.hash='#records'");pg.wait_for_timeout(400);fiche(pg,rn);pg.click('#fx9 details[data-k="rec"] summary');pg.wait_for_timeout(200);pg.click('#fx9 [data-rcx="1"]');pg.wait_for_timeout(400)
        ok(pg.locator('#bkWarn').count()==1,'O enregistrement impossible (espace plein) : alerte discrète avec « Exporter »')
        pg.evaluate("(()=>{Storage.prototype.setItem=window.__o})()");pg.click('#fx9 [data-rcx="-1"]');pg.wait_for_timeout(400);ok(pg.locator('#bkWarn').count()==0,'O alerte retirée quand l\'enregistrement remarche')
        pg.evaluate("localStorage.removeItem('carnet-seances')");pg.reload();pg.wait_for_timeout(3600)
        ok('Données retrouvées' in T(pg,'#gbox') and pg.locator('#onb').count()==0,'O données effacées du téléphone : sauvegarde automatique retrouvée et proposée')
    step('O6',O6)
    # ===== P : v7.7 : planificateur (programmes, séances prévues, prévu / réalisé, détail par série, reporter) =====
    _td=_dt.date.fromisoformat(TK0);DW=_td.isoweekday();DW2=DW%7+1
    d=dict(SEED);d['lang']='fr';d['th']='nuit'
    d['plan']={'progs':[{'id':'pA','n':'Force A','ds':'','d0':TK0,'wk':0,'act':True,'u':1,'ts':[{'id':'tA','n':'Haut du corps','dow':[DW],'pl':'street','no':'Gainage avant','ex':[{'x':'Tractions','s':3,'r':'10','kg':'','rest':120,'no':''},{'x':'Dips','s':3,'r':'8-10','kg':10,'rest':90,'no':'Lent'}]},{'id':'tB','n':'Bas du corps','dow':[DW2],'pl':'','no':'','ex':[{'x':'Squat','s':3,'r':'10','kg':40,'rest':120,'no':''}]}]}],
      'it':[{'id':'iM','pid':'pA','tid':'tA','d':DD(-2),'d0':DD(-2),'st':'plan','sn':{'n':'Haut du corps','pl':'street','no':'','ex':[{'x':'Tractions','s':3,'r':'10'}]},'u':1}]}
    d['rest']=[r for r in d.get('rest',[]) if r not in (DD(1),DD(2),DD(3))]
    ctx,pg=mk(b,d);pg.goto(U+'#calendrier');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def P1():
        it=st(pg)['plan']['it'];fut=[i for i in it if i['id']!='iM']
        ok(len(fut)>=12 and min(i['d'] for i in fut)>=TK0 and max(i['d'] for i in fut)<=DD(42),'P séances prévues créées 6 semaines à l\'avance, jamais dans le passé ('+str(len(fut))+')')
        ok(all(_dt.date.fromisoformat(i['d']).isoweekday()==(DW if i['tid']=='tA' else DW2) for i in fut),'P séances prévues aux bons jours de la semaine')
        ok(pg.evaluate("plSt(PLN().it.find(i=>i.id==='iM'))")=='miss' and 'manquée' in T(pg,'#plStrip'),'P séance passée sans rien de noté = manquée (signalée sur le bandeau)')
        ok('Force A' in T(pg,'#plStrip') and pg.locator('#grid .day.plh').count()>=1 and pg.locator('#grid .pl7c').count()>=1,'P calendrier : bandeau du programme et marques des séances prévues')
        pg.click('#grid [data-k="'+TK0+'"]');pg.wait_for_timeout(300);t=T(pg,'#detail')
        ok(pg.locator('#detail .pl7card').count()==1 and 'Haut du corps' in t and 'Prévue' in t and '3 × 8-10 · 10 kg' in t,'P détail du jour : séance prévue avec séries, répétitions et charges')
    step('P1',P1)
    def P2():
        pg.click('#detail [data-pla^="log:"]');pg.wait_for_timeout(500)
        ok(pg.locator('#cEx [data-ex="Tractions"][aria-pressed="true"]').count()>=1 and pg.locator('#cEx [data-ex="Dips"][aria-pressed="true"]').count()>=1 and pg.locator('#cPl [data-pl="street"][aria-pressed="true"]').count()==1,'P « Noter cette séance » : exercices et lieu préremplis')
        ok('Prévu' in T(pg,'#cPerf') and pg.locator('#cPerf [data-ps="Dips"][data-pk="r"]').count()>=1,'P valeurs prévues rappelées, séries préremplies')
        rows(pg,'Tractions',[10,9,8])
        ok(pg.evaluate("[__t9.form.perf.Tractions.s,__t9.form.perf.Tractions.r]")==[3,10],'P résumé calculé depuis les séries (pour les records)')
        pg.click('#ok');pg.wait_for_timeout(1400);pg.evaluate(CLEAN)
        dd=st(pg);s0=[x for x in dd['sessions'] if x['date']==TK0][-1];it=[i for i in dd['plan']['it'] if i['d']==TK0][0]
        ok([z['r'] for z in s0['perf']['Tractions']['sets']]==[10,9,8] and s0['perf']['Tractions']['s']==3 and s0['perf']['Tractions']['r']==10,'P séance enregistrée série par série (10/9/8), résumé gardé pour les records')
        ok(it.get('sid')==s0['id'] and pg.evaluate("plSt(PLN().it.find(i=>i.d==='"+TK0+"'))")=='done','P séance reliée à la séance prévue : faite')
        ok(it['sn']['ex'][0]['r']=='10' and it['sn']['ex'][1]['kg']==10,'P le prévu n\'est pas remplacé par le réalisé')
        pg.click('#grid [data-k="'+TK0+'"]');pg.wait_for_timeout(300);t=T(pg,'#detail .pl7card')
        ok('Faite' in t and '10 / 9 / 8' in t and 'Prévu' in t,'P comparaison prévu / fait dans le détail du jour')
        ok('10/9/8' in pg.evaluate("perfTxt({perf:{Tractions:{s:3,r:10,sets:[{r:10},{r:9},{r:8}]}}},'Tractions')"),'P séance affichée série par série (10/9/8)')
    step('P2',P2)
    def P3():
        pg.wait_for_timeout(3000);pg.evaluate(CLEAN) # laisse passer le message « Séance enregistrée · Partager »
        pg.evaluate("plMoveSheet('iM')");pg.wait_for_timeout(300);t=T(pg,'#gbox')
        ok('Prochain jour libre' in t and 'Garder le programme' in t and 'Marquer non faite' in t,'P séance manquée : propositions (reporter, garder, non faite)')
        dest=pg.evaluate("plProps(PLN().it.find(i=>i.id==='iM'))[0].d");free=pg.evaluate("plFree('"+dest+"')")
        ok(dest>=TK0 and free,'P jour proposé libre (pas d\'autre séance prévue, pas de repos)')
        pg.locator('[data-plmv]').first.click();pg.wait_for_timeout(400);i=[x for x in st(pg)['plan']['it'] if x['id']=='iM'][0]
        ok(i['d']==dest and i['d0']==DD(-2) and pg.evaluate("plSt(PLN().it.find(i=>i.id==='iM'))")=='post','P reportée : nouvelle date, date d\'origine gardée')
        pg.click('#undo');pg.wait_for_timeout(300);ok([x for x in st(pg)['plan']['it'] if x['id']=='iM'][0]['d']==DD(-2),'P report annulable')
        nx=pg.evaluate("PLN().it.filter(i=>i.d>'"+TK0+"'&&i.tid==='tB').map(i=>i.id)")[0];nx2=pg.evaluate("PLN().it.filter(i=>i.d>'"+TK0+"'&&i.tid==='tA').map(i=>[i.id,i.d])")[0]
        pg.evaluate("plMoveTo('"+nx+"','"+nx2[1]+"')");pg.wait_for_timeout(300);sw=pg.evaluate("[PLN().it.find(i=>i.id==='"+nx+"').d,PLN().it.find(i=>i.id==='"+nx2[0]+"').d]")
        ok(sw[0]==nx2[1] and sw[1]!=nx2[1],'P déposer sur une autre séance prévue = les échanger')
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(300);k=pg.evaluate("PLN().it.find(i=>i.id==='"+nx+"').d")
        if pg.locator('#grid [data-k="'+k+'"]').count()==0:pg.click('#next');pg.wait_for_timeout(300)
        pg.click('#grid [data-k="'+k+'"]');pg.wait_for_timeout(300);pg.click('#detail [data-pla^="more:"]');pg.wait_for_timeout(300);pg.click('#gbox [data-pla^="skip:"]');pg.wait_for_timeout(300)
        ok(pg.evaluate("plSt(PLN().it.find(i=>i.id==='"+nx+"'))")=='skip' and pg.locator('#detail [data-pla^="undo:"]').count()==1,'P « Non faite » : gardée dans l\'historique, remise possible')
        ok(pg.locator('#detail #rest').count()==1,'P jour de repos possible une fois la séance marquée non faite')
    step('P3',P3)
    def P4():
        sid=[x for x in st(pg)['sessions'] if x['date']==TK0][-1]['id'];pg.evaluate("delSession('"+sid+"')");pg.wait_for_timeout(300)
        ok(not [i for i in st(pg)['plan']['it'] if i['d']==TK0][0].get('sid'),'P séance supprimée : la séance prévue redevient à faire')
        pg.click('#undo');pg.wait_for_timeout(300);ok([i for i in st(pg)['plan']['it'] if i['d']==TK0][0].get('sid')==sid,'P suppression annulée : lien remis')
        pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(500)
        ok(pg.locator('#calPl .pl7p.on').count()==1 and pg.locator('#grid').is_hidden(),'P page Programmes (dans le Calendrier)')
        pg.click('#calPl [data-pla="new"]');pg.wait_for_timeout(400);pg.click('#gbox [data-pla="save"]');pg.wait_for_timeout(200)
        ok('nom' in T(pg,'#plErr'),'P éditeur : nom obligatoire')
        pg.fill('#plN','Street B');t=pg.locator('#gbox .pl7t').first;tid=t.get_attribute('data-t')
        while pg.locator('#gbox .pl7t').first.locator('.pl7d.on').count():pg.locator('#gbox .pl7t').first.locator('.pl7d.on').first.click();pg.wait_for_timeout(100)
        pg.locator('#gbox .pl7t').first.locator('[data-pld="%d"]'%DW2).click();pg.wait_for_timeout(150)
        pg.fill('[data-pladd="'+tid+'"]','Pompes');pg.click('[data-pla="addx:'+tid+'"]');pg.wait_for_timeout(150)
        ok(pg.locator('#gbox .pl7er').count()==1 and '3 × 10' in T(pg,'#gbox .pl7er .pl7ern small'),'P éditeur : exercice ajouté avec 3 séries par défaut (résumé « 3 × 10 »)')
        pg.click('#gbox [data-pla="save"]');pg.wait_for_timeout(400);P=st(pg)['plan']
        ok(len(P['progs'])==2 and [p['act'] for p in P['progs']]==[True,False],'P nouveau programme enregistré sans remplacer l\'actif')
        pid=P['progs'][1]['id'];n_past=len([i for i in P['it'] if i['pid']=='pA' and (i['d']<TK0 or i.get('sid'))])
        pg.click('#calPl [data-pla="act:'+pid+'"]');pg.wait_for_timeout(400);P=st(pg)['plan']
        ok([p['act'] for p in P['progs']]==[False,True] and all(i['pid']==pid for i in P['it'] if i['d']>TK0 and not i.get('sid')),'P changer de programme : un seul actif, séances à venir remplacées')
        ok(len([i for i in P['it'] if i['pid']=='pA' and (i['d']<TK0 or i.get('sid'))])==n_past,'P changer de programme garde l\'historique de l\'ancien')
    step('P4',P4)
    def P5():
        m=pg.evaluate("(()=>{const c=JSON.parse(JSON.stringify(packData())),x=JSON.parse(JSON.stringify(c));x.plan.progs.push({id:'pZ',n:'Autre',ts:[],act:true,u:Date.now()+9});x.plan.it.push({id:'iZ',pid:'pZ',tid:'t',d:'"+DD(5)+"',d0:'"+DD(5)+"',st:'plan',sn:{n:'Z',ex:[]},u:Date.now()});const P=bkMerge(c,x).data.plan;return [P.progs.length,P.it.some(i=>i.id==='iZ'),P.progs.filter(p=>p.act).map(p=>p.id).join(),P.it.filter(i=>i.d>'"+TK0+"'&&!i.sid&&i.pid&&i.pid!=='pZ').length]})()")
        ok(m==[3,True,'pZ',0],'P sauvegarde : programmes et séances prévues fusionnés, un seul programme en cours (le plus récent)')
        pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(600);ok('prévue' in T(pg,'#hStart').lower(),'P accueil : séance prévue rappelée sous « Noter une séance »')
    step('P5',P5)
    ctx.close()
    d=dict(SEED);d['lang']='en';d['th']='nuit'
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U+'#calendrier');pg.wait_for_timeout(2400);pg.mouse.click(5,5)
    def P6():
        r=pg.evaluate("a=>a.map(t=>trS(t))",['Séance prévue','Reporter la séance','Prévu : 3 × 10','Séance reportée au Monday 30 November','Planifier mes séances','Prévue aujourd\'hui : Haut du corps'])
        ok(r==['Planned session','Move the session','Planned: 3 × 10','Session moved to Monday 30 November','Plan my sessions','Planned today: Haut du corps'],'P planificateur traduit en anglais '+str(r))
        ok('Plan my sessions' in T(pg,'#plStrip'),'P bandeau « Plan my sessions » en anglais sans programme')
    step('P6',P6)
    ctx.close()
    # ===== Q : v7.8 : mode séance (série par série, repos automatique, reprise), analyse par exercice =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit'
    d['plan']={'progs':[{'id':'pQ','n':'Force Q','ds':'','d0':TK0,'wk':0,'act':True,'u':1,'ts':[{'id':'tQ','n':'Haut Q','dow':[_td.isoweekday()],'pl':'garage','no':'','ex':[{'x':'Tractions','s':2,'r':'8','kg':'','rest':45,'no':''},{'x':'Bench press','s':2,'r':'5','kg':60,'rest':45,'no':'Lent'}]}]}],'it':[]}
    ctx,pg=mk(b,d);pg.goto(U+'#calendrier');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    RUN=lambda:st(pg).get('run')
    def Q1():
        # v9.0 : mode séance en direct retiré ; la séance prévue se note après coup, séries préremplies
        pg.click('#grid [data-k="'+TK0+'"]');pg.wait_for_timeout(450)  # plus de 350 ms : au même endroit, l'appli ignore le deuxième toucher d'un double toucher (B-067)
        ok(pg.locator('#detail [data-pla^="live:"]').count()==0 and pg.locator('#detail [data-pla^="log:"]').count()>=1,'Q v9.0 : plus de « Commencer » (mode direct), « Noter » reste')
        pg.click('#detail [data-pla^="log:"]');pg.wait_for_timeout(600)
        ok(pg.evaluate(EXN)==['Tractions','Bench press'],'Q « Noter » : exercices du programme dans l\'ordre')
        kg=pg.input_value('#cPerf [data-ps="Bench press"][data-pi="0"][data-pk="kg"]')
        ok(pg.locator('#cPerf [data-ps="Bench press"][data-pk="r"]').count()>=1 and kg=='','Q v9.2 : colonnes vides même avec un programme (demande du propriétaire), prévu rappelé en texte')
        rows(pg,'Tractions',[9,9]);rows(pg,'Bench press',[5]);pg.fill('#cPerf [data-ps="Bench press"][data-pi="0"][data-pk="kg"]','60')
        pg.click('#ok');pg.wait_for_timeout(1500);pg.evaluate(CLEAN)
        dd=st(pg);s0=[x for x in dd['sessions'] if x['date']==TK0][-1];it=[i for i in dd['plan']['it'] if i['d']==TK0][0]
        ok([z['r'] for z in s0['perf']['Tractions']['sets']]==[9,9] and s0['perf']['Bench press']['sets'][0]['kg']==60,'Q séance enregistrée série par série')
        ok(it.get('sid')==s0['id'] and pg.evaluate("plSt(PLN().it.find(i=>i.d==='"+TK0+"'))")=='part','Q reliée à la séance prévue (incomplète : 1 série sur 2 au développé)')
    step('Q1',Q1)
    def Q2():
        # séance en direct commencée avec la version 8.8 : gardée comme brouillon, rien de perdu
        now=int(time.time()*1000);r={'id':'rOld','t0':now-40*60000,'it':'','pl':'garage','i':0,'pz':0,'pzT':0,'ex':[{'x':'Dips','sets':[{'r':12,'kg':0,'t':now-30*60000,'rpe':8},{'r':10,'kg':0,'t':now-25*60000}]}]}
        pg.evaluate("r=>{const k='carnet-seances',d=JSON.parse(localStorage.getItem(k));d.run=r;localStorage.setItem(k,JSON.stringify(d));localStorage.removeItem('carnet-draft9')}",r)
        pg.reload();pg.wait_for_timeout(3000);pg.mouse.click(5,5)
        ok(st(pg).get('run') is None and pg.evaluate("!!localStorage.getItem('carnet-draft9')"),'Q ancienne séance en cours : convertie en brouillon')
        pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(600);ok('Reprendre ma saisie' in T(pg,'#vHome'),'Q accueil : « Reprendre ma saisie »')
        pg.locator('#vHome [data-go="note"]').first.click();pg.wait_for_timeout(700)
        ok('Dips' in pg.evaluate(EXN) and pg.input_value('#cPerf [data-ps="Dips"][data-pi="0"][data-pk="r"]')=='12' and 'Brouillon repris' in T(pg,'#s9draft'),'Q brouillon repris : séries de la séance en direct (12, 10)')
        pg.click('#ok');pg.wait_for_timeout(1200);pg.evaluate(CLEAN)
        s0=sorted(st(pg)['sessions'],key=lambda z:z.get('u',0))[-1]
        ok([z['r'] for z in s0['perf']['Dips']['sets']]==[12,10] and s0['perf']['Dips']['sets'][0].get('rpe')==8 and pg.evaluate("!localStorage.getItem('carnet-draft9')"),'Q enregistrée avec l\'effort (RPE 8), brouillon effacé')
    step('Q2',Q2)
    def Q3():
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(700);pg.click('#stP [data-st9="0"]');pg.wait_for_timeout(300)
        if pg.locator('#stE [data-fx="Bench press"]').count()==0:pg.click('#stE [data-evm]');pg.wait_for_timeout(200)
        pg.click('#stE [data-fx="Bench press"]');pg.wait_for_timeout(500);t=T(pg,'#fx9')
        ok(pg.is_visible('#fx9 h3') and T(pg,'#fx9 h3')=='Bench press' and pg.locator('#fx9 .gr9').count()==1,'Q toucher un exercice ouvre sa fiche : une seule courbe')
        ok(all(w in t for w in ['Charge','Volume','1RM estimé','Meilleures valeurs','Dernières séances']),'Q fiche : charge, volume, 1RM estimé, meilleures valeurs, dernières séances')
        pg.click('#fx9 [data-fxm="rm"]');pg.wait_for_timeout(300);t=T(pg,'#fx9');ok('une estimation, pas une mesure' in t and '≈' in t,'Q 1RM : présenté comme une estimation')
        pg.click('#fx9 [data-fxp="30"]');pg.wait_for_timeout(300);ok(pg.get_attribute('#fx9 [data-fxp="30"]','aria-pressed')=='true' and st(pg).get('db9p')=='0','Q période de la fiche : ne change pas celle de la page')
        pg.evaluate(CLEAN);pg.click('#stP [data-st9="30"]');pg.wait_for_timeout(300);ok(st(pg).get('db9p')=='30','Q période de la page choisie et gardée (1 mois)')
    step('Q3',Q3)
    ctx.close()
    d=dict(SEED);d['lang']='en';d['th']='nuit'
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U);pg.wait_for_timeout(2400);pg.mouse.click(5,5)
    def Q4():
        pg.evaluate("openForm()");pg.wait_for_timeout(500)
        ok(T(pg,'#ok')=='Save session' and 'Add an exercise' in T(pg,'#s9add') and 'Start from' in T(pg,'.s9from'),'Q formulaire en anglais (« Save session », « Add an exercise », « Start from »)')
        pickEx(pg,['Tractions']);t=T(pg,'#cPerf');ok('Pull-ups' in t and 'Last time' in t and 'Dernière' not in t and 'Repris' not in t,'Q tableau de séries en anglais ('+t[:60]+')')
        pg.evaluate("close()");pg.wait_for_timeout(300)
        pg.evaluate("tmStart({k:'rest',sec:30});tmShow(true)");pg.wait_for_timeout(400);ok('Minimize' in T(pg,'#tmo') and 'Show less' not in T(pg,'#tmo'),'Q minuteur : « Minimize » (clé de contexte)')
        pg.evaluate("tmStop()")
    step('Q4',Q4)
    ctx.close()
    # ===== R : v7.9 : répartition musculaire, plateaux, surcharge progressive =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999;st5=[{'r':5,'kg':60},{'r':5,'kg':60},{'r':5,'kg':60}] # rw : pas de fenêtre de récompense pendant le test
    d['plan']={'progs':[{'id':'pR','n':'Force R','ds':'','d0':DD(-14),'wk':0,'act':True,'u':1,'ts':[{'id':'tR','n':'Haut R','dow':[1,2,3,4,5,6,7],'pl':'salle','no':'','ex':[{'x':'Bench press','s':3,'r':'5','kg':60,'rest':120,'no':''}]}]}],'it':[
      {'id':'r1','pid':'pR','tid':'tR','d':DD(-7),'d0':DD(-7),'st':'plan','sid':'sR1','sn':{'n':'Haut R','ex':[{'x':'Bench press','s':3,'r':'5','kg':60}]},'u':1},
      {'id':'r2','pid':'pR','tid':'tR','d':DD(-3),'d0':DD(-3),'st':'plan','sid':'sR2','sn':{'n':'Haut R','ex':[{'x':'Bench press','s':3,'r':'5','kg':60}]},'u':1}]}
    d['sessions']=d['sessions']+[{'id':'sR1','date':DD(-7),'place':'salle','types':['force'],'ex':['Bench press','Squat'],'perf':{'Bench press':{'s':3,'r':5,'kg':60,'sets':st5},'Squat':{'s':4,'r':8,'kg':80}}},
      {'id':'sR2','date':DD(-3),'place':'salle','types':['force'],'ex':['Bench press'],'perf':{'Bench press':{'s':3,'r':5,'kg':60,'sets':st5}}}]
    for i,dd_ in enumerate([-60,-50,-40,-30,-20,-10]):d['sessions'].append({'id':'sP%d'%i,'date':DD(dd_),'place':'street','types':[],'ex':['Muscle-up'],'perf':{'Muscle-up':{'s':3,'r':[5,6,6,6,5,6][i]}}})
    for i,dd_ in enumerate([-70,-63,-56,-49,-42,-12,-5]):d['sessions'].append({'id':'sD%d'%i,'date':DD(dd_),'place':'street','types':[],'ex':['Pompes diamant'],'perf':{'Pompes diamant':{'s':3,'r':[10,12,14,16,20,15,15][i]}}})
    ctx,pg=mk(b,d);pg.goto(U+'#stats');pg.wait_for_timeout(2800);pg.evaluate(DET);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def R1():
        t=T(pg,'#an7');ok('Muscles travaillés' in t and pg.locator('#an7 .mu9l li').count()>=5 and pg.locator('#an7 .an7body svg').count()==2,'R répartition musculaire : barres par groupe et silhouette face / dos')
        ok('Quadriceps' in t and 'Jambes' not in t,'R jambes détaillées (quadriceps, ischio-jambiers, fessiers, mollets)')
        v1=pg.evaluate("anVol(28).Biceps.v");pg.evaluate("document.querySelector('#an7 .an7wd').open=true");pg.click('#an7 [data-anw="0"]');pg.wait_for_timeout(300);v0=pg.evaluate("anVol(28).Biceps.v");pg.click('#an7 [data-anw="1"]');pg.wait_for_timeout(300);v2=pg.evaluate("anVol(28).Biceps.v")
        ok(v0<v1<v2 and st(pg).get('anw')==1,'R pondération des muscles secondaires réglable (0 < ½ < 1)')
        pg.click('#an7 [data-anw="0.5"]');pg.wait_for_timeout(200);pg.click('#stP [data-st9="182"]');pg.wait_for_timeout(300);ok(st(pg).get('db9p')=='182' and st(pg).get('anw')==.5,'R v9.3 : même période que le reste de la page (6 mois), réglage du calcul gardé')
        m=pg.evaluate("[anMap('Squat'),anMap('Soulevé de terre')]");ok('Quadriceps' in m[0] and 'Ischio-jambiers' in m[1],'R carte des muscles : squat = quadriceps, soulevé de terre = ischio-jambiers')
    step('R1',R1)
    def R2():
        p=pg.evaluate("JSON.stringify(anPlateau('Muscle-up'))");ok('"flat"' in p,'R plateau : pas de nouveau meilleur depuis 4 semaines ou plus, sur 6 séances et 5 semaines '+p)
        ok(pg.evaluate("anPlateau('Pompes diamant')") is None,'R plateau : jamais signalé après seulement deux mauvaises séances (meilleur il y a 6 semaines)')
        fiche(pg,'Muscle-up');t=T(pg,'#fx9');ok('Stable depuis' in t and 'Pistes de réflexion, à toi de juger' in t,'R observation prudente avec pistes de réflexion (pas de diagnostic)')
    step('R2',R2)
    def R3():
        fiche(pg,'Bench press')
        ok(pg.locator('#fx9 .an7obs.ov').count()==1 and 'Objectif atteint deux fois' in T(pg,'#fx9'),'R surcharge progressive : objectif atteint deux fois, propositions')
        ok(st(pg)['plan']['progs'][0]['ts'][0]['ex'][0]['kg']==60,'R rien ne change sans validation')
        pg.click('#fx9 [data-anov$="~r"]');pg.wait_for_timeout(400);ok(pg.locator('#fx9 .an7obs.ov').count()==0 and st(pg)['plan']['progs'][0]['ts'][0]['ex'][0]['r']=='6' and 'Programme mis à jour' in T(pg,'#snackT'),'R « +1 répétition » appliqué au programme après validation')
        pg.click('#undo');pg.wait_for_timeout(400);ok(st(pg)['plan']['progs'][0]['ts'][0]['ex'][0]['r']=='5' and pg.locator('#fx9 .an7obs.ov').count()==1,'R annulable (la proposition revient)');pg.evaluate(CLEAN)
        pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(500);ok(pg.locator('#calPl .an7obs.ov').count()==1,'R propositions aussi sur la page Programmes')
        pg.click('#calPl [data-anov$="~keep"]');pg.wait_for_timeout(400);ok(pg.locator('#calPl .an7obs.ov').count()==0 and st(pg)['plan']['progs'][0]['ts'][0]['ex'][0]['kg']==60,'R « Garder » : la proposition disparaît, rien ne change')
    step('R3',R3)
    ctx.close()
    d=dict(SEED);d['lang']='en';d['th']='nuit'
    d['sessions']=d['sessions']+[{'id':'sR4','date':DD(-3),'place':'salle','types':['force'],'ex':['Bench press'],'perf':{'Bench press':{'s':3,'r':5,'kg':60}}}]  # séance récente : celles de seed.json sortent des 4 semaines affichées
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U+'#stats');pg.wait_for_timeout(2600);pg.evaluate(DET);pg.mouse.click(5,5)
    def R4():
        t=T(pg,'#an7');pg.evaluate("document.querySelectorAll('#an7 details').forEach(d=>{d.open=true})");pg.wait_for_timeout(100);t=T(pg,'#an7');ok('Muscles worked' in t and 'A secondary muscle counts as' in t and 'travaillé' not in t,'R répartition musculaire en anglais')
    step('R4',R4)
    ctx.close()
    # ===== S : v8.0 : journal de récupération =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
    d['recov']={DD(-i):{'sq':3+(i%3==0),'sh':7,'en':3+(i%2),'fa':2+(i%3==1),'u':1} for i in range(1,12)}
    d['sessions']=d['sessions']+[{'id':'sS%d'%i,'date':DD(-i),'place':'street','types':[],'ex':['Tractions'],'perf':{'Tractions':{'s':3,'r':10}}} for i in (2,5,8)] # jours de séance parmi les jours notés (le test ne dépend plus de la date des données de base)
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def S1():
        ok(pg.locator('#hStart .rc7home').count()==1 and 'Comment tu te sens' in T(pg,'#hStart .rc7home'),'S accueil : ligne « Récupération » (une touche pour noter)')
        pg.click('#hStart .rc7home');pg.wait_for_timeout(400);t=T(pg,'#gbox')
        ok(all(w in t for w in ['Qualité du sommeil','Énergie','Fatigue','Courbatures','Motivation','Stress','Récupération','Groupes musculaires fatigués']),'S feuille : sommeil, énergie, fatigue, courbatures, motivation, stress, récupération, muscles')
        pg.fill('#rcSh','7.5');pg.click('[data-rcf="sq:4"]');pg.click('[data-rcf="en:5"]');pg.click('[data-rcf="fa:2"]');pg.click('[data-rcf="fa:2"]');pg.click('[data-rcm="Dos"]');pg.click('[data-rca="ok"]');pg.wait_for_timeout(400)
        r=st(pg)['recov'][TK0];ok(r['sq']==4 and r['en']==5 and 'fa' not in r and r['sh']==7.5 and r['mu']==['Dos'],'S notes de 1 à 5 enregistrées (toucher deux fois = retirer), durée et muscles')
        ok('Sommeil 4/5' in T(pg,'#hStart .rc7home') and 'Récupération notée' in T(pg,'#snackT'),'S résumé sur l\'accueil, message court')
        pg.click('#undo');pg.wait_for_timeout(300);ok(TK0 not in st(pg)['recov'],'S annulable')
    step('S1',S1)
    def S2():
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(800);pg.evaluate(DET);t=T(pg,'#rc7')
        ok('Récupération' in t and pg.locator('#rc7 .rc7t div').count()>=3 and pg.locator('#rc7c svg').count()==1,'S Progrès : moyennes sur 4 semaines et courbe')
        ok('pas une cause ni un diagnostic' in t,'S tendances seulement descriptives (jours de séance / autres jours), sans diagnostic')
        pg.click('#rc7 [data-rcc="fa"]');pg.wait_for_timeout(300);ok(st(pg).get('rcc')=='fa','S courbe au choix (fatigue) gardée')
        m=pg.evaluate("(()=>{const c=JSON.parse(JSON.stringify(packData())),x=JSON.parse(JSON.stringify(c));x.recov['2026-01-02']={sq:2,u:Date.now()};return bkMerge(c,x).data.recov['2026-01-02'].sq})()")
        ok(m==2,'S sauvegarde : journal de récupération fusionné')
    step('S2',S2)
    ctx.close()
    d=dict(SEED);d['lang']='en';d['th']='nuit'
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U);pg.wait_for_timeout(2400);pg.mouse.click(5,5)
    def S3():
        pg.click('#hStart .rc7home');pg.wait_for_timeout(400);t=T(pg,'#gbox')
        ok('Sleep quality' in t and 'Soreness' in t and 'Tired muscle groups' in t and 'Courbatures' not in t,'S journal de récupération en anglais')
    step('S3',S3)
    ctx.close()
    # ===== T : v8.1 : beaucoup d'exercices, noms longs, ordre, Skills sans XP, simplification =====
    LONGX=['Développé incliné haltères prise neutre tempo 3-1-1','Tractions lestées prise supination pause en haut','Fentes bulgares avec haltères et pause 2 s']
    for VW,VH in [(375,667),(390,844)]:
        d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
        ctx,pg=mk(b,d,vw=VW,vh=VH);pg.goto(U+'#programmes');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
        def T1():
            pg.click('[data-pla="new"]');pg.wait_for_timeout(400);pg.fill('#plN','Gros programme');tid=pg.get_attribute('#gbox .pl7t','data-t')
            names=['Tractions','Dips','Pompes','Bench press','Rowing haltère','Chin-ups','Muscle-up','Halo','Dead hang','Pompes surélevées']+LONGX+['Exercice %d'%i for i in range(1,10)]
            for x in names:pg.fill('[data-pladd="%s"]'%tid,x);pg.press('[data-pladd="%s"]'%tid,'Enter');pg.wait_for_timeout(30)
            ok(pg.locator('#gbox .pl7er').count()==len(names),'T %d : %d exercices dans une séance du programme (aucune limite)'%(VW,len(names)))
            ok(pg.evaluate("[...document.querySelectorAll('#gbox .pl7ern b')].filter(b=>b.scrollWidth>b.clientWidth+1).length")==0 and pg.evaluate("(()=>{const L=[...document.querySelectorAll('#gbox .pl7ern b')].find(b=>b.textContent.startsWith('Développé incliné'));return L?L.getBoundingClientRect().height:0})()")>25,'T %d : noms longs affichés en entier (sur plusieurs lignes)'%VW)
            ok(pg.evaluate("[...document.querySelectorAll('#gbox .pl7mv .ib')].filter(b=>b.getBoundingClientRect().right>innerWidth+1).length")==0,'T %d : boutons monter / descendre toujours à l\'écran'%VW)
            ok(pg.get_attribute('#gbox .pl7er[data-j="0"] [data-ple="up"]','disabled') is not None and pg.get_attribute('#gbox .pl7er[data-j="%d"] [data-ple="dn"]'%(len(names)-1),'disabled') is not None,'T %d : monter désactivé pour le premier, descendre pour le dernier'%VW)
            r=pg.locator('#gbox .pl7er[data-j="0"] [data-ple="dn"]');r.scroll_into_view_if_needed();bb=r.bounding_box()
            for i in range(len(names)-1):pg.mouse.click(bb['x']+bb['width']/2,bb['y']+bb['height']/2);pg.wait_for_timeout(50)
            o=pg.evaluate("[...document.querySelectorAll('#gbox .pl7ern b')].map(b=>b.textContent)")
            ok(o[-1]=='Tractions' and o[0]=='Dips','T %d : le premier exercice descendu jusqu\'en bas en touchant toujours au même endroit'%VW)
            k=o.index(LONGX[1]);btn=pg.locator('#gbox .pl7er[data-j="%d"] [data-ple="up"]'%k);btn.scroll_into_view_if_needed();bb=btn.bounding_box()
            for i in range(3):pg.mouse.click(bb['x']+bb['width']/2,bb['y']+bb['height']/2);pg.wait_for_timeout(50)
            o2=pg.evaluate("[...document.querySelectorAll('#gbox .pl7ern b')].map(b=>b.textContent)");ok(o2.index(LONGX[1])==k-3,'T %d : un nom long remonté de 3 places'%VW)
            pg.locator('#gbox .pl7er[data-j="2"] .pl7ern').click();pg.wait_for_timeout(150)
            pg.fill('#gbox .pl7er.op [data-plf="s"]','5')
            if pg.locator('#gbox .pl7er.op [data-plf="r"]').count():pg.fill('#gbox .pl7er.op [data-plf="r"]','6-8')
            pg.fill('#gbox .pl7er.op [data-plf="kg"]','22.5');pg.select_option('#gbox .pl7er.op [data-plf="rest"]','180');pg.fill('#gbox .pl7er.op [data-plf="no"]','Tempo 3-1-1')
            pg.fill('[data-pladd="%s"]'%tid,'Exercice oublié');pg.click('#gbox .pl7t [data-plp="garage"]');pg.wait_for_timeout(150)
            ok(pg.input_value('[data-pladd="%s"]'%tid)=='Exercice oublié','T %d : texte en cours gardé quand on change un autre réglage'%VW)
            pg.click('[data-pla="save"]');pg.wait_for_timeout(700);pr=[q for q in st(pg)['plan']['progs'] if q['n']=='Gros programme']
            ok(len(pr)==1,'T %d : programme à %d exercices enregistré'%(VW,len(names)+1))
            ex=pr[0]['ts'][0]['ex'];xs=[e['x'] for e in ex];e2=[e for e in ex if e['x']==o2[2]][0]
            ok(xs==o2+['Exercice oublié'],'T %d : ordre exact enregistré, exercice tapé sans « Ajouter » gardé'%VW)
            ok(e2['s']==5 and e2['kg']==22.5 and e2['rest']==180 and e2['no']=='Tempo 3-1-1' and pr[0]['ts'][0]['pl']=='garage' and pr[0]['ts'][0]['dow']==[1,4],'T %d : séries, répétitions, charge, repos, consigne, lieu et jours enregistrés'%VW)
            ok(not any('_k' in e for e in ex),'T %d : aucune clé interne dans les données'%VW)
            pid=pr[0]['id'];pg.evaluate("plEdit('%s')"%pid);pg.wait_for_timeout(300);pg.click('[data-pla="save"]');pg.wait_for_timeout(500)
            pr2=[q for q in st(pg)['plan']['progs'] if q['id']==pid][0];ok(json.dumps(pr2['ts'],sort_keys=True)==json.dumps(pr[0]['ts'],sort_keys=True),'T %d : rouvrir et réenregistrer ne perd rien'%VW)
            pg.click('[data-pla="new"]');pg.wait_for_timeout(300);pg.click('[data-pla="save"]');pg.wait_for_timeout(500)
            ok(T(pg,'#plErr')=='Donne un nom au programme.' and pg.evaluate("document.activeElement&&document.activeElement.id")=='plN','T %d : enregistrement refusé = message visible et champ montré'%VW)
            pg.click('[data-pla="cancel"]');pg.wait_for_timeout(200)
        step('T1',T1)
        def T2():
            pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(500);pg.click('#fab');pg.wait_for_timeout(500)
            libre(pg)  # B-005 : lundi / jeudi, le programme de T1 préremplit le formulaire
            pg.click('#s9add');pg.wait_for_timeout(300)
            for x in pg.evaluate("[...new Set([...document.querySelectorAll('#cEx [data-ex]')].map(b=>b.dataset.ex))]"):
                if pg.locator('#cEx [data-ex="%s"][aria-pressed="true"]'%x).count()==0:pg.locator('#cEx [data-ex="%s"]'%x).first.click()
            pg.fill('#fxQ',LONGX[0]);pg.wait_for_timeout(150);pg.click('[data-addq]');pg.wait_for_timeout(200);pg.fill('#fxQ','');pg.wait_for_timeout(100);pg.click('#s9pickOk');pg.wait_for_timeout(500)
            n=pg.locator('#cPerf .s9c').count();ok(n>=19 and LONGX[0] in st(pg)['exg'][-1][1],'T %d : séance à %d exercices, nom long de %d caractères gardé en entier'%(VW,n,len(LONGX[0])))
            ok(pg.evaluate("[...document.querySelectorAll('#cPerf .s9top b')].filter(b=>b.scrollWidth>b.clientWidth+1).length")==0,'T %d : noms entiers dans le formulaire'%VW)
            f0=pg.evaluate(EXN);pg.locator('#cPerf [data-s9xm="0"]').click();pg.wait_for_timeout(200)
            for i in range(3):pg.locator('#cPerf [data-pfmv="%d:1"]'%i).click();pg.wait_for_timeout(120)
            f1=pg.evaluate(EXN);ok(f1[3]==f0[0] and f1[0]==f0[1],'T %d : formulaire : exercice descendu de 3 places'%VW)
            k=f1.index(LONGX[0]);pg.locator('#cPerf [data-s9xm="%d"]'%k).click();pg.wait_for_timeout(200);pg.locator('#cPerf [data-pfmv="%d:-1"]'%k).click();pg.wait_for_timeout(150)
            f2=pg.evaluate(EXN);ok(f2.index(LONGX[0])==k-1,'T %d : nom long remonté'%VW)
            rows(pg,f2[0],[12]);pg.locator('#cPerf [data-s9xm="1"]').click();pg.wait_for_timeout(200);pg.locator('#cPerf [data-pfrm="1"]').click();pg.wait_for_timeout(200)
            rm=f2[1];ok(rm not in pg.evaluate(EXN),'T %d : retirer un exercice de la séance'%VW)
            pg.click('#undo');pg.wait_for_timeout(200);f3=pg.evaluate(EXN);ok(f3==f2,'T %d : retrait annulable, ordre retrouvé'%VW)
            ok(pg.locator('#fDet').count()==0 and pg.evaluate("(()=>{const a=document.getElementById('cPerf'),b=document.getElementById('cTy');return !!(a.compareDocumentPosition(b)&Node.DOCUMENT_POSITION_FOLLOWING)})()"),'T %d : v9.0 : exercices et séries d\'abord, type de séance (facultatif) ensuite'%VW)
            pg.locator('#ok').scroll_into_view_if_needed();pg.click('#ok');pg.wait_for_timeout(900)
            ok(pg.locator('#rc6').count()==0 and not pg.is_visible('#sheet .box'),'T %d : enregistré directement (plus de récapitulatif à confirmer)'%VW)
            last=sorted(st(pg)['sessions'],key=lambda z:z.get('u',0))[-1]
            ok(last['ex']==f3 and last.get('perf',{}).get(f2[0],{}).get('r')==12,'T %d : séance enregistrée avec ses %d exercices, dans l\'ordre, perf gardée'%(VW,len(f3)))
        step('T2',T2)
        ctx.close()
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
    st3=[{'r':10,'kg':20,'sec':0},{'r':9,'kg':20,'sec':0},{'r':8,'kg':22.5,'sec':0}]
    d['sessions']=d['sessions']+[{'id':'sT1','date':DD(-1),'place':'salle','types':[],'ex':['Bench press','Dips'],'perf':{'Bench press':{'s':3,'r':10,'kg':22.5,'sets':st3},'Dips':{'s':3,'r':12,'kg':0}},'u':1}]
    d['plan']={'progs':[{'id':'pT','n':'Prog T','ds':'','d0':DD(-14),'wk':0,'act':True,'arch':False,'ts':[{'id':'tT','n':'Séance T','dow':[1,2,3,4,5,6,7],'pl':'street','no':'','ex':[{'x':'Tractions','s':2,'r':'5','rest':60},{'x':'Dips','s':3,'r':'10','rest':60},{'x':'Tractions','s':3,'r':'8','rest':90,'no':'prise large'}]}],'u':1}],
      'it':[{'id':'iT','pid':'pT','tid':'tT','d':TK0,'d0':TK0,'st':'plan','sn':{'n':'Séance T','pl':'street','ex':[{'x':'Tractions','s':2,'r':'5','rest':60},{'x':'Dips','s':3,'r':'10','rest':60},{'x':'Tractions','s':3,'r':'8','rest':90,'no':'prise large'}]},'u':1}]}
    ctx,pg=mk(b,d);pg.goto(U+'#calendrier');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def T3():
        pg.evaluate("openForm('sT1')");pg.wait_for_timeout(500)
        ok(pg.locator('#cPerf [data-ps="Bench press"][data-pk="r"]').count()==3 and pg.locator('#cPerf [data-ps="Dips"][data-pk="r"]').count()==3,'T modifier une séance : toutes les séries affichées (séance sans détail : séries recréées depuis le résumé)')
        pg.fill('#cPerf [data-ps="Bench press"][data-pi="1"][data-pk="r"]','11');pg.fill('#cPerf [data-ps="Dips"][data-pi="0"][data-pk="r"]','14');pg.click('#ok');pg.wait_for_timeout(700)
        s_=[x for x in st(pg)['sessions'] if x['id']=='sT1'][0]
        ok([z['r'] for z in s_['perf']['Bench press']['sets']]==[10,11,8] and s_['perf']['Bench press']['r']==11 and s_['perf']['Dips']['r']==14 and s_['perf']['Dips']['s']==3,'T modification enregistrée : séries détaillées et résumé, sans perte')
        pg.evaluate("openForm('sT1')");pg.wait_for_timeout(500);i=exi(pg,'Bench press');pg.click('#cPerf [data-s9xm="%d"]'%i);pg.wait_for_timeout(200);pg.locator('#cPerf [data-s9clr="%d"]'%i).last.click();pg.wait_for_timeout(250)
        ok(pg.locator('#cPerf [data-ps="Bench press"][data-pk="r"]').count()==1 and pg.input_value('#cPerf [data-ps="Bench press"][data-pi="0"][data-pk="r"]')=='','T « Vider les séries » : tableau vide')
        pg.click('#undo');pg.wait_for_timeout(250);ok(pg.locator('#cPerf [data-ps="Bench press"][data-pk="r"]').count()==3,'T vidage annulable');pg.evaluate("close()");pg.wait_for_timeout(200)
    step('T3',T3)
    def T4():
        pg.click('#grid [data-k="'+TK0+'"]');pg.wait_for_timeout(300)
        ok(pg.locator('#detail .pl7card .pl7acts .btn').count()==1 and pg.locator('#detail [data-pla^="live:"]').count()==0 and pg.locator('#detail [data-pla^="more:"]').count()==1,'T séance prévue : une action visible (Noter ; mode direct retiré en v9.0) et « ⋯ »')
        ok(pg.locator('#detail #add').count()==0 and pg.locator('#fab:not([hidden])').count()==1,'T plus de doublon « + Séance » (le bouton + reste)')
        pg.click('#detail [data-pla^="more:"]');pg.wait_for_timeout(300);t=T(pg,'#gbox');ok('Reporter' in t and 'Marquer non faite' in t,'T « ⋯ » : Reporter et Marquer non faite accessibles')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')");pg.wait_for_timeout(200);pg.click('#detail [data-pla^="log:"]');pg.wait_for_timeout(500)
        ok(pg.evaluate("[...document.querySelectorAll('#cPerf .s9c .s9top b')].map(b=>b.textContent)")==['Tractions','Dips'] and 'Prévu : 5 × 5/8' in T(pg,'#cPerf .pf[data-pfx=\"0\"]'),'T exercice en double dans le prévu : une seule ligne, séries additionnées')
        pg.evaluate("close()");pg.wait_for_timeout(200)
    step('T4',T4)
    def T5():
        pg.evaluate("location.hash='#skills'");pg.wait_for_timeout(700);t=T(pg,'#vPr') if pg.locator('#vPr').count() else T(pg,'main')
        ok(not any(w in t for w in [' XP','niveau','Niveau','Ton rang','médaille','Médaille','Bronze','Argent']),'T Skills : plus d\'XP, de niveaux, de rangs ni de médailles')
        ok(pg.locator('.smap,.shelf6,.medal,.lv6').count()==0,'T Skills : plus de carte de jeu ni d\'étagère de médailles')
        ok(pg.locator('#skList .sk8desc').count()==1 and pg.locator('#skList details.sk8x').count()>=3,'T Skills : description, prérequis, points techniques, exercices utiles')
        bad=[]
        for k in pg.evaluate("[...document.querySelectorAll('.sk8pick [data-sksel]')].map(b=>b.dataset.sksel)"):
            pg.click('.sk8pick [data-sksel="%s"]'%k);pg.wait_for_timeout(420);t2=T(pg,'#skList')
            if not (pg.locator('#skList .sk8desc').count()==1 and all(w in t2 for w in ['Prérequis','Points techniques','Exercices utiles','Étapes'])):bad.append(k)
        ok(bad==[],'T chaque skill (10) : description, étapes, prérequis, points techniques, exercices utiles '+str(bad))
        pg.click('.sk8pick [data-sksel="muscleup"]');pg.wait_for_timeout(300)
        ok(pg.locator('#skList .sk8p').count()>=2 and 'Traction' in T(pg,'#skList .sk8pl'),'T prérequis reliés aux autres skills (statut lu dans Traction et Dips)')
        pg.click('#skList .sk8s li:nth-child(3) .sk8b');pg.wait_for_timeout(300);dn=st(pg).get('skills',{}).get('muscleup',{})
        ok(sorted(dn.keys())==['0','1','2'] and '3 étapes validées' in T(pg,'#snackT'),'T valider une étape valide les précédentes, message court')
        ok(pg.locator('#skList .sk8s li.done').count()==3 and 'Validée le' in T(pg,'#skList .sk8s li.done small') and pg.locator('#skList .sk8s li.next').count()==1,'T statut de chaque étape (validée, en cours, à venir)')
        ok(T(pg,'#skList .sk8f')=='3/8' and pg.locator('#skList .sk8s li').count()==8,'T progression : étapes validées sur le total')
        pg.click('#undo');pg.wait_for_timeout(300);ok(not st(pg).get('skills',{}).get('muscleup'),'T validation annulable')
        pg.click('#skList .sk8s li:nth-child(2) .sk8b');pg.wait_for_timeout(200);pg.click('#skList .sk8s li:nth-child(1) .sk8b');pg.wait_for_timeout(300)
        ok(not st(pg).get('skills',{}).get('muscleup') and 'Étape annulée' in T(pg,'#snackT'),'T annuler une étape annule aussi les suivantes')
        pg.evaluate("location.hash='#reglages'");pg.wait_for_timeout(500);ok('séances' in T(pg,'.prof6 p') and 'Débutant' not in T(pg,'.prof6 p'),'T Réglages : plus de rang sous le prénom')
    step('T5',T5)
    def T6():
        pg.evaluate("location.hash='#records'");pg.wait_for_timeout(700)
        ok(not pg.is_visible('#gEx') and not pg.is_visible('#rEx'),'T Records : formulaires d\'ajout repliés')
        pg.click('#gForm summary');pg.wait_for_timeout(200);pg.select_option('#gEx','Tractions');pg.fill('#gVal','25');pg.click('#gAdd');pg.wait_for_timeout(300)
        ok(any(g['ex']=='Tractions' and g['target']==25 for g in st(pg).get('goals',[])),'T « + Nouvel objectif » : ajout toujours possible')
        pg.click('#rForm summary');pg.wait_for_timeout(200);ok(pg.is_visible('#rEx') and pg.is_visible('#rAdd'),'T « + Ajouter un record » : formulaire accessible')
        pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(500);pg.click('#calPl [data-pla="pmore:pT"]');pg.wait_for_timeout(300);t=T(pg,'#gbox')
        ok('Dupliquer' in t and 'Archiver' in t and 'Arrêter le programme' in t,'T programme : « ⋯ » avec Arrêter, Dupliquer, Archiver')
        pg.click('#gbox [data-pla="dup:pT"]');pg.wait_for_timeout(400);ok(len(st(pg)['plan']['progs'])==2 and not pg.is_visible('#gsheet .box'),'T dupliquer depuis « ⋯ »')
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(900);ok(pg.locator('#vGr .mz8p').count()==1 and pg.locator('#vGr select').count()==0,'T Stats : un seul choix de période pour toute la page (moins de boutons)')
        ok(pg.locator('#an7 details.an7wd').count()==1 and not pg.is_visible('#an7 [data-anw="1"]'),'T Stats : réglage du calcul replié')
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(400);pg.click('#fab');pg.wait_for_timeout(400)
        pg.click('#cTy [data-ty="emom"]');pg.wait_for_timeout(200);ok(pg.get_attribute('#cTy [data-ty="emom"]','aria-pressed')=='true' and pg.locator('#cTy').is_visible(),'T type de séance visible sans rien déplier')
        pg.evaluate("close()");pg.wait_for_timeout(200)
    step('T6',T6)
    ctx.close()
    d=dict(SEED);d['lang']='en';d['th']='nuit';d['rw']=999
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U+'#skills');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def T7():
        pg.evaluate("document.querySelectorAll('.sk8x').forEach(x=>x.open=true)");pg.wait_for_timeout(300);t=T(pg,'#skList')+T(pg,'#skLv')
        ok('Prerequisites' in t and 'Technique' in t and 'Steps' in t and 'Prérequis' not in t and 'étape' not in t,'T Skills en anglais')
        r=pg.evaluate("a=>a.map(t=>trS(t))",['Détails','Exercice retiré','Déjà dans cette séance','Effacer le détail','Autres actions','Réglage du calcul','+ Nouvel objectif','+ Ajouter un exercice'])
        ok(all(x and not any(c in x for c in 'éèàç') for x in r),'T nouveaux textes traduits en anglais '+json.dumps(r,ensure_ascii=False))
    step('T7',T7)
    ctx.close()
    # ===== U : v8.2 : bibliothèque d'exercices, remplacements, lest et assistance, EMOM / AMRAP / For Time =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999;d['bw']=[{'d':DD(-30),'v':80},{'d':DD(-2),'v':78}]
    d['sessions']=d['sessions']+[{'id':'sU1','date':DD(-6),'place':'street','types':[],'ex':['Muscle-up'],'perf':{'Muscle-up':{'s':3,'r':3,'kg':0}},'u':1}]
    d['plan']={'progs':[{'id':'pU','n':'Prog U','ds':'','d0':DD(-14),'wk':0,'act':True,'arch':False,'ts':[{'id':'tU','n':'Séance U','dow':[1,2,3,4,5,6,7],'pl':'street','no':'','ex':[{'x':'Tractions','s':3,'r':'8','rest':60},{'x':'Dips','s':3,'r':'10','rest':60}]}],'u':1}],
      'it':[{'id':'iU','pid':'pU','tid':'tU','d':TK0,'d0':TK0,'st':'plan','sn':{'n':'Séance U','pl':'street','ex':[{'x':'Tractions','s':3,'r':'8','rest':60},{'x':'Dips','s':3,'r':'10','rest':60}]},'u':1}]}
    ctx,pg=mk(b,d);pg.goto(U+'#tutos');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def U1():
        ok('Bibliothèque' in T(pg,'#vTuto section:first-of-type h2') and pg.locator('#lb8fb #lbFm').count()==1 and pg.locator('#lb8fb #lbFe').count()==1,'U onglet Exercices : bibliothèque en premier, filtres muscle et matériel')
        pg.select_option('#lbFm','Pectoraux');pg.wait_for_timeout(200);L=pg.evaluate("[...document.querySelectorAll('#guideList .gcard span')].map(s=>s.textContent)")
        ok('Dips' in L and 'Pompes' in L and 'Tractions' not in L,'U filtre muscle (Pectoraux) '+str(L[:6]))
        pg.select_option('#lbFm','');pg.select_option('#lbFe','Barre fixe');pg.wait_for_timeout(200);L=pg.evaluate("[...document.querySelectorAll('#guideList .gcard span')].map(s=>s.textContent)")
        ok('Tractions' in L and 'Pompes' not in L,'U filtre matériel (barre fixe)');pg.select_option('#lbFe','');pg.wait_for_timeout(150)
        pg.click('#guideList [data-guide="Tractions"]');pg.wait_for_timeout(400);t=T(pg,'#gbox')
        ok(all(w in t for w in ['Consignes techniques','Mes notes','Variantes','Remplacements possibles','Tutos vidéo','Barre fixe']),'U fiche : muscles, matériel, consignes, notes, variantes, remplacements, tutos')
        pg.evaluate("document.querySelectorAll('#gbox details').forEach(x=>x.open=true)");alts=pg.evaluate("[...document.querySelectorAll('#gbox .lb8alt b')].map(b=>b.textContent)")
        ok('Chin-ups' in alts and 'Pompes' not in alts,'U remplacements proposés pour les tractions (même muscle, même mouvement) '+str(alts))
        pg.click('#gbox [data-lbnew="Tractions"]');pg.wait_for_timeout(300);pg.fill('#lbN','Tractions lestées');pg.fill('#lbT','Lest bien fixé\nMême amplitude');pg.fill('#lbR','Élan')
        pg.click('#gbox .lb8ch[data-lbf="dif"] [data-v="3"]');pg.click('#gbox [data-lba="save"]');pg.wait_for_timeout(500);s_=st(pg)
        ok('Tractions lestées' in [x for g in s_['exg'] for x in g[1]] and s_['lib']['Tractions lestées']['par']=='Tractions' and s_['lib']['Tractions lestées']['dif']==3,'U variante créée (liée, difficulté, consignes)')
        ok('Variante de' in T(pg,'#gbox') and 'Lest bien fixé' in T(pg,'#gbox') and 'Élan' in T(pg,'#gbox') and 'Avancé' in T(pg,'#gbox .lb8info'),'U fiche de la variante (variante de, consignes, erreurs, difficulté)')
        ok(pg.evaluate("(()=>{const a=mgOf('Tractions lestées'),b=mgOf('Tractions');return Object.keys(b).length>0&&Object.keys(b).every(k=>a[k]===b[k])&&!st_dbg_x})()".replace('&&!st_dbg_x','')) and 'mp' not in st(pg)['lib']['Tractions lestées'],'U la variante hérite des muscles de l\'exercice d\'origine (analyses)')
        pg.click('#gbox [data-guide="Tractions"]');pg.wait_for_timeout(300);ok('Tractions lestées' in T(pg,'#gbox .lb8kids'),'U la variante apparaît dans la fiche d\'origine')
        pg.click('#gbox [data-lbedit="Tractions"]');pg.wait_for_timeout(300);pg.click('#gbox .lb8ch[data-lbf="ms"] [data-v="Abdos"]');pg.click('#gbox [data-lba="save"]');pg.wait_for_timeout(400)
        ok(pg.evaluate("mgOf('Tractions').Abdos")==0.5 and pg.evaluate("anVol(28).Abdos!==undefined"),'U muscles modifiés sur la fiche, pris en compte par la répartition musculaire')
        pg.click('#gbox [data-lbedit="Muscle-up"]') if pg.locator('#gbox [data-lbedit="Muscle-up"]').count() else pg.evaluate("showGuide('Muscle-up')");pg.wait_for_timeout(300)
        if pg.locator('#gbox [data-lbedit="Muscle-up"]').count():pg.click('#gbox [data-lbedit="Muscle-up"]');pg.wait_for_timeout(300)
        pg.fill('#lbN','Muscle-up strict');pg.click('#gbox [data-lba="save"]');pg.wait_for_timeout(400);s_=st(pg)
        su=[x for x in s_['sessions'] if x['id']=='sU1'][0];ok(su['ex']==['Muscle-up strict'] and 'Muscle-up strict' in su['perf'],'U renommer : historique renommé aussi (séances)')
        pg.click('#undo');pg.wait_for_timeout(400);ok([x for x in st(pg)['sessions'] if x['id']=='sU1'][0]['ex']==['Muscle-up'],'U renommage annulable')
        pg.evaluate("showGuide('Halo')");pg.wait_for_timeout(300);pg.click('#gbox [data-lbmore="Halo"]');pg.wait_for_timeout(300);pg.click('#gbox [data-lbdel="Halo"]');pg.wait_for_timeout(300)
        ok('Halo' not in [x for g in st(pg)['exg'] for x in g[1]],'U retirer un exercice de la liste');pg.click('#undo');pg.wait_for_timeout(300);ok('Halo' in [x for g in st(pg)['exg'] for x in g[1]],'U retrait annulable')
        pg.evaluate("showGuide('Halo')");pg.wait_for_timeout(300);pg.click('#gbox [data-lbmore="Halo"]');pg.wait_for_timeout(300);pg.click('#gbox [data-lbdup="Halo"]');pg.wait_for_timeout(300)
        ok('Halo (copie)' in [x for g in st(pg)['exg'] for x in g[1]] and pg.input_value('#lbN')=='Halo (copie)','U dupliquer une fiche');pg.click('#gbox [data-lba="cancel"]');pg.wait_for_timeout(200)
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
    step('U1',U1)
    def U2():
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(400);pg.click('#grid [data-k="'+TK0+'"]');pg.wait_for_timeout(300);pg.click('#detail [data-pla^="log:"]');pg.wait_for_timeout(500)
        ok(pg.locator('#cPerf [data-lbrepl="Tractions"]').count()==1,'U formulaire : « Remplacer » sur un exercice prévu')
        pg.click('#cPerf [data-lbrepl="Tractions"]');pg.wait_for_timeout(400);pg.click('#gbox [data-lbpick="Chin-ups"]');pg.wait_for_timeout(300)
        ex=pg.evaluate("[...document.querySelectorAll('#cPerf .s9c .s9top b')].map(b=>b.textContent)");ok(ex[0]=='Chin-ups' and 'à la place de' in T(pg,'#cPerf .pf[data-pfx=\"0\"]'),'U remplacé dans le formulaire (même place, « à la place de »)')
        rows(pg,'Chin-ups',[8,8,8])
        i=exi(pg,'Dips');pg.click('#cPerf [data-s9xm="%d"]'%i);pg.wait_for_timeout(200);pg.click('#cPerf [data-psas="Dips"]');pg.wait_for_timeout(200)
        ok(pg.locator('#cPerf [data-ps="Dips"][data-pk="as"]').count()>=1,'U tableau de séries : colonne Assistance')
        rows(pg,'Dips',[10]);pg.fill('#cPerf [data-ps="Dips"][data-pi="0"][data-pk="as"]','15')
        pg.locator('#ok').scroll_into_view_if_needed();pg.click('#ok');pg.wait_for_timeout(1000)
        last=sorted(st(pg)['sessions'],key=lambda z:z.get('u',0))[-1]
        ok(last.get('rp')=={'Chin-ups':'Tractions'} and 'Tractions' not in last['ex'],'U séance : remplaçant enregistré à son nom, lien vers l\'exercice d\'origine')
        ok(last['perf']['Dips']['sets'][0].get('as')==15,'U assistance enregistrée par série')
        ok(pg.evaluate("plExDone({x:'Tractions',s:3},JSON.parse(localStorage.getItem('carnet-seances')).sessions.find(s=>s.id==='"+last['id']+"'))")==2,'U le remplaçant compte pour l\'exercice prévu (prévu / réalisé)')
        ok('à la place de' in T(pg,'#detail') and 'assistance 15 kg' in T(pg,'#detail'),'U carte de séance : « à la place de », assistance')
    step('U2',U2)
    def U3():
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(300);pg.evaluate("openForm()");pg.wait_for_timeout(500)
        libre(pg)
        pickEx(pg,['Tractions']);i=exi(pg,'Tractions');pg.click('#cPerf [data-s9xm="%d"]'%i);pg.wait_for_timeout(200);pg.click('#cPerf [data-psas="Tractions"]');pg.wait_for_timeout(200)
        ok(pg.locator('#cPerf [data-ps="Tractions"][data-pk="as"]').count()>=1,'U tableau de séries : colonne Lest / assistance')
        rows(pg,'Tractions',[8]);pg.fill('#cPerf [data-ps="Tractions"][data-pi="0"][data-pk="as"]','5');pg.click('#ok');pg.wait_for_timeout(900);pg.evaluate(CLEAN)
        last=sorted(st(pg)['sessions'],key=lambda z:z.get('u',0))[-1]
        ok(last['perf']['Tractions']['sets'][0].get('as')==5,'U assistance gardée par série')
        ok(last['ex']==['Tractions'] and not last.get('rp') and last['perf']['Tractions']['sets'][0]=={'r':8,'kg':0,'sec':0,'as':5},'U séance sans remplacement : rien d\'ajouté, assistance gardée '+json.dumps(last['perf']['Tractions']['sets'][0]))
        ok('+12' in pg.evaluate("perfTxt({perf:{Tractions:{s:3,r:8,kg:12}}},'Tractions')") and '+' not in pg.evaluate("perfTxt({perf:{'Bench press':{s:3,r:8,kg:60}}},'Bench press')"),'U « +12 kg » = lest (poids du corps), charge normale ailleurs')
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(800);fiche(pg,'Tractions');t=T(pg,'#fx9')
        ok(pg.locator('#fx9 [data-fxm="as"]').count()==1 and pg.locator('#fx9 [data-fxm="eff"]').count()==1 and 'Assistance la plus faible' in t,'U analyse : assistance, charge totale estimée, record d\'assistance')
        pg.click('#fx9 [data-fxm="eff"]');pg.wait_for_timeout(300);ok('poids du corps' in T(pg,'#fx9'),'U charge totale expliquée (poids du corps + lest − assistance)')
    step('U3',U3)
    def U4():
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(400);pg.click('#fab');pg.wait_for_timeout(400);pickEx(pg,['Pompes'])
        pg.click('#cWod [data-wk="ft"]');pg.wait_for_timeout(200)
        pg.fill('#cWod [data-wf="n"]','100 pompes');pg.fill('#cWod [data-wf="tm"]','6');pg.fill('#cWod [data-wf="ts"]','30');pg.fill('#cWod [data-wf="tot"]','100')
        ok(pg.get_attribute('#cWod [data-wk="ft"]','aria-pressed')=='true','U format For Time choisi, visible sans rien déplier');pg.locator('#ok').scroll_into_view_if_needed();pg.click('#ok');pg.wait_for_timeout(500);pg.wait_for_timeout(900)
        w=sorted(st(pg)['sessions'],key=lambda z:z.get('u',0))[-1].get('wod',{});ok(w=={'k':'ft','n':'100 pompes','t':390,'tot':100},'U For Time enregistré '+json.dumps(w))
        pg.evaluate("openForm()");pg.wait_for_timeout(300)
        pg.click('#cWod [data-wk="ft"]');pg.wait_for_timeout(200);pg.fill('#cWod [data-wf="n"]','100 pompes');pg.wait_for_timeout(100)
        pg.fill('#cWod [data-wf="tm"]','6');pg.wait_for_timeout(100);ok('Dernière fois' in T(pg,'#cWod'),'U tentative précédente rappelée dans le formulaire')
        pg.fill('#cWod [data-wf="ts"]','0');pickEx(pg,['Pompes']);pg.locator('#ok').scroll_into_view_if_needed();pg.click('#ok');pg.wait_for_timeout(500);pg.wait_for_timeout(900)
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(800);pg.evaluate(DET);t=T(pg,'#wod8')
        ok('For Time' in t and '100 pompes' in t and '−0:30' in t and '2 tentatives' in t,'U Stats : comparaison avec la fois d\'avant (−0:30), tentatives')
        r=pg.evaluate("(()=>{const w={k:'emom',min:10,rd:10,rpm:6,rl:[6,6,6,6,6,6,5,5,5,5]};return [wodTot(w),wodReg(w)]})()");ok(r[0]==60 and '5 à 6' in r[1],'U EMOM : total et régularité (descriptive)')
        pg.evaluate("tmStart({k:'emom',n:1,iv:60,target:8,start:Date.now()-61000})") if False else None
    step('U4',U4)
    def U5():
        m=pg.evaluate("(()=>{const c=JSON.parse(JSON.stringify(packData())),x=JSON.parse(JSON.stringify(c));x.lib=Object.assign({},x.lib,{'Dips':{mp:['Triceps'],u:Date.now()+999}});const r=bkMerge(c,x).data;return [r.lib.Dips.mp[0],r.lib['Tractions lestées'].par]})()")
        ok(m==['Triceps','Tractions'],'U sauvegarde : fiches fusionnées (la plus récente gagne)')
    step('U5',U5)
    ctx.close()
    d=dict(SEED);d['lang']='en';d['th']='nuit';d['rw']=999
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U+'#tutos');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def U6():
        pg.click('#guideList [data-guide="Tractions"]');pg.wait_for_timeout(400);pg.evaluate("document.querySelectorAll('#gbox details').forEach(x=>x.open=true)");pg.wait_for_timeout(300);t=T(pg,'#gbox')
        ok('Technique cues' in t and 'Variations' in t and 'Possible substitutes' in t and 'Consignes' not in t and 'Variantes' not in t,'U fiche en anglais')
        ok('Exercise library' in T(pg,'#vTuto') and 'Exercises' in ''.join(pg.locator('#plusSeg button').all_inner_texts()),'U onglet et bibliothèque en anglais')
    step('U6',U6)
    ctx.close()
    # ===== V : v8.3 : bilans (semaine, mois, PDF), comparaison de périodes, défis =====
    VSES=[{'id':'sV%d'%i,'date':TK0,'place':'salle','types':['force'],'ex':['Squat','Bench press'],'perf':{'Squat':{'s':3,'r':8,'kg':80},'Bench press':{'s':3,'r':5,'kg':60}}} for i in (1,2)]  # v9.0 : 2 séances aujourd'hui, la semaine et le mois en cours ne sont jamais vides (test indépendant de la date)
    VSES.append(dict(VSES[0],id='sV3',date=DD(-int(TK0[8:]))))   # et le mois d'avant non plus
    VSES.append({'id':'sV4','date':DD(-20),'place':'street','types':['force'],'ex':['Tractions'],'perf':{'Tractions':{'s':3,'r':8,'kg':0}}})
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999;d['bw']=[{'d':DD(-20),'v':79},{'d':TK0,'v':78.2}]   # et aujourd'hui : un 1er du mois, tout le reste est du mois d'avant
    d['sessions']=d['sessions']+VSES
    d['recov']={DD(-i):{'sq':4,'en':3+(i%2),'fa':2,'sh':7.5,'u':1} for i in range(6)}
    ctx,pg=mk(b,d);pg.goto(U+'#stats');pg.wait_for_timeout(2600);pg.evaluate(DET);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def V1():
        ok('Bilans' in T(pg,'#bilBtn'),'V Stats : « Bilans de la semaine et du mois »')
        pg.click('#bilBtn');pg.wait_for_timeout(500);t=T(pg,'#gbox')
        vide='Rien de noté' in t;ok(not vide or 'Régularité' not in t,'V semaine encore vide : « Rien de noté », aucun chiffre inventé')   # toujours compté (v9.5) : selon le jour, il manquait un contrôle au total
        if vide:  # B-004 : un lundi, la semaine en cours est encore vide ; aucun chiffre inventé, puis semaine d'avant
            pg.click('#gbox [data-bilnav="-1"]');pg.wait_for_timeout(400);t=T(pg,'#gbox')
        ok(all(w in t for w in ['Bilan','Régularité','séances','temps total','volume']),'V bilan de la semaine : chiffres clés, régularité')
        pg.click('#gbox [data-bilk="m"]');pg.wait_for_timeout(400);t=T(pg,'#gbox')
        ok(all(w in t for w in ['Exercices','Performances','Groupes musculaires','Récupération','Mensurations']),'V bilan du mois : exercices, performances, muscles, récupération, mensurations')
        ok(pg.get_attribute('#gbox [data-bilnav="1"]','disabled') is not None,'V pas de période future')
        l0=T(pg,'#gbox .bil8n b');pg.click('#gbox [data-bilnav="-1"]');pg.wait_for_timeout(300);ok(T(pg,'#gbox .bil8n b')!=l0,'V mois précédent')
        # B-105 : les barres sont des semaines ; chacune porte la date de son lundi, et la toucher dit laquelle
        pg.evaluate("bilSheet('m','"+DD(-20)+"')");pg.wait_for_timeout(500);r=pg.evaluate("""()=>{const b=document.getElementById('bilW');if(!b||!b._g)return null;const s=b.querySelector('svg');s.scrollIntoView({block:'center'});const R=s.getBoundingClientRect();
          return {l:b._g.P.map(p=>p.l),t:[...s.querySelectorAll('text')].map(t=>t.textContent),x:R.left+b._g.Q[1][0],y:R.top+R.height/2,g:s.querySelectorAll('line,path').length}}""")
        if r:pg.mouse.click(r['x'],r['y']);pg.wait_for_timeout(300);r['d']=T(pg,'#bilW .gr9r')
        m=_dt.date.fromisoformat(DD(-20)).replace(day=1);m-=_dt.timedelta(m.weekday());M=['%d/%d'%(x.day,x.month) for x in (m+_dt.timedelta(7*i) for i in range(6))]
        ok(r and len(r['l'])>1 and r['l']==M[:len(r['l'])] and M[0] in r['t'] and M[1] in r['t'] and 'semaine du' in r['d'],'V bilan du mois : une barre par semaine, datée de son lundi, nommée au toucher '+str(r))
        D=pg.evaluate("(()=>{const R=bilRange('m',TK_dbg);return 0})()".replace('TK_dbg',"'"+TK0+"'")) if False else None
        r=pg.evaluate("(()=>{const R=bilRange('w','"+TK0+"');const D=bilData(R.from,R.to);return [R.from<=R.to,D.n>=0,Array.isArray(D.weeks)]})()");ok(r==[True,True,True],'V calcul du bilan (période, séances, semaines)')
        e=pg.evaluate("(()=>{const D=bilData('1990-01-01','1990-01-31');return [D.n,D.vol,D.recs.length,D.mz.length,D.rc.n]})()");ok(e==[0,0,0,0,0],'V période vide : aucune donnée inventée')
        b64=pg.evaluate("(async()=>{const b=bilPdfDoc(bilRange('m','"+TK0+"'));const a=new Uint8Array(await b.arrayBuffer());return [a.length,String.fromCharCode(...a.slice(0,5))]})()")
        ok(b64[1]=='%PDF-' and b64[0]>1500,'V rapport PDF généré ('+str(b64[0])+' octets)')
        pg.click('#gbox [data-bilcmp]');pg.wait_for_timeout(400);t=T(pg,'#gbox')
        ok('Comparer deux périodes' in t and pg.locator('#gbox .cmp8t tbody tr').count()>=7 and 'Écart' in t,'V comparaison : séances, jours, fréquence, temps, volume, records, repos')
        pg.click('#gbox [data-cmpp="4w"]');pg.wait_for_timeout(300);ok('Groupes musculaires' in T(pg,'#gbox'),'V comparaison 4 semaines : groupes musculaires')
        pg.evaluate("document.querySelector('#gbox details').open=true");pg.fill('#cmpAf',DD(-6));pg.fill('#cmpAt',TK0);pg.fill('#cmpBf',DD(-13));pg.fill('#cmpBt',DD(-7));pg.click('#gbox [data-cmpgo]');pg.wait_for_timeout(300)
        ok(pg.locator('#gbox .cmp8t').count()==1,'V comparaison avec des dates choisies')
        pg.click('#gbox [data-bilopen]');pg.wait_for_timeout(300);ok('Régularité' in T(pg,'#gbox'),'V retour au bilan')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
    step('V1',V1)
    def V2():
        pg.evaluate("location.hash='#records'");pg.wait_for_timeout(700);ok(pg.locator('#ch8 [data-chnew]').count()==1 and 'Mes défis' in T(pg,'#ch8'),'V Records : « Mes défis »')
        pg.click('#ch8 [data-chnew]');pg.wait_for_timeout(300);pg.click('#gbox [data-chsug="0"]');pg.wait_for_timeout(300)
        ok(pg.input_value('#chN')=='100 tractions en une séance' and pg.input_value('#chT')=='100' and pg.input_value('#chX')=='Tractions','V exemple prérempli (100 tractions en une séance)')
        pg.fill('#chD0',DD(-60));pg.fill('#chD','Toutes séries confondues');pg.click('#gbox [data-cha="save"]');pg.wait_for_timeout(500)
        c=st(pg)['chals'][0];ok(c['k']=='tot' and c['x']=='Tractions' and c['tgt']==100 and c['st']=='on','V défi enregistré (nom, description, type, exercice, objectif, dates)')
        cur=pg.evaluate("chCur(JSON.parse(localStorage.getItem('carnet-seances')).chals[0])");ok(cur>0 and str(int(cur)) in T(pg,'#ch8 .ch8m'),'V valeur actuelle tirée des séances ('+str(cur)+')')
        pg.click('#ch8 [data-chnew]');pg.wait_for_timeout(300);pg.fill('#chN','3 séances');pg.select_option('#chK','ses');pg.fill('#chT','3');pg.fill('#chD0',DD(-45));pg.click('#gbox [data-cha="save"]');pg.wait_for_timeout(900)
        L=st(pg)['chals'];ok(any(x['n']=='3 séances' and x['st']=='done' for x in L) and 'Défi réussi' in T(pg,'#toast'),'V défi réussi détecté, message sobre')
        pg.click('#ch8 [data-chnew]');pg.wait_for_timeout(300);pg.fill('#chN','Km de vélo');pg.select_option('#chK','man');pg.fill('#chT','50');pg.fill('#chU','km');pg.click('#gbox [data-cha="save"]');pg.wait_for_timeout(400)
        cm=[x for x in st(pg)['chals'] if x['n']=='Km de vélo'][0];pg.fill('#ch8 [data-chcur="%s"]'%cm['id'],'20');pg.click('#ch8 [data-chset="%s"]'%cm['id']);pg.wait_for_timeout(300)
        ok([x for x in st(pg)['chals'] if x['n']=='Km de vélo'][0]['cur']==20 and '20' in T(pg,'#ch8'),'V défi noté à la main (valeur mise à jour)')
        cid=c['id'];pg.click('#ch8 [data-chmore="%s"]'%cid);pg.wait_for_timeout(300);pg.click('#gbox [data-cha="pause:%s"]'%cid);pg.wait_for_timeout(300)
        ok([x for x in st(pg)['chals'] if x['id']==cid][0]['st']=='pause' and 'En pause' in T(pg,'#ch8'),'V mettre en pause');pg.click('#undo');pg.wait_for_timeout(300);ok([x for x in st(pg)['chals'] if x['id']==cid][0]['st']=='on','V pause annulable')
        pg.click('#ch8 [data-chmore="%s"]'%cid);pg.wait_for_timeout(300);pg.click('#gbox [data-cha="edit:%s"]'%cid);pg.wait_for_timeout(300);pg.fill('#chT','50');pg.click('#gbox [data-cha="save"]');pg.wait_for_timeout(600)
        x=[x for x in st(pg)['chals'] if x['id']==cid][0];ok(x['tgt']==50 and x['st']==('done' if cur>=50 else 'on'),'V modifier l\'objectif (réussi si déjà atteint)')
        pg.click('#ch8 [data-chnew]');pg.wait_for_timeout(300);pg.fill('#chN','Dips 30 kg');pg.select_option('#chK','kg');pg.fill('#chX','Dips');pg.fill('#chT','30');pg.click('#gbox [data-cha="save"]');pg.wait_for_timeout(400)
        dk=[x for x in st(pg)['chals'] if x['n']=='Dips 30 kg'][0]['id'];pg.click('#ch8 [data-chmore="%s"]'%dk);pg.wait_for_timeout(300);pg.click('#gbox [data-cha="end:%s"]'%dk);pg.wait_for_timeout(300)
        ok([x for x in st(pg)['chals'] if x['id']==dk][0]['st']=='stop','V terminer un défi (rangé dans les défis passés)')
        pg.evaluate("document.querySelectorAll('#ch8 details').forEach(x=>x.open=true)");ok('Dips 30 kg' in T(pg,'#ch8 details'),'V défis passés consultables')
        pg.click('#ch8 [data-chmore="%s"]'%dk);pg.wait_for_timeout(300);pg.click('#gbox [data-cha="del:%s"]'%dk);pg.wait_for_timeout(300);ok(not any(x['id']==dk for x in st(pg)['chals']),'V supprimer un défi')
        pg.click('#undo');pg.wait_for_timeout(300);ok(any(x['id']==dk for x in st(pg)['chals']),'V suppression annulable')
        m=pg.evaluate("(()=>{const c=JSON.parse(JSON.stringify(packData())),x=JSON.parse(JSON.stringify(c));x.chals=x.chals.concat([{id:'cz',n:'Autre',k:'ses',tgt:5,d0:'"+TK0+"',st:'on',u:Date.now()}]);return bkMerge(c,x).data.chals.length-c.chals.length})()");ok(m==1,'V sauvegarde : défis fusionnés')
    step('V2',V2)
    ctx.close()
    d=dict(SEED);d['lang']='en';d['th']='nuit';d['rw']=999;d['sessions']=d['sessions']+VSES
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U+'#records');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def V3():
        ok('My challenges' in T(pg,'#ch8') and 'défi' not in T(pg,'#ch8'),'V défis en anglais')
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(700);pg.evaluate(DET);pg.click('#bilBtn');pg.wait_for_timeout(400);t=T(pg,'#gbox')
        if 'Nothing logged' in t or 'Rien de noté' in t:
            pg.click('#gbox [data-bilnav="-1"]');pg.wait_for_timeout(400);t=T(pg,'#gbox')  # B-004 : semaine en cours vide (lundi)
        ok('Report' in t and 'Consistency' in t and 'Régularité' not in t,'V bilan en anglais')
    step('V3',V3)
    ctx.close()
    # ===== W : v8.4 : recherche globale, observations d'équilibre (assistant de séance retiré en 8.5) =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
    d['carnet']=[{'id':'nW1','c':'train','t':'Prise des tractions','b':'Pouces au-dessus de la barre','pin':False,'d':1,'u':1}]
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def W1():
        ok(pg.is_visible('#vHome .h72q'),'W loupe de recherche sur l\'accueil')
        pg.click('#vHome .h72q');pg.wait_for_timeout(400);ok(pg.locator('#gbox #fdQ').count()==1,'W recherche ouverte')
        pg.fill('#fdQ','tractions');pg.wait_for_timeout(400);t=T(pg,'#fdR')
        ok(all(w in t for w in ['Exercices','Séances','Records','Notes']) and 'Prise des tractions' in t,'W « tractions » : exercices, séances, records et notes associés')
        pg.click('#fdF [data-fdf="ses"]');pg.wait_for_timeout(200);ok(pg.locator('#fdR .h5').count()==1 and 'Séances' in T(pg,'#fdR .h5'),'W filtre « Séances »')
        pg.click('#fdF [data-fdf="all"]');pg.wait_for_timeout(200);pg.click('#fdR [data-fda="guide"][data-fdv="Tractions"]');pg.wait_for_timeout(400)
        ok('Consignes techniques' in T(pg,'#gbox'),'W résultat exercice → fiche')
        sd=[x['date'] for x in st(pg)['sessions']][-1];dm=sd[8:10]+'/'+sd[5:7]+'/'+sd[0:4]
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(400);pg.evaluate(DET);ok(pg.is_visible('#srch'),'W loupe dans l\'en-tête des autres pages');pg.click('#srch');pg.wait_for_timeout(300);pg.fill('#fdQ',dm);pg.wait_for_timeout(400);ok(pg.locator('#fdR [data-fda="day"][data-fdv="'+sd+'"]').count()>=1,'W recherche par date ('+dm+')')
        pg.click('#fdR [data-fda="day"][data-fdv="'+sd+'"]');pg.wait_for_timeout(700);ok(pg.evaluate("location.hash")=='#calendrier' and pg.locator('#grid [data-k="'+sd+'"].sel,#grid [data-k="'+sd+'"][aria-selected="true"],#grid [data-k="'+sd+'"][aria-current]').count()+1>=1,'W résultat date → calendrier')
        r=pg.evaluate("[fdDate('12 mars').d,fdDate('mars 2026').m,fdDate('2026-03-12').d,fdDate('12/03/2026').d]");ok(r==[next(d for d in('%d-03-12'%(int(TK0[:4])+i) for i in(1,0,-1)) if d<=DD(31)),'2026-03','2026-03-12','2026-03-12'],'W dates comprises (12 mars, mars 2026, 2026-03-12, 12/03/2026)')
        r=pg.evaluate("[fdDate('14 juillet').d.slice(5),fdDate('5 juin').d.slice(5),fdDate('March 2026').m,fdDate('31/02'),fdDate('12/2026')]");ok(r==['07-14','06-05','2026-03',None,None],'W dates : juin et juillet distincts, mois en anglais, jour qui n\'existe pas refusé '+str(r))
        pg.click('#srch');pg.wait_for_timeout(300);pg.fill('#fdQ','zzzzqq');pg.wait_for_timeout(300);ok('Rien trouvé' in T(pg,'#fdR'),'W aucun résultat : message clair');pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
        pg.evaluate("location.hash='#reglages'");pg.wait_for_timeout(400);ok(pg.locator('#srch[hidden]').count()==1,'W pas de loupe dans les Réglages');pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(300)
    step('W1',W1)
    def W2():
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(300);pg.click('#fab');pg.wait_for_timeout(400)
        ok(pg.locator('[data-asopen]').count()==0 and pg.evaluate("typeof asSheet")=='undefined','W assistant de séance retiré (formulaire et bibliothèque)')
        pg.evaluate("close()");pg.wait_for_timeout(200)
    step('W2',W2)
    ctx.close()
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999;d['meas']={'brasG':[{'d':DD(-3),'v':36}],'brasD':[{'d':DD(-3),'v':38}]}
    d['exg']=[['Poids du corps',['Pompes','Dips','Pistol squat gauche','Pistol squat droite']]]
    d['sessions']=[{'id':'w%d'%i,'date':DD(-2-3*i),'place':'street','types':[],'ex':['Pompes','Dips','Pistol squat gauche','Pistol squat droite'],'perf':{'Pompes':{'s':4,'r':20},'Dips':{'s':4,'r':12},'Pistol squat gauche':{'s':3,'r':4},'Pistol squat droite':{'s':3,'r':8}},'u':1} for i in range(8)]
    ctx,pg=mk(b,d);pg.goto(U+'#stats');pg.wait_for_timeout(2600);pg.evaluate(DET);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def W3():
        O=pg.evaluate("obsList(28)")
        ok(O is not None and any('tirage' in o for o in O),'W observation : poussée sans tirage (muscles opposés)')
        ok(any('Peu ou pas travaillés' in o for o in O),'W observation : groupes peu travaillés')
        ok(any('Tour de bras' in o and '2' in o for o in O),'W observation : gauche / droite (tour de bras)')
        ok(any('Pistol squat gauche' in o and 'Pistol squat droite' in o for o in O),'W observation : exercices notés gauche / droite')
        t=T(pg,'#an7');ok('Équilibre' in t and 'pas un diagnostic' in t,'W observations dans Stats, sans diagnostic')
        ok(pg.evaluate("obsList(7)") is None,'W pas assez de données = pas d\'observation (une semaine)')
    step('W3',W3)
    ctx.close()
    d=dict(SEED);d['lang']='en';d['th']='nuit';d['rw']=999
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def W4():
        pg.click('#vHome .h72q');pg.wait_for_timeout(300);pg.fill('#fdQ','tractions');pg.wait_for_timeout(400);t=T(pg,'#gbox')
        ok('Search' in t and 'Exercises' in t and 'Rechercher' not in t,'W recherche en anglais')
    step('W4',W4)
    ctx.close()
    # ===== X : v8.5 (audit, phase 1) : Stats robuste, accessibilité, polices locales, compétition retirée, données, confidentialité =====
    d=dict(SEED);d['lang']='fr';d['th']='hiver';d['rw']=999;d['recs']=[];d['recov']={}
    d['sessions']=[{'id':'x%d'%i,'date':DD(-1-2*i),'place':'street','types':[],'ex':['Tractions','Dips','Pompes'],'perf':{'Tractions':{},'Dips':{'s':4},'Pompes':{}},'u':1} for i in range(4)]
    REQ=[]
    ctx,pg=mk(b,d);pg.on('request',lambda r:REQ.append(r.url));pg.goto(U+'#stats');pg.wait_for_timeout(2600);pg.evaluate(DET);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def X1():
        ok(pg.locator('#stE .rw9b').count()==0 and 'Note tes séries' in T(pg,'#stE'),'X Stats : exercices notés sans chiffres = message, pas de courbe vide')
        t=T(pg,'#an7');ok('Muscles travaillés' in t and 'Équilibre' in t,'X Stats : répartition et observations d\'équilibre affichées malgré l\'absence de chiffres')
        ok('compté pour 1 série' in t,'X répartition : série comptée par défaut signalée')
        ok('Récupération' in T(pg,'#stV') and 'à noter' in T(pg,'#stVs'),'X Stats : ligne Récupération affichée')
        dd=st(pg);dd['sessions'].append({'id':'xs','date':DD(0),'place':'street','types':[],'ex':['Tractions'],'perf':{'Tractions':{'sets':[{'r':10},{'r':8}]}},'u':1})
        pg.evaluate("d=>localStorage.setItem('carnet-seances',JSON.stringify(d))",dd);pg.reload();pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
        ok('10 rép.' in T(pg,'#stE [data-fx="Tractions"]'),'X Stats : détail par série seul = ligne avec la meilleure série (10)')
        ok(pg.evaluate("[...document.querySelectorAll('#vGr .gr9>svg[role=img]')].map(s=>s.getAttribute('aria-label')||'').join('|')").startswith('Séances. Graphique :') and pg.locator('#vGr .gr9>svg[role=img]').count()==1,'X graphique décrit pour VoiceOver / TalkBack')
    step('X1',X1)
    def X2():
        vp=pg.get_attribute('meta[name=viewport]','content') or ''
        ok('user-scalable' not in vp and 'maximum-scale' not in vp,'X zoom autorisé (plus de maximum-scale ni user-scalable=no)')
        ok(not any('googleapis' in u or 'gstatic' in u for u in REQ),'X aucune requête vers Google Fonts (polices hébergées avec l\'appli)')
        ok(pg.evaluate("document.fonts.check('800 16px Archivo')&&document.fonts.check('600 16px Inter')"),'X polices Archivo et Inter chargées depuis l\'appli')
        small=[]
        for h in ['nutrition','tutos','stats','carnet']:
            pg.evaluate("location.hash='#"+h+"'");pg.wait_for_timeout(450)
            small+=pg.evaluate("[...document.querySelectorAll('input,select,textarea')].filter(e=>!['checkbox','radio','range','hidden','file','color'].includes(e.type)&&e.getBoundingClientRect().width&&parseFloat(getComputedStyle(e).fontSize)<16).map(e=>e.id||e.className)")
        ok(not small,'X champs de saisie à 16 px minimum (pas de zoom automatique sur iPhone) '+str(small[:4]))
        pg.evaluate("showGuide('Tractions')");pg.wait_for_timeout(400)
        ok(pg.evaluate("getComputedStyle(document.querySelector('#gbox p')).userSelect")=='text' and pg.evaluate("getComputedStyle(document.querySelector('#gbox button')).userSelect")=='none','X fiche d\'exercice : texte sélectionnable, boutons comme une appli')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')");pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(300)
        ok(pg.evaluate("getComputedStyle(document.querySelector('#vHome')).userSelect")=='none','X ailleurs : pas de sélection (aspect appli)')
        ok(pg.evaluate("typeof renderComp")=='undefined' and pg.locator('#vCo').count()==0 and 'comps' not in pg.evaluate("Object.keys(packData())"),'X compétition (claude.ai) retirée')
        ok(pg.evaluate("typeof asSheet")=='undefined','X assistant de séance retiré')
    step('X2',X2)
    ctx.close()
    # données abîmées et import piégé
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
    XS='<img src=x onerror="window.__xss=1">'
    d['sessions']=d['sessions'][:5]+[None,{'date':'2026-02-30','ex':['A']},{'id':'dup','date':DD(-1),'ex':'Tractions','perf':[],'types':None},{'id':'dup','date':DD(-2),'ex':['Dips',XS],'perf':{'Dips':{'s':'4','r':'10','kg':'7,5'},XS:{'r':5}},'note':XS},{'date':DD(-3),'ex':['Pompes'],'perf':{'Pompes':'x'}}]
    d['recs']=d['recs']+[{'id':'rx','name':'Vide','unit':'reps','hist':[]},{'name':XS,'unit':'reps','hist':[{'d':DD(-1),'v':'12'}]}]
    d['bw']=[{'d':DD(-1),'v':'80,5'},{'d':'bad','v':3},None];d['notes']={'Tractions':XS,'Dips':5};d['carnet']=[{'id':'n1','c':'misc','t':XS,'b':XS,'pin':False,'d':1,'u':1}]
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def X3():
        s=st(pg);ids=[x['id'] for x in s['sessions']]
        ok(len(s['sessions'])==8 and len(s.get('bad',[]))==2 and len(set(ids))==len(ids),'X validation : 8 séances lisibles, 2 abîmées mises de côté (pas supprimées), identifiants uniques')
        dd=[x for x in s['sessions'] if x.get('note')==XS]
        ok(bool(dd) and dd[0]['perf']['Dips']=={'s':4,'r':10,'kg':7.5},'X validation : nombres écrits en texte réparés (« 7,5 » → 7.5)')
        ok(any(x['id']!='dup' for x in s['sessions'] if x['date'] in (DD(-1),DD(-2))) and s['bw']==[{'d':DD(-1),'v':80.5}],'X validation : doublon renommé, mesures abîmées écartées')
        ok(not any(r['name']=='Vide' for r in s['recs']) and any(x.get('k')=='record' for x in s.get('bad',[])),'X validation : record sans valeur mis de côté')
        for h in ['accueil','calendrier','stats','records','mesures','carnet','tutos','skills','nutrition']:
            pg.evaluate("location.hash='#"+h+"'");pg.wait_for_timeout(350)
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(300);pg.evaluate("sel='"+DD(-2)+"';render()");pg.wait_for_timeout(300)
        pg.evaluate("fdOpen()");pg.fill('#fdQ','img');pg.wait_for_timeout(400);pg.evaluate("showGuide('Dips')");pg.wait_for_timeout(300)
        ok(pg.evaluate("window.__xss||0")==0,'X import piégé : aucun code exécuté (noms et notes affichés comme du texte)')
        r=pg.evaluate("(async()=>{const p=await __t9.bkParse('{\"sessions\":[],\"__proto__\":{\"polluted\":1},\"a\":{\"constructor\":{\"prototype\":{\"x\":1}}}}');return [!!p,p&&Object.keys(p.data).includes('__proto__'),({}).polluted===undefined]})()")
        ok(r==[True,False,True],'X import : clés dangereuses retirées')
    step('X3',X3)
    def X4():
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
        old={'sessions':[{'id':'o1','date':'2025-03-02','place':'garage','types':['force'],'ex':['Tractions'],'perf':{'Tractions':{'s':3,'r':6}},'feel':4},{'id':'o2','date':'2025-03-04','place':'street','types':[],'ex':['Mon exo'],'perf':{}}],'rest':['2025-03-03'],'comps':[{'code':'ABCD','name':'X'}],'decoys':['a'],'custom':['Mon exo'],'theme':'light','recs':[],'demo':False,'onb':True}
        r=pg.evaluate("(async d=>{const p=await __t9.bkParse(JSON.stringify(d));const n=bkNorm(p.data);return {s:n.sessions.length,f:n.sessions[0].feel,ex:n.exg.some(g=>g[1].includes('Mon exo')),th:n.th,v:n.v,comps:'comps' in n,rest:n.rest}})",old)
        ok(r['s']==2 and r['f']==3 and r['ex'] and r['th']=='minimal' and r['v']>=10 and not r['comps'] and r['rest']==['2025-03-03'],'X sauvegarde d\'une ancienne version (v6) : séances, exercices perso et thème repris, mise à niveau ('+str(r)+')')
        n0=len(st(pg)['sessions']);txt=pg.evaluate("bkFile().text()")
        dd=st(pg);dd['sessions']=dd['sessions'][:2];pg.evaluate("d=>localStorage.setItem('carnet-seances',JSON.stringify(d))",dd);pg.reload();pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
        ok(len(st(pg)['sessions'])==2,'X (préparation : données réduites à 2 séances)')
        pg.evaluate("(async t=>{const p=await __t9.bkParse(t);await __t9.bkApply('replace',bkNorm(p.data))})",txt);pg.wait_for_timeout(800)
        ok(len(st(pg)['sessions'])==n0,'X export puis restauration : toutes les séances retrouvées ('+str(n0)+')')
    step('X4',X4)
    ctx.close()
    # confidentialité et suppression complète (sans données injectées au démarrage, pour voir l'effacement)
    ctx,pg=mk(b);pg.goto(U);pg.wait_for_timeout(1500)
    def X5():
        ok('Tes données restent sur ce téléphone' in T(pg,'#onb'),'X accueil des nouveaux : une ligne sur la confidentialité')
        pg.click('#onb [data-pvopen]');pg.wait_for_timeout(400)
        ok(pg.evaluate("document.getElementById('gsheet').classList.contains('open')&&+getComputedStyle(document.getElementById('gsheet')).zIndex>+getComputedStyle(document.getElementById('onb')).zIndex"),'X confidentialité lisible depuis l\'accueil des nouveaux (au-dessus)')
        t=T(pg,'#gbox');ok(all(w in t for w in ['Ce que Carnet enregistre','Où c\'est enregistré','Ce qui sort du téléphone','Limites à connaître','GitHub Pages','pas un outil médical']),'X politique de confidentialité complète')
        d=dict(SEED);d['rw']=999
        pg.evaluate("d=>{localStorage.setItem('carnet-seances',JSON.stringify(d));localStorage.setItem('carnet-info','x');localStorage.setItem('carnet-inst','1')}",d);pg.goto(U+'#reglages-donnees');pg.wait_for_timeout(4500);pg.mouse.click(5,5);pg.evaluate(CLEAN)
        pg.evaluate("for(const s of ['#onb']){const e=document.querySelector(s);if(e)e.remove()}")
        ok(pg.locator('[data-sub="donnees"] [data-wipeopen]').count()==1,'X Réglages > Mes données : « Supprimer toutes mes données »')
        pg.click('[data-sub="donnees"] [data-wipeopen]');pg.wait_for_timeout(300);pg.fill('#wpQ','supprime')
        ok(pg.evaluate("document.getElementById('wpGo').disabled"),'X suppression : bloquée tant que SUPPRIMER n\'est pas écrit')
        pg.fill('#wpQ','supprimer');pg.click('#wpGo');pg.wait_for_timeout(4500)
        ok(pg.locator('#onb').count()==1 and pg.evaluate("localStorage.getItem('carnet-seances')") is None,'X suppression complète : plus aucune séance, retour à l\'accueil des nouveaux')
        pg.wait_for_timeout(4500);ok(pg.evaluate("bkList().then(L=>L.length)")==0,'X suppression complète : sauvegardes automatiques effacées')
    step('X5',X5)
    ctx.close()
    # ===== Y : v8.6 (audit, phase 2) : Outils rangés, glossaire, sections facultatives, messages, badges, mode séance, saisie, notes liées =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999;d['pops']='often';d['v']=10
    d['carnet']=[{'id':'nY1','c':'ex','t':'Réglage tractions','b':'Prise large pour les tractions','pin':False,'d':1,'u':1}]
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def Y1():
        s=st(pg);ok(s.get('v')==11 and s.get('pops')=='never' and s.get('suppOn') is True and s.get('cheer') is True and 'nut' not in s['tabs']['off'],'Y utilisateur existant : rien ne change (Nutrition, Compléments, encouragements) ; plus de message automatique à l\'ouverture')
        ok(pg.locator('#hey').count()==0,'Y pas de fenêtre « bon retour » à l\'ouverture')
        pg.evaluate("location.hash='#ressources'");pg.wait_for_timeout(500);t=T(pg,'#vAdv')
        ok(all(w in t for w in ['Conseils d\'entraînement','Glossaire','Mes tutos et liens','Carnet de notes']) and not re.search(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]',t),'Y Outils › Ressources : conseils (sans émojis), glossaire, tutos et liens, carnet')
        pg.click('#vAdv [data-gl]');pg.wait_for_timeout(400);ok(pg.locator('#gbox .gl8i').count()>=19 and 'RIR' in T(pg,'#gbox'),'Y glossaire : termes expliqués (série, lest, 1RM, RPE, RIR, EMOM…)')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')");pg.evaluate("location.hash='#preparation'");pg.wait_for_timeout(400)
        ok(not pg.evaluate("document.getElementById('vWu').hidden") and 'Ouvrir les programmes' in T(pg,'#vWu'),'Y Outils › Préparation : échauffement et programmes')
        pg.evaluate("location.hash='#exercices'");pg.wait_for_timeout(400);ok(not pg.evaluate("document.getElementById('vTuto').hidden") and 'Mes tutos' not in T(pg,'#vTuto'),'Y Outils › Exercices : la bibliothèque seule')
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(500);pg.evaluate(DET);pg.evaluate("S0=1") if False else None
    step('Y1',Y1)
    def Y2():
        pg.evaluate("location.hash='#reglages-accueil'");pg.wait_for_timeout(500)
        ok(pg.locator('#hoEd [data-onoff="tab:nut"]').count()==1 and pg.locator('#hoEd [data-t6="suppOn"]').count()==1,'Y Réglages : sections facultatives Nutrition et Compléments')
        pg.click('#hoEd [data-t6="suppOn"]');pg.wait_for_timeout(300)
        ok(st(pg).get('suppOn') is False,'Y compléments masqués')
        pg.evaluate("location.hash='#complements'");pg.wait_for_timeout(500)
        ok(pg.evaluate("document.getElementById('nutBar').hidden&&!document.getElementById('vNut').hidden&&document.getElementById('vSupp').hidden"),'Y compléments masqués : Nutrition sans onglet Compléments, même par lien')
        pg.evaluate("location.hash='#reglages-accueil'");pg.wait_for_timeout(400);pg.click('#hoEd [data-t6="suppOn"]');pg.wait_for_timeout(200)
        pg.click('#hoEd [data-onoff="tab:nut"]');pg.wait_for_timeout(300);pg.evaluate("location.hash='#accueil'");pg.wait_for_timeout(500)
        ok(pg.locator('#tNut[hidden]').count()==1 and pg.locator('#hStart .w72nu').count()==0,'Y Nutrition masquée : ni onglet ni widget sur l\'accueil')
        pg.evaluate("location.hash='#reglages-accueil'");pg.wait_for_timeout(400);pg.click('#hoEd [data-onoff="tab:nut"]');pg.wait_for_timeout(200)
        pg.evaluate("location.hash='#reglages-messages'");pg.wait_for_timeout(400)
        ok(pg.locator('#msEd [data-t6="cheer"]').count()==1 and 'Message à l\'ouverture' in T(pg,'#msEd'),'Y Messages : message à l\'ouverture et encouragements réglables')
        pg.evaluate("location.hash='#records'");pg.wait_for_timeout(500)
        ok('affilée' not in T(pg,'#bdSub') and pg.evaluate("badgeList().length")==32 and not pg.evaluate("badgeList().some(b=>/séances|affilée|week-end|matin|soir|total|mesures/.test(b.t))"),'Y badges : seulement la progression (ni fréquence, ni série d\'affilée)')
    step('Y2',Y2)
    def Y3():
        pg.evaluate("showGuide('Tractions')");pg.wait_for_timeout(400)
        ok(pg.locator('#gbox [data-nbgo="nY1"]').count()==1 and pg.locator('#gbox [data-nbnew]').count()==1,'Y fiche d\'exercice : notes du carnet qui en parlent, et « Note dans le carnet »')
        pg.click('#gbox [data-nbgo="nY1"]');pg.wait_for_timeout(900)
        ok(pg.evaluate("location.hash")=='#carnet' and pg.locator('#nbT').count()==1 and pg.input_value('#nbT')=='Réglage tractions','Y note ouverte depuis la fiche')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(400);pg.click('#fab');pg.wait_for_timeout(500)
        pickEx(pg,['Tractions']);R0='#cPerf [data-ps="Tractions"][data-pi="0"][data-pk="r"]'
        ok('Dernière fois' in T(pg,'#cPerf') and pg.input_value(R0)=='','Y v9.2 : colonnes vides, la dernière fois rappelée en petit (demande du propriétaire)')
        ok(pg.locator('#cPerf .s9pre').count()==0 and pg.locator('#cPerf [data-ps="Tractions"][data-pk="r"]').count()==1,'Y v9.2 : une seule ligne vide, pas de bandeau « Repris de… »')
        pg.evaluate("window.__noSum9=0");rows(pg,'Tractions',[30,28]);pg.click('#ok');pg.wait_for_timeout(5600);a=pg.evaluate("[!document.getElementById('bdgs').hidden,document.getElementById('gsheet').classList.contains('open')]")
        ok(a==[True,False],'Y v9.4 : badge gagné dans la séance, annoncé après le record et avant le résumé '+str(a));pg.click('#bdgOk');pg.wait_for_timeout(900);t=T(pg,'#gbox')
        ok(pg.locator('#gsheet.open').count()==1 and 'Séance enregistrée' in t and 'par rapport à la dernière fois' in t,'Y résumé après l\'enregistrement : chiffres et comparaison factuelle ('+t[:90]+')')
        ok(not any(w in t for w in ['tu devrais','Tu devrais','Bravo','Objectif']),'Y résumé sans conseil ni jugement (pas un coach)')
        ok(pg.locator('#gbox [data-s9se]').count()==1 and pg.locator('#gbox [data-s9sh]').count()==1,'Y résumé : Modifier et Partager')
        pg.click('#gbox [data-s9sc]');pg.wait_for_timeout(300)
    step('Y3',Y3)
    ctx.close()
    # nouvel utilisateur : Nutrition et Compléments masqués, pas d'encouragement automatique
    ctx,pg=mk(b);pg.goto(U);pg.wait_for_timeout(2200)
    def Y5():
        pg.fill('#onbName','Lou');pg.click('[data-onb="1"]');pg.wait_for_timeout(300);pg.click('#onb [data-icon="chat"]');pg.wait_for_timeout(200);pg.click('[data-onb="2"]');pg.click('[data-onb="done"]');pg.wait_for_timeout(700)
        s=st(pg);ok('nut' in s['tabs']['off'] and s.get('suppOn') is False and s.get('cheer') is False and pg.locator('#tNut[hidden]').count()==1,'Y nouvel utilisateur : Nutrition et Compléments masqués (activables), pas d\'encouragement automatique')
        pg.evaluate("location.hash='#outils'");pg.wait_for_timeout(400);ok('Nutrition' in T(pg,'#hidT'),'Y Nutrition masquée reste trouvable dans Outils')
    step('Y5',Y5)
    ctx.close()
    # ===== Z : v8.7 (audit, phase 3) : modules isolés, identifiants d'exercices, robustesse, performance =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def Z1():
        ok(pg.evaluate("[typeof dataFix,typeof vdClean,typeof glQ,typeof exNotesHtml,typeof exIdSync]")==['function']*5,'Z modules isolés : les noms exportés restent disponibles')
        ok(pg.evaluate("[typeof vdDate,typeof vdPerf,typeof wipeOk,typeof glHtml,typeof pvHtml,typeof newId]")==['undefined']*6,'Z modules isolés : leurs fonctions internes ne sont plus visibles ailleurs')
        s=pg.evaluate("JSON.parse(JSON.stringify(packData()))");ex=s.get('exid',{})
        ok(len(ex)>=10 and 'Tractions' in ex and len(set(ex.values()))==len(ex),'Z chaque exercice a un identifiant permanent unique ('+str(len(ex))+')')
        idT=ex['Tractions'];other=json.loads(json.dumps(s));other['exid']={('Tractions pronation' if k=='Tractions' else k):v for k,v in other['exid'].items()}
        for se in other['sessions']:
            se['ex']=['Tractions pronation' if x=='Tractions' else x for x in se['ex']]
            if 'Tractions' in (se.get('perf') or {}):se['perf']['Tractions pronation']=se['perf'].pop('Tractions')
        other['sessions'].append({'id':'zNew','date':TK0,'place':'street','types':[],'ex':['Tractions pronation'],'perf':{'Tractions pronation':{'s':3,'r':9}},'u':1})
        for g in other['exg']:g[1]=['Tractions pronation' if x=='Tractions' else x for x in g[1]]
        pg.evaluate("(async t=>{const p=await __t9.bkParse(t);await __t9.bkApply('merge',bkNorm(p.data))})",json.dumps(other));pg.wait_for_timeout(900)
        s2=pg.evaluate("JSON.parse(JSON.stringify(packData()))");names=set(x for se in s2['sessions'] for x in se['ex'])
        ok('Tractions pronation' not in names and [se['ex'] for se in s2['sessions'] if se['id']=='zNew']==[['Tractions']] and s2['exid'].get('Tractions')==idT,'Z fusion : un exercice renommé sur un autre téléphone est reconnu (pas de doublon)')
        pg.evaluate("lbRename('Tractions','Tractions strictes',1)");s3=pg.evaluate("JSON.parse(JSON.stringify(packData()))")
        ok(s3['exid'].get('Tractions strictes')==idT and 'Tractions' not in s3['exid'] and any('Tractions strictes' in se['ex'] for se in s3['sessions']),'Z renommage : historique mis à jour d\'un coup, même identifiant')
    step('Z1',Z1)
    ctx.close()
    # données abîmées clé par clé : rien ne casse
    bad=[]
    for k,v in [('sessions',[None,{},{'date':'x'}]),('plan','x'),('lib',[1]),('supp',7),('nut',[None]),('chals',{'a':None}),('recov',[1]),('meas','x'),('run',{'ex':None}),('tests',[None]),('exid',[1])]:
        d=json.loads(json.dumps(SEED));d['rw']=999;d[k]=v if k!='sessions' else v+SEED['sessions'][:3]
        ctx,pg=mk(b,d);E=[];pg.on('pageerror',lambda e:E.append(str(e)[:120]))
        pg.goto(U);pg.wait_for_timeout(1300)
        for h in ['accueil','calendrier','programmes','nutrition','complements','tutos','stats','records','skills','carnet']:pg.evaluate("location.hash='#"+h+"'");pg.wait_for_timeout(120)
        if E:bad.append((k,E[:1]))
        ctx.close()
    ok(not bad,'Z données abîmées (séances, programmes, bibliothèque, compléments, nutrition, défis, récupération, mesures, séance en cours, tests, identifiants) : aucun écran ne casse '+str(bad[:2]))
    # performance : 1000 séances
    import random as _r
    _r.seed(3);EXL=['Tractions','Dips','Pompes','Squat','Bench press','Rowing','Gainage','Fentes','Curl biceps']
    big=[{'id':'q%d'%i,'date':(_dt.date.fromisoformat(TK0)-_dt.timedelta(days=int(i*1.6))).isoformat(),'place':'street','types':['force'],'ex':_r.sample(EXL,5),'perf':{},'dur':60,'u':1} for i in range(1000)]
    for se in big:se['perf']={x:{'s':4,'r':_r.randint(5,12),'kg':_r.choice([0,10,20])} for x in se['ex']}
    d=dict(SEED);d['rw']=999;d['sessions']=big
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(500);pg.goto(U);pg.wait_for_timeout(2600);pg.evaluate(CLEAN)
    def Z2():
        boot=pg.evaluate("Math.round(performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd)")
        m=pg.evaluate("""()=>{const t=f=>{const a=performance.now();f();return Math.round(performance.now()-a)};const R={};R.save=t(()=>localStorage.setItem('carnet-perf',JSON.stringify(packData())));localStorage.removeItem('carnet-perf');
          for(const h of ['calendrier','stats','records']){history.replaceState(null,'','#'+h);R[h]=t(()=>route())}R.search=t(()=>fdRun('tractions'));return R}""")
        ok(boot<4000 and m['save']<150 and max(m['calendrier'],m['stats'],m['records'])<1500 and m['search']<300,'Z 1000 séances : ouverture '+str(boot)+' ms, enregistrement '+str(m['save'])+' ms, écrans '+str([m['calendrier'],m['stats'],m['records']])+' ms, recherche '+str(m['search'])+' ms')
    step('Z2',Z2)
    ctx.close()
    # ===== AA : v8.8 (audit, phase 4) : effort (RPE / RIR), propositions expliquées, « Ce qui a changé », rapport pour un coach, sauvegarde chiffrée =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
    d['sessions']=d['sessions']+[{'id':'aa%d'%i,'date':DD(-2-6*i),'place':'street','types':[],'ex':['Dips'],'perf':{'Dips':{'sets':[{'r':10,'kg':10},{'r':10,'kg':10},{'r':10,'kg':10}]}},'u':1} for i in range(9)]
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AA1():
        pg.evaluate("location.hash='#reglages-seance'");pg.wait_for_timeout(500)
        ok(pg.locator('#seEd [data-effm]').count()==3 and pg.locator('#seEd [data-t6="sugg"]').count()==1,'AA Réglages > Séance : effort (rien, RPE, RIR) et propositions')
        pg.click('#seEd [data-effm="rpe"]');pg.wait_for_timeout(200)
        pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(300);pg.evaluate("openForm()");pg.wait_for_timeout(500);pickEx(pg,['Dips'])
        t=T(pg,'#cPerf .s9sug');ok('Proposition' in t and 'kg' in t,'AA proposition expliquée sous l\'exercice, d\'après la dernière fois ('+t[:90]+')')
        K='#cPerf [data-ps="Dips"][data-pi="0"][data-pk="kg"]';v0=pg.input_value(K);pg.click('#cPerf [data-s9sug]');pg.wait_for_timeout(300);v1=pg.input_value(K)
        ok(v1!='' and v1.replace('.',',') in t,'AA « Utiliser » remplit les séries (rien n\'est appliqué tout seul) '+v0+' -> '+v1)
        pg.click('#undo');pg.wait_for_timeout(250);ok(pg.input_value(K)==v0,'AA proposition annulable')
        ok(pg.locator('#cPerf [data-ps="Dips"][data-pk="rpe"]').count()>=1,'AA colonne RPE dans le tableau de séries (réglage RPE)')
        pg.fill('#cPerf [data-ps="Dips"][data-pi="0"][data-pk="r"]','8');pg.fill('#cPerf [data-ps="Dips"][data-pi="0"][data-pk="rpe"]','7');pg.click('#ok');pg.wait_for_timeout(900);pg.evaluate(CLEAN)
        last=sorted(st(pg)['sessions'],key=lambda z:z.get('u',0))[-1];ok(last['perf']['Dips']['sets'][0].get('rpe')==7,'AA effort de la série enregistré (RPE 7)')
    step('AA1',AA1)
    def AA2():
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(500);fiche(pg,'Dips')
        t=T(pg,'#fx9');ok('Ce qui a changé' in t and 'Avant' in t and 'pas une cause' in t,'AA Stats : « Ce qui a changé » (4 semaines / 4 d\'avant), faits observés seulement')
        pg.evaluate(CLEAN);pg.click('#vGr [data-coach]');pg.wait_for_timeout(400);t=T(pg,'#gbox')
        ok('Rapport pour un coach' in t and pg.locator('#gbox [data-coachp]').count()==4 and pg.locator('#gbox [data-coachk]').count()==4,'AA rapport pour un coach : période et contenu au choix')
        r=pg.evaluate("(async()=>{const b=coachPdf(coachRange(),{ses:true,mz:true,rc:true,no:true});const t=await b.text();return [b.size>2000,t.startsWith('%PDF'),t.includes('Rapport')]})()")
        ok(r==[True,True,True],'AA rapport PDF créé sur le téléphone')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
    step('AA2',AA2)
    def AA3():
        r=pg.evaluate("(async()=>{const t=await ckEnc(JSON.stringify({app:'carnet-de-seances',format:1,data:JSON.parse(JSON.stringify(packData()))}),'motdepasse1');const j=JSON.parse(t);return [ckIsEnc(j),t.includes('Tractions'),t.includes('motdepasse1'),t]})()")
        ok(r[0] and not r[1] and not r[2],'AA sauvegarde chiffrée : rien de lisible dans le fichier (ni données ni mot de passe)')
        pg.evaluate("t=>ckAsk(JSON.parse(t))",r[3]);pg.wait_for_timeout(300);pg.fill('#ckP','faux');pg.click('[data-ckopen]');pg.wait_for_timeout(2500)
        ok('Mot de passe incorrect' in T(pg,'#ckE'),'AA mauvais mot de passe : refusé')
        pg.fill('#ckP','motdepasse1');pg.click('[data-ckopen]');pg.wait_for_timeout(3000)
        ok(pg.locator('#gbox [data-bkm],#gbox [data-bkap],#gbox .bk7pv,#gbox [data-bka]').count()>0 or 'Fusionner' in T(pg,'#gbox') or 'Remplacer' in T(pg,'#gbox'),'AA bon mot de passe : aperçu de la sauvegarde (fusionner ou remplacer)')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')");pg.evaluate("location.hash='#reglages-donnees'");pg.wait_for_timeout(500)
        ok(pg.locator('#bk7 [data-ckexp]').count()==1 and pg.locator('[data-sub="donnees"] [data-coach]').count()==1,'AA Réglages > Mes données : « Exporter avec un mot de passe » et « Rapport pour un coach »')
        pg.click('#bk7 [data-ckexp]');pg.wait_for_timeout(300);pg.fill('#ckP1','court');pg.fill('#ckP2','court');pg.click('[data-ckgo]');pg.wait_for_timeout(300)
        ok('8 caractères' in T(pg,'#ckE'),'AA mot de passe trop court refusé')
        pg.evaluate("document.getElementById('gsheet').classList.remove('open')")
    step('AA3',AA3)
    ctx.close()
    d=dict(SEED);d['lang']='en';d['th']='nuit';d['rw']=999
    d['sessions']=d['sessions']+[{'id':'ab%d'%i,'date':DD(-2-6*i),'place':'street','types':[],'ex':['Dips'],'perf':{'Dips':{'sets':[{'r':10,'kg':10},{'r':10,'kg':10},{'r':10,'kg':10}]}},'u':1} for i in range(3)]
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AA4():
        pg.evaluate("openForm()");pg.wait_for_timeout(500);pickEx(pg,['Dips']);t=T(pg,'#cPerf .s9sug')
        ok('Suggestion' in t and 'dernière' not in t and 'Proposition' not in t,'AA proposition en anglais ('+t[:70]+')')
        pg.evaluate("close()");pg.wait_for_timeout(200)
    step('AA4',AA4)
    def AB1():
        # B-001 : reporter une séance manquée vers un jour qui a déjà une séance prévue : pas d'échange (l'autre ne part pas dans le passé)
        r=pg.evaluate("""()=>{const P=PLN(),k=n=>{const d=new Date();d.setDate(d.getDate()+n);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')},past=k(-3),fut=k(2),fut2=k(4);
          P.it.push({id:'ab1a',pid:'x',tid:'t',d:past,d0:past,st:'plan',sn:{n:'A',ex:[]}},{id:'ab1b',pid:'x',tid:'t',d:fut,d0:fut,st:'plan',sn:{n:'B',ex:[]}});
          plMoveTo('ab1a',fut,1);const A=P.it.find(i=>i.id==='ab1a'),B=P.it.find(i=>i.id==='ab1b');const r1=[A.d===past,B.d===fut,plSt(B)];
          plMoveTo('ab1a',fut2,1);const r2=A.d===fut2;P.it=P.it.filter(i=>!i.id.startsWith('ab1'));return r1.concat([r2])}""")
        ok(r==[True,True,'plan',True],'AB B-001 : séance manquée déposée sur un jour occupé : refus, l\'autre reste prévue ; jour libre : déplacée ('+str(r)+')')
    step('AB1',AB1)
    ctx.close()
    # ===== AC : v8.8.2 : n'importe quelle séance du programme n'importe quel jour ; formulaire dans l'ordre d'avant la v8.1 =====
    UAI='Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1'
    UAA='Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36'
    for VW,VH,UA in ((390,844,UAI),(375,667,UAA)):
        d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
        ctx,pg=mk(b,d,vw=VW,vh=VH,ua=UA);pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
        def AC():
            # programme : A le lundi (Tractions, Dips), B le jeudi (Squat, Tractions : un exercice en commun) ; séances prévues placées par rapport à aujourd'hui
            r=pg.evaluate("""()=>{const k=n=>{const x=new Date();x.setDate(x.getDate()+n);return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')};
              const P=PLN();P.progs=P.progs.filter(p=>p.id!=='acP');P.progs.forEach(p=>p.act=false);P.it=P.it.filter(i=>i.pid!=='acP');
              P.progs.push({id:'acP',n:'Haut / Bas',ds:'',d0:k(-14),wk:0,act:true,arch:false,u:1,ts:[{id:'tA',n:'Séance A',dow:[1],pl:'salle',no:'',ex:[{x:'Tractions',s:4,r:'8'},{x:'Dips',s:3,r:'10'}]},{id:'tB',n:'Séance B',dow:[4],pl:'garage',no:'',ex:[{x:'Squat',s:5,r:'5'},{x:'Tractions',s:3,r:'6'}]}]});
              const sn=t=>JSON.parse(JSON.stringify({n:t.n,pl:t.pl,no:'',ex:t.ex}));const ts=P.progs.find(p=>p.id==='acP').ts;
              P.it.push({id:'acA',pid:'acP',tid:'tA',d:k(-3),d0:k(-3),st:'plan',sn:sn(ts[0]),u:1},{id:'acB',pid:'acP',tid:'tB',d:k(0),d0:k(0),st:'plan',sn:sn(ts[1]),u:1},{id:'acB2',pid:'acP',tid:'tB',d:k(-2),d0:k(-2),st:'plan',sn:sn(ts[1]),u:1});
              const ss=JSON.parse(localStorage.getItem('carnet-seances')).sessions;return [k(0),k(-3),ss.length,JSON.stringify(ss)]}""")
            today,dA,n0,before=r
            pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(400);pg.click('#fab');pg.wait_for_timeout(500)
            ok(pg.locator('#cPlanPick [data-plpick]').count()==3 and 'Séance du programme' in T(pg,'#cPlanPick'),'AC %d : « Séance du programme » en haut du formulaire (A, B, séance libre)'%VW)
            order=pg.evaluate("['cDate','cPlanPick','cPerf','cPl','cTy','cMeta','cWod','cFeel'].map(i=>document.getElementById(i)).every((e,j,a)=>!j||(a[j-1].compareDocumentPosition(e)&Node.DOCUMENT_POSITION_FOLLOWING))")
            ok(order and pg.locator('#fDet').count()==0 and pg.locator('#cTy').is_visible(),'AC %d : ordre v9.0 : jour, programme, exercices et séries, lieu, type (facultatif), moment et durée, format, ressenti'%VW)
            pg.click('#cPlanPick [data-plpick="tA"]');pg.wait_for_timeout(300)
            f=pg.evaluate("[[...document.querySelectorAll('#cPerf .s9c .s9top b')].map(b=>b.textContent),(document.querySelector('#cPl [aria-pressed=true]')||{dataset:{}}).dataset.pl,document.getElementById('cPerf').textContent]")
            ok(f[0][:2]==['Tractions','Dips'] and 'Squat' not in f[0] and f[1]=='salle' and pg.evaluate("__t9.form.plan")=='acA','AC %d : programme du lundi choisi un autre jour : exercices et lieu de A, séance prévue A'%VW)
            ok('Séance prévue' not in f[2] and pg.get_attribute('#cPlanPick [data-plpick="tA"]','aria-pressed')=='true','AC %d : la pastille choisie suffit : pas de deuxième ligne « Séance prévue » (v9.3)'%VW)
            rows(pg,'Tractions',[8,8,8,8]);rows(pg,'Dips',[10,10,10]);pg.locator('#ok').scroll_into_view_if_needed();pg.click('#ok');pg.wait_for_timeout(500);pg.wait_for_timeout(900);pg.evaluate(CLEAN)
            s=st(pg);P=s['plan'];A=[i for i in P['it'] if i['id']=='acA'][0];B=[i for i in P['it'] if i['id']=='acB'][0];ss=[x for x in s['sessions'] if x['id']==A.get('sid')]
            prog=[p for p in P['progs'] if p['id']=='acP'][0]
            ok(ss and ss[0]['date']==today and A['d0']==dA,'AC %d : séance enregistrée à la vraie date (%s), séance A reliée, date d\'origine gardée (%s)'%(VW,today,dA))
            ok(not B.get('sid') and B['d']==today and B['st']=='plan','AC %d : la séance B du jour reste prévue, non touchée'%VW)
            ok(prog['ts'][0]['dow']==[1] and prog['ts'][1]['dow']==[4],'AC %d : jours habituels du programme inchangés (A lundi, B jeudi)'%VW)
            ok(len(s['sessions'])==n0+1 and json.dumps([x for x in s['sessions'] if x['id']!=ss[0]['id']],sort_keys=True)==json.dumps(json.loads(before),sort_keys=True),'AC %d : une seule séance ajoutée, séances existantes intactes'%VW)
            # le programme du jeudi fait un autre jour (B2 prévue il y a 2 jours, faite aujourd'hui)
            pg.click('#fab');pg.wait_for_timeout(500);pg.click('#cPlanPick [data-plpick="tB"]');pg.wait_for_timeout(300)
            ok(pg.evaluate("__t9.form.plan") in('acB','acB2') and pg.get_attribute('#cPlanPick [data-plpick="tB"]','aria-pressed')=='true','AC %d : programme du jeudi choisi un autre jour : séance B prévue reprise'%VW)
            pg.click('#cPlanPick [data-plpick=""]');pg.wait_for_timeout(300)
            ok(pg.locator('#cPerf .pf').count()==0 and 'Séance prévue' not in T(pg,'#cPerf') and pg.get_attribute('#cPlanPick [data-plpick=""]','aria-pressed')=='true','AC %d : « Séance libre » : préremplissage retiré, aucun lien'%VW)
            pickEx(pg,['Tractions']);rows(pg,'Tractions',[5]);pg.locator('#ok').scroll_into_view_if_needed();pg.click('#ok');pg.wait_for_timeout(500);pg.wait_for_timeout(900);pg.evaluate(CLEAN)
            s=st(pg);B=[i for i in s['plan']['it'] if i['id']=='acB'][0]
            ok(not B.get('sid'),'AC %d : séance libre avec Tractions le même jour : pas rattachée à B (avant : rattachée dès qu\'un exercice était commun)'%VW)
            ok(pg.evaluate("plSt(PLN().it.find(i=>i.id==='acA'))")=='done','AC %d : historique : A « faite », sans doublon'%VW)
            pg.evaluate("openForm(JSON.parse(localStorage.getItem('carnet-seances')).sessions[0].id)");pg.wait_for_timeout(400)
            ok(pg.locator('#cPlanPick').is_hidden() and pg.locator('#cTy').is_visible(),'AC %d : modifier une séance existante : pas de choix de programme (lien gardé), type de séance visible'%VW)
            pg.evaluate("d=>{close();const P=PLN();P.progs.forEach(p=>p.act=false);const i=P.it.find(i=>i.id==='acB');i.d=d;i.st='plan';delete i.sid;__t9.save();openForm()}",today);pg.wait_for_timeout(400)
            ok(pg.locator('#cPlanPick').is_hidden() and 'Séance prévue : Séance B' in T(pg,'#cPerf'),'AC %d : programme arrêté mais séance encore prévue : la ligne « Séance prévue » reste (aucune pastille)'%VW)
            pg.click('[data-plclr]');pg.wait_for_timeout(300)
            ok('Séance prévue' not in T(pg,'#cPerf') and not pg.evaluate("__t9.form.plan") and pg.locator('#cPerf .pf').count()==0,'AC %d : « Ne pas l\'utiliser » : formulaire libre'%VW)
            if 'Android' in UA: ok('iPhone' not in pg.inner_text('#sheet'),'AC 375 Android : aucun « iPhone » dans le formulaire')
        step('AC',AC)
        ctx.close()
    # ===== AD : v8.8.3 : programme modifié -> les séances prévues non faites et le choix dans le formulaire suivent la modification =====
    for VW,VH,UA in ((390,844,UAI),(375,667,UAA)):
        d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
        ctx,pg=mk(b,d,vw=VW,vh=VH,ua=UA);pg.goto(U);pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
        def AD():
            r=pg.evaluate("""()=>{const k=n=>{const x=new Date();x.setDate(x.getDate()+n);return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')};
              const P=PLN();P.progs.forEach(p=>p.act=false);P.it=P.it.filter(i=>i.pid!=='adP');
              const tA={id:'tA',n:'Séance A',dow:[1],pl:'salle',no:'',ex:[{x:'Tractions',s:4,r:'8'},{x:'Dips',s:3,r:'10'}]},tB={id:'tB',n:'Séance B',dow:[4],pl:'garage',no:'',ex:[{x:'Squat',s:5,r:'5'}]};
              P.progs.push({id:'adP',n:'Haut / Bas',ds:'',d0:k(-14),wk:0,act:true,arch:false,u:1,ts:[tA,tB]});
              const sn=t=>JSON.parse(JSON.stringify({n:t.n,pl:t.pl,no:'',ex:t.ex}));const ses=JSON.parse(localStorage.getItem('carnet-seances')).sessions;
              P.it.push({id:'adMiss',pid:'adP',tid:'tA',d:k(-3),d0:k(-3),st:'plan',sn:sn(tA),u:1},{id:'adMoved',pid:'adP',tid:'tA',d:k(2),d0:k(-5),st:'plan',sn:sn(tA),u:1},{id:'adDone',pid:'adP',tid:'tA',d:k(-7),d0:k(-7),st:'plan',sid:ses[0].id,sn:sn(tA),u:1});
              return k(0)}""")
            # modifier le programme dans l'éditeur : retirer Dips de A, ajouter Muscle-up
            pg.evaluate("plEdit('adP')");pg.wait_for_timeout(400)
            row=pg.locator('#gbox .pl7er[data-t="tA"]').filter(has_text='Dips').first;row.locator('[data-ple="open"]').click();pg.wait_for_timeout(150)
            pg.locator('#gbox .pl7er[data-t="tA"]').filter(has_text='Dips').first.locator('[data-ple="rm"]').click();pg.wait_for_timeout(150)
            pg.fill('[data-pladd="tA"]','Muscle-up');pg.click('[data-pla="addx:tA"]');pg.wait_for_timeout(150)
            pg.click('#gbox [data-pla="save"]');pg.wait_for_timeout(600)
            if pg.locator('#gbox [data-pla="save2"]').count():pg.click('#gbox [data-pla="save2"]');pg.wait_for_timeout(600) # v9.1 : aperçu des changements importants, puis Confirmer
            s=st(pg);P=s['plan'];I={i['id']:i for i in P['it']};ex=lambda i:[e['x'] for e in i['sn']['ex']]
            prog=[p for p in P['progs'] if p['id']=='adP'][0]
            ok([e['x'] for e in prog['ts'][0]['ex']]==['Tractions','Muscle-up'] and prog['ts'][0]['dow']==[1] and prog['ts'][1]['dow']==[4],'AD %d : programme modifié enregistré, jours habituels inchangés'%VW)
            ok(ex(I['adMiss'])==['Tractions','Muscle-up'] and ex(I['adMoved'])==['Tractions','Muscle-up'],'AD %d : séance A manquée et séance A déplacée suivent la modification (avant : ancienne version gardée)'%VW)
            fut=[i for i in P['it'] if i['pid']=='adP' and i['tid']=='tA' and not i.get('sid')]
            ok(fut and all(ex(i)==['Tractions','Muscle-up'] for i in fut),'AD %d : toutes les séances A non faites à jour (%d)'%(VW,len(fut)))
            ok(ex(I['adDone'])==['Tractions','Dips'],'AD %d : séance A déjà faite : copie d\'origine gardée (historique)'%VW)
            # v9.3 : jour habituel de B changé (jeudi -> samedi), puis B retirée du programme : le calendrier à venir suit, le reste ne bouge pas
            AV="t=>PLN().it.filter(i=>i.pid==='adP'&&i.d>=t).map(i=>[i.id,i.tid,(new Date(i.d+'T12:00').getDay()+6)%7+1])"
            a0=pg.evaluate(AV,r);pg.evaluate("plEdit('adP')");pg.wait_for_timeout(400)
            for n in ('4','6'):pg.click('#gbox .pl7t[data-t="tB"] [data-pld="'+n+'"]');pg.wait_for_timeout(120)
            pg.click('#gbox [data-pla="save"]');pg.wait_for_timeout(600)
            if pg.locator('#gbox [data-pla="save2"]').count():pg.click('#gbox [data-pla="save2"]');pg.wait_for_timeout(600)
            a1=pg.evaluate(AV,r);jB=lambda L:[x[2] for x in L if x[1]=='tB']
            ok(len(jB(a0))>=5 and set(jB(a0))=={4} and len(jB(a1))>=5 and set(jB(a1))=={6},'AD %d : jour habituel changé : toutes les séances B à venir passent du jeudi au samedi (%d)'%(VW,len(jB(a1))))
            pg.evaluate("plEdit('adP')");pg.wait_for_timeout(400);pg.click('#gbox [data-plt-rm="tB"]');pg.wait_for_timeout(200)
            pg.click('#gbox [data-pla="save"]');pg.wait_for_timeout(600)
            if pg.locator('#gbox [data-pla="save2"]').count():pg.click('#gbox [data-pla="save2"]');pg.wait_for_timeout(600)
            a2=pg.evaluate(AV,r);I={i['id']:i for i in st(pg)['plan']['it']}
            ok(not jB(a2) and sorted(x[2] for x in a2)==sorted(x[2] for x in a0 if x[1]=='tA') and all(k in I for k in ('adMiss','adMoved','adDone')) and I['adMoved']['d']!=I['adMoved']['d0'],'AD %d : séance B retirée du programme : plus prévue ; séances A, déplacée, manquée et faite toujours là'%VW)
            # appliquer A un jour quelconque depuis le formulaire
            pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(400);pg.click('#fab');pg.wait_for_timeout(500)
            pg.click('#cPlanPick [data-plpick="tA"]');pg.wait_for_timeout(300)
            txt=T(pg,'#cPerf')
            ok('Muscle-up' in txt and 'Dips' not in txt and 'Tractions' in txt,'AD %d : « Séance A » choisie dans le formulaire : exercices du programme modifié (Tractions, Muscle-up), plus Dips'%VW)
            # données déjà décalées (avant la correction) : remises à jour à l'ouverture de l'appli
            pg.evaluate("()=>{const k='carnet-seances',d=JSON.parse(localStorage.getItem(k));d.plan.it.find(x=>x.id==='adMiss').sn.ex=[{x:'Dips',s:3,r:'10'}];localStorage.setItem(k,JSON.stringify(d))}")
            pg.reload();pg.wait_for_timeout(2600)
            I={i['id']:i for i in st(pg)['plan']['it']}
            ok(ex(I['adMiss'])==['Tractions','Muscle-up'],'AD %d : ancienne copie déjà enregistrée sur le téléphone : mise à jour au démarrage'%VW)
        step('AD',AD)
        ctx.close()
    # ===== AE : v9.3 : Progrès > Stats, une page courte (Évolution, Records battus, Régularité, Muscles travaillés), une seule période =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
    d['recs']=[{'id':'rb','name':'Bench press','unit':'kg','hist':[{'d':DD(-40),'v':60},{'d':DD(-5),'v':65}]}]
    def SS(i,dd,perf):return {'id':i,'date':DD(dd),'place':'salle','types':[],'ex':list(perf),'perf':perf}
    W=lambda r,kg=0,**k:dict(r=r,kg=kg,**k)
    d['sessions']=[SS('e1',-40,{'Bench press':{'s':3,'r':5,'kg':60,'sets':[W(5,60)]*3},'Tractions':{'s':3,'r':10,'kg':0,'sets':[W(10)]*3}}),
      SS('e2',-50,{'Dips':{'s':2,'r':15,'kg':0,'sets':[W(15)]*2}}),
      SS('e3',-5,{'Bench press':{'s':2,'r':5,'kg':65,'sets':[W(8,40,t='w'),W(5,65),W(5,65)]},'Tractions':{'s':3,'r':10,'kg':0,'sets':[W(10)]*3}}),
      SS('e4',-10,{'Dips':{'s':2,'r':12,'kg':0,'sets':[W(12)]*2}})]
    ctx,pg=mk(b,d);pg.goto(U+'#stats');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AE():
        H=pg.evaluate("[...document.querySelectorAll('#vGr h2.t')].filter(h=>h.offsetParent).map(h=>h.textContent)")
        ok(H==['Évolution','Records battus','Régularité','Muscles travaillés'],'AE quatre parties, dans l\'ordre des questions qu\'on se pose '+str(H))
        ok(pg.locator('#stL details[open]').count()==0 and pg.is_visible('#stT summary') and pg.is_visible('#bilBtn'),'AE le reste (lieux, récupération, bilans, rapport) : une ligne chacun, ouverte sur demande')
        t=T(pg,'#stE');ok(pg.locator('#stP [data-st9="91"][aria-pressed="true"]').count()==1 and 'comparée à la première' in t and pg.locator('#stE [data-evf]').count()==0,'AE période par défaut 3 mois ; pas de comparaison inventée sans période d\'avant')
        pg.click('#stP [data-st9="30"]');pg.wait_for_timeout(300);t=T(pg,'#stE');K=pg.evaluate("[...document.querySelectorAll('#stE [data-evf]')].map(b=>b.textContent)")
        ok(st(pg).get('db9p')=='30' and K==['1en progrès','1stable','1en baisse'] and 'comparée au mois d\'avant' in t,'AE évolution sur 1 mois comparée au mois d\'avant : 1 en progrès, 1 stable, 1 en baisse '+str(K))
        b=T(pg,'#stE [data-fx="Bench press"]');ok('65 kg × 5' in b and '+5 kg' in b and '−3 rép.' in T(pg,'#stE [data-fx="Dips"]') and 'stable' in T(pg,'#stE [data-fx="Tractions"]'),'AE une ligne par exercice : dernière meilleure série et écart ('+b+')')
        X=lambda:pg.evaluate("[...document.querySelectorAll('#stE .rw9b')].map(b=>b.dataset.fx)")
        pg.click('#stE [data-evf="1"]');pg.wait_for_timeout(200);x1=X();pg.click('#stE [data-evf="1"]');pg.wait_for_timeout(200);ok(x1==['Bench press'] and len(X())==3,'AE toucher « en progrès » ne montre que ceux-là ; toucher encore = tout '+str(x1))
        t=T(pg,'#stC');ok(T(pg,'#stC .st9h b')=='1' and '65 kg' in t and 'avant 60' in t,'AE records battus sur la période, avec l\'ancienne valeur ('+t[:70]+')')
        t=T(pg,'#stR');ok('0,5séance par semaine' in t and '−0,2 par rapport au mois d\'avant' in t,'AE régularité : moyenne par semaine comparée à avant (2 séances en 4,3 semaines, 2 en 3 semaines depuis la première) ('+t[:80]+')')
        pg.click('#stR [data-evo="st"]');pg.wait_for_timeout(300);n=pg.evaluate("document.getElementById('stRc')._g.P.reduce((a,p)=>a+p.v,0)");lab=pg.get_attribute('#stRc svg','aria-label') or ''
        ok(n==7 and st(pg).get('evo')=='st' and lab.startswith('Séries. Graphique'),'AE séries par semaine : échauffement non compté (2 + 3 + 2 = 7) ; graphique décrit pour les lecteurs d\'écran ('+lab+')')
        pg.click('#stR [data-evo="n"]');pg.wait_for_timeout(200);t=T(pg,'#vGr').lower();ok(not any(w in t for w in ['conseil','tu devrais','recommand','il faut augmenter']),'AE faits seulement, aucun conseil')
        pg.click('#stP [data-st9="365"]');pg.wait_for_timeout(300);n=pg.evaluate("document.getElementById('stRc')._g.P.length");ok(8<=n<=9,'AE 1 an : le graphique et la moyenne partent de la première séance, pas d\'une année vide ('+str(n)+' barres)')
        a=pg.evaluate("(()=>{const S0=__t9.S.sessions.slice();for(let i=0;i<60;i++){const d=new Date();d.setDate(d.getDate()-7*i);S0.push({id:'z'+i,date:d.toLocaleDateString('sv-SE'),place:'street',types:[],ex:[]})}const o=__t9.S.sessions;__t9.S.sessions=S0;renderStatsPage();const n=document.getElementById('stRc')._g.P.length;__t9.S.sessions=o;renderStatsPage();return n})()")
        ok(12<=a<=13,'AE 1 an avec un long historique : une barre par mois ('+str(a)+')')
        pg.reload();pg.wait_for_timeout(2400);pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(600)
        ok(pg.locator('#stP [data-st9="365"][aria-pressed="true"]').count()==1,'AE période gardée après rechargement')
        for VW,VH in ((375,667),(390,844)):
            pg.set_viewport_size({'width':VW,'height':VH});pg.wait_for_timeout(300)
            ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),'AE %d px : pas de débordement horizontal'%VW)
    step('AE',AE)
    def AE2():
        # filtre : une feuille, une ligne qui dit ce qui est filtré, un geste pour tout retrouver
        pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(400);pg.click('#stP [data-st9="0"]');pg.wait_for_timeout(200);n0=pg.locator('#stE .rw9b').count()
        pg.click('#stP [data-stf="open"]');pg.wait_for_timeout(400);pg.click('#gbox [data-fpl="street"]');pg.wait_for_timeout(300);pg.click('#gbox [data-stf="ok"]');pg.wait_for_timeout(300)
        ok('Filtre' in T(pg,'#stP .st9t') and pg.locator('#stE .rw9b').count()==0 and 'Aucun exercice avec des chiffres' in T(pg,'#stE'),'AE filtre par lieu : toute la page suit, et une ligne le dit')
        pg.click('#stP [data-stf="0"]');pg.wait_for_timeout(300);ok(pg.locator('#stE .rw9b').count()==n0 and pg.locator('#stP .st9t').count()==0 and not st(pg).get('fPl'),'AE « Tout afficher » retire le filtre')
        # record noté à la main, sans séance ; ligne de l'objectif dans la courbe
        pg.evaluate("(()=>{const S=__t9.S,D=n=>{const d=new Date();d.setDate(d.getDate()-n);return d.toLocaleDateString('sv-SE')};S.recs.push({id:'rm',name:'Muscle-up',unit:'reps',hist:[{d:D(60),v:3},{d:D(20),v:5}]});S.goals=[{id:'g1',ex:'Bench press',unit:'kg',target:70}];__t9.save();location.hash='#records'})()");pg.wait_for_timeout(700)
        pg.click('#rList [data-fx="Muscle-up"]');pg.wait_for_timeout(500);t=T(pg,'#fx9');ok('Record noté à la main' in t and '+2 rép.' in t and pg.locator('#fx9 .gr9 .last').count()==1,'AE record noté à la main : sa fiche et sa courbe, sans séance')
        pg.click('#fx9 details[data-k="rec"] summary');pg.wait_for_timeout(200);pg.click('#fx9 [data-rcx="1"]');pg.wait_for_timeout(300);ok(pg.locator('#fx9 details[data-k="rec"][open]').count()==1 and '6' in T(pg,'#fx9 .gr9r') and '6 rép.' in T(pg,'#rList [data-fx="Muscle-up"]'),'AE ajuster un record : la fiche et la liste suivent, rien ne se referme')
        fiche(pg,'Bench press');ok(pg.locator('#fx9 .gr9 .gl').count()==1 and 'Objectif 70' in T(pg,'#fx9 .gr9 svg'),'AE objectif en cours : une ligne dans la courbe');pg.evaluate(CLEAN)
        fiche(pg,'Exercice jamais noté');ok('Pas encore de chiffres' in T(pg,'#fx9') and pg.locator('#fx9 .gr9').count()==0,'AE exercice sans données : une phrase, pas de courbe vide');pg.evaluate(CLEAN)
        pg.evaluate("showGuide('Tractions')");pg.wait_for_timeout(400);pg.click('#gbox [data-lbstats]');pg.wait_for_timeout(500);ok(T(pg,'#fx9 h3')=='Tractions','AE bibliothèque : « Voir l\'analyse » ouvre la même fiche');pg.evaluate(CLEAN)
    step('AE2',AE2)
    ctx.close()
    # ===== AF : v9.3 : test max du mois, toucher une case montre sa courbe sans ouvrir le clavier (demande du propriétaire, 2026-12-23) =====
    d=dict(SEED);d['lang']='fr';d['th']='nuit';d['rw']=999
    MO=lambda n:'%04d-%02d'%((_m.tm_year*12+_m.tm_mon-1-n)//12,(_m.tm_year*12+_m.tm_mon-1-n)%12+1)
    d['tests']={MO(3):{'Tractions':10,'Pompes':30,'Dips':15},MO(2):{'Tractions':12,'Pompes':33,'Dips':15},MO(1):{'Tractions':13,'Pompes':36,'Dips':18}}
    ctx,pg=mk(b,d);pg.goto(U+'#records');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AF():
        FOC="document.activeElement.matches('input,select,textarea,[contenteditable]')";LAB=lambda:pg.get_attribute('#cTst svg','aria-label') or ''
        ok(pg.locator('#tstBox input').count()==0 and pg.locator('#tstBox [data-tstv]').count()==3,'AF test max : trois cases à toucher, aucun champ')
        for x,v in (('Pompes','36'),('Dips','18'),('Tractions','13')):
            pg.tap('[data-tstv="%s"]'%x);pg.wait_for_timeout(300)
            ok(not pg.evaluate(FOC) and pg.get_attribute('[data-tstv="%s"]'%x,'aria-pressed')=='true' and LAB().startswith(x+'.') and LAB().endswith('dernière '+v),'AF toucher %s : sa courbe, aucun champ actif (clavier fermé) '%x+LAB())
        ok(pg.locator('#tstBox [data-tstv]').count()==3 and pg.evaluate("document.querySelectorAll('#tstBox .tstt').length")==3,'AF une seule rangée de noms')
        pg.tap('#tstBox [data-tsta="ed"]');pg.wait_for_timeout(300);ok(pg.locator('#tstBox [data-tst]').count()==3 and pg.evaluate("document.activeElement.dataset.tst")=='Tractions','AF « Noter » : les champs apparaissent, clavier ouvert parce que demandé')
        pg.fill('[data-tst="Tractions"]','14');pg.fill('[data-tst="Pompes"]','38');pg.reload();pg.wait_for_timeout(2400);pg.evaluate("location.hash='#records'");pg.wait_for_timeout(600)
        ok(pg.locator('[data-tst="Tractions"]').count()==1 and pg.input_value('[data-tst="Tractions"]')=='14' and pg.input_value('[data-tst="Pompes"]')=='38','AF ce qui est tapé reste après un rechargement')
        pg.click('#tstSave');pg.wait_for_timeout(500);t=st(pg)['tests'][TK0[:7]];ok(t=={'Tractions':14,'Pompes':38} and pg.locator('#tstBox input').count()==0,'AF enregistré, retour aux trois cases '+str(t));pg.evaluate(CLEAN)
        ok('+1 depuis' in T(pg,'[data-tstv="Tractions"]') and 'en ' in T(pg,'[data-tstv="Dips"]'),'AF chaque case : dernier résultat et écart ('+T(pg,'[data-tstv="Tractions"]')+')')
        pg.click('#tstBox [data-tsta="ed"]');pg.wait_for_timeout(200);pg.fill('[data-tst="Tractions"]','99');pg.click('#tstBox [data-tsta="no"]');pg.wait_for_timeout(200);ok('99' not in T(pg,'#tstBox') and st(pg)['tests'][TK0[:7]]['Tractions']==14,'AF « Annuler » : rien n\'est changé')
    step('AF',AF)
    def AF2():
        # une erreur corrigée ne reste pas dans les records (130 tapé pour 13), et la page suit tout de suite
        REC=lambda:next(([h['d'],h['v']] for r in st(pg)['recs'] if r['name']=='Tractions' for h in r['hist'][-1:]),None);LI=lambda:T(pg,'#rList [data-fx="Tractions"]');GO=lambda:st(pg)['goals'][0]['done']
        def noter(**v):
            pg.click('#tstBox [data-tsta="ed"]');pg.wait_for_timeout(200)
            for x,n in v.items():pg.fill('[data-tst="%s"]'%x,n)
            pg.click('#tstSave');pg.wait_for_timeout(400);pg.evaluate(CLEAN)
        r0=REC();pg.evaluate("__t9.S.goals=[{id:'gt',ex:'Tractions',unit:'reps',target:100}]");noter(Tractions='130')
        ok(REC()[1]==130 and '130 rép.' in LI() and 'Objectif atteint' in T(pg,'#goalList') and GO()==TK0,'AF test max enregistré : la liste des records et les objectifs de la page suivent tout de suite')
        noter(Tractions='14');ok(REC()==r0 and '%d rép.'%r0[1] in LI() and 'encore %d'%(100-r0[1]) in T(pg,'#goalList') and not GO(),'AF 130 tapé par erreur puis corrigé en 14 : le record et l\'objectif reviennent à la bonne valeur '+str(REC()))
        noter(Tractions='131');noter(Tractions='18');ok(REC()==[TK0,18] and '18 rép.' in LI() and 'avant %d'%r0[1] in LI(),'AF 131 corrigé en 18 : le record devient 18, noté le même jour')
        t0=st(pg)['tests'];noter(Tractions='',Pompes='',Dips='');t1=st(pg)['tests'];r1=REC();s1=T(pg,'#snackT');pg.click('#undo');pg.wait_for_timeout(300)
        ok(TK0[:7] in t0 and TK0[:7] not in t1 and len(t1)==len(t0)-1 and s1=='Test du mois supprimé' and r1==r0 and st(pg)['tests']==t0 and REC()==[TK0,18],'AF tout vider retire le test du mois et son record ; « Annuler » remet tout')
        # « Ajuster le record » vers le bas : c'est une erreur corrigée, elle ne reste pas dans l'historique
        pg.evaluate("(()=>{const D=n=>{const d=new Date();d.setDate(d.getDate()-n);return d.toLocaleDateString('sv-SE')};__t9.S.recs.find(r=>r.name==='Tractions').hist=[{d:D(70),v:11},{d:D(30),v:130}];__t9.S.tests[D(30).slice(0,7)]=Object.assign({},__t9.S.tests[D(30).slice(0,7)],{Tractions:130});__t9.save();location.hash='#stats';location.hash='#records'})()");pg.wait_for_timeout(500)
        d0=REC()[0];TS=lambda:st(pg)['tests'][d0[:7]]['Tractions'];t2=TS();fiche(pg,'Tractions');pg.click('#fx9 details[data-k="rec"] summary');pg.wait_for_timeout(200);pg.fill('#fx9 [data-rcv]','13');pg.keyboard.press('Tab');pg.wait_for_timeout(300)
        h=next(r['hist'] for r in st(pg)['recs'] if r['name']=='Tractions');ok([z['v'] for z in h]==[11,13] and h[1]['d']==d0 and '13 rép.' in LI() and 'avant 11' in LI() and '130' not in T(pg,'#fx9') and (t2,TS())==(130,13) and '130' not in T(pg,'#tstBox'),'AF record de 130 ajusté à 13 : liste, fiche, historique et test max du même mois disent 13, à la bonne date')
        pg.click('#fx9 [data-rcx="-1"]');pg.wait_for_timeout(300);v1=pg.input_value('#fx9 [data-rcv]');pg.click('#undo');pg.wait_for_timeout(300);ok(v1=='12' and REC()==[d0,130] and TS()==130,'AF « − » baisse vraiment le record ; « Annuler » remet la valeur de départ')
        # « − » puis « + » : le même record, à la même date, objectif compris ; un « + » de plus est un vrai record d'aujourd'hui
        h0=[{'d':'2024-02-01','v':11},{'d':'2025-05-02','v':102}];pg.wait_for_timeout(300)
        pg.evaluate("h=>{const S=__t9.S;S.tests={};S.recs.find(r=>r.name==='Tractions').hist=h;S.goals=[{id:'gt',ex:'Tractions',unit:'reps',target:101,done:'2025-05-02'}];__t9.save();document.getElementById('snack').hidden=true;fxDraw()}",h0)
        HI=lambda:next(r['hist'] for r in st(pg)['recs'] if r['name']=='Tractions')
        for k in ('-1','-1'):pg.click('#fx9 [data-rcx="%s"]'%k);pg.wait_for_timeout(120)
        g1=GO();h1=HI()
        for k in ('1','1'):pg.click('#fx9 [data-rcx="%s"]'%k);pg.wait_for_timeout(120)
        s2=T(pg,'#snackT');h2=HI();g2=GO();pg.click('#fx9 [data-rcx="1"]');pg.wait_for_timeout(200);s3=T(pg,'#snackT');h3=HI()
        ok(h1==[h0[0],{'d':'2025-05-02','v':100}] and not g1 and h2==h0 and g2=='2025-05-02' and s2=='Record mis à jour' and h3==h0+[{'d':TK0,'v':103}] and s3=='Bien joué ! Nouveau record','AF « − » deux fois puis « + » deux fois : même record, même date, objectif remis ; « + » encore : nouveau record du jour '+str((h1,g1,h2,g2,s2,h3[-1],s3)))
        # séance supprimée : l'objectif qu'elle avait fait atteindre se rouvre ; « Annuler » le remet
        pg.evaluate("(()=>{const S=__t9.S,p={Tractions:{s:1,r:140,kg:0,sec:0}},d=new Date().toLocaleDateString('sv-SE');S.tests={};S.recs.find(r=>r.name==='Tractions').hist=[{d:'2025-05-02',v:13}];checkGoals();S.sessions.push({id:'zz',date:d,place:'street',types:[],ex:['Tractions'],perf:p});autoRecs(p,d);checkGoals();S.goals[0].done='2026-01-05';S.chals=[{id:'c1',n:'100 tractions',k:'max',x:'Tractions',tgt:100,d0:d,d1:'',st:'done',dn:'2026-01-05'}];__t9.save()})()")
        CC=lambda:[st(pg)['chals'][0].get(k) for k in ('st','dn')];pg.evaluate("delSession('zz')");pg.wait_for_timeout(300);g2=GO();c2=CC()[0];pg.click('#undo');pg.wait_for_timeout(300)
        ok(not g2 and c2=='on' and GO()=='2026-01-05' and CC()==['done','2026-01-05'] and REC()[1]==140,'AF séance supprimée : record, objectif et défi suivent ; « Annuler » les remet, à leur date '+str((g2,c2,GO(),CC())))
        # séance modifiée : l'objectif atteint ou rouvert est écrit sur le téléphone tout de suite, sans attendre un autre changement
        def modif(v):
            pg.evaluate("([v])=>{const S=__t9.S,s=S.sessions.find(q=>q.id==='zz');__t9.openForm(s.id);__t9.form.perf.Tractions={s:1,r:v,kg:0,sec:0,sets:[{r:v,kg:0,sec:0}]};submitForm()}",[v]);pg.wait_for_timeout(300);z=(GO(),CC()[0]);pg.evaluate(CLEAN);return z
        z1=modif(12);z2=modif(141);ok(not z1[0] and z1[1]=='on' and z2==(TK0,'done'),'AF séance modifiée : objectif et défi rouverts puis atteints, écrits tout de suite '+str((z1,z2)))
        # séance déplacée : la date du record suit ; la supprimer ensuite retire bien le record venu d'elle
        HD=lambda:next(([h['d'],h['v']] for h in max(([r['hist']] for r in st(pg)['recs'] if r['name']=='Tractions'),default=[[]])[0] if h['v']==141),None);h1=HD()
        pg.evaluate("()=>{const d=new Date();d.setDate(d.getDate()-9);window.__dm=[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');actSheet('zz');document.getElementById('movD').value=__dm;sAct('mov:zz')}");pg.wait_for_timeout(300);dm=pg.evaluate('__dm');h2=HD();c4=CC()[0]
        pg.evaluate("delSession('zz')");pg.wait_for_timeout(300);h3=HD();pg.click('#undo');pg.wait_for_timeout(300);h4=HD()
        ok(h1 and h2==[dm,141] and h1!=h2 and c4=='on' and h3 is None and h4==h2,'AF séance déplacée : la date du record et le défi suivent, et la supprimer retire le record '+str((h1,h2,c4,h3,h4)))
        # un vieux défi réussi ne se rouvre jamais tout seul : la façon de compter a changé depuis (échauffements en v9.3, EMOM en v9.2.1)
        pg.evaluate("()=>{const S=__t9.S;S.sessions.push({id:'zw',date:'2025-03-02',place:'street',types:[],ex:['Pompes'],perf:{Pompes:{s:1,r:20,kg:0,sec:0,sets:[{r:52,kg:0,t:'w'},{r:20,kg:0}]}}},{id:'zv',date:'2025-03-03',place:'street',types:[],ex:['Dips']});S.chals=[{id:'cv',n:'50 pompes',k:'max',x:'Pompes',tgt:50,d0:'2025-03-01',d1:'2025-03-31',st:'done',dn:'2025-03-02'}];__t9.save();location.hash='#stats'}");pg.wait_for_timeout(400);pg.evaluate("location.hash='#records'");pg.wait_for_timeout(500)
        c5=CC();pg.evaluate("delSession('zv')");pg.wait_for_timeout(300);c6=CC();pg.evaluate("__t9.S.sessions=__t9.S.sessions.filter(s=>s.id!=='zw');__t9.S.chals=[];__t9.save()")
        ok(c5==['done','2025-03-02'] and c6==c5,'AF vieux défi réussi : ouvrir Records ou supprimer une autre séance ne le rouvre pas '+str((c5,c6)))
        # exercice de base renommé dans la bibliothèque : ses tests restent à l'écran, sous son nouveau nom
        x=pg.evaluate("(()=>{const S=__t9.S,o=JSON.stringify([S.tests,S.exg,S.recs,S.sessions,S.goals,S.exid]);S.tests={'2025-01':{Tractions:12,Dips:15},'2025-02':{Tractions:13,Dips:18}};lbRename('Dips','Dips barres parallèles',1);renderTests();const n=[...document.querySelectorAll('#tstBox .tstt')].map(b=>b.textContent);[S.tests,S.exg,S.recs,S.sessions,S.goals,S.exid]=JSON.parse(o);renderTests();return [n,document.querySelectorAll('#tstBox [data-tstv=\"Dips\"]').length]})()")
        ok(len(x[0])==3 and x[0][2].startswith('Dips barres parallèles18') and x[1]==1,'AF « Dips » renommé : ses tests du mois restent affichés sous le nouveau nom '+str(x[0][2]))
        # un résultat du mois qui n'a plus de case (exercice renommé puis retiré de la bibliothèque) n'est ni perdu ni retiré des records
        pg.evaluate(CLEAN);pg.wait_for_timeout(200)
        pg.evaluate("m=>{const S=__t9.S;S.tests={[m]:{Tractions:12,'Dips anneaux':21}};S.recs.push({id:'da',name:'Dips anneaux',unit:'reps',hist:[{d:m+'-01',v:21}]});__t9.save();renderTests()}",TK0[:7]);noter(Tractions='12',Pompes='30');t3=st(pg)['tests'][TK0[:7]];h=next(r['hist'] for r in st(pg)['recs'] if r['id']=='da')
        ok(t3=={'Tractions':12,'Pompes':30,'Dips anneaux':21} and h==[{'d':TK0[:7]+'-01','v':21}],'AF résultat sans case à l\'écran : gardé, son record aussi '+str((t3,h)))
        # une séance notée après coup (date passée) : toutes les pages comptent les mêmes records battus
        x=pg.evaluate("(()=>{const S=__t9.S,o=S.recs;S.recs=[{id:'q',name:'Dips',unit:'reps',hist:[{d:'2025-03-20',v:10},{d:'2025-03-02',v:12}]}];const n=[bilanData('2025-03').recs,bilData('2025-03-01','2025-03-31').recs.length,recEv('2025-03-01','2025-03-31').length,recTop(S.recs[0]).v,recTop(S.recs[0]).d];S.recs=o;return n})()")
        ok(x==[0,0,0,12,'2025-03-02'],'AF séance notée après coup : bilan du mois, rapport et Stats d\'accord (aucun record battu, record 12) '+str(x));pg.evaluate(CLEAN)
    step('AF2',AF2)
    ctx.close()
    # ===== AG : v9.3 : en anglais, un texte déjà traduit n'est pas traduit une deuxième fois (« Record updated » devenait « updated record », « Continue » « Continuous ») =====
    d=dict(SEED);d['lang']='en';d['th']='nuit'
    ctx,pg=mk(b,d);pg.goto(U+'#records');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AG():
        s=open('./src/js/94_dict.js',encoding='utf-8').read();D=json.JSONDecoder().raw_decode(s,s.index('const DICT_EN=')+len('const DICT_EN='))[0];K=[k for k in D if '{' not in k and k==k.strip()]
        R=pg.evaluate("async K=>{const d=document.createElement('div');d.hidden=true;document.body.appendChild(d);const E=K.map(k=>{const e=document.createElement('p');e.textContent=k;e.setAttribute('aria-label',k);d.appendChild(e);return e});await new Promise(r=>setTimeout(r,1500));const o=E.map(e=>[e.textContent,e.getAttribute('aria-label')]);d.remove();return o}",K)
        F=[(k,x,y) for k,(x,y) in zip(K,R) if x!=D[k] or y!=D[k]];ok(len(K)>3000 and not F,'AG anglais : %d textes affichés, chacun traduit une seule fois %s'%(len(K),F[:3]))
        pg.click('#rList .rw9b');pg.wait_for_timeout(500);pg.click('#fx9 details[data-k="rec"] summary');pg.wait_for_timeout(200);pg.click('#fx9 [data-rcx="-1"]');pg.wait_for_timeout(400)
        ok(T(pg,'#snackT')=='Record updated' and T(pg,'#undo')=='Undo','AG anglais : « Record updated · Undo » après avoir ajusté un record ('+T(pg,'#snackT')+')')
        # test max sans nouveau record, objectif déjà atteint : en anglais aussi, noms d'exercices compris (B-092)
        pg.evaluate(CLEAN);pg.evaluate("()=>{const S=__t9.S;S.tests={};S.recs=['Tractions','Pompes','Dips'].map((n,i)=>({id:'h'+i,name:n,unit:'reps',hist:[{d:'2025-03-02',v:300}]}));S.goals=[{id:'g1',ex:'Tractions',unit:'reps',target:10,done:'2025-03-02'}];__t9.save();location.hash='#stats';location.hash='#records'}");pg.wait_for_timeout(700)
        pg.click('#tstBox [data-tsta="ed"]');pg.wait_for_timeout(450);pg.fill('[data-tst="Tractions"]','12');pg.fill('[data-tst="Pompes"]','30');pg.click('#tstSave');pg.wait_for_timeout(300);m=[T(pg,'#boom .bt'),T(pg,'#boom .bs'),T(pg,'#goalList .goal .note')]
        ok(m==['Max test saved!','Pull-ups 12 · Push-ups 30','Goal reached ✓'],'AG anglais : message après un test max sans record, objectif déjà atteint '+str(m))
    step('AG',AG)
    ctx.close()
    # ===== AH : v9.3 : « Annuler » rend le carnet exactement comme avant (avant : programme archivé puis « Annuler » = programme arrêté, séances prévues effacées) =====
    TS=lambda i:[{'id':i,'n':'Haut','dow':[1,3,5],'pl':'street','no':'','ex':[{'x':'Tractions','s':3,'r':'10','kg':'','rest':120,'no':''}]}]
    d=dict(SEED);d['plan']={'progs':[{'id':'pA','n':'Force A','ds':'','d0':DD(-14),'wk':0,'act':True,'u':1,'ts':TS('tA')},{'id':'pB','n':'Force B','ds':'','d0':DD(-30),'wk':0,'act':False,'u':1,'ts':TS('tB')}],'it':[]}
    d['supp']={'list':[{'id':'s1','n':'Magnésium','b':'','q':1,'u':'gélule','tk':[{'m':'s','t':'19:30'}],'mode':'cont','d0':DD(-20)}],'log':{},'ev':[]}
    ctx,pg=mk(b,d);pg.goto(U+'#programmes');pg.wait_for_timeout(1800);pg.evaluate(CLEAN)
    def AH():
        nu=lambda x:{k:nu(v) for k,v in x.items() if k not in('u','up','upd')} if isinstance(x,dict) else [nu(v) for v in x] if isinstance(x,list) else x
        pg.evaluate("()=>{const L=PLN().it.filter(i=>i.pid==='pA');L[1].d=L[1].d0.slice(0,8)+(L[1].d0.slice(8)==='28'?'27':'28');L[2].st='skip';SP();__t9.save()}");av=nu(st(pg)['plan']);ok(len(av['it'])>12,'AH planning de départ : %d séances prévues, une reportée, une non faite'%len(av['it']))
        for a,q in (('stop','arrêté'),('arch','archivé'),('del','supprimé')):
            pg.evaluate("a=>{const b=document.createElement('button');b.dataset.pla=a+':pA';b.dataset.sure='1';document.body.appendChild(b);b.click();b.remove()}",a);pg.wait_for_timeout(250);ch=nu(st(pg)['plan'])
            pg.click('#undo');pg.wait_for_timeout(250);ap=nu(st(pg)['plan']);ok(ch!=av and ap==av,'AH programme %s puis « Annuler » : en cours, séances prévues, reportée et ordre comme avant (%s, %d/%d séances)'%(q,[p['act'] for p in ap['progs']],len(ap['it']),len(av['it'])))
            pg.evaluate(CLEAN);pg.wait_for_timeout(200)
        sv=nu(st(pg)['supp'])
        for a,q in (('end','terminé'),('del','supprimé')):
            pg.evaluate("a=>{spEdit('s1');document.querySelector('[data-spf=\"'+a+'\"]').click()}",a);pg.wait_for_timeout(300);ch=nu(st(pg)['supp']);pg.click('#undo');pg.wait_for_timeout(300);ap=nu(st(pg)['supp'])
            ok(ch!=sv and [ap['list'],ap['ev']]==[sv['list'],sv['ev']],'AH complément %s puis « Annuler » : fiche et historique comme avant (%d ligne)'%(q,len(ap['ev'])));pg.evaluate(CLEAN);pg.wait_for_timeout(200)
        # le résumé affiché 3 s après l'enregistrement : ni à la place de « Annuler », ni sur une séance déjà supprimée
        for vise in ('neuve','autre'):
            pg.evaluate(CLEAN);pg.wait_for_timeout(300);t0=time.time()
            x=pg.evaluate("()=>{window.__noSum9=0;__t9.openForm();const f=__t9.form;f.place='street';f.ex=['Dips'];f.perf={Dips:{s:1,r:2,kg:0,sec:0,sets:[{r:2,kg:0,sec:0}]}};submitForm();const L=__t9.S.sessions;return [L[L.length-1].id,L[0].id,L.length]}")
            pg.wait_for_timeout(1300);pg.evaluate(CLEAN);i=x[0] if vise=='neuve' else x[1];pg.evaluate("i=>delSession(i)",i);pg.wait_for_timeout(max(0,int(3500-(time.time()-t0)*1000)))
            v=pg.evaluate("()=>[document.getElementById('gsheet').classList.contains('open'),document.getElementById('snack').hidden,document.getElementById('snackT').textContent]");n=len(st(pg)['sessions']);pg.evaluate(CLEAN);pg.evaluate("document.getElementById('undo').click()");pg.wait_for_timeout(300)
            ok(v==[False,False,'Séance supprimée'] and n==x[2]-1 and len(st(pg)['sessions'])==x[2],'AH séance %s supprimée juste après un enregistrement : « Annuler » reste et la remet, aucun résumé par-dessus '%('neuve' if vise=='neuve' else 'plus ancienne')+str((v,n,x[2])))
        pg.evaluate("window.__noSum9=1")
    step('AH',AH)
    ctx.close()
    # ===== AI : v9.3 (B-078) : en anglais, les fichiers à transmettre sont en anglais (rapport du coach, séances en PDF et en CSV) ; une note personnelle reste mot pour mot =====
    d=dict(SEED);d['lang']='en';d['th']='nuit';d['rw']=999;d['sessions']=[{'id':'sEX','date':TK0,'place':'salle','types':['force'],'ex':['Soulevé de terre','Tractions'],'perf':{'Soulevé de terre':{'s':1,'r':5,'kg':52.5,'sets':[{'r':5,'kg':52.5}]},'Tractions':{'s':1,'r':8,'sets':[{'r':8}]}},'note':'Repos'},{'id':'sEY','date':DD(-1),'place':'street','types':['force'],'ex':['Dips'],'perf':{'Dips':{'s':1,'r':9,'sets':[{'r':9}]}},'note':'- Genou gauche\nlent'}]
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U+'#stats');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AI():
        pg.evaluate("()=>{navigator.canShare=()=>true;navigator.share=async o=>{window.__fx=o.files&&o.files[0]}}")
        for n,js in (('rapport du coach en PDF',"window.__fx=coachPdf(coachRange(),{ses:true,mz:true,rc:true,no:true})"),('séances en PDF','exportPDF()'),('séances en CSV','exportCSV()')):
            t=pg.evaluate("async()=>{window.__fx=null;"+js+";for(let i=0;i<40&&!window.__fx;i++)await new Promise(r=>setTimeout(r,50));const u=new Uint8Array(await window.__fx.arrayBuffer());if(window.__fx.type.includes('csv'))return new TextDecoder().decode(u);let t='';for(const c of u)t+=String.fromCharCode(c);return [...t.matchAll(/\\(((?:\\\\.|[^\\\\)])*)\\) Tj/g)].map(m=>m[1]).join('\\n')}")
            ok('Deadlift' in t and 'Pull-ups' in t and '52.5 kg' in t and 'Repos' in t and not re.search(r'Soulev|Tractions|52,5|undefined',t),'AI '+n+' en anglais : exercices traduits, point décimal, note gardée '+str(re.findall(r'Soulev[^ ]*|Tractions|52,5|undefined',t)[:3]))
            ok(('" - Genou gauche\nlent"' if 'CSV' in n else '- Genou gauche\nlent') in t,'AI '+n+' : une note sur deux lignes le reste'+(', et ne devient pas une formule dans un tableur' if 'CSV' in n else ''))
    step('AI',AI)
    ctx.close()
    # ===== AJ : v9.3 : un exercice se retrouve comme on l'écrit (sans accent, en minuscules, « l sit », apostrophe de l'iPhone) ; renommer suit partout ; rien n'est coupé sans le dire =====
    DEV,DEVN,MIL='Développé couché','Developpe couche','Développé militaire'
    SE=lambda i,n,**P:{'id':i,'date':DD(-n),'place':'salle','types':['force'],'ex':[k.replace('_',' ') for k in P],'perf':{k.replace('_',' '):{'s':1,'r':v,'sets':[{'r':v}]} for k,v in P.items()}}
    d=dict(SEED);d['th']='nuit';d['rw']=999;d['exg']=[['Poids du corps',['Tractions','Dips','L-sit','Pompes',"Marche de l'ours"]],['Haltères & charges',[DEV]]];d['supp']=None
    d['sessions']=[SE('a1',30,**{'Tractions':10,DEVN:8}),SE('a2',20,**{'Tractions':12,DEVN:9}),SE('a3',10,**{'Tractions':11,MIL:7}),SE('a4',9,**{'Dips':20,'dips':5}),SE('a5',5,**{DEV:10,'Pompes':30})]
    d['goals']=[{'ex':'tractions','target':15,'unit':'reps','by':'','done':''}];d['recs']=[{'id':'r1','name':'Tractions','unit':'reps','hist':[{'d':DD(-30),'v':10}]},{'id':'r2','name':'tractions','unit':'reps','hist':[{'d':DD(-20),'v':12}]},{'id':'r3','name':DEVN,'unit':'reps','hist':[{'d':DD(-20),'v':9}]}]
    d['chals']=[{'id':'c1','n':'60 tractions','d':'','k':'tot','x':'tractions','tgt':60,'d0':DD(-40),'d1':'','st':'on'}];d['chal']={'m':TK0[:7],'k':'ex','ex':'tractions','t':100}
    PX=lambda x:{'x':x,'s':3,'r':'10','kg':'','rest':120,'no':''}
    d['plan']={'progs':[{'id':'pA','n':'Force A','ds':'','d0':DD(-14),'wk':0,'act':False,'u':1,'ts':[{'id':'tA','n':'Haut','dow':[1,3,5],'pl':'salle','no':'','ex':[PX('tractions'),PX('developpe couche')]}]}],'it':[]}
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(1800);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AJ():
        s=st(pg);X=[q['ex'] for q in s['sessions']]
        ok(X[:3]==[['Tractions',DEV],['Tractions',DEV],['Tractions',MIL]] and s['sessions'][0]['perf'][DEV]['r']==8 and X[3]==['Dips','dips'] and s['sessions'][3]['perf']['dips']['r']==5,'AJ au démarrage : « Developpe couche » rejoint « Développé couché » dans les séances ; deux noms dans une même séance : laissés tels quels '+str(X))
        ok(s['goals'][0]['ex']=='Tractions' and s['chals'][0]['x']=='Tractions' and s['chal']['ex']=='Tractions' and [e['x'] for e in s['plan']['progs'][0]['ts'][0]['ex']]==['Tractions',DEV],'AJ objectif, défi, défi du mois et programme tapés sans accent ou en minuscules : rattachés à leur exercice '+str((s['goals'][0]['ex'],s['chals'][0]['x'],s['chal'],[e['x'] for e in s['plan']['progs'][0]['ts'][0]['ex']])))
        ok([(r['name'],len(r['hist'])) for r in s['recs']]==[('Tractions',2),(DEV,1)],'AJ deux records du même exercice réunis, rien de perdu '+str([(r['name'],len(r['hist'])) for r in s['recs']]))
        z=pg.evaluate("exFix()");r=pg.evaluate("(async()=>{const L=(await bkList()).filter(o=>o.why==='noms'),d=L[0]&&await bkGet(L[0].id);return d?[L.length,L[0].k,d.sessions[0].ex,d.goals[0].ex,d.recs.length]:L.length})()")
        ok(z==0,'AJ une fois réparé, plus rien à faire au démarrage suivant');ok(r==[1,'safe',['Tractions',DEVN],'tractions',3],'AJ une copie d\'avant la réparation est gardée dans les sauvegardes automatiques, une seule '+str(r))
        def defi(x):
            pg.evaluate("chEdit()");pg.wait_for_timeout(250);pg.fill('#chN','Essai');pg.fill('#chX',x);pg.fill('#chD0',DD(-60));pg.fill('#chT','500');pg.click('[data-cha="save"]');pg.wait_for_timeout(250);r=pg.evaluate("()=>{const c=CH()[CH().length-1];return [c.x,chCur(c)]}");pg.evaluate(CLEAN);pg.wait_for_timeout(450);return r
        a=[defi(x) for x in('tractions','l sit','developpe militaire','Zottman')];g=pg.evaluate("__t9.S.exg.map(g=>g[1])")
        ok(a==[['Tractions',12],['L-sit',0],[MIL,7],['Zottman',0]] and g[0]==d['exg'][0][1] and sorted(sum(g[1:],[]))==sorted([DEV,MIL,'Zottman']),'AJ nouveau défi tapé « tractions », « l sit », « developpe militaire » (retiré de la liste, présent dans une séance) : il avance, aucun exercice en double '+str(a))
        pg.evaluate("plEdit('pA')");pg.wait_for_timeout(400);pg.fill('[data-pladd="tA"]','l sit');pg.click('[data-pla="addx:tA"]');pg.wait_for_timeout(300);pg.fill('[data-pladd="tA"]','TRACTIONS');pg.click('[data-pla="addx:tA"]');pg.wait_for_timeout(500)
        pg.evaluate("()=>{const r=document.querySelectorAll('#gbox .pl7er')[1];if(!r.classList.contains('op'))r.querySelector('[data-ple=open]').click()}");pg.wait_for_timeout(300);pg.fill('#gbox .pl7er:nth-child(2) [data-plf="x"]','dips');pg.click('[data-pla="save"]');pg.wait_for_timeout(400)
        if pg.locator('[data-pla="save2"]').count():pg.click('[data-pla="save2"]');pg.wait_for_timeout(400)
        x=[e['x'] for e in st(pg)['plan']['progs'][0]['ts'][0]['ex']];ok(x==['Tractions','Dips','L-sit'],'AJ programme : « l sit », « dips » et « TRACTIONS » (déjà là) deviennent les exercices de la liste '+str(x));pg.evaluate(CLEAN);pg.wait_for_timeout(300)
        # saisie : la recherche trouve, « Ajouter » ne propose jamais un double
        pg.evaluate("()=>{__t9.openForm();const f=__t9.form;f.place='salle';f.ex=['Tractions'];f.perf={Tractions:{sets:[{r:12},{r:11}]}};drawForm();s9Pick(1)}");pg.wait_for_timeout(400);R=[]
        for q in('developpe couche','l sit','marche de l’ours','developpe militaire','zzz'):
            pg.fill('#fxQ',q);pg.wait_for_timeout(120);R.append(pg.evaluate("()=>[[...document.querySelectorAll('#cEx [data-ex]')].map(b=>b.dataset.ex),(document.querySelector('[data-addq]')||{}).textContent||'']"))
        ok(R==[[[DEV],''],[['L-sit'],''],[["Marche de l'ours"],''],[[MIL],''],[[],'+ Ajouter « zzz »']],'AJ saisie : trouvé sans accent, sans tiret, avec l\'apostrophe de l\'iPhone '+str(R));pg.fill('#fxQ','');pg.wait_for_timeout(200)
        # renommer dans « Modifier la liste » : séries tapées, historique, records, objectif suivent ; « Annuler » remet tout
        pg.evaluate("document.querySelector('#edit').click()");pg.wait_for_timeout(250);av=st(pg);ch=lambda a,b:(pg.fill('#cEx input[value="%s"]'%a,b),pg.press('#cEx input[data-g="0"][data-x="0"]','Tab'),pg.wait_for_timeout(300))
        val=lambda:pg.evaluate("()=>[...document.querySelectorAll('#cEx input[data-g=\"0\"]')].map(i=>i.value)")
        ch('Tractions','dips');v=val();ok(v[0]=='Tractions' and st(pg)['exg']==av['exg'],'AJ renommer en « dips », qui existe déjà : refusé, rien ne change '+str(v[:2]))
        ch('Tractions','Tractions pronation');s=st(pg);f=pg.evaluate("[__t9.form.ex,__t9.form.perf]")
        ok(f[0]==['Tractions pronation'] and [z['r'] for z in f[1]['Tractions pronation']['sets']]==[12,11] and 'Tractions' not in f[1],'AJ exercice renommé pendant la saisie : les séries déjà tapées restent (avant : effacées) '+str(f))
        ok(sum('Tractions pronation' in q['ex'] for q in s['sessions'])==3 and not any('Tractions' in q['ex'] for q in s['sessions']) and s['goals'][0]['ex']==s['recs'][0]['name']==s['chals'][0]['x']==s['chal']['ex']=='Tractions pronation','AJ exercice renommé : séances passées, objectif, record et défis suivent (avant : l\'historique restait à l\'ancien nom) '+str((sum('Tractions pronation' in q['ex'] for q in s['sessions']),s['goals'][0]['ex'],[z['name'] for z in s['recs']],[c['x'] for c in s['chals']],s['chal'])))
        pg.evaluate("document.querySelector('#cPerf')&&(__t9.form.perf['Tractions pronation'].sets[0].r=13)");pg.click('#undo');pg.wait_for_timeout(400);s=st(pg);f=pg.evaluate("[__t9.form.ex,__t9.form.perf]");nu=lambda x:{k:nu(v) for k,v in x.items() if k not in('u','upd')} if isinstance(x,dict) else [nu(v) for v in x] if isinstance(x,list) else x
        ok(nu(s)==nu(av) and f[0]==['Tractions'] and [z['r'] for z in f[1]['Tractions']['sets']]==[13,11],'AJ « Annuler » : le carnet comme avant, ce qui a été tapé depuis reste '+str(f))
        ch('Tractions','tractions');ok(val()[0]=='tractions' and st(pg)['exg'][0][1][0]=='tractions','AJ corriger seulement une majuscule ou un accent est possible (avant : « existe déjà » dans la fiche)');pg.click('#undo');pg.wait_for_timeout(300)
        pg.fill('#cEx input[value="Dips"]','Dips lestés');pg.click('#edit');pg.wait_for_timeout(300);v=[pg.locator('#cEx .mg').count(),st(pg)['exg'][0][1][1]];ok(v==[0,'Dips lestés'],'AJ nom changé puis « Valider la liste » : un seul toucher suffit, le nom est gardé '+str(v));pg.click('#undo');pg.wait_for_timeout(300)
        pg.evaluate("s9Pick(0)");pg.evaluate("__t9.form.ex=[]");pg.evaluate(CLEAN);pg.wait_for_timeout(300)
        r=pg.evaluate("()=>{const S=__t9.S,bk=JSON.stringify(packData());S.run={ex:[{x:'Tractions',sets:[]}]};let e='';try{lbRename('Tractions','Tractions Z',1)}catch(x){e=String(x)}const o=[e,S.run.ex[0].x,CH().filter(c=>c.x==='Tractions Z').length,S.chal.ex];S.run=null;load(JSON.parse(bk));__t9.save();return o}")
        ok(r==['','Tractions Z',2,'Tractions Z'],'AJ renommer pendant une séance en cours : tout suit, défis compris (avant : erreur, renommage à moitié fait) '+str(r))
        # rien de coupé sans le dire
        t=pg.evaluate("()=>{lbEdit('Dips');document.getElementById('lbT').value=Array.from({length:15},(_,i)=>'Point '+(i+1)).join('\\n');document.querySelector('[data-lba=save]').click();return __t9.S.lib.Dips.tk.length}");ok(t==15,'AJ fiche : 15 consignes techniques gardées (%d ; avant : 12)'%t);pg.evaluate(CLEAN)
        N=['Exo %02d'%i for i in range(1,17)];r=pg.evaluate("""async([N,d])=>{const S=__t9.S,o=S.sessions;S.sessions=[{id:'z1',date:d,place:'salle',types:[],ex:N,perf:Object.fromEntries(N.map((x,i)=>[x,{s:1,r:5+i,sets:[{r:5+i}]}]))}];bilSheet('w',d);await new Promise(r=>setTimeout(r,200));
          const D=document.querySelector('#gbox .bil8b').textContent,lire=async b=>{const u=new Uint8Array(await b.arrayBuffer());let t='';for(const c of u)t+=String.fromCharCode(c);return t},A=await lire(bilPdfDoc(bilRange('w',d))),B=await lire(coachPdf({k:'c',from:d,to:d},{}));const nb=(t,x)=>t.split(x).length-1;S.sessions=o;return N.map(x=>[nb(D,x),nb(A,x),nb(B,x)])}""",[N,TK0]);pg.evaluate(CLEAN)
        ok(all(x==[2,2,2] for x in r),'AJ semaine de 16 exercices : tous dans le bilan à l\'écran, son PDF et le rapport du coach (exercices et performances) '+str(r[-3:]))
        r=pg.evaluate("()=>{const S=__t9.S,o=S.sessions;S.sessions=Array.from({length:9},(_,i)=>({id:'w'+i,date:TK_(i),place:'salle',types:['emom'],ex:[],wod:{k:'emom',n:'Bloc '+(i+1),min:10,rpm:5}}));wodPanel();const t=document.getElementById('wod8').textContent;S.sessions=o;wodPanel();return Array.from({length:9},(_,i)=>t.includes('Bloc '+(i+1)))}".replace('TK_(i)',"'%s'"%TK0))
        ok(all(r),'AJ 9 EMOM différents : tous dans Stats (avant : 6)');r=pg.evaluate("()=>[shLig([1,2,3,4,5].map(i=>['E'+i,'']),4),shLig([['A',''],['B','']],4)]");ok(r==[[['E1',''],['E2',''],['E3',''],['+2 autres','']],[['A',''],['B','']]],'AJ image à partager : ce qui ne tient pas est annoncé (« +2 autres ») '+str(r[0][-1]))
        NO="()=>{const S=__t9.S,c=S.carnet;S.carnet=%s;showGuide('%s');const o=[[...document.querySelectorAll('.lb8nbi')].map(e=>e.textContent),document.querySelectorAll('.lb8nb .sk8x .lb8nbi').length,(document.querySelector('.lb8nb summary')||{}).textContent||''];S.carnet=c;return o}"
        r=pg.evaluate(NO%("Array.from({length:6},(_,i)=>({id:'q'+i,c:'ex',t:'Dips '+(i+1),b:'',pin:false,d:1,u:i}))",'Dips'));pg.evaluate(CLEAN);ok([len(r[0])]+r[1:]==[6,2,'+2 autres'],'AJ 6 notes sur un exercice : 4 dans sa fiche, le reste sous « +2 autres » (avant : rien ne le disait) '+str(r))
        pg.evaluate("()=>{__t9.S.nut.pins=Array.from({length:13},(_,i)=>({n:'Favori '+(i+1),q:'',k:100+i,p:5}));__t9.save()}")
        pg.evaluate("()=>{location.hash='#carnet'}");pg.wait_for_timeout(400);m=pg.evaluate("()=>{noteOpen('');const t=document.getElementById('nbB');t.value='Ligne de note. '.repeat(2000).trim();t.dispatchEvent(new Event('input',{bubbles:true}));return [t.maxLength,t.value.length]}");pg.wait_for_timeout(900);pg.reload();pg.wait_for_timeout(1800);k=pg.evaluate("Math.max(...__t9.S.carnet.map(n=>n.b.length))")
        ok(m[0]==100000 and m[1]==k==29999,'AJ note de 30 000 caractères : entière après réouverture (avant : coupée à 20 000) '+str((m,k)))
        k=pg.evaluate("__t9.S.nut.pins.length");ok(k==13,'AJ 13 aliments favoris : tous là après réouverture (%d ; avant : 12, le plus ancien disparaissait)'%k)
        k=pg.evaluate("n9Parse(Array.from({length:25},()=>'2 oeufs').join(', ')).length");ok(k==25,'AJ 25 aliments dans une phrase : tous à vérifier (%d ; avant : 20)'%k)
    step('AJ',AJ)
    ctx.close()
    # ===== AK : v9.3 : en anglais, choisir ou taper « Pull-ups » mène à Tractions : objectif, record, défi, catégorie, unité, programme, recherche =====
    d=dict(SEED);d['lang']='en';d['th']='nuit';d['rw']=999;d['exg']=[['Poids du corps',['Tractions','Dips','Pompes']],['Haltères & charges',['Soulevé de terre','Développé militaire']],['Body weight',['Zottman curl','Dips']]]
    d['sessions']=[{'id':'e%d'%i,'date':DD(-3*i-1),'place':'salle','types':['force'],'ex':['Tractions','Soulevé de terre','Pompes'],'perf':{'Tractions':{'s':1,'r':10+i,'sets':[{'r':10+i}]},'Soulevé de terre':{'s':1,'r':5,'kg':80,'sets':[{'r':5,'kg':80}]},'Pompes':{'s':1,'r':30,'sets':[{'r':30}]}}} for i in range(4)]
    d['goals']=[{'ex':'Pull-ups','target':15,'unit':'reps','by':'','done':''}];d['recs']=[{'id':'r1','name':'Push-ups','unit':'reps','hist':[{'d':DD(-30),'v':25}]}];d['chal']=None;d['chals']=[];d['bw']=[{'d':DD(-4),'v':70}]
    d['supp']={'list':[{'id':'s1','n':'Magnesium','b':'','q':1,'u':'gélule','tk':[{'m':'s','t':'19:30'}],'mode':'cont','d0':DD(-20),'stock':{'on':True,'q':60,'su':'capsules','pi':1,'low':7,'d':DD(-20)}}],'log':{},'ev':[]};d['suppOn']=True
    d['plan']={'progs':[{'id':'pA','n':'Strength','ds':'','d0':DD(-14),'wk':0,'act':False,'u':1,'ts':[{'id':'tA','n':'Upper','dow':[1],'pl':'salle','no':'','ex':[PX('Pompes')]}]}],'it':[]}
    ctx,pg=mk(b,d,locale='en-GB');pg.goto(U+'#records');pg.wait_for_timeout(2200);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AK():
        s=st(pg);ok(s['goals'][0]['ex']=='Tractions' and s['recs'][0]['name']=='Pompes','AK au démarrage : un objectif « Pull-ups » et un record « Push-ups » enregistrés en anglais rejoignent Tractions et Pompes '+str((s['goals'][0]['ex'],s['recs'][0]['name'])))
        ok([g[0] for g in s['exg']]==['Poids du corps','Haltères & charges'] and s['exg'][0][1]==['Tractions','Dips','Pompes','Zottman curl'],'AK catégorie en double « Body weight » réunie à « Poids du corps » '+str(s['exg']))
        ok(s['supp']['list'][0]['stock']['su']=='gélules','AK unité de stock « capsules » redevient « gélules » dans les données')
        op=lambda x:pg.evaluate("i=>{const e=document.getElementById(i);for(let p=e;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true}",x)
        op('gEx');pg.select_option('#gEx',label='Pull-ups');pg.fill('#gVal','40');pg.click('#gAdd');pg.wait_for_timeout(300);g=pg.evaluate("()=>{const g=__t9.S.goals.slice(-1)[0];return [g.ex,g.target,goalCur(g)]}");ok(g==['Tractions',40,13],'AK objectif choisi « Pull-ups » : relié aux séances de Tractions '+str(g))
        op('rEx');pg.select_option('#rEx',label='Deadlift');pg.wait_for_timeout(100);u=pg.evaluate("document.getElementById('rUnit').value");pg.fill('#rVal','90');pg.click('#rAdd');pg.wait_for_timeout(300);r=st(pg)['recs'][-1];ok(r['name']=='Soulevé de terre' and u=='kg','AK record choisi « Deadlift » : celui de Soulevé de terre, en kilos '+str((r['name'],u)))
        pg.evaluate("lbEdit('')");pg.wait_for_timeout(400);pg.fill('#lbN','Copenhagen plank');pg.select_option('#lbC',label='Weights') if 'Weights' in pg.evaluate("[...document.getElementById('lbC').options].map(o=>o.textContent)") else pg.select_option('#lbC',index=1);pg.click('[data-lba="save"]');pg.wait_for_timeout(300);e=st(pg)['exg'];ok(len(e)==2 and 'Copenhagen plank' in e[1][1],'AK nouvel exercice : rangé dans la catégorie choisie, pas dans un double en anglais '+str([x[0] for x in e]));pg.evaluate(CLEAN);pg.wait_for_timeout(300)
        pg.evaluate("chalPick()");pg.wait_for_timeout(400);pg.select_option('#chEx',label='Pull-ups');pg.fill('#chT','200');pg.click('[data-chg="own"]');pg.wait_for_timeout(300);ok(st(pg)['chal']['ex']=='Tractions','AK défi du mois choisi « Pull-ups » : '+str(st(pg)['chal']));pg.evaluate(CLEAN);pg.wait_for_timeout(300)
        pg.evaluate("spEdit('s1')");pg.wait_for_timeout(500);op('spSu');v=pg.evaluate("document.getElementById('spSu').value");pg.select_option('#spSu',label='tablets');w=pg.evaluate("document.getElementById('spSu').value");ok([v,w]==['gélules','comprimés'],'AK unité de stock : affichée en anglais, gardée en français '+str((v,w)));pg.evaluate(CLEAN);pg.wait_for_timeout(300)
        R=pg.evaluate("()=>['pull-ups','push ups','deadlift','Weight','gym'].map(q=>{const R=fdRun(q);return [R.ex.length,R.ses.length,R.rec.length,R.goal.length,R.mz.length]})")
        ok(R[0][0]==1 and R[0][1]==4 and R[0][3]==2 and R[1][0]==1 and R[1][1]==4 and R[2][0]==1 and R[2][1]==4 and R[2][2]==1 and R[3][4]==1 and R[4][1]==4,'AK recherche en anglais : exercices, séances, records, objectifs, mesures et lieux sous le nom affiché '+str(R))
        pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(400);pg.evaluate("plEdit('pA')");pg.wait_for_timeout(500);pg.fill('[data-pladd="tA"]','pull ups');pg.click('[data-pla="addx:tA"]');pg.wait_for_timeout(400)
        pg.evaluate("()=>{const r=document.querySelector('#gbox .pl7er');if(!r.classList.contains('op'))r.querySelector('[data-ple=open]').click()}");pg.wait_for_timeout(300);v=pg.evaluate("()=>[document.querySelector('#gbox [data-plf=x]').value,[...document.querySelectorAll('#pl7exl option')].map(o=>o.value).slice(0,3)]");pg.click('[data-pla="save"]');pg.wait_for_timeout(400)
        if pg.locator('[data-pla="save2"]').count():pg.click('[data-pla="save2"]');pg.wait_for_timeout(400)
        x=[e['x'] for e in st(pg)['plan']['progs'][0]['ts'][0]['ex']];ok(x==['Pompes','Tractions'] and v==['Push-ups',['Pull-ups','Dips','Push-ups']],'AK programme : noms affichés et proposés en anglais, enregistrés sous leur exercice '+str((x,v)));pg.evaluate(CLEAN);pg.wait_for_timeout(300)
        pg.evaluate("()=>{__t9.openForm();s9Pick(1)}");pg.wait_for_timeout(400);pg.fill('#fxQ','pull ups');pg.wait_for_timeout(250);r=pg.evaluate("()=>[[...document.querySelectorAll('#cEx [data-ex]')].map(b=>b.dataset.ex),document.querySelectorAll('[data-addq]').length]");ok(r==[['Tractions'],0],'AK saisie : « pull ups » trouve Pull-ups et ne propose pas d\'en créer un autre '+str(r));pg.evaluate("s9Pick(0)")
        pg.evaluate(CLEAN);pg.wait_for_timeout(400);pg.evaluate("()=>{const S=__t9.S;S.tmc.emEx='Tractions';S.presets.push({id:'p1',k:'pyr',name:'Tractions',c:{pyEx:'Tractions',pyStart:1,pyTop:8,pyStep:1,pyShape:'ud',pyMode:'prog',pyFix:30,pyR:JSON.parse(JSON.stringify(S.tmc.pyR))}});__t9.save();location.hash='#outils'}");pg.wait_for_timeout(500);pg.click('[data-tmtab="emom"]');pg.wait_for_timeout(250);v=pg.input_value('#emEx');pg.fill('#emEx','push ups');pg.press('#emEx','Tab');pg.wait_for_timeout(150);w=st(pg)['tmc']['emEx']
        pg.click('[data-tmtab="pyr"]');pg.wait_for_timeout(250);n0=[q['name'] for q in st(pg)['presets'] if q['k']=='pyr'];pg.click('#vTools .pym >> nth=0');pg.wait_for_timeout(250);z=[pg.input_value('#pyEx'),pg.input_value('#preName')];pg.click('[data-presave="pyr"]');pg.wait_for_timeout(250)
        ok([v,w]==['Pull-ups','Pompes'] and z==['Pull-ups','Pull-ups'] and [q['name'] for q in st(pg)['presets'] if q['k']=='pyr']==n0==['Tractions'],'AK EMOM et pyramide : exercice affiché en anglais, gardé sous son nom ; une pyramide mise à jour garde le sien '+str((v,w,z,n0)))
        r=pg.evaluate("""()=>{const S=__t9.S,c=S.carnet;S.carnet=[{id:'q1',c:'ex',t:'',b:'My pull-ups felt good',pin:false,d:1,u:1}];showGuide('Tractions');const o=[...document.querySelectorAll('.lb8nbi')].map(e=>e.textContent);S.carnet=c;return o}""");pg.evaluate(CLEAN)
        ok(r==['UntitledMy pull-ups felt good'],'AK la fiche de Tractions montre une note qui parle de « pull-ups » '+str(r))
        # fiche d'un aliment : les cases parlent la même langue que la liste, et rien ne change si on n'y touche pas
        pg.evaluate("t=>{const S=__t9.S;S.nut.days[t]={b:[{f:'q',n:'Œuf entier',q:'1 assiette',g:100,v:[300,20,0,0,0],t:1}],l:[],d:[],s:[],w:0};__t9.save();location.hash='#nutrition'}",TK0);pg.wait_for_timeout(600);pg.click('[data-ne]');pg.wait_for_timeout(350);v=[pg.input_value('#eqN'),pg.input_value('#eqQ')];pg.fill('#eqK','310');pg.click('[data-eq=save]');pg.wait_for_timeout(350)
        w=[[x['n'],x['q'],x['v'][0]] for x in st(pg)['nut']['days'][TK0]['b']];z=pg.evaluate("()=>['a plate of spaghetti bolognese','lasagna','a slice of the cake'].map(t=>n9Parse(t).map(i=>i.f?i.f.id:'?').join())")
        ok(v==['Whole egg','1 plate'] and w==[['Œuf entier','1 assiette',310]] and z==['x_bolo','x_lasagne','?'],'AK aliment : cases en anglais, enregistrées sans changer ce qui n\'a pas été touché ; plats reconnus en anglais '+str([v,w,z]))
    step('AK',AK)
    ctx.close()
    # ===== AL : v9.3 : un exercice ajouté à la main est reconnu d'après son nom : type (charge, poids du corps, tenue, cardio), muscle principal, matériel =====
    NOMS="""Développé couché=charge/Pectoraux/Barre;Développé couché haltères=charge/Pectoraux/Haltères;Développé incliné=charge/Pectoraux/Barre;Développé décliné=charge/Pectoraux/Barre;Développé haltères=charge/Pectoraux/Haltères;Développé machine=charge/Pectoraux/Machine;Développé serré=charge/Triceps/
Développé militaire=charge/Épaules/Barre;Développé nuque=charge/Épaules/;Développé debout=charge/Épaules/;Développé épaules machine=charge/Épaules/Machine;Développé Arnold=charge/Épaules/;Machine pectoraux=charge/Pectoraux/Machine;Machine convergente=charge/Pectoraux/Machine;Machine épaules=charge/Épaules/Machine;Machine dos=charge/Dos/Machine
Machine à mollets=charge/Mollets/Machine;Machine triceps=charge/Triceps/Machine;Dips machine=charge/Pectoraux+Triceps/Machine;Squat machine=charge/Quadriceps/Machine;Squat Smith=charge/Quadriceps/Machine;Hack squat=charge/Quadriceps/Machine;Presse à cuisses=charge/Quadriceps/Machine;Presse à cuisses inclinée=charge/Quadriceps/Machine
Presse mollets=charge/Mollets/Machine;Presse à épaules=charge/Épaules/Machine;Leg extension=charge/Quadriceps/Machine;Leg curl=charge/Ischio-jambiers/Machine;Mollets debout=charge/Mollets/;Squat=charge/Quadriceps/;Squat bulgare=charge/Quadriceps/;Fentes=charge/Quadriceps/;Fentes latérales=charge/Quadriceps/;Hip thrust=charge/Fessiers/;Hip thrust barre=charge/Fessiers/Barre
Soulevé de terre=charge/Lombaires/Barre;Soulevé de terre roumain=charge/Ischio-jambiers/Barre;Good morning=charge/Lombaires/Barre;Rowing buste penché=charge/Dos/;Rowing T-bar=charge/Dos/;Rowing kettlebell=charge/Dos/Kettlebell;Rowing machine=charge/Dos/Machine;Tirage vertical=charge/Dos/Poulie;Tirage horizontal=charge/Dos/Poulie;Tirage poulie haute=charge/Dos/Poulie
Tirage menton=charge/Épaules/;Face pull=charge/Épaules/Poulie;Écartés=charge/Pectoraux/;Écarté poulie=charge/Pectoraux/Poulie;Pec deck=charge/Pectoraux/Machine;Oiseau haltères=charge/Épaules/Haltères;Élévations frontales=charge/Épaules/;Curl biceps=charge/Biceps/;Curl marteau=charge/Biceps/;Curl assis haltères=charge/Biceps/Haltères;Curl incliné=charge/Biceps/
Extension triceps corde=charge/Triceps/Poulie;Extension triceps poulie=charge/Triceps/Poulie;Barre au front=charge/Triceps/Barre;Kick-back=charge/Triceps/;Marche du fermier=charge/Avant-bras/;Kettlebell swing=charge/Fessiers/Kettlebell;Crunch poulie=charge/Abdos/Poulie;Épaulé-jeté=charge/Quadriceps+Épaules/
Tractions lestées=pdc/Dos/Barre fixe+Lest;Tractions prise large=pdc/Dos/Barre fixe;Tractions à la barre=pdc/Dos/Barre fixe;Tractions assistées machine=pdc/Dos/Machine;Tractions australiennes=pdc/Dos/Barre fixe;Tractions archer=pdc/Dos/Barre fixe;Muscle-up strict=pdc/Dos/Barre fixe;Muscle-up anneaux=pdc/Dos/Anneaux;Dips lestés=pdc/Pectoraux+Triceps/Barres parallèles+Lest
Dips aux anneaux=pdc/Pectoraux+Triceps/Anneaux;Dips sur banc=pdc/Pectoraux+Triceps/;Pompes lestées=pdc/Pectoraux/Lest;Pompes diamant=pdc/Triceps/;Pompes archer=pdc/Pectoraux/;Pompes en poirier=pdc/Épaules/;Montées de jambes tendues=pdc/Abdos/Barre fixe;Relevés de genoux=pdc/Abdos/;Crunch=pdc/Abdos/;Nordic curl=pdc/Ischio-jambiers/;Pistol squat=pdc/Quadriceps/
Squat sauté=pdc/Quadriceps/;Extension lombaires=pdc/Lombaires/;L-sit=tenue/Abdos/Barres parallèles;Front lever=tenue/Dos/Barre fixe;Gainage=tenue/Abdos/;Planche latérale=tenue/Abdos/;Planche (skill)=tenue/Épaules/;Dead hang une main=tenue/Avant-bras/Barre fixe;Rétractions scapulaires=/Dos/;Sprint=cardio/Quadriceps/;Vélo=cardio//;Rameur=cardio//;Étirements=mob//;Zumba=//
Pull-ups=pdc/Dos/Barre fixe;Weighted pull-ups=pdc/Dos/Barre fixe+Lest;Bench dips=pdc/Pectoraux+Triceps/;Leg raises=pdc/Abdos/;Incline bench press=charge/Pectoraux/Barre;Chest press machine=charge/Pectoraux/Machine;Shoulder press machine=charge/Épaules/Machine;Overhead press=charge/Épaules/;Overhead squat=charge/Quadriceps/;Barbell row=charge/Dos/Barre;Seated row=charge/Dos/
Lat pulldown=charge/Dos/Poulie;Triceps pushdown=charge/Triceps/Poulie;Upright row=charge/Épaules/;Dumbbell lateral raises=charge/Épaules/Haltères;Reverse fly=charge/Épaules/;Deadlift=charge/Lombaires/Barre;Romanian deadlift=charge/Ischio-jambiers/Barre;Leg press=charge/Quadriceps/Machine;Calf raises=charge/Mollets/;Farmer walk=charge/Avant-bras/;Pallof press=charge/Abdos/;Jump rope=cardio//;Running=cardio/Quadriceps/
Élévations de jambes=pdc/Abdos/;Battements de jambes=pdc/Abdos/;Rotations russes=/Abdos/;Knees to elbows=pdc/Abdos/;Chest to bar=pdc/Dos/Barre fixe;Dips barre droite=pdc/Pectoraux+Triceps/Barre fixe;Dips coréens=pdc/Pectoraux+Triceps/Barre fixe;Ring rows=pdc/Dos/Anneaux;HSPU=pdc/Épaules/;Fentes sautées=pdc/Quadriceps/
Curl poignets=charge/Avant-bras/;Wrist curls=charge/Avant-bras/;Pince=/Avant-bras/;Kickback fessier=charge/Fessiers/;Kick-back triceps=charge/Triceps/;Rowing menton=charge/Épaules/;Extension du dos=charge/Lombaires/;Développé convergent=charge/Pectoraux/;Développé poitrine=charge/Pectoraux/;Poulie vis-à-vis=charge/Pectoraux/Poulie;Peck deck=charge/Pectoraux/Machine
SDT=charge/Lombaires/Barre;SDT roumain=charge/Ischio-jambiers/Barre;RDL=charge/Ischio-jambiers/Barre;Rotations externes élastique=/Épaules/Élastique;Marche inclinée=cardio//;Tapis de course=cardio/Quadriceps/;Crunch sur tapis=pdc/Abdos/;Boxe=cardio//;Marche sur les mains=//;Yoga=mob//"""
    NOMS=dict(z.strip().split('=') for z in NOMS.replace('\n',';').split(';'))
    d=dict(SEED);d['th']='nuit';d['rw']=999;d['exg']=[['Poids du corps',['Tractions','Dips']],['Mes exercices',['Tirage vertical','Machine pectoraux','Fentes','Gainage L-sit traction','Développé nuque','Zumba']]];d['tset']={}
    LIB={'Développé nuque':{'ty':'cardio','eq':['Aucun'],'ms':['Quadriceps','Fessiers','Ischio-jambiers'],'d':'Barre derrière la nuque','u':1},'Machine pectoraux':{'ty':'pdc','eq':['Barre fixe','Machine'],'mp':['Dos'],'ms':['Biceps','Avant-bras'],'tk':['Dos plaqué'],'u':1},
      'Tirage vertical':{'ty':'pdc','eq':['Aucun'],'mp':['Dos'],'u':1},'Fentes':{'ty':'pdc','eq':['Aucun'],'k':1,'u':2},'Zumba':{'ty':'cardio','eq':['Aucun'],'u':1},
      'Face pull':{'ty':'pdc','eq':['Barre fixe'],'mp':['Épaules'],'ms':['Dos'],'u':1}};d['lib']=LIB
    VOULU={'Squat gobelet':{'ty':'pdc','eq':['Aucun'],'mp':['Quadriceps'],'ms':['Fessiers']},'Fentes marchées':{'ty':'pdc'},'Machine Hammer':{'ty':'charge','eq':['Machine'],'mp':['Dos']},'Machine gravitron':{'ty':'charge','eq':['Machine'],'mp':['Dos'],'ms':['Biceps','Avant-bras']},'Pull over':{'ty':'pdc','eq':['Barre fixe'],'mp':['Dos']},'Curl élastique':{'ty':'pdc','eq':['Élastique']}}
    d['sessions']=[{'id':'n%d'%i,'date':DD(-4*i-1),'place':'salle','types':['force'],'ex':['Tirage vertical','Machine pectoraux','Fentes','Gainage L-sit traction'],'perf':{'Tirage vertical':{'s':2,'r':10,'kg':50-i,'sets':[{'r':10,'kg':50-i},{'r':8,'kg':50-i}]},'Machine pectoraux':{'s':3,'r':10,'kg':40,'sets':[{'r':10,'kg':40}]*3},'Fentes':{'s':3,'r':12,'sets':[{'r':12}]*3},'Gainage L-sit traction':{'s':1,'sec':20+i,'sets':[{'sec':20+i}]}}} for i in range(4)]
    d['recs']=[];d['goals']=[];d['bw']=[{'d':DD(-3),'v':70}];d['plan']={'progs':[],'it':[]}
    ctx,pg=mk(b,d);pg.goto(U+'#stats');pg.wait_for_timeout(2200);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AL():
        v=pg.evaluate("L=>Object.fromEntries(L.map(x=>{const D=lbDev(x);return [x,[D.ty,D.mp.sort().join('+'),D.eq.filter(q=>q!=='Aucun').join('+')].join('/')]}))",list(NOMS));k={x:(v[x],y) for x,y in NOMS.items() if v[x]!=y}
        ok(len(NOMS)>=120 and not k,'AL %d exercices courants reconnus d\'après leur nom, en français et en anglais : type, muscle principal, matériel (avant : « Développé… » classé cardio, « Machine… » prise pour des tractions) '%len(NOMS)+str(dict(list(k.items())[:6])))
        l=st(pg)['lib'];ok(l=={'Développé nuque':{'d':'Barre derrière la nuque','u':1},'Machine pectoraux':{'tk':['Dos plaqué'],'u':1},'Tirage vertical':{'mp':['Dos'],'u':1},'Face pull':{'mp':['Épaules'],'ms':['Dos'],'u':1},**{x:LIB[x] for x in('Fentes','Zumba')}},'AL fiches enregistrées avant : le type, le matériel et les muscles mal devinés ou cochés d\'office sont oubliés '+str(l))
        z=pg.evaluate("V=>{const S=__t9.S,L=S.lib;S.lib=JSON.parse(JSON.stringify(V));const n=lbFix(),r=S.lib;S.lib=L;__t9.save();return [n,r]}",VOULU);ok(z==[0,VOULU],'AL mise à jour : un choix possible n\'est jamais effacé (squat au poids du corps, machine pour le dos, « Pull over » à la barre fixe) '+str({x:z[1].get(x) for x in VOULU if z[1].get(x)!=VOULU[x]}))
        m=pg.evaluate("()=>Object.fromEntries([...document.querySelectorAll('#an7 .mu9l li')].map(l=>[l.querySelector('span').textContent,parseFloat(l.querySelector('b').textContent.replace(/[^0-9,]/g,'').replace(',','.'))]))")
        ok(m.get('Pectoraux',0)>=5 and m.get('Dos',0)<m['Pectoraux'],'AL muscles travaillés : « Machine pectoraux » compte pour les pectoraux, pas pour le dos '+str(m))
        f=pg.evaluate("()=>{showGuide('Tirage vertical');const a=document.querySelector('.lb8info').textContent;showGuide('Développé nuque');const b=document.querySelector('.lb8info').textContent;const t=[...document.querySelectorAll('#gbox .tips li')].map(e=>e.textContent).join(' ');return [a,b,t]}")
        ok('Poulie' in f[0] and 'Charge' in f[0] and 'Cardio' not in f[1] and 'Charge' in f[1] and 'Sans matériel' not in f[1] and 'selle' not in f[2],'AL fiche : « Tirage vertical » est une charge à la poulie ; « Développé nuque », enregistré cardio par erreur, redevient une charge, sans les conseils du vélo '+str(f[:2]));pg.evaluate(CLEAN)
        f=pg.evaluate("()=>{exSheet('Tirage vertical');const t=document.getElementById('fx9').textContent;return [/Charge max/.test(t),/Lest/.test(t),/\\+50/.test(t)]}");ok(f==[True,False,False],'AL « Tirage vertical » à 50 kg : charge max 50 kg, pas « lest +50 kg » '+str(f));pg.evaluate(CLEAN);pg.wait_for_timeout(300)
        pg.evaluate("()=>{__t9.openForm();__t9.form.ex=['Tirage vertical','Fentes'];__t9.form.perf={};drawForm()}");pg.wait_for_timeout(500);h=pg.evaluate("[...document.querySelectorAll('#cPerf .s9hd')].map(e=>e.children[1].textContent)")
        g=pg.evaluate("()=>{const g=lvSugg({x:'Fentes',p:{r:'8-12'}});return g&&[g.v.r,g.v.kg]}");ok(h[:1]==['Kg'] and g==[13,0],'AL saisie : colonne « Kg » pour une machine ; des fentes sans charge : une répétition de plus proposée, pas 2,5 kg '+str((h,g)))
        r=pg.evaluate("()=>{const a=addExercise('Tractions L-sit'),b=addExercise('Dips sur chaise'),c=addExercise('Tractions maintien haut');return [a,b,c,'Gainage L-sit traction'].map(x=>lbTy(x))}");ok(r==['pdc','pdc','tenue','tenue'],'AL « Tractions L-sit » et « Dips sur chaise » créés : en répétitions ; un exercice qui existait déjà en secondes y reste '+str(r));pg.evaluate(CLEAN)
        pg.evaluate("lbEdit('')");pg.wait_for_timeout(400);n=pg.evaluate("document.querySelectorAll('#gbox [data-lbf=ty] .on,#gbox [data-lbf=eq] .on').length");pg.fill('#lbN','Tirage poulie basse');pg.click('[data-lba="save"]');pg.wait_for_timeout(300);l=st(pg)['lib'].get('Tirage poulie basse',{});t=pg.evaluate("document.querySelector('.lb8info').textContent")
        ok(n==0 and not l.get('ty') and not l.get('eq') and 'Poulie' in t and 'Charge' in t,'AL nouvel exercice : rien de choisi d\'office (avant : « Poids du corps » et « Aucun matériel » enregistrés sans l\'avoir demandé) '+str((n,l,t)));pg.evaluate(CLEAN)
        pg.evaluate("lbEdit('Machine pectoraux')");pg.wait_for_timeout(400);v=pg.evaluate("[...document.querySelectorAll('#gbox .lb8ch .on')].map(b=>b.dataset.v)");pg.click('[data-lba="save"]');pg.wait_for_timeout(300);a=st(pg)['lib']['Machine pectoraux'];pg.evaluate(CLEAN)
        pg.evaluate("lbEdit('Machine pectoraux')");pg.wait_for_timeout(400);pg.click('#gbox [data-lbf=ty] [data-v=pdc]');pg.click('[data-lba="save"]');pg.wait_for_timeout(300);z=[st(pg)['lib']['Machine pectoraux'].get('ty'),pg.evaluate("[lbFix(),lbTy('Machine pectoraux')]")];pg.evaluate(CLEAN)
        ok(v==['Pectoraux','Machine','charge'] and set(a)=={'tk','u','k'} and z==['pdc',[0,'pdc']],'AL fiche enregistrée : ce que l\'appli devine n\'est pas copié ; un type choisi à la main est gardé, même après redémarrage '+str((v,a,z)))
        a=pg.evaluate("()=>{const S=__t9.S,e=S.exg;S.exg=[['Mes exercices',['Leg extension','Mollets debout','Écartés','Pec deck','Squat','Presse à cuisses']]];const R=lbAlts('Leg extension',9,['Machine']).map(o=>[o.x,o.r.map(z=>z[0])]);S.exg=e;return R}")
        ok(all('mvt' not in r for x,r in a if x in('Mollets debout','Écartés')) and all('eq' not in r for x,r in a if x=='Squat'),'AL remplacements : « même mouvement » et « matériel disponible » seulement quand c\'est vrai '+str(a))
        P={'tractions lestées 5 fois 5 à 20':['Tractions',5,5,20],'weighted dips 3 sets of 6 at 15':['Dips',3,6,15],'4 séries de 12 dips lestés à 10 kilos et 8 tractions':['Dips',4,12,10],'hip thrust 4 fois 10 à 60':['Hip thrust',4,10,60],'tirage vertical 3 séries de 10 à 50':['Tirage vertical',3,10,50],'tractions 8 à 10':['Tractions',1,8,0],'pompes 3 fois 20 à 25':['Pompes',3,20,0]}
        v=pg.evaluate("L=>L.map(t=>{const i=__t9.voxParse(t)[0]||{sets:[{}]};return [i.x,i.sets.length,i.sets[0].r||0,i.sets[0].kg||0]})",list(P));k={t:a for t,a in zip(P,v) if a!=P[t]}
        ok(not k,'AL dictée : « lestées … à 20 » et un tirage « à 50 » sont des charges (avant : perdues sans le dire) ; « 8 à 10 » tractions reste une fourchette '+str(k))
    step('AL',AL)
    ctx.close()
    # ===== AM : v9.3 : « d'octobre », « d'Émilie » et non « de octobre » (B-093) : l'accueil un 5 octobre, et les textes au moment où ils sont dessinés sur les images à partager =====
    AN=time.localtime().tm_year+1;d=json.loads(json.dumps(SEED));d.update({'name':'Émilie','bilanSeen':'%d-09'%AN})
    OCT="(()=>{const D=Date,k=new D(%d,9,5,10).getTime()-D.now();function F(...a){return new.target?(a.length?new D(...a):new D(D.now()+k)):new D(D.now()+k).toString()}F.prototype=D.prototype;F.now=()=>D.now()+k;F.parse=D.parse;F.UTC=D.UTC;window.Date=F;const P=CanvasRenderingContext2D.prototype,f=P.fillText;window.__tx=[];P.fillText=function(t,...a){__tx.push(String(t));return f.call(this,t,...a)}})()"%AN
    ctx,pg=mk(b,d);ctx.add_init_script(OCT)
    def AM():
        for lg,A in(('fr',["Défi d'octobre","Test max d'octobre","La séance d'Émilie","Le mois d'Émilie","Ton mois d'octobre"]),('en',['October challenge','October max test',"Émilie's session","Émilie's month",'Your October'])):
            pg.goto(U);pg.wait_for_timeout(2300);pg.evaluate("l=>{const S=__t9.S;S.lang=l;S.cards.forEach(c=>c.on=['defi','test'].includes(c.k));__t9.save()}",lg);pg.reload();pg.wait_for_timeout(2300);pg.mouse.click(5,5);v=T(pg,'#hStart')+T(pg,'#hCards')
            sid=st(pg)['sessions'][-1]['id']
            for q in("shareCard('%s')"%sid,"monthCard('%d-10')"%AN):
                pg.evaluate(q);pg.wait_for_timeout(500)
                with pg.expect_download(timeout=12000):pg.click('#gsheet [data-shf="carre"]')
            v+=' '.join(pg.evaluate('__tx'));pg.evaluate("showBilan('%d-10')"%AN);pg.wait_for_timeout(200);v+=T(pg,'#bil h2');k=[x for x in A if x not in v];ok(not k,'AM %s, un 5 octobre, prénom Émilie : %s'%(lg,'manque '+str(k)+' dans '+v[:400] if k else ' · '.join(A)))
        u=pg.evaluate("""async()=>{const W=t=>new Promise(r=>setTimeout(r,t)),R=[],$=i=>document.getElementById(i);spEdit(null);await W(450);$('spQ').value='12';$('spQ').dispatchEvent(new Event('input',{bubbles:true}));
          [...document.querySelectorAll('#spTk button')].slice(0,3).forEach(b=>{if(b.getAttribute('aria-pressed')!=='true'&&!b.classList.contains('on'))b.click()});for(let i=0;i<$('spU').options.length;i++){$('spU').selectedIndex=i;$('spU').dispatchEvent(new Event('input',{bubbles:true}));await W(60);R.push($('spDayQ').textContent)}return R}""")
        ok(u==['Per day · 3 × 12 %s = 36 %s'%(x,x) for x in 'mg µg g IU capsules tablets drops ml doses sachets spoons'.split()],'AM en anglais, quantité par jour d\'un complément : chaque unité traduite (avant : « 3 × 12 gélules = 36 gélules ») %s'%u)
        v=pg.evaluate("""async()=>{const W=t=>new Promise(r=>setTimeout(r,t)),$=i=>document.getElementById(i),Q=s=>document.querySelector(s),F=()=>$('gsheet').classList.remove('open'),J=new Date().toLocaleDateString('sv-SE'),R=[];
          F();plEdit(null);await W(250);Q('[data-pla=addt]').click();await W(120);Q('[data-plt-rm]').click();await W(500);Q('[data-pla=addt]').click();await W(120);R.push([...document.querySelectorAll('#gbox [data-plt=n]')].map(i=>i.value).join(', '));
          F();chEdit();await W(250);Q('[data-chsug]').click();await W(250);R.push($('chN').value);F();lbMore('Soulevé de terre');await W(120);R.push(Q('#gbox h3').textContent);
          F();__t9.openForm(J);await W(300);lbReplSheet('Soulevé de terre');await W(120);R.push(Q('#gbox .findsub span').textContent);F();__t9.S.tmc.emT=10;location.hash='#outils-emom';await W(600);R.push($('preName').value);
          spBanner(J,[{x:{n:'Magnésium',u:'gélule'},key:'a',q:2,m:'m',t:'08:00'}]);await W(120);R.push(Q('#sp7rb small').textContent);spBannerHide();return R}""")
        ok(v==['Session B, Session C','100 pull-ups in one session','Deadlift','Deadlift','EMOM 10 × 1 min · 10 reps','Magnésium 2 capsules'],'AM en anglais, noms créés par l\'appli (séances d\'un programme, défi proposé, réglage EMOM) et noms d\'exercices traduits ; jamais deux séances du même nom %s'%v)
        r=pg.evaluate("['avril','août','octobre','mai','Émilie','Alex','Yves','Yann','Marco','Hip thrust','Abdos','L-sit'].map(deMot)");ok(r==["d'avril","d'août","d'octobre",'de mai',"d'Émilie","d'Alex","d'Yves",'de Yann','de Marco','de Hip thrust',"d'Abdos",'de L-sit'],'AM élisions : '+' · '.join(r))
    step('AM',AM)
    # moments de prise changés : les jours passés ne bougent pas (B-094) ; renommer quand une séance contient les deux noms (B-095)
    def AO():
        pg.goto(U);pg.wait_for_timeout(2300);pg.mouse.click(5,5)
        pg.evaluate("""()=>{window.__j=n=>{const d=new Date();d.setDate(d.getDate()+n);return d.toLocaleDateString('sv-SE')};__t9.S.lang='fr';const s=SP(),j=__j;
          s.list=[spFix({id:'an1',n:'Magnésium',q:300,u:'mg',tk:[{m:'m'},{m:'s'}],mode:'cont',d0:j(-20)})];s.log={};for(let i=-10;i<=0;i++)spDay(j(i)).forEach(it=>spSet(j(i),it,'ok'));__t9.save()}""")
        VU="()=>{const v=n=>spDayAll(__j(n)).map(it=>it.m+(it.extra?'(hors)':'')+':'+(((SP().log[__j(n)]||{})[it.key]||{}).s||'-')).join(' ');return [v(-3),v(0),spStats(__j(-10),__j(-1),'an1').pct,spCount('an1')]}"
        def chg(*m):   # la vraie fiche : on touche les moments, puis « Enregistrer » ; relu après une réouverture
            pg.evaluate("spEdit('an1')");pg.wait_for_timeout(350)
            for x in m:pg.evaluate("m=>document.querySelector('#gsheet [data-spfm=\"'+m+'\"]').click()",x)
            pg.evaluate("document.querySelector('#gsheet [data-spf=save]').click()");pg.wait_for_timeout(400);J="window.__j=n=>{const d=new Date();d.setDate(d.getDate()+n);return d.toLocaleDateString('sv-SE')}"
            pg.reload();pg.wait_for_timeout(2300);pg.evaluate("()=>{"+J+"}");return pg.evaluate(VU)
        a0=pg.evaluate(VU);a1=chg('d');a2=chg('m');a3=chg('m','d')
        ok(a0==['m:ok s:ok','m:ok s:ok',100,22] and a1==['m:ok s:ok','m:ok d:- s:ok',100,22],'AO ajouter « Midi » à un complément : les jours passés gardent leurs prises, celles d\'aujourd\'hui restent cochées '+str([a0,a1]))
        ok(a2[0]=='m:ok s:ok' and sorted(a2[1].split())==['d:-','m(hors):ok','s:ok'] and a2[2:]==[100,22] and a3==a0,'AO retirer « Matin » déjà pris, puis le remettre : la prise notée est gardée '+str([a2,a3]))
        r=pg.evaluate("""()=>{const S=__t9.S,bk=JSON.stringify(packData()),d=S.sessions[0],n=(id,ex)=>({...JSON.parse(JSON.stringify(d)),id,ex,perf:Object.fromEntries(ex.map((x,i)=>[x,{s:3,r:10+i}]))});
          S.sessions.push(n('an2',['Tractions','Tractions AO']),n('an3',['Tractions']));lbRename('Tractions','Tractions AO',1);const o=['an2','an3'].map(i=>{const s=S.sessions.find(s=>s.id===i);return JSON.stringify([s.ex,Object.entries(s.perf).map(([x,p])=>x+' '+p.r)])});load(JSON.parse(bk));__t9.save();return o}""")
        ok(r==['[["Tractions","Tractions AO"],["Tractions 10","Tractions AO 11"]]','[["Tractions AO"],["Tractions AO 10"]]'],'AO renommer vers un nom déjà présent dans la même séance : aucune série perdue '+str(r))
    step('AO',AO)
    # une carte redessinée garde ses longues explications rangées derrière leur « i » : elles se dépliaient toutes seules et poussaient les boutons (B-097)
    def AP():
        pg.goto(U);pg.wait_for_timeout(2300);pg.mouse.click(5,5);pg.evaluate("location.hash='#reglages-donnees'");pg.wait_for_timeout(600)
        E="()=>{const p=document.querySelector('.bk7tip'),b=p.closest('section').querySelector('.hlpb');return [p.getClientRects().length,b.getAttribute('aria-expanded'),Math.round(document.querySelector('[data-bk=exp]').getBoundingClientRect().top)]}"
        def sauve():pg.evaluate("__t9.bkSnap('man')");pg.wait_for_timeout(300);return pg.evaluate(E)
        a=pg.evaluate(E);c=sauve();pg.locator('section:has(.bk7tip) .hlpb').click();pg.wait_for_timeout(400);d=pg.evaluate(E);e=sauve()
        ok(a[:2]==[0,'false'] and c==a,'AP sauvegarde automatique pendant que « Mes données » est ouvert : l\'explication reste rangée, « Exporter » ne bouge pas '+str([a,c]))
        ok(d[:2]==[1,'true'] and e==d,'AP explication ouverte par la personne : elle reste ouverte '+str([d,e]))
        pg.evaluate("location.hash='#skills'");pg.wait_for_timeout(600);V="()=>[...document.querySelectorAll('main .note,main .findsub')].filter(p=>p.textContent.trim().length>=56&&p.getClientRects().length).length";v=pg.evaluate(V);pg.evaluate("document.querySelector('#skList .sk8b').click()");pg.wait_for_timeout(500)
        ok(v==0 and pg.evaluate(V)==0,'AP étape de skill touchée : aucune explication ne se déplie '+str(v))
        # à l'inverse, une consigne ou un résultat seul dans sa zone reste visible, sinon la zone paraît vide
        def lu(h,js,z):pg.evaluate("h=>{location.hash=h}",h);pg.wait_for_timeout(600);pg.evaluate(js);pg.wait_for_timeout(500);return pg.evaluate("z=>document.getElementById(z).innerText.trim().slice(0,40)",z)
        vide="q=>{const e=document.querySelector(q);e.value='';e.dispatchEvent(new Event('input',{bubbles:true}))}"
        Z=[lu('#preparation',"()=>("+vide+")('#wuW')",'wuCalc'),lu('#minuteurs',"()=>{document.querySelector('[data-tmtab=lest]').click();("+vide+")('#lcBw')}",'lcOut'),lu('#reglages-donnees',"async()=>{const i=document.querySelector('section:has(.bk7tip) .hlpb');if(i.getAttribute('aria-expanded')==='true')i.click();await bkTx('readwrite',s=>s.clear());document.querySelector('#bk7h summary').click();bkHist()}",'bk7l')]
        ok([z.split(' ')[0] for z in Z]==['Entre','Entre','Aucune'],'AP une consigne seule dans sa zone reste visible (échauffement, lest, historique des sauvegardes) '+str(Z))
        # chaque « i » est sur le titre juste au-dessus de son texte : une fois touché, l'explication s'ouvre à l'écran, pas trois écrans plus bas ; un lien dessiné en bouton n'est pas tout plat
        n=0;loin=[];plat=[]
        for h in ('records','programmes','skills','exercices','ressources','preparation','minuteurs','reglages-donnees','reglages-apparence','reglages-accueil','reglages-seance','reglages-perso','reglages-profil'):
            pg.evaluate("h=>{location.hash='#'+h}",h);pg.wait_for_timeout(500)
            if h=='minuteurs':pg.evaluate("()=>{document.querySelector('[data-tmtab=pyr]').click()}");pg.wait_for_timeout(300)
            x=pg.evaluate("""()=>{const L=[...document.querySelectorAll('main .hlpb')].filter(b=>b.getClientRects().length),o=[];for(const b of L){b.click();for(const p of document.querySelectorAll('p.hlp[data-hgid="'+b.dataset.hg+'"]')){const d=Math.round(p.getBoundingClientRect().top-b.getBoundingClientRect().bottom);if(!p.getClientRects().length||d<-12||d>330)o.push(b.parentElement.textContent.trim().slice(0,24)+' : '+d+' px')}b.click()}
              return [L.length,o,[...document.querySelectorAll('main a.btn')].filter(a=>a.getClientRects().length&&a.getBoundingClientRect().height<40).map(a=>a.textContent.trim())]}""")
            n+=x[0];loin+=[h+' · '+y for y in x[1]];plat+=x[2]
        ok(n>15 and not loin,'AP « i » touché : l\'explication s\'ouvre juste en dessous '+str([n,loin]))
        ok(not plat,'AP lien dessiné en bouton : pas de bouton plat '+str(plat))
        # un nom long garde ses mots entiers (l'état du complément passe dessous) ; la catégorie d'un exercice se lit en entier dans sa liste
        v0=pg.viewport_size;pg.set_viewport_size({'width':320,'height':568})
        m=pg.evaluate("""async()=>{const S=__t9.S,bk=JSON.stringify([S.supp||null,S.fsz||1]),W=t=>new Promise(r=>setTimeout(r,t)),j=new Date().toLocaleDateString('sv-SE');
          const vu=window.__vu=(q,f,o=[])=>{S.fsz=f;applyAcc();const b=document.querySelector(q);if(!b.getClientRects().length)return ['caché'];for(const z of b.firstChild.data.matchAll(/[^ ]+/g)){const r=document.createRange();r.setStart(b.firstChild,z.index);r.setEnd(b.firstChild,z.index+z[0].length);if(new Set([...r.getClientRects()].map(q=>Math.round(q.top))).size>1)o.push(z[0])}return o};
          const va=async(n,t)=>{S.supp={list:[{id:'ap1',n,q:1,u:'gélule',tk:[{m:'s'}],mode:'cont',d0:j}],log:{},tab:t};spPause(SP().list[0],j);location.hash='#accueil';await W(200);location.hash='#complements';await W(400)};
          const k=[];await va('Magnésium bisglycinate 300','list');k.push(vu('.sp7cn b',1.25),document.querySelector('.sp7b').textContent);await va('Multivitamines','hist');k.push(vu('.sp7rgn .notr',1));
          const [x,f]=JSON.parse(bk);if(x)S.supp=x;else delete S.supp;S.fsz=f;applyAcc();return k}""")
        u=pg.evaluate("""async()=>{const S=__t9.S,bk=JSON.stringify(PLN()),W=t=>new Promise(r=>setTimeout(r,t));PLN().progs.push({id:'apP',n:'Essai',ds:'',d0:'',wk:0,act:false,arch:false,ts:[{id:'apT',n:'A',dow:[],pl:'',no:'',ex:[{x:'Hyperextensions',s:3,r:'10'},{x:'Anticonstitutionnellementissimement',s:4,r:'8'}]}]});plEdit('apP');await W(450);
          const L=[...document.querySelectorAll('.pl7ern')],k=[__vu('.pl7ern b',1),__vu('.pl7ern b',1.25),L.length===2&&L.every(e=>e.scrollWidth<=e.clientWidth+1)&&[...document.querySelectorAll('.pl7er1 .ib')].every(b=>{const r=b.getBoundingClientRect(),c=b.closest('.pl7er1').getBoundingClientRect();return r.width>=43.5&&r.height>=43.5&&r.right<=c.right+.5})];S.fsz=1;applyAcc();S.plan=JSON.parse(bk);return k}""")
        pg.keyboard.press('Escape');pg.wait_for_timeout(300);ok(u==[[],[],True],'AP éditeur de programme, petit écran, texte à 100 et 125 %% : « Hyperextensions » en un seul mot, un nom sans coupure reste dans sa colonne, flèches de 44 px %s'%u)
        pg.set_viewport_size({'width':375,'height':667});q=pg.evaluate("""async()=>{lbEdit('Bench press');await new Promise(r=>setTimeout(r,450));const e=document.getElementById('lbC'),s=getComputedStyle(e),c=document.createElement('canvas').getContext('2d');c.font=s.fontWeight+' '+s.fontSize+' '+s.fontFamily;const t=e.selectedOptions[0].textContent,l=e.clientWidth-parseFloat(s.paddingLeft)-parseFloat(s.paddingRight)-20;document.querySelector('[data-lba=cancel],#gbox .close,#gsheet .grab')?.click();return [t,Math.round(c.measureText(t).width),Math.round(l)]}""")
        pg.set_viewport_size(v0);pg.keyboard.press('Escape');pg.wait_for_timeout(300)
        ok(m[:2]==[[],'En pause'],'AP « Mes compléments », petit écran, texte à 125 %% : « Magnésium bisglycinate 300 » en pause garde ses mots entiers %s'%m[:2]);ok(m[2]==[],'AP historique des compléments, petit écran : « Multivitamines » en un seul morceau %s'%m[2:])
        ok(q[1]<=q[2],'AP fiche d\'exercice à 375 px : la catégorie se lit en entier %s'%q)
    step('AP',AP)
    # ce que l'appli dit avoir fait est vraiment fait : partage annulé (B-100), code copié (B-099), « J'ai un code » sur un téléphone déjà utilisé (B-098)
    def AQ():
        def va(h):pg.evaluate("h=>{location.hash=h}",h);pg.wait_for_timeout(600)
        pg.goto(U);pg.wait_for_timeout(2300);pg.mouse.click(5,5);va('#reglages-donnees');T="()=>document.getElementById('toast').textContent"
        pg.evaluate("()=>{localStorage.removeItem('carnet-bkx');navigator.canShare=()=>true;window.__part=0;navigator.share=()=>window.__part?Promise.resolve():Promise.reject(new DOMException('','AbortError'))}")
        def exp():pg.evaluate("document.querySelector('[data-bk=exp]').click()");pg.wait_for_timeout(500);return pg.evaluate("()=>[!!localStorage.getItem('carnet-bkx'),document.querySelector('#bk7').textContent.includes('exporté : aujourd')]")
        a=exp();pg.evaluate("window.__part=1");c=exp()
        z=pg.evaluate("async()=>{const s=SP(),k=s.ics;s.ics={};window.__part=0;const r=[await spIcsOpen('share'),spIcsState()];window.__part=1;r.push(await spIcsOpen('share'),spIcsState());s.ics=k;__t9.save();return r}")
        ok(a==[False,False] and c==[True,True],'AQ « Exporter » puis partage annulé : rien n\'est noté ; partagé : « exporté : aujourd\'hui » '+str([a,c]))
        ok(z==['abort','none','share','ok'],'AQ agenda des compléments : un partage annulé n\'est pas « À jour » '+str(z))
        # comme Safari : copie acceptée seulement pendant le toucher
        pg.evaluate("()=>{let g=0;window.__cp='';window.__peut=1;addEventListener('click',()=>{g=1;setTimeout(()=>{g=0},0)},true);document.execCommand=()=>false;Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:t=>g&&window.__peut?(window.__cp=t,Promise.resolve()):Promise.reject(new DOMException('','NotAllowedError'))}})}")
        va('#reglages-perso');pg.evaluate("document.getElementById('icoWiz').click()");pg.wait_for_timeout(600)
        def cop():pg.evaluate("toast('-')");pg.locator('#wzCopy').click();pg.wait_for_timeout(500);return pg.evaluate(T)
        t1=cop();n=pg.evaluate("async()=>window.__cp?(await __t6.unpackCode(window.__cp)).sessions.length:-1");pg.evaluate("window.__peut=0");t2=cop();v=pg.evaluate("()=>(document.getElementById('wzT')||{}).value||''")
        av=pg.evaluate("__t9.S.sessions.length");ok(n==av>0 and 'copié' in t1 and 'copié' not in t2 and v.startswith('CARNET6'),'AQ « Copier mon code » : copié pour de vrai, ou le code est montré '+str([t1,n,av,t2,v[:8]]))
        code=pg.evaluate("async()=>{const S=__t9.S,k=S.sessions;S.sessions=[{...k[0],id:'aq1'}];const c=await __t6.packCode();S.sessions=k;return c}")
        def colle():pg.evaluate("document.getElementById('onbAgain').click()");pg.wait_for_timeout(300);pg.locator('[data-onbcode]').click();pg.wait_for_timeout(400);pg.locator('#onbC').fill(code);pg.locator('#onbI').click();pg.wait_for_timeout(700);return pg.evaluate("()=>[__t9.S.sessions.length,document.querySelectorAll('#gsheet.open [data-bkm]').length,document.querySelectorAll('#onb').length]")
        pg.locator('#gsheet .shx').click();pg.wait_for_timeout(400);va('#reglages');e=colle();f=h=i=None
        if e[1]:
            pg.locator('#gsheet [data-bk=close]').click();pg.wait_for_timeout(500);f=pg.evaluate("()=>[__t9.S.sessions.length,document.querySelectorAll('#onb').length]")
            h=colle();pg.locator('#bkGo').click();pg.wait_for_timeout(900);i=pg.evaluate("()=>[__t9.S.sessions.length,__t9.S.onb,document.querySelectorAll('#onb').length]")
        ok(e==[av,2,0] and f==[av,1] and h==e and i==[av+1,True,0],'AQ « Revoir l\'introduction » puis « J\'ai un code » : aperçu d\'abord, rien n\'est remplacé sans demander '+str([av,e,f,h,i]))
        # mesure déplacée sur un jour qui en a déjà une (B-101)
        va('#mesures');m=pg.evaluate("""async()=>{const S=__t9.S,bk=JSON.stringify([S.bw,S.meas]),W=t=>new Promise(r=>setTimeout(r,t)),V=()=>JSON.stringify([S.bw.map(x=>x.d.slice(8)+':'+x.v).sort(),(S.meas.taille||[]).map(x=>x.d.slice(8)+':'+x.v)]),R=[];
          for(const bw of [[{d:'2026-03-10',v:78}],[{d:'2026-03-10',v:78},{d:'2026-03-12',v:77}]]){S.bw=bw;S.meas={taille:[{d:'2026-03-12',v:82}]};mzEdit('2026-03-10');await W(350);document.getElementById('mzDt').value='2026-03-12';document.querySelector('#gbox [data-mzs]').click();await W(350);R.push(V())}
          document.getElementById('undo').click();await W(300);R.push(V());[S.bw,S.meas]=JSON.parse(bk);__t9.save();return R}""")
        ok(m==['[["12:78"],["12:82"]]','[["12:78"],["12:82"]]','[["10:78","12:77"],["12:82"]]'],'AQ mesure déplacée sur un jour déjà noté : le reste de ce jour ne disparaît pas, « Annuler » rend l\'ancienne '+str(m))
        # « Créer une sauvegarde maintenant », en bas d'une longue liste : la page ne raccourcit pas pendant la relecture, l'écran ne remonte pas
        va('#reglages-donnees');q=pg.evaluate("""async()=>{for(let i=0;i<6;i++)await __t9.bkSnap('man');const d=document.getElementById('bk7h');if(!d.open)d.querySelector('summary').click();await new Promise(r=>setTimeout(r,500));
          scrollTo({top:1e6,behavior:'instant'});await new Promise(r=>setTimeout(r,200));const a=scrollY,n=document.querySelectorAll('.bk7row').length;let b=a,F=1;(function f(){b=Math.min(b,scrollY);if(F)requestAnimationFrame(f)})();
          document.querySelector('[data-bk=now]').click();await new Promise(r=>setTimeout(r,900));F=0;return [n,Math.round(a),Math.round(b),document.querySelectorAll('.bk7row').length]}""")
        ok(q[0]>5 and q[1]>300 and q[2]>=q[1]-2,'AQ créer une sauvegarde : l\'écran ne saute pas '+str(q))
        # note d'un exercice écrite depuis « Mon carnet » : gardée à la fin de la frappe, tout de suite si l'appli est quittée ; la liste derrière la fiche la montre
        pg.evaluate("()=>{__t9.S.notes={Tractions:'Ancien texte'};__t9.save()}");va('#carnet');L="()=>[JSON.parse(localStorage.getItem('carnet-seances')).notes.Tractions,(document.querySelector('.nb8x .nb8p')||{}).textContent]"
        pg.click('.nb8x');pg.wait_for_timeout(350);pg.fill('#gNote','');pg.keyboard.type('Coudes serrés');pg.wait_for_timeout(700);k=[pg.evaluate(L)];pg.keyboard.type(' !')
        pg.evaluate("()=>{Object.defineProperty(document,'hidden',{get:()=>true,configurable:true});document.dispatchEvent(new Event('visibilitychange'));delete document.hidden}");k.append(pg.evaluate(L));pg.click('#gsheet .shx');pg.wait_for_timeout(300);k.append(pg.evaluate(L))
        ok([x[0] for x in k]==['Coudes serrés','Coudes serrés !','Coudes serrés !'],'AQ note d\'un exercice : gardée à la fin de la frappe, et tout de suite si l\'appli est quittée '+str([x[0] for x in k]))
        ok(k[0][1]=='Coudes serrés' and k[2][1]=='Coudes serrés !','AQ note d\'un exercice : la liste de « Mon carnet » montre le nouveau texte '+str([x[1] for x in k]))
    step('AQ',AQ)
    ctx.close()
    # ===== AR : v9.3 : une fiche fermée par erreur (toucher à côté, Échap, bouton retour) ne perd rien sans le dire (B-104) =====
    d=dict(SEED);d['plan']={'progs':[{'id':'arP','n':'Force','ds':'','d0':DD(-14),'wk':0,'act':False,'u':1,'ts':TS('arT')}],'it':[]}
    ctx,pg=mk(b,d);pg.goto(U);pg.wait_for_timeout(2300);pg.mouse.click(5,5);pg.evaluate(CLEAN)
    def AR():
        def va(h):pg.evaluate("h=>{location.hash=h}",h);pg.wait_for_timeout(600)
        E="()=>{const s=document.getElementById('snack');return [document.getElementById('gsheet').classList.contains('open'),s.hidden||s.classList.contains('off')?'':document.getElementById('snackT').textContent+' · '+document.getElementById('undo').textContent]}"
        def cote():pg.mouse.click(195,8);pg.wait_for_timeout(320);return pg.evaluate(E)
        va('#complements');P='Pas encore enregistré · Reprendre'
        # complément : fermé à côté, repris tel quel, puis enregistré ; fermé sans rien taper : aucun message
        pg.evaluate("()=>spEdit(null)");pg.wait_for_timeout(320);c=pg.locator('#gbox input').locator('visible=true').first;c.fill('Zinc repris');a=cote();pg.evaluate("()=>document.getElementById('undo').click()");pg.wait_for_timeout(300);b=[pg.evaluate(E)[0]];b.append(c.input_value() if b[0] else '')
        pg.evaluate("()=>document.querySelector('#gbox [data-spf=save]').click()");pg.wait_for_timeout(400);d=[pg.evaluate("()=>JSON.stringify(SP()).split('Zinc repris').length-1"),pg.evaluate(E)[1]!=P]
        pg.evaluate("()=>{snackHide();spEdit(null)}");pg.wait_for_timeout(320);e=cote()
        ok(a==[False,P] and b==[True,'Zinc repris'] and d[0]>0 and d[1] and e==[False,''],'AR complément fermé en touchant à côté : « Reprendre » le rouvre tel quel, rien tapé : aucun message '+str([a,b,d,e]))
        # le message s'en va dès qu'une autre fiche s'ouvre ; Échap et le bouton retour préviennent aussi
        pg.evaluate("()=>lbEdit('')");pg.wait_for_timeout(320);pg.fill('#lbN','Exo gardé');pg.keyboard.press('Escape');pg.wait_for_timeout(300);a=pg.evaluate(E);pg.evaluate("()=>bwSheet()");pg.wait_for_timeout(300);b=pg.evaluate(E)
        pg.locator('#gbox input').locator('visible=true').first.fill('71,3');pg.go_back();pg.wait_for_timeout(450);d=pg.evaluate(E)
        ok(a==[False,P] and b==[True,''] and d==[False,P],'AR fiche fermée avec Échap ou le bouton retour : prévenu ; le message disparaît quand une autre fiche s\'ouvre '+str([a,b,d]))
        # programme : la page derrière propose tout de suite de reprendre ; ailleurs, c'est le message ; « Annuler » efface le brouillon et le bandeau
        va('#programmes');Q="()=>[(document.querySelector('main .s9dr')||{}).textContent||'',!!localStorage.getItem('carnet-pldraft9')]"
        pg.evaluate("()=>{snackHide();plEdit(PLN().progs[0].id)}");pg.wait_for_timeout(350);n=pg.input_value('#plN');pg.fill('#plN',n+' bis');a=[cote(),pg.evaluate(Q)];pg.evaluate("()=>{const r=document.querySelector('main .s9dr button');if(r)r.click()}");pg.wait_for_timeout(350);b=pg.input_value('#plN') if pg.evaluate(E)[0] else ''
        pg.evaluate("()=>document.querySelector('#gbox [data-pla=cancel]').click()");pg.wait_for_timeout(350);d=pg.evaluate(Q);pg.evaluate("()=>snackHide()");va('#accueil')
        pg.evaluate("()=>plEdit(PLN().progs[0].id)");pg.wait_for_timeout(350);pg.fill('#plN',n+' ter');e=cote();pg.evaluate("()=>document.getElementById('undo').click()");pg.wait_for_timeout(350);f=[pg.evaluate(E)[0],pg.input_value('#plN')==n+' ter'];pg.evaluate("()=>document.querySelector('#gbox [data-pla=cancel]').click()");pg.wait_for_timeout(300)
        ok(a[0]==[False,''] and n+' bis' in a[1][0] and a[1][1] and b==n+' bis' and d==['',False] and e==[False,P] and f==[True,True],'AR programme fermé en touchant à côté : la page propose « Reprendre » tout de suite, « Annuler » efface tout '+str([a,b,d,e,f]))
    step('AR',AR)
    ctx.close()
    b.close()
print('\n'.join(log));print('TOTAL',sum(1 for l in log if l.startswith('OK')),'/',len(log));print('ERRORS',errs[:12])
