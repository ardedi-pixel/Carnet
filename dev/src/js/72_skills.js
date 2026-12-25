/* ===================== v8.1 : Skills, ton sportif et pédagogique (plus d'XP, de niveaux, de médailles ni de carte de jeu) =====================
   Données : S.skills[k] = {indice d'étape: date de validation} (inchangé). SKILLS (app.js) = nom et étapes ; SKD = description,
   prérequis (texte, ou [skill, étape] dont le statut est lu dans l'autre skill), points techniques, exercices utiles.
   Valider une étape valide aussi les précédentes ; annuler une étape annule aussi les suivantes ; « Annuler » dans le message. */
const SKD={
 traction:{d:'Monter le menton au-dessus de la barre depuis la suspension bras tendus, sans élan. C\'est la base de tous les mouvements de tirage au poids du corps.',
  pre:['Tenir 30 s en suspension à la barre','Gainage ventral 30 s'],
  tk:['Abaisser les omoplates avant de tirer','Monter sans élan ni battement de jambes','Descendre en contrôle jusqu\'aux bras tendus','Garder le corps gainé et aligné'],
  ex:['Dead hang','Traction australienne','Traction négative de 5 s','Chin-ups','Rowing haltère']},
 dips:{d:'Descendre entre deux barres parallèles jusqu\'à environ 90° aux coudes, puis remonter bras tendus. Travaille les pectoraux, les triceps et l\'avant des épaules.',
  pre:['Tenir 30 s en appui bras tendus aux barres','10 pompes'],
  tk:['Épaules basses, loin des oreilles','Descendre en contrôle jusqu\'à 90° environ','Buste légèrement penché vers l\'avant','Bras tendus et verrouillés en haut'],
  ex:['Pompes','Dips sur banc','Dips négatifs','Pompes surélevées','Bench press']},
 muscleup:{d:'Passer de la suspension sous la barre à l\'appui au-dessus, en un seul mouvement : une traction explosive, une transition rapide, puis un dips.',
  pre:[['traction',5],['dips',3]],
  tk:['Traction explosive jusqu\'à la poitrine','Tirer la barre vers les hanches, pas vers le menton','Passer la poitrine au-dessus de la barre rapidement','Finir par un dips complet, bras tendus'],
  ex:['Tractions','Dips','Traction poitrine à la barre','Traction explosive (hanches à la barre)','Muscle-up négatif']},
 lsit:{d:'En appui sur les mains, bras tendus, jambes tendues à l\'horizontale devant soi. Demande du gainage, de la force pour lever les jambes et de la souplesse à l\'arrière des cuisses.',
  pre:['Tenir 30 s en appui bras tendus','Toucher ses orteils jambes tendues'],
  tk:['Épaules basses, bras verrouillés','Bassin basculé vers l\'arrière, dos légèrement arrondi','Jambes et pointes de pied tendues','Monter les jambes avec les abdominaux, sans élan'],
  ex:['Montées de jambes','Hollow body','Dips']},
 poirier:{d:'Tenir l\'équilibre à l\'envers sur les mains, le corps aligné des poignets aux pieds. Demande de la force dans les épaules, du gainage et de l\'équilibre.',
  pre:['10 pompes','Gainage ventral 60 s','Poignets échauffés avant chaque séance'],
  tk:['Bras tendus, épaules poussées vers le haut','Côtes rentrées, fessiers serrés : le corps en ligne','Garder l\'équilibre avec les doigts','Savoir sortir sans risque : pas de côté ou roulade'],
  ex:['Pompes piquées (pike)','Poirier ventre au mur 30 s','Pompes surélevées','Halo']},
 frontlever:{d:'Suspendu à la barre, bras tendus, le corps à l\'horizontale, face vers le haut. Demande beaucoup de force dans le dos et du gainage.',
  pre:[['traction',4],'Relever les jambes tendues en suspension, 10 fois'],
  tk:['Bras tendus, omoplates abaissées','Bassin basculé vers l\'arrière, corps gainé','Allonger le corps pas à pas : groupé, une jambe, jambes écartées, complet'],
  ex:['Tractions','Montées de jambes','Rowing à la barre','Front lever groupé 10 s']},
 backlever:{d:'Suspendu à la barre, bras tendus, le corps à l\'horizontale, face vers le sol, les mains derrière soi. Demande de la force dans les épaules et le dos, et de la souplesse des épaules.',
  pre:[['traction',3],'Épaules souples vers l\'arrière, sans douleur'],
  tk:['Bras tendus et verrouillés','Corps aligné, fessiers serrés','Progresser lentement : les épaules et les bras doivent s\'habituer à la position'],
  ex:['Skin the cat','Dead hang','Tractions','Back lever groupé 10 s']},
 planche:{d:'En appui sur les mains, bras tendus, le corps à l\'horizontale au-dessus du sol, sans appui des pieds. Demande beaucoup de force dans l\'avant des épaules et du gainage.',
  pre:[['dips',3],'20 pompes'],
  tk:['Épaules en avant des mains','Omoplates écartées, haut du dos légèrement arrondi','Bras tendus et verrouillés','Bassin basculé vers l\'arrière, corps gainé'],
  ex:['Pompes','Planche lean 30 s','Pompes piquées (pike)','Dips']},
 drapeau:{d:'Agrippé à une barre verticale, le corps tenu à l\'horizontale sur le côté. Demande de la force dans le gainage latéral, les épaules et le dos.',
  pre:[['traction',4],['poirier',0]],
  tk:['Bras du haut qui tire, bras du bas qui pousse','Bras tendus','Corps gainé sur le côté, bassin aligné'],
  ex:['Gainage latéral 60 s','Tractions','Pompes piquées (pike)']},
 pistol:{d:'Squat complet sur une jambe, l\'autre tendue devant soi. Demande de la force dans les jambes, de l\'équilibre et de la souplesse des chevilles.',
  pre:['20 squats complets','Genou au-dessus des orteils, talon au sol (souplesse de cheville)'],
  tk:['Talon au sol pendant tout le mouvement','Genou dans l\'axe du pied','Descendre en contrôle','Jambe libre tendue devant soi'],
  ex:['Squat','Fentes','Squat sur une jambe vers une box','Pistol avec appui']}};
