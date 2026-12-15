#!/usr/bin/env python3
"""Sección 2 de la Home, «Junior FC»: propuesta en html/nueva/opciones/seccion-junior.html

Mismo contenido que el bloque vigente (último partido y próximo partido), ordenado en dos niveles: arriba, la foto grande de la
noticia a la izquierda y a la derecha marcador, titular, tres cifras en línea y acciones; abajo, el próximo partido en una banda
más oscura de una sola línea. Título de sección en tira (patrón aprobado en «Últimas noticias»).
Se arma sobre html/nueva/index.html (reemplaza solo el bloque Junior). No toca la Home ni los CSS compartidos. No hace commit."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUEVA = HERE.parents[1] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")

i0 = SRC.rfind("<section", 0, SRC.index("hm-jr"))
i1 = SRC.index("</section>", i0) + len("</section>")
B = SRC[i0:i1]


def g(rx, flags=re.S):
    return re.search(rx, B, flags).group(1)


FLECHA = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>'
CARET = '<svg class="icon icon--sm" aria-hidden="true" focusable="false"><use href="#i-caret-right"></use></svg>'
score = g(r'(<p class="hm-score">.*?</p>)')
titulo = g(r'<h3 class="hm-match__t" id="pj-t">(.*?)</h3>')
meta = g(r'<p class="hm-match__m">(.*?)</p>')
facts = g(r'(<ul class="hm-facts".*?</ul>)')
lector = g(r'<a class="btn btn--primary btn--on-dark btn--end btn--wide" href="partido.html">Ver la crónica<span class="visually-hidden">(.*?)</span>')
foto = g(r'<img class="hm-jr__img" ([^>]*)>')
escudos = re.findall(r'<img class="hm-sticker__img" ([^>]*)>', B)
sr_next = g(r'<p class="hm-nextm__vs"><span class="visually-hidden">(.*?)</span>')
next_t = g(r'<p class="hm-nextm__t">(.*?)</p>')
next_m = g(r'<p class="hm-nextm__m">(.*?)</p>')
rival_next = escudos[-1]

SEC = f'''<section class="hm-blk hm-jr jf" data-module="M3 M5" aria-labelledby="m5"><div class="container">
<div class="th th--on-dark"><h2 class="th__h" id="m5"><span class="th__tab">Junior FC</span></h2><span class="th__rule" aria-hidden="true"></span>
<a class="btn btn--primary btn--on-dark btn--end" href="junior.html"><span class="btn__txt">Ir a Junior FC</span>{FLECHA}</a></div>
<div class="jf-top">
 <a class="jf-photo" href="partido.html" tabindex="-1" aria-hidden="true"><img class="jf-photo__img" {foto}>
  <span class="jf-crests"><span class="hm-sticker hm-sticker--a"><img class="hm-sticker__img" {escudos[0]}></span><span class="hm-sticker hm-sticker--b"><img class="hm-sticker__img" {escudos[1]}></span></span></a>
 <article class="jf-match" aria-labelledby="pj-t">
  <p class="hm-band-jr">El partido de Junior</p>
  {score}
  <h3 class="jf-match__t" id="pj-t">{titulo}</h3>
  <p class="jf-match__m">{meta}</p>
  {facts}
  <div class="jf-acts"><a class="btn btn--primary btn--on-dark btn--end" href="partido.html">Ver la crónica<span class="visually-hidden">{lector}</span>{FLECHA}</a>
  <a class="hm-textlink" href="datos.html#hoy">Todos los partidos de la fecha{CARET}</a></div>
 </article>
</div>
<div class="jf-next"><p class="hm-band-jr">Próximo partido</p>
 <p class="jf-next__vs"><span class="visually-hidden">{sr_next}</span><span class="hm-sticker hm-sticker--sm" aria-hidden="true"><img class="hm-sticker__img" {escudos[0]}></span><span class="jf-next__x" aria-hidden="true">vs.</span><span class="hm-sticker hm-sticker--sm" aria-hidden="true"><img class="hm-sticker__img" {rival_next}></span></p>
 <div class="jf-next__b"><p class="jf-next__t">{next_t}</p><p class="jf-next__m">{next_m}</p></div>
 <a class="btn btn--primary btn--on-dark btn--end" href="partido.html">Ver la previa<span class="visually-hidden">: {sr_next}</span>{FLECHA}</a></div>
</div></section>'''

CSS = """
.th { display: flex; align-items: center; gap: var(--space-3); margin-bottom: var(--space-4); }
.th .th__h { margin: 0; flex: none; }
.th .th__tab { position: relative; isolation: isolate; display: inline-block; padding: .12em .34em .18em; color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.4rem + 2.2vw, 3.25rem); line-height: 1; letter-spacing: -.02em; }
.th .th__tab::before { content: ""; position: absolute; inset: 0; z-index: -1; background: var(--brand-700); clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }
.th .th__rule { flex: 1; height: 2px; background: var(--brand-300); min-width: 16px; }
.th .link-action, .th .btn { flex: none; }
@media (max-width: 599px) { .th .th__rule { display: none; } .th { justify-content: space-between; } }
/* En el bloque rojo la tira es blanca con la letra marino, como «nadie» en la portada */
.th--on-dark .th__tab { color: var(--pk-marino); }
.th--on-dark .th__tab::before { background: var(--white); }
.th--on-dark .th__rule { background: rgb(255 255 255 / .45); }

