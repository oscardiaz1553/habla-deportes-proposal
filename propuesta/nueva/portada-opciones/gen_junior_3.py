#!/usr/bin/env python3
"""Variante 3 de la sección «Junior FC» de la Home: «Ayer y mañana» -> html/nueva/opciones/junior-3.html.

Problema (cliente): «la sección de Junior FC todavía la siento muy desordenada y con exceso de información».
Propuesta: dos mitades de igual peso con el mismo patrón (rótulo, escudos, línea principal, línea de dato, enlace
de texto con flecha): a la izquierda el último partido, a la derecha el próximo. Debajo, una sola fila de tres
titulares sin fotos, en columnas iguales separadas por filetes. Un único botón en el bloque (el de la cabecera).
Seis elementos: cabecera, último partido, próximo partido y tres titulares.

Jerarquía de tres niveles:
  1 · rótulo de sección «Junior FC» (Archivo 500 de la Home)
  2 · marcador, fecha del próximo partido y titulares (Archivo 500, un solo tamaño: --j3-l2)
  3 · rótulos de mitad, datos, categorías, tiempos y enlaces (Inter 500/400, 14 a 15 px)

Página de comparación: menú flotante de la Home, una franja de papel arriba y abajo para ver el canto irregular
del bloque rojo (.hm-blk .hm-jr de pages.css, el mismo de la Home), y solo esta sección. CSS propio con prefijo
.j3- en un <style>. No toca nueva-src, los CSS compartidos, main.js ni la Home.

Comprobaciones (el script falla si alguna no pasa y borra la salida):
  estáticas: negritas, cursivas, mayúsculas sostenidas, rayas largas, sombras, degradados, blur, bordes que no sean
  el filete blanco, rojo de Junior fuera del bloque, fotos repetidas, enlaces rotos o href="#", textos que no están
  en la Home vigente (salvo los dos que dicta el encargo), más de 6 elementos, un solo botón.
  en Chrome sin ventana (CDP) a 1440, 1024, 768 y 375: desborde horizontal, sombras, degradados, filtros, pesos,
  cursivas, mayúsculas, texto < 14 px, contraste AA, objetivos < 44 px, rojo fuera del bloque, alineación de la
  barra con el contenido, alineación de las dos mitades (misma altura de filas) y los titulares en columnas o lista.
Uso: python3 propuesta/nueva/portada-opciones/gen_junior_3.py   (CAPTURAS=dir guarda capturas; SIN_NAVEGADOR=1 salta Chrome)
"""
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
OUT = NUEVA / "opciones" / "junior-3.html"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTHS = (1440, 1024, 768, 375)

# Textos que no están literalmente en la Home y que dicta el encargo:
#  «Último partido»: rótulo de la mitad izquierda (par de «Próximo partido», que sí está).
#  «dom 22 nov, 6:10 p. m.»: la fecha del próximo partido de la Home («Domingo 22 de noviembre, 6:10 p. m.») en el
#  formato corto con que la Home escribe la del último («jue 12 nov, 8:00 p. m.»).
ENCARGO = {"Último partido", "dom 22 nov, 6:10 p. m."}


def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def escudo(team, w, h):
    return (f'<span class="hm-sticker j3-crest"><img class="hm-sticker__img" src="assets/img/escudo-{team}.webp" alt="" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async"></span>')


# Datos tal como salen en la Home vigente (portada.py: _partido_junior, próximo partido y JUNIOR_TITULARES)
ULTIMO = dict(loc=("pasto", 200, 200, "Pasto"), vis=("junior", 208, 237, "Junior"), gl=0, gv=1,
              lector="Pasto 0, Junior 1", torneo="Liga BetPlay · Fecha 19 · jue 12 nov, 8:00 p. m.")
PROXIMO = dict(loc=("junior", 208, 237), vis=("millonarios", 593, 600), lector="Junior contra Millonarios",
               dt="2026-11-22T18:10", cuando="dom 22 nov, 6:10 p. m.", rival="Junior vs. Millonarios", lugar="Estadio Metropolitano")
