/* Beargrass Supply Company | Will Call order page  v4.3.0  2026-06-30
   Reads WC_DATA and calls WC_API.placeOrder(), both from will-call-data.js */

(function () {
  'use strict';

  var D = window.WC_DATA;
  var lines = [];            // [{ item: '101204', qty: 10 }, ...]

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
  function isoDate(d) {
    return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
  }
  function branch() {
    var id = $('branch').value;
    return D.branches.filter(function (b) { return b.id === id; })[0];
  }

  /* menu ------------------------------------------------- */
  $('menuBtn').addEventListener('click', function () {
    var open = $('mainNav').classList.toggle('open');
    this.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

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
    lines = [];              // stock is per branch, start over
    drawBranch();
    drawLines();
  });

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
    var no = findItem($('addItem').value);
    var qty = parseInt($('addQty').value, 10) || 1;
    if (!no) {
      $('addMsg').textContent = 'Item not found.';
      return;
    }
    var have = lines.filter(function (l) { return l.item === no; })[0];
    if (have) { have.qty += qty; } else { lines.push({ item: no, qty: qty }); }
    $('addMsg').textContent = 'Added ' + D.items[no].desc + '.';
    $('addItem').value = '';
    $('addQty').value = '1';
    $('addItem').focus();
    drawLines();
  }
  $('addBtn').addEventListener('click', addLine);

  function drawLines() {
    var stock = D.stock[$('branch').value] || {};
    var html = '';
    lines.forEach(function (l, i) {
      var it = D.items[l.item];
      html +=
        '<tr data-i="' + i + '">' +
        '<td>' + l.item + '</td>' +
        '<td>' + esc(it.desc) + '</td>' +
        '<td>' + it.unit + '</td>' +
        '<td class="num">' + (stock[l.item] || 0) + '</td>' +
        '<td class="num">' + money(it.price) + '</td>' +
        '<td><span class="qty">' +
          '<button type="button" data-act="less" aria-label="One less ' + esc(it.desc) + '">-</button>' +
          '<input type="text" inputmode="numeric" data-act="set" value="' + l.qty + '" aria-label="Quantity, ' + esc(it.desc) + '">' +
          '<button type="button" data-act="more" aria-label="One more ' + esc(it.desc) + '">+</button>' +
        '</span></td>' +
        '<td class="num">' + money(it.price * l.qty) + '</td>' +
        '<td><button type="button" class="remove" data-act="remove" aria-label="Remove ' + esc(it.desc) + '">&times;</button></td>' +
        '</tr>';
    });
    $('itemsBody').innerHTML = html || '<tr><td colspan="8" class="empty">No items yet.</td></tr>';
    drawTotals();
  }

  $('itemsBody').addEventListener('click', function (e) {
    var act = e.target.getAttribute('data-act');
    var row = e.target.closest('tr');
    if (!act || act === 'set') return;
    var i = +row.getAttribute('data-i');
    if (act === 'more') lines[i].qty += 1;
    if (act === 'less') lines[i].qty = Math.max(1, lines[i].qty - 1);
    if (act === 'remove') lines.splice(i, 1);
    drawLines();
  });
  $('itemsBody').addEventListener('change', function (e) {
    if (e.target.getAttribute('data-act') !== 'set') return;
    var i = +e.target.closest('tr').getAttribute('data-i');
    lines[i].qty = Math.max(1, parseInt(e.target.value, 10) || 1);
    drawLines();
  });

  function drawTotals() {
    var sub = lines.reduce(function (t, l) { return t + D.items[l.item].price * l.qty; }, 0);
    var rate = D.account.taxExempt ? 0 : branch().taxRate;
    var tax = Math.round(sub * rate * 100) / 100;
    $('sumSub').textContent = money(sub);
    $('sumTaxLabel').textContent = D.account.taxExempt ? 'Tax (exempt)' : 'Tax (' + (rate * 100) + '%)';
    $('sumTax').textContent = money(tax);
    $('sumTotal').textContent = money(sub + tax);
  }

  /* place order ------------------------------------------ */
  function validate() {
    var ok = true;
    $('formMsg').textContent = '';
    ['pickupDate', 'pickupTime', 'contactName', 'mobile'].forEach(function (id) {
      var empty = !$(id).value;
      $(id).classList.toggle('bad', empty);
      if (empty) ok = false;
    });
    if ($('mobile').value && !/^\d{10}$/.test($('mobile').value)) {
      $('mobile').classList.add('bad');
      $('formMsg').textContent = 'Invalid input';
      ok = false;
    }
    if (!lines.length) ok = false;
    return ok;
  }

  function payload() {
    return {
      account: D.account.number,
      branchId: $('branch').value,
      pickupDate: $('pickupDate').value,
      pickupTime: $('pickupTime').value,
      lines: lines,
      contactName: $('contactName').value,
      mobile: $('mobile').value,
      email: $('email').value,
      poNumber: Number($('poNumber').value) || '',
      jobName: $('jobName').value,
      pickupBy: $('pickupBy').value,
      textReady: $('textReady').checked
    };
  }

  $('wcForm').addEventListener('submit', function (e) {
    e.preventDefault();
    if (!validate()) return;
    window.WC_API.placeOrder(payload()).then(function (res) {
      $('orderView').hidden = true;
      $('thanksView').hidden = false;
      window.scrollTo(0, 0);
    });
  });

  /* start ------------------------------------------------ */
  $('acctNo').textContent = D.account.number;
  $('acctName').textContent = D.account.name;
  $('branch').innerHTML = D.branches.map(function (b) {
    return '<option value="' + b.id + '">' + esc(b.name) + '</option>';
  }).join('');
  $('branch').value = D.account.homeBranch;
  $('pickupDate').min = isoDate(new Date());
  lines = D.openOrder.map(function (l) { return { item: l.item, qty: l.qty }; });
  drawBranch();
  drawLines();
})();
