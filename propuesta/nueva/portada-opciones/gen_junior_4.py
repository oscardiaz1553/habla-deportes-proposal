#!/usr/bin/env python3
"""Junior FC, variante 4 «Carril»: html/nueva/opciones/junior-4.html

Encargo: «la sección de Junior FC todavía la siento muy desordenada y con exceso de información». Hoy el bloque rojo
reúne cabecera con botón, rótulo, marcador, titular, línea de torneo, tres cifras, dos acciones, foto con escudos,
cromo de la crónica, lista de cuatro titulares, próximo partido con botón, patrocinio y nota de ejemplo.

Esta variante lo reduce a UN carril de cinco cromos iguales (misma plantilla, mismo tamaño, mismo peso), ordenados de
lo que pasó a lo que viene:
  1 Último partido (Pasto 0, Junior 1, escudos y marcador)   2 Crónica (foto junior-trofeo-bandera)
  3 Próximo partido (Junior vs. Millonarios, escudos)        4 y 5 los dos primeros JUNIOR_TITULARES (escudo de Junior)
Plantilla de cada cromo: ventana 4:3 arriba, categoría, titular, tiempo. Cabecera: «Junior FC» + un solo botón
(«Ir a Junior FC») y, desde 1024 px, las flechas del carril. Debajo, la barra de posición de main.js §6b.

Jerarquía de 3 niveles: 1 título del bloque (Archivo), 2 titulares de los cromos (Archivo), 3 categoría y tiempo (Inter 14).
Visibles en el bloque: título, flechas, botón, carril y barra (5; máximo 6).

Reutiliza la Home vigente (cabecera flotante, CSS compartido, sprite, main.js §6 y §6b sin modificarlos) y añade un
<style> propio con prefijo .j4-. No toca nueva-src, los CSS compartidos, main.js ni la Home. Falla ante cualquier regla
rota (check_static y la verificación en Chrome sin ventana a 1440, 1024, 768 y 375 px).
Uso: python3 propuesta/nueva/portada-opciones/gen_junior_4.py   (SIN_NAVEGADOR=1 salta Chrome; CAPTURAS=dir guarda PNG)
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
BASE = HERE.parent.parent                      # propuesta/
NUEVA = BASE / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")
OUT = NUEVA / "opciones" / "junior-4.html"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTHS = (1440, 1024, 768, 375)
sys.path.insert(0, str(BASE / "nueva-src"))

import nucleo  # noqa: E402

nucleo.P = nucleo.Pagina("junior-4", {})
import componentes  # noqa: E402,F401  (orden de importación de nueva-src: componentes antes que portada)
import portada  # noqa: E402

# Textos nuevos que el encargo pide y no están en la Home: el rótulo de la primera tarjeta y los nombres accesibles de
# las flechas (ocultos a la vista). Todo lo demás debe existir ya en la Home vigente.
NUEVOS = {"Último partido", "Tarjetas anteriores", "Tarjetas siguientes"}


def e(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def img_home(nombre, cls):
    """La etiqueta <img> tal como la publica la Home (src, alt, medidas y foco), con la clase de esta variante."""
    m = re.search(rf'<img class="[^"]*" (src="assets/img/{re.escape(nombre)}"[^>]*)>', SRC)
    assert m, f"la imagen {nombre} no está en la Home"
    attrs = re.sub(r'\s*loading="[^"]*"', "", m.group(1))
    return f'<img class="{cls}" {attrs} loading="lazy">'


def crest(clave):
    return img_home(f"escudo-{clave}.webp", "j4-crest")


def cromo(ventana, cat, titulo_html, href, cuando):
    return (f'<li class="hm-cromo j4-card">{ventana}<p class="hm-cromo__cat">{e(cat)}</p>'
            f'<h3 class="hm-cromo__t"><a class="hm-stretch" href="{href}">{titulo_html}</a></h3>'
            f'<p class="hm-cromo__meta">{cuando}</p></li>')


def tarjetas():
    p = portada._partido_junior()
    marcador = (f'<div class="hm-cromo__win j4-win" aria-hidden="true">{crest(p["loc"]["clave"])}'
                f'<span class="j4-n">{p["gl"]}</span><span class="j4-sep"></span><span class="j4-n">{p["gv"]}</span>{crest(p["vis"]["clave"])}</div>')
    previa = (f'<div class="hm-cromo__win j4-win" aria-hidden="true">{crest("junior")}'
              f'<span class="j4-vs">vs.</span>{crest("millonarios")}</div>')
    foto = f'<div class="hm-cromo__win">{img_home("junior-trofeo-bandera.webp", "hm-cromo__img")}</div>'
    solo = f'<div class="hm-cromo__win j4-win" aria-hidden="true">{crest("junior")}</div>'
    cuando = p["cuando"].replace("\xa0", " ")
    out = [
        cromo(marcador, "Último partido", f'<span class="visually-hidden">{e(p["lector"])}: </span>{e(p["titulo"])}', "partido.html",
              f'<time datetime="2026-11-12T20:00-05:00">{e(cuando)}</time>'),
        cromo(foto, "Crónica", "El día que Junior se coronó bicampeón: la noche en tres escenas", "articulo.html",
              '<time datetime="2026-11-05">5 nov 2026</time>'),
        cromo(previa, "Próximo partido", "Junior vs. Millonarios", "partido.html",
              '<time datetime="2026-11-22T18:10">Domingo 22 de noviembre, 6:10 p. m.</time>'),
    ]
    for tp, href, t, m, _vid in portada.JUNIOR_TITULARES[:2]:
        out.append(cromo(solo, tp, e(t), href, e(m)))
    return out


def seccion():
    flechas = (f'<div class="hm-arrows j4-arrows"><button class="icon-btn" type="button" data-rail-prev aria-controls="j4-track">{ico("caret-left")}'
               f'<span class="visually-hidden">Tarjetas anteriores</span></button>'
               f'<button class="icon-btn" type="button" data-rail-next aria-controls="j4-track">{ico("caret-right")}'
               f'<span class="visually-hidden">Tarjetas siguientes</span></button></div>')
    boton = f'<a class="btn btn--primary btn--on-dark btn--end" href="junior.html">Ir a Junior FC{ico("arrow-right")}</a>'
    contenido = (f'<div class="hm-head j4-head"><h2 class="hm-h2" id="m5">Junior FC</h2><div class="hm-tools">{flechas}{boton}</div></div>'
                 f'<div class="hm-shelf j4-shelf" id="j4-track" role="region" aria-label="Junior FC" tabindex="0" data-rail-track>'
                 f'<ol class="j4-lane" role="list">{"".join(tarjetas())}</ol></div>')
    # bloque_color de la Home (canto irregular arriba y abajo); data-rail para las flechas de main.js §6
    sec = portada.bloque_color("jr", contenido, "M3 M5", "m5")
    return sec.replace('<section class="hm-blk hm-jr"', '<section class="hm-blk hm-jr j4" data-rail', 1)


CSS = """
.j4-paper { height: 168px; }
.j4-paper--end { height: 120px; }
.j4 .j4-head { align-items: center; margin-bottom: var(--space-4); }
.j4-arrows { display: none; }
.j4 .icon-btn { background: var(--white); color: var(--junior-700); }
.j4 .icon-btn:disabled { background: var(--junior-600); color: var(--white); }
@media (hover: hover) and (pointer: fine) { .j4 .icon-btn:not(:disabled):hover { background: var(--brand-100); color: var(--junior-700); } }
.j4-lane { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(260px, 80%); gap: var(--space-2); }
.j4-lane > li { scroll-snap-align: start; }
.j4 .j4-card { gap: 12px; }
.j4 .hm-cromo__cat { margin-bottom: -4px; padding-inline: 8px; color: var(--junior-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.4; }
.j4 .hm-cromo:has(.hm-stretch:focus-visible) { outline-color: var(--white); }
.j4-win { display: flex; align-items: center; justify-content: center; gap: var(--space-2); padding-inline: var(--space-2); }
.j4-crest { width: 26%; height: 52%; object-fit: contain; }
.j4-n { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 3rem; line-height: 1; color: var(--gray-900); font-variant-numeric: tabular-nums; }
.j4-sep { width: 14px; height: 6px; background: var(--gray-900); }
.j4-vs { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; color: var(--gray-900); }
.j4 .rail-bar { margin-top: var(--space-3); background: var(--junior-600); }
.j4 .rail-bar__thumb { background: var(--white); }
@media (min-width: 600px) { .j4-lane { grid-auto-columns: 320px; gap: var(--space-3); } }
@media (min-width: 1024px) {
  .j4-arrows { display: flex; }
  .j4 .j4-shelf { margin-inline: 0; padding-inline: 0; scroll-padding-inline: 0; }
  .j4-lane { grid-auto-columns: calc((100% - 2 * var(--grid-gap-lg)) / 3); gap: var(--grid-gap-lg); }
}
@media (min-width: 1280px) { .j4-lane { grid-auto-columns: calc((100% - 3 * var(--grid-gap-lg)) / 4); } }
"""


def main_html():
    return ('<div class="hm"><div class="j4-paper" aria-hidden="true"></div>'
            f'{seccion()}<div class="j4-paper j4-paper--end" aria-hidden="true"></div></div>')


def fix_paths(s):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', s)


# ============================================================================ comprobaciones estáticas
class Texts(HTMLParser):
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


def norm(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " "))


def rules(css):
    flat = re.sub(r"@media[^{]*\{", "", css)
    return re.findall(r"([^{}]+)\{([^{}]*)\}", flat)


def check_static(page, main, css):
    errs = []
    if re.search(r"[—–]", re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)) or re.search(r"[—–]", css + main):
        errs.append("raya larga (— o –)")
    for bad in ("<b>", "<b ", "<strong", "<em", "<i>", "<i ", "<u>"):
        if bad in main:
            errs.append(f"etiqueta «{bad}»")
    # Textos: todo lo visible o legible debe estar en la Home vigente (salvo NUEVOS)
    h = Texts()
    h.feed(SRC)
    home_txt, home_attrs = norm(" ".join(h.texts)), set(map(norm, h.attrs))
    t = Texts()
    t.feed(main)
    for s in map(norm, t.texts):
        if re.fullmatch(r"[\d\s.:,;·]*", s) or s in NUEVOS:
            continue
        if s not in home_txt:
            errs.append(f"texto que no está en la Home: «{s}»")
        for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{2,}\b", s):
            if w not in {"FC"}:
                errs.append(f"mayúsculas sostenidas: «{w}»")
    for s in map(norm, t.attrs):
        if s not in home_attrs and s not in home_txt:
            errs.append(f"atributo legible que no está en la Home: «{s}»")
    # Fotos: una vez por página (cabecera incluida); escudos y logos aparte
    p = Texts()
    p.feed(page)
    seen = {}
    for src in p.imgs:
        nm = src.rsplit("/", 1)[-1]
        if not nm.startswith(("escudo-", "logo-")) and "/aliados/" not in src:
            seen[nm] = seen.get(nm, 0) + 1
    for nm in (n.rsplit("/", 1)[-1] for n in t.imgs):
        if seen.get(nm, 0) > 1:
            errs.append(f"la foto {nm} sale {seen[nm]} veces en la página")
    # Enlaces: ni «#» ni vacíos ni rotos
    for href in re.findall(r'href="([^"]*)"', page):
        if href in ("#", "") or href.startswith("javascript"):
            errs.append(f'enlace vacío href="{href}"')
            continue
        if href.startswith(("http", "mailto:", "tel:", "data:")):
            continue
        if href.startswith("#"):
            if not href.startswith("#i-") and f'id="{href[1:]}"' not in page:
                errs.append(f"ancla rota {href}")
            elif href.startswith("#i-") and f'id="{href[1:]}"' not in page:
                errs.append(f"icono {href} sin símbolo")
            continue
        path, _, frag = href.partition("#")
        target = (OUT.parent / path.split("?")[0]).resolve()
        if not target.exists():
            errs.append(f"enlace roto {href}")
        elif frag and target.suffix == ".html" and f'id="{frag}"' not in target.read_text(encoding="utf-8"):
            errs.append(f"ancla rota {href}")
    # Estructura: 5 cromos con la misma plantilla (ventana, categoría, titular, tiempo); 1 h2; 1 botón principal
    cards = re.findall(r'<li class="hm-cromo j4-card">(.*?)</li>', main, flags=re.S)
    if len(cards) != 5:
        errs.append(f"el carril tiene {len(cards)} tarjetas (deben ser 5)")
    for c in cards:
        partes = re.findall(r'class="(hm-cromo__win[^"]*|hm-cromo__cat|hm-cromo__t|hm-cromo__meta)"', c)
        if [x.split()[0] for x in partes] != ["hm-cromo__win", "hm-cromo__cat", "hm-cromo__t", "hm-cromo__meta"]:
            errs.append(f"tarjeta fuera de plantilla: {partes}")
    if main.count("<h2") != 1 or main.count('class="btn ') != 1:
        errs.append("debe haber un solo título y un solo botón")
    # CSS propio: prefijo, tipografía, color, radios, sin efectos
    for sel, decl in rules(css):
        for s in sel.split(","):
            if not s.strip().startswith(".j4"):
                errs.append(f"selector sin prefijo .j4-: {s.strip()}")
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight" and v not in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"):
                errs.append(f"peso {v}: {sel.strip()}")
            if prop == "font-family" and v not in ("var(--font-display)", "var(--font-text)"):
                errs.append(f"familia {v}")
            if prop == "font-size" and not (v in ("var(--fs-meta)", "var(--fs-body)") or (v.endswith("rem") and float(v[:-3]) >= .875)):
                errs.append(f"texto < 14 px o sin token: {sel.strip()} {v}")
            if prop.startswith("border") and prop != "border-radius":
                errs.append(f"borde: {sel.strip()}")
            if prop == "border-radius" and not re.fullmatch(r"var\(--radius-[a-z]+\)", v):
                errs.append(f"radio sin token: {v}")
            if prop in ("color", "background") and not re.fullmatch(r"var\(--[a-z0-9-]+\)", v):
                errs.append(f"color sin token: {sel.strip()} {prop}: {v}")
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "gradient", "blur", "shadow", "filter", "opacity", "rgba(", "hsla(", "#", "!important", "font-style", "--fw-semibold", "--fs-label"):
        if bad in low:
            errs.append(f"«{bad}» en el CSS propio")
    return errs


# ============================================================================ verificación en Chrome sin ventana (CDP)
CHECK_JS = r'''
(async () => {
  await document.fonts.ready;
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const out = { w: innerWidth, errs: [] };
  const de = document.documentElement;
  if (de.scrollWidth > de.clientWidth + 0.5) out.errs.push(`desborde horizontal: ${de.scrollWidth} > ${de.clientWidth}`);
  const RED = ['rgb(200, 32, 47)', 'rgb(165, 25, 42)'];
  const blk = document.querySelector('.j4');
  const hidden = el => { for (let e = el; e && e !== document.body; e = e.parentElement) { const c = getComputedStyle(e);
      if (c.display === 'none' || c.visibility === 'hidden' || e.hidden) return true; }
    const r = el.getBoundingClientRect(); return r.width < 1 || r.height < 1; };
  const srOnly = el => !!el.closest('.visually-hidden');
  const lum = rgb => { const m = rgb.match(/[\d.]+/g).map(Number); const f = c => { c /= 255; return c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; };
    return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); };
  const alpha = c => { const m = c.match(/[\d.]+/g); return m && m.length === 4 ? Number(m[3]) : 1; };
  const bgOf = el => { for (let e = el; e; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor; if (alpha(c) > 0.5) return c; } return 'rgb(255, 255, 255)'; };
  const name = el => (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : el.tagName.toLowerCase());
  for (const el of document.querySelectorAll('body *')) {
    if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
    if (hidden(el)) continue;
    const c = getComputedStyle(el), inJr = !!el.closest('.j4');
    const direct = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    const paints = [c.backgroundColor, c.outlineColor === c.color ? '' : '', ...(['Top', 'Right', 'Bottom', 'Left'].filter(s => parseFloat(c['border' + s + 'Width']) > 0).map(s => c['border' + s + 'Color']))];
    if (direct) paints.push(c.color);
    for (const ps of ['::before', '::after']) { const p = getComputedStyle(el, ps); if (p.content !== 'none') { paints.push(p.backgroundColor);
      if (p.boxShadow !== 'none' || /gradient/.test(p.backgroundImage)) out.errs.push(`sombra o degradado en ${name(el)}${ps}`); } }
    if (paints.some(p => RED.includes(p)) && !inJr) out.errs.push(`rojo de Junior fuera del bloque: ${name(el)}`);
    if (!inJr) continue;
    if (c.boxShadow !== 'none') out.errs.push(`sombra en ${name(el)}`);
    if (/gradient/.test(c.backgroundImage)) out.errs.push(`degradado en ${name(el)}`);
    if (c.filter !== 'none' || c.backdropFilter !== 'none') out.errs.push(`filtro en ${name(el)}`);
    if (['Top', 'Right', 'Bottom', 'Left'].some(s => parseFloat(c['border' + s + 'Width']) > 0)) out.errs.push(`borde en ${name(el)}`);
    if (direct && !srOnly(el)) {
      const fs = parseFloat(c.fontSize), fw = c.fontWeight;
      if (fs < 13.99) out.errs.push(`texto de ${fs}px en ${name(el)}`);
      if (!['400', '500'].includes(fw)) out.errs.push(`peso ${fw} en ${name(el)}`);
      if (c.fontStyle !== 'normal') out.errs.push(`cursiva en ${name(el)}`);
      if (c.textTransform !== 'none') out.errs.push(`text-transform en ${name(el)}`);
      const fam = c.fontFamily.split(',')[0].replace(/['"]/g, '').trim();
      if (!['Archivo', 'Inter'].includes(fam)) out.errs.push(`familia ${fam} en ${name(el)}`);
      const bg = bgOf(el), L1 = lum(c.color), L2 = lum(bg), cr = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
      const need = fs >= 24 ? 3 : 4.5;
      if (cr < need) out.errs.push(`contraste ${cr.toFixed(2)} (< ${need}) en ${name(el)}: ${c.color} sobre ${bg}`);
    }
  }
  // Objetivos táctiles ≥ 44 px (el enlace estirado mide su cromo)
  for (const el of blk.querySelectorAll('a[href], button, [tabindex="0"]')) {
    if (hidden(el)) continue;
    let r = el.getBoundingClientRect();
    if (el.classList.contains('hm-stretch')) r = el.closest('.hm-cromo').getBoundingClientRect();
    if (r.width < 43.5 || r.height < 43.5) out.errs.push(`objetivo táctil ${Math.round(r.width)}×${Math.round(r.height)} en ${name(el)}`);
  }
  // Fuentes cargadas
  for (const f of ['500 16px Archivo', '400 16px Inter', '500 16px Inter']) if (!document.fonts.check(f)) out.errs.push(`fuente sin cargar: ${f}`);
  // Elementos visibles del bloque: título, flechas, botón, carril, barra (≤ 6); nada más fuera de ellos
  const cont = blk.querySelector('.container');
  const units = [cont.querySelector('.hm-h2'), cont.querySelector('.j4-arrows'), cont.querySelector('.btn'), cont.querySelector('.j4-shelf'), cont.querySelector('.rail-bar')].filter(u => u && !hidden(u));
  if (units.length > 6) out.errs.push(`${units.length} elementos visibles (> 6)`);
  for (const el of cont.querySelectorAll('*')) {
    if (hidden(el) || srOnly(el) || el.closest('svg')) continue;
    if (!units.some(u => u === el || u.contains(el) || el.contains(u))) out.errs.push(`elemento visible fuera de la plantilla: ${name(el)}`);
  }
  out.units = units.map(name);
  // Tarjetas iguales y alineadas
  const cards = [...blk.querySelectorAll('.j4-card')].map(c => c.getBoundingClientRect());
  if (cards.length !== 5) out.errs.push(`${cards.length} tarjetas`);
  const w0 = cards[0].width, h0 = cards[0].height, t0 = cards[0].top;
  cards.forEach((r, i) => { if (Math.abs(r.width - w0) > 1 || Math.abs(r.height - h0) > 1 || Math.abs(r.top - t0) > 1) out.errs.push(`tarjeta ${i + 1} distinta: ${r.width}×${r.height}`); });
  const wins = [...blk.querySelectorAll('.j4-card .hm-cromo__win')].map(x => x.getBoundingClientRect().height);
  if (wins.some(h => Math.abs(h - wins[0]) > 1)) out.errs.push('ventanas de distinta altura');
  const tops = [...blk.querySelectorAll('.j4-card .hm-cromo__cat')].map(x => x.getBoundingClientRect().top);
  if (tops.some(t => Math.abs(t - tops[0]) > 1)) out.errs.push('categorías desalineadas');
  // Carril: desborda (barra visible), flechas solo en escritorio y alineadas con el contenido
  const track = blk.querySelector('.j4-shelf'), bar = blk.querySelector('.rail-bar');
  const overflow = track.scrollWidth - track.clientWidth;
  if (overflow <= 1) out.errs.push('el carril no se desplaza');
  if (!bar || bar.hidden) out.errs.push('sin barra de posición');
  const arrowsVis = !hidden(blk.querySelector('.j4-arrows'));
  if (arrowsVis !== (innerWidth >= 1024)) out.errs.push(`flechas ${arrowsVis ? 'visibles' : 'ocultas'} a ${innerWidth}`);
  if (arrowsVis) {
    const [prev, next] = blk.querySelectorAll('.j4-arrows button');
    if (!prev.disabled || next.disabled) out.errs.push('estado inicial de las flechas');
    next.click(); await new Promise(r => setTimeout(r, 400));
    if (track.scrollLeft < 1) out.errs.push('la flecha siguiente no mueve el carril');
    track.scrollLeft = 0; await new Promise(r => setTimeout(r, 100));
  }
  const cs = getComputedStyle(cont), cr = cont.getBoundingClientRect();
  const L = cr.left + parseFloat(cs.paddingLeft);
  const first = blk.querySelector('.j4-card').getBoundingClientRect();
  if (Math.abs(first.left - L) > 1) out.errs.push(`primera tarjeta desalineada: ${first.left} vs ${L}`);
  const h2 = blk.querySelector('.hm-h2').getBoundingClientRect();
  if (Math.abs(h2.left - L) > 6) out.errs.push(`título desalineado: ${h2.left} vs ${L}`);
  out.card = [Math.round(w0), Math.round(h0)];
  out.perView = +(track.clientWidth / w0).toFixed(2);
  out.h = de.scrollHeight;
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
    const r = await send('Runtime.evaluate', { expression: CHECK, awaitPromise: true, returnByValue: true }, sessionId);
    if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails));
    results.push(JSON.parse(r.result.value));
    if (shotsDir) {
      const m = await send('Page.getLayoutMetrics', {}, sessionId);
      const s = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: Math.ceil(m.cssContentSize.height), scale: 1 } }, sessionId);
      fs.writeFileSync(`${shotsDir}/junior-4-${w}.png`, Buffer.from(s.data, 'base64'));
    }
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
        url = page_path.resolve().as_uri()
        p = subprocess.run(["node", str(tmp / "runner.js"), CHROME, url, ",".join(map(str, WIDTHS)), str(tmp / "check.js"), shots, str(tmp / "perfil")],
                           capture_output=True, text=True, timeout=300)
        assert p.returncode == 0, f"falló la verificación en Chrome: {p.stderr[-2000:]}"
        return json.loads(p.stdout.strip().splitlines()[-1])


# ============================================================================ salida
def build():
    main = main_html()
    i0 = SRC.index(">", SRC.index('<main id="contenido" class="site-main" tabindex="-1">')) + 1
    i1 = SRC.index("</footer>") + len("</footer>")   # fuera: el resto de la portada, la pauta de cierre y el pie
    page = SRC[:i0] + "\n" + main + "\n</main>\n" + SRC[i1:]
    page = re.sub(r"<title>.*?</title>", "<title>Junior FC, opción 4: carril</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", page, flags=re.S)
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    # la cabecera apunta a anclas del pie, que esta página no lleva: van al pie de la Home
    page = re.sub(r'href="#(pie[^"]*)"', r'href="index.html#\1"', page)
    page = fix_paths(page)
    errs = check_static(page, main, CSS)
    if errs:
        print("\n".join("ERROR: " + x for x in errs))
        sys.exit(1)
    OUT.write_text(page, encoding="utf-8")
    print(f"ok {OUT.relative_to(BASE.parent)} ({len(page) // 1024} KB), comprobaciones estáticas superadas")
    res = browser_check(OUT)
    if res is None:
        return
    bad = False
    for r in res:
        print(f"  {r['w']:>4} px: tarjeta {r['card'][0]}×{r['card'][1]}, {r['perView']} por vista, visibles {r['units']}, {len(r['errs'])} errores")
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
