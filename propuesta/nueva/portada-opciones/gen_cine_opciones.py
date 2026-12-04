#!/usr/bin/env python3
"""Portada «cinema»: html/nueva/opciones/cine-1..4.html (cabecera + hero + tira de partidos).

Encargo: cuatro direcciones de cabecera y hero con estética de sala de cine, claramente distintas entre sí:
pantalla oscura (tinte azul de marca brand-900, no negro genérico), el video como protagonista en
proporción ancha, título de película con aire, créditos de apertura como ficha técnica, cartelera de
carteles verticales, barra de avance y controles de reproductor, cabecera integrada con el escenario.

  1 · Estreno: página de estreno de plataforma. El video llena la primera pantalla a sangre y la
      cabecera flota transparente sobre él (se vuelve sólida al bajar). Título y créditos abajo a la
      izquierda; tres carteles abajo a la derecha; barra de avance en el canto inferior.
  2 · Scope: el reproductor 16:9 con bandas de cine (2,39:1). Los créditos viven en la banda de arriba y
      el título, como un subtítulo, en la de abajo. A la derecha, la cartelera como tablero de funciones.
      Cabecera esmerilada (translúcida con desenfoque) y secciones al centro.
  3 · Festival: ficha de película de festival. Columna editorial con título y ficha técnica en tabla;
      a la derecha, pantalla 21:9 con barra de reproductor propia y carteles de catálogo debajo.
      Cabecera sólida con filete y cuadrado azul de «estás aquí».
  4 · Tráiler: composición centrada y simétrica. Pantalla 21:9 en la sala, título de película centrado
      en el tercio inferior, bloque de créditos, línea de tiempo con código y programas de mano debajo.
      Cabecera de marquesina en dos pisos (logo al centro y secciones debajo) que se recoge en una fila.

Función que se conserva: video del último programa con main.js §8 (data-hero-*), el rótulo que pasa a
«En vivo» cuando el programa está al aire (aquí con cuadrado azul que late, sin rojo ni pastilla), los
tres videos anteriores, «Todos los programas», «Ver el programa» y la tira de partidos de la Home tal cual.
Móvil: video primero a todo el ancho, luego la cartelera y luego el titular con el botón.

Reglas: Archivo e Inter solo en 400/500, sin mayúsculas sostenidas ni cursivas, palabra «nadie» sobre la
tira azul irregular de la casa (.hs-w/.hs-key de pages.css, con su entrada), sin sombras, sin bajada,
fotos a color natural, AA con degradado de legibilidad, movimiento solo con transform/opacity y
prefers-reduced-motion. Selectores de cabecera con prefijo :is(.chN, #chN-x) para ganar sin !important.
No toca la Home, nueva-src, los CSS compartidos ni main.js.
Uso: python3 propuesta/nueva/portada-opciones/gen_cine_opciones.py [1 2 3 4 1c]  (sin argumentos: todas;
«1c» es cine-1-claro.html, la versión clara de la opción 1; «1b», cine-1-blanco.html, sobre blanco liso)"""
import re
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
# Datos que ya publica la Home (M1, M4 y el megamenú de Videos): no se inventan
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
CONTROLS = ('<div class="hero-stage__controls cine-ctl" data-hero-controls hidden>'
            '<button class="hero-stage__sound" type="button" data-hero-sound aria-pressed="false">'
            f'<span class="hero-stage__ico hero-stage__ico--off">{ico("speaker-x-fill")}</span>'
            f'<span class="hero-stage__ico hero-stage__ico--on">{ico("speaker-high-fill")}</span>'
            '<span data-hero-sound-label>Activar sonido</span></button>'
            '<button class="icon-btn icon-btn--on-dark hero-stage__pause" type="button" data-hero-pause aria-pressed="false">'
            f'{ico("pause-fill", "icon icon-pause")}{ico("play-fill", "icon icon-play")}'
            '<span class="visually-hidden" data-hero-pause-label>Pausar el video</span></button></div>')
PLAYER_ATTRS = 'data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA"'
CHIP = '<span class="cine-chip hero-stage__chip" data-hero-chip>Último programa</span>'
BAR = '<div class="cine-bar" aria-hidden="true"><span></span></div>'


def frame(p, inner="", extra=""):
    return f'<div class="hero-stage__frame media cine-frame {p}-frame{extra}" data-hero-frame>{POSTER}{inner}</div>'


def title(p):
    """Titular por palabras (entrada cinética de pages.css: .hs-w/.hs-key); el lector oye la frase entera."""
    words = TITLE.split(" ")
    spans = " ".join(
        f'<span class="hs-w{" hs-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>'
        for i, w in enumerate(words))
    return (f'<h2 class="cine-title {p}-title" id="hero-title"><a href="video.html">'
            f'<span class="visually-hidden">Video: {TITLE}</span><span aria-hidden="true">{spans}</span></a></h2>')


def button(p, light=True):
    cls = "btn cine-btn " + ("cine-btn--light" if light else "btn--primary cine-btn--brand")
    return f'<a class="{cls} {p}-btn" href="video.html">{ico("play-fill")}Ver el programa</a>'


def credits(p, rows):
    items = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows)
    return f'<dl class="cine-credits {p}-credits">{items}</dl>'


def posters(p, caption="on"):
    """Carteles verticales 2:3. caption='on': título impreso en el cartel; 'below': debajo; 'side': al lado."""
    out = []
    for n, a in enumerate(ANT):
        img = (f'<span class="cine-pst {p}-pst"><img src="assets/img/{a["img"]}" alt="" width="{a["w"]}" height="{a["h"]}" '
               f'style="--focus: {a["f"]}" loading="lazy" decoding="async"></span>')
        dur = f'<span class="cine-dur {p}-dur"><span class="visually-hidden">Duración: </span>{a["dur"]}</span>'
        txt = f'<span class="cine-pt {p}-pt">{a["t"]}</span>'
        out.append(f'<li class="{p}-li" style="--n:{n}"><a class="cine-card cine-card--{caption} {p}-card" href="video.html">{img}'
                   f'<span class="cine-cap {p}-cap">{txt}{dur}</span></a></li>')
    return "".join(out)


def all_link(p, text="Todos los programas"):
    return f'<a class="cine-all {p}-all" href="videos.html">{text}{ico("arrow-right", "icon cine-all-i")}</a>'


def bill(p, caption, head="Videos anteriores", extra_li=""):
    return (f'<nav class="cine-bill {p}-bill" aria-labelledby="{p}-ant-t">'
            f'<div class="cine-bh {p}-bh"><h3 class="cine-bt" id="{p}-ant-t">{head}</h3>{all_link(p)}</div>'
            f'<ol class="cine-rail {p}-rail" role="list">{posters(p, caption)}{extra_li}</ol></nav>')


def section(p, inner, comment):
    return (f'<!-- M1 · Hero «cinema», {comment}.\n     Video: main.js §8 (autoplay silenciado, sonido a un clic; rótulo propio cuando está al aire).\n'
            f'     Tira de partidos: la misma de la Home (Datafactory). -->\n'
            f'<section class="hero-stage cine {p}" data-module="M1" aria-labelledby="hero-title">\n'
            f'  {inner}\n  <div class="container cine-tira {p}-tira">\n    {TIRA}\n  </div>\n</section>')


