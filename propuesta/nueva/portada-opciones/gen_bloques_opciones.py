#!/usr/bin/env python3
"""Lenguaje «bloques de color»: html/nueva/opciones/bloques-1..4.html (la Home completa, de punta a punta).

Encargo: convertir el bloque «El partido de Junior» (campo rojo pleno, cápsula marino brand-900 con el
disco de la flecha en un rojo más oscuro, enlaces secundarios en texto blanco con chevron) en el lenguaje
de toda la Home. Cuatro maneras distintas de repartir el color:

  1 · Un color por tema: cada módulo es un campo plano del color de su tema (Junior rojo, Selección
      amarillo, programa y noticias en el azul vivo de la marca, Mercado en verde Caribe, temas en tonos
      de azul), paneles a la medida de la retícula con franjas de papel entre ellos.
  2 · Ritmo azul con una nota roja: la Home es una sucesión de bandas a sangre en azules planos (claro,
      vivo, medio, hondo); el único campo rojo es el partido de Junior y el único amarillo la Selección.
  3 · Alterna claro y pleno: papel con paneles flotantes de esquinas grandes y teselas tipo bento de
      colores planos; un módulo de papel, uno pleno.
  4 · Cartel por módulo: cada módulo abre con un cartel a sangre de su color con titular grande en
      Archivo y la cápsula; el contenido va debajo, sobre papel.

Botón principal en todas partes: cápsula brand-900 con texto blanco 500 y el disco de la flecha en un tono
más oscuro que el campo (rojo junior-700 sobre rojo, brand-600 sobre azul vivo o papel, brand-300 sobre
azul claro, sel-500 sobre amarillo, verde hondo sobre Caribe). Secundarios: texto con chevron.
El hero (total-1 aprobado, sala brand-900) conserva su botón: una cápsula marino sobre la sala marino
no tendría contraste (1:1).

Reutiliza la Home generada (html/nueva/index.html) y fix_paths de gen_total_opciones.py; los estilos van
en un <style> propio que sobrescribe el CSS compartido con peso de id (:is(.bq, #bq-x)).
No toca la Home, nueva-src, los CSS compartidos, main.js ni otras páginas de opciones.
Uso: python3 propuesta/nueva/portada-opciones/gen_bloques_opciones.py [1 2 3 4]  (sin argumentos: todas)"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOTAL = HERE / "gen_total_opciones.py"
_src = TOTAL.read_text(encoding="utf-8")
_cut = _src.index("\nARGS = sys.argv")
T = {"__file__": str(TOTAL), "__name__": "gen_total_defs"}
exec(compile(_src[:_cut], str(TOTAL), "exec"), T)  # solo definiciones: no escribe nada
ROOT, OUT, fix_paths = T["ROOT"], T["OUT"], T["fix_paths"]
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
P = ":is(.bq, #bq-x)"

# ============================================================================ color
HEX = {
    "white": "#FFFFFF", "brand-50": "#EDF2F7", "brand-100": "#D8E3ED", "brand-300": "#9FBAD3", "brand-600": "#294D6E",
    "brand-700": "#203E5A", "brand-800": "#183148", "brand-900": "#0F2133", "gray-600": "#52606D", "gray-700": "#3B4856",
    "gray-900": "#111C27", "gray-50": "#F4F6F8", "junior-600": "#C8202F", "junior-700": "#A5192A",
    # Propios de esta propuesta (declarados en la página):
    "azul-500": "#3B6FA0",    # azul vivo de la marca: el único azul de campo donde la cápsula marino llega a 3:1
    "caribe-600": "#1C7A78",  # verde Caribe: tercer tono, frío como la marca, sin club detrás
    "caribe-800": "#0D6361",
    "sel-300": "#FCD116", "sel-500": "#E0B400",
}


def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def cr(a, b):
    x, y = sorted((lum(HEX[a]), lum(HEX[b])))
    return (y + .05) / (x + .05)


# Campo: f fondo · fd tono oscuro (disco, etiqueta) con fdi encima · fi tinta · fm tinta secundaria · lk enlace
# · fl filete tonal · ft tesela tonal con fti encima · ring anillo de foco · cap: admite la cápsula marino
PAL = {
    "papel":    dict(f="white", fd="brand-600", fdi="white", fi="gray-900", fm="gray-700", lk="brand-700", fl="brand-100", ft="brand-100", fti="gray-900", ring="brand-600", cap=True),
    "azul":     dict(f="azul-500", fd="brand-600", fdi="white", fi="white", fm="white", lk="white", fl="brand-600", ft="brand-600", fti="white", ring="white", cap=True),
    "claro":    dict(f="brand-100", fd="brand-300", fdi="brand-900", fi="gray-900", fm="gray-700", lk="brand-700", fl="brand-300", ft="brand-300", fti="gray-900", ring="brand-600", cap=True),
    "medio":    dict(f="brand-300", fd="brand-600", fdi="white", fi="gray-900", fm="gray-900", lk="brand-900", fl="brand-600", ft="brand-600", fti="white", ring="brand-900", cap=True),
    "hondo":    dict(f="brand-800", fd="brand-900", fdi="white", fi="white", fm="brand-100", lk="white", fl="brand-700", ft="brand-700", fti="white", ring="white", cap=False),
    "rojo":     dict(f="junior-600", fd="junior-700", fdi="white", fi="white", fm="white", lk="white", fl="junior-700", ft="junior-700", fti="white", ring="white", cap=True),
    "amarillo": dict(f="sel-300", fd="sel-500", fdi="brand-900", fi="gray-900", fm="gray-900", lk="gray-900", fl="sel-500", ft="sel-500", fti="gray-900", ring="brand-900", cap=True),
    "niebla":   dict(f="brand-50", fd="brand-600", fdi="white", fi="gray-900", fm="gray-700", lk="brand-700", fl="brand-100", ft="brand-100", fti="gray-900", ring="brand-600", cap=True),
    "gris":     dict(f="gray-50", fd="brand-600", fdi="white", fi="gray-900", fm="gray-700", lk="brand-700", fl="brand-100", ft="brand-100", fti="gray-900", ring="brand-600", cap=True),
    "caribe":   dict(f="caribe-600", fd="caribe-800", fdi="white", fi="white", fm="white", lk="white", fl="caribe-800", ft="caribe-800", fti="white", ring="white", cap=True),
}


def contrast_table():
    """Pares que se usan de verdad; falla si alguno queda por debajo de AA (salvo el borde de la cápsula
    sobre el rojo, que es la combinación aprobada por el cliente y se documenta)."""
    rows = []
    for name, p in PAL.items():
        rows += [(name, "texto", p["fi"], p["f"], 4.5), (name, "texto secundario", p["fm"], p["f"], 4.5),
                 (name, "enlace", p["lk"], p["f"], 4.5), (name, "etiqueta", p["fdi"], p["fd"], 4.5),
                 (name, "tesela", p["fti"], p["ft"], 4.5), (name, "anillo de foco", p["ring"], p["f"], 3)]
        assert lum(HEX[p["fd"]]) < lum(HEX[p["f"]]), f"el disco de {name} no es más oscuro que el campo"
        if p["cap"]:
            rows += [(name, "cápsula contra el campo", "brand-900", p["f"], 3), (name, "icono del disco", p["fdi"], p["fd"], 3)]
    rows += [("todas", "texto de la cápsula", "white", "brand-900", 4.5), ("todas", "texto de la cápsula al pasar", "white", "brand-800", 4.5),
             ("tira", "fecha de Junior", "junior-700", "brand-50", 4.5), ("tira", "texto de la boleta", "gray-700", "brand-50", 4.5),
             ("fotos", "rótulo marino sobre foto", "white", "brand-900", 4.5)]
    out = []
    for name, what, a, b, need in rows:
        c = cr(a, b)
        ok = c >= need or (name == "rojo" and what == "cápsula contra el campo")
        assert ok, f"contraste {name} {what}: {a} sobre {b} = {c:.2f}"
        out.append((name, what, a, b, c, need))
    return out


def pal_decl(name):
    p = PAL[name]
    return (f"--f: var(--{p['f']}); --fd: var(--{p['fd']}); --fdi: var(--{p['fdi']}); --fi: var(--{p['fi']}); --fm: var(--{p['fm']}); "
            f"--lk: var(--{p['lk']}); --fl: var(--{p['fl']}); --ft: var(--{p['ft']}); --fti: var(--{p['fti']}); --ring: var(--{p['ring']});")


# ============================================================================ marcado
OPEN = {
    "news": '<div class="home__news" data-module="M2">',
    "band": '<div class="home__band" data-module="M3">',
    "poster": '<div class="pj__poster">',
    "split1": '<div class="layout-split">',
    "pgm": '<section class="section pgm"',
    "when": '<div class="pgm-when">',
    "how": '<div class="pgm-how">',
    "jf": '<section class="section jf"',
    "tabla": '<section class="rail-module"',
    "adl": '<aside class="ad-slot ad-slot--lateral"',
    "sh": '<section class="section sh"',
    "split2": '<div class="layout-split home-split">',
    "sel": '<section class="section sel"',
    "mkt": '<section class="section mkt"',
    "fc": '<section class="section tm tm--fc"',
    "pair": '<div class="tm-pair">',
    "eu": '<section class="section tm tm--eu"',
    "ex": '<section class="section tm tm--ex"',
}
HEAD = {"pgm": '<div class="pgm-head">', "jf": '<div class="jf-head">', "tabla": '<div class="rail-module__head">',
        "sh": '<div class="sh-head">', "sel": '<div class="section-head">', "mkt": '<div class="section-head">',
        "fc": '<div class="section-head">', "eu": '<div class="section-head">', "ex": '<div class="section-head">',
        "news": '<div class="section-head">'}
JUNIOR = {"band", "poster", "jf"}  # únicos módulos donde puede ir el rojo


def addc(s, opener, cls, start=0):
    i = s.index(opener, start)
    new = opener.replace('class="', f'class="{cls} ', 1)
    return s[:i] + new + s[i + len(opener):]


def field(s, key, pal, geo=""):
    if pal == "rojo":
        assert key in JUNIOR or key == "jf-head", f"rojo fuera de Junior: {key}"
    if pal == "amarillo":
        assert key in ("sel", "sel-head"), f"amarillo fuera de Selección: {key}"
    return addc(s, OPEN[key], f"bq-f bq-{pal}{' ' + geo if geo else ''}")


CARET = r'<svg class="icon[^"]*"[^>]*><use href="#i-caret-right"></use></svg>'
ARROW = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>'
CAPS = {  # enlace de la cabecera que pasa a ser la cápsula principal del módulo (mismo texto)
    "pgm": ("link-action", "videos.html#programas"), "sel": ("link-action", "seleccion.html"), "mkt": ("link-action", "mercado.html"),
    "fc": ("link-action", "noticias.html?tema=futbol-colombiano"), "eu": ("link-action", "noticias.html?tema=europa"),
    "ex": ("link-action", "noticias.html?tema=colombianos-exterior"), "sh": ("sh-more", "shorts.html"),
}


def capsule(s, key):
    cls, href = CAPS[key]
    pat = (rf'<a class="{cls}" href="{re.escape(href)}">([^<]+)(<span class="visually-hidden">[^<]*</span>)?{CARET}</a>')
    s, k = re.subn(pat, lambda m: f'<a class="btn btn--primary btn--end bq-cap" href="{href}">{m.group(1)}{m.group(2) or ""}{ARROW}</a>', s, count=1)
    assert k == 1, f"no encontré el enlace de {key}"
    return s


MARK = {"news": 'data-module="M2"', "pgm": 'data-module="M4"', "jf": 'data-module="M5"', "tabla": 'data-module="L1"',
        "sh": 'data-module="M6"', "sel": 'data-module="M7"', "mkt": 'data-module="L4"', "fc": 'data-module="T-fc"',
        "eu": 'data-module="T-eu"', "ex": 'data-module="T-ex"'}


def head(s, key, cls):
    return addc(s, HEAD[key], cls, s.index(MARK[key]))


# ============================================================================ CSS común
COMMON = '''
/* ===== Bloques de color: base común (Archivo/Inter 400/500, planos, sin sombras ni bordes de otro color) ===== */
:root { --azul-500: #3B6FA0; --caribe-600: #1C7A78; --caribe-800: #0D6361; --sel-300: #FCD116; --sel-500: #E0B400;
  --bleed: var(--page-margin); --fpy: var(--space-6); }
@media (min-width: 600px) { :root { --bleed: var(--page-margin-sm); } }
@media (min-width: 1024px) { :root { --bleed: max(var(--page-margin-lg), (100vw - var(--container)) / 2); --fpy: var(--space-8); } }
§ .site-main { overflow-x: clip; }

/* Campo: fondo plano, tinta y tonos derivados */
§ .bq-f { background: var(--f); color: var(--fi); }
PALS
§ .bq-f :where(h2, h3, h4, p, a, span, li, time, abbr, dd, dt, small):where(:not(.btn, .btn *, .visually-hidden, .pj *)) { color: inherit; }
§ .bq-f :focus-visible { outline-color: var(--ring); }
§ .bq-f :is(.sel-feat, .sel-li, .jf-li, .sh-card, .story-card):has(:focus-visible) { outline-color: var(--ring); }
§ .bq-flat { background: transparent; }

/* Cápsula principal: marino brand-900, texto blanco 500, disco de la flecha en el tono oscuro del campo */
§ .bq-f .btn { --b-bg: var(--brand-900); --b-fg: var(--white); --b-disc: var(--fd); --b-disc-fg: var(--fdi); color: var(--b-fg); }
§ .bq-f .btn:focus-visible { outline: var(--focus-width) solid var(--ring); outline-offset: 3px; }
@media (hover: hover) and (pointer: fine) { § .bq-f .btn:hover { --b-bg: var(--brand-800); --b-disc: var(--fd); --b-fg: var(--white); } }
§ .bq-f .btn:active { transform: scale(.97); }

/* Secundario: texto con chevron, subrayado solo al pasar */
§ .bq-f .link-action, § .tira .link-action, § .bq-f .sh-more { color: var(--lk, var(--brand-700)); text-decoration: none; font-weight: var(--fw-medium); }
§ .tira .link-action { --lk: var(--brand-700); }
§ :is(.bq-f, .tira) :is(.link-action, .sh-more) .icon { color: currentColor; }
§ :is(.bq-f, .tira) :is(.link-action, .sh-more):hover { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; text-decoration-color: currentColor; }

/* Cabeceras de módulo: sin filete; el aire y el color separan */
§ :is(.section-head, .rail-module__head, .pgm-head, .jf-head, .sh-head, .tira__head) { border-top: 0; padding-top: 0; }

/* Etiquetas: tono oscuro del campo; sobre foto, rótulo marino. Tiras irregulares solo en el hero y en el partido de Junior */
§ .bq-f :is(.pgm-tag, .jf-tag, .sel-tag, .sel-tag--sel, .tm-tag, .mkt-tag) { background: var(--fd); color: var(--fdi); }
§ :is(.pgm-tag--photo, .tm-tag--paper, .sel-next, .sh-dur) { background: var(--brand-900); color: var(--white); }
§ :is(.pgm-tag--photo, .tm-tag--paper, .sel-next, .sh-dur) * { color: inherit; }
§ :is(.pgm-strip, .jf-strip, .tm-strip, .sh-strip, .mkt-strip) { background: none; clip-path: none; rotate: 0deg; padding: 0; margin: 0; color: inherit; }
§ :is(.pgm-tape, .jf-tape, .sh-tape, .mkt-tape) { display: none; }
§ :is(.pgm-photo, .jf-photo) { rotate: 0deg; border: 0; background: var(--ft); }
§ :is(.jf-st, .sel-st-c) { border: 0; }
§ .media__img, § .story-card:hover .media__img { filter: none; }

/* Tira de partidos: boletas planas brand-50, sin troquel, sombra ni filete */
§ .tira__card { background: var(--brand-50); border: 0; box-shadow: none; -webkit-mask: none; mask: none; rotate: 0deg; }
§ .tira__item.is-junior .tira__card { border: 0; }
§ .tira__item.is-junior :is(.tira__when, .tira__state) { color: var(--junior-700); }

/* M2 · Noticias */
§ .bq-f .topic { color: var(--fi); }
§ .bq-f .meta { color: var(--fm); }
§ .bq-f .media--crest { background: var(--ft); }
§ .bq-f :is(.icon-btn, .sh-arrow) { background: var(--ft); color: var(--fti); }
§ .bq-f .rail__track { margin-inline: calc(-1 * var(--fpx, var(--bleed))); padding-inline: var(--fpx, var(--bleed)); scroll-padding-inline: var(--fpx, var(--bleed)); }

/* M3 · El partido de Junior (intacto) y su patrocinio en el tono del campo */
§ .pj a:focus-visible { outline-color: var(--white); }
§ .pj__facts, § .pj__facts li + li { border-color: var(--junior-700); }
§ .bq-rojo .pj-sp__label, § .bq-rojo .pj-sp__frame, § .bq-rojo .pj-sp__frame * { color: var(--white); }
§ .bq-rojo .pj-sp__frame { background: var(--junior-700); border: 0; }
§ .bq-rojo .pj-sp__frame:focus-visible { outline-color: var(--white); }
§ .bq-papel .pj-sp__frame { background: var(--brand-100); border: 0; }

/* M4 · Programa */
§ .bq-f .pgm-h { color: inherit; }
§ .bq-f :is(.pgm-rd, .pgm-ad, .pgm-adur, .pgm-wd, .pgm-note) { color: var(--fm); }
§ .bq-f :is(.pgm-rundown, .pgm-row, .pgm-alist, .pgm-alist li) { border-color: var(--fl); }
§ .pgm-dot { border: 0; border-radius: 50%; background: transparent; }
§ .bq-f .pgm-dot { color: var(--fm); }
§ .bq-f .pgm-dot.is-on { background: var(--brand-900); color: var(--white); }
§ .bq-f .pgm-next { background: var(--ft); border: 0; color: var(--fti); }
§ .bq-f .pgm-next * { color: inherit; }
§ .bq-f .pgm-w { border: 0; background: var(--ft); color: var(--fti); }
§ .bq-f .pgm-w * { color: inherit; }
§ .bq-f .pgm-w:hover { background: var(--brand-900); color: var(--white); }
§ .pgm-wi { background: var(--brand-900); color: var(--white); }
§ .bq-f .pgm-alink:hover .pgm-at { color: inherit; }

/* M5 · Junior FC: el campo es el módulo; el bloque interior se funde */
§ .jf-block { background: transparent; padding: 0; color: inherit; }
§ .bq-f :is(.jf-dek, .jf-lm, .jf-topic, .jf-vsx, .jf-nm, .jf-note) { color: var(--fm); }
§ .bq-f :is(.jf-list, .jf-li) { border-color: var(--fl); }
§ .jf-feat:hover .jf-ft a { text-decoration-color: currentColor; }
§ .bq-f .jf-next { padding: var(--space-3) 0 0; background: transparent; border-top: 1px solid var(--fl); color: inherit; }
@media (max-width: 599px) { § .jf-st--a { left: var(--space-1); } }
§ .bq-f .jf-nl { position: static; justify-self: start; border: 0; background: var(--fd); color: var(--fdi); }
§ :is(.jf-vid, .sel-vid, .tm-play) { background: var(--brand-900); color: var(--white); }

/* L1 · Tabla y publicidad: papel con filetes tonales */
§ .standings :is(th, td) { border-bottom-color: var(--brand-100); }
§ .ad-slot__frame { border: 0; background: var(--brand-50); color: var(--gray-700); }
§ .ad-slot__cta { color: var(--brand-700); }

/* M6 · Shorts: el título sale de la foto y va sobre el campo (sin velo degradado) */
§ .sh-card { gap: 12px; overflow: visible; }
§ .sh-card > * { grid-area: auto; }
§ .sh-shade { display: none; }
§ .sh-t { padding: 0; color: inherit; font-size: var(--fs-title-sm); }
§ .sh-dur { rotate: 0deg; }
§ .sh-seg, § .sh-seg.is-jr { background: var(--fl); }
§ .sh-seg.is-on, § .sh-seg.is-jr.is-on { background: var(--fi); }
§ .bq-f .sh-total, § .bq-f .sh-note { color: var(--fm); }

/* M7 · Selección: foto arriba y titular sobre el campo (sin velo degradado) */
§ .sel-panel { border-top: 0; }
§ .sel-feat { position: relative; display: grid; gap: 0; min-height: 0; overflow: visible; }
§ .sel-feat > * { grid-area: auto; }
§ .sel-feat .sel-photo { position: relative; inset: auto; aspect-ratio: 16 / 9; }
§ .sel-shade { display: none; }
§ .sel-fb { padding: var(--space-3) 0 var(--space-2); color: inherit; }
§ .sel-next { position: absolute; top: 0; left: 0; margin: var(--space-2); rotate: -2deg; }
§ .sel-list { background: transparent; }
§ .bq-f .sel-li { padding-inline: 0; border-color: var(--fl); }
§ .bq-f :is(.sel-meta, .sel-fm) { color: var(--fm); }
@media (min-width: 600px) { § .sel-li + .sel-li { padding-left: var(--space-3); } § .sel-fb { padding: var(--space-3) 0 var(--space-2); } }

/* L4 · Mercado: nombres en texto (sin tira), estado en barra plana, todo en la tinta del campo */
§ .mkt-panel { background: transparent; }
§ .mkt .mkt-t { padding: 0; margin: 0; background: none; clip-path: none; rotate: 0deg; color: inherit; filter: none; font-size: var(--fs-title-sm); }
§ .mkt .mkt-slip:nth-child(even) .mkt-t { rotate: 0deg; }
§ .mkt .mkt-t:hover { text-decoration: underline; text-underline-offset: 4px; filter: none; }
§ :is(.mkt-sto, .mkt-std) { box-shadow: none; }
§ .bq-f .mkt-slip { border-color: var(--fl); }
§ .bq-f :is(.mkt-kind--in, .mkt-kind--other, .mkt-jr, .mkt-arr, .mkt-date .icon, .mkt-st, .mkt-top, .mkt-r, .mkt-note) { color: var(--fi); }
§ .mkt-dot { background: var(--fl) !important; }
§ .mkt-dot::after { background: var(--fi); }

/* T1 a T3 · Temas */
§ .bq-f :is(.tm-dek, .tm-cd, .tm-meta, .tm-place) { color: var(--fm); }
§ .tm-cards { border-top: 0; }
§ .bq-f :is(.tm-row, .tm-sl) { border-color: var(--fl); }
§ .bq-f :is(.tm-cv--vid, .tm-thumb--vid) { background: var(--ft); }

§ .home > .tm-note { margin-top: var(--space-3); }

/* Nota de la opción (al pie de la página) */
.bq-note { margin-top: var(--space-8); padding: var(--space-4) 0 0; display: grid; gap: var(--space-2); max-width: 72ch; color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.5; }
.bq-note h2 { margin: 0; font-size: var(--fs-title-md); font-weight: var(--fw-medium); color: var(--gray-900); }
.bq-note p { margin: 0; }
.bq-note nav { display: flex; flex-wrap: wrap; gap: 0 var(--space-3); }
.bq-note a { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); color: var(--brand-700); font-weight: var(--fw-medium); text-decoration: none; }
.bq-note a:hover { text-decoration: underline; text-underline-offset: 4px; }
.bq-note a[aria-current] { color: var(--gray-900); }
.bq-note .icon { width: 16px; height: 16px; }
'''

# Geometría compartida: banda a sangre y panel
GEO = '''
§ .bq-band { margin-inline: calc(-1 * var(--bleed)); padding: var(--fpy) var(--bleed); --fpx: var(--bleed); }
'''


# ============================================================================ opciones
def opt1(s):
    s = field(s, "news", "azul", "bq-pan")
    s = field(s, "band", "rojo", "bq-pan")
    s = field(s, "poster", "rojo")
    s = field(s, "pgm", "azul", "bq-pan")
    s = field(s, "jf", "rojo", "bq-pan")
    s = field(s, "tabla", "papel")
    s = field(s, "sh", "papel")
    s = field(s, "sel", "amarillo", "bq-pan")
    s = field(s, "mkt", "caribe", "bq-pan")
    s = field(s, "fc", "claro", "bq-pan")
    s = field(s, "eu", "azul", "bq-pan")
    s = field(s, "ex", "medio", "bq-pan")
    for k in ("pgm", "sel", "mkt", "fc", "eu", "ex", "sh"):
        s = capsule(s, k)
    return s


CSS1 = '''
/* ===== 1 · Un color por tema: paneles planos a la medida de la retícula, papel entre ellos =====
   Móvil y tableta: cada panel sangra hasta los bordes. Escritorio: panel del ancho de su columna,
   esquinas rectas, 64 arriba y abajo, 48 a los lados (24 en la columna lateral de 300). */
§ .bq-pan { margin-inline: calc(-1 * var(--bleed)); padding: var(--fpy) var(--bleed); --fpx: var(--bleed); }
@media (min-width: 1024px) {
  § .bq-pan { margin-inline: 0; padding: var(--fpy) var(--space-6); --fpx: var(--space-6); }
  § .layout-split__rail .bq-pan { padding: var(--space-5) var(--space-3); --fpx: var(--space-3); }
  § .tm-pair { column-gap: var(--grid-gap-lg); }
  § .home-split .sel { padding-bottom: var(--space-5); }
}
§ .home__news { margin-top: var(--space-6); }
'''


def opt2(s):
    s = field(s, "news", "claro", "bq-band")
    s = field(s, "band", "rojo", "bq-band")
    s = field(s, "poster", "rojo")
    s = field(s, "split1", "azul", "bq-band")
    s = field(s, "pgm", "azul", "bq-flat")
    s = field(s, "jf", "medio", "bq-pan")
    s = field(s, "tabla", "papel", "bq-pan")
    s = field(s, "adl", "papel", "bq-pan")
    s = field(s, "sh", "hondo", "bq-band")
    s = field(s, "split2", "claro", "bq-band")
    s = field(s, "sel", "amarillo", "bq-pan")
    s = field(s, "mkt", "azul", "bq-pan")
    s = field(s, "fc", "medio", "bq-band")
    s = field(s, "pair", "azul", "bq-band")
    s = field(s, "eu", "azul", "bq-flat")
    s = field(s, "ex", "azul", "bq-flat")
    for k in ("pgm", "sel", "mkt", "fc", "eu", "ex"):
        s = capsule(s, k)
    return s


CSS2 = GEO + '''
/* ===== 2 · Ritmo azul con una nota roja: bandas a sangre, una detrás de otra, sin papel entre ellas =====
   Claro, rojo, vivo, hondo, claro, medio, vivo. Dentro de las bandas de dos columnas, paneles de otro
   tono (Junior FC en medio, Selección en amarillo, Mercado en vivo, tabla y publicidad en papel). */
§ :is(.home__band, .layout-split, .sh, .tm--fc, .tm-pair) { margin-top: 0; }
§ .home__news { margin-top: var(--space-6); }
§ .bq-flat { margin-top: 0; }
§ .tm-pair .tm--ex { margin-top: var(--space-6); }
§ .bq-pan { padding: var(--space-4) var(--space-3); --fpx: var(--space-3); }
§ .layout-split__main > .jf { margin-top: var(--space-6); }
§ .ad-slot.bq-pan { width: 100%; max-width: 348px; }
§ .ad-slot.bq-pan .ad-slot__frame { width: 100%; }
@media (min-width: 1024px) {
  § .bq-pan { padding: var(--space-5); --fpx: var(--space-5); }
  § .layout-split__rail .bq-pan { padding: var(--space-3); --fpx: var(--space-3); }
  § .layout-split__main > .jf { margin-top: var(--space-8); }
  § .tm-pair .tm--ex { margin-top: 0; }
  § .ad-slot.bq-pan { max-width: none; }
}
§ .home > .tm-note { margin-top: var(--space-3); }
'''


def opt3(s):
    s = field(s, "news", "papel")
    s = field(s, "band", "papel")
    s = field(s, "poster", "rojo", "bq-tile")
    s = field(s, "pgm", "papel")
    s = field(s, "when", "azul", "bq-tile")
    s = field(s, "how", "claro", "bq-tile")
    s = field(s, "jf", "rojo", "bq-pan")
    s = field(s, "tabla", "papel")
    s = field(s, "sh", "papel")
    s = field(s, "sel", "amarillo", "bq-pan")
    s = field(s, "mkt", "caribe", "bq-pan")
    s = field(s, "fc", "papel")
    s = field(s, "eu", "medio", "bq-pan")
    s = field(s, "ex", "claro", "bq-pan")
    # Bento: noticias en teselas que alternan claro y vivo; Fútbol colombiano, principal en vivo y fichas en claro
    a = s.index(MARK["news"])
    b = s.index("</section>", a)
    news = s[a:b]
    k = [0]

    def tile(m):
        pal = ("claro", "azul", "claro", "medio")[k[0] % 4]
        k[0] += 1
        return f'<article class="bq-f bq-{pal} bq-tile story-card'
    news = re.sub(r'<article class="story-card', tile, news)
    s = s[:a] + news + s[b:]
    s = addc(s, '<article class="tm-it tm-lead">', "bq-f bq-azul bq-tile")
    s = s.replace('<li class="tm-it tm-card">', '<li class="bq-f bq-claro bq-tile tm-it tm-card">')
    for key in ("pgm", "sel", "mkt", "fc", "eu", "ex", "sh"):
        s = capsule(s, key)
    return s


# ---------------------------------------------------------------- variantes sobrias de la 3 (3a, 3b, 3c)
VAR3 = {
    "3a": dict(name="Menos paneles de color", news=["niebla"], pgm=("medio", "bq-pan"), when=None, how=None, jf="rojo", sel="amarillo",
               mkt="gris", eu="niebla", ex="niebla", lead="niebla", cards="niebla", full={"rojo", "amarillo", "medio"},
               logic="El papel manda. Solo cuatro paneles de color pleno en toda la Home: el partido de Junior y Junior FC en su rojo, "
                     "la Selección en su amarillo y el programa en azul medio de marca (brand-300). El resto son paneles redondeados "
                     "de papel o gris muy claro (brand-50 y gray-50 sólidos); las teselas de noticias y temas van todas en el mismo tono "
                     "claro. Fuera el azul vivo y el verde Caribe: solo colores de los tokens."),
    "3b": dict(name="Casi todo claro", news=["claro", "niebla", "medio", "niebla"], pgm=("papel", ""), when="claro", how="niebla",
               jf="niebla", sel="amarillo", mkt="niebla", eu="niebla", ex="niebla", lead="claro", cards="niebla", full={"rojo", "amarillo"},
               logic="Paneles redondeados en papel o brand-50. Un solo panel protagonista de color pleno por pantalla de scroll: "
                     "el partido de Junior (rojo) y la Selección (amarillo). Las teselas son azules de marca de claro a medio, de un "
                     "solo color; Junior FC pasa a claro y conserva el rojo solo en su etiqueta. El resto del color está en la "
                     "cápsula marino, la tira del titular y las etiquetas."),
    "3c": dict(name="Solo acentos", news=["gris"], pgm=("papel", ""), when="niebla", how="gris", jf="gris", sel="amarillo",
               mkt="niebla", eu="gris", ex="gris", lead="niebla", cards="gris", full={"rojo", "amarillo"},
               logic="Home blanca. Los paneles redondeados se dibujan solo con campos sólidos muy claros (brand-50 y gray-50); el "
                     "color pleno queda para el partido de Junior (rojo) y la Selección (amarillo). La cápsula marino es el único "
                     "elemento de color que se repite; el azul de marca aparece en los títulos, los iconos, la tira del hero y el pie."),
}


def opt3v(s, v):
    M = VAR3[v]
    s = field(s, "news", "papel")
    s = field(s, "band", "papel")
    s = field(s, "poster", "rojo", "bq-tile")
    s = field(s, "pgm", M["pgm"][0], M["pgm"][1])
    if M["when"]:
        s = field(s, "when", M["when"], "bq-tile")
        s = field(s, "how", M["how"], "bq-tile")
    s = field(s, "jf", M["jf"], "bq-pan")
    s = field(s, "tabla", "papel")
    s = field(s, "sh", "papel")
    s = field(s, "sel", M["sel"], "bq-pan")
    s = field(s, "mkt", M["mkt"], "bq-pan")
    s = field(s, "fc", "papel")
    s = field(s, "eu", M["eu"], "bq-pan")
    s = field(s, "ex", M["ex"], "bq-pan")
    a = s.index(MARK["news"])
    b = s.index("</section>", a)
    news = s[a:b]
    k = [0]

    def tile(m):
        pal = M["news"][k[0] % len(M["news"])]
        k[0] += 1
        return f'<article class="bq-f bq-{pal} bq-tile story-card'
    news = re.sub(r'<article class="story-card', tile, news)
    s = s[:a] + news + s[b:]
    s = addc(s, '<article class="tm-it tm-lead">', f'bq-f bq-{M["lead"]} bq-tile')
    s = s.replace('<li class="tm-it tm-card">', f'<li class="bq-f bq-{M["cards"]} bq-tile tm-it tm-card">')
    for key in ("pgm", "sel", "mkt", "fc", "eu", "ex", "sh"):
        s = capsule(s, key)
    return s


CSS3V = '''
/* ===== Variantes sobrias de la 3: menos color, más jerarquía tipográfica =====
   Al quitar color, los títulos de módulo suben a Archivo 500 al 75 % (como el titular del hero) y la
   tabla, los temas y el programa ganan aire con la misma retícula. */
§ :is(.section-head__title, .pgm-h2, .jf-h2, .sh-h2) { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%;
  font-size: clamp(2rem, 1.5rem + 1.6vw, 2.75rem); line-height: 1; letter-spacing: -.02em; }
§ .rail-module__title { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 2rem; line-height: 1; letter-spacing: -.02em; }
§ :is(.layout-split__rail, .tm-pair) .section-head__title { font-size: 2rem; }
§ :is(.section-head, .pgm-head, .jf-head, .sh-head) { margin-bottom: var(--space-4); }
§ .bq-tile.bq-gris .media--crest, § .bq-tile.bq-niebla .media--crest { background: var(--ft); }
'''
CSS3V_B = '''
/* 3b: Junior FC en claro conserva el rojo solo en su etiqueta */
§ .jf .jf-tag { background: var(--junior-600); color: var(--white); }
'''
CSS3V_C = '''
/* 3c: el azul de marca pasa a la tipografía y los iconos */
§ .jf .jf-tag { background: var(--junior-600); color: var(--white); }
§ :is(.section-head__title, .pgm-h2, .jf-h2, .sh-h2, .rail-module__title) { color: var(--brand-700); }
§ :is(.link-action, .sh-more, .tm-place, .mkt-arr, .mkt-date) .icon { color: var(--brand-600); }
§ .bq-f .topic { color: var(--brand-700); }
'''


CSS3 = '''
/* ===== 3 · Alterna claro y pleno: papel, paneles flotantes y teselas bento =====
   Radio grande y margen de página alrededor: los paneles flotan como la barra. Radio 24 en móvil, 32
   desde tableta; teselas 24. Ningún panel toca el borde de la pantalla. */
§ .bq-pan { border-radius: 24px; padding: var(--space-5) var(--space-3); --fpx: var(--space-3); }
§ .bq-tile { border-radius: 24px; }
§ .tira__card { border-radius: 16px; }
§ :is(.sh-photo, .jf-photo, .sel-photo, .tm-lead-img, .tm-img, .tm-thumb, .pgm-photo) { border-radius: 16px; overflow: hidden; }
§ .sh-photo img { border-radius: 16px; }
@media (min-width: 600px) { § .bq-pan { border-radius: 32px; padding: var(--space-6) var(--space-5); --fpx: var(--space-5); } }
@media (min-width: 1024px) {
  § .bq-pan { padding: var(--space-6); --fpx: var(--space-6); }
  § .layout-split__rail .bq-pan { padding: var(--space-5) var(--space-3); --fpx: var(--space-3); }
}
§ .home__news { margin-top: var(--space-6); }
/* Noticias: teselas de cuerpo de color, foto arriba recortada por el radio */
§ .news-rail__item { display: grid; }
§ .story-card.bq-tile { overflow: hidden; gap: 0; }
§ .story-card.bq-tile .story-card__body { padding: var(--space-2) 20px 20px; }
§ .story-card.bq-tile .media--crest { background: var(--ft); }
/* El partido de Junior: el póster es una tesela roja y el patrocinio otra, en claro */
§ .pj__poster { border-radius: 32px; overflow: hidden; }
§ .pj-sp__frame { border-radius: 24px; }
@media (max-width: 1023px) { § .pj__poster { border-radius: 24px; } § .pj__st-jr { bottom: 12px; } }
/* Programa: dos teselas, cuándo (vivo) y cómo (claro) */
§ .pgm-grid { gap: var(--space-2); }
§ :is(.pgm-when, .pgm-how).bq-tile { padding: var(--space-4) var(--space-3); }
@media (min-width: 900px) { § .pgm-grid { gap: var(--space-2); } § :is(.pgm-when, .pgm-how).bq-tile { padding: var(--space-5) var(--space-4); } }
§ .pgm-photo { margin-bottom: var(--space-1); }
§ .pgm-next { border-radius: 16px; }
§ .pgm-w { border-radius: 16px; }
/* Fútbol colombiano: principal en tesela viva con la foto dentro; fichas en claro */
§ .tm-lead.bq-tile { padding: var(--space-2); gap: var(--space-3); }
§ .tm-lead.bq-tile .tm-lb { padding: 0 var(--space-2) var(--space-2); }
§ .tm-card.bq-tile { padding: var(--space-1) var(--space-1) var(--space-3); }
§ .tm-card.bq-tile > :not(.tm-cv) { padding-inline: var(--space-2); }
§ .tm-cards { gap: var(--space-2); padding-top: var(--space-2); }
@media (min-width: 1024px) {
  § .tm-lead.bq-tile { padding: var(--space-3); }
  § .tm-lead.bq-tile .tm-lb { padding: 0 var(--space-3) 0 0; }
  § .tm-cards { column-gap: var(--space-2); }
  § .tm-pair { column-gap: var(--grid-gap-lg); }
}
@media (max-width: 1023px) { § .tm-pair .tm--ex { margin-top: var(--space-3); } }
§ .ad-slot__frame { border-radius: 24px; }
'''


def opt4(s):
    s = s.replace(OPEN["news"], OPEN["news"] + '\n    <div class="section-head"><h2 class="section-head__title" id="bq-news-t">Noticias del día</h2></div>', 1)
    for k in ("news", "pgm", "jf", "tabla", "sh", "sel", "mkt", "fc", "eu", "ex"):
        if k != "news":
            s = field(s, k, "papel")
    s = field(s, "news", "papel")
    s = field(s, "band", "rojo", "bq-band")
    s = field(s, "poster", "rojo")
    cart = {"news": "azul", "pgm": "claro", "jf": "rojo", "tabla": "medio", "sh": "azul", "sel": "amarillo",
            "mkt": "caribe", "fc": "claro", "eu": "azul", "ex": "medio"}
    for k, pal in cart.items():
        if pal == "rojo":
            assert k == "jf"
        if pal == "amarillo":
            assert k == "sel"
        s = head(s, k, f"bq-f bq-{pal} bq-cartel")
    # La publicidad lateral pasa dentro del módulo de la tabla: tabla a la izquierda y pieza a la derecha
    a = s.index('<!-- L3 · Publicidad B')
    b = s.index("</aside>", a) + len("</aside>")
    ad = s[a:b]
    s = s[:a] + s[b:]
    i = s.index(MARK["tabla"])
    j = s.index("</section>", i)
    s = s[:j] + ad + "\n      " + s[j:]
    for k in ("pgm", "sel", "mkt", "fc", "eu", "ex", "sh"):
        s = capsule(s, k)
    return s


CSS4 = GEO + '''
/* ===== 4 · Cartel por módulo: cada módulo abre con un cartel a sangre y el contenido va en papel =====
   Cartel: Archivo 500 al 75 % de anchura (como el titular del hero), 48 a 96 px, cápsula abajo a la
   derecha. Las columnas laterales se despliegan a todo el ancho para que cada cartel sea de pantalla
   ancha; la tabla queda a la izquierda y la publicidad a la derecha. */
§ .bq-cartel { margin: 0 calc(-1 * var(--bleed)) var(--space-4); padding: var(--space-6) var(--bleed) var(--space-4); --fpx: var(--bleed);
  display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: var(--space-3); }
§ .bq-cartel :is(h2) { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%;
  font-size: clamp(3rem, 1.7rem + 5.2vw, 6rem); line-height: .94; letter-spacing: -.02em; padding: 0; max-width: 12em; text-wrap: balance; }
§ .bq-cartel .sh-tools { gap: var(--space-2); }
@media (min-width: 1024px) { § .bq-cartel { padding: var(--space-8) var(--bleed) var(--space-5); margin-bottom: var(--space-5); } }
§ .home__news { margin-top: var(--space-6); }
§ .news-rail .rail__controls { justify-self: end; }
§ .home__band { padding-block: var(--space-6); }
@media (min-width: 1024px) {
  § .layout-split { display: block; }
  § .layout-split__rail { margin-top: var(--section-gap-lg); }
  § .rail-module { display: grid; grid-template-columns: minmax(0, 1fr) var(--rail-width); column-gap: var(--space-6); align-items: start; }
  § .rail-module > .rail-module__head { grid-column: 1 / -1; }
  § .rail-module > :not(.rail-module__head, .ad-slot) { grid-column: 1; }
  § .rail-module > .ad-slot { grid-column: 2; grid-row: 2 / span 3; margin: 0; }
  § .standings-scroll { max-height: 520px; }
  § .home-split .layout-split__rail { margin-top: var(--section-gap-lg); }
  § .home-split .sel-feat { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); column-gap: var(--space-5); align-items: center; }
  § .home-split .sel-fb { padding: 0; }
  § .home-split .mkt .mkt-list { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--space-5); }
  § .home-split .mkt-slip:last-child { border-bottom: 1px solid var(--fl); }
  § .tm-pair { display: block; }
  § .tm-pair .tm--ex { margin-top: var(--section-gap-lg); }
  § .tm-sl { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); column-gap: var(--space-5); align-items: center; }
  § .tm-rows { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--space-5); }
  § .tm-row { border-bottom: 0; }
}
'''

OPTS = {
    1: ("Un color por tema", opt1, CSS1,
        "Cada módulo es un campo plano del color de su tema: rojo Junior en sus dos módulos, amarillo en la Selección, "
        "el azul vivo de la marca (#3B6FA0) en las noticias, el programa y Europa, verde Caribe (#1C7A78) en el Mercado, "
        "que es de todos los clubes y no debe parecer de ninguno, y azules claro y medio en los demás temas. "
        "Paneles a la medida de la retícula con franjas de papel entre ellos para respirar."),
    2: ("Ritmo azul con una nota roja", opt2, CSS2,
        "La Home es una sucesión de bandas a sangre en azules planos (claro, vivo, hondo, medio) que marcan el compás; "
        "el único campo rojo es el partido de Junior y el único amarillo la Selección, así que esas dos notas son lo "
        "primero que se ve. Junior FC pasa a azul medio para que el rojo no se diluya."),
    3: ("Alterna claro y pleno", opt3, CSS3,
        "Papel blanco y paneles flotantes de esquinas grandes que se alternan: un módulo de papel, uno pleno. "
        "Dentro, teselas tipo bento de colores planos (noticias, programa y Fútbol colombiano). Es la versión que más "
        "se parece a la barra flotante: nada toca el borde de la pantalla."),
    4: ("Cartel por módulo", opt4, CSS4,
        "Cada módulo abre con un cartel a sangre de su color, titular grande en Archivo y la cápsula; el contenido "
        "va debajo, sobre papel. El color anuncia y el papel se lee. Las columnas laterales se despliegan a todo el "
        "ancho para que cada cartel sea de pantalla ancha."),
}
HERO_NOTE = ("El hero aprobado conserva su botón: sobre la sala marino una cápsula marino tendría contraste 1:1. "
             "Las tiras irregulares quedan solo en la palabra del hero y en «se acerca» del partido de Junior.")


def note(n):
    name, _, _, logic = OPTS[n]
    nav = "".join(
        (f'<a href="bloques-{k}.html" aria-current="page">{k}. {OPTS[k][0]}</a>' if k == n else
         f'<a href="bloques-{k}.html">{k}. {OPTS[k][0]}<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-caret-right"></use></svg></a>')
        for k in OPTS)
    return (f'\n  <section class="bq-note" aria-labelledby="bq-note-t"><h2 id="bq-note-t">Bloques de color, opción {n} de 4: {name}</h2>'
            f'<p>{logic}</p><p>{HERO_NOTE}</p><nav aria-label="Opciones de bloques de color">{nav}</nav></section>\n')


def note3v(v):
    M = VAR3[v]
    links = [("3", "3. Alterna claro y pleno (original)")] + [(k, f"{k}. {VAR3[k]['name']}") for k in VAR3]
    nav = "".join(
        (f'<a href="bloques-{k}.html" aria-current="page">{t}</a>' if k == v else
         f'<a href="bloques-{k}.html">{t}<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-caret-right"></use></svg></a>')
        for k, t in links)
    return (f'\n  <section class="bq-note" aria-labelledby="bq-note-t"><h2 id="bq-note-t">Alterna claro y pleno, variante {v}: {M["name"]}</h2>'
            f'<p>{M["logic"]}</p><p>{HERO_NOTE}</p><nav aria-label="Variantes de la opción 3">{nav}</nav></section>\n')


TOKENS = set(re.findall(r"--([a-z0-9-]+)\s*:", (ROOT / "assets" / "css" / "tokens.css").read_text(encoding="utf-8")))
OWN_VARS = {"f", "fd", "fdi", "fi", "fm", "lk", "fl", "ft", "fti", "ring", "bleed", "fpy", "fpx", "sel-300", "sel-500",
            "b-bg", "b-fg", "b-disc", "b-disc-fg"}


def check_tokens(name, css):
    """Variantes: ningún color fuera de los tokens (el amarillo de Selección es el de pages.css, #FCD116 / #E0B400)."""
    for bad in ("azul-500", "caribe", "#3B6FA0", "#1C7A78", "#0D6361"):
        assert bad not in css, f"color fuera de tokens ({bad}) en {name}"
    for h in re.findall(r"#[0-9A-Fa-f]{3,8}\b", css):
        assert h.upper() in ("#FCD116", "#E0B400"), f"color fuera de tokens {h} en {name}"
    for v in re.findall(r"var\(--([a-z0-9-]+)", css):
        assert v in TOKENS or v in OWN_VARS, f"variable fuera de tokens --{v} en {name}"
    for f in ("rgb(", "hsl(", "rgba(", "hsla(", "oklch(", "color-mix"):
        assert f not in css, f"color literal {f} en {name}"


# ============================================================================ comprobaciones
def rules(css):
    return re.findall(r"([^{}]+)\{([^{}]*)\}", css)


def check(n, page, body, css):
    name = f"bloques-{n}"
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"guion largo en {name}"
    assert not re.search(r"[—–]", css), f"guion largo en el CSS de {name}"
    for bad in ("<b>", "<b ", "<strong", "<em", "<i>", "<i "):
        assert bad not in body, f"«{bad}» en {name}"
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "fw-bold", "fw-black", "fw-semibold", "gradient(", "blur(",
                "backdrop-filter", "drop-shadow", "text-shadow", "@keyframes", "mix-blend"):
        assert bad not in low, f"«{bad}» en el CSS de {name}"
    for sel, decl in rules(css):
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight":
                assert v in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"), f"peso {v} en {name}: {sel.strip()}"
            if prop == "box-shadow":
                assert v == "none", f"sombra en {name}: {sel.strip()}"
            if prop == "filter":
                assert v == "none", f"filtro en {name}: {sel.strip()}"
            if prop.startswith("border") and prop not in ("border-radius",):
                assert v in ("0", "none", "var(--brand-100)") or "var(--fl)" in v or (v == "var(--junior-700)" and ".pj" in sel), f"borde de otro color en {name}: {sel.strip()} {prop}: {v}"
            if prop.startswith("outline"):
                assert "focus" in sel, f"contorno fuera del foco en {name}: {sel.strip()}"
            if prop in ("background", "background-color", "--b-bg", "--b-disc"):
                assert "white" not in v and "#fff" not in v.lower(), f"relleno blanco en {name}: {sel.strip()} {prop}"
            if prop == "--b-bg":
                assert v in ("var(--brand-900)", "var(--brand-800)"), f"cápsula que no es marino en {name}: {v}"
            if "rgba(" in v or "color-mix" in v:
                raise AssertionError(f"transparencia en {name}: {sel.strip()}")
            if "--junior-" in v:
                assert any(x in sel for x in (".pj", ".jf", "is-junior", ".bq-rojo")), f"rojo fuera de Junior en {name}: {sel.strip()}"
            if ("--sel-" in v) and not prop.startswith("--"):
                assert ".bq-amarillo" in sel or ".sel" in sel, f"amarillo fuera de Selección en {name}: {sel.strip()}"
            if prop == "transition":
                raise AssertionError(f"transición propia en {name}: {sel.strip()}")
    # Paletas: el rojo y el amarillo solo en sus módulos (comprobado sobre el marcado final)
    for m in re.finditer(r'class="([^"]*bq-rojo[^"]*)"', body):
        assert any(x in m.group(1) for x in ("home__band", "pj__poster", "jf", "jf-head")), f"campo rojo fuera de Junior en {name}: {m.group(1)}"
    for m in re.finditer(r'class="([^"]*bq-amarillo[^"]*)"', body):
        assert "sel" in m.group(1) or "section-head" in m.group(1), f"campo amarillo fuera de Selección en {name}: {m.group(1)}"
    # Cápsula solo en campos que la admiten
    for pal in (p for p, d in PAL.items() if not d["cap"]):
        for m in re.finditer(rf'<(section|div)[^>]*class="[^"]*bq-{pal}[^"]*"', body):
            seg = body[m.start():body.index(f"</{m.group(1)}>", m.start())]
            assert "bq-cap" not in seg and 'class="btn' not in seg, f"cápsula sobre campo {pal} en {name}"
    # Fotos: cada una una vez (junior-bicampeon: cartel del hero y decoración del partido de Junior, repite=True en la Home)
    main = page[page.index('<h1 class="visually-hidden">'):page.index("</main>")]
    seen = {}
    for src in re.findall(r'<img[^>]+src="([^"]+)"', main):
        nm = src.rsplit("/", 1)[-1]
        if nm.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[nm] = seen.get(nm, 0) + 1
    for nm, c in seen.items():
        assert c == 1 or (nm == "junior-bicampeon.webp" and c == 2), f"la foto {nm} sale {c} veces en {name}"
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        assert f'id="i-{nm}"' in page, f"icono {nm} sin símbolo en {name}"
    for hook in ("data-hero-player", 'data-module="M2"', 'data-module="M3"', 'data-module="M4"', 'data-module="M5"', 'data-module="M6"',
                 'data-module="M7"', 'data-module="L1"', 'data-module="L4"', 'data-module="T-fc"', 'data-module="T-eu"', 'data-module="T-ex"',
                 "data-tira", "data-rail", "data-sh", "site-footer", "Ver la crónica", "Ver la previa"):
        assert hook in page, f"falta {hook} en {name}"
    assert page.count('class="btn btn--primary btn--end bq-cap"') >= 6, f"faltan cápsulas en {name}"


