# Contrôle anglais des textes 9.1 : aperçu, brouillon, Progrès au toucher, poignées, virgule
import json,datetime
from playwright.sync_api import sync_playwright
DD=lambda n:(datetime.date.today()+datetime.timedelta(days=n)).isoformat()
SEED=json.load(open('../../seed.json'));SEED['musSeen']=2;SEED['lang']='en';SEED['th']='nuit';SEED['bilanSeen']=(datetime.date.today().replace(day=1)-datetime.timedelta(days=1)).isoformat()[:7]
SEED['plan']={'progs':[{'id':'pA','n':'Force 2 jours','ds':'','d0':DD(-7),'wk':0,'act':True,'arch':False,'ts':[{'id':'tA','n':'Séance A','dow':[1,4],'pl':'salle','no':'','ex':[{'x':x,'s':3,'r':'8','kg':20,'rest':120} for x in ('Tractions','Dips','Squat')]}]}],'it':[]}
FR=["Avant d'enregistrer","séances prévues","séance prévue","Continuer à modifier","Confirmer","Cette semaine","Semaine du","série","Modification non enregistrée","Reprendre","Glisser pour déplacer","Modifications abandonnées","Annuler","Recommencer","calendrier à venir","déjà faites","ne changent pas","Exercice ajouté","Exercice retiré","Ce mois-ci","Ta saisie"]
TXT="""()=>{const t=document.body.innerText;const a=[...document.querySelectorAll('[aria-label]')].map(e=>e.getAttribute('aria-label')).join(' | ');return t+' || '+a}"""
out=[];errs=[]
def chk(pg,tag):
    t=pg.evaluate(TXT);bad=[w for w in FR if w in t];out.append((tag,bad))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');ctx=b.new_context(viewport={'width':390,'height':844})
    ctx.add_init_script('if(!sessionStorage.getItem("s")){localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(SEED))+');localStorage.setItem("carnet-info","x");sessionStorage.setItem("s","1")}')
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto('http://127.0.0.1:8768/');pg.wait_for_timeout(2600);pg.mouse.click(5,5)
    pg.evaluate("openForm()");pg.wait_for_timeout(500);pg.click('#redo');pg.wait_for_timeout(500)
    inp=pg.locator('#cPerf input[inputmode="decimal"]').first;inp.fill('72,5');inp.blur();pg.wait_for_timeout(200);pg.evaluate("drawPerf()");pg.wait_for_timeout(200)
    out.append(('en_decimal_display',pg.locator('#cPerf input[inputmode="decimal"]').first.input_value()));chk(pg,'form')
    pg.keyboard.press('Escape');pg.evaluate("closeSheet&&closeSheet()") if pg.evaluate("typeof closeSheet==='function'") else None;pg.wait_for_timeout(400)
    pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(900)
    g=pg.locator('[data-db9g="r"]').first
    if g.count():g.scroll_into_view_if_needed();bb=g.bounding_box();pg.mouse.click(bb['x']+bb['width']*0.5,bb['y']+bb['height']/2);pg.wait_for_timeout(300)
    tips=[]
    for fr in (0.05,0.5,0.97):
        pg.mouse.click(bb['x']+bb['width']*fr,bb['y']+bb['height']/2);pg.wait_for_timeout(200);tips.append(pg.evaluate("[...document.querySelectorAll('.db9tip')].map(e=>e.textContent).join(' | ')"))
    out.append(('tips',tips))
    pg.click('[data-db9p="365"]') if pg.locator('[data-db9p="365"]').count() else None;pg.wait_for_timeout(500)
    g=pg.locator('[data-db9g="r"]').first;g.scroll_into_view_if_needed();bb=g.bounding_box();pg.mouse.click(bb['x']+bb['width']*0.5,bb['y']+bb['height']/2);pg.wait_for_timeout(200)
    out.append(('tip',pg.evaluate("[...document.querySelectorAll('.db9tip')].map(e=>e.textContent)")));chk(pg,'progres')
    pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(900);pg.click('[data-pla="edit:pA"]');pg.wait_for_timeout(600);chk(pg,'editeur')
    pg.fill('#gbox input[data-pladd]','Pompes');pg.click('#gbox [data-pla^="addx"]');pg.wait_for_timeout(400)
    pg.click('#gbox [data-pla="save"]');pg.wait_for_timeout(600);out.append(('preview',pg.inner_text('#plPrev')[:400]));chk(pg,'apercu');pg.screenshot(path='en_apercu.png')
    pg.click('#gbox [data-pla="prevx"]');pg.wait_for_timeout(300);pg.wait_for_timeout(500)
    pg.reload();pg.wait_for_timeout(2600);pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(900);chk(pg,'brouillon');out.append(('notice',pg.inner_text('main')[:300]))
    b.close()
for x in out:print(x)
print('ERR',errs[:4])
