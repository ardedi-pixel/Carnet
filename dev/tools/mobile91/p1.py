import sys,json
exec(open('common.py').read())
src=open('audit.py').read();i=src.index('PROG=');PROG=eval(src[i+5:src.index('\n',i)])
def T(pg,cdp,x,y,typ):cdp.send('Input.dispatchTouchEvent',{'type':typ,'touchPoints':[{'x':x,'y':y}] if typ!='touchEnd' and typ!='touchCancel' else []})
def form_drag(p,b,dv,R,tg):
    c,pg,cdp,errs=open_dev(p,b,dv,seed(PROG));pg.mouse.click(3,3);pg.evaluate("openForm();__t9.form.ex=[];__t9.form.perf={};drawForm()");pg.wait_for_timeout(600);tap(pg,cdp,'#redo',wait=700) # 9.2 : séance du programme prévue ce jour-là retirée d'abord (le test ne dépend plus du jour)
    ex0=pg.evaluate("__t9.form.ex.slice()");R['n_ex']=len(ex0)
    h=pg.locator('#cPerf [data-s9drag="0"]');h.scroll_into_view_if_needed();bb=h.bounding_box();vh=pg.evaluate('innerHeight');R['handle']=[round(bb['width']),round(bb['height'])]
    x=bb['x']+bb['width']/2;y=bb['y']+bb['height']/2
    # premier exercice tout en bas : glisser vers le bas de l'écran et tenir (défilement automatique)
    T(pg,cdp,x,y,'touchStart');pg.wait_for_timeout(60)
    for i in range(1,21):T(pg,cdp,x,y+(vh-40-y)*i/20,'touchMove');pg.wait_for_timeout(16)
    R['compact_cards_visible']=pg.evaluate("[...document.querySelectorAll('#cPerf .pf')].filter(c=>{const r=c.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight}).length")
    pg.screenshot(path='p1_%s_drag.png'%tg)
    for i in range(60):T(pg,cdp,x,vh-40+(i%2),'touchMove');pg.wait_for_timeout(50)
    T(pg,cdp,x,vh-40,'touchEnd');pg.wait_for_timeout(500)
    a=pg.evaluate("__t9.form.ex.slice()");R['drag_to_last']=a[-1]==ex0[0] and sorted(a)==sorted(ex0)
    R['sets_kept']=pg.evaluate("Object.keys(__t9.form.perf).filter(x=>(__t9.form.perf[x].sets||[]).length).length")
    pg.screenshot(path='p1_%s_after.png'%tg)
    # geste interrompu : rien ne bouge
    ex1=a;h=pg.locator('#cPerf [data-s9drag="0"]');h.scroll_into_view_if_needed();bb=h.bounding_box();x=bb['x']+bb['width']/2;y=bb['y']+bb['height']/2
    T(pg,cdp,x,y,'touchStart')
    for i in range(1,15):T(pg,cdp,x,y+i*12,'touchMove');pg.wait_for_timeout(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchCancel','touchPoints':[]});pg.wait_for_timeout(400)
    R['cancel_no_move']=pg.evaluate("__t9.form.ex.slice()")==ex1
    R['compact_off']=pg.evaluate("!document.querySelector('#cPerf.r9on')")
    # virgule : 72,5 kg
    inp=pg.locator('#cPerf input[data-pk="kg"]').first;inp.scroll_into_view_if_needed();inp.click();pg.keyboard.press('Control+a');pg.keyboard.type('72,5');pg.wait_for_timeout(200)
    xx=pg.evaluate("document.querySelector('#cPerf input[data-pk=\"kg\"]').dataset.ps");R['comma_stored']=pg.evaluate("__t9.form.perf[%s].sets[0].kg"%json.dumps(xx))
    R['comma_shown']=pg.evaluate("(()=>{const i=document.querySelector('#cPerf input[data-pk=\"kg\"]');return Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').get.call(i)})()")
    pg.evaluate("drawPerf()");R['comma_redraw']=pg.evaluate("(()=>{const i=document.querySelector('#cPerf input[data-pk=\"kg\"]');return Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').get.call(i)})()")
    sid=None;tap(pg,cdp,'#cPl [data-pl],#cPl button',wait=200) if pg.evaluate("!__t9.form.place") else None
    pg.evaluate("document.getElementById('ok').click();document.getElementById('ok').click()");pg.wait_for_timeout(800)
    R['saved_kg']=pg.evaluate("(()=>{const s=__t9.S.sessions.slice().sort((a,b)=>(b.u||0)-(a.u||0))[0];return s.perf&&s.perf[%s]?s.perf[%s].sets[0].kg:null})()"%(json.dumps(xx),json.dumps(xx)))
    R['sessions_today']=pg.evaluate("__t9.S.sessions.filter(s=>s.date==='%s').length"%TK)
    R['errs']+=errs;c.close()
def editor(p,b,dv,R,tg):
    c,pg,cdp,errs=open_dev(p,b,dv,seed(PROG));pg.mouse.click(3,3);pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(800)
    tap(pg,cdp,'[data-pla="edit:pA"]',wait=800);jumps=[]
    for x in ['Soulevé de terre jambes tendues avec haltères lourds','Pompes déclinées pieds surélevés sur banc','Gainage latéral dynamique avec rotation du buste','Curl biceps marteau alterné assis']:
        inp=pg.locator('#gbox [data-pladd="tA"]');inp.scroll_into_view_if_needed();pg.wait_for_timeout(150);y0=inp.bounding_box()['y']
        inp.fill(x);tap(pg,cdp,'#gbox [data-pla="addx:tA"]',wait=500)
        inp=pg.locator('#gbox [data-pladd="tA"]');bb=inp.bounding_box();jumps.append(None if bb is None else round(bb['y']-y0))
    R['add_jumps_px']=jumps
    # glisser le dernier exercice tout en haut
    N=pg.evaluate("__t9.plEd.ts[0].ex.length");last=pg.evaluate("__t9.plEd.ts[0].ex[%d].x"%(N-1))
    h=pg.locator('#gbox .pl7t[data-t="tA"] .pl7er[data-j="%d"] [data-pldrag]'%(N-1));h.scroll_into_view_if_needed();bb=h.bounding_box();R['ed_handle']=[round(bb['width']),round(bb['height'])]
    x=bb['x']+bb['width']/2;y=bb['y']+bb['height']/2
    T(pg,cdp,x,y,'touchStart')
    for i in range(1,21):T(pg,cdp,x,y-(y-70)*i/20,'touchMove');pg.wait_for_timeout(16)
    for i in range(50):T(pg,cdp,x,70+(i%2),'touchMove');pg.wait_for_timeout(50)
    T(pg,cdp,x,70,'touchEnd');pg.wait_for_timeout(500)
    R['ed_drag_first']=pg.evaluate("__t9.plEd.ts[0].ex[0].x")==last;R['ed_count']=pg.evaluate("__t9.plEd.ts[0].ex.length")==N
    pg.screenshot(path='p1_%s_ed_drag.png'%tg)
    # brouillon : recharger la page, l'éditeur retrouve la modification
    pg.wait_for_timeout(600);pg.reload();pg.wait_for_timeout(2200);pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(700)
    R['draft_notice']=pg.locator('main .s9dr, #vPl .s9dr, .s9dr').count()>0
    tap(pg,cdp,'[data-pla="edit:pA"]',wait=800)
    R['draft_restored']=pg.evaluate("__t9.plEd&&__t9.plEd.ts[0].ex.length")==N and pg.evaluate("__t9.plEd.ts[0].ex[0].x")==last
    # aperçu avant d'enregistrer
    tap(pg,cdp,'#gbox [data-pla="save"]',wait=700);R['preview']=pg.locator('#plPrev .pl9prev').count()==1
    R['preview_lines']=pg.evaluate("[...document.querySelectorAll('#plPrev li')].map(l=>l.textContent)")
    pg.screenshot(path='p1_%s_preview.png'%tg)
    tap(pg,cdp,'#gbox [data-pla="save2"]',wait=900)
    R['saved_order']=pg.evaluate("plProg('pA').ts[0].ex[0].x")==last;R['draft_cleared']=pg.evaluate("localStorage.getItem('carnet-pldraft9')") is None
    R['errs']+=errs;c.close()
OUT={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for dv in (sys.argv[1:] or DEV):
        R=OUT[dv]={'errs':[]};tg=dv.replace(' ','_').replace('(','').replace(')','')
        for f in (form_drag,editor):
            try:f(p,b,dv,R,tg)
            except Exception as e:R.setdefault('fail',[]).append(f.__name__+': '+str(e).split('\n')[0][:200])
    b.close()
json.dump(OUT,open('p1.json','w'),ensure_ascii=False,indent=1)
for dv,R in OUT.items():print('=====',dv);[print(' ',k,v) for k,v in R.items()]
