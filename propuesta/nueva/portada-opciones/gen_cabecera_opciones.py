#!/usr/bin/env python3
"""Cabecera + hero «Estante» mejorado: html/nueva/opciones/hero-v3.html y cabecera-1..4.html.

Parte de gen_hero_v2_opciones.py (opción 3, «Estante», la elegida por el usuario).

Tarea A · hero Estante v3 (idéntico en las cinco páginas):
  - vuelve la palabra «nadie» sobre la tira azul irregular (valores de .cb__strip: brand-600, blanco,
    rotate -2deg, clip-path irregular). La tira se «pega» de izquierda a derecha y la palabra sube dentro
    de ella, con la misma máscara que las demás palabras: nada salta;
  - sin bajada (pedido del usuario): rótulo, titular, botón y, abajo, «Videos anteriores»;
  - estante a medida: el video manda (16:9); los anteriores son carteles 18:25 del mismo alto, con la
    duración en una placa oscura; el ancho del video se calcula para que asome media tarjeta en el borde;
  - indicador de posición segmentado (un tramo por pieza, proporcional a su ancho, con la parte visible
    en azul), flechas que se apagan en los extremos, entrada escalonada de las piezas;
  - rótulo del video con cuadrado azul (late solo cuando está al aire), conductor y horario.

Tarea B · cuatro cabeceras de fondo claro (el CSS de cada una va en su <style>):
  1 · Papel y filete: blanco, filete gris de 1 px, secciones a la izquierda junto al logo, activo con
      barra azul de 3 px sobre el filete; buscador de línea siempre visible.
  2 · Tira azul: blanco con canto rasgado azul debajo; activo sobre la tira azul irregular (la del
      titular); buscador desplegable que ocupa el lugar de las secciones.
  3 · Dos niveles: franja azul fina con el horario del programa y redes (se recoge al bajar) y, debajo,
      la barra blanca con logo, secciones y caja de búsqueda gris.
  4 · Tinte y pestaña: fondo brand-50 con filete negro de 2 px; secciones centradas; el activo y el
      panel abierto son una pestaña blanca que rompe el filete y se funde con el megamenú o la hoja.

Selectores de las cabeceras: prefijo :is(.hcN, #hcN-x), que pesa como un id, para ganarle sin
!important a las reglas de components.css y pages.css. No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_cabecera_opciones.py"""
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
HOST = "Con Juan Salvador Bárcena"
SCHED = "De lunes a viernes, 10:00 a. m."
STRIP_POLY = "polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%)"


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


# ============================================================================ Hero Estante v3
def hero():
    words = TITLE.split(" ")
    spans = " ".join(
        f'<span class="hs-w{" hs-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>'
        for i, w in enumerate(words))
    title = (f'<h2 class="hs-title" id="hero-title"><a href="video.html">'
             f'<span class="visually-hidden">Video: {TITLE}</span><span aria-hidden="true">{spans}</span></a></h2>')
    cards = "".join(
        f'<li class="hs-item hs-item--ant" style="--n:{n + 1}"><a class="hs-card" href="video.html">'
        f'<span class="hs-thumb"><img src="assets/img/{a["img"]}" alt="" width="{a["w"]}" height="{a["h"]}" style="--focus: {a["f"]}" loading="lazy" decoding="async">'
        f'<span class="hs-dur">{ico("play-fill")}<span class="visually-hidden">Duración: </span>{a["dur"]}</span></span>'
        f'<span class="hs-ct">{a["t"]}</span></a></li>' for n, a in enumerate(ANT))
    return f'''<!-- M1 · Hero «Estante» v3: titular a la izquierda (palabra sobre la tira azul) y estante de video que sangra a la derecha.
     Video: main.js §8 (autoplay silenciado, sonido a un clic; rótulo propio cuando está al aire).
     Tira de partidos: la misma de la Home (Datafactory). -->
<section class="hero-stage hs" data-module="M1" aria-labelledby="hero-title">
  <div class="hs-wrap">
    <div class="hs-text">
      <p class="hs-kick hs-fade" style="--d:60ms">{SHOW}</p>
      {title}
      <p class="hs-act hs-fade" style="--d:620ms"><a class="btn btn--primary hs-btn" href="video.html">{ico("play-fill")}Ver el programa</a></p>
    </div>
    <div class="hs-shelf hero-stage__player" {PLAYER_ATTRS}>
      <ol class="hs-track" id="hs-track" role="list" aria-label="Último programa y videos anteriores" data-shelf>
        <li class="hs-item hs-item--main" style="--n:0"><div class="hero-stage__frame media hs-frame" data-hero-frame>{POSTER}{CONTROLS}</div>
          <p class="hs-cap"><span class="hs-chip hero-stage__chip" data-hero-chip>Último programa</span><span class="hs-host">{HOST}</span><span class="hs-sched">{SCHED}</span></p></li>
        {cards}
        <li class="hs-item hs-item--all" style="--n:4"><a class="hs-all" href="videos.html"><span class="hs-all-t">Todos los programas</span><span class="hs-all-a">{ico("arrow-right")}</span></a></li>
      </ol>
    </div>
    <div class="hs-ctrl hs-fade" style="--d:760ms">
      <div class="hs-ctrl-l">
        <p class="hs-nl">Videos anteriores</p>
        <div class="hs-arrows">
          <button class="hs-arw" type="button" data-shelf-dir="-1" aria-controls="hs-track">{ico("arrow-left")}<span class="visually-hidden">Ver la pieza anterior del estante</span></button>
          <button class="hs-arw" type="button" data-shelf-dir="1" aria-controls="hs-track">{ico("arrow-right")}<span class="visually-hidden">Ver la siguiente pieza del estante</span></button>
        </div>
      </div>
      <div class="hs-rail" aria-hidden="true" data-shelf-rail></div>
    </div>
  </div>
  <div class="container hs-tira">
    {TIRA}
  </div>
</section>'''


