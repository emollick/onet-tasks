/* Catoctin Potomac Energy - outage center
 * Fenwick Row Digital, build 0.9.3, corrected in WS-014 review
 */

(function () {
  'use strict';

  const API = '/api/outage/v2';
  const PHONE_TEXT = '1-888-555-0142';
  const PHONE_LINK = 'tel:+18885550142';
  const REFRESH_EVERY = 300000; // the feed is rebuilt every five minutes
  const AREAS_TIME_LIMIT = 8000;
  const REPORT_TIME_LIMIT = 15000;

  const STATUS_TEXT = {
    assessing: 'Assessing damage',
    assigned: 'Crew assigned',
    onsite: 'Crew on site'
  };

  // Every field that has a place for an error message in the page, in page order
  const ERROR_FIELDS = ['problemType', 'streetAddress', 'zip', 'phone', 'accountNumber', 'noticedAt', 'notes'];

  const byId = id => document.getElementById(id);
  const form = byId('reportForm');

  let areas = null; // null until the feed has been read once
  let areasTime = '';
  let loading = false;
  let sending = false;
  let sortKey = 'customersOut';
  let sortDir = -1;

  /* ---------- helpers ---------- */

  function make(tag, className, text) {
    const node = document.createElement(tag);
    if (className) {
      node.className = className;
    }
    if (text != null) {
      node.textContent = text;
    }
    return node;
  }

  // 12345 -> 12,345
  function fmtNumber(n) {
    return Number(n).toLocaleString('en-US');
  }

  // Feed times arrive as "2026-02-03 18:30", Eastern, and are shown with the same
  // clock time. They are built and formatted as UTC so that the time zone of the
  // device never moves them.
  function fmtTime(value) {
    const parts = /^(\d{4})-(\d{2})-(\d{2})[ T](\d{2}):(\d{2})/.exec(value);
    if (!parts) {
      return 'Not yet known';
    }
    const [year, month, day, hour, minute] = parts.slice(1).map(Number);
    return new Date(Date.UTC(year, month - 1, day, hour, minute)).toLocaleString('en-US', {
      weekday: 'short',
      month: 'short',
      day: 'numeric',
      hour: 'numeric',
      minute: '2-digit',
      timeZone: 'UTC'
    });
  }

  // The time limit covers the whole reply, not only its first byte.
  // The body is read only for the statuses that carry JSON.
  async function request(path, timeLimit, options) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeLimit);
    try {
      const res = await fetch(API + path, { ...options, signal: controller.signal });
      const body = res.ok || res.status === 422 ? await res.json() : null;
      return { status: res.status, body };
    } finally {
      clearTimeout(timer);
    }
  }

  /* ---------- current outages ---------- */

  async function loadAreas() {
    if (loading) {
      return;
    }
    loading = true;
    const updated = byId('updated');
    try {
      const { status, body } = await request('/areas', AREAS_TIME_LIMIT);
      if (status !== 200 || !Array.isArray(body.areas)) {
        throw new Error('Areas feed not available');
      }
      areas = body.areas;
      areasTime = fmtTime(body.updatedAt);
      updated.textContent = `Updated ${areasTime}`;
      renderTiles();
      renderTable();
    } catch {
      updated.textContent = areas
        ? `We could not refresh this list. It was last updated ${areasTime}. Select Refresh to try again, or call ${PHONE_TEXT}.`
        : `Outage information is not available right now. Select Refresh to try again, or call ${PHONE_TEXT}.`;
    } finally {
      loading = false;
    }
  }

  function refreshNow() {
    if (!loading) {
      byId('updated').textContent = 'Loading outage information…';
      loadAreas();
    }
  }

  function renderTiles() {
    const totals = new Map();
    areas.forEach(a => {
      totals.set(a.jurisdiction, (totals.get(a.jurisdiction) || 0) + a.customersOut);
    });
    const tiles = [];
    totals.forEach((out, name) => {
      const tile = make('div', 'ro-tile');
      tile.append(
        make('span', 'ro-tile__count', fmtNumber(out)),
        make('span', 'ro-tile__name', name)
      );
      tiles.push(tile);
    });
    byId('tiles').replaceChildren(...tiles);
  }

  function sortBy(key) {
    if (key === sortKey) {
      sortDir = -sortDir;
    } else {
      sortKey = key;
      sortDir = key === 'customersOut' ? -1 : 1;
    }
    document.querySelectorAll('.ro-sort').forEach(button => {
      const heading = button.closest('th');
      if (button.dataset.sort === sortKey) {
        heading.setAttribute('aria-sort', sortDir === 1 ? 'ascending' : 'descending');
      } else {
        heading.removeAttribute('aria-sort');
      }
    });
    renderTable();
  }

  function compareAreas(a, b) {
    const x = a[sortKey];
    const y = b[sortKey];
    // areas with no estimate go last either way
    if (x == null || y == null) {
      return (x == null) - (y == null);
    }
    if (x === y) {
      return 0;
    }
    return (x > y ? 1 : -1) * sortDir;
  }

  function makeCell(tag, label, content, className) {
    const cell = make(tag, className);
    cell.dataset.label = label;
    cell.setAttribute('role', tag === 'th' ? 'rowheader' : 'cell');
    if (tag === 'th') {
      cell.scope = 'row';
    }
    cell.append(content);
    return cell;
  }

  function makeRow(a) {
    const row = make('tr');
    row.setAttribute('role', 'row');
    const status = make('span', 'ro-status', STATUS_TEXT[a.crewStatus] || 'Not yet known');
    if (a.crewStatus === 'onsite' || a.crewStatus === 'assigned') {
      status.classList.add(`ro-status--${a.crewStatus}`);
    }
    row.append(
      makeCell('th', 'Area', a.areaName),
      makeCell('td', 'County or district', a.jurisdiction),
      makeCell('td', 'Customers out', `${fmtNumber(a.customersOut)} of ${fmtNumber(a.customersServed)}`, 'ro-num'),
      makeCell('td', 'Status', status),
      makeCell('td', 'Estimated restoration', fmtTime(a.estimatedRestoration))
    );
    return row;
  }

  function renderTable() {
    // Until the feed has been read, say nothing about a ZIP code.
    if (!areas) {
      return;
    }
    const zip = byId('zipFilter').value.trim();
    const rows = areas
      .filter(a => zip.length < 5 || a.zips.includes(zip))
      .sort(compareAreas);
    byId('outageRows').replaceChildren(...rows.map(makeRow));

    const noMatch = byId('noMatch');
    const message = areas.length === 0
      ? 'No outages are recorded at this time. If your power is out, please report it below.'
      : 'No outages are recorded for that ZIP code. If your power is out, please report it below.';
    if (noMatch.textContent !== message) {
      noMatch.textContent = message;
    }
    noMatch.hidden = rows.length > 0;
  }

  /* ---------- report form ---------- */

  function showWireWarning() {
    byId('wireWarning').hidden = form.elements.problemType.value !== 'wire';
  }

  function controlFor(name) {
    // a set of radio buttons comes back as a list, so take the one selected
    return name === 'problemType'
      ? form.querySelector('[name="problemType"]:checked')
      : form.elements[name];
  }

  // An empty message clears the error.
  function setError(name, message) {
    const slot = byId(`${name}-error`);
    slot.textContent = message;
    slot.hidden = !message;
    if (name !== 'problemType') {
      const control = controlFor(name);
      control.closest('.ro-field').classList.toggle('ro-field--bad', Boolean(message));
      if (message) {
        control.setAttribute('aria-invalid', 'true');
      } else {
        control.removeAttribute('aria-invalid');
      }
    }
  }

  // errors: field name -> message. Focus goes to the first field in error.
  function showErrors(errors) {
    ERROR_FIELDS.forEach(name => setError(name, errors[name] || ''));
    const first = ERROR_FIELDS.find(name => errors[name]);
    if (first) {
      controlFor(first).focus();
    }
  }

  // The text is followed by the outage number as a link. No text hides the message.
  function showFailure(text) {
    const box = byId('sendError');
    box.replaceChildren();
    if (text) {
      const link = make('a', '', PHONE_TEXT);
      link.href = PHONE_LINK;
      box.append(`${text} `, link, '.');
    }
    box.hidden = !text;
  }

  function readForm() {
    const payload = Object.fromEntries(new FormData(form));
    payload.streetAddress = payload.streetAddress.trim();
    payload.zip = payload.zip.trim();
    payload.accountNumber = payload.accountNumber.trim();
    // autofill often adds the country code, as in +1 (202) 555-0100
    payload.phone = payload.phone.replace(/\D/g, '').replace(/^1(?=\d{10}$)/, '');
    payload.noticedAt = payload.noticedAt || null;
    payload.smsOptIn = form.elements.smsOptIn.checked;
    return payload;
  }

  function checkReport(payload) {
    const errors = {};
    if (!payload.streetAddress) {
      errors.streetAddress = 'Enter the street address where you see the problem.';
    }
    if (!/^\d{5}$/.test(payload.zip)) {
      errors.zip = 'Enter a ZIP code of 5 digits.';
    }
    if (!/^\d{10}$/.test(payload.phone)) {
      errors.phone = 'Enter a phone number of 10 digits, area code first.';
    }
    if (!/^(\d{10})?$/.test(payload.accountNumber)) {
      errors.accountNumber = 'Enter all 10 digits, or leave this field empty.';
    }
    return errors;
  }

  function setSending(on) {
    sending = on;
    byId('sendBtn').disabled = on;
    byId('spinner').hidden = !on;
    byId('sendStatus').textContent = on ? 'Sending your report…' : '';
  }

  function showConfirmation(payload, reply) {
    const heading = make('h3', '', 'Thank you. We have your report.');
    heading.tabIndex = -1;
    const number = make('p');
    number.append('Report number ', make('strong', '', reply.reportId), ` for ${payload.streetAddress}.`);
    const area = make('p', '', `Area: ${reply.areaName}. Estimated restoration: ${fmtTime(reply.estimatedRestoration)}.`);

    // Nothing the customer typed stays behind on a shared computer.
    form.reset();
    showWireWarning();
    form.hidden = true;

    const box = byId('confirm');
    box.replaceChildren(heading, number, area);
    box.hidden = false;
    heading.focus();
  }

  // 422: show each message by its field, and anything else by the button.
  function showRejection(reply) {
    const list = reply && Array.isArray(reply.errors) ? reply.errors : [];
    const errors = {};
    const others = [];
    list.forEach(({ field, message }) => {
      if (ERROR_FIELDS.includes(field)) {
        errors[field] = message;
      } else {
        others.push(message);
      }
    });
    if (others.length > 0 || list.length === 0) {
      showFailure(`${others.join(' ') || 'We could not accept this report.'} Your report was not sent. If you need help, call`);
      byId('sendBtn').focus();
    }
    showErrors(errors);
  }

  async function sendReport(event) {
    event.preventDefault();
    if (sending) {
      return;
    }
    showFailure('');
    const payload = readForm();
    const errors = checkReport(payload);
    showErrors(errors);
    if (Object.keys(errors).length > 0) {
      return;
    }

    setSending(true);
    let result;
    try {
      result = await request('/reports', REPORT_TIME_LIMIT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
    } catch {
      result = { status: 0, body: null };
    }
    setSending(false);

    if (result.status === 201) {
      showConfirmation(payload, result.body);
    } else if (result.status === 422) {
      showRejection(result.body);
    } else {
      showFailure(result.status === 503
        ? 'We cannot take reports online right now, and your report was not sent. Please call'
        : 'We could not confirm that your report reached us. What you typed is still here. Please try again, or call');
      byId('sendBtn').focus();
    }
  }

  /* ---------- start ---------- */

  byId('refreshBtn').addEventListener('click', refreshNow);
  byId('zipFilter').addEventListener('input', renderTable);
  document.querySelectorAll('.ro-sort').forEach(button => {
    button.addEventListener('click', () => sortBy(button.dataset.sort));
  });
  form.addEventListener('change', showWireWarning);
  form.addEventListener('submit', sendReport);
  // Browsers may put back earlier answers when the page is reloaded or reopened.
  window.addEventListener('pageshow', () => {
    showWireWarning();
    renderTable();
  });

  loadAreas();
  setInterval(loadAreas, REFRESH_EVERY);
})();
