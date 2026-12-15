#!/usr/bin/env python3
"""Apertura de la Home: 4 refinamientos de la dirección 3 «Dos columnas»: html/nueva/opciones/apertura-3a..3d.html

Problemas de la 3 original: el titular y el botón caían bajo el pliegue, la foto quedaba encajada en el contenedor,
la lista de marcadores era una pila de 8 tarjetas iguales sin jerarquía y sin agrupar por día.
Ajustes comunes: el bloque cabe en una pantalla (titular y botón visibles a 1440×900), la lista agrupa por día, el
partido de Junior se marca, el scroll interno es discreto y en móvil la lista pasa a carril horizontal.

  3a «Placa a sangre»   foto a sangre (izquierda y arriba), titular en placa marino sobre la foto, columna marino a la derecha.
  3b «Ficha»            foto en el contenedor con el titular dentro; columna con «El partido de Junior» destacado y el resto.
  3c «Marcador»         foto a sangre a la izquierda y titular debajo; filas de marcador centrado con goles grandes.
  3d «Panel flotante»   foto a todo el ancho; la Fecha 19 flota a la derecha como panel marino redondeado.

Datos: los de la Home vigente. No toca la Home ni los CSS compartidos. No hace commit.
Uso: python3 propuesta/nueva/portada-opciones/gen_apertura3.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_apertura as G  # noqa: E402
from gen_apertura import NUEVA, PARTIDOS, SRC, boton, categoria, poster, titular  # noqa: E402


def filas(p):
    return "".join(
        f'<span class="q-t"><img src="assets/img/{Path(c).name}" alt="" width="28" height="28" loading="lazy">'
        f'<span class="q-n">{n}</span><span class="q-g">{g}</span></span>' for c, n, g in p["filas"])


def fila(p, extra=""):
    a, b = p["filas"][0], p["filas"][1]
    sr = f'{a[1]} {a[2]}, {b[1]} {b[2]}, {p["estado"].lower()}, {p["cuando"]}.'
    return (f'<li class="q-i{" is-junior" if p["junior"] else ""} {extra}"><a class="q-m" href="{p["href"]}">'
            f'<span class="visually-hidden">{sr}</span><span class="q-w" aria-hidden="true">{p["estado"]} · {p["cuando"]}</span>'
            f'<span class="q-ts" aria-hidden="true">{filas(p)}</span></a></li>')


def marcador(p):
    """Fila de marcador centrado: escudo y nombre a cada lado, goles grandes al centro."""
    (c1, n1, g1), (c2, n2, g2) = p["filas"][0], p["filas"][1]
    sr = f'{n1} {g1}, {n2} {g2}, {p["estado"].lower()}, {p["cuando"]}.'
    img = lambda c: f'<img src="assets/img/{Path(c).name}" alt="" width="40" height="40" loading="lazy">'
    return (f'<li class="q-i{" is-junior" if p["junior"] else ""}"><a class="q-m q-m--c" href="{p["href"]}">'
            f'<span class="visually-hidden">{sr}</span><span class="q-w" aria-hidden="true">{p["estado"]} · {p["cuando"]}</span>'
            f'<span class="q-c" aria-hidden="true"><span class="q-side">{img(c1)}<span class="q-n">{n1}</span></span>'
            f'<span class="q-sc">{g1}<span class="q-sep"></span>{g2}</span>'
            f'<span class="q-side">{img(c2)}<span class="q-n">{n2}</span></span></span></a></li>')


def lista(render, destacar=False):
    out, dia = [], None
    ps = list(PARTIDOS)
    if destacar:
        ps.sort(key=lambda p: not p["junior"])
    for p in ps:
        d = p["cuando"]
        if d != dia and not (destacar and p["junior"]):
            if destacar and dia is None and ps[0]["junior"]:
                out.append('<li class="q-day" aria-hidden="true">Más partidos</li>')
            out.append(f'<li class="q-day" aria-hidden="true">{d}</li>')
            dia = d
        out.append(render(p))
    return "".join(out)


def rail(render=fila, destacar=False, cls=""):
    head = ('<div class="q-rh"><h2 class="q-rt" id="q-rt">Fecha 19<small>Liga BetPlay</small></h2>'
            '<a class="q-ra" href="datos.html#hoy">Todos los partidos</a></div>')
    junior = ""
    if destacar:
        j = next(p for p in PARTIDOS if p["junior"])
        junior = f'<p class="q-lab">El partido de Junior</p><ul class="q-one" role="list">{render(j)}</ul>'
    resto = [p for p in PARTIDOS if not (destacar and p["junior"])]
    lis, dia = [], None
    for p in resto:
        if p["cuando"] != dia:
            lis.append(f'<li class="q-day" aria-hidden="true">{p["cuando"]}</li>')
            dia = p["cuando"]
        lis.append(render(p))
    return (f'<aside class="q-rail {cls}" aria-labelledby="q-rt">{head}{junior}'
            f'<ol class="q-rl" role="list" tabindex="0" aria-label="Partidos de la Fecha 19">{"".join(lis)}</ol></aside>')


def hero_cuerpo():
    return f'{categoria()}{titular("h1")}<div class="ap1__acts">{boton()}</div>'


def va():
    return f'''<section class="hm-blk qa" style="--hm-bg:var(--brand-900)" aria-labelledby="hero-title"><div class="qa__g">
<div class="qa__main">{poster(cls="qa__ph")}<div class="qa__plate">{hero_cuerpo()}</div></div>{rail(cls="qa__rail")}</div></section>'''


def vb():
    return f'''<section class="hm-blk qb" aria-labelledby="hero-title"><div class="container qb__g">
<div class="qb__main">{poster("js-1", "Juan Salvador Bárcena, con las manos juntas frente al rostro, ante el micrófono de Habla Deportes", 1715, 917, "qb__ph", "40% 30%")}
<div class="qb__plate">{hero_cuerpo()}</div></div>{rail(destacar=True, cls="qb__rail")}</div></section>'''


def vc():
    return f'''<section class="hm-blk qc" aria-labelledby="hero-title"><div class="qc__g">
<div class="qc__main">{poster(cls="qc__ph")}<div class="qc__txt">{hero_cuerpo()}</div></div>{rail(marcador, cls="qc__rail")}</div></section>'''


def vd():
    return f'''<section class="hm-blk qd" aria-labelledby="hero-title">{poster("js-1", "Juan Salvador Bárcena, con las manos juntas frente al rostro, ante el micrófono de Habla Deportes", 1715, 917, "qd__ph", "35% 30%")}
<div class="container qd__g"><div class="qd__plate">{hero_cuerpo()}</div>{rail(cls="qd__rail")}</div></section>'''


CSS = G.CSS + """
/* ---- lista común */
.q-rail { display: flex; flex-direction: column; gap: var(--space-2); min-height: 0; color: var(--white); }
.q-rl { flex: 1 1 auto; min-height: 0; }
.q-rh { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: var(--space-2); }
.q-rt { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.5rem; line-height: 1.1; color: var(--white); }
.q-rt small { display: inline-block; margin-left: var(--space-2); font-family: var(--font-body); font-size: var(--fs-meta); color: var(--brand-300); }
.q-ra { color: var(--white); font-size: var(--fs-meta); text-decoration: underline; text-underline-offset: .2em; padding-block: 12px; }
.q-lab { color: var(--brand-300); font-size: var(--fs-meta); }
.q-one { margin: 0; padding: 0; list-style: none; }
.q-rl { margin: 0; padding: 0 4px 0 0; list-style: none; display: flex; gap: var(--space-1); overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none; }
.q-rl::-webkit-scrollbar { display: none; }
.q-day { display: none; }
.q-i { flex: none; scroll-snap-align: start; }
.q-m { display: grid; gap: 8px; width: 212px; padding: 12px 16px; border-radius: var(--radius-media); background: var(--brand-800); color: var(--white); text-decoration: none; }
.q-m:hover { background: var(--brand-700); }
.q-m:focus-visible { outline: var(--focus-width) solid var(--white); outline-offset: 3px; }
.is-junior > .q-m { background: var(--brand-700); }
.q-w { color: var(--brand-300); font-size: var(--fs-meta); white-space: nowrap; }
.q-ts { display: grid; gap: 6px; }
.q-t { display: grid; grid-template-columns: 28px minmax(0, 1fr) auto; align-items: center; gap: 8px; }
.q-t img { width: 28px; height: 28px; object-fit: contain; border-radius: 50%; background: var(--white); padding: 3px; }
.q-n { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: var(--fs-meta); }
.q-g { font-size: 1.25rem; line-height: 1; font-variant-numeric: var(--numeric); }
.q-one .q-m { width: auto; }
.q-one .q-w { color: var(--white); }
.q-m--c { text-align: center; }
.q-c { display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); align-items: start; gap: 8px; }
.q-side { display: grid; justify-items: center; gap: 6px; min-width: 0; }
.q-side img { width: 40px; height: 40px; object-fit: contain; border-radius: 50%; background: var(--white); padding: 4px; }
.q-side .q-n { max-width: 100%; }
.q-sc { display: flex; align-items: center; gap: 8px; font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 2rem; line-height: 40px; font-variant-numeric: var(--numeric); }
.q-sep { width: 10px; height: 2px; background: var(--brand-300); }
.q-rail .q-m--c { width: 212px; }

