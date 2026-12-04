#!/usr/bin/env python3
"""Home entera, dirección 2 «Plataforma»: html/nueva/opciones/home-2.html.

La Home se comporta como una plataforma de video (Apple TV, MUBI, Netflix en espíritu) con la identidad de
Habla Deportes:

  1. Hero sin cajas: el reproductor 16:9 verdadero (iframe al 100 %, controles nativos de YouTube, main.js §8)
     y, a su lado, la cola «Programas anteriores» como episodios del programa. Debajo, el titular y el botón.
  2. Barra «Ahora»: estado (en vivo / fuera del aire, main.js §7), horario y próximo programa, entre filetes.
  3. Filtro por tema (Todo, Junior, Selección, Fútbol internacional): botones con aria-pressed que muestran u
     ocultan carriles y tarjetas sin recargar. Sin JS no se muestra (y se ve todo).
  4. Carriles horizontales con rótulo, «ver todo» y flechas (.icon-btn) en escritorio; en táctil, scroll nativo
     con snap. Miniatura 16:9 para notas y videos, 4:5 para Shorts. Orden: Últimas noticias, Shorts, Junior
     (marcador compacto + carril), La fecha (resultados + mercado + tabla), Selección, Publicidad, El show de las
     mañanas (banda marino del paquete con canto irregular), Fútbol colombiano, Europa, Colombianos en el exterior.

Todo el contenido sale de la Home vigente (html/nueva/index.html): el build falla si un texto no está en ella
(salvo cuatro rótulos de interfaz aprobados en bento-4 y tres nuevos de navegación, que se listan al generar).
Falla también ante negritas, mayúsculas sostenidas, cursivas, rayas largas, sombras, degradados, blur, rojo o
amarillo fuera de su módulo, fotos repetidas, enlaces rotos o href="#", e iframe que no sea 16:9 al 100 %.
Después abre la página en Chrome sin ventana a 1440, 1024, 768 y 375 y falla si hay desborde horizontal,
objetivos táctiles < 44 px o texto < 14 px (SIN_NAVEGADOR=1 lo salta y lo dice). --capturas guarda PNG.

No toca la Home, nueva-src, los CSS compartidos ni main.js. Uso: python3 .../gen_home_2.py [--tabla] [--capturas]
"""
import html as htmlmod
import json
import os
import random
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]                      # propuesta/
ROOT = BASE / "html" / "nueva"
OUT = ROOT / "opciones"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
APPROVED = (OUT / "bento-4.html").read_text(encoding="utf-8")   # hero aprobado: rótulos de interfaz
NAME = "home-2.html"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

M0, M1 = SRC.index("<main"), SRC.index("</main>")
MAIN_SRC = SRC[M0:M1]


