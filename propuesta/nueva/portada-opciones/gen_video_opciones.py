#!/usr/bin/env python3
"""Genera html/nueva/opciones/video-1..4.html: copia del Home construido con otro tratamiento del video
de la portada. Solo cambia el bloque <div class="cb__collage"> y añade un <style> propio.
Uso: python3 propuesta/nueva/portada-opciones/gen_video_opciones.py  (vuelve a correr tras reconstruir el Home)
Vista «al aire»: añadir ?envivo=si a la URL (lo resuelve main.js §7)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "html" / "nueva"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
OUT = ROOT / "opciones"

CHIP = '<span class="chip-media chip-media--tl hero-stage__chip" data-hero-chip>Último programa</span>'

POSTER = '''<a class="hero-stage__poster" href="video.html" data-hero-poster>
              <img class="media__img" src="assets/img/js-2.webp" alt="Juan Salvador Bárcena, de camiseta negra y gafas, pensativo con la mano en la barbilla, sentado ante el micrófono de Habla Deportes" width="1719" height="915" style="--focus: 60% 35%" fetchpriority="high" decoding="async">
              <span class="play play--lg"><svg class="icon" aria-hidden="true" focusable="false"><use href="#i-play-fill"></use></svg></span>
              <span class="visually-hidden">Ver el video</span>
            </a>'''

CONTROLS = '''<div class="hero-stage__controls" data-hero-controls hidden>
              <button class="hero-stage__sound" type="button" data-hero-sound aria-pressed="false">
                <span class="hero-stage__ico hero-stage__ico--off"><svg class="icon" aria-hidden="true" focusable="false"><use href="#i-speaker-x-fill"></use></svg></span>
                <span class="hero-stage__ico hero-stage__ico--on"><svg class="icon" aria-hidden="true" focusable="false"><use href="#i-speaker-high-fill"></use></svg></span>
                <span data-hero-sound-label>Activar sonido</span>
              </button>
              <button class="icon-btn icon-btn--on-dark hero-stage__pause" type="button" data-hero-pause aria-pressed="false">
                <svg class="icon icon-pause" aria-hidden="true" focusable="false"><use href="#i-pause-fill"></use></svg><svg class="icon icon-play" aria-hidden="true" focusable="false"><use href="#i-play-fill"></use></svg>
                <span class="visually-hidden" data-hero-pause-label>Pausar el video</span>
              </button>
            </div>'''


def frame(chip_inside=True):
    return ('<div class="hero-stage__frame media" data-hero-frame>\n            ' + POSTER + '\n            '
            + (CHIP + '\n            ' if chip_inside else '') + CONTROLS + '\n          </div>')


def player(inner, extra_after_frame=""):
    return ('<div class="hero-stage__player" data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA">\n          '
            + extra_after_frame + inner + '\n        </div>')


WHEN = '<time class="vx-when" datetime="2026-11-06">Vie 6 nov · 1 h 58 min</time>'
SCHED = '<span class="vx-sched">En vivo de lunes a viernes, 10:00 a. m.</span>'

# Común a las cuatro: pesos 400/500, sin animación de «pegado», vista al aire, entrada suave.
COMMON = '''
/* ===== Común a las opciones de video ===== */
.cb__collage { padding-left: 0; min-width: 0; }
.hero-stage__chip { font-weight: var(--fw-medium); }
.hero-stage__sound { font-weight: var(--fw-medium); }
.vx-when { font-variant-numeric: var(--numeric); white-space: nowrap; }
[data-aire="si"] .vx-when { display: none; }
.vx-live-dot { display: none; }
@media (prefers-reduced-motion: no-preference) {
  .vx { animation: vx-in .45s var(--ease-out) .05s both; }
  @keyframes vx-in { from { opacity: 0; transform: translateY(8px); } }
}
@media (min-width: 1024px) { .cb__collage { padding-left: var(--space-3); } }
'''

OPTS = {}

# ---------------------------------------------------------------- 1 · Limpio
OPTS[1] = dict(
    title="Video de portada, opción 1: limpio",
    collage=f'''<div class="cb__collage">
      <figure class="vx v1">
        {player(frame(True))}
        <figcaption class="v1__cap">{WHEN}{SCHED}</figcaption>
      </figure>
    </div>''',
    css='''
/* ===== Opción 1 · Limpio: el video tal cual, sin marco ni giro; pie de una línea ===== */
.v1 { margin: 0; }
.v1 .hero-stage__frame { border-radius: 4px; }
.v1__cap { display: flex; justify-content: space-between; align-items: baseline; gap: var(--space-2);
  padding-top: 10px; font-size: var(--fs-meta); line-height: 1.4; color: var(--gray-700); font-weight: var(--fw-regular); }
.v1__cap .vx-when { color: var(--gray-900); font-weight: var(--fw-medium); }
@media (max-width: 1023px) {
  .cb__collage { padding: 0; }
  .v1__cap { padding-top: 8px; font-size: var(--fs-label); }
  .v1 .vx-sched { display: none; }
  [data-aire="si"] .v1 .vx-sched { display: inline; }
}
''')

# ---------------------------------------------------------------- 2 · Pantalla de estudio
BAR2 = f'''<div class="v2__bar">
            {CHIP}
            {WHEN}
            <span class="vx-sched"><span class="v2__sched-long">En vivo de lunes a viernes, </span><span class="v2__sched-short">Lun a vie, </span>10:00 a. m.</span>
          </div>
          '''
OPTS[2] = dict(
    title="Video de portada, opción 2: pantalla de estudio",
    collage=f'''<div class="cb__collage">
      <div class="vx v2">
        {player(frame(False), BAR2)}
      </div>
    </div>''',
    css='''
/* ===== Opción 2 · Pantalla de estudio: monitor con bisel azul y barra de estado arriba ===== */
.v2 { padding: 0 4px 4px; background: var(--brand-600); border-radius: 6px; }
.v2__bar { display: flex; align-items: center; gap: var(--space-2); min-height: 40px; padding: 0 8px 0 10px;
  color: var(--white); font-size: var(--fs-meta); line-height: 1.3; font-weight: var(--fw-regular); }
.v2 .hero-stage__chip { position: static; white-space: nowrap; padding: 0; background: none; color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.v2 .hero-stage__chip--live { display: inline-flex; align-items: center; gap: 6px; padding: 3px 10px 3px 8px; border-radius: var(--radius-round); background: var(--color-live); }
.v2 .hero-stage__chip--live::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--white); }
@media (prefers-reduced-motion: no-preference) {
  .v2 .hero-stage__chip--live::before { animation: v2-pulse 1.6s ease-in-out infinite; }
  @keyframes v2-pulse { 50% { opacity: .35; } }
}
.v2 .vx-when { color: var(--brand-100); }
.v2 .vx-when::before { content: "·"; margin-right: var(--space-2); color: var(--brand-300); }
.v2 .vx-sched { margin-left: auto; color: var(--brand-100); white-space: nowrap; }
.v2__sched-short { display: none; }
[data-aire="si"] .v2 .vx-sched { display: none; } /* al aire basta el «En vivo» */
.v2 .hero-stage__frame { border-radius: 2px; }
@media (max-width: 1023px) {
  .cb__collage { padding: 0; }
  .v2 { padding: 0 3px 3px; border-radius: 4px; }
  .v2__bar { min-height: 34px; gap: var(--space-1); font-size: var(--fs-label); padding-inline: 8px 6px; }
  .v2 .hero-stage__chip { font-size: var(--fs-label); }
  .v2 .vx-when::before { margin-right: var(--space-1); }
  .v2__sched-long { display: none; } .v2__sched-short { display: inline; }
  .v2 .vx-sched { display: none; }
}
''')

# ---------------------------------------------------------------- 3 · Sangrado con rótulo inferior
L3 = f'''<div class="v3__lower">
            <p class="v3__l1">{CHIP}{WHEN}</p>
            <p class="v3__l2">{SCHED}</p>
          </div>
          '''
OPTS[3] = dict(
    title="Video de portada, opción 3: sangrado con rótulo inferior",
    collage=f'''<div class="cb__collage">
      <div class="vx v3">
        {player(frame(False) + chr(10) + '          ' + L3)}
      </div>
    </div>''',
    css='''
/* ===== Opción 3 · Sangrado: el video sale hasta el borde derecho de la ventana; rótulo de TV sobre banda sólida ===== */
.v3 .hero-stage__player { position: relative; }
.v3__lower { display: flex; flex-direction: column; gap: 2px; padding: 10px 16px 11px; background: var(--brand-600); color: var(--white); }
.v3__l1 { display: flex; align-items: baseline; gap: 10px; font-size: var(--fs-ui); line-height: 1.3; font-weight: var(--fw-medium); }
.v3__l2 { font-size: var(--fs-meta); line-height: 1.3; color: var(--brand-100); font-weight: var(--fw-regular); }
.v3 .hero-stage__chip { position: static; padding: 0; background: none; color: var(--white); font-size: inherit; line-height: inherit; }
.v3 .hero-stage__chip--live { padding: 1px 8px; border-radius: var(--radius-round); background: var(--color-live); }
.v3 .vx-when { color: var(--brand-100); font-weight: var(--fw-regular); }
.v3 .vx-when::before { content: "·"; margin-right: 10px; color: var(--brand-300); }
.v3 .hero-stage__poster .play { top: 42%; }
[data-aire="si"] .v3__l2 { display: none; } /* al aire basta el «En vivo» */
@media (min-width: 1024px) {
  /* hasta el borde: lo que hay entre la columna y la ventana (32 px a 1024, 80 px a 1440) */
  .v3 { margin-right: calc(-1 * max(var(--page-margin-lg), (100vw - var(--container)) / 2)); }
  /* el rótulo cuelga del borde inferior: pisa solo 16 px del video (los gráficos propios del video viven abajo) */
  .v3__lower { position: absolute; left: calc(-1 * var(--space-3)); bottom: 0; translate: 0 calc(100% - 16px); z-index: 3; max-width: 72%;
    box-shadow: 0 10px 24px -14px rgba(15, 33, 51, .55); }
  .v3__lower::before { content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 4px; background: var(--brand-300); }
}
@media (max-width: 1023px) {
  .cb__collage { padding: 0; }
  .v3 { margin-inline: calc(-1 * var(--page-margin)); }
  .v3__lower { flex-direction: row; justify-content: space-between; align-items: baseline; gap: var(--space-1); padding: 8px var(--page-margin); }
  .v3__l1 { font-size: var(--fs-meta); gap: 8px; }
  .v3__l2 { display: none; }
}
@media (min-width: 600px) and (max-width: 1023px) { .v3 { margin-inline: calc(-1 * var(--page-margin-sm)); } }
''')

# ---------------------------------------------------------------- 4 · Mesa de edición
ITEMS = [
    ("invitado-estudio.webp", "El invitado de la semana, en la mesa", "Invitado en el estudio de Habla Deportes, sentado frente al micrófono", "24 min", "50% 35%"),
    ("js-1.webp", "Juan Salvador responde a los oyentes", "Juan Salvador Bárcena hablando al micrófono en el estudio", "18 min", "50% 30%"),
    ("banderas-junior-nacional.webp", "Junior y Nacional: lo que dejó el clásico", "Banderas de Junior y Nacional en la tribuna", "31 min", "50% 50%"),
]
lis = "".join(f'''
          <li class="v4__item"><a class="v4__link" href="video.html"><span class="v4__thumb"><img src="assets/img/{img}" alt="" width="160" height="90" loading="lazy" decoding="async" style="object-position: {foc}"><span class="v4__dur">{dur}</span></span><span class="v4__t">{t}</span></a></li>'''
              for img, t, alt, dur, foc in ITEMS)
OPTS[4] = dict(
    title="Video de portada, opción 4: mesa de edición",
    collage=f'''<div class="cb__collage">
      <div class="vx v4">
        {player(frame(True))}
        <div class="v4__rail">
          <p class="v4__head"><span>Más del programa</span>{WHEN}</p>
          <ol class="v4__list" role="list">{lis}
          </ol>
        </div>
      </div>
    </div>''',
    css='''
/* ===== Opción 4 · Mesa de edición: video grande y, debajo, la fila de lo que sigue del programa ===== */
.v4 .hero-stage__frame { border-radius: 4px; }
.v4__rail { margin-top: 10px; }
.v4__head { display: flex; align-items: baseline; gap: var(--space-1); font-size: var(--fs-meta); line-height: 1.3; color: var(--gray-900); font-weight: var(--fw-medium); }
.v4__head .vx-when { margin-left: auto; color: var(--gray-600); font-weight: var(--fw-regular); }
.v4__head .vx-when::before { content: "Este video: "; }
.v4__list { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-2); margin: 8px 0 0; padding: 0; list-style: none; }
.v4__link { display: grid; grid-template-columns: 80px 1fr; align-items: start; gap: 10px; min-height: var(--touch-min); color: var(--gray-900); text-decoration: none; border-radius: 4px; }
.v4__thumb { position: relative; display: block; aspect-ratio: 16 / 9; overflow: hidden; border-radius: 3px; background: var(--brand-900); }
.v4__thumb img { width: 100%; height: 100%; object-fit: cover; transition: scale var(--dur-base) var(--ease-out); }
.v4__dur { position: absolute; right: 4px; bottom: 4px; padding: 1px 5px; border-radius: 2px; background: color-mix(in srgb, var(--brand-900) 88%, transparent); color: var(--white); font-size: 0.6875rem; line-height: 1.3; font-weight: var(--fw-medium); font-variant-numeric: var(--numeric); }
.v4__t { display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; font-size: 0.8125rem; line-height: 1.25; font-weight: var(--fw-regular); }
.v4__link:hover .v4__t { color: var(--brand-600); text-decoration: underline; text-underline-offset: 2px; }
.v4__link:hover .v4__thumb img { scale: 1.04; }
.v4__link:focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }
@media (max-width: 1023px) {
  .cb__collage { padding: 0; }
  .v4__rail { margin-top: 8px; }
  /* en móvil el rótulo queda solo para lectores de pantalla: la fila se explica sola y cuida la altura */
  .v4__head { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
  .v4__list { display: flex; gap: var(--space-2); margin-top: 0; overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none; }
  .v4__list::-webkit-scrollbar { display: none; }
  .v4__item { flex: 0 0 220px; scroll-snap-align: start; }
  .v4__link { grid-template-columns: 72px 1fr; gap: 8px; }
  .v4__t { -webkit-line-clamp: 2; font-size: var(--fs-label); }
}
''')


def fix_paths(html):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', html)


start = SRC.index('<div class="cb__collage">')
end = SRC.index('<section class="tira"')
for n, o in OPTS.items():
    page = SRC[:start] + o["collage"] + "\n\n    " + SRC[end:]
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", f"<title>{o['title']} (wireframe)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{COMMON}{o['css']}  </style>\n</head>", 1)
    (OUT / f"video-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n)
