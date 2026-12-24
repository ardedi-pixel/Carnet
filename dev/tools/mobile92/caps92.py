# Captures 9.2 : 390x844 et 375x667, 4 saisons + Nuit + Minimal ; formats EMOM / pyramide, choix du format, fin du minuteur, écran du record
# contrôle débordement, contraste WCAG AA (fonction CON reprise de ../mobile91/caps91.py), champs sous 16 px
import json,os,sys
from playwright.sync_api import sync_playwright
src=open('../mobile91/caps91.py',encoding='utf-8').read();exec(src[src.index('CON=r"""'):src.index('res=[]')])
import datetime as dt
SEED=json.load(open('../../seed.json'));SEED['musSeen']=2;SEED['bilanSeen']=(dt.date.today().replace(day=1)-dt.timedelta(days=1)).isoformat()[:7]
os.makedirs('out',exist_ok=True)
LANG=sys.argv[1] if len(sys.argv)>1 else 'fr'
res=[];errs=[];small=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for (W,H) in ((390,844),(375,667)):
        for th in ('hiver','printemps','ete','automne','nuit','minimal'):
            d=dict(SEED);d['th']=th;d['lang']=LANG
            ctx=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,locale='fr-FR')
            ctx.add_init_script('window.__dt=0;{const n=Date.now.bind(Date);Date.now=()=>n()+window.__dt}')
            ctx.add_init_script('window.__noSum9=1;if(!sessionStorage.getItem("seeded")){localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(d))+');localStorage.setItem("carnet-info","x");localStorage.setItem("carnet-inst","1");localStorage.setItem("carnet-bkn",String(Date.now()));sessionStorage.setItem("seeded","1")}')
            pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.goto(os.environ.get('CARNET','http://127.0.0.1:8768/'));pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.wait_for_timeout(300)
            tag='%s_%dx%d_%s'%(LANG,W,H,th)
            def shot(name,sel):
                pg.screenshot(path='out/%s_%s.png'%(tag,name),full_page=False)
                ov=pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
                bad=pg.evaluate(CON,pg.query_selector(sel)) if pg.query_selector(sel) else ['(pas trouvé '+sel+')']
                res.append((tag,name,ov,bad))
            pg.evaluate("openForm();__t9.form.ex=['Dips','Tractions'];__t9.form.perf={Dips:{sets:[{}],fm:'emom',em:{n:10,rpm:8,tot:81}},Tractions:{sets:[{}],fm:'pyr',py:{b:5}}};drawForm()");pg.wait_for_timeout(500)
            pg.locator('#cPerf .s9c').first.scroll_into_view_if_needed();pg.wait_for_timeout(200);shot('emom','#sheet')
            small.extend((tag,'emom',x) for x in pg.evaluate(FS,pg.query_selector('#sheet')))
            pg.locator('#cPerf .s9c').nth(1).scroll_into_view_if_needed();pg.wait_for_timeout(200);shot('pyramide','#sheet')
            pg.click('#cPerf [data-s9fm="0"]');pg.wait_for_timeout(300);pg.locator('#cPerf .s9fx').first.scroll_into_view_if_needed();shot('choix','#sheet')
            pg.evaluate("close()");pg.wait_for_timeout(400)
            pg.evaluate("tmStart({k:'emom',n:3,iv:60,target:8,ex:'Dips'})");pg.wait_for_timeout(300);pg.evaluate("window.__dt=71000");pg.wait_for_timeout(500);shot('intervalle','#tmo')
            pg.evaluate("window.__dt=191000");pg.wait_for_timeout(700);shot('fin','#tmo')
            small.extend((tag,'fin',x) for x in pg.evaluate(FS,pg.query_selector('#tmo')))
            pg.evaluate("tmStop()");pg.wait_for_timeout(300)
            pg.evaluate("celebrate('Dips',81,'reps',25,'x')");pg.wait_for_timeout(900);shot('record','#rec6')
            ctx.close()
    b.close()
nb=0
for tag,name,ov,bad in res:
    if ov or bad:nb+=1;print(tag,name,'DEBORDE' if ov else '',bad)
print('PETITS CHAMPS',small[:20])
print('écrans',len(res),'à revoir',nb,'petits',len(small),'ERR',errs[:5])
