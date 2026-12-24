/* ===================== v8.3 : bilans (semaine, mois), rapport PDF, comparaison de deux périodes =====================
   bilData(from,to) ne calcule qu'à partir de ce qui est noté : si une donnée manque, la ligne n'apparaît pas
   (jamais de statistique inventée). Le PDF est fait sur le téléphone (aucun service extérieur). */
const BILK={w:'Semaine',m:'Mois'};
function bilRange(k,ref){const d=parse(ref||TK);if(k==='w'){const a=monday(d);return {k,from:key(a),to:key(add(a,6))}}return {k,from:key(new Date(d.getFullYear(),d.getMonth(),1)),to:key(new Date(d.getFullYear(),d.getMonth()+1,0))}}
function bilShift(R,n){if(R.k==='w')return bilRange('w',key(add(parse(R.from),7*n)));const d=parse(R.from);return bilRange('m',key(new Date(d.getFullYear(),d.getMonth()+n,1)))}
const bilDays=(f,t)=>Math.round((parse(t)-parse(f))/864e5)+1;
function bilLab(R){if(R.k==='m'){const d=parse(R.from);return (mName(d.getFullYear(),d.getMonth(),'long')+' '+d.getFullYear()).replace(/^./,c=>c.toUpperCase())}
  const a=parse(R.from),b=parse(R.to);return a.toLocaleDateString(LOC(),{day:'numeric',month:'short'})+' – '+b.toLocaleDateString(LOC(),{day:'numeric',month:'short',year:'numeric'})}
/* meilleure valeur d'un exercice dans une séance (charge si elle existe, sinon secondes ou répétitions) */
function bilBest(s,x){const p=s.perf&&s.perf[x];if(!p||noMax(p))return null; /* v9.2.1 : EMOM et pyramide hors des performances (bilans, PDF) */const L=typeof plSets==='function'?plSets(p):[];const S2=L.length?L:[{r:+p.r||0,kg:+p.kg||0,sec:+p.sec||0}];
  const kg=Math.max(0,...S2.map(z=>+z.kg||0)),sec=Math.max(0,...S2.map(z=>+z.sec||0)),r=Math.max(0,...S2.map(z=>+z.r||0));return kg>0?{v:kg,u:'kg'}:sec>0?{v:sec,u:'s'}:r>0?{v:r,u:'rép.'}:null}
function bilData(from,to){const ss=S.sessions.filter(s=>s.date>=from&&s.date<=to),D={from,to,n:ss.length,days:new Set(ss.map(s=>s.date)).size,dur:ss.reduce((a,s)=>a+sDur(s),0),vol:Math.round(ss.reduce((a,s)=>a+sVol(s),0))};
  const exc={};ss.forEach(s=>s.ex.forEach(x=>exc[x]=(exc[x]||0)+1));D.ex=Object.entries(exc).sort((a,b)=>b[1]-a[1]);
  D.rest=arr(S.rest).filter(k=>k>=from&&k<=to).length;
  /* records battus pendant la période (records notés, historique) */
  D.recs=[];S.recs.forEach(r=>arr(r.hist).forEach((h,i,H)=>{if(h.d>=from&&h.d<=to&&i>0&&h.v>Math.max(...H.slice(0,i).map(z=>z.v)))D.recs.push({x:r.name,v:h.v,u:r.unit,d:h.d})}));
  /* groupes musculaires (séries pondérées, comme la répartition musculaire) */
  const nd=bilDays(from,to);D.mus=typeof anVol==='function'?anVol(nd,to):{};
  /* régularité : séances par semaine (semaines du lundi au dimanche qui touchent la période) */
  const wk={};ss.forEach(s=>{const w=wkOf(s.date);wk[w]=(wk[w]||0)+1});const weeks=[];for(let d=monday(parse(from));key(d)<=to;d=add(d,7))weeks.push(key(d));
  D.weeks=weeks.map(w=>({w,n:wk[w]||0}));D.goal=S.goal||0;D.goalHit=D.goal?D.weeks.filter(x=>x.n>=D.goal).length:0;
  /* récupération (si notée) */
  const R=typeof RC==='function'?RC():{},rk=Object.keys(R).filter(k=>k>=from&&k<=to),avg=f=>{const v=rk.map(k=>R[k][f]).filter(x=>x>0);return v.length?Math.round(v.reduce((a,b)=>a+b,0)/v.length*10)/10:null};
  D.rc={n:rk.length,sq:avg('sq'),en:avg('en'),fa:avg('fa'),sh:avg('sh')};
  /* mensurations : première et dernière mesure de la période */
  const mz=(L,lab,u)=>{const M=arr(L).filter(m=>m.d>=from&&m.d<=to).sort((a,b)=>a.d<b.d?-1:1);return M.length?{lab,u,a:M[0].v,b:M[M.length-1].v,n:M.length}:null};
  D.mz=[mz(S.bw,'Poids','kg'),mz(obj(S.meas).taille,'Tour de taille','cm'),mz(obj(S.meas).brasG,'Tour de bras gauche','cm'),mz(obj(S.meas).brasD,'Tour de bras droit','cm')].filter(Boolean);
  /* performances : meilleur de la période comparé au meilleur d'avant (même mesure) */
  const prev=S.sessions.filter(s=>s.date<from);D.prog=[];
  Object.keys(exc).forEach(x=>{let b=null;ss.forEach(s=>{const v=bilBest(s,x);if(v&&(!b||v.u===b.u&&v.v>b.v||(b.u!=='kg'&&v.u==='kg')))b=v});if(!b)return;let p=null;prev.forEach(s=>{const v=bilBest(s,x);if(v&&v.u===b.u&&(!p||v.v>p.v))p=v});
    D.prog.push({x,b,p,st:!p?'new':b.v>p.v?'up':b.v===p.v?'same':'down'})});
  D.wod=ss.filter(s=>s.wod&&s.wod.k).length;return D}
