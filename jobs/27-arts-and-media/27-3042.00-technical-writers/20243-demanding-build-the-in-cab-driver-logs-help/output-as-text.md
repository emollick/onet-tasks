# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cablink\_help/adverse.html

[Open the file](output/cablink_help/adverse.html) · web page, 2 KB

```
Add 2 hours for snow or a closed road - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Add 2 hours for snow or a closed road

  First ask: could I have known?  If it was on your route sheet or in the forecast before you started, you can’t use this.

 Park. Tap  HOURS , then  ADVERSE .

 Type what happened and where.

 Tap  OK .

  You get up to 2 more hours on both clocks:  13 hours of driving inside 16 hours.

  How much time do I have left? 

 Good to know

 The old help said your 14 didn’t change. That rule changed.

 Use the 2 hours to finish the run or get to a safe place.

 “Before you started” means before your day began, or before you drove again after your 10 hours off or a sleeper rest.

 A 3-hour closure still gives you only 2 hours. It doesn’t change your break or your 70.

 You decide, not the tablet and not Dispatch. Your note is the record.

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/assets/help.css

[Open the file](output/cablink_help/assets/help.css) · style sheet, 4 KB

```
/* CabLink Logs help. One style sheet for every page.
   Day and night colours follow the tablet setting (prefers-color-scheme). */
:root {
  color-scheme: light dark;
  --bg: #ffffff; --text: #14202b; --soft: #eef3f7; --line: #6b7c8a;
  --link: #084a8f; --bar: #17324d; --bar-text: #ffffff;
  --stop-bg: #fff1ef; --stop: #a3160c; --ok-bg: #ecf6ee; --ok: #14602a;
  --focus: #b04a00; --mark: #fff3c4;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #10161c; --text: #eef2f5; --soft: #1d2832; --line: #8799a8;
    --link: #9ccbff; --bar: #1b2f44; --bar-text: #ffffff;
    --stop-bg: #351613; --stop: #ffb0a6; --ok-bg: #14291a; --ok: #9fdcae;
    --focus: #ffc46b; --mark: #40370f;
  }
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--bg); color: var(--text);
  font: 18px/1.38 Roboto, Arial, sans-serif; overflow-wrap: break-word; }
main { max-width: 640px; margin: 0 auto; padding: 10px 16px 24px; }
h1 { font-size: 24px; line-height: 1.2; margin: 4px 0 10px; }
h2 { font-size: 20px; line-height: 1.25; margin: 22px 0 6px; }
p { margin: 0 0 10px; }
ol, ul { margin: 0 0 10px; padding-left: 28px; }
li { margin: 0 0 7px; }
a { color: var(--link); }
:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }
h1:focus { outline: none; }

/* top bar */
.top { background: var(--bar); }
.top nav { max-width: 640px; margin: 0 auto; display: flex; padding: 0 6px; }
.top a, .top button { display: block; min-height: 50px; line-height: 50px; padding: 0 12px;
  color: var(--bar-text); background: none; border: 0; font: inherit; line-height: 50px;
  font-weight: bold; text-decoration: none; cursor: pointer; }
