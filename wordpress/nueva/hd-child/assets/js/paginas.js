/* ==========================================================================
   HABLA DEPORTES · main.js (vanilla, sin dependencias)
   Solo interacciones: el contenido base se lee completo sin JavaScript.
   Módulos: cabecera pegada · megamenú (intención de hover) · buscador · hoja
   del menú móvil · pestañas · banner de partidos · carril · estado «en vivo»
   · filtros por tema · cuenta regresiva · encuesta · formularios · copiar
   enlace · filtros pendientes · chips de torneo.
   Respeta prefers-reduced-motion (los temporizadores del hover se mantienen:
   miden intención, no son movimiento).
   ========================================================================== */
(function () {
  'use strict';

  /* INDICADOR «EN VIVO» (un solo sitio para cambiarlo):
     'horario' = al aire de lunes a viernes, 10:00 a 12:00 (hora de Bogotá);
     'si' / 'no' = forzado para demostraciones. También ?envivo=si|no en la URL. */
  var EN_VIVO = 'horario';

  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var desktop = window.matchMedia('(min-width: 1024px)');

  var html = document.documentElement;
  /* 4. Pestañas accesibles (flechas, Inicio, Fin; el hash abre la pestaña) ---- */
  $$('[data-tabs]').forEach(function (root) {
    var tabs = $$('[role="tab"]', root);
    var select = function (tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
    };
    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { select(tab); });
      tab.addEventListener('keydown', function (e) {
        var next = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
        if (next === undefined) return;
        e.preventDefault();
        select(tabs[(next + tabs.length) % tabs.length], true);
      });
    });
  });

  /* 6. Carril con flechas (Shorts; en la portada, el carril de cromos con la pista [data-rail-track]) */
  $$('[data-rail]').forEach(function (rail) {
    var track = $('[data-rail-track], .rail__track', rail);
    var prev = $('[data-rail-prev]', rail);
    var next = $('[data-rail-next]', rail);
    var sync = function () {
      var max = track.scrollWidth - track.clientWidth;
      rail.classList.toggle('rail--static', max <= 1);
      prev.disabled = track.scrollLeft <= 1;
      next.disabled = track.scrollLeft >= max - 1;
    };
    var step = function (dir) {
      track.scrollBy({ left: dir * track.clientWidth * 0.8, behavior: reduce.matches ? 'auto' : 'smooth' });
    };
    prev.addEventListener('click', function () { step(-1); });
    next.addEventListener('click', function () { step(1); });
    track.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();
  });

  /* 6b. Barra de posición de los carriles [data-rail-track] (noticias, Shorts, tira de partidos): pista fina bajo el
        carril con un pulgar del ancho de la parte visible que sigue el scroll (flechas, táctil, teclado). Decorativa
        (aria-hidden: el carril ya es una región navegable); oculta si el carril no desborda. */
  $$('[data-rail-track]').forEach(function (track) {
    var bar = document.createElement('div');
    bar.className = 'rail-bar';
    bar.setAttribute('aria-hidden', 'true');
    bar.innerHTML = '<span class="rail-bar__thumb"></span>';
    track.insertAdjacentElement('afterend', bar);
    var thumb = bar.firstChild, frame = 0;
    var draw = function () {
      frame = 0;
      var max = track.scrollWidth - track.clientWidth;
      bar.hidden = max <= 1;
      if (bar.hidden) return;
      var w = bar.clientWidth * track.clientWidth / track.scrollWidth;
      thumb.style.width = w + 'px';
      thumb.style.transform = 'translateX(' + (bar.clientWidth - w) * Math.min(1, track.scrollLeft / max) + 'px)';
    };
    var queue = function () { if (!frame) frame = requestAnimationFrame(draw); };
    track.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', queue);
    draw();
  });

  /* 7. Estado «en vivo» del programa (transmisión de YouTube, 06 D1).
        Sin reproductor de audio acoplado: el play lleva a En vivo / YouTube. */
  var html = document.documentElement;
  var bogota = new Date(Date.now() - 5 * 3600 * 1000); // UTC-5, sin horario de verano
  var day = bogota.getUTCDay();
  var minutes = bogota.getUTCHours() * 60 + bogota.getUTCMinutes();
  var weekday = day >= 1 && day <= 5;
  var mode = new URLSearchParams(location.search).get('envivo') || EN_VIVO;
  var onAir = mode === 'si' ? true : mode === 'no' ? false : weekday && minutes >= 600 && minutes < 720;
  html.setAttribute('data-aire', onAir ? 'si' : 'no');
  $$('.only-aire').forEach(function (el) { el.hidden = !onAir; });
  $$('.only-fuera').forEach(function (el) { el.hidden = onAir; });

  if (!onAir) {
    var when = 'el lunes';
    if (weekday && minutes < 600) when = 'hoy';
    else if (day >= 0 && day <= 4) when = 'mañana';
    $$('[data-next-show]').forEach(function (el) {
      el.textContent = 'Próximo programa · ' + when + ' a las 10:00 a. m.';
    });
  }
  var slot = -1;
  if (onAir) slot = Math.max(0, Math.min(3, Math.floor((minutes - 600) / 30)));
  $$('[data-schedule]').forEach(function (list) {
    var rows = $$('.schedule-row', list);
    if (slot >= 0 && rows[slot]) {
      rows[slot].classList.add('is-now');
      $('.schedule-row__now', rows[slot]).hidden = false;
    }
  });
  if (slot >= 0) {
    $$('[data-now-line]').forEach(function (el) {
      var topics = el.getAttribute('data-now-line').split('|');
      el.textContent = 'Ahora: ' + topics[slot] + (slot < 3 ? ' · Después: ' + topics[slot + 1] : '');
    });
  }
  var grid = $('[data-week-grid]');
  if (grid && weekday) {
    $$('td[data-day="' + day + '"]', grid).forEach(function (td, i) {
      td.classList.add('is-today');
      if (i === slot) td.classList.add('is-now');
    });
  }

  /* 7b. Filtros por tema: los enlaces funcionan sin JS (?tema=); con JS filtran en el sitio.
        En noticias.html el ítem activo de la barra azul, la hoja y la barra inferior
        sigue al tema: Junior, FPC o Fútbol internacional (data-temas); si no, «Más». */
  function markSection(tema) {
    var owner = $$('.primary-nav__item[data-temas]').filter(function (li) {
      return li.getAttribute('data-temas').split(' ').indexOf(tema) > -1;
    })[0];
    var key = owner ? owner.getAttribute('data-nav') : 'mas';
    $$('[data-nav]').forEach(function (li) {
      var link = $('.primary-nav__link, .sheet-section__link, .bottom-nav__link', li);
      if (!link) return;
      if (li.getAttribute('data-nav') === key) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
  }
  $$('[data-filterable]').forEach(function (root) {
    var links = $$('[data-filter]', root);
    var items = $$('[data-filter-items] > [role="listitem"]', root);
    var empty = $('[data-filter-empty]', root);
    var status = $('[data-filter-status]', root);
    var title = $('[data-filter-title]');
    var useUrl = root.hasAttribute('data-filter-url');
    function apply(tema, push) {
      var shown = 0;
      items.forEach(function (li) {
        var card = li.querySelector('[data-tema]') || li;
        var ok = tema === 'todas' || card.getAttribute('data-tema') === tema;
        li.hidden = !ok;
        if (ok) shown++;
      });
      var label = 'Todas';
      links.forEach(function (a) {
        var on = a.getAttribute('data-filter') === tema;
        if (on) { a.setAttribute('aria-current', 'true'); label = a.textContent; } else { a.removeAttribute('aria-current'); }
      });
      empty.hidden = shown > 0;
      status.textContent = 'Tema: ' + label + '. ' + shown + (shown === 1 ? ' resultado.' : ' resultados.');
      if (useUrl) {
        markSection(tema);
        if (title) title.textContent = tema === 'todas' ? title.getAttribute('data-filter-title') : 'Noticias: ' + label;
        if (push) history.replaceState(null, '', tema === 'todas' ? 'noticias.html' : 'noticias.html?tema=' + tema);
      }
    }
    links.forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); apply(a.getAttribute('data-filter'), true); });
    });
    var initial = useUrl ? new URLSearchParams(location.search).get('tema') : null;
    var valid = initial && links.some(function (a) { return a.getAttribute('data-filter') === initial; });
    apply(valid ? initial : 'todas', false);
  });

  /* 8. Cuenta regresiva ------------------------------------------------------- */
  var countdowns = $$('[data-countdown]');
  function tick() {
    countdowns.forEach(function (el) {
      var s = Math.floor((new Date(el.getAttribute('data-countdown')) - Date.now()) / 1000);
      if (s <= 0) { el.textContent = 'El partido ya empezó'; return; }
      var d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60);
      el.textContent = 'Faltan ' + d + (d === 1 ? ' día, ' : ' días, ') + h + ' h y ' + m + ' min';
    });
  }
  if (countdowns.length) { tick(); window.setInterval(tick, 60000); }

  /* 9. Encuesta (resultados de ejemplo tras votar) ---------------------------- */
  $$('[data-poll]').forEach(function (form) {
    var error = $('[data-error]', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var choice = $('input:checked', form);
      error.hidden = !!choice;
      if (!choice) { $('input', form).focus(); return; }
      form.classList.add('is-voted');
      $$('.poll__result', form).forEach(function (r) {
        r.hidden = false;
        var bar = $('.poll__bar', r);
        bar.style.width = bar.getAttribute('data-pct') + '%';
      });
      $$('input', form).forEach(function (i) { i.disabled = true; });
      $('button[type="submit"]', form).hidden = true;
      $('[data-poll-msg]', form).textContent = 'Gracias por votar. Estos son los resultados hasta ahora (ejemplo).';
    });
  });

  /* 10. Boletín: validación sin rojo (borde en tinta + icono + texto) --------- */
  $$('[data-newsletter]').forEach(function (form) {
    var input = $('input[type="email"]', form);
    var error = $('[data-error]', form);
    var ok = $('[data-success]', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var valid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(input.value.trim());
      input.setAttribute('aria-invalid', String(!valid));
      error.hidden = valid;
      ok.hidden = !valid;
      if (!valid) { input.focus(); return; }
      form.reset();
    });
  });

  /* 10b. Formularios de demostración (participa): errores en tinta, sin rojo */
  $$('[data-validate]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var first = null;
      $$('[required]', form).forEach(function (input) {
        var ok = input.value.trim() !== '';
        input.setAttribute('aria-invalid', String(!ok));
        var err = document.getElementById(input.getAttribute('aria-describedby'));
        if (err) err.hidden = ok;
        if (!ok && !first) first = input;
      });
      var mail = $('[type="email"][required]', form);
      if (mail && !first && !mail.validity.valid) {
        first = mail;
        mail.setAttribute('aria-invalid', 'true');
        document.getElementById(mail.getAttribute('aria-describedby')).hidden = false;
      }
      var ok = $('[data-success]', form), fail = $('[data-fail]', form), btn = $('[type="submit"]', form);
      ok.hidden = true; fail.hidden = true;
      if (first) { first.focus(); return; }
      btn.disabled = true;
      fetch(form.getAttribute('action'), { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) { return r.json(); })
        .then(function (r) {
          if (r.success) { ok.hidden = false; form.reset(); return; }
          $('span', fail).textContent = r.data; fail.hidden = false;
        })
        .catch(function () { fail.hidden = false; })
        .then(function () { btn.disabled = false; });
    });
  });

  /* 11. Copiar enlace ---------------------------------------------------------- */
  $$('[data-copy]').forEach(function (btn) {
    var status = $('[data-copy-status]', btn.closest('[data-share]'));
    btn.addEventListener('click', function () {
      var done = function () { status.textContent = 'Enlace copiado'; };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(location.href).then(done, done);
      else done();
    });
  });

  /* 11b. Filtros que aún no existen (videos ?tema=, mercado ?equipo=): la página
         carga completa y lo dice, en lugar de fingir que filtró */
  $$('[data-filter-pending]').forEach(function (el) {
    el.hidden = !new URLSearchParams(location.search).get(el.getAttribute('data-filter-pending'));
  });

  /* 12. Chips de torneo (?t=): marca el activo y avisa que solo hay datos de Liga */
  var torneos = $('[data-torneos]');
  if (torneos) {
    var t = new URLSearchParams(location.search).get('t') || 'liga';
    $$('[data-torneo]', torneos).forEach(function (a) {
      if (a.getAttribute('data-torneo') === t) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
    });
    var aviso = $('[data-torneo-aviso]');
    if (aviso) aviso.hidden = t === 'liga';
  }

})();

