#!/usr/bin/env python3
"""Apertura de la Home inspirada en la portada de Netflix: html/nueva/opciones/apertura-netflix.html

Lo que se toma de Netflix: el menú sin fondo sobre la página oscura, la portada como una tarjeta grande de esquinas
redondeadas dentro de los márgenes (no a sangre), la foto a la derecha disuelta en oscuro hacia la izquierda, el título
a la izquierda con una línea de ficha (tipo · programa · estado), una descripción corta, el par de botones «Reproducir»
(claro) y «Más info» (oscuro), las insignias abajo a la derecha y, debajo, una fila de «miniaturas» que se desliza
(aquí, los partidos de la Fecha 19).

Excepción a revisar: la disolución de la foto es un degradado de máscara (el sistema de la casa los prohíbe).
La descripción es un texto de ejemplo armado con la escaleta de la Home. Datos de partidos: los de la Home vigente.
No toca la Home ni los CSS compartidos. No hace commit.
Uso: python3 propuesta/nueva/portada-opciones/gen_apertura_netflix.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_apertura as G  # noqa: E402
import gen_apertura4 as G4  # noqa: E402
from gen_apertura import NUEVA, PARTIDOS, SRC, titular  # noqa: E402

PLAY = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-play-fill"></use></svg>'
UP = '<svg class="icon icon--sm" aria-hidden="true" focusable="false"><use href="#i-arrow-up-right"></use></svg>'
X = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-x"></use></svg>'
JR = next(p for p in PARTIDOS if p["junior"])
(_, n1, g1), (_, n2, g2) = JR["filas"][0], JR["filas"][1]


def cuerpo():
    tiles = "".join(G4.partido(p) for p in PARTIDOS)
    arrow = lambda d, i, t: (f'<button class="d-arrow" type="button" data-d-dir="{d}"><svg class="icon" aria-hidden="true" focusable="false">'
                             f'<use href="#i-caret-{i}"></use></svg><span class="visually-hidden">{t}</span></button>')
    return f'''<section class="hm-blk nf" style="--hm-bg:var(--pk-marino)" aria-labelledby="hero-title"><div class="container">
<article class="nf__card" data-nf data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA">
<div class="nf__stage"><div class="nf__photo"><img src="assets/img/js-2.webp" alt="{G.POSTER_ALT}" width="1719" height="915" style="--focus:45% 30%" fetchpriority="high" decoding="async"></div>
<button class="btn btn--secondary nf__close" type="button" data-nf-close hidden>{X}Cerrar video</button></div>
<div class="nf__copy">{titular("h2")}
<p class="nf__meta"><span>Video</span><span>El show de las mañanas</span><span>Último programa</span></p>
<p class="nf__desc">Con Juan Salvador Bárcena: lo que pasó anoche y lo que se juega hoy.</p>
<div class="nf__acts"><button class="btn btn--secondary btn--lg nf__play" type="button" data-nf-play>{PLAY}<span data-nf-txt>Reproducir</span></button>
<a class="btn btn--primary btn--lg nf__more" href="video.html">Ver en YouTube{UP}</a></div></div>
<ul class="nf__badges" role="list"><li class="nf__chip">Último programa</li><li><a class="nf__chip nf__chip--l" href="partido.html">{n1} {g1}–{g2} {n2}</a></li></ul>
</article>
<section class="nf__row" aria-labelledby="d-bt"><div class="nf__rh"><h2 id="d-bt">Fecha 19<small>Liga BetPlay</small></h2><div class="nf__ctl"><a class="nf__all" href="datos.html#hoy">Todos los partidos</a>
{arrow(-1, "left", "Partidos anteriores")}{arrow(1, "right", "Partidos siguientes")}</div></div>
<ol class="nf__l" role="list" data-d-track>{tiles}</ol></section></div></section>'''


CSS = G4.CSS + """
.d-band { display: none; }
.nf { padding: 88px 0 0; }
.nf__card { position: relative; display: grid; align-content: end; min-height: calc(min(112vw, 620px) + 170px); border-radius: var(--radius-card); background: var(--brand-900); overflow: hidden; }
.nf__stage { position: absolute; inset: 0; }
.nf__photo { position: absolute; inset: 0 0 auto 0; height: min(112vw, 620px); overflow: hidden; cursor: pointer; -webkit-mask-image: linear-gradient(to top, transparent 0, #000 55%); mask-image: linear-gradient(to top, transparent 0, #000 55%); }
.nf__photo img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 36% 20%); }
.nf__vid { position: absolute; inset: 0; z-index: 2; width: 100%; height: 100%; border: 0; background: var(--pk-hondo); }
.nf__close { position: absolute; z-index: 3; right: var(--space-2); bottom: var(--space-2); }
.nf__card.is-playing .nf__photo { display: none; }
.nf__card.is-playing { min-height: 0; }
.nf__card.is-playing .nf__stage { position: relative; aspect-ratio: 16 / 9; }
.nf__copy { position: relative; z-index: 1; display: grid; gap: var(--space-2); justify-items: start; padding: 0 var(--space-3) var(--space-2); }
.nf .hm-hero__h { font-size: clamp(2.75rem, 1rem + 6vw, 4.5rem); max-width: 12ch; }
.nf__meta { display: flex; flex-wrap: wrap; gap: 4px 12px; margin: 0; padding: 0; color: var(--white); font-size: var(--fs-body); }
.nf__meta span:nth-child(2) { display: none; }
.nf__meta span + span::before { content: "·"; margin-right: 12px; color: var(--brand-300); }
.nf__desc { margin: 0; max-width: 46ch; color: var(--white); font-size: 1.125rem; line-height: 1.45; }
.nf__acts { display: flex; flex-wrap: wrap; gap: var(--space-2); width: 100%; }
.nf__acts .btn { flex: 1 1 100%; }
.nf__badges { display: flex; flex-wrap: wrap; gap: var(--space-1); margin: 0; padding: 0 var(--space-3) var(--space-3); list-style: none; }
.nf__chip { display: inline-flex; align-items: center; min-height: 44px; padding: 0 16px; border-radius: var(--radius-round); background: var(--brand-800); color: var(--white); font-size: var(--fs-meta); text-decoration: none; }
.nf__chip--l:hover { background: var(--brand-600); }
.nf__card.is-playing :is(.nf__copy, .nf__badges) { display: none; }
.nf__row { padding-block: var(--space-6) var(--space-8); }
.nf__rh { display: flex; align-items: center; justify-content: space-between; gap: var(--space-3); margin-bottom: var(--space-2); }
.nf__rh h2 { white-space: nowrap; font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.5rem; line-height: 1.1; color: var(--white); }
.nf__rh small { display: block; margin-left: 0; font-family: var(--font-body); font-size: var(--fs-meta); color: var(--brand-300); }
.nf__ctl { display: flex; align-items: center; gap: var(--space-1); }
.nf__all { white-space: nowrap; color: var(--white); font-size: var(--fs-meta); text-decoration: underline; text-underline-offset: .2em; padding-block: 12px; margin-right: var(--space-1); }
.nf__ctl .d-arrow { display: none; }
.nf__l { display: flex; gap: 12px; margin: 0; padding: 0; list-style: none; overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none; }
.nf__l::-webkit-scrollbar { display: none; }
.nf__l .d-i::before { display: none; }
.nf__l .d-m { min-width: 232px; padding: 16px 20px; border-radius: var(--radius-media); background: var(--brand-800); }
.nf__l .d-m:hover { background: var(--brand-700); }
.nf__l .is-junior .d-m::after { display: none; }
.nf__l .is-junior .d-m { background: var(--brand-700); }
.nf-page .site-header .masthead__inner { background: transparent; }
.nf-page .site-header.is-compact .masthead__inner, .nf-page.is-playing .site-header .masthead__inner { background: var(--brand-800); }
@media (min-width: 600px) { .nf__acts .btn { flex: none; } .nf__meta span:nth-child(2) { display: inline; } }
@media (min-width: 900px) {
  .nf__card { height: clamp(540px, calc(100svh - 230px), 700px); min-height: 0; }
  .nf__card.is-playing { min-height: clamp(540px, calc(100svh - 230px), 700px); }
  .nf__photo { inset: 0 0 0 auto; height: auto; width: 72%; object-position: 45% 30%; -webkit-mask-image: linear-gradient(to right, transparent 0, #000 45%); mask-image: linear-gradient(to right, transparent 0, #000 45%); }
  .nf__card.is-playing .nf__stage { position: absolute; aspect-ratio: auto; }
  .nf__close { top: var(--space-3); right: var(--space-3); bottom: auto; }
  .nf__copy { padding: var(--space-6) var(--space-6) var(--space-6); max-width: 56%; }
  .nf .hm-hero__h { font-size: clamp(2.75rem, 1rem + 5vw, 5.5rem); }
  .nf__badges { position: absolute; right: var(--space-5); bottom: var(--space-5); padding: 0; z-index: 1; }
  .nf__ctl .d-arrow { display: grid; }
}
"""

SCRIPT = G4.SCRIPT + """<script>
(function () {
  var c = document.querySelector('[data-nf]'); if (!c) return;
  var play = c.querySelector('[data-nf-play]'), close = c.querySelector('[data-nf-close]'), txt = c.querySelector('[data-nf-txt]');
  var live = document.documentElement.getAttribute('data-aire') === 'si';
  if (live) txt.textContent = 'Ver en vivo';
  function open() {
    if (c.querySelector('.nf__vid')) return;
    var f = document.createElement('iframe'), q = 'autoplay=1&controls=1&playsinline=1&rel=0&iv_load_policy=3&hl=es', b = 'https://www.youtube-nocookie.com/embed/';
    f.className = 'nf__vid';
    f.src = live ? b + 'live_stream?channel=' + c.getAttribute('data-channel') + '&' + q : b + c.getAttribute('data-video') + '?' + q;
    f.title = live ? 'Habla Deportes en vivo' : 'Video del último programa de Habla Deportes';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.setAttribute('allowfullscreen', '');
    c.querySelector('.nf__stage').appendChild(f);
    c.classList.add('is-playing'); document.body.classList.add('is-playing'); close.hidden = false; close.focus();
  }
  function shut() {
    var f = c.querySelector('.nf__vid'); if (f) f.remove();
    c.classList.remove('is-playing'); document.body.classList.remove('is-playing'); close.hidden = true; play.focus();
  }
  play.addEventListener('click', open); close.addEventListener('click', shut);
  c.querySelector('.nf__photo').addEventListener('click', open);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && c.classList.contains('is-playing')) shut(); });
})();
</script>
"""


def build():
    i0 = SRC.index('<section class="hm-blk hm-hero"')
    i1 = SRC.index("<!-- Papel · Tira")
    page = SRC[:i0] + cuerpo() + "\n\n" + SRC[i1:]
    page = page.replace("<body>", '<body class="ap-page d-page nf-page">', 1)
    page = re.sub(r"<title>.*?</title>", "<title>Apertura Netflix (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = page.replace("</body>", SCRIPT + "</body>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / "apertura-netflix.html").write_text(page, encoding="utf-8")
    print("ok apertura-netflix")


if __name__ == "__main__":
    build()
