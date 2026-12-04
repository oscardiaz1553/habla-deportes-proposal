#!/usr/bin/env python3
"""Hero «Escaleta sin cajas», variante con el titular dentro del reproductor: html/nueva/opciones/bento-4.html.

Parte de bento-3 (y de gen_bento2_opciones.py, del que toma datos, piezas y estilos sin ejecutar su salida).
Cambios pedidos:
  · Sin antetítulos sobre el titular.
  · El titular va DENTRO del contenedor marino del reproductor, debajo de la pantalla 16:9, en blanco; la palabra
    «nadie» sobre una tira celeste del paquete (#2B94CE) con la palabra en marino (4,73:1 AA, igual que la tira
    contra el marino).
  · Sin controles propios (sonido, pausa, barra de avance): solo los controles nativos de YouTube (controls=1).
    Se mantiene el autoplay silenciado. Como el reproductor ya no usa los ganchos data-hero-* de main.js §8, la
    página carga su propio iframe con un guion corto (después de main.js, que fija data-aire): transmisión en
    vivo si está al aire, si no el último programa. Sin JS, con «reducir movimiento» o ahorro de datos queda la
    portada con play que lleva al video.
  · La duración pasa a la columna de datos como dato pequeño («Último programa · 1:51:20»; al aire, «Al aire ahora»).
  · Acentos (puntos y círculos en celeste) dentro de la card, a la derecha del titular, como en el marco del directo.
No toca la Home, nueva-src, los CSS compartidos ni main.js. Uso: python3 .../gen_bento4_opciones.py [--tabla]"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIB = HERE / "gen_bento2_opciones.py"
B = {"__file__": str(SIB), "__name__": "gen_bento2_defs"}
exec(compile(SIB.read_text(encoding="utf-8"), str(SIB), "exec"), B)  # solo definiciones
(SRC, H0, H1, TIRA_WRAP, TITLE, HOST, DUR, SCHED_LONG, NEXT_DATE, NEXT_DESC, ROLE, LIVE_DESC, RUNDOWN, NOTE, PKG, OUT, fix_paths, ico, dots,
 torn_right, rules, cr, CSS2, MOTION2, RINGS, DIAG, HEX) = (B[k] for k in (
    "SRC", "H0", "H1", "TIRA_WRAP", "TITLE", "HOST", "DUR", "SCHED_LONG", "NEXT_DATE", "NEXT_DESC", "ROLE", "LIVE_DESC", "RUNDOWN", "NOTE", "PKG",
    "OUT", "fix_paths", "ico", "dots", "torn_right", "rules", "cr", "CSS", "MOTION", "RINGS", "DIAG", "HEX"))
VIDEO_ID, CHANNEL = "sbECwF3dEaI", "UCm_25dALt4-r7C0wSsbaxzA"

# Portada del video (la de la Home) sin el gancho de main.js
_p = B["POSTER"]
POSTER = re.sub(r'<a class="[^"]*" href="video.html" data-hero-poster>', '<a class="b4-poster" href="video.html">', _p)
assert POSTER.startswith('<a class="b4-poster"') and "data-hero" not in POSTER


RINGS_C = RINGS.replace('stroke="var(--pk-azul)"', 'stroke="var(--pk-celeste)"')


def title_h2():
    words = TITLE.split(" ")
    spans = " ".join(f'<span class="hs-w{" hs-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>' for i, w in enumerate(words))
    return (f'<h2 class="b2-h b4-h" id="hero-title"><a href="video.html"><span class="visually-hidden">Video: {TITLE}</span>'
            f'<span aria-hidden="true">{spans}</span></a></h2>')


def hero():
    rows = "".join(f'<li class="b2-slot"><time class="b2-time" datetime="{t}">{t}</time><span class="b2-st">{a}</span><span class="b2-sd">{b}</span></li>'
                   for t, a, b in RUNDOWN)
    return (
        "<!-- M1 · Hero «Escaleta sin cajas», titular en el reproductor (propuesta): la card marino lleva la pantalla 16:9 y el\n"
        "     titular debajo; datos como filas con filetes; escaleta en tira. Video con los controles nativos de YouTube\n"
        "     (guion de la página, autoplay silenciado); sin JS, con «reducir movimiento» o ahorro de datos: portada con play. -->\n"
        '<section class="b2 b4" data-module="M1" aria-labelledby="hero-title">\n'
        '  <div class="container b4-grid">\n'
        f'    <div class="b2-screen b4-screen" data-b4-screen><div class="b4-frame">{POSTER}</div>{title_h2()}'
        f'<div class="b4-marks" aria-hidden="true">{dots(cols=6, rows=4, gap=16, r=2)}{RINGS_C}</div></div>\n'
        '    <div class="b2-side b4-side">\n'
        '      <div class="b2-acts">'
        f'<a class="btn btn--primary btn--lg btn--wide b2-cta" href="video.html">{ico("play-fill")}Ver el programa</a>'
        f'<a class="link-action b2-all" href="videos.html#programas">Todos los programas{ico("arrow-right")}</a>'
        f'<p class="b4-meta"><span class="only-fuera">Último programa · {DUR}</span><span class="only-aire" hidden>Al aire ahora</span></p></div>\n'
        '      <dl class="b2-rows">\n'
        f'        <div class="b2-row"><dt>Próximo programa</dt><dd><span class="b2-big">{NEXT_DATE}</span><span class="b2-small">{NEXT_DESC}</span></dd></div>\n'
        '        <div class="b2-row"><dt><span class="only-aire" hidden>Al aire ahora</span><span class="only-fuera">En vivo, aquí en la web</span></dt>'
        f'<dd><span class="b2-mid">{SCHED_LONG}</span><span class="b2-small">{LIVE_DESC}.</span>'
        f'<a class="link-action b2-live" href="en-vivo.html">Ver en vivo{ico("arrow-right")}</a></dd></div>\n'
        f'        <div class="b2-row"><dt>Conduce</dt><dd><span class="b2-lower">{HOST}</span><span class="b2-small">{ROLE}</span></dd></div>\n'
        '      </dl>\n'
        '    </div>\n'
        f'    <div class="b2-strip"><h3 class="b2-sh">{DIAG}Así va cada mañana</h3><ol class="b2-slots" role="list">{rows}</ol>'
        f'<p class="b2-note">{NOTE}</p></div>\n'
        '  </div>\n'
        f'  {TIRA_WRAP}\n</section>\n')


SCRIPT = f'''<script>
/* Propuesta bento-4: el reproductor de la portada con los controles nativos de YouTube (controls=1), autoplay
   silenciado. Corre al terminar de cargar (después de main.js, que fija data-aire): transmisión en vivo si el
   programa está al aire, si no el último programa. Sin cargar con «reducir movimiento», ahorro de datos o file:. */
document.addEventListener('DOMContentLoaded', function () {{
  var scr = document.querySelector('[data-b4-screen] .b4-frame');
  if (!scr) return;
  var conn = navigator.connection || {{}};
  if (location.protocol === 'file:' || window.matchMedia('(prefers-reduced-motion: reduce)').matches || conn.saveData) return;
  var live = document.documentElement.getAttribute('data-aire') === 'si';
  var q = 'autoplay=1&mute=1&controls=1&playsinline=1&rel=0&iv_load_policy=3&hl=es';
  var base = 'https://www.youtube-nocookie.com/embed/';
  var f = document.createElement('iframe');
  f.src = live ? base + 'live_stream?channel={CHANNEL}&' + q : base + '{VIDEO_ID}?' + q;
  f.title = live ? 'Habla Deportes en vivo (comienza sin sonido)' : 'Video del último programa de Habla Deportes (comienza sin sonido)';
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  f.setAttribute('allowfullscreen', '');
  var poster = scr.querySelector('.b4-poster');
  scr.replaceChild(f, poster);
}});
</script>
'''

CSS4 = '''
/* ===== Variante: titular dentro del reproductor =====
   Escritorio (12 columnas): la card marino del reproductor en 8 columnas con la pantalla 16:9 arriba y el
   titular debajo (24 de aire, mismo margen interno que la pantalla); la columna de datos en 4, alineada arriba,
   reparte sus piezas entre el canto superior y la base de la card (sin hueco muerto). Tableta: card a todo el ancho, datos en dos columnas. Móvil: card a todo el
   ancho con el titular dentro, botón a ancho completo, filas y escaleta. */
.b4 { padding-top: 88px; }
.b4-grid { display: grid; grid-template-columns: minmax(0, 1fr); column-gap: var(--grid-gap-lg); }
.b4-grid > .b4-screen { min-width: 0; }
.b4-grid > .b4-side { padding-top: var(--space-4); }
.b4-grid > .b2-strip { padding-top: var(--space-6); }
/* La pantalla: 16:9 verdadero, el iframe (o la portada) al 100 % */
.b4-frame { position: relative; }
.b4-frame > :is(iframe, .b4-poster) { position: relative; display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; border: 0; border-radius: var(--radius-media); overflow: hidden; background: var(--pk-hondo); }
.b4 .b4-poster .media__img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); filter: none; }
.b4 .b4-poster .play { top: 50%; bottom: auto; left: 50%; translate: -50% -50%; }
.b4 .b4-poster:focus-visible { outline-color: var(--white); outline-offset: 4px; }
/* El titular dentro de la card: blanco sobre marino; «nadie» en marino sobre la tira celeste del paquete */
.b4 .b4-h { padding: var(--space-3) var(--space-1) var(--space-1); color: var(--white); font-size: 2.25rem; }
.b4 .b4-h a:focus-visible { outline-color: var(--white); }
.b4 .b4-h .hs-key { color: var(--pk-marino); }
.b4 .b4-h .hs-key::before { background: var(--pk-celeste); }
.b4 .b4-h a:hover .hs-key::before { background: var(--brand-300); }
/* Dato del último programa en la columna */
.b4-meta { flex: 1 1 100%; color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.4; font-variant-numeric: tabular-nums; }
.b4-marks { display: none; }
.b4-screen { display: grid; grid-template-columns: minmax(0, 1fr) auto; column-gap: var(--space-3); }
.b4-screen > .b4-frame { grid-column: 1 / -1; }
.b4-screen > .b4-h { grid-column: 1; }
.b4-screen > .b4-marks { grid-column: 2; align-self: end; }
@media (max-width: 767px) { .b4 .b2-acts .b2-cta { width: 100%; } }
@media (min-width: 768px) {
  .b4 .b4-h { padding: var(--space-4) var(--space-2) var(--space-2); font-size: 3.5rem; }
  .b4-grid > .b4-side { padding-top: var(--space-5); }
  .b4 .b2-acts .b2-cta { width: auto; }
  .b4 .b2-rows { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .b4 .b2-row:nth-last-child(-n + 2) { border-bottom: 1px solid var(--brand-100); }
  .b4 .b2-row:last-child { grid-column: 1 / -1; }
}
@media (min-width: 1024px) {
  .b4 { padding-top: 96px; }
  .b4-grid { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .b4-grid > .b4-screen { grid-column: 1 / 9; grid-row: 1; align-self: start; }
  .b4-grid > .b4-side { grid-column: 9 / 13; grid-row: 1; display: flex; flex-direction: column; justify-content: space-between; gap: var(--space-3); padding-top: 0; align-self: stretch; }
  .b4-grid > .b2-strip { grid-column: 1 / -1; grid-row: 2; padding-top: var(--space-8); }
  .b4 .b4-h { font-size: clamp(3rem, 1rem + 3.6vw, 4.25rem); padding: var(--space-3) var(--space-1) var(--space-2); }
  .b4 .b2-acts .b2-cta { width: 100%; }
  .b4 .b2-rows { grid-template-columns: minmax(0, 1fr); }
  .b4 .b2-row:last-child { grid-column: auto; }
  .b4 .b2-row:nth-last-child(-n + 2) { border-bottom: 0; }
  .b4 .b2-row:last-child { border-bottom: 1px solid var(--brand-100); }
}
/* Barra flotante alineada con el contenido. En components.css la cápsula (.masthead__inner) tiene
   max-width: calc(var(--container) - 2 * var(--page-margin-lg)) = 1216 y la .masthead deja 12 px a los lados en
   móvil y tableta, mientras que el contenido (.container) mide hasta var(--container) = 1280 con márgenes 16 / 24 /
   32. Aquí la barra usa exactamente los márgenes y el ancho del contenedor; la hoja del menú móvil, los mismos. */
body.b2-page .site-header .masthead { padding-inline: var(--page-margin); }
body.b2-page .site-header .masthead__inner { max-width: var(--container); }
body.b2-page .site-header .menu-sheet.mn1 { right: var(--page-margin); left: var(--page-margin); }
@media (min-width: 600px) {
  body.b2-page .site-header .masthead { padding-inline: var(--page-margin-sm); }
  body.b2-page .site-header .menu-sheet.mn1 { right: var(--page-margin-sm); left: var(--page-margin-sm); }
}
@media (min-width: 1024px) { body.b2-page .site-header .masthead { padding-inline: var(--page-margin-lg); } }
/* Entre 1024 y 1279 la columna de datos es más alta que la card: la card se estira hasta su base y el titular se
   apoya abajo con los círculos a su derecha (titular y última fila de datos comparten la línea de base). */
@media (min-width: 1024px) and (max-width: 1279px) {
  .b4-grid > .b4-screen { align-self: stretch; grid-template-rows: auto minmax(0, 1fr); }
  .b4-screen > :is(.b4-h, .b4-marks) { align-self: end; }
  .b4 .b4-h { font-size: 3.5rem; }
  .b4-marks { display: flex; padding: 0 var(--space-1) var(--space-3); }
  .b4-marks .bn-dots { display: none; }
}
/* Con 1280 o más el titular deja aire a su derecha dentro de la card: ahí van los puntos y los círculos del directo, en celeste */
@media (min-width: 1280px) { .b4-marks { display: flex; align-items: flex-end; gap: var(--space-3); padding: 0 var(--space-1) var(--space-3); } }
'''

PAIRS = [
    ("Reproductor", "titular blanco sobre marino del paquete", "white", "pk-marino", 4.5),
    ("Reproductor", "«nadie» marino sobre la tira celeste", "pk-marino", "pk-celeste", 4.5),
    ("Reproductor", "tira celeste contra el marino", "pk-celeste", "pk-marino", 3),
    ("Reproductor", "«nadie» marino sobre la tira al pasar (brand-300)", "pk-marino", "brand-300", 4.5),
    ("Reproductor", "anillo de foco blanco sobre marino", "white", "pk-marino", 3),
    ("Columna", "dato del último programa gray-700 sobre papel", "gray-700", "white", 4.5),
    ("Filas", "rótulo brand-700 sobre papel", "brand-700", "white", 4.5),
    ("Filas", "cuadrado azul del paquete sobre papel", "pk-azul", "white", 3),
    ("Filas", "nombre blanco en el recuadro marino", "white", "pk-marino", 4.5),
    ("Botón", "cápsula marino contra el papel", "brand-900", "white", 3),
    ("Botón", "texto blanco de la cápsula", "white", "brand-900", 4.5),
    ("Escaleta", "hora azul del paquete sobre papel", "pk-azul", "white", 4.5),
    ("Acentos", "puntos celeste sobre papel (decorativo)", "pk-celeste", "white", 3),
    ("Barra flotante", "texto blanco sobre brand-800", "white", "brand-800", 4.5),
]

BOX_OK = ("b2-screen", "b4-screen", "b4-frame", "iframe", "b4-poster", ".btn", "b2-sq", "::before", "hs-key", "masthead__inner", "b2-lower", ".play",
          "b2-prog", "b2-ctl", "b2-player", "hero-stage__poster", "b2-chip")  # los b2-* de reproductor quedan en la hoja heredada sin elementos


def check(page, hero, css, script):
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible) and not re.search(r"[—–]", css + hero + script), "guion largo"
    for bad in ("<b>", "<b ", "<strong", "<em", "<i>", "<i "):
        assert bad not in hero, f"«{bad}» en el hero"
    text = re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->|<svg.*?</svg>", "", hero, flags=re.S))
    assert not re.search(r"\b[A-ZÁÉÍÓÚÑ]{3,}\b", text), "mayúsculas sostenidas en el hero"
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "fw-bold", "fw-black", "fw-semibold", "gradient(", "blur(", "backdrop-filter",
                "drop-shadow", "text-shadow", "box-shadow", "mix-blend", "rgba(", "hsla(", "color-mix", "--junior-", "--sel-", "--color-live", "!important",
                "card-soft", "#000"):
        assert bad not in low, f"«{bad}» en el CSS"
    for h in re.findall(r"#[0-9A-Fa-f]{3,8}\b", css):
        assert h.upper() in {v.upper() for v in PKG.values()}, f"color fuera de tokens y del paquete: {h}"
    assert not re.findall(r'(?:fill|stroke)="#', hero), "color literal en un SVG"
    outside = css.replace(MOTION2, "")
    assert "animation" not in outside and "@keyframes" not in outside and "transition" not in outside, "movimiento fuera del bloque de movimiento"
    for sel, decl in rules(css):
        s = sel.strip()
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight":
                assert v in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"), f"peso {v}: {s}"
            if prop == "font-size":
                assert (v.startswith("var(--fs-") and v != "var(--fs-label)") or v.startswith("clamp(") or (v.endswith("rem") and float(v[:-3]) >= .875), f"texto < 14 px: {s} {v}"
            if prop.startswith("border") and not prop.startswith("border-radius"):
                assert v in ("0", "none", "1px solid var(--brand-100)"), f"borde de otro color: {s} {prop}: {v}"
            if prop in ("background", "background-color") and v not in ("none", "transparent"):
                assert any(k in s for k in BOX_OK), f"fondo fuera del reproductor y de los acentos (sin cajas): {s}"
                assert "white" not in v, f"relleno blanco: {s}"
            if prop == "border-radius":
                assert any(k in s for k in BOX_OK), f"radio fuera del reproductor (sin cajas): {s}"
            if "filter" in prop:
                assert prop == "filter" and v == "none", f"filtro: {s}"
            if prop.startswith("outline"):
                assert "focus" in s, f"contorno fuera del foco: {s}"
            if prop in ("rotate", "transform", "scale", "translate", "clip-path") and any(x in s for x in ("b4-frame", "iframe", "b4-screen")) and ".play" not in s:
                raise AssertionError(f"el video se gira, escala o recorta: {s} {prop}")
    # Pantalla 16:9 verdadera con el iframe al 100 %
    scr = re.search(r"\.b4-frame > :is\(iframe, \.b4-poster\) \{([^}]*)\}", css)
    assert scr, "falta la regla de la pantalla"
    decl = dict((k.strip(), v.strip()) for k, v in re.findall(r"([a-z-]+)\s*:\s*([^;]+)", scr.group(1)))
    assert decl.get("width") == "100" + "%" and decl.get("height") == "auto" and decl.get("aspect-ratio") == "16 / 9", f"la pantalla no es 16:9 al 100 %: {decl}"
    for sel, d in rules(css):
        if "iframe" in sel and re.search(r"(width|height|inset|translate|scale)\s*:", d):
            assert sel.strip().endswith(":is(iframe, .b4-poster)") or "b2-player" in sel, f"otra regla dimensiona el iframe: {sel.strip()}"
    # Titular dentro del contenedor y debajo de la pantalla
    m = re.search(r'<div class="b2-screen b4-screen" data-b4-screen>(.*?)</h2><div class="b4-marks"', hero, flags=re.S)
    assert m and '<div class="b2-side' not in m.group(0), "el titular no está dentro del contenedor del reproductor"
    inner = m.group(1)
    assert inner.index('class="b4-frame"') < inner.index('id="hero-title"'), "el titular no va debajo de la pantalla"
    # Sin antetítulos ni controles propios ni ganchos de main.js §8
    assert "b2-eyebrow" not in hero and "El show de las mañanas" not in hero, "antetítulo sobre el titular"
    for bad in ("data-hero-", "hero-stage__sound", "hero-stage__pause", "Activar sonido", "Pausar el video", "b2-prog", "b2-bar", "hero-stage"):
        assert bad not in hero, f"queda «{bad}» (controles propios o ganchos de main.js)"
    # Controles nativos de YouTube, autoplay silenciado
    assert "controls=1" in script and "controls=0" not in script and "autoplay=1" in script and "mute=1" in script, "parámetros del reproductor"
    assert "iframe" in script and "16 / 9" not in script
    for t in ('id="hero-title"', f"Video: {TITLE}", "<span>nadie</span>", "Ver el programa", "Todos los programas", HOST, DUR, SCHED_LONG, NEXT_DATE,
              NEXT_DESC, ROLE, LIVE_DESC, NOTE, "only-aire", "only-fuera", "data-tira", "Así va cada mañana", "Próximo programa"):
        assert t in hero, f"falta «{t}»"
    for _, a, b in RUNDOWN:
        assert a in hero and b in hero
    main = page[page.index('<h1 class="visually-hidden">'):page.index("</main>")]
    seen = {}
    for src in re.findall(r'<img[^>]+src="([^"]+)"', main):
        nm = src.rsplit("/", 1)[-1]
        if nm.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[nm] = seen.get(nm, 0) + 1
    for nm, c in seen.items():
        assert c == 1, f"la foto {nm} sale {c} veces"
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        assert f'id="i-{nm}"' in page, f"icono {nm} sin símbolo"


MEASURE_JS = """<script>
document.addEventListener('DOMContentLoaded', function () { requestAnimationFrame(function () { requestAnimationFrame(function () {
  var w = innerWidth, desk = w >= 1024, res = {vw: w, cw: document.documentElement.clientWidth, casos: []};
  var bar = document.querySelector('.site-header .masthead__inner');
  var L = document.querySelector('.b4-screen'), R = desk ? document.querySelector('.b4-side') : L;
  function caso(nombre, panel) {
    var b = bar.getBoundingClientRect(), l = L.getBoundingClientRect(), r = R.getBoundingClientRect();
    var c = {caso: nombre, bar: [b.left, b.right], contenido: [l.left, r.right]};
    if (panel) { var p = panel.getBoundingClientRect(); c.panel = [p.left, p.right]; }
    res.casos.push(c);
  }
  caso('cerrado');
  if (desk) { var it = document.querySelector('[data-mega-item]'); it.classList.add('is-open'); caso('megamenú abierto', it.querySelector('.mega')); it.classList.remove('is-open'); }
  else { var sh = document.querySelector('.menu-sheet'); sh.hidden = false; caso('menú móvil abierto', sh); sh.hidden = true; }
  var pre = document.createElement('pre'); pre.id = 'medidas'; pre.textContent = JSON.stringify(res); document.body.appendChild(pre);
}); }); });
</script>
"""
SCROLLBAR_CSS = "<style>html { overflow-y: scroll; } ::-webkit-scrollbar { width: 15px; } ::-webkit-scrollbar-thumb { background: var(--gray-400); }</style>"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTHS = (1440, 1280, 1024, 768, 375)


def align_check(page_html):
    """Abre la página en Chrome sin ventana a cada ancho, con y sin barra de desplazamiento, y falla si los bordes de la
    barra flotante y del contenido (card del video a la izquierda, columna de datos o card a la derecha) difieren más de
    1 px, también con el megamenú o la hoja del menú móvil abiertos. SIN_NAVEGADOR=1 la salta (y lo dice)."""
    import json
    import os
    import subprocess
    if os.environ.get("SIN_NAVEGADOR") == "1":
        print("aviso: comprobación de alineación saltada (SIN_NAVEGADOR=1)")
        return []
    assert Path(CHROME).exists(), "no encuentro Chrome para medir la alineación (o usa SIN_NAVEGADOR=1)"
    tmp = OUT / "_medir-bento-4.html"
    wrap = OUT / "_medir-bento-4-marco.html"
    rows = []
    try:
        for scroll in (False, True):
            html = page_html.replace("</body>", MEASURE_JS + "</body>", 1)
            if scroll:
                html = html.replace("</head>", SCROLLBAR_CSS + "</head>", 1)
            tmp.write_text(html, encoding="utf-8")
            for w in WIDTHS:
                url = tmp.resolve().as_uri() + "?envivo=no"
                if w < 500:  # Chrome sin ventana no baja de 500 px: la página se mide dentro de un iframe de ese ancho
                    wrap.write_text(f'<!doctype html><meta charset="utf-8"><body style="margin:0"><iframe id="f" src="{tmp.name}?envivo=no" '
                                    f'style="width:{w}px;height:900px;border:0"></iframe><script>var t=setInterval(function(){{var d=document.getElementById("f").contentDocument;'
                                    f'var m=d&&d.getElementById("medidas");if(m){{clearInterval(t);var p=document.createElement("pre");p.id="medidas";'
                                    f'p.textContent=m.textContent;document.body.appendChild(p);}}}},100);</script>', encoding="utf-8")
                    url = wrap.resolve().as_uri()
                out = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars" if not scroll else "--no-first-run",
                                      f"--window-size={max(w, 500)},900", "--virtual-time-budget=4000", "--dump-dom", url],
                                     capture_output=True, text=True, timeout=90).stdout
                m = re.search(r'<pre id="medidas">(.*?)</pre>', out, flags=re.S)
                assert m, f"no pude medir a {w} px"
                d = json.loads(m.group(1).replace("&quot;", '"'))
                for c in d["casos"]:
                    dl, dr = c["bar"][0] - c["contenido"][0], c["bar"][1] - c["contenido"][1]
                    rows.append((w, d["cw"], "con barra" if scroll else "sin barra", c["caso"], c["bar"], c["contenido"], dl, dr, c.get("panel")))
                    assert abs(dl) <= 1 and abs(dr) <= 1, f"barra desalineada a {w} px ({c['caso']}, {'con' if scroll else 'sin'} barra de desplazamiento): {dl:+.1f} / {dr:+.1f}"
                    if c.get("panel"):
                        pl, pr = c["panel"][0] - c["bar"][0], c["panel"][1] - c["bar"][1]
                        assert abs(pl) <= 1 and abs(pr) <= 1, f"{c['caso']} desalineado con la barra a {w} px: {pl:+.1f} / {pr:+.1f}"
    finally:
        for f in (tmp, wrap):
            if f.exists():
                f.unlink()
    return rows


if __name__ == "__main__":
    TABLE = []
    for where, what, a, b, need in PAIRS:
        c = cr(a, b)
        assert c >= need, f"contraste {where} {what}: {c:.2f}"
        TABLE.append((where, what, a, b, c, need))
    h = hero()
    css = (CSS2 + CSS4 + MOTION2).replace("TORN_R", torn_right())
    page = SRC[:H0] + h + SRC[H1:]
    check(page, h, css, SCRIPT)
    page = page.replace("</body>", SCRIPT + "</body>", 1)
    page = page.replace("<body>", '<body class="b2-page">', 1)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", "<title>Hero «Escaleta sin cajas», titular en el reproductor (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / "bento-4.html").write_text(page, encoding="utf-8")
    print("ok bento-4.html")
    for r in align_check(page):
        print(f"  {r[0]:>4} px (útil {r[1]:>4}, {r[2]:9}) {r[3]:19} barra {r[4][0]:7.1f}–{r[4][1]:7.1f}  contenido {r[5][0]:7.1f}–{r[5][1]:7.1f}  "
              f"dif. {r[6]:+.1f} / {r[7]:+.1f}" + (f"  panel {r[8][0]:.1f}–{r[8][1]:.1f}" if r[8] else ""))
    print("ok alineación de la barra con el contenido (tolerancia 1 px)")
    if "--tabla" in sys.argv:
        for r in TABLE:
            print(f"{r[0]:15} {r[1]:48} {r[2]:>10} sobre {r[3]:<10} {r[4]:5.2f}:1 (mín. {r[5]})")
