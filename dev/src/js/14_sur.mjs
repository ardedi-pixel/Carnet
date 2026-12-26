/* ===================== v9.3 : ne rien perdre (plusieurs fenêtres, données illisibles, erreurs) =====================
   1. Deux fenêtres ouvertes (onglet et appli installée sur Android, ordinateur) : chacune garde les données en mémoire et la
      dernière à enregistrer effaçait ce que l'autre venait d'ajouter. Une marque (carnet-rev) change à chaque enregistrement :
      si ce n'est plus la nôtre, les deux versions sont réunies avant d'écrire (bkMerge : rien n'est supprimé). Hors saisie,
      une fenêtre reprend tout de suite ce que l'autre a enregistré.
   2. Données illisibles au démarrage : mises de côté (carnet-abime) au lieu d'être écrasées au premier enregistrement.
   3. Journal technique : les dernières erreurs (version, heure, page, message) restent sur le téléphone, sans donnée
      personnelle ; un testeur peut les copier depuis Réglages > Mes données. */
/* module isolé : seuls les noms exportés sont visibles ailleurs */
import { S, load, packData, save, bkMerge, exIdAlign, bkAfterLoad, openSheet, shareFile, saisie, TM, TK, APP_V, toast } from './app'
const lsG=k=>{try{return localStorage.getItem(k)||''}catch(e){return ''}},lsS=(k,v)=>{try{localStorage.setItem(k,v);return true}catch(e){return false}};
const lire=()=>{try{const o=JSON.parse(lsG('carnet-seances')||'null');return o&&Array.isArray(o.sessions)?o:null}catch(e){return null}};
/* ---- 1. plusieurs fenêtres ---- */
let mine=lsG('carnet-rev');const gen=lsG('carnet-gen');
/* tout effacé depuis une autre fenêtre : wipeAll (16_priv.mjs) laisse une marque, un simple nombre au hasard. Une fenêtre qui dormait n'écrit donc
   plus rien à son réveil et repart de zéro ; ce qu'elle aurait écrit juste avant de l'apprendre est retiré */
export function fini(){const g=lsG('carnet-gen');if(!g||g===gen)return false;if(!window.CARNET_WIPED){try{if(lsG('carnet-rev')===mine)['carnet-seances','carnet-rev'].forEach(k=>localStorage.removeItem(k))}catch(e){}repart()}return true}
/* repart de ce qui est vraiment sur le téléphone ; d'ici là, plus aucune écriture (le rechargement n'est pas immédiat) */
function repart(){window.CARNET_WIPED=1;try{Storage.prototype.setItem=function(){}}catch(e){}location.reload()}
export function revJoin(){if(fini())return false;const r=lsG('carnet-rev');if(r===mine)return false;mine=r;const o=lire();if(!o)return false;load(bkMerge(JSON.parse(JSON.stringify(packData())),exIdAlign(o)).data,1);return true} /* exIdAlign : un exercice renommé dans une fenêtre pendant une saisie dans l'autre coupait son historique en deux */
export function revNew(){const n=Date.now().toString(36)+Math.random().toString(36).slice(2,7);if(lsS('carnet-rev',n))mine=n}
function revPull(){if(window.CARNET_WIPED||fini()||document.hidden||lsG('carnet-rev')===mine||TM||saisie())return;const o=lire();
  if(!o){save();return} /* stockage vidé par le téléphone pendant que l'appli est ouverte : on réécrit ce qu'on a en mémoire */
  mine=lsG('carnet-rev');load(o,1);bkAfterLoad()}
addEventListener('storage',e=>{if(window.CARNET_WIPED||fini())return;if(!lsG('carnet-seances')&&(e.key==='carnet-seances'||e.key===null)){repart();return} /* tout effacé depuis l'autre fenêtre */
  if(e.key==='carnet-rev')revPull()});
document.addEventListener('visibilitychange',revPull);addEventListener('pageshow',revPull);
/* au réveil d'une fenêtre, le téléphone lui donne ce que l'autre a écrit un court instant plus tard : rien n'est enregistré tout seul avant */
export const reveil=f=>setTimeout(()=>{if(!document.hidden)f()},300);
/* ---- 2. données illisibles ---- */
export function abimeKeep(raw){const a=lsG('carnet-abime');try{localStorage.removeItem('carnet-seances')}catch(e){}if(!lsS('carnet-abime',a?a+'\n\n'+raw:raw))lsS('carnet-seances',raw)} /* déplacées, pas copiées : la place peut manquer ; une deuxième fois : à la suite des premières */
export function abimeSheet(){openSheet('<h3>Données illisibles</h3><p class="findsub">Carnet n\'arrive pas à lire les données de ce téléphone. Elles sont gardées de côté : rien n\'est effacé.</p>'
  +'<p class="note">Exporte ce fichier et garde-le : il peut souvent être réparé. Si tu as une sauvegarde, tu peux l\'importer dans Réglages, Mes données.</p>'
  +'<div class="acts"><button type="button" class="btn ghost" data-bk="close">Plus tard</button><button type="button" class="btn" data-abx="1">Exporter le fichier</button></div>')}
/* ---- 3. journal technique ---- */
let J=[];try{J=JSON.parse(lsG('carnet-err')||'[]');if(!Array.isArray(J))J=[]}catch(e){J=[]}
const ERR0=/^(ResizeObserver|Script error)|\b(AbortError|NotAllowedError)\b/; /* bruit du navigateur, partage annulé, son refusé */
export function errLog(e){if(ERR0.test(String(e&&e.name||'')+' '+String(e&&e.message||e)))return;const m=String(e&&(e.stack||e.message)||e).split('\n').slice(0,3).map(l=>l.trim().replace(/https?:\/\/[^\s)]*\//g,'').replace(/"[^"]*"/g,'"…"').replace(/'([^']*)'/g,(m,x)=>/^[a-z_$][\w$]*$/.test(x)?m:"'…'")).join(' | ').slice(0,300);
  (window.CARNET_ERR=window.CARNET_ERR||[]).push(m);if(J.some(x=>x.v===APP_V&&x.m===m))return;J.push({v:APP_V,t:new Date().toISOString().slice(0,16),p:location.hash.slice(0,30),m});J=J.slice(-8);lsS('carnet-err',JSON.stringify(J))}
addEventListener('error',e=>{if(e.error||e.message)errLog(e.error||e.message)});addEventListener('unhandledrejection',e=>errLog(e.reason));
export function errHtml(){return J.length?'<div class="bk7err"><p class="note" data-h="1">Un problème technique a été noté sur ce téléphone. Le rapport contient seulement des informations techniques.</p><button type="button" class="btn ghost sm" data-errc="1">Copier le rapport</button></div>':''}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-abx],[data-errc]');if(!b)return;
  if(b.dataset.abx){shareFile(new Blob([lsG('carnet-abime')],{type:'text/plain'}),'carnet-a-reparer-'+TK+'.txt');return}
  const t='Carnet '+APP_V+' · '+navigator.userAgent+'\n'+J.map(x=>[x.v,x.t,x.p||'#accueil',x.m].join(' · ')).join('\n');
  try{await navigator.clipboard.writeText(t);J=[];try{localStorage.removeItem('carnet-err')}catch(_){}b.closest('.bk7err').remove();toast('Rapport copié ✓')}catch(_){toast('Copie impossible sur ce téléphone')}});
