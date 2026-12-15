#!/usr/bin/env python3
"""Sección 3 de la Home, «Liga BetPlay y Mercado de fichajes»: propuesta en html/nueva/opciones/seccion-liga.html

Dos bloques con el mismo título en tira que el resto de la portada. Liga BetPlay: la tabla (Datafactory) a la izquierda y la pauta
lateral a la derecha, sin la caja ni el título duplicado de antes. Mercado de fichajes: una sola fila de cinco tarjetas planas
(escudos, estado, nombre, ruta y fecha) sin la tarjeta «Ver todo» ni la nota de datos de ejemplo; el botón va en la cabecera.
Se arma sobre html/nueva/index.html. No toca la Home ni los CSS compartidos. No hace commit."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUEVA = HERE.parents[1] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")

i0 = SRC.index('<div class="hm-paper hm-data">')
i1 = SRC.index('<section class="hm-blk hm-pgm"', i0)
B = SRC[i0:i1]

tabla = re.search(r'(<div class="standings-scroll".*?</div>)<p class="standings-legend">(.*?)</p><p class="source-note">(.*?)</p>', B, re.S)
scroll, leyenda, fuente = tabla.group(1), tabla.group(2), tabla.group(3)
pauta = re.search(r'(<aside class="ad-slot ad-slot--lateral".*?</aside>)', B, re.S).group(1)
tarjetas = [li for li in re.findall(r'<li class="hm-cromo hm-cromo--player">.*?</li>', B, re.S)]

FLECHA = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>'


def cab(titulo, hid, href, texto):
    return (f'<div class="th"><h2 class="th__h" id="{hid}"><span class="th__tab">{titulo}</span></h2><span class="th__rule" aria-hidden="true"></span>'
            f'<a class="btn btn--secondary btn--end" href="{href}"><span class="btn__txt">{texto}</span>{FLECHA}</a></div>')


SEC = (
    '<div class="hm-paper hm-data ld"><div class="container">'
    f'<section class="ld-liga" aria-labelledby="l1" data-module="L1">{cab("Liga BetPlay", "l1", "datos.html#posiciones", "Ver la tabla")}'
    f'<div class="ld-grid"><div class="ld-table">{scroll}<p class="standings-legend"><span class="zone-mark" aria-hidden="true"></span>{leyenda}</p>'
    f'<p class="source-note">{fuente}</p></div><div class="ld-ad">{pauta}</div></div></section>'
    f'<section class="ld-mk" aria-labelledby="l4" data-module="L4">{cab("Mercado de fichajes", "l4", "mercado.html", "Ver todo el mercado")}'
    f'<ol class="hm-players ld-players" role="list">{"".join(tarjetas)}</ol></section>'
    '</div></div>')

CSS = """
.ld .container { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-8); }
.ld-grid { display: grid; gap: var(--space-4); align-items: start; }
.ld-table { min-width: 0; }
.ld .standings-scroll { max-height: 460px; }
.ld-ad { min-width: 0; }
@media (min-width: 900px) { .ld-grid { grid-template-columns: minmax(0, 8fr) minmax(0, 4fr); gap: var(--space-6); } }
.ld-players { display: grid; gap: var(--space-3); }
@media (min-width: 768px) { .ld-players { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (min-width: 1100px) { .ld-players { grid-template-columns: repeat(5, minmax(0, 1fr)); gap: var(--grid-gap-lg); } }
"""


def build():
    page = SRC[:i0] + SEC + SRC[i1:]
    page = re.sub(r"<title>.*?</title>", "<title>Sección Liga y Mercado (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / "seccion-liga.html").write_text(page, encoding="utf-8")
    print("ok seccion-liga", len(tarjetas), "tarjetas")


if __name__ == "__main__":
    build()