HERO_CSS = '''
/* ===== Hero «Estante» v3 (Archivo/Inter 400/500, sin mayúsculas sostenidas ni cursivas) ===== */
.hs { position: relative; isolation: isolate; padding-top: var(--space-2); background: var(--white); color: var(--gray-900); }
.hs :where(h2, h3, p, ol, ul) { margin: 0; }
.hs :where(ol, ul) { padding: 0; list-style: none; }
.hs :where(li) { position: relative; }
.hs a { color: inherit; text-decoration: none; }
.hs :where(a, button):focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }

.hs-wrap { --edge: var(--page-margin); --gap: 12px; display: grid; grid-template-columns: minmax(0, 1fr); grid-template-areas: "text" "shelf" "ctrl"; row-gap: 18px; }
.hs-text { grid-area: text; display: flex; flex-direction: column; align-items: flex-start; gap: 14px; padding-inline: var(--edge); }
.hs-kick { display: flex; align-items: center; gap: 10px; font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; color: var(--brand-600); }
.hs-kick::before { content: ""; width: 24px; height: 2px; background: var(--brand-600); }

/* Titular: Archivo 500 al 75 % de anchura; el impacto es tamaño, no peso */
.hs-title { font-family: var(--font-display); font-weight: var(--fw-medium); font-style: normal; font-stretch: 75%; line-height: .94; letter-spacing: -.025em;
  font-size: clamp(2.375rem, 1.1rem + 5.2vw, 3.5rem); color: var(--gray-900); text-wrap: balance; }
.hs-title a { display: block; }
.hs-title a:focus-visible { outline-offset: 6px; }
.hs-w { display: inline-block; overflow: clip; overflow-clip-margin: .04em; padding-bottom: .1em; margin-bottom: -.1em; vertical-align: top; }
.hs-w > span { display: inline-block; }
/* Palabra sobre la tira azul irregular (valores de .cb__strip). La tira es la propia máscara de la
   palabra: su relleno y sus márgenes negativos se cancelan, así la línea no cambia de alto ni de ancho */
.hs-key { position: relative; isolation: isolate; padding: .03em .15em .11em; margin: -.03em -.03em -.11em; rotate: -2deg; color: var(--white); overflow-clip-margin: 0; }
.hs-key::before { content: ""; position: absolute; inset: 0; z-index: -1; background: var(--brand-600); transform-origin: 0 50%;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); transition: background var(--dur-fast) var(--ease-out); }
.hs-title a:hover .hs-key::before { background: var(--brand-700); }
.hs-title a:hover .hs-w:not(.hs-key) > span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .08em; text-decoration-color: var(--brand-600); }
.hs-act { margin-top: 4px; }
.hs .hs-btn { min-height: 48px; padding-inline: 20px; border-radius: var(--radius-ctrl); font-weight: var(--fw-medium); color: var(--white); }
.hs .hs-btn:hover { background: var(--brand-700); }
.hs .hs-btn:active { background: var(--brand-800); }

/* Estante: el video manda (16:9) y los anteriores son carteles del mismo alto */
.hs-shelf { grid-area: shelf; min-width: 0;
  --vw: min(calc(100vw - 2 * var(--edge) - 40px), 600px); --h: calc(var(--vw) * 9 / 16); --cw: max(150px, calc(var(--h) * .72)); }
.hs .hs-track { display: flex; align-items: flex-start; gap: var(--gap); overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; overscroll-behavior-x: contain;
  padding: 6px var(--edge); margin-block: -6px; scroll-padding-inline: var(--edge); }
.hs-track::-webkit-scrollbar { display: none; }
.hs-item { flex: none; display: grid; align-content: start; gap: 10px; scroll-snap-align: start; }
.hs-item--main { width: var(--vw); }
.hs .hs-frame { width: 100%; border-radius: 4px; }
.hs .hero-stage__sound { border-radius: var(--radius-ctrl); font-weight: var(--fw-medium); }
.hs .hero-stage__pause { border-radius: var(--radius-ctrl); }
/* Rótulo del video: cuadrado azul + texto; al aire el cuadrado late (sin rojo ni pastilla) */
.hs-cap { display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px 14px; font-size: var(--fs-meta); line-height: 1.3; }
.hs .hs-chip { position: static; display: inline-flex; align-items: center; gap: 8px; padding: 0; background: none; color: var(--brand-600); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.hs .hs-chip::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--brand-600); }
.hs .hero-stage__chip--live { background: none; color: var(--brand-600); }
.hs-host { color: var(--gray-900); }
.hs-sched { color: var(--gray-600); }

.hs-item--ant { width: var(--cw); }
.hs-card { display: grid; gap: 10px; }
.hs-thumb { position: relative; display: block; height: var(--h); overflow: hidden; border-radius: 4px; background: var(--gray-100);
  transition: scale var(--dur-fast) var(--ease-out); }
.hs-thumb img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); transition: scale var(--dur-base) var(--ease-out); }
/* Duración: placa oscura de canto recto con el triángulo de play (convención de video, no es estado) */
.hs-dur { position: absolute; left: 8px; bottom: 8px; display: inline-flex; align-items: center; gap: 5px; padding: 5px 7px 5px 6px; border-radius: 2px;
  background: rgba(15, 33, 51, .9); color: var(--white); font-size: var(--fs-label); font-weight: var(--fw-medium); line-height: 1; font-variant-numeric: tabular-nums;
  transition: background var(--dur-fast) var(--ease-out); }
.hs-dur .icon { width: 10px; height: 10px; }
.hs-ct { padding-right: 4px; font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; text-wrap: pretty;
  display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.hs-card:hover .hs-thumb img { scale: 1.05; }
.hs-card:hover .hs-ct { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.hs-card:hover .hs-dur { background: var(--brand-600); }
.hs-card:active .hs-thumb { scale: .98; }
.hs .hs-card:focus-visible { outline: 0; }
.hs-card:focus-visible .hs-thumb { outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }
.hs-card:focus-visible .hs-ct { text-decoration: underline; text-underline-offset: 3px; }

.hs-item--all { width: max(132px, calc(var(--cw) * .8)); }
.hs-all { display: flex; flex-direction: column; justify-content: space-between; height: var(--h); padding: 16px; border-radius: 4px; background: var(--brand-50); color: var(--brand-600);
  transition: background var(--dur-fast) var(--ease-out); }
.hs-all-t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1; letter-spacing: -.01em; }
.hs-all-a { display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; background: var(--brand-600); color: var(--white); transition: translate var(--dur-base) var(--ease-out); }
.hs-all-a .icon { width: 20px; height: 20px; }
.hs-all:hover { background: var(--brand-100); }
.hs-all:hover .hs-all-a { translate: 4px 0; }
.hs .hs-all:focus-visible { outline-offset: 3px; }

/* Control del estante: rótulo, flechas e indicador segmentado (un tramo por pieza, la parte visible en azul) */
.hs-ctrl { grid-area: ctrl; display: flex; align-items: center; gap: 16px; padding-inline: var(--edge); }
.hs-ctrl-l { display: flex; align-items: center; gap: 16px; flex: none; }
.hs-nl { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; white-space: nowrap; }
.hs-arrows { display: none; gap: 8px; }
.hs-arw { display: grid; place-items: center; width: 44px; height: 44px; padding: 0; border: 1px solid var(--gray-200); border-radius: 50%; background: var(--white); color: var(--brand-600); cursor: pointer;
  transition: background var(--dur-fast) var(--ease-out), border-color var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out); }
.hs-arw .icon { width: 18px; height: 18px; }
.hs-arw:hover:not(:disabled) { background: var(--brand-600); border-color: var(--brand-600); color: var(--white); }
.hs-arw:active:not(:disabled) { background: var(--brand-800); border-color: var(--brand-800); color: var(--white); }
.hs-arw:disabled { opacity: .35; cursor: default; }
.hs-rail { flex: 1; display: flex; gap: 4px; min-width: 0; }
.hs-rail > span { flex: var(--g, 1) 1 0; height: 3px;
  background: linear-gradient(90deg, var(--gray-200) var(--a, 0%), var(--brand-600) var(--a, 0%), var(--brand-600) var(--b, 0%), var(--gray-200) var(--b, 0%)); }
.hs-tira { margin-top: var(--space-3); }

@media (min-width: 600px) { .hs-wrap { --edge: var(--page-margin-sm); } }
@media (min-width: 768px) {
  .hs-arrows { display: flex; }
  .hs-title { font-size: 3.5rem; }
}
@media (max-width: 1023px) {
  .hs .hero-stage__sound { min-height: 40px; padding-inline: 12px; font-size: var(--fs-meta); }
  .hs-sched { display: none; }
}
@media (min-width: 1024px) {
  /* Escritorio: columna del titular alineada con el contenedor; el estante corre hasta el borde de la
     pantalla. El ancho del video deja asomar media tarjeta: vw = (ancho visible - hueco) / 1,2025 */
  .hs { padding-top: var(--space-4); }
  .hs-wrap { --edge: max(var(--page-margin-lg), calc((100vw - var(--container)) / 2)); --tw: clamp(320px, 27vw, 420px); --gap: 16px;
    grid-template-columns: calc(var(--edge) + var(--tw)) minmax(0, 1fr); grid-template-areas: "text shelf" "ctrl ctrl"; row-gap: 22px; }
  .hs-text { gap: 18px; padding: 0 var(--space-5) 30px var(--edge); }
  .hs-title { font-size: clamp(3.25rem, calc(var(--tw) * .2), 5.25rem); }
  .hs-act { margin-top: auto; }
  .hs-shelf { --vw: min(calc((100vw - var(--edge) - var(--tw) - var(--gap)) / 1.2025), calc((100svh - 360px) * 16 / 9), 1000px);
    --h: calc(var(--vw) * 9 / 16); --cw: calc(var(--h) * .72); }
  .hs .hs-track { padding-left: 0; padding-right: var(--edge); scroll-padding-left: 0; }
  .hs-ctrl { grid-column: 1 / -1; display: grid; grid-template-columns: subgrid; padding: 0; }
  .hs-ctrl-l { justify-content: space-between; padding: 0 var(--space-5) 0 var(--edge); }
  .hs-rail { padding-right: var(--edge); }
  .hs-all { padding: 20px; }
  .hs-all-t { font-size: 2rem; }
  .hs-tira { margin-top: var(--space-4); }
}
@media (min-width: 1024px) and (max-width: 1279px) { .hs-sched { display: none; } }

/* Movimiento: la tira se pega de izquierda a derecha y la palabra sube dentro; cada palabra sube desde
   su propia máscara (solo transform, sin reflujo); las piezas del estante entran escalonadas */
@media (prefers-reduced-motion: no-preference) {
  .hs-w > span { animation: hs-rise .9s cubic-bezier(.2, .8, .2, 1) both; animation-delay: calc(120ms + var(--i) * 55ms); }
  .hs-key::before { animation: hs-tape .5s cubic-bezier(.3, .7, .2, 1) both; animation-delay: calc(80ms + var(--i) * 55ms); }
  .hs-key > span { animation-delay: calc(260ms + var(--i) * 55ms); }
  @keyframes hs-rise { from { transform: translateY(110%); } }
  @keyframes hs-tape { from { scale: 0 1; } }
  .hs-fade { animation: hs-fade .7s var(--ease-out) both; animation-delay: var(--d, 500ms); }
  @keyframes hs-fade { from { opacity: 0; transform: translateY(10px); } }
  .hs-item > * { animation: hs-in .8s cubic-bezier(.2, .8, .2, 1) both; animation-delay: calc(220ms + var(--n) * 80ms); }
  @keyframes hs-in { from { opacity: 0; translate: 48px 0; } }
  .hs .hero-stage__chip--live::before { animation: hs-beat 1.6s ease-in-out infinite; }
  @keyframes hs-beat { 50% { opacity: .25; } }
}
'''