TITULARES = [("Hinchada", "articulo.html", "Barranquilla rojiblanca: el barrio que llega al estadio desde las 3:00 p. m.", "Hace 6 horas"),
             ("Plantel", "articulo.html", "Los once que más minutos suman en la Liga y por qué importa", "Hace 9 horas"),
             ("Tabla", "datos.html#posiciones", "Seis puntos del octavo: las cuentas de Junior para meterse entre los ocho", "Ayer")]


def mitad(hid, rotulo, crests, linea, dato, enlace, href, sr):
    return (f'<article class="j3-m" aria-labelledby="{hid}" data-j3-el>'
            f'<h3 class="j3-lab" id="{hid}">{rotulo}</h3>'
            f'<p class="j3-crests" aria-hidden="true">{crests}</p>'
            f'<p class="j3-line">{linea}</p>'
            f'<p class="j3-data">{dato}</p>'
            f'<a class="j3-link" href="{href}">{enlace}<span class="visually-hidden">: {sr}</span>{ico("arrow-right", "icon icon--sm")}</a>'
            '</article>')


def seccion():
    u, p = ULTIMO, PROXIMO
    izq = mitad(
        "j3-u", "Último partido", escudo(*u["loc"][:3]) + escudo(*u["vis"][:3]),
        f'<span class="visually-hidden">{u["lector"]}</span>'
        f'<span class="j3-score" aria-hidden="true"><span>{u["loc"][3]}</span><span class="j3-n">{u["gl"]}</span>'
        f'<span class="j3-sep"></span><span class="j3-n">{u["gv"]}</span><span>{u["vis"][3]}</span></span>',
        u["torneo"], "Ver la crónica", "partido.html", u["lector"])
    der = mitad(
        "j3-p", "Próximo partido", escudo(*p["loc"]) + escudo(*p["vis"]),
        f'<time datetime="{p["dt"]}">{p["cuando"]}</time>',
        f'<span>{p["rival"]}</span><span class="j3-dot" aria-hidden="true">·</span><span>{p["lugar"]}</span>',
        "Ver la previa", "partido.html", p["lector"])
    tits = "".join(
        f'<li class="j3-n-it" data-j3-el><p class="j3-cat">{cat}</p>'
        f'<h3 class="j3-t"><a class="j3-stretch" href="{href}">{t}</a></h3><p class="j3-time">{m}</p></li>'
        for cat, href, t, m in TITULARES)
    cab = ('<div class="hm-head j3-head" data-j3-el><h2 class="hm-h2" id="m5">Junior FC</h2>'
           f'<a class="btn btn--primary btn--on-dark btn--end" href="junior.html">Ir a Junior FC{ico("arrow-right")}</a></div>')
    return ('<section class="hm-blk hm-jr j3" data-module="M3 M5" aria-labelledby="m5"><div class="container">'
            f'{cab}<div class="j3-pair">{izq}{der}</div><ol class="j3-news" role="list">{tits}</ol>'
            '</div></section>')


