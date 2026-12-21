/*
 * app.js  -  Hueco Cooler Supply web store 4.0.0-rc3
 * Screens, cart storage, fit finder, checkout.
 */
(function () {
  'use strict';

  var $ = function (id) { return document.getElementById(id); };
  var money = function (n) { return '$' + n.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ','); };
  var esc = function (s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };

  var DEPARTMENTS = {
    pads: 'Aspen and poly pads', media: 'Rigid media', pumps: 'Pumps', motors: 'Motors',
    belts: 'Belts', valves: 'Floats and fittings', controls: 'Switches and controls',
    treatment: 'Water treatment', covers: 'Covers', coolers: 'Complete coolers'
  };

  var cart = [];            // [{sku, qty}]
  var sentOrders = window.TEST_QUEUE = [];

  Cart.init(SETTINGS, CATALOG, ACCOUNTS);

  /* ---------- clock ---------- */

  // Staging only: ?asof=2026-07-04T09:15:00-06:00 runs the site as of that moment.
  function now() {
    var m = /[?&]asof=([^&#]+)/.exec(location.search);
    if (m && SETTINGS.env === 'staging') {
      var d = new Date(decodeURIComponent(m[1]));
      if (!isNaN(d)) return d;
    }
    return new Date();
  }

  /* ---------- cart storage ---------- */

  var KEY = SETTINGS.cart.storageKey;

  function readStore() {
    var raw = localStorage.getItem(KEY);
    return raw ? JSON.parse(raw) : null;
  }

  function loadCart() {
    if (!SETTINGS.features.savedCart) return [];
    var saved = readStore();
    if (!saved) return [];
    if (saved.items) {                      // cart from the 3.x site
      return saved.items.filter(function (i) { return Cart.product(i.sku); })
        .map(function (i) { return { sku: i.sku, qty: i.n, unit: i.price }; });
    }
    return saved.lines.filter(function (l) { return Cart.product(l.sku); });
  }

  function saveCart() {
    if (!SETTINGS.features.savedCart) return;
    localStorage.setItem(KEY, JSON.stringify({ v: 4, lines: cart }));
  }

  function welcomeBack() {
    var saved = readStore();
    var n = saved ? saved.lines.length : 0;
    $('welcome').hidden = !n || !SETTINGS.features.savedCart;
    $('welcome').innerHTML = 'Welcome back. You still have ' + n + (n === 1 ? ' part' : ' parts') +
      ' in your <a href="#cart">cart</a>.';
  }

  function addToCart(sku, qty) {
    var line = cart.filter(function (l) { return l.sku === sku; })[0];
    if (line) line.qty += qty; else cart.push({ sku: sku, qty: qty });
    saveCart();
    badge();
  }

  function badge() {
    $('badge').textContent = cart.reduce(function (n, l) { return n + l.qty; }, 0);
  }

  /* ---------- parts list ---------- */

  function renderShop() {
    var q = $('q').value.trim().toLowerCase();
    var cat = $('cat').value;
    var list = CATALOG.filter(function (p) {
      if (cat && p.cat !== cat) return false;
      var hay = (p.sku + ' ' + p.name).toLowerCase();
      return q.split(/\s+/).every(function (w) { return hay.indexOf(w) !== -1; });
    });
    $('count').textContent = list.length + (list.length === 1 ? ' part' : ' parts');
    $('grid').innerHTML = list.map(function (p) {
      var caseLine = SETTINGS.features.caseBreaks && p.caseQty
        ? 'Case of ' + p.caseQty + ' or more: ' + money(p.casePrice) + ' each' : '';
      return '<li><h2>' + esc(p.name) + '</h2><p class="sku">' + p.sku + '</p>' +
        '<p class="price">' + money(p.price) + '</p><p class="case">' + caseLine + '</p>' +
        '<div class="add"><input type="number" min="1" value="1" aria-label="Quantity of ' + esc(p.name) + '">' +
        '<button type="button" data-add="' + p.sku + '">Add to cart</button></div></li>';
    }).join('');
  }

  function setupShop() {
    $('cat').innerHTML = '<option value="">All departments</option>' +
      Object.keys(DEPARTMENTS).map(function (k) {
        return '<option value="' + k + '">' + DEPARTMENTS[k] + '</option>';
      }).join('');
    $('q').addEventListener('input', renderShop);
    $('cat').addEventListener('change', renderShop);
    $('grid').addEventListener('click', function (e) {
      var sku = e.target.getAttribute('data-add');
      if (!sku) return;
      var qty = parseInt(e.target.previousElementSibling.value, 10);
      if (!(qty > 0)) return;
      addToCart(sku, qty);
      e.target.textContent = 'Added';
      setTimeout(function () { e.target.textContent = 'Add to cart'; }, 1200);
    });
    renderShop();
  }

  /* ---------- fit finder ---------- */

  function modelKey(s) {
    // "es-4800 d", "ES4800D" and "ES-4800" should all find the same cooler
    return s.toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/[SD]$/, '');
  }

  function findModel(text) {
    var key = modelKey(text);
    if (key.length < 3) return null;
    return FIT.filter(function (f) { return modelKey(f.model) === key; })[0] || null;
  }

  function showKit(f, typed) {
    var out = $('finder-result');
    if (!f) {
      out.innerHTML = typed ? '<p class="error">We don’t have that model on file. Call the counter and we’ll look it up.</p>' : '';
      return;
    }
    var kit = [[f.pad, f.pads], [f.pump, 1], [f.belt, 1]];
    out.innerHTML = '<div class="kit"><h2>' + esc(f.brand + ' ' + f.model) + '</h2><ul>' +
      kit.map(function (k) {
        var p = Cart.product(k[0]);
        return '<li>' + k[1] + ' × ' + esc(p.name) + ' (' + p.sku + '), ' + money(p.price) + ' each</li>';
      }).join('') + '</ul><button type="button" id="add-kit">Add this kit to cart</button></div>';
    $('add-kit').addEventListener('click', function () {
      kit.forEach(function (k) { addToCart(k[0], k[1]); });
      location.hash = '#cart';
    });
  }

  function setupFinder() {
    if (SETTINGS.features.fitFinder2) {
      $('finder-form').innerHTML = '<label>Model number <input id="model" autocomplete="off" placeholder="As it appears on the plate"></label>';
      $('model').addEventListener('input', function () {
        showKit(findModel(this.value), this.value.length > 5);
      });
      return;
    }
    // 3.x finder: pick from the list
    $('finder-form').innerHTML = '<label>Model <select id="model"><option value="">Choose your model</option>' +
      FIT.map(function (f, i) { return '<option value="' + i + '">' + esc(f.brand + ' ' + f.model) + '</option>'; }).join('') +
      '</select></label>';
    $('model').addEventListener('change', function () { showKit(FIT[this.value], false); });
  }

  /* ---------- cart and checkout ---------- */

  function currentOrder() {
    return {
      lines: cart,
      acct: $('acct').value,
      promo: $('promo').value,
      ship: document.querySelector('input[name=ship]:checked').value,
      zip: $('zip').value.trim(),
      state: $('state').value,
      now: now()
    };
  }

  function renderCart() {
    $('cart-empty').hidden = cart.length > 0;
    $('checkout').hidden = cart.length === 0;
    if (!cart.length) return;

    var order = currentOrder();
    var r = Cart.priceOrder(order);

    $('cart-lines').innerHTML = r.lines.map(function (l, i) {
      return '<tr><td>' + esc(l.name) + '<small>' + l.sku + (l.tag ? ' · ' + l.tag : '') + '</small></td>' +
        '<td><input type="number" min="0" value="' + l.qty + '" data-line="' + i + '" aria-label="Quantity of ' + esc(l.name) + '"></td>' +
        '<td>' + money(l.unit) + '</td><td>' + money(l.ext) + '</td></tr>';
    }).join('');

    var msg = '';
    if (order.acct.trim()) {
      msg = r.acct ? 'Trade account ' + r.acct.acct + ', ' + r.acct.name + ': tier ' + r.acct.tier + ' (' + r.acct.pct + '% off list).'
        : 'We can’t find that trade account.';
    }
    if (r.promo.msg) msg += (msg ? ' ' : '') + r.promo.msg;
    $('code-msg').textContent = msg;

    $('promise').textContent = '';
    if (order.ship === 'truck' && !r.error) {
      $('promise').textContent = SETTINGS.features.routeDelivery
        ? 'Arrives: ' + Cart.deliveryDay(order.now).text + '. ' + SETTINGS.delivery.cutoffText
        : 'We’ll call you to set a delivery day.';
    }

    $('error').textContent = r.error || '';
    $('totals').innerHTML = '<dt>Merchandise</dt><dd>' + money(r.merch) + '</dd>' + (r.error ? '' :
      '<dt>' + esc(r.shipLabel) + '</dt><dd>' + money(r.ship) + '</dd>' +
      '<dt>Sales tax</dt><dd>' + money(r.tax) + '</dd>' +
      '<dt class="grand">Total</dt><dd class="grand">' + money(r.total) + '</dd>');
  }

  function sendOrder(order) {
    if (SETTINGS.env === 'staging') {
      return new Promise(function (resolve) {
        setTimeout(function () { sentOrders.push(order); resolve(order); }, 1500);
      });
    }
    return fetch(SETTINGS.orderUrl, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(order)
    }).then(function (res) {
      if (!res.ok) throw new Error('Order service returned ' + res.status);
      return order;
    });
  }

  function placeOrder() {
    var order = currentOrder();
    var r = Cart.priceOrder(order);
    if (r.error) return;
    if (order.ship !== 'pickup' && !/^\d{5}$/.test(order.zip)) { $('error').textContent = 'Please enter a 5-digit ZIP.'; return; }
    if (!$('name').value.trim() || !$('phone').value.trim()) { $('error').textContent = 'Please enter a name and mobile number.'; return; }

    order.number = 'W' + Math.floor(Math.random() * 900000 + 100000);
    order.name = $('name').value.trim();
    order.phone = $('phone').value.trim();
    order.lines = r.lines;
    order.ship_charge = r.ship;
    order.tax = r.tax;
    order.total = r.total;

    sendOrder(order).then(function (sent) {
      cart = [];
      saveCart();
      badge();
      $('checkout').hidden = true;
      $('done').hidden = false;
      $('done').innerHTML = '<h2>Thank you. Order ' + sent.number + ' is in.</h2><p>We’ll text ' +
        esc(sent.phone) + ' when it’s ready.</p>';
    }).catch(function () {
      $('error').textContent = 'We couldn’t send your order. Please try again or call the counter.';
    });
  }

  function setupCart() {
    $('cart-lines').addEventListener('change', function (e) {
      var i = e.target.getAttribute('data-line');
      if (i === null) return;
      var qty = parseInt(e.target.value, 10);
      if (qty > 0) cart[i].qty = qty; else cart.splice(i, 1);
      saveCart();
      badge();
      renderCart();
    });
    ['acct', 'promo', 'zip', 'state'].forEach(function (id) { $(id).addEventListener('change', renderCart); });
    [].forEach.call(document.querySelectorAll('input[name=ship]'), function (r) { r.addEventListener('change', renderCart); });
    $('checkout').addEventListener('submit', function (e) { e.preventDefault(); });
    $('place').addEventListener('click', placeOrder);
  }

  /* ---------- page furniture ---------- */

  function setupPage() {
    if (SETTINGS.env === 'staging') {
      var m = document.createElement('meta');
      m.name = 'robots';
      m.content = 'noindex, nofollow';
      document.head.appendChild(m);
      $('staging').hidden = false;
      $('staging').textContent = 'STAGING. Orders go to the test queue. Site clock: ' + now().toString().slice(0, 24);
    }
    if (Cart.promoActive(now()) && SETTINGS.promo.showBanner) {
      $('promo-bar').hidden = false;
      $('promo-bar').innerHTML = esc(SETTINGS.promo.headline) + '<small>Now through ' + Cart.promoEndLabel() +
        '. Not with trade pricing.</small>';
    }
  }

  function route() {
    var view = (location.hash || '#shop').slice(1);
    if (!$('view-' + view)) view = 'shop';
    document.body.setAttribute('data-view', view);
    ['shop', 'finder', 'cart'].forEach(function (v) { $('view-' + v).hidden = v !== view; });
    if (view === 'cart') { $('done').hidden = true; renderCart(); }
    window.scrollTo(0, 0);
  }

  cart = loadCart();
  saveCart();
  welcomeBack();
  badge();
  setupPage();
  setupShop();
  setupFinder();
  setupCart();
  window.addEventListener('hashchange', route);
  route();
}());
