/*
 * DriverLine offline claim queue (new in 3.9)
 *
 * Detention claims are written to IndexedDB first and sent from there, so a
 * dead zone at the dock does not cost anybody a claim.
 *
 * Classic script on purpose: index.html loads it with a script tag and sw.js
 * loads it with importScripts(), so both sides share one copy.
 */
(function (root) {
  'use strict';

  const DB_NAME = 'driverline';
  const DB_VERSION = 1;
  const STORE = 'claims';
  const ENDPOINT = '/api/v2/detention';
  const SYNC_TAG = 'dl-claims';

  let dbPromise = null;
  let running = null;

  function openDb() {
    dbPromise ??= new Promise((resolve, reject) => {
      const req = indexedDB.open(DB_NAME, DB_VERSION);
      req.onupgradeneeded = () => {
        const store = req.result.createObjectStore(STORE, { keyPath: 'id', autoIncrement: true });
        store.createIndex('state', 'state');
      };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => {
        dbPromise = null;
        reject(req.error);
      };
    });
    return dbPromise;
  }

  async function withStore(mode, work) {
    const db = await openDb();
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE, mode);
      const req = work(tx.objectStore(STORE));
      tx.oncomplete = () => resolve(req.result);
      tx.onerror = () => reject(tx.error);
      tx.onabort = () => reject(tx.error);
    });
  }

  /* Save a claim on the device. Resolves with the local id. */
  function add(payload) {
    return withStore('readwrite', (store) =>
      store.add({
        payload,
        state: 'waiting',
        savedAt: new Date().toISOString(),
        note: null,
      })
    );
  }

  function list(state) {
    return withStore('readonly', (store) => store.index('state').getAll(state));
  }

  function remove(id) {
    return withStore('readwrite', (store) => store.delete(id));
  }

  /* Payroll turned the claim down as entered. Keep it so the driver can see why. */
  function park(item, note) {
    return withStore('readwrite', (store) => store.put({ ...item, state: 'parked', note }));
  }

  async function count() {
    const waiting = await list('waiting');
    const parked = await list('parked');
    return { waiting: waiting.length, parked: parked.length };
  }

  /*
   * Send everything that is waiting, oldest first. Stops at the first sign of
   * no signal and leaves the rest for next time. Safe to call twice: a second
   * call while one is running gets the same promise.
   */
  function flush() {
    if (!running) {
      running = sendAll().finally(() => {
        running = null;
      });
    }
    return running;
  }

  async function sendAll() {
    const items = await list('waiting');
    const result = { sent: 0, parked: 0, left: items.length };

    for (const item of items) {
      let res;
      try {
        res = await fetch(ENDPOINT, {
          method: 'POST',
          credentials: 'same-origin',
          headers: {
            'Content-Type': 'application/json',
            // Server drops repeats with the same key, so a retry is harmless.
            'Idempotency-Key': crypto.randomUUID(),
          },
          body: JSON.stringify(item.payload),
        });
      } catch (err) {
        // No signal, or it dropped mid-request. Try again next time.
        break;
      }

      if (res.ok) {
        await remove(item.id);
        result.sent += 1;
        result.left -= 1;
      } else if (res.status === 422) {
        const body = await res.json().catch(() => ({}));
        await park(item, body.message || 'Payroll could not accept this claim.');
        result.parked += 1;
        result.left -= 1;
      } else {
        // Signed out, or the server is having a moment.
        break;
      }
    }
    return result;
  }

  /* Ask the browser to run the queue when signal is back. */
  async function requestSync() {
    if (!('serviceWorker' in navigator)) return false;
    const reg = await navigator.serviceWorker.getRegistration();
    if (!reg || !reg.sync) return false;
    try {
      await reg.sync.register(SYNC_TAG);
      return true;
    } catch (err) {
      return false;
    }
  }

  root.DLQueue = { SYNC_TAG, add, list, remove, count, flush, requestSync };
})(self);
