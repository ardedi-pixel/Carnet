#!/usr/bin/env python3
"""Images à partager (séance, semaine, mois, record, pochette) : rien de caché, rien de coupé, texte lisible, dans les 12 thèmes, avec des données longues.
  python3 dev/tools/copie.py python3 dev/tools/images.py                 tout (environ 30 s)
  python3 dev/tools/copie.py python3 dev/tools/images.py minimal photos  un thème, images écrites dans dev/tools/out/images/
Comment : chaque texte dessiné est noté avec sa place. À la fin, les pixels de cette place doivent être les mêmes qu'au moment où il a été écrit : sinon quelque chose le couvre."""
import os,sys,re,base64,time
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lisible as L
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out','images')
NOTE="""()=>{const P=CanvasRenderingContext2D.prototype,V=new WeakMap(),ft=P.fillText,tb=HTMLCanvasElement.prototype.toBlob;window.__im=[];
 const lin=c=>{c/=255;return c<=.04045?c/12.92:((c+.055)/1.055)**2.4},lum=(r,g,b)=>.2126*lin(r)+.7152*lin(g)+.0722*lin(b),teinte=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
 const lit=(g,b)=>{const x=Math.max(0,Math.floor(b[0])),y=Math.max(0,Math.floor(b[1])),X=Math.min(g.canvas.width,Math.ceil(b[2])),Y=Math.min(g.canvas.height,Math.ceil(b[3]));return X>x&&Y>y?g.getImageData(x,y,X-x,Y-y).data:null};
 P.fillText=function(t,x,y,...a){const s=trS(String(t));if(!V.has(this))V.set(this,[]);
  const m=this.measureText(t),M=this.getTransform(),q=[[-m.actualBoundingBoxLeft,-m.actualBoundingBoxAscent],[m.actualBoundingBoxRight,-m.actualBoundingBoxAscent],[-m.actualBoundingBoxLeft,m.actualBoundingBoxDescent],[m.actualBoundingBoxRight,m.actualBoundingBoxDescent]].map(([p,r])=>[M.a*(x+p)+M.c*(y+r)+M.e,M.b*(x+p)+M.d*(y+r)+M.f]),
   b=[Math.min(...q.map(z=>z[0])),Math.min(...q.map(z=>z[1])),Math.max(...q.map(z=>z[0])),Math.max(...q.map(z=>z[1]))],fond=lit(this,b);
  teinte.clearRect(0,0,1,1);teinte.fillStyle=this.fillStyle;teinte.fillRect(0,0,1,1);const c=teinte.getImageData(0,0,1,1).data,al=c[3]/255*this.globalAlpha,R=[];
  if(fond)for(let i=0;i<fond.length;i+=16){const e=[0,1,2].map(k=>fond[i+k]*(1-al)+c[k]/(c[3]/255||1)*al),A=lum(...e),B=lum(fond[i],fond[i+1],fond[i+2]);R.push((Math.max(A,B)+.05)/(Math.min(A,B)+.05))}
  R.sort((u,v)=>u-v);ft.call(this,t,x,y,...a);V.get(this).push({s,b,fond,taille:+this.font.match(/([\\d.]+)px/)[1],gras:+(this.font.match(/\\b(\\d00)\\b/)||[0,400])[1]>=700,k:R[Math.floor(R.length*.05)]||21,apres:lit(this,b)})};
 HTMLCanvasElement.prototype.toBlob=function(f,...a){const g=this.getContext('2d'),W=this.width,H=this.height,o=[];
  for(const t of V.get(g)||[]){const d=lit(g,t.b),e=(p,q,i)=>Math.abs(p[i]-q[i])+Math.abs(p[i+1]-q[i+1])+Math.abs(p[i+2]-q[i+2]);let n=0,tot=0;if(d&&t.apres)for(let i=0;i<d.length;i+=4)if(e(t.apres,t.fond,i)>60){tot++;if(e(d,t.apres,i)>90)n++}
   n=tot?Math.round(n/tot*1000)/10:0; /* % de l'encre du texte changée ensuite */
   o.push({s:t.s,dehors:t.b[0]<-1||t.b[1]<-1||t.b[2]>W+1||t.b[3]>H+1,couvert:n,k:t.k,mini:t.taille*390/Math.min(W,1080)>=(t.gras?18.66:24)?3:4.5,px:t.taille})}
  window.__im={o,png:this.toDataURL('image/png')}}}"""
