#!/usr/bin/env python3
"""Pie de página: tres propuestas en html/nueva/opciones/footer-a|b|c.html (se arman sobre la Home; no la tocan).
a: marino con canto irregular arriba, títulos de columna en tira blanca y los aliados en una tarjeta blanca.
b: los aliados primero, en una banda de papel con título en tira, y debajo el pie marino con la marca grande a la izquierda y los enlaces en dos columnas.
c: bloque azul con una invitación al programa y botones arriba, los enlaces en cuatro columnas y los aliados en tarjeta blanca."""
import re
from pathlib import Path

NUEVA = Path(__file__).resolve().parents[2] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")
f0 = SRC.index('<footer class="site-footer"')
f1 = SRC.index("</footer>", f0) + 9
F = SRC[f0:f1]
g = lambda rx: re.search(rx, F, re.S).group(1)
LOGO = g(r'(<a class="site-footer__logo".*?</a>)')
ABOUT = g(r'<p class="site-footer__about">(.*?)</p>')
SOCIAL = g(r'(<ul class="site-footer__social".*?</ul>)')
COLS = re.findall(r'<div class="site-footer__col"><h2 class="site-footer__heading">(.*?)</h2>(<ul.*?</ul>)</div>', F, re.S)
ALLIES = g(r'(<ul class="allies allies--pie".*?</ul>)')
LEGAL = g(r'<p class="allies__legal">(.*?)</p>')
BASE = g(r'<p class="site-footer__legal">(.*?)</p>')
FL = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>'
UP = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-up-right"></use></svg>'


def cols(strip=True):
    return "".join(f'<div class="ft-col"><h2 class="ft-h{" ft-h--tab" if strip else ""}"><span>{t}</span></h2>{ul}</div>' for t, ul in COLS)


def aliados_card():
    return (f'<div class="ft-allies ft-allies--card"><h2 class="ft-h ft-h--tab ft-h--dark" id="pie-aliados"><span>Nuestros aliados</span></h2>'
            f'{ALLIES.replace("allies allies--pie", "allies")}<p class="ft-legal">{LEGAL}</p></div>')


BASEROW = f'<div class="ft-base"><p>{BASE}</p></div>'

A = f'''<footer class="site-footer ft ft--a hm-blk" id="pie" style="--hm-bg: var(--brand-900)"><div class="container">
<div class="ft-brand">{LOGO}<p class="ft-about">{ABOUT}</p>{SOCIAL}</div>
<nav class="ft-nav" id="pie-enlaces" aria-label="Pie de página">{cols()}</nav>
{aliados_card()}{BASEROW}</div></footer>'''

B = f'''<section class="ft-band" aria-labelledby="pie-aliados"><div class="container"><div class="th"><h2 class="th__h" id="pie-aliados"><span class="th__tab">Nuestros aliados</span></h2><span class="th__rule" aria-hidden="true"></span></div>
{ALLIES.replace("allies allies--pie", "allies")}<p class="ft-legal ft-legal--paper">{LEGAL}</p></div></section>
<footer class="site-footer ft ft--b hm-blk" id="pie" style="--hm-bg: var(--brand-900)"><div class="container">
<div class="ft-split"><div class="ft-brand ft-brand--big">{LOGO}<p class="ft-about ft-about--big">{ABOUT}</p>
<div class="ft-acts"><a class="btn btn--primary btn--on-dark btn--end" href="en-vivo.html">Ver en vivo{FL}</a></div>{SOCIAL}</div>
<nav class="ft-nav ft-nav--2" id="pie-enlaces" aria-label="Pie de página">{cols(False)}</nav></div>{BASEROW}</div></footer>'''

C = f'''<footer class="site-footer ft ft--c hm-blk" id="pie" style="--hm-bg: var(--brand-800)"><div class="container">
<div class="ft-cta"><p class="ft-cta__t">De lunes a viernes, de <span class="hm-strip">10:00 a. m.</span> a 12:00 m.</p>
<div class="ft-acts"><a class="btn btn--primary btn--on-dark btn--end" href="en-vivo.html">Ver en vivo{FL}</a>
<a class="btn btn--secondary btn--on-dark btn--end" href="https://youtube.com/@habladeportesradio" target="_blank" rel="noopener">En YouTube{UP}<span class="visually-hidden"> (se abre en una pestaña nueva)</span></a></div></div>
<div class="ft-brand ft-brand--row">{LOGO}<p class="ft-about">{ABOUT}</p>{SOCIAL}</div>
<nav class="ft-nav" id="pie-enlaces" aria-label="Pie de página">{cols(False)}</nav>
{aliados_card()}{BASEROW}</div></footer>'''

