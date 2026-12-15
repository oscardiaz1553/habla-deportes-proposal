#!/usr/bin/env python3
"""Apertura de la Home, 4 direcciones inspiradas en Diario Deportes: html/nueva/opciones/apertura-1..4.html

Principios tomados de Diario Deportes (no copiados): portada inmersiva con foto a sangre y titular enorme, franja de
marcadores pegada a la cabecera, categoría con marca diagonal, base marino. Todo dentro del sistema de Habla Deportes:
Archivo 500 al 75 %, sin negritas, planos sin degradados ni sombras, bordes irregulares de .hm-blk, celeste (brand-300)
como acento (el amarillo es solo de la Selección).

  1 «Telón»          foto a la derecha, titular a la izquierda sobre marino plano, marcadores como pie del bloque.
  2 «Marcador arriba» marcadores primero (bajo el menú), después la foto a sangre con el titular en una placa marino.
  3 «Dos columnas»    foto grande con la placa del titular y, a la derecha, la Fecha 19 en lista vertical con scroll.
  4 «Cartel»          foto limpia a sangre sin texto encima; el titular centrado va debajo, en el bloque marino.

Datos: salen de la Home vigente (html/nueva/index.html). No toca la Home ni los CSS compartidos. No hace commit.
Uso: python3 propuesta/nueva/portada-opciones/gen_apertura.py"""
import html as H
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUEVA = HERE.parents[1] / "html" / "nueva"
import subprocess
# La Home vigente ya lleva la apertura 4b; las opciones se arman sobre la apertura anterior (última versión confirmada en git)
SRC = subprocess.run(["git", "show", "HEAD:propuesta/html/nueva/index.html"], capture_output=True, text=True, check=True,
                     cwd=str(HERE)).stdout

# ---------------------------------------------------------------- datos de la Home vigente
H2 = re.search(r'<h2 class="hm-hero__h" id="hero-title">(.*?)</h2>', SRC, re.S).group(1)
TITULO_INNER = re.search(r'<a href="video.html">(.*?)</a>$', H2, re.S).group(1)
POSTER_ALT = re.search(r'class="hm-poster__img" src="assets/img/js-2.webp" alt="(.*?)"', SRC).group(1)
SLOTS = re.findall(r'<time class="hm-slot__t" datetime="[^"]*">([^<]*)</time><span class="hm-slot__h">([^<]*)</span>', SRC)

TIRA = SRC[SRC.index('<ol class="tira__list"'):]
TIRA = TIRA[:TIRA.index("</ol>")]
PARTIDOS = []
for li in re.findall(r'<li class="tira__item[^"]*">.*?</li>', TIRA, re.S):
    estado = re.search(r'tira__state">([^<]*)<', li).group(1)
    cuando = re.search(r'<time datetime="[^"]*">([^<]*)</time>', li).group(1)
    href = re.search(r'href="([^"]*)"', li).group(1)
    filas = re.findall(r'tira__crest" src="([^"]*)".*?tira__name">([^<]*)<.*?tira__goals>(\d+)<', li, re.S)
    PARTIDOS.append(dict(estado=estado, cuando=cuando, href=href, filas=filas, junior="is-junior" in li.split(">")[0]))
PARTIDOS = PARTIDOS[:8]

FLECHA = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-play-fill"></use></svg>'
SLASH = ('<svg class="ap-slash" width="22" height="22" viewBox="0 0 22 22" aria-hidden="true" focusable="false" fill="none" '
         'stroke="currentColor" stroke-width="2"><line x1="2" y1="20" x2="12" y2="2"/><line x1="10" y1="20" x2="20" y2="2"/></svg>')


def titular(tag="h2", cls=""):
    return (f'<{tag} class="hm-hero__h ap-h {cls}" id="hero-title"><a href="video.html"><span class="visually-hidden">Video: '
            f'El refuerzo de Junior que nadie esperaba</span><span aria-hidden="true">{TITULO_INNER}</span></a></{tag}>')


