#!/usr/bin/env python3
"""Sección 7 de la Home, «Temas»: tres propuestas en html/nueva/opciones/seccion-temas-a|b|c.html
a: tres portadas grandes apiladas, cada una con la foto a todo el ancho, el titular en tarjeta marino superpuesta y tres notas en fila.
b: Fútbol colombiano con portada grande y, debajo, Europa y Colombianos en el exterior como dos portadas altas con el titular sobre la foto.
c: tres portadas altas en columnas del mismo tamaño, cada una con su titular sobre la foto y dos notas debajo.
Se arma sobre html/nueva/index.html (lee los datos de los tres temas de la Home). No toca la Home. No hace commit."""
import re
from pathlib import Path

NUEVA = Path(__file__).resolve().parents[2] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")
j0 = SRC.index('<div class="hm-paper hm-temas">')
j1 = SRC.index("</div></div>", SRC.index('class="hm-note hm-credits"', j0)) + len("</div></div>")
FL = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>'


def seccion(sid):
    i = SRC.index(f'aria-labelledby="{sid}"', j0)
    a = SRC.rfind("<section", 0, i)
    return SRC[a:SRC.index("</section>", i)]


def tema(sid, nombre, href):
    S = seccion(sid)
    lead = re.search(r'<article class="hm-(?:fc|topic)__lead">(.*?)</article>', S, re.S).group(1)
    img = re.search(r'(<img [^>]*>)', lead).group(1)
    img = re.sub(r'class="[^"]*"', 'class="tm-img"', img, 1)
    t = re.search(r'<a class="hm-stretch" href="articulo.html">(.*?)</a></h3>', lead, re.S).group(1)
    t = re.sub(r'<span class="hm-strip">(.*?)</span>', r'\1', t)
    meta = re.search(r'(<p class="hm-cromo__meta">.*?</p>)\s*(?:</div>)?$', lead, re.S).group(1)
    tag = re.search(r'<p class="hm-tag">(.*?)</p>', lead).group(1)
    items = []
    for li in re.findall(r'<li class="hm-(?:cromo hm-cromo--topic|row)">(.*?)</li>', S, re.S):
        im = re.search(r'(<img [^>]*>)', li)
        th = re.sub(r'class="[^"]*"', 'class="tm-i__img"', im.group(1), 1) if im else '<span class="tm-i__vid" aria-hidden="true"><svg class="icon" aria-hidden="true" focusable="false"><use href="#i-play-fill"></use></svg></span>'
        h = re.search(r'<a class="hm-stretch" href="([^"]+)">(.*?)</a>', li, re.S)
        m = re.search(r'<p class="hm-cromo__meta[^"]*">(.*?)</p>', li, re.S).group(1)
        m = re.sub(r'</?span[^>]*>', '', m.replace('</span><span class="hm-meta__it">', ' · ')) if 'hm-meta__' in m else m
        items.append((th, h.group(1), h.group(2), m))
    return dict(sid=sid, nombre=nombre, href=href, img=img, t=t, meta=meta, tag=tag, items=items)


TEMAS = [tema("t-fc", "Fútbol colombiano", "noticias.html?tema=futbol-colombiano"),
         tema("t-eu", "Europa", "noticias.html?tema=europa"),
         tema("t-ex", "Colombianos en el exterior", "noticias.html?tema=colombianos-exterior")]


def head(T):
    return (f'<div class="th"><h2 class="th__h" id="{T["sid"]}"><span class="th__tab">{T["nombre"]}</span></h2><span class="th__rule" aria-hidden="true"></span>'
            f'<a class="btn btn--secondary btn--end" href="{T["href"]}"><span class="btn__txt">Ver todo</span><span class="visually-hidden"> de {T["nombre"]}</span>{FL}</a></div>')


def cover(T, cls=""):
    return (f'<article class="tm-cv {cls}"><div class="tm-cv__ph">{T["img"]}</div><div class="tm-cv__b"><p class="hm-tag">{T["tag"]}</p>'
            f'<h3 class="tm-cv__t"><a class="hm-stretch" href="articulo.html">{T["t"]}</a></h3>{T["meta"]}</div></article>')


def item(x):
    th, href, t, m = x
    return f'<li class="tm-i"><div class="tm-i__ph">{th}</div><div class="tm-i__b"><h4 class="tm-i__t"><a class="hm-stretch" href="{href}">{t}</a></h4><p class="tm-i__m">{m}</p></div></li>'


def lista(T, n=3, cls=""):
    return f'<ul class="tm-list {cls}" role="list">{"".join(item(x) for x in T["items"][:n])}</ul>'


def va():
    return "".join(f'<section class="tm tm--a" aria-labelledby="{T["sid"]}" data-module="T">{head(T)}{cover(T, "tm-cv--wide")}{lista(T, 3, "tm-list--3")}</section>' for T in TEMAS)


def vd():
    cls = ["tm-cv--wide", "tm-cv--wide tm-cv--rev tm-cv--azul", "tm-cv--over"]
    return "".join(f'<section class="tm tm--d" aria-labelledby="{T["sid"]}" data-module="T">{head(T)}{cover(T, c)}{lista(T, 3, "tm-list--3 tm-list--big")}</section>' for T, c in zip(TEMAS, cls))


def vb():
    fc, eu, ex = TEMAS
    return (f'<section class="tm tm--b" aria-labelledby="{fc["sid"]}">{head(fc)}{cover(fc, "tm-cv--wide")}{lista(fc, 3, "tm-list--3")}</section>'
            f'<div class="tm-pair">' + "".join(f'<section class="tm tm--b" aria-labelledby="{T["sid"]}">{head(T)}{cover(T, "tm-cv--tall")}{lista(T, 3, "tm-list--1")}</section>' for T in (eu, ex)) + '</div>')