/* ---- affichage dans l'appli ---- */
let bilK='w',bilRef='';
function bilKpi(v,l){return '<div><b>'+v+'</b><span>'+esc(l)+'</span></div>'}
function bilHtml(D,R){const P=[],mus=Object.entries(D.mus||{}).filter(e=>e[1].v>0).sort((a,b)=>b[1].v-a[1].v),mx=mus.length?mus[0][1].v:1;
  if(!D.n&&!D.rest&&!D.rc.n&&!D.mz.length)return '<p class="note">Rien de noté sur cette période.</p>';
  P.push('<div class="bil8k">'+bilKpi(D.n,D.n>1?'séances':'séance')+bilKpi(D.dur?fmtDur(D.dur):'–','temps total')+bilKpi(D.vol?fmtKg(D.vol):'–','volume')+bilKpi(D.recs.length,D.recs.length>1?'records battus':'record battu')+'</div>');
  const reg=[D.days+' jour'+(D.days>1?'s':'')+' actif'+(D.days>1?'s':''),D.rest?D.rest+' jour'+(D.rest>1?'s':'')+' de repos noté'+(D.rest>1?'s':''):'',D.goal&&D.weeks.length>1?D.goalHit+' semaine'+(D.goalHit>1?'s':'')+' sur '+D.weeks.length+' avec l\'objectif atteint':'',D.wod?D.wod+' résultat'+(D.wod>1?'s':'')+' EMOM, AMRAP ou For Time':''].filter(Boolean);
  P.push('<h5 class="h5">Régularité</h5><p class="bil8p">'+reg.map(x=>'<span>'+esc(x)+'</span>').join('<span> · </span>')+'</p>');
  if(D.weeks.length>1)P.push('<div class="bil8w">'+D.weeks.map(w=>'<i style="--h:'+Math.min(100,w.n/Math.max(1,...D.weeks.map(z=>z.n))*100).toFixed(0)+'%"><b>'+w.n+'</b></i>').join('')+'</div>');
  if(D.ex.length)P.push('<h5 class="h5">Exercices</h5><ul class="bil8l">'+D.ex.slice(0,8).map(e=>'<li><span>'+esc(e[0])+'</span><b>'+esc(e[1]+' fois')+'</b></li>').join('')+'</ul>');
  if(D.prog.length){const up=D.prog.filter(p=>p.st==='up'),dn=D.prog.filter(p=>p.st==='down');P.push('<h5 class="h5">Performances</h5><ul class="bil8l">'+D.prog.slice().sort((a,b)=>({up:0,new:1,same:2,down:3})[a.st]-({up:0,new:1,same:2,down:3})[b.st]).slice(0,10).map(p=>'<li class="st-'+p.st+'"><span>'+esc(p.x)+'</span><b>'+esc(fmtN(p.b.v)+' '+p.b.u)+'</b><small>'+esc(p.st==='up'?'Progrès (avant : '+fmtN(p.p.v)+' '+p.p.u+')':p.st==='down'?'En dessous du meilleur d\'avant ('+fmtN(p.p.v)+' '+p.p.u+')':p.st==='same'?'Égal au meilleur d\'avant':'Première fois')+'</small></li>').join('')+'</ul>'+(up.length||dn.length?'<p class="note">'+esc(up.length+' exercice'+(up.length>1?'s':'')+' en progrès, '+dn.length+' en dessous de leur meilleur')+'</p>':''))}
  if(D.recs.length)P.push('<h5 class="h5">Records battus</h5><ul class="bil8l">'+D.recs.map(r=>'<li><span>'+esc(r.x)+'</span><b>'+esc(fmtN(r.v)+' '+unitL(r.u))+'</b><small>'+esc(dLong(r.d))+'</small></li>').join('')+'</ul>');
  if(mus.length)P.push('<h5 class="h5">Groupes musculaires</h5><ul class="bil8m">'+mus.slice(0,8).map(e=>'<li><span>'+esc(e[0])+'</span><i><em style="width:'+(e[1].v/mx*100).toFixed(0)+'%"></em></i><b>'+fmtN(e[1].v)+'</b></li>').join('')+'</ul><p class="note">Séries pondérées (comme la répartition musculaire).</p>');
  if(D.rc.n)P.push('<h5 class="h5">Récupération</h5><p class="bil8p">'+[D.rc.sq!==null?'Sommeil '+fmtN(D.rc.sq)+'/5':'',D.rc.sh!==null?fmtN(D.rc.sh)+' h de sommeil':'',D.rc.en!==null?'Énergie '+fmtN(D.rc.en)+'/5':'',D.rc.fa!==null?'Fatigue '+fmtN(D.rc.fa)+'/5':''].filter(Boolean).map(x=>'<span>'+esc(x)+'</span>').join('<span> · </span>')+'</p><p class="note">'+esc('Moyennes de '+D.rc.n+' jour'+(D.rc.n>1?'s':'')+' noté'+(D.rc.n>1?'s':''))+'</p>');
  if(D.mz.length)P.push('<h5 class="h5">Mensurations</h5><ul class="bil8l">'+D.mz.map(m=>{const d=Math.round((m.b-m.a)*10)/10;return '<li><span>'+esc(m.lab)+'</span><b>'+esc(fmtN(m.b)+' '+m.u)+'</b><small>'+esc(m.n>1?(d>0?'+':d<0?'−':'')+fmtN(Math.abs(d))+' '+m.u+' sur la période':'Une seule mesure')+'</small></li>'}).join('')+'</ul>');
  return P.join('')}
