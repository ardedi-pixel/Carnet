/* ===================== v8.3 : bilans (semaine, mois), rapport PDF, comparaison de deux périodes =====================
   bilData(from,to) ne calcule qu'à partir de ce qui est noté : si une donnée manque, la ligne n'apparaît pas
   (jamais de statistique inventée). Le PDF est fait sur le téléphone (aucun service extérieur). */
const BILK={w:'Semaine',m:'Mois'};
function bilRange(k,ref){const d=parse(ref||TK);if(k==='w'){const a=monday(d);return {k,from:key(a),to:key(add(a,6))}}return {k,from:key(new Date(d.getFullYear(),d.getMonth(),1)),to:key(new Date(d.getFullYear(),d.getMonth()+1,0))}}
function bilShift(R,n){if(R.k==='w')return bilRange('w',key(add(parse(R.from),7*n)));const d=parse(R.from);return bilRange('m',key(new Date(d.getFullYear(),d.getMonth()+n,1)))}
const bilDays=(f,t)=>jEntre(f,t)+1;
function bilLab(R){if(R.k==='m'){const d=parse(R.from);return (mName(d.getFullYear(),d.getMonth(),'long')+' '+d.getFullYear()).replace(/^./,c=>c.toUpperCase())}
  const a=parse(R.from),b=parse(R.to);return a.toLocaleDateString(LOC(),{day:'numeric',month:'short'})+' – '+b.toLocaleDateString(LOC(),{day:'numeric',month:'short',year:'numeric'})}
function bilData(from,to){const ss=S.sessions.filter(s=>s.date>=from&&s.date<=to),D={from,to,n:ss.length,days:new Set(ss.map(s=>s.date)).size,dur:ss.reduce((a,s)=>a+sDur(s),0),vol:Math.round(ss.reduce((a,s)=>a+sVol(s),0))};
  const exc={};ss.forEach(s=>s.ex.forEach(x=>exc[x]=(exc[x]||0)+1));D.ex=Object.entries(exc).sort((a,b)=>b[1]-a[1]);
  D.rest=arr(S.rest).filter(k=>k>=from&&k<=to).length;
  /* records battus pendant la période (records notés, historique) */
  D.recs=recEv(from,to);
  /* groupes musculaires (séries pondérées, comme la répartition musculaire) */
  const nd=bilDays(from,to);D.mus=typeof anVol==='function'?anVol(nd,to):{};
  /* régularité : séances par semaine, du lundi au dimanche. v9.3 : semaines entières, même à cheval sur deux mois (coupées, elles passaient pour « objectif manqué ») ;
     pas celles à venir, et celle en cours ne compte pour l'objectif que s'il est déjà atteint (comme dans Progrès) */
  D.weeks=[];for(let d=monday(parse(from));key(d)<=to&&key(d)<=TK;d=add(d,7)){const w=key(d),e=key(add(d,6));D.weeks.push({w,n:S.sessions.filter(s=>s.date>=w&&s.date<=e).length,cur:e>=TK})}
  D.goal=S.goal||0;const gw=D.weeks.filter(x=>!x.cur||x.n>=D.goal);D.goalN=gw.length;D.goalHit=D.goal?gw.filter(x=>x.n>=D.goal).length:0;
  /* récupération (si notée) */
  const R=typeof RC==='function'?RC():{},rk=Object.keys(R).filter(k=>k>=from&&k<=to),avg=f=>{const v=rk.map(k=>R[k][f]).filter(x=>x>0);return v.length?Math.round(v.reduce((a,b)=>a+b,0)/v.length*10)/10:null};
  D.rc={n:rk.length,sq:avg('sq'),en:avg('en'),fa:avg('fa'),sh:avg('sh')};
  /* mensurations : première et dernière mesure de la période */
  const mz=(L,lab,u)=>{const M=arr(L).filter(m=>m.d>=from&&m.d<=to).sort((a,b)=>a.d<b.d?-1:1);return M.length?{lab,u,a:M[0].v,b:M[M.length-1].v,n:M.length}:null};
  D.mz=[mz(S.bw,'Poids','kg'),mz(obj(S.meas).taille,'Tour de taille','cm'),mz(obj(S.meas).brasG,'Tour de bras gauche','cm'),mz(obj(S.meas).brasD,'Tour de bras droit','cm')].filter(Boolean);
  /* performances : meilleure série de la période comparée à la meilleure d'avant. v9.3 : même mesure que dans Progrès (une seule série lestée faisait tout comparer en kilos) */
  D.prog=[];Object.keys(exc).forEach(x=>{const A=pfRows(x),C=A.filter(r=>r.d>=from&&r.d<=to),m=C.length?pfMain(x,C):'',b=m?pfTop(m,C):null;if(!b||!b.v)return;
    const p=pfTop(m,A.filter(r=>r.d<from)),e=p.v?pfDelta(m,x,p,b).s:0;D.prog.push({x,m,b,p:p.v?p:null,st:!p.v?'new':e>0?'up':e<0?'down':'same'})});
  D.wod=ss.filter(s=>s.wod&&s.wod.k).length;return D}
