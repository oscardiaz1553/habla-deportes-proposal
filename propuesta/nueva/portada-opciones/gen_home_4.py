#!/usr/bin/env python3
"""Home entera, dirección 4 «Estudio»: html/nueva/opciones/home-4.html

El programa como marca. La Home se arma con bloques de color plano a todo el ancho que alternan con el papel:
marino del paquete (#09233C) en la apertura, rojo de Junior, azul del paquete (#1B5A83) para «El show de las
mañanas» y amarillo de la Selección, siempre con un bloque claro entre dos de color. Entre bloque y bloque, el
borde irregular de la casa (torn edge). Acentos del paquete: rejilla de puntos, círculos y diagonales. Titulares
enormes en Archivo 500 al 75 % como imagen, recuadros de nombre con la franja celeste y «cromos» (tarjetas de
álbum con número y banda) para las noticias, los fichajes, los capítulos del programa y los Shorts.

Orden: M1 apertura del programa (marino) · Fecha 19 + Últimas noticias en cromos (papel) · M3+M5 Junior (rojo) ·
L1 tabla + pauta lateral + L4 mercado en cromos de jugador (papel) · M4 El show de las mañanas (azul) · M6 Shorts
(papel) · M7 Selección (amarillo) · T-fc, T-eu, T-ex (papel) · pauta de cierre y pie (compartidos).

Datos: todo sale de la Home vigente (html/nueva/index.html, de solo lectura). El build falla si un texto visible
de la página nueva no está en la Home, si se repite una foto, si un enlace está roto o es «#», ante negritas,
mayúsculas sostenidas, cursivas, rayas, sombras, degradados, desenfoques, rojo o amarillo fuera de su módulo, y si
el reproductor no es 16:9 con el iframe al 100 %. Después abre la página en Chrome sin ventana (protocolo de
depuración, sin tocar el panel de navegador compartido) a 1440, 1024, 768 y 375 y falla ante desborde horizontal,
objetivos táctiles < 44 px, texto < 14 px, contraste por debajo de AA, pesos o estilos prohibidos y colores de
club fuera de su módulo. SIN_NAVEGADOR=1 salta esa parte (y lo dice). CAPTURAS=<carpeta> guarda capturas.

No toca la Home, nueva-src, los CSS compartidos, main.js ni otras opciones. No hace commit.
Uso: python3 propuesta/nueva/portada-opciones/gen_home_4.py"""
import html as H
import json
import os
import random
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
OUT = NUEVA / "opciones" / "home-4.html"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTHS = (1440, 1024, 768, 375)


# ============================================================================ utilidades
def ico(name, cls="icon"):
    assert f'id="i-{name}"' in SRC, f"icono {name} sin símbolo en el sprite"
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def foto(name, cls, alt=None, priority=False):
    """La etiqueta <img> de la Home para esa foto (medidas, punto focal y texto alternativo), con otra clase."""
    m = re.search(r'<img\b[^>]*\bsrc="assets/img/' + re.escape(name) + r'\.webp"[^>]*>', SRC)
    assert m, f"la foto {name} no está en la Home"
    a = dict(re.findall(r'([a-z-]+)="([^"]*)"', m.group(0)))
    alt = a.get("alt", "") if alt is None else alt
    style = f' style="{a["style"]}"' if "style" in a else ""
    load = ' fetchpriority="high"' if priority else ' loading="lazy"'
    return (f'<img class="{cls}" src="assets/img/{name}.webp" alt="{alt}" width="{a["width"]}" height="{a["height"]}"{style}{load} decoding="async">')


def segment(start, end):
    """Copia literal de un componente de la Home (tira de partidos, tabla, pauta)."""
    i = SRC.index(start)
    j = SRC.index(end, i) + len(end)
    return SRC[i:j]


def dots(cols, rows, gap=16, r=2, cls="h4-dots"):
    w, h = (cols - 1) * gap + 2 * r, (rows - 1) * gap + 2 * r
    c = "".join(f'<circle cx="{r + x * gap}" cy="{r + y * gap}" r="{r}"/>' for y in range(rows) for x in range(cols))
    return f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false">{c}</svg>'


def rings(cls="h4-rings", size=120):
    c = size / 2
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true" focusable="false" fill="none" stroke-width="2">'
            + "".join(f'<circle class="h4-ring" cx="{c}" cy="{c}" r="{c - 2 - i * (c / 3.4)}"/>' for i in range(3)) + "</svg>")


def diag(cls="h4-diag"):
    return (f'<svg class="{cls}" width="64" height="32" viewBox="0 0 64 32" aria-hidden="true" focusable="false" fill="none" stroke-width="2">'
            + "".join(f'<line x1="{x}" y1="32" x2="{x + 32}" y2="0"/>' for x in (0, 12, 24)) + "</svg>")


def torn(edge, n=48, depth=9.0, seed=7):
    """Canto irregular de la casa para la transición entre bloques (polígono en px sobre una franja de 12 px)."""
    r = random.Random(seed)
    xs = [100 * i / n for i in range(n + 1)]
    if edge == "top":   # franja por encima del bloque: el canto dentro, la base recta
        pts = [f"{x:.2f}% {round(r.uniform(0, depth), 1)}px" for x in xs] + ["100% 100%", "0% 100%"]
    else:               # franja por debajo: arriba recta, abajo el canto
        pts = ["0% 0%", "100% 0%"] + [f"{x:.2f}% calc(100% - {round(r.uniform(0, depth), 1)}px)" for x in reversed(xs)]
    return "polygon(" + ", ".join(pts) + ")"


def head(h2, hid, action="", cls=""):
    return f'<div class="h4-head {cls}"><h2 class="h4-h2" id="{hid}">{h2}</h2>{action}</div>'


def btn(text, href, kind="btn--primary", sr="", extra="", collapse=True, icon="arrow-right"):
    t = f'<span class="btn__txt">{text}</span>' if collapse else text
    s = f'<span class="visually-hidden">{sr}</span>' if sr else ""
    return f'<a class="btn {kind} btn--end {extra}" href="{href}">{t}{s}{ico(icon)}</a>'


# ============================================================================ datos (copiados de la Home vigente)
TITLE = "El refuerzo de Junior que nadie esperaba"
NEWS = [  # categoría, hora (datetime, texto), enlace, titular, foto o escudo
    ("Selección", "2026-11-06T15:10-05:00", "Hace 5 horas", "articulo.html", "La lista para Perú y Chile: cinco novedades y una ausencia que se discute", "seleccion-once", None),
    ("Fichajes", "2026-11-06T12:00-05:00", "Hace 8 horas", "mercado.html", "Junior negocia un extremo con pasado europeo: qué está firmado y qué no", "junior-plantel-trofeo", None),
    ("Datos", "2026-11-06T09:30-05:00", "Hace 11 horas", "datos.html#posiciones", "Junior, 14.º con 22 puntos: las cuatro cifras que explican su momento", "junior-escudo-bandera", None),
    ("Rival de Junior", None, "Hace 12 horas", "articulo.html", "Nacional lidera la Liga con 36 puntos: qué lo sostiene arriba", None, "escudo-nacional"),
    ("Selección", None, "Hace 14 horas", "partido.html", "Colombia vs. Perú: horario, canal y dónde verlo", None, "escudo-colombia"),
    ("Fichajes", None, "Ayer", "mercado.html", "Millonarios y Tolima, en la carrera por un delantero con pasado europeo", None, "escudo-millonarios"),
    ("Liga BetPlay", None, "Hace 2 días", "datos.html#resultados", "Fecha 19: los diez partidos del 12 al 14 de noviembre", None, "escudo-america"),
    ("Liga BetPlay", None, "Ayer", "datos.html#posiciones", "Medellín, quinto con 29 puntos: la pelea por quedar entre los ocho", None, "escudo-medellin"),
]
RUNDOWN = [("10:00", "Apertura y titulares", "Lo que pasó anoche y lo que se juega hoy"),
           ("10:30", "Junior en primer plano", "Análisis, plantel y la previa del próximo partido"),
           ("11:00", "Selección y mercado", "Convocatoria, rivales y fichajes"),
           ("11:30", "El debate de los oyentes", "Llamadas y mensajes al aire hasta las 12:00 m.")]
NOTE_PGM = "Horario y escaleta según el programa; títulos, duraciones y partido del martes: dato de ejemplo."
ARCHIVE = [("2026-11-13", "Vie 13 nov", "Viernes de mercado: los nombres que suenan para 2027", "1:54:02"),
           ("2026-11-12", "Jue 12 nov", "Pasto 0, Junior 1: la lectura del partido", "1:58:40"),
           ("2026-11-11", "Mié 11 nov", "Día de partido: la previa de Pasto vs. Junior", "1:49:15")]
JF_LIST = [("Hinchada", "articulo.html", "Barranquilla rojiblanca: el barrio que llega al estadio desde las 3:00 p. m.", "Hace 6 horas", False),
           ("Plantel", "articulo.html", "Los once que más minutos suman en la Liga y por qué importa", "Hace 9 horas", False),
           ("Hinchada", "video.html", "El Metropolitano antes del clásico, en primera persona", "15 min", True),
           ("Tabla", "datos.html#posiciones", "Seis puntos del octavo: las cuentas de Junior para meterse entre los ocho", "Ayer", False)]
MARKET = [  # estado, clase, fecha (datetime, texto), nombre, de, a, escudo de, escudo a, llega a Junior
    ("Negociando", "talks", "2026-11-05", "Ayer", "Jhon Mosquera", "Medellín", "Junior", "escudo-medellin", "escudo-junior", True),
    ("Cerrado", "closed", "2026-11-04", "Mié 4 nov", "Kevin Arboleda", "Tolima", "Junior", "escudo-tolima", "escudo-junior", True),
    ("Rumor", "rumor", "2026-11-02", "Lun 2 nov", "Mateo Sosa", "Millonarios", "Junior", "escudo-millonarios", "escudo-junior", True),
    ("Negociando", "talks", "2026-10-30", "Vie 30 oct", "Yair Palacios", "América", "Medellín", "escudo-america", "escudo-medellin", False),
    ("Cerrado", "closed", "2026-10-28", "Mié 28 oct", "Dylan Ortega", "Medellín", "Millonarios", "escudo-medellin", "escudo-millonarios", False),
]
SHORTS = [("seleccion-tecnico-zona", "0:44", 44, "", "Qué significa «oxigenar» una lista"),
          ("banderas-junior-millonarios", "0:48", 48, "", "Tres datos de la Fecha 19 en menos de un minuto"),
          ("banderas-colombia-peru", "0:33", 33, "", "Así se prepara la hinchada para Colombia vs. Perú"),
          ("seleccion-derrota", "0:19", 19, "Pregunta del día: ", "¿Qué lateral izquierdo quieres ver?"),
          ("invitado-estudio", "0:36", 36, "", "¿Titular o suplente? El debate del extremo")]