@media (min-width: 900px) {
  .q-rl { display: grid; gap: var(--space-1); overflow-y: auto; overflow-x: hidden; scroll-snap-type: none; align-content: start; scrollbar-width: thin; scrollbar-color: var(--brand-300) transparent; }
  .q-m, .q-rail .q-m--c { width: auto; }
  .q-day { display: block; padding-top: var(--space-1); color: var(--brand-300); font-size: var(--fs-meta); }
  .q-day:first-child { padding-top: 0; }
  .q-i .q-w { display: none; }
  .q-one .q-w { display: block; }
  .q-m:not(.q-m--c) { padding-block: 10px; gap: 0; }
  .q-m--c .q-w { display: none; }
}

/* ---- 3a Placa a sangre */
.qa { padding: 0; }
.qa__g { display: grid; grid-template-columns: minmax(0, 1fr); background: var(--brand-900); }
.qa__main { position: relative; background: var(--pk-marino); }
.qa__ph { aspect-ratio: 16 / 10; }
.qa__ph img { height: 100%; }
.qa__plate { display: grid; gap: var(--space-3); justify-items: start; padding: var(--space-5) var(--page-margin) var(--space-6); background: var(--pk-marino); }
.qa__rail { padding: var(--space-4) var(--page-margin) var(--space-5); }
@media (min-width: 900px) {
  .qa__g { grid-template-columns: minmax(0, 1fr) 380px; height: clamp(620px, 100svh, 860px); }
  .qa__main { height: 100%; }
  .qa__ph { position: absolute; inset: 0; aspect-ratio: auto; }
  .qa__plate { position: absolute; left: 0; bottom: 0; width: min(78%, 900px); padding: var(--space-6) var(--space-6) var(--space-6) max(var(--page-margin-sm), calc((100vw - 380px - var(--container)) / 2 + var(--page-margin-sm))); }
  .qa__rail { padding: 104px var(--space-4) var(--space-5) var(--space-4); height: 100%; box-sizing: border-box; }
}

