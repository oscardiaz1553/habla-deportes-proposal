#!/usr/bin/env python3
"""Hero de la Home (M1, primera pantalla): html/nueva/opciones/hero-1..4.html.

Encargo: el hero aprobado (texto 5/12 a la izquierda, video 7/12 con «Videos anteriores» debajo) ya no
convence. Cuatro alternativas que conservan su función:
  (1) el último programa del show de las mañanas con su video reproducible (main.js §8: autoplay
      silenciado, «Activar sonido», pausa; mismos data-hero-*),
  (2) el titular del día («El refuerzo de Junior que nadie esperaba», «nadie» sobre la tira azul),
  (3) acceso a los videos anteriores (los tres de la Home),
  (4) la tira de partidos justo debajo (el mismo marcado de la Home, sin tocar).

Cuatro ideas:
  1 · Titular de lado a lado: el titular abre a todo el ancho; debajo, video 8/12 y columna con bajada,
      botón y los anteriores en filas con filete.
  2 · Cartel tipográfico con el video pegado: titular enorme (7/12) y el video como papel pegado con cinta
      (5/12); los anteriores, tres recortes pegados debajo.
  3 · Video primero: el video manda (8/12, arriba a la izquierda), la ficha del programa a la derecha y
      los anteriores en una fila de tres a todo el ancho.
  4 · Portada de periódico: cabecera del programa entre filetes, titular centrado y tres columnas con
      filete vertical (bajada | video | índice numerado de programas anteriores).

Recursos de la casa (valores copiados de pages.css): tira azul irregular (.cb__strip), etiqueta inclinada
(.sel-tag) y su versión papel, papel pegado con cinta kraft (.sel-next, --cb-tape), filas con filete de
1 px (.mkt-slip), título de sección con filete negro de 2 px, disco azul con play (.sel-vid), números
grandes en azul (Temas 4). Iconos del sprite que ya trae la página.
Fotos: el póster del video es js-2 (como en la Home; js-1 sigue en M4 y no se repite). Las miniaturas de
los anteriores son las de la Home (equivalen a repite=True: miniaturas de video).

Toma html/nueva/index.html, sustituye solo M1 (incluida la tira, que se copia tal cual) y añade el CSS de la
opción en un <style> propio (.hN-). No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_hero_opciones.py"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"

TORN = "polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%)"  # .cb__strip

# ---------------------------------------------------------------- piezas tomadas de la Home
m1 = SRC.index("<!-- M1 · Hero")
sec = SRC.index('<section class="cb hero-stage"', m1)
t0 = SRC.index('<section class="tira"', sec)
t1 = SRC.index("</section>", t0) + len("</section>")
end = SRC.index("</section>", t1) + len("</section>")
TIRA = SRC[t0:t1]
assert "<section" not in TIRA[1:], "la tira trae secciones anidadas"
assert SRC[t1:end].replace("</div>", "").strip() == "</section>", "algo más entre la tira y el cierre del hero"

TITLE_IN = 'El refuerzo de Junior que {s}nadie{e} esperaba'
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


def chip(p, text="Último programa"):
    """Rótulo del video (main.js lo cambia a «En vivo» cuando el programa está al aire): etiqueta inclinada de papel."""
    return f'<span class="{p}-chip hero-stage__chip" data-hero-chip>{text}</span>'


def player(p, chip_in_frame=True, after=""):
    return (f'<div class="hero-stage__player {p}-player" data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA">'
            f'<div class="hero-stage__frame media {p}-frame" data-hero-frame>{POSTER}'
            f'{chip(p) if chip_in_frame else ""}{CONTROLS}</div>{after}</div>')


def title(p, tag="h2"):
    t = TITLE_IN.format(s=f'<span class="{p}-strip">', e="</span>")
    return (f'<{tag} class="{p}-title" id="hero-title"><a href="video.html"><span class="visually-hidden">Video: </span>{t}</a></{tag}>')


def tag(p, text="El show de las mañanas", paper=False):
    return f'<p class="{p}-tag{" " + p + "-tag--paper" if paper else ""}">{text}</p>'


def button(p):
    return f'<a class="btn btn--primary {p}-btn" href="video.html">{ico("play-fill")}Ver el programa</a>'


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
/* ---- {p}: base del hero (Archivo/Inter 400/500, sin mayúsculas sostenidas ni cursivas, papel blanco) ---- */
.{p} {{ position: relative; isolation: isolate; overflow: hidden; background: var(--white); color: var(--gray-900); padding-top: var(--space-3); }}
.{p} :where(h2, h3, p, ol, ul, figure) {{ margin: 0; }}
.{p} :where(ol, ul) {{ padding: 0; list-style: none; }}
.{p} a {{ color: inherit; text-decoration: none; }}
.{p} a:focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
/* Titular de cartel: Archivo 500 condensado (valores de .cb__title) */
.{p}-title {{ font-family: var(--font-display); font-weight: var(--fw-medium); font-style: normal; font-stretch: 80%; line-height: .9;
  letter-spacing: -.02em; color: var(--gray-900); text-wrap: balance; }}
.{p}-title a:hover .{p}-strip {{ background: var(--brand-700); }}
.{p}-title a:focus-visible {{ outline-offset: 4px; }}
/* Tira azul que tapa una palabra: valores de .cb__strip */
.{p}-strip {{ display: inline-block; padding: .04em .14em .02em; margin-inline: -.06em; background: var(--brand-600); color: var(--white);
  rotate: -2deg; clip-path: {TORN}; transition: background var(--dur-fast) var(--ease-out); }}
/* Etiqueta inclinada: valores de .sel-tag, y su versión papel */
.{p}-tag {{ align-self: flex-start; justify-self: start; display: inline-flex; align-items: center; gap: 6px; width: max-content; padding: 6px 12px;
  background: var(--brand-600); color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; white-space: nowrap; margin-left: 3px; }}
.{p}-tag--paper {{ background: var(--white); color: var(--brand-600); outline: 1px solid var(--gray-200); outline-offset: -1px; }}
.{p}-dek {{ color: var(--gray-700); font-size: var(--fs-standfirst); line-height: 1.5; text-wrap: pretty; }}
.{p}-btn {{ border-radius: var(--radius-ctrl); }}
.{p} .link-action {{ font-weight: var(--fw-medium); color: var(--brand-600); }}
/* Video: marco sin redondeo, rótulo de papel inclinado (nada de pastillas ni rojo «al aire») */
.{p}-frame {{ border-radius: 2px; }}
.{p}-chip {{ position: absolute; z-index: 2; top: 12px; left: 14px; padding: 5px 10px; background: var(--white); color: var(--brand-600);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; pointer-events: none; }}
.{p} .hero-stage__chip--live {{ background: var(--brand-600); color: var(--white); }}
.{p} .hero-stage__sound {{ border-radius: 3px; font-weight: var(--fw-medium); }}
/* Miniaturas de video: foto a color natural, recorte 16:9 */
.{p}-thumb {{ position: relative; display: block; aspect-ratio: 16 / 9; overflow: hidden; background: var(--gray-100); }}
.{p}-thumb img {{ width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); transition: scale var(--dur-base) var(--ease-out); }}
.{p}-dur {{ font-size: var(--fs-meta); line-height: 1.3; color: var(--gray-600); font-variant-numeric: var(--numeric); white-space: nowrap; }}
/* Disco azul con play: valores de .sel-vid */
.{p}-vid {{ flex: none; display: inline-grid; place-items: center; width: 20px; height: 20px; border-radius: 50%; background: var(--brand-600); color: var(--white); }}
.{p}-vid .icon {{ width: 10px; height: 10px; margin-left: 1px; }}
/* Cinta kraft: material, nunca lleva texto */
.{p}-tape {{ position: absolute; z-index: 3; display: block; width: 76px; height: 20px; background: var(--cb-tape, rgba(226, 214, 186, .82)); pointer-events: none; }}
.{p}-tira {{ margin-top: var(--space-4); }}
@media (max-width: 1023px) {{
  .{p} .hero-stage__sound {{ min-height: 40px; padding-inline: 12px; font-size: var(--fs-meta); }}
  .{p}-tira {{ margin-top: var(--space-3); }}
  .{p}-chip {{ top: 10px; left: 12px; font-size: var(--fs-label); padding: 4px 8px; }}
}}
@media (min-width: 1024px) {{ .{p} {{ padding-top: var(--space-4); }} }}
'''


# ============================================================================ 1 · Titular de lado a lado
def opt1():
    p = "h1"
    rows = "".join(
        f'<li class="{p}-row"><a class="{p}-rlink" href="video.html">{thumb(p, a)}'
        f'<span class="{p}-rb"><span class="{p}-rt">{a["t"]}</span>{dur(p, a)}</span></a></li>' for a in ANT)
    inner = f'''<div class="container {p}-grid">
    <header class="{p}-head">{tag(p)}{title(p)}</header>
    <div class="{p}-video">{player(p)}</div>
    <div class="{p}-side">
      <p class="{p}-dek">{DEK}</p>
      <p class="{p}-act">{button(p)}</p>
      <div class="{p}-ant">
        <div class="{p}-ah"><h3 class="{p}-ah-t">Videos anteriores</h3>{more(p, "Ver todos")}</div>
        <ol class="{p}-rows" role="list">{rows}</ol>
      </div>
    </div>
  </div>'''
    return wrap(p, inner, "opción 1: titular de lado a lado; debajo, video 8/12 y columna con bajada y anteriores")


CSS1 = common_css("h1") + '''
/* ===== 1 · Titular de lado a lado ===== */
.h1-grid { display: grid; gap: var(--space-2); }
.h1-head { display: grid; gap: 14px; }
.h1-title { font-size: clamp(2.5rem, .5rem + 5.8vw, 6rem); max-width: 17ch; }
.h1-side { display: grid; gap: var(--space-2); align-content: start; }
.h1-ant { display: grid; }
.h1-ah { display: flex; align-items: center; justify-content: space-between; gap: var(--space-2); padding-top: 10px; border-top: 2px solid var(--gray-900); }
.h1-ah-t { font-size: var(--fs-title-sm); font-weight: var(--fw-medium); line-height: 1.3; }
.h1-rows { display: grid; }
.h1-row { border-bottom: 1px solid var(--gray-200); }
.h1-row:last-child { border-bottom: 0; }
.h1-rlink { display: grid; grid-template-columns: 112px minmax(0, 1fr); gap: 14px; align-items: start; padding: 12px 0; }
.h1-rb { display: grid; gap: 4px; }
.h1-rt { font-size: var(--fs-ui); line-height: 1.3; font-weight: var(--fw-medium); }
.h1-rlink:hover .h1-rt { text-decoration: underline; text-underline-offset: 3px; }
.h1-rlink:hover .h1-thumb img { scale: 1.04; }
@media (max-width: 1023px) {
  /* Móvil: titular, video a sangre, anteriores en tres filas compactas (sin bajada: el titular basta) */
  .h1-grid { gap: var(--space-2); }
  .h1-video { margin-inline: calc(-1 * var(--page-margin)); }
  .h1-frame { border-radius: 0; }
  .h1-dek { display: none; }
  .h1-act { display: none; }
  .h1-rlink { grid-template-columns: 96px minmax(0, 1fr); gap: 12px; padding: 10px 0; }
  .h1-rt { font-size: var(--fs-meta); }
  .h1-rows .h1-dur { font-size: var(--fs-label); }
}
@media (min-width: 600px) and (max-width: 1023px) { .h1-video { margin-inline: calc(-1 * var(--page-margin-sm)); } }
@media (min-width: 1024px) {
  .h1-grid { grid-template-columns: minmax(0, 8fr) minmax(0, 4fr); gap: var(--space-4) var(--grid-gap-lg); }
  .h1-head { grid-column: 1 / -1; }
  /* Una sola línea de lado a lado: el cuerpo sigue al ancho del contenedor (14,6 em de texto) */
  .h1-title { max-width: none; font-size: min(calc(6.75vw - 6px), 5.4rem); }
  .h1-side { padding-left: var(--space-1); gap: 20px; }
  .h1-dek { font-size: var(--fs-standfirst); }
}
'''


# ============================================================================ 2 · Cartel tipográfico con el video pegado
def opt2():
    p = "h2"
    clips = "".join(
        f'<li class="{p}-clip {p}-clip--{i}"><a class="{p}-clink" href="video.html">{thumb(p, a)}'
        f'<span class="{p}-ct">{a["t"]}</span>{dur(p, a)}</a></li>' for i, a in enumerate(ANT, 1))
    inner = f'''<div class="container {p}-grid">
    <div class="{p}-text">
      {tag(p)}
      {title(p)}
      <div class="{p}-foot"><p class="{p}-dek">{DEK}</p>{button(p)}</div>
    </div>
    <div class="{p}-board">
      <div class="{p}-paper"><span class="{p}-tape {p}-tape--l" aria-hidden="true"></span><span class="{p}-tape {p}-tape--r" aria-hidden="true"></span>{player(p)}</div>
      <div class="{p}-ant">
        <h3 class="{p}-ah">Videos anteriores</h3>
        <ol class="{p}-clips" role="list">{clips}</ol>
      </div>
    </div>
  </div>'''
    return wrap(p, inner, "opción 2: cartel tipográfico (7/12) y el video como papel pegado (5/12)")


CSS2 = common_css("h2") + '''
/* ===== 2 · Cartel tipográfico con el video pegado ===== */
.h2-grid { display: grid; gap: var(--space-3); }
.h2-text { display: flex; flex-direction: column; align-items: flex-start; gap: 14px; min-width: 0; }
.h2-title { font-size: clamp(3rem, 1rem + 6.4vw, 7.25rem); line-height: .86; letter-spacing: -.025em; font-stretch: 75%; max-width: 11ch; }
.h2-foot { display: grid; gap: var(--space-2); margin-top: 10px; }
.h2-dek { max-width: 40ch; }
/* Papel pegado: blanco con filete gray-200, sin sombra, giro suave y dos cintas kraft */
.h2-board { position: relative; min-width: 0; }
.h2-paper { position: relative; padding: 10px 10px 12px; background: var(--white); border: 1px solid var(--gray-200); rotate: 1.2deg; }
.h2-tape--l { top: -10px; left: -18px; rotate: -32deg; }
.h2-tape--r { top: -8px; right: -20px; rotate: 28deg; }
.h2-ant { margin-top: var(--space-3); }
.h2-ah { display: inline-flex; padding: 5px 10px; background: var(--white); color: var(--brand-600); outline: 1px solid var(--gray-200); outline-offset: -1px;
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; margin-left: 3px; }
/* Recortes pegados: tres papeles con la miniatura, giro alterno */
.h2-clips { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-2); margin-top: 14px; }
.h2-clink { display: grid; gap: 8px; align-content: start; height: 100%; padding: 6px 6px 10px; background: var(--white); border: 1px solid var(--gray-200); }
.h2-clip--1 .h2-clink { rotate: -1.2deg; }
.h2-clip--2 .h2-clink { rotate: .9deg; translate: 0 4px; }
.h2-clip--3 .h2-clink { rotate: -.6deg; }
.h2-ct { padding-inline: 2px; font-size: .8125rem; line-height: 1.3; font-weight: var(--fw-medium); display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.h2-clink .h2-dur { padding-inline: 2px; font-size: var(--fs-label); }
.h2-clink:hover .h2-ct { text-decoration: underline; text-underline-offset: 3px; }
.h2-clink:hover .h2-thumb img { scale: 1.04; }
@media (max-width: 1023px) {
  .h2-grid { gap: var(--space-3); }
  .h2-title { max-width: 12ch; }
  .h2-foot { display: none; }
  .h2-paper { padding: 6px 6px 8px; rotate: .8deg; margin-inline: 4px; }
  .h2-tape { width: 60px; height: 16px; }
  .h2-tape--l { left: -12px; } .h2-tape--r { right: -12px; }
  .h2-ant { margin-top: var(--space-2); }
  .h2-clips { display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none; padding: 6px 4px 8px; margin-top: 8px; }
  .h2-clips::-webkit-scrollbar { display: none; }
  .h2-clip { flex: 0 0 168px; scroll-snap-align: start; }
}
@media (min-width: 1024px) {
  .h2-grid { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 0 var(--space-6); align-items: start; }
  .h2-board { padding-top: var(--space-2); }
  .h2-foot { grid-template-columns: minmax(0, 1fr) auto; align-items: end; gap: var(--space-3); width: 100%; }
}
'''


# ============================================================================ 3 · Video primero
def opt3():
    p = "h3"
    cards = "".join(
        f'<li class="{p}-card"><a class="{p}-clink" href="video.html">{thumb(p, a)}'
        f'<span class="{p}-cb"><span class="{p}-ct"><span class="{p}-vid" aria-hidden="true">{ico("play-fill")}</span>{a["t"]}</span>{dur(p, a)}</span></a></li>'
        for a in ANT)
    inner = f'''<div class="container {p}-grid">
    <div class="{p}-video">{player(p)}</div>
    <div class="{p}-card-main">
      <p class="{p}-kick"><span class="{p}-show">El show de las mañanas</span><span class="{p}-host">{HOST}</span></p>
      {title(p)}
      <p class="{p}-dek">{DEK}</p>
      <p class="{p}-act">{button(p)}</p>
    </div>
    <div class="{p}-ant">
      <div class="{p}-ah"><h3 class="{p}-ah-t">Videos anteriores</h3>{more(p)}</div>
      <ol class="{p}-cards" role="list">{cards}</ol>
    </div>
  </div>'''
    return wrap(p, inner, "opción 3: video primero (8/12), ficha del programa al lado y anteriores en fila")


CSS3 = common_css("h3") + '''
/* ===== 3 · Video primero ===== */
.h3-grid { display: grid; gap: var(--space-2); }
.h3-card-main { display: grid; gap: 14px; align-content: start; }
/* Ficha: filete negro de 2 px arriba, como los títulos de sección */
.h3-kick { display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px 10px; padding-top: 10px; border-top: 2px solid var(--gray-900); font-size: var(--fs-meta); line-height: 1.3; }
.h3-show { color: var(--brand-600); font-weight: var(--fw-medium); }
.h3-host { color: var(--gray-600); }
.h3-title { font-size: clamp(2.25rem, .9rem + 3.4vw, 4.25rem); line-height: .9; }
.h3-ant { display: grid; }
.h3-ah { display: flex; align-items: center; justify-content: space-between; gap: var(--space-2); padding-top: 10px; border-top: 2px solid var(--gray-900); }
.h3-ah-t { font-size: var(--fs-title-sm); font-weight: var(--fw-medium); line-height: 1.3; }
.h3-cards { display: grid; }
.h3-card { border-bottom: 1px solid var(--gray-200); }
.h3-card:last-child { border-bottom: 0; }
.h3-clink { display: grid; grid-template-columns: 112px minmax(0, 1fr); gap: 14px; align-items: start; padding: 12px 0; }
.h3-cb { display: grid; gap: 4px; }
.h3-ct { font-size: var(--fs-ui); line-height: 1.3; font-weight: var(--fw-medium); }
.h3-ct .h3-vid { display: none; }
.h3-clink:hover .h3-ct { text-decoration: underline; text-underline-offset: 3px; }
.h3-clink:hover .h3-thumb img { scale: 1.04; }
@media (max-width: 1023px) {
  /* Móvil: el video arriba, a sangre y pegado a la cabecera; luego la ficha y los anteriores */
  .h3 { padding-top: var(--space-1); }
  .h3-video { margin-inline: calc(-1 * var(--page-margin)); }
  .h3-frame { border-radius: 0; }
  .h3-dek, .h3-act { display: none; }
  .h3-card-main { gap: 12px; }
  .h3-kick { border-top: 0; padding-top: 0; }
  .h3-host { display: none; }
  .h3-clink { grid-template-columns: 96px minmax(0, 1fr); gap: 12px; padding: 10px 0; }
  .h3-ct { font-size: var(--fs-meta); }
  .h3-ant .h3-dur { font-size: var(--fs-label); }
}
@media (min-width: 600px) and (max-width: 1023px) { .h3-video { margin-inline: calc(-1 * var(--page-margin-sm)); } }
@media (min-width: 1024px) {
  .h3-grid { grid-template-columns: minmax(0, 8fr) minmax(0, 4fr); gap: var(--space-3) var(--space-5); align-items: start; }
  .h3-video { grid-column: 1; grid-row: 1; }
  .h3-card-main { grid-column: 2; grid-row: 1; gap: 18px; }
  /* Anteriores: fila de tres a lo ancho, con filete vertical entre piezas */
  .h3-ant { grid-column: 1 / -1; }
  .h3-cards { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .h3-card { border-bottom: 0; padding: 0 var(--space-3); border-left: 1px solid var(--gray-200); }
  .h3-card:first-child { padding-left: 0; border-left: 0; }
  .h3-card:last-child { padding-right: 0; }
  .h3-clink { grid-template-columns: 144px minmax(0, 1fr); gap: 16px; padding: 14px 0 0; }
  .h3-ct .h3-vid { display: inline-grid; width: 18px; height: 18px; margin-right: 6px; vertical-align: -3px; }
}
'''


# ============================================================================ 4 · Portada de periódico
def opt4():
    p = "h4"
    idx = "".join(
        f'<li class="{p}-ix"><a class="{p}-ixl" href="video.html"><span class="{p}-n" aria-hidden="true">{i}</span>'
        f'<span class="{p}-ixb"><span class="{p}-ixt">{a["t"]}</span><span class="{p}-ixm"><span class="{p}-dots" aria-hidden="true"></span>{dur(p, a)}</span></span></a></li>'
        for i, a in enumerate(ANT, 1))
    inner = f'''<div class="container {p}-sheet">
    <header class="{p}-mast">
      <p class="{p}-name">El show de las mañanas</p>
      <p class="{p}-line"><span>{HOST}</span><span class="{p}-sep" aria-hidden="true">·</span><span>{SCHED}</span></p>
    </header>
    {title(p)}
    <div class="{p}-cols">
      <div class="{p}-lede">
        <p class="{p}-dek">{DEK}</p>
        <p class="{p}-act">{button(p)}</p>
      </div>
      <div class="{p}-video">{player(p, chip_in_frame=False, after=chip(p))}</div>
      <nav class="{p}-index" aria-labelledby="h4-ix-t">
        <h3 class="{p}-ixh" id="h4-ix-t">Programas anteriores</h3>
        <ol class="{p}-ixs" role="list">{idx}</ol>
        {more(p, "Todos los programas")}
      </nav>
    </div>
  </div>'''
    return wrap(p, inner, "opción 4: portada de periódico (cabecera del programa, titular centrado y tres columnas)")


CSS4 = common_css("h4") + '''
/* ===== 4 · Portada de periódico ===== */
/* Cabecera del programa: filete negro de 2 px arriba y de 1 px abajo, como el nombre de un diario */
.h4-mast { display: grid; justify-items: center; gap: 4px; padding: 12px 0 10px; border-top: 2px solid var(--gray-900); border-bottom: 1px solid var(--gray-900); text-align: center; }
.h4-name { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 80%; font-size: clamp(1.5rem, 1.1rem + 1.4vw, 2.5rem); line-height: 1; letter-spacing: -.01em; color: var(--brand-600); }
.h4-line { display: flex; flex-wrap: wrap; justify-content: center; gap: 0 8px; font-size: var(--fs-meta); line-height: 1.4; color: var(--gray-700); }
.h4-sep { color: var(--gray-400); }
.h4-title { margin: var(--space-3) auto 0; max-width: 18ch; text-align: center; font-size: clamp(2.25rem, 1.2rem + 3.6vw, 4.75rem); }
.h4-cols { display: grid; gap: var(--space-3); margin-top: var(--space-3); }
.h4-lede { display: grid; gap: var(--space-2); align-content: start; }
.h4-dek { color: var(--gray-900); font-size: clamp(1.125rem, 1rem + .4vw, 1.3125rem); line-height: 1.45; }
/* Rótulo del video, debajo de la pantalla (main.js lo cambia cuando el programa está al aire) */
.h4-player { position: relative; }
.h4-chip { position: static; display: inline-flex; margin-top: 10px; rotate: 0deg; padding: 0; background: none; color: var(--gray-600); font-size: var(--fs-meta); }
.h4 .h4-chip.hero-stage__chip--live { color: var(--brand-600); background: none; }
/* Índice: número grande en azul (Temas 4), filas con filete y puntos guía hasta la duración */
.h4-index { display: grid; align-content: start; }
.h4-ixh { padding-bottom: 8px; border-bottom: 1px solid var(--gray-900); font-size: var(--fs-title-sm); font-weight: var(--fw-medium); line-height: 1.3; }
.h4-ixs { display: grid; }
.h4-ix { border-bottom: 1px solid var(--gray-200); }
.h4-ixl { display: grid; grid-template-columns: 34px minmax(0, 1fr); gap: 0 10px; padding: 12px 0; }
.h4-n { font-family: var(--font-display); font-stretch: 80%; font-size: 2.25rem; line-height: .9; font-weight: var(--fw-regular); color: var(--brand-600); font-variant-numeric: tabular-nums; }
.h4-ixb { display: grid; gap: 6px; }
.h4-ixt { font-size: var(--fs-ui); line-height: 1.3; font-weight: var(--fw-medium); }
.h4-ixm { display: flex; align-items: baseline; gap: 6px; }
.h4-dots { flex: 1; min-width: 16px; border-bottom: 1.5px dotted var(--gray-400); translate: 0 -3px; }
.h4-ixl:hover .h4-ixt { text-decoration: underline; text-underline-offset: 3px; }
.h4-more { margin-top: 4px; }
@media (max-width: 1023px) {
  .h4-mast { padding: 10px 0 8px; }
  .h4-line span:last-child, .h4-sep { display: none; }
  .h4-title { margin-top: var(--space-2); }
  .h4-cols { gap: var(--space-2); margin-top: var(--space-2); }
  .h4-video { order: -1; margin-inline: calc(-1 * var(--page-margin)); }
  .h4-frame { border-radius: 0; }
  .h4-chip { margin: 8px var(--page-margin) 0; font-size: var(--fs-label); }
  .h4-lede { display: none; }
  .h4-ixl { padding: 10px 0; }
  .h4-ixt { font-size: var(--fs-meta); }
  .h4-n { font-size: 1.875rem; }
  /* Móvil: la duración a la derecha del título, sin puntos guía, para que la tira asome en la primera pantalla */
  .h4-ixb { grid-template-columns: minmax(0, 1fr) auto; gap: 12px; align-items: baseline; }
  .h4-dots { display: none; }
  .h4-ixm .h4-dur { font-size: var(--fs-label); }
  .h4-more { display: none; }
}
@media (min-width: 600px) and (max-width: 1023px) { .h4-video { margin-inline: calc(-1 * var(--page-margin-sm)); } }
@media (min-width: 1024px) {
  .h4-cols { grid-template-columns: minmax(0, 3fr) minmax(0, 6fr) minmax(0, 3fr); gap: 0; }
  .h4-cols > * { padding-inline: var(--space-3); }
  .h4-cols > :first-child { padding-left: 0; }
  .h4-cols > :last-child { padding-right: 0; }
  .h4-cols > * + * { border-left: 1px solid var(--gray-200); }
  .h4-dek::first-line { color: var(--brand-600); }
}
'''

OPTS = {
    1: ("Hero, opción 1: titular de lado a lado", opt1, CSS1),
    2: ("Hero, opción 2: cartel tipográfico con el video pegado", opt2, CSS2),
    3: ("Hero, opción 3: video primero", opt3, CSS3),
    4: ("Hero, opción 4: portada de periódico", opt4, CSS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


# ---------------------------------------------------------------- comprobaciones de las reglas del proyecto
def css_rules(css):
    return [(s.strip(), b) for s, b in re.findall(r"([^{}]+)\{([^{}]*)\}", re.sub(r"/\*.*?\*/", "", css, flags=re.S))]


def check(n, body, css, page):
    own = body.replace(TIRA, "")
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en la opción {n}"
    assert not re.search(r"[—–]", body + css), f"raya en el código de la opción {n}"
    for bad in ("TikTok", "WhatsApp", "radio.html"):
        assert bad not in visible, f"{bad} en la opción {n}"
    for bad in ("uppercase", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "font-weight: bold",
                "fw-bold", "fw-black", "fw-semibold", "box-shadow", "chip-media", "En vivo", "en vivo", "<em", "<i>", "<b>", "<strong",
                "--junior-", "color-live"):
        assert bad not in own + css, f"«{bad}» en la opción {n}"
    for sel, decl in css_rules(css):
        assert not re.search(r"background[^;]*(brand-(700|800|900)|gray-(800|900))", decl) or ":hover" in sel, f"bloque oscuro en «{sel}» (opción {n})"
    # Función del hero
    for hook in ("data-hero-player", "data-hero-frame", "data-hero-poster", "data-hero-chip", "data-hero-controls", "data-hero-sound",
                 "data-hero-pause", 'data-video="sbECwF3dEaI"', 'id="hero-title"', ">nadie</span>"):
        assert hook in own, f"falta {hook} en la opción {n}"
    assert own.count('class="hero-stage ') == 1
    assert TIRA in body, f"la tira de partidos no está tal cual en la opción {n}"
    assert body.index("data-hero-player") < body.index(TIRA), f"la tira debe ir debajo del hero en la opción {n}"
    for a in ANT:
        assert a["t"] in own and a["img"] in own or n == 4 and a["t"] in own, f"falta el anterior «{a['t']}» en la opción {n}"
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


for n, (ttl, fn, css) in OPTS.items():
    body = fn()
    page = SRC[:m1] + body + SRC[end:]
    check(n, body, css, page)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{ttl} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / f"hero-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
