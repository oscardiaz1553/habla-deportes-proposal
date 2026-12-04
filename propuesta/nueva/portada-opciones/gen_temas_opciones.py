#!/usr/bin/env python3
"""Tramo de la Home que reemplaza a M8 «El programa en vivo» y M8b «Noticias por tema»:
html/nueva/opciones/temas-1..4.html.

Decisiones tomadas: M8 desaparece (repetía hero, M4 y la tira de video) y M8b se parte en TRES secciones
independientes: Fútbol colombiano, Europa y Colombianos en el exterior. Cada una con su rótulo unificado
(.section-head, mismo estilo y alto que «Selección Colombia»), «Ver todo» a noticias.html?tema=…, una pieza
principal y titulares de apoyo. Solo noticias del tema: nada de resultados, tabla, Junior, Selección,
mercado, Shorts ni programa.

Fotos: la Home ya usa todo el banco (el build falla si una foto sale dos veces), así que las tres
secciones van sin foto. Lo visual sale de los recursos de la casa, copiados de pages.css:
  - tira azul irregular tras una palabra (.cb__strip, el «nadie» del hero; .mkt-t);
  - etiqueta inclinada (.sel-tag, -3 grados) y su versión papel;
  - papel pegado (.sel-next, +2 grados) con cinta kraft (--cb-tape);
  - pegatina circular con escudo (.sel-st-c / .mkt-std): escudos de la Liga, que no cuentan como foto;
  - filas separadas por filete de 1 px (.mkt-slip, .sel-li) y subrayado al pasar el cursor (offset 4 px);
  - indicador de tres tramos (relleno, medio, vacío) con su texto, el de los estados del mercado;
  - disco azul con play para los videos (.sel-vid).
Iconos del sprite de la página (globe, map-pin, calendar-blank, play-fill, caret-right): nada nuevo.
Cuatro ideas:
  1 · Un sistema, tres compases: mismas piezas, retícula distinta por tema (7/5, cuatro columnas, titular
      a lo ancho)
  2 · Alternancia con pegatina: principal y titulares se cruzan de lado tema a tema; la pegatina hace de
      imagen (escudos, globo, alfiler)
  3 · Fútbol colombiano en grande y dúo Europa | Exterior
  4 · Cada tema con su lenguaje: recortes pegados (Fútbol colombiano), orden numerado (Europa) y por país
      con indicador de rol (Exterior)
Datos de ejemplo: titulares de M8b/data-ejemplo.json (sin nombres reales) más un video por tema.
Toma html/nueva/index.html, sustituye solo M8 + M8b y añade el CSS de la opción en un <style> propio
(.tN-). No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_temas_opciones.py"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"

TORN = "polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%)"  # .cb__strip
NOTE = "Notas, horas y datos de las tres secciones: de ejemplo, sin nombres reales."
USED_ICONS = set()


def ico(name, cls="icon icon--sm"):
    USED_ICONS.add(name)
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


# ---------------------------------------------------------------- datos de ejemplo (hoy: vie 6 nov 2026)
TEMAS = {
    "fc": dict(id="t-fc", title="Fútbol colombiano", slug="futbol-colombiano"),
    "eu": dict(id="t-eu", title="Europa", slug="europa"),
    "ex": dict(id="t-ex", title="Colombianos en el exterior", slug="colombianos-exterior"),
}
FC = [
    dict(tag="Análisis", t="Abajo de la tabla: cuatro equipos y un descenso que ya se calcula", w="descenso",
         d="Con 15 puntos el último y 18 el 19.º, la tabla del promedio empieza a pesar más que la de la Liga.",
         iso="2026-11-06T08:00-05:00", when="Hace 3 horas", x="4 min de lectura", crests=[]),
    dict(tag="Previa", t="Tolima y América se miran en la zona media: la Fecha 20 los empareja", w="zona media",
         d="Los dos llegan con rachas opuestas al sábado en Ibagué; lo que se juegan en la lucha por los cuadrangulares.",
         iso="2026-11-06T06:30-05:00", when="Hace 5 horas", x="4 min de lectura", crests=["tolima", "america"]),
    dict(tag="Táctica", t="Millonarios y Medellín cierran la fecha con un duelo de contrastes", w="contrastes",
         d="Uno defiende de más, el otro ataca de más. El domingo se mide cuál idea rinde mejor.",
         iso="2026-11-05", when="Ayer", x="5 min de lectura", crests=["millonarios", "medellin"]),
    dict(tag="Video", t="La mesa elige al técnico revelación del semestre en la Liga", w="revelación",
         d="Tres candidatos, una votación y una discusión que se fue de las manos.",
         iso="2026-11-04", when="Mié 4 nov", x="24 min", crests=[], video=True),
]
EU = [
    dict(tag="Análisis", t="Un grande de Inglaterra pierde el liderato: tres razones del tropiezo", w="liderato",
         d="Una racha de cuatro partidos sin ganar y un problema de salida que el rival supo explotar.",
         iso="2026-11-05", when="Ayer", x="5 min de lectura"),
    dict(tag="Táctica", t="El clásico de España que se decide por las bandas", w="bandas",
         d="Dos laterales ofensivos y un extremo recorriendo el campo: el duelo táctico de la semana.",
         iso="2026-11-03", when="Mar 3 nov", x="6 min de lectura"),
    dict(tag="Agenda", t="Qué se espera de la Champions esta semana: cinco partidos para no perderse", w="Champions",
         d="Una guía rápida con horarios en Colombia y el detalle táctico de cada cruce.",
         iso="2026-11-02", when="Lun 2 nov", x="4 min de lectura"),
    dict(tag="Video", t="Europa en diez minutos: lo que dejó el fin de semana", w="diez minutos",
         d="Las cinco ligas grandes, un resumen por país y la jugada que más se discutió.",
         iso="2026-11-02", when="Lun 2 nov", x="11 min", video=True),
]
EX = [
    dict(tag="Portugal", t="El extremo colombiano que gana minutos en un club de Portugal", w="minutos",
         d="Pasó de suplente a titular en tres semanas. Lo que cambió en su rol y lo que le pide el entrenador.",
         iso="2026-11-05", when="Ayer", x="4 min de lectura", country="Portugal", rol="Titular"),
    dict(tag="Brasil", t="Un delantero colombiano en la liga de Brasil llega al décimo gol", w="décimo gol",
         d="Su club sube a puestos de clasificación continental. Los números de la racha.",
         iso="2026-11-04", when="Mié 4 nov", x="4 min de lectura", country="Brasil", rol="Titular"),
    dict(tag="Repaso", t="Colombianos en Europa: quién juega, quién espera y quién vuelve", w="quién vuelve",
         d="Un repaso por posiciones del grupo que mira la Selección: roles, clubes y minutos.",
         iso="2026-11-02", when="Lun 2 nov", x="6 min de lectura", country="Europa", rol=None),
    dict(tag="Video", t="El arquero colombiano de la liga de México que se volvió especialista en penales", w="penales",
         d="Tres atajadas desde los once pasos en un mes, contadas por él mismo.",
         iso="2026-11-01", when="Dom 1 nov", x="12 min", country="México", rol="Alterna", video=True),
]
ROL = {"Titular": "full", "Alterna": "half", "Suplente": "none"}


# ---------------------------------------------------------------- piezas comunes
def title(p, it, strip=True):
    """Titular enlazado; con strip=True, la palabra `w` va sobre la tira azul (.cb__strip)."""
    t = it["t"]
    if strip and it.get("w") and it["w"] in t:
        t = t.replace(it["w"], f'<span class="{p}-strip">{it["w"]}</span>', 1)
    vid = (f'<span class="{p}-vid" aria-hidden="true">{ico("play-fill", "icon")}</span><span class="visually-hidden">Video: </span>'
           if it.get("video") else "")
    href = "video.html" if it.get("video") else "articulo.html"
    return f'<a class="{p}-link" href="{href}">{vid}{t}</a>'


def meta(p, it, extra=""):
    unit = "Duración: " if it.get("video") else ""
    return (f'<p class="{p}-meta">{extra}<time datetime="{it["iso"]}">{it["when"]}</time> · '
            f'<span class="visually-hidden">{unit}</span>{it["x"]}</p>')


def tag(p, it, paper=False):
    return f'<p class="{p}-tag{" " + p + "-tag--paper" if paper else ""}">{it["tag"]}</p>'


def crest(club, cls):
    return (f'<img class="{cls}" src="assets/img/escudo-{club}.webp" alt="" width="40" height="40" '
            f'loading="lazy" decoding="async">')


def crests(p, it, size="sm"):
    if not it.get("crests"):
        return ""
    s = "".join(f'<span class="{p}-stk {p}-stk--{size}">{crest(c, p + "-sci")}</span>' for c in it["crests"])
    return f'<span class="{p}-stks" aria-hidden="true">{s}</span>'


def place(p, it):
    return f'<span class="{p}-place">{ico("map-pin")}{it["country"]}</span>'


def rol(p, it):
    if not it.get("rol"):
        return ""
    return (f'<span class="{p}-rol {p}-rol--{ROL[it["rol"]]}"><span class="{p}-dot" aria-hidden="true"></span>'
            f'<span class="visually-hidden">Rol hoy: </span>{it["rol"]}</span>')


def head(p, key):
    t = TEMAS[key]
    return (f'<div class="section-head"><h2 class="section-head__title" id="{t["id"]}">{t["title"]}</h2>'
            f'<a class="link-action" href="noticias.html?tema={t["slug"]}">Ver todo<span class="visually-hidden"> de {t["title"]}</span>'
            f'{ico("caret-right")}</a></div>')


def section(p, key, body, comment, mod=""):
    t = TEMAS[key]
    return (f'<!-- {t["title"]} · {comment} -->\n'
            f'  <section class="section {p} {p}--{key}{mod}" aria-labelledby="{t["id"]}" data-module="T-{key}">\n'
            f'    {head(p, key)}\n    {body}\n  </section>')


def note(p):
    """Marcador: la nota de datos de ejemplo se escribe una sola vez, al final del tramo (ver finish)."""
    return "<!--NOTE-->"


def finish(p, html):
    i = html.rindex("<!--NOTE-->")
    html = html[:i] + f'<p class="{p}-note">{NOTE}</p>' + html[i + len("<!--NOTE-->"):]
    return html.replace("<!--NOTE-->", "")


def common_css(p):
    return f'''
/* ---- {p}: base (Inter 400/500, sin mayúsculas sostenidas ni cursivas, papel blanco) ---- */
.{p} {{ color: var(--gray-900); font-family: var(--font-text); }}
.{p} :where(h3, p, ol, ul) {{ margin: 0; }}
.{p} :where(h3) {{ font-family: var(--font-text); font-weight: var(--fw-medium); font-style: normal; text-wrap: balance; }}
.{p} :where(ol, ul) {{ padding: 0; list-style: none; }}
.{p} a {{ color: inherit; text-decoration: none; }}
.{p} a:focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
/* Rótulo: mismo alto de fila que «Selección Colombia» (cuyo enlace mide 44 px) */
.{p} .section-head__title {{ display: flex; align-items: center; min-height: var(--touch-min); }}
.{p} .link-action {{ font-weight: var(--fw-medium); color: var(--brand-600); }}
/* Enlace que cubre la pieza entera (como .sel-card-link) y subrayado al pasar el cursor */
.{p}-link {{ font-weight: var(--fw-medium); }}
.{p}-link::after {{ content: ""; position: absolute; inset: 0; z-index: 1; }}
.{p}-it {{ position: relative; }}
.{p}-it:hover .{p}-link {{ text-decoration: underline; text-underline-offset: 4px; }}
/* Tira azul que tapa una palabra: valores de .cb__strip */
.{p}-strip {{ display: inline-block; padding: .04em .14em .02em; margin-inline: .04em; background: var(--brand-600); color: var(--white);
  rotate: -2deg; clip-path: {TORN}; }}
/* Etiqueta inclinada: valores de .sel-tag */
.{p}-tag {{ justify-self: start; align-self: start; display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; background: var(--brand-600); color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; white-space: nowrap; width: max-content; margin-left: 3px; }}
.{p}-tag--paper {{ background: var(--white); color: var(--brand-600); outline: 1px solid var(--gray-200); outline-offset: -1px; }}
.{p}-dek {{ color: var(--gray-700); font-size: var(--fs-standfirst); line-height: 1.5; text-wrap: pretty; }}
.{p}-meta {{ font-size: var(--fs-meta); line-height: var(--lh-ui); color: var(--gray-600); font-variant-numeric: var(--numeric); }}
.{p}-label {{ font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }}
/* Disco de video: valores de .sel-vid */
.{p}-vid {{ display: inline-grid; place-items: center; width: 20px; height: 20px; margin-right: 6px; border-radius: 50%; background: var(--brand-600);
  color: var(--white); vertical-align: -3px; }}
.{p}-vid .icon {{ width: 10px; height: 10px; margin-left: 1px; }}
/* Pegatina circular con escudo: valores de .sel-st-c / .mkt-std */
.{p}-stks {{ display: inline-flex; align-items: center; padding-left: 3px; }}
.{p}-stk {{ flex: none; display: grid; place-items: center; width: 28px; height: 28px; border-radius: 50%; background: var(--white); border: 1px solid var(--gray-200); rotate: -8deg; }}
.{p}-stk + .{p}-stk {{ margin-left: -6px; rotate: 6deg; }}
.{p}-stk--md {{ width: 44px; height: 44px; }}
.{p}-stk--md + .{p}-stk--md {{ margin-left: -10px; }}
.{p}-stk--lg {{ width: 88px; height: 88px; }}
.{p}-stk--lg + .{p}-stk--lg {{ margin-left: -18px; }}
.{p}-sci {{ width: 64%; height: 64%; object-fit: contain; }}
/* País con alfiler */
.{p}-place {{ display: inline-flex; align-items: center; gap: 4px; color: var(--brand-600); font-weight: var(--fw-medium); }}
.{p}-place .icon {{ width: 14px; height: 14px; }}
/* Indicador de tres tramos con su texto (relleno = Titular, medio = Alterna, vacío = Suplente) */
.{p}-rol {{ display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; font-size: var(--fs-meta); line-height: 1.3; color: var(--gray-700); }}
.{p}-dot {{ flex: none; width: 10px; height: 10px; border-radius: 50%; border: 1.5px solid var(--brand-600); box-sizing: border-box; }}
.{p}-rol--full .{p}-dot {{ background: var(--brand-600); }}
.{p}-rol--half .{p}-dot {{ background: linear-gradient(90deg, var(--brand-600) 50%, transparent 50%); }}
/* Cinta kraft: material, nunca lleva texto */
.{p}-tape {{ position: absolute; z-index: 2; width: 64px; height: 18px; background: var(--cb-tape, rgba(226, 214, 186, .82)); pointer-events: none; }}
.{p}-note {{ margin-top: 12px; font-size: var(--fs-label); line-height: 1.4; color: var(--gray-600); }}
'''


# ============================================================================ 1 · Un sistema, tres compases
def opt1():
    p = "t1"
    # Fútbol colombiano: principal 7 + filas 5
    lead, rest = FC[0], FC[1:]
    rows = "".join(
        f'<li class="{p}-it {p}-row"><p class="{p}-rl">{crests(p, it)}<span>{it["tag"]}</span></p>'
        f'<h3 class="{p}-rt">{title(p, it, strip=False)}</h3>{meta(p, it)}</li>' for it in rest)
    fc = f'''<div class="{p}-fc">
      <article class="{p}-it {p}-lead">{tag(p, lead)}<h3 class="{p}-lt">{title(p, lead)}</h3><p class="{p}-dek">{lead["d"]}</p>{meta(p, lead)}</article>
      <ul class="{p}-rows" role="list">{rows}</ul>
    </div>
    {note(p)}'''
    # Europa: cuatro columnas, la primera con más cuerpo
    cols = "".join(
        f'<li class="{p}-it {p}-col{" " + p + "-col--lead" if i == 0 else ""}">'
        + (tag(p, it) if i == 0 else f'<p class="{p}-label">{it["tag"]}</p>')
        + f'<h3 class="{p}-ct">{title(p, it, strip=(i == 0))}</h3>'
        + (f'<p class="{p}-dek">{it["d"]}</p>' if i == 0 else f'<p class="{p}-cd">{it["d"]}</p>')
        + f'{meta(p, it)}</li>' for i, it in enumerate(EU))
    eu = f'<ul class="{p}-cols" role="list">{cols}</ul>\n    {note(p)}'
    # Exterior: titular a lo ancho + tres titulares en fila
    lead, rest = EX[0], EX[1:]
    trio = "".join(
        f'<li class="{p}-it {p}-tri"><p class="{p}-tl">{place(p, it)}</p><h3 class="{p}-rt">{title(p, it, strip=False)}</h3>{meta(p, it)}</li>'
        for it in rest)
    ex = f'''<article class="{p}-it {p}-wide">
      <div class="{p}-wh">{tag(p, dict(lead, tag="Perfil"), paper=True)}<h3 class="{p}-wt">{title(p, lead)}</h3></div>
      <div class="{p}-wb"><p class="{p}-dek">{lead["d"]}</p>{meta(p, lead, place(p, lead) + " · ")}</div>
    </article>
    <ul class="{p}-trio" role="list">{trio}</ul>
    {note(p)}'''
    return "\n\n  ".join([section(p, "fc", fc, "opción 1: principal 7 + filas 5"),
                          section(p, "eu", eu, "opción 1: cuatro columnas"),
                          section(p, "ex", ex, "opción 1: titular a lo ancho + tres en fila")])


CSS1 = common_css("t1") + '''
/* ===== 1 · Un sistema, tres compases ===== */
.t1-lead { display: grid; gap: 14px; align-content: start; }
.t1-lt { font-size: clamp(1.75rem, 1.2rem + 2vw, 2.875rem); line-height: 1.08; letter-spacing: -.025em; max-width: 19ch; }
.t1-lead:hover .t1-link { text-decoration-thickness: 2px; text-underline-offset: 5px; }
.t1-lead .t1-dek { max-width: 46ch; }
.t1-rows { display: grid; margin-top: 24px; border-top: 1px solid var(--gray-200); }
.t1-row { display: grid; gap: 4px; padding: 16px 0; border-bottom: 1px solid var(--gray-200); }
.t1-rl { display: flex; align-items: center; gap: 8px; font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.t1-rl .t1-stk { width: 24px; height: 24px; }
.t1-rt { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
/* Europa: columnas con filete vertical */
.t1-cols { display: grid; border-top: 1px solid var(--gray-200); }
.t1-col { display: grid; gap: 8px; align-content: start; padding: 18px 0; border-bottom: 1px solid var(--gray-200); }
.t1-col--lead { gap: 12px; }
.t1-ct { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
.t1-col--lead .t1-ct { font-size: clamp(1.375rem, 1.2rem + .6vw, 1.75rem); line-height: 1.15; letter-spacing: -.02em; }
.t1-col--lead .t1-dek { font-size: var(--fs-body); }
.t1-cd { font-size: var(--fs-meta); line-height: 1.45; color: var(--gray-700); }
/* Exterior: titular a lo ancho */
.t1-wide { display: grid; gap: 16px; padding-bottom: 24px; border-bottom: 2px solid var(--gray-900); }
.t1-wh { display: grid; gap: 14px; }
.t1-wt { font-size: clamp(1.75rem, 1.2rem + 2vw, 2.75rem); line-height: 1.08; letter-spacing: -.025em; max-width: 24ch; }
.t1-wide:hover .t1-link { text-decoration-thickness: 2px; text-underline-offset: 5px; }
.t1-wb { display: grid; gap: 10px; align-content: end; }
.t1-trio { display: grid; }
.t1-tri { display: grid; gap: 6px; padding: 16px 0; border-bottom: 1px solid var(--gray-200); }
.t1-tl { font-size: var(--fs-meta); line-height: 1.3; }
@media (min-width: 600px) and (max-width: 1023px) {
  .t1-cols { grid-template-columns: 1fr 1fr; column-gap: var(--space-4); }
  .t1-col--lead { grid-column: 1 / -1; }
}
@media (min-width: 1024px) {
  .t1-fc { display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: var(--space-6); align-items: start; }
  .t1-rows { margin-top: 0; border-top: 2px solid var(--gray-900); }
  .t1-row:last-child { border-bottom: 0; }
  .t1-cols { grid-template-columns: 1.5fr 1fr 1fr 1fr; border-top: 0; }
  .t1-col { padding: 4px 24px 8px; border-bottom: 0; border-left: 1px solid var(--gray-200); }
  .t1-col:first-child { padding-left: 0; border-left: 0; }
  .t1-col:last-child { padding-right: 0; }
  .t1-wide { grid-template-columns: minmax(0, 8fr) minmax(0, 4fr); column-gap: var(--space-6); }
  .t1-trio { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .t1-tri { padding: 18px 24px 4px; border-bottom: 0; border-left: 1px solid var(--gray-200); }
  .t1-tri:first-child { padding-left: 0; border-left: 0; }
  .t1-tri:last-child { padding-right: 0; }
}
'''


# ============================================================================ 2 · Alternancia con pegatina
def opt2():
    p = "t2"

    def zig(key, items, sticker, side, extra_meta=None):
        lead, rest = items[0], items[1:]
        em = extra_meta or (lambda it: "")
        rows = "".join(
            f'<li class="{p}-it {p}-row"><p class="{p}-rl">{crests(p, it)}{em(it)}{"" if it["tag"] == it.get("country") else "<span>" + it["tag"] + "</span>"}</p>'
            f'<h3 class="{p}-rt">{title(p, it, strip=False)}</h3>{meta(p, it)}</li>' for it in rest)
        body = f'''<div class="{p}-z {p}-z--{side}">
      <article class="{p}-it {p}-lead">
        {sticker}
        {tag(p, lead)}<h3 class="{p}-lt">{title(p, lead)}</h3><p class="{p}-dek">{lead["d"]}</p>{meta(p, lead)}
      </article>
      <ul class="{p}-rows" role="list">{rows}</ul>
    </div>
    {note(p)}'''
        return section(p, key, body, f"opción 2: principal a la {'izquierda' if side == 'l' else 'derecha'}")

    fc_items = [FC[1], FC[0], FC[2], FC[3]]  # la principal es la que tiene escudos: la pegatina es su imagen
    st_fc = f'<span class="{p}-badge" aria-hidden="true">{crests(p, fc_items[0], "lg")}</span>'
    st_eu = (f'<span class="{p}-badge" aria-hidden="true"><span class="{p}-stk {p}-stk--lg {p}-stk--ico">{ico("globe", "icon")}</span></span>')
    st_ex = (f'<span class="{p}-badge" aria-hidden="true"><span class="{p}-stk {p}-stk--lg {p}-stk--ico">{ico("map-pin", "icon")}</span>'
             f'<span class="{p}-pin">{EX[0]["country"]}</span></span>')
    ex_items = [dict(EX[0], tag="Perfil")] + EX[1:]
    return "\n\n  ".join([zig("fc", fc_items, st_fc, "l"),
                          zig("eu", EU, st_eu, "r"),
                          zig("ex", ex_items, st_ex, "l", extra_meta=lambda it: place(p, it) + ("" if it["tag"] == it["country"] else '<span aria-hidden="true">·</span>'))])


CSS2 = common_css("t2") + '''
/* ===== 2 · Alternancia con pegatina ===== */
.t2-z { display: grid; gap: 8px; }
/* Principal: papel gris muy claro con la pegatina como imagen, sin foto */
.t2-lead { display: grid; gap: 14px; align-content: start; padding: 28px 20px 24px; background: var(--gray-50); }
.t2-badge { position: relative; justify-self: end; display: inline-flex; align-items: center; margin: -8px -4px -40px 0; }
.t2-stk--lg { width: 72px; height: 72px; }
.t2-stk--lg + .t2-stk--lg { margin-left: -16px; }
.t2-stk--ico { color: var(--brand-600); rotate: 6deg; }
.t2-stk--ico .icon { width: 50%; height: 50%; }
/* El país pegado sobre la pegatina: papel pegado (.sel-next) */
.t2-pin { position: absolute; left: -46px; bottom: -6px; padding: 4px 10px; background: var(--white); color: var(--gray-900); border: 1px solid var(--gray-200);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: 4deg; }
.t2-lt { font-size: clamp(1.625rem, 1.2rem + 1.5vw, 2.25rem); line-height: 1.12; letter-spacing: -.025em; max-width: 19ch; padding-right: 8px; }
.t2-lead:hover .t2-link { text-decoration-thickness: 2px; text-underline-offset: 5px; }
.t2-lead .t2-dek { max-width: 44ch; }
.t2-rows { display: grid; align-content: start; }
.t2-row { display: grid; gap: 4px; padding: 16px 0; border-bottom: 1px solid var(--gray-200); }
.t2-row:last-child { border-bottom: 0; }
.t2-rl { display: flex; align-items: center; gap: 8px; font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.t2-rl .t2-stk { width: 24px; height: 24px; }
.t2-rl .t2-place { font-size: var(--fs-label); }
.t2-rt { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
@media (min-width: 600px) {
  .t2-lead { padding: 32px 32px 28px; }
  .t2-badge { margin-bottom: -56px; }
  .t2-stk--lg { width: 96px; height: 96px; }
  .t2-stk--lg + .t2-stk--lg { margin-left: -20px; }
}
@media (min-width: 1024px) {
  .t2-z { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: var(--space-6); align-items: stretch; }
  .t2-z--r { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); }
  .t2-z--r .t2-lead { order: 2; }
  .t2-rows { border-top: 2px solid var(--gray-900); }
  .t2-lt { max-width: 18ch; }
}
'''


# ============================================================================ 3 · Fútbol colombiano en grande + dúo
def opt3():
    p = "t3"
    lead, rest = FC[0], FC[1:]
    cards = "".join(
        f'<li class="{p}-it {p}-card"><div class="{p}-cv">'
        + (crests(p, it, "md") if it.get("crests") else f'<span class="{p}-stk {p}-stk--md {p}-stk--ico" aria-hidden="true">{ico("play-fill", "icon")}</span>')
        + f'</div>{tag(p, it, paper=True)}<h3 class="{p}-ct">{title(p, it, strip=False)}</h3><p class="{p}-cd">{it["d"]}</p>{meta(p, it)}</li>'
        for it in rest)
    fc = f'''<article class="{p}-it {p}-lead">
      <h3 class="{p}-lt">{title(p, lead)}</h3>
      <div class="{p}-lb">{tag(p, lead)}<p class="{p}-dek">{lead["d"]}</p>{meta(p, lead)}</div>
    </article>
    <ul class="{p}-cards" role="list">{cards}</ul>
    {note(p)}'''

    def small(key, items, extra=None):
        lead, rest = items[0], items[1:3] + items[3:]
        ex = extra or (lambda it: "")
        rows = "".join(
            f'<li class="{p}-it {p}-row"><h3 class="{p}-rt">{title(p, it, strip=False)}</h3>{meta(p, it, ex(it))}</li>' for it in rest)
        body = f'''<article class="{p}-it {p}-sl">{tag(p, lead)}<h3 class="{p}-st">{title(p, lead)}</h3><p class="{p}-dek">{lead["d"]}</p>{meta(p, lead, ex(lead))}</article>
      <ul class="{p}-rows" role="list">{rows}</ul>
      {note(p)}'''
        return section(p, key, body, "opción 3: columna del dúo", " " + p + "--duo")

    duo = (f'<div class="{p}-pair">\n  ' + small("eu", EU) + "\n\n  "
           + small("ex", EX, lambda it: place(p, it) + " · ") + "\n  </div>")
    return section(p, "fc", fc, "opción 3: a lo ancho, en grande") + "\n\n  " + duo


CSS3 = common_css("t3") + '''
/* ===== 3 · Fútbol colombiano en grande + dúo Europa | Exterior ===== */
.t3-lead { display: grid; gap: 18px; padding-bottom: 28px; }
.t3-lt { font-size: clamp(2rem, 1.3rem + 2.6vw, 3.25rem); line-height: 1.04; letter-spacing: -.03em; max-width: 22ch; }
.t3-lead:hover .t3-link { text-decoration-thickness: 3px; text-underline-offset: 6px; }
.t3-lb { display: grid; gap: 12px; align-content: start; }
.t3-lb .t3-dek { max-width: 52ch; }
.t3-cards { display: grid; border-top: 2px solid var(--gray-900); }
.t3-card { display: grid; gap: 10px; align-content: start; padding: 20px 0; border-bottom: 1px solid var(--gray-200); }
.t3-card:last-child { border-bottom: 0; }
.t3-cv { display: flex; align-items: center; justify-content: space-between; }
.t3-stk--ico { color: var(--white); background: var(--brand-600); border-color: var(--brand-600); rotate: 0deg; }
.t3-stk--ico .icon { width: 16px; height: 16px; margin-left: 2px; }
.t3-card .t3-tag { position: absolute; top: 28px; right: 0; }
.t3-ct { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
/* En la ficha, la pegatina azul ya dice «video»: el disco del titular sobra (queda el texto oculto) */
.t3-card .t3-vid { display: none; }
.t3-cd { font-size: var(--fs-meta); line-height: 1.45; color: var(--gray-700); }
/* Dúo: cada tema con su rótulo, una principal y dos titulares */
.t3-pair { display: grid; }
.t3-sl { display: grid; gap: 12px; padding-bottom: 18px; border-bottom: 1px solid var(--gray-200); }
.t3-st { font-size: clamp(1.375rem, 1.15rem + .8vw, 1.875rem); line-height: 1.12; letter-spacing: -.02em; max-width: 24ch; }
.t3-sl .t3-dek { font-size: var(--fs-body); max-width: 50ch; }
.t3-rows { display: grid; }
.t3-row { display: grid; gap: 4px; padding: 14px 0; border-bottom: 1px solid var(--gray-200); }
.t3-row:last-child { border-bottom: 0; }
.t3-rt { font-size: var(--fs-title-sm); line-height: var(--lh-snug); }
.t3-rt .t3-link { font-size: 1.0625rem; }
@media (min-width: 600px) and (max-width: 1023px) {
  .t3-cards { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--space-3); }
  .t3-card { border-bottom: 0; }
}
@media (min-width: 1024px) {
  .t3-lead { grid-template-columns: minmax(0, 8fr) minmax(0, 4fr); column-gap: var(--space-6); align-items: end; }
  .t3-cards { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .t3-card { padding: 20px 28px 8px; border-bottom: 0; border-left: 1px solid var(--gray-200); }
  .t3-card:first-child { padding-left: 0; border-left: 0; }
  .t3-card:last-child { padding-right: 0; }
  .t3-card .t3-tag { right: 28px; }
  .t3-card:last-child .t3-tag { right: 0; }
  .t3-pair { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-6); }
}
'''


# ============================================================================ 4 · Cada tema con su lenguaje
def opt4():
    p = "t4"
    # Fútbol colombiano: recortes pegados
    lead, rest = FC[0], FC[1:]

    def slip(it, i):
        vis = crests(p, it, "md") if it.get("crests") else (
            f'<span class="{p}-stk {p}-stk--md {p}-stk--ico" aria-hidden="true">{ico("play-fill", "icon")}</span>' if it.get("video") else "")
        return (f'<li class="{p}-it {p}-slip {p}-slip--{i}"><div class="{p}-sv"><p class="{p}-label">{it["tag"]}</p>{vis}</div>'
                f'<h3 class="{p}-sst">{title(p, it, strip=False)}</h3>{meta(p, it)}</li>')
    fc = f'''<ul class="{p}-board" role="list">
      <li class="{p}-it {p}-slip {p}-slip--lead"><span class="{p}-tape {p}-tape--a" aria-hidden="true"></span>{tag(p, lead)}<h3 class="{p}-slt">{title(p, lead)}</h3><p class="{p}-dek">{lead["d"]}</p>{meta(p, lead)}</li>
      {"".join(slip(it, i) for i, it in enumerate(rest, 1))}
    </ul>
    {note(p)}'''
    # Europa: orden numerado
    items = "".join(
        f'<li class="{p}-it {p}-num{" " + p + "-num--lead" if i == 1 else ""}"><span class="{p}-n" aria-hidden="true">{i}</span>'
        f'<div class="{p}-nb"><p class="{p}-label">{it["tag"]}</p><h3 class="{p}-nt">{title(p, it, strip=(i == 1))}</h3>'
        + (f'<p class="{p}-dek">{it["d"]}</p>' if i == 1 else "")
        + f'{meta(p, it)}</div></li>' for i, it in enumerate(EU, 1))
    eu = f'<ol class="{p}-nums" role="list">{items}</ol>\n    {note(p)}'
    # Exterior: por país, con rol
    def label(it):
        return f'<span class="{p}-label">{it["tag"]}</span>'
    rows = "".join(
        f'<li class="{p}-it {p}-cty{" " + p + "-cty--lead" if i == 0 else ""}">'
        f'<p class="{p}-ck"><span class="{p}-tag{"" if i % 2 == 0 else " " + p + "-tag--paper"}">{ico("map-pin")}{it["country"]}</span></p>'
        f'<div class="{p}-cb"><h3 class="{p}-ctt">{title(p, it, strip=(i == 0))}</h3>'
        + (f'<p class="{p}-dek">{it["d"]}</p>' if i == 0 else "")
        + f'{meta(p, it)}</div><p class="{p}-cr">{rol(p, it) or label(it)}</p></li>'
        for i, it in enumerate(EX))
    ex = f'''<ul class="{p}-ctys" role="list">{rows}</ul>
    <p class="{p}-key" aria-hidden="true"><span class="{p}-rol {p}-rol--full"><span class="{p}-dot"></span>Titular</span><span class="{p}-rol {p}-rol--half"><span class="{p}-dot"></span>Alterna</span><span class="{p}-rol {p}-rol--none"><span class="{p}-dot"></span>Suplente</span></p>
    {note(p)}'''
    return "\n\n  ".join([section(p, "fc", fc, "opción 4: recortes pegados"),
                          section(p, "eu", eu, "opción 4: orden numerado"),
                          section(p, "ex", ex, "opción 4: por país, con rol")])


CSS4 = common_css("t4") + '''
/* ===== 4 · Cada tema con su lenguaje ===== */
/* Fútbol colombiano: recortes de papel pegados (papel blanco con filete, giro alterno suave, cinta kraft) */
.t4 .t4-board { display: grid; gap: 18px; padding: 10px 10px 4px; }
.t4-slip { display: grid; gap: 10px; align-content: start; padding: 18px 18px 16px; background: var(--white); border: 1px solid var(--gray-200); rotate: -.6deg; }
.t4-slip--1 { rotate: .8deg; }
.t4-slip--2 { rotate: -.4deg; }
.t4-slip--3 { rotate: .5deg; }
.t4-slip--lead { gap: 14px; padding: 26px 24px 22px; rotate: -.5deg; }
.t4-tape--a { top: -9px; left: 26px; rotate: -6deg; }
.t4-slt { font-size: clamp(1.625rem, 1.2rem + 1.4vw, 2.25rem); line-height: 1.1; letter-spacing: -.025em; max-width: 18ch; }
.t4-slip--lead:hover .t4-link { text-decoration-thickness: 2px; text-underline-offset: 5px; }
.t4-sv { display: flex; align-items: center; justify-content: space-between; gap: 12px; min-height: 44px; }
.t4-stk--ico { color: var(--white); background: var(--brand-600); border-color: var(--brand-600); rotate: 0deg; }
.t4-stk--ico .icon { width: 16px; height: 16px; margin-left: 2px; }
.t4-sst { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
.t4-slip .t4-sst .t4-vid { display: none; }
/* Europa: orden numerado */
.t4-nums { display: grid; border-top: 2px solid var(--gray-900); }
.t4-num { display: grid; grid-template-columns: 44px minmax(0, 1fr); gap: 0 14px; padding: 16px 0; border-bottom: 1px solid var(--gray-200); }
.t4-num:last-child { border-bottom: 0; }
.t4-n { font-size: 2rem; line-height: 1; font-weight: var(--fw-regular); color: var(--brand-600); font-variant-numeric: tabular-nums; letter-spacing: -.03em; }
.t4-nb { display: grid; gap: 6px; align-content: start; }
.t4-nt { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
.t4-num--lead { grid-template-columns: 64px minmax(0, 1fr); padding: 20px 0 22px; }
.t4-num--lead .t4-n { font-size: 3.5rem; }
.t4-num--lead .t4-nt { font-size: clamp(1.5rem, 1.2rem + 1vw, 2rem); line-height: 1.12; letter-spacing: -.02em; max-width: 22ch; }
.t4-num--lead .t4-nb { gap: 10px; }
/* Exterior: por país, con el rol del jugador (indicador de tres tramos) */
.t4-ctys { display: grid; border-top: 2px solid var(--gray-900); }
.t4-cty { display: grid; gap: 10px; padding: 18px 0; border-bottom: 1px solid var(--gray-200); }
.t4-ck .t4-tag { gap: 4px; }
.t4-ck .icon { width: 14px; height: 14px; }
.t4-cb { display: grid; gap: 6px; }
.t4-ctt { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
.t4-cty--lead .t4-ctt { font-size: clamp(1.5rem, 1.2rem + 1vw, 2rem); line-height: 1.12; letter-spacing: -.02em; max-width: 26ch; }
.t4-cty--lead .t4-cb { gap: 10px; }
.t4-key { display: flex; flex-wrap: wrap; gap: 6px 18px; margin-top: 12px; }
.t4-key .t4-rol { font-size: var(--fs-label); color: var(--gray-600); }
@media (min-width: 600px) and (max-width: 1023px) {
  .t4-board { grid-template-columns: 1fr 1fr; }
  .t4-slip--lead { grid-column: 1 / -1; }
}
@media (min-width: 768px) {
  .t4-cty { grid-template-columns: 150px minmax(0, 1fr) 120px; gap: 0 24px; align-items: start; }
  .t4-cr { justify-self: end; padding-top: 4px; }
}
@media (min-width: 1024px) {
  .t4 .t4-board { grid-template-columns: minmax(0, 1.35fr) minmax(0, 1fr) minmax(0, 1fr); gap: 22px 26px; padding: 12px 10px 6px; }
  .t4-slip--lead { grid-row: span 2; }
  .t4-slip--3 { grid-column: 2 / span 2; }
  .t4-nums { grid-template-columns: minmax(0, 6fr) minmax(0, 5fr); column-gap: var(--space-6); grid-auto-flow: dense; }
  .t4-num--lead { grid-row: 1 / span 3; border-bottom: 0; }
  .t4-num:not(.t4-num--lead) { grid-column: 2; }
}
'''

OPTS = {
    1: ("Temas, opción 1: un sistema, tres compases", opt1, CSS1),
    2: ("Temas, opción 2: alternancia con pegatina", opt2, CSS2),
    3: ("Temas, opción 3: Fútbol colombiano en grande y dúo", opt3, CSS3),
    4: ("Temas, opción 4: cada tema con su lenguaje", opt4, CSS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


def add_symbols(page, names):
    """Añade al sprite inline de la página los símbolos que use la opción y no estén ya (de nueva-src/iconos, solo lectura)."""
    sp = page.index('<svg class="icon-sprite"')
    close = page.index("</svg>", sp)
    extra = []
    for n in sorted(names):
        if f'id="i-{n}"' in page:
            continue
        src = BASE / "nueva-src" / "iconos" / f"{n}.svg"
        assert src.exists(), f"falta el icono {n}"
        body = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", src.read_text(encoding="utf-8").strip())
        extra.append(f'<symbol id="i-{n}" viewBox="0 0 256 256" fill="currentColor">{body}</symbol>')
    return page[:close] + "".join(extra) + page[close:]


# ---------------------------------------------------------------- comprobaciones de las reglas del proyecto
def css_rules(css):
    return [(s.strip(), b) for s, b in re.findall(r"([^{}]+)\{([^{}]*)\}", re.sub(r"/\*.*?\*/", "", css, flags=re.S))]


def check(n, body, css, page):
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en la opción {n}"
    assert not re.search(r"[—–]", body + css), f"raya en el código de la opción {n}"
    for bad in ("TikTok", "WhatsApp", "radio.html"):
        assert bad not in visible, f"{bad} en la opción {n}"
    assert body.count("<h2") == 3, f"h2 en la opción {n}"
    for bad in ("uppercase", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "font-weight: bold",
                "fw-bold", "fw-black", "fw-semibold", "box-shadow", "live-", "chip", "en vivo", "En vivo", "<em", "<i>", "<b>", "<strong",
                "junior-"):
        assert bad not in body + css, f"«{bad}» en la opción {n}"
    for sel, decl in css_rules(css):
        assert not re.search(r"background[^;]*(brand-(700|800|900)|gray-(800|900))", decl), f"bloque oscuro en «{sel}» (opción {n})"
    # Rótulos unificados con «Ver todo» al tema
    for t in TEMAS.values():
        assert f'id="{t["id"]}">{t["title"]}</h2>' in body, f"rótulo {t['title']} en la opción {n}"
        assert re.search(rf'href="noticias\.html\?tema={t["slug"]}">Ver todo<span class="visually-hidden">[^<]*</span><svg[^>]*><use href="#i-caret-right">', body), \
            f"Ver todo de {t['title']} en la opción {n}"
    assert body.count('class="section-head"') == 3
    # Sin fotos: solo escudos
    for src in re.findall(r'src="([^"]+)"', body):
        assert "/escudo-" in src or src.startswith("assets/img/escudo-"), f"foto {src} en la opción {n}"
    assert NOTE in body, f"falta la nota de datos de ejemplo en la opción {n}"
    for name in re.findall(r'href="#i-([a-z0-9-]+)"', body):
        assert f'id="i-{name}"' in page, f"icono {name} sin símbolo en la opción {n}"
    # Nada del tramo viejo
    assert 'data-module="M8"' not in page and 'data-module="M8b"' not in page, f"queda M8/M8b en la opción {n}"


start = SRC.index("<!-- M8 · En vivo ahora")
m8b = SRC.index('data-module="M8b"')
end = SRC.index("</section>", m8b) + len("</section>")
assert SRC.index("<!-- M9 · Opinión") > end
for n, (ttl, fn, css) in OPTS.items():
    USED_ICONS.clear()
    body = finish(f"t{n}", fn())
    page = SRC[:start] + body + SRC[end:]
    page = add_symbols(page, USED_ICONS)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{ttl} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    check(n, body, css, page)
    (OUT / f"temas-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