HERO_JS = '''<script>
/* Estante del hero v3: indicador segmentado (un tramo por pieza, proporcional a su ancho, con la parte
   visible en azul) y flechas que avanzan una pieza y se apagan en los extremos */
(function () {
  var track = document.querySelector('[data-shelf]');
  var rail = document.querySelector('[data-shelf-rail]');
  if (!track || !rail) return;
  var items = Array.prototype.slice.call(track.children);
  var btns = document.querySelectorAll('[data-shelf-dir]');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var segs = items.map(function () { var s = document.createElement('span'); rail.appendChild(s); return s; });
  var queued = false;
  function state() {
    queued = false;
    var tr = track.getBoundingClientRect(), max = track.scrollWidth - track.clientWidth;
    items.forEach(function (it, i) {
      var r = it.getBoundingClientRect(), w = r.width || 1;
      var a = Math.min(1, Math.max(0, (tr.left - r.left) / w)), b = Math.min(1, Math.max(0, (tr.right - r.left) / w));
      segs[i].style.setProperty('--g', Math.round(w));
      segs[i].style.setProperty('--a', (a * 100).toFixed(1) + '%');
      segs[i].style.setProperty('--b', (b * 100).toFixed(1) + '%');
    });
    btns.forEach(function (b) {
      b.disabled = Number(b.getAttribute('data-shelf-dir')) < 0 ? track.scrollLeft <= 2 : track.scrollLeft >= max - 2;
    });
  }
  function queue() { if (!queued) { queued = true; window.requestAnimationFrame(state); } }
  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      var dir = Number(b.getAttribute('data-shelf-dir'));
      var tr = track.getBoundingClientRect(), pad = parseFloat(getComputedStyle(track).scrollPaddingLeft) || 0;
      var target = null;
      for (var i = 0; i < items.length; i++) {
        var o = items[i].getBoundingClientRect().left - tr.left - pad;
        if (dir > 0 && o > 4) { target = o; break; }
        if (dir < 0 && o < -4) target = o;
      }
      if (target === null) target = dir > 0 ? track.scrollWidth : -track.scrollLeft;
      track.scrollBy({ left: target, behavior: reduce.matches ? 'auto' : 'smooth' });
    });
  });
  track.addEventListener('scroll', queue, { passive: true });
  window.addEventListener('resize', queue);
  /* las piezas entran con translate: se recalcula al terminar la entrada */
  track.addEventListener('animationend', queue);
  state();
})();
</script>'''


