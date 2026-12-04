#!/usr/bin/env python3
"""Opciones del par M7 «Selección Colombia» + L4 «Mercado de fichajes»: html/nueva/opciones/seleccion-1..4.html.
Problema: M7 (una noticia y dos titulares, sin identidad de Selección) termina muy arriba y deja un hueco
blanco junto a L4, que es mucho más alto; el título «Mercado de fichajes» se parte, la fecha y la ruta se
parten en dos líneas y los tres estados usan tres cajas distintas. Cuatro conceptos, cada uno rediseña el par:
  1 · Cartel del partido: Colombia vs. Perú como protagonista + noticia; mercado en lista compacta con resumen de Junior
  2 · La lista: la noticia + la convocatoria por líneas (cuadros); mercado como tabla de tres columnas
  3 · Doble página: dos paneles de la misma altura bajo una barra de color; foto con titular encima y pizarra azul
  4 · Afiche y línea: gran titular tipo afiche + lista numerada; mercado como línea de tiempo vertical
Estados del mercado en las cuatro: un solo lenguaje, texto + punto (relleno = Cerrado, medio = Negociando,
vacío = Rumor). Toma la Home generada (html/nueva/index.html), sustituye solo el bloque de dos columnas de
M7 + L4 y añade el CSS de la opción en un <style> propio (.smN- para la Selección, .mfN- para el mercado).
No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_seleccion_opciones.py"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"


def ico(name, cls="icon icon--sm"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


# ---------------------------------------------------------------- contenido (el de la Home actual)
FEAT = dict(
    topic="Convocatoria",
    title="Qué pide el técnico al medio campo para el amistoso con Perú",
    meta="<time datetime='2026-11-06T11:00-05:00'>Hace 9 horas</time> · 5 min de lectura",
    alt="Jugadores de la Selección con camiseta amarilla celebran un gol con los brazos en alto, con la tribuna amarilla de fondo",
)
HEADS = [
    dict(href="articulo.html", title="Perú, en cinco claves: cómo juega y dónde duele", meta="Rival · Hace 10 horas", video=False),
    dict(href="video.html", title="Debate: ¿es Perú el rival ideal para esta fecha FIFA?", meta="Debate · 19 min", video=True),
]
# Próximo partido (data-ejemplo.json · calendario_seleccion.proximos[0]); hoy es viernes 6 de noviembre de 2026
MATCH = dict(dia="2026-11-13T19:30-05:00", fecha="Viernes 13 de noviembre", fecha_c="Vie 13 nov", hora="7:30 p. m.",
             torneo="Amistoso · Fecha FIFA de noviembre", canal="Caracol TV", faltan=7)
# Mercado: los cinco movimientos de la Home (m1, m2, m4, m5, m6)
MOVS = [
    dict(iso="2026-11-05", f="Ayer", t="Extremo derecho con pasado europeo", o="Medellín", d="Junior", st="Negociando"),
    dict(iso="2026-11-04", f="Mié 4 nov", t="Volante de contención", o="Tolima", d="Junior", st="Cerrado"),
    dict(iso="2026-11-02", f="Lun 2 nov", t="Delantero argentino", o="Millonarios", d="Junior", st="Rumor"),
    dict(iso="2026-10-30", f="Vie 30 oct", t="Extremo izquierdo", o="América", d="Medellín", st="Negociando"),
    dict(iso="2026-10-28", f="Mié 28 oct", t="Lateral izquierdo", o="Medellín", d="Millonarios", st="Cerrado"),
]
ST = {"Cerrado": "closed", "Negociando": "talks", "Rumor": "rumor"}
NOTE_MF = "Estados de ejemplo, definidos por la redacción."
# Convocatoria por líneas (opción 2): dato de ejemplo, sin nombres
LINES = [("Porteros", 3, 0), ("Defensas", 8, 2), ("Medios", 8, 2), ("Delanteros", 6, 1)]


def esc(name, size=64, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="assets/img/escudo-{name}.webp" alt="" width="{size}" height="{size}" loading="lazy" decoding="async">'


def feat_img(cls="", pos="40% 40%"):
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="assets/img/seleccion-gol.webp" alt="{FEAT["alt"]}" width="520" height="358" '
            f'style="object-position: {pos}" loading="lazy" decoding="async">')


def head(p, hid, title, href, more, sr=""):
    s = f'<span class="visually-hidden">{sr}</span>' if sr else ""
    return (f'<div class="{p}-head"><h2 class="{p}-h2" id="{hid}">{title}</h2>'
            f'<a class="{p}-more" href="{href}">{more}{s}{ico("caret-right")}</a></div>')


def sel_head(p):
    return head(p, "m7", "Selección Colombia", "seleccion.html", "Ir a la Selección")


def mf_head(p, link=True):
    if not link:
        return f'<div class="{p}-head"><h2 class="{p}-h2" id="l4">Mercado de fichajes</h2></div>'
    return head(p, "l4", "Mercado de fichajes", "mercado.html", "Ver todo", " el mercado de fichajes")


def route(p, m):
    d = m["d"]
    dcls = f' class="{p}-jr"' if d == "Junior" else ""
    return (f'<span class="{p}-route">{m["o"]}<span aria-hidden="true"> → </span>'
            f'<span class="visually-hidden"> a </span><span{dcls}>{d}</span></span>')


def state(p, m):
    k = ST[m["st"]]
    return f'<span class="{p}-st {p}-st--{k}"><span class="{p}-dot" aria-hidden="true"></span>{m["st"]}</span>'


def date(p, m):
    return f'<time class="{p}-date" datetime="{m["iso"]}">{m["f"]}</time>'


def head_link(p, h, cls=""):
    vid = (f'<span class="{p}-vid" aria-hidden="true">{ico("play-fill", "icon")}</span><span class="visually-hidden">Video: </span>'
           if h["video"] else "")
    return f'<a class="{p}-card-link {cls}" href="{h["href"]}">{vid}{h["title"]}</a>'


def common_css(p):
    """Base de un módulo: Inter 400/500, sin mayúsculas sostenidas ni cursivas, encabezado unificado de la Home."""
    return f'''
/* ---- {p}: base (Inter 400/500, sin mayúsculas sostenidas ni cursivas) ---- */
.{p} {{ color: var(--gray-900); font-family: var(--font-text); }}
.{p} :where(h2, h3, h4, p, ol, ul, figure, table) {{ margin: 0; }}
.{p} :where(h2, h3, h4) {{ font-family: var(--font-text); font-weight: var(--fw-medium); font-style: normal; text-wrap: balance; }}
.{p} :where(ol, ul) {{ padding: 0; list-style: none; }}
.{p} a {{ color: inherit; text-decoration: none; }}
.{p} :where(a, button):focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
.{p}-head {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 var(--space-2);
  margin-bottom: var(--space-3); padding-top: var(--space-2); border-top: var(--border-rule) solid var(--gray-900); }}
.{p}-h2 {{ font-size: clamp(1.5rem, 1.2rem + 1vw, 1.75rem); line-height: var(--lh-title); letter-spacing: var(--ls-display); white-space: nowrap; }}
.{p} .{p}-more {{ display: inline-flex; align-items: center; gap: var(--space-half); min-height: var(--touch-min); color: var(--brand-600);
  font-size: var(--fs-ui); font-weight: var(--fw-medium); white-space: nowrap; }}
.{p} .{p}-more:hover {{ text-decoration: underline; text-underline-offset: 3px; }}
.{p}-card-link::after {{ content: ""; position: absolute; inset: 0; z-index: 1; }}
.{p} :has(> .{p}-card-link:focus-visible) {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
.{p} .{p}-card-link:focus-visible {{ outline: none; }}
.{p}-note {{ font-size: var(--fs-label); line-height: 1.4; color: var(--gray-600); }}
'''


def sel_css(p):
    """Piezas de la Selección: amarillo de la camiseta como token local (texto siempre tinta encima)."""
    return common_css(p) + f'''
.{p} {{ --sel-300: #FCD116; /* amarillo camiseta: tinta gray-900 encima 12.9:1; nunca texto blanco */
  --sel-500: #E0B400; /* borde del amarillo sobre blanco */ }}
.{p}-tag {{ display: inline-flex; align-items: center; padding: 6px 12px; background: var(--brand-600); color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; white-space: nowrap; }}
.{p}-tag--sel {{ background: var(--sel-300); color: var(--gray-900); }}
.{p}-strip {{ display: inline-block; padding: .02em .16em .06em; margin-inline: -.04em; background: var(--sel-300); color: var(--gray-900); rotate: -2deg;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }}
.{p}-tape {{ position: absolute; z-index: 3; display: block; width: 84px; height: 22px; background: var(--cb-tape); pointer-events: none; }}
.{p}-st-c {{ flex: none; display: grid; place-items: center; width: var(--st, 72px); height: var(--st, 72px); border-radius: 50%;
  background: var(--white); border: 1px solid var(--gray-200); }}
.{p}-st-c > img {{ width: 64%; height: 64%; object-fit: contain; }}
.{p}-photo {{ position: relative; background: var(--gray-100); overflow: hidden; }}
.{p}-photo > img {{ position: absolute; inset: 0; display: block; width: 100%; height: 100%; object-fit: cover; }}
.{p}-meta {{ font-size: var(--fs-meta); line-height: var(--lh-ui); color: var(--gray-600); font-variant-numeric: var(--numeric); }}
.{p}-vid {{ display: inline-grid; place-items: center; width: 20px; height: 20px; margin-right: 6px; border-radius: 50%; background: var(--brand-600);
  color: var(--white); vertical-align: -3px; }}
.{p}-vid .icon {{ width: 10px; height: 10px; margin-left: 1px; }}
'''


def mf_css(p, on_dark=False):
    """Piezas del mercado: un solo lenguaje de estado (texto + punto relleno / medio / vacío)."""
    c = "var(--white)" if on_dark else "var(--brand-600)"
    return common_css(p) + f'''
.{p}-route {{ white-space: nowrap; }}
.{p}-jr {{ color: var(--junior-700); font-weight: var(--fw-medium); }}
.{p}-date {{ white-space: nowrap; font-variant-numeric: var(--numeric); }}
.{p}-st {{ display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; font-size: var(--fs-meta); line-height: 1.3; color: var(--gray-700); }}
.{p}-dot {{ flex: none; width: 10px; height: 10px; border-radius: 50%; border: 1.5px solid {c}; box-sizing: border-box; }}
.{p}-st--closed .{p}-dot {{ background: {c}; }}
.{p}-st--talks .{p}-dot {{ background: linear-gradient(90deg, {c} 50%, transparent 50%); }}
.{p}-st--rumor .{p}-dot {{ background: transparent; }}
'''


def split(cls, main, rail):
    return (f'<div class="layout-split {cls}">\n    <div class="layout-split__main">\n      {main}\n    </div>\n'
            f'    <div class="layout-split__rail">\n      {rail}\n    </div>\n  </div>')


EQUAL = '''
/* Alturas iguales en escritorio: las dos columnas se estiran a la fila y cada módulo la llena */
@media (min-width: 1024px) {
  .{s} > .layout-split__rail { align-content: stretch; grid-template-rows: minmax(0, 1fr); }
  .{s} > div > section { height: 100%; display: flex; flex-direction: column; margin-top: 0; }
}
'''


# ============================================================================ 1 · Cartel del partido
def opt1():
    p, q = "sm1", "mf1"
    heads = "".join(f'<li class="{p}-li">{head_link(p, h)}<span class="{p}-meta">{h["meta"]}</span></li>' for h in HEADS)
    m7 = f'''<!-- M7 · Selección Colombia · opción 1: el próximo partido manda -->
      <section class="section {p}" aria-labelledby="m7" data-module="M7">
        {sel_head(p)}
        <div class="{p}-match">
          <p class="{p}-tag {p}-tag--paper {p}-ml">Próximo partido</p>
          <div class="{p}-vs" aria-hidden="true">
            <span class="{p}-st-c {p}-st-c--a">{esc("colombia")}</span>
            <span class="{p}-st-c {p}-st-c--b">{esc("peru")}</span>
          </div>
          <div class="{p}-mi">
            <h3 class="{p}-mt">Colombia vs. Perú</h3>
            <p class="{p}-mm">{MATCH["torneo"]}</p>
            <p class="{p}-mm"><time datetime="{MATCH["dia"]}">{MATCH["fecha"]} · {MATCH["hora"]}</time> · {MATCH["canal"]}</p>
          </div>
          <p class="{p}-count"><span class="{p}-cl">Faltan</span><span class="{p}-cn">{MATCH["faltan"]}</span><span class="{p}-cl">días</span></p>
          <a class="{p}-btn" href="seleccion.html">Previa y convocatoria{ico("caret-right")}</a>
        </div>
        <article class="{p}-feat">
          <div class="{p}-photo">{feat_img()}<span class="{p}-tape {p}-tape--a" aria-hidden="true"></span></div>
          <div class="{p}-fb">
            <p class="{p}-tag">{FEAT["topic"]}</p>
            <h3 class="{p}-ft"><a class="{p}-card-link" href="articulo.html">{FEAT["title"]}</a></h3>
            <p class="{p}-meta">{FEAT["meta"]}</p>
          </div>
        </article>
        <ul class="{p}-list" role="list">{heads}</ul>
        <p class="{p}-note">Hora y canal del partido: dato de ejemplo.</p>
      </section>'''
    rows = "".join(
        f'<li class="{q}-row"><span class="{q}-side">{date(q, m)}{state(q, m)}</span><span class="{q}-t">{m["t"]}</span>'
        f'<span class="{q}-sub">{route(q, m)}</span></li>' for m in MOVS)
    l4 = f'''<!-- L4 · Mercado de fichajes · opción 1: lista compacta con resumen de Junior -->
      <section class="section {q}" aria-labelledby="l4" data-module="L4">
        {mf_head(q)}
        <div class="{q}-sum">
          <span class="{q}-crest">{esc("junior", 40)}</span>
          <p class="{q}-sum-t"><span class="{q}-sum-n">3</span> de 5 movimientos van hacia Junior</p>
          <ul class="{q}-sum-l" role="list">
            <li>{state(q, MOVS[1])}</li><li>{state(q, MOVS[0])}</li><li>{state(q, MOVS[2])}</li>
          </ul>
        </div>
        <ol class="{q}-list" role="list">{rows}</ol>
        <p class="{q}-note">{NOTE_MF}</p>
      </section>'''
    return split("sm1-split", m7, l4)


CSS1 = sel_css("sm1") + mf_css("mf1") + EQUAL.replace("{s}", "sm1-split") + '''
/* ===== 1 · Cartel del partido ===== */
/* El cartel: azul liso, escudos en pegatina, «Faltan 7 días» en amarillo de la camiseta */
.sm1-match { position: relative; display: grid; grid-template-columns: auto minmax(0, 1fr); align-items: center; gap: var(--space-2) var(--space-3);
  padding: var(--space-4) var(--space-3) var(--space-3); background: var(--brand-600); color: var(--white); }
.sm1-ml { position: absolute; top: -14px; left: var(--space-3); }
.sm1-tag--paper { background: var(--white); color: var(--brand-600); border: 1px solid var(--brand-600); }
.sm1-vs { display: flex; align-items: center; }
.sm1-st-c { --st: 68px; border-color: transparent; }
.sm1-st-c--a { rotate: -6deg; }
.sm1-st-c--b { margin-left: -12px; rotate: 7deg; }
.sm1-mi { display: grid; gap: 4px; min-width: 0; }
.sm1-mt { font-size: clamp(1.5rem, 1.2rem + 1.2vw, 2.25rem); line-height: 1.05; letter-spacing: -.03em; }
.sm1-mm { font-size: var(--fs-meta); line-height: 1.4; color: rgba(255,255,255,.88); font-variant-numeric: var(--numeric); }
.sm1-count { display: inline-flex; align-items: baseline; gap: 6px; justify-self: start; padding: 6px 12px 8px; background: var(--sel-300); color: var(--gray-900);
  rotate: -3deg; font-variant-numeric: var(--numeric); }
.sm1-cn { font-size: 2rem; line-height: 1; letter-spacing: -.03em; font-weight: var(--fw-medium); }
.sm1-cl { font-size: var(--fs-meta); }
.sm1 .sm1-btn { display: inline-flex; align-items: center; justify-content: center; gap: 4px; min-height: var(--touch-min); padding-inline: var(--space-2);
  border-radius: var(--radius-ctrl); background: var(--white); color: var(--brand-600); font-size: var(--fs-ui); font-weight: var(--fw-medium); white-space: nowrap; }
.sm1 .sm1-btn:hover { background: var(--brand-50); }
.sm1 .sm1-match a:focus-visible { outline-color: var(--white); }
.sm1-count, .sm1-btn { grid-column: 1 / -1; }
.sm1-vs { grid-column: 1 / -1; }
.sm1-mi { grid-column: 1 / -1; }
/* La noticia */
.sm1-feat { position: relative; display: grid; gap: var(--space-2); margin-top: var(--space-4); }
.sm1-feat .sm1-photo { aspect-ratio: 16 / 10; }
.sm1-tape--a { top: -8px; right: 28px; rotate: 6deg; }
.sm1-fb { display: flex; flex-direction: column; align-items: flex-start; gap: 10px; min-width: 0; }
.sm1-ft { font-size: clamp(1.375rem, 1.2rem + .6vw, 1.75rem); line-height: var(--lh-title); letter-spacing: var(--ls-display); }
.sm1-feat:hover .sm1-ft a, .sm1-li:hover .sm1-card-link { text-decoration: underline; text-underline-offset: 4px; }
.sm1-list { display: grid; margin-top: var(--space-3); border-top: 1px solid var(--gray-200); }
.sm1-li { position: relative; display: grid; gap: 4px; align-content: start; padding: 14px 0; border-bottom: 1px solid var(--gray-200); }
.sm1-li .sm1-card-link { font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.sm1-note { margin-top: var(--space-2); }
/* Mercado: lista compacta */
.mf1-sum { display: grid; grid-template-columns: auto minmax(0, 1fr); align-items: center; gap: 6px 12px; padding: 12px 14px; background: var(--gray-50); }
.mf1-crest { display: grid; place-items: center; width: 52px; height: 52px; border-radius: 50%; background: var(--white); border: 1px solid var(--gray-200); }
.mf1-crest img { width: 30px; height: 30px; object-fit: contain; }
.mf1-sum-t { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mf1-sum-n { font-size: 1.25rem; line-height: 1; color: var(--junior-700); font-weight: var(--fw-medium); font-variant-numeric: var(--numeric); }
.mf1-sum-l { grid-column: 1 / -1; display: flex; flex-wrap: wrap; gap: 4px 14px; padding-top: 8px; border-top: 1px solid var(--gray-200); }
.mf1-sum-l .mf1-st { font-size: var(--fs-label); }
.mf1-list { margin-top: var(--space-2); border-top: 1px solid var(--gray-200); }
.mf1-row { display: grid; grid-template-columns: 5.75rem minmax(0, 1fr); gap: 2px 10px; padding: 12px 0; border-bottom: 1px solid var(--gray-200); }
.mf1-side { grid-row: span 2; display: grid; align-content: start; gap: 6px; padding-top: 2px; }
.mf1-date { font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.mf1-side .mf1-st { font-size: var(--fs-label); }
.mf1-t { font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.mf1-sub { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mf1-note { margin-top: var(--space-2); }
@media (min-width: 600px) {
  .sm1-match { grid-template-columns: auto minmax(0, 1fr) auto; }
  .sm1-vs { grid-column: 1; grid-row: 1; }
  .sm1-mi { grid-column: 2; grid-row: 1; }
  .sm1-count { grid-column: 3; grid-row: 1; justify-self: end; }
  .sm1-mi { grid-column: 2; }
  .sm1-btn { grid-column: 2 / -1; justify-self: start; }
  .sm1-feat { grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); gap: var(--space-3); align-items: center; }
  .sm1-list { grid-template-columns: 1fr 1fr; column-gap: var(--space-3); }
}
@media (min-width: 1024px) {
  .sm1-match { grid-template-columns: auto minmax(0, 1fr) auto auto; padding: var(--space-4) var(--space-4) var(--space-3); }
  .sm1-count { grid-column: 3; }
  .sm1-btn { grid-column: 4; grid-row: 1; }
  .sm1-note, .mf1-note { margin-top: auto; padding-top: var(--space-2); }
  .mf1-list { flex: 1; display: flex; flex-direction: column; }
  .mf1-row { flex: 1; align-content: center; }
}
'''


# ============================================================================ 2 · La lista
def opt2():
    p, q = "sm2", "mf2"
    total = sum(n for _, n, _ in LINES)
    nov = sum(x for *_, x in LINES)
    def squares(n, new):
        return "".join('<i class="%s-q%s"></i>' % (p, (" %s-q--new" % p) if i >= n - new else "") for i in range(n))

    def sr(name, n, new):
        extra = f", {new} novedades" if new > 1 else (", 1 novedad" if new == 1 else "")
        return f"{name}: {n} convocados{extra}."
    lines = "".join(
        f'<li class="{p}-line"><span class="{p}-ln" aria-hidden="true">{name}</span><span class="{p}-lc" aria-hidden="true">{n}</span>'
        f'<span class="{p}-sq" aria-hidden="true">{squares(n, new)}</span>'
        f'<span class="visually-hidden">{sr(name, n, new)}</span></li>'
        for name, n, new in LINES)
    heads = "".join(f'<li class="{p}-li">{head_link(p, h)}<span class="{p}-meta">{h["meta"]}</span></li>' for h in HEADS)
    m7 = f'''<!-- M7 · Selección Colombia · opción 2: la noticia y la convocatoria por líneas -->
      <section class="section {p}" aria-labelledby="m7" data-module="M7">
        {sel_head(p)}
        <div class="{p}-grid">
          <article class="{p}-feat">
            <div class="{p}-photo">{feat_img()}</div>
            <p class="{p}-tag {p}-ftag">{FEAT["topic"]}</p>
            <h3 class="{p}-ft"><a class="{p}-card-link" href="articulo.html">{FEAT["title"]}</a></h3>
            <p class="{p}-meta">{FEAT["meta"]}</p>
          </article>
          <div class="{p}-call">
            <h3 class="{p}-ct">La lista para Perú, por líneas</h3>
            <p class="{p}-cs"><span class="{p}-strip">{total} convocados</span> y {nov} novedades</p>
            <ul class="{p}-lines" role="list">{lines}</ul>
            <p class="{p}-key" aria-hidden="true"><span><i class="{p}-q"></i>Convocado</span><span><i class="{p}-q {p}-q--new"></i>Novedad</span></p>
            <p class="{p}-next"><span class="{p}-nl">Vs. Perú</span><time datetime="{MATCH["dia"]}">{MATCH["fecha_c"]} · {MATCH["hora"]}</time></p>
            <p class="{p}-note">Convocatoria, hora y novedades: dato de ejemplo.</p>
          </div>
        </div>
        <ul class="{p}-list" role="list">{heads}</ul>
      </section>'''
    rows = "".join(
        f'<tr><td class="{q}-c1">{date(q, m)}</td><td class="{q}-c2"><span class="{q}-t">{m["t"]}</span>{route(q, m)}</td>'
        f'<td class="{q}-c3">{state(q, m)}</td></tr>' for m in MOVS)
    l4 = f'''<!-- L4 · Mercado de fichajes · opción 2: tabla de tres columnas -->
      <section class="section {q}" aria-labelledby="l4" data-module="L4">
        {mf_head(q)}
        <table class="{q}-table">
          <caption class="visually-hidden">Últimos movimientos del mercado: fecha, jugador, ruta y estado</caption>
          <thead><tr><th scope="col">Fecha</th><th scope="col">Movimiento</th><th scope="col">Estado</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
        <p class="{q}-key" aria-hidden="true">{state(q, MOVS[1])}{state(q, MOVS[0])}{state(q, MOVS[2])}</p>
        <p class="{q}-note">{NOTE_MF}</p>
      </section>'''
    return split("sm2-split", m7, l4)


CSS2 = sel_css("sm2") + mf_css("mf2") + EQUAL.replace("{s}", "sm2-split") + '''
/* ===== 2 · La lista ===== */
.sm2-grid { display: grid; gap: var(--space-4); }
.sm2-feat { position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: 10px; min-width: 0; }
.sm2-feat .sm2-photo { align-self: stretch; aspect-ratio: 16 / 10; }
.sm2-ftag { margin-top: -26px; margin-left: 14px; position: relative; z-index: 2; }
.sm2-ft { font-size: clamp(1.375rem, 1.2rem + .6vw, 1.625rem); line-height: var(--lh-title); letter-spacing: var(--ls-display); }
.sm2-feat:hover .sm2-ft a, .sm2-li:hover .sm2-card-link { text-decoration: underline; text-underline-offset: 4px; }
/* La convocatoria: un cuadro por jugador, novedades en amarillo */
.sm2-call { display: flex; flex-direction: column; gap: 12px; min-width: 0; padding-top: 12px; border-top: 1px solid var(--gray-900); }
.sm2-ct { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
.sm2-cs { font-size: var(--fs-body); line-height: 1.5; color: var(--gray-700); }
.sm2-cs .sm2-strip { font-size: 1.25rem; line-height: 1.2; font-weight: var(--fw-medium); margin-right: 4px; }
.sm2-lines { display: grid; border-top: 1px solid var(--gray-200); }
.sm2-line { display: grid; grid-template-columns: 6.5rem 1.5rem minmax(0, 1fr); align-items: center; gap: 8px; min-height: 44px; border-bottom: 1px solid var(--gray-200); }
.sm2-ln { font-size: var(--fs-meta); color: var(--gray-700); }
.sm2-lc { font-size: var(--fs-title-sm); font-weight: var(--fw-medium); font-variant-numeric: var(--numeric); text-align: right; }
.sm2-sq { display: flex; flex-wrap: wrap; gap: 5px; }
.sm2-q { display: inline-block; width: 20px; height: 20px; background: var(--brand-600); }
.sm2-q--new { background: var(--sel-300); outline: 1px solid var(--sel-500); outline-offset: -1px; rotate: -8deg; }
.sm2-key { display: flex; gap: 16px; font-size: var(--fs-label); color: var(--gray-600); }
.sm2-key span { display: inline-flex; align-items: center; gap: 6px; }
.sm2-key .sm2-q { width: 12px; height: 12px; }
.sm2-next { display: flex; align-items: center; flex-wrap: wrap; gap: 6px 10px; font-size: var(--fs-meta); color: var(--gray-700); font-variant-numeric: var(--numeric); }
.sm2-nl { display: inline-flex; padding: 4px 10px; background: var(--brand-600); color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); rotate: -3deg; }
.sm2-list { display: grid; margin-top: var(--space-4); border-top: 1px solid var(--gray-200); }
.sm2-li { position: relative; display: grid; gap: 4px; align-content: start; padding: 14px 0; border-bottom: 1px solid var(--gray-200); }
.sm2-li .sm2-card-link { font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
/* Mercado: tabla */
.mf2-table { width: 100%; border-collapse: collapse; font-variant-numeric: var(--numeric); }
.mf2-table th { padding: 0 0 8px; text-align: left; font-size: var(--fs-label); font-weight: var(--fw-regular); color: var(--gray-600); border-bottom: 1px solid var(--gray-900); }
.mf2-table th:last-child { text-align: left; }
.mf2-table td { padding: 12px 0; vertical-align: top; border-bottom: 1px solid var(--gray-200); }
.mf2-c1 { width: 4.25rem; padding-right: 8px !important; font-size: var(--fs-label); line-height: 1.5; color: var(--gray-600); }
.mf2-c2 { padding-right: 10px !important; }
.mf2-t { display: block; font-size: var(--fs-meta); line-height: 1.35; font-weight: var(--fw-medium); color: var(--gray-900); }
.mf2-route { display: block; margin-top: 2px; font-size: var(--fs-label); line-height: 1.4; color: var(--gray-700); }
.mf2-c3 { width: 6rem; }
.mf2-c3 .mf2-st { font-size: var(--fs-label); padding-top: 2px; }
.mf2-key { display: flex; flex-wrap: wrap; gap: 6px 14px; margin-top: 14px; }
.mf2-key .mf2-st { font-size: var(--fs-label); color: var(--gray-600); }
.mf2-note { margin-top: 8px; }
@media (min-width: 600px) {
  .sm2-grid { grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); }
  .sm2-list { grid-template-columns: 1fr 1fr; column-gap: var(--space-3); }
}
@media (min-width: 1024px) {
  .sm2-list { margin-top: auto; }
  .sm2-grid { margin-bottom: var(--space-4); }
  .mf2-table { flex: 1; }
  .mf2-table td { vertical-align: middle; }
  .mf2-key { margin-top: auto; padding-top: 14px; }
}
'''


# ============================================================================ 3 · Doble página
def opt3():
    p, q = "sm3", "mf3"
    heads = "".join(f'<li class="{p}-li">{head_link(p, h)}<span class="{p}-meta">{h["meta"]}</span></li>' for h in HEADS)
    m7 = f'''<!-- M7 · Selección Colombia · opción 3: panel con foto grande y titular encima -->
      <section class="section {p}" aria-labelledby="m7" data-module="M7">
        {sel_head(p)}
        <div class="{p}-panel">
          <article class="{p}-feat">
            <div class="{p}-photo">{feat_img(pos="45% 35%")}</div>
            <span class="{p}-shade" aria-hidden="true"></span>
            <div class="{p}-fb">
              <p class="{p}-tag {p}-tag--sel">{FEAT["topic"]}</p>
              <h3 class="{p}-ft"><a class="{p}-card-link" href="articulo.html">{FEAT["title"]}</a></h3>
              <p class="{p}-fm">{FEAT["meta"]}</p>
            </div>
            <p class="{p}-next"><span class="{p}-st-c" aria-hidden="true">{esc("peru", 48)}</span>
              <span class="{p}-nx"><span class="{p}-nt">Vs. Perú</span><time datetime="{MATCH["dia"]}">{MATCH["fecha_c"]} · {MATCH["hora"]}</time></span></p>
          </article>
          <ul class="{p}-list" role="list">{heads}</ul>
        </div>
      </section>'''
    jrc = f'<img class="{q}-jrc" src="assets/img/escudo-junior.webp" alt="" width="16" height="18">'
    rows = "".join(
        f'<li class="{q}-row"><span class="{q}-top">{date(q, m)}{state(q, m)}</span><span class="{q}-t">{m["t"]}</span>'
        f'<span class="{q}-sub">{route(q, m)}{jrc if m["d"] == "Junior" else ""}</span></li>'
        for m in MOVS)
    l4 = f'''<!-- L4 · Mercado de fichajes · opción 3: pizarra azul a la misma altura -->
      <section class="section {q}" aria-labelledby="l4" data-module="L4">
        {mf_head(q, link=False)}
        <div class="{q}-board">
          <ol class="{q}-list" role="list">{rows}</ol>
          <div class="{q}-foot"><p class="{q}-note">{NOTE_MF}</p>
            <a class="{q}-more {q}-more--board" href="mercado.html">Ver todo<span class="visually-hidden"> el mercado de fichajes</span>{ico("caret-right")}</a></div>
        </div>
      </section>'''
    return split("sm3-split", m7, l4)


CSS3 = sel_css("sm3") + mf_css("mf3", on_dark=True) + EQUAL.replace("{s}", "sm3-split") + '''
/* ===== 3 · Doble página: dos paneles bajo una barra de color, a la misma altura ===== */
.sm3-panel, .mf3-board { position: relative; border-top: 6px solid var(--sel-300); }
.mf3-board { border-top-color: var(--brand-900); }
.sm3-panel { display: flex; flex-direction: column; }
.sm3-feat { position: relative; display: grid; min-height: 360px; overflow: hidden; }
.sm3-feat > * { grid-area: 1 / 1; }
.sm3-feat .sm3-photo { position: absolute; inset: 0; }
.sm3-feat:hover .sm3-photo img { scale: 1.03; }
.sm3-photo img { transition: scale var(--dur-slow) var(--ease-out); }
.sm3-shade { position: relative; z-index: 1; pointer-events: none;
  background: linear-gradient(to top, color-mix(in srgb, var(--brand-900) 92%, transparent) 0%, color-mix(in srgb, var(--brand-900) 70%, transparent) 40%, transparent 75%); }
.sm3-fb { position: relative; z-index: 2; align-self: end; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; padding: var(--space-3) var(--space-2) var(--space-3); color: var(--white); }
.sm3-ft { font-size: clamp(1.5rem, 1.1rem + 1.6vw, 2.375rem); line-height: 1.08; letter-spacing: -.025em; max-width: 22ch; }
.sm3-feat:hover .sm3-ft a { text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 2px; }
.sm3-fm { font-size: var(--fs-meta); line-height: 1.4; color: rgba(255,255,255,.88); }
.sm3 .sm3-feat:has(.sm3-card-link:focus-visible) { outline-offset: -4px; outline-color: var(--white); }
/* Próximo partido: papel pegado arriba a la derecha de la foto */
.sm3-next { position: relative; z-index: 2; align-self: start; justify-self: end; display: flex; align-items: center; gap: 10px; margin: 16px 16px 0 0;
  padding: 8px 14px 8px 8px; background: var(--white); color: var(--gray-900); rotate: 2deg; font-size: var(--fs-meta); line-height: 1.3; font-variant-numeric: var(--numeric); }
.sm3-st-c { --st: 44px; }
.sm3-nx { display: grid; }
.sm3-nt { font-size: var(--fs-title-sm); font-weight: var(--fw-medium); }
.sm3-list { display: grid; background: var(--white); }
.sm3-li { position: relative; display: grid; gap: 4px; align-content: start; padding: 14px var(--space-2); border-bottom: 1px solid var(--gray-200); }
.sm3-li .sm3-card-link { font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.sm3-li:hover .sm3-card-link { text-decoration: underline; text-underline-offset: 4px; }
/* Pizarra del mercado: azul liso, mismo indicador en blanco */
.mf3-board { display: flex; flex-direction: column; background: var(--brand-600); color: var(--white); }
.mf3-list { display: grid; padding: 0 var(--space-2); }
.mf3-row { display: grid; align-content: center; gap: 4px; padding: 14px 0; border-bottom: 1px solid rgba(255,255,255,.22); }
.mf3-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.mf3-date { font-size: var(--fs-label); color: rgba(255,255,255,.8); }
.mf3-st { font-size: var(--fs-label); color: var(--white); }
.mf3-t { font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.mf3-sub { display: flex; align-items: center; gap: 8px; font-size: var(--fs-meta); color: rgba(255,255,255,.88); }
.mf3-jr { color: var(--white); text-decoration: underline; text-decoration-color: rgba(255,255,255,.5); text-underline-offset: 3px; }
.mf3-jrc { width: 16px; height: 18px; object-fit: contain; }
.mf3-foot { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 6px var(--space-2) 6px; }
.mf3-note { color: rgba(255,255,255,.8); }
.mf3 .mf3-more--board { flex: none; color: var(--white); }
.mf3 .mf3-board a:focus-visible { outline-color: var(--white); }
@media (min-width: 600px) {
  .sm3-list { grid-template-columns: 1fr 1fr; }
  .sm3-li + .sm3-li { border-left: 1px solid var(--gray-200); }
  .sm3-fb { padding: var(--space-4) var(--space-4) var(--space-3); }
  .sm3-feat { min-height: 420px; }
}
@media (min-width: 1024px) {
  .sm3-panel, .mf3-board { flex: 1; }
  .sm3-feat { flex: 1; }
  .mf3-list { flex: 1; grid-auto-rows: 1fr; }
  .mf3-row:last-child { border-bottom: 0; }
  .mf3-foot { border-top: 1px solid rgba(255,255,255,.22); }
}
'''


# ============================================================================ 4 · Afiche y línea de tiempo
def opt4():
    p, q = "sm4", "mf4"
    title = FEAT["title"].replace("Perú", f'<span class="{p}-strip">Perú</span>')
    heads = "".join(
        f'<li class="{p}-li"><span class="{p}-n" aria-hidden="true">{i:02d}</span><span class="{p}-lb">{head_link(p, h)}'
        f'<span class="{p}-meta">{h["meta"]}</span></span></li>' for i, h in enumerate(HEADS, 2))
    m7 = f'''<!-- M7 · Selección Colombia · opción 4: titular tipo afiche y lista numerada -->
      <section class="section {p}" aria-labelledby="m7" data-module="M7">
        {sel_head(p)}
        <article class="{p}-poster">
          <div class="{p}-copy">
            <p class="{p}-tag">{FEAT["topic"]}</p>
            <h3 class="{p}-ft"><span class="{p}-n {p}-n--lead" aria-hidden="true">01</span><a class="{p}-card-link" href="articulo.html">{title}</a></h3>
            <p class="{p}-meta">{FEAT["meta"]}</p>
          </div>
          <div class="{p}-pic">
            <div class="{p}-photo">{feat_img(pos="42% 40%")}</div>
            <span class="{p}-tape {p}-tape--a" aria-hidden="true"></span>
            <p class="{p}-sticker"><span class="{p}-sk-t">Vs. Perú</span><time datetime="{MATCH["dia"]}">{MATCH["fecha_c"]}</time><span>{MATCH["hora"]}</span></p>
          </div>
        </article>
        <ol class="{p}-list" role="list">{heads}</ol>
        <p class="{p}-note">Hora del partido: dato de ejemplo.</p>
      </section>'''
    rows = "".join(
        f'<li class="{q}-item {q}-item--{ST[m["st"]]}"><span class="{q}-mark" aria-hidden="true"></span>'
        f'<span class="{q}-top">{date(q, m)}{state(q, m)}</span><span class="{q}-t">{m["t"]}</span>{route(q, m)}</li>'
        for m in MOVS)
    l4 = f'''<!-- L4 · Mercado de fichajes · opción 4: línea de movimientos -->
      <section class="section {q}" aria-labelledby="l4" data-module="L4">
        {mf_head(q)}
        <ol class="{q}-line" role="list">{rows}</ol>
        <p class="{q}-note">{NOTE_MF}</p>
      </section>'''
    return split("sm4-split", m7, l4)


CSS4 = sel_css("sm4") + mf_css("mf4") + EQUAL.replace("{s}", "sm4-split") + '''
/* ===== 4 · Afiche y línea de tiempo ===== */
.sm4-poster { position: relative; display: grid; gap: var(--space-4); }
.sm4-copy { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); min-width: 0; }
.sm4-ft { font-size: clamp(2rem, 1.4rem + 2.2vw, 3rem); line-height: 1.04; letter-spacing: -.035em; }
.sm4-ft .sm4-strip { padding-inline: .14em; }
.sm4-poster:hover .sm4-ft a { text-decoration: underline; text-underline-offset: 6px; text-decoration-thickness: 2px; }
.sm4-n { display: block; font-size: 2.75rem; line-height: .85; letter-spacing: -.045em; font-weight: var(--fw-medium); color: var(--brand-600); font-variant-numeric: var(--numeric); }
.sm4-n--lead { margin-bottom: 10px; font-size: 1.25rem; line-height: 1; letter-spacing: 0; color: var(--gray-600); }
.sm4-pic { position: relative; align-self: start; padding: 10px 6px 0 10px; }
.sm4-pic .sm4-photo { aspect-ratio: 4 / 3; rotate: 1.5deg; border: 6px solid var(--white); outline: 1px solid var(--gray-200); }
.sm4-tape--a { top: 0; left: 36%; rotate: -4deg; }
.sm4-sticker { position: absolute; z-index: 3; left: -10px; bottom: -26px; display: grid; place-content: center; justify-items: center; width: 108px; height: 108px;
  border-radius: 50%; background: var(--sel-300); color: var(--gray-900); rotate: -8deg; font-size: var(--fs-label); line-height: 1.25; text-align: center; font-variant-numeric: var(--numeric); }
.sm4-sk-t { font-size: var(--fs-title-sm); font-weight: var(--fw-medium); }
.sm4-list { display: grid; margin-top: var(--space-5); border-top: var(--border-rule) solid var(--gray-900); }
.sm4-li { position: relative; display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 14px; align-items: start; padding: 16px 0; border-bottom: 1px solid var(--gray-200); }
.sm4-lb { display: grid; gap: 4px; }
.sm4-li .sm4-card-link { font-size: var(--fs-title-md); line-height: var(--lh-snug); font-weight: var(--fw-medium); letter-spacing: var(--ls-title); }
.sm4-li:hover .sm4-card-link { text-decoration: underline; text-underline-offset: 4px; }
.sm4-note { margin-top: var(--space-2); }
/* Línea de movimientos */
.mf4-line { position: relative; display: grid; }
.mf4-line::before { content: ""; position: absolute; left: 7px; top: 10px; bottom: 10px; width: 2px; background: var(--gray-200); }
.mf4-item { position: relative; display: grid; gap: 2px; padding: 6px 0 12px 32px; }
.mf4-mark { position: absolute; left: 0; top: 7px; width: 16px; height: 16px; border-radius: 50%; border: 2px solid var(--brand-600); background: var(--white); box-sizing: border-box; }
.mf4-item--closed .mf4-mark { background: var(--brand-600); }
.mf4-item--talks .mf4-mark { background: linear-gradient(90deg, var(--brand-600) 50%, var(--white) 50%); }
.mf4-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.mf4-date { font-size: var(--fs-label); color: var(--gray-600); }
.mf4-st { font-size: var(--fs-label); }
.mf4-st .mf4-dot { display: none; }
.mf4-t { font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.mf4-route { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mf4-item:has(.mf4-jr) .mf4-mark { border-color: var(--junior-700); }
.mf4-item--closed:has(.mf4-jr) .mf4-mark { background: var(--junior-700); }
.mf4-item--talks:has(.mf4-jr) .mf4-mark { background: linear-gradient(90deg, var(--junior-700) 50%, var(--white) 50%); }
.mf4-note { margin-top: 4px; }
@media (min-width: 600px) {
  .sm4-poster { grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); align-items: center; }
  .sm4-pic .sm4-photo { aspect-ratio: 1 / 1; }
  .sm4-list { grid-template-columns: 1fr 1fr; column-gap: var(--space-3); }
}
@media (min-width: 1024px) {
  .mf4-line { flex: 1; grid-auto-rows: 1fr; }
  .mf4-item { align-content: start; }
  .sm4-note, .mf4-note { margin-top: auto; padding-top: var(--space-2); }
}
'''

OPTS = {
    1: ("Selección y mercado, opción 1: cartel del partido", opt1, CSS1),
    2: ("Selección y mercado, opción 2: la lista", opt2, CSS2),
    3: ("Selección y mercado, opción 3: doble página", opt3, CSS3),
    4: ("Selección y mercado, opción 4: afiche y línea de tiempo", opt4, CSS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


m7_at = SRC.index('data-module="M7"')
start = SRC.rindex('<div class="layout-split">', 0, m7_at)
l4_at = SRC.index('data-module="L4"')
end = SRC.index("</section>", l4_at) + len("</section>")
end = SRC.index("</div>", end) + len("</div>")  # cierra el rail
end = SRC.index("</div>", end) + len("</div>")  # cierra el layout-split
for n, (title, fn, css) in OPTS.items():
    body = fn()
    page = SRC[:start] + body + SRC[end:]
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{title} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en la opción {n}"
    assert body.count("<h2") == 2, f"h2 en la opción {n}"
    for bad in ("uppercase", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "fw-bold", "fw-black",
                "fw-semibold", "box-shadow", "live-600", "status-chip"):
        assert bad not in body + css, f"{bad} en la opción {n}"
    (OUT / f"seleccion-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
