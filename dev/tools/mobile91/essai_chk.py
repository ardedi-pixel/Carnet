from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');c=b.new_context(**{k:v for k,v in p.devices['iPhone 15'].items() if k!='default_browser_type'},locale='fr-BE')
    pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));bad=[]
    pg.on('response',lambda r:bad.append(r.url) if r.status>=400 else None)
    # 1. appli normale : une séance réelle
    pg.goto('http://127.0.0.1:8768/');pg.wait_for_timeout(2500)
    pg.evaluate("localStorage.setItem('carnet-seances',JSON.stringify({v:11,sessions:[{id:'real1',date:'2026-12-01',place:'gym',types:[],ex:['Squat']}],rest:[],recs:[]}))")
    real=pg.evaluate("localStorage.getItem('carnet-seances')")
    # 2. essai
    pg.goto('http://127.0.0.1:8768/essai/');pg.wait_for_timeout(3500)
    print('banner',pg.locator('#essai9').is_visible(),'| title',pg.title())
    print('ver',pg.evaluate("fetch('version.json').then(r=>r.json())"),'| essai sessions',pg.evaluate("__t9.S.sessions.length"))
    pg.evaluate("openForm()");pg.wait_for_timeout(500);pg.evaluate("__t9.form.ex=['Pompes'];__t9.form.perf={'Pompes':{sets:[{r:10}]}};__t9.form.place='street';drawPerf()");pg.evaluate("document.getElementById('ok').click()");pg.wait_for_timeout(800)
    print('essai saved',pg.evaluate("__t9.S.sessions.map(s=>s.id)"))
    keys=pg.evaluate("Object.keys(localStorage)");print('keys',sorted(keys))
    print('real untouched',pg.evaluate("localStorage.getItem('carnet-seances')")==real)
    print('sw',pg.evaluate("navigator.serviceWorker.getRegistrations().then(r=>r.map(x=>x.scope))"))
    print('fonts',pg.evaluate("document.fonts.check('16px Inter')"),'| manifest',pg.evaluate("document.querySelector('link[rel=manifest]').href"))
    pg.screenshot(path='essai_home.png')
    # 3. retour à l'appli normale
    pg.goto('http://127.0.0.1:8768/');pg.wait_for_timeout(2500);print('real app sessions',pg.evaluate("__t9.S.sessions.map(s=>s.id)"))
    print('errs',errs,'| 404',[u for u in bad if 'version.json' not in u][:8]);b.close()