/* ---- affichage dans l'appli ---- */
const bilAv=p=>p.st==='new'?'Première fois':p.st==='same'?'Égal au meilleur d\'avant':p.st==='up'?'Progrès (avant : '+pfTxt(p.m,p.x,p.p)+')':'En dessous du meilleur d\'avant ('+pfTxt(p.m,p.x,p.p)+')';
/* v9.3 : les n premières lignes, les autres à ouvrir (avant : coupées sans le dire) */
const plusL=(L,n,f,o,c)=>L.length<=n+1?o+L.map(f).join('')+c:o+L.slice(0,n).map(f).join('')+c+'<details class="sk8x"><summary><span>'+esc('+'+(L.length-n)+' autres')+'</span></summary>'+o+L.slice(n).map(f).join('')+c+'</details>',bilUl=(L,n,f)=>plusL(L,n,f,'<ul class="bil8l">','</ul>');
const bilTri=L=>{const o={up:0,new:1,same:2,down:3};return L.slice().sort((a,b)=>o[a.st]-o[b.st])};
let bilK='w',bilRef='';
/* v9.5 : en anglais, zéro est au pluriel (« 0 sessions »), en français au singulier */
const zPl=(n,a,b)=>n>1||!n&&S.lang!=='fr'?b:a;
function bilKpi(v,l){return '<div><b>'+v+'</b><span>'+esc(l)+'</span></div>'}
function bilHtml(D,R){const P=[],mus=Object.entries(D.mus||{}).filter(e=>e[1].v>0).sort((a,b)=>b[1].v-a[1].v),mx=mus.length?mus[0][1].v:1;
  if(!D.n&&!D.rest&&!D.rc.n&&!D.mz.length)return '<p class="note">Rien de noté sur cette période.</p>';
  P.push('<div class="bil8k">'+bilKpi(D.n,zPl(D.n,'séance','séances'))+bilKpi(D.dur?fmtDur(D.dur):'–','temps total')+bilKpi(D.vol?fmtKg(D.vol):'–','volume')+bilKpi(D.recs.length,zPl(D.recs.length,'record battu','records battus'))+'</div>');
  const reg=[D.days+' jour'+(D.days>1?'s':'')+' actif'+(D.days>1?'s':''),D.rest?D.rest+' jour'+(D.rest>1?'s':'')+' de repos noté'+(D.rest>1?'s':''):'',D.goal&&D.weeks.length>1?D.goalHit+' semaine'+(D.goalHit>1?'s':'')+' sur '+D.goalN+' avec l\'objectif atteint':'',D.wod?D.wod+' résultat'+(D.wod>1?'s':'')+' EMOM, AMRAP ou For Time':''].filter(Boolean);
  P.push('<h5 class="h5">Régularité</h5><p class="bil8p">'+reg.map(x=>'<span>'+esc(x)+'</span>').join('<span> · </span>')+'</p>');
  if(D.weeks.length>1)P.push('<div id="bilW"></div>');
  if(D.ex.length)P.push('<h5 class="h5">Exercices</h5>'+bilUl(D.ex,8,e=>'<li><span>'+esc(e[0])+'</span><b>'+esc(e[1]+' fois')+'</b></li>'));
  if(D.prog.length){const up=D.prog.filter(p=>p.st==='up'),dn=D.prog.filter(p=>p.st==='down');P.push('<h5 class="h5">Performances</h5>'+bilUl(bilTri(D.prog),10,p=>'<li class="st-'+p.st+'"><span>'+esc(p.x)+'</span><b>'+esc(pfTxt(p.m,p.x,p.b))+'</b><small>'+esc(bilAv(p))+'</small></li>')+(up.length||dn.length?'<p class="note">'+esc(up.length+' exercice'+(up.length>1?'s':'')+' en progrès, '+dn.length+' en dessous de leur meilleur')+'</p>':''))}
  if(D.recs.length)P.push('<h5 class="h5">Records battus</h5><ul class="bil8l">'+D.recs.map(r=>'<li><span>'+esc(r.x)+'</span><b>'+esc(fmtN(r.v)+' '+unitL(r.u))+'</b><small>'+esc(dLong(r.d))+'</small></li>').join('')+'</ul>');
  if(mus.length)P.push('<h5 class="h5">Groupes musculaires</h5><ul class="bil8m">'+mus.map(e=>'<li><span>'+esc(e[0])+'</span><i><em style="width:'+(e[1].v/mx*100).toFixed(0)+'%"></em></i><b>'+fmtN(e[1].v)+'</b></li>').join('')+'</ul><p class="note">Séries pondérées (comme la répartition musculaire).</p>');
  if(D.rc.n)P.push('<h5 class="h5">Récupération</h5><p class="bil8p">'+[D.rc.sq!==null?'Sommeil '+fmtN(D.rc.sq)+'/5':'',D.rc.sh!==null?fmtN(D.rc.sh)+' h de sommeil':'',D.rc.en!==null?'Énergie '+fmtN(D.rc.en)+'/5':'',D.rc.fa!==null?'Fatigue '+fmtN(D.rc.fa)+'/5':''].filter(Boolean).map(x=>'<span>'+esc(x)+'</span>').join('<span> · </span>')+'</p><p class="note">'+esc('Moyennes de '+D.rc.n+' jour'+(D.rc.n>1?'s':'')+' noté'+(D.rc.n>1?'s':''))+'</p>');
  if(D.mz.length)P.push('<h5 class="h5">Mensurations</h5><ul class="bil8l">'+D.mz.map(m=>{const d=Math.round((m.b-m.a)*10)/10;return '<li><span>'+esc(m.lab)+'</span><b>'+esc(fmtN(m.b)+' '+m.u)+'</b><small>'+esc(m.n>1?(d>0?'+':d<0?'−':'')+fmtN(Math.abs(d))+' '+m.u+' sur la période':'Une seule mesure')+'</small></li>'}).join('')+'</ul>');
  return P.join('')}
