#!/usr/bin/env python3
"""Home completa, dirección 1 «Revista» (noticias primero): html/nueva/opciones/home-1.html.

La Home se lee como la portada de una revista deportiva: una nota principal con titular enorme ENCIMA de la foto
(Archivo 500 al 75 %), la entradilla al lado de la foto, notas secundarias en retícula asimétrica 6/3/3 separadas
por filetes, y secciones por tema con rótulo grande. El video del programa deja de ser el hero: es un «suplemento»
a sangre en el marino del paquete gráfico (canto rasgado arriba, rejilla de puntos, diagonales) a mitad de página,
con la pantalla 16:9 verdadera (iframe al 100 %, controles nativos de YouTube) y los Shorts en el mismo pliego.

Orden: M1 portada (+ M2 últimas noticias) y tira de la fecha · M3 El partido de Junior · [M5 Junior FC | L1 tabla +
L3 publicidad] · M4 El show de las mañanas (video, horario, escaleta, programas anteriores) + M6 Shorts ·
[M7 Selección | L4 Mercado] · T-fc · [T-eu | T-ex] · créditos. Pie y pauta de cierre: los de la Home.

Reutiliza (solo lectura) la Home construida (cabecera, pie, tira de partidos, póster del partido de Junior, tabla
de posiciones y pauta lateral), el catálogo de fotos de nueva-src/imagenes.py y los CSS compartidos; añade un
<style> propio con prefijo .h1-. No toca nueva-src, los CSS compartidos, main.js, la Home real ni otras opciones.

Falla el build ante: negritas, mayúsculas sostenidas, cursivas, rayas largas, sombras, degradados, blur, rojo o
amarillo fuera de su módulo, fotos repetidas, enlaces rotos o href="#", textos que no estén en la Home actual,
pantalla que no sea 16:9 al 100 %. Después abre la página en Chrome sin ventana (protocolo DevTools, su propia
instancia) a 1440, 1024, 768 y 375 px y falla ante desborde horizontal, objetivos táctiles < 44 px, texto < 14 px,
contraste por debajo de AA o barra flotante desalineada con el contenido. SIN_NAVEGADOR=1 salta esa parte.
Uso: python3 .../gen_home_1.py [--capturas DIR]"""
import html as H
import json
import os
import random
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
BASE = HERE.parent.parent                      # propuesta/
ROOT = BASE / "html" / "nueva"
OUT = ROOT / "opciones"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")
sys.path.insert(0, str(BASE / "nueva-src"))
from imagenes import CATALOGO  # noqa: E402  (solo lectura: alt y recorte de cada foto)

M0 = SRC.index('<main id="contenido"')
M0 = SRC.index(">", M0) + 1
M1 = SRC.index("</main>")
HOME_MAIN = SRC[M0:M1]


# ============================================================================ piezas tomadas de la Home construida
def cut(start_pat, end_tag, src=SRC, after=0):
    i = src.index(start_pat, after)
    j = src.index(end_tag, i) + len(end_tag)
    return src[i:j]


TIRA = cut('<section class="tira" data-tira', "</section>")
assert TIRA.count("<section") == 1
PJ = cut('<section class="pj"', "</section>")
assert PJ.count("<section") == 1
L1 = cut('<section class="rail-module"', "</section>")
assert L1.count("<section") == 1 and 'data-module="L1"' in L1
AD_LAT = cut("<!-- slot pauta: lateral", "</aside>", HOME_MAIN)
ICONS = set(re.findall(r'id="i-([a-z0-9-]+)"', SRC))


def ico(name, cls="icon"):
    assert name in ICONS, f"icono sin símbolo en la Home: {name}"
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def foto(key, cls="", alt=None, eager=False):
    """<img> desde el catálogo: alt del catálogo (o el que se pase, "" = decorativa), recorte y dimensiones reales."""
    src_name, out_name, tipo, cat_alt, pos = CATALOGO[key]
    path = ROOT / "assets" / "img" / out_name
    w, h = Image.open(path).size
    a = cat_alt if alt is None else alt
    c = f' class="{cls}"' if cls else ""
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return f'<img{c} src="assets/img/{out_name}" alt="{H.escape(a)}" width="{w}" height="{h}" style="--focus: {pos}" {load}>'


def crest(name, cls="h1-crest"):
    m = re.search(rf'<img[^>]*src="assets/img/{re.escape(name)}\.webp"[^>]*>', SRC)
    assert m, f"escudo {name} no está en la Home"
    t = re.sub(r'\sclass="[^"]*"', "", m.group(0))
    t = re.sub(r'\salt="[^"]*"', ' alt=""', t)
    return t.replace("<img", f'<img class="{cls}"', 1)


def vh(t):
    return f'<span class="visually-hidden">{t}</span>'


def dots(cols, rows, gap=16, r=2, fill="var(--pk-celeste)", cls="h1-dots"):
    w, h = (cols - 1) * gap + 2 * r, (rows - 1) * gap + 2 * r
    c = "".join(f'<circle cx="{r + x * gap}" cy="{r + y * gap}" r="{r}"/>' for y in range(rows) for x in range(cols))
    return f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false" fill="{fill}">{c}</svg>'


DIAG = ('<svg class="h1-diag" width="48" height="24" viewBox="0 0 48 24" aria-hidden="true" focusable="false" fill="none" stroke="var(--pk-celeste)" stroke-width="2">'
        + "".join(f'<line x1="{x}" y1="24" x2="{x + 24}" y2="0"/>' for x in (0, 10, 20)) + "</svg>")
RINGS = ('<svg class="h1-rings" width="88" height="88" viewBox="0 0 88 88" aria-hidden="true" focusable="false" fill="none" stroke="var(--pk-azul)" stroke-width="2">'
         '<circle cx="44" cy="44" r="42"/><circle cx="44" cy="44" r="28"/><circle cx="44" cy="44" r="14"/></svg>')


def torn_top(n=64, depth=9.0, seed=7):
    r = random.Random(seed)
    pts = [f"{100 * i / n:.2f}% {round(r.uniform(0, depth), 1)}px" for i in range(n + 1)] + ["100% 100%", "0% 100%"]
    return "polygon(" + ", ".join(pts) + ")"


def torn_sides(n=6, depth=.12, seed=19):
    """Tira con los cantos laterales rasgados (en em, para que escale con el titular)."""
    r = random.Random(seed)
    left = [f"{round(r.uniform(0, depth), 3)}em {100 * i / n:.1f}%" for i in range(n + 1)]
    right = [f"calc(100% - {round(r.uniform(0, depth), 3)}em) {100 * (n - i) / n:.1f}%" for i in range(n + 1)]
    return "polygon(" + ", ".join(left + right) + ")"


# ============================================================================ contenido (textos tal cual en la Home)
LEAD = dict(tag="Crónica", href="articulo.html",
            t0="El día que Junior se coronó ", key="bicampeón", t1=": la noche en tres escenas",
            dek="El pitazo final, la vuelta olímpica y la madrugada en la calle 72: tres momentos para recordar la noche del título.",
            meta='<time datetime="2026-11-05">5 nov 2026</time> · 7 min de lectura')

# Últimas noticias de la Home (hp-news), en su orden: las tres primeras con foto, el resto como columna de texto
NEWS = re.findall(r'<li class="hp-news__item"><span class="hp-news__thumb[^"]*">(.*?)</span><div class="hp-news__body"><p class="hp-news__meta">(.*?)</p>'
                  r'<a class="hp-news__link" href="([^"]+)">(.*?)</a></div></li>', HOME_MAIN)
assert len(NEWS) == 8, len(NEWS)
SEC_FOTOS = ["seleccion-once", "junior-trofeo-bandera", "junior-escudo-bandera"]

PROG = dict(title="El refuerzo de Junior que nadie esperaba", host="Con Juan Salvador Bárcena",
            sched='De lunes a viernes, de <span class="h1-nw">10:00 a. m.</span> a <span class="h1-nw">12:00 m.</span>',
            next_dt="2026-11-17T10:00", next_v="Martes 17 de noviembre, 10:00 a. m.",
            next_d="Con la previa de Chile vs. Colombia, que se juega ese día a las 6:00 p. m.",
            note="Horario y escaleta según el programa; títulos, duraciones y partido del martes: dato de ejemplo.")
DAYS = [("L", "lunes", 1), ("M", "martes", 1), ("M", "miércoles", 1), ("J", "jueves", 1), ("V", "viernes", 1),
        ("S", "sábado, sin programa", 0), ("D", "domingo, sin programa", 0)]
RUNDOWN = re.findall(r'<li class="pgm-row"><time class="pgm-h" datetime="([^"]+)">[^<]*</time><span class="pgm-rb"><span class="pgm-rt">([^<]+)</span>'
                     r'<span class="pgm-rd">([^<]+)</span>', HOME_MAIN)
assert len(RUNDOWN) == 4
ARCHIVE = re.findall(r'<a class="pgm-alink" href="([^"]+)"><time class="pgm-ad" datetime="([^"]+)">([^<]+)</time><span class="pgm-at">([^<]+)</span>'
                     r'<span class="pgm-adur"><span class="visually-hidden">Duración: </span>([^<]+)</span>', HOME_MAIN)
assert len(ARCHIVE) == 3
SHORTS = [("seleccion-tecnico-zona", "Qué significa «oxigenar» una lista", "", "0:44", "44 segundos"),
          ("banderas-junior-millonarios", "Tres datos de la Fecha 19 en menos de un minuto", "", "0:48", "48 segundos"),
          ("banderas-colombia-peru", "Así se prepara la hinchada para Colombia vs. Perú", "", "0:33", "33 segundos"),
          ("seleccion-derrota", "¿Qué lateral izquierdo quieres ver?", "Pregunta del día: ", "0:19", "19 segundos"),
          ("invitado-estudio", "¿Titular o suplente? El debate del extremo", "", "0:36", "36 segundos")]

JR = [("Hinchada", "articulo.html", "Barranquilla rojiblanca: el barrio que llega al estadio desde las 3:00 p. m.", "Hace 6 horas", False),
      ("Plantel", "articulo.html", "Los once que más minutos suman en la Liga y por qué importa", "Hace 9 horas", False),
      ("Hinchada", "video.html", "El Metropolitano antes del clásico, en primera persona", "15 min", True),
      ("Tabla", "datos.html#posiciones", "Seis puntos del octavo: las cuentas de Junior para meterse entre los ocho", "Ayer", False)]