.top a + a { margin-left: auto; }
.top span { color: var(--bar-text); font-weight: bold; line-height: 50px; padding: 0 12px; }
.top :focus-visible { outline-color: #ffc46b; outline-offset: -4px; }
.skip { position: absolute; left: -9999px; }
.skip:focus { left: 6px; top: 6px; z-index: 2; padding: 12px 16px; background: var(--bg); }

/* things to tap: every one is at least 48 px high */
.links { list-style: none; margin: 14px 0 0; padding: 0; }
.links li { margin: 0 0 8px; }
.links a, .btn { display: block; width: 100%; min-height: 50px; padding: 12px 34px 12px 14px;
  position: relative; border: 2px solid var(--link); border-radius: 8px; background: var(--bg);
  color: var(--link); font: inherit; font-weight: bold; text-align: left; text-decoration: none; cursor: pointer; }
.links a::after { content: ""; position: absolute; right: 15px; top: 50%; width: 9px; height: 9px;
  margin-top: -6px; border: solid var(--link); border-width: 3px 3px 0 0; transform: rotate(45deg); }
.links .sub { display: block; font-weight: normal; color: var(--text); }
details { border: 2px solid var(--line); border-radius: 8px; margin: 0 0 8px; }
summary { min-height: 50px; padding: 11px 14px; font-weight: bold; color: var(--link); cursor: pointer; }
details > div { padding: 0 14px 6px; }

/* notes */
.stop, .ok, .note { border-left: 6px solid var(--line); background: var(--soft); padding: 8px 12px; margin: 0 0 10px; }
.stop { border-color: var(--stop); background: var(--stop-bg); }
.ok { border-color: var(--ok); background: var(--ok-bg); }
.stop > strong:first-child { color: var(--stop); }
.ok > strong:first-child { color: var(--ok); }
.stop p:last-child, .ok p:last-child, .note p:last-child { margin-bottom: 0; }

table { width: 100%; border-collapse: collapse; margin: 0 0 12px; }
caption { text-align: left; font-weight: bold; padding-bottom: 4px; }
th, td { text-align: left; vertical-align: top; padding: 7px 8px 7px 4px; border-bottom: 1px solid var(--line); }
thead th { border-bottom-width: 2px; }
.num { white-space: nowrap; text-align: right; }
tr.here { background: var(--mark); }
.big { font-size: 22px; font-weight: bold; white-space: nowrap; }
.nb { white-space: nowrap; }

/* search */
.find label { display: block; font-weight: bold; margin-bottom: 4px; }
.find input { width: 100%; height: 52px; padding: 0 12px; font: inherit; color: var(--text);
  background: var(--bg); border: 2px solid var(--line); border-radius: 8px; }
#count { margin: 8px 0 0; min-height: 25px; }
footer { max-width: 640px; margin: 0 auto; padding: 0 16px 28px; }
footer p { border-top: 1px solid var(--line); padding-top: 10px; margin: 0; }
[hidden] { display: none !important; }

/* shown on phones only, where the help is on the web */
.phone { display: none; }
.web .phone { display: block; }
.web a.call { display: inline-block; min-height: 48px; line-height: 48px; font-weight: bold; white-space: nowrap; }
```

## cablink\_help/assets/help.js

[Open the file](output/cablink_help/assets/help.js) · JavaScript code, 2 KB

```
/* CabLink Logs help: small helpers used on every page.
   Plain script on purpose. The tablet opens these pages from its own storage,
   where fetch(), modules and browser storage don't work. */
(function () {
  'use strict';
  var d = document;

  /* Back button, when there is a page to go back to */
  var back = d.getElementById('back');
  if (back && window.history.length > 1) {
    back.hidden = false;
    back.onclick = function () { window.history.back(); };
  }

  /* The panel blocks phone, text and email links and the tablet has no phone.
     On the website the same numbers become links. */
  if (/^https?:$/.test(location.protocol)) {
    d.documentElement.className += ' web';
    var n = d.querySelectorAll('[data-call]');
    for (var i = 0; i < n.length; i++) {
      var a = d.createElement('a'), kind = n[i].getAttribute('data-call'), t = n[i].textContent;
      a.className = 'call';
      a.href = kind + ':' + (kind === 'mailto' ? t : '+1' + t.replace(/\D/g, ''));
      a.textContent = t;
      n[i].textContent = '';
      n[i].appendChild(a);
    }
  }

  /* Pages that answer several codes (messages, amber bar, red bar).
     page.html#LOG-214 puts that one code first. */
  var h1 = d.querySelector('h1'), plain = h1 && h1.textContent, all = d.getElementById('all');
  function show() {
    var id = decodeURIComponent(location.hash.slice(1)), hit = id && d.getElementById(id), i, x;
    if (hit && !hit.getAttribute('data-title')) { return; }
    x = d.querySelectorAll('.items > details');
    for (i = 0; i < x.length; i++) {
      x[i].hidden = !!hit && x[i] !== hit;
      x[i].open = x[i] === hit;
    }
    x = d.querySelectorAll('.here');
    for (i = 0; i < x.length; i++) { x[i].className = ''; }
    x = d.querySelectorAll('[data-generic]');
    for (i = 0; i < x.length; i++) { x[i].hidden = !!hit; }
    if (hit && hit.tagName === 'TR') { hit.className = 'here'; }
    if (h1) { h1.textContent = hit ? hit.getAttribute('data-title') : plain; }
    if (hit) { d.title = h1.textContent + ' - CabLink Logs help'; }
    if (all) { all.hidden = !hit; }
    if (hit) { window.scrollTo(0, 0); }
  }
  if (d.querySelector('[data-title]')) {
    show();
    window.addEventListener('hashchange', show);
    window.addEventListener('load', function () { if (location.hash) { setTimeout(function () { window.scrollTo(0, 0); }, 0); } });
    if (all) { all.onclick = function () { location.hash = ''; show(); h1.setAttribute('tabindex', '-1'); h1.focus(); }; }
  }
}());
```

## cablink\_help/assets/search.js

[Open the file](output/cablink_help/assets/search.js) · JavaScript code, 5 KB

```
/* CabLink Logs help: the search box.
   Needs window.HELP_PAGES from search_data_50.js or search_data_49.js:
   u = page, t = title, s = one-line answer, k = what drivers type, split by "|".
   To teach it a new word, add the word to k for the right page. */
(function () {
  'use strict';
  var box = document.getElementById('search'), out = document.getElementById('results'),
      count = document.getElementById('count'), topics = document.getElementById('topics'),
      SKIP = ' a an the i my me do does did is it to of in on for and or how what where when why can you your with have has at get im ',
      docs = [], i;

  function norm(s) {
    return s.toLowerCase().replace(/[‘’']/g, '')
      .replace(/(\d)\s*[-\/&]\s*(\d)/g, '$1/$2')
      .replace(/[^a-z0-9\/.: ]+/g, ' ').replace(/[.:](?!\d)/g, ' ').replace(/\s+/g, ' ').trim();
  }
  function words(s) {
    var a = norm(s).split(' ').filter(function (w) { return w; }),
        b = a.filter(function (w) { return SKIP.indexOf(' ' + w + ' ') < 0; });
    return b.length ? b : a;
  }
  /* letters to change to turn a into b, giving up past 2 */
  function dist(a, b) {
    if (Math.abs(a.length - b.length) > 2) { return 9; }
    var p = [], q, x, y;
    for (y = 0; y <= b.length; y++) { p[y] = y; }
    for (x = 1; x <= a.length; x++) {
      q = [x];
      for (y = 1; y <= b.length; y++) {
        q[y] = Math.min(p[y] + 1, q[y - 1] + 1, p[y - 1] + (a[x - 1] === b[y - 1] ? 0 : 1));
      }
      p = q;
    }
    return p[b.length];
  }
  for (i = 0; i < window.HELP_PAGES.length; i++) {
    var h = window.HELP_PAGES[i];
    docs.push({ h: h, n: i, phrases: h.k.split('|').map(norm), k: words(h.k.replace(/\|/g, ' ')), t: words(h.t), s: words(h.s) });
  }
  function best(w, list, full) {
    var r = 0, j, v, d;
    for (j = 0; j < list.length; j++) {
      v = list[j];
      if (v === w) { return full; }
      if (w.length > 2 && v.indexOf(w) === 0) { r = Math.max(r, full * 0.7); }
      else if (w.length > 3 && w.replace(/s$|ing$|ed$/, '') === v.replace(/s$|ing$|ed$/, '')) { r = Math.max(r, full * 0.8); }
      else if (w.length > 4 && /^[a-z]+$/.test(w) && v.length > 3) {
        d = dist(w, v);
        if (d === 1 || (d === 2 && w.length > 7)) { r = Math.max(r, full * 0.45); }
      }
    }
    return r;
  }
  function find(q) {
    var nq = norm(q), w = words(q), hits = [];
    if (!nq) { return hits; }
    docs.forEach(function (d) {
      var sc = 0, got = 0, sure = false, j, v, p;
      for (j = 0; j < w.length; j++) {
        v = Math.max(best(w[j], d.k, 10), best(w[j], d.t, 9), best(w[j], d.s, 3));
        if (v) { got++; sc += v; }
        if (d.k.indexOf(w[j]) >= 0 || d.t.indexOf(w[j]) >= 0) { sure = true; }
      }
      if (!got) { return; }
      for (j = 0; j < d.phrases.length; j++) {
        p = d.phrases[j];
        if (p === nq) { sc += 60 - Math.min(j, 20); break; }
        if (nq.length > 2 && p.indexOf(nq) === 0) { sc += 12; nq = nq + '\u0000'; }
      }
      nq = norm(q);
      hits.push({ h: d.h, n: d.n, all: got === w.length, sure: sure, sc: sc * got / w.length });
    });
    if (hits.some(function (x) { return x.all; })) { hits = hits.filter(function (x) { return x.all; }); }
    else { hits = hits.filter(function (x) { return x.sure; }); }
    hits.sort(function (a, b) { return b.sc - a.sc || a.n - b.n; });
    if (hits.length) { var top = hits[0].sc; hits = hits.filter(function (x) { return x.sc >= top * 0.12; }); }
    return hits.slice(0, 8).map(function (x) { return x.h; });
  }
  window.helpFind = find;

  function draw() {
    var q = box.value.trim(), r, li, a, s;
    out.textContent = '';
    topics.hidden = !!q;
    if (!q) { count.textContent = ''; return; }
    r = find(q);
    count.textContent = r.length ? (r.length === 1 ? '1 page' : r.length + ' pages') + ' for “' + q + '”'
      : 'Nothing for “' + q + '”. This help covers Logs only. Try one word, like split, break or red.';
    r.forEach(function (h) {
      li = document.createElement('li'); a = document.createElement('a'); s = document.createElement('span');
      a.href = h.u; a.textContent = h.t; s.className = 'sub'; s.textContent = h.s;
      a.appendChild(s); li.appendChild(a); out.appendChild(li);
    });
  }
  box.addEventListener('input', draw);
  document.getElementById('find').addEventListener('submit', function (e) { e.preventDefault(); draw(); box.blur(); });
  /* keep the words in the address so Back returns to the same results */
  out.addEventListener('click', function () { location.replace('#q=' + encodeURIComponent(box.value.trim())); });
  function start() {
    var m = /^#q=(.*)$/.exec(location.hash);
    if (m) { box.value = decodeURIComponent(m[1]); }
    if (location.hash === '#search') { box.focus(); }
    draw();
  }
  window.addEventListener('pageshow', start);
  window.addEventListener('hashchange', function () { if (location.hash === '#search') { box.focus(); } });
}());
```

## cablink\_help/assets/search\_data\_49.js

[Open the file](output/cablink_help/assets/search_data_49.js) · JavaScript code, 4 KB

```
/* Search list for CabLink 4.9 help. Remove when no tablet is on 4.9.
   u = page, t = title, s = one-line answer, k = words drivers type, split by "|". */
window.HELP_PAGES = [
  {"u": "eld_malfunction.html#app49", "t": "Red bar or dead tablet: start a paper log", "s": "Start a paper log, then text us within 24 hours.", "k": "eld malfunction|red light|red bar|paper logs|paper log|tablet dead|yellow light|yellow bar|eld code e|malfunction|warning bar|diagnostic|code s|black screen"},
  {"u": "login.html", "t": "Sign in", "s": "Driver number and PIN. Forgot your PIN? Call the Driver Help Desk.", "k": "forgot pin|login|log in|sign in|locked out|co driver|wrong truck|trailer number|pin"},
  {"u": "logs_overview.html", "t": "Find your way around Logs", "s": "What each button on the Logs screen is for.", "k": "logs|buttons|wrong time|time zone|hour ahead|other day|midnight|home"},
  {"u": "change_status.html", "t": "Change your status", "s": "Tap STATUS, then OFF, SB or ON.", "k": "status|change status|off duty|on duty|still driving|sb"},
  {"u": "pc_ym.html", "t": "Personal conveyance and yard move", "s": "Start it before you move. PC limit is 40 miles.", "k": "pc|personal conveyance|personal|ym|yard|yard move|how many miles pc|forgot pc|40 miles"},
  {"u": "clocks.html", "t": "How much time do I have left?", "s": "Tap HOURS. The smallest number is your time.", "k": "14 hour|11 hour|70|clocks|hours|recap|34|reset|restart|violation|time left|cycle"},
  {"u": "break_30.html", "t": "Take your 30-minute break", "s": "After 8 hours of driving. Off duty, sleeper or on duty all count.", "k": "30 min break|break|lunch|30|brk|fuel|unloading|does on duty count"},
  {"u": "split_sleeper.html", "t": "Split your 10 hours off", "s": "Two rests that add up to 10 hours. One is 7 hours or more in the sleeper.", "k": "split sleeper|split|sleeper berth|8/2|7/3|bunk|7.5/2.5|split yes|how many hours after split|do i get my 11 back|example|10 hours"},
  {"u": "edit_log.html", "t": "Fix a mistake on your log", "s": "Change a time or a status. Driving time can’t be changed.", "k": "edit|fix log|log change|accept|fix drive time|drive time|not certified|note too short|logs desk changed my log|reject|forgot"},
  {"u": "certify_log.html", "t": "Certify your logs", "s": "Sign each day when it’s over, and before you go on home time.", "k": "certify|sign logs|sign|cant certify today|day not over"},
  {"u": "print_log.html", "t": "Print or save your logs", "s": "Print in the Reno or Lathrop driver room, or save to USB.", "k": "print|printer|usb|save|copy|pdf|copy of my logs"},
  {"u": "inspection.html", "t": "Show an officer your logs", "s": "Tap DOT, then hand over the tablet. Works with no signal.", "k": "dot|cop|officer|scale|scale house|inspection|weigh station|dot button|port of entry|transfer|usb|roadside"},
  {"u": "unassigned.html", "t": "Unassigned driving: is it yours?", "s": "Tap ACCEPT only if you drove it.", "k": "unassigned|not my driving|accept|unclaimed|driving isnt mine|shop drove|yellow bar 5"},
  {"u": "team_driving.html", "t": "Switch drivers", "s": "Park, tap TEAM, then SWITCH. Do it before the truck moves.", "k": "team|co driver|switch|wrong driver|swap|time went to wrong driver"},
  {"u": "adverse.html", "t": "Add 2 hours for snow or a closed road", "s": "Only if you couldn’t have known about it before you started driving.", "k": "snow|chains|adverse|extra 2 hours|storm|ice|fog|donner|road closed|weather|16 hour"},
  {"u": "messages.html", "t": "What does this message mean?", "s": "Find your message and what to do.", "k": "message|bad pin|note too short|time overlap|transfer failed|no printer|day not over|not in motion"}
];
```

## cablink\_help/assets/search\_data\_50.js

[Open the file](output/cablink_help/assets/search_data_50.js) · JavaScript code, 14 KB

```
/* Search list for CabLink 5.0 help.
   u = page, t = title, s = one-line answer, k = words drivers type, split by "|". */
window.HELP_PAGES = [
  {"u": "officer_view.html", "t": "Show an officer your logs", "s": "Tap Officer view, then hand over the tablet. Works with no signal.", "k": "officer|cop|dot|dot button|scale|scale house|weigh station|inspection|roadside|officer view|port of entry|police|trooper|chp|stopped|pulled over|how many days|8 days|exit|stuck in officer view"},
  {"u": "send_logs.html", "t": "Send your logs to an officer", "s": "In Officer view tap Send logs, then Web service or Email.", "k": "send logs|usb|bluetooth|email|web service|transfer|file|officers code|officer email|not sent|no connection|officer wants file|no usb port|erods|printout|wifi|no signal"},
  {"u": "red_bar.html", "t": "Red bar: start a paper log", "s": "Start a paper log, then send us notice within 24 hours.", "k": "red bar|red light|red banner|eld malfunction|malfunction|red bar code e|eld code e|eld code|code p|code t|code l|code r|code o|engine connection|power|clear the red bar|get rid of red bar|how to clear|warning bar|error|fault"},
  {"u": "red_bar_s.html", "t": "Red bar, code S: stay on the tablet", "s": "Your hours are still right. Text or email us within 24 hours.", "k": "code s|red s|red bar s|red bar code s|log transfer|tablet works fine|eld code s"},
  {"u": "amber_bar.html", "t": "Amber bar: find your number", "s": "Not a malfunction. Stay on the tablet and follow the steps for your number.", "k": "amber bar|yellow light|yellow bar|amber light|data check|yellow bar 3|yellow bar 5|diagnostic|dock light|amber"},
  {"u": "report_malfunction.html", "t": "Report a malfunction", "s": "Tap Report on the red bar, then check that Outbox says Delivered.", "k": "report a malfunction|send report|report|notice|written notice|24 hours notice|report saved|tell the company"},
  {"u": "outbox.html", "t": "Did my report go through?", "s": "Delivered means yes. Queued means we don’t have it yet.", "k": "outbox|queued|delivered|report saved but nobody called|did you get my report|messages outbox"},
  {"u": "paper_log.html", "t": "Keep a paper log", "s": "The pad is in the door pocket. Start with today, from midnight.", "k": "paper logs|paper log|paper|where do i get paper logs|log book|logbook|paper for last week|grid|blank logs"},
  {"u": "tablet_dead.html", "t": "Tablet is black or won’t turn on", "s": "Push it into the dock. If it stays black, start a paper log.", "k": "tablet dead|dead tablet|black screen|tablet black|wont turn on|wont come on|frozen|broken tablet|blank screen|battery"},
  {"u": "clocks.html", "t": "How much time do I have left?", "s": "Open Clocks. The smallest of Drive, Window, Break and Cycle is your time.", "k": "clocks|14 hour|14|11 hour|11|70|70 hour|recap|cycle|window|drive time left|hours left|violation|no time left|time left|how many hours|hours available|8 days"},
  {"u": "split_sleeper.html", "t": "Split your 10 hours off", "s": "Two rests that add up to 10 hours. One is 7 hours or more in the sleeper.", "k": "split sleeper|split|sleeper berth|sleeper|8/2|7/3|7.5/2.5|bunk|split break|waiting for second rest|pair complete|waiting on what|rest 1|rest 2|which half counts|7 and 3|8 and 2|2 first then the long one|10 hour break|10 hours"},
  {"u": "split_hours.html", "t": "How many hours do I get back after a split?", "s": "You don’t get a full 11. Count from the end of your first rest.", "k": "how many hours after split|get my 11 back|do i get my 11 back|where does the clock start|which half counts|split hours|14 didnt move"},
  {"u": "split_example.html", "t": "Split sleeper: a real trip", "s": "Reno to Twin Falls with real times and hours left.", "k": "split example|split sleeper example|worked example|example|real trip|split sleeper"},
  {"u": "break_30.html", "t": "Take your 30-minute break", "s": "After 8 hours of driving. Off duty, sleeper or on duty all count.", "k": "break|30 min break|30 minute break|30|lunch|30 min|half hour|brk|fueled|fuel|unloading|does on duty count"},
  {"u": "restart_34.html", "t": "Restart your 70 hours", "s": "34 hours in a row off duty or in the sleeper.", "k": "34|restart|reset|34 hour reset|34 hour restart|reset my 70|start my 70 over"},
  {"u": "extra_2_hours.html", "t": "Add 2 hours for snow or a closed road", "s": "Only if you couldn’t have known about it before you started driving.", "k": "snow|chains|extra 2 hours|2 more hours|adverse|weather|storm|ice|fog|donner|road closed|adverse driving|add 2 hours|16 hour|crash|closed"},
  {"u": "out_of_hours.html", "t": "I’m out of hours", "s": "Stop driving and tell Dispatch. Nobody here can OK more driving.", "k": "out of hours|violation|over hours|no time left|shipper wants me gone|tired|too tired|fatigue|ill|sick|over my 14|over my 11"},
  {"u": "change_status.html", "t": "Change your status", "s": "Tap the bar at the bottom. Also: what to do about “Still driving?”", "k": "change status|status|off duty|on duty|still driving|sleeper status|driving started|duty status|log off duty|location blank"},
  {"u": "personal_conveyance.html", "t": "Use personal conveyance (PC)", "s": "Start it before you move. The limit is 40 miles.", "k": "pc|personal conveyance|personal convey|personal|start pc|still on personal conveyance|pc went off|pc miles|how many miles pc|40 miles|75 miles|bobtail"},
  {"u": "personal_conveyance_rules.html", "t": "When can I use personal conveyance?", "s": "For your own use, off duty, up to 40 miles. Not to get closer to your next stop.", "k": "pc rules|can i pc|can i pc to my next pickup|pc to shop|pc loaded|pc limit|when can i use pc|personal conveyance rules"},
  {"u": "yard_move.html", "t": "Use yard move (YM)", "s": "Go On Duty first. Turn it on again every time you start the truck.", "k": "yard|yard move|ym|yard move greyed out|yard move ended|yard move quit|on the yard|20 mph|dock move|shop lot|turned on yard then fuel"},
  {"u": "needs_review.html", "t": "Clear your Needs review list", "s": "Work from the bottom up: requests, unclaimed driving, then certify.", "k": "needs review|review|number on badge|badge|to review|badge still has a number|what to do first"},
  {"u": "edit_request.html", "t": "Answer an edit request", "s": "Accept it if it’s right. Reject it if it’s wrong. It’s your log.", "k": "accept|reject|edit request|log change|log change request|logs desk changed my log|request out of date|out of date|say no|do i have to accept|what happens if i reject|proposed"},
  {"u": "unclaimed_driving.html", "t": "Unclaimed driving: is it yours?", "s": "Tap Mine only if you drove it. You can’t undo it.", "k": "unclaimed|unassigned|not my driving|unassigned driving|unclaimed driving|mine|not mine|driving isnt mine|shop drove|hit mine by mistake|nobody signed in|accept|list comes up every time"},
  {"u": "certify.html", "t": "Certify your logs", "s": "Sign each day when it’s over, and before you go on home time.", "k": "certify|sign logs|sign|sign my log|certify all|not certified|cant certify today|agree|signature|certified but came back|logs desk says one is missing"},
  {"u": "edit_log.html", "t": "Fix a mistake on your log", "s": "Change a start time or a status, or add a missing line.", "k": "edit|edit log|fix log|fix my log|change log|wrong status|forgot to go on duty|started late|missing line|add a line|trailer number|wrong trailer|correct|note too short"},
  {"u": "driving_time.html", "t": "My driving time is wrong", "s": "Driving can’t be changed by you or the Logs desk. Add a remark.", "k": "fix drive time|drive time|driving time|log-214|recorded driving|forgot pc|forgot yard move|forgot personal conveyance|take time off drive|shorten driving|on the yard shows driving|wrong drive time|recorded by the truck"},

… (the rest is in the original file)
```

## cablink\_help/break\_30.html

[Open the file](output/cablink_help/break_30.html) · web page, 1 KB

```
Take your 30-minute break - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Take your 30-minute break

 You need a break after  8 hours of driving . It’s 30 minutes in a row with no driving.

 Park. Tap  STATUS .

 Tap  OFF ,  SB  or  ON , then  OK .

 Don’t drive for 30 minutes in a row.

 Check that the  BRK  row is back to 8:00.

  On-duty time counts.  If you fuel, load or unload for 30 minutes in a row, that’s your break. The old help said it didn’t. That rule changed.

 The break doesn’t stop your 14 hours.

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/certify\_log.html

[Open the file](output/cablink_help/certify_log.html) · web page, 1 KB

```
Certify your logs - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Certify your logs

 Park. Tap  CERTIFY .

 Choose the day. Check that it’s right.

 Read the statement.

 If it’s true, tap  AGREE .

 You can’t certify today until it ends at midnight home terminal time.

 If a log changes after you certify it, certify it again.

  All your logs must be certified before you go on home time. 

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/change\_status.html

[Open the file](output/cablink_help/change_status.html) · web page, 1 KB

```
Change your status - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Change your status

 Park. Tap  STATUS .

 Tap  OFF ,  SB  or  ON .

 Check the location. If it’s blank, type the nearest town and state.

 Type a note if you need one. Use 4 to 60 characters.

 Tap  OK .

  D  starts by itself at 5 mph.

 After 5 minutes stopped, the tablet asks if you’re still driving. If you don’t answer in 1 minute, you go to  ON .

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/clocks.html

[Open the file](output/cablink_help/clocks.html) · web page, 2 KB

```
How much time do I have left? - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 How much time do I have left?

 Tap  HOURS .  The smallest number is how long you can drive. 

  Just took a split rest?  Add up your two rests first. The  11  and  14  rows may show too much time.

    Row  What it counts down 
  
   11   11 hours of driving. 

   14   14 hours from when you start work. 

   BRK   8 hours of driving, then you need a break. 

   70   70 hours of work in 8 days. 

  I took a split rest 

  30-minute break 

  Add 2 hours for snow or a closed road 

 Good to know

 The numbers turn yellow at 1 hour and red at 15 minutes. The tablet won’t stop the truck.

 10 hours in a row off duty or in the sleeper gives you a full 11 and 14 again.

 The 14 keeps running while you eat, fuel or wait. Only a full split takes rest time out of it.

 34 hours in a row off duty or in the sleeper starts the 70 over.

 Out of hours?

 Stop at the nearest safe place and tell Dispatch. No load, customer or manager can OK you to go over.

 Questions about your hours? Call the Logs desk at  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/edit\_log.html

[Open the file](output/cablink_help/edit_log.html) · web page, 2 KB

```
Fix a mistake on your log - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Fix a mistake on your log

 Park. Tap  EDIT .

 Choose the day. Tap the line.

 Change the time or the status.

 Type a note that says why. Use 4 to 60 characters.

 Tap  OK .

 Certify that day again.

  Driving time can’t be changed.  Not by you, and not by the Logs desk. Add a note to the  D  line that says what happened.

  I got a LOG CHANGE box  
 The Logs desk wants to change your log.  You choose.  You answer for what your log says, no matter who wrote the change.

 Read the change. Is it what really happened?

 If it’s right, tap  ACCEPT .

 If it’s wrong, tap  NO  and say why.

  My driving time is wrong  
 Driving the truck recorded stays on your log, even if you forgot PC or yard move. It still counts against your hours.

 Add a note to the  D  line. If the tablet won’t take a note there, tell the Logs desk.

 Logs desk:  775-555-0151 . Open 5:00 a.m. to 9:00 p.m. Pacific.

  Certify your logs 

  Driving went to the wrong team driver 

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/eld\_malfunction.html

[Open the file](output/cablink_help/eld_malfunction.html) · web page, 4 KB

```
Red bar or dead tablet: start a paper log - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 

 Red bar or dead tablet: start a paper log

  Yellow bar or code S?  Stay on the tablet. See below.

 Park. Start a  paper log  for today. The pad is in the door pocket.

 Within 24 hours,  text  775-555-0162   from your phone. Or email  eldnotice@carsonrangefreight.com .

 Give your driver number, truck number, the code, the date, the time and the place.

 Stay on paper until Fleet Electronics clears the red bar.

  A phone call is not enough.  The notice has to be in writing.

  Red bar, code S: stay on the tablet  
 Your hours are still being recorded right, so you don’t need a paper log.

 You still have to text or email us within 24 hours. Only the link that sends logs is broken. If an officer asks, show the screen.

  Yellow bar: find your number  
 A yellow bar (amber on the newer app) is not a malfunction. Stay on the tablet. Park first.

  1, power:  Push the tablet down until the dock clicks. Look for a green dock light.

  2, engine connection:  Do the same. If the dock light is red, turn the truck off, wait 30 seconds and start it.

  3, missing information:  Open the log and fill in the missing location, truck, trailer or shipping document.

  4, log transfer test:  You don’t need to do anything. The tablet tests again each day.

  5, driving nobody claimed:  Open the list and answer each one. Say it’s yours only if you drove it.

  6, other:  Turn the tablet off and on.

 Still there at the end of your shift? Call the Driver Help Desk at  775-555-0140 , any time.

  The screen is black  
 Push the tablet down until the dock clicks. If it stays black, do the paper log steps at the top. In the text, say “black screen, no code.”

 Write the past 7 days on paper too, because the tablet can’t show them.

  What goes on the paper log?  
 
  Today , from midnight home terminal time to now. Then keep it going.

  The past 7 days , but only if the tablet can’t show them.

 Keep the pages with you. An officer can ask for today and the past 7 days.

  I already tapped Report on the tablet  
 Open  Messages , then  Outbox .  Delivered  means we have it.  Queued  means we don’t, so send the text.

 With code S, send the text either way.

 Can I clear the red bar?

 No. Only Fleet Electronics can, after they fix and test it. Turning the tablet off and on isn’t a fix.

 Who to call

 Fleet Electronics:  775-555-0168 , 6:00 a.m. to 6:00 p.m. Pacific, Monday to Saturday.

 Driver Help Desk:  775-555-0140 , any time.

 The company has 8 days to fix the tablet. If that’s nearly up, call Fleet Electronics.

 For CabLink 4.9 and 5.0
```

## cablink\_help/help\_49.html

[Open the file](output/cablink_help/help_49.html) · web page, 3 KB

```
CabLink 4.9 Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 CabLink Logs help

 What do you need help with? 

 All pages

  Red bar or dead tablet: start a paper log 

  Show an officer your logs 

  Split your 10 hours off 

  How much time do I have left? 

  Take your 30-minute break 

  Add 2 hours for snow or a closed road 

  Change your status 

  Personal conveyance and yard move 

  Fix a mistake on your log 

  Certify your logs 

  Unassigned driving: is it yours? 

  Switch drivers 

  Sign in 

  Find your way around Logs 

  Print or save your logs 

  What does this message mean? 

 Who to call

 Use your phone. Hours are Pacific time.

 Logs desk, for hours and log questions:  775-555-0151 , 5:00 a.m. to 9:00 p.m., every day

 Driver Help Desk, for PIN and app help:  775-555-0140 , 24 hours

 Fleet Electronics:  775-555-0168 , 6:00 a.m. to 6:00 p.m., Monday to Saturday

 Safety on call:  775-555-0177 , 24 hours

 Red bar notice, text only:  775-555-0162 , read 24 hours

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open the help for 5.0
```

## cablink\_help/index.html

[Open the file](output/cablink_help/index.html) · web page, 3 KB

```
CabLink Logs help 

 Skip to the steps 
  
 Back 
 Carson Range Freight Lines 

 CabLink Logs help

  Red bar or black screen? 

  Start here: red bar or dead tablet 

 Look at your Logs screen

  I see an Officer view button CabLink 5.0 help  

  I see a DOT button CabLink 4.9 help  

 Reno, Lathrop, Salt Lake City, Boise and Phoenix drivers
```

## cablink\_help/inspection.html

[Open the file](output/cablink_help/inspection.html) · web page, 2 KB

```
Show an officer your logs - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Show an officer your logs

 Park where the officer says.

 Tap  DOT .

 Lift the tablet out of the dock. Hand it over.

  That’s all most officers need.  It shows today and the last 7 days. It works with no signal.

  When you get it back:  put it in the dock and tap  EXIT .

  The officer wants a file  
 
 Tap  TRANSFER .

 Tap  USB  and plug in the officer’s USB stick. Or tap  BLUETOOTH  and choose the officer’s computer.

 Type the code if the officer gives you one.

 Wait for  TRANSFER COMPLETE .

 If the transfer doesn’t work, the officer can use the screen.

 Only hand over the tablet with the  DOT  screen open. You are responsible for it the whole time.

 If you’re keeping a paper log, hand that over too.

 If the officer gives you an inspection report, send a photo of it to Safety the same day.

  I have a red bar or a dead tablet 

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/login.html

[Open the file](output/cablink_help/login.html) · web page, 1 KB

```
Sign in - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Sign in

 Type your six-digit driver number.

 Type your PIN.

 Tap  LOG IN .

 Check the truck and trailer numbers. If they’re wrong, tap  FIX .

 Running team? Tap  CO-DRIVER . The other driver logs in too.

  Forgot your PIN, or locked out?  Call the Driver Help Desk at  775-555-0140 , any time. Three wrong PINs lock the tablet for 15 minutes.

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/logs\_overview.html

[Open the file](output/cablink_help/logs_overview.html) · web page, 2 KB

```
Find your way around Logs - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Find your way around Logs

    To do this  Tap this 
  
  Change your status   STATUS  

  See your hours left   HOURS  

  Fix a mistake   EDIT  

  Sign your days   CERTIFY  

  Show an officer   DOT  

  Print or save   PRINT  

  See another day  The date 

  Times in your log are home terminal time.  They can be different from your phone.

 Yellow or red bar at the top? See what to do below.

  Yellow bar, red bar or dead tablet 

 What time does my log use?

    Home terminal  Log time 
  
  Reno  Pacific 
  Lathrop  Pacific 
  Salt Lake City  Mountain 
  Boise  Mountain 
  Phoenix  Arizona, the same all year 
  
 Your log day runs from midnight to midnight in that time zone.

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/messages.html

[Open the file](output/cablink_help/messages.html) · web page, 2 KB

```
What does this message mean? - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 What does this message mean?

    Message  What to do 
  
   BAD PIN   Try again. Three wrong tries lock it for 15 minutes. 

   NOTE TOO SHORT   Type at least 4 characters. 

   TIME OVERLAP   It runs into another line. Change the start time. 

   NOT IN MOTION ONLY   Park the truck and try again. 

   TRANSFER FAILED   Put the USB in again, or show the officer the screen. 

   NO PRINTER   Move closer. Turn the printer off and on. 

   DAY NOT OVER   Certify after midnight home terminal time. 

 Still stuck? Call the Driver Help Desk at  775-555-0140 , any time.

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/pc\_ym.html

[Open the file](output/cablink_help/pc_ym.html) · web page, 2 KB

```
Personal conveyance and yard move - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Personal conveyance and yard move

 Park. For a yard move, set your status to  ON  first.

 Tap  STATUS , then  SPECIAL .

 Tap  PERSONAL CONV.  or  YARD .

 Type a note. Say where you’re going.

 Tap  OK .

 When you’re done, tap  STATUS  and pick your next status.

  The PC limit is 40 miles  in one off-duty period. It used to be 50.

  Both turn off when the truck is shut off.  Turn it on again before you move.

  When can I use PC?  
 PC means personal conveyance. It records as off duty. It’s for your own use when you’re off duty. Loaded, empty or bobtail is fine.

  Yes:  out of hours at a customer, to the nearest safe place to park. Say where in the note.

  No:  to get closer to your next stop, to go to a shop for maintenance, or to go on with your trip.

  When can I use yard move?  
 In a company yard, a customer’s yard or a shop lot. Never on a public road. It records as on duty.

  I forgot to turn it on  
 The driving stays on your log. You can’t change it and neither can the Logs desk. Add a note that says what happened.

  Fix a mistake on your log 

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/print\_log.html

[Open the file](output/cablink_help/print_log.html) · web page, 1 KB

```
Print or save your logs - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Print or save your logs

 Park. Tap  PRINT .

 Choose the days.

  To print:  tap  PRINTER  and pick the printer. Printers are in the Reno and Lathrop driver rooms.

  To save:  plug a USB stick into the left side of the dock. Tap  SAVE .

 Wait for  DONE  before you pull the stick out.

  Is this for an officer?  Don’t use these copies. Use  DOT .

  Show an officer your logs 

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/split\_sleeper.html

[Open the file](output/cablink_help/split_sleeper.html) · web page, 3 KB

```
Split your 10 hours off - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Split your 10 hours off

 Take two rests, in either order:

  Long rest:  7 hours or more in a row, all in the sleeper.

  Short rest:  2 hours or more in a row, off duty or in the sleeper.

  Together: 10 hours or more. 

 So 7/3 and 8/2 both work. 7.5 and 2 does not.

  Don’t go by YES alone.  The  SPLIT  row may say  YES  too soon. Add up the two rests yourself. Less than 10 hours? Stay parked.

  How many hours do I get back?  
 You don’t get a full 11 and 14. Both count from the  end of your first rest .

 The 11: take off all your driving since then.

 The 14: take off all the time since then, but leave out the second rest.

  See a real trip  
 Times are home terminal time.

    Time  11 left  14 left 
  
  5:00 AM
On duty, Reno  11:00  14:00 

  10:45 AM
Rest 1 starts, off duty  6:10  8:15 

  1:00 PM
Rest 1 ends: 2:15  6:10  6:00 

  5:55 PM
Rest 2 starts, sleeper  2:05  1:05 

  1:40 AM
Rest 2 ends: 7:45  6:55  9:05 

 Rest 1 + Rest 2 = 2:15 + 7:45 =  10:00 . It’s a good split.

 The driver drove 4:05 between the rests, so 11:00 − 4:05 =  6:55 . From 1:00 PM to 5:55 PM is 4:55, so 14:00 − 4:55 =  9:05 .

 At 12:55 AM the sleeper rest was only 7:00, and 2:15 + 7:00 is 9:15. Driving then would have been over hours.

 Questions about your hours? Call the Logs desk at  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/team\_driving.html

[Open the file](output/cablink_help/team_driving.html) · web page, 2 KB

```
Switch drivers - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Switch drivers

 Park. Both of you must be logged in.

 Tap  TEAM .

 Tap  SWITCH .

 Check that the name at the top is the person behind the wheel.

  Do this before the truck moves.  Driving goes to the name at the top.

  Wrong name was at the top?  Call the Logs desk at  775-555-0151  with both driver numbers. They can move driving between you if you were both logged in as a team.

 The Logs desk is open 5:00 a.m. to 9:00 p.m. Pacific. Both drivers stay logged in for the whole trip.

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/unassigned.html

[Open the file](output/cablink_help/unassigned.html) · web page, 2 KB

```
Unassigned driving: is it yours? - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Unassigned driving: is it yours?

 The truck moved with nobody logged in. Check each one.

 Look at the date, time and miles.

 You drove it? Tap  ACCEPT .

 You didn’t? Tap  NO .

 Tap  OK .

  Don’t tap ACCEPT just to clear the list.  It goes on your log as driving and uses your hours.

 Was it the shop? Tap  NO . The Logs desk sorts it out.

 The yellow bar stays until the list is empty.

 Took one by mistake? Call the Logs desk at  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

 For CabLink 4.9

  Does your tablet have an  Officer view  button? Then you have 5.0.

  Open this page for 5.0
```

## cablink\_help/v50/amber\_bar.html

[Open the file](output/cablink_help/v50/amber_bar.html) · web page, 3 KB

```
Amber bar: find your number - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Amber bar: find your number

  Stay on the tablet.  An amber bar is not a malfunction. You don’t need a paper log.

   1  ·  Power     Park.
 Push the tablet down until the dock clicks.
 Check that the dock light is green.

   2  ·  Engine connection     Park.
 Push the tablet down until the dock clicks.
 Check that the dock light is green.
  If the dock light is red, turn the truck off, wait 30 seconds and start it.
 Just put the tablet back in the dock? Give it 2 minutes. This one clears by itself.

   3  ·  Missing information     Park.
 Open  Edit log .
 Open the line with the amber mark.
 Fill in what’s missing: location, truck, trailer or shipping document.
 Tap  Save change .
  Trailer number won’t go in? Type it without the hyphen.
 Is an edit request waiting for that day? Answer it first. A change to the day cancels the request.

   4  ·  Log transfer test    You don’t need to do anything. The tablet tests again each day.

   5  ·  Unclaimed driving     Park.
 Open  Needs review .
 Open each one under  Unclaimed driving .
 Tap  Mine  only if you drove it. If not, tap  Not mine .
  Is an edit request waiting for the same day? Answer it first.

   6  ·  Other     Park.
 Turn the tablet off and on.

 Show all the numbers 
  Still there at the end of your shift?  Call the Driver Help Desk at  775-555-0140 , any time.

  Is this driving mine? 

  My bar is red 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/break\_30.html

[Open the file](output/cablink_help/v50/break_30.html) · web page, 2 KB

```
Take your 30-minute break - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Take your 30-minute break

 You need a break after  8 hours of driving . It’s 30 minutes in a row with no driving.

 Park.

 Change your status to  Off Duty ,  Sleeper  or  On Duty .

 Don’t drive for 30 minutes in a row.

 Check that the  Break  tile is back to 8:00.

  On-duty time counts.  If you fuel, load or unload for 30 minutes in a row, that’s your break. You can mix on duty, off duty and sleeper.

 Good to know

 The tile went back to 8:00 while you were unloading? That’s right.

 Three stops of 10 minutes don’t count. It has to be 30 in a row.

 The break doesn’t stop your 14-hour  Window .

  Change your status 

  How much time do I have left? 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/certify.html

[Open the file](output/cablink_help/v50/certify.html) · web page, 2 KB

```
Certify your logs - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Certify your logs

 Answer edit requests and unclaimed driving first. They change the day.

 Park. Tap  Certify  and check each day.

 Tap  Certify this day  or  Certify all .

 Read the statement. If it’s true, tap  Agree .

  Check that every finished day says  Certified . 

  “All logs certified” can be wrong.   Certify all  skips a day with an edit request waiting and doesn’t tell you. Answer the request, then certify that day.

  Clear your Needs review list 

 Good to know

 You can’t certify today until it ends at midnight home terminal time. Do it then, or the next time you sign in.

 A day you certified says  Not certified  again? Something on it changed. Check it and certify it again.

 All your logs must be certified before you go on home time.

 Something’s wrong in the log? Fix it before you tap  Agree . You’re saying it’s true.

  Fix a mistake on your log 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/change\_status.html

[Open the file](output/cablink_help/v50/change_status.html) · web page, 2 KB

```
Change your status - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Change your status

 Park. Tap the bar at the bottom of the screen.

 Tap  Off Duty ,  Sleeper  or  On Duty .

 Check  Location . If it’s blank, type the nearest town and state.

 Tap  Save status .

  It asks “Still driving?” 
 You’ve been stopped for 5 minutes. Tap  Yes, still driving  or  Change status . If you don’t answer in 1 minute, you go to  On Duty .

 You don’t pick  Driving . It starts by itself at 5 mph.

  Personal conveyance (PC) 

  Yard move (YM) 

  I forgot to change my status 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/clocks.html

[Open the file](output/cablink_help/v50/clocks.html) · web page, 3 KB

```
How much time do I have left? - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 How much time do I have left?

 Open  Clocks . Look at  Drive ,  Window ,  Break  and  Cycle .  The smallest one is how long you can drive. 

  Just took a split rest?  Add up your two rests first.  Drive  and  Window  can show too much time.

    Tile  What it counts down 
  
   Drive   11 hours of driving. 

   Window   14 hours from when you start work. 

   Break   8 hours of driving, then you need a break. 

   Cycle   70 hours of work in 8 days. 

  I took a split rest 

  It says No time left 

  30-minute break 

  34-hour restart 

  Add 2 hours for snow or a closed road 

 How the clocks work

 10 hours in a row off duty, in the sleeper, or both, gives you a full  Drive  and  Window  again.

  Window  keeps running while you eat, fuel or wait. The one thing that takes rest time out of it is a full split.

 When  Window  ends you can still work, but you can’t drive.

  Cycle  counts driving and on-duty time for today and the 7 days before it. Each midnight the oldest day drops off and you get those hours back.

 You get an alert at 1 hour, 30 minutes and 15 minutes. The tablet never stops the truck. Stopping in time is up to you.

 Questions about your hours? Call the Logs desk at  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/contacts.html

[Open the file](output/cablink_help/v50/contacts.html) · web page, 2 KB

```
Who to call - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Who to call

 The tablet can’t make calls. Use your phone. All hours are Pacific time.

    Hours, edits and log questions:  Logs desk     775-555-0151  
5:00 a.m. to 9:00 p.m., every day 

  PIN, sign-in and app help:  Driver Help Desk     775-555-0140  
24 hours 

  Red bar notice:  text only     775-555-0162  
Read 24 hours 

  Tablet or dock repair:  Fleet Electronics     775-555-0168  
6:00 a.m. to 6:00 p.m., Monday to Saturday 

  Safety:  Safety on call     775-555-0177  
24 hours 

 Red bar notice by email:  eldnotice@carsonrangefreight.com 

 The Driver Help Desk can’t answer questions about your hours. Call the Logs desk for those.

 For CabLink 5.0
```

## cablink\_help/v50/copy\_of\_logs.html

[Open the file](output/cablink_help/v50/copy_of_logs.html) · web page, 1 KB

```
Print or save your logs - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Print or save your logs

  CabLink no longer prints or saves to USB. 

  To look at a past day:  open  Past 7 days .

  To get a copy for yourself:  call the Logs desk at  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific. They keep logs for six months.

  For an officer:  use  Officer view . You don’t need paper or USB.

  Show an officer your logs 

  Send your logs to an officer 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/driving\_time.html

[Open the file](output/cablink_help/v50/driving_time.html) · web page, 2 KB

```
My driving time is wrong - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 My driving time is wrong

  Add a remark.  Driving the truck recorded can’t be shortened or changed. Not by you, and not by the Logs desk.

 Park. Open  Edit log .

 Find the  Driving  line. Tap  Add remark .

 Say what happened. Example: “Moved to dock 4, forgot yard move.”

 Save it, then certify that day again.

  It still counts as driving.  Plan the rest of your day by what  Clocks  shows.

  It went to the wrong team driver This one you can move.  

  Use yard move next time 

  Use personal conveyance next time 

 Forgot personal conveyance or yard move?

 The line stays  Driving . The remark tells the Logs desk and an officer what it really was. Include the place and why you moved.

 Is an edit request waiting for that day? Answer it before you add the remark.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/edit\_log.html

[Open the file](output/cablink_help/v50/edit_log.html) · web page, 2 KB

```
Fix a mistake on your log - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Fix a mistake on your log

 Park. Is there an edit request for that day?  Answer it first.  A change cancels it.

 Open  Edit log  for the day. You can fix today and the past 7 days.

 Find the line and tap  Change .

 Fix the start time or the status.

 In  Remark , say why. Use 4 to 60 characters.

 Tap  Save change .

 Certify that day again.

  The line says “Recorded by the truck”?  That’s driving time. It can’t be changed, but you can add a remark.

  My driving time is wrong 

  Answer an edit request 

  LOG-212: times overlap 

 Good to know

 No line for what you did? Tap  Add a missing line .

 Your first entry is always kept. An officer can see it in the event list.

 Trailer number missing? Open the line with the amber mark and fill it in. Leave out the hyphen.

 Wrong trailer number? Add a remark with the right one.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/edit\_request.html

[Open the file](output/cablink_help/v50/edit_request.html) · web page, 2 KB

```
Answer an edit request - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Answer an edit request

 Park. Open  Needs review , then the day under  Edit requests .

 Compare  Your log now  with  Proposed . Read the  Reason .

 Is it what really happened? Tap  Accept .

 Is it wrong? Tap  Reject  and say why.

  You choose.  You answer for what your log says, no matter who wrote the change.

  Do this before you change anything else on that day.  Any other change cancels the request.

  It says Out of date 

  Certify the day again 

 What happens next

  Accept : your log changes. The day goes to  Not certified , so certify it again.

  Reject : your log stays as it was. The Logs desk sees your reason.

 Nothing changes until you tap one of them.

 Not sure what the change means? Call the Logs desk before you answer:  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/extra\_2\_hours.html

[Open the file](output/cablink_help/v50/extra_2_hours.html) · web page, 2 KB

```
Add 2 hours for snow or a closed road - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Add 2 hours for snow or a closed road

  First ask: could I have known?  If it was on your route sheet or in the forecast before you started, you can’t use this.

 Park. Open  Clocks .

 In the  Window  tile, tap  Add 2 hours .

 In  Remark , type what happened and where.

 Tap  Add 2 hours .

 You get up to 2 more hours on  Drive   and   Window : 13 hours of driving inside 16 hours. Use it to finish the run or get to a safe place.

  It doesn’t fit, and I’m out of hours 

 Does it count?

    What happened  Use it? 
  
  Snow, ice or fog you couldn’t have known about  Yes 

  A crash or closure that came up after you started  Yes 

  Chain controls listed on your route sheet  No 

  A storm you knew was coming  No 

  Rush hour, or a slow dock  No 

 Good to know

 “Before you started” means before your day began, or before you drove again after your 10 hours off or a sleeper rest.

 You decide, not the tablet and not Dispatch. Your remark is the record.

 You can use it once in a window. A 3-hour closure still gives you only 2 hours.

 It doesn’t change  Break  or  Cycle .

 From November through April the route sheet lists chain controls and storm warnings. Read it before you leave.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/home.html

[Open the file](output/cablink_help/v50/home.html) · web page, 4 KB

```
CabLink 5.0 Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 CabLink Logs help

 What do you need help with? 

 What drivers ask most

  Split your 10 hours off Two rests that add up to 10 hours. One is 7 hours or more in the sleeper.  

  Red bar: start a paper log Start a paper log, then send us notice within 24 hours.  

  Show an officer your logs Tap Officer view, then hand over the tablet. Works with no signal.  

  My driving time is wrong Driving can’t be changed by you or the Logs desk. Add a remark.  

 Officer or red bar

  Show an officer your logs 

  Send your logs to an officer 

  Red bar: start a paper log 

  Red bar, code S: stay on the tablet 

  Amber bar: find your number 

  Report a malfunction 

  Did my report go through? 

  Keep a paper log 

  Tablet is black or won’t turn on 

 Hours

  How much time do I have left? 

  Split your 10 hours off 

  How many hours do I get back after a split? 

  Split sleeper: a real trip 

  Take your 30-minute break 

  Restart your 70 hours 

  Add 2 hours for snow or a closed road 

  I’m out of hours 

 Status

  Change your status 

  Use personal conveyance (PC) 

  When can I use personal conveyance? 

  Use yard move (YM) 

 Fix and sign

  Clear your Needs review list 

  Answer an edit request 

  Unclaimed driving: is it yours? 

  Certify your logs 

  Fix a mistake on your log 

  My driving time is wrong 

 Sign in and team

  Sign in, or add a co-driver 

  Switch drivers 

  Driving went to the wrong team driver 

  Find your way around Logs 

  Why the clock and the log don’t match 

  Print or save your logs 

 Messages and phone numbers

  What does this message mean? 

  Who to call 

 For CabLink 5.0
```

## cablink\_help/v50/log\_time.html

[Open the file](output/cablink_help/v50/log_time.html) · web page, 2 KB

```
Why the clock and the log don’t match - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Why the clock and the log don’t match

  Nothing’s wrong.  Your log uses  home terminal time , marked HT. The clock at the top of the tablet is local time.

 Your log day runs midnight to midnight HT.

    Home terminal  Log time 
  
  Reno  Pacific 

  Lathrop  Pacific 

  Salt Lake City  Mountain 

  Boise  Mountain 

  Phoenix  Arizona, the same all year 

  How much time do I have left? 

 Good to know

  Example:  A Reno driver is in Salt Lake City. The tablet’s clock says 6:40 PM. The log says 5:40 PM HT. Both are right.

 Phoenix doesn’t change its clocks. In summer, Phoenix log time is the same as Pacific. In winter it’s an hour ahead.

 Your home terminal is set for you. If it’s wrong, ask your terminal to fix it.

 Red bar with a  T ? That’s different. The tablet’s clock really is off.

  Red bar, code T 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/logs\_home.html

[Open the file](output/cablink_help/v50/logs_home.html) · web page, 2 KB

```
Find your way around Logs - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Find your way around Logs

    To do this  Tap this 
  
  Change your status  The bar at the bottom 

  See your hours left   Clocks  

  Fix a mistake   Edit log  

  Sign your days   Certify  

  Switch drivers   Team  

  Show an officer   Officer view  

  See another day   Past 7 days  

 The number by  Needs review  is how many things are waiting for you.

 Red or amber bar at the top? Tap its  ?  for what to do.

  Clear your Needs review list 

  See all the help pages 

 Good to know

 HT means home terminal time. It can be different from the clock at the top of the tablet.

 When the truck is moving, only  Clocks  and the status bar work.

  Why the clock and the log don’t match 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/messages.html

[Open the file](output/cablink_help/v50/messages.html) · web page, 8 KB

```
What does this message mean? - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 What does this message mean?

 Find the number from the message and tap it.

  LOG-201
 Sign in again. You’ve been signed in for 24 hours.    Sign in again with your driver number and PIN. This happens every 24 hours.
 
  Sign in 

  LOG-203
 PIN not recognized.    Check your driver number and try again. After two wrong tries, stop and call the Driver Help Desk at  775-555-0140 . A third one locks sign-in for 15 minutes.
 
  Sign in 

  LOG-204
 Sign-in is locked for 15 minutes.    Wait 15 minutes and try again. Or call the Driver Help Desk at  775-555-0140 , any time.

  LOG-207
 Yard move isn’t available. Change your status to On Duty first.     Change your status to  On Duty . Tap  Save status .
 Tap  Yard move , then  Start yard move .
  
  Use yard move 

  LOG-208
 Yard move ended. Truck went over 20 mph.    Your log has gone to  Driving . If you’re still in the yard, park and start yard move again.
 
  Use yard move 

  LOG-210
 Add a remark of 4 to 60 characters.    Your remark is too short or too long. Type at least 4 letters or numbers, and no more than 60.

  LOG-212
 These times overlap another line.    Two lines can’t cover the same time. Change the start time so they don’t cross.
 
  Fix a mistake on your log 

  LOG-214
 Recorded driving can’t be shortened or changed. Add a remark instead.    The truck recorded this driving. Nobody can change it, and that includes the Logs desk.
  Tap  Add remark  on that line.
 Say what happened, like “forgot yard move.”
  
  My driving time is wrong 

  LOG-216
 This request is out of date. The Logs desk has to send a new one.    Something on that day changed after the request was sent, so you can’t accept it.
  Call the Logs desk at  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific. Ask for a new request.
 Don’t change that day again until you’ve answered the new one.
  
  The right order for Needs review 

  LOG-218
 Today can’t be certified yet. The day ends at midnight HT.    Certify today after midnight home terminal time, or the next time you sign in.
 
  Certify your logs 

  LOG-221
 Park before you switch drivers.    Stop the truck, then tap  Switch drivers  again.
 
  Switch drivers 

  LOG-223
 Swap isn’t available. You weren’t both signed in for this driving.    Driving can only move between two people who were signed in as a team at the time.
  Add a remark to the line.
 Tell the Logs desk:  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.
  
  Driving went to the wrong team driver 

  LOG-226
 Logs not sent. No connection.     Let the officer read the logs on the screen. That works with no signal.
 If you get signal, tap  Send  again.
  
  Show an officer your logs 

  LOG-228
 Logs not sent. FMCSA’s system didn’t answer.     Try the other way. If you used  Web service , tap  Email . If you used  Email , tap  Web service .
 Still not sent? Let the officer read the logs on the screen.
  
  Send your logs to an officer 

  LOG-231
 2 hours were already added in this window.    You don’t need to do anything. The 2 hours are already in  Drive  and  Window . You can only add them once.
 
  Add 2 hours for snow or a closed road 

 Show all messages 

 Still stuck? Call the Driver Help Desk at  775-555-0140 , any time.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/needs\_review.html

[Open the file](output/cablink_help/v50/needs_review.html) · web page, 2 KB

```
Clear your Needs review list - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Clear your Needs review list

  Work from the bottom of the list up. 

  Edit requests  first. Any other change to that day cancels the request.

  Unclaimed driving  next. Tap  Mine  only if you drove it.

  Not certified  last. Any change to a day means you have to certify it again.

 Check that every finished day says  Certified .

  Number still there after Certify all?  Look under  Edit requests .  Certify all  skips a day that has one waiting.

  1. Answer an edit request 

  2. Unclaimed driving: is it yours? 

  3. Certify your logs 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/officer\_view.html

[Open the file](output/cablink_help/v50/officer_view.html) · web page, 2 KB

```
Show an officer your logs - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Show an officer your logs

 Park where the officer says.

 Tap  Officer view , then  Open .

 Lift the tablet out of the dock. Hand it over.

  That’s all most officers need.  It shows today and the past 7 days. It works with no signal.

  To get out:  tap  Exit , enter your PIN, then put the tablet back in the dock.

  The officer wants a file Tap Send logs. No USB needed.  

  I have a red bar or a dead tablet Hand over your paper log too.  

 Good to know

 The tablet stays locked to this screen until you enter your PIN. The officer can’t change your log.

 Only hand over the tablet in  Officer view . You are responsible for it the whole time.

 To see another day, tap  Earlier day  or  Later day . For every change in a day, tap  Event list .

 If the officer gives you an inspection report, send a photo of it to Safety the same day.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/out\_of\_hours.html

[Open the file](output/cablink_help/v50/out_of_hours.html) · web page, 2 KB

```
I’m out of hours - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 I’m out of hours

 Stop at the nearest safe place to park.

 Tell Dispatch.

 Rest until  Clocks  gives you time again.

  No load, customer or manager can OK you to go over.  The same goes if you’re ill or too tired to drive safely.

  The customer wants you gone?  You may use personal conveyance to reach the  nearest safe place to park . Say where in the remark.

  Start personal conveyance 

  Split your 10 hours off 

  Snow or a closed road I couldn’t have known about 

 Already went over?

 Stop as soon as it’s safe. Add a remark to the driving line that says what happened. Then call the Logs desk at  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/outbox.html

[Open the file](output/cablink_help/v50/outbox.html) · web page, 2 KB

```
Did my report go through? - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Did my report go through?

    Outbox says  What to do 
  
   Delivered   We have it. You’re done. 

   Queued   We  don’t  have it. Text  775-555-0162  from your phone. 

 In the text, give your driver number, truck number, the code, the date, the time and the place.

  You have 24 hours from the red bar.  The time counts from when we get your notice, not from when you tapped  Send report .

 Why it says Queued

  No signal.  The report goes out by itself when the signal comes back. Check again.

  Code S.  The report may never go out, even with full bars. Don’t wait for it. Send a text.

 It’s fine if we get both the report and your text.

 You can also email  eldnotice@carsonrangefreight.com .

  Red bar 

  Red bar, code S 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/paper\_log.html

[Open the file](output/cablink_help/v50/paper_log.html) · web page, 2 KB

```
Keep a paper log - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Keep a paper log

 Use paper for a red bar with code P, E, T, L, R or O, or a dead tablet.

 Park. Get the pad from the log packet in the door pocket.

 Fill in  today , from midnight to now.

 Check the  past 7 days  in  Officer view . If they show, you’re covered. If not, write those days on paper too.

 Keep the paper log going until Fleet Electronics clears the red bar.

  Show an officer your logs 

 Good to know

  Keep the pages with you.  An officer can ask for today and the past 7 days.

 Use home terminal time on paper, the same as your tablet log.

 Getting low? Ask your terminal for a new pad before you use the last one.

 Can’t remember a past day? The Logs desk keeps your logs. Call  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

 You don’t need paper for

  Red bar, code S. Your hours are still right.
 An amber bar.

  Red bar: all the steps 

  Tablet is black 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/personal\_conveyance.html

[Open the file](output/cablink_help/v50/personal_conveyance.html) · web page, 2 KB

```
Use personal conveyance (PC) - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Use personal conveyance (PC)

 Park. If your status is  Driving , change it first.

 Tap the bar at the bottom, then  Personal conveyance .

 Type where you’re going.

 Tap  Start personal conveyance .

 When you get there, tap  End personal conveyance .

  The limit is 40 miles  in one off-duty period. The tablet won’t warn you until 75.

  “Still on personal conveyance?”  Tap  Keep  within 1 minute, or it ends. Then moving the truck counts as  Driving .

  When can I use it? Not to get closer to your next stop.  

  I forgot to turn it on 

 Good to know

 It records as  Off Duty .

 The miles show on the bar for this trip only. Two trips in the same off-duty period add together.

 The tablet asks “Still on personal conveyance?” each time the truck or the tablet is turned off and on, or the tablet is out of the dock for more than 60 seconds.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/personal\_conveyance\_rules.html

[Open the file](output/cablink_help/v50/personal_conveyance_rules.html) · web page, 2 KB

```
When can I use personal conveyance? - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 When can I use personal conveyance?

 Only when you’re off duty, for your own use, up to  40 miles  in one off-duty period.

    Where to  OK? 
  
  A diner, a store or a motel   Yes  

  Out of hours at a customer: the nearest safe place to park   Yes  

  Closer to your next stop, even a few miles   No  

  A shop, for maintenance   No  

  On with your trip   No  

 Loaded, empty or bobtail doesn’t matter.

 If you run out of hours at a customer, the remark must say where you’re going to park.

  Start personal conveyance 

  I’m out of hours 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/red\_bar.html

[Open the file](output/cablink_help/v50/red_bar.html) · web page, 3 KB

```
Red bar: start a paper log - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Red bar: start a paper log

  Code S?  Stay on the tablet. Use the code S button below.

 Park. Start a  paper log  today. The pad is in the door pocket.

 Within 24 hours, send us notice. Tap  Report  on the red bar, fill it in, and tap  Send report .

 Open  Messages , then  Outbox .  Delivered  means we have it.

 Still  Queued ? We don’t have it. Text  775-555-0162 .

 Stay on paper until Fleet Electronics clears the red bar.

  A phone call is not enough.  The notice has to be in writing.

  My code is S Stay on the tablet.  

  How to keep the paper log Today, and sometimes the past 7 days.  

  How to send the notice Report, text or email.  

 What the letters mean

    Code  What went wrong 
  
  P   Power . The tablet lost power for 30 minutes or more of driving in 24 hours. 

  E   Engine connection . The tablet lost the engine for more than 30 minutes in 24 hours. 

  T   Clock . The tablet clock is more than 10 minutes off. 

  L   Position . No good GPS for 60 minutes of driving in 24 hours. 

  R   Storage . The tablet can’t save logs or bring them back. 

  S   Log transfer . Stay on the tablet. See “My code is S” above. 

  O   Other . Some other fault in the tablet. 

 Can I clear the red bar myself?

 No. Only Fleet Electronics can clear it, after they fix and test it. Until then the tablet may not be recording your hours right, even if it looks fine.

 The company has 8 days to fix it. Not fixed and the 8 days are nearly up? Call Fleet Electronics at  775-555-0168 .

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/red\_bar\_s.html

[Open the file](output/cablink_help/v50/red_bar_s.html) · web page, 2 KB

```
Red bar, code S: stay on the tablet - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Red bar, code S: stay on the tablet

 Keep your log on the tablet. You don’t need a paper log.

 Park. Within 24 hours,  text  775-555-0162   from your phone. Or email  eldnotice@carsonrangefreight.com .

 Give your driver number, truck number, the code, the date, the time and the place.

  Don’t count on the Report button.  With code S the report can sit in  Outbox  as  Queued , even with full bars. It uses the same link that’s broken.

  An officer wants my logs Show the screen. Send logs may not work.  

  Who to call 

 Why code S is different

 The tablet can’t send logs to an officer’s system. It still records your hours correctly. Every other red code can mean your hours are wrong, so those need a paper log.

 If the letter changes to P, E, T, L, R or O, start a paper log.

 Only Fleet Electronics can clear the red bar, after they fix and test it.

  Other red codes 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/report\_malfunction.html

[Open the file](output/cablink_help/v50/report_malfunction.html) · web page, 2 KB

```
Report a malfunction - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Report a malfunction

  Code S?  Skip this form. Text or email us instead.

 Tap  Report  on the red bar.

 In  What you saw , say what happened  and where you are .

 Tap  Send report .

 Open  Messages , then  Outbox .

  Delivered : we have it.  Queued : we don’t. Text  775-555-0162  from your phone.

  “Report saved” does not mean sent.  We must get your notice within 24 hours.

  My code is S 

 Text or email instead

 Text  775-555-0162  or email  eldnotice@carsonrangefreight.com . Either one counts as your notice. Give your driver number, truck number, the code, the date, the time and the place.

 The text line is read 24 hours a day. It doesn’t take calls.

 The form has no box for the place. That’s why you type it in  What you saw .

  What else a red bar means Start a paper log, unless it’s code S.  

  Did my report go through? 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/restart\_34.html

[Open the file](output/cablink_help/v50/restart_34.html) · web page, 2 KB

```
Restart your 70 hours - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Restart your 70 hours

 Park. Change your status to  Off Duty  or  Sleeper .

 Stay off duty or in the sleeper for  34 hours in a row . You can switch between the two.

 Watch the  Restart  tile in  Clocks . It counts up to 34:00.

 When it says  Restart complete ,  Cycle  is back to 70:00.

  Any on-duty time or driving starts the 34 hours over.  That includes a yard move.

 Good to know

 You don’t have to take a restart. Without one, you get hours back each midnight as the oldest day drops off.

 Personal conveyance is off duty, so it doesn’t break a restart.

  How much time do I have left? 

  When can I use personal conveyance? 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/send\_logs.html

[Open the file](output/cablink_help/v50/send_logs.html) · web page, 2 KB

```
Send your logs to an officer - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Send your logs to an officer

 In  Officer view , tap  Send logs .

 Tap  Web service  or  Email . Ask the officer which one.

 If the officer gives you a code, type it in  Officer’s code . If not, leave it blank.

 Tap  Send .

 Wait for  Sent  and the time.

  It says Not sent?  Let the officer read the logs on the screen. The screen works with no signal.

  LOG-226: no connection 

  LOG-228: the system didn’t answer 

  Back to Officer view 

 Questions officers ask

  What email address?  You don’t need one. It’s built in. The officer picks the file up from the FMCSA system (the federal truck safety office).

  USB or Bluetooth?  This version of CabLink doesn’t have them. It sends by  Web service  or  Email .

  A printout?  The tablet can’t print. The officer can use the screen.

  How many days?  Today and the past 7 days go in one file.

 With a code S red bar, sending may fail. Show the screen.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/sign\_in.html

[Open the file](output/cablink_help/v50/sign_in.html) · web page, 2 KB

```
Sign in, or add a co-driver - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Sign in, or add a co-driver

 Type your  Driver number  and  PIN .

 Tap  Sign in .

 Check the truck, trailer and shipping document.

  Co-driver:  tap  Add co-driver . The co-driver types their own number and PIN, then taps  Sign in co-driver .

  Forgot your PIN, or locked out?  Call the Driver Help Desk at  775-555-0140 , any time. Three wrong PINs lock sign-in for 15 minutes.

  Switch drivers 

  It shows driving that isn’t mine 

 Good to know

 You can also add a co-driver later, from  Team . Both of you sign in for the whole trip.

 Trailer number won’t go in? Type it without the hyphen.

 You have to sign in again after 24 hours.

 Sign in before you move the truck. If not, the driving shows up as unclaimed.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/split\_example.html

[Open the file](output/cablink_help/v50/split_example.html) · web page, 6 KB

```
Split sleeper: a real trip - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Split sleeper: a real trip

 A Reno driver took three rests. Add them up in pairs:

  Rest 1 + Rest 2  2:15 off duty + 7:45 sleeper   10:00 
Good split 

  Rest 2 + Rest 3  7:45 sleeper + 2:05 off duty   9:50 
Not a split 

  The tablet said  Pair complete  both times.  The second time, the rests were 10 minutes short. It showed 7:10 to drive. The driver really had  2:50 .

 The whole trip is below.

  How long each rest must be 

 1. Reno to Elko

 Day 1. All times are Pacific, the driver’s home terminal time.

    Home terminal time  Drive left  Window left 
    5:00 AM
 On Duty , Reno  11:00  14:00 
  5:30 AM
 Driving   11:00  13:30 
  10:20 AM
 On Duty , Elko  6:10  8:40 
  10:45 AM
 Off Duty   6:10  8:15 
  
 2. Rest 1: 2 hours 15 minutes

 10:45 AM to 1:00 PM,  Off Duty . The driver went to a diner on personal conveyance. That is still off duty, so the rest kept going.

 At 12:45 PM, after 2 hours, the  Split  tile changed to  Waiting for second rest .

  Window  did not stop. It only gives time back when the second rest is done.

 3. Elko to Salt Lake City

    Home terminal time  Drive left  Window left 
    1:00 PM
 On Duty , Elko  6:10  6:00 
  1:35 PM
 Driving   6:10  5:25 
  5:40 PM
 On Duty , Salt Lake City  2:05  1:20 
  5:55 PM
 Sleeper   2:05  1:05 
  
 4. Rest 2: 7 hours 45 minutes

 Rest 1 was 2:15. To reach 10:00, Rest 2 had to be  7:45 .

  12:55 AM: too soon.  The tile said  Pair complete  after 7 hours. But 2:15 + 7:00 is only 9:15. Driving then would be over hours. The window had run out at 7:00 PM.

  1:40 AM: good.  2:15 + 7:45 = 10:00. Now the split is real.

 5. What the driver got back

 Count from 1:00 PM, the end of Rest 1.

  Drive : 4:05 driven since then. 11:00 − 4:05 =  6:55 .

  Window : 4:55 from 1:00 PM to 5:55 PM. Rest 2 is left out. 14:00 − 4:55 =  9:05 .

 6. Salt Lake City to Twin Falls

 Day 2.

    Home terminal time  Drive left  Window left 
    1:40 AM
 On Duty , Salt Lake City  6:55  9:05 
  2:00 AM
 Driving   6:55  8:45 
  5:50 AM
 Off Duty , Twin Falls  3:05  4:55 
  
 7. Rest 3: 10 minutes short

 5:50 AM to 7:55 AM,  Off Duty . That’s 2:05.

 The 7:45 in the sleeper can be the first half of a new pair. The new pair needs 10:00 too, so Rest 3 had to be  2:15 . The driver went  On Duty  10 minutes too soon.

    At 7:55 AM  Drive left  Window left 
  
  Tablet showed.  Wrong.   7:10  9:50 

   Right    3:05    2:50  

 How we got the right numbers, from the end of Rest 1:

  Drive : 4:05 + 3:50 = 7:55 driven. 11:00 − 7:55 = 3:05.

  Window : 4:55 before Rest 2 and 6:15 after it is 11:10. 14:00 − 11:10 = 2:50.

 So this driver has to be  done driving by 10:45 AM .

  If the driver had waited until 8:05 AM:  7:45 + 2:15 = 10:00. Then 7:10 to drive and 9:50 of window would be right.

  How long each rest must be 

  How many hours do I get back? 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/split\_hours.html

[Open the file](output/cablink_help/v50/split_hours.html) · web page, 2 KB

```
How many hours do I get back after a split? - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 How many hours do I get back after a split?

  Not a full 11 and 14.  Once the two rests add up to 10 hours, both clocks count from the  end of your first rest .

  Drive  is 11 hours, minus all your driving since then.

  Window  is 14 hours, minus all the time since then. Leave out the second rest.

  Example:  You drive 4:05 between the two rests. After the second rest,  Drive  is 11:00 minus 4:05. That’s 6:55.

 Before the two rests add up to 10 hours, you get nothing back.

  See the whole trip 

  How long each rest must be 

 Can I keep splitting?

 Yes. Your second rest can be the first rest of the next pair. Those two must also add up to 10 hours. Then the clocks count from the end of that rest.

 To get a full 11 and 14 again, take 10 hours in a row.

 The Logs desk can check your hours with you. Call  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/split\_sleeper.html

[Open the file](output/cablink_help/v50/split_sleeper.html) · web page, 3 KB

```
Split your 10 hours off - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Split your 10 hours off

 Take two rests, in either order:

  Long rest:  7 hours or more in a row, all in  Sleeper .

  Short rest:  2 hours or more in a row,  Off Duty  or  Sleeper .

  Together: 10 hours or more. 

  Add them up yourself.   Pair complete  can show too soon.
  Tap the  Split  tile.
 Add  Rest 1  and  Rest 2 .
 Less than 10:00? Stay parked. Don’t use the  Drive  and  Window  times yet.

  See a real trip, step by step Times and hours left, start to finish.  

  How many hours do I get back? 

 How long must the second rest be?

    First rest  Second rest, at least 
  
  2:00 off duty  8:00 in the sleeper 

  2:15 off duty  7:45 in the sleeper 

  3:00 off duty  7:00 in the sleeper 

  7:00 in the sleeper  3:00 off duty or sleeper 

  7:30 in the sleeper  2:30 off duty or sleeper 

  8:00 in the sleeper  2:00 off duty or sleeper 

 So 7/3 and 8/2 both work. 7.5 and 2 does not. It only adds up to 9.5.

 What the Split tile says

  No split : no rest yet that can be half of a split.

  Waiting for second rest : your first rest counts. Now you need the other one. Until you finish it,  Window  keeps running.

  Pair complete : each rest is long enough by itself. Check that they add up to 10:00.

 Personal conveyance is  Off Duty . It can be part of a short rest. It breaks up a long rest, because that one must be all  Sleeper .

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/tablet\_dead.html

[Open the file](output/cablink_help/v50/tablet_dead.html) · web page, 2 KB

```
Tablet is black or won’t turn on - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Tablet is black or won’t turn on

 Park. Push the tablet down until the dock clicks. Look for a green dock light.

 Still black? Start a  paper log . The pad is in the door pocket.

 Write today from midnight, and the past 7 days.

 Within 24 hours, text  775-555-0162 . Say “black screen, no code.” Give your driver number, truck number, the date, the time and the place.

 Call Fleet Electronics at  775-555-0168  to get it fixed.

 Stay on paper until Fleet Electronics says the tablet is fixed.

 Fleet Electronics is open 6:00 a.m. to 6:00 p.m. Pacific, Monday to Saturday. At other times call the Driver Help Desk at  775-555-0140 .

 You can email your notice to  eldnotice@carsonrangefreight.com  instead.

  How to keep the paper log 

  Who to call 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/team.html

[Open the file](output/cablink_help/v50/team.html) · web page, 1 KB

```
Switch drivers - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Switch drivers

 Park.

 Open  Team .

 Tap  Switch drivers .

 Check that the person behind the wheel is the one under  Driver .

 Each of you sets your own status.

  Do this before the truck moves.  Driving always goes to the person shown as  Driver .

  Driving went to the wrong driver 

  Add a co-driver 

 Good to know

  The switch only works when you’re parked.

 It doesn’t change anyone’s status. The driver getting into the bunk has to tap  Sleeper .

 Both drivers sign in for the whole trip.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/team\_swap.html

[Open the file](output/cablink_help/v50/team_swap.html) · web page, 2 KB

```
Driving went to the wrong team driver - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Driving went to the wrong team driver

 Park. Is there an edit request for that day, for either of you? Answer it first.

 Open  Team .

 Tap  Swap recorded driving  and pick the driving to move.

 Both of you confirm, each with your own PIN.

 Both of you certify that day again.

  You both had to be signed in as a team when it was recorded.  If you weren’t, the swap won’t work. Add a remark to the line and tell the Logs desk.

 The line stays  Driving . It only moves to the other person’s log.

 Logs desk:  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

  Switch drivers 

  Certify your logs 

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/unclaimed\_driving.html

[Open the file](output/cablink_help/v50/unclaimed_driving.html) · web page, 2 KB

```
Unclaimed driving: is it yours? - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Unclaimed driving: is it yours?

 Park. Is there an edit request for the same day?  Answer that first.  Tapping  Mine  cancels it.

 Check the date, time, miles and place.

 You drove it? Tap  Mine .

 You didn’t? Tap  Not mine . Add a remark if you know who drove.

  Don’t tap Mine just to clear the list.  It goes on your log as driving, it uses your hours, and you can’t undo it.

  Answer an edit request 

  Certify the day again 

 Good to know

 It means the truck moved with nobody signed in. Often that’s the shop. Tap  Not mine .

 After  Not mine , the Logs desk sorts it out. You don’t have to call.

 After  Mine , the day goes to  Not certified .

 Tapped  Mine  by mistake? Add a remark to that line in  Edit log . Then tell the Logs desk:  775-555-0151 , 5:00 a.m. to 9:00 p.m. Pacific.

 To keep it from happening, sign in before you move the truck.

   Who to call 
 
 For CabLink 5.0
```

## cablink\_help/v50/yard\_move.html

[Open the file](output/cablink_help/v50/yard_move.html) · web page, 2 KB

```
Use yard move (YM) - CabLink Logs help 

 Skip to the steps 
  
 Back 
 All help 
 Search 

 Use yard move (YM)

 Park. Change your status to  On Duty  and save it.

 Tap the bar at the bottom again, then  Yard move .

 Tap  Start yard move .

 When you’re done, tap  End yard move .

  It turns off without asking  when:
  the truck or the tablet is turned off
 the tablet is out of the dock for more than 60 seconds
 the truck goes over 20 mph.
 
Check that it’s on  before you move . If not, the truck records  Driving , and that can’t be changed.

  It recorded Driving on the yard 

 Where you can use it

 In a company yard, a customer’s yard or a shop lot. Never on a public road.

 Good to know

  Yard move  greyed out? You’re not  On Duty  yet.

 Stopped for fuel and shut the truck off? Start yard move again before you pull away.

 It records as  On Duty .

   Who to call 
 
 For CabLink 5.0
```

## cover\_note.docx

[Open the file](output/cover_note.docx) · Word document, 39 KB

CL-2291. To Soo-ah Park, for the go/no-go meeting on Tuesday 26 May 2026. From the Technical Writer, Driver Systems.

**The help is finished and serves both app versions from one folder. Two things stand between it and a driver: Christina’s read-through, and a fault in the app’s split-rest clocks that the group needs to decide on.**

#### 1. Decide on the 26th: the clocks can show hours a driver doesn’t have (CL-2239)

The app calls a split rest complete when each rest is long enough on its own. It never checks that the two add up to 10 hours. On the bench trip (B1) that happened twice:

| **Home terminal time**       | **The two rests**  | **App showed: drive / window** | **Rule allows** |
|------------------------------|--------------------|--------------------------------|-----------------|
| Day 2, 12:55 AM              | 2:15 + 7:00 = 9:15 | 6:55 / 9:05                    | No window left  |
| Day 2, 7:55 AM (end of trip) | 7:45 + 2:05 = 9:50 | 7:10 / 9:50                    | **3:05 / 2:50** |

CL-2239 is logged as Low and cosmetic, to fix in 5.1. It isn’t cosmetic: Drive and Window move with the tile, so a driver who trusts them can drive illegally. The help tells drivers to add up the rests themselves, but someone who trusts the tile won’t open the help.

**My recommendation:** make it High and ask Joshua for a fix before 5.1. Before the meeting, have Robert replay B1 on 4.9.6, which uses the same rules engine. If 4.9 has the fault too, holding 5.0 protects nobody: go, and warn the whole fleet now. If 4.9 is clean, hold 5.0 until it’s fixed. Either way, tell the 22 pilot drivers now. They have the fault today.

#### 2. What I need, and from whom

| **Who**   | **What**                                                                                                                                                                                                                                                                     | **By**                                                            |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| Christina | Read the whole set before anyone copies it to the server. Once there, it syncs overnight to every truck, 4.9 included. Also: SP-14 8.2 asks drivers to send Safety a photo of inspection reports but gives no address.                                                       | Thu 28 May, so it can be copied Fri 29 May. Reno moves Mon night. |
| Robert    | Replay B1 on 4.9.6. Then tap every ? on a real 5.0.3 and a real 4.9.6 tablet. I tested in desktop Chrome at panel size, not on a tablet. The 4.9 button names come from the old help. Check that a 4.9 driving (D) line takes a note.                                        | Replay before the 26th. Tablets by 29 May.                        |
| Virginia  | Check the log of the real April trip, and pilot drivers’ splits since 2 March, for hours over. Confirm the Logs desk will give drivers copies of their logs (5.0 can’t print or save) and can still move team driving on 4.9. The help says both.                            | 28 May                                                            |
| Carol     | Check the instruction card and the orange card in the log packet. I haven’t seen either. If the first shows USB or Bluetooth, it’s wrong for 5.0. If the second says a phone call is enough, it’s wrong today.                                                               | Before 2 June                                                     |
| Joshua    | Now: can Edit log correct a wrong trailer number? The spec doesn’t say, so the help tells drivers to add a remark. For 5.1: warn at 40 miles of personal conveyance, not 75. Add a “place” box to the malfunction form. Give code S reports another way out (see section 4). | 28 May, then 5.1                                                  |
| Beatriz   | Have agents use the new pages. Several answers in the call log are wrong: 50 miles for personal conveyance, on-duty time not counting as a break, “accept all” on unassigned driving, bad weather never extending the 14.                                                    | 2 June                                                            |

#### 3. What people asked for in the ticket

| **Request**                                | **What I did**                                                                                                                                                                                                                                                                                                           |
|--------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Joshua: help calls                         | **Done.** All 26 for 5.0 and 16 for 4.9 open the right page, with every code. 2140, 2145 and 2155 mean different screens in each version, so the folder checks the version first. 2199 (debug builds only) opens the list of pages.                                                                                      |
| Robert: copy B1’s numbers                  | **Partly.** I used the trip to the end, but replaced the two wrong readings above. I left out the dates and anything that points to the driver, because the folder is also on the public web.                                                                                                                            |
| Carol: QR code                             | **Done.** eld_malfunction.html stays where the code points and works for both versions, on a phone, with a dead tablet. That file can never be renamed or removed.                                                                                                                                                       |
| Beatriz: search                            | **Done, for both versions.** I tested all 57 portal searches against the 5.0 help. 52 find a page that fits, first or second in the list. The other five (per diem, payroll, spanish, detention, bathroom) say it isn’t covered.                                                                                         |
| Beatriz: code that clears the red bar      | **No.** SP-14 9.4 lets only Fleet Electronics clear it, after repair and test. The code fixes nothing, so the driver would run on a log that may be wrong. The help is also on the public web. Only 7 of the 66 warning-bar calls asked for this. 23 were about reports stuck in Queued, and the help now answers those. |
| Virginia: always tap Accept                | **No.** Under SP-14 section 2 the driver answers for the log, whoever proposed the entry. The help says accept if it’s right, reject with a reason if it’s wrong.                                                                                                                                                        |
| Virginia: call us to switch a driving line | **No.** Nobody can. The lock applies in Dispatch web too (spec 7.1). The help says add a remark, and that the time still counts. The desk should stop telling drivers otherwise.                                                                                                                                         |

… (the rest is in the original file)