# ============================================================================ CSS común del hero
COMMON = '''
/* ===== Hero «cinema»: base común (Archivo/Inter 400/500, sin mayúsculas sostenidas ni cursivas) ===== */
.cine { position: relative; isolation: isolate; background: var(--white); color: var(--gray-900); --room: var(--brand-900); --ink-2: rgba(255, 255, 255, .74); --line: rgba(255, 255, 255, .16); --edge: var(--page-margin); }
@media (min-width: 600px) { .cine { --edge: var(--page-margin-sm); } }
@media (min-width: 1024px) { .cine { --edge: var(--page-margin-lg); } }
.cine :where(h2, h3, p, ol, ul, dl, dd) { margin: 0; }
.cine :where(ol, ul) { padding: 0; list-style: none; }
.cine :where(li) { position: relative; }
.cine a { color: inherit; text-decoration: none; }
.cine-room { position: relative; background: var(--room); color: var(--white); }
.cine-room :where(a, button):focus-visible { outline: 2px solid var(--white); outline-offset: 3px; }

/* Título de película: Archivo 500 al 75 % de anchura; el impacto es tamaño y aire, no peso */
.cine-title { font-family: var(--font-display); font-weight: var(--fw-medium); font-style: normal; font-stretch: 75%; line-height: .94; letter-spacing: -.02em; color: var(--white); text-wrap: balance; }
.cine-title a { display: block; }
.cine-title a:focus-visible { outline-offset: 6px; }
.cine-title a:hover .hs-w:not(.hs-key) > span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .08em; text-decoration-color: var(--brand-300); }
.cine-title a:hover .hs-key::before { background: var(--brand-700); }

/* Rótulo del video: cuadrado azul + texto. Al aire, main.js cambia el texto y el cuadrado late */
.cine .cine-chip { position: static; display: inline-flex; align-items: center; gap: 8px; padding: 0; background: none; color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; white-space: nowrap; }
.cine .cine-chip::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--brand-300); }
.cine .hero-stage__chip--live { background: none; color: var(--white); }

/* Créditos de apertura (ficha técnica): rótulo atenuado y dato en blanco */
.cine-credits { display: flex; flex-wrap: wrap; gap: 10px 32px; font-size: var(--fs-meta); line-height: 1.35; }
.cine-credits > div { display: grid; gap: 2px; }
.cine-credits dt { color: var(--ink-2); }
.cine-credits dd { color: var(--white); font-weight: var(--fw-medium); font-variant-numeric: tabular-nums; }

/* Botón: canto de la casa (radius-ctrl), 48 px */
.cine .cine-btn { min-height: 48px; padding-inline: 20px; gap: 10px; border-radius: var(--radius-ctrl); font-weight: var(--fw-medium); }
.cine .cine-btn--light { background: var(--white); color: var(--brand-700); border-color: var(--white); }
.cine .cine-btn--light:hover { background: var(--brand-50); }
.cine .cine-btn--light:active { background: var(--brand-100); }
.cine .cine-btn--brand { color: var(--white); }
.cine .cine-btn--brand:hover { background: var(--brand-700); }

/* Controles del reproductor (main.js los muestra cuando el video corre) */
.cine .hero-stage__sound { min-height: 40px; padding-inline: 12px; border: 1px solid rgba(255, 255, 255, .42); border-radius: var(--radius-ctrl);
  background: rgba(15, 33, 51, .72); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.cine .hero-stage__sound:hover { background: var(--brand-800); }
.cine .hero-stage__pause { width: 40px; height: 40px; border: 1px solid rgba(255, 255, 255, .42); border-radius: var(--radius-ctrl); background: rgba(15, 33, 51, .72); }
.cine .hero-stage__poster .play { transition: scale var(--dur-base) var(--ease-out); }
.cine .hero-stage__poster:hover .play { scale: 1.06; }

/* Barra de avance: avanza con el video (dura lo que el programa) y se detiene con la pausa */
.cine-bar { position: relative; height: 3px; overflow: hidden; background: rgba(255, 255, 255, .22); }
.cine-bar > span { position: absolute; inset: 0; background: var(--brand-300); transform-origin: 0 50%; transform: scaleX(0); }
html[data-aire="si"] .cine-bar > span { transform: none; }

/* Cartelera: carteles 2:3 a color natural */
.cine-pst { position: relative; display: block; aspect-ratio: 2 / 3; overflow: hidden; border-radius: 2px; background: var(--brand-800); }
.cine-pst img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); transition: scale var(--dur-base) var(--ease-out); }
.cine-card { display: grid; gap: 10px; align-content: start; }
.cine-card:hover .cine-pst img { scale: 1.05; }
.cine-card:hover .cine-pt { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.cine .cine-card:focus-visible { outline: 0; }
.cine-card:focus-visible .cine-pst { outline: 2px solid var(--white); outline-offset: 3px; }
.cine-cap { display: grid; gap: 4px; }
.cine-pt { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; text-wrap: pretty; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.cine-dur { font-size: var(--fs-label); line-height: 1.3; color: var(--ink-2); font-variant-numeric: tabular-nums; }
/* Título impreso en el cartel, sobre degradado de legibilidad */
.cine-card--on { position: relative; }
.cine-card--on .cine-pst::after { content: ""; position: absolute; inset: 35% 0 0; background: linear-gradient(to top, rgba(15, 33, 51, .94) 8%, rgba(15, 33, 51, .6) 55%, rgba(15, 33, 51, 0)); }
.cine-card--on .cine-cap { position: absolute; inset: auto 0 0; z-index: 1; padding: 0 12px 12px; }
.cine-card--on .cine-pt { font-family: var(--font-display); font-stretch: 75%; font-size: 1.125rem; line-height: 1.02; letter-spacing: -.005em; -webkit-line-clamp: 4; }
.cine-card--on .cine-dur { color: rgba(255, 255, 255, .86); }
.cine-bh { display: flex; align-items: baseline; justify-content: space-between; gap: 16px; }
.cine-bt { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.cine-all { display: inline-flex; align-items: center; gap: 6px; min-height: 32px; font-size: var(--fs-meta); font-weight: var(--fw-medium); color: var(--brand-300); white-space: nowrap; }
.cine-all-i { width: 16px; height: 16px; transition: translate var(--dur-fast) var(--ease-out); }
.cine-all:hover { text-decoration: underline; text-underline-offset: 3px; }
.cine-all:hover .cine-all-i { translate: 3px 0; }

/* Recorte «cover» del video con unidades de contenedor (pantallas más anchas que 16:9) */
.cine .cine-cover { aspect-ratio: auto; container-type: size; }
.cine .cine-cover iframe { inset: 50% auto auto 50%; width: max(100cqw, 177.78cqh); height: max(100cqh, 56.25cqw); translate: -50% -50%; }

.cine-tira { padding-top: var(--space-4); }

/* Móvil: la cartelera es una fila deslizable que sangra hasta los bordes */
@media (max-width: 1023px) {
  .cine .cine-rail { display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; overscroll-behavior-x: contain;
    margin-inline: calc(-1 * var(--edge)); padding-inline: var(--edge); scroll-padding-inline: var(--edge); }
  .cine-rail::-webkit-scrollbar { display: none; }
  .cine-rail > li { flex: 0 0 124px; scroll-snap-align: start; }
}
@media (min-width: 600px) and (max-width: 1023px) {
  .cine-rail > li { flex-basis: 176px; }
  .cine-card--on .cine-pt { font-size: 1rem; }
  .cine-tira { padding-top: var(--space-3); }
}

@media (prefers-reduced-motion: no-preference) {
  .cine.is-playing .cine-bar > span { animation: cine-prog DURSs linear forwards; }
  .cine:has([data-hero-pause][aria-pressed="true"]) .cine-bar > span { animation-play-state: paused; }
  @keyframes cine-prog { to { transform: scaleX(1); } }
  .cine .hero-stage__chip--live::before { animation: cine-beat 1.6s ease-in-out infinite; }
  @keyframes cine-beat { 50% { opacity: .25; } }
  .cine-in { animation: cine-in .8s cubic-bezier(.2, .8, .2, 1) both; animation-delay: var(--d, 300ms); }
  @keyframes cine-in { from { opacity: 0; transform: translateY(14px); } }
  .cine-li { animation: cine-li .8s cubic-bezier(.2, .8, .2, 1) both; animation-delay: calc(420ms + var(--n) * 90ms); }
  @keyframes cine-li { from { opacity: 0; transform: translateY(20px); } }
}
'''.replace("DURS", str(DUR_S))


# ============================================================================ 1 · Estreno
# Fondo de la opción 1: «luz del propio video» (tipo ambilight). El póster del reproductor (js-2) se
# reutiliza como fondo CSS, ampliado y muy desenfocado, detrás del reproductor: no se duplica el <img>.
GLOW_IMG = "../assets/img/js-2.webp"