# ============================================================================ utilidades
def ico(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def vh(t):
    return f'<span class="visually-hidden">{t}</span>'


def img(name, cls, alt=None, lazy=True):
    """La etiqueta <img> tal como la usa la Home (mismas dimensiones, foco y texto alternativo), con otra clase."""
    m = re.search(rf'<img[^>]*src="assets/img/{re.escape(name)}\.webp"[^>]*>', SRC)
    assert m, f"la Home no usa la imagen {name}"
    tag = re.sub(r'\s(class|fetchpriority|loading|decoding)="[^"]*"', "", m.group(0))
    if alt is not None:
        tag = re.sub(r'alt="[^"]*"', f'alt="{alt}"', tag)
    extra = ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    return tag.replace("<img", f'<img class="{cls}"', 1)[:-1] + extra + ">"


def dots(cols=5, rows=3, gap=12, r=2, cls="h2-dots"):
    w, h = (cols - 1) * gap + 2 * r, (rows - 1) * gap + 2 * r
    c = "".join(f'<circle cx="{r + x * gap}" cy="{r + y * gap}" r="{r}"/>' for y in range(rows) for x in range(cols))
    return f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false" fill="currentColor">{c}</svg>'


RINGS = ('<svg class="h2-rings" width="96" height="96" viewBox="0 0 96 96" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2">'
         '<circle class="h2-ring" cx="48" cy="48" r="46"/><circle class="h2-ring" cx="48" cy="48" r="46"/><circle class="h2-ring" cx="48" cy="48" r="46"/>'
         '<circle cx="48" cy="48" r="10"/></svg>')
DIAG = ('<svg class="h2-diag" width="64" height="32" viewBox="0 0 64 32" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2">'
        + "".join(f'<line x1="{x}" y1="32" x2="{x + 32}" y2="0"/>' for x in (0, 12, 24)) + "</svg>")


def torn(n=48, depth=7.0, seed=23):
    """Canto irregular de la casa, arriba y abajo de la banda del programa."""
    r = random.Random(seed)
    top = [f"{100 * i / n:.2f}% {round(r.uniform(0, depth), 1)}px" for i in range(n + 1)]
    bot = [f"{100 * i / n:.2f}% calc(100% - {round(r.uniform(0, depth), 1)}px)" for i in range(n, -1, -1)]
    return "polygon(" + ", ".join(top + bot) + ")"


def fix_paths(h):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', h)


# ============================================================================ datos tomados de la Home
_p = re.search(r'<a class="hp-poster" href="video.html" data-hero-poster>.*?</a>', SRC, flags=re.S)
POSTER = _p.group(0).replace('class="hp-poster"', 'class="h2-poster"')
_t = re.search(r'<h2 class="hp-h" id="hero-title">(.*?)</h2>', SRC, flags=re.S)
TITLE_INNER = _t.group(1)
PLAYER_ATTRS = 'data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA"'
assert PLAYER_ATTRS in SRC
HOST_LINE = "Con Juan Salvador Bárcena"
SCHED = "De lunes a viernes, de 10:00 a. m. a 12:00 m."
NEXT_DATE = "Martes 17 de noviembre, 10:00 a. m."
NEXT_DESC = "Con la previa de Chile vs. Colombia, que se juega ese día a las 6:00 p. m."
DUR = "1:51:20"

ARCHIVE = [("2026-11-13", "Vie 13 nov", "Viernes de mercado: los nombres que suenan para 2027", "1:54:02"),
           ("2026-11-12", "Jue 12 nov", "Pasto 0, Junior 1: la lectura del partido", "1:58:40"),
           ("2026-11-11", "Mié 11 nov", "Día de partido: la previa de Pasto vs. Junior", "1:49:15")]
RUNDOWN = re.findall(r'<li class="pgm-row"><time class="pgm-h" datetime="([^"]+)">[^<]*</time><span class="pgm-rb"><span class="pgm-rt">([^<]+)</span>'
                     r'<span class="pgm-rd">([^<]+)</span>', SRC)
assert len(RUNDOWN) == 4, "la escaleta de la Home cambió"
PGM_NOTE = re.search(r'<p class="pgm-note">(.*?)</p>', SRC).group(1)

# (foto o escudo, tema visible, hora, enlace, titular, filtro)
NEWS = [("seleccion-once", "Selección", '<time datetime="2026-11-06T15:10-05:00">Hace 5 horas</time>', "articulo.html",
         "La lista para Perú y Chile: cinco novedades y una ausencia que se discute", "seleccion"),
        ("junior-plantel-trofeo", "Fichajes", '<time datetime="2026-11-06T12:00-05:00">Hace 8 horas</time>', "mercado.html",
         "Junior negocia un extremo con pasado europeo: qué está firmado y qué no", "junior"),
        ("junior-escudo-bandera", "Datos", '<time datetime="2026-11-06T09:30-05:00">Hace 11 horas</time>', "datos.html#posiciones",
         "Junior, 14.º con 22 puntos: las cuatro cifras que explican su momento", "junior"),
        ("escudo-nacional", "Rival de Junior", "Hace 12 horas", "articulo.html", "Nacional lidera la Liga con 36 puntos: qué lo sostiene arriba", "junior"),
        ("escudo-colombia", "Selección", "Hace 14 horas", "partido.html", "Colombia vs. Perú: horario, canal y dónde verlo", "seleccion"),
        ("escudo-millonarios", "Fichajes", "Ayer", "mercado.html", "Millonarios y Tolima, en la carrera por un delantero con pasado europeo", ""),
        ("escudo-america", "Liga BetPlay", "Hace 2 días", "datos.html#resultados", "Fecha 19: los diez partidos del 12 al 14 de noviembre", ""),
        ("escudo-medellin", "Liga BetPlay", "Ayer", "datos.html#posiciones", "Medellín, quinto con 29 puntos: la pelea por quedar entre los ocho", "")]

SHORTS = [("seleccion-tecnico-zona", "0:44", "44 segundos", "Video: ", "Qué significa «oxigenar» una lista", "seleccion"),
          ("banderas-junior-millonarios", "0:48", "48 segundos", "Video: ", "Tres datos de la Fecha 19 en menos de un minuto", "junior"),
          ("banderas-colombia-peru", "0:33", "33 segundos", "Video: ", "Así se prepara la hinchada para Colombia vs. Perú", "seleccion"),
          ("seleccion-derrota", "0:19", "19 segundos", "Video: Pregunta del día: ", "¿Qué lateral izquierdo quieres ver?", "seleccion"),
          ("invitado-estudio", "0:36", "36 segundos", "Video: ", "¿Titular o suplente? El debate del extremo", "")]

JR_TILES = [("Hinchada", "articulo.html", "Barranquilla rojiblanca: el barrio que llega al estadio desde las 3:00 p. m.", "Hace 6 horas", False),
            ("Plantel", "articulo.html", "Los once que más minutos suman en la Liga y por qué importa", "Hace 9 horas", False),
            ("Hinchada", "video.html", "El Metropolitano antes del clásico, en primera persona", "15 min", True),
            ("Tabla", "datos.html#posiciones", "Seis puntos del octavo: las cuentas de Junior para meterse entre los ocho", "Ayer", False)]

# (jugador, escudo origen, escudo destino, origen, destino, estado css, estado, datetime, fecha, llega a Junior)
MKT = [("Jhon Mosquera", "medellin", "junior", "Medellín", "Junior", "talks", "Negociando", "2026-11-05", "Ayer", True),
       ("Kevin Arboleda", "tolima", "junior", "Tolima", "Junior", "closed", "Cerrado", "2026-11-04", "Mié 4 nov", True),
       ("Mateo Sosa", "millonarios", "junior", "Millonarios", "Junior", "rumor", "Rumor", "2026-11-02", "Lun 2 nov", True),
       ("Yair Palacios", "america", "medellin", "América", "Medellín", "talks", "Negociando", "2026-10-30", "Vie 30 oct", False),
       ("Dylan Ortega", "medellin", "millonarios", "Medellín", "Millonarios", "closed", "Cerrado", "2026-10-28", "Mié 28 oct", False)]

# Temas: (foto o None si es video sin foto, rótulo, titular, enlace, meta)
T_FC = [("tema-fc-3", "Análisis", "Abajo de la tabla: cuatro equipos y un descenso que ya se calcula", "articulo.html",
         '<time datetime="2026-11-06T08:00-05:00">Hace 3 horas</time> · 4 min de lectura'),
        ("tema-fc-1", "Previa", "Tolima y América se miran en la zona media: la Fecha 20 los empareja", "articulo.html",
         '<time datetime="2026-11-06T06:30-05:00">Hace 5 horas</time> · 4 min de lectura'),
        ("tema-fc-2", "Táctica", "Millonarios y Medellín cierran la fecha con un duelo de contrastes", "articulo.html",
         '<time datetime="2026-11-05">Ayer</time> · 5 min de lectura'),
        (None, "Video", "La mesa elige al técnico revelación del semestre en la Liga", "video.html", '<time datetime="2026-11-04">Mié 4 nov</time> · 24 min')]
T_EU = [("tema-eu-3", "Análisis", "Un grande de Inglaterra pierde el liderato: tres razones del tropiezo", "articulo.html",
         '<time datetime="2026-11-05">Ayer</time> · 5 min de lectura'),
        ("tema-eu-1", "", "El clásico de España que se decide por las bandas", "articulo.html", '<time datetime="2026-11-03">Mar 3 nov</time> · 6 min de lectura'),
        ("tema-eu-2", "", "Qué se espera de la Champions esta semana: cinco partidos para no perderse", "articulo.html",
         '<time datetime="2026-11-02">Lun 2 nov</time> · 4 min de lectura'),
        (None, "Video", "Europa en diez minutos: lo que dejó el fin de semana", "video.html", '<time datetime="2026-11-02">Lun 2 nov</time> · <span class="visually-hidden">Duración: </span>11 min')]
T_EX = [("tema-ex-1", "Portugal", "El extremo colombiano que gana minutos en un club de Portugal", "articulo.html",
         '<time datetime="2026-11-05">Ayer</time> · 4 min de lectura'),
        ("tema-ex-3", "Brasil", "Un delantero colombiano en la liga de Brasil llega al décimo gol", "articulo.html",
         '<time datetime="2026-11-04">Mié 4 nov</time> · 4 min de lectura'),
        ("tema-ex-2", "Europa", "Colombianos en Europa: quién juega, quién espera y quién vuelve", "articulo.html",
         '<time datetime="2026-11-02">Lun 2 nov</time> · 6 min de lectura'),
        (None, "México", "El arquero colombiano de la liga de México que se volvió especialista en penales", "video.html",
         '<time datetime="2026-11-01">Dom 1 nov</time> · <span class="visually-hidden">Duración: </span>12 min')]
TM_NOTE = re.search(r'<p class="tm-note">(.*?)</p>', SRC).group(1)

# Tira de partidos (Datafactory): cada boleta tal cual, en una tarjeta del carril
RESULTS = re.findall(r'<li class="tira__item( is-junior)?"><a class="tira__card" href="([^"]+)">(.*?)</a></li>', SRC, flags=re.S)
assert len(RESULTS) == 10, "la tira de partidos cambió"
# Clasificación (L1) y publicidad lateral (L3), tal cual
_l1 = re.search(r'(<div class="rail-module__head">.*?<p class="source-note">.*?</p>)', SRC, flags=re.S)
assert "standings" in _l1.group(1) and "megamenu" not in _l1.group(1)
TABLE = _l1.group(1).replace('id="l1"', 'id="h2-l1"').replace('aria-labelledby="l1"', 'aria-labelledby="h2-l1"')
AD = re.search(r'<aside class="ad-slot ad-slot--lateral".*?</aside>', SRC, flags=re.S).group(0)

# Rótulos de interfaz: aprobados en el hero bento-4 (deben estar allí) y nuevos de navegación (se listan)
UI_APPROVED = ["Ver el programa", "Al aire ahora", "Ver en vivo"]
UI_NEW = ["Ahora", "Anteriores", "Siguientes"]
for t in UI_APPROVED:
    assert t in APPROVED, f"«{t}» no está en el hero aprobado (bento-4)"


# ============================================================================ piezas
def lane_head(lid, title, href=None, all_txt="Ver todo", all_vh="", extra="", dark=False):
    arrows = (f'<div class="h2-arrows"><button class="icon-btn{" icon-btn--on-dark" if dark else ""}" type="button" data-h2-prev aria-controls="{lid}-v">'
              f'{ico("caret-left")}{vh("Anteriores")}</button><button class="icon-btn{" icon-btn--on-dark" if dark else ""}" type="button" data-h2-next '
              f'aria-controls="{lid}-v">{ico("caret-right")}{vh("Siguientes")}</button></div>')
    allb = ""
    if href:
        allb = (f'<a class="btn btn--secondary{" btn--on-dark" if dark else ""} btn--sm btn--end h2-all" href="{href}">'
                f'<span class="btn__txt">{all_txt}</span>{vh(all_vh) if all_vh else ""}{ico("arrow-right")}</a>')
    return (f'<div class="h2-lh"><h2 class="h2-lt" id="{lid}">{title}</h2>{extra}'
            f'<div class="h2-tools">{arrows}{allb}</div></div>')


def viewport(lid, label, items, kind="wide"):
    return (f'<div class="h2-vp h2-vp--{kind}" id="{lid}-v" role="region" aria-label="Carril de {label}, se desplaza de lado" tabindex="0">'
            f'<ol class="h2-track" role="list">{"".join(items)}</ol></div>')


def media_card(media, tag, title, href, meta, temas=None, video=False, dur=None, dur_vh=None, pre_vh=None, tall=False, vid=False):
    attrs = f' data-h2-item data-temas="{temas}"' if temas is not None else ""
    play = f'<span class="h2-play" aria-hidden="true">{ico("play-fill")}</span>' if video else ""
    d = f'<span class="h2-dur" aria-hidden="true">{dur}</span>' if dur else ""
    tagp = f'<p class="h2-tag">{tag}</p>' if tag else ""
    pre = vh(pre_vh) if pre_vh else (vh("Video: ") if video else "")
    post = vh(f", {dur_vh}") if dur_vh else ""
    metap = f'<p class="h2-meta">{meta}</p>' if meta else ""
    return (f'<li{attrs}><article class="h2-card"><div class="h2-media{" h2-media--tall" if tall else ""}{" h2-media--vid" if media is None or vid else ""}">'
            f'{media or ""}{play}{d}</div>{tagp}<h3 class="h2-ct"><a class="h2-link" href="{href}">{pre}{title}{post}</a></h3>{metap}</article></li>')


def text_tile(topic, href, title, meta, video=False, mod=""):
    pv = f'<span class="h2-tplay" aria-hidden="true">{ico("play-fill")}</span>' if video else ""
    return (f'<li><article class="h2-tile{mod}"><p class="h2-tag h2-tag--sq">{topic}</p>'
            f'<h3 class="h2-tt"><a class="h2-link" href="{href}">{pv}{vh("Video: ") if video else ""}{title}</a></h3>'
            f'<p class="h2-meta">{meta}</p></article></li>')


# ---------------------------------------------------------------------------- M1 · hero + barra «Ahora»
def hero():
    eps = "".join(
        f'<li class="h2-ep"><span class="h2-ep-tile" aria-hidden="true"><span class="h2-ep-date">{lbl}</span>{dots(4, 2, 10, 2)}</span>'
        f'<span class="h2-ep-b"><a class="h2-ep-t" href="video.html"><time class="visually-hidden" datetime="{dt}">{lbl}</time>{t}</a>'
        f'<span class="h2-ep-d">{vh("Duración: ")}{d}</span></span></li>' for dt, lbl, t, d in ARCHIVE)
    return (
        "<!-- M1 · Hero «Plataforma»: el reproductor 16:9 verdadero sobre el papel (iframe al 100 %, controles nativos de\n"
        "     YouTube: main.js §8) con la cola «Programas anteriores» al lado, como episodios; debajo el titular y el botón.\n"
        "     Sin cajas: la única superficie es la pantalla. Cierra la barra «Ahora» (main.js §7: .only-aire / .only-fuera). -->\n"
        '<section class="h2-hero" data-module="M1" aria-labelledby="hero-title">\n'
        '  <div class="container h2-hgrid">\n'
        f'    <div class="h2-stage"><div class="h2-frame" {PLAYER_ATTRS}>{POSTER}</div>\n'
        f'      <div class="h2-info"><div class="h2-copy"><h2 class="h2-h" id="hero-title">{TITLE_INNER}</h2>'
        f'<p class="h2-mline"><span>Último programa</span><span aria-hidden="true">·</span><span>{vh("Duración: ")}{DUR}</span>'
        f'<span aria-hidden="true">·</span><span>{HOST_LINE}</span></p></div>'
        f'<div class="h2-acts"><a class="btn btn--primary btn--lg h2-cta" href="video.html">{ico("play-fill")}Ver el programa</a></div></div>\n'
        '    </div>\n'
        f'    <div class="h2-queue"><h3 class="h2-qh">Programas anteriores</h3><ol class="h2-eps" role="list">{eps}</ol>'
        f'<a class="link-action h2-qall" href="videos.html#programas">Todos los programas{ico("arrow-right")}</a>'
        f'<div class="h2-marks" aria-hidden="true">{dots(6, 4, 16, 2)}{RINGS}</div></div>\n'
        '    <div class="h2-now" role="group" aria-labelledby="h2-now-k">\n'
        '      <p class="h2-now-c h2-now-c--k"><span class="h2-now-k" id="h2-now-k">Ahora</span>'
        '<span class="h2-now-v"><span class="only-fuera">En vivo, aquí en la web</span><span class="only-aire" hidden>Al aire ahora</span></span></p>\n'
        f'      <p class="h2-now-c"><span class="h2-now-v">{SCHED}</span></p>\n'
        f'      <p class="h2-now-c"><span class="h2-now-l">Próximo programa</span><span class="h2-now-v"><time datetime="2026-11-17T10:00">{NEXT_DATE}</time></span></p>\n'
        f'      <p class="h2-now-c h2-now-c--go"><a class="link-action" href="en-vivo.html">Ver en vivo{ico("arrow-right")}</a></p>\n'
        '    </div>\n'
        '  </div>\n'
        '</section>\n')


FILTER = ('<div class="container"><div class="h2-filter" role="group" aria-label="Filtrar por tema" data-h2-filter hidden>'
          + "".join(f'<button class="h2-chip" type="button" data-h2-tema="{k}" aria-pressed="{"true" if k == "todo" else "false"}">{t}</button>'
                    for k, t in (("todo", "Todo"), ("junior", "Junior"), ("seleccion", "Selección"), ("internacional", "Fútbol internacional")))
          + '</div><p class="visually-hidden" aria-live="polite" data-h2-live></p></div>\n')


# ---------------------------------------------------------------------------- M2 · Últimas noticias
def lane_news():
    items = []
    for name, topic, when, href, t, tema in NEWS:
        crest = name.startswith("escudo-")
        media = img(name, "h2-crest" if crest else "h2-img", alt="")
        items.append(media_card(media, None, t, href, f"<span>{topic}</span> · {when}", temas=tema))
    return ('<!-- M2 · Últimas noticias: carril mixto (cada tarjeta lleva su tema para el filtro); 16:9 con la foto de la nota o el escudo -->\n'
            '<section class="h2-lane" data-h2-lane data-h2-group data-temas="" data-module="M2" aria-labelledby="h2-news">\n'
            f'  <div class="container">{lane_head("h2-news", "Últimas noticias", "noticias.html", "Ver todas las noticias")}'
            f'{viewport("h2-news", "Últimas noticias", items)}</div>\n</section>\n')


# ---------------------------------------------------------------------------- M6 · Shorts
def lane_shorts():
    items = [media_card(img(n, "h2-img", alt=""), None, t, "shorts.html", None, temas=tema, dur=d, dur_vh=dv, pre_vh=pv, tall=True)
             for n, d, dv, pv, t, tema in SHORTS]
    count = '<p class="h2-count">5 Shorts · 3:00 en total</p>'
    return ('<!-- M6 · Shorts: carril vertical 4:5, mixto -->\n'
            '<section class="h2-lane" data-h2-lane data-h2-group data-temas="" data-module="M6" aria-labelledby="h2-shorts">\n'
            f'  <div class="container">{lane_head("h2-shorts", "Shorts", "shorts.html", "Ver todos", " los Shorts", extra=count)}'
            f'{viewport("h2-shorts", "Shorts", items, "tall")}<p class="h2-note">Títulos y duraciones de los Shorts: dato de ejemplo.</p></div>\n</section>\n')


# ---------------------------------------------------------------------------- M3 + M5 · Junior
def junior():
    bar = (
        '<div class="h2-mbar" role="group" aria-labelledby="h2-mbar-t">'
        '<div class="h2-mb-a"><p class="h2-mb-tag">El partido de Junior</p>'
        '<h3 class="h2-mb-t" id="h2-mbar-t">Junior ganó en Pasto y se acerca a los ocho</h3>'
        '<p class="h2-mb-m">Liga BetPlay · Fecha 19 · jue 12 nov, 8:00 p. m.</p></div>'
        f'<p class="h2-mb-s">{vh("Pasto 0, Junior 1")}<span class="h2-mb-team" aria-hidden="true">{img("escudo-pasto", "h2-mb-crest", alt="")}<span>Pasto</span></span>'
        '<span class="h2-mb-n" aria-hidden="true">0</span><span class="h2-mb-x" aria-hidden="true"></span><span class="h2-mb-n is-win" aria-hidden="true">1</span>'
        f'<span class="h2-mb-team" aria-hidden="true"><span>Junior</span>{img("escudo-junior", "h2-mb-crest", alt="")}</span></p>'
        '<ul class="h2-mb-f" role="list"><li><span class="h2-mb-fn">14.º</span><span class="h2-mb-fl">en la tabla</span></li>'
        '<li><span class="h2-mb-fn">22</span><span class="h2-mb-fl">puntos</span></li><li><span class="h2-mb-fn">6</span><span class="h2-mb-fl">pts del 8.º</span></li></ul>'
        f'<div class="h2-mb-go"><a class="btn btn--primary btn--jr btn--on-dark btn--end h2-mb-btn" href="partido.html">Ver la crónica{ico("arrow-right")}'
        f'{vh(": Pasto 0, Junior 1")}</a></div></div>')
    feat = media_card(img("junior-trofeo-bandera", "h2-img"), "Crónica", "El día que Junior se coronó bicampeón: la noche en tres escenas", "articulo.html",
                      '<time datetime="2026-11-05">5 nov 2026</time> · 7 min de lectura')
    tiles = [text_tile(a, h, t, m, v) for a, h, t, m, v in JR_TILES]
    nxt = ('<li><article class="h2-tile h2-tile--next"><p class="h2-tag h2-tag--sq">Próximo partido</p>'
           f'<p class="h2-vs" aria-hidden="true">{img("escudo-junior", "h2-vs-crest", alt="")}<span class="h2-vs-x">vs.</span>'
           f'{img("escudo-millonarios", "h2-vs-crest", alt="")}</p>'
           '<h3 class="h2-tt">Junior vs. Millonarios</h3>'
           '<p class="h2-meta"><time datetime="2026-11-22T18:10">Domingo 22 de noviembre, 6:10 p. m.</time> · Estadio Metropolitano</p>'
           f'<a class="btn btn--primary btn--jr btn--end h2-tbtn" href="partido.html">Ver la previa{vh(": Junior contra Millonarios")}{ico("arrow-right")}</a>'
           '</article></li>')
    spon = ('<li><aside class="h2-tile h2-tile--ad" aria-label="Publicidad de la sección" data-slot="banner"><p class="h2-adl">Publicidad</p>'
            '<p class="h2-tt">Tu marca, al lado del partido de Junior</p>'
            f'<a class="link-action h2-ada" href="contacto.html#publicidad">Cómo anunciar aquí{ico("caret-right", "icon icon--sm")}</a></aside></li>')
    return ('<!-- M3 + M5 · Junior: marcador compacto de «El partido de Junior» (Datafactory) y carril con la crónica, titulares,\n'
            '     el próximo partido y el patrocinio. Único módulo con el rojo del club. -->\n'
            '<section class="h2-lane h2-jr" data-h2-lane data-h2-group data-temas="junior" data-module="M5" aria-labelledby="h2-jr">\n'
            f'  <div class="container">{lane_head("h2-jr", "Junior FC", "junior.html", "Ir a Junior FC")}{bar}'
            f'{viewport("h2-jr", "Junior FC", [feat] + tiles + [nxt, spon])}'
            '<p class="h2-note">Rival, fecha y hora del próximo partido, titulares y horas: dato de ejemplo.</p></div>\n</section>\n')


# ---------------------------------------------------------------------------- La fecha: resultados, mercado (L4) y tabla (L1)
def fecha():
    res = "".join(f'<li><a class="h2-res{" is-jr" if jr else ""}" href="{href}">{inner}</a></li>' for jr, href, inner in RESULTS)
    mk = []
    for name, a, b, fa, fb, st, stl, dt, dl, jr in MKT:
        kind = (f'{ico("sign-in", "icon icon--sm")}{vh("Llega a Junior. ")}' if jr else f'{ico("arrows-left-right", "icon icon--sm")}{vh("Entre otros clubes. ")}')
        mk.append(f'<li><article class="h2-mk"><p class="h2-mk-c" aria-hidden="true">{img("escudo-" + a, "h2-mk-crest", alt="")}{ico("arrow-right", "icon icon--sm")}'
                  f'{img("escudo-" + b, "h2-mk-crest", alt="")}</p><h3 class="h2-tt"><a class="h2-link" href="mercado.html">{name}</a></h3>'
                  f'<p class="h2-mk-r">{kind}<span>{fa}</span>{vh(" a ")}{ico("arrow-right", "icon icon--sm")}<span>{fb}</span></p>'
                  f'<p class="h2-mk-s"><span class="h2-st h2-st--{st}">{stl}</span><span class="h2-mk-d">{ico("calendar-blank", "icon icon--sm")}'
                  f'<time datetime="{dt}">{dl}</time></span></p></article></li>')
    extra = '<p class="h2-count">Liga BetPlay</p>'
    return ('<!-- La fecha (Datafactory): resultados de la Fecha 19 como carril, mercado de fichajes (L4) como carril y la\n'
            '     clasificación (L1) en módulo compacto; en móvil la tabla muestra los ocho primeros y la fila de Junior. -->\n'
            '<div class="container h2-data" data-h2-group data-temas="junior">\n<div class="h2-dcol">\n'
            '  <section class="h2-lane h2-fecha" data-h2-lane aria-labelledby="h2-res">'
            f'{lane_head("h2-res", "Fecha 19", "datos.html#hoy", "Todos los partidos", extra=extra)}'
            f'{viewport("h2-res", "Fecha 19", [res], "res")}</section>\n'
            '  <section class="h2-lane h2-mkt" data-h2-lane data-module="L4" aria-labelledby="h2-mkt">'
            f'{lane_head("h2-mkt", "Mercado de fichajes", "mercado.html", "Ver todo", " el mercado de fichajes")}'
            f'{viewport("h2-mkt", "Mercado de fichajes", mk, "mk")}<p class="h2-note">Nombres y datos de ejemplo.</p></section>\n</div>\n'
            f'  <section class="h2-table rail-module" data-module="L1" aria-labelledby="h2-l1">{TABLE}</section>\n'
            '</div>\n')


# ---------------------------------------------------------------------------- M7 · Selección
def seleccion():
    feat = media_card(img("seleccion-tecnico-retrato", "h2-img"), "Convocatoria", "Qué pide el técnico al medio campo para el amistoso con Perú", "articulo.html",
                      "<time datetime=\"2026-11-06T11:00-05:00\">Hace 9 horas</time> · 5 min de lectura")
    t1 = text_tile("Rival", "articulo.html", "Perú, en cinco claves: cómo juega y dónde duele", "Hace 10 horas")
    t2 = text_tile("Debate", "video.html", "Debate: ¿es Perú el rival ideal para esta fecha FIFA?", "19 min", True)
    nxt = ('<li><article class="h2-tile h2-tile--sel"><p class="h2-vs" aria-hidden="true">'
           f'{img("escudo-colombia", "h2-vs-crest", alt="")}<span class="h2-vs-x">vs.</span>{img("escudo-peru", "h2-vs-crest", alt="")}</p>'
           '<h3 class="h2-tt">Vs. Perú</h3><p class="h2-meta h2-meta--ink"><time datetime="2026-11-13T19:30-05:00">Vie 13 nov · 7:30 p. m.</time></p></article></li>')
    return ('<!-- M7 · Selección Colombia: carril con la convocatoria, dos titulares y el próximo partido (único amarillo de la página) -->\n'
            '<section class="h2-lane h2-sel" data-h2-lane data-h2-group data-temas="seleccion" data-module="M7" aria-labelledby="h2-sel">\n'
            f'  <div class="container">{lane_head("h2-sel", "Selección Colombia", "seleccion.html", "Ir a la Selección")}'
            f'{viewport("h2-sel", "Selección Colombia", [feat, t1, t2, nxt])}</div>\n</section>\n')


# ---------------------------------------------------------------------------- M4 · El show de las mañanas
def show():
    days = "".join(f'<li class="{"is-on" if on else ""}"><abbr title="{n}">{d}</abbr></li>' for d, n, on in
                   (("L", "lunes", 1), ("M", "martes", 1), ("M", "miércoles", 1), ("J", "jueves", 1), ("V", "viernes", 1),
                    ("S", "sábado, sin programa", 0), ("D", "domingo, sin programa", 0)))
    host = ('<li><article class="h2-seg h2-seg--host"><div class="h2-seg-ph">'
            f'{img("js-1", "h2-img")}<p class="h2-name">{HOST_LINE}</p></div>'
            f'<p class="h2-seg-t">{SCHED}</p><ul class="h2-days" role="list" aria-label="Días con programa">{days}</ul></article></li>')
    segs = [f'<li><article class="h2-seg"><time class="h2-seg-h" datetime="{t}">{t}</time><h3 class="h2-seg-t">{a}</h3><p class="h2-seg-d">{b}</p>'
            f'{dots(5, 2, 12, 2) if i == 0 else DIAG if i == 2 else ""}</article></li>' for i, (t, a, b) in enumerate(RUNDOWN)]
    where = [('<li><a class="h2-seg h2-seg--go" href="en-vivo.html"><span class="h2-go-i">' + ico("monitor-play-fill") + '</span>'
              '<span class="h2-seg-t">En vivo, aquí en la web</span><span class="h2-seg-d">Video y chat mientras está al aire</span>'
              + ico("caret-right", "icon h2-go-a") + '</a></li>'),
             ('<li><a class="h2-seg h2-seg--go" href="https://www.youtube.com/" target="_blank" rel="noopener"><span class="h2-go-i">' + ico("youtube-logo") + '</span>'
              '<span class="h2-seg-t">En YouTube</span><span class="h2-seg-d">Suscríbase y reciba el aviso cuando empiece</span>'
              + ico("arrow-up-right", "icon h2-go-a") + vh(" (se abre en una pestaña nueva)") + '</a></li>')]
    return ('<!-- M4 · El show de las mañanas: banda marino del paquete gráfico, con el canto irregular de la casa arriba y abajo;\n'
            '     carril con el conductor, las cuatro franjas de la escaleta y dónde verlo -->\n'
            '<section class="h2-show h2-lane" data-h2-lane data-h2-group data-temas="" data-module="M4" aria-labelledby="h2-show">\n'
            f'  <div class="container">{lane_head("h2-show", "El show de las mañanas", "videos.html#programas", "Todos los programas", dark=True)}'
            f'{viewport("h2-show", "El show de las mañanas", [host] + segs + where, "seg")}<p class="h2-note">{PGM_NOTE}</p></div>\n</section>\n')


# ---------------------------------------------------------------------------- Publicidad L3
def ad_break():
    return ('<!-- L3 · Publicidad B (300×250), como corte entre carriles -->\n'
            f'<div class="container h2-break" data-h2-group data-temas="">{AD}</div>\n')


# ---------------------------------------------------------------------------- Temas
def tema(lid, title, href, all_vh, rows, temas, module, place=False):
    items = []
    for photo, tag, t, h, meta in rows:
        video = photo is None
        media = img(photo, "h2-img") if photo else f'{dots(6, 3, 14, 2)}'
        tagh = (f'<span class="h2-place">{ico("map-pin", "icon icon--sm")}{tag}</span>' if place else tag) if tag else None
        items.append(media_card(media, tagh, t, h, meta, video=video, vid=video))
    return (f'<section class="h2-lane" data-h2-lane data-h2-group data-temas="{temas}" data-module="{module}" aria-labelledby="{lid}">\n'
            f'  <div class="container">{lane_head(lid, title, href, "Ver todo", all_vh)}{viewport(lid, title, items)}</div>\n</section>\n')


def temas():
    return ('<!-- T-fc, T-eu, T-ex · Temas: un carril 16:9 por tema; los videos sin foto, en marino del paquete con play -->\n'
            + tema("h2-tfc", "Fútbol colombiano", "noticias.html?tema=futbol-colombiano", " de Fútbol colombiano", T_FC, "", "T-fc")
            + tema("h2-teu", "Europa", "noticias.html?tema=europa", " de Europa", T_EU, "internacional", "T-eu")
            + tema("h2-tex", "Colombianos en el exterior", "noticias.html?tema=colombianos-exterior", " de Colombianos en el exterior", T_EX,
                   "internacional", "T-ex", place=True)
            + f'<div class="container"><p class="h2-note h2-credits">{TM_NOTE}</p></div>\n')


def body():
    return ('<!-- ======================================================================\n'
            '     HOME 2 «PLATAFORMA» (propuesta): M1 hero + Ahora · filtro · M2 noticias · M6 Shorts · M3+M5 Junior ·\n'
            '     La fecha (tira, L4 mercado, L1 tabla) · M7 Selección · L3 publicidad · M4 programa · T-fc · T-eu · T-ex\n'
            '     ====================================================================== -->\n'
            '<h1 class="visually-hidden">Portada de Habla Deportes</h1>\n<div class="h2">\n'
            + hero() + FILTER + lane_news() + lane_shorts() + junior() + fecha() + seleccion() + ad_break() + show() + temas() + '</div>\n')


# ============================================================================ estilos
TORN = torn()
CSS = '''
/* ===== Home 2 «Plataforma» =====
   Retícula de 12 columnas con el medianil de la Home (16 / 24) y los márgenes del contenedor (16 / 24 / 32).
   Carriles: la ventana del carril es un contenedor de consulta (cqi), así el ancho de cada tarjeta sale de lo que
   se ve. Móvil: una tarjeta y un asomo de la siguiente (16:9) o dos y asomo (4:5); el carril sangra hasta el borde
   de la pantalla. Tableta: dos y media. Escritorio: cuatro (16:9) o cinco (4:5) y flechas .icon-btn. */
body.h2-page { --h2-gut: var(--page-margin); --h2-gap: var(--grid-gap); --h2-pad: var(--page-margin); }
@media (min-width: 600px) { body.h2-page { --h2-gut: var(--page-margin-sm); --h2-pad: var(--page-margin-sm); } }
@media (min-width: 1024px) { body.h2-page { --h2-gut: var(--page-margin-lg); --h2-gap: var(--grid-gap-lg); --h2-pad: 4px; } }
.h2 { color: var(--gray-900); }
.h2 :where(h2, h3, p, ol, ul, figure) { margin: 0; }
.h2 :where(ol, ul) { padding: 0; list-style: none; }
.h2 a { color: inherit; text-decoration: none; }
.h2 .btn { color: var(--b-fg); }
.h2 .link-action { color: var(--brand-700); }
.h2 :where(a, button):focus-visible { outline: var(--focus-width) solid var(--brand-600); outline-offset: 3px; }
.h2 :is(.media__img, .h2-img) { filter: none; }

/* ---------- M1 · Hero: pantalla sobre el papel, cola de episodios al lado ---------- */
.h2-hero { padding-top: 88px; }
.h2-hgrid { display: grid; grid-template-columns: minmax(0, 1fr); column-gap: var(--grid-gap-lg); row-gap: var(--space-4); }
.h2-stage { min-width: 0; }
.h2-frame { position: relative; }
.h2-frame > :is(iframe, .h2-poster) { position: relative; display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; border: 0; border-radius: var(--radius-media); overflow: hidden; background: var(--pk-hondo); }
.h2-poster .media__img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h2-poster .play { top: 50%; bottom: auto; left: 50%; translate: -50% -50%; }
.h2-poster:focus-visible { outline-offset: 4px; }
.h2-info { display: grid; gap: var(--space-3); padding-top: var(--space-3); }
.h2-copy { display: grid; gap: var(--space-2); min-width: 0; }
.h2 .h2-h { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 2.5rem; line-height: .92; letter-spacing: -.025em; text-wrap: balance; }
.h2 .h2-h a { display: block; }
.h2 .h2-h a:hover .hs-w:not(.hs-key) > span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .08em; }
.h2 .h2-h .hs-key { color: var(--white); }
.h2 .h2-h .hs-key::before { background: var(--pk-azul); }
.h2 .h2-h a:is(:hover, :focus-visible) .hs-key::before { background: var(--pk-marino); }
.h2-mline { display: flex; flex-wrap: wrap; gap: 0 var(--space-1); color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.5; font-variant-numeric: tabular-nums; }
.h2-acts { display: flex; align-items: flex-end; }
.h2-acts .h2-cta { width: 100%; }

.h2-queue { display: flex; flex-direction: column; gap: var(--space-2); min-width: 0; }
.h2-qh { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-700); font-family: var(--font-text); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.h2-qh::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--pk-azul); }
.h2-eps { display: grid; border-top: 1px solid var(--brand-100); }
.h2-ep { position: relative; display: grid; grid-template-columns: 120px minmax(0, 1fr); gap: var(--space-2); align-items: start; padding: var(--space-2) 0; border-bottom: 1px solid var(--brand-100); }
.h2-ep-tile { position: relative; display: grid; place-items: center; aspect-ratio: 16 / 9; overflow: hidden; border-radius: var(--radius-media); background: var(--pk-marino); color: var(--white); }
.h2-ep-date { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.375rem; line-height: 1; }
.h2-ep-tile .h2-dots { position: absolute; right: 8px; bottom: 8px; color: var(--pk-celeste); }
.h2-ep-b { display: grid; gap: var(--space-half); min-width: 0; }
.h2-ep-t { display: -webkit-box; overflow: hidden; -webkit-box-orient: vertical; -webkit-line-clamp: 3; font-family: var(--font-display); font-weight: var(--fw-medium);
  font-stretch: 75%; font-size: 1.25rem; line-height: 1.1; letter-spacing: -.01em; }
.h2-ep-t::after { content: ""; position: absolute; inset: 0; }
.h2-ep:hover .h2-ep-t { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.h2-ep:has(.h2-ep-t:focus-visible) { outline: var(--focus-width) solid var(--brand-600); outline-offset: 2px; }
.h2 .h2-ep-t:focus-visible { outline: 0; }
.h2-ep-d { color: var(--gray-600); font-size: var(--fs-meta); line-height: 1.4; font-variant-numeric: tabular-nums; }
.h2 .h2-queue .link-action { align-self: flex-start; }
.h2-marks { display: none; align-items: flex-end; justify-content: flex-end; gap: var(--space-3); margin-top: auto; overflow: clip; }
.h2-marks .h2-dots { color: var(--pk-celeste); }
.h2-rings { overflow: visible; color: var(--pk-azul); }

/* Barra «Ahora»: una fila de datos entre filetes, sin caja */
.h2-now { display: grid; grid-template-columns: minmax(0, 1fr); border-top: 1px solid var(--brand-100); border-bottom: 1px solid var(--brand-100); }
.h2-now-c { display: grid; align-content: center; gap: 2px; padding: 12px 0; }
.h2-now-c + .h2-now-c { border-top: 1px solid var(--brand-100); }
.h2-now-c--k { grid-template-columns: auto minmax(0, 1fr); align-items: center; column-gap: var(--space-2); }
.h2-now-k { display: inline-flex; align-items: center; gap: 10px; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; }
.h2-now-k::before { content: ""; flex: none; width: 10px; height: 10px; background: var(--pk-celeste); }
html[data-aire="si"] .h2-now-k::before { background: var(--pk-azul); }
.h2-now-l { color: var(--brand-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.h2-now-v { font-size: var(--fs-body); line-height: 1.35; }
.h2-now-c--go { padding: 0; }

/* ---------- Filtro por tema ---------- */
.h2-filter { display: flex; gap: var(--space-1); margin: var(--space-5) calc(-1 * var(--h2-gut)) 0; padding: 2px var(--h2-gut) 4px; overflow-x: auto; scrollbar-width: none; }
.h2-filter::-webkit-scrollbar { display: none; }
.h2-chip { flex: none; min-height: var(--touch-min); padding: 0 20px; border: 0; border-radius: var(--radius-round); background: var(--brand-50); color: var(--brand-700);
  font-family: var(--font-text); font-size: var(--fs-ui); font-weight: var(--fw-medium); line-height: 1; cursor: pointer; }
.h2-chip[aria-pressed="true"] { background: var(--brand-800); color: var(--white); }
@media (hover: hover) and (pointer: fine) { .h2-chip[aria-pressed="false"]:hover { background: var(--brand-100); } }

/* ---------- Carriles ---------- */
.h2-lane { padding-top: var(--space-6); }
.h2-lh { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-1) var(--space-2); margin-bottom: var(--space-2); }
.h2-lt { display: flex; align-items: center; gap: 12px; margin-right: auto; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%;
  font-size: 1.875rem; line-height: 1.05; letter-spacing: -.015em; }
.h2-lt::before { content: ""; flex: none; width: 10px; height: 10px; background: var(--pk-azul); }
.h2-count { order: 3; flex: 1 1 100%; color: var(--gray-600); font-size: var(--fs-meta); line-height: 1.3; }
.h2-tools { display: flex; align-items: center; gap: var(--space-1); }
.h2-arrows { display: none; gap: var(--space-1); }
.h2-lane.is-static .h2-arrows { display: none; }
/* «Ver todo»: en móvil solo el disco con la flecha (44 px), el texto queda para el lector de pantalla */
.h2 .h2-all { --b-h: var(--touch-min); }
@media (max-width: 767px) {
  .h2 .h2-all { width: var(--touch-min); padding: 0; gap: 0; }
  .h2 .h2-all .btn__txt { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
}
.h2-vp { position: relative; container-type: inline-size; margin-inline: calc(-1 * var(--h2-pad)); overflow-x: auto; overflow-y: hidden; overscroll-behavior-x: contain;
  scroll-snap-type: x mandatory; scroll-padding-inline: var(--h2-pad); scrollbar-width: none; }
.h2-vp::-webkit-scrollbar { display: none; }
.h2-vp:focus-visible { outline: var(--focus-width) solid var(--brand-600); outline-offset: -2px; }
.h2 .h2-track { display: grid; grid-auto-flow: column; grid-auto-columns: var(--h2-w); gap: var(--h2-gap); width: max-content; padding: 6px var(--h2-pad) 8px; }
.h2-track > li { display: flex; min-width: 0; scroll-snap-align: start; }
.h2-track > li > * { flex: 1 1 auto; min-width: 0; }
.h2-vp--wide, .h2-vp--seg { --h2-w: calc((100cqi - 2 * var(--h2-pad)) * .84); }
.h2-vp--tall { --h2-w: calc((100cqi - 2 * var(--h2-pad) - var(--h2-gap)) / 2.2); }
.h2-vp--res { --h2-w: 200px; }
.h2-vp--mk { --h2-w: calc((100cqi - 2 * var(--h2-pad)) * .72); }
.h2-note { margin-top: var(--space-1); color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.45; }

/* Tarjeta de medio: miniatura (16:9 o 4:5), rótulo, titular en Archivo y meta; el enlace cubre la tarjeta */
.h2-card { position: relative; display: flex; flex-direction: column; gap: var(--space-1); }
.h2-media { position: relative; display: grid; place-items: center; aspect-ratio: 16 / 9; overflow: hidden; margin-bottom: 4px; border-radius: var(--radius-media); background: var(--card-soft); }
.h2-media--tall { aspect-ratio: 4 / 5; }
.h2-media--vid { background: var(--pk-marino); color: var(--pk-celeste); }
.h2-media--vid .h2-dots { position: absolute; top: 16px; right: 16px; }
.h2-media > .h2-img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h2-media > .h2-crest { width: 30%; height: 58%; object-fit: contain; }
.h2-play { position: absolute; left: 12px; bottom: 12px; display: grid; place-items: center; width: var(--play-sm); height: var(--play-sm); border-radius: var(--radius-round);
  background: var(--brand-600); color: var(--white); }
.h2-play .icon { width: var(--icon-md); height: var(--icon-md); translate: 1px 0; }
.h2-dur { position: absolute; right: 10px; bottom: 10px; padding: 3px 10px; border-radius: var(--radius-round); background: var(--pk-hondo); color: var(--white);
  font-size: var(--fs-meta); line-height: 1.2; font-variant-numeric: tabular-nums; }
.h2-tag { color: var(--brand-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.h2-place { display: inline-flex; align-items: center; gap: 4px; }
.h2-ct { display: -webkit-box; overflow: hidden; -webkit-box-orient: vertical; -webkit-line-clamp: 3; font-family: var(--font-display); font-weight: var(--fw-medium);
  font-stretch: 75%; font-size: 1.375rem; line-height: 1.08; letter-spacing: -.01em; }
.h2-meta { margin-top: auto; color: var(--gray-600); font-size: var(--fs-meta); line-height: 1.4; }
.h2-link::after { content: ""; position: absolute; inset: 0; }
.h2-card:hover .h2-ct, .h2-tile:hover .h2-tt a, .h2-mk:hover .h2-tt a { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
:is(.h2-card, .h2-tile, .h2-mk):has(.h2-link:focus-visible) { outline: var(--focus-width) solid var(--brand-600); outline-offset: 2px; border-radius: var(--radius-media); }
.h2 .h2-link:focus-visible { outline: 0; }

/* Tesela de texto (azul suave: titulares sin foto, próximo partido, patrocinio) */
.h2-tile { position: relative; display: flex; flex-direction: column; gap: var(--space-1); padding: var(--space-3); border-radius: var(--radius-card); background: var(--card-soft); }
.h2-tt { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1.08; letter-spacing: -.01em; }
.h2-tag--sq { display: flex; align-items: center; gap: var(--space-1); }
.h2-tag--sq::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--pk-azul); }
.h2-tplay { display: inline-grid; place-items: center; width: 28px; height: 28px; margin-right: 8px; vertical-align: 2px; border-radius: var(--radius-round); background: var(--brand-600); color: var(--white); }
.h2-tplay .icon { width: var(--icon-sm); height: var(--icon-sm); translate: 1px 0; }
.h2-tile .h2-tt a { display: block; }
.h2-vs { display: flex; align-items: center; gap: var(--space-2); padding: var(--space-1) 0; }
.h2-vs-crest { width: 48px; height: 48px; object-fit: contain; }
.h2-vs-x { color: var(--gray-700); font-family: var(--font-display); font-stretch: 75%; font-size: 1.5rem; }
.h2-tile .btn { align-self: flex-start; margin-top: var(--space-1); }
.h2-tile--ad { background: var(--gray-50); }
.h2-adl { color: var(--gray-600); font-size: var(--fs-meta); line-height: 1.3; }
.h2 .h2-ada { margin-top: auto; align-self: flex-start; }

/* ---------- Junior: marcador compacto y carril (rojo solo aquí) ---------- */
.h2-jr .h2-lt::before { background: var(--junior-600); }
.h2-jr .h2-tag--sq::before { background: var(--junior-600); }
.h2-jr .h2-play, .h2-jr .h2-tplay { background: var(--junior-600); }
.h2-mbar { display: grid; gap: var(--space-2); margin-bottom: var(--space-3); padding: var(--space-3); border-radius: var(--radius-card); background: var(--brand-900); color: var(--white); }
.h2-mb-a { display: grid; gap: var(--space-1); justify-items: start; }
.h2-jr .h2-mb-tag { padding: 4px 12px; border-radius: var(--radius-round); background: var(--junior-600); color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.h2-mb-t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1.05; letter-spacing: -.01em; }
.h2-mbar :where(a, button):focus-visible { outline-color: var(--white); }
.h2-mb-m { color: var(--brand-300); font-size: var(--fs-meta); line-height: 1.4; }
.h2-mb-s { display: flex; align-items: center; gap: var(--space-2); }
.h2-mb-team { display: inline-flex; align-items: center; gap: 10px; font-size: var(--fs-body); }
.h2-mb-crest { width: 40px; height: 40px; object-fit: contain; }
.h2-mb-n { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 3.5rem; line-height: 1; font-variant-numeric: tabular-nums; color: var(--brand-300); }
.h2-mb-n.is-win { color: var(--white); }
.h2-mb-x { width: 12px; height: 2px; background: var(--brand-300); }
.h2-mb-f { display: flex; gap: var(--space-3); }
.h2-mb-f li { display: grid; }
.h2-mb-fn { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; }
.h2-mb-fl { color: var(--brand-300); font-size: var(--fs-meta); line-height: 1.3; }
.h2-mb-go .btn { width: 100%; }

/* ---------- La fecha: resultados, mercado y tabla ---------- */
.h2-res { display: grid; gap: 8px; padding: 12px 16px; border-radius: var(--radius-media); background: var(--card-soft); color: var(--gray-900); }
.h2-res.is-jr { background: var(--brand-100); }
.h2-res:hover .tira__name { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.h2-data { display: grid; grid-template-columns: minmax(0, 1fr); column-gap: var(--grid-gap-lg); }
.h2-mk { position: relative; display: flex; flex-direction: column; gap: var(--space-1); padding: var(--space-3) 20px; border-radius: var(--radius-card); background: var(--card-soft); }
.h2-mk-c { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-600); }
.h2-mk-crest { width: 40px; height: 40px; object-fit: contain; }
.h2-mk-r { display: flex; align-items: center; gap: 6px; color: var(--gray-700); font-size: var(--fs-meta); line-height: 1.3; }
.h2-mk-r .icon { color: var(--brand-600); }
.h2-mk-s { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: var(--space-1); margin-top: auto; padding-top: var(--space-1); font-size: var(--fs-meta); line-height: 1.3; }
.h2-st { display: inline-flex; align-items: center; gap: 6px; color: var(--gray-900); font-weight: var(--fw-medium); }
.h2-st::before { content: ""; width: 8px; height: 8px; background: var(--gray-400); }
.h2-st--talks::before { background: var(--pk-celeste); }
.h2-st--closed::before { background: var(--brand-600); }
.h2-mk-d { display: inline-flex; align-items: center; gap: 4px; color: var(--gray-600); }
.h2-table { padding-top: var(--space-6); }
.h2-table .rail-module__title { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.875rem; line-height: 1.05; }
.h2-table .standings-legend, .h2-table .source-note { margin-top: var(--space-1); color: var(--gray-700); font-size: var(--fs-meta); }
.h2-table thead :is(th, abbr) { font-size: var(--fs-meta); }
.h2-break :is(.ad-slot__label, .ad-slot__cta) { font-size: var(--fs-meta); }
@media (max-width: 1023px) { .h2-table tbody tr:nth-child(n + 9):not(.is-selected) { display: none; } }

/* ---------- Selección (amarillo solo aquí) ---------- */
.h2-sel { --sel-300: #FCD116; }
.h2-sel .h2-lt::before, .h2-sel .h2-tag--sq::before { background: var(--sel-300); }
.h2-sel .h2-tile--sel { background: var(--sel-300); color: var(--gray-900); }
.h2-sel .h2-tile--sel .h2-meta--ink { color: var(--gray-900); }
.h2-sel .h2-tile--sel .h2-tt { font-size: 2.25rem; }

/* ---------- Publicidad ---------- */
.h2-break { display: grid; justify-items: center; padding-top: var(--space-8); }

/* ---------- M4 · Banda del programa: marino del paquete, canto irregular arriba y abajo ---------- */
.h2-show { margin-top: var(--space-8); padding: var(--space-8) 0 var(--space-6); background: var(--pk-marino); color: var(--white); clip-path: TORN; }
.h2-show .h2-lt::before { background: var(--pk-celeste); }
.h2-show :where(a, button):focus-visible, .h2-show .h2-vp:focus-visible { outline-color: var(--white); }
.h2-show .h2-note { color: var(--brand-300); }
.h2-seg { position: relative; display: flex; flex-direction: column; gap: var(--space-1); padding: var(--space-3); border-radius: var(--radius-card); background: var(--pk-hondo); color: var(--white); }
.h2-seg-h { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 3.5rem; line-height: 1; color: var(--pk-celeste); font-variant-numeric: tabular-nums; }
.h2-seg-t { font-size: var(--fs-standfirst); font-weight: var(--fw-medium); line-height: 1.3; }
.h2-seg-d { color: var(--brand-300); font-size: var(--fs-meta); line-height: 1.4; }
.h2-seg :is(.h2-dots, .h2-diag) { margin-top: auto; padding-top: var(--space-2); color: var(--pk-celeste); }
.h2-seg--host { padding: 8px 8px var(--space-3); }
.h2-seg--host > :not(.h2-seg-ph) { margin-inline: var(--space-2); }
.h2-seg-ph { position: relative; aspect-ratio: 4 / 3; overflow: hidden; border-radius: var(--radius-media); }
.h2-seg-ph .h2-img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h2-name { position: absolute; left: 12px; bottom: 12px; padding: 4px 10px; background: var(--pk-azul); color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.h2-days { display: flex; gap: 6px; }
.h2-days li { display: grid; place-items: center; width: 28px; height: 28px; border-radius: var(--radius-round); background: var(--pk-marino); color: var(--brand-300); font-size: var(--fs-meta); }
.h2-days li.is-on { background: var(--pk-celeste); color: var(--pk-hondo); }
.h2-days abbr { text-decoration: none; }
.h2-seg--go { padding-right: var(--space-6); }
.h2-go-i { display: grid; place-items: center; width: var(--touch-min); height: var(--touch-min); margin-bottom: var(--space-2); border-radius: var(--radius-round); background: var(--pk-azul); }
.h2-go-a { position: absolute; top: var(--space-3); right: var(--space-3); color: var(--brand-300); }
.h2-seg--go:hover .h2-seg-t { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }

/* ---------- Tamaños ---------- */
@media (min-width: 600px) {
  .h2-vp--wide { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 2 * var(--h2-gap)) / 2.4); }
  .h2-vp--seg { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 2 * var(--h2-gap)) / 2.6); }
  .h2-vp--tall { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 3 * var(--h2-gap)) / 3.5); }
  .h2-vp--mk { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 2 * var(--h2-gap)) / 2.4); }
}
@media (min-width: 768px) {
  .h2-hero { padding-top: 96px; }
  .h2 .h2-h { font-size: 3.5rem; }
  .h2-info { grid-template-columns: minmax(0, 1fr) auto; align-items: end; column-gap: var(--space-4); }
  .h2-acts .h2-cta { width: auto; }
  .h2-eps { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h2-ep { grid-template-columns: minmax(0, 1fr); }
  .h2-now { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h2-now-c + .h2-now-c { border-top: 0; }
  .h2-now-c:nth-child(n + 3) { border-top: 1px solid var(--brand-100); }
  .h2-lt { font-size: 2.25rem; }
  .h2-count { order: 0; flex: 0 1 auto; margin-right: auto; }
  .h2-lh:has(.h2-count) .h2-lt { margin-right: 0; }
  .h2-mbar { grid-template-columns: minmax(0, 1fr) auto; grid-template-areas: "a s" "f go"; align-items: center; column-gap: var(--space-4); }
  .h2-mb-a { grid-area: a; }
  .h2-mb-s { grid-area: s; }
  .h2-mb-f { grid-area: f; }
  .h2-mb-go { grid-area: go; justify-self: end; }
  .h2-mb-go .btn { width: auto; }
}
@media (min-width: 1024px) {
  .h2-hgrid { grid-template-columns: repeat(12, minmax(0, 1fr)); row-gap: var(--space-5); }
  .h2-stage { grid-column: 1 / 9; }
  .h2-queue { grid-column: 9 / 13; }
  .h2-now { grid-column: 1 / -1; grid-template-columns: auto minmax(0, 1fr) minmax(0, 1fr) auto; }
  .h2-now-c { padding: var(--space-2) var(--space-3); }
  .h2-now-c:first-child { padding-left: 0; }
  .h2-now-c:last-child { padding-right: 0; }
  .h2-now-c:nth-child(n + 3) { border-top: 0; }
  .h2-now-c + .h2-now-c { border-left: 1px solid var(--brand-100); }
  .h2 .h2-h { font-size: 3.25rem; }
  .h2-eps { grid-template-columns: minmax(0, 1fr); }
  .h2-ep { grid-template-columns: 112px minmax(0, 1fr); }
  .h2-ep-t { font-size: 1.125rem; }
  .h2-marks { display: flex; }
  .h2-marks .h2-dots { display: none; }
  .h2-filter { margin-inline: 0; padding-inline: 0; }
  .h2-lane { padding-top: var(--space-8); }
  .h2-arrows { display: flex; }
  .h2-vp--wide { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 3 * var(--h2-gap)) / 4); }
  .h2-vp--seg { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 3 * var(--h2-gap)) / 4); }
  .h2-vp--tall { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 4 * var(--h2-gap)) / 5); }
  .h2-vp--res { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 2 * var(--h2-gap)) / 3); }
  .h2-vp--mk { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 2 * var(--h2-gap)) / 2.4); }
  .h2-mbar { padding: var(--space-3) var(--space-4); }
  .h2-data { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h2-data > .h2-dcol { grid-column: 1 / 9; grid-row: 1; min-width: 0; }
  .h2-data > .h2-table { grid-column: 9 / 13; grid-row: 1; padding-top: var(--space-8); }
  .h2-table .standings-scroll { max-height: 420px; overflow-y: auto; }
  .h2-mkt { padding-top: var(--space-6); }
  .h2-show { margin-top: var(--space-10); padding: var(--space-10) 0 var(--space-8); }
}
@media (min-width: 1024px) and (hover: none) { .h2-arrows { display: none; } }
@media (min-width: 1280px) {
  .h2-stage { grid-column: 1 / 10; }
  .h2-queue { grid-column: 10 / 13; }
  .h2 .h2-h { font-size: 3.75rem; }
  .h2-ep { grid-template-columns: 96px minmax(0, 1fr); }
  .h2-marks .h2-dots { display: block; }
  .h2-mbar { grid-template-columns: minmax(0, 1fr) auto auto auto; grid-template-areas: "a s f go"; column-gap: var(--space-5); }
  .h2-vp--res { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 3 * var(--h2-gap)) / 4); }
  .h2-vp--mk { --h2-w: calc((100cqi - 2 * var(--h2-pad) - 2 * var(--h2-gap)) / 3); }
}
.h2 .h2-track > li[hidden], .h2 [data-h2-group][hidden], .h2 .h2-filter[hidden] { display: none; }
'''.replace("TORN", TORN)

MOTION = '''
@media (prefers-reduced-motion: no-preference) {
  .h2 .h2-h .hs-w > span { animation: h2-rise .7s var(--ease-out) both; animation-delay: calc(var(--i) * 50ms + 60ms); }
  .h2 .h2-h .hs-key::before { animation: h2-strip .5s var(--ease-out) .5s both; }
  @keyframes h2-rise { from { transform: translateY(105%); } }
  @keyframes h2-strip { from { transform: scaleX(0); } }
  .h2-ring { transform-box: fill-box; transform-origin: center; animation: h2-sonar 6s cubic-bezier(.25, .6, .3, 1) infinite both; }
  .h2-ring:nth-child(2) { animation-delay: -2s; }
  .h2-ring:nth-child(3) { animation-delay: -4s; }
  @keyframes h2-sonar { 0% { transform: scale(.22); opacity: 0; } 15% { opacity: 1; } 100% { transform: scale(1); opacity: 0; } }
  html[data-aire="si"] .h2-now-k::before { animation: h2-blink 2.4s ease-in-out infinite; }
  @keyframes h2-blink { 50% { opacity: .35; } }
  .h2-media > .h2-img, .h2-seg-ph .h2-img { transition: transform var(--dur-base) var(--ease-out); }
  .h2-card:hover .h2-media > .h2-img { transform: scale(1.03); }
  .h2-chip { transition: background-color var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out); }
  .h2-poster .play { transition: transform var(--dur-base) var(--ease-out); }
  .h2-poster:hover .play { transform: scale(1.06); }
}
'''

SCRIPT = '''<script>
/* Home 2 «Plataforma»: carriles con flechas y filtro por tema. Corre después de main.js (que fija data-aire y
   carga el reproductor de la portada en [data-hero-player]). */
document.addEventListener('DOMContentLoaded', function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var syncs = [];
  document.querySelectorAll('[data-h2-lane]').forEach(function (lane) {
    var vp = lane.querySelector(':scope .h2-vp');
    if (!vp) return;
    var prev = lane.querySelector('[data-h2-prev]'), next = lane.querySelector('[data-h2-next]');
    function sync() {
      var max = vp.scrollWidth - vp.clientWidth;
      lane.classList.toggle('is-static', max <= 2);
      if (prev) prev.disabled = vp.scrollLeft <= 2;
      if (next) next.disabled = vp.scrollLeft >= max - 2;
    }
    function step(d) {
      var li = Array.prototype.filter.call(vp.querySelectorAll('.h2-track > li'), function (x) { return !x.hidden; });
      if (!li.length) return;
      var w = li[0].getBoundingClientRect().width;
      var gap = parseFloat(getComputedStyle(vp.firstElementChild).columnGap) || 0;
      var n = Math.max(1, Math.floor((vp.clientWidth + gap) / (w + gap)));
      vp.scrollBy({ left: d * n * (w + gap), behavior: reduce.matches ? 'auto' : 'smooth' });
    }
    if (prev) prev.addEventListener('click', function () { step(-1); });
    if (next) next.addEventListener('click', function () { step(1); });
    vp.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();
    syncs.push(sync);
  });
  var bar = document.querySelector('[data-h2-filter]');
  if (!bar) return;
  bar.hidden = false;
  var live = document.querySelector('[data-h2-live]');
  var groups = document.querySelectorAll('[data-h2-group]');
  bar.addEventListener('click', function (e) {
    var b = e.target.closest('[data-h2-tema]');
    if (!b) return;
    var t = b.getAttribute('data-h2-tema');
    bar.querySelectorAll('[data-h2-tema]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
    groups.forEach(function (g) {
      var all = t === 'todo' || (g.getAttribute('data-temas') || '').split(' ').indexOf(t) > -1;
      var shown = all;
      g.querySelectorAll('[data-h2-item]').forEach(function (it) {
        var ok = all || (it.getAttribute('data-temas') || '').split(' ').indexOf(t) > -1;
        it.hidden = !ok;
        if (ok) shown = true;
      });
      g.hidden = !shown;
      g.querySelectorAll('.h2-vp').forEach(function (vp) { vp.scrollLeft = 0; });
    });
    syncs.forEach(function (s) { s(); });
    if (live) live.textContent = b.textContent;
  });
});
</script>
'''

# ============================================================================ comprobaciones
HEX = {"white": "#FFFFFF", "brand-50": "#EDF2F7", "brand-100": "#D8E3ED", "brand-300": "#9FBAD3", "brand-600": "#294D6E", "brand-700": "#203E5A",
       "brand-800": "#183148", "brand-900": "#0F2133", "gray-50": "#F4F6F8", "gray-600": "#52606D", "gray-700": "#3B4856", "gray-900": "#111C27",
       "junior-600": "#C8202F", "junior-700": "#A5192A", "sel-300": "#FCD116", "pk-marino": "#09233C", "pk-hondo": "#041934", "pk-azul": "#1B5A83",
       "pk-celeste": "#2B94CE"}


def lum(h):
    h = HEX.get(h, h).lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def cr(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)


PAIRS = [
    ("Hero", "titular gray-900 sobre papel", "gray-900", "white", 4.5),
    ("Hero", "«nadie» blanco sobre la tira pk-azul", "white", "pk-azul", 4.5),
    ("Hero", "meta gray-700 sobre papel", "gray-700", "white", 4.5),
    ("Cola", "fecha blanca sobre tesela marino", "white", "pk-marino", 4.5),
    ("Cola", "duración gray-600 sobre papel", "gray-600", "white", 4.5),
    ("Ahora", "rótulo brand-700 sobre papel", "brand-700", "white", 4.5),
    ("Filtro", "chip brand-700 sobre brand-50", "brand-700", "brand-50", 4.5),
    ("Filtro", "chip activo blanco sobre brand-800", "white", "brand-800", 4.5),
    ("Tarjetas", "meta gray-600 sobre papel", "gray-600", "white", 4.5),
    ("Teselas", "meta gray-600 sobre azul suave", "gray-600", "brand-50", 4.5),
    ("Teselas", "titular gray-900 sobre azul suave", "gray-900", "brand-50", 4.5),
    ("Duración", "blanco sobre pk-hondo", "white", "pk-hondo", 4.5),
    ("Junior", "titular blanco sobre brand-900", "white", "brand-900", 4.5),
    ("Junior", "meta brand-300 sobre brand-900", "brand-300", "brand-900", 4.5),
    ("Junior", "rótulo blanco sobre junior-600", "white", "junior-600", 4.5),
    ("Junior", "botón blanco sobre junior-700", "white", "junior-700", 4.5),
    ("Junior", "botón blanco sobre junior-600 (próximo partido)", "white", "junior-600", 4.5),
    ("Resultados", "gray-600 sobre brand-100 (partido de Junior)", "gray-600", "brand-100", 4.5),
    ("Selección", "tinta gray-900 sobre amarillo", "gray-900", "sel-300", 4.5),
    ("Publicidad", "gray-600 sobre gray-50", "gray-600", "gray-50", 4.5),
    ("Programa", "blanco sobre pk-hondo", "white", "pk-hondo", 4.5),
    ("Programa", "brand-300 sobre pk-hondo", "brand-300", "pk-hondo", 4.5),
    ("Programa", "hora pk-celeste sobre pk-hondo (texto grande)", "pk-celeste", "pk-hondo", 3),
    ("Programa", "nota brand-300 sobre pk-marino", "brand-300", "pk-marino", 4.5),
    ("Programa", "rótulo blanco sobre pk-azul", "white", "pk-azul", 4.5),
    ("Programa", "día activo pk-hondo sobre pk-celeste", "pk-hondo", "pk-celeste", 4.5),
    ("Programa", "día inactivo brand-300 sobre pk-marino", "brand-300", "pk-marino", 4.5),
    ("Programa", "foco blanco sobre marino", "white", "pk-marino", 3),
    ("Barra flotante", "blanco sobre brand-800", "white", "brand-800", 4.5),
]


def rules(css):
    return re.findall(r"([^{}]+)\{([^{}]*)\}", css)


class Texts(HTMLParser):
    """Nodos de texto (visibles y ocultos para lectores), sin script, style ni svg."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip, self.out = 0, []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "svg"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg"):
            self.skip -= 1

    def handle_data(self, data):
        t = re.sub(r"\s+", " ", data).strip()
        if not self.skip and t:
            self.out.append(t)


def norm(s):
    return re.sub(r"\s+", " ", htmlmod.unescape(s)).strip()


def check(page, main, css):
    errs = []
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    if re.search(r"[—–]", visible) or re.search(r"[—–]", css + SCRIPT + main):
        errs.append("raya larga (— o –)")
    for bad in ("<b>", "<b ", "<strong", "<em>", "<em ", "<i>", "<i "):
        if bad in main:
            errs.append(f"«{bad}» en el contenido")
    tp = Texts()
    tp.feed(main)
    texts = tp.out
    for t in texts:
        for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{3,}\b", t):
            if w not in ("FIFA",):
                errs.append(f"mayúsculas sostenidas: «{w}» en «{t}»")
    # Textos: todos de la Home (o rótulos de interfaz declarados)
    body = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|<svg.*?</svg>", "", SRC, flags=re.S)
    home_a, home_b = norm(re.sub(r"<[^>]+>", "", body)), norm(re.sub(r"<[^>]+>", " ", body))
    nuevos = set()
    for t in texts:
        if re.fullmatch(r"[\s·:,.]*", t):
            continue
        if t in home_a or t in home_b:
            continue
        if t in UI_APPROVED or t in UI_NEW:
            nuevos.add(t)
            continue
        errs.append(f"texto que no está en la Home: «{t}»")
    # CSS
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "fw-bold", "fw-black", "fw-semibold", "gradient(", "blur(", "backdrop-filter",
                "drop-shadow", "text-shadow", "box-shadow", "mix-blend", "rgba(", "hsla(", "color-mix", "!important", "#000", "--live-", "font:"):
        if bad in low:
            errs.append(f"«{bad}» en el CSS")
    allowed_hex = {"#FCD116"}
    for h in re.findall(r"#[0-9A-Fa-f]{3,8}\b", css):
        if h.upper() not in allowed_hex:
            errs.append(f"color literal fuera de tokens: {h}")
    outside = css.replace(MOTION, "")
    if re.search(r"\banimation\b|@keyframes|\btransition\b", outside):
        errs.append("movimiento fuera del bloque prefers-reduced-motion")
    for sel, decl in rules(css):
        s = sel.strip()
        if ("--junior-" in decl or "btn--jr" in s) and "h2-jr" not in s:
            errs.append(f"rojo de Junior fuera de su módulo: {s}")
        if ("--sel-" in decl or "#FCD116" in decl.upper()) and "h2-sel" not in s:
            errs.append(f"amarillo de la Selección fuera de su módulo: {s}")
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight" and v not in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"):
                errs.append(f"peso {v}: {s}")
            if prop == "font-size" and not ((v.startswith("var(--fs-") and v != "var(--fs-label)") or (v.endswith("rem") and float(v[:-3]) >= .875)):
                errs.append(f"texto < 14 px: {s} {v}")
            if prop.startswith("border") and not prop.startswith("border-radius") and v not in ("0", "none", "1px solid var(--brand-100)"):
                errs.append(f"borde de color: {s} {prop}: {v}")
            if prop == "border-radius" and not (v.startswith("var(--radius-") or v in ("0", "50%")):
                errs.append(f"radio fuera de tokens: {s} {v}")
            if "filter" in prop and not (prop == "filter" and v == "none"):
                errs.append(f"filtro: {s}")
            if prop in ("transform", "scale", "rotate", "translate", "clip-path") and any(x in s for x in ("h2-frame", "iframe")) and ".play" not in s:
                errs.append(f"el video se gira, escala o recorta: {s}")
    scr = re.search(r"\.h2-frame > :is\(iframe, \.h2-poster\) \{([^}]*)\}", css)
    d = dict((k.strip(), v.strip()) for k, v in re.findall(r"([a-z-]+)\s*:\s*([^;]+)", scr.group(1))) if scr else {}
    if not (d.get("width") == "100%" and d.get("height") == "auto" and d.get("aspect-ratio") == "16 / 9"):
        errs.append(f"la pantalla no es 16:9 al 100 %: {d}")
    for sel, decl in rules(css):
        if "iframe" in sel and re.search(r"(width|height|inset|aspect-ratio)\s*:", decl) and not sel.strip().endswith(":is(iframe, .h2-poster)"):
            errs.append(f"otra regla dimensiona el iframe: {sel.strip()}")
    if PLAYER_ATTRS not in main or "data-hero-poster" not in main:
        errs.append("el reproductor no usa los ganchos de main.js §8")
    # Rojo y amarillo solo en su módulo (HTML)
    jr = re.search(r'<section class="h2-lane h2-jr".*?</section>', main, flags=re.S).group(0)
    sel_s = re.search(r'<section class="h2-lane h2-sel".*?</section>', main, flags=re.S).group(0)
    rest = main.replace(jr, "").replace(sel_s, "")
    for bad in ("btn--jr", "--junior-", "--sel-", "FCD116"):
        if bad in rest:
            errs.append(f"«{bad}» fuera del módulo de Junior o de la Selección")
    if 'style="' in re.sub(r'style="--(focus|i|d):\s?[^"]*"', "", main):
        errs.append("estilo en línea en el contenido")
    # Fotos: una sola vez (los escudos y logos pueden repetirse)
    seen = {}
    for src in re.findall(r'<img[^>]+src="([^"]+)"', main):
        nm = src.rsplit("/", 1)[-1]
        if nm.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[nm] = seen.get(nm, 0) + 1
    errs += [f"la foto {nm} sale {c} veces" for nm, c in seen.items() if c > 1]
    # Enlaces
    if 'href="#"' in page:
        errs.append('hay un href="#"')
    ids = set(re.findall(r'\bid="([^"]+)"', page))
    for href in re.findall(r'href="([^"]+)"', page):
        if href.startswith(("http", "mailto:", "tel:", "data:")):
            continue
        if href.startswith("#"):
            if href[1:] not in ids:
                errs.append(f"ancla rota: {href}")
            continue
        f = href.split("#")[0].split("?")[0]
        if f and not (OUT / f).resolve().exists():
            errs.append(f"enlace roto: {href}")
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        if f'id="i-{nm}"' not in page:
            errs.append(f"icono {nm} sin símbolo")
    if len(re.findall(r"<h1[\s>]", page)) != 1:
        errs.append("la página no tiene exactamente un h1")
    if len(set(re.findall(r'\bid="([^"]+)"', page))) != len(re.findall(r'\bid="([^"]+)"', page)):
        errs.append("ids repetidos")
    return errs, sorted(nuevos)


# ============================================================================ medición en Chrome sin ventana
MEASURE_JS = r"""<script>
window.addEventListener('load', function () { setTimeout(function () {
  var de = document.documentElement, main = document.querySelector('main');
  var res = {vw: innerWidth, sw: de.scrollWidth, cw: de.clientWidth, small: [], tiny: [], lanes: []};
  function vis(el) { var r = el.getBoundingClientRect(); if (!r.width || !r.height) return false;
    for (var e = el; e; e = e.parentElement) { if (e.hidden || e.classList.contains('visually-hidden')) return false;
      var cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return false; } return true; }
  main.querySelectorAll('a, button, [tabindex="0"]').forEach(function (el) {
    if (!vis(el)) return;
    var t = el.closest('.h2-card, .h2-tile, .h2-mk, .h2-ep') && /h2-link|h2-ep-t/.test(el.className) ? el.closest('.h2-card, .h2-tile, .h2-mk, .h2-ep') : el;
    if (el.closest('.standings-scroll') && el.tagName === 'A') return;
    var r = t.getBoundingClientRect();
    if (r.width < 43.5 || r.height < 43.5) res.small.push([el.className || el.tagName, (el.textContent || '').trim().slice(0, 40), Math.round(r.width), Math.round(r.height)]);
  });
  var w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
  var n; while ((n = w.nextNode())) { if (!n.textContent.trim()) continue; var p = n.parentElement;
    if (!vis(p) || p.closest('svg')) continue; var fs = parseFloat(getComputedStyle(p).fontSize);
    if (fs < 14) res.tiny.push([p.className || p.tagName, n.textContent.trim().slice(0, 30), fs]); }
  main.querySelectorAll('.h2-vp').forEach(function (vp) { var tr = vp.firstElementChild.firstElementChild;
    res.lanes.push([vp.id, Math.round(vp.clientWidth), tr ? Math.round(tr.getBoundingClientRect().width) : 0, vp.scrollWidth > vp.clientWidth + 2]); });
  var pre = document.createElement('pre'); pre.id = 'medidas'; pre.textContent = JSON.stringify(res); document.body.appendChild(pre);
}, 600); });
</script>
"""
WIDTHS = (1440, 1024, 768, 375)


def chrome(args, timeout=120):
    return subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars", "--no-first-run",
                           "--virtual-time-budget=6000"] + args, capture_output=True, text=True, timeout=timeout)


def measure(page_html, shots=False):
    if os.environ.get("SIN_NAVEGADOR") == "1":
        print("aviso: medición en Chrome saltada (SIN_NAVEGADOR=1)")
        return [], []
    assert Path(CHROME).exists(), "no encuentro Chrome (o usa SIN_NAVEGADOR=1)"
    tmp, wrap = OUT / "_medir-home-2.html", OUT / "_medir-home-2-marco.html"
    rows, errs = [], []
    try:
        tmp.write_text(page_html.replace("</body>", MEASURE_JS + "</body>", 1), encoding="utf-8")
        for w in WIDTHS:
            url = tmp.resolve().as_uri() + "?envivo=no"
            if w < 500:  # Chrome sin ventana no baja de 500 px: se mide dentro de un iframe de ese ancho
                wrap.write_text(f'<!doctype html><meta charset="utf-8"><body style="margin:0"><iframe id="f" src="{tmp.name}?envivo=no" '
                                f'style="width:{w}px;height:900px;border:0"></iframe><script>var t=setInterval(function(){{var d=document.getElementById("f").contentDocument;'
                                f'var m=d&&d.getElementById("medidas");if(m){{clearInterval(t);var p=document.createElement("pre");p.id="medidas";'
                                f'p.textContent=m.textContent;document.body.appendChild(p);}}}},100);</script>', encoding="utf-8")
                url = wrap.resolve().as_uri()
            out = chrome([f"--window-size={max(w, 500)},900", "--dump-dom", url]).stdout
            m = re.search(r'<pre id="medidas">(.*?)</pre>', out, flags=re.S)
            if not m:
                errs.append(f"no pude medir a {w} px")
                continue
            d = json.loads(htmlmod.unescape(m.group(1)))
            rows.append((w, d))
            if d["sw"] > d["cw"]:
                errs.append(f"{w} px: desborde horizontal de la página ({d['sw']} > {d['cw']})")
            errs += [f"{w} px: objetivo táctil {x[2]}×{x[3]} «{x[1]}» ({x[0]})" for x in d["small"]]
            errs += [f"{w} px: texto de {x[2]} px «{x[1]}» ({x[0]})" for x in d["tiny"]]
        if shots:
            sh = HERE / "capturas-home-2"
            sh.mkdir(exist_ok=True)
            tmp.write_text(page_html, encoding="utf-8")
            for w in WIDTHS:
                if w < 500:
                    wrap.write_text(f'<!doctype html><meta charset="utf-8"><body style="margin:0;background:#fff"><iframe src="{tmp.name}?envivo=no" '
                                    f'style="width:{w}px;height:9800px;border:0"></iframe>', encoding="utf-8")
                    chrome(["--window-size=500,9800", f"--screenshot={sh / f'home-2-{w}.png'}", wrap.resolve().as_uri()])
                else:
                    chrome([f"--window-size={w},7600", f"--screenshot={sh / f'home-2-{w}.png'}", tmp.resolve().as_uri() + "?envivo=no"])
            print(f"capturas en {sh}")
    finally:
        for f in (tmp, wrap):
            if f.exists():
                f.unlink()
    return rows, errs


# ============================================================================ salida
if __name__ == "__main__":
    errs = []
    for where, what, a, b, need in PAIRS:
        c = cr(a, b)
        if c < need:
            errs.append(f"contraste {where}, {what}: {c:.2f} (mín. {need})")
    main = body()
    css = CSS + MOTION
    head, tail = SRC[:M0], SRC[M1:]
    main_open = re.match(r"<main[^>]*>", SRC[M0:]).group(0)
    page = head + main_open + "\n" + main + tail
    page = page.replace("<body>", '<body class="h2-page">', 1)
    page = re.sub(r"<title>.*?</title>", "<title>Home 2 «Plataforma» (propuesta)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    page = page.replace("</body>", SCRIPT + "</body>", 1)
    page = fix_paths(page)
    e2, nuevos = check(page, fix_paths(main), css)
    errs += e2
    if errs:
        print("ERRORES:")
        for x in errs:
            print("  - " + x)
        sys.exit(1)
    (OUT / NAME).write_text(page, encoding="utf-8")
    print(f"ok {NAME}")
    print("rótulos de interfaz que no están en la Home: " + ", ".join(f"«{t}»" + (" (hero aprobado)" if t in UI_APPROVED else " (nuevo)") for t in nuevos))
    rows, merrs = measure(page, shots="--capturas" in sys.argv)
    for w, d in rows:
        print(f"  {w:>4} px: ancho útil {d['cw']}, documento {d['sw']}; carriles: "
              + ", ".join(f"{a[0].replace('-v', '')} {a[2]}px{' ↔' if a[3] else ''}" for a in d["lanes"]))
    if merrs:
        print("ERRORES DE MEDICIÓN:")
        for x in merrs:
            print("  - " + x)
        sys.exit(1)
    if rows:
        print("ok sin desborde horizontal, objetivos ≥ 44 px y texto ≥ 14 px en " + ", ".join(str(w) for w, _ in rows))
    if "--tabla" in sys.argv:
        for where, what, a, b, need in PAIRS:
            print(f"{where:15} {what:50} {cr(a, b):5.2f}:1 (mín. {need})")
