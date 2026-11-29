/* ===================== v7.8 : mode séance (série par série, repos automatique, reprise après fermeture) =====================
   S.run (clé dans EXTRA, enregistrée à chaque série) : séance en cours
   {id, t0 (début, ms), it (séance prévue liée ou ''), pl (lieu), i (exercice en cours), pz (début de pause, ms, 0 sinon), pzT (pauses cumulées, ms),
    ex : [{x, p:{s,r,kg,sec,rest,no} (prévu, peut être vide), sets:[{r,kg,sec,t}] (séries faites)}]}
   - « Série faite » enregistre la série (répétitions ou secondes, charge : ajustables avant de valider), puis lance le repos
     sur le minuteur indépendant (mini-lecteur, notification, reprise) en annonçant la série suivante.
   - Ajouter / retirer une série, changer d'exercice, ajouter un exercice, pause, terminer avant la fin, abandonner.
   - « Terminer » crée une séance normale (détail par série, durée réelle sans les pauses), reliée à la séance prévue ;
     records et messages comme d'habitude. Fermer l'appli ne perd rien : la séance en cours est proposée à la reprise.
   Rien n'est inventé : une série non validée n'est pas comptée. */
if(!EXTRA.includes('run'))EXTRA.push('run');
let lvIv=null;
const lvOn=()=>!!(S.run&&Array.isArray(S.run.ex));
function lvEl(){return S.run.ex[S.run.i]||S.run.ex[0]}
function lvElapsed(){const r=S.run,now=r.pz||Date.now();return Math.max(0,now-r.t0-(r.pzT||0))}
const lvClock=ms=>{const s=Math.floor(ms/1000),h=Math.floor(s/3600),m=Math.floor(s%3600/60);return (h?h+':'+String(m).padStart(2,'0'):m)+':'+String(s%60).padStart(2,'0')};
function lvPlanned(e){return Math.max(+e.p.s||0,e.sets.length)}
/* valeurs proposées pour la prochaine série : la dernière faite, sinon le prévu, sinon la dernière fois */
function lvNextVals(e){const l=e.sets[e.sets.length-1],lp0=lastPerfOf(e.x)||{},ls=Array.isArray(lp0.sets)&&lp0.sets.length?lp0.sets[Math.min(e.sets.length,lp0.sets.length-1)]:null,lp=ls?Object.assign({},lp0,{r:+ls.r||lp0.r,kg:+ls.kg||lp0.kg,sec:+ls.sec||lp0.sec}):lp0,la=lp0.sets&&lp0.sets.length?+lp0.sets[lp0.sets.length-1].as||0:0; /* v8.6 : même série que la dernière fois (détail par série) */return {r:l?l.r:(parseInt(String(e.p.r||'').split('-').pop())||+lp.r||10),kg:l?l.kg:(+e.p.kg||+lp.kg||0),sec:l?l.sec:(+e.p.sec||+lp.sec||30),as:l?(+l.as||0):la,rpe:'',rir:''}} /* v8.2 : as = assistance (kg) ; v8.8 : effort de la série, vide au départ */
function lvSetVals(v){lvVal=v} /* v8.8 : valeurs proposées (87_effort.mjs) */
function lvAsOn(e){return !!(e&&(e.aOn||e.sets.some(z=>+z.as>0)))}
function lvStart(o){if(lvOn()){lvOpen();return}o=o||{};const ex=(o.ex||[]).filter(e=>e&&e.x).map(e=>Object.assign({x:e.x,p:{s:+e.s||0,r:e.r||'',kg:+e.kg||0,sec:+e.sec||0,rest:+e.rest||0,no:e.no||''},sets:[]},e.rf?{rf:e.rf}:{}));
  S.run={id:'r'+Date.now().toString(36),t0:Date.now(),it:o.it||'',pl:o.pl||((lastSess()||{}).place)||'street',i:0,pz:0,pzT:0,ex};lvVal=null;save();lvOpen()}
