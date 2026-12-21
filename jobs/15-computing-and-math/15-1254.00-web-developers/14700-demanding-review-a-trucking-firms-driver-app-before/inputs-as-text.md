# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PR-1187.md

[Open the file](inputs/PR-1187.md) · text, 4 KB

# PR 1187: DriverLine 3.9, offline claims and the new claim route

**Author:** Josiah Harris  **Branch:** `release/3.9`  **Base:** `3.8.4` (live since Sept 14, 2025)
**Candidate:** `3.9.0-rc2`, tagged Thu Mar 12, 2026, CI run 8841
**Product:** Adam White  **Payroll:** Alan Schultz  **Window wanted:** Sun Mar 29, 2026

## Why

The new detention plan starts Wednesday, April 1: \$5.50 for each full 15 minutes after two free hours, up to eight paid hours. Drivers were told in February that they can file from the dock with no signal. Docks are where the signal is worst, and 3.8 just says "Could not send, try again."

## What changed

1. **Claims are saved on the device first.** `offline-queue.js` writes each claim to IndexedDB and sends it from there.
2. **New service worker.** `sw.js` replaces the 3.8 one at the same address. It keeps the app shell, and it keeps trips and settlement so both screens open with no signal. Adam asked for both.
3. **Background sync.** The worker sends the queue when the browser says signal is back. rc1 also sent the queue when the app opened. I took that out in rc2, since sync covers it.
4. **Send now button.** iPhones do not have background sync, so the banner has a button.
5. **New claim route,** `POST /api/v2/detention`. It takes an idempotency key. The old `POST /api/v1/detention` is closed with this release; 3.8 was the only thing calling it. The other v1 routes stay until 4.0, and v1 and v2 answer the same for those.
6. **Boot settings are inline** in `index.html`. 3.8 fetched `/config.json` and the first paint waited on it.
7. **Receipts.** Drivers can open a PDF for each claim.
8. Reason buttons, the dark scheme and the confirm box are new.

## Notes for review

- **Old browsers.** The bundle targets `chrome83` and `safari15`, so the CT-7 tablets are covered by the build. iOS 15 is at 0.7% in the browser summary, under our 1% line. I left `safari15` in the target anyway since it costs nothing.
- **Retries are safe.** Every send carries an idempotency key and `detention_claim.idempotency_key` has a unique index. Migration 0042 ran on the live database in the Mar 1 window.
- **Who gets the claim.** The server takes the driver from the session, never from the request. Security asked for that in January.
- **Shared tablets.** All API answers go out `private, no-store`, so browsers do not keep them. Sign-out clears the stored driver, the drafts and the screen.
- **Service worker on staging.** It only registers on the live address. Staging uses an internal certificate that the tablets do not trust, and we had a mess in 2024 with a staging worker that would not go away.
- **Content policy.** Enforced on the live site since 2024. It reports only on staging, because the QA recorder injects its own script.

## Deploy steps

1. Ops puts the 3.9.0 image on all three containers.
2. `NODE_ENV=production` (no change).
3. Set `V1_DETENTION=off` on all three. It is `on` today.
4. Open the live address on a phone, sign in as driver 90001, open each tab.
5. Tell driver services it is out.

## If it goes wrong

Set `offline: false` in the boot settings and put out `index.html` again. That turns the service worker off everywhere and DriverLine carries on as an ordinary web page. If it is worse than that, put the 3.8.4 image back.

## Known and accepted

- A claim that payroll turns down stays in the banner until 3.10 adds a Dismiss button (DL-1402). Adam is fine with it.
- The two clock-change nights are off by an hour when a driver is at the dock across 2:00 a.m. Alan's team corrects those by hand, as they do now.
- Trip sheets still need signal to submit. They are saved as a draft until then.
- `receipt-pdf.js`, the manifest, the fonts and the pictures are not in the review folder. `receipt-pdf.js` only draws the page from the row it is given. The files that ship are listed in the CI log.

## WES-07-web-release-and-review.docx

[Open the file](inputs/WES-07-web-release-and-review.docx) · Word document, 40 KB

**Web Release and Code Review Standard**

Clinch Ridge Motor Freight, Inc., Knoxville, Tennessee

| **Document** | **Revision** | **In force**     | **Owner**                    |
|--------------|--------------|------------------|------------------------------|
| WES-07       | F            | January 12, 2026 | Rosa Fowler, web engineering |

#### 1. Where this applies

1.1 This standard covers every website and web app that employees, drivers or customers use: DriverLine, the shipper portal, the careers site and the terminal boards.

1.2 It covers code we write and code we buy as source. Hosted products are covered by the vendor review form, VR-02.

#### 2. What has to work, and where

2.1 A release has to work on the following:

- every company device in service that people use the app on, with the browser or WebView it has today;

- every other browser with 1.0% or more of sessions on that site in the last 90 days.

2.2 For the 1.0% test, count by rendering engine and its major version, across every device. Leave out monitoring traffic.

2.3 "Work" means the person can finish the core tasks. For DriverLine these are: sign in, see trips, submit a trip sheet, file a detention claim, see settlement.

2.4 It does not have to look the same everywhere. Plain is fine on an older device as long as every control can be seen and used.

#### 3. How we rate a problem

[TABLE]

3.1 The reviewer sets the rating. A rating from a scanner is only where to start.

#### 4. Code

4.1 HTML is valid to the living standard. Ids are unique, every input has a label, and headings are in order.

4.2 Styles and scripts come from our own addresses. Nothing loads from a third party without a security review.

4.3 The live sites send an enforced Content-Security-Policy. Policies may not use unsafe-inline, unsafe-eval or unsafe-hashes.

4.4 Database values are passed as parameters. Text from people or partners is escaped before it goes into HTML.

4.5 Each API route that returns personal, trip or pay information checks who is asking and returns only what that person may see.

4.6 Each app has one JavaScript bundle plus its service worker and anything the two share. First load, gzipped: 90 KB of script, 25 KB of styles, 120 KB of fonts.

4.7 Formatting is Prettier with the house settings. Reviewers do not comment on formatting.

#### 5. Personal and pay information on devices

5.1 Pay information is not stored on a company device after the driver signs out or is signed out.

5.2 Other driver information may be kept on a company device so that the app works with no signal, as long as the next driver cannot see it.

5.3 Work a driver has saved but not sent is never thrown away without telling the driver.

#### 6. Accessibility

6.1 We build to WCAG 2.2, level AA. That covers both color schemes and each supported device.

6.2 Controls used in the cab are at least 48 by 48 CSS pixels.

#### 7. Release candidates

7.1 The change board meets Thursdays at 10:00 a.m. Edward Olson chairs. Board papers are due by 5:00 p.m. the day before. The board can say ship, ship with named changes, or do not ship.

7.2 Live sites change only in a production window, 2:00 to 5:00 a.m. Eastern. The 2026 windows through June are Sundays March 1, 15 and 29, April 12 and 26, May 10 and 31, June 14 and 28.

7.3 Full regression takes QA eight working days, starting the working day after the board meets.

##### 7.4 Late changes

A candidate that has been through QA can take a late change and go to a targeted retest in place of full regression. The targeted retest takes four working days from the same start. A late change has to meet all of these:

- it fixes S1 problems and nothing else;

- it touches no more than four files;

- it leaves dependencies, the build, the pipeline, the database and the hosting set-up alone.

Anything bigger is a new candidate and goes to full regression. Changing the value of an environment setting the app already reads is not a file change, but list it.

#### 8. The review record

8.1 The findings log has one line for each problem: where it is (file and line), what happens on the live site, who it hits, rating, and the fix. Link findings that depend on each other.

8.2 Every scan item marked Critical or High gets an answer in the log: confirmed, or not a problem and why.

8.3 The note to the board is two pages at most. Board members run operations, payroll and safety. They are not developers.

8.4 Late changes are handed to the author as one unified diff against the tagged candidate.

#### 9. People

| **Name**        | **Role**                                      | **Extension** |
|-----------------|-----------------------------------------------|---------------|
| Rosa Fowler     | Manager, web engineering                      | 4202          |
| Josiah Harris   | Developer, DriverLine                         | 4217          |
| Priya Vasquez   | QA lead, web                                  | 4221          |
| Edward Olson    | Director of IT operations; change board chair | 4100          |
| Adam White      | Product owner, driver apps                    | 4330          |
| Alan Schultz    | Manager, driver payroll                       | 4455          |
| Anthony Watkins | Fleet mobility                                | 4390          |

#### Revision history

