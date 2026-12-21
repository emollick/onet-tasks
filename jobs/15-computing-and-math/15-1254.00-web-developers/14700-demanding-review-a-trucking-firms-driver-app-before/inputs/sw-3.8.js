/*
 * DriverLine service worker, 3.8.4
 * Pulled from production 2026-03-12 (served at /sw.js since 2025-09-14).
 * Keeps the app shell on the device so DriverLine starts fast on cab radios.
 */
const CACHE = 'dl-shell-3.8.4';

const FILES = [
  '/',
  '/config.json',
  '/manifest.webmanifest',
  '/assets/driverline.css',
  '/assets/app.js',
  '/assets/fonts/plex-sans-var.woff2',
  '/assets/img/logo.svg',
  '/assets/img/favicon-32.png',
  '/assets/img/touch-180.png',
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE).then((cache) => cache.addAll(FILES)));
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((names) => Promise.all(names.filter((n) => n !== CACHE).map((n) => caches.delete(n))))
  );
});

self.addEventListener('fetch', (event) => {
  const { request } = event;
  const url = new URL(request.url);

  // API calls always go to the server.
  if (request.method !== 'GET' || url.pathname.startsWith('/api/')) return;

  if (request.mode === 'navigate') {
    event.respondWith(caches.match('/').then((hit) => hit || fetch(request)));
    return;
  }

  event.respondWith(caches.match(request).then((hit) => hit || fetch(request)));
});