MKT = [("escudo-medellin", "escudo-junior", "2026-11-05", "Ayer", "Negociando", "talks", "Jhon Mosquera", "Medellín", "Junior", "Llega a Junior. "),
       ("escudo-tolima", "escudo-junior", "2026-11-04", "Mié 4 nov", "Cerrado", "closed", "Kevin Arboleda", "Tolima", "Junior", "Llega a Junior. "),
       ("escudo-millonarios", "escudo-junior", "2026-11-02", "Lun 2 nov", "Rumor", "rumor", "Mateo Sosa", "Millonarios", "Junior", "Llega a Junior. "),
       ("escudo-america", "escudo-medellin", "2026-10-30", "Vie 30 oct", "Negociando", "talks", "Yair Palacios", "América", "Medellín", "Entre otros clubes. "),
       ("escudo-medellin", "escudo-millonarios", "2026-10-28", "Mié 28 oct", "Cerrado", "closed", "Dylan Ortega", "Medellín", "Millonarios", "Entre otros clubes. ")]


# ============================================================================ marcado
def meta_news(m):
    """La meta de la Home («<span>Selección</span> · <time>…») con la sección en el azul de rótulo."""
    return m.replace("<span>", '<span class="h1-cat">', 1)


def portada():
    secs = []
    for i, ((thumb, meta, href, title), key) in enumerate(zip(NEWS[:3], SEC_FOTOS)):
        size = "h1-sec--lg" if i == 0 else "h1-sec--sm"
        secs.append(f'<li class="h1-sec {size}" data-h1-card><span class="h1-sec__ph">{foto(key, alt="")}</span>'
                    f'<div class="h1-sec__b"><p class="h1-meta">{meta_news(meta)}</p>'
                    f'<h3 class="h1-sec__t"><a class="h1-link" href="{href}">{title}</a></h3></div></li>')
    latest = "".join(f'<li class="h1-late" data-h1-card><p class="h1-meta">{meta_news(meta)}</p>'
                     f'<a class="h1-link h1-late__t" href="{href}">{title}</a></li>' for _, meta, href, title in NEWS[3:])
    L = LEAD
    return f'''<!-- M1 · Portada «Revista»: nota principal con el titular encima de la foto y la entradilla al lado; notas
     secundarias en retícula 6/3/3 con filetes; M2 «Últimas noticias» como columna de texto; cierra la tira de la fecha. -->
<section class="h1-front" data-module="M1" aria-labelledby="h1-lead-t">
  <div class="container home h1-front__in">
    <p class="h1-kicker h1-front__k">{L["tag"]}</p>
    <h2 class="h1-lead__t" id="h1-lead-t"><a href="{L["href"]}">{L["t0"]}<span class="h1-strip">{L["key"]}</span>{L["t1"]}</a></h2>
    <a class="h1-lead__p" href="{L["href"]}" tabindex="-1" aria-hidden="true">{foto("junior-plantel-trofeo", eager=True)}</a>
    <div class="h1-lead__s"><p class="h1-dek h1-dek--lead">{L["dek"]}</p><p class="h1-meta">{L["meta"]}</p></div>
    <section class="h1-latest" data-module="M2" aria-labelledby="h1-latest-t">
      <h3 class="h1-latest__h" id="h1-latest-t">Últimas noticias</h3>
      <ol class="h1-latest__list" role="list">{latest}</ol>
      <a class="link-action h1-latest__all" href="noticias.html">Ver todas las noticias{ico("arrow-right")}</a>
    </section>
    <ul class="h1-secs" role="list">{"".join(secs)}</ul>
    <div class="hp-tira h1-tira" id="partidos-fecha">{TIRA}</div>
  </div>
</section>
'''


def head(h_id, title, action="", cls=""):
    return f'<div class="h1-head{cls}"><h2 class="h1-head__t" id="{h_id}">{title}</h2>{action}</div>'


def btn(href, txt, extra_vh="", cls="", icon="arrow-right", collapse=True):
    t = f'<span class="btn__txt">{txt}</span>' if collapse else txt
    return f'<a class="btn btn--primary btn--end {cls}" href="{href}">{t}{vh(extra_vh) if extra_vh else ""}{ico(icon)}</a>'


def junior():
    items = []
    for topic, href, title, meta, video in JR:
        play = f'<span class="h1-jr__vid" aria-hidden="true">{ico("play-fill")}</span>' if video else ""
        hid = vh("Video: ") if video else ""
        items.append(f'<li class="h1-jr__it" data-h1-card><p class="h1-jr__topic">{topic}</p>'
                     f'<h3 class="h1-jr__t"><a class="h1-link" href="{href}">{play}{hid}{title}</a></h3><p class="h1-meta">{meta}</p></li>')
    return f'''  <!-- M3 · El partido de Junior (póster de la Home, con la publicidad superior a su lado) -->
  <div class="home__band h1-band" data-module="M3">{PJ}</div>

  <div class="h1-split">
    <!-- M5 · Junior FC: cuatro titulares en columnas con filetes y el próximo partido como línea de portada -->
    <section class="h1-jr" aria-labelledby="h1-jr-t" data-module="M5">
      {head("h1-jr-t", "Junior FC", f'<a class="link-action" href="junior.html"><span class="btn__txt">Ir a Junior FC</span>{ico("caret-right", "icon icon--sm")}</a>')}
      <ul class="h1-jr__list" role="list">{"".join(items)}</ul>
      <div class="h1-jr__next">
        <p class="h1-jr__nl">Próximo partido</p>
        <p class="h1-jr__vs">{vh("Junior contra Millonarios")}<span class="h1-jr__crests" aria-hidden="true">{crest("escudo-junior")}<span class="h1-jr__x">vs.</span>{crest("escudo-millonarios")}</span></p>
        <p class="h1-jr__nd"><span class="h1-jr__nt">Junior vs. Millonarios</span><span class="h1-meta"><time datetime="2026-11-22T18:10">Domingo 22 de noviembre, 6:10 p. m.</time> · Estadio Metropolitano</span></p>
        <a class="btn btn--primary btn--jr btn--end btn--wide h1-jr__cta" href="partido.html">Ver la previa{vh(": Junior contra Millonarios")}{ico("arrow-right")}</a>
      </div>
      <p class="h1-note">Rival, fecha y hora del próximo partido, titulares y horas: dato de ejemplo.</p>
    </section>
    <div class="h1-rail">
      {L1}
      {AD_LAT}
    </div>
  </div>
'''


def show():
    week = "".join(f'<li class="h1-day{" is-on" if on else ""}"><abbr title="{t}">{l}</abbr></li>' for l, t, on in DAYS)
    run = "".join(f'<li class="h1-slot"><time class="h1-slot__h" datetime="{t}">{t}</time><span class="h1-slot__t">{a}</span><span class="h1-slot__d">{b}</span></li>'
                  for t, a, b in RUNDOWN)
    arch = "".join(f'<li class="h1-arch__it" data-h1-card><time class="h1-arch__d" datetime="{dt}">{d}</time>'
                   f'<a class="h1-link h1-arch__t" href="{href}">{t}</a><span class="h1-arch__dur">{vh("Duración: ")}{dur}</span></li>'
                   for href, dt, d, t, dur in ARCHIVE)
    shorts = "".join(f'<li class="h1-short"><a class="h1-short__a" href="shorts.html"><span class="h1-short__ph">{foto(k, alt="")}'
                     f'<span class="h1-short__dur" aria-hidden="true">{d}</span></span>'
                     f'<span class="h1-short__t">{vh("Video: " + pre)}{t}{vh(", " + secs)}</span></a></li>' for k, t, pre, d, secs in SHORTS)
    return f'''<!-- M4 + M6 · Suplemento de video: pliego a sangre en el marino del paquete gráfico, canto rasgado arriba.
     Pantalla 16:9 verdadera (iframe al 100 %, controles nativos de YouTube, sin autoplay: está a mitad de página);
     al aire, la transmisión (guion de la página tras main.js §7). Sin JS o con ahorro de datos: portada con play. -->
<section class="h1-show" aria-labelledby="h1-show-t" data-module="M4">
  <div class="container h1-show__in">
    <div class="h1-show__head"><h2 class="h1-show__h" id="h1-show-t">El show de las mañanas</h2>{dots(8, 3, cls="h1-dots h1-show__dots")}
      <a class="btn btn--secondary btn--end" href="videos.html#programas"><span class="btn__txt">Todos los programas</span>{ico("arrow-right")}</a></div>
    <div class="h1-tv">
      <div class="h1-frame" data-h1-frame><a class="h1-poster" href="video.html">{foto("js-2")}<span class="play play--lg">{ico("play-fill")}</span>{vh("Ver el video")}</a></div>
      <p class="h1-tv__l"><span class="only-fuera">Último programa</span><span class="only-aire" hidden>El programa en vivo</span></p>
      <h3 class="h1-tv__t"><a href="video.html">{vh("Video: ")}{PROG["title"]}</a></h3>
    </div>
    <div class="h1-show__side">
      <p class="h1-show__host">{PROG["host"]}</p>
      <p class="h1-show__when">{PROG["sched"]}</p>
      <ul class="h1-week" role="list" aria-label="Días con programa">{week}</ul>
      <p class="h1-next"><span class="h1-next__l">Próximo programa</span><span class="h1-next__v"><time datetime="{PROG["next_dt"]}">{PROG["next_v"]}</time></span><span class="h1-next__d">{PROG["next_d"]}</span></p>
      <h3 class="h1-show__sub">Dónde verlo</h3>
      <ul class="h1-where" role="list">
        <li><a class="h1-w" href="en-vivo.html"><span class="h1-w__i">{ico("monitor-play-fill")}</span><span class="h1-w__b"><span class="h1-w__t">En vivo, aquí en la web</span><span class="h1-w__d">Video y chat mientras está al aire</span></span>{ico("caret-right", "icon icon--sm")}</a></li>
        <li><a class="h1-w" href="https://www.youtube.com/" target="_blank" rel="noopener"><span class="h1-w__i">{ico("youtube-logo")}</span><span class="h1-w__b"><span class="h1-w__t">En YouTube</span><span class="h1-w__d">Suscríbase y reciba el aviso cuando empiece</span></span>{ico("arrow-up-right", "icon icon--sm")}{vh(" (se abre en una pestaña nueva)")}</a></li>
      </ul>
    </div>
    <div class="h1-run">
      <h3 class="h1-show__h3">{DIAG}Así va cada mañana</h3>
      <ol class="h1-slots" role="list">{run}</ol>
    </div>
    <div class="h1-arch">
      <h3 class="h1-show__h3">Programas anteriores</h3>
      <ol class="h1-arch__list" role="list">{arch}</ol>
      <p class="h1-note h1-note--dark">{PROG["note"]}</p>
    </div>
    <section class="h1-shorts" aria-labelledby="h1-shorts-t" data-module="M6">
      <div class="h1-show__head h1-shorts__head"><h2 class="h1-show__h" id="h1-shorts-t">Shorts</h2>{RINGS}
        <a class="btn btn--secondary btn--end" href="shorts.html"><span class="btn__txt">Ver todos</span>{vh(" los Shorts")}{ico("arrow-right")}</a></div>
      <div class="h1-shorts__scroll" role="region" aria-label="Carril de Shorts, se desplaza de lado" tabindex="0"><ol class="h1-shorts__list" role="list">{shorts}</ol></div>
      <p class="h1-shorts__foot"><span class="h1-shorts__total">5 Shorts · 3:00 en total</span><span class="h1-note h1-note--dark">Títulos y duraciones de los Shorts: dato de ejemplo.</span></p>
    </section>
  </div>
</section>
'''