/* ---- 3b Ficha */
.qb { padding-top: 88px; }
.qb__g { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-4); }
.qb__main { position: relative; }
.qb__ph { aspect-ratio: 16 / 10; border-radius: var(--radius-media); }
.qb__plate { display: grid; gap: var(--space-3); justify-items: start; padding: var(--space-4) 0 0; }
@media (min-width: 900px) {
  .qb { padding-bottom: var(--space-6); }
  .qb__g { grid-template-columns: minmax(0, 1fr) 360px; gap: var(--space-4); height: clamp(560px, calc(100svh - 150px), 760px); }
  .qb__main { height: 100%; }
  .qb__ph { position: absolute; inset: 0; aspect-ratio: auto; border-radius: var(--radius-card); }
  .qb__plate { position: absolute; left: 0; bottom: 0; width: min(88%, 760px); padding: var(--space-4) var(--space-5) var(--space-4) var(--space-4); background: var(--pk-marino); border-radius: 0 var(--radius-card) 0 var(--radius-card); }
  .qb__rail { height: 100%; }
}
.qb__rail .q-one { margin-bottom: 0; }

/* ---- 3c Marcador */
.qc { padding: 0; }
.qc__g { display: grid; grid-template-columns: minmax(0, 1fr); }
.qc__main { background: var(--pk-marino); }
.qc__ph { aspect-ratio: 16 / 10; }
.qc__txt { display: grid; gap: var(--space-3); justify-items: start; padding: var(--space-5) var(--page-margin) var(--space-6); }
.qc__rail { padding: var(--space-4) var(--page-margin) var(--space-5); background: var(--brand-900); }
@media (min-width: 900px) {
  .qc__g { grid-template-columns: minmax(0, 1fr) 420px; height: clamp(640px, 100svh, 880px); }
  .qc__main { display: grid; grid-template-rows: minmax(0, 1fr) auto; height: 100%; }
  .qc__ph { aspect-ratio: auto; height: 100%; }
  .qc__txt { padding: var(--space-5) var(--space-6) var(--space-6) max(var(--page-margin-sm), calc((100vw - 420px - var(--container)) / 2 + var(--page-margin-sm))); }
  .qc .ap-h { font-size: clamp(2.75rem, 1rem + 4.2vw, 5.25rem); }
  .qc__rail { padding: 104px var(--space-4) var(--space-5); height: 100%; box-sizing: border-box; }
}

