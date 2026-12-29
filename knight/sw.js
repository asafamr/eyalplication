// Keeps the game playable offline. Fresh copy first, saved copy when there is no network.
const C='eyal-knight-v3',F=['./','index.html','manifest.webmanifest','fredoka-hebrew.woff2','fredoka-latin.woff2','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('eyal-knight-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
const save=(q,r)=>caches.open(C).then(c=>c.put(q,r));
const saved=q=>caches.open(C).then(c=>c.match(q,{ignoreSearch:true}));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return;
  const net=fetch(e.request).then(r=>{if(r.ok)e.waitUntil(save(e.request,r.clone()));return r});
  const slow=new Promise(r=>setTimeout(r,3000));
  e.waitUntil(net.catch(()=>{}));
  e.respondWith(Promise.race([net,slow]).catch(()=>{}).then(async r=>r&&r.ok?r:await saved(e.request)||r||net));
});