CSS = """
.ft { padding-block: var(--space-8) var(--space-4); }
.ft::after { display: none; }
.ft .container > * + * { margin-top: var(--space-6); }
.ft-brand { display: grid; gap: var(--space-2); justify-items: start; }
.ft-about { margin: 0; max-width: 60ch; font-size: var(--fs-body); color: var(--color-on-brand-muted); }
.ft .site-footer__logo-img { height: 40px; }
.ft-h { margin: 0 0 var(--space-2); color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.375rem; line-height: 1; }
.ft-h--tab span { position: relative; isolation: isolate; display: inline-block; padding: .14em .4em .2em; color: var(--pk-marino); }
.ft-h--tab span::before { content: ""; position: absolute; inset: 0; z-index: -1; background: var(--white); clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }
.ft-h--dark span { color: var(--white); }
.ft-h--dark span::before { background: var(--brand-700); }
.ft-nav { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-5) var(--space-3); }
.ft-col ul { margin: 0; padding: 0; list-style: none; }
.ft-col a { display: flex; align-items: center; min-height: 44px; font-size: var(--fs-ui); }
.ft-allies--card { padding: var(--space-3); border-radius: var(--radius-card); background: var(--white); color: var(--gray-900); }
.ft-allies--card .allies { --ally-h: 28px; }
.ft-legal { margin: var(--space-2) 0 0; font-size: var(--fs-meta); color: var(--gray-600); }
.site-footer .ft-allies--card .ft-legal { color: var(--gray-600); }
.ft-base { padding-top: var(--space-2); border-top: 1px solid rgb(255 255 255 / .25); font-size: var(--fs-meta); }
.ft-base p { margin: 0; }
.ft-acts { display: flex; flex-wrap: wrap; gap: var(--space-2); }
.ft-band { padding-block: var(--space-8) var(--space-10); }
.ft-band .th { margin-bottom: var(--space-4); }
.ft-legal--paper { margin-top: var(--space-2); }
.ft-brand--big .site-footer__logo-img { height: 56px; }
.ft-about--big { font-family: var(--font-display); font-stretch: 75%; font-weight: var(--fw-medium); font-size: clamp(1.5rem, 1.1rem + 1.4vw, 2.25rem); line-height: 1.05; color: var(--white); max-width: 28ch; }
.ft-cta { display: grid; gap: var(--space-3); justify-items: start; padding-bottom: var(--space-5); border-bottom: 1px solid rgb(255 255 255 / .35); }
.ft-cta__t { margin: 0; font-family: var(--font-display); font-stretch: 75%; font-weight: var(--fw-medium); font-size: clamp(2rem, 1.3rem + 2.4vw, 3.5rem); line-height: 1; letter-spacing: -.02em; }
.ft--c .hm-strip { padding: .02em .18em; background: var(--white); color: var(--pk-marino); }
.ft--c { color: var(--white); }
.ft--c a, .ft--c .ft-about { color: rgb(255 255 255 / .9); }
.ft--c .btn { color: inherit; }
@media (min-width: 768px) {
  .ft-nav { grid-template-columns: repeat(4, minmax(0, 1fr)); }
  .ft-brand--row { grid-template-columns: auto minmax(0, 1fr) auto; align-items: center; gap: var(--space-4); }
  .ft-cta { grid-template-columns: minmax(0, 1fr) auto; align-items: end; gap: var(--space-6); }
  .ft-split { display: grid; grid-template-columns: 5fr 7fr; gap: var(--space-8); align-items: start; }
  .ft-nav--2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 767px) { .ft { padding-block: var(--space-6) var(--space-3); } .ft-band { padding-block: var(--space-6) var(--space-8); } }
"""


def build(n, html):
    if n == "b":
        page = SRC[:f0] + html + SRC[f1:]
    else:
        page = SRC[:f0] + html + SRC[f1:]
    page = re.sub(r"<title>.*?</title>", f"<title>Pie de página ({n})</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / f"footer-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)


if __name__ == "__main__":
    for n, h in (("a", A), ("b", B), ("c", C)):
        build(n, h)