# ============================================================================ Cabeceras
COLOR_LOGO = ('src="../../assets/img/LogoHablaDeportes.webp" alt="Habla Deportes, ir a la portada" '
              'width="1600" height="545"')


def header_markup(n):
    h = HEADER.replace('<header class="site-header" data-header>', f'<header class="site-header hc{n}" data-header>', 1)
    h, k = re.subn(r'src="assets/img/logo-habla-blanco\.webp" alt="Habla Deportes, ir a la portada" width="800" height="272"', COLOR_LOGO, h, count=1)
    assert k == 1, "no encontré el logo de la cabecera"
    if n == 2:
        # Lupa con palabra y atajo visibles (el texto visible va oculto al lector: ya dice «Buscar»)
        old = '<span class="visually-hidden">Buscar</span></button>'
        i = h.index('class="search-trigger"')
        j = h.index(old, i)
        h = h[:j] + '<span class="hc2-st" aria-hidden="true">Buscar</span><kbd class="hc2-kbd" aria-hidden="true">/</kbd>' + old + h[j + len(old):]
    if n == 3:
        social = [("youtube-logo", "https://youtube.com/@habladeportesradio", "YouTube"),
                  ("instagram-logo", "https://www.instagram.com/", "Instagram"),
                  ("x-logo", "https://x.com/", "X"),
                  ("facebook-logo", "https://www.facebook.com/", "Facebook")]
        links = "".join(f'<li><a class="hc3-soc" href="{u}" target="_blank" rel="noopener">{ico(i)}<span class="visually-hidden">Habla Deportes en {t}</span></a></li>'
                        for i, u, t in social)
        util = (f'<div class="hc3-util"><div class="container hc3-util__in">'
                f'<a class="hc3-show" href="video.html"><span class="hc3-show-n">{SHOW}</span><span class="hc3-dot" aria-hidden="true"></span>'
                f'<span>{SCHED}</span><span class="hc3-dot" aria-hidden="true"></span><span class="hc3-show-l">Ver el último programa</span>{ico("arrow-right", "icon hc3-arr")}</a>'
                f'<ul class="hc3-social" role="list" aria-label="Redes de Habla Deportes">{links}</ul></div></div>\n  ')
        h = h.replace('<div class="masthead" data-masthead>', util + '<div class="masthead" data-masthead>', 1)
    return h


