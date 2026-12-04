#!/usr/bin/env python3
"""Opciones del módulo M4 «El show de las mañanas»: html/nueva/opciones/programa-1..4.html.
Problema: el hero ya muestra el último programa y su carril «Videos anteriores»; el M4 actual repetía
lo mismo. Cada opción aporta información nueva y no reusa ni el video del hero ni su carril:
  1 · Guía por tramos del último programa (minutos que llevan a cada tema)
  2 · Archivo por semanas (programas completos de días anteriores, sin el de hoy)
  3 · Lo que dijo la mesa (frases del programa con su autor y el minuto)
  4 · Cómo y cuándo verlo (horario, escaleta, dónde verlo y archivo reducido)
Toma la Home generada (html/nueva/index.html), sustituye solo la sección M4 y añade el CSS de la opción
en un <style> propio con prefijo .smN-. No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_programa_opciones.py"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"


def ico(name, cls="icon icon--sm"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def head(p, link_text="Todos los programas", href="videos.html#programas"):
    return (f'<div class="{p}-head"><h2 class="{p}-h2" id="m4">El show de las mañanas</h2>'
            f'<a class="{p}-more" href="{href}">{link_text}{ico("caret-right")}</a></div>')


def common_css(p):
    """Piezas comunes, repetidas con el prefijo de cada opción para que cada archivo sea autónomo."""
    return f'''
/* ---- {p}: base del módulo (Inter 400/500, sin mayúsculas sostenidas) ---- */
.{p} {{ color: var(--gray-900); font-family: var(--font-text); }}
.{p} :where(h2, h3, h4, p, ol, ul, figure, blockquote) {{ margin: 0; }}
.{p} :where(h2, h3, h4) {{ font-family: var(--font-text); font-weight: var(--fw-medium); text-wrap: balance; }}
.{p} :where(ol, ul) {{ padding: 0; list-style: none; }}
.{p} a:focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
.{p}-head {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 var(--space-2);
  margin-bottom: var(--space-3); padding-top: var(--space-1); border-top: var(--border-rule) solid var(--gray-900); }}
.{p}-h2 {{ font-size: var(--fs-section); line-height: var(--lh-title); letter-spacing: var(--ls-display); }}
.{p}-more {{ display: inline-flex; align-items: center; gap: var(--space-half); min-height: var(--touch-min); color: var(--brand-600);
  font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; }}
.{p}-more:hover {{ text-decoration: underline; text-underline-offset: 3px; }}
/* Etiqueta tipo pegatina, inclinada */
.{p}-tag {{ display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; background: var(--brand-600); color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; font-variant-numeric: var(--numeric); }}
/* Tira que «tapa» una palabra */
.{p}-strip {{ display: inline-block; padding: .02em .16em .06em; margin-inline: -.04em; background: var(--brand-600); color: var(--white); rotate: -2deg;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }}
.{p}-strip--paper {{ background: var(--white); color: var(--brand-600); }}
/* Cinta kraft: material, nunca lleva texto */
.{p}-tape {{ position: absolute; display: block; width: 88px; height: 24px; background: var(--cb-tape); pointer-events: none; }}
.{p}-note {{ margin-top: var(--space-2); font-size: var(--fs-label); color: var(--gray-600); }}
'''


# ============================================================================ 1 · Guía por tramos
TOTAL = 112 * 60 + 10  # 1:52:10, dato de ejemplo
TRAMOS = [
    (0, "Apertura: lo que dejó el fin de semana", "Resultados de la Fecha 19, la tabla y lo que se juega esta semana."),
    (12 * 60 + 40, "El refuerzo que nadie esperaba: quién es y qué le da a Junior", "Su recorrido, su posición y dónde encaja en el once."),
    (43 * 60 + 15, "Pasto 0, Junior 1: el gol, el orden y lo que faltó", "La jugada del gol, el bloque bajo del segundo tiempo y los cambios."),
    (65 * 60 + 30, "Selección: Chile el martes y el once que se viene", "Quién llega en mejor momento y las dudas en la defensa."),
    (86 * 60 + 50, "El debate de los oyentes: ¿le alcanza a Junior para los ocho?", "Mensajes y llamadas al aire hasta el cierre."),
]


def fmt(s):
    h, r = divmod(s, 3600)
    m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def iso(s):
    h, r = divmod(s, 3600)
    m, s = divmod(r, 60)
    return f"PT{h}H{m}M{s}S" if h else f"PT{m}M{s}S"


def opt1():
    p = "sm1"
    items = []
    for i, (ini, t, d) in enumerate(TRAMOS):
        fin = TRAMOS[i + 1][0] if i + 1 < len(TRAMOS) else TOTAL
        dur = round((fin - ini) / 60)
        left = ini / TOTAL * 100
        width = (fin - ini) / TOTAL * 100
        items.append(f'''<li class="{p}-item">
            <a class="{p}-link" href="video.html?t={ini}">
              <span class="{p}-time"><time datetime="{iso(ini)}">{fmt(ini)}</time></span>
              <span class="{p}-body">
                <span class="{p}-t">{t}</span>
                <span class="{p}-d">{d}</span>
                <span class="{p}-track" aria-hidden="true"><span class="{p}-slice" style="left:{left:.1f}%;width:{width:.1f}%"></span></span>
              </span>
              <span class="{p}-len">{dur} min</span>
              <span class="visually-hidden">: ver el programa desde el minuto {fmt(ini)}</span>
            </a>
          </li>''')
    return f'''<section class="section {p}" aria-labelledby="m4" data-module="M4">
        {head(p, "Programas anteriores", "en-vivo.html#episodios")}
        <div class="{p}-wrap">
          <div class="{p}-intro">
            <span class="{p}-tape {p}-tape--a" aria-hidden="true"></span>
            <p class="{p}-tag">Último programa · 1:52:10</p>
            <h3 class="{p}-lead">Vaya directo al tema que <span class="{p}-strip {p}-strip--paper">le interesa</span></h3>
            <p class="{p}-dek">El programa de hoy, partido en cinco tramos. Cada uno abre el video justo en ese minuto.</p>
            <p class="{p}-count"><span class="{p}-count__n">5</span><span class="{p}-count__l">tramos<br>en 1 h 52 min</span></p>
          </div>
          <div class="{p}-guide">
            <ol class="{p}-list" role="list" aria-label="Tramos del último programa">
          {"".join(items)}
            </ol>
            <p class="{p}-note">Tramos, minutos y duración: dato de ejemplo.</p>
          </div>
        </div>
      </section>'''


CSS1 = common_css("sm1") + '''
/* ===== 1 · Guía por tramos: el índice del programa, sin volver a mostrar el video ===== */
.sm1-wrap { display: grid; gap: var(--space-3); }
.sm1-intro { position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2);
  padding: var(--space-4) var(--space-3) var(--space-3); background: var(--brand-600); color: var(--white); }
.sm1-tape--a { top: -10px; right: 22px; rotate: 8deg; }
.sm1-intro .sm1-tag { background: var(--white); color: var(--brand-600); }
.sm1-lead { font-size: clamp(1.75rem, 1.4rem + 1.4vw, 2.5rem); line-height: 1.05; letter-spacing: -.03em; max-width: 14ch; }
.sm1-dek { font-size: var(--fs-body); line-height: 1.5; color: rgba(255,255,255,.88); max-width: 34ch; }
.sm1-count { display: flex; align-items: flex-end; gap: var(--space-1); margin-top: auto; padding-top: var(--space-2); border-top: 1px solid rgba(255,255,255,.35); width: 100%; }
.sm1-count__n { font-size: 4rem; line-height: .85; letter-spacing: -.04em; font-variant-numeric: var(--numeric); }
.sm1-count__l { font-size: var(--fs-meta); line-height: 1.25; color: rgba(255,255,255,.85); padding-bottom: 4px; }
.sm1-list { border-top: 1px solid var(--gray-200); }
.sm1-item { border-bottom: 1px solid var(--gray-200); }
.sm1-link { display: grid; grid-template-columns: 5.5rem minmax(0, 1fr) auto; gap: 4px var(--space-2); align-items: start;
  min-height: var(--touch-min); padding: var(--space-2) var(--space-1); color: inherit; text-decoration: none; transition: background var(--dur-fast) var(--ease-out); }
.sm1-link:hover { background: var(--brand-50); }
.sm1-link:hover .sm1-t { text-decoration: underline; text-underline-offset: 3px; text-decoration-color: var(--brand-300); }
.sm1-link:focus-visible { outline-offset: -2px; }
.sm1-time { font-size: 1.5rem; line-height: 1.1; letter-spacing: -.02em; color: var(--brand-600); font-variant-numeric: var(--numeric); }
.sm1-body { display: grid; gap: 4px; min-width: 0; }
.sm1-t { font-size: var(--fs-title-md); line-height: var(--lh-snug); font-weight: var(--fw-medium); letter-spacing: var(--ls-title); }
.sm1-d { font-size: var(--fs-meta); line-height: 1.45; color: var(--gray-700); }
.sm1-track { position: relative; display: block; height: 4px; margin-top: var(--space-1); background: var(--gray-200); }
.sm1-slice { position: absolute; top: 0; bottom: 0; background: var(--brand-600); }
.sm1-len { font-size: var(--fs-meta); color: var(--gray-600); font-variant-numeric: var(--numeric); padding-top: 6px; white-space: nowrap; }
@media (max-width: 599px) {
  .sm1-link { grid-template-columns: minmax(0, 1fr) auto; padding-inline: 0; }
  .sm1-time { grid-column: 1; font-size: 1.25rem; }
  .sm1-len { grid-column: 2; grid-row: 1; }
  .sm1-body { grid-column: 1 / -1; }
}
@media (min-width: 900px) {
  .sm1-wrap { grid-template-columns: minmax(0, 300px) minmax(0, 1fr); gap: var(--space-4); align-items: stretch; }
  .sm1-intro { padding: var(--space-5) var(--space-3) var(--space-3); }
}
'''


# ============================================================================ 2 · Archivo por semanas
SEMANAS = [
    ("Semana del 9 al 13 de noviembre", [
        ("2026-11-13", "Vie", "13", "Viernes de mercado: los nombres que suenan para 2027", "1:54:02", False),
        ("2026-11-12", "Jue", "12", "Pasto 0, Junior 1: la lectura del partido", "1:58:40", True),
        ("2026-11-11", "Mié", "11", "Día de partido: la previa de Pasto vs. Junior", "1:49:15", False),
        ("2026-11-10", "Mar", "10", "La lista para Perú y Chile, nombre por nombre", "1:51:33", False),
        ("2026-11-09", "Lun", "9", "Lo que dejó la Fecha 19 y la carrera por los ocho", "1:47:20", False),
    ]),
    ("Semana del 2 al 6 de noviembre", [
        ("2026-11-06", "Vie", "6", "Viernes de clásico: lo que se juega Junior ante Nacional", "1:51:20", False),
        ("2026-11-05", "Jue", "5", "Un exjugador de Junior en el estudio: dos horas de historias", "1:46:05", False),
        ("2026-11-04", "Mié", "4", "Media Liga: qué equipo juega mejor y cuál suma más", "1:52:48", False),
        ("2026-11-03", "Mar", "3", "Lo que necesita Junior para meterse entre los ocho", "1:50:10", False),
        ("2026-11-02", "Lun", "2", "La Fecha 18 en cinco jugadas", "1:48:30", False),
    ]),
]
DIA_LARGO = {"Lun": "lunes", "Mar": "martes", "Mié": "miércoles", "Jue": "jueves", "Vie": "viernes"}


def opt2():
    p = "sm2"
    weeks = []
    for wi, (wt, dias) in enumerate(SEMANAS):
        cells = []
        for (dt, d, n, t, dur, top) in dias:
            mes = "noviembre"
            badge = f'<span class="{p}-badge" aria-hidden="true">El más visto</span>' if top else ""
            tape = f'<span class="{p}-tape {p}-tape--top" aria-hidden="true"></span>' if top else ""
            extra = '<span class="visually-hidden"> (el más visto de la semana)</span>' if top else ""
            cells.append(f'''<li class="{p}-day{' is-top' if top else ''}">{tape}{badge}
              <a class="{p}-link" href="video.html">
                <span class="{p}-date"><time datetime="{dt}"><span class="{p}-wd">{d}</span><span class="{p}-n">{n}</span><span class="visually-hidden"> de {mes}</span></time></span>
                <span class="{p}-t">{t}</span>
                <span class="{p}-dur">{ico("play-fill", "icon " + p + "-play")}<span class="visually-hidden">Programa completo, duración: </span>{dur}</span>{extra}
              </a>
            </li>''')
        weeks.append(f'''<div class="{p}-week">
            <h3 class="{p}-wt" id="m4-s{wi}">{wt}</h3>
            <ol class="{p}-grid" role="list" aria-labelledby="m4-s{wi}">
            {"".join(cells)}
            </ol>
          </div>''')
    return f'''<section class="section {p}" aria-labelledby="m4" data-module="M4">
        {head(p, "Archivo completo", "en-vivo.html#episodios")}
        <div class="{p}-top">
          <p class="{p}-tag">Programas completos</p>
          <p class="{p}-lead">¿Se perdió un día? Aquí están <span class="{p}-strip">los de antes</span>, de lunes a viernes.</p>
        </div>
        {"".join(weeks)}
        <p class="{p}-note">Títulos, duraciones y «el más visto»: dato de ejemplo. El programa de hoy está arriba, en la portada.</p>
      </section>'''


CSS2 = common_css("sm2") + '''
/* ===== 2 · Archivo por semanas: la fecha manda, el video no ===== */
.sm2-top { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2) var(--space-3); margin-bottom: var(--space-4); }
.sm2-lead { flex: 1 1 22rem; font-size: var(--fs-title-lg); line-height: 1.25; letter-spacing: var(--ls-title); color: var(--gray-900); }
.sm2-week + .sm2-week { margin-top: var(--space-4); }
.sm2-wt { margin-bottom: var(--space-1); font-size: var(--fs-meta); line-height: 1.3; color: var(--gray-600); }
.sm2-grid { display: grid; border-top: 1px solid var(--gray-900); }
.sm2-day { position: relative; border-bottom: 1px solid var(--gray-200); }
.sm2-link { display: grid; grid-template-columns: 3.5rem minmax(0, 1fr) auto; align-items: center; gap: var(--space-2);
  min-height: 64px; padding: var(--space-1) var(--space-1) var(--space-1) 0; color: inherit; text-decoration: none; transition: background var(--dur-fast) var(--ease-out); }
.sm2-link:hover { background: var(--brand-50); }
.sm2-link:hover .sm2-t { text-decoration: underline; text-underline-offset: 3px; text-decoration-color: var(--brand-300); }
.sm2-link:focus-visible { outline-offset: -2px; }
.sm2-date time { display: grid; justify-items: start; }
.sm2-wd { font-size: var(--fs-label); line-height: 1.2; color: var(--gray-600); }
.sm2-n { font-size: 2.25rem; line-height: 1; letter-spacing: -.04em; color: var(--brand-600); font-variant-numeric: var(--numeric); }
.sm2-t { font-size: var(--fs-ui); line-height: 1.35; font-weight: var(--fw-medium); }
.sm2-dur { display: inline-flex; align-items: center; gap: 4px; font-size: var(--fs-label); color: var(--gray-600); font-variant-numeric: var(--numeric); white-space: nowrap; }
.sm2-play { width: 12px; height: 12px; color: var(--brand-600); }
/* El más visto: bloque azul liso con pegatina y cinta */
.sm2-day.is-top { background: var(--brand-600); }
.sm2-day.is-top .sm2-link { color: var(--white); padding-left: var(--space-1); }
.sm2-day.is-top .sm2-link:hover { background: var(--brand-700); }
.sm2-day.is-top .sm2-wd, .sm2-day.is-top .sm2-dur { color: rgba(255,255,255,.85); }
.sm2-day.is-top .sm2-n, .sm2-day.is-top .sm2-play { color: var(--white); }
.sm2-day.is-top .sm2-link:focus-visible { outline-color: var(--white); }
.sm2-badge { position: absolute; z-index: 2; right: var(--space-1); top: -14px; display: grid; place-items: center; width: 64px; height: 64px; border-radius: 50%;
  background: var(--white); color: var(--brand-600); border: 1px solid var(--gray-200); font-size: var(--fs-label); line-height: 1.1; text-align: center; padding: 6px; rotate: 8deg; pointer-events: none; }
.sm2-tape--top { display: none; }
@media (max-width: 599px) {
  .sm2-day.is-top .sm2-link { padding-right: 72px; }
  .sm2-link { grid-template-columns: 3rem minmax(0, 1fr); }
  .sm2-dur { grid-column: 2; }
}
@media (min-width: 900px) {
  .sm2-grid { grid-template-columns: repeat(5, minmax(0, 1fr)); border-top: 0; gap: 0; }
  .sm2-day { border-bottom: 0; border-top: 1px solid var(--gray-900); }
  .sm2-day + .sm2-day { border-left: 1px solid var(--gray-200); }
  .sm2-day.is-top + .sm2-day { border-left-color: transparent; }
  .sm2-link { grid-template-columns: 1fr; align-content: start; align-items: start; gap: var(--space-1); height: 100%; min-height: 216px;
    padding: var(--space-2) var(--space-2) var(--space-2); }
  .sm2-day.is-top .sm2-link { padding-left: var(--space-2); }
  .sm2-n { font-size: 4rem; line-height: .9; }
  .sm2-wd { font-size: var(--fs-meta); }
  .sm2-dur { margin-top: auto; }
  .sm2-link { grid-template-rows: auto 1fr auto; }
  .sm2-badge { right: -10px; top: -22px; }
  .sm2-tape--top { display: block; left: 18px; bottom: -10px; rotate: -6deg; z-index: 2; }
}
'''


# ============================================================================ 3 · Lo que dijo la mesa
def opt3():
    p = "sm3"
    return f'''<section class="section {p}" aria-labelledby="m4" data-module="M4">
        {head(p, "Programas anteriores", "en-vivo.html#episodios")}
        <p class="{p}-intro">Tres frases del último programa, con quién las dijo y en qué minuto.</p>
        <div class="{p}-grid">
          <figure class="{p}-main">
            <p class="{p}-tag">Minuto 43:50</p>
            <blockquote class="{p}-q {p}-q--main"><p>«A este equipo no le falta fútbol: le falta <span class="{p}-strip {p}-strip--paper">creérsela</span> fuera de casa.»</p></blockquote>
            <figcaption class="{p}-who">
              <span class="{p}-face"><img src="assets/img/js-1.webp" alt="" width="1715" height="917" loading="lazy" decoding="async" style="object-position: 60% 30%"></span>
              <span class="{p}-name">Juan Salvador Bárcena<span class="{p}-role">Presentador</span></span>
            </figcaption>
            <a class="{p}-go" href="video.html?t=2630">Ver este momento{ico("caret-right")}<span class="visually-hidden">, minuto 43:50</span></a>
          </figure>
          <div class="{p}-side">
            <figure class="{p}-card">
              <span class="{p}-tape {p}-tape--a" aria-hidden="true"></span>
              <blockquote class="{p}-q"><p>«En Pasto se gana con orden, no con lujos. Junior lo entendió en el segundo tiempo.»</p></blockquote>
              <figcaption class="{p}-who">
                <span class="{p}-face {p}-face--sm"><img src="assets/img/invitado-estudio.webp" alt="" width="354" height="354" loading="lazy" decoding="async" style="object-position: 50% 30%"></span>
                <span class="{p}-name">Invitado del día<span class="{p}-role">Exjugador de Junior</span></span>
              </figcaption>
              <a class="{p}-go {p}-go--ink" href="video.html?t=3070">Minuto 51:10{ico("caret-right")}<span class="visually-hidden">: ver este momento</span></a>
            </figure>
            <figure class="{p}-card">
              <span class="{p}-tape {p}-tape--b" aria-hidden="true"></span>
              <blockquote class="{p}-q"><p>«Seis puntos de distancia y todavía quedan fechas. Yo sí firmo que entramos a los ocho.»</p></blockquote>
              <figcaption class="{p}-who">
                <span class="{p}-face {p}-face--sm {p}-face--msg" aria-hidden="true">{ico("dots-three-fill", "icon")}</span>
                <span class="{p}-name">Un oyente desde Soledad<span class="{p}-role">Mensaje leído al aire</span></span>
              </figcaption>
              <a class="{p}-go {p}-go--ink" href="video.html?t=5465">Minuto 1:31:05{ico("caret-right")}<span class="visually-hidden">: ver este momento</span></a>
            </figure>
          </div>
        </div>
        <p class="{p}-note">Frases y minutos: dato de ejemplo para la propuesta. En producción se eligen del programa del día.</p>
      </section>'''


CSS3 = common_css("sm3") + '''
/* ===== 3 · Lo que dijo la mesa: la palabra es la protagonista ===== */
.sm3-intro { margin: calc(-1 * var(--space-1)) 0 var(--space-3); font-size: var(--fs-body); color: var(--gray-700); }
.sm3-grid { display: grid; gap: var(--space-4); }
.sm3-main { position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-3);
  padding: var(--space-5) var(--space-3) var(--space-3); background: var(--brand-600); color: var(--white); }
.sm3-main .sm3-tag { position: absolute; top: -14px; left: var(--space-3); background: var(--white); color: var(--brand-600); border: 1px solid var(--brand-100); }
.sm3-q p { quotes: none; }
.sm3-q--main p { font-size: clamp(1.75rem, 1.3rem + 1.9vw, 2.75rem); line-height: 1.08; letter-spacing: -.03em; font-weight: var(--fw-medium); max-width: 18ch; text-wrap: balance; }
.sm3-who { display: flex; align-items: center; gap: 12px; margin-top: auto; }
.sm3-face { flex: none; display: block; width: 64px; height: 64px; border-radius: 50%; overflow: hidden; background: var(--white); border: 2px solid var(--white); }
.sm3-face img { width: 100%; height: 100%; object-fit: cover; }
.sm3-face--sm { width: 48px; height: 48px; border: 1px solid var(--gray-200); }
.sm3-face--msg { display: grid; place-items: center; background: var(--brand-50); color: var(--brand-600); }
.sm3-name { display: grid; font-size: var(--fs-body); line-height: 1.3; font-weight: var(--fw-medium); }
.sm3-role { font-size: var(--fs-meta); font-weight: var(--fw-regular); color: rgba(255,255,255,.85); }
.sm3-go { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); padding-inline: var(--space-2); border-radius: var(--radius-ctrl);
  background: var(--white); color: var(--brand-600); font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; font-variant-numeric: var(--numeric); }
.sm3-go:hover { background: var(--brand-50); }
.sm3-main .sm3-go:focus-visible { outline-color: var(--white); }
.sm3-side { display: grid; gap: var(--space-4); align-content: start; }
.sm3-card { position: relative; display: grid; gap: var(--space-2); padding: var(--space-3) var(--space-3) var(--space-2); background: var(--white); border: 1px solid var(--gray-200); }
.sm3-tape--a { top: -11px; left: 28px; rotate: -5deg; }
.sm3-tape--b { top: -11px; right: 28px; rotate: 6deg; }
.sm3-card .sm3-q p { font-size: var(--fs-title-md); line-height: 1.35; letter-spacing: var(--ls-title); color: var(--gray-900); }
.sm3-card .sm3-role { color: var(--gray-600); }
.sm3-go--ink { justify-self: start; padding-inline: 0; background: none; }
.sm3-go--ink:hover { background: none; text-decoration: underline; text-underline-offset: 3px; }
@media (min-width: 900px) {
  .sm3-grid { grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); gap: var(--space-4); align-items: stretch; }
  .sm3-main { padding: var(--space-6) var(--space-4) var(--space-4); }
  .sm3-side { gap: var(--space-4); padding-top: var(--space-1); }
}
'''


# ============================================================================ 4 · Cómo y cuándo verlo
ESCALETA = [
    ("10:00", "Apertura y titulares", "Lo que pasó anoche y lo que se juega hoy"),
    ("10:30", "Junior en primer plano", "Análisis, plantel y la previa del próximo partido"),
    ("11:00", "Selección y mercado", "Convocatoria, rivales y fichajes"),
    ("11:30", "El debate de los oyentes", "Llamadas y mensajes al aire hasta las 12:00 m."),
]
ARCHIVO4 = [
    ("2026-11-13", "Vie 13 nov", "Viernes de mercado: los nombres que suenan para 2027", "1:54:02"),
    ("2026-11-12", "Jue 12 nov", "Pasto 0, Junior 1: la lectura del partido", "1:58:40"),
    ("2026-11-11", "Mié 11 nov", "Día de partido: la previa de Pasto vs. Junior", "1:49:15"),
]


def opt4():
    p = "sm4"
    dias = "".join(f'<li class="{p}-dot{" is-on" if on else ""}"><abbr title="{t}">{l}</abbr></li>'
                   for l, t, on in [("L", "lunes", 1), ("M", "martes", 1), ("M", "miércoles", 1), ("J", "jueves", 1),
                                    ("V", "viernes", 1), ("S", "sábado, sin programa", 0), ("D", "domingo, sin programa", 0)])
    esc = "".join(f'<li class="{p}-row"><time class="{p}-h" datetime="{h}">{h}</time><span class="{p}-rb"><span class="{p}-rt">{t}</span><span class="{p}-rd">{d}</span></span></li>'
                  for h, t, d in ESCALETA)
    arch = "".join(f'<li><a class="{p}-alink" href="video.html"><time class="{p}-ad" datetime="{dt}">{dd}</time><span class="{p}-at">{t}</span><span class="{p}-adur"><span class="visually-hidden">Duración: </span>{dur}</span></a></li>'
                   for dt, dd, t, dur in ARCHIVO4)
    return f'''<section class="section {p}" aria-labelledby="m4" data-module="M4">
        {head(p, "Todos los programas", "videos.html#programas")}
        <div class="{p}-grid">
          <div class="{p}-when">
            <div class="{p}-photo">
              <img src="assets/img/js-1.webp" alt="Juan Salvador Bárcena ante el micrófono azul de Habla Deportes, con las manos sobre la boca en gesto de sorpresa" width="1715" height="917" loading="lazy" decoding="async">
              <span class="{p}-tape {p}-tape--a" aria-hidden="true"></span>
              <p class="{p}-tag {p}-tag--photo">Con Juan Salvador Bárcena</p>
            </div>
            <h3 class="{p}-lead">De lunes a viernes, de <span class="{p}-strip">10:00 a. m.</span> a 12:00 m.</h3>
            <ul class="{p}-week" role="list" aria-label="Días con programa">{dias}</ul>
            <p class="{p}-next"><span class="{p}-next__l">Próximo programa</span><span class="{p}-next__v"><time datetime="2026-11-17T10:00">Martes 17 de noviembre, 10:00 a. m.</time></span><span class="{p}-next__d">Con la previa de Chile vs. Colombia, que se juega ese día a las 6:00 p. m.</span></p>
          </div>
          <div class="{p}-how">
            <h3 class="{p}-sub">Así va cada mañana</h3>
            <ol class="{p}-rundown" role="list">{esc}</ol>
            <h3 class="{p}-sub">Dónde verlo</h3>
            <ul class="{p}-where" role="list">
              <li><a class="{p}-w" href="en-vivo.html"><span class="{p}-wi">{ico("monitor-play-fill", "icon")}</span><span class="{p}-wb"><span class="{p}-wt">En vivo, aquí en la web</span><span class="{p}-wd">Video y chat mientras está al aire</span></span>{ico("caret-right")}</a></li>
              <li><a class="{p}-w" href="https://www.youtube.com/" target="_blank" rel="noopener"><span class="{p}-wi">{ico("youtube-logo", "icon")}</span><span class="{p}-wb"><span class="{p}-wt">En YouTube</span><span class="{p}-wd">Suscríbase y reciba el aviso cuando empiece</span></span>{ico("arrow-up-right")}<span class="visually-hidden"> (se abre en una pestaña nueva)</span></a></li>
            </ul>
          </div>
        </div>
        <div class="{p}-archive">
          <h3 class="{p}-sub">Programas anteriores</h3>
          <ol class="{p}-alist" role="list">{arch}</ol>
        </div>
        <p class="{p}-note">Horario y escaleta según el programa; títulos, duraciones y partido del martes: dato de ejemplo.</p>
      </section>'''


CSS4 = common_css("sm4") + '''
/* ===== 4 · Cómo y cuándo verlo: módulo de servicio, archivo reducido a tres líneas ===== */
.sm4-grid { display: grid; gap: var(--space-4); }
.sm4-when { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); min-width: 0; }
.sm4-photo { position: relative; width: 100%; aspect-ratio: 16 / 9; margin-bottom: var(--space-2); rotate: -1.5deg; background: var(--gray-100); }
.sm4-photo img { width: 100%; height: 100%; object-fit: cover; object-position: 60% 35%; }
.sm4-tape--a { top: -10px; left: 50%; translate: -50% 0; rotate: 3deg; }
.sm4-tag--photo { position: absolute; left: var(--space-2); bottom: -14px; }
.sm4-lead { margin-top: var(--space-1); font-size: clamp(1.75rem, 1.35rem + 1.6vw, 2.5rem); line-height: 1.08; letter-spacing: -.03em; max-width: 16ch; }
.sm4-week { display: flex; gap: 6px; }
.sm4-dot { display: grid; place-items: center; width: 36px; height: 36px; border: 1px solid var(--gray-200); color: var(--gray-600); font-size: var(--fs-meta); }
.sm4-dot.is-on { background: var(--brand-600); border-color: var(--brand-600); color: var(--white); }
.sm4-dot abbr { text-decoration: none; }
.sm4-next { display: grid; gap: 2px; width: 100%; margin-top: var(--space-1); padding: var(--space-2); background: var(--brand-50); border-left: var(--border-active) solid var(--brand-600); }
.sm4-next__l { font-size: var(--fs-meta); color: var(--gray-600); }
.sm4-next__v { font-size: var(--fs-title-md); line-height: 1.3; font-weight: var(--fw-medium); color: var(--brand-600); }
.sm4-next__d { font-size: var(--fs-meta); line-height: 1.45; color: var(--gray-700); }
.sm4-how { display: grid; gap: var(--space-2); align-content: start; min-width: 0; }
.sm4-sub { font-size: var(--fs-title-sm); line-height: 1.3; color: var(--gray-900); }
.sm4-how .sm4-sub + * { margin-top: -4px; }
.sm4-how .sm4-sub:not(:first-child) { margin-top: var(--space-2); }
.sm4-rundown { border-top: 1px solid var(--gray-900); }
.sm4-row { display: grid; grid-template-columns: 4rem minmax(0, 1fr); gap: var(--space-2); padding: 12px 0; border-bottom: 1px solid var(--gray-200); }
.sm4-h { font-size: 1.375rem; line-height: 1.1; letter-spacing: -.02em; color: var(--brand-600); font-variant-numeric: var(--numeric); }
.sm4-rb { display: grid; gap: 2px; }
.sm4-rt { font-size: var(--fs-body); line-height: 1.3; font-weight: var(--fw-medium); }
.sm4-rd { font-size: var(--fs-meta); line-height: 1.4; color: var(--gray-700); }
.sm4-where { display: grid; gap: var(--space-1); }
.sm4-w { display: flex; align-items: center; gap: 12px; min-height: 64px; padding: 10px var(--space-2); border: 1px solid var(--gray-200); color: var(--gray-900); text-decoration: none; transition: background var(--dur-fast) var(--ease-out), border-color var(--dur-fast) var(--ease-out); }
.sm4-w:hover { background: var(--brand-50); border-color: var(--brand-300); }
.sm4-wi { flex: none; display: grid; place-items: center; width: 40px; height: 40px; border-radius: 50%; background: var(--brand-600); color: var(--white); }
.sm4-wb { flex: 1; display: grid; gap: 2px; min-width: 0; }
.sm4-wt { font-size: var(--fs-body); line-height: 1.3; font-weight: var(--fw-medium); }
.sm4-wd { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-600); }
.sm4-w > .icon { flex: none; color: var(--brand-600); }
.sm4-archive { margin-top: var(--space-4); }
.sm4-archive .sm4-sub { margin-bottom: var(--space-1); }
.sm4-alist { border-top: 1px solid var(--gray-900); }
.sm4-alist li { border-bottom: 1px solid var(--gray-200); }
.sm4-alink { display: grid; grid-template-columns: 6.5rem minmax(0, 1fr) auto; gap: var(--space-2); align-items: baseline; min-height: var(--touch-min); padding: 12px 0; color: inherit; text-decoration: none; }
.sm4-alink:hover .sm4-at { text-decoration: underline; text-underline-offset: 3px; color: var(--brand-600); }
.sm4-ad { font-size: var(--fs-meta); color: var(--gray-600); font-variant-numeric: var(--numeric); }
.sm4-at { font-size: var(--fs-body); line-height: 1.35; font-weight: var(--fw-medium); }
.sm4-adur { font-size: var(--fs-meta); color: var(--gray-600); font-variant-numeric: var(--numeric); }
@media (max-width: 599px) {
  .sm4-alink { grid-template-columns: minmax(0, 1fr) auto; gap: 2px var(--space-2); }
  .sm4-ad { grid-column: 1; }
  .sm4-adur { grid-column: 2; grid-row: 1; }
  .sm4-at { grid-column: 1 / -1; }
}
@media (min-width: 900px) {
  .sm4-grid { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: var(--space-5); }
}
'''

OPTS = {
    1: ("El show de las mañanas, opción 1: guía por tramos", opt1, CSS1),
    2: ("El show de las mañanas, opción 2: archivo por semanas", opt2, CSS2),
    3: ("El show de las mañanas, opción 3: lo que dijo la mesa", opt3, CSS3),
    4: ("El show de las mañanas, opción 4: cómo y cuándo verlo", opt4, CSS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


start = SRC.index('<section class="section" aria-labelledby="m4" data-module="M4">')
end = SRC.index("</section>", start) + len("</section>")
for n, (title, fn, css) in OPTS.items():
    page = SRC[:start] + fn() + SRC[end:]
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{title} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en la opción {n}"
    for bad in ("TikTok", "WhatsApp", "radio.html", "uppercase", "font-weight: 7", "font-weight: 8", "font-weight: 9"):
        assert bad not in fn() + css, f"{bad} en la opción {n}"
    (OUT / f"programa-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
