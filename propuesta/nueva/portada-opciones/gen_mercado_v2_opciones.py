#!/usr/bin/env python3
"""Ronda 2 del módulo L4 «Mercado de fichajes» (columna de 300 px junto a «Selección Colombia»):
html/nueva/opciones/mercado-v2-1..4.html.

Qué se corrige respecto de la versión aplicada en la Home (.mkt*) y de mercado-2 (ficha azul con ruta):
  - nada de bloques de color: ni rojo de Junior ni azul oscuro liso con «tarjeta widget». El rojo de Junior
    solo aparece como texto, como icono pequeño o como trazo de subrayado; el fondo es papel blanco;
  - iconos Phosphor (misma familia del sprite del sitio) con sentido: tipo de movimiento (llegada a Junior o
    movimiento entre otros clubes), fecha, dirección de la ruta y «último movimiento»;
  - recursos de la casa, copiados de pages.css: la tira de papel azul con borde irregular que tapa una
    palabra (.cb__strip, la palabra «nadie» del hero), la etiqueta inclinada (.sel-tag / .jf-tag, -3 grados),
    el papel pegado (.sel-next, +2 grados), la pegatina circular con escudo (.pj-sticker / .sel-st-c),
    la cinta kraft (--cb-tape), la barra superior de 6 px (.sel-panel) y el subrayado al pasar el cursor
    de los titulares (.sel-li, offset 4 px). El único recurso «nuevo» es el trazo rojo bajo «Junior»: es
    la misma tira irregular (mismo clip-path, mismo giro de -2 grados) reducida a un filete de 0,2 em.
Cuatro ideas:
  1 · Titular de portada: el último movimiento como titular con «Junior» tapado por la tira azul + lista
      con columna de iconos de tipo de movimiento
  2 · Recortes pegados: cada movimiento es un recorte de papel con la pegatina del escudo de destino,
      cinta kraft en el primero
  3 · Bitácora por semanas: eje vertical cuyo nodo es el indicador de estado, semanas como etiquetas
      inclinadas
  4 · Junior primero: pegatina del escudo con cinta, titular «Lo que se mueve en Junior» con trazo rojo,
      tres llegadas con escudo de origen y, aparte, el resto de la liga
Estados en las cuatro: texto + indicador (relleno = Cerrado, medio = Negociando, vacío = Rumor).
Datos de ejemplo (los de la Home; hoy: vie 6 nov 2026). Iconos nuevos (Phosphor Regular 2.1.1, MIT) en
iconos-mercado/: sign-in, arrows-left-right. calendar-blank y clock salen de nueva-src/iconos (solo lectura).
Toma html/nueva/index.html, sustituye solo la sección L4, añade los símbolos que faltan al sprite de la
página y el CSS de la opción en un <style> propio (.mvN-). No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_mercado_v2_opciones.py"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"
ICON_DIRS = [HERE / "iconos-mercado", BASE / "nueva-src" / "iconos"]

# ---------------------------------------------------------------- recursos de la casa (valores copiados de pages.css)
TORN = "polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%)"  # .cb__strip
USED_ICONS = set()


def ico(name, cls="icon icon--sm"):
    USED_ICONS.add(name)
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


# ---------------------------------------------------------------- datos de ejemplo
MOVS = [
    dict(iso="2026-11-05", f="Ayer", t="Extremo derecho con pasado europeo", o="Medellín", to="Junior", st="Negociando", wk=0),
    dict(iso="2026-11-04", f="Mié 4 nov", t="Volante de contención", o="Tolima", to="Junior", st="Cerrado", wk=0),
    dict(iso="2026-11-02", f="Lun 2 nov", t="Delantero argentino", o="Millonarios", to="Junior", st="Rumor", wk=0),
    dict(iso="2026-10-30", f="Vie 30 oct", t="Extremo izquierdo", o="América", to="Medellín", st="Negociando", wk=1),
    dict(iso="2026-10-28", f="Mié 28 oct", t="Lateral izquierdo", o="Medellín", to="Millonarios", st="Cerrado", wk=1),
]
ST = {"Cerrado": "closed", "Negociando": "talks", "Rumor": "rumor"}
CREST = {"Medellín": "medellin", "Tolima": "tolima", "Millonarios": "millonarios", "América": "america", "Junior": "junior"}
NOTE = "Datos de ejemplo."


def is_jr(m):
    return m["to"] == "Junior"


def crest(club, cls):
    return (f'<img class="{cls}" src="assets/img/escudo-{CREST[club]}.webp" alt="" width="40" height="40" '
            f'loading="lazy" decoding="async">')


def kind(p, m, label=False):
    """Tipo de movimiento con icono: llegada a Junior (sign-in) o movimiento entre otros clubes (arrows-left-right)."""
    if is_jr(m):
        name, txt, k = "sign-in", "Llega a Junior", "in"
    else:
        name, txt, k = "arrows-left-right", "Entre otros clubes", "other"
    vis = f'<span class="{p}-kt">{txt}</span>' if label else f'<span class="visually-hidden">{txt}. </span>'
    return f'<span class="{p}-kind {p}-kind--{k}">{ico(name)}{vis}</span>'


def dest(p, m, mark="trazo"):
    """Destino; si es Junior va marcado con el recurso de la opción (trazo rojo o tira azul)."""
    if not is_jr(m):
        return f'<span class="{p}-to">{m["to"]}</span>'
    return f'<span class="{p}-to {p}-{mark}">{m["to"]}</span>'


def route(p, m, mark="trazo", crests=False):
    c1 = crest(m["o"], f"{p}-mc") if crests else ""
    c2 = crest(m["to"], f"{p}-mc") if crests else ""
    return (f'<span class="{p}-route">{c1}<span>{m["o"]}</span><span class="{p}-arr">{ico("arrow-right")}</span>'
            f'<span class="visually-hidden"> a </span>{c2}{dest(p, m, mark)}</span>')


def state(p, st):
    return f'<span class="{p}-st {p}-st--{ST[st]}"><span class="{p}-dot" aria-hidden="true"></span>{st}</span>'


def date(p, m, icon=True):
    i = ico("calendar-blank") if icon else ""
    return f'<span class="{p}-date">{i}<time datetime="{m["iso"]}">{m["f"]}</time></span>'


def title_link(p, m, cls="t"):
    return f'<a class="{p}-{cls}" href="mercado.html">{m["t"]}</a>'


def head():
    return '<div class="section-head"><h2 class="section-head__title" id="l4">Mercado de fichajes</h2></div>'


def foot(p):
    return (f'<div class="{p}-foot"><p class="{p}-note">{NOTE}</p>'
            f'<a class="link-action" href="mercado.html">Ver todo<span class="visually-hidden"> el mercado de fichajes</span>'
            f'{ico("caret-right")}</a></div>')


def section(p, comment, body):
    return (f'<!-- L4 · Mercado de fichajes · {comment} -->\n'
            f'      <section class="section {p}" aria-labelledby="l4" data-module="L4">\n'
            f'        {head()}\n        {body}\n      </section>')


def common_css(p):
    return f'''
/* ---- {p}: base (Inter 400/500, sin mayúsculas sostenidas ni cursivas, papel blanco) ---- */
.{p} {{ color: var(--gray-900); font-family: var(--font-text); }}
.{p} :where(h3, p, ol, ul) {{ margin: 0; }}
.{p} :where(h3) {{ font-family: var(--font-text); font-weight: var(--fw-medium); font-style: normal; }}
.{p} :where(ol, ul) {{ padding: 0; list-style: none; }}
.{p} a {{ color: inherit; text-decoration: none; }}
.{p} a:focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
/* Rótulo: mismo alto de fila que «Selección Colombia» (cuyo enlace mide 44 px) */
.{p} .section-head__title {{ display: flex; align-items: center; min-height: var(--touch-min); }}
.{p} .link-action {{ font-weight: var(--fw-medium); }}
/* Panel: barra de 6 px como .sel-panel, papel blanco */
.{p}-panel {{ position: relative; display: flex; flex-direction: column; border-top: 6px solid var(--brand-600); background: var(--white); }}
/* Titulares con enlace: subrayado al pasar el cursor, como .sel-li */
.{p}-t {{ font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); text-wrap: pretty; }}
.{p}-t:hover {{ text-decoration: underline; text-underline-offset: 4px; }}
.{p}-date {{ display: inline-flex; align-items: center; gap: 4px; white-space: nowrap; font-variant-numeric: var(--numeric); }}
.{p}-date .icon {{ color: var(--gray-600); }}
.{p}-route {{ display: inline-flex; flex-wrap: wrap; align-items: center; gap: 0 6px; min-width: 0; }}
.{p}-arr {{ display: inline-grid; color: var(--brand-600); }}
.{p}-mc {{ flex: none; width: 16px; height: 16px; object-fit: contain; }}
/* Destino Junior: texto rojo Junior (nunca fondo rojo) */
.{p}-to {{ font-weight: var(--fw-medium); }}
/* Trazo: la tira irregular de .cb__strip reducida a un filete rojo bajo la palabra */
.{p}-trazo {{ position: relative; z-index: 0; color: var(--junior-700); white-space: nowrap; }}
.{p}-trazo::after {{ content: ""; position: absolute; z-index: -1; left: -.12em; right: -.12em; bottom: -.16em; height: .22em;
  background: var(--junior-600); rotate: -2deg; clip-path: {TORN}; }}
/* Tira azul que tapa una palabra: valores de .cb__strip */
.{p}-strip {{ display: inline-block; padding: .04em .14em .02em; margin-inline: -.06em; background: var(--brand-600); color: var(--white);
  rotate: -2deg; clip-path: {TORN}; }}
/* Etiqueta inclinada: valores de .sel-tag */
.{p}-tag {{ display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; background: var(--brand-600); color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; white-space: nowrap; }}
.{p}-tag--paper {{ background: var(--white); color: var(--brand-600); outline: 1px solid var(--gray-200); outline-offset: -1px; }}
/* Estado: texto + indicador (relleno = Cerrado, medio = Negociando, vacío = Rumor) */
.{p}-st {{ display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; font-size: var(--fs-meta); line-height: 1.3; color: var(--gray-700); }}
.{p}-dot {{ flex: none; width: 10px; height: 10px; border-radius: 50%; border: 1.5px solid var(--brand-600); box-sizing: border-box; }}
.{p}-st--closed .{p}-dot {{ background: var(--brand-600); }}
.{p}-st--talks .{p}-dot {{ background: linear-gradient(90deg, var(--brand-600) 50%, transparent 50%); }}
/* Tipo de movimiento: icono (rojo Junior si llega a Junior, azul si es entre otros clubes) */
.{p}-kind {{ display: inline-flex; align-items: center; gap: 6px; }}
.{p}-kind--in {{ color: var(--junior-700); }}
.{p}-kind--other {{ color: var(--brand-600); }}
/* Pie: nota de ejemplo + «Ver todo» */
.{p}-foot {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 12px; padding: 0 16px; border-top: 1px solid var(--gray-200); }}
.{p}-note {{ font-size: var(--fs-label); line-height: 1.4; color: var(--gray-600); }}
@media (min-width: 1024px) {{
  .home-split .{p}-panel {{ flex: 1; min-height: 0; }}
  .{p}-foot {{ margin-top: auto; }}
}}
'''


# ============================================================================ 1 · Titular de portada
def opt1():
    p = "mv1"
    m0, rest = MOVS[0], MOVS[1:]
    lead = f'''<article class="{p}-lead">
            <p class="{p}-kick"><span class="{p}-tag">{ico("clock")}Último movimiento · <time datetime="{m0["iso"]}">{m0["f"]}</time></span></p>
            <h3 class="{p}-lt"><a class="{p}-ll" href="mercado.html">{m0["t"]}: de {m0["o"]} a <span class="{p}-strip">{m0["to"]}</span></a></h3>
            <p class="{p}-lm">{kind(p, m0, label=True)}{state(p, m0["st"])}</p>
          </article>'''
    rows = "".join(
        f'<li class="{p}-row"><span class="{p}-ic">{kind(p, m)}</span>'
        f'<span class="{p}-tx">{title_link(p, m)}<span class="{p}-r">{route(p, m)}</span>'
        f'<span class="{p}-m">{date(p, m)}{state(p, m["st"])}</span></span></li>' for m in rest)
    body = f'''<div class="{p}-panel">
          {lead}
          <ol class="{p}-list" role="list">{rows}</ol>
          {foot(p)}
        </div>'''
    return section(p, "v2 opción 1: titular de portada con tira", body)


CSS1 = common_css("mv1") + '''
/* ===== 1 · Titular de portada ===== */
.mv1-lead { display: grid; gap: 10px; padding: 16px 16px 14px; border-bottom: 2px solid var(--gray-900); }
.mv1-kick { display: flex; align-items: center; font-size: var(--fs-meta); }
.mv1-tag { margin-left: 2px; }
.mv1-tag .icon { width: 14px; height: 14px; }
.mv1-lt { font-size: 1.5rem; line-height: 1.18; letter-spacing: -.02em; text-wrap: balance; }
.mv1-ll:hover { text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 2px; }
.mv1-ll:hover .mv1-strip { text-decoration: none; }
.mv1-lm { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px 12px; font-size: var(--fs-meta); }
.mv1 .mv1-list { display: grid; padding: 0 16px; }
.mv1-row { display: grid; grid-template-columns: 32px minmax(0, 1fr); gap: 0 12px; align-items: start; padding: 10px 0; border-bottom: 1px solid var(--gray-200); }
.mv1-row:last-child { border-bottom: 0; }
/* Columna de iconos: el tipo de movimiento en un círculo con filete */
.mv1-ic { display: grid; place-items: center; width: 32px; height: 32px; border-radius: 50%; border: 1px solid var(--gray-200); }
.mv1-ic .icon { width: 16px; height: 16px; }
.mv1-tx { display: grid; gap: 1px; min-width: 0; }
.mv1-m .icon, .mv1-r .icon { width: 14px; height: 14px; }
.mv1-r { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mv1-m { display: flex; flex-wrap: wrap; align-items: center; gap: 2px 14px; font-size: var(--fs-label); line-height: 1.4; color: var(--gray-600); }
.mv1-m .mv1-st { font-size: var(--fs-label); }
@media (min-width: 600px) and (max-width: 1023px) {
  .mv1-list { grid-template-columns: 1fr 1fr; column-gap: var(--space-4); }
  .mv1-row:nth-last-child(2) { border-bottom: 0; }
}
@media (min-width: 1024px) {
  .mv1-lt { font-size: 1.25rem; line-height: 1.2; }
  .mv1-list { flex: 1; display: flex; flex-direction: column; }
  .mv1-row { flex: 1 1 auto; align-content: center; padding: 8px 0; }
}
'''


# ============================================================================ 2 · Recortes pegados
def opt2():
    p = "mv2"
    slips = "".join(
        f'<li class="{p}-slip{" " + p + "-slip--jr" if is_jr(m) else ""}">'
        + (f'<span class="{p}-tape" aria-hidden="true"></span>' if i == 0 else "")
        + f'<span class="{p}-stk" aria-hidden="true"><span class="{p}-sto">{crest(m["o"], p + "-sci")}</span>'
          f'<span class="{p}-std">{crest(m["to"], p + "-sci")}</span></span>'
          f'<span class="{p}-tx"><span class="{p}-top">{date(p, m)}{state(p, m["st"])}</span>'
          f'{title_link(p, m)}<span class="{p}-r">{kind(p, m)}{route(p, m)}</span></span></li>'
        for i, m in enumerate(MOVS))
    body = f'''<div class="{p}-panel">
          <ol class="{p}-list" role="list">{slips}</ol>
          {foot(p)}
        </div>'''
    return section(p, "v2 opción 2: recortes pegados con pegatina de escudo", body)


CSS2 = common_css("mv2") + '''
/* ===== 2 · Recortes pegados ===== */
.mv2-panel { background: var(--gray-50); }
.mv2 .mv2-list { display: grid; gap: 6px; padding: 16px 16px 10px; }
/* Recorte: papel blanco con filete (como .sel-next), giro alterno suave */
.mv2-slip { position: relative; display: grid; grid-template-columns: 58px minmax(0, 1fr); gap: 0 10px; align-items: center;
  padding: 8px 12px 8px 8px; background: var(--white); border: 1px solid var(--gray-200); rotate: -.6deg; }
.mv2-slip:nth-child(even) { rotate: .5deg; }
.mv2-slip:first-child { rotate: 1deg; }
/* Cinta kraft: material, nunca lleva texto */
.mv2-tape { position: absolute; z-index: 2; top: -4px; left: -12px; width: 50px; height: 16px; rotate: -36deg; background: var(--cb-tape, rgba(226, 214, 186, .82)); pointer-events: none; }
/* Pegatinas: escudo de destino grande encima del de origen (como .pj-sticker) */
.mv2-stk { position: relative; width: 58px; height: 44px; }
.mv2-sto, .mv2-std { position: absolute; display: grid; place-items: center; border-radius: 50%; background: var(--white); border: 1px solid var(--gray-200); }
.mv2-sto { top: 0; left: 0; width: 28px; height: 28px; rotate: -8deg; }
.mv2-std { right: 0; bottom: 0; width: 36px; height: 36px; rotate: 6deg; }
.mv2-slip--jr .mv2-std { border-color: var(--junior-600); }
.mv2-sci { width: 66%; height: 66%; object-fit: contain; }
.mv2-tx { display: grid; gap: 1px; min-width: 0; }
.mv2-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 10px; font-size: var(--fs-label); color: var(--gray-600); }
.mv2-top .mv2-st { font-size: var(--fs-label); }
.mv2-top .icon { width: 14px; height: 14px; }
.mv2-r { display: flex; align-items: center; gap: 6px; font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mv2-r .mv2-kind .icon { width: 14px; height: 14px; }
.mv2-arr .icon { width: 14px; height: 14px; }
.mv2-foot { background: var(--white); }
@media (min-width: 600px) and (max-width: 1023px) {
  .mv2-list { grid-template-columns: 1fr 1fr; gap: 12px var(--space-3); }
}
@media (min-width: 1024px) {
  .mv2-list { flex: 1; display: flex; flex-direction: column; }
  .mv2-slip { flex: 1 1 auto; }
}
'''


# ============================================================================ 3 · Bitácora por semanas
def opt3():
    p = "mv3"

    def item(m):
        return (f'<li class="{p}-it {p}-it--{ST[m["st"]]}"><span class="{p}-node" aria-hidden="true"></span>'
                f'<span class="{p}-top"><span class="{p}-stt">{m["st"]}</span>{date(p, m)}</span>'
                f'{title_link(p, m)}<span class="{p}-r">{kind(p, m)}{route(p, m, crests=True)}</span></li>')
    weeks = [("Esta semana", "", [m for m in MOVS if m["wk"] == 0]),
             ("Semana pasada", f" {p}-tag--paper", [m for m in MOVS if m["wk"] == 1])]
    groups = "".join(
        f'<li class="{p}-wk"><h3 class="{p}-wl"><span class="{p}-tag{mod}">{label}</span></h3>'
        f'<ol class="{p}-line" role="list">{"".join(item(m) for m in ms)}</ol></li>' for label, mod, ms in weeks)
    body = f'''<div class="{p}-panel">
          <ol class="{p}-weeks" role="list">{groups}</ol>
          {foot(p)}
        </div>'''
    return section(p, "v2 opción 3: bitácora por semanas", body)


CSS3 = common_css("mv3") + '''
/* ===== 3 · Bitácora por semanas: el nodo del eje es el indicador de estado ===== */
.mv3 .mv3-weeks { display: grid; gap: 4px; padding: 18px 16px 6px; }
.mv3-wk { display: grid; gap: 6px; }
.mv3-wl { display: flex; align-items: center; gap: 12px; padding-left: 4px; }
.mv3-wl::after { content: ""; flex: 1; border-top: 1px solid var(--gray-200); }
.mv3-tag { font-size: var(--fs-label); padding: 5px 10px; }
.mv3-line { position: relative; display: grid; }
.mv3-line::before { content: ""; position: absolute; left: 7px; top: 10px; bottom: 14px; width: 2px; background: var(--brand-100); }
.mv3-it { position: relative; display: grid; gap: 1px; padding: 2px 0 7px 30px; }
.mv3-node { position: absolute; left: 0; top: 4px; width: 16px; height: 16px; border-radius: 50%; border: 2px solid var(--brand-600);
  background: var(--white); box-sizing: border-box; }
.mv3-it--closed .mv3-node { background: var(--brand-600); }
.mv3-it--talks .mv3-node { background: linear-gradient(90deg, var(--brand-600) 50%, var(--white) 50%); }
.mv3-top { display: flex; flex-wrap: wrap; align-items: center; gap: 0 10px; font-size: var(--fs-label); line-height: 1.5; color: var(--gray-600); }
.mv3-stt { color: var(--brand-600); font-weight: var(--fw-medium); }
.mv3-top .icon { width: 14px; height: 14px; }
.mv3-r { display: flex; flex-wrap: wrap; align-items: center; gap: 2px 8px; font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mv3-r .mv3-arr .icon { width: 14px; height: 14px; }
@media (min-width: 600px) and (max-width: 1023px) {
  .mv3-weeks { grid-template-columns: 1fr 1fr; column-gap: var(--space-4); }
}
@media (min-width: 1024px) {
  .mv3-weeks { flex: 1; align-content: space-between; }
}
'''


# ============================================================================ 4 · Junior primero
def opt4():
    p = "mv4"
    jr = [m for m in MOVS if is_jr(m)]
    other = [m for m in MOVS if not is_jr(m)]
    rows_jr = "".join(
        f'<li class="{p}-row"><span class="{p}-stk" aria-hidden="true">{crest(m["o"], p + "-sci")}</span>'
        f'<span class="{p}-tx">{title_link(p, m)}<span class="{p}-r">{kind(p, m)}<span>desde {m["o"]}</span>'
        f'<span class="{p}-sep" aria-hidden="true">·</span><time datetime="{m["iso"]}">{m["f"]}</time>{state(p, m["st"])}</span></span></li>' for m in jr)
    rows_ot = "".join(
        f'<li class="{p}-orow"><span class="{p}-ol1">{title_link(p, m)}{state(p, m["st"])}</span>'
        f'<span class="{p}-m">{route(p, m)}<time datetime="{m["iso"]}">{m["f"]}</time></span></li>' for m in other)
    body = f'''<div class="{p}-panel">
          <div class="{p}-hero">
            <span class="{p}-badge" aria-hidden="true"><span class="{p}-tape"></span>{crest("Junior", p + "-bci")}</span>
            <h3 class="{p}-ht">Lo que se mueve en <span class="{p}-trazo">Junior</span></h3>
          </div>
          <ol class="{p}-list" role="list" aria-label="Llegadas a Junior">{rows_jr}</ol>
          <div class="{p}-other">
            <h3 class="{p}-oh">{ico("arrows-left-right")}En el resto de la liga</h3>
            <ol class="{p}-olist" role="list">{rows_ot}</ol>
          </div>
          {foot(p)}
        </div>'''
    return section(p, "v2 opción 4: Junior primero con pegatina y trazo", body)


CSS4 = common_css("mv4") + '''
/* ===== 4 · Junior primero ===== */
.mv4-hero { position: relative; display: grid; grid-template-columns: minmax(0, 1fr) 56px; gap: 0 12px; align-items: center; padding: 14px 16px 12px; border-bottom: 2px solid var(--gray-900); }
/* Pegatina circular con escudo real + cinta kraft (como .pj-sticker / .pj__tape) */
.mv4-badge { position: relative; grid-column: 2; grid-row: 1; display: grid; place-items: center; width: 56px; height: 56px; border-radius: 50%;
  background: var(--white); border: 1px solid var(--gray-200); rotate: 6deg; }
.mv4-bci { width: 66%; height: 66%; object-fit: contain; }
.mv4-tape { position: absolute; z-index: 1; top: -6px; right: -14px; width: 48px; height: 14px; rotate: 32deg; background: var(--cb-tape, rgba(226, 214, 186, .82)); }
.mv4-ht { grid-column: 1; grid-row: 1; font-size: 1.5rem; line-height: 1.2; letter-spacing: -.02em; text-wrap: balance; }
.mv4 .mv4-list { display: grid; padding: 0 16px; }
.mv4-row { display: grid; grid-template-columns: 36px minmax(0, 1fr); gap: 0 12px; align-items: center; padding: 7px 0; border-bottom: 1px solid var(--gray-200); }
.mv4-row:last-child { border-bottom: 0; }
.mv4-stk { display: grid; place-items: center; width: 36px; height: 36px; border-radius: 50%; background: var(--white); border: 1px solid var(--gray-200); rotate: -6deg; }
.mv4-row:nth-child(even) .mv4-stk { rotate: 5deg; }
.mv4-sci { width: 64%; height: 64%; object-fit: contain; }
.mv4-tx { display: grid; gap: 1px; min-width: 0; }
.mv4-r { display: flex; flex-wrap: wrap; align-items: center; gap: 2px 5px; font-size: var(--fs-label); line-height: 1.4; color: var(--gray-700); font-variant-numeric: var(--numeric); }
.mv4-sep { color: var(--gray-400); }
.mv4-r .mv4-st { font-size: var(--fs-label); }
.mv4-r .icon { width: 14px; height: 14px; }
.mv4-r .mv4-st { margin-left: auto; }
.mv4-m { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 2px 12px; font-size: var(--fs-label); color: var(--gray-600); }
.mv4-m .mv4-date .icon { width: 14px; height: 14px; }
/* El resto de la liga: papel gris claro, menos peso */
.mv4-other { display: grid; gap: 2px; margin: 2px 16px 10px; padding: 8px 14px 2px; background: var(--gray-50); }
.mv4-oh { display: flex; align-items: center; gap: 6px; font-size: var(--fs-label); line-height: 1.3; color: var(--brand-600); }
.mv4-oh .icon { width: 14px; height: 14px; }
.mv4-olist { display: grid; }
.mv4-ol1 { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 0 10px; }
.mv4-orow { display: grid; gap: 1px; padding: 5px 0; border-top: 1px solid var(--gray-200); }
.mv4-orow:first-child { border-top: 0; }
.mv4-orow .mv4-t { font-size: var(--fs-meta); }
.mv4-orow .mv4-m { font-size: var(--fs-label); }
.mv4-orow .mv4-st { font-size: var(--fs-label); }
.mv4-orow .mv4-arr .icon { width: 12px; height: 12px; }
@media (min-width: 600px) and (max-width: 1023px) {
  .mv4-list { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--space-3); }
  .mv4-row { border-bottom: 0; }
}
@media (min-width: 1024px) {
  .mv4-ht { font-size: 1.25rem; }
  .mv4-list { flex: 1; display: flex; flex-direction: column; }
  .mv4-row { flex: 1 1 auto; }
}
'''

OPTS = {
    1: ("Mercado de fichajes v2, opción 1: titular de portada", opt1, CSS1),
    2: ("Mercado de fichajes v2, opción 2: recortes pegados", opt2, CSS2),
    3: ("Mercado de fichajes v2, opción 3: bitácora por semanas", opt3, CSS3),
    4: ("Mercado de fichajes v2, opción 4: Junior primero", opt4, CSS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


def add_symbols(page, names):
    """Añade al sprite inline de la página los símbolos que use la opción y no estén ya."""
    sp = page.index('<svg class="icon-sprite"')
    # los <symbol> no anidan <svg>: el primer </svg> tras la apertura es el cierre del sprite
    close = page.index("</svg>", sp)
    extra = []
    for n in sorted(names):
        if f'id="i-{n}"' in page:
            continue
        src = next((d / f"{n}.svg" for d in ICON_DIRS if (d / f"{n}.svg").exists()), None)
        assert src, f"falta el icono {n}"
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
    assert body.count("<h2") == 1, f"h2 en la opción {n}"
    # Inter 400/500, sin mayúsculas sostenidas ni cursivas, sin sombras, sin «en vivo»
    for bad in ("uppercase", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "font-weight: bold",
                "fw-bold", "fw-black", "fw-semibold", "box-shadow", "live-", "status-chip", "chip", "en vivo", "En vivo", "<em", "<i>", "<b>", "<strong"):
        assert bad not in body + css, f"«{bad}» en la opción {n}"
    for sel, decl in css_rules(css):
        # Rojo de Junior nunca como fondo de bloque: solo el trazo (pseudo-elemento de 0,22 em) puede llevarlo
        if re.search(r"background[^;]*junior", decl):
            assert "trazo" in sel and "::after" in sel, f"fondo rojo en «{sel}» (opción {n})"
        # Nada de bloque oscuro liso
        assert not re.search(r"background[^;]*(brand-(700|800|900)|gray-(800|900))", decl), f"bloque oscuro en «{sel}» (opción {n})"
    # Título de sección con el estilo unificado de la Home y alto mínimo de 44 px
    assert 'class="section-head"' in body and 'class="section-head__title"' in body, f"rótulo en la opción {n}"
    assert re.search(r"\.mv\d \.section-head__title \{ display: flex; align-items: center; min-height: var\(--touch-min\)", css), f"alto del rótulo en la opción {n}"
    # Estados: siempre texto + indicador
    for k, s in ST.items():
        for mm in re.finditer(rf'class="mv\d-st mv\d-st--{s}"><span class="mv\d-dot" aria-hidden="true"></span>([^<]+)<', body):
            assert mm.group(1) == k, f"estado {s} sin su texto en la opción {n}"
    n_states = len(re.findall(r'class="mv\d-st mv\d-st--', body)) + len(re.findall(r'class="mv3-it mv3-it--', body))
    assert n_states >= len(MOVS), f"faltan estados en la opción {n}"
    for mm in re.finditer(r'class="mv3-it mv3-it--(\w+)"><span class="mv3-node"[^>]*></span><span class="mv3-top"><span class="mv3-stt">(\w+)<', body):
        assert ST[mm.group(2)] == mm.group(1), f"nodo sin texto en la opción {n}"
    # «Ver todo» con caret
    assert re.search(r'Ver todo<span class="visually-hidden">[^<]*</span><svg[^>]*><use href="#i-caret-right">', body), f"Ver todo sin caret en la opción {n}"
    # Datos de ejemplo marcados
    assert NOTE in body, f"falta la nota de datos de ejemplo en la opción {n}"
    # Iconos con sentido presentes en el sprite
    for name in re.findall(r'href="#i-([a-z0-9-]+)"', body):
        assert f'id="i-{name}"' in page, f"icono {name} sin símbolo en la opción {n}"
    assert "#i-arrow-right" in body and ("#i-sign-in" in body), f"faltan iconos de ruta o tipo en la opción {n}"


m_l4 = SRC.index('data-module="L4"')
start = SRC.rindex("<!-- L4", 0, m_l4)
end = SRC.index("</section>", m_l4) + len("</section>")
assert 'class="layout-split home-split"' in SRC, "la Home ya no usa .home-split"
for n, (title, fn, css) in OPTS.items():
    USED_ICONS.clear()
    body = fn()
    page = SRC[:start] + body + SRC[end:]
    page = add_symbols(page, USED_ICONS)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{title} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    check(n, body, css, page)
    (OUT / f"mercado-v2-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
