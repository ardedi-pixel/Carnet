const C='carnet-v9-2-1';
const F=['./','./index.html','./manifest.webmanifest','./manifest-homme.webmanifest','./icon-192.png','./icon-512.png','./icon-maskable-512.png','./apple-touch-icon.png','./icon-homme-180.png','./icon-femme-180.png','./icon-chat-180.png','./icon-loup-180.png','./icon-ours-180.png','./icon-gorille-180.png','./icon-panda-180.png','./fonts/archivo.woff2','./fonts/inter.woff2']; /* v8.5 : polices locales, disponibles hors ligne */
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'no-cache'})))));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x.startsWith('carnet-v')).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||e.request.url.includes('version.json'))return;
  /* v7.5 : fichier d'agenda des compléments, préparé sur le téléphone par l'appli (rien n'est envoyé sur internet) */
  if(e.request.url.includes('complements-alimentaires.ics')){e.respondWith(caches.open('carnet-ics').then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||new Response('',{status:404})));return}
  const n=net(e.request);e.waitUntil(n.catch(()=>{}));e.respondWith(rep(e.request,n))});
/* v9.2.1 : réseau d'abord, mais 2 s d'attente au plus quand une copie est déjà sur le téléphone (salle, sous-sol, métro : le réseau
   accepte la demande sans jamais répondre et l'appli restait blanche). La copie se met à jour derrière, pour l'ouverture suivante. */
const ATT=2000;
function net(q){return fetch(q).then(async r=>{const nav=q.mode==='navigate';if(nav&&r&&r.status>=500)throw new Error('serveur '+r.status);
  if(r&&(r.ok||r.type==='opaque')){const cp=r.clone(),w=caches.open(C).then(c=>c.put(q,cp)).catch(()=>{});if(nav)await w} /* page : reçue en entier avant d'être affichée */return r})}
const copie=q=>caches.match(q,{ignoreSearch:true}).then(r=>r||(q.mode==='navigate'?caches.match('./index.html'):undefined));
let lent=0; /* réseau muet : pendant 30 s, les fichiers déjà sur le téléphone sont servis tout de suite (la page n'attend pas 2 s de plus pour ses polices) */
async function rep(q,n){n.then(()=>{lent=0},()=>{});const a=await Promise.race([n.catch(()=>null),new Promise(ok=>setTimeout(ok,Date.now()<lent?50:ATT,null))]);if(a)return a;const c=await copie(q);if(c)lent=Date.now()+30000;return c||n}
/* v7.5 : rappels de compléments : « Pris » est gardé (IndexedDB) et enregistré par l'appli dès qu'elle tourne */
function spQueue(a){return new Promise(ok=>{try{const r=indexedDB.open('carnet-sw',1);r.onupgradeneeded=()=>{r.result.createObjectStore('q',{autoIncrement:true})};
  r.onsuccess=()=>{const db=r.result,tx=db.transaction('q','readwrite');tx.objectStore('q').add(a);tx.oncomplete=()=>{db.close();ok(true)};tx.onerror=()=>{db.close();ok(false)}};r.onerror=()=>ok(false)}catch(e){ok(false)}})}
function spAct(d,action){if(action==='take')return spQueue({k:'take',day:d.day,keys:d.keys||[],t:Date.now()}).then(()=>clients.matchAll({type:'window',includeUncontrolled:true})).then(cs=>{cs.forEach(c=>c.postMessage({supp:'sync'}))});return Promise.resolve()}
/* v7.4 : toucher la notification du minuteur ramène dans l'appli */
self.addEventListener('notificationclick',e=>{e.notification.close();const d=e.notification.data||{};if(d.supp&&e.action==='take'){e.waitUntil(spAct(d,'take'));return}
  const u=d.u||'./';e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(cs=>{for(const c of cs){if('focus' in c){if(d.supp)c.postMessage({supp:'open'});return c.focus()}}return clients.openWindow(u)}))});
