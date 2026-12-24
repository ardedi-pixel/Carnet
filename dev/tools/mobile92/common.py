# Outils communs aux audits / tests mobiles 9.1 (toucher réel via CDP)
import os,json,datetime as dt
from playwright.sync_api import sync_playwright
U=os.environ.get('CARNET','http://127.0.0.1:8768/')
TK=dt.date.today().isoformat()
def DD(n):return (dt.date.today()+dt.timedelta(days=n)).isoformat()
LONG=['Développé couché incliné prise serrée avec haltères','Tractions australiennes pronation avec gilet lesté de 10 kg','Squat bulgare','Rowing haltère','Élévations latérales à la poulie basse unilatérales']
def seed(extra=None):
    d=json.load(open('../../seed.json'));d['musSeen']=2;pm=(dt.date.today().replace(day=1)-dt.timedelta(days=1));d['bilanSeen']=pm.isoformat()[:7]
    d['sessions'].append({'id':'sLong','date':DD(-1),'place':'salle','types':['force'],'ex':LONG,'perf':{x:{'s':3,'r':8,'kg':20,'sets':[{'r':8,'kg':20},{'r':8,'kg':20},{'r':8,'kg':20}]} for x in LONG},'dur':60})
    if extra:d.update(extra)
    return d
DEV=['iPhone SE (3rd gen)','iPhone 15','iPhone 15 Pro Max','Pixel 7','Galaxy S24']
def ctx_for(b,name,data,lang='fr'):
    import playwright.sync_api as _
    with sync_playwright() as _p:pass
    return None
def open_dev(p,b,name,data):
    dsc=dict(p.devices[name]);dsc.pop('default_browser_type',None)
    c=b.new_context(**dsc,locale='fr-BE')
    c.add_init_script('window.__noSum9=1;if(!sessionStorage.getItem("seeded")){localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(data))+');localStorage.setItem("carnet-info","x");localStorage.setItem("carnet-inst","1");localStorage.setItem("carnet-bkn",String(Date.now()));sessionStorage.setItem("seeded","1")}')
    pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(2500)
    cdp=c.new_cdp_session(pg)
    return c,pg,cdp,errs
def tap(pg,cdp,sel=None,xy=None,wait=350):
    if sel is not None:
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();b=el.bounding_box();xy=(b['x']+b['width']/2,b['y']+b['height']/2)
    x,y=xy
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    pg.wait_for_timeout(wait)
def drag(pg,cdp,x0,y0,x1,y1,steps=24,hold=0,pre=0):
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x0,'y':y0}]})
    if pre:pg.wait_for_timeout(pre)
    for i in range(1,steps+1):
        x=x0+(x1-x0)*i/steps;y=y0+(y1-y0)*i/steps
        cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y}]});pg.wait_for_timeout(16)
    if hold:
        for i in range(hold//50):
            cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x1,'y':y1+(i%2)}]});pg.wait_for_timeout(50)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(400)
# mesures d'ergonomie sur l'écran visible
MEAS=r"""(root)=>{root=root||document.body;const vis=e=>{const r=e.getBoundingClientRect();if(r.width<1||r.height<1)return null;if(r.bottom<0||r.top>innerHeight||r.right<0||r.left>innerWidth)return null;const cs=getComputedStyle(e);if(cs.visibility==='hidden'||+cs.opacity===0||cs.pointerEvents==='none')return null;if(e.closest('[hidden],[inert],[aria-hidden="true"]'))return null;return r};
const lab=e=>(e.getAttribute('aria-label')||e.textContent||e.getAttribute('placeholder')||e.id||e.className||'').toString().trim().replace(/\s+/g,' ').slice(0,32);
const small=[],tiny=[];for(const e of root.querySelectorAll('button,a[href],[role=button],input:not([type=hidden]),select,textarea,summary,[data-pla],[data-ple]')){const r=vis(e);if(!r)continue;if(e.disabled)continue;
 // zone réelle : le plus grand entre l'élément et un label/parent cliquable qui l'englobe
 let w=r.width,h=r.height;const lb=e.closest('label');if(lb){const q=lb.getBoundingClientRect();w=Math.max(w,q.width);h=Math.max(h,q.height)}
 const m=Math.min(w,h);if(m<24)tiny.push(lab(e)+' '+Math.round(w)+'x'+Math.round(h));else if(m<44)small.push(lab(e)+' '+Math.round(w)+'x'+Math.round(h))}
const hs=[],ns=[],cut=[];for(const e of root.querySelectorAll('*')){const cs=getComputedStyle(e);const r=vis(e);if(!r)continue;
 if(/(auto|scroll)/.test(cs.overflowX)&&e.scrollWidth>e.clientWidth+2)hs.push((e.id||e.className||e.tagName).toString().slice(0,30));
 if(/(auto|scroll)/.test(cs.overflowY)&&e.scrollHeight>e.clientHeight+2){let p=e.parentElement,nest=false;while(p&&p!==document.body){const c2=getComputedStyle(p);if(/(auto|scroll)/.test(c2.overflowY)&&p.scrollHeight>p.clientHeight+2){nest=true;break}p=p.parentElement}if(nest)ns.push((e.id||e.className||e.tagName).toString().slice(0,30))}
 if(cs.textOverflow==='ellipsis'&&e.scrollWidth>e.clientWidth+1)cut.push(e.textContent.trim().slice(0,30))}
return {small:small.length,smallEx:small.slice(0,8),tiny:tiny.length,tinyEx:tiny.slice(0,8),hscroll:[...new Set(hs)].slice(0,6),nested:[...new Set(ns)].slice(0,6),cut:cut.slice(0,6),docOver:document.documentElement.scrollWidth>innerWidth+1}}"""