def opt1():
    p = "c1"
    inner = f'''<div class="cine-room c1-room hero-stage__player" {PLAYER_ATTRS}>
    <div class="container c1-grid">
      <div class="c1-glow" aria-hidden="true"></div>
      <div class="c1-player">{frame(p, CONTROLS)}</div>
      <div class="c1-scrub">{CHIP}{BAR}</div>
      <nav class="cine-bill c1-bill" aria-labelledby="c1-ant-t">
        <div class="cine-bh c1-bh"><h3 class="cine-bt" id="c1-ant-t">Videos anteriores</h3>{all_link(p)}</div>
        <ol class="cine-rail c1-rail" role="list">{posters(p, "side").replace('<li class="c1-li"', '<li class="c1-li cine-li"')}</ol>
      </nav>
      <div class="c1-copy">
        <p class="c1-kick cine-in" style="--d:40ms">{SHOW}</p>
        {title(p)}
        <div class="c1-cr cine-in" style="--d:620ms">{credits(p, [("Conduce", HOST), ("Emisión", SCHED), ("Duración", DUR)])}</div>
        <p class="c1-act cine-in" style="--d:720ms">{button(p)}</p>
      </div>
    </div>
  </div>'''
    return section(p, inner, "opción cine-1: estreno (luz del propio video detrás del reproductor, reproductor protagonista a la izquierda; cabecera flotante)")


CSS1 = """
/* ===== 1 · Estreno: luz del propio video; reproductor protagonista y columna de título =====
   Retícula: el contenedor de la Home (1280 + márgenes iguales) en 12 columnas con calle de 24 px.
   Escritorio: reproductor en las columnas 1 a 8 y título en las 9 a 12 (1 a 7 y 8 a 12 entre 1024 y
   1279); la barra de programas (rótulo, encabezado y carteles) ocupa las 12 columnas. Espaciado en múltiplos de 8: 8, 16, 24, 32, 48.
   Ritmo vertical: cabecera, 16, reproductor, 16, rótulo, 24, carteles, 48, canto rasgado de 8 y 16 hasta la tira. */
.c1-room { isolation: isolate; }
/* Canto rasgado: el mismo gesto de la cabecera de la casa cierra la sala sobre el blanco */
.c1-room::after { content: ""; position: absolute; left: 0; right: 0; top: calc(100% - 1px); z-index: 3; height: 8px; background: var(--room); pointer-events: none; clip-path: polygon(0% 0, 3.12% 0, 6.25% 0, 9.38% 0, 12.50% 0, 15.62% 0, 18.75% 0, 21.88% 0, 25.00% 0, 28.12% 0, 31.25% 0, 34.38% 0, 37.50% 0, 40.62% 0, 43.75% 0, 46.88% 0, 50.00% 0, 53.12% 0, 56.25% 0, 59.38% 0, 62.50% 0, 65.62% 0, 68.75% 0, 71.88% 0, 75.00% 0, 78.12% 0, 81.25% 0, 84.38% 0, 87.50% 0, 90.62% 0, 93.75% 0, 96.88% 0, 100% 0, 100% calc(100% - 2px), 96.88% calc(100% - 2.3px), 93.75% calc(100% - 1.1px), 90.62% calc(100% - 4.6px), 87.50% calc(100% - 0.5px), 84.38% calc(100% - 3.8px), 81.25% calc(100% - 2.6px), 78.12% calc(100% - 0.4px), 75.00% calc(100% - 3.6px), 71.88% calc(100% - 0.3px), 68.75% calc(100% - 3.0px), 65.62% calc(100% - 0.5px), 62.50% calc(100% - 0.6px), 59.38% calc(100% - 3.0px), 56.25% calc(100% - 5.8px), 53.12% calc(100% - 0.9px), 50.00% calc(100% - 1.6px), 46.88% calc(100% - 4.4px), 43.75% calc(100% - 6.6px), 40.62% calc(100% - 4.0px), 37.50% calc(100% - 2.8px), 34.38% calc(100% - 6.8px), 31.25% calc(100% - 0.3px), 28.12% calc(100% - 6.0px), 25.00% calc(100% - 2.0px), 21.88% calc(100% - 1.0px), 18.75% calc(100% - 0.8px), 15.62% calc(100% - 2.2px), 12.50% calc(100% - 5.7px), 9.38% calc(100% - 1.3px), 6.25% calc(100% - 4.1px), 3.12% calc(100% - 4.5px), 0% calc(100% - 3px)); }
.c1-grid { position: relative; z-index: 2; display: grid; grid-template-columns: minmax(0, 1fr); padding-block: 0 var(--space-6); }
.c1-player { margin-inline: calc(-1 * var(--edge)); }
.c1-scrub { display: flex; align-items: center; gap: var(--space-2); margin-top: var(--space-2); min-height: 20px; }
.c1-scrub .cine-bar { flex: 1; }
.c1-bill { display: grid; gap: var(--space-2); margin-top: var(--space-3); }
.c1-cap { gap: var(--space-1); }
/* Luz del propio video: el póster ampliado y muy desenfocado detrás del reproductor, con saturación suave;
   la máscara lo funde con la sala por los cuatro lados (sin manchas duras). Estático. */
.c1-room { overflow-x: clip; }
.c1-glow { grid-row: 1; grid-column: 1 / -1; position: relative; z-index: 0; pointer-events: none; }
.c1-glow::before { content: ""; position: absolute; inset: -14% -6% -24%; background: var(--room) url(../assets/img/js-2.webp) 60% 35% / cover no-repeat;
  filter: blur(56px) saturate(1.15); opacity: .5; transform: scale(1.06);
  -webkit-mask-image: radial-gradient(closest-side, black 45%, transparent 100%); mask-image: radial-gradient(closest-side, black 45%, transparent 100%); }
.c1-player { grid-row: 1; grid-column: 1 / -1; position: relative; z-index: 1; }
.c1-copy { position: relative; display: flex; flex-direction: column; align-items: flex-start; margin-top: var(--space-6); }
.c1-kick { display: flex; align-items: center; gap: var(--space-1); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; color: var(--ink-2); }
.c1-kick::before { content: ""; width: 24px; height: 1px; background: rgba(255, 255, 255, .5); }
.c1-title { margin-top: var(--space-2); font-size: clamp(2.5rem, 1.6rem + 3.6vw, 3.25rem); line-height: 1.02; }
.c1-cr { width: 100%; margin-top: var(--space-3); }
/* Ficha técnica en una sola fila: tres datos con rótulo encima, calles de 24 px */
.c1 .c1-credits { display: grid; grid-template-columns: 1.15fr 1.35fr .7fr; gap: var(--space-3); padding-top: var(--space-2); border-top: 1px solid var(--line); }
.c1-credits dt { font-size: var(--fs-label); }
.c1-act { margin-top: var(--space-4); }
/* Fotos: todas apiladas; solo la activa es visible (fundido de 1,6 s) */
.c1-tira { padding-top: var(--space-4); }
@media (min-width: 1024px) { .c1-tira { padding-top: var(--space-2); } }
@media (max-width: 1023px) {
  /* Móvil y tableta: reproductor, carteles y título; la luz queda discreta detrás del reproductor */
}
@media (max-width: 599px) {
  /* Ficha en móvil: conductor y duración en una fila; la emisión debajo, a todo el ancho */
  .c1 .c1-credits { grid-template-columns: minmax(0, 1fr) auto; row-gap: var(--space-2); }
  .c1-credits > div:nth-child(2) { grid-column: 1 / -1; order: 3; }
}
@media (min-width: 600px) and (max-width: 1023px) {
  .c1-grid { padding-top: var(--space-3); }
  .c1-player { margin-inline: 0; }
  .c1 .c1-rail { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-2); overflow: visible; margin: 0; padding: 0; }
}
@media (min-width: 600px) {
  /* Carteles: bloque con relleno de 12 px; cartel 2:3 de 56 px y título al lado, duración 8 px debajo */
  .c1-card { grid-template-columns: 56px minmax(0, 1fr); align-items: start; gap: var(--space-2); height: 100%; padding: 12px; border: 1px solid var(--line); border-radius: 2px;
    background: rgba(15, 33, 51, .5); transition: background-color var(--dur-fast) var(--ease-out); }
  .c1-card:hover { background: rgba(15, 33, 51, .8); }
}
@media (min-width: 1024px) {
  .c1-grid { grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); align-items: end; padding-block: calc(72px + var(--space-2)) var(--space-6); }
  .c1-player { grid-column: 1 / 9; grid-row: 1; margin: 0; }
  /* En escritorio la luz se derrama a los lados del reproductor sobre la sala; el lado del texto queda oscuro */
  .c1-glow { grid-column: 1 / 9; align-self: stretch; }
  .c1-glow::before { inset: -34% -12% -46% -30%; filter: blur(96px) saturate(1.35); opacity: .95; transform: none;
    -webkit-mask-image: radial-gradient(closest-side, black 55%, transparent 100%); mask-image: radial-gradient(closest-side, black 55%, transparent 100%); }
  /* Barra de programas (rótulo con avance, encabezado y carteles) a todo el ancho de la retícula:
     cierra con el borde derecho del contenedor, igual que la columna de texto */
  .c1-scrub, .c1-bill { grid-column: 1 / 13; }
  .c1-frame { border-radius: 2px; }
  .c1-scrub { grid-row: 2; }
  .c1-bill { grid-row: 3; gap: 12px; }
  /* Columna de título: columnas 9 a 12, apoyada en la base del reproductor; calle total de 48 px */
  .c1-copy { grid-column: 9 / 13; grid-row: 1; align-self: end; margin: 0; padding-left: var(--space-3); }
  .c1-title { font-size: clamp(2.75rem, 1.2rem + 2.4vw, 3.25rem); }
  .c1 .c1-rail { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--grid-gap-lg); }
}
/* Con la barra a todo el ancho, el título del cartel sube a 16 px para equilibrar el bloque */
@media (min-width: 1280px) { .c1-pt { font-size: var(--fs-body); } }
@media (min-width: 1024px) and (max-width: 1279px) {
  .c1-player, .c1-glow { grid-column: 1 / 8; }
  .c1-copy { grid-column: 8 / 13; }
  .c1-card { grid-template-columns: 48px minmax(0, 1fr); }
}
@media (prefers-reduced-motion: no-preference) {
  /* Con el video en marcha, la luz respira muy despacio (solo opacidad, no sigue al video) */
  .c1.is-playing .c1-glow::before { animation: c1-breathe 9s ease-in-out infinite alternate; }
  @keyframes c1-breathe { from { opacity: .75; } to { opacity: 1; } }
}
"""