FC_CARDS = [("tema-fc-1", "Previa", "articulo.html", "Tolima y América se miran en la zona media: la Fecha 20 los empareja",
             "Los dos llegan con rachas opuestas al sábado en Ibagué; lo que se juegan en la lucha por los cuadrangulares.", "2026-11-06T06:30-05:00", "Hace 5 horas", "4 min de lectura"),
            ("tema-fc-2", "Táctica", "articulo.html", "Millonarios y Medellín cierran la fecha con un duelo de contrastes",
             "Uno defiende de más, el otro ataca de más. El domingo se mide cuál idea rinde mejor.", "2026-11-05", "Ayer", "5 min de lectura"),
            (None, "Video", "video.html", "La mesa elige al técnico revelación del semestre en la Liga",
             "Tres candidatos, una votación y una discusión que se fue de las manos.", "2026-11-04", "Mié 4 nov", "24 min")]
EU = dict(sid="t-eu", mod="T-eu", name="Europa", href="noticias.html?tema=europa", lead="tema-eu-3", tag="Análisis",
          title=("Un grande de Inglaterra pierde el ", "liderato", ": tres razones del tropiezo"),
          dek="Una racha de cuatro partidos sin ganar y un problema de salida que el rival supo explotar.", dt="2026-11-05", when="Ayer", read="5 min de lectura", place=None,
          rows=[("tema-eu-1", "articulo.html", "El clásico de España que se decide por las bandas", None, "2026-11-03", "Mar 3 nov", "6 min de lectura"),
                ("tema-eu-2", "articulo.html", "Qué se espera de la Champions esta semana: cinco partidos para no perderse", None, "2026-11-02", "Lun 2 nov", "4 min de lectura"),
                (None, "video.html", "Europa en diez minutos: lo que dejó el fin de semana", None, "2026-11-02", "Lun 2 nov", "11 min")])
EX = dict(sid="t-ex", mod="T-ex", name="Colombianos en el exterior", href="noticias.html?tema=colombianos-exterior", lead="tema-ex-1", tag="Portugal",
          title=("El extremo colombiano que gana ", "minutos", " en un club de Portugal"),
          dek="Pasó de suplente a titular en tres semanas. Lo que cambió en su rol y lo que le pide el entrenador.", dt="2026-11-05", when="Ayer", read="4 min de lectura", place="Portugal",
          rows=[("tema-ex-3", "articulo.html", "Un delantero colombiano en la liga de Brasil llega al décimo gol", "Brasil", "2026-11-04", "Mié 4 nov", "4 min de lectura"),
                ("tema-ex-2", "articulo.html", "Colombianos en Europa: quién juega, quién espera y quién vuelve", "Europa", "2026-11-02", "Lun 2 nov", "6 min de lectura"),
                (None, "video.html", "El arquero colombiano de la liga de México que se volvió especialista en penales", "México", "2026-11-01", "Dom 1 nov", "12 min")])
CREDITS = re.search(r'<p class="tm-note">(.*?)</p>', SRC, flags=re.S).group(1)

# Componentes copiados de la Home
TIRA = segment('<section class="tira" data-tira', "</ol></section>") if "</ol></section>" in SRC[SRC.index('<section class="tira"'):] else None
if TIRA is None:
    _i = SRC.index('<section class="tira" data-tira')
    TIRA = SRC[_i:SRC.index("</section>", _i) + len("</section>")]
STANDINGS = segment('<div class="standings-scroll"', "</table></div>")
SOURCE_NOTE = segment('<p class="source-note">', "</p>")
AD_SIDE = segment('<aside class="ad-slot ad-slot--lateral"', "</aside>")


# ============================================================================ bloques
def hero():
    words = TITLE.split(" ")
    spans = " ".join(f'<span class="h4-w{" h4-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>' for i, w in enumerate(words))
    rows = "".join(f'<li class="h4-slot"><time class="h4-slot__t" datetime="{t}">{t}</time><span class="h4-slot__h">{a}</span><span class="h4-slot__d">{b}</span></li>'
                   for t, a, b in RUNDOWN)
    return f'''
<!-- M1 · Apertura del programa en el bloque marino del paquete: reproductor 16:9 (iframe al 100 %, controles nativos,
     main.js §8) a la izquierda con el recuadro del conductor; a la derecha el titular enorme como imagen, el botón y el
     próximo programa. Debajo, «Así va cada mañana» en cuatro franjas. Cierra con el canto irregular hacia el papel. -->
<section class="h4-blk h4-hero" data-module="M1" aria-labelledby="hero-title">
  {dots(9, 6, cls="h4-dots h4-hero__dots")}{rings("h4-rings h4-hero__rings", 168)}
  <div class="container h4-hero__grid">
    <div class="h4-hero__screen">
      <div class="h4-frame" data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA"><a class="h4-poster" href="video.html" data-hero-poster>{foto("js-2", "h4-poster__img", priority=True)}<span class="play play--lg">{ico("play-fill")}</span><span class="visually-hidden">Ver el video</span></a></div>
      <p class="h4-lower"><span class="h4-lower__name">Juan Salvador Bárcena</span><span class="h4-lower__role">Presentador y creador de contenido</span></p>
    </div>
    <div class="h4-hero__copy">
      <p class="h4-kick">El show de las mañanas</p>
      <h2 class="h4-hero__h" id="hero-title"><a href="video.html"><span class="visually-hidden">Video: {TITLE}</span><span aria-hidden="true">{spans}</span></a></h2>
      <div class="h4-hero__acts"><a class="btn btn--secondary btn--lg btn--wide h4-cta" href="video.html">{ico("play-fill")}Ver el video</a><a class="link-action link-action--on-dark" href="videos.html#programas"><span class="btn__txt">Todos los programas</span>{ico("arrow-right")}</a></div>
      <p class="h4-next"><span class="h4-next__l">Próximo programa</span><span class="h4-next__v"><time datetime="2026-11-17T10:00">Martes 17 de noviembre, 10:00 a. m.</time></span><span class="h4-next__d">Con la previa de Chile vs. Colombia, que se juega ese día a las 6:00 p. m.</span></p>
    </div>
    <div class="h4-hero__strip">
      <h3 class="h4-hero__sh">{diag()}Así va cada mañana</h3>
      <ol class="h4-slots" role="list">{rows}</ol>
      <p class="h4-note h4-note--dark">{NOTE_PGM}</p>
    </div>
  </div>
</section>'''


def news():
    items = []
    for n, (cat, dt, when, href, title, img, crest) in enumerate(NEWS, 1):
        t = f'<time datetime="{dt}">{when}</time>' if dt else when
        win = (f'<div class="h4-cromo__win">{foto(img, "h4-cromo__img")}</div>' if img else
               f'<div class="h4-cromo__win h4-cromo__win--crest">{foto(crest, "h4-cromo__crest")}</div>')
        items.append(f'<li class="h4-cromo h4-cromo--news"><p class="h4-cromo__band"><span class="h4-tag">{cat}</span><span class="h4-num" aria-hidden="true">{n:02d}</span></p>'
                     f'{win}<h3 class="h4-cromo__t"><a class="h4-stretch" href="{href}">{title}</a></h3><p class="h4-cromo__meta">{t}</p></li>')
    return f'''
<!-- Papel · Tira de la Fecha 19 (componente de la Home, datos de Datafactory) y «Últimas noticias» como cromos numerados:
     ocho cartas con banda celeste de categoría, número de álbum, ventana con la foto o el escudo y titular. -->
<section class="h4-paper h4-today" aria-labelledby="h4-news">
  <div class="container hp-tira h4-tira" id="partidos-fecha">{TIRA}</div>
  <div class="container h4-news" data-module="M2">
    {head("Últimas noticias", "h4-news", f'<a class="link-action" href="noticias.html"><span class="btn__txt">Ver todas las noticias</span>{ico("arrow-right")}</a>')}
    <div class="h4-shelf" role="region" aria-label="Últimas noticias" tabindex="0"><ol class="h4-album" role="list">{"".join(items)}</ol></div>
  </div>
</section>'''


def junior():
    lst = "".join(
        f'<li class="h4-jl"><p class="h4-jl__topic">{tp}</p><a class="h4-jl__t h4-stretch" href="{href}">'
        + (f'<span class="h4-jl__vid">{ico("play-fill")}</span><span class="visually-hidden">Video: </span>' if vid else "")
        + f'{t}</a><p class="h4-jl__m">{m}</p></li>' for tp, href, t, m, vid in JF_LIST)
    return f'''
<!-- M3 + M5 · Junior: el único bloque rojo. A la izquierda el partido (marcador enorme, titular, tres cifras en cromos y la
     crónica); a la derecha el cromo de la foto con los escudos. Debajo, la nota destacada en cromo, cuatro titulares y el
     próximo partido con el patrocinio de la sección. Botones en cápsula marino con disco rojo. -->
<section class="h4-blk h4-jr" data-module="M3 M5" aria-labelledby="m5">
  {dots(6, 4, cls="h4-dots h4-jr__dots")}
  <div class="container">
    {head("Junior FC", "m5", btn("Ir a Junior FC", "junior.html", "btn--primary btn--on-dark"))}
    <div class="h4-jr__top">
      <article class="h4-match" aria-labelledby="pj-t">
        <p class="h4-band-jr">El partido de Junior</p>
        <p class="h4-score"><span class="visually-hidden">Pasto 0, Junior 1</span><span class="h4-score__team" aria-hidden="true">Pasto</span><span class="h4-score__n" aria-hidden="true">0</span><span class="h4-score__sep" aria-hidden="true"></span><span class="h4-score__n" aria-hidden="true">1</span><span class="h4-score__team" aria-hidden="true">Junior</span></p>
        <h3 class="h4-match__t" id="pj-t">Junior ganó en Pasto y se acerca a los ocho</h3>
        <p class="h4-match__m">Liga BetPlay · Fecha 19 · jue 12 nov, 8:00 p. m.</p>
        <ul class="h4-facts" role="list"><li><span class="h4-facts__n">14.º</span><span class="h4-facts__l">en la tabla</span></li><li><span class="h4-facts__n">22</span><span class="h4-facts__l">puntos</span></li><li><span class="h4-facts__n">6</span><span class="h4-facts__l">pts del 8.º</span></li></ul>
        <div class="h4-acts"><a class="btn btn--primary btn--on-dark btn--end btn--wide" href="partido.html">Ver la crónica<span class="visually-hidden">: Pasto 0, Junior 1</span>{ico("arrow-right")}</a><a class="h4-textlink" href="datos.html#hoy">Todos los partidos de la fecha{ico("caret-right", "icon icon--sm")}</a></div>
      </article>
      <div class="h4-jr__photo" aria-hidden="true">{foto("junior-bicampeon", "h4-jr__img", alt="")}<span class="h4-sticker h4-sticker--a">{foto("escudo-junior", "h4-sticker__img", alt="")}</span><span class="h4-sticker h4-sticker--b">{foto("escudo-pasto", "h4-sticker__img", alt="")}</span></div>
    </div>
    <div class="h4-jr__bottom">
      <article class="h4-cromo h4-cromo--jr">
        <p class="h4-cromo__band"><span class="h4-tag h4-tag--jr">Crónica</span></p>
        <div class="h4-cromo__win h4-cromo__win--wide">{foto("junior-trofeo-bandera", "h4-cromo__img")}</div>
        <h3 class="h4-cromo__t h4-cromo__t--lg"><a class="h4-stretch" href="articulo.html">El día que Junior se coronó bicampeón: la noche en tres escenas</a></h3>
        <p class="h4-cromo__dek">El pitazo final, la vuelta olímpica y la madrugada en la calle 72: tres momentos para recordar la noche del título.</p>
        <p class="h4-cromo__meta"><time datetime="2026-11-05">5 nov 2026</time> · 7 min de lectura</p>
      </article>
      <ul class="h4-jlist" role="list">{lst}</ul>
      <div class="h4-jr__side">
        <div class="h4-nextm">
          <p class="h4-band-jr">Próximo partido</p>
          <p class="h4-nextm__vs"><span class="visually-hidden">Junior contra Millonarios</span><span class="h4-sticker h4-sticker--sm" aria-hidden="true">{foto("escudo-junior", "h4-sticker__img", alt="")}</span><span class="h4-nextm__x" aria-hidden="true">vs.</span><span class="h4-sticker h4-sticker--sm" aria-hidden="true">{foto("escudo-millonarios", "h4-sticker__img", alt="")}</span></p>
          <p class="h4-nextm__t">Junior vs. Millonarios</p>
          <p class="h4-nextm__m"><time datetime="2026-11-22T18:10">Domingo 22 de noviembre, 6:10 p. m.</time> · Estadio Metropolitano</p>
          <a class="btn btn--primary btn--on-dark btn--end btn--wide" href="partido.html">Ver la previa<span class="visually-hidden">: Junior contra Millonarios</span>{ico("arrow-right")}</a>
        </div>
        <aside class="h4-sponsor" aria-label="Publicidad de la sección" data-slot="banner"><p class="h4-sponsor__l">Publicidad</p><a class="h4-sponsor__f" href="contacto.html#publicidad"><span class="h4-sponsor__lead">Tu marca, al lado del partido de Junior</span><span class="h4-sponsor__size">320 × 100</span><span class="h4-sponsor__cta">Cómo anunciar aquí{ico("caret-right", "icon icon--sm")}</span></a></aside>
      </div>
    </div>
    <p class="h4-note h4-note--jr">Rival, fecha y hora del próximo partido, titulares y horas: dato de ejemplo.</p>
  </div>
</section>'''


