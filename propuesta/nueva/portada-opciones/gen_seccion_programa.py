#!/usr/bin/env python3
"""Sección 4 de la Home, «El show de las mañanas»: propuesta en html/nueva/opciones/seccion-programa.html

Bloque azul del paquete con el título en tira blanca. Foto grande del programa con el recuadro del conductor a la izquierda; a la
derecha, el horario, los días y dos acciones claras («Ver en vivo» y «En YouTube», sin las descripciones). Debajo, los programas
anteriores como fichas planas con el botón de reproducir. Se arma sobre html/nueva/index.html. No toca la Home. No hace commit."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUEVA = HERE.parents[1] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")
i0 = SRC.rfind("<section", 0, SRC.index("hm-pgm"))
i1 = SRC.index("</section>", i0) + len("</section>")
B = SRC[i0:i1]
g = lambda rx: re.search(rx, B, re.S).group(1)

FLECHA = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>'
foto = g(r'<img class="hm-pgm__img" ([^>]*)>')
lower = g(r'(<figcaption class="hm-lower.*?</figcaption>)')
lead = g(r'(<h3 class="hm-pgm__lead">.*?</h3>)')
semana = g(r'(<ul class="hm-week".*?</ul>)')
eps = re.findall(r'<li class="hm-cromo hm-cromo--ep">.*?</li>', B, re.S)


def ep(li):
    t = re.search(r'href="video.html">([^<]*)</a>', li).group(1)
    d = re.search(r'(<time.*?</time>)', li).group(1)
    dur = re.search(r'Duración: </span>([^<]*)<', li).group(1)
    return (f'<li class="pg-ep"><span class="pg-ep__play" aria-hidden="true"><svg class="icon" aria-hidden="true" focusable="false"><use href="#i-play-fill"></use></svg></span>'
            f'<div class="pg-ep__b"><p class="pg-ep__m">{d}<span aria-hidden="true"> · </span><span class="visually-hidden">Duración: </span>{dur}</p>'
            f'<h4 class="pg-ep__t"><a class="pg-ep__a" href="video.html">{t}</a></h4></div></li>')


SEC = f'''<section class="hm-blk hm-pgm pg" data-module="M4" aria-labelledby="m4"><div class="container">
<div class="th th--on-dark"><h2 class="th__h" id="m4"><span class="th__tab">El show de las mañanas</span></h2><span class="th__rule" aria-hidden="true"></span>
<a class="btn btn--secondary btn--on-dark btn--end" href="videos.html#programas"><span class="btn__txt">Todos los programas</span>{FLECHA}</a></div>
<div class="pg-top">
 <figure class="pg-photo"><img class="pg-photo__img" {foto}>{lower}</figure>
 <div class="pg-info">{lead}{semana}
  <div class="pg-acts"><a class="btn btn--primary btn--on-dark btn--end" href="en-vivo.html">Ver en vivo{FLECHA}</a>
  <a class="btn btn--secondary btn--on-dark btn--end" href="https://www.youtube.com/" target="_blank" rel="noopener">En YouTube<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-up-right"></use></svg><span class="visually-hidden"> (se abre en una pestaña nueva)</span></a></div>
 </div></div>
<h3 class="pg-sub">Programas anteriores</h3>
<ol class="pg-eps" role="list">{"".join(ep(x) for x in eps)}</ol>
</div></section>'''

CSS = """
.pg-top { display: grid; gap: var(--space-4); }
.pg-photo { position: relative; margin: 0; border-radius: var(--radius-media); overflow: hidden; aspect-ratio: 16 / 10; background: var(--brand-800); }
.pg-photo__img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.pg-photo .hm-lower { position: absolute; left: var(--space-2); bottom: var(--space-2); }
.pg-info { display: grid; gap: var(--space-3); align-content: center; justify-items: start; }
.pg-info .hm-pgm__lead { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.3rem + 2.4vw, 3.5rem); line-height: 1; letter-spacing: -.02em; text-wrap: balance; }
.pg-acts { display: flex; flex-wrap: wrap; gap: var(--space-2); }
.pg-sub { margin: var(--space-6) 0 var(--space-3); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; }
ol.pg-eps { display: grid; gap: var(--space-2); margin: 0; padding: 0; list-style: none; }
.pg-ep { position: relative; display: flex; align-items: center; gap: var(--space-2); padding: var(--space-2); border-radius: var(--radius-card); background: var(--brand-700); min-width: 0; }
.pg-ep__play { display: grid; place-items: center; flex: none; width: 48px; height: 48px; border-radius: 50%; background: var(--white); color: var(--brand-700); }
.pg-ep__b { display: grid; gap: 4px; min-width: 0; }
.pg-ep__m { margin: 0; color: var(--brand-100); font-size: var(--fs-meta); line-height: 1.4; }
.pg-ep__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.375rem; line-height: 1.08; }
.pg-ep__a { color: inherit; text-decoration: none; }
.pg-ep__a::after { content: ""; position: absolute; inset: 0; border-radius: inherit; }
.pg-ep__a:focus-visible { outline: 0; }
.pg-ep:has(.pg-ep__a:focus-visible) { outline: var(--focus-width) solid var(--white); outline-offset: 3px; }
@media (hover: hover) and (pointer: fine) { .pg-ep:hover { background: var(--brand-600); } }
@media (min-width: 900px) {
  .pg-top { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: var(--space-6); align-items: center; }
  ol.pg-eps { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-3); }
}
"""


def build():
    page = SRC[:i0] + SEC + SRC[i1:]
    page = re.sub(r"<title>.*?</title>", "<title>Sección El show de las mañanas (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / "seccion-programa.html").write_text(page, encoding="utf-8")
    print("ok seccion-programa", len(eps), "programas")


if __name__ == "__main__":
    build()