# ============================================================================ 2 · Scope
def opt2():
    p = "c2"
    bands = '<span class="c2-band c2-band--t" aria-hidden="true"></span><span class="c2-band c2-band--b" aria-hidden="true"></span>'
    inner = f'''<div class="cine-room c2-room hero-stage__player" {PLAYER_ATTRS}>
    <div class="container c2-grid">
      <div class="c2-screen">
        {frame(p, bands + '<div class="c2-barwrap">' + BAR + '</div>' + CONTROLS)}
        <p class="c2-top">{CHIP}<span class="c2-cr"><span class="c2-crl">Con</span> {HOST}</span><span class="c2-cr c2-cr--s">{SCHED}</span><span class="c2-tc"><span class="visually-hidden">Duración: </span>{DUR}</span></p>
        <div class="c2-sub">{title(p)}</div>
      </div>
      {bill(p, "side").replace('<li class="c2-li"', '<li class="c2-li cine-li"')}
      <p class="c2-act cine-in" style="--d:700ms">{button(p)}</p>
    </div>
  </div>'''
    return section(p, inner, "opción cine-2: scope (reproductor con bandas de cine: créditos arriba, título como subtítulo abajo)")


CSS2 = '''
/* ===== 2 · Scope ===== */
/* Bandas: el 16:9 se recorta a 2,39:1; cada banda es el 12,8 % del alto del reproductor */
.c2 { --band: 12.8%; }
.c2-grid { display: flex; flex-direction: column; gap: var(--space-3); padding-block: var(--space-3) var(--space-4); }
.c2-screen { display: contents; }
.c2-frame { order: 1; margin-inline: calc(-1 * var(--edge)); outline: 1px solid rgba(255, 255, 255, .1); outline-offset: -1px; }
.c2-band { position: absolute; left: 0; right: 0; z-index: 2; height: var(--band); background: var(--room); pointer-events: none; }
.c2-band--t { top: 0; transform-origin: 50% 0; }
.c2-band--b { bottom: 0; transform-origin: 50% 100%; }
.c2-barwrap { position: absolute; left: 0; right: 0; bottom: var(--band); z-index: 3; }
.c2 .hero-stage__controls { z-index: 4; right: 10px; bottom: calc(var(--band) + 12px); }
.c2-bill { order: 2; display: grid; gap: 12px; }
.c2-top { order: 3; display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 16px; font-size: var(--fs-meta); line-height: 1.3; color: var(--ink-2); }
.c2-crl { color: var(--ink-2); }
.c2-cr { color: var(--white); }
.c2-cr .c2-crl { margin-right: 2px; }
.c2-cr--s { color: var(--ink-2); }
.c2-tc { font-variant-numeric: tabular-nums; color: var(--ink-2); }
.c2-sub { order: 4; }
.c2-title { font-size: clamp(2.5rem, 1.6rem + 3.6vw, 3.25rem); }
.c2-act { order: 5; }
/* Tablero de funciones: cartel pequeño + título y duración al lado */
.c2-card { grid-template-columns: 1fr; }
/* Móvil y tableta: sin bandas (el video manda a todo el ancho, 16:9); los créditos pasan bajo la cartelera */
@media (max-width: 1023px) {
  .c2 { --band: 0px; }
  .c2-band { display: none; }
}
@media (min-width: 600px) and (max-width: 1023px) { .c2-frame { margin-inline: 0; } }
@media (min-width: 1024px) {
  /* Sala: el reproductor manda a la izquierda; la cartelera es un tablero a la derecha */
  .c2-room { padding-top: 72px; }
  .c2-grid { display: grid; grid-template-columns: minmax(0, 1fr) clamp(260px, 22vw, 316px); grid-template-rows: 1fr auto; grid-template-areas: "screen bill" "screen act";
    column-gap: var(--space-5); row-gap: var(--space-3); padding-block: var(--space-4) var(--space-5); }
  .c2-screen { grid-area: screen; display: block; position: relative; container-type: inline-size; align-self: start; }
  .c2-frame { margin-inline: 0; }
  /* Los créditos ocupan la banda de arriba y el título, como un subtítulo, la de abajo */
  .c2-top { position: absolute; z-index: 5; inset: 0 0 auto; height: 7.2cqi; padding-inline: 2.4cqi; align-items: center; flex-wrap: nowrap; overflow: hidden; }
  .c2-tc { margin-left: auto; }
  .c2-sub { position: absolute; z-index: 5; inset: auto 0 0; height: 7.2cqi; display: flex; align-items: center; justify-content: center; padding-inline: 2cqi; }
  .c2-title { font-size: 4.6cqi; line-height: 1; white-space: nowrap; text-align: center; letter-spacing: -.015em; }
  .c2-bill { grid-area: bill; align-content: start; gap: 0; }
  .c2-bh { padding-bottom: 12px; border-bottom: 1px solid var(--line); }
  .c2 .c2-rail { display: grid; }
  .c2-li { border-bottom: 1px solid var(--line); }
  .c2-card { grid-template-columns: clamp(64px, 5.4vw, 80px) minmax(0, 1fr); align-items: center; gap: 14px; padding-block: 12px; }
  .c2-cap { gap: 6px; }
  .c2-act { grid-area: act; }
  .c2-act .cine-btn { width: 100%; justify-content: center; }
}
@media (min-width: 1024px) and (max-width: 1279px) { .c2-cr--s { display: none; } }
@media (prefers-reduced-motion: no-preference) {
  /* Las bandas se cierran sobre la imagen al cargar (16:9 a 2,39:1) */
  .c2-band { animation: c2-band 1.1s cubic-bezier(.6, 0, .2, 1) both; animation-delay: .25s; }
  @keyframes c2-band { from { transform: scaleY(0); } }
  .c2-top { animation: cine-in .8s cubic-bezier(.2, .8, .2, 1) both; animation-delay: .9s; }
}
'''


