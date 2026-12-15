#!/usr/bin/env python3
"""Junior FC, variante 1 «Marcador»: html/nueva/opciones/junior-1.html

Encargo: el cliente siente el bloque rojo de Junior desordenado y con exceso de información (cabecera con botón,
rótulo, marcador, titular, torneo, tres cifras, dos acciones, foto con escudos, cromo de la crónica, cuatro
titulares, tarjeta del próximo partido con botón, patrocinio y nota de ejemplo: todo compite).

La variante: el marcador del último partido manda. Tres niveles y una sola alineación (el canto izquierdo del
contenedor):
  N1 · el marcador: escudos de Pasto y Junior en discos claros, 0 y 1 enormes en Archivo 500 al 75 %, una línea de
       torneo, fecha y hora, y el único botón del bloque («Ver la crónica»).
  N2 · el título del bloque «Junior FC» (el mismo de la Home) con el enlace de texto «Ir a Junior FC».
  N3 · una sola columna secundaria con filetes blancos de 1 px: el próximo partido (titular, «Próximo partido ·
       fecha» y el enlace de texto «Ver la previa») y tres titulares (titular + «categoría · tiempo»).
Se quitan: el rótulo «El partido de Junior», el titular del partido, las tres cifras, «Todos los partidos de la
fecha», la foto con escudos, el cromo de la crónica, extractos, el patrocinio, la nota de dato de ejemplo y los
puntos decorativos. No se usa ninguna foto: sobre el rojo, el marcador tipográfico se lee más rápido que una foto
detrás de los números (que exigiría velos y rompería el contraste medido).

Página: el menú flotante de la Home, una franja de papel, el bloque rojo (con el canto irregular de .hm-blk) y otra
franja de papel. Reutiliza el CSS compartido (tokens, base, components, pages*) y añade un <style> con prefijo .j1-.
Datos y textos: todos salen de la Home vigente (html/nueva/index.html, de solo lectura).

El build falla ante: negritas, cursivas, mayúsculas sostenidas, rayas largas, sombras, degradados, desenfoques,
bordes, colores literales, rojo fuera del bloque, fotos repetidas, enlaces rotos o «#», textos que no estén en la
Home, más de 6 elementos en el bloque o más de un botón. Después abre la página en Chrome sin ventana (protocolo de
depuración propio, no el panel compartido) a 1440, 1024, 768 y 375 y falla ante desborde horizontal, objetivos
< 44 px, texto < 14 px, contraste por debajo de AA, pesos o estilos prohibidos, rojo fuera del bloque, alineaciones
izquierdas distintas y botón que no ocupe todo el ancho en móvil. SIN_NAVEGADOR=1 salta esa parte (y lo dice);
CAPTURAS=<carpeta> guarda capturas del bloque.

No toca la Home, nueva-src, los CSS compartidos ni main.js. No hace commit.
Uso: python3 propuesta/nueva/portada-opciones/gen_junior_1.py"""
import html as H
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUEVA = HERE.parents[1] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")
OUT = NUEVA / "opciones" / "junior-1.html"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTHS = (1440, 1024, 768, 375)
MAX_ELEMENTOS = 6

# El bloque de Junior de la Home vigente: de aquí salen todos los datos (nada se inventa)
JR = SRC[SRC.index('<section class="hm-blk hm-jr"'):]
JR = JR[:JR.index("</section>") + len("</section>")]


def txt(pat, s=JR):
    m = re.search(pat, s, flags=re.S)
    assert m, f"no encuentro {pat} en el bloque de Junior de la Home"
    return H.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()


