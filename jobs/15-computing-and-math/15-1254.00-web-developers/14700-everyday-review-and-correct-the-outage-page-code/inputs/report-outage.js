/* Catoctin Potomac Energy - outage center
 * Fenwick Row Digital, build 0.9.3
 */

var API = 'https://outage-stg.fenwickrow.com/api/outage/v2';

var areas = [];
var sortKey = 'customersOut';
var sortDir = -1;

var STATUS_TEXT = {
  assessing: 'Assessing damage',
  assigned: 'Crew assigned',
  onsite: 'Crew on site'
};

function initPage() {
  loadAreas();
  // the feed is rebuilt every five minutes
  setInterval(loadAreas, 300000);
}

/* ---------- formatting ---------- */

// 12345 -> 12,345
function fmtNumber(n) {
  return String(n).replace(/(?<=\d)(?=(?:\d{3})+$)/g, ',');
}

// feed times arrive as "2026-02-03 18:30", Eastern
function fmtTime(value) {
  if (value == null) {
    return 'Not yet known';
  }
  return new Date(value).toLocaleString('en-US', {
    weekday: 'short',
    month: 'short',
    day: 'numeric',
    hour: 'numeric',
    minute: '2-digit'
  });
}

/* ---------- current outages ---------- */

async function loadAreas() {
  try {
    const res = await fetch(API + '/areas', { signal: AbortSignal.timeout(8000) });
    const data = await res.json();
    console.log('areas loaded', data);
    areas = data.areas;
    document.getElementById('updated').innerHTML = 'Updated ' + fmtTime(data.updatedAt);
    renderTiles();
    renderTable();
  } catch (err) {
    console.log(err);
  }
}

function renderTiles() {
  const groups = Object.groupBy(areas, a => a.jurisdiction);
  let html = '';
  for (const name in groups) {
    const out = groups[name].reduce((sum, a) => sum + a.customersOut, 0);
    html += `<div class="ro-tile"><span class="ro-tile__count">${fmtNumber(out)}</span><span class="ro-tile__name">${name}</span></div>`;
  }
  document.getElementById('tiles').innerHTML = html;
}

function sortBy(key) {
  if (key == sortKey) {
    sortDir = -sortDir;
  } else {
    sortKey = key;
    sortDir = key == 'customersOut' ? -1 : 1;
  }
  renderTable();
}

function compareAreas(a, b) {
  const x = a[sortKey];
  const y = b[sortKey];
  // areas with no estimate go last either way
  if (x == null || y == null) {
    return (x == null) - (y == null);
  }
  if (x == y) {
    return 0;
  }
  return (x > y ? 1 : -1) * sortDir;
}

function renderTable() {
  const zip = document.getElementById('zip').value.trim();
  const rows = areas
    .filter(a => zip.length < 5 || a.zips.includes(zip))
    .toSorted(compareAreas);

  let html = '';
  rows.forEach(a => {
    html += `<tr>
      <td data-label="Area">${a.areaName}</td>
      <td data-label="County or district">${a.jurisdiction}</td>
      <td data-label="Customers out" class="ro-num">${fmtNumber(a.customersOut)} of ${fmtNumber(a.customersServed)}</td>
      <td data-label="Status"><span class="ro-status ro-status--${a.crewStatus}">${STATUS_TEXT[a.crewStatus]}</span></td>
      <td data-label="Estimated restoration">${fmtTime(a.estimatedRestoration)}</td>
    </tr>`;
  });
  document.getElementById('outageRows').innerHTML = html;
  document.getElementById('noMatch').style.display = rows.length == 0 ? 'block' : 'none';
}

// function renderMap() {
//   var map = L.map('map').setView([38.95, -76.98], 10);
//   areas.forEach(function (a) {
//     L.circle([a.lat, a.lng], { radius: a.customersOut * 2 }).addTo(map);
//   });
// }

/* ---------- report form ---------- */

function checkForm(form) {
  var ok = true;
  var rules = {
    streetAddress: /\S{1,}/,
    zip: /^\d{5}$/,
    phone: /^\D*(\d\D*){10}$/,
    accountNumber: /^(\d{10})?$/
  };
  for (const name in rules) {
    const field = form.elements[name];
    const good = rules[name].test(field.value);
    field.parentNode.classList.toggle('is-bad', !good);
    if (!good) {
      ok = false;
    }
  }
  return ok;
}

async function sendReport(event) {
  event.preventDefault();
  const form = event.target;
  if (!checkForm(form)) {
    return;
  }

  const payload = Object.fromEntries(new FormData(form));
  payload.smsOptIn = form.elements.smsOptIn.checked;
  payload.phone = payload.phone.replace(/\D/g, '');
  payload.noticedAt = payload.noticedAt || null;
  console.log('sending report', payload);

  document.getElementById('spinner').style.display = 'block';

  const res = await fetch(API + '/reports', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  const reply = await res.json();

  document.getElementById('spinner').style.display = 'none';
  form.style.display = 'none';
  const box = document.getElementById('confirm');
  box.style.display = 'block';
  box.innerHTML = `<h3>Thank you. We have your report.</h3>
    <p>Report number <strong>${reply.reportId}</strong> for ${payload.streetAddress}.</p>
    <p>Area: ${reply.areaName}. Estimated restoration: ${fmtTime(reply.estimatedRestoration)}.</p>`;
}