function lvFromPlan(id){const i=PLN().it.find(x=>x.id===id);if(!i)return;closeSheet();lvStart({it:i.id,pl:i.sn&&i.sn.pl,ex:(i.sn&&i.sn.ex)||[]})}
function lvFromForm(){if(!form)return;const ex=form.ex.map(x=>{const e=form.pl&&form.pl[x]||{};return {x,s:e.s,r:e.r,kg:e.kg,sec:e.sec,rest:e.rest,no:e.no,rf:form.rp&&form.rp[x]||''}});const it=form.plan||'',pl=form.place;close();lvStart({it,pl,ex})}
/* ---- écran ---- */
let lvVal=null,lvAddO=false,lvAddV=''; /* v8.1 : « Ajouter un exercice » replié, texte gardé entre deux affichages */
document.addEventListener('toggle',e=>{if(e.target&&e.target.classList&&e.target.classList.contains('ses7addd')){lvAddO=e.target.open;if(lvAddO){const i=$('ses7nx');if(i)try{i.focus({preventScroll:true})}catch(er){}}}},true);
document.addEventListener('input',e=>{if(e.target&&e.target.id==='ses7nx')lvAddV=e.target.value});
function lvOpen(){if(!lvOn())return;let o=$('ses7');if(!o){o=document.createElement('div');o.id='ses7';o.className='ses7';o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.setAttribute('aria-label','Séance en cours');document.body.appendChild(o)}
  o.hidden=false;document.body.classList.add('ses-on');lvDraw();clearInterval(lvIv);lvIv=setInterval(lvTick,500);try{wakeOn()}catch(e){}lvChip()}
function lvHide(){const o=$('ses7');if(o)o.hidden=true;document.body.classList.remove('ses-on');clearInterval(lvIv);lvIv=null;lvChip()}
function lvRest(){return TM&&TM.k==='rest'&&TM.lv?Math.max(0,Math.ceil((TM.end-Date.now())/1000)):-1}
/* v8.6 (audit, mode séance) : repères de l'exercice en cours, toujours visibles (même pendant le repos) :
   dernière fois (détail des séries) et meilleure série notée ; rien n'est inventé, rien n'est imposé */
function lvRef(e){const R=typeof pfRows==='function'?pfRows(e.x):[];if(!R.length)return '';const tm=isTimed(e.x),pdc=typeof lbTy==='function'&&lbTy(e.x)==='pdc',l=R[R.length-1];
  const kgT=v=>v?' · '+(pdc?'+':'')+fmtN(v)+' kg':'',one=z=>tm?(+z.sec||0)+' s':(+z.r||0)+' rép.'+kgT(+z.kg||0);
  const sets=l.sets.filter(z=>+z.r||+z.sec||+z.kg),same=sets.length>1&&sets.every(z=>(+z.kg||0)===(+sets[0].kg||0));
  const last=!sets.length?'':same?sets.map(z=>tm?(+z.sec||0):(+z.r||0)).join(' · ')+(tm?' s':' rép.')+kgT(+sets[0].kg||0):sets.map(one).join(' / ');
  let best=null;R.forEach(r=>r.sets.forEach(z=>{const sc=tm?(+z.sec||0):((+z.kg||0)*1000+(+z.r||0));if(sc>0&&(!best||sc>best.sc))best={sc,z,d:r.d}}));
  return '<div class="ses7ref">'+(last?'<p><span>Dernière fois</span><b>'+esc(last)+'</b><small>'+esc(dLong(l.d))+'</small></p>':'')+(best&&R.length>1?'<p><span>Meilleure série</span><b>'+esc(one(best.z))+'</b><small>'+esc(dLong(best.d))+'</small></p>':'')+'</div>'}
/* séries suivantes prévues (valeurs du programme, sinon celles qui seront proposées) */
function lvNextHtml(e,v){const n=lvPlanned(e),done=e.sets.length;if(!n||done+1>=n)return '';const tm=isTimed(e.x),pdc=typeof lbTy==='function'&&lbTy(e.x)==='pdc',L=[];
  for(let j=done+1;j<n&&L.length<4;j++)L.push('<li><span>'+esc('Série '+(j+1))+'</span><b>'+esc(tm?(v.sec||0)+' s':(v.r||0)+' rép.')+(v.kg?esc(' · '+(pdc?'+':'')+fmtN(+v.kg)+' kg'):'')+'</b></li>');
  return '<div class="ses7nx"><h5 class="h5">Séries suivantes</h5><ol>'+L.join('')+'</ol></div>'}