def market_and_table():
    cards = []
    for n, (st, kc, dt, when, name, a, b, ca, cb, to_jr) in enumerate(MARKET, 1):
        kind = "Llega a Junior. " if to_jr else "Entre otros clubes. "
        cards.append(
            f'<li class="h4-cromo h4-cromo--player"><p class="h4-cromo__band"><span class="h4-st h4-st--{kc}">{st}</span><span class="h4-num" aria-hidden="true">{n:02d}</span></p>'
            f'<div class="h4-cromo__win h4-cromo__win--pair" aria-hidden="true">{foto(ca, "h4-pair__img", alt="")}{ico("arrow-right", "icon h4-pair__arr")}{foto(cb, "h4-pair__img", alt="")}</div>'
            f'<h3 class="h4-cromo__t h4-cromo__t--name"><a class="h4-stretch" href="mercado.html">{name}</a></h3>'
            f'<p class="h4-route"><span class="visually-hidden">{kind}</span><span>{a}</span>{ico("arrow-right", "icon icon--sm")}<span class="visually-hidden"> a </span><span>{b}</span></p>'
            f'<p class="h4-cromo__meta"><time datetime="{dt}">{when}</time></p></li>')
    cards.append(f'<li class="h4-cromo h4-cromo--cta">{dots(5, 3, cls="h4-dots h4-cta-dots")}<p class="h4-cta__note">Nombres y datos de ejemplo.</p>'
                 f'<a class="btn btn--primary btn--end btn--wide" href="mercado.html">Ver todo<span class="visually-hidden"> el mercado de fichajes</span>{ico("arrow-right")}</a></li>')
    return f'''
<!-- Papel · L1 clasificación en card suave con la pauta lateral debajo, y L4 mercado de fichajes como cromos de jugador:
     banda con el estado y el número, ventana con los dos escudos (de dónde a dónde), nombre grande y ruta. -->
<div class="h4-paper h4-data">
  <div class="container h4-data__grid">
    <div class="h4-data__rail">
      <section class="h4-card h4-table" aria-labelledby="l1" data-module="L1">
        <div class="h4-head h4-head--sm"><h2 class="h4-h2 h4-h2--sm" id="l1">Liga BetPlay</h2><a class="link-action" href="datos.html#posiciones"><span class="btn__txt">Tabla</span>{ico("caret-right", "icon icon--sm")}</a></div>
        {STANDINGS}
        {SOURCE_NOTE}
      </section>
      {AD_SIDE}
    </div>
    <section class="h4-market" aria-labelledby="l4" data-module="L4">
      {head("Mercado de fichajes", "l4")}
      <ol class="h4-players" role="list">{"".join(cards)}</ol>
    </section>
  </div>
</div>'''


def program():
    days = [("L", "lunes", 1), ("M", "martes", 1), ("M", "miércoles", 1), ("J", "jueves", 1), ("V", "viernes", 1), ("S", "sábado, sin programa", 0), ("D", "domingo, sin programa", 0)]
    week = "".join(f'<li class="h4-day{" is-on" if on else ""}"><abbr title="{t}">{d}</abbr></li>' for d, t, on in days)
    arch = "".join(
        f'<li class="h4-cromo h4-cromo--ep"><p class="h4-cromo__band"><span class="h4-tag"><time datetime="{dt}">{d}</time></span>'
        f'<span class="h4-num h4-num--sm"><span class="visually-hidden">Duración: </span>{dur}</span></p>'
        f'<h4 class="h4-cromo__t h4-cromo__t--ep"><a class="h4-stretch" href="video.html">{t}</a></h4><span class="h4-ep__play" aria-hidden="true">{ico("play-fill")}</span></li>'
        for dt, d, t, dur in ARCHIVE)
    return f'''
<!-- M4 · El show de las mañanas en el azul del paquete: el nombre del programa enorme como imagen, la foto del conductor
     con su recuadro de nombre, el horario con la franja celeste, los días, dónde verlo y los programas anteriores
     como cromos de capítulo (fecha en la banda, duración como número). -->
<section class="h4-blk h4-pgm" data-module="M4" aria-labelledby="m4">
  {dots(10, 5, cls="h4-dots h4-pgm__dots")}{diag("h4-diag h4-pgm__diag")}
  <div class="container">
    {head("El show de las mañanas", "m4", btn("Todos los programas", "videos.html#programas", "btn--secondary"), "h4-head--xl")}
    <div class="h4-pgm__grid">
      <figure class="h4-pgm__photo">{foto("js-1", "h4-pgm__img")}<figcaption class="h4-lower h4-lower--on-photo"><span class="h4-lower__name">Juan Salvador Bárcena</span><span class="h4-lower__role">Con Juan Salvador Bárcena</span></figcaption></figure>
      <div class="h4-pgm__info">
        <h3 class="h4-pgm__lead">De lunes a viernes, de <span class="h4-strip">10:00 a. m.</span> a 12:00 m.</h3>
        <ul class="h4-week" role="list" aria-label="Días con programa">{week}</ul>
        <h3 class="h4-sub">Dónde verlo</h3>
        <ul class="h4-where" role="list">
          <li><a class="h4-wh" href="en-vivo.html"><span class="h4-wh__i">{ico("monitor-play-fill")}</span><span class="h4-wh__b"><span class="h4-wh__t">En vivo, aquí en la web</span><span class="h4-wh__d">Video y chat mientras está al aire</span></span>{ico("caret-right", "icon icon--sm")}</a></li>
          <li><a class="h4-wh" href="https://www.youtube.com/" target="_blank" rel="noopener"><span class="h4-wh__i">{ico("youtube-logo")}</span><span class="h4-wh__b"><span class="h4-wh__t">En YouTube</span><span class="h4-wh__d">Suscríbase y reciba el aviso cuando empiece</span></span>{ico("arrow-up-right", "icon icon--sm")}<span class="visually-hidden"> (se abre en una pestaña nueva)</span></a></li>
        </ul>
      </div>
    </div>
    <h3 class="h4-sub h4-sub--arch">Programas anteriores</h3>
    <ol class="h4-eps" role="list">{arch}</ol>
    <p class="h4-note h4-note--dark">{NOTE_PGM}</p>
  </div>
</section>'''


def shorts():
    total = sum(s[2] for s in SHORTS)
    items = "".join(
        f'<li class="h4-cromo h4-cromo--short"><p class="h4-cromo__band"><span class="h4-num" aria-hidden="true">{n:02d}</span><span class="h4-dur" aria-hidden="true">{d}</span></p>'
        f'<div class="h4-cromo__win h4-cromo__win--tall">{foto(img, "h4-cromo__img")}</div>'
        f'<h3 class="h4-cromo__t"><a class="h4-stretch" href="shorts.html"><span class="visually-hidden">Video: {pre}</span>{t}<span class="visually-hidden">, {sec} segundos</span></a></h3></li>'
        for n, (img, d, sec, pre, t) in enumerate(SHORTS, 1))
    assert total == 180
    arrows = (f'<div class="h4-arrows"><button class="icon-btn" type="button" data-h4-prev aria-controls="h4-shorts-track">{ico("caret-left")}<span class="visually-hidden">Shorts anteriores</span></button>'
              f'<button class="icon-btn" type="button" data-h4-next aria-controls="h4-shorts-track">{ico("caret-right")}<span class="visually-hidden">Shorts siguientes</span></button></div>')
    return f'''
<!-- Papel · M6 Shorts: carril de cromos verticales (número, duración, foto, título) con flechas accesibles. -->
<section class="h4-paper h4-shorts" data-module="M6" aria-labelledby="s-shorts" data-h4-rail>
  <div class="container">
    {head("Shorts", "s-shorts", '<div class="h4-tools">' + arrows + btn("Ver todos", "shorts.html", sr=" los Shorts") + "</div>")}
    <div class="h4-shelf h4-shelf--shorts" id="h4-shorts-track" role="region" aria-label="Carril de Shorts, se desplaza de lado" tabindex="0" data-h4-track><ol class="h4-reel" role="list">{items}</ol></div>
    <p class="h4-reel__total">5 Shorts · 3:00 en total</p>
    <p class="h4-note">Títulos y duraciones de los Shorts: dato de ejemplo.</p>
  </div>
</section>'''


