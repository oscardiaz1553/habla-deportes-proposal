#!/usr/bin/env python3
"""Sección 1 de la Home, «Últimas noticias»: propuesta nueva en html/nueva/opciones/seccion-noticias.html

Del carril de tarjetas iguales a una portada editorial: una nota principal grande (foto 16:9, categoría sobre el titular,
titular grande y tiempo) a la izquierda y, a la derecha, las otras siete como lista compacta (miniatura, categoría, titular
y tiempo). Las ocho noticias de la Home, sin descripciones y sin cajas.

Se arma sobre la Home vigente (html/nueva/index.html): reemplaza solo la sección «Últimas noticias».
No toca la Home ni los CSS compartidos. No hace commit.
Uso: python3 propuesta/nueva/portada-opciones/gen_seccion_noticias.py"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUEVA = HERE.parents[1] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")

i0 = SRC.index('<section class="hm-paper hm-today"')
i1 = SRC.index("</section>", i0) + len("</section>")
SECCION = SRC[i0:i1]
HEAD = re.search(r'<div class="hm-head ">.*?</div>', SECCION, re.S).group(0)

ITEMS = []
for li in re.findall(r'<li class="hm-cromo hm-cromo--news">.*?</li>', SECCION, re.S):
    img = re.search(r'<img class="hm-cromo__img" ([^>]*)>', li)
    crest = re.search(r'<img class="hm-cromo__crest" ([^>]*)>', li)
    ITEMS.append(dict(
        img=img.group(1) if img else None, crest=crest.group(1) if crest else None,
        cat=re.search(r'hm-cromo__cat">([^<]*)<', li).group(1),
        href=re.search(r'<a class="hm-stretch" href="([^"]*)">', li).group(1),
        titulo=re.search(r'<a class="hm-stretch" href="[^"]*">([^<]*)</a>', li).group(1),
        cuando=re.search(r'hm-meta__it">([^<]*)<', li).group(1)))


def _img(clave, alt, foco="50% 50%"):
    return (f'src="assets/img/{clave}.webp" alt="{alt}" style="--focus:{foco}" width="1600" height="1067" loading="lazy" decoding="async"')


# Seis noticias, todas con foto real y ninguna repetida en el resto de la Home (foto única por página).
# Las tres primeras son las de la Home vigente; las otras tres usan fotos libres, con titulares de ejemplo.
ITEMS = [
    dict(ITEMS[0]),
    dict(ITEMS[1]),
    dict(img=_img("junior-trofeo-bandera", "Jugadores de Junior alzan el trofeo y una bandera entre serpentinas azules", "50% 40%"), crest=None, cat="Datos",
         href="datos.html#posiciones", titulo="Junior, 14.º con 22 puntos: las cuatro cifras que explican su momento", cuando="Hace 11 horas"),
    dict(img=_img("banderas-colombia-peru", "Banderas de Colombia y Perú fundidas en una sola imagen"), crest=None, cat="Selección",
         href="partido.html", titulo="Colombia vs. Perú: horario, canal y dónde verlo", cuando="Hace 14 horas"),
    dict(img=_img("seleccion-tecnico-zona", "El técnico de la Selección en la zona técnica, de traje oscuro y camisa de cuadros", "62% 40%"), crest=None, cat="Selección",
         href="articulo.html", titulo="Las dos ideas del técnico para el partido con Perú", cuando="Ayer"),
    dict(img=_img("seleccion-gol", "Jugadores de la Selección con camiseta amarilla celebran un gol con los brazos en alto", "40% 40%"), crest=None, cat="Selección",
         href="articulo.html", titulo="El gol que devolvió la confianza: lo que dejó el último partido", cuando="Hace 2 días"),
]


def meta(t):
    return f'<p class="nw-m">{t}</p>'


def principal(n):
    return (f'<article class="nw-lead"><div class="nw-lead__win"><img class="nw-lead__img" {n["img"]}></div>'
            f'<p class="nw-c">{n["cat"]}</p><h3 class="nw-lead__t"><a class="nw-a" href="{n["href"]}">{n["titulo"]}</a></h3>{meta(n["cuando"])}</article>')


def fila(n):
    th = (f'<span class="nw-th"><img class="nw-th__img" {n["img"]}></span>' if n["img"] else
          f'<span class="nw-th nw-th--crest"><img class="nw-th__crest" {n["crest"]}></span>')
    return (f'<li class="nw-row">{th}<div class="nw-row__b"><p class="nw-c">{n["cat"]}</p>'
            f'<h3 class="nw-row__t"><a class="nw-a" href="{n["href"]}">{n["titulo"]}</a></h3>{meta(n["cuando"])}</div></li>')


NUEVA_SECCION = (
    '<section class="hm-paper hm-today nw" aria-labelledby="hm-news"><div class="container hm-news" data-module="M2">'
    f'{HEAD}<div class="nw-g">{principal(ITEMS[0])}<ol class="nw-list" role="list">{"".join(fila(n) for n in ITEMS[1:])}</ol></div></div></section>')

CSS = """
.nw-g { display: grid; gap: var(--space-5); }
.nw-lead, .nw-row { position: relative; }
.nw-lead { display: grid; gap: var(--space-2); align-content: start; }
.nw-lead__win { aspect-ratio: 16 / 9; border-radius: var(--radius-media); overflow: hidden; background: var(--card-soft); }
.nw-lead__img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.nw-c { margin: 0; color: var(--pk-azul); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.4; }
.nw-m { margin: 0; color: var(--gray-600); font-size: var(--fs-meta); line-height: 1.4; }
.nw-lead__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.4rem + 2.2vw, 3.25rem); line-height: .98; letter-spacing: -.02em; color: var(--brand-700); text-wrap: balance; }
.nw-a { color: inherit; text-decoration: none; }
.nw-a::after { content: ""; position: absolute; inset: 0; z-index: 1; }
.nw-a:focus-visible { outline: 0; }
.nw-lead:has(.nw-a:focus-visible), .nw-row:has(.nw-a:focus-visible) { outline: var(--focus-width) solid var(--brand-600); outline-offset: 4px; border-radius: var(--radius-media); }
@media (hover: hover) and (pointer: fine) { .nw-lead:hover .nw-a, .nw-row:hover .nw-a { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; } }
.nw-list { display: grid; gap: var(--space-3); margin: 0; padding: 0; list-style: none; align-content: start; }
.nw-row { display: grid; grid-template-columns: 112px minmax(0, 1fr); gap: var(--space-2); align-items: start; }
.nw-th { display: block; aspect-ratio: 4 / 3; border-radius: 12px; overflow: hidden; background: var(--card-soft); }
.nw-th--crest { display: grid; place-items: center; }
.nw-th__img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.nw-th__crest { width: 46%; height: 62%; object-fit: contain; }
.nw-row__b { display: grid; gap: 4px; min-width: 0; }
.nw-row__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.25rem; line-height: 1.08; letter-spacing: -.01em; color: var(--gray-900); }
@media (min-width: 900px) {
  .nw-g { align-items: stretch; }
  .nw-lead { grid-template-rows: 1fr auto auto auto; }
  .nw-lead__win { aspect-ratio: auto; position: relative; min-height: 340px; }
  .nw-lead__img { position: absolute; inset: 0; }
  .nw-list { grid-auto-rows: 1fr; align-content: stretch; }
  .nw-th { position: relative; aspect-ratio: auto; height: 100%; min-height: 96px; }
  .nw-th__img { position: absolute; inset: 0; }
  .nw-list { gap: var(--space-2); }
  .nw-g { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: var(--space-6); }
  .nw-row { grid-template-columns: 136px minmax(0, 1fr); }
}
"""


# ---- Títulos de sección: cuatro tratamientos para probar (mismo contenido, solo cambia la cabecera) ----
FLECHA = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>'
ENLACE = f'<a class="link-action" href="noticias.html"><span class="btn__txt">Ver todas las noticias</span>{FLECHA}</a>'
BOTON = f'<a class="btn btn--secondary" href="noticias.html"><span class="btn__txt">Ver todas</span>{FLECHA}</a>'
TITULOS = {
    "t1": ('<div class="th th1"><p class="th__n" aria-hidden="true">01</p><h2 class="th__h" id="hm-news">Últimas noticias</h2>' + ENLACE + '</div>',
           """.th1 { display: grid; grid-template-columns: auto 1fr auto; align-items: end; gap: var(--space-1) var(--space-3); padding-bottom: var(--space-2); margin-bottom: var(--space-4); border-bottom: 2px solid var(--brand-700); }