function lvDraw(){const o=$('ses7');if(!o||o.hidden||!lvOn())return;const r=S.run,e=lvEl(),tm=isTimed(e.x),v=lvVal||(lvVal=lvNextVals(e)),n=lvPlanned(e),done=e.sets.length,tot=r.ex.reduce((a,x)=>a+Math.max(lvPlanned(x),1),0),dn=r.ex.reduce((a,x)=>a+x.sets.length,0),rs=lvRest();
  const nxEx=r.ex.find((x,j)=>j>r.i&&x.sets.length<Math.max(lvPlanned(x),1));
  const step=(k,d,lab)=>'<div class="ses7st"><small>'+lab+'</small><div><button type="button" class="ses7pm" data-lv="dec:'+k+'" aria-label="Moins">−</button><input type="number" inputmode="decimal" min="0" step="'+(k==='kg'?'0.5':'1')+'" value="'+(v[k]===''||v[k]===undefined?'':v[k])+'" data-lvv="'+k+'" aria-label="'+lab+'"><button type="button" class="ses7pm" data-lv="inc:'+k+'" aria-label="Plus">+</button></div></div>';
  o.innerHTML='<div class="ses7in"><div class="ses7top"><button type="button" class="tbtn ghost" data-lv="min">'+ico('down')+'<span class="notr" data-tri="Réduire l\'écran">Réduire</span></button><b class="ses7clk" id="ses7clk">'+lvClock(lvElapsed())+'</b><button type="button" class="tbtn" data-lv="end">Terminer</button></div>'
    +'<div class="ses7prog"><span>'+esc('Exercice '+(r.i+1)+' sur '+r.ex.length)+'</span><span class="ses7bar"><i style="width:'+(tot?Math.min(100,dn/tot*100):0).toFixed(1)+'%"></i></span></div>'
    +'<div class="ses7cur"><h2>'+esc(e.x)+'</h2><p class="ses7set">'+esc(done>=n&&n?'Séries prévues faites':'Série '+(done+1)+(n?' sur '+n:''))+'</p>'+(e.p.s||e.p.r||e.p.kg||e.p.sec?'<p class="ses7pl">'+esc('Prévu : '+plRx(e.p))+'</p>':'')+(e.p.no?'<p class="ses7no notr">'+esc(e.p.no)+'</p>':'')+lvRef(e)+(e.rf?'<p class="ses7pl rp8"><span>à la place de</span> <span>'+esc(e.rf)+'</span></p>':'')+'<div class="ses7cx"><button type="button" class="tbtn ghost" data-lvrepl="1">'+ico('move')+'<span>Remplacer</span></button>'+(!tm&&!lvAsOn(e)&&(typeof lbTy!=='function'||lbTy(e.x)==='pdc')?'<button type="button" class="tbtn ghost" data-lv="ason">Assistance</button>':'')+'</div></div>'
    +'<div class="ses7ctl">'+(rs>=0?'':lvSuggHtml(e))+(rs>=0?'<div class="ses7rest"><small>Repos</small><b id="ses7rs">'+mmss(rs)+'</b><span>'+esc(TM.next||'')+'</span><div class="ses7ra"><button type="button" class="tbtn" data-lv="r-15">−15 s</button><button type="button" class="tbtn" data-lv="r+15">+15 s</button><button type="button" class="tbtn main" data-lv="rskip">Passer le repos</button></div></div>'
      :'<div class="ses7in2'+(lvAsOn(e)&&!tm?' as3':'')+'">'+(tm?step('sec',1,'Secondes'):step('r',1,'Répétitions'))+step('kg',2.5,typeof lbTy==='function'&&lbTy(e.x)==='pdc'?'Lest (kg)':'Kg')+(lvAsOn(e)&&!tm?step('as',2.5,'Assistance (kg)'):'')+'</div>'+(effMode()?'<div class="ses7in2 ses7eff">'+step(effMode(),1,effMode()==='rpe'?'RPE (1 à 10)':'RIR (0 à 5)')+'</div>':'')+'<button type="button" class="btn big ses7go" data-lv="done">'+ico('check')+' Série faite</button>')+'</div>' /* v8.8 : réglages et bouton principal groupés en bas, à portée du pouce */
    +(done?'<ol class="ses7done">'+e.sets.map((z,j)=>'<li><span>'+esc('Série '+(j+1))+'</span><b>'+esc((tm?z.sec+' s':z.r+' rép.')+(z.kg?' · '+(typeof lbTy==='function'&&lbTy(e.x)==='pdc'?'+':'')+fmtN(z.kg)+' kg':'')+(z.as?' · '+trS('assistance')+' '+fmtN(z.as)+' kg':'')+(effOf(z)?' · '+effOf(z):''))+'</b>'+(j===done-1?'<button type="button" class="ib sm2" data-lv="undo" aria-label="Retirer cette série">'+ico('close')+'</button>':'')+'</li>').join('')+'</ol>':'')+(rs>=0?'':lvNextHtml(e,v))
    /* v8.1 : séries prévues en un seul réglage (− n +), moins de boutons */
    +'<div class="ses7acts"><span class="ses7ns"><span>Séries</span><button type="button" class="ib sm2" data-lv="rmset" aria-label="Une série de moins"'+(n>done&&n>1?'':' disabled')+'>−</button><b>'+(n||done||0)+'</b><button type="button" class="ib sm2" data-lv="addset" aria-label="Une série de plus">+</button></span>'+(nxEx||r.i<r.ex.length-1?'<button type="button" class="btn ghost sm" data-lv="next">Exercice suivant</button>':'')+'<button type="button" class="btn ghost sm" data-lv="'+(r.pz?'resume':'pause')+'">'+(r.pz?'Reprendre':'Pause')+'</button></div>'
    +'<div class="ses7list"><h5 class="h5">Exercices</h5>'+r.ex.map((x,j)=>{const np=Math.max(lvPlanned(x),1),c=x.sets.length;return '<button type="button" class="ses7x'+(j===r.i?' on':'')+(c>=np?' ok':'')+'" data-lv="go:'+j+'"><span>'+esc(x.x)+'</span><small>'+c+(lvPlanned(x)?'/'+lvPlanned(x):'')+'</small></button>'}).join('')
    +'<details class="ses7addd"'+(lvAddO?' open':'')+'><summary>+ Ajouter un exercice</summary><div class="ses7add"><input class="pl7in" id="ses7nx" list="ses7exl" placeholder="Nom de l\'exercice" maxlength="80" value="'+esc(lvAddV)+'"><button type="button" class="btn sm" data-lv="addx">Ajouter</button><datalist id="ses7exl">'+allEx().map(x=>'<option value="'+esc(x)+'">').join('')+'</datalist></div></details></div>'
    +'<button type="button" class="ses7quit" data-lv="quit">Abandonner la séance</button></div>'}