def seleccion():
    return f'''
<!-- M7 · Selección Colombia: el único bloque amarillo. Foto del técnico con el titular de la convocatoria y, al lado, el
     próximo rival en grande (escudo y fecha) con dos titulares. Cápsula marino con disco amarillo oscuro. -->
<section class="h4-blk h4-sel" data-module="M7" aria-labelledby="m7">
  {rings("h4-rings h4-sel__rings", 140)}
  <div class="container">
    {head("Selección Colombia", "m7", btn("Ir a la Selección", "seleccion.html", "btn--primary"))}
    <div class="h4-sel__grid">
      <article class="h4-sel__feat">
        <div class="h4-sel__photo">{foto("seleccion-tecnico-retrato", "h4-sel__img")}</div>
        <p class="h4-tag h4-tag--sel">Convocatoria</p>
        <h3 class="h4-sel__t"><a class="h4-stretch" href="articulo.html">Qué pide el técnico al medio campo para el amistoso con Perú</a></h3>
        <p class="h4-sel__m"><time datetime="2026-11-06T11:00-05:00">Hace 9 horas</time> · 5 min de lectura</p>
      </article>
      <div class="h4-sel__side">
        <p class="h4-vs"><span class="h4-sticker h4-sticker--lg" aria-hidden="true">{foto("escudo-peru", "h4-sticker__img", alt="")}</span><span class="h4-vs__t">Vs. Perú</span><time class="h4-vs__d" datetime="2026-11-13T19:30-05:00">Vie 13 nov · 7:30 p. m.</time></p>
        <ul class="h4-sel__list" role="list">
          <li class="h4-sl"><a class="h4-sl__t h4-stretch" href="articulo.html">Perú, en cinco claves: cómo juega y dónde duele</a><span class="h4-sl__m">Rival · Hace 10 horas</span></li>
          <li class="h4-sl"><a class="h4-sl__t h4-stretch" href="video.html"><span class="h4-sl__vid" aria-hidden="true">{ico("play-fill")}</span><span class="visually-hidden">Video: </span>Debate: ¿es Perú el rival ideal para esta fecha FIFA?</a><span class="h4-sl__m">Debate · 19 min</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>'''


def temas():
    cards = []
    for img, tag, href, t, d, dt, when, read in FC_CARDS:
        win = (f'<div class="h4-cromo__win">{foto(img, "h4-cromo__img")}</div>' if img else
               f'<div class="h4-cromo__win h4-cromo__win--vid" aria-hidden="true"><span class="h4-ep__play">{ico("play-fill")}</span></div>')
        sr = '<span class="visually-hidden">Video: </span>' if not img else ""
        cards.append(f'<li class="h4-cromo h4-cromo--topic"><p class="h4-cromo__band"><span class="h4-tag">{tag}</span></p>{win}'
                     f'<h3 class="h4-cromo__t"><a class="h4-stretch" href="{href}">{sr}{t}</a></h3><p class="h4-cromo__dek">{d}</p>'
                     f'<p class="h4-cromo__meta"><time datetime="{dt}">{when}</time> · {read}</p></li>')

    def side(T):
        rows = []
        for img, href, t, place, dt, when, read in T["rows"]:
            th = (foto(img, "h4-row__img") if img else f'<span class="h4-row__img h4-row__img--vid" aria-hidden="true"><span class="h4-ep__play h4-ep__play--sm">{ico("play-fill")}</span></span>')
            pl = f'<span class="h4-place">{ico("map-pin", "icon icon--sm")}{place}</span> · ' if place else ""
            vid = href == "video.html"
            rd = f'<span class="visually-hidden">Duración: </span>{read}' if vid else read
            vsr = '<span class="visually-hidden">Video: </span>' if vid else ""
            rows.append(f'<li class="h4-row">{th}<div class="h4-row__b"><h3 class="h4-row__t"><a class="h4-stretch" href="{href}">'
                        f'{vsr}{t}</a></h3><p class="h4-cromo__meta">{pl}<time datetime="{dt}">{when}</time> · {rd}</p></div></li>')
        a, k, c = T["title"]
        pl = f'<span class="h4-place">{ico("map-pin", "icon icon--sm")}{T["place"]}</span> · ' if T["place"] else ""
        return f'''
    <section class="h4-topic" aria-labelledby="{T["sid"]}" data-module="{T["mod"]}">
      {head(T["name"], T["sid"], btn("Ver todo", T["href"], sr=" de " + T["name"]), "h4-head--sm")}
      <article class="h4-topic__lead">{foto(T["lead"], "h4-topic__img")}<p class="h4-tag">{T["tag"]}</p><h3 class="h4-topic__t"><a class="h4-stretch" href="articulo.html">{a}<span class="h4-strip">{k}</span>{c}</a></h3>
        <p class="h4-cromo__dek">{T["dek"]}</p><p class="h4-cromo__meta">{pl}<time datetime="{T["dt"]}">{T["when"]}</time> · {T["read"]}</p></article>
      <ul class="h4-rows" role="list">{"".join(rows)}</ul>
    </section>'''
    return f'''
<!-- Papel · Temas: Fútbol colombiano con la nota principal a lo ancho (titular con la franja celeste) y tres cromos de
     tema; Europa y Colombianos en el exterior en dos columnas con foto y filas. -->
<div class="h4-paper h4-temas">
  <div class="container">
    <section class="h4-fc" aria-labelledby="t-fc" data-module="T-fc">
      {head("Fútbol colombiano", "t-fc", btn("Ver todo", "noticias.html?tema=futbol-colombiano", sr=" de Fútbol colombiano"))}
      <article class="h4-fc__lead">{foto("tema-fc-3", "h4-fc__img")}<div class="h4-fc__b"><p class="h4-tag">Análisis</p><h3 class="h4-fc__t"><a class="h4-stretch" href="articulo.html">Abajo de la tabla: cuatro equipos y un <span class="h4-strip">descenso</span> que ya se calcula</a></h3>
        <p class="h4-cromo__dek">Con 15 puntos el último y 18 el 19.º, la tabla del promedio empieza a pesar más que la de la Liga.</p><p class="h4-cromo__meta"><time datetime="2026-11-06T08:00-05:00">Hace 3 horas</time> · 4 min de lectura</p></div></article>
      <ul class="h4-topics" role="list">{"".join(cards)}</ul>
    </section>
    <div class="h4-pair">{side(EU)}{side(EX)}
    </div>
    <p class="h4-note h4-credits">{CREDITS}</p>
  </div>
</div>'''


def main_html():
    return ('<h1 class="visually-hidden">Portada de Habla Deportes</h1>\n<div class="h4">'
            + hero() + news() + junior() + market_and_table() + program() + shorts() + seleccion() + temas() + "\n</div>\n")


