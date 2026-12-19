/* ===================== v6 : messages selon le ton choisi (P13) ===================== */
/* {n} prénom (avec espace devant), {k} nombre, {g} séances restantes, {d} jours, {s} pluriel */
const MSG={
 sobre:{
  first:[['','Bienvenue{n}','Note ta première séance après ton entraînement.']],
  back:[['','Bon retour{n}','Dernière séance il y a {d} jours.']],
  month:[['','Nouveau mois{n}','Bon moment pour faire ton test max du mois.']],
  goalDone:[['','Salut{n}','Objectif de la semaine atteint.']],
  goalLeft:[['','Bon retour{n}','Encore {g} séance{s} pour ton objectif de la semaine.']],
  morning:[['','Bonjour{n}','Une séance aujourd\'hui ?']],
  evening:[['','Bonsoir{n}','Il reste du temps pour une séance ce soir.']],
  generic:[['','Bon retour{n}','Prêt pour la séance du jour ?'],['','Salut{n}','Chaque séance compte.']],
  hDone:['Séance notée aujourd\'hui. Bien joué.','C\'est fait pour aujourd\'hui.'],hRest:['Jour de repos. La récupération fait partie de l\'entraînement.'],hNew:['Nouvelle semaine. On repart de zéro.'],
  hLeft:['Encore {g} séance{s} pour ton objectif.'],hGoal:['Objectif de la semaine atteint.'],hGap:['Dernière séance il y a {d} jours.'],
  aGoal:['Objectif atteint'],aBadge:['Nouveau badge'],aRun:['{k} jours sans repos|La récupération fait partie de l\'entraînement.'],aWeek:['Objectif de la semaine atteint|{k} séance{s} cette semaine.'],
  aBack:['Bon retour|Première séance depuis {d} jours.'],aFirst:['Première séance de la semaine|Encore {g} pour ton objectif.'],aTop:['Belle séance|Garde cette énergie.'],aBof:['Séance faite|Même un jour sans, ça compte.'],
  aLong:['Grosse séance|{t} d\'entraînement.'],aMorn:['Séance du matin|La journée commence bien.'],aLeft:['Séance notée|Encore {g} pour ton objectif de la semaine.'],aStreak:['{k} semaines d\'affilée|La régularité paie.'],
  aGen:['Séance enregistrée|Bien joué.','Séance enregistrée|Chaque séance compte.'],
  mDone:['Séance faite aujourd\'hui.'],mSleep:['Récupération en cours.'],mWave:['Salut{n}. Prêt pour aujourd\'hui ?'],mIdle:['Prêt quand tu l\'es.','Une séance aujourd\'hui ?'],mCheer:['Objectif de la semaine atteint.'],mFlex:['Nouveau record. Beau travail.']},
 cool:{
  first:[['👋','Salut{n}','Note ta première séance quand tu veux, sans pression. 🙂']],
  back:[['🌿','Te revoilà{n}','{d} jours de pause, c\'est ok. On reprend en douceur ?']],
  month:[['🗓️','Nouveau mois{n}','Si tu as le temps, un petit test max du mois ? 🙂']],
  goalDone:[['😌','Salut{n}','Objectif de la semaine atteint. Tu peux souffler.']],
  goalLeft:[['🙂','Salut{n}','Encore {g} séance{s} cette semaine, à ton rythme.']],
  morning:[['☕','Bonjour{n}','Bonne journée. Une séance si l\'envie est là.']],
  evening:[['🌙','Bonsoir{n}','Séance légère ou repos ce soir, tu choisis.']],
  generic:[['🙂','Salut{n}','Content de te revoir. On fait quoi aujourd\'hui ?']],
  hDone:['Séance faite aujourd\'hui. Profite du reste de la journée. 😌'],hRest:['Repos aujourd\'hui. Ça compte aussi. 🌿'],hNew:['Nouvelle semaine, on y va doucement. 🙂'],
  hLeft:['Encore {g} séance{s} cette semaine, à ton rythme.'],hGoal:['Objectif atteint, tu peux souffler. 😌'],hGap:['Dernière séance il y a {d} jours. Quand tu veux. 🙂'],
  aGoal:['Objectif atteint 🙂'],aBadge:['Un nouveau badge 🏅'],aRun:['{k} jours d\'affilée|Un jour de repos te fera du bien. 😌'],aWeek:['Objectif de la semaine atteint|{k} séance{s}, c\'est très bien.'],
  aBack:['Te revoilà 🙂|Première séance depuis {d} jours, tranquille.'],aFirst:['Première de la semaine|Encore {g} quand tu veux.'],aTop:['Belle énergie aujourd\'hui|Garde ce rythme.'],aBof:['Tu y es allé quand même|C\'est ça qui compte. 🙂'],
  aLong:['Belle séance|{t}, prends le temps de récupérer.'],aMorn:['Séance du matin ☕|Bonne journée !'],aLeft:['Séance notée|Encore {g} cette semaine, à ton rythme.'],aStreak:['{k} semaines d\'affilée|Tranquillement mais sûrement.'],
  aGen:['Séance notée 🙂|Bien joué.','C\'est noté|Tu avances, tranquillement.'],
  mDone:['C\'est fait pour aujourd\'hui. 😌'],mSleep:['Je fais une petite sieste… 😴'],mWave:['Salut{n} 🙂'],mIdle:['Quand tu veux. 🙂'],mCheer:['Objectif atteint, bravo. 😌'],mFlex:['Un record, sympa ! 🙂']}
};
function msgFill(t,o){o=o||{};const n=shownName();return emo(String(t).replace(/\{n\}/g,n?' '+n:'').replace(/\{k\}/g,o.k!==undefined?o.k:'').replace(/\{g\}/g,o.g!==undefined?o.g:'').replace(/\{d\}/g,o.d!==undefined?o.d:'').replace(/\{t\}/g,o.t||'').replace(/\{s\}/g,(o.g!==undefined?o.g:o.k)>1?'s':''))}
const msgBank=k=>(MSG[S.tone]||MSG.sobre)[k]||MSG.sobre[k]||['']; /* v8.6 (audit) : deux tons sobres seulement (Sobre, Détendu), sans émojis ni série « d'affilée » */
const msg=(k,o)=>{const v=pick(msgBank(k));return Array.isArray(v)?v.map(x=>msgFill(x,o)):msgFill(v,o)};
const msg2=(k,o)=>{const v=pick(msgBank(k));return msgFill(v,o).split('|')};
/* ---- pop-up « bon retour » ---- */
function helloPick(){const h=new Date().getHours(),ls=lastSess(),days=ls?Math.round((parse(TK)-parse(ls.date))/864e5):-1,ws=wStreak(),wm=monday(T).getTime(),wn=S.sessions.filter(s=>monday(parse(s.date)).getTime()===wm).length,goal=S.goal||3,c=[];
  if(!ls)return msg('first');if(days>=4)return msg('back',{d:days});
  if(T.getDate()<=3&&!Object.keys(obj(S.tests[TK.slice(0,7)])).length)c.push(msg('month'));
  if(wn>=goal)c.push(msg('goalDone'));else if(wn>0)c.push(msg('goalLeft',{g:goal-wn}));
  if(h<11)c.push(msg('morning'));else if(h>=18)c.push(msg('evening'));
  c.push(msg('generic'));return pick(c)}
