/* Corvina Park & Fly - site.js - build 2026.11.2 */
(function () {
  'use strict';

  window.dataLayer = window.dataLayer || [];

  // Staging clock. Production build uses the server time.
  var NOW = Date.UTC(2026, 10, 17, 9, 0);

  var MIN = 60000, DAY = 1440;
  var MAX_DAYS = 30, NOTICE_MIN = 120, GRACE_MIN = 60;

  // amounts in cents
  var LOTS = [
    { code: 'LAX-CEN', airport: 'LAX', name: 'LAX Century', address: '5790 W. Century Blvd., Los Angeles, CA 90045', ev: true, rates: { self: 2400, covered: 3100, valet: 3900 }, fee: 425, tax: 10 },
    { code: 'LAX-AVI', airport: 'LAX', name: 'LAX Aviation', address: '9925 Aviation Blvd., Los Angeles, CA 90045', ev: false, rates: { self: 1900, valet: 2800 }, fee: 425, tax: 10 },
    { code: 'BUR-HWY', airport: 'BUR', name: 'Burbank Hollywood Way', address: '2940 N. Hollywood Way, Burbank, CA 91505', ev: true, rates: { self: 2200, covered: 2700 }, fee: 300, tax: 12 },
    { code: 'ONT-APD', airport: 'ONT', name: 'Ontario Airport Drive', address: '2155 E. Airport Dr., Ontario, CA 91761', ev: false, rates: { self: 1400, covered: 1900 }, fee: 0, tax: 0 },
    { code: 'SNA-MAC', airport: 'SNA', name: 'Orange County MacArthur', address: '18755 MacArthur Blvd., Irvine, CA 92612', ev: true, rates: { self: 1800, valet: 2600 }, fee: 200, tax: 0 }
  ];
  var TYPES = { self: 'Self-park', covered: 'Covered', valet: 'Valet' };
  var OVERSIZE = 800;
  var HOLIDAY = { perDay: 600, from: Date.UTC(2026, 10, 24), to: Date.UTC(2026, 10, 30) };
  var PROMOS = {
    HOLIDAY10: { pct: 10, minDays: 3, from: Date.UTC(2026, 10, 17), until: Date.UTC(2027, 0, 5) },
    CREW20: { pct: 20, airports: ['LAX', 'BUR'] },
    FALL15: { pct: 15, until: Date.UTC(2026, 10, 1) }
  };

  function $(id) { return document.getElementById(id); }
  function money(c) { return (c < 0 ? '−' : '') + '$' + (Math.abs(c) / 100).toFixed(2); }
  function stamp(d, t) {
    var a = d.split('-'), b = t.split(':');
    return Date.UTC(+a[0], a[1] - 1, +a[2], +b[0], +b[1]);
  }
  function showWhen(ts) {
    return new Date(ts).toLocaleString('en-US', { timeZone: 'UTC', weekday: 'short', month: 'short', day: 'numeric', year: 'numeric', hour: 'numeric', minute: '2-digit' });
  }

  /* ---------- menu ---------- */
  var menuBtn = $('menuBtn'), nav = $('siteNav');
  function setMenu(open) {
    nav.classList.toggle('open', open);
    nav.setAttribute('aria-expanded', String(open));
  }
  menuBtn.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); menuBtn.focus(); }
  });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });

  /* ---------- field errors ---------- */
  function setError(input, msg) {
    var id = input.id + 'Err', p = $(id);
    if (!msg) {
      if (p) p.remove();
      input.removeAttribute('aria-invalid');
      input.removeAttribute('aria-describedby');
      return;
    }
    if (!p) {
      p = document.createElement('p');
      p.id = id;
      p.className = 'error';
      input.insertAdjacentElement('afterend', p);
    }
    p.textContent = msg;
    input.setAttribute('aria-invalid', 'true');
    input.setAttribute('aria-describedby', id);
  }
  function applyErrors(inputs, errs) {
    var first = null;
    inputs.forEach(function (i) {
      setError(i, errs[i.id]);
      if (errs[i.id] && !first) first = i;
    });
    if (first) first.focus();
    return !first;
  }

  /* ---------- search ---------- */
  var form = $('searchForm');
  if (!form) return;
  document.querySelectorAll('select.times').forEach(function (s) {
    for (var m = 0; m < DAY; m += 15) {
      var h = Math.floor(m / 60), mm = ('0' + m % 60).slice(-2);
      s.add(new Option((h % 12 || 12) + ':' + mm + (h < 12 ? ' AM' : ' PM'), ('0' + h).slice(-2) + ':' + mm));
    }
    s.value = '12:00';
  });

  function countDays(tIn, tOut) {
    var mins = (tOut - tIn) / MIN;
    return Math.max(1, Math.floor(mins / DAY) + (mins % DAY > GRACE_MIN ? 1 : 0));
  }
  function checkSearch() {
    var errs = {};
    if (!form.airport.value) errs.airport = 'Choose an airport.';
    if (!form.inDate.value) errs.inDate = 'Enter a drop-off date.';
    if (!form.outDate.value) errs.outDate = 'Enter a pick-up date.';
    if (form.inDate.value && !errs.inDate) {
      var tIn = stamp(form.inDate.value, form.inTime.value);
      if (tIn < NOW) errs.inDate = 'Drop-off must be in the future.';
      else if (tIn - NOW < NOTICE_MIN * MIN) errs.inDate = 'Reserve at least 2 hours before drop-off.';
      if (form.outDate.value) {
        var tOut = stamp(form.outDate.value, form.outTime.value);
        if (tOut <= tIn) errs.outDate = 'Pick-up must be after drop-off.';
        else if (countDays(tIn, tOut) > MAX_DAYS) errs.outDate = 'Online stays can be up to 30 days. Call (888) 555-0142 for longer.';
      }
    }
    return applyErrors([form.airport, form.inDate, form.outDate], errs);
  }
  form.addEventListener('submit', function (e) { if (!checkSearch()) e.preventDefault(); });

  if (!$('step1')) return;

  /* ---------- booking ---------- */
  var stay = null, promo = null, sent = false;
  var q = new URLSearchParams(location.search);
  if (q.has('airport')) {
    ['airport', 'inDate', 'inTime', 'outDate', 'outTime'].forEach(function (k) { if (q.get(k)) form[k].value = q.get(k); });
    if (checkSearch()) showResults();
  }

  function showStep(n) {
    [1, 2, 3].forEach(function (i) { $('step' + i).hidden = i !== n; });
    $('step' + n + 'Title').focus();
    window.scrollTo(0, 0);
  }

  function showResults() {
    var tIn = stamp(form.inDate.value, form.inTime.value), tOut = stamp(form.outDate.value, form.outTime.value);
    stay = { tIn: tIn, tOut: tOut, days: countDays(tIn, tOut) };
    var found = LOTS.filter(function (l) {
      return l.airport === form.airport.value && (!$('fCovered').checked || l.rates.covered) && (!$('fEv').checked || l.ev);
    });
    $('resultCount').textContent = found.length
      ? found.length + (found.length === 1 ? ' lot' : ' lots') + ' for ' + stay.days + (stay.days === 1 ? ' day' : ' days')
      : 'No lots at this airport match your filters. Clear a filter to see more.';
    $('resultList').innerHTML = found.map(function (l) {
      return '<li class="card"><h3>' + l.name + '</h3><p>' + l.address + (l.ev ? '<br>EV charging' : '') + '</p><div class="opts">' +
        Object.keys(l.rates).map(function (t) {
          return '<button type="button" class="btn alt" data-lot="' + l.code + '" data-type="' + t + '" aria-label="' + l.name + ', ' + TYPES[t] + ', ' + money(l.rates[t]) + ' per day">' + TYPES[t] + ' ' + money(l.rates[t]) + '/day</button>';
        }).join('') + '</div></li>';
    }).join('');
    $('results').hidden = false;
  }
  $('fCovered').addEventListener('change', showResults);
  $('fEv').addEventListener('change', showResults);

  $('resultList').addEventListener('click', function (e) {
    var b = e.target.closest('button[data-lot]');
    if (!b) return;
    stay.lot = LOTS.filter(function (l) { return l.code === b.dataset.lot; })[0];
    stay.type = b.dataset.type;
    clearPromo();
    $('staySummary').innerHTML = '<strong>' + stay.lot.name + ', ' + TYPES[stay.type] + '</strong><br>' + showWhen(stay.tIn) + ' to<br>' + showWhen(stay.tOut);
    window.dataLayer.push({ event: 'lot_select', lot_code: stay.lot.code, parking_type: stay.type, days: stay.days });
    showPrice();
    showStep(2);
  });

  function price() {
    var rate = stay.lot.rates[stay.type], p = { paid: 0, free: 0, holidayDays: 0 };
    for (var d = 0; d < stay.days; d++) {
      if ((d + 1) % 7 === 0) { p.free++; continue; }
      p.paid++;
      var start = stay.tIn + d * DAY * MIN;
      if (start >= HOLIDAY.from && start <= HOLIDAY.to) p.holidayDays++;
    }
    p.daily = p.paid * rate;
    p.holiday = p.holidayDays * HOLIDAY.perDay;
    p.discount = promo ? Math.round((p.daily + p.holiday) * PROMOS[promo].pct / 100) : 0;
    p.oversize = $('oversize').checked ? p.paid * OVERSIZE : 0;
    p.fee = stay.lot.fee;
    p.tax = Math.round((p.daily + p.holiday - p.discount + p.oversize) * stay.lot.tax / 100);
    p.total = p.daily + p.holiday - p.discount + p.oversize + p.fee + p.tax;
    return p;
  }

  function showPrice() {
    var p = price(), rows = [];
    function days(n) { return n + (n === 1 ? ' day' : ' days'); }
    rows.push([TYPES[stay.type] + ', ' + days(p.paid) + ' at ' + money(stay.lot.rates[stay.type]), money(p.daily)]);
    if (p.free) rows.push(['Free 7th day (' + days(p.free) + ')', money(0)]);
    if (p.holiday) rows.push(['Holiday surcharge, ' + days(p.holidayDays) + ' at ' + money(HOLIDAY.perDay), money(p.holiday)]);
    if (p.oversize) rows.push(['Oversize vehicle, ' + days(p.paid) + ' at ' + money(OVERSIZE), money(p.oversize)]);
    if (p.discount) rows.push(['Promo ' + promo, money(-p.discount)]);
    if (p.fee) rows.push(['Airport access fee', money(p.fee)]);
    if (p.tax) rows.push(['City parking tax (' + stay.lot.tax + '%)', money(p.tax)]);
    $('priceBody').innerHTML = rows.map(function (r) { return '<tr><th scope="row">' + r[0] + '</th><td>' + r[1] + '</td></tr>'; }).join('');
    $('total').textContent = money(p.total);
    $('priceLive').textContent = 'Total is now ' + money(p.total);
  }
  $('oversize').addEventListener('change', showPrice);

  /* ---------- promo ---------- */
  function clearPromo() {
    promo = null;
    $('promo').value = '';
    $('promoMsg').textContent = '';
    $('removePromo').hidden = true;
  }
  $('promoForm').addEventListener('submit', function (e) {
    e.preventDefault();
    var code = $('promo').value.trim().toUpperCase(), r = PROMOS[code], msg = '';
    if (!code) msg = 'Enter a promo code.';
    else if (!r) msg = 'We don’t recognize that code.';
    else if (r.until && stay.tIn >= r.until) msg = 'Code ' + code + ' has expired.';
    else if (r.from && stay.tIn < r.from) msg = 'Code ' + code + ' is not active yet.';
    else if (r.airports && r.airports.indexOf(stay.lot.airport) < 0) msg = 'Code ' + code + ' is not valid at this lot.';
    else if (r.minDays && stay.days < r.minDays) msg = 'Code ' + code + ' needs a stay of ' + r.minDays + ' days or more.';
    promo = msg ? null : code;
    $('promoMsg').textContent = msg || 'Code ' + code + ' applied.';
    $('removePromo').hidden = !promo;
    showPrice();
  });
  $('removePromo').addEventListener('click', function () { clearPromo(); showPrice(); $('promo').focus(); });
  $('changeBtn').addEventListener('click', function () { showStep(1); });

  /* ---------- details and confirmation ---------- */
  $('detailsForm').addEventListener('submit', function (e) {
    e.preventDefault();
    if (sent) return;
    var ids = ['firstName', 'lastName', 'email', 'mobile', 'plate'], v = {}, errs = {};
    ids.forEach(function (i) { v[i] = $(i).value.trim(); });
    if (!v.firstName) errs.firstName = 'Enter a first name.';
    if (!v.lastName) errs.lastName = 'Enter a last name.';
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.email)) errs.email = v.email ? 'Enter a valid email, like name@example.com.' : 'Enter an email address.';
    if (!/^1?\d{10}$/.test(v.mobile.replace(/[\s().+-]/g, ''))) errs.mobile = v.mobile ? 'Enter a 10-digit phone number.' : 'Enter a mobile phone number.';
    if (!/^[A-Za-z0-9 -]{2,8}$/.test(v.plate)) errs.plate = v.plate ? 'Use 2 to 8 letters and numbers.' : 'Enter a license plate.';
    if (!applyErrors(ids.map($), errs)) return;
    sent = true;
    var p = price(), no = 'CPF-' + stay.lot.code.slice(0, 3) + '-' + String((stay.tIn / MIN + p.total) % 1000000).padStart(6, '0');
    $('confNo').textContent = no;
    var list = [['Driver', v.firstName + ' ' + v.lastName], ['Lot', stay.lot.name + ', ' + TYPES[stay.type]], ['Address', stay.lot.address],
      ['Drop-off', showWhen(stay.tIn)], ['Pick-up', showWhen(stay.tOut)], ['Vehicle', v.plate.toUpperCase() + ' (' + $('plateState').value + ')'], ['Total due at the lot', money(p.total)]];
    $('confList').textContent = '';
    list.forEach(function (r) {
      var dt = document.createElement('dt'), dd = document.createElement('dd');
      dt.textContent = r[0]; dd.textContent = r[1];
      $('confList').append(dt, dd);
    });
    window.dataLayer.push({ event: 'reservation_complete', confirmation: no, lot_code: stay.lot.code, value: p.total / 100, currency: 'USD', promo_code: promo || '' });
    showStep(3);
  });
  $('printBtn').addEventListener('click', function () { window.print(); });
})();
