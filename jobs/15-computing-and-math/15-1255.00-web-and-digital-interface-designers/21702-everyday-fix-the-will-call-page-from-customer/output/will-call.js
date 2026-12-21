/* Beargrass Supply Company | Will Call order page  v4.3.1  2026-08-13
   Reads WC_DATA and calls WC_API.placeOrder(), both from will-call-data.js */

(function () {
  'use strict';

  var D = window.WC_DATA;
  var LEAD_MINUTES = 120;         // time we need to pull an order
  var LAST_PICKUP_MINUTES = 30;   // last pickup is this long before closing
  var BRANCH_ZONE = 'America/New_York';   // all ten branches are on Eastern time
  var PO_MAX = 22;                // longest PO the order service takes
  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];

  var lines = [];                 // [{ item: '101204', qty: 10 }, ...]
  var sending = false;            // true from Place order until the service answers

  function $(id) { return document.getElementById(id); }
  function money(n) { return '$' + n.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  function clock(hhmm) {
    var h = +hhmm.slice(0, 2), m = hhmm.slice(3);
    return ((h + 11) % 12 + 1) + ':' + m + (h < 12 ? ' AM' : ' PM');
  }
  function minutes(hhmm) { return +hhmm.slice(0, 2) * 60 + +hhmm.slice(3); }
  function toQty(text) { return Math.max(1, parseInt(text, 10) || 1); }
  function branch(id) {
    id = id || $('branch').value;
    return D.branches.filter(function (b) { return b.id === id; })[0];
  }

  /* today's date and the time of day at the branch, whatever the device clock is set to */
  function branchNow() {
    var p = {};
    new Intl.DateTimeFormat('en-US', {
      timeZone: BRANCH_ZONE, hourCycle: 'h23',
      year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit'
    }).formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
    return { date: p.year + '-' + p.month + '-' + p.day, minutes: p.hour * 60 + +p.minute };
  }
  function localDate(iso) {
    var a = iso.split('-');
    return new Date(+a[0], a[1] - 1, +a[2]);
  }

  /* menu ------------------------------------------------- */
  $('menuBtn').addEventListener('click', function () {
    var open = $('mainNav').classList.toggle('open');
    this.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  /* messages --------------------------------------------- */
  // What the line by the Place order button calls each box, in page order.
  var NAMES = {
    pickupDate: 'pickup date', pickupTime: 'pickup time', addItem: 'items',
    contactName: 'your name', mobile: 'mobile', poNumber: 'PO number'
  };
  var errors = {};                // { mobile: 'Enter a 10-digit ...' }
  var tried = false;              // true once Place order has been turned down

  function setError(id, text) {
    if (text) { errors[id] = text; } else { delete errors[id]; }
    $(id).classList.toggle('bad', !!text);
    if (text) { $(id).setAttribute('aria-invalid', 'true'); } else { $(id).removeAttribute('aria-invalid'); }
    if (id === 'addItem') {
      $('addMsg').textContent = text;
      $('addMsg').classList.toggle('bad', !!text);
    } else {
      $(id + 'Err').textContent = text;
    }
    if (tried) drawFormMsg();
  }

  function drawFormMsg() {
    var bad = Object.keys(NAMES).filter(function (id) { return errors[id]; });
    var text = '';
    if (bad.length === 1) text = 'Order not placed. ' + errors[bad[0]];
    if (bad.length > 1) {
      text = 'Order not placed. Please fix: ' + bad.map(function (id) { return NAMES[id]; }).join(', ') + '.';
    }
    if ($('formMsg').textContent !== text) $('formMsg').textContent = text;
  }

  /* branch ----------------------------------------------- */
  function drawBranch() {
    var b = branch();
    $('branchInfo').innerHTML =
      '<p><strong>' + esc(b.name) + '</strong></p>' +
      '<p>' + esc(b.address) + ' &nbsp;|&nbsp; ' + esc(b.phone) + '</p>' +
      '<p>Mon-Fri ' + clock(b.hours.weekday[0]) + ' - ' + clock(b.hours.weekday[1]) +
      ' &nbsp;|&nbsp; Sat ' + (b.hours.saturday ? clock(b.hours.saturday[0]) + ' - ' + clock(b.hours.saturday[1]) : 'closed') +
      ' &nbsp;|&nbsp; Sun closed</p>';
  }

  $('branch').addEventListener('change', function () {
    drawBranch();
    drawTimes();
    drawLines();             // items stay, stock and tax are for the new branch
    if (lines.length) {
      setError('addItem', '');
      $('addMsg').textContent = 'Your items are still here. At branch now shows ' + branch().name + '.';
    }
  });

  /* pickup date and time --------------------------------- */
  var SLOTS = [].slice.call($('pickupTime').options).map(function (o) { return o.value; }).filter(Boolean);

  // What the chosen branch can do on the chosen date: { times: [...], error: '' }
  function pickupOptions() {
    var b = branch(), date = $('pickupDate').value, now = branchNow();
    var hours = b.hours.weekday, day, times;
    // No usable date yet: show a normal weekday. Years before 2000 are a date half typed.
    if (date >= '2000' && date < now.date) {
      return { times: inHours(hours), error: 'That date has passed. Choose another day.' };
    }
    if (date >= '2000') {
      day = localDate(date).getDay();
      hours = day === 0 ? null : day === 6 ? b.hours.saturday : b.hours.weekday;
      if (!hours) return { times: [], error: b.name + ' is closed on ' + DAYS[day] + 's. Choose another day.' };
    }
    times = inHours(hours);
    if (date === now.date) {
      times = times.filter(function (t) { return minutes(t) >= now.minutes + LEAD_MINUTES; });
      if (!times.length) return { times: [], error: 'It is too late to pick up today at ' + b.name + '. Choose another day.' };
    }
    return { times: times, error: '' };
  }
  function inHours(hours) {
    return SLOTS.filter(function (t) {
      return minutes(t) >= minutes(hours[0]) && minutes(t) <= minutes(hours[1]) - LAST_PICKUP_MINUTES;
    });
  }

  function drawTimes() {
    var can = pickupOptions(), sel = $('pickupTime'), had = sel.value;
    var keep = can.times.indexOf(had) > -1;
    sel.innerHTML = '<option value="">' + (can.times.length ? 'Choose a time' : 'No times this day') + '</option>' +
      can.times.map(function (t) { return '<option value="' + t + '">' + clock(t) + '</option>'; }).join('');
    sel.value = keep ? had : '';
    setError('pickupDate', can.error);
    if (keep || can.error) {
      setError('pickupTime', '');
    } else if (had) {
      setError('pickupTime', clock(had) + ' is not available at ' + branch().name + ' that day. Choose another time.');
    }
  }

  $('pickupDate').addEventListener('change', drawTimes);
  $('pickupTime').addEventListener('change', function () { setError('pickupTime', ''); });

  /* items ------------------------------------------------ */
  function findItem(text) {
    var key = text.trim().toUpperCase();
    if (!key) return null;
    if (D.items[key]) return key;
    for (var no in D.items) {
      if (D.items[no].mfr && D.items[no].mfr.toUpperCase() === key) return no;
    }
    return null;
  }

  function addLine() {
    var typed = $('addItem').value.trim();
    var no = findItem(typed);
    var qty = toQty($('addQty').value);
    $('addItem').focus();
    if (!no) {
      setError('addItem', typed ?
        'We can\'t find "' + typed + '". Check the number, or try our item number.' :
        'Type or scan an item number first.');
      $('addItem').select();   // so the next scan replaces this one
      return;
    }
    var have = lines.filter(function (l) { return l.item === no; })[0];
    if (have) { have.qty += qty; } else { lines.push({ item: no, qty: qty }); }
    setError('addItem', '');
    $('addMsg').textContent = 'Added ' + D.items[no].desc + '.';
    $('addItem').value = '';
    $('addQty').value = '1';
    drawLines();
  }
  $('addBtn').addEventListener('click', addLine);

  function drawLines() {
    var stock = D.stock[$('branch').value] || {};
    var html = '';
    lines.forEach(function (l, i) {
      var it = D.items[l.item];
      html +=
        '<tr role="row" data-i="' + i + '">' +
        '<td role="cell" class="c-item" data-label="Item">' + l.item + '</td>' +
        '<td role="cell" class="c-desc">' + esc(it.desc) + '</td>' +
        '<td role="cell" class="c-unit" data-label="Unit">' + it.unit + '</td>' +
        '<td role="cell" class="c-stock num" data-label="At branch">' + (stock[l.item] || 0) + '</td>' +
        '<td role="cell" class="c-price num" data-label="Price">' + money(it.price) + '</td>' +
        '<td role="cell" class="c-qty"><span class="qty">' +
          '<button type="button" data-act="less" aria-label="One less ' + esc(it.desc) + '">&minus;</button>' +
          '<input type="text" inputmode="numeric" data-act="set" value="' + l.qty + '" aria-label="Quantity, ' + esc(it.desc) + '">' +
          '<button type="button" data-act="more" aria-label="One more ' + esc(it.desc) + '">+</button>' +
        '</span></td>' +
        '<td role="cell" class="c-total num" data-label="Total">' + money(it.price * l.qty) + '</td>' +
        '<td role="cell" class="c-remove"><button type="button" class="remove" data-act="remove" aria-label="Remove ' + esc(it.desc) + '">&times;</button></td>' +
        '</tr>';
    });
    $('itemsBody').innerHTML = html || '<tr role="row"><td role="cell" colspan="8" class="empty">No items yet.</td></tr>';
    drawTotals();
  }

  // Changes one line in place, so the keyboard stays on the button or box being used.
  function setQty(row, qty) {
    var l = lines[+row.getAttribute('data-i')];
    l.qty = qty;
    row.querySelector('.qty input').value = qty;
    row.querySelector('.c-total').textContent = money(D.items[l.item].price * qty);
    drawTotals();
  }

  $('itemsBody').addEventListener('click', function (e) {
    var act = e.target.getAttribute('data-act');
    var row = e.target.closest('tr');
    if (!act || act === 'set') return;
    var i = +row.getAttribute('data-i');
    if (act === 'more') setQty(row, lines[i].qty + 1);
    if (act === 'less') setQty(row, Math.max(1, lines[i].qty - 1));
    if (act === 'remove') {
      var gone = lines.splice(i, 1)[0];
      setError('addItem', '');
      $('addMsg').textContent = 'Removed ' + D.items[gone.item].desc + '.';
      drawLines();
      var left = $('itemsBody').querySelectorAll('.remove');
      (left[Math.min(i, left.length - 1)] || $('addItem')).focus();
    }
  });
  $('itemsBody').addEventListener('change', function (e) {
    if (e.target.getAttribute('data-act') !== 'set') return;
    setQty(e.target.closest('tr'), toQty(e.target.value));
  });

  function drawTotals() {
    var sub = lines.reduce(function (t, l) { return t + D.items[l.item].price * l.qty; }, 0);
    var rate = D.account.taxExempt ? 0 : branch().taxRate;
    var tax = Math.round(sub * rate * 100) / 100;
    $('sumSub').textContent = money(sub);
    $('sumTaxLabel').textContent = D.account.taxExempt ? 'Tax (exempt)' : 'Tax (' + +(rate * 100).toFixed(3) + '%)';
    $('sumTax').textContent = money(tax);
    $('sumTotal').textContent = money(sub + tax);
  }

  /* Enter key -------------------------------------------- */
  // Scanners send Enter after every code. Only the Place order button places the order:
  // Enter adds the item in the add boxes, sets the quantity on a line, and does nothing elsewhere.
  $('wcForm').addEventListener('keydown', function (e) {
    if ((e.key !== 'Enter' && e.keyCode !== 13) || e.target.tagName !== 'INPUT') return;
    e.preventDefault();
    if (e.target.id === 'addItem' || e.target.id === 'addQty') addLine();
    if (e.target.getAttribute('data-act') === 'set') setQty(e.target.closest('tr'), toQty(e.target.value));
  });

  /* place order ------------------------------------------ */
  // Takes 502-555-0147, (812) 555-0163, +1 502 555 0147. Returns 10 digits, or '' if it is not a number we can use.
  function mobileDigits() {
    var d = $('mobile').value.replace(/\D/g, '').replace(/^1(?=\d{10}$)/, '');
    return d.length === 10 ? d : '';
  }
  function checkMobile() {
    var typed = $('mobile').value.trim();
    setError('mobile', !typed ? 'Enter a mobile number.' :
      !mobileDigits() ? 'Enter a 10-digit mobile number with area code, such as 502-555-0123.' : '');
  }
  function checkPo() {
    var over = $('poNumber').value.trim().length > PO_MAX;
    setError('poNumber', over ? 'PO number can be up to ' + PO_MAX + ' characters.' : '');
  }

  $('contactName').addEventListener('input', function () { setError('contactName', ''); });
  $('mobile').addEventListener('input', function () { setError('mobile', ''); });
  $('mobile').addEventListener('change', function () { if (this.value.trim()) checkMobile(); });
  $('poNumber').addEventListener('input', function () { setError('poNumber', ''); });
  $('poNumber').addEventListener('change', checkPo);

  function validate() {
    tried = false;
    drawTimes();             // the page may have been open a while, check the clock again
    if (!errors.pickupDate && !$('pickupDate').value) setError('pickupDate', 'Choose a pickup date.');
    if (!errors.pickupDate && $('pickupDate').value < '2000') setError('pickupDate', 'Check the year in the pickup date.');
    if (!errors.pickupTime && !errors.pickupDate && !$('pickupTime').value) setError('pickupTime', 'Choose a pickup time.');
    if (!$('pickupDate').value && !$('pickupTime').value) setError('pickupTime', 'Choose a pickup time.');
    if (lines.length) { if (errors.addItem) setError('addItem', ''); } else { setError('addItem', 'Add at least one item.'); }
    setError('contactName', $('contactName').value.trim() ? '' : 'Enter your name.');
    checkMobile();
    checkPo();
    tried = true;
    drawFormMsg();

    var first = Object.keys(NAMES).filter(function (id) { return errors[id]; })[0];
    if (!first) return true;
    $(first).focus();
    $(first).scrollIntoView({ block: 'center' });
    return false;
  }

  function payload() {
    return {
      account: D.account.number,
      branchId: $('branch').value,
      pickupDate: $('pickupDate').value,
      pickupTime: $('pickupTime').value,
      lines: lines.map(function (l) { return { item: l.item, qty: l.qty }; }),
      contactName: $('contactName').value.trim(),
      mobile: mobileDigits(),
      email: $('email').value.trim(),
      poNumber: $('poNumber').value.trim(),     // text, keeps letters and leading zeros
      jobName: $('jobName').value.trim(),
      pickupBy: $('pickupBy').value.trim(),
      textReady: $('textReady').checked
    };
  }

  function setSending(on) {
    sending = on;
    $('placeBtn').disabled = on;
    $('placeBtn').textContent = on ? 'Placing order...' : 'Place order';
    $('sendMsg').textContent = on ? 'Placing your order. This takes a few seconds.' : '';
  }

  function drawThanks(res, order, total) {
    var b = branch(res.branchId), d = localDate(res.pickupDate);
    $('thanksNo').textContent = res.orderNumber;
    $('thanksBranch').innerHTML = '<strong>' + esc(b.name) + '</strong><br>' + esc(b.address) + '<br>' + esc(b.phone);
    $('thanksWhen').textContent = d.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' }) +
      ' at ' + clock(res.pickupTime);
    $('thanksTotal').textContent = total;
    $('thanksText').hidden = !order.textReady;
    $('thanksText').textContent = 'We will text ' + order.mobile.replace(/(\d{3})(\d{3})(\d{4})/, '$1-$2-$3') + ' when it is ready.';
  }

  $('wcForm').addEventListener('submit', function (e) {
    e.preventDefault();
    if (sending || !validate()) return;
    var order = payload(), total = $('sumTotal').textContent;
    setSending(true);
    window.WC_API.placeOrder(order).then(function (res) {
      drawThanks(res, order, total);
      $('orderView').hidden = true;
      $('thanksView').hidden = false;
      window.scrollTo(0, 0);
      $('thanksTitle').focus();
    }).catch(function () {
      setSending(false);
      $('formMsg').textContent = 'We did not get an answer, so we can\'t tell whether your order went through. ' +
        'Call ' + branch(order.branchId).name + ' at ' + branch(order.branchId).phone + ' before you try again.';
    });
  });

  /* start ------------------------------------------------ */
  $('acctNo').textContent = D.account.number;
  $('acctName').textContent = D.account.name;
  $('branch').innerHTML = D.branches.map(function (b) {
    return '<option value="' + b.id + '">' + esc(b.name) + '</option>';
  }).join('');
  $('branch').value = D.account.homeBranch;
  $('pickupDate').min = branchNow().date;
  setSending(false);
  lines = D.openOrder.map(function (l) { return { item: l.item, qty: l.qty }; });
  drawBranch();
  drawTimes();
  drawLines();
})();