function bilSheet(k,ref){bilK=k||bilK||'w';bilRef=ref||bilRef||TK;bilDraw()}
function bilDraw(){const R=bilRange(bilK,bilRef),D=bilData(R.from,R.to),cur=bilRange(bilK,TK);
  openSheet('<h3>Bilan</h3><div class="seg bil8s" role="group" aria-label="Période">'+['w','m'].map(k=>'<button type="button" data-bilk="'+k+'" aria-pressed="'+(bilK===k)+'">'+BILK[k]+'</button>').join('')+'</div>'
    +'<div class="bil8n"><button type="button" class="ib" data-bilnav="-1" aria-label="Période précédente">'+ico('chev','flip')+'</button><b>'+esc(bilLab(R))+'</b><button type="button" class="ib" data-bilnav="1" aria-label="Période suivante"'+(R.from>=cur.from?' disabled':'')+'>'+ico('chev')+'</button></div>'
    +'<div class="bil8b rdx">'+bilHtml(D,R)+'</div>'
    +'<div class="acts"><button type="button" class="btn ghost" data-bilcmp="1">Comparer</button><button type="button" class="btn" data-bilpdf="1">'+ico('share')+' PDF</button></div>');
  /* v9.3 : le même graphique que « Régularité » ; avant, des barres sans date : la première semaine peut commencer le mois d'avant, et la somme ne tombait pas sur le nombre de séances */
  if($('bilW'))grBars('bilW',D.weeks.map(w=>({v:w.n,l:dShort(w.w),a:w.n?w.n+' séance'+(w.n>1?'s':''):'aucune séance',b:w.w===wkOf(TK)?'cette semaine':'semaine du '+dLong(w.w),hi:!D.goal||w.n>=D.goal})),{h:130,int:1,lab:'Séances',goal:D.goal?{v:D.goal}:null})}