# ============================================================================ 3 · Festival
def opt3():
    p = "c3"
    sheet = credits(p, [("Programa", SHOW), ("Conduce", HOST), ("Emisión", SCHED), ("Duración", DUR), ("Desde", "Barranquilla")])
    inner = f'''<div class="cine-room c3-room hero-stage__player" {PLAYER_ATTRS}>
    <div class="container c3-grid">
      <div class="c3-text">
        <p class="c3-kick cine-in" style="--d:40ms">{CHIP}</p>
        {title(p)}
        <div class="cine-in" style="--d:620ms">{sheet}</div>
        <p class="c3-act cine-in" style="--d:720ms">{button(p, light=False)}</p>
      </div>
      <div class="c3-player">
        {frame(p, extra=" cine-cover")}
        <div class="c3-pbar">{BAR}{CONTROLS}</div>
      </div>
      {bill(p, "below").replace('<li class="c3-li"', '<li class="c3-li cine-li"')}
    </div>
  </div>'''
    return section(p, inner, "opción cine-3: festival (ficha técnica en columna, pantalla 21:9 con barra de reproductor y carteles de catálogo)")


CSS3 = '''
/* ===== 3 · Festival ===== */
.c3-grid { display: flex; flex-direction: column; gap: var(--space-3); padding-block: var(--space-3) var(--space-4); }
.c3-player { order: 1; margin-inline: calc(-1 * var(--edge)); }
.c3-frame { aspect-ratio: 16 / 9; }
.c3 .c3-frame { aspect-ratio: 16 / 9; }
.c3-pbar { display: flex; align-items: center; gap: 12px; min-height: 40px; padding: 10px var(--edge) 0; }
.c3-pbar .cine-bar { flex: 1; }
.c3 .hero-stage__controls { position: static; }
.c3-bill { order: 2; display: grid; gap: 12px; }
.c3-text { order: 3; display: flex; flex-direction: column; align-items: flex-start; gap: 18px; }
.c3-kick { display: flex; }
.c3-title { font-size: clamp(2.5rem, 1.6rem + 3.6vw, 3.25rem); }
/* Ficha técnica en tabla: rótulo a la izquierda, dato a la derecha, filetes finos */
.c3-text > div { width: 100%; max-width: 520px; }
.c3-credits { display: grid; gap: 0; width: 100%; border-top: 1px solid var(--line); }
.c3-credits > div { grid-template-columns: 7.5em minmax(0, 1fr); gap: 12px; padding-block: 9px; border-bottom: 1px solid var(--line); }
.c3-act { margin-top: 2px; }
@media (min-width: 600px) and (max-width: 1023px) { .c3-player { margin-inline: 0; } .c3-pbar { padding-inline: 0; } }
@media (min-width: 1024px) {
  .c3-grid { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 8fr); grid-template-rows: auto 1fr; grid-template-areas: "text player" "text bill";
    column-gap: clamp(40px, 4.4vw, 72px); row-gap: var(--space-3); padding-block: var(--space-4) var(--space-5); }
  .c3-text { grid-area: text; gap: 22px; padding-top: 4px; }
  .c3-title { font-size: clamp(3.25rem, 1rem + 3.6vw, 4.75rem); line-height: .92; }
  .c3-player { grid-area: player; margin-inline: 0; }
  .c3 .c3-frame { aspect-ratio: 21 / 9; }
  .c3-pbar { padding: 12px 0 0; }
  .c3-bill { grid-area: bill; align-content: start; }
  .c3 .c3-rail { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-3); }
  .c3-card { grid-template-columns: clamp(84px, 7.6vw, 116px) minmax(0, 1fr); align-items: start; gap: 14px; }
  .c3-cap { padding-top: 2px; gap: 6px; }
  .c3-bh { padding-bottom: 10px; border-bottom: 1px solid var(--line); }
}
'''


# ============================================================================ 4 · Tráiler
def opt4():
    p = "c4"
    inner = f'''<div class="cine-room c4-room hero-stage__player" {PLAYER_ATTRS}>
    <div class="container c4-grid">
      <div class="c4-screen">
        {frame(p, '<span class="c4-scrim" aria-hidden="true"></span>' + CONTROLS, " cine-cover")}
        <div class="c4-scrub">{CHIP}{BAR}<span class="c4-tc"><span class="visually-hidden">Duración: </span>{DUR}</span></div>
        <div class="c4-tcard">
          {title(p)}
          <p class="c4-billing cine-in" style="--d:640ms"><span><span class="c4-bl">Conduce</span> {HOST}</span><span class="c4-sep" aria-hidden="true"></span><span>{SCHED}</span></p>
        </div>
        <p class="c4-act">{button(p)}</p>
      </div>
      {bill(p, "side").replace('<li class="c4-li"', '<li class="c4-li cine-li"')}
    </div>
  </div>'''
    return section(p, inner, "opción cine-4: tráiler (pantalla centrada, título de película en el tercio inferior, línea de tiempo y programas de mano)")


CSS4 = '''
/* ===== 4 · Tráiler ===== */
.c4-grid { display: flex; flex-direction: column; gap: var(--space-3); padding-block: var(--space-3) var(--space-4); }
.c4-screen { display: contents; }
.c4-frame { order: 1; margin-inline: calc(-1 * var(--edge)); }
.c4 .c4-frame { aspect-ratio: 16 / 9; }
.c4-scrim { display: none; }
.c4-scrub { order: 2; display: flex; align-items: center; gap: 14px; margin-top: -12px; }
.c4-scrub .cine-bar { flex: 1; }
.c4-tc { font-size: var(--fs-meta); color: var(--ink-2); font-variant-numeric: tabular-nums; }
.c4-bill { order: 3; display: grid; gap: 12px; }
.c4-tcard { order: 4; display: grid; gap: 14px; }
.c4-act { order: 5; }
.c4-title { font-size: clamp(2.5rem, 1.6rem + 3.6vw, 3.25rem); }
.c4-billing { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 14px; font-size: var(--fs-meta); line-height: 1.35; color: var(--white); }
.c4-bl { color: var(--ink-2); }
.c4-sep { width: 4px; height: 4px; background: var(--brand-300); }
@media (max-width: 599px) { .c4-sep { display: none; } .c4-billing { flex-direction: column; align-items: flex-start; } }
@media (min-width: 600px) and (max-width: 1023px) { .c4-frame { margin-inline: 0; } }
@media (min-width: 1024px) {
  /* Sala: pantalla 21:9 centrada; su ancho se ajusta para que entren título, línea de tiempo y programas de mano */
  .c4-grid { display: grid; justify-items: center; gap: 0; padding-block: var(--space-3) var(--space-4); }
  .c4-grid { --sw: min(100%, calc((100svh - 108px - 350px) * 21 / 9), 1220px); }
  .c4-screen { display: block; position: relative; width: var(--sw); container-type: inline-size; }
  .c4-frame { margin-inline: 0; }
  .c4 .c4-frame { aspect-ratio: 21 / 9; }
  .c4 .c4-frame .play { top: 32%; }
  .c4-scrim { display: block; position: absolute; inset: 0; z-index: 1; pointer-events: none;
    background: linear-gradient(to top, rgba(15, 33, 51, .95) 0%, rgba(15, 33, 51, .86) 30%, rgba(15, 33, 51, .5) 56%, rgba(15, 33, 51, 0) 76%); }
  .c4 .hero-stage__controls { z-index: 4; top: 14px; right: 14px; bottom: auto; }
  /* Título de película centrado en el tercio inferior de la pantalla */
  .c4-tcard { position: absolute; z-index: 3; inset: auto 0 calc(62px + 3.4cqi); justify-items: center; gap: 14px; padding-inline: 6%; text-align: center; pointer-events: none; }
  .c4-tcard > * { pointer-events: auto; }
  .c4-title { font-size: clamp(2.25rem, 5.6cqi, 4.25rem); max-width: 18ch; }
  .c4-billing { justify-content: center; }
  /* La línea de tiempo deja sitio al botón, que se alinea con ella a la derecha */
  .c4-scrub { min-height: 48px; margin-top: 14px; padding-right: 212px; }
  .c4-act { position: absolute; right: 0; bottom: 0; }
  .c4-bill { order: 0; width: var(--sw); margin-top: var(--space-4); grid-template-columns: auto minmax(0, 1fr); align-items: start; column-gap: var(--space-5); }
  .c4-bh { flex-direction: column; align-items: flex-start; gap: 6px; }
  .c4 .c4-rail { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-3); }
  .c4-card { grid-template-columns: clamp(60px, 5vw, 72px) minmax(0, 1fr); align-items: start; gap: 12px; }
}
@media (min-width: 1024px) and (max-width: 1279px) { .c4-bill { grid-template-columns: minmax(0, 1fr); row-gap: 12px; } .c4-bh { flex-direction: row; align-items: baseline; justify-content: space-between; } }
'''


