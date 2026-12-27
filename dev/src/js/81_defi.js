/* ===================== v8.3 : défis personnalisés (Progrès > Records) =====================
   S.chals (EXTRA) : [{id, n, d, k, x, tgt, cur, d0, d1, st:'on'|'pause'|'done'|'stop', dn, u}]
   k : 'tot' total de rép. en une séance · 'max' rép. en une série · 'kg' lest ou charge · 'sec' tenue · 'ses' séances · 'man' noté à la main.
   La valeur actuelle vient des séances notées entre le début et la fin (rien d'inventé) ; « man » = valeur saisie. */
if(!EXTRA.includes('chals'))EXTRA.push('chals');
const CHKD=[['tot','Total de rép. par séance','rép.'],['max','Répétitions en une série','rép.'],['kg','Charge ou lest','kg'],['sec','Tenue (secondes)','s'],['ses','Nombre de séances','séances'],['man','Valeur notée à la main','']];
const CHSUG=[{n:'100 tractions en une séance',k:'tot',x:'Tractions',tgt:100},{n:'20 kg de lest aux dips',k:'kg',x:'Dips',tgt:20},{n:'L-sit 60 s',k:'sec',x:'L-sit',tgt:60},{n:'50 pompes d\'affilée',k:'max',x:'Pompes',tgt:50},{n:'12 séances ce mois-ci',k:'ses',tgt:12,m:1}];
function CH(){S.chals=Array.isArray(S.chals)?S.chals:[];return S.chals}
const chU=c=>c.k==='man'?(c.un||''):((CHKD.find(z=>z[0]===c.k)||[])[2]||'');
function chSets(p){const L=typeof plSets==='function'?plSets(p):[];return L.length?L:(p?[{r:+p.r||0,kg:+p.kg||0,sec:+p.sec||0}]:[])}
function chCur(c){if(c.k==='man')return +c.cur||0;const end=c.d1&&c.d1<TK?c.d1:TK,L=S.sessions.filter(s=>s.date>=(c.d0||'0000')&&s.date<=end);
  if(c.k==='ses')return L.length;let best=0;L.forEach(s=>{const p=s.perf&&s.perf[c.x];if(!p||(c.k==='max'&&noMax(p)))return; /* v9.2.1 : « en une série » ne compte pas un EMOM ni une pyramide */const z=chSets(p);
    const v=c.k==='tot'?(Array.isArray(p.sets)&&p.sets.length?p.sets.reduce((a,q)=>a+(+q.r||0),0):(+p.s||1)*(+p.r||0)):c.k==='max'?Math.max(0,...z.map(q=>+q.r||0)):c.k==='kg'?Math.max(0,...z.filter(q=>(+q.r||0)>0||(+q.sec||0)>0).map(q=>+q.kg||0)):Math.max(0,...z.map(q=>+q.sec||0));if(v>best)best=v});return best}
/* v9.3 : défis réussis que les séances confirment. À prendre avant de corriger une séance, à donner ensuite à chSync : un défi se rouvre si la correction le fait passer sous sa cible, jamais tout seul (vieux défi, autre façon de compter) */
function chWon(){return arr(S.chals).filter(c=>c.st==='done'&&c.k!=='man'&&chCur(c)>=c.tgt).map(c=>c.id)}
/* réussis : détectés après chaque séance notée (message sobre) */
function chSync(msg,was){let won=null,ch=0;arr(S.chals).forEach(c=>{if(was&&was.includes(c.id)&&chCur(c)<c.tgt){c.st='on';c.u=Date.now();ch=1}if(c.st!=='on')return;if(c.d1&&c.d1<TK){const v=chCur(c);if(v>=c.tgt){c.st='done';c.dn=c.d1}else c.st='stop';c.u=Date.now();ch=1;return}if(chCur(c)>=c.tgt){c.st='done';c.dn=TK;c.u=Date.now();won=c;ch=1}});if(ch)save();if(won&&msg)setTimeout(()=>toast('Défi réussi : '+won.n),700);return won}
function chCard(c){const v=chCur(c),p=Math.min(1,c.tgt?v/c.tgt:0),u=chU(c),left=c.d1?jEntre(TK,c.d1):null;
  return '<div class="ch8c st-'+c.st+'"><div class="ch8h"><div><b class="notr">'+esc(c.n)+'</b>'+(c.d?'<small class="notr">'+esc(c.d)+'</small>':'')+'</div>'
    +(c.st==='pause'?'<span class="pl7chip">En pause</span>':c.st==='done'?'<span class="pl7chip st-done">Réussi</span>':'')+'<button type="button" class="ib sm2" data-chmore="'+c.id+'" aria-label="Autres actions">'+DOTS+'</button></div>'
    +'<span class="ch8bar"><i style="width:'+(p*100).toFixed(1)+'%"></i></span>'
    +'<p class="ch8m"><b>'+fmtN(v)+'</b><span> / '+fmtN(c.tgt)+' '+esc(u)+'</span>'+(c.x&&c.k!=='ses'&&c.k!=='man'?'<span> · </span><span>'+esc(c.x)+'</span>':'')+'</p>'
    +'<p class="ch8d">'+esc(c.st==='done'?'Réussi le '+dLong(c.dn||TK):c.d1?(left>0?'Encore '+left+' jour'+(left>1?'s':''):left===0?'Dernier jour':'Terminé le '+dLong(c.d1)):'Depuis le '+dLong(c.d0||TK))+'</p>'
    +(c.k==='man'&&c.st==='on'?'<div class="ch8man"><input type="text" inputmode="decimal" autocomplete="off" min="0" value="'+(c.cur||'')+'" data-chcur="'+c.id+'" aria-label="Valeur actuelle"><button type="button" class="btn sm" data-chset="'+c.id+'">Mettre à jour</button></div>':'')+'</div>'}