# ============================================================================ estilos (prefijo .h4-)
TORN_TOP, TORN_BOT = torn("top", seed=11), torn("bottom", seed=29)
CSS = '''
/* ===== Home 4 · «Estudio»: el programa como marca =====
   Bloques de color plano a todo el ancho (marino, rojo de Junior, azul del paquete, amarillo de la Selección), siempre
   con un bloque de papel entre dos de color, y el canto irregular de la casa en cada transición. Cromos: cards de álbum
   en azul suave (--card-soft) con banda, número y ventana redondeada. Titulares en Archivo 500 al 75 %. Planos: sin
   sombras, degradados, filtros ni bordes. Retícula de 12 columnas desde 1024 con el medianil de la casa. */
.h4 { overflow-x: clip; color: var(--gray-900); }
.h4 :where(h2, h3, h4, p, ol, ul, figure) { margin: 0; }
.h4 :where(ol, ul) { padding: 0; list-style: none; }
.h4 a { color: inherit; text-decoration: none; }
.h4 :where(a, button, [tabindex="0"]):focus-visible { outline: var(--focus-width) solid var(--brand-600); outline-offset: 3px; }
.h4 .btn { color: var(--b-fg); }
.h4 .btn--primary { --b-bg: var(--brand-900); --b-fg: var(--white); --b-disc: var(--brand-600); --b-disc-fg: var(--white); }
@media (hover: hover) and (pointer: fine) { .h4 .btn--primary:hover { --b-bg: var(--brand-800); --b-disc: var(--brand-600); --b-fg: var(--white); } }
.h4 .link-action { color: var(--brand-700); text-decoration: none; }
.h4 .link-action .icon { color: var(--brand-600); }
.h4 .link-action:hover { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; }
.h4 .link-action--on-dark { color: var(--white); }
.h4 .link-action--on-dark .icon { color: var(--brand-300); }

/* Bloques: color plano a todo el ancho con el canto irregular arriba y abajo (franjas de 12 px fuera de la caja) */
.h4-blk { --h4-bg: var(--pk-marino); position: relative; z-index: 1; padding-block: var(--space-8); background: var(--h4-bg); color: var(--white); }
.h4-blk::before, .h4-blk::after { content: ""; position: absolute; right: 0; left: 0; height: 12px; background: var(--h4-bg); pointer-events: none; }
.h4-blk::before { bottom: calc(100% - 1px); clip-path: TORN_TOP; }
.h4-blk::after { top: calc(100% - 1px); clip-path: TORN_BOT; }
.h4-blk :where(a, button, [tabindex="0"]):focus-visible { outline-color: var(--white); }
.h4-paper { padding-block: var(--space-10); }
@media (max-width: 767px) { .h4-blk { padding-block: var(--space-6); } .h4-paper { padding-block: var(--space-8); } }

/* Acentos del paquete: puntos, círculos y diagonales (decorativos, aria-hidden) */
.h4-dots, .h4-rings, .h4-diag { position: absolute; z-index: -1; pointer-events: none; }
.h4-dots { fill: var(--pk-celeste); }
.h4-rings { stroke: var(--pk-azul); overflow: visible; }
.h4-diag { stroke: var(--pk-celeste); }
.h4-ring { transform-box: fill-box; transform-origin: center; }

/* Cabeceras de bloque: el título como imagen */
.h4-head { display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: var(--space-2) var(--space-3); margin-bottom: var(--space-5); }
.h4-h2 { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.5rem, 1.5rem + 3.6vw, 5rem); line-height: .9;
  letter-spacing: -.025em; color: var(--brand-700); text-wrap: balance; }
.h4-blk .h4-h2 { color: inherit; }
.h4-head--xl .h4-h2 { font-size: clamp(3rem, 1rem + 7.2vw, 8.5rem); line-height: .86; max-width: 11ch; }
.h4-head--sm { margin-bottom: var(--space-3); }
.h4-h2--sm, .h4-head--sm .h4-h2 { font-size: clamp(2rem, 1.6rem + 1.4vw, 2.75rem); }
.h4-tools { display: flex; align-items: center; gap: var(--space-1); }
.h4-arrows { display: flex; gap: var(--space-1); }

/* Etiquetas: la franja celeste del paquete (texto marino 4,7:1) */
.h4-tag { display: inline-flex; align-self: flex-start; padding: 4px 10px; border-radius: var(--radius-ctrl); background: var(--pk-celeste); color: var(--pk-marino);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.h4-strip { padding: 0 .12em; background: var(--pk-celeste); color: var(--pk-marino); box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.h4-num { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 2rem; line-height: 1; color: var(--pk-azul); font-variant-numeric: tabular-nums; }
.h4-num--sm { font-size: 1.25rem; }
.h4-note { margin-top: var(--space-3); max-width: 80ch; color: var(--gray-600); font-size: var(--fs-meta); line-height: 1.45; }
.h4-note--dark { color: var(--brand-100); }

/* Recuadro de nombre (rótulo del directo): nombre en caja, rol en la franja celeste */
.h4-lower { display: inline-grid; justify-items: start; justify-self: start; align-self: start; }
.h4-lower__name { padding: 10px 16px 8px; background: var(--pk-azul); color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%;
  font-size: 1.5rem; line-height: 1; }
.h4-lower__role { padding: 6px 16px; background: var(--pk-celeste); color: var(--pk-marino); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }

/* ---------- Cromo: card de álbum en azul suave ---------- */
.h4-cromo { position: relative; display: flex; flex-direction: column; gap: 12px; min-width: 0; padding: 8px 8px 20px; border-radius: var(--radius-card); background: var(--card-soft); color: var(--gray-900); }
.h4-cromo__band { display: flex; align-items: center; justify-content: space-between; gap: var(--space-1); min-height: 36px; padding: 4px 8px 0; }
.h4-cromo__win { position: relative; display: block; aspect-ratio: 4 / 3; border-radius: var(--radius-media); overflow: hidden; background: var(--card-soft-inner); }
.h4-cromo__win--wide { aspect-ratio: 16 / 9; }
.h4-cromo__win--tall { aspect-ratio: 4 / 5; }
.h4-cromo__img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h4-cromo__win--crest { display: grid; place-items: center; }
.h4-cromo__crest { width: 46%; height: 62%; object-fit: contain; }
.h4-cromo__t { padding-inline: 8px; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.375rem; line-height: 1.05; letter-spacing: -.01em; }
.h4-cromo__t--lg { font-size: clamp(1.625rem, 1.3rem + 1vw, 2.25rem); }
.h4-cromo__dek { padding-inline: 8px; color: var(--gray-700); font-size: var(--fs-body); line-height: 1.45; }
.h4-cromo__meta { margin-top: auto; padding-inline: 8px; color: var(--gray-600); font-size: var(--fs-meta); line-height: 1.4; }
.h4-stretch::after { content: ""; position: absolute; inset: 0; z-index: 1; border-radius: inherit; }
.h4 .h4-stretch:focus-visible { outline: 0; }
.h4 :is(.h4-cromo, .h4-topic__lead, .h4-fc__lead, .h4-row, .h4-sel__feat, .h4-sl, .h4-jl):has(.h4-stretch:focus-visible) { outline: var(--focus-width) solid var(--brand-600); outline-offset: 3px; }
@media (hover: hover) and (pointer: fine) {
  .h4 :is(.h4-cromo, .h4-topic__lead, .h4-fc__lead, .h4-row, .h4-sel__feat):hover .h4-stretch { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
}

/* ---------- M1 · Apertura en el marino del paquete ---------- */
.h4-hero { padding-top: 88px; }
.h4-hero::before { content: none; }
.h4-hero__grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-4) var(--grid-gap-lg); }
.h4-hero__screen { display: grid; align-content: start; align-self: start; gap: 0; min-width: 0; }
/* La pantalla: 16:9 verdadero, iframe (o portada) al 100 %, sin recorte ni giro */
.h4-frame { position: relative; }
.h4-frame > :is(iframe, .h4-poster) { position: relative; display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; border: 0; border-radius: var(--radius-media); overflow: hidden; background: var(--pk-hondo); }
.h4-poster__img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h4-poster .play { top: 50%; bottom: auto; left: 50%; translate: -50% -50%; }
.h4-hero__screen > .h4-lower { margin-top: var(--space-2); }
.h4-hero__copy { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-3); min-width: 0; }
.h4-kick { display: inline-flex; align-items: center; gap: var(--space-1); color: var(--brand-100); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.h4-kick::before { content: ""; flex: none; width: 10px; height: 10px; background: var(--pk-celeste); }
.h4-hero__h { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.75rem, 1.6rem + 4.4vw, 4.75rem); line-height: .9; letter-spacing: -.03em; color: var(--white); }
.h4-hero__h a { display: block; }
.h4-w { display: inline-block; overflow: clip; overflow-clip-margin: .04em; padding-bottom: .1em; margin-bottom: -.1em; vertical-align: top; }
.h4-w > span { display: inline-block; }
.h4-key { position: relative; isolation: isolate; padding: .03em .14em .1em; margin: -.03em -.02em -.1em; color: var(--pk-marino); overflow-clip-margin: 0; }
.h4-key::before { content: ""; position: absolute; inset: 0; z-index: -1; background: var(--pk-celeste); transform-origin: 0 50%;
  clip-path: polygon(0 4%, 18% 0, 46% 5%, 72% 1%, 100% 4%, 99% 96%, 76% 100%, 49% 95%, 22% 100%, 1% 97%); }
.h4-hero__h a:hover .h4-w:not(.h4-key) > span { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .08em; }
.h4-hero__h a:is(:hover, :focus-visible) .h4-key::before { background: var(--brand-300); }
.h4-hero__acts { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2); width: 100%; }
.h4-hero__acts .h4-cta { flex: 1 1 auto; }
.h4-next { display: grid; gap: 4px; }
.h4-next__l { color: var(--brand-100); font-size: var(--fs-meta); }
.h4-next__v { color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1.1; }
.h4-next__d { color: var(--brand-100); font-size: var(--fs-meta); line-height: 1.45; }
.h4-hero__sh { display: flex; align-items: center; gap: var(--space-2); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1.1; }
.h4-hero__sh .h4-diag { position: static; z-index: auto; flex: none; }
.h4-slots { display: grid; gap: var(--space-3); margin-top: var(--space-3); }
.h4-slot { display: grid; grid-template-columns: 72px minmax(0, 1fr); column-gap: var(--space-2); row-gap: 4px; }
.h4-slot__t { grid-row: 1 / span 2; color: var(--pk-celeste); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; font-variant-numeric: tabular-nums; }
.h4-slot__h { color: var(--white); font-weight: var(--fw-medium); line-height: 1.3; }
.h4-slot__d { color: var(--brand-100); font-size: var(--fs-meta); line-height: 1.4; }
.h4-hero__dots { top: 104px; right: -24px; opacity: 1; }
.h4-hero__rings { bottom: -40px; left: -60px; }
@media (max-width: 767px) {
  .h4-hero__acts .h4-cta { flex: 1 1 100%; width: 100%; }
  .h4-hero__dots, .h4-hero__rings { display: none; }
}
@media (min-width: 768px) {
  .h4-slots { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h4-slot { grid-template-columns: minmax(0, 1fr); }
  .h4-slot__t { grid-row: auto; margin-bottom: var(--space-1); }
  .h4-hero__acts .h4-cta { flex: none; }
}
@media (min-width: 1024px) {
  .h4-hero { padding-top: 112px; padding-bottom: var(--space-10); }
  .h4-hero__grid { grid-template-columns: repeat(12, minmax(0, 1fr)); row-gap: var(--space-8); }
  .h4-hero__screen { grid-column: 1 / 8; }
  .h4-hero__copy { grid-column: 8 / 13; align-self: start; padding-top: var(--space-1); }
  .h4-hero__strip { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); align-items: start; }
  .h4-hero__sh { grid-column: 1 / 4; }
  .h4-slots { grid-column: 4 / 13; grid-template-columns: repeat(4, minmax(0, 1fr)); margin-top: 0; }
  .h4-hero__strip .h4-note { grid-column: 4 / 13; }
  .h4-hero__acts { flex-direction: column; align-items: stretch; }
  .h4-hero__acts .link-action { align-self: flex-start; }
  .h4-hero__screen > .h4-lower { margin-top: calc(-1 * var(--space-4)); margin-left: var(--space-3); position: relative; }
}
@media (min-width: 1024px) and (max-width: 1279px) { .h4-hero__h { font-size: 3.25rem; } }

/* ---------- Papel: tira de la fecha y últimas noticias ---------- */
.h4-today { padding-top: var(--space-8); }
.h4 .h4-tira { padding-top: 0; padding-bottom: var(--space-8); }
.h4-tira .tira__item.is-junior :is(.tira__when, .tira__state) { color: var(--brand-700); }
.h4-tira :is(.tira__when, .tira__state, .tira__liga, .tira__name, .tira__goals) { font-size: var(--fs-meta); }
.h4-shelf { overflow-x: auto; overscroll-behavior-x: contain; scroll-snap-type: x mandatory; scrollbar-width: none; margin-inline: calc(-1 * var(--page-margin)); padding-inline: var(--page-margin); scroll-padding-inline: var(--page-margin); }
.h4-shelf::-webkit-scrollbar { display: none; }
.h4-album { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(240px, 72%); gap: var(--space-2); }
.h4-album > li, .h4-reel > li { scroll-snap-align: start; }
@media (min-width: 600px) { .h4-shelf { margin-inline: calc(-1 * var(--page-margin-sm)); padding-inline: var(--page-margin-sm); scroll-padding-inline: var(--page-margin-sm); } .h4-album { grid-auto-columns: minmax(240px, 40%); } }
@media (min-width: 1024px) {
  .h4-news .h4-shelf { overflow: visible; margin-inline: 0; padding-inline: 0; }
  .h4-album { grid-auto-flow: row; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-auto-columns: auto; gap: var(--grid-gap-lg); }
  .h4-cromo--news:nth-child(n + 4) .h4-cromo__win { aspect-ratio: 16 / 9; }
}

/* ---------- Junior: el bloque rojo ---------- */
.h4-jr { --h4-bg: var(--junior-700); }
.h4-jr .btn--primary { --b-bg: var(--brand-900); --b-disc: var(--junior-600); }
@media (hover: hover) and (pointer: fine) { .h4-jr .btn--primary:hover { --b-bg: var(--brand-800); --b-disc: var(--junior-600); } }
.h4-jr .h4-jr__dots { top: 48px; right: 4%; fill: var(--junior-600); }
.h4-jr .h4-band-jr { display: inline-flex; align-self: flex-start; padding: 4px 10px; border-radius: var(--radius-ctrl); background: var(--junior-600); color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.3; }
.h4-jr__top { display: grid; gap: var(--space-4); }
.h4-match { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); }
.h4-score { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0 var(--space-2); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; line-height: .85; }
.h4-score__team { font-size: clamp(1.75rem, 1.3rem + 1.6vw, 2.75rem); }
.h4-score__n { font-size: clamp(5rem, 3rem + 7vw, 9rem); letter-spacing: -.03em; font-variant-numeric: tabular-nums; }
.h4-score__sep { align-self: center; width: 20px; height: 8px; background: var(--white); }
.h4-match__t { max-width: 22ch; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.75rem, 1.4rem + 1.4vw, 2.5rem); line-height: 1; letter-spacing: -.02em; }
.h4-match__m { font-size: var(--fs-meta); }
.h4-facts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space-1); width: 100%; max-width: 460px; }
.h4-jr .h4-facts li { display: grid; gap: 4px; padding: 12px 14px; border-radius: var(--radius-media); background: var(--junior-600); }
.h4-facts__n { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 2.25rem; line-height: 1; }
.h4-facts__l { font-size: var(--fs-meta); line-height: 1.3; }
.h4-acts { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-1) var(--space-3); width: 100%; margin-top: var(--space-1); }
.h4-textlink { display: inline-flex; align-items: center; gap: 6px; min-height: var(--touch-min); font-size: var(--fs-ui); font-weight: var(--fw-medium); }
.h4-textlink:hover { text-decoration: underline; text-underline-offset: 4px; }
.h4-jr .h4-jr__photo { position: relative; align-self: start; padding: 8px; border-radius: var(--radius-card); background: var(--junior-600); }
.h4-jr__img { display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; object-position: var(--focus, 50% 50%); border-radius: var(--radius-media); }
.h4-sticker { display: grid; place-items: center; width: 72px; height: 72px; border-radius: 50%; background: var(--card-soft); }
.h4-sticker__img { width: 62%; height: 62%; object-fit: contain; }
.h4-sticker--a, .h4-sticker--b { position: absolute; bottom: -16px; }
.h4-sticker--a { left: 24px; }
.h4-sticker--b { left: 88px; }
.h4-sticker--sm { width: 56px; height: 56px; }
.h4-sticker--lg { width: 88px; height: 88px; }
.h4-jr__bottom { display: grid; gap: var(--space-4); margin-top: var(--space-8); }
.h4-jr .h4-tag--jr { background: var(--junior-600); color: var(--white); }
.h4-jlist { display: grid; gap: var(--space-3); align-content: start; }
.h4-jl { position: relative; display: grid; gap: 6px; }
.h4-jl__topic { display: inline-flex; align-items: center; gap: var(--space-1); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h4-jl__topic::before { content: ""; width: 8px; height: 8px; background: var(--white); }
.h4-jl__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1.05; letter-spacing: -.01em; }
.h4-jl__t:hover { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.h4-jl__vid { display: inline-grid; place-items: center; width: 28px; height: 28px; margin-right: 8px; border-radius: 50%; background: var(--brand-900); vertical-align: 2px; }
.h4-jl__vid .icon { width: 14px; height: 14px; }
.h4-jl__m { font-size: var(--fs-meta); }
.h4-jr__side { display: grid; gap: var(--space-2); align-content: start; }
.h4-jr .h4-nextm { display: grid; justify-items: start; gap: var(--space-1); padding: var(--space-3); border-radius: var(--radius-card); background: var(--junior-600); }
.h4-nextm__vs { display: flex; align-items: center; gap: var(--space-1); margin-block: var(--space-1); }
.h4-nextm__x { font-family: var(--font-display); font-stretch: 75%; font-size: 1.5rem; }
.h4-nextm__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; }
.h4-nextm__m { font-size: var(--fs-meta); line-height: 1.45; margin-bottom: var(--space-1); }
.h4-sponsor { display: grid; gap: 6px; }
.h4-sponsor__l { font-size: var(--fs-meta); }
.h4 .h4-sponsor__f { display: grid; gap: 6px; padding: var(--space-3); border-radius: var(--radius-card); background: var(--card-soft); color: var(--gray-900); }
.h4-sponsor__lead { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.375rem; line-height: 1.05; }
.h4-sponsor__size { color: var(--gray-600); font-size: var(--fs-meta); }
.h4-sponsor__cta { display: inline-flex; align-items: center; gap: 6px; min-height: var(--touch-min); color: var(--brand-700); font-size: var(--fs-ui); font-weight: var(--fw-medium); }
.h4-sponsor__f:hover .h4-sponsor__cta { text-decoration: underline; text-underline-offset: 4px; }
.h4-note--jr { color: var(--white); }
@media (min-width: 768px) {
  .h4-jr__bottom { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h4-jr__side { grid-column: 1 / -1; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
}
@media (min-width: 1024px) {
  .h4-jr__top { grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h4-match { grid-column: 1 / 7; }
  .h4-jr .h4-jr__photo { grid-column: 7 / 13; }
  .h4-jr__bottom { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h4-cromo--jr { grid-column: 1 / 6; }
  .h4-jlist { grid-column: 6 / 9; }
  .h4-jr__side { grid-column: 9 / 13; grid-template-columns: minmax(0, 1fr); }
}

/* ---------- Papel: tabla, pauta y mercado en cromos de jugador ---------- */
.h4-data__grid { display: grid; gap: var(--space-6) var(--grid-gap-lg); }
.h4-data__rail { display: grid; gap: var(--space-3); align-content: start; min-width: 0; }
.h4-card { padding: var(--space-3); border-radius: var(--radius-card); background: var(--card-soft); min-width: 0; }
.h4-table .standings-scroll { max-height: 520px; }
.h4-table .standings thead th { background: var(--card-soft); }
.h4-table .standings :is(th, td) { border-bottom-color: var(--brand-100); font-size: var(--fs-meta); }
.h4-table .standings tr.is-selected { background: var(--card-soft-inner); }
.h4-table .source-note { margin-top: var(--space-2); color: var(--gray-600); font-size: var(--fs-meta); }
.h4 .ad-slot__label { font-size: var(--fs-meta); color: var(--gray-600); }
.h4 .ad-slot__size, .h4 .ad-slot__cta { font-size: var(--fs-meta); }
.h4 .ad-slot__frame { border-radius: var(--radius-card); background: var(--card-soft); }
.h4-players { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-2); }
.h4-cromo__win--pair { display: flex; align-items: center; justify-content: center; gap: 6%; aspect-ratio: 16 / 10; }
.h4-pair__img { width: 32%; height: 58%; object-fit: contain; }
.h4-pair__arr { width: 22px; height: 22px; color: var(--pk-azul); }
.h4-cromo__t--name { font-size: clamp(1.375rem, 1.1rem + 1vw, 1.875rem); line-height: .95; }
.h4-route { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 6px; padding-inline: 8px; color: var(--gray-700); font-size: var(--fs-meta); }
.h4-route .icon { color: var(--pk-azul); }
.h4-st { display: inline-flex; align-items: center; gap: 6px; color: var(--gray-900); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h4-st::before { content: ""; width: 10px; height: 10px; }
.h4-st--closed::before { background: var(--pk-marino); }
.h4-st--talks::before { background: var(--pk-celeste); }
.h4-st--rumor::before { border-radius: 50%; background: var(--brand-300); }
.h4-cromo--cta { justify-content: flex-end; gap: var(--space-2); min-height: 220px; padding: var(--space-3); overflow: hidden; background: var(--card-soft-inner); }
.h4-cromo--cta .h4-dots { position: absolute; z-index: 0; top: 24px; left: 24px; fill: var(--pk-azul); }
.h4-cta__note { position: relative; color: var(--gray-700); font-size: var(--fs-meta); }
@media (max-width: 599px) {
  .h4-players { gap: var(--space-1); }
  .h4-cromo--player { padding: 6px 6px 16px; gap: 10px; }
  .h4-cromo--player .h4-cromo__band { flex-direction: row-reverse; padding-inline: 6px; }
  .h4-cromo--player .h4-num { font-size: 1.5rem; }
  .h4-cromo--player :is(.h4-cromo__t, .h4-route, .h4-cromo__meta) { padding-inline: 6px; }
  .h4-cromo--cta { min-height: 0; padding: var(--space-2); }
  .h4-cromo--cta .h4-dots { top: 16px; left: 16px; }
}
@media (min-width: 768px) { .h4-players { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (min-width: 768px) and (max-width: 1279px) { .h4-data__rail { grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); align-items: start; } }
/* La tabla necesita 4 columnas de 1280: por debajo, tabla y pauta lado a lado y el mercado debajo */
@media (min-width: 1280px) {
  .h4-data__grid { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h4-data__rail { grid-column: 1 / 5; }
  .h4-market { grid-column: 5 / 13; }
}

/* ---------- M4 · El show de las mañanas en el azul del paquete ---------- */
.h4-pgm { --h4-bg: var(--pk-azul); }
.h4-pgm__dots { top: 64px; right: 3%; fill: var(--pk-celeste); }
.h4-pgm__diag { bottom: 120px; left: 2%; stroke: var(--pk-celeste); }
.h4-pgm .h4-head { margin-bottom: var(--space-6); }
.h4-pgm__grid { display: grid; gap: var(--space-5) var(--grid-gap-lg); }
.h4-pgm__photo { position: relative; }
.h4-pgm__img { display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; object-position: var(--focus, 50% 40%); border-radius: var(--radius-media); }
.h4-lower--on-photo { position: absolute; bottom: -20px; left: var(--space-2); }
.h4-lower--on-photo .h4-lower__name { background: var(--pk-marino); }
.h4-pgm__info { display: flex; flex-direction: column; gap: var(--space-3); min-width: 0; padding-top: var(--space-3); }
.h4-pgm__lead { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.4rem + 2.2vw, 3.25rem); line-height: 1; letter-spacing: -.02em; }
.h4-week { display: flex; gap: var(--space-1); }
.h4-day { display: grid; place-items: center; width: 40px; height: 40px; border-radius: 50%; color: var(--brand-100); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h4-day.is-on { background: var(--pk-marino); color: var(--white); }
.h4-day abbr { text-decoration: none; }
.h4-sub { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1.1; }
.h4-where { display: grid; gap: var(--space-1); }
.h4-wh { display: flex; align-items: center; gap: var(--space-2); min-height: 72px; padding: 12px 16px 12px 12px; border-radius: var(--radius-card); background: var(--pk-marino); color: var(--white); }
.h4-wh__i { display: grid; place-items: center; flex: none; width: 48px; height: 48px; border-radius: 50%; background: var(--pk-celeste); color: var(--pk-marino); }
.h4-wh__b { display: grid; gap: 2px; flex: 1 1 auto; min-width: 0; }
.h4-wh__t { font-weight: var(--fw-medium); }
.h4-wh__d { color: var(--brand-100); font-size: var(--fs-meta); line-height: 1.35; }
.h4-wh > .icon { flex: none; color: var(--brand-300); }
.h4-wh:hover .h4-wh__t { text-decoration: underline; text-underline-offset: 3px; }
.h4-sub--arch { margin-top: var(--space-8); margin-bottom: var(--space-3); }
.h4-eps { display: grid; gap: var(--space-2); }
.h4-cromo--ep { min-height: 200px; padding-bottom: var(--space-3); }
.h4-cromo__t--ep { padding-right: 64px; font-size: clamp(1.5rem, 1.3rem + .6vw, 1.875rem); line-height: 1; }
.h4-ep__play { display: grid; place-items: center; width: 48px; height: 48px; border-radius: 50%; background: var(--brand-900); color: var(--white); }
.h4-cromo--ep .h4-ep__play { position: absolute; right: 16px; bottom: 16px; }
.h4-ep__play--sm { width: 36px; height: 36px; }
.h4-ep__play--sm .icon { width: 16px; height: 16px; }
@media (min-width: 768px) { .h4-eps { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (min-width: 1024px) {
  .h4-pgm__grid { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h4-pgm__photo { grid-column: 1 / 6; }
  .h4-pgm__info { grid-column: 7 / 13; padding-top: 0; }
  .h4-pgm .h4-head { margin-bottom: var(--space-8); }
}

/* ---------- Papel: Shorts ---------- */
.h4-reel { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(200px, 62%); gap: var(--space-2); }
@media (min-width: 600px) { .h4-reel { grid-auto-columns: minmax(200px, 30%); } }
@media (min-width: 1024px) { .h4-reel { grid-auto-columns: calc((100% - 4 * var(--grid-gap-lg)) / 5); gap: var(--grid-gap-lg); } .h4-shelf--shorts { margin-inline: 0; padding-inline: 0; scroll-padding-inline: 0; } }
.h4-dur { padding: 4px 10px; border-radius: var(--radius-ctrl); background: var(--brand-900); color: var(--white); font-size: var(--fs-meta); font-variant-numeric: tabular-nums; }
.h4-reel__total { margin-top: var(--space-3); color: var(--gray-700); font-size: var(--fs-meta); }
.h4-shorts .h4-note { margin-top: var(--space-1); }
.h4 .icon-btn:disabled { background: var(--gray-100); color: var(--gray-600); cursor: default; }

/* ---------- M7 · Selección: el bloque amarillo ---------- */
.h4-sel { --sel-300: #FCD116; --sel-500: #E0B400; --h4-bg: var(--sel-300); color: var(--gray-900); }
.h4-sel :where(a, button, [tabindex="0"]):focus-visible { outline-color: var(--brand-900); }
.h4-sel .btn--primary { --b-disc: var(--sel-500); --b-disc-fg: var(--brand-900); }
@media (hover: hover) and (pointer: fine) { .h4-sel .btn--primary:hover { --b-disc: var(--sel-500); } }
.h4-sel .h4-h2 { color: var(--gray-900); }
.h4-sel .h4-sel__rings { top: 40px; right: 30%; stroke: var(--brand-900); }
@media (max-width: 1279px) { .h4-sel .h4-sel__rings { display: none; } }
.h4-sel__grid { display: grid; gap: var(--space-5) var(--grid-gap-lg); }
.h4-sel__feat { position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); }
.h4-sel__photo { width: 100%; aspect-ratio: 16 / 9; border-radius: var(--radius-media); overflow: hidden; }
.h4-sel__img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 30%); }
.h4-tag--sel { background: var(--brand-900); color: var(--white); }
.h4-sel__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.75rem, 1.3rem + 1.8vw, 3rem); line-height: 1; letter-spacing: -.02em; }
.h4-sel__m { font-size: var(--fs-meta); }
.h4-sel__side { display: grid; gap: var(--space-5); align-content: start; }
.h4-vs { display: grid; justify-items: start; gap: var(--space-1); }
.h4-vs .h4-sticker { background: var(--white); }
.h4-vs__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(3rem, 2rem + 3vw, 5rem); line-height: .9; letter-spacing: -.03em; }
.h4-vs__d { font-size: var(--fs-body); font-weight: var(--fw-medium); }
.h4-sel__list { display: grid; gap: var(--space-3); }
.h4-sl { position: relative; display: grid; gap: 6px; }
.h4-sl__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1.05; }
.h4-sl__t:hover { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.h4-sl__vid { display: inline-grid; place-items: center; width: 28px; height: 28px; margin-right: 8px; border-radius: 50%; background: var(--brand-900); color: var(--white); vertical-align: 2px; }
.h4-sl__vid .icon { width: 14px; height: 14px; }
.h4-sl__m { font-size: var(--fs-meta); }
@media (min-width: 1024px) {
  .h4-sel__grid { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h4-sel__feat { grid-column: 1 / 8; }
  .h4-sel__side { grid-column: 9 / 13; }
}

/* ---------- Papel: temas ---------- */
.h4-fc__lead { position: relative; display: grid; gap: var(--space-3); padding: var(--space-1); border-radius: var(--radius-card); background: var(--card-soft); }
.h4-fc__img { display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; object-position: var(--focus, 50% 50%); border-radius: var(--radius-media); }
.h4-fc__b { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); padding: 0 var(--space-2) var(--space-2); }
.h4-fc__b > :is(.h4-cromo__dek, .h4-cromo__meta) { padding-inline: 0; }
.h4-fc__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.75rem, 1.3rem + 1.8vw, 3rem); line-height: 1; letter-spacing: -.02em; }
.h4-topics { display: grid; gap: var(--space-2); margin-top: var(--space-2); }
.h4-cromo__win--vid { display: grid; place-items: center; }
.h4-pair { display: grid; gap: var(--space-8) var(--grid-gap-lg); margin-top: var(--space-10); }
.h4-topic__lead { position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-2); }
.h4-topic__lead > :is(.h4-cromo__dek, .h4-cromo__meta) { padding-inline: 0; }
.h4-topic__img { display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; object-position: var(--focus, 50% 50%); border-radius: var(--radius-media); }
.h4-topic__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.625rem, 1.3rem + 1vw, 2.25rem); line-height: 1; letter-spacing: -.02em; }
.h4-rows { display: grid; gap: var(--space-2); margin-top: var(--space-4); }
.h4-row { position: relative; display: grid; grid-template-columns: 112px minmax(0, 1fr); gap: var(--space-2); align-items: start; padding: var(--space-1); border-radius: var(--radius-card); background: var(--card-soft); }
.h4-row__img { display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; object-position: var(--focus, 50% 50%); border-radius: var(--radius-media); }
.h4-row__img--vid { display: grid; place-items: center; background: var(--card-soft-inner); }
.h4-row__b { display: grid; gap: var(--space-1); padding-block: 4px; }
.h4-row__b .h4-cromo__meta { padding-inline: 0; }
.h4-row__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.25rem; line-height: 1.05; }
.h4-place { display: inline-flex; align-items: center; gap: 4px; }
.h4-place .icon { color: var(--pk-azul); }
.h4-credits { margin-top: var(--space-8); }
@media (min-width: 768px) { .h4-topics { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (min-width: 1024px) {
  .h4-fc__lead { grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); align-items: center; padding: var(--space-2); }
  .h4-fc__img { grid-column: 1 / 8; }
  .h4-fc__b { grid-column: 8 / 13; padding: 0 var(--space-3) 0 0; }
  .h4-topics { gap: var(--grid-gap-lg); margin-top: var(--grid-gap-lg); }
  .h4-pair { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
'''.replace("TORN_TOP", TORN_TOP).replace("TORN_BOT", TORN_BOT)

