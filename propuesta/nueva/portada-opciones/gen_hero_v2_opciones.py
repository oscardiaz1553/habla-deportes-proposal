#!/usr/bin/env python3
"""Hero de la Home (M1), ronda 3: html/nueva/opciones/hero-v2-1..4.html.

Encargo: el usuario rechazó el hero actual y las cuatro opciones hero-1..4 (todas del lenguaje de tiras
azules, papeles pegados y cintas). Pide otros estilos, muy contemporáneos, a partir de una investigación
de portadas de medios deportivos y de streaming (propuesta/hero-investigacion.md).

Función que se conserva:
  (1) el último programa del show de las mañanas con su video reproducible (main.js §8: autoplay
      silenciado, «Activar sonido», pausa; mismos data-hero-*),
  (2) el titular del día, su bajada y el botón «Ver el programa»,
  (3) acceso a «Videos anteriores» (las tres miniaturas de la Home, con duración),
  (4) la tira de partidos justo debajo (el mismo marcado de la Home, sin tocar).

Cuatro lenguajes:
  1 · Estreno a sangre: el video ocupa todo el ancho (recorte «cover» con unidades de contenedor), el
      titular y la cola de anteriores se superponen sobre un degradado inferior; parallax ligado al scroll.
  2 · Bento: retícula modular de piezas con canto redondeado; el titular vive en una pieza azul de marca.
  3 · Estante: columna de titular a la izquierda y, a su derecha, un estante horizontal que sangra hasta
      el borde de la pantalla (video grande + anteriores en tarjetas altas), con scroll-snap y flechas.
  4 · Bloque azul: un bloque de marca a sangre continúa la cabecera, con cinta de datos en movimiento
      (pausable) y titular enorme en blanco; el video cuelga del bloque hacia el papel blanco.

Reglas del sitio: Archivo e Inter solo en 400/500, sin mayúsculas sostenidas ni cursivas, azul de marca
sobre blanco (bloque brand-600 permitido), sin rojo de directo ni pastillas de estado, fotos a color
natural, AA, movimiento solo con prefers-reduced-motion: no-preference. Sin tiras irregulares, etiquetas
inclinadas, papeles pegados ni cintas.
Fotos: póster js-2 (js-1 sigue en M4). Miniaturas de anteriores: las de la Home (repite=True).

Toma html/nueva/index.html, sustituye solo M1 (incluida la tira, copiada tal cual) y añade el CSS y el JS
propios de la opción. No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_hero_v2_opciones.py"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"

# ---------------------------------------------------------------- piezas tomadas de la Home
m1 = SRC.index("<!-- M1 · Hero")
sec = SRC.index('<section class="cb hero-stage"', m1)
t0 = SRC.index('<section class="tira"', sec)
t1 = SRC.index("</section>", t0) + len("</section>")
end = SRC.index("</section>", t1) + len("</section>")
TIRA = SRC[t0:t1]
assert "<section" not in TIRA[1:], "la tira trae secciones anidadas"

TITLE = "El refuerzo de Junior que nadie esperaba"
DEK = "La mesa analiza la llegada que casi nadie veía venir y lo que le puede aportar al equipo en lo que resta del año."
ANT = [
    dict(img="seleccion-gol.webp", w=520, h=358, f="40% 40%", dur="18 min",
         t="Lista de la Selección: cinco novedades y una ausencia"),
    dict(img="junior-bicampeon.webp", w=1080, h=1080, f="50% 45%", dur="22 min",
         t="Mercado de Junior: quién llega, quién se va y qué es humo"),
    dict(img="nacional-celebracion.webp", w=520, h=358, f="40% 40%", dur="31 min",
         t="Análisis táctico de Nacional: cómo se le juega"),
]
# Datos del programa que ya publica la Home en M4 (no se inventan): conductor y horario.
SHOW = "El show de las mañanas"
HOST = "Con Juan Salvador Bárcena"
SCHED = "De lunes a viernes, 10:00 a. m."


def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


POSTER = ('<a class="hero-stage__poster" href="video.html" data-hero-poster>'
          '<img class="media__img" src="assets/img/js-2.webp" alt="Juan Salvador Bárcena, de camiseta negra y gafas, pensativo con la mano en la barbilla, sentado ante el micrófono de Habla Deportes" width="1719" height="915" style="--focus: 60% 35%" fetchpriority="high" decoding="async">'
          f'<span class="play play--lg">{ico("play-fill")}</span><span class="visually-hidden">Ver el video</span></a>')

CONTROLS = ('<div class="hero-stage__controls" data-hero-controls hidden>'
            '<button class="hero-stage__sound" type="button" data-hero-sound aria-pressed="false">'
            f'<span class="hero-stage__ico hero-stage__ico--off">{ico("speaker-x-fill")}</span>'
            f'<span class="hero-stage__ico hero-stage__ico--on">{ico("speaker-high-fill")}</span>'
            '<span data-hero-sound-label>Activar sonido</span></button>'
            '<button class="icon-btn icon-btn--on-dark hero-stage__pause" type="button" data-hero-pause aria-pressed="false">'
            f'{ico("pause-fill", "icon icon-pause")}{ico("play-fill", "icon icon-play")}'
            '<span class="visually-hidden" data-hero-pause-label>Pausar el video</span></button></div>')

PLAYER_ATTRS = 'data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA"'


def frame(p):
    return f'<div class="hero-stage__frame media {p}-frame" data-hero-frame>{POSTER}{CONTROLS}</div>'


def chip(p, text="Último programa"):
    """Rótulo del video: texto plano, sin pastilla. main.js lo cambia a «En vivo» cuando el programa está al aire."""
    return f'<span class="{p}-chip hero-stage__chip" data-hero-chip>{text}</span>'


def title(p, tag="h2"):
    """Titular partido en palabras para la entrada cinética. El lector de pantalla oye la frase entera."""
    words = TITLE.split(" ")
    spans = " ".join(
        f'<span class="{p}-w{" " + p + "-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>'
        for i, w in enumerate(words))
    return (f'<{tag} class="{p}-title" id="hero-title"><a href="video.html">'
            f'<span class="visually-hidden">Video: {TITLE}</span><span aria-hidden="true">{spans}</span></a></{tag}>')


def button(p, light=False):
    cls = f"btn {p}-btn" + (f" {p}-btn--light" if light else " btn--primary")
    return f'<a class="{cls}" href="video.html">{ico("play-fill")}Ver el programa</a>'


def thumb(p, a, cls="thumb"):
    return (f'<span class="{p}-{cls}"><img src="assets/img/{a["img"]}" alt="" width="{a["w"]}" height="{a["h"]}" '
            f'style="--focus: {a["f"]}" loading="lazy" decoding="async"></span>')


def dur(p, a):
    return f'<span class="{p}-dur"><span class="visually-hidden">Duración: </span>{a["dur"]}</span>'


def more(p, text="Todos los programas"):
    return f'<a class="link-action {p}-more" href="videos.html">{text}{ico("caret-right", "icon icon--sm")}</a>'


def tira(p):
    return f'<div class="container {p}-tira">\n    {TIRA}\n  </div>'


def wrap(p, inner, comment):
    return (f'<!-- M1 · Hero, {comment}.\n     Video: main.js §8 (autoplay silenciado, sonido a un clic; rótulo propio cuando está al aire).\n'
            f'     Tira de partidos: la misma de la Home (Datafactory). -->\n'
            f'<section class="hero-stage {p}" data-module="M1" aria-labelledby="hero-title">\n'
            f'  {inner}\n  {tira(p)}\n</section>')


def common_css(p):
    return f'''
/* ---- {p}: base del hero (Archivo/Inter 400/500, sin mayúsculas sostenidas ni cursivas) ---- */
.{p} {{ position: relative; isolation: isolate; background: var(--white); color: var(--gray-900); }}
.{p} :where(h2, h3, p, ol, ul, figure) {{ margin: 0; }}
.{p} :where(ol, ul) {{ padding: 0; list-style: none; }}
/* Cada pieza de lista es contenedor de sus textos ocultos: así no se escapan de las filas deslizables */
.{p} :where(li) {{ position: relative; }}
.{p} a {{ color: inherit; text-decoration: none; }}
.{p} :where(a, button):focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
/* Titular: Archivo 500 condensado por el eje de anchura (75 %); el impacto es tamaño, no peso */
.{p}-title {{ font-family: var(--font-display); font-weight: var(--fw-medium); font-style: normal; font-stretch: 75%; line-height: .92;
  letter-spacing: -.025em; text-wrap: balance; }}
.{p}-title a {{ display: block; }}
.{p}-w {{ display: inline-block; overflow: clip; overflow-clip-margin: .04em; padding-bottom: .1em; margin-bottom: -.1em; vertical-align: top; }}
.{p}-w > span {{ display: inline-block; }}
.{p}-dek {{ font-size: var(--fs-standfirst); line-height: 1.5; text-wrap: pretty; }}
.{p}-btn {{ border-radius: var(--radius-ctrl); font-weight: var(--fw-medium); }}
.{p} .btn--primary {{ color: var(--white); }}
.{p} .btn--primary:hover {{ background: var(--brand-700); }}
.{p} .{p}-btn--light {{ background: var(--white); color: var(--brand-600); }}
.{p} .{p}-btn--light:hover {{ background: var(--brand-50); }}
.{p} .link-action {{ font-weight: var(--fw-medium); color: var(--brand-600); }}
/* Rótulo del video: texto plano (nada de pastillas ni rojo «al aire») */
.{p}-chip {{ position: static; font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }}
.{p} .hero-stage__chip--live {{ background: none; }}
.{p} .hero-stage__sound {{ border-radius: var(--radius-ctrl); font-weight: var(--fw-medium); }}
.{p} .hero-stage__pause {{ border-radius: var(--radius-ctrl); }}
/* Miniaturas de video: foto a color natural */
.{p}-thumb {{ position: relative; display: block; overflow: hidden; background: var(--gray-100); }}
.{p}-thumb img {{ width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); transition: scale var(--dur-base) var(--ease-out); }}
.{p}-dur {{ font-size: var(--fs-label); line-height: 1.3; font-variant-numeric: var(--numeric); white-space: nowrap; }}
.{p}-tira {{ margin-top: var(--space-4); }}
@media (max-width: 1023px) {{
  .{p} .hero-stage__sound {{ min-height: 40px; padding-inline: 12px; font-size: var(--fs-meta); }}
  .{p}-tira {{ margin-top: var(--space-3); }}
}}
/* Entrada cinética del titular: cada palabra sube desde su propia máscara (solo transform: sin reflujo) */
@media (prefers-reduced-motion: no-preference) {{
  .{p}-w > span {{ animation: {p}-rise .9s cubic-bezier(.2, .8, .2, 1) both; animation-delay: calc(120ms + var(--i) * 55ms); }}
  @keyframes {p}-rise {{ from {{ transform: translateY(105%); }} }}
  .{p}-fade {{ animation: {p}-fade .7s var(--ease-out) both; animation-delay: var(--d, 500ms); }}
  @keyframes {p}-fade {{ from {{ opacity: 0; transform: translateY(10px); }} }}
}}
'''


# ============================================================================ 1 · Estreno a sangre
def opt1():
    p = "hv1"
    rows = "".join(
        f'<li><a class="{p}-row" href="video.html">{thumb(p, a)}'
        f'<span class="{p}-rb"><span class="{p}-rt">{a["t"]}</span>{dur(p, a)}</span></a></li>' for a in ANT)
    inner = f'''<div class="{p}-stage hero-stage__player" {PLAYER_ATTRS}>
    {frame(p)}
    <div class="{p}-scrim" aria-hidden="true"></div>
    <div class="container {p}-over">
      <div class="{p}-copy">
        <p class="{p}-kick {p}-fade" style="--d:80ms"><span>{SHOW}</span><span class="{p}-sep" aria-hidden="true"></span>{chip(p)}</p>
        {title(p)}
        <p class="{p}-dek {p}-fade" style="--d:650ms">{DEK}</p>
        <p class="{p}-act {p}-fade" style="--d:750ms">{button(p, light=True)}</p>
      </div>
      <nav class="{p}-next {p}-fade" style="--d:850ms" aria-labelledby="{p}-next-t">
        <div class="{p}-nh"><h3 class="{p}-nt" id="{p}-next-t">Videos anteriores</h3>{more(p, "Ver todos")}</div>
        <ol class="{p}-rows" role="list">{rows}</ol>
      </nav>
    </div>
  </div>'''
    return wrap(p, inner, "opción v2-1: estreno a sangre (video a todo el ancho, titular y anteriores superpuestos)")


CSS1 = common_css("hv1") + '''
/* ===== 1 · Estreno a sangre ===== */
.hv1-stage { position: relative; overflow: clip; background: var(--brand-600); color: var(--white); }
/* El marco toma el alto del escenario y recorta el video como «cover» con unidades de contenedor */
.hv1 .hv1-frame { position: absolute; inset: 0; aspect-ratio: auto; border-radius: 0; container-type: size; }
.hv1 .hv1-frame iframe { inset: 50% auto auto 50%; width: max(100cqw, 177.78cqh); height: max(100cqh, 56.25cqw); translate: -50% -50%; }
.hv1 .hero-stage__poster .play { top: 38%; }
.hv1-scrim { position: absolute; inset: 0; z-index: 2; pointer-events: none;
  background: linear-gradient(to top, rgba(10, 22, 34, .9) 0%, rgba(10, 22, 34, .72) 30%, rgba(10, 22, 34, .2) 62%, rgba(10, 22, 34, 0) 80%),
              linear-gradient(to right, rgba(10, 22, 34, .45) 0%, rgba(10, 22, 34, 0) 55%); transition: opacity var(--dur-slow) var(--ease-out); }
.hv1 .hero-stage__controls { z-index: 4; top: var(--space-2); bottom: auto; right: var(--page-margin); }
.hv1-over { position: relative; z-index: 3; display: grid; align-content: end; gap: var(--space-3); min-height: 100%; pointer-events: none; }
.hv1-over > * { pointer-events: auto; }
.hv1-copy { display: grid; gap: 14px; justify-items: start; }
.hv1-kick { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 12px; font-size: var(--fs-meta); line-height: 1.3; color: rgba(255, 255, 255, .92); }
.hv1-kick > span:first-child { font-weight: var(--fw-medium); }
.hv1-sep { width: 24px; height: 1px; background: rgba(255, 255, 255, .6); }
.hv1-chip { color: var(--white); }
.hv1-title { color: var(--white); font-size: clamp(2.25rem, .9rem + 4.4vw, 5.25rem); max-width: 14ch; }
.hv1-title a:hover .hv1-key, .hv1-key { color: var(--brand-100); }
.hv1-title a:hover { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .12em; }
.hv1-dek { color: rgba(255, 255, 255, .9); max-width: 46ch; }
.hv1-next { display: grid; gap: 6px; align-content: end; }
.hv1-nh { display: flex; align-items: baseline; justify-content: space-between; gap: var(--space-2); padding-bottom: 8px; border-bottom: 1px solid rgba(255, 255, 255, .35); }
.hv1-nt { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.hv1 .hv1-more { color: var(--white); font-size: var(--fs-meta); }
.hv1 .hv1-rows { display: grid; }
.hv1-row { display: grid; grid-template-columns: 104px minmax(0, 1fr); gap: 14px; align-items: center; padding: 8px 0; border-bottom: 1px solid rgba(255, 255, 255, .16); }
.hv1-rows li:last-child .hv1-row { border-bottom: 0; }
.hv1-thumb { aspect-ratio: 16 / 9; border-radius: 3px; }
.hv1-rb { display: grid; gap: 2px; }
.hv1-rt { font-size: var(--fs-meta); line-height: 1.3; font-weight: var(--fw-medium); color: var(--white); display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.hv1 .hv1-dur { color: rgba(255, 255, 255, .8); }
.hv1-row:hover .hv1-rt { text-decoration: underline; text-underline-offset: 3px; }
.hv1-row:hover .hv1-thumb img { scale: 1.06; }
.hv1 .hv1-row:focus-visible, .hv1 .hv1-copy a:focus-visible, .hv1 .hv1-more:focus-visible { outline-color: var(--white); }
@media (max-width: 1023px) {
  /* Móvil: escenario cuadrado; encima, titular y botón; los anteriores salen del video, en fila deslizable */
  .hv1-stage { aspect-ratio: 1 / 1; min-height: 340px; max-height: 520px; width: 100%; }
  .hv1-over { padding-block: var(--space-2); }
  .hv1-dek { display: none; }
  .hv1-copy { gap: 10px; }
  .hv1-title { font-size: clamp(2rem, 1rem + 4.6vw, 2.75rem); max-width: 15ch; }
  .hv1 .hv1-btn { min-height: 44px; padding-inline: var(--space-2); font-size: var(--fs-ui); }
  .hv1 .hero-stage__poster .play { top: 30%; }
  .hv1-next { position: absolute; top: 100%; left: 0; right: 0; }
  .hv1-stage { overflow: visible; margin-bottom: 150px; }
  .hv1-frame, .hv1-scrim { overflow: hidden; }
  .hv1-next { padding: var(--space-2) var(--page-margin) 0; color: var(--gray-900); }
  .hv1-nh { border-bottom-color: var(--gray-200); }
  .hv1 .hv1-more { color: var(--brand-600); }
  .hv1 .hv1-rows { display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x proximity; scroll-padding-inline: var(--page-margin); scrollbar-width: none; margin-inline: calc(-1 * var(--page-margin)); padding-inline: var(--page-margin); }
  .hv1-rows::-webkit-scrollbar { display: none; }
  .hv1-rows li { flex: 0 0 236px; scroll-snap-align: start; }
  .hv1-row { grid-template-columns: 96px minmax(0, 1fr); gap: 10px; border-bottom: 0; }
  .hv1-rt { color: var(--gray-900); font-size: var(--fs-label); }
  .hv1 .hv1-dur { color: var(--gray-600); }
  .hv1 .hv1-row:focus-visible, .hv1 .hv1-more:focus-visible { outline-color: var(--color-focus); }
  .hv1-tira { margin-top: 0; }
}
@media (min-width: 600px) and (max-width: 1023px) { .hv1-next { padding-inline: var(--page-margin-sm); } }
@media (min-width: 1024px) {
  /* Escritorio: el escenario llena la primera pantalla y deja asomar la tira de partidos */
  .hv1-stage { height: clamp(500px, calc(100svh - 72px - 170px), 780px); }
  .hv1-over { grid-template-columns: minmax(0, 7fr) minmax(0, 4fr); justify-content: space-between; align-items: end; gap: var(--space-6); padding-bottom: var(--space-5); }
  .hv1-copy { gap: 16px; }
}
@media (prefers-reduced-motion: no-preference) {
  .hv1 .hero-stage__poster .media__img { animation: hv1-settle 1.6s cubic-bezier(.2, .8, .2, 1) both; }
  @keyframes hv1-settle { from { scale: 1.06; } }
  /* Parallax ligado al scroll (CSS scroll-driven): el texto sube un poco más rápido que el video */
  @supports (animation-timeline: scroll()) {
    @media (min-width: 1024px) {
      .hv1-over { animation: hv1-drift linear both; animation-timeline: scroll(root); animation-range: 0 600px; }
      .hv1-frame { animation: hv1-sink linear both; animation-timeline: scroll(root); animation-range: 0 600px; }
      @keyframes hv1-drift { to { transform: translateY(-56px); } }
      @keyframes hv1-sink { to { transform: translateY(40px); } }
    }
  }
}
'''


# ============================================================================ 2 · Bento
def opt2():
    p = "hv2"
    tiles = "".join(
        f'<li class="{p}-tile {p}-ant"><a class="{p}-alink" href="video.html">{thumb(p, a)}'
        f'<span class="{p}-ab"><span class="{p}-at">{a["t"]}</span><span class="{p}-am"><span class="{p}-vid" aria-hidden="true">{ico("play-fill")}</span>{dur(p, a)}</span></span></a></li>'
        for a in ANT)
    inner = f'''<div class="container">
    <div class="{p}-bento hero-stage__player" {PLAYER_ATTRS}>
      <div class="{p}-tile {p}-video">{frame(p)}</div>
      <div class="{p}-tile {p}-main">
        <p class="{p}-kick"><span>{SHOW}</span>{chip(p)}</p>
        {title(p)}
        <p class="{p}-dek">{DEK}</p>
        <div class="{p}-foot">{button(p, light=True)}<p class="{p}-host">{HOST}<br>{SCHED}</p></div>
      </div>
      <div class="{p}-tile {p}-head">
        <h3 class="{p}-ht" id="{p}-ant-t">Videos anteriores</h3>
        <a class="{p}-all" href="videos.html">Todos los programas<span class="{p}-arrow">{ico("arrow-right")}</span></a>
      </div>
      <ol class="{p}-ants" role="list" aria-labelledby="{p}-ant-t">{tiles}</ol>
    </div>
  </div>'''
    return wrap(p, inner, "opción v2-2: bento (video, pieza azul con el titular y piezas de anteriores)")


CSS2 = common_css("hv2") + '''
/* ===== 2 · Bento ===== */
.hv2 { padding-top: var(--space-2); }
.hv2-bento { --gap: 8px; --r: 14px; display: grid; gap: var(--gap); }
.hv2-tile { position: relative; border-radius: var(--r); overflow: hidden; }
.hv2-video .hv2-frame { border-radius: 0; height: 100%; }
/* Pieza del titular: bloque azul de marca, texto blanco */
.hv2-main { display: flex; flex-direction: column; gap: 14px; padding: var(--space-3); background: var(--brand-600); color: var(--white); }
.hv2-kick { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 12px; font-size: var(--fs-meta); line-height: 1.3; color: var(--brand-100); }
.hv2-kick > span:first-child { color: var(--white); font-weight: var(--fw-medium); }
.hv2-chip { color: var(--brand-100); }
.hv2-title { font-size: clamp(2rem, 1rem + 2.9vw, 3.75rem); color: var(--white); }
.hv2-key { color: var(--brand-300); }
.hv2-title a:hover { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .12em; }
.hv2-dek { color: var(--brand-100); font-size: var(--fs-ui); line-height: 1.5; }
.hv2-foot { display: flex; flex-wrap: wrap; align-items: end; justify-content: space-between; gap: 12px; margin-top: auto; }
.hv2-host { font-size: var(--fs-label); line-height: 1.4; color: var(--brand-100); text-align: right; }
.hv2 .hv2-main a:focus-visible { outline-color: var(--white); }
/* Pieza de cabecera de los anteriores y piezas de video */
.hv2-head { display: flex; flex-direction: column; justify-content: space-between; gap: 12px; padding: 18px 20px; background: var(--brand-50); }
.hv2-ht { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; letter-spacing: -.01em; color: var(--brand-600); }
.hv2-all { display: flex; align-items: center; justify-content: space-between; gap: 8px; font-size: var(--fs-ui); font-weight: var(--fw-medium); color: var(--brand-600); }
.hv2-arrow { display: grid; place-items: center; width: 36px; height: 36px; border-radius: 50%; background: var(--brand-600); color: var(--white); transition: translate var(--dur-base) var(--ease-out); }
.hv2-arrow .icon { width: 18px; height: 18px; }
.hv2-all:hover .hv2-arrow { translate: 4px 0; }
.hv2 .hv2-ants { display: contents; }
.hv2-ant { background: var(--gray-50); }
.hv2-alink { display: grid; grid-template-columns: 44% minmax(0, 1fr); height: 100%; }
.hv2-alink .hv2-thumb { height: 100%; min-height: 96px; }
.hv2-ab { display: flex; flex-direction: column; justify-content: space-between; gap: 8px; padding: 12px 14px; }
.hv2-at { font-size: var(--fs-meta); line-height: 1.3; font-weight: var(--fw-medium); display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.hv2-am { display: flex; align-items: center; gap: 6px; color: var(--gray-600); }
.hv2-vid { display: inline-grid; place-items: center; width: 20px; height: 20px; border-radius: 50%; background: var(--brand-600); color: var(--white); }
.hv2-vid .icon { width: 10px; height: 10px; margin-left: 1px; }
.hv2-ant, .hv2-head { transition: background var(--dur-fast) var(--ease-out); }
.hv2-ant:hover { background: var(--gray-100); }
.hv2-alink:hover .hv2-at { text-decoration: underline; text-underline-offset: 3px; }
.hv2-alink:hover .hv2-thumb img { scale: 1.06; }
.hv2-alink:focus-visible, .hv2-all:focus-visible { outline-offset: -3px; border-radius: var(--r); }
@media (max-width: 1023px) {
  .hv2 { padding-top: var(--space-1); }
  .hv2-bento { --r: 12px; grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .hv2-video, .hv2-main { grid-column: 1 / -1; }
  .hv2-main { padding: 18px; gap: 12px; }
  .hv2-dek, .hv2-host { display: none; }
  .hv2-title { font-size: clamp(1.875rem, 1rem + 4vw, 2.5rem); }
  .hv2 .hv2-btn { min-height: 44px; padding-inline: var(--space-2); font-size: var(--fs-ui); }
  /* Anteriores: la cabecera ocupa la fila y las tres piezas se deslizan de lado */
  .hv2-head { grid-column: 1 / -1; flex-direction: row; align-items: center; padding: 12px 14px; }
  .hv2-ht { font-size: 1.375rem; }
  .hv2-all { gap: 10px; font-size: var(--fs-meta); }
  .hv2-arrow { width: 30px; height: 30px; }
  .hv2 .hv2-ants { grid-column: 1 / -1; display: flex; gap: var(--gap); overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none;
    margin-inline: calc(-1 * var(--page-margin)); padding-inline: var(--page-margin); scroll-padding-inline: var(--page-margin); }
  .hv2-ants::-webkit-scrollbar { display: none; }
  .hv2-ant { flex: 0 0 258px; scroll-snap-align: start; }
  .hv2-alink { grid-template-columns: 108px minmax(0, 1fr); }
  .hv2-ab { padding: 10px 12px; }
  .hv2-at { font-size: var(--fs-label); }
}
@media (min-width: 600px) and (max-width: 1023px) { .hv2-ants { margin-inline: calc(-1 * var(--page-margin-sm)); padding-inline: var(--page-margin-sm); } }
@media (min-width: 1024px) {
  .hv2 { padding-top: var(--space-3); }
  .hv2-bento { grid-template-columns: repeat(12, minmax(0, 1fr)); grid-template-rows: auto auto; }
  .hv2-video { grid-column: 1 / 9; grid-row: 1; }
  .hv2-main { grid-column: 9 / 13; grid-row: 1; }
  .hv2-head { grid-column: 1 / 4; grid-row: 2; }
  .hv2-ant:nth-child(1) { grid-column: 4 / 7; grid-row: 2; }
  .hv2-ant:nth-child(2) { grid-column: 7 / 10; grid-row: 2; }
  .hv2-ant:nth-child(3) { grid-column: 10 / 13; grid-row: 2; }
}
@media (min-width: 1024px) and (max-width: 1199px) { .hv2-dek { display: none; } }
/* Las piezas entran escalonadas (opacidad y 12 px), sin mover la retícula */
@media (prefers-reduced-motion: no-preference) {
  .hv2-tile { animation: hv2-in .7s cubic-bezier(.2, .8, .2, 1) both; }
  .hv2-video { animation-delay: 0ms; } .hv2-main { animation-delay: 90ms; } .hv2-head { animation-delay: 180ms; }
  .hv2-ant:nth-child(1) { animation-delay: 240ms; } .hv2-ant:nth-child(2) { animation-delay: 300ms; } .hv2-ant:nth-child(3) { animation-delay: 360ms; }
  @keyframes hv2-in { from { opacity: 0; transform: translateY(12px); } }
}
'''


# ============================================================================ 3 · Estante
def opt3():
    p = "hv3"
    cards = "".join(
        f'<li class="{p}-item {p}-item--ant"><a class="{p}-card" href="video.html">{thumb(p, a)}'
        f'<span class="{p}-cap"><span class="{p}-ct">{a["t"]}</span>{dur(p, a)}</span></a></li>' for a in ANT)
    inner = f'''<div class="{p}-wrap">
    <div class="{p}-text">
      <p class="{p}-kick {p}-fade" style="--d:60ms">{SHOW}</p>
      {title(p)}
      <p class="{p}-dek {p}-fade" style="--d:600ms">{DEK}</p>
      <p class="{p}-act {p}-fade" style="--d:700ms">{button(p)}</p>
      <div class="{p}-nav {p}-fade" style="--d:800ms">
        <p class="{p}-nl" id="{p}-ant-t">Videos anteriores</p>
        <div class="{p}-arrows">
          <button class="{p}-arw" type="button" data-shelf-dir="-1" aria-controls="{p}-track">{ico("arrow-left")}<span class="visually-hidden">Ver el video anterior del estante</span></button>
          <button class="{p}-arw" type="button" data-shelf-dir="1" aria-controls="{p}-track">{ico("arrow-right")}<span class="visually-hidden">Ver el siguiente video del estante</span></button>
        </div>
      </div>
    </div>
    <div class="{p}-shelf hero-stage__player" {PLAYER_ATTRS}>
      <ol class="{p}-track" id="{p}-track" role="list" data-shelf>
        <li class="{p}-item {p}-item--main">{frame(p)}<p class="{p}-cap {p}-cap--main">{chip(p)}<span class="{p}-host">{HOST}</span></p></li>
        {cards}
        <li class="{p}-item {p}-item--all"><a class="{p}-all" href="videos.html"><span class="{p}-all-t">Todos los programas</span><span class="{p}-all-a">{ico("arrow-right")}</span></a></li>
      </ol>
      <div class="{p}-prog" aria-hidden="true"><span data-shelf-bar></span></div>
    </div>
  </div>'''
    return wrap(p, inner, "opción v2-3: estante (titular a la izquierda y estante de videos que sangra a la derecha)")


CSS3 = common_css("hv3") + '''
/* ===== 3 · Estante ===== */
.hv3 { padding-top: var(--space-3); }
.hv3-wrap { --edge: var(--page-margin); display: grid; gap: var(--space-3); }
.hv3-text { display: grid; gap: 14px; justify-items: start; align-content: start; padding-inline: var(--edge); }
.hv3-kick { display: flex; align-items: center; gap: 10px; font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; color: var(--brand-600); }
.hv3-kick::before { content: ""; width: 24px; height: 2px; background: var(--brand-600); }
.hv3-title { color: var(--gray-900); font-size: clamp(2.25rem, 1.2rem + 3vw, 4.25rem); }
.hv3-key { color: var(--brand-600); }
.hv3-title a:hover { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .12em; text-decoration-color: var(--brand-600); }
.hv3-dek { color: var(--gray-700); }
.hv3-nav { display: flex; align-items: center; justify-content: space-between; gap: var(--space-2); width: 100%; margin-top: 6px; padding-top: 12px; border-top: 1px solid var(--gray-200); }
.hv3-nl { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.hv3-arrows { display: flex; gap: 8px; }
.hv3-arw { display: grid; place-items: center; width: 44px; height: 44px; border: 1px solid var(--gray-200); border-radius: 50%; background: var(--white); color: var(--brand-600); cursor: pointer;
  transition: background var(--dur-fast) var(--ease-out), border-color var(--dur-fast) var(--ease-out), opacity var(--dur-fast) var(--ease-out); }
.hv3-arw:hover:not(:disabled) { background: var(--brand-600); border-color: var(--brand-600); color: var(--white); }
.hv3-arw:disabled { opacity: .35; cursor: default; }
.hv3-arw .icon { width: 18px; height: 18px; }
/* Estante: fila horizontal con scroll-snap que sangra hasta el borde derecho de la pantalla */
.hv3-shelf { --h: 220px; min-width: 0; }
.hv3 .hv3-track { display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; overscroll-behavior-x: contain;
  padding-inline: var(--edge); scroll-padding-inline: var(--edge); }
.hv3-track::-webkit-scrollbar { display: none; }
.hv3-item { flex: none; scroll-snap-align: start; display: grid; align-content: start; gap: 10px; }
.hv3-item--main { width: calc(var(--h) * 16 / 9); }
.hv3-item--main .hv3-frame { height: var(--h); border-radius: 6px; }
.hv3-item--ant { width: calc(var(--h) * .78); }
.hv3-card { display: grid; gap: 10px; align-content: start; }
.hv3-card .hv3-thumb { height: var(--h); border-radius: 6px; }
.hv3-cap { display: grid; gap: 3px; padding-right: 8px; }
.hv3-cap--main { display: flex; flex-wrap: wrap; gap: 2px 12px; align-items: baseline; }
.hv3-chip { color: var(--brand-600); }
.hv3-host { font-size: var(--fs-meta); color: var(--gray-600); }
.hv3-ct { font-size: var(--fs-meta); line-height: 1.3; font-weight: var(--fw-medium); display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.hv3 .hv3-dur { color: var(--gray-600); }
.hv3-card:hover .hv3-ct { text-decoration: underline; text-underline-offset: 3px; }
.hv3-card:hover .hv3-thumb img { scale: 1.05; }
.hv3-item--all { width: calc(var(--h) * .62); }
.hv3-all { display: flex; flex-direction: column; justify-content: space-between; height: var(--h); padding: 18px; border-radius: 6px; background: var(--brand-50); color: var(--brand-600); }
.hv3-all-t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; letter-spacing: -.01em; }
.hv3-all-a { display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; background: var(--brand-600); color: var(--white); transition: translate var(--dur-base) var(--ease-out); }
.hv3-all-a .icon { width: 20px; height: 20px; }
.hv3-all:hover .hv3-all-a { translate: 4px 0; }
.hv3-card:focus-visible, .hv3-all:focus-visible { outline-offset: 2px; border-radius: 6px; }
/* Barra de avance del estante */
.hv3-prog { height: 2px; margin: 14px var(--edge) 0; background: var(--gray-200); }
.hv3-prog span { display: block; width: var(--p, 30%); height: 100%; background: var(--brand-600); transform-origin: left; translate: var(--x, 0) 0; transition: translate var(--dur-base) var(--ease-out); }
.hv3-tira { margin-top: var(--space-4); }
@media (max-width: 1023px) {
  .hv3 { padding-top: var(--space-2); }
  .hv3-wrap { gap: var(--space-2); }
  .hv3-text { gap: 10px; }
  .hv3-dek { display: none; }
  .hv3 .hv3-btn { min-height: 44px; padding-inline: var(--space-2); font-size: var(--fs-ui); }
  .hv3-arrows { display: none; }
  .hv3-nav { display: none; }
  .hv3-shelf { --h: min(190px, calc((100vw - 2 * var(--edge) - 36px) * 9 / 16)); }
  .hv3-item--ant { width: calc(var(--h) * .74); }
  .hv3-all-t { font-size: 1.375rem; }
  .hv3-tira { margin-top: var(--space-3); }
}
@media (min-width: 600px) { .hv3-wrap { --edge: var(--page-margin-sm); } }
@media (min-width: 1024px) {
  /* Escritorio: el texto arranca en el borde del contenedor; el estante corre hasta el borde de la pantalla */
  .hv3-wrap { --edge: max(var(--page-margin-lg), calc((100vw - var(--container)) / 2)); grid-template-columns: calc(var(--edge) + 360px) minmax(0, 1fr); gap: 0; align-items: start; }
  .hv3-text { padding-right: var(--space-5); padding-left: var(--edge); }
  .hv3-shelf { --h: clamp(300px, calc(100svh - 72px - 330px), 470px); }
  .hv3 .hv3-track { padding-left: 0; scroll-padding-left: 0; padding-right: var(--space-6); }
  .hv3-item--main { width: min(calc(var(--h) * 16 / 9), calc(100vw - var(--edge) - 360px - 160px)); }
  .hv3-item--main .hv3-frame { height: auto; aspect-ratio: 16 / 9; }
  .hv3-shelf { --h2: calc(min(calc(var(--h) * 16 / 9), calc(100vw - var(--edge) - 360px - 160px)) * 9 / 16); }
  .hv3-card .hv3-thumb, .hv3-all { height: var(--h2); }
  .hv3-item--ant { width: calc(var(--h2) * .72); }
  .hv3-item--all { width: calc(var(--h2) * .55); }
  .hv3-prog { margin-left: 0; }
}
'''

JS3 = '''<script>
/* Estante del hero (opción v2-3): flechas que avanzan una tarjeta, se apagan en los extremos, y barra de avance */
(function () {
  var track = document.querySelector('[data-shelf]');
  if (!track) return;
  var bar = document.querySelector('[data-shelf-bar]');
  var btns = document.querySelectorAll('[data-shelf-dir]');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  function state() {
    var max = track.scrollWidth - track.clientWidth;
    btns.forEach(function (b) {
      b.disabled = Number(b.getAttribute('data-shelf-dir')) < 0 ? track.scrollLeft <= 2 : track.scrollLeft >= max - 2;
    });
    if (bar) {
      var vis = Math.min(1, track.clientWidth / track.scrollWidth);
      bar.style.setProperty('--p', (vis * 100).toFixed(2) + '%');
      bar.style.setProperty('--x', (max > 0 ? (track.scrollLeft / max) * (1 - vis) / vis * 100 : 0).toFixed(2) + '%');
    }
  }
  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      var items = track.children, dir = Number(b.getAttribute('data-shelf-dir'));
      var x = track.scrollLeft, target = dir > 0 ? track.scrollWidth : 0;
      for (var i = 0; i < items.length; i++) {
        var o = items[i].offsetLeft - track.offsetLeft - parseFloat(getComputedStyle(track).paddingLeft || 0);
        if (dir > 0 && o > x + 4) { target = o; break; }
        if (dir < 0 && o < x - 4) target = o;
      }
      track.scrollTo({ left: target, behavior: reduce.matches ? 'auto' : 'smooth' });
    });
  });
  track.addEventListener('scroll', function () { window.requestAnimationFrame(state); }, { passive: true });
  window.addEventListener('resize', state);
  state();
})();
</script>'''


# ============================================================================ 4 · Bloque azul
def opt4():
    p = "hv4"
    facts = [SHOW, HOST, SCHED, "Último programa: " + TITLE]
    run = "".join(f'<li>{f}</li>' for f in facts)
    rows = "".join(
        f'<li><a class="{p}-row" href="video.html">{thumb(p, a)}'
        f'<span class="{p}-rb"><span class="{p}-rt">{a["t"]}</span>{dur(p, a)}</span></a></li>' for a in ANT)
    inner = f'''<div class="{p}-block">
    <div class="{p}-ticker" data-ticker>
      <div class="{p}-tview">
        <ul class="{p}-run" role="list">{run}</ul><ul class="{p}-run" role="list" aria-hidden="true">{run}</ul>
      </div>
      <button class="{p}-tbtn" type="button" data-ticker-btn aria-pressed="false">{ico("pause-fill", "icon icon-pause")}{ico("play-fill", "icon icon-play")}<span class="visually-hidden" data-ticker-label>Detener la cinta de datos</span></button>
    </div>
    <div class="container {p}-grid">
      <div class="{p}-copy">{title(p)}</div>
      <div class="{p}-media hero-stage__player" {PLAYER_ATTRS}>
        {frame(p)}
        <p class="{p}-cap">{chip(p)}<span class="{p}-capsep" aria-hidden="true"></span><span>{SHOW}</span></p>
      </div>
    </div>
  </div>
  <div class="container {p}-after">
    <div class="{p}-lede {p}-fade" style="--d:650ms"><p class="{p}-dek">{DEK}</p><p class="{p}-act">{button(p)}</p></div>
    <nav class="{p}-ants {p}-fade" style="--d:800ms" aria-labelledby="{p}-ant-t">
      <div class="{p}-ah"><h3 class="{p}-at" id="{p}-ant-t">Videos anteriores</h3>{more(p)}</div>
      <ol class="{p}-rows" role="list">{rows}</ol>
    </nav>
  </div>'''
    return wrap(p, inner, "opción v2-4: bloque azul a sangre con cinta de datos y el video colgando hacia el blanco")


CSS4 = common_css("hv4") + '''
/* ===== 4 · Bloque azul ===== */
.hv4-block { position: relative; background: var(--brand-600); color: var(--white); border-top: 1px solid rgba(255, 255, 255, .12); }
/* Cinta de datos: corre de derecha a izquierda; se detiene con el botón, al pasar el ratón o al enfocarla */
.hv4-ticker { display: flex; align-items: center; border-bottom: 1px solid rgba(255, 255, 255, .18); }
.hv4-tview { flex: 1; display: flex; overflow: hidden; min-width: 0; -webkit-mask: linear-gradient(to right, transparent, #000 4%, #000 96%, transparent); mask: linear-gradient(to right, transparent, #000 4%, #000 96%, transparent); }
.hv4 .hv4-run { flex: none; display: flex; gap: 0; margin: 0; padding: 0; list-style: none; }
.hv4-run li { display: flex; align-items: center; gap: 28px; padding: 11px 0 11px 28px; font-size: var(--fs-meta); line-height: 1.3; white-space: nowrap; color: var(--brand-100); }
.hv4-run li::before { content: ""; width: 6px; height: 6px; background: var(--brand-300); }
.hv4-run li:first-child { color: var(--white); font-weight: var(--fw-medium); }
.hv4-tbtn { flex: none; display: grid; place-items: center; width: 44px; height: 42px; border: 0; border-left: 1px solid rgba(255, 255, 255, .18); background: transparent; color: var(--white); cursor: pointer; }
.hv4-tbtn .icon { width: 16px; height: 16px; }
.hv4-tbtn .icon-play, .hv4-tbtn[aria-pressed="true"] .icon-pause { display: none; }
.hv4-tbtn[aria-pressed="true"] .icon-play { display: inline-block; }
.hv4-tbtn:hover { background: rgba(255, 255, 255, .1); }
.hv4 .hv4-tbtn:focus-visible { outline: 2px solid var(--white); outline-offset: -4px; }
.hv4-grid { display: grid; gap: var(--space-3); padding-top: var(--space-3); }
.hv4-title { color: var(--white); font-size: clamp(2.5rem, 1rem + 5vw, 6rem); line-height: .88; }
.hv4-key { color: var(--brand-300); }
.hv4-title a:hover { text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: .1em; }
.hv4 .hv4-title a:focus-visible { outline-color: var(--white); outline-offset: 6px; }
/* El video cuelga del bloque azul: la mitad inferior cae sobre el papel blanco */
.hv4-media { position: relative; z-index: 2; }
.hv4-frame { border-radius: 4px; }
.hv4-cap { display: flex; align-items: center; gap: 10px; margin-top: 10px; font-size: var(--fs-meta); line-height: 1.3; color: var(--gray-600); }
.hv4-chip { color: var(--brand-600); }
.hv4-capsep { width: 18px; height: 1px; background: var(--gray-400); }
.hv4-after { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-3); }
.hv4-after > * { min-width: 0; }
.hv4-dek { color: var(--gray-700); }
.hv4-lede { display: grid; gap: var(--space-2); justify-items: start; align-content: start; }
.hv4-ah { display: flex; align-items: baseline; justify-content: space-between; gap: var(--space-2); padding-bottom: 8px; border-bottom: 1px solid var(--gray-900); }
.hv4-at { font-size: var(--fs-title-sm); font-weight: var(--fw-medium); line-height: 1.3; }
.hv4 .hv4-rows { display: grid; gap: var(--space-2); padding-top: 12px; }
.hv4-row { display: grid; grid-template-columns: 120px minmax(0, 1fr); gap: 12px; align-items: start; }
.hv4-thumb { aspect-ratio: 16 / 9; border-radius: 3px; }
.hv4-rb { display: grid; gap: 4px; }
.hv4-rt { font-size: var(--fs-meta); line-height: 1.3; font-weight: var(--fw-medium); display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.hv4 .hv4-dur { color: var(--gray-600); }
.hv4-row:hover .hv4-rt { text-decoration: underline; text-underline-offset: 3px; }
.hv4-row:hover .hv4-thumb img { scale: 1.06; }
@media (max-width: 1023px) {
  .hv4-grid { gap: var(--space-2); padding-top: var(--space-2); }
  .hv4-title { font-size: clamp(2.25rem, 1rem + 5.4vw, 3.25rem); }
  /* El video baja medio cuerpo por debajo del bloque */
  .hv4-block { margin-bottom: calc((100vw - 2 * var(--page-margin)) * 9 / 32 + 32px); }
  .hv4-media { margin-bottom: calc(-1 * ((100vw - 2 * var(--page-margin)) * 9 / 32 + 32px)); }
  .hv4-after { margin-top: var(--space-2); gap: var(--space-2); }
  .hv4-dek { display: none; }
  .hv4 .hv4-btn { min-height: 44px; padding-inline: var(--space-2); font-size: var(--fs-ui); }
  .hv4 .hv4-rows { display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x proximity; scroll-padding-inline: var(--page-margin); scrollbar-width: none; margin-inline: calc(-1 * var(--page-margin)); padding-inline: var(--page-margin); }
  .hv4-rows::-webkit-scrollbar { display: none; }
  .hv4-rows li { flex: 0 0 236px; scroll-snap-align: start; }
  .hv4-row { grid-template-columns: 96px minmax(0, 1fr); gap: 10px; }
  .hv4-rt { font-size: var(--fs-label); }
  .hv4-more { display: none; }
}
@media (min-width: 600px) and (max-width: 1023px) {
  .hv4-block { margin-bottom: calc((100vw - 2 * var(--page-margin-sm)) * 9 / 32 + 32px); }
  .hv4-media { margin-bottom: calc(-1 * ((100vw - 2 * var(--page-margin-sm)) * 9 / 32 + 32px)); }
  .hv4 .hv4-rows { margin-inline: calc(-1 * var(--page-margin-sm)); padding-inline: var(--page-margin-sm); }
}
@media (min-width: 1024px) {
  .hv4-grid { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: var(--space-6); align-items: start; padding-top: var(--space-5); padding-bottom: var(--space-5); }
  .hv4-copy { align-self: end; padding-bottom: 4px; }
  .hv4-media { margin-bottom: -150px; }
  .hv4-after { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: var(--space-2) var(--space-6); padding-top: var(--space-3); }
  .hv4-lede { grid-column: 1; grid-row: 1; }
  /* Anteriores: debajo, a todo el ancho, tres en fila; la columna derecha arranca bajo el video que cuelga */
  .hv4-ants { grid-column: 1 / -1; grid-row: 2; margin-top: var(--space-2); }
  .hv4 .hv4-rows { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-4); }
  .hv4-rt { font-size: var(--fs-ui); }
}
@media (prefers-reduced-motion: no-preference) {
  .hv4 .hv4-run { animation: hv4-run 48s linear infinite; }
  .hv4-ticker:hover .hv4-run, .hv4-ticker:focus-within .hv4-run, .hv4-ticker.is-paused .hv4-run { animation-play-state: paused; }
  @keyframes hv4-run { to { transform: translateX(-100%); } }
  .hv4-media { animation: hv4-drop 1s cubic-bezier(.2, .8, .2, 1) both; animation-delay: .25s; }
  @keyframes hv4-drop { from { opacity: 0; transform: translateY(-18px); } }
}
@media (prefers-reduced-motion: reduce) {
  .hv4-run[aria-hidden="true"] { display: none; }
  .hv4-tbtn { display: none; }
  .hv4-tview { overflow-x: auto; scrollbar-width: none; }
}
'''

JS4 = '''<script>
/* Cinta de datos del hero (opción v2-4): botón para detenerla y reanudarla (WCAG 2.2.2) */
(function () {
  var t = document.querySelector('[data-ticker]');
  if (!t) return;
  var b = t.querySelector('[data-ticker-btn]'), l = t.querySelector('[data-ticker-label]');
  b.addEventListener('click', function () {
    var on = t.classList.toggle('is-paused');
    b.setAttribute('aria-pressed', String(on));
    l.textContent = on ? 'Reanudar la cinta de datos' : 'Detener la cinta de datos';
  });
})();
</script>'''

OPTS = {
    1: ("Hero v2, opción 1: estreno a sangre", opt1, CSS1, ""),
    2: ("Hero v2, opción 2: bento", opt2, CSS2, ""),
    3: ("Hero v2, opción 3: estante", opt3, CSS3, JS3),
    4: ("Hero v2, opción 4: bloque azul", opt4, CSS4, JS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


# ---------------------------------------------------------------- comprobaciones de las reglas del proyecto
def css_rules(css):
    return [(s.strip(), b) for s, b in re.findall(r"([^{}]+)\{([^{}]*)\}", re.sub(r"/\*.*?\*/", "", css, flags=re.S))]


def check(n, body, css, js, page):
    own = body.replace(TIRA, "")
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en la opción {n}"
    assert not re.search(r"[—–]", body + css + js), f"raya en el código de la opción {n}"
    for bad in ("TikTok", "WhatsApp", "radio.html"):
        assert bad not in visible, f"{bad} en la opción {n}"
    for bad in ("uppercase", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "font-weight: bold",
                "fw-bold", "fw-black", "fw-semibold", "box-shadow", "chip-media", "En vivo", "en vivo", "<em", "<i>", "<b>", "<strong",
                "--junior-", "color-live", "rotate", "--cb-tape", "--cb-torn", "polygon(", "-tape", "-strip", "-tag"):
        assert bad not in own + css, f"«{bad}» en la opción {n}"
    for sel, decl in css_rules(css):
        assert not re.search(r"background[^;]*(brand-(700|800|900)|gray-(800|900))", decl) or ":hover" in sel, f"bloque oscuro en «{sel}» (opción {n})"
    # Función del hero
    for hook in ("data-hero-player", "data-hero-frame", "data-hero-poster", "data-hero-chip", "data-hero-controls", "data-hero-sound",
                 "data-hero-pause", 'data-video="sbECwF3dEaI"', 'id="hero-title"', f"Video: {TITLE}", DEK, "Ver el programa", "Videos anteriores"):
        assert hook in own, f"falta {hook} en la opción {n}"
    assert own.count("data-hero-player") == 1 and own.count('class="hero-stage ') == 1
    player_start = own.index("data-hero-player")
    for inside in ("data-hero-chip", "data-hero-frame"):
        assert own.index(inside) > player_start, f"{inside} fuera del reproductor en la opción {n}"
    assert TIRA in body, f"la tira de partidos no está tal cual en la opción {n}"
    assert body.index("data-hero-player") < body.index(TIRA), f"la tira debe ir debajo del hero en la opción {n}"
    for a in ANT:
        assert a["t"] in own and a["img"] in own and a["dur"] in own, f"falta el anterior «{a['t']}» en la opción {n}"
    assert page.index('data-module="M1"') < page.index('data-module="M2"')
    # Fotos: una vez por página (sin contar menú, escudos, logos ni miniaturas de video)
    main = page[page.index('<h1 class="visually-hidden">'):]
    thumbs = {a["img"] for a in ANT}
    seen = {}
    for src in re.findall(r'<img[^>]+src="([^"]+)"', main):
        name = src.rsplit("/", 1)[-1]
        if name.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[name] = seen.get(name, 0) + 1
    for name, c in seen.items():
        if c > 1:
            assert name in thumbs and name != "js-2.webp", f"la foto {name} sale {c} veces en la opción {n}"
    assert seen.get("js-2.webp") == 1, f"js-2 en la opción {n}"
    for name in re.findall(r'href="#i-([a-z0-9-]+)"', own):
        assert f'id="i-{name}"' in page, f"icono {name} sin símbolo en la opción {n}"


for n, (ttl, fn, css, js) in OPTS.items():
    body = fn()
    page = SRC[:m1] + body + SRC[end:]
    check(n, body, css, js, page)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{ttl} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    if js:
        page = page.replace("</body>", f"{js}\n</body>", 1)
    (OUT / f"hero-v2-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
