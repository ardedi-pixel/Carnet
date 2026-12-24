/* ===================== v9.3 : graphiques, un seul moteur pour toute l'appli =====================
   Remplace six dessins qui se ressemblaient sans être d'accord (vChart, bChart, lineChart, spark, db9Area, db9Bars) et leur
   bulle (chart6). Règles de lecture, les mêmes partout :
   - l'axe du temps suit les vraies dates (avant : une séance = un pas, qu'il y ait 1 jour ou 3 semaines entre deux) ;
   - graduations rondes, entières pour des répétitions ou des secondes (avant : « 10,2 répétitions ») ;
   - une seule couleur ; au plus deux valeurs écrites dans le dessin (le record et la dernière), le reste se lit au doigt ;
   - la valeur touchée s'affiche AU-DESSUS du graphique, jamais sous le doigt, et reste affichée ;
   - beaucoup de séances : la meilleure de chaque semaine (ou de chaque mois), sinon chaque séance ;
   - description en texte pour VoiceOver et TalkBack ; aucune animation si le téléphone les limite.
   grLine(id, points, o) : courbe    · point {d:'AAAA-MM-JJ', v, a, b} (a : valeur lue, b : date ou détail)
   grBars(id, barres, o) : barres    · barre {v, l, a, b, hi} (l : repère sous la barre, hi : couleur pleine)
   grSpark(valeurs)      : petite courbe d'une ligne de liste (renvoie le texte du SVG)
   o.ser : plusieurs courbes sur la même échelle [[{d, v}], …] ; les points passés à grLine servent alors à la lecture au doigt (une date, toutes ses valeurs)
   o : fmt (valeur écrite), ax (valeur sur l'axe), int (valeurs entières), steps (pas possibles), goal {v, l} (l facultatif : texte posé sur la ligne), to (dernier jour), h, lab, def {a, b}, low (plus bas = mieux), plain (pas de « meilleure valeur » : mesures du corps), flat (écart minimal affiché) */
import { $, esc, fmtN, LOC, parse, wkOf, trS } from './app'
const ms=d=>parse(d).getTime(),rd=v=>v.toFixed(1);let nG=0;
/* graduations rondes qui couvrent [mn, mx], environ n intervalles */
function grTicks(mn,mx,n,o){o=o||{};const raw=Math.max(1e-6,(mx-mn)/Math.max(1,n));let st;
  if(o.steps)st=o.steps.find(s=>s>=raw-1e-9)||o.steps[o.steps.length-1]*Math.ceil(raw/o.steps[o.steps.length-1]);
  else{const p=Math.pow(10,Math.floor(Math.log10(raw)));st=[1,2,2.5,5,10].map(k=>k*p).find(s=>s>=raw-1e-9&&(!o.int||s>=1&&Number.isInteger(s)))||1}
  const L=[];for(let v=Math.floor(mn/st+1e-9)*st;L.length<14;v+=st){L.push(Math.round(v*1e6)/1e6);if(v>=mx-1e-9)break}return L}
/* repères de temps : jours (courte durée), mois, puis années ; {t, l} */
function grDates(t0,t1,max){const J=864e5,days=(t1-t0)/J,L=[],loc=LOC(),dm=t=>new Date(t).toLocaleDateString(loc,{day:'numeric',month:'short'});
  if(days<1)return [{t:t0,l:dm(t0)}];
  if(days<=56){const st=Math.max(1,Math.ceil(days/Math.max(1,max-1)/7)*7);if(days<7)return [{t:t0,l:dm(t0)},{t:t1,l:dm(t1)}];for(let i=0;;i++){const d=new Date(t1);d.setDate(d.getDate()-i*st);if(d.getTime()<t0-J*.4)break;L.unshift({t:d.getTime(),l:dm(d)})}return L}
  const a=new Date(t0),n=days/30.4,st=[1,2,3,6,12,24].find(s=>n/s<=max)||60;let y=a.getFullYear(),m=a.getMonth()+1;
  for(let k=0;k<600;k++,m++){if(m>11){m-=12;y++}const d=new Date(y,m,1);if(d.getTime()>t1)break;if((y*12+m)%st)continue;L.push({t:d.getTime(),l:st>=12||(m===0&&days>330)?String(y):d.toLocaleDateString(loc,{month:'short'})})}
  return L.length?L:[{t:t0,l:dm(t0)},{t:t1,l:dm(t1)}]}