def sel_mkt():
    mk = []
    for a, b, dt, d, st, sk, name, fr, to, kind in MKT:
        mk.append(f'<li class="h1-mk" data-h1-card><span class="h1-mk__crests" aria-hidden="true">{crest(a)}{crest(b)}</span>'
                  f'<span class="h1-mk__b"><span class="h1-meta"><time datetime="{dt}">{d}</time> <span aria-hidden="true">·</span> '
                  f'<span class="h1-mk__st h1-mk__st--{sk}">{st}</span></span>'
                  f'<a class="h1-link h1-mk__name" href="mercado.html">{name}</a>'
                  f'<span class="h1-mk__route">{vh(kind)}<span>{fr}</span>{ico("arrow-right", "icon icon--sm")}{vh(" a ")}<span>{to}</span></span></span></li>')
    return f'''  <div class="h1-split h1-split--b">
    <!-- M7 · Selección Colombia: foto y nota con el amarillo de la camiseta solo en el rótulo y en la placa del próximo partido -->
    <section class="h1-sel" aria-labelledby="h1-sel-t" data-module="M7">
      {head("h1-sel-t", "Selección Colombia", btn("seleccion.html", "Ir a la Selección"))}
      <article class="h1-sel__feat" data-h1-card>
        <span class="h1-sel__ph">{foto("seleccion-tecnico-retrato")}</span>
        <div class="h1-sel__b">
          <p class="h1-sel__tag">Convocatoria</p>
          <h3 class="h1-sel__t"><a class="h1-link" href="articulo.html">Qué pide el técnico al medio campo para el amistoso con Perú</a></h3>
          <p class="h1-meta"><time datetime="2026-11-06T11:00-05:00">Hace 9 horas</time> · 5 min de lectura</p>
          <p class="h1-sel__next">{foto("Logotipo_FPF_2016", "h1-sel__logo", alt="")}<span class="h1-sel__nx"><span class="h1-sel__nt">Vs. Perú</span><time datetime="2026-11-13T19:30-05:00">Vie 13 nov · 7:30 p. m.</time></span></p>
        </div>
      </article>
      <ul class="h1-sel__list" role="list">
        <li class="h1-sel__li" data-h1-card><a class="h1-link" href="articulo.html">Perú, en cinco claves: cómo juega y dónde duele</a><span class="h1-meta">Rival · Hace 10 horas</span></li>
        <li class="h1-sel__li" data-h1-card><a class="h1-link" href="video.html"><span class="h1-sel__vid" aria-hidden="true">{ico("play-fill")}</span>{vh("Video: ")}Debate: ¿es Perú el rival ideal para esta fecha FIFA?</a><span class="h1-meta">Debate · 19 min</span></li>
      </ul>
    </section>
    <!-- L4 · Mercado de fichajes: lista de pases con escudos, estado en texto -->
    <section class="h1-mkt" aria-labelledby="h1-mkt-t" data-module="L4">
      {head("h1-mkt-t", "Mercado de fichajes", cls=" h1-head--rail")}
      <ol class="h1-mkt__list" role="list">{"".join(mk)}</ol>
      <div class="h1-mkt__foot"><p class="h1-note">Nombres y datos de ejemplo.</p>{btn("mercado.html", "Ver todo", " el mercado de fichajes", "btn--wide", collapse=False)}</div>
    </section>
  </div>
'''


def topics():
    def more(k, tag, href, title, dek, meta, video=False):
        ph = (f'<span class="h1-fc__ph h1-fc__ph--vid" aria-hidden="true">{dots(5, 3, cls="h1-dots")}<span class="h1-play">{ico("play-fill")}</span></span>' if video
              else f'<span class="h1-fc__ph">{foto(k)}</span>')
        return (f'<li class="h1-fc__it" data-h1-card>{ph}<div class="h1-fc__ib"><p class="h1-kicker">{tag}</p>'
                f'<h3 class="h1-fc__t"><a class="h1-link" href="{href}">{vh("Video: ") if video else ""}{title}</a></h3>'
                f'<p class="h1-fc__d">{dek}</p><p class="h1-meta">{meta}</p></div></li>')

    def row(href, title, meta, video=False):
        play = f'<span class="h1-row__vid" aria-hidden="true">{ico("play-fill")}</span>' if video else ""
        return (f'<li class="h1-row" data-h1-card>{play}<div class="h1-row__b"><h3 class="h1-row__t"><a class="h1-link" href="{href}">{vh("Video: ") if video else ""}{title}</a></h3>'
                f'<p class="h1-meta">{meta}</p></div></li>')

    pin = lambda p: f'<span class="h1-place">{ico("map-pin", "icon icon--sm")}{p}</span>'
    fc_more = (more("tema-fc-1", "Previa", "articulo.html", "Tolima y América se miran en la zona media: la Fecha 20 los empareja",
                    "Los dos llegan con rachas opuestas al sábado en Ibagué; lo que se juegan en la lucha por los cuadrangulares.",
                    '<time datetime="2026-11-06T06:30-05:00">Hace 5 horas</time> · 4 min de lectura')
               + more("tema-fc-2", "Táctica", "articulo.html", "Millonarios y Medellín cierran la fecha con un duelo de contrastes",
                      "Uno defiende de más, el otro ataca de más. El domingo se mide cuál idea rinde mejor.",
                      '<time datetime="2026-11-05">Ayer</time> · 5 min de lectura')
               + more(None, "Video", "video.html", "La mesa elige al técnico revelación del semestre en la Liga",
                      "Tres candidatos, una votación y una discusión que se fue de las manos.", '<time datetime="2026-11-04">Mié 4 nov</time> · 24 min', video=True))
    eu_rows = (row("articulo.html", "El clásico de España que se decide por las bandas", '<time datetime="2026-11-03">Mar 3 nov</time> · 6 min de lectura')
               + row("articulo.html", "Qué se espera de la Champions esta semana: cinco partidos para no perderse", '<time datetime="2026-11-02">Lun 2 nov</time> · 4 min de lectura')
               + row("video.html", "Europa en diez minutos: lo que dejó el fin de semana", f'<time datetime="2026-11-02">Lun 2 nov</time> · {vh("Duración: ")}11 min', video=True))
    ex_rows = (row("articulo.html", "Un delantero colombiano en la liga de Brasil llega al décimo gol", f'{pin("Brasil")} · <time datetime="2026-11-04">Mié 4 nov</time> · 4 min de lectura')
               + row("articulo.html", "Colombianos en Europa: quién juega, quién espera y quién vuelve", f'{pin("Europa")} · <time datetime="2026-11-02">Lun 2 nov</time> · 6 min de lectura')
               + row("video.html", "El arquero colombiano de la liga de México que se volvió especialista en penales",
                     f'{pin("México")} · <time datetime="2026-11-01">Dom 1 nov</time> · {vh("Duración: ")}12 min', video=True))

    def side(mod, hid, title, href, vhx, k, tag, t0, key, t1, dek, meta, rows):
        return f'''    <section class="h1-col" aria-labelledby="{hid}" data-module="{mod}">
      {head(hid, title, btn(href, "Ver todo", vhx))}
      <article class="h1-col__lead" data-h1-card><span class="h1-col__ph">{foto(k)}</span><p class="h1-kicker">{tag}</p>
        <h3 class="h1-col__t"><a class="h1-link" href="articulo.html">{t0}{key}{t1}</a></h3><p class="h1-dek">{dek}</p><p class="h1-meta">{meta}</p></article>
      <ul class="h1-rows" role="list">{rows}</ul>
    </section>
'''
    return f'''  <!-- T-fc · Fútbol colombiano: foto a la izquierda y texto a la derecha; tres notas en columnas con filetes -->
  <section class="h1-fc" aria-labelledby="h1-fc-t" data-module="T-fc">
    {head("h1-fc-t", "Fútbol colombiano", btn("noticias.html?tema=futbol-colombiano", "Ver todo", " de Fútbol colombiano"))}
    <article class="h1-fc__lead" data-h1-card><span class="h1-fc__lph">{foto("tema-fc-3")}</span>
      <div class="h1-fc__lb"><p class="h1-kicker">Análisis</p><h3 class="h1-fc__lt"><a class="h1-link" href="articulo.html">Abajo de la tabla: cuatro equipos y un descenso que ya se calcula</a></h3>
      <p class="h1-dek">Con 15 puntos el último y 18 el 19.º, la tabla del promedio empieza a pesar más que la de la Liga.</p>
      <p class="h1-meta"><time datetime="2026-11-06T08:00-05:00">Hace 3 horas</time> · 4 min de lectura</p></div></article>
    <ul class="h1-fc__more" role="list">{fc_more}</ul>
  </section>

  <!-- T-eu | T-ex · dos columnas de revista separadas por un filete -->
  <div class="h1-pair">
{side("T-eu", "h1-eu-t", "Europa", "noticias.html?tema=europa", " de Europa", "tema-eu-3", "Análisis", "Un grande de Inglaterra pierde el ", "liderato", ": tres razones del tropiezo",
      "Una racha de cuatro partidos sin ganar y un problema de salida que el rival supo explotar.", '<time datetime="2026-11-05">Ayer</time> · 5 min de lectura', eu_rows)}
{side("T-ex", "h1-ex-t", "Colombianos en el exterior", "noticias.html?tema=colombianos-exterior", " de Colombianos en el exterior", "tema-ex-1", "Portugal",
      "El extremo colombiano que gana ", "minutos", " en un club de Portugal",
      "Pasó de suplente a titular en tres semanas. Lo que cambió en su rol y lo que le pide el entrenador.",
      f'{pin("Portugal")} · <time datetime="2026-11-05">Ayer</time> · 4 min de lectura', ex_rows)}
  </div>
  <p class="h1-note h1-credits">Fotos de Wikimedia Commons: Remux (CC BY-SA 4.0), Ángel Páez (CC BY 4.0), Steffen Prößdorf (CC BY-SA 4.0), Vincenzo.togni (CC BY-SA 4.0), Fra Casa (CC0), Hayden Schiff (CC BY 2.0) y jmmuguerza (CC BY-SA 3.0). Las imágenes son ilustrativas. Notas, horas y datos de estas secciones: de ejemplo, sin nombres reales.</p>
'''