document.addEventListener('click',e=>{const b=e.target.closest('[data-bilk],[data-bilnav],[data-bilpdf],[data-bilcmp],[data-bilopen],[data-cmpgo]');if(!b)return;const d=b.dataset;
  if(d.bilopen!==undefined){const o=$('bil');if(o&&b.closest('#bil'))o.remove();bilSheet(d.bilopen||'w',d.bilref||(d.bilopen===bilK&&bilRef?bilRef:TK));return}
  if(d.bilk){bilK=d.bilk;bilRef=TK;bilDraw();return}
  if(d.bilnav){const R=bilShift(bilRange(bilK,bilRef),+d.bilnav);if(R.from>TK)return;bilRef=R.from;bilDraw();return}
  if(d.bilpdf!==undefined){const R=bilRange(bilK,bilRef);bilPdf(R);return}
  if(d.bilcmp!==undefined){cmpSheet();return}
  if(d.cmpgo!==undefined){cmpDraw();return}});
/* ---- PDF : un seul moteur pour les bilans, le rapport du coach et l'export des séances (v9.3 ; avant : deux copies) ---- */
function pdfCol(hex){const m=/^#?([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i.exec(hex||'');return m?[1,2,3].map(i=>(parseInt(m[i],16)/255).toFixed(3)).join(' '):'0.9 1 0.1'}
function pdfTxt(s){return String(s).replace(/[’‘]/g,"'").replace(/[“”]/g,'"').replace(/[–—−]/g,'-').replace(/…/g,'...').replace(/[\u00a0\u202f\u2009]/g,' ').replace(/œ/g,'oe').replace(/Œ/g,'OE').replace(/[^\x20-\xff]/g,'')} /* v9.3 : l'espace des milliers reste une espace (« 27 373 kg », avant : « 27373 kg ») */
const pdfEnc=s=>pdfTxt(s).replace(/\\/g,'\\\\').replace(/\(/g,'\\(').replace(/\)/g,'\\)');
/* v9.3 : largeur exacte de chaque lettre de l'espace à « ~ » (police Helvetica du PDF, normale puis grasse, pour 1000) : les valeurs de droite sont alignées ; une lettre accentuée a la largeur de la lettre nue */
const PDFW=['278 278 355 556 556 889 667 191 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556 278 278 584 584 584 556 1015 667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 667 778 722 667 611 722 667 944 667 667 611 278 278 278 469 556 333 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 556 556 333 500 278 556 500 722 500 500 500 334 260 334 584','278 333 474 556 556 889 722 238 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556 333 333 584 584 584 611 975 722 722 722 722 667 611 778 722 278 556 722 611 833 722 778 667 778 722 667 611 722 667 944 667 667 611 333 278 333 584 556 333 556 611 556 611 556 333 611 611 278 278 556 278 889 611 611 611 611 389 556 333 611 556 778 556 556 500 389 280 389 584'].map(s=>s.split(' ').map(Number));
let pdfCw=null;
const pdfW=(t,b)=>{pdfCw=pdfCw||PDFW.map(W=>Array.from({length:256},(_,i)=>i===183?278:i===215?584:W[String.fromCharCode(i).normalize('NFD').charCodeAt(0)-32]||556));const C=pdfCw[b?1:0];let n=0;for(let i=0;i<t.length;i++)n+=C[t.charCodeAt(i)];return n/1000}; /* t : texte déjà nettoyé par pdfTxt */
const pdfLen=(s,b)=>pdfW(pdfTxt(s),b);
function pdfDoc(){const P={W:595,H:842,M:40,pages:[],c:[],y:0};
  P.np=()=>{if(P.c.length)P.pages.push(P.c);P.c=[];P.y=P.H-P.M};
  P.need=h=>{if(P.y-h<P.M+24){P.np();return true}return false};
  P.t=(x,y,s,sz,o)=>{o=o||{};P.c.push('BT /'+(o.b?'F2':'F1')+' '+sz+' Tf '+(o.c||'0.1 0.1 0.12')+' rg '+x.toFixed(1)+' '+y.toFixed(1)+' Td ('+pdfEnc(o.n?String(s):trS(String(s)))+') Tj ET')}; /* o.n : déjà traduit (B-055) */
  P.w=(s,sz,b)=>pdfLen(trS(String(s)),b)*sz;
  P.tr=(xr,y,s,sz,o)=>P.t(xr-P.w(s,sz,o&&o.b),y,s,sz,o); /* aligné à droite */
  P.r=(x,y,w,h,c)=>P.c.push((c||'0.95 0.95 0.95')+' rg '+x.toFixed(1)+' '+y.toFixed(1)+' '+w.toFixed(1)+' '+h.toFixed(1)+' re f');
  P.l=(x1,y1,x2,y2,c,lw)=>P.c.push((c||'0.85 0.85 0.85')+' RG '+(lw||.6)+' w '+x1.toFixed(1)+' '+y1.toFixed(1)+' m '+x2.toFixed(1)+' '+y2.toFixed(1)+' l S');
  /* v9.3 : un retour à la ligne tapé dans une note reste un retour à la ligne (avant : mots collés) ; un mot plus long que la ligne (un lien) est coupé */
  P.wrap=(s,sz,maxw,b,n)=>{const out=[],l=x=>pdfW(x,b)*sz,sp=l(' ');(n?String(s):trS(String(s))).split('\n').forEach(par=>{let row='',w=0;
    pdfTxt(par).split(' ').forEach(wd=>{while(l(wd)>maxw){if(row)out.push(row);row='';w=0;let k=wd.length-1;while(k>1&&l(wd.slice(0,k))>maxw)k--;out.push(wd.slice(0,k));wd=wd.slice(k)}
      const lw=l(wd);if(row&&w+sp+lw>maxw){out.push(row);row=wd;w=lw}else{w+=(row?sp:0)+lw;row=row?row+' '+wd:wd}});if(row)out.push(row)});return out};
  /* v9.3 : titre de section et ligne (libellé, valeur à droite, détail dessous), les mêmes pour le bilan et le rapport du coach ; un titre n'est jamais seul en bas de page, un long détail continue sur la page suivante ; n : détail déjà dans la bonne langue (texte écrit par la personne) */
  P.sec=t=>{if(!P.need(78))P.y-=8;P.t(P.M,P.y-14,t,13,{b:1});P.l(P.M,P.y-21,P.W-P.M,P.y-21,'0.85 0.85 0.87');P.y-=34};
  P.row=(a,b,c,n)=>{const cw=P.W-2*P.M,L=P.wrap(a,10.5,cw*.58);P.need(16*L.length+(c?12:0));L.forEach((l,i)=>P.t(P.M,P.y-12-i*14,l,10.5,{n:1}));if(b)P.tr(P.M+cw,P.y-12,b,10.5,{b:1});P.y-=14*L.length+2;
    if(c){P.wrap(c,8.5,cw,0,n).forEach(l=>{P.need(12);P.t(P.M,P.y-10,l,8.5,{c:'0.45 0.45 0.48',n:1});P.y-=12});P.y-=1}P.y-=4};
  P.blob=()=>{if(P.c.length)P.pages.push(P.c);const n=P.pages.length;P.pages.forEach((pc,i)=>{pc.push('BT /F1 8 Tf 0.55 0.55 0.58 rg '+P.M+' 22 Td ('+pdfEnc(trS('Carnet de séances'))+' \xb7 '+pdfEnc(trS('d\'après tes données notées'))+') Tj ET');pc.push('BT /F1 8 Tf 0.55 0.55 0.58 rg '+(P.W-P.M-pdfLen((i+1)+' / '+n)*8).toFixed(1)+' 22 Td ('+(i+1)+' / '+n+') Tj ET')});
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
  const K=[[String(D.n),zPl(D.n,'séance','séances')],[D.dur?fmtDur(D.dur):'-','temps total'],[D.vol?fmtKg(D.vol):'-','volume'],[String(D.recs.length),zPl(D.recs.length,'record battu','records battus')]],tw=(CW-3*10)/4;
  K.forEach((k,i)=>{const x=M+i*(tw+10);P.r(x,P.y-58,tw,58,'0.95 0.95 0.96');P.r(x,P.y-58,3,58,A);P.t(x+12,P.y-30,k[0],18,{b:1});P.t(x+12,P.y-48,k[1],9,{c:'0.4 0.4 0.43'})});P.y-=82;
  const {sec,row}=P;
  if(!D.n&&!D.rest&&!D.rc.n&&!D.mz.length){row('Rien de noté sur cette période.');return P.blob()}
  sec('Régularité');
  row('Jours actifs',String(D.days));if(D.rest)row('Jours de repos notés',String(D.rest));if(D.goal&&D.weeks.length>1)row('Semaines avec l\'objectif atteint',D.goalHit+' / '+D.goalN);if(D.wod)row('Résultats EMOM, AMRAP, For Time',String(D.wod));
  if(D.weeks.length>1){P.need(70);const mx=Math.max(1,...D.weeks.map(w=>w.n)),bw=Math.min(46,(CW-(D.weeks.length-1)*8)/D.weeks.length);D.weeks.forEach((w,i)=>{const h=Math.max(2,44*w.n/mx),x=M+i*(bw+8);P.r(x,P.y-50,bw,h,w.n?A:'0.9 0.9 0.9');P.t(x+bw/2-3,P.y-62,String(w.n),8.5,{c:'0.4 0.4 0.43'})});P.y-=74}
  if(D.ex.length){sec('Exercices');D.ex.forEach(e=>row(e[0],e[1]+' fois'))}
  if(D.prog.length){sec('Performances');bilTri(D.prog).forEach(p=>row(p.x,pfTxt(p.m,p.x,p.b),bilAv(p)))}
  if(D.recs.length){sec('Records battus');D.recs.forEach(r=>row(r.x,fmtN(r.v)+' '+unitL(r.u),dLong(r.d)))}
  const mus=Object.entries(D.mus||{}).filter(e=>e[1].v>0).sort((a,b)=>b[1].v-a[1].v);
  if(mus.length){sec('Groupes musculaires');const mx=mus[0][1].v;mus.forEach(e=>{P.need(18);P.t(M,P.y-11,e[0],10);P.r(M+130,P.y-12,CW-180,8,'0.92 0.92 0.93');P.r(M+130,P.y-12,(CW-180)*e[1].v/mx,8,A);P.tr(M+CW,P.y-11,fmtN(e[1].v),10,{b:1});P.y-=18});P.t(M,P.y-8,'Séries pondérées (comme la répartition musculaire).',8.5,{c:'0.45 0.45 0.48'});P.y-=20}
  if(D.rc.n){sec('Récupération');if(D.rc.sq!==null)row('Qualité du sommeil',fmtN(D.rc.sq)+' / 5');if(D.rc.sh!==null)row('Durée du sommeil',fmtN(D.rc.sh)+' h');if(D.rc.en!==null)row('Énergie',fmtN(D.rc.en)+' / 5');if(D.rc.fa!==null)row('Fatigue',fmtN(D.rc.fa)+' / 5');P.t(M,P.y-8,'Moyennes de '+D.rc.n+' jour'+(D.rc.n>1?'s':'')+' noté'+(D.rc.n>1?'s':''),8.5,{c:'0.45 0.45 0.48'});P.y-=20}
  if(D.mz.length){sec('Mensurations');D.mz.forEach(m=>{const d=Math.round((m.b-m.a)*10)/10;row(m.lab,fmtN(m.b)+' '+m.u,m.n>1?(d>0?'+':d<0?'-':'')+fmtN(Math.abs(d))+' '+m.u+' sur la période':'Une seule mesure')})}
  return P.blob()}
function bilPdf(R){try{const b=bilPdfDoc(R);shareFile(b,'carnet-bilan-'+R.from+'.pdf')}catch(e){toast('Erreur : '+(e&&e.message||e))}}
/* ---- comparer deux périodes : séances, volume, temps, fréquence, régularité, records, muscles, performances, récupération ---- */
let cmpA=null,cmpB=null;
function cmpPreset(p){if(p==='4w'){const a={from:key(add(T,-27)),to:TK};return [a,{from:key(add(T,-55)),to:key(add(T,-28))}]}const A=bilRange(p==='w'?'w':'m',TK),B=bilShift(A,-1);return [{from:A.from,to:TK},{from:B.from,to:B.to}]} /* v9.3 : la période en cours s'arrête aujourd'hui, et le dit */
function cmpSheet(p){const P=cmpPreset(p||(bilK==='w'?'w':'m'));cmpA=P[0];cmpB=P[1];cmpDraw(1)}
const cmpD=(a,b,f)=>{const d=Math.round((a-b)*10)/10;return d===0?'=':(d>0?'+':'−')+(f?f(Math.abs(d)):fmtN(Math.abs(d)))};
function cmpDraw(keep){if(!keep){const v=id=>($(id)||{}).value||'';const af=v('cmpAf'),at=v('cmpAt'),bf=v('cmpBf'),bt=v('cmpBt');if(af&&at&&af<=at)cmpA={from:af,to:at};if(bf&&bt&&bf<=bt)cmpB={from:bf,to:bt}}
  const A=bilData(cmpA.from,cmpA.to),B=bilData(cmpB.from,cmpB.to),sem=R=>Math.max(1,bilDays(R.from,R.to<TK?R.to:TK)/7),wa=sem(cmpA),wb=sem(cmpB); /* v9.3 : jours passés seulement ; le 5 du mois, « séances par semaine » était divisé par le mois entier */
  const rows=[['Séances',A.n,B.n],['Jours actifs',A.days,B.days],['Séances par semaine',Math.round(A.n/wa*10)/10,Math.round(B.n/wb*10)/10],['Temps total',A.dur,B.dur,fmtDur],['Volume',A.vol,B.vol,fmtKg],['Records battus',A.recs.length,B.recs.length],['Jours de repos notés',A.rest,B.rest]];
  if(A.rc.n||B.rc.n)[['Énergie (1 à 5)','en'],['Fatigue (1 à 5)','fa'],['Sommeil (1 à 5)','sq']].forEach(z=>{if(A.rc[z[1]]!==null||B.rc[z[1]]!==null)rows.push([z[0],A.rc[z[1]],B.rc[z[1]]])});
  const tr=r=>{const f=r[3],va=r[1],vb=r[2],has=va!==null&&va!==undefined&&vb!==null&&vb!==undefined;return '<tr><th>'+esc(r[0])+'</th><td>'+(va===null||va===undefined?'–':esc(f?f(va):fmtN(va)))+'</td><td>'+(vb===null||vb===undefined?'–':esc(f?f(vb):fmtN(vb)))+'</td><td class="d">'+(has?esc(cmpD(va,vb,f)):'–')+'</td></tr>'};
  const G=ANG.filter(g=>(A.mus[g]&&A.mus[g].v)||(B.mus[g]&&B.mus[g].v)),mx=Math.max(1,...G.map(g=>Math.max(A.mus[g].v,B.mus[g].v)));
  const common=A.prog.map(p=>({p,q:B.prog.find(q=>q.x===p.x&&q.m===p.m)})).filter(c=>c.q);
  const jr=d=>parse(d).toLocaleDateString(LOC(),{day:'numeric',month:'short'}).replace(/ /g,'\u00a0'),lab=r=>jr(r.from)+' – '+jr(r.to); /* la ligne ne se coupe qu'entre les deux dates */
  openSheet('<h3>Comparer deux périodes</h3><div class="pl7pls cmp8p">'+[['m','Ce mois et le mois d\'avant'],['4w','4 semaines et les 4 d\'avant'],['w','Cette semaine et celle d\'avant']].map(z=>{const q=cmpPreset(z[0]),on=[cmpA,cmpB].every((r,i)=>r.from===q[i].from&&r.to===q[i].to);return '<button type="button" class="chip sm'+(on?' on':'')+'" data-cmpp="'+z[0]+'" aria-pressed="'+on+'">'+esc(z[1])+'</button>'}).join('')+'</div>'
    +'<details class="sk8x"><summary><span>Choisir les dates</span></summary><div class="cmp8f"><b>A</b><input type="date" id="cmpAf" aria-label="Période A, début" value="'+cmpA.from+'" max="'+TK+'"><input type="date" id="cmpAt" aria-label="Période A, fin" value="'+cmpA.to+'"><b>B</b><input type="date" id="cmpBf" aria-label="Période B, début" value="'+cmpB.from+'" max="'+TK+'"><input type="date" id="cmpBt" aria-label="Période B, fin" value="'+cmpB.to+'"></div><button type="button" class="btn sm" data-cmpgo="1">Comparer</button></details>'
    +'<table class="cmp8t"><thead><tr><th></th><th>A<small>'+esc(lab(cmpA))+'</small></th><th>B<small>'+esc(lab(cmpB))+'</small></th><th>Écart</th></tr></thead><tbody>'+rows.map(tr).join('')+'</tbody></table>'
    +(G.length?'<h5 class="h5">Groupes musculaires</h5><ul class="cmp8m">'+G.map(g=>'<li><span>'+esc(g)+'</span><i class="a"><em style="width:'+(A.mus[g].v/mx*100).toFixed(0)+'%"></em></i><i class="b"><em style="width:'+(B.mus[g].v/mx*100).toFixed(0)+'%"></em></i><b>'+fmtN(A.mus[g].v)+' / '+fmtN(B.mus[g].v)+'</b></li>').join('')+'</ul><p class="note"><span class="cmp8k a"></span> A <span class="cmp8k b"></span> B · séries pondérées</p>':'')
    +(common.length?'<h5 class="h5">Performances (meilleur de chaque période)</h5>'+bilUl(common,10,c=>'<li><span>'+esc(c.p.x)+'</span><b>'+esc(pfDelta(c.p.m,c.p.x,c.q.b,c.p.b).t)+'</b><small>A <span>'+esc(pfTxt(c.p.m,c.p.x,c.p.b))+'</span> · B <span>'+esc(pfTxt(c.p.m,c.p.x,c.q.b))+'</span></small></li>'):'')
    +'<p class="note">Comparaison de tes données notées, sans interprétation.</p><div class="acts"><button type="button" class="btn ghost" data-bilopen="'+bilK+'">Retour au bilan</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-cmpp]');if(!b)return;const P=cmpPreset(b.dataset.cmpp);cmpA=P[0];cmpB=P[1];cmpDraw(1)});
