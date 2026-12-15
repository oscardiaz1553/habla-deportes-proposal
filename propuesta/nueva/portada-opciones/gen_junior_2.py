#!/usr/bin/env python3
"""Variante 2 del bloque rojo «Junior FC» de la Home: «Portada». Una foto y un titular mandan; el partido es una franja.

Problema (cliente): «la sección de Junior FC todavía la siento muy desordenada y con exceso de información».
La Home vigente (nueva-src/portada.py, portada_junior) junta 13 piezas que compiten: rótulo, marcador gigante,
titular del partido, línea de torneo, tres cifras, dos acciones, foto con escudos, cromo con extracto, cuatro
titulares, tarjeta del próximo partido, patrocinio y nota de ejemplo.

Variante 2, seis elementos y tres niveles:
  1 · Rótulo «Junior FC» (el mismo .hm-h2 de todos los bloques de la Home)
  2 · Foto de la crónica (junior-trofeo-bandera), la pieza más grande del bloque          nivel 1
  3 · Titular de la crónica en Archivo, con «Crónica · 7 min de lectura» encima           nivel 1
  4 · Tres titulares en filas con filetes, «categoría · tiempo» encima de cada uno       nivel 2
  5 · Franja del partido: «Pasto 0 1 Junior · Liga BetPlay · Fecha 19» y, en la segunda
      línea, «Junior vs. Millonarios · Domingo 22 de noviembre, 6:10 p. m.» con «Ver la previa»                                 nivel 3
  6 · Un solo botón principal: «Ir a Junior FC» (en móvil, al final y a todo el ancho)

Reutiliza los datos y piezas de nueva-src (bloque_color con su canto irregular, _partido_junior de Datafactory,
JUNIOR_TITULARES, foto, escudo, icono) sin modificarlos; toma la cabecera flotante y el sprite de la Home generada
(html/nueva/index.html) y añade un <style> propio con prefijo .j2-. Escribe html/nueva/opciones/junior-2.html.
Al final comprueba las reglas y falla (exit 1) ante cualquier violación.
Uso: python3 propuesta/nueva/portada-opciones/gen_junior_2.py
"""
import re
import sys
from html import unescape as html_unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parents[2]          # propuesta/
ROOT = BASE / "html" / "nueva"
OUT = ROOT / "opciones" / "junior-2.html"
sys.path.insert(0, str(BASE / "nueva-src"))

import nucleo  # noqa: E402
nucleo.P = nucleo.Pagina("junior-2", {})
import componentes as C  # noqa: E402,F401  (carga portada sin el ciclo de importación)
import portada as Pt  # noqa: E402
from nucleo import e, escudo, icono  # noqa: E402

HOME = (ROOT / "index.html").read_text(encoding="utf-8")


# ============================================================================ marcado
def ico(n, c="icon"):
    return icono(n, c)


def crest(clave):
    return f'<span class="j2-crest" aria-hidden="true">{escudo(clave, "j2-crest__img")}</span>'


def kicker(cat, cuando):
    return f'<p class="j2-k"><span class="j2-k__cat">{e(cat)}</span><span class="j2-k__dot" aria-hidden="true"> · </span><span>{cuando}</span></p>'


