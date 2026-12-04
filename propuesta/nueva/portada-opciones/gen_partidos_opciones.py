#!/usr/bin/env python3
"""Genera html/nueva/opciones/partidos-1..4.html: copia del Home construido con cuatro tratamientos del
banner de partidos (M3, «centro de partidos»). Solo cambia el <section class="match-center"> y añade un
<style> propio. Conserva los hooks de main.js §5 (data-carousel, data-slides, data-slide, data-goto,
data-prev, data-next, data-pause, data-pause-label): la rotación, la pausa, las flechas y los «puntos»
siguen funcionando sin JS extra. En 1, 3 y 4 los «puntos» son los propios partidos de la fecha.
Uso: python3 propuesta/nueva/portada-opciones/gen_partidos_opciones.py (vuelve a correr tras reconstruir el Home)."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"
DATA = json.loads((BASE / "nueva" / "data-datafactory.json").read_text(encoding="utf-8"))

EQ = {
    "pasto": ("Pasto", "PAS"), "junior": ("Junior", "JUN"), "llaneros": ("Llaneros", "LLA"),
    "boyaca-chico": ("Boyacá Chicó", "BOY"), "int-bogota": ("Int. de Bogotá", "INT"), "santa-fe": ("Santa Fe", "SFE"),
    "nacional": ("Nacional", "NAC"), "once-caldas": ("Once Caldas", "ONC"), "aguilas": ("Águilas D.", "AGU"),
    "medellin": ("Medellín", "MED"), "cucuta": ("Cúcuta", "CUC"), "jaguares": ("Jaguares", "JAG"),
    "bucaramanga": ("Bucaramanga", "BUC"), "fortaleza": ("Fortaleza", "FOR"), "millonarios": ("Millonarios", "MIL"),
    "alianza": ("Alianza", "ALI"), "cali": ("Cali", "CAL"), "tolima": ("Tolima", "TOL"), "pereira": ("Pereira", "PER"),
    "america": ("América", "AME"),
}
DIAS = {"2026-11-12": ("Jue", "jueves", "12"), "2026-11-13": ("Vie", "viernes", "13"), "2026-11-14": ("Sáb", "sábado", "14")}
POS = {r["equipo"]: (r["pos"], r["pts"]) for r in DATA["tabla"]}
FECHA = DATA["torneo"]["fecha"]
LIGA = DATA["torneo"]["nombre"]


def hora(h):  # "8:00 p.m." -> "8:00 p. m."
    return h.replace("p.m.", "p. m.").replace("a.m.", "a. m.")


def iso(p):
    h, m = p["hora"].split()[0].split(":")
    h = int(h) + (12 if "p.m." in p["hora"] and int(h) != 12 else 0)
    return f'{p["dia"]}T{h:02d}:{m}:00-05:00'


M = []
for p in DATA["partidos"]:
    l, v = p["local"], p["visitante"]
    M.append(dict(p, l=l, v=v, ln=EQ[l][0], vn=EQ[v][0], la=EQ[l][1], va=EQ[v][1],
                  d3=DIAS[p["dia"]][0], dlong=DIAS[p["dia"]][1], dnum=DIAS[p["dia"]][2], h=hora(p["hora"]), iso=iso(p),
                  junior="junior" in (l, v),
                  sr=f'{EQ[l][0]} {p["gl"]}, {EQ[v][0]} {p["gv"]}',
                  win="l" if p["gl"] > p["gv"] else ("v" if p["gv"] > p["gl"] else "")))
N = len(M)


def crest(slug, cls="", size=64):
    return (f'<img class="{cls}" src="assets/img/escudo-{slug}.webp" alt="" width="{size}" height="{size}" '
            f'loading="lazy" decoding="async">')


def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def slide_attrs(i, m):
    return (f'role="group" aria-roledescription="diapositiva" aria-label="{i + 1} de {N}: {m["ln"]} contra {m["vn"]}"'
            + ("" if i == 0 else " hidden") + " data-slide")


def cta(m, cls):
    return f'<a class="{cls}" href="partido.html">Ver la crónica<span class="visually-hidden">: {m["ln"]} contra {m["vn"]}</span>{ico("caret-right", "icon icon--sm")}</a>'


def score_sr(m):
    return f'<span class="visually-hidden">{m["sr"]}</span>'


def ctl_buttons(extra_cls="pc-btn"):
    return (f'<button class="icon-btn {extra_cls}" type="button" data-prev>{ico("caret-left")}<span class="visually-hidden">Partido anterior</span></button>'
            f'<button class="icon-btn {extra_cls}" type="button" data-next>{ico("caret-right")}<span class="visually-hidden">Partido siguiente</span></button>'
            f'<button class="icon-btn {extra_cls}" type="button" data-pause aria-pressed="false">{ico("pause-fill", "icon icon-pause")}{ico("play-fill", "icon icon-play")}'
            '<span class="visually-hidden" data-pause-label>Pausar la rotación</span></button>')


def cur(i):
    return ' aria-current="true"' if i == 0 else ""


def goto_label(i, m):
    return f'aria-label="Ver en grande: {m["sr"]}, {m["dlong"]} {m["dnum"]}"'


SOURCE = '<p class="pc-source">Fuente: Datafactory</p>'
ALL = f'<a class="pc-all" href="datos.html#hoy">Todos los partidos{ico("caret-right", "icon icon--sm")}</a>'


def ad(cls="pc-ad", label="Publicidad"):
    return (f'<aside class="{cls}" aria-label="Publicidad del Centro de Partidos" data-slot="banner">'
            f'<p class="pc-ad__label">{label}</p><a class="pc-ad__frame" href="contacto.html#publicidad">'
            '<span class="pc-ad__ph">Espacio publicitario<span class="pc-ad__size pc-ad__size--lg">322 × 424</span>'
            '<span class="pc-ad__size pc-ad__size--sm">320 × 100</span><span class="pc-ad__cta">Cómo anunciar aquí</span></span></a></aside>')


def section(inner, mod):
    return (f'<section class="match-center pc {mod}" aria-labelledby="centro-partidos">{inner}</section>')


H2_HIDDEN = '<h2 class="visually-hidden" id="centro-partidos">Centro de partidos</h2>'

# ===================================================================================== 1 · Marcador de estadio
def opt1():
    days = list(DIAS.items())
    slides = []
    for i, m in enumerate(M):
        tl = "".join(
            f'<li class="p1-tl__day{" is-on" if k == m["dia"] else ""}"><span class="p1-tl__d">{d[0]} {d[2]}</span>'
            + (f'<span class="p1-tl__h"><time datetime="{m["iso"]}">{m["h"]}</time></span>' if k == m["dia"] else "") + "</li>"
            for k, d in days)
        gl_c = "is-win" if m["win"] == "l" else ("is-loss" if m["win"] == "v" else "")
        gv_c = "is-win" if m["win"] == "v" else ("is-loss" if m["win"] == "l" else "")
        slides.append(f'''<div class="p1-slide" {slide_attrs(i, m)}>
  <div class="p1-ribbon"><p class="p1-ribbon__comp">{LIGA} · Fecha {FECHA}<span class="p1-ribbon__state">Final</span></p><ol class="p1-tl" role="list" aria-label="Días de la fecha">{tl}</ol></div>
  <div class="p1-board">
    <div class="p1-team">{crest(m["l"], "p1-crest", 96)}<p class="p1-name">{m["ln"]}</p></div>
    <p class="p1-score"><span aria-hidden="true"><span class="{gl_c}">{m["gl"]}</span><span class="p1-sep"></span><span class="{gv_c}">{m["gv"]}</span></span>{score_sr(m)}</p>
    <div class="p1-team">{crest(m["v"], "p1-crest", 96)}<p class="p1-name">{m["vn"]}</p></div>
  </div>
  {cta(m, "p1-cta")}
</div>''')
    row = "".join(
        f'''<li class="p1-fx__item{" is-junior" if m["junior"] else ""}"><button class="p1-fx" type="button" data-goto="{i}" {goto_label(i, m)}{cur(i)}>
<span class="p1-fx__crests" aria-hidden="true">{crest(m["l"], "p1-fx__crest", 28)}{crest(m["v"], "p1-fx__crest", 28)}</span>
<span class="p1-fx__score" aria-hidden="true">{m["gl"]}<span class="p1-fx__dash">-</span>{m["gv"]}</span></button></li>'''
        for i, m in enumerate(M))
    inner = f'''{H2_HIDDEN}<div class="match-center__banner p1" role="region" aria-roledescription="carrusel" aria-label="Partidos de la Fecha {FECHA}" data-carousel>
<div class="p1-slides" aria-live="off" data-slides>{"".join(slides)}</div>
<div class="p1-foot"><p class="p1-foot__t" id="p1-fx-t">Los {N} partidos de la fecha</p>
<ol class="p1-fx-list dots" role="list" aria-labelledby="p1-fx-t">{row}</ol>
<div class="pc-bar">{ctl_buttons()}{SOURCE}{ALL}</div></div>
</div>{ad()}'''
    return section(inner, "pc--1")


CSS1 = '''
/* ===== Opción 1 · Marcador de estadio =====
   El partido ocupa el panel con números muy grandes en peso regular; la fecha es una cinta con los
   tres días (el del partido, marcado en azul con su hora). Abajo, los 10 partidos son los «puntos». */
.p1 { display: flex; flex-direction: column; min-width: 0; border-top: 2px solid var(--gray-900); padding-top: var(--space-2); }
.p1-slides { display: grid; }
.p1-slide { grid-area: 1 / 1; display: grid; gap: var(--space-2); justify-items: center; text-align: center; min-width: 0; }
.p1-ribbon { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: var(--space-1) var(--space-3); width: 100%; }
.p1-ribbon__comp { display: flex; align-items: center; gap: var(--space-1); font-size: var(--fs-meta); color: var(--gray-600); }
.p1-ribbon__state { padding: 2px 8px; border: 1px solid var(--gray-300, #C5CED7); border-radius: var(--radius-ctrl); color: var(--gray-900); font-weight: var(--fw-medium); }
.p1-tl { display: flex; align-items: center; margin: 0; padding: 0; list-style: none; font-size: var(--fs-meta); font-variant-numeric: var(--numeric); }
.p1-tl__day { position: relative; display: flex; align-items: center; gap: 6px; padding: 4px 10px; color: var(--gray-600); white-space: nowrap; }
.p1-tl__day + .p1-tl__day::before { content: ""; width: 24px; height: 1px; margin-right: 10px; margin-left: -10px; background: var(--gray-300, #C5CED7); }
.p1-tl__day.is-on .p1-tl__d, .p1-tl__day.is-on .p1-tl__h { color: var(--white); }
.p1-tl__day.is-on { color: var(--white); }
.p1-tl__day.is-on > .p1-tl__d { background: var(--brand-600); padding: 4px 8px; margin: -4px 0; border-radius: var(--radius-ctrl); font-weight: var(--fw-medium); }
.p1-tl__day.is-on > .p1-tl__h { color: var(--brand-600); font-weight: var(--fw-medium); }
.p1-board { display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); align-items: center; gap: var(--space-3); width: 100%; margin-top: var(--space-1); }
.p1-team { display: grid; justify-items: center; gap: 10px; min-width: 0; }
.p1-crest { width: 96px; height: 96px; object-fit: contain; }
.p1-name { font-size: 1.5rem; line-height: 1.15; font-weight: var(--fw-medium); color: var(--gray-900); letter-spacing: -.01em; }
.p1-score { font-size: clamp(5rem, 3rem + 6vw, 8.5rem); line-height: .9; font-weight: var(--fw-regular); letter-spacing: -.04em; font-variant-numeric: var(--numeric); color: var(--gray-900); white-space: nowrap; }
.p1-score > span[aria-hidden] { display: inline-flex; align-items: center; }
.p1-score .is-loss { color: var(--gray-600); }
.p1-sep { display: inline-block; width: .32em; height: 3px; margin-inline: .22em; background: var(--brand-600); }
.p1-cta { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); color: var(--brand-600); font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; }
.p1-cta:hover { text-decoration: underline; text-underline-offset: 3px; }
.p1-foot { margin-top: auto; padding-top: var(--space-2); }
.p1-foot__t { font-size: var(--fs-label); color: var(--gray-600); }
.p1-fx-list { display: flex; gap: 6px; margin: 6px 0 0; padding: 2px; list-style: none; overflow-x: auto; scrollbar-width: none; }
.p1-fx-list::-webkit-scrollbar { display: none; }
.p1-fx__item { flex: 1 0 72px; }
.p1-fx { position: relative; display: grid; justify-items: center; gap: 4px; width: 100%; min-height: 56px; padding: 6px 4px; border: 1px solid var(--gray-200); border-radius: var(--radius-ctrl); background: var(--white); color: var(--gray-700); cursor: pointer; font: inherit; transition: background var(--dur-fast) var(--ease-out), border-color var(--dur-fast) var(--ease-out); }
.p1-fx:hover { border-color: var(--gray-400); }
.p1-fx[aria-current="true"] { background: var(--brand-50); border-color: var(--brand-600); color: var(--gray-900); }
.p1-fx[aria-current="true"]::after { content: ""; position: absolute; left: -1px; right: -1px; top: -1px; height: 3px; background: var(--brand-600); }
.p1-fx:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 2px; }
.p1-fx__crests { display: flex; gap: 4px; }
.p1-fx__crest { width: 24px; height: 24px; object-fit: contain; }
.p1-fx__score { font-size: var(--fs-meta); font-variant-numeric: var(--numeric); line-height: 1; }
.p1-fx__dash { margin-inline: 3px; color: var(--gray-600); }
.p1-fx__item.is-junior .p1-fx { border-bottom: 2px solid var(--brand-300); }
@media (max-width: 1023px) {
  .p1-ribbon { justify-content: center; }
  .p1-crest { width: 64px; height: 64px; }
  .p1-name { font-size: 1.0625rem; }
  .p1-board { gap: var(--space-1); }
  .p1-fx__item { flex: 0 0 68px; }
}
@media (max-width: 479px) {
  .p1-tl__day { padding-inline: 6px; }
  .p1-tl__day + .p1-tl__day::before { width: 12px; margin-left: -6px; margin-right: 6px; }
}
'''

# ===================================================================================== 2 · Boleta gigante
def opt2():
    slides = []
    for i, m in enumerate(M):
        gl_c = "is-loss" if m["win"] == "v" else ""
        gv_c = "is-loss" if m["win"] == "l" else ""
        slides.append(f'''<div class="p2-slide" {slide_attrs(i, m)}>
  <div class="p2-stub"><p class="p2-stub__fecha">Fecha {FECHA}</p><p class="p2-stub__date"><time datetime="{m["iso"]}"><span class="p2-stub__d">{m["d3"]}</span><span class="p2-stub__n">{m["dnum"]}</span><span class="p2-stub__m">nov</span></time></p><p class="p2-stub__h">{m["h"]}</p></div>
  <div class="p2-body">
    <p class="p2-top"><span>{LIGA}</span><span class="p2-stamp">Final</span></p>
    <div class="p2-match">
      <div class="p2-team">{crest(m["l"], "p2-crest", 120)}<p class="p2-name">{m["ln"]}</p></div>
      <p class="p2-score"><span aria-hidden="true"><span class="{gl_c}">{m["gl"]}</span><span class="p2-x">a</span><span class="{gv_c}">{m["gv"]}</span></span>{score_sr(m)}</p>
      <div class="p2-team">{crest(m["v"], "p2-crest", 120)}<p class="p2-name">{m["vn"]}</p></div>
    </div>
    {cta(m, "p2-cta")}
  </div>
</div>''')
    dots = "".join(f'<li><button class="dots__btn p2-dot" type="button" data-goto="{i}" aria-label="Ir al partido {i + 1} de {N}"{cur(i)}><span class="dots__mark" aria-hidden="true"></span></button></li>' for i in range(N))
    inner = f'''{H2_HIDDEN}<div class="p2-ticket">
<div class="match-center__banner p2" role="region" aria-roledescription="carrusel" aria-label="Partidos de la Fecha {FECHA}" data-carousel>
<div class="p2-slides" aria-live="off" data-slides>{"".join(slides)}</div>
<div class="pc-bar p2-bar">{ctl_buttons()}<ol class="dots p2-dots" role="list">{dots}</ol></div>
<div class="p2-foot">{ALL}{SOURCE}</div>
</div>
<div class="p2-perf p2-perf--ad" aria-hidden="true"></div>
{ad("pc-ad p2-ad")}
</div>'''
    return section(inner, "pc--2")


CSS2 = '''
/* ===== Opción 2 · Boleta gigante =====
   Una sola boleta de papel (como las de la tira): talón azul con la fecha a la izquierda, cuerpo con
   el partido y, al otro lado de la línea troquelada, el talón del patrocinador. Filete de 1 px, sin sombra. */
.pc--2 { display: block; }
.p2-ticket { position: relative; display: grid; grid-template-columns: minmax(0, 1fr) 0 var(--sponsor-w); border: 1px solid var(--gray-200); background: var(--white); }
.p2 { display: flex; flex-direction: column; min-width: 0; height: 424px; }
.p2-slides { display: grid; flex: 1; min-height: 0; }
.p2 { position: relative; }
.p2::before { content: ""; position: absolute; inset: 0 auto 0 0; width: 152px; background: var(--brand-600); }
.p2-slide { position: relative; grid-area: 1 / 1; display: grid; grid-template-columns: 152px minmax(0, 1fr); min-width: 0; }
.p2-foot { position: absolute; left: 0; bottom: 0; width: 152px; display: grid; justify-items: center; padding: 0 8px 10px; text-align: center; }
.p2-foot .pc-all { margin: 0; color: var(--white); font-size: var(--fs-meta); }
.p2-foot .pc-all:focus-visible { outline-color: var(--white); }
.p2-foot .pc-source { margin: 0; color: rgba(255,255,255,.85); }
.p2-stub { display: flex; flex-direction: column; justify-content: center; align-items: center; gap: var(--space-1); padding: var(--space-2) var(--space-2) 72px; background: var(--brand-600); color: var(--white); text-align: center; }
.p2-stub__fecha { font-size: var(--fs-label); color: rgba(255,255,255,.85); letter-spacing: .02em; }
.p2-stub__date time { display: grid; justify-items: center; line-height: 1; }
.p2-stub__d { font-size: var(--fs-ui); font-weight: var(--fw-medium); }
.p2-stub__n { font-size: 4rem; font-weight: var(--fw-regular); letter-spacing: -.03em; font-variant-numeric: var(--numeric); margin-block: 4px; }
.p2-stub__m { font-size: var(--fs-meta); color: rgba(255,255,255,.85); }
.p2-stub__h { padding-top: var(--space-1); border-top: 1px solid rgba(255,255,255,.4); font-size: var(--fs-meta); font-variant-numeric: var(--numeric); white-space: nowrap; }
/* Línea troquelada con dos muescas (arriba y abajo) */
.p2-perf { position: relative; width: 0; border-left: 2px dashed var(--gray-300, #C5CED7); z-index: 1; }
.p2-perf::before, .p2-perf::after { content: ""; position: absolute; left: -11px; width: 20px; height: 20px; border-radius: 50%; background: var(--white); border: 1px solid var(--gray-200); }
.p2-perf::before { top: -11px; clip-path: inset(50% 0 0 0); }
.p2-perf::after { bottom: -11px; clip-path: inset(0 0 50% 0); }
.p2-body { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: var(--space-2); padding: var(--space-3) var(--space-4) 0; min-width: 0; }
.p2-top { display: flex; justify-content: space-between; align-items: center; width: 100%; font-size: var(--fs-meta); color: var(--gray-600); }
.p2-stamp { padding: 4px 12px; border: 1.5px solid var(--brand-600); border-radius: var(--radius-round); color: var(--brand-600); font-weight: var(--fw-medium); rotate: -4deg; }
.p2-match { display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); align-items: center; gap: var(--space-3); width: 100%; }
.p2-team { display: grid; justify-items: center; gap: var(--space-1); min-width: 0; text-align: center; }
.p2-crest { width: 120px; height: 120px; object-fit: contain; }
.p2-name { font-size: 1.375rem; font-weight: var(--fw-medium); line-height: 1.15; color: var(--gray-900); }
.p2-score { font-size: clamp(4rem, 2.5rem + 4vw, 6.5rem); line-height: 1; font-weight: var(--fw-regular); letter-spacing: -.03em; font-variant-numeric: var(--numeric); color: var(--gray-900); white-space: nowrap; }
.p2-score .is-loss { color: var(--gray-600); }
.p2-x { margin-inline: .25em; font-size: .3em; vertical-align: middle; color: var(--gray-600); letter-spacing: 0; }
.p2-cta { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); color: var(--brand-600); font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; }
.p2-cta:hover { text-decoration: underline; text-underline-offset: 3px; }
.p2-bar { position: relative; margin: 0 0 0 152px; padding-inline: var(--space-2); border-top: 1px dashed var(--gray-200); }
.p2-dots { order: 0; }
.p2-ad.pc-ad { padding: var(--space-2); }
.p2-ad .pc-ad__frame { height: calc(424px - var(--space-2) * 2 - 24px); border-style: solid; }
@media (max-width: 1023px) {
  .p2-ticket { grid-template-columns: 1fr; grid-template-rows: auto 0 auto; }
  .p2 { height: auto; }
  .p2-slide { grid-template-columns: 1fr; }
  .p2-stub { flex-direction: row; justify-content: space-between; padding: 10px var(--space-2); }
  .p2-stub__date time { display: flex; align-items: baseline; gap: 6px; }
  .p2-stub__n { font-size: 1.5rem; margin: 0; }
  .p2-stub__h { padding: 0; border: 0; }
  .p2::before { display: none; }
  .p2-stub { padding: 10px var(--space-2); }
  .p2-foot { position: static; width: auto; display: flex; justify-content: space-between; align-items: center; padding: 0 var(--space-2) 4px; }
  .p2-foot .pc-all { color: var(--brand-600); }
  .p2-foot .pc-all:focus-visible { outline-color: var(--color-focus); }
  .p2-foot .pc-source { color: var(--gray-600); }
  .p2-body { padding: var(--space-2) var(--space-2) 0; }
  .p2-crest { width: 72px; height: 72px; }
  .p2-name { font-size: 1.0625rem; }
  .p2-match { gap: var(--space-1); }
  .p2-bar { margin-left: 0; }
  .p2-dots { display: none; }
  .p2-perf--ad { width: auto; height: 0; border-left: 0; border-top: 2px dashed var(--gray-300, #C5CED7); }
  .p2-perf--ad::before { top: -11px; left: -11px; clip-path: inset(0 0 0 50%); }
  .p2-perf--ad::after { top: -11px; bottom: auto; left: auto; right: -11px; clip-path: inset(0 50% 0 0); }
  .p2-ad .pc-ad__frame { height: 100px; }
  .p2-ad.pc-ad { padding: var(--space-1) var(--space-2) var(--space-2); }
}
'''

# ===================================================================================== 3 · Dos columnas
def opt3():
    slides = []
    for i, m in enumerate(M):
        def row(side):
            slug = m[side]; nm = m[side + "n"]; g = m["gl"] if side == "l" else m["gv"]
            cls = "is-win" if m["win"] == side else ("is-loss" if m["win"] else "")
            pos = POS.get(slug)
            pos_t = f'<span class="p3-pos">{pos[0]}.º · {pos[1]} pts</span>' if pos else ""
            return f'<li class="p3-row {cls}">{crest(slug, "p3-crest", 56)}<span class="p3-name">{nm}{pos_t}</span><span class="p3-g">{g}</span></li>'
        kicker = "Partido de Junior" if m["junior"] else "Partido de la fecha"
        slides.append(f'''<div class="p3-slide" {slide_attrs(i, m)}>
  <p class="p3-kicker"><span class="p3-kicker__k">{kicker}</span><span>Final · <time datetime="{m["iso"]}">{m["d3"]} {m["dnum"]} nov, {m["h"]}</time></span></p>
  <ol class="p3-rows" role="list" aria-hidden="true">{row("l")}{row("v")}</ol><p class="visually-hidden">{m["sr"]}</p>
  {cta(m, "p3-cta")}
</div>''')
    lst = "".join(
        f'''<li><button class="p3-item{" is-junior" if m["junior"] else ""}" type="button" data-goto="{i}" {goto_label(i, m)}{cur(i)}>
<span class="p3-item__t" aria-hidden="true"><span class="p3-item__r{" is-win" if m["win"] == "l" else ""}">{crest(m["l"], "p3-item__c", 20)}<span class="p3-item__n">{m["ln"]}</span><span class="p3-item__g">{m["gl"]}</span></span>
<span class="p3-item__r{" is-win" if m["win"] == "v" else ""}">{crest(m["v"], "p3-item__c", 20)}<span class="p3-item__n">{m["vn"]}</span><span class="p3-item__g">{m["gv"]}</span></span></span></button></li>'''
        for i, m in enumerate(M))
    top = [r for r in DATA["tabla"] if r["pos"] <= 4] + [r for r in DATA["tabla"] if r["equipo"] == "junior"]
    tabla = "".join(
        (f'<tr class="p3-gap" aria-hidden="true"><td colspan="3">…</td></tr>' if r["equipo"] == "junior" else "")
        + f'<tr class="{"is-junior" if r["equipo"] == "junior" else ""}"><td class="p3-t__pos">{r["pos"]}</td><td class="p3-t__eq">{crest(r["equipo"], "p3-t__c", 20)}{EQ[r["equipo"]][0]}</td><td class="p3-t__pts">{r["pts"]}</td></tr>'
        for r in top)
    inner = f'''{H2_HIDDEN}<div class="p3-wrap">
<div class="match-center__banner p3" role="region" aria-roledescription="carrusel" aria-label="Partidos de la Fecha {FECHA}" data-carousel>
  <div class="p3-feat">
    <div class="p3-slides" aria-live="off" data-slides>{"".join(slides)}</div>
    <div class="pc-bar p3-bar">{ctl_buttons()}{SOURCE}<a class="pc-all" href="datos.html#posiciones">Tabla de posiciones{ico("caret-right", "icon icon--sm")}</a></div>
  </div>
  <div class="p3-list"><h3 class="p3-h" id="p3-list-t">Resultados<span class="p3-h__s">{LIGA} · Fecha {FECHA}</span></h3>
    <ol class="dots p3-items" role="list" aria-labelledby="p3-list-t">{lst}</ol>{ALL}</div>
</div>{ad()}</div>'''
    return section(inner, "pc--3")


CSS3 = '''
/* ===== Opción 3 · Destacado + resultados (dos columnas) =====
   Izquierda: el partido destacado como marcador de TV (equipos en filas, goles a la derecha, puesto en
   la tabla al lado del nombre) y debajo una mini tabla. Derecha: los 10 resultados; cada fila lleva el
   partido al destacado (son los «puntos» del carrusel). */
.pc--3 { display: block; }
.p3-wrap { display: grid; gap: var(--space-3); }
.p3 { display: grid; gap: var(--space-3); min-width: 0; }
.p3-feat { display: flex; flex-direction: column; justify-content: space-between; min-width: 0; padding-top: var(--space-2); border-top: 4px solid var(--brand-600); }
.p3-slides { display: grid; }
.p3-slide { grid-area: 1 / 1; display: grid; gap: var(--space-2); align-content: start; min-width: 0; }
.p3-kicker { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px var(--space-2); font-size: var(--fs-meta); color: var(--gray-600); font-variant-numeric: var(--numeric); }
.p3-kicker__k { color: var(--brand-600); font-weight: var(--fw-medium); }
.p3-rows { display: grid; gap: 0; margin: 0; padding: 0; list-style: none; }
.p3-row { display: grid; grid-template-columns: 72px minmax(0, 1fr) auto; align-items: center; gap: var(--space-2); padding-block: 10px; color: var(--gray-700); }
.p3-row + .p3-row { border-top: 1px solid var(--gray-200); }
.p3-crest { width: 72px; height: 72px; object-fit: contain; }
.p3-name { display: grid; font-size: 2rem; line-height: 1.1; letter-spacing: -.01em; font-weight: var(--fw-regular); min-width: 0; }
.p3-pos { margin-top: 4px; font-size: var(--fs-meta); letter-spacing: 0; color: var(--gray-600); font-variant-numeric: var(--numeric); }
.p3-g { font-size: 5rem; line-height: 1; letter-spacing: -.03em; font-variant-numeric: var(--numeric); font-weight: var(--fw-regular); }
.p3-row.is-win { color: var(--gray-900); }
.p3-row.is-win .p3-name { font-weight: var(--fw-medium); }
.p3-row.is-win .p3-g { color: var(--brand-600); }
.p3-row.is-loss .p3-g { color: var(--gray-600); }
.p3-cta { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); color: var(--brand-600); font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; justify-self: start; }
.p3-cta:hover { text-decoration: underline; text-underline-offset: 3px; }
.p3-bar { margin-top: 0; padding-top: 0; border-top: 0; }
.p3-h { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0 var(--space-1); padding-bottom: 6px; border-bottom: 2px solid var(--gray-900); font-size: var(--fs-body); font-weight: var(--fw-medium); color: var(--gray-900); }
.p3-h__s { font-size: var(--fs-label); font-weight: var(--fw-regular); color: var(--gray-600); }
.p3-table { margin-top: var(--space-2); }
.p3-t { width: 100%; border-collapse: collapse; font-size: var(--fs-meta); font-variant-numeric: var(--numeric); }
.p3-t td { padding: 5px 0; border-bottom: 1px solid var(--gray-100); }
.p3-t__pos { width: 28px; color: var(--gray-600); }
.p3-t__eq { display: flex; align-items: center; gap: 8px; }
.p3-t__c { width: 20px; height: 20px; object-fit: contain; }
.p3-t__pts { text-align: right; font-weight: var(--fw-medium); }
.p3-t tr.is-junior td { background: var(--brand-50); }
.p3-t tr.is-junior .p3-t__pos { padding-left: 6px; color: var(--brand-600); }
.p3-gap td { padding: 0; line-height: 1; color: var(--gray-600); text-align: center; border: 0; }
.p3-list { display: flex; flex-direction: column; min-width: 0; padding-top: var(--space-2); }
.p3-items { display: grid; grid-template-rows: repeat(5, auto); grid-auto-flow: column; grid-auto-columns: minmax(0, 1fr); column-gap: var(--space-2); gap: 0 var(--space-2); margin: 0; padding: 0; list-style: none; }
.p3-item { display: grid; grid-template-columns: minmax(0, 1fr); align-items: center; gap: var(--space-1); width: 100%; min-height: var(--touch-min); padding: 5px 8px; border: 0; border-bottom: 1px solid var(--gray-200); background: var(--white); color: var(--gray-700); font: inherit; text-align: left; cursor: pointer; }
.p3-item:hover { background: var(--gray-50); }
.p3-item[aria-current="true"] { background: var(--brand-50); box-shadow: inset 3px 0 0 var(--brand-600); }
.p3-item:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: -2px; }
.p3-item__t { display: grid; gap: 2px; min-width: 0; }
.p3-item__r { display: grid; grid-template-columns: 20px minmax(0, 1fr) 18px; align-items: center; gap: 8px; font-size: var(--fs-meta); line-height: 1.25; }
.p3-item__r.is-win { color: var(--gray-900); font-weight: var(--fw-medium); }
.p3-item__c { width: 20px; height: 20px; object-fit: contain; }
.p3-item__n { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.p3-item__g { text-align: right; font-variant-numeric: var(--numeric); }
.p3-item__d { font-size: var(--fs-label); color: var(--gray-600); white-space: nowrap; padding-left: 8px; border-left: 1px solid var(--gray-200); }
.p3-item.is-junior:not([aria-current="true"]) { box-shadow: inset 3px 0 0 var(--brand-100); }
.p3-list .pc-all { margin: var(--space-1) 0 0; align-self: flex-start; }
.p3-table .pc-all { margin-left: 0; }
@media (min-width: 768px) { .p3 { grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); } }
@media (min-width: 1024px) { .p3-wrap { grid-template-columns: minmax(0, 1fr) var(--sponsor-w); align-items: start; } .pc .p3 { min-height: 424px; } }
@media (max-width: 767px) {
  .p3-name { font-size: 1.375rem; }
  .p3-g { font-size: 3rem; }
  .p3-crest { width: 44px; height: 44px; }
  .p3-row { grid-template-columns: 44px minmax(0, 1fr) auto; }
}
'''

# ===================================================================================== 4 · Cinta de día de partidos
def opt4():
    slides = []
    for i, m in enumerate(M):
        slides.append(f'''<div class="p4-slide" {slide_attrs(i, m)}>
  <p class="p4-top"><span>{"Partido de Junior" if m["junior"] else LIGA}</span><span class="p4-state">Final</span></p>
  <div class="p4-match">
    <div class="p4-team"><span class="p4-disc">{crest(m["l"], "p4-crest", 72)}</span><p class="p4-name">{m["ln"]}</p></div>
    <p class="p4-score"><span aria-hidden="true">{m["gl"]}<span class="p4-sep"></span>{m["gv"]}</span>{score_sr(m)}</p>
    <div class="p4-team"><span class="p4-disc">{crest(m["v"], "p4-crest", 72)}</span><p class="p4-name">{m["vn"]}</p></div>
  </div>
  <p class="p4-when"><time datetime="{m["iso"]}">{m["dlong"].capitalize()} {m["dnum"]} de noviembre, {m["h"]}</time></p>
  {cta(m, "p4-cta")}
</div>''')
    cols = []
    for k, d in DIAS.items():
        items = "".join(
            f'''<li><button class="p4-fx{" is-junior" if m["junior"] else ""}" type="button" data-goto="{i}" {goto_label(i, m)}{cur(i)}>
<span class="p4-fx__r{" is-win" if m["win"] == "l" else ""}" aria-hidden="true">{crest(m["l"], "p4-fx__c", 20)}<span class="p4-fx__n">{m["la"]}</span><span class="p4-fx__g">{m["gl"]}</span></span>
<span class="p4-fx__r{" is-win" if m["win"] == "v" else ""}" aria-hidden="true">{crest(m["v"], "p4-fx__c", 20)}<span class="p4-fx__n">{m["va"]}</span><span class="p4-fx__g">{m["gv"]}</span></span></button></li>'''
            for i, m in enumerate(M) if m["dia"] == k)
        n = sum(1 for m in M if m["dia"] == k)
        cols.append(f'''<div class="p4-day{" p4-day--wide" if n > 4 else ""}"><h3 class="p4-day__h" id="p4-{k}"><span class="p4-day__n">{d[2]}</span><span class="p4-day__d">{d[1]}<span class="p4-day__c">{n} {"partido" if n == 1 else "partidos"}</span></span></h3>
<ol class="p4-day__list" role="list" aria-labelledby="p4-{k}">{items}</ol></div>''')
    inner = f'''{H2_HIDDEN}<div class="p4-wrap">
<div class="match-center__banner p4" role="region" aria-roledescription="carrusel" aria-label="Partidos de la Fecha {FECHA}" data-carousel>
  <div class="p4-feat">
    <div class="p4-slides" aria-live="off" data-slides>{"".join(slides)}</div>
    <div class="pc-bar p4-bar">{ctl_buttons("pc-btn pc-btn--blue")}<p class="pc-source">Fuente: Datafactory</p></div>
  </div>
  <div class="p4-days"><div class="p4-days__head"><p class="p4-days__t">{LIGA} · Fecha {FECHA} <span class="p4-days__s">del 12 al 14 de noviembre</span></p>{ALL}</div>
    <div class="p4-cinta dots">{"".join(cols)}</div></div>
</div>{ad()}</div>'''
    return section(inner, "pc--4")


CSS4 = '''
/* ===== Opción 4 · Cinta de «día de partidos» =====
   El destacado va en un bloque azul de marca (#294D6E plano, texto blanco). A su lado la fecha completa
   como cinta de días: jue 12, vie 13, sáb 14 en columnas; cada partido lleva al bloque azul. */
.pc--4 { display: block; }
.p4-wrap { display: grid; gap: var(--space-3); }
.p4 { display: grid; gap: var(--space-3); min-width: 0; }
.p4-feat { display: flex; flex-direction: column; min-width: 0; padding: var(--space-3) var(--space-3) var(--space-1); background: var(--brand-600); color: var(--white); }
.p4-slides { display: grid; flex: 1; }
.p4-slide { grid-area: 1 / 1; display: flex; flex-direction: column; align-items: center; gap: var(--space-2); text-align: center; }
.p4-top { display: flex; justify-content: space-between; width: 100%; font-size: var(--fs-meta); color: rgba(255,255,255,.88); }
.p4-state { padding: 1px 10px; border: 1px solid rgba(255,255,255,.6); border-radius: var(--radius-round); color: var(--white); font-weight: var(--fw-medium); }
.p4-match { display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); align-items: start; gap: var(--space-1); width: 100%; margin-top: var(--space-1); }
.p4-team { display: grid; justify-items: center; gap: 10px; min-width: 0; }
.p4-disc { display: grid; place-items: center; width: 80px; height: 80px; border-radius: 50%; background: var(--white); }
.p4-crest { width: 52px; height: 52px; object-fit: contain; }
.p4-name { font-size: 1.125rem; font-weight: var(--fw-medium); line-height: 1.15; }
.p4-score { font-size: clamp(3rem, 2.4rem + 2vw, 4.25rem); line-height: 1; font-weight: var(--fw-regular); letter-spacing: -.03em; font-variant-numeric: var(--numeric); white-space: nowrap; }
.p4-score { padding-top: 10px; }
.p4-score > span[aria-hidden] { display: inline-flex; align-items: center; }
.p4-sep { display: inline-block; width: .3em; height: 2px; margin-inline: .2em; background: rgba(255,255,255,.7); }
.p4-when { font-size: var(--fs-meta); color: rgba(255,255,255,.88); font-variant-numeric: var(--numeric); }
.p4-cta { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); padding-inline: var(--space-2); border: 1px solid rgba(255,255,255,.7); border-radius: var(--radius-ctrl); color: var(--white); font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; }
.p4-cta:hover { background: var(--brand-700); }
.p4-cta:focus-visible { outline: 2px solid var(--white); outline-offset: 2px; }
.p4-bar { margin-top: var(--space-2); border-top: 1px solid rgba(255,255,255,.3); }
.p4-bar .pc-source { color: rgba(255,255,255,.88); }
.p4-days { display: flex; flex-direction: column; min-width: 0; }
.p4-days__head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 var(--space-2); }
.p4-days__t { font-size: var(--fs-body); font-weight: var(--fw-medium); color: var(--gray-900); }
.p4-days__s { display: block; font-size: var(--fs-label); font-weight: var(--fw-regular); color: var(--gray-600); }
.p4-days__head .pc-all { margin-left: 0; }
/* La cinta: una banda continua brand-50 recorre las cabeceras de los tres días */
.p4-cinta { display: grid; grid-template-columns: 1fr 1fr 2fr; margin-top: var(--space-1); min-width: 0; }
.p4-day { min-width: 0; border-left: 1px solid var(--gray-200); }
.p4-day:first-child { border-left: 0; }
.p4-day__h { display: flex; align-items: center; gap: 8px; height: 52px; padding-inline: 10px; background: var(--brand-50); font-weight: var(--fw-regular); }
.p4-day:first-child .p4-day__h { border-left: 4px solid var(--brand-600); }
.p4-day__n { font-size: 2rem; line-height: 1; letter-spacing: -.02em; color: var(--brand-600); font-variant-numeric: var(--numeric); }
.p4-day__d { display: grid; font-size: var(--fs-meta); line-height: 1.2; color: var(--gray-900); }
.p4-day__c { font-size: var(--fs-label); color: var(--gray-600); }
.p4-day__list { display: grid; margin: 0; padding: 4px; list-style: none; gap: 2px; }
.p4-day--wide .p4-day__list { grid-template-columns: 1fr 1fr; }
.p4-fx { display: grid; align-content: center; gap: 4px; width: 100%; min-height: 60px; padding: 6px 8px; border: 1px solid transparent; border-radius: var(--radius-ctrl); background: var(--white); color: var(--gray-700); font: inherit; cursor: pointer; text-align: left; }
.p4-fx:hover { border-color: var(--gray-200); }
.p4-fx[aria-current="true"] { background: var(--brand-600); color: var(--white); }
.p4-fx[aria-current="true"] .p4-fx__r.is-win { color: var(--white); }
.p4-fx[aria-current="true"] .p4-fx__c { background: var(--white); border-radius: 50%; padding: 1px; }
.p4-fx:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 1px; }
.p4-fx__r { display: grid; grid-template-columns: 20px 1fr auto; align-items: center; gap: 8px; font-size: var(--fs-meta); line-height: 1.2; font-variant-numeric: var(--numeric); }
.p4-fx__r.is-win { color: var(--gray-900); font-weight: var(--fw-medium); }
.p4-fx__c { width: 20px; height: 20px; object-fit: contain; }
.p4-fx__n { letter-spacing: .02em; }
.p4-fx.is-junior:not([aria-current="true"]) { border-color: var(--brand-100); }
@media (min-width: 768px) { .p4 { grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.15fr); } }
@media (min-width: 1024px) { .p4-wrap { grid-template-columns: minmax(0, 1fr) var(--sponsor-w); align-items: start; } .pc .p4 { min-height: 424px; } }
@media (max-width: 767px) {
  .p4-feat { padding: var(--space-2) var(--space-2) var(--space-1); }
  .p4-disc { width: 72px; height: 72px; } .p4-crest { width: 48px; height: 48px; }
  .p4-name { font-size: var(--fs-body); }
  .p4-cinta { display: flex; overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none; }
  .p4-cinta::-webkit-scrollbar { display: none; }
  .p4-day { flex: 0 0 132px; scroll-snap-align: start; }
  .p4-day--wide { flex-basis: 264px; }
}
'''

COMMON = '''
/* ===== Común a las opciones del banner de partidos ===== */
.pc { --sponsor-w: 322px; display: grid; gap: var(--space-3); }
.pc .match-center__banner { height: auto; min-height: 0; padding: 0; background: var(--white); color: var(--gray-900); border: 0; box-shadow: none; }
.pc [data-slide].is-entering { animation: fade-in var(--dur-slow) var(--ease-out); }
.pc-bar { display: flex; flex-wrap: wrap; align-items: center; gap: 4px var(--space-1); margin-top: var(--space-1); padding-block: var(--space-1); border-top: 1px solid var(--gray-200); }
.pc-btn { border-color: var(--gray-300, #C5CED7); background: var(--white); color: var(--gray-900); }
.pc-btn:hover { background: var(--gray-50); }
.pc-btn:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 2px; }
.pc-btn--blue { border-color: rgba(255,255,255,.6); background: transparent; color: var(--white); }
.pc-btn--blue:hover { background: var(--brand-700); }
.pc-btn--blue:focus-visible { outline-color: var(--white); }
.pc-source { margin-left: auto; font-size: var(--fs-label); color: var(--gray-600); }
.pc-all { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); margin-left: var(--space-2); color: var(--brand-600); font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; }
.pc-all:hover { text-decoration: underline; text-underline-offset: 3px; }
.pc-all:focus-visible, .pc a:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 2px; }
.pc .dots__mark { background: var(--gray-400); }
.pc .dots__btn[aria-current="true"] .dots__mark { background: var(--brand-600); }
.pc .dots__btn:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: -6px; }
/* Publicidad: 322 × 424 a la derecha en escritorio; 320 × 100 debajo en móvil */
.pc-ad { width: 100%; max-width: 320px; margin-inline: auto; }
.pc-ad__label { display: flex; align-items: center; height: 24px; font-size: var(--fs-label); color: var(--gray-600); }
.pc-ad__frame { display: grid; place-items: center; height: 100px; background: var(--gray-50); border: 1px dashed var(--gray-400); color: var(--gray-700); text-decoration: none; }
.pc-ad__frame:hover { border-style: solid; }
.pc-ad__ph { display: flex; flex-wrap: wrap; justify-content: center; gap: 0 8px; font-size: var(--fs-meta); text-align: center; }
.pc-ad__size { font-variant-numeric: var(--numeric); color: var(--gray-600); }
.pc-ad__size--lg { display: none; }
.pc-ad__cta { flex-basis: 100%; color: var(--brand-600); font-size: var(--fs-label); text-decoration: underline; }
@media (min-width: 1024px) {
  .pc--1 { grid-template-columns: minmax(0, 1fr) var(--sponsor-w); align-items: start; }
  .pc-ad { max-width: none; margin: 0; }
  .pc-ad__frame { height: 400px; }
  .pc-ad__size--lg { display: inline; } .pc-ad__size--sm { display: none; }
}
@media (max-width: 599px) {
  .pc-bar .pc-source { order: 5; margin-left: 0; }
  .pc-bar .pc-all { order: 6; margin-left: auto; }
}
'''

OPTS = {
    1: ("Banner de partidos, opción 1: marcador de estadio", opt1, CSS1),
    2: ("Banner de partidos, opción 2: boleta gigante", opt2, CSS2),
    3: ("Banner de partidos, opción 3: destacado y resultados", opt3, CSS3),
    4: ("Banner de partidos, opción 4: cinta de día de partidos", opt4, CSS4),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


start = SRC.index('<section class="match-center"')
end = SRC.index("</section>", start) + len("</section>")
for n, (title, fn, css) in OPTS.items():
    page = SRC[:start] + fn() + SRC[end:]
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{title} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{COMMON}{css}  </style>\n</head>", 1)
    (OUT / f"partidos-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
