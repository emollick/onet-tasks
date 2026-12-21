/*
 * cart.js  -  Hueco Cooler Supply web store 4.0.0-rc3
 * Pricing, shipping, tax and delivery dates.
 *
 * The browser and the order service both load this file, so whatever the
 * cart shows is what the customer is charged.
 *
 * In Node:  const Cart = require('./cart.js'); Cart.init(SETTINGS, CATALOG, ACCOUNTS)
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.Cart = factory();
}(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var S = null;          // SETTINGS
  var bySku = {};
  var accounts = {};

  // Shop clock. El Paso is on Mountain time.
  var SHOP_TZ = 'America/Phoenix';

  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
    'August', 'September', 'October', 'November', 'December'];

  function init(settings, catalog, accts) {
    S = settings;
    bySku = {};
    catalog.forEach(function (p) { bySku[p.sku] = p; });
    accounts = {};
    (accts || []).forEach(function (a) { accounts[a.acct] = a; });
  }

  function cents(n) { return Math.round(n * 100 + 1e-6) / 100; }

  function product(sku) { return bySku[sku] || null; }

  function account(no) {
    if (!no || !S.features.tradePricing) return null;
    return accounts[String(no).trim().toUpperCase()] || null;
  }

  /* ---------- promo ---------- */

  function promoActive(now) {
    if (!S.features.heatPromo) return false;
    return now >= new Date(S.promo.start) && now <= new Date(S.promo.end);
  }

  function promoEndLabel() {
    return new Date(S.promo.end).toLocaleDateString('en-US', { month: 'long', day: 'numeric' });
  }

  function promoStatus(code, acct, now) {
    if (!code) return { ok: false, msg: '' };
    if (String(code).trim().toUpperCase() !== S.promo.code || !S.features.heatPromo) {
      return { ok: false, msg: 'We don’t recognize that code.' };
    }
    if (acct) return { ok: false, msg: 'Promo codes can’t be combined with trade pricing.' };
    if (!promoActive(now)) return { ok: false, msg: 'That code isn’t active right now.' };
    return { ok: true, msg: S.promo.code + ' applied. Good through ' + promoEndLabel() + '.' };
  }

  /* ---------- line pricing ---------- */

  function priceLine(line, acct, promoOn) {
    var p = bySku[line.sku];
    var unit = line.unit || p.price;
    var tag = '';

    if (S.features.caseBreaks && p.caseQty && line.qty >= p.caseQty) {
      unit = p.casePrice;
      tag = 'Case price';
    }
    if (acct && S.trade.categories.indexOf(p.cat) !== -1) {
      unit = cents(unit * (1 - acct.pct / 100));
      tag = 'Trade ' + acct.tier;
    } else if (promoOn && S.promo.categories.indexOf(p.cat) !== -1) {
      unit = cents(unit * (1 - S.promo.percent / 100));
      tag = S.promo.code;
    }
    return { sku: p.sku, name: p.name, qty: line.qty, unit: unit, ext: cents(unit * line.qty), tag: tag };
  }

  /* ---------- shipping ---------- */

  function zoneFor(zip) {
    var zones = S.delivery.zones;
    for (var i = 0; i < zones.length; i++) {
      if (zones[i].zips.indexOf(zip) !== -1) return zones[i];
    }
    return null;
  }

  function upsRate(weight) {
    var b = S.ups.brackets;
    for (var i = 0; i < b.length; i++) if (weight <= b[i].upTo) return b[i].rate;
    var last = b[b.length - 1];
    return cents(last.rate + Math.ceil(weight - last.upTo) * S.ups.perLbOver);
  }

  function shipping(order, goods, weight, oversize) {
    if (order.ship === 'pickup') return { amount: 0, label: 'Counter pickup' };

    if (order.ship === 'ups') {
      if (oversize) return { error: 'Complete coolers can’t go UPS. Choose pickup or local delivery.' };
      return { amount: upsRate(weight), label: 'UPS Ground' };
    }

    // local delivery
    var zone = zoneFor(order.zip);
    if (!zone) return { error: 'We don’t run the truck to ' + (order.zip || 'that ZIP') + '. Choose UPS or pickup.' };
    if (!S.features.routeDelivery) {
      return { amount: S.delivery.flatRate, label: 'Local delivery (we’ll call with a day)' };
    }
    if (goods >= S.delivery.freeOver) return { amount: 0, label: 'Local delivery, free' };
    return { amount: zone.fee, label: 'Local delivery, ' + zone.name };
  }

  /* ---------- tax ---------- */

  function taxFor(order, lines, merch, ship) {
    var state = order.ship === 'pickup' ? 'TX' : order.state;
    var rate = S.tax[state] || 0;
    if (S.features.lineTax) {
      return lines.reduce(function (sum, l) {
        l.tax = cents(l.ext * rate);
        return cents(sum + l.tax);
      }, 0);
    }
    return cents((merch + ship) * rate);
  }

  /* ---------- whole order ----------
   * order = { lines:[{sku, qty}], acct, promo, ship:'pickup'|'ups'|'truck', zip, state, now }
   */
  function priceOrder(order) {
    var now = order.now || new Date();
    var acct = account(order.acct);
    var promo = promoStatus(order.promo, acct, now);
    var goods = 0, weight = 0, oversize = false, merch = 0;

    order.lines.forEach(function (l) {
      var p = bySku[l.sku];
      goods += p.price * l.qty;
      weight += p.weight * l.qty;
      if (p.cat === 'coolers') oversize = true;
    });

    var lines = order.lines.map(function (l) { return priceLine(l, acct, promo.ok); });
    lines.forEach(function (l) { merch = cents(merch + l.ext); });

    var ship = shipping(order, cents(goods), weight, oversize);
    if (ship.error) return { lines: lines, merch: merch, error: ship.error, promo: promo, acct: acct };

    var tax = taxFor(order, lines, merch, ship.amount);
    return {
      lines: lines,
      merch: merch,
      ship: ship.amount,
      shipLabel: ship.label,
      tax: tax,
      total: cents(merch + ship.amount + tax),
      promo: promo,
      acct: acct
    };
  }

  /* ---------- delivery date ---------- */

  function shopClock(now) {
    var parts = {};
    new Intl.DateTimeFormat('en-US', {
      timeZone: SHOP_TZ, hourCycle: 'h23',
      year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric'
    }).formatToParts(now).forEach(function (p) { parts[p.type] = parseInt(p.value, 10); });
    return parts;
  }

  function iso(d) { return d.toISOString().slice(0, 10); }

  function runsOn(d) {
    return d.getUTCDay() !== 0 && S.delivery.closedDates.indexOf(iso(d)) === -1;
  }

  // First day the truck can take an order placed at `now`.
  function deliveryDay(now) {
    var c = shopClock(now);
    var d = new Date(Date.UTC(c.year, c.month - 1, c.day));   // calendar day only
    var cutoff = d.getUTCDay() === 6 ? S.delivery.cutoffHourSat : S.delivery.cutoffHour;
    var today = runsOn(d) && c.hour < cutoff;
    if (!today) {
      do { d = new Date(d.getTime() + 86400000); } while (!runsOn(d));
    }
    return {
      date: iso(d),
      sameDay: today,
      text: (today ? 'Today, ' : '') + DAYS[d.getUTCDay()] + ' ' + MONTHS[d.getUTCMonth()] + ' ' + d.getUTCDate()
    };
  }

  return {
    init: init,
    product: product,
    account: account,
    promoActive: promoActive,
    promoEndLabel: promoEndLabel,
    priceOrder: priceOrder,
    deliveryDay: deliveryDay
  };
}));
