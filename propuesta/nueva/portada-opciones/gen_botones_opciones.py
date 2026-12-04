#!/usr/bin/env python3
"""Sistema de botones: html/nueva/opciones/botones-1..4.html (cuatro estilos, un mismo marcado).

Encargo: proponer cuatro estilos de botón contemporáneos, con concepto propio, y verlos en la composición
aprobada (hero de total-1 con su tira de partidos, más un módulo de Junior y uno de Selección), además de
un panel limpio con todos los tipos y estados.

  1 · Recta dividida: rectángulo de canto casi recto con el icono en su propia celda; al pasar el ratón la
      flecha sale por un lado y entra otra igual (el pase al siguiente video).
  2 · Píldora con disco: píldora de reproductor con el icono dentro de un disco adosado; el disco se
      adelanta un poco y el botón se hunde al pulsar.
  3 · Contorno que se llena: contorno de 2 px que se rellena con una barrida de canto rasgado (el recurso
      de la casa); el enlace subraya con la tira irregular.
  4 · Placa desplazada: dos capas, cara y placa desplazada 4 px; la cara se levanta al pasar el ratón y se
      asienta sobre la placa al pulsar (sin sombras: la placa es una capa sólida).

Un solo marcado para los cuatro (.hb, .hb__face, .hb__label, .hb__ico); cada opción solo cambia el CSS.
Tipos: --pri (primario), --sec (secundario), --ter (enlace de acción), --ico (solo icono). Tamaños --lg,
--sm (medio por defecto). --inv sobre fondo oscuro. --jr solo dentro de módulos de Junior.

Contexto: reutiliza el generador de total-1 (gen_total_opciones.py) sin modificarlo: se ejecuta su parte
de definiciones (hasta antes del bucle que escribe archivos) y se toman opt1, CSS1, COMMON y la cabecera.
Reglas: Inter/Archivo 400/500, sin mayúsculas sostenidas ni cursivas, sin rayas, sin sombras, azul de marca
como protagonista, rojo solo en Junior, objetivo táctil de 44 px, foco visible con los tokens, movimiento
solo transform/opacity con --dur-fast/--dur-base/--ease-out y prefers-reduced-motion (los tokens ponen las
duraciones a 0). No toca la Home, nueva-src, los CSS compartidos, main.js ni las páginas ya generadas.
Uso: python3 propuesta/nueva/portada-opciones/gen_botones_opciones.py [1 2 3 4]  (sin argumentos: todas)"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOTAL = HERE / "gen_total_opciones.py"
_src = TOTAL.read_text(encoding="utf-8")
_cut = _src.index("\nARGS = sys.argv")
T = {"__file__": str(TOTAL), "__name__": "gen_total_defs"}
exec(compile(_src[:_cut], str(TOTAL), "exec"), T)  # solo definiciones: no escribe nada

SRC, ROOT, OUT = T["SRC"], T["ROOT"], T["OUT"]
m1, HEADER, TIRA, RAGGED = T["m1"], T["HEADER"], T["TIRA"], T["RAGGED"]
ico = T["ico"]

TWIN = {"arrow-right", "arrow-left", "caret-right", "caret-left", "play-fill"}
BACK = {"arrow-left", "caret-left"}


# ---------------------------------------------------------------- marcado único del botón
def hb(label, kind="pri", size="", icon="arrow-right", pos="end", href=None, inv=False, jr=False,
       state="", disabled=False, cls="", attrs="", sr=""):
    mods = [f"hb--{kind}"]
    if size:
        mods.append(f"hb--{size}")
    if inv:
        mods.append("hb--inv")
    if jr:
        mods.append("hb--jr")
    if pos == "start" and kind in ("pri", "sec"):
        mods.append("hb--start")
    if icon in BACK:
        mods.append("hb--back")
    if state:
        mods.append(f"is-{state}")
    if cls:
        mods.append(cls)
    i = ""
    if icon:
        twin = icon in TWIN
        i = (f'<span class="hb__ico{" hb__ico--twin" if twin else ""}" aria-hidden="true">'
             f'{ico(icon)}{ico(icon) if twin else ""}</span>')
    if kind == "ico":
        lab = f'<span class="visually-hidden">{label}</span>'
        inner = f'<span class="hb__face">{i}</span>{lab}'
    else:
        lab = f'<span class="hb__label">{label}</span>'
        inner = f'<span class="hb__face">{i + lab if pos == "start" else lab + i}</span>'
        if sr:
            inner += f'<span class="visually-hidden">{sr}</span>'
    c = "hb " + " ".join(mods)
    a = f" {attrs}" if attrs else ""
    if href and not disabled:
        return f'<a class="{c}" href="{href}"{a}>{inner}</a>'
    if href and disabled:
        return f'<a class="{c}" aria-disabled="true"{a}>{inner}</a>'
    return f'<button class="{c}" type="button"{" disabled" if disabled else ""}{a}>{inner}</button>'


# ---------------------------------------------------------------- contexto: hero de total-1 y tira
def hero_context():
    s = T["opt1"]()
    old_btn = T["button"]("t1")
    assert old_btn in s
    s = s.replace(old_btn, hb("Ver el programa", "pri", "lg", "play-fill", "start", href="video.html", inv=True, cls="t1-btn"), 1)
    old_all = T["all_link"]("t1")
    assert old_all in s
    s = s.replace(old_all, hb("Todos los programas", "ter", "sm", href="videos.html", inv=True, cls="bx-hall"), 1)
    # Tira: enlace «Todos los partidos» y flechas (se conservan los data-* que lee main.js)
    s, k = re.subn(r'<a class="link-action" href="datos\.html#hoy">Todos los partidos<svg.*?</svg></a>',
                   hb("Todos los partidos", "ter", "sm", href="datos.html#hoy", cls="bx-tall"), s, count=1, flags=re.S)
    assert k == 1, "no encontré «Todos los partidos» en la tira"
    for d, nm, lab in (("-1", "caret-left", "Partidos anteriores"), ("1", "caret-right", "Partidos siguientes")):
        pat = (r'<button class="icon-btn tira__arrow" type="button" data-tira-dir="' + re.escape(d) +
               r'">.*?</button>')
        s, k = re.subn(pat, hb(lab, "ico", "sm", nm, attrs=f'data-tira-dir="{d}"'), s, count=1, flags=re.S)
        assert k == 1, f"no encontré la flecha {d} de la tira"
    return s


def module(marker):
    a = SRC.index(marker)
    b = SRC.index("</section>", a) + len("</section>")
    return SRC[a:b]


def junior_context():
    s = module("<!-- M5 · Junior")
    s, k = re.subn(r'<a class="jf-more" href="junior\.html">Ir a Junior FC<svg.*?</svg></a>',
                   hb("Ir a Junior FC", "ter", "sm", href="junior.html"), s, count=1, flags=re.S)
    assert k == 1
    s, k = re.subn(r'<a class="jf-btn" href="partido\.html">Ver la previa<span class="visually-hidden">: Junior contra Millonarios</span><svg.*?</svg></a>',
                   hb("Ver la previa", "pri", "", href="partido.html", jr=True, cls="jf-cta", sr=": Junior contra Millonarios"),
                   s, count=1, flags=re.S)
    assert k == 1
    return s


def seleccion_context():
    s = module("<!-- M7 · Selección")
    s, k = re.subn(r'<a class="link-action" href="seleccion\.html">Ir a la Selección<svg.*?</svg></a>',
                   hb("Ir a la Selección", "ter", "sm", href="seleccion.html"), s, count=1, flags=re.S)
    assert k == 1
    row = ('<div class="bx-selrow">'
           + hb("Ver la previa", "pri", "", "play-fill", "start", href="video.html", sr=": Colombia contra Perú")
           + hb("Calendario de la Selección", "sec", "", href="seleccion.html#calendario")
           + '</div>')
    i = s.rindex("</section>")
    return s[:i] + "  " + row + "\n      " + s[i:]


# ---------------------------------------------------------------- panel «sistema de botones»
STATES = [("", "Reposo"), ("hover", "Hover"), ("focus", "Foco visible"), ("press", "Presión"), ("dis", "Deshabilitado")]
TYPES = [
    ("Primario", "Una acción principal por bloque", dict(label="Ver el programa", kind="pri", icon="play-fill", pos="start")),
    ("Secundario", "Acción alternativa, al lado del primario", dict(label="Ver la previa", kind="sec")),
    ("Enlace de acción", "Ir a la lista completa de un bloque", dict(label="Todos los programas", kind="ter", size="sm")),
    ("Icono", "Flechas del estante y controles del video", dict(label="Partidos siguientes", kind="ico", icon="caret-right")),
]
ICONS = [("caret-left", "Anterior"), ("caret-right", "Siguiente"), ("play-fill", "Reproducir"), ("pause-fill", "Pausar"),
         ("speaker-high-fill", "Silenciar"), ("speaker-x-fill", "Activar sonido"), ("magnifying-glass", "Buscar")]


def cell(btn, cap):
    return f'<div class="bx-cell"><div class="bx-spec">{btn}</div><p class="bx-cap">{cap}</p></div>'


def row(name, desc, cells):
    return (f'<div class="bx-row"><div class="bx-rl"><p class="bx-rn">{name}</p><p class="bx-rd">{desc}</p></div>'
            f'<div class="bx-cells">{"".join(cells)}</div></div>')


def states_surface(inv, photo=False):
    rows = []
    for name, desc, kw in TYPES:
        cells = []
        for st, cap in STATES:
            k = dict(kw)
            cells.append(cell(hb(**k, inv=inv, state="" if st in ("", "dis") else st, disabled=st == "dis"), cap))
        rows.append(row(name, desc, cells))
    t = "Sobre fondo oscuro" if inv else "Sobre fondo claro"
    d = ("La sala del hero, el pie y los bloques azul muy oscuro (brand-900)." if inv
         else "Papel blanco: la mayor parte de la página.")
    if photo:
        t, d = "Sobre foto", "Fotos de los carteles, el video del hero y los módulos con imagen detrás: aquí el vidrio se ve de verdad."
    sc = " bx-surf--dark bx-surf--photo" if photo else (" bx-surf--dark" if inv else "")
    return (f'<div class="bx-surf{sc}"><h3 class="bx-st">{t}</h3><p class="bx-sd">{d}</p>'
            f'{"".join(rows)}</div>')


def extra_surface():
    sizes = []
    for sz, cap in (("lg", "Grande, 56 px"), ("", "Medio, 48 px"), ("sm", "Pequeño, 44 px")):
        sizes.append(cell(hb("Ver el programa", "pri", sz, "play-fill", "start"), cap))
    for sz, cap in (("lg", "Grande"), ("", "Medio"), ("sm", "Pequeño")):
        sizes.append(cell(hb("Ver la previa", "sec", sz), cap))
    icons = [cell(hb(lab, "ico", "", nm), lab) for nm, lab in ICONS]
    icons_d = [cell(hb(lab, "ico", "", nm, inv=True), lab) for nm, lab in ICONS[:4]]
    jr = [cell(hb("Ver la previa", "pri", "", jr=True, state=st), cap) for st, cap in (("", "Reposo"), ("hover", "Hover"), ("press", "Presión"))]
    jr.append(cell(hb("Ver la previa", "pri", "", jr=True, state="focus"), "Foco visible"))
    return (f'<div class="bx-surf"><h3 class="bx-st">Tamaños e iconos</h3><p class="bx-sd">El alto mínimo es 44 px en todos los tamaños; el pequeño es el de móvil y de las cabeceras de sección.</p>'
            f'{row("Tamaños", "Primario y secundario", sizes)}'
            f'{row("Botones de icono", "Iconos Phosphor del sprite de la casa", icons)}'
            f'{row("Junior", "El rojo solo dentro de módulos de Junior", jr)}'
            f'</div>'
            f'<div class="bx-surf bx-surf--dark"><h3 class="bx-st">Iconos sobre el video</h3><p class="bx-sd">Flechas y controles sobre la sala oscura.</p>'
            f'{row("Botones de icono", "Sobre fondo oscuro", icons_d)}</div>')


def panel(n):
    name, concept, facts = OPTS[n][0], OPTS[n][1], OPTS[n][2]
    nav = "".join(
        hb(f"{k}. {OPTS[k][0]}", "pri" if k == n else "sec", "sm", icon=None, href=f"botones-{k}.html",
           attrs='aria-current="page"' if k == n else "")
        for k in (range(7, 12) if n >= 8 else range(1, min(n, 7) + 1) if n == 7 else OPTS))
    dl = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts)
    return f'''<!-- Panel del sistema de botones, opción {n}: todos los tipos y estados -->
<section class="bx-sys" aria-labelledby="bx-t">
  <div class="container">
    <header class="bx-head">
      <p class="bx-kick">Sistema de botones, opción {n} de {len(OPTS)}</p>
      <h2 class="bx-h" id="bx-t">{name}</h2>
      <p class="bx-lede">{concept}</p>
      <nav class="bx-nav" aria-label="Opciones de botones">{nav}</nav>
    </header>
    <dl class="bx-facts">{dl}</dl>
    {states_surface(False)}
    {states_surface(True, photo=True) if n >= 5 else ""}
    {states_surface(True)}
    {extra_surface()}
    <p class="bx-note">Los estados hover, foco y presión se muestran fijos para revisarlos; los botones del hero, la tira, Junior y Selección responden de verdad al ratón, al teclado (Tab) y al toque.</p>
  </div>
</section>'''


# ============================================================================ CSS común
H = ":is(:hover, .is-hover)"
A = ":is(:active, .is-press)"
F = ":is(:focus-visible, .is-focus)"
D = ':is(:disabled, [aria-disabled="true"])'


def M(css):
    return css.replace("@H", H).replace("@A", A).replace("@F", F).replace("@D", D)


BASE = M('''
/* ===== Botones: estructura común (un marcado, cuatro estilos) ===== */
.hb { --h: 48px; --px: 20px; --fs: var(--fs-body); --ico: 20px; --focus-c: var(--color-focus);
  position: relative; display: inline-flex; vertical-align: middle; flex: none; min-height: var(--h); margin: 0; padding: 0; border: 0; border-radius: 0;
  background: none; color: inherit; font-family: var(--font-text); font-size: var(--fs); font-weight: var(--fw-medium); font-style: normal; line-height: 1.2;
  letter-spacing: 0; text-transform: none; text-decoration: none; white-space: nowrap; cursor: pointer; user-select: none; -webkit-tap-highlight-color: transparent; }
.hb--lg { --h: 56px; --px: 28px; --ico: 22px; }
.hb--sm { --h: 44px; --px: 16px; --fs: var(--fs-ui); --ico: 18px; }
.hb--inv { --focus-c: var(--color-focus-on-dark); }
.hb:focus-visible { outline: none; }
.hb__face { position: relative; isolation: isolate; display: inline-flex; align-items: center; justify-content: center; gap: 10px; width: 100%; min-height: var(--h); padding-inline: var(--px); }
.hb__label { position: relative; z-index: 1; }
.hb__ico { position: relative; z-index: 1; display: inline-grid; place-items: center; flex: none; overflow: hidden; }
.hb__ico > .icon { grid-area: 1 / 1; width: var(--ico); height: var(--ico); transition: transform var(--dur-base) var(--ease-out), opacity var(--dur-base) var(--ease-out); }
.hb__ico > .icon + .icon { display: none; }
.hb--ico .hb__face { width: var(--h); padding: 0; }
.hb@F .hb__face { outline: var(--focus-width) solid var(--focus-c); outline-offset: var(--focus-offset); }
.hb@D { cursor: default; pointer-events: none; }
/* Enlace de acción: área táctil de 44 px que no empuja la línea (margen negativo) */
.hb--ter { --h: 44px; margin-block: -10px; }
.hb--ter .hb__face { padding: 0; gap: 6px; }

/* ===== Contexto: hero de total-1, tira, Junior y Selección ===== */
.t1 .t1-act .hb { margin: 0; }
.t1-bh .bx-hall { margin-block: -12px; }
.tira__head .bx-tall { margin-left: auto; }
.tira__ctl { gap: 12px; }
@media (max-width: 1023px) { .tira__head .bx-tall { display: none; } }
.t1 .hero-stage__sound { min-height: 44px; }
.t1 .hero-stage__pause { width: 44px; height: 44px; }
.bx-mods { display: grid; gap: var(--section-gap); padding-block: var(--space-2) 0; }
.bx-mods .sel { max-width: 880px; }
.jf .jf-cta { justify-self: start; }
@media (min-width: 900px) { .jf .jf-cta { justify-self: end; } }
.bx-selrow { display: flex; flex-wrap: wrap; gap: 12px 16px; padding: var(--space-2); border-bottom: 1px solid var(--gray-200); background: var(--white); }

/* ===== Panel del sistema ===== */
.bx-sys { margin-top: var(--section-gap-lg); padding-block: var(--space-8); border-top: 2px solid var(--gray-900); background: var(--white); color: var(--gray-900); }
.bx-sys :where(h2, h3, p, dl, dd) { margin: 0; }
.bx-head { display: grid; gap: 12px; max-width: 780px; margin-bottom: var(--space-5); }
.bx-kick { font-size: var(--fs-meta); color: var(--gray-600); }
.bx-h { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.75rem, 1.8rem + 3.4vw, 4.5rem); line-height: .94; letter-spacing: -.02em; }
.bx-lede { font-size: var(--fs-standfirst); line-height: 1.5; color: var(--gray-700); text-wrap: pretty; }
.bx-nav { display: flex; flex-wrap: wrap; gap: 12px; margin-top: var(--space-1); }
.bx-facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 230px), 1fr)); gap: var(--space-2) var(--space-4); margin-bottom: var(--space-5); padding-block: var(--space-3);
  border-block: 1px solid var(--gray-200); }
.bx-facts > div { display: grid; gap: 4px; align-content: start; }
.bx-facts dt { font-size: var(--fs-meta); color: var(--gray-600); }
.bx-facts dd { font-size: var(--fs-ui); line-height: 1.45; text-wrap: pretty; }
.bx-surf { --line: var(--gray-200); --muted: var(--gray-600); padding: var(--space-3) var(--space-2); border: 1px solid var(--gray-200); background: var(--white); color: var(--gray-900); }
.bx-surf + .bx-surf { margin-top: var(--space-3); }
.bx-surf--dark { --line: rgba(255, 255, 255, .16); --muted: rgba(255, 255, 255, .74); border-color: var(--brand-900); background: var(--brand-900); color: var(--white); }
.bx-surf--photo { position: relative; isolation: isolate; background: var(--brand-900) url("../assets/img/seleccion-gol.webp") 50% 40% / cover no-repeat; }
.bx-surf--photo :is(.bx-st, .bx-sd, .bx-rl, .bx-cap) { justify-self: start; width: fit-content; padding: 2px 8px; background: rgba(15, 33, 51, .86); color: var(--white); }
.bx-surf--photo .bx-row { border-top-color: transparent; }
.bx-st { font-size: var(--fs-title-md); font-weight: var(--fw-medium); line-height: 1.3; }
.bx-sd { margin-top: 4px !important; margin-bottom: var(--space-2) !important; font-size: var(--fs-meta); color: var(--muted); }
.bx-row { display: grid; gap: var(--space-2); padding-block: var(--space-3); border-top: 1px solid var(--line); }
.bx-rl { display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px 12px; }
.bx-rn { font-size: var(--fs-ui); font-weight: var(--fw-medium); }
.bx-rd { font-size: var(--fs-meta); line-height: 1.4; color: var(--muted); }
.bx-cells { display: flex; flex-wrap: wrap; align-items: flex-end; gap: var(--space-3); min-width: 0; }
.bx-cell { display: grid; gap: 10px; justify-items: start; }
.bx-spec { display: flex; align-items: center; min-height: 60px; }
.bx-cap { font-size: var(--fs-label); line-height: 1.3; color: var(--muted); }
.bx-note { margin-top: var(--space-3) !important; font-size: var(--fs-meta); color: var(--gray-600); max-width: 72ch; }
@media (min-width: 600px) { .bx-surf { padding: var(--space-4) var(--space-3); } }
@media (min-width: 1024px) {
  .bx-surf { padding: var(--space-4); }
}
''')

# Deshabilitado: común a las cuatro, cada opción lo completa
DIS = M('''
.§ .hb@D .hb__face { background: var(--gray-50); border-color: var(--gray-200); color: var(--gray-400); transform: none; }
.§ .hb--inv@D .hb__face { background: transparent; border-color: rgba(255, 255, 255, .22); color: rgba(255, 255, 255, .42); }
.§ .hb--ter@D .hb__face { background: none; border-color: transparent; }
''')


# ============================================================================ 1 · Recta dividida
CSS1 = M('''
/* ===== 1 · Recta dividida =====
   Canto var(--radius-ctrl) (2 px), el de la casa. El icono vive en su propia celda cuadrada (alto x alto),
   separada del texto por un filete. Hover: la flecha sale por la derecha y entra una igual por la
   izquierda (dos copias del mismo icono en una celda con overflow oculto). Presión: baja 1 px y oscurece. */
.b1 .hb__face { border: 1px solid transparent; border-radius: var(--radius-ctrl);
  transition: background-color var(--dur-fast) var(--ease-out), border-color var(--dur-fast) var(--ease-out), transform var(--dur-fast) var(--ease-out); }
.b1 .hb { --swap: calc(var(--h) / 2 + var(--ico) / 2 + 2px); }
.b1 .hb__ico > .icon + .icon { display: block; transform: translateX(calc(-1 * var(--swap))); }
.b1 .hb--back .hb__ico > .icon + .icon { transform: translateX(var(--swap)); }
.b1 .hb@H .hb__ico--twin > .icon:first-child { transform: translateX(var(--swap)); }
.b1 .hb--back@H .hb__ico--twin > .icon:first-child { transform: translateX(calc(-1 * var(--swap))); }
.b1 .hb@H .hb__ico--twin > .icon + .icon { transform: none; }

.b1 :is(.hb--pri, .hb--sec) .hb__face { justify-content: flex-start; gap: 0; padding: 0; }
.b1 :is(.hb--pri, .hb--sec) .hb__label { flex: 1; padding-inline: var(--px); }
.b1 :is(.hb--pri, .hb--sec) .hb__ico { align-self: stretch; width: calc(var(--h) - 2px); border-left: 1px solid var(--div); }
.b1 :is(.hb--pri, .hb--sec).hb--start .hb__ico { border-left: 0; border-right: 1px solid var(--div); }

.b1 .hb--pri { --bg: var(--brand-600); --fg: var(--white); --bd: var(--brand-600); --div: rgba(255, 255, 255, .32); --bg-h: var(--brand-700); --bg-a: var(--brand-800); }
.b1 .hb--pri.hb--inv { --bg: var(--white); --fg: var(--brand-700); --bd: var(--white); --div: var(--brand-100); --bg-h: var(--brand-50); --bg-a: var(--brand-100); }
.b1 .hb--pri.hb--jr { --bg: var(--junior-600); --bd: var(--junior-600); --bg-h: var(--junior-700); --bg-a: var(--junior-700); }
.b1 .hb--sec { --bg: var(--white); --fg: var(--brand-600); --bd: var(--brand-600); --div: var(--brand-600); --bg-h: var(--brand-50); --bg-a: var(--brand-100); }
.b1 .hb--sec.hb--inv { --bg: transparent; --fg: var(--white); --bd: rgba(255, 255, 255, .6); --div: rgba(255, 255, 255, .6); --bg-h: rgba(255, 255, 255, .08); --bg-a: rgba(255, 255, 255, .14); }
.b1 .hb--ico { --bg: var(--white); --fg: var(--gray-900); --bd: var(--gray-400); --bg-h: var(--gray-100); --bg-a: var(--gray-200); }
.b1 .hb--ico.hb--inv { --bg: transparent; --fg: var(--white); --bd: rgba(255, 255, 255, .45); --bg-h: rgba(255, 255, 255, .1); --bg-a: rgba(255, 255, 255, .16); }
.b1 :is(.hb--pri, .hb--sec, .hb--ico) .hb__face { background: var(--bg); color: var(--fg); border-color: var(--bd); }
.b1 :is(.hb--pri, .hb--sec, .hb--ico)@H .hb__face { background: var(--bg-h); }
.b1 :is(.hb--pri, .hb--sec, .hb--ico)@A .hb__face { background: var(--bg-a); transform: translateY(1px); }

/* Enlace: texto azul, filete de 2 px que crece desde la izquierda y la misma flecha que pasa */
.b1 .hb--ter { color: var(--brand-600); }
.b1 .hb--ter.hb--inv { color: var(--white); }
.b1 .hb--ter.hb--inv .hb__ico { color: var(--brand-300); }
.b1 .hb--ter .hb__label::after { content: ""; position: absolute; left: 0; right: 0; bottom: -3px; height: 2px; background: currentColor;
  transform: scaleX(0); transform-origin: 0 50%; transition: transform var(--dur-base) var(--ease-out); }
.b1 .hb--ter.hb--inv .hb__label::after { background: var(--brand-300); }
.b1 .hb--ter@H .hb__label::after { transform: none; }
.b1 .hb--ter@A .hb__face { transform: translateY(1px); }
.b1 .hb--ter .hb__face { transition: transform var(--dur-fast) var(--ease-out); }

/* Controles del video y play del póster: la misma esquina casi recta */
.b1 .t1 :is(.hero-stage__sound, .hero-stage__pause) { border-radius: var(--radius-ctrl); }
.b1 .t1 .hero-stage__poster .play { border-radius: var(--radius-ctrl); background: var(--brand-600); }
''') + DIS.replace("§", "b1")

# ============================================================================ 2 · Píldora con disco
CSS2 = M('''
/* ===== 2 · Píldora con disco =====
   Radio completo (decisión justificada: la píldora es la forma de los controles de reproducción del
   sitio, play y flechas ya son redondos, y separa la acción de las tarjetas, que siguen en radio 0).
   El icono va en un disco adosado de 6 px de margen; en hover el disco crece un 6 % y la flecha avanza
   2 px; al pulsar, toda la píldora se hunde al 97 %. Secundario tonal (relleno brand-50, sin borde). */
.b2 .hb__face { border-radius: var(--radius-round); background: var(--bg); color: var(--fg);
  transition: background-color var(--dur-fast) var(--ease-out), transform var(--dur-fast) var(--ease-out); }
.b2 :is(.hb--pri, .hb--sec) .hb__face { gap: 12px; padding: 0 6px 0 var(--px); }
.b2 :is(.hb--pri, .hb--sec).hb--start .hb__face { padding: 0 var(--px) 0 6px; }
.b2 :is(.hb--pri, .hb--sec, .hb--ter) .hb__ico { width: calc(var(--h) - 12px); height: calc(var(--h) - 12px); border-radius: 50%; background: var(--disc); color: var(--disc-fg);
  transition: transform var(--dur-base) var(--ease-out), background-color var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out); }
.b2 .hb@H .hb__ico { transform: scale(1.06); }
.b2 .hb@H .hb__ico > .icon:first-child { transform: translateX(2px); }
.b2 .hb--back@H .hb__ico > .icon:first-child { transform: translateX(-2px); }
.b2 .hb@H .hb__ico:has(use[href="#i-pause-fill"], use[href*="speaker"], use[href*="magnifying"]) > .icon:first-child { transform: none; }
.b2 .hb@A .hb__face { transform: scale(.97); }

.b2 .hb--pri { --bg: var(--brand-600); --fg: var(--white); --disc: var(--white); --disc-fg: var(--brand-600); --bg-h: var(--brand-700); --bg-a: var(--brand-800); }
.b2 .hb--pri.hb--inv { --bg: var(--white); --fg: var(--brand-700); --disc: var(--brand-600); --disc-fg: var(--white); --bg-h: var(--brand-50); --bg-a: var(--brand-100); }
.b2 .hb--pri.hb--jr { --bg: var(--junior-600); --disc-fg: var(--junior-600); --bg-h: var(--junior-700); --bg-a: var(--junior-700); }
.b2 .hb--sec { --bg: var(--brand-50); --fg: var(--brand-700); --disc: var(--brand-600); --disc-fg: var(--white); --bg-h: var(--brand-100); --bg-a: var(--brand-100); }
.b2 .hb--sec.hb--inv { --bg: rgba(255, 255, 255, .1); --fg: var(--white); --disc: var(--white); --disc-fg: var(--brand-700); --bg-h: rgba(255, 255, 255, .16); --bg-a: rgba(255, 255, 255, .22); }
.b2 .hb--ico { --bg: var(--brand-50); --fg: var(--brand-700); --bg-h: var(--brand-100); --bg-a: var(--brand-100); }
.b2 .hb--ico.hb--inv { --bg: rgba(255, 255, 255, .12); --fg: var(--white); --bg-h: rgba(255, 255, 255, .2); --bg-a: rgba(255, 255, 255, .26); }
.b2 :is(.hb--pri, .hb--sec, .hb--ico)@H .hb__face { background: var(--bg-h); }
.b2 :is(.hb--pri, .hb--sec, .hb--ico)@A .hb__face { background: var(--bg-a); }
.b2 .hb--ico .hb__face { border-radius: 50%; }
.b2 .hb@F .hb__face { outline-offset: 3px; }

/* Enlace: texto azul y disco tonal de 28 px; en hover el disco se llena de azul */
.b2 .hb--ter { --ico: 16px; --bg: transparent; --fg: var(--brand-600); --disc: var(--brand-50); --disc-fg: var(--brand-600); }
.b2 .hb--ter.hb--inv { --fg: var(--white); --disc: rgba(255, 255, 255, .12); --disc-fg: var(--white); }
.b2 .hb--ter .hb__face { gap: 10px; border-radius: var(--radius-round); }
.b2 .hb--ter .hb__ico { width: 28px; height: 28px; }
.b2 .hb--ter@H .hb__ico { --disc: var(--brand-600); --disc-fg: var(--white); }
.b2 .hb--ter.hb--inv@H .hb__ico { --disc: var(--white); --disc-fg: var(--brand-700); }
.b2 .hb--ter@H .hb__label { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; }
.b2 .hb--ter@A .hb__face { transform: scale(.97); }

.b2 .t1 :is(.hero-stage__sound, .hero-stage__pause) { border-radius: var(--radius-round); }
.b2 .t1 .hero-stage__poster .play { background: var(--white); color: var(--brand-600); }
''') + DIS.replace("§", "b2") + M('''
.b2 :is(.hb--pri, .hb--sec, .hb--ter)@D .hb__ico { background: var(--gray-200); color: var(--gray-400); }
.b2 :is(.hb--pri, .hb--sec, .hb--ter).hb--inv@D .hb__ico { background: rgba(255, 255, 255, .14); color: rgba(255, 255, 255, .42); }
.b2 .hb--ter@D .hb__face { color: var(--gray-400); }
.b2 .hb--ter.hb--inv@D .hb__face { color: rgba(255, 255, 255, .42); }
''')

# ============================================================================ 3 · Contorno que se llena
TEAR = ("polygon(0 0, calc(100% - 14px) 0, 100% 11%, calc(100% - 9px) 26%, calc(100% - 2px) 40%, calc(100% - 12px) 57%, "
        "calc(100% - 4px) 72%, calc(100% - 13px) 87%, calc(100% - 6px) 100%, 0 100%)")
# Tira irregular de la casa (mismo trazo que .jf-strip de pages.css)
STRIP = "polygon(0 20%, 18% 0, 46% 25%, 72% 5%, 100% 20%, 99% 85%, 76% 100%, 49% 78%, 22% 100%, 1% 88%)"
CSS3 = M('''
/* ===== 3 · Contorno que se llena =====
   Contorno de 2 px (--border-rule) y canto de 2 px. En hover una capa sólida barre de izquierda a derecha
   con el borde delantero rasgado (como la tira azul de la casa); el texto cambia de color mientras pasa.
   El primario ya está lleno: su barrida es un azul más oscuro. El enlace subraya con la tira irregular
   (el trazo de .jf-strip de la casa). Presión: baja 1 px con el relleno puesto. */
.b3 .hb__face { overflow: hidden; border: 2px solid var(--bd); border-radius: var(--radius-ctrl); background: var(--bg); color: var(--fg);
  transition: color var(--dur-base) var(--ease-out), transform var(--dur-fast) var(--ease-out); }
.b3 .hb--ico .hb__face { border-width: 1px; }
.b3 :is(.hb--pri, .hb--sec, .hb--ico) .hb__face::before { content: ""; position: absolute; z-index: 0; top: 0; bottom: 0; left: 0; width: calc(100% + 16px);
  background: var(--fill); clip-path: TEAR; transform: translateX(-101%); transition: transform var(--dur-base) var(--ease-out); }
.b3 :is(.hb--pri, .hb--sec, .hb--ico):is(:hover, .is-hover, :active, .is-press) .hb__face::before { transform: none; }
.b3 :is(.hb--pri, .hb--sec, .hb--ico):is(:hover, .is-hover, :active, .is-press) .hb__face { color: var(--fg-h); }
.b3 :is(.hb--pri, .hb--sec, .hb--ico)@A .hb__face { transform: translateY(1px); }
.b3 :is(.hb--pri, .hb--sec)@H .hb__ico > .icon:first-child { transform: translateX(2px); }
.b3 :is(.hb--pri, .hb--sec).hb--start@H .hb__ico > .icon:first-child { transform: none; }

.b3 .hb--pri { --bg: var(--brand-600); --bd: var(--brand-600); --fg: var(--white); --fill: var(--brand-800); --fg-h: var(--white); }
.b3 .hb--pri.hb--inv { --bg: var(--white); --bd: var(--white); --fg: var(--brand-700); --fill: var(--brand-100); --fg-h: var(--brand-800); }
.b3 .hb--pri.hb--jr { --bg: var(--junior-600); --bd: var(--junior-600); --fill: var(--junior-700); }
.b3 .hb--sec { --bg: var(--white); --bd: var(--brand-600); --fg: var(--brand-600); --fill: var(--brand-600); --fg-h: var(--white); }
.b3 .hb--sec.hb--inv { --bg: transparent; --bd: var(--white); --fg: var(--white); --fill: var(--white); --fg-h: var(--brand-900); }
.b3 .hb--ico { --bg: var(--white); --bd: var(--gray-400); --fg: var(--gray-900); --fill: var(--brand-600); --fg-h: var(--white); }
.b3 .hb--ico.hb--inv { --bg: transparent; --bd: rgba(255, 255, 255, .5); --fg: var(--white); --fill: var(--white); --fg-h: var(--brand-900); }
.b3 .hb--ico:is(:hover, .is-hover, :active, .is-press) .hb__face { border-color: var(--fill); }
.b3 .hb--back .hb__face::before { left: auto; right: 0; transform: translateX(101%) scaleX(-1); }
.b3 .hb--back:is(:hover, .is-hover, :active, .is-press) .hb__face::before { transform: scaleX(-1); }

/* Enlace: subrayado fino en reposo; en hover la tira irregular crece desde la izquierda */
.b3 .hb--ter { color: var(--brand-600); }
.b3 .hb--ter.hb--inv { color: var(--white); }
.b3 .hb--ter .hb__face { border: 0; background: none; overflow: visible; }
.b3 .hb--ter .hb__label { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 5px; text-decoration-color: var(--brand-100); }
.b3 .hb--ter.hb--inv .hb__label { text-decoration-color: rgba(255, 255, 255, .3); }
.b3 .hb--ter .hb__label::after { content: ""; position: absolute; z-index: -1; left: -3px; right: -3px; bottom: -7px; height: 5px; background: var(--brand-600);
  clip-path: STRIP; transform: scaleX(0); transform-origin: 0 50%; transition: transform var(--dur-base) var(--ease-out); }
.b3 .hb--ter.hb--inv .hb__label::after { background: var(--brand-300); }
.b3 .hb--ter@H .hb__label::after { transform: none; }
.b3 .hb--ter@H .hb__label { text-decoration-color: transparent; }
.b3 .hb--ter@H .hb__ico > .icon:first-child { transform: translateX(3px); }
.b3 .hb--ter@A .hb__face { transform: translateY(1px); }

.b3 .t1 :is(.hero-stage__sound, .hero-stage__pause) { border-width: 2px; border-color: rgba(255, 255, 255, .6); border-radius: var(--radius-ctrl); }
.b3 .t1 .hero-stage__poster .play { border: 2px solid var(--white); border-radius: var(--radius-ctrl); background: var(--brand-600); }
''').replace("TEAR", TEAR).replace("STRIP", STRIP) + DIS.replace("§", "b3")

# ============================================================================ 4 · Placa desplazada
CSS4 = M('''
/* ===== 4 · Placa desplazada =====
   Dos capas sólidas, sin sombras: la cara y una placa desplazada 4 px abajo a la derecha. En hover la
   cara se levanta 1 px (la placa asoma 5 px) y la flecha avanza; al pulsar la cara baja 4 px y se asienta
   sobre la placa, como un botón físico. Canto de 2 px. El enlace lleva la flecha en una mini placa. */
.b4 :is(.hb--pri, .hb--sec, .hb--ico) { padding: 0 4px 4px 0; }
.b4 :is(.hb--pri, .hb--sec, .hb--ico)::before { content: ""; position: absolute; inset: 4px 0 0 4px; border-radius: var(--radius-ctrl); background: var(--plate);
  transition: opacity var(--dur-fast) var(--ease-out); }
.b4 .hb__face { border: 1px solid var(--bd); border-radius: var(--radius-ctrl); background: var(--bg); color: var(--fg);
  transition: transform var(--dur-fast) var(--ease-out), background-color var(--dur-fast) var(--ease-out); }
.b4 :is(.hb--pri, .hb--sec, .hb--ico)@H .hb__face { background: var(--bg-h); transform: translate(-1px, -1px); }
.b4 :is(.hb--pri, .hb--sec, .hb--ico)@A .hb__face { transform: translate(4px, 4px); }
.b4 :is(.hb--pri, .hb--sec)@H .hb__ico > .icon:first-child { transform: translateX(2px); }
.b4 :is(.hb--pri, .hb--sec).hb--start@H .hb__ico > .icon:first-child { transform: none; }

.b4 .hb--pri { --bg: var(--brand-600); --bd: var(--brand-600); --fg: var(--white); --plate: var(--brand-900); --bg-h: var(--brand-700); }
.b4 .hb--pri.hb--inv { --bg: var(--white); --bd: var(--white); --fg: var(--brand-700); --plate: var(--brand-300); --bg-h: var(--white); }
.b4 .hb--pri.hb--jr { --bg: var(--junior-600); --bd: var(--junior-600); --plate: var(--gray-900); --bg-h: var(--junior-700); }
.b4 .hb--sec { --bg: var(--white); --bd: var(--brand-600); --fg: var(--brand-600); --plate: var(--brand-600); --bg-h: var(--brand-50); }
.b4 .hb--sec.hb--inv { --bg: var(--brand-900); --bd: var(--white); --fg: var(--white); --plate: var(--brand-300); --bg-h: var(--brand-800); }
.b4 .hb--ico { --bg: var(--white); --bd: var(--gray-900); --fg: var(--gray-900); --plate: var(--brand-600); --bg-h: var(--brand-50); }
.b4 .hb--ico.hb--inv { --bg: var(--brand-900); --bd: var(--white); --fg: var(--white); --plate: var(--brand-300); --bg-h: var(--brand-800); }

/* Enlace: texto azul y la flecha en una mini placa de 26 px que se asienta al pasar el ratón */
.b4 .hb--ter { color: var(--brand-600); }
.b4 .hb--ter.hb--inv { color: var(--white); }
.b4 .hb--ter .hb__face { gap: 10px; border: 0; background: none; }
.b4 .hb--ter .hb__ico { --ico: 16px; width: 26px; height: 26px; border: 1px solid currentColor; border-radius: var(--radius-ctrl); background: var(--white); color: var(--brand-600);
  transition: transform var(--dur-fast) var(--ease-out); }
.b4 .hb--ter.hb--inv .hb__ico { border-color: var(--white); background: var(--brand-900); color: var(--white); }
.b4 .hb--ter .hb__face::after { content: ""; position: absolute; right: -3px; top: 50%; width: 26px; height: 26px; margin-top: -10px; border-radius: var(--radius-ctrl); background: var(--brand-600); z-index: 0; }
.b4 .hb--ter.hb--inv .hb__face::after { background: var(--brand-300); }
.b4 .hb--ter .hb__ico { translate: 0 -3px; }
.b4 .hb--ter@H .hb__label { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 4px; }
.b4 .hb--ter@H .hb__ico { transform: translate(-1px, -1px); }
.b4 .hb--ter@A .hb__ico { transform: translate(3px, 3px); }

.b4 .t1 :is(.hero-stage__sound, .hero-stage__pause) { border-color: rgba(255, 255, 255, .7); border-radius: var(--radius-ctrl); }
.b4 .t1 .hero-stage__poster .play { border: 1px solid var(--white); border-radius: var(--radius-ctrl); background: var(--brand-600); }
''') + DIS.replace("§", "b4") + M('''
.b4 .hb@D::before { opacity: 0; }
.b4 .hb--ter@D .hb__ico { border-color: var(--gray-200); background: var(--gray-50); color: var(--gray-400); }
.b4 .hb--ter@D .hb__face::after { opacity: 0; }
.b4 .hb--ter@D { color: var(--gray-400); }
.b4 .hb--ter.hb--inv@D { color: rgba(255, 255, 255, .42); }
.b4 .hb--ter.hb--inv@D .hb__ico { border-color: rgba(255, 255, 255, .22); background: transparent; color: rgba(255, 255, 255, .42); }
''')

# Enlace deshabilitado de 1 y de 3: solo el color del texto
EXTRA_DIS = M('''
.b1 .hb--ter@D, .b3 .hb--ter@D { color: var(--gray-400); }
.b1 .hb--ter.hb--inv@D, .b3 .hb--ter.hb--inv@D { color: rgba(255, 255, 255, .42); }
.b1 .hb--ter.hb--inv@D .hb__ico { color: inherit; }
.b3 .hb--ter@D .hb__label { text-decoration-color: transparent; }
''')


# ============================================================================ 5 · Vidrio
# Mapa de desplazamiento para la refracción del borde: rojo = desvío horizontal (rampa en los bordes
# izquierdo y derecho), verde = desvío vertical (rampa arriba y abajo); 128 = sin desvío en el centro.
def _ramp(axis, edge):
    x2, y2 = ("1", "0") if axis == "x" else ("0", "1")
    c = (lambda v: f"rgb({v},0,0)") if axis == "x" else (lambda v: f"rgb(0,{v},0)")
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'>"
           f"<linearGradient id='g' x2='{x2}' y2='{y2}'><stop offset='0' stop-color='{c(255)}'/><stop offset='{edge}' stop-color='{c(128)}'/>"
           f"<stop offset='{1 - edge:.2f}' stop-color='{c(128)}'/><stop offset='1' stop-color='{c(0)}'/></linearGradient>"
           f"<rect width='100' height='100' fill='url(%23g)'/></svg>")
    return "data:image/svg+xml;utf8," + svg.replace("<", "%3C").replace(">", "%3E")


def _lens(fid, ex, ey, scale):
    return (f'<filter id="{fid}" x="0" y="0" width="1" height="1" color-interpolation-filters="sRGB">'
            f'<feImage href="{_ramp("x", ex)}" preserveAspectRatio="none" result="mx"/>'
            f'<feImage href="{_ramp("y", ey)}" preserveAspectRatio="none" result="my"/>'
            f'<feComposite in="mx" in2="my" operator="arithmetic" k2="1" k3="1" result="map"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="map" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/></filter>')


GLASS_SVG = ('<svg class="lg-defs" width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute">'
             + _lens("lg-lens", .18, .36, 36) + _lens("lg-lens-xl", .05, .22, 44) + '</svg>')

# Superficies de vidrio (reciben la receta completa)
GL = (".b5 :is(.hb--pri, .hb--sec, .hb--ico) .hb__face, .b5 .hb--ter .hb__ico, .b5 .hb--ter.hb--inv .hb__face, "
      ".b5 .t1 :is(.hero-stage__sound, .hero-stage__pause), .b5 .t1 .hero-stage__poster .play, "
      ".b5 .site-header .masthead__inner::after, .b5 .site-header .mega, .b5 .menu-sheet.mn1, .b5 .site-header .header-search__field")
# Superficies que llevan el anillo óptico en ::before
RING = (".b5 :is(.hb--pri, .hb--sec, .hb--ico) .hb__face, .b5 .hb--ter .hb__ico, .b5 .hb--ter.hb--inv .hb__face, "
        ".b5 .t1 :is(.hero-stage__sound, .hero-stage__pause), .b5 .t1 .hero-stage__poster .play, "
        ".b5 .site-header .masthead__inner, .b5 .site-header .mega, .b5 .menu-sheet.mn1, .b5 .site-header .header-search__field")
RING_B = ", ".join(s.strip() + "::before" for s in RING.split(", "))
GL_DIS = ", ".join(f"html.lg-refract {s.strip()}" for s in GL.split(", "))

CSS5 = M('''
/* ===== 5 · Vidrio (a la manera de Liquid Glass de Apple), versión 2 =====
   Qué hace que se lea como vidrio (y que la versión 1 no tenía):
   1. Borde con grosor óptico: anillo de 1,5 px (2 px arriba en los círculos) con degradado cónico,
      brillante en dos esquinas opuestas (arriba a la izquierda y abajo a la derecha) y tenue en los
      lados; recortado con mask-composite. Al pasar el puntero, el brillo gira hacia él (--ang, JS).
   2. Refracción en el canto: backdrop-filter: url(#lg-lens), un filtro SVG con feDisplacementMap
      cuyo mapa (dos feImage con rampas en los bordes) desplaza el fondo solo cerca del borde. Solo
      Chromium (Chrome, Edge): el JS pone html.lg-refract; Safari y Firefox reciben blur normal.
   3. Luz interior: brillo blanco suave arriba y sombra interna tenue abajo (box-shadow inset) más un
      destello especular curvo en el tercio superior (radial blanco), lejos del texto.
   4. Fondo rico: saturate 1.9 y brightness 1.08 sobre el desenfoque.
   5. Tinte en lente: más denso en la banda del texto y más claro en los cantos (por donde se ve la
      refracción). La banda del texto conserva el tinte calculado para AA contra el peor fondo (blanco).
   6. Presión: se hunde (scale .96). Sin sombras externas. */
.b5 { --g-rgb: 15, 33, 51; }
GL {
  --g-a: .72; --g-a2: .22; --g-sheen: .42; --g-blur: 12px; --g-blur-r: 2.5px; --g-lens: url(#lg-lens);
  --ring-w: 1.5px; --ring-hi: rgba(255, 255, 255, 1); --ring-hi2: rgba(255, 255, 255, .85); --ring-lo: rgba(255, 255, 255, .26);
  --in-hi: rgba(255, 255, 255, .5); --in-lo: rgba(15, 33, 51, .35);
  position: relative; isolation: isolate; border: 0; border-radius: var(--radius-round); color: var(--g-fg, var(--white));
  background-color: transparent;
  background-image: radial-gradient(110% 62% at 50% -16%, rgba(255, 255, 255, var(--g-sheen)) 0, rgba(255, 255, 255, 0) 52%),
    radial-gradient(farthest-side, rgba(var(--g-rgb), var(--g-a)) 0, rgba(var(--g-rgb), var(--g-a)) 74%, rgba(var(--g-rgb), var(--g-a2)) 100%);
  -webkit-backdrop-filter: blur(var(--g-blur)) saturate(1.9) brightness(1.08); backdrop-filter: blur(var(--g-blur)) saturate(1.9) brightness(1.08);
  box-shadow: inset 0 1px 1px var(--in-hi), inset 0 -2px 4px var(--in-lo), inset 0 0 6px rgba(255, 255, 255, .1); }
.b5 :is(.hb--pri, .hb--sec, .hb--ico, .hb--ter) :is(.hb__face, .hb__ico), .b5 .t1 :is(.hero-stage__sound, .hero-stage__pause) { transition: transform var(--dur-fast) var(--ease-out); }
GL_DIS { -webkit-backdrop-filter: var(--g-lens) blur(var(--g-blur-r)) saturate(1.9) brightness(1.08); backdrop-filter: var(--g-lens) blur(var(--g-blur-r)) saturate(1.9) brightness(1.08); }
/* Anillo óptico: degradado cónico recortado a un aro con mask-composite */
RING_B { content: ""; position: absolute; inset: 0; z-index: 2; padding: var(--ring-w); border-radius: inherit; pointer-events: none;
  background: conic-gradient(from var(--ang, -45deg), var(--ring-hi) 0deg, var(--ring-lo) 62deg, var(--ring-lo) 118deg, var(--ring-hi2) 180deg, var(--ring-lo) 242deg, var(--ring-lo) 298deg, var(--ring-hi) 360deg);
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite: xor;
  mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0); }
/* Resplandor que sigue al puntero (solo transform y opacity) */
.b5 :is(.hb--pri, .hb--sec, .hb--ico) .hb__face::after, .b5 .hb--ter.hb--inv .hb__face::after { content: ""; position: absolute; z-index: 0; left: 50%; top: 50%; width: 120px; height: 120px; margin: -60px 0 0 -60px;
  border-radius: 50%; background: radial-gradient(closest-side, rgba(255, 255, 255, var(--g-glow, .07)), rgba(255, 255, 255, 0)); opacity: 0; pointer-events: none;
  transform: translate(var(--gx, 0px), var(--gy, 0px)); transition: opacity var(--dur-base) var(--ease-out); }
.b5 .hb__face { overflow: hidden; }
.b5 .hb@H .hb__face::after { opacity: 1; }
.b5 .hb@H .hb__face { --g-sheen: .34; --ring-hi: rgba(255, 255, 255, 1); }
.b5 .hb.is-hover .hb__face { --ang: 10deg; }
.b5 :is(.hb--pri, .hb--sec, .hb--ico, .hb--ter)@A .hb__face, .b5 .hb--ter@A .hb__ico { transform: scale(.96); }
.b5 .hb@F .hb__face { outline-offset: 3px; }
.b5 .hb@H .hb__ico > .icon:first-child { transform: translateX(2px); }
.b5 .hb@H .hb__ico:has(use[href="#i-play-fill"], use[href="#i-pause-fill"], use[href*="speaker"], use[href*="magnifying"]) > .icon:first-child { transform: none; }
.b5 .hb--back@H .hb__ico > .icon:first-child { transform: translateX(-2px); }
.b5 :is(.hb--pri, .hb--sec) .hb__face { gap: 10px; }
.b5 .hb--ico .hb__face, .b5 .t1 .hero-stage__pause, .b5 .t1 .hero-stage__poster .play { border-radius: 50%; --ring-w: 2px 1.5px 1px; }

/* Tintes. Sobre imagen u oscuro (--inv): banda de texto calculada contra fondo blanco detrás.
     primario   rgba(41,77,110,.86)  texto blanco 6,0:1 (4,5:1 con destello y resplandor)
     neutro     rgba(15,33,51,.72)   texto blanco 6,5:1 (4,8:1)
     Junior     rgba(200,32,47,.96)  texto blanco 5,4:1 (4,5:1) */
.b5 .hb--pri .hb__face { --g-rgb: 41, 77, 110; --g-a: .92; --g-a2: .62; }
.b5 .hb--pri.hb--inv .hb__face { --g-a: .86; --g-a2: .2; }
.b5 .hb--pri.hb--jr .hb__face { --g-rgb: 200, 32, 47; --g-a: .96; --g-a2: .66; }
.b5 .hb--pri.hb--jr.hb--inv .hb__face { --g-a2: .28; }
.b5 :is(.hb--sec, .hb--ico, .hb--ter).hb--inv :is(.hb__face, .hb__ico) { --g-a: .72; --g-a2: .16; }
.b5 .hb--ter.hb--inv .hb__ico { background: rgba(255, 255, 255, .14); -webkit-backdrop-filter: none; backdrop-filter: none; box-shadow: inset 0 1px 0 rgba(255, 255, 255, .45); }
.b5 .hb--ter.hb--inv .hb__ico::before { content: none; }
/* Sobre papel blanco: vidrio claro con tinte azul leve, anillo azul y luz interior marcada */
.b5 :is(.hb--sec, .hb--ico, .hb--ter):not(.hb--inv) :is(.hb__face, .hb__ico) { --g-rgb: 41, 77, 110; --g-a: .07; --g-a2: .16; --g-sheen: .9; --g-fg: var(--brand-700);
  --ring-hi: rgba(41, 77, 110, .7); --ring-hi2: rgba(41, 77, 110, .42); --ring-lo: rgba(41, 77, 110, .2); --in-hi: rgba(255, 255, 255, 1); --in-lo: rgba(41, 77, 110, .22); }
.b5 .hb--ico:not(.hb--inv) .hb__face { --g-fg: var(--gray-900); }
.b5 :is(.hb--sec, .hb--ico):not(.hb--inv)@H .hb__face { --g-a: .12; --ring-hi: rgba(41, 77, 110, .9); }

/* Enlace: texto y disco de vidrio de 28 px; sobre imagen, todo el enlace en cápsula ahumada */
.b5 .hb--ter { --ico: 16px; color: var(--brand-600); }
.b5 .hb--ter .hb__face { gap: 10px; }
.b5 .hb--ter .hb__ico { width: 28px; height: 28px; border-radius: 50%; color: var(--brand-600); }
.b5 .hb--ter@H .hb__label { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; }
.b5 .hb--ter.hb--inv { color: var(--white); }
.b5 .hb--ter.hb--inv .hb__face { min-height: 36px; padding: 0 4px 0 14px; }
.b5 .hb--ter.hb--inv .hb__ico { color: var(--white); }
.b5 .hb--ter.hb--inv@H .hb__label { text-decoration: none; }

/* Controles del video y play del póster */
.b5 .t1 :is(.hero-stage__sound, .hero-stage__pause) { --g-a: .72; --g-a2: .45; }
.b5 .t1 .hero-stage__sound { padding-inline: 16px; }
.b5 .t1 .hero-stage__poster .play { --g-rgb: 41, 77, 110; --g-a: .7; --g-a2: .45; }
.b5 .t1 :is(.hero-stage__sound, .hero-stage__pause):hover { --g-sheen: .34; }
.b5 .t1 :is(.hero-stage__sound, .hero-stage__pause):active { transform: scale(.96); }
.b5 .t1 .hero-stage__sound > *, .b5 .t1 .hero-stage__pause > * { position: relative; z-index: 1; }
.b5 .bx-onphoto { position: absolute; z-index: 3; }
.b5 .jf-photo .bx-onphoto { right: 12px; bottom: 12px; }
.b5 .sel-feat > .bx-onphoto { grid-area: auto; top: 16px; left: 16px; }

/* ===== Menú de vidrio: barra flotante, megamenú, buscador y hoja móvil =====
   Barra: cápsula separada 12 px (14 px en escritorio) de los bordes, flotando sobre la sala del hero.
   El vidrio va en un pseudo-elemento (::after) para que el megamenú, hijo de la barra, pueda desenfocar
   la página (un ancestro con backdrop-filter lo dejaría sin fondo). Arriba, tinte .72; al bajar
   (.is-compact, sobre contenido claro), .86. Texto blanco: 6,5:1 y 10,6:1 con blanco detrás; activo
   (cápsula blanca .12) 4,9:1 en el peor caso; buscador con texto y «/» en blanco pleno.
   Megamenú y hoja móvil: vidrio claro (blanco .88): gray-600 4,9:1 y brand-600 6,7:1 aun con negro detrás. */
.b5 .site-main { padding-top: 0; }
.b5 .site-header { --bar-h: 56px; }
.b5 .site-header.is-compact { --bar-h: 52px; }
.b5 .site-header .masthead { padding: 12px 12px 0; background: transparent; }
.b5 .site-header .masthead::after { content: none; }
.b5 .site-header .masthead__inner { position: relative; isolation: isolate; max-width: calc(var(--container) - 2 * var(--page-margin-lg)); margin-inline: auto;
  padding-inline: 18px 8px; border-radius: var(--radius-round); }
.b5 .site-header .masthead__inner::after { content: ""; position: absolute; inset: 0; z-index: -1; border-radius: inherit; --g-a: .72; --g-a2: .72; --g-sheen: .14;
  --g-lens: url(#lg-lens-xl); --g-blur: 18px; --g-blur-r: 10px; transition: opacity var(--dur-base) var(--ease-out); }
.b5 .site-header .masthead__inner::before { z-index: 1; --ring-w: 1.5px; }
.b5 .site-header.is-compact .masthead__inner::after { --g-a: .86; --g-a2: .86; }
.b5 .site-header .masthead__inner > * { position: relative; z-index: 2; }
.b5 .site-header .masthead__inner > .primary-nav { position: static; }
.b5 .site-header .live-dot { border-radius: 50%; background: var(--brand-300); box-shadow: none; }
.b5 .site-header :is(.search-trigger, .menu-toggle, .masthead__logo, .primary-nav__link):focus-visible { outline: 2px solid var(--white); outline-offset: 2px; }
@media (max-width: 1023px) {
  .b5 .t1-stage { padding-top: 84px; }
  .b5 .site-header .masthead__inner { padding-inline: 14px 4px; }
}
@media (min-width: 1024px) {
  .b5 .site-header { --bar-h: 60px; --logo-h-lg: 28px; }
  .b5 .site-header.is-compact { --bar-h: 52px; --logo-h-lg: 24px; }
  .b5 .site-header .masthead { padding: 14px var(--page-margin-lg) 0; }
  .b5 .site-header .masthead__inner { padding-inline: 24px 10px; }
  .b5 .site-header .primary-nav { margin-inline: auto; }
  .b5 .site-header .primary-nav__link { padding-inline: 14px; color: var(--white); }
  .b5 .site-header .primary-nav__link::before, .b5 .site-header .primary-nav__link:not([aria-current])::before { content: ""; position: absolute; z-index: -1; top: 50%; right: 4px; left: 4px; height: 36px;
    translate: 0 -50%; rotate: 0deg; clip-path: none; border-radius: var(--radius-round); background: transparent; transition: background-color var(--dur-fast) var(--ease-out); }
  /* Activo: cápsula de vidrio más densa con su luz interior */
  .b5 .site-header .primary-nav__link[aria-current], .b5 .site-header .primary-nav__item.is-open > .primary-nav__link[aria-current],
  .b5 .site-header .primary-nav__link[aria-current]:hover { color: var(--white); }
  .b5 .site-header .primary-nav__link[aria-current]::before { background: rgba(255, 255, 255, .12);
    box-shadow: inset 0 1px 1px rgba(255, 255, 255, .55), inset 0 -1px 2px rgba(15, 33, 51, .35), inset 0 0 0 1px rgba(255, 255, 255, .2); }
  .b5 .site-header .primary-nav__link:not([aria-current]):hover::before, .b5 .site-header .primary-nav__item.is-open > .primary-nav__link:not([aria-current])::before { background: rgba(255, 255, 255, .1); }
  .b5 .site-header .primary-nav__item.is-open > .primary-nav__link { background: transparent; color: var(--white); }
  /* Buscador: cápsula de vidrio con la tecla «/» */
  .b5 .site-header .header-search { width: 210px; }
  .b5 .site-header .header-search__field { height: 40px; padding: 0 6px 0 14px; --g-a: .14; --g-a2: .08; --g-rgb: 255, 255, 255; --g-sheen: .12; --g-blur: 10px; --g-blur-r: 6px; }
  .b5 .site-header .header-search__field:focus-within { --ring-hi: rgba(255, 255, 255, 1); --ring-lo: rgba(255, 255, 255, .5); }
  .b5 .site-header .header-search__field > * { position: relative; z-index: 3; }
  .b5 .site-header .header-search__hint { border-radius: var(--radius-round); padding-inline: 8px; color: var(--white); border-color: rgba(255, 255, 255, .6); }
  .b5 .site-header .header-search__input::placeholder { color: var(--white); }
  .b5 .site-header .header-search__field { --g-a: .1; --g-a2: .06; }
  /* Megamenú: panel de vidrio claro bajo la cápsula, con su anillo óptico */
  .b5 .site-header .mega { top: calc(100% + 10px); border-radius: 28px; --g-rgb: 255, 255, 255; --g-a: .88; --g-a2: .88; --g-sheen: .5; --g-fg: var(--gray-900);
    --g-lens: url(#lg-lens-xl); --g-blur: 24px; --g-blur-r: 16px; --ring-hi: rgba(255, 255, 255, 1); --ring-hi2: rgba(255, 255, 255, .8); --ring-lo: rgba(41, 77, 110, .16);
    --in-hi: rgba(255, 255, 255, 1); --in-lo: rgba(41, 77, 110, .14); position: absolute; }
}
@media (min-width: 1024px) and (max-width: 1279px) { .b5 .site-header .header-search { width: 160px; } .b5 .site-header .primary-nav__link { padding-inline: 10px; } }
/* Hoja del menú móvil: panel de vidrio claro flotante; la página se ve desenfocada detrás, con velo suave */
.b5 .menu-sheet.mn1 { position: fixed; top: calc(var(--sheet-top, 68px) + 8px); right: 12px; bottom: 12px; left: 12px; border-radius: 28px;
  --g-rgb: 255, 255, 255; --g-a: .88; --g-a2: .88; --g-sheen: .5; --g-fg: var(--gray-900); --g-lens: url(#lg-lens-xl); --g-blur: 24px; --g-blur-r: 16px;
  --ring-hi: rgba(255, 255, 255, 1); --ring-hi2: rgba(255, 255, 255, .8); --ring-lo: rgba(41, 77, 110, .16); --in-hi: rgba(255, 255, 255, 1); --in-lo: rgba(41, 77, 110, .14); }
.b5 .menu-sheet.mn1 > * { position: relative; z-index: 3; }
.b5 .site-header::before { content: ""; position: fixed; inset: 0; background: rgba(15, 33, 51, .24); opacity: 0; pointer-events: none; transition: opacity var(--dur-base) var(--ease-out); }
.b5 .site-header:has(> .menu-sheet:not([hidden]))::before { opacity: 1; }

/* Sin backdrop-filter: tintes casi sólidos. «Reducir transparencia»: sólido, sin desenfoque ni refracción */
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  GL { --g-a2: var(--g-a); }
  .b5 .site-header .masthead__inner::after { --g-a: .9; --g-a2: .9; }
  .b5 .site-header .mega, .b5 .menu-sheet.mn1 { --g-a: .97; --g-a2: .97; }
}
@media (prefers-reduced-transparency: reduce) {
  GL { --g-a: 1; --g-a2: 1; -webkit-backdrop-filter: none; backdrop-filter: none; }
  GL_DIS { -webkit-backdrop-filter: none; backdrop-filter: none; }
  .b5 :is(.hb--sec, .hb--ico, .hb--ter):not(.hb--inv) :is(.hb__face, .hb__ico) { --g-rgb: 237, 242, 247; }
  .b5 .hb__face::after { content: none; }
}
@media (prefers-reduced-motion: reduce) { .b5 .hb__face::after { transform: none; } }
''').replace("RING_B", RING_B).replace("GL_DIS", GL_DIS).replace("GL ", GL + " ") + DIS.replace("§", "b5") + M('''
.b5 .hb@D .hb__face { --g-rgb: 235, 239, 243; --g-a: .8; --g-a2: .8; --g-sheen: 0; --ring-hi: rgba(41, 77, 110, .2); --ring-hi2: rgba(41, 77, 110, .12); --ring-lo: rgba(41, 77, 110, .1); color: var(--gray-400); }
.b5 .hb--inv@D .hb__face { --g-rgb: 15, 33, 51; --g-a: .4; --g-a2: .4; --ring-hi: rgba(255, 255, 255, .3); --ring-hi2: rgba(255, 255, 255, .2); --ring-lo: rgba(255, 255, 255, .1); color: rgba(255, 255, 255, .45); }
.b5 .hb--ter@D { color: var(--gray-400); }
.b5 .hb--ter@D .hb__ico { --g-sheen: 0; --ring-hi: rgba(41, 77, 110, .2); color: var(--gray-400); }
.b5 .hb--ter.hb--inv@D { color: rgba(255, 255, 255, .5); }
''')


# ============================================================================ 6 · Vidrio de la casa
G6 = (".b6 :is(.hb--pri, .hb--sec, .hb--ico) .hb__face, .b6 .hb--ter .hb__ico, .b6 .hb--ter.hb--inv .hb__face, "
      ".b6 .t1 :is(.hero-stage__sound, .hero-stage__pause), .b6 .t1 .hero-stage__poster .play, "
      ".b6 .site-header .masthead__inner::after, .b6 .site-header .mega, .b6 .menu-sheet.mn1, .b6 .site-header .header-search__field")
CSS6 = M('''
/* ===== 6 · Vidrio de la casa =====
   Vidrio esmerilado editorial, sin efectos de Apple: sin refracción, sin anillo cónico, sin destello
   curvo ni brillo que siga al puntero, y sin JS propio. Igual en Chrome, Safari y Firefox.
   Receta: backdrop-filter blur 16 px + saturate 1.5; tinte siempre azul de marca (brand-600, 700 o
   900 con alfa; en paneles claros, brand-50); filete claro uniforme de 1 px (blanco .32) y una línea
   de luz más fuerte solo arriba (1 px, blanco .6). Forma: el canto de la casa (var(--radius-ctrl)).
   Recurso propio: el canto rasgado de la cabecera azul (mismos puntos de clip-path) cierra la barra
   de vidrio y el megamenú; el barrido del primario en hover entra con borde rasgado; el activo del
   menú es la tira azul irregular de la casa sobre el vidrio.
   Contraste (texto blanco, peor fondo blanco detrás del vidrio): primario brand-600 .86 = 6,0:1
   (4,7:1 con el barrido); neutro brand-900 .74 = 7,0:1, hover brand-700 .8 = 6,1:1; Junior .96 =
   5,4:1 (4,9:1 con barrido); barra brand-900 .74 = 7,0:1. Paneles claros brand-50 .92 con negro
   detrás: gray-600 4,8:1 y brand-600 6,6:1. */
G6 {
  --g-rgb: 15, 33, 51; --g-a: .74; --g-line: .32; --g-top: .6;
  position: relative; isolation: isolate; border: 0; border-radius: var(--radius-ctrl); color: var(--g-fg, var(--white));
  background-color: rgba(var(--g-rgb), var(--g-a));
  -webkit-backdrop-filter: blur(16px) saturate(1.5); backdrop-filter: blur(16px) saturate(1.5);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, var(--g-top)), inset 0 0 0 1px rgba(255, 255, 255, var(--g-line)); }
.b6 :is(.hb--pri, .hb--sec, .hb--ico, .hb--ter) :is(.hb__face, .hb__ico), .b6 .t1 :is(.hero-stage__sound, .hero-stage__pause) {
  transition: transform var(--dur-fast) var(--ease-out), background-color var(--dur-fast) var(--ease-out); }
.b6 .hb__face { overflow: hidden; }
.b6 :is(.hb--pri, .hb--sec) .hb__face { gap: 10px; }
.b6 .hb@H .hb__ico > .icon:first-child { transform: translateX(3px); }
.b6 .hb--back@H .hb__ico > .icon:first-child { transform: translateX(-3px); }
.b6 .hb@H .hb__ico:has(use[href="#i-play-fill"], use[href="#i-pause-fill"], use[href*="speaker"], use[href*="magnifying"]) > .icon:first-child { transform: none; }
.b6 :is(.hb--pri, .hb--sec, .hb--ico, .hb--ter)@A .hb__face, .b6 .hb--ter@A .hb__ico { transform: scale(.98); }

/* Primario: vidrio azul de marca; en hover un barrido más claro (brand-300) entra con el borde rasgado */
.b6 .hb--pri .hb__face { --g-rgb: 41, 77, 110; --g-a: .92; }
.b6 .hb--pri.hb--inv .hb__face { --g-a: .86; }
.b6 .hb--pri.hb--jr .hb__face { --g-rgb: 200, 32, 47; --g-a: .96; }
.b6 .hb--pri .hb__face::before { content: ""; position: absolute; z-index: 0; top: 0; bottom: 0; left: 0; width: calc(100% + 16px); background: rgba(159, 186, 211, .2);
  clip-path: TEAR; transform: translateX(-101%); transition: transform var(--dur-base) var(--ease-out); pointer-events: none; }
.b6 .hb--pri:is(:hover, .is-hover, :active, .is-press) .hb__face::before { transform: none; }
/* Neutro sobre imagen: brand-900; hover aclara a brand-700 */
.b6 :is(.hb--sec, .hb--ico, .hb--ter).hb--inv :is(.hb__face, .hb__ico) { --g-rgb: 15, 33, 51; --g-a: .74; }
.b6 :is(.hb--sec, .hb--ico).hb--inv@H .hb__face, .b6 .hb--ter.hb--inv@H .hb__face { --g-rgb: 32, 62, 90; --g-a: .8; }
/* Sobre papel blanco: vidrio reforzado (tinte brand-600 leve, filete azul marcado, luz arriba) */
.b6 :is(.hb--sec, .hb--ico, .hb--ter):not(.hb--inv) :is(.hb__face, .hb__ico) { --g-rgb: 41, 77, 110; --g-a: .08; --g-fg: var(--brand-700);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 1), inset 0 0 0 1px rgba(41, 77, 110, .45); }
.b6 .hb--ico:not(.hb--inv) .hb__face { --g-fg: var(--gray-900); }
.b6 :is(.hb--sec, .hb--ico):not(.hb--inv)@H .hb__face, .b6 .hb--ter:not(.hb--inv)@H .hb__ico { --g-a: .14; }

/* Enlace de acción: texto y un cuadro de vidrio de 28 px con la flecha; sobre imagen, todo el enlace en vidrio */
.b6 .hb--ter { --ico: 16px; color: var(--brand-600); }
.b6 .hb--ter .hb__face { gap: 10px; }
.b6 .hb--ter .hb__ico { width: 28px; height: 28px; color: var(--brand-600); }
.b6 .hb--ter@H .hb__label { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 4px; }
.b6 .hb--ter.hb--inv { color: var(--white); }
.b6 .hb--ter.hb--inv .hb__face { min-height: 36px; padding: 0 4px 0 12px; }
.b6 .hb--ter.hb--inv .hb__ico { background: rgba(159, 186, 211, .18); -webkit-backdrop-filter: none; backdrop-filter: none; box-shadow: none; color: var(--white); }
.b6 .hb--ter.hb--inv@H .hb__label { text-decoration-color: var(--brand-300); }

/* Controles del video y play del póster: cuadros de vidrio con el canto de la casa */
.b6 .t1 .hero-stage__sound { padding-inline: 14px; }
.b6 .t1 .hero-stage__poster .play { --g-rgb: 41, 77, 110; --g-a: .86; }
.b6 .t1 :is(.hero-stage__sound, .hero-stage__pause):hover { --g-rgb: 32, 62, 90; --g-a: .8; }
.b6 .t1 :is(.hero-stage__sound, .hero-stage__pause):active { transform: scale(.98); }
.b6 .t1 .hero-stage__sound > *, .b6 .t1 .hero-stage__pause > * { position: relative; z-index: 1; }
.b6 .bx-onphoto { position: absolute; z-index: 3; }
.b6 .jf-photo .bx-onphoto { right: 12px; bottom: 12px; }
.b6 .sel-feat > .bx-onphoto { grid-area: auto; top: 16px; left: 16px; }

/* ===== Menú de vidrio de la casa =====
   Barra a ancho de contenedor, 8 px bajo el borde, con el canto de la casa arriba y el canto rasgado
   de la cabecera abajo (mismos puntos). El vidrio va en un pseudo-elemento para que el megamenú, hijo
   de la barra, pueda desenfocar la página. Arriba tinte brand-900 .74; al bajar (.is-compact) .88. */
.b6 .site-main { padding-top: 0; }
.b6 .site-header { --bar-h: 56px; }
.b6 .site-header.is-compact { --bar-h: 52px; }
.b6 .site-header .masthead { padding: 8px var(--page-margin) 0; background: transparent; }
.b6 .site-header .masthead::after { content: none; }
.b6 .site-header .masthead__inner { position: relative; isolation: isolate; max-width: calc(var(--container) - 2 * var(--page-margin-lg)); margin-inline: auto; padding-inline: 16px 6px; }
.b6 .site-header .masthead__inner::after { content: ""; position: absolute; inset: 0 0 -7px; z-index: -1; --g-a: .74; clip-path: RAGGED; }
.b6 .site-header.is-compact .masthead__inner::after { --g-a: .88; }
.b6 .site-header .masthead__inner > * { position: relative; z-index: 2; }
.b6 .site-header .masthead__inner > .primary-nav { position: static; }
.b6 .site-header .live-dot { border-radius: 50%; background: var(--brand-300); box-shadow: none; }
.b6 .site-header :is(.search-trigger, .menu-toggle, .masthead__logo, .primary-nav__link):focus-visible { outline: var(--focus-width) solid var(--white); outline-offset: 2px; }
.b6 .site-header :is(.search-trigger, .menu-toggle) { border-radius: var(--radius-ctrl); }
@media (max-width: 1023px) { .b6 .t1-stage { padding-top: 80px; } }
@media (min-width: 600px) { .b6 .site-header .masthead { padding-inline: var(--page-margin-sm); } }
@media (min-width: 1024px) {
  .b6 .site-header { --bar-h: 60px; --logo-h-lg: 28px; }
  .b6 .site-header.is-compact { --bar-h: 52px; --logo-h-lg: 24px; }
  .b6 .site-header .masthead { padding: 10px var(--page-margin-lg) 0; }
  .b6 .site-header .masthead__inner { padding-inline: 24px 10px; }
  .b6 .site-header .primary-nav { margin-inline: auto; }
  .b6 .site-header .primary-nav__link { padding-inline: 14px; color: var(--white); }
  /* Activo: la tira azul irregular de la casa (la de .hs-key) sobre el vidrio */
  .b6 .site-header .primary-nav__link[aria-current], .b6 .site-header .primary-nav__item.is-open > .primary-nav__link[aria-current],
  .b6 .site-header .primary-nav__link[aria-current]:hover { color: var(--white); }
  .b6 .site-header .primary-nav__link[aria-current]::before { background: var(--brand-600); }
  .b6 .site-header .primary-nav__link[aria-current]:hover::before { background: var(--brand-700); }
  .b6 .site-header .primary-nav__item.is-open > .primary-nav__link { background: transparent; color: var(--white); }
  /* Buscador: campo de vidrio con el canto de la casa y la tecla «/» */
  .b6 .site-header .header-search { width: 210px; }
  .b6 .site-header .header-search__field { height: 40px; padding: 0 6px 0 12px; --g-rgb: 159, 186, 211; --g-a: .14; --g-top: .45; --g-line: .3; }
  .b6 .site-header .header-search__field:focus-within { --g-line: .7; }
  .b6 .site-header .header-search__field > * { position: relative; z-index: 3; }
  .b6 .site-header .header-search__hint { border-radius: var(--radius-ctrl); color: var(--white); border-color: rgba(255, 255, 255, .6); }
  .b6 .site-header .header-search__input::placeholder { color: var(--white); }
  /* Megamenú: panel de vidrio claro (brand-50) bajo la barra, con el canto rasgado abajo */
  .b6 .site-header .mega { position: absolute; top: calc(100% + 12px); --g-rgb: 237, 242, 247; --g-a: .92; --g-fg: var(--gray-900); --g-line: .5; --g-top: 1;
    -webkit-backdrop-filter: blur(20px) saturate(1.5); backdrop-filter: blur(20px) saturate(1.5); clip-path: RAGGED; }
}
@media (min-width: 1024px) and (max-width: 1279px) { .b6 .site-header .header-search { width: 160px; } .b6 .site-header .primary-nav__link { padding-inline: 10px; } }
/* Hoja del menú móvil: panel de vidrio claro (brand-50) con el canto de la casa y velo suave detrás */
.b6 .menu-sheet.mn1 { position: fixed; top: calc(var(--sheet-top, 64px) + 12px); right: var(--page-margin); bottom: var(--page-margin); left: var(--page-margin);
  --g-rgb: 237, 242, 247; --g-a: .92; --g-fg: var(--gray-900); --g-line: .5; --g-top: 1; -webkit-backdrop-filter: blur(20px) saturate(1.5); backdrop-filter: blur(20px) saturate(1.5); }
.b6 .site-header::before { content: ""; position: fixed; inset: 0; background: rgba(15, 33, 51, .24); opacity: 0; pointer-events: none; transition: opacity var(--dur-base) var(--ease-out); }
.b6 .site-header:has(> .menu-sheet:not([hidden]))::before { opacity: 1; }

/* Sin backdrop-filter: casi sólido. «Reducir transparencia»: sólido y sin desenfoque */
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  G6 { --g-a: .94; }
  .b6 :is(.hb--sec, .hb--ico, .hb--ter):not(.hb--inv) :is(.hb__face, .hb__ico) { --g-rgb: 237, 242, 247; --g-a: 1; }
  .b6 .site-header .mega, .b6 .menu-sheet.mn1 { --g-a: .98; }
}
@media (prefers-reduced-transparency: reduce) {
  G6 { --g-a: 1; -webkit-backdrop-filter: none; backdrop-filter: none; }
  .b6 :is(.hb--sec, .hb--ico, .hb--ter):not(.hb--inv) :is(.hb__face, .hb__ico) { --g-rgb: 237, 242, 247; }
  .b6 .site-header .header-search__field { --g-rgb: 32, 62, 90; }
  .b6 .site-header .mega, .b6 .menu-sheet.mn1 { -webkit-backdrop-filter: none; backdrop-filter: none; }
}
''').replace("G6 ", G6 + " ").replace("TEAR", TEAR).replace("RAGGED", RAGGED) + DIS.replace("§", "b6") + M('''
.b6 .hb@D .hb__face { box-shadow: inset 0 0 0 1px var(--gray-200); }
.b6 .hb--inv@D .hb__face { box-shadow: inset 0 0 0 1px rgba(255, 255, 255, .2); background-color: rgba(15, 33, 51, .4); }
.b6 .hb@D .hb__face::before { content: none; }
.b6 .hb--ter@D { color: var(--gray-400); }
.b6 .hb--ter@D .hb__ico { box-shadow: inset 0 0 0 1px var(--gray-200); background-color: var(--gray-50); color: var(--gray-400); }
.b6 .hb--ter.hb--inv@D { color: rgba(255, 255, 255, .5); }
.b6 .hb--ter.hb--inv@D .hb__ico { background: transparent; color: inherit; }
''')


# ============================================================================ 7 · Flotante sólido
CSS7 = M('''
/* ===== 7 · Flotante sólido =====
   La forma de la opción 5 (barra en cápsula flotante, paneles flotantes, botones en cápsula y círculo)
   con color plano, sólido y fuerte: sin blur, sin transparencia en componentes, sin degradados, sin
   brillos. La elevación es un desplazamiento plano duro: una capa sólida 4 px debajo (box-shadow sin
   desenfoque), en brand-300 sobre lo oscuro y en brand-700 sobre lo claro.
   Paleta (tokens de la casa):
     brand-700 #203E5A  barra y paneles oscuros · blanco 11,1:1
     brand-600 #294D6E  primario, círculos de icono · blanco 8,8:1
     brand-800 #183148  secundario sobre imagen · blanco 13,0:1
     brand-300 #9FBAD3  placa de elevación sobre oscuro (8,1:1 frente a brand-900) y acentos sobre azul
     blanco             activo del menú, primario sobre oscuro, discos · brand-700 encima 11,1:1
     sel-300  #FCD116   solo en el bloque Selección (play sobre la foto) · gray-900 encima 12,9:1
     junior-600 #C8202F solo en botones de Junior · blanco 5,9:1
   Componentes frente a su fondo (1.4.11): barra brand-700 frente a blanco 11,1:1; su placa brand-300
   frente a la sala brand-900 8,1:1; contorno brand-600 frente a blanco 8,8:1. */
.b7 .hb__face { border-radius: var(--radius-round); background: var(--bg); color: var(--fg); border: 2px solid var(--bd, var(--bg));
  transition: transform var(--dur-fast) var(--ease-out), background-color var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out); }
.b7 .hb__ico { transition: transform var(--dur-base) var(--ease-out), background-color var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out); }
.b7 :is(.hb--pri, .hb--sec) .hb__face { gap: 12px; padding: 0 5px 0 var(--px); }
.b7 :is(.hb--pri, .hb--sec).hb--start .hb__face { padding: 0 var(--px) 0 5px; }
/* Disco sólido de otro color con la flecha o el play */
.b7 :is(.hb--pri, .hb--sec) .hb__ico { width: calc(var(--h) - 14px); height: calc(var(--h) - 14px); border-radius: 50%; background: var(--disc); color: var(--disc-fg); }
.b7 .hb@H .hb__ico { transform: translateX(3px); }
.b7 .hb--back@H .hb__ico { transform: translateX(-3px); }
.b7 .hb--ico@H .hb__ico { transform: none; }
.b7 .hb--ico@H .hb__ico > .icon:first-child { transform: translateX(2px); }
.b7 .hb--ico.hb--back@H .hb__ico > .icon:first-child { transform: translateX(-2px); }
.b7 .hb--ico@H .hb__ico:has(use[href="#i-play-fill"], use[href="#i-pause-fill"], use[href*="speaker"], use[href*="magnifying"]) > .icon:first-child { transform: none; }
.b7 :is(.hb--pri, .hb--sec, .hb--ico, .hb--ter)@A .hb__face { transform: scale(.97); }
.b7 .hb@F .hb__face { outline-offset: 3px; }
.b7 .hb--ico .hb__face { border-radius: 50%; }

/* Primario: azul de marca intenso, disco blanco con la flecha azul; hover oscurece y el disco avanza */
.b7 .hb--pri { --bg: var(--brand-600); --fg: var(--white); --disc: var(--white); --disc-fg: var(--brand-600); }
.b7 .hb--pri@H { --bg: var(--brand-700); --disc-fg: var(--brand-700); }
.b7 .hb--pri@A { --bg: var(--brand-800); }
/* Sobre oscuro o imagen: blanco con texto azul y disco azul */
.b7 .hb--pri.hb--inv { --bg: var(--white); --fg: var(--brand-700); --disc: var(--brand-600); --disc-fg: var(--white); }
.b7 .hb--pri.hb--inv@H { --bg: var(--brand-50); --disc: var(--brand-700); }
.b7 .hb--pri.hb--inv@A { --bg: var(--brand-100); }
/* Junior: el rojo del club, solo aquí */
.b7 .hb--pri.hb--jr { --bg: var(--junior-600); --fg: var(--white); --disc: var(--white); --disc-fg: var(--junior-600); }
.b7 .hb--pri.hb--jr@H { --bg: var(--junior-700); --disc-fg: var(--junior-700); }
/* Secundario: contorno grueso de 2 px que se invierte (se llena) en hover */
.b7 .hb--sec { --bg: var(--white); --bd: var(--brand-600); --fg: var(--brand-700); --disc: var(--brand-600); --disc-fg: var(--white); }
.b7 .hb--sec@H { --bg: var(--brand-600); --fg: var(--white); --disc: var(--white); --disc-fg: var(--brand-600); }
.b7 .hb--sec@A { --bg: var(--brand-700); --bd: var(--brand-700); --fg: var(--white); --disc: var(--white); --disc-fg: var(--brand-700); }
.b7 .hb--sec.hb--inv { --bg: var(--brand-800); --bd: var(--white); --fg: var(--white); --disc: var(--white); --disc-fg: var(--brand-800); }
.b7 .hb--sec.hb--inv@H { --bg: var(--white); --fg: var(--brand-800); --disc: var(--brand-700); --disc-fg: var(--white); }
.b7 .hb--sec.hb--inv@A { --bg: var(--brand-50); --fg: var(--brand-800); --disc: var(--brand-700); --disc-fg: var(--white); }
/* Icono: círculo sólido azul (blanco sobre oscuro) */
.b7 .hb--ico { --bg: var(--brand-600); --fg: var(--white); }
.b7 .hb--ico@H { --bg: var(--brand-700); }
.b7 .hb--ico@A { --bg: var(--brand-800); }
.b7 .hb--ico.hb--inv { --bg: var(--white); --fg: var(--brand-700); }
.b7 .hb--ico.hb--inv@H { --bg: var(--brand-100); }
/* Enlace de acción: subrayado sólido grueso (3 px) y flecha; sobre imagen, cápsula sólida brand-800 */
.b7 .hb--ter { color: var(--brand-700); }
.b7 .hb--ter .hb__face { --bg: transparent; border: 0; }
.b7 .hb--ter .hb__label { text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: 6px; text-decoration-color: var(--brand-300); }
.b7 .hb--ter@H .hb__label { text-decoration-color: var(--brand-600); }
.b7 .hb--ter .hb__ico { color: var(--brand-600); }
.b7 .hb--ter@H .hb__ico { transform: translateX(3px); }
.b7 .hb--ter.hb--inv { color: var(--white); }
.b7 .hb--ter.hb--inv .hb__face { --bg: var(--brand-800); min-height: 36px; padding: 0 14px; border-radius: var(--radius-round); }
.b7 .hb--ter.hb--inv .hb__label { text-decoration-color: var(--brand-300); text-underline-offset: 5px; text-decoration-thickness: 2px; }
.b7 .hb--ter.hb--inv@H .hb__label { text-decoration-color: var(--white); }
.b7 .hb--ter.hb--inv .hb__ico { color: var(--brand-300); }
/* Deshabilitado: gris sólido */
.b7 .hb@D .hb__face { --bg: var(--gray-100); --bd: var(--gray-200); --fg: var(--gray-400); --disc: var(--gray-200); --disc-fg: var(--gray-400); transform: none; }
.b7 .hb--inv@D .hb__face { --bg: var(--brand-800); --bd: var(--gray-600); --fg: var(--gray-400); --disc: var(--gray-600); --disc-fg: var(--brand-800); }
.b7 .hb--ter@D { color: var(--gray-400); }
.b7 .hb--ter@D .hb__label { text-decoration-color: var(--gray-200); }
.b7 .hb--ter@D .hb__ico { color: var(--gray-400); }
.b7 .hb--ter@D .hb__face { --bg: transparent; --bd: transparent; }
.b7 .hb--ter.hb--inv@D .hb__face { --bg: var(--brand-800); --bd: var(--brand-800); }
.b7 .hb@D :is(.hb__face, .hb__ico) { transform: none; }

/* Controles del video: cápsula y círculo blancos con azul; play del póster en círculo azul con disco */
.b7 .t1 :is(.hero-stage__sound, .hero-stage__pause) { border: 0; background: var(--white); color: var(--brand-700); }
.b7 .t1 .hero-stage__sound { border-radius: var(--radius-round); padding-inline: 16px; }
.b7 .t1 .hero-stage__pause { border-radius: 50%; }
.b7 .t1 :is(.hero-stage__sound, .hero-stage__pause):hover { background: var(--brand-100); }
.b7 .t1 :is(.hero-stage__sound, .hero-stage__pause):active { transform: scale(.97); }
.b7 .t1 :is(.hero-stage__sound, .hero-stage__pause):focus-visible { outline-color: var(--white); outline-offset: 3px; }
.b7 .t1 .hero-stage__poster .play { background: var(--brand-600); color: var(--white); border: 3px solid var(--white); }
.b7 .t1 .hero-stage__poster:hover .play { background: var(--brand-700); }
.b7 .bx-onphoto { position: absolute; z-index: 3; }
.b7 .jf-photo .bx-onphoto { right: 12px; bottom: 12px; }
.b7 .sel-feat > .bx-onphoto { grid-area: auto; top: 16px; left: 16px; }
/* Selección: el amarillo de la camiseta, solo en su bloque */
.b7 .sel .bx-onphoto { --bg: var(--sel-300); --fg: var(--gray-900); }
.b7 .sel .bx-onphoto@H { --bg: var(--white); }

/* ===== Menú flotante sólido =====
   Barra: cápsula brand-700 separada 12 px (14 en escritorio) de los bordes, con placa brand-300 de 4 px
   debajo. Sobre la sala oscura del hero la placa la recorta; sobre papel blanco la recorta la propia
   barra (11,1:1). Activo: cápsula blanca con texto brand-700. Buscador: cápsula blanca con «/». */
.b7 .site-main { padding-top: 0; }
.b7 .site-header { --bar-h: 56px; }
.b7 .site-header.is-compact { --bar-h: 52px; }
.b7 .site-header .masthead { padding: 12px 12px 4px; background: transparent; }
.b7 .site-header .masthead::after { content: none; }
.b7 .site-header .masthead__inner { position: relative; max-width: calc(var(--container) - 2 * var(--page-margin-lg)); margin-inline: auto; padding-inline: 18px 6px;
  border-radius: var(--radius-round); background: var(--brand-700); box-shadow: 0 4px 0 0 var(--brand-300); }
.b7 .site-header .live-dot { border-radius: 50%; background: var(--brand-300); box-shadow: none; }
.b7 .site-header :is(.search-trigger, .menu-toggle, .masthead__logo, .primary-nav__link):focus-visible { outline: var(--focus-width) solid var(--white); outline-offset: 2px; }
.b7 .site-header .search-trigger { background: var(--brand-600); }
.b7 .site-header .menu-toggle { min-height: 44px; padding-inline: 14px; border-radius: var(--radius-round); background: var(--white); color: var(--brand-700); }
.b7 .site-header .menu-toggle:hover { background: var(--brand-100); }
@media (max-width: 1023px) {
  .b7 .t1-stage { padding-top: 88px; }
  .b7 .site-header .masthead__tools { gap: 8px; }
}
@media (min-width: 1024px) {
  .b7 .site-header { --bar-h: 60px; --logo-h-lg: 28px; }
  .b7 .site-header.is-compact { --bar-h: 52px; --logo-h-lg: 24px; }
  .b7 .site-header .masthead { padding: 14px var(--page-margin-lg) 4px; }
  .b7 .site-header .masthead__inner { padding-inline: 24px 10px; }
  .b7 .site-header .primary-nav { margin-inline: auto; }
  .b7 .site-header .primary-nav__link { padding-inline: 14px; color: var(--white); }
  .b7 .site-header .primary-nav__link::before, .b7 .site-header .primary-nav__link:not([aria-current])::before { content: ""; position: absolute; z-index: -1; top: 50%; right: 4px; left: 4px; height: 38px;
    translate: 0 -50%; rotate: 0deg; clip-path: none; border-radius: var(--radius-round); background: transparent; transition: background-color var(--dur-fast) var(--ease-out); }
  .b7 .site-header .primary-nav__link:not([aria-current]):hover::before, .b7 .site-header .primary-nav__item.is-open > .primary-nav__link:not([aria-current])::before { background: var(--brand-600); }
  .b7 .site-header .primary-nav__item.is-open > .primary-nav__link { background: transparent; color: var(--white); }
  .b7 .site-header .primary-nav__link[aria-current], .b7 .site-header .primary-nav__item.is-open > .primary-nav__link[aria-current],
  .b7 .site-header .primary-nav__link[aria-current]:hover { color: var(--brand-700); }
  .b7 .site-header .primary-nav__link[aria-current]::before { background: var(--white); }
  .b7 .site-header .header-search { width: 220px; }
  .b7 .site-header .header-search__field { height: 40px; padding: 0 6px 0 14px; border: 0; border-radius: var(--radius-round); background: var(--white); color: var(--gray-900); }
  .b7 .site-header .header-search__field:focus-within { outline: var(--focus-width) solid var(--brand-300); outline-offset: 2px; }
  .b7 .site-header .header-search__input { color: var(--gray-900); }
  .b7 .site-header .header-search__input::placeholder { color: var(--gray-600); }
  .b7 .site-header .header-search__hint { border: 0; border-radius: var(--radius-round); padding: 2px 9px; background: var(--brand-700); color: var(--white); }
  /* Megamenú: panel de papel con filete brand-700 de 2 px y placa dura brand-700, separado de la barra */
  .b7 .site-header .mega { top: calc(100% + 16px); border: 2px solid var(--brand-700); border-radius: 24px; background: var(--white); box-shadow: 6px 6px 0 0 var(--brand-700); }
  .b7 .site-header .mega a:hover { color: var(--brand-600); }
  .b7 .site-header .mega a:focus-visible { outline: var(--focus-width) solid var(--brand-600); outline-offset: 2px; }
}
@media (min-width: 1024px) and (max-width: 1279px) { .b7 .site-header .header-search { width: 160px; } .b7 .site-header .primary-nav__link { padding-inline: 10px; } }
/* Hoja del menú móvil: panel flotante de papel con filete y placa brand-700; velo sólido de baja opacidad */
.b7 .menu-sheet.mn1 { top: calc(var(--sheet-top, 72px) + 12px); right: 16px; bottom: 20px; left: 12px; border: 2px solid var(--brand-700); border-radius: 24px;
  background: var(--white); box-shadow: 4px 4px 0 0 var(--brand-700); }
.b7 .site-header::before { content: ""; position: fixed; inset: 0; background: rgba(15, 33, 51, .5); opacity: 0; pointer-events: none; transition: opacity var(--dur-base) var(--ease-out); }
.b7 .site-header:has(> .menu-sheet:not([hidden]))::before { opacity: 1; }
''')


# ============================================================================ 8 a 11 · Flotantes planos
# Una plantilla y cuatro paletas. Reglas comunes: cada componente es UN color sólido (sin borde, sin
# placa, sin contorno, sin disco blanco); nada blanco como relleno; flotan por margen, contraste de
# color y tamaño. Solo la 11 lleva sombra ambiente baja y neutra.
AMB = "0 12px 32px rgba(15, 33, 51, .18)"      # barra y paneles (solo 11)
AMB_S = "0 6px 16px rgba(15, 33, 51, .18)"     # botones (solo 11)


def flat_css(n, P, note, shadow=False):
    c = f"b{n}"
    vars_ = "; ".join(f"--{k}: {v}" for k, v in P.items())
    sh = (lambda v: f" box-shadow: {v};") if shadow else (lambda v: "")
    css = f'''
/* ===== {n} · {note} ===== */
.{c} {{ {vars_}; }}
.{c} .hb__face {{ border: 0; border-radius: var(--radius-round); background: var(--bg); color: var(--fg);
  transition: transform var(--dur-fast) var(--ease-out), background-color var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out); }}
.{c} :is(.hb--pri, .hb--sec, .hb--ico) .hb__face {{{sh(AMB_S)} }}
.{c} .hb__ico {{ transition: transform var(--dur-base) var(--ease-out), background-color var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out); }}
.{c} :is(.hb--pri, .hb--sec) .hb__face {{ gap: 12px; padding: 0 6px 0 var(--px); }}
.{c} :is(.hb--pri, .hb--sec).hb--start .hb__face {{ padding: 0 var(--px) 0 6px; }}
.{c} :is(.hb--pri, .hb--sec) .hb__ico {{ width: calc(var(--h) - 12px); height: calc(var(--h) - 12px); border-radius: 50%; background: var(--disc); color: var(--disc-fg); }}
.{c} .hb@H .hb__ico {{ transform: translateX(3px); }}
.{c} .hb--back@H .hb__ico {{ transform: translateX(-3px); }}
.{c} .hb--ico@H .hb__ico {{ transform: none; }}
.{c} .hb--ico@H .hb__ico > .icon:first-child {{ transform: translateX(2px); }}
.{c} .hb--ico.hb--back@H .hb__ico > .icon:first-child {{ transform: translateX(-2px); }}
.{c} .hb--ico@H .hb__ico:has(use[href="#i-play-fill"], use[href="#i-pause-fill"], use[href*="speaker"], use[href*="magnifying"]) > .icon:first-child {{ transform: none; }}
.{c} :is(.hb--pri, .hb--sec, .hb--ico, .hb--ter)@A .hb__face {{ transform: scale(.97); }}
.{c} .hb@F .hb__face {{ outline-offset: 3px; }}
.{c} .hb--ico .hb__face {{ border-radius: 50%; }}
/* Primario */
.{c} .hb--pri {{ --bg: var(--pri); --fg: var(--pri-fg); --disc: var(--pri-disc); --disc-fg: var(--pri-disc-fg); }}
.{c} .hb--pri@H {{ --bg: var(--pri-h); --fg: var(--pri-h-fg); --disc: var(--pri-h-disc); --disc-fg: var(--pri-h-disc-fg); }}
.{c} .hb--pri.hb--inv {{ --bg: var(--ipri); --fg: var(--ipri-fg); --disc: var(--ipri-disc); --disc-fg: var(--ipri-disc-fg); }}
.{c} .hb--pri.hb--inv@H {{ --bg: var(--ipri-h); --fg: var(--ipri-h-fg); --disc: var(--ipri-h-disc); --disc-fg: var(--ipri-h-disc-fg); }}
/* Junior: el rojo del club, solo aquí; disco tonal junior-700 */
.{c} .hb--pri.hb--jr, .{c} .hb--pri.hb--jr.hb--inv {{ --bg: var(--junior-600); --fg: var(--white); --disc: var(--junior-700); --disc-fg: var(--white); }}
.{c} .hb--pri.hb--jr@H, .{c} .hb--pri.hb--jr.hb--inv@H {{ --bg: var(--junior-700); --disc: var(--junior-600); }}
/* Secundario */
.{c} .hb--sec {{ --bg: var(--sec); --fg: var(--sec-fg); --disc: var(--sec-disc); --disc-fg: var(--sec-disc-fg); }}
.{c} .hb--sec@H {{ --bg: var(--sec-h); --fg: var(--sec-h-fg); }}
.{c} .hb--sec.hb--inv {{ --bg: var(--isec); --fg: var(--isec-fg); --disc: var(--isec-disc); --disc-fg: var(--isec-disc-fg); }}
.{c} .hb--sec.hb--inv@H {{ --bg: var(--isec-h); --fg: var(--isec-h-fg); }}
/* Icono: círculo sólido */
.{c} .hb--ico {{ --bg: var(--icn); --fg: var(--icn-fg); }}
.{c} .hb--ico@H {{ --bg: var(--icn-h); --fg: var(--icn-h-fg); }}
.{c} .hb--ico.hb--inv {{ --bg: var(--iicn); --fg: var(--iicn-fg); }}
.{c} .hb--ico.hb--inv@H {{ --bg: var(--iicn-h); --fg: var(--iicn-h-fg); }}
/* Enlace de acción: subrayado sólido de 3 px y flecha; sobre imagen, en cápsula de un color */
.{c} .hb--ter {{ color: var(--ter-fg); }}
.{c} .hb--ter .hb__face {{ --bg: transparent; }}
.{c} .hb--ter .hb__label {{ text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: 6px; text-decoration-color: var(--ter-line); }}
.{c} .hb--ter@H .hb__label {{ text-decoration-color: var(--ter-line-h); }}
.{c} .hb--ter .hb__ico {{ color: var(--ter-ico); }}
.{c} .hb--ter@H .hb__ico {{ transform: translateX(3px); }}
.{c} .hb--ter.hb--inv {{ color: var(--iter-fg); }}
.{c} .hb--ter.hb--inv .hb__face {{ --bg: var(--iter); min-height: 36px; padding: 0 14px; }}
.{c} .hb--ter.hb--inv .hb__label {{ text-decoration-color: var(--iter-line); text-decoration-thickness: 2px; text-underline-offset: 5px; }}
.{c} .hb--ter.hb--inv@H .hb__label {{ text-decoration-color: var(--iter-fg); }}
.{c} .hb--ter.hb--inv .hb__ico {{ color: var(--iter-ico); }}
/* Deshabilitado: un color sólido apagado */
.{c} .hb@D .hb__face {{ --bg: var(--gray-100); --fg: var(--gray-400); --disc: var(--gray-200); --disc-fg: var(--gray-400); transform: none; box-shadow: none; }}
.{c} .hb--inv@D .hb__face {{ --bg: var(--dis-inv); --fg: var(--dis-inv-fg); --disc: var(--dis-inv-disc); --disc-fg: var(--dis-inv-fg); }}
.{c} .hb--ter@D {{ color: var(--gray-400); }}
.{c} .hb--ter@D .hb__face {{ --bg: transparent; }}
.{c} .hb--ter@D .hb__label {{ text-decoration-color: var(--gray-200); }}
.{c} .hb--ter@D .hb__ico {{ color: var(--gray-400); }}
.{c} .hb--ter.hb--inv@D {{ color: var(--dis-inv-fg); }}
.{c} .hb--ter.hb--inv@D .hb__face {{ --bg: var(--dis-inv); }}
.{c} .hb--ter.hb--inv@D .hb__label {{ text-decoration-color: var(--dis-inv-fg); }}
.{c} .hb@D :is(.hb__face, .hb__ico) {{ transform: none; }}

/* Controles del video (icono sobre oscuro) y play del póster (primario sobre oscuro) */
.{c} .t1 :is(.hero-stage__sound, .hero-stage__pause) {{ border: 0; background: var(--iicn); color: var(--iicn-fg);{sh(AMB_S)} }}
.{c} .t1 .hero-stage__sound {{ border-radius: var(--radius-round); padding-inline: 16px; }}
.{c} .t1 .hero-stage__pause {{ border-radius: 50%; }}
.{c} .t1 :is(.hero-stage__sound, .hero-stage__pause):hover {{ background: var(--iicn-h); color: var(--iicn-h-fg); }}
.{c} .t1 :is(.hero-stage__sound, .hero-stage__pause):active {{ transform: scale(.97); }}
.{c} .t1 :is(.hero-stage__sound, .hero-stage__pause):focus-visible {{ outline: var(--focus-width) solid var(--white); outline-offset: 3px; }}
.{c} .t1 .hero-stage__poster .play {{ border: 0; background: var(--ipri); color: var(--ipri-fg); }}
.{c} .t1 .hero-stage__poster:hover .play {{ background: var(--ipri-h); color: var(--ipri-h-fg); }}
.{c} .bx-onphoto {{ position: absolute; z-index: 3; }}
.{c} .jf-photo .bx-onphoto {{ right: 12px; bottom: 12px; }}
.{c} .sel-feat > .bx-onphoto {{ grid-area: auto; top: 16px; left: 16px; }}

/* ===== Menú flotante ===== */
.{c} .site-main {{ padding-top: 0; }}
.{c} .site-header {{ --bar-h: 56px; }}
.{c} .site-header.is-compact {{ --bar-h: 52px; }}
.{c} .site-header .masthead {{ padding: 12px 12px 0; background: transparent; }}
.{c} .site-header .masthead::after {{ content: none; }}
.{c} .site-header .masthead__inner {{ position: relative; max-width: calc(var(--container) - 2 * var(--page-margin-lg)); margin-inline: auto; padding-inline: 18px 6px;
  border-radius: var(--radius-round); background: var(--bar); color: var(--bar-fg);{sh(AMB)} }}
.{c} .site-header .live-dot {{ border-radius: 50%; background: var(--dot); box-shadow: none; }}
.{c} .site-header :is(.search-trigger, .menu-toggle, .masthead__logo, .primary-nav__link):focus-visible {{ outline: var(--focus-width) solid var(--white); outline-offset: 2px; }}
.{c} .site-header .search-trigger {{ background: var(--srch); color: var(--srch-fg); }}
.{c} .site-header .menu-toggle {{ min-height: 44px; padding-inline: 14px; border-radius: var(--radius-round); background: var(--act); color: var(--act-fg); }}
.{c} .site-header .menu-toggle:hover {{ background: var(--act-h); }}
@media (max-width: 1023px) {{
  .{c} .t1-stage {{ padding-top: 84px; }}
  .{c} .site-header .masthead__tools {{ gap: 8px; }}
}}
@media (min-width: 1024px) {{
  .{c} .site-header {{ --bar-h: 60px; --logo-h-lg: 28px; }}
  .{c} .site-header.is-compact {{ --bar-h: 52px; --logo-h-lg: 24px; }}
  .{c} .site-header .masthead {{ padding: 14px var(--page-margin-lg) 0; }}
  .{c} .site-header .masthead__inner {{ padding-inline: 24px 10px; }}
  .{c} .site-header .primary-nav {{ margin-inline: auto; }}
  .{c} .site-header .primary-nav__link {{ padding-inline: 14px; color: var(--bar-fg); }}
  .{c} .site-header .primary-nav__link::before, .{c} .site-header .primary-nav__link:not([aria-current])::before {{ content: ""; position: absolute; z-index: -1; top: 50%; right: 4px; left: 4px; height: 38px;
    translate: 0 -50%; rotate: 0deg; clip-path: none; border-radius: var(--radius-round); background: transparent; transition: background-color var(--dur-fast) var(--ease-out); }}
  .{c} .site-header .primary-nav__link:not([aria-current]):hover::before, .{c} .site-header .primary-nav__item.is-open > .primary-nav__link:not([aria-current])::before {{ background: var(--nav-h); }}
  .{c} .site-header .primary-nav__item.is-open > .primary-nav__link {{ background: transparent; color: var(--bar-fg); }}
  .{c} .site-header .primary-nav__link[aria-current], .{c} .site-header .primary-nav__item.is-open > .primary-nav__link[aria-current],
  .{c} .site-header .primary-nav__link[aria-current]:hover {{ color: var(--act-fg); }}
  .{c} .site-header .primary-nav__link[aria-current]::before {{ background: var(--act); }}
  .{c} .site-header .primary-nav__link[aria-current]:hover::before {{ background: var(--act-h); }}
  .{c} .site-header .header-search {{ width: 220px; }}
  .{c} .site-header .header-search__field {{ height: 40px; padding: 0 6px 0 14px; border: 0; border-radius: var(--radius-round); background: var(--srch); color: var(--srch-fg); }}
  .{c} .site-header .header-search__field:focus-within {{ outline: var(--focus-width) solid var(--white); outline-offset: 2px; }}
  .{c} .site-header .header-search__input {{ color: var(--srch-fg); }}
  .{c} .site-header .header-search__input::placeholder {{ color: var(--srch-ph); }}
  .{c} .site-header .header-search__hint {{ border: 0; border-radius: var(--radius-round); padding: 2px 9px; background: var(--kbd); color: var(--kbd-fg); }}
  /* Megamenú: panel flotante de un color, separado de la barra */
  .{c} .site-header .mega {{ top: calc(100% + 14px); border-radius: 24px; background: var(--panel); color: var(--panel-fg);{sh(AMB)} }}
}}
@media (min-width: 1024px) and (max-width: 1279px) {{ .{c} .site-header .header-search {{ width: 160px; }} .{c} .site-header .primary-nav__link {{ padding-inline: 10px; }} }}
/* Contenido del megamenú sobre el panel de color: texto claro, apagados en --panel-muted, filetes internos en --panel-line */
.{c} .site-header .mega :is(a, p, span, h2, h3, h4, li, time) {{ color: inherit; }}
.{c} .site-header .mega :is(.mega-feature__meta, .mega-headline__dek, .mega-fixture__day, .mega-fixture__time, .mega-profile__role, .mega-match__note, .mega-feature__label, .mega__col > p, .mega__col > h3) {{ color: var(--panel-muted); }}
.{c} .site-header .mega * {{ border-color: var(--panel-line); }}
.{c} .site-header .mega a:hover {{ color: var(--panel-hover); }}
.{c} .site-header .mega :is(h2, h3) .icon, .{c} .site-header .mega a > .icon {{ color: var(--panel-hover); }}
.{c} .site-header .mega a:focus-visible {{ outline: var(--focus-width) solid var(--white); outline-offset: 2px; }}
.{c} .site-header .mega .btn {{ border: 0; border-radius: var(--radius-round); background: var(--isec); color: var(--isec-fg); }}
.{c} .site-header .mega .btn:hover {{ background: var(--isec-h); color: var(--isec-h-fg); }}
/* Hoja del menú móvil: panel flotante de un color con margen a los bordes; velo sólido de baja opacidad */
.{c} .menu-sheet.mn1 {{ top: calc(var(--sheet-top, 68px) + 12px); right: 12px; bottom: 12px; left: 12px; border-radius: 24px; background: var(--panel); color: var(--panel-fg);{sh(AMB)} }}
.{c} .menu-sheet.mn1 :is(a, button, p, span, input, h2, h3) {{ color: inherit; }}
.{c} .menu-sheet.mn1 * {{ border-color: var(--panel-line); }}
.{c} .menu-sheet.mn1 :is(.mn1-search__input)::placeholder {{ color: var(--panel-muted); }}
.{c} .menu-sheet.mn1 .mn1-glabel {{ color: var(--panel-muted); }}
.{c} .menu-sheet.mn1 :is(a, button):focus-visible {{ outline-color: var(--white); }}
.{c} .menu-sheet.mn1 .mn1-name[aria-current] .mn1-word, .{c} .menu-sheet.mn1 .mn1-name[aria-current]:hover .mn1-word {{ background: var(--act); color: var(--act-fg); }}
.{c} .menu-sheet.mn1 .mn1-sec:has(.mn1-tog[aria-expanded="true"]) .mn1-word {{ color: var(--panel-hover); }}
.{c} .menu-sheet.mn1 :is(.mn1-sub, .mn1-search__btn):hover {{ color: var(--panel-hover); }}
.{c} .site-header::before {{ content: ""; position: fixed; inset: 0; background: rgba(15, 33, 51, .5); opacity: 0; pointer-events: none; transition: opacity var(--dur-base) var(--ease-out); }}
.{c} .site-header:has(> .menu-sheet:not([hidden]))::before {{ opacity: 1; }}
'''
    return M(css)


W, G9 = "var(--white)", "var(--gray-900)"
B = lambda t: f"var(--brand-{t})"
Y = "var(--sel-300)"
DARK_PANEL = lambda panel, muted, line, hover: dict(panel=panel, **{"panel-fg": W, "panel-muted": muted, "panel-line": line, "panel-hover": hover})

P8 = dict(bar=B(800), **{"bar-fg": W}, dot=B(300), **{"nav-h": B(700)}, act=B(600), **{"act-fg": W, "act-h": B(700)},
          srch=B(900), **{"srch-fg": W, "srch-ph": B(100), "kbd": B(600), "kbd-fg": W},
          **DARK_PANEL(B(800), B(100), B(700), B(300)),
          pri=B(600), **{"pri-fg": W, "pri-disc": B(800), "pri-disc-fg": W, "pri-h": B(700), "pri-h-fg": W, "pri-h-disc": B(900), "pri-h-disc-fg": W,
                         "ipri": B(600), "ipri-fg": W, "ipri-disc": B(900), "ipri-disc-fg": W, "ipri-h": B(700), "ipri-h-fg": W, "ipri-h-disc": B(900), "ipri-h-disc-fg": W},
          sec=B(100), **{"sec-fg": B(700), "sec-disc": B(600), "sec-disc-fg": W, "sec-h": B(300), "sec-h-fg": B(900),
                         "isec": B(700), "isec-fg": W, "isec-disc": B(900), "isec-disc-fg": W, "isec-h": B(600), "isec-h-fg": W},
          icn=B(100), **{"icn-fg": B(700), "icn-h": B(300), "icn-h-fg": B(900), "iicn": B(700), "iicn-fg": W, "iicn-h": B(600), "iicn-h-fg": W},
          **{"ter-fg": B(700), "ter-line": B(300), "ter-line-h": B(600), "ter-ico": B(600), "iter": B(800), "iter-fg": W, "iter-line": B(300), "iter-ico": B(300),
             "dis-inv": B(800), "dis-inv-fg": "var(--gray-400)", "dis-inv-disc": B(700)})

P9 = dict(**{"sel-300": "#FCD116"}, bar=B(800), **{"bar-fg": W}, dot=Y, **{"nav-h": B(700)}, act=Y, **{"act-fg": G9, "act-h": B(100)},
          srch=B(700), **{"srch-fg": W, "srch-ph": B(100), "kbd": Y, "kbd-fg": G9},
          **DARK_PANEL(B(700), B(100), B(600), Y),
          pri=Y, **{"pri-fg": G9, "pri-disc": B(900), "pri-disc-fg": Y, "pri-h": B(900), "pri-h-fg": Y, "pri-h-disc": Y, "pri-h-disc-fg": B(900),
                    "ipri": Y, "ipri-fg": G9, "ipri-disc": B(900), "ipri-disc-fg": Y, "ipri-h": B(900), "ipri-h-fg": Y, "ipri-h-disc": Y, "ipri-h-disc-fg": B(900)},
          sec=B(900), **{"sec-fg": W, "sec-disc": B(700), "sec-disc-fg": Y, "sec-h": B(700), "sec-h-fg": W,
                         "isec": B(600), "isec-fg": W, "isec-disc": B(800), "isec-disc-fg": Y, "isec-h": B(700), "isec-h-fg": W},
          icn=B(900), **{"icn-fg": Y, "icn-h": Y, "icn-h-fg": G9, "iicn": Y, "iicn-fg": G9, "iicn-h": B(900), "iicn-h-fg": Y},
          **{"ter-fg": B(900), "ter-line": Y, "ter-line-h": B(900), "ter-ico": B(900), "iter": B(700), "iter-fg": W, "iter-line": Y, "iter-ico": Y,
             "dis-inv": B(800), "dis-inv-fg": "var(--gray-400)", "dis-inv-disc": B(700)})

P10 = dict(bar=G9, **{"bar-fg": W}, dot=B(300), **{"nav-h": "var(--gray-700)"}, act=B(300), **{"act-fg": G9, "act-h": B(100)},
           srch="var(--gray-700)", **{"srch-fg": W, "srch-ph": "var(--gray-200)", "kbd": G9, "kbd-fg": W},
           **DARK_PANEL(G9, "var(--gray-200)", "var(--gray-700)", B(300)),
           pri=G9, **{"pri-fg": W, "pri-disc": B(300), "pri-disc-fg": G9, "pri-h": "var(--gray-700)", "pri-h-fg": W, "pri-h-disc": B(300), "pri-h-disc-fg": G9,
                      "ipri": B(300), "ipri-fg": G9, "ipri-disc": G9, "ipri-disc-fg": B(300), "ipri-h": "var(--gray-700)", "ipri-h-fg": W, "ipri-h-disc": B(300), "ipri-h-disc-fg": G9},
           sec="var(--gray-700)", **{"sec-fg": W, "sec-disc": G9, "sec-disc-fg": B(300), "sec-h": G9, "sec-h-fg": W,
                                     "isec": G9, "isec-fg": W, "isec-disc": "var(--gray-700)", "isec-disc-fg": B(300), "isec-h": "var(--gray-700)", "isec-h-fg": W},
           icn=G9, **{"icn-fg": W, "icn-h": "var(--gray-700)", "icn-h-fg": W, "iicn": G9, "iicn-fg": B(300), "iicn-h": B(300), "iicn-h-fg": G9},
           **{"ter-fg": G9, "ter-line": B(300), "ter-line-h": G9, "ter-ico": G9, "iter": G9, "iter-fg": W, "iter-line": B(300), "iter-ico": B(300),
              "dis-inv": "var(--gray-700)", "dis-inv-fg": "var(--gray-400)", "dis-inv-disc": G9})

P11 = dict(bar=B(600), **{"bar-fg": W}, dot=B(300), **{"nav-h": B(700)}, act=B(300), **{"act-fg": B(900), "act-h": B(100)},
           srch=B(700), **{"srch-fg": W, "srch-ph": B(100), "kbd": B(900), "kbd-fg": W},
           **DARK_PANEL(B(800), B(100), B(700), B(300)),
           pri=B(600), **{"pri-fg": W, "pri-disc": B(800), "pri-disc-fg": W, "pri-h": B(700), "pri-h-fg": W, "pri-h-disc": B(900), "pri-h-disc-fg": W,
                          "ipri": B(300), "ipri-fg": B(900), "ipri-disc": B(600), "ipri-disc-fg": W, "ipri-h": B(600), "ipri-h-fg": W, "ipri-h-disc": B(800), "ipri-h-disc-fg": W},
           sec=B(100), **{"sec-fg": B(800), "sec-disc": B(600), "sec-disc-fg": W, "sec-h": B(300), "sec-h-fg": B(900),
                          "isec": B(700), "isec-fg": W, "isec-disc": B(900), "isec-disc-fg": W, "isec-h": B(600), "isec-h-fg": W},
           icn=B(600), **{"icn-fg": W, "icn-h": B(700), "icn-h-fg": W, "iicn": B(300), "iicn-fg": B(900), "iicn-h": B(600), "iicn-h-fg": W},
           **{"ter-fg": B(700), "ter-line": B(300), "ter-line-h": B(600), "ter-ico": B(600), "iter": B(700), "iter-fg": W, "iter-line": B(300), "iter-ico": B(300),
              "dis-inv": B(800), "dis-inv-fg": "var(--gray-400)", "dis-inv-disc": B(700)})

CSS8 = flat_css(8, P8, "Azul pleno: monocromo en tonos del azul de marca; activo y discos tonales, nada blanco")
CSS9 = flat_css(9, P9, "Bloques de color: azul profundo y el amarillo de Selección como color de acción de la marca")
CSS10 = flat_css(10, P10, "Oscuro total: negro azulado (gray-900) con un único acento brillante (brand-300)")
CSS11 = flat_css(11, P11, "Ambiente: azul plano con una sombra ambiente baja, grande y neutra como única elevación", shadow=True)


OPTS = {
    1: ("Recta dividida",
        "Rectángulo de esquina casi recta con el icono en su propia celda. Al pasar el ratón la flecha sale por un lado y entra otra igual, "
        "como el paso de un video al siguiente. Es la opción más cercana a lo que ya tiene el sitio, con más carácter.",
        [("Forma", "Canto de 2 px (var(--radius-ctrl)); celda cuadrada para el icono, separada por un filete."),
         ("Movimiento", "Pase de flecha en 200 ms (transform); el enlace subraya con un filete que crece desde la izquierda."),
         ("Presión y foco", "Baja 1 px y oscurece; anillo de 2 px con 2 px de aire, blanco sobre oscuro."),
         ("Referencias", "Flecha animada de Stripe (recreada por Adam Wathan) y botones divididos texto e icono de los sistemas editoriales.")],
        CSS1 + EXTRA_DIS),
    2: ("Píldora con disco",
        "Píldora de reproductor con el icono dentro de un disco adosado. Habla el idioma del video (YouTube, Spotify, Apple TV) y separa la acción "
        "de las tarjetas, que siguen rectas. El secundario es tonal, sin contorno.",
        [("Forma", "Radio completo, decisión justificada: es la forma de los controles del reproductor; las tarjetas siguen en radio 0."),
         ("Movimiento", "El disco crece un 6 % y la flecha avanza 2 px; al pulsar, la píldora baja al 97 %."),
         ("Presión y foco", "Escala al pulsar; anillo de 2 px que sigue la píldora, con 3 px de aire."),
         ("Referencias", "Guardian Source (prioridades primario, secundario, terciario y botón con flecha), YouTube, Spotify y Apple TV.")],
        CSS2),
    3: ("Contorno que se llena",
        "Contorno de 2 px que se llena con una barrida de canto rasgado, el gesto de la tira azul de la casa. El enlace se subraya con la "
        "misma tira irregular. Es la opción más propia de Habla Deportes; el recurso queda en la interacción, no en la forma.",
        [("Forma", "Canto de 2 px; contorno de 2 px (--border-rule) en primario y secundario, 1 px en icono."),
         ("Movimiento", "Capa que barre de izquierda a derecha en 200 ms (transform); el enlace hace crecer la tira irregular."),
         ("Presión y foco", "Baja 1 px con el relleno puesto; anillo de 2 px fuera del contorno."),
         ("Referencias", "Botones de contorno que se rellenan al pasar el ratón, frecuentes en sitios editoriales y deportivos, y la tira azul irregular de la casa.")],
        CSS3 + EXTRA_DIS),
    4: ("Placa desplazada",
        "Dos capas sólidas: la cara y una placa desplazada 4 px. La cara se levanta al pasar el ratón y se asienta sobre la placa al pulsar, "
        "como un botón de mesa de control. Da relieve sin una sola sombra.",
        [("Forma", "Canto de 2 px; placa sólida desplazada 4 px abajo a la derecha (capa, no box-shadow)."),
         ("Movimiento", "Hover: la cara sube 1 px; presión: baja 4 px y tapa la placa; la flecha avanza 2 px."),
         ("Presión y foco", "La presión es el gesto principal; anillo de 2 px sobre la cara."),
         ("Referencias", "Botones «pressable» de Duolingo y el neobrutalismo de Gumroad, en versión sobria y azul.")],
        CSS4),
    5: ("Vidrio",
        "Cápsulas de vidrio a la manera de Liquid Glass de Apple: borde con grosor óptico que brilla en esquinas opuestas, refracción en el canto, "
        "luz interior y un destello curvo. El primario es vidrio teñido de azul de marca; el secundario, vidrio neutro. El menú también es de "
        "vidrio: barra flotante, megamenú, buscador y hoja móvil.",
        [("Borde óptico", "Anillo de 1,5 px (2 px arriba en los círculos) con degradado cónico: brilla en dos esquinas opuestas y gira hacia el puntero."),
         ("Refracción", "En Chrome y Edge el fondo se deforma cerca del canto (filtro SVG feDisplacementMap en backdrop-filter); en Safari y Firefox, desenfoque."),
         ("Luz y material", "Luz interior arriba, sombra interna abajo, destello curvo en el tercio superior; blur, saturate 1,9 y brightness 1,08. Sin sombras externas."),
         ("Movimiento", "Hover: el brillo del borde y un resplandor siguen al puntero; presión: el vidrio se hunde (scale .96)."),
         ("Accesibilidad", "Tinte calculado contra el peor fondo (blanco detrás del vidrio, con brillo y resplandor encima) para AA; sin backdrop-filter o con «reducir transparencia», fondo sólido."),
         ("Referencias", "Liquid Glass de Apple (WWDC 2025, iOS 26 y visionOS), Materials de las Human Interface Guidelines y las recetas web de refracción con feDisplacementMap en backdrop-filter (kube.io, LogRocket, DEV).")],
        CSS5),
    6: ("Vidrio de la casa",
        "Vidrio esmerilado editorial con la identidad de Habla Deportes: esquinas casi rectas, tinte siempre azul de marca, un filete claro uniforme "
        "y una línea de luz arriba. El canto rasgado de la cabecera cierra la barra y el megamenú, el primario se ilumina con un barrido de borde "
        "rasgado y el activo del menú es la tira azul de la casa. Sin efectos de Apple y sin JS propio.",
        [("Forma", "El canto de la casa (var(--radius-ctrl), 2 px) en botones, barra, buscador, megamenú y hoja; botones de icono cuadrados."),
         ("Material", "backdrop-filter blur 16 px y saturate 1,5; tinte brand-600, 700 o 900 con alfa; filete blanco .32 de 1 px y luz de 1 px arriba."),
         ("Recurso propio", "Canto rasgado de la cabecera (mismos puntos de clip-path) en la barra y el megamenú; barrido rasgado en el primario; tira azul en el activo."),
         ("Movimiento", "Hover: el tinte se aclara y la flecha avanza 3 px; presión: scale .98. Igual en Chrome, Safari y Firefox."),
         ("Accesibilidad", "Tinte calculado contra el peor fondo para AA; casi sólido sin backdrop-filter y sólido con «reducir transparencia».")],
        CSS6),
    7: ("Flotante sólido",
        "La forma flotante de la opción 5 (barra en cápsula, paneles que flotan, botones en cápsula y círculo) con color plano, sólido y fuerte. "
        "Azul de marca como protagonista, blanco como contrapunto y una placa dura de 4 px en lugar de sombras: sin vidrio, sin transparencias, "
        "sin brillos. El amarillo de Selección solo vive en su bloque; el rojo, solo en Junior.",
        [("Forma", "Cápsulas de radio completo, círculos para iconos y paneles de 24 px; filete de 2 px donde hace falta separar."),
         ("Color", "brand-700 barra y paneles · brand-600 primario e iconos · brand-800 secundario sobre imagen · brand-300 placa sobre oscuro · blanco activo y discos."),
         ("Elevación", "Placa sólida desplazada 4 a 6 px (box-shadow sin desenfoque): brand-300 bajo la barra, brand-700 bajo megamenú y hoja."),
         ("Movimiento", "Hover: el disco y la flecha avanzan 3 px y el color se invierte en el secundario; presión: scale .97."),
         ("Contraste", "Blanco sobre brand-600 8,8:1, sobre brand-700 11,1:1, sobre brand-800 13:1, sobre junior-600 5,9:1; gray-900 sobre sel-300 12,9:1.")],
        CSS7),
    8: ("Azul pleno",
        "Monocromo en el azul de marca: barra brand-800 flotante, activo brand-600, primario brand-600 con la flecha en un disco brand-800, "
        "secundario brand-100 con texto brand-700. Todo plano y tonal: nada blanco, sin bordes ni sombras.",
        [("Barra y menú", "Barra brand-800, activo brand-600, buscador brand-900, megamenú y hoja brand-800 (texto blanco, apagados brand-100)."),
         ("Botones", "Primario brand-600 y disco brand-800; secundario brand-100 y texto brand-700; iconos brand-100 (brand-700 sobre oscuro)."),
         ("Contraste", "Blanco sobre brand-800 13:1, sobre brand-600 8,8:1; brand-700 sobre brand-100 8,5:1."),
         ("Elevación", "Ninguna sombra: flota por el margen y el contraste de color.")],
        CSS8),
    9: ("Bloques de color",
        "Azul profundo y el amarillo de Selección (sel-300 #FCD116) como color de acción de toda la marca: primario, activo, iconos sobre "
        "oscuro y el atajo del buscador. El amarillo sale del módulo de Selección porque es el color de la camiseta de la Selección, no de un "
        "club, y no choca con el rojo, que sigue solo en Junior.",
        [("Barra y menú", "Barra brand-800, activo amarillo con texto gray-900, buscador brand-700 con «/» amarillo, megamenú y hoja brand-700."),
         ("Botones", "Primario amarillo con disco brand-900; hover se invierte (brand-900 con texto amarillo); secundario brand-900 (brand-600 sobre oscuro)."),
         ("Contraste", "gray-900 sobre amarillo 12,9:1; amarillo sobre brand-900 11:1; blanco sobre brand-700 11,1:1."),
         ("Elevación", "Ninguna sombra: bloques de color plano.")],
        CSS9),
    10: ("Oscuro total",
         "Interfaz de reproductor: barra, paneles y botones en negro azulado (gray-900 #111C27) flotando sobre el hero y sobre blanco, con un "
         "único acento brillante, brand-300 (#9FBAD3), para el primario sobre oscuro, el activo y los iconos.",
         [("Barra y menú", "Barra gray-900, activo brand-300 con texto gray-900, buscador gray-700, megamenú y hoja gray-900."),
          ("Botones", "Primario gray-900 con disco brand-300 sobre claro; brand-300 con texto gray-900 sobre oscuro; secundario gray-700."),
          ("Contraste", "Blanco sobre gray-900 17:1, sobre gray-700 9,3:1; gray-900 sobre brand-300 8,5:1."),
          ("Elevación", "Ninguna sombra: el negro azulado se separa solo.")],
         CSS10),
    11: ("Ambiente",
         "Azul plano que flota por una sombra ambiente baja, grande y neutra (0 12px 32px, brand-900 al 18 %), la única opción con sombra. "
         "Barra brand-600, activo brand-300 más claro, megamenú y hoja brand-800, primario brand-600.",
         [("Barra y menú", "Barra brand-600, activo brand-300 con texto brand-900, buscador brand-700, megamenú y hoja brand-800."),
          ("Botones", "Primario brand-600 y disco brand-800; secundario brand-100 con texto brand-800; iconos brand-600 (brand-300 sobre oscuro)."),
          ("Contraste", "Blanco sobre brand-600 8,8:1; brand-900 sobre brand-300 8,1:1; brand-800 sobre brand-100 10:1."),
          ("Elevación", "Sombra 0 12px 32px rgba(15, 33, 51, .18) en barra y paneles y 0 6px 16px en botones; sin blur de fondo.")],
         CSS11),
}


# ---------------------------------------------------------------- comprobaciones
def check(name, page, body, css, glass=False, solid=False):
    """css: solo el CSS propio de esta página (el de total-1 ya lo comprueba su generador)."""
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en {name}"
    assert not re.search(r"[—–]", body + css), f"raya en el código de {name}"
    own = body.replace(TIRA, "")
    for bad in ("uppercase", "small-caps", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "font-weight: bold",
                "fw-bold", "fw-black", "fw-semibold", "box-shadow", "<em", "<i>", "<b>", "<strong", "gradient(", "backdrop-filter", "blur("):
        if (glass and bad in ("box-shadow", "gradient(", "backdrop-filter", "blur(")) or (solid and bad == "box-shadow"):
            continue
        assert bad not in css, f"«{bad}» en el CSS de {name}"
    if glass:
        # Solo sombras interiores (filete especular), nunca sombras de tarjeta
        for v in re.findall(r"box-shadow:\s*([^;]+);", css):
            parts, depth, cur = [], 0, ""
            for ch in v:
                depth += (ch == "(") - (ch == ")")
                if ch == "," and depth == 0:
                    parts.append(cur); cur = ""
                else:
                    cur += ch
            parts.append(cur)
            assert v.strip() == "none" or all("inset" in part for part in parts), f"sombra exterior en {name}: {v}"
        # Degradados solo de blanco (brillo especular), sin arcoíris
        for g in re.findall(r"gradient\(([^;]*?)\)\s*[;,]", css):
            for col in re.findall(r"rgba?\(([^)]*)\)", g):
                c = col.replace(" ", "")
                assert c.startswith(("255,255,255", "41,77,110", "15,33,51", "var(--g-rgb")), f"degradado de color en {name}: {g}"
        assert "@supports not" in css and "prefers-reduced-transparency" in css
    for bad in ("<em", "<i>", "<b>", "<strong"):
        assert bad not in own, f"«{bad}» en {name}"
    # El rojo solo en reglas de Junior (.hb--jr)
    for rule in re.findall(r"([^{}]+)\{([^{}]*--junior-[^{}]*)\}", css):
        assert "hb--jr" in rule[0], f"rojo fuera de Junior en {name}: {rule[0].strip()}"
    for part in (HERO, SEL):
        assert "hb--jr" not in part, f"botón de Junior fuera de Junior en {name}"
    # Transiciones: solo transform/opacity como movimiento (los colores no se mueven)
    ok = {"transform", "opacity", "background-color", "color", "border-color", "scale", "translate"}
    for t in re.findall(r"transition:\s*([^;]+);", css):
        for part in t.split(","):
            prop = part.strip().split()[0]
            assert prop in ok, f"transición de «{prop}» en {name}"
    for t in re.findall(r"transition:[^;]+;", css):
        assert re.search(r"var\(--dur-(fast|base)\)", t) and "var(--ease-out)" in t, f"duración fuera de los tokens en {name}: {t}"
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        assert f'id="i-{nm}"' in page, f"icono {nm} sin símbolo en {name}"
    for hook in ("data-hero-player", "data-hero-sound", "data-hero-pause", 'data-tira-dir="-1"', 'data-tira-dir="1"', "Ver el programa",
                 "Todos los programas", "Todos los partidos", 'data-module="M5"', 'data-module="M7"', "bx-sys"):
        assert hook in page, f"falta {hook} en {name}"
    assert "link-action" not in own and "jf-btn" not in own and "tt-btn" not in own, f"quedan botones viejos en {name}"


ARGS = sys.argv[1:]
ONLY = {int(a) for a in ARGS if a.isdigit()} or set(OPTS)
HERO = hero_context()
SEL = seleccion_context()
JR = junior_context()


def glass_context(jr, sel):
    """Vidrio: botones sobre foto también en Junior (sobre la foto de la crónica) y Selección (sobre el retrato)."""
    a = jr.index('<div class="jf-photo">')
    b = jr.index("</div>", a)
    jr = jr[:b] + hb("Ver el video", "pri", "sm", "play-fill", "start", href="video.html", inv=True, jr=True, cls="bx-onphoto",
                     sr=": la noche del título") + jr[b:]
    i = sel.index("</article>")
    sel = sel[:i] + hb("Ver el video de la convocatoria", "ico", "lg", "play-fill", href="video.html", inv=True, cls="bx-onphoto") + sel[i:]
    return jr, sel


GLASS_JS = """<script>
/* Vidrio. 1) Refracción del borde (backdrop-filter con filtro SVG) solo en Chromium: Safari acepta la
   sintaxis pero no pinta nada, así que se detecta el motor y no se usa @supports. 2) El brillo del
   anillo gira hacia el puntero (--ang) y el resplandor lo sigue (--gx, --gy): solo con ratón y sin
   movimiento reducido. */
