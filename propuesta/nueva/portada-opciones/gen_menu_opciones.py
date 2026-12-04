#!/usr/bin/env python3
"""Opciones de la hoja del menú móvil (botón «Menú» de la cabecera, < 1024 px):
html/nueva/opciones/menu-1..4.html.

Problema: la hoja actual se ve de plantilla (caja de búsqueda con botón relleno, chips con borde,
«Ahora» en cursiva con chip rojo «EN VIVO», filas con miniatura). Cada opción la rehace con el
lenguaje de la Home (Inter 400/500, azul sobre papel, filete negro de 2 px en los títulos, tira azul
irregular, etiqueta inclinada, filas con línea gris, iconos Phosphor, indicador de tres tramos):
  1 · Sumario: nombres grandes en una sola columna, la tira azul solo en la sección actual
  2 · Portada: el menú armado como los módulos de la Home (filas con icono y bajada, destacado en texto)
  3 · Palabras: las secciones como un bloque de palabras; el panel se abre debajo, en ficha rótulo | enlaces
  4 · Recortes: cada sección sobre su tira azul (como los nombres del Mercado) y marcador grande arriba

Toma la Home generada (html/nueva/index.html), sustituye solo la hoja (#menu-movil) y añade el CSS de la
opción en un <style> propio con prefijo .mnN-. Rutas, grupos y textos salen de nueva-src/sitio.py y de
nueva/data-ejemplo.json. No toca la Home, nueva-src ni los CSS compartidos; reutiliza main.js tal cual
(apertura, foco atrapado, Escape, aria-expanded y acordeón de uno en uno).

Cada página:
  · a >= 1024 px muestra una lámina con dos teléfonos de 375 × 812 (iframes de la misma página):
    «Menú abierto» y «Junior desplegada»;
  · a < 1024 px es la Home con la hoja abierta y una barra de la maqueta para cambiar de estado;
  · ?marco=1&estado=abierto|junior es el modo que usan los iframes.
Uso: python3 propuesta/nueva/portada-opciones/gen_menu_opciones.py"""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "nueva-src"))
from sitio import PANELES, PRIMARIO, REDES, SUGERENCIAS, INFERIOR  # noqa: E402
from datos import equipo  # noqa: E402

ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"
D = json.loads((BASE / "nueva" / "data-ejemplo.json").read_text(encoding="utf-8"))
PV = D["partido_en_vivo"]
NOTAS = {n["id"]: n for n in D["noticias_por_tema"]["notas"]}
EN_JUEGO = PV["estado"] == "en_vivo"
LOC, VIS = equipo(PV["local"])["corto"], equipo(PV["visitante"])["corto"]
GL, GV, MIN = PV["marcador"]["local"], PV["marcador"]["visitante"], PV["minuto"]
TORNEO = PV["torneo"]           # «Liga BetPlay · Fecha 20»
CANAL = PV["canal"]             # «Win Sports»
PROGRESO = round(min(MIN, 90) / 90, 3)   # tramos llenos del indicador: minuto / 90
ICONO = {it["clave"]: it["icono"] for it in INFERIOR}   # house, monitor-play, shield, trophy, globe, dots-three
DESC = {k: v["movil"][0] for k, v in PANELES.items()}
DESC["inicio"] = "La portada de hoy"
# Iconos de la carpeta de la casa (nueva-src/iconos) que la Home no trae en su sprite
EXTRA_ICONOS = ["house", "house-fill", "monitor-play", "shield", "shield-fill", "trophy", "trophy-fill",
                "globe", "globe-fill", "dots-three", "dots-three-fill", "microphone-stage", "check"]