def X(p, css):
    """Prefijo con peso de id: :is(.hcN, #hcN-x) gana a las reglas de clase de components.css y pages.css."""
    return css.replace("§", f":is(.{p}, #{p}-x)")


HDR_COMMON = '''
/* ---- Cabecera clara: base común (colores de papel, controles oscuros, foco azul de marca) ---- */
§ { --hdr-bg: var(--white); --hdr-ink: var(--gray-900); }
§ .masthead { background: var(--hdr-bg); color: var(--hdr-ink); }
§ .masthead::after { content: none; }
§ .masthead__logo { border-radius: 2px; }
§ .search-trigger, § .menu-toggle, § .header-search__back { color: var(--hdr-ink); }
§ :is(.search-trigger, .menu-toggle, .header-search__back, .primary-nav__link, .masthead__logo):focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 2px; }
§ .menu-toggle:active { background: var(--gray-100); }
§ .header-search__field { border-bottom-color: var(--gray-400); color: var(--hdr-ink); }
§ .header-search__field:focus-within { border-bottom-color: var(--brand-600); }
§ .header-search__input { color: var(--hdr-ink); }
§ .header-search__input::placeholder { color: var(--gray-600); }
§ .header-search__hint { border-color: var(--gray-400); border-radius: 2px; color: var(--gray-600); }
§ .primary-nav__link, § .primary-nav__link:hover, § .primary-nav__item.is-open > .primary-nav__link,
§ .primary-nav__link[aria-current], § .primary-nav__item.is-open > .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover { background: transparent; color: var(--hdr-ink); }
§ .primary-nav__link::before, § .primary-nav__link::after { content: none; }
@media (hover: hover) and (pointer: fine) {
  § .search-trigger:hover, § .header-search__back:hover, § .menu-toggle:hover { background: var(--gray-100); color: var(--hdr-ink); }
}
/* Móvil: la lupa abre una caja (borde de 1 px que pasa a azul al escribir) en lugar del logo */
@media (max-width: 1023.98px) {
  § .masthead.is-searching .header-search__field { padding-inline: 12px; border: 1px solid var(--gray-400); border-radius: 2px; background: var(--white); }
  § .masthead.is-searching .header-search__field:focus-within { border-color: var(--brand-600); outline: 1px solid var(--brand-600); }
}
'''

HDR = {}

