#!/usr/bin/env python3
"""Opciones del módulo M6 «Shorts»: html/nueva/opciones/shorts-1..4.html.
Problema: el M6 actual es un carril genérico de cinco tarjetas 9:16 idénticas (etiqueta negra «Short»,
«Vistas: cifra por definir» en gris): sin jerarquía, sin ritmo y sin identidad Habla. Cuatro conceptos:
  1 · Uno grande y cuatro: la pregunta del día como protagonista y los otros cuatro numerados 02 a 05
  2 · Pared de Shorts: recortes pegados con cinta, alturas y giros distintos, etiquetas tipo pegatina
  3 · Reproductor con cola: un reproductor vertical con su barra por segmentos y la lista «A continuación»
  4 · Tira numerada: los cinco a todo el ancho, título sobre la foto, números grandes y barra de avance
Toma la Home generada (html/nueva/index.html), sustituye solo la sección M6 y añade el CSS de la opción
en un <style> propio con prefijo .shN-. No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_shorts_opciones.py"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"


def ico(name, cls="icon icon--sm"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


# ---------------------------------------------------------------- contenido común (los 5 Shorts de la Home)
# clave, foto, ancho, alto, encuadre, tema, título, duración, segundos, es_junior
SHORTS = [
    dict(k="oxigenar", img="seleccion-tecnico-zona", w=520, h=358, pos="62% 40%", topic="Selección",
         title="Qué significa «oxigenar» una lista", dur="0:44", s=44),
    dict(k="fecha19", img="banderas-junior-millonarios", w=1254, h=1254, pos="50% 50%", topic="Junior",
         title="Tres datos de la Fecha 19 en menos de un minuto", dur="0:48", s=48, jr=True),
    dict(k="hinchada", img="banderas-colombia-peru", w=1254, h=1254, pos="50% 50%", topic="Selección",
         title="Así se prepara la hinchada para Colombia vs. Perú", dur="0:33", s=33),
    dict(k="pregunta", img="seleccion-derrota", w=1280, h=720, pos="50% 50%", topic="Pregunta del día",
         title="Pregunta del día: ¿qué lateral izquierdo quieres ver?", dur="0:19", s=19),
    dict(k="debate", img="invitado-estudio", w=354, h=354, pos="50% 30%", topic="Debate",
         title="¿Titular o suplente? El debate del extremo", dur="0:36", s=36),
]
BY = {x["k"]: x for x in SHORTS}
TOTAL = sum(x["s"] for x in SHORTS)  # 180 s
TOTAL_TXT = f"{TOTAL // 60}:{TOTAL % 60:02d}"
NOTE = "Títulos y duraciones de los Shorts: dato de ejemplo."


def secs(x):
    return f'{x["s"]} segundos'


def img(x, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="assets/img/{x["img"]}.webp" alt="" width="{x["w"]}" height="{x["h"]}" '
            f'style="object-position: {x["pos"]}" loading="lazy" decoding="async">')


def link(p, x, inner=None, cls=""):
    """Enlace con nombre claro: «Video: título, N segundos» para lectores de pantalla."""
    if inner is None and x["k"] == "pregunta":
        inner = "¿Qué lateral izquierdo quieres ver?"  # la pegatina ya dice «Pregunta del día»
    vis = inner if inner is not None else x["title"]
    pre = "Video: " + ("Pregunta del día: " if inner is not None and x["k"] == "pregunta" else "")
    return (f'<a class="{p}-card-link {cls}" href="shorts.html"><span class="visually-hidden">{pre}</span>{vis}'
            f'<span class="visually-hidden">, {secs(x)}</span></a>')


def tag(p, x, cls=""):
    jr = f" {p}-tag--jr" if x.get("jr") else ""
    return f'<p class="{p}-tag{jr} {cls}">{x["topic"]}</p>'


def dur(p, x, cls=""):
    return f'<span class="{p}-dur {cls}" aria-hidden="true">{x["dur"]}</span>'


def head(p, arrows=False):
    tools = ""
    if arrows:
        tools = (f'<div class="{p}-arrows">'
                 f'<button class="{p}-arrow" type="button" data-sh-prev aria-controls="{p}-track">{ico("caret-left", "icon")}'
                 f'<span class="visually-hidden">Shorts anteriores</span></button>'
                 f'<button class="{p}-arrow" type="button" data-sh-next aria-controls="{p}-track">{ico("caret-right", "icon")}'
                 f'<span class="visually-hidden">Shorts siguientes</span></button></div>')
    return (f'<div class="{p}-head"><h2 class="{p}-h2" id="s-shorts">Shorts</h2><div class="{p}-tools">{tools}'
            f'<a class="{p}-more" href="shorts.html">Ver todos<span class="visually-hidden"> los Shorts</span>{ico("caret-right")}</a></div></div>')


def common_css(p):
    return f'''
/* ---- {p}: base del módulo (Inter 400/500, sin mayúsculas sostenidas ni cursivas) ---- */
.{p} {{ color: var(--gray-900); font-family: var(--font-text); }}
.{p} :where(h2, h3, h4, p, ol, ul, figure) {{ margin: 0; }}
.{p} :where(h2, h3, h4) {{ font-family: var(--font-text); font-weight: var(--fw-medium); font-style: normal; text-wrap: balance; }}
.{p} :where(ol, ul) {{ padding: 0; list-style: none; }}
.{p} a {{ color: inherit; text-decoration: none; }}
.{p} :where(a, button, [tabindex]):focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
.{p}-head {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 var(--space-2);
  margin-bottom: var(--space-3); padding-top: var(--space-2); border-top: var(--border-rule) solid var(--gray-900); }}
.{p}-h2 {{ font-size: clamp(1.5rem, 1.2rem + 1vw, 1.75rem); line-height: var(--lh-title); letter-spacing: var(--ls-display); }}
.{p}-tools {{ display: flex; align-items: center; gap: var(--space-2); }}
.{p} .{p}-more {{ display: inline-flex; align-items: center; gap: var(--space-half); min-height: var(--touch-min); color: var(--brand-600);
  font-size: var(--fs-ui); font-weight: var(--fw-medium); }}
.{p} .{p}-more:hover {{ text-decoration: underline; text-underline-offset: 3px; }}
/* Etiqueta tipo pegatina, inclinada (la del sitio). Roja solo en el Short de Junior. */
.{p}-tag {{ display: inline-flex; align-items: center; padding: 6px 12px; background: var(--brand-600); color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; white-space: nowrap; pointer-events: none; }}
.{p}-tag--jr {{ background: var(--junior-600); }}
.{p}-tag--sm {{ padding: 4px 9px; font-size: var(--fs-label); }}
/* Tira que «tapa» una palabra */
.{p}-strip {{ display: inline-block; padding: .02em .16em .06em; margin-inline: -.04em; background: var(--brand-600); color: var(--white); rotate: -2deg;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }}
/* Cinta kraft: material, nunca lleva texto */
.{p}-tape {{ position: absolute; z-index: 3; display: block; width: 80px; height: 22px; background: var(--cb-tape); pointer-events: none; }}
.{p}-photo {{ position: relative; background: var(--gray-100); }}
.{p}-photo > img {{ position: absolute; inset: 0; display: block; width: 100%; height: 100%; object-fit: cover; }}
/* Duración: papel sobre la foto */
.{p}-dur {{ position: absolute; z-index: 2; padding: 3px 7px; background: var(--white); color: var(--gray-900); font-size: var(--fs-label);
  font-weight: var(--fw-medium); line-height: 1.3; font-variant-numeric: var(--numeric); rotate: 3deg; pointer-events: none; }}
.{p}-play {{ position: absolute; z-index: 2; display: grid; place-items: center; width: 48px; height: 48px; border-radius: var(--radius-round);
  background: var(--brand-600); color: var(--white); pointer-events: none; }}
.{p}-play .icon {{ width: 40%; height: 40%; margin-left: 6%; }}
/* Enlace que cubre la tarjeta + foco visible en la tarjeta */
.{p}-card {{ position: relative; }}
.{p}-card-link::after {{ content: ""; position: absolute; inset: 0; z-index: 1; }}
.{p}-card:has(.{p}-card-link:focus-visible) {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 4px; }}
.{p} .{p}-card .{p}-card-link:focus-visible {{ outline: none; }}
.{p}-note {{ margin-top: var(--space-3); font-size: var(--fs-label); line-height: 1.4; color: var(--gray-600); }}
@media (prefers-reduced-motion: reduce) {{ .{p} *, .{p} *::after {{ transition: none !important; }} }}
'''


# ============================================================================ 1 · Uno grande y cuatro
def opt1():
    p = "sh1"
    lead = BY["pregunta"]
    rest = [BY["oxigenar"], BY["fecha19"], BY["hinchada"], BY["debate"]]
    items = "".join(
        f'''<li class="{p}-item {p}-card">
              <div class="{p}-photo">{img(x)}{dur(p, x, p + "-dur--sm")}</div>
              <div class="{p}-ib">
                <p class="{p}-n" aria-hidden="true">{i:02d}</p>
                {tag(p, x, p + "-tag--sm")}
                <h3 class="{p}-it">{link(p, x)}</h3>
              </div>
            </li>''' for i, x in enumerate(rest, 2))
    return f'''<section class="section {p}" aria-labelledby="s-shorts" data-module="M6">
        {head(p)}
        <div class="{p}-grid">
          <article class="{p}-lead {p}-card">
            <div class="{p}-photo {p}-photo--lead">{img(lead)}<span class="{p}-tape {p}-tape--a" aria-hidden="true"></span><span class="{p}-play {p}-play--lg" aria-hidden="true">{ico("play-fill", "icon")}</span>{dur(p, lead)}</div>
            <div class="{p}-copy">
              <p class="{p}-num" aria-hidden="true">01</p>
              {tag(p, lead)}
              <h3 class="{p}-lt">{link(p, lead, f'¿Qué <span class="{p}-strip">lateral</span> izquierdo quieres ver?')}</h3>
              <p class="{p}-ld">Míralo en {lead["s"]} segundos y deja tu respuesta en los comentarios del Short.</p>
              <p class="{p}-cta" aria-hidden="true">{ico("play-fill", "icon")}Ver el Short<span class="{p}-cta__d">{lead["dur"]}</span></p>
            </div>
          </article>
          <ol class="{p}-list" role="list">{items}</ol>
        </div>
        <p class="{p}-note">{NOTE}</p>
      </section>'''


CSS1 = common_css("sh1") + '''
/* ===== 1 · Uno grande y cuatro: la pregunta del día manda, los demás numerados ===== */
.sh1-grid { display: grid; gap: var(--space-5); }
.sh1-lead { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1fr); gap: var(--space-2); align-items: start; }
.sh1-photo--lead { aspect-ratio: 9 / 16; }
.sh1-tape--a { top: -9px; left: 50%; translate: -50% 0; rotate: -5deg; }
.sh1-play--lg { left: 50%; top: 50%; translate: -50% -50%; width: 64px; height: 64px; transition: scale var(--dur-base) var(--ease-out); }
.sh1-lead:hover .sh1-play--lg { scale: 1.08; }
.sh1-photo--lead .sh1-dur { right: 10px; bottom: 12px; }
.sh1-copy { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); min-width: 0; }
.sh1-num { font-size: clamp(3rem, 2.2rem + 3vw, 5.5rem); line-height: .85; letter-spacing: -.045em; font-weight: var(--fw-medium);
  color: var(--brand-600); font-variant-numeric: var(--numeric); }
.sh1-lt { font-size: clamp(1.375rem, 1.05rem + 1.4vw, 2.25rem); line-height: 1.12; letter-spacing: var(--ls-display); }
.sh1-lead:hover .sh1-lt a { text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 2px; text-decoration-color: var(--brand-300); }
.sh1-ld { font-size: var(--fs-body); line-height: 1.5; color: var(--gray-700); max-width: 34ch; }
.sh1-cta { display: inline-flex; align-items: center; gap: 8px; min-height: var(--touch-min); padding: 0 var(--space-2); border-radius: var(--radius-ctrl);
  background: var(--brand-600); color: var(--white); font-size: var(--fs-ui); font-weight: var(--fw-medium); white-space: nowrap; transition: background var(--dur-base) var(--ease-out); }
@media (max-width: 599px) { .sh1-ld { display: none; } .sh1-cta { padding: 0 12px; } .sh1-item .sh1-ib { gap: 8px; } .sh1 .sh1-n { font-size: 1.75rem; } }
.sh1-cta__d { padding-left: 8px; margin-left: 2px; border-left: 1px solid var(--color-border-on-brand, var(--brand-300)); font-variant-numeric: var(--numeric); }
.sh1-lead:hover .sh1-cta { background: var(--brand-700); }
/* Los cuatro: foto vertical + número en Inter medium */
.sh1-list { display: grid; gap: var(--space-3); }
.sh1-item { display: grid; grid-template-columns: 84px minmax(0, 1fr); gap: var(--space-2); align-items: start; }
.sh1-item .sh1-photo { aspect-ratio: 9 / 16; }
.sh1-item .sh1-dur { right: 6px; bottom: 8px; }
.sh1-ib { display: flex; flex-direction: column; align-items: flex-start; gap: 10px; min-width: 0; padding-top: 2px; }
.sh1-n { font-size: 2.25rem; line-height: .9; letter-spacing: -.04em; font-weight: var(--fw-medium); color: var(--brand-600); font-variant-numeric: var(--numeric); }
.sh1-it { font-size: var(--fs-title-md); line-height: var(--lh-snug); letter-spacing: var(--ls-title); }
.sh1-item:hover .sh1-it a { color: var(--brand-600); text-decoration: underline; text-underline-offset: 3px; }
@media (min-width: 600px) {
  .sh1-item { grid-template-columns: 96px minmax(0, 1fr); }
  .sh1-list { grid-template-columns: 1fr 1fr; gap: var(--space-4) var(--space-3); }
  .sh1-lead { grid-template-columns: minmax(0, 300px) minmax(0, 1fr); gap: var(--space-4); align-items: center; }
}
@media (min-width: 1100px) {
  .sh1-grid { grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); gap: var(--space-6); align-items: stretch; }
  .sh1-lead { grid-template-columns: minmax(0, 0.85fr) minmax(0, 1fr); gap: var(--space-4); align-items: start; }
  .sh1-copy { padding-top: var(--space-2); }
  .sh1-item { grid-template-columns: 116px minmax(0, 1fr); }
  .sh1-it { font-size: var(--fs-title-sm); }
  .sh1-list { gap: var(--space-4) var(--space-3); align-content: space-between; }
}
'''


# ============================================================================ 2 · Pared de Shorts
def opt2():
    p = "sh2"
    pins = "".join(
        f'''<li class="{p}-pin">
              <article class="{p}-card">
                <span class="{p}-tape" aria-hidden="true"></span>
                <div class="{p}-photo">{img(x)}{dur(p, x)}</div>
                {tag(p, x)}
                <h3 class="{p}-t">{link(p, x)}</h3>
              </article>
            </li>''' for x in SHORTS)
    return f'''<section class="section {p}" aria-labelledby="s-shorts" data-module="M6">
        {head(p)}
        <p class="{p}-intro">Lo que se dijo en el programa, en <span class="{p}-strip">menos de un minuto</span>.</p>
        <ul class="{p}-wall" role="list">{pins}</ul>
        <p class="{p}-note">{NOTE}</p>
      </section>'''


CSS2 = common_css("sh2") + '''
/* ===== 2 · Pared de Shorts: recortes pegados con cinta, cada uno a su altura ===== */
.sh2-intro { margin: calc(-1 * var(--space-1)) 0 var(--space-4); font-size: var(--fs-title-md); line-height: 1.4; max-width: 60ch; }
.sh2-wall { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-5) var(--space-2); align-items: start; padding-top: 12px; }
.sh2-pin { min-width: 0; }
.sh2-pin:nth-child(even) { margin-top: var(--space-5); }
@media (max-width: 699px) { .sh2-wall { row-gap: var(--space-4); } .sh2-pin:nth-child(5) { grid-column: 1 / -1; justify-self: center; width: calc(50% - var(--space-1)); } }
.sh2-card { display: flex; flex-direction: column; align-items: flex-start; gap: 12px; padding: 8px 8px 16px; background: var(--white);
  border: 1px solid var(--gray-200); rotate: var(--r, 0deg); transition: rotate var(--dur-base) var(--ease-out), translate var(--dur-base) var(--ease-out); }
.sh2-pin:nth-child(1) { --r: -1.6deg; --tr: -6deg; }
.sh2-pin:nth-child(2) { --r: 1.2deg;  --tr: 5deg; }
.sh2-pin:nth-child(3) { --r: -.7deg;  --tr: -3deg; }
.sh2-pin:nth-child(4) { --r: 1.6deg;  --tr: 7deg; }
.sh2-pin:nth-child(5) { --r: -1.1deg; --tr: -5deg; }
.sh2-card:hover, .sh2-card:has(:focus-visible) { rotate: 0deg; translate: 0 -4px; }
.sh2-tape { top: -11px; left: 50%; translate: -50% 0; rotate: var(--tr); width: 76px; }
.sh2-card .sh2-photo { width: 100%; aspect-ratio: 9 / 16; }
.sh2-card .sh2-dur { top: 10px; right: 8px; }
.sh2-card .sh2-tag { position: relative; z-index: 2; margin: -30px 0 0 6px; }
.sh2-t { padding-inline: 4px; font-size: var(--fs-title-sm); line-height: var(--lh-snug); letter-spacing: var(--ls-title); }
.sh2-card:hover .sh2-t a { color: var(--brand-600); text-decoration: underline; text-underline-offset: 3px; }
@media (min-width: 700px) {
  .sh2-wall { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-5) var(--space-3); }
  .sh2-pin:nth-child(even) { margin-top: 0; }
  .sh2-pin:nth-child(3n+2) { margin-top: var(--space-6); }
  .sh2-pin:nth-child(3n) { margin-top: var(--space-3); }
}
@media (min-width: 1000px) {
  .sh2-wall { grid-template-columns: 1fr 1.22fr .9fr 1.16fr 1fr; gap: var(--space-3); padding-top: 16px; }
  .sh2-pin:nth-child(n) { margin-top: 0; }
  .sh2-pin:nth-child(1) { margin-top: 28px; }
  .sh2-pin:nth-child(3) { margin-top: 72px; }
  .sh2-pin:nth-child(4) { margin-top: 10px; }
  .sh2-pin:nth-child(5) { margin-top: 48px; }
  .sh2-t { font-size: var(--fs-title-md); }
  .sh2-pin:nth-child(3) .sh2-t { font-size: var(--fs-title-sm); }
}
'''


# ============================================================================ 3 · Reproductor con cola
def opt3():
    p = "sh3"
    now = BY["hinchada"]
    queue = [BY["fecha19"], BY["pregunta"], BY["oxigenar"], BY["debate"]]
    qsecs = sum(x["s"] for x in queue)
    segs = "".join(f'<span class="{p}-seg{" is-on" if i == 0 else ""}"></span>' for i in range(5))
    rows = "".join(
        f'''<li class="{p}-row {p}-card">
              <span class="{p}-n" aria-hidden="true">{i:02d}</span>
              <span class="{p}-thumb {p}-photo">{img(x)}</span>
              <div class="{p}-rb">
                <p class="{p}-topic{" is-jr" if x.get("jr") else ""}">{x["topic"]}</p>
                <h4 class="{p}-rt">{link(p, x)}</h4>
              </div>
              <span class="{p}-rd" aria-hidden="true">{x["dur"]}</span>
            </li>''' for i, x in enumerate(queue, 2))
    return f'''<section class="section {p}" aria-labelledby="s-shorts" data-module="M6">
        {head(p)}
        <div class="{p}-grid">
          <article class="{p}-player {p}-card">
            <div class="{p}-screen {p}-photo">{img(now)}</div>
            <span class="{p}-shade" aria-hidden="true"></span>
            <div class="{p}-top" aria-hidden="true"><span class="{p}-segs">{segs}</span><span class="{p}-count">01 de 05</span></div>
            <span class="{p}-play" aria-hidden="true">{ico("play-fill", "icon")}</span>
            <div class="{p}-over">
              {tag(p, now)}
              <h3 class="{p}-pt">{link(p, now)}</h3>
              <div class="{p}-bar" aria-hidden="true"><span class="{p}-knob"></span></div>
              <p class="{p}-time" aria-hidden="true"><span>0:00</span><span>{now["dur"]}</span></p>
            </div>
          </article>
          <div class="{p}-side">
            <div class="{p}-qhead"><h3 class="{p}-qt">A continuación</h3><p class="{p}-qm">4 Shorts · {qsecs // 60}:{qsecs % 60:02d}</p></div>
            <ol class="{p}-queue" role="list">{rows}</ol>
            <a class="{p}-all" href="shorts.html">{ico("play-fill", "icon")}Ver los cinco seguidos<span class="{p}-all__d"><span class="visually-hidden">, </span>{TOTAL_TXT}<span class="visually-hidden"> minutos en total</span></span></a>
          </div>
        </div>
        <p class="{p}-note">{NOTE} Los {TOTAL_TXT} minutos son la suma de las cinco duraciones.</p>
      </section>'''


CSS3 = common_css("sh3") + '''
/* ===== 3 · Reproductor con cola: un Short en pantalla y los siguientes en fila ===== */
.sh3-grid { display: grid; gap: var(--space-4); }
.sh3-player { display: grid; justify-self: center; width: 100%; max-width: max(280px, calc(72svh * 9 / 16)); aspect-ratio: 9 / 16;
  overflow: hidden; background: var(--brand-900); color: var(--white); }
.sh3-player > * { grid-area: 1 / 1; }
.sh3-screen img { transition: scale var(--dur-slow, 300ms) var(--ease-out); }
.sh3-player:hover .sh3-screen img { scale: 1.03; }
.sh3-shade { background: linear-gradient(to bottom, color-mix(in srgb, var(--brand-900) 78%, transparent) 0%, transparent 18%,
  transparent 42%, color-mix(in srgb, var(--brand-900) 80%, transparent) 70%, color-mix(in srgb, var(--brand-900) 94%, transparent) 100%); position: relative; z-index: 1; pointer-events: none; }
.sh3-top { align-self: start; display: grid; gap: 10px; padding: 14px 14px 0; z-index: 2; pointer-events: none; }
.sh3-segs { display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; }
.sh3-seg { height: 3px; background: color-mix(in srgb, var(--white) 38%, transparent); }
.sh3-seg.is-on { background: var(--white); }
.sh3-count { justify-self: end; font-size: var(--fs-label); line-height: 1.2; font-variant-numeric: var(--numeric); }
.sh3-player .sh3-play { position: static; align-self: center; justify-self: center; width: 76px; height: 76px; background: var(--white); color: var(--brand-600);
  transition: scale var(--dur-base) var(--ease-out); }
.sh3-player:hover .sh3-play { scale: 1.08; }
.sh3-over { align-self: end; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; padding: 0 16px 16px; z-index: 2; }
.sh3-over .sh3-tag { background: var(--white); color: var(--brand-600); }
.sh3-pt { font-size: clamp(1.375rem, 1.15rem + .9vw, 1.75rem); line-height: 1.15; letter-spacing: var(--ls-display); color: var(--white); }
.sh3-player:hover .sh3-pt a { text-decoration: underline; text-underline-offset: 4px; text-decoration-thickness: 2px; }
.sh3 .sh3-player:has(.sh3-card-link:focus-visible) { outline-color: var(--brand-600); }
.sh3-bar { position: relative; align-self: stretch; height: 4px; margin-top: 4px; background: color-mix(in srgb, var(--white) 35%, transparent); }
.sh3-knob { position: absolute; left: 0; top: 50%; width: 12px; height: 12px; border-radius: var(--radius-round); background: var(--white); translate: -2px -50%; }
.sh3-time { align-self: stretch; display: flex; justify-content: space-between; font-size: var(--fs-label); line-height: 1.2; font-variant-numeric: var(--numeric); }
/* La cola */
.sh3-side { display: flex; flex-direction: column; min-width: 0; }
.sh3-qhead { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 4px var(--space-2); padding-bottom: 10px; border-bottom: 1px solid var(--gray-900); }
.sh3-qt { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
.sh3-qm { font-size: var(--fs-meta); color: var(--gray-600); font-variant-numeric: var(--numeric); }
.sh3-row { display: grid; grid-template-columns: 1.75rem 56px minmax(0, 1fr) auto; gap: 12px; align-items: center; padding: 12px 6px; border-bottom: 1px solid var(--gray-200);
  transition: background var(--dur-base) var(--ease-out); }
.sh3-row:hover { background: var(--brand-50); }
.sh3-n { font-size: 1.25rem; line-height: 1; font-weight: var(--fw-medium); color: var(--brand-600); font-variant-numeric: var(--numeric); }
.sh3-thumb { display: block; aspect-ratio: 9 / 16; }
.sh3-rb { display: flex; flex-direction: column; gap: 4px; min-width: 0; }
.sh3-topic { font-size: var(--fs-meta); line-height: 1.3; font-weight: var(--fw-medium); color: var(--brand-600); }
.sh3-topic.is-jr { color: var(--junior-600); }
.sh3-rt { font-size: var(--fs-title-sm); line-height: var(--lh-snug); letter-spacing: var(--ls-title); }
.sh3-row:hover .sh3-rt a { text-decoration: underline; text-underline-offset: 3px; }
.sh3-rd { font-size: var(--fs-meta); color: var(--gray-600); font-variant-numeric: var(--numeric); }
.sh3 .sh3-all { align-self: flex-start; display: inline-flex; align-items: center; gap: 8px; min-height: var(--touch-min); margin-top: var(--space-3); padding: 0 var(--space-2);
  border-radius: var(--radius-ctrl); background: var(--brand-600); color: var(--white); font-size: var(--fs-ui); font-weight: var(--fw-medium); }
.sh3 .sh3-all:hover { background: var(--brand-700); }
.sh3-all__d { padding-left: 8px; margin-left: 2px; border-left: 1px solid var(--brand-300); font-variant-numeric: var(--numeric); }
@media (min-width: 900px) {
  .sh3-grid { grid-template-columns: minmax(0, 380px) minmax(0, 1fr); gap: var(--space-6); align-items: start; }
  .sh3-player { max-width: none; }
  .sh3-row { grid-template-columns: 3rem 68px minmax(0, 1fr) auto; gap: var(--space-3); padding: 14px var(--space-2) 14px 8px; }
  .sh3-n { font-size: 2rem; letter-spacing: -.03em; }
  .sh3-rt { font-size: var(--fs-title-lg); line-height: var(--lh-title); }
  .sh3-rd { font-size: var(--fs-title-md); }
}
'''


# ============================================================================ 4 · Tira numerada a todo el ancho
def opt4():
    p = "sh4"
    items = "".join(
        f'''<li class="{p}-item">
              <p class="{p}-nrow" aria-hidden="true"><span class="{p}-n">{i:02d}</span><span class="{p}-line"></span></p>
              <article class="{p}-card">
                <div class="{p}-photo">{img(x)}{tag(p, x)}{dur(p, x)}</div>
                <span class="{p}-shade" aria-hidden="true"></span>
                <h3 class="{p}-t">{link(p, x)}</h3>
              </article>
            </li>''' for i, x in enumerate(SHORTS, 1))
    # Barra de avance: un tramo por Short, del largo de su duración; se marcan los que están a la vista
    segs = "".join(f'<span class="{p}-seg{" is-jr" if x.get("jr") else ""}" style="flex-grow: {x["s"]}"></span>' for x in SHORTS)
    return f'''<section class="section {p}" aria-labelledby="s-shorts" data-module="M6" data-sh4>
        {head(p, arrows=True)}
        <div class="{p}-viewport" id="{p}-track" role="region" aria-label="Carril de Shorts, se desplaza de lado" tabindex="0">
          <ol class="{p}-track" role="list">{items}</ol>
        </div>
        <div class="{p}-foot"><span class="{p}-segs" aria-hidden="true">{segs}</span><p class="{p}-total">5 Shorts · {TOTAL_TXT} en total</p></div>
        <p class="{p}-note">{NOTE}</p>
        <script>
        (function () {{
          var s = document.querySelector('[data-sh4]'); if (!s) return;
          var t = s.querySelector('.{p}-viewport'), prev = s.querySelector('[data-sh-prev]'), next = s.querySelector('[data-sh-next]');
          var items = s.querySelectorAll('.{p}-item'), segs = s.querySelectorAll('.{p}-seg');
          var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
          function sync() {{
            var max = t.scrollWidth - t.clientWidth;
            s.classList.toggle('is-static', max <= 1);
            prev.disabled = t.scrollLeft <= 5; next.disabled = t.scrollLeft >= max - 5;
            var box = t.getBoundingClientRect();
            items.forEach(function (it, i) {{
              var r = it.getBoundingClientRect(), seen = Math.min(r.right, box.right) - Math.max(r.left, box.left);
              if (segs[i]) segs[i].classList.toggle('is-on', seen > r.width * 0.5);
            }});
          }}
          function step(d) {{
            var it = t.querySelector('.{p}-item'), gap = parseFloat(getComputedStyle(t.firstElementChild).columnGap) || 0;
            t.scrollBy({{ left: d * (it ? it.getBoundingClientRect().width + gap : t.clientWidth * .8), behavior: reduce.matches ? 'auto' : 'smooth' }});
          }}
          prev.addEventListener('click', function () {{ step(-1); }});
          next.addEventListener('click', function () {{ step(1); }});
          t.addEventListener('scroll', sync, {{ passive: true }});
          window.addEventListener('resize', sync); sync();
        }})();
        </script>
      </section>'''


CSS4 = common_css("sh4") + '''
/* ===== 4 · Tira numerada: los cinco a todo el ancho, título sobre la foto ===== */
.sh4-arrows { display: flex; gap: 6px; }
.sh4-arrow { display: grid; place-items: center; width: var(--touch-min); height: var(--touch-min); padding: 0; border: 1px solid var(--gray-200); border-radius: var(--radius-round);
  background: var(--white); color: var(--brand-600); cursor: pointer; transition: background var(--dur-base) var(--ease-out); }
.sh4-arrow:hover:not(:disabled) { background: var(--brand-50); border-color: var(--brand-100); }
.sh4-arrow:disabled { color: var(--gray-400); cursor: default; }
.sh4.is-static .sh4-arrows { display: none; }
.sh4-viewport { overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; scroll-padding-inline: 4px; margin: 0 -4px; padding: 4px; }
.sh4-viewport::-webkit-scrollbar { display: none; }
.sh4-track { display: flex; gap: var(--space-3); }
.sh4-item { flex: 0 0 min(64%, 260px); min-width: 0; display: flex; flex-direction: column; gap: 10px; scroll-snap-align: start; }
.sh4-nrow { display: flex; align-items: flex-end; gap: 10px; }
.sh4-n { font-size: clamp(2.75rem, 2rem + 2.4vw, 4.5rem); line-height: .8; letter-spacing: -.045em; font-weight: var(--fw-medium); color: var(--brand-600); font-variant-numeric: var(--numeric); }
.sh4-line { flex: 1; height: 2px; margin-bottom: 4px; background: var(--gray-900); }
.sh4-card { display: grid; overflow: hidden; }
.sh4-card > * { grid-area: 1 / 1; }
.sh4-card .sh4-photo { aspect-ratio: 9 / 16; }
.sh4-photo img { transition: scale var(--dur-slow, 300ms) var(--ease-out); }
.sh4-card:hover .sh4-photo img { scale: 1.04; }
.sh4-photo .sh4-tag { position: absolute; z-index: 2; top: 14px; left: 10px; }
.sh4-photo .sh4-dur { top: 16px; right: 10px; }
.sh4-shade { background: linear-gradient(to top, color-mix(in srgb, var(--brand-900) 92%, transparent) 0%, color-mix(in srgb, var(--brand-900) 72%, transparent) 30%, transparent 62%);
  position: relative; z-index: 1; pointer-events: none; }
.sh4-t { align-self: end; z-index: 2; padding: 0 14px 16px; color: var(--white); font-size: var(--fs-title-md); line-height: var(--lh-snug); letter-spacing: var(--ls-title); }
.sh4-card:hover .sh4-t a { text-decoration: underline; text-underline-offset: 3px; }
.sh4-foot { display: flex; align-items: center; gap: var(--space-2); margin-top: var(--space-2); }
.sh4-segs { flex: 1; display: flex; gap: 4px; }
.sh4-seg { flex-basis: 0; height: 4px; background: var(--gray-200); transition: background var(--dur-base) var(--ease-out); }
.sh4-seg.is-on { background: var(--brand-600); }
.sh4-seg.is-jr.is-on { background: var(--junior-600); }
.sh4-total { font-size: var(--fs-meta); color: var(--gray-600); white-space: nowrap; font-variant-numeric: var(--numeric); }
@media (min-width: 600px) { .sh4-item { flex-basis: calc((100% - 2 * var(--space-3)) / 2.5); } }
@media (min-width: 900px) { .sh4-item { flex-basis: calc((100% - 3 * var(--space-3)) / 3.6); } }
@media (min-width: 1200px) {
  .sh4-item { flex-basis: calc((100% - 4 * var(--space-3)) / 5); }
  .sh4-t { padding: 0 16px 18px; }
}
'''

OPTS = {
    1: ("Shorts, opción 1: uno grande y cuatro", opt1, CSS1),
    2: ("Shorts, opción 2: pared de Shorts", opt2, CSS2),
    3: ("Shorts, opción 3: reproductor con cola", opt3, CSS3),
    4: ("Shorts, opción 4: tira numerada", opt4, CSS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


start = SRC.index('<section class="section" aria-labelledby="s-shorts" data-module="M6">')
end = SRC.index("</section>", start) + len("</section>")
for n, (title, fn, css) in OPTS.items():
    body = fn()
    page = SRC[:start] + body + SRC[end:]
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{title} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en la opción {n}"
    assert body.count("<h2") == 1, f"h2 en la opción {n}"
    assert "Vistas" not in body, f"vistas en la opción {n}"
    for bad in ("uppercase", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "fw-bold", "fw-black",
                "fw-semibold", "box-shadow", "live-600", "chip-media"):
        assert bad not in body + css, f"{bad} en la opción {n}"
    (OUT / f"shorts-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
