#!/usr/bin/env python3
"""Pie de página, segunda ronda: tres propuestas con los aliados en marquesina (banda infinita) en html/nueva/opciones/footer-d|e|f.html.
La marquesina: dos copias de la lista (la segunda oculta a lectores y sin foco), desplazamiento lineal continuo, pausa al pasar el cursor o enfocar,
botón visible «Pausar» y sin movimiento con prefers-reduced-motion. d: marino tipográfico. e: claro, con la marca en cápsula marino como en la cabecera.
f: marino con los enlaces en una tarjeta azul. Se arman sobre la Home. No la tocan."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_footer as G

SRC, f0, f1 = G.SRC, G.f0, G.f1
FL = G.FL
LOGO_AZUL = G.LOGO.replace("logo-habla-blanco.webp", "logo-habla-azul.webp").replace('width="800" height="272"', 'width="1600" height="545"')
LIS = re.findall(r'<li class="ally.*?</li>', G.ALLIES, re.S)


def marquesina(dark=True, titulo=True):
    una = "".join(LIS)
    dos = re.sub(r'<a ', '<a tabindex="-1" ', "".join(LIS))
    cls = "mq mq--dark" if dark else "mq"
    return (f'<div class="{cls}" data-mq><div class="mq__head"><h2 class="mq__t" id="pie-aliados">Nuestros aliados</h2>'
            f'<button class="mq__btn" type="button" data-mq-btn aria-pressed="false"><span data-mq-txt>Pausar</span><span class="visually-hidden"> el desplazamiento de los aliados</span></button></div>'
            f'<div class="mq__view"><div class="mq__track"><ul class="mq__list" role="list" aria-labelledby="pie-aliados">{una}</ul>'
            f'<ul class="mq__list" role="presentation" aria-hidden="true">{dos}</ul></div></div>'
            f'<p class="mq__legal">{G.LEGAL}</p></div>')


D = f'''<footer class="site-footer ft ft2 ft2--d hm-blk" id="pie" style="--hm-bg: var(--brand-900)"><div class="container">
{marquesina(True)}
<div class="ft-split ft-split--d"><div class="ft-brand ft-brand--big">{G.LOGO}<p class="ft-about ft-about--big">{G.ABOUT}</p>{G.SOCIAL}</div>
<nav class="ft-nav ft-nav--d" id="pie-enlaces" aria-label="Pie de página">{G.cols(False)}</nav></div>{G.BASEROW}</div></footer>'''

E = f'''<footer class="site-footer ft ft2 ft2--e hm-blk" id="pie" style="--hm-bg: var(--card-soft)"><div class="container">
{marquesina(False)}
<div class="ft-split ft-split--e"><div class="ft-brand">{LOGO_AZUL}<p class="ft-about">{G.ABOUT}</p>{G.SOCIAL}</div>
<nav class="ft-nav" id="pie-enlaces" aria-label="Pie de página">{G.cols(False)}</nav></div>{G.BASEROW}</div></footer>'''

F = f'''<footer class="site-footer ft ft2 ft2--f hm-blk" id="pie" style="--hm-bg: var(--brand-900)"><div class="container">
<div class="ft-brand ft-brand--row">{G.LOGO}<p class="ft-about">{G.ABOUT}</p>{G.SOCIAL}</div>
<nav class="ft2-card ft-nav" id="pie-enlaces" aria-label="Pie de página">{G.cols(False)}</nav>
{marquesina(True)}{G.BASEROW}</div></footer>'''

CSS = G.CSS + """
.ft2 .ft-split > * { min-width: 0; }
.mq { display: grid; gap: var(--space-2); }
.mq__head { display: flex; align-items: center; justify-content: space-between; gap: var(--space-2); }
.mq__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.375rem; line-height: 1; }
.mq__btn { min-height: 44px; padding: 0 var(--space-2); border: 0; background: none; color: inherit; font: inherit; font-size: var(--fs-meta); text-decoration: underline; text-underline-offset: 3px; cursor: pointer; }
.mq__view { overflow: hidden; border-block: 1px solid rgb(255 255 255 / .3); }
.mq__track { display: flex; width: max-content; animation: mq-run 48s linear infinite; }
.mq__list { display: flex; flex: none; align-items: center; margin: 0; padding: 0; list-style: none; }
.mq .ally { --ally-h: 32px; flex: none; display: grid; place-items: center; min-height: 88px; padding: 0 var(--space-5); border: 0; }
.mq .ally--principal { grid-column: auto; }
.mq .ally__role { display: none; }
.mq .ally__logo { max-height: 32px; }
.mq:hover .mq__track, .mq:focus-within .mq__track, .mq.is-paused .mq__track { animation-play-state: paused; }
.mq__legal { margin: 0; font-size: var(--fs-meta); }
@keyframes mq-run { to { transform: translateX(-50%); } }
@media (prefers-reduced-motion: reduce) { .mq__track { animation: none; } .mq__view { overflow-x: auto; } .mq__btn { display: none; } }
.mq--dark .ally__logo, .mq--dark .ally--color .ally__logo { filter: brightness(0) invert(1); opacity: .85; }
.mq--dark .ally__wordmark { color: rgb(255 255 255 / .88); }
.mq--dark .mq__legal { color: var(--color-on-brand-muted); }
.ft2--d .ft-nav--d { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.ft2--d .ft-col a { font-size: 1.0625rem; }
.ft2--d .ft-col .ft-h { font-size: 1.625rem; }
.ft2--d .ft-split--d { margin-top: var(--space-8); }
@media (min-width: 768px) { .ft-split--d, .ft-split--e { display: grid; grid-template-columns: 5fr 7fr; gap: var(--space-8); align-items: start; } .ft2--d .ft-nav--d { grid-template-columns: repeat(2, minmax(0, 1fr)); } .ft2--e .ft-nav { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
/* e: claro */
.ft2--e { color: var(--pk-marino); }
.ft2--e a, .ft2--e .ft-about, .ft2--e .mq__legal, .ft2--e .ft-h { color: var(--pk-marino); }
.ft2--e .ft-base { border-top-color: rgb(9 35 60 / .3); }
.ft2--e .mq__view { border-block-color: rgb(9 35 60 / .3); }
.ft2--e .ally__wordmark { color: var(--pk-marino); }
.ft2--e .ally--color .ally__logo { filter: grayscale(1) contrast(1.1); opacity: .8; }
.ft2--e :focus-visible { outline-color: var(--brand-900); }
.ft2--e .site-footer__logo-img { height: 48px; }
.ft2--e .ft-h { font-size: 1.375rem; }
.ft2--e .site-footer__social .icon-btn { background: var(--brand-900); color: var(--white); }
/* f: tarjeta azul */
.ft2-card { padding: var(--space-4); border-radius: var(--radius-card); background: var(--brand-800); }
.ft2--f .ft-nav { grid-template-columns: repeat(2, minmax(0, 1fr)); }
@media (min-width: 768px) { .ft2--f .ft-nav { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
"""

JS = """<script>document.querySelectorAll('[data-mq]').forEach(function(m){var b=m.querySelector('[data-mq-btn]');if(!b)return;b.addEventListener('click',function(){var p=m.classList.toggle('is-paused');b.setAttribute('aria-pressed',p);m.querySelector('[data-mq-txt]').textContent=p?'Reanudar':'Pausar';});});</script>"""


def build(n, html):
    page = SRC[:f0] + html + SRC[f1:]
    page = re.sub(r"<title>.*?</title>", f"<title>Pie de página ({n})</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = page.replace("</body>", JS + "</body>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (G.NUEVA / "opciones" / f"footer-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n, len(LIS), "aliados")


if __name__ == "__main__":
    for n, h in (("d", D), ("e", E), ("f", F)):
        build(n, h)