def categoria(extra=""):
    return f'<p class="ap-cat {extra}">{SLASH}<span>Video del programa</span></p>'


def boton():
    return f'<a class="btn btn--secondary btn--lg ap-cta" href="video.html">{FLECHA}Ver en YouTube</a>'


def poster(img="js-2", alt=POSTER_ALT, w=1719, h=915, cls="", focus="60% 35%"):
    return (f'<a class="ap-poster {cls}" href="video.html"><img src="assets/img/{img}.webp" alt="{alt}" width="{w}" height="{h}" '
            f'style="--focus:{focus}" fetchpriority="high" decoding="async"><span class="play play--lg">{FLECHA}'
            f'</span><span class="visually-hidden">Ver en YouTube</span></a>')


def partido(p):
    filas = "".join(
        f'<span class="ap-m__r"><img src="assets/img/{Path(c).name}" alt="" width="28" height="28" loading="lazy"><span class="ap-m__n">{n}</span>'
        f'<span class="ap-m__g">{g}</span></span>' for c, n, g in p["filas"])
    sr = f'{p["filas"][0][1]} {p["filas"][0][2]}, {p["filas"][1][1]} {p["filas"][1][2]}, {p["estado"].lower()}, {p["cuando"]}.'
    return (f'<li class="ap-m__i{" is-junior" if p["junior"] else ""}"><a class="ap-m" href="{p["href"]}">'
            f'<span class="visually-hidden">{sr}</span><span class="ap-m__w" aria-hidden="true">{p["estado"]} · {p["cuando"]}</span>'
            f'<span class="ap-m__rs" aria-hidden="true">{filas}</span></a></li>')


def marcadores(cls=""):
    lis = "".join(partido(p) for p in PARTIDOS)
    return (f'<section class="ap-sc {cls}" aria-labelledby="ap-sc-t"><div class="container ap-sc__in"><div class="ap-sc__h">'
            f'<h2 class="ap-sc__t" id="ap-sc-t">Fecha 19<small>Liga BetPlay</small></h2>'
            f'<a class="ap-sc__a" href="datos.html#hoy">Todos los partidos</a></div>'
            f'<ol class="ap-sc__l" role="list">{lis}</ol></div></section>')


def lista_vertical():
    lis = "".join(partido(p) for p in PARTIDOS)
    return (f'<aside class="ap-rail" aria-labelledby="ap-sc-t"><div class="ap-rail__h"><h2 class="ap-sc__t" id="ap-sc-t">Fecha 19'
            f'<small>Liga BetPlay</small></h2><a class="ap-sc__a" href="datos.html#hoy">Todos los partidos</a></div>'
            f'<ol class="ap-rail__l" role="list" tabindex="0" aria-label="Partidos de la Fecha 19">{lis}</ol></aside>')


# ---------------------------------------------------------------- variantes
def v1():
    return f'''<section class="hm-blk ap1" style="--hm-bg:var(--brand-900)" aria-labelledby="hero-title">
<div class="ap1__top"><div class="ap1__ph">{poster()}</div>
<div class="container ap1__body"><div class="ap1__copy">{categoria()}{titular("h1")}<div class="ap1__acts">{boton()}</div></div></div></div>
{marcadores()}</section>'''


def v2():
    return f'''{marcadores("ap-sc--top")}
<section class="hm-blk ap2" aria-labelledby="hero-title">{poster(cls="ap2__ph")}
<div class="ap2__plate"><div class="ap2__in">{categoria()}{titular("h1")}<div class="ap1__acts">{boton()}</div></div></div></section>'''


def v3():
    return f'''<section class="hm-blk ap3" aria-labelledby="hero-title"><div class="container ap3__grid">
<div class="ap3__main">{poster("js-1", "Juan Salvador Bárcena, con las manos juntas frente al rostro, ante el micrófono de Habla Deportes", 1715, 917, "ap3__ph", "40% 30%")}
<div class="ap3__plate">{categoria()}{titular("h1")}<div class="ap1__acts">{boton()}</div></div></div>
{lista_vertical()}</div></section>'''