/* ---- message après l'ajout d'une séance ---- */
function afterAdd(ss,beat,c){const gh=checkGoals();if(gh.length)save();v6Saved();
  /* v8.6 (audit) : sans « message d'encouragement » (Réglages > Messages), une simple confirmation, sans animation */
  /* v9.0 : résumé de la séance (exercices, séries, volume, records, comparaison avec la séance précédente), modifiable */
  const recs=(autoRecs.all||[]).slice();if(S.cheer===false){setTimeout(()=>s9Sum(ss,recs),250);return}
  setTimeout(()=>s9Sum(ss,recs),beat?4600:2700);
  const nb=badgeList().filter(b=>b.on),wk=monday(T).getTime(),inWeek=monday(parse(ss.date)).getTime()===wk,wn=S.sessions.filter(s=>monday(parse(s.date)).getTime()===wk).length,goal=S.goal||3,ws=wStreak(),gap=c.last?Math.round((parse(ss.date)-parse(c.last.date))/864e5):0,run=noRestRun();let m;
  if(beat){celebrate(beat.name,beat.v,beat.unit,beat.prev,ss.id);if(gh.length)setTimeout(()=>boomMsg(msg('aGoal'),goalTxt(gh[0])),4200);afterRewards();return}
  if(gh.length)m=[msg('aGoal'),goalTxt(gh[0])];
  else if(nb.length>c.bad)m=[msg('aBadge'),nb.filter(b=>!c.badk||!c.badk.includes(b.k)).map(b=>b.t).pop()||nb[nb.length-1].t];
  else if(run>=7)m=msg2('aRun',{k:run});
  else if(inWeek&&c.wn<goal&&wn>=goal)m=msg2('aWeek',{k:wn});
  else if(gap>=5)m=msg2('aBack',{d:gap});
  else if(inWeek&&wn===1)m=goal>1?msg2('aFirst',{g:goal-1}):msg2('aWeek',{k:1});
  else if(ss.feel===3)m=msg2('aTop');
  else if(ss.feel===1)m=msg2('aBof');
  else if(ss.dur>=90)m=msg2('aLong',{t:fmtDur(ss.dur)});
  else if(ss.tod==='matin')m=msg2('aMorn');
  else if(inWeek&&wn<goal)m=msg2('aLeft',{g:goal-wn});
  else m=msg2('aGen');
  boomMsg(m[0],m[1]||'',sessArt(ss));afterRewards()}