let skSel='';
const skN=k=>{const sk=SKILLS.find(s=>s.k===k);return sk?Object.keys(skDone(k)).filter(i=>+i<sk.st.length).length:0};
function skCur(){if(skSel&&SKILLS.some(s=>s.k===skSel))return skSel;let best='',bp=-1;
  SKILLS.forEach(sk=>{const n=skN(sk.k),t=sk.st.length;if(n<t&&n/t>bp){bp=n/t;best=sk.k}});return best||SKILLS[0].k}
/* barre d'étapes : un segment par étape */
const skBar=(n,t)=>'<span class="sk8bar" aria-hidden="true">'+Array.from({length:t},(_,i)=>'<i'+(i<n?' class="on"':'')+'></i>').join('')+'</span>';
function skTop(sel){const tot=SKILLS.reduce((a,s)=>a+s.st.length,0),dn=SKILLS.reduce((a,s)=>a+skN(s.k),0),full=SKILLS.filter(s=>skN(s.k)>=s.st.length).length;
  return '<div class="sk8top"><div><h2 class="t">Skills</h2><p class="note">'+esc(dn+' étape'+(dn>1?'s':'')+' validée'+(dn>1?'s':'')+' sur '+tot)+(full?'<span> · </span><span>'+esc(full+' skill'+(full>1?'s':'')+' complet'+(full>1?'s':''))+'</span>':'')+'</p></div></div>'
   +'<div class="sk8pick" role="tablist" aria-label="Skills">'+SKILLS.map(sk=>{const n=skN(sk.k),t=sk.st.length;return '<button type="button" class="sk8c'+(sk.k===sel?' on':'')+(n>=t?' full':'')+'" data-sksel="'+sk.k+'" role="tab" aria-selected="'+(sk.k===sel)+'"><b>'+esc(sk.n)+'</b><small>'+n+'/'+t+'</small></button>'}).join('')+'</div>'}
function skPre(p){if(typeof p==='string')return '<li class="sk8p"><span class="sk8pi" aria-hidden="true"></span><span>'+esc(p)+'</span></li>';
  const o=SKILLS.find(s=>s.k===p[0]);if(!o)return '';const ok=!!skDone(o.k)[p[1]];
  return '<li class="sk8p'+(ok?' ok':'')+'"><span class="sk8pi" aria-hidden="true">'+(ok?ico('check'):'')+'</span><span><b>'+esc(o.n)+'</b><span> · </span><span>'+esc(o.st[p[1]])+'</span></span><small>'+(ok?'Validé':'Pas encore validé')+'</small></li>'}
