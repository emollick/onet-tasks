# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MA-114\_rev6\_donation\_intervals.pdf

[Open the file](inputs/MA-114_rev6_donation_intervals.pdf) · PDF, 3 KB

```
MA-114 rev. 6   Effective May 1, 2026
Page 1
Old Dominion Blood Services
MA-114: Donation intervals and age for booking
Applies to: donor line, center front desks, online booking.
Owner: Kimberly Snyder, Medical Affairs. Approved April 22, 2026.
1. Interval between donations
The interval depends on what the donor gave last. It is the same whatever the donor wants to give next.
Last donation
Days before any next
donation
Example
Whole blood
56
Gave April 7, 2026. May give from June 2,
2026.
Platelets
7
Gave May 14, 2026. May give from May 21,
2026.
Double red cells
112
Gave February 17, 2026. May give from June
9, 2026.
None
0
Count the day after the donation as day 1. The donor may give on day 56, day 7 or day 112. Count
calendar days.
A booking inside the interval must not be made by any channel. Exceptions are for the medical director
only and are booked by the donor line.
2. Age
To give
Minimum age on the day of donation
Whole blood
16, with form MA-16 signed by a parent or guardian. 17 without the
form.
Platelets
17
Double red cells
17
3. Checked at the center, not at booking
Height, weight, hemoglobin, medicines, travel and the yearly platelet limit are checked by center staff on
the day. Booking pages do not ask about them.
4. Revisions
Rev.
Effective
Change
4
January 8, 2024
Format only.
5
March 3, 2025
Platelets after platelets set at 7 days at all centers.
6
May 1, 2026
Age 16 allowed for whole blood with form MA-16. Was 17.
```

## build/app.js

[Open the file](inputs/build/app.js) · JavaScript code, 20 KB

```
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

… (the rest is in the original file)
```

## build/config.js

[Open the file](inputs/build/config.js) · JavaScript code, 1 KB

```
/* ODBS booking pages - release settings. Loaded before app.js.
   A switch can be overridden for one browser session from the address bar:
   index.html?doubleRed=0&quickRebook=1   (1 = on, 0 = off)
   Staging clock: ?asOf=YYYY-MM-DD sets "today" for the session.            */
window.ODBS_CONFIG = {
  "version": "4.8.0-rc.3+41fa7c2",
  "switches": {
    "doubleRed": true,
    "quickRebook": true,
    "compactSummary": true,
    "calendarFile": true
  },
  "bookingWindowDays": 60,
  "holdMinutes": 5,
  "slotMinutes": 15,
  "donorLine": "804-555-0100"
};
```

## build/data.js

[Open the file](inputs/build/data.js) · JavaScript code, 13 KB