# ============================================================================ Cabeceras
def header_markup(n):
    h = HEADER.replace('<header class="site-header" data-header>', f'<header class="site-header ch{n}" data-header>', 1)
    assert f"ch{n}" in h
    if n == 3:
        # Caja de búsqueda con palabra visible y atajo (el texto va oculto al lector: el campo ya dice «Buscar»)
        pass
    return h


def X(p, css):
    """Prefijo con peso de id: :is(.chN, #chN-x) gana a las reglas de clase de components.css."""
    return css.replace("§", f":is(.{p}, #{p}-x)")


HDR_COMMON = '''
/* ---- Cabecera de sala: base común sobre azul muy oscuro (brand-900) ---- */
§ .masthead { background: var(--brand-900); }
§ .masthead::after { content: none; }
§ :is(.search-trigger, .menu-toggle, .header-search__back, .primary-nav__link, .masthead__logo):focus-visible { outline: 2px solid var(--white); outline-offset: 2px; }
/* Partido en curso: cuadrado azul que late en lugar del punto rojo (el lector oye «partido en vivo») */
§ .live-dot { width: 7px; height: 7px; border-radius: 0; background: var(--brand-300); box-shadow: none; }
@media (prefers-reduced-motion: no-preference) {
  § .live-dot { animation: ch-beat 1.6s ease-in-out infinite; }
  @keyframes ch-beat { 50% { opacity: .3; } }
}
@media (min-width: 1024px) {
  § .primary-nav__link { color: rgba(255, 255, 255, .86); }
  § .primary-nav__link:hover, § .primary-nav__item.is-open > .primary-nav__link { color: var(--white); }
}
'''

HDR = {}

# ---------------------------------------------------------------- 1 · Flotante (transparente sobre el video)
HDR[1] = ("Flotante", '''
/* ===== Cabecera 1 · Flotante: transparente sobre el video; sólida al bajar ===== */
§ .masthead { isolation: isolate; }
/* Capa sólida (aparece con opacidad) y velo superior de legibilidad sobre el video */
§ .masthead::before { content: ""; position: absolute; inset: 0; z-index: -1; background: var(--brand-900); border-bottom: 1px solid rgba(255, 255, 255, .1); opacity: 1;
  transition: opacity var(--dur-base) var(--ease-out); pointer-events: none; }
@media (min-width: 1024px) {
  § .masthead { background: transparent; }
  § .masthead::before { opacity: 0; }
  § .masthead::after { content: ""; position: absolute; inset: 0 0 auto; height: calc(100% + 64px); z-index: -2; clip-path: none;
    background: linear-gradient(to bottom, rgba(15, 33, 51, .86) 0%, rgba(15, 33, 51, .5) 55%, rgba(15, 33, 51, 0) 100%); transition: opacity var(--dur-base) var(--ease-out); pointer-events: none; }
  §.is-compact .masthead::before, § .masthead:has(.is-open)::before, § .masthead.is-searching::before { opacity: 1; }
  §.is-compact .masthead::after { opacity: 0; }
  § ~ .site-main { padding-top: 0; }
  /* Activo: palabra blanca con subrayado azul claro; hover: subrayado tenue */
  § .primary-nav__link::before { content: none; }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--white); }
  § .primary-nav__link .nav-label { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 8px; text-decoration-color: transparent; transition: text-decoration-color var(--dur-fast) var(--ease-out); }
  § .primary-nav__link:hover .nav-label, § .primary-nav__item.is-open > .primary-nav__link .nav-label { text-decoration-color: rgba(255, 255, 255, .5); }
  § .primary-nav__link[aria-current] .nav-label { text-decoration-color: var(--brand-300); }
}
''')

# ---------------------------------------------------------------- 2 · Esmerilada (translúcida con desenfoque)
HDR[2] = ("Esmerilada", '''
/* ===== Cabecera 2 · Esmerilada: vidrio azul translúcido sobre la sala; secciones al centro ===== */
§ .masthead { background: rgba(15, 33, 51, .66); -webkit-backdrop-filter: blur(18px) saturate(1.4); backdrop-filter: blur(18px) saturate(1.4); border-bottom: 1px solid rgba(255, 255, 255, .12); }
§.is-compact .masthead { background: rgba(15, 33, 51, .9); }
/* Con la hoja del menú o un panel abierto, el vidrio se vuelve sólido */
§:has(.menu-sheet:not([hidden])) .masthead, § .masthead:has(.is-open) { background: var(--brand-900); }
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) { § .masthead { background: var(--brand-900); } }
@media (min-width: 1024px) {
  § ~ .site-main { padding-top: 0; }
  § .primary-nav { margin-inline: auto; }
  § .masthead__logo { min-width: 200px; }
  § .masthead__tools { min-width: 200px; justify-content: flex-end; }
  /* Activo: la tira blanca irregular de la casa (la del titular, invertida) */
  § .primary-nav__link[aria-current], § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--brand-900); }
}
@media (min-width: 1024px) and (hover: hover) and (pointer: fine) { § .primary-nav__link[aria-current]:hover { color: var(--brand-900); } }
@media (min-width: 1024px) and (max-width: 1279px) { § .masthead__logo, § .masthead__tools { min-width: 0; } § .primary-nav__link { padding-inline: 10px; } § .header-search { width: 150px; } }
''')

# ---------------------------------------------------------------- 3 · Filete (sólida, cuadrado de «estás aquí»)
HDR[3] = ("Filete", '''
/* ===== Cabecera 3 · Filete: sólida, del color de la sala, filete fino y cuadrado azul de «estás aquí» ===== */
§ .masthead { border-bottom: 1px solid rgba(255, 255, 255, .14); }
@media (min-width: 1024px) {
  § .primary-nav { margin-left: 28px; margin-right: auto; }
  § .primary-nav::before { content: ""; align-self: center; width: 1px; height: 24px; margin-right: 14px; background: rgba(255, 255, 255, .22); }
  § .primary-nav__link::before { content: none; }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--white); }
  § .primary-nav__link::after { content: ""; position: absolute; left: 50%; bottom: calc(50% - 20px); width: 6px; height: 6px; translate: -50% 0; background: var(--brand-300); opacity: 0; scale: .4;
    transition: opacity var(--dur-fast) var(--ease-out), scale var(--dur-fast) var(--ease-out); }
  § .primary-nav__link:hover::after, § .primary-nav__item.is-open > .primary-nav__link::after { opacity: .55; scale: 1; }
  § .primary-nav__link[aria-current]::after { opacity: 1; scale: 1; }
  §.is-compact .primary-nav__link::after { bottom: calc(50% - 16px); }
  /* Buscador en caja de canto recto, con atajo «/» */
  § .header-search { width: 230px; }
  § .header-search__field { height: 40px; padding: 0 8px 0 12px; border: 1px solid rgba(255, 255, 255, .3); border-radius: var(--radius-ctrl); background: rgba(255, 255, 255, .04); }
  § .header-search__field:focus-within { border-color: var(--white); }
  § .header-search__hint { border-radius: 2px; }
}
@media (min-width: 1024px) and (max-width: 1279px) { § .primary-nav { margin-left: 14px; } § .header-search { width: 160px; } }
''')