/* séances -> points du dessin : chaque séance si elles sont peu nombreuses, sinon la meilleure de la semaine ou du mois.
   val(r) : valeur ; low : la plus petite est la meilleure (assistance) */
export function grPoints(R,val,low){const L=R.map(r=>({d:r.d,v:val(r),r})).filter(p=>p.v>0);if(!L.length)return {g:'j',P:[]};
  const span=(ms(L[L.length-1].d)-ms(L[0].d))/864e5,g=L.length<=16?'j':span<=250?'s':'m',m=new Map();
  L.forEach(p=>{const k=g==='j'?p.d:g==='s'?wkOf(p.d):p.d.slice(0,7),q=m.get(k);if(!q||(low?p.v<q.v:p.v>q.v))m.set(k,p)});
  return {g,P:[...m.values()].sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:0)}}
/* courbe douce qui ne dépasse jamais les valeurs réelles (interpolation monotone) */
function curve(P){const n=P.length,pt=p=>rd(p[0])+' '+rd(p[1]);if(n<3)return 'M'+P.map(pt).join('L');const h=[],m=[],t=[];
  for(let i=0;i<n-1;i++){h[i]=P[i+1][0]-P[i][0]||1e-6;m[i]=(P[i+1][1]-P[i][1])/h[i]}t[0]=m[0];t[n-1]=m[n-2];
  for(let i=1;i<n-1;i++)t[i]=m[i-1]*m[i]<=0?0:3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/m[i-1]+(h[i]+2*h[i-1])/m[i]);
  let d='M'+pt(P[0]);for(let i=0;i<n-1;i++){const k=h[i]/3;d+='C'+rd(P[i][0]+k)+' '+rd(P[i][1]+t[i]*k)+' '+rd(P[i+1][0]-k)+' '+rd(P[i+1][1]-t[i+1]*k)+' '+pt(P[i+1])}return d}