# ---------------------------------------------------------------- 1 · Papel y filete
HDR[1] = ("Papel y filete", '''
/* ===== Cabecera 1 · Papel y filete ===== */
§ .masthead { border-bottom: 1px solid var(--gray-200); transition: border-color var(--dur-base) var(--ease-out); }
/* Compacta: el filete se oscurece para separar el papel de la página que pasa por debajo */
§.is-compact .masthead { border-bottom-color: var(--gray-400); }
§ .menu-toggle[aria-expanded="true"] { color: var(--brand-600); }
§ .menu-toggle[aria-expanded="true"] .menu-toggle__text { text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: 6px; }
@media (min-width: 1024px) {
  /* Secciones junto al logo; el activo es una barra azul de 3 px que se apoya sobre el filete */
  § .primary-nav { margin-left: 36px; margin-right: auto; }
  § .primary-nav__link { padding-inline: 14px; }
  § .primary-nav__link::after { content: ""; position: absolute; left: 14px; right: 14px; bottom: -1px; height: 3px; background: var(--gray-400); scale: 0 1;
    transition: scale var(--dur-base) var(--ease-out), background var(--dur-fast) var(--ease-out); }
  § .primary-nav__link:hover::after { scale: 1 1; }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover,
  § .primary-nav__item.is-open > .primary-nav__link, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--brand-600); }
  § .primary-nav__link[aria-current]::after, § .primary-nav__item.is-open > .primary-nav__link::after { scale: 1 1; background: var(--brand-600); }
  § .primary-nav__link:active::after { background: var(--brand-800); }
  /* El panel arranca bajo el filete, que sigue a la vista; la barra del ítem abierto lo toca */
  § .mega { top: calc(100% + 1px); }
  § .header-search { width: 220px; }
}
@media (min-width: 1024px) and (max-width: 1279px) { § .primary-nav { margin-left: 16px; } § .primary-nav__link { padding-inline: 11px; } § .primary-nav__link::after { left: 11px; right: 11px; } § .header-search { width: 150px; } }
''')

# ---------------------------------------------------------------- 2 · Tira azul
HDR[2] = ("Tira azul", '''
/* ===== Cabecera 2 · Tira azul ===== */
/* El canto rasgado se queda, ahora como cinta azul de 8 px bajo el papel blanco (encima del megamenú y de la hoja) */
§ .masthead::after { content: ""; top: 100%; height: 8px; background: var(--brand-600); z-index: calc(var(--z-mega) + 2); }
§ .menu-toggle { position: relative; isolation: isolate; }
§ .menu-toggle[aria-expanded="true"] { color: var(--white); background: transparent; }
§ .menu-toggle[aria-expanded="true"]::before { content: ""; position: absolute; inset: 6px 0; z-index: -1; background: var(--brand-600); rotate: -2deg;
  clip-path: polygon(0 6%, 18% 0, 46% 7%, 72% 1%, 100% 5%, 99% 95%, 76% 100%, 49% 94%, 22% 100%, 1% 96%); }
@media (min-width: 1024px) {
  § .primary-nav { margin-left: auto; margin-right: 16px; }
  § .primary-nav__link { isolation: isolate; padding-inline: 14px; }
  /* Activo = la tira azul del titular; hover y panel abierto = la misma tira en tinte claro */
  § .primary-nav__link::before { content: ""; position: absolute; z-index: -1; top: 50%; left: 6px; right: 6px; height: 34px; translate: 0 -50%; rotate: -2deg; background: transparent;
    clip-path: polygon(0 6%, 18% 0, 46% 7%, 72% 1%, 100% 5%, 99% 95%, 76% 100%, 49% 94%, 22% 100%, 1% 96%); transition: background var(--dur-fast) var(--ease-out); }
  § .primary-nav__link:hover::before { background: var(--brand-50); }
  § .primary-nav__link:hover, § .primary-nav__item.is-open > .primary-nav__link { color: var(--brand-700); }
  § .primary-nav__item.is-open > .primary-nav__link::before { background: var(--brand-100); }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--white); }
  § .primary-nav__link[aria-current]::before { background: var(--brand-600); }
  § .primary-nav__link[aria-current]:hover::before, § .primary-nav__item.is-open > .primary-nav__link[aria-current]::before { background: var(--brand-700); }
  § .primary-nav__link:active::before { background: var(--brand-800); }
  § .mega { padding-top: calc(var(--mega-pad-block) + 8px); }
  /* Buscador desplegable: «Buscar /» abre un campo ancho que ocupa el lugar de las secciones */
  § .header-search { display: none; }
  § .search-trigger { display: inline-flex; width: auto; height: 40px; gap: 8px; padding: 0 8px 0 12px; border: 1px solid var(--gray-400); border-radius: 2px;
    font-size: var(--fs-meta); font-weight: var(--fw-regular); line-height: 1; transition: border-color var(--dur-fast) var(--ease-out); }
  § .search-trigger:hover { border-color: var(--gray-900); }
  § .hc2-kbd { padding: 2px 6px; border: 1px solid var(--gray-400); border-radius: 2px; color: var(--gray-600); font: inherit; font-size: var(--fs-label); }
  § .masthead.is-searching .primary-nav, § .masthead.is-searching .search-trigger { display: none; }
  § .masthead.is-searching .masthead__tools { flex: 1; margin-left: 48px; }
  § .masthead.is-searching .header-search { display: flex; flex: 1; width: auto; margin-right: 0; }
  § .masthead.is-searching .header-search__back { display: inline-grid; }
  § .masthead.is-searching .header-search__field { border-bottom: 2px solid var(--brand-600); }
  § .masthead.is-searching .header-search__input { font-size: 1.125rem; }
}
@media (max-width: 1023.98px) { § .hc2-st, § .hc2-kbd { display: none; } }
@media (min-width: 1024px) and (max-width: 1279px) { § .primary-nav__link { padding-inline: 11px; } § .primary-nav { margin-right: 10px; } }
''')

