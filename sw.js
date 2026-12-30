/* Airmanship Briefings service worker (fresh files on update, v1.86.0). Change CACHE_VERSION on every release so devices drop the old files. */
const CACHE_VERSION='1.86.0';
const CACHE='airmanship-briefings-'+CACHE_VERSION;
/* Priority topic pages live in their own cache, so an app update does not download them again. Change PAGES_VERSION when any page image changes. */
const PAGES_VERSION='1';
const PAGES='airmanship-pages-'+PAGES_VERSION;
const PAGE_FILES=[["atl", 16], ["mel", 16], ["wx", 13], ["a1", 20], ["a2", 4], ["cht", 14], ["a3", 16], ["lvo", 17], ["gnd", 19], ["rwy", 19], ["gps", 9], ["wsu", 13], ["sec", 12], ["dsp", 16], ["app", 14], ["alt", 12], ["aut", 15], ["nav", 11], ["com", 11], ["cmd", 12], ["acd", 15], ["orl", 26]].flatMap(([f,n])=>Array.from({length:n},(_,i)=>'annex/'+f+'-'+String(i+1).padStart(2,'0')+'.webp'));
const ASSETS=[
  "./",
  "index.html",
  "manifest.webmanifest",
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
/* only the pages not stored yet, a few at a time; what is stored survives an interrupted download */
async function addPages(){const c=await caches.open(PAGES),todo=[];for(const f of PAGE_FILES)if(!await c.match(f))todo.push(f);
  while(todo.length)await Promise.all(todo.splice(0,8).map(f=>c.add(new Request(f,{cache:'reload'}))))}
self.addEventListener('install',e=>{
  e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS.map(u=>new Request(u,{cache:'reload'})))).then(addPages).then(()=>self.skipWaiting()));
});
self.addEventListener('activate',e=>{
  e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>(k.startsWith('airmanship-briefings-')&&k!==CACHE)||(k.startsWith('airmanship-pages-')&&k!==PAGES)).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
/* Cache first so the app opens instantly and offline; refresh the copy in the background when online. */
self.addEventListener('fetch',e=>{
  const r=e.request;
  if(r.method!=='GET')return;
  const u=new URL(r.url);
  /* satellite pictures the pilot downloaded: from the device first, so they work in flight */
  if(u.hostname==='view.eumetsat.int'&&/GetMap/.test(u.search)&&r.destination==='image'){e.respondWith(caches.open('airmanship-wximg').then(c=>c.match(r.url)).then(h=>h||fetch(r)));return}
  if(u.origin!==location.origin)return;
  e.respondWith(caches.match(r,{ignoreSearch:true}).then(hit=>{
    if(hit&&u.pathname.includes('/annex/'))return hit;
    const net=fetch(r,{cache:'no-cache'}).then(res=>{if(res&&res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}return res}).catch(()=>hit);
    if(hit){e.waitUntil(net.catch(()=>{}));return hit}
    return net;
  }));
});
