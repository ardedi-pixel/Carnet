# 9.2.1 : test max du mois (saisie gardée) et dictée d'une séance, avec un faux micro (Chromium simulé). Environ 40 s.
import json,sys,os,datetime as dt
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True)
U=os.environ.get('CARNET','http://127.0.0.1:8768/');L=[]
def ok(c,m,d=''):L.append(bool(c));print(('OK   ' if c else 'FAIL ')+m+('' if c or d=='' else ' : '+str(d)))
S=json.load(open('../../seed.json'));S.update(musSeen=2,bilanSeen=(dt.date.today().replace(day=1)-dt.timedelta(days=1)).isoformat()[:7],tests={})
FAKE='''window.__sr=[];window.SpeechRecognition=class{constructor(){__sr.push(this)}start(){this.st=1;if(!window.__muet)setTimeout(()=>this.onstart&&this.onstart(),20)}stop(){this.st=0;const f=this.onend;setTimeout(()=>f&&f(),20)}abort(){this.st=0}};
window.__dis=L=>{const r=__sr[__sr.length-1];r.onresult&&r.onresult({results:L.map(t=>[{transcript:t}])})};window.__fin=()=>{const r=__sr[__sr.length-1];r.st=0;r.onend&&r.onend()};window.__err=e=>{const r=__sr[__sr.length-1];r.onerror&&r.onerror({error:e});r.onend&&r.onend()};'''
NOSR='delete window.SpeechRecognition;delete window.webkitSpeechRecognition;'
def opn(b,sr=1,w=390,h=844,**k):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,locale='en-GB' if k.get('lang')=='en' else 'fr-BE',device_scale_factor=1,**({'user_agent':k.pop('ua')} if k.get('ua') else {}))
    c.add_init_script((FAKE if sr else NOSR)+'window.__noSum9=1;if(!sessionStorage.getItem("seeded")){localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(dict(S,**k)))+');["carnet-info","carnet-inst","carnet-bkn"].forEach(x=>localStorage.setItem(x,"1"));sessionStorage.setItem("seeded",1)}')
    g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));g.goto(U);g.wait_for_timeout(2300);return c,g
def form(g):g.evaluate('__t9.openForm()');g.wait_for_timeout(400);g.locator('#s9vox').scroll_into_view_if_needed();g.tap('#s9vox');g.wait_for_timeout(450)
def testmax(b):
    # v9.3 : toucher une case montre la courbe sans jamais ouvrir le clavier ; on ne tape qu'après « Noter » ou « Modifier »
    av=(dt.date.today().replace(day=1)-dt.timedelta(days=1)).isoformat()[:7];c,g=opn(b,tests={av:{'Tractions':12,'Pompes':45,'Dips':22}});g.goto(U+'#records');g.wait_for_timeout(700)
    clav=lambda:g.evaluate("/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)");val=lambda:g.evaluate("[...document.querySelectorAll('[data-tst]')].map(i=>i.value)")
    ok(g.locator('[data-tstv]').count()==3 and g.locator('#tstBox .seg').count()==0 and g.locator('[data-tst]').count()==0,'test max : une seule rangée de noms, aucun champ avant de vouloir noter')
    for x in('Pompes','Dips','Tractions'):
        g.tap('[data-tstv=%s]'%x);g.wait_for_timeout(120);ok(not clav() and g.get_attribute('[data-tstv=%s]'%x,'aria-pressed')=='true','test max : toucher %s ne sort pas le clavier'%x)
    g.tap('[data-tsta=ed]');g.wait_for_timeout(150);ok(clav() and g.locator('[data-tst]').count()==3,'test max : « Noter » ouvre les trois champs')
    g.evaluate("(v=>document.querySelectorAll('[data-tst]').forEach((i,k)=>{i.value=v[k];i.dispatchEvent(new Event('input',{bubbles:true}))}))(['13','50','25'])")
    for x in('Pompes','Dips','Tractions'):
        g.tap('[data-tst=%s]'%x);g.wait_for_timeout(80);ok(val()==['13','50','25'],'test max : saisie gardée en touchant '+x,val())
    g.reload();g.wait_for_timeout(2300);ok(val()==['13','50','25'],'test max : gardée après un rechargement',val())
    g.evaluate("document.querySelector('[data-tst]').value='';document.querySelector('[data-tst]').dispatchEvent(new Event('input',{bubbles:true}));renderTests()");ok(val()[0]=='','test max : un champ vidé reste vide',val())
    g.fill('[data-tst=Tractions]','14');g.tap('#tstSave');g.wait_for_timeout(500);g.evaluate("document.querySelectorAll('#boom').forEach(e=>e.classList.remove('on'))")
    ok(g.evaluate("k=>__t9.S.tests[k]",dt.date.today().isoformat()[:7])=={'Tractions':14,'Pompes':50,'Dips':25},'test max : enregistré',g.evaluate("__t9.S.tests"))
    g.evaluate("document.querySelector('[data-tstv=Dips]').click()");g.wait_for_timeout(200);ok(not clav() and g.locator('#cTst').is_visible() and g.evaluate("document.getElementById('cTst')._g.P.map(p=>p.v)")==[22,25],'test max : la courbe des dips a les deux tests');g.locator('#tstBox').screenshot(path='out/tst.png')
    ok('25' in g.inner_text('[data-tstv=Dips] b') and '+3' in g.inner_text('[data-tstv=Dips] small'),'test max : dernier résultat et écart',g.inner_text('[data-tstv=Dips]'))
    ok(g.evaluate("sessionStorage.getItem('carnet-tst')")is None,'test max : brouillon oublié après enregistrement');ok(not g.er,'test max : aucune erreur',g.er);c.close()
