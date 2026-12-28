/* ===================== v6 : démarrage ===================== */
function maybeHello(){const last=+S.lastSeen||0,now=Date.now();S.lastSeen=now;save();if(!S.onb)return;
  setTimeout(()=>{if(maybeRecap())return;if(S.pops==='never')return;const gap=S.pops==='some'?24:6;if(!last||now-last>=gap*3600e3)showHello()},1100)}
/* v9.3 : écran d'ouverture. Le personnage de la dernière fois est déjà à l'écran, immobile, depuis la première image (head.html, carnet-spl) ; il se met à bouger quand
   l'appli est prête et affichée dessous, sans disparaître ni changer de place. Il n'est remplacé que s'il a changé depuis (coupe, couleur, saison)
   v7.6 : une traction et demie (1,6 s) ; il s'arrête menton au-dessus de la barre pendant le fondu */
const SPL_D=1.1,splTop=()=>SPL_D*1.45; /* 1 répétition, puis la montée suivante (45 % du cycle) */
const splHtml=()=>'<div class="lg'+(S.splash==='anim'?'">'+charAnim(myChar({bg:1,mus:0,sea:'',vb:CH_VBI}),SPL_D):' ic">'+myIconHtml()).replace(/\bq\d+_/g,'spl_')+'</div>';
/* gardé pour la prochaine première image ; refait aussi quand l'appli passe en arrière-plan : perso, thème ou réglage changés, ou toute première ouverture. Vrai s'il a changé */
function splKeep(){if(window.CARNET_WIPED)return false;const h=S.onb&&S.splash!=='off'?splHtml():'';let p='';try{p=localStorage.getItem('carnet-spl')||''}catch(e){}
  try{localStorage.setItem('carnet-splash',S.splash);if(h&&h!==p)localStorage.setItem('carnet-spl',h)}catch(e){}return h!==p}
document.addEventListener('visibilitychange',()=>{if(document.hidden)statSafe(splKeep)});
function splash6(){const sp=$('splash');if(!sp)return;const neuf=splKeep();if(S.splash==='off'||!S.onb){splFin();return}
  const lg=sp.querySelector('.lg');if(!lg||neuf){if(lg)lg.remove();sp.insertAdjacentHTML('afterbegin',splHtml())}
  const V=[...sp.querySelectorAll('.lg svg')],fige=t=>V.forEach(v=>{v.pauseAnimations();v.setCurrentTime(t)});let fini=0;
  const end=()=>{if(fini)return;fini=1;fige(splTop());sp.classList.add('out');setTimeout(splFin,420)};sp.addEventListener('click',end);fige(0);
  requestAnimationFrame(()=>requestAnimationFrame(()=>{if(fini)return;V.forEach(v=>v.unpauseAnimations());setTimeout(end,S.splash==='anim'?1600:1100)}))}
/* v9.5 : rideau : l'écran d'ouverture, tel que la page suivante le montrera, posé juste avant de la recharger (appli rouverte un autre jour, dayTurn) : on passe de l'accueil d'hier à l'ouverture sans rien de vide entre les deux */
const SPL0=$('splash')&&$('splash').cloneNode(true);
function rideau(f){const sp=SPL0&&S.onb&&S.splash!=='off'?SPL0.cloneNode(true):null;let fait=0;const va=()=>{if(!fait){fait=1;f()}};if(!sp){va();return}
  splKeep();const lg=sp.querySelector('.lg');if(lg)lg.remove();sp.insertAdjacentHTML('afterbegin',splHtml());sp.querySelectorAll('.lg svg').forEach(v=>v.pauseAnimations());
  document.documentElement.style.background='#0b0b0c';document.body.appendChild(sp);tcSync();requestAnimationFrame(()=>requestAnimationFrame(va));setTimeout(va,400)}
function splFin(){const sp=$('splash');if(sp)sp.remove();document.documentElement.style.background='';tcSync()}
/* couleur de la barre d'état (Android) : celle du thème, une fois l'écran d'ouverture, toujours sombre, parti */
function tcSync(){const m=document.querySelector('meta[name=theme-color]'),th=curTh();if(m)m.setAttribute('content',$('splash')?'#0b0b0c':th.light?'#ffffff':th.v.bg)}
/* v9.3 : chaque étape est protégée, un problème dans l'une n'empêche plus les suivantes */
function v6Init(){[measureDyn,applyAcc,applyIcon,renderTabs].forEach(f=>statSafe(f));sheetDrag($('sheet'),close,()=>!form||(!form.ex.length&&!Object.keys(form.perf||{}).length&&!(form.note||'').trim()));sheetDrag($('gsheet'),gFerme);
  S.ptab='stats'; /* v9.3 : à chaque ouverture de l'appli, Progrès commence par Stats ; ensuite il garde le dernier sous-onglet touché */
  [exFix,lbFix,rmSync,chalSync,splash6,i18nStart,plBoot,lvBoot,route,tmRestore].forEach(f=>statSafe(f));if(S.supp){statSafe(spTickStart);statSafe(spDrain)}} /* v7.4 : un minuteur en cours reprend où il en était */
/* v9.3 : l'appli démarrée n'a plus besoin de code écrit dans la page : tout ce qu'un texte piégé y glisserait est refusé. Règle posée après coup et pas dans l'en-tête : un navigateur qui ne la connaît pas l'ignore, sans rien bloquer */
(f=>document.readyState==='complete'?f():addEventListener('load',f))(()=>{const m=document.createElement('meta');m.httpEquiv='Content-Security-Policy';m.content="script-src 'self'";document.head.appendChild(m)});
