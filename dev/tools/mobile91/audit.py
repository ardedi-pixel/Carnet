# Audit 9.1 au toucher : chaque parcours dans un contexte neuf
import json,sys,traceback
from common import *
PROG={'plan':{'progs':[{'id':'pA','n':'Force 2 jours','ds':'','d0':DD(-7),'wk':0,'act':True,'arch':False,'ts':[{'id':'tA','n':'Séance A','dow':[1,4],'pl':'salle','no':'','ex':[{'x':x,'s':3,'r':'8','kg':20,'rest':120} for x in LONG]},{'id':'tB','n':'Séance B','dow':[3,6],'pl':'salle','no':'','ex':[{'x':'Squat','s':5,'r':'5','kg':80,'rest':180}]}]}],'it':[]}}
OVL="(()=>{const L=[...document.querySelectorAll('#bil *')].filter(e=>e.children.length===0&&e.textContent.trim());let n=[];for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i].getBoundingClientRect(),b=L[j].getBoundingClientRect();if(a.width&&b.width&&a.left<b.right-2&&b.left<a.right-2&&a.top<b.bottom-2&&b.top<a.bottom-2)n.push(L[i].textContent.trim().slice(0,12)+' / '+L[j].textContent.trim().slice(0,12))}return n.slice(0,6)})()"
def screens(p,b,dv,R,tg):
    c,pg,cdp,errs=open_dev(p,b,dv,seed(PROG));pg.mouse.click(3,3);pg.wait_for_timeout(300);scr={}
    for name,h in (('accueil','#'),('calendrier','#calendrier'),('nutrition','#nutrition'),('progres','#stats'),('outils','#outils'),('programmes','#programmes')):
        pg.evaluate("location.hash='%s'"%h);pg.wait_for_timeout(900);scr[name]=pg.evaluate(MEAS,None);pg.screenshot(path='a_%s_%s.png'%(tg,name))
    pg.evaluate("location.hash='#'");pg.wait_for_timeout(400);pg.evaluate("openForm()");pg.wait_for_timeout(600);tap(pg,cdp,'#redo',wait=700)
    scr['formulaire']=pg.evaluate(MEAS,pg.query_selector('#sheet'));pg.screenshot(path='a_%s_form.png'%tg)
    tap(pg,cdp,'#cPerf [data-s9xm="0"]');scr['menu_exercice']=pg.evaluate(MEAS,pg.query_selector('#sheet'));pg.screenshot(path='a_%s_menu.png'%tg)
    R['screens']=scr;R['errs']+=errs;c.close()
    d2=seed(PROG);d2['bilanSeen']='2000-01';c,pg,cdp,e2=open_dev(p,b,dv,d2);pg.wait_for_timeout(800);pg.screenshot(path='a_%s_bilan.png'%tg);R['bilan_overlap']=pg.evaluate(OVL);c.close()
def formdrag(p,b,dv,R,tg):
    c,pg,cdp,errs=open_dev(p,b,dv,seed(PROG));pg.mouse.click(3,3);pg.evaluate("openForm()");pg.wait_for_timeout(600);tap(pg,cdp,'#redo',wait=700)
    ex0=R['form_ex0']=pg.evaluate("__t9.form.ex.slice()")
    pg.evaluate("window.__pc=0;document.addEventListener('pointercancel',()=>window.__pc++,true)")
    h=pg.locator('#cPerf [data-s9drag="0"]');h.scroll_into_view_if_needed();bb=h.bounding_box();vh=pg.evaluate('innerHeight')
    drag(pg,cdp,bb['x']+bb['width']/2,bb['y']+bb['height']/2,bb['x']+bb['width']/2,vh-90,steps=30,hold=1500)
    R['drag_after']=pg.evaluate("__t9.form&&__t9.form.ex.slice()");R['drag_pcancel']=pg.evaluate("window.__pc");R['drag_reached_last']=bool(R['drag_after'])and R['drag_after'][-1]==ex0[0]
    pg.evaluate("__t9.form.ex=%s;drawPerf()"%json.dumps(ex0));n=0
    for k in range(len(ex0)-1):
        idx=pg.evaluate("__t9.form.ex.indexOf(%s)"%json.dumps(ex0[0]))
        if pg.locator('#cPerf [data-pfmv="%d:1"]'%idx).count()==0:tap(pg,cdp,'#cPerf [data-s9xm="%d"]'%idx);n+=1
        tap(pg,cdp,'#cPerf [data-pfmv="%d:1"]'%idx);n+=1
    R['menu_taps_to_last']=n;R['menu_ok']=pg.evaluate("__t9.form.ex[__t9.form.ex.length-1]")==ex0[0]
    R['errs']+=errs;c.close()