const FS=()=>parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--fs'))||1;
const txt=(x,y,s,c,a)=>'<text x="'+rd(x)+'" y="'+rd(y)+'"'+(c?' class="'+c+'"':'')+(a?' text-anchor="'+a+'"':'')+'>'+esc(s)+'</text>';
function read(box,i){const s=box._g,r=box.querySelector('.gr9r');if(!r)return;const p=i<0?s.o.def||s.P[s.P.length-1]:s.P[i];r.innerHTML=p?'<b>'+esc(p.a||'')+'</b><span>'+esc(p.b||'')+'</span>':''}
function axis(s,W,tk,Y,L,R){return tk.map(v=>'<line class="gx" x1="'+rd(L)+'" x2="'+rd(W-R)+'" y1="'+rd(Y(v))+'" y2="'+rd(Y(v))+'"/>'+txt(L-8,Y(v)+4,s.ax(v),'','end')).join('')}
function goalLine(s,W,Y,L,R){const g=s.o.goal;return !s.goal?'':'<line class="gl" x1="'+rd(L)+'" x2="'+rd(W-R)+'" y1="'+rd(Y(g.v))+'" y2="'+rd(Y(g.v))+'"/>'+(g.l?txt(L+4,Y(g.v)-6,g.l,'g'):'')}
function gutter(s,tk){return Math.ceil(Math.max(...tk.map(v=>s.ax(v).length))*6.9*FS())+12}
/* --- courbe --- */
function drawLine(box,W,H,svg){const s=box._g,P=s.P,o=s.o,SR=o.ser||[P],n=P.length,vs=SR.flatMap(L=>L.map(p=>p.v)),hi=Math.max(...vs),lo=Math.min(...vs),k=FS(),flat=o.flat||(o.int?3:Math.max(2,hi*.05));
  s.goal=o.goal&&o.goal.v>0&&o.goal.v<=hi+Math.max(hi-lo,hi*.3)*1.5&&o.goal.v>=lo-Math.max(hi-lo,hi*.3)*1.5;
  let mn=s.goal?Math.min(lo,o.goal.v):lo,mx=s.goal?Math.max(hi,o.goal.v):hi;if(mx-mn<flat){const c=(mx+mn)/2;mn=c-flat/2;mx=c+flat/2}const pd=(mx-mn)*.1;
  const tk=grTicks(Math.max(0,mn-pd),mx+pd*.4,3,o),y0=tk[0],y1=tk[tk.length-1],L=gutter(s,tk),R=14,Tp=24*k,B=24*k,Y=v=>Tp+(H-Tp-B)*(1-(v-y0)/((y1-y0)||1));
  const t0=ms(P[0].d),t1=Math.max(ms(P[n-1].d),o.to?ms(o.to):0),X=t=>n<2&&t1<=t0?L+(W-L-R)/2:L+(t-t0)/((t1-t0)||1)*(W-L-R),at=L=>L.map(p=>[X(ms(p.d)),Y(p.v)]),Q=at(P);s.Q=Q;s.C=o.ser?P.map(p=>at(SR.map(L=>L.find(z=>z.d===p.d)).filter(Boolean))):Q.map(q=>[q]);
  const gid='gr9g'+(++nG);let g='<defs><linearGradient id="'+gid+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0"/><stop offset="1"/></linearGradient></defs>'+axis(s,W,tk,Y,L,R);
  let px=-99;grDates(t0,t1,Math.max(2,Math.floor((W-L-R)/(66*k)))).forEach(q=>{let x=X(q.t),a='middle';const w=q.l.length*6.4*k/2;if(x-w<L-6){x=L-4;a='start'}else if(x+w>W-2){x=W-2;a='end'}const left=a==='middle'?x-w:a==='end'?x-2*w:x;if(left<px+8)return;px=left+2*w;g+=txt(x,H-6,q.l,'',a)});
  if(o.ser){svg.innerHTML=g+goalLine(s,W,Y,L,R)+SR.map((l,j)=>{if(!l.length)return '';const q=at(l),z=q[q.length-1];return (q.length>1?'<path class="ln s'+j+'" d="'+curve(q)+'"/>':'')+(q.length<=12?q.slice(0,-1).map(c=>'<circle class="dp s'+j+'" cx="'+rd(c[0])+'" cy="'+rd(c[1])+'" r="3"/>').join(''):'')+'<circle class="last s'+j+'" cx="'+rd(z[0])+'" cy="'+rd(z[1])+'" r="5"/>'}).join('')+'<g class="cur"></g>';return}
  if(n>1){const d=curve(Q);g+='<path class="ar" d="'+d+'L'+rd(Q[n-1][0])+' '+rd(H-B)+'L'+rd(Q[0][0])+' '+rd(H-B)+'Z" fill="url(#'+gid+')"/>'+goalLine(s,W,Y,L,R)+'<path class="ln" pathLength="1" d="'+d+'"/>'}else g+=goalLine(s,W,Y,L,R);
  const il=n-1,ex=o.low?lo:hi,ib=o.plain||vs[il]===ex?il:vs.indexOf(ex),f=s.f;if(n<=12)Q.forEach((q,i)=>{if(i!==ib&&i!==il)g+='<circle class="dp" cx="'+rd(q[0])+'" cy="'+rd(q[1])+'" r="3"/>'});
  const lab=(i,dn)=>{const t=f(P[i].v),w=t.length*7.6*k/2;return txt(Math.min(W-2-w,Math.max(L+w,Q[i][0])),Q[i][1]+(dn?20*k:-11),t,'v','middle')};
  if(ib!==il)g+='<circle class="best" cx="'+rd(Q[ib][0])+'" cy="'+rd(Q[ib][1])+'" r="4.5"/>'+lab(ib);
  g+='<circle class="last" cx="'+rd(Q[il][0])+'" cy="'+rd(Q[il][1])+'" r="5"/>';
  const near=ib!==il&&Math.abs(Q[ib][0]-Q[il][0])<(f(P[ib].v).length+f(P[il].v).length)*4.4*k+8;const desc=il>0&&Q[il][1]-Q[il-1][1]>4;g+=lab(il,(near||desc)&&Q[il][1]<H-B-24*k); /* la courbe descend vers la dernière valeur : le chiffre passe dessous, sinon il est posé sur le trait */
  svg.innerHTML=g+'<g class="cur"></g>'}