def seccion():
    p = Pt._partido_junior()
    # Tres titulares: el video (video-first), el plantel y la tabla (las «cifras» quitadas viven en esa nota).
    elegidos = [Pt.JUNIOR_TITULARES[i] for i in (2, 1, 3)]
    filas = "".join(
        f'<li class="j2-li">{kicker(tp, m)}<h4 class="j2-lt"><a class="j2-stretch" href="{href}">'
        + (f'<span class="j2-play">{ico("play-fill")}</span><span class="visually-hidden">Video: </span>' if vid else "")
        + f'{e(t)}</a></h4></li>' for tp, href, t, m, vid in elegidos)

    marcador = (f'<span class="visually-hidden">{e(p["lector"])}</span>'
                f'<span aria-hidden="true">{e(p["loc"]["corto"])}</span><span class="j2-n" aria-hidden="true">{p["gl"]}</span>'
                f'<span class="j2-bar" aria-hidden="true"></span><span class="j2-n" aria-hidden="true">{p["gv"]}</span>'
                f'<span aria-hidden="true">{e(p["vis"]["corto"])}</span>')
    franja = (
        '<ul class="j2-strip" role="list" data-j2-el="franja">'
        f'<li class="j2-row">{crest(p["loc"]["clave"])}{crest(p["vis"]["clave"])}'
        f'<p class="j2-row__txt"><span class="j2-row__m">{marcador}</span>'
        f'<span class="j2-row__d">{e(p["torneo"]["nombre"])} · Fecha {p["torneo"]["fecha"]}</span></p>'
        f'<a class="j2-go j2-stretch" href="partido.html">Ver la crónica<span class="visually-hidden">: {e(p["lector"])}</span>{ico("arrow-right", "icon icon--sm")}</a></li>'
        f'<li class="j2-row"><span class="j2-crest j2-crest--gap" aria-hidden="true"></span>{crest("millonarios")}'
        '<p class="j2-row__txt"><span class="j2-row__m">Junior vs. Millonarios</span>'
        '<span class="j2-row__d"><span class="visually-hidden">Próximo partido: </span><time datetime="2026-11-22T18:10">Domingo 22 de noviembre, 6:10&nbsp;p.&nbsp;m.</time></span></p>'
        f'<a class="j2-go j2-stretch" href="partido.html">Ver la previa<span class="visually-hidden">: Junior contra Millonarios</span>{ico("arrow-right", "icon icon--sm")}</a></li>'
        '</ul>')

    contenido = (
        '<div class="j2-grid">'
        '<h2 class="hm-h2 j2-h2" id="m5" data-j2-el="rotulo">Junior FC</h2>'
        f'<a class="j2-photo" href="articulo.html" tabindex="-1" aria-hidden="true" data-j2-el="foto">{Pt.foto("junior-trofeo-bandera", "j2-photo__img", alt="")}</a>'
        '<article class="j2-story" aria-labelledby="j2-t" data-j2-el="titular">'
        + kicker("Crónica", "7 min de lectura")
        + '<h3 class="j2-t" id="j2-t"><a href="articulo.html">El día que Junior se coronó bicampeón: la noche en tres escenas</a></h3></article>'
        f'<ul class="j2-list" role="list" data-j2-el="titulares">{filas}</ul>'
        + franja
        + f'<a class="btn btn--primary btn--on-dark btn--end btn--wide j2-btn" href="junior.html" data-j2-el="boton">Ir a Junior FC{ico("arrow-right")}</a>'
        '</div>')
    html = Pt.bloque_color("jr", contenido, "M3 M5", "m5")
    return html.replace('class="hm-blk hm-jr"', 'class="hm-blk hm-jr j2"', 1)


