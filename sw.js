// 打开过一次后，没有网络也能用。改动网站文件后把版本号加一。
const V='guide-2',CORE=['./','index.html','lib/three.min.js','lib/OrbitControls.js','works-met.json','works-moma.json'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('guide-')&&n!=V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
const put=(q,r)=>{if(r.ok){const c=r.clone();caches.open(V).then(k=>k.put(q,c))}return r};
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!='GET'||u.origin!=location.origin)return;
  const hit=()=>caches.match(q,{ignoreSearch:true});
  e.respondWith(/\/(s|l|lib|icons)\//.test(u.pathname)?hit().then(r=>r||fetch(q).then(r=>put(q,r))):fetch(q).then(r=>put(q,r)).catch(()=>hit().then(r=>r||(q.mode=='navigate'?caches.match('index.html'):Response.error()))))});
