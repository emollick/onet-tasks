/* practica.js - self-check exercises for the SPAN 112 pages (K. Butler)

   How a page uses it:

   <form class="practica" id="p1">
     <ol>
       <li class="item" data-respuesta="duele" data-pista="Shown when the answer is wrong.">
         Me <input type="text" aria-label="Item 1"> la cabeza.
       </li>
     </ol>
     <p class="botones">
       <button type="submit">Revisar</button>
       <button type="reset">Borrar</button>
       <span class="puntaje" role="status"></span>
     </p>
   </form>

   - One item = one <li class="item">, with one text box OR one group of radio buttons.
   - More than one right answer: separate with |   data-respuesta="toma|bebe"
   - Radio buttons: data-respuesta is the value of the right choice ("b").
   - Capitals, extra spaces and final punctuation are ignored.
   - A right answer with a missing or wrong accent gets "Casi" and no point.
   - The row of accent letters is added by itself to any form with text boxes.
   Nothing is stored or sent anywhere.
*/
(function () {
  'use strict';

  function limpiar(s) {
    return s.normalize('NFC').toLowerCase().replace(/[.,;:!\u00a1?\u00bf]/g, '')
            .replace(/\s+/g, ' ').trim();
  }
  // strips accents but keeps the n with tilde as its own letter
  function sinAcento(s) {
    return s.replace(/\u00f1/g, '\u0001').normalize('NFD')
            .replace(/[\u0300-\u036f]/g, '').replace(/\u0001/g, '\u00f1');
  }

  function mostrar(li, clase, texto) {
    var r = li.querySelector('.resp');
    if (!r) {
      r = document.createElement('span');
      r.className = 'resp';
      li.appendChild(r);
    }
    r.className = 'resp ' + clase;
    r.textContent = texto;
  }

  function revisarItem(li) {
    var buenas = li.dataset.respuesta.split('|').map(limpiar);
    var caja = li.querySelector('input[type=text]');
    var dado;
    if (caja) {
      dado = limpiar(caja.value);
    } else {
      var marcado = li.querySelector('input[type=radio]:checked');
      dado = marcado ? limpiar(marcado.value) : '';
    }
    if (!dado) { mostrar(li, 'mal', 'Falta la respuesta.'); return 0; }
    if (buenas.indexOf(dado) !== -1) { mostrar(li, 'bien', '\u00a1Correcto!'); return 1; }
    if (caja && buenas.map(sinAcento).indexOf(sinAcento(dado)) !== -1) {
      mostrar(li, 'casi', 'Casi. Check the written accent.');
      return 0;
    }
    mostrar(li, 'mal', 'Todav\u00eda no. ' + (li.dataset.pista || ''));
    return 0;
  }

  function letras(form) {
    var cajas = form.querySelectorAll('input[type=text]');
    if (!cajas.length) { return; }
    var ultima = cajas[0];
    cajas.forEach(function (c) {
      c.setAttribute('autocomplete', 'off');
      c.setAttribute('autocapitalize', 'none');
      c.setAttribute('spellcheck', 'false');
      c.setAttribute('lang', 'es');
      c.addEventListener('focus', function () { ultima = c; });
    });
    var fila = document.createElement('p');
    fila.className = 'letras';
    '\u00e1\u00e9\u00ed\u00f3\u00fa\u00f1'.split('').forEach(function (l) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = l;
      b.setAttribute('aria-label', 'Insert ' + l);
      b.addEventListener('click', function () {
        var i = ultima.selectionStart, f = ultima.selectionEnd;
        ultima.value = ultima.value.slice(0, i) + l + ultima.value.slice(f);
        ultima.focus();
        ultima.setSelectionRange(i + 1, i + 1);
      });
      fila.appendChild(b);
    });
    form.insertBefore(fila, form.firstChild);
  }

  document.querySelectorAll('form.practica').forEach(function (form) {
    letras(form);
    var items = form.querySelectorAll('li.item');
    var puntaje = form.querySelector('.puntaje');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var n = 0;
      items.forEach(function (li) { n += revisarItem(li); });
      puntaje.textContent = n + ' de ' + items.length;
    });
    form.addEventListener('reset', function () {
      form.querySelectorAll('.resp').forEach(function (r) { r.remove(); });
      puntaje.textContent = '';
    });
  });
})();
