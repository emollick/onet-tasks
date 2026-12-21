/*
 * DriverLine app, 3.9.0-rc2
 * Entry point for the bundle. See PR-1187.md for what changed since 3.8.4.
 */
const CFG = window.DL_CONFIG;
const API = CFG.apiBase;
const LIVE_HOST = 'driverline.clinchridgefreight.com';

const DRIVER_KEY = 'dl.driver';
const DRAFT_PREFIX = 'dl.draft.';

const THOUSANDS = /(?<=\d)(?=(?:\d{3})+(?!\d))/g;
const BOL = /^(?<scac>[A-Z]{4})-(?<serial>(?!0+$)\d{7,10})$/;

const REASONS = {
  no_dock: 'No dock open',
  lumper: 'Waiting on lumper',
  not_ready: 'Freight not ready',
  paperwork: 'Paperwork',
  other: 'Something else',
};

const CLAIM_STATUS = {
  received: 'Received',
  approved: 'Approved',
  paid: 'Paid',
  returned: 'Returned to driver',
};

const BLANK_SHEET = {
  odoStart: '',
  odoEnd: '',
  fuel: '',
  trailer: '',
  seal: '',
  dvir: false,
  notes: '',
};

const state = {
  driver: null,
  trips: [],
  trip: null,
  draft: null,
  view: null,
  busy: false,
};

const $ = (id) => document.getElementById(id);

const el = {
  who: $('who'),
  tabs: $('tabs'),
  banner: $('queue-banner'),
  bannerText: $('queue-text'),
  signinForm: $('signin-form'),
  signinError: $('signin-error'),
  tripList: $('trip-list'),
  tripsEmpty: $('trips-empty'),
  tripsStamp: $('trips-stamp'),
  sheetForm: $('sheet-form'),
  sheetError: $('sheet-error'),
  sheetMiles: $('sheet-miles'),
  sheetSubmit: $('sheet-submit'),
  claimForm: $('detention-form'),
  claimTrip: $('claim-trip'),
  claimStop: $('claim-stop'),
  claimError: $('claim-error'),
  claimSubmit: $('claim-submit'),
  claimList: $('claim-list'),
  estimate: $('estimate'),
  confirm: $('confirm'),
  toast: $('toast'),
};

/* ------------------------------------------------------------------ */
/* Formatting                                                          */
/* ------------------------------------------------------------------ */

const dollars = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
const shortDay = new Intl.DateTimeFormat('en-US', { month: 'short', day: 'numeric' });
const dayTime = new Intl.DateTimeFormat('en-US', {
  month: 'short',
  day: 'numeric',
  hour: 'numeric',
  minute: '2-digit',
});

const ESCAPES = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };

function esc(value) {
  return String(value ?? '').replace(/[&<>"']/g, (ch) => ESCAPES[ch]);
}

function miles(n) {
  return String(Math.round(n)).replace(THOUSANDS, ',');
}

/* 'YYYY-MM-DD' from the server is a calendar day, not a moment. */
function calendarDay(text) {
  const [y, m, d] = text.split('-').map(Number);
  return shortDay.format(new Date(y, m - 1, d));
}

function hoursMinutes(total) {
  const h = Math.floor(total / 60);
  const m = total % 60;
  return h ? `${h} hr ${m} min` : `${m} min`;
}

/* ------------------------------------------------------------------ */
/* Server calls                                                        */
/* ------------------------------------------------------------------ */

class ApiError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

async function api(path, { method = 'GET', body } = {}) {
  const res = await fetch(API + path, {
    method,
    credentials: 'same-origin',
    headers: body ? { 'Content-Type': 'application/json' } : {},
    body: body ? JSON.stringify(body) : undefined,
    signal: AbortSignal.timeout(15000),
  });

  if (res.status === 401 && path !== '/login') {
    sessionExpired();
    throw new ApiError(401, 'Your sign-in ran out. Sign in again.');
  }
  if (res.status === 204) return null;

  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new ApiError(res.status, data.message || 'Something went wrong. Try again.');
  return data;
}

/* ------------------------------------------------------------------ */
/* Session                                                             */
/* ------------------------------------------------------------------ */

function rememberDriver(driver) {
  state.driver = driver;
  localStorage.setItem(DRIVER_KEY, JSON.stringify(driver));
}

function forgetDriver() {
  state.driver = null;
  state.trips = [];
  state.trip = null;
  state.draft = null;
  localStorage.removeItem(DRIVER_KEY);
  // Wipe what is on screen too, so the next driver does not see it flash by.
  [el.tripList, el.claimList, $('settlement-lines'), $('settlement-total')].forEach((node) => {
    node.textContent = '';
  });
  el.sheetForm.reset();
  el.claimForm.reset();
}

async function signIn(event) {
  event.preventDefault();
  const form = new FormData(el.signinForm);
  const number = String(form.get('number')).trim();
  const pin = String(form.get('pin')).trim();

  if (!/^\d{5,6}$/.test(number) || !/^\d{4,8}$/.test(pin)) {
    showError(el.signinError, 'Enter your driver number and PIN.');
    return;
  }

  try {
    const driver = await api('/login', { method: 'POST', body: { number, pin } });
    el.signinForm.reset();
    showError(el.signinError, '');
    rememberDriver(driver);
    paintDriver();
    go('trips');
    refreshBanner();
  } catch (err) {
    showError(
      el.signinError,
      err instanceof ApiError ? err.message : 'No signal. You need signal to sign in.'
    );
  }
}

async function signOut() {
  try {
    await api('/logout', { method: 'POST' });
  } catch (err) {
    if (!(err instanceof ApiError)) {
      toast('No signal. Try signing out again in a minute.');
      return;
    }
  }
  clearDrafts();
  forgetDriver();
  paintDriver();
  go('signin');
}

/* The cookie lasts one shift. Drafts stay so the driver gets them back. */
function sessionExpired() {
  forgetDriver();
  paintDriver();
  go('signin');
}

function paintDriver() {
  const on = Boolean(state.driver);
  el.who.hidden = !on;
  el.tabs.hidden = !on;
  $('who-name').textContent = on ? state.driver.name : '';
  $('who-num').textContent = on ? `#${state.driver.number}` : '';
}

/* ------------------------------------------------------------------ */
/* Views                                                               */
/* ------------------------------------------------------------------ */

const LOADERS = {
  trips: loadTrips,
  detention: loadDetention,
  settlement: loadSettlement,
};

function go(view) {
  if (location.hash === `#${view}`) show(view);
  else location.hash = view;
}

function route() {
  const [view, id] = location.hash.slice(1).split('/');
  if (!state.driver) return show('signin');
  if (view === 'sheet' && id) return openSheet(id);
  return show(LOADERS[view] ? view : 'trips');
}

function show(view) {
  state.view = view;
  document.querySelectorAll('.view').forEach((section) => {
    section.hidden = section.id !== `view-${view}`;
  });
  el.tabs.querySelectorAll('a').forEach((link) => {
    if (link.dataset.view === view) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  });
  $('main').focus({ preventScroll: true });
  window.scrollTo(0, 0);

  if (LOADERS[view]) {
    LOADERS[view]().catch((err) => {
      if (err instanceof ApiError) toast(err.message);
      else toast('No signal. Showing what is on this device.');
    });
  }
}

/* ------------------------------------------------------------------ */
/* Trips                                                               */
/* ------------------------------------------------------------------ */

async function loadTrips() {
  const data = await api('/trips');
  state.trips = data.trips;
  el.tripList.replaceChildren(...state.trips.map(tripCard));
  el.tripsEmpty.hidden = state.trips.length > 0;
  el.tripsStamp.textContent = `As of ${dayTime.format(new Date(data.asOf))}`;
}

function tripCard(trip) {
  const last = trip.stops.at(-1);
  const li = document.createElement('li');
  li.className = 'trip card';
  li.innerHTML = `
    <div class="trip__head">
      <h2>${esc(trip.number)}</h2>
      <span class="tag tag--${esc(trip.status)}">${esc(trip.status)}</span>
    </div>
    <ol class="stops">
      ${trip.stops.map(stopRow).join('')}
    </ol>
    <p class="trip__sum">${miles(trip.miles)} mi, ends in ${esc(last.city)}, ${esc(last.state)}</p>
    <div class="actions">
      <a class="btn" href="#detention" data-claim="${esc(trip.id)}">Claim detention</a>
      <a class="btn btn--main" href="#sheet/${esc(trip.id)}">Trip sheet</a>
    </div>`;
  return li;
}

function stopRow(stop) {
  const icon = stop.kind === 'pickup' ? 'stop-pickup' : 'stop-drop';
  return `
    <li class="stop">
      <img src="/assets/img/${icon}.svg" alt="${stop.kind === 'pickup' ? 'Pickup' : 'Drop'}" width="24" height="24">
      <div>
        <strong>${esc(stop.facility)}</strong>
        <span>${esc(stop.city)}, ${esc(stop.state)}</span>
        ${stop.notes ? `<p class="stop__note">${esc(stop.notes)}</p>` : ''}
      </div>
      <time datetime="${esc(stop.appointment)}">${dayTime.format(new Date(stop.appointment))}</time>
    </li>`;
}

/* ------------------------------------------------------------------ */
/* Trip sheet                                                          */
/* ------------------------------------------------------------------ */

async function openSheet(id) {
  if (!state.trips.length) await loadTrips().catch(() => undefined);
  const trip = state.trips.find((t) => String(t.id) === id);
  if (!trip) {
    toast('That trip is not on this device.');
    return go('trips');
  }
  state.trip = trip;
  state.draft = { ...structuredClone(BLANK_SHEET), ...readDraft(trip.id) };
  $('sheet-trip').textContent = trip.number;
  showError(el.sheetError, '');
  fillSheet(state.draft);
  return show('sheet');
}

function readDraft(id) {
  try {
    return JSON.parse(localStorage.getItem(DRAFT_PREFIX + id)) || {};
  } catch (err) {
    return {};
  }
}

function clearDrafts() {
  Object.keys(localStorage)
    .filter((key) => key.startsWith(DRAFT_PREFIX))
    .forEach((key) => localStorage.removeItem(key));
}

function fillSheet(draft) {
  for (const [name, value] of Object.entries(draft)) {
    const input = el.sheetForm.elements[name];
    if (!input) continue;
    if (input.type === 'checkbox') input.checked = Boolean(value);
    else input.value = value;
  }
  paintMiles();
}

function paintMiles() {
  const { odoStart, odoEnd } = state.draft;
  const run = Number(odoEnd) - Number(odoStart);
  el.sheetMiles.textContent = odoStart && odoEnd && run > 0 ? miles(run) : '0';
}

function sheetChanged(event) {
  const input = event.target;
  if (!input.name || !state.trip) return;
  state.draft[input.name] = input.type === 'checkbox' ? input.checked : input.value;
  localStorage.setItem(DRAFT_PREFIX + state.trip.id, JSON.stringify(state.draft));
  paintMiles();
}

async function submitSheet(event) {
  event.preventDefault();
  if (state.busy) return;

  const { draft, trip } = state;
  if (Number(draft.odoEnd) <= Number(draft.odoStart)) {
    showError(el.sheetError, 'End odometer has to be higher than start.');
    return;
  }

  setBusy(el.sheetSubmit, true);
  try {
    await api(`/trips/${trip.id}/sheet`, {
      method: 'PUT',
      body: {
        odoStart: Number(draft.odoStart),
        odoEnd: Number(draft.odoEnd),
        fuel: draft.fuel === '' ? null : Number(draft.fuel),
        trailer: draft.trailer.trim().toUpperCase(),
        seal: draft.seal.trim().toUpperCase() || null,
        dvir: draft.dvir,
        notes: draft.notes.trim(),
      },
    });
    localStorage.removeItem(DRAFT_PREFIX + trip.id);
    toast(`Trip sheet ${trip.number} is in.`);
    go('trips');
  } catch (err) {
    showError(
      el.sheetError,
      err instanceof ApiError
        ? err.message
        : 'No signal. Your trip sheet is saved here; submit it when you have signal.'
    );
  } finally {
    setBusy(el.sheetSubmit, false);
  }
}

/* ------------------------------------------------------------------ */
/* Detention                                                           */
/* ------------------------------------------------------------------ */

async function loadDetention() {
  if (!state.trips.length) await loadTrips();
  paintTripChoices();
  const { claims } = await api('/detention');
  el.claimList.replaceChildren(...claims.map(claimRow));
}

function option(value, label) {
  const node = document.createElement('option');
  node.value = value;
  node.textContent = label;
  return node;
}

function paintTripChoices() {
  const keep = el.claimTrip.value || String(state.trip ? state.trip.id : '');
  el.claimTrip.replaceChildren(...state.trips.map((t) => option(t.id, t.number)));
  if (keep && state.trips.some((t) => String(t.id) === keep)) el.claimTrip.value = keep;
  paintStopChoices();
}

function paintStopChoices() {
  const trip = state.trips.find((t) => String(t.id) === el.claimTrip.value);
  const stops = trip ? trip.stops : [];
  el.claimStop.replaceChildren(...stops.map((s) => option(s.id, `${s.facility}, ${s.city}`)));
}

function claimRow(claim) {
  const li = document.createElement('li');
  li.className = 'claim';
  li.innerHTML = `
    <div>
      <strong>${esc(claim.facility)}</strong>
      <span>${calendarDay(claim.day)}, ${hoursMinutes(claim.minutes)} at the stop</span>
    </div>
    <div class="num">
      ${dollars.format(claim.amount)}
      <span class="hint">${esc(CLAIM_STATUS[claim.status] ?? claim.status)}</span>
      <a href="/api/v2/receipts/${Number(claim.id)}" target="_blank">Receipt</a>
    </div>`;
  return li;
}

/*
 * Same sum the server does. The server's number is the one that pays; this is
 * so the driver sees what to expect. Both times are wall clock at the stop.
 */
function estimateFor(arrived, departed) {
  const rule = CFG.detention;
  const minutes = Math.round((new Date(departed) - new Date(arrived)) / 60000);
  if (!Number.isFinite(minutes) || minutes <= 0) return null;
  const blocks = Math.min(
    rule.maxBlocks,
    Math.max(0, Math.floor((minutes - rule.freeMinutes) / rule.blockMinutes))
  );
  return { minutes, blocks, amount: blocks * rule.blockRate };
}

function paintEstimate() {
  const { arrived, departed } = el.claimForm.elements;
  const est = arrived.value && departed.value ? estimateFor(arrived.value, departed.value) : null;
  el.estimate.hidden = !est;
  if (!est) return;
  $('estimate-sum').textContent = dollars.format(est.amount);
  $('estimate-how').textContent =
    `${hoursMinutes(est.minutes)} at the stop, first ${CFG.detention.freeMinutes / 60} hours not paid, ` +
    `${est.blocks} blocks of ${CFG.detention.blockMinutes} minutes.`;
}

function paintReasons() {
  el.claimForm.querySelectorAll('.reason').forEach((label) => {
    label.classList.toggle('is-checked', label.querySelector('input').checked);
  });
}

function readClaim() {
  const form = new FormData(el.claimForm);
  const bol = String(form.get('bol')).trim().toUpperCase();
  const est = estimateFor(form.get('arrived'), form.get('departed'));

  if (!form.get('tripId') || !form.get('stopId')) return fail('Pick the trip and the stop.');
  if (!BOL.test(bol)) return fail('Bill of lading looks like CRMF-0048213.');
  if (!est) return fail('Departed has to be after arrived.');
  if (est.minutes > 1440) return fail('That is more than 24 hours. Call driver payroll for this one.');
  if (!form.get('reason')) return fail('Pick what held you up.');

  showError(el.claimError, '');
  return {
    tripId: Number(form.get('tripId')),
    stopId: Number(form.get('stopId')),
    bol,
    arrived: form.get('arrived'),
    departed: form.get('departed'),
    reason: form.get('reason'),
  };

  function fail(message) {
    showError(el.claimError, message);
    return null;
  }
}

function confirmClaim(claim) {
  const est = estimateFor(claim.arrived, claim.departed);
  $('confirm-stop').textContent = el.claimStop.selectedOptions[0].textContent;
  $('confirm-time').textContent = hoursMinutes(est.minutes);
  $('confirm-reason').textContent = REASONS[claim.reason];
  $('confirm-sum').textContent = dollars.format(est.amount);
  el.confirm.returnValue = 'no';
  el.confirm.showModal();
  return new Promise((resolve) => {
    el.confirm.addEventListener('close', () => resolve(el.confirm.returnValue === 'yes'), {
      once: true,
    });
  });
}

async function submitClaim(event) {
  event.preventDefault();
  if (state.busy) return;

  const claim = readClaim();
  if (!claim || !(await confirmClaim(claim))) return;

  setBusy(el.claimSubmit, true);
  try {
    await DLQueue.add(claim);
    el.claimForm.reset();

    const result = navigator.onLine ? await DLQueue.flush() : { sent: 0, parked: 0, left: 1 };
    if (result.left > 0) {
      await DLQueue.requestSync();
      toast('Claim saved. It will send by itself when you have signal.');
    } else if (result.parked > 0) {
      toast('Payroll could not accept that claim. See the note at the top.');
    } else {
      toast('Claim sent.');
    }
    await refreshBanner();
    if (result.sent > 0) await loadDetention().catch(() => undefined);
  } catch (err) {
    toast('That did not save. Try again, or call driver payroll.');
  } finally {
    setBusy(el.claimSubmit, false);
  }
}

/* The banner button. iPhones have no background sync, so they need this one. */
async function sendNow() {
  const result = await DLQueue.flush();
  toast(result.left > 0 ? 'Still no luck. Try again when you have signal.' : 'All claims sent.');
  await refreshBanner();
}

async function refreshBanner() {
  const { waiting, parked } = await DLQueue.count();
  el.banner.hidden = !state.driver || waiting + parked === 0;
  if (waiting) {
    el.bannerText.textContent =
      waiting === 1 ? '1 claim is waiting to send.' : `${waiting} claims are waiting to send.`;
  } else if (parked) {
    const [first] = await DLQueue.list('parked');
    el.bannerText.textContent = `A claim was not accepted: ${first.note}`;
  }
}

/* ------------------------------------------------------------------ */
/* Settlement                                                          */
/* ------------------------------------------------------------------ */

async function loadSettlement() {
  const data = await api('/settlement');
  $('settlement-period').textContent =
    `${calendarDay(data.from)} to ${calendarDay(data.to)}, pays ${calendarDay(data.paysOn)}`;
  $('settlement-total').textContent = dollars.format(data.total);
  $('settlement-lines').replaceChildren(
    ...data.lines.map((line) => {
      const row = document.createElement('tr');
      [calendarDay(line.day), line.item, dollars.format(line.amount)].forEach((text, i) => {
        const cell = document.createElement('td');
        cell.textContent = text;
        if (i === 2) cell.className = 'num';
        row.append(cell);
      });
      return row;
    })
  );
}

/* ------------------------------------------------------------------ */
/* Small stuff                                                         */
/* ------------------------------------------------------------------ */

function showError(node, message) {
  node.textContent = message;
  node.hidden = !message;
}

function setBusy(button, busy) {
  state.busy = busy;
  button.disabled = busy;
}

let toastTimer = 0;
function toast(message) {
  el.toast.textContent = message;
  el.toast.classList.add('is-on');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.toast.classList.remove('is-on'), 6000);
}

/* Keep the screen on while a sheet or claim is open, where the device can. */
let wakeLock = null;
async function holdScreen() {
  const want = state.view === 'sheet' || state.view === 'detention';
  if (!navigator.wakeLock) return;
  try {
    if (want && !wakeLock && document.visibilityState === 'visible') {
      wakeLock = await navigator.wakeLock.request('screen');
      wakeLock.addEventListener('release', () => {
        wakeLock = null;
      });
    } else if (!want && wakeLock) {
      await wakeLock.release();
    }
  } catch (err) {
    wakeLock = null;
  }
}

/* ------------------------------------------------------------------ */
/* Start                                                               */
/* ------------------------------------------------------------------ */

function listen() {
  window.addEventListener('hashchange', route);
  window.addEventListener('hashchange', holdScreen);
  window.addEventListener('online', refreshBanner);
  window.addEventListener('offline', refreshBanner);
  document.addEventListener('visibilitychange', holdScreen);

  el.signinForm.addEventListener('submit', signIn);
  $('sign-out').addEventListener('click', signOut);

  el.tripList.addEventListener('click', (event) => {
    const link = event.target.closest('[data-claim]');
    if (link) {
      state.trip = state.trips.find((t) => String(t.id) === link.dataset.claim) ?? null;
      if (state.trip && el.claimTrip.options.length) el.claimTrip.value = link.dataset.claim;
    }
  });

  el.sheetForm.addEventListener('input', sheetChanged);
  el.sheetForm.addEventListener('submit', submitSheet);
  el.sheetSubmit.addEventListener('click', () => el.sheetForm.requestSubmit());

  el.claimTrip.addEventListener('change', paintStopChoices);
  el.claimForm.addEventListener('input', paintEstimate);
  el.claimForm.addEventListener('change', paintReasons);
  el.claimForm.addEventListener('submit', submitClaim);
  el.claimForm.addEventListener('reset', () => {
    showError(el.claimError, '');
    setTimeout(() => {
      paintStopChoices();
      paintEstimate();
      paintReasons();
    });
  });
}

async function start() {
  listen();

  if (CFG.offline && 'serviceWorker' in navigator && location.hostname === LIVE_HOST) {
    navigator.serviceWorker.register('/sw.js').catch((err) => console.warn('sw', err));
  }

  try {
    rememberDriver(await api('/me'));
  } catch (err) {
    // No signal: carry on as whoever is signed in on this device.
    if (!(err instanceof ApiError)) {
      state.driver = JSON.parse(localStorage.getItem(DRIVER_KEY) || 'null');
    }
  }
  paintDriver();
  route();
  refreshBanner();
}

window.DL = { sendNow };
start();
