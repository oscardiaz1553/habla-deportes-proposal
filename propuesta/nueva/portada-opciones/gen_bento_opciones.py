#!/usr/bin/env python3
"""Hero «Escaleta en bento» (dirección 2 del moodboard): html/nueva/opciones/bento-1.html (la Home completa).

La portada como la escaleta del programa: una card grande con el video del último programa y, alrededor, cards
azul suave (--card-soft) con el titular, la escaleta del día, quién está en el estudio, el programa en vivo y el
próximo programa. El paquete gráfico del directo (marino #09233C, azul #1B5A83, celeste #2B94CE, rejilla de
puntos, círculos, diagonales blancas, recuadro del nombre) entra como acento dentro de las cards, en planos.

Video: pantalla exactamente 16:9 con el iframe al 100 % (sin el agrandado de .tt-cover); controles en la franja
bajo la imagen; no se oculta texto al reproducir. Ganchos de main.js §8 intactos (póster y controles hijos
directos del marco). El estado al aire usa .only-aire / .only-fuera, que main.js §7 ya conmuta.

Contenido: todo sale de la Home (módulo del programa M4 y menú): titular, conductor, duración, horario, días,
escaleta «Así va cada mañana», próximo programa, «Video y chat mientras está al aire» y el rol del conductor. La
Home no trae invitado del día: la card «En el estudio» presenta al conductor con el recuadro de nombre del
directo. Escaleta y próximo programa llevan la misma nota de dato de ejemplo que la Home.

No toca la Home, nueva-src, los CSS compartidos ni main.js: estilos en un <style> propio.
Uso: python3 propuesta/nueva/portada-opciones/gen_bento_opciones.py [--tabla]"""
import random
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOTAL = HERE / "gen_total_opciones.py"
_src = TOTAL.read_text(encoding="utf-8")
T = {"__file__": str(TOTAL), "__name__": "gen_total_defs"}
exec(compile(_src[:_src.index("\nARGS = sys.argv")], str(TOTAL), "exec"), T)  # solo definiciones
ROOT, OUT, fix_paths = T["ROOT"], T["OUT"], T["fix_paths"]
TITLE, HOST, DUR = T["TITLE"], T["HOST"], T["DUR"]
SRC = (ROOT / "index.html").read_text(encoding="utf-8")


def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


# ============================================================================ datos tomados de la Home
H0 = SRC.index("<!-- M1 · Hero")
H1 = SRC.index('\n<div class="container home">')
HERO_OLD = SRC[H0:H1]
_p0 = HERO_OLD.index('<a class="hero-stage__poster"')
POSTER = HERO_OLD[_p0:HERO_OLD.index("</a>", _p0) + 4].replace('class="hero-stage__poster"', 'class="hero-stage__poster bn-poster"')
_c0 = HERO_OLD.index('<div class="hero-stage__controls')
CONTROLS = HERO_OLD[_c0:HERO_OLD.index("</button></div>", HERO_OLD.index("data-hero-pause", _c0)) + len("</button></div>")]
CONTROLS = CONTROLS.replace('class="hero-stage__controls tt-ctl"', 'class="hero-stage__controls bn-ctl"')
_tw = HERO_OLD.index('<div class="container tt-tira t1-tira" id="t1-next">')
TIRA_WRAP = HERO_OLD[_tw:HERO_OLD.rindex("</section>")].rstrip()
PLAYER_ATTRS = 'data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA"'
assert PLAYER_ATTRS in HERO_OLD


def home_text(pattern):
    """Toma un texto de la Home generada; falla si ya no está (así el hero no inventa contenido)."""
    m = re.search(pattern, SRC, flags=re.S)
    assert m, f"no encontré en la Home: {pattern}"
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(1))).strip()


SHOW = home_text(r'class="pgm-h2"[^>]*>(.*?)</h2>') if 'class="pgm-h2"' in SRC else "El show de las mañanas"
assert "El show de las mañanas" in SRC
SCHED_LONG = "De lunes a viernes, de 10:00 a. m. a 12:00 m."
assert re.search(r"De lunes a viernes, de\s*(<[^>]+>\s*)*10:00 a\. m\.", SRC), "horario largo"
NEXT_DATE = "Martes 17 de noviembre, 10:00 a. m."
NEXT_DESC = "Con la previa de Chile vs. Colombia, que se juega ese día a las 6:00 p. m."
ROLE = "Presentador y creador de contenido"
LIVE_DESC = "Video y chat mientras está al aire"
for t in (NEXT_DATE, NEXT_DESC, ROLE, LIVE_DESC, "Así va cada mañana", "Próximo programa", "En vivo, aquí en la web"):
    assert t in SRC, f"«{t}» ya no está en la Home"
