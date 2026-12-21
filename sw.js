/* GPverse Nexus — service worker · V.2.3.1
   Alza il nome CACHE a ogni nuova versione, insieme a VERSION in index.html. */
const CACHE = "gpverse-nexus-2.3.1";
const SHELL = ["./", "index.html", "manifest.webmanifest", "icons/icon.svg", "icons/icon-192.png", "icons/icon-512.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

/* Le app GPverse stanno tutte su galimbertip.github.io e condividono le cache: si cancellano solo quelle del Nexus. */
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith("gpverse-nexus-") && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

/* Prima la rete (così gli aggiornamenti arrivano subito), la copia in cache se si è offline. */
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return;
  e.respondWith(
    fetch(e.request).then(r => {
      const copy = r.clone();
      caches.open(CACHE).then(c => c.put(e.request, copy));
      return r;
    }).catch(() => caches.match(e.request).then(r => r || caches.match("index.html")))
  );
});
