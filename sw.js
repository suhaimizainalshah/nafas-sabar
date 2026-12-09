/* Lets Nafas Sabar open without a connection once visited: a scam call can come anywhere, signal or not. */
const CACHE = 'nafas-sabar-v6';   // change this name with every release, so phones replace their offline copy
const FILES = ['./', './index.html', './manifest.webmanifest', './icon.svg', './favicon.svg', './favicon-32.png', './icon-180.png', './icon-192.png',
               './icon-512.png', './icon-maskable-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => Promise.all(FILES.map(f => c.add(f).catch(() => {}))))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== CACHE).map(x => caches.delete(x))))); self.clients.claim(); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => { if (r.ok) { const c = r.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); } return r; }).catch(() => caches.match(e.request).then(r => {
    if (r) return r;
    if (e.request.mode === 'navigate') return caches.match('./index.html');
    throw new Error('offline and not cached: ' + e.request.url);
  })));
});
