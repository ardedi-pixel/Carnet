/* ===================== v8.4 : déséquilibres (observations) =====================
   Observations seulement descriptives, jamais de diagnostic : muscles opposés, groupes peu travaillés, fréquence,
   gauche / droite (mensurations, exercices notés « gauche » / « droite »). Assez de données exigées. */
const OBSP=[['Pectoraux','Dos','poussée (pectoraux)','tirage (dos)'],['Biceps','Triceps','biceps','triceps'],['Quadriceps','Ischio-jambiers','quadriceps','ischio-jambiers'],['Abdos','Lombaires','abdos','lombaires']];
function obsList(days){const R=anVol(days),L=fS().filter(s=>s.date>=key(add(T,-days+1))),O=[];if(L.length<6||new Set(L.map(s=>wkOf(s.date))).size<3)return null;
  OBSP.forEach(p=>{const a=R[p[0]].v,b=R[p[1]].v;if(a+b<6)return;const r=a&&b?a/b:0;
    if(!b&&a>=6)O.push('Aucune série pour '+p[3]+', '+fmtN(a)+' pour '+p[2]+'.');else if(!a&&b>=6)O.push('Aucune série pour '+p[2]+', '+fmtN(b)+' pour '+p[3]+'.');
    else if(r>=1.6)O.push(fmtN(Math.round(r*10)/10)+' fois plus de séries de '+p[2]+' que de '+p[3]+'.');else if(r<=1/1.6)O.push(fmtN(Math.round(10/r)/10)+' fois plus de séries de '+p[3]+' que de '+p[2]+'.')});
  const mx=Math.max(...ANG.map(g=>R[g].v)),low=ANG.filter(g=>R[g].v<mx*.15);if(mx>0&&low.length&&low.length<ANG.length)O.push('Peu ou pas travaillés : '+low.map(g=>trS(g)).join(', ')+'.');
  const wk=days/7,fr=ANG.map(g=>[g,R[g].d/wk]).filter(z=>z[1]>0),hi=fr.filter(z=>z[1]>=3).map(z=>z[0]),lo=fr.filter(z=>z[1]<1).map(z=>z[0]);
  if(hi.length&&lo.length)O.push('Fréquence : '+hi.map(g=>trS(g)).join(', ')+' 3 jours par semaine ou plus ; '+lo.map(g=>trS(g)).join(', ')+' moins d\'un jour par semaine.');
  const g=arr(obj(S.meas).brasG).slice().sort((a,b)=>a.d<b.d?1:-1)[0],dd=arr(obj(S.meas).brasD).slice().sort((a,b)=>a.d<b.d?1:-1)[0];
  if(g&&dd){const df=Math.round(Math.abs(g.v-dd.v)*10)/10;if(df>=1)O.push('Tour de bras : '+fmtN(df)+' cm d\'écart entre gauche et droite (dernières mesures).')}
  /* exercices notés par côté : « … gauche » / « … droite » (ou « (G) » / « (D) ») */
  const side=x=>{const n=norm(x);const m=n.match(/^(.*?)[\s(-]*(gauche|droite|\(g\)|\(d\)| g| d)\)?$/);return m?{b:m[1].trim(),s:/g/.test(m[2])&&!/droite/.test(m[2])?'G':'D'}:null};
  const by={};allEx().forEach(x=>{const z=side(x);if(z){by[z.b]=by[z.b]||{};by[z.b][z.s]=x}});
  Object.values(by).forEach(o=>{if(!o.G||!o.D)return;const bG=Math.max(0,...L.map(s=>bilBest(s,o.G)).filter(Boolean).map(v=>v.v)),bD=Math.max(0,...L.map(s=>bilBest(s,o.D)).filter(Boolean).map(v=>v.v));if(bG&&bD&&Math.abs(bG-bD)/Math.max(bG,bD)>=.15)O.push(o.G+' : '+fmtN(bG)+' ; '+o.D+' : '+fmtN(bD)+' (meilleurs de la période).')});
  return O}
function obsHtml(days){const O=obsList(days);if(O===null)return '<div class="an7obs"><b>Équilibre</b><small>Pas assez de données pour des observations (au moins 6 séances sur 3 semaines).</small></div>';
  if(!O.length)return '<div class="an7obs"><b>Équilibre</b><small>Rien de marquant sur la période.</small></div>';
  return '<div class="an7obs"><b>Équilibre : ce que montrent tes séances</b>'+O.map(o=>'<small>'+esc(o)+'</small>').join('')+'<p>Des observations sur tes données, pas un diagnostic.</p></div>'}