```
/* Schedule feed, published by Donor Operations. Read by every live version of the booking pages.
   Feed published 2026-05-17 22:00. */
window.ODBS_FEED = {
  "published": "2026-05-17T22:00",
  "centers": [
    {"id": "C01", "name": "West Broad Donor Center", "address": "4716 West Broad Street", "city": "Richmond", "zip": "23230", "types": ["WB", "PLT", "DR"], "hours": {"1": ["07:30", "18:30"], "2": ["07:30", "18:30"], "3": ["07:30", "18:30"], "4": ["07:30", "18:30"], "5": ["07:00", "15:00"], "6": ["07:30", "14:00"]}},
    {"id": "C02", "name": "Midlothian Donor Center", "address": "13241 Midlothian Turnpike, Suite 110", "city": "Midlothian", "zip": "23113", "types": ["WB", "PLT", "DR"], "hours": {"1": ["10:00", "18:30"], "2": ["10:00", "18:30"], "3": ["10:00", "18:30"], "4": ["10:00", "18:30"], "6": ["08:00", "14:00"]}},
    {"id": "C03", "name": "Short Pump Donor Center", "address": "11509 Pouncey Place", "city": "Glen Allen", "zip": "23060", "types": ["WB", "PLT"], "hours": {"1": ["10:00", "18:00"], "2": ["10:00", "18:00"], "4": ["10:00", "18:00"], "5": ["07:30", "14:30"], "0": ["08:00", "13:00"]}},
    {"id": "C04", "name": "Mechanicsville Donor Center", "address": "7324 Bell Creek Road", "city": "Mechanicsville", "zip": "23111", "types": ["WB", "DR"], "hours": {"2": ["11:00", "19:00"], "3": ["11:00", "19:00"], "4": ["11:00", "19:00"], "6": ["08:00", "13:00"]}},
    {"id": "C05", "name": "Colonial Heights Donor Center", "address": "1907 Southpark Crossing", "city": "Colonial Heights", "zip": "23834", "types": ["WB", "PLT"], "hours": {"1": ["11:00", "18:30"], "3": ["11:00", "18:30"], "5": ["08:00", "14:00"], "6": ["08:00", "13:00"]}}
  ],
  "closures": [
    ["C01", "2026-05-25"],
    ["C02", "2026-05-25"],
    ["C05", "2026-05-25"],
    ["C01", "2026-06-19"],
    ["C03", "2026-06-19"],
    ["C05", "2026-06-19"],
    ["C01", "2026-07-03"],
    ["C03", "2026-07-03"],
    ["C05", "2026-07-03"],
    ["C01", "2026-07-04"],
    ["C02", "2026-07-04"],
    ["C04", "2026-07-04"],
    ["C05", "2026-07-04"],
    ["C04", "2026-06-10"]
  ],
  "drives": [
    {"id": "OD-26-0404", "name": "Mount Olivet AME Church", "address": "1223 North 25th Street", "city": "Richmond", "zip": "23223", "date": "2026-05-23", "open": "08:30", "close": "13:30", "types": ["WB", "DR"]},
    {"id": "OD-26-0405", "name": "Shockoe Commons Lobby", "address": "1309 East Cary Street", "city": "Richmond", "zip": "23219", "date": "2026-05-23", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0406", "name": "Appomattox Basin YMCA", "address": "120 North Madison Street", "city": "Petersburg", "zip": "23803", "date": "2026-05-26", "open": "10:00", "close": "15:00", "types": ["WB"]},
    {"id": "OD-26-0407", "name": "New Kent Visitor Center", "address": "11825 Vineyards Parkway", "city": "New Kent", "zip": "23124", "date": "2026-05-27", "open": "10:00", "close": "15:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0408", "name": "Prince George Scout Hut", "address": "6450 Courthouse Road", "city": "Prince George", "zip": "23875", "date": "2026-05-28", "open": "12:00", "close": "17:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0409", "name": "Hanover Volunteer Fire Company 9", "address": "10255 Ashcake Road", "city": "Ashland", "zip": "23005", "date": "2026-05-28", "open": "09:00", "close": "14:00", "types": ["WB"]},
    {"id": "OD-26-0411", "name": "Ginter Park Community Church", "address": "1410 Westwood Avenue", "city": "Richmond", "zip": "23227", "date": "2026-05-28", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0412", "name": "Laburnum Square Shopping Center", "address": "4816 South Laburnum Avenue", "city": "Henrico", "zip": "23231", "date": "2026-05-28", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0413", "name": "Swift Creek Swim Club", "address": "6101 Woodlake Village Parkway", "city": "Midlothian", "zip": "23112", "date": "2026-05-29", "open": "09:00", "close": "14:00", "types": ["WB"]},
    {"id": "OD-26-0415", "name": "Ashland Train Depot Green", "address": "112 North Railroad Avenue", "city": "Ashland", "zip": "23005", "date": "2026-05-29", "open": "14:00", "close": "19:00", "types": ["WB"]},
    {"id": "OD-26-0417", "name": "Oak Hollow High School, Gym B", "address": "5800 Deer Run Road", "city": "Midlothian", "zip": "23112", "date": "2026-05-29", "open": "08:30", "close": "13:30", "types": ["WB"]},
    {"id": "OD-26-0419", "name": "Henrico West Recreation Center", "address": "8600 Dixon Powers Drive", "city": "Henrico", "zip": "23228", "date": "2026-05-30", "open": "10:00", "close": "15:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0421", "name": "Manchester Rotary Club", "address": "915 Hull Street", "city": "Richmond", "zip": "23224", "date": "2026-05-30", "open": "10:00", "close": "15:00", "types": ["WB"]},
    {"id": "OD-26-0422", "name": "Chesterfield Registrar's Annex", "address": "9710 Lori Lane", "city": "Chesterfield", "zip": "23832", "date": "2026-05-30", "open": "09:00", "close": "14:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0423", "name": "Riverbend Baptist Church", "address": "3401 Courthouse Road", "city": "Hopewell", "zip": "23860", "date": "2026-06-01", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0424", "name": "Atlee Station Fieldhouse", "address": "9414 Atlee Station Road", "city": "Mechanicsville", "zip": "23116", "date": "2026-06-02", "open": "14:00", "close": "19:00", "types": ["WB"]},
    {"id": "OD-26-0425", "name": "Varina Branch Library", "address": "1875 New Market Road", "city": "Henrico", "zip": "23231", "date": "2026-06-02", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0426", "name": "Powhatan Village Pavilion", "address": "3834 Old Buckingham Road", "city": "Powhatan", "zip": "23139", "date": "2026-06-05", "open": "14:00", "close": "19:00", "types": ["WB"]},
    {"id": "OD-26-0427", "name": "Bon Air Civic Association", "address": "8851 Forest Hill Avenue", "city": "Richmond", "zip": "23235", "date": "2026-06-05", "open": "09:00", "close": "14:00", "types": ["WB"]},
    {"id": "OD-26-0430", "name": "Brightwater Credit Union, Innsbrook", "address": "4300 Cox Road", "city": "Glen Allen", "zip": "23060", "date": "2026-06-06", "open": "09:00", "close": "14:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0431", "name": "Dinwiddie Agricultural Expo", "address": "14301 Boydton Plank Road", "city": "Dinwiddie", "zip": "23841", "date": "2026-06-06", "open": "13:00", "close": "18:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0433", "name": "Goochland Farm Bureau Hall", "address": "2955 River Road West", "city": "Goochland", "zip": "23063", "date": "2026-06-06", "open": "08:30", "close": "13:30", "types": ["WB"]},
    {"id": "OD-26-0434", "name": "Tredway Logistics, Bldg 4", "address": "2650 Bellwood Road", "city": "North Chesterfield", "zip": "23237", "date": "2026-06-06", "open": "08:30", "close": "13:30", "types": ["WB"]},
    {"id": "OD-26-0435", "name": "Ginter Park Community Church", "address": "1410 Westwood Avenue", "city": "Richmond", "zip": "23227", "date": "2026-06-08", "open": "13:00", "close": "18:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0436", "name": "Brightwater Credit Union, Innsbrook", "address": "4300 Cox Road", "city": "Glen Allen", "zip": "23060", "date": "2026-06-08", "open": "14:00", "close": "19:00", "types": ["WB"]},
    {"id": "OD-26-0437", "name": "Appomattox Basin YMCA", "address": "120 North Madison Street", "city": "Petersburg", "zip": "23803", "date": "2026-06-09", "open": "10:00", "close": "15:00", "types": ["WB"]},
    {"id": "OD-26-0440", "name": "Prince George Scout Hut", "address": "6450 Courthouse Road", "city": "Prince George", "zip": "23875", "date": "2026-06-10", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0441", "name": "Laburnum Square Shopping Center", "address": "4816 South Laburnum Avenue", "city": "Henrico", "zip": "23231", "date": "2026-06-12", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0442", "name": "Atlee Station Fieldhouse", "address": "9414 Atlee Station Road", "city": "Mechanicsville", "zip": "23116", "date": "2026-06-13", "open": "08:30", "close": "13:30", "types": ["WB"]},
    {"id": "OD-26-0444", "name": "Swift Creek Swim Club", "address": "6101 Woodlake Village Parkway", "city": "Midlothian", "zip": "23112", "date": "2026-06-17", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0445", "name": "Hanover Volunteer Fire Company 9", "address": "10255 Ashcake Road", "city": "Ashland", "zip": "23005", "date": "2026-06-17", "open": "14:00", "close": "19:00", "types": ["WB"]},
    {"id": "OD-26-0448", "name": "Henrico West Recreation Center", "address": "8600 Dixon Powers Drive", "city": "Henrico", "zip": "23228", "date": "2026-06-20", "open": "13:00", "close": "18:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0449", "name": "Goochland Farm Bureau Hall", "address": "2955 River Road West", "city": "Goochland", "zip": "23063", "date": "2026-06-20", "open": "11:00", "close": "16:00", "types": ["WB"]},
    {"id": "OD-26-0472", "name": "Church Hill Farmers Market", "address": "2300 Jefferson Avenue", "city": "Richmond", "zip": "23223", "date": "2026-06-20", "open": "09:00", "close": "13:00", "types": ["WB"]},
    {"id": "OD-26-0450", "name": "Shockoe Commons Lobby", "address": "1309 East Cary Street", "city": "Richmond", "zip": "23219", "date": "2026-06-22", "open": "13:00", "close": "18:00", "types": ["WB"]},
    {"id": "OD-26-0452", "name": "Oak Hollow High School, Gym B", "address": "5800 Deer Run Road", "city": "Midlothian", "zip": "23112", "date": "2026-06-26", "open": "10:00", "close": "15:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0453", "name": "Dinwiddie Agricultural Expo", "address": "14301 Boydton Plank Road", "city": "Dinwiddie", "zip": "23841", "date": "2026-06-26", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0454", "name": "Ashland Train Depot Green", "address": "112 North Railroad Avenue", "city": "Ashland", "zip": "23005", "date": "2026-06-26", "open": "08:30", "close": "13:30", "types": ["WB", "DR"]},
    {"id": "OD-26-0455", "name": "Riverbend Baptist Church", "address": "3401 Courthouse Road", "city": "Hopewell", "zip": "23860", "date": "2026-06-29", "open": "09:00", "close": "14:00", "types": ["WB"]},
    {"id": "OD-26-0457", "name": "Mount Olivet AME Church", "address": "1223 North 25th Street", "city": "Richmond", "zip": "23223", "date": "2026-06-30", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0458", "name": "Chesterfield Registrar's Annex", "address": "9710 Lori Lane", "city": "Chesterfield", "zip": "23832", "date": "2026-07-02", "open": "11:00", "close": "16:00", "types": ["WB"]},
    {"id": "OD-26-0459", "name": "Tredway Logistics, Bldg 4", "address": "2650 Bellwood Road", "city": "North Chesterfield", "zip": "23237", "date": "2026-07-02", "open": "11:00", "close": "16:00", "types": ["WB"]},
    {"id": "OD-26-0462", "name": "Powhatan Village Pavilion", "address": "3834 Old Buckingham Road", "city": "Powhatan", "zip": "23139", "date": "2026-07-07", "open": "13:00", "close": "18:00", "types": ["WB"]},
    {"id": "OD-26-0463", "name": "Varina Branch Library", "address": "1875 New Market Road", "city": "Henrico", "zip": "23231", "date": "2026-07-08", "open": "08:30", "close": "13:30", "types": ["WB"]},
    {"id": "OD-26-0464", "name": "Bon Air Civic Association", "address": "8851 Forest Hill Avenue", "city": "Richmond", "zip": "23235", "date": "2026-07-09", "open": "10:00", "close": "15:00", "types": ["WB"]},
    {"id": "OD-26-0466", "name": "Shockoe Commons Lobby", "address": "1309 East Cary Street", "city": "Richmond", "zip": "23219", "date": "2026-07-10", "open": "12:00", "close": "17:00", "types": ["WB"]},
    {"id": "OD-26-0468", "name": "Varina Branch Library", "address": "1875 New Market Road", "city": "Henrico", "zip": "23231", "date": "2026-07-14", "open": "09:00", "close": "14:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0469", "name": "Brightwater Credit Union, Innsbrook", "address": "4300 Cox Road", "city": "Glen Allen", "zip": "23060", "date": "2026-07-14", "open": "10:00", "close": "15:00", "types": ["WB", "DR"]},
    {"id": "OD-26-0470", "name": "Saint Brigid Parish Hall", "address": "2205 Grove Avenue", "city": "Richmond", "zip": "23220", "date": "2026-07-15", "open": "12:00", "close": "17:00", "types": ["WB"]}
  ]
};

/* Staging test donors. "Book again" links open the page as ?again=<token>. */
window.ODBS_DONORS = {
  "TK-WB-0318": {"first": "Dana", "last": "Whitlow", "dob": "1984-07-09", "phone": "804-555-0118", "email": "dana.whitlow@donor.test", "site": "C01", "lastType": "WB", "lastDate": "2026-03-18"},
  "TK-WB-0420": {"first": "Reggie", "last": "Sandoval", "dob": "1991-11-30", "phone": "804-555-0163", "email": "r.sandoval@donor.test", "site": "C04", "lastType": "WB", "lastDate": "2026-04-20"},
  "TK-PL-0512": {"first": "Priya", "last": "Venkat", "dob": "1978-02-14", "phone": "804-555-0127", "email": "pvenkat@donor.test", "site": "C02", "lastType": "PLT", "lastDate": "2026-05-12"},
  "TK-DR-0324": {"first": "Marcus", "last": "Oyelaran", "dob": "1980-10-02", "phone": "804-555-0194", "email": "m.oyelaran@donor.test", "site": "C01", "lastType": "DR", "lastDate": "2026-03-24"}
};
```

