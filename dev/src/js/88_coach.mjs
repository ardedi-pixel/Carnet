/* ===================== v8.8 (audit, phase 4) : rapport pour un coach =====================
   Un PDF créé sur ce téléphone, limité à ce que la personne choisit (période et contenu). Rien n'est envoyé :
   c'est elle qui décide à qui le transmettre (partage du téléphone). Données notées seulement, rien d'inventé. */
import { S, $, esc, openSheet, toast, trS, fmtN, fmtDur, fmtKg, unitL, dLong, key, add, T, TK, plN, perfTxt, bilData, bilLab, pdfDoc, pdfCol, curAcc, shareFile } from './app'
const CP={'28':['4 semaines',28],'91':['3 mois',91],'182':['6 mois',182],'365':['1 an',365]};
let cO={p:'28',ses:true,mz:false,rc:false,no:false};
const opt=(k,t,sub)=>'<button type="button" class="tglrow" data-coachk="'+k+'" aria-pressed="'+!!cO[k]+'"><span><b>'+esc(t)+'</b>'+esc(sub)+'</span><i></i></button>';
function coachSheet(){openSheet('<h3>Rapport pour un coach</h3><p class="findsub">Un PDF créé sur ce téléphone, avec seulement ce que tu choisis. C\'est toi qui décides à qui l\'envoyer.</p>'
  +'<h5 class="h5">Période</h5><div class="chips" role="group" aria-label="Période">'+Object.keys(CP).map(k=>'<button type="button" class="chip" data-coachp="'+k+'" aria-pressed="'+(cO.p===k)+'">'+esc(CP[k][0])+'</button>').join('')+'</div>'
  +'<h5 class="h5">Contenu</h5><p class="note">Toujours : résumé, régularité, exercices, performances et records de la période.</p>'
  +opt('ses','Séances détaillées','Date, lieu, exercices, séries et charges')+opt('mz','Mensurations','Poids et tours, première et dernière mesure')+opt('rc','Récupération','Moyennes du journal (sommeil, énergie, fatigue)')+opt('no','Notes des séances','Ce que tu as écrit dans tes séances')
  +'<div class="acts"><button type="button" class="btn" data-coachgo="1">Créer le PDF</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-coachp],[data-coachk],[data-coachgo],[data-coach]');if(!b)return;const d=b.dataset;
  if(d.coach!==undefined){coachSheet();return}if(d.coachp){cO.p=d.coachp;coachSheet();return}if(d.coachk){cO[d.coachk]=!cO[d.coachk];coachSheet();return}
  if(d.coachgo!==undefined){try{const R=coachRange();shareFile(coachPdf(R,cO),'carnet-rapport-'+R.from+'.pdf')}catch(er){toast('Erreur : '+(er&&er.message||er))}}});
export function coachRange(){return {k:'c',from:key(add(T,-CP[cO.p][1]+1)),to:TK}}
/* le PDF : même petit moteur que les bilans (81_bilan.js) */
export function coachPdf(R,o){const D=bilData(R.from,R.to),P=pdfDoc(),A=pdfCol(typeof curAcc==='function'?curAcc():'#e4ff1a'),M=P.M,W=P.W,CW=W-2*M;
  P.r(0,P.H-118,W,118,'0.07 0.07 0.08');P.r(0,P.H-122,W,4,A);P.t(M,P.H-58,'Rapport d\'entraînement',24,{b:1,c:'1 1 1'});P.t(M,P.H-84,bilLab(R),13,{c:'0.82 0.82 0.85'});if(S.name)P.tr(W-M,P.H-58,S.name,12,{b:1,c:A});
  P.y=P.H-150;
  const sec=t=>{P.need(46);P.t(M,P.y-14,t,13,{b:1});P.l(M,P.y-21,M+CW,P.y-21,'0.85 0.85 0.87');P.y-=34};
  const row=(a,b,c)=>{const lines=P.wrap(a,10.5,CW*.58);P.need(16*lines.length+(c?12:0));lines.forEach((l,i)=>P.t(M,P.y-12-i*14,l,10.5));if(b)P.tr(M+CW,P.y-12,b,10.5,{b:1});P.y-=14*lines.length+2;if(c){P.wrap(c,8.5,CW).forEach(l=>{P.t(M,P.y-10,l,8.5,{c:'0.45 0.45 0.48'});P.y-=12});P.y-=1}P.y-=4};
  sec('Résumé');row('Séances',String(D.n));row('Jours actifs',String(D.days));if(D.dur)row('Temps total',fmtDur(D.dur));if(D.vol)row('Volume',fmtKg(D.vol));if(D.rest)row('Jours de repos notés',String(D.rest));
  if(!D.n){row('Aucune séance notée sur cette période.');return P.blob()}
  if(D.ex.length){sec('Exercices');D.ex.slice(0,15).forEach(e=>row(e[0],e[1]+' fois'))}
  if(D.prog.length){sec('Performances');D.prog.slice(0,18).forEach(p=>row(p.x,fmtN(p.b.v)+' '+p.b.u,p.st==='up'?'Progrès (avant : '+fmtN(p.p.v)+' '+p.p.u+')':p.st==='down'?'En baisse (avant : '+fmtN(p.p.v)+' '+p.p.u+')':p.st==='same'?'Stable':'Première mesure de la période'))}
  if(D.recs.length){sec('Records battus');D.recs.forEach(r=>row(r.x,fmtN(r.v)+' '+unitL(r.u),dLong(r.d)))}
  if(o.mz&&D.mz.length){sec('Mensurations');D.mz.forEach(m=>row(m.lab,fmtN(m.b)+' '+m.u,m.n>1?'Première mesure de la période : '+fmtN(m.a)+' '+m.u:'Une seule mesure'))}
  if(o.rc&&D.rc.n){sec('Récupération');if(D.rc.sq!==null)row('Qualité du sommeil',fmtN(D.rc.sq)+' / 5');if(D.rc.sh!==null)row('Durée du sommeil',fmtN(D.rc.sh)+' h');if(D.rc.en!==null)row('Énergie',fmtN(D.rc.en)+' / 5');if(D.rc.fa!==null)row('Fatigue',fmtN(D.rc.fa)+' / 5')}
  if(o.ses){sec('Séances');S.sessions.filter(s=>s.date>=R.from&&s.date<=R.to).sort((a,b)=>a.date<b.date?-1:1).forEach(s=>{
    const ex=s.ex.map(x=>x+String(perfTxt(s,x)||'').replace(/<[^>]+>/g,'')).join(' ; ');row(dLong(s.date)+' · '+(plN[s.place]||s.place),s.dur?fmtDur(s.dur):'',ex+(o.no&&s.note?' · '+s.note:''))})}
  else if(o.no){const L=S.sessions.filter(s=>s.date>=R.from&&s.date<=R.to&&s.note);if(L.length){sec('Notes des séances');L.forEach(s=>row(dLong(s.date),'',s.note))}}
  return P.blob()}