# ============================================================================ estilos (.j2-)
CSS = """
/* Variante 2 «Portada»: una foto y un titular mandan; el partido es una franja. Tres niveles:
   1 foto + titular (Archivo 75 %), 2 titulares en filas (Archivo 75 %, menor), 3 franja del partido (Inter 14-16 y Archivo 24). */
.j2-grid { display: grid; grid-template-columns: minmax(0, 1fr); row-gap: var(--space-4); }
.j2 .j2-h2 { margin: 0; }
.j2-photo { display: block; min-width: 0; border-radius: var(--radius-card); overflow: hidden; }
.j2-photo__img { display: block; width: 100%; aspect-ratio: 3 / 2; object-fit: cover; object-position: var(--focus, 50% 40%); }
.j2-story { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); min-width: 0; margin-top: calc(var(--space-1) - var(--space-4)); }
/* Línea «categoría · tiempo»: la misma en la crónica y en las filas */
.j2-k { display: flex; flex-wrap: wrap; align-items: baseline; color: var(--white); font-size: var(--fs-meta); line-height: var(--lh-ui); font-variant-numeric: var(--numeric); }
.j2-k__cat { font-weight: var(--fw-medium); }
.j2-k__dot { white-space: pre; }
.j2-t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.25rem, 1.35rem + 3.2vw, 4rem);
  line-height: .95; letter-spacing: -.02em; text-wrap: balance; max-width: 16ch; }
.j2-t a:hover, .j2-li:hover .j2-lt a { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px; }
/* Nivel 2: tres titulares en filas con filetes */
.j2-list { border-top: 1px solid var(--white); min-width: 0; }
.j2-li { position: relative; display: grid; gap: 6px; padding-block: var(--space-2); }
.j2-li + .j2-li { border-top: 1px solid var(--white); }
.j2-lt { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.375rem, 1.25rem + .45vw, 1.625rem);
  line-height: 1.05; letter-spacing: -.01em; text-wrap: balance; }
.j2-play { display: inline-grid; place-items: center; width: 28px; height: 28px; margin-right: 8px; border-radius: 50%; background: var(--brand-900); vertical-align: 2px; }
.j2-play .icon { width: 14px; height: 14px; }
.j2-stretch::after { content: ""; position: absolute; inset: 0; }
.j2-li:has(.j2-stretch:focus-visible), .j2-row:has(.j2-stretch:focus-visible) { outline: var(--focus-width) solid var(--white); outline-offset: 2px; }
.j2 .j2-stretch:focus-visible { outline: none; }
/* Nivel 3: la franja del partido, dos líneas con filetes */
.j2-strip { border-top: 1px solid var(--white); border-bottom: 1px solid var(--white); min-width: 0; }
.j2-row { position: relative; display: grid; grid-template-columns: 32px 32px minmax(0, 1fr); align-items: center; column-gap: var(--space-1); row-gap: 0;
  padding-block: 12px; }
.j2-row + .j2-row { border-top: 1px solid var(--white); }
.j2-crest { display: grid; place-items: center; width: 32px; height: 32px; border-radius: 50%; background: var(--card-soft); }
.j2-crest--gap { background: none; }
.j2-crest__img { width: 64%; height: 64%; object-fit: contain; }
.j2-row__txt { display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px var(--space-2); min-width: 0; padding-left: var(--space-1); }
.j2-row__m { display: inline-flex; align-items: baseline; gap: 8px; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%;
  font-size: var(--fs-score-md); line-height: 1.1; font-variant-numeric: tabular-nums; }
.j2-bar { align-self: center; width: 12px; height: 4px; background: var(--white); }
.j2-row__d { font-size: var(--fs-meta); line-height: var(--lh-ui); font-variant-numeric: var(--numeric); }
.j2 .j2-go { grid-column: 3; justify-self: start; display: inline-flex; align-items: center; gap: 6px; min-height: var(--touch-min);
  padding-left: var(--space-1); color: var(--white); font-size: var(--fs-ui); font-weight: var(--fw-medium); white-space: nowrap; }
.j2-row:hover .j2-go { text-decoration: underline; text-underline-offset: 4px; }
.j2-go .icon { transition: transform var(--dur-base) var(--ease-out); }
.j2-row:hover .j2-go .icon { transform: translateX(3px); }
.j2 .j2-btn { justify-self: stretch; }
@media (min-width: 600px) {
  .j2-row { grid-template-columns: 32px 32px minmax(0, 1fr) auto; }
  .j2 .j2-go { grid-column: 4; padding-left: 0; }
}
@media (min-width: 768px) {
  .j2 .j2-btn { justify-self: start; }
  .j2-li { grid-template-columns: 9.5rem minmax(0, 1fr); column-gap: var(--space-3); align-items: baseline; }
}
/* Desde 1024: retícula de 12. Foto 1-7 y crónica 8-12 arriba; debajo, la franja bajo la foto y los titulares bajo la crónica.
   El botón sube a la línea del rótulo. Bordes alineados: foto y crónica arriba, franja y lista abajo. */
@media (min-width: 1024px) {
  .j2-grid { grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); row-gap: var(--space-4);
    grid-template-rows: auto auto 1fr auto; }
  .j2-h2 { grid-column: 1 / 8; grid-row: 1; align-self: end; }
  .j2 .j2-btn { grid-column: 8 / 13; grid-row: 1; justify-self: end; align-self: end; }
  /* La foto llena el alto de la crónica y la lista hasta la franja: sin hueco entre foto y franja. Mínimo 3:2. */
  .j2-photo { position: relative; grid-column: 1 / 8; grid-row: 2 / 4; align-self: stretch; }
  .j2-photo::before { content: ""; display: block; padding-top: 66.667%; }
  .j2-photo__img { position: absolute; inset: 0; height: 100%; aspect-ratio: auto; }
  .j2-story { grid-column: 8 / 13; grid-row: 2; margin-top: 0; }
  .j2-list { grid-column: 8 / 13; grid-row: 3 / 5; align-self: end; }
  .j2-strip { grid-column: 1 / 8; grid-row: 4; align-self: end; }
  .j2-li { grid-template-columns: minmax(0, 1fr); }
}
@media (min-width: 1280px) { .j2-t { font-size: 4.5rem; } }
/* Papel arriba y abajo: solo para ver el canto irregular del bloque en esta página de comparación */
.j2-paper { height: var(--space-12); }
"""


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


