#!/usr/bin/env python3
"""Sección 3 · «Mercado de fichajes»: cuatro tratamientos más atractivos para probar (opciones/seccion-mercado-m1..m4.html).
Mismos datos (Datafactory/ejemplo) que la propuesta de la Liga; solo cambia el bloque del mercado. No toca la Home. No hace commit."""
import re
from pathlib import Path
import gen_seccion_liga as L

NUEVA, SRC, FLECHA = L.NUEVA, L.SRC, L.FLECHA


def parse(li):
    imgs = re.findall(r'<img class="hm-pair__img" ([^>]*)>', li)
    estado = re.search(r'hm-sq--(\w+)" aria-hidden="true"></span>([^<]*)<', li)
    return dict(de=imgs[0], a=imgs[1], kc=estado.group(1), st=estado.group(2),
                nombre=re.search(r'<a class="hm-stretch" href="mercado.html">([^<]*)</a>', li).group(1),
                origen=re.findall(r'<span>([^<]*)</span>', li)[0], destino=re.findall(r'<span>([^<]*)</span>', li)[1],
                tiempo=re.search(r'(<time.*?</time>)', li).group(1), llega="Llega a Junior" if "Llega a Junior" in li else "Entre otros clubes")


P = [parse(t) for t in L.tarjetas]


def cab(dark=False):
    cls = "th th--on-dark" if dark else "th"
    btn = "btn--secondary btn--on-dark" if dark else "btn--secondary"
    return (f'<div class="{cls}"><h2 class="th__h" id="l4"><span class="th__tab">Mercado de fichajes</span></h2><span class="th__rule" aria-hidden="true"></span>'
            f'<a class="btn {btn} btn--end" href="mercado.html"><span class="btn__txt">Ver todo el mercado</span>{FLECHA}</a></div>')


def tarjeta(p, cls="mk-c"):
    return (f'<li class="{cls}"><div class="mk-pair" aria-hidden="true"><img class="mk-crest" {p["de"]}><svg class="icon mk-arr" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg><img class="mk-crest" {p["a"]}></div>'
            f'<p class="mk-st mk-st--{p["kc"]}"><span class="mk-st__t">{p["st"]}</span></p><h3 class="mk-n"><a class="mk-a" href="mercado.html">{p["nombre"]}</a></h3>'
            f'<p class="mk-r"><span class="visually-hidden">{p["llega"]}. </span>{p["origen"]} <span aria-hidden="true">→</span><span class="visually-hidden"> a </span> {p["destino"]}</p><p class="mk-t">{p["tiempo"]}</p></li>')


BASE = """
.mk-l { display: grid; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.mk-c { position: relative; display: grid; gap: 8px; align-content: start; min-width: 0; }
.mk-a { color: inherit; text-decoration: none; }
.mk-a::after { content: ""; position: absolute; inset: 0; z-index: 1; border-radius: inherit; }
.mk-a:focus-visible { outline: 0; }
.mk-c:has(.mk-a:focus-visible) { outline: var(--focus-width) solid var(--brand-600); outline-offset: 3px; }
.mk-pair { display: flex; align-items: center; justify-content: center; gap: var(--space-2); aspect-ratio: 16 / 10; border-radius: var(--radius-media); background: var(--card-soft); }
.mk-crest { width: 34%; height: 58%; object-fit: contain; }
.mk-arr { color: var(--brand-600); flex: none; }
.mk-n { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.625rem; line-height: 1; letter-spacing: -.01em; }
.mk-r, .mk-t { margin: 0; font-size: var(--fs-meta); line-height: 1.4; }
.mk-t { color: var(--gray-600); }
.mk-st { margin: 0; justify-self: start; font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
@media (max-width: 767px) {
  .mk-l { grid-auto-flow: column; grid-auto-columns: minmax(240px, 78%); overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; margin-inline: calc(-1 * var(--page-margin)); padding-inline: var(--page-margin); scroll-padding-inline: var(--page-margin); }
  .mk-l::-webkit-scrollbar { display: none; }
  .mk-l > li { scroll-snap-align: start; }
}
@media (min-width: 768px) { .mk-l { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-3); } }
@media (min-width: 1100px) { .mk-l { grid-template-columns: repeat(5, minmax(0, 1fr)); gap: var(--grid-gap-lg); } }
"""