function chPanel(){const box=$('ch8');if(!box)return;chSync();const L=CH(),on=L.filter(c=>c.st==='on'||c.st==='pause'),past=L.filter(c=>c.st==='done'||c.st==='stop');
  box.innerHTML='<h2 class="t">Mes défis</h2>'+(on.length?on.map(chCard).join(''):'<p class="note">Fixe-toi un défi chiffré : 100 tractions en une séance, 20 kg de lest aux dips, 12 séances ce mois-ci… Il avance tout seul avec tes séances.</p>')
    +'<button type="button" class="btn ghost sm" data-chnew="1">+ Nouveau défi</button>'
    +(past.length?'<details class="sk8x"><summary><span>Défis passés</span><small>'+past.length+'</small></summary>'+past.map(chCard).join('')+'</details>':'')}
let chEd=null;
function chEdit(id,sug){const c=id?CH().find(x=>x.id===id):null,o=c?Object.assign({},c):Object.assign({k:'tot',x:'',tgt:'',d0:TK,d1:'',n:'',d:''},sug||{});
  if(sug&&sug.m){const d=parse(TK);o.d0=key(new Date(d.getFullYear(),d.getMonth(),1));o.d1=key(new Date(d.getFullYear(),d.getMonth()+1,0))}chEd={id:id||''};
  openSheet('<h3>'+(c?'Modifier le défi':'Nouveau défi')+'</h3>'+(c?'':'<div class="pl7pls ch8s">'+CHSUG.map((z,i)=>'<button type="button" class="chip sm" data-chsug="'+i+'">'+esc(z.n)+'</button>').join('')+'</div>')
    +'<label class="pl7f"><small>Nom</small><input class="pl7in" id="chN" maxlength="60" value="'+esc(o.n||'')+'" placeholder="Ex. 100 tractions en une séance"></label>'
    +'<label class="pl7f"><small>Description (facultatif)</small><input class="pl7in" id="chD" maxlength="160" value="'+esc(o.d||'')+'" placeholder="Pourquoi, comment…"></label>'
    +'<label class="pl7f"><small>Ce qui compte</small><select id="chK">'+CHKD.map(z=>'<option value="'+z[0]+'"'+(o.k===z[0]?' selected':'')+'>'+esc(z[1])+'</option>').join('')+'</select></label>'
    +'<label class="pl7f" id="chXw"><small>Exercice</small><input class="pl7in" id="chX" list="ch8exl" maxlength="80" value="'+esc(trS(o.x||''))+'" placeholder="Tractions"></label>'
    +'<div class="pl7f2"><label class="pl7f"><small>Objectif</small><input class="pl7in" id="chT" type="text" inputmode="decimal" autocomplete="off" min="1" value="'+(o.tgt||'')+'" placeholder="100"></label><label class="pl7f" id="chUw"><small>Unité</small><input class="pl7in" id="chU" maxlength="12" value="'+esc(o.un||'')+'" placeholder="km, min…"></label></div>'
    +'<div class="pl7f2"><label class="pl7f"><small>Début</small><input type="date" class="pl7in" id="chD0" value="'+esc(o.d0||TK)+'"></label><label class="pl7f"><small>Fin (facultatif)</small><input type="date" class="pl7in" id="chD1" value="'+esc(o.d1||'')+'"></label></div>'
    +'<datalist id="ch8exl">'+exOpts(allEx())+'</datalist>'
    +'<p class="err" id="chErr" role="alert"></p><div class="acts"><button type="button" class="btn ghost" data-cha="cancel">Annuler</button><button type="button" class="btn" data-cha="save">Enregistrer</button></div>');chKind()}