# ============================================================================ salida
ARGS = sys.argv[1:]
ONLY = {int(a) for a in ARGS if a.isdigit()}
ONLY_V = [a for a in ARGS if a in VAR3]
if not ONLY and not ONLY_V:
    ONLY = set(OPTS)
TABLE = contrast_table()
m0 = SRC.index('<h1 class="visually-hidden">')
mend = SRC.index("</main>")
assert "bq-f" not in SRC
for n in sorted(ONLY):
    nm, fn, ocss, logic = OPTS[n]
    body = fn(SRC[m0:mend])
    i = body.rindex("</div>")  # cierre de .container.home
    body = body[:i] + note(n) + body[i:]
    pals = "\n".join(f"§ .bq-{k} {{ {pal_decl(k)} }}" for k in PAL)
    css = (COMMON.replace("PALS", pals) + ocss).replace("§", P)
    page = SRC[:m0] + body + SRC[mend:]
    page = page.replace("<body>", f'<body class="bq bq{n}">', 1)
    check(n, page, body, css)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>Bloques de color, opción {n}: {nm.lower()} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / f"bloques-{n}.html").write_text(page, encoding="utf-8")
    print("ok", f"bloques-{n}.html")


def contrast_table_v():
    rows = []
    for name in ("niebla", "gris"):
        p = PAL[name]
        rows += [(name, "texto", p["fi"], p["f"], 4.5), (name, "texto secundario", p["fm"], p["f"], 4.5), (name, "enlace", p["lk"], p["f"], 4.5),
                 (name, "etiqueta", p["fdi"], p["fd"], 4.5), (name, "tesela interior", p["fti"], p["ft"], 4.5), (name, "anillo de foco", p["ring"], p["f"], 3),
                 (name, "cápsula contra el campo", "brand-900", p["f"], 3), (name, "icono del disco", "white", p["fd"], 3),
                 (name, "icono de marca", "brand-600", p["f"], 3), (name, "título de marca (3c)", "brand-700", p["f"], 4.5)]
    for name in ("claro", "medio"):
        p = PAL[name]
        rows += [(name, "texto", p["fi"], p["f"], 4.5), (name, "texto secundario", p["fm"], p["f"], 4.5),
                 (name, "cápsula contra el campo", "brand-900", p["f"], 3), (name, "etiqueta", p["fdi"], p["fd"], 4.5)]
    rows += [("papel", "título de marca (3c)", "brand-700", "white", 4.5), ("papel", "icono de marca (3c)", "brand-600", "white", 3),
             ("claro", "etiqueta Junior FC (3b, 3c)", "white", "junior-600", 4.5),
             ("rojo", "cápsula contra el campo (aprobado)", "brand-900", "junior-600", 3)]
    out = []
    for name, what, a, b, need in rows:
        c = cr(a, b)
        assert c >= need or "aprobado" in what, f"contraste {name} {what}: {c:.2f}"
        out.append((name, what, a, b, c, need))
    return out


