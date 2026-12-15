#!/usr/bin/env python3
"""Apertura de la Home, ronda 3: 4 direcciones fieles al principio de Diario Deportes: html/nueva/opciones/apertura-4a..4d.html

Lo que se toma de Diario Deportes: la franja de marcadores como banda propia bajo la cabecera (celda de rótulo «Fecha 19 ·
Liga BetPlay» con borde en diagonal, partidos con escudo + sigla + marcador grande + estado, flechas), y una portada de foto
a todo el ancho donde la foto se disuelve en el marino y el titular enorme va sobre fondo limpio, sin placas ni cajas.

EXCEPCIÓN A REVISAR: la disolución de la foto en el marino es un degradado de máscara (mask-image). El sistema de la casa
prohíbe degradados; aquí se usa solo para esta pieza, porque es el recurso que hace «profesional» a la portada de referencia.

  4a «Fiel»      marcadores arriba; foto a la derecha disuelta a la izquierda; titular abajo a la izquierda.
  4b «Centrada»  foto a todo el ancho disuelta hacia abajo; titular centrado; marcadores como pie de la portada.
  4c «Parrilla»  como 4a, más tres titulares de las últimas noticias como pie de la portada (categoría + titular).
  4d «Espejo»    foto a la izquierda disuelta hacia la derecha; titular a la derecha; marcadores arriba.

Siglas: tres letras, como en la referencia; el nombre completo va en el texto para lectores de pantalla.
Datos: de la Home vigente. No toca la Home ni los CSS compartidos. No hace commit.
Uso: python3 propuesta/nueva/portada-opciones/gen_apertura4.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_apertura as G  # noqa: E402
from gen_apertura import NUEVA, PARTIDOS, SRC, SLASH, boton, titular  # noqa: E402

SIGLAS = {"Pasto": "PAS", "Junior": "JUN", "Llaneros": "LLA", "Boyacá Chicó": "BOY", "Int. de Bogotá": "INT", "Santa Fe": "SFE",
          "Nacional": "NAC", "Once Caldas": "ONC", "Águilas D.": "AGU", "Medellín": "DIM", "Cúcuta": "CUC", "Jaguares": "JAG",
          "Bucaramanga": "BUC", "Fortaleza": "FOR", "Alianza": "ALI", "América": "AME", "Cali": "CAL", "Pereira": "PER",
          "Tolima": "TOL", "Millonarios": "MIL"}
ALT_JS1 = "Juan Salvador Bárcena, con las manos juntas frente al rostro, ante el micrófono de Habla Deportes"
NOTICIAS = re.findall(r'<p class="hm-cromo__cat">([^<]*)</p><h3 class="hm-cromo__t"><a class="hm-stretch" href="([^"]*)">([^<]*)</a>', SRC)[:3]


def sigla(n):
    return SIGLAS.get(n, n[:3].upper())


def partido(p):
    (c1, n1, g1), (c2, n2, g2) = p["filas"][0], p["filas"][1]
    sr = f'{n1} {g1}, {n2} {g2}, {p["estado"].lower()}, {p["cuando"]}.'
    img = lambda c: f'<img src="assets/img/{Path(c).name}" alt="" width="32" height="32" loading="lazy">'
    return (f'<li class="d-i{" is-junior" if p["junior"] else ""}"><a class="d-m" href="{p["href"]}"><span class="visually-hidden">{sr}</span>'
            f'<span class="d-m__r" aria-hidden="true">{img(c1)}<span class="d-m__c">{sigla(n1)}</span>'
            f'<span class="d-m__s">{g1}<i></i>{g2}</span><span class="d-m__c">{sigla(n2)}</span>{img(c2)}</span>'
            f'<span class="d-m__e" aria-hidden="true">{p["estado"]}</span></a></li>')


def banda(cls=""):
    flecha = lambda d, i, t: (f'<button class="d-arrow" type="button" data-d-dir="{d}"><svg class="icon" aria-hidden="true" focusable="false">'
                              f'<use href="#i-caret-{i}"></use></svg><span class="visually-hidden">{t}</span></button>')
    return (f'<section class="d-band {cls}" aria-labelledby="d-bt"><div class="d-band__in"><div class="d-band__lab"><h2 id="d-bt">Fecha 19</h2>'
            f'<p>Liga BetPlay</p></div><ol class="d-band__l" role="list" data-d-track>{"".join(partido(p) for p in PARTIDOS)}</ol>'
            f'<div class="d-band__ctl">{flecha(-1, "left", "Partidos anteriores")}{flecha(1, "right", "Partidos siguientes")}'
            f'<a class="d-band__all" href="datos.html#hoy">Todos los partidos</a></div></div></section>')


def foto(img="js-2", alt=G.POSTER_ALT, w=1719, h=915, focus="45% 30%"):
    return (f'<a class="d-photo" href="video.html" tabindex="-1" aria-hidden="true"><img src="assets/img/{img}.webp" alt="" width="{w}" height="{h}" '
            f'style="--focus:{focus}" fetchpriority="high" decoding="async"></a>')


def copia(cls=""):
    return (f'<div class="d-copy {cls}"><p class="d-cat">{SLASH}<span>Video del programa</span></p>{titular("h1")}'
            f'<div class="d-acts">{boton()}</div></div>')


def va():
    return f'''{banda()}<section class="hm-blk d-hero d-hero--a" aria-labelledby="hero-title">{foto()}<div class="container d-in">{copia()}</div></section>'''


def vb():
    play = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-play-fill"></use></svg>'
    x = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-x"></use></svg>'
    up = '<svg class="icon icon--sm" aria-hidden="true" focusable="false"><use href="#i-arrow-up-right"></use></svg>'
    return (f'''<section class="hm-blk d-hero d-hero--b" style="--hm-bg:var(--brand-900)" aria-labelledby="hero-title"><div class="d-top" data-d-stage data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA">
<div class="d-stage"><div class="d-photo"><img src="assets/img/js-1.webp" alt="{ALT_JS1}" width="1715" height="917" style="--focus:50% 25%" fetchpriority="high" decoding="async"></div>
<button class="d-close btn btn--secondary" type="button" data-d-close hidden>{x}Cerrar video</button></div>
<div class="container d-in"><div class="d-copy d-copy--c">{titular("h1")}<div class="d-acts"><button class="btn btn--secondary btn--lg ap-cta" type="button" data-d-play>{play}<span data-d-txt>Ver el programa</span></button>
<a class="link-action link-action--on-dark d-yt" href="video.html">Ver en YouTube{up}</a></div></div></div></div>{banda("d-band--foot")}</section>''')


def vc():
    nots = "".join(f'<li><a class="d-n" href="{h}"><span class="d-n__c">{c}</span><span class="d-n__t">{t}</span></a></li>' for c, h, t in NOTICIAS)
    return (f'''{banda()}<section class="hm-blk d-hero d-hero--c" aria-labelledby="hero-title">{foto()}<div class="container d-in">{copia()}</div>'''
            f'''<div class="d-newsbar"><div class="container d-news"><h2 class="visually-hidden">Últimas noticias</h2><ol class="d-news__l" role="list">{nots}</ol></div></div></section>''')


def vd():
    return f'''{banda()}<section class="hm-blk d-hero d-hero--d" aria-labelledby="hero-title">{foto("js-1", ALT_JS1, 1715, 917, "40% 30%")}<div class="container d-in">{copia()}</div></section>'''


CSS = G.CSS + """
.d-page .hm-today { padding-top: var(--space-8); }
/* franja de marcadores */
.d-band { background: var(--brand-900); color: var(--white); padding-top: 76px; position: relative; z-index: 2; }
.d-band--foot { padding-top: 0; }
.d-band__in { display: grid; grid-template-columns: minmax(0, 1fr); }
.d-band__lab { display: flex; align-items: baseline; gap: var(--space-2); padding: var(--space-2) var(--page-margin) 0; }
.d-band__lab h2 { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.375rem; line-height: 1.1; color: var(--white); }
.d-band__lab p { color: var(--brand-300); font-size: var(--fs-meta); }
.d-band__l { display: flex; margin: 0; padding: var(--space-2) var(--page-margin); list-style: none; overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none; gap: 0; }
.d-band__l::-webkit-scrollbar { display: none; }
.d-band__ctl { display: none; }
.d-i { flex: none; scroll-snap-align: start; position: relative; }
.d-i + .d-i::before { content: ""; position: absolute; left: 0; top: 18%; bottom: 18%; width: 1px; background: var(--brand-700); }
.d-m { display: grid; justify-items: center; gap: 4px; min-width: 250px; padding: 10px 20px; color: var(--white); text-decoration: none; position: relative; }
.d-m:hover { background: var(--brand-800); }
.d-m:focus-visible { outline: var(--focus-width) solid var(--white); outline-offset: -3px; }
.is-junior .d-m::after { content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 4px; background: var(--brand-300); }
.d-m__r { display: flex; align-items: center; gap: 10px; }
.d-m__r img { width: 32px; height: 32px; object-fit: contain; border-radius: 50%; background: var(--white); padding: 3px; flex: none; }
.d-m__c { font-size: var(--fs-meta); letter-spacing: .04em; }
.d-m__s { display: flex; align-items: center; gap: 6px; font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.875rem; line-height: 1; font-variant-numeric: var(--numeric); min-width: 56px; justify-content: center; }
.d-m__s i { width: 8px; height: 2px; background: var(--brand-300); }
.d-m__e { color: var(--brand-300); font-size: var(--fs-meta); }
.d-arrow { display: grid; place-items: center; width: 44px; height: 44px; border: 0; border-radius: var(--radius-media); background: var(--brand-800); color: var(--white); cursor: pointer; }
.d-arrow:hover { background: var(--brand-600); }
.d-arrow:focus-visible { outline: var(--focus-width) solid var(--white); outline-offset: 3px; }
@media (min-width: 900px) {
  .d-band__in { grid-template-columns: 250px minmax(0, 1fr) auto; align-items: stretch; }
  .d-band__lab { display: grid; align-content: center; gap: 2px; padding: var(--space-2) var(--space-6) var(--space-2) max(var(--page-margin-sm), calc((100vw - var(--container)) / 2 + var(--page-margin-sm))); width: calc(250px + max(0px, (100vw - var(--container)) / 2)); margin-right: calc(-1 * max(0px, (100vw - var(--container)) / 2)); background: var(--brand-800); clip-path: polygon(0 0, 100% 0, calc(100% - 28px) 100%, 0 100%); box-sizing: border-box; }
  .d-band__l { padding: 0 0 0 var(--space-2); }
  .d-band__ctl { display: flex; align-items: center; gap: var(--space-1); padding: 0 max(var(--page-margin-sm), calc((100vw - var(--container)) / 2 + var(--page-margin-sm))) 0 var(--space-2); }
  .d-band__all { display: none; }
}
/* portada */
.d-hero { padding: 0; position: relative; overflow: visible; }
.d-photo { position: absolute; display: block; overflow: hidden; }
.d-photo img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.d-in { position: relative; z-index: 1; }
.d-copy { display: grid; gap: var(--space-3); justify-items: start; padding-block: var(--space-6) var(--space-8); min-width: 0; }
.d-cat { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-300); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.125rem; line-height: 1.2; }
.d-copy .ap-h { font-size: clamp(2.75rem, 1rem + 5.6vw, 7rem); line-height: .9; }
.d-acts { display: flex; gap: var(--space-2); flex-wrap: wrap; }
@media (max-width: 899px) {
  .d-photo { position: relative; aspect-ratio: 16 / 10; width: 100%; }
  .d-copy { padding-block: var(--space-4) var(--space-6); }
}
@media (min-width: 900px) {
  .d-hero { height: clamp(560px, calc(100svh - 190px), 780px); display: flex; align-items: flex-end; }
  .d-in { width: 100%; }
  .d-copy { padding-block: var(--space-6); max-width: 52%; }
  .d-hero--a .d-photo, .d-hero--c .d-photo { inset: 0 0 0 auto; width: 72%; -webkit-mask-image: linear-gradient(to right, transparent 0, #000 42%); mask-image: linear-gradient(to right, transparent 0, #000 42%); }
  .d-hero--d .d-photo { inset: 0 auto 0 0; width: 70%; -webkit-mask-image: linear-gradient(to left, transparent 0, #000 42%); mask-image: linear-gradient(to left, transparent 0, #000 42%); }
  .d-hero--d .d-in { display: flex; justify-content: flex-end; }
  .d-hero--d .d-copy { max-width: 50%; }
}
/* 4b centrada */
.d-hero--b { display: block; height: auto; }
.d-top { position: relative; background: var(--pk-marino); }
.d-hero--b .d-in { position: relative; }
.d-copy--c { justify-items: center; text-align: center; }
.d-copy--c .ap-h { max-width: 14ch; }
@media (min-width: 900px) {
  .d-top { height: clamp(640px, calc(100svh - 110px), 820px); display: flex; align-items: flex-end; }
  .d-hero--b .d-photo { inset: 0; width: 100%; -webkit-mask-image: linear-gradient(to top, transparent 0, #000 55%); mask-image: linear-gradient(to top, transparent 0, #000 55%); }
  .d-hero--b .d-in { width: 100%; }
  .d-hero--b .d-copy { max-width: none; padding-bottom: var(--space-5); }
  .d-hero--b .d-copy .ap-h { font-size: clamp(2.75rem, 1rem + 5.4vw, 6.25rem); max-width: 18ch; }
}
/* 4c parrilla de noticias */
.d-hero--c { flex-wrap: wrap; align-content: flex-end; height: auto; display: block; }
.d-newsbar { position: relative; z-index: 1; background: var(--pk-marino); }
.d-news { padding-bottom: var(--space-6); }
.d-news__l { display: grid; gap: var(--space-3); margin: 0; padding: var(--space-3) 0 0; list-style: none; }
.d-n { display: grid; gap: 6px; color: var(--white); text-decoration: none; min-height: 44px; }
.d-n__c { color: var(--brand-300); font-size: var(--fs-meta); }
.d-n__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.375rem; line-height: 1.15; }
.d-n:hover .d-n__t { text-decoration: underline; text-underline-offset: .15em; }
@media (min-width: 900px) {
  .d-hero--c .d-in { height: auto; }
  .d-hero--c { min-height: clamp(640px, calc(100svh - 190px), 860px); }
  .d-hero--c .d-in { padding-top: 0; }
  .d-hero--c .d-photo { bottom: 0; }
  .d-hero--c .d-in, .d-hero--c .d-news { position: relative; }
  .d-hero--c { display: flex; flex-direction: column; justify-content: flex-end; }
  .d-hero--c .d-copy { padding-top: 140px; padding-bottom: var(--space-4); }
  .d-news__l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-5); }
}
/* 4b: menú sin fondo por defecto y reproductor en la portada */
.db-page .site-header .masthead__inner { background: transparent; }
@media (prefers-reduced-motion: no-preference) { .db-page .site-header .masthead__inner { transition: height var(--dur-base) var(--ease-out), background-color var(--dur-base) var(--ease-out); } }
.db-page .site-header.is-compact .masthead__inner, .db-page.is-playing .site-header .masthead__inner { background: var(--brand-800); }
.d-stage { position: relative; }
.d-stage::before { content: ""; position: absolute; z-index: 1; inset: 0 0 auto 0; height: 190px; pointer-events: none; background: linear-gradient(to bottom, rgb(9 35 60 / .78) 0, rgb(9 35 60 / .45) 55%, rgb(9 35 60 / 0) 100%); }
.d-top.is-playing .d-stage::before { display: none; }
.d-hero--b .d-photo { position: relative; aspect-ratio: 16 / 10; width: 100%; }
.d-vid { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; background: var(--pk-hondo); z-index: 2; }
.d-close { position: absolute; z-index: 3; bottom: var(--space-2); right: var(--space-2); }
.d-top.is-playing .d-stage { aspect-ratio: 16 / 9; }
.d-top.is-playing .d-photo { display: none; }
.d-yt { color: var(--white); }
.d-yt:hover { color: var(--brand-100); }
@media (min-width: 900px) {
  .d-stage { position: absolute; inset: 0; }
  .d-hero--b .d-photo { position: absolute; inset: 0; aspect-ratio: auto; }
  .d-top.is-playing .d-stage { aspect-ratio: auto; }
  .d-top.is-playing .d-in { visibility: hidden; }
  .d-close { top: 96px; bottom: auto; right: max(var(--page-margin-sm), calc((100vw - var(--container)) / 2 + var(--page-margin-sm))); }
}
"""

SCRIPT = """<script>
document.querySelectorAll('[data-d-dir]').forEach(function (b) {
  var t = document.querySelector('[data-d-track]');
  b.addEventListener('click', function () { t.scrollBy({ left: b.getAttribute('data-d-dir') * t.clientWidth * 0.8, behavior: 'smooth' }); });
});
</script>
"""

SCRIPT_B = """<script>
(function () {
  var st = document.querySelector('[data-d-stage]'); if (!st) return;
  var play = st.querySelector('[data-d-play]'), close = st.querySelector('[data-d-close]'), txt = st.querySelector('[data-d-txt]');
  var live = document.documentElement.getAttribute('data-aire') === 'si';
  if (live) txt.textContent = 'Ver en vivo';
  function open() {
    var f = document.createElement('iframe');
    var q = 'autoplay=1&controls=1&playsinline=1&rel=0&iv_load_policy=3&hl=es';
    var b = 'https://www.youtube-nocookie.com/embed/';
    f.className = 'd-vid';
    f.src = live ? b + 'live_stream?channel=' + st.getAttribute('data-channel') + '&' + q : b + st.getAttribute('data-video') + '?' + q;
    f.title = live ? 'Habla Deportes en vivo' : 'Video del último programa de Habla Deportes';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.setAttribute('allowfullscreen', '');
    st.querySelector('.d-stage').appendChild(f);
    st.classList.add('is-playing'); document.body.classList.add('is-playing'); close.hidden = false; close.focus();
  }
  function shut() {
    var f = st.querySelector('.d-vid'); if (f) f.remove();
    st.classList.remove('is-playing'); document.body.classList.remove('is-playing'); close.hidden = true; play.focus();
  }
  play.addEventListener('click', open); close.addEventListener('click', shut);
  st.querySelector('.d-photo').addEventListener('click', open);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && st.classList.contains('is-playing')) shut(); });
})();
</script>
"""


def build(s, cuerpo, titulo):
    i0 = SRC.index('<section class="hm-blk hm-hero"')
    i1 = SRC.index("<!-- Papel · Tira")
    page = SRC[:i0] + cuerpo + "\n\n" + SRC[i1:]
    page = page.replace("<body>", f'<body class="ap-page d-page d{s}-page">', 1)
    page = re.sub(r"<title>.*?</title>", f"<title>Apertura 4{s}, {titulo} (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = page.replace("</body>", SCRIPT + (SCRIPT_B if s == "b" else "") + "</body>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / f"apertura-4{s}.html").write_text(page, encoding="utf-8")
    print("ok apertura-4" + s)


if __name__ == "__main__":
    for s, f, t in (("a", va, "Fiel"), ("b", vb, "Centrada"), ("c", vc, "Parrilla"), ("d", vd, "Espejo")):
        build(s, f(), t)
