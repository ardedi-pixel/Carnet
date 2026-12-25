const C='carnet-v9-3-0';
/* v9.3 : la copie du téléphone d'abord, tout de suite, même avec du réseau : l'appli s'affiche sans l'attendre (avant : écran blanc jusqu'à 2 s à chaque ouverture).
   Une version = une copie complète, prise à l'installation de ce fichier (son nom change à chaque version). La page est en plus revérifiée derrière à chaque
   ouverture, pour la suivante. « Mettre à jour » et « Réessayer » (?maj=) passent par le site ; la page affichée reste à l'écran jusqu'à ce que la nouvelle soit là en entier. */
const RAC=new URL('./',location).href; /* la page : une seule copie, sous cette adresse */
const F=['./manifest.webmanifest','./manifest-homme.webmanifest','./icon-192.png','./icon-512.png','./icon-maskable-512.png','./apple-touch-icon.png','./icon-homme-180.png','./icon-femme-180.png','./icon-chat-180.png','./icon-loup-180.png','./icon-ours-180.png','./icon-gorille-180.png','./icon-panda-180.png','./fonts/archivo.woff2','./fonts/inter.woff2']; /* v8.5 : polices locales, disponibles hors ligne */
const dort=(ms,v)=>new Promise(ok=>setTimeout(ok,ms,v));
/* gardée seulement si c'est bien l'appli, reçue en entier : ni la page d'accueil d'un wifi public, ni une page coupée en route */
async function page(u){const r=await fetch(u||RAC,{cache:'no-cache'}),h=await r.text();if(!r.ok||!h.includes("const APP_V='")||!h.trimEnd().endsWith('</html>'))throw new Error('page refusée '+r.status);
  const n=new Response(h,{headers:{'Content-Type':'text/html; charset=utf-8'}});await (await caches.open(C)).put(RAC,n.clone());return n}
self.addEventListener('install',e=>{e.waitUntil(Promise.all([page(),caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'no-cache'}))))]));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x.startsWith('carnet-v')).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==location.origin||u.pathname.endsWith('/version.json')||(u.pathname.includes('/essai/')&&!RAC.includes('/essai/')))return; /* la version d'essai a sa propre copie */
  /* v7.5 : fichier d'agenda des compléments, préparé sur le téléphone par l'appli (rien n'est envoyé sur internet) */
  if(q.url.includes('complements-alimentaires.ics')){e.respondWith(caches.open('carnet-ics').then(c=>c.match(q,{ignoreSearch:true})).then(r=>r||new Response('',{status:404})));return}
  if(q.mode!=='navigate'){e.respondWith(fichier(e));return}
  const a=u.origin+u.pathname;if(a!==RAC&&a!==RAC+'index.html')return;
  const maj=u.searchParams.has('maj'),n=maj?page(q.url):dort(4000).then(()=>page());e.waitUntil(n.catch(()=>{}));e.respondWith(ouvre(q,maj?n:null))});
async function ouvre(q,n){const c=await (await caches.open(C)).match(RAC);if(!n)return c||fetch(q);
  return Promise.race([n,dort(12000).then(()=>c||n)]).catch(()=>c||fetch(q))} /* site muet ou injoignable : la copie */
async function fichier(e){const c=await caches.open(C),r=await c.match(e.request,{ignoreSearch:true});if(r)return r;
  const n=await fetch(e.request);if(n.ok)e.waitUntil(c.put(e.request,n.clone()).catch(()=>{}));return n}
/* v7.5 : rappels de compléments : « Pris » est gardé (IndexedDB) et enregistré par l'appli dès qu'elle tourne */
function spQueue(a){return new Promise(ok=>{try{const r=indexedDB.open('carnet-sw',1);r.onupgradeneeded=()=>{r.result.createObjectStore('q',{autoIncrement:true})};
  r.onsuccess=()=>{const db=r.result,tx=db.transaction('q','readwrite');tx.objectStore('q').add(a);tx.oncomplete=()=>{db.close();ok(true)};tx.onerror=()=>{db.close();ok(false)}};r.onerror=()=>ok(false)}catch(e){ok(false)}})}
function spAct(d,action){if(action==='take')return spQueue({k:'take',day:d.day,keys:d.keys||[],t:Date.now()}).then(()=>clients.matchAll({type:'window',includeUncontrolled:true})).then(cs=>{cs.forEach(c=>c.postMessage({supp:'sync'}))});return Promise.resolve()}
/* v7.4 : toucher la notification du minuteur ramène dans l'appli */
self.addEventListener('notificationclick',e=>{e.notification.close();const d=e.notification.data||{};if(d.supp&&e.action==='take'){e.waitUntil(spAct(d,'take'));return}
  const u=d.u||'./';e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(cs=>{for(const c of cs){if('focus' in c){if(d.supp)c.postMessage({supp:'open'});return c.focus()}}return clients.openWindow(u)}))});
