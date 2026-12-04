#!/usr/bin/env python3
"""Portada «cinematográfica total»: html/nueva/opciones/total-1..4.html (cabecera + hero + tira de partidos).

Encargo: que la portada entera se sienta una pieza de cine, no un sitio con un video dentro. Cuatro
conceptos distintos (no variaciones de color), cada uno con su propia cabecera integrada:

  1 · Apertura: pantalla completa (100svh) con bandas de cine reales; el video llena la franja central a
      2,39:1 y la portada se abre con una secuencia de créditos que entra una sola vez al cargar
      («Habla Deportes presenta», programa, titular, créditos). Cabecera mínima tipo barra de reproductor
      dentro de la banda superior. Es de pantalla completa a propósito: señal para bajar a los partidos.
  2 · Cartel: póster de estreno impreso sobre papel blanco. Línea «presenta», tríptico (rótulo y botón |
      tráiler | cartelera), título de película centrado bajo la imagen y bloque de créditos al pie en
      columnas centradas. Cabecera de créditos superiores: logo, secciones al centro con filetes, buscador.
  3 · Marquesina: la sala vista desde el vestíbulo. Arriba, el letrero de la marquesina (tablero con
      ranuras, bombillos cuadrados que se encienden una vez) con el título; debajo, la pantalla y la
      cartelera de carteles verticales. Cabecera de marquesina con canto de bombillos.
  4 · Montaje: la sala de edición. Visor con guías de área segura, panel de secuencia (título y ficha
      como inspector) y línea de tiempo a todo el ancho: regla de tiempo, pista del programa con cabezal
      que avanza con el video y rollo de película con los videos anteriores. Cabecera de barra de editor.

Función que se conserva: main.js §8 (data-hero-*), rótulo que pasa a «En vivo» al aire (cuadrado azul
que late, sin rojo ni pastilla), tres videos anteriores, «Todos los programas», «Ver el programa», la
tira de partidos y el módulo siguiente (M2) de la Home tal cual. Móvil: video primero a todo el ancho,
luego los videos anteriores y luego el titular con el botón.

Reglas: Archivo e Inter solo 400/500, sin mayúsculas sostenidas ni cursivas, palabra «nadie» sobre la
tira azul irregular (.hs-w/.hs-key de pages.css), sin sombras, sin bajada, fotos a color natural (sin
filtros), AA, movimiento solo transform/opacity, finito o detenible, y prefers-reduced-motion.
No toca la Home, nueva-src, los CSS compartidos, main.js ni cine-*.html.
Uso: python3 propuesta/nueva/portada-opciones/gen_total_opciones.py [1 2 3 4]  (sin argumentos: todas)"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"

# ---------------------------------------------------------------- piezas tomadas de la Home
m1 = SRC.index("<!-- M1 · Hero")
sec = SRC.index('<section class="hero-stage', m1)
t0 = SRC.index('<section class="tira"', sec)
t1 = SRC.index("</section>", t0) + len("</section>")
end = SRC.index("</section>", t1) + len("</section>")
TIRA = SRC[t0:t1]
assert "<section" not in TIRA[1:], "la tira trae secciones anidadas"
h0 = SRC.index('<header class="site-header" data-header>')
h1 = SRC.index("</header>", h0) + len("</header>")
HEADER = SRC[h0:h1]

TITLE = "El refuerzo de Junior que nadie esperaba"
ANT = [
    dict(img="seleccion-gol.webp", w=520, h=358, f="40% 40%", dur="18 min",
         t="Lista de la Selección: cinco novedades y una ausencia"),
    dict(img="junior-bicampeon.webp", w=1080, h=1080, f="50% 45%", dur="22 min",
         t="Mercado de Junior: quién llega, quién se va y qué es humo"),
    dict(img="nacional-celebracion.webp", w=520, h=358, f="40% 40%", dur="31 min",
         t="Análisis táctico de Nacional: cómo se le juega"),
]
SHOW = "El show de las mañanas"
HOST = "Juan Salvador Bárcena"
SCHED = "De lunes a viernes, 10:00 a. m."
DUR = "1:51:20"
DUR_S = 1 * 3600 + 51 * 60 + 20


def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


POSTER = ('<a class="hero-stage__poster" href="video.html" data-hero-poster>'
          '<img class="media__img" src="assets/img/js-2.webp" alt="Juan Salvador Bárcena, de camiseta negra y gafas, pensativo con la mano en la barbilla, sentado ante el micrófono de Habla Deportes" width="1719" height="915" style="--focus: 60% 35%" fetchpriority="high" decoding="async">'
          f'<span class="play play--lg">{ico("play-fill")}</span><span class="visually-hidden">Ver el video</span></a>')
CONTROLS = ('<div class="hero-stage__controls tt-ctl" data-hero-controls hidden>'
            '<button class="hero-stage__sound" type="button" data-hero-sound aria-pressed="false">'
            f'<span class="hero-stage__ico hero-stage__ico--off">{ico("speaker-x-fill")}</span>'
            f'<span class="hero-stage__ico hero-stage__ico--on">{ico("speaker-high-fill")}</span>'
            '<span data-hero-sound-label>Activar sonido</span></button>'
            '<button class="icon-btn icon-btn--on-dark hero-stage__pause" type="button" data-hero-pause aria-pressed="false">'
            f'{ico("pause-fill", "icon icon-pause")}{ico("play-fill", "icon icon-play")}'
            '<span class="visually-hidden" data-hero-pause-label>Pausar el video</span></button></div>')
PLAYER_ATTRS = 'data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA"'
CHIP = '<span class="tt-chip hero-stage__chip" data-hero-chip>Último programa</span>'
BAR = '<div class="tt-bar" aria-hidden="true"><span></span></div>'


def frame(p, inner="", extra=""):
    return f'<div class="hero-stage__frame media tt-frame {p}-frame{extra}" data-hero-frame>{POSTER}{inner}</div>'


def title(p):
    words = TITLE.split(" ")
    spans = " ".join(
        f'<span class="hs-w{" hs-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>'
        for i, w in enumerate(words))
    return (f'<h2 class="tt-title {p}-title" id="hero-title"><a href="video.html">'
            f'<span class="visually-hidden">Video: {TITLE}</span><span aria-hidden="true">{spans}</span></a></h2>')


def button(p, light=True):
    cls = "btn tt-btn " + ("tt-btn--light" if light else "btn--primary tt-btn--brand")
    return f'<a class="{cls} {p}-btn" href="video.html">{ico("play-fill")}Ver el programa</a>'


def credits(p, rows):
    items = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
    return f'<dl class="tt-credits {p}-credits">{items}</dl>'


CR3 = [("Conduce", HOST), ("Emisión", SCHED), ("Duración", DUR)]


def cards(p, kind="side", cls=""):
    """kind 'side': cartel 2:3 con título al lado; 'clip': fotograma 16:9 en rollo de película."""
    out = []
    for n, a in enumerate(ANT):
        shape = "tt-frm" if kind == "clip" else "tt-pst"
        img = (f'<span class="{shape} {p}-pst"><img src="assets/img/{a["img"]}" alt="" width="{a["w"]}" height="{a["h"]}" '
               f'style="--focus: {a["f"]}" loading="lazy" decoding="async"></span>')
        dur = f'<span class="tt-dur {p}-dur"><span class="visually-hidden">Duración: </span>{a["dur"]}</span>'
        txt = f'<span class="tt-pt {p}-pt">{a["t"]}</span>'
        out.append(f'<li class="{p}-li tt-li{cls}" style="--n:{n}"><a class="tt-card tt-card--{kind} {p}-card" href="video.html">{img}'
                   f'<span class="tt-cap {p}-cap">{txt}{dur}</span></a></li>')
    return "".join(out)


def all_link(p, text="Todos los programas"):
    return f'<a class="tt-all {p}-all" href="videos.html">{text}{ico("arrow-right", "icon tt-all-i")}</a>'


def bill(p, kind="side", head="Videos anteriores", link_bottom=False):
    hd = f'<h3 class="tt-bt" id="{p}-ant-t">{head}</h3>'
    if link_bottom:
        return (f'<nav class="tt-bill {p}-bill" aria-labelledby="{p}-ant-t"><div class="tt-bh {p}-bh">{hd}</div>'
                f'<ol class="tt-rail {p}-rail" role="list">{cards(p, kind)}</ol><p class="{p}-allp">{all_link(p)}</p></nav>')
    return (f'<nav class="tt-bill {p}-bill" aria-labelledby="{p}-ant-t"><div class="tt-bh {p}-bh">{hd}{all_link(p)}</div>'
            f'<ol class="tt-rail {p}-rail" role="list">{cards(p, kind)}</ol></nav>')


def section(p, inner, comment):
    return (f'<!-- M1 · Hero «cinematográfica total», {comment}.\n     Video: main.js §8 (autoplay silenciado, sonido a un clic; rótulo propio cuando está al aire).\n'
            f'     Tira de partidos: la misma de la Home (Datafactory). -->\n'
            f'<section class="hero-stage tt {p}" data-module="M1" aria-labelledby="hero-title">\n'
            f'  {inner}\n  <div class="container tt-tira {p}-tira" id="{p}-next">\n    {TIRA}\n  </div>\n</section>')


# ============================================================================ CSS común
COMMON = '''
/* ===== Portada «cinematográfica total»: base común (Archivo/Inter 400/500) ===== */
.tt { position: relative; isolation: isolate; background: var(--white); color: var(--gray-900);
  --room: var(--brand-900); --ink: var(--white); --ink-2: rgba(255, 255, 255, .74); --line: rgba(255, 255, 255, .16); --hl: var(--brand-300); --edge: var(--page-margin); }
@media (min-width: 600px) { .tt { --edge: var(--page-margin-sm); } }
@media (min-width: 1024px) { .tt { --edge: var(--page-margin-lg); } }
.tt :where(h2, h3, p, ol, ul, dl, dd) { margin: 0; }
.tt :where(ol, ul) { padding: 0; list-style: none; }
.tt :where(li) { position: relative; }
.tt a { color: inherit; text-decoration: none; }
.tt-room { position: relative; background: var(--room); color: var(--ink); }
.tt-room :where(a, button):focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; }

/* Título de película: Archivo 500 al 75 % de anchura; el impacto es tamaño y aire, no peso */
.tt-title { font-family: var(--font-display); font-weight: var(--fw-medium); font-style: normal; font-stretch: 75%; line-height: .94; letter-spacing: -.02em; color: var(--ink); text-wrap: balance; }
.tt-title a { display: block; }
.tt-title a:focus-visible { outline-offset: 6px; }
.tt-title a:hover .hs-w:not(.hs-key) > span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .08em; text-decoration-color: var(--hl); }
.tt-title a:hover .hs-key::before { background: var(--brand-700); }

/* Rótulo del video: cuadrado azul + texto. Al aire, main.js cambia el texto y el cuadrado late */
.tt .tt-chip { position: static; display: inline-flex; align-items: center; gap: 8px; padding: 0; background: none; color: var(--ink); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; white-space: nowrap; }
.tt .tt-chip::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--hl); }
.tt .hero-stage__chip--live { background: none; color: var(--ink); }

.tt-credits { display: flex; flex-wrap: wrap; gap: 8px 32px; font-size: var(--fs-meta); line-height: 1.35; }
.tt-credits > div { display: grid; gap: 2px; }
.tt-credits dt { color: var(--ink-2); font-size: var(--fs-label); }
.tt-credits dd { color: var(--ink); font-weight: var(--fw-medium); font-variant-numeric: tabular-nums; }

.tt .tt-btn { min-height: 48px; padding-inline: 20px; gap: 10px; border-radius: var(--radius-ctrl); font-weight: var(--fw-medium); white-space: nowrap; }
.tt .tt-btn--light { background: var(--white); color: var(--brand-700); border-color: var(--white); }
.tt .tt-btn--light:hover { background: var(--brand-50); }
.tt .tt-btn--light:active { background: var(--brand-100); }
.tt .tt-btn--brand { color: var(--white); }
.tt .tt-btn--brand:hover { background: var(--brand-700); }

.tt .hero-stage__sound { min-height: 40px; padding-inline: 12px; border: 1px solid rgba(255, 255, 255, .42); border-radius: var(--radius-ctrl);
  background: rgba(15, 33, 51, .72); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.tt .hero-stage__sound:hover { background: var(--brand-800); }
.tt .hero-stage__pause { width: 40px; height: 40px; border: 1px solid rgba(255, 255, 255, .42); border-radius: var(--radius-ctrl); background: rgba(15, 33, 51, .72); }
.tt .hero-stage__poster .play { transition: scale var(--dur-base) var(--ease-out); }
.tt .hero-stage__poster:hover .play { scale: 1.06; }

/* Barra de avance: dura lo que el programa y se detiene con la pausa */
.tt-bar { position: relative; height: 3px; overflow: hidden; background: rgba(255, 255, 255, .22); }
.tt-bar > span { position: absolute; inset: 0; background: var(--hl); transform-origin: 0 50%; transform: scaleX(0); }
html[data-aire="si"] .tt-bar > span { transform: none; }

/* Videos anteriores: carteles 2:3 y fotogramas 16:9 a color natural */
.tt-pst, .tt-frm { position: relative; display: block; overflow: hidden; border-radius: 2px; background: var(--brand-800); }
.tt-pst { aspect-ratio: 2 / 3; }
.tt-frm { aspect-ratio: 16 / 9; }
.tt-pst img, .tt-frm img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); transition: scale var(--dur-base) var(--ease-out); }
.tt-card { display: grid; gap: 10px; align-content: start; }
.tt-card:hover :is(.tt-pst, .tt-frm) img { scale: 1.05; }
.tt-card:hover .tt-pt { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.tt .tt-card:focus-visible { outline: 0; }
.tt-card:focus-visible :is(.tt-pst, .tt-frm) { outline: 2px solid var(--ink); outline-offset: 3px; }
.tt-cap { display: grid; gap: 4px; align-content: start; }
.tt-pt { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; text-wrap: pretty; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.tt-dur { font-size: var(--fs-label); line-height: 1.3; color: var(--ink-2); font-variant-numeric: tabular-nums; }
.tt-bh { display: flex; align-items: baseline; justify-content: space-between; gap: 16px; }
.tt-bt { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.tt-all { display: inline-flex; align-items: center; gap: 6px; min-height: 32px; font-size: var(--fs-meta); font-weight: var(--fw-medium); color: var(--hl); white-space: nowrap; }
.tt-all-i { width: 16px; height: 16px; transition: translate var(--dur-fast) var(--ease-out); }
.tt-all:hover { text-decoration: underline; text-underline-offset: 3px; }
.tt-all:hover .tt-all-i { translate: 3px 0; }

/* Recorte «cover» del video (pantallas que no son 16:9) */
.tt .tt-cover { aspect-ratio: auto; container-type: size; }
.tt .tt-cover iframe { inset: 50% auto auto 50%; width: max(100cqw, 177.78cqh); height: max(100cqh, 56.25cqw); translate: -50% -50%; }

.tt-tira { padding-top: var(--space-4); scroll-margin-top: 72px; }

/* Móvil y tableta: los videos anteriores son una fila deslizable que sangra hasta los bordes */
@media (max-width: 1023px) {
  .tt .tt-rail { display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; overscroll-behavior-x: contain;
    margin-inline: calc(-1 * var(--edge)); padding-inline: var(--edge); scroll-padding-inline: var(--edge); }
  .tt-rail::-webkit-scrollbar { display: none; }
  .tt-rail > li { flex: 0 0 124px; scroll-snap-align: start; }
  .tt .tt-card--side { grid-template-columns: minmax(0, 1fr); }
  .tt-tira { padding-top: var(--space-3); }
}
/* Tableta: los tres anteriores caben a lo ancho; cartel de 64 px y título al lado */
@media (min-width: 600px) and (max-width: 1023px) {
  .tt .tt-rail:has(.tt-card--side) { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-2); overflow: visible; margin: 0; padding: 0; }
  .tt .tt-card--side { grid-template-columns: 64px minmax(0, 1fr); gap: 12px; }
}

@media (prefers-reduced-motion: no-preference) {
  .tt.is-playing .tt-bar > span, .tt.is-playing .tt-head { animation: tt-prog DURSs linear forwards; }
  .tt:has([data-hero-pause][aria-pressed="true"]) :is(.tt-bar > span, .tt-head) { animation-play-state: paused; }
  @keyframes tt-prog { to { transform: scaleX(1); } }
  .tt .hero-stage__chip--live::before { animation: tt-beat 1.6s ease-in-out infinite; }
  @keyframes tt-beat { 50% { opacity: .25; } }
  .tt-in { animation: tt-in .8s cubic-bezier(.2, .8, .2, 1) both; animation-delay: var(--d, 300ms); }
  @keyframes tt-in { from { opacity: 0; transform: translateY(14px); } }
  .tt-li { animation: tt-li .8s cubic-bezier(.2, .8, .2, 1) both; animation-delay: calc(var(--d0, 420ms) + var(--n) * 90ms); }
  @keyframes tt-li { from { opacity: 0; transform: translateY(16px); } }
}
'''.replace("DURS", str(DUR_S))


# ============================================================================ 1 · Apertura
# Canto rasgado de la casa: los mismos puntos de clip-path de la cabecera de la Home (components.css,
# .site-header .masthead::after), leídos del archivo para que no se desvíen.
_COMP = (ROOT / "assets" / "css" / "components.css").read_text(encoding="utf-8")
_m = re.search(r"\.site-header \.masthead::after \{[^}]*?clip-path: (polygon\([^;]+\));", _COMP, flags=re.S)
assert _m, "no encontré el canto rasgado de la cabecera en components.css"
RAGGED = _m.group(1)


def opt1():
    p = "t1"
    inner = f'''<div class="tt-room t1-room hero-stage__player" {PLAYER_ATTRS}>
    <div class="t1-stage">
      <div class="t1-screen">
        {frame(p, '<span class="t1-scrim" aria-hidden="true"></span>' + CONTROLS, " tt-cover")}
        <div class="t1-barwrap">{BAR}</div>
        <div class="container t1-lab"><p class="t1-label">{CHIP}</p></div>
        <div class="container t1-over"><div class="t1-copy">
          {title(p)}
          <p class="t1-act">{button(p)}</p>
        </div></div>
      </div>
      <div class="container t1-bot">
        <div class="t1-cr">{credits(p, CR3)}</div>
        {bill(p)}
        <a class="t1-cue" href="#t1-next"><span>Bajar a los partidos de la fecha</span>{ico("caret-down", "icon t1-cue-i")}</a>
      </div>
    </div>
  </div>'''
    return section(p, inner, "opción total-1: apertura (pantalla completa con bandas de cine 2,39:1, canto rasgado de la casa; cabecera de reproductor)")


CSS1 = '''
/* ===== 1 · Apertura: pantalla completa con bandas reales y canto rasgado =====
   Escritorio: la portada ocupa la pantalla (100svh). Tres franjas: banda superior (la cabecera), imagen
   a 2,39:1 (alto = min(ancho / 2,39, pantalla menos 88 arriba y 184 abajo)) y banda inferior (créditos,
   videos anteriores y señal para bajar). Rótulo del reproductor arriba a la izquierda de la imagen;
   título y botón abajo a la izquierda, con degradado de legibilidad. Sin secuencia de entrada: el hero
   está compuesto desde el primer fotograma (como mucho, un fundido corto del conjunto).
   Canto rasgado: el de la cabecera de la Home (mismos puntos), en el borde inferior de la cabecera y en
   el cierre de la sala sobre el papel de la tira. */
.t1-room::after { content: ""; position: absolute; left: 0; right: 0; top: calc(100% - 1px); z-index: 3; height: 7px; background: var(--room); pointer-events: none;
  clip-path: RAGGED; }
.t1-stage { position: relative; display: flex; flex-direction: column; gap: var(--space-2); padding: 0 var(--edge) var(--space-4); }
.t1-stage > .container, .t1-screen, .t1-over, .t1-copy, .t1-bot, .t1-lab { display: contents; }
.t1-frame { order: 1; margin-inline: calc(-1 * var(--edge)); }
.t1 .t1-frame { aspect-ratio: 16 / 9; }
.t1-scrim { display: none; }
.t1-barwrap { order: 2; margin: calc(-1 * var(--space-2)) calc(-1 * var(--edge)) 0; }
.t1-label { order: 3; display: flex; align-items: center; min-height: 20px; }
.t1-bill { order: 4; display: grid; gap: 12px; margin-top: var(--space-1); }
.t1-title { order: 5; margin-top: var(--space-2); font-size: clamp(2.5rem, 1.6rem + 3.6vw, 3.25rem); }
.t1-cr { order: 6; }
.t1-act { order: 7; margin-top: var(--space-1); }
.t1-cue { display: none; }
@media (min-width: 600px) and (max-width: 1023px) { .t1-frame, .t1-barwrap { margin-inline: 0; } .t1-stage { padding-top: var(--space-3); } }

@media (min-width: 1024px) {
  .t1 { --band-t: 88px; --band-b: 184px; --ih: min(calc(100vw / 2.39), calc(100svh - var(--band-t) - var(--band-b))); }
  .t1 ~ * { position: relative; }
  .t1-stage { display: grid; grid-template-rows: minmax(var(--band-t), 1fr) var(--ih) minmax(var(--band-b), 1fr); height: 100svh; min-height: 640px; gap: 0; padding: 0; }
  .t1-screen { grid-row: 2; display: block; position: relative; }
  .t1-frame { position: absolute; inset: 0; margin: 0; }
  .t1 .t1-frame { aspect-ratio: auto; }
  .t1 .t1-frame .play { top: 46%; }
  /* Degradados de legibilidad: arriba para el rótulo; abajo a la izquierda para el título (AA) */
  .t1-scrim { display: block; position: absolute; inset: 0; z-index: 1; pointer-events: none;
    background: linear-gradient(to top, rgba(15, 33, 51, .92) 0%, rgba(15, 33, 51, .62) 34%, rgba(15, 33, 51, 0) 62%),
                linear-gradient(to right, rgba(15, 33, 51, .55) 0%, rgba(15, 33, 51, 0) 58%),
                linear-gradient(to bottom, rgba(15, 33, 51, .6) 0%, rgba(15, 33, 51, 0) 22%); }
  .t1 .hero-stage__controls { z-index: 4; top: var(--space-3); right: var(--edge); bottom: auto; }
  .t1-barwrap { position: absolute; left: 0; right: 0; bottom: 0; z-index: 3; margin: 0; }
  .t1-lab { display: block; position: absolute; inset: 0 0 auto; z-index: 2; pointer-events: none; }
  .t1-label { min-height: 40px; margin-top: var(--space-3); }
  .t1-over { display: block; position: absolute; inset: auto 0 0; z-index: 2; pointer-events: none; }
  .t1-copy { display: flex; align-items: flex-end; gap: var(--space-4); padding-bottom: var(--space-4); }
  .t1-copy > * { pointer-events: auto; }
  .t1-title { margin: 0; max-width: 11.5em; font-size: clamp(3.25rem, 1.4rem + 3.4vw, 5rem); }
  .t1-act { margin: 0 0 6px; }
  /* Banda inferior: créditos (columnas 1 a 5) y videos anteriores (6 a 12) */
  .t1-stage > .t1-bot { display: grid; }
  .t1-bot { grid-row: 3; position: relative; grid-template-columns: repeat(12, minmax(0, 1fr)); grid-template-rows: auto 1fr; column-gap: var(--grid-gap-lg);
    align-content: start; min-height: 100%; padding-block: var(--space-3) var(--space-2); }
  .t1-cr { grid-column: 1 / 6; grid-row: 1; }
  .t1 .t1-credits { gap: 8px 32px; }
  .t1-bill { grid-column: 6 / 13; grid-row: 1; margin: 0; gap: 8px; }
  .t1-bh { padding-bottom: 8px; border-bottom: 1px solid var(--line); }
  .t1-all { min-height: 20px; }
  .t1 .t1-rail { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--grid-gap-lg); }
  .t1-card { grid-template-columns: 44px minmax(0, 1fr); gap: 12px; }
  /* Señal para bajar: bajo los créditos, apoyada en el canto inferior de la pantalla */
  .t1-cue { grid-column: 1 / 6; grid-row: 2; align-self: end; justify-self: start; display: inline-flex; align-items: center; gap: 8px; min-height: 44px;
    font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; color: var(--ink-2); }
  .t1-cue:hover { color: var(--ink); }
  .t1-cue-i { width: 20px; height: 20px; color: var(--hl); }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .t1-cr { grid-column: 1 / 5; }
  .t1 .t1-credits { display: grid; gap: 6px; }
  .t1 .t1-credits > div { grid-template-columns: 5.5em minmax(0, 1fr); gap: 8px; }
  .t1-bill { grid-column: 5 / 13; }
  .t1-card { grid-template-columns: 36px minmax(0, 1fr); }
}
/* Sin entrada escalonada: el titular, la tira y los carteles están quietos desde el primer fotograma */
.t1 .hs-w > span, .t1 .hs-key::before, .t1 .hs-key > span, .t1 .tt-li { animation: none; }
@media (prefers-reduced-motion: no-preference) {
  /* Como mucho, un fundido corto del conjunto (0,4 s) y la flecha para bajar que se mece tres veces */
  .t1-stage { animation: t1-fade .4s var(--ease-out) both; }
  @keyframes t1-fade { from { opacity: 0; } }
  .t1-cue-i { animation: t1-nudge 1.2s ease-in-out 1s 3; }
  @keyframes t1-nudge { 50% { transform: translateY(4px); } }
}
'''.replace("RAGGED", RAGGED)


# ============================================================================ 2 · Cartel
def opt2():
    p = "t2"
    inner = f'''<div class="tt-room t2-room hero-stage__player" {PLAYER_ATTRS}>
    <div class="container t2-grid">
      <p class="t2-pre tt-in" style="--d:60ms"><span>Habla Deportes presenta</span></p>
      <div class="t2-wing tt-in" style="--d:300ms">{CHIP}<p class="t2-show">{SHOW}</p></div>
      <div class="t2-trailer">{frame(p, CONTROLS)}{BAR}</div>
      {bill(p, link_bottom=True)}
      {title(p)}
      <div class="t2-billing tt-in" style="--d:700ms">{credits(p, CR3)}</div>
      <p class="t2-act tt-in" style="--d:500ms">{button(p, light=False)}</p>
    </div>
  </div>'''
    return section(p, inner, "opción total-2: cartel (póster de estreno sobre papel: tríptico, título centrado y créditos al pie)")


CSS2 = '''
/* ===== 2 · Cartel: póster de estreno impreso sobre papel =====
   Retícula de 12 columnas. Escritorio (1280 y más): línea «presenta» a todo el ancho; tríptico con el
   rótulo y el botón (columnas 1 y 2), el tráiler (3 a 10) y la cartelera (11 y 12); título centrado en
   una línea y bloque de créditos al pie en columnas centradas. Ritmo: 24, 24, 32, 16, 24. */
.t2 { --room: var(--white); --ink: var(--gray-900); --ink-2: var(--gray-600); --line: var(--gray-200); --hl: var(--brand-600); }
.t2 .tt-room :where(a, button):focus-visible { outline-color: var(--color-focus); }
.t2 .tt-bar { background: var(--gray-200); }
.t2 :is(.tt-pst, .tt-frm) { background: var(--gray-100); }
.t2 .tt-card:focus-visible .tt-pst { outline-color: var(--color-focus); }
.t2-grid { display: flex; flex-direction: column; gap: var(--space-2); padding-block: var(--space-1) var(--space-4); }
.t2-trailer { order: 1; margin-inline: calc(-1 * var(--edge)); }
.t2-trailer .tt-bar { margin-top: 0; }
.t2-wing { order: 2; display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 16px; }
.t2-show { font-size: var(--fs-meta); color: var(--ink-2); }
.t2-bill { order: 3; display: grid; gap: 12px; margin-top: var(--space-1); }
.t2-bh { display: flex; }
.t2-allp { display: none; }
.t2-pre { display: none; }
.t2-title { order: 4; margin-top: var(--space-2); font-size: clamp(2.5rem, 1.6rem + 3.6vw, 3.25rem); }
.t2-billing { order: 5; }
.t2-act { order: 6; margin-top: var(--space-1); }
@media (max-width: 1023px) {
  .t2-bh::after { content: none; }
  .t2-bh { justify-content: space-between; }
}
@media (min-width: 600px) and (max-width: 1023px) { .t2-trailer { margin-inline: 0; } .t2-grid { padding-top: var(--space-3); } }

@media (min-width: 1024px) {
  .t2-grid { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); row-gap: 0; padding-block: var(--space-3) 0; }
  /* Línea «presenta» entre filetes, como la cabecera de un cartel */
  .t2-pre { grid-column: 1 / -1; grid-row: 1; display: flex; align-items: center; gap: var(--space-3); margin-bottom: var(--space-3);
    font-size: var(--fs-meta); color: var(--ink-2); white-space: nowrap; }
  .t2-pre::before, .t2-pre::after { content: ""; flex: 1; height: 1px; background: var(--line); }
  .t2-wing { grid-column: 1 / 3; grid-row: 2; flex-direction: column; flex-wrap: nowrap; align-items: flex-start; gap: var(--space-2); }
  .t2-show { font-family: var(--font-display); font-stretch: 75%; font-weight: var(--fw-medium); font-size: 1.75rem; line-height: 1; letter-spacing: -.01em; color: var(--ink); }
  .t2-act { grid-column: 1 / 3; grid-row: 2; align-self: end; margin: 0 0 3px; }
  .t2 .t2-btn { padding-inline: 16px; }
  .t2-trailer { grid-column: 3 / 11; grid-row: 2; margin: 0; }
  .t2-frame { border-radius: 2px 2px 0 0; }
  .t2-bill { grid-column: 11 / 13; grid-row: 2; display: flex; flex-direction: column; gap: var(--space-2); margin: 0; }
  .t2-bh { padding-bottom: 8px; border-bottom: 1px solid var(--line); }
  .t2-bh .tt-all { display: none; }
  .t2 .t2-rail { display: grid; gap: var(--space-2); }
  .t2-card { grid-template-columns: 48px minmax(0, 1fr); gap: 12px; }
  .t2-allp { display: block; margin-top: auto; }
  /* Título de película centrado bajo la imagen, en una línea desde 1280 */
  .t2-title { grid-column: 1 / -1; grid-row: 3; margin-top: var(--space-4); text-align: center; font-size: clamp(3rem, 4.5vw, 4.5rem); }
  /* Bloque de créditos al pie: columnas centradas con filete vertical */
  .t2-billing { grid-column: 1 / -1; grid-row: 4; margin-top: var(--space-3); }
  .t2 .t2-credits { justify-content: center; gap: 0; }
  .t2-credits > div { justify-items: center; padding-inline: var(--space-4); text-align: center; }
  .t2-credits > div + div { border-left: 1px solid var(--line); }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  /* Sin sitio para las alas: tráiler en 1 a 8 y columna derecha con rótulo, cartelera y botón */
  .t2-trailer { grid-column: 1 / 9; grid-row: 2 / 5; align-self: start; }
  .t2-wing { grid-column: 9 / 13; grid-row: 2; flex-direction: row; flex-wrap: wrap; align-items: baseline; gap: 4px 12px; }
  .t2-show { font-family: var(--font-text); font-stretch: 100%; font-size: var(--fs-meta); color: var(--ink-2); }
  .t2-bill { grid-column: 9 / 13; grid-row: 3; margin-top: var(--space-3); }
  .t2-act { grid-column: 9 / 13; grid-row: 4; align-self: end; }
  .t2-title { grid-row: 5; }
  .t2-billing { grid-row: 6; }
  .t2-allp { margin-top: 0; }
}
'''


# ============================================================================ 3 · Marquesina
def opt3():
    p = "t3"
    inner = f'''<div class="tt-room t3-room hero-stage__player" {PLAYER_ATTRS}>
    <div class="container t3-grid">
      <div class="t3-board">
        <p class="t3-board-top tt-in" style="--d:60ms">{CHIP}<span class="t3-show">{SHOW}</span></p>
        {title(p)}
      </div>
      <div class="t3-screen">{frame(p, CONTROLS)}{BAR}</div>
      {bill(p, link_bottom=True)}
      <div class="t3-foot tt-in" style="--d:640ms">{credits(p, CR3)}<p class="t3-act">{button(p)}</p></div>
    </div>
  </div>'''
    return section(p, inner, "opción total-3: marquesina (letrero con el título sobre la pantalla y cartelera de carteles verticales)")


BULBS = "radial-gradient(circle, rgba(159, 186, 211, .9) 0 1.5px, transparent 2px) 0 50% / 14px 6px repeat-x"
CSS3 = '''
/* ===== 3 · Marquesina: letrero, pantalla y cartelera =====
   Escritorio: letrero a 12 columnas; pantalla en 1 a 8 con créditos y botón debajo; cartelera de
   carteles 2:3 en 9 a 12, del alto de la pantalla. Espaciado: 24, 24, 16, 32. */
/* La sala cierra sobre el papel con la misma fila de bombillos de la cabecera */
.t3-room::after { content: ""; position: absolute; left: 0; right: 0; bottom: -3px; height: 6px; background: BULBS; opacity: .75; pointer-events: none; }
.t3-grid { display: flex; flex-direction: column; gap: var(--space-2); padding-block: var(--space-1) var(--space-4); }
.t3-screen { order: 1; margin-inline: calc(-1 * var(--edge)); }
.t3-board { display: contents; }
.t3-board-top { order: 2; display: flex; flex-wrap: wrap; align-items: center; gap: 4px 16px; font-size: var(--fs-meta); line-height: 1.3; }
.t3-show { color: var(--ink-2); }
.t3-bill { order: 3; display: grid; gap: 12px; margin-top: var(--space-1); }
.t3-allp { display: none; }
.t3-title { order: 4; margin-top: var(--space-2); font-size: clamp(2.5rem, 1.6rem + 3.6vw, 3.25rem); }
.t3-foot { order: 5; display: grid; gap: var(--space-3); }
@media (min-width: 600px) and (max-width: 1023px) { .t3-screen { margin-inline: 0; } .t3-grid { padding-top: var(--space-3); } }

@media (min-width: 1024px) {
  .t3-grid { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); row-gap: var(--space-3); padding-block: var(--space-3) var(--space-5); }
  /* Letrero: doble marco fino, ranuras horizontales y filas de bombillos arriba y abajo */
  .t3-board { grid-column: 1 / -1; position: relative; display: grid; justify-items: center; gap: var(--space-1); padding: 28px var(--space-4) 30px;
    border: 1px solid rgba(255, 255, 255, .22); outline: 1px solid rgba(255, 255, 255, .1); outline-offset: -7px;
    background: repeating-linear-gradient(to bottom, transparent 0 23px, rgba(255, 255, 255, .045) 23px 24px); }
  .t3-board::before, .t3-board::after { content: ""; position: absolute; left: 16px; right: 16px; height: 6px; background: BULBS; opacity: .9; pointer-events: none; }
  .t3-board::before { top: -3px; }
  .t3-board::after { bottom: -3px; }
  .t3-board-top { justify-content: center; }
  .t3-title { margin: 0; text-align: center; font-size: clamp(3rem, 4.4vw, 4.25rem); }
  .t3-screen { grid-column: 1 / 9; grid-row: 2; margin: 0; }
  .t3-frame { border-radius: 2px 2px 0 0; }
  .t3-bill { grid-column: 9 / 13; grid-row: 2 / 4; display: flex; flex-direction: column; gap: var(--space-2); margin: 0; }
  .t3-bh { padding-bottom: 8px; border-bottom: 1px solid var(--line); }
  .t3-bh .tt-all { display: none; }
  .t3-allp { display: block; margin-top: auto; }
  .t3 .t3-rail { display: grid; gap: var(--space-2); }
  .t3-card { grid-template-columns: clamp(64px, 6.2vw, 88px) minmax(0, 1fr); align-items: start; gap: 16px; }
  .t3-pt { font-family: var(--font-display); font-stretch: 75%; font-size: 1.25rem; line-height: 1.05; letter-spacing: -.005em; }
  .t3-cap { gap: 8px; padding-top: 2px; }
  .t3-foot { grid-column: 1 / 9; grid-row: 3; display: flex; align-items: center; justify-content: space-between; gap: var(--space-3); margin-top: calc(-1 * var(--space-1)); }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .t3-pt { font-size: 1.0625rem; }
  .t3 .t3-credits > div:nth-child(2) { display: none; }
}
@media (min-width: 1024px) and (prefers-reduced-motion: no-preference) {
  /* Los bombillos se encienden una vez al cargar, de izquierda a derecha */
  .t3-board::before, .t3-board::after { animation: t3-light 1.4s cubic-bezier(.3, .7, .2, 1) both .2s; transform-origin: 0 50%; }
  @keyframes t3-light { from { opacity: 0; transform: scaleX(.2); } }
}
'''.replace("BULBS", BULBS)


# ============================================================================ 4 · Montaje
def ruler():
    marks = "".join(f'<span style="left:{m * 60 / DUR_S * 100:.2f}%">{m // 60}:{m % 60:02d}</span>' for m in (0, 30, 60, 90))
    return f'<div class="t4-ruler" aria-hidden="true">{marks}</div>'


def opt4():
    p = "t4"
    guides = '<span class="t4-guides" aria-hidden="true"><span></span><span></span><span></span><span></span></span>'
    inner = f'''<div class="tt-room t4-room hero-stage__player" {PLAYER_ATTRS}>
    <div class="container t4-grid">
      <div class="t4-viewer">{frame(p, guides + CONTROLS)}</div>
      <div class="t4-panel">
        <p class="t4-kick tt-in" style="--d:60ms">{CHIP}<span class="t4-show">{SHOW}</span></p>
        {title(p)}
        <div class="t4-insp tt-in" style="--d:620ms">{credits(p, CR3)}</div>
        <p class="t4-act tt-in" style="--d:720ms">{button(p)}</p>
      </div>
      <div class="t4-tl">
        {ruler()}
        <div class="t4-track" aria-hidden="true"><span class="t4-tlab">Programa</span><span class="t4-clip"><span class="t4-clipname">{SHOW}</span>{BAR}</span></div>
        <nav class="tt-bill t4-bill" aria-labelledby="t4-ant-t">
          <div class="tt-bh t4-bh"><h3 class="tt-bt t4-tlab" id="t4-ant-t">Videos anteriores</h3></div>
          <ol class="tt-rail t4-rail" role="list">{cards(p, "clip")}<li class="t4-li t4-li--all">{all_link(p)}</li></ol>
        </nav>
        <span class="t4-headwrap" aria-hidden="true"><span class="tt-head"></span><span class="t4-line"></span></span>
      </div>
    </div>
  </div>'''
    return section(p, inner, "opción total-4: montaje (visor con guías, panel de secuencia y línea de tiempo con rollo de película)")


SPROCKET = "repeating-linear-gradient(to right, transparent 0 4px, rgba(255, 255, 255, .55) 4px 9px, transparent 9px 14px)"
CSS4 = '''
/* ===== 4 · Montaje: visor, panel de secuencia y línea de tiempo =====
   Escritorio: visor 16:9 en columnas 1 a 8; panel en 9 a 12 (rótulo, título, ficha como inspector y
   botón, apoyados en la base del visor); línea de tiempo a 12 columnas: regla con marcas reales del
   programa (0:00, 0:30, 1:00, 1:30 sobre 1:51:20), pista del programa y rollo con los anteriores.
   El cabezal avanza con el video (transform) y se detiene con la pausa. Espaciado: 24, 24, 8, 16. */
.t4-grid { display: flex; flex-direction: column; gap: var(--space-2); padding-block: var(--space-1) var(--space-4); }
.t4-viewer { order: 1; margin-inline: calc(-1 * var(--edge)); }
.t4-panel, .t4-tl { display: contents; }
.t4-guides { position: absolute; inset: 14px; z-index: 1; pointer-events: none; }
.t4-guides span { position: absolute; width: 18px; height: 18px; border: 0 solid rgba(255, 255, 255, .7); }
.t4-guides span:nth-child(1) { top: 0; left: 0; border-width: 1px 0 0 1px; }
.t4-guides span:nth-child(2) { top: 0; right: 0; border-width: 1px 1px 0 0; }
.t4-guides span:nth-child(3) { bottom: 0; left: 0; border-width: 0 0 1px 1px; }
.t4-guides span:nth-child(4) { bottom: 0; right: 0; border-width: 0 1px 1px 0; }
.t4-ruler, .t4-headwrap { display: none; }
.t4-track { order: 2; display: flex; align-items: center; gap: 12px; margin-top: calc(-1 * var(--space-1)); }
.t4-tlab { flex: none; font-size: var(--fs-label); font-weight: var(--fw-medium); line-height: 1.3; color: var(--ink-2); }
.t4-clip { position: relative; flex: 1; display: flex; align-items: center; min-height: 28px; padding: 0 10px; overflow: hidden; border-radius: 2px; background: var(--brand-700);
  font-size: var(--fs-label); font-weight: var(--fw-medium); white-space: nowrap; }
.t4-clipname { position: relative; z-index: 1; overflow: hidden; text-overflow: ellipsis; }
.t4-clip .tt-bar { position: absolute; left: 0; right: 0; bottom: 0; }
.t4-kick { order: 3; display: flex; flex-wrap: wrap; align-items: center; gap: 4px 16px; font-size: var(--fs-meta); line-height: 1.3; }
.t4-show { color: var(--ink-2); }
.t4-bill { order: 4; display: grid; gap: 12px; margin-top: var(--space-1); }
.t4-title { order: 5; margin-top: var(--space-2); font-size: clamp(2.5rem, 1.6rem + 3.6vw, 3.25rem); }
.t4-insp { order: 6; }
.t4-act { order: 7; margin-top: var(--space-1); }
/* Rollo de película: fotograma 16:9 con perforaciones arriba y abajo */
.t4-pst { padding-block: 10px; border-radius: 2px; background: #0A1724; }
.t4-pst::before, .t4-pst::after { content: ""; position: absolute; left: 0; right: 0; height: 4px; background: SPROCKET; opacity: .5; z-index: 1; }
.t4-pst::before { top: 3px; }
.t4-pst::after { bottom: 3px; }
.t4-pst img { border-radius: 1px; }
.t4-li--all { display: flex; align-items: center; }
@media (max-width: 1023px) {
  /* En móvil el rótulo ya nombra el programa: la pista de la línea de tiempo no se repite */
  .t4-track { display: none; }
  .t4-rail > li { flex-basis: 200px; }
  .t4-rail > .t4-li--all { flex-basis: auto; padding-right: var(--edge); }
}
@media (min-width: 600px) and (max-width: 1023px) { .t4-viewer { margin-inline: 0; } .t4-grid { padding-top: var(--space-3); } .t4-rail > li { flex-basis: 232px; } }

@media (min-width: 1024px) {
  .t4-grid { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); row-gap: var(--space-3); padding-block: var(--space-3) var(--space-4); }
  .t4-viewer { grid-column: 1 / 9; grid-row: 1; margin: 0; }
  .t4-frame { outline: 1px solid var(--line); outline-offset: -1px; }
  .t4-panel { grid-column: 9 / 13; grid-row: 1; display: flex; flex-direction: column; align-items: flex-start; padding-left: var(--space-3); border-left: 1px solid var(--line); }
  .t4-kick { margin-bottom: auto; }
  .t4-title { margin-top: var(--space-3); font-size: clamp(2.75rem, 1rem + 2.6vw, 3.5rem); }
  .t4-insp { width: 100%; margin-top: var(--space-3); }
  .t4 .t4-credits { display: grid; gap: 0; border-top: 1px solid var(--line); }
  .t4 .t4-credits > div { grid-template-columns: 6em minmax(0, 1fr); gap: var(--space-2); padding-block: 8px; border-bottom: 1px solid var(--line); }
  .t4 .t4-credits dt { font-size: var(--fs-meta); }
  .t4-act { margin-top: var(--space-3); }
  /* Línea de tiempo: etiquetas de pista en 1 columna (112 px) y contenido en el resto */
  .t4-tl { grid-column: 1 / -1; grid-row: 2; position: relative; display: grid; grid-template-columns: 112px minmax(0, 1fr); row-gap: var(--space-1);
    padding-top: var(--space-1); border-top: 1px solid var(--line); }
  .t4-ruler { grid-column: 2; display: block; position: relative; height: 22px;
    background: repeating-linear-gradient(to right, rgba(255, 255, 255, .28) 0 1px, transparent 1px calc(100% / 22.266)) 0 100% / 100% 6px no-repeat; }
  .t4-ruler span { position: absolute; top: 0; padding-left: 5px; border-left: 1px solid rgba(255, 255, 255, .45); font-size: var(--fs-label); line-height: 1.2; color: var(--ink-2); font-variant-numeric: tabular-nums; }
  .t4-track, .t4-bill { display: contents; }
  .t4-tlab { grid-column: 1; align-self: center; }
  .t4-clip { grid-column: 2; margin: 0; min-height: 32px; }
  .t4-bh { display: contents; }
  .t4-bh .t4-tlab { align-self: start; padding-top: 14px; }
  .t4 .t4-rail { grid-column: 2; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)) auto; gap: 2px; padding: 0; }
  .t4-card { grid-template-columns: clamp(104px, 9.5vw, 136px) minmax(0, 1fr); align-items: center; gap: 14px; height: 100%; padding: 0 16px 0 0; background: rgba(255, 255, 255, .04); }
  .t4-card:hover { background: rgba(255, 255, 255, .08); }
  .t4-pt { -webkit-line-clamp: 2; }
  .t4-li--all { padding-inline: var(--space-3) 0; }
  /* Cabezal: línea que recorre regla y pista con el video */
  .t4-headwrap { display: block; position: absolute; top: var(--space-1); left: 112px; right: 0; height: 66px; pointer-events: none; }
  .t4-headwrap .tt-head { position: absolute; inset: 0; transform-origin: 0 50%; transform: scaleX(0); border-right: 0;
    background: linear-gradient(to right, rgba(159, 186, 211, .1), rgba(159, 186, 211, .18)); }
  .t4-headwrap { overflow: hidden; }
  .t4-line { position: absolute; inset: 0; border-left: 2px solid var(--brand-300); }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .t4-tl { grid-template-columns: 96px minmax(0, 1fr); }
  .t4-headwrap { left: 96px; }
  .t4-card { grid-template-columns: 96px minmax(0, 1fr); gap: 10px; }
  .t4-pt { font-size: var(--fs-label); }
}
html[data-aire="si"] .t4-headwrap .tt-head { transform: none; }
html[data-aire="si"] .t4-line { transform: translateX(calc(100% - 2px)); }
@media (prefers-reduced-motion: no-preference) {
  .t4.is-playing .t4-line { animation: t4-move 6680s linear forwards; }
  .t4:has([data-hero-pause][aria-pressed="true"]) .t4-line { animation-play-state: paused; }
  @keyframes t4-move { to { transform: translateX(calc(100% - 2px)); } }
}
'''.replace("SPROCKET", SPROCKET)


# ============================================================================ Cabeceras
def X(p, css):
    """Prefijo con peso de id: :is(.hN, #hN-x) gana a las reglas de clase de components.css."""
    return css.replace("§", f":is(.{p}, #{p}-x)")


HDR_DARK = '''
/* ---- Cabecera de sala: base común sobre azul muy oscuro (brand-900) ---- */
§ .masthead { background: var(--brand-900); }
§ .masthead::after { content: none; }
§ :is(.search-trigger, .menu-toggle, .header-search__back, .primary-nav__link, .masthead__logo):focus-visible { outline: 2px solid var(--white); outline-offset: 2px; }
§ .live-dot { width: 7px; height: 7px; border-radius: 0; background: var(--brand-300); box-shadow: none; }
@media (prefers-reduced-motion: no-preference) {
  § .live-dot { animation: th-beat 1.6s ease-in-out infinite; }
  @keyframes th-beat { 50% { opacity: .3; } }
}
@media (min-width: 1024px) {
  § .primary-nav__link { color: rgba(255, 255, 255, .86); }
  § .primary-nav__link:hover, § .primary-nav__item.is-open > .primary-nav__link { color: var(--white); }
}
'''

HDR = {}
# 1 · Reproductor: barra mínima, transparente dentro de la banda superior; sólida al bajar
HDR[1] = ("Reproductor", HDR_DARK + '''
/* Canto rasgado de la casa (el de la Home) en el borde inferior de la cabecera, del color de la sala */
§ .masthead::after { content: ""; background: var(--brand-900); }
@media (min-width: 1024px) {
  § { --bar-h: 64px; --logo-h-lg: 28px; }
  § ~ .site-main { padding-top: 0; }
  § .masthead { background: transparent; transition: background-color var(--dur-base) var(--ease-out); }
  §.is-compact .masthead, § .masthead:has(.is-open), § .masthead.is-searching { background: var(--brand-900); }
  §.is-compact .masthead { border-bottom: 1px solid rgba(255, 255, 255, .1); }
  § .primary-nav { margin-inline: auto; }
  § .masthead__logo, § .masthead__tools { min-width: 220px; }
  § .masthead__tools { justify-content: flex-end; }
  § .primary-nav__link { padding-inline: 12px; font-size: var(--fs-meta); }
  § .primary-nav__link::before { content: none; }
  /* Activo: barra de avance de 2 px bajo la palabra (el mismo trazo del reproductor) */
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--white); }
  § .primary-nav__link .nav-label { position: relative; }
  § .primary-nav__link .nav-label::before { content: ""; position: absolute; left: 0; right: 0; bottom: -10px; height: 2px; background: var(--brand-300); transform: scaleX(0); transform-origin: 0 50%;
    transition: transform var(--dur-base) var(--ease-out); }
  § .primary-nav__link:hover .nav-label::before, § .primary-nav__item.is-open > .primary-nav__link .nav-label::before { transform: scaleX(.35); }
  § .primary-nav__link[aria-current] .nav-label::before { transform: none; }
  § .header-search { width: 180px; }
}
@media (min-width: 1024px) and (max-width: 1279px) { § .masthead__logo, § .masthead__tools { min-width: 0; } § .header-search { width: 150px; } § .primary-nav__link { padding-inline: 9px; } }
''')

# 2 · Créditos superiores: papel blanco, logo a color, secciones al centro separadas por filetes
HDR[2] = ("Créditos superiores", '''
§ .masthead { isolation: isolate; background: var(--white); color: var(--gray-900); border-bottom: 1px solid var(--gray-200); }
§ .masthead::after { content: none; }
§ .search-trigger, § .menu-toggle, § .header-search__back { color: var(--gray-900); }
§ :is(.search-trigger, .menu-toggle, .header-search__back, .primary-nav__link, .masthead__logo):focus-visible { outline: 2px solid var(--color-focus); outline-offset: 2px; }
§ .menu-toggle:active { background: var(--gray-100); }
§ .header-search__field { border-bottom-color: var(--gray-400); color: var(--gray-900); }
§ .header-search__field:focus-within { border-bottom-color: var(--brand-600); }
§ .header-search__input { color: var(--gray-900); }
§ .header-search__input::placeholder { color: var(--gray-600); }
§ .header-search__hint { border-color: var(--gray-400); border-radius: 2px; color: var(--gray-600); }
§ .live-dot { width: 7px; height: 7px; border-radius: 0; background: var(--brand-600); box-shadow: none; }
@media (prefers-reduced-motion: no-preference) {
  § .live-dot { animation: th-beat 1.6s ease-in-out infinite; }
  @keyframes th-beat { 50% { opacity: .3; } }
}
@media (hover: hover) and (pointer: fine) {
  § .search-trigger:hover, § .header-search__back:hover, § .menu-toggle:hover { background: var(--gray-100); color: var(--gray-900); }
}
@media (max-width: 1023.98px) {
  § .masthead.is-searching .header-search__field { padding-inline: 12px; border: 1px solid var(--gray-400); border-radius: 2px; background: var(--white); }
}
@media (min-width: 1024px) {
  § .primary-nav { margin-inline: auto; }
  § .masthead__logo, § .masthead__tools { min-width: 210px; }
  § .masthead__tools { justify-content: flex-end; }
  § .primary-nav__link, § .primary-nav__link:hover, § .primary-nav__item.is-open > .primary-nav__link,
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { background: transparent; color: var(--gray-900); }
  § .primary-nav__link::before { content: none; }
  § .primary-nav__link { padding-inline: 16px; }
  /* Filetes verticales entre secciones, como la línea de nombres de un cartel */
  § .primary-nav__item + .primary-nav__item > .primary-nav__link::after { content: ""; position: absolute; left: 0; top: 50%; width: 1px; height: 16px; translate: 0 -50%; background: var(--gray-200); }
  § .primary-nav__link .nav-label { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 8px; text-decoration-color: transparent; transition: text-decoration-color var(--dur-fast) var(--ease-out); }
  § .primary-nav__link:hover .nav-label, § .primary-nav__item.is-open > .primary-nav__link .nav-label { text-decoration-color: var(--gray-400); }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover { color: var(--brand-600); }
  § .primary-nav__link[aria-current] .nav-label { text-decoration-color: var(--brand-600); }
}
@media (min-width: 1024px) and (max-width: 1279px) { § .masthead__logo, § .masthead__tools { min-width: 0; } § .primary-nav__link { padding-inline: 10px; } § .header-search { width: 150px; } }
''')

# 3 · Marquesina: sólida, activo con la tira blanca de la casa y canto de bombillos
HDR[3] = ("Marquesina", HDR_DARK + '''
§ .masthead::after { content: ""; position: absolute; left: 0; right: 0; top: calc(100% - 3px); height: 6px; clip-path: none; background: BULBS; opacity: .75; pointer-events: none; }
@media (prefers-reduced-motion: no-preference) {
  § .masthead::after { animation: th-light 1.4s cubic-bezier(.3, .7, .2, 1) both .1s; transform-origin: 0 50%; }
  @keyframes th-light { from { opacity: 0; transform: scaleX(.2); } }
}
@media (min-width: 1024px) {
  § .primary-nav { margin-inline: auto; }
  § .masthead__logo, § .masthead__tools { min-width: 210px; }
  § .masthead__tools { justify-content: flex-end; }
  § .primary-nav__link[aria-current], § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--brand-900); }
}
@media (min-width: 1024px) and (hover: hover) and (pointer: fine) { § .primary-nav__link[aria-current]:hover { color: var(--brand-900); } }
@media (min-width: 1024px) and (max-width: 1279px) { § .masthead__logo, § .masthead__tools { min-width: 0; } § .primary-nav__link { padding-inline: 10px; } § .header-search { width: 150px; } }
'''.replace("BULBS", BULBS))

# 4 · Editor: barra baja de herramienta, pestañas con filete inferior y buscador en caja con «/»
HDR[4] = ("Editor", HDR_DARK + '''
§ .masthead { border-bottom: 1px solid rgba(255, 255, 255, .14); }
@media (min-width: 1024px) {
  § { --bar-h: 56px; --logo-h-lg: 26px; }
  §.is-compact { --bar-h: 48px; --logo-h-lg: 22px; }
  § ~ .site-main { padding-top: 56px; }
  § .primary-nav { margin-left: var(--space-4); margin-right: auto; }
  § .primary-nav__link { padding-inline: 14px; font-size: var(--fs-meta); }
  § .primary-nav__link::before { content: none; }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--white); }
  /* Pestaña activa: filete azul claro de 2 px pegado al canto inferior de la barra */
  § .primary-nav__link::after { content: ""; position: absolute; left: 14px; right: 14px; bottom: 0; height: 2px; background: var(--brand-300); opacity: 0; transition: opacity var(--dur-fast) var(--ease-out); }
  § .primary-nav__link:hover::after, § .primary-nav__item.is-open > .primary-nav__link::after { opacity: .45; }
  § .primary-nav__link[aria-current]::after { opacity: 1; }
  § .header-search { width: 240px; }
  § .header-search__field { height: 36px; padding: 0 6px 0 10px; border: 1px solid rgba(255, 255, 255, .3); border-radius: var(--radius-ctrl); background: rgba(255, 255, 255, .05); }
  § .header-search__field:focus-within { border-color: var(--white); }
  § .header-search__hint { border-radius: 2px; }
}
@media (min-width: 1024px) and (max-width: 1279px) { § .primary-nav { margin-left: var(--space-2); } § .primary-nav__link { padding-inline: 10px; } § .primary-nav__link::after { left: 10px; right: 10px; } § .header-search { width: 160px; } }
''')

COLOR_LOGO = 'src="../../assets/img/LogoHablaDeportes.webp" alt="Habla Deportes, ir a la portada" width="1600" height="545"'


def header_markup(n):
    p = f"h{n}"
    h = HEADER.replace('<header class="site-header" data-header>', f'<header class="site-header {p}" data-header>', 1)
    if n == 2:
        h, k = re.subn(r'src="assets/img/logo-habla-blanco\.webp" alt="Habla Deportes, ir a la portada" width="800" height="272"', COLOR_LOGO, h, count=1)
        assert k == 1
    return h


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


# ---------------------------------------------------------------- comprobaciones de las reglas
def check(name, page, body, css):
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en {name}"
    assert not re.search(r"[—–]", body + css), f"raya en el código de {name}"
    own = body.replace(TIRA, "")
    for bad in ("uppercase", "small-caps", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "font-weight: bold",
                "fw-bold", "fw-black", "fw-semibold", "box-shadow: 0", "box-shadow: v", "En vivo", "<em", "<i>", "<b>", "<strong", "--junior-", "color-live",
                "grayscale", "sepia", "mix-blend", "filter: ", "#000", "infinite alternate", "subtitle", "bajada"):
        assert bad not in own + css, f"«{bad}» en {name}"
    for hook in ("data-hero-player", "data-hero-frame", "data-hero-poster", "data-hero-chip", "data-hero-controls", "data-hero-sound",
                 "data-hero-pause", 'data-video="sbECwF3dEaI"', 'id="hero-title"', f"Video: {TITLE}", "Ver el programa",
                 "Todos los programas", 'hs-w hs-key', HOST, SCHED):
        assert hook in own, f"falta {hook} en {name}"
    assert own.count("data-hero-player") == 1
    ps = own.index("data-hero-player")
    for inside in ("data-hero-chip", "data-hero-frame", "data-hero-controls"):
        assert own.index(inside) > ps, f"{inside} fuera del reproductor en {name}"
    shown = re.sub(r'alt="[^"]*"', "", own)
    assert shown.count(HOST) == 1, f"el conductor se repite en {name}"
    assert own.count(DUR) == 1, f"la duración se repite en {name}"
    assert TIRA in body and body.index("data-hero-player") < body.index(TIRA)
    for a in ANT:
        assert a["t"] in own and a["img"] in own and a["dur"] in own
    assert page.index('data-module="M1"') < page.index('data-module="M2"')
    main = page[page.index('<h1 class="visually-hidden">'):]
    seen = {}
    for src in re.findall(r'<img[^>]+src="([^"]+)"', main):
        nm = src.rsplit("/", 1)[-1]
        if nm.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[nm] = seen.get(nm, 0) + 1
    thumbs = {a["img"] for a in ANT}
    for nm, c in seen.items():
        assert c == 1 or nm in thumbs, f"la foto {nm} sale {c} veces en {name}"
    assert seen.get("js-2.webp") == 1
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        assert f'id="i-{nm}"' in page, f"icono {nm} sin símbolo en {name}"
    assert "data-menu" in page and 'class="menu-sheet' in page, f"falta la hoja del menú en {name}"
    # Movimiento: solo transform/opacity (y los colores de hover); sin animaciones infinitas fuera del «al aire»
    for kf in re.findall(r"@keyframes [\w-]+ \{(.*?)\}\s*\}", css, flags=re.S):
        for prop in re.findall(r"([a-z-]+)\s*:", kf):
            assert prop in ("opacity", "transform"), f"animación de «{prop}» en {name}"
    if name == "total-1":
        # Sin apertura ni antetítulo; canto rasgado con los puntos de la cabecera de la Home
        for bad in ("t1-open", "presenta", "t1-pre", "t1-show", SHOW, "t1-curtain", "t1-say"):
            assert bad not in own + css, f"«{bad}» en {name}"
        assert "tt-in" not in own, f"entrada escalonada en {name}"
        assert css.count(RAGGED) == 1 and ':is(.h1, #h1-x) .masthead::after { content: ""; background: var(--brand-900); }' in css
    for inf in re.findall(r"animation:[^;]*infinite", css):
        assert "beat" in inf, f"animación infinita en {name}: {inf}"


OPTS = {
    1: ("Apertura", opt1, CSS1),
    2: ("Cartel", opt2, CSS2),
    3: ("Marquesina", opt3, CSS3),
    4: ("Montaje", opt4, CSS4),
}

ARGS = sys.argv[1:]
ONLY = {int(a) for a in ARGS if a.isdigit()} or set(OPTS)
for n, (nm, fn, hcss) in OPTS.items():
    if n not in ONLY:
        continue
    p = f"h{n}"
    css = COMMON + hcss + X(p, HDR[n][1])
    body = fn()
    page = SRC[:m1] + body + SRC[end:]
    page = page.replace(HEADER, header_markup(n), 1)
    check(f"total-{n}", page, body, css)
    page = fix_paths(page)
    ttl = f"Portada cinematográfica total, opción {n}: {nm.lower()} (cabecera {HDR[n][0].lower()})"
    page = re.sub(r"<title>.*?</title>", f"<title>{ttl} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace('<meta name="theme-color" content="#294D6E">', f'<meta name="theme-color" content="{"#FFFFFF" if n == 2 else "#0F2133"}">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / f"total-{n}.html").write_text(page, encoding="utf-8")
    print("ok", f"total-{n}.html")