function bilSheet(k,ref){bilK=k||bilK||'w';bilRef=ref||bilRef||TK;bilDraw()}
function bilDraw(){const R=bilRange(bilK,bilRef),D=bilData(R.from,R.to),cur=bilRange(bilK,TK);
  openSheet('<h3>Bilan</h3><div class="seg bil8s" role="group" aria-label="Période">'+['w','m'].map(k=>'<button type="button" data-bilk="'+k+'" aria-pressed="'+(bilK===k)+'">'+BILK[k]+'</button>').join('')+'</div>'
    +'<div class="bil8n"><button type="button" class="ib" data-bilnav="-1" aria-label="Période précédente">'+ico('chev','flip')+'</button><b>'+esc(bilLab(R))+'</b><button type="button" class="ib" data-bilnav="1" aria-label="Période suivante"'+(R.from>=cur.from?' disabled':'')+'>'+ico('chev')+'</button></div>'
    +'<div class="bil8b rdx">'+bilHtml(D,R)+'</div>'
    +'<div class="acts"><button type="button" class="btn ghost" data-bilcmp="1">Comparer</button><button type="button" class="btn" data-bilpdf="1">'+ico('share')+' PDF</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-bilk],[data-bilnav],[data-bilpdf],[data-bilcmp],[data-bilopen],[data-cmpgo]');if(!b)return;const d=b.dataset;
  if(d.bilopen!==undefined){const o=$('bil');if(o&&b.closest('#bil'))o.remove();bilSheet(d.bilopen||'w',d.bilref||(d.bilopen===bilK&&bilRef?bilRef:TK));return}
  if(d.bilk){bilK=d.bilk;bilRef=TK;bilDraw();return}
  if(d.bilnav){const R=bilShift(bilRange(bilK,bilRef),+d.bilnav);if(R.from>TK)return;bilRef=R.from;bilDraw();return}
  if(d.bilpdf!==undefined){const R=bilRange(bilK,bilRef);bilPdf(R);return}
  if(d.bilcmp!==undefined){cmpSheet();return}
  if(d.cmpgo!==undefined){cmpDraw();return}});