| **Rev.** | **Date**         | **Change**                                                                         |
|----------|------------------|------------------------------------------------------------------------------------|
| D        | March 3, 2024    | Enforced content policy added to section 4                                         |
| E        | June 16, 2025    | Windows moved to alternate Sundays; targeted retest added                          |
| F        | January 12, 2026 | WCAG 2.1 replaced by 2.2; 2026 windows; section 5 reworded after the payroll audit |

## app.js

[Open the file](inputs/app.js) · JavaScript code, 22 KB

```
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


… (the rest is in the original file)
```

## ci-run-8841.log

[Open the file](inputs/ci-run-8841.log) · log, 5 KB

```
2026-03-12T14:02:11Z run 8841  repo driverline  ref refs/tags/3.9.0-rc2  commit 7be41d09  started by jharris
2026-03-12T14:02:11Z runner crmf-ci-04  ubuntu-22.04  node v20.18.3  npm 10.8.2
2026-03-12T14:02:14Z [checkout] 7be41d09 "rc2: confirm box copy, receipt link"
2026-03-12T14:02:15Z [install] npm ci
2026-03-12T14:02:38Z [install] added 412 packages, and audited 413 packages in 22s
2026-03-12T14:02:38Z [install] 1 high severity vulnerability
2026-03-12T14:02:38Z [install]   braces <3.0.3  via micromatch via lint-staged
2026-03-12T14:02:39Z [install] npm audit --omit=dev
2026-03-12T14:02:41Z [install] found 0 vulnerabilities
2026-03-12T14:02:41Z [lint] eslint src server.js --max-warnings 0
2026-03-12T14:02:49Z [lint] ok
2026-03-12T14:02:49Z [test] node --test test/
2026-03-12T14:02:50Z [test]   pricing            22 passed
2026-03-12T14:02:50Z [test]   claim validation   31 passed
2026-03-12T14:02:51Z [test]   sessions           14 passed
2026-03-12T14:02:51Z [test]   formatting         19 passed
2026-03-12T14:02:52Z [test]   routes             40 passed
2026-03-12T14:02:52Z [test] 126 passed, 0 failed, 0 skipped
2026-03-12T14:02:52Z [build] clean dist/
2026-03-12T14:02:52Z [build] esbuild 0.25.0
2026-03-12T14:02:52Z [build] esbuild src/app.js --bundle --minify --format=iife --target=chrome83,safari15 --outfile=dist/assets/app.js
2026-03-12T14:02:52Z [build]   dist/assets/app.js             13.1kb
2026-03-12T14:02:52Z [build] esbuild src/offline-queue.js --minify --target=chrome83,safari15 --outfile=dist/assets/offline-queue.js
2026-03-12T14:02:52Z [build]   dist/assets/offline-queue.js    2.0kb
2026-03-12T14:02:53Z [build] esbuild src/sw.js --minify --target=chrome83,safari15 --outfile=dist/sw.js
2026-03-12T14:02:53Z [build]   dist/sw.js                      1.8kb
2026-03-12T14:02:53Z [build] esbuild src/driverline.css --minify --target=chrome83,safari15 --external:/assets/* --outfile=dist/assets/driverline.css
2026-03-12T14:02:53Z [build]   dist/assets/driverline.css      6.7kb
2026-03-12T14:02:53Z [build] copy src/index.html -> dist/index.html (as is)
2026-03-12T14:02:53Z [build] copy src/manifest.webmanifest -> dist/manifest.webmanifest (as is)
2026-03-12T14:02:53Z [assets] looking for names used in index.html, app.js, driverline.css, manifest.webmanifest
2026-03-12T14:02:53Z [assets] 15 files in src/assets, 11 in use, 11 copied
2026-03-12T14:02:54Z [build] done in 1.9s
2026-03-12T14:02:54Z [budget] first load, gzip: js 6.1kb of 90kb  css 2.1kb of 25kb  fonts 88.4kb of 120kb  ok
2026-03-12T14:02:54Z [list] dist/
2026-03-12T14:02:54Z [list]      9987  index.html
2026-03-12T14:02:54Z [list]       642  manifest.webmanifest
2026-03-12T14:02:54Z [list]      1846  sw.js
2026-03-12T14:02:54Z [list]     13418  assets/app.js
2026-03-12T14:02:54Z [list]      6861  assets/driverline.css
2026-03-12T14:02:54Z [list]      2051  assets/offline-queue.js
2026-03-12T14:02:54Z [list]     15872  assets/fonts/plex-mono-500.woff2
2026-03-12T14:02:54Z [list]     74624  assets/fonts/plex-sans-var.woff2
2026-03-12T14:02:54Z [list]      1193  assets/img/favicon-32.png
2026-03-12T14:02:54Z [list]     14206  assets/img/icon-512.png
2026-03-12T14:02:54Z [list]      3307  assets/img/logo.svg
2026-03-12T14:02:54Z [list]       611  assets/img/stop-drop.svg
2026-03-12T14:02:54Z [list]       598  assets/img/stop-pickup.svg
2026-03-12T14:02:54Z [list]       702  assets/img/tab-clock.svg
2026-03-12T14:02:54Z [list]       655  assets/img/tab-pay.svg
2026-03-12T14:02:54Z [list]       689  assets/img/tab-trips.svg
2026-03-12T14:02:54Z [list]      6120  assets/img/touch-180.png
2026-03-12T14:02:55Z [image] docker build -t registry.clinchridgefreight.com/driverline:3.9.0-rc2 .
2026-03-12T14:03:31Z [image] pushed sha256:5c0e7f1b9a44
2026-03-12T14:03:33Z [deploy] staging  NODE_ENV=staging  V1_DETENTION=off
2026-03-12T14:03:58Z [deploy] 1 of 1 containers healthy
2026-03-12T14:04:00Z [smoke] https://driverline-stg.clinchridgefreight.com
2026-03-12T14:04:00Z [smoke] GET /                         200  text/html
2026-03-12T14:04:00Z [smoke] GET /sw.js                    200  text/javascript
2026-03-12T14:04:01Z [smoke] GET /assets/app.js            200  text/javascript
2026-03-12T14:04:01Z [smoke] POST /api/v2/login            200  driver 90001
2026-03-12T14:04:01Z [smoke] GET /api/v2/trips             200
2026-03-12T14:04:01Z [smoke] GET /api/v2/settlement        200
2026-03-12T14:04:02Z [smoke] POST /api/v2/detention        201  claim 4471, $27.50
2026-03-12T14:04:02Z [smoke] GET /api/v2/receipts/4471     200  application/pdf
2026-03-12T14:04:02Z [smoke] 8 of 8 ok
2026-03-12T14:04:02Z run 8841 finished  ok  1m51s
```

## driverline-devices-and-sessions.xlsx

[Open the file](inputs/driverline-devices-and-sessions.xlsx) · Excel workbook, 19 KB

**Sheet: Notes**

| Fleet tablets and DriverLine sessions |   |
|---|---|
| Tablets | MDM export run 2026-03-13 by Anthony Watkins, fleet mobility. One line per terminal, model, WebView build, assignment and status. |
| Sessions | Site analytics, 2025-12-14 to 2026-03-13 (90 days), live site only. One line per browser string group. |
| CT-7 | CabLink CT-7, bolted in the truck. Android 9. CabLink ships WebView 83.0.4103.106 in its firmware and we cannot push a newer one. Replacement program starts in Q4. |
| CT-7 shell | DriverLine runs full screen in the CabLink shell, not in Chrome. Service workers are on. Background sync and push are off. The shell keeps the page open through ignition off; it only reloads when the tablet restarts, which can be weeks. |
| Tab Active3 | Samsung Galaxy Tab Active3, Android 13, also in the CabLink shell, same settings. WebView updates through managed Google Play. |
| Assigned | One driver keeps the truck and the tablet. |
| Slip seat | The truck runs around the clock and the tablet stays in it. Drivers change every shift, usually two or three a day. We do not wipe site data between drivers; the CabLink login is not tied to DriverLine. |
| Phones | Drivers use their own phones. They are not in MDM. Analytics is all we know about them. |
| Monitor | The uptime check loads the sign-in page every five minutes. It shows up in analytics as HeadlessChrome. |

**Sheet: Tablets**