TITULO = txt(r'<h2 class="hm-h2" id="m5">(.*?)</h2>')                                   # Junior FC
IR = txt(r'<a class="btn[^"]*" href="junior\.html">(.*?)<svg')                         # Ir a Junior FC
LECTOR = txt(r'<p class="hm-score"><span class="visually-hidden">(.*?)</span>')         # Pasto 0, Junior 1
EQUIPOS = re.findall(r'<span class="hm-score__team" aria-hidden="true">(.*?)</span>', JR)
GOLES = re.findall(r'<span class="hm-score__n" aria-hidden="true">(.*?)</span>', JR)
TORNEO = txt(r'<p class="hm-match__m">(.*?)</p>')                                        # Liga BetPlay · Fecha 19 · …
CRONICA = txt(r'href="partido\.html">(Ver la crónica)<')
CRONICA_SR = txt(r'Ver la crónica<span class="visually-hidden">(.*?)</span>')
PROX_L = txt(r'<div class="hm-nextm"><p class="hm-band-jr">(.*?)</p>')                  # Próximo partido
PROX_SR = txt(r'<p class="hm-nextm__vs"><span class="visually-hidden">(.*?)</span>')    # Junior contra Millonarios
PROX_T = txt(r'<p class="hm-nextm__t">(.*?)</p>')                                       # Junior vs. Millonarios
PROX_DT, PROX_CUANDO = re.search(r'<p class="hm-nextm__m"><time datetime="([^"]+)">(.*?)</time>', JR).groups()
PREVIA = txt(r'href="partido\.html">(Ver la previa)<')
PREVIA_SR = txt(r'Ver la previa<span class="visually-hidden">(.*?)</span>')
TITULARES = []
for li in re.findall(r'<li class="hm-jl">(.*?)</li>', JR, flags=re.S):
    TITULARES.append(dict(cat=txt(r'<p class="hm-jl__topic">(.*?)</p>', li), href=re.search(r'href="([^"]+)"', li).group(1),
                          titulo=txt(r'<a class="hm-jl__t[^"]*"[^>]*>(?:.*?</span>)?(?:<span class="visually-hidden">Video: </span>)?(.*?)</a>', li),
                          vid="hm-jl__vid" in li, cuando=txt(r'<p class="hm-jl__m">(.*?)</p>', li)))
assert len(TITULARES) == 4 and len(EQUIPOS) == 2 and len(GOLES) == 2, "la Home cambió: revisa los datos del bloque"
# Tres titulares con tres categorías distintas, del más reciente al más antiguo: el video del Metropolitano (15 min),
# Plantel (hace 9 horas) y Tabla (ayer). Se deja fuera el segundo «Hinchada» para no repetir categoría.
ELEGIDOS = [TITULARES[2], TITULARES[1], TITULARES[3]]


def ico(name, cls="icon"):
    assert f'id="i-{name}"' in SRC, f"icono {name} sin símbolo en el sprite"
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def escudo(clave):
    m = re.search(r'<img\b[^>]*\bsrc="assets/img/escudo-' + re.escape(clave) + r'\.webp"[^>]*>', SRC)
    assert m, f"el escudo {clave} no está en la Home"
    a = dict(re.findall(r'([a-z-]+)="([^"]*)"', m.group(0)))
    return f'<img class="j1-crest__img" src="assets/img/escudo-{clave}.webp" alt="" width="{a["width"]}" height="{a["height"]}" loading="lazy" decoding="async">'


def e(s):
    return H.escape(s, quote=False)


# ============================================================================ marcado
def seccion():
    loc, vis = EQUIPOS
    gl, gv = GOLES
    claves = {"Pasto": "pasto", "Junior": "junior"}
    equipo = lambda n: (f'<span class="j1-team" aria-hidden="true"><span class="j1-crest">{escudo(claves[n])}</span>'
                        f'<span class="j1-team__n">{e(n)}</span></span>')
    cabecera = (f'<div class="hm-head j1-head" data-j1-el="título"><h2 class="hm-h2" id="j1-t">{e(TITULO)}</h2>'
                f'<a class="j1-link" href="junior.html">{e(IR)}{ico("arrow-right")}</a></div>')
    marcador = (f'<div class="j1-match" data-j1-el="marcador">'
                f'<p class="j1-score"><span class="visually-hidden">{e(LECTOR)}</span>{equipo(loc)}'
                f'<span class="j1-n" aria-hidden="true">{gl}</span><span class="j1-sep" aria-hidden="true"></span>'
                f'<span class="j1-n" aria-hidden="true">{gv}</span>{equipo(vis)}</p>'
                f'<p class="j1-torneo">{e(TORNEO)}</p></div>')
    boton = (f'<div class="j1-cta" data-j1-el="botón"><a class="btn btn--primary btn--on-dark btn--end btn--wide" href="partido.html">'
             f'{e(CRONICA)}<span class="visually-hidden">{e(CRONICA_SR)}</span>{ico("arrow-right")}</a></div>')
    proximo = (f'<div class="j1-row j1-next" data-j1-el="próximo partido"><p class="j1-row__t">{e(PROX_T)}</p>'
               f'<p class="j1-meta"><span>{e(PROX_L)}</span><span class="j1-dot" aria-hidden="true">·</span>'
               f'<time datetime="{PROX_DT}">{e(PROX_CUANDO)}</time></p>'
               f'<a class="j1-link j1-next__a" href="partido.html">{e(PREVIA)}<span class="visually-hidden">{e(PREVIA_SR)}</span>{ico("arrow-right")}</a></div>')
    filas = "".join(
        f'<li class="j1-row"><a class="j1-row__t j1-stretch" href="{t["href"]}">'
        + ('<span class="visually-hidden">Video: </span>' if t["vid"] else "") + f'{e(t["titulo"])}</a>'
        f'<p class="j1-meta">' + (f'<span class="j1-vid" aria-hidden="true">{ico("play-fill")}</span>' if t["vid"] else "")
        + f'<span>{e(t["cat"])}</span><span class="j1-dot" aria-hidden="true">·</span><span>{e(t["cuando"])}</span></p></li>'
        for t in ELEGIDOS)
    lista = f'<ul class="j1-list" role="list" data-j1-el="titulares">{filas}</ul>'
    cuerpo = (f'<div class="j1-body"><div class="j1-main">{marcador}{boton}</div>'
              f'<div class="j1-side">{proximo}{lista}</div></div>')
    return (f'<section class="hm-blk hm-jr j1" data-module="M3 M5" aria-labelledby="j1-t">'
            f'<div class="container">{cabecera}{cuerpo}</div></section>')