/* --- barres --- */
function drawBars(box,W,H,svg){const s=box._g,P=s.P,o=s.o,n=P.length,k=FS(),hi=Math.max(o.floor||1,...P.map(p=>p.v));s.goal=o.goal&&o.goal.v>0&&o.goal.v<=hi*2.5;
  const tk=grTicks(0,Math.max(hi,s.goal?o.goal.v:0),3,o),y1=tk[tk.length-1],L=gutter(s,tk),R=4,Tp=22*k,B=24*k,Y=v=>Tp+(H-Tp-B)*(1-v/(y1||1)),sl=(W-L-R)/n,w=Math.max(2,Math.min(24,sl*.72,sl-2)),yb=Y(0);s.Q=P.map((p,i)=>[L+sl*(i+.5),Y(p.v)]);
  let g=axis(s,W,tk,Y,L,R),px=-99;P.forEach((p,i)=>{const x=s.Q[i][0]-w/2,y=Y(p.v),h=yb-y,r=Math.min(4,w/2,h);
    g+=p.v>0?'<path class="ba'+(p.hi===false?' lo':'')+'" style="--i:'+i+'" d="M'+rd(x)+' '+rd(yb)+'V'+rd(y+r)+'Q'+rd(x)+' '+rd(y)+' '+rd(x+r)+' '+rd(y)+'H'+rd(x+w-r)+'Q'+rd(x+w)+' '+rd(y)+' '+rd(x+w)+' '+rd(y+r)+'V'+rd(yb)+'Z"/>':'<rect class="no" x="'+rd(x)+'" y="'+rd(yb-2)+'" width="'+rd(w)+'" height="2"/>'});
  P.forEach((p,i)=>{if(!p.l)return;const hw=p.l.length*6.4*k/2,x=Math.min(W-2-hw,Math.max(L-4+hw,s.Q[i][0]));if(x-hw<px+8)return;px=x+hw;g+=txt(x,H-6,p.l,'','middle')});
  const ib=P.reduce((b,p,i)=>p.v>P[b].v?i:b,0);if(P[ib].v>0){const t=s.f(P[ib].v),hw=t.length*7.6*k/2;g+=txt(Math.min(W-2-hw,Math.max(L+hw,s.Q[ib][0])),Y(P[ib].v)-8,t,'v','middle')}
  svg.innerHTML=g+goalLine(s,W,Y,L,R)+'<g class="cur"></g>'}
function draw(box){const s=box._g,svg=box.querySelector('svg'),W=svg.clientWidth,H=svg.clientHeight;if(!W||!H||!s.P.length)return;(s.k==='b'?drawBars:drawLine)(box,W,H,svg);s.W=W;s.H=H;if(s.i>=0)mark(box,s.i)}
/* point ou barre lu au doigt */
function mark(box,i){const s=box._g,svg=box.querySelector('svg'),c=svg.querySelector('.cur');s.i=i;read(box,i);if(!c||!s.Q)return;const q=s.Q[i];
  if(s.k==='b'){svg.classList.add('sel');svg.querySelectorAll('.ba,.no').forEach((b,j)=>b.classList.toggle('on',j===i))}
  else c.innerHTML='<line x1="'+rd(q[0])+'" x2="'+rd(q[0])+'" y1="6" y2="'+rd(s.H-24*FS())+'"/>'+s.C[i].map(c=>'<circle cx="'+rd(c[0])+'" cy="'+rd(c[1])+'" r="6"/>').join('')}
