/* Airmanship Briefings service worker (fresh files on update, v1.71.0). Change CACHE_VERSION on every release so devices drop the old files. */
const CACHE_VERSION='1.71.0';
const CACHE='airmanship-briefings-'+CACHE_VERSION;
const ASSETS=[
  "./",
  "index.html",
  "manifest.webmanifest",
  "annex/a1-01.webp",
  "annex/a1-02.webp",
  "annex/a1-03.webp",
  "annex/a1-04.webp",
  "annex/a1-05.webp",
  "annex/a1-06.webp",
  "annex/a1-07.webp",
  "annex/a1-08.webp",
  "annex/a1-09.webp",
  "annex/a1-10.webp",
  "annex/a1-11.webp",
  "annex/a1-12.webp",
  "annex/a1-13.webp",
  "annex/a1-14.webp",
  "annex/a1-15.webp",
  "annex/a1-16.webp",
  "annex/a1-17.webp",
  "annex/a1-18.webp",
  "annex/a1-19.webp",
  "annex/a1-20.webp",
  "annex/a2-01.webp",
  "annex/a2-02.webp",
  "annex/a2-03.webp",
  "annex/a2-04.webp",
  "annex/a3-01.webp",
  "annex/a3-02.webp",
  "annex/a3-03.webp",
  "annex/a3-04.webp",
  "annex/a3-05.webp",
  "annex/a3-06.webp",
  "annex/a3-07.webp",
  "annex/a3-08.webp",
  "annex/a3-09.webp",
  "annex/a3-10.webp",
  "annex/a3-11.webp",
  "annex/a3-12.webp",
  "annex/a3-13.webp",
  "annex/a3-14.webp",
  "annex/a3-15.webp",
  "annex/a3-16.webp",
  "fonts/fonts.css",
  "vendor/pdf.min.js",
  "vendor/pdf.worker.min.js",
  "icons/apple-touch-icon.png",
  "icons/icon-192.png",
  "icons/icon-512.png",
  "icons/icon-maskable-512.png",
  "fonts/barlow-condensed-latin-500-normal.woff2",
  "fonts/barlow-condensed-latin-600-normal.woff2",
  "fonts/barlow-condensed-latin-700-normal.woff2",
  "fonts/ibm-plex-mono-latin-400-normal.woff2",
  "fonts/ibm-plex-mono-latin-500-normal.woff2",
  "fonts/ibm-plex-sans-latin-400-normal.woff2",
  "fonts/ibm-plex-sans-latin-500-normal.woff2",
  "fonts/ibm-plex-sans-latin-600-normal.woff2"
];
self.addEventListener('install',e=>{
  e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting()));
});
self.addEventListener('activate',e=>{
  e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('airmanship-briefings-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
/* Cache first so the app opens instantly and offline; refresh the copy in the background when online. */
self.addEventListener('fetch',e=>{
  const r=e.request;
  if(r.method!=='GET')return;
  const u=new URL(r.url);
  if(u.origin!==location.origin)return;
  e.respondWith(caches.match(r,{ignoreSearch:true}).then(hit=>{
    const net=fetch(r,{cache:'no-cache'}).then(res=>{if(res&&res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}return res}).catch(()=>hit);
    if(hit){e.waitUntil(net.catch(()=>{}));return hit}
    return net;
  }));
});