(function () {
  var d = document.documentElement, mq = window.matchMedia, ua = navigator.userAgentData;
  var chromium = ua && ua.brands ? ua.brands.some(function (b) { return /Chromium/.test(b.brand); }) : /Chrome\/\d/.test(navigator.userAgent);
  if (chromium && !(mq && mq('(prefers-reduced-transparency: reduce)').matches)) d.classList.add('lg-refract');
  if (!mq || mq('(prefers-reduced-motion: reduce)').matches || !mq('(hover: hover) and (pointer: fine)').matches) return;
  document.addEventListener('pointermove', function (e) {
    var b = e.target.closest && e.target.closest('.b5 .hb');
    if (!b) return;
    var f = b.querySelector('.hb--ter') ? b : (b.querySelector('.hb__face') || b);
    var r = f.getBoundingClientRect(), dx = e.clientX - r.left - r.width / 2, dy = e.clientY - r.top - r.height / 2;
    f.style.setProperty('--gx', (dx * .6).toFixed(1) + 'px');
    f.style.setProperty('--gy', (dy * .6).toFixed(1) + 'px');
    f.style.setProperty('--ang', (Math.atan2(dx, -dy) * 180 / Math.PI).toFixed(0) + 'deg');
  }, { passive: true });
})();
</script>"""
TAIL = SRC[SRC.index("</main>"):]
for n in sorted(ONLY):
    nm = OPTS[n][0]
    mine = BASE + OPTS[n][3]
    css = T["COMMON"] + T["CSS1"] + ("" if n >= 5 else T["X"]("h1", T["HDR"][1][1])) + mine
    jr, sel = glass_context(JR, SEL) if n >= 5 else (JR, SEL)
    ctx = f'\n<div class="container home bx-mods">\n  {jr}\n  {sel}\n</div>\n'
    body = HERO + ctx + panel(n) + "\n"
    page = SRC[:m1] + body + TAIL
    page = page.replace(HEADER, T["header_markup"](1), 1)
    page = page.replace("<body>", f'<body class="bx b{n}">', 1)
    check(f"botones-{n}", page, body, mine, glass=n in (5, 6), solid=n >= 7)
    if n >= 8:
        own = OPTS[n][3]
        for bad in ("backdrop-filter", "blur(", "gradient(", "filter:", "feDisplacementMap", "conic-", "pointermove"):
            assert bad not in own, f"«{bad}» en botones-{n}"
        for sel_, decl in re.findall(r"([^{}]+)\{([^{}]*)\}", own):
            for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
                # Sin bordes ni contornos de otro color (el contorno solo como anillo de foco)
                if prop in ("border", "border-top", "border-bottom", "border-left", "border-right", "border-width"):
                    assert val.strip() in ("0", "none"), f"borde en botones-{n}: {sel_.strip()} {prop}: {val}"
                if prop.startswith("outline") and prop != "outline-offset" and prop != "outline-color":
                    assert "focus" in sel_, f"contorno fuera del foco en botones-{n}: {sel_.strip()}"
                # Nada blanco como relleno
                if prop in ("background", "background-color") or prop.startswith("--") and not prop.endswith(("fg", "fg)")) and prop not in ("--focus-c",):
                    if prop.startswith("--") and any(prop.endswith(x) for x in ("-fg", "-line", "-line-h", "-ico", "-ph", "-muted", "-hover")):
                        continue
                    assert "var(--white)" not in val and "#fff" not in val.lower(), f"blanco como relleno en botones-{n}: {sel_.strip()} {prop}"
                if prop == "box-shadow" and val.strip() != "none":
                    assert n == 11 and val.strip() in (AMB, AMB_S), f"sombra no permitida en botones-{n}: {val}"
                if "rgba(" in val and prop != "box-shadow":
                    assert "site-header::before" in sel_, f"transparencia en componente de botones-{n}: {sel_.strip()}"
    if n == 7:
        own7 = OPTS[7][3]
        # Flotante sólido: sin vidrio, sin degradados, sin filtros, sombras solo duras (sin desenfoque)
        for bad in ("backdrop-filter", "blur(", "gradient(", "filter:", "feDisplacementMap", "conic-", "pointermove", "lg-refract", "opacity: ."):
            assert bad not in own7 and bad not in body.replace(TIRA, ""), f"«{bad}» en botones-7"
        for v in re.findall(r"box-shadow:\s*([^;]+);", own7):
            if v.strip() == "none":
                continue
            nums = re.findall(r"(-?[\d.]+)(?:px)?\s", v.split("var(")[0] + " ")
            assert len(nums) >= 3 and float(nums[2]) == 0, f"sombra con desenfoque en botones-7: {v}"
        # Transparencia solo en velos (scrim)
        for sel_, decl in re.findall(r"([^{}]+)\{([^{}]*)\}", own7):
            if "rgba(" in decl:
                assert "site-header::before" in sel_ or "scrim" in sel_, f"transparencia en un componente de botones-7: {sel_.strip()}"
            if "--sel-300" in decl:
                assert ".sel " in sel_, f"amarillo de Selección fuera de su bloque en botones-7: {sel_.strip()}"
    if n == 6:
        # Vidrio de la casa: nada de lo que se lee como copia de Liquid Glass
        for bad in ("feDisplacementMap", "conic-gradient", "pointermove", "--gx", "--ang", "lg-refract", "url(#lg", "radius-round", "999px"):
            assert bad not in mine and bad not in body, f"«{bad}» en botones-6"
        for rule in re.findall(r"([^{}]+)\{([^{}]*border-radius:\s*50%[^{}]*)\}", mine):
            assert "live-dot" in rule[0], f"radio circular en botones-6: {rule[0].strip()}"
    if n == 5:
        page = page.replace("</body>", GLASS_JS + "\n</body>", 1)
        page = page.replace('<body class="bx b5">', '<body class="bx b5">\n' + GLASS_SVG, 1)
    page = T["fix_paths"](page)
    page = re.sub(r"<title>.*?</title>", f"<title>Sistema de botones, opción {n}: {nm.lower()} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace('<meta name="theme-color" content="#294D6E">', '<meta name="theme-color" content="#0F2133">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    (OUT / f"botones-{n}.html").write_text(page, encoding="utf-8")
    print("ok", f"botones-{n}.html")