| Terminal | Code | Model | OS | WebView | Assignment | Status | Tablets | Last check-in |
|---|---|---|---|---|---|---|---|---|
| Knoxville, TN | KNX | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 151 | 2026-03-13 |
| Knoxville, TN | KNX | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 106 | 2026-03-13 |
| Knoxville, TN | KNX | CT-7 | Android 9 | 83.0.4103.106 |   | Spare | 11 | 2026-03-13 |
| Knoxville, TN | KNX | Tab Active3 | Android 13 | 144.0.7559.90 | Assigned | In service | 116 | 2026-03-13 |
| Knoxville, TN | KNX | Tab Active3 | Android 13 | 145.0.7632.45 | Slip seat | In service | 42 | 2026-03-12 |
| Knoxville, TN | KNX | Tab Active3 | Android 13 | 144.0.7559.90 |   | Spare | 5 | 2026-03-13 |
| Knoxville, TN | KNX | CT-5 | Android 7.1 | 61.0.3163.98 |   | Retired | 17 | 2025-10-06 |
| Nashville, TN | BNA | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 118 | 2026-03-13 |
| Nashville, TN | BNA | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 64 | 2026-03-12 |
| Nashville, TN | BNA | CT-7 | Android 9 | 83.0.4103.106 |   | Spare | 8 | 2026-03-13 |
| Nashville, TN | BNA | Tab Active3 | Android 13 | 145.0.7632.45 | Assigned | In service | 87 | 2026-03-13 |
| Nashville, TN | BNA | Tab Active3 | Android 13 | 143.0.7499.146 | Slip seat | In service | 41 | 2026-03-13 |
| Nashville, TN | BNA | Tab Active3 | Android 13 | 145.0.7632.45 |   | Spare | 3 | 2026-03-12 |
| Chattanooga, TN | CHA | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 72 | 2026-03-13 |
| Chattanooga, TN | CHA | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 48 | 2026-03-13 |
| Chattanooga, TN | CHA | CT-7 | Android 9 | 83.0.4103.106 |   | Spare | 7 | 2026-03-12 |
| Chattanooga, TN | CHA | Tab Active3 | Android 13 | 145.0.7632.45 | Assigned | In service | 47 | 2026-03-13 |
| Chattanooga, TN | CHA | Tab Active3 | Android 13 | 145.0.7632.45 | Slip seat | In service | 28 | 2026-03-12 |
| Chattanooga, TN | CHA | Tab Active3 | Android 13 | 144.0.7559.90 |   | Spare | 2 | 2026-03-13 |
| Memphis, TN | MEM | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 140 | 2026-03-13 |
| Memphis, TN | MEM | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 96 | 2026-03-13 |
| Memphis, TN | MEM | CT-7 | Android 9 | 83.0.4103.106 |   | Spare | 10 | 2026-03-13 |
| Memphis, TN | MEM | Tab Active3 | Android 13 | 144.0.7559.90 | Assigned | In service | 96 | 2026-03-13 |
| Memphis, TN | MEM | Tab Active3 | Android 13 | 144.0.7559.90 | Slip seat | In service | 39 | 2026-03-13 |
| Memphis, TN | MEM | Tab Active3 | Android 13 | 143.0.7499.146 |   | Spare | 5 | 2026-03-13 |
| Memphis, TN | MEM | CT-5 | Android 7.1 | 61.0.3163.98 |   | Retired | 15 | 2025-06-23 |
| Bristol, TN | TRI | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 53 | 2026-03-13 |
| Bristol, TN | TRI | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 26 | 2026-03-13 |
| Bristol, TN | TRI | CT-7 | Android 9 | 83.0.4103.106 |   | Spare | 3 | 2026-03-12 |
| Bristol, TN | TRI | Tab Active3 | Android 13 | 145.0.7632.45 | Assigned | In service | 36 | 2026-03-13 |
| Bristol, TN | TRI | Tab Active3 | Android 13 | 145.0.7632.45 | Slip seat | In service | 13 | 2026-03-13 |
| Bristol, TN | TRI | Tab Active3 | Android 13 | 145.0.7632.45 |   | Spare | 2 | 2026-03-13 |
| Charlotte, NC | CLT | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 104 | 2026-03-13 |
| Charlotte, NC | CLT | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 82 | 2026-03-13 |
| Charlotte, NC | CLT | CT-7 | Android 9 | 83.0.4103.106 |   | Spare | 9 | 2026-03-13 |
| Charlotte, NC | CLT | Tab Active3 | Android 13 | 144.0.7559.90 | Assigned | In service | 73 | 2026-03-13 |
| Charlotte, NC | CLT | Tab Active3 | Android 13 | 143.0.7499.146 | Slip seat | In service | 32 | 2026-03-13 |
| Charlotte, NC | CLT | Tab Active3 | Android 13 | 143.0.7499.146 |   | Spare | 3 | 2026-03-13 |
| Greensboro, NC | GSO | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 86 | 2026-03-13 |
| Greensboro, NC | GSO | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 57 | 2026-03-13 |
| Greensboro, NC | GSO | CT-7 | Android 9 | 83.0.4103.106 |   | Spare | 6 | 2026-03-12 |
| Greensboro, NC | GSO | Tab Active3 | Android 13 | 145.0.7632.45 | Assigned | In service | 55 | 2026-03-12 |
| Greensboro, NC | GSO | Tab Active3 | Android 13 | 145.0.7632.45 | Slip seat | In service | 26 | 2026-03-13 |
| Greensboro, NC | GSO | Tab Active3 | Android 13 | 143.0.7499.146 |   | Spare | 2 | 2026-03-13 |
| Atlanta, GA | ATL | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 119 | 2026-03-13 |
| Atlanta, GA | ATL | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 102 | 2026-03-13 |
| Atlanta, GA | ATL | CT-7 | Android 9 | 83.0.4103.106 |   | Spare | 11 | 2026-03-13 |
| Atlanta, GA | ATL | Tab Active3 | Android 13 | 145.0.7632.45 | Assigned | In service | 94 | 2026-03-12 |
| Atlanta, GA | ATL | Tab Active3 | Android 13 | 145.0.7632.45 | Slip seat | In service | 47 | 2026-03-13 |
| Atlanta, GA | ATL | Tab Active3 | Android 13 | 143.0.7499.146 |   | Spare | 4 | 2026-03-13 |
| Atlanta, GA | ATL | CT-5 | Android 7.1 | 61.0.3163.98 |   | Retired | 38 | 2025-07-22 |
| Savannah, GA | SAV | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 69 | 2026-03-12 |
| Savannah, GA | SAV | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 49 | 2026-03-13 |
| Savannah, GA | SAV | CT-7 | Android 9 | 83.0.4103.106 |   | Spare | 5 | 2026-03-13 |
| Savannah, GA | SAV | Tab Active3 | Android 13 | 143.0.7499.146 | Assigned | In service | 38 | 2026-03-13 |
| Savannah, GA | SAV | Tab Active3 | Android 13 | 143.0.7499.146 | Slip seat | In service | 20 | 2026-03-13 |
| Savannah, GA | SAV | Tab Active3 | Android 13 | 145.0.7632.45 |   | Spare | 2 | 2026-03-13 |
| Birmingham, AL | BHM | CT-7 | Android 9 | 83.0.4103.106 | Assigned | In service | 65 | 2026-03-13 |
| Birmingham, AL | BHM | CT-7 | Android 9 | 83.0.4103.106 | Slip seat | In service | 59 | 2026-03-13 |

… (104 more rows in the original file)

**Sheet: Sessions**