CSS = '''
/* ---- Junior FC, variante 3 «Ayer y mañana» (prefijo .j3-) ---- */
.j3-paper { height: var(--space-8); background: var(--color-bg); }
.j3-paper:first-child { height: calc(var(--space-12) + var(--space-3)); }  /* la barra flotante tapa el arranque */
.j3 { --j3-l2: clamp(1.5rem, 1.15rem + 1.1vw, 2rem); --j3-rule: var(--white); --j3-crest: 64px; }
.j3 .hm-head { margin-bottom: var(--space-6); }
/* Las dos mitades: mismo patrón en cinco filas (rótulo, escudos, línea, dato, enlace) */
.j3-pair { display: grid; grid-template-columns: minmax(0, 1fr); }
.j3-m { display: grid; grid-template-rows: auto auto auto auto auto; align-content: start; justify-items: start; row-gap: var(--space-2); min-width: 0; }
.j3-m + .j3-m { margin-top: var(--space-4); padding-top: var(--space-4); border-top: 1px solid var(--j3-rule); }
.j3-lab { font-family: var(--font-text); font-weight: var(--fw-medium); font-size: var(--fs-ui); line-height: var(--lh-ui); }
.j3-crests { display: flex; gap: var(--space-1); }
.j3 .j3-crest { width: var(--j3-crest); height: var(--j3-crest); background: var(--white); }
.j3-line { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: var(--j3-l2); line-height: var(--lh-title);
  letter-spacing: var(--ls-title); font-variant-numeric: tabular-nums; }
.j3-score { display: inline-flex; flex-wrap: wrap; align-items: center; gap: 0 var(--space-1); }
.j3-sep { width: 14px; height: 4px; background: var(--white); }
.j3-data { font-size: var(--fs-meta); line-height: var(--lh-ui); font-variant-numeric: tabular-nums; }
.j3-dot { padding-inline: 6px; }
.j3 .j3-link { display: inline-flex; align-items: center; gap: 6px; min-height: var(--touch-min); font-size: var(--fs-ui); font-weight: var(--fw-medium);
  text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 5px; }
.j3 .j3-link .icon { transition: transform var(--dur-base) var(--ease-out); }
.j3 .j3-link:focus-visible { outline-color: var(--white); }
/* Titulares: lista con filete arriba de cada uno; en escritorio, tres columnas iguales con filetes verticales */
.j3-news { display: grid; grid-template-columns: minmax(0, 1fr); margin-top: var(--space-6); }
.j3-n-it { position: relative; display: grid; align-content: start; gap: var(--space-1); padding-block: var(--space-3); border-top: 1px solid var(--j3-rule); }
.j3-cat { display: inline-flex; align-items: center; gap: var(--space-1); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: var(--lh-ui); }
.j3-cat::before { content: ""; width: 8px; height: 8px; background: var(--white); }
.j3-t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: var(--j3-l2); line-height: var(--lh-title); letter-spacing: var(--ls-title); text-wrap: balance; }
.j3-time { font-size: var(--fs-meta); line-height: var(--lh-ui); }
.j3-stretch::after { content: ""; position: absolute; inset: 0; z-index: 1; }
.j3 .j3-stretch:focus-visible { outline: 0; }
.j3-n-it:has(.j3-stretch:focus-visible) { outline: var(--focus-width) solid var(--white); outline-offset: 3px; }
@media (hover: hover) and (pointer: fine) {
  .j3 .j3-link:hover .icon { transform: translateX(3px); }
  .j3-n-it:hover .j3-t { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; }
}
@media (min-width: 768px) {
  .j3 { --j3-crest: 72px; }
  .j3-pair { grid-template-columns: repeat(2, minmax(0, 1fr)); grid-template-rows: repeat(5, auto); row-gap: var(--space-2); }
  .j3-m { grid-row: span 5; grid-template-rows: subgrid; row-gap: var(--space-2); }
  .j3-m:first-child { padding-right: var(--space-4); }
  .j3-m + .j3-m { margin-top: 0; padding-top: 0; padding-left: var(--space-4); border-top: 0; border-left: 1px solid var(--j3-rule); }
  .j3-news { margin-top: var(--space-8); }
}
@media (min-width: 1024px) {
  .j3-m:first-child { padding-right: var(--space-6); }
  .j3-m + .j3-m { padding-left: var(--space-6); }
  /* Columnas de texto del mismo ancho: el hueco es fijo y el filete vertical va en su centro */
  .j3-news { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--space-8); border-top: 1px solid var(--j3-rule); }
  .j3-n-it { padding: var(--space-3) 0 var(--space-1); border-top: 0; }
  .j3-n-it + .j3-n-it::before { content: ""; position: absolute; top: 0; bottom: 0; left: calc(var(--space-4) * -1); width: 1px; background: var(--j3-rule); }
}
'''


# ============================================================================ comprobaciones estáticas
def fix_paths(s):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', s)