/* ---- 3d Panel flotante */
.qd { padding: 0; position: relative; background: var(--pk-marino); }
.qd__ph { aspect-ratio: 16 / 10; }
.qd__g { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-4); padding-block: var(--space-5) var(--space-6); }
.qd__plate { display: grid; gap: var(--space-3); justify-items: start; }
.qd__rail { padding: var(--space-3); background: var(--brand-900); border-radius: var(--radius-card); }
@media (min-width: 900px) {
  .qd { height: clamp(640px, 100svh, 880px); }
  .qd__ph { position: absolute; inset: 0; aspect-ratio: auto; }
  .qd__g { position: relative; height: 100%; grid-template-columns: minmax(0, 1fr) 360px; align-items: end; padding-block: 104px var(--space-6); gap: var(--space-5); }
  .qd__plate { align-self: end; background: var(--pk-marino); padding: var(--space-5); margin-left: calc(-1 * var(--page-margin-sm)); padding-left: var(--page-margin-sm); border-radius: 0 var(--radius-card) 0 0; max-width: 800px; }
  .qd__rail { height: min(100%, 560px); align-self: end; padding: var(--space-3) var(--space-3) var(--space-4); }
}
"""


def build(sufijo, cuerpo, titulo):
    i0 = SRC.index('<section class="hm-blk hm-hero"')
    i1 = SRC.index("<!-- Papel · Tira")
    page = SRC[:i0] + cuerpo + "\n\n" + SRC[i1:]
    page = page.replace("<body>", f'<body class="ap-page q{sufijo}-page">', 1)
    page = re.sub(r"<title>.*?</title>", f"<title>Apertura 3{sufijo}, {titulo} (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    out = NUEVA / "opciones" / f"apertura-3{sufijo}.html"
    out.write_text(page, encoding="utf-8")
    print("ok", out.name)


if __name__ == "__main__":
    for s, f, t in (("a", va, "Placa a sangre"), ("b", vb, "Ficha"), ("c", vc, "Marcador"), ("d", vd, "Panel flotante")):
        build(s, f(), t)