# ---------------------------------------------------------------- 4 · Marquesina (dos pisos, logo al centro)
HDR[4] = ("Marquesina", '''
/* ===== Cabecera 4 · Marquesina: logo al centro y secciones debajo; al bajar se recoge en una fila ===== */
@media (min-width: 1024px) {
  § { --row1: 64px; --row2: 44px; --logo-h-lg: 38px; }
  § ~ .site-main { padding-top: calc(64px + 44px); }
  § .masthead__inner { display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); grid-template-rows: var(--row1) var(--row2);
    grid-template-areas: ". logo tools" "nav nav nav"; height: auto; }
  § .masthead__logo { grid-area: logo; justify-self: center; }
  § .masthead__tools { grid-area: tools; justify-self: end; }
  § .primary-nav { grid-area: nav; justify-content: center; margin: 0; border-top: 1px solid rgba(255, 255, 255, .12); }
  § .primary-nav__link { padding-inline: 16px; }
  § .primary-nav__link::before { content: none; }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--white); }
  /* Activo: barra azul clara de 2 px en el canto inferior; hover: la misma, tenue */
  § .primary-nav__link::after { content: ""; position: absolute; left: 16px; right: 16px; bottom: 0; height: 2px; background: var(--brand-300); opacity: 0; transform: scaleX(.3);
    transition: opacity var(--dur-fast) var(--ease-out), transform var(--dur-base) var(--ease-out); }
  § .primary-nav__link:hover::after, § .primary-nav__item.is-open > .primary-nav__link::after { opacity: .5; transform: none; }
  § .primary-nav__link[aria-current]::after { opacity: 1; transform: none; }
  § .masthead { border-bottom: 1px solid rgba(255, 255, 255, .12); }
  /* Recogida: una sola fila con el logo a la izquierda */
  §.is-compact { --logo-h-lg: 26px; }
  §.is-compact .masthead__inner { grid-template-columns: auto minmax(0, 1fr) auto; grid-template-rows: var(--bar-h); grid-template-areas: "logo nav tools"; }
  §.is-compact .masthead__logo { justify-self: start; }
  §.is-compact .primary-nav { border-top: 0; }
}
@media (min-width: 1024px) and (max-width: 1279px) { § .primary-nav__link { padding-inline: 12px; } § .primary-nav__link::after { left: 12px; right: 12px; } }
''')


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


# ---------------------------------------------------------------- comprobaciones de las reglas del proyecto
def check(name, page, body, css):
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en {name}"
    assert not re.search(r"[—–]", body + css), f"raya en el código de {name}"
    own = body.replace(TIRA, "")
    for bad in ("uppercase", "small-caps", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "font-weight: bold",
                "fw-bold", "fw-black", "fw-semibold", "box-shadow: 0", "box-shadow: v", "En vivo", "<em", "<i>", "<b>", "<strong", "--junior-", "color-live",
                "La mesa analiza", "grayscale", "sepia", "mix-blend", "filter: ", "#000"):
        assert bad not in own + re.sub(r"filter: blur\(\d+px\) saturate\([\d.]+\)( brightness\([\d.]+\))?", "", css.replace("backdrop-filter: ", "")), f"«{bad}» en {name}"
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
    thumbs = {a["img"] for a in ANT}
    seen = {}
    for src in re.findall(r'<img[^>]+src="([^"]+)"', main):
        nm = src.rsplit("/", 1)[-1]
        if nm.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[nm] = seen.get(nm, 0) + 1
    for nm, c in seen.items():
        assert c == 1 or nm in thumbs, f"la foto {nm} sale {c} veces en {name}"
    assert seen.get("js-2.webp") == 1
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        assert f'id="i-{nm}"' in page, f"icono {nm} sin símbolo en {name}"
    assert "data-menu" in page and 'class="menu-sheet' in page, f"falta la hoja del menú en {name}"
    if name.startswith("cine-1"):
        # Fondo: la luz del propio video (el póster js-2 como fondo CSS desenfocado), sin pase de fotos ni controles
        for bad in ("c1-slide", "c1-bg", "data-c1", "c1-seg", "c1-spause", "Pausar las imágenes", "<script>"):
            assert bad not in body + css, f"«{bad}» en {name}: el fondo es estático y sin JS"
        if name == "cine-1-blanco":
            # Variante blanca: sin luz del video ni degradados; cabecera azul de la Home tal cual
            for bad in ("c1-glow", "js-2.webp)", "brand-50) 100%", "c1-breathe", "ch1", "ch5"):
                assert bad not in body + css, f"«{bad}» en {name}"
            assert HEADER in page, f"la cabecera de {name} no es la de la Home"
        else:
            assert 'class="c1-glow" aria-hidden="true"' in body and "url(../assets/img/js-2.webp)" in css


OPTS = {
    1: ("Estreno", opt1, CSS1),
    2: ("Scope", opt2, CSS2),
    3: ("Festival", opt3, CSS3),
    4: ("Tráiler", opt4, CSS4),
}


# ============================================================================ 1c · Estreno, versión clara
# Misma diagramación que cine-1 sobre papel claro: el reproductor es el único bloque oscuro y manda.
# Se construye con «1c» (python3 ... gen_cine_opciones.py 1c) y sale en cine-1-claro.html.
CSS1C = """
/* ===== 1c · Estreno claro: papel blanco que baja a brand-50, texto en gray-900 y brand-600 ===== */
.c1c { --room: var(--white); --ink-2: var(--gray-600); --line: var(--gray-200); }
.c1c .cine-room { color: var(--gray-900); background: linear-gradient(to bottom, var(--white) 0%, var(--white) 30%, var(--brand-50) 100%); }
.c1c .cine-room :where(a, button):focus-visible { outline-color: var(--color-focus); }
.c1c .cine-title { color: var(--gray-900); }
.c1c .cine-title a:hover .hs-w:not(.hs-key) > span { text-decoration-color: var(--brand-600); }
.c1c .c1-kick { color: var(--gray-600); }
.c1c .c1-kick::before { background: var(--gray-400); }
.c1c .cine-credits dd { color: var(--gray-900); }
.c1c .cine-chip, .c1c .hero-stage__chip--live { color: var(--gray-900); }
.c1c .cine-chip::before { background: var(--brand-600); }
.c1c .cine-bar { background: var(--gray-200); }
.c1c .cine-bar > span { background: var(--brand-600); }
.c1c .cine-all { color: var(--brand-600); }
.c1c .cine-card:focus-visible .cine-pst { outline-color: var(--color-focus); }
.c1c .cine-card:hover .cine-pt { text-decoration-color: var(--brand-600); }
/* Cierre limpio hacia la tira: el papel baja a brand-50 y termina en un filete gris de 1 px (sin canto rasgado) */
.c1c .c1-room::after { content: none; }
.c1c .c1-room { border-bottom: 1px solid var(--gray-200); }
/* Luz del propio video en claro: el mismo póster, más luminoso y con opacidad baja, como luz cálida */
.c1c .c1-glow::before { background-color: transparent; filter: blur(56px) saturate(1.3) brightness(1.35); opacity: .22; }
@media (min-width: 600px) {
  .c1c .c1-card { background: var(--white); border-color: var(--gray-200); }
  .c1c .c1-card:hover { background: var(--gray-50); }
}
@media (min-width: 1024px) {
  .c1c .c1-glow::before { filter: blur(96px) saturate(1.4) brightness(1.3); opacity: .34; }
}
@media (prefers-reduced-motion: no-preference) {
  .c1c.is-playing .c1-glow::before { animation-name: c1c-breathe; }
  @keyframes c1c-breathe { from { opacity: .26; } to { opacity: .4; } }
}
"""

# Cabecera clara y transparente sobre el hero claro; sólida (blanca con filete) al bajar
HDR_LIGHT = ("Flotante clara", """
/* ===== Cabecera clara flotante: logo en color, enlaces en gray-900, activo subrayado en azul ===== */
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
  § .live-dot { animation: ch-beat 1.6s ease-in-out infinite; }
  @keyframes ch-beat { 50% { opacity: .3; } }
}
@media (hover: hover) and (pointer: fine) {
  § .search-trigger:hover, § .header-search__back:hover, § .menu-toggle:hover { background: var(--gray-100); color: var(--gray-900); }
}
@media (max-width: 1023.98px) {
  § .masthead.is-searching .header-search__field { padding-inline: 12px; border: 1px solid var(--gray-400); border-radius: 2px; background: var(--white); }
}
@media (min-width: 1024px) {
  /* Transparente sobre el papel del hero, con velo blanco arriba; al bajar, blanca y con filete */
  § .masthead { background: transparent; border-bottom-color: transparent; transition: border-color var(--dur-base) var(--ease-out); }
  § .masthead::before { content: ""; position: absolute; inset: 0; z-index: -1; background: var(--white); opacity: 0; transition: opacity var(--dur-base) var(--ease-out); pointer-events: none; }
  §.is-compact .masthead, § .masthead:has(.is-open), § .masthead.is-searching { border-bottom-color: var(--gray-200); }
  §.is-compact .masthead::before, § .masthead:has(.is-open)::before, § .masthead.is-searching::before { opacity: 1; }
  § ~ .site-main { padding-top: 0; }
  § .primary-nav__link, § .primary-nav__link:hover, § .primary-nav__item.is-open > .primary-nav__link,
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { background: transparent; color: var(--gray-900); }
  § .primary-nav__link::before { content: none; }
  § .primary-nav__link .nav-label { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 8px; text-decoration-color: transparent; transition: text-decoration-color var(--dur-fast) var(--ease-out); }
  § .primary-nav__link:hover .nav-label, § .primary-nav__item.is-open > .primary-nav__link .nav-label { text-decoration-color: var(--gray-400); }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover { color: var(--brand-600); }
  § .primary-nav__link[aria-current] .nav-label { text-decoration-color: var(--brand-600); }
}
""")
COLOR_LOGO = ('src="../../assets/img/LogoHablaDeportes.webp" alt="Habla Deportes, ir a la portada" width="1600" height="545"')