def main_html():
    return ('<div class="hm j1-page">'
            '<div class="j1-paper j1-paper--top" aria-hidden="true"></div>'
            f'{seccion()}'
            '<div class="j1-paper j1-paper--end" aria-hidden="true"></div>'
            '</div>')


# ============================================================================ estilos propios (.j1-)
CSS = '''
/* Franjas de papel: dejan ver el canto irregular arriba y abajo (la barra flotante va encima de la primera) */
.j1-paper { background: var(--white); }
.j1-paper--top { height: 168px; }
.j1-paper--end { height: var(--space-10); }

/* Cabecera (N2): el título de la Home y un enlace de texto con flecha, en la misma línea base */
.j1-head { align-items: baseline; margin-bottom: var(--space-6); }
.j1-link { display: inline-flex; align-items: center; gap: var(--space-1); min-height: var(--touch-min); color: var(--white);
  font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.3; text-decoration: none; }
.j1-link .icon { width: 20px; height: 20px; transition: transform var(--dur-base) var(--ease-out); }
.j1-link:hover { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 5px; }
.j1-link:hover .icon { transform: translateX(3px); }

/* Cuerpo: una columna; desde 1024 el marcador a la izquierda (columnas 1 a 7) y lo secundario a la derecha (8 a 12) */
.j1-body { display: grid; gap: var(--space-6); }
.j1-main { display: grid; gap: var(--space-4); align-content: start; justify-items: start; min-width: 0; }

/* Marcador (N1): disco · 0 · guion · 1 · disco, con el nombre bajo cada escudo */
.j1-match { display: grid; gap: var(--space-2); justify-items: start; }
.j1-score { --crest: clamp(64px, 1rem + 6.4vw, 128px); display: flex; align-items: flex-start; gap: clamp(12px, .5rem + 1.2vw, 28px);
  font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; }
.j1-team { display: grid; justify-items: center; gap: var(--space-1); width: var(--crest); }
.j1-crest { display: grid; place-items: center; width: var(--crest); height: var(--crest); border-radius: var(--radius-round); background: var(--card-soft); }
.j1-crest__img { width: 62%; height: 62%; object-fit: contain; }
.j1-team__n { font-size: clamp(1.125rem, .9rem + .7vw, 1.5rem); line-height: 1; }
.j1-n { font-size: clamp(6rem, 2rem + 11vw, 13rem); line-height: .78; letter-spacing: -.03em; font-variant-numeric: tabular-nums; }
.j1-sep { align-self: center; flex: none; width: clamp(16px, .6rem + 1vw, 28px); height: clamp(6px, .25rem + .3vw, 10px);
  margin-top: calc(var(--crest) * -.25); background: var(--white); }
.j1-torneo { font-size: var(--fs-body); line-height: 1.4; text-wrap: balance; }
.j1-cta { width: 100%; }

/* Secundario (N3): filas con filete blanco de 1 px arriba; titular en Archivo y meta en Inter */
.j1-side { display: grid; align-content: start; min-width: 0; }
.j1-list { display: grid; }
.j1-row { position: relative; display: grid; gap: var(--space-1); justify-items: start; padding-block: var(--space-2) var(--space-3); }
.j1-row::before { content: ""; position: absolute; top: 0; right: 0; left: 0; height: 1px; background: var(--white); }
.j1-row__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.25rem, 1.1rem + .4vw, 1.5rem);
  line-height: 1.08; letter-spacing: -.01em; color: var(--white); text-decoration: none; text-wrap: pretty; }
.j1-stretch::after { content: ""; position: absolute; inset: 0; }
.j1-stretch:hover { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.j1-meta { display: flex; flex-wrap: wrap; align-items: center; column-gap: 6px; font-size: var(--fs-meta); line-height: 1.4; }
.j1-vid { display: inline-grid; place-items: center; width: 20px; height: 20px; margin-right: 2px; border-radius: var(--radius-round); background: var(--brand-900); }
.j1-vid .icon { width: 10px; height: 10px; }
.j1-next__a { margin-top: calc(var(--space-1) * -1); margin-bottom: calc(var(--space-2) * -1); }

@media (min-width: 768px) {
  .j1-cta { width: auto; }
  .j1-list { grid-template-columns: repeat(3, minmax(0, 1fr)); grid-template-rows: auto auto; column-gap: var(--grid-gap-lg); }
  .j1-list .j1-row { grid-row: span 2; grid-template-rows: subgrid; align-content: start; }
}
@media (min-width: 1024px) {
  .j1-body { grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .j1-main { grid-column: 1 / 8; }
  .j1-side { grid-column: 8 / 13; }
  .j1-list { grid-template-columns: minmax(0, 1fr); grid-template-rows: none; }
  .j1-list .j1-row { grid-row: auto; grid-template-rows: none; }
  .j1-row:last-child { padding-bottom: 0; }
}
@media (max-width: 767px) {
  .j1-paper--top { height: 120px; }
  .j1-paper--end { height: var(--space-8); }
  .j1-head { margin-bottom: var(--space-4); }
  .j1-body { gap: var(--space-5); }
  .j1-next .j1-dot { display: none; }
  .j1-next time { flex-basis: 100%; }
}
@media (prefers-reduced-motion: reduce) { .j1-link .icon { transition: none; } }
'''