## build/index.html

[Open the file](inputs/build/index.html) · web page, 7 KB

```
Book a blood donation | Old Dominion Blood Services 

 Skip to main content 

     Old Dominion  Blood Services 

          Book 

          Help 

   Book a blood donation

     About you

     Place

     Time

     Details

     Review

       About you

           Date of birth 

           What would you like to give? 

           What did you give last time? 

           Date of your last donation 

         Continue 

       Choose a place

           City or town 

           Places to give 

         Continue 

       Choose a time

         Date 

       Continue 

       Your details

           First name 

           Last name 

           Mobile phone 

           Email 

           A parent or guardian will sign form MA-16 and I will bring it with me 

           Text me reminders about this appointment. Message and data rates may apply. Reply STOP to end. 

         Continue 

       Review your booking

         Correct my last donation 

             What did you give last time? 

             Date of your last donation 

           Update 

       You are booked

       Your reference is   .

        Add to calendar 

       Bring photo ID. Eat a meal and drink plenty of water before you come.

     Your booking

     Confirm booking 

   Confirm booking 

     Questions about giving? Call the donor line on  804-555-0100 , Monday to Saturday, 7:00 AM to 7:00 PM.

     Old Dominion Blood Services, Richmond, Virginia. Booking pages
```

## build/styles.css

[Open the file](inputs/build/styles.css) · style sheet, 5 KB

```
/* ODBS booking pages 4.8.0-rc.3 */
:root {
  --brand: #E1313C;
  --ink: #2B2B2B;
  --link: #1B4F8A;
  --tint: #FBEFF1;
  --line: #767676;
  --bad: #A11212;
}
* { box-sizing: border-box; }
html { font-size: 100%; scroll-padding-top: 1rem; }
body { margin: 0; font: 1rem/1.5 "Source Sans 3", "Segoe UI", Arial, sans-serif; color: var(--ink); background: #FFFFFF; }
[hidden] { display: none !important; }
.wrap { max-width: 64rem; margin: 0 auto; padding: 0 1rem; }
a { color: var(--link); }
:focus-visible { outline: 3px solid var(--link); outline-offset: 2px; }
[tabindex="-1"]:focus { outline: none; }
.skip { position: absolute; left: -999px; top: 0; background: #FFFFFF; padding: .5rem 1rem; }
.skip:focus { left: 0; z-index: 10; }

.site-header { border-bottom: 4px solid var(--brand); }
.head-row { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: .5rem 1.5rem; padding-top: .75rem; padding-bottom: .75rem; }
.logo { margin: 0; font-size: 1.25rem; font-weight: 700; }
.logo span { font-weight: 400; }
nav ul { list-style: none; margin: 0; padding: 0; display: flex; gap: 1.5rem; }
nav a { display: inline-block; padding: .25rem 0; }
nav a[aria-current] { font-weight: 700; text-decoration-thickness: 3px; }

h1 { font-size: 1.875rem; line-height: 1.2; font-weight: 400; color: var(--brand); margin: 1.5rem 0 1rem; }
h2 { font-size: 1.25rem; line-height: 1.3; font-weight: 700; margin: 0 0 .75rem; }
section > h2 { color: var(--brand); }

.progress { list-style: none; display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; padding: 0; margin: 0 0 1.25rem; color: #595959; }
.progress li[aria-current] { color: var(--ink); font-weight: 700; border-bottom: 3px solid var(--ink); }

.alert:not(:empty) { border: 2px solid var(--bad); color: var(--bad); padding: .75rem 1rem; margin-bottom: 1.25rem; }
.notice { font-size: 1.125rem; font-weight: 700; color: var(--brand); background: #FFFFFF; border-left: 4px solid var(--brand); padding: .25rem 0 .25rem .75rem; }

.columns { display: flex; gap: 2.5rem; align-items: flex-start; }
.steps { flex: 1 1 auto; min-width: 0; padding-bottom: 2.5rem; }
.side { flex: 0 0 17rem; background: var(--tint); padding: 1rem; }
.side .btn { width: 100%; }

.field { margin: 0 0 1.125rem; }
.field label, legend { display: block; font-weight: 600; margin-bottom: .25rem; }
fieldset { border: 0; padding: 0; margin: 0 0 1.125rem; min-width: 0; }
input:not([type=radio]):not([type=checkbox]), select { font: inherit; color: inherit; width: 100%; max-width: 24rem; min-height: 2.75rem; padding: .5rem .625rem; border: 1px solid var(--line); border-radius: 3px; background: #FFFFFF; }
[aria-invalid=true] { border: 2px solid var(--bad) !important; }
.err { color: var(--bad); margin: .25rem 0 0; }
.err:empty { display: none; }
.radio, .check { display: flex; flex-wrap: wrap; gap: 0 .625rem; align-items: flex-start; margin: 0; padding: .375rem 0; }
.radio label, .check label { flex: 1 1 0; min-width: 0; }
.radio input, .check input { width: 1.5rem; height: 1.5rem; margin: 0; flex: none; }
.check .err { flex-basis: 100%; }
.check { margin-bottom: 1rem; }
.places { max-height: none; }
.places strong { display: block; }

.btn { display: inline-block; font: inherit; font-weight: 700; color: #FFFFFF; background: var(--brand); border: 2px solid var(--brand); border-radius: 3px; padding: .5rem 1.25rem; min-height: 2.75rem; cursor: pointer; text-decoration: none; }
.btn-2 { color: var(--link); background: #FFFFFF; border-color: var(--link); }
.link { font: inherit; color: var(--link); background: none; border: 0; padding: .25rem; min-height: 2rem; text-decoration: underline; cursor: pointer; }

.slots { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 1.25rem; }
.chip { font: inherit; font-size: .875rem; line-height: 1; height: 22px; min-width: 5rem; padding: 0 .5rem; color: var(--ink); background: #FFFFFF; border: 1px solid var(--line); border-radius: 3px; cursor: pointer; }
.chip[aria-pressed=true] { color: #FFFFFF; background: var(--link); border-color: var(--link); }

.review { margin: 0 0 1.25rem; }
.review div { display: flex; flex-wrap: wrap; gap: 0 1rem; align-items: center; border-bottom: 1px solid #D5D5D5; padding: .5rem 0; }
.review dt { flex: 0 0 8rem; font-weight: 600; }
.review dd { flex: 1 1 12rem; margin: 0; min-width: 0; overflow-wrap: anywhere; }
details { margin-bottom: 1.25rem; }
summary { color: var(--link); cursor: pointer; padding: .25rem 0; margin-bottom: .5rem; }

.bar { display: none; }

.site-footer { border-top: 1px solid #D5D5D5; padding: 1rem 0; }
.site-footer .fine { color: #8A8A8A; font-size: .875rem; }

@media (max-width: 48rem) {
  .columns { display: block; }
  .side { margin-bottom: 2rem; }
}
@media (max-width: 30rem) {
  .side { display: none; }
  .bar { display: flex; gap: .75rem; align-items: center; position: fixed; left: 0; right: 0; bottom: 0; background: #FFFFFF; border-top: 2px solid var(--ink); padding: .5rem 1rem; padding-bottom: calc(.5rem + env(safe-area-inset-bottom)); }
  .bar p { flex: 1 1 0; min-width: 0; margin: 0; font-size: .875rem; line-height: 1.3; }
  .bar .btn { flex: none; }
  .has-bar { padding-bottom: 7rem; }
  html:has(.has-bar) { scroll-padding-bottom: 7rem; }
}
```

## device\_lab\_results\_4.8.0.xlsx