function lvTick(){if(!lvOn()){lvHide();return}const c=$('ses7clk');if(c)c.textContent=lvClock(lvElapsed());const rs=lvRest(),b=$('ses7rs');
  if(rs>=0&&b)b.textContent=mmss(rs);else if((rs<0)!==!b)lvDraw();lvChip()}
/* ---- actions ---- */
function lvDone(){const r=S.run,e=lvEl(),tm=isTimed(e.x),v=lvVal||lvNextVals(e),z={r:tm?0:Math.max(0,Math.round(+v.r||0)),kg:Math.max(0,+v.kg||0),sec:tm?Math.max(0,Math.round(+v.sec||0)):0,t:Date.now()};if(!tm&&lvAsOn(e)&&+v.as>0)z.as=Math.max(0,+v.as);if(effMode()==='rpe'&&+v.rpe>0)z.rpe=Math.min(10,+v.rpe);if(effMode()==='rir'&&v.rir!==''&&v.rir!==undefined&&!isNaN(+v.rir))z.rir=Math.max(0,+v.rir);
  if(!(z.r||z.sec)){toast(tm?'Indique les secondes':'Indique les répétitions');return}
  e.sets.push(z);lvVal=null;save();
  /* repos : celui prévu pour l'exercice, sinon 2 min ; annonce de la suite */
  const n=lvPlanned(e),more=e.sets.length<n,nx=more?e:r.ex.find((x,j)=>j>r.i&&x.sets.length<Math.max(lvPlanned(x),1)),rest=+e.p.rest||120;
  if(!more&&nx){r.i=r.ex.indexOf(nx);save()}
  const last=!more&&!nx;if(!last){tmStart({k:'rest',sec:rest,lab:'Repos',next:nx?'Ensuite : '+nx.x+' · série '+(nx.sets.length+1):''});TM.lv=1;tmShow(false);tmSave()}
  lvDraw();if(last)toast('Toutes les séries prévues sont faites ✓')}