RUNDOWN = re.findall(r'<li class="pgm-row"><time class="pgm-h" datetime="([^"]+)">[^<]*</time><span class="pgm-rb"><span class="pgm-rt">([^<]+)</span>'
                     r'<span class="pgm-rd">([^<]+)</span>', SRC)
assert len(RUNDOWN) == 4, "la escaleta de la Home cambió"
NOTE = home_text(r'<p class="pgm-note">(.*?)</p>')

# Paquete gráfico del directo (acento): marino, marino profundo, azul medio, celeste
PKG = {"pk-marino": "#09233C", "pk-hondo": "#041934", "pk-azul": "#1B5A83", "pk-celeste": "#2B94CE"}


def torn_right(n=24, depth=6.0, seed=41):
    r = random.Random(seed)
    pts = ["0% 0%"] + [f"calc(100% - {round(r.uniform(.3, depth), 1)}px) {100 * i / n:.2f}%" for i in range(n + 1)] + ["0% 100%"]
    return "polygon(" + ", ".join(pts) + ")"


# ============================================================================ piezas gráficas (SVG planos, decorativos)
def dots(cols=6, rows=3, gap=12, r=2, fill="var(--pk-celeste)"):
    w, h = (cols - 1) * gap + 2 * r, (rows - 1) * gap + 2 * r
    c = "".join(f'<circle cx="{r + x * gap}" cy="{r + y * gap}" r="{r}"/>' for y in range(rows) for x in range(cols))
    return f'<svg class="bn-dots" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false" fill="{fill}">{c}</svg>'


DIAG = ('<svg class="bn-diag" width="72" height="72" viewBox="0 0 120 120" aria-hidden="true" focusable="false" fill="none" stroke="var(--white)" stroke-width="2">'
        + "".join(f'<line x1="{x}" y1="120" x2="{x + 120}" y2="0"/>' for x in (-60, -36, -12)) + "</svg>")
RINGS = ('<svg class="bn-rings" width="112" height="112" viewBox="0 0 112 112" aria-hidden="true" focusable="false" fill="none" stroke="var(--pk-azul)" stroke-width="2">'
         '<circle cx="56" cy="56" r="54"/><circle cx="56" cy="56" r="36"/><circle cx="56" cy="56" r="18"/></svg>')


def title_h2():
    words = TITLE.split(" ")
    spans = " ".join(f'<span class="hs-w{" hs-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>' for i, w in enumerate(words))
    return (f'<h2 class="bn-h" id="hero-title"><a href="video.html"><span class="visually-hidden">Video: {TITLE}</span>'
            f'<span aria-hidden="true">{spans}</span></a></h2>')


DAYS = [("L", "lunes", 1), ("M", "martes", 1), ("M", "miércoles", 1), ("J", "jueves", 1), ("V", "viernes", 1), ("S", "sábado", 0), ("D", "domingo", 0)]


