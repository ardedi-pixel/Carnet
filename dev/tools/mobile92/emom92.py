import os;os.makedirs('out',exist_ok=True)
from common import *
import json
R={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    d=seed()
    dsc=dict(p.devices['iPhone 15']);dsc.pop('default_browser_type',None)
    c=b.new_context(**dsc,locale='fr-BE')
    c.add_init_script('window.__dt=0;{const n=Date.now.bind(Date);Date.now=()=>n()+window.__dt}')
    c.add_init_script('window.__noSum9=1;if(!sessionStorage.getItem("seeded")){localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(d))+');localStorage.setItem("carnet-info","x");localStorage.setItem("carnet-inst","1");localStorage.setItem("carnet-bkn",String(Date.now()));sessionStorage.setItem("seeded","1")}')
    pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(2500);cdp=c.new_cdp_session(pg)
    ev=lambda s:pg.evaluate(s)
    ev("tmStart({k:'emom',n:3,iv:60,target:8,ex:'Dips'})");pg.wait_for_timeout(500)
    R['prep']=ev("document.getElementById('tNext').textContent")
    ev("window.__dt=11000");pg.wait_for_timeout(500)
    R['i1']=[ev("document.getElementById('tLab').textContent"),ev("document.getElementById('tNext').textContent")]
    ev("window.__dt=71000");pg.wait_for_timeout(500)
    R['i2']=[ev("document.getElementById('tLab').textContent"),ev("document.getElementById('tNext').textContent")]
    ev("window.__dt=131000");pg.wait_for_timeout(500)
    R['i3']=[ev("document.getElementById('tLab').textContent"),ev("document.getElementById('tNext').textContent")]
    pg.screenshot(path='out/emom_i3.png')
    ev("window.__dt=191000");pg.wait_for_timeout(700)
    R['fin']=[ev("document.getElementById('tLab').textContent"),ev("document.getElementById('tSub').textContent"),ev("document.getElementById('tmo').dataset.ph")]
    pg.screenshot(path='out/emom_fin0.png');R['tot_init']=ev("document.getElementById('tmTot').value")
    tap(pg,cdp,'[data-tmadj="-1"]');R['tot_moins']=[ev("document.getElementById('tmTot').value"),ev("document.getElementById('tSub').textContent")]
    pg.screenshot(path='out/emom_fin.png')
    R['btns']=ev("[...document.querySelectorAll('#tCtl button')].map(b=>b.textContent)")
    tap(pg,cdp,'[data-tm="wodlog"]',wait=900)
    R['form']=ev("__t9.form&&{ex:__t9.form.ex,p:__t9.form.perf&&__t9.form.perf.Dips}")
    R['vol']=ev("(document.querySelector('#cPerf .s9v')||{}).textContent")
    pg.screenshot(path='out/emom_form.png')
    # pyramide 1-2-1 via minuteur
    ev("window.__noSum9=1;__t9.form=null");
    R['errs']=errs
    b.close()
print(json.dumps(R,ensure_ascii=False,indent=1))
C=[('total pendant la préparation',R['prep']=='24 rép. au total'),('intervalle 2 : 8 faites sur 24',R['i2'][1]=='8 rép. faites sur 24'),('dernier intervalle',R['i3'][1].endswith('dernier intervalle')),
 ('arrêt tout seul + Bien joué',R['fin'][0]=='Bien joué !' and R['fin'][2]=='fin'),('total ajustable',R['tot_moins'][0]=='23' and R['tot_moins'][1].endswith('23 rép. au total')),
 ('boutons de fin',R['btns']==['Noter dans la séance','Fermer']),('noté dans la séance en EMOM',R['form']['p']['fm']=='emom' and R['form']['p']['em']['tot']==23),('aucune erreur',R['errs']==[])]
for k,v in C:print(('OK     ' if v else 'ÉCHEC  ')+k)
print(sum(1 for k,v in C if v),'/',len(C))