| Device | Browser | Version | Browser string | Sessions |
|---|---|---|---|---|
| Cab tablet | Android WebView | 83 | Mozilla/5.0 (Linux; Android 9; CT-7 Build/PKQ1.190522.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/83.0.4103.106 Safari/537.36 CabLink/4.2 | 171204 |
| Android phone | Chrome | 144 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 52310 |
| iPhone | Safari | 26 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 52077 |
| Cab tablet | Android WebView | 144 | Mozilla/5.0 (Linux; Android 13; SM-T570 Build/TP1A.220624.014; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/144.0.7559.90 Safari/537.36 CabLink/4.2 | 51877 |
| Cab tablet | Android WebView | 145 | Mozilla/5.0 (Linux; Android 13; SM-T570 Build/TP1A.220624.014; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/145.0.7632.45 Safari/537.36 CabLink/4.2 | 48962 |
| iPhone | Safari | 18 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.7.2 Mobile/15E148 Safari/604.1 | 41208 |
| Android phone | Chrome | 145 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Mobile Safari/537.36 | 41022 |
| iPhone | Safari | 26 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.3 Mobile/15E148 Safari/604.1 | 38114 |
| iPhone | Safari | 18 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1 | 30117 |
| Cab tablet | Android WebView | 143 | Mozilla/5.0 (Linux; Android 13; SM-T570 Build/TP1A.220624.014; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/143.0.7499.146 Safari/537.36 CabLink/4.2 | 29310 |
| Android phone | Chrome | 143 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36 | 27114 |
| Monitor | HeadlessChrome | 140 | Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/140.0.0.0 Safari/537.36 | 25920 |
| iPhone | Safari | 26 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 | 14830 |
| iPhone | Chrome | 144 | Mozilla/5.0 (iPhone; CPU iPhone OS 26\_2\_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/144.0.7559.95 Mobile/15E148 Safari/604.1 | 14310 |
| iPhone | Safari | 18 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1 | 12442 |
| Lounge PC | Chrome | 145 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 | 12210 |
| iPhone | Safari | 17 | Mozilla/5.0 (iPhone; CPU iPhone OS 17\_7\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.7.2 Mobile/15E148 Safari/604.1 | 11350 |
| iPhone | Chrome | 145 | Mozilla/5.0 (iPhone; CPU iPhone OS 26\_3\_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/145.0.7632.55 Mobile/15E148 Safari/604.1 | 11204 |
| Android phone | Samsung Internet | 29 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/29.0 Chrome/136.0.0.0 Mobile Safari/537.36 | 10422 |
| iPhone | Safari | 17 | Mozilla/5.0 (iPhone; CPU iPhone OS 17\_6\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1 | 10217 |
| Lounge PC | Chrome | 144 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 9944 |
| iPhone | Safari | 16 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_7\_11 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1 | 9902 |
| Android phone | Chrome | 142 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Mobile Safari/537.36 | 9120 |
| iPhone | Chrome | 145 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/145.0.7632.55 Mobile/15E148 Safari/604.1 | 9102 |
| iPhone | Chrome | 143 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/143.0.7499.151 Mobile/15E148 Safari/604.1 | 7418 |
| Cab tablet | Android WebView | 141 | Mozilla/5.0 (Linux; Android 13; SM-T570 Build/TP1A.220624.014; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/141.0.7390.122 Safari/537.36 CabLink/4.2 | 7214 |
| Android phone | Samsung Internet | 28 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/28.0 Chrome/130.0.0.0 Mobile Safari/537.36 | 6210 |
| iPhone | Safari | 18 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_3\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.3.1 Mobile/15E148 Safari/604.1 | 6120 |
| iPhone | Safari | 26 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1 | 5216 |
| Android phone | Chrome | 141 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36 | 5208 |
| iPhone | Safari | 18 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1.1 Mobile/15E148 Safari/604.1 | 4077 |
| iPhone | Safari | 17 | Mozilla/5.0 (iPhone; CPU iPhone OS 17\_4\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4.1 Mobile/15E148 Safari/604.1 | 3902 |
| iPhone | Google app | 402 | Mozilla/5.0 (iPhone; CPU iPhone OS 26\_2\_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) GSA/402.0.846581201 Mobile/15E148 Safari/604.1 | 3902 |
| iPhone | Safari | 15 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 | 3406 |
| iPhone | Chrome | 144 | Mozilla/5.0 (iPhone; CPU iPhone OS 17\_7\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/144.0.7559.95 Mobile/15E148 Safari/604.1 | 3120 |
| Android phone | Chrome | 140 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36 | 2917 |
| iPhone | Safari | 16 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_6\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1 | 2740 |
| Windows | Edge | 145 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0 | 2711 |
| iPhone | Google app | 398 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) GSA/398.0.837540221 Mobile/15E148 Safari/604.1 | 2611 |
| Android phone | Chrome | 138 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36 | 2240 |
| iPhone | Chrome | 141 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_5\_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/141.0.7390.96 Mobile/15E148 Safari/604.1 | 2209 |
| iPhone | Chrome | 139 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_7\_11 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/139.0.7258.76 Mobile/15E148 Safari/604.1 | 2207 |
| Windows | Edge | 144 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 2104 |
| Android phone | Samsung Internet | 27 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/27.0 Chrome/125.0.0.0 Mobile Safari/537.36 | 1904 |
| iPhone | Safari | 17 | Mozilla/5.0 (iPhone; CPU iPhone OS 17\_2\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1 | 1866 |
| iPhone | Chrome | 124 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/124.0.6367.111 Mobile/15E148 Safari/604.1 | 1811 |
| Lounge PC | Chrome | 143 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 | 1806 |
| Windows | Firefox | 148 | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:148.0) Gecko/20100101 Firefox/148.0 | 1804 |
| Mac | Safari | 18 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15 | 1440 |
| Android phone | Chrome | 131 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36 | 1418 |
| iPhone | Chrome | 138 | Mozilla/5.0 (iPhone; CPU iPhone OS 17\_6\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/138.0.7204.156 Mobile/15E148 Safari/604.1 | 1406 |
| iPhone | Safari | 15 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 | 1288 |
| Windows | Firefox | 147 | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0 | 1216 |
| Android phone | Chrome | 136 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Mobile Safari/537.36 | 1105 |
| Mac | Safari | 26 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Safari/605.1.15 | 1102 |
| Android phone | Chrome | 133 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Mobile Safari/537.36 | 962 |
| iPhone | Safari | 16 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_3\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.3 Mobile/15E148 Safari/604.1 | 902 |
| iPhone | Google app | 318 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8\_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) GSA/318.0.633722491 Mobile/15E148 Safari/604.1 | 806 |
| Android phone | Chrome | 120 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36 | 804 |

… (18 more rows in the original file)

**Sheet: By browser**

| Browser | Version | Sessions | Share |
|---|---|---|---|
| Android WebView | 83 | 171204 | 0.2075 |
| Safari | 26 | 111339 | 0.135 |
| Safari | 18 | 95404 | 0.1157 |
| Chrome | 144 | 79684 | 0.0966 |
| Chrome | 145 | 73538 | 0.0891 |
| Android WebView | 144 | 51877 | 0.0629 |
| Android WebView | 145 | 48962 | 0.0594 |
| Chrome | 143 | 36338 | 0.0441 |
| Android WebView | 143 | 29310 | 0.0355 |
| Safari | 17 | 27837 | 0.0337 |
| Safari | 16 | 15106 | 0.0183 |
| Samsung Internet | 29 | 10422 | 0.0126 |
| Chrome | 142 | 9120 | 0.0111 |
| Chrome | 141 | 7417 | 0.009 |
| Android WebView | 141 | 7214 | 0.0087 |
| Samsung Internet | 28 | 6210 | 0.0075 |
| Safari | 15 | 5800 | 0.007 |
| Google app | 402 | 3902 | 0.0047 |
| Chrome | 138 | 3646 | 0.0044 |
| Chrome | 140 | 2917 | 0.0035 |
| Edge | 145 | 2711 | 0.0033 |
| Google app | 398 | 2611 | 0.0032 |
| Chrome | 139 | 2207 | 0.0027 |
| Edge | 144 | 2104 | 0.0026 |
| Chrome | 131 | 1929 | 0.0023 |
| Samsung Internet | 27 | 1904 | 0.0023 |
| Chrome | 124 | 1811 | 0.0022 |
| Firefox | 148 | 1804 | 0.0022 |
| Firefox | 147 | 1216 | 0.0015 |
| Chrome | 136 | 1105 | 0.0013 |
| Chrome | 133 | 962 | 0.0012 |
| Google app | 318 | 806 | 0.001 |
| Chrome | 120 | 804 | 0.001 |
| Chrome | 123 | 802 | 0.001 |
| Samsung Internet | 25 | 702 | 0.0009 |
| Google app | 391 | 702 | 0.0009 |
| Firefox | 115 | 611 | 0.0007 |
| Chrome | 127 | 610 | 0.0007 |
| Chrome | 122 | 447 | 0.0005 |
| Google app | 314 | 413 | 0.0005 |
| Firefox | 140 | 402 | 0.0005 |
| Chrome | 114 | 391 | 0.0005 |
| Samsung Internet | 23 | 338 | 0.0004 |
| Chrome | 109 | 277 | 0.0003 |
| Total |   | 824916 | 1 |

## driverline.css

[Open the file](inputs/driverline.css) · style sheet, 9 KB

```
/*
 * DriverLine 3.9.0-rc2
 * One sheet for cab tablets, phones and the lounge PCs. Dark scheme follows
 * the device; the cab tablets switch to it at sunset.
 */

@font-face {
  font-family: 'Plex Sans';
  src: url('/assets/fonts/plex-sans-var.woff2') format('woff2');
  font-weight: 400 700;
  font-display: swap;
}

@font-face {
  font-family: 'Plex Mono';
  src: url('/assets/fonts/plex-mono-500.woff2') format('woff2');
  font-weight: 500;
  font-display: swap;
}

:root {
  color-scheme: light;
  --page: #f2f5f7;
  --surface: #ffffff;
  --ink: #16212a;
  --ink-muted: #55626d;
  --line: #c3ccd3;
  --control: #6b7883;
  --brand: #12344d;
  --brand-ink: #ffffff;
  --action: #1f5f8b;
  --action-ink: #ffffff;
  --link: #1f5f8b;
  --picked: #e2eff8;
  --danger: #b3261e;
  --notice: #ffd166;
  --notice-ink: #12344d;
  --focus: #b4470f;
  --gap: 12px;
  --radius: 8px;
  --tap: 48px;
}

@media (prefers-color-scheme: dark) {
  :root {
    color-scheme: dark;
    --page: #16212a;
    --surface: #22303b;
    --ink: #e8eef2;
    --ink-muted: #7a8691;
    --line: #3b4b58;
    --control: #8d9aa5;
    --brand: #0f2636;
    --action: #7cc0ee;
    --action-ink: #10222f;
    --link: #9ed0f5;
    --picked: #2c4558;
    --danger: #ffb3a8;
    --focus: #ffd166;
  }
}

*,
*::before,
*::after {
  box-sizing: border-box;
}

html {
  -webkit-text-size-adjust: 100%;
  text-size-adjust: 100%;
}

body {
  margin: 0;
  min-height: 100vh;
  min-height: 100dvh;
  background: var(--page);
  color: var(--ink);
  font: 400 17px/1.5 'Plex Sans', Roboto, 'Helvetica Neue', Arial, sans-serif;
}

[hidden] {
  display: none !important;
}

h1 {
  margin: 0 0 16px;
  font-size: 26px;
  line-height: 1.2;
}

h2 {
  margin: 24px 0 10px;
  font-size: 19px;
  line-height: 1.3;
}

p {
  margin: 0 0 10px;
}

a {
  color: var(--link);
}

/* ---------------------------------------------------------------- focus */

:focus {
  outline: none;
}

:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 2px;
}

.skip {
  position: absolute;
  top: -60px;
  left: 8px;
  z-index: 10;
  padding: 12px 16px;
  background: var(--surface);
}

.skip:focus {
  top: 8px;
}

.sr {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0 0 0 0);
  white-space: nowrap;
}

/* --------------------------------------------------------------- top bar */

.bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 60px;
  padding: 8px 16px;
  background: var(--brand);
  color: var(--brand-ink);
}

.bar__logo {
  display: block;
}

.bar__who {
  display: flex;
  align-items: center;
  font-size: 15px;
}

.bar__who > * + * {
  margin-left: 10px;
}

.bar__num {
  font-family: 'Plex Mono', monospace;
}

.tabs {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  background: var(--surface);
  border-bottom: 1px solid var(--line);
}

.tabs a {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 56px;
  border-bottom: 4px solid transparent;
  color: var(--ink);
  font-weight: 600;
  text-decoration: none;
}

.tabs img {
  margin-right: 8px;
}

.tabs a[aria-current='page'] {
  border-bottom-color: var(--action);
  color: var(--link);
}

@media (prefers-color-scheme: dark) {
  .tabs img {
    filter: invert(1);
  }
}

/* ----------------------------------------------------------- queue banner */

.queue {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 16px;
  background: var(--notice);
  color: var(--notice-ink);
  font-weight: 600;
}

.queue p {
  margin: 0 12px 0 0;
}

/* ---------------------------------------------------------------- layout */

main {
  max-width: 760px;
  margin: 0 auto;
  padding: 20px 16px 96px;
}

.card {
  margin: 0 0 16px;
  padding: 16px;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--radius);
}

.grid2 {
  display: grid;
  gap: 0 16px;
}

@media (min-width: 520px) {
  .grid2 {
    grid-template-columns: 1fr 1fr;
  }
}

.hint {
  color: var(--ink-muted);
  font-size: 15px;
}

.error {
  color: var(--danger);
  font-weight: 600;
}

.empty {
  padding: 24px 0;
}

/* --------------------------------------------------------------- buttons */

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: var(--tap);
  padding: 0 20px;
  border: 1px solid var(--control);
  border-radius: var(--radius);
  background: var(--surface);
  color: var(--ink);
  font: inherit;
  font-weight: 600;
  text-decoration: none;
  cursor: pointer;
}

.btn--main {
  border-color: var(--action);
  background: var(--action);
  color: var(--action-ink);
}

.btn--quiet {
  border-color: currentColor;
  background: transparent;
  color: inherit;
}

.btn--small {
  flex: none;
  padding: 0 14px;
}

.btn:disabled {
  opacity: 0.55;
  cursor: default;
}

.actions {
  display: flex;
  flex-wrap: wrap;
  gap: var(--gap);
  margin-top: 16px;
}

/* Older cab tablets have no gap in flex rows. */
@supports not (gap: 12px) {
  .actions > * + * {
    margin-left: var(--gap);
  }
}

/* ----------------------------------------------------------------- forms */

fieldset {
  margin: 0 0 16px;
  padding: 0;
  border: 0;
}

legend {
  margin-bottom: 8px;
  padding: 0;
  font-weight: 700;
}

.field {
  margin-bottom: 14px;
}

.field label {
  display: block;
  margin-bottom: 4px;
  font-weight: 600;
}

input:not([type='radio']):not([type='checkbox']),
select,
textarea {
  display: block;
  width: 100%;
  min-height: var(--tap);
  padding: 10px 12px;
  border: 1px solid var(--control);
  border-radius: var(--radius);
  background: var(--surface);
  color: var(--ink);
  font: inherit;
}

.check {
  display: flex;
  align-items: center;
  min-height: var(--tap);
}

.check input {
  width: 24px;
  height: 24px;
  margin: 0 10px 0 0;
}

/* Mark the whole field once the driver has typed something that will not do. */
@supports selector(.field:has(input)) {
  .field:has(input:not(:placeholder-shown):invalid) label {
    color: var(--danger);
  }
}

.reasons {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
  gap: 8px;
}

.reasons legend {
  grid-column: 1 / -1;
}

.reason {
  position: relative;
  display: flex;
  align-items: center;
  min-height: var(--tap);
  padding: 8px 14px;
  border: 2px solid var(--control);
  border-radius: var(--radius);
  background: var(--surface);
  cursor: pointer;
}

.reason input {
  position: absolute;
  opacity: 0;
}

.reason:has(input:checked),
.reason.is-checked {
  border-color: var(--action);
  background: var(--picked);
  font-weight: 700;
}

.reason:focus-within {
  border-color: var(--focus);
}

.estimate {
  margin: 0 0 14px;
  padding: 14px 16px;
  border-left: 4px solid var(--action);
  background: var(--surface);
}

.estimate__label {
  margin: 0;
  color: var(--ink-muted);
  font-size: 15px;
}

.estimate__sum {
  margin: 0;
  font-size: 30px;
  font-weight: 700;
  font-variant-numeric: tabular-nums;
}

.foot {
  position: sticky;
  bottom: 0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 0;
  background: var(--page);
  border-top: 1px solid var(--line);
}

.foot .hint {
  margin: 0 12px 0 0;
}

/* ----------------------------------------------------------------- trips */

.trips,
.stops,
.claims {
  margin: 0;
  padding: 0;
  list-style: none;
}

.trip__head {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.trip__head h2 {
  margin: 0;
  font-family: 'Plex Mono', monospace;
}

.tag {
  padding: 2px 10px;
  border: 1px solid currentColor;
  border-radius: 99px;
  font-size: 14px;
  text-transform: capitalize;
}

.stop {
  display: grid;
  grid-template-columns: 24px 1fr auto;
  gap: 4px 12px;
  padding: 12px 0;
  border-bottom: 1px solid var(--line);
}

.stop span {
  display: block;
}

.stop time {
  font-size: 15px;
  font-variant-numeric: tabular-nums;
}

.stop__note {
  margin: 4px 0 0;
  font-size: 15px;
}

.trip__sum {
  margin: 12px 0 0;
}

.claim {
  display: flex;
  justify-content: space-between;
  padding: 12px 0;
  border-bottom: 1px solid var(--line);
}

.claim span,
.claim .num a {
  display: block;
}

.num {
  text-align: right;
  font-variant-numeric: tabular-nums;
}

/* ------------------------------------------------------------ settlement */

.pay {
  width: 100%;
  margin-bottom: 12px;
  border-collapse: collapse;
  background: var(--surface);
}

.pay th,
.pay td {
  padding: 10px 12px;
  border-bottom: 1px solid var(--line);
  text-align: left;
}

.pay .num {
  text-align: right;
}

.pay tfoot th,
.pay tfoot td {
  border-top: 2px solid var(--ink);
  font-weight: 700;
}

/* ------------------------------------------------------- confirm and toast */

.confirm {
  width: min(92vw, 440px);
  padding: 20px;
  border: 1px solid var(--line);
  border-radius: 12px;
  background: var(--surface);
  color: var(--ink);
}

.confirm::backdrop {
  background: rgba(10, 20, 28, 0.6);
}

.confirm h2 {
  margin-top: 0;
}

.confirm__list {
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 6px 16px;
  margin: 0;
}

.confirm__list dt {
  color: var(--ink-muted);
}

.confirm__list dd {
  margin: 0;
  font-weight: 600;
}

.toast {
  position: fixed;
  right: 16px;
  bottom: 16px;
  left: 16px;
  max-width: 560px;
  margin: 0 auto;
  padding: 14px 18px;
  border-radius: var(--radius);
  background: #0c1a24;
  color: #ffffff;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.2s;
}

.toast.is-on {
  opacity: 1;
}

@media (prefers-reduced-motion: reduce) {
  .toast {
    transition: none;
  }
}
```

## index.html

[Open the file](inputs/index.html) · web page, 10 KB

```
DriverLine | Clinch Ridge Motor Freight 

   Skip to content 

       Sign out 

      Trips 
      Detention 
      Settlement 

     Send now 

       Sign in

           Driver number 

           PIN 

           Sign in 

         Forgot your PIN? Call driver services from any terminal phone, extension 4410.

       My trips

       No trips are assigned to you right now. Pull-down refresh is off in the cab; tap Trips to check again.

        Back to trips 

       Trip sheet   

           Odometer 

               Start 

               End 

           Miles this trip:  0 

           Fuel and trailer 

               Gallons bought 

               Trailer number 

             Seal number at last stop 

             Post-trip inspection is done and signed 

           Notes for dispatch 

         Saved as you type on this device.

         Submit trip sheet 

       Detention claim

           Trip 

           Stop 

           Bill of lading 
           
           On the top right of the paper bill.

             Arrived 

             Departed 

         Use the local time at the stop.

           What held you up? 
             No dock open  
             Waiting on lumper  
             Freight not ready  
             Paperwork  
             Something else  

           Estimated detention pay

           Clear 
           Review claim 

       Recent claims

       Settlement

         Pay lines for the current settlement period 
         
            Date  Item  Amount 

            Total so far   

       Questions about pay? Driver payroll,  865-555-0142 .

       Send this claim?

         Stop   
         At the stop   
         Reason   
         Estimate   

         Go back 
         Send claim 

     DriverLine needs JavaScript. If you see this in the cab, restart the tablet.
```

## offline-queue.js

[Open the file](inputs/offline-queue.js) · JavaScript code, 4 KB

```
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
```

## qa-results-3.9.0-rc2.xlsx

[Open the file](inputs/qa-results-3.9.0-rc2.xlsx) · Excel workbook, 10 KB

**Sheet: Summary**

| DriverLine 3.9.0-rc2 test summary |   |
|---|---|
| Build | 3.9.0-rc2, CI run 8841 |
| Site | https://driverline-stg.clinchridgefreight.com |
| Dates | 2026-03-12 and 2026-03-13 |
| Testers | Priya Vasquez, Jerry Baker |
| Result | 33 cases: 31 passed, 0 failed, 2 not run |
| Recommendation | Ready for the board. |
| Set-up | Site data cleared before each case, so nobody trips over leftovers from the last one. Test drivers 90001 to 90006. |
| Tablets | Our CT-7 bench unit is out for a screen repair and back on Monday, March 23. Tablet cases ran on the Galaxy Tab Active3 in Chrome 145. |
| iPhones | iPhone 15 on iOS 26.2 and iPhone 12 on iOS 18.7. Nothing older in the drawer; iOS 15 is under 1% in the browser summary. |
| Console | A few yellow lines on load, same on every device. Not looked into. |
| Lighthouse | Performance 96, Accessibility 100, Best Practices 96 (sign-in page, desktop, light scheme) |

**Sheet: Cases**

| Case | Area | What we did | Device | Result | By | Date | Note |
|---|---|---|---|---|---|---|---|
| DL-T01 | Sign in | Right number and PIN | Tab Active3, Chrome 145 | Pass | PV | 2026-03-12 |   |
| DL-T02 | Sign in | Right number and PIN | iPhone 15, Safari 26.2 | Pass | PV | 2026-03-12 |   |
| DL-T03 | Sign in | Right number and PIN | iPhone 12, Safari 18.7 | Pass | PV | 2026-03-12 |   |
| DL-T04 | Sign in | Wrong PIN shows message | Lounge PC, Chrome 145 | Pass | PV | 2026-03-12 |   |
| DL-T05 | Sign in | Sign out returns to sign-in page | Tab Active3, Chrome 145 | Pass | PV | 2026-03-12 |   |
| DL-T06 | Sign in | Sign in runs out after 14 hours | Lounge PC, Chrome 145 | Pass | PV | 2026-03-12 | Forced by deleting the session row |
| DL-T07 | Trips | List shows stops in order | Tab Active3, Chrome 145 | Pass | JB | 2026-03-12 |   |
| DL-T08 | Trips | List shows stops in order | iPhone 15, Safari 26.2 | Pass | PV | 2026-03-12 |   |
| DL-T09 | Trips | Empty list message | Pixel 8, Chrome 145 | Pass | JB | 2026-03-12 | Driver 90006 |
| DL-T10 | Trips | Long facility names wrap | iPhone 12, Safari 18.7 | Pass | PV | 2026-03-12 |   |
| DL-T11 | Trip sheet | Submit with all fields | Tab Active3, Chrome 145 | Pass | PV | 2026-03-12 |   |
| DL-T12 | Trip sheet | Submit with all fields | iPhone 15, Safari 26.2 | Pass | PV | 2026-03-12 |   |
| DL-T13 | Trip sheet | Submit with all fields | iPhone 12, Safari 18.7 | Pass | PV | 2026-03-12 |   |
| DL-T14 | Trip sheet | End odometer below start | Lounge PC, Chrome 145 | Pass | PV | 2026-03-12 |   |
| DL-T15 | Trip sheet | Draft comes back after closing the tab | Tab Active3, Chrome 145 | Pass | PV | 2026-03-12 |   |
| DL-T16 | Trip sheet | Inspection box is required | Pixel 8, Chrome 145 | Pass | PV | 2026-03-12 |   |
| DL-T17 | Detention | 3 hr 20 min claim prices at \$27.50 | Tab Active3, Chrome 145 | Pass | PV | 2026-03-12 | Server and screen agree |
| DL-T18 | Detention | 1 hr 55 min claim prices at \$0.00 | Lounge PC, Chrome 145 | Pass | PV | 2026-03-12 |   |
| DL-T19 | Detention | 11 hour claim stops at \$176.00 | Lounge PC, Chrome 145 | Pass | JB | 2026-03-12 |   |
| DL-T20 | Detention | Claim from each reason | Tab Active3, Chrome 145 | Pass | PV | 2026-03-13 |   |
| DL-T21 | Detention | Tap Send claim twice fast | iPhone 15, Safari 26.2 | Pass | PV | 2026-03-13 | One claim in payroll |
| DL-T22 | Detention | Bad bill of lading number | Pixel 8, Chrome 145 | Pass | JB | 2026-03-13 |   |
| DL-T23 | Detention | Receipt opens | Tab Active3, Chrome 145 | Pass | JB | 2026-03-13 |   |
| DL-T24 | Detention | Receipt opens | iPhone 15, Safari 26.2 | Pass | PV | 2026-03-13 |   |
| DL-T25 | No signal | Airplane mode, send claim, signal back on | Pixel 8, Chrome 145 | Pass | PV | 2026-03-13 | Used Send now. One claim in payroll |
| DL-T26 | No signal | Airplane mode, send claim, signal back on | iPhone 15, Safari 26.2 | Pass | PV | 2026-03-13 | Used Send now. One claim in payroll |
| DL-T27 | No signal | Open DriverLine with no signal | Tab Active3, Chrome 145 | Not run | PV | 2026-03-13 | Josiah: the service worker only runs on the live address. Check after deploy |
| DL-T28 | No signal | Trips and settlement with no signal | Tab Active3, Chrome 145 | Not run | PV | 2026-03-13 | Same as above |
| DL-T29 | Shared tablet | Driver 90001 signs out, 90002 signs in, sees own trips and pay | Tab Active3, Chrome 145 | Pass | JB | 2026-03-13 |   |
| DL-T30 | Shared tablet | Driver 90001 runs out of time, 90002 signs in | Tab Active3, Chrome 145 | Pass | PV | 2026-03-13 |   |
| DL-T31 | Settlement | Lines add up to total | Lounge PC, Chrome 145 | Pass | JB | 2026-03-13 |   |
| DL-T32 | Settlement | Period dates match payroll calendar | iPhone 15, Safari 26.2 | Pass | PV | 2026-03-13 | Checked with Alan Schultz |
| DL-T33 | Look | Dark scheme on every page | Tab Active3, Chrome 145 | Pass | PV | 2026-03-13 | Looks good |

**Sheet: Scans**

| Item | Level | Tool | Where | Line | Message |
|---|---|---|---|---|---|
| SC-01 | High | npm audit | package-lock.json |   | braces &lt;3.0.3, CVE-2024-4068, uncontrolled resource consumption (path: lint-staged &gt; micromatch &gt; braces) |
| SC-02 | High | Code scan | app.js | 280 | DOM cross-site scripting: template string assigned to innerHTML |
| SC-03 | High | Code scan | app.js | 440 | DOM cross-site scripting: template string assigned to innerHTML |
| SC-04 | High | Code scan | server.js | 87 | Possible hard-coded secret near "secret:" |
| SC-05 | High | Browser lint | offline-queue.js | 23 | Logical assignment (??=) is not supported in Chrome 83 |
| SC-06 | High | Browser lint | app.js | 625 | navigator.wakeLock is not supported in Chrome 83, Safari 15 |
| SC-07 | High | Browser lint | driverline.css | 366 | :has() is not supported in Chrome 83 |
| SC-08 | High | Web scan (staging) | /api/v2/login |   | Cookie dl.sid set without Secure flag |
| SC-09 | Medium | Browser lint | driverline.css | 398 | :has() is not supported in Chrome 83 |
| SC-10 | Medium | Browser lint | index.html | 207 | dialog element is not supported in Safari before 15.4 |
| SC-11 | Medium | Code scan | app.js | 12 | Regular expression may be slow on long input |
| SC-12 | Medium | HTML lint | index.html | 6 | Viewport turns off zoom |
| SC-13 | Medium | HTML lint | index.html | 45 | Image has empty alt text (3 places) |
| SC-14 | Medium | Web scan (staging) | / |   | Strict-Transport-Security header not set |
| SC-15 | Low | Browser lint | driverline.css | 77 | dvh unit is not supported in Chrome 83 |
| SC-16 | Low | HTML lint | index.html | 13 | Stylesheet and scripts have no integrity attribute (3 places) |
| SC-17 | Low | HTML lint | index.html | 52 | Inline event handler; style rule |
| SC-18 | Low | HTML lint | app.js | 448 | target="\_blank" without rel="noopener" |
| SC-19 | Info | Web scan (staging) | / |   | Content-Security-Policy-Report-Only header found |

## server.js

[Open the file](inputs/server.js) · JavaScript code, 14 KB

```
/*
 * DriverLine web server, 3.9.0-rc2
 * Express 4 in front of Postgres. One process per container, three containers,
 * TLS ends at the load balancer.
 */
'use strict';

const path = require('path');
const bcrypt = require('bcrypt');
const express = require('express');
const rateLimit = require('express-rate-limit');
const session = require('express-session');
const PgStore = require('connect-pg-simple')(session);
const { Pool } = require('pg');
const { claimReceipt } = require('./receipt-pdf');

const PORT = process.env.PORT || 8080;
const isProd = process.env.NODE_ENV === 'production';
const DIST = path.join(__dirname, 'dist');

// The 3.8 claim route. Ops can open and close it without a deploy.
const v1ClaimsOpen = process.env.V1_DETENTION === 'on';

const DETENTION = { freeMinutes: 120, blockMinutes: 15, blockRate: 5.5, maxBlocks: 32 };
const REASONS = new Set(['no_dock', 'lumper', 'not_ready', 'paperwork', 'other']);
const BOL = /^[A-Z]{4}-(?!0+$)\d{7,10}$/;
const WALL_CLOCK = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$/;

const pool = new Pool({ connectionString: process.env.DATABASE_URL, max: 12 });
const app = express();

app.disable('x-powered-by');
app.set('trust proxy', 1);

/* ------------------------------------------------------------------ */
/* Headers                                                             */
/* ------------------------------------------------------------------ */

const CSP = [
  "default-src 'self'",
  "script-src 'self'",
  "style-src 'self'",
  "img-src 'self' data:",
  "font-src 'self'",
  "connect-src 'self'",
  "worker-src 'self'",
  "manifest-src 'self'",
  "object-src 'none'",
  "base-uri 'self'",
  "form-action 'self'",
  "frame-ancestors 'none'",
].join('; ');

// Security wants this enforced on the live site. Elsewhere it only reports.
const CSP_HEADER = isProd ? 'Content-Security-Policy' : 'Content-Security-Policy-Report-Only';

app.use((req, res, next) => {
  res.set(CSP_HEADER, CSP);
  res.set('X-Content-Type-Options', 'nosniff');
  res.set('Referrer-Policy', 'same-origin');
  if (isProd) res.set('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
  next();
});

/* ------------------------------------------------------------------ */
/* Static files                                                        */
/* ------------------------------------------------------------------ */

app.use(
  '/assets',
  express.static(path.join(DIST, 'assets'), { maxAge: 0, etag: true, fallthrough: false })
);

app.get(['/sw.js', '/manifest.webmanifest'], (req, res) => {
  res.set('Cache-Control', 'no-cache');
  res.sendFile(path.join(DIST, req.path));
});

/* ------------------------------------------------------------------ */
/* Sessions                                                            */
/* ------------------------------------------------------------------ */

app.use(
  session({
    name: 'dl.sid',
    store: new PgStore({ pool, tableName: 'web_session' }),
    secret: process.env.SESSION_SECRET,
    resave: false,
    saveUninitialized: false,
    cookie: {
      httpOnly: true,
      secure: isProd,
      sameSite: 'lax',
      maxAge: 14 * 60 * 60 * 1000, // one shift
    },
  })
);

app.use(express.json({ limit: '32kb' }));

const wrap = (handler) => (req, res, next) => handler(req, res, next).catch(next);

function requireSession(req, res, next) {
  if (req.session.driverId) return next();
  return res.status(401).json({ message: 'Sign in first.' });
}

// Nothing from the API is kept by browsers or proxies.
app.use('/api', (req, res, next) => {
  res.set('Cache-Control', 'private, no-store');
  next();
});

/* ------------------------------------------------------------------ */
/* Sign in and out                                                     */
/* ------------------------------------------------------------------ */

// Counted per driver number. A whole terminal can share one address at shift change.
const signInLimit = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 8,
  skipSuccessfulRequests: true,
  keyGenerator: (req) => `pin:${String(req.body.number || '').slice(0, 6)}`,
});

app.post(
  ['/api/v1/login', '/api/v2/login'],
  signInLimit,
  wrap(async (req, res) => {
    const number = String(req.body.number || '');
    const pin = String(req.body.pin || '');
    const { rows } = await pool.query(
      'SELECT id, number, name, pin_hash FROM driver WHERE number = $1 AND active',
      [number]
    );
    const driver = rows[0];
    if (!driver || !(await bcrypt.compare(pin, driver.pin_hash))) {
      return res.status(401).json({ message: 'That driver number and PIN do not match.' });
    }
    await new Promise((resolve, reject) =>
      req.session.regenerate((err) => (err ? reject(err) : resolve()))
    );
    req.session.driverId = driver.id;
    return res.json({ id: driver.id, number: driver.number, name: driver.name });
  })
);

app.post(['/api/v1/logout', '/api/v2/logout'], (req, res, next) => {
  req.session.destroy((err) => {
    if (err) return next(err);
    res.clearCookie('dl.sid');
    return res.status(204).end();
  });
});

/* ------------------------------------------------------------------ */
/* Receipts                                                            */
/* ------------------------------------------------------------------ */

app.get(
  '/api/v2/receipts/:id(\\d+)',
  wrap(async (req, res) => {
    const { rows } = await pool.query(
      `SELECT c.id, c.amount, c.minutes, c.arrived, c.departed, c.bol, c.created_at,
              s.facility, d.name, d.number
         FROM detention_claim c
         JOIN stop s ON s.id = c.stop_id
         JOIN driver d ON d.id = c.driver_id
        WHERE c.id = $1`,
      [req.params.id]
    );
    if (!rows.length) return res.status(404).json({ message: 'No such receipt.' });
    res.type('application/pdf');
    res.set('Content-Disposition', `inline; filename="detention-${rows[0].id}.pdf"`);
    return res.send(await claimReceipt(rows[0]));
  })
);

/* ------------------------------------------------------------------ */
/* Everything below needs a signed-in driver                           */
/* ------------------------------------------------------------------ */

app.use(['/api/v1', '/api/v2'], requireSession);

app.get(
  ['/api/v1/me', '/api/v2/me'],
  wrap(async (req, res) => {
    const { rows } = await pool.query('SELECT id, number, name FROM driver WHERE id = $1', [
      req.session.driverId,
    ]);
    return res.json(rows[0]);
  })
);

app.get(
  ['/api/v1/trips', '/api/v2/trips'],
  wrap(async (req, res) => {
    const { rows } = await pool.query(
      `SELECT t.id, t.number, t.status, t.miles,
              json_agg(json_build_object(
                'id', s.id, 'kind', s.kind, 'facility', s.facility, 'city', s.city,
                'state', s.state, 'notes', s.notes, 'appointment', s.appointment
              ) ORDER BY s.seq) AS stops
         FROM trip t
         JOIN trip_driver td ON td.trip_id = t.id AND td.driver_id = $1
         JOIN stop s ON s.trip_id = t.id
        WHERE t.status IN ('assigned', 'rolling', 'delivered')
        GROUP BY t.id
        ORDER BY min(s.appointment)`,
      [req.session.driverId]
    );
    return res.json({ asOf: new Date().toISOString(), trips: rows });
  })
);

app.put(
  ['/api/v1/trips/:id(\\d+)/sheet', '/api/v2/trips/:id(\\d+)/sheet'],
  wrap(async (req, res) => {
    const b = req.body;
    const numbersOk =
      Number.isInteger(b.odoStart) && Number.isInteger(b.odoEnd) && b.odoEnd > b.odoStart;
    if (!numbersOk || !b.trailer || b.dvir !== true) {
      return res.status(422).json({ message: 'Check the odometer, trailer and inspection box.' });
    }
    const { rowCount } = await pool.query(
      `INSERT INTO trip_sheet (trip_id, driver_id, odo_start, odo_end, fuel, trailer, seal, notes)
       SELECT $1, $2, $3, $4, $5, $6, $7, $8
        WHERE EXISTS (SELECT 1 FROM trip_driver WHERE trip_id = $1 AND driver_id = $2)
       ON CONFLICT (trip_id, driver_id) DO UPDATE
         SET odo_start = EXCLUDED.odo_start, odo_end = EXCLUDED.odo_end, fuel = EXCLUDED.fuel,
             trailer = EXCLUDED.trailer, seal = EXCLUDED.seal, notes = EXCLUDED.notes,
             updated_at = now()`,
      [
        req.params.id,
        req.session.driverId,
        b.odoStart,
        b.odoEnd,
        b.fuel ?? null,
        String(b.trailer).slice(0, 10),
        b.seal ? String(b.seal).slice(0, 14) : null,
        String(b.notes || '').slice(0, 500),
      ]
    );
    if (!rowCount) return res.status(403).json({ message: 'That trip is not yours.' });
    return res.status(204).end();
  })
);

app.get(
  ['/api/v1/settlement', '/api/v2/settlement'],
  wrap(async (req, res) => {
    const period = await pool.query(
      `SELECT to_char(starts_on, 'YYYY-MM-DD') AS "from", to_char(ends_on, 'YYYY-MM-DD') AS "to",
              to_char(pays_on, 'YYYY-MM-DD') AS "paysOn"
         FROM settlement_period WHERE current_date BETWEEN starts_on AND ends_on`
    );
    const { from, to, paysOn } = period.rows[0];
    const { rows } = await pool.query(
      `SELECT to_char(worked_on, 'YYYY-MM-DD') AS day, item, amount::float8 AS amount
         FROM settlement_line
        WHERE driver_id = $1 AND worked_on BETWEEN $2 AND $3
        ORDER BY worked_on, id`,
      [req.session.driverId, from, to]
    );
    const total = rows.reduce((sum, r) => sum + Math.round(r.amount * 100), 0) / 100;
    return res.json({ from, to, paysOn, total, lines: rows });
  })
);

/* ------------------------------------------------------------------ */
/* Detention                                                           */
/* ------------------------------------------------------------------ */

/* Wall clock to wall clock at the stop, so the zone drops out. */
function priceClaim(arrived, departed) {
  const minutes = (Date.parse(`${departed}Z`) - Date.parse(`${arrived}Z`)) / 60000;
  const blocks = Math.min(
    DETENTION.maxBlocks,
    Math.max(0, Math.floor((minutes - DETENTION.freeMinutes) / DETENTION.blockMinutes))
  );
  return { minutes, amount: blocks * DETENTION.blockRate };
}

function claimProblem(b) {
  if (!Number.isInteger(b.tripId) || !Number.isInteger(b.stopId)) return 'Pick the trip and the stop.';
  if (!BOL.test(b.bol || '')) return 'That bill of lading number is not one of ours.';
  if (!WALL_CLOCK.test(b.arrived || '') || !WALL_CLOCK.test(b.departed || '')) return 'Check the times.';
  const { minutes } = priceClaim(b.arrived, b.departed);
  if (!(minutes > 0 && minutes <= 1440)) return 'Check the times.';
  if (!REASONS.has(b.reason)) return 'Pick what held you up.';
  return null;
}

/*
 * The driver comes from the session, never from the body. Relay and team loads
 * have more than one driver and dispatch moves them late, so we check that the
 * stop is on the trip but not who was assigned; payroll looks at that.
 */
async function saveClaim(driverId, b, key) {
  const { minutes, amount } = priceClaim(b.arrived, b.departed);
  const made = await pool.query(
    `INSERT INTO detention_claim
       (driver_id, trip_id, stop_id, bol, arrived, departed, reason, minutes, amount, idempotency_key)
     SELECT $1, s.trip_id, s.id, $4, $5, $6, $7, $8, $9, $10
       FROM stop s WHERE s.id = $3 AND s.trip_id = $2
     ON CONFLICT (idempotency_key) DO NOTHING
     RETURNING id, amount::float8 AS amount`,
    [driverId, b.tripId, b.stopId, b.bol, b.arrived, b.departed, b.reason, minutes, amount, key]
  );
  if (made.rows.length) return { status: 201, claim: made.rows[0] };
  if (key) {
    const old = await pool.query(
      `SELECT id, amount::float8 AS amount FROM detention_claim
        WHERE idempotency_key = $1 AND driver_id = $2`,
      [key, driverId]
    );
    if (old.rows.length) return { status: 200, claim: old.rows[0] };
  }
  return { status: 422, claim: { message: 'That stop is not on that trip.' } };
}

app.post(
  '/api/v1/detention',
  wrap(async (req, res) => {
    if (!v1ClaimsOpen) return res.status(410).json({ message: 'Update DriverLine to send claims.' });
    const problem = claimProblem(req.body);
    if (problem) return res.status(422).json({ message: problem });
    const { status, claim } = await saveClaim(req.session.driverId, req.body, null);
    return res.status(status).json(claim);
  })
);

app.post(
  '/api/v2/detention',
  wrap(async (req, res) => {
    const key = req.get('Idempotency-Key');
    if (!key || key.length > 64) return res.status(400).json({ message: 'Missing idempotency key.' });
    const problem = claimProblem(req.body);
    if (problem) return res.status(422).json({ message: problem });
    const { status, claim } = await saveClaim(req.session.driverId, req.body, key);
    return res.status(status).json(claim);
  })
);

app.get(
  ['/api/v1/detention', '/api/v2/detention'],
  wrap(async (req, res) => {
    const { rows } = await pool.query(
      `SELECT c.id, s.facility, to_char(c.arrived, 'YYYY-MM-DD') AS day, c.minutes,
              c.amount::float8 AS amount, c.status
         FROM detention_claim c JOIN stop s ON s.id = c.stop_id
        WHERE c.driver_id = $1 AND c.created_at > now() - interval '45 days'
        ORDER BY c.created_at DESC LIMIT 25`,
      [req.session.driverId]
    );
    return res.json({ claims: rows });
  })
);

app.use('/api', (req, res) => res.status(404).json({ message: 'Not found.' }));

/* ------------------------------------------------------------------ */
/* App shell and errors                                                */
/* ------------------------------------------------------------------ */

app.get('*', (req, res) => {
  res.set('Cache-Control', 'no-cache');
  res.sendFile(path.join(DIST, 'index.html'));
});

// eslint-disable-next-line no-unused-vars
app.use((err, req, res, next) => {
  const status = err.status || err.statusCode || 500;
  if (status >= 500) console.error(req.method, req.path, err);
  res.status(status).json({ message: status === 404 ? 'Not found.' : 'Something went wrong. Try again.' });
});

app.listen(PORT, () => console.log(`DriverLine on ${PORT} (${process.env.NODE_ENV})`));
```

## sw-3.8.js

[Open the file](inputs/sw-3.8.js) · JavaScript code, 1 KB

```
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
```

## sw.js

[Open the file](inputs/sw.js) · JavaScript code, 3 KB

```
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
```