def hero():
    days = "".join(f'<li class="{"is-on" if on else "is-off"}"><abbr title="{n}">{d}</abbr></li>' for d, n, on in DAYS)
    rows = "".join(f'<li class="bn-row"><time class="bn-time" datetime="{t}">{t}</time><span class="bn-rb"><span class="bn-rt">{a}</span>'
                   f'<span class="bn-rd">{b}</span></span></li>' for t, a, b in RUNDOWN)
    player = (f'<div class="bn-player" data-hero-frame>{POSTER}<div class="bn-prog" aria-hidden="true"><span></span></div>'
              f'<div class="bn-bar"><span class="bn-time-total"><span class="visually-hidden">Duración: </span>{DUR}</span></div>{CONTROLS}</div>')
    return (
        "<!-- M1 · Hero «Escaleta en bento» (propuesta): card del video del último programa y cards azul suave con el titular,\n"
        "     la escaleta, el estudio, el programa en vivo y el próximo programa. Video: main.js §8 (autoplay silenciado; sonido y\n"
        "     pausa bajo la imagen; rótulo «En vivo» al aire). Al aire / fuera del aire: main.js §7 (.only-aire, .only-fuera). -->\n"
        '<section class="hero-stage bn" data-module="M1" aria-labelledby="hero-title">\n'
        '  <div class="container bn-grid">\n'
        f'    <article class="bn-card bn-video" {PLAYER_ATTRS} aria-label="Video del último programa">\n'
        f'      <div class="bn-vhead"><span class="hero-stage__chip bn-chip" data-hero-chip>Último programa</span><span class="bn-show">{SHOW}</span>{dots()}</div>\n'
        f'      {player}\n'
        '    </article>\n'
        '    <div class="bn-card bn-soft bn-title">\n'
        f'      <p class="bn-label">{SHOW}</p>\n'
        f'      {title_h2()}\n'
        f'      <dl class="bn-meta"><div><dt>Conduce</dt><dd>{HOST}</dd></div><div><dt>Duración</dt><dd>{DUR}</dd></div></dl>\n'
        '      <div class="bn-acts">'
        f'<a class="btn btn--primary btn--lg btn--wide bn-cta" href="video.html">{ico("play-fill")}Ver el programa</a>'
        f'<a class="link-action bn-all" href="videos.html#programas"><span class="btn__txt">Todos los programas</span>{ico("arrow-right")}</a></div>\n'
        '    </div>\n'
        '    <div class="bn-card bn-soft bn-next">\n'
        '      <h3 class="bn-label">Próximo programa</h3>\n'
        f'      <p class="bn-date">{NEXT_DATE}</p>\n'
        f'      <p class="bn-text">{NEXT_DESC}</p>\n'
        '    </div>\n'
        '    <div class="bn-card bn-live">\n'
        f'      {DIAG}\n'
        '      <p class="bn-label bn-label--on"><span class="only-aire" hidden>Al aire ahora</span><span class="only-fuera">En vivo, aquí en la web</span></p>\n'
        '      <p class="bn-big"><span>10:00 a. m.</span></p>\n'
        f'      <p class="bn-text">{SCHED_LONG} {LIVE_DESC}.</p>\n'
        f'      <div class="bn-liverow"><ul class="bn-days" role="list" aria-label="Días al aire: de lunes a viernes">{days}</ul>'
        f'<p class="bn-act"><a class="btn btn--secondary bn-livebtn" href="en-vivo.html">{ico("monitor-play-fill")}Ver en vivo</a></p></div>\n'
        '    </div>\n'
        '    <div class="bn-card bn-soft bn-rundown">\n'
        '      <h3 class="bn-label">Así va cada mañana</h3>\n'
        f'      <ol class="bn-rows" role="list">{rows}</ol>\n'
        '    </div>\n'
        '    <div class="bn-card bn-soft bn-studio">\n'
        f'      {RINGS}\n'
        '      <h3 class="bn-label">En el estudio</h3>\n'
        f'      <p class="bn-lower"><span class="bn-lower-name">{HOST}</span><span class="bn-lower-role">Conduce</span></p>\n'
        f'      <p class="bn-text">{ROLE}</p>\n'
        f'      <a class="link-action bn-ask" href="juan-salvador.html#pregunta">Pregúntale a Juan{ico("arrow-right")}</a>\n'
        '    </div>\n'
        f'    <p class="bn-note">{NOTE}</p>\n'
        '  </div>\n'
        f'  {TIRA_WRAP}\n</section>\n')


