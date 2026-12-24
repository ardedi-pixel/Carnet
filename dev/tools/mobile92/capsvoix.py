# Captures 9.2.1 : bouton « Dicter », panneau, test max ; 390x844 et 375x667, 4 saisons + Nuit + Minimal ; débordement et contraste AA. Environ 30 s.
import json,os,datetime as dt
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('../mobile91/caps91.py',encoding='utf-8').read();exec(src[src.index('CON=r"""'):src.index('res=[]')])
S=json.load(open('../../seed.json'));S.update(musSeen=2,bilanSeen=(dt.date.today().replace(day=1)-dt.timedelta(days=1)).isoformat()[:7]);S['tests']={'2026-10':{'Tractions':12,'Dips':20},'2026-11':{'Tractions':13,'Dips':22}}
os.makedirs('out',exist_ok=True);TH=('hiver','printemps','ete','automne','nuit','minimal')
def one(a):
    th,(W,H)=a;R=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');c=b.new_context(viewport={'width':W,'height':H},locale='fr-FR')
        c.add_init_script('window.SpeechRecognition=class{start(){}stop(){}};window.__noSum9=1;localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(dict(S,th=th)))+');["carnet-info","carnet-inst","carnet-bkn"].forEach(x=>localStorage.setItem(x,"1"))')
        g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(os.environ.get('CARNET','http://127.0.0.1:8768/'));g.wait_for_timeout(2600);g.mouse.click(5,5)
        def shot(n,sel):
            g.wait_for_timeout(350);g.screenshot(path='out/%s_%d_%s.png'%(n,W,th));e=g.query_selector(sel);R.append((th,W,n,g.evaluate("document.documentElement.scrollWidth>innerWidth+1"),g.evaluate(CON,e)))
        g.evaluate("__t9.openForm()");g.wait_for_timeout(400);shot('f','#sheet .s9adds')
        g.click('#s9vox');g.wait_for_timeout(300);g.fill('#vxT','4 séries de 12 dips à 10 kilos, tirage menton 8 8 7, échauffement 5 minutes');g.evaluate("document.activeElement.blur()");shot('v','#gbox')
        g.click('[data-vx="close"]');g.evaluate("close()");g.goto(os.environ.get('CARNET','http://127.0.0.1:8768/')+'#records');g.wait_for_timeout(900);g.evaluate("document.getElementById('tstBox').scrollIntoView({block:'center'})");shot('t','#tstBox')
        b.close()
    return R,er
with ThreadPoolExecutor(4) as x:A=list(x.map(one,[(t,s) for s in((390,844),(375,667)) for t in TH]))
bad=0
for R,er in A:
    if er:print('ERREUR',er);bad+=1
    for r in R:
        if r[3] or r[4]:print('PROBLÈME',r);bad+=1
print('captures',sum(len(R) for R,_ in A),'problèmes',bad)
for n in 'fvt':
    W=Image.new('RGB',(400*6,844+677),'#888')
    for j,(w,h) in enumerate(((390,844),(375,667))):
        for i,t in enumerate(TH):W.paste(Image.open('out/%s_%d_%s.png'%(n,w,t)).convert('RGB'),(400*i,854*j))
    W.resize((1600,1014)).save('out/planche_%s.png'%n)
