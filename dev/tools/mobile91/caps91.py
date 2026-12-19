# Captures 9.1 : 390x844 et 375x667, 4 saisons + Nuit + Minimal ; contrôle débordement et contraste WCAG AA (texte visible)
import json,sys
from playwright.sync_api import sync_playwright
SEED=json.load(open('../../seed.json'));SEED['musSeen']=2;SEED['bilanSeen']=(__import__('datetime').date.today().replace(day=1)-__import__('datetime').timedelta(days=1)).isoformat()[:7] # 9.2 : mois précédent déjà vu (sinon le bilan du mois s'ouvre)
import datetime
DD=lambda n:(datetime.date.today()+datetime.timedelta(days=n)).isoformat()
SEED['plan']={'progs':[{'id':'pA','n':'Force 2 jours','ds':'','d0':DD(-7),'wk':0,'act':True,'arch':False,'ts':[{'id':'tA','n':'Séance A','dow':[1,4],'pl':'salle','no':'','ex':[{'x':x,'s':3,'r':'8','kg':20,'rest':120} for x in ('Tractions','Dips','Développé couché','Squat','Rowing barre')]}]}],'it':[]}
CON=r"""(root)=>{const P=s=>{const q=s.match(/color\(srgb ([^)]+)\)/);if(q){const v=q[1].split(/[ \/]+/).filter(Boolean).map(Number);return [v[0]*255,v[1]*255,v[2]*255,v.length>3?v[3]:1]}const m=s.match(/rgba?\(([^)]+)\)/);if(!m)return null;const a=m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);return [a[0],a[1],a[2],a.length>3?a[3]:1]};
const L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
const R=(a,b)=>{const x=L(a),y=L(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const bl=(top,bot)=>[top[0]*top[3]+bot[0]*(1-top[3]),top[1]*top[3]+bot[1]*(1-top[3]),top[2]*top[3]+bot[2]*(1-top[3]),1];
const bad=[];const seen=new Set();
for(const el of root.querySelectorAll('*')){if(!el.childNodes.length)continue;let txt='';for(const n of el.childNodes)if(n.nodeType===3)txt+=n.textContent;txt=txt.trim();if(!txt||txt.length<1)continue;
 const r=el.getBoundingClientRect();if(r.width<2||r.height<2||r.bottom<0||r.top>innerHeight||r.right<0||r.left>innerWidth)continue;
 const cs=getComputedStyle(el);if(cs.visibility==='hidden'||+cs.opacity===0)continue;if(el.closest('[disabled],[aria-disabled="true"],[hidden]'))continue;
 let fg=P(cs.color);if(!fg)continue;let stack=[],img=false,op=1;
 for(let e=el;e;e=e.parentElement){const s=getComputedStyle(e);op*=+s.opacity;if(s.backgroundImage&&s.backgroundImage!=='none'){img=true;break}const c=P(s.backgroundColor);if(c&&c[3]>0){stack.push(c);if(c[3]>=.99)break}}
 if(img)continue;let bg=[0,0,0,1];if(!stack.length||stack[stack.length-1][3]<.99){const b=P(getComputedStyle(document.body).backgroundColor);if(b)bg=b;}
 for(let i=stack.length-1;i>=0;i--)bg=bl(stack[i],bg);
 if(fg[3]<1)fg=bl(fg,bg);if(op<1)fg=bl([fg[0],fg[1],fg[2],op],bg);
 const ratio=R(fg,bg),fs=parseFloat(cs.fontSize),big=fs>=24||(fs>=18.66&&+cs.fontWeight>=700),need=big?3:4.5;
 if(ratio<need){const k=txt.slice(0,30)+'|'+Math.round(ratio*10);if(seen.has(k))continue;seen.add(k);bad.push(txt.slice(0,30)+' '+ratio.toFixed(2)+'<'+need+' '+Math.round(fs)+'px')}}
return bad.slice(0,12)}"""
FS=r"""(root)=>[...root.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=hidden]),textarea,select')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&parseFloat(getComputedStyle(e).fontSize)<16}).map(e=>(e.id||e.className||e.tagName)+' '+getComputedStyle(e).fontSize).slice(0,8)"""
res=[];errs=[];small=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for (W,H) in ((390,844),(375,667)):
        for th in ('hiver','printemps','ete','automne','nuit','minimal'):
            d=dict(SEED);d['th']=th
            ctx=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,locale='fr-FR')
            ctx.add_init_script('if(!sessionStorage.getItem("seeded")){localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(d))+');localStorage.setItem("carnet-info","x");localStorage.setItem("carnet-inst","1");localStorage.setItem("carnet-bkn",String(Date.now()));sessionStorage.setItem("seeded","1")}')
            pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.goto('http://127.0.0.1:8768/');pg.wait_for_timeout(2600);pg.mouse.click(5,5);pg.wait_for_timeout(300)
            tag='%dx%d_%s'%(W,H,th)
            def shot(name,sel):
                pg.screenshot(path='%s_%s.png'%(tag,name),full_page=False)
                ov=pg.evaluate("document.documentElement.scrollWidth>innerWidth+1")
                bad=pg.evaluate(CON,pg.query_selector(sel)) if pg.query_selector(sel) else ['(pas trouvé '+sel+')']
                res.append((tag,name,ov,bad))
            pg.evaluate("openForm();__t9.form.ex=[];__t9.form.perf={};drawForm()");pg.wait_for_timeout(500);pg.click('#redo');pg.wait_for_timeout(500);shot('form','#sheet')
            small.extend((tag,'form',x) for x in pg.evaluate(FS,pg.query_selector('#sheet')))
            if pg.locator('#s9add').count():
                pg.click('#s9add');pg.wait_for_timeout(400);shot('picker','#sheet');small.extend((tag,'picker',x) for x in pg.evaluate(FS,pg.query_selector('#sheet')));pg.evaluate("s9Pick(0)");pg.wait_for_timeout(300)
            pg.locator('#sheet .s9c').first.scroll_into_view_if_needed();pg.wait_for_timeout(200);shot('table','#sheet')
            pg.click('#ok');pg.wait_for_timeout(5200);shot('resume','#gsheet')
            if pg.locator('#gsheet.open').count():pg.locator('#gsheet.open button').last.click();pg.wait_for_timeout(400)
            pg.evaluate("location.hash='#nutrition'");pg.wait_for_timeout(700);pg.fill('#nt9in','3 oeufs, 1 banane et 200 g de riz');pg.press('#nt9in','Enter');pg.wait_for_timeout(500);shot('nutri','#vNut')
            small.extend((tag,'nutri',x) for x in pg.evaluate(FS,pg.query_selector('#vNut')))
            pg.evaluate("location.hash='#stats'");pg.wait_for_timeout(900)
            g=pg.locator('[data-db9g="r"]').first
            if g.count():
                g.scroll_into_view_if_needed();bb=g.bounding_box();pg.mouse.click(bb['x']+bb['width']*0.3,bb['y']+bb['height']/2);pg.wait_for_timeout(300)
            shot('progres','#vGr')
            pg.evaluate("location.hash='#programmes'");pg.wait_for_timeout(900)
            if pg.locator('[data-pla="edit:pA"]').count():
                pg.click('[data-pla="edit:pA"]');pg.wait_for_timeout(700);shot('editeur','#gsheet')
                small.extend((tag,'editeur',x) for x in pg.evaluate(FS,pg.query_selector('#gsheet')))
                pg.fill('#gbox input[data-pladd]',"Pompes") if pg.locator('#gbox input[data-pladd]').count() else None
                ad=pg.locator('#gbox [data-pla^="addx"]')
                if ad.count():ad.first.click();pg.wait_for_timeout(400)
                pg.click('#gbox [data-pla="save"]');pg.wait_for_timeout(700);shot('apercu','#gsheet')
            else:res.append((tag,'editeur',False,['(pas de bouton Modifier)']))
            ctx.close()
    b.close()
nb=0
for tag,name,ov,bad in res:
    if ov or bad:nb+=1;print(tag,name,'DEBORDE' if ov else '',bad)
print('PETITS CHAMPS',small[:20])
print('écrans',len(res),'à revoir',nb,'petits',len(small),'ERR',errs[:5])