/* ---- rapport PDF (mise en page : bandeau, chiffres clés, sections, barres) ---- */
function pdfCol(hex){const m=/^#?([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i.exec(hex||'');return m?[1,2,3].map(i=>(parseInt(m[i],16)/255).toFixed(3)).join(' '):'0.9 1 0.1'}
function pdfEnc(s){return String(s).replace(/[’‘]/g,"'").replace(/[“”«»]/g,'"').replace(/[–—−]/g,'-').replace(/…/g,'...').replace(/[  ]/g,' ').replace(/œ/g,'oe').replace(/Œ/g,'OE').replace(/·/g,'\xb7').replace(/[^\x20-\xff]/g,'').replace(/\\/g,'\\\\').replace(/\(/g,'\\(').replace(/\)/g,'\\)')}
function pdfDoc(){const P={W:595,H:842,M:40,pages:[],c:[],y:0};
  P.np=()=>{if(P.c.length)P.pages.push(P.c);P.c=[];P.y=P.H-P.M};
  P.need=h=>{if(P.y-h<P.M+24){P.np();return true}return false};
  P.t=(x,y,s,sz,o)=>{o=o||{};P.c.push('BT /'+(o.b?'F2':'F1')+' '+sz+' Tf '+(o.c||'0.1 0.1 0.12')+' rg '+x.toFixed(1)+' '+y.toFixed(1)+' Td ('+pdfEnc(trS(String(s)))+') Tj ET')};
  P.w=(s,sz,b)=>pdfEnc(trS(String(s))).length*sz*(b?.56:.5);
  P.tr=(xr,y,s,sz,o)=>P.t(xr-P.w(s,sz,o&&o.b),y,s,sz,o); /* aligné à droite */
  P.r=(x,y,w,h,c)=>P.c.push((c||'0.95 0.95 0.95')+' rg '+x.toFixed(1)+' '+y.toFixed(1)+' '+w.toFixed(1)+' '+h.toFixed(1)+' re f');
  P.l=(x1,y1,x2,y2,c,lw)=>P.c.push((c||'0.85 0.85 0.85')+' RG '+(lw||.6)+' w '+x1.toFixed(1)+' '+y1.toFixed(1)+' m '+x2.toFixed(1)+' '+y2.toFixed(1)+' l S');
  P.wrap=(s,sz,maxw,b)=>{const out=[];let row='';trS(String(s)).split(' ').forEach(wd=>{const nx=row?row+' '+wd:wd;if(pdfEnc(nx).length*sz*(b?.56:.5)>maxw&&row){out.push(row);row=wd}else row=nx});if(row)out.push(row);return out};
  P.blob=()=>{if(P.c.length)P.pages.push(P.c);const n=P.pages.length;P.pages.forEach((pc,i)=>{pc.push('BT /F1 8 Tf 0.55 0.55 0.58 rg '+P.M+' 22 Td ('+pdfEnc(trS('Carnet de séances'))+' \xb7 '+pdfEnc(trS('d\'après tes données notées'))+') Tj ET');pc.push('BT /F1 8 Tf 0.55 0.55 0.58 rg '+(P.W-P.M-30)+' 22 Td ('+(i+1)+' / '+n+') Tj ET')});
    const objs=['<< /Type /Catalog /Pages 2 0 R >>','','<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>','<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>'],kids=[];
    P.pages.forEach(pc=>{const st=pc.join('\n');objs.push('<< /Length '+st.length+' >>\nstream\n'+st+'\nendstream');const cid=objs.length;objs.push('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 '+P.W+' '+P.H+'] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents '+cid+' 0 R >>');kids.push(objs.length)});
    objs[1]='<< /Type /Pages /Kids ['+kids.map(k=>k+' 0 R').join(' ')+'] /Count '+kids.length+' >>';let out='%PDF-1.4\n%\xe2\xe3\xcf\xd3\n';const off=[];objs.forEach((o,i)=>{off.push(out.length);out+=(i+1)+' 0 obj\n'+o+'\nendobj\n'});
    const xr=out.length;out+='xref\n0 '+(objs.length+1)+'\n0000000000 65535 f \n'+off.map(o=>String(o).padStart(10,'0')+' 00000 n \n').join('')+'trailer\n<< /Size '+(objs.length+1)+' /Root 1 0 R >>\nstartxref\n'+xr+'\n%%EOF';
    const b=new Uint8Array(out.length);for(let i=0;i<out.length;i++)b[i]=out.charCodeAt(i)&255;return new Blob([b],{type:'application/pdf'})};
  P.np();return P}
function bilPdfDoc(R){const D=bilData(R.from,R.to),P=pdfDoc(),A=pdfCol(typeof curAcc==='function'?curAcc():'#e4ff1a'),M=P.M,W=P.W,CW=W-2*M;
  /* bandeau */
  P.r(0,P.H-118,W,118,'0.07 0.07 0.08');P.r(0,P.H-122,W,4,A);
  P.t(M,P.H-58,R.k==='m'?'Bilan du mois':'Bilan de la semaine',24,{b:1,c:'1 1 1'});P.t(M,P.H-84,bilLab(R),13,{c:'0.82 0.82 0.85'});if(S.name)P.tr(W-M,P.H-58,S.name,12,{b:1,c:A});
  P.y=P.H-150;
  /* chiffres clés */
  const K=[[String(D.n),D.n>1?'séances':'séance'],[D.dur?fmtDur(D.dur):'-','temps total'],[D.vol?fmtKg(D.vol):'-','volume'],[String(D.recs.length),D.recs.length>1?'records battus':'record battu']],tw=(CW-3*10)/4;
  K.forEach((k,i)=>{const x=M+i*(tw+10);P.r(x,P.y-58,tw,58,'0.95 0.95 0.96');P.r(x,P.y-58,3,58,A);P.t(x+12,P.y-30,k[0],18,{b:1});P.t(x+12,P.y-48,k[1],9,{c:'0.4 0.4 0.43'})});P.y-=82;
  const sec=t=>{P.need(46);P.t(M,P.y-14,t,13,{b:1});P.l(M,P.y-21,M+CW,P.y-21,'0.85 0.85 0.87');P.y-=34};
  const row=(a,b,c)=>{const lines=P.wrap(a,10.5,CW*.55);P.need(16*lines.length+(c?12:0));lines.forEach((l,i)=>{P.t(M,P.y-12-i*14,l,10.5)});if(b)P.tr(M+CW,P.y-12,b,10.5,{b:1});P.y-=14*lines.length+2;if(c){P.t(M,P.y-10,c,8.5,{c:'0.45 0.45 0.48'});P.y-=13}P.y-=4};
  if(!D.n&&!D.rest&&!D.rc.n&&!D.mz.length){row('Rien de noté sur cette période.');return P.blob()}
  sec('Régularité');
  row('Jours actifs',String(D.days));if(D.rest)row('Jours de repos notés',String(D.rest));if(D.goal&&D.weeks.length>1)row('Semaines avec l\'objectif atteint',D.goalHit+' / '+D.weeks.length);if(D.wod)row('Résultats EMOM, AMRAP, For Time',String(D.wod));
  if(D.weeks.length>1){P.need(70);const mx=Math.max(1,...D.weeks.map(w=>w.n)),bw=Math.min(46,(CW-(D.weeks.length-1)*8)/D.weeks.length);D.weeks.forEach((w,i)=>{const h=Math.max(2,44*w.n/mx),x=M+i*(bw+8);P.r(x,P.y-50,bw,h,w.n?A:'0.9 0.9 0.9');P.t(x+bw/2-3,P.y-62,String(w.n),8.5,{c:'0.4 0.4 0.43'})});P.y-=74}
  if(D.ex.length){sec('Exercices');D.ex.slice(0,12).forEach(e=>row(e[0],e[1]+' fois'))}
  if(D.prog.length){sec('Performances');D.prog.slice().sort((a,b)=>({up:0,new:1,same:2,down:3})[a.st]-({up:0,new:1,same:2,down:3})[b.st]).slice(0,14).forEach(p=>row(p.x,fmtN(p.b.v)+' '+p.b.u,p.st==='up'?'Progrès (avant : '+fmtN(p.p.v)+' '+p.p.u+')':p.st==='down'?'En dessous du meilleur d\'avant ('+fmtN(p.p.v)+' '+p.p.u+')':p.st==='same'?'Égal au meilleur d\'avant':'Première fois'))}
  if(D.recs.length){sec('Records battus');D.recs.forEach(r=>row(r.x,fmtN(r.v)+' '+unitL(r.u),dLong(r.d)))}
  const mus=Object.entries(D.mus||{}).filter(e=>e[1].v>0).sort((a,b)=>b[1].v-a[1].v);
  if(mus.length){sec('Groupes musculaires');const mx=mus[0][1].v;mus.slice(0,10).forEach(e=>{P.need(18);P.t(M,P.y-11,e[0],10);P.r(M+130,P.y-12,CW-180,8,'0.92 0.92 0.93');P.r(M+130,P.y-12,(CW-180)*e[1].v/mx,8,A);P.tr(M+CW,P.y-11,fmtN(e[1].v),10,{b:1});P.y-=18});P.t(M,P.y-8,'Séries pondérées (comme la répartition musculaire).',8.5,{c:'0.45 0.45 0.48'});P.y-=20}
  if(D.rc.n){sec('Récupération');if(D.rc.sq!==null)row('Qualité du sommeil',fmtN(D.rc.sq)+' / 5');if(D.rc.sh!==null)row('Durée du sommeil',fmtN(D.rc.sh)+' h');if(D.rc.en!==null)row('Énergie',fmtN(D.rc.en)+' / 5');if(D.rc.fa!==null)row('Fatigue',fmtN(D.rc.fa)+' / 5');P.t(M,P.y-8,'Moyennes de '+D.rc.n+' jour'+(D.rc.n>1?'s':'')+' noté'+(D.rc.n>1?'s':''),8.5,{c:'0.45 0.45 0.48'});P.y-=20}
  if(D.mz.length){sec('Mensurations');D.mz.forEach(m=>{const d=Math.round((m.b-m.a)*10)/10;row(m.lab,fmtN(m.b)+' '+m.u,m.n>1?(d>0?'+':d<0?'-':'')+fmtN(Math.abs(d))+' '+m.u+' sur la période':'Une seule mesure')})}
  return P.blob()}
function bilPdf(R){try{const b=bilPdfDoc(R);shareFile(b,'carnet-bilan-'+R.from+'.pdf')}catch(e){toast('Erreur : '+(e&&e.message||e))}}
/* ---- comparer deux périodes : séances, volume, temps, fréquence, régularité, records, muscles, performances, récupération ---- */
let cmpA=null,cmpB=null;
function cmpPreset(p){if(p==='4w'){const a={from:key(add(T,-27)),to:TK};return [a,{from:key(add(T,-55)),to:key(add(T,-28))}]}const A=bilRange(p==='w'?'w':'m',TK),B=bilShift(A,-1);return [{from:A.from,to:A.to},{from:B.from,to:B.to}]}
function cmpSheet(p){const P=cmpPreset(p||(bilK==='w'?'w':'m'));cmpA=P[0];cmpB=P[1];cmpDraw(1)}
const cmpD=(a,b,f)=>{const d=Math.round((a-b)*10)/10;return d===0?'=':(d>0?'+':'−')+(f?f(Math.abs(d)):fmtN(Math.abs(d)))};
function cmpDraw(keep){if(!keep){const v=id=>($(id)||{}).value||'';const af=v('cmpAf'),at=v('cmpAt'),bf=v('cmpBf'),bt=v('cmpBt');if(af&&at&&af<=at)cmpA={from:af,to:at};if(bf&&bt&&bf<=bt)cmpB={from:bf,to:bt}}
  const A=bilData(cmpA.from,cmpA.to),B=bilData(cmpB.from,cmpB.to),wa=Math.max(1,bilDays(cmpA.from,cmpA.to)/7),wb=Math.max(1,bilDays(cmpB.from,cmpB.to)/7);
  const rows=[['Séances',A.n,B.n],['Jours actifs',A.days,B.days],['Séances par semaine',Math.round(A.n/wa*10)/10,Math.round(B.n/wb*10)/10],['Temps total',A.dur,B.dur,fmtDur],['Volume',A.vol,B.vol,fmtKg],['Records battus',A.recs.length,B.recs.length],['Jours de repos notés',A.rest,B.rest]];
  if(A.rc.n||B.rc.n)[['Énergie (1 à 5)','en'],['Fatigue (1 à 5)','fa'],['Sommeil (1 à 5)','sq']].forEach(z=>{if(A.rc[z[1]]!==null||B.rc[z[1]]!==null)rows.push([z[0],A.rc[z[1]],B.rc[z[1]]])});
  const tr=r=>{const f=r[3],va=r[1],vb=r[2],has=va!==null&&va!==undefined&&vb!==null&&vb!==undefined;return '<tr><th>'+esc(r[0])+'</th><td>'+(va===null||va===undefined?'–':esc(f?f(va):fmtN(va)))+'</td><td>'+(vb===null||vb===undefined?'–':esc(f?f(vb):fmtN(vb)))+'</td><td class="d">'+(has?esc(cmpD(va,vb,f)):'–')+'</td></tr>'};
  const G=ANG.filter(g=>(A.mus[g]&&A.mus[g].v)||(B.mus[g]&&B.mus[g].v)),mx=Math.max(1,...G.map(g=>Math.max(A.mus[g].v,B.mus[g].v)));
  const common=A.prog.filter(p=>B.prog.some(q=>q.x===p.x&&q.b.u===p.b.u)).map(p=>({x:p.x,u:p.b.u,a:p.b.v,b:B.prog.find(q=>q.x===p.x).b.v})).slice(0,10);
  const jr=d=>parse(d).toLocaleDateString(LOC(),{day:'numeric',month:'short'}).replace(/ /g,'\u00a0'),lab=r=>jr(r.from)+' – '+jr(r.to); /* la ligne ne se coupe qu'entre les deux dates */
  openSheet('<h3>Comparer deux périodes</h3><div class="pl7pls cmp8p">'+[['m','Ce mois et le mois d\'avant'],['4w','4 semaines et les 4 d\'avant'],['w','Cette semaine et celle d\'avant']].map(z=>'<button type="button" class="chip sm" data-cmpp="'+z[0]+'">'+esc(z[1])+'</button>').join('')+'</div>'
    +'<details class="sk8x"><summary><span>Choisir les dates</span></summary><div class="cmp8f"><b>A</b><input type="date" id="cmpAf" value="'+cmpA.from+'" max="'+TK+'"><input type="date" id="cmpAt" value="'+cmpA.to+'"><b>B</b><input type="date" id="cmpBf" value="'+cmpB.from+'" max="'+TK+'"><input type="date" id="cmpBt" value="'+cmpB.to+'"></div><button type="button" class="btn sm" data-cmpgo="1">Comparer</button></details>'
    +'<table class="cmp8t"><thead><tr><th></th><th>A<small>'+esc(lab(cmpA))+'</small></th><th>B<small>'+esc(lab(cmpB))+'</small></th><th>Écart</th></tr></thead><tbody>'+rows.map(tr).join('')+'</tbody></table>'
    +(G.length?'<h5 class="h5">Groupes musculaires</h5><ul class="cmp8m">'+G.map(g=>'<li><span>'+esc(g)+'</span><i class="a"><em style="width:'+(A.mus[g].v/mx*100).toFixed(0)+'%"></em></i><i class="b"><em style="width:'+(B.mus[g].v/mx*100).toFixed(0)+'%"></em></i><b>'+fmtN(A.mus[g].v)+' / '+fmtN(B.mus[g].v)+'</b></li>').join('')+'</ul><p class="note"><span class="cmp8k a"></span> A <span class="cmp8k b"></span> B · séries pondérées</p>':'')
    +(common.length?'<h5 class="h5">Performances (meilleur de chaque période)</h5><ul class="bil8l">'+common.map(c=>'<li><span>'+esc(c.x)+'</span><b>'+esc(fmtN(c.a)+' / '+fmtN(c.b)+' '+c.u)+'</b><small>'+esc(cmpD(c.a,c.b))+'</small></li>').join('')+'</ul>':'')
    +'<p class="note">Comparaison de tes données notées, sans interprétation.</p><div class="acts"><button type="button" class="btn ghost" data-bilopen="'+bilK+'">Retour au bilan</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-cmpp]');if(!b)return;const P=cmpPreset(b.dataset.cmpp);cmpA=P[0];cmpB=P[1];cmpDraw(1)});