# ============================================================================ comprobaciones estáticas
def fix_paths(s):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', s)


def rules(css):
    flat = re.sub(r"@media[^{]*\{", "", re.sub(r"/\*.*?\*/", "", css, flags=re.S))
    return re.findall(r"([^{}]+)\{([^{}]*)\}", flat)


class Texts(HTMLParser):
    """Textos visibles y atributos legibles (alt, aria-label, title), sin svg, script ni style."""
    SKIP = {"script", "style", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip, self.texts, self.attrs, self.imgs = 0, [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self.skip += 1
        for k in ("alt", "aria-label", "title"):
            if a.get(k):
                self.attrs.append(a[k])
        if tag == "img":
            self.imgs.append(a.get("src", ""))

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip -= 1

    def handle_data(self, d):
        if not self.skip and d.strip():
            self.texts.append(re.sub(r"\s+", " ", d).strip())


def check_static(page, main, css):
    errs = []
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    if re.search(r"[—–]", visible) or re.search(r"[—–]", css + main):
        errs.append("raya larga (— o –)")
    for bad in ("<b>", "<b ", "<strong", "<em", "<i>", "<i ", "<u>"):
        if bad in main:
            errs.append(f"etiqueta «{bad}»")
    # Textos: todo lo visible del bloque debe estar en la Home vigente
    h = Texts()
    h.feed(SRC)
    home_norm, home_attrs = " ".join(h.texts), set(h.attrs)
    t = Texts()
    t.feed(main)
    for s in t.texts:
        if re.fullmatch(r"[\d\s.:,;·×+%()º]*", s):
            continue
        if s not in home_norm:
            errs.append(f"texto que no está en la Home: «{s}»")
        for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{2,}\b", s):
            if w not in ("FC",):
                errs.append(f"mayúsculas sostenidas: «{w}» en «{s}»")
    for s in t.attrs:
        if s not in home_attrs and s not in home_norm:
            errs.append(f"atributo legible que no está en la Home: «{s}»")
    # Fotos: cada una una sola vez (escudos y logos aparte). El menú de la Home trae la misma foto en el megamenú y en
    # la hoja móvil (solo una se ve a la vez), así que se cuenta el contenido y se exige que no repita ninguna del menú.
    p = Texts()
    p.feed(main)
    menu = Texts()
    menu.feed(page[:page.index("<main")])
    seen = {}
    for src in p.imgs:
        if src in menu.imgs and not src.rsplit("/", 1)[-1].startswith("escudo-"):
            errs.append(f"la foto {src} ya sale en el menú")
        nm = src.rsplit("/", 1)[-1]
        if nm.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[nm] = seen.get(nm, 0) + 1
    errs += [f"la foto {nm} sale {c} veces" for nm, c in seen.items() if c > 1]
    # Enlaces: ni «#» ni rotos (archivo y ancla)
    for href in re.findall(r'href="([^"]*)"', page):
        if href in ("#", "") or href.startswith("javascript"):
            errs.append(f'enlace vacío href="{href}"')
            continue
        if href.startswith(("http", "mailto:", "tel:", "data:")):
            continue
        if href.startswith("#"):
            if not href.startswith("#i-") and f'id="{href[1:]}"' not in page:
                errs.append(f"ancla rota {href}")
            continue
        path, _, frag = href.partition("#")
        target = (OUT.parent / path.split("?")[0]).resolve()
        if not target.exists():
            errs.append(f"enlace roto {href}")
        elif frag and target.suffix == ".html" and f'id="{frag}"' not in target.read_text(encoding="utf-8"):
            errs.append(f"ancla rota {href}")
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        if f'id="i-{nm}"' not in page:
            errs.append(f"icono {nm} sin símbolo")
    # Elementos y botones del bloque
    els = re.findall(r'data-j1-el="([^"]+)"', main)
    if len(els) > MAX_ELEMENTOS:
        errs.append(f"{len(els)} elementos en el bloque (máximo {MAX_ELEMENTOS}): {els}")
    if len(re.findall(r'class="btn\b', main)) != 1:
        errs.append("el bloque debe tener un solo botón")
    if len(re.findall(r'<li class="j1-row"', main)) != 3:
        errs.append("deben ser tres titulares")
    for quitado in ("hm-band-jr", "hm-facts", "hm-sponsor", "hm-note", "hm-cromo", "hm-jr__photo", "datos.html#hoy", "hm-dots", "<img class=\"hm-"):
        if quitado in main:
            errs.append(f"sigue en el bloque algo que se quitó: {quitado}")
    # CSS propio
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "gradient(", "blur(", "backdrop-filter", "drop-shadow", "text-shadow", "box-shadow",
                "mix-blend", "opacity", "rgba(", "hsla(", "!important", "font-style", "filter:"):
        if bad in low:
            errs.append(f"«{bad}» en el CSS propio")
    if re.search(r"#[0-9A-Fa-f]{3,8}\b", css):
        errs.append("color literal en el CSS propio (solo tokens)")
    for sel, decl in rules(css):
        s = sel.strip()
        for part in s.split(","):
            if not part.strip().startswith(".j1-") and not part.strip().startswith(".j1 "):
                errs.append(f"selector sin prefijo .j1-: {part.strip()}")
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight" and v not in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"):
                errs.append(f"peso {v}: {s}")
            if prop == "font-family" and v not in ("var(--font-display)", "var(--font-text)"):
                errs.append(f"familia {v}: {s}")
            if prop == "font-size" and not ((v.startswith("var(--fs-") and v != "var(--fs-label)") or v.startswith("clamp(")):
                errs.append(f"tamaño de texto sin token: {s} {v}")
            if prop == "font-size" and v.startswith("clamp(") and float(re.match(r"clamp\(([\d.]+)rem", v).group(1)) < .875:
                errs.append(f"texto < 14 px: {s} {v}")
            if prop.startswith("border") and not prop.startswith("border-radius"):
                errs.append(f"borde: {s} {prop}: {v}")
            if prop == "border-radius" and not re.fullmatch(r"var\(--radius-[a-z]+\)", v):
                errs.append(f"radio sin token: {s} {v}")
            if "--junior-" in v:
                errs.append(f"rojo en el CSS propio (el rojo lo pone .hm-jr de la Home): {s}")
            if prop in ("color", "background") and not re.fullmatch(r"var\(--(white|card-soft|brand-900)\)", v):
                errs.append(f"color fuera de la paleta del bloque: {s} {prop}: {v}")
    return errs