[Open the file](inputs/device_lab_results_4.8.0.xlsx) · Excel workbook, 8 KB

**Sheet: Sessions**

| Session | Date | Environment | Device and browser | Build shown in footer | Switches | Technician | Remarks |
|---|---|---|---|---|---|---|---|
| LS-2611 | 2026-05-12 | iPhone | iPhone 15, iOS 26.4, Safari | 4.8.0-rc.2+9c1e04b | As built, all on | A. James |   |
| LS-2614 | 2026-05-15 | Android | Pixel 9, Android 16, Chrome 148 | 4.8.0-rc.3+41fa7c2 | As built, all on | A. James | Stopped at 4:30 PM, bench needed |
| LS-2615 | 2026-05-15 | NVDA | Windows 11, Firefox 150, NVDA 2026.1 | 4.8.0-rc.3+41fa7c2 | As built, all on | A. James | Speech viewer saved: nvda\_speech\_LS-2615.txt |
| LS-2617 | 2026-05-15 | iPhone | iPhone 15 profile in Chrome 148 device toolbar, Windows 11 | 4.8.0-rc.3+41fa7c2 | As built, all on | A. James | Phones were out with the Fredericksburg mobile team |

**Sheet: Results**

| Session | Case | Result | Note |
|---|---|---|---|
| LS-2611 | B-01 | Pass |   |
| LS-2611 | B-02 | Pass | Drive at Ginter Park |
| LS-2611 | B-05 | Pass | Changed date to 4/20. Sent back to choose again |
| LS-2611 | B-07 | Pass |   |
| LS-2611 | B-09 | Pass |   |
| LS-2611 | B-10 | Pass | File opens in Calendar, right day |
| LS-2611 | B-15 | Pass | TK-WB-0420 |
| LS-2611 | L-01 | Pass |   |
| LS-2611 | L-02 | Fail | Bottom of Confirm booking is behind Safari's toolbar until the page is scrolled |
| LS-2611 | L-03 | Pass |   |
| LS-2611 | A-02 | Pass | VoiceOver, 11 min |
| LS-2611 | A-04 | Pass | Pinch to 300% |
| LS-2614 | B-01 | Pass |   |
| LS-2614 | B-02 | Pass |   |
| LS-2614 | B-03 | Pass |   |
| LS-2614 | B-07 | Pass |   |
| LS-2614 | B-09 | Pass |   |
| LS-2614 | L-01 | Pass |   |
| LS-2614 | L-02 | Pass |   |
| LS-2614 | L-03 | Pass |   |
| LS-2614 | A-05 | Fail | Time buttons measure 22 px high. Minimum is 24 |
| LS-2614 | A-04 | Not run | Out of time |
| LS-2615 | B-01 | Pass |   |
| LS-2615 | B-18 | Pass |   |
| LS-2615 | A-02 | Pass |   |
| LS-2615 | A-06 | Pass | Number of times and too-soon message both read out. See speech log |
| LS-2615 | A-08 | Pass |   |
| LS-2617 | L-01 | Pass |   |
| LS-2617 | L-02 | Pass | Confirm booking clear of the bottom edge. rc.2 problem gone |
| LS-2617 | B-01 | Pass |   |
| LS-2617 | B-05 | Pass | Date change |

**Sheet: Bench time**

| Day | Open bench time | Remarks |
|---|---|---|
| Mon May 18 | None | Donor app regression |
| Tue May 19 | None | Donor app regression |
| Wed May 20 | 8:00 AM to 12:00 PM | One technician. Phones back Tuesday night |
| Thu May 21 | None | Scanner acceptance, all day |
| Fri May 22 | 1:00 PM to 4:00 PM |   |
| Allow 10 minutes for each case on each device, including setup. To book, email Arthur James by 5:00 PM the day before with the case list, build and switch setting. |   |   |

## drive\_calendar\_export\_2026-05-15.csv

[Open the file](inputs/drive_calendar_export_2026-05-15.csv) · CSV table, 10 KB

