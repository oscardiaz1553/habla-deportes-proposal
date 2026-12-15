#!/usr/bin/env python3
"""Sección 5 de la Home, «Shorts»: propuesta en html/nueva/opciones/seccion-shorts.html

Mismo carril de embeds reales (9:16) con el título en tira, las flechas y el botón «Ver todos» en la cabecera, y bajo cada Short su
titular y fecha para poder escanear el carril sin reproducir. Los nueve Shorts son los últimos del canal (feed público de YouTube,
sin emojis en los titulares). Se arma sobre html/nueva/index.html. No toca la Home. No hace commit."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUEVA = HERE.parents[1] / "html" / "nueva"
SRC = (NUEVA / "index.html").read_text(encoding="utf-8")
i0 = SRC.index('<section class="hm-paper hm-shorts"')
i1 = SRC.index("</section>", i0) + len("</section>")

SHORTS = [("-GKltvNZE9w", "2026-12-14", "Lun 14 dic", "¿Franco Cristaldo tiene números para convencer a la hinchada de Junior?"),
          ("kUaUm_YaXdo", "2026-12-14", "Lun 14 dic", "¿Franco Cristaldo a Junior? ¿Sería un buen refuerzo?"),
          ("qjbzmkvdZuI", "2026-12-14", "Lun 14 dic", "La necesidad de Junior por contratar a un delantero para 2027"),
          ("1a5iD7dVQTI", "2026-12-14", "Lun 14 dic", "Francisco Calvo llegó a Barranquilla para ser nuevo jugador de Junior."),
          ("J-KJDLxGEhI", "2026-12-14", "Lun 14 dic", "“Vengo a un club ganador (Junior), con la expectativa de salir campeón”: Francisco Calvo."),
          ("IphJyT9VMgc", "2026-12-11", "Vie 11 dic", "¿Guillermo Paiva puede ser moneda de cambio y saldría de Junior?"),
          ("dmJakI8edBM", "2026-12-11", "Vie 11 dic", "¿Qué es mejor para Junior con Milton Giménez? ¿Comprar o pedirlo prestado?"),
          ("WaRvB-iKv3s", "2026-12-11", "Vie 11 dic", "Milton Jiménez no juega desde septiembre: ¿es buen fichaje para Junior?"),
          ("DyIOfIJnuB8", "2026-12-11", "Vie 11 dic", "¿Luis Quiñones y Duvan Vergara en Junior?: así sería el equipazo")]
FL = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-%s"></use></svg>'


def item(i, s):
    vid, dt, d, t = s
    lazy = "" if i < 3 else ' loading="lazy"'
    return (f'<li class="hm-short"><iframe class="hm-short__frame" src="https://www.youtube-nocookie.com/embed/{vid}" title="Short de Habla Deportes: {t}"{lazy} '
            'allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe>'
            f'<p class="sh-m"><time datetime="{dt}">{d}</time></p><h3 class="sh-t">{t}</h3></li>')


SEC = (
    '<section class="hm-paper hm-shorts sh" data-module="M6" aria-labelledby="s-shorts" data-rail><div class="container">'
    '<div class="th"><h2 class="th__h" id="s-shorts"><span class="th__tab">Shorts</span></h2><span class="th__rule" aria-hidden="true"></span>'
    f'<div class="sh-tools"><div class="hm-arrows"><button class="icon-btn" type="button" data-rail-prev aria-controls="hm-shorts-track">{FL % "caret-left"}<span class="visually-hidden">Shorts anteriores</span></button>'
    f'<button class="icon-btn" type="button" data-rail-next aria-controls="hm-shorts-track">{FL % "caret-right"}<span class="visually-hidden">Shorts siguientes</span></button></div>'
    f'<a class="btn btn--secondary btn--end" href="shorts.html"><span class="btn__txt">Ver todos</span><span class="visually-hidden"> los Shorts</span>{FL % "arrow-right"}</a></div></div>'
    '<div class="hm-shelf hm-shelf--shorts" id="hm-shorts-track" role="region" aria-label="Carril de Shorts, se desplaza de lado" tabindex="0" data-rail-track>'
    f'<ol class="hm-reel" role="list">{"".join(item(i, s) for i, s in enumerate(SHORTS))}</ol></div></div></section>')

CSS = """
.sh .th { margin-bottom: var(--space-4); }
.sh-tools { display: flex; align-items: center; gap: var(--space-2); flex: none; }
.hm-short { display: grid; gap: 8px; align-content: start; }
.sh-m { margin: 0; color: var(--gray-600); font-size: var(--fs-meta); line-height: 1.4; }
.sh-t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.125rem; line-height: 1.1; color: var(--gray-900); }
@media (max-width: 599px) { .sh .th { flex-wrap: wrap; } .sh .th__rule { display: none; } }
"""


def build():
    page = SRC[:i0] + SEC + SRC[i1:]
    page = re.sub(r"<title>.*?</title>", "<title>Sección Shorts (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / "seccion-shorts.html").write_text(page, encoding="utf-8")
    print("ok seccion-shorts")


if __name__ == "__main__":
    build()
