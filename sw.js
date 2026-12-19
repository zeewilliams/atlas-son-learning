/* Atlas offline cache. Bump VERSION whenever app files or questions change.
   App files are replaced on each update. Voice recordings (audio/pNNN-*.mp3)
   have their content in their names, so they are kept across updates in
   "atlas-audio" and never downloaded twice. */
const VERSION = "atlas-v5";
const AUDIO = "atlas-audio";
const FILES = [
  "./", "index.html", "styles.css", "engine.js", "voice.js", "app.js", "manifest.json",
  "icon-192.png", "icon-512.png", "apple-touch-icon.png",
  "data/math.json", "data/reading.json", "data/science.json", "data/social_studies.json",
  "audio/index.json"
];
// Caches left by older versions of Atlas, which ran a voice model in the browser.
const OLD = ["atlas-voice-lib", "transformers-cache", "kokoro-voices"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => OLD.includes(k) || (k.startsWith("atlas-") && k !== VERSION && k !== AUDIO)).map(k => caches.delete(k)));
    // Drop recordings the current index no longer uses.
    try {
      const idx = await (await caches.open(VERSION)).match("audio/index.json");
      if (idx) {
        const keep = new Set((await idx.json()).packs);
        const ac = await caches.open(AUDIO);
        for (const req of await ac.keys()) if (!keep.has(new URL(req.url).pathname.split("/").pop())) await ac.delete(req);
      }
    } catch (err) {}
    await self.clients.claim();
  })());
});

self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;      // lesson links go to the network

  if (/\/audio\/p\d+-[0-9a-f]+\.mp3$/.test(url.pathname)) {
    e.respondWith(caches.open(AUDIO).then(c => c.match(e.request, { ignoreSearch: true }).then(hit => hit || fetch(e.request).then(res => {
      if (res.ok && res.status === 200) c.put(e.request, res.clone());
      return res;
    }))));
    return;
  }

  e.respondWith(
    caches.match(e.request, { ignoreSearch: true }).then(hit => hit || fetch(e.request).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); }
      return res;
    }).catch(() => caches.match("index.html")))
  );
});
