#!/usr/bin/env python3
"""Film de l'ouverture dans WebKit, la famille de moteur de Safari (v9.3, B-073 : « des flash d'écrans blancs » avant l'animation de traction).
  python3 dev/tools/film_wk.py                         la version construite, thème hiver, 3 passages (environ 40 s)
  python3 dev/tools/film_wk.py ete 3 origin/main       la même chose, puis la version publiée, pour comparer
  ATTENTE=150 DEBIT=1500 python3 dev/tools/film_wk.py  avec un mauvais réseau (150 ms avant chaque réponse, 1 500 Ko/s)
Comme sur un téléphone qui a déjà l'appli : première visite avec un carnet de 6 mois, fenêtre fermée, puis appli rouverte à froid et filmée à 60 images
par seconde. Une bande sous la page devient verte à l'instant où l'adresse est demandée : tous les temps partent de là.
« personnage » : première image avec le personnage dans son cadre ; « images vides après » : images d'une seule couleur revenues ensuite (il en faut 0).
Hors du contrôle qualité (qui a son film dans Chromium, ouverture.py) : à refaire quand le démarrage change, sans rien d'autre en marche.
WebKitGTK sous Linux, présenté comme un iPhone : ni Safari ni un vrai iPhone. Moteur à installer : voir webkit.py."""
import sys,os,json,time
MOI=os.path.abspath(__file__)
def fenetre(url,dos,mode,duree):
    """partie lancée à part, avec le Python du système : une fenêtre WebKit qui garde ses données d'une visite à l'autre"""
    import gi
    gi.require_version('Gtk','3.0');gi.require_version('WebKit2','4.1')
    from gi.repository import Gtk,Gdk,WebKit2,GLib
    x=WebKit2.WebContext.new_with_website_data_manager(WebKit2.WebsiteDataManager(base_data_directory=dos+'/d',base_cache_directory=dos+'/c'));m=WebKit2.UserContentManager()
    if mode=='visite':m.add_script(WebKit2.UserScript.new(open(dos+'/avant.js',encoding='utf-8').read(),WebKit2.UserContentInjectedFrames.TOP_FRAME,WebKit2.UserScriptInjectionTime.START,None,None))
    v=WebKit2.WebView(web_context=x,user_content_manager=m);r=v.get_settings();r.set_hardware_acceleration_policy(WebKit2.HardwareAccelerationPolicy.NEVER);r.set_user_agent(open(dos+'/ua').read())
    couleur=lambda g:z.override_background_color(Gtk.StateFlags.NORMAL,Gdk.RGBA(0,g,0,1))
    w=Gtk.Window();w.set_decorated(False);w.set_default_size(390,856);b=Gtk.Box(orientation=Gtk.Orientation.VERTICAL);v.set_size_request(390,844);b.pack_start(v,True,True,0)
    z=Gtk.EventBox();z.set_size_request(390,12);couleur(0);b.pack_start(z,False,False,0);w.add(b);w.show_all();w.move(0,0)
    GLib.timeout_add(100 if mode=='visite' else 900,lambda:(couleur(1),v.load_uri(url)) and False)
    def lu(q,res):
        try:print(q.evaluate_javascript_finish(res).to_string(),flush=True)
        except Exception as e:print(json.dumps({'erreur':str(e)[:200]}),flush=True)
        Gtk.main_quit()
    ETAT="JSON.stringify({version:(document.documentElement.innerHTML.match(/const APP_V='([\\d.]+)'/)||[])[1]||'?',copie:!!(navigator.serviceWorker&&navigator.serviceWorker.controller),seances:JSON.parse(localStorage.getItem('carnet-seances')||'{}').sessions?.length||0})"
    GLib.timeout_add(int(duree*1000),lambda:v.evaluate_javascript(ETAT,-1,None,None,None,lu) and False);Gtk.main()
if sys.argv[1:2]==['--fenetre']:fenetre(sys.argv[2],sys.argv[3],sys.argv[4],float(sys.argv[5]));sys.exit()
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(MOI))
import subprocess,tempfile,shutil,gzip,threading,io,tarfile
from http.server import SimpleHTTPRequestHandler
import numpy as np
import copie,jeux,webkit
L,H,IPS=390,856,60;ATT,DEB=float(os.environ.get('ATTENTE',0))/1000,float(os.environ.get('DEBIT',0))*1024;TOUR=threading.Lock()
class Lent(copie.Muet):
    """mauvais réseau : une attente avant chaque réponse, un débit partagé, les textes compressés comme sur le site"""
    def do_GET(s):
        time.sleep(ATT);p=s.translate_path(s.path.split('?')[0]);p=os.path.join(p,'index.html') if os.path.isdir(p) else p
        if not os.path.isfile(p):return s.send_error(404)
        b=open(p,'rb').read();t=s.guess_type(p);s.send_response(200);s.send_header('Content-Type',t)
        if 'text' in t or 'javascript' in t or 'json' in t:b=gzip.compress(b,5);s.send_header('Content-Encoding','gzip')
        s.send_header('Content-Length',str(len(b)));s.end_headers()
        for i in range(0,len(b),16384):
            if DEB:
                with TOUR:time.sleep(len(b[i:i+16384])/DEB)
            s.wfile.write(b[i:i+16384])
