#!/usr/bin/env python3
"""Copie figée du site, servie sur un port libre le temps d'une commande : on peut continuer à travailler (et reconstruire) pendant que
les tests tournent, et rien ne reste allumé après.
  python3 dev/tools/copie.py python3 dev/tools/robot.py stats      lance la commande avec l'adresse de la copie dans la variable CARNET
  python3 dev/tools/copie.py python3 dev/t16_par.py 6
Dans un programme : with copie.site() as url: …"""
import os,sys,shutil,subprocess,tempfile,threading,contextlib,time
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
os.environ.setdefault('TZ','Europe/Brussels');time.tzset()   # heure de Belgique pour tous les tests et leur navigateur : sans elle, le changement d'heure ne se voit pas (autre pays : TZ=America/New_York devant la commande)
RAC=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
VERSION="(document.documentElement.innerHTML.match(/const APP_V='([\\d.]+)'/)||[])[1]||'?'"   # à évaluer dans une page : la version qui s'est vraiment ouverte
def fichiers():
    """ce qui est publié : fichiers suivis par git et nouveaux, sans ce que _config.yml exclut (notes de projet) ni fichiers cachés"""
    L=subprocess.run(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=RAC,capture_output=True,text=True,check=True).stdout.split('\0')
    return [f for f in L if f and not f.startswith(('dev/','graphify-out/','CLAUDE.md','.','_')) and os.path.isfile(os.path.join(RAC,f))]
def copie(dest):
    for f in fichiers():
        d=os.path.join(dest,f);os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copy2(os.path.join(RAC,f),d)
    return dest
class Muet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def end_headers(self):self.send_header('Cache-Control','no-cache');super().end_headers()
class Serveur(ThreadingHTTPServer):
    daemon_threads=True;request_queue_size=128
    def handle_error(self,*a):pass   # le navigateur coupe parfois une connexion en fermant une page : sans importance
@contextlib.contextmanager
def site(dossier=None):
    """sert une copie figée (ou un dossier déjà prêt) ; renvoie l'adresse, avec / à la fin"""
    tmp=None if dossier else tempfile.mkdtemp(prefix='carnet-copie-');d=dossier or copie(tmp)
    s=Serveur(('127.0.0.1',0),lambda *a,**k:Muet(*a,directory=d,**k));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:yield 'http://127.0.0.1:%d/'%s.server_address[1]
    finally:
        s.shutdown();s.server_close()
        if tmp:shutil.rmtree(tmp,ignore_errors=True)
if __name__=='__main__':
    if len(sys.argv)<2:sys.exit(__doc__)
    with site() as u:r=subprocess.run(sys.argv[1:],env=dict(os.environ,CARNET=u)).returncode
    sys.exit(r)