JEU="""([l,m,long])=>{document.getElementById('splash')?.remove();const S=__t9.S,T=['classique','pyramide','emom','controle','explo','force'],s=S.sessions[S.sessions.length-1],t=new Date().toLocaleDateString('sv-SE');S.lang=l;s.date=t;s.types=T;
 if(long){const N=['Développé couché',l==='en'?'Soulevé de terre jambes tendues':'Soulevé de terre roumain à la barre',l==='en'?'Tractions australiennes':'Tractions lestées prise large','Dips','Pompes','Montées de jambes','Rowing haltère','Élévations latérales haltères'];s.ex=N;s.perf={};N.forEach((n,i)=>s.perf[n]={s:5,r:12,kg:102.5,sets:[1,2,3,4,5].map(k=>({r:7+k,kg:102.5}))});s.dur=155}
 S.sessions.slice(-14,-1).forEach((x,i)=>{x.types=[T[i%6]];x.date=m+'-'+String(2+i*2).padStart(2,'0');if(long)x.dur=175});__t9.save();render();window.__sid=s.id}"""
def theme(a):
    th,lang,mois,long,photos=a;out=[];n=0
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=L.CH);c,g=L.ouvre(b,th);g.evaluate(NOTE);g.evaluate(JEU,[lang,mois,long]);g.wait_for_timeout(150)
        for k,q in(('sess','__sid'),('week','weekKey9'),('month',"'%s'"%mois),('rec',"{name:%r,prev:97.5,v:102.5,unit:'kg'}"%(('Soulevé de terre jambes tendues' if lang=='en' else 'Soulevé de terre roumain à la barre') if long else 'Dips'))):
            if q=='weekKey9':q="(()=>{const d=new Date();d.setDate(d.getDate()-(d.getDay()+6)%7);return d.toLocaleDateString('sv-SE')})()"
            for f in ['story','carre','postale']+['album']*(k=='month'):
                g.evaluate("()=>{window.__im=null;sharePick('%s',%s)}"%(k,q));g.wait_for_timeout(100);g.evaluate("f=>document.querySelector('.sheet.open [data-shf='+f+']').click()",f)
                for _ in range(100):
                    r=g.evaluate("()=>window.__im&&window.__im.o?window.__im:null")
                    if r:break
                    g.wait_for_timeout(60)
                else:out.append((k+' '+f,'image jamais créée'));continue
                n+=1
                if photos:os.makedirs(OUT,exist_ok=True);open(os.path.join(OUT,'%s_%s_%s_%s.png'%(th,lang,k,f)),'wb').write(base64.b64decode(r['png'].split(',')[1]))
                for t in r['o']:
                    if t['dehors']:out.append((k+' '+f,'sort de l\'image : « %s »'%t['s']))
                    if t['couvert']>1:out.append((k+' '+f,'caché par un autre dessin (%.1f %%) : « %s »'%(t['couvert'],t['s'])))
                    if t['k']<t['mini']-.05:out.append((k+' '+f,'peu lisible, %.2f (il faut %s) : « %s » %d px'%(t['k'],t['mini'],t['s'],t['px'])))
                    if re.match(r'^[\d\s.,:hms+≈kgin]*…$',t['s']):out.append((k+' '+f,'chiffre coupé : « %s »'%t['s']))
                    if lang=='en' and re.search(r'[éèêàçùœ]|\b(Tractions|Pompes|Salle|SALLE|séances?|semaine|rép)\b',t['s']):out.append((k+' '+f,'français dans l\'image en anglais : « %s »'%t['s']))
        for e in g.er:out.append(('','erreur : '+e))
        b.close()
    return '%s %s%s'%(th,lang,' long' if long else ''),n,out
if __name__=='__main__':
    a=sys.argv[1:];TH=[t for t in a if t in L.THEMES] or L.THEMES;t0=time.time();G={};n=0
    J=[(t,'en' if i%3==1 else 'fr','2026-08' if i%2 else '2027-02',i%2,'photos' in a) for i,t in enumerate(TH)]+([(TH[0],'en','2026-08',1,'photos' in a)] if len(TH)>1 else [])
    with ProcessPoolExecutor(4) as ex:
        for q,k,o in ex.map(theme,J):
            n+=k
            for e,m in o:G.setdefault((e,re.sub(r'[\d.]+ \(il|\([\d.]+ %\)','',m)),[]).append((q,m))
    for (e,_),l in sorted(G.items()):print('  ✗ %-14s %s   [%s]'%(e,l[0][1],', '.join(x[0] for x in l)))
    print('IMAGES :',n,'images,',len(G),'problème(s), %.0f s'%(time.time()-t0));sys.exit(1 if G or not n else 0)