def build_main():
    return ("\n<!-- ======================================================================\n"
            "     HOME 1 · «Revista» (propuesta). Noticias primero: M1 portada + M2 últimas · tira · M3 · [M5 | L1 + L3] ·\n"
            "     [M4 + M6 suplemento de video] · [M7 | L4] · T-fc · [T-eu | T-ex]. Cada foto una sola vez.\n"
            "     ====================================================================== -->\n"
            '<h1 class="visually-hidden">Portada de Habla Deportes</h1>\n'
            + portada()
            + '<div class="container home h1-body">\n' + junior() + "</div>\n"
            + show()
            + '<div class="container home h1-body">\n' + sel_mkt() + topics() + "</div>\n")


# ============================================================================ estilos propios (.h1-)
TORN_TOP = torn_top()
TORN_STRIP = torn_sides()
CSS = '''
/* ===== Home 1 «Revista» =====
   Retícula: 1 columna en móvil (16 de margen), 6 en tableta (24), 12 desde 1024 (32 de margen, 24 de medianil).
   Tipografía: Archivo 500 al 75 % para titulares de portada y rótulos (tipografía como imagen); Archivo 500 al 100 %
   para titulares de nota; Inter 400/500 para entradillas, meta y listas. Filetes de 1 px en brand-100 (en el pliego
   marino, en el azul del paquete). Fotos a color natural con radio de 16; cards suaves solo en la tabla y la pauta. */
.h1-page main { overflow-x: clip; }
:is(.h1-front__in, .h1-show__in, .h1-split, .h1-rail, .h1-pair, .h1-secs, .h1-fc__lead, .h1-sel__feat) > * { min-width: 0; }
/* Piezas compartidas de la Home dentro de esta página: texto a 14 px como mínimo y meta del póster de Junior en blanco pleno (AA) */
.h1-page main :is(.pj-sp__label, .pj-sp__lg, .pj-sp__sm, .pj-sp__cta, .standings th, .standings abbr, .standings-legend, .source-note, .ad-slot__label, .ad-slot__cta, .ad-slot__size) { font-size: var(--fs-meta); }
.h1-page main .pj :is(.pj__meta, .pj__facts__l) { color: var(--white); }
.h1-body { padding-bottom: var(--space-2); }
:where(.h1-front, .h1-body, .h1-show) :where(h2, h3, p, ol, ul) { margin: 0; }
.h1-link { color: inherit; text-decoration: none; }
[data-h1-card] { position: relative; }
.h1-link::after { content: ""; position: absolute; inset: 0; z-index: 1; }
.h1-link:hover, [data-h1-card]:hover .h1-link { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: .14em; }
.h1-link:focus-visible { outline: 0; }
[data-h1-card]:has(.h1-link:focus-visible) { outline: var(--focus-width) solid var(--color-focus); outline-offset: 4px; border-radius: var(--radius-media); }
.h1-meta { color: var(--gray-600); font-size: var(--fs-meta); line-height: var(--lh-ui); font-variant-numeric: tabular-nums; }
.h1-cat { color: var(--brand-700); font-weight: var(--fw-medium); }
.h1-kicker { display: flex; align-items: center; gap: var(--space-1); color: var(--brand-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: var(--lh-ui); }
.h1-kicker::before { content: ""; flex: none; width: 8px; height: 8px; background: var(--pk-azul); }
.h1-dek { max-width: 60ch; color: var(--gray-700); font-size: var(--fs-body); line-height: 1.5; }
.h1-note { color: var(--gray-600); font-size: var(--fs-meta); line-height: var(--lh-ui); }
.h1-nw { white-space: nowrap; }
.h1-place { display: inline-flex; align-items: center; gap: 4px; }
.h1-place .icon { color: var(--brand-600); }
.h1-crest { display: block; width: 32px; height: 32px; object-fit: contain; }
img { max-width: 100%; }
:is(.h1-lead__p, .h1-sec__ph, .h1-sel__ph, .h1-fc__lph, .h1-fc__ph, .h1-col__ph, .h1-short__ph) { position: relative; display: block; overflow: hidden; border-radius: var(--radius-media); background: var(--card-soft); }
:is(.h1-lead__p, .h1-sec__ph, .h1-sel__ph, .h1-fc__lph, .h1-fc__ph, .h1-col__ph, .h1-short__ph) img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); filter: none; }

/* Rótulo de sección: filete fino arriba, nombre grande, acción a la derecha */
.h1-head { display: flex; align-items: center; justify-content: space-between; gap: var(--space-2); margin-bottom: var(--space-3); padding-top: var(--space-2); border-top: 1px solid var(--brand-100); }
.h1-head__t { min-width: 0; color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.25rem, 1.7rem + 1.8vw, 3.25rem); line-height: 1; letter-spacing: -.02em; }
.h1-head--rail .h1-head__t { font-size: 2.25rem; }
.h1-pair .h1-head__t { font-size: clamp(2rem, 1.6rem + 1vw, 2.5rem); }

/* ---------- M1 · Portada ---------- */
.h1-front { padding-top: 88px; }
.h1-front__in { display: grid; grid-template-columns: minmax(0, 1fr); grid-template-areas: "k" "t" "p" "s" "x" "l" "m"; }
.h1-front__k { grid-area: k; margin-bottom: var(--space-2); }
.h1-lead__t { grid-area: t; margin-bottom: var(--space-3); color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%;
  font-size: clamp(2.5rem, 1rem + 4.6vw, 5.25rem); line-height: .98; letter-spacing: -.025em; text-wrap: balance; }
.h1-lead__t a { color: inherit; text-decoration: none; }
.h1-lead__t a:hover { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .1em; }
.h1-strip { position: relative; isolation: isolate; padding: 0 .1em; margin: 0 -.02em; color: var(--pk-marino); white-space: nowrap; }
.h1-strip::before { content: ""; position: absolute; inset: .1em 0 0; z-index: -1; background: var(--pk-celeste); clip-path: TORN_STRIP; rotate: -1.5deg; }
.h1-lead__p { grid-area: p; aspect-ratio: 3 / 2; }
.h1-lead__s { grid-area: s; display: grid; gap: var(--space-2); align-content: start; padding-top: var(--space-3); }
.h1-dek--lead { color: var(--gray-900); font-size: clamp(1.125rem, 1rem + .4vw, 1.375rem); line-height: 1.45; }
.h1-latest { grid-area: l; padding-top: var(--space-5); }
.h1-latest__h { padding-bottom: var(--space-1); color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 2rem; line-height: 1; letter-spacing: -.02em; }
.h1-late { display: grid; gap: 4px; padding: var(--space-2) 0; border-top: 1px solid var(--brand-100); }
.h1-late__t { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.125rem; line-height: 1.25; }
.h1-latest__all { margin-top: var(--space-1); }
.h1-secs { grid-area: x; display: grid; margin-top: var(--space-5); border-top: 1px solid var(--brand-100); }
.h1-sec { display: grid; grid-template-columns: minmax(0, 1fr) 104px; gap: var(--space-2); align-items: start; padding: var(--space-3) 0; }
.h1-sec + .h1-sec { border-top: 1px solid var(--brand-100); }
.h1-sec__ph { aspect-ratio: 1; grid-column: 2; grid-row: 1; }
.h1-sec__b { display: grid; gap: var(--space-1); grid-column: 1; grid-row: 1; }
.h1-sec__t { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.25rem; line-height: 1.2; letter-spacing: -.01em; }
.h1-sec--lg { grid-template-columns: minmax(0, 1fr); }
.h1-sec--lg .h1-sec__ph { grid-column: 1; grid-row: 1; aspect-ratio: 16 / 10; }
.h1-sec--lg .h1-sec__b { grid-row: 2; }
.h1-sec--lg .h1-sec__t { font-size: clamp(1.5rem, 1.2rem + 1vw, 1.875rem); line-height: 1.12; }
.h1-tira { grid-area: m; padding-top: var(--space-5); }
.h1-tira .tira__item.is-junior :is(.tira__when, .tira__state) { color: var(--brand-700); }

/* ---------- M3 · Junior (rojo solo aquí) ---------- */
.h1-band { margin-top: var(--space-10); }
.h1-split { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-8); margin-top: var(--space-10); }
.h1-rail { display: grid; gap: var(--space-3); align-content: start; }
.h1-jr__list { display: grid; grid-template-columns: minmax(0, 1fr); }
.h1-jr__it { display: grid; gap: var(--space-1); align-content: start; padding: var(--space-3) 0; border-top: 1px solid var(--brand-100); }
.h1-jr__it:first-child { border-top: 0; padding-top: 0; }
.h1-jr__topic { color: var(--junior-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: var(--lh-ui); }
.h1-jr__t { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: clamp(1.25rem, 1.1rem + .5vw, 1.5rem); line-height: 1.18; letter-spacing: -.01em; }
.h1-jr__vid { display: inline-grid; place-items: center; width: 28px; height: 28px; margin-right: var(--space-1); vertical-align: -4px; border-radius: 50%; background: var(--junior-600); color: var(--white); }
.h1-jr__vid .icon { width: 14px; height: 14px; translate: 1px 0; }
.h1-jr__next { display: grid; gap: var(--space-2); margin-top: var(--space-4); padding-top: var(--space-3); border-top: 1px solid var(--brand-100); }
.h1-jr__nl { color: var(--junior-700); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h1-jr__crests { display: flex; align-items: center; gap: var(--space-2); }
.h1-jr__crests .h1-crest { width: 48px; height: 48px; }
.h1-jr__x { color: var(--gray-600); font-size: var(--fs-meta); }
.h1-jr__nd { display: grid; gap: 4px; }
.h1-jr__nt { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.6rem + 1.4vw, 2.75rem); line-height: 1; letter-spacing: -.02em; }
.h1-jr .h1-note { margin-top: var(--space-3); }

/* ---------- M4 + M6 · Suplemento de video (marino del paquete, canto rasgado) ---------- */
.h1-show { margin-top: var(--space-10); padding: calc(var(--space-8) + 9px) 0 var(--space-8); background: var(--pk-marino); color: var(--white); clip-path: TORN_TOP; }
.h1-show__in { display: grid; grid-template-columns: minmax(0, 1fr); grid-template-areas: "h" "tv" "side" "run" "arch" "sh"; row-gap: var(--space-5); }
.h1-show__head { grid-area: h; display: flex; align-items: center; gap: var(--space-2); }
.h1-show__head > .btn { margin-left: auto; }
.h1-show__h { min-width: 0; color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2.25rem, 1.7rem + 1.8vw, 3.25rem); line-height: 1; letter-spacing: -.02em; }
.h1-show .btn--secondary:focus-visible, .h1-show a:focus-visible, .h1-show [tabindex]:focus-visible { outline: var(--focus-width) solid var(--white); outline-offset: 3px; }
.h1-show__dots, .h1-rings { display: none; }
.h1-tv { grid-area: tv; min-width: 0; }
.h1-frame { position: relative; }
.h1-frame > :is(iframe, .h1-poster) { position: relative; display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; border: 0; border-radius: var(--radius-media); overflow: hidden; background: var(--pk-hondo); }
.h1-poster img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); filter: none; }
.h1-poster .play { top: 50%; bottom: auto; left: 50%; translate: -50% -50%; }
.h1-tv__l { margin-top: var(--space-3); color: var(--brand-300); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h1-tv__t { margin-top: var(--space-1); color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.3rem + 2.2vw, 3rem); line-height: 1.02; letter-spacing: -.02em; }
.h1-tv__t a { display: inline-block; padding-block: 4px; color: inherit; text-decoration: none; }
.h1-tv__t a:hover { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: .1em; }
.h1-show__side { grid-area: side; display: grid; gap: var(--space-3); align-content: start; }
.h1-show__host { color: var(--brand-300); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h1-show__when { margin-top: calc(-1 * var(--space-2)); color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.75rem; line-height: 1.15; letter-spacing: -.01em; }
.h1-week { display: flex; gap: 6px; }
.h1-day { display: grid; place-items: center; width: 36px; height: 36px; border-radius: 50%; color: var(--brand-300); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h1-day abbr { text-decoration: none; }
.h1-day.is-on { background: var(--pk-celeste); color: var(--pk-marino); }
.h1-next { display: grid; gap: 4px; padding-top: var(--space-3); border-top: 1px solid var(--pk-azul); }
.h1-next__l, .h1-show__sub { color: var(--brand-300); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h1-next__v { color: var(--white); font-size: var(--fs-standfirst); font-weight: var(--fw-medium); }
.h1-next__d { color: var(--brand-100); font-size: var(--fs-ui); line-height: 1.45; }
.h1-show__sub { padding-top: var(--space-3); border-top: 1px solid var(--pk-azul); }
.h1-where { display: grid; margin-top: calc(-1 * var(--space-2)); }
.h1-w { display: grid; grid-template-columns: 40px minmax(0, 1fr) auto; align-items: center; gap: var(--space-2); min-height: 64px; color: var(--white); text-decoration: none; }
.h1-where li + li .h1-w { border-top: 1px solid var(--pk-azul); }
.h1-w__i { display: grid; place-items: center; width: 40px; height: 40px; border-radius: 50%; background: var(--pk-azul); color: var(--white); }
.h1-w__b { display: grid; gap: 2px; }
.h1-w__t { font-size: var(--fs-body); font-weight: var(--fw-medium); }
.h1-w__d { color: var(--brand-100); font-size: var(--fs-meta); }
.h1-w > .icon { color: var(--brand-300); }
.h1-w:hover .h1-w__t { text-decoration: underline; text-underline-offset: 3px; }
.h1-show__h3 { display: flex; align-items: center; gap: var(--space-2); padding-top: var(--space-3); border-top: 1px solid var(--pk-azul); color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1.05; }
.h1-run { grid-area: run; }
.h1-slots { display: grid; grid-template-columns: minmax(0, 1fr); margin-top: var(--space-2); }
.h1-slot { display: grid; grid-template-columns: 72px minmax(0, 1fr); column-gap: var(--space-2); row-gap: 2px; padding: var(--space-2) 0; }
.h1-slot + .h1-slot { border-top: 1px solid var(--pk-azul); }
.h1-slot__h { grid-row: 1 / 3; color: var(--pk-celeste); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; font-variant-numeric: tabular-nums; }
.h1-slot__t { color: var(--white); font-size: var(--fs-body); font-weight: var(--fw-medium); }
.h1-slot__d { color: var(--brand-100); font-size: var(--fs-meta); line-height: 1.4; }
.h1-arch { grid-area: arch; }
.h1-arch__list { display: grid; grid-template-columns: minmax(0, 1fr); margin-top: var(--space-2); }
.h1-arch__it { display: grid; gap: 4px; align-content: start; padding: var(--space-2) 0; }
.h1-arch__it + .h1-arch__it { border-top: 1px solid var(--pk-azul); }
.h1-arch__d, .h1-arch__dur { color: var(--brand-300); font-size: var(--fs-meta); font-variant-numeric: tabular-nums; }
.h1-arch__t { color: var(--white); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.25rem; line-height: 1.2; }
.h1-note--dark { color: var(--brand-300); }
.h1-arch .h1-note { margin-top: var(--space-2); }
.h1-shorts { grid-area: sh; padding-top: var(--space-3); }
.h1-shorts__head { margin-bottom: var(--space-3); }
.h1-shorts__scroll { position: relative; margin-inline: calc(-1 * var(--page-margin)); padding-inline: var(--page-margin); overflow-x: auto; scroll-snap-type: x mandatory; scroll-padding-inline: var(--page-margin); scrollbar-width: none; }
.h1-shorts__scroll:focus-visible { outline-offset: -2px; }
.h1-shorts__list { display: grid; grid-auto-flow: column; grid-auto-columns: 62%; gap: var(--space-2); padding-bottom: var(--space-1); }
.h1-short { position: relative; scroll-snap-align: start; }
.h1-short__a { display: grid; gap: 12px; color: var(--white); text-decoration: none; }
.h1-short__ph { aspect-ratio: 9 / 16; background: var(--pk-hondo); }
.h1-short__dur { position: absolute; left: var(--space-1); bottom: var(--space-1); padding: 2px 8px; border-radius: var(--radius-round); background: var(--brand-900); color: var(--white); font-size: var(--fs-meta); font-variant-numeric: tabular-nums; }
.h1-short__t { font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.3; }
.h1-short__a:hover .h1-short__t { text-decoration: underline; text-underline-offset: 3px; }
.h1-shorts__foot { display: flex; flex-wrap: wrap; gap: var(--space-1) var(--space-3); margin-top: var(--space-3); }
.h1-shorts__total { color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); }

/* ---------- M7 · Selección (amarillo solo aquí) | L4 · Mercado ---------- */
.h1-sel { --sel-300: #FCD116; }
.h1-sel__feat { display: grid; gap: var(--space-3); }
.h1-sel__ph { aspect-ratio: 16 / 10; }
.h1-sel__b { display: grid; gap: var(--space-2); align-content: start; }
.h1-sel__tag { justify-self: start; padding: 4px 10px; border-radius: var(--radius-ctrl); background: var(--sel-300); color: var(--gray-900); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h1-sel__t { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.6rem + 1.2vw, 2.5rem); line-height: 1.02; letter-spacing: -.02em; }
.h1-sel__next { display: flex; align-items: center; gap: var(--space-2); justify-self: start; margin-top: var(--space-1); padding: 12px 20px 12px 12px; border-radius: var(--radius-media); background: var(--sel-300); color: var(--gray-900); }
.h1-sel__logo { width: 40px; height: 40px; object-fit: contain; }
.h1-sel__nx { display: grid; font-size: var(--fs-meta); }
.h1-sel__nt { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.375rem; line-height: 1.1; }
.h1-sel__list { display: grid; grid-template-columns: minmax(0, 1fr); margin-top: var(--space-3); }
.h1-sel__li { display: grid; gap: 4px; padding: var(--space-2) 0; border-top: 1px solid var(--brand-100); color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.25rem; line-height: 1.2; }
.h1-sel__li .h1-meta { font-family: var(--font-text); font-weight: var(--fw-regular); }
.h1-sel__vid { display: inline-grid; place-items: center; width: 28px; height: 28px; margin-right: var(--space-1); vertical-align: -4px; border-radius: 50%; background: var(--brand-900); color: var(--white); }
.h1-sel__vid .icon { width: 14px; height: 14px; translate: 1px 0; }
.h1-mkt__list { display: grid; }
.h1-mk { display: grid; grid-template-columns: 56px minmax(0, 1fr); gap: var(--space-2); align-items: start; padding: var(--space-2) 0; border-top: 1px solid var(--brand-100); }
.h1-mk:first-child { border-top: 0; padding-top: 0; }
.h1-mk__crests { display: grid; grid-template-columns: repeat(2, 28px); padding-top: 4px; }
.h1-mk__crests .h1-crest { width: 28px; height: 28px; }
.h1-mk__crests .h1-crest + .h1-crest { translate: -6px 14px; }
.h1-mk__b { display: grid; gap: 2px; }
.h1-mk__st { color: var(--brand-700); font-weight: var(--fw-medium); }
.h1-mk__name { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.25rem; line-height: 1.2; }
.h1-mk__route { display: inline-flex; align-items: center; gap: 6px; color: var(--gray-700); font-size: var(--fs-meta); }
.h1-mk__route .icon { color: var(--brand-600); }
.h1-mkt__foot { display: grid; gap: var(--space-2); margin-top: var(--space-3); }

/* ---------- T-fc · Fútbol colombiano ---------- */
.h1-fc { margin-top: var(--space-10); }
.h1-fc__lead { display: grid; gap: var(--space-3); }
.h1-fc__lph { aspect-ratio: 3 / 2; }
.h1-fc__lb { display: grid; gap: var(--space-2); align-content: center; }
.h1-fc__lt { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(2rem, 1.4rem + 2vw, 3.25rem); line-height: 1; letter-spacing: -.02em; }
.h1-fc__more { display: grid; grid-template-columns: minmax(0, 1fr); margin-top: var(--space-4); border-top: 1px solid var(--brand-100); }
.h1-fc__it { display: grid; grid-template-columns: minmax(0, 1fr) 104px; gap: var(--space-2); padding: var(--space-3) 0; }
.h1-fc__it + .h1-fc__it { border-top: 1px solid var(--brand-100); }
.h1-fc__ph { grid-column: 2; grid-row: 1; aspect-ratio: 1; }
.h1-fc__ph--vid { display: grid; place-items: center; background: var(--pk-marino); }
.h1-fc__ph--vid .h1-dots { position: absolute; top: 12px; left: 12px; }
.h1-play { position: relative; display: grid; place-items: center; width: 48px; height: 48px; border-radius: 50%; background: var(--pk-celeste); color: var(--pk-marino); }
.h1-play .icon { width: 20px; height: 20px; translate: 1px 0; }
.h1-fc__ib { grid-column: 1; grid-row: 1; display: grid; gap: var(--space-1); align-content: start; }
.h1-fc__t { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.25rem; line-height: 1.2; letter-spacing: -.01em; }
.h1-fc__d { color: var(--gray-700); font-size: var(--fs-ui); line-height: 1.45; }

/* ---------- T-eu | T-ex ---------- */
.h1-pair { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-8); margin-top: var(--space-10); }
.h1-col__lead { display: grid; gap: var(--space-2); }
.h1-col__ph { aspect-ratio: 16 / 9; margin-bottom: var(--space-1); }
.h1-col__t { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(1.75rem, 1.5rem + .8vw, 2.25rem); line-height: 1.02; letter-spacing: -.02em; }
.h1-rows { display: grid; margin-top: var(--space-3); }
.h1-row { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-2); padding: var(--space-2) 0; border-top: 1px solid var(--brand-100); }
.h1-row:has(.h1-row__vid) { grid-template-columns: 32px minmax(0, 1fr); }
.h1-row__vid { display: grid; place-items: center; width: 32px; height: 32px; margin-top: 2px; border-radius: 50%; background: var(--brand-900); color: var(--white); }
.h1-row__vid .icon { width: 14px; height: 14px; translate: 1px 0; }
.h1-row__b { display: grid; gap: 4px; }
.h1-row__t { color: var(--gray-900); font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.125rem; line-height: 1.25; }
.h1-credits { margin-top: var(--space-6); }

/* ---------- Móvil: acción principal a todo el ancho con texto ---------- */
@media (max-width: 767px) {
  .h1-jr__cta, .h1-mkt__foot .btn { width: 100%; }
}

/* ---------- Tableta (600 / 768) ---------- */
@media (min-width: 600px) {
  .h1-jr__list { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-4); }
  .h1-jr__it:nth-child(2) { border-top: 0; padding-top: 0; }
  .h1-sel__list { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-3); }
  .h1-sel__li + .h1-sel__li { padding-left: var(--space-3); border-left: 1px solid var(--brand-100); }
  .h1-shorts__list { grid-auto-columns: 30%; }
  .h1-shorts__scroll { position: relative; margin-inline: calc(-1 * var(--page-margin-sm)); padding-inline: var(--page-margin-sm); scroll-padding-inline: var(--page-margin-sm); }
}
@media (min-width: 768px) {
  .h1-front { padding-top: 96px; }
  .h1-secs { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-3); }
  .h1-sec--lg { grid-column: 1 / -1; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-3); }
  .h1-sec--lg .h1-sec__ph { aspect-ratio: 4 / 3; }
  .h1-sec--lg .h1-sec__b { grid-column: 2; grid-row: 1; align-content: center; }
  .h1-sec--sm { grid-template-columns: minmax(0, 1fr); align-content: start; }
  .h1-sec--sm .h1-sec__ph { grid-column: 1; aspect-ratio: 4 / 3; }
  .h1-sec--sm .h1-sec__b { grid-row: 2; }
  .h1-sec--sm + .h1-sec--sm { padding-left: var(--space-3); border-left: 1px solid var(--brand-100); }
  .h1-latest__list { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-3); }
  .h1-show__in { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-4); grid-template-areas: "h h" "tv tv" "side run" "arch arch" "sh sh"; }
  .h1-show__dots { display: block; margin-left: var(--space-2); }
  .h1-arch__list { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--space-3); }
  .h1-arch__it + .h1-arch__it { padding-left: var(--space-3); border-top: 0; border-left: 1px solid var(--pk-azul); }
  .h1-sel__feat { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); align-items: start; }
  .h1-sel__ph { aspect-ratio: 4 / 3; }
  .h1-fc__lead { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); column-gap: var(--space-4); }
  .h1-fc__more { grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: var(--space-3); }
  .h1-fc__it { grid-template-columns: minmax(0, 1fr); align-content: start; }
  .h1-fc__it + .h1-fc__it { padding-left: var(--space-3); border-top: 0; border-left: 1px solid var(--brand-100); }
  .h1-fc__ph { grid-column: 1; aspect-ratio: 16 / 10; }
  .h1-fc__ib { grid-row: 2; }
  .h1-mkt__foot { grid-template-columns: minmax(0, 1fr) auto; align-items: center; }
}
@media (min-width: 768px) {
  .h1-jr__next { grid-template-columns: auto minmax(0, 1fr); align-items: center; column-gap: var(--space-4); }
  .h1-jr__nl, .h1-jr__cta { grid-column: 1 / -1; }
  .h1-jr__cta { justify-self: start; }
}
@media (min-width: 1280px) {
  .h1-jr__next { grid-template-columns: auto minmax(0, 1fr) auto; }
  .h1-jr__cta { grid-column: auto; justify-self: end; }
}
@media (min-width: 900px) {
  .h1-pair { grid-template-columns: repeat(2, minmax(0, 1fr)); grid-template-rows: auto auto auto; column-gap: var(--space-8); }
  .h1-pair > .h1-col { display: grid; grid-row: span 3; grid-template-rows: subgrid; align-content: start; }
  .h1-pair .h1-head { align-self: stretch; }
  .h1-pair > .h1-col + .h1-col { margin-left: calc(-1 * var(--space-4)); padding-left: var(--space-4); border-left: 1px solid var(--brand-100); }
}
@media (min-width: 768px) and (max-width: 1023px) {
  .h1-split { grid-template-columns: minmax(0, 1fr); }
  .h1-rail { grid-template-columns: minmax(0, 1fr) 300px; column-gap: var(--space-3); align-items: start; }
  .h1-split--b { grid-template-columns: minmax(0, 1fr); }
}

/* ---------- Escritorio (12 columnas) ---------- */
@media (min-width: 1024px) {
  .h1-front { padding-top: 104px; }
  .h1-front__in { grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg);
    grid-template-areas: "k k k k k k k k k k k k" "t t t t t t t t t t t ." "p p p p p p p p s s s s" "p p p p p p p p l l l l" "x x x x x x x x x x x x" "m m m m m m m m m m m m";
    grid-template-rows: auto auto auto 1fr auto auto; }
  .h1-lead__t { margin-bottom: var(--space-5); }
  .h1-lead__s { padding-top: 0; padding-bottom: var(--space-3); }
  .h1-latest { padding-top: var(--space-3); border-top: 1px solid var(--brand-100); }
  .h1-latest__list { display: block; }
  .h1-secs { grid-template-columns: minmax(0, 6fr) minmax(0, 3fr) minmax(0, 3fr); column-gap: var(--grid-gap-lg); margin-top: var(--space-6); }
  .h1-sec--lg { grid-column: auto; }
  .h1-sec { padding-bottom: 0; }
  .h1-sec + .h1-sec { padding-left: var(--grid-gap-lg); border-top: 0; border-left: 1px solid var(--brand-100); }
  .h1-sec--lg .h1-sec__t { font-size: 1.625rem; }
  .h1-tira { padding-top: var(--space-8); }
  .h1-band { margin-top: var(--space-12); }
  .h1-split { grid-template-columns: minmax(0, 1fr) 360px; column-gap: var(--space-8); margin-top: var(--space-12); }
  .h1-rail .standings-scroll { max-height: 452px; overflow-y: auto; }

  .h1-split--b { grid-template-columns: minmax(0, 1fr) 360px; }
  .h1-split--b > .h1-mkt { padding-left: var(--space-5); margin-left: calc(-1 * var(--space-3)); border-left: 1px solid var(--brand-100); }
  .h1-show { margin-top: var(--space-12); padding: calc(var(--space-10) + 9px) 0 var(--space-10); }
  .h1-show__in { grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); row-gap: var(--space-6);
    grid-template-areas: "h h h h h h h h h h h h" "tv tv tv tv tv tv tv tv side side side side" "run run run run run run run run run run run run" "arch arch arch arch arch arch arch arch arch arch arch arch" "sh sh sh sh sh sh sh sh sh sh sh sh"; }
  .h1-slots { grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h1-slot { grid-template-columns: minmax(0, 1fr); row-gap: 6px; padding-top: var(--space-2); }
  .h1-slot__h { grid-row: auto; font-size: 2.25rem; }
  .h1-slot + .h1-slot { padding-left: var(--grid-gap-lg); border-top: 0; border-left: 1px solid var(--pk-azul); }
  .h1-shorts__scroll { position: relative; margin-inline: 0; padding-inline: 0; overflow: visible; }
  .h1-shorts__list { grid-auto-flow: row; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: var(--grid-gap-lg); }
  .h1-rings { display: block; margin-left: var(--space-2); }
  .h1-fc { margin-top: var(--space-12); }
  .h1-fc__lead { grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); column-gap: var(--space-6); }
  .h1-pair { margin-top: var(--space-12); }
}
/* Entre 1024 y 1279 el póster del partido de Junior gana ancho frente a la pauta (sus datos no se montan) */
@media (min-width: 1024px) and (max-width: 1279px) {
  .h1-band .pj { grid-template-columns: minmax(0, 1fr) 260px; }
  .h1-band .pj__poster { grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); }
}
/* Movimiento: solo color y subrayado, y solo si el usuario lo permite */
@media (prefers-reduced-motion: no-preference) {
  .h1-short__ph img, .h1-sec__ph img, .h1-fc__ph img, .h1-col__ph img { transition: scale var(--dur-base) var(--ease-out); }
  .h1-short__a:hover .h1-short__ph img, [data-h1-card]:hover :is(.h1-sec__ph, .h1-fc__ph, .h1-col__ph) img { scale: 1.03; }
}
'''.replace("TORN_TOP", TORN_TOP).replace("TORN_STRIP", TORN_STRIP)

