/* ODBS booking pages. 4.8.0-rc.3+41fa7c2. Front end: S. Matthews */
(function () {
  "use strict";

  var CFG = window.ODBS_CONFIG;
  var FEED = window.ODBS_FEED;
  var DONORS = window.ODBS_DONORS;
  var params = new URLSearchParams(location.search);
  var DAY = 24 * 60 * 60 * 1000;

  function $(id) { return document.getElementById(id); }
  function each(sel, fn) { Array.prototype.forEach.call(document.querySelectorAll(sel), fn); }

  /* ---------- settings ---------- */

  function on(name) {
    if (params.has(name)) return params.get(name) === "1";
    return !!CFG.switches[name];
  }

  var TYPES = [
    { code: "WB", label: "Whole blood", minDays: 56, minAge: 16 },
    { code: "PLT", label: "Platelets", minDays: 7, minAge: 17 },
    { code: "DR", label: "Double red cells", minDays: 112, minAge: 17, sw: "doubleRed" }
  ];

  function offered() {
    return TYPES.filter(function (t) { return !t.sw || on(t.sw); });
  }
  function typeInfo(code) {
    return TYPES.filter(function (t) { return t.code === code; })[0];
  }
  function intervalFor(code) {
    if (code === "NONE") return 0;
    var row = offered().filter(function (t) { return t.code === code; })[0];
    return row ? row.minDays : 56;
  }

  /* ---------- dates ---------- */

  function parseDay(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null;
  }
  function iso(d) {
    return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);
  }
  function addDays(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function daysBetween(a, b) { return Math.floor((b - a) / DAY); }
  function longDate(d) {
    return d.toLocaleDateString("en-US", { weekday: "long", month: "long", day: "numeric", year: "numeric" });
  }
  function clock(hhmm) {
    var p = hhmm.split(":"), h = +p[0];
    return (h % 12 || 12) + ":" + p[1] + (h < 12 ? " AM" : " PM");
  }
  function today() {
    var d = parseDay(params.get("asOf"));
    if (d) return d;
    d = new Date();
    return new Date(d.getFullYear(), d.getMonth(), d.getDate());
  }
  function ageOn(dob, day) {
    var a = day.getFullYear() - dob.getFullYear();
    var m = day.getMonth() - dob.getMonth();
    if (m < 0 || (m === 0 && day.getDate() < dob.getDate())) a -= 1;
    return a;
  }

  /* ---------- state ---------- */

  var state = {
    step: 1, dob: null, want: null, last: { type: null, date: null }, minDays: 0,
    place: null, day: null, time: null, holdUntil: null, details: {}, ref: null
  };
  var bookings = [];
  var holdTimer = null;

  function clearSlot() {
    state.day = null; state.time = null; state.holdUntil = null;
    clearTimeout(holdTimer);
    $("holdNote").hidden = true;
  }
  function eligibleFrom() {
    return state.last.date ? addDays(state.last.date, state.minDays) : today();
  }

  /* ---------- messages ---------- */

  function say(msg) { $("alert").textContent = msg || ""; }
  function fieldErr(id, msg) {
    $(id + "-err").textContent = msg || "";
    var el = $(id);
    if (el) { if (msg) el.setAttribute("aria-invalid", "true"); else el.removeAttribute("aria-invalid"); }
    return !msg;
  }
  function focusFirstBad(form) {
    var bad = form.querySelector("[aria-invalid=true]");
    if (bad) bad.focus();
  }
  function callUs() {
    say("If your last donation was double red cells, please call the donor line on " + CFG.donorLine + " to book.");
  }

  /* ---------- moving between steps ---------- */

  function show(n, push) {
    state.step = n;
    each("[data-step]", function (s) { s.hidden = +s.getAttribute("data-step") !== n; });
    each("[data-p]", function (li) {
      if (+li.getAttribute("data-p") === n) li.setAttribute("aria-current", "step");
      else li.removeAttribute("aria-current");
    });
    if (n === 2) drawPlaces();
    if (n === 3) drawDays();
    if (n === 4) drawDetails();
    if (n === 5) drawReview();
    drawSummary();
    if (push !== false) history.pushState({ step: n }, "");
    $("h-" + n).focus();
  }
  window.addEventListener("popstate", function (e) {
    if (state.ref) return;
    say("");
    var n = e.state && e.state.step ? e.state.step : 1;
    if (n > 1 && !state.want) n = 1;
    if (n > 2 && !state.place) n = 2;
    if (n > 3 && !state.time) n = 3;
    if (n > 4 && !state.details.phone) n = 4;
    show(n, false);
  });

  /* ---------- step 1: about you ---------- */

  function option(v, t) { var o = document.createElement("option"); o.value = v; o.textContent = t; return o; }

  function fillLastTypes(sel, withBlank) {
    sel.textContent = "";
    if (withBlank) sel.appendChild(option("", "Choose one"));
    sel.appendChild(option("NONE", "I have not given before"));
    TYPES.forEach(function (t) { sel.appendChild(option(t.code, t.label)); });
  }
  function drawWant() {
    var box = $("wantList");
    box.textContent = "";
    offered().forEach(function (t) {
      var p = document.createElement("p"); p.className = "radio";
      var i = document.createElement("input");
      i.type = "radio"; i.name = "want"; i.value = t.code; i.id = "want-" + t.code;
      i.setAttribute("aria-describedby", "want-err");
      var l = document.createElement("label"); l.htmlFor = i.id; l.textContent = t.label;
      p.appendChild(i); p.appendChild(l); box.appendChild(p);
    });
  }
  $("lastType").addEventListener("change", function () {
    $("lastDateField").hidden = !this.value || this.value === "NONE";
  });

  $("f-about").addEventListener("submit", function (e) {
    e.preventDefault();
    say("");
    var dob = parseDay($("dob").value), ok = true;
    var want = document.querySelector("input[name=want]:checked");
    var lt = $("lastType").value, ld = parseDay($("lastDate").value);
    var lastBookable = addDays(today(), CFG.bookingWindowDays);

    ok = fieldErr("dob", !dob || dob >= today() ? "Enter your date of birth." : "") && ok;
    $("want-err").textContent = want ? "" : "Choose what you would like to give.";
    ok = !!want && ok;
    ok = fieldErr("lastType", lt ? "" : "Tell us what you gave last time.") && ok;
    if (lt && lt !== "NONE") {
      ok = fieldErr("lastDate", !ld ? "Enter the date of your last donation."
        : ld > today() ? "The date of your last donation cannot be in the future." : "") && ok;
    }
    if (!ok) {
      if (!want && !$("dob").hasAttribute("aria-invalid")) document.querySelector("input[name=want]").focus();
      else focusFirstBad(this);
      return;
    }

    if (ageOn(dob, lastBookable) < typeInfo(want.value).minAge) {
      say(want.value === "WB"
        ? "You must be at least 16 on the day you give. We cannot take a booking yet."
        : "You must be at least 17 on the day to give " + typeInfo(want.value).label.toLowerCase() + ".");
      return;
    }
    if (lt === "DR" && !on("doubleRed")) { callUs(); return; }

    state.dob = dob;
    state.want = want.value;
    state.last = { type: lt, date: lt === "NONE" ? null : ld };
    state.minDays = intervalFor(lt);
    state.place = null;
    clearSlot();
    show(2);
  });

  /* ---------- step 2: place ---------- */

  function placeById(id) {
    return FEED.centers.concat(FEED.drives).filter(function (p) { return p.id === id; })[0];
  }
  function openPlaces() {
    var t0 = today(), t1 = addDays(t0, CFG.bookingWindowDays);
    var drives = FEED.drives.filter(function (d) {
      var day = parseDay(d.date);
      return day > t0 && day <= t1 && day >= eligibleFrom();
    });
    return FEED.centers.concat(drives).filter(function (p) { return p.types.indexOf(state.want) > -1; });
  }
  function drawPlaces() {
    var from = eligibleFrom();
    $("eligibleNote").textContent = from > today()
      ? "You can give from " + longDate(from) + "." : "You can give now.";
    var list = openPlaces(), sel = $("city"), keep = sel.value;
    var cities = list.map(function (p) { return p.city; })
      .filter(function (c, i, a) { return a.indexOf(c) === i; }).sort();
    sel.textContent = "";
    sel.appendChild(option("", "All"));
    cities.forEach(function (c) { sel.appendChild(option(c, c)); });
    sel.value = cities.indexOf(keep) > -1 ? keep : "";
    drawPlaceList(list);
  }
  function drawPlaceList(list) {
    var city = $("city").value, box = $("placeList");
    box.textContent = "";
    list.filter(function (p) { return !city || p.city === city; }).forEach(function (p) {
      var row = document.createElement("p"); row.className = "radio";
      var i = document.createElement("input");
      i.type = "radio"; i.name = "place"; i.value = p.id; i.id = "p-" + p.id;
      i.checked = state.place === p.id;
      var l = document.createElement("label"); l.htmlFor = i.id;
      var s = document.createElement("strong"); s.textContent = p.name;
      l.appendChild(s);
      l.appendChild(document.createTextNode(" " + p.address + ", " + p.city + " " + p.zip +
        (p.date ? ". " + longDate(parseDay(p.date)) + ", " + clock(p.open) + " to " + clock(p.close) : ". Donor center")));
      row.appendChild(i); row.appendChild(l); box.appendChild(row);
    });
  }
  $("city").addEventListener("change", function () { drawPlaceList(openPlaces()); });
  $("f-place").addEventListener("submit", function (e) {
    e.preventDefault();
    var c = document.querySelector("input[name=place]:checked");
    if (!c) { say("Choose a place to give."); return; }
    say("");
    if (c.value !== state.place) clearSlot();
    state.place = c.value;
    show(3);
  });

  /* ---------- step 3: time ---------- */

  function isClosed(id, day) {
    return FEED.closures.some(function (c) { return c[0] === id && c[1] === day; });
  }
  function hoursOn(p, d) {
    if (p.date) return p.date === iso(d) ? [p.open, p.close] : null;
    if (isClosed(p.id, iso(d))) return null;
    return p.hours[d.getDay()] || null;
  }
  function drawDays() {
    var p = placeById(state.place), sel = $("day"), i, d;
    $("placeLine").textContent = p.name + ", " + p.address + ", " + p.city;
    sel.textContent = "";
    sel.appendChild(option("", "Choose a date"));
    for (i = 1; i <= CFG.bookingWindowDays; i += 1) {
      d = addDays(today(), i);
      if (hoursOn(p, d)) sel.appendChild(option(iso(d), longDate(d)));
    }
    sel.value = state.day || "";
    drawSlots();
  }
  function taken(id, day, n) {
    var s = id + day + n, h = 7, i;
    for (i = 0; i < s.length; i += 1) h = (h * 31 + s.charCodeAt(i)) % 9973;
    return h % 5 === 0;
  }
  function tooSoon(day) {
    return !!state.last.date && daysBetween(state.last.date, day) < state.minDays;
  }
  function drawSlots() {
    var p = placeById(state.place), box = $("slots"), msg = $("slotCount");
    var day = parseDay($("day").value), h, t, end, n = 0, free = 0;
    box.textContent = "";
    msg.textContent = "";
    if (!day) return;
    if (tooSoon(day)) {
      msg.textContent = "That date is too soon after your last donation. You can give from " +
        longDate(eligibleFrom()) + ".";
      return;
    }
    if (ageOn(state.dob, day) < typeInfo(state.want).minAge) {
      msg.textContent = "You must be at least " + typeInfo(state.want).minAge + " on the day you give. Choose a later date.";
      return;
    }
    h = hoursOn(p, day);
    t = +h[0].slice(0, 2) * 60 + +h[0].slice(3);
    end = +h[1].slice(0, 2) * 60 + +h[1].slice(3) - 45;
    for (; t <= end; t += CFG.slotMinutes) {
      n += 1;
      if (taken(p.id, iso(day), n)) continue;
      free += 1;
      box.appendChild(chip(("0" + Math.floor(t / 60)).slice(-2) + ":" + ("0" + t % 60).slice(-2)));
    }
    msg.textContent = free + " times available";
  }
  function chip(hhmm) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "chip"; b.textContent = clock(hhmm); b.value = hhmm;
    b.setAttribute("aria-pressed", String(state.time === hhmm && state.day === $("day").value));
    b.addEventListener("click", function () { hold($("day").value, hhmm); });
    return b;
  }
  function hold(day, hhmm) {
    state.day = day; state.time = hhmm;
    state.holdUntil = Date.now() + CFG.holdMinutes * 60000;
    clearTimeout(holdTimer);
    holdTimer = setTimeout(function () {
      if (state.ref) return;
      clearSlot();
      show(3);
      say("We could not keep your time any longer. Please choose again.");
    }, CFG.holdMinutes * 60000);
    each(".chip", function (c) { c.setAttribute("aria-pressed", String(c.value === hhmm)); });
    $("holdNote").hidden = false;
    $("holdNote").textContent = "We are holding " + clock(hhmm) + " for you for " + CFG.holdMinutes + " minutes.";
    say("");
    drawSummary();
  }
  $("day").addEventListener("change", function () { clearSlot(); drawSlots(); drawSummary(); });
  $("toDetails").addEventListener("click", function () {
    if (!state.time) { say("Choose a date and a time."); return; }
    say("");
    show(4);
  });

  /* ---------- step 4: details ---------- */

  function needsConsent() { return ageOn(state.dob, parseDay(state.day)) < 17; }
  function drawDetails() { $("consentField").hidden = !needsConsent(); }
  function cleanPhone(s) {
    var d = s.replace(/[\s().-]/g, "");
    return /^1?\d{10}$/.test(d) ? d.slice(-10) : null;
  }
  $("f-details").addEventListener("submit", function (e) {
    e.preventDefault();
    var ok = true, ph = cleanPhone($("phone").value), em = $("email").value.trim();
    ok = fieldErr("first", $("first").value.trim() ? "" : "Enter your first name.") && ok;
    ok = fieldErr("last", $("last").value.trim() ? "" : "Enter your last name.") && ok;
    ok = fieldErr("phone", ph ? "" : "Enter a 10-digit phone number.") && ok;
    ok = fieldErr("email", /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em) ? "" : "Enter an email address, such as name@example.com.") && ok;
    ok = fieldErr("consent", needsConsent() && !$("consent").checked
      ? "You need a signed parent or guardian form to give at 16." : "") && ok;
    if (!ok) { focusFirstBad(this); return; }
    state.details = { first: $("first").value.trim(), last: $("last").value.trim(), phone: ph, email: em, texts: $("texts").checked };
    show(5);
  });

  /* ---------- step 5: review ---------- */

  function dl(box, rows) {
    box.textContent = "";
    rows.forEach(function (r) {
      var d = document.createElement("div");
      var a = document.createElement("dt"), b = document.createElement("dd");
      a.textContent = r[0]; b.textContent = r[1];
      d.appendChild(a); d.appendChild(b);
      if (r[2]) {
        var c = document.createElement("button");
        c.type = "button"; c.className = "link"; c.textContent = "Change";
        c.setAttribute("aria-label", "Change " + r[0].toLowerCase());
        c.addEventListener("click", function () { say(""); show(r[2]); });
        d.appendChild(c);
      }
      box.appendChild(d);
    });
  }
  function lastText() {
    return state.last.date ? typeInfo(state.last.type).label + ", " + longDate(state.last.date) : "First donation";
  }
  function whenText() { return longDate(parseDay(state.day)) + ", " + clock(state.time); }
  function drawReview() {
    var p = placeById(state.place);
    dl($("reviewList"), [
      ["Donation", typeInfo(state.want).label, 1],
      ["Last donation", lastText()],
      ["Place", p.name + ", " + p.address + ", " + p.city + " " + p.zip, 2],
      ["Date and time", whenText(), 3],
      ["Name", state.details.first + " " + state.details.last, 4],
      ["Phone", state.details.phone.replace(/(\d{3})(\d{3})(\d{4})/, "$1-$2-$3"), 4],
      ["Email", state.details.email, 4]
    ]);
    $("fixType").value = state.last.type;
    $("fixDate").value = state.last.date ? iso(state.last.date) : "";
  }

  var REVIEW_DAYS = { NONE: 0, WB: 56, PLT: 7 };

  $("f-fix").addEventListener("submit", function (e) {
    e.preventDefault();
    var t = $("fixType").value, d = parseDay($("fixDate").value);
    if (t === "DR" && !on("doubleRed")) { clearSlot(); callUs(); show(1); return; }
    if (t !== "NONE" && (!d || d > today())) { say("Enter the date of your last donation."); return; }
    state.last = { type: t, date: t === "NONE" ? null : d };
    if (t in REVIEW_DAYS) state.minDays = REVIEW_DAYS[t];
    if (tooSoon(parseDay(state.day))) {
      var from = longDate(eligibleFrom());
      clearSlot();
      show(3);
      say("Your booked date is too soon after your last donation. You can give from " + from + ". Choose another date.");
      return;
    }
    say("Your last donation has been updated.");
    $("fixLast").open = false;
    drawReview();
  });

  /* ---------- summary and confirm ---------- */

  function drawSummary() {
    var bits = [], review = state.step === 5;
    if (state.want && state.step > 1) bits.push(typeInfo(state.want).label);
    if (state.place) bits.push(placeById(state.place).name);
    if (state.time) bits.push(whenText());
    each(".sum-text", function (p) { p.textContent = bits.join(" · "); });
    $("side").hidden = !bits.length || state.step === 6;
    $("side").querySelector(".confirm").hidden = !review;
    $("bar").hidden = !(on("compactSummary") && review);
    document.body.classList.toggle("has-bar", !$("bar").hidden);
  }
  function confirmBooking() {
    if (state.ref || !state.time) return;
    state.ref = "OD" + iso(today()).slice(2).replace(/-/g, "") + "-" + String(1000 + (Date.now() % 9000));
    clearTimeout(holdTimer);
    say("");
    bookings.push({ ref: state.ref, type: state.want, place: state.place, day: state.day, time: state.time });
    $("ref").textContent = state.ref;
    dl($("doneList"), [
      ["Donation", typeInfo(state.want).label],
      ["Place", placeById(state.place).name + ", " + placeById(state.place).address],
      ["Date and time", whenText()]
    ]);
    if (on("calendarFile")) {
      $("calLink").href = "data:text/calendar;charset=utf-8," + encodeURIComponent(calendarText());
      $("calWrap").hidden = false;
    }
    show(6);
  }
  each(".confirm", function (b) { b.addEventListener("click", confirmBooking); });

  function calendarText() {
    var p = placeById(state.place), d = state.day.replace(/-/g, ""), t = state.time.split(":");
    var endMin = +t[0] * 60 + +t[1] + 60;
    var end = ("0" + Math.floor(endMin / 60)).slice(-2) + ("0" + endMin % 60).slice(-2);
    return ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ODBS//Booking 4.8//EN", "BEGIN:VEVENT",
      "UID:" + state.ref + "@odbloodservices.org",
      "DTSTAMP:" + iso(today()).replace(/-/g, "") + "T120000Z",
      "DTSTART:" + d + "T" + t[0] + t[1] + "00Z",
      "DTEND:" + d + "T" + end + "00Z",
      "SUMMARY:" + typeInfo(state.want).label + " donation",
      "LOCATION:" + (p.name + ", " + p.address + ", " + p.city).replace(/,/g, "\\,"),
      "END:VEVENT", "END:VCALENDAR", ""].join("\r\n");
  }

  /* ---------- "Book again" links ---------- */

  function bookAgain(token) {
    var d = DONORS[token];
    if (!d) { say("That link has expired. Start a new booking below."); return false; }
    state.dob = parseDay(d.dob);
    state.last = { type: d.lastType, date: parseDay(d.lastDate) };
    state.want = offered().some(function (t) { return t.code === d.lastType; }) ? d.lastType : "WB";
    state.minDays = intervalFor(d.lastType);
    state.place = d.site;
    ["first", "last", "phone", "email"].forEach(function (k) { $(k).value = d[k]; });
    $("dob").value = d.dob;
    $("lastType").value = d.lastType; $("lastDate").value = d.lastDate; $("lastDateField").hidden = false;
    $("want-" + state.want).checked = true;
    $("welcome").hidden = false;
    $("welcome").textContent = "Welcome back, " + d.first + ".";
    return true;
  }

  /* ---------- start ---------- */

  $("ver").textContent = CFG.version;
  drawWant();
  fillLastTypes($("lastType"), true);
  fillLastTypes($("fixType"), false);
  history.replaceState({ step: 1 }, "");
  drawSummary();
  each("[data-p='1']", function (li) { li.setAttribute("aria-current", "step"); });
  if (params.has("again")) {
    if (!on("quickRebook")) say("Start a new booking below.");
    else if (bookAgain(params.get("again"))) show(3);
  }
}());