| entry\_id | entry\_type | name | address | city | zip | date | opens | closes | donation\_types | status | last\_updated | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | CENTER | West Broad Donor Center | 4716 West Broad Street | Richmond | 23230 |   |   |   | WB/PLT/DR | OPEN | 2026-04-01 | Mon 07:30-18:30; Tue 07:30-18:30; Wed 07:30-18:30; Thu 07:30-18:30; Fri 07:00-15:00; Sat 07:30-14:00 |
| C02 | CENTER | Midlothian Donor Center | 13241 Midlothian Turnpike, Suite 110 | Midlothian | 23113 |   |   |   | WB/PLT/DR | OPEN | 2026-04-01 | Mon 10:00-18:30; Tue 10:00-18:30; Wed 10:00-18:30; Thu 10:00-18:30; Sat 08:00-14:00 |
| C03 | CENTER | Short Pump Donor Center | 11509 Pouncey Place | Glen Allen | 23060 |   |   |   | WB/PLT | OPEN | 2026-04-01 | Sun 08:00-13:00; Mon 10:00-18:00; Tue 10:00-18:00; Thu 10:00-18:00; Fri 07:30-14:30 |
| C04 | CENTER | Mechanicsville Donor Center | 7324 Bell Creek Road | Mechanicsville | 23111 |   |   |   | WB/DR | OPEN | 2026-04-01 | Tue 11:00-19:00; Wed 11:00-19:00; Thu 11:00-19:00; Sat 08:00-13:00 |
| C05 | CENTER | Colonial Heights Donor Center | 1907 Southpark Crossing | Colonial Heights | 23834 |   |   |   | WB/PLT | OPEN | 2026-04-01 | Mon 11:00-18:30; Wed 11:00-18:30; Fri 08:00-14:00; Sat 08:00-13:00 |
| CL-031 | CLOSURE | West Broad Donor Center |   | Richmond |   | 2026-05-25 |   |   |   | CLOSED | 2026-04-01 | Memorial Day |
| CL-032 | CLOSURE | Midlothian Donor Center |   | Midlothian |   | 2026-05-25 |   |   |   | CLOSED | 2026-04-01 | Memorial Day |
| CL-033 | CLOSURE | Short Pump Donor Center |   | Glen Allen |   | 2026-05-25 |   |   |   | CLOSED | 2026-04-01 | Memorial Day |
| CL-034 | CLOSURE | Colonial Heights Donor Center |   | Colonial Heights |   | 2026-05-25 |   |   |   | CLOSED | 2026-04-01 | Memorial Day |
| CL-035 | CLOSURE | West Broad Donor Center |   | Richmond |   | 2026-06-19 |   |   |   | CLOSED | 2026-04-01 | Juneteenth |
| CL-036 | CLOSURE | Short Pump Donor Center |   | Glen Allen |   | 2026-06-19 |   |   |   | CLOSED | 2026-04-01 | Juneteenth |
| CL-037 | CLOSURE | Colonial Heights Donor Center |   | Colonial Heights |   | 2026-06-19 |   |   |   | CLOSED | 2026-04-01 | Juneteenth |
| CL-038 | CLOSURE | West Broad Donor Center |   | Richmond |   | 2026-07-03 |   |   |   | CLOSED | 2026-04-01 | Independence Day (observed) |
| CL-039 | CLOSURE | Short Pump Donor Center |   | Glen Allen |   | 2026-07-03 |   |   |   | CLOSED | 2026-04-01 | Independence Day (observed) |
| CL-040 | CLOSURE | Colonial Heights Donor Center |   | Colonial Heights |   | 2026-07-03 |   |   |   | CLOSED | 2026-04-01 | Independence Day (observed) |
| CL-041 | CLOSURE | West Broad Donor Center |   | Richmond |   | 2026-07-04 |   |   |   | CLOSED | 2026-04-01 | Independence Day |
| CL-042 | CLOSURE | Midlothian Donor Center |   | Midlothian |   | 2026-07-04 |   |   |   | CLOSED | 2026-04-01 | Independence Day |
| CL-043 | CLOSURE | Mechanicsville Donor Center |   | Mechanicsville |   | 2026-07-04 |   |   |   | CLOSED | 2026-04-01 | Independence Day |
| CL-044 | CLOSURE | Colonial Heights Donor Center |   | Colonial Heights |   | 2026-07-04 |   |   |   | CLOSED | 2026-04-01 | Independence Day |
| CL-045 | CLOSURE | Mechanicsville Donor Center |   | Mechanicsville |   | 2026-06-10 |   |   |   | CLOSED | 2026-05-06 | Staff training, closed all day |
| OD-26-0404 | MOBILE | Mount Olivet AME Church | 1223 North 25th Street | Richmond | 23223 | 2026-05-23 | 08:30 | 13:30 | WB/DR | CANCELLED | 2026-05-13 | Building closed for repairs. Host told 5/13 |
| OD-26-0405 | MOBILE | Shockoe Commons Lobby | 1309 East Cary Street | Richmond | 23219 | 2026-05-23 | 12:00 | 17:00 | WB | CONFIRMED | 2026-04-09 |   |
| OD-26-0406 | MOBILE | Appomattox Basin YMCA | 120 North Madison Street | Petersburg | 23803 | 2026-05-26 | 10:00 | 15:00 | WB | CONFIRMED | 2026-04-19 |   |
| OD-26-0407 | MOBILE | New Kent Visitor Center | 11825 Vineyards Parkway | New Kent | 23124 | 2026-05-27 | 10:00 | 15:00 | WB/DR | CONFIRMED | 2026-04-26 |   |
| OD-26-0408 | MOBILE | Prince George Scout Hut | 6450 Courthouse Road | Prince George | 23875 | 2026-05-28 | 12:00 | 17:00 | WB/DR | CONFIRMED | 2026-05-03 |   |
| OD-26-0409 | MOBILE | Hanover Volunteer Fire Company 9 | 10255 Ashcake Road | Ashland | 23005 | 2026-05-28 | 09:00 | 14:00 | WB | CONFIRMED | 2026-04-11 |   |
| OD-26-0411 | MOBILE | Ginter Park Community Church | 1410 Westwood Avenue | Richmond | 23227 | 2026-05-28 | 12:00 | 17:00 | WB | CONFIRMED | 2026-04-23 |   |
| OD-26-0412 | MOBILE | Laburnum Square Shopping Center | 4816 South Laburnum Avenue | Henrico | 23231 | 2026-05-28 | 12:00 | 17:00 | WB | CONFIRMED | 2026-04-14 |   |
| OD-26-0413 | MOBILE | Swift Creek Swim Club | 6101 Woodlake Village Parkway | Midlothian | 23112 | 2026-05-29 | 09:00 | 14:00 | WB | CONFIRMED | 2026-05-10 |   |
| OD-26-0415 | MOBILE | Ashland Train Depot Green | 112 North Railroad Avenue | Ashland | 23005 | 2026-05-29 | 14:00 | 19:00 | WB | CONFIRMED | 2026-05-05 |   |
| OD-26-0417 | MOBILE | Oak Hollow High School, Gym B | 5800 Deer Run Road | Midlothian | 23112 | 2026-05-29 | 08:30 | 13:30 | WB | CONFIRMED | 2026-04-24 |   |
| OD-26-0419 | MOBILE | Henrico West Recreation Center | 8600 Dixon Powers Drive | Henrico | 23228 | 2026-05-30 | 10:00 | 15:00 | WB/DR | CONFIRMED | 2026-05-05 |   |
| OD-26-0421 | MOBILE | Manchester Rotary Club | 915 Hull Street | Richmond | 23224 | 2026-05-30 | 10:00 | 15:00 | WB | CONFIRMED | 2026-04-13 |   |
| OD-26-0422 | MOBILE | Chesterfield Registrar's Annex | 9710 Lori Lane | Chesterfield | 23832 | 2026-05-30 | 09:00 | 14:00 | WB/DR | CONFIRMED | 2026-04-12 |   |
| OD-26-0423 | MOBILE | Riverbend Baptist Church | 3401 Courthouse Road | Hopewell | 23860 | 2026-06-01 | 12:00 | 17:00 | WB | CONFIRMED | 2026-04-08 |   |
| OD-26-0424 | MOBILE | Atlee Station Fieldhouse | 9414 Atlee Station Road | Mechanicsville | 23116 | 2026-06-02 | 14:00 | 19:00 | WB | CONFIRMED | 2026-04-16 |   |
| OD-26-0425 | MOBILE | Varina Branch Library | 1875 New Market Road | Henrico | 23231 | 2026-06-02 | 12:00 | 17:00 | WB | CONFIRMED | 2026-05-11 |   |
| OD-26-0426 | MOBILE | Powhatan Village Pavilion | 3834 Old Buckingham Road | Powhatan | 23139 | 2026-06-05 | 14:00 | 19:00 | WB | CONFIRMED | 2026-04-18 |   |
| OD-26-0427 | MOBILE | Bon Air Civic Association | 8851 Forest Hill Avenue | Richmond | 23235 | 2026-06-05 | 09:00 | 14:00 | WB | CONFIRMED | 2026-04-15 |   |
| OD-26-0429 | MOBILE | Saint Brigid Parish Hall | 2205 Grove Avenue | Richmond | 23220 | 2026-06-05 | 11:00 | 16:00 | WB | TENTATIVE | 2026-04-09 | Host to confirm room |
| OD-26-0430 | MOBILE | Brightwater Credit Union, Innsbrook | 4300 Cox Road | Glen Allen | 23060 | 2026-06-06 | 09:00 | 14:00 | WB/DR | CONFIRMED | 2026-04-15 |   |
| OD-26-0431 | MOBILE | Dinwiddie Agricultural Expo | 14301 Boydton Plank Road | Dinwiddie | 23841 | 2026-06-06 | 13:00 | 18:00 | WB/DR | CONFIRMED | 2026-05-04 |   |
| OD-26-0433 | MOBILE | Goochland Farm Bureau Hall | 2955 River Road West | Goochland | 23063 | 2026-06-06 | 08:30 | 13:30 | WB | CONFIRMED | 2026-04-13 |   |
| OD-26-0434 | MOBILE | Tredway Logistics, Bldg 4 | 2650 Bellwood Road | North Chesterfield | 23237 | 2026-06-06 | 08:30 | 13:30 | WB | CONFIRMED | 2026-05-11 |   |
| OD-26-0435 | MOBILE | Ginter Park Community Church | 1410 Westwood Avenue | Richmond | 23227 | 2026-06-08 | 13:00 | 18:00 | WB/DR | CONFIRMED | 2026-04-28 |   |
| OD-26-0436 | MOBILE | Brightwater Credit Union, Innsbrook | 4300 Cox Road | Glen Allen | 23060 | 2026-06-08 | 14:00 | 19:00 | WB | CONFIRMED | 2026-04-22 |   |
| OD-26-0437 | MOBILE | Appomattox Basin YMCA | 120 North Madison Street | Petersburg | 23803 | 2026-06-09 | 10:00 | 15:00 | WB | CONFIRMED | 2026-05-02 |   |
| OD-26-0439 | MOBILE | New Kent Visitor Center | 11825 Vineyards Parkway | New Kent | 23124 | 2026-06-09 | 14:00 | 19:00 | WB | CANCELLED | 2026-04-27 | Host withdrew |
| OD-26-0440 | MOBILE | Prince George Scout Hut | 6450 Courthouse Road | Prince George | 23875 | 2026-06-10 | 12:00 | 17:00 | WB | CONFIRMED | 2026-04-19 |   |
| OD-26-0441 | MOBILE | Laburnum Square Shopping Center | 4816 South Laburnum Avenue | Henrico | 23231 | 2026-06-12 | 12:00 | 17:00 | WB | CONFIRMED | 2026-04-11 |   |
| OD-26-0442 | MOBILE | Atlee Station Fieldhouse | 9414 Atlee Station Road | Mechanicsville | 23116 | 2026-06-13 | 08:30 | 13:30 | WB | CONFIRMED | 2026-04-25 |   |
| OD-26-0444 | MOBILE | Swift Creek Swim Club | 6101 Woodlake Village Parkway | Midlothian | 23112 | 2026-06-17 | 12:00 | 17:00 | WB | CONFIRMED | 2026-04-21 |   |
| OD-26-0445 | MOBILE | Hanover Volunteer Fire Company 9 | 10255 Ashcake Road | Ashland | 23005 | 2026-06-17 | 14:00 | 19:00 | WB | CONFIRMED | 2026-05-06 |   |
| OD-26-0447 | MOBILE | Saint Brigid Parish Hall | 2205 Grove Avenue | Richmond | 23220 | 2026-06-18 | 08:30 | 13:30 | WB | TENTATIVE | 2026-05-09 | Awaiting insurance certificate |
| OD-26-0448 | MOBILE | Henrico West Recreation Center | 8600 Dixon Powers Drive | Henrico | 23228 | 2026-06-20 | 13:00 | 18:00 | WB/DR | CONFIRMED | 2026-05-14 | Moved from Tuesday; date shown is the new one |
| OD-26-0449 | MOBILE | Goochland Farm Bureau Hall | 2955 River Road West | Goochland | 23063 | 2026-06-20 | 11:00 | 16:00 | WB | CONFIRMED | 2026-04-23 |   |
| OD-26-0450 | MOBILE | Shockoe Commons Lobby | 1309 East Cary Street | Richmond | 23219 | 2026-06-22 | 13:00 | 18:00 | WB | CONFIRMED | 2026-04-28 |   |
| OD-26-0452 | MOBILE | Oak Hollow High School, Gym B | 5800 Deer Run Road | Midlothian | 23112 | 2026-06-26 | 13:00 | 18:00 | WB/DR | CONFIRMED | 2026-05-12 | Hours moved at host request |
| OD-26-0453 | MOBILE | Dinwiddie Agricultural Expo | 14301 Boydton Plank Road | Dinwiddie | 23841 | 2026-06-26 | 12:00 | 17:00 | WB | CONFIRMED | 2026-04-30 |   |