# ---------------------------------------------------------------- 3 · Dos niveles
HDR[3] = ("Dos niveles", '''
/* ===== Cabecera 3 · Dos niveles ===== */
/* Nivel 1: franja azul de 34 px con el horario del programa y las redes; se recoge al bajar */
§ .hc3-util { display: none; }
§ .masthead { border-bottom: 1px solid var(--gray-200); }
§.is-compact .masthead { border-bottom-color: var(--gray-400); }
@media (max-width: 1023.98px) { § .masthead { border-top: 3px solid var(--brand-600); } § .masthead__inner { height: calc(var(--bar-h) - 3px); } }
§ .menu-toggle[aria-expanded="true"] { background: var(--brand-50); color: var(--brand-600); }
@media (min-width: 1024px) {
  § { --util-h: 34px; }
  § ~ .site-main { padding-top: calc(72px + 34px); }
  § .hc3-util { display: block; height: var(--util-h); overflow: hidden; background: var(--brand-600); color: var(--white); }
  § .hc3-util__in { display: flex; align-items: center; justify-content: space-between; gap: 24px; height: 34px; }
  § .hc3-show { display: inline-flex; align-items: center; gap: 10px; min-height: 28px; color: var(--white); font-size: var(--fs-label); line-height: 1.2; white-space: nowrap; border-radius: 2px; text-decoration: none; }
  § .hc3-show-n { font-weight: var(--fw-medium); }
  § .hc3-dot { width: 4px; height: 4px; background: var(--brand-300); }
  § .hc3-show-l { text-decoration: underline; text-decoration-color: rgba(255, 255, 255, .5); text-underline-offset: 3px; }
  § .hc3-show:hover .hc3-show-l { text-decoration-color: var(--white); }
  § .hc3-arr { width: 14px; height: 14px; transition: translate var(--dur-fast) var(--ease-out); }
  § .hc3-show:hover .hc3-arr { translate: 3px 0; }
  § .hc3-social { display: flex; gap: 2px; margin: 0; padding: 0; list-style: none; }
  § .hc3-soc { text-decoration: none; display: grid; place-items: center; width: 32px; height: 32px; border-radius: 2px; color: var(--white); }
  § .hc3-soc .icon { width: 18px; height: 18px; }
  § .hc3-soc:hover { background: rgba(255, 255, 255, .14); }
  § :is(.hc3-show, .hc3-soc):focus-visible { outline: 2px solid var(--white); outline-offset: -2px; }
  §.is-compact { --util-h: 0px; }
  §.is-compact .hc3-util { visibility: hidden; }
  /* Nivel 2: logo un poco mayor, secciones junto al logo, subrayado azul de 2 px bajo la palabra */
  § { --logo-h-lg: 38px; }
  §.is-compact { --logo-h-lg: 26px; }
  § .primary-nav { margin-left: 40px; margin-right: auto; }
  § .primary-nav__link { padding-inline: 13px; }
  § .primary-nav__link .nav-label { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 9px; text-decoration-color: transparent;
    transition: text-decoration-color var(--dur-fast) var(--ease-out); }
  § .primary-nav__link:hover .nav-label { text-decoration-color: var(--gray-400); }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover,
  § .primary-nav__item.is-open > .primary-nav__link, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--brand-600); }
  § .primary-nav__link[aria-current] .nav-label, § .primary-nav__item.is-open > .primary-nav__link .nav-label { text-decoration-color: var(--brand-600); }
  § .mega { top: calc(100% + 1px); }
  /* Caja de búsqueda gris claro, canto de 2 px, atajo «/» */
  § .header-search { width: 240px; margin-right: 8px; }
  § .header-search__field { height: 40px; padding: 0 8px 0 12px; border: 1px solid var(--gray-200); border-radius: 2px; background: var(--gray-50); }
  § .header-search__field:focus-within { border-color: var(--brand-600); background: var(--white); outline: 1px solid var(--brand-600); }
}
@media (min-width: 1024px) and (prefers-reduced-motion: no-preference) {
  § .hc3-util { transition: height var(--dur-base) var(--ease-out), visibility 0s linear var(--dur-base); }
  §:not(.is-compact) .hc3-util { transition: height var(--dur-base) var(--ease-out); }
}
@media (min-width: 1024px) and (max-width: 1279px) { § .primary-nav { margin-left: 18px; } § .primary-nav__link { padding-inline: 10px; } § .header-search { width: 160px; } }
''')