.jf-top { display: grid; gap: var(--space-4); }
.jf-photo { position: relative; display: block; aspect-ratio: 4 / 3; border-radius: var(--radius-media); overflow: hidden; background: var(--junior-600); }
.jf-photo__img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 45%); }
.jf-crests { position: absolute; left: var(--space-2); bottom: var(--space-2); display: flex; gap: var(--space-1); }
.jf-crests .hm-sticker { position: static; }
.jf-match { display: grid; gap: var(--space-2); align-content: center; justify-items: start; min-width: 0; }
.jf-match .hm-score { margin: 0; }
.jf-match__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.75rem, 1.3rem + 1.6vw, 2.75rem); line-height: 1; letter-spacing: -.02em; text-wrap: balance; }
.jf-match__m { margin: 0; font-size: var(--fs-meta); line-height: 1.4; color: rgb(255 255 255 / .85); }
.jf-match .hm-facts { margin: var(--space-1) 0; }
.jf-acts { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2) var(--space-3); }
.jf-next { display: grid; gap: var(--space-2) var(--space-3); align-items: center; margin-top: var(--space-4); padding: var(--space-3); border-radius: var(--radius-card); background: var(--junior-600); }
.jf-next .hm-band-jr { justify-self: start; }
.jf-next__vs { display: flex; align-items: center; gap: var(--space-2); margin: 0; }
.jf-next__x { font-size: var(--fs-meta); }
.jf-next__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1.05; }
.jf-next__m { margin: 4px 0 0; font-size: var(--fs-meta); line-height: 1.4; color: rgb(255 255 255 / .85); }
.jf-next .btn { justify-self: start; }
@media (min-width: 900px) {
  .jf-top { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: var(--space-6); align-items: stretch; }
  .jf-photo { aspect-ratio: auto; min-height: 380px; }
  .jf-photo__img { position: absolute; inset: 0; }
  .jf-next { grid-template-columns: auto auto 1fr auto; padding: var(--space-3) var(--space-4); }
  .jf-next .btn { justify-self: end; }
}
"""


def build():
    page = SRC[:i0] + SEC + SRC[i1:]
    page = re.sub(r"<title>.*?</title>", "<title>Sección Junior FC (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / "seccion-junior.html").write_text(page, encoding="utf-8")
    print("ok seccion-junior")


if __name__ == "__main__":
    build()
