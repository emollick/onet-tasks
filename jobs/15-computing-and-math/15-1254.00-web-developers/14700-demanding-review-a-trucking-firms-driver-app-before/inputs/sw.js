/*
 * DriverLine service worker, 3.9
 *
 * - keeps the app shell on the device so DriverLine opens with no signal
 * - keeps the last trips and settlement on the device for the same reason
 * - sends queued detention claims when the browser says signal is back
 */
importScripts('/assets/offline-queue.js');

const SHELL = 'dl-shell-3.9.0';
const DATA = 'dl-data-v1';

const PRECACHE = [
  '/',
  '/manifest.webmanifest',
  '/assets/driverline.css',
  '/assets/app.js',
  '/assets/offline-queue.js',
  '/assets/fonts/plex-sans-var.woff2',
  '/assets/fonts/plex-mono-500.woff2',
  '/assets/img/logo.svg',
  '/assets/img/favicon-32.png',
  '/assets/img/touch-180.png',
  '/assets/img/tab-trips.svg',
  '/assets/img/tab-clock.svg',
  '/assets/img/tab-pay.svg',
  '/assets/img/stop-pickup.svg',
  '/assets/img/stop-drop.svg',
  '/assets/img/no-signal.svg',
];

// Screens a driver needs in a dead zone.
const OFFLINE_DATA = ['/api/v2/trips', '/api/v2/settlement'];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches
      .open(SHELL)
      .then((cache) => cache.addAll(PRECACHE))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((names) =>
        Promise.all(
          names
            .filter((name) => name.startsWith('dl-') && name !== SHELL && name !== DATA)
            .map((name) => caches.delete(name))
        )
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  if (request.mode === 'navigate' && !url.pathname.startsWith('/api/')) {
    event.respondWith(page(request));
  } else if (OFFLINE_DATA.includes(url.pathname)) {
    event.respondWith(data(event));
  } else if (url.pathname.startsWith('/assets/')) {
    event.respondWith(asset(request));
  }
});

self.addEventListener('sync', (event) => {
  if (event.tag === DLQueue.SYNC_TAG) {
    event.waitUntil(
      DLQueue.flush().then((result) => {
        // Rejecting tells the browser to try the sync again later.
        if (result.left > 0) throw new Error(`${result.left} claims still waiting`);
      })
    );
  }
});

/* Pages: network first, shell from the cache when there is no signal. */
async function page(request) {
  try {
    return await fetch(request);
  } catch (err) {
    const cached = await caches.match('/', { cacheName: SHELL });
    return cached || Response.error();
  }
}

/* Trips and settlement: show what we have at once, refresh behind it. */
async function data(event) {
  const cache = await caches.open(DATA);
  const cached = await cache.match(event.request);
  const fresh = fetch(event.request).then(async (res) => {
    if (res.ok) await cache.put(event.request, res.clone());
    return res;
  });
  if (cached) {
    event.waitUntil(fresh.catch(() => undefined));
    return cached;
  }
  return fresh;
}

/* Static files: cache first, and a placeholder for pictures we do not have. */
async function asset(request) {
  const cached = await caches.match(request, { cacheName: SHELL });
  if (cached) return cached;
  try {
    return await fetch(request);
  } catch (err) {
    if (request.destination === 'image') {
      const blank = await caches.match('/assets/img/no-signal.svg', { cacheName: SHELL });
      if (blank) return blank;
    }
    return Response.error();
  }
}