# ---------------------------------------------------------------- 4 · Tinte y pestaña
HDR[4] = ("Tinte y pestaña", '''
/* ===== Cabecera 4 · Tinte y pestaña ===== */
§ { --hdr-bg: var(--brand-50); }
§ .masthead { border-bottom: 2px solid var(--gray-900); }
§ .search-trigger:hover, § .menu-toggle:hover { background: var(--white); }
/* Móvil: «Menú» abierto se vuelve pestaña blanca que rompe el filete y se funde con la hoja */
§ .menu-toggle { position: relative; isolation: isolate; }
§ .menu-toggle[aria-expanded="true"] { background: transparent; color: var(--brand-600); }
§ .menu-toggle[aria-expanded="true"]::before { content: ""; position: absolute; z-index: -1; top: 0; left: 0; right: 0; bottom: calc((44px - var(--bar-h)) / 2 - 2px);
  background: var(--white); border: 2px solid var(--gray-900); border-bottom: 0; border-top: 3px solid var(--brand-600); }
@media (min-width: 1024px) {
  § .primary-nav { margin-inline: auto; }
  § .primary-nav__link { isolation: isolate; padding-inline: 16px; }
  § .primary-nav__link:hover .nav-label { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px; text-decoration-color: var(--brand-600); }
  /* Activo = pestaña blanca con tope azul de 3 px; panel abierto = pestaña con tope negro */
  § .primary-nav__link[aria-current]::before, § .primary-nav__item.is-open > .primary-nav__link::before {
    content: ""; position: absolute; z-index: -1; top: 14px; left: 4px; right: 4px; bottom: -2px; height: auto; translate: none; rotate: none; clip-path: none; background: var(--white);
    border: 2px solid var(--gray-900); border-bottom: 0; border-top: 3px solid var(--brand-600); transition: top var(--dur-base) var(--ease-out); }
  § .primary-nav__item.is-open > .primary-nav__link:not([aria-current])::before { border-top: 2px solid var(--gray-900); }
  § .primary-nav__link[aria-current], § .primary-nav__link[aria-current]:hover, § .primary-nav__item.is-open > .primary-nav__link[aria-current] { color: var(--brand-600); }
  § .primary-nav__link[aria-current]:hover .nav-label { text-decoration: none; }
  /* Con otro panel abierto, la pestaña activa se asienta sobre el filete: solo una se funde con el panel */
  § .primary-nav:has(.is-open) .primary-nav__item:not(.is-open) > .primary-nav__link[aria-current]::before { bottom: 0; }
  §.is-compact .primary-nav__link[aria-current]::before, §.is-compact .primary-nav__item.is-open > .primary-nav__link::before { top: 8px; }
  § .mega { top: calc(100% + 2px); }
  /* Buscador: caja blanca de filete negro, canto recto, atajo «/» */
  § .header-search { width: 220px; }
  § .header-search__field { height: 40px; padding: 0 8px 0 10px; border: 1px solid var(--gray-900); border-radius: 0; background: var(--white); }
  § .header-search__field:focus-within { border-color: var(--brand-600); outline: 1px solid var(--brand-600); }
}
@media (min-width: 1024px) and (max-width: 1279px) { § .primary-nav__link { padding-inline: 11px; } § .header-search { width: 150px; } }
''')


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


# ---------------------------------------------------------------- comprobaciones
def check(name, page, body, css):
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en {name}"
    assert not re.search(r"[—–]", body + css), f"raya en el código de {name}"
    for bad in ("TikTok", "WhatsApp", "radio.html"):
        assert bad not in visible, f"{bad} en {name}"
    own = body.replace(TIRA, "")
    for bad in ("uppercase", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "font-weight: bold",
                "fw-bold", "fw-black", "fw-semibold", "box-shadow", "En vivo", "<em", "<i>", "<b>", "<strong", "--junior-", "color-live",
                "La mesa analiza"):
        assert bad not in own + css, f"«{bad}» en {name}"
    for hook in ("data-hero-player", "data-hero-frame", "data-hero-poster", "data-hero-chip", "data-hero-controls", "data-hero-sound",
                 "data-hero-pause", 'data-video="sbECwF3dEaI"', 'id="hero-title"', f"Video: {TITLE}", "Ver el programa", "Videos anteriores", 'hs-w hs-key'):
        assert hook in own, f"falta {hook} en {name}"
    assert own.index("data-hero-player") < own.index("data-hero-chip")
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
        assert c == 1 or (nm in thumbs), f"la foto {nm} sale {c} veces en {name}"
    assert seen.get("js-2.webp") == 1
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        assert f'id="i-{nm}"' in page, f"icono {nm} sin símbolo en {name}"


def build(fname, ttl, header, css):
    body = hero()
    page = SRC[:m1] + body + SRC[end:]
    if header is not None:
        page = page.replace(HEADER, header, 1)
    check(fname, page, body, css)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{ttl} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    page = page.replace("</body>", f"{HERO_JS}\n</body>", 1)
    (OUT / fname).write_text(page, encoding="utf-8")
    print("ok", fname)


build("hero-v3.html", "Hero Estante v3", None, HERO_CSS)
for n, (nm, hcss) in HDR.items():
    p = f"hc{n}"
    css = HERO_CSS + X(p, HDR_COMMON) + X(p, hcss)
    build(f"cabecera-{n}.html", f"Cabecera, opción {n}: {nm.lower()}", header_markup(n), css)