MOTION = '''
@media (prefers-reduced-motion: no-preference) {
  .h4-hero__h .h4-w > span { animation: h4-rise .7s var(--ease-out) both; animation-delay: calc(var(--i) * 50ms + 80ms); }
  .h4-hero__h .h4-key::before { animation: h4-strip .5s var(--ease-out) .55s both; }
  @keyframes h4-rise { from { transform: translateY(105%); } }
  @keyframes h4-strip { from { transform: scaleX(0); } }
  .h4-hero__rings .h4-ring { animation: h4-sonar 6s cubic-bezier(.25, .6, .3, 1) infinite both; }
  .h4-hero__rings .h4-ring:nth-child(2) { animation-delay: -2s; }
  .h4-hero__rings .h4-ring:nth-child(3) { animation-delay: -4s; }
  @keyframes h4-sonar { 0% { transform: scale(.3); opacity: 0; } 20% { opacity: 1; } 100% { transform: scale(1); opacity: 0; } }
  .h4-poster .play { transition: transform var(--dur-base) var(--ease-out); }
  .h4-poster:hover .play { transform: scale(1.06); }
}
'''

SCRIPT = '''<script>
/* Home 4: flechas del carril de Shorts (desplazan el carril y se apagan en los extremos) */
document.querySelectorAll('[data-h4-rail]').forEach(function (rail) {
  var t = rail.querySelector('[data-h4-track]'), p = rail.querySelector('[data-h4-prev]'), n = rail.querySelector('[data-h4-next]');
  if (!t || !p || !n) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  function sync() { var max = t.scrollWidth - t.clientWidth; p.disabled = t.scrollLeft <= 2; n.disabled = t.scrollLeft >= max - 2; }
  function go(d) { t.scrollBy({ left: d * t.clientWidth * 0.8, behavior: reduce.matches ? 'auto' : 'smooth' }); }
  p.addEventListener('click', function () { go(-1); }); n.addEventListener('click', function () { go(1); });
  t.addEventListener('scroll', sync, { passive: true }); window.addEventListener('resize', sync); sync();
});
</script>
'''