… (13 more rows in the original file)

## nvda\_speech\_LS-2615.txt

[Open the file](inputs/nvda_speech_LS-2615.txt) · text, 3 KB

```
ODBS DEVICE LAB   SPEECH VIEWER CAPTURE
Session  LS-2615     Fri 2026-05-15     NVDA 2026.1 / Firefox 150 / Windows 11
Page     index.html?asOf=2026-05-18     Footer: 4.8.0-rc.3+41fa7c2
Keys pressed are in [brackets]. Everything else is NVDA speech.

--- A-08, B-01 -------------------------------------------------
14:06:11  Book a blood donation | Old Dominion Blood Services  document
14:06:14  [Tab]  Skip to main content  link
14:06:15  [Tab]  banner landmark  Main navigation landmark  list with 2 items  Book  link  current page
14:06:17  [Tab]  Help  link
14:06:19  [Tab]  main landmark  About you  region  Date of birth  date edit  month  blank
14:06:38  [Tab x 6]  Continue  button
14:06:40  [Space]
14:06:40  Date of birth  date edit  invalid entry  Enter your date of birth.
14:06:52  [types 04021985]
14:07:10  [Tab]  What would you like to give?  grouping  Whole blood  radio button  not checked  1 of 3
14:07:12  [Space]  checked
14:07:18  [Tab]  What did you give last time?  combo box  invalid entry  Tell us what you gave last time.  Choose one  collapsed
14:07:23  [Down Arrow]  I have not given before
14:07:26  [Tab]  Continue  button
14:07:27  [Space]
14:07:28  Choose a place  heading  level 2
14:07:33  [Tab]  City or town  combo box  All  collapsed
14:07:36  [Tab]  Places to give  grouping  West Broad Donor Center 4716 West Broad Street, Richmond 23230. Donor center  radio button  not checked
14:07:40  [Space]  checked
14:07:46  [Tab]  Continue  button
14:07:47  [Space]
14:07:48  Choose a time  heading  level 2

--- A-06 -------------------------------------------------------
14:21:30  [Tab]  Date  combo box  Choose a date  collapsed
14:21:34  [T x 4]  Thursday, May 28, 2026
14:21:43  [Down Arrow, browse mode]  35 times available
14:21:46  [Tab]  Times  grouping  7:30 AM  toggle button  not pressed
14:21:55  [Shift+Tab]  Date  combo box  Thursday, May 28, 2026  collapsed
14:21:58  [Down Arrow]  Friday, May 29, 2026
14:22:09  [Down Arrow, browse mode]  24 times available
     (page reloaded, last donation set to whole blood 2026-04-20)
14:24:50  [Tab]  Date  combo box  Choose a date  collapsed
14:24:53  [F]  Friday, May 22, 2026
14:25:04  [Down Arrow, browse mode]  That date is too soon after your last donation. You can give from Monday, June 15, 2026.

--- A-02, B-18 -------------------------------------------------
14:31:02  [Space]  9:15 AM  toggle button  pressed
14:31:09  [Tab to Continue]  Continue  button
14:31:10  [Space]
14:31:11  Your details  heading  level 2
14:31:15  [Tab]  First name  edit  blank
14:31:19  [Tab x 5]  Continue  button
14:31:20  [Space]
14:31:21  First name  edit  invalid entry  Enter your first name.  blank
14:32:40  (details typed)  Continue  button  [Space]
14:32:41  Review your booking  heading  level 2
14:33:20  [Tab x 7]  Correct my last donation  button  collapsed
14:33:24  [Tab]  Your booking  complementary landmark  Confirm booking  button
14:33:26  [Space]
14:33:27  You are booked  heading  level 2
14:33:31  [Down Arrow]  Your reference is OD260518-4471.
--- end of capture ---------------------------------------------
```

## release\_notes\_4.8.0.docx

[Open the file](inputs/release_notes_4.8.0.docx) · Word document, 38 KB

#### Release notes: booking pages 4.8.0

Candidate 4.8.0-rc.3+41fa7c2. Replaces 4.7.2 in production.  
Prepared by Stephen Matthews, Front-End Lead, for Andre Patel, Product Owner, Donor Digital. May 14, 2026, revised May 18.

##### What changes

This is the full list. Anything else that differs from 4.7.2 is not intended.

| **Ticket** | **Change**                                                                                                                                                                                                      | **Switch**     |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| ODB-1158   | Double red cells can be booked online at centers and drives that have the equipment. Donors whose last donation was double red cells can book online. In 4.7.2 they are asked to call the donor line.           | doubleRed      |
| ODB-1160   | "Book again" links. A returning donor opens a link from the thank-you email and goes straight to Choose a time, with place and details filled in. First emails carrying the link go out the week after release. | quickRebook    |
| ODB-1163   | Compact booking summary. At 480 px and below, the summary and Confirm booking sit in a bar at the bottom of the Review page. Switched off, the side summary is used as in 4.7.2.                                | compactSummary |
| ODB-1165   | Phone numbers may be typed with spaces, dots, dashes or parentheses, and with a leading 1 or +1. Fixes KI-33.                                                                                                   | None           |
| ODB-1169   | "Add to calendar" button on the confirmation page.                                                                                                                                                              | calendarFile   |
| ODB-1172   | Donors aged 16 may book whole blood and confirm that form MA-16 will be signed. Follows MA-114 revision 6. Approved by Kimberly Snyder, Medical Affairs, April 22.                                              | None           |
| ODB-1180   | New text message wording on Your details: "Text me reminders about this appointment. Message and data rates may apply. Reply STOP to end."                                                                      | None           |
| ODB-1188   | iPhone no longer zooms the page in when a field is tapped.                                                                                                                                                      | None           |
| ODB-1190   | Brand refresh. Primary red moves from \#9E1B32 to \#E1313C for headings, notices and buttons. The agency's color sheet gives 4.5:1 on white. Time buttons are smaller so that a full day fits on one screen.    | None           |
| ODB-1195   | Moves the pages to the new appointment service. Connection tests were run by Infrastructure on May 12 and passed. They are not part of this test run.                                                           | None           |
| ODB-1197   | Browser Back from Review keeps the chosen place. Fixes KI-31.                                                                                                                                                   | None           |

##### Switches

The four switches are in config.js, the settings file. It is published separately from the build, so the web team can change a switch or any other setting without a new build. For a test session, add the switch to the address, for example ?asOf=2026-05-18&doubleRed=0. Each switch can be set on its own.

Fallback agreed with Product on May 6: if double red cells is not ready, release with doubleRed off and the other three on.

##### Dates

| **Date**             | **What happens**                                                                                                                                                  |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Thu May 21, 9:00 PM  | Release window for 4.8.0.                                                                                                                                         |
| Thu May 28, 9:00 PM  | Next release window.                                                                                                                                              |
| Sun May 31, 11:59 PM | The old appointment service is shut down by its supplier. 4.7.2 cannot take bookings after this. The date has been extended twice and will not be extended again. |
| Tue June 2           | Earliest date for another build. The build team is on the donor app release until then.                                                                           |

