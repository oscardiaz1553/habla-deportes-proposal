#!/usr/bin/env python3
"""Hero «Escaleta sin cajas», variante con el titular debajo del video: html/nueva/opciones/bento-3.html.

Parte de bento-2 (gen_bento2_opciones.py, del que toma datos, piezas, CSS y comprobaciones sin ejecutar su salida).
Cambios: el bloque grande del titular sale de arriba; el reproductor y la columna de datos suben justo bajo la
barra flotante. El antetítulo y el titular (tira azul tras «nadie», entrada por palabras) van debajo del
reproductor, en sus 8 columnas, a un tamaño medido para dos líneas. La columna derecha se alinea arriba con el
reproductor y los acentos (rejilla de puntos y círculos) ocupan el aire que queda al pie de esa columna, a la
altura del titular, sin tocar texto. Mismas reglas: sin cajas salvo el reproductor, 16:9 verdadero, etc.
No toca la Home, nueva-src, los CSS compartidos ni main.js. Uso: python3 .../gen_bento3_opciones.py [--tabla]"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIB = HERE / "gen_bento2_opciones.py"
B = {"__file__": str(SIB), "__name__": "gen_bento2_defs"}
exec(compile(SIB.read_text(encoding="utf-8"), str(SIB), "exec"), B)  # solo definiciones (su salida va bajo __main__)

hero2, CSS2, MOTION, check, PAIRS, cr = B["hero"], B["CSS"], B["MOTION"], B["check"], B["PAIRS"], B["cr"]
SRC, H0, H1, OUT, fix_paths, torn_right = B["SRC"], B["H0"], B["H1"], B["OUT"], B["fix_paths"], B["torn_right"]


def hero():
    """El mismo marcado de bento-2 con el orden nuevo: reproductor, antetítulo, titular, acentos, datos y escaleta."""
    h = hero2().replace("«Escaleta sin cajas» (propuesta): titular y video sobre el papel",
                        "«Escaleta sin cajas», titular bajo el video (propuesta): video y datos arriba, titular debajo del video")
    parts = {}
    for key, pat in (("eyebrow", r'    <p class="b2-eyebrow">.*?</p>\n'), ("title", r'    <h2 class="b2-h".*?</h2>\n'),
                     ("marks", r'    <div class="b2-marks".*?</svg></div>\n'), ("screen", r'    <div class="b2-screen">.*?</div></div>\n')):
        m = re.search(pat, h, flags=re.S)
        assert m, f"no encontré {key} en el marcado de bento-2"
        parts[key] = m.group(0)
        h = h.replace(m.group(0), "", 1)
    anchor = '    <div class="b2-side">'
    assert anchor in h
    return h.replace(anchor, parts["screen"] + parts["eyebrow"] + parts["title"] + parts["marks"] + anchor, 1)


CSS3 = '''
/* ===== Variante: titular debajo del video =====
   Escritorio (12 columnas): fila 1, el reproductor en 8 columnas y la columna de datos en 4, alineadas arriba,
   a 96 px del borde (14 + 60 de la barra y 22 de aire). Bajo el reproductor, el antetítulo pegado al titular a
   72 px (cabe en dos líneas en 8 columnas). Los acentos se apoyan al pie de la columna derecha, a la altura del
   titular. Tableta: reproductor, antetítulo, titular a 56 px, datos en dos columnas. Móvil: video, antetítulo,
   titular, botón a ancho completo, filas y escaleta. */
.b2 { padding-top: 88px; }
.b2-grid > .b2-screen { order: 1; }
.b2-grid > .b2-eyebrow { order: 2; padding-top: var(--space-3); }
.b2-grid > .b2-h { order: 3; padding-top: var(--space-1); }
.b2-grid > .b2-marks { order: 4; display: none; }
.b2-grid > .b2-side { order: 5; padding-top: var(--space-4); }
.b2-grid > .b2-strip { order: 6; }
.b2 .b2-h { font-size: 2.5rem; }
@media (min-width: 768px) {
  .b2-grid > .b2-screen { order: 1; margin-top: 0; }
  .b2-grid > .b2-eyebrow { order: 2; padding-top: var(--space-4); }
  .b2-grid > .b2-h { order: 3; }
  .b2-grid > .b2-side { order: 4; padding-top: var(--space-5); }
  .b2 .b2-h { font-size: 3.5rem; }
}
@media (min-width: 1024px) {
  .b2 { padding-top: 96px; }
  .b2-grid > .b2-screen { grid-column: 1 / 9; grid-row: 1; margin-top: 0; align-self: start; }
  .b2-grid > .b2-eyebrow { grid-column: 1 / 9; grid-row: 2; padding-top: var(--space-4); }
  .b2-grid > .b2-h { grid-column: 1 / 9; grid-row: 3; padding-top: var(--space-1); font-size: clamp(3rem, 1rem + 3.9vw, 4.5rem); }
  .b2-grid > .b2-side { grid-column: 9 / 13; grid-row: 1 / 4; align-self: start; margin-top: 0; padding-top: 0; }
  .b2-grid > .b2-marks { grid-column: 9 / 13; grid-row: 2 / 4; display: none; align-self: end; justify-content: flex-end; padding-bottom: var(--space-1); }
  .b2-grid > .b2-strip { grid-row: 4; padding-top: var(--space-8); }
}
/* Con 1280 o más la columna de datos termina con el reproductor: los acentos ocupan el aire junto al titular */
@media (min-width: 1280px) { .b2-grid > .b2-marks { display: flex; } }
'''


if __name__ == "__main__":
    TABLE = []
    for where, what, a, b, need in PAIRS:
        c = cr(a, b)
        assert c >= need, f"contraste {where} {what}: {c:.2f}"
        TABLE.append((where, what, a, b, c, need))
    h = hero()
    css = (CSS2 + CSS3 + MOTION).replace("TORN_R", torn_right())
    page = SRC[:H0] + h + SRC[H1:]
    check(page, h, css)
    i_scr, i_title, i_side = h.index('class="b2-screen"'), h.index('class="b2-h"'), h.index('class="b2-side"')
    assert i_scr < i_title < i_side, "orden: video, titular, datos"
    assert re.search(r"\.b2-grid > \.b2-h \{ grid-column: 1 / 9; grid-row: 3;", css), "el titular va bajo el video, en sus 8 columnas"
    page = page.replace("<body>", '<body class="b2-page">', 1)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", "<title>Hero «Escaleta sin cajas», titular bajo el video (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / "bento-3.html").write_text(page, encoding="utf-8")
    print("ok bento-3.html")
    if "--tabla" in sys.argv:
        for r in TABLE:
            print(f"{r[0]:15} {r[1]:44} {r[2]:>10} sobre {r[3]:<10} {r[4]:5.2f}:1 (mín. {r[5]})")