V = {}
# M1: fichas oscuras (marino plano), escudos grandes, estado en tira celeste
V["m1"] = (cab(), "mk-l mk1", BASE + """
.mk1 .mk-c { padding: var(--space-2); border-radius: var(--radius-card); background: var(--brand-700); color: var(--white); gap: 10px; }
.mk1 .mk-pair { background: var(--brand-800); aspect-ratio: 4 / 3; }
.mk1 .mk-arr { color: var(--brand-300); }
.mk1 .mk-st { padding: 2px 10px; border-radius: var(--radius-ctrl); background: var(--pk-celeste); color: var(--pk-marino); }
.mk1 .mk-n { font-size: 1.875rem; padding-top: 4px; }
.mk1 .mk-r { color: var(--brand-100); }
.mk1 .mk-t { color: var(--brand-300); }
""", None)
# M2: un fichaje destacado grande a la izquierda y cuatro pequeños en rejilla
V["m2"] = (cab(), "mk-l mk2", BASE + """
.mk2 .mk-c:first-child .mk-pair { aspect-ratio: auto; min-height: 280px; background: var(--brand-700); }
.mk2 .mk-c:first-child .mk-arr { color: var(--brand-300); }
.mk2 .mk-c:first-child .mk-crest { width: 30%; height: 60%; }
.mk2 .mk-c:first-child .mk-n { font-size: clamp(2.25rem, 1.6rem + 2vw, 3.5rem); line-height: .95; }
.mk2 .mk-c:first-child .mk-r { font-size: 1rem; }
@media (min-width: 1100px) {
  .mk2 { grid-template-columns: repeat(4, minmax(0, 1fr)); grid-template-rows: auto auto; }
  .mk2 .mk-c:first-child { grid-column: 1 / 3; grid-row: 1 / 3; }
  .mk2 .mk-c:first-child .mk-pair { min-height: 340px; }
}
""", None)
# M3: sello de estado como tira de borde irregular sobre los escudos solapados
V["m3"] = (cab(), "mk-l mk3", BASE + """
.mk3 .mk-pair { position: relative; gap: 0; aspect-ratio: 4 / 3; }
.mk3 .mk-arr { display: none; }
.mk3 .mk-crest { width: 46%; height: 70%; }
.mk3 .mk-crest + .mk-arr + .mk-crest { margin-left: -14%; }
.mk3 .mk-st { position: absolute; top: 0; left: 0; z-index: 2; justify-self: auto; }
.mk3 .mk-st__t { position: relative; isolation: isolate; display: inline-block; padding: .3em .8em .4em; color: var(--white); font-family: var(--font-display); font-stretch: 75%; font-size: 1.25rem; line-height: 1; }
.mk3 .mk-st__t::before { content: ""; position: absolute; inset: 0; z-index: -1; background: var(--brand-700); clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }
.mk3 .mk-c { grid-template-areas: "p" "n" "r" "t"; }
.mk3 .mk-c > .mk-st { grid-area: p; align-self: start; z-index: 2; margin: 8px; }
.mk3 .mk-c > .mk-pair { grid-area: p; }
.mk3 .mk-st--closed .mk-st__t::before { background: var(--pk-marino); }
.mk3 .mk-st--talks .mk-st__t { color: var(--pk-marino); }
.mk3 .mk-st--talks .mk-st__t::before { background: var(--pk-celeste); }
.mk3 .mk-st--rumor .mk-st__t { color: var(--pk-marino); }
.mk3 .mk-st--rumor .mk-st__t::before { background: var(--white); }
""", None)
# M4: pizarra, todo el mercado sobre un bloque marino con canto irregular
V["m4"] = (cab(True), "mk-l mk4", BASE + """
.mk4 .mk-c { padding: var(--space-2); border-radius: var(--radius-card); background: var(--brand-800); }
.mk4 .mk-pair { background: var(--brand-900); }
.mk4 .mk-arr { color: var(--brand-300); }
.mk4 .mk-n { font-size: 1.75rem; }
.mk4 .mk-st { color: var(--pk-celeste); }
.mk4 .mk-r { color: var(--brand-100); }
.mk4 .mk-t { color: var(--brand-300); }
""", "dark")


def build(v):
    cabecera, cls, css, oscuro = V[v]
    lista = f'<ol class="{cls}" role="list">{"".join(tarjeta(p) for p in P)}</ol>'
    mercado = f'<section class="ld-mk" aria-labelledby="l4" data-module="L4">{cabecera}{lista}</section>'
    liga = L.SEC[:L.SEC.index('<section class="ld-mk"')]
    if oscuro:
        # la liga queda en papel y el mercado en un bloque marino a todo el ancho
        seccion = liga + '</div></div><section class="hm-blk mk-dark" style="--hm-bg:var(--brand-900)"><div class="container">' + mercado + '</div></section>'
    else:
        seccion = liga + mercado + '</div></div>'
    page = SRC[:L.i0] + seccion + SRC[L.i1:]
    page = re.sub(r"<title>.*?</title>", f"<title>Mercado de fichajes ({v}) (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{L.CSS}{css}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / f"seccion-mercado-{v}.html").write_text(page, encoding="utf-8")
    print("ok", v)


if __name__ == "__main__":
    for v in V:
        build(v)