##### Candidate history

| **Build**    | **Date** | **Notes**                                                                                                                          |
|--------------|----------|------------------------------------------------------------------------------------------------------------------------------------|
| rc.1         | May 5    | First candidate. Not sent to the lab.                                                                                              |
| rc.2+9c1e04b | May 11   | ODB-1172 and ODB-1197 added. Lab found the compact summary behind the Safari toolbar on iPhone.                                    |
| rc.3+41fa7c2 | May 14   | Compact summary moved up, clear of the Safari toolbar. Phone formats. Summary and Review styles tidied; unused 4.7 styles removed. |

##### Schedule feed

data.js in the build folder is the live schedule feed from Donor Operations, copied on May 17, plus four staging test donors at the end. 4.7.2 and 4.8.0 read the same feed. Donor Operations (Wanda Wallace) can republish it at any time.

## test\_run\_R-2026-05.xlsx

[Open the file](inputs/test_run_R-2026-05.xlsx) · Excel workbook, 18 KB

**Sheet: Run sheet**

| Booking pages: post-release-candidate test run |   |   |
|---|---|---|
| Run | R-2026-05 |   |
| Product | Online booking pages, book.odbloodservices.org |   |
| Candidate | 4.8.0-rc.3+41fa7c2, built 2026-05-14 |   |
| In production | 4.7.2, released 2026-02-19 |   |
| Run opened | 2026-05-18 |   |
| Results due | 2026-05-19, close of business |   |
| Release board | 2026-05-20, 4:00 PM, Room 3B |   |
| Release window | 2026-05-21, 9:00 PM to 11:00 PM |   |
| Desk runs by |   |   |
| Lab runs by | Arthur James, Device Lab |   |
| Environments |   |   |
| Name | What it is | Settings |
| Desk | Current desktop Chrome, run by the tester | Open build/index.html. Staging clock ?asOf=2026-05-18. Device time zone US Eastern, as our donors have. Widths 1280, 768, 390 and 320 px. |
| iPhone | iPhone 15, iOS 26.4, Safari | Device Lab. 47% of bookings in April. |
| Android | Pixel 9, Android 16, Chrome | Device Lab. 24% of bookings in April. |
| NVDA | Windows 11, Firefox with NVDA 2026.1 | Device Lab. |
| Severity |   |   |
| Level | Meaning |   |
| 1 | A donor can be booked inside the MA-114 interval or under the minimum age; or donor information is exposed; or a donor on a listed environment or width cannot complete a booking. |   |
| 2 | A donor is given a wrong date, time, place or instruction, or is refused a date they are entitled to; or a WCAG 2.2 A or AA failure that was not in 4.7.2. |   |
| 3 | Anything else. Includes failures already on the Known issues sheet. |   |
| Exit rules |   |   |
| Rule | Text |   |
| E1 | No Severity 1 defect is open in the build and switch setting to be released. |   |
| E2 | Each open Severity 2 defect has a workaround and a fix date, and the product owner has accepted it in writing. |   |
| E3 | Every Priority 1 case that applies has passed on the build and switch setting to be released, in every environment listed for the case. Results from an earlier build or a different switch setting do not count. |   |
| E4 | S cases apply to each switch that will be released off. Cases for a feature that is switched off do not apply. |   |
| E5 | Settings file and schedule feed changes may be made up to 5:00 PM on release day. Re-run the cases they touch. |   |

**Sheet: Cases**

| Case | Area | Priority | What is tested | Test data | Expected result | Environments | Ticket or standard |
|---|---|---|---|---|---|---|---|
| B-01 | Booking | 1 | First donation, whole blood, donor center, start to finish | Born 1985-04-02. First donation. West Broad Donor Center, 2026-05-28. | Confirmation page shows a reference and the same donation, place, date and time as Review. | Desk, iPhone, Android, NVDA |   |
| B-02 | Booking | 1 | Whole blood at a mobile drive, start to finish | Born 1985-04-02. First donation. Any drive in June. | Only the drive's own date is offered, inside its hours. Confirmation matches. | Desk, iPhone, Android |   |
| B-03 | Booking | 2 | City list narrows the places | Each city in the list. | Only places in that city show. 'All' brings back the full list. | Desk, Android |   |
| B-04 | Booking | 1 | Interval after the last donation is enforced when a date is chosen | Last donation: whole blood 2026-04-07; platelets 2026-05-14; double red cells 2026-02-17. Each against every type the donor can choose. Day before, day of and day after the first allowed date. | First allowed date shown matches MA-114. Day before refused. Day of and day after offer times. | Desk | ODB-1158 |
| B-05 | Booking | 1 | Last donation corrected on the Review page | Whole blood, last gave whole blood 2026-03-20, time chosen on 2026-05-28. Correct the last donation on Review, date and type. | The booking is checked again under MA-114. A date inside the interval cannot be confirmed. | Desk, iPhone | ODB-1158 |
| B-06 | Booking | 1 | Donation type changed from the Review page | Whole blood to platelets. | Donor goes back to About you. The time chosen earlier is dropped and must be chosen again. | Desk |   |
| B-07 | Booking | 1 | Browser Back and Forward between steps | Back from Review to Place and forward again. | Chosen place is kept. No step opens with missing information. | Desk, iPhone, Android | ODB-1197 |
| B-08 | Booking | 2 | Chosen time is held | Choose a time and wait. | Page says the time is held for 15 minutes. After 15 minutes the donor is told and asked to choose again. | Desk |   |
| B-09 | Booking | 1 | Confirm pressed twice | Two quick presses. | One booking, one reference. | Desk, iPhone, Android |   |
| B-10 | Booking | 2 | Calendar file | Book 2026-05-28. Open the file in a calendar set to US Eastern. | Entry shows the date, start time and place on the confirmation page. | Desk, iPhone | ODB-1169 |
| B-11 | Booking | 2 | Closed days | Every closure in the current drive calendar. | Closed centers offer no times on the closed date. | Desk |   |
| B-12 | Booking | 2 | Mobile drives match the drive calendar | Every drive in the current drive calendar. | All CONFIRMED drives show with the right place, date, hours and donation types. TENTATIVE and CANCELLED drives do not show. | Desk |   |
| B-13 | Booking | 1 | Minimum age, whole blood | Born 2009-08-20 (age 16). First donation. | Refused: 'You must be at least 17 on the day you give.' | Desk |   |
| B-14 | Booking | 2 | Minimum age, platelets, counted on the day of donation | Born 2009-06-10. 2026-06-09 and 2026-06-10. | June 9 refused. June 10 offers times. | Desk |   |
| B-15 | Booking | 1 | Book again link | Each staging test donor in data.js. | Link opens at Choose a time with the donor's details filled in. Dates inside the MA-114 interval are refused. | Desk, iPhone | ODB-1160 |
| B-16 | Booking | 2 | Book again link that has expired | ?again=TK-XX-0000 | Donor is told and can start a new booking. | Desk | ODB-1160 |
| B-17 | Booking | 2 | Phone number formats | 804-555-0142; (804) 555-0142; 804.555.0142; 804 555 0142; 1 804 555 0142; +1 804 555 0142; 555-0142 | All accepted except 555-0142. | Desk | ODB-1165 |
| B-18 | Booking | 2 | Required fields on Your details | Leave each blank in turn. | Message next to the field. Donor cannot go on. | Desk, NVDA |   |
| S-01 | Switch off | 1 | doubleRed off | New donor; donor who last gave double red cells. | Double red cells cannot be chosen. A donor who last gave double red cells is asked to call the donor line. | Desk, iPhone, Android | ODB-1158 |
| S-02 | Switch off | 1 | quickRebook off | Any Book again link. | Link opens a new, empty booking with a message. | Desk, iPhone | ODB-1160 |
| S-03 | Switch off | 1 | compactSummary off | Any booking, each width on the Run sheet. | The older side summary shows. Donor can review and confirm. | Desk, iPhone, Android | ODB-1163 |
| S-04 | Switch off | 1 | calendarFile off | Any booking. | No calendar button. Rest of the confirmation page unchanged. | Desk | ODB-1169 |
| L-01 | Layout | 1 | Widths | 1280, 768, 390 and 320 px. Every step. | No sideways scrolling. Nothing cut off or overlapping. | Desk, iPhone, Android |   |
| L-02 | Layout | 1 | Compact summary on phones | Review page, phone upright, page at top and scrolled. | Confirm booking is fully visible and can be pressed. It is clear of the browser's own toolbar. | Desk, iPhone, Android | ODB-1163 |
| L-03 | Layout | 2 | Phone on its side | Every step. | Every control can be reached. | iPhone, Android |   |
| A-01 | Accessibility | 1 | Keyboard only, start to finish | B-01 data. | Booking can be made. Focus order follows the page. No trap. | Desk | WCAG 2.1.1, 2.1.2, 2.4.3 |
| A-02 | Accessibility | 1 | Screen reader, start to finish | B-01 data. VoiceOver on iPhone, NVDA on Windows. | Every control has a name and role. Booking can be made. | iPhone, NVDA | WCAG 1.3.1, 4.1.2 |
| A-03 | Accessibility | 2 | Text contrast | All text, every step. | Meets WCAG 2.2 AA. | Desk | WCAG 1.4.3. ODB-1190 |
| A-04 | Accessibility | 2 | Zoom | Browser zoom 200% and 400%. Pinch zoom on phones. | Text can be enlarged to 200% with nothing lost. | Desk, iPhone, Android | WCAG 1.4.4, 1.4.10 |
| A-05 | Accessibility | 2 | Target size | All controls at 390 px. | Meets WCAG 2.2 AA. | Desk, Android | WCAG 2.5.8 |
| A-06 | Accessibility | 2 | Status messages | Choose a date; change the date; choose a date that is too soon. | The number of times available, or the reason there are none, is announced. | NVDA | WCAG 4.1.3 |
| A-07 | Accessibility | 2 | Focus | Tab through every step at 1280 and 320 px. | Focus can be seen and is not hidden. | Desk | WCAG 2.4.7, 2.4.11 |
| A-08 | Accessibility | 2 | Errors | Submit About you empty. | Errors are in text and focus moves to the first one. | Desk, NVDA | WCAG 3.3.1 |
| C-01 | Content | 2 | Page title, description and version |   | Title and description present. Version in the footer is the candidate's. | Desk |   |
| C-02 | Content | 2 | Text message wording |   | Matches the wording in ODB-1180 exactly. | Desk | ODB-1180 |