TABLE_V = contrast_table_v()
for v in ONLY_V:
    M = VAR3[v]
    body = opt3v(SRC[m0:mend], v)
    i = body.rindex("</div>")
    body = body[:i] + note3v(v) + body[i:]
    used = {"papel", "rojo", "amarillo"} | {M[k] for k in ("jf", "sel", "mkt", "eu", "ex", "lead", "cards")} | set(M["news"]) | {M["pgm"][0]}
    used |= {M[k] for k in ("when", "how") if M[k]}
    pals = "\n".join(f"§ .bq-{k} {{ {pal_decl(k)} }}" for k in PAL if k in used)
    common = COMMON.replace("--azul-500: #3B6FA0; --caribe-600: #1C7A78; --caribe-800: #0D6361; ", "")
    css = (common.replace("PALS", pals) + CSS3 + CSS3V + (CSS3V_B if v == "3b" else "") + (CSS3V_C if v == "3c" else "")).replace("§", P)
    page = SRC[:m0] + body + SRC[mend:]
    page = page.replace("<body>", f'<body class="bq bq3 bq{v}">', 1)
    check(v, page, body, css)
    check_tokens(f"bloques-{v}", css)
    # Paneles de color pleno: solo los previstos (claro y medio solo como teselas en 3b)
    full = [m.group(1) for m in re.finditer(r'class="bq-f bq-(rojo|amarillo|medio|claro|azul|caribe)( [^"]*)?"', body)
            if "bq-tile" not in (m.group(2) or "") or m.group(1) in ("rojo",)]
    assert set(full) <= M["full"], f"panel de color no previsto en {v}: {full}"
    assert "bq-azul" not in body and "bq-caribe" not in body, f"azul vivo o Caribe en {v}"
    if v == "3c":
        assert not re.search(r"bq-(claro|medio)", body), "azules de tesela en 3c"
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>Alterna claro y pleno, variante {v}: {M['name'].lower()} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / f"bloques-{v}.html").write_text(page, encoding="utf-8")
    print("ok", f"bloques-{v}.html", "paneles plenos:", len(full), sorted(set(full)))

if "--tabla-v" in ARGS:
    for r in TABLE_V:
        print(f"{r[0]:7} {r[1]:36} {r[2]:>10} sobre {r[3]:<10} {r[4]:5.2f}:1 (mín. {r[5]})")

if "--tabla" in ARGS:
    for r in TABLE:
        print(f"{r[0]:9} {r[1]:28} {r[2]:>10} sobre {r[3]:<10} {r[4]:5.2f}:1 (mín. {r[5]})")