# ============================================================================ comprobaciones estáticas
def fix_paths(s):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', s)


def rules(css):
    flat = re.sub(r"@media[^{]*\{|@keyframes[^{]*\{", "", css)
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


def corpus(src):
    t = Texts()
    t.feed(src)
    return " ".join(t.texts), set(t.attrs)


ALLOWED_CAPS = {"FIFA", "PJ", "DG", "FC", "CC", "BY", "SA"}  # siglas y licencias tal como están en la Home


def check_static(page, main, css):
    errs = []
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    if re.search(r"[—–]", visible) or re.search(r"[—–]", css + main):
        errs.append("raya larga (— o –)")
    for bad in ("<b>", "<b ", "<strong", "<em", "<i>", "<i ", "<u>"):
        if bad in main:
            errs.append(f"etiqueta «{bad}»")
    # Textos: todo lo visible debe estar en la Home vigente
    home_text, home_attrs = corpus(SRC)
    home_norm = re.sub(r"\s+", " ", home_text)
    t = Texts()
    t.feed(main)
    for s in t.texts:
        if re.fullmatch(r"[\d\s.:,;·×+%()º]*", s):
            continue
        if s not in home_norm:
            errs.append(f"texto que no está en la Home: «{s}»")
        for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{2,}\b", s):
            if w not in ALLOWED_CAPS:
                errs.append(f"mayúsculas sostenidas: «{w}» en «{s}»")
    for s in t.attrs:
        if s not in home_attrs and s not in home_norm:
            errs.append(f"atributo legible que no está en la Home: «{s}»")
    # Fotos: cada una una sola vez (escudos y logos aparte)
    seen = {}
    for src in t.imgs:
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
            if href.startswith("#i-"):
                continue
            if f'id="{href[1:]}"' not in page:
                errs.append(f"ancla rota {href}")
            continue
        path, _, frag = href.partition("#")
        path = path.split("?")[0]
        target = (OUT.parent / path).resolve()
        if not target.exists():
            errs.append(f"enlace roto {href}")
        elif frag and target.suffix == ".html" and f'id="{frag}"' not in target.read_text(encoding="utf-8"):
            errs.append(f"ancla rota {href}")
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        if f'id="i-{nm}"' not in page:
            errs.append(f"icono {nm} sin símbolo")
    # CSS propio
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "gradient(", "blur(", "backdrop-filter", "drop-shadow", "text-shadow", "box-shadow",
                "mix-blend", "rgba(", "hsla(", "!important", "font-style", "filter:"):
        if bad in low:
            errs.append(f"«{bad}» en el CSS propio")
    allowed_hex = {"#09233C", "#041934", "#1B5A83", "#2B94CE", "#FCD116", "#E0B400"}
    for h in re.findall(r"#[0-9A-Fa-f]{3,8}\b", css):
        if h.upper() not in allowed_hex:
            errs.append(f"color literal fuera del paquete: {h}")
    outside = css.replace(MOTION, "")
    if re.search(r"\banimation\b|@keyframes", outside):
        errs.append("animación fuera del bloque de movimiento")
    for sel, decl in rules(css):
        s = sel.strip()
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight" and v not in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"):
                errs.append(f"peso {v}: {s}")
            if prop == "font-size" and not ((v.startswith("var(--fs-") and v != "var(--fs-label)") or v.startswith("clamp(") or (v.endswith("rem") and float(v[:-3]) >= .875)):
                errs.append(f"texto < 14 px: {s} {v}")
            if prop.startswith("border") and not prop.startswith("border-radius") and not prop.startswith("border-bottom-color") and v not in ("0", "none"):
                errs.append(f"borde: {s} {prop}: {v}")
            if ("--junior-" in v) and not all(re.match(r"\.h4-jr(?:$|[\s.:\[])", p.strip()) for p in s.split(",")):
                errs.append(f"rojo de Junior fuera de su módulo: {s}")
            if ("--sel-" in v or "#FCD116" in v.upper() or "#E0B400" in v.upper()) and not all(re.match(r"\.h4-sel(?:$|[\s.:\[])", p.strip()) for p in s.split(",")):
                errs.append(f"amarillo de la Selección fuera de su módulo: {s}")
            if prop in ("rotate", "transform", "scale", "translate", "clip-path") and any(x in s for x in ("h4-frame", "iframe", "h4-hero__screen")) and ".play" not in s:
                errs.append(f"el video se gira, escala o recorta: {s} {prop}")
    scr = re.search(r"\.h4-frame > :is\(iframe, \.h4-poster\) \{([^}]*)\}", css)
    if not scr:
        errs.append("falta la regla de la pantalla 16:9")
    else:
        d = dict((k.strip(), v.strip()) for k, v in re.findall(r"([a-z-]+)\s*:\s*([^;]+)", scr.group(1)))
        if not (d.get("width") == "100%" and d.get("height") == "auto" and d.get("aspect-ratio") == "16 / 9"):
            errs.append(f"la pantalla no es 16:9 al 100 %: {d}")
    for sel, d in rules(css):
        if "iframe" in sel and re.search(r"(?:^|;)\s*(width|height|inset|translate|scale|max-width|max-height)\s*:", d) and not sel.strip().endswith(":is(iframe, .h4-poster)"):
            errs.append(f"otra regla dimensiona el iframe: {sel.strip()}")
    if not re.search(r'<div class="h4-frame" data-hero-player[^>]*><a class="h4-poster" href="video.html" data-hero-poster>', main):
        errs.append("el reproductor no usa los ganchos de main.js §8")
    return errs