# ============================================================================ CSS
CSS = '''
/* ===== Hero «Escaleta en bento» =====
   Retícula bento de 12 columnas con 16 de separación. Escritorio: el video ocupa 8 columnas y dos filas; a su
   derecha, el titular y el próximo programa; abajo, la escaleta (6), el estudio (3) y el programa en vivo (3).
   Tableta: video a todo el ancho, titular y próximo en dos columnas, escaleta, estudio y en vivo. Móvil: una
   columna: video, titular, próximo, en vivo, escaleta y estudio. Cards: --card-soft con radio --radius-card; el video, en una card marino del paquete. */
:root { --pk-marino: #09233C; --pk-hondo: #041934; --pk-azul: #1B5A83; --pk-celeste: #2B94CE; }
@media (hover: hover) and (pointer: fine) and (min-width: 1024px) {
  html[data-page="index"] body.bn-page .site-header .masthead__inner { background: var(--brand-800); }
}
.bn { position: relative; overflow-x: clip; padding-top: 88px; color: var(--gray-900); }
@media (min-width: 1024px) { .bn { padding-top: 96px; } }
.bn :where(h2, h3, p, ol, ul, dl, dd) { margin: 0; }
.bn :where(ol, ul) { padding: 0; list-style: none; }
.bn a { color: inherit; text-decoration: none; }
.bn .btn { color: var(--b-fg); }
.bn :where(a, button):focus-visible { outline: var(--focus-width) solid var(--brand-600); outline-offset: 3px; }
.bn .media__img { filter: none; }

.bn-grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-2); }
.bn-card { position: relative; display: grid; align-content: start; gap: var(--space-2); min-width: 0; padding: var(--space-3); border-radius: var(--radius-card); overflow: hidden; }
.bn-soft { background: var(--card-soft); }
.bn-label { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.bn-label::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--pk-azul); }
.bn-text { color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.5; }

/* Card del video: marino del paquete, cabecera con rótulo y rejilla de puntos, pantalla 16:9 exacta, franja con avance */
.bn-video { gap: var(--space-2); padding: var(--space-2); background: var(--pk-marino); color: var(--white); }
.bn-vhead { display: flex; align-items: center; gap: var(--space-2); min-height: 32px; padding: 0 var(--space-1); }
.bn .bn-chip { position: static; display: inline-flex; align-items: center; gap: var(--space-1); padding: 0; background: none; color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; white-space: nowrap; }
.bn .bn-chip::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--pk-celeste); }
.bn .hero-stage__chip--live { background: none; color: var(--white); }
.bn-show { color: var(--brand-100); font-size: var(--fs-meta); line-height: 1.3; }
@media (max-width: 599px) { .bn-show { display: none; } }
.bn-dots { flex: none; margin-left: auto; }
.bn-player { display: grid; grid-template-columns: minmax(0, 1fr) auto; grid-template-areas: "scr scr" "prog prog" "bar ctl"; align-items: center; column-gap: var(--space-2); }
.bn .bn-player > :is(iframe, .hero-stage__poster) { grid-area: scr; position: relative; inset: auto; display: block; width: 100%; height: auto; aspect-ratio: 16 / 9;
  border: 0; border-radius: var(--radius-media); overflow: hidden; background: var(--pk-hondo); }
.bn .hero-stage__tap { display: none; }
.bn .bn-poster .play { top: 50%; bottom: auto; left: 50%; }
.bn-prog { grid-area: prog; position: relative; height: 4px; margin: var(--space-2) var(--space-1) 0; border-radius: var(--radius-round); overflow: hidden; background: var(--pk-azul); }
.bn-prog > span { position: absolute; inset: 0; background: var(--pk-celeste); transform-origin: 0 50%; transform: scaleX(0); }
html[data-aire="si"] .bn-prog > span { transform: none; }
.bn-bar { grid-area: bar; display: flex; align-items: center; min-height: 56px; padding: 0 var(--space-1); }
.bn-time-total { color: var(--brand-100); font-size: var(--fs-meta); font-variant-numeric: tabular-nums; }
html[data-aire="si"] .bn-time-total { display: none; }
.bn .bn-ctl:not([hidden]) { grid-area: ctl; position: static; display: flex; align-items: center; gap: var(--space-1); padding-right: var(--space-1); }
.bn .bn-ctl :is(.hero-stage__sound, .hero-stage__pause) { border: 0; background: var(--brand-300); color: var(--pk-marino); }
.bn .bn-ctl .hero-stage__sound { min-height: var(--touch-min); border-radius: var(--radius-round); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
@media (min-width: 768px) { .bn .bn-ctl .hero-stage__sound { gap: var(--space-1); padding-inline: 12px 16px; } }
@media (hover: hover) and (pointer: fine) { .bn .bn-ctl :is(.hero-stage__sound, .hero-stage__pause):not(:disabled):hover { background: var(--brand-100); color: var(--pk-marino); } }
.bn-video :where(a, button):focus-visible { outline-color: var(--white); }

/* Titular */
.bn-title { gap: var(--space-3); }
.bn .bn-h { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 2.5rem; line-height: .96; letter-spacing: -.02em; text-wrap: balance; color: var(--gray-900); }
.bn .bn-h a { display: block; }
.bn .bn-h a:hover .hs-w:not(.hs-key) > span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .08em; }
.bn .bn-h a:hover .hs-key::before { background: var(--brand-700); }
.bn-meta { display: flex; flex-wrap: wrap; gap: var(--space-1) var(--space-4); font-size: var(--fs-meta); line-height: 1.35; }
.bn-meta > div { display: grid; gap: var(--space-half); }
.bn-meta dt { color: var(--gray-700); }
.bn-meta dd { color: var(--gray-900); font-weight: var(--fw-medium); font-variant-numeric: tabular-nums; }
.bn-acts { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2); }
.bn .btn--primary { --b-bg: var(--brand-900); --b-fg: var(--white); --b-disc: var(--brand-600); --b-disc-fg: var(--white); color: var(--b-fg); }
@media (hover: hover) and (pointer: fine) { .bn .btn--primary:hover { --b-bg: var(--brand-800); --b-disc: var(--brand-600); --b-fg: var(--white); } }
.bn .link-action { color: var(--brand-700); text-decoration: none; }
.bn .link-action .icon { color: var(--brand-600); }
.bn .link-action:hover { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; text-decoration-color: currentColor; }

/* En vivo: azul medio del paquete con las diagonales blancas del directo */
.bn-live { gap: var(--space-2); background: var(--pk-azul); color: var(--white); }
.bn-live .bn-label { color: var(--white); padding-right: var(--space-8); }
.bn-live .bn-label::before { background: var(--pk-celeste); }
.bn-diag { position: absolute; top: 0; right: 0; }
.bn-big { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 3rem; line-height: 1; letter-spacing: -.02em; font-variant-numeric: tabular-nums; }
.bn-live .bn-text { color: var(--white); }
.bn-days { display: flex; flex-wrap: wrap; gap: var(--space-1); }
.bn-days li { display: grid; place-items: center; width: 24px; height: 24px; font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1; }
.bn-days abbr { text-decoration: none; }
.bn-days .is-on { background: var(--pk-marino); color: var(--white); }
.bn-days .is-off { background: var(--brand-100); color: var(--pk-marino); }
.bn-live :where(a):focus-visible { outline-color: var(--white); }
.bn-liverow { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: var(--space-2); margin-top: auto; }

/* Escaleta: hora en Archivo, título y bajada */
.bn-rundown { gap: var(--space-2); }
.bn-rows { display: grid; gap: 0; }
.bn-row { display: grid; grid-template-columns: 64px minmax(0, 1fr); column-gap: var(--space-2); padding: 12px 0; border-top: 1px solid var(--brand-100); }
.bn-row:first-child { border-top: 0; padding-top: 0; }
.bn-time { color: var(--pk-azul); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1; font-variant-numeric: tabular-nums; }
.bn-rb { display: grid; gap: var(--space-half); }
.bn-rt { color: var(--gray-900); font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.3; }
.bn-rd { color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.4; }

/* En el estudio: el recuadro del nombre del directo (marino con canto rasgado y franja celeste) y los círculos */
.bn-studio { gap: var(--space-2); }
.bn-rings { position: absolute; top: -24px; right: -24px; }
.bn-lower { display: grid; justify-items: start; margin-top: var(--space-1); }
.bn-lower-name { padding: 12px var(--space-3) 12px var(--space-2); background: var(--pk-marino); color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium);
  font-stretch: 75%; font-size: 1.5rem; line-height: 1.1; clip-path: TORN_R; }
.bn-lower-role { padding: var(--space-half) var(--space-2); background: var(--pk-celeste); color: var(--pk-marino); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.bn-ask { justify-self: start; }

/* Próximo programa */
.bn-next { gap: var(--space-2); }
.bn-date { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1.05; letter-spacing: -.01em; color: var(--gray-900); }
.bn-note { color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.4; }

/* Móvil: botón principal con texto a ancho completo; «Todos los programas» queda en círculo (.btn__txt) */
@media (max-width: 767px) {
  .bn-acts { gap: var(--space-1); }
  .bn-acts .bn-cta { flex: 1 1 auto; width: auto; }
  .bn-livebtn { width: 100%; justify-content: center; }
}
@media (min-width: 768px) {
  .bn-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); grid-auto-flow: row dense; }
  .bn-video, .bn-rundown, .bn-note { grid-column: 1 / -1; }
  .bn-card { padding: var(--space-4); }
  .bn-video { padding: var(--space-3); }
  .bn .bn-h { font-size: 3rem; }
  .bn-acts .bn-cta { width: auto; }
  .bn-rows { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-4); }
  .bn-row:nth-child(2) { border-top: 0; padding-top: 0; }
}
@media (min-width: 1024px) {
  .bn-grid { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .bn-video { grid-column: 1 / 9; grid-row: 1 / 3; align-content: start; }
  .bn-title { grid-column: 9 / 13; grid-row: 1; align-content: space-between; }
  .bn-next { grid-column: 9 / 13; grid-row: 2; align-content: start; }
  .bn-rundown { grid-column: 1 / 7; grid-row: 3; }
  .bn-studio { grid-column: 7 / 10; grid-row: 3; }
  .bn-live { grid-column: 10 / 13; grid-row: 3; align-content: space-between; }
  .bn-note { grid-column: 1 / -1; grid-row: 4; }
  .bn-rows { grid-template-columns: minmax(0, 1fr); }
  .bn-row:nth-child(2) { border-top: 1px solid var(--brand-100); padding-top: 12px; }
  .bn-row { grid-template-columns: 80px minmax(0, 1fr); }
  .bn-card { padding: var(--space-3); }
  .bn .bn-h { font-size: clamp(2.25rem, 1rem + 1.6vw, 2.75rem); }
  .bn-big { font-size: 2.5rem; }
  .bn-acts .bn-cta { flex: 1 1 100%; width: 100%; }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .bn-rundown { grid-column: 1 / 13; grid-row: 3; }
  .bn-studio { grid-column: 1 / 7; grid-row: 4; }
  .bn-live { grid-column: 7 / 13; grid-row: 4; }
  .bn-note { grid-row: 5; }
  .bn-rows { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-4); }
  .bn-row:nth-child(2) { border-top: 0; padding-top: 0; }
}
@media (min-width: 1280px) { .bn-card { padding: var(--space-4); } .bn-video, .bn-rundown, .bn-studio, .bn-live { padding: var(--space-3); } .bn-big { font-size: 3rem; } }

.bn .tt-tira { padding-top: var(--space-6); }
@media (max-width: 1023px) { .bn .tt-tira { padding-top: var(--space-4); } }
'''