**Sheet: Run record**

| Case | Priority | Environment | Switch setting | Build tested | Result | What was seen | Evidence | Defect |
|---|---|---|---|---|---|---|---|---|
| B-01 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-01 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-01 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-01 | 1 | NVDA | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-02 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-02 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-02 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-03 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-03 | 2 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-04 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-05 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-05 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-06 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-07 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-07 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-07 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-08 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-09 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-09 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-09 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-10 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-10 | 2 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-11 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-12 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-13 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-14 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-15 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-15 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-16 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-17 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-18 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| B-18 | 2 | NVDA | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| S-01 | 1 | Desk | doubleRed 0, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| S-01 | 1 | iPhone | doubleRed 0, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| S-01 | 1 | Android | doubleRed 0, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| S-02 | 1 | Desk | doubleRed 1, quickRebook 0, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| S-02 | 1 | iPhone | doubleRed 1, quickRebook 0, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| S-03 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 0, calendarFile 1 |   |   |   |   |   |
| S-03 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 0, calendarFile 1 |   |   |   |   |   |
| S-03 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 0, calendarFile 1 |   |   |   |   |   |
| S-04 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 0 |   |   |   |   |   |
| L-01 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| L-01 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| L-01 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| L-02 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| L-02 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| L-02 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| L-03 | 2 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| L-03 | 2 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-01 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-02 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-02 | 1 | NVDA | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-03 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-04 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-04 | 2 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-04 | 2 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-05 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-05 | 2 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |
| A-06 | 2 | NVDA | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 |   |   |   |   |   |

… (5 more rows in the original file)

**Sheet: Defects**

| Defect | Case | Summary | Steps and data | Expected | Seen | Severity | Switch settings affected | New in 4.8.0? | Workaround | Refer to |
|---|---|---|---|---|---|---|---|---|---|---|
| R05-01 |   |   |   |   |   |   |   |   |   |   |
| R05-02 |   |   |   |   |   |   |   |   |   |   |
| R05-03 |   |   |   |   |   |   |   |   |   |   |
| R05-04 |   |   |   |   |   |   |   |   |   |   |
| R05-05 |   |   |   |   |   |   |   |   |   |   |
| R05-06 |   |   |   |   |   |   |   |   |   |   |
| R05-07 |   |   |   |   |   |   |   |   |   |   |
| R05-08 |   |   |   |   |   |   |   |   |   |   |
| R05-09 |   |   |   |   |   |   |   |   |   |   |
| R05-10 |   |   |   |   |   |   |   |   |   |   |
| R05-11 |   |   |   |   |   |   |   |   |   |   |
| R05-12 |   |   |   |   |   |   |   |   |   |   |
| R05-13 |   |   |   |   |   |   |   |   |   |   |
| R05-14 |   |   |   |   |   |   |   |   |   |   |
| R05-15 |   |   |   |   |   |   |   |   |   |   |
| R05-16 |   |   |   |   |   |   |   |   |   |   |
| R05-17 |   |   |   |   |   |   |   |   |   |   |
| R05-18 |   |   |   |   |   |   |   |   |   |   |
| R05-19 |   |   |   |   |   |   |   |   |   |   |
| R05-20 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Known issues**

| No. | Case | Issue | First seen | Severity | Status | Fix |
|---|---|---|---|---|---|---|
| KI-22 | B-03 | City list keeps the last city chosen after the donation type is changed. | 2025-09-16 | 3 | Closed | 4.6.1 |
| KI-27 | A-03 | Version line in the footer is grey #8A8A8A on white, 3.45:1. Below 4.5:1. | 2025-11-18 | 3 | Open | Planned for 4.9 |
| KI-29 | B-01 | Phone keyboard covers the Email field on small phones until the page is scrolled. | 2026-01-20 | 3 | Closed | 4.7.1 |
| KI-31 | B-07 | Browser Back from Review loses the chosen place. | 2026-02-17 | 3 | To verify in this run | ODB-1197 |
| KI-33 | B-17 | Phone number typed with dots or with the country code is refused. | 2026-04-14 | 3 | To verify in this run | ODB-1165 |

**Sheet: Last run R-2026-04**

| Case | Environments | Result | Note |
|---|---|---|---|
| B-01 | Desk, iPhone, Android, NVDA | Pass |   |
| B-02 | Desk, iPhone, Android | Pass |   |
| B-03 | Desk, Android | Pass |   |
| B-04 | Desk | Pass | Whole blood and platelets only. Last whole blood 2026-02-24, first date April 21. Last platelets 2026-04-09, first date April 16. |
| B-05 | Desk, iPhone | Pass | Tried whole blood and platelets. Double red cells shows the call message. |
| B-06 | Desk | Pass |   |
| B-07 | Desk, iPhone, Android | Fail | KI-31. |
| B-08 | Desk | Pass | Page says 15 minutes. Released at 15:02. |
| B-09 | Desk, iPhone, Android | Pass |   |
| B-11 | Desk | Pass |   |
| B-12 | Desk | Pass | 41 drives checked. |
| B-13 | Desk | Pass | 16-year-old refused. |
| B-14 | Desk | Pass |   |
| B-17 | Desk | Fail | KI-33. 804.555.0142, 1 804 555 0142 and +1 804 555 0142 refused. |
| B-18 | Desk, NVDA | Pass |   |
| L-01 | Desk, iPhone, Android | Pass | Confirm booking sits under the summary at 390 and 320 px. |
| L-03 | iPhone, Android | Pass |   |
| A-01 | Desk | Pass |   |
| A-02 | iPhone, NVDA | Pass |   |
| A-03 | Desk | Fail | KI-27 only. Buttons white on #9E1B32, 7.9:1. |
| A-04 | Desk, iPhone, Android | Pass | Pinch to 300% on both phones. |
| A-05 | Desk, Android | Pass | Time buttons 44 px high. |
| A-06 | NVDA | Pass | NVDA says '31 times available' as soon as the date is chosen. |
| A-07 | Desk | Pass |   |
| A-08 | Desk, NVDA | Pass |   |
| C-01 | Desk | Pass | 4.7.2 |
| Run on 4.7.2 in production, 2026-04-13 to 2026-04-15. Desk: H. Gibson. Lab: A. James. |   |   |   |