.th1 .th__n { margin: 0; color: var(--pk-azul); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.25rem; line-height: 1; padding-bottom: 6px; }
.th1 .th__h { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.25rem, 1.5rem + 2.6vw, 3.75rem); line-height: .95; letter-spacing: -.02em; color: var(--brand-700); }
.th1 .link-action { padding-bottom: 8px; }"""),
    "t2": ('<div class="th th2"><h2 class="th__h" id="hm-news">Últimas <span class="hm-strip">noticias</span></h2>' + BOTON + '</div>',
           """.th2 { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: var(--space-2) var(--space-3); margin-bottom: var(--space-4); }
.th2 .th__h { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.5rem, 1.5rem + 3.6vw, 4.5rem); line-height: 1; letter-spacing: -.02em; color: var(--brand-700); }
.th2 .hm-strip { padding: 0 .14em; }"""),
    "t3": ('<div class="th th3"><div><p class="th__e">Lo más reciente de la redacción</p><h2 class="th__h" id="hm-news">Últimas noticias</h2></div>' + ENLACE + '</div>',
           """.th3 { display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: var(--space-2) var(--space-3); margin-bottom: var(--space-4); }
.th3 .th__e { margin: 0 0 var(--space-1); color: var(--pk-azul); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.4; }
.th3 .th__h { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(3rem, 1.2rem + 6.4vw, 7rem); line-height: .86; letter-spacing: -.03em; color: var(--brand-700); }
.th3 .link-action { padding-bottom: 10px; }"""),
    "t4": ('<div class="th th4"><h2 class="th__h" id="hm-news"><span class="th__tab">Últimas noticias</span></h2><span class="th__rule" aria-hidden="true"></span>' + ENLACE + '</div>',
           """.th4 { display: flex; align-items: center; gap: var(--space-3); margin-bottom: var(--space-4); }