def editor(p,b,dv,R,tg):
    c,pg,cdp,errs=open_dev(p,b,dv,seed(PROG));pg.mouse.click(3,3);pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(800)
    tap(pg,cdp,'[data-pla="edit:pA"]',wait=800);R['screens_editor']=pg.evaluate(MEAS,pg.query_selector('#gsheet'));pg.screenshot(path='a_%s_editeur.png'%tg)
    jumps=[]
    for x in ['Soulevé de terre jambes tendues avec haltères lourds','Pompes déclinées pieds surélevés sur banc','Gainage latéral dynamique avec rotation du buste','Curl biceps marteau alterné assis']:
        inp=pg.locator('#gbox [data-pladd="tA"]');inp.scroll_into_view_if_needed();y0=inp.bounding_box()['y']
        inp.fill(x);tap(pg,cdp,'#gbox [data-pla="addx:tA"]',wait=500)
        inp=pg.locator('#gbox [data-pladd="tA"]');y1=inp.bounding_box()['y'] if inp.count() else None
        jumps.append(None if y1 is None else round(y1-y0))
    R['add_jumps_px']=jumps
    R['names_clipped']=pg.evaluate("[...document.querySelectorAll('#gbox .pl7ern b')].filter(b=>b.scrollHeight>b.clientHeight+1||b.scrollWidth>b.clientWidth+1).length")
    N=pg.evaluate("__t9.plEd.ts[0].ex.length");last=pg.evaluate("__t9.plEd.ts[0].ex[__t9.plEd.ts[0].ex.length-1].x");ys=[];taps=0
    for k in range(N-1):
        j=pg.evaluate("__t9.plEd.ts[0].ex.findIndex(e=>e.x===%s)"%json.dumps(last))
        btn=pg.locator('#gbox .pl7t[data-t="tA"] .pl7er[data-j="%d"] [data-ple="up"]'%j)
        if k==0:btn.scroll_into_view_if_needed()
        bb=btn.bounding_box();ys.append(round(bb['y']));tap(pg,cdp,xy=(bb['x']+bb['width']/2,bb['y']+bb['height']/2),wait=300);taps+=1
    R['up_taps']=taps;R['up_ok']=pg.evaluate("__t9.plEd.ts[0].ex[0].x")==last;R['up_y_drift']=max(ys)-min(ys) if ys else None
    pg.screenshot(path='a_%s_editeur2.png'%tg)
    tap(pg,cdp,'#gbox [data-pla="save"]',wait=900);R['saved_first']=pg.evaluate("plProg('pA').ts[0].ex[0].x")==last
    pg.screenshot(path='a_%s_apres_save.png'%tg);R['errs']+=errs;c.close()
def move(p,b,dv,R,tg):
    c,pg,cdp,errs=open_dev(p,b,dv,seed(PROG));pg.mouse.click(3,3)
    it=pg.evaluate("(()=>{const i=PLN().it.filter(i=>i.d>'"+TK+"'&&!i.sid).sort((a,b)=>a.d<b.d?-1:1)[0];return i?{id:i.id,d:i.d,tid:i.tid}:null})()")
    pg.evaluate("location.hash='#calendrier'");pg.wait_for_timeout(700);taps=0
    for _ in range(3):
        if pg.locator('#grid [data-k="%s"]'%it['d']).count():break
        tap(pg,cdp,'#next');taps+=1
    tap(pg,cdp,'#grid [data-k="%s"]'%it['d'],wait=600);taps+=1;pg.screenshot(path='a_%s_jour.png'%tg)
    tap(pg,cdp,'[data-pla="move:%s"]'%it['id'],wait=600);taps+=1;pg.screenshot(path='a_%s_reporter.png'%tg)
    tap(pg,cdp,'#gbox .pl7opt[data-plmv]',wait=600);taps+=1
    nd=pg.evaluate("PLN().it.find(i=>i.id==='%s').d"%it['id'])
    R['move']={'taps':taps,'from':it['d'],'to':nd,'same_tid_same_day':pg.evaluate("PLN().it.filter(i=>i.tid==='%s'&&i.d==='%s').length"%(it['tid'],nd))}
    R['errs']+=errs;c.close()
OUT={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for dv in (sys.argv[1:] or DEV):
        R=OUT[dv]={'errs':[]};tg=dv.replace(' ','_').replace('(','').replace(')','')
        for f in (screens,formdrag,editor,move):
            try:f(p,b,dv,R,tg)
            except Exception as e:R.setdefault('fail',[]).append(f.__name__+': '+str(e).split('\n')[0][:160])
    b.close()
json.dump(OUT,open('audit.json','w'),ensure_ascii=False,indent=1)
for dv,R in OUT.items():
    print('=====',dv)
    for k in ('fail','bilan_overlap','form_ex0','drag_after','drag_pcancel','drag_reached_last','menu_taps_to_last','menu_ok','add_jumps_px','names_clipped','up_taps','up_ok','up_y_drift','saved_first','move','errs'):print(' ',k,R.get(k))
    for s,m in list(R.get('screens',{}).items())+[('editeur',R.get('screens_editor'))]:
        if m:print('  [%s] <44:%d %s | <24:%d %s | hscroll:%s imbriqué:%s coupé:%s déborde:%s'%(s,m['small'],m['smallEx'][:4],m['tiny'],m['tinyEx'][:4],m['hscroll'],m['nested'],m['cut'],m['docOver']))