def pagina():
    i_main = HOME.index('<main id="contenido"')
    i_sprite = HOME.index('<svg class="icon-sprite"')
    i_sprite_end = HOME.index("</svg>", HOME.index("</symbol>", i_sprite) + 1) + len("</svg>")
    head_body = HOME[:i_main]
    head_body = re.sub(r"<title>.*?</title>", "<title>Junior FC: variante 2, Portada</title>", head_body, count=1)
    head_body = head_body.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    head_body = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', "", head_body, flags=re.S)
    head_body = head_body.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    main = ('<main id="contenido" class="site-main" tabindex="-1">\n'
            '<h1 class="visually-hidden">Junior FC: variante 2, Portada</h1>\n<div class="hm">\n'
            '<div class="hm-paper j2-paper" aria-hidden="true"></div>\n'
            '<!-- Variante 2 «Portada»: generada por nueva/portada-opciones/gen_junior_2.py -->\n'
            f'{seccion()}\n'
            '<div class="hm-paper j2-paper" aria-hidden="true"></div>\n</div>\n</main>\n')
    page = head_body + main + HOME[i_sprite:i_sprite_end] + "\n</body>\n</html>\n"
    page = fix_paths(page)
    # El pie no se incluye: sus anclas apuntan al pie de la Home
    return re.sub(r'href="#(pie[^"]*)"', r'href="../index.html#\1"', page)


