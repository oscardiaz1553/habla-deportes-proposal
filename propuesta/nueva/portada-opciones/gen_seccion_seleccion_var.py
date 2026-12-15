#!/usr/bin/env python3
"""Sección 6 «Selección Colombia»: tres propuestas nuevas (a, b, c) en html/nueva/opciones/seccion-seleccion-a|b|c.html.
a: cartelera del partido al centro y tres notas en tarjetas blancas. b: foto a sangre con tarjeta marino superpuesta y barra del partido.
c: bloque marino dentro del amarillo con foto, nota y partido, y las notas de apoyo en dos columnas. Sobre html/nueva/index.html."""
import re
from pathlib import Path

NUEVA = Path(__file__).resolve().parents[2] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")
i0 = SRC.rfind("<section", 0, SRC.index('data-module="M7"'))
i1 = SRC.index("</section>", i0) + 10
B = SRC[i0:i1]
g = lambda rx: re.search(rx, B, re.S).group(1)
FL = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>'
PL = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-play-fill"></use></svg>'
foto = g(r'<div class="hm-sel__photo">(<img.*?>)</div>')
tit = g(r'<h3 class="hm-sel__t"><a class="hm-stretch" href="articulo.html">(.*?)</a>')
peru = re.sub(r'class="hm-sticker__img"', 'class="se-crest__img"', g(r'<span class="hm-sticker hm-sticker--lg" aria-hidden="true">(<img.*?>)</span>'))
col = peru.replace("escudo-peru.webp", "escudo-colombia.webp").replace("1278", "1000").replace("1613", "1000")
HEAD = lambda: ('<div class="th"><h2 class="th__h" id="m7"><span class="th__tab">Selección Colombia</span></h2><span class="th__rule" aria-hidden="true"></span>'
                f'<a class="btn btn--secondary btn--end" href="seleccion.html"><span class="btn__txt">Ir a la Selección</span>{FL}</a></div>')
FECHA = '<time datetime="2026-11-13T19:30-05:00">Vie 13 nov · 7:30 p. m.</time>'
META = '<p class="se-m"><time datetime="2026-11-06T11:00-05:00">Hace 9 horas</time> · 5 min de lectura</p>'
N1 = '<a class="se-n__a hm-stretch" href="articulo.html">Perú, en cinco claves: cómo juega y dónde duele</a><span class="se-n__m">Rival · Hace 10 horas</span>'
N2 = f'<a class="se-n__a hm-stretch" href="video.html"><span class="se-n__v" aria-hidden="true">{PL}</span><span class="visually-hidden">Video: </span>Debate: ¿es Perú el rival ideal para esta fecha FIFA?</a><span class="se-n__m">Debate · 19 min</span>'
FEAT = f'<p class="hm-tag hm-tag--sel">Convocatoria</p><h3 class="se-t"><a class="hm-stretch" href="articulo.html">{tit}</a></h3>{META}'


def sec(cls, cuerpo):
    return f'<section class="hm-blk hm-sel se {cls}" data-module="M7" aria-labelledby="m7"><div class="container">{HEAD()}{cuerpo}</div></section>'


A = sec("se--a", f'''<div class="se-bill"><span class="se-crest">{col}</span><div class="se-bill__c"><p class="se-bill__k">Próximo partido</p><p class="se-bill__t">Colombia<span> vs. </span>Perú</p><p class="se-bill__d">{FECHA}</p></div><span class="se-crest">{peru}</span></div>
<div class="se-cards"><article class="se-card se-card--f"><div class="se-card__ph">{foto}</div><div class="se-card__b">{FEAT}</div></article>
<article class="se-card"><div class="se-card__b"><p class="hm-tag hm-tag--sel">Rival</p>{N1.replace('se-n__a', 'se-t se-t--s')}</div></article>
<article class="se-card"><div class="se-card__b"><p class="hm-tag hm-tag--sel">Debate</p>{N2.replace('se-n__a', 'se-t se-t--s')}</div></article></div>''')

Bv = sec("se--b", f'''<div class="se-hero"><div class="se-hero__ph">{foto}</div><article class="se-hero__card">{FEAT}</article></div>
<div class="se-bar"><p class="se-bar__p"><span class="se-crest se-crest--s">{peru}</span><span class="se-bar__t">Próximo partido: vs. Perú</span>{FECHA}</p>
<ul class="se-bar__l" role="list"><li class="se-n">{N1}</li><li class="se-n">{N2}</li></ul></div>''')

C = sec("se--c", f'''<div class="se-box"><div class="se-box__ph">{foto}</div><div class="se-box__b"><article class="se-box__a">{FEAT}</article>
<p class="se-box__p"><span class="se-crest se-crest--s">{peru}</span><span><b class="se-box__k">Próximo partido</b><br>Vs. Perú · {FECHA}</span></p></div></div>
<ul class="se-two" role="list"><li class="se-n">{N1}</li><li class="se-n">{N2}</li></ul>''')

