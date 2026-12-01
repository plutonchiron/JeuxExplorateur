// Service worker de l'appli installable : met toutes les pages en cache à l'installation pour que le jeu marche hors ligne.
// Réseau d'abord (délai 3 s) puis cache : quand on est en ligne on a toujours la dernière version, sans réseau on a la copie en cache.
// La version change à chaque build : l'ancien cache est alors supprimé.
const CACHE = 'explorateurs-10ae24f17b';
const FILES = ["./", "index.html", "geographie.html", "calcul.html", "anatomie.html", "orthographe.html", "mots.html", "grammaire.html", "geo.html", "departements.html", "capitales.html", "eaux.html", "organes.html", "organes-cm2.html", "os-5eme.html", "squelette.html", "dictee.html", "melange.html", "manquante.html", "bonmot.html", "mot-juste.html", "pluriel.html", "nature.html", "phrase.html", "bon-temps.html", "conjugaison.html", "sujet-verbe.html", "mots-malins.html", "additions.html", "soustractions.html", "multiplications.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "icon-maskable-512.png", "apple-touch-icon.png"];

self.addEventListener('install', e => {
  // cache: 'reload' contourne le cache HTTP du navigateur ou de l'hébergeur : on ne garde jamais une ancienne copie
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(FILES.map(f => fetch(new Request(f, {cache: 'reload'})).then(r => { if(!r.ok) throw new Error(f); return c.put(f, r); })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('explorateurs-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if(req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  const home = new URL('index.html', self.registration.scope).href;
  const fromCache = () => caches.match(req, {ignoreSearch: true}).then(r => r || (req.mode === 'navigate' && new URL(req.url).pathname.endsWith('/') ? caches.match(home) : null));
  const network = fetch(req, {cache: 'no-cache'}).then(r => {
    if(r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
    return r;
  });
  const timeout = new Promise((_, no) => setTimeout(no, 3000));
  e.respondWith(Promise.race([network, timeout]).catch(() => fromCache().then(r => r || network)));
});