# ============================================================================ verificación en Chrome sin ventana (CDP)
CHECK_JS = r'''
(async () => {
  await document.fonts.ready;
  const out = { w: innerWidth, errs: [] };
  const de = document.documentElement;
  if (de.scrollWidth > de.clientWidth + 0.5) out.errs.push(`desborde horizontal: ${de.scrollWidth} > ${de.clientWidth}`);
  const RED = ['rgb(200, 32, 47)', 'rgb(165, 25, 42)'];
  const main = document.querySelector('main');
  const hidden = el => { for (let e = el; e && e !== document.body; e = e.parentElement) { const c = getComputedStyle(e);
      if (c.display === 'none' || c.visibility === 'hidden' || e.hidden || c.clipPath === 'inset(50%)' || c.clip === 'rect(0px, 0px, 0px, 0px)') return true; }
    const r = el.getBoundingClientRect(); return r.width < 1 || r.height < 1; };
  const lum = rgb => { const m = rgb.match(/[\d.]+/g).map(Number); const f = c => { c /= 255; return c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; };
    return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); };
  const alpha = c => { const m = c.match(/[\d.]+/g); return m && m.length === 4 ? Number(m[3]) : 1; };
  const bgOf = el => { for (let e = el; e; e = e.parentElement) { const c = getComputedStyle(e);
      if (alpha(c.backgroundColor) > 0.5 && c.backgroundColor !== 'rgba(0, 0, 0, 0)') return c.backgroundColor; } return 'rgb(255, 255, 255)'; };
  const name = el => (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : el.tagName.toLowerCase());
  for (const el of main.querySelectorAll('*')) {
    if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
    if (hidden(el)) continue;
    const c = getComputedStyle(el);
    const inJr = !!el.closest('.j1');
    const direct = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (c.boxShadow !== 'none') out.errs.push(`sombra en ${name(el)}`);
    if (/gradient/.test(c.backgroundImage)) out.errs.push(`degradado en ${name(el)}`);
    if (c.filter !== 'none' || c.backdropFilter !== 'none') out.errs.push(`filtro en ${name(el)}`);
    for (const s of ['Top', 'Right', 'Bottom', 'Left']) if (parseFloat(c['border' + s + 'Width']) > 0) out.errs.push(`borde en ${name(el)}`);
    const paints = [c.backgroundColor];
    if (direct) paints.push(c.color);
    for (const ps of ['::before', '::after']) { const p = getComputedStyle(el, ps);
      if (p.content !== 'none') { paints.push(p.backgroundColor); if (p.boxShadow !== 'none' || /gradient/.test(p.backgroundImage)) out.errs.push(`sombra o degradado en ${name(el)}${ps}`); } }
    if (paints.some(p => RED.includes(p)) && !inJr) out.errs.push(`rojo de Junior fuera del bloque: ${name(el)}`);
    if (direct) {
      const fs = parseFloat(c.fontSize), fw = c.fontWeight;
      if (fs < 13.99) out.errs.push(`texto de ${fs}px en ${name(el)}`);
      if (!['400', '500'].includes(fw)) out.errs.push(`peso ${fw} en ${name(el)}`);
      if (c.fontStyle !== 'normal') out.errs.push(`cursiva en ${name(el)}`);
      if (c.textTransform !== 'none') out.errs.push(`text-transform en ${name(el)}`);
      if (inJr && !/Archivo|Inter/.test(c.fontFamily)) out.errs.push(`familia ${c.fontFamily} en ${name(el)}`);
      const bg = bgOf(el), L1 = lum(c.color), L2 = lum(bg), cr = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
      const need = fs >= 24 ? 3 : 4.5;
      if (cr < need) out.errs.push(`contraste ${cr.toFixed(2)} (< ${need}) en ${name(el)}`);
    }
  }
  // Objetivos táctiles ≥ 44 px (los enlaces estirados miden su fila)
  for (const el of main.querySelectorAll('a[href], button')) {
    if (hidden(el)) continue;
    let r = el.getBoundingClientRect();
    const a = getComputedStyle(el, '::after');
    if (a.content !== 'none' && a.position === 'absolute') { let p = el.parentElement; while (p && getComputedStyle(p).position === 'static') p = p.parentElement; if (p) r = p.getBoundingClientRect(); }
    if (r.width < 43.5 || r.height < 43.5) out.errs.push(`objetivo táctil ${Math.round(r.width)}×${Math.round(r.height)} en ${name(el)}`);
  }
  // Una sola alineación izquierda: título, escudo de Pasto, línea de torneo y botón arrancan en el canto del contenedor
  const sec = document.querySelector('.j1'), cont = sec.querySelector('.container'), cs = getComputedStyle(cont);
  const L = cont.getBoundingClientRect().left + parseFloat(cs.paddingLeft);
  for (const s of ['.hm-h2', '.j1-crest', '.j1-torneo', '.j1 .btn']) {
    const x = document.querySelector(s).getBoundingClientRect().left;
    if (Math.abs(x - L) > 1) out.errs.push(`${s} no arranca en el canto izquierdo (${x} vs ${L})`);
  }
  // Las filas secundarias comparten canto izquierdo entre sí
  const rows = [...document.querySelectorAll('.j1-row')].map(r => r.getBoundingClientRect());
  if (innerWidth >= 1024 && rows.some(r => Math.abs(r.left - rows[0].left) > 1)) out.errs.push('filas secundarias desalineadas');
  // Jerarquía: los goles son lo más grande del bloque
  const n = parseFloat(getComputedStyle(document.querySelector('.j1-n')).fontSize), h2 = parseFloat(getComputedStyle(document.querySelector('.j1 .hm-h2')).fontSize);
  if (n <= h2) out.errs.push(`los goles (${n}px) no superan al título (${h2}px)`);
  // Botón principal: uno solo, y a todo el ancho con texto en móvil
  const btns = sec.querySelectorAll('.btn'); if (btns.length !== 1) out.errs.push(`${btns.length} botones en el bloque`);
  const b = btns[0].getBoundingClientRect(), cw = cont.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
  if (innerWidth < 768 && Math.abs(b.width - cw) > 1) out.errs.push(`el botón no ocupa todo el ancho en móvil (${b.width} de ${cw})`);
  const t0 = btns[0].firstChild; const rg = document.createRange(); rg.selectNodeContents(t0); const tr = rg.getBoundingClientRect();
  if (t0.nodeType !== 3 || t0.textContent.trim() !== 'Ver la crónica' || tr.width < 40) out.errs.push('el botón no muestra su texto');
  // Canto irregular arriba y abajo
  for (const ps of ['::before', '::after']) if (!/polygon/.test(getComputedStyle(sec, ps).clipPath)) out.errs.push(`sin canto irregular en ${ps}`);
  out.h = Math.round(sec.getBoundingClientRect().height);
  return JSON.stringify(out);
})()
'''

