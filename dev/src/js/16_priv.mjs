/* ===================== v8.5 : confidentialité et suppression complète des données =====================
   Politique de confidentialité claire (Réglages > Mes données) : ce qui est enregistré, où, ce qui peut sortir du téléphone,
   les limites du stockage local. Suppression complète : tout ce que Carnet a mis sur ce téléphone (stockage, sauvegardes
   automatiques, agenda des compléments), après confirmation écrite. Rien n'est envoyé nulle part : il n'y a pas de serveur. */
/* module isolé : seuls les noms exportés sont visibles ailleurs */
import { S, $, esc, openSheet, closeSheet, bkExport, trS, norm, PLAT, TM, bkDbP } from './app'
function pvHtml(){const li=L=>'<ul class="pv8l">'+L.map(t=>'<li>'+esc(t)+'</li>').join('')+'</ul>',h=t=>'<h5 class="h5">'+esc(t)+'</h5>';
  return '<h3>Confidentialité</h3><p class="findsub">Ce que Carnet garde, où, et ce qui peut sortir de ton téléphone.</p>'
   +h('Ce que Carnet enregistre')+li(['Tes séances : dates, lieux, exercices, séries, répétitions, charges, durées et notes.','Tes records, objectifs, défis, programmes et skills.','Tes mesures et ton journal de récupération, si tu les remplis.','Nutrition et compléments, si tu les utilises.','Ton prénom, ton personnage, ta photo si tu en choisis une, et tes réglages.','Un journal des dernières erreurs techniques (version, page, message), sans tes séances ni tes mesures : il ne sort du téléphone que si tu copies le rapport.'])
   +h('Où c\'est enregistré')+li(['Seulement sur ce téléphone, dans le stockage de l\'appli, avec des sauvegardes automatiques au même endroit.','Carnet n\'a ni serveur ni compte : personne d\'autre n\'a accès à tes données, pas même le créateur de l\'appli.'])
   +h('Ce qui sort du téléphone')+li(['Rien d\'automatique : pas de publicité, pas de traceur, pas de mesure d\'audience.','Pour s\'ouvrir et se mettre à jour, l\'appli télécharge ses fichiers chez son hébergeur (GitHub Pages), qui voit ton adresse IP comme pour tout site web.','Seulement quand tu le décides : un export, un partage, un rapport PDF ou l\'agenda des compléments passent par l\'appli que tu choisis.','Si tu ajoutes un lien YouTube à un exercice, son aperçu est chargé depuis YouTube.','Si tu dictes ta séance, ta voix passe par le service vocal de ton téléphone ou de ton navigateur (Apple ou Google), qui peut l\'envoyer à ses serveurs pour l\'écrire. Carnet ne garde aucun son, seulement les exercices que tu ajoutes.'])
   +h('Limites à connaître')+li(['Le stockage du téléphone n\'est pas un coffre-fort : quelqu\'un qui utilise ton téléphone déverrouillé peut voir tes données.','Un fichier de sauvegarde exporté n\'est pas chiffré, sauf avec « Exporter avec un mot de passe » : garde-le en lieu sûr.','Effacer les données du navigateur, désinstaller l\'appli ou changer de téléphone efface tout : exporte une sauvegarde de temps en temps.'].concat(PLAT.ios?['Sur iPhone, Safari peut effacer les données d\'un site non installé après 7 jours sans l\'ouvrir : installe l\'appli sur l\'écran d\'accueil.']:[]))
   +h('Tes choix')+li(['Exporter tes données : Réglages, Mes données, Sauvegarde.','Tout supprimer de ce téléphone : bouton ci-dessous, sauvegardes automatiques comprises.','Carnet est un carnet d\'entraînement, pas un outil médical : il ne remplace pas l\'avis d\'un professionnel de santé.'])
   +'<div class="acts pv8a"><button type="button" class="btn ghost" data-pvexp="1">Exporter une sauvegarde</button><button type="button" class="btn ghost pv8del" data-wipeopen="1">Supprimer toutes mes données</button></div>'}
function pvSheet(){openSheet(pvHtml(),1)}
function wipeSheet(){openSheet('<h3>Supprimer toutes mes données</h3><p class="findsub">Tout ce que Carnet a enregistré sur ce téléphone sera effacé : séances, mesures, notes, réglages et sauvegardes automatiques.</p>'
   +'<p class="note">C\'est définitif. Exporte d\'abord une sauvegarde si tu veux pouvoir tout récupérer.</p><button type="button" class="btn ghost" data-pvexp="1">Exporter une sauvegarde</button>'
   +'<label class="fld pv8q"><span>Pour confirmer, écris SUPPRIMER</span><input id="wpQ" autocomplete="off" autocapitalize="characters" spellcheck="false" enterkeyhint="done"></label>'
   +'<div class="acts"><button type="button" class="btn ghost" data-wipeno="1">Annuler</button><button type="button" class="btn pv8go" id="wpGo" disabled>Supprimer définitivement</button></div>')}
function wipeOk(v){const n=norm(String(v||'')).trim().toUpperCase();return !!n&&(n===norm('SUPPRIMER').toUpperCase()||n===norm(trS('SUPPRIMER')).toUpperCase())}
/* efface tout ce que Carnet a mis sur ce téléphone, puis relance l'appli (accueil d'un nouvel utilisateur) ; plus aucune écriture ensuite */
function wipeAll(){window.CARNET_WIPED=1;try{if(typeof TM==='object'&&TM&&TM.int)clearInterval(TM.int)}catch(e){}
  try{Object.keys(localStorage).filter(k=>/^carnet/i.test(k)).forEach(k=>localStorage.removeItem(k));localStorage.setItem('carnet-gen',Math.random().toString(36).slice(2))}catch(e){}try{sessionStorage.clear()}catch(e){} /* v9.3 : marque lue par les autres fenêtres (14_sur.mjs) */
  try{Storage.prototype.setItem=function(){}}catch(e){}
  const shut=new Promise(ok=>{try{if(!bkDbP){ok();return}bkDbP.then(db=>{try{db.close()}catch(e){}ok()},()=>ok())}catch(e){ok()}}); /* connexion fermée d'abord, sinon la suppression attend */
  return shut.then(()=>{const P=['carnet-bk','carnet-sw'].map(n=>new Promise(ok=>{try{const q=indexedDB.deleteDatabase(n);q.onsuccess=q.onerror=q.onblocked=()=>ok()}catch(e){ok()}}));
    if(window.caches)P.push(caches.delete('carnet-ics').catch(()=>{}));return Promise.race([Promise.all(P),new Promise(ok=>setTimeout(ok,2500))])})
   .then(()=>{try{IDBFactory.prototype.open=function(){throw new Error('wiped')}}catch(e){}location.replace(location.pathname)})}
document.addEventListener('input',e=>{if(e.target.id!=='wpQ')return;const b=$('wpGo');if(b)b.disabled=!wipeOk(e.target.value)});
document.addEventListener('click',e=>{const b=e.target.closest('[data-pvopen],[data-pvexp],[data-wipeopen],[data-wipeno],#wpGo');if(!b)return;const d=b.dataset;
  if(d.pvopen!==undefined){pvSheet();return}if(d.pvexp!==undefined){bkExport();return}if(d.wipeopen!==undefined){wipeSheet();return}if(d.wipeno!==undefined){closeSheet();return}
  if(b.id==='wpGo'&&!b.disabled&&wipeOk(($('wpQ')||{}).value)){b.disabled=true;b.textContent=trS('Suppression…');wipeAll()}});