# ============================================================================ comprobaciones
class Arbol(HTMLParser):
    """Texto visible, enlaces, imágenes e ids; y los hijos directos de .j2-grid."""
    VOID = {"img", "br", "hr", "input", "meta", "link", "source", "use", "path", "circle", "line", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pila, self.textos, self.hrefs, self.srcs, self.ids, self.hijos = [], [], [], [], set(), []
        self.skip = 0
        self.grid_depth = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag in ("img", "script", "link") and (a.get("src") or a.get("href")):
            self.srcs.append(a.get("src") or a.get("href"))
        if self.grid_depth is not None and len(self.pila) == self.grid_depth + 1:
            self.hijos.append((tag, a))
        if "j2-grid" in (a.get("class") or "").split():
            self.grid_depth = len(self.pila)
        if tag in self.VOID:
            return
        oculto = tag in ("script", "style", "svg") or "visually-hidden" in (a.get("class") or "")
        self.pila.append((tag, oculto))
        if oculto:
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        while self.pila:
            t, oc = self.pila.pop()
            if oc:
                self.skip -= 1
            if self.grid_depth is not None and len(self.pila) == self.grid_depth:
                self.grid_depth = None
            if t == tag:
                break

    def handle_data(self, d):
        if not self.skip and d.strip():
            self.textos.append(d)


def norm(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()


def comprobar(page):
    fallos = []
    sec = re.search(r'<section class="hm-blk hm-jr j2".*?</section>', page, re.S).group(0)
    fuera = page.replace(sec, "")

    # 1. Elementos: 6 como máximo, y un solo botón principal
    a = Arbol(); a.feed(sec)
    if len(a.hijos) > 6:
        fallos.append(f"{len(a.hijos)} elementos en el bloque (máximo 6): {[h[1].get('data-j2-el') for h in a.hijos]}")
    if len(re.findall(r'class="btn btn--primary', sec)) != 1:
        fallos.append("debe haber exactamente un botón principal")

    # 2. Tipografía y estilo prohibidos (CSS propio y marcado del bloque)
    css_y_sec = CSS + sec
    for pat, msg in [(r"font-weight:\s*(?!\s)(?!var\(--fw-(regular|medium)\)|400|500)[^;]+", "peso distinto de 400/500"),
                     (r"text-transform:\s*uppercase|font-variant:\s*small-caps|font-variant-caps", "mayúsculas sostenidas"),
                     (r"font-style:\s*(italic|oblique)|<(i|em|cite)\b", "cursivas"),
                     (r"<(b|strong)\b", "negritas"),
                     (r"box-shadow|text-shadow|drop-shadow", "sombras"),
                     (r"gradient\(", "degradados"),
                     (r"blur\(|backdrop-filter|filter:", "blur o filtros"),
                     (r"opacity:\s*0?\.\d|rgba\(|color-mix\(", "transparencias (colores no planos)")]:
        if re.search(pat, css_y_sec, re.I):
            fallos.append(msg)
    for m in re.finditer(r"border(?:-(?:top|bottom|left|right|block|inline)(?:-(?:start|end))?)?:\s*([^;]+);", CSS):
        if "var(--white)" not in m.group(1) and "0" != m.group(1).strip() and "none" not in m.group(1):
            fallos.append(f"borde de color: {m.group(0)}")
    # Fuentes: solo Archivo (titulares) e Inter (texto)
    for m in re.finditer(r"font-family:\s*([^;]+);", CSS):
        if m.group(1).strip() not in ("var(--font-display)", "var(--font-text)"):
            fallos.append(f"fuente no permitida: {m.group(1)}")

    # 3. Mayúsculas sostenidas en el texto y rayas largas en todo lo visible
    a_pag = Arbol(); a_pag.feed(page)
    visible = " ".join(a_pag.textos)
    if re.search(r"[—–]", visible + CSS):
        fallos.append("raya larga (— o –) en la página")
    a_sec = a
    for t in a_sec.textos:
        if re.search(r"\b[A-ZÁÉÍÓÚÑ]{4,}\b", t):
            fallos.append(f"mayúsculas sostenidas en «{t}»")

    # 4. Rojo de Junior solo dentro del bloque
    for m in re.finditer(r"([^{}]+)\{[^}]*(junior-6|junior-7|#C8202F|#A5192A)", CSS, re.I):
        if not all(s.strip().startswith((".j2", ".hm-jr")) for s in m.group(1).split(",")):
            fallos.append(f"rojo de Junior fuera del bloque: {m.group(1).strip()}")
    if re.search(r"hm-jr|btn--jr|junior-[67]00", fuera):
        fallos.append("clase o color de Junior fuera del bloque rojo")

    # 5. Fotos: cada imagen del bloque una sola vez, y ninguna foto del bloque en el resto de la página
    #    (la cabecera es la de la Home tal cual: sus miniaturas del megamenú no se tocan)
    imgs = re.findall(r'<img[^>]+src="([^"]+)"', sec)
    rep = {s for s in imgs if imgs.count(s) > 1}
    if rep:
        fallos.append(f"imágenes repetidas en el bloque: {sorted(rep)}")
    for s in imgs:
        if "escudo-" not in s and s in fuera:
            fallos.append(f"la foto {s} también está fuera del bloque")

    # 6. Enlaces: nada de href="#" y todos los archivos y anclas existen
    base = OUT.parent
    for h in a_pag.hrefs + a_pag.srcs:
        if h == "#" or h == "":
            fallos.append('href="#" o vacío')
            continue
        u = urlsplit(h)
        if u.scheme in ("http", "https", "mailto", "tel", "data") or h.startswith("//"):
            continue
        if not u.path:
            if u.fragment and u.fragment not in a_pag.ids:
                fallos.append(f"ancla rota: {h}")
            continue
        f = (base / u.path).resolve()
        if not f.exists():
            fallos.append(f"enlace o recurso roto: {h}")
        elif u.fragment and f.suffix == ".html" and f'id="{u.fragment}"' not in f.read_text(encoding="utf-8"):
            fallos.append(f"ancla rota: {h}")
    for h in re.findall(r'<a\b[^>]*\shref="([^"]+)"', sec):
        if h.startswith("#"):
            fallos.append(f"enlace interno sospechoso en el bloque: {h}")

    # 7. Textos: todo lo que se lee en el bloque (visible y para lector de pantalla) está en la Home actual
    home = Arbol(); home.skip = 0
    texto_home = norm(" ".join(re.findall(r">([^<]+)<", HOME)))
    leidos = [html_unescape(t) for t in re.findall(r">([^<]+)<", sec)]
    for t in leidos:
        for parte in re.split(r"\s·\s|^:\s|^Video:\s", norm(t)):
            parte = parte.strip(" :·")
            if parte and parte not in texto_home:
                fallos.append(f"texto que no está en la Home: «{parte}»")
    for alt in re.findall(r'alt="([^"]+)"', sec):
        if alt not in HOME:
            fallos.append(f"alt que no está en la Home: «{alt}»")
    return fallos


def main():
    page = pagina()
    OUT.write_text(page, encoding="utf-8")
    fallos = comprobar(page)
    if fallos:
        print("FALLA junior-2.html:")
        for f in fallos:
            print("  -", f)
        sys.exit(1)
    print("ok", OUT.relative_to(BASE.parent))


if __name__ == "__main__":
    main()