MOTION = '''
/* Movimiento: solo transform y opacidad; nada con «reducir movimiento» */
@media (prefers-reduced-motion: no-preference) {
  .bn.is-playing .bn-prog > span { animation: bn-prog 6680s linear forwards; }
  .bn:has([data-hero-pause][aria-pressed="true"]) .bn-prog > span { animation-play-state: paused; }
  @keyframes bn-prog { to { transform: scaleX(1); } }
  .bn .hero-stage__chip--live::before { animation: bn-beat 1.6s ease-in-out infinite; }
  @keyframes bn-beat { 50% { opacity: .25; } }
  .bn .bn-poster .play { transition: transform var(--dur-base) var(--ease-out); }
  .bn .bn-poster:hover .play { transform: scale(1.06); }
  .bn .bn-ctl :is(.hero-stage__sound, .hero-stage__pause) { transition: transform var(--dur-fast) var(--ease-out); }
  .bn .bn-ctl :is(.hero-stage__sound, .hero-stage__pause):active { transform: scale(.97); }
}
'''

# ============================================================================ contraste
HEX = {"white": "#FFFFFF", "brand-50": "#EDF2F7", "brand-100": "#D8E3ED", "brand-300": "#9FBAD3", "brand-600": "#294D6E", "brand-700": "#203E5A",
       "brand-800": "#183148", "brand-900": "#0F2133", "gray-700": "#3B4856", "gray-900": "#111C27", **PKG}


