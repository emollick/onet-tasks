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