function lvFinish(){const r=S.run;if(!r)return;const ex=r.ex.filter(e=>e.sets.length);if(!ex.length){toast('Aucune série faite : rien à enregistrer');return}
  const perf={},xs=[];ex.forEach(e=>{const L=e.sets.map(z=>{const o={r:+z.r||0,kg:+z.kg||0,sec:+z.sec||0};if(+z.as>0)o.as=+z.as;return o});if(perf[e.x])perf[e.x].sets=perf[e.x].sets.concat(L);else{perf[e.x]={sets:L};xs.push(e.x)}}); /* v8.1 : même exercice deux fois = séries réunies (rien de perdu) */
  Object.values(perf).forEach(o=>{const L=o.sets;o.s=L.length;o.r=Math.max(...L.map(z=>z.r));o.kg=Math.max(...L.map(z=>z.kg));o.sec=Math.max(...L.map(z=>z.sec))});
  const d=key(new Date(r.t0)),h=new Date(r.t0).getHours(),ss={id:'s'+Date.now().toString(36),date:d<=TK?d:TK,place:r.pl||'street',types:[],ex:xs,perf,rp:(()=>{const m={};ex.forEach(e=>{if(e.rf&&e.rf!==e.x&&xs.includes(e.x))m[e.x]=e.rf});return Object.keys(m).length?m:undefined})(),dur:Math.max(1,Math.round(lvElapsed()/60000)),tod:h<11?'matin':h<14?'midi':h<18?'aprem':'soir',u:Date.now()};
  if(typeof todNow==='function'&&!TOD_OK(ss.tod))ss.tod=todNow();
  const c=ctxSnap();S.rest=S.rest.filter(k=>k!==ss.date);S.sessions.push(ss);if(typeof plOnSave==='function')plOnSave(ss,{plan:r.it});
  if(TM&&TM.lv)tmStop();S.run=null;lvHide();const beat=autoRecs(perf,ss.date);if(typeof chSync==='function')chSync(1);sel=ss.date;view=new Date(parse(ss.date).getFullYear(),parse(ss.date).getMonth(),1);render();save();try{wakeOff()}catch(e){}afterAdd(ss,beat,c)}