CSS = """
.se .th__rule { background: rgba(9, 35, 60, .45); }
.se-crest { display: grid; place-items: center; flex: none; width: 112px; height: 112px; border-radius: 50%; background: var(--white); }
.se-crest--s { width: 56px; height: 56px; background: var(--sel-300); }
.se-crest__img { width: 62%; height: 62%; object-fit: contain; }
.se-m, .se-n__m { margin: 0; font-size: var(--fs-meta); }
.se-t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.75rem, 1.3rem + 1.8vw, 3rem); line-height: 1; letter-spacing: -.02em; }
.se-t--s { font-size: 1.5rem; line-height: 1.05; letter-spacing: 0; }
.se-n { position: relative; display: grid; gap: 6px; padding: var(--space-2) 0; border-top: 1px solid rgba(9,35,60,.35); }
.se-n__a { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1.05; }
.se-n__v { display: inline-grid; place-items: center; width: 28px; height: 28px; margin-right: 8px; border-radius: 50%; background: var(--brand-900); color: var(--white); vertical-align: 2px; }
.se-n__v .icon { width: 14px; height: 14px; }
.se-bill, .se-cards, .se-hero, .se-bar, .se-box, .se-two { margin: 0; padding: 0; list-style: none; }
/* a */
.se-bill { display: flex; align-items: center; justify-content: center; gap: var(--space-3); text-align: center; margin-bottom: var(--space-5); flex-wrap: wrap; }
.se-bill__k { margin: 0; font-size: var(--fs-meta); }
.se-bill__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.5rem, 1.2rem + 5vw, 5.5rem); line-height: .95; letter-spacing: -.03em; }
.se-bill__t span { font-size: .5em; }
.se-bill__d { margin: 8px 0 0; font-weight: var(--fw-medium); }
.se-cards { display: grid; gap: var(--space-3); }
.se-card { position: relative; display: grid; align-content: start; gap: var(--space-2); padding: var(--space-3); border-radius: var(--radius-card); background: var(--white); }
.se-card--f { padding: 0; overflow: hidden; }
.se-card--f .se-card__b { padding: 0 var(--space-3) var(--space-3); }
.se-card__ph { aspect-ratio: 16 / 9; overflow: hidden; }
.se-card__ph img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 30%); display: block; }
.se-card__b { display: grid; gap: var(--space-1); justify-items: start; }
/* b */
.se-hero { position: relative; }
.se-hero__ph { aspect-ratio: 16 / 9; border-radius: var(--radius-card); overflow: hidden; }
.se-hero__ph img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 30%); display: block; }
.se-hero__card { position: relative; display: grid; gap: var(--space-1); justify-items: start; margin: calc(-1 * var(--space-5)) var(--space-2) 0; padding: var(--space-3); border-radius: var(--radius-card); background: var(--brand-900); color: var(--white); }
.se-hero__card .hm-tag--sel { background: var(--sel-300); color: var(--brand-900); }
.se-hero__card :focus-visible { outline-color: var(--white); }
.se-bar { display: grid; gap: var(--space-3); margin-top: var(--space-4); }
.se-bar__p { display: flex; align-items: center; gap: var(--space-2); flex-wrap: wrap; margin: 0; font-weight: var(--fw-medium); }
.se-bar__t { font-family: var(--font-display); font-stretch: 75%; font-size: 1.75rem; }
.se-bar__l { display: grid; gap: 0; }
/* c */
.se-box { display: grid; border-radius: var(--radius-card); overflow: hidden; background: var(--brand-900); color: var(--white); }
.se-box__ph { aspect-ratio: 16 / 9; }
.se-box__ph img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 30%); display: block; }
.se-box__b { display: grid; gap: var(--space-3); align-content: space-between; padding: var(--space-3); }
.se-box__a { position: relative; display: grid; gap: var(--space-1); justify-items: start; }
.se-box .hm-tag--sel { background: var(--sel-300); color: var(--brand-900); }
.se-box :focus-visible { outline-color: var(--white); }
.se-box__p { display: flex; align-items: center; gap: var(--space-2); margin: 0; padding-top: var(--space-2); border-top: 1px solid rgba(255,255,255,.35); }
.se-box__k { font-weight: var(--fw-medium); }
.se-two { display: grid; gap: 0 var(--space-6); margin-top: var(--space-3); }
@media (min-width: 900px) {
  .se-cards { grid-template-columns: 7fr 5fr 5fr; }
  .se-card--f { grid-row: auto; }
  .se-hero__card { position: absolute; left: var(--space-3); bottom: var(--space-3); max-width: 520px; margin: 0; }
  .se-hero__ph { aspect-ratio: 21 / 9; }
  .se-bar { grid-template-columns: 1fr 1fr; gap: var(--space-6); align-items: start; }
  .se-bar__l { grid-template-columns: 1fr; }
  .se-box { grid-template-columns: 7fr 5fr; }
  .se-box__ph { aspect-ratio: auto; min-height: 360px; position: relative; }
  .se-box__ph img { position: absolute; inset: 0; }
  .se-two { grid-template-columns: 1fr 1fr; }
}
"""


def pagina(nombre, seccion):
    page = SRC[:i0] + seccion + SRC[i1:]
    page = re.sub(r"<title>.*?</title>", f"<title>Selección Colombia ({nombre})</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / f"seccion-seleccion-{nombre}.html").write_text(page, encoding="utf-8")
    print("ok", nombre)


if __name__ == "__main__":
    for n, s in (("a", A), ("b", Bv), ("c", C)):
        pagina(n, s)