# ============================================================================ verificación en Chrome sin ventana (CDP)
CHECK_JS = r'''
(async () => {
  await document.fonts.ready;
  const out = { w: innerWidth, errs: [], warn: [] };
  const de = document.documentElement;
  if (de.scrollWidth > de.clientWidth + 0.5) out.errs.push(`desborde horizontal: ${de.scrollWidth} > ${de.clientWidth}`);
  const RED = ['rgb(200, 32, 47)', 'rgb(165, 25, 42)'], YEL = ['rgb(252, 209, 22)', 'rgb(224, 180, 0)'];
  const main = document.querySelector('main');
  const hidden = el => { for (let e = el; e && e !== document.body; e = e.parentElement) { const c = getComputedStyle(e);
      if (c.display === 'none' || c.visibility === 'hidden' || e.hidden || (c.clipPath === 'inset(50%)' && parseFloat(c.width) <= 1) || c.clip === 'rect(0px, 0px, 0px, 0px)') return true; }
    const r = el.getBoundingClientRect(); return r.width < 1 || r.height < 1; };
  const lum = rgb => { const m = rgb.match(/[\d.]+/g).map(Number); const f = c => { c /= 255; return c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; };
    return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); };
  const alpha = c => { const m = c.match(/[\d.]+/g); return m && m.length === 4 ? Number(m[3]) : 1; };
  const bgOf = el => { for (let e = el; e; e = e.parentElement) { const c = getComputedStyle(e), pb = getComputedStyle(e, '::before');
      if (pb.content !== 'none' && pb.position === 'absolute' && pb.zIndex === '-1' && alpha(pb.backgroundColor) > 0.5 && pb.backgroundColor !== 'rgba(0, 0, 0, 0)') return pb.backgroundColor;
      if (alpha(c.backgroundColor) > 0.5 && c.backgroundColor !== 'rgba(0, 0, 0, 0)') return c.backgroundColor; }
    return 'rgb(255, 255, 255)'; };
  const name = el => (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : el.tagName.toLowerCase());
  const all = [...main.querySelectorAll('*')];
  const seen = new Set();
  for (const el of all) {
    if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
    const c = getComputedStyle(el);
    const inJr = !!el.closest('.h4-jr'), inSel = !!el.closest('.h4-sel');
    const direct = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    const vis = !hidden(el);
    if (!vis) continue;
    if (c.boxShadow !== 'none') out.errs.push(`sombra en ${name(el)}`);
    if (/gradient/.test(c.backgroundImage)) out.errs.push(`degradado en ${name(el)}`);
    if (c.filter !== 'none' || c.backdropFilter !== 'none') out.errs.push(`filtro en ${name(el)}`);
    for (const ps of ['::before', '::after']) { const p = getComputedStyle(el, ps); if (p.content !== 'none' && (p.boxShadow !== 'none' || /gradient/.test(p.backgroundImage))) out.errs.push(`sombra o degradado en ${name(el)}${ps}`); }
    const paints = [c.backgroundColor, ...(['Top', 'Right', 'Bottom', 'Left'].filter(s => parseFloat(c['border' + s + 'Width']) > 0).map(s => c['border' + s + 'Color']))];
    if (direct) paints.push(c.color);
    for (const p of [getComputedStyle(el, '::before'), getComputedStyle(el, '::after')]) if (p.content !== 'none') paints.push(p.backgroundColor);
    if (paints.some(p => RED.includes(p)) && !inJr) out.errs.push(`rojo de Junior fuera de su módulo: ${name(el)}`);
    if (paints.some(p => YEL.includes(p)) && !inSel) out.errs.push(`amarillo fuera de la Selección: ${name(el)}`);
    if (direct) {
      const fs = parseFloat(c.fontSize), fw = c.fontWeight;
      if (fs < 13.99) out.errs.push(`texto de ${fs}px en ${name(el)}: «${el.textContent.trim().slice(0, 30)}»`);
      if (!['400', '500'].includes(fw)) out.errs.push(`peso ${fw} en ${name(el)}`);
      if (c.fontStyle !== 'normal') out.errs.push(`cursiva en ${name(el)}`);
      if (c.textTransform !== 'none') out.errs.push(`text-transform ${c.textTransform} en ${name(el)}`);
      if (c.textShadow !== 'none') out.errs.push(`sombra de texto en ${name(el)}`);
      const bg = bgOf(el), L1 = lum(c.color), L2 = lum(bg), cr = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
      const need = fs >= 24 ? 3 : 4.5;
      if (cr < need) out.errs.push(`contraste ${cr.toFixed(2)} (< ${need}) en ${name(el)}: ${c.color} sobre ${bg}`);
    }
  }
  // Objetivos táctiles ≥ 44 px (los enlaces estirados miden su card; los enlaces dentro de un texto quedan exentos)
  for (const el of main.querySelectorAll('a[href], button, [tabindex="0"], summary, input, select')) {
    if (hidden(el)) continue;
    let r = el.getBoundingClientRect();
    const a = getComputedStyle(el, '::after');
    if (a.content !== 'none' && a.position === 'absolute') { let p = el.parentElement; while (p && getComputedStyle(p).position === 'static') p = p.parentElement; if (p) r = p.getBoundingClientRect(); }
    const c = getComputedStyle(el);
    if (c.display === 'inline' && el.parentElement && [...el.parentElement.childNodes].some(n => n !== el && n.nodeType === 3 && n.textContent.trim())) continue;
    if (r.width < 43.5 || r.height < 43.5) out.errs.push(`objetivo táctil ${Math.round(r.width)}×${Math.round(r.height)} en ${name(el)} «${(el.textContent || '').trim().slice(0, 30)}»`);
  }
  // Reproductor: se pone el iframe como lo hace main.js §8 y se mide
  const f = document.querySelector('[data-hero-player]');
  const ifr = document.createElement('iframe'); ifr.title = 'prueba'; f.replaceChild(ifr, f.querySelector('[data-hero-poster]'));
  const r = ifr.getBoundingClientRect(), pr = f.getBoundingClientRect();
  if (Math.abs(r.width / r.height - 16 / 9) > 0.01) out.errs.push(`iframe no es 16:9: ${r.width}×${r.height}`);
  if (Math.abs(r.width - pr.width) > 0.5) out.errs.push(`iframe no llena el ancho: ${r.width} de ${pr.width}`);
  out.iframe = [Math.round(r.width), Math.round(r.height)];
  // Barra flotante alineada con el contenido
  const bar = document.querySelector('.site-header .masthead__inner').getBoundingClientRect();
  const cont = document.querySelector('.h4-hero .container'); const cs = getComputedStyle(cont);
  const cr = cont.getBoundingClientRect(), L = cr.left + parseFloat(cs.paddingLeft), R = cr.right - parseFloat(cs.paddingRight);
  if (Math.abs(bar.left - L) > 1 || Math.abs(bar.right - R) > 1) out.errs.push(`barra desalineada: ${bar.left}-${bar.right} vs ${L}-${R}`);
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
    await new Promise(r => setTimeout(r, 600));
    if (shotsDir) {
      await send('Runtime.evaluate', { expression: "Promise.all([...document.images].map(i => { i.loading = 'eager'; return i.decode().catch(() => 0); }))", awaitPromise: true }, sessionId);
      const m = await send('Page.getLayoutMetrics', {}, sessionId);
      const h = Math.ceil(m.cssContentSize.height);
      const s = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: h, scale: 1 } }, sessionId);
      fs.writeFileSync(`${shotsDir}/home-4-${w}.png`, Buffer.from(s.data, 'base64'));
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
    css = CSS + MOTION
    i0 = SRC.index('<main id="contenido" class="site-main" tabindex="-1">')
    i0 = SRC.index(">", i0) + 1
    i1 = SRC.index("</main>")
    page = SRC[:i0] + "\n" + main + SRC[i1:]
    page = page.replace("<body>", '<body class="h4-page">', 1)
    page = re.sub(r"<title>.*?</title>", "<title>Home 4, Estudio (opción)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    page = page.replace("</body>", SCRIPT + "</body>", 1)
    page = fix_paths(page)
    errs = check_static(page, main, css)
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
        print(f"  {r['w']:>4} px: alto {r['h']} px, iframe {r['iframe'][0]}×{r['iframe'][1]}, {len(r['errs'])} errores")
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