const TOD_OK=t=>typeof todN==='object'&&t in todN;
document.addEventListener('click',e=>{const b=e.target.closest('[data-lv]');if(!b||!lvOn())return;const [a,arg]=b.dataset.lv.split(':'),r=S.run,ex=lvEl();
  if(a==='min'){lvHide();return}if(a==='open'){lvOpen();return}
  if(a==='end'){const any=r.ex.some(x=>x.sets.length);if(!any){toast('Aucune série faite : rien à enregistrer');return}if(!b.dataset.sure){b.dataset.sure='1';b.textContent='Enregistrer ?';setTimeout(()=>{if(b.isConnected){delete b.dataset.sure;b.textContent='Terminer'}},3000);return}lvFinish();return}
  if(a==='quit'){if(!b.dataset.sure){b.dataset.sure='1';b.textContent='Touche encore : la séance ne sera pas enregistrée';return}const bk=JSON.stringify(r);if(TM&&TM.lv)tmStop();S.run=null;save();lvHide();snack('Séance abandonnée','Annuler',()=>{S.run=JSON.parse(bk);save();lvOpen()});return}
  if(a==='inc'||a==='dec'){lvVal=lvVal||lvNextVals(ex);if((arg==='rpe'||arg==='rir')&&(lvVal[arg]===''||lvVal[arg]===undefined)){lvVal[arg]=arg==='rpe'?7:2;lvDraw();return} /* v8.8 : effort : on part d'une valeur courante */
    const st=arg==='kg'||arg==='as'?2.5:arg==='sec'?5:arg==='rpe'?.5:1;let nv=Math.max(0,Math.round(((+lvVal[arg]||0)+(a==='inc'?st:-st))*10)/10);if(arg==='rpe')nv=Math.min(10,Math.max(1,nv));if(arg==='rir')nv=Math.min(5,nv);lvVal[arg]=nv;lvDraw();return}
  if(a==='ason'){ex.aOn=1;save();lvDraw();return}
  if(a==='done'){lvDone();return}
  if(a==='undo'){ex.sets.pop();lvVal=null;save();lvDraw();return}
  if(a==='addset'){ex.p.s=Math.max(lvPlanned(ex),ex.sets.length)+1;save();lvDraw();return}
  if(a==='rmset'){ex.p.s=Math.max(ex.sets.length,lvPlanned(ex)-1);save();lvDraw();return}
  if(a==='next'){const j=r.ex.findIndex((x,k)=>k>r.i&&x.sets.length<Math.max(lvPlanned(x),1));r.i=j>=0?j:Math.min(r.ex.length-1,r.i+1);lvVal=null;save();lvDraw();return}
  if(a==='go'){r.i=+arg;lvVal=null;save();lvDraw();return}
  if(a==='addx'){const inp=$('ses7nx'),v=(inp&&inp.value||'').trim().replace(/\s+/g,' ').slice(0,80);if(!v){inp&&inp.focus();return}lvAddV='';lvAddO=false;r.ex.push({x:v,p:{s:0,r:'',kg:0,sec:0,rest:0,no:''},sets:[]});r.i=r.ex.length-1;lvVal=null;save();lvDraw();return}
  if(a==='pause'){r.pz=Date.now();if(TM&&TM.lv)tmStop();save();lvDraw();return}
  if(a==='resume'){if(r.pz){r.pzT=(r.pzT||0)+Date.now()-r.pz;r.pz=0}save();lvDraw();return}
  if(a==='r-15'||a==='r+15'){if(TM&&TM.k==='rest'){if(a==='r+15'){TM.end+=15000;TM.total+=15}else TM.end=Math.max(Date.now()+1000,TM.end-15000);tmSave()}lvTick();return}
  if(a==='rskip'){if(TM&&TM.lv)tmStop();lvDraw();return}});
document.addEventListener('input',e=>{const t=e.target;if(!t.dataset||!t.dataset.lvv||!lvOn())return;lvVal=lvVal||lvNextVals(lvEl());lvVal[t.dataset.lvv]=t.value});
/* ---- petite barre « Séance en cours » quand l'écran est réduit (toutes les pages) ---- */
function lvChip(){let c=$('ses7chip');const tp=$('tpill'),show=lvOn()&&($('ses7')||{}).hidden!==false&&(!tp||tp.hidden); /* en bas, à la place du mini-lecteur ; pendant un repos, le mini-lecteur prend le relais (et rouvre la séance) */if(!show){if(c)c.remove();return}
  if(!c){c=document.createElement('button');c.type='button';c.id='ses7chip';c.className='ses7chip';c.dataset.lv='open';document.body.appendChild(c)}
  const e=lvEl(),rs=lvRest();c.innerHTML='<span class="ses7dot"></span><b>Séance en cours</b><span class="notr">'+esc(e.x)+'</span><span>'+(rs>=0?'Repos '+mmss(rs):lvClock(lvElapsed()))+'</span>'}
setInterval(()=>{if(lvOn()&&$('ses7chip'))lvChip()},1000);
/* au démarrage : une séance en cours est reprise (petite barre ; l'écran s'ouvre d'un toucher) */
function lvBoot(){if(lvOn())lvChip()}
/* le formulaire de séance peut passer en mode séance ; le mini-lecteur du repos d'une séance ouvre l'écran de séance */
document.addEventListener('click',e=>{if(e.target.closest('[data-lvf]')){lvFromForm();return}const t=e.target.closest('#tpOpen');if(t&&TM&&TM.lv&&lvOn()){e.stopPropagation();e.preventDefault();lvOpen()}},true);
