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
  /* 5. Banner de partidos: rota cada 8 s; pausa con hover, foco o botón; no rota
        con movimiento reducido. Anuncia el cambio solo si lo pide el usuario. */
  $$('[data-carousel]').forEach(function (root) {
    var slides = $$('[data-slide]', root);
    var dots = $$('[data-goto]', root);
    var live = $('[data-slides]', root);
    var pauseBtn = $('[data-pause]', root);
    var pauseLabel = $('[data-pause-label]', root);
    var current = 0, timer = null, userPaused = false, hover = false, focused = false;
    var interval = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--rotate-interval')) * 1000 || 8000;

    function show(i, byUser) {
      i = (i + slides.length) % slides.length;
      if (i === current) return;
      live.setAttribute('aria-live', byUser ? 'polite' : 'off');
      slides[current].hidden = true;
      slides[current].classList.remove('is-entering');
      slides[i].hidden = false;
      slides[i].classList.add('is-entering');
      dots[current].removeAttribute('aria-current');
      dots[i].setAttribute('aria-current', 'true');
      current = i;
    }
    function running() { return !userPaused && !hover && !focused && !reduce.matches; }
    function schedule() {
      window.clearInterval(timer);
      if (running()) timer = window.setInterval(function () { show(current + 1, false); }, interval);
    }
    $('[data-prev]', root).addEventListener('click', function () { show(current - 1, true); });
    $('[data-next]', root).addEventListener('click', function () { show(current + 1, true); });
    dots.forEach(function (d, i) { d.addEventListener('click', function () { show(i, true); }); });
    pauseBtn.addEventListener('click', function () {
      userPaused = !userPaused;
      pauseBtn.setAttribute('aria-pressed', String(userPaused));
      pauseLabel.textContent = userPaused ? 'Reanudar la rotación' : 'Pausar la rotación';
      schedule();
    });
    root.addEventListener('mouseenter', function () { hover = true; schedule(); });
    root.addEventListener('mouseleave', function () { hover = false; schedule(); });
    root.addEventListener('focusin', function () { focused = true; schedule(); });
    root.addEventListener('focusout', function (e) {
      if (!root.contains(e.relatedTarget)) { focused = false; schedule(); }
    });
    var syncMotion = function () { pauseBtn.hidden = reduce.matches; schedule(); };
    if (reduce.addEventListener) reduce.addEventListener('change', syncMotion);
    syncMotion();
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

  /* 8. Reproductor de la portada (M1): «Ver el programa» (o la foto) abre el video sobre la portada, con los controles de YouTube
        y sonido (lo pide el clic). Transmisión en vivo cuando el programa está al aire (data-aire, §7); si no, el último programa.
        «Cerrar video» o Esc lo cierran y devuelven el foco al botón. En file:// (YouTube no incrusta sin origen) o con ahorro
        de datos no se intercepta: el botón es un enlace a la página del video. */
  var heroPlayer = $('[data-hero-player]');
  var heroConn = navigator.connection || {};
  if (heroPlayer && location.protocol !== 'file:' && !heroConn.saveData) {
    var heroLive = html.getAttribute('data-aire') === 'si';
    var heroBtn = $('[data-hero-play]', heroPlayer), heroClose = $('[data-hero-close]', heroPlayer), heroStage = $('.ho__stage', heroPlayer);
    if (heroLive) $('[data-hero-txt]', heroPlayer).textContent = 'Ver en vivo';
    /* En móvil el bloque cambia de alto al abrir o cerrar: se anima el alto (en desktop mide lo mismo y solo se funden foto y video) */
    var heroCambia = function (cambio) {
      var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (reduce || window.innerWidth >= 900) { cambio(); return; }
      var h0 = heroPlayer.offsetHeight;
      cambio();
      var h1 = heroPlayer.offsetHeight;
      if (h0 === h1) return;
      var fin = function () { heroPlayer.style.cssText = ''; };
      heroPlayer.style.cssText = 'height:' + h0 + 'px;overflow:hidden;min-height:0;transition:height .5s cubic-bezier(.22,.61,.36,1)';
      heroPlayer.getBoundingClientRect();
      heroPlayer.style.height = h1 + 'px';
      heroPlayer.addEventListener('transitionend', function te(e) { if (e.propertyName === 'height') { heroPlayer.removeEventListener('transitionend', te); fin(); } });
      setTimeout(fin, 700);
    };
    var heroOpen = function (ev) {
      if (ev) ev.preventDefault();
      if ($('.ho__vid', heroStage)) return;
      var q = 'autoplay=1&controls=1&playsinline=1&rel=0&iv_load_policy=3&hl=es';
      var base = 'https://www.youtube-nocookie.com/embed/';
      var f = document.createElement('iframe');
      f.className = 'ho__vid';
      f.src = heroLive ? base + 'live_stream?channel=' + heroPlayer.getAttribute('data-channel') + '&' + q : base + heroPlayer.getAttribute('data-video') + '?' + q;
      f.title = heroLive ? 'Habla Deportes en vivo' : 'Video del último programa de Habla Deportes';
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.setAttribute('allowfullscreen', '');
      f.addEventListener('load', function () { f.classList.add('is-ready'); });
      setTimeout(function () { f.classList.add('is-ready'); }, 1500);
      heroStage.appendChild(f);
      heroClose.hidden = false;
      heroCambia(function () { heroPlayer.classList.add('is-playing'); document.body.classList.add('is-playing'); });
      heroClose.focus({ preventScroll: true });
    };
    var heroShut = function () {
      var f = $('.ho__vid', heroStage);
      if (f) { f.classList.remove('is-ready'); setTimeout(function () { f.remove(); }, 300); }
      heroCambia(function () { heroPlayer.classList.remove('is-playing'); document.body.classList.remove('is-playing'); });
      heroClose.hidden = true; heroBtn.focus({ preventScroll: true });
    };
    heroBtn.addEventListener('click', heroOpen);
    $('[data-hero-photo]', heroPlayer).addEventListener('click', heroOpen);
    heroClose.addEventListener('click', heroShut);
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && heroPlayer.classList.contains('is-playing')) heroShut(); });
  }

  /* 8b. Carrusel de la portada: el programa y tres noticias. Avanza solo cada 7 s y se detiene mientras el cursor o el foco están
         encima, el video suena, la pestaña no se ve o el bloque queda fuera de pantalla. Con «reducir movimiento» no avanza solo.
         Flechas, puntos y deslizar con el dedo lo mueven a mano. Las diapositivas inactivas van con inert. */
  var car = $('[data-ho-car]');
  if (car) {
    var cSlides = $$('[data-ho-slide]', car), cDots = $$('[data-ho-dot]', car), cIdx = 0, cTimer = null, cHold = {};
    var cReduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var cMs = 7000;
    car.style.setProperty('--ho-ms', cMs + 'ms');
    var cGo = function (n) {
      n = (n + cSlides.length) % cSlides.length;
      if (n === cIdx) return;
      var antes = cSlides[cIdx], ahora = cSlides[n];
      antes.classList.remove('is-active'); antes.setAttribute('inert', '');
      ahora.classList.add('is-active'); ahora.removeAttribute('inert');
      cDots.forEach(function (d, i) { d.classList.toggle('is-active', i === n); if (i === n) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
      cIdx = n;
      cArranca();
    };
    var cSuspendido = function () { return cReduce || Object.keys(cHold).some(function (k) { return cHold[k]; }) || document.body.classList.contains('is-playing'); };
    var cArranca = function () {
      clearTimeout(cTimer);
      car.classList.remove('is-run');
      if (cSuspendido()) { car.classList.add('is-hold'); return; }
      car.classList.remove('is-hold');
      void car.offsetWidth;
      car.classList.add('is-run');
      cTimer = setTimeout(function () { cGo(cIdx + 1); }, cMs);
    };
    var cPausa = function (k, v) { var antes = cSuspendido(); cHold[k] = v; if (antes !== cSuspendido() || !v) cArranca(); };
    $('[data-ho-prev]', car).addEventListener('click', function () { cGo(cIdx - 1); });
    $('[data-ho-next]', car).addEventListener('click', function () { cGo(cIdx + 1); });
    cDots.forEach(function (d) { d.addEventListener('click', function () { cGo(+d.getAttribute('data-ho-dot')); }); });
    var cSlidesBox = $('.ho__slides', car);
    cSlidesBox.addEventListener('mouseenter', function () { cPausa('mouse', true); });
    cSlidesBox.addEventListener('mouseleave', function () { cPausa('mouse', false); });
    car.addEventListener('focusin', function () { cPausa('foco', true); });
    car.addEventListener('focusout', function (ev) { if (!car.contains(ev.relatedTarget)) cPausa('foco', false); });
    document.addEventListener('visibilitychange', function () { cPausa('oculta', document.hidden); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { cPausa('fuera', !en[0].isIntersecting); }, { threshold: .35 }).observe(car);
    new MutationObserver(function () { cArranca(); }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    var cX = 0, cY = 0;
    cSlidesBox.addEventListener('touchstart', function (ev) { cX = ev.touches[0].clientX; cY = ev.touches[0].clientY; }, { passive: true });
    cSlidesBox.addEventListener('touchend', function (ev) {
      var dx = ev.changedTouches[0].clientX - cX, dy = ev.changedTouches[0].clientY - cY;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5 && !document.body.classList.contains('is-playing')) cGo(cIdx + (dx < 0 ? 1 : -1));
    }, { passive: true });
    cArranca();
  }

  /* Tira de partidos de la portada: las flechas desplazan la fila y se apagan en los extremos */
  $$('[data-tira]').forEach(function (tira) {
    var lista = $('[data-tira-list]', tira);
    var flechas = $$('[data-tira-dir]', tira);
    var estado = function () {
      flechas.forEach(function (b) {
        var d = Number(b.getAttribute('data-tira-dir'));
        b.disabled = d < 0 ? lista.scrollLeft <= 2 : lista.scrollLeft + lista.clientWidth >= lista.scrollWidth - 2;
      });
    };
    flechas.forEach(function (b) {
      b.addEventListener('click', function () {
        var paso = (lista.firstElementChild ? lista.firstElementChild.getBoundingClientRect().width : 180) + 16;
        lista.scrollBy({ left: Number(b.getAttribute('data-tira-dir')) * paso * 2, behavior: reduce.matches ? 'auto' : 'smooth' });
      });
    });
    lista.addEventListener('scroll', estado, { passive: true });
    window.addEventListener('resize', estado);
    estado();
  });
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
