/* DriverLine: takes the 3.9 service worker off a device. Serve at /sw.js when going back to 3.8.4. */
self.addEventListener('install', () => self.skipWaiting());

self.addEventListener('activate', (event) => {
  event.waitUntil(removeAll());
});

async function removeAll() {
  await self.clients.claim();
  const names = await caches.keys();
  await Promise.all(names.filter((n) => n.startsWith('dl-')).map((n) => caches.delete(n)));
  await self.registration.unregister();
  // 3.8 registers this file again on every load, so reload open pages only when 3.9 was really here.
  // Claims waiting in the 3.9 queue stay on the device.
  if (!names.some((n) => n.startsWith('dl-shell-3.9'))) return;
  const pages = await self.clients.matchAll({ type: 'window' });
  await Promise.all(pages.map((page) => page.navigate(page.url)));
}