SCRIPT = '''<script>
/* Home 1: el reproductor del suplemento de video con los controles nativos de YouTube, sin autoplay (está a mitad
   de página) y con carga diferida. Corre al terminar de cargar (después de main.js, que fija data-aire): transmisión
   en vivo si el programa está al aire, si no el último programa. Sin cargar con ahorro de datos o en file:. */
document.addEventListener('DOMContentLoaded', function () {
  var scr = document.querySelector('[data-h1-frame]');
  if (!scr) return;
  var conn = navigator.connection || {};
  if (location.protocol === 'file:' || conn.saveData) return;
  var live = document.documentElement.getAttribute('data-aire') === 'si';
  var q = 'controls=1&playsinline=1&rel=0&iv_load_policy=3&hl=es';
  var base = 'https://www.youtube-nocookie.com/embed/';
  var f = document.createElement('iframe');
  f.src = live ? base + 'live_stream?channel=UCm_25dALt4-r7C0wSsbaxzA&' + q : base + 'sbECwF3dEaI?' + q;
  f.title = live ? 'Habla Deportes en vivo' : 'Video del último programa de Habla Deportes';
  f.loading = 'lazy';
  f.allow = 'encrypted-media; picture-in-picture; fullscreen';
  f.setAttribute('allowfullscreen', '');
  scr.replaceChild(f, scr.querySelector('.h1-poster'));
});
</script>
'''

