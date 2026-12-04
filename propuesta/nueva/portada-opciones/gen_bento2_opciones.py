#!/usr/bin/env python3
"""Hero «Escaleta sin cajas»: html/nueva/opciones/bento-2.html (la Home completa). Hermano de gen_bento_opciones.py.

El usuario descartó las cards de bento-1: la portada va sin cajas. Video grande y titular directamente sobre el
papel; tipografía, aire y ritmo como protagonistas. La única caja es el reproductor (marino del paquete,
redondeado, pantalla 16:9 verdadera con el iframe al 100 %). Los datos del programa se resuelven como texto:
filas con filetes finos (próximo programa, en vivo, conductor) y una tira horizontal con las cuatro franjas de la
escaleta. El paquete gráfico del directo entra como acentos sueltos (rejilla de puntos, círculos, diagonales,
recuadro del nombre) y la tira azul va tras «nadie» en el titular.

Reutiliza datos, piezas y comprobaciones de gen_bento_opciones.py (sin ejecutar su salida). Falla ante
cualquier violación: además de las reglas de la casa, prohíbe fondos, radios y cards fuera del reproductor, del
recuadro del nombre, de la tira del titular y de los botones del sistema.
No toca la Home, nueva-src, los CSS compartidos ni main.js. Uso: python3 .../gen_bento2_opciones.py [--tabla]"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIB = HERE / "gen_bento_opciones.py"
_s = SIB.read_text(encoding="utf-8")
B = {"__file__": str(SIB), "__name__": "gen_bento_defs"}
exec(compile(_s[:_s.index("# ============================================================================ salida")], str(SIB), "exec"), B)
(SRC, H0, H1, TIRA_WRAP, PLAYER_ATTRS, TITLE, HOST, DUR, SHOW, SCHED_LONG, NEXT_DATE, NEXT_DESC, ROLE, LIVE_DESC, RUNDOWN, NOTE, PKG,
 OUT, fix_paths, ico, dots, torn_right, title_h2, Tree, rules, cr, HEX) = (B[k] for k in (
    "SRC", "H0", "H1", "TIRA_WRAP", "PLAYER_ATTRS", "TITLE", "HOST", "DUR", "SHOW", "SCHED_LONG", "NEXT_DATE", "NEXT_DESC", "ROLE", "LIVE_DESC",
    "RUNDOWN", "NOTE", "PKG", "OUT", "fix_paths", "ico", "dots", "torn_right", "title_h2", "Tree", "rules", "cr", "HEX"))
POSTER = B["POSTER"].replace("bn-poster", "b2-poster")
CONTROLS = B["CONTROLS"].replace("bn-ctl", "b2-ctl")
TITLE_H = title_h2().replace('class="bn-h"', 'class="b2-h"')

RINGS = ('<svg class="b2-rings" width="96" height="96" viewBox="0 0 96 96" aria-hidden="true" focusable="false" fill="none" stroke="var(--pk-azul)" stroke-width="2">'
         '<circle cx="48" cy="48" r="46"/><circle cx="48" cy="48" r="30"/><circle cx="48" cy="48" r="14"/></svg>')
DIAG = ('<svg class="b2-diag" width="64" height="32" viewBox="0 0 64 32" aria-hidden="true" focusable="false" fill="none" stroke="var(--pk-celeste)" stroke-width="2">'
        + "".join(f'<line x1="{x}" y1="32" x2="{x + 32}" y2="0"/>' for x in (0, 12, 24)) + "</svg>")


def hero():
    rows = "".join(f'<li class="b2-slot"><time class="b2-time" datetime="{t}">{t}</time><span class="b2-st">{a}</span><span class="b2-sd">{b}</span></li>'
                   for t, a, b in RUNDOWN)
    player = (f'<div class="b2-player" data-hero-frame>{POSTER}<div class="b2-prog" aria-hidden="true"><span></span></div>'
              f'<div class="b2-bar"><span class="hero-stage__chip b2-chip" data-hero-chip>Último programa</span>'
              f'<span class="b2-dur"><span class="visually-hidden">Duración: </span>{DUR}</span></div>{CONTROLS}</div>')
    return (
        "<!-- M1 · Hero «Escaleta sin cajas» (propuesta): titular y video sobre el papel, datos del programa como filas con filetes\n"
        "     y la escaleta como tira horizontal. Única caja: el reproductor. Video: main.js §8; al aire: main.js §7. -->\n"
        '<section class="hero-stage b2" data-module="M1" aria-labelledby="hero-title">\n'
        f'  <div class="container b2-grid" {PLAYER_ATTRS}>\n'
        f'    <p class="b2-eyebrow"><span class="b2-sq" aria-hidden="true"></span>{SHOW}<span class="b2-sep" aria-hidden="true">·</span>Conduce {HOST}</p>\n'
        f'    {TITLE_H}\n'
        f'    <div class="b2-marks" aria-hidden="true">{dots(cols=8, rows=4, gap=16, r=2)}{RINGS}</div>\n'
        f'    <div class="b2-screen">{player}</div>\n'
        '    <div class="b2-side">\n'
        '      <div class="b2-acts">'
        f'<a class="btn btn--primary btn--lg btn--wide b2-cta" href="video.html">{ico("play-fill")}Ver el programa</a>'
        f'<a class="link-action b2-all" href="videos.html#programas">Todos los programas{ico("arrow-right")}</a></div>\n'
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


CSS = '''
/* ===== Hero «Escaleta sin cajas» =====
   Retícula de 12 columnas con el medianil de la Home (24). Escritorio: antetítulo y titular a 120 px en dos
   líneas a todo el ancho, con la rejilla de puntos y los círculos del directo en el hueco que deja la segunda
   línea; debajo, el reproductor en 8 columnas y, en 4, el botón y tres filas con filetes finos (próximo
   programa, en vivo, conductor con el recuadro de nombre). Cierra la tira «Así va cada mañana»: cuatro franjas
   en columnas con filete arriba. Tableta: titular a 72, reproductor a todo el ancho, filas en dos columnas.
   Móvil: reproductor, antetítulo, titular, botón a ancho completo, filas y franjas en una columna. */
:root { --pk-marino: #09233C; --pk-hondo: #041934; --pk-azul: #1B5A83; --pk-celeste: #2B94CE; }
@media (hover: hover) and (pointer: fine) and (min-width: 1024px) {
  html[data-page="index"] body.b2-page .site-header .masthead__inner { background: var(--brand-800); }
}
.b2 { position: relative; overflow-x: clip; padding-top: 88px; color: var(--gray-900); }
@media (min-width: 1024px) { .b2 { padding-top: 112px; } }
.b2 :where(h2, h3, p, ol, ul, dl, dd) { margin: 0; }
.b2 :where(ol, ul) { padding: 0; list-style: none; }
.b2 a { color: inherit; text-decoration: none; }
.b2 .btn { color: var(--b-fg); }
.b2 :where(a, button):focus-visible { outline: var(--focus-width) solid var(--brand-600); outline-offset: 3px; }
.b2 .media__img { filter: none; }

.b2-grid { display: grid; grid-template-columns: minmax(0, 1fr); column-gap: var(--grid-gap-lg); }
.b2-grid > .b2-screen { order: 1; }
.b2-grid > .b2-eyebrow { order: 2; padding-top: var(--space-4); }
.b2-grid > .b2-h { order: 3; padding-top: var(--space-2); }
.b2-grid > .b2-marks { order: 4; display: none; }
.b2-grid > .b2-side { order: 5; padding-top: var(--space-4); }
.b2-grid > .b2-strip { order: 6; padding-top: var(--space-6); }

/* Antetítulo y titular: el titular manda, Archivo 500 al 75 % */
.b2-eyebrow { display: flex; flex-wrap: wrap; align-items: center; gap: 0 var(--space-1); color: var(--brand-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.5; }
.b2-sq { flex: none; width: 8px; height: 8px; background: var(--pk-azul); }
.b2-sep { color: var(--gray-700); }
.b2 .b2-h { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 3rem; line-height: .92; letter-spacing: -.025em; text-wrap: balance; color: var(--gray-900); }
.b2 .b2-h a { display: block; }
.b2 .b2-h a:hover .hs-w:not(.hs-key) > span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .08em; }
.b2 .b2-h a:hover .hs-key::before { background: var(--brand-700); }
.b2-marks { align-items: flex-end; justify-content: flex-end; gap: var(--space-3); }
@media (max-width: 1279px) { .b2-marks .bn-dots { display: none; } }

/* El reproductor: la única caja */
.b2-screen { min-width: 0; padding: var(--space-2); border-radius: var(--radius-card); background: var(--pk-marino); color: var(--white); }
.b2-player { display: grid; grid-template-columns: minmax(0, 1fr) auto; grid-template-areas: "scr scr" "prog prog" "bar ctl"; align-items: center; column-gap: var(--space-2); }
.b2 .b2-player > :is(iframe, .hero-stage__poster) { grid-area: scr; position: relative; inset: auto; display: block; width: 100%; height: auto; aspect-ratio: 16 / 9;
  border: 0; border-radius: var(--radius-media); overflow: hidden; background: var(--pk-hondo); }
.b2 .hero-stage__tap { display: none; }
.b2 .b2-poster .play { top: 50%; bottom: auto; left: 50%; }
.b2-prog { grid-area: prog; position: relative; height: 4px; margin: var(--space-2) var(--space-1) 0; border-radius: var(--radius-round); overflow: hidden; background: var(--pk-azul); }
.b2-prog > span { position: absolute; inset: 0; background: var(--pk-celeste); transform-origin: 0 50%; transform: scaleX(0); }
html[data-aire="si"] .b2-prog > span { transform: none; }
.b2-bar { grid-area: bar; display: flex; align-items: center; gap: var(--space-2); min-height: 56px; padding: 0 var(--space-1); }
.b2 .b2-chip { position: static; display: inline-flex; align-items: center; gap: var(--space-1); padding: 0; background: none; color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; white-space: nowrap; }
.b2 .b2-chip::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--pk-celeste); }
.b2 .hero-stage__chip--live { background: none; color: var(--white); }
.b2-dur { color: var(--brand-100); font-size: var(--fs-meta); font-variant-numeric: tabular-nums; }
html[data-aire="si"] .b2-dur { display: none; }
.b2 .b2-ctl:not([hidden]) { grid-area: ctl; position: static; display: flex; align-items: center; gap: var(--space-1); padding-right: var(--space-1); }
.b2 .b2-ctl :is(.hero-stage__sound, .hero-stage__pause) { border: 0; background: var(--brand-300); color: var(--pk-marino); }
.b2 .b2-ctl .hero-stage__sound { min-height: var(--touch-min); border-radius: var(--radius-round); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
@media (min-width: 768px) { .b2 .b2-ctl .hero-stage__sound { gap: var(--space-1); padding-inline: 12px 16px; } }
@media (hover: hover) and (pointer: fine) { .b2 .b2-ctl :is(.hero-stage__sound, .hero-stage__pause):not(:disabled):hover { background: var(--brand-100); color: var(--pk-marino); } }
.b2-screen :where(a, button):focus-visible { outline-color: var(--white); }

/* Columna de datos: botón y filas con filetes finos, sin cajas */
.b2-side { display: grid; align-content: start; gap: var(--space-3); min-width: 0; }
.b2-acts { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-1) var(--space-3); }
.b2 .btn--primary { --b-bg: var(--brand-900); --b-fg: var(--white); --b-disc: var(--brand-600); --b-disc-fg: var(--white); }
@media (hover: hover) and (pointer: fine) { .b2 .btn--primary:hover { --b-bg: var(--brand-800); --b-disc: var(--brand-600); --b-fg: var(--white); } }
.b2 .link-action { color: var(--brand-700); font-size: var(--fs-meta); text-decoration: none; }
.b2 .link-action .icon { color: var(--brand-600); }
.b2 .link-action:hover { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; text-decoration-color: currentColor; }
.b2-rows { display: grid; }
.b2-row { display: grid; gap: var(--space-1); padding: var(--space-2) 0; border-top: 1px solid var(--brand-100); }
.b2-row:last-child { border-bottom: 1px solid var(--brand-100); }
.b2-row dt { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.b2-row dt::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--pk-azul); }
.b2-row dd { display: grid; justify-items: start; gap: var(--space-half); }
.b2-big { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1.05; letter-spacing: -.01em; text-wrap: balance; }
.b2-mid { font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.4; }
.b2-small { color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.5; }
.b2 .b2-live { min-height: var(--touch-min); }
/* Recuadro del nombre del directo: marino con canto rasgado (acento suelto) */
.b2-lower { padding: var(--space-1) var(--space-3) var(--space-1) 12px; background: var(--pk-marino); color: var(--white); font-family: var(--font-display);
  font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.25rem; line-height: 1.2; clip-path: TORN_R; }

/* Tira de la escaleta: cuatro franjas con filete arriba */
.b2-sh { display: flex; align-items: center; gap: var(--space-2); color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium);
  font-stretch: 75%; font-size: 1.75rem; line-height: 1.1; letter-spacing: -.01em; }
.b2-slots { display: grid; gap: 0; margin-top: var(--space-3); }
.b2-slot { display: grid; grid-template-columns: 72px minmax(0, 1fr); column-gap: var(--space-2); row-gap: var(--space-half); padding: var(--space-2) 0; border-top: 1px solid var(--brand-100); }
.b2-time { grid-row: 1 / span 2; color: var(--pk-azul); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem;
  line-height: 1; font-variant-numeric: tabular-nums; }
.b2-st { color: var(--gray-900); font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.3; }
.b2-sd { color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.4; }
.b2-note { margin-top: var(--space-2); color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.4; }

@media (max-width: 767px) {
  .b2-acts .b2-cta { width: 100%; }
}
@media (min-width: 768px) {
  .b2-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .b2-grid > * { grid-column: 1 / -1; }
  .b2-grid > .b2-eyebrow { order: 1; padding-top: var(--space-2); }
  .b2-grid > .b2-h { order: 2; }
  .b2-grid > .b2-screen { order: 3; margin-top: var(--space-5); }
  .b2-grid > .b2-side { order: 4; }
  .b2 .b2-h { font-size: 4.5rem; }
  .b2-acts .b2-cta { width: auto; }
  .b2-rows { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .b2-row:nth-last-child(-n + 2) { border-bottom: 1px solid var(--brand-100); }
  .b2-row:last-child { grid-column: 1 / -1; }
  .b2-screen { padding: var(--space-3); }
  .b2-slots { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .b2-slot { grid-template-columns: minmax(0, 1fr); }
  .b2-time { grid-row: auto; margin-bottom: var(--space-1); }
  .b2-st { min-height: 2.6em; }
}
@media (min-width: 1024px) {
  .b2-grid { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .b2-grid > .b2-eyebrow { grid-column: 1 / -1; grid-row: 1; padding-top: 0; }
  .b2-grid > .b2-h { grid-column: 1 / -1; grid-row: 2; padding-top: var(--space-2); font-size: clamp(5rem, 1rem + 7.4vw, 8rem); }
  .b2-grid > .b2-marks { grid-column: 9 / 13; grid-row: 2; display: flex; align-self: end; padding-bottom: var(--space-1); }
  .b2-grid > .b2-screen { grid-column: 1 / 9; grid-row: 3; margin-top: var(--space-5); }
  .b2-grid > .b2-side { grid-column: 9 / 13; grid-row: 3; margin-top: var(--space-5); padding-top: 0; }
  .b2-grid > .b2-strip { grid-column: 1 / -1; grid-row: 4; padding-top: var(--space-8); }
  .b2-rows { grid-template-columns: minmax(0, 1fr); }
  .b2-row:last-child { grid-column: auto; }
  .b2-row:nth-last-child(-n + 2) { border-bottom: 0; }
  .b2-row:last-child { border-bottom: 1px solid var(--brand-100); }
  .b2-acts .b2-cta { width: 100%; }
  .b2-strip { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); align-items: start; }
  .b2-sh { grid-column: 1 / 4; padding-top: var(--space-2); }
  .b2-slots { grid-column: 4 / 13; grid-template-columns: repeat(4, minmax(0, 1fr)); margin-top: 0; }
  .b2-note { grid-column: 4 / 13; }
}
.b2 .tt-tira { padding-top: var(--space-6); }
@media (max-width: 1023px) { .b2 .tt-tira { padding-top: var(--space-4); } }
'''

MOTION = '''
/* Movimiento: el titular sube por su máscara una vez y la tira se dibuja; solo transform y opacidad */
@media (prefers-reduced-motion: no-preference) {
  .b2 .b2-h .hs-w > span { animation: b2-rise .7s var(--ease-out) both; animation-delay: calc(var(--i) * 50ms + 60ms); }
  .b2 .b2-h .hs-key::before { animation: b2-strip .5s var(--ease-out) .5s both; }
  @keyframes b2-rise { from { transform: translateY(105%); } }
  @keyframes b2-strip { from { transform: scaleX(0); } }
  .b2.is-playing .b2-prog > span { animation: b2-prog 6680s linear forwards; }
  .b2:has([data-hero-pause][aria-pressed="true"]) .b2-prog > span { animation-play-state: paused; }
  @keyframes b2-prog { to { transform: scaleX(1); } }
  .b2 .hero-stage__chip--live::before { animation: b2-beat 1.6s ease-in-out infinite; }
  @keyframes b2-beat { 50% { opacity: .25; } }
  .b2 .b2-poster .play { transition: transform var(--dur-base) var(--ease-out); }
  .b2 .b2-poster:hover .play { transform: scale(1.06); }
}
'''

PAIRS = [
    ("Titular", "gray-900 sobre papel", "gray-900", "white", 4.5),
    ("Titular", "palabra blanca sobre la tira brand-600", "white", "brand-600", 4.5),
    ("Antetítulo", "brand-700 sobre papel", "brand-700", "white", 4.5),
    ("Antetítulo", "cuadrado azul del paquete sobre papel", "pk-azul", "white", 3),
    ("Reproductor", "rótulo blanco sobre marino", "white", "pk-marino", 4.5),
    ("Reproductor", "duración brand-100 sobre marino", "brand-100", "pk-marino", 4.5),
    ("Reproductor", "cuadrado y avance celeste sobre marino", "pk-celeste", "pk-marino", 3),
    ("Reproductor", "control brand-300 contra el marino", "brand-300", "pk-marino", 3),
    ("Reproductor", "texto del control marino sobre brand-300", "pk-marino", "brand-300", 4.5),
    ("Reproductor", "anillo de foco blanco sobre marino", "white", "pk-marino", 3),
    ("Filas", "rótulo brand-700 sobre papel", "brand-700", "white", 4.5),
    ("Filas", "texto secundario gray-700 sobre papel", "gray-700", "white", 4.5),
    ("Filas", "nombre blanco en el recuadro marino", "white", "pk-marino", 4.5),
    ("Botón", "cápsula marino contra el papel", "brand-900", "white", 3),
    ("Botón", "texto blanco de la cápsula", "white", "brand-900", 4.5),
    ("Botón", "icono blanco del disco brand-600", "white", "brand-600", 3),
    ("Escaleta", "hora azul del paquete sobre papel", "pk-azul", "white", 4.5),
    ("Acentos", "puntos celeste sobre papel (decorativo)", "pk-celeste", "white", 3),
    ("Barra flotante", "texto blanco sobre brand-800", "white", "brand-800", 4.5),
]

# Selectores que pueden llevar fondo o radio: el reproductor, el recuadro del nombre, los botones y los marcadores de 8 px
BOX_OK = ("b2-screen", "b2-player", "iframe", "hero-stage__poster", "b2-prog", "b2-ctl", "b2-lower", ".btn", "b2-sq", "::before", "b2-chip", "masthead__inner")


def check(page, hero, css):
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible) and not re.search(r"[—–]", css + hero), "guion largo"
    for bad in ("<b>", "<b ", "<strong", "<em", "<i>", "<i "):
        assert bad not in hero, f"«{bad}» en el hero"
    text = re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->|<svg.*?</svg>", "", hero, flags=re.S))
    assert not re.search(r"\b[A-ZÁÉÍÓÚÑ]{3,}\b", text), "mayúsculas sostenidas en el hero"
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "fw-bold", "fw-black", "fw-semibold", "gradient(", "blur(", "backdrop-filter",
                "drop-shadow", "text-shadow", "box-shadow", "mix-blend", "rgba(", "hsla(", "color-mix", "--junior-", "--sel-", "--color-live", "!important",
                "card-soft", "#000"):
        assert bad not in low, f"«{bad}» en el CSS"
    assert "bn-card" not in hero and "b2-card" not in hero, "card en el hero"
    for h in re.findall(r"#[0-9A-Fa-f]{3,8}\b", css):
        assert h.upper() in {v.upper() for v in PKG.values()}, f"color fuera de tokens y del paquete: {h}"
    assert not re.findall(r'(?:fill|stroke)="#', hero), "color literal en un SVG"
    outside = css.replace(MOTION, "")
    assert "animation" not in outside and "@keyframes" not in outside and "transition" not in outside, "movimiento fuera del bloque de movimiento"
    for body in re.findall(r"@keyframes[^{]*\{((?:[^{}]*\{[^{}]*\})*)\s*\}", MOTION):
        for prop in re.findall(r"([a-z-]+)\s*:", body):
            assert prop in ("transform", "opacity"), f"fotograma de {prop}"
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
            if prop in ("rotate", "transform", "scale", "translate", "clip-path") and any(x in s for x in ("b2-player", "iframe", "b2-screen")) and ".play" not in s:
                raise AssertionError(f"el video se gira, escala o recorta: {s} {prop}")
            if prop == "transition":
                assert all(p.strip().split(" ")[0] in ("transform", "opacity") for p in v.split(",")), f"transición de otra propiedad: {v}"
    scr = re.search(r"\.b2-player > :is\(iframe, \.hero-stage__poster\) \{([^}]*)\}", css)
    assert scr, "falta la regla de la pantalla"
    decl = dict((k.strip(), v.strip()) for k, v in re.findall(r"([a-z-]+)\s*:\s*([^;]+)", scr.group(1)))
    assert decl.get("width") == "100" + "%" and decl.get("height") == "auto" and decl.get("aspect-ratio") == "16 / 9", f"la pantalla no es 16:9 al 100 %: {decl}"
    assert "tt-cover" not in hero and 'class="hero-stage__frame' not in hero, "queda el marco recortado"
    tr = Tree()
    tr.feed(hero)
    for hook in ("data-hero-player", "data-hero-frame", "data-hero-poster", "data-hero-controls", "data-hero-chip", "data-hero-sound", "data-hero-pause"):
        assert hook in tr.found, f"falta {hook}"
    assert "data-hero-frame" in tr.found["data-hero-poster"][-1], "el póster no es hijo directo del marco"
    assert "data-hero-frame" in tr.found["data-hero-controls"][-1], "los controles no son hijos directos del marco"
    assert any("data-hero-player" in a for a in tr.found["data-hero-frame"]), "el marco no está dentro del reproductor"
    assert any("data-hero-player" in a for a in tr.found["data-hero-chip"]), "el rótulo no está dentro del reproductor"
    assert "hero-stage" in tr.found["data-hero-frame"][0].get("class", "").split(), "el reproductor no está en .hero-stage"
    for t in ('id="hero-title"', f"Video: {TITLE}", "<span>nadie</span>", "Ver el programa", "Todos los programas", "Último programa", HOST, DUR,
              SCHED_LONG, NEXT_DATE, NEXT_DESC, ROLE, LIVE_DESC, NOTE, "only-aire", "only-fuera", "data-tira", "Así va cada mañana", "Próximo programa"):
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


# ============================================================================ salida
if __name__ == "__main__":
    TABLE = []
    for where, what, a, b, need in PAIRS:
        c = cr(a, b)
        assert c >= need, f"contraste {where} {what}: {c:.2f}"
        TABLE.append((where, what, a, b, c, need))
    h = hero()
    css = (CSS + MOTION).replace("TORN_R", torn_right())
    page = SRC[:H0] + h + SRC[H1:]
    check(page, h, css)
    page = page.replace("<body>", '<body class="b2-page">', 1)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", "<title>Hero «Escaleta sin cajas» (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / "bento-2.html").write_text(page, encoding="utf-8")
    print("ok bento-2.html")
    if "--tabla" in sys.argv:
        for r in TABLE:
            print(f"{r[0]:15} {r[1]:44} {r[2]:>10} sobre {r[3]:<10} {r[4]:5.2f}:1 (mín. {r[5]})")
