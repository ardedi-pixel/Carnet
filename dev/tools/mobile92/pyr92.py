import os;os.makedirs('out',exist_ok=True)
from common import *
import json,sys
LANG=sys.argv[1] if len(sys.argv)>1 else 'fr'
R={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    d=seed();d['lang']=LANG
    for dev,tag in (('iPhone 15','390'),('iPhone SE','375')):
        c,pg,cdp,errs=open_dev(p,b,dev,d)
        ev=lambda s:pg.evaluate(s)
        ev("__t9.goTo('emom')");pg.wait_for_timeout(700)
        R['emEx_'+tag]=pg.locator('#emEx').count()
        pg.fill('#emT','8');pg.dispatch_event('#emT','input');pg.fill('#emEx','Dips');pg.dispatch_event('#emEx','input');pg.wait_for_timeout(200)
        R['emPrev_'+tag]=ev("document.getElementById('emPrev').textContent")
        pg.locator('#emPrev').scroll_into_view_if_needed();pg.screenshot(path=f'out/cfg_{LANG}_{tag}.png')
        # pyramide 1-2-1 au minuteur puis notée
        ev("tmStart({k:'pyr',steps:[1,2,1],name:'Tractions'})");pg.wait_for_timeout(300)
        for i in range(3):
            ev("tmAct('pdone')");pg.wait_for_timeout(150)
            if i<2:ev("tmAct('pskip')");pg.wait_for_timeout(450)
        pg.wait_for_timeout(400)
        R['pyr_fin_'+tag]=[ev("document.getElementById('tLab').textContent"),ev("document.getElementById('tSub').textContent")]
        pg.screenshot(path=f'out/pyrfin_{LANG}_{tag}.png')
        tap(pg,cdp,'[data-tm="wodlog"]',wait=900)
        R['pyr_form_'+tag]=ev("__t9.form&&__t9.form.perf&&__t9.form.perf.Tractions&&{fm:__t9.form.perf.Tractions.fm,py:__t9.form.perf.Tractions.py}")
        R['pyr_prev_'+tag]=ev("(document.querySelector('[data-s9yp]')||{}).textContent")
        pg.screenshot(path=f'out/pyrform_{LANG}_{tag}.png')
        R['errs_'+tag]=errs;c.close()
    b.close()
print(json.dumps(R,ensure_ascii=False))
C=[(k,v) for t in ('390','375') for k,v in (('champ exercice '+t,R['emEx_'+t]==1),('pyramide notée '+t,(R['pyr_form_'+t] or {}).get('fm')=='pyr' and R['pyr_form_'+t]['py']['L']==[1,2,1]),('aucune erreur '+t,R['errs_'+t]==[]))]
for k,v in C:print(('OK     ' if v else 'ÉCHEC  ')+k)
print(sum(1 for k,v in C if v),'/',len(C))