/* Contenedores con scroll interno: deja a la vista la fila marcada (Junior en la clasificación) */
(function () {
  document.querySelectorAll('[data-scroll-a]').forEach(function (caja) {
    var fila = caja.querySelector(caja.getAttribute('data-scroll-a'));
    if (!fila) return;
    var cab = caja.querySelector('thead');
    caja.scrollTop = Math.max(0, fila.offsetTop - caja.clientHeight / 2 + fila.offsetHeight / 2 - (cab ? cab.offsetHeight : 0) / 2);
  });
})();

/* Junior FC · filtro de la plantilla por posición (botones con aria-pressed; las tarjetas llevan data-g) */
document.querySelectorAll('[data-jp-tabs]').forEach(function (tabs) {
  var lista = tabs.parentNode.querySelector('.jp-js, .mk-ms');
  if (!lista) return;
  tabs.addEventListener('click', function (ev) {
    var b = ev.target.closest('button');
    if (!b) return;
    tabs.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    lista.querySelectorAll('.jp-j, .mk-m').forEach(function (c) { c.hidden = b.dataset.g !== 'todos' && c.dataset.g !== b.dataset.g; });
  });
});

/* Videos · portada: «Reproducir» abre el último programa dentro de la tarjeta (youtube-nocookie); Esc o «Cerrar video» la restauran */
document.querySelectorAll('[data-vd-card]').forEach(function (c) {
  var play = c.querySelector('[data-vd-play]'), close = c.querySelector('[data-vd-close]'), stage = c.querySelector('.vd-card__stage');
  function open() {
    if (c.querySelector('.vd-card__vid')) return;
    var f = document.createElement('iframe');
    f.className = 'vd-card__vid';
    f.src = 'https://www.youtube-nocookie.com/embed/' + c.getAttribute('data-video') + '?autoplay=1&controls=1&playsinline=1&rel=0&iv_load_policy=3&hl=es';
    f.title = 'Video del último programa de Habla Deportes';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.setAttribute('allowfullscreen', '');
    stage.appendChild(f);
    c.classList.add('is-playing'); document.body.classList.add('is-playing'); close.hidden = false; close.focus();
  }
  function shut() {
    var f = c.querySelector('.vd-card__vid');
    if (f) f.remove();
    c.classList.remove('is-playing'); document.body.classList.remove('is-playing'); close.hidden = true; play.focus();
  }
  play.addEventListener('click', open);
  close.addEventListener('click', shut);
  c.querySelector('.vd-card__photo').addEventListener('click', open);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && c.classList.contains('is-playing')) shut(); });
});