.th4 .th__h { margin: 0; flex: none; }
.th4 .th__tab { position: relative; isolation: isolate; display: inline-block; padding: .12em .34em .18em; color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.4rem + 2.2vw, 3.25rem); line-height: 1; letter-spacing: -.02em; }
.th4 .th__tab::before { content: ""; position: absolute; inset: 0; z-index: -1; background: var(--brand-700); clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }
.th4 .th__rule { flex: 1; height: 2px; background: var(--brand-300); min-width: 16px; }
.th4 .link-action { flex: none; }
@media (max-width: 599px) { .th4 .th__rule { display: none; } .th4 { justify-content: space-between; } }"""),
}


def build(var=None):
    seccion = NUEVA_SECCION
    css = CSS
    if var:
        cab, extra = TITULOS[var]
        seccion = seccion.replace(HEAD, cab)
        css += extra
    page = SRC[:i0] + seccion + SRC[i1:]
    page = re.sub(r"<title>.*?</title>", "<title>Sección Últimas noticias (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    nombre = "seccion-noticias" + (f"-{var}" if var else "")
    (NUEVA / "opciones" / f"{nombre}.html").write_text(page, encoding="utf-8")
    print("ok", nombre)


if __name__ == "__main__":
    build()
    for v in TITULOS:
        build(v)
