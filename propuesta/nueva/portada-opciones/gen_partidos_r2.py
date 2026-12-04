#!/usr/bin/env python3
"""Ronda 2 del banner de partidos (M3): html/nueva/opciones/partidos-5..8.html.
Rol nuevo de la sección: «El partido de Junior» como pieza editorial (no repite los 10 resultados de la
tira del hero). Composiciones estáticas: no usan el carrusel de main.js §5. La 6 añade un JS mínimo
inline (IntersectionObserver para animar la pista una vez, respetando prefers-reduced-motion).
Uso: python3 propuesta/nueva/portada-opciones/gen_partidos_r2.py (vuelve a correr tras reconstruir el Home)."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ROOT = BASE / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"
D = json.loads((BASE / "nueva" / "data-datafactory.json").read_text(encoding="utf-8"))

NOM = {"nacional": "Nacional", "america": "América", "cali": "Cali", "bucaramanga": "Bucaramanga",
       "santa-fe": "Santa Fe", "medellin": "Medellín", "millonarios": "Millonarios", "once-caldas": "Once Caldas",
       "junior": "Junior", "pasto": "Pasto"}
TABLA = D["tabla"]
T = {r["equipo"]: r for r in TABLA}
JR = T["junior"]
OCHO = [r for r in TABLA if r["pos"] == 8][0]


def res_fecha(eq):
    """Resultado del equipo en la Fecha 19: ('G'|'E'|'P', puntos, goles a favor, en contra)."""
    for p in D["partidos"]:
        if eq in (p["local"], p["visitante"]):
            gf, gc = (p["gl"], p["gv"]) if p["local"] == eq else (p["gv"], p["gl"])
            r = "G" if gf > gc else ("E" if gf == gc else "P")
            return r, {"G": 3, "E": 1, "P": 0}[r], gf, gc
    return None


JR_R = res_fecha("junior")            # ('G', 3, 1, 0)
OC_R = res_fecha(OCHO["equipo"])      # ('E', 1, 1, 1)
JR_ANTES = JR["pts"] - JR_R[1]        # 19
OC_ANTES = OCHO["pts"] - OC_R[1]      # 27
GAP_ANTES = OC_ANTES - JR_ANTES       # 8
GAP = OCHO["pts"] - JR["pts"]         # 6
DG_ANTES = JR["dg"] - (JR_R[2] - JR_R[3])  # -2
FECHA = D["torneo"]["fecha"]


def sg(n):
    return f"+{n}" if n > 0 else str(n)


def crest(slug, cls, size=120):
    return f'<img class="{cls}" src="assets/img/escudo-{slug}.webp" alt="" width="{size}" height="{size}" loading="lazy" decoding="async">'


def ico(name, cls="icon icon--sm"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def sticker(slug, cls=""):
    return f'<span class="rx-sticker {cls}" aria-hidden="true">{crest(slug, "rx-sticker__img")}</span>'


CRONICA = f'<a class="rx-btn" href="partido.html">Ver la crónica{ico("caret-right")}<span class="visually-hidden">: Pasto 0, Junior 1</span></a>'
TODOS = f'<a class="rx-link" href="datos.html#hoy">Todos los partidos de la fecha{ico("caret-right")}</a>'
TABLA_L = f'<a class="rx-link" href="datos.html#posiciones">Tabla completa{ico("caret-right")}</a>'
SR_SCORE = '<span class="visually-hidden">Pasto 0, Junior 1</span>'


def sponsor(cls="", lead="Tu marca, al lado del partido de Junior", label="Publicidad"):
    return f'''<aside class="rx-sp {cls}" aria-label="Publicidad de la sección" data-slot="banner">
  <p class="rx-sp__label">{label}</p>
  <a class="rx-sp__frame" href="contacto.html#publicidad">
    <span class="rx-sp__lead">{lead}</span>
    <span class="rx-sp__size"><span class="rx-sp__lg">322 × 424</span><span class="rx-sp__sm">320 × 100</span></span>
    <span class="rx-sp__cta">Cómo anunciar aquí{ico("caret-right")}</span>
  </a>
</aside>'''


# ============================================================================ 5 · Póster editorial
def opt5():
    return f'''<section class="rx rx5" aria-labelledby="rx5-t">
  <div class="rx5-poster">
    <div class="rx5-photo" aria-hidden="true">
      <img src="assets/img/junior-bicampeon.webp" alt="" width="1080" height="1080" loading="lazy" decoding="async">
      {sticker("junior", "rx5-st-jr")}
      {sticker("pasto", "rx5-st-pa")}
      <span class="rx-tape rx5-tape"></span>
    </div>
    <div class="rx5-panel">
      <p class="rx-tag rx5-tag">El partido de Junior</p>
      <h2 class="rx5-title" id="rx5-t">Junior ganó en Pasto y <span class="rx-strip rx-strip--paper">se acerca</span> a los ocho</h2>
      <p class="rx5-score">{SR_SCORE}<span class="rx5-score__t" aria-hidden="true">Pasto</span><span class="rx5-score__n" aria-hidden="true">0</span><span class="rx5-score__sep" aria-hidden="true"></span><span class="rx5-score__n is-win" aria-hidden="true">1</span><span class="rx5-score__t" aria-hidden="true">Junior</span></p>
      <p class="rx5-meta">Liga BetPlay · Fecha {FECHA} · jue 12 nov, 8:00 p. m.</p>
      <ul class="rx5-facts" role="list">
        <li><span class="rx5-facts__n">{JR["pos"]}.º</span><span class="rx5-facts__l">en la tabla</span></li>
        <li><span class="rx5-facts__n">{JR["pts"]}</span><span class="rx5-facts__l">puntos</span></li>
        <li><span class="rx5-facts__n">{GAP}</span><span class="rx5-facts__l">pts del 8.º</span></li>
      </ul>
      <div class="rx5-actions">{CRONICA}{TODOS}</div>
    </div>
  </div>
  {sponsor("rx5-sp")}
</section>'''


CSS5 = '''
/* ===== 5 · Póster editorial =====
   Foto en duotono plano de marca (gris a brand-700, sin trama) + bloque azul liso con el titular de afiche
   en Inter 500 y la tira de papel que tapa «se acerca». Pegatinas circulares con los escudos reales. */
.rx5-poster { display: grid; min-width: 0; background: var(--brand-600); color: var(--white); }
.rx5-photo { position: relative; min-height: 260px; background: var(--brand-700); overflow: visible; }
.rx5-photo > img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 30%;
  filter: grayscale(1) contrast(1.15) brightness(1.08); mix-blend-mode: luminosity; }
.rx5-st-jr { position: absolute; right: 18px; bottom: -36px; --st: 120px; rotate: 6deg; z-index: 2; }
.rx5-st-pa { position: absolute; right: 128px; bottom: -14px; --st: 76px; rotate: -8deg; z-index: 1; }
.rx5-tape { position: absolute; right: 44px; bottom: 58px; width: 88px; rotate: 32deg; z-index: 3; }
.rx5-panel { position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); padding: var(--space-5) var(--space-3) var(--space-3); }
.rx5-tag { position: absolute; top: -14px; left: var(--space-3); }
.rx5-title { max-width: 15ch; font-size: clamp(2rem, 1.3rem + 2.6vw, 3.25rem); line-height: 1.02; letter-spacing: -.035em; font-weight: var(--fw-medium); text-wrap: balance; }
.rx5-score { display: flex; align-items: center; gap: 12px; margin-top: var(--space-1); font-variant-numeric: var(--numeric); }
.rx5-score__t { font-size: var(--fs-body); color: rgba(255,255,255,.88); }
.rx5-score__n { font-size: 3.5rem; line-height: .9; letter-spacing: -.03em; color: rgba(255,255,255,.72); }
.rx5-score__n.is-win { color: var(--white); }
.rx5-score__sep { width: 18px; height: 2px; background: rgba(255,255,255,.6); }
.rx5-meta { font-size: var(--fs-meta); color: rgba(255,255,255,.85); font-variant-numeric: var(--numeric); }
.rx5-facts { display: flex; flex-wrap: nowrap; gap: 0; margin: 0; padding: 0; list-style: none; border-top: 1px solid rgba(255,255,255,.35); width: 100%; }
.rx5-facts li { display: grid; gap: 2px; padding: 12px var(--space-2) 0 0; margin-right: var(--space-2); min-width: 0; }
.rx5-facts li + li { padding-left: var(--space-2); border-left: 1px solid rgba(255,255,255,.35); }
.rx5-facts__n { font-size: 2rem; line-height: 1; letter-spacing: -.02em; font-variant-numeric: var(--numeric); }
.rx5-facts__l { font-size: var(--fs-meta); color: rgba(255,255,255,.85); }
.rx5-actions { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-1) var(--space-3); margin-top: auto; padding-top: var(--space-1); }
.rx5 .rx-btn { background: var(--white); color: var(--brand-600); }
.rx5 .rx-btn:hover { background: var(--brand-50); }
.rx5 .rx-link { color: var(--white); }
.rx5 .rx-link:focus-visible, .rx5 .rx-btn:focus-visible { outline-color: var(--white); }
.rx5-sp .rx-sp__frame { border-top: 6px solid var(--brand-600); }
@media (min-width: 1024px) {
  .rx5-poster { grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr); min-height: 460px; }
  .rx5-photo { order: 2; min-height: 0; }
  .rx5-panel { padding: 72px var(--space-4) var(--space-3); gap: 14px; }
  .rx5-tag { top: var(--space-3); left: var(--space-4); }
  .rx5-st-jr { --st: 168px; right: auto; left: -60px; bottom: 36px; }
  .rx5-st-pa { --st: 92px; right: auto; left: 70px; bottom: 6px; }
  .rx5-tape { right: auto; left: -18px; bottom: 182px; }
  .rx5-panel { padding-right: 88px; }
}
@media (max-width: 1023px) {
  .rx5-photo { aspect-ratio: 16 / 10; min-height: 0; }
  .rx5-panel { padding-top: var(--space-6); }
  .rx5-tag { top: var(--space-2); }
}
'''


# ============================================================================ 6 · La carrera (tabla viva)
def opt6():
    lo, mx = 18, 42
    X = lambda v: (v - lo) / (mx - lo) * 100
    # carriles: cada escudo sube por un «palo» hasta el primer carril libre (separación mínima de 3 puntos)
    lanes, marks = [], []
    for r in sorted(TABLA, key=lambda r: (r["pts"], -r["pos"])):
        lane = next((i for i, last in enumerate(lanes) if r["pts"] - last >= 3), len(lanes))
        if lane == len(lanes):
            lanes.append(r["pts"])
        else:
            lanes[lane] = r["pts"]
        jr = r["equipo"] == "junior"
        res = dict(G="ganó", E="empató", P="perdió")[res_fecha(r["equipo"])[0]]
        marks.append(
            f'<li class="rx6-mark{" is-jr" if jr else ""}" style="--x:{X(r["pts"]):.2f}%; --lane:{lane}">'
            f'<span class="rx6-team" aria-hidden="true">{crest(r["equipo"], "rx6-team__c", 48)}<span class="rx6-team__pos">{r["pos"]}.º</span></span>'
            + (f'<span class="rx6-mark__pts" aria-hidden="true">{r["pts"]} pts</span>' if jr else "")
            + f'<span class="visually-hidden">{r["pos"]}.º {NOM[r["equipo"]]}, {r["pts"]} puntos, diferencia de gol {sg(r["dg"])}; en la Fecha {FECHA} {res}.</span></li>')
    ticks = "".join(f'<span class="rx6-tick" style="--x:{X(v):.2f}%">{v}</span>' for v in (20, 25, 30, 35, 40))
    return f'''<section class="rx rx6" aria-labelledby="rx6-t">
  <div class="rx6-board" data-rx6>
    <header class="rx6-head">
      <p class="rx-tag">La carrera por los ocho</p>
      <h2 class="rx6-title" id="rx6-t"><span class="rx6-num">{GAP}</span><span class="rx6-title__t">puntos separan a Junior<br>de la clasificación</span></h2>
      <p class="rx6-dek">Ganó 1-0 en Pasto y {NOM[OCHO["equipo"]]}, octavo, empató: la distancia bajó de {GAP_ANTES} a {GAP}. Así quedan los ocho de arriba y Junior en la pista de puntos tras la Fecha {FECHA}.</p>
      <div class="rx6-actions">{CRONICA}{TABLA_L}{TODOS}</div>
    </header>
    <div class="rx6-track" role="group" aria-label="Puntos tras la Fecha {FECHA}: los ocho primeros y Junior">
      <div class="rx6-axis" aria-hidden="true">{ticks}</div>
      <div class="rx6-zone" style="--x:{X(OCHO["pts"]):.2f}%" aria-hidden="true"><span>Zona de clasificación</span></div>
      <div class="rx6-gap" style="--a:{X(JR["pts"]):.2f}%; --b:{X(OCHO["pts"]):.2f}%" aria-hidden="true"><span>{GAP} pts</span></div>
      <ol class="rx6-marks" role="list">{"".join(marks)}</ol>
    </div>
  </div>
  {sponsor("rx6-sp", "Presenta la carrera por los ocho", "Patrocina esta sección")}
</section>'''


CSS6 = '''
/* ===== 6 · La carrera por los ocho (tabla viva) =====
   No es otra tabla (ya hay una en la columna lateral): es una pista de puntos donde cada escudo real se
   pega en su puntaje. Los ocho se amontonan entre 28 y 40; Junior queda solo en 22. Un numeral de afiche
   (Archivo condensado 800) dice la única cifra que importa: 6. */
.rx6-board { display: grid; gap: var(--space-4); min-width: 0; padding-top: var(--space-3); border-top: 2px solid var(--gray-900); }
.rx6-head { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); }
.rx6-title { display: flex; align-items: flex-end; gap: var(--space-2); font-weight: var(--fw-medium); }
.rx6-num { font-family: var(--font-display); font-weight: 800; font-stretch: 75%; font-size: clamp(7rem, 4rem + 9vw, 11rem); line-height: .78; letter-spacing: -.04em; color: var(--brand-600); font-variant-numeric: var(--numeric); }
.rx6-title__t { padding-bottom: 6px; font-size: clamp(1.375rem, 1.1rem + 1vw, 1.875rem); line-height: 1.08; letter-spacing: -.02em; color: var(--gray-900); }
.rx6-dek { max-width: 46ch; font-size: var(--fs-body); line-height: 1.5; color: var(--gray-700); }
.rx6-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 0 var(--space-3); }
.rx6-track { position: relative; min-width: 0; height: 330px; margin-inline: 8px 30px; }
.rx6-axis { position: absolute; left: 0; right: 0; bottom: 0; height: 28px; border-top: 2px solid var(--gray-900); }
.rx6-tick { position: absolute; left: var(--x); top: 6px; translate: -50% 0; font-size: var(--fs-label); color: var(--gray-600); font-variant-numeric: var(--numeric); }
.rx6-tick::before { content: ""; position: absolute; left: 50%; top: -12px; width: 1px; height: 8px; background: var(--gray-900); }
.rx6-zone { position: absolute; top: 0; bottom: 28px; left: var(--x); right: 0; background: var(--brand-50); border-left: 2px dashed var(--brand-600); }
.rx6-zone span { position: absolute; top: 8px; left: 10px; font-size: var(--fs-label); color: var(--brand-600); font-weight: var(--fw-medium); white-space: nowrap; }
.rx6-gap { position: absolute; bottom: 36px; left: var(--a); width: calc(var(--b) - var(--a)); height: 2px; background: var(--brand-600); }
.rx6-gap::before, .rx6-gap::after { content: ""; position: absolute; top: -5px; width: 2px; height: 12px; background: var(--brand-600); }
.rx6-gap::before { left: 0; } .rx6-gap::after { right: 0; }
.rx6-gap span { position: absolute; left: 50%; bottom: 8px; translate: -50% 0; padding: 2px 8px; background: var(--brand-600); color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); white-space: nowrap; rotate: -2deg; }
.rx6-marks { position: absolute; inset: 0 0 28px; margin: 0; padding: 0; list-style: none; }
.rx6-mark { --lane-h: 64px; position: absolute; left: var(--x); bottom: 0; translate: -50% 0; display: flex; flex-direction: column; align-items: center; }
.rx6-mark::after { content: ""; width: 2px; height: calc(10px + var(--lane) * var(--lane-h)); background: var(--gray-400); }
.rx6-mark.is-jr::after { background: var(--brand-600); width: 3px; }
.rx6-mark__pts { position: absolute; left: calc(100% + 6px); top: 26px; font-size: var(--fs-meta); font-weight: var(--fw-medium); color: var(--brand-600); white-space: nowrap; font-variant-numeric: var(--numeric); }
.rx6-team { position: relative; display: grid; place-items: center; width: 56px; height: 56px; border-radius: 50%; background: var(--white); border: 1px solid var(--gray-200); }
.rx6-team__c { width: 38px; height: 38px; object-fit: contain; }
.rx6-team__pos { position: absolute; right: -8px; top: -6px; min-width: 24px; padding: 1px 4px; border-radius: var(--radius-round); background: var(--gray-900); color: var(--white); font-size: 0.6875rem; line-height: 1.4; text-align: center; font-variant-numeric: var(--numeric); }
.rx6-mark.is-jr .rx6-team { width: 84px; height: 84px; border: 3px solid var(--brand-600); }
.rx6-mark.is-jr .rx6-team__c { width: 58px; height: 58px; }
.rx6-mark.is-jr .rx6-team__pos { background: var(--brand-600); font-size: var(--fs-label); }
.rx6-mark:nth-child(odd) .rx6-team { rotate: -3deg; } .rx6-mark:nth-child(even) .rx6-team { rotate: 3deg; }
@media (prefers-reduced-motion: no-preference) {
  .rx6-board.is-armed .rx6-mark { opacity: 0; translate: -50% -14px; transition: opacity .5s var(--ease-out), translate .5s var(--ease-out); transition-delay: calc(var(--i, 0) * 60ms); }
  .rx6-board.is-in .rx6-mark { opacity: 1; translate: -50% 0; }
}
@media (min-width: 1024px) {
  .rx6-board { gap: var(--space-3); min-height: 424px; }
  .rx6-head { display: grid; grid-template-columns: auto minmax(0, 1fr); align-items: end; gap: var(--space-2) var(--space-5); }
  .rx6-head .rx-tag { grid-column: 1 / -1; justify-self: start; }
  .rx6-head .rx6-dek, .rx6-head .rx6-actions { grid-column: 2; }
  .rx6-title { grid-row: 2 / span 2; }
}
@media (max-width: 1023px) {
  .rx6-track { height: 300px; }
}
@media (max-width: 599px) {
  .rx6-mark { --lane-h: 50px; }
  .rx6-team { width: 40px; height: 40px; } .rx6-team__c { width: 28px; height: 28px; }
  .rx6-mark.is-jr .rx6-team { width: 60px; height: 60px; } .rx6-mark.is-jr .rx6-team__c { width: 42px; height: 42px; }
  .rx6-team__pos { right: -10px; top: -8px; font-size: 0.625rem; min-width: 20px; }
  .rx6-zone span { left: 6px; }
  .rx6-gap { bottom: 112px; }
  .rx6-gap::before, .rx6-gap::after { top: 0; height: 14px; }
}
'''

JS6 = '''<script>
/* 6 · La carrera: las pegatinas caen en su puntaje una sola vez al entrar en pantalla.
   Sin JS (o con movimiento reducido) se ven quietas desde el principio. */
(function () {
  var b = document.querySelector('[data-rx6]');
  if (!b || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  Array.prototype.forEach.call(b.querySelectorAll('.rx6-mark'), function (m, i) { m.style.setProperty('--i', i); });
  b.classList.add('is-armed');
  var io = new IntersectionObserver(function (es) {
    if (es[0].isIntersecting) { b.classList.add('is-in'); io.disconnect(); }
  }, { threshold: 0.35 });
  io.observe(b);
})();
</script>'''


# ============================================================================ 7 · Antes y después
def opt7():
    def col(cls, titulo, pts, gap, dg, extra):
        return f'''<div class="rx7-col {cls}">
      <p class="rx7-col__h">{titulo}</p>
      <dl class="rx7-dl">
        <div class="rx7-row rx7-row--big"><dt>Puntos</dt><dd>{pts}</dd></div>
        <div class="rx7-row"><dt>Distancia al 8.º</dt><dd>{gap}</dd></div>
        <div class="rx7-row"><dt>Diferencia de gol</dt><dd>{dg}</dd></div>
      </dl>{extra}
    </div>'''
    antes = col("rx7-col--antes", "Antes de la Fecha 19", JR_ANTES, GAP_ANTES, sg(DG_ANTES), "")
    despues = col("rx7-col--despues", "Después", JR["pts"], GAP, sg(JR["dg"]),
                  f'<p class="rx7-pos"><span class="rx7-pos__n">{JR["pos"]}.º</span> en la tabla</p>')
    return f'''<section class="rx rx7" aria-labelledby="rx7-t">
  <div class="rx7-piece">
    <div class="rx7-match">
      <p class="rx-tag">El partido de Junior</p>
      <h2 class="rx7-title" id="rx7-t">Un 1-0 en Pasto que le <span class="rx-strip">quitó dos puntos</span> a la distancia</h2>
      <div class="rx7-vs" aria-hidden="true">
        {sticker("pasto", "rx7-st rx7-st--pa")}
        <span class="rx7-vs__score"><span class="rx7-vs__n">0</span><span class="rx7-vs__sep"></span><span class="rx7-vs__n is-win">1</span></span>
        {sticker("junior", "rx7-st rx7-st--jr")}
      </div>
      <p class="visually-hidden">Resultado: Pasto 0, Junior 1.</p>
      <p class="rx7-meta">Jue 12 nov, 8:00 p. m. · Liga BetPlay, Fecha {FECHA}. {NOM[OCHO["equipo"]]}, octavo, empató 1-1 con Nacional.</p>
      <div class="rx7-actions">{CRONICA}{TODOS}</div>
    </div>
    <div class="rx7-ba" role="group" aria-label="Junior antes y después de la Fecha {FECHA}">
      {antes}
      <div class="rx7-arrow" aria-hidden="true">{ico("arrow-right", "icon")}</div>
      {despues}
    </div>
  </div>
  {sponsor("rx7-sp")}
</section>'''


CSS7 = '''
/* ===== 7 · Antes y después =====
   El partido arriba (escudos como pegatinas, marcador en Inter regular) y debajo lo que cambió para Junior:
   la columna «antes» en papel blanco con filete, la «después» en bloque azul plano. Todo derivado de los
   datos: 22 − 3 = 19 pts antes; Once Caldas 28 − 1 = 27; distancia 8 → 6; DG −1 − 1 = −2. */
.rx7-piece { display: grid; gap: var(--space-4); min-width: 0; padding-top: var(--space-3); border-top: 2px solid var(--gray-900); }
.rx7-match { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); min-width: 0; }
.rx7-title { max-width: 18ch; font-size: clamp(1.875rem, 1.2rem + 2.2vw, 2.875rem); line-height: 1.04; letter-spacing: -.035em; font-weight: var(--fw-medium); color: var(--gray-900); text-wrap: balance; }
.rx7-vs { display: flex; align-items: center; gap: var(--space-2); margin-block: var(--space-1); }
.rx7-st { --st: 104px; }
.rx7-st--pa { rotate: -6deg; --st: 88px; }
.rx7-st--jr { rotate: 5deg; }
.rx7-vs__score { display: inline-flex; align-items: center; gap: 12px; font-size: 4.5rem; line-height: 1; letter-spacing: -.03em; font-variant-numeric: var(--numeric); color: var(--gray-600); }
.rx7-vs__n.is-win { color: var(--gray-900); }
.rx7-vs__sep { width: 22px; height: 3px; background: var(--brand-600); }
.rx7-meta { max-width: 52ch; font-size: var(--fs-meta); line-height: 1.5; color: var(--gray-600); font-variant-numeric: var(--numeric); }
.rx7-actions { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-1) var(--space-3); }
.rx7-ba { display: grid; grid-template-columns: minmax(0, 1fr) 40px minmax(0, 1fr); align-items: stretch; min-width: 0; }
.rx7-col { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-3); }
.rx7-col--antes { border: 1px solid var(--gray-200); color: var(--gray-700); }
.rx7-col--despues { background: var(--brand-600); color: var(--white); }
.rx7-col__h { font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.rx7-dl { display: grid; gap: var(--space-2); margin: 0; }
.rx7-row { display: grid; gap: 2px; }
.rx7-row dt { font-size: var(--fs-label); opacity: .9; }
.rx7-row dd { margin: 0; font-size: 2rem; line-height: 1; letter-spacing: -.02em; font-variant-numeric: var(--numeric); }
.rx7-row--big dd { font-size: 4.5rem; letter-spacing: -.04em; }
.rx7-col--antes .rx7-row dd { color: var(--gray-600); }
.rx7-col--despues .rx7-row dt { color: rgba(255,255,255,.88); opacity: 1; }
.rx7-pos { margin-top: auto; padding-top: var(--space-2); border-top: 1px solid rgba(255,255,255,.35); font-size: var(--fs-meta); }
.rx7-pos__n { font-size: 1.5rem; }
.rx7-arrow { display: grid; place-items: center; color: var(--brand-600); }
@media (min-width: 1024px) {
  .rx7-piece { grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); align-items: start; }
  .rx7-ba { min-height: 400px; }
}
@media (max-width: 599px) {
  .rx7-st { --st: 72px; } .rx7-st--pa { --st: 60px; }
  .rx7-vs__score { font-size: 3.25rem; }
  .rx7-ba { grid-template-columns: minmax(0, 1fr) 24px minmax(0, 1fr); }
  .rx7-col { padding: var(--space-2); }
  .rx7-row--big dd { font-size: 3.25rem; }
  .rx7-row dd { font-size: 1.5rem; }
}
'''


# ============================================================================ 8 · Collage de la fecha
def opt8():
    return f'''<section class="rx rx8" aria-labelledby="rx8-t">
  <div class="rx8-wall">
    <p class="rx-tag rx8-tag">El partido de Junior</p>
    <h2 class="rx8-title" id="rx8-t">Tres puntos en Pasto y la distancia baja a <span class="rx-strip">seis</span></h2>
    <figure class="rx8-photo" aria-hidden="true">
      <img src="assets/img/junior-bicampeon.webp" alt="" width="1080" height="1080" loading="lazy" decoding="async">
      <span class="rx-tape rx8-tape1"></span>
    </figure>
    {sticker("junior", "rx8-st-jr")}
    <div class="rx8-ticket">
      <p class="rx8-ticket__top"><span class="rx8-ticket__state">Final</span><time datetime="2026-11-12T20:00:00-05:00">jue 12 nov, 8:00 p. m.</time></p>
      <p class="visually-hidden">Pasto 0, Junior 1.</p>
      <div class="rx8-ticket__rows" aria-hidden="true">
        <span class="rx8-ticket__row">{crest("pasto", "rx8-ticket__c", 40)}<span>Pasto</span><span class="rx8-ticket__g">0</span></span>
        <span class="rx8-ticket__row is-win">{crest("junior", "rx8-ticket__c", 40)}<span>Junior</span><span class="rx8-ticket__g">1</span></span>
      </div>
      <a class="rx8-ticket__cta" href="partido.html">Ver la crónica{ico("caret-right")}<span class="visually-hidden">: Pasto 0, Junior 1</span></a>
    </div>
    <div class="rx8-note">
      <span class="rx-tape rx8-tape2"></span>
      <p class="rx8-note__big"><span class="rx8-note__n">{JR["pos"]}.º</span><span class="rx8-note__l">con {JR["pts"]} puntos y DG {sg(JR["dg"])}</span></p>
      <p class="rx8-note__txt">El octavo, {NOM[OCHO["equipo"]]}, tiene {OCHO["pts"]}. Antes de la fecha eran {GAP_ANTES} de distancia; ahora son {GAP}.</p>
      <a class="rx-link" href="datos.html#posiciones">Ver la tabla{ico("caret-right")}</a>
    </div>
    <a class="rx8-all" href="datos.html#hoy"><span>Todos los partidos de la Fecha {FECHA}</span>{ico("arrow-right", "icon")}</a>
  </div>
  {sponsor("rx8-sp")}
</section>'''


CSS8 = '''
/* ===== 8 · Collage de la fecha =====
   El lenguaje del hero llevado a la sección: foto recortada con borde rasgado, cinta de papel, pegatina del
   escudo, boleta troquelada pequeña (no gigante), nota pegada con la cifra y un rótulo-enlace. Giros ≤ 3°.
   Retícula de 12 columnas con piezas solapadas (sin posiciones absolutas en móvil). */
.rx8-wall { position: relative; display: grid; gap: var(--space-3); min-width: 0; padding-top: var(--space-3); border-top: 2px solid var(--gray-900); }
.rx8-tag { justify-self: start; }
.rx8-title { max-width: 16ch; font-size: clamp(2rem, 1.3rem + 2.4vw, 3.25rem); line-height: 1.02; letter-spacing: -.035em; font-weight: var(--fw-medium); color: var(--gray-900); text-wrap: balance; }
.rx8-photo { position: relative; margin: 0; aspect-ratio: 4 / 3; rotate: -1.5deg; }
.rx8-photo img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 35%; clip-path: var(--cb-torn); }
.rx8-tape1 { position: absolute; top: -8px; left: 22%; width: 96px; rotate: -4deg; }
.rx8-st-jr { --st: 128px; rotate: 7deg; }
.rx8-ticket { position: relative; display: grid; gap: 10px; padding: 14px 20px 6px; background: var(--white); border: 1px solid var(--gray-200); border-inline: 0; rotate: 1.2deg;
  -webkit-mask: radial-gradient(circle 7px at 0 50%, #0000 98%, #000) left / 51% 100% no-repeat, radial-gradient(circle 7px at 100% 50%, #0000 98%, #000) right / 51% 100% no-repeat;
          mask: radial-gradient(circle 7px at 0 50%, #0000 98%, #000) left / 51% 100% no-repeat, radial-gradient(circle 7px at 100% 50%, #0000 98%, #000) right / 51% 100% no-repeat; }
.rx8-ticket::before { content: ""; position: absolute; left: 0; right: 0; top: 0; height: 5px; background: var(--brand-600); }
.rx8-ticket__top { display: flex; gap: 8px; font-size: var(--fs-meta); color: var(--gray-600); font-variant-numeric: var(--numeric); }
.rx8-ticket__state { color: var(--brand-600); font-weight: var(--fw-medium); }
.rx8-ticket__rows { display: grid; gap: 8px; }
.rx8-ticket__row { display: grid; grid-template-columns: 40px 1fr auto; align-items: center; gap: 12px; font-size: 1.25rem; color: var(--gray-700); }
.rx8-ticket__row.is-win { color: var(--gray-900); font-weight: var(--fw-medium); }
.rx8-ticket__c { width: 40px; height: 40px; object-fit: contain; }
.rx8-ticket__g { font-size: 2.25rem; line-height: 1; font-weight: var(--fw-regular); font-variant-numeric: var(--numeric); }
.rx8-ticket__row.is-win .rx8-ticket__g { color: var(--brand-600); }
.rx8-ticket__cta { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); border-top: 1px dashed var(--gray-200); color: var(--brand-600); font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; }
.rx8-ticket__cta:hover { text-decoration: underline; text-underline-offset: 3px; }
.rx8-note { position: relative; display: grid; gap: 10px; padding: 22px 22px 8px; background: var(--brand-50); rotate: -1deg; }
.rx8-tape2 { position: absolute; top: -10px; right: 24px; width: 80px; rotate: 5deg; }
.rx8-note__big { display: flex; align-items: baseline; flex-wrap: wrap; gap: 4px 12px; }
.rx8-note__n { font-size: 4rem; line-height: .9; letter-spacing: -.04em; color: var(--brand-600); font-variant-numeric: var(--numeric); }
.rx8-note__l { font-size: var(--fs-body); color: var(--gray-900); font-weight: var(--fw-medium); }
.rx8-note__txt { font-size: var(--fs-ui); line-height: 1.45; color: var(--gray-700); }
.rx8-all { display: inline-flex; align-items: center; justify-content: space-between; gap: var(--space-2); min-height: 56px; padding: 0 var(--space-3); background: var(--brand-600); color: var(--white); font-size: var(--fs-standfirst); font-weight: var(--fw-medium); text-decoration: none; rotate: -1deg;
  clip-path: polygon(0 6%, 22% 0, 51% 5%, 78% 0, 100% 4%, 99% 95%, 74% 100%, 48% 94%, 20% 100%, 1% 96%); }
.rx8-all:hover { background: var(--brand-700); }
.rx8-all:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 4px; }
@media (min-width: 1024px) {
  .rx8-wall { grid-template-columns: repeat(12, minmax(0, 1fr)); grid-template-rows: auto auto 1fr auto; column-gap: var(--space-3); row-gap: var(--space-2); min-height: 424px; }
  .rx8-tag { grid-column: 1 / span 5; grid-row: 1; }
  .rx8-title { grid-column: 1 / span 5; grid-row: 2; align-self: start; }
  .rx8-photo { grid-column: 6 / span 7; grid-row: 1 / span 3; aspect-ratio: auto; min-height: 360px; }
  .rx8-st-jr { grid-column: 11 / span 2; grid-row: 3; align-self: end; justify-self: end; margin: 0 -20px -40px 0; z-index: 3; }
  .rx8-ticket { grid-column: 1 / span 4; grid-row: 3 / span 2; align-self: start; margin-top: var(--space-2); z-index: 2; }
  .rx8-note { grid-column: 5 / span 4; grid-row: 3 / span 2; align-self: end; margin: 0 0 var(--space-2) 0; z-index: 2; }
  .rx8-all { grid-column: 9 / span 4; grid-row: 4; align-self: end; margin-top: var(--space-2); }
}
@media (max-width: 1023px) {
  .rx8-wall { grid-template-columns: minmax(0, 1fr) auto; }
  .rx8-tag, .rx8-title, .rx8-photo, .rx8-ticket, .rx8-note, .rx8-all { grid-column: 1 / -1; }
  .rx8-photo { grid-row: 3; }
  .rx8-st-jr { grid-row: 3; grid-column: 2; align-self: end; margin: 0 -4px -30px 0; --st: 96px; z-index: 2; }
  .rx8-ticket { margin-inline: 6px; }
}
'''

COMMON = '''
/* ===== Ronda 2 · común: «El partido de Junior» ===== */
.rx { display: grid; gap: var(--space-4); color: var(--gray-900); }
.rx :where(h2, p) { margin: 0; }
/* Etiqueta inclinada (pegatina azul del hero, en Inter 500 y sin mayúsculas) */
.rx-tag { display: inline-flex; align-items: center; padding: 6px 12px; background: var(--brand-600); color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.2; rotate: -3deg; }
.rx5 .rx-tag { background: var(--white); color: var(--brand-600); }
/* Tira que «tapa» una palabra, como «nadie» en el titular del hero */
.rx-strip { display: inline-block; padding: .02em .16em .06em; margin-inline: -.04em; background: var(--brand-600); color: var(--white); rotate: -2deg;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }
.rx-strip--paper { background: var(--white); color: var(--brand-600); }
/* Cinta de papel kraft: material, nunca lleva texto */
.rx-tape { display: block; height: 26px; background: var(--cb-tape); pointer-events: none; }
/* Pegatina circular con el escudo real (sin recolorear) */
.rx-sticker { --st: 96px; display: grid; place-items: center; width: var(--st); height: var(--st); border-radius: 50%; background: var(--white); border: 1px solid var(--gray-200); }
.rx-sticker__img { width: 68%; height: 68%; object-fit: contain; }
/* Acciones */
.rx-btn { display: inline-flex; align-items: center; gap: 6px; min-height: var(--touch-min); padding-inline: var(--space-3); border-radius: var(--radius-ctrl); background: var(--brand-600); color: var(--white); font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; }
.rx-btn:hover { background: var(--brand-700); }
.rx-link { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); color: var(--brand-600); font-size: var(--fs-ui); font-weight: var(--fw-medium); text-decoration: none; }
.rx-link:hover { text-decoration: underline; text-underline-offset: 3px; }
.rx a:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }
/* Patrocinio: pieza diseñada (no un hueco gris). 322 × 424 en escritorio; 320 × 100 debajo en móvil */
.rx-sp { width: 100%; max-width: 320px; margin-inline: auto; }
.rx-sp__label { display: flex; align-items: center; height: 24px; font-size: var(--fs-label); color: var(--gray-600); }
.rx-sp__frame { display: grid; align-content: center; justify-items: start; gap: 4px 12px; height: 100px; padding: 12px 16px; background: var(--brand-50); border: 1px solid var(--brand-100); color: var(--gray-900); text-decoration: none; grid-template-columns: 1fr auto; }
.rx-sp__lead { grid-column: 1 / -1; font-size: var(--fs-ui); line-height: 1.25; font-weight: var(--fw-medium); letter-spacing: -.01em; }
.rx-sp__size { font-size: var(--fs-label); color: var(--gray-600); font-variant-numeric: var(--numeric); }
.rx-sp__lg { display: none; }
.rx-sp__cta { display: inline-flex; align-items: center; gap: 2px; font-size: var(--fs-label); color: var(--brand-600); text-decoration: underline; text-underline-offset: 2px; }
.rx-sp__frame:hover { border-color: var(--brand-300); }
@media (min-width: 1024px) {
  .rx { grid-template-columns: minmax(0, 1fr) 322px; align-items: start; gap: var(--space-4); }
  .rx-sp { max-width: none; margin: 0; }
  .rx-sp__frame { height: 424px; padding: var(--space-4) var(--space-3); grid-template-columns: 1fr; align-content: end; gap: var(--space-2); }
  .rx-sp__lead { font-size: 1.75rem; line-height: 1.08; letter-spacing: -.025em; font-weight: var(--fw-regular); }
  .rx-sp__lg { display: inline; } .rx-sp__sm { display: none; }
  .rx-sp__cta { font-size: var(--fs-meta); }
}
'''

OPTS = {
    5: ("El partido de Junior, opción 5: póster editorial", opt5, CSS5, ""),
    6: ("El partido de Junior, opción 6: la carrera por los ocho", opt6, CSS6, JS6),
    7: ("El partido de Junior, opción 7: antes y después", opt7, CSS7, ""),
    8: ("El partido de Junior, opción 8: collage de la fecha", opt8, CSS8, ""),
}


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


start = SRC.index('<section class="match-center"')
end = SRC.index("</section>", start) + len("</section>")
for n, (title, fn, css, js) in OPTS.items():
    page = SRC[:start] + fn() + SRC[end:]
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{title} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{COMMON}{css}  </style>\n</head>", 1)
    if js:
        page = page.replace("</body>", js + "\n</body>", 1)
    (OUT / f"partidos-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