def film(nom,url,th,N):
    d=jeux.donnees('moyen');d.update({'splash':'anim','onb':1,'th':th,'thA':0});dos=tempfile.mkdtemp(prefix='carnet-film-');open(dos+'/ua','w').write(webkit.UA)
    open(dos+'/avant.js','w',encoding='utf-8').write("if(!localStorage.getItem('carnet-seances')){localStorage.setItem('carnet-seances',%s);['carnet-info','carnet-inst'].forEach(k=>localStorage.setItem(k,'1'));localStorage.setItem('carnet-bkn',String(Date.now()))}"%json.dumps(json.dumps(d)))
    r,w=os.pipe();xv=subprocess.Popen(['Xvfb','-displayfd',str(w),'-screen','0','%dx%dx24'%(L,H),'-nolisten','tcp'],pass_fds=(w,),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);os.close(w)
    with os.fdopen(r) as f:n=f.readline().strip()
    ouvre=lambda mode,s:json.loads(subprocess.run([webkit.python(),MOI,'--fenetre',url,dos,mode,str(s)],env=webkit.PROPRE(DISPLAY=':'+n,GDK_BACKEND='x11',NO_AT_BRIDGE='1',HOME=dos),stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,timeout=s+30).stdout or '{}')
    try:
        e=ouvre('visite',13 if ATT or DEB else 6)
        if not e.get('copie') or not e.get('seances'):return print(nom,'première visite incomplète :',e)
        for k in range(1,N+1):
            time.sleep(.6);q=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','x11grab','-draw_mouse','0','-framerate',str(IPS),'-video_size','%dx%d'%(L,H),'-i',':'+n,'-t','5.5','-vf','scale=195:428:flags=area','-pix_fmt','rgb24','-f','rawvideo',dos+'/film'],stdin=subprocess.DEVNULL)
            time.sleep(.25);e=ouvre('film',4.5);q.wait(timeout=30);A=np.fromfile(dos+'/film',dtype=np.uint8);A=A[:len(A)//(195*428*3)*(195*428*3)].reshape(-1,428,195,3)
            b=A[:,425].mean(1);V=np.nonzero((b[:,1]>200)&(b[:,0]<60))[0]
            if not len(V):print(nom,'passage',k,': départ jamais vu');continue
            # part de l'écran qui n'est pas la couleur du fond : le titre seul en couvre 1 %, le personnage dans son cadre 14 %
            P=[];F=[]
            for z in A[V[0]:V[-1]+1,:421].astype(np.int16):m=np.median(z.reshape(-1,3),axis=0);P.append((np.abs(z-m).max(2)>14).mean());F.append('blanc' if m.mean()>225 else 'noir' if m.mean()<32 else 'couleur')
            deb=next((i for i,x in enumerate(P) if x>.004),None);per=next((i for i,x in enumerate(P) if x>.06),None);ms=lambda i:None if i is None else round(i*1000/IPS)
            print('%s %s, %s, passage %d : première image dessinée à %s ms, personnage à %s ms, écran %s avant, %d image(s) vide(s) après'%(nom,e.get('version'),th,k,ms(deb),ms(per),F[0],sum(x<=.004 for x in P[deb or 0:])),flush=True)
    finally:xv.terminate();shutil.rmtree(dos,ignore_errors=True)
if ATT or DEB:copie.Muet=Lent   # copie.site sert alors les fichiers avec ce serveur-ci
if __name__=='__main__':
    if not webkit.python():print('WebKit absent : film impossible ici (voir webkit.py)');sys.exit(3)
    th=sys.argv[1] if len(sys.argv)>1 else 'hiver';N=int(sys.argv[2]) if len(sys.argv)>2 else 3
    with copie.site() as u:film('construite',u,th,N)
    if len(sys.argv)>3:
        t=tempfile.mkdtemp(prefix='carnet-ref-')
        try:
            tarfile.open(fileobj=io.BytesIO(subprocess.run(['git','archive',sys.argv[3]],cwd=copie.RAC,capture_output=True,check=True).stdout)).extractall(t,filter='data')
            with copie.site(t) as u:film(sys.argv[3],u,th,N)
        finally:shutil.rmtree(t,ignore_errors=True)
