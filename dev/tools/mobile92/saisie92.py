import os;os.makedirs('out',exist_ok=True)
from common import *
import sys
R={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    d=seed()
    # record de dips à 25, puis une séance « EMOM » notée 81 dans une série
    d['recs']=[r for r in d.get('recs',[]) if r['name']!='Dips']+[{'id':'rD','name':'Dips','unit':'reps','hist':[{'d':DD(-30),'v':20},{'d':DD(-10),'v':25}]}]
    d['sessions'].append({'id':'sD1','date':DD(-10),'place':'street','types':[],'ex':['Dips'],'perf':{'Dips':{'s':1,'r':25,'kg':0,'sec':0,'sets':[{'r':25,'kg':0,'sec':0}]}}})
    c,pg,cdp,errs=open_dev(p,b,'iPhone 15',d)
    ev=lambda s:pg.evaluate(s)
    # 1. nouvelle séance : Dips ajouté -> ligne vide
    ev("__t9.openForm()");pg.wait_for_timeout(400);tap(pg,cdp,'#s9add')
    pg.fill('#fxQ','Dips');pg.dispatch_event('#fxQ','input');pg.wait_for_timeout(200)
    tap(pg,cdp,'#cEx [data-ex="Dips"]');tap(pg,cdp,'#s9pickOk')
    R['vide']=ev("[...document.querySelectorAll('#cPerf .pf[data-pfx=\"0\"] .s9r:not(.s9hd) input')].map(i=>i.value)")
    R['lignes']=ev("document.querySelectorAll('#cPerf .pf[data-pfx=\"0\"] .s9r:not(.s9hd)').length")
    R['derniere']=ev("(document.querySelector('#cPerf .s9last')||{}).textContent||''")
    # 2. erreur signalée : 81 dans une série -> record 81, puis correction après coup
    pg.fill('#cPerf input[data-pk="r"]','81');pg.dispatch_event('#cPerf input[data-pk="r"]','input')
    ev("window.__noSum9=0");tap(pg,cdp,'#ok',wait=1200)
    R['celeb_lien']=pg.locator('#rec6 [data-s9rf]').count();pg.screenshot(path='out/rec6.png')
    R['rec_apres_81']=ev("Math.max(...__t9.S.recs.find(r=>r.name==='Dips').hist.map(h=>h.v))")
    R['lien_fix']=pg.locator('#rec6 [data-s9rf]').count()
    if R['lien_fix']:
        tap(pg,cdp,'#rec6 [data-s9rf]',wait=1500);pg.screenshot(path='out/ask.png');R['question_libre']=ev("(()=>{const b=document.querySelector('[data-s9ra=\"emom\"]'),r=b.getBoundingClientRect();return document.elementFromPoint(r.left+r.width/2,r.top+r.height/2)===b})()");tap(pg,cdp,'[data-s9ra="emom"]',wait=500)
    pg.wait_for_timeout(4500)
    R['rec_corrige']=ev("Math.max(...__t9.S.recs.find(r=>r.name==='Dips').hist.map(h=>h.v))")
    R['fm_seance']=ev("(__t9.S.sessions.find(s=>s.date===new Date().toLocaleDateString('sv-SE')&&s.ex.includes('Dips'))||{perf:{Dips:{}}}).perf.Dips.fm")
    # v9.4 : après l'écran du record viennent les badges gagnés, puis le résumé de la séance ; chacun se ferme
    R['badges_puis_resume']=[ev("!document.getElementById('bdgs').hidden")];pg.keyboard.press('Escape');pg.wait_for_timeout(700)
    R['badges_puis_resume'].append(pg.locator('#gsheet.open .s9sl').count()>0);R['resume_sans_faux_record']=ev("!document.querySelector('#gsheet .s9sl.rec')&&/EMOM/.test(document.querySelector('#gsheet .s9sl').textContent)");pg.keyboard.press('Escape');pg.wait_for_timeout(500);R['badges_puis_resume'].append(pg.locator('#gsheet.open,#sheet.open').count()==0)
    # 3. nouvelle séance EMOM directement : 10 min, 8/min, total 81
    ev("window.__noSum9=1;__t9.openForm()");pg.wait_for_timeout(400);tap(pg,cdp,'#s9add')
    pg.fill('#fxQ','Dips');pg.dispatch_event('#fxQ','input');pg.wait_for_timeout(200);tap(pg,cdp,'#cEx [data-ex="Dips"]');tap(pg,cdp,'#s9pickOk')
    tap(pg,cdp,'#cPerf [data-s9fm="0"]');R['chips_format']=ev("[...document.querySelectorAll('[data-s9fs]')].map(b=>b.textContent)")
    tap(pg,cdp,'#cPerf [data-s9fs="0:emom"]')
    for k,v in (('n','10'),('rpm','8'),('tot','81')):
        pg.fill('[data-s9e="0:'+k+'"]',v);pg.dispatch_event('[data-s9e="0:'+k+'"]','input')
    R['vol_emom']=ev("document.querySelector('#cPerf .s9v').textContent")
    tap(pg,cdp,'#ok',wait=900)
    s=ev("__t9.S.sessions.slice(-1)[0].perf.Dips");R['emom_saved']={'fm':s.get('fm'),'em':s.get('em'),'n':len(s['sets']),'sum':sum(z['r'] for z in s['sets']),'max':max(z['r'] for z in s['sets'])}
    R['rec_apres_emom']=ev("Math.max(...__t9.S.recs.find(r=>r.name==='Dips').hist.map(h=>h.v))")
    R['texte_hist']=ev("perfSets(__t9.S.sessions.slice(-1)[0].perf.Dips,'Dips')")
    # 4. pyramide 1->5->1
    ev("__t9.openForm()");pg.wait_for_timeout(400);tap(pg,cdp,'#s9add');pg.fill('#fxQ','Tractions');pg.dispatch_event('#fxQ','input');pg.wait_for_timeout(200)
    tap(pg,cdp,'#cEx [data-ex="Tractions"]');tap(pg,cdp,'#s9pickOk');tap(pg,cdp,'#cPerf [data-s9fm="0"]');tap(pg,cdp,'#cPerf [data-s9fs="0:pyr"]')
    pg.fill('[data-s9y="0:b"]','5');pg.dispatch_event('[data-s9y="0:b"]','input')
    R['py_prev']=ev("document.querySelector('[data-s9yp]').textContent")
    tap(pg,cdp,'#ok',wait=900);s=ev("__t9.S.sessions.slice(-1)[0].perf.Tractions");R['py_saved']={'fm':s.get('fm'),'L':s.get('py',{}).get('L'),'txt':ev("perfSets(__t9.S.sessions.slice(-1)[0].perf.Tractions,'Tractions')")}
    # 5. bug : Modifier la liste -> Ajouter -> Terminé du haut -> rouvrir : cochable
    ev("__t9.openForm()");pg.wait_for_timeout(400);tap(pg,cdp,'#s9add');tap(pg,cdp,'#edit');pg.fill('#new0','Exo nouveau');tap(pg,cdp,'[data-addx="0"]')
    R['ajout_coche']=ev("__t9.form.ex.includes('Exo nouveau')")
    tap(pg,cdp,'#s9pickOk');tap(pg,cdp,'#s9add')
    R['liste_cochable']=pg.locator('#cEx [data-ex="Exo nouveau"]').count()
    R['edit_ferme']=ev("!document.querySelector('#cEx .mrow')")
    tap(pg,cdp,'#s9pickOk')
    # 6. bouton flottant retiré, + Série recopie
    R['kbNext']=ev("!!document.getElementById('kbNext')")
    pg.fill('#cPerf input[data-pk="kg"]','20');pg.dispatch_event('#cPerf input[data-pk="kg"]','input');pg.fill('#cPerf input[data-pk="r"]','10');pg.dispatch_event('#cPerf input[data-pk="r"]','input')
    tap(pg,cdp,'#cPerf [data-s9add="0"]');R['copie']=ev("__t9.form.perf['Exo nouveau'].sets")
    R['enterkeyhint_dernier']=ev("[...document.querySelectorAll('#cPerf input')].filter(i=>i.offsetParent).map(i=>(i.dataset.pk||'')+':'+i.getAttribute('enterkeyhint')+':'+(i.getAttribute('tabindex')||''))")
    R['errs']=errs
    b.close()
import json;print(json.dumps(R,ensure_ascii=False,indent=1))
C=[('colonnes vides',R['vide']==['','','']),('une seule ligne',R['lignes']==1),('lien sur l\'écran du record',R['celeb_lien']==1),('record corrigé à 25',R['rec_corrige']==25),('séance convertie en EMOM',R['fm_seance']=='emom'),('question « C\'était un EMOM ? » jamais recouverte par les badges',R['question_libre'] is True),('résumé : le record corrigé n\'est plus annoncé',R['resume_sans_faux_record'] is True),('badges gagnés, puis résumé de la séance, chacun fermé une fois',R['badges_puis_resume']==[True,True,True]),
 ('EMOM enregistré : 10 lignes, total 81, max 9',R['emom_saved']['fm']=='emom' and R['emom_saved']['n']==10 and R['emom_saved']['sum']==81 and R['emom_saved']['max']==9),('record après EMOM : 25',R['rec_apres_emom']==25),
 ('texte EMOM',R['texte_hist']=='EMOM 10 min · 81 rép.'),('pyramide 1→5→1',R['py_saved']['L']==[1,2,3,4,5,4,3,2,1] and R['py_saved']['txt']=='Pyramide 1→5→1 · 25 rép.'),
 ('exercice ajouté coché',R['ajout_coche']),('exercice cochable après rouverture',R['liste_cochable']==1 and R['edit_ferme']),('bouton flottant retiré',R['kbNext'] is False),
 ('+ Série recopie',len(R['copie'])==2 and R['copie'][1].get('r')=='10'),('aucune erreur',R['errs']==[])]
for k,v in C:print(('OK     ' if v else 'ÉCHEC  ')+k)
print(sum(1 for k,v in C if v),'/',len(C))
