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

  /* 1. Cabecera: barra única fija que se encoge al bajar 16 px (72 a 52 en escritorio,
        56 a 48 en móvil). No se esconde al bajar ni reaparece al subir (08 §2.5). */
  var header = $('[data-header]');
  if (header) {
    var ticking = false;
    var update = function () {
      header.classList.toggle('is-compact', window.scrollY > 16);
      ticking = false;
    };
    window.addEventListener('scroll', function () {
      if (!ticking) { window.requestAnimationFrame(update); ticking = true; }
    }, { passive: true });
    update();
  }

  /* 2. Megamenú: SOLO hover en escritorio con puntero fino (decisión del dueño).
        No abre con clic ni con teclado; cada ítem es un enlace real a su hub.
        Intención: abre tras 250 ms quieto; con un panel abierto cambia al
        instante en horizontal; si el puntero BAJA en diagonal hacia el panel
        cruzando otro ítem, no cambia salvo que se quede 80 ms quieto (zona
        segura). Ítem + panel son una sola región: cierra 400 ms después de
        salir. El panel cuelga de la barra sin hueco: ese es el puente invisible.
        Esc, Tab, scroll > 8 px, clic, perder el foco de la ventana o dejar de
        ser escritorio: cierre inmediato. Tiempos: tokens --mega-* (tokens.css). */
  var megaMQ = window.matchMedia('(min-width: 1024px) and (hover: hover) and (pointer: fine)');
  var megaNav = $('[data-mega]');
  var closeMega = function () {};
  if (megaNav) {
    var rootStyle = getComputedStyle(document.documentElement);
    var ms = function (name, fallback) {
      var v = rootStyle.getPropertyValue(name).trim();
      var n = parseFloat(v);
      if (isNaN(n)) return fallback;
      return /ms$/.test(v) ? n : n * 1000;
    };
    var T = {
      open: ms('--mega-open-delay', 250), swap: ms('--mega-switch-delay', 0),
      aim: ms('--mega-aim-rest', 80), close: ms('--mega-close-delay', 400)
    };
    var scrim = $('[data-mega-scrim]');
    var items = $$('[data-mega-item]', megaNav);
    var current = null, openT = 0, closeT = 0, aimT = 0, moved = false, eagerDone = false, scrollAt = 0;
    var pts = [];
    var clearTimers = function () {
      window.clearTimeout(openT); window.clearTimeout(closeT); window.clearTimeout(aimT);
      openT = closeT = aimT = 0;
    };
    var openMega = function (item) {
      clearTimers();
      if (current === item) return;
      if (current) {
        // Cambio de panel: sin animar el panel, solo se funde el contenido
        megaNav.classList.add('is-switching');
        current.classList.remove('is-open', 'is-swapped');
        item.classList.add('is-open', 'is-swapped');
        void megaNav.offsetWidth;
        megaNav.classList.remove('is-switching');
      } else {
        item.classList.add('is-open');
        scrollAt = window.scrollY;
      }
      current = item;
      if (scrim) scrim.classList.add('is-visible');
    };
    closeMega = function () {
      clearTimers();
      if (!current) return;
      current.classList.remove('is-open', 'is-swapped');
      current = null;
      if (scrim) scrim.classList.remove('is-visible');
    };
    // El puntero baja hacia el panel: dy > 0 y |dy| >= |dx| entre el más antiguo de los 3
    // últimos movimientos recientes (150 ms; si no hay, el último) y la posición actual
    var aimingDown = function (e) {
      var now = e.timeStamp;
      var recent = pts.filter(function (p) { return now - p.t <= 150; });
      var a = recent[0] || pts[pts.length - 1];
      if (!a) return false;
      var dx = e.clientX - a.x, dy = e.clientY - a.y;
      return dy > 0 && Math.abs(dy) >= Math.abs(dx);
    };
    // Imágenes del panel: pasan a carga inmediata con el primer hover de la barra
    var eager = function () {
      if (eagerDone) return;
      eagerDone = true;
      $$('.mega img[loading="lazy"]', megaNav).forEach(function (im) { im.loading = 'eager'; });
    };
    document.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      moved = true; // si la página carga con el puntero encima, nada abre hasta moverlo
      pts.push({ x: e.clientX, y: e.clientY, t: e.timeStamp });
      if (pts.length > 3) pts.shift();
    }, { passive: true });
    items.forEach(function (item) {
      item.addEventListener('pointerenter', function (e) {
        if (e.pointerType !== 'mouse' || !megaMQ.matches || !moved) return;
        eager();
        window.clearTimeout(closeT); closeT = 0;
        if (current === item) { window.clearTimeout(aimT); aimT = 0; return; }
        window.clearTimeout(openT); window.clearTimeout(aimT);
        if (!current) {
          openT = window.setTimeout(function () { openMega(item); }, T.open);
        } else if (aimingDown(e)) {
          aimT = window.setTimeout(function () { openMega(item); }, T.aim);
        } else if (T.swap > 0) {
          openT = window.setTimeout(function () { openMega(item); }, T.swap);
        } else {
          openMega(item);
        }
      });
      item.addEventListener('pointermove', function (e) {
        // Zona segura: solo cambia si el puntero se queda quieto 80 ms sobre el otro ítem
        if (e.pointerType !== 'mouse' || !aimT || current === item) return;
        window.clearTimeout(aimT);
        aimT = window.setTimeout(function () { openMega(item); }, T.aim);
      });
      item.addEventListener('pointerleave', function (e) {
        if (e.pointerType !== 'mouse') return;
        window.clearTimeout(openT); window.clearTimeout(aimT); openT = aimT = 0;
        if (current) {
          window.clearTimeout(closeT);
          closeT = window.setTimeout(closeMega, T.close);
        }
      });
    });
    megaNav.addEventListener('click', function (e) { if (e.target.closest('a')) closeMega(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' || e.key === 'Tab') closeMega(); // el teclado nunca deja un panel abierto
    });
    window.addEventListener('scroll', function () {
      if (current && Math.abs(window.scrollY - scrollAt) > 8) closeMega();
    }, { passive: true });
    window.addEventListener('blur', function () { closeMega(); });
    if (megaMQ.addEventListener) megaMQ.addEventListener('change', function () { closeMega(); });
  }

  /* 3. Buscador (opción B: campo con línea inferior) y hoja del menú móvil ------
     Escritorio: el campo siempre está visible. Móvil: la lupa abre el campo, que
     reemplaza al logo; Esc o la flecha lo cierran y devuelven el foco a la lupa.
     El atajo «/» enfoca el campo desde cualquier página (salvo escribiendo en un campo). */
  var setMenu = null;
  var masthead = $('[data-masthead]');
  var searchBtn = $('[data-search-toggle]');
  var searchForm = $('[data-search]');
  var searchInput = $('#q');
  var setSearch = null;
  if (masthead && searchBtn && searchForm && searchInput) {
    setSearch = function (open) {
      masthead.classList.toggle('is-searching', open);
      searchBtn.setAttribute('aria-expanded', String(open));
      if (open) {
        if (setMenu) setMenu(false);
        closeMega();
        searchInput.focus();
      }
    };
    searchBtn.addEventListener('click', function () { setSearch(!masthead.classList.contains('is-searching')); });
    var closeSearch = $('[data-search-close]');
    if (closeSearch) closeSearch.addEventListener('click', function () { setSearch(false); searchBtn.focus(); });
    searchForm.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        setSearch(false);
        if (getComputedStyle(searchBtn).display !== 'none') searchBtn.focus(); else searchInput.blur();
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey) return;
      var t = e.target, tag = t && t.tagName;
      if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (t && t.isContentEditable)) return;
      e.preventDefault();
      if (getComputedStyle(searchBtn).display !== 'none') setSearch(true); else searchInput.focus();
    });
  }

  /* Hoja del menú (< 1024 y pantallas sin hover): pantalla completa entre la
     cabecera y la barra inferior. Foco atrapado (botón «Cerrar» + hoja), Esc
     cierra y devuelve el foco al botón, la página de fondo no se desplaza. */
  var menuToggles = $$('[data-menu-toggle]');  // «Menú» de la cabecera y «Más» de la barra inferior
  var menuBtn = $('.site-header [data-menu-toggle]');
  var sheet = $('[data-menu]');
  if (menuBtn && sheet) {
    var word = $('[data-menu-word]', menuBtn);
    var label = $('[data-menu-label]', menuBtn);
    var closingT = 0;
    var opener = menuBtn;
    sheet.setAttribute('tabindex', '-1');
    var isOpen = function () { return menuBtn.getAttribute('aria-expanded') === 'true'; };
    var focusables = function () {
      return menuToggles.concat($$('a[href], button:not([disabled]), input, select, textarea', sheet)).filter(function (el) {
        return el.getClientRects().length > 0;
      });
    };
    setMenu = function (open, restoreFocus) {
      window.clearTimeout(closingT);
      menuToggles.forEach(function (t) { t.setAttribute('aria-expanded', String(open)); });
      if (word) word.textContent = open ? 'Cerrar' : 'Menú';
      if (label) label.textContent = open ? 'Cerrar el menú' : 'Abrir el menú';
      document.documentElement.classList.toggle('is-menu-open', open);
      if (open) {
        if (setSearch) setSearch(false);
        closeMega();
        sheet.style.setProperty('--sheet-top', Math.max(0, Math.round(header.getBoundingClientRect().bottom)) + 'px');
        sheet.classList.remove('is-closing');
        sheet.hidden = false;
        sheet.scrollTop = 0;
        sheet.focus({ preventScroll: true });
      } else if (!sheet.hidden) {
        sheet.classList.add('is-closing');
        var d = parseFloat(getComputedStyle(sheet).animationDuration) * 1000 || 0;
        closingT = window.setTimeout(function () { sheet.hidden = true; sheet.classList.remove('is-closing'); }, d);
        if (restoreFocus) opener.focus();
      }
    };
    menuToggles.forEach(function (t) {
      t.addEventListener('click', function () { opener = t; setMenu(!isOpen(), false); });
    });
    document.addEventListener('keydown', function (e) {
      if (!isOpen()) return;
      if (e.key === 'Escape') { e.preventDefault(); setMenu(false, true); return; }
      if (e.key !== 'Tab') return;
      var list = focusables();
      var i = list.indexOf(document.activeElement);
      if (e.shiftKey && i <= 0) { e.preventDefault(); list[list.length - 1].focus(); }
      else if (!e.shiftKey && (i === -1 || i === list.length - 1)) { e.preventDefault(); list[0].focus(); }
    });
    sheet.addEventListener('click', function (e) {
      var a = e.target.closest('a[href]');
      if (a && a.getAttribute('href').charAt(0) === '#') setMenu(false, false); // ancla en la misma página
    });
    if (megaMQ.addEventListener) megaMQ.addEventListener('change', function (m) { if (m.matches && isOpen()) setMenu(false, false); });

    // Acordeón: uno abierto a la vez; por defecto, el de la sección actual (lo marca el HTML)
    var toggles = $$('[data-accordion]', sheet);
    toggles.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var willOpen = btn.getAttribute('aria-expanded') !== 'true';
        toggles.forEach(function (b) {
          var on = b === btn && willOpen;
          b.setAttribute('aria-expanded', String(on));
          document.getElementById(b.getAttribute('aria-controls')).hidden = !on;
        });
      });
    });
  }

  /* Barra inferior: «Inicio» estando en la portada sube al principio */
  var homeTab = $('.bottom-nav__link[href="index.html"][aria-current="page"]');
  if (homeTab) {
    homeTab.addEventListener('click', function (e) {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: reduce.matches ? 'auto' : 'smooth' });
    });
  }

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

})();

/* Marquesina de aliados del pie: botón Pausar/Reanudar (la animación ya se detiene con el cursor, el foco y prefers-reduced-motion) */
(function () {
  document.querySelectorAll('[data-mq]').forEach(function (m) {
    var b = m.querySelector('[data-mq-btn]');
    if (!b) return;
    b.addEventListener('click', function () {
      var p = m.classList.toggle('is-paused');
      b.setAttribute('aria-pressed', p ? 'true' : 'false');
      m.querySelector('[data-mq-txt]').textContent = p ? 'Reanudar' : 'Pausar';
    });
  });
})();