def rules(css):
    flat = re.sub(r"@media[^{]*\{", "", css)
    return re.findall(r"([^{}]+)\{([^{}]*)\}", flat)


class Texts(HTMLParser):
    SKIP = {"script", "style", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip, self.texts, self.attrs, self.imgs, self.tags = 0, [], [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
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


def parse(s):
    t = Texts()
    t.feed(s)
    return t


def check_static(page, main, css):
    errs = []
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    if re.search(r"[—–]", visible) or re.search(r"[—–]", css + main):
        errs.append("raya larga (— o –)")
    for bad in ("<b>", "<b ", "<strong", "<em", "<i>", "<i ", "<u>"):
        if bad in main:
            errs.append(f"etiqueta «{bad}»")
    home = parse(SRC)
    home_norm = " ".join(home.texts)
    t = parse(main)
    for s in t.texts:
        if re.fullmatch(r"[\d\s.:,;·×+%()º]*", s):
            continue
        if s not in home_norm and s not in ENCARGO:
            errs.append(f"texto que no está en la Home: «{s}»")
        for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{2,}\b", s):
            if w not in {"FC"}:
                errs.append(f"mayúsculas sostenidas: «{w}» en «{s}»")
    for s in t.attrs:
        if s not in set(home.attrs) and s not in home_norm:
            errs.append(f"atributo legible que no está en la Home: «{s}»")
    # Fotos: ninguna en esta variante; si aparece alguna, una sola vez (escudos aparte)
    seen = {}
    for src in t.imgs:
        nm = src.rsplit("/", 1)[-1]
        if not nm.startswith("escudo-"):
            seen[nm] = seen.get(nm, 0) + 1
    errs += [f"la foto {nm} sale {c} veces" for nm, c in seen.items() if c > 1]
    errs += [f"foto en la sección (la variante va sin fotos): {nm}" for nm in seen]
    # Elementos: máximo 6 (cabecera, dos mitades, titulares) y un solo botón
    n_el = main.count("data-j3-el")
    if n_el > 6:
        errs.append(f"{n_el} elementos (máximo 6)")
    if len(re.findall(r'class="btn[ "]', main)) != 1:
        errs.append("el bloque debe tener un único botón")
    if main.count("<h2") != 1:
        errs.append("la sección debe tener un solo h2")
    # Enlaces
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
    # CSS propio
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "gradient(", "blur(", "backdrop-filter", "drop-shadow", "text-shadow",
                "box-shadow", "mix-blend", "rgba(", "hsla(", "!important", "font-style", "filter:", "opacity"):
        if bad in low:
            errs.append(f"«{bad}» en el CSS propio")
    if re.findall(r"#[0-9A-Fa-f]{3,8}\b", css):
        errs.append("color literal en el CSS propio (solo tokens)")
    for sel, decl in rules(css):
        s = sel.strip()
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight" and v not in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"):
                errs.append(f"peso {v}: {s}")
            if prop == "font-size" and not ((v.startswith("var(--fs-") and v != "var(--fs-label)") or v in ("var(--j3-l2)",)):
                errs.append(f"tamaño de texto sin token o < 14 px: {s} {v}")
            if prop.startswith("border") and not prop.startswith("border-radius") and v not in ("0", "none", "1px solid var(--j3-rule)"):
                errs.append(f"borde que no es el filete: {s} {prop}: {v}")
            if prop == "border-radius" and not v.startswith("var(--radius-"):
                errs.append(f"radio sin token: {s} {v}")
            if "--junior-" in v and not all(re.match(r"\.j3(?:$|[\s.:\[-])", x.strip()) for x in s.split(",")):
                errs.append(f"rojo de Junior fuera del bloque: {s}")
    m = re.search(r"--j3-rule:\s*([^;]+);", css)
    if not m or m.group(1).strip() != "var(--white)":
        errs.append("el filete debe ser blanco (neutro), no de color")
    return errs