RUNNER = r'''
const { spawn } = require('child_process');
const fs = require('fs');
const [,, chrome, url, widthsCsv, checkFile, shotsDir, profile] = process.argv;
const CHECK = fs.readFileSync(checkFile, 'utf8');
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', '--allow-file-access-from-files',
  '--remote-debugging-port=0', '--user-data-dir=' + profile, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
let buf = '';
const wsUrl = new Promise((res, rej) => { proc.stderr.on('data', d => { buf += d; const m = buf.match(/DevTools listening on (ws:\/\/\S+)/); if (m) res(m[1]); });
  setTimeout(() => rej(new Error('Chrome no abrió el puerto de depuración')), 20000); });
(async () => {
  const ws = new WebSocket(await wsUrl);
  await new Promise(r => ws.addEventListener('open', r, { once: true }));
  let id = 0; const pend = new Map(), waiters = [];
  ws.addEventListener('message', ev => { const m = JSON.parse(ev.data);
    if (m.id && pend.has(m.id)) { const p = pend.get(m.id); pend.delete(m.id); m.error ? p.rej(new Error(JSON.stringify(m.error))) : p.res(m.result); }
    else if (m.method) waiters.filter(w => w.method === m.method).forEach(w => { waiters.splice(waiters.indexOf(w), 1); w.res(m.params); }); });
  const send = (method, params = {}, sessionId) => new Promise((res, rej) => { const i = ++id; pend.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
  const once = method => new Promise(res => waiters.push({ method, res }));
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Page.enable', {}, sessionId); await send('Runtime.enable', {}, sessionId);
  const results = [];
  for (const w of widthsCsv.split(',').map(Number)) {
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: 900, deviceScaleFactor: 1, mobile: w < 768 }, sessionId);
    await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] }, sessionId);
    const loaded = once('Page.loadEventFired');
    await send('Page.navigate', { url }, sessionId); await loaded;
    await send('Runtime.evaluate', { expression: "Promise.all([...document.images].map(i => { i.loading = 'eager'; return i.decode().catch(() => 0); }))", awaitPromise: true }, sessionId);
    await new Promise(r => setTimeout(r, 500));
    if (shotsDir) {
      const m = await send('Page.getLayoutMetrics', {}, sessionId);
      const h = Math.ceil(m.cssContentSize.height);
      const s = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: h, scale: 1 } }, sessionId);
      fs.writeFileSync(`${shotsDir}/junior-1-${w}.png`, Buffer.from(s.data, 'base64'));
    }
    const r = await send('Runtime.evaluate', { expression: CHECK, awaitPromise: true, returnByValue: true }, sessionId);
    if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails));
    results.push(JSON.parse(r.result.value));
  }
  console.log(JSON.stringify(results));
  await send('Target.closeTarget', { targetId }); ws.close(); proc.kill();
})().catch(e => { console.error(String(e)); proc.kill(); process.exit(2); });
'''


