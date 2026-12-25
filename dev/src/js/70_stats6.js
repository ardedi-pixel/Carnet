/* ===================== v6 : accueil (« toi il y a 3 mois »), bilan du mois, calendrier, badges =====================
   La page Stats est dans 70_prog.mjs depuis la 9.3. */
/* ---- C6 : toi il y a 3 mois / aujourd'hui ---- */
function bestIn(x,a,b){let best=null;S.sessions.forEach(s=>{if(s.date<a||s.date>b)return;const p=s.perf&&s.perf[x];if(!p||noMax(p))return;const v=p.kg>0?['kg',p.kg]:p.sec>0?['sec',p.sec]:p.r>0?['reps',p.r]:null;if(!v)return;if(!best||v[1]>best[1])best=v});return best}
function cmpData(){const now=TK,a1=key(add(T,-29)),b0=key(add(T,-89)),a0=key(add(T,-119));return favList().slice(0,5).map(x=>{const o=bestIn(x,a0,b0),n=bestIn(x,a1,now);return o&&n&&o[0]===n[0]?{x,u:n[0],o:o[1],n:n[1]}:null}).filter(Boolean).slice(0,4)}
function cmpHtml(D){return '<div class="cmp6">'+D.map(d=>{const df=Math.round((d.n-d.o)*10)/10,u=unitL(d.u);return '<div class="cmpr"><b>'+esc(d.x)+'</b><span class="co">'+fmtN(d.o)+'</span>'+ico('chev')+'<span class="cn">'+fmtN(d.n)+' <small>'+esc(u)+'</small></span><i class="'+(df>0?'up':df<0?'dn':'eq')+'">'+(df>0?'+':'')+fmtN(df)+'</i></div>'}).join('')+'</div>'}
function cmpCard(){const D=cmpData();if(!D.length)return '';return '<div class="hc cmpc"><span class="hcic">'+ico('chart')+'</span><div><p class="kick">Toi il y a 3 mois → aujourd\'hui</p>'+cmpHtml(D)+'</div></div>'}
/* ---- C8 : bilan du mois en carte postale ---- */
function showBilan(mk){const [y,m]=mk.split('-').map(Number),D=bilanData(mk),pd=new Date(y,m-2,1),P=bilanData(pd.getFullYear()+'-'+pad(pd.getMonth()+1)),mn=mName(y,m-1,'long'),pn=mName(pd.getFullYear(),pd.getMonth(),'long'),d=D.n-P.n,de=/^[aeiouyh]/i.test(mn)?'d\'':'de ';
  let o=$('bil');if(!o){o=document.createElement('div');o.id='bil';o.className='onb bil pc6';o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');document.body.appendChild(o)}
  const li=[D.ex?'<li>Exercice le plus fait : <b>'+esc(D.ex)+'</b> ('+D.exN+' fois)</li>':'',D.pl?'<li>Lieu favori : <b>'+esc(plN[D.pl]||D.pl)+'</b></li>':'',D.bw?'<li>Meilleure semaine : <b>'+D.bw+' séance'+(D.bw>1?'s':'')+'</b></li>':'',(P.n||D.n)?'<li>'+(d>0?'<b>+'+d+' séance'+(d>1?'s':'')+'</b> par rapport à '+esc(pn):d<0?'<b>'+d+' séance'+(d<-1?'s':'')+'</b> par rapport à '+esc(pn):'Autant de séances qu\'en '+esc(pn))+'</li>':''].join('');
  o.innerHTML='<div class="pcard"><div class="pcpic">'+scene(D.pl||'street',mk+'-15')+'<span class="stamp"><b>'+esc(mName(y,m-1,'short').replace('.','').toUpperCase())+'</b><i>'+y+'</i></span></div><div class="pcb"><p class="kick">Bilan du mois</p><h2>Ton mois '+de+esc(mn)+'</h2><div class="kp"><div><b data-n="'+D.n+'">'+D.n+'</b><span>séances</span></div><div><b data-n="'+D.days+'">'+D.days+'</b><span>jours actifs</span></div><div><b data-n="'+D.dur+'" data-f="dur">'+fmtDur(D.dur)+'</b><span>temps total</span></div><div><b data-n="'+D.recs+'">'+D.recs+'</b><span>record'+(D.recs>1?'s':'')+' battu'+(D.recs>1?'s':'')+'</span></div></div>'+(li?'<ul class="bl">'+li+'</ul>':'')+'<p class="pcsig">'+esc(D.n>=12?'Mois énorme. Continue sur cette lancée !':D.n>=6?'Belle régularité, continue comme ça !':D.n>0?'Chaque séance compte. On vise un peu plus ce mois-ci ?':'Nouveau mois, nouveau départ !')+'</p><div class="acts"><button type="button" class="btn ghost" data-shm="'+mk+'">'+ico('share')+' Partager</button><button type="button" class="btn" id="bilOk">Continuer</button></div></div></div>';
  o.hidden=false;countUp(o)}
document.addEventListener('click',e=>{const b=e.target.closest('[data-shm]');if(b&&typeof monthCard==='function')monthCard(b.dataset.shm)});
/* ---- C3 : glisser une séance d'un jour à l'autre (vue mois) ---- */
let cdT=0,cd=null;
document.addEventListener('pointerdown',e=>{const day=e.target.closest('#grid.grid .day.has');if(!day||e.button>0)return;const k=day.dataset.k,x0=e.clientX,y0=e.clientY;clearTimeout(cdT);
  const cancel=()=>{clearTimeout(cdT);document.removeEventListener('pointermove',mv);document.removeEventListener('pointerup',cancel)};const mv=ev=>{if(!cd&&Math.hypot(ev.clientX-x0,ev.clientY-y0)>9)cancel()};
  document.addEventListener('pointermove',mv);document.addEventListener('pointerup',cancel);
  cdT=setTimeout(()=>{cancel();const ss=sOf(k);if(!ss.length)return;window.__cdrag=1;lpFired=Date.now();const g=document.createElement('div');g.className='cdg';g.innerHTML=scene(ss[0].place,k)+'<b>'+parse(k).getDate()+'</b>';document.body.appendChild(g);day.classList.add('lift');cd={k,id:ss[ss.length-1].id,g,day,tgt:null};cdMove(x0,y0)},430)});
function cdMove(x,y){if(!cd)return;cd.g.style.transform='translate('+(x-36)+'px,'+(y-60)+'px) rotate(-4deg)';const el=document.elementFromPoint(x,y),d=el&&el.closest('#grid .day');document.querySelectorAll('#grid .day.drop').forEach(z=>z.classList.remove('drop'));cd.tgt=null;if(d&&d.dataset.k!==cd.k&&d.dataset.k<=TK){d.classList.add('drop');cd.tgt=d.dataset.k}}
document.addEventListener('pointermove',e=>{if(cd)cdMove(e.clientX,e.clientY)});
document.addEventListener('touchmove',e=>{if(cd){e.preventDefault();const t=e.touches[0];cdMove(t.clientX,t.clientY)}},{passive:false});
function cdEnd(){if(!cd)return;const c=cd;cd=null;c.g.remove();c.day.classList.remove('lift');document.querySelectorAll('#grid .day.drop').forEach(z=>z.classList.remove('drop'));setTimeout(()=>{window.__cdrag=0},60);
  if(!c.tgt)return;const s=S.sessions.find(q=>q.id===c.id);if(!s)return;const old=clone(s),from=s.date,rb=clone(S.recs),rs=S.rest,gk=goalKeep(),cw=chWon();s.date=c.tgt;s.u=Date.now();s9RecFix(old,s);chSync(0,cw);S.rest=S.rest.filter(k=>k!==c.tgt);sel=c.tgt;render();save();
  snack('Séance déplacée au '+dLong(c.tgt),'Annuler',()=>{s.date=from;S.recs=rb;S.rest=rs;gk();sel=from;render();save()})}
document.addEventListener('pointerup',cdEnd);document.addEventListener('touchend',cdEnd);document.addEventListener('pointercancel',cdEnd);

/* ---- v6.1 : badges repliés (6 visibles, le reste au toucher) ---- */
let bdAll=false;
/* ---- D9 : la collection de badges en pin's sur une veste (v7.3 : une veste par saison, 71_jacket7.js) ---- */
const PIN_C={'1':'s','10':'s','25':'s','50':'s','100':'s','200':'s','4s':'w','12s':'w','26s':'w','52s':'w','4×':'w','R':'r','10R':'r','MAX':'r','DF':'r','3L':'p','KG':'p','EM':'t','E5':'t','PY':'t','P5':'t','10↑':'t','2h':'m','24h':'m','AM':'m','PM':'m','WE':'m','🔥':'m','S1':'k','S10':'k','★':'k'};
const PIN_COL={s:'#b4474c',w:'#a5622c',r:'#d3b05a',p:'#337a56',t:'#3d69ad',m:'#6b58a3',k:'#ad5a83'}; /* v8.5 : émaux un peu plus foncés (texte blanc lisible) */ /* v6.3 : émaux plus sourds */
function renderJacket(b){let j=$('bdJkt');if(!j){j=document.createElement('div');j.id='bdJkt';$('badges').before(j)}const seen=Array.isArray(S.bdSeen)?S.bdSeen:null,sea=seaNow();let ni=0;
  j.innerHTML='<div class="jkt" data-jk="'+sea+'">'+jacketSvg(sea)+b.map((x,i)=>{const p=JK_XY[i%JK_XY.length],cat=PIN_C[x.k]||'m',nw=x.on&&(!seen||!seen.includes(x.k)),r=((i*37)%21)-10;return '<button type="button" class="pin'+(x.on?' on':'')+(cat==='r'?' lt':'')+(x.k==='4sa'?' sea4':'')+(nw?' new':'')+'" data-pin="'+i+'" style="left:'+(p[0]/3.2).toFixed(2)+'%;top:'+(p[1]/3).toFixed(2)+'%;--r:'+r+'deg;--pc:'+PIN_COL[cat]+(nw?';--i:'+(ni++):'')+'" aria-label="'+esc(x.t)+'"><b>'+esc(x.l)+'</b></button>'}).join('')+'</div><p class="jinfo" id="bdInfo">Touche un pin\'s pour voir le badge.</p>';
  const on=b.filter(x=>x.on).map(x=>x.k);if(!seen||on.some(k=>!seen.includes(k))){S.bdSeen=on;save()}
  j.onclick=e=>{const p=e.target.closest('[data-pin]');if(!p)return;const x=b[+p.dataset.pin];j.querySelectorAll('.pin.sel').forEach(q=>q.classList.remove('sel'));p.classList.add('sel');$('bdInfo').innerHTML='<b>'+esc(x.t)+'</b> · <span>'+(x.on?'débloqué':'à débloquer')+'</span>'}}
function renderBadges(){const b=badgeList(),on=b.filter(x=>x.on),off=b.filter(x=>!x.on),ord=on.slice().reverse().concat(off),shown=bdAll?ord:ord.slice(0,6);
  $('bdSub').textContent=on.length+' badge'+(on.length>1?'s':'')+' sur '+b.length;
  const box=$('badges');box.classList.add('bd6','jk');box.classList.toggle('all',bdAll);renderJacket(b);
  box.innerHTML=shown.map((x,i)=>'<div class="bd'+(x.on?' on':'')+(x.k==='4sa'?' sea4':'')+'" style="--i:'+i+'"><span class="bdm"><b>'+esc(x.l)+'</b></span><span class="bdt">'+esc(x.t)+'</span></div>').join('');
  let more=$('bdMore');if(!more){more=document.createElement('button');more.type='button';more.id='bdMore';more.className='btn ghost sm bdmore';box.after(more)}
  more.hidden=false;more.innerHTML=bdAll?'Réduire '+ico('up'):'Voir les '+b.length+' badges '+ico('down');
  more.onclick=()=>{bdAll=!bdAll;renderBadges();if(!bdAll)box.closest('section').scrollIntoView({block:'start',behavior:'smooth'})}}
