#!/usr/bin/env python3
"""Categoría (eyebrow) del cromo de noticias: html/nueva/opciones/cromo-categoria.html

Encargo: la etiqueta actual (caja celeste plana con texto marino, arriba a la izquierda, junto al «01») se ve
pegada y tosca. Seis alternativas sobre el mismo cromo real («La lista para Perú y Chile…», foto del once de la
Selección, 01) y una fila que aplica la recomendada a las seis categorías reales, a un cromo con escudo, a un
cromo de estado (mercado) y a los cromos de capítulo (bloque del programa).

  a · Marca y texto        cuadrado azul de 8 px + Inter 500 14 px en azul, sin caja; número aparte
  b · Rótulo de directo    recuadro celeste con canto irregular, sobre la foto, abajo a la izquierda
  c · En la línea de meta  nada sobre la foto; «Selección · Hace 5 horas» bajo el titular y el número al final
  d · Pastilla blanca      pastilla blanca, punto celeste, texto azul
  e · Filete al número     texto azul y un filete fino que llega hasta el número
  f · Placa «01 · Selección»  número y categoría en una sola placa marino a la altura de la banda

Fotos: las seis alternativas y la referencia «Hoy» son LA MISMA PIEZA (misma noticia, mismo cromo) repetida como
muestra, así que su foto pasa por nucleo.img(repite=True), que es la excepción del build para «misma pieza, no una
foto nueva para otro contenido». Cualquier otra foto de la página se registra normal y el build falla si se repite.

Reutiliza el CSS compartido de la Home (tokens, base, components, pages*) y añade un <style> propio con prefijo
.cc-. No toca nueva-src, los CSS compartidos, main.js ni la Home. Falla si se rompe alguna regla (ver check()).
Uso: python3 propuesta/nueva/portada-opciones/gen_cromo_categoria.py"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent.parent                      # propuesta/
ROOT = BASE / "html" / "nueva"
OUT = ROOT / "opciones" / "cromo-categoria.html"
sys.path.insert(0, str(BASE / "nueva-src"))

import nucleo  # noqa: E402
from datos import equipo  # noqa: E402
from nucleo import e, escudo, img  # noqa: E402

nucleo.P = nucleo.Pagina("cromo-categoria", {})
HOME = (ROOT / "index.html").read_text(encoding="utf-8")


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


# ============================================================================ color y contraste
HEX = {"white": "#FFFFFF", "card-soft": "#EDF2F7", "card-soft-inner": "#D8E3ED", "pk-marino": "#09233C", "pk-azul": "#1B5A83",
       "pk-celeste": "#2B94CE", "gray-600": "#52606D", "gray-700": "#3B4856", "gray-900": "#111C27", "brand-300": "#9FBAD3"}
NOMBRE = {"white": "blanco", "card-soft": "azul suave", "card-soft-inner": "tesela azul", "pk-marino": "marino", "pk-azul": "azul",
          "pk-celeste": "celeste", "gray-600": "gris", "brand-300": "azul claro"}


def lum(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def cr(fg, bg):
    x, y = sorted((lum(HEX[fg]), lum(HEX[bg])))
    return (y + .05) / (x + .05)


def ratio_txt(pares):
    """Línea de contraste para la tarjeta; todos los pares son texto de 14 px: AA exige 4,5:1."""
    out = []
    for fg, bg in pares:
        v = cr(fg, bg)
        assert v >= 4.5, f"contraste {fg} sobre {bg} = {v:.2f}:1 (< 4,5)"
        out.append(f"{NOMBRE[fg]} sobre {NOMBRE[bg]} {v:.1f}:1".replace(".", ","))
    return "Contraste AA: " + "; ".join(out)


# ============================================================================ piezas
TITULO = "La lista para Perú y Chile: cinco novedades y una ausencia que se discute"
CUANDO = "<time datetime='2026-11-06T15:10-05:00'>Hace 5 horas</time>"


def ventana(clave=None, crest=None, repite=False, extra=""):
    if crest:
        return f'<div class="hm-cromo__win hm-cromo__win--crest">{escudo(crest, "hm-cromo__crest")}{extra}</div>'
    return f'<div class="hm-cromo__win">{img(clave, "hm-cromo__img", repite=repite)}{extra}</div>'


def num(n, sm=False):
    return f'<span class="hm-num{" hm-num--sm" if sm else ""}" aria-hidden="true">{n:02d}</span>'


def titular(t, href="articulo.html"):
    return f'<h3 class="hm-cromo__t"><a class="hm-stretch" href="{href}">{e(t)}</a></h3>'


def cromo(cuerpo, clase, demo=False):
    d = ' data-cc-repite="misma pieza"' if demo else ""
    return f'<ol class="cc-one" role="list"><li class="hm-cromo hm-cromo--news {clase}"{d}>{cuerpo}</li></ol>'


def cat_a(texto, mod=""):
    return f'<span class="cc-cat-a{" cc-cat-a--" + mod if mod else ""}">{e(texto)}</span>'


def alt(letra, tema, n, clave=None, crest=None, titulo=TITULO, cuando=CUANDO, repite=False, demo=False):
    """El mismo cromo con la categoría en la alternativa `letra`."""
    t = titular(titulo)
    if letra == "a":
        body = f'<p class="hm-cromo__band">{cat_a(tema)}{num(n)}</p>{ventana(clave, crest, repite)}{t}<p class="hm-cromo__meta">{cuando}</p>'
    elif letra == "b":
        rot = f'<span class="cc-cat-b">{e(tema)}</span>'
        body = f'<p class="hm-cromo__band">{num(n)}</p>{ventana(clave, crest, repite, rot)}{t}<p class="hm-cromo__meta">{cuando}</p>'
    elif letra == "c":
        body = (f'{ventana(clave, crest, repite)}{t}<p class="hm-cromo__meta cc-meta-c"><span class="cc-cat-c">{e(tema)}</span>'
                f'<span class="cc-when-c">{cuando}</span>{num(n, sm=True)}</p>')
    elif letra == "d":
        body = f'<p class="hm-cromo__band"><span class="cc-cat-d">{e(tema)}</span>{num(n)}</p>{ventana(clave, crest, repite)}{t}<p class="hm-cromo__meta">{cuando}</p>'
    elif letra == "e":
        body = f'<p class="hm-cromo__band"><span class="cc-cat-e">{e(tema)}</span>{num(n)}</p>{ventana(clave, crest, repite)}{t}<p class="hm-cromo__meta">{cuando}</p>'
    elif letra == "f":
        body = (f'<p class="hm-cromo__band"><span class="cc-cat-f"><span class="cc-cat-f__n" aria-hidden="true">{n:02d}</span>'
                f'<span class="cc-cat-f__t">{e(tema)}</span></span></p>{ventana(clave, crest, repite)}{t}<p class="hm-cromo__meta">{cuando}</p>')
    elif letra == "hoy":
        body = f'<p class="hm-cromo__band"><span class="hm-tag">{e(tema)}</span>{num(n)}</p>{ventana(clave, crest, repite)}{t}<p class="hm-cromo__meta">{cuando}</p>'
    return cromo(body, f"cc-{letra}", demo)


OPCIONES = [
    ("a", "Marca y texto",
     "Cuadrado azul y texto, sin caja: la misma gramática que ya usan los estados del mercado y los temas de Junior. "
     "La foto vuelve a ser lo más fuerte del cromo y el número queda solo en su esquina.",
     [("pk-azul", "card-soft")]),
    ("b", "Rótulo de directo",
     "La categoría entra en la foto como el recuadro de nombre de la transmisión, con el canto irregular del paquete. "
     "Se lee a televisión, pero tapa una esquina de la imagen y deja la banda con el número solo.",
     [("pk-marino", "pk-celeste")]),
    ("c", "En la línea de meta",
     "Nada encima de la foto: la imagen abre el cromo y la categoría viaja con la hora bajo el titular. "
     "Es la más limpia, pero el tema se descubre al final y el número pierde su esquina de álbum.",
     [("pk-azul", "card-soft"), ("gray-600", "card-soft")]),
    ("d", "Pastilla blanca",
     "Pastilla blanca con punto celeste: más ligera que la caja actual, pero sigue siendo un objeto pegado "
     "y usa el radio que el sistema reserva a los controles circulares.",
     [("pk-azul", "white")]),
    ("e", "Filete al número",
     "La categoría y el número quedan unidos por un filete fino, como la cabecera de una sección de periódico. "
     "Ordena la banda, pero suma una línea más en una card que ya tiene foto, radio y número.",
     [("pk-azul", "card-soft")]),
    ("f", "Placa «01 · Selección»",
     "Número y categoría en una sola placa marino a la altura de la banda: compacta y muy de álbum, "
     "pero es la pieza más pesada del cromo y compite con el titular.",
     [("white", "pk-marino"), ("brand-300", "pk-marino")]),
]
REC = "a"

# Fila de la recomendada: seis categorías reales (fotos distintas), un cromo con escudo, uno de estado.
FILA = [
    ("Selección", "tema-ex-3", None, "Quién lleva la 10 ante Perú: las tres opciones del técnico", "Hace 3 horas"),
    ("Fichajes", "junior-plantel-trofeo", None, "Junior negocia un extremo con pasado europeo: qué está firmado y qué no", "Hace 8 horas"),
    ("Datos", "junior-escudo-bandera", None, "Junior, 14.º con 22 puntos: las cuatro cifras que explican su momento", "Hace 11 horas"),
    ("Rival de Junior", "nacional-celebracion", None, "Nacional lidera la Liga con 36 puntos: qué lo sostiene arriba", "Hace 12 horas"),
    ("Liga BetPlay", "tema-fc-3", None, "Fecha 19: los diez partidos del 12 al 14 de noviembre", "Hace 2 días"),
    ("Fútbol internacional", "tema-eu-3", None, "Premier League: el City recibe al Burnley con el liderato en juego", "Ayer"),
    ("Selección", None, "colombia", "Colombia vs. Perú: horario, canal y dónde verlo", "Hace 14 horas"),
]
ESTADO = ("Negociando", "talks", "2026-11-05", "Ayer", "Jhon Mosquera", "medellin", "junior")
CAPITULOS = [("2026-11-13", "Vie 13 nov", "Viernes de mercado: los nombres que suenan para 2027", "1:54:02"),
             ("2026-11-12", "Jue 12 nov", "Pasto 0, Junior 1: la lectura del partido", "1:58:40"),
             ("2026-11-11", "Mié 11 nov", "Día de partido: la previa de Pasto vs. Junior", "1:49:15")]


def ico(nombre, clase="icon"):
    return f'<svg class="{clase}" aria-hidden="true" focusable="false"><use href="#i-{nombre}"></use></svg>'


def cromo_estado():
    st, kc, dt, when, nombre, de, a = ESTADO
    body = (f'<p class="hm-cromo__band">{cat_a(st, kc)}{num(8)}</p>'
            f'<div class="hm-cromo__win hm-cromo__win--pair" aria-hidden="true">{escudo(de, "hm-pair__img")}{ico("arrow-right", "icon hm-pair__arr")}{escudo(a, "hm-pair__img")}</div>'
            f'<h3 class="hm-cromo__t hm-cromo__t--name"><a class="hm-stretch" href="mercado.html">{nombre}</a></h3>'
            f'<p class="hm-route"><span class="visually-hidden">Llega a Junior. </span><span>{e(equipo(de)["corto"])}</span>{ico("arrow-right", "icon icon--sm")}'
            f'<span class="visually-hidden"> a </span><span>{e(equipo(a)["corto"])}</span></p><p class="hm-cromo__meta"><time datetime="{dt}">{when}</time></p>')
    return f'<li class="hm-cromo hm-cromo--player cc-a">{body}</li>'


def cromo_capitulo(dt, d, t, dur):
    return (f'<li class="hm-cromo hm-cromo--ep cc-a"><p class="hm-cromo__band"><span class="cc-cat-a"><time datetime="{dt}">{d}</time></span>'
            f'<span class="hm-num hm-num--sm"><span class="visually-hidden">Duración: </span>{dur}</span></p>'
            f'<h4 class="hm-cromo__t hm-cromo__t--ep"><a class="hm-stretch" href="video.html">{e(t)}</a></h4>'
            f'<span class="hm-ep__play" aria-hidden="true">{ico("play-fill")}</span></li>')


# ============================================================================ estilos propios (.cc-)
CSS = """
.cc-page { padding-block: var(--space-8) var(--space-10); }
.cc-intro { display: grid; gap: var(--space-4); align-items: start; margin-bottom: var(--space-8); }
.cc-h1 { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.5rem, 1.6rem + 3vw, 4.5rem); line-height: .9;
  letter-spacing: -.025em; color: var(--brand-700); text-wrap: balance; }