def build_light():
    name = "cine-1-claro"
    p = "ch5"
    css = COMMON + CSS1 + CSS1C + X(p, HDR_LIGHT[1])
    body = opt1()
    body = body.replace('<section class="hero-stage cine c1"', '<section class="hero-stage cine c1 c1c"', 1)
    body = body.replace("cine-btn--light", "btn--primary cine-btn--brand")
    body = body.replace("opción cine-1: estreno (", "opción cine-1 claro: estreno sobre papel claro (", 1)
    assert "c1 c1c" in body and "cine-btn--brand" in body
    hdr = HEADER.replace('<header class="site-header" data-header>', f'<header class="site-header {p}" data-header>', 1)
    hdr, k = re.subn(r'src="assets/img/logo-habla-blanco\.webp" alt="Habla Deportes, ir a la portada" width="800" height="272"', COLOR_LOGO, hdr, count=1)
    assert k == 1, "no encontré el logo de la cabecera"
    page = SRC[:m1] + body + SRC[end:]
    page = page.replace(HEADER, hdr, 1)
    check(name, page, body, css)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", "<title>Portada cinema, opción 1 en claro: estreno (cabecera flotante clara) (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace('<meta name="theme-color" content="#294D6E">', '<meta name="theme-color" content="#FFFFFF">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / f"{name}.html").write_text(page, encoding="utf-8")
    print("ok", f"{name}.html")



# ============================================================================ 1b · Estreno sobre blanco liso
# Parte de la versión clara: blanco puro sin luz del video ni degradados, la columna de texto arranca en
# el borde superior del reproductor y la cabecera es la azul de la Home real (mismo marcado y CSS, fija y
# sólida). Se construye con «1b» y sale en cine-1-blanco.html.
CSS1B = """
/* ===== 1b · Estreno sobre blanco liso, cabecera azul de la Home ===== */
.c1b .cine-room { background: var(--white); }
/* La cabecera de la Home es fija y sólida: el hero arranca debajo con 24 px de aire */
.c1b .c1-grid { padding-top: var(--space-3); }
/* Punto «partido en vivo» del menú: cuadrado azul que late (como en las demás variantes cinema) */
.site-header .live-dot { width: 7px; height: 7px; border-radius: 0; background: var(--brand-300); box-shadow: none; }
@media (prefers-reduced-motion: no-preference) {
  .site-header .live-dot { animation: c1b-beat 1.6s ease-in-out infinite; }
  @keyframes c1b-beat { 50% { opacity: .3; } }
}
/* Sobre blanco liso el cierre es la propia regla negra de la tira: sin filete propio */
.c1b .c1-room { border-bottom: 0; }
@media (min-width: 1024px) {
  .c1b .c1-tira { padding-top: var(--space-1); }
  /* Columna de texto alineada arriba con el reproductor y repartida en su alto: titular mayor, ficha
     técnica en filas (rótulo a la izquierda, dato a la derecha) y el botón apoyado en la base */
  .c1b .c1-copy { align-self: stretch; }
  .c1b .c1-title { font-size: clamp(3rem, .9rem + 3.2vw, 4.25rem); line-height: 1; }
  .c1b .c1-credits { grid-template-columns: minmax(0, 1fr); gap: 0; padding-top: 0; }
  .c1b .c1-credits > div { grid-template-columns: 6.5em minmax(0, 1fr); gap: var(--space-2); padding-block: 10px; border-bottom: 1px solid var(--line); }
  .c1b .c1-credits dt { font-size: var(--fs-meta); }
  .c1b .c1-act { margin-top: auto; padding-top: var(--space-4); }
  .c1b .c1-grid { align-items: start; }
}
/* 1024 a 1279: la columna es más baja que el reproductor solo si la ficha vuelve a una fila */
@media (min-width: 1024px) and (max-width: 1279px) {
  .c1b .c1-credits { grid-template-columns: 1.15fr 1.35fr .7fr; gap: var(--space-2); padding-top: var(--space-2); }
  .c1b .c1-credits > div { grid-template-columns: minmax(0, 1fr); gap: 2px; padding-block: 0; border-bottom: 0; }
  .c1b .c1-credits dt { font-size: var(--fs-label); }
  .c1b .c1-act { padding-top: var(--space-3); }
}
"""


def strip_glow(css):
    """Quita la capa de luz del video y su movimiento (variante blanca)."""
    css = css.replace(".c1-player, .c1-glow {", ".c1-player {")
    css = re.sub(r"/\*[^*]*(?:Luz del propio video|luz se derrama|la luz respira)[^*]*\*/\s*", "", css)
    css = re.sub(r"[^{}]*c1-glow[^{}]*\{[^{}]*\}\s*", "", css)
    css = re.sub(r"@keyframes c1c?-breathe \{[^{}]*\{[^{}]*\}[^{}]*\{[^{}]*\}\s*\}\s*", "", css)
    css = re.sub(r"@media[^{]*\{\s*\}\s*", "", css)
    css = css.replace("background: linear-gradient(to bottom, var(--white) 0%, var(--white) 30%, var(--brand-50) 100%); ", "")
    return css


def build_blank():
    name = "cine-1-blanco"
    css = strip_glow(COMMON + CSS1 + CSS1C) + CSS1B
    body = opt1()
    body = body.replace('      <div class="c1-glow" aria-hidden="true"></div>\n', "", 1)
    body = body.replace('<section class="hero-stage cine c1"', '<section class="hero-stage cine c1 c1c c1b"', 1)
    body = body.replace("cine-btn--light", "btn--primary cine-btn--brand")
    body = body.replace("opción cine-1: estreno (luz del propio video detrás del reproductor, ", "opción cine-1 blanco: estreno sobre blanco liso (", 1)
    assert "c1 c1c c1b" in body and "cine-btn--brand" in body and "c1-glow" not in body
    page = SRC[:m1] + body + SRC[end:]
    check(name, page, body, css)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", "<title>Portada cinema, opción 1 sobre blanco (cabecera de la Home) (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / f"{name}.html").write_text(page, encoding="utf-8")
    print("ok", f"{name}.html")


import sys
ARGS = sys.argv[1:]
ONLY = {int(a) for a in ARGS if a.isdigit()} or (set() if ARGS else set(OPTS))
if not ARGS or "1c" in ARGS:
    build_light()
if not ARGS or "1b" in ARGS:
    build_blank()
PAGE_JS = {}
for n, (nm, fn, hcss) in OPTS.items():
    if n not in ONLY:
        continue
    p = f"ch{n}"
    css = COMMON + hcss + X(p, HDR_COMMON) + X(p, HDR[n][1])
    body = fn()
    page = SRC[:m1] + body + SRC[end:]
    page = page.replace(HEADER, header_markup(n), 1)
    check(f"cine-{n}", page, body, css)
    page = fix_paths(page)
    ttl = f"Portada cinema, opción {n}: {nm.lower()} (cabecera {HDR[n][0].lower()})"
    page = re.sub(r"<title>.*?</title>", f"<title>{ttl} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace('<meta name="theme-color" content="#294D6E">', '<meta name="theme-color" content="#0F2133">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    if n in PAGE_JS:
        page = page.replace("</body>", PAGE_JS[n] + "\n</body>", 1)
    (OUT / f"cine-{n}.html").write_text(page, encoding="utf-8")
    print("ok", f"cine-{n}.html")