function mount(id,k,P,o){const box=typeof id==='string'?$(id):id;if(!box)return;o=o||{};const f=o.fmt||fmtN;
  if(!box._g||!box.querySelector(':scope>svg')){box.classList.add('gr9');box.setAttribute('data-nodrag','');box.innerHTML='<p class="gr9r"></p><svg role="img"></svg>'}
  box.style.setProperty('--h',(o.h||200)+'px');const svg=box.querySelector('svg');svg.classList.remove('sel');
  svg.classList.remove('in');void svg.getBoundingClientRect();svg.classList.add('in');clearTimeout(box._gt);box._gt=setTimeout(()=>svg.classList.remove('in'),1100);
  box._g={k,P,o,f,ax:o.ax||(v=>fmtN(v)),i:-1};read(box,-1);
  if(P.length){const vs=P.map(p=>p.v);svg.setAttribute('aria-label',(o.lab?trS(o.lab)+'. ':'')+trS('Graphique : '+P.length+' valeur'+(P.length>1?'s':'')+' · plus haute '+f(Math.max(...vs))+' · dernière '+f(vs[vs.length-1])))}
  if(!box._ro){box._ro=new ResizeObserver(()=>{const g=box._g,q=box.querySelector('svg');if(q&&(q.clientWidth!==g.W||q.clientHeight!==g.H))draw(box)});box._ro.observe(box)}draw(box)}
export function grLine(id,P,o){mount(id,'l',P,o)}
export function grBars(id,P,o){mount(id,'b',P,o)}
/* petite courbe d'une ligne de liste : la forme seulement, la valeur est écrite à côté */
export function grSpark(V,w,h){w=w||76;h=h||30;if(!V.length)return '';if(V.length>14){const n=14,s=V.length/n;V=Array.from({length:n},(_,i)=>Math.max(...V.slice(Math.floor(i*s),Math.max(Math.floor(i*s)+1,Math.floor((i+1)*s)))))}
  /* échelle d'au moins 20 % de la valeur : une répétition de plus ou de moins ne ressemble pas à une montagne */
  const lo=Math.min(...V),hi=Math.max(...V),sp=Math.max(hi-lo,hi*.2)||1,mn=(hi+lo-sp)/2,n=V.length,Q=V.map((v,i)=>[n<2?w-5:4+i*(w-9)/(n-1),h-5-(v-mn)/sp*(h-10)]),z=Q[n-1];
  return '<svg class="gr9s" viewBox="0 0 '+w+' '+h+'" width="'+w+'" height="'+h+'" aria-hidden="true">'+(n>1?'<path class="ln" d="'+curve(Q)+'"/>':'')+'<circle class="last" cx="'+rd(z[0])+'" cy="'+rd(z[1])+'" r="3.5"/></svg>'}
/* lecture au doigt : toucher, ou glisser de côté (le défilement vertical de la page reste libre) */
let pt=null;
function pick(box,e){const s=box._g;if(!s||!s.Q||!s.Q.length)return;const x=e.clientX-box.querySelector('svg').getBoundingClientRect().left;let i=0,b=1e9;s.Q.forEach((q,j)=>{const d=Math.abs(q[0]-x);if(d<=b){b=d;i=j}});if(i!==s.i)mark(box,i)}
document.addEventListener('pointerdown',e=>{const v=e.target.closest&&e.target.closest('.gr9>svg');if(!v)return;pt=v.parentNode;pick(pt,e)});
document.addEventListener('pointermove',e=>{if(pt&&(e.buttons||e.pointerType==='touch'))pick(pt,e)});
['pointerup','pointercancel'].forEach(k=>document.addEventListener(k,()=>{pt=null}));