function skDetail(sk){const d=skDone(sk.k),t=sk.st.length,n=skN(sk.k),nx=sk.st.findIndex((s,i)=>!d[i]),D=SKD[sk.k]||{},tut=S.links.filter(l=>l.c==='skill'&&l.k===sk.k),pre=D.pre||[],preOk=pre.filter(p=>typeof p!=='string'&&skDone(p[0])[p[1]]).length,preL=pre.filter(p=>typeof p!=='string').length;
  const step=(s,i)=>{const dn=!!d[i],st=dn?'done':i===nx?'next':'todo';
    return '<li class="'+st+'"><button type="button" class="sk8b" data-sk="'+sk.k+':'+i+'" aria-pressed="'+dn+'" aria-label="'+esc(s)+'">'+(dn?ico('check'):'<span>'+(i+1)+'</span>')+'</button><div class="sk8st"><b>'+esc(s)+'</b><small>'+(dn?esc('Validée le '+dLong(d[i])):st==='next'?'Étape en cours':'À venir')+'</small></div>'
      +(st==='next'?'<button type="button" class="btn sm" data-sk="'+sk.k+':'+i+'">Valider</button>':'')+'</li>'};
  return '<section class="panel sk8d"><div class="sk8h"><div><h3>'+esc(sk.n)+'</h3><p class="sk8n">'+(n>=t?'<span>Toutes les étapes sont validées</span>':'<span>'+esc(n+' étape'+(n>1?'s':'')+' validée'+(n>1?'s':''))+'</span><span> · </span><span>'+esc((t-n)+' restante'+(t-n>1?'s':''))+'</span>')+'</p></div><b class="sk8f">'+n+'/'+t+'</b></div>'+skBar(n,t)
    +(D.d?'<p class="sk8desc">'+esc(D.d)+'</p>':'')
    +'<h5 class="h5">Étapes</h5><ol class="sk8s">'+sk.st.map(step).join('')+'</ol>'
    +(pre.length?'<details class="sk8x"'+(n?'':' open')+'><summary><span>Prérequis</span>'+(preL?'<small>'+preOk+'/'+preL+'</small>':'')+'</summary><ul class="sk8pl">'+pre.map(skPre).join('')+'</ul></details>':'')
    +(D.tk?'<details class="sk8x"><summary><span>Points techniques</span></summary><ul class="sk8tl">'+D.tk.map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul></details>':'')
    +(D.ex?'<details class="sk8x"><summary><span>Exercices utiles</span></summary><div class="sk8ex">'+D.ex.map(x=>typeof GUIDE==='object'&&GUIDE[x]?'<button type="button" class="chip sm" data-guide="'+esc(x)+'">'+esc(x)+'</button>':'<span class="chip sm sk8nx">'+esc(x)+'</span>').join('')+'</div></details>':'')
    +'<details class="sk8x"'+(tut.length?' open':'')+'><summary><span>Tutos vidéo</span>'+(tut.length?'<small>'+tut.length+'</small>':'')+'</summary><div class="sktu">'+tut.map(l=>linkHtml(l,1)).join('')+'<button type="button" class="chip addx sm" data-lknew="skill:'+sk.k+'">+ Tuto vidéo</button></div></details>'
    +'<p class="note">Touche une étape pour la valider (les précédentes aussi). Touche une étape validée pour l\'annuler.</p></section>'}
function renderSkills(){const k=skCur(),sk=SKILLS.find(s=>s.k===k)||SKILLS[0];skSel=sk.k;
  $('skLv').innerHTML=skTop(sk.k);$('skList').innerHTML=skDetail(sk);
  rowSel(document.querySelector('.sk8pick'))}
/* valider / annuler une étape (message court avec « Annuler ») */
function skTap(v){const [k,ii]=v.split(':'),i=+ii,sk=SKILLS.find(x=>x.k===k);if(!sk||!(i>=0&&i<sk.st.length))return;if(!once9('sk'+v,350))return; /* v9.3 : double toucher : l'étape était validée puis aussitôt annulée */
  const d=Object.assign({},skDone(k)),bk=JSON.stringify(d);
  const undo=()=>{S.skills[k]=JSON.parse(bk);save();renderSkills()};
  if(d[i]){for(let j=i;j<sk.st.length;j++)delete d[j];S.skills[k]=d;save();renderSkills();snack('Étape annulée','Annuler',undo);return}
  let add=0;for(let j=0;j<=i;j++)if(!d[j]){d[j]=TK;add++}S.skills[k]=d;save();renderSkills();
  const full=skN(k)>=sk.st.length;snack(full?'Toutes les étapes de '+sk.n+' sont validées':add>1?add+' étapes validées':'Étape validée','Annuler',undo)}
document.addEventListener('click',e=>{const b=e.target.closest('[data-sksel]');if(!b)return;e.stopPropagation();skSel=b.dataset.sksel;renderSkills();
  const m=$('skList');if(m){const r=m.getBoundingClientRect();if(r.top<0||r.top>innerHeight*.7)m.scrollIntoView({behavior:'smooth',block:'start'})}},true);