def dictee(b):
    c,g=opn(b);form(g);ok(g.locator('#vxB').is_visible() and g.locator('#vxOk').is_disabled(),'dictée : panneau ouvert, rien à ajouter')
    g.screenshot(path='out/vx1.png');g.tap('#vxB');g.wait_for_timeout(100);ok('écoute' in g.inner_text('#vxM'),'dictée : « J\'écoute… »',g.inner_text('#vxM'))
    ok(g.evaluate("[__sr[0].lang,__sr[0].continuous,__sr[0].interimResults]")==['fr-BE',True,True],'dictée : langue et mode',g.evaluate("[__sr[0].lang,__sr[0].continuous]"))
    g.evaluate("__dis(['4 séries de 12'])");g.wait_for_timeout(60);g.evaluate("__dis(['4 séries de 12 dips à 10 kilos ensuite','tractions 8 8 7 et 50 pompes'])");g.wait_for_timeout(100)
    ok(g.locator('.vxr').count()==3,'dictée : 3 exercices en direct',g.inner_text('#vxL'));g.screenshot(path='out/vx2.png')
    g.evaluate("__fin()");g.wait_for_timeout(150);ok(g.evaluate("__sr.length")==2,'dictée : une pause ne coupe pas l\'écoute')
    g.evaluate("__dis(['puis tirage menton 3 séries de 10 à 20 kilos'])");g.wait_for_timeout(100);ok(g.locator('.vxr').count()==4 and g.locator('.vxr em').count()==1,'dictée : suite ajoutée, exercice « nouveau » signalé',g.inner_text('#vxL'))
    n0=g.evaluate("__t9.S.exg.flatMap(g=>g[1]||g.x||[]).length");g.tap('#vxB');g.wait_for_timeout(100);ok(g.evaluate("__sr[1].st")==0,'dictée : « Arrêter » coupe le micro')
    g.tap('.vxr:nth-child(3) .vxk');g.wait_for_timeout(60);ok('(3)' in g.inner_text('#vxOk'),'dictée : un exercice décoché',g.inner_text('#vxOk'));g.screenshot(path='out/vx3.png')
    ok(g.evaluate("__t9.S.exg.flatMap(g=>g[1]||g.x||[]).length")==n0 and g.evaluate("__t9.form.ex.length")==0,'dictée : rien n\'est créé avant l\'ajout')
    g.tap('#vxOk');g.wait_for_timeout(700);F=g.evaluate("({ex:__t9.form.ex,d:__t9.form.perf.Dips.sets,t:__t9.form.perf.Tractions.sets,m:__t9.form.perf['Tirage menton'].sets})")
    ok(F['ex']==['Dips','Tractions','Tirage menton'],'dictée : ordre gardé',F['ex']);ok([z['r'] for z in F['d']]==[12]*4 and F['d'][0]['kg']==10 and [z['r'] for z in F['t']]==[8,8,7] and F['m'][2]['kg']==20,'dictée : séries, répétitions, charges',F)
    ok(g.evaluate("JSON.stringify(__t9.S.exg).includes('Tirage menton')"),'dictée : nouvel exercice dans la liste');g.screenshot(path='out/vx4.png')
    g.tap('#undo');g.wait_for_timeout(300);ok(g.evaluate("__t9.form.ex.length")==0 and not g.evaluate("JSON.stringify(__t9.S.exg).includes('Tirage menton')"),'dictée : « Annuler » remet tout')
    # rajout par-dessus une saisie, puis enregistrement
    g.evaluate("__t9.form.ex.push('Dips');__t9.form.perf.Dips={sets:[{r:20}]};__t9.drawForm&&__t9.drawForm()");g.tap('#s9vox');g.wait_for_timeout(300)
    g.fill('#vxT','dips 15 et 12, dead hang 1 minute 30, emom 10 minutes 8 pompes par minute');g.wait_for_timeout(80);g.screenshot(path='out/vx5.png');g.tap('#vxOk');g.wait_for_timeout(600)
    ok(g.evaluate("__t9.form.perf.Dips.sets.map(z=>z.r)")==[20,15,12],'texte : séries ajoutées après celles déjà saisies',g.evaluate("__t9.form.perf.Dips"))
    g.evaluate("document.querySelector('#cPl [data-place],#cPl button').click()");g.wait_for_timeout(200);n=g.evaluate("__t9.S.sessions.length");g.locator('#ok').scroll_into_view_if_needed();g.tap('#ok');g.wait_for_timeout(1200)
    P=g.evaluate("(__t9.S.sessions[__t9.S.sessions.length-1]||{}).perf");ok(g.evaluate("__t9.S.sessions.length")==n+1,'séance enregistrée')
    ok(P and [z['r'] for z in P['Dips']['sets']]==[20,15,12] and P['Dead hang']['sets'][0]['sec']==90 and P['Pompes'].get('fm')=='emom' and P['Pompes']['em']['tot']==80,'séance : dips, tenue de 90 s, EMOM de 80',P);ok(not g.er,'dictée : aucune erreur',g.er);c.close()