def e(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def ind(p, progreso=PROGRESO):
    """Indicador de tres tramos de la casa (el del Mercado), aquí como avance del partido."""
    return f'<span class="{p}-ind" style="--p: {progreso}" aria-hidden="true"></span>'


def nombre(it):
    """Etiqueta del ítem: con «sr» el nombre accesible es una sola cadena («Fútbol colombiano (FPC)»)."""
    if not it.get("sr"):
        return e(it["texto"])
    pre, post = it["sr"]
    return (f'<span class="visually-hidden">{e(pre + it["texto"] + post)}</span>'
            f'<span aria-hidden="true">{e(it["texto"])}</span>')


def grupos(clave):
    """Z1 del megamenú de escritorio + el perfil del presentador en «Más» (mismo árbol que hoja_menu)."""
    panel = PANELES[clave]
    g = [(r, list(l)) for r, l in panel["z1"]]
    if panel.get("perfil"):
        pf = panel["perfil"]
        g.append((pf["etiqueta"], [(pf["nombre"], pf["href"])] + list(pf["enlaces"])))
    return g


def sub_texto(t, h, p):
    """Texto de un enlace del acordeón, con los dos estados vivos sin rojo: texto + indicador en azul."""
    if h == "partido.html" and t == "Partido en vivo":
        if not EN_JUEGO:
            return e("Último partido")
        return (f'{e(t)}<span class="{p}-live">{ind(p)}<span class="{p}-live__t">minuto {MIN}</span></span>'
                f'<span class="visually-hidden">, en juego</span>')
    if h == "en-vivo.html":
        return (f'{e(t)}<span class="{p}-live only-aire" hidden>{ind(p, 1)}<span class="{p}-live__t">al aire</span></span>'
                f'<span class="visually-hidden only-aire" hidden>, al aire ahora</span>')
    return e(t)


def destino(it):
    return it["href"] if it["clave"] != "mas" else "#pie-enlaces"


def toggle(p, it, cls=None, inner=None):
    clave = it["clave"]
    inner = inner if inner is not None else ico("caret-down", f"icon {p}-caret")
    return (f'<button class="{cls or p + "-tog"}" type="button" aria-expanded="false" aria-controls="hoja-{clave}" '
            f'data-accordion>{inner}<span class="visually-hidden">Enlaces de {e(it["texto"] if not it.get("sr") else it["sr"][0] + it["texto"] + it["sr"][1])}</span></button>')


def buscador(p, placeholder="Buscar equipo, jugador o tema"):
    """Campo con filete inferior y la lupa Phosphor como botón de enviar, sin relleno."""
    return (f'<form class="{p}-search" action="buscar.html" method="get" role="search" aria-label="Buscar desde el menú">'
            f'<label class="visually-hidden" for="q-menu">Buscar en Habla Deportes</label>'
            f'<input class="{p}-search__input" id="q-menu" name="q" type="search" placeholder="{e(placeholder)}" '
            f'autocomplete="off" enterkeyhint="search">'
            f'<button class="{p}-search__btn" type="submit">{ico("magnifying-glass")}'
            f'<span class="visually-hidden">Buscar</span></button></form>')


def sugerencias(p, rotulo="Lo más buscado"):
    lis = "".join(f'<li><a href="buscar.html?q={q}">{e(t)}</a></li>' for t, q in SUGERENCIAS)
    return (f'<div class="{p}-sug"><p class="{p}-sug__l" id="{p}-sug">{e(rotulo)}</p>'
            f'<ul class="{p}-sug__list" role="list" aria-labelledby="{p}-sug">{lis}</ul></div>')


def marcador_sr():
    return f'<span class="visually-hidden">{e(LOC)} {GL}, {e(VIS)} {GV}</span>'


def programa(p):
    """Partes del estado del programa: fuera del aire (próximo) y al aire (main.js elige)."""
    meta = (f'<span class="only-fuera">Próximo programa</span>'
            f'<span class="only-aire" hidden>Al aire ahora</span>')
    cuando = (f'<span class="only-fuera">Lunes a viernes, 10:00 a. m.</span>'
              f'<span class="only-aire" hidden>Ver en vivo</span>')
    return meta, cuando


def redes_iconos(p):
    li = "".join(f'<li><a class="{p}-soc" href="{r["url"]}" target="_blank" rel="noopener">{ico(r["icono"])}'
                 f'<span class="visually-hidden">{r["nombre"]} (se abre en una pestaña nueva)</span></a></li>' for r in REDES)
    return (f'<div class="{p}-redes"><p class="{p}-redes__l" id="{p}-redes">Habla Deportes en redes</p>'
            f'<ul class="{p}-redes__list" role="list" aria-labelledby="{p}-redes">{li}</ul></div>')


def hoja(p, cuerpo):
    """Contenedor de la hoja: mismas reglas de main.js ([data-menu], #menu-movil, hidden)."""
    return (f'<div class="menu-sheet {p}" id="menu-movil" hidden data-menu role="dialog" aria-label="Menú">'
            f'<div class="{p}-inner">{cuerpo}</div></div>')


def common_css(p):
    """Piezas comunes, repetidas con el prefijo de cada opción para que cada archivo sea autónomo."""
    return f'''
/* ---- {p}: base de la hoja (Inter 400/500, sin mayúsculas sostenidas ni cursivas, papel blanco) ---- */
.{p} {{ color: var(--gray-900); font-family: var(--font-text); background: var(--white); }}
.{p} :where(h2, h3, p, ul, ol) {{ margin: 0; }}
.{p} :where(h2, h3) {{ font-family: var(--font-text); font-weight: var(--fw-medium); font-style: normal; }}
.{p} :where(ul, ol) {{ padding: 0; list-style: none; }}
.{p} :where(a) {{ color: inherit; text-decoration: none; -webkit-tap-highlight-color: transparent; }}
.{p} :where(button) {{ margin: 0; padding: 0; border: 0; background: none; color: inherit; font: inherit; cursor: pointer; -webkit-tap-highlight-color: transparent; }}
.{p} :where(a, button):focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 2px; }}
.{p}-inner {{ max-width: 600px; margin-inline: auto; padding: 16px 16px 48px; }}
/* Búsqueda: filete inferior y lupa, sin caja ni botón relleno */
.{p}-search {{ display: flex; align-items: center; gap: 4px; border-bottom: 1px solid var(--gray-400); padding-bottom: 1px; }}
.{p}-search:focus-within {{ border-bottom: 2px solid var(--brand-600); padding-bottom: 0; }}
.{p}-search__input {{ flex: 1; min-width: 0; min-height: 48px; padding: 0; border: 0; border-radius: 0; background: transparent; color: var(--gray-900);
  font: var(--fw-regular) 1.0625rem/1.3 var(--font-text); -webkit-appearance: none; appearance: none; }}
.{p}-search__input:focus {{ outline: none; }}
.{p}-search__input::placeholder {{ color: var(--gray-600); opacity: 1; }}
.{p}-search__input::-webkit-search-cancel-button {{ display: none; }}
.{p}-search__btn {{ flex: none; display: grid; place-items: center; width: 44px; height: 44px; margin-right: -10px; color: var(--gray-900); }}
.{p}-search__btn .icon {{ width: 22px; height: 22px; }}
.{p}-search__btn:hover {{ color: var(--brand-600); }}
/* Indicador de tres tramos (valores de .mkt-dot): gris de fondo, azul lo jugado */
.{p}-ind {{ position: relative; flex: none; display: inline-block; width: 28px; height: 4px;
  background: repeating-linear-gradient(90deg, var(--gray-400) 0 8px, transparent 8px 10px); }}
.{p}-ind::after {{ content: ""; position: absolute; inset: 0 auto 0 0; width: calc(var(--p, 1) * 28px);
  background: repeating-linear-gradient(90deg, var(--brand-600) 0 8px, transparent 8px 10px); }}
.{p}-live {{ display: inline-flex; align-items: center; gap: 6px; margin-left: 10px; color: var(--brand-600); font-size: var(--fs-label); white-space: nowrap; }}
.{p}-live[hidden] {{ display: none; }}
/* Tira de papel azul irregular (valores de .cb__strip, la palabra «nadie» del hero) */
.{p}-strip {{ display: inline-block; padding: .04em .2em .06em; margin-inline: -.08em; background: var(--brand-600); color: var(--white); rotate: -2deg;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }}
/* Etiqueta inclinada (valores de .sel-tag) */
.{p}-tag {{ display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; background: var(--brand-600); color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; white-space: nowrap; }}
/* Título de sección unificado de la Home: filete negro de 2 px */
.{p}-h {{ padding-top: 12px; border-top: var(--border-rule) solid var(--gray-900); font-size: 1.5rem; line-height: var(--lh-title); letter-spacing: var(--ls-display); }}
/* Redes */
.{p}-redes {{ margin-top: 32px; }}
.{p}-redes__l {{ font-size: var(--fs-label); color: var(--gray-600); }}
.{p}-redes__list {{ display: flex; gap: 4px; margin-top: 4px; margin-left: -10px; }}
.{p}-soc {{ display: grid; place-items: center; width: 44px; height: 44px; color: var(--gray-700); }}
.{p}-soc:hover {{ color: var(--brand-600); }}
.{p}-soc .icon {{ width: 22px; height: 22px; }}
'''


# ============================================================================ 1 · Sumario
def opt1():
    p = "mn1"
    meta, cuando = programa(p)
    ahora = f'''
      <section class="{p}-block" aria-labelledby="{p}-ahora">
        <h2 class="{p}-h" id="{p}-ahora">Ahora</h2>
        <ul class="{p}-now" role="list">
          <li><a class="{p}-now__link" href="partido.html">
            <span class="{p}-now__meta">{e(TORNEO)}</span>
            <span class="{p}-now__title"><span aria-hidden="true">{e(LOC)} {GL}-{GV} {e(VIS)}</span>{marcador_sr()}</span>
            <span class="{p}-now__state">{ind(p)}En juego, minuto {MIN}</span>
            {ico("caret-right", "icon " + p + "-now__go")}
          </a></li>
          <li><a class="{p}-now__link" href="en-vivo.html">
            <span class="{p}-now__meta">{meta}</span>
            <span class="{p}-now__title">El show de las mañanas</span>
            <span class="{p}-now__state {p}-now__state--quiet">{cuando}</span>
            {ico("caret-right", "icon " + p + "-now__go")}
          </a></li>
        </ul>
      </section>'''
    filas = []
    for it in PRIMARIO:
        clave = it["clave"]
        cur = ' aria-current="page"' if clave == "inicio" else ""
        palabra = f'<span class="{p}-word">{nombre(it)}</span>'
        enlace = f'<a class="{p}-name" href="{e(destino(it))}"{cur}>{palabra}</a>'
        if clave not in PANELES:
            filas.append(f'<li class="{p}-sec"><div class="{p}-row">{enlace}</div></li>')
            continue
        gs = []
        for i, (r, links) in enumerate(grupos(clave)):
            gid = f"{p}-g-{clave}-{i}"
            lis = "".join(f'<li><a class="{p}-sub" href="{e(h)}">{sub_texto(t, h, p)}</a></li>' for t, h in links)
            gs.append(f'<div class="{p}-group"><p class="{p}-glabel" id="{gid}">{e(r)}</p>'
                      f'<ul role="list" aria-labelledby="{gid}">{lis}</ul></div>')
        filas.append(f'<li class="{p}-sec" data-anchor="{clave}"><div class="{p}-row">{enlace}{toggle(p, it)}</div>'
                     f'<div class="{p}-panel" id="hoja-{clave}" hidden>{"".join(gs)}</div></li>')
    secciones = f'''
      <nav class="{p}-block" aria-labelledby="{p}-secc">
        <h2 class="{p}-h" id="{p}-secc">Secciones</h2>
        <ul class="{p}-list" role="list">{"".join(filas)}</ul>
      </nav>'''
    return hoja(p, buscador(p) + sugerencias(p) + secciones + ahora + redes_iconos(p))


CSS1 = common_css("mn1") + '''
/* ===== 1 · Sumario: un índice tipográfico; la tira azul marca solo dónde está el lector ===== */
.mn1-sug { display: flex; flex-wrap: wrap; align-items: center; gap: 0 14px; margin-top: 4px; }
.mn1-sug__l { font-size: var(--fs-label); color: var(--gray-600); }
.mn1-sug__list { display: flex; flex-wrap: wrap; gap: 0 14px; }
.mn1-sug__list a { display: inline-flex; align-items: center; min-height: 44px; font-size: var(--fs-meta); color: var(--brand-600);
  text-decoration: underline; text-decoration-color: var(--brand-100); text-underline-offset: 4px; }
.mn1-sug__list a:hover { text-decoration-color: currentColor; }
.mn1-block { margin-top: 28px; }
.mn1-now li + li { border-top: 1px solid var(--gray-200); }
.mn1-now__link { display: grid; grid-template-columns: minmax(0, 1fr) 20px; column-gap: 12px; row-gap: 2px; align-items: center; padding: 14px 0; }
.mn1-now__link > span { grid-column: 1; }
.mn1-now__go { grid-column: 2; grid-row: 1 / span 3; width: 18px; height: 18px; color: var(--brand-600); }
.mn1-now__meta { font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.mn1-now__title { font-size: 1.25rem; line-height: 1.25; font-weight: var(--fw-medium); letter-spacing: -.01em; font-variant-numeric: var(--numeric); }
.mn1-now__state { display: flex; align-items: center; gap: 8px; font-size: var(--fs-meta); line-height: 1.35; color: var(--brand-600); font-variant-numeric: var(--numeric); }
.mn1-now__state--quiet { color: var(--gray-700); }
.mn1-now__link:hover .mn1-now__title { text-decoration: underline; text-underline-offset: 4px; }
.mn1-list { margin-top: 4px; }
.mn1-sec { border-bottom: 1px solid var(--gray-200); }
.mn1-sec:last-child { border-bottom: 0; }
.mn1-row { display: flex; align-items: center; gap: 8px; min-height: 64px; }
.mn1-name { flex: 1; min-width: 0; display: flex; align-items: center; align-self: stretch; padding: 10px 0;
  font-size: 1.75rem; line-height: 1.1; letter-spacing: -.025em; font-weight: var(--fw-medium); }
.mn1-name:hover .mn1-word { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px; }
.mn1-name[aria-current] .mn1-word { display: inline-block; padding: .04em .2em .08em; margin-left: -.1em; background: var(--brand-600); color: var(--white); rotate: -2deg;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }
.mn1-name[aria-current]:hover .mn1-word { text-decoration: none; background: var(--brand-700); }
.mn1-tog { flex: none; display: grid; place-items: center; width: 44px; height: 44px; margin-right: -10px; color: var(--gray-900); }
.mn1-caret { width: 22px; height: 22px; transition: rotate var(--dur-fast) var(--ease-out); }
.mn1-tog[aria-expanded="true"] .mn1-caret { rotate: 180deg; color: var(--brand-600); }
/* Abierta: la palabra se subraya en azul (rojo si es Junior) */
.mn1-sec:has(.mn1-tog[aria-expanded="true"]) .mn1-word { color: var(--brand-600); text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: 7px; }
.mn1-sec[data-anchor="junior"]:has(.mn1-tog[aria-expanded="true"]) .mn1-word { color: var(--junior-700); }
.mn1-panel { padding: 2px 0 20px; }
.mn1-group + .mn1-group { margin-top: 14px; }
.mn1-glabel { font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.mn1-sub { display: flex; flex-wrap: wrap; align-items: center; min-height: 44px; padding: 8px 0; font-size: 1.0625rem; line-height: 1.3; }
.mn1-sub:hover { color: var(--brand-600); text-decoration: underline; text-underline-offset: 4px; }
'''


# ============================================================================ 2 · Portada
def destacado(clave):
    """Z2 de cada megamenú, solo en texto (sin foto): lo último de la sección."""
    z = PANELES[clave].get("z2")
    if not z:
        return None
    if z["tipo"] == "video":
        return z["etiqueta"], z["titular"], f'Video · {z["duracion"]}', z["href"]
    if z["tipo"] == "titulares":
        n = NOTAS[z["filas"][0]]
        return n["etiqueta"], n["titular"], f'{n["lectura_min"]} min de lectura', z["href"]
    n = NOTAS.get(z.get("nota_id"))
    if n:
        return n["etiqueta"], n["titular"], f'{n["lectura_min"]} min de lectura', z["href"]
    return z["etiqueta"].split(" · ")[-1], z["titular"], z.get("meta", ""), z["href"]


def opt2():
    p = "mn2"
    meta, cuando = programa(p)
    esc = lambda c, w, h: f'<img class="{p}-sci" src="assets/img/escudo-{c}.webp" alt="" width="{w}" height="{h}" loading="lazy" decoding="async">'
    ahora = f'''
      <section class="{p}-mod" aria-labelledby="{p}-ahora">
        <h2 class="{p}-h" id="{p}-ahora">Ahora</h2>
        <ul class="{p}-slips" role="list">
          <li><a class="{p}-slip" href="partido.html">
            <span class="{p}-stk" aria-hidden="true"><span class="{p}-sto">{esc("nacional", 418, 600)}</span><span class="{p}-std">{esc("junior", 208, 237)}</span></span>
            <span class="{p}-tx">
              <span class="{p}-top"><span>{e(TORNEO)}</span><span class="{p}-st">{ind(p)}Minuto {MIN}</span></span>
              <span class="{p}-strip {p}-score"><span aria-hidden="true">{e(LOC)} {GL}-{GV} {e(VIS)}</span>{marcador_sr()}</span>
              <span class="{p}-r">En juego · Seguir el partido{ico("caret-right", "icon " + p + "-go")}</span>
            </span></a></li>
          <li><a class="{p}-slip" href="en-vivo.html">
            <span class="{p}-mic" aria-hidden="true">{ico("microphone-stage")}</span>
            <span class="{p}-tx">
              <span class="{p}-top"><span>{meta}</span></span>
              <span class="{p}-t">El show de las mañanas</span>
              <span class="{p}-r">{cuando}{ico("caret-right", "icon " + p + "-go")}</span>
            </span></a></li>
        </ul>
      </section>'''
    filas = []
    for it in PRIMARIO:
        clave = it["clave"]
        cur = ' aria-current="page"' if clave == "inicio" else ""
        aqui = f'<span class="{p}-tag {p}-here" aria-hidden="true">Estás aquí</span>' if cur else ""
        ic = ICONO[clave]
        iconos = f'<span class="{p}-ic" aria-hidden="true">{ico(ic, "icon " + p + "-ic--line")}{ico(ic + "-fill", "icon " + p + "-ic--fill")}</span>'
        enlace = (f'<a class="{p}-link" href="{e(destino(it))}"{cur}>{iconos}'
                  f'<span class="{p}-text"><span class="{p}-name">{nombre(it)}{aqui}</span>'
                  f'<span class="{p}-desc">{e(DESC[clave])}</span></span></a>')
        if clave not in PANELES:
            filas.append(f'<li class="{p}-sec" data-k="{clave}"><div class="{p}-row">{enlace}</div></li>')
            continue
        gs = []
        for i, (r, links) in enumerate(grupos(clave)):
            gid = f"{p}-g-{clave}-{i}"
            lis = "".join(f'<li><a class="{p}-sub" href="{e(h)}">{sub_texto(t, h, p)}</a></li>' for t, h in links)
            gs.append(f'<div class="{p}-group"><p class="{p}-glabel" id="{gid}">{e(r)}</p>'
                      f'<ul class="{p}-subs" role="list" aria-labelledby="{gid}">{lis}</ul></div>')
        d = destacado(clave)
        if d:
            et, tit, mt, href = d
            gs.append(f'<a class="{p}-feat" href="{e(href)}"><span class="{p}-tag {p}-feat__tag">{e(et)}</span>'
                      f'<span class="{p}-feat__t">{e(tit)}</span><span class="{p}-feat__m">{e(mt)}</span></a>')
        filas.append(f'<li class="{p}-sec" data-k="{clave}" data-anchor="{clave}"><div class="{p}-row">{enlace}{toggle(p, it)}</div>'
                     f'<div class="{p}-panel" id="hoja-{clave}" hidden>{"".join(gs)}</div></li>')
    secciones = f'''
      <nav class="{p}-mod" aria-labelledby="{p}-secc">
        <h2 class="{p}-h" id="{p}-secc">Secciones</h2>
        <ul class="{p}-list" role="list">{"".join(filas)}</ul>
      </nav>'''
    return hoja(p, buscador(p, "Buscar en Habla Deportes") + sugerencias(p, "Búsquedas frecuentes") + ahora + secciones + redes_iconos(p))


CSS2 = common_css("mn2") + '''
/* ===== 2 · Portada: el menú armado con las piezas de los módulos de la Home ===== */
.mn2-sug { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0 10px; margin-top: 2px; }
.mn2-sug__l { font-size: var(--fs-label); color: var(--gray-600); }
.mn2-sug__list { display: flex; flex-wrap: wrap; }
.mn2-sug__list li + li::before { content: ","; margin-right: 6px; color: var(--gray-600); font-size: var(--fs-meta); }
.mn2-sug__list a { display: inline-flex; align-items: center; min-height: 44px; font-size: var(--fs-meta); color: var(--gray-900); }
.mn2-sug__list a:hover { color: var(--brand-600); text-decoration: underline; text-underline-offset: 4px; }
.mn2-mod { margin-top: 24px; }
/* Filas tipo .mkt-slip: columna de 58 px a la izquierda y línea gris entre filas */
.mn2-slips { margin-top: 4px; }
.mn2-slips li + li { border-top: 1px solid var(--gray-200); }
.mn2-slip { display: grid; grid-template-columns: 58px minmax(0, 1fr); gap: 0 16px; align-items: center; padding: 16px 0; }
.mn2-stk { position: relative; width: 58px; height: 44px; }
.mn2-sto, .mn2-std { position: absolute; display: grid; place-items: center; border-radius: 50%; background: var(--white); box-shadow: 0 0 0 1px var(--gray-200); }
.mn2-sto { top: 0; right: 0; width: 28px; height: 28px; rotate: 8deg; }
.mn2-std { left: 0; bottom: 0; width: 36px; height: 36px; rotate: -6deg; }
.mn2-sci { width: 66%; height: 66%; object-fit: contain; }
.mn2-mic { display: grid; place-items: center; width: 58px; height: 44px; color: var(--brand-600); }
.mn2-mic .icon { width: 30px; height: 30px; }
.mn2-tx { display: grid; gap: 4px; min-width: 0; justify-items: start; }
.mn2-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 10px; width: 100%; font-size: var(--fs-label); color: var(--gray-600); }
.mn2-st { display: inline-flex; align-items: center; gap: 6px; color: var(--brand-600); font-variant-numeric: var(--numeric); }
.mn2-score { margin: 2px 0 2px -2px; font-size: 1.125rem; line-height: 1.2; font-weight: var(--fw-medium); font-variant-numeric: var(--numeric); }
.mn2-t { font-size: 1.125rem; line-height: 1.25; font-weight: var(--fw-medium); }
.mn2-r { display: inline-flex; align-items: center; gap: 4px; font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.mn2-go { width: 14px; height: 14px; color: var(--brand-600); }
.mn2-slip:hover .mn2-t, .mn2-slip:hover .mn2-r { text-decoration: underline; text-underline-offset: 4px; }
/* Secciones: icono Phosphor | nombre y bajada | acordeón */
.mn2-list { margin-top: 4px; }
.mn2-sec { border-bottom: 1px solid var(--gray-200); }
.mn2-sec:last-child { border-bottom: 0; }
.mn2-row { display: flex; align-items: center; gap: 4px; min-height: 68px; }
.mn2-link { flex: 1; min-width: 0; display: grid; grid-template-columns: 24px minmax(0, 1fr); gap: 0 16px; align-items: center; align-self: stretch; padding: 12px 0; }
.mn2-ic { display: grid; color: var(--brand-600); }
.mn2-ic .icon { grid-area: 1 / 1; width: 24px; height: 24px; }
.mn2-ic--fill { visibility: hidden; }
.mn2-sec[data-k="junior"] .mn2-ic { color: var(--junior-700); }
.mn2-link[aria-current] .mn2-ic--line, .mn2-sec:has([aria-expanded="true"]) .mn2-ic--line { visibility: hidden; }
.mn2-link[aria-current] .mn2-ic--fill, .mn2-sec:has([aria-expanded="true"]) .mn2-ic--fill { visibility: visible; }
.mn2-text { display: grid; gap: 2px; min-width: 0; }
.mn2-name { display: flex; align-items: center; gap: 12px; font-size: 1.25rem; line-height: 1.2; font-weight: var(--fw-medium); letter-spacing: -.01em; }
.mn2-here { padding: 4px 8px; font-size: var(--fs-label); rotate: -3deg; }
.mn2-desc { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-600); }
.mn2-link:hover .mn2-name > :not(.mn2-here) { text-decoration: underline; text-underline-offset: 4px; }
.mn2-link:hover .mn2-name:not(:has(> span)) { text-decoration: underline; text-underline-offset: 4px; }
.mn2-tog { flex: none; display: grid; place-items: center; width: 44px; height: 44px; margin-right: -10px; color: var(--gray-900); }
.mn2-caret { width: 20px; height: 20px; transition: rotate var(--dur-fast) var(--ease-out); }
.mn2-tog[aria-expanded="true"] .mn2-caret { rotate: 180deg; }
.mn2-panel { padding: 0 0 20px 40px; }
.mn2-group + .mn2-group { margin-top: 12px; }
.mn2-glabel { padding-bottom: 2px; font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.mn2-subs li + li { border-top: 1px solid var(--gray-200); }
.mn2-sub { display: flex; flex-wrap: wrap; align-items: center; min-height: 44px; padding: 8px 0; font-size: var(--fs-body); line-height: 1.3; }
.mn2-sub:hover { color: var(--brand-600); text-decoration: underline; text-underline-offset: 4px; }
/* Destacado del panel, solo texto: etiqueta inclinada + titular */
.mn2-feat { display: grid; justify-items: start; gap: 8px; margin-top: 18px; padding-top: 16px; border-top: var(--border-rule) solid var(--gray-900); }
.mn2-feat__tag { margin-left: 2px; font-size: var(--fs-label); padding: 4px 10px; }
.mn2-feat__t { font-size: 1.0625rem; line-height: 1.3; font-weight: var(--fw-medium); text-wrap: pretty; }
.mn2-feat__m { font-size: var(--fs-label); color: var(--gray-600); }
.mn2-feat:hover .mn2-feat__t { text-decoration: underline; text-underline-offset: 4px; }
'''


# ============================================================================ 3 · Palabras
def opt3():
    p = "mn3"
    meta, cuando = programa(p)
    palabras, paneles = [], []
    for it in PRIMARIO:
        clave = it["clave"]
        if clave not in PANELES:
            palabras.append(f'<li><a class="{p}-w {p}-w--link" href="{e(destino(it))}" aria-current="page">'
                            f'<span class="{p}-strip">{nombre(it)}</span></a></li>')
            continue
        inner = f'<span class="{p}-w__t">{nombre(it)}</span>{ico("caret-down", "icon " + p + "-caret")}'
        cls = f'{p}-w{" " + p + "-w--jr" if clave == "junior" else ""}'
        palabras.append(f'<li>{toggle(p, it, cls, inner)}</li>')
        panel = PANELES[clave]
        if panel.get("z0"):
            vis, sr, href = panel["z0"]
            cabeza = (f'<a class="{p}-go" href="{e(href)}"><span class="visually-hidden">{e(sr)}</span>{e(vis)}'
                      f'{ico("arrow-right", "icon " + p + "-go__i")}</a>')
        else:  # «Más» no tiene portada propia: enlaza al pie, como la barra azul
            cabeza = (f'<a class="{p}-go" href="#pie-enlaces">Más secciones'
                      f'<span class="visually-hidden">: en el pie de página</span>{ico("arrow-right", "icon " + p + "-go__i")}</a>')
        gs = []
        for i, (r, links) in enumerate(grupos(clave)):
            gid = f"{p}-g-{clave}-{i}"
            lis = "".join(f'<li><a class="{p}-sub" href="{e(h)}">{sub_texto(t, h, p)}</a></li>' for t, h in links)
            gs.append(f'<div class="{p}-g"><p class="{p}-gl" id="{gid}">{e(r)}</p>'
                      f'<ul class="{p}-subs" role="list" aria-labelledby="{gid}">{lis}</ul></div>')
        paneles.append(f'<div class="{p}-panel" id="hoja-{clave}" hidden>{cabeza}{"".join(gs)}</div>')
    nav = (f'<nav class="{p}-nav" aria-label="Menú: secciones" data-anchor="junior">'
           f'<ul class="{p}-words" role="list">{"".join(palabras)}</ul>{"".join(paneles)}</nav>')
    ahora = f'''
      <section class="{p}-now" aria-labelledby="{p}-ahora">
        <h2 class="{p}-h" id="{p}-ahora">Ahora</h2>
        <ul role="list">
          <li><a class="{p}-line" href="partido.html">
            <span class="{p}-line__k">{ind(p)}En juego, minuto {MIN}</span>
            <span class="{p}-line__t"><span aria-hidden="true">{e(LOC)} {GL}-{GV} {e(VIS)}</span>{marcador_sr()}, {e(TORNEO.replace(" · ", ", "))}.</span>
            {ico("caret-right", "icon " + p + "-line__go")}</a></li>
          <li><a class="{p}-line" href="en-vivo.html">
            <span class="{p}-line__k {p}-line__k--quiet">{meta}</span>
            <span class="{p}-line__t">El show de las mañanas. {cuando}</span>
            {ico("caret-right", "icon " + p + "-line__go")}</a></li>
        </ul>
      </section>'''
    redes = "".join(f'<li><a href="{r["url"]}" target="_blank" rel="noopener">{e(r["nombre"])}{ico("arrow-up-right", "icon " + p + "-ext")}'
                    f'<span class="visually-hidden"> (se abre en una pestaña nueva)</span></a></li>' for r in REDES)
    pie = (f'<div class="{p}-redes"><p class="{p}-redes__l" id="{p}-redes">Habla Deportes en redes</p>'
           f'<ul class="{p}-social" role="list" aria-labelledby="{p}-redes">{redes}</ul></div>')
    return hoja(p, buscador(p, "Buscar") + nav + ahora + pie)


CSS3 = common_css("mn3") + '''
/* ===== 3 · Palabras: las secciones como un titular; la que se abre queda subrayada ===== */
.mn3-search__input { font-size: 1.25rem; }
.mn3-nav { margin-top: 24px; padding-top: 12px; border-top: var(--border-rule) solid var(--gray-900); }
.mn3-words { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0 22px; }
.mn3-words > li { max-width: 100%; }
.mn3-w { display: inline-flex; align-items: center; gap: 6px; min-height: 52px; max-width: 100%; text-align: left;
  font-size: 2rem; line-height: 1.1; letter-spacing: -.03em; font-weight: var(--fw-medium); color: var(--gray-900); }
.mn3-w--link { padding-right: 4px; }
.mn3-w--link .mn3-strip { padding: .02em .18em .08em; margin-left: -.06em; }
.mn3-w--link:hover .mn3-strip { background: var(--brand-700); }
.mn3-caret { flex: none; width: 18px; height: 18px; margin-top: 4px; color: var(--gray-600); transition: rotate var(--dur-fast) var(--ease-out); }
.mn3-w:hover .mn3-w__t { text-decoration: underline; text-decoration-color: var(--gray-400); text-decoration-thickness: 2px; text-underline-offset: 7px; }
.mn3-w[aria-expanded="true"] { color: var(--brand-600); }
.mn3-w[aria-expanded="true"] .mn3-w__t { text-decoration: underline; text-decoration-color: currentColor; text-decoration-thickness: 3px; text-underline-offset: 7px; }
.mn3-w[aria-expanded="true"] .mn3-caret { rotate: 180deg; color: currentColor; }
.mn3-w--jr[aria-expanded="true"] { color: var(--junior-700); }
/* Panel: debajo del bloque de palabras, en ficha rótulo | enlaces */
.mn3-panel { margin-top: 12px; padding-top: 4px; border-top: 1px solid var(--gray-200); }
.mn3-go { display: inline-flex; align-items: center; gap: 8px; min-height: 48px; font-size: 1.125rem; font-weight: var(--fw-medium); color: var(--brand-600); }
.mn3-go:hover { text-decoration: underline; text-underline-offset: 4px; }
.mn3-go__i { width: 18px; height: 18px; }
.mn3-g { display: grid; grid-template-columns: 96px minmax(0, 1fr); gap: 0 14px; padding: 6px 0; border-top: 1px solid var(--gray-200); }
.mn3-gl { padding-top: 13px; font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.mn3-sub { display: flex; flex-wrap: wrap; align-items: center; min-height: 44px; padding: 6px 0; font-size: var(--fs-body); line-height: 1.3; }
.mn3-sub:hover { color: var(--brand-600); text-decoration: underline; text-underline-offset: 4px; }
/* Ahora: dos frases, no tarjetas */
.mn3-now { margin-top: 32px; }
.mn3-now ul { margin-top: 4px; }
.mn3-now li + li { border-top: 1px solid var(--gray-200); }
.mn3-line { display: grid; grid-template-columns: minmax(0, 1fr) 18px; gap: 4px 12px; align-items: center; padding: 14px 0; }
.mn3-line > span { grid-column: 1; }
.mn3-line__go { grid-column: 2; grid-row: 1 / span 2; width: 18px; height: 18px; color: var(--brand-600); }
.mn3-line__k { display: flex; align-items: center; gap: 8px; font-size: var(--fs-meta); font-weight: var(--fw-medium); color: var(--brand-600); font-variant-numeric: var(--numeric); }
.mn3-line__k--quiet { color: var(--gray-600); font-weight: var(--fw-regular); }
.mn3-line__t { font-size: 1.0625rem; line-height: 1.4; text-wrap: pretty; font-variant-numeric: var(--numeric); }
.mn3-line:hover .mn3-line__t { text-decoration: underline; text-underline-offset: 4px; }
/* Redes en texto */
.mn3-social { display: flex; flex-wrap: wrap; gap: 0 18px; }
.mn3-social a { display: inline-flex; align-items: center; gap: 4px; min-height: 44px; font-size: var(--fs-body); }
.mn3-social a:hover { color: var(--brand-600); text-decoration: underline; text-underline-offset: 4px; }
.mn3-ext { width: 14px; height: 14px; color: var(--gray-600); }
'''


# ============================================================================ 4 · Recortes
def opt4():
    p = "mn4"
    meta, cuando = programa(p)
    ahora = f'''
      <section class="{p}-now" aria-labelledby="{p}-ahora">
        <div class="{p}-now__head"><h2 class="{p}-tag" id="{p}-ahora">Ahora</h2>
          <span class="{p}-st">{ind(p)}En juego, minuto {MIN}</span></div>
        <a class="{p}-score" href="partido.html">
          <span class="{p}-score__row" aria-hidden="true"><span class="{p}-team">{e(LOC)}</span><span class="{p}-goals">{GL}-{GV}</span><span class="{p}-team {p}-team--v">{e(VIS)}</span></span>
          {marcador_sr()}
          <span class="{p}-score__meta">{e(TORNEO)} · {e(CANAL)}</span>
          <span class="{p}-score__cta">Seguir el partido{ico("arrow-right", "icon " + p + "-arr")}</span>
        </a>
        <a class="{p}-show" href="en-vivo.html"><span class="{p}-show__k">{meta}</span>
          <span class="{p}-show__t">El show de las mañanas · {cuando}</span>{ico("arrow-right", "icon " + p + "-arr")}</a>
      </section>'''
    filas = []
    for n, it in enumerate(PRIMARIO):
        clave = it["clave"]
        cur = ' aria-current="page"' if clave == "inicio" else ""
        aqui = (f'<span class="{p}-here" aria-hidden="true">{ico("check", "icon " + p + "-here__i")}Estás aquí</span>' if cur else "")
        enlace = (f'<a class="{p}-link" href="{e(destino(it))}"{cur}><span class="{p}-strip {p}-name">{nombre(it)}</span>'
                  f'<span class="{p}-desc">{e(DESC[clave])}{aqui}</span></a>')
        if clave not in PANELES:
            filas.append(f'<li class="{p}-sec"><div class="{p}-row">{enlace}</div></li>')
            continue
        gs = []
        for i, (r, links) in enumerate(grupos(clave)):
            gid = f"{p}-g-{clave}-{i}"
            lis = "".join(f'<li><a class="{p}-sub" href="{e(h)}"><span>{sub_texto(t, h, p)}</span>{ico("arrow-right", "icon " + p + "-sub__i")}</a></li>'
                          for t, h in links)
            gs.append(f'<div class="{p}-group"><p class="{p}-gtag" id="{gid}">{e(r)}</p>'
                      f'<ul class="{p}-subs" role="list" aria-labelledby="{gid}">{lis}</ul></div>')
        filas.append(f'<li class="{p}-sec" data-anchor="{clave}"><div class="{p}-row">{enlace}{toggle(p, it)}</div>'
                     f'<div class="{p}-panel" id="hoja-{clave}" hidden>{"".join(gs)}</div></li>')
    secciones = (f'<nav class="{p}-nav" aria-label="Menú: secciones"><ul class="{p}-list" role="list">{"".join(filas)}</ul></nav>')
    return hoja(p, buscador(p) + sugerencias(p, "Prueba con") + ahora + secciones + redes_iconos(p))


CSS4 = common_css("mn4") + '''
/* ===== 4 · Recortes: cada sección sobre su tira azul, como los nombres del Mercado ===== */
.mn4-sug { display: flex; flex-wrap: wrap; align-items: center; gap: 0 12px; margin-top: 2px; }
.mn4-sug__l { font-size: var(--fs-label); color: var(--gray-600); }
.mn4-sug__list { display: flex; flex-wrap: wrap; gap: 0 12px; }
.mn4-sug__list a { display: inline-flex; align-items: center; min-height: 44px; font-size: var(--fs-meta); color: var(--brand-600); }
.mn4-sug__list a:hover { text-decoration: underline; text-underline-offset: 4px; }
/* Ahora: etiqueta inclinada y marcador tipográfico, sin caja */
.mn4-now { margin-top: 20px; padding-bottom: 8px; }
.mn4-now__head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 12px; }
.mn4-now__head .mn4-tag { margin-left: 3px; }
.mn4-st { display: inline-flex; align-items: center; gap: 8px; font-size: var(--fs-meta); color: var(--brand-600); font-variant-numeric: var(--numeric); }
.mn4-score { display: grid; gap: 4px; margin-top: 14px; padding-bottom: 16px; border-bottom: 1px solid var(--gray-200); }
.mn4-score__row { display: flex; align-items: baseline; gap: 12px; font-size: 1.875rem; line-height: 1.05; letter-spacing: -.03em; font-weight: var(--fw-medium); }
.mn4-goals { color: var(--brand-600); font-variant-numeric: var(--numeric); }
.mn4-score__meta { font-size: var(--fs-label); color: var(--gray-600); }
.mn4-score__cta, .mn4-show { display: inline-flex; align-items: center; gap: 6px; font-size: var(--fs-meta); color: var(--brand-600); }
.mn4-score__cta { margin-top: 4px; min-height: 28px; }
.mn4-arr { flex: none; width: 16px; height: 16px; }
.mn4-score:hover .mn4-score__cta, .mn4-show:hover .mn4-show__t { text-decoration: underline; text-underline-offset: 4px; }
.mn4-show { display: grid; grid-template-columns: minmax(0, 1fr) 16px; gap: 2px 10px; padding: 12px 0; color: var(--gray-900); }
.mn4-show > span { grid-column: 1; }
.mn4-show .mn4-arr { grid-column: 2; grid-row: 1 / span 2; color: var(--brand-600); }
.mn4-show__k { font-size: var(--fs-label); color: var(--gray-600); }
.mn4-show__t { font-size: var(--fs-body); line-height: 1.35; }
/* Secciones: nombre sobre tira azul, giro alterno; bajada gris debajo */
.mn4-nav { margin-top: 12px; border-top: var(--border-rule) solid var(--gray-900); }
.mn4-sec { border-bottom: 1px solid var(--gray-200); }
.mn4-sec:last-child { border-bottom: 0; }
.mn4-row { display: flex; align-items: center; gap: 8px; min-height: 76px; }
.mn4-link { flex: 1; min-width: 0; display: grid; justify-items: start; gap: 6px; align-self: stretch; align-content: center; padding: 14px 0; }
.mn4-name { margin-left: 2px; font-size: 1.375rem; line-height: 1.15; font-weight: var(--fw-medium); letter-spacing: -.01em; transition: rotate var(--dur-fast) var(--ease-out), background var(--dur-fast) var(--ease-out); }
.mn4-sec:nth-child(even) .mn4-name { rotate: 1.5deg; }
.mn4-link:hover .mn4-name { background: var(--brand-700); }
.mn4-desc { display: flex; flex-wrap: wrap; align-items: center; gap: 0 10px; font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-600); }
.mn4-here { display: inline-flex; align-items: center; gap: 4px; color: var(--brand-600); font-weight: var(--fw-medium); }
.mn4-here__i { width: 14px; height: 14px; }
.mn4-tog { flex: none; display: grid; place-items: center; width: 44px; height: 44px; margin-right: -10px; color: var(--gray-900); }
.mn4-caret { width: 22px; height: 22px; transition: rotate var(--dur-fast) var(--ease-out); }
.mn4-tog[aria-expanded="true"] .mn4-caret { rotate: 180deg; color: var(--brand-600); }
/* Abierta: la tira se endereza y oscurece; la bajada se subraya */
.mn4-sec:has(.mn4-tog[aria-expanded="true"]) .mn4-name { rotate: 0deg; background: var(--brand-800); }
.mn4-sec:has(.mn4-tog[aria-expanded="true"]) .mn4-desc { color: var(--gray-900); text-decoration: underline; text-decoration-color: var(--brand-600); text-decoration-thickness: 2px; text-underline-offset: 5px; }
.mn4-panel { padding: 0 0 18px; }
.mn4-group { padding-top: 14px; }
.mn4-gtag { display: inline-flex; margin: 0 0 6px 3px; padding: 4px 10px; background: var(--white); color: var(--brand-600);
  outline: 1px solid var(--gray-200); outline-offset: -1px; font-size: var(--fs-label); font-weight: var(--fw-medium); line-height: 1.2; rotate: -2deg; }
.mn4-subs li + li { border-top: 1px solid var(--gray-200); }
.mn4-sub { display: grid; grid-template-columns: minmax(0, 1fr) 16px; gap: 12px; align-items: center; min-height: 44px; padding: 8px 0; font-size: var(--fs-body); line-height: 1.3; }
.mn4-sub > span { display: flex; flex-wrap: wrap; align-items: center; }
.mn4-sub__i { width: 16px; height: 16px; color: var(--brand-600); }
.mn4-sub:hover > span { color: var(--brand-600); text-decoration: underline; text-underline-offset: 4px; }
'''


# ============================================================================ Lámina, marcos y conmutador
OPTS = {
    1: ("Sumario", "Sumario", opt1, CSS1,
        "Un índice tipográfico en una sola columna: los seis nombres grandes, en Inter 500, separados por una línea gris. "
        "Sin miniaturas ni bajadas. La tira azul irregular marca solo la sección en la que está el lector; la sección "
        "que se abre se subraya en azul (en rojo si es Junior). «Ahora» y «Secciones» llevan el título de la Home con filete negro.",
        ["Título de sección con filete negro de 2 px", "Tira azul irregular (la palabra «nadie» del hero) en la sección actual",
         "Filas con línea gris delgada", "Indicador de tres tramos en azul para el partido en juego", "Subrayado al pasar y al abrir",
         "Iconos Phosphor: lupa, caret y redes"]),
    2: ("Portada", "Portada", opt2, CSS2,
        "La hoja se arma con las piezas de los módulos de la Home: filas como las del Mercado (columna de 58 px a la "
        "izquierda), los escudos pegados del partido y el marcador sobre la tira azul. Cada sección lleva su icono Phosphor "
        "(el de Junior en rojo) y una bajada. Al abrirla, el icono pasa a relleno y al final aparece lo último de la sección, solo en texto.",
        ["Título de sección con filete negro de 2 px", "Filas tipo .mkt-slip con escudos pegados", "Tira azul en el marcador",
         "Etiqueta inclinada («Estás aquí» y destacado)", "Iconos Phosphor de la barra inferior, de línea a relleno",
         "Indicador de tres tramos", "Rojo de Junior solo en su icono"]),
    3: ("Palabras", "Palabras", opt3, CSS3,
        "Las secciones se leen como un titular: un bloque de palabras grandes que se parte en líneas. Cada palabra abre su "
        "panel debajo del bloque, con el enlace a la portada de la sección y los grupos en ficha rótulo | enlaces. La palabra "
        "abierta se subraya (rojo si es Junior). «Ahora» son dos frases y las redes van en texto.",
        ["Filete negro de 2 px sobre las secciones y «Ahora»", "Tira azul irregular en la sección actual",
         "Subrayado grueso al seleccionar", "Filas con línea gris", "Indicador de tres tramos", "Iconos Phosphor: lupa, caret y flechas"]),
    4: ("Recortes", "Recortes", opt4, CSS4,
        "Cada sección es un recorte: su nombre va sobre la tira azul irregular con giro alterno, como los nombres del "
        "Mercado de fichajes. Arriba, «Ahora» es una etiqueta inclinada y un marcador grande, solo tipográfico. Al abrir "
        "una sección, su tira se endereza y los grupos llevan etiquetas de papel inclinadas.",
        ["Tira azul irregular en cada sección (valores de .mkt-t)", "Etiqueta inclinada («Ahora» y rótulos de grupo)",
         "Filete negro de 2 px sobre la lista", "Filas con línea gris y flecha", "Indicador de tres tramos", "Iconos Phosphor"]),
}

HEAD_JS = '''<script>
(function () {
  var d = document.documentElement, q = new URLSearchParams(location.search);
  if (q.get('marco')) { d.classList.add('mn-marco'); }
  else if (window.matchMedia('(min-width: 1024px)').matches) { d.classList.add('mn-board'); }
  else { d.classList.add('mn-solo'); }
  var mq = window.matchMedia('(min-width: 1024px)');
  var flip = function () { if (!q.get('marco')) location.reload(); };
  if (mq.addEventListener) mq.addEventListener('change', flip);
})();
</script>'''

BODY_JS = '''<script>
(function () {
  var d = document.documentElement, q = new URLSearchParams(location.search);
  var run = function () {
    if (d.classList.contains('mn-board')) return;
    var btn = document.querySelector('.site-header [data-menu-toggle]');
    var sheet = document.querySelector('[data-menu]');
    if (!btn || !sheet) return;
    var pressed = document.querySelectorAll('.mn-switch [data-estado]');
    var state = function (s) {
      if (btn.getAttribute('aria-expanded') !== 'true') btn.click();
      var t = sheet.querySelector('[aria-controls="hoja-junior"]');
      var on = t.getAttribute('aria-expanded') === 'true';
      if ((s === 'junior') !== on) t.click();
      pressed.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-estado') === s)); });
      requestAnimationFrame(function () {
        if (s !== 'junior') { sheet.scrollTop = 0; return; }
        var a = sheet.querySelector('[data-anchor="junior"]') || t;
        sheet.scrollTop += a.getBoundingClientRect().top - sheet.getBoundingClientRect().top - 8;
      });
    };
    pressed.forEach(function (b) { b.addEventListener('click', function () { state(b.getAttribute('data-estado')); }); });
    state(q.get('estado') === 'junior' ? 'junior' : 'abierto');
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
</script>'''

SWITCH = ('<div class="mn-switch" role="group" aria-label="Estado de la maqueta"><span class="mn-switch__l">Maqueta</span>'
          '<button type="button" data-estado="abierto" aria-pressed="true">Menú abierto</button>'
          '<button type="button" data-estado="junior" aria-pressed="false">Junior desplegada</button></div>')

FRAME_CSS = '''
/* ---- Modos de la maqueta: lámina (>= 1024), Home con la hoja abierta (< 1024) y marco (iframe) ---- */
html.mn-board body > :not(.mnb) { display: none !important; }
html:not(.mn-board) .mnb { display: none; }
html:not(.mn-solo) .mn-switch { display: none; }
html.mn-marco .menu-sheet, html.mn-board .menu-sheet { bottom: 0; }
html.mn-solo .menu-sheet { bottom: 56px; }
.mn-switch { position: fixed; right: 0; bottom: 0; left: 0; z-index: 1000; display: flex; align-items: center; gap: 4px; height: 56px; padding: 0 12px;
  background: var(--white); border-top: 1px solid var(--gray-200); font-family: var(--font-text); }
.mn-switch__l { margin-right: auto; font-size: var(--fs-label); color: var(--gray-600); }
.mn-switch button { min-height: 44px; padding: 0 10px; border: 0; background: none; color: var(--gray-700); font: var(--fw-regular) var(--fs-meta)/1.2 var(--font-text); cursor: pointer; }
.mn-switch button[aria-pressed="true"] { color: var(--brand-600); font-weight: var(--fw-medium); text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px; }
.mn-switch button:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: -2px; }
/* Lámina */
.mnb { min-height: 100vh; background: var(--white); color: var(--gray-900); font-family: var(--font-text); }
.mnb :where(h1, h2, p, ul, figure) { margin: 0; }
.mnb ul { padding: 0; list-style: none; }
.mnb-inner { display: grid; grid-template-columns: minmax(0, 1fr) 377px 377px; gap: 40px; align-items: start; max-width: 1360px; margin: 0 auto; padding: 32px 40px 40px; }
.mnb-text { display: grid; gap: 18px; padding-top: 12px; border-top: var(--border-rule) solid var(--gray-900); }
.mnb-kicker { font-size: var(--fs-meta); color: var(--gray-600); }
.mnb-title { font-family: var(--font-text); font-weight: var(--fw-medium); font-size: 2.5rem; line-height: 1.05; letter-spacing: -.03em; }
.mnb-title span { display: inline-block; padding: .02em .18em .08em; background: var(--brand-600); color: var(--white); rotate: -2deg;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }
.mnb-dek { font-size: var(--fs-body); line-height: 1.55; color: var(--gray-700); }
.mnb-h { font-family: var(--font-text); font-weight: var(--fw-medium); font-size: var(--fs-meta); color: var(--gray-600); }
.mnb-list li { padding: 7px 0; border-top: 1px solid var(--gray-200); font-size: var(--fs-meta); line-height: 1.4; }
.mnb-note { font-size: var(--fs-label); line-height: 1.45; color: var(--gray-600); }
.mnb-nav ul { display: flex; flex-wrap: wrap; gap: 0 16px; }
.mnb-nav a { display: inline-flex; align-items: center; min-height: 44px; color: var(--gray-900); text-decoration: none; font-size: var(--fs-body); }
.mnb-nav a:hover { color: var(--brand-600); text-decoration: underline; text-underline-offset: 4px; }
.mnb-nav a[aria-current] { color: var(--brand-600); font-weight: var(--fw-medium); text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px; }
.mnb-phone { display: grid; gap: 10px; }
.mnb-phone iframe { display: block; width: 375px; height: 812px; border: 1px solid var(--gray-400); border-radius: 28px; background: var(--white); }
.mnb-phone figcaption { font-size: var(--fs-meta); color: var(--gray-700); }
.mnb-phone figcaption b { font-weight: var(--fw-medium); color: var(--gray-900); }
@media (max-width: 1299px) {
  .mnb-inner { grid-template-columns: 377px 377px; justify-content: center; }
  .mnb-text { grid-column: 1 / -1; }
}
'''


def lamina(n, titulo, palabra, desc, recursos):
    actual = ' aria-current="page"'
    nav = "".join(f'<li><a href="menu-{k}.html"{actual if k == n else ""}>{k} · {OPTS[k][0]}</a></li>' for k in OPTS)
    rec = "".join(f"<li>{e(r)}</li>" for r in recursos)
    marcos = "".join(
        f'<figure class="mnb-phone"><iframe src="menu-{n}.html?marco=1&amp;estado={est}" title="Opción {n}, {e(cap)}" '
        f'width="375" height="812"></iframe><figcaption><b>{i}.</b> {e(cap)} · 375 × 812</figcaption></figure>'
        for i, (est, cap) in enumerate([("abierto", "Menú abierto"), ("junior", "Junior desplegada")], 1))
    return f'''
<div class="mnb">
  <div class="mnb-inner">
    <div class="mnb-text">
      <p class="mnb-kicker">Menú móvil (botón «Menú», menos de 1024 px) · opción {n} de 4</p>
      <h1 class="mnb-title"><span>{e(palabra)}</span></h1>
      <p class="mnb-dek">{e(desc)}</p>
      <h2 class="mnb-h">Recursos de la casa</h2>
      <ul class="mnb-list">{rec}</ul>
      <p class="mnb-note">Rutas y subsecciones: las mismas del megamenú de escritorio (sitio.py). Partido, programa y titulares:
        data-ejemplo.json. Los dos teléfonos son la página real: se puede tocar, abrir otras secciones y cerrar con Escape.</p>
      <nav class="mnb-nav" aria-label="Opciones del menú móvil"><ul>{nav}</ul></nav>
    </div>
    {marcos}
  </div>
</div>'''


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


def sprite_extra():
    out = []
    for n in EXTRA_ICONOS:
        if f'id="i-{n}"' in SRC:
            continue
        svg = (BASE / "nueva-src" / "iconos" / f"{n}.svg").read_text(encoding="utf-8")
        cuerpo = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", svg, flags=re.S)
        out.append(f'<symbol id="i-{n}" viewBox="0 0 256 256" fill="currentColor">{cuerpo}</symbol>')
    return "".join(out)


start = SRC.index('<div class="menu-sheet" id="menu-movil"')
end = SRC.index("</ul></div></div>", SRC.index('<ul class="sheet-social"', start)) + len("</ul></div></div>")
for n, (titulo, palabra, fn, css, desc, recursos) in OPTS.items():
    sheet = fn()
    page = SRC[:start] + sheet + SRC[end:]
    page = page.replace('<symbol id="i-', sprite_extra() + '<symbol id="i-', 1)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>Menú móvil, opción {n}: {titulo.lower()} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  {HEAD_JS}\n  <style>{css}{FRAME_CSS}  </style>\n</head>", 1)
    page = page.replace("</body>", f"{SWITCH}\n{lamina(n, titulo, palabra, desc, recursos)}\n{BODY_JS}\n</body>", 1)
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en la opción {n}"
    for bad in ("TikTok", "WhatsApp", "radio.html", "uppercase", "italic", "font-weight: 6", "font-weight: 7",
                "font-weight: 8", "font-weight: 9", "box-shadow: 0 2", "live-pill", "live-dot", "junior-600"):
        assert bad not in sheet + css, f"{bad} en la opción {n}"
    assert page.count('id="menu-movil"') == 1
    (OUT / f"menu-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
