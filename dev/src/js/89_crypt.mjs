/* ===================== v8.8 (audit, phase 4) : sauvegarde chiffrée par mot de passe =====================
   Le fichier de sauvegarde peut être protégé par un mot de passe : AES-GCM 256 bits, clé dérivée du mot de passe
   (PBKDF2, SHA-256, 310 000 tours, sel aléatoire). Tout se fait sur le téléphone (WebCrypto) ; le mot de passe n'est
   gardé nulle part : oublié = fichier illisible. À l'import, le mot de passe est demandé puis l'aperçu habituel s'affiche. */
import { $, esc, openSheet, closeSheet, toast, trS, TK, packData, APP_V, shareFile, bkParseA, bkPreview, bkLs, bkRender } from './app'
const IT=310000;
function b64(u8){let s='';for(let i=0;i<u8.length;i+=0x8000)s+=String.fromCharCode.apply(null,u8.subarray(i,i+0x8000));return btoa(s)}
function unb64(s){const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u}
function kdf(pw,salt,it){return crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveKey']).then(k=>crypto.subtle.deriveKey({name:'PBKDF2',salt,iterations:it,hash:'SHA-256'},k,{name:'AES-GCM',length:256},false,['encrypt','decrypt']))}
/* texte → enveloppe JSON chiffrée ; enveloppe + mot de passe → texte (erreur si mot de passe faux) */
export function ckEnc(text,pw){const salt=crypto.getRandomValues(new Uint8Array(16)),iv=crypto.getRandomValues(new Uint8Array(12));
  return kdf(pw,salt,IT).then(k=>crypto.subtle.encrypt({name:'AES-GCM',iv},k,new TextEncoder().encode(text))).then(ct=>JSON.stringify({app:'carnet-de-seances',format:1,enc:{v:1,alg:'AES-GCM',kdf:'PBKDF2-SHA256',it:IT,salt:b64(salt),iv:b64(iv),ct:b64(new Uint8Array(ct))},exported:new Date().toISOString(),appV:APP_V}))}
export function ckDec(env,pw){const e=env&&env.enc;if(!e||!e.ct)return Promise.reject(new Error('format'));
  return kdf(pw,unb64(e.salt),+e.it||IT).then(k=>crypto.subtle.decrypt({name:'AES-GCM',iv:unb64(e.iv)},k,unb64(e.ct))).then(b=>new TextDecoder().decode(b))}
export function ckIsEnc(j){return !!(j&&j.app==='carnet-de-seances'&&j.enc&&j.enc.ct)}
/* exporter avec un mot de passe */
export function ckSheet(){openSheet('<h3>Exporter avec un mot de passe</h3><p class="findsub">Le fichier sera chiffré : sans le mot de passe, personne ne peut le lire. Il n\'est gardé nulle part : s\'il est oublié, le fichier ne pourra plus être ouvert.</p>'
  +'<label class="fld ck8f"><span>Mot de passe (8 caractères ou plus)</span><input id="ckP1" type="password" autocomplete="new-password" minlength="8"></label>'
  +'<label class="fld ck8f"><span>Confirmer le mot de passe</span><input id="ckP2" type="password" autocomplete="new-password"></label><p class="note ck8e" id="ckE" role="alert"></p>'
  +'<div class="acts"><button type="button" class="btn ghost" data-ckno="1">Annuler</button><button type="button" class="btn" data-ckgo="1">Exporter</button></div>')}
/* importer un fichier chiffré : mot de passe demandé, puis aperçu habituel */
let ckEnv=null;
export function ckAsk(env){ckEnv=env;openSheet('<h3>Sauvegarde protégée</h3><p class="findsub">Ce fichier est chiffré. Entre le mot de passe choisi à l\'export.</p>'
  +'<label class="fld ck8f"><span>Mot de passe</span><input id="ckP" type="password" autocomplete="current-password"></label><p class="note ck8e" id="ckE" role="alert"></p>'
  +'<div class="acts"><button type="button" class="btn ghost" data-ckno="1">Annuler</button><button type="button" class="btn" data-ckopen="1">Ouvrir</button></div>')}
document.addEventListener('click',e=>{const b=e.target.closest('[data-ckgo],[data-ckopen],[data-ckno],[data-ckexp]');if(!b)return;const d=b.dataset,err=t=>{const x=$('ckE');if(x)x.textContent=trS(t)};
  if(d.ckexp!==undefined){ckSheet();return}if(d.ckno!==undefined){closeSheet();return}
  if(d.ckgo!==undefined){const p1=($('ckP1')||{}).value||'',p2=($('ckP2')||{}).value||'';if(p1.length<8){err('Au moins 8 caractères.');return}if(p1!==p2){err('Les deux mots de passe ne sont pas identiques.');return}
    b.disabled=true;ckEnc(JSON.stringify({app:'carnet-de-seances',format:1,exported:new Date().toISOString(),appV:APP_V,data:JSON.parse(JSON.stringify(packData()))}),p1)
      .then(t=>{closeSheet();shareFile(new Blob([t],{type:'application/json'}),'carnet-sauvegarde-chiffree-'+TK+'.json');try{bkLs('carnet-bkx',Date.now());setTimeout(bkRender,300)}catch(er){}})
      .catch(()=>{b.disabled=false;err('Chiffrement impossible sur ce téléphone.')});return}
  if(d.ckopen!==undefined){const pw=($('ckP')||{}).value||'';if(!pw||!ckEnv)return;b.disabled=true;
    ckDec(ckEnv,pw).then(t=>bkParseA(t)).then(p=>{if(!p){err('Fichier illisible.');b.disabled=false;return}ckEnv=null;closeSheet();setTimeout(()=>bkPreview(p),250)}).catch(()=>{b.disabled=false;err('Mot de passe incorrect.')})}});
