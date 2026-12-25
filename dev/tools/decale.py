#!/usr/bin/env python3
"""Rejoue un outil de contrôle comme si on était un autre jour (horloges de Python et du navigateur décalées ensemble) : débuts et fins
de mois, nouvel an, changement d'heure, 29 février. Les bugs de calendrier ne se voient que ces jours-là.
  python3 dev/tools/copie.py python3 dev/tools/decale.py 2027-01-01 dev/tools/chiffres.py 24
  python3 dev/tools/copie.py python3 dev/tools/decale.py "2027-01-01 00:10" dev/tools/hasard.py 40"""
import sys,os,time,datetime as dt,runpy,multiprocessing
multiprocessing.set_start_method('fork')   # les processus lancés par l'outil gardent l'horloge décalée
j,outil=sys.argv[1:3];_t,_l,_s=time.time,time.localtime,time.strftime
os.environ.setdefault('TZ','Europe/Brussels');time.tzset()
K=int(dt.datetime.fromisoformat(j if len(j)>10 else j+' 10:00').timestamp()-_t())
time.time=lambda:_t()+K
time.localtime=lambda s=None:_l(_t()+K if s is None else s)
time.strftime=lambda f,t=None:_s(f,time.localtime() if t is None else t)
_d,_h=dt.date,dt.datetime
class Jour(_d):
    @classmethod
    def today(c):return _d.fromtimestamp(_t()+K)
class Heure(_h):
    @classmethod
    def now(c,tz=None):return _h.fromtimestamp(_t()+K,tz)
    @classmethod
    def today(c):return _h.fromtimestamp(_t()+K)
dt.date,dt.datetime=Jour,Heure
from playwright.sync_api import Browser
_n=Browser.new_context
def contexte(b,**k):
    c=_n(b,**k);c.add_init_script("(()=>{const D=Date,k=%d*1e3;function F(...a){return new.target?(a.length?new D(...a):new D(D.now()+k)):new D(D.now()+k).toString()}F.prototype=D.prototype;F.now=()=>D.now()+k;F.parse=D.parse;F.UTC=D.UTC;window.Date=F})()"%K);return c
Browser.new_context=contexte
sys.argv=sys.argv[2:];sys.path.insert(0,os.path.dirname(os.path.abspath(outil)));runpy.run_path(outil,run_name='__main__')