# ============================================================================ comprobaciones estáticas
PKG = {"#09233C", "#041934", "#1B5A83", "#2B94CE"}
SEL_HEX = "#FCD116"
HEX = {"white": "#FFFFFF", "brand-50": "#EDF2F7", "brand-100": "#D8E3ED", "brand-300": "#9FBAD3", "brand-600": "#294D6E", "brand-700": "#203E5A",
       "brand-800": "#183148", "brand-900": "#0F2133", "gray-600": "#52606D", "gray-700": "#3B4856", "gray-900": "#111C27", "junior-600": "#C8202F",
       "junior-700": "#A5192A", "sel-300": SEL_HEX, "pk-marino": "#09233C", "pk-hondo": "#041934", "pk-azul": "#1B5A83", "pk-celeste": "#2B94CE"}


def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def cr(a, b):
    x, y = sorted((lum(HEX[a]), lum(HEX[b])))
    return (y + .05) / (x + .05)


PAIRS = [("Portada", "titular gray-900 sobre papel", "gray-900", "white", 4.5),
         ("Portada", "«bicampeón» marino sobre la tira celeste", "pk-marino", "pk-celeste", 4.5),
         ("Portada", "rótulo y sección brand-700 sobre papel", "brand-700", "white", 4.5),
         ("Portada", "meta gray-600 sobre papel", "gray-600", "white", 4.5),
         ("Junior", "tema junior-700 sobre papel", "junior-700", "white", 4.5),
         ("Junior", "play blanco sobre junior-600", "white", "junior-600", 4.5),
         ("Suplemento", "titular blanco sobre marino", "white", "pk-marino", 4.5),
         ("Suplemento", "rótulos brand-300 sobre marino", "brand-300", "pk-marino", 4.5),
         ("Suplemento", "bajadas brand-100 sobre marino", "brand-100", "pk-marino", 4.5),
         ("Suplemento", "horas celeste sobre marino", "pk-celeste", "pk-marino", 4.5),
         ("Suplemento", "día al aire marino sobre celeste", "pk-marino", "pk-celeste", 4.5),
         ("Suplemento", "botón brand-700 sobre brand-100", "brand-700", "brand-100", 4.5),
         ("Suplemento", "cápsula brand-100 contra el marino", "brand-100", "pk-marino", 3),
         ("Suplemento", "duración blanca sobre brand-900", "white", "brand-900", 4.5),
         ("Selección", "tinta sobre el amarillo", "gray-900", "sel-300", 4.5),
         ("Temas", "play marino sobre celeste", "pk-marino", "pk-celeste", 4.5)]