def vc():
    return '<div class="tm-tri">' + "".join(f'<section class="tm tm--c" aria-labelledby="{T["sid"]}">{head(T)}{cover(T, "tm-cv--tall")}{lista(T, 2, "tm-list--1")}</section>' for T in TEMAS) + '</div>'


CSS = """
.tm-list--big .tm-i { grid-template-columns: 1fr; gap: var(--space-1); }
.tm-list--big .tm-i__ph { aspect-ratio: 3 / 2; }
.tm-list--big .tm-i__t { font-size: 1.375rem; }
.tm-list--big .tm-i__vid { width: 56px; height: 56px; }
.tm-cv.tm-cv--azul { background: var(--brand-600); }
.tm-cv.tm-cv--azul .hm-tag { color: var(--brand-900); }
.tm-cv.tm-cv--azul .hm-cromo__meta { color: var(--white); }
@media (max-width: 599px) { .tm .th__tab { font-size: 1.375rem; } .tm .th__h { min-width: 0; } }
.tm-cv--over { display: block; }
.tm-cv--over .tm-cv__ph { aspect-ratio: 16 / 10; }
@media (min-width: 900px) {
  .tm-cv--rev .tm-cv__ph { order: 2; }
  .tm-cv--rev { grid-template-columns: 5fr 7fr; }
  .tm-cv--over { background: none; }
  .tm-cv--over .tm-cv__ph { aspect-ratio: 21 / 9; border-radius: var(--radius-card); overflow: hidden; }
  .tm-cv--over .tm-cv__b { position: absolute; left: var(--space-3); bottom: var(--space-3); max-width: 540px; border-radius: var(--radius-card); background: var(--brand-900); }
}
@media (max-width: 899px) { .tm-cv--over .tm-cv__b { background: var(--brand-900); margin: calc(-1 * var(--space-4)) var(--space-2) 0; position: relative; border-radius: var(--radius-card); } .tm-cv--over { background: none; overflow: visible; } .tm-cv--over .tm-cv__ph { border-radius: var(--radius-card); overflow: hidden; } }
.tm { display: grid; gap: var(--space-3); align-content: start; min-width: 0; }
.tm + .tm, .tm + .tm-pair { margin-top: var(--space-8); }
.tm .th { margin-bottom: 0; }
.tm-cv { position: relative; display: grid; border-radius: var(--radius-card); overflow: hidden; background: var(--brand-900); color: var(--white); }
.tm-cv__ph { aspect-ratio: 16 / 10; }
.tm-img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.tm-cv__b { display: grid; gap: var(--space-1); justify-items: start; padding: var(--space-3); }
.tm-cv .hm-tag { background: var(--white); color: var(--brand-900); }
.tm-cv .hm-cromo__meta { margin: 0; padding: 0; color: var(--brand-100); }
.tm-cv__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.75rem, 1.3rem + 1.8vw, 3rem); line-height: 1; letter-spacing: -.02em; }
.tm-cv :focus-visible { outline-color: var(--white); }
.tm-list { display: grid; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.tm-i { position: relative; display: grid; grid-template-columns: 96px minmax(0, 1fr); gap: var(--space-2); align-items: start; }
.tm-i__ph { aspect-ratio: 4 / 3; border-radius: var(--radius-media); overflow: hidden; background: var(--card-soft-inner); display: grid; place-items: center; }
.tm-i__img { width: 100%; height: 100%; object-fit: cover; display: block; }
.tm-i__vid { display: grid; place-items: center; width: 40px; height: 40px; border-radius: 50%; background: var(--brand-700); color: var(--white); }
.tm-i__b { display: grid; gap: 4px; }
.tm-i__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.25rem; line-height: 1.05; }
.tm-i__m { margin: 0; font-size: var(--fs-meta); color: var(--gray-600); }
.tm-pair, .tm-tri { display: grid; gap: var(--space-8) var(--grid-gap-lg); }
.tm-tri { gap: var(--space-8); align-items: start; }
.tm--c .th { min-height: 56px; }
.tm-tri > .tm { margin-top: 0; }
@media (min-width: 900px) {
  .tm-cv--wide { grid-template-columns: 7fr 5fr; }
  .tm-cv--wide .tm-cv__ph { aspect-ratio: auto; min-height: 380px; position: relative; }
  .tm-cv--wide .tm-img { position: absolute; inset: 0; }
  .tm-cv--wide .tm-cv__b { align-content: center; padding: var(--space-5); }
  .tm-list--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--grid-gap-lg); }
  .tm-pair { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .tm-pair + .tm, .tm + .tm-pair { margin-top: var(--space-8); }
}
@media (min-width: 900px) { .tm-tri { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--grid-gap-lg); } .tm--c .th__rule { display: none; } .tm--c .th { justify-content: space-between; } .tm--c .th__tab { font-size: 1.5rem; } .tm--c .tm-cv__t { font-size: 1.75rem; } }
@media (min-width: 1100px) { .tm--c .th__tab { font-size: 1.75rem; } }
.tm-cv--tall .tm-cv__ph { aspect-ratio: 4 / 3; }
@media (max-width: 899px) { .tm-i__b { padding-block: 2px; } }
"""


def build(nombre, cuerpo):
    wrap = f'<div class="hm-paper hm-temas"><div class="container">{cuerpo}</div></div>'
    page = SRC[:j0] + wrap + SRC[j1:]
    page = re.sub(r"<title>.*?</title>", f"<title>Temas ({nombre})</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / f"seccion-temas-{nombre}.html").write_text(page, encoding="utf-8")
    print("ok", nombre)


if __name__ == "__main__":
    for n, f in (("a", va), ("b", vb), ("c", vc), ("d", vd)):
        build(n, f())
