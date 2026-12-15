#!/usr/bin/env python3
"""Sección 6 de la Home, «Selección Colombia»: propuesta en html/nueva/opciones/seccion-seleccion.html

Bloque amarillo con el título en tira marino, sin anillos. Nota principal con foto grande y, a la derecha, el próximo partido en una
tarjeta blanca (escudo del rival, fecha) y las dos notas de apoyo como filas con filete. Se arma sobre html/nueva/index.html."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUEVA = HERE.parents[1] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")
i0 = SRC.rfind("<section", 0, SRC.index('data-module="M7"'))
i1 = SRC.index("</section>", i0) + 10
B = SRC[i0:i1]
g = lambda rx: re.search(rx, B, re.S).group(1)
FL = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>'
feat = g(r'(<article class="hm-sel__feat">.*?</article>)')
escudo = g(r'(<span class="hm-sticker hm-sticker--lg".*?</span>)')
fecha = g(r'(<time class="hm-vs__d".*?</time>)')
lista = g(r'(<ul class="hm-sel__list".*?</ul>)')

SEC = f'''<section class="hm-blk hm-sel se" data-module="M7" aria-labelledby="m7"><div class="container">
<div class="th"><h2 class="th__h" id="m7"><span class="th__tab">Selección Colombia</span></h2><span class="th__rule" aria-hidden="true"></span>
<a class="btn btn--secondary btn--end" href="seleccion.html"><span class="btn__txt">Ir a la Selección</span>{FL}</a></div>
<div class="se-g">{feat}
<div class="se-side"><p class="se-vs"><span class="se-vs__k">Próximo partido</span>{escudo}<span class="se-vs__t">Vs. Perú</span>{fecha}</p>{lista}</div></div></div></section>'''

CSS = """
.se .th__rule { background: rgba(9, 35, 60, .45); }
.se-g { display: grid; gap: var(--space-4); }
.se-g > .hm-sel__feat, .se-g > .se-side { grid-column: auto; }
.se-side { display: grid; gap: var(--space-3); align-content: start; }
.se-vs { position: relative; display: grid; grid-template-columns: auto 1fr; align-items: center; column-gap: var(--space-3); row-gap: 4px; margin: 0; padding: var(--space-3); border-radius: var(--radius-card); background: var(--white); }
.se-vs__k { grid-column: 1 / -1; font-size: var(--fs-meta); color: var(--gray-600); }
.se-vs .hm-sticker { grid-row: 2 / 4; width: 72px; height: 72px; background: var(--sel-300); }
.se-vs__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.25rem, 1.6rem + 2vw, 3.25rem); line-height: .95; letter-spacing: -.02em; align-self: end; }
.se-vs .hm-vs__d { align-self: start; font-size: var(--fs-body); font-weight: var(--fw-medium); }
.se .hm-sel__list { gap: 0; }
.se .hm-sl { padding: var(--space-2) 0; border-top: 1px solid rgba(9, 35, 60, .35); }
.se .hm-sl:last-child { border-bottom: 1px solid rgba(9, 35, 60, .35); }
@media (min-width: 900px) { .se-g { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: var(--space-6); } }
"""


def build():
    page = SRC[:i0] + SEC + SRC[i1:]
    page = re.sub(r"<title>.*?</title>", "<title>Sección Selección Colombia (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / "seccion-seleccion.html").write_text(page, encoding="utf-8")
    print("ok seccion-seleccion")


if __name__ == "__main__":
    build()