function chKind(){const k=($('chK')||{}).value;if($('chXw'))$('chXw').hidden=k==='ses'||k==='man';if($('chUw'))$('chUw').hidden=k!=='man'}
document.addEventListener('change',e=>{if(e.target.id==='chK')chKind()});
function chSave(){const n=$('chN').value.trim(),k=$('chK').value,xs=$('chX').value.trim(),tgt=+String($('chT').value).replace(',','.'),d0=$('chD0').value||TK,d1=$('chD1').value||'',err=$('chErr');
  if(!n){err.textContent='Donne un nom au défi.';$('chN').focus();return}if(k!=='ses'&&k!=='man'&&!xs){err.textContent='Choisis un exercice.';$('chX').focus();return}if(!(tgt>0)){err.textContent='Indique un objectif chiffré.';$('chT').focus();return}if(d1&&d1<d0){err.textContent='La fin doit être après le début.';return}
  const L=CH(),c=chEd&&chEd.id?L.find(z=>z.id===chEd.id):null,x=k==='ses'||k==='man'?'':addExercise(exOf(xs,c&&c.x)),o={n:n.slice(0,60),d:$('chD').value.trim().slice(0,160),k,x,tgt,d0,d1,u:Date.now()};if(k==='man')o.un=$('chU').value.trim().slice(0,12);
  if(c){Object.assign(c,o);if(c.st==='done'&&chCur(c)<c.tgt){c.st='on';delete c.dn}}else{o.id='c'+Date.now().toString(36);o.st='on';if(k==='man')o.cur=0;L.push(o)} /* v9.3 : le nom de la liste, pas le texte tapé : un défi « tractions » restait à 0 */
  chEd=null;save();closeSheet();chSync(1);chPanel();toast(c?'Défi modifié':'Défi créé')}
function chMore(id){const c=CH().find(z=>z.id===id);if(!c)return;openSheet('<h3 class="notr">'+esc(c.n)+'</h3><div class="pl7opts">'
  +(c.st==='on'?'<button type="button" class="pl7opt" data-cha="pause:'+id+'"><b>Mettre en pause</b><small>Il ne bouge plus jusqu\'à la reprise</small></button>':c.st==='pause'?'<button type="button" class="pl7opt" data-cha="resume:'+id+'"><b>Reprendre</b></button>':'<button type="button" class="pl7opt" data-cha="resume:'+id+'"><b>Relancer</b><small>Le remettre en cours</small></button>')
  +'<button type="button" class="pl7opt" data-cha="edit:'+id+'"><b>Modifier</b></button>'
  +(c.st==='on'||c.st==='pause'?'<button type="button" class="pl7opt" data-cha="end:'+id+'"><b>Terminer</b><small>Rangé dans les défis passés</small></button>':'')
  +'<button type="button" class="pl7opt" data-cha="del:'+id+'"><b>Supprimer</b></button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-chnew],[data-chmore],[data-cha],[data-chsug],[data-chset]');if(!b)return;const d=b.dataset;
  if(d.chnew!==undefined){chEdit();return}if(d.chmore){chMore(d.chmore);return}
  if(d.chsug!==undefined){const z=CHSUG[+d.chsug];chEdit('',Object.assign({},z,{n:trS(z.n)}));return}
  if(d.chset){const c=CH().find(z=>z.id===d.chset),i=document.querySelector('[data-chcur="'+d.chset+'"]');if(!c||!i)return;c.cur=Math.max(0,+String(i.value).replace(',','.')||0);c.u=Date.now();save();chSync(1);chPanel();return}
  const [a,id]=String(d.cha||'').split(':'),L=CH(),c=id?L.find(z=>z.id===id):null;
  if(a==='cancel'){chEd=null;closeSheet();return}if(a==='save'){chSave();return}
  if(a==='edit'){chEdit(id);return}
  if(!c)return;const bk=JSON.stringify(c);const undo=()=>{const i=L.findIndex(z=>z.id===c.id),o=JSON.parse(bk);if(i>=0)L[i]=o;else L.push(o);save();chPanel()};
  if(a==='pause'){c.st='pause';c.u=Date.now();save();closeSheet();chPanel();snack('Défi en pause','Annuler',undo);return}
  if(a==='resume'){c.st='on';delete c.dn;if(c.d1&&c.d1<TK)c.d1='';c.u=Date.now();save();closeSheet();chSync(1);chPanel();return}
  if(a==='end'){c.st=chCur(c)>=c.tgt?'done':'stop';if(c.st==='done')c.dn=TK;c.u=Date.now();save();closeSheet();chPanel();snack('Défi terminé','Annuler',undo);return}
  if(a==='del'){const i=L.indexOf(c),won=c.st==='done';L.splice(i,1);if(won)S.cnt.def=(+S.cnt.def||0)+1; /* v9.4 : le badge d'un défi réussi reste */save();closeSheet();chPanel();snack('Défi supprimé','Annuler',()=>{if(won)S.cnt.def=Math.max(0,(+S.cnt.def||0)-1);L.splice(Math.min(i,L.length),0,JSON.parse(bk));save();chPanel()});return}});