def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def cr(a, b):
    x, y = sorted((lum(HEX[a]), lum(HEX[b])))
    return (y + .05) / (x + .05)


PAIRS = [
    ("Card del video", "rótulo blanco sobre marino del paquete", "white", "pk-marino", 4.5),
    ("Card del video", "nombre del programa brand-100 sobre marino", "brand-100", "pk-marino", 4.5),
    ("Card del video", "cuadrado celeste sobre marino", "pk-celeste", "pk-marino", 3),
    ("Card del video", "control brand-300 contra el marino", "brand-300", "pk-marino", 3),
    ("Card del video", "icono y texto del control marino sobre brand-300", "pk-marino", "brand-300", 4.5),
    ("Card del video", "avance celeste contra el marino", "pk-celeste", "pk-marino", 3),
    ("Card del video", "anillo de foco blanco sobre marino", "white", "pk-marino", 3),
    ("Titular", "titular gray-900 sobre azul suave", "gray-900", "brand-50", 4.5),
    ("Titular", "palabra blanca sobre la tira brand-600", "white", "brand-600", 4.5),
    ("Titular", "rótulos de la ficha gray-700 sobre azul suave", "gray-700", "brand-50", 4.5),
    ("Titular", "cápsula marino contra azul suave", "brand-900", "brand-50", 3),
    ("Titular", "texto blanco de la cápsula", "white", "brand-900", 4.5),
    ("Titular", "enlace brand-700 sobre azul suave", "brand-700", "brand-50", 4.5),
    ("Rótulos", "rótulo brand-700 sobre azul suave", "brand-700", "brand-50", 4.5),
    ("Rótulos", "cuadrado azul del paquete sobre azul suave", "pk-azul", "brand-50", 3),
    ("En vivo", "texto blanco sobre azul del paquete", "white", "pk-azul", 4.5),
    ("En vivo", "días al aire: blanco sobre marino", "white", "pk-marino", 4.5),
    ("En vivo", "fin de semana: marino sobre brand-100", "pk-marino", "brand-100", 4.5),
    ("En vivo", "botón secundario brand-100 contra el azul", "brand-100", "pk-azul", 3),
    ("En vivo", "texto del botón brand-700 sobre brand-100", "brand-700", "brand-100", 4.5),
    ("Escaleta", "hora azul del paquete sobre azul suave", "pk-azul", "brand-50", 4.5),
    ("Escaleta", "bajada gray-700 sobre azul suave", "gray-700", "brand-50", 4.5),
    ("Estudio", "nombre blanco sobre el recuadro marino", "white", "pk-marino", 4.5),
    ("Estudio", "rol marino sobre la franja celeste", "pk-marino", "pk-celeste", 4.5),
    ("Próximo", "fecha gray-900 sobre azul suave", "gray-900", "brand-50", 4.5),
    ("Barra flotante", "texto blanco sobre brand-800", "white", "brand-800", 4.5),
]