def pannes(b):
    c,g=opn(b);form(g)
    for e,m in(('not-allowed','Micro non autorisé'),('network','Pas de réseau'),('service-not-allowed','ne marche pas ici'),('no-speech','rien entendu')):
        g.tap('#vxB');g.wait_for_timeout(60);g.evaluate("e=>__err(e)",e);g.wait_for_timeout(80);ok(m in g.inner_text('#vxM') and g.get_attribute('#vxB','aria-pressed')=='false','panne : '+e,g.inner_text('#vxM'))
    g.tap('#vxB');g.wait_for_timeout(60);g.evaluate("__dis(['dips 12'])");g.evaluate("__fin()");g.wait_for_timeout(60);g.evaluate("__err('not-allowed')");g.wait_for_timeout(80);ok(g.inner_text('#vxM')=='' and g.input_value('#vxT')=='dips 12' and g.get_attribute('#vxB','aria-pressed')=='false','reprise refusée après un texte : arrêt sans message, texte gardé',g.inner_text('#vxM'))
    g.screenshot(path='out/vx6.png');g.tap('#vxB');g.wait_for_timeout(60);g.locator('[data-vx="close"]').tap();g.wait_for_timeout(100);ok(g.evaluate("__sr[__sr.length-1].st")==0,'fermer le panneau coupe le micro')
    g.evaluate('window.__muet=1');g.tap('#s9vox');g.wait_for_timeout(300);g.tap('#vxB');g.wait_for_timeout(9300);ok('ne marche pas ici' in g.inner_text('#vxM'),'panne : micro muet, message après 9 s',g.inner_text('#vxM'));ok(not g.er,'pannes : aucune erreur',g.er);c.close()
def silence(b):
    c,g=opn(b);form(g);g.tap('#vxB');g.wait_for_timeout(20400);ok('rien entendu' in g.inner_text('#vxM') and g.get_attribute('#vxB','aria-pressed')=='false' and g.evaluate('__sr[0].st')==0,'20 s de silence : micro coupé, message',g.inner_text('#vxM'));c.close()
def sans(b):
    c,g=opn(b,0,375,667);form(g);ok(not g.locator('#vxB').is_visible() and 'micro de ton clavier' in g.inner_text('#vxM'),'sans micro du navigateur : clavier proposé',g.inner_text('#vxM'))
    g.fill('#vxT','dips aux anneaux 4 fois 8');g.wait_for_timeout(80);g.screenshot(path='out/vx7.png');g.locator('.vxr .chip').tap();g.wait_for_timeout(80);ok(g.locator('.vxr b').inner_text()=='Dips' and g.locator('.vxr em').count()==0,'variante : « Plutôt Dips »',g.inner_text('#vxL'))
    ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth&&document.getElementById('gbox').scrollWidth<=document.getElementById('gbox').clientWidth"),'375 × 667 : pas de débordement')
    ok(g.evaluate("[...document.querySelectorAll('#gbox button,#s9vox')].filter(e=>e.offsetWidth&&Math.min(e.offsetWidth,e.offsetHeight)<34).map(e=>e.textContent)")==[],'cibles tactiles');ok(not g.er,'sans micro : aucune erreur',g.er);c.close()
def android(b):
    c,g=opn(b,1,412,915,ua='Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36');form(g);g.tap('#vxB');g.wait_for_timeout(60)
    g.evaluate("__dis(['tractions','tractions 8','tractions 8 8 7'])");g.wait_for_timeout(80);ok(g.input_value('#vxT')=='tractions 8 8 7','Android : résultats répétés, écrits une seule fois',g.input_value('#vxT'));ok(g.evaluate("__sr[0].continuous")==False,'Android : écoute par phrases');ok('iPhone' not in g.inner_text('#gbox'),'Android : jamais « iPhone »');c.close()
    c,g=opn(b,1,lang='en');form(g);g.fill('#vxT','4 sets of 12 dips with 10 kilos, then pull-ups 8 8 7 and burpees');g.wait_for_timeout(200);t=g.inner_text('#gbox');g.screenshot(path='out/vx8.png')
    ok(not any(w in t for w in('Dicte','nouveau','série','Ajouter','Parler','Fermer','micro')),'anglais : tout est traduit',t);ok(not g.er,'anglais : aucune erreur',g.er);c.close()
def run(f):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        try:f(b)
        except Exception as e:ok(0,f.__name__,str(e)[:700])
        b.close()
T=[testmax,dictee,pannes,silence,sans,android]
with ThreadPoolExecutor(6) as x:list(x.map(run,[f for f in T if len(sys.argv)<2 or f.__name__ in sys.argv[1:]]))
print('TOTAL',sum(L),'/',len(L))
