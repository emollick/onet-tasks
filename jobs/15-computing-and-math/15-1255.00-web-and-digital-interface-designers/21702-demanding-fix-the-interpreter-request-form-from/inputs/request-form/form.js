/* Pinnacle Hill Interpreting - request form v3.1.1
   Posts to the booking system. Field names have to match Sven's notes. */
(function () {

  var API = 'https://booking.pinnaclehillinterpreting.com/api/requests';

  // Opened from your own computer or from staging: nothing is really sent.
  // The page waits a couple of seconds like the real server does, always says yes,
  // and prints what it would have sent at the bottom of the page.
  var PREVIEW = location.protocol === 'file:' ||
                location.hostname === 'localhost' ||
                location.hostname === '127.0.0.1' ||
                location.hostname.indexOf('staging.') === 0;

  var form = document.getElementById('req');
  var step = 1;
  var sentInPreview = [];

  function $(id) { return document.getElementById(id); }
  function v(id) { return $(id).value.trim(); }
  function mode() {
    var r = form.querySelector('input[name=comm_mode]:checked');
    return r ? r.value : '';
  }
  function mins(t) { var p = t.split(':'); return (+p[0]) * 60 + (+p[1]); }

  // FormTrail. It picks up the page address by itself with every event.
  function track(name, detail) {
    if (window.ft) { window.ft('event', name, { step: step, detail: detail || '' }); }
  }

  /* ---------- dates ---------- */

  function prettyDate(ymd) {
    return new Date(ymd).toLocaleDateString('en-US',
      { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });
  }
  function prettyTime(t) {
    var h = +t.split(':')[0], m = t.split(':')[1];
    return ((h % 12) || 12) + ':' + m + (h < 12 ? ' AM' : ' PM');
  }

  // no booking in the past
  var today = new Date().toISOString().slice(0, 10);
  $('appt_date').min = today;

  /* ---------- checking ---------- */

  var NAME  = /^[A-Za-z. ]+$/;
  var EMAIL = /^[\w.]+@\w+\.\w{2,3}$/;
  var PHONE = /^\d{3}-\d{3}-\d{4}$/;

  function msg(t) {
    $('formMsg').textContent = t;
    $('formMsg').className = t ? 'on' : '';
  }

  function checkStep(n) {
    var ok = true;
    var box = form.querySelector('[data-step="' + n + '"]');

    function bad(el, why) {
      ok = false;
      el.classList.add('bad');
      track('error', el.id + ':' + why);
    }

    box.querySelectorAll('.bad').forEach(function (el) { el.classList.remove('bad'); });

    box.querySelectorAll('[data-req]').forEach(function (el) {
      if (el.type !== 'time' && !el.value.trim()) { bad(el, 'empty'); }
    });

    if (n === 1) {
      if (v('req_name') && !NAME.test(v('req_name'))) { bad($('req_name'), 'bad_name'); }
      if (v('email') && !EMAIL.test(v('email')))      { bad($('email'), 'bad_email'); }
      if (v('phone') && !PHONE.test(v('phone')))      { bad($('phone'), 'bad_phone'); }
    }
    if (n === 2) {
      if (v('appt_date') && v('appt_date') < today) { bad($('appt_date'), 'past_date'); }
      ['start_time', 'end_time'].forEach(function (id) {
        if (!$(id).checkValidity() || !v(id)) { bad($(id), 'bad_time ' + (v(id) || 'blank')); }
      });
      if (v('start_time') && v('end_time') && mins(v('end_time')) <= mins(v('start_time'))) {
        bad($('end_time'), 'end_before_start ' + v('start_time') + '-' + v('end_time'));
      }
    }
    if (n === 3) {
      if (v('consumer') && !NAME.test(v('consumer'))) { bad($('consumer'), 'bad_name'); }
    }

    msg(ok ? '' : 'Please check the highlighted fields.');
    return ok;
  }

  /* ---------- moving between steps ---------- */

  function showStep(n) {
    step = n;
    form.querySelectorAll('.step').forEach(function (el) {
      el.classList.toggle('on', +el.getAttribute('data-step') === n);
    });
    document.querySelectorAll('.dot').forEach(function (el) {
      el.classList.toggle('on', +el.getAttribute('data-dot') === n);
    });
    if (n === 4) { buildReview(); }
    syncUrl();
    track('step_view');
  }

  // v3.1: put the step in the address so FormTrail can show us where people stop,
  // and who it's for, so Bernice can find it when somebody calls in halfway through
  function syncUrl() {
    var q = '?step=' + step;
    if (v('org'))      { q += '&org=' + encodeURIComponent(v('org')); }
    if (v('consumer')) { q += '&for=' + encodeURIComponent(v('consumer')); }
    if (v('setting'))  { q += '&setting=' + v('setting'); }
    try { history.replaceState(null, '', q); } catch (e) {}
  }

  form.querySelectorAll('[data-next]').forEach(function (b) {
    b.addEventListener('click', function () { if (checkStep(step)) { showStep(step + 1); } });
  });
  form.querySelectorAll('[data-back]').forEach(function (b) {
    b.addEventListener('click', function () { msg(''); showStep(step - 1); });
  });

  /* ---------- v3.1: keep answers so nobody has to type them twice ---------- */

  function saveDraft() {
    var d = {};
    form.querySelectorAll('input, select, textarea').forEach(function (el) {
      if (el.type === 'radio') { if (el.checked) { d[el.name] = el.value; } }
      else { d[el.id] = el.value; }
    });
    localStorage.setItem('ph_draft', JSON.stringify(d));
  }
  function loadDraft() {
    var d = JSON.parse(localStorage.getItem('ph_draft') || '{}');
    Object.keys(d).forEach(function (k) {
      if (k === 'comm_mode') {
        var r = form.querySelector('input[name=comm_mode][value="' + d[k] + '"]');
        if (r) { r.checked = true; }
      } else if ($(k)) { $(k).value = d[k]; }
    });
  }
  form.addEventListener('input', saveDraft);
  form.addEventListener('change', saveDraft);

  /* ---------- estimate ---------- */

  function estimate() {
    var hrs = (mins(v('end_time')) - mins(v('start_time'))) / 60;
    if (hrs < 2) { hrs = 2; }                                  // two-hour minimum
    var day = new Date(v('appt_date')).getDay();               // 0 Sunday, 6 Saturday
    var rate = 85;
    if (day === 0 || day === 6 || mins(v('start_time')) >= 17 * 60) { rate = 120; }
    if (v('setting') === 'legal') { rate += 15; }
    return hrs * rate;
  }

  /* ---------- review ---------- */

  function line(k, t) {
    var r = document.createElement('div'); r.className = 'r';
    var a = document.createElement('div'); a.className = 'k'; a.textContent = k;
    var b = document.createElement('div'); b.textContent = t || '-';
    r.appendChild(a); r.appendChild(b);
    $('review').appendChild(r);
  }
  function chosen(id) { return $(id).options[$(id).selectedIndex].text; }

  function buildReview() {
    $('review').innerHTML = '';
    line('Your name', v('req_name'));
    line('Organization', v('org'));
    line('Email', v('email'));
    line('Phone', v('phone'));
    line('Best way to reach you', chosen('contact_method'));
    line('Date', prettyDate(v('appt_date')));
    line('Time', prettyTime(v('start_time')) + ' to ' + prettyTime(v('end_time')));
    line('Kind of appointment', chosen('setting'));
    line('Where', v('address') + (v('room') ? ', ' + v('room') : ''));
    line('Interpreter for', v('consumer'));
    line('Communication', mode());
    line('Deaf interpreter (CDI)', chosen('cdi'));
    line('Interpreter preferences', v('preferred'));
    line('Notes', v('notes'));
    $('est').textContent = '$' + estimate().toFixed(2);
  }

  /* ---------- sending ---------- */

  function buildPayload() {
    var start = new Date(v('appt_date') + 'T' + v('start_time'));
    return {
      client_ref: 'WEB-' + Date.now(),
      requester_name: v('req_name'),
      org: v('org'),
      email: v('email'),
      phone: v('phone'),
      contact_method: v('contact_method'),
      appt_date: start.toISOString().slice(0, 10),
      start_time: v('start_time'),
      end_time: v('end_time'),
      setting: v('setting'),
      address: v('address'),
      room: v('room'),
      consumer_name: v('consumer'),
      comm_mode: mode(),
      cdi: v('cdi'),
      preferred: v('preferred'),
      notes: v('notes'),
      estimate_shown: estimate()
    };
  }

  function post(payload) {
    if (PREVIEW) {
      return new Promise(function (resolve) {
        setTimeout(function () {
          sentInPreview.push(payload);
          $('previewBox').className = 'preview on';
          $('previewBox').innerHTML = '<b>Preview only. Nothing was sent. Requests this page would have made: ' +
            sentInPreview.length + '</b><pre></pre>';
          $('previewBox').querySelector('pre').textContent = JSON.stringify(sentInPreview, null, 2);
          resolve({ ok: true, booking_no: 'PREVIEW' });
        }, 2500);
      });
    }
    return fetch(API, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    }).then(function (r) {
      return r.json().then(function (j) { j.ok = r.ok; return j; });
    });
  }

  $('send').addEventListener('click', function () {
    post(buildPayload()).then(function (res) {
      if (!res.ok) { throw res; }
      track('submit_ok', res.booking_no);
      form.style.display = 'none';
      document.querySelector('.steps').style.display = 'none';
      $('doneText').textContent = 'Your booking number is ' + res.booking_no + '. We have you down for ' +
        prettyDate(v('appt_date')) + ' at ' + prettyTime(v('start_time')) +
        '. Bernice will be in touch once an interpreter is assigned.';
      $('done').className = 'done on';
    }).catch(function () {
      track('submit_failed');
      msg('Something went wrong. Please try again.');
      form.reset();
      showStep(1);
    });
  });

  /* ---------- start ---------- */

  loadDraft();
  showStep(1);

})();
