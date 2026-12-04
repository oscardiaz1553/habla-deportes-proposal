#!/usr/bin/env python3
"""Opciones del módulo L4 «Mercado de fichajes» (columna lateral de 300 px junto a «Selección Colombia»):
html/nueva/opciones/mercado-1..4.html.
Problema de la ronda anterior (seleccion-3, pizarra azul .mf3): texto pegado a los bordes de la pizarra, estados
cortados en el borde derecho y el título más arriba que «Selección Colombia» (su cabecera no tenía el enlace de
44 px que sí tiene la de Selección). Aquí:
  - el título usa las clases reales de la Home (.section-head / .section-head__title) con un alto mínimo de
    44 px, así que cae a la misma altura que «Selección Colombia»; «Ver todo» baja al pie del módulo;
  - todo lo que va sobre color lleva 20 px de relleno por los cuatro lados; los estados nunca van en nowrap
    contra el borde: siempre en una línea propia o en una fila que puede partirse;
  - en escritorio el módulo llena exactamente el alto de Selección (sin hueco blanco a ninguno de los lados).
Cuatro ideas:
  1 · Lista editorial con filete: fecha en bloque, filete vertical (rojo solo en los movimientos hacia Junior)
  2 · Ficha con ruta: el último movimiento en ficha azul con la ruta dibujada escudo a escudo + lista corta
  3 · Línea de tiempo: eje vertical con el estado como nodo, agrupado por semana, sobre papel gris
  4 · Resumen por estados: tablero de conteo (2 cerrados, 2 negociando, 1 rumor) y la lista agrupada por estado
Estados en las cuatro: texto + indicador (relleno = Cerrado, medio = Negociando, vacío = Rumor).
Selección es la real de la Home (clases .sel*). Toma html/nueva/index.html, sustituye solo la sección L4 y añade
el CSS de la opción en un <style> propio (.mkN-). No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_mercado_opciones.py"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"


def ico(name, cls="icon icon--sm"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


# ---------------------------------------------------------------- datos de ejemplo (los de la Home); hoy: vie 6 nov 2026
MOVS = [
    dict(iso="2026-11-05", f="Ayer", wd="Ayer", d=5, mo="nov", t="Extremo derecho con pasado europeo", o="Medellín", to="Junior", st="Negociando", wk=0),
    dict(iso="2026-11-04", f="Mié 4 nov", wd="Mié", d=4, mo="nov", t="Volante de contención", o="Tolima", to="Junior", st="Cerrado", wk=0),
    dict(iso="2026-11-02", f="Lun 2 nov", wd="Lun", d=2, mo="nov", t="Delantero argentino", o="Millonarios", to="Junior", st="Rumor", wk=0),
    dict(iso="2026-10-30", f="Vie 30 oct", wd="Vie", d=30, mo="oct", t="Extremo izquierdo", o="América", to="Medellín", st="Negociando", wk=1),
    dict(iso="2026-10-28", f="Mié 28 oct", wd="Mié", d=28, mo="oct", t="Lateral izquierdo", o="Medellín", to="Millonarios", st="Cerrado", wk=1),
]
ST = {"Cerrado": "closed", "Negociando": "talks", "Rumor": "rumor"}
CREST = {"Medellín": "medellin", "Tolima": "tolima", "Millonarios": "millonarios", "América": "america", "Junior": "junior"}
NOTE = "Datos de ejemplo."


def crest(club, size, cls):
    return (f'<img class="{cls}" src="assets/img/escudo-{CREST[club]}.webp" alt="" width="{size}" height="{size}" '
            f'loading="lazy" decoding="async">')


def is_jr(m):
    return m["to"] == "Junior"


def route(p, m, crests=False):
    """«Origen → Destino» legible por lector de pantalla («Origen a Destino»); destino Junior en rojo Junior."""
    jr = f' class="{p}-jr"' if is_jr(m) else ""
    c1 = crest(m["o"], 16, f"{p}-mc") if crests else ""
    c2 = crest(m["to"], 16, f"{p}-mc") if crests else ""
    return (f'<span class="{p}-route">{c1}<span>{m["o"]}</span><span class="{p}-arr" aria-hidden="true">→</span>'
            f'<span class="visually-hidden"> a </span>{c2}<span{jr}>{m["to"]}</span></span>')


def state(p, m, dot=True):
    k = ST[m["st"]]
    d = f'<span class="{p}-dot" aria-hidden="true"></span>' if dot else ""
    return f'<span class="{p}-st {p}-st--{k}">{d}{m["st"]}</span>'


def date(p, m):
    return f'<time class="{p}-date" datetime="{m["iso"]}">{m["f"]}</time>'


def head():
    # Las clases reales de la Home: mismo rótulo, mismo filete y (con el alto mínimo de 44 px) la misma altura
    return '<div class="section-head"><h2 class="section-head__title" id="l4">Mercado de fichajes</h2></div>'


def foot(p):
    return (f'<div class="{p}-foot"><p class="{p}-note">{NOTE}</p>'
            f'<a class="link-action" href="mercado.html">Ver todo<span class="visually-hidden"> el mercado de fichajes</span>'
            f'{ico("caret-right")}</a></div>')


def section(p, comment, body):
    return (f'<!-- L4 · Mercado de fichajes · {comment} -->\n'
            f'      <section class="section {p}" aria-labelledby="l4" data-module="L4">\n'
            f'        {head()}\n        {body}\n      </section>')


def common_css(p, ink="var(--brand-600)"):
    return f'''
/* ---- {p}: base (Inter 400/500, sin mayúsculas sostenidas ni cursivas) ---- */
.{p} {{ margin-top: 0; color: var(--gray-900); font-family: var(--font-text); }}
.{p} :where(h3, p, ol, ul) {{ margin: 0; }}
.{p} :where(h3) {{ font-family: var(--font-text); font-weight: var(--fw-medium); font-style: normal; }}
.{p} :where(ol, ul) {{ padding: 0; list-style: none; }}
/* Rótulo: mismo alto de fila que «Selección Colombia» (cuyo enlace mide 44 px) */
.{p} .section-head__title {{ display: flex; align-items: center; min-height: var(--touch-min); }}
.{p} .link-action {{ font-weight: var(--fw-medium); }}
.{p} a:focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
.{p}-date {{ font-variant-numeric: var(--numeric); white-space: nowrap; }}
.{p}-route {{ display: inline-flex; flex-wrap: wrap; align-items: center; gap: 0 6px; min-width: 0; }}
.{p}-arr {{ color: var(--gray-600); }}
.{p}-jr {{ color: var(--junior-700); font-weight: var(--fw-medium); }}
.{p}-mc {{ flex: none; width: 16px; height: 16px; object-fit: contain; }}
/* Estado: texto + indicador (relleno = Cerrado, medio = Negociando, vacío = Rumor) */
.{p}-st {{ display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; font-size: var(--fs-label); line-height: 1.3;
  font-weight: var(--fw-medium); color: var(--gray-700); }}
.{p}-dot {{ flex: none; width: 10px; height: 10px; border-radius: 50%; border: 1.5px solid {ink}; box-sizing: border-box; }}
.{p}-st--closed .{p}-dot {{ background: {ink}; }}
.{p}-st--talks .{p}-dot {{ background: linear-gradient(90deg, {ink} 50%, transparent 50%); }}
/* Pie: nota de ejemplo + «Ver todo» */
.{p}-foot {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 12px; border-top: 1px solid var(--gray-200); }}
.{p}-note {{ font-size: var(--fs-label); line-height: 1.4; color: var(--gray-600); }}
/* Escritorio: el módulo llena el alto de Selección (misma fila de la retícula) */
@media (min-width: 1024px) {{
  .mk-split > .layout-split__rail {{ align-content: stretch; grid-template-rows: minmax(0, 1fr); }}
  .{p} {{ height: 100%; display: flex; flex-direction: column; }}
  .{p}-body {{ flex: 1; display: flex; flex-direction: column; min-height: 0; }}
  .{p}-foot {{ margin-top: auto; }}
}}
'''


# ============================================================================ 1 · Lista editorial con filete
def opt1():
    p = "mk1"
    rows = "".join(
        f'<li class="{p}-row{" " + p + "-row--jr" if is_jr(m) else ""}">'
        f'<time class="{p}-cal" datetime="{m["iso"]}"><span class="{p}-wd">{m["wd"]}</span><span class="{p}-dn">{m["d"]}</span>'
        f'<span class="{p}-mo">{m["mo"]}</span></time>'
        f'<span class="{p}-txt">{state(p, m)}<span class="{p}-t">{m["t"]}</span>{route(p, m)}</span></li>'
        for m in MOVS)
    body = f'''<div class="{p}-body">
          <ol class="{p}-list" role="list">{rows}</ol>
          {foot(p)}
        </div>'''
    return section(p, "opción 1: lista editorial con filete", body)


CSS1 = common_css("mk1") + '''
/* ===== 1 · Lista editorial con filete ===== */
.mk1-body { border-top: 6px solid var(--brand-600); }
.mk1-list { display: grid; }
.mk1-row { display: grid; grid-template-columns: 44px minmax(0, 1fr); align-items: stretch; gap: 0 14px; padding: 14px 0; border-bottom: 1px solid var(--gray-200); }
.mk1-row:last-child { border-bottom: 0; }
/* Fecha en bloque: día de la semana, número grande, mes */
.mk1-cal { display: grid; align-content: start; justify-items: center; padding-top: 1px; text-align: center; font-variant-numeric: var(--numeric); }
.mk1-wd, .mk1-mo { font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.mk1-dn { font-size: 1.5rem; line-height: 1.1; letter-spacing: -.02em; font-weight: var(--fw-medium); color: var(--brand-600); }
/* Filete vertical: gris; rojo Junior solo cuando el movimiento va hacia Junior */
.mk1-txt { display: grid; align-content: start; gap: 4px; min-width: 0; padding-left: 14px; border-left: 1px solid var(--gray-200); }
.mk1-row--jr .mk1-txt { border-left: 2px solid var(--junior-600); padding-left: 13px; }
.mk1-t { font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); text-wrap: pretty; }
.mk1-route { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mk1-foot { padding-top: 4px; border-top-color: var(--gray-900); }
@media (min-width: 600px) and (max-width: 1023px) {
  .mk1-list { grid-template-columns: 1fr 1fr; column-gap: var(--space-4); }
  .mk1-row:nth-last-child(2) { border-bottom: 0; }
}
@media (min-width: 1024px) {
  .mk1-list { flex: 1; display: flex; flex-direction: column; }
  .mk1-row { flex: 1 1 auto; align-content: center; padding: 10px 0; }
}
'''


# ============================================================================ 2 · Ficha con ruta
def opt2():
    p = "mk2"
    m0, rest = MOVS[0], MOVS[1:]
    card = f'''<article class="{p}-card">
            <p class="{p}-ck"><span class="{p}-kick">Último movimiento · {date(p, m0)}</span>{state(p, m0)}</p>
            <h3 class="{p}-ct">{m0["t"]}</h3>
            <div class="{p}-path" aria-hidden="true">
              <span class="{p}-end"><span class="{p}-badge">{crest(m0["o"], 34, p + "-bc")}</span><span class="{p}-club">{m0["o"]}</span></span>
              <span class="{p}-wire"><span class="{p}-wire-c">{ico("caret-right")}</span></span>
              <span class="{p}-end"><span class="{p}-badge">{crest(m0["to"], 34, p + "-bc")}</span><span class="{p}-club">{m0["to"]}</span></span>
            </div>
            <p class="visually-hidden">De {m0["o"]} a {m0["to"]}.</p>
          </article>'''
    rows = "".join(
        f'<li class="{p}-row"><span class="{p}-l1"><span class="{p}-t">{m["t"]}</span>{date(p, m)}</span>'
        f'<span class="{p}-l2">{route(p, m, crests=True)}{state(p, m)}</span></li>' for m in rest)
    body = f'''<div class="{p}-body">
          {card}
          <ol class="{p}-list" role="list">{rows}</ol>
          {foot(p)}
        </div>'''
    return section(p, "opción 2: ficha con la ruta escudo a escudo", body)


CSS2 = common_css("mk2") + '''
/* ===== 2 · Ficha con ruta ===== */
/* Ficha azul: 20 px de relleno en los cuatro lados; nada toca el borde */
.mk2-card { display: grid; gap: 10px; padding: 16px 20px 18px; background: var(--brand-600); color: var(--white); border-top: 6px solid var(--brand-900); }
.mk2-ck { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 12px; font-size: var(--fs-label); line-height: 1.3; }
.mk2-kick { color: var(--color-on-brand-muted); }
.mk2-ct { font-size: var(--fs-title-md); line-height: var(--lh-snug); letter-spacing: var(--ls-title); text-wrap: balance; }
/* La ruta dibujada: escudo, cable con flecha, escudo */
.mk2-path { display: grid; grid-template-columns: auto minmax(0, 1fr) auto; align-items: start; gap: 0 8px; }
.mk2-end { display: grid; justify-items: center; gap: 6px; min-width: 64px; }
.mk2-badge { display: grid; place-items: center; width: 46px; height: 46px; border-radius: 50%; background: var(--white); }
.mk2-bc { width: 28px; height: 28px; object-fit: contain; }
.mk2-club { font-size: var(--fs-label); line-height: 1.2; color: var(--white); white-space: nowrap; }
.mk2-wire { position: relative; display: grid; place-items: center; height: 46px; }
.mk2-wire::before { content: ""; position: absolute; left: 0; right: 0; top: 50%; border-top: 2px dashed rgba(255, 255, 255, .55); }
.mk2-wire-c { position: relative; display: grid; place-items: center; width: 24px; height: 24px; border-radius: 50%; background: var(--white); color: var(--brand-600); }
.mk2-card .mk2-st { color: var(--white); }
.mk2-card .mk2-dot { border-color: var(--white); }
.mk2-card .mk2-st--closed .mk2-dot { background: var(--white); }
.mk2-card .mk2-st--talks .mk2-dot { background: linear-gradient(90deg, var(--white) 50%, transparent 50%); }
/* Lista corta: dos líneas por movimiento, el estado puede bajar de línea pero nunca se corta */
.mk2-list { display: grid; }
.mk2-row { display: grid; gap: 4px; padding: 9px 0; border-bottom: 1px solid var(--gray-200); }
.mk2-row:last-child { border-bottom: 0; }
.mk2-l1 { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; }
.mk2-t { min-width: 0; font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.mk2-l1 .mk2-date { flex: none; font-size: var(--fs-label); color: var(--gray-600); }
.mk2-l2 { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 4px 12px; }
.mk2-route { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mk2-foot { padding-top: 4px; }
@media (min-width: 600px) and (max-width: 1023px) {
  .mk2-body { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: var(--space-4); align-items: start; }
  .mk2-foot { grid-column: 1 / -1; }
}
@media (min-width: 1024px) {
  .mk2-list { flex: 1; display: flex; flex-direction: column; }
  .mk2-row { flex: 1 1 auto; align-content: center; }
}
'''


# ============================================================================ 3 · Línea de tiempo
def opt3():
    p = "mk3"

    def item(m):
        k = ST[m["st"]]
        jr = crest("Junior", 16, p + "-mc") if is_jr(m) else ""
        return (f'<li class="{p}-it {p}-it--{k}"><span class="{p}-node" aria-hidden="true"></span>'
                f'<span class="{p}-top">{date(p, m)}{state(p, m, dot=False)}</span>'
                f'<span class="{p}-t">{m["t"]}</span><span class="{p}-sub">{route(p, m)}{jr}</span></li>')
    weeks = [("Esta semana", [m for m in MOVS if m["wk"] == 0]), ("Semana pasada", [m for m in MOVS if m["wk"] == 1])]
    groups = "".join(
        f'<li class="{p}-wk"><h3 class="{p}-wl">{label}</h3><ol class="{p}-line" role="list">{"".join(item(m) for m in ms)}</ol></li>'
        for label, ms in weeks)
    body = f'''<div class="{p}-body">
          <ol class="{p}-weeks" role="list">{groups}</ol>
          {foot(p)}
        </div>'''
    return section(p, "opción 3: línea de tiempo por semanas", body)


CSS3 = common_css("mk3") + '''
/* ===== 3 · Línea de tiempo: papel gris con relleno de 20 px, el estado es el nodo del eje ===== */
.mk3-body { padding: 14px 20px 0; background: var(--gray-50); border-top: 6px solid var(--brand-600); }
.mk3-weeks { display: grid; gap: 6px; padding-bottom: 8px; }
.mk3-wk { display: grid; gap: 4px; }
.mk3-wl { display: flex; align-items: center; gap: 10px; font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.mk3-wl::after { content: ""; flex: 1; border-top: 1px solid var(--gray-200); }
.mk3-line { position: relative; display: grid; }
.mk3-line::before { content: ""; position: absolute; left: 7px; top: 8px; bottom: 8px; width: 2px; background: var(--brand-100); }
.mk3-it { position: relative; display: grid; gap: 2px; padding: 5px 0 8px 30px; }
.mk3-node { position: absolute; left: 0; top: 6px; width: 16px; height: 16px; border-radius: 50%; border: 2px solid var(--brand-600);
  background: var(--white); box-sizing: border-box; }
.mk3-it--closed .mk3-node { background: var(--brand-600); }
.mk3-it--talks .mk3-node { background: linear-gradient(90deg, var(--brand-600) 50%, var(--white) 50%); }
.mk3-top { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0 8px; font-size: var(--fs-label); line-height: 1.4; }
.mk3-top .mk3-date { color: var(--gray-600); }
.mk3-top .mk3-date::after { content: "·"; margin-left: 8px; color: var(--gray-400); }
.mk3-st { color: var(--brand-600); }
.mk3-t { font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); text-wrap: pretty; }
.mk3-sub { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 8px; font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
/* Clave de los nodos */
.mk3-key { display: flex; flex-wrap: wrap; gap: 4px 14px; padding: 8px 0 10px; font-size: var(--fs-label); color: var(--gray-600); }
.mk3-k { display: inline-flex; align-items: center; gap: 6px; }
.mk3-k::before { content: ""; width: 10px; height: 10px; border-radius: 50%; border: 1.5px solid var(--brand-600); box-sizing: border-box; background: var(--white); }
.mk3-k--closed::before { background: var(--brand-600); }
.mk3-k--talks::before { background: linear-gradient(90deg, var(--brand-600) 50%, var(--white) 50%); }
.mk3-foot { padding-top: 2px; padding-bottom: 2px; }
@media (min-width: 600px) and (max-width: 1023px) {
  .mk3-weeks { grid-template-columns: 1fr 1fr; column-gap: var(--space-4); }
}
@media (min-width: 1024px) {
  .mk3-weeks { flex: 1; align-content: space-between; }
}
'''


# ============================================================================ 4 · Resumen por estados
def opt4():
    p = "mk4"
    order = ["Cerrado", "Negociando", "Rumor"]
    count = {s: sum(1 for m in MOVS if m["st"] == s) for s in order}
    n_jr = sum(1 for m in MOVS if is_jr(m))
    cells = "".join(f'<i class="{p}-cell {p}-cell--{ST[m["st"]]}"></i>'
                    for s in order for m in MOVS if m["st"] == s)
    tally = "".join(
        f'<li class="{p}-tl"><span class="{p}-tn">{count[s]}</span>{state(p, dict(st=s))}</li>' for s in order)
    groups = "".join(
        f'<li class="{p}-g"><h3 class="{p}-gh">{state(p, dict(st=s))}<span class="{p}-gc">{count[s]}</span></h3>'
        f'<ol class="{p}-gl" role="list">' + "".join(
            f'<li class="{p}-row"><span class="{p}-t">{m["t"]}</span><span class="{p}-l2">{route(p, m)}{date(p, m)}</span></li>'
            for m in MOVS if m["st"] == s) + '</ol></li>'
        for s in order)
    body = f'''<div class="{p}-body">
          <div class="{p}-board">
            <p class="{p}-bt"><span class="{p}-tot"><span class="{p}-big">{len(MOVS)}</span> movimientos</span><span class="{p}-jrn">{crest("Junior", 18, p + "-mc")}{n_jr} hacia Junior</span></p>
            <p class="{p}-bar" aria-hidden="true">{cells}</p>
            <ul class="{p}-tally" role="list">{tally}</ul>
          </div>
          <ol class="{p}-groups" role="list">{groups}</ol>
          {foot(p)}
        </div>'''
    return section(p, "opción 4: resumen por estados", body)


CSS4 = common_css("mk4") + '''
/* ===== 4 · Resumen por estados: tablero de conteo y lista agrupada ===== */
.mk4-board { display: grid; gap: 10px; padding: 14px 20px 16px; background: var(--brand-600); color: var(--white); border-top: 6px solid var(--brand-900); }
.mk4-bt { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 4px 12px; font-size: var(--fs-meta); line-height: 1.35; color: var(--white); }
.mk4-big { font-size: 1.75rem; line-height: 1; letter-spacing: -.02em; font-weight: var(--fw-medium); font-variant-numeric: var(--numeric); }
.mk4-tot { display: inline-flex; align-items: baseline; gap: 6px; }
.mk4-jrn { display: inline-flex; align-items: center; gap: 6px; color: var(--white); }
.mk4-jrn .mk4-mc { width: 18px; height: 18px; }
/* La barra: una celda por movimiento, con el mismo indicador (relleno, medio, vacío) */
.mk4-bar { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 4px; }
.mk4-cell { display: block; height: 10px; border: 1.5px solid var(--white); box-sizing: border-box; }
.mk4-cell--closed { background: var(--white); }
.mk4-cell--talks { background: linear-gradient(90deg, var(--white) 50%, transparent 50%); }
.mk4-tally { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 8px; }
.mk4-tl { display: inline-flex; align-items: center; gap: 4px; }
.mk4-tally .mk4-st { gap: 5px; }
.mk4-tn { font-size: var(--fs-title-sm); line-height: 1.2; font-weight: var(--fw-medium); font-variant-numeric: var(--numeric); }
.mk4-board .mk4-st { color: var(--white); }
.mk4-board .mk4-dot { border-color: var(--white); }
.mk4-board .mk4-st--closed .mk4-dot { background: var(--white); }
.mk4-board .mk4-st--talks .mk4-dot { background: linear-gradient(90deg, var(--white) 50%, transparent 50%); }
/* Grupos por estado */
.mk4-groups { display: grid; gap: 0; padding-top: 4px; }
.mk4-gh { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 6px 0 4px; border-bottom: 1px solid var(--gray-900); }
.mk4-gh .mk4-st { font-size: var(--fs-meta); color: var(--gray-900); }
.mk4-gc { font-size: var(--fs-label); color: var(--gray-600); font-variant-numeric: var(--numeric); }
.mk4-row { display: grid; gap: 1px; padding: 4px 0; border-bottom: 1px solid var(--gray-200); }
.mk4-g .mk4-row:last-child { border-bottom: 0; }
.mk4-t { font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.mk4-l2 { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 0 12px; }
.mk4-route { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mk4-l2 .mk4-date { font-size: var(--fs-label); color: var(--gray-600); }
.mk4-foot { padding-top: 2px; }
@media (min-width: 600px) and (max-width: 1023px) {
  .mk4-groups { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--space-3); }
}
@media (min-width: 1024px) {
  .mk4-groups { flex: 1; align-content: space-evenly; }
}
'''

OPTS = {
    1: ("Mercado de fichajes, opción 1: lista editorial con filete", opt1, CSS1),
    2: ("Mercado de fichajes, opción 2: ficha con ruta", opt2, CSS2),
    3: ("Mercado de fichajes, opción 3: línea de tiempo", opt3, CSS3),
    4: ("Mercado de fichajes, opción 4: resumen por estados", opt4, CSS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


m7_at = SRC.index('data-module="M7"')
split_at = SRC.rindex('<div class="layout-split">', 0, m7_at)
l4_at = SRC.index('data-module="L4"')
start = SRC.rindex("<!-- L4", 0, l4_at)
end = SRC.index("</section>", l4_at) + len("</section>")
for n, (title, fn, css) in OPTS.items():
    body = fn()
    page = SRC[:start] + body + SRC[end:]
    page = page[:split_at] + '<div class="layout-split mk-split">' + page[split_at + len('<div class="layout-split">'):]
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{title} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en la opción {n}"
    for bad in ("TikTok", "WhatsApp", "radio.html"):
        assert bad not in visible, f"{bad} en la opción {n}"
    assert body.count("<h2") == 1, f"h2 en la opción {n}"
    for bad in ("uppercase", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "fw-bold", "fw-black",
                "fw-semibold", "box-shadow", "live-", "status-chip"):
        assert bad not in body + css, f"{bad} en la opción {n}"
    (OUT / f"mercado-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
