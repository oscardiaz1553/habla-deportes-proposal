#!/usr/bin/env python3
"""Opciones del módulo M5 «Junior FC»: html/nueva/opciones/junior-1..4.html.
Problema: el M5 actual (fondo gris, doble filete, una destacada y cuatro titulares) no dialoga con el resto
de la Home y es poco «Junior»: sin escudo, sin tabla, sin próximo partido. Cuatro conceptos distintos:
  1 · Cuaderno de Junior: destacada grande + ficha de datos (puesto, puntos, distancia al 8.º, forma) + lista numerada
  2 · Mosaico editorial: destacada grande, dos medianas (una de video) y titulares; escudo como pegatina
  3 · La semana de Junior: línea de tiempo (partido, rivales, hoy, próximo partido) con su noticia en cada punto
  4 · Bloque azul: destacada con tira que tapa una palabra, titulares en blanco y el próximo partido como remate
Toma la Home generada (html/nueva/index.html), sustituye solo la sección M5 y añade el CSS de la opción
en un <style> propio con prefijo .jfN-. No toca la Home, nueva-src ni los CSS compartidos.
Uso: python3 propuesta/nueva/portada-opciones/gen_junior_opciones.py"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"


def ico(name, cls="icon icon--sm"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def head(p):
    return (f'<div class="{p}-head"><h2 class="{p}-h2" id="m5">Junior FC</h2>'
            f'<a class="{p}-more" href="junior.html">Ir a Junior FC{ico("caret-right")}</a></div>')


def crest(p, team, w, h, cls=""):
    return (f'<span class="{p}-st {cls}" aria-hidden="true"><img class="{p}-st__img" src="assets/img/escudo-{team}.webp" '
            f'alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></span>')


# ---------------------------------------------------------------- contenido común
FEAT = {
    "topic": "Crónica",
    "title": "El día que Junior se coronó bicampeón: la noche en tres escenas",
    "dek": "El pitazo final, la vuelta olímpica y la madrugada en la calle 72: tres momentos para recordar la noche del título.",
    "img": ("junior-trofeo-bandera", 520, 358,
            "Jugadores de Junior alzan el trofeo y una bandera con un mensaje religioso entre serpentinas azules"),
    "date": ("2026-11-05", "5 nov 2026"), "read": "7 min de lectura",
}
# (tema, título, href, meta, es_video)
HEADS = [
    ("Hinchada", "Barranquilla rojiblanca: el barrio que llega al estadio desde las 3:00 p. m.", "articulo.html", "Hace 6 horas", False),
    ("Plantel", "Los once que más minutos suman en la Liga y por qué importa", "articulo.html", "Hace 9 horas", False),
    ("Hinchada", "El Metropolitano antes del clásico, en primera persona", "video.html", "15 min", True),
    ("Tabla", "Seis puntos del octavo: las cuentas de Junior para meterse entre los ocho", "datos.html#posiciones", "Ayer", False),
]
NEXT = {"rival": "Millonarios", "team": "millonarios", "w": 593, "h": 600, "dt": "2026-11-22T18:10",
        "when": "Domingo 22 de noviembre, 6:10 p. m.", "short": "Dom 22 nov · 6:10 p. m.", "where": "Estadio Metropolitano"}


def common_css(p):
    return f'''
/* ---- {p}: base del módulo (Inter 400/500, sin mayúsculas sostenidas ni cursivas) ---- */
.{p} {{ color: var(--gray-900); font-family: var(--font-text); }}
.{p} :where(h2, h3, h4, p, ol, ul, figure) {{ margin: 0; }}
.{p} :where(h2, h3, h4) {{ font-family: var(--font-text); font-weight: var(--fw-medium); font-style: normal; text-wrap: balance; }}
.{p} :where(ol, ul) {{ padding: 0; list-style: none; }}
.{p} a {{ color: inherit; text-decoration: none; }}
.{p} a:focus-visible {{ outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }}
.{p}-head {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 var(--space-2);
  margin-bottom: var(--space-3); padding-top: var(--space-2); border-top: var(--border-rule) solid var(--gray-900); }}
.{p}-h2 {{ font-size: clamp(1.5rem, 1.2rem + 1vw, 1.75rem); line-height: var(--lh-title); letter-spacing: var(--ls-display); }}
.{p} .{p}-more {{ display: inline-flex; align-items: center; gap: var(--space-half); min-height: var(--touch-min); color: var(--brand-600);
  font-size: var(--fs-ui); font-weight: var(--fw-medium); }}
.{p} .{p}-more:hover {{ text-decoration: underline; text-underline-offset: 3px; }}
/* Etiqueta tipo pegatina, inclinada */
.{p}-tag {{ display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; background: var(--brand-600); color: var(--white);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; font-variant-numeric: var(--numeric); }}
/* Tira que «tapa» una palabra */
.{p}-strip {{ display: inline-block; padding: .02em .16em .06em; margin-inline: -.04em; background: var(--brand-600); color: var(--white); rotate: -2deg;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }}
.{p}-strip--paper {{ background: var(--white); color: var(--brand-600); }}
/* Cinta kraft: material, nunca lleva texto */
.{p}-tape {{ position: absolute; z-index: 2; display: block; width: 88px; height: 24px; background: var(--cb-tape); pointer-events: none; }}
/* Pegatina circular con escudo real */
.{p}-st {{ --st: 88px; flex: none; display: grid; place-items: center; width: var(--st); height: var(--st); border-radius: 50%;
  background: var(--white); border: 1px solid var(--gray-200); }}
.{p}-st__img {{ width: 66%; height: 66%; object-fit: contain; }}
.{p}-photo {{ position: relative; background: var(--gray-100); }}
.{p}-photo > img {{ position: absolute; inset: 0; display: block; width: 100%; height: 100%; object-fit: cover; }}
.{p}-meta {{ font-size: var(--fs-meta); line-height: var(--lh-ui); color: var(--gray-600); font-variant-numeric: var(--numeric); }}
.{p}-note {{ margin-top: var(--space-3); font-size: var(--fs-label); line-height: 1.4; color: var(--gray-600); }}
.{p}-vid {{ display: inline-grid; place-items: center; width: 20px; height: 20px; margin-right: 6px; border-radius: 50%; background: var(--brand-600);
  color: var(--white); vertical-align: -3px; }}
.{p}-vid .icon {{ width: 10px; height: 10px; }}
/* Enlace que cubre la tarjeta */
.{p}-card-link::after {{ content: ""; position: absolute; inset: 0; z-index: 1; }}
'''


def feat_img(p, extra_style="", eager=False):
    f, w, h, alt = FEAT["img"]
    return (f'<img src="assets/img/{f}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"'
            f'{f" style={chr(34)}{extra_style}{chr(34)}" if extra_style else ""}>')


def head_title(p, t, vid):
    pre = f'<span class="{p}-vid">{ico("play-fill", "icon")}</span><span class="visually-hidden">Video: </span>' if vid else ""
    return pre + t


# ============================================================================ 1 · Cuaderno de Junior
FORMA = [("P", "perdió", False), ("E", "empató", False), ("G", "ganó", False), ("P", "perdió", False), ("G", "ganó en Pasto, 0 a 1", True)]


def opt1():
    p = "jf1"
    forma = "".join(
        f'<li class="{p}-f {p}-f--{l.lower()}{" is-real" if real else ""}"><abbr title="{t}">{l}</abbr></li>' for l, t, real in FORMA)
    items = "".join(
        f'''<li class="{p}-li"><span class="{p}-n" aria-hidden="true">{i}</span><span class="{p}-lb">
              <a class="{p}-lt" href="{href}">{head_title(p, t, vid)}</a>
              <span class="{p}-meta">{topic} · {meta}</span></span></li>'''
        for i, (topic, t, href, meta, vid) in enumerate(HEADS, 1))
    return f'''<section class="section {p}" aria-labelledby="m5" data-module="M5">
        {head(p)}
        <div class="{p}-grid">
          <article class="{p}-feat">
            <div class="{p}-photo">{feat_img(p)}<span class="{p}-tape {p}-tape--a" aria-hidden="true"></span></div>
            <p class="{p}-tag">{FEAT["topic"]}</p>
            <h3 class="{p}-ft"><a class="{p}-card-link" href="articulo.html">{FEAT["title"]}</a></h3>
            <p class="{p}-dek">{FEAT["dek"]}</p>
            <p class="{p}-meta"><time datetime="{FEAT["date"][0]}">{FEAT["date"][1]}</time> · {FEAT["read"]}</p>
          </article>
          <div class="{p}-data">
            <div class="{p}-dh">
              {crest(p, "junior", 208, 237)}
              <div><h3 class="{p}-dt">Junior en datos</h3><p class="{p}-meta">Liga BetPlay, tras la Fecha 19</p></div>
            </div>
            <dl class="{p}-kpis">
              <div class="{p}-kpi {p}-kpi--big"><dt>Puesto</dt><dd>14.º</dd></div>
              <div class="{p}-kpi"><dt>Puntos</dt><dd>22</dd></div>
              <div class="{p}-kpi"><dt>Diferencia de gol</dt><dd>−1</dd></div>
            </dl>
            <h4 class="{p}-sub">La pelea por los ocho</h4>
            <ol class="{p}-race" role="list">
              <li class="{p}-row"><span class="{p}-pos">8</span>{crest(p, "once-caldas", 200, 200, p + "-st--xs")}<span class="{p}-tn">Once Caldas</span><span class="{p}-pts">28</span></li>
              <li class="{p}-gap" aria-hidden="true"><span class="{p}-gapl">Cinco equipos en medio</span><span class="{p}-gapn">6 pts</span></li>
              <li class="{p}-row is-jr"><span class="{p}-pos">14</span>{crest(p, "junior", 208, 237, p + "-st--xs")}<span class="{p}-tn">Junior</span><span class="{p}-pts">22</span></li>
            </ol>
            <p class="visually-hidden">Junior está a 6 puntos del octavo puesto, que hoy ocupa Once Caldas con 28.</p>
            <h4 class="{p}-sub">Últimos cinco partidos</h4>
            <ol class="{p}-form" role="list" aria-label="Del más antiguo al más reciente">{forma}</ol>
            <a class="{p}-tab" href="datos.html#posiciones">Ver la tabla completa{ico("caret-right")}</a>
          </div>
        </div>
        <div class="{p}-more-news">
          <h3 class="{p}-sub {p}-sub--list">Más de Junior</h3>
          <ol class="{p}-list" role="list">{items}</ol>
        </div>
        <p class="{p}-note">Puesto, puntos, diferencia de gol y distancia al 8.º: Datafactory, 16 nov 2026. Forma reciente: solo el último partido (Pasto 0, Junior 1) es real; los cuatro anteriores son dato de ejemplo. Titulares y horas: dato de ejemplo.</p>
      </section>'''


CSS1 = common_css("jf1") + '''
/* ===== 1 · Cuaderno de Junior: la noticia y el estado del equipo, lado a lado ===== */
.jf1-grid { display: grid; gap: var(--space-4); }
.jf1-feat { position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); min-width: 0; }
.jf1-feat .jf1-photo { width: 100%; aspect-ratio: 3 / 2; }
.jf1-feat .jf1-photo img { object-position: 50% 40%; }
.jf1-tape--a { top: -10px; left: 24px; rotate: -6deg; }
.jf1-feat .jf1-tag { margin-top: calc(-1 * var(--space-4)); margin-left: var(--space-2); position: relative; z-index: 2; }
.jf1-ft { font-size: clamp(1.5rem, 1.2rem + 1.2vw, 2rem); line-height: var(--lh-title); letter-spacing: var(--ls-display); }
.jf1-feat:hover .jf1-ft { text-decoration: underline; text-underline-offset: 4px; text-decoration-thickness: 2px; text-decoration-color: var(--brand-300); }
.jf1-dek { font-size: var(--fs-body); line-height: 1.5; color: var(--gray-700); max-width: 46ch; }
/* Ficha de datos: papel con filete azul, como hoja de cuaderno */
.jf1-data { position: relative; display: flex; flex-direction: column; gap: var(--space-2); min-width: 0; padding: var(--space-3);
  background: var(--white); border: 1px solid var(--gray-200); border-top: var(--border-active) solid var(--brand-600); }
.jf1-dh { display: flex; align-items: center; gap: 12px; }
.jf1-dh .jf1-st { --st: 64px; rotate: -6deg; margin-top: calc(-1 * var(--space-5)); }
.jf1-dt { font-size: var(--fs-title-md); line-height: var(--lh-snug); }
.jf1-kpis { display: grid; grid-template-columns: 1.3fr 1fr 1fr; gap: var(--space-1); margin: 0; padding-block: var(--space-1) var(--space-2); border-bottom: 1px solid var(--gray-200); }
.jf1-kpi { display: flex; flex-direction: column-reverse; justify-content: flex-end; gap: 2px; min-width: 0; }
.jf1-kpi dt { font-size: var(--fs-label); line-height: 1.3; color: var(--gray-600); }
.jf1-kpi dd { margin: 0; font-size: 2rem; line-height: 1; letter-spacing: -.03em; color: var(--gray-900); font-variant-numeric: var(--numeric); }
.jf1-kpi--big dd { font-size: 3rem; color: var(--brand-600); }
.jf1-sub { font-size: var(--fs-meta); line-height: 1.3; color: var(--gray-700); font-weight: var(--fw-medium); }
.jf1-race { display: grid; }
.jf1-row { display: grid; grid-template-columns: 1.75rem 28px minmax(0, 1fr) auto; align-items: center; gap: 10px; min-height: 40px; font-size: var(--fs-body); font-variant-numeric: var(--numeric); }
.jf1-pos { color: var(--gray-600); font-size: var(--fs-meta); text-align: right; }
.jf1-st--xs { --st: 28px; }
.jf1-pts { font-size: var(--fs-title-md); }
.jf1-row.is-jr { margin-inline: calc(-1 * var(--space-1)); padding-inline: var(--space-1); background: var(--brand-600); color: var(--white); }
.jf1-row.is-jr .jf1-pos { color: rgba(255,255,255,.85); }
.jf1-row.is-jr .jf1-st { border-color: var(--white); }
.jf1-gap { display: flex; align-items: center; justify-content: space-between; gap: var(--space-1); margin-left: calc(1.75rem + 10px + 13px);
  padding: 6px 0 6px var(--space-2); border-left: 2px dashed var(--brand-300); font-size: var(--fs-label); color: var(--gray-600); }
.jf1-gapn { font-size: var(--fs-meta); font-weight: var(--fw-medium); color: var(--brand-600); font-variant-numeric: var(--numeric); }
.jf1-form { display: flex; gap: 6px; }
.jf1-f { display: grid; place-items: center; width: 32px; height: 32px; border-radius: 50%; font-size: var(--fs-meta); font-weight: var(--fw-medium);
  border: 1px dashed var(--gray-400); color: var(--gray-600); }
.jf1-f abbr { text-decoration: none; }
.jf1-f.is-real { border: 0; background: var(--brand-600); color: var(--white); }
.jf1-data .jf1-tab { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); margin-top: auto; color: var(--brand-600); font-size: var(--fs-ui); font-weight: var(--fw-medium); }
.jf1-data .jf1-tab:hover { text-decoration: underline; text-underline-offset: 3px; }
/* Lista numerada */
.jf1-more-news { margin-top: var(--space-4); }
.jf1-sub--list { margin-bottom: var(--space-1); }
.jf1-list { display: grid; border-top: 1px solid var(--gray-900); }
.jf1-li { position: relative; display: grid; grid-template-columns: 2.5rem minmax(0, 1fr); gap: var(--space-1); padding: 12px 0; border-bottom: 1px solid var(--gray-200); }
.jf1-n { font-size: 2rem; line-height: 1; letter-spacing: -.03em; color: var(--brand-600); font-variant-numeric: var(--numeric); }
.jf1-lb { display: grid; gap: 4px; min-width: 0; }
.jf1-lt { display: block; min-height: 24px; font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.jf1-lt::after { content: ""; position: absolute; inset: 0; }
.jf1-li:hover .jf1-lt { color: var(--brand-600); text-decoration: underline; text-underline-offset: 3px; }
.jf1-li:has(.jf1-lt:focus-visible) { outline: var(--focus-width) solid var(--color-focus); outline-offset: 2px; }
.jf1-li .jf1-lt:focus-visible { outline: none; }
@media (min-width: 700px) {
  .jf1-list { grid-template-columns: 1fr 1fr; column-gap: var(--space-4); }
}
@media (min-width: 900px) {
  .jf1-grid { grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: var(--space-4); align-items: start; }
  .jf1-data { margin-top: var(--space-3); }
}
'''


# ============================================================================ 2 · Mosaico editorial
def opt2():
    p = "jf2"
    _, t2, h2, m2, _ = HEADS[1]
    _, t3, h3, m3, _ = HEADS[2]
    rest = [HEADS[0], HEADS[3],
            ("Cantera", "Tres juveniles de Junior entrenan con el primer equipo esta semana", "articulo.html", "Hace 2 días", False)]
    txt = "".join(
        f'<li class="{p}-txt"><p class="{p}-topic">{topic}</p><a class="{p}-tt {p}-card-link" href="{href}">{t}</a><p class="{p}-meta">{meta}</p></li>'
        for topic, t, href, meta, _ in rest)
    return f'''<section class="section {p}" aria-labelledby="m5" data-module="M5">
        {head(p)}
        <div class="{p}-mosaic">
          <article class="{p}-a">
            <div class="{p}-photo">{feat_img(p)}{crest(p, "junior", 208, 237, p + "-st--a")}</div>
            <p class="{p}-tag">{FEAT["topic"]}</p>
            <h3 class="{p}-at"><a class="{p}-card-link" href="articulo.html">Junior <span class="{p}-strip">bicampeón</span>: la noche del título en tres escenas</a></h3>
            <p class="{p}-dek">{FEAT["dek"]}</p>
            <p class="{p}-meta"><time datetime="{FEAT["date"][0]}">{FEAT["date"][1]}</time> · {FEAT["read"]}</p>
          </article>
          <article class="{p}-b">
            <div class="{p}-photo"><img src="assets/img/junior-plantel-trofeo.webp" alt="" width="1200" height="740" loading="lazy" decoding="async" style="object-position: 50% 35%"><span class="{p}-tape {p}-tape--b" aria-hidden="true"></span></div>
            <p class="{p}-topic">Plantel</p>
            <h3 class="{p}-bt"><a class="{p}-card-link" href="{h2}">{t2}</a></h3>
            <p class="{p}-meta">{m2}</p>
          </article>
          <article class="{p}-b {p}-b--video">
            <div class="{p}-photo"><img src="assets/img/junior-bicampeon.webp" alt="" width="1080" height="1080" loading="lazy" decoding="async" style="object-position: 50% 35%"><span class="{p}-play" aria-hidden="true">{ico("play-fill", "icon")}</span><span class="{p}-dur" aria-hidden="true">15:04</span></div>
            <p class="{p}-topic">Video · Hinchada</p>
            <h3 class="{p}-bt"><a class="{p}-card-link" href="{h3}"><span class="visually-hidden">Video, 15 minutos: </span>{t3}</a></h3>
            <p class="{p}-meta">Hace 1 día</p>
          </article>
          <ul class="{p}-row" role="list">{txt}</ul>
        </div>
        <p class="{p}-note">Titulares, horas y duración del video: dato de ejemplo.</p>
      </section>'''


CSS2 = common_css("jf2") + '''
/* ===== 2 · Mosaico editorial asimétrico: una grande, dos medianas y una fila de texto ===== */
.jf2-mosaic { display: grid; gap: var(--space-4) var(--space-3); }
.jf2-a, .jf2-b, .jf2-txt { position: relative; min-width: 0; }
.jf2-a { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); }
.jf2-a .jf2-photo { width: 100%; aspect-ratio: 4 / 3; }
.jf2-a .jf2-photo img { object-position: 50% 40%; }
.jf2-st--a { --st: 92px; position: absolute; z-index: 2; right: -6px; top: -18px; rotate: 9deg; }
.jf2-a .jf2-tag { position: relative; z-index: 2; margin: calc(-1 * var(--space-4)) 0 0 var(--space-2); }
.jf2-at { font-size: clamp(1.625rem, 1.25rem + 1.5vw, 2.25rem); line-height: 1.08; letter-spacing: -.025em; max-width: 20ch; }
.jf2-a:hover .jf2-at a { text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 2px; text-decoration-color: var(--brand-300); }
.jf2-dek { font-size: var(--fs-body); line-height: 1.5; color: var(--gray-700); max-width: 48ch; }
.jf2-b { display: flex; flex-direction: column; gap: 6px; }
.jf2-b .jf2-photo { aspect-ratio: 16 / 9; margin-bottom: 6px; }
.jf2-tape--b { top: -10px; right: 18px; rotate: 7deg; width: 72px; }
.jf2-topic { font-size: var(--fs-meta); line-height: 1.3; color: var(--brand-600); font-weight: var(--fw-medium); }
.jf2-bt { font-size: var(--fs-title-md); line-height: var(--lh-snug); letter-spacing: var(--ls-title); }
.jf2-b:hover .jf2-bt a, .jf2-txt:hover .jf2-tt { text-decoration: underline; text-underline-offset: 3px; text-decoration-color: var(--brand-300); }
.jf2-play { position: absolute; left: 12px; bottom: 12px; display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; background: var(--brand-600); color: var(--white); }
.jf2-play .icon { width: 16px; height: 16px; }
.jf2-dur { position: absolute; right: 12px; bottom: 12px; padding: 4px 8px; background: var(--white); color: var(--gray-900); font-size: var(--fs-label); font-weight: var(--fw-medium); font-variant-numeric: var(--numeric); rotate: -3deg; }
.jf2-row { display: grid; border-top: 1px solid var(--gray-900); }
.jf2-txt { display: grid; gap: 4px; align-content: start; padding: 12px 0; border-bottom: 1px solid var(--gray-200); }
.jf2-tt { display: block; font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.jf2-txt:has(a:focus-visible) { outline: var(--focus-width) solid var(--color-focus); outline-offset: 2px; }
.jf2-txt a:focus-visible { outline: none; }
@media (min-width: 600px) {
  .jf2-mosaic { grid-template-columns: 1fr 1fr; }
  .jf2-a, .jf2-row { grid-column: 1 / -1; }
}
@media (min-width: 900px) {
  .jf2-mosaic { grid-template-columns: minmax(0, 1.65fr) minmax(0, 1fr); grid-template-areas: "a b" "a c" "d d"; gap: var(--space-4); }
  .jf2-a { grid-area: a; }
  .jf2-b { grid-area: b; }
  .jf2-b--video { grid-area: c; }
  .jf2-row { grid-area: d; grid-template-columns: repeat(3, minmax(0, 1fr)); border-top: 0; }
  .jf2-txt { padding: var(--space-2) var(--space-3) var(--space-1) 0; border-bottom: 0; border-top: 1px solid var(--gray-900); }
  .jf2-txt + .jf2-txt { padding-left: var(--space-3); border-left: 1px solid var(--gray-200); }
}
'''


# ============================================================================ 3 · La semana de Junior
def opt3():
    p = "jf3"
    _, tb, hb, mb, _ = HEADS[0]
    _, tv, hv, mv, _ = HEADS[2]
    return f'''<section class="section {p}" aria-labelledby="m5" data-module="M5">
        {head(p)}
        <p class="{p}-intro">La semana de Junior, <span class="{p}-strip">día por día</span>: lo que pasó, lo de hoy y lo que viene.</p>
        <ol class="{p}-line" role="list">
          <li class="{p}-stop">
            <p class="{p}-when"><time datetime="2026-11-12">Jueves 12 nov</time></p>
            <div class="{p}-card">
              <p class="{p}-score"><span class="visually-hidden">Pasto 0, Junior 1</span>{crest(p, "pasto", 200, 200, p + "-st--xs")}<span class="{p}-sn" aria-hidden="true">0</span><span class="{p}-sx" aria-hidden="true"></span><span class="{p}-sn is-win" aria-hidden="true">1</span>{crest(p, "junior", 208, 237, p + "-st--xs")}</p>
              <h3 class="{p}-t"><a class="{p}-card-link" href="partido.html">Ganó en Pasto: el gol y los cambios que sostuvieron el 0 a 1</a></h3>
              <p class="{p}-meta">Fecha 19 · Crónica del partido</p>
            </div>
          </li>
          <li class="{p}-stop">
            <p class="{p}-when"><time datetime="2026-11-14">Sábado 14 nov</time></p>
            <div class="{p}-card">
              <p class="{p}-score"><span class="visually-hidden">Nacional 1, Once Caldas 1</span>{crest(p, "nacional", 418, 600, p + "-st--xs")}<span class="{p}-sn" aria-hidden="true">1</span><span class="{p}-sx" aria-hidden="true"></span><span class="{p}-sn" aria-hidden="true">1</span>{crest(p, "once-caldas", 200, 200, p + "-st--xs")}</p>
              <h3 class="{p}-t"><a class="{p}-card-link" href="datos.html#posiciones">Once Caldas empató en Medellín y Junior sigue a seis puntos del octavo</a></h3>
              <p class="{p}-meta">Lo que pasó arriba · Tabla</p>
            </div>
          </li>
          <li class="{p}-stop is-today">
            <p class="{p}-when"><span class="{p}-today">Hoy</span><time datetime="2026-11-16">Lunes 16 nov</time></p>
            <div class="{p}-card {p}-card--today">
              <div class="{p}-photo">{feat_img(p)}<span class="{p}-tape {p}-tape--a" aria-hidden="true"></span></div>
              <p class="{p}-tag">{FEAT["topic"]}</p>
              <h3 class="{p}-t {p}-t--lg"><a class="{p}-card-link" href="articulo.html">{FEAT["title"]}</a></h3>
              <p class="{p}-meta">{FEAT["read"]}</p>
            </div>
            <ul class="{p}-also" role="list">
              <li><a href="{hb}"><span class="{p}-at">{tb}</span><span class="{p}-meta">{mb}</span></a></li>
              <li><a href="{hv}"><span class="{p}-at">{head_title(p, tv, True)}</span><span class="{p}-meta">Video · {mv}</span></a></li>
            </ul>
          </li>
          <li class="{p}-stop is-next">
            <p class="{p}-when"><span class="{p}-today {p}-today--next">Próximo partido</span><time datetime="{NEXT["dt"]}">{NEXT["short"]}</time></p>
            <div class="{p}-card {p}-card--next">
              <p class="{p}-vs"><span class="visually-hidden">Junior contra {NEXT["rival"]}</span>{crest(p, "junior", 208, 237, p + "-st--md")}<span class="{p}-vsx" aria-hidden="true">vs.</span>{crest(p, NEXT["team"], NEXT["w"], NEXT["h"], p + "-st--md " + p + "-st--tilt")}</p>
              <h3 class="{p}-t"><a class="{p}-card-link" href="partido.html">Junior recibe a {NEXT["rival"]}: lo que se sabe de la previa</a></h3>
              <p class="{p}-meta">{NEXT["where"]} · Dato de ejemplo</p>
            </div>
          </li>
        </ol>
        <p class="{p}-note">Resultados del 12 y del 14 de noviembre y distancia al 8.º: Datafactory. Rival, fecha y hora del próximo partido, titulares y horas: dato de ejemplo.</p>
      </section>'''


CSS3 = common_css("jf3") + '''
/* ===== 3 · La semana de Junior: línea de tiempo con una noticia en cada punto ===== */
.jf3-intro { margin: calc(-1 * var(--space-1)) 0 var(--space-4); font-size: var(--fs-title-md); line-height: 1.4; color: var(--gray-900); }
.jf3 .jf3-line { position: relative; display: grid; gap: var(--space-4); padding-left: 28px; }
.jf3-line::before { content: ""; position: absolute; left: 7px; top: 8px; bottom: 8px; width: 2px; background: var(--brand-600); }
.jf3-stop { position: relative; display: flex; flex-direction: column; gap: var(--space-1); min-width: 0; }
.jf3-stop::before { content: ""; position: absolute; left: -28px; top: 3px; width: 16px; height: 16px; border-radius: 50%; background: var(--white); border: 2px solid var(--brand-600); box-sizing: border-box; }
.jf3-stop.is-today::before { left: -32px; top: 0; width: 24px; height: 24px; background: var(--brand-600); border: 4px solid var(--white); outline: 2px solid var(--brand-600); }
.jf3-stop.is-next::before { background: var(--white); border-style: dashed; }
.jf3-when { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 8px; font-size: var(--fs-meta); line-height: 1.3; color: var(--gray-600); font-variant-numeric: var(--numeric); }
.jf3-today { display: inline-flex; padding: 4px 10px; background: var(--brand-600); color: var(--white); font-weight: var(--fw-medium); rotate: -3deg; }
.jf3-today--next { background: var(--white); color: var(--brand-600); border: 1px solid var(--brand-600); }
.jf3-card { position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-1); }
.jf3-t { font-size: var(--fs-title-sm); line-height: var(--lh-snug); letter-spacing: var(--ls-title); }
.jf3-t--lg { font-size: var(--fs-title-lg); line-height: var(--lh-title); }
.jf3-card:hover .jf3-t a { text-decoration: underline; text-underline-offset: 3px; text-decoration-color: var(--brand-300); }
.jf3-score, .jf3-vs { display: flex; align-items: center; gap: 8px; font-variant-numeric: var(--numeric); }
.jf3-st--xs { --st: 36px; }
.jf3-st--md { --st: 64px; }
.jf3-st--tilt { rotate: 8deg; margin-left: -6px; }
.jf3-vs .jf3-st:first-child { rotate: -6deg; }
.jf3-sn { font-size: 2rem; line-height: 1; letter-spacing: -.03em; color: var(--gray-600); }
.jf3-sn.is-win { color: var(--brand-600); }
.jf3-sx { width: 10px; height: 2px; background: var(--gray-400); }
.jf3-vsx { font-size: var(--fs-meta); color: var(--gray-600); }
.jf3-card--today .jf3-photo { width: 100%; aspect-ratio: 16 / 10; margin-bottom: var(--space-1); }
.jf3-card--today .jf3-photo img { object-position: 50% 40%; }
.jf3-tape--a { top: -10px; right: 20px; rotate: 6deg; }
.jf3-card--today .jf3-tag { position: relative; z-index: 2; margin: calc(-1 * var(--space-4)) 0 0 var(--space-2); }
.jf3-card--next { padding: var(--space-2); background: var(--brand-50); border: 1px dashed var(--brand-300); align-self: stretch; }
.jf3-also { display: grid; margin-top: var(--space-1); border-top: 1px solid var(--gray-200); }
.jf3-also li { border-bottom: 1px solid var(--gray-200); }
.jf3-also a { display: grid; gap: 2px; min-height: var(--touch-min); padding: 10px 0; }
.jf3-at { font-size: var(--fs-meta); line-height: 1.35; font-weight: var(--fw-medium); color: var(--gray-900); }
.jf3-also a:hover .jf3-at { color: var(--brand-600); text-decoration: underline; text-underline-offset: 3px; }
.jf3-vid { width: 18px; height: 18px; }
/* Escritorio: la línea se vuelve horizontal y «hoy» ocupa más ancho */
@media (min-width: 900px) {
  .jf3 .jf3-line { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1.55fr) minmax(0, 1fr); gap: var(--space-3); padding-left: 0; padding-top: 40px; }
  .jf3-line::before { left: 0; right: 0; top: 11px; bottom: auto; width: auto; height: 2px; }
  .jf3-stop::before { left: 0; top: -37px; }
  .jf3-stop.is-today::before { left: 0; top: -41px; }
  .jf3-stop.is-next::before { left: 0; }
  .jf3-stop + .jf3-stop { padding-left: var(--space-3); border-left: 1px solid var(--gray-200); margin-left: calc(-1 * var(--space-3) / 2); }
  .jf3-stop + .jf3-stop::before { left: var(--space-3); }
  .jf3-when { min-height: 32px; }
}
'''


# ============================================================================ 4 · Bloque azul
def opt4():
    p = "jf4"
    heads = [HEADS[0], HEADS[1], HEADS[2], HEADS[3]]
    li = "".join(
        f'<li class="{p}-li"><p class="{p}-topic">{topic}</p><a class="{p}-lt {p}-card-link" href="{href}">{head_title(p, t, vid)}</a><p class="{p}-lm">{meta}</p></li>'
        for topic, t, href, meta, vid in heads)
    return f'''<section class="section {p}" aria-labelledby="m5" data-module="M5">
        {head(p)}
        <div class="{p}-block">
          <span class="{p}-tape {p}-tape--a" aria-hidden="true"></span>
          <article class="{p}-feat">
            <div class="{p}-copy">
              <p class="{p}-tag">{FEAT["topic"]}</p>
              <h3 class="{p}-ft"><a class="{p}-card-link" href="articulo.html">El día que Junior se coronó <span class="{p}-strip {p}-strip--paper">bicampeón</span>: la noche en tres escenas</a></h3>
              <p class="{p}-dek">{FEAT["dek"]}</p>
              <p class="{p}-lm"><time datetime="{FEAT["date"][0]}">{FEAT["date"][1]}</time> · {FEAT["read"]}</p>
            </div>
            <div class="{p}-photo">{feat_img(p)}{crest(p, "junior", 208, 237, p + "-st--a")}</div>
          </article>
          <ul class="{p}-list" role="list">{li}</ul>
          <div class="{p}-next">
            <p class="{p}-nl">Próximo partido</p>
            <p class="{p}-vs"><span class="visually-hidden">Junior contra {NEXT["rival"]}</span>{crest(p, "junior", 208, 237, p + "-st--sm")}<span class="{p}-vsx" aria-hidden="true">vs.</span>{crest(p, NEXT["team"], NEXT["w"], NEXT["h"], p + "-st--sm " + p + "-st--tilt")}</p>
            <p class="{p}-nd"><span class="{p}-nt">Junior vs. {NEXT["rival"]}</span><span class="{p}-nm"><time datetime="{NEXT["dt"]}">{NEXT["when"]}</time> · {NEXT["where"]}</span></p>
            <a class="{p}-btn" href="partido.html">Ver la previa<span class="visually-hidden">: Junior contra {NEXT["rival"]}</span>{ico("caret-right")}</a>
          </div>
        </div>
        <p class="{p}-note">Rival, fecha y hora del próximo partido, titulares y horas: dato de ejemplo.</p>
      </section>'''


CSS4 = common_css("jf4") + '''
/* ===== 4 · Bloque azul liso: la sección como un cartel del club ===== */
.jf4-block { position: relative; display: grid; gap: var(--space-4); padding: var(--space-4) var(--space-3) var(--space-3); background: var(--brand-600); color: var(--white); }
.jf4 .jf4-block a:focus-visible, .jf4-block :has(> a:focus-visible) { outline-color: var(--white); }
.jf4-tape--a { top: -11px; left: 32px; rotate: -5deg; }
.jf4-feat { position: relative; display: grid; gap: var(--space-3); }
.jf4-copy { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); min-width: 0; }
.jf4-tag { background: var(--white); color: var(--brand-600); }
.jf4-ft { font-size: clamp(1.75rem, 1.3rem + 1.8vw, 2.5rem); line-height: 1.08; letter-spacing: -.03em; max-width: 18ch; }
.jf4-feat:hover .jf4-ft a { text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 2px; text-decoration-color: rgba(255,255,255,.6); }
.jf4-dek { font-size: var(--fs-body); line-height: 1.5; color: rgba(255,255,255,.9); max-width: 42ch; }
.jf4-lm { font-size: var(--fs-meta); line-height: var(--lh-ui); color: rgba(255,255,255,.85); font-variant-numeric: var(--numeric); }
.jf4-photo { aspect-ratio: 4 / 3; rotate: 1.5deg; border: 6px solid var(--white); min-width: 0; }
.jf4-photo img { object-position: 50% 40%; }
.jf4-st--a { --st: 84px; position: absolute; z-index: 2; left: -18px; bottom: -22px; rotate: -8deg; }
.jf4-list { display: grid; border-top: 1px solid rgba(255,255,255,.45); }
.jf4-li { position: relative; display: grid; gap: 4px; align-content: start; padding: 12px 0; border-bottom: 1px solid rgba(255,255,255,.25); }
.jf4-topic { font-size: var(--fs-label); line-height: 1.3; color: rgba(255,255,255,.85); }
.jf4-lt { display: block; font-size: var(--fs-title-sm); line-height: var(--lh-snug); font-weight: var(--fw-medium); color: var(--white); }
.jf4-li:hover .jf4-lt { text-decoration: underline; text-underline-offset: 3px; }
.jf4-li:has(a:focus-visible) { outline: var(--focus-width) solid var(--white); outline-offset: 2px; }
.jf4-li a:focus-visible { outline: none; }
.jf4-vid { background: var(--white); color: var(--brand-600); }
/* Remate: el próximo partido, en papel sobre el azul */
.jf4-next { position: relative; display: grid; grid-template-columns: minmax(0, 1fr); align-items: center; gap: var(--space-2); padding: var(--space-3) var(--space-2) var(--space-2);
  background: var(--white); color: var(--gray-900); }
.jf4-nl { position: absolute; top: -14px; left: var(--space-2); display: inline-flex; padding: 6px 12px; background: var(--white); color: var(--brand-600); border: 1px solid var(--brand-600);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; }
.jf4-vs { display: flex; align-items: center; gap: 6px; }
.jf4-st--sm { --st: 56px; }
.jf4-vs .jf4-st:first-child { rotate: -6deg; }
.jf4-st--tilt { rotate: 7deg; }
.jf4-vsx { font-size: var(--fs-meta); color: var(--gray-600); }
.jf4-nd { display: grid; gap: 2px; min-width: 0; }
.jf4-nt { font-size: var(--fs-title-md); line-height: var(--lh-snug); font-weight: var(--fw-medium); }
.jf4-nm { font-size: var(--fs-meta); line-height: 1.4; color: var(--gray-700); font-variant-numeric: var(--numeric); }
.jf4 .jf4-btn { justify-self: start; display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); padding-inline: var(--space-2);
  border-radius: var(--radius-ctrl); background: var(--brand-600); color: var(--white); font-size: var(--fs-ui); font-weight: var(--fw-medium); }
.jf4 .jf4-btn:hover { background: var(--brand-700); }
.jf4 .jf4-next a:focus-visible { outline-color: var(--brand-600); }
@media (min-width: 600px) {
  .jf4-list { grid-template-columns: 1fr 1fr; column-gap: var(--space-3); }
}
@media (min-width: 900px) {
  .jf4-block { padding: var(--space-5) var(--space-4) var(--space-4); }
  .jf4-feat { grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: var(--space-4); align-items: center; }
  .jf4-list { grid-template-columns: repeat(4, minmax(0, 1fr)); border-top: 0; }
  .jf4-li { padding: var(--space-2) var(--space-2) var(--space-1) 0; border-bottom: 0; border-top: 1px solid rgba(255,255,255,.45); }
  .jf4-li + .jf4-li { padding-left: var(--space-2); border-left: 1px solid rgba(255,255,255,.25); }
  .jf4-next { grid-template-columns: auto minmax(0, 1fr) auto; gap: var(--space-3); padding: var(--space-3); }
  .jf4 .jf4-btn { justify-self: end; }
}
'''

OPTS = {
    1: ("Junior FC, opción 1: cuaderno de Junior", opt1, CSS1),
    2: ("Junior FC, opción 2: mosaico editorial", opt2, CSS2),
    3: ("Junior FC, opción 3: la semana de Junior", opt3, CSS3),
    4: ("Junior FC, opción 4: bloque azul", opt4, CSS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


start = SRC.index('<section class="section section--tema" aria-labelledby="m5" data-module="M5">')
end = SRC.index("</section>", start) + len("</section>")
for n, (title, fn, css) in OPTS.items():
    body = fn()
    page = SRC[:start] + body + SRC[end:]
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{title} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    visible = re.sub(r"<script.*?</script>|<!--.*?-->", "", page, flags=re.S)
    assert not re.search(r"[—–]", visible), f"raya en la opción {n}"
    assert body.count("<h2") == 1, f"h2 en la opción {n}"
    for bad in ("uppercase", "italic", "font-weight: 6", "font-weight: 7", "font-weight: 8", "font-weight: 9", "fw-bold", "fw-black", "fw-semibold", "box-shadow"):
        assert bad not in body + css, f"{bad} en la opción {n}"
    (OUT / f"junior-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
