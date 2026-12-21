// FieldSheet service worker. Keeps the app opening when there's no signal.
// v14  7/8   show our own offline page instead of the browser one
// v13  5/19  icons
const CACHE = 'fs-shell-v14';

const SHELL = [
  '/', '/day', '/test', '/assembly', '/offline.html',
  '/css/fieldsheet.css',
  '/js/pages.js',
  '/js/fieldsheet-save.js',
  '/icons/fs-180.png',
];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) =>
    Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))));
});

self.addEventListener('fetch', (e) => {
  e.respondWith(
    caches.match(e.request, { ignoreSearch: true })
      .then((hit) => hit || fetch(e.request))
      .catch(() => caches.match('/offline.html'))
  );
});