def browser_check(page_path):
    if os.environ.get("SIN_NAVEGADOR") == "1":
        print("aviso: verificación en el navegador saltada (SIN_NAVEGADOR=1)")
        return None
    assert Path(CHROME).exists(), "no encuentro Chrome (o usa SIN_NAVEGADOR=1)"
    assert shutil.which("node"), "no encuentro node (o usa SIN_NAVEGADOR=1)"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "runner.js").write_text(RUNNER, encoding="utf-8")
        (tmp / "check.js").write_text(CHECK_JS, encoding="utf-8")
        shots = os.environ.get("CAPTURAS", "")
        if shots:
            Path(shots).mkdir(parents=True, exist_ok=True)
        url = page_path.resolve().as_uri() + "?envivo=no"
        p = subprocess.run(["node", str(tmp / "runner.js"), CHROME, url, ",".join(map(str, WIDTHS)), str(tmp / "check.js"), shots, str(tmp / "perfil")],
                           capture_output=True, text=True, timeout=300)
        assert p.returncode == 0, f"falló la verificación en Chrome: {p.stderr[-2000:]}"
        return json.loads(p.stdout.strip().splitlines()[-1])


# ============================================================================ salida
def build():
    main = main_html()
    i0 = SRC.index('<main id="contenido" class="site-main" tabindex="-1">')
    i0 = SRC.index(">", i0) + 1
    i1 = SRC.index("</main>")
    tail = SRC[i1:]
    tail = "</main>\n" + tail[tail.index("</footer>") + len("</footer>"):]   # sin pauta de cierre ni pie: solo la sección
    tail = re.sub(r'<script type="application/ld\+json">.*?</script>', "", tail, flags=re.S)
    page = SRC[:i0] + "\n<h1 class=\"visually-hidden\">Junior FC, variante 1: Marcador</h1>\n" + main + "\n" + tail
    page = re.sub(r'<script type="application/ld\+json">.*?</script>', "", page, flags=re.S)
    page = re.sub(r"<title>.*?</title>", "<title>Junior FC, variante 1: Marcador</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = page.replace('href="#pie-', 'href="index.html#pie-')   # el pie no está en esta página: los atajos del menú van al de la Home
    page = fix_paths(page)
    errs = check_static(page, main, CSS)
    if errs:
        print("\n".join("ERROR: " + x for x in errs))
        sys.exit(1)
    OUT.write_text(page, encoding="utf-8")
    print(f"ok {OUT.relative_to(NUEVA.parent.parent)} ({len(page) // 1024} KB), comprobaciones estáticas superadas · "
          f"{len(re.findall('data-j1-el', main))} elementos, 1 botón, 0 fotos")
    res = browser_check(OUT)
    if res is None:
        return
    bad = False
    for r in res:
        print(f"  {r['w']:>4} px: bloque de {r['h']} px de alto, {len(r['errs'])} errores")
        for x in r["errs"][:40]:
            print("     ERROR:", x)
        bad |= bool(r["errs"])
    if bad:
        OUT.unlink()
        print("la página no pasa la verificación en Chrome: se borra la salida")
        sys.exit(1)
    print("ok verificación en Chrome a " + ", ".join(map(str, WIDTHS)) + " px")


if __name__ == "__main__":
    build()