/* Selección · partidos: carrusel en abanico. Cada partido dura 7 s; la barra de progreso del activo marca el tiempo y su fin
   (animationend) pasa al siguiente. Se detiene con el cursor, el foco o el botón de pausa y no avanza si el usuario pide
   menos movimiento. Cada cara compacta es un botón que selecciona ese partido. */
document.querySelectorAll('[data-sl-car]').forEach(function (car) {
  var items = Array.prototype.slice.call(car.querySelectorAll('.sl-c'));
  var pause = car.querySelector('[data-sl-pause]');
  var rm = window.matchMedia('(prefers-reduced-motion: reduce)');
  var cur = Math.max(0, items.findIndex(function (li) { return li.classList.contains('is-active'); }));
  var manual = rm.matches, hover = false;
  function sync() {
    if (manual || hover) car.setAttribute('data-pausa', ''); else car.removeAttribute('data-pausa');
    if (rm.matches) car.setAttribute('data-quieto', ''); else car.removeAttribute('data-quieto');
    pause.setAttribute('aria-pressed', manual ? 'true' : 'false');
    pause.querySelector('.visually-hidden').textContent = manual ? 'Reanudar el carrusel de partidos' : 'Pausar el carrusel de partidos';
    var use = pause.querySelector('use'); if (use) use.setAttribute('href', manual ? '#i-play-fill' : '#i-pause-fill');
  }
  function show(i) {
    cur = (i + items.length) % items.length;
    items.forEach(function (li, k) {
      li.classList.toggle('is-active', k === cur);
      li.querySelector('.sl-c__face').setAttribute('aria-expanded', k === cur ? 'true' : 'false');
    });
  }
  items.forEach(function (li, k) {
    li.querySelector('.sl-c__face').addEventListener('click', function () { show(k); });
    li.querySelector('.sl-c__bar').addEventListener('animationend', function () { if (!rm.matches) show(cur + 1); });
  });
  pause.addEventListener('click', function () { manual = !manual; sync(); });
  car.addEventListener('mouseenter', function () { hover = true; sync(); });
  car.addEventListener('mouseleave', function () { hover = false; sync(); });
  car.addEventListener('focusin', function () { hover = true; sync(); });
  car.addEventListener('focusout', function () { hover = false; sync(); });
  sync();
});