.cc-lead { max-width: 64ch; margin-top: var(--space-2); color: var(--gray-700); font-size: var(--fs-body); line-height: 1.5; }
.cc-ref { display: grid; gap: var(--space-1); justify-items: start; }
.cc-ref__l, .cc-opt__ratio, .cc-note { color: var(--gray-600); font-size: var(--fs-meta); line-height: 1.4; }
.cc-h2 { margin-bottom: var(--space-2); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.6rem + 1.4vw, 2.75rem);
  line-height: .95; letter-spacing: -.02em; color: var(--brand-700); }
.cc-sec + .cc-sec { margin-top: var(--space-10); }
.cc-grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-6) var(--grid-gap-lg); }
.cc-opt { display: grid; gap: var(--space-2); align-content: start; min-width: 0; }
.cc-opt__h { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; color: var(--gray-900); }
.cc-opt__k { color: var(--pk-azul); }
.cc-opt__rec { display: inline-block; margin-left: var(--space-1); padding: 2px 8px; border-radius: var(--radius-ctrl); background: var(--pk-marino); color: var(--white);
  font-family: var(--font-text); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.4; vertical-align: .3em; }
.cc-opt__why { max-width: 46ch; color: var(--gray-700); font-size: var(--fs-body); line-height: 1.45; }
.cc-one { display: grid; max-width: 320px; margin-top: var(--space-1); }
.cc-fav { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-2); }
.cc-fav > li, .cc-fav .cc-one { max-width: none; margin: 0; }
.cc-pgm { margin-top: var(--space-4); padding: var(--space-4) var(--space-2) var(--space-2); border-radius: var(--radius-panel); background: var(--pk-azul); color: var(--white); }
.cc-pgm__l { margin: 0 var(--space-1) var(--space-2); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.cc-pgm .hm-eps { margin: 0; }

/* a · Marca y texto: cuadrado azul de 8 px centrado en la altura de mayúscula; texto y número comparten línea base */
.cc-a .hm-cromo__band { align-items: baseline; }
.cc-cat-a { min-width: 0; color: var(--pk-azul); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.cc-cat-a::before { content: ""; display: inline-block; width: 8px; height: 8px; margin-right: var(--space-1); background: var(--pk-azul); vertical-align: .06em; }
.cc-cat-a--talks::before { background: var(--pk-celeste); }
.cc-cat-a--closed::before { background: var(--pk-marino); }

/* b · Rótulo de directo: recuadro celeste sobre la foto, canto irregular como el recuadro del conductor */
.cc-b .hm-cromo__band { justify-content: flex-end; }
.cc-cat-b { position: absolute; left: 0; bottom: var(--space-2); padding: 7px 14px 6px 12px; background: var(--pk-celeste); color: var(--pk-marino);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3;
  clip-path: polygon(0 1px, 34% 0, 71% 2px, 100% 0, calc(100% - 3px) 46%, 100% 100%, 63% calc(100% - 2px), 28% 100%, 0 calc(100% - 1px)); }

/* c · En la línea de meta: la foto abre el cromo; categoría · hora · número en una línea */
.cc-c { padding-top: 8px; }
.cc-meta-c { display: flex; flex-wrap: wrap; align-items: baseline; column-gap: 6px; row-gap: 2px; }
.cc-cat-c { color: var(--pk-azul); font-weight: var(--fw-medium); }
.cc-when-c::before { content: "·"; margin-right: 6px; color: var(--gray-600); }
.cc-meta-c .hm-num { margin-left: auto; }

/* d · Pastilla blanca con punto celeste */
.cc-cat-d { display: inline-flex; align-items: center; gap: 6px; padding: 4px 12px 4px 10px; border-radius: var(--radius-round); background: var(--white); color: var(--pk-azul);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.cc-cat-d::before { content: ""; width: 6px; height: 6px; border-radius: var(--radius-round); background: var(--pk-celeste); }

/* e · Filete al número: el texto y un filete de 1 px que corre hasta el número */
.cc-e .hm-cromo__band { align-items: baseline; gap: 12px; }
.cc-cat-e { display: flex; flex: 1 1 auto; align-items: center; gap: 12px; min-width: 0; color: var(--pk-azul); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.cc-cat-e::after { content: ""; flex: 1 1 16px; min-width: 16px; height: 1px; background: var(--brand-300); }

/* f · Placa «01 · Selección»: una sola pieza marino a la altura de la banda */
.cc-cat-f { display: inline-flex; align-items: baseline; gap: 8px; padding: 5px 12px 4px 10px; border-radius: var(--radius-ctrl); background: var(--pk-marino); color: var(--white); }
.cc-cat-f__n { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1; font-variant-numeric: tabular-nums; }
.cc-cat-f__t { font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.cc-cat-f__t::before { content: "·"; margin-right: 8px; color: var(--brand-300); }

@media (min-width: 600px) { .cc-fav { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (min-width: 768px) {
  .cc-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .cc-intro { grid-template-columns: minmax(0, 1fr) 320px; }
}
@media (min-width: 1024px) {
  .cc-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .cc-fav { grid-template-columns: repeat(4, minmax(0, 1fr)); gap: var(--grid-gap-lg); }
  .cc-pgm { padding: var(--space-5) var(--space-4) var(--space-4); }
}
"""


# ============================================================================ página
def pagina():
    # Referencia «Hoy»: primera aparición de la pieza (se registra); las seis alternativas la repiten como muestra.
    hoy = alt("hoy", "Selección", 1, clave="seleccion-once")
    celdas = []
    for letra, nombre, por_que, pares in OPCIONES:
        rec = '<span class="cc-opt__rec">Recomendada</span>' if letra == REC else ""
        celdas.append(
            f'<article class="cc-opt" id="opcion-{letra}"><h3 class="cc-opt__h"><span class="cc-opt__k">{letra}</span> · {e(nombre)}{rec}</h3>'
            f'<p class="cc-opt__why">{e(por_que)}</p><p class="cc-opt__ratio">{ratio_txt(pares)}</p>'
            f'{alt(letra, "Selección", 1, clave="seleccion-once", repite=True, demo=True)}</article>')
    fila = []
    for n, (tema, clave, crest, titulo, cuando) in enumerate(FILA, 1):
        fila.append(alt(REC, tema, n, clave=clave, crest=crest, titulo=titulo, cuando=cuando)[len('<ol class="cc-one" role="list">'):-len("</ol>")])
    fila.append(cromo_estado())
    caps = "".join(cromo_capitulo(*c) for c in CAPITULOS)
    rec_nombre = next(o[1] for o in OPCIONES if o[0] == REC)
    main = (
        '<main id="contenido" class="hm cc-page" tabindex="-1"><div class="container">'
        '<header class="cc-intro"><div><h1 class="cc-h1">La categoría del cromo, seis maneras</h1>'
        '<p class="cc-lead">El mismo cromo de «Últimas noticias» (Fecha 19) con la categoría resuelta de seis formas. '
        'Todas usan solo Archivo e Inter 400/500, los colores del paquete y los radios del sistema; el contraste de cada una está calculado debajo de su nombre. '
        'Abajo, la recomendada aplicada a todas las categorías, a un cromo con escudo, a uno del mercado y a los capítulos del programa.</p></div>'
        f'<div class="cc-ref"><p class="cc-ref__l">Hoy: caja celeste con texto marino ({ratio_txt([("pk-marino", "pk-celeste")])[14:]})</p>{hoy}</div></header>'
        '<section class="cc-sec" aria-labelledby="cc-alt"><h2 class="cc-h2" id="cc-alt">Seis alternativas</h2>'
        f'<div class="cc-grid">{"".join(celdas)}</div></section>'
        f'<section class="cc-sec" aria-labelledby="cc-rec"><h2 class="cc-h2" id="cc-rec">La recomendada, {REC} · {e(rec_nombre)}, en todos los cromos</h2>'
        '<p class="cc-lead">Las seis categorías reales, con «Rival de Junior» y «Fútbol internacional» como textos largos; el 07 lleva escudo. '
        'En el mercado (08) el mismo signo da el estado: celeste es «Negociando», marino «Cerrado». En los capítulos, la fecha ocupa el lugar de la categoría.</p>'
        f'<ol class="cc-fav" role="list" style="margin-top: var(--space-4)">{"".join(fila)}</ol>'
        f'<div class="cc-pgm"><p class="cc-pgm__l">En el bloque del programa (fondo azul del paquete)</p><ol class="hm-eps" role="list">{caps}</ol></div>'
        '<p class="cc-note" style="margin-top: var(--space-3)">Titulares, horas y fichajes: dato de ejemplo. Las seis alternativas y la referencia «Hoy» son la misma pieza, '
        'por eso repiten su foto; el resto de fotos sale una sola vez.</p></section>'
        '</div></main>')
    return main


def documento(main):
    links = "".join(f"  {l}\n" for l in re.findall(r'<link rel="(?:preconnect|stylesheet)"[^>]*>', HOME))
    sprite = re.search(r'<svg class="icon-sprite".*?</svg>', HOME, flags=re.S).group(0)
    return ('<!doctype html>\n<html lang="es-CO">\n<head>\n  <meta charset="utf-8">\n'
            '  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '  <title>Categoría del cromo: seis alternativas</title>\n  <meta name="robots" content="noindex">\n'
            '  <link rel="icon" href="data:,">\n' + links +
            f'  <style>{CSS}</style>\n</head>\n<body>\n{sprite}\n{main}\n</body>\n</html>\n')


# ============================================================================ comprobaciones de las reglas
def check(page):
    style = re.sub(r"/\*.*?\*/", "", re.search(r"<style>(.*?)</style>", page, flags=re.S).group(1), flags=re.S)
    body = page[page.index("<body>"):]
    visible = re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<svg.*?</svg>|<style>.*?</style>", "", body, flags=re.S))
    errs = []
    # Rayas largas
    if re.search(r"[—–]", page.replace(HOME_SPRITE, "")):
        errs.append("raya larga (— o –) en la página")
    # Selectores con prefijo .cc-
    for sel in re.findall(r"(?:^|})\s*([^{}@]+?)\s*{", re.sub(r"@media[^{]+{", "}", style)):
        for s in sel.split(","):
            if not s.strip().startswith(".cc-"):
                errs.append(f"selector sin prefijo .cc-: {s.strip()}")
    # Tipografía: solo las dos familias, pesos 400/500, sin cursiva, sin mayúsculas sostenidas
    for fam in re.findall(r"font-family:\s*([^;]+);", style):
        if fam.strip() not in ("var(--font-display)", "var(--font-text)"):
            errs.append(f"familia no permitida: {fam}")
    for w in re.findall(r"font-weight:\s*([^;]+);", style):
        if w.strip() not in ("var(--fw-regular)", "var(--fw-medium)", "400", "500"):
            errs.append(f"peso no permitido: {w}")
    for bad in ("italic", "oblique", "uppercase", "small-caps", "gradient", "blur", "shadow", "filter", "opacity", "backdrop", "outline",
                "--junior-", "--sel-", "--color-live", "--fw-bold", "--fw-black", "--fw-semibold", "--fs-label"):
        if bad in style:
            errs.append(f"«{bad}» en el estilo propio")
    if re.search(r"\bborder(?!-radius)[-a-z]*\s*:", style):
        errs.append("borde en el estilo propio (solo colores planos, sin bordes)")
    if re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(", style):
        errs.append("color literal en el estilo propio: solo tokens")
    for c in re.findall(r"(?:^|[;{\s])(?:color|background):\s*([^;]+);", style):
        if not re.fullmatch(r"var\(--(pk-(marino|azul|celeste)|white|gray-(600|700|900)|brand-(300|700)|card-soft(-inner)?)\)", c.strip()):
            errs.append(f"color fuera de tokens/paquete: {c}")
    for r in re.findall(r"border-radius:\s*([^;]+);", style):
        if not re.fullmatch(r"var\(--radius-[a-z]+\)", r.strip()):
            errs.append(f"radio sin token: {r}")
    for fs in re.findall(r"font-size:\s*([^;]+);", style):
        v = fs.strip()
        ok = v in ("var(--fs-meta)", "var(--fs-body)") or v.startswith("clamp(") or (v.endswith("rem") and float(v[:-3]) >= .875)
        if not ok:
            errs.append(f"tamaño de texto < 14 px o sin token: {v}")
    if re.search(r"<(b|strong|em|i)[ >]", body):
        errs.append("negrita o cursiva en el marcado")
    caps = [w for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{3,}\b", visible)]
    if caps:
        errs.append(f"mayúsculas sostenidas: {caps[:5]}")
    # Fotos: una vez por página, salvo la pieza de muestra repetida (data-cc-repite)
    fotos = {"assets/img/" + v[1]: k for k, v in __import__("imagenes").CATALOGO.items() if v[2] == "foto"}
    usos = {}
    for li in re.finditer(r'<li class="hm-cromo[^"]*"( data-cc-repite="[^"]*")?>(.*?)</li>', body, flags=re.S):
        for src in re.findall(r'src="\.\./([^"]+)"', li.group(2)):
            if src in fotos:
                usos.setdefault(src, []).append(bool(li.group(1)))
    for src, marcas in usos.items():
        if len(marcas) - sum(marcas) > 1:
            errs.append(f"foto repetida sin justificar: {src}")
        if any(marcas) and fotos[src] != "seleccion-once":
            errs.append(f"solo la pieza de muestra puede repetirse: {src}")
    # Contenido mínimo: 6 alternativas, 6 categorías reales, escudo, estado, capítulos
    if len(re.findall(r'class="cc-opt"', body)) != 6:
        errs.append("no hay seis alternativas")
    cats = set(re.findall(r'<span class="cc-cat-a">([^<]+)</span>', body))
    for c in ("Selección", "Fichajes", "Datos", "Rival de Junior", "Liga BetPlay", "Fútbol internacional"):
        if c not in cats:
            errs.append(f"falta la categoría {c} en la fila de la recomendada")
    if "hm-cromo__win--crest" not in body or "cc-cat-a--talks" not in body or "hm-cromo--ep" not in body:
        errs.append("falta el cromo con escudo, el de estado o el de capítulo")
    if errs:
        sys.exit("Reglas incumplidas:\n  " + "\n  ".join(errs))


HOME_SPRITE = re.search(r'<svg class="icon-sprite".*?</svg>', HOME, flags=re.S).group(0)

if __name__ == "__main__":
    page = fix_paths(documento(pagina()))
    check(page)
    for k in nucleo.P.imagenes:
        if not (ROOT / nucleo.imagenes.ruta(k)).exists():
            sys.exit(f"falta la imagen {nucleo.imagenes.ruta(k)} en html/nueva (la copia el build de la Home)")
    OUT.write_text(page, encoding="utf-8")
    print(f"ok: {OUT.relative_to(BASE.parent)} · fotos registradas: {', '.join(nucleo.P.fotos)}")
