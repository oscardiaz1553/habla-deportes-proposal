#!/usr/bin/env python3
"""Hero «reproductor»: html/nueva/opciones/reproductor-1..4.html (la Home completa con un hero nuevo).

Encargo: el hero aprobado (sala a sangre con el video a 2,39:1 bajo la barra flotante) recorta el video
(pages.css, .tt-cover: el iframe se agranda a max(100cqw, 177.78cqh) para cubrir una pantalla más ancha
que 16:9) y le pone encima la barra, el titular y los controles. Aquí el video se ve completo: una pantalla
exactamente 16:9 con el iframe al 100 % de ancho y alto, dentro de un reproductor oscuro (brand-900) de
esquinas --radius-panel, y la barra flotante en su color normal sobre el papel. Cuatro composiciones:

  1 · Escenario: titular y botón sobre papel; debajo, un gran panel oscuro con la pantalla centrada y, en
      el mismo panel, la ficha y los tres videos anteriores en una fila.
  2 · Reproductor y panel: reproductor oscuro a 8 columnas y, a la derecha, una card azul suave
      (--card-soft) con el titular, la ficha y el botón; los anteriores en fila bajo el reproductor.
  3 · Sala: banda oscura a todo el ancho con esquinas muy redondeadas abajo; la pantalla grande y
      centrada, el titular centrado debajo sobre el oscuro; los anteriores como cartelera de tres
      tarjetas verticales sobre papel.
  4 · Lista de reproducción: titular y ficha sobre papel; reproductor oscuro con barra propia (avance,
      1:51:20, sonido y pausa) y a la derecha la columna oscura «A continuación».

Controles (sonido y pausa) en una franja propia bajo la pantalla, nunca sobre la imagen. Como el texto ya
no está encima del video, la ocultación del texto al reproducir (data-hero-text, main.js §8) no se usa:
el atributo lo sigue poniendo main.js, pero ninguna regla de estas páginas reacciona a él.
Ganchos de main.js §8: [data-hero-poster] y [data-hero-controls] son hijos directos de [data-hero-frame]
(main.js inserta el iframe antes del póster y el botón de toque antes de los controles), todo dentro de
[data-hero-player] y este dentro de .hero-stage.

No toca la Home, nueva-src, los CSS compartidos ni main.js: estilos en un <style> propio por página.
Uso: python3 propuesta/nueva/portada-opciones/gen_reproductor_opciones.py [1 2 3 4] [--tabla]"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOTAL = HERE / "gen_total_opciones.py"
_src = TOTAL.read_text(encoding="utf-8")
_cut = _src.index("\nARGS = sys.argv")
T = {"__file__": str(TOTAL), "__name__": "gen_total_defs"}
exec(compile(_src[:_cut], str(TOTAL), "exec"), T)  # solo definiciones: no escribe nada
ROOT, OUT, fix_paths = T["ROOT"], T["OUT"], T["fix_paths"]
ANT, TITLE, HOST, SCHED, DUR = T["ANT"], T["TITLE"], T["HOST"], T["SCHED"], T["DUR"]
SRC = (ROOT / "index.html").read_text(encoding="utf-8")


def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


# ============================================================================ piezas tomadas de la Home
H0 = SRC.index("<!-- M1 · Hero")
H1 = SRC.index('\n<div class="container home">')
HERO_OLD = SRC[H0:H1]
_p0 = HERO_OLD.index('<a class="hero-stage__poster"')
POSTER = HERO_OLD[_p0:HERO_OLD.index("</a>", _p0) + 4].replace('class="hero-stage__poster"', 'class="hero-stage__poster rp-poster"')
_c0 = HERO_OLD.index('<div class="hero-stage__controls')
CONTROLS = HERO_OLD[_c0:HERO_OLD.index("</button></div>", HERO_OLD.index("data-hero-pause", _c0)) + len("</button></div>")]
CONTROLS = CONTROLS.replace('class="hero-stage__controls tt-ctl"', 'class="hero-stage__controls rp-ctl"')
_tw = HERO_OLD.index('<div class="container tt-tira t1-tira" id="t1-next">')
TIRA_WRAP = HERO_OLD[_tw:HERO_OLD.rindex("</section>")].rstrip()
assert TIRA_WRAP.endswith("</div>") and '<section class="tira"' in TIRA_WRAP
PLAYER_ATTRS = 'data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA"'
assert PLAYER_ATTRS in HERO_OLD
CHIP = '<span class="hero-stage__chip rp-chip" data-hero-chip>Último programa</span>'
TIME = f'<span class="rp-time"><span class="visually-hidden">Duración: </span>{DUR}</span>'


def title(cls, brk=None):
    """brk: índice de la palabra tras la que va un salto de línea (.rp-br, se puede anular por CSS)."""
    words = TITLE.split(" ")
    out = []
    for i, w in enumerate(words):
        out.append(f'<span class="hs-w{" hs-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>')
        if brk is not None and i == brk:
            out.append('<br class="rp-br">')
    spans = " ".join(out).replace(' <br class="rp-br"> ', '<br class="rp-br">')
    return (f'<h2 class="rp-title {cls}" id="hero-title"><a href="video.html"><span class="visually-hidden">Video: {TITLE}</span>'
            f'<span aria-hidden="true">{spans}</span></a></h2>')


def button(dark=False):
    return (f'<a class="btn btn--primary btn--lg btn--wide{" btn--on-dark" if dark else ""} rp-btn" href="video.html">'
            f'{ico("play-fill")}Ver el programa</a>')


ALL = f'<a class="link-action rp-all" href="videos.html"><span class="btn__txt">Todos los programas</span>{ico("arrow-right")}</a>'
CREDITS = (f'<dl class="rp-cr"><div><dt>Conduce</dt><dd>{HOST}</dd></div>'
           f'<div><dt>Emisión</dt><dd>{SCHED}</dd></div></dl>')


def items(shape="wide"):
    """shape 'wide': miniatura 16:9 con el título al lado (o debajo en el carril móvil); 'tall': cartel 3:4."""
    out = []
    for a in ANT:
        out.append(f'<li class="rp-v rp-v--{shape}"><a class="rp-va" href="video.html"><span class="rp-vth">'
                   f'<img src="assets/img/{a["img"]}" alt="" width="{a["w"]}" height="{a["h"]}" style="--focus: {a["f"]}" loading="lazy" decoding="async"></span>'
                   f'<span class="rp-vc"><span class="rp-vt">{a["t"]}</span>'
                   f'<span class="rp-vd"><span class="visually-hidden">Duración: </span>{a["dur"]}</span></span></a></li>')
    return "".join(out)


def ant(cls, head="Videos anteriores", shape="wide", hid="rp-ant-t"):
    return (f'<nav class="rp-ant {cls}" aria-labelledby="{hid}"><div class="rp-ant-h"><h3 class="rp-ant-t" id="{hid}">{head}</h3>{ALL}</div>'
            f'<ol class="rp-ant-l" role="list">{items(shape)}</ol></nav>')


def player(prog=False, chip=True, extra=""):
    """La pantalla 16:9 (iframe y póster en la misma celda) y, debajo, la franja: rótulo, duración y controles.
    chip=False: el rótulo va fuera de la franja (lo pone la composición). extra: piezas hijas directas del marco."""
    pr = '<div class="rp-prog" aria-hidden="true"><span></span></div>' if prog else ""
    return (f'<div class="rp-player" data-hero-frame>{POSTER}{pr}{extra}'
            f'<div class="rp-bar">{CHIP if chip else ""}{TIME}</div>{CONTROLS}</div>')


CUE = (f'<a class="rp-cue" href="#t1-next"><span>Partidos de la fecha 19</span>{ico("caret-down", "icon rp-cue-i")}</a>')


def comment(name, what):
    return (f"<!-- M1 · Hero «{name}» (propuesta reproductor): {what} Video: main.js §8 (autoplay silenciado, sonido y pausa en la\n"
            "     franja del reproductor, rótulo «En vivo» al aire). Sin JS, con «reducir movimiento» o en ahorro de datos: póster con play.\n"
            "     Tira de partidos: datos de Datafactory. -->\n")


# ============================================================================ las cuatro composiciones
def hero1():
    return (comment("Escenario", "titular y botón sobre papel; panel oscuro con la pantalla 16:9 centrada y, en el mismo\n"
                    "     panel, la ficha y los videos anteriores.") +
            '<section class="hero-stage rp rp1" data-module="M1" aria-labelledby="hero-title">\n'
            '  <div class="container rp1-wrap">\n'
            f'    <div class="rp1-head">{title("rp1-title")}<p class="rp-act rp1-act">{button()}</p></div>\n'
            f'    <div class="rp-dark rp1-stage" {PLAYER_ATTRS}>{player()}</div>\n'
            f'    <div class="rp-dark rp1-foot">{CREDITS}{ant("rp1-ant")}</div>\n'
            '  </div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


def hero2():
    return (comment("Reproductor y panel", "reproductor oscuro a 8 columnas, card azul suave con titular, ficha y\n"
                    "     botón a la derecha; videos anteriores en fila bajo el reproductor.") +
            '<section class="hero-stage rp rp2" data-module="M1" aria-labelledby="hero-title">\n'
            '  <div class="container rp2-grid">\n'
            f'    <div class="rp-dark rp2-box" {PLAYER_ATTRS}>{player()}</div>\n'
            f'    <div class="rp2-card">{title("rp2-title")}{CREDITS}'
            f'<p class="rp-act rp2-act">{button()}</p></div>\n'
            f'    {ant("rp2-ant")}\n'
            '  </div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


def hero3():
    return (comment("Sala", "banda oscura a todo el ancho con las esquinas inferiores muy redondeadas, pantalla 16:9\n"
                    "     centrada, titular centrado debajo sobre el oscuro; cartelera de videos anteriores sobre papel.") +
            '<section class="hero-stage rp rp3" data-module="M1" aria-labelledby="hero-title">\n'
            f'  <div class="rp-dark rp3-band" {PLAYER_ATTRS}><div class="container rp3-in">\n'
            f'    {player()}\n'
            f'    <div class="rp3-copy">{title("rp3-title")}{CREDITS}<p class="rp-act rp3-act">{button(dark=True)}</p></div>\n'
            f'    {CUE}\n'
            '  </div></div>\n'
            f'  <div class="container rp3-bill">{ant("rp3-ant", shape="tall")}</div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


def hero4():
    return (comment("Lista de reproducción", "titular y ficha sobre papel; reproductor oscuro con barra propia (avance,\n"
                    "     duración, sonido y pausa) y columna oscura «A continuación».") +
            '<section class="hero-stage rp rp4" data-module="M1" aria-labelledby="hero-title">\n'
            '  <div class="container rp4-grid">\n'
            f'    <div class="rp-dark rp4-box" {PLAYER_ATTRS}>{player(prog=True)}</div>\n'
            f'    <div class="rp4-head">{title("rp4-title")}<div class="rp4-meta">{CREDITS}<p class="rp-act rp4-act">{button()}</p></div></div>\n'
            f'    {ant("rp-dark rp4-next", head="A continuación")}\n'
            '  </div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


# ============================================================================ CSS común
COMMON = '''
/* ===== Hero reproductor: base común (Archivo/Inter 400/500, planos, sin sombras, degradados, filtros ni bordes) ===== */
/* La barra flotante en su color normal: en la Home nace sin fondo en escritorio; aquí va sobre papel y conserva su brand-800 */
@media (hover: hover) and (pointer: fine) and (min-width: 1024px) {
  html[data-page="index"] body.rp-page .site-header .masthead__inner { background: var(--brand-800); }
}
.rp { position: relative; isolation: isolate; overflow-x: clip; padding-top: 88px; color: var(--gray-900); --pad: var(--space-1); --gap: var(--space-3); }
@media (min-width: 600px) { .rp { --pad: var(--space-2); } }
@media (min-width: 1024px) { .rp { padding-top: 96px; --pad: var(--space-3); } }
.rp :where(h2, h3, p, ol, ul, dl, dd) { margin: 0; }
.rp :where(ol, ul) { padding: 0; list-style: none; }
.rp a { color: inherit; text-decoration: none; }
.rp :where(a, button):focus-visible { outline: var(--focus-width) solid var(--brand-600); outline-offset: 3px; }
.rp .rp-dark { background: var(--brand-900); color: var(--white); border-radius: var(--radius-panel); }
.rp .rp-dark :where(a, button):focus-visible { outline-color: var(--white); }

/* Reproductor: pantalla exactamente 16:9; iframe y póster en la misma celda, al 100 % de ancho y alto.
   Debajo, la franja: rótulo y duración a la izquierda, sonido y pausa a la derecha (nunca sobre la imagen). */
.rp .rp-player { display: grid; grid-template-columns: minmax(0, 1fr) auto; grid-template-areas: "scr scr" "prog prog" "bar ctl"; align-items: center; column-gap: var(--space-2); }
.rp .rp-player > :is(iframe, .hero-stage__poster) { grid-area: scr; position: relative; inset: auto; display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; border: 0; border-radius: var(--radius-media); overflow: hidden; background: var(--brand-800); }
.rp .hero-stage__tap { display: none; }
.rp .media__img, .rp .rp-vth img { filter: none; }
.rp .rp-poster .play { top: 50%; bottom: auto; left: 50%; }
.rp .rp-poster:focus-visible { outline-offset: 4px; }
.rp .rp-bar { grid-area: bar; display: flex; align-items: center; gap: var(--space-2); min-width: 0; min-height: 56px; }
.rp .rp-chip { position: static; display: inline-flex; align-items: center; gap: var(--space-1); padding: 0; background: none; color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; white-space: nowrap; }
.rp .rp-chip::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--brand-300); }
.rp .hero-stage__chip--live { background: none; color: var(--white); }
.rp .rp-time { color: var(--brand-100); font-size: var(--fs-meta); line-height: 1.3; font-variant-numeric: tabular-nums; }
html[data-aire="si"] .rp .rp-time { display: none; }
.rp .rp-ctl:not([hidden]) { grid-area: ctl; position: static; display: flex; align-items: center; gap: var(--space-1); }
.rp .rp-ctl :is(.hero-stage__sound, .hero-stage__pause) { border: 0; background: var(--brand-300); color: var(--brand-900); }
.rp .rp-ctl .hero-stage__sound { min-height: var(--touch-min); border-radius: var(--radius-round); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
@media (min-width: 768px) { .rp .rp-ctl .hero-stage__sound { gap: var(--space-1); padding-inline: 12px 16px; } }
.rp .rp-ctl :is(.hero-stage__sound, .hero-stage__pause):active { transform: scale(.97); }
@media (hover: hover) and (pointer: fine) {
  .rp .rp-ctl :is(.hero-stage__sound, .hero-stage__pause):not(:disabled):hover { background: var(--brand-100); color: var(--brand-900); }
}
/* Barra de avance (opción 4): dura lo que el programa y se detiene con la pausa; al aire, llena */
.rp .rp-prog { grid-area: prog; position: relative; height: 4px; margin-top: var(--space-2); border-radius: var(--radius-round); overflow: hidden; background: var(--brand-700); }
.rp .rp-prog > span { position: absolute; inset: 0; background: var(--brand-300); transform-origin: 0 50%; transform: scaleX(0); }
html[data-aire="si"] .rp .rp-prog > span { transform: none; }

/* Titular: Archivo 500 al 75 % de anchura; «nadie» sobre la tira azul irregular de la casa (.hs-key) */
.rp .rp-title { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; line-height: .94; letter-spacing: -.02em; text-wrap: balance;
  color: var(--gray-900); font-size: 2.5rem; }
.rp .rp-title a { display: block; }
.rp .rp-title a:focus-visible { outline-offset: 6px; }
.rp .rp-title a:hover .hs-w:not(.hs-key) > span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .08em; }
.rp .rp-title a:hover .hs-key::before { background: var(--brand-700); }
.rp .rp-dark .rp-title { color: var(--white); }

/* Ficha */
.rp .rp-cr { display: flex; flex-wrap: wrap; gap: var(--space-1) var(--space-4); font-size: var(--fs-meta); line-height: 1.35; }
.rp .rp-cr > div { display: grid; gap: var(--space-half); }
.rp .rp-cr dt { color: var(--gray-700); }
.rp .rp-cr dd { color: var(--gray-900); font-weight: var(--fw-medium); }
.rp .rp-dark .rp-cr dt { color: var(--brand-100); }
.rp .rp-dark .rp-cr dd { color: var(--white); }

/* Botón principal: cápsula marino brand-900 con el disco brand-600 sobre papel y azul suave.
   Sobre el oscuro, la variante on-dark en un tono visible: cápsula brand-300 con texto brand-900 (8,1:1). */
.rp .btn--primary { --b-bg: var(--brand-900); --b-fg: var(--white); --b-disc: var(--brand-600); --b-disc-fg: var(--white); color: var(--b-fg); }
.rp .rp-dark .btn--primary { --b-bg: var(--brand-300); --b-fg: var(--brand-900); --b-disc: var(--brand-600); --b-disc-fg: var(--white); }
@media (hover: hover) and (pointer: fine) {
  .rp .btn--primary:hover { --b-bg: var(--brand-800); --b-disc: var(--brand-600); --b-fg: var(--white); }
  .rp .rp-dark .btn--primary:hover { --b-bg: var(--brand-100); --b-disc: var(--brand-600); --b-fg: var(--brand-900); }
}
/* Secundario: texto con flecha, subrayado solo al pasar; en móvil, círculo tonal (solo icono) */
.rp .link-action { color: var(--brand-700); text-decoration: none; }
.rp .link-action .icon { color: var(--brand-600); }
.rp .link-action:hover { color: var(--brand-700); text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; text-decoration-color: currentColor; }
.rp .rp-dark .link-action, .rp .rp-dark .link-action:hover { color: var(--white); }
.rp .rp-dark .link-action .icon { color: var(--brand-300); }
@media (max-width: 767px) {
  .rp .rp-dark .link-action:has(> .btn__txt) { background: var(--brand-300); }
  .rp .rp-dark .link-action:has(> .btn__txt) .icon { color: var(--brand-900); }
}

/* Videos anteriores */
.rp .rp-ant { display: grid; gap: var(--space-2); min-width: 0; }
.rp .rp-ant-h { display: flex; align-items: center; justify-content: space-between; gap: var(--space-2); min-height: var(--touch-min); }
.rp .rp-ant-t { font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.3; }
.rp .rp-va { display: grid; gap: 12px; align-content: start; }
.rp .rp-vth { position: relative; display: block; overflow: hidden; aspect-ratio: 16 / 9; border-radius: var(--radius-media); background: var(--brand-100); }
.rp .rp-dark .rp-vth { background: var(--brand-800); }
.rp .rp-vth img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.rp .rp-vc { display: grid; gap: var(--space-half); align-content: start; min-width: 0; }
.rp .rp-vt { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; text-wrap: pretty; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.rp .rp-vd { color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.3; font-variant-numeric: tabular-nums; }
.rp .rp-dark .rp-vd { color: var(--brand-100); }
.rp .rp-va:hover .rp-vt { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.rp .rp-va:focus-visible { outline: 0; }
.rp .rp-va:focus-visible .rp-vth { outline: var(--focus-width) solid var(--brand-600); outline-offset: 3px; }
.rp .rp-dark .rp-va:focus-visible .rp-vth { outline-color: var(--white); }
/* Móvil: carril deslizable con imán que sangra hasta el borde de su contenedor */
@media (max-width: 767px) {
  .rp .rp-ant-l { display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; overscroll-behavior-x: contain;
    margin-inline: calc(-1 * var(--bleed, var(--page-margin))); padding-inline: var(--bleed, var(--page-margin)); scroll-padding-inline: var(--bleed, var(--page-margin)); }
  .rp .rp-ant-l::-webkit-scrollbar { display: none; }
  .rp .rp-ant-l > li { flex: 0 0 168px; scroll-snap-align: start; }
}
@media (min-width: 768px) {
  .rp .rp-ant-l { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-3); }
}

/* Señal para bajar a los partidos */
.rp .rp-cue { display: inline-flex; align-items: center; gap: var(--space-1); min-height: var(--touch-min); color: var(--brand-100); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.rp .rp-cue:hover { color: var(--white); text-decoration: underline; text-underline-offset: 4px; }
.rp .rp-cue-i { width: 20px; height: 20px; color: var(--brand-300); }

.rp .tt-tira { padding-top: var(--space-4); scroll-margin-top: 96px; }
@media (max-width: 1023px) { .rp .tt-tira { padding-top: var(--space-3); } }

/* Nota de la opción (al pie de la página) */
.rp-note { margin-top: var(--space-8); padding: var(--space-4) 0 0; display: grid; gap: var(--space-2); max-width: 72ch; color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.5; }
.rp-note h2 { margin: 0; font-size: var(--fs-title-md); font-weight: var(--fw-medium); color: var(--gray-900); }
.rp-note p { margin: 0; }
.rp-note nav { display: flex; flex-wrap: wrap; gap: 0 var(--space-3); }
.rp-note a { display: inline-flex; align-items: center; gap: var(--space-half); min-height: var(--touch-min); color: var(--brand-700); font-weight: var(--fw-medium); text-decoration: none; }
.rp-note a:hover { text-decoration: underline; text-underline-offset: 4px; }
.rp-note a[aria-current] { color: var(--gray-900); }
.rp-note .icon { width: 16px; height: 16px; }
'''

MOTION = '''
/* Movimiento: solo transform y opacidad, y nada con «reducir movimiento» */
@media (prefers-reduced-motion: no-preference) {
  .rp .rp-vth img { transition: transform var(--dur-base) var(--ease-out); }
  .rp .rp-va:hover .rp-vth img { transform: scale(1.04); }
  .rp .rp-ctl :is(.hero-stage__sound, .hero-stage__pause) { transition: transform var(--dur-fast) var(--ease-out); }
  .rp .rp-poster .play { transition: transform var(--dur-base) var(--ease-out); }
  .rp .rp-poster:hover .play { transform: scale(1.06); }
  .rp.is-playing .rp-prog > span { animation: rp-prog 6680s linear forwards; }
  .rp:has([data-hero-pause][aria-pressed="true"]) .rp-prog > span { animation-play-state: paused; }
  @keyframes rp-prog { to { transform: scaleX(1); } }
  .rp .hero-stage__chip--live::before { animation: rp-beat 1.6s ease-in-out infinite; }
  @keyframes rp-beat { 50% { opacity: .25; } }
  .rp .rp-cue-i { animation: rp-nudge 1.2s ease-in-out 1s 3; }
  @keyframes rp-nudge { 50% { transform: translateY(4px); } }
}
'''

# ---------------------------------------------------------------- 1 · Escenario
CSS1 = '''
/* ===== 1 · Escenario =====
   Escritorio: titular (Archivo 500, 56 a 72 px) y botón a la derecha sobre papel; debajo, un panel oscuro
   de 32 px de radio hecho de dos piezas sin junta (reproductor + pie). La pantalla se centra en el panel:
   su ancho es el menor entre el panel y (alto de pantalla menos 440 px) por 16/9, así a 1440 × 900 se ven la
   barra, el reproductor completo y el comienzo de la tira. Pie: ficha (columnas 1 a 4) y anteriores (5 a 12).
   Móvil: primero el reproductor, luego titular y botón a ancho completo, luego el pie sobre papel. */
.rp1-wrap { display: flex; flex-direction: column; }
.rp1-head { order: 2; display: grid; gap: var(--space-2); padding-top: var(--space-3); }
.rp1-stage { order: 1; padding: var(--pad) var(--pad) var(--space-1); }
.rp .rp1-foot { order: 3; display: grid; gap: var(--space-3); padding-top: var(--space-4); background: none; color: var(--gray-900); }
.rp .rp1-foot .rp-cr dt { color: var(--gray-700); }
.rp .rp1-foot .rp-cr dd { color: var(--gray-900); }
.rp .rp1-foot .rp-vd { color: var(--gray-700); }
.rp .rp1-foot .rp-vth { background: var(--brand-100); }
.rp .rp1-foot .link-action { color: var(--brand-700); }
.rp .rp1-foot .link-action .icon { color: var(--brand-600); }
.rp .rp1-foot .rp-va:focus-visible .rp-vth { outline-color: var(--brand-600); }
.rp .rp1-foot :where(a, button):focus-visible { outline-color: var(--brand-600); }
@media (max-width: 767px) {
  .rp .rp1-foot .link-action:has(> .btn__txt) { background: var(--brand-100); }
  .rp .rp1-foot .link-action:has(> .btn__txt) .icon { color: var(--brand-600); }
}
@media (min-width: 768px) {
  .rp1-head { grid-template-columns: minmax(0, 1fr) auto; align-items: end; column-gap: var(--space-4); padding-top: var(--space-4); }
  .rp1-title { font-size: 3rem; }
  .rp1-act { padding-bottom: var(--space-half); }
}
@media (min-width: 1024px) {
  .rp1-head { order: 1; padding: 0 0 var(--space-3); }
  .rp .rp1-title { font-size: clamp(3.5rem, 2rem + 2.4vw, 4.5rem); max-width: 14em; }
  .rp1-stage { order: 2; padding: var(--space-3) var(--space-6) var(--space-1); border-radius: var(--radius-panel) var(--radius-panel) 0 0; }
  .rp1-stage .rp-player { width: min(100%, calc((100svh - 500px) * 16 / 9)); min-width: min(100%, 640px); margin-inline: auto; }
  .rp .rp1-foot { order: 3; margin-top: -1px; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); padding: var(--space-2) var(--space-6) var(--space-3);
    border-radius: 0 0 var(--radius-panel) var(--radius-panel); background: var(--brand-900); color: var(--white); }
  .rp .rp1-foot .rp-cr { grid-column: 1 / 5; display: grid; align-content: start; gap: var(--space-2); }
  .rp .rp1-foot .rp-ant { grid-column: 5 / 13; }
  .rp .rp1-foot .rp-cr dt, .rp .rp1-foot .rp-vd { color: var(--brand-100); }
  .rp .rp1-foot .rp-cr dd { color: var(--white); }
  .rp .rp1-foot .rp-vth { background: var(--brand-800); }
  .rp .rp1-foot .link-action, .rp .rp1-foot .link-action:hover { color: var(--white); }
  .rp .rp1-foot .link-action .icon { color: var(--brand-300); }
  .rp .rp1-foot :where(a, button):focus-visible, .rp .rp1-foot .rp-va:focus-visible .rp-vth { outline-color: var(--white); }
  .rp .rp1-foot .rp-ant { gap: var(--space-1); }
  .rp .rp1-foot .rp-ant-h { min-height: 24px; }
  .rp .rp1-foot .rp-ant-h .rp-all { margin-block: -10px; }
  .rp .rp1-foot .rp-ant-l { gap: var(--space-3); }
  .rp .rp1-foot .rp-va { grid-template-columns: 112px minmax(0, 1fr); gap: var(--space-2); }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .rp .rp1-foot { row-gap: var(--space-2); }
  .rp .rp1-foot .rp-cr { grid-column: 1 / -1; display: flex; gap: var(--space-1) var(--space-4); }
  .rp .rp1-foot .rp-cr > div { display: flex; gap: var(--space-1); }
  .rp .rp1-foot .rp-ant { grid-column: 1 / -1; }
}
'''

# ---------------------------------------------------------------- 2 · Reproductor y panel
CSS2 = '''
/* ===== 2 · Reproductor y panel =====
   Escritorio: retícula de 12; el reproductor oscuro ocupa 8 columnas y la card azul suave 4, a la misma
   altura que el reproductor (titular arriba; ficha y botón abajo). Los anteriores, en fila a todo el ancho. El ancho del reproductor se limita por el alto de la
   pantalla para que a 1440 × 900 asome la tira. Tableta (768 a 1023): reproductor a todo el ancho, card y
   anteriores debajo en dos columnas. Móvil: reproductor, card con botón a ancho completo, carril. */
.rp2-grid { display: grid; gap: var(--space-2); }
.rp2-box { padding: var(--pad) var(--pad) var(--space-1); }
.rp2-card { display: grid; gap: var(--space-3); align-content: start; padding: var(--space-4) var(--space-3); border-radius: var(--radius-card); background: var(--card-soft); }
.rp2-ant { padding-top: var(--space-1); }
@media (min-width: 768px) {
  .rp2-grid { grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); row-gap: var(--space-3); }
  .rp2-box { grid-column: 1 / -1; }
  .rp2-card { grid-column: 1 / 7; padding: var(--space-4); border-radius: var(--radius-panel); }
  .rp2-ant { grid-column: 7 / 13; padding-top: 0; }
  .rp2-ant .rp-ant-l { grid-template-columns: minmax(0, 1fr); gap: var(--space-2); }
  .rp2-ant .rp-va { grid-template-columns: 128px minmax(0, 1fr); gap: var(--space-2); }
  .rp .rp2-title { font-size: 3rem; }
}
@media (min-width: 1024px) {
  .rp2-grid { --pw: min(calc((100% - var(--grid-gap-lg)) * 8 / 12), calc((100svh - 352px) * 16 / 9 + 48px));
    grid-template-columns: minmax(0, var(--pw)) minmax(0, 1fr); grid-template-rows: auto auto; row-gap: var(--space-3); }
  .rp2-box { grid-column: 1; grid-row: 1; }
  .rp2-card { grid-column: 2; grid-row: 1; grid-template-rows: auto minmax(0, 1fr) auto; padding: var(--space-5) var(--space-4) var(--space-4); }
  .rp2-card > .rp-cr { align-self: end; }
  .rp2-ant { grid-column: 1 / -1; grid-row: 2; }
  .rp2-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--grid-gap-lg); }
  .rp2-ant .rp-va { grid-template-columns: 144px minmax(0, 1fr); gap: var(--space-2); }
  .rp .rp2-title { font-size: clamp(3rem, 1.6rem + 2.2vw, 4.25rem); }
  .rp2-card .btn--wide { width: 100%; justify-content: space-between; padding: 0 6px 0 var(--space-3); }
  .rp2-card .btn--wide > .icon { order: 2; }
}
'''

# ---------------------------------------------------------------- 3 · Sala
CSS3 = '''
/* ===== 3 · Sala =====
   Una banda brand-900 a todo el ancho que empieza bajo la barra, con las esquinas superiores en
   --radius-panel y las inferiores al doble (64 px en escritorio, 48 en móvil). Pantalla 16:9 grande y
   centrada con 32 px de respiro arriba; titular centrado debajo, ficha en una línea y botón on-dark.
   Debajo, centrada, la señal para bajar a los partidos. Luego, sobre papel, la cartelera: tres
   tarjetas verticales (cartel 3:4 con título debajo). Móvil: banda con 8 px de margen de página a cada
   lado, pantalla primero, titular y botón a ancho completo; cartelera en carril. */
.rp3-band { margin-inline: var(--space-1); padding: var(--space-1) 0 var(--space-4); border-radius: var(--radius-panel) var(--radius-panel) 48px 48px; }
.rp3-in { display: grid; gap: var(--space-3); padding-inline: var(--space-1); }
.rp3-copy { display: grid; gap: var(--space-2); }
.rp3-band .rp-cue { display: none; }
.rp3-bill { padding-top: var(--space-4); }
.rp3-ant .rp-vth { aspect-ratio: 3 / 4; }
@media (max-width: 767px) { .rp3-ant .rp-ant-l > li { flex-basis: 152px; } }
@media (min-width: 600px) {
  .rp3-band { margin-inline: 0; padding: var(--space-3) 0 var(--space-5); border-radius: var(--radius-panel) var(--radius-panel) 64px 64px; }
  .rp3-in { padding-inline: var(--page-margin-sm); }
}
@media (min-width: 768px) {
  .rp3-copy { justify-items: center; text-align: center; gap: var(--space-3); }
  .rp .rp3-title { font-size: 3rem; max-width: 14em; }
  .rp3-copy .rp-cr { justify-content: center; }
  .rp3-copy .rp-cr > div { display: flex; gap: var(--space-1); }
  .rp3-act .btn--wide { width: auto; }
  .rp3-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-3); }
}
@media (min-width: 1024px) {
  .rp3-band { padding: var(--space-4) 0 var(--space-2); }
  .rp3-in { position: relative; padding-inline: var(--page-margin-lg); gap: var(--space-3); }
  .rp3-in > .rp-player { width: min(100%, calc((100svh - 480px) * 16 / 9)); min-width: min(100%, 640px); margin-inline: auto; }
  .rp .rp3-title { font-size: clamp(3rem, 1.4rem + 2.4vw, 4.25rem); max-width: 18em; }
  .rp3-copy { grid-template-columns: auto auto; justify-content: center; align-items: center; column-gap: var(--space-5); row-gap: var(--space-2); }
  .rp3-copy > .rp-title { grid-column: 1 / -1; justify-self: center; }
  .rp3-copy .rp-cr { justify-content: flex-start; }
  .rp3-band .rp-cue { display: inline-flex; justify-self: center; margin-top: calc(-1 * var(--space-2)); }
  .rp3-bill { padding-top: var(--space-5); }
  .rp3-ant { grid-template-columns: 260px minmax(0, 1fr); column-gap: var(--grid-gap-lg); align-items: start; }
  .rp3-ant .rp-ant-h { flex-direction: column; align-items: flex-start; justify-content: flex-start; }
  .rp3-ant .rp-ant-t { font-family: var(--font-display); font-stretch: 75%; font-size: 2rem; line-height: 1; letter-spacing: -.02em; color: var(--brand-700); }
  .rp3-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 220px)); gap: var(--space-3); }
}
'''

# ---------------------------------------------------------------- 4 · Lista de reproducción
CSS4 = '''
/* ===== 4 · Lista de reproducción =====
   Una sola retícula. Escritorio: fila 1, titular a la izquierda y ficha con botón a la derecha, sobre
   papel; fila 2, el reproductor oscuro con su barra propia (avance de 4 px, rótulo, 1:51:20, sonido y
   pausa) y la columna oscura «A continuación» con los tres anteriores en lista con miniaturas. El ancho
   del reproductor se limita por el alto de la pantalla y la columna toma el resto (mín. 320).
   Móvil y tableta: reproductor, titular con ficha y botón, y la lista debajo (en tableta, en tres). */
.rp4-grid { display: grid; gap: var(--space-3); }
.rp4-box { padding: var(--pad) var(--pad) var(--space-1); }
.rp4-head { display: grid; gap: var(--space-2); }
.rp4-meta { display: grid; gap: var(--space-3); }
.rp4-next { padding: var(--space-2) var(--space-2) var(--space-3); --bleed: var(--space-2); }
.rp4-next .rp-ant-h { flex-wrap: wrap; column-gap: var(--space-2); row-gap: 0; }
.rp4-next .rp-ant-t { white-space: nowrap; }
@media (min-width: 768px) {
  .rp4-head { grid-template-columns: minmax(0, 1fr) auto; align-items: end; column-gap: var(--space-4); }
  .rp .rp4-title { font-size: 3rem; }
  .rp4-meta { justify-items: end; gap: var(--space-2); }
  .rp4-next { padding: var(--space-3); }
}
@media (min-width: 1024px) {
  .rp4-grid { --pw: min(calc(100% - 320px - var(--grid-gap-lg)), calc((100svh - 440px) * 16 / 9 + 48px));
    grid-template-columns: minmax(0, var(--pw)) minmax(320px, 1fr); column-gap: var(--grid-gap-lg); row-gap: var(--space-3); align-items: stretch; }
  .rp4-head { grid-column: 1 / -1; grid-row: 1; }
  .rp4-box { grid-column: 1; grid-row: 2; }
  .rp4-next { grid-column: 2; grid-row: 2; grid-template-rows: auto minmax(0, 1fr) auto; padding: var(--space-3); }
  .rp4-next .rp-ant-h { display: contents; }
  .rp4-next .rp-ant-t { align-self: start; }
  .rp4-next .rp-ant-l { order: 2; align-content: space-between; }
  .rp4-next .rp-all { order: 3; justify-self: start; }
  .rp .rp4-title { font-size: clamp(3rem, 1.6rem + 2vw, 4rem); max-width: 13em; }
  .rp4-meta { grid-auto-flow: column; align-items: center; gap: var(--space-4); }
  .rp4-meta .rp-cr { flex-wrap: nowrap; }
  .rp4-next .rp-ant-l { grid-template-columns: minmax(0, 1fr); gap: var(--space-2); }
  .rp4-next .rp-va { grid-template-columns: 104px minmax(0, 1fr); gap: 12px; align-items: start; }
}
@media (min-width: 1280px) { .rp4-next .rp-va { grid-template-columns: 168px minmax(0, 1fr); gap: var(--space-2); } }
'''

OPTS = {
    1: ("Escenario", hero1, CSS1,
        "Titular y botón sobre papel; debajo, un gran panel oscuro que es el escenario: la pantalla 16:9 centrada con "
        "aire a los lados y, en el mismo panel, la ficha y los tres videos anteriores en una fila. Es la que más se "
        "parece al hero aprobado (sala, créditos, cartelera), pero con el video entero y el texto fuera de la imagen."),
    2: ("Reproductor y panel", hero2, CSS2,
        "Reproductor oscuro a 8 columnas y, a la derecha, una card azul suave con el titular, la ficha y el botón, del "
        "mismo sistema que el resto de la Home. Los videos anteriores, en fila bajo el reproductor. Lectura de medio: "
        "el video y su ficha, lado a lado."),
    3: ("Sala", hero3, CSS3,
        "Una banda oscura de ancho completo con las esquinas inferiores muy redondeadas: pantalla grande y centrada con "
        "marco de respiro y, debajo, el titular centrado sobre el oscuro, como la carátula de un estreno. Los anteriores, "
        "en cartelera de tres tarjetas verticales sobre papel."),
    4: ("Lista de reproducción", hero4, CSS4,
        "El lenguaje de una plataforma de video: reproductor oscuro con barra propia (avance, duración, sonido y pausa) y "
        "a la derecha la columna oscura «A continuación». Titular y ficha arriba, sobre papel."),
}


def note(n):
    name, _, _, logic = OPTS[n]
    nav = "".join(
        (f'<a href="reproductor-{k}.html" aria-current="page">{k}. {OPTS[k][0]}</a>' if k == n else
         f'<a href="reproductor-{k}.html">{k}. {OPTS[k][0]}{ico("caret-right")}</a>') for k in OPTS)
    return (f'\n  <section class="rp-note" aria-labelledby="rp-note-t"><h2 id="rp-note-t">Hero reproductor, opción {n} de 4: {name}</h2>'
            f'<p>{logic}</p><p>En las cuatro, la pantalla es exactamente 16:9 y el iframe ocupa el 100 % de su ancho y alto: el video '
            'se ve entero, sin recorte. La barra flotante va en su color normal sobre el papel y los controles del video, en la franja '
            'bajo la imagen.</p><nav aria-label="Opciones de hero reproductor">{nav}</nav></section>\n')


# ============================================================================ contraste
HEX = {"white": "#FFFFFF", "brand-50": "#EDF2F7", "brand-100": "#D8E3ED", "brand-300": "#9FBAD3", "brand-600": "#294D6E",
       "brand-700": "#203E5A", "brand-800": "#183148", "brand-900": "#0F2133", "gray-700": "#3B4856", "gray-900": "#111C27"}


def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def cr(a, b):
    x, y = sorted((lum(HEX[a]), lum(HEX[b])))
    return (y + .05) / (x + .05)


PAIRS = [
    ("Reproductor", "rótulo «Último programa» / «En vivo»", "white", "brand-900", 4.5),
    ("Reproductor", "cuadrado del rótulo", "brand-300", "brand-900", 3),
    ("Reproductor", "duración 1:51:20", "brand-100", "brand-900", 4.5),
    ("Reproductor", "control de sonido y pausa contra el panel", "brand-300", "brand-900", 3),
    ("Reproductor", "texto e icono del control", "brand-900", "brand-300", 4.5),
    ("Reproductor", "control al pasar (texto)", "brand-900", "brand-100", 4.5),
    ("Reproductor", "avance contra la pista (opción 4)", "brand-300", "brand-700", 3),
    ("Reproductor", "anillo de foco", "white", "brand-900", 3),
    ("Panel oscuro", "titular (opción 3)", "white", "brand-900", 4.5),
    ("Panel oscuro", "palabra sobre la tira", "white", "brand-600", 4.5),
    ("Panel oscuro", "ficha: rótulo / dato", "brand-100", "brand-900", 4.5),
    ("Panel oscuro", "título de video anterior", "white", "brand-900", 4.5),
    ("Panel oscuro", "icono de «Todos los programas»", "brand-300", "brand-900", 3),
    ("Panel oscuro", "botón on-dark contra el panel", "brand-300", "brand-900", 3),
    ("Panel oscuro", "texto del botón on-dark", "brand-900", "brand-300", 4.5),
    ("Panel oscuro", "icono del disco on-dark", "white", "brand-600", 3),
    ("Panel oscuro", "disco contra la cápsula on-dark", "brand-600", "brand-300", 3),
    ("Panel oscuro", "botón on-dark al pasar (texto)", "brand-900", "brand-100", 4.5),
    ("Panel oscuro", "secundario móvil: icono sobre círculo", "brand-900", "brand-300", 3),
    ("Papel", "titular", "gray-900", "white", 4.5),
    ("Papel", "palabra sobre la tira", "white", "brand-600", 4.5),
    ("Papel", "ficha: rótulo", "gray-700", "white", 4.5),
    ("Papel", "enlace «Todos los programas»", "brand-700", "white", 4.5),
    ("Papel", "cápsula marino contra el papel", "brand-900", "white", 3),
    ("Papel", "texto de la cápsula", "white", "brand-900", 4.5),
    ("Papel", "texto de la cápsula al pasar", "white", "brand-800", 4.5),
    ("Papel", "icono del disco", "white", "brand-600", 3),
    ("Papel", "secundario móvil: icono sobre círculo", "brand-600", "brand-100", 3),
    ("Papel", "anillo de foco", "brand-600", "white", 3),
    ("Azul suave (2)", "titular", "gray-900", "brand-50", 4.5),
    ("Azul suave (2)", "ficha: rótulo", "gray-700", "brand-50", 4.5),
    ("Azul suave (2)", "cápsula marino contra la card", "brand-900", "brand-50", 3),
    ("Azul suave (2)", "anillo de foco", "brand-600", "brand-50", 3),
    ("Barra flotante", "texto blanco sobre brand-800", "white", "brand-800", 4.5),
]


def contrast_table():
    out = []
    for where, what, a, b, need in PAIRS:
        c = cr(a, b)
        assert c >= need, f"contraste {where} {what}: {a} sobre {b} = {c:.2f}"
        out.append((where, what, a, b, c, need))
    return out


# ============================================================================ SEGUNDA RONDA (5 a 8)
# El cliente pidió más ambición: composición con capas, interfaz de plataforma y más marca. Referencias
# (ver el informe): Apple TV en tvOS 26 (carteles verticales tipo one-sheet), DAZN (rótulos de competición y
# minutos clave), Netflix (barrido de color como cuenta regresiva del siguiente episodio), el sitio de Lando
# Norris de OFF+BRAND (Awwwards, sitio del año 2025: rotulación enorme con capas de marca encima) y MUBI
# («Now Showing»: una sola obra curada por día, con su ficha). El video nunca se gira, se escala ni se tapa.
import random

EYEBROW = "El show de las mañanas"          # título del módulo M4 de la Home
NEXT_LABEL = "Próximo programa"              # rótulo del módulo M4 de la Home
NOTE_EJ = "Capítulos y datos de ejemplo."
CHAPTERS = [("Apertura y titulares", "0:00", 0, "30"), ("Junior en primer plano", "30:00", 1800, "30"),
            ("Selección y mercado", "1:00:00", 3600, "30"), ("El debate de los oyentes", "1:30:00", 5400, "21.33")]


def torn(side, n=48, depth=6.0, seed=19):
    """Canto rasgado de la casa como polígono (puntos deterministas)."""
    r = random.Random(seed)
    d = [round(r.uniform(0.3, depth), 1) for _ in range(n + 1)]
    xs = [f"{100 * i / n:.2f}%" for i in range(n + 1)]
    if side == "bottom":
        pts = ["0% 0px", "100% 0px"] + [f"{xs[i]} calc(100% - {d[i]}px)" for i in range(n, -1, -1)]
    elif side == "top":
        pts = [f"{xs[i]} {d[i]}px" for i in range(n + 1)] + ["100% 100%", "0% 100%"]
    else:  # right
        pts = ["0% 0%"] + [f"calc(100% - {d[i]}px) {xs[i]}" for i in range(n + 1)] + ["0% 100%"]
    return "polygon(" + ", ".join(pts) + ")"


STRIP = "polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%)"  # la de .hs-key
TAG = '<span class="hero-stage__chip rp-tag" data-hero-chip>Último programa</span>'


def chapters():
    li = []
    for i, (t, m, sec, w) in enumerate(CHAPTERS):
        cur = ' aria-current="true"' if i == 0 else ""
        li.append(f'<li><a class="rp6-chap" href="video.html" data-seek="{sec}"{cur}><span class="rp6-seg" aria-hidden="true"><span></span></span>'
                  f'<span class="rp6-cm"><span class="visually-hidden">Desde el minuto </span>{m}</span><span class="rp6-ct">{t}</span></a></li>')
    return f'<ol class="rp6-chaps" role="list" aria-label="Capítulos del programa">{"".join(li)}</ol>'


def nextbox(cls, credits=False):
    return (f'<div class="rp-next {cls}"><p class="rp-next-l">{NEXT_LABEL}</p>'
            f'<p class="rp-next-t" data-rp-count aria-live="off">De lunes a viernes, 10:00 a. m.</p>'
            f'<div class="rp-next-bar" aria-hidden="true"><span data-rp-wipe></span></div>{CREDITS if credits else ""}</div>')


def hero5():
    return (comment("Portada", "portada de revista: titular enorme detrás, el reproductor encima mordiendo su última línea,\n"
                    "     rótulo inclinado sobre la esquina del marco y videos anteriores escalonados.") +
            '<section class="hero-stage rp rp5" data-module="M1" aria-labelledby="hero-title">\n'
            '  <div class="container rp5-grid">\n'
            f'    {title("rp5-title", brk=3)}\n'
            f'    <div class="rp-dark rp5-box" {PLAYER_ATTRS}>{TAG}{player(chip=False)}</div>\n'
            f'    <div class="rp5-meta">{CREDITS}<p class="rp-act rp5-act">{button()}</p></div>\n'
            f'    {ant("rp5-ant")}\n'
            '  </div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


def hero6():
    return (comment("Plataforma", "producto de streaming: reproductor con capítulos en una línea de tiempo (saltan al minuto),\n"
                    "     cola «A continuación» y próximo programa con cuenta regresiva.") +
            '<section class="hero-stage rp rp6" data-module="M1" aria-labelledby="hero-title">\n'
            '  <div class="container rp6-grid">\n'
            f'    <div class="rp6-head"><p class="rp-eyebrow">{EYEBROW}</p>{title("rp6-title")}<p class="rp-act rp6-act">{button()}</p></div>\n'
            f'    <div class="rp-dark rp6-box" {PLAYER_ATTRS}>{player(extra=chapters())}</div>\n'
            f'    {ant("rp6-ant", head="A continuación")}\n'
            f'    {nextbox("rp6-next", credits=True)}\n'
            f'    <p class="rp-ej rp6-ej">{NOTE_EJ}</p>\n'
            '  </div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


def hero7():
    return (comment("La tira", "la tira azul irregular de la casa, a escala de pared: atraviesa la portada girada, lleva el\n"
                    "     titular en blanco, el reproductor la rompe por arriba y por abajo y los carteles se clavan en su borde.") +
            '<section class="hero-stage rp rp7" data-module="M1" aria-labelledby="hero-title">\n'
            '  <div class="container rp7-grid">\n'
            f'    <div class="rp7-copy">{title("rp7-title")}{CREDITS}<p class="rp-act rp7-act">{button(dark=True)}</p></div>\n'
            f'    <div class="rp-dark rp7-box" {PLAYER_ATTRS}>{player()}</div>\n'
            f'    {ant("rp7-ant", shape="tall")}\n'
            '  </div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


DAYS = [("L", "lunes", 1), ("M", "martes", 1), ("M", "miércoles", 1), ("J", "jueves", 1), ("V", "viernes", 1), ("S", "sábado", 0), ("D", "domingo", 0)]


def hero8():
    days = "".join(f'<li class="{"is-on" if on else "is-off"}"><abbr title="{n}">{d}</abbr></li>' for d, n, on in DAYS)
    return (comment("Al aire", "la identidad del programa de radio y video: el reloj de las 10:00 en un panel azul de canto\n"
                    "     rasgado, la semana al aire, el próximo programa; el reproductor rompe el canto del panel.") +
            '<section class="hero-stage rp rp8" data-module="M1" aria-labelledby="hero-title">\n'
            '  <div class="container rp8-grid">\n'
            f'    <div class="rp8-main">{title("rp8-title")}<div class="rp-dark rp8-box" {PLAYER_ATTRS}>{player()}</div>'
            f'<div class="rp8-row"><p class="rp-act rp8-act">{button()}</p>{ant("rp8-ant")}</div></div>\n'
            f'    <div class="rp8-air"><p class="rp-eyebrow rp8-lab">{EYEBROW}</p>'
            '<p class="rp8-clock"><span class="rp8-h">10:00</span><span class="rp8-ap">a. m.</span></p>'
            f'<ul class="rp8-days" role="list" aria-label="Días al aire: de lunes a viernes">{days}</ul>'
            f'{CREDITS}{nextbox("rp8-next")}</div>\n'
            '  </div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


SCRIPT = '''<script>
/* Propuesta: cuenta regresiva al próximo programa (lunes a viernes, 10:00 a. m., hora de Bogotá) con barrido de
   avance, y capítulos que saltan al minuto en el reproductor (API de YouTube por postMessage, la misma de main.js). */
(function () {
  var dias = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
  var t = document.querySelectorAll('[data-rp-count]'), w = document.querySelectorAll('[data-rp-wipe]');
  function tick() {
    var b = new Date(Date.now() - 5 * 3600 * 1000), d = b.getUTCDay(), m = b.getUTCHours() * 60 + b.getUTCMinutes();
    var aire = d >= 1 && d <= 5 && m >= 600 && m < 720, falta = 0, k = 0, txt, frac;
    for (k = 0; k < 8; k++) { var dd = (d + k) % 7; if (dd >= 1 && dd <= 5) { falta = k * 1440 + 600 - m; if (falta > 0) break; } }
    if (aire) { txt = 'Al aire ahora, hasta las 12:00 m.'; frac = 1; }
    else if (falta < 1440) { txt = 'Empieza en ' + Math.floor(falta / 60) + ' h ' + ('0' + falta % 60).slice(-2) + ' min'; frac = 1 - falta / 1320; }
    else { txt = 'El ' + dias[(d + k) % 7] + ', 10:00 a. m.'; frac = 0.04; }
    frac = Math.max(0.04, Math.min(1, frac));
    t.forEach(function (e) { e.textContent = txt; });
    w.forEach(function (e) { e.style.transform = 'scaleX(' + frac.toFixed(3) + ')'; });
  }
  if (t.length) { tick(); window.setInterval(tick, 30000); }
  document.querySelectorAll('[data-seek]').forEach(function (a) {
    a.addEventListener('click', function (ev) {
      var f = document.querySelector('.rp-player iframe');
      if (!f || !f.contentWindow) return;
      ev.preventDefault();
      var send = function (fn, args) { f.contentWindow.postMessage(JSON.stringify({ event: 'command', func: fn, args: args }), '*'); };
      send('seekTo', [Number(a.getAttribute('data-seek')), true]);
      send('playVideo', []);
      document.querySelectorAll('[data-seek]').forEach(function (o) { o.removeAttribute('aria-current'); });
      a.setAttribute('aria-current', 'true');
    });
  });
})();
</script>
'''

COMMON2 = '''
/* ===== Segunda ronda: piezas de marca compartidas ===== */
.rp .rp-br { display: none; }
/* Rótulo inclinado (valores de .sel-tag): azul de marca, texto blanco y el cuadrado de estado */
.rp .rp-tag { position: absolute; z-index: 3; left: auto; display: inline-flex; align-items: center; gap: var(--space-1); padding: var(--space-1) var(--space-2);
  background: var(--brand-600); color: var(--white); font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; white-space: nowrap; }
.rp .rp-tag::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--brand-300); }
.rp .rp-tag.hero-stage__chip--live { background: var(--brand-600); color: var(--white); }
.rp .rp-eyebrow { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.rp .rp-eyebrow::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--brand-600); }
.rp .rp-ej { color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.4; }
/* Próximo programa: campo azul de marca, cuenta regresiva y barrido de avance (Netflix) */
.rp .rp-next { position: relative; display: grid; gap: var(--space-1); align-content: start; padding: var(--space-3); background: var(--brand-600); color: var(--white); }
.rp .rp-next-l { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-100); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.rp .rp-next-l::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--brand-300); }
.rp .rp-next-t { font-family: var(--font-display); font-stretch: 75%; font-weight: var(--fw-medium); font-size: 1.75rem; line-height: 1.05; letter-spacing: -.01em; font-variant-numeric: tabular-nums; }
.rp .rp-next-bar { position: relative; height: 4px; margin-top: var(--space-1); border-radius: var(--radius-round); overflow: hidden; background: var(--brand-800); }
.rp .rp-next-bar > span { position: absolute; inset: 0; background: var(--brand-300); transform-origin: 0 50%; transform: scaleX(.04); }
.rp .rp-next .rp-cr { margin-top: var(--space-2); }
.rp .rp-next .rp-cr dt { color: var(--brand-100); }
.rp .rp-next .rp-cr dd { color: var(--white); }
'''

# ---------------------------------------------------------------- 5 · Portada
CSS5 = '''
/* ===== 5 · Portada =====
   Portada de revista deportiva. Escritorio: el titular a 120 px es la cabecera en dos líneas; arriba a la
   derecha, como llamada de portada, la ficha y la cápsula. El reproductor (sin girar ni escalar) se monta
   encima del titular y muerde los trazos bajos de su segunda línea; el rótulo inclinado «Último programa»
   cabalga sobre su canto superior y el marco se cierra con el canto rasgado de la casa. A la izquierda, los
   anteriores bajan escalonados con las fotos giradas ±2°. Tableta: misma superposición a 72 px, ficha y
   anteriores debajo en dos columnas. Móvil: video primero, titular a 48 px, ficha, cápsula y carril. */
.rp5-grid { display: grid; gap: var(--space-3); }
.rp .rp5-title { font-size: 3rem; line-height: .92; }
.rp5-box { position: relative; z-index: 1; padding: var(--pad) var(--pad) var(--space-1); border-radius: var(--radius-panel) var(--radius-panel) 0 0; }
.rp5-box::after { content: ""; position: absolute; left: 0; right: 0; top: calc(100% - 1px); height: 8px; background: var(--brand-900); clip-path: TORN_B; }
.rp5 .rp-tag { right: var(--space-2); }
.rp5-meta { display: grid; gap: var(--space-3); }
.rp5-ant .rp-ant-l > li:nth-child(odd) .rp-vth { rotate: -2deg; }
.rp5-ant .rp-ant-l > li:nth-child(even) .rp-vth { rotate: 2deg; }
@media (max-width: 767px) {
  .rp5-grid > .rp5-box { order: 1; margin: var(--space-3) 0 var(--space-1); }
  .rp5 .rp-tag { top: -40px; right: var(--space-2); }
  .rp5-grid > .rp5-title { order: 2; }
  .rp5-grid > .rp5-meta { order: 3; }
  .rp5-grid > .rp5-ant { order: 4; }
  .rp5-act .btn--wide { width: 100%; }
  .rp5-ant .rp-ant-l { padding-top: var(--space-1); }
}
@media (min-width: 768px) {
  .rp5-grid { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); column-gap: var(--space-4); row-gap: 0; }
  .rp .rp5-title { grid-column: 1 / -1; position: relative; z-index: 0; font-size: clamp(4.5rem, 1rem + 7.4vw, 7.5rem); line-height: .9; }
  .rp.rp5 .rp-br { display: inline; }
  .rp5-box { grid-column: 1 / -1; margin-top: -.18em; font-size: clamp(4.5rem, 1rem + 7.4vw, 7.5rem); }
  .rp5-box > * { font-size: var(--fs-body); }
  .rp5 .rp-tag { top: -36px; right: var(--space-4); }
  .rp5-meta { grid-column: 1; padding-top: var(--space-5); align-content: start; }
  .rp5-ant { grid-column: 2; padding-top: var(--space-5); }
  .rp5-ant .rp-ant-l { grid-template-columns: minmax(0, 1fr); gap: var(--space-2); }
  .rp5-ant .rp-va { grid-template-columns: 128px minmax(0, 1fr); gap: var(--space-2); align-items: center; }
  .rp5-ant .rp-ant-l > li:nth-child(2) { margin-left: var(--space-3); }
  .rp5-ant .rp-ant-l > li:nth-child(3) { margin-left: var(--space-6); }
}
@media (min-width: 1024px) {
  .rp5-grid { --pw: min(calc(100% - 400px), max(600px, calc((100svh - 500px) * 16 / 9 + 48px)));
    grid-template-columns: minmax(0, 1fr) minmax(0, var(--pw)); column-gap: var(--space-5); }
  .rp5-grid > .rp5-title { grid-column: 1 / -1; grid-row: 1; }
  .rp5-grid > .rp5-box { grid-column: 2; grid-row: 2 / span 2; align-self: start; }
  .rp5-grid > .rp5-meta { grid-column: 1; grid-row: 2; padding-top: var(--space-5); }
  .rp5-grid > .rp5-ant { grid-column: 1; grid-row: 3; padding-top: var(--space-4); }
  .rp5 .rp-tag { top: -24px; }
  .rp5-ant .rp-va { grid-template-columns: 112px minmax(0, 1fr); }
}
@media (min-width: 1280px) {
  .rp5-grid > .rp5-meta { grid-column: 2; grid-row: 1; justify-self: end; align-self: start; padding-top: var(--space-2); justify-items: end; }
  .rp5-meta .rp-cr { justify-content: flex-end; }
  .rp5-grid > .rp5-box { grid-row: 2 / span 2; }
  .rp5-grid > .rp5-ant { grid-row: 2; padding-top: var(--space-6); }
  .rp5-ant .rp-va { grid-template-columns: 152px minmax(0, 1fr); }
  .rp5-ant .rp-ant-l > li:nth-child(2) { margin-left: var(--space-4); }
  .rp5-ant .rp-ant-l > li:nth-child(3) { margin-left: var(--space-8); }
}
'''

# ---------------------------------------------------------------- 6 · Plataforma
CSS6 = '''
/* ===== 6 · Plataforma =====
   Un producto de streaming (DAZN, Apple TV). Cabecera de una línea: antetítulo con el cuadrado de estado,
   titular y cápsula. Debajo, el reproductor con su línea de tiempo de capítulos: cuatro tramos de ancho
   proporcional a su duración, el actual lleno en brand-300; cada tramo salta a su minuto. A la derecha, la
   cola «A continuación» en card azul suave y el próximo programa en el campo azul de marca con canto
   rasgado, cuenta regresiva y barrido. Móvil: reproductor, capítulos 2 × 2, titular, próximo y carril. */
.rp6-grid { display: grid; gap: var(--space-3); grid-template-areas: "box" "head" "next" "ant" "ej"; }
.rp6-head { grid-area: head; display: grid; gap: var(--space-2); }
.rp .rp6-title { font-size: 2.5rem; }
.rp6-box { grid-area: box; padding: var(--pad) var(--pad) var(--space-1); }
.rp6 .rp-player { grid-template-areas: "scr scr" "chap chap" "bar ctl"; }
.rp6-chaps { grid-area: chap; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 var(--space-2); margin-top: var(--space-1); }
.rp .rp6-chap { display: grid; gap: var(--space-half); align-content: start; min-height: var(--touch-min); padding: 12px 0 var(--space-1); color: var(--white); }
.rp .rp6-seg { position: relative; display: block; height: 4px; margin-bottom: var(--space-half); border-radius: var(--radius-round); overflow: hidden; background: var(--brand-700); }
.rp .rp6-seg > span { position: absolute; inset: 0; background: var(--brand-300); transform-origin: 0 50%; transform: scaleX(0); }
.rp .rp6-chap[aria-current] .rp6-seg > span { transform: none; }
.rp .rp6-cm { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-100); font-size: var(--fs-meta); line-height: 1.3; font-variant-numeric: tabular-nums; }
.rp .rp6-chap[aria-current] .rp6-cm::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--brand-300); }
.rp .rp6-ct { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.rp .rp6-chap:hover .rp6-ct { text-decoration: underline; text-underline-offset: 3px; }
html[data-aire="si"] .rp .rp6-chaps { display: none; }
.rp6-ant { grid-area: ant; padding: var(--space-2) var(--space-2) var(--space-3); border-radius: var(--radius-card); background: var(--card-soft); --bleed: var(--space-2); }
.rp6-next { grid-area: next; padding-top: var(--space-4); border-radius: 0 0 var(--radius-card) var(--radius-card); clip-path: TORN_T; }
.rp6-ej { grid-area: ej; }
@media (min-width: 768px) {
  .rp6-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); grid-template-areas: "head head" "box box" "next ant" "ej ej"; column-gap: var(--grid-gap-lg); }
  .rp6-head { grid-template-columns: minmax(0, 1fr) auto; align-items: end; column-gap: var(--space-4); }
  .rp6-head > .rp-eyebrow { grid-column: 1 / -1; }
  .rp6-chaps { grid-template-columns: 30fr 30fr 30fr 21.33fr; gap: 0 var(--space-1); }
  .rp6-ant .rp-ant-l { grid-template-columns: minmax(0, 1fr); gap: 12px; }
  .rp6-ant .rp-va { grid-template-columns: 112px minmax(0, 1fr); gap: var(--space-2); align-items: center; }
}
@media (min-width: 1024px) {
  .rp6-grid { --pw: min(calc(100% - 400px), max(600px, calc((100svh - 500px) * 16 / 9 + 48px)));
    grid-template-columns: minmax(0, var(--pw)) minmax(0, 1fr); grid-template-areas: "head head" "box ant" "box next" "ej next";
    grid-template-rows: auto auto 1fr auto; column-gap: var(--space-4); row-gap: var(--space-3); }
  .rp .rp6-title { font-size: clamp(2.5rem, 1rem + 2vw, 3rem); }
  .rp6-head { grid-template-columns: minmax(0, 1fr) auto; }
  .rp6-ant { align-self: start; }
  .rp6-next { align-self: stretch; }
  .rp6-ej { margin-top: calc(-1 * var(--space-2)); align-self: start; }
  .rp6-next { grid-row: 3 / span 2; }
}
'''

# ---------------------------------------------------------------- 7 · La tira
CSS7 = '''
/* ===== 7 · La tira =====
   La tira azul irregular de «nadie», a escala de pared: un campo brand-600 con los cantos de .hs-key, girado
   -2° y más ancho que la pantalla, atraviesa la portada. Encima, el titular en blanco (la palabra clave sobre
   una tira marino), la ficha y la cápsula clara. El reproductor, recto, la rompe por arriba y por abajo; los
   tres anteriores son carteles verticales (Apple TV) clavados en su canto inferior, cada uno con su giro.
   Móvil: reproductor arriba, la tira nace bajo él con el titular; carteles en carril. */
.rp7-grid { position: relative; display: grid; gap: var(--space-3); }
.rp7-grid::before { content: ""; grid-column: 1; grid-row: 2; z-index: -1; margin: calc(-1 * var(--space-8)) calc(-1 * var(--page-margin) - 32px) 0;
  background: var(--brand-600); clip-path: STRIP; rotate: -2deg; }
.rp7-box { grid-column: 1; grid-row: 1; position: relative; z-index: 1; padding: var(--pad) var(--pad) var(--space-1); }
.rp7-copy { grid-column: 1; grid-row: 2; display: grid; gap: var(--space-3); padding: var(--space-2) 0 var(--space-6); color: var(--white); }
.rp7-ant { grid-column: 1; grid-row: 3; position: relative; z-index: 1; }
.rp .rp7-title { color: var(--white); font-size: 3rem; }
.rp .rp7-title .hs-key::before { background: var(--brand-900); }
.rp .rp7-title a:hover .hs-key::before { background: var(--brand-800); }
.rp .rp7-copy .rp-cr dt { color: var(--brand-100); }
.rp .rp7-copy .rp-cr dd { color: var(--white); }
.rp .rp7-copy :where(a, button):focus-visible { outline-color: var(--white); }
.rp .rp7-copy .btn--primary { --b-bg: var(--brand-300); --b-fg: var(--brand-900); --b-disc: var(--brand-900); --b-disc-fg: var(--white); }
@media (hover: hover) and (pointer: fine) { .rp .rp7-copy .btn--primary:hover { --b-bg: var(--brand-100); --b-fg: var(--brand-900); --b-disc: var(--brand-900); } }
.rp7-ant .rp-vth { aspect-ratio: 3 / 4; }
.rp7-ant .rp-ant-l > li:nth-child(1) .rp-vth { rotate: -3deg; }
.rp7-ant .rp-ant-l > li:nth-child(2) .rp-vth { rotate: 2deg; }
.rp7-ant .rp-ant-l > li:nth-child(3) .rp-vth { rotate: -1.5deg; }
@media (max-width: 767px) { .rp7-ant .rp-ant-l { padding-top: var(--space-1); } .rp7-ant .rp-ant-l > li { flex-basis: 152px; } .rp7-act .btn--wide { width: 100%; } }
@media (min-width: 768px) {
  .rp .rp7-title { font-size: 4rem; }
  .rp7-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-4); }
}
@media (min-width: 1024px) {
  .rp7-grid { --pw: min(calc(100% - 440px), max(600px, calc((100svh - 440px) * 16 / 9 + 48px)));
    grid-template-columns: minmax(0, 1fr) minmax(0, var(--pw)); grid-template-rows: auto auto; column-gap: var(--space-5); row-gap: 0; }
  .rp7-grid::before { grid-column: 1 / -1; grid-row: 1; margin: var(--space-5) -50vw calc(-1 * var(--space-8)); }
  .rp7-copy { grid-column: 1; grid-row: 1; align-self: start; padding: var(--space-8) 0 0; gap: var(--space-3); }
  .rp .rp7-title { font-size: clamp(3.5rem, 1rem + 3.4vw, 4.5rem); }
  .rp7-box { grid-column: 2; grid-row: 1; align-self: start; margin-bottom: -120px; }
  .rp .rp7-ant { grid-column: 1; grid-row: 2; display: flex; flex-direction: column-reverse; gap: var(--space-1); margin-top: var(--space-2); }
  .rp7-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-3); }
}
'''

# ---------------------------------------------------------------- 8 · Al aire
CSS8 = '''
/* ===== 8 · Al aire =====
   La identidad del programa: un panel azul de marca con el canto derecho rasgado lleva el reloj «10:00» en
   Archivo a 192 px, la semana al aire en cuadrados (marino de lunes a viernes, tono apagado el fin de
   semana), la ficha y el próximo programa con su barrido. El reproductor entra desde la derecha y monta 64
   px sobre el canto rasgado. Bajo él, la cápsula y los anteriores numerados 01, 02, 03 en Archivo.
   Móvil: reproductor, titular, cápsula, el panel (canto rasgado abajo) y la lista numerada. */
.rp8-grid { display: grid; gap: var(--space-3); }
.rp8-main { display: grid; gap: var(--space-3); }
.rp8-main > .rp8-box { order: -1; }
.rp .rp8-title { font-size: 2.5rem; }
.rp8-box { position: relative; z-index: 1; padding: var(--pad) var(--pad) var(--space-1); }
.rp8-row { display: grid; gap: var(--space-3); }
.rp8-act .btn--wide { width: 100%; }
.rp8-air { position: relative; display: grid; gap: var(--space-3); align-content: start; padding: var(--space-4) var(--space-3) var(--space-5);
  border-radius: var(--radius-panel) var(--radius-panel) 0 0; background: var(--brand-600); color: var(--white); clip-path: TORN_B; }
.rp .rp8-lab { color: var(--brand-100); }
.rp .rp8-lab::before { background: var(--brand-300); }
.rp8-clock { display: flex; flex-wrap: wrap; align-items: baseline; gap: var(--space-1); font-family: var(--font-display); font-stretch: 75%; font-weight: var(--fw-medium);
  letter-spacing: -.03em; line-height: .8; font-variant-numeric: tabular-nums; }
.rp8-h { font-size: clamp(6rem, 3.6rem + 10vw, 10rem); }
.rp8-ap { font-size: 2rem; letter-spacing: 0; white-space: nowrap; }
.rp8-days { display: flex; flex-wrap: wrap; gap: var(--space-1); }
.rp8-days li { display: grid; place-items: center; width: 32px; height: 32px; font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1; }
.rp8-days abbr { text-decoration: none; }
.rp8-days .is-on { background: var(--brand-900); color: var(--white); }
.rp8-days .is-off { background: var(--brand-700); color: var(--brand-100); }
.rp .rp8-air .rp-cr dt { color: var(--brand-100); }
.rp .rp8-air .rp-cr dd { color: var(--white); }
.rp .rp8-next { padding: var(--space-2) 0 0; background: none; }
.rp8-ant .rp-ant-l { counter-reset: rp8; }
.rp8-ant .rp-va { position: relative; }
.rp8-ant .rp-ant-l > li { counter-increment: rp8; }
.rp8-ant .rp-vth::after { content: counter(rp8, decimal-leading-zero); position: absolute; left: var(--space-1); bottom: var(--space-half); padding: 0 var(--space-1);
  background: var(--brand-600); color: var(--white); font-family: var(--font-display); font-stretch: 75%; font-weight: var(--fw-medium); font-size: 2rem; line-height: 1.05; }
@media (min-width: 768px) {
  .rp8-grid { grid-template-columns: minmax(0, 1fr); }
  .rp .rp8-title { font-size: 3.5rem; }
  .rp8-row { grid-template-columns: auto minmax(0, 1fr); align-items: start; column-gap: var(--space-4); }
  .rp8-act .btn--wide { width: auto; }
  .rp8-air { grid-template-columns: auto minmax(0, 1fr); column-gap: var(--space-5); align-items: end; border-radius: var(--radius-panel); padding: var(--space-4) var(--space-4) var(--space-5); }
  .rp8-air > .rp8-lab, .rp8-air > .rp8-clock, .rp8-air > .rp8-days { grid-column: 1; }
  .rp8-air > .rp-cr, .rp8-air > .rp8-next { grid-column: 2; }
}
@media (min-width: 1024px) {
  .rp8-grid { --pw: min(calc(100% - 340px), max(600px, calc((100svh - 500px) * 16 / 9 + 48px)));
    grid-template-columns: minmax(0, 1fr) minmax(0, calc(var(--pw) - 64px)); column-gap: 0; align-items: stretch; }
  .rp8-air { grid-column: 1; grid-row: 1; grid-template-columns: minmax(0, 1fr); align-content: space-between; gap: var(--space-2);
    padding: var(--space-4) calc(var(--space-4) + 64px) var(--space-4) var(--space-4); border-radius: var(--radius-panel) 0 0 var(--radius-panel); clip-path: TORN_R; }
  .rp8-air > :is(.rp8-lab, .rp8-clock, .rp8-days, .rp-cr, .rp8-next) { grid-column: 1; }
  .rp8-main { grid-column: 2; grid-row: 1; gap: var(--space-3); }
  .rp8-main > .rp8-box { order: 0; margin-left: -64px; }
  .rp8-main > .rp8-title { padding-left: var(--space-5); }
  .rp .rp8-title { font-size: clamp(2.5rem, 1rem + 2vw, 3rem); }
  .rp8-row { padding-left: var(--space-5); grid-template-columns: auto minmax(0, 1fr); }
  .rp8-ant .rp-ant-h { display: none; }
  .rp8-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-3); }
  .rp8-ant .rp-va { grid-template-columns: minmax(0, 1fr); gap: var(--space-1); }
  .rp8-ant .rp-vt { -webkit-line-clamp: 2; }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .rp8-row { grid-template-columns: minmax(0, 1fr); row-gap: var(--space-2); }
  .rp8-act { justify-self: start; }
}
'''

MOTION2 = '''
/* Segunda ronda, entrada: las palabras del titular suben por su máscara, la tira se dibuja de izquierda a
   derecha y las piezas llegan una vez (transform y opacidad; nada con «reducir movimiento», nada infinito) */
@media (prefers-reduced-motion: no-preference) {
  .rp:is(.rp5, .rp7) .rp-title .hs-w > span { animation: rp-rise .7s var(--ease-out) both; animation-delay: calc(var(--i) * 55ms + 80ms); }
  .rp:is(.rp5, .rp7) .rp-title .hs-key::before { animation: rp-strip .5s var(--ease-out) .55s both; }
  @keyframes rp-rise { from { transform: translateY(105%); } }
  @keyframes rp-strip { from { transform: scaleX(0); } }
  .rp5 .rp-tag { animation: rp-drop .5s var(--ease-out) .6s both; }
  @keyframes rp-drop { from { opacity: 0; transform: translateY(-16px); } }
  .rp:is(.rp5, .rp7, .rp8) .rp-ant-l > li { animation: rp-in .5s var(--ease-out) both; }
  .rp .rp-ant-l > li:nth-child(1) { animation-delay: .35s; }
  .rp .rp-ant-l > li:nth-child(2) { animation-delay: .45s; }
  .rp .rp-ant-l > li:nth-child(3) { animation-delay: .55s; }
  @keyframes rp-in { from { opacity: 0; transform: translateY(24px); } }
  .rp7-grid::before { animation: rp-band .8s var(--ease-out) both; transform-origin: 0 50%; }
  @keyframes rp-band { from { transform: scaleX(.6); opacity: 0; } }
  .rp8-air { animation: rp-in .6s var(--ease-out) both; }
  .rp .rp-next-bar > span { transition: transform var(--dur-slow) var(--ease-out); }
  .rp6-chap .rp6-seg > span { transition: transform var(--dur-base) var(--ease-out); }
  .rp8-h { animation: rp-in .7s var(--ease-out) .15s both; }
}
'''

OPTS2 = {
    5: ("Portada", hero5, CSS5,
        "Portada de revista: el titular a 120 px manda y el reproductor se monta encima mordiendo su última línea; el rótulo "
        "inclinado cabalga sobre la esquina del marco, el marco se cierra con el canto rasgado y los anteriores bajan escalonados."),
    6: ("Plataforma", hero6, CSS6,
        "Producto de streaming: el programa se navega por capítulos en una línea de tiempo proporcional que salta al minuto, con la "
        "cola «A continuación» y el próximo programa con cuenta regresiva y barrido. " + NOTE_EJ),
    7: ("La tira", hero7, CSS7,
        "La tira azul irregular de la casa a escala de pared: atraviesa la portada girada, lleva el titular en blanco; el "
        "reproductor la rompe por arriba y por abajo y los anteriores son carteles verticales clavados en su canto."),
    8: ("Al aire", hero8, CSS8,
        "La identidad del programa de radio y video: el reloj de las 10:00 a 192 px en un panel azul de canto rasgado, la semana al "
        "aire en cuadrados y el próximo programa; el reproductor monta sobre el canto. Anteriores numerados 01, 02, 03."),
}


def note2(n):
    name, _, _, logic = OPTS2[n]
    nav = "".join(
        (f'<a href="reproductor-{k}.html" aria-current="page">{k}. {OPTS2[k][0]}</a>' if k == n else
         f'<a href="reproductor-{k}.html">{k}. {OPTS2[k][0]}{ico("caret-right")}</a>') for k in OPTS2)
    return (f'\n  <section class="rp-note" aria-labelledby="rp-note-t"><h2 id="rp-note-t">Hero reproductor, segunda ronda, opción {n}: {name}</h2>'
            f'<p>{logic}</p><p>El video se ve entero en 16:9 verdadero: el iframe ocupa el 100 % de una pantalla 16:9 y nada lo gira, escala '
            'ni tapa; las capas (titular, rótulos, tira, carteles) se cruzan con el marco, nunca con la imagen.</p>'
            f'<nav aria-label="Opciones de la segunda ronda">{nav}</nav></section>\n')


PAIRS2 = [
    ("Rótulo inclinado", "texto blanco sobre brand-600", "white", "brand-600", 4.5),
    ("Rótulo inclinado", "cuadrado brand-300 sobre brand-600", "brand-300", "brand-600", 3),
    ("Antetítulo", "brand-700 sobre papel", "brand-700", "white", 4.5),
    ("Antetítulo", "cuadrado brand-600 sobre papel", "brand-600", "white", 3),
    ("Nota de ejemplo", "gray-700 sobre papel", "gray-700", "white", 4.5),
    ("Próximo programa", "cuenta regresiva blanca sobre brand-600", "white", "brand-600", 4.5),
    ("Próximo programa", "rótulo brand-100 sobre brand-600", "brand-100", "brand-600", 4.5),
    ("Próximo programa", "barrido brand-300 contra la pista brand-800", "brand-300", "brand-800", 3),
    ("Capítulos (6)", "título blanco sobre brand-900", "white", "brand-900", 4.5),
    ("Capítulos (6)", "minuto brand-100 sobre brand-900", "brand-100", "brand-900", 4.5),
    ("Capítulos (6)", "tramo actual brand-300 contra la pista brand-700", "brand-300", "brand-700", 3),
    ("Capítulos (6)", "anillo de foco blanco sobre brand-900", "white", "brand-900", 3),
    ("A continuación (6)", "título gray-900 sobre azul suave", "gray-900", "brand-50", 4.5),
    ("La tira (7)", "titular y ficha blancos sobre brand-600", "white", "brand-600", 4.5),
    ("La tira (7)", "rótulos de la ficha brand-100 sobre brand-600", "brand-100", "brand-600", 4.5),
    ("La tira (7)", "palabra clave blanca sobre su tira marino", "white", "brand-900", 4.5),
    ("La tira (7)", "cápsula clara contra la tira", "brand-300", "brand-600", 3),
    ("La tira (7)", "texto de la cápsula clara", "brand-900", "brand-300", 4.5),
    ("La tira (7)", "disco marino contra la cápsula clara", "brand-900", "brand-300", 3),
    ("La tira (7)", "icono blanco del disco marino", "white", "brand-900", 3),
    ("La tira (7)", "anillo de foco blanco sobre brand-600", "white", "brand-600", 3),
    ("Al aire (8)", "reloj blanco sobre brand-600", "white", "brand-600", 4.5),
    ("Al aire (8)", "días al aire: blanco sobre brand-900", "white", "brand-900", 4.5),
    ("Al aire (8)", "fin de semana: brand-100 sobre brand-700", "brand-100", "brand-700", 4.5),
    ("Al aire (8)", "número 01 a 03: blanco sobre brand-600", "white", "brand-600", 4.5),
]
PAIRS += PAIRS2


# ============================================================================ TERCERA RONDA (9 a 12): cine prolijo
# El cliente quiere volver a lo cinematográfico (cine-1, total-1) con oficio prolijo: retícula de 12 columnas con
# los márgenes de la Home, espaciado solo en múltiplos de 8, tres niveles de texto (titular en Archivo, datos a
# 16 px, meta a 14 px), pocos elementos, sin solapes, sin giros, sin capas que compitan con el video. La única
# marca visible es la tira azul de «nadie» y, en 9 y 12, el canto rasgado como remate de la sala.
# Ficha de película: Conduce, Emisión y Duración en columnas finas con filetes tonales (brand-700 sobre la
# sala, brand-100 sobre papel). Línea de tiempo: solo la barra de avance real (2 px) y la duración 1:51:20.

CREDITS3 = (f'<dl class="rp-cr rpc-cr"><div><dt>Conduce</dt><dd>{HOST}</dd></div>'
            f'<div><dt>Emisión</dt><dd>{SCHED}</dd></div><div><dt>Duración</dt><dd>{DUR}</dd></div></dl>')


def btn3(dark=False):
    return (f'<a class="btn btn--primary btn--wide{" btn--on-dark" if dark else ""} rp-btn" href="video.html">'
            f'{ico("play-fill")}Ver el programa</a>')


def hero9():
    return (comment("Sala centrada", "banda oscura a todo el ancho; titular centrado como título de película, pantalla\n"
                    "     16:9 en las columnas 3 a 10, línea de tiempo fina y ficha en una fila; cartelera alineada debajo.") +
            '<section class="hero-stage rp rpc rp9" data-module="M1" aria-labelledby="hero-title">\n'
            f'  <div class="rp-dark rpc-band rp9-band" {PLAYER_ATTRS}><div class="container rpc-grid rp9-in">\n'
            f'    {title("rp9-title")}\n'
            f'    {player(prog=True)}\n'
            f'    <div class="rp9-foot">{CREDITS3}<p class="rp-act">{btn3(dark=True)}</p></div>\n'
            f'    {CUE}\n'
            '  </div></div>\n'
            f'  <div class="container rpc-grid rp9-bill">{ant("rp9-ant")}</div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


def hero10():
    return (comment("Pantalla y créditos", "panel de sala redondeado del ancho del contenedor: pantalla en 8 columnas y\n"
                    "     columna de créditos tipo ficha de película en 4, con el botón; cartelera en la fila inferior.") +
            '<section class="hero-stage rp rpc rp10" data-module="M1" aria-labelledby="hero-title">\n'
            '  <div class="container">\n'
            f'    <div class="rp-dark rpc-grid rp10-panel" {PLAYER_ATTRS}>\n'
            f'      {player(prog=True)}\n'
            f'      <div class="rp10-side">{title("rp10-title")}<div class="rp10-low">{CREDITS3}<p class="rp-act">{btn3(dark=True)}</p></div></div>\n'
            f'      {ant("rp10-ant")}\n'
            '    </div>\n'
            '  </div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


def hero11():
    return (comment("Cine de dos pisos", "arriba, la sala a todo el ancho: pantalla en 8 columnas y, en 4, la cartelera y la\n"
                    "     ficha; abajo, sobre papel, el titular y el botón en la misma línea de base.") +
            '<section class="hero-stage rp rpc rp11" data-module="M1" aria-labelledby="hero-title">\n'
            f'  <div class="container rpc-grid rp11-grid" {PLAYER_ATTRS}>\n'
            f'    <div class="rp11-screen">{player(prog=True)}</div>\n'
            f'    {title("rp11-title")}\n'
            f'    <p class="rp-act rp11-act">{btn3()}</p>\n'
            f'    <div class="rp11-side rpc-paper">{ant("rp11-ant")}{CREDITS3}</div>\n'
            '  </div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


def hero12():
    return (comment("Función", "sala a todo el ancho con canto rasgado: titular grande y ficha a la izquierda (columnas 1 a\n"
                    "     5, la ficha apoyada en la base del video), pantalla en las columnas 6 a 12 y cartelera numerada.") +
            '<section class="hero-stage rp rpc rp12" data-module="M1" aria-labelledby="hero-title">\n'
            f'  <div class="rp-dark rpc-band rp12-band" {PLAYER_ATTRS}><div class="container rpc-grid rp12-in">\n'
            f'    {player(prog=True)}\n'
            f'    <div class="rp12-copy">{title("rp12-title")}<div class="rp12-low">{CREDITS3}<p class="rp-act">{btn3(dark=True)}</p></div></div>\n'
            f'    {ant("rp12-ant")}\n'
            '  </div></div>\n'
            f'  {TIRA_WRAP}\n</section>\n')


COMMON3 = '''
/* ===== Tercera ronda: cine prolijo (base común) =====
   Retícula: una columna en móvil y tableta; 12 columnas con el medianil de la Home (24) desde 1024. Ritmo
   vertical 24 / 32 / 48. Tres niveles de texto: titular (Archivo 500 al 75 %), datos (Inter 16) y meta (Inter 14). */
.rpc .rpc-band { border-radius: 0; }
.rpc .rpc-grid { display: grid; grid-template-columns: minmax(0, 1fr); row-gap: var(--space-3); }
@media (min-width: 1024px) { .rpc .rpc-grid { grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); } }
.rpc .rp-title { font-size: 2.5rem; line-height: .96; }
.rpc .rp-dark .rp-title { color: var(--white); }
/* Ficha de película: columnas finas separadas por filetes tonales */
.rpc .rpc-cr { display: grid; grid-template-columns: repeat(3, auto); justify-content: start; gap: 0; }
.rpc .rpc-cr > div { display: grid; gap: var(--space-1); align-content: start; padding: 0 var(--space-3); border-left: 1px solid var(--brand-700); }
.rpc .rpc-cr > div:first-child { padding-left: 0; border-left: 0; }
.rpc .rpc-cr dt { color: var(--brand-100); font-size: var(--fs-meta); line-height: 1.3; }
.rpc .rpc-cr dd { color: var(--white); font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.3; font-variant-numeric: tabular-nums; text-wrap: balance; }
.rpc .rpc-paper .rpc-cr > div { border-left-color: var(--brand-100); }
.rpc .rpc-paper .rpc-cr dt { color: var(--gray-700); }
.rpc .rpc-paper .rpc-cr dd { color: var(--gray-900); }
/* Línea de tiempo: barra de avance de 2 px y la duración a la derecha, junto a los controles */
.rpc .rp-prog { height: 2px; margin-top: var(--space-2); border-radius: 0; }
.rpc .rp-bar { min-height: 48px; }
.rpc .rp-time { margin-left: auto; }
.rpc .rp-player > :is(iframe, .hero-stage__poster) { border-radius: var(--radius-media); }
/* Botón sobre la sala: cápsula clara con el disco marino */
.rpc .rp-dark .btn--primary { --b-bg: var(--brand-300); --b-fg: var(--brand-900); --b-disc: var(--brand-900); --b-disc-fg: var(--white); }
@media (hover: hover) and (pointer: fine) { .rpc .rp-dark .btn--primary:hover { --b-bg: var(--brand-100); --b-fg: var(--brand-900); --b-disc: var(--brand-900); } }
/* Cartelera: meta 14 para rótulos, datos 16 para títulos */
.rpc .rp-ant-t, .rpc .link-action, .rpc .rp-vd, .rpc .rp-cue { font-size: var(--fs-meta); }
.rpc .rp-vt { font-size: var(--fs-body); }
.rpc .rp-va { gap: var(--space-2); }
.rpc .rp-dark .rp-ant-t { color: var(--white); }
@media (max-width: 767px) { .rpc .rp-act .btn--wide { width: 100%; } }
/* Móvil: la ficha pasa a filas (rótulo a la izquierda, dato a la derecha) con filete arriba, sin cortes de palabra */
@media (max-width: 767px) {
  .rpc .rpc-cr { grid-template-columns: minmax(0, 1fr); }
  .rpc .rpc-cr > div, .rpc .rpc-cr > div:first-child { display: flex; justify-content: space-between; align-items: baseline; gap: var(--space-2);
    padding: var(--space-2) 0; border-left: 0; border-top: 1px solid var(--brand-700); }
  .rpc .rpc-cr dd { text-align: right; }
  .rpc .rpc-paper .rpc-cr > div { border-top-color: var(--brand-100); }
}
@media (min-width: 768px) { .rpc .rp-act .btn--wide { width: auto; } }
/* Tableta: en la cartelera de tres columnas, miniatura arriba y título debajo */
@media (min-width: 768px) and (max-width: 1023px) { .rpc .rp-ant .rp-va { grid-template-columns: minmax(0, 1fr); } }
'''

CSS9 = '''
/* ===== 9 · Sala centrada =====
   Banda brand-900 a todo el ancho bajo la barra, cerrada abajo con el canto rasgado. Escritorio: todo en las
   columnas 3 a 10 (titular centrado, pantalla 845 × 475 a 1440, línea de tiempo, ficha y botón en una fila y la
   señal para bajar); debajo, sobre papel, la cartelera en las mismas columnas, tres 16:9 iguales.
   Móvil: la pantalla primero con los márgenes de página, luego titular, ficha y botón a ancho completo. */
.rp9-band { position: relative; padding: var(--space-3) 0; }
.rp9-band::after { content: ""; position: absolute; left: 0; right: 0; top: calc(100% - 1px); height: 8px; background: var(--brand-900); clip-path: TORN_B; }
.rp9-in > .rp-player { order: 1; }
.rp9-in > .rp9-title { order: 2; }
.rp9-in > .rp9-foot { order: 3; }
.rp9-in > .rp-cue { order: 4; display: none; }
.rp9-foot { display: grid; gap: var(--space-3); }
.rp9-bill { padding-top: var(--space-6); }
@media (min-width: 768px) {
  .rp9-foot { grid-template-columns: minmax(0, 1fr) auto; align-items: end; column-gap: var(--space-3); }
  .rp9-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 1fr)); }
}
@media (min-width: 1024px) {
  .rp9-band { padding: var(--space-4) 0 var(--space-1); }
  .rp9-in { row-gap: var(--space-3); }
  .rp9-in > * { grid-column: 3 / 11; }
  .rp9-in > .rp9-title { order: 0; justify-self: center; text-align: center; font-size: clamp(2.5rem, 1rem + 2.2vw, 3rem); }
  .rp9-in > .rp-player { order: 1; }
  .rp9-in > .rp-cue { display: inline-flex; justify-self: center; }
  .rp9-bill > .rp9-ant { grid-column: 3 / 11; }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .rp9-foot { grid-template-columns: minmax(0, 1fr); row-gap: var(--space-3); }
}
'''

CSS10 = '''
/* ===== 10 · Pantalla y créditos =====
   Panel de sala del ancho del contenedor, radio --radius-panel, con su propia retícula de 12 columnas.
   Escritorio: pantalla en las columnas 1 a 8 y, en 9 a 12, el titular arriba (alineado al canto superior de
   la pantalla) y abajo la ficha vertical con filetes y el botón (alineados a la base de la franja del video).
   Fila inferior: los tres anteriores, uno por cada 4 columnas. Móvil: pantalla, titular, ficha, botón, carril. */
.rp10-panel { padding: var(--space-2) var(--space-2) var(--space-3); border-radius: var(--radius-panel); --bleed: var(--space-2); }
.rp10-side { display: grid; gap: var(--space-4); align-content: space-between; }
.rp10-low { display: grid; gap: var(--space-3); }
.rpc .rp10-side .rpc-cr { grid-template-columns: minmax(0, 1fr); }
.rpc .rp10-side .rpc-cr > div { display: flex; justify-content: space-between; align-items: baseline; gap: var(--space-2); padding: var(--space-2) 0; border-left: 0; border-top: 1px solid var(--brand-700); }
.rpc .rp10-side .rpc-cr dd { text-align: right; }
@media (min-width: 768px) {
  .rp10-panel { padding: var(--space-3) var(--space-4); --bleed: var(--space-4); }
  .rp10-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--grid-gap-lg); }
  .rp10-ant .rp-va { grid-template-columns: 136px minmax(0, 1fr); align-items: start; }
  .rp10-ant .rp-vt { -webkit-line-clamp: 2; }
}
@media (min-width: 1024px) {
  .rp10-panel { row-gap: var(--space-3); }
  .rp10-panel > .rp-player { grid-column: 1 / 9; grid-row: 1; }
  .rp10-panel > .rp10-side { grid-column: 9 / 13; grid-row: 1; }
  .rp10-panel > .rp10-ant { grid-column: 1 / 13; grid-row: 2; }
  .rp .rp10-title { font-size: clamp(2.5rem, 1rem + 1.6vw, 2.75rem); }
}
'''

CSS11 = '''
/* ===== 11 · Cine de dos pisos =====
   Una sola retícula de 12 columnas. Piso alto, la sala (brand-900 a todo el ancho, fondo de la primera fila):
   pantalla en las columnas 1 a 8 y, en 9 a 12, la cartelera arriba (alineada al canto superior de la pantalla)
   y la ficha de película abajo (alineada a la base de la franja del video). Piso bajo, sobre papel: el titular
   en 1 a 8 y el botón en 9 a 12, en la misma línea. Móvil: la sala lleva la pantalla; titular, botón, ficha
   y carril siguen sobre papel. */
.rp11-grid { position: relative; isolation: isolate; }
.rp11-grid::before { content: ""; grid-column: 1; grid-row: 1; z-index: -1; margin: 0 -50vw; background: var(--brand-900); }
.rp11-screen { grid-column: 1; grid-row: 1; padding: var(--space-3) 0; }
.rp11-grid > .rp11-title { grid-column: 1; grid-row: 2; }
.rp11-act { grid-column: 1; grid-row: 3; }
.rp11-side { grid-column: 1; grid-row: 4; display: flex; flex-direction: column; gap: var(--space-4); padding-top: var(--space-2); }
.rp11-side > .rpc-cr { order: -1; }
.rpc .rp11-side .rpc-cr { grid-template-columns: minmax(0, 1fr); }
.rpc .rp11-side .rpc-cr > div { display: flex; justify-content: space-between; align-items: baseline; gap: var(--space-2); padding: var(--space-2) 0; border-left: 0; border-top: 1px solid var(--brand-100); }
.rpc .rp11-side .rpc-cr dd { text-align: right; }
@media (min-width: 768px) { .rp11-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--grid-gap-lg); } }
@media (min-width: 1024px) {
  .rp11-grid { row-gap: 0; }
  .rp11-grid::before { grid-column: 1 / 13; grid-row: 1; }
  .rp11-screen { grid-column: 1 / 9; grid-row: 1; }
  .rp11-side { grid-column: 9 / 13; grid-row: 1; justify-content: space-between; gap: var(--space-3); padding: var(--space-3) 0; }
  .rp11-side > .rpc-cr { order: 0; }
  .rpc .rp11-side .rpc-cr > div { border-top-color: var(--brand-700); }
  .rpc .rp11-side .rpc-cr dt { color: var(--brand-100); }
  .rpc .rp11-side .rpc-cr dd { color: var(--white); }
  .rp11-grid > .rp11-title { grid-column: 1 / 9; grid-row: 2; align-self: center; padding-top: var(--space-4); font-size: clamp(2.25rem, 1rem + 1.6vw, 2.5rem); }
  .rp11-act { grid-column: 9 / 13; grid-row: 2; align-self: end; padding-top: var(--space-4); }
  .rp11-act .btn--wide { width: 100%; }
  .rp11-ant .rp-ant-l { grid-template-columns: minmax(0, 1fr); gap: var(--space-2); }
  .rp11-ant .rp-va { grid-template-columns: 120px minmax(0, 1fr); align-items: start; }
  .rp11-ant .rp-vt { -webkit-line-clamp: 2; }
  .rp11-ant .rp-ant-t, .rp11-ant .rp-vt { color: var(--white); }
  .rp11-ant .link-action, .rp11-ant .link-action:hover { color: var(--white); }
  .rp11-ant .link-action .icon { color: var(--brand-300); }
  .rp11-ant .rp-vd { color: var(--brand-100); }
  .rp11-ant .rp-vth { background: var(--brand-800); }
  .rp11-side :where(a):focus-visible, .rp11-ant .rp-va:focus-visible .rp-vth { outline-color: var(--white); }
}
'''

CSS12 = '''
/* ===== 12 · Función =====
   Sala a todo el ancho con canto rasgado. Escritorio: pantalla en las columnas 6 a 12 (737 × 414 a 1440); en
   1 a 5, el titular a 56 px alineado al canto superior de la pantalla y la ficha con el botón apoyados en la
   base de la franja del video. Fila inferior dentro de la sala: los tres anteriores numerados 01, 02, 03,
   uno por cada 4 columnas. Móvil: pantalla, titular, ficha, botón y carril. */
.rp12-band { position: relative; padding: var(--space-3) 0 var(--space-4); --bleed: var(--page-margin); }
.rp12-band::after { content: ""; position: absolute; left: 0; right: 0; top: calc(100% - 1px); height: 8px; background: var(--brand-900); clip-path: TORN_B; }
.rp12-copy { display: grid; gap: var(--space-3); align-content: space-between; }
.rp12-low { display: grid; gap: var(--space-3); }
.rp12-ant .rp-ant-l { counter-reset: rp12; }
.rp12-ant .rp-ant-l > li { counter-increment: rp12; }
.rp12-ant .rp-va { grid-template-columns: minmax(0, 1fr); }
.rp12-ant .rp-vt::before { content: counter(rp12, decimal-leading-zero); display: block; color: var(--brand-300); font-variant-numeric: tabular-nums; }
@media (min-width: 600px) { .rp12-band { --bleed: var(--page-margin-sm); } }
@media (min-width: 768px) {
  .rp12-ant .rp-ant-l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--grid-gap-lg); }
  .rp12-ant .rp-va { grid-template-columns: 136px minmax(0, 1fr); align-items: start; }
}
@media (min-width: 1024px) {
  .rp12-band { padding: var(--space-6) 0 var(--space-4); }
  .rp12-in { row-gap: var(--space-6); }
  .rp12-in > .rp-player { grid-column: 6 / 13; grid-row: 1; }
  .rp12-in > .rp12-copy { grid-column: 1 / 6; grid-row: 1; }
  .rp12-in > .rp12-ant { grid-column: 1 / 13; grid-row: 2; }
  .rp .rp12-title { font-size: clamp(3rem, 1rem + 2.8vw, 3.5rem); }
  .rpc .rp12-low .rpc-cr > div { padding: 0 var(--space-2); }
  .rpc .rp12-low .rpc-cr > div:first-child { padding-left: 0; }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .rpc .rp12-low .rpc-cr { grid-template-columns: minmax(0, 1fr); }
  .rpc .rp12-low .rpc-cr > div, .rpc .rp12-low .rpc-cr > div:first-child { display: flex; justify-content: space-between; align-items: baseline; gap: var(--space-2);
    padding: var(--space-1) 0; border-left: 0; border-top: 1px solid var(--brand-700); }
  .rpc .rp12-low .rpc-cr dd { text-align: right; }
  .rp .rp12-title { font-size: 2.5rem; }
}
'''

OPTS3 = {
    9: ("Sala centrada", hero9, CSS9,
        "Banda oscura a todo el ancho: título de película centrado, la pantalla 16:9 en las columnas 3 a 10, línea de tiempo fina, "
        "ficha y botón en una fila y la cartelera alineada debajo, en las mismas columnas."),
    10: ("Pantalla y créditos", hero10, CSS10,
         "Un panel de sala con su retícula: la pantalla en 8 columnas y, en las otras 4, el titular y la ficha de película con filetes "
         "y el botón apoyados en la base del video; los tres anteriores, uno por cada 4 columnas."),
    11: ("Cine de dos pisos", hero11, CSS11,
         "Arriba la sala con la pantalla y la cartelera; abajo, sobre papel, el titular, la ficha y el botón en la misma retícula."),
    12: ("Función", hero12, CSS12,
         "La sala a todo el ancho: titular grande y ficha a la izquierda apoyados en la base del video, pantalla en 7 columnas a la "
         "derecha y la cartelera numerada 01, 02, 03 dentro de la sala."),
}


def note3(n):
    name, _, _, logic = OPTS3[n]
    nav = "".join(
        (f'<a href="reproductor-{k}.html" aria-current="page">{k}. {OPTS3[k][0]}</a>' if k == n else
         f'<a href="reproductor-{k}.html">{k}. {OPTS3[k][0]}{ico("caret-right")}</a>') for k in OPTS3)
    return (f'\n  <section class="rp-note" aria-labelledby="rp-note-t"><h2 id="rp-note-t">Hero reproductor, cine prolijo, opción {n}: {name}</h2>'
            f'<p>{logic}</p><p>Retícula de 12 columnas con los márgenes de la Home, espaciado en múltiplos de 8 y tres niveles de texto. '
            'El video se ve entero en 16:9 verdadero; nada se monta sobre él ni se gira.</p>'
            f'<nav aria-label="Opciones de cine prolijo">{nav}</nav></section>\n')


SPACE_OK = re.compile(r"^(0|0px|auto|var\(--space-(1|2|3|4|5|6|8|10|12)\)|var\(--grid-gap-lg\)|var\(--page-margin(-sm|-lg)?\)|var\(--bleed\)|-50vw|(\d+)px)$")


def check3(n, css_opt):
    """Cine prolijo: nada girado (salvo la tira de «nadie», que es de pages.css), sin posiciones absolutas fuera de los
    cantos rasgados, sin márgenes negativos (solapes) salvo el fondo a sangre del piso alto, espaciados en múltiplos de 8."""
    name = f"reproductor-{n}"
    low = css_opt.lower()
    for bad in ("rotate", "translate", "scale(", "skew", "@keyframes", "animation", "transition", "z-index: 2", "z-index: 3"):
        assert bad not in low, f"«{bad}» en {name}"
    for sel, decl in rules(css_opt):
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "position" and v == "absolute":
                assert sel.strip().endswith("::after"), f"posición absoluta (capa) en {name}: {sel.strip()}"
            if re.match(r"^(margin|padding|gap|row-gap|column-gap)(-|$)", prop):
                for tok in re.findall(r"calc\([^)]*\)\)?|var\([^)]*\)|\S+", v):
                    if tok.startswith("calc("):
                        assert "-1 *" not in tok, f"margen negativo (solape) en {name}: {sel.strip()} {prop}: {v}"
                        continue
                    ok = SPACE_OK.match(tok)
                    assert ok, f"espaciado fuera del sistema en {name}: {sel.strip()} {prop}: {v}"
                    if ok.group(4):
                        assert int(ok.group(4)) % 8 == 0, f"espaciado que no es múltiplo de 8 en {name}: {sel.strip()} {prop}: {v}"
                    if tok == "-50vw":
                        assert "::before" in sel and prop == "margin", f"margen negativo fuera del fondo a sangre en {name}: {sel.strip()}"


PAIRS += [
    ("Cine prolijo", "rótulo de la ficha brand-100 sobre la sala", "brand-100", "brand-900", 4.5),
    ("Cine prolijo", "dato de la ficha blanco sobre la sala", "white", "brand-900", 4.5),
    ("Cine prolijo", "rótulo de la ficha gray-700 sobre papel (11)", "gray-700", "white", 4.5),
    ("Cine prolijo", "cápsula clara contra la sala", "brand-300", "brand-900", 3),
    ("Cine prolijo", "texto de la cápsula clara", "brand-900", "brand-300", 4.5),
    ("Cine prolijo", "disco marino contra la cápsula clara", "brand-900", "brand-300", 3),
    ("Cine prolijo", "número 01 a 03 brand-300 sobre la sala (12)", "brand-300", "brand-900", 4.5),
    ("Cine prolijo", "avance brand-300 contra su pista brand-700", "brand-300", "brand-700", 3),
    ("Cine prolijo", "señal para bajar brand-100 sobre la sala (9)", "brand-100", "brand-900", 4.5),
]

# ============================================================================ comprobaciones
class Tree(HTMLParser):
    VOID = {"img", "br", "hr", "input", "meta", "link", "source", "use", "path", "col", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.found = [], {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for hook in ("data-hero-player", "data-hero-frame", "data-hero-poster", "data-hero-controls", "data-hero-chip",
                     "data-hero-sound", "data-hero-pause"):
            if hook in a:
                self.found[hook] = [dict(x[1]) for x in self.stack]
        if tag not in self.VOID:
            self.stack.append((tag, a))

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        while self.stack:
            t, _ = self.stack.pop()
            if t == tag:
                break


def rules(css):
    flat = re.sub(r"@media[^{]*\{|@keyframes[^{]*\{", "", css)
    return re.findall(r"([^{}]+)\{([^{}]*)\}", flat)


def check(n, page, hero, css):
    name = f"reproductor-{n}"
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"guion largo en {name}"
    assert not re.search(r"[—–]", css + hero), f"guion largo en el código de {name}"
    for bad in ("<b>", "<b ", "<strong", "<em", "<i>", "<i ", "<u>"):
        assert bad not in hero, f"«{bad}» en el hero de {name}"
    text = re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->", "", hero, flags=re.S))
    assert not re.search(r"\b[A-ZÁÉÍÓÚÑ]{3,}\b", text), f"mayúsculas sostenidas en {name}: {re.findall(r'[A-ZÁÉÍÓÚÑ]{3,}', text)}"
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "fw-bold", "fw-black", "fw-semibold", "gradient(", "blur(",
                "backdrop-filter", "drop-shadow", "text-shadow", "mix-blend", "rgba(", "hsla(", "color-mix", "--junior-",
                "--sel-", "--color-live", "box-shadow", "#000"):
        assert bad not in low, f"«{bad}» en el CSS de {name}"
    # Animaciones solo dentro de prefers-reduced-motion: no-preference, y fotogramas solo de transform/opacidad
    outside = css.replace(MOTION, "").replace(MOTION2, "")
    assert "animation" not in outside and "@keyframes" not in outside and "transition" not in outside, f"movimiento fuera del bloque de movimiento en {name}"
    for body in re.findall(r"@keyframes[^{]*\{((?:[^{}]*\{[^{}]*\})*)\s*\}", MOTION + MOTION2):
        for prop in re.findall(r"([a-z-]+)\s*:", body):
            assert prop in ("transform", "opacity"), f"fotograma de {prop} en {name}"
    for sel, decl in rules(css):
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight":
                assert v in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"), f"peso {v} en {name}: {sel.strip()}"
            if prop == "font-size":
                ok = v.startswith("var(--fs-") and v not in ("var(--fs-label)",) or re.fullmatch(r"clamp\(.*\)", v) or (
                    v.endswith("rem") and float(v[:-3]) >= .875)
                assert ok, f"texto por debajo de 14 px o sin token en {name}: {sel.strip()} {v}"
            if prop.startswith("border") and not prop.startswith("border-radius") and prop != "border-collapse":
                ok3 = n in OPTS3 and v in ("1px solid var(--brand-700)", "1px solid var(--brand-100)", "var(--brand-100)", "var(--brand-700)")
                assert v in ("0", "none") or ok3, f"borde en {name}: {sel.strip()} {prop}: {v}"
            if "filter" in prop:
                assert prop == "filter" and v == "none", f"filtro en {name}: {sel.strip()} {prop}: {v}"
            if prop.startswith("outline"):
                assert "focus" in sel or v in ("0", "none"), f"contorno fuera del foco en {name}: {sel.strip()}"
            if prop in ("background", "background-color", "--b-bg", "--b-disc"):
                assert "white" not in v and "#fff" not in v.lower(), f"relleno blanco en {name}: {sel.strip()} {prop}"
            if prop == "--b-bg":
                assert v in ("var(--brand-900)", "var(--brand-800)", "var(--brand-300)", "var(--brand-100)"), f"cápsula fuera del sistema en {name}: {v}"
                if v in ("var(--brand-300)", "var(--brand-100)"):
                    assert ".rp-dark" in sel or ".rp7-copy" in sel, f"cápsula clara fuera del oscuro en {name}: {sel.strip()}"
            if any(x in sel for x in ("rp-player", "iframe", "rp-poster", "-box")) and not sel.strip().endswith("::after") and ".play" not in sel:
                assert prop not in ("rotate", "scale", "transform", "translate", "clip-path"), f"el video se gira, escala o recorta en {name}: {sel.strip()} {prop}"
            if prop == "transition":
                props = [p.strip().split(" ")[0] for p in v.split(",")]
                assert all(p in ("transform", "opacity") for p in props), f"transición de {props} en {name}"
            if prop == "animation":
                assert re.match(r"rp-(prog|beat|nudge|rise|strip|drop|in|band)\b", v), f"animación desconocida en {name}: {v}"
    # Ganchos de main.js §8 y su estructura (insertBefore exige hijos directos del marco)
    tr = Tree()
    tr.feed(hero)
    for hook in ("data-hero-player", "data-hero-frame", "data-hero-poster", "data-hero-controls", "data-hero-chip", "data-hero-sound", "data-hero-pause"):
        assert hook in tr.found, f"falta {hook} en {name}"
    assert "data-hero-frame" in tr.found["data-hero-poster"][-1], f"el póster no es hijo directo del marco en {name}"
    assert "data-hero-frame" in tr.found["data-hero-controls"][-1], f"los controles no son hijos directos del marco en {name}"
    anc = tr.found["data-hero-frame"]
    assert any("data-hero-player" in a for a in anc), f"el marco no está dentro del reproductor en {name}"
    assert "hero-stage" in anc[0].get("class", "").split(), f"el reproductor no está dentro de .hero-stage en {name}"
    assert any("data-hero-player" in a for a in tr.found["data-hero-chip"]), f"el rótulo no está dentro del reproductor en {name}"
    assert hero.count("data-hero-frame") == 1 and hero.count("data-hero-player") == 1
    assert 'class="hero-stage__frame' not in hero and "tt-cover" not in hero, f"queda el marco recortado en {name}"
    for t in ('id="hero-title"', f"Video: {TITLE}", "hs-key", "<span>nadie</span>", "Ver el programa", "Todos los programas", "Último programa",
              HOST, SCHED, DUR, 'data-video="sbECwF3dEaI"', 'href="video.html"', "data-tira", 'id="t1-next"'):
        assert t in hero, f"falta «{t}» en {name}"
    for a in ANT:
        assert a["t"] in hero and a["dur"] in hero and a["img"] in hero, f"falta el video anterior «{a['t']}» en {name}"
    assert 'href="#t1-next"' not in hero or 'id="t1-next"' in hero
    # Fotos: cada una una vez; junior-bicampeon sale una vez en el hero y una como decoración del partido de Junior (aria-hidden)
    main = page[page.index('<h1 class="visually-hidden">'):page.index("</main>")]
    seen = {}
    for src in re.findall(r'<img[^>]+src="([^"]+)"', main):
        nm = src.rsplit("/", 1)[-1]
        if nm.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[nm] = seen.get(nm, 0) + 1
    for nm, c in seen.items():
        assert c == 1 or (nm == "junior-bicampeon.webp" and c == 2), f"la foto {nm} sale {c} veces en {name}"
    assert hero.count("junior-bicampeon.webp") == 1 and hero.count("js-2.webp") == 1
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        assert f'id="i-{nm}"' in page, f"icono {nm} sin símbolo en {name}"
    for hook in ('data-module="M1"', 'data-module="M2"', 'data-module="M3"', 'data-module="M7"', "site-footer", "data-header"):
        assert hook in page, f"falta {hook} en {name}"


# ============================================================================ salida
ARGS = sys.argv[1:]
ALL_OPTS = {**OPTS, **OPTS2, **OPTS3}
ONLY = {int(a) for a in ARGS if a.isdigit()} or set(ALL_OPTS)
TABLE = contrast_table()
assert "rp-page" not in SRC


def check2(n, page, hero, css):
    """Segunda ronda: capas de marca presentes, capítulos marcados como ejemplo, guion de página sin trampas."""
    name = f"reproductor-{n}"
    assert "rp-tag" in hero or "rp-eyebrow" in hero or "rp7-copy" in hero, f"falta la pieza de marca en {name}"
    if "data-seek" in hero:
        assert hero.count("data-seek=") == 4 and NOTE_EJ in hero, f"capítulos sin nota de ejemplo en {name}"
    if "data-rp-count" in hero:
        assert "data-rp-wipe" in hero and "Próximo programa" in hero
    for t in ("TORN_", "STRIP"):
        assert t not in css, f"marcador sin sustituir {t} en {name}"
    low = SCRIPT.lower()
    for bad in ("innerhtml", "eval(", "document.write", "localstorage"):
        assert bad not in low
    assert "!important" not in css, f"!important en {name}"


for n in sorted(ONLY):
    nm, fn, ocss, logic = ALL_OPTS[n]
    hero = fn()
    page = SRC[:H0] + hero + SRC[H1:]
    m0 = page.index('<div class="container home">')
    mend = page.index("</main>")
    body = page[m0:mend]
    i = body.rindex("</div>")
    page = page[:m0] + body[:i] + (note(n) if n in OPTS else note2(n) if n in OPTS2 else note3(n)) + body[i:] + page[mend:]
    if n in OPTS:
        css = COMMON + ocss + MOTION
    elif n in OPTS3:
        check3(n, (COMMON3 + ocss).replace("TORN_B", "polygon(0 0)"))
        css = (COMMON + COMMON3 + ocss + MOTION).replace("TORN_B", torn("bottom"))
    else:
        css = (COMMON + COMMON2 + ocss + MOTION + MOTION2).replace("TORN_B", torn("bottom")).replace("TORN_T", torn("top", seed=23)).replace(
            "TORN_R", torn("right", n=40, depth=8, seed=31)).replace("STRIP", STRIP)
    check(n, page, hero, css)
    if n in OPTS2:
        check2(n, page, hero, css)
        page = page.replace("</body>", SCRIPT + "</body>", 1)
    page = page.replace("<body>", f'<body class="rp-page rp-page{n}">', 1)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>Hero reproductor, opción {n}: {nm.lower()} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / f"reproductor-{n}.html").write_text(page, encoding="utf-8")
    print("ok", f"reproductor-{n}.html")

if "--tabla" in ARGS:
    for r in TABLE:
        print(f"{r[0]:15} {r[1]:44} {r[2]:>10} sobre {r[3]:<10} {r[4]:5.2f}:1 (mín. {r[5]})")