def contrast_table():
    out = []
    for where, what, a, b, need in PAIRS:
        c = cr(a, b)
        assert c >= need, f"contraste {where} {what}: {c:.2f}"
        out.append((where, what, a, b, c, need))
    return out


# ============================================================================ comprobaciones (fallan ante cualquier violación)
class Tree(HTMLParser):
    VOID = {"img", "br", "hr", "input", "meta", "link", "source", "use", "path", "col", "wbr", "circle", "line"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.found = [], {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for hook in ("data-hero-player", "data-hero-frame", "data-hero-poster", "data-hero-controls", "data-hero-chip", "data-hero-sound", "data-hero-pause"):
            if hook in a:
                self.found[hook] = [dict(x[1]) for x in self.stack]
        if tag not in self.VOID:
            self.stack.append((tag, a))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.VOID and self.stack:
            self.stack.pop()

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


ALLOWED_HEX = {v.upper() for v in PKG.values()}


def check(page, hero, css):
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible) and not re.search(r"[—–]", css + hero), "guion largo"
    for bad in ("<b>", "<b ", "<strong", "<em", "<i>", "<i "):
        assert bad not in hero, f"«{bad}» en el hero"
    text = re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->|<svg.*?</svg>", "", hero, flags=re.S))
    assert not re.search(r"\b[A-ZÁÉÍÓÚÑ]{3,}\b", text), "mayúsculas sostenidas en el hero"
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "fw-bold", "fw-black", "fw-semibold", "gradient(", "blur(", "backdrop-filter",
                "drop-shadow", "text-shadow", "box-shadow", "mix-blend", "rgba(", "hsla(", "color-mix", "--junior-", "--sel-", "--color-live", "!important", "#000"):
        assert bad not in low, f"«{bad}» en el CSS"
    for h in re.findall(r"#[0-9A-Fa-f]{3,8}\b", css):
        assert h.upper() in ALLOWED_HEX, f"color fuera de tokens y del paquete: {h}"
    for h in re.findall(r'(?:fill|stroke)="(#[^"]+)"', hero):
        raise AssertionError(f"color literal en un SVG: {h}")
    outside = css.replace(MOTION, "")
    assert "animation" not in outside and "@keyframes" not in outside and "transition" not in outside, "movimiento fuera del bloque de movimiento"
    for body in re.findall(r"@keyframes[^{]*\{((?:[^{}]*\{[^{}]*\})*)\s*\}", MOTION):
        for prop in re.findall(r"([a-z-]+)\s*:", body):
            assert prop in ("transform", "opacity"), f"fotograma de {prop}"
    for sel, decl in rules(css):
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight":
                assert v in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"), f"peso {v}: {sel.strip()}"
            if prop == "font-size":
                assert (v.startswith("var(--fs-") and v != "var(--fs-label)") or v.startswith("clamp(") or (v.endswith("rem") and float(v[:-3]) >= .875), f"texto < 14 px: {sel.strip()} {v}"
            if prop.startswith("border") and not prop.startswith("border-radius"):
                assert v in ("0", "none", "1px solid var(--brand-100)"), f"borde de otro color: {sel.strip()} {prop}: {v}"
            if "filter" in prop:
                assert prop == "filter" and v == "none", f"filtro: {sel.strip()}"
            if prop.startswith("outline"):
                assert "focus" in sel, f"contorno fuera del foco: {sel.strip()}"
            if prop in ("background", "background-color", "--b-bg"):
                assert "white" not in v, f"relleno blanco: {sel.strip()}"
            if prop in ("rotate", "transform", "scale", "translate", "clip-path") and any(x in sel for x in ("bn-player", "iframe", "bn-video")) and ".play" not in sel:
                raise AssertionError(f"el video se gira, escala o recorta: {sel.strip()} {prop}")
            if prop == "transition":
                assert all(p.strip().split(" ")[0] in ("transform", "opacity") for p in v.split(",")), f"transición de otra propiedad: {v}"
    # Video: marco 16:9 exacto, iframe al 100 %, sin el recorte .tt-cover
    assert "tt-cover" not in hero and 'class="hero-stage__frame' not in hero, "queda el marco recortado"
    scr = re.search(r"\.bn-player > :is\(iframe, \.hero-stage__poster\) \{([^}]*)\}", css)
    assert scr, "falta la regla de la pantalla"
    decl = dict((k.strip(), v.strip()) for k, v in re.findall(r"([a-z-]+)\s*:\s*([^;]+)", scr.group(1)))
    assert decl.get("width") == "100" + "%" and decl.get("height") == "auto" and decl.get("aspect-ratio") == "16 / 9", f"la pantalla no es 16:9 al 100 %: {decl}"
    for sel, d in rules(css):
        if "iframe" in sel and re.search(r"(width|height|inset|translate|scale)\s*:", d):
            assert sel.strip().endswith(":is(iframe, .hero-stage__poster)"), f"otra regla dimensiona el iframe: {sel.strip()}"
    # Ganchos de main.js §8
    tr = Tree()
    tr.feed(hero)
    for hook in ("data-hero-player", "data-hero-frame", "data-hero-poster", "data-hero-controls", "data-hero-chip", "data-hero-sound", "data-hero-pause"):
        assert hook in tr.found, f"falta {hook}"
    assert "data-hero-frame" in tr.found["data-hero-poster"][-1], "el póster no es hijo directo del marco"
    assert "data-hero-frame" in tr.found["data-hero-controls"][-1], "los controles no son hijos directos del marco"
    assert any("data-hero-player" in a for a in tr.found["data-hero-frame"]), "el marco no está dentro del reproductor"
    assert any("data-hero-player" in a for a in tr.found["data-hero-chip"]), "el rótulo no está dentro del reproductor"
    assert "hero-stage" in tr.found["data-hero-frame"][0].get("class", "").split(), "el reproductor no está en .hero-stage"
    # Contenido real
    for t in ('id="hero-title"', f"Video: {TITLE}", "<span>nadie</span>", "Ver el programa", "Todos los programas", "Último programa", HOST, DUR,
              SCHED_LONG, NEXT_DATE, NEXT_DESC, ROLE, LIVE_DESC, NOTE, "only-aire", "only-fuera", "data-tira", "--card-soft" if False else "bn-soft"):
        assert t in hero, f"falta «{t}»"
    for _, a, b in RUNDOWN:
        assert a in hero and b in hero
    # Fotos: una vez por página (junior-bicampeon sale ya dos veces en la Home: cartel y decoración del partido de Junior)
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
TABLE = contrast_table()
h = hero()
css = (CSS + MOTION).replace("TORN_R", torn_right())
page = SRC[:H0] + h + SRC[H1:]
check(page, h, css)
m0 = page.index('<div class="container home">')
page = page.replace("<body>", '<body class="bn-page">', 1)
page = fix_paths(page)
page = re.sub(r"<title>.*?</title>", "<title>Hero «Escaleta en bento» (wireframe)</title>", page, count=1)
page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
(OUT / "bento-1.html").write_text(page, encoding="utf-8")
print("ok bento-1.html")
if "--tabla" in sys.argv:
    for r in TABLE:
        print(f"{r[0]:15} {r[1]:48} {r[2]:>10} sobre {r[3]:<10} {r[4]:5.2f}:1 (mín. {r[5]})")