# ============================================================================ verificación en Chrome sin ventana (CDP)
CHECK_JS = r'''
(async () => {
  await document.fonts.ready;
  const out = { w: innerWidth, errs: [], info: {} };
  const de = document.documentElement;
  if (de.scrollWidth > de.clientWidth + 0.5) out.errs.push(`desborde horizontal: ${de.scrollWidth} > ${de.clientWidth}`);
  const RED = ['rgb(200, 32, 47)', 'rgb(165, 25, 42)'];
  const hidden = el => { for (let e = el; e && e !== document.body; e = e.parentElement) { const c = getComputedStyle(e);
      if (c.display === 'none' || c.visibility === 'hidden' || e.hidden || (c.clipPath === 'inset(50%)' && parseFloat(c.width) <= 1) || c.clip === 'rect(0px, 0px, 0px, 0px)') return true; }
    const r = el.getBoundingClientRect(); return r.width < 1 || r.height < 1; };
  const lum = rgb => { const m = rgb.match(/[\d.]+/g).map(Number); const f = c => { c /= 255; return c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; };
    return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); };
  const alpha = c => { const m = c.match(/[\d.]+/g); return m && m.length === 4 ? Number(m[3]) : 1; };
  const bgOf = el => { for (let e = el; e; e = e.parentElement) { const c = getComputedStyle(e);
      if (alpha(c.backgroundColor) > 0.5 && c.backgroundColor !== 'rgba(0, 0, 0, 0)') return c.backgroundColor; }
    return 'rgb(255, 255, 255)'; };
  const name = el => (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : el.tagName.toLowerCase());
  const main = document.querySelector('main');
  for (const el of document.body.querySelectorAll('*')) {
    if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
    if (hidden(el)) continue;
    const c = getComputedStyle(el), inJr = !!el.closest('.hm-jr'), inMain = main.contains(el);
    const direct = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    const paints = [c.backgroundColor, ...(['Top', 'Right', 'Bottom', 'Left'].filter(s => parseFloat(c['border' + s + 'Width']) > 0).map(s => c['border' + s + 'Color']))];
    if (direct) paints.push(c.color);
    for (const p of [getComputedStyle(el, '::before'), getComputedStyle(el, '::after')]) if (p.content !== 'none') paints.push(p.backgroundColor);
    if (paints.some(p => RED.includes(p)) && !inJr) out.errs.push(`rojo de Junior fuera del bloque: ${name(el)}`);
    if (!inMain) continue;
    if (c.boxShadow !== 'none') out.errs.push(`sombra en ${name(el)}`);
    if (/gradient/.test(c.backgroundImage)) out.errs.push(`degradado en ${name(el)}`);
    if (c.filter !== 'none' || c.backdropFilter !== 'none') out.errs.push(`filtro en ${name(el)}`);
    if (inJr) for (const s of ['Top', 'Right', 'Bottom', 'Left']) if (parseFloat(c['border' + s + 'Width']) > 0 && c['border' + s + 'Color'] !== 'rgb(255, 255, 255)')
      out.errs.push(`borde de color en ${name(el)}: ${c['border' + s + 'Color']}`);
    for (const ps of ['::before', '::after']) { const p = getComputedStyle(el, ps); if (p.content !== 'none' && (p.boxShadow !== 'none' || /gradient/.test(p.backgroundImage))) out.errs.push(`sombra o degradado en ${name(el)}${ps}`); }
    if (direct) {
      const fs = parseFloat(c.fontSize), fw = c.fontWeight;
      if (fs < 13.99) out.errs.push(`texto de ${fs}px en ${name(el)}: «${el.textContent.trim().slice(0, 30)}»`);
      if (!['400', '500'].includes(fw)) out.errs.push(`peso ${fw} en ${name(el)}`);
      if (c.fontStyle !== 'normal') out.errs.push(`cursiva en ${name(el)}`);
      if (c.textTransform !== 'none') out.errs.push(`text-transform ${c.textTransform} en ${name(el)}`);
      if (c.textShadow !== 'none') out.errs.push(`sombra de texto en ${name(el)}`);
      const fam = c.fontFamily.split(',')[0].replace(/["']/g, '').trim();
      if (!['Archivo', 'Inter'].includes(fam)) out.errs.push(`fuente ${fam} en ${name(el)}`);
      const bg = bgOf(el), L1 = lum(c.color), L2 = lum(bg), cr = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
      const need = fs >= 24 ? 3 : 4.5;
      if (cr < need) out.errs.push(`contraste ${cr.toFixed(2)} (< ${need}) en ${name(el)}: ${c.color} sobre ${bg}`);
    }
  }
  for (const el of main.querySelectorAll('a[href], button')) {
    if (hidden(el)) continue;
    let r = el.getBoundingClientRect();
    const a = getComputedStyle(el, '::after');
    if (a.content !== 'none' && a.position === 'absolute') { let p = el.parentElement; while (p && getComputedStyle(p).position === 'static') p = p.parentElement; if (p) r = p.getBoundingClientRect(); }
    if (r.width < 43.5 || r.height < 43.5) out.errs.push(`objetivo táctil ${Math.round(r.width)}×${Math.round(r.height)} en ${name(el)} «${el.textContent.trim().slice(0, 30)}»`);
  }
  // Fuentes cargadas
  for (const f of ['500 16px Archivo', '400 16px Inter', '500 16px Inter']) if (!document.fonts.check(f)) out.errs.push(`fuente sin cargar: ${f}`);
  // Elementos visibles del bloque
  const els = [...document.querySelectorAll('.j3 [data-j3-el]')].filter(e => !hidden(e));
  if (els.length > 6) out.errs.push(`${els.length} elementos visibles (máx. 6)`);
  // Dos mitades: mismo patrón y filas alineadas cuando van lado a lado
  const halves = [...document.querySelectorAll('.j3-m')];
  const rows = h => [...h.children].filter(c => !hidden(c)).map(c => c.getBoundingClientRect());
  const [A, B] = halves.map(rows);
  if (A.length !== 5 || B.length !== 5) out.errs.push(`las mitades no tienen 5 piezas: ${A.length} y ${B.length}`);
  const side = Math.abs(halves[0].getBoundingClientRect().top - halves[1].getBoundingClientRect().top) < 1;
  out.info.mitades = side ? 'lado a lado' : 'apiladas';
  if (innerWidth >= 768 && !side) out.errs.push('las mitades deberían ir lado a lado');
  if (innerWidth < 768 && side) out.errs.push('las mitades deberían apilarse');
  if (side) A.forEach((r, i) => { if (Math.abs(r.top - B[i].top) > 1) out.errs.push(`fila ${i + 1} de las mitades desalineada: ${r.top} vs ${B[i].top}`); });
  const hw = halves.map(h => h.getBoundingClientRect().width);
  if (side && Math.abs((hw[0] - parseFloat(getComputedStyle(halves[0]).paddingRight)) - (hw[1] - parseFloat(getComputedStyle(halves[1]).paddingLeft) - 1)) > 1.5)
    out.errs.push(`mitades de distinto ancho útil: ${hw.join(' / ')}`);
  // Titulares: tres columnas iguales en escritorio, lista debajo
  const its = [...document.querySelectorAll('.j3-n-it')].map(e => e.getBoundingClientRect());
  const cols = new Set(its.map(r => Math.round(r.top))).size === 1;
  out.info.titulares = cols ? 'fila de 3' : 'lista';
  if (innerWidth >= 1024 && !cols) out.errs.push('los titulares deberían ir en una fila');
  if (innerWidth < 1024 && cols) out.errs.push('los titulares deberían ir en lista');
  // Alineación: cabecera, mitades y titulares sobre los mismos bordes del contenedor; barra flotante alineada
  const cont = document.querySelector('.j3 .container'), cs = getComputedStyle(cont), cr = cont.getBoundingClientRect();
  const L = cr.left + parseFloat(cs.paddingLeft), R = cr.right - parseFloat(cs.paddingRight);
  for (const sel of ['.j3 .hm-head', '.j3-pair', '.j3-news']) { const r = document.querySelector(sel).getBoundingClientRect();
    if (Math.abs(r.left - L) > 1 || Math.abs(r.right - R) > 1) out.errs.push(`${sel} fuera de la retícula`); }
  if (Math.abs(halves[0].getBoundingClientRect().left - L) > 1) out.errs.push('la mitad izquierda no arranca en el borde');
  const bar = document.querySelector('.site-header .masthead__inner');
  if (bar) { const b = bar.getBoundingClientRect(); if (Math.abs(b.left - L) > 1 || Math.abs(b.right - R) > 1) out.errs.push(`barra desalineada: ${b.left}-${b.right} vs ${L}-${R}`); }
  // Canto irregular arriba y abajo
  const sec = document.querySelector('.j3');
  for (const ps of ['::before', '::after']) { const p = getComputedStyle(sec, ps); if (p.content === 'none' || !/polygon/.test(p.clipPath)) out.errs.push(`falta el canto irregular ${ps}`); }
  out.info.alto = Math.round(sec.getBoundingClientRect().height);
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
    await new Promise(r => setTimeout(r, 700));
    await send('Runtime.evaluate', { expression: "Promise.all([...document.images].map(i => { i.loading = 'eager'; return i.decode().catch(() => 0); }))", awaitPromise: true }, sessionId);
    if (shotsDir) {
      const m = await send('Page.getLayoutMetrics', {}, sessionId);
      const h = Math.ceil(m.cssContentSize.height);
      const s = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: h, scale: 1 } }, sessionId);
      fs.writeFileSync(`${shotsDir}/junior-3-${w}.png`, Buffer.from(s.data, 'base64'));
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
        p = subprocess.run(["node", str(tmp / "runner.js"), CHROME, page_path.resolve().as_uri(), ",".join(map(str, WIDTHS)),
                            str(tmp / "check.js"), shots, str(tmp / "perfil")], capture_output=True, text=True, timeout=300)
        assert p.returncode == 0, f"falló la verificación en Chrome: {p.stderr[-2000:]}"
        return json.loads(p.stdout.strip().splitlines()[-1])


# ============================================================================ salida
def build():
    sec = seccion()
    main = ('<h1 class="visually-hidden">Portada de Habla Deportes</h1><div class="hm">'
            '<div class="j3-paper" aria-hidden="true"></div>\n' + sec + '\n<div class="j3-paper" aria-hidden="true"></div></div>\n')
    i0 = SRC.index('<main id="contenido" class="site-main" tabindex="-1">')
    i0 = SRC.index(">", i0) + 1
    i1 = SRC.index("</main>")
    sprite = SRC.rfind("<svg", 0, SRC.index("<symbol"))
    page = SRC[:i0] + "\n" + main + "</main>\n" + SRC[sprite:]
    page = re.sub(r"<title>.*?</title>", "<title>Junior FC, variante 3: ayer y mañana</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = fix_paths(page)
    # El pie no está en esta página: los enlaces de la barra al pie llevan al pie de la Home
    page = re.sub(r'href="#(pie[a-z-]*)"', r'href="../index.html#\1"', page)
    errs = check_static(page, fix_paths(main), CSS)
    if errs:
        print("\n".join("ERROR: " + e for e in errs))
        sys.exit(1)
    OUT.write_text(page, encoding="utf-8")
    print(f"ok {OUT.relative_to(NUEVA.parent.parent)} ({len(page) // 1024} KB), comprobaciones estáticas superadas")
    res = browser_check(OUT)
    if res is None:
        return
    bad = False
    for r in res:
        print(f"  {r['w']:>4} px: {r['info']}, {len(r['errs'])} errores")
        for e in r["errs"][:40]:
            print("     ERROR:", e)
        bad |= bool(r["errs"])
    if bad:
        OUT.unlink()
        print("la página no pasa la verificación en Chrome: se borra la salida")
        sys.exit(1)
    print("ok verificación en Chrome a " + ", ".join(map(str, WIDTHS)) + " px")


if __name__ == "__main__":
    build()