def v4():
    return f'''{poster(cls="ap4__ph")}
<section class="hm-blk ap4" aria-labelledby="hero-title"><div class="container ap4__in">{categoria("ap-cat--c")}{titular("h1", "ap-h--c")}
<div class="ap1__acts ap4__acts">{boton()}</div></div>{marcadores()}</section>'''


CSS = """
.ap-page .hm-tira { display: none; }
.ap-page .hm-today { padding-top: var(--space-8); }
.ap-cat { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-300); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.125rem; line-height: 1.2; }
.ap-cat--c { justify-content: center; }
.ap-slash { flex: none; }
.ap .ap-h, .ap-page .ap-h { font-size: clamp(2.75rem, 1rem + 6vw, 6.75rem); line-height: .9; }
.ap-h--c { text-align: center; max-width: 16ch; margin-inline: auto; }
.ap-h a { display: block; }
.ap1__acts { display: flex; flex-wrap: wrap; gap: var(--space-2); }
.ap-poster { position: relative; display: block; overflow: hidden; background: var(--pk-hondo); }
.ap-poster img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.ap-poster .play { top: 50%; left: 50%; bottom: auto; translate: -50% -50%; }
.ap-cta { width: 100%; }
@media (min-width: 600px) { .ap-cta { width: auto; } }

/* Franja de marcadores */
.ap-sc { background: var(--brand-900); color: var(--white); padding-block: var(--space-3); position: relative; z-index: 1; }
.ap-sc--top { padding-top: 88px; padding-bottom: var(--space-3); }
.ap-sc__in { display: grid; gap: var(--space-2); }
.ap-sc__h { display: flex; align-items: baseline; justify-content: space-between; gap: var(--space-3); }
.ap-sc__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.375rem; line-height: 1.1; color: var(--white); }
.ap-sc__t small { display: inline-block; margin-left: var(--space-2); font-family: var(--font-body); font-size: var(--fs-meta); color: var(--brand-300); }
.ap-sc__a { color: var(--white); font-size: var(--fs-meta); text-decoration: underline; text-underline-offset: .2em; padding-block: 12px; }
.ap-sc__a:hover { text-decoration-thickness: 2px; }
.ap-sc__l, .ap-rail__l { margin: 0; padding: 0; list-style: none; }
.ap-sc__l { display: flex; gap: var(--space-1); overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none; }
.ap-sc__l::-webkit-scrollbar { display: none; }
.ap-m__i { flex: none; scroll-snap-align: start; }
.ap-m { display: grid; gap: 6px; width: 212px; padding: 12px 16px; border-radius: var(--radius-media); background: var(--brand-800); color: var(--white); text-decoration: none; }
.ap-m:hover { background: var(--brand-700); }
.ap-m:focus-visible { outline: var(--focus-width) solid var(--white); outline-offset: 3px; }
.is-junior > .ap-m { background: var(--brand-700); }
.ap-m__w { color: var(--brand-300); font-size: var(--fs-meta); white-space: nowrap; }
.ap-m__rs { display: grid; gap: 6px; }
.ap-m__r { display: grid; grid-template-columns: 28px minmax(0, 1fr) auto; align-items: center; gap: 8px; }
.ap-m__r img { width: 28px; height: 28px; object-fit: contain; border-radius: 50%; background: var(--white); padding: 3px; }
.ap-m__n { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: var(--fs-meta); }
.ap-m__g { font-size: 1.25rem; line-height: 1; font-variant-numeric: var(--numeric); }

/* 1 · Telón */
.ap1 { padding: 0; }
.ap1__top { position: relative; background: var(--pk-marino); }
.ap1__ph { aspect-ratio: 16 / 10; }
.ap1__ph .ap-poster { height: 100%; }
.ap1__body { padding-block: var(--space-6) var(--space-8); }
.ap1__copy { display: grid; gap: var(--space-3); justify-items: start; }
@media (min-width: 900px) {
  .ap1__top { min-height: clamp(580px, 84vh, 820px); display: flex; align-items: flex-end; }
  .ap1__ph { position: absolute; inset: 0 0 0 auto; width: 55%; aspect-ratio: auto; }
  .ap1__body { position: relative; z-index: 1; padding-top: 140px; }
  .ap1__copy { max-width: 54%; }
}

/* 2 · Marcador arriba */
.ap2 { padding: 0; position: relative; background: var(--pk-marino); }
.ap2__ph { height: clamp(460px, 74vh, 760px); }
@media (min-width: 900px) { .ap2__ph img { transform: scale(1.3); transform-origin: 0 18%; } }
.ap2__plate { position: relative; background: var(--pk-marino); padding: var(--space-6) var(--page-margin) var(--space-8); }
.ap2__in { display: grid; gap: var(--space-3); justify-items: start; max-width: var(--container); margin-inline: auto; }
@media (min-width: 900px) {
  .ap2__plate { position: absolute; left: 0; bottom: 0; width: min(62%, 860px); padding-block: var(--space-6) var(--space-8); padding-left: max(var(--page-margin-sm), calc((100vw - var(--container)) / 2)); padding-right: var(--space-6); }
  .ap2__in { max-width: none; margin: 0; }
}

/* 3 · Dos columnas */
.ap3 { padding-top: 88px; }
.ap3__grid { display: grid; gap: var(--space-4); }
.ap3__main { display: grid; align-content: start; }
.ap3__ph { aspect-ratio: 16 / 9; border-radius: var(--radius-media) var(--radius-media) 0 0; }
.ap3__plate { display: grid; gap: var(--space-3); justify-items: start; padding: var(--space-4) 0 0; }
.ap-rail { display: grid; grid-template-rows: auto minmax(0, 1fr); gap: var(--space-2); min-height: 0; }
.ap-rail__h { display: flex; align-items: baseline; justify-content: space-between; gap: var(--space-2); }
.ap-rail__l { display: grid; gap: var(--space-1); overflow-y: auto; max-height: 440px; padding-right: 4px; scrollbar-width: thin; scrollbar-color: var(--brand-300) transparent; }
.ap-rail__l .ap-m__i { flex: none; }
.ap-rail__l .ap-m { width: auto; }
@media (min-width: 900px) {
  .ap3__grid { grid-template-columns: minmax(0, 2fr) minmax(280px, 1fr); gap: var(--space-5); align-items: stretch; }
  .ap3__ph { aspect-ratio: 16 / 9; }
  .ap-rail__l { max-height: none; height: 100%; }
  .ap-rail { position: relative; }
  .ap-rail__l { position: absolute; inset: 56px 0 0 0; height: auto; }
}

/* 4 · Cartel */
.ap4__ph { height: clamp(360px, 64vh, 640px); --focus: 60% 12% !important; }
.ap4 { padding: 0; margin-top: 0; }
.ap4__in { display: grid; gap: var(--space-3); justify-items: center; padding-block: var(--space-6) var(--space-8); }
.ap4__acts { justify-content: center; }
"""


def build(n, cuerpo, titulo):
    i0 = SRC.index('<section class="hm-blk hm-hero"')
    i1 = SRC.index("<!-- Papel · Tira")
    page = SRC[:i0] + cuerpo + "\n\n" + SRC[i1:]
    page = page.replace("<body>", f'<body class="ap-page ap{n}-page">', 1)
    page = re.sub(r"<title>.*?</title>", f"<title>Apertura {n}, {titulo} (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    out = NUEVA / "opciones" / f"apertura-{n}.html"
    out.write_text(page, encoding="utf-8")
    print("ok", out.relative_to(NUEVA.parent.parent))


if __name__ == "__main__":
    for n, f, t in ((1, v1, "Telón"), (2, v2, "Marcador arriba"), (3, v3, "Dos columnas"), (4, v4, "Cartel")):
        build(n, f(), t)
