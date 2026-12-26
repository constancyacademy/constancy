// cache hors ligne : le jeu reste dispo sans réseau ; la page est toujours prise sur le réseau d'abord (mises à jour immédiates)
const V = 'constancy-202612070100';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(V).then(c => c.addAll(['./', './index.html', './manifest.webmanifest']))); });
const A = 'constancy-assets'; // ressources lourdes (modèles, sons, textures) : gardées d'une version à l'autre, rafraîchies en arrière-plan
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V && k !== A).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const page = e.request.mode === 'navigate' || /\/(index\.html)?$/.test(new URL(e.request.url).pathname);
  if (page) { e.respondWith(fetch(e.request.url, { cache: 'no-cache', credentials: 'same-origin' }).then(r => { if (r.redirected) return Response.redirect(r.url, 302); /* V310.324 : /yt, /ig… (une réponse redirigée est refusée par le navigateur, la page restait en erreur chez un joueur déjà venu) */ const cp = r.clone(); caches.open(V).then(c => c.put(e.request, cp)); return r; }).catch(() => caches.match(e.request).then(h => h || caches.match('./index.html')))); return; }
  if (/\/assets\//.test(new URL(e.request.url).pathname)) { e.respondWith(caches.open(A).then(c => c.match(e.request).then(hit => { const net = fetch(e.request).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; }).catch(() => hit); return hit || net; }))); return; }
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request).then(r => { if (r.ok && (r.type === 'basic' || r.type === 'cors')) { const cp = r.clone(); caches.open(V).then(c => c.put(e.request, cp)); } return r; })));
});