def rules(css):
    flat = re.sub(r"@media[^{]*\{|@supports[^{]*\{", "", css)
    return re.findall(r"([^{}]+)\{([^{}]*)\}", flat)


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip, self.texts, self.attrs, self.ids, self.stack = 0, [], [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("svg", "script", "style"):
            self.skip += 1
        for k in ("aria-label", "title", "alt"):
            if a.get(k):
                self.attrs.append((k, a[k]))
        if a.get("id"):
            self.ids.append(a["id"])

    def handle_endtag(self, tag):
        if tag in ("svg", "script", "style"):
            self.skip -= 1

    def handle_data(self, d):
        if not self.skip and d.strip():
            self.texts.append(d)


def collapse(s):
    return re.sub(r"\s+", " ", H.unescape(s)).strip()


def home_corpus():
    body = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", "", SRC, flags=re.S)
    tight = collapse(re.sub(r"<[^>]+>", "", body))
    loose = collapse(re.sub(r"<[^>]+>", " ", body))
    p = Text()
    p.feed(SRC)
    attrs = {collapse(v) for _, v in p.attrs}
    return tight, loose, attrs


def module_ranges(main, mods):
    out = []
    for m in re.finditer(r'<(section|div)\b[^>]*data-module="([^"]+)"', main):
        if m.group(2) in mods:
            tag, i, depth, pos = m.group(1), m.start(), 0, m.start()
            for t in re.finditer(rf"<(/?){tag}\b", main[i:]):
                depth += -1 if t.group(1) else 1
                if depth == 0:
                    out.append((i, i + t.end()))
                    break
    return out


ACRONYMS = {"FIFA", "FPC"}  # siglas que la Home escribe así; las mayúsculas sostenidas de estilo se vigilan en el CSS


def check(page, main, css):
    errs = []
    E = errs.append
    visible = re.sub(r"<script.*?</script>|<!--.*?-->|<style.*?</style>", "", page, flags=re.S)
    if re.search(r"[—–]", visible) or re.search(r"[—–]", css + SCRIPT):
        E("raya larga (— o –)")
    for bad in ("<b>", "<b ", "<strong", "<em>", "<em ", "<i>", "<i ", "<u>"):
        if bad in main:
            E(f"«{bad}» en la página")
    # Textos: solo los de la Home actual; sin mayúsculas sostenidas
    tight, loose, attrs = home_corpus()
    p = Text()
    p.feed(main)
    for t in p.texts:
        c = collapse(t)
        if c and c not in tight and c not in loose:
            E(f"texto que no está en la Home: «{c}»")
        if any(w not in ACRONYMS for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{3,}\b", c)):
            E(f"mayúsculas sostenidas: «{c}»")
    for k, v in p.attrs:
        if k in ("aria-label", "title") and collapse(v) not in attrs and collapse(v) not in loose:
            E(f"{k} que no está en la Home: «{v}»")
    dup = {i for i in p.ids if p.ids.count(i) > 1}
    if dup:
        E(f"ids repetidos: {dup}")
    ids_page = set(re.findall(r'\sid="([^"]+)"', page))
    for ref in re.findall(r'aria-(?:labelledby|controls)="([^"]+)"', main):
        for r in ref.split():
            if r not in ids_page:
                E(f"aria apunta a un id que no existe: {r}")
    # CSS propio
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "fw-bold", "fw-black", "fw-semibold", "gradient(", "blur(", "backdrop-filter",
                "shadow", "mix-blend", "rgba(", "hsla(", "color-mix", "!important", "#000", "opacity:"):
        if bad in low:
            E(f"«{bad}» en el CSS")
    for h in re.findall(r"#[0-9A-Fa-f]{3,8}\b", css):
        if h.upper() not in PKG and h.upper() != SEL_HEX:
            E(f"color fuera de tokens y del paquete: {h}")
    motion = css[css.index("@media (prefers-reduced-motion: no-preference)"):]
    if re.search(r"\b(animation|transition|@keyframes)\b", css.replace(motion, "")):
        E("movimiento fuera del bloque de movimiento permitido")
    for sel, decl in rules(css):
        s = sel.strip()
        if "--junior-" in decl and "h1-jr" not in s:
            E(f"rojo de Junior fuera de su módulo: {s}")
        if ("--sel-" in decl or SEL_HEX.lower() in decl.lower()) and "h1-sel" not in s:
            E(f"amarillo de la Selección fuera de su módulo: {s}")
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            if prop == "font-weight" and v not in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"):
                E(f"peso {v}: {s}")
            if prop == "font-size" and not ((v.startswith("var(--fs-") and v != "var(--fs-label)") or v.startswith("clamp(")
                                             or (v.endswith("rem") and float(v[:-3]) >= .875) or (v.endswith("px") and float(v[:-2]) >= 14)):
                E(f"texto < 14 px: {s} {v}")
            if prop == "font-style" or (prop == "text-transform" and v != "none"):
                E(f"{prop}: {v} en {s}")
            if prop.startswith("border") and not prop.startswith("border-radius") and v not in ("0", "none", "1px solid var(--brand-100)", "1px solid var(--pk-azul)"):
                E(f"borde de otro color o grosor: {s} {prop}: {v}")
            if prop == "border-radius" and not (v.startswith("var(--radius-") or v == "50%"):
                E(f"radio fuera de los tokens: {s} {v}")
            if prop in ("background", "background-color") and not (v in ("none", "transparent") or re.fullmatch(r"var\(--[a-z0-9-]+\)", v)):
                E(f"fondo que no es un color plano de token: {s} {v}")
            if prop in ("background", "background-color") and v == "var(--white)":
                E(f"relleno blanco: {s}")
            if "filter" in prop and not (prop == "filter" and v == "none"):
                E(f"filtro: {s}")
            if prop.startswith("outline") and "focus" not in s and v != "0":
                E(f"contorno fuera del foco: {s}")
            if prop in ("rotate", "transform", "scale", "translate", "clip-path") and any(x in s for x in ("h1-frame", "iframe", "h1-tv")) and ".play" not in s:
                E(f"el video se gira, escala o recorta: {s} {prop}")
    # Pantalla 16:9 verdadera con el iframe al 100 %
    m = re.search(r"\.h1-frame > :is\(iframe, \.h1-poster\) \{([^}]*)\}", css)
    if not m:
        E("falta la regla de la pantalla 16:9")
    else:
        d = dict((k.strip(), v.strip()) for k, v in re.findall(r"([a-z-]+)\s*:\s*([^;]+)", m.group(1)))
        if not (d.get("width") == "100%" and d.get("height") == "auto" and d.get("aspect-ratio") == "16 / 9"):
            E(f"la pantalla no es 16:9 al 100 %: {d}")
    for sel, d in rules(css):
        if "iframe" in sel and re.search(r"(?:^|;)\s*(width|height|inset|translate|scale|aspect-ratio)\s*:", d) and not sel.strip().endswith(":is(iframe, .h1-poster)"):
            E(f"otra regla dimensiona el iframe: {sel.strip()}")
    if not ("controls=1" in SCRIPT and "controls=0" not in SCRIPT and "createElement('iframe')" in SCRIPT):
        E("el reproductor no usa los controles nativos")
    # Rojo y amarillo solo en sus módulos (marcado)
    jr = module_ranges(main, {"M3", "M5"})
    sl = module_ranges(main, {"M7"})
    for pat, rng, name in ((r"btn--jr|h1-jr|pj__|junior-6|junior-7", jr, "rojo de Junior"), (r"h1-sel|sel-300", sl, "amarillo de la Selección")):
        for mm in re.finditer(pat, main):
            if not any(a <= mm.start() < b for a, b in rng):
                E(f"{name} fuera de su módulo (posición {mm.start()}: …{main[max(0, mm.start() - 40):mm.start() + 20]}…)")
    # Componentes de la Home con degradados o sombras: no se usan
    for bad in ("sh-shade", "sel-shade", "mkt-dot", "mkt-st--", "tira__card\" style"):
        if bad in main:
            E(f"pieza con degradado o sombra: {bad}")
    # Cada foto una sola vez
    seen = {}
    for src in re.findall(r'<img[^>]+src="([^"]+)"', main):
        nm = src.rsplit("/", 1)[-1]
        if nm.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[nm] = seen.get(nm, 0) + 1
    for nm, c in seen.items():
        if c > 1:
            E(f"la foto {nm} sale {c} veces")
    for src in re.findall(r'<img[^>]+src="([^"]+)"', page):
        if not src.startswith(("http", "data:")) and not (ROOT / src.split("?")[0]).resolve().exists():
            E(f"imagen que no existe: {src}")
    # Enlaces
    for href in re.findall(r'\shref="([^"]*)"', page):
        if href in ("", "#"):
            E(f'enlace vacío o href="#"')
            continue
        if href.startswith(("http", "mailto:", "tel:", "data:", "//")):
            continue
        if href.startswith("#"):
            if href[1:] not in ids_page:
                E(f"ancla rota: {href}")
            continue
        f = href.split("#")[0].split("?")[0]
        if f and not (ROOT / f).resolve().exists():
            E(f"enlace roto: {href}")
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', page):
        if f'id="i-{nm}"' not in page:
            E(f"icono {nm} sin símbolo")
    # Módulos pedidos, todos presentes
    for mod in ("M1", "M2", "M3", "M4", "M5", "L1", "M6", "M7", "L4", "T-fc", "T-eu", "T-ex"):
        if f'data-module="{mod}"' not in main:
            E(f"falta el módulo {mod}")
    if 'data-slot="lateral"' not in main or 'data-tira' not in main:
        E("falta la publicidad lateral o la tira de partidos")
    return errs


def fix_paths(h):
    return re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', h)


# ============================================================================ verificación en Chrome sin ventana (DevTools)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTHS = (1440, 1024, 768, 375)
MEASURE = r'''(() => {
  const de = document.documentElement, W = de.clientWidth, main = document.querySelector('main');
  const res = {w: innerWidth, cw: W, sw: de.scrollWidth, over: [], small: [], tiny: [], low: [], align: null, frame: null};
  const hidden = el => !!el.closest('.visually-hidden, [hidden]');
  const shown = el => { if (hidden(el)) return false; const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return false;
    const r = el.getBoundingClientRect(); return r.width > 1 && r.height > 1; };
  const inScroller = el => { for (let p = el.parentElement; p && p !== main; p = p.parentElement) { const o = getComputedStyle(p).overflowX; if (o !== 'visible') return true; } return false; };
  const name = el => el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '');
  for (const el of main.querySelectorAll('*')) {
    if (!shown(el) || inScroller(el)) continue;
    const r = el.getBoundingClientRect();
    if (r.right > W + 1 || r.left < -1) res.over.push(name(el) + ' ' + Math.round(r.left) + '-' + Math.round(r.right));
  }
  for (const el of main.querySelectorAll('a[href], button, [tabindex="0"]')) {
    if (!shown(el)) continue;
    let r = el.getBoundingClientRect();
    if (el.classList.contains('h1-link')) r = el.closest('[data-h1-card]').getBoundingClientRect();
    if (r.width < 43.5 || r.height < 43.5) res.small.push(name(el) + ' «' + el.textContent.trim().slice(0, 40) + '» ' + Math.round(r.width) + '×' + Math.round(r.height));
  }
  const rgb = s => { const m = s.match(/[\d.]+/g); return m ? m.map(Number) : [0, 0, 0, 0]; };
  const L = ([r, g, b]) => { const f = c => (c /= 255) <= .04045 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4); return .2126 * f(r) + .7152 * f(g) + .0722 * f(b); };
  const bgOf = el => { for (let p = el; p; p = p.parentElement) { const cs = getComputedStyle(p); if (cs.backgroundImage !== 'none' && !p.matches('html, body')) return null;
      const c = rgb(cs.backgroundColor); if ((c[3] === undefined ? 1 : c[3]) > 0.5) return c; } return [255, 255, 255, 1]; };
  for (const el of main.querySelectorAll('*')) {
    if (!shown(el) || el.closest('svg')) continue;
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!own) continue;
    const cs = getComputedStyle(el), fs = parseFloat(cs.fontSize);
    if (fs < 13.95) res.tiny.push(name(el) + ' «' + el.textContent.trim().slice(0, 30) + '» ' + fs + 'px');
    const bg = bgOf(el); if (!bg) continue;
    let c = rgb(cs.color); const a = c[3] === undefined ? 1 : c[3];
    c = [0, 1, 2].map(i => c[i] * a + bg[i] * (1 - a));
    const x = L(c), y = L(bg), ratio = (Math.max(x, y) + .05) / (Math.min(x, y) + .05);
    const need = fs >= 24 ? 3 : 4.5;
    if (ratio < need) res.low.push(name(el) + ' «' + el.textContent.trim().slice(0, 30) + '» ' + ratio.toFixed(2) + ':1');
  }
  const bar = document.querySelector('.site-header .masthead__inner').getBoundingClientRect();
  const box = document.querySelector('.h1-front__in'), b = box.getBoundingClientRect(), bs = getComputedStyle(box);
  res.align = [bar.left - (b.left + parseFloat(bs.paddingLeft)), bar.right - (b.right - parseFloat(bs.paddingRight))];
  const fr = document.querySelector('[data-h1-frame]'), sc = fr.firstElementChild.getBoundingClientRect(), fb = fr.getBoundingClientRect();
  res.frame = {w: sc.width, h: sc.height, parent: fb.width, ratio: sc.width / sc.height};
  res.h = de.scrollHeight;
  return res;
})()'''

NODE = r'''
const [,, chrome, url, outDir, widthsArg, port] = process.argv;
const { spawn } = await import('node:child_process');
const fs = await import('node:fs');
const os = await import('node:os');
const path = await import('node:path');
const measure = fs.readFileSync(path.join(outDir, '_measure.js'), 'utf8');
const prof = fs.mkdtempSync(path.join(os.tmpdir(), 'h1-chrome-'));
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check', '--allow-file-access-from-files',
  '--hide-scrollbars', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, 'about:blank'], {stdio: 'ignore'});
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 80 && !ver; i++) { try { ver = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); } catch { await sleep(150); } }
if (!ver) { proc.kill(); throw new Error('Chrome no respondió'); }
const tgt = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, {method: 'PUT'})).json();
const ws = new WebSocket(tgt.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r, {once: true}));
let id = 0; const wait = new Map(); const events = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && wait.has(m.id)) { wait.get(m.id)(m); wait.delete(m.id); } else if (m.method) events.push(m.method); });
const send = (method, params = {}) => new Promise(r => { const i = ++id; wait.set(i, r); ws.send(JSON.stringify({id: i, method, params})); });
await send('Page.enable');
const out = [];
for (const w of widthsArg.split(',').map(Number)) {
  await send('Emulation.setDeviceMetricsOverride', {width: w, height: 900, deviceScaleFactor: 1, mobile: w < 768});
  events.length = 0;
  await send('Page.navigate', {url});
  for (let i = 0; i < 100 && !events.includes('Page.loadEventFired'); i++) await sleep(100);
  await sleep(1800);
  const r = await send('Runtime.evaluate', {expression: measure, returnByValue: true});
  if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails));
  const v = r.result.result.value; out.push(v);
  // Captura de la página entera para revisión
  await send('Emulation.setDeviceMetricsOverride', {width: w, height: Math.min(v.h, 16000), deviceScaleFactor: 1, mobile: w < 768});
  await sleep(600);
  const shot = await send('Page.captureScreenshot', {format: 'png'});
  fs.writeFileSync(path.join(outDir, `home-1-${w}.png`), Buffer.from(shot.result.data, 'base64'));
}
ws.close(); proc.kill();
try { fs.rmSync(prof, {recursive: true, force: true}); } catch {}
console.log(JSON.stringify(out));
'''


def browser_check(page_path, shots_dir):
    if os.environ.get("SIN_NAVEGADOR") == "1":
        print("aviso: verificación en navegador saltada (SIN_NAVEGADOR=1)")
        return []
    assert Path(CHROME).exists(), "no encuentro Chrome (o usa SIN_NAVEGADOR=1)"
    shots_dir.mkdir(parents=True, exist_ok=True)
    (shots_dir / "_measure.js").write_text(MEASURE, encoding="utf-8")
    js = shots_dir / "_cdp.mjs"
    js.write_text(NODE, encoding="utf-8")
    port = str(random.Random().randint(9400, 9800))
    url = page_path.resolve().as_uri() + "?envivo=no"
    run = subprocess.run(["node", str(js), CHROME, url, str(shots_dir), ",".join(map(str, WIDTHS)), port], capture_output=True, text=True, timeout=300)
    assert run.returncode == 0, run.stderr[-2000:]
    data = json.loads(run.stdout.strip().splitlines()[-1])
    errs = []
    for d in data:
        w = d["w"]
        if d["sw"] > d["cw"]:
            errs.append(f"{w}px: desborde horizontal ({d['sw']} > {d['cw']})")
        errs += [f"{w}px: se sale del ancho: {x}" for x in d["over"][:8]]
        errs += [f"{w}px: objetivo táctil < 44: {x}" for x in d["small"]]
        errs += [f"{w}px: texto < 14 px: {x}" for x in d["tiny"]]
        errs += [f"{w}px: contraste bajo: {x}" for x in d["low"]]
        if any(abs(a) > 1 for a in d["align"]):
            errs.append(f"{w}px: barra flotante desalineada con el contenido: {d['align']}")
        f = d["frame"]
        if abs(f["ratio"] - 16 / 9) > .01 or abs(f["w"] - f["parent"]) > .5:
            errs.append(f"{w}px: la pantalla no es 16:9 al 100 %: {f}")
    return data, errs


if __name__ == "__main__":
    for where, what, a, b, need in PAIRS:
        c = cr(a, b)
        assert c >= need, f"contraste {where} {what}: {c:.2f}"
    main = build_main()
    page = SRC[:M0] + main + SRC[M1:]
    errs = check(page, main, CSS)
    if errs:
        print("\n".join("ERROR: " + e for e in errs))
        sys.exit(1)
    page = page.replace("<body>", '<body class="h1-page">', 1)
    page = page.replace("</body>", SCRIPT + "</body>", 1)
    page = fix_paths(page)
    page = re.sub(r"<title>.*?</title>", "<title>Home 1 «Revista» (propuesta)</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    out = OUT / "home-1.html"
    out.write_text(page, encoding="utf-8")
    print("ok estático: home-1.html")
    shots = Path(sys.argv[sys.argv.index("--capturas") + 1]) if "--capturas" in sys.argv else Path(tempfile.mkdtemp(prefix="home-1-"))
    res = browser_check(out, shots)
    if res:
        data, berrs = res
        for d in data:
            print(f"  {d['w']:>4} px: ancho útil {d['cw']}, scroll {d['sw']}, alto {d['h']}, barra {d['align'][0]:+.1f}/{d['align'][1]:+.1f}, "
                  f"pantalla {d['frame']['w']:.0f}×{d['frame']['h']:.0f}")
        print(f"  capturas en {shots}")
        if berrs:
            print("\n".join("ERROR: " + e for e in berrs))
            sys.exit(1)
        print("ok navegador: sin desborde, objetivos ≥ 44 px, texto ≥ 14 px, contraste AA, barra alineada, pantalla 16:9")
