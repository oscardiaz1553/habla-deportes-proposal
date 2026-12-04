#!/usr/bin/env python3
"""Home entera, dirección 3 «Marcador»: html/nueva/opciones/home-3.html

La portada se ordena alrededor del pulso del día deportivo, con los datos primero:

  1. Banda de marcador (columna vertebral): una tira de boletas agrupadas por Junior FC, Selección Colombia y la
     Fecha 19 de la Liga BetPlay (Datafactory), con estado, fecha, hora y resultado. Papel blanco, filetes, sin cajas.
  2. Hero «Día de partido», sin cajas: a la izquierda el partido de Junior como tablero tipográfico (marcador en
     Archivo 500 condensado, titular, tres cifras, crónica); a la derecha el video del programa (16:9 verdadero, iframe
     al 100 %, controles nativos, main.js §8) con su titular y los programas anteriores; debajo, a todo el ancho, la
     clasificación como tablero: los ocho que clasifican y Junior.
  3. Fútbol colombiano por jornada: dos carriles, Fecha 19 (resultados) y Fecha 20 (previa), como líneas de tiempo.
  4. Junior FC: el próximo partido como fecha enorme (antes), la crónica y los titulares como línea de tiempo.
  5. El show de las mañanas: banda marino del paquete gráfico con canto rasgado; la escaleta como eje horario.
  6. Shorts, 7. Selección Colombia | Mercado de fichajes (tabla limpia), 8. Europa | Colombianos en el exterior.

Reglas de la casa que el script hace cumplir (falla el build): Archivo/Inter 400 y 500, sin negritas, sin mayúsculas
sostenidas, sin cursivas, sin rayas largas; colores planos (sin degradados, blur ni sombras; bordes solo como filetes
neutros); rojo de Junior solo en .h3-jr y amarillo de Selección solo en .h3-sel; cada foto una vez; enlaces que
existen y nunca href="#"; todo texto visible sale de la Home actual; reproductor 16:9 al 100 %. Además mide la página
en Chrome sin ventana a 1440, 1024, 768 y 375 px: desborde horizontal, texto >= 14 px, objetivos >= 44 px, contraste
AA y proporción del reproductor (SIN_NAVEGADOR=1 lo salta y lo avisa).

Reutiliza la cabecera, el pie, tokens/base/components/pages.css y main.js de la Home (solo lectura). No toca la Home,
nueva-src, los CSS compartidos, main.js ni otras opciones. Uso: python3 propuesta/nueva/portada-opciones/gen_home_3.py"""
import html as H
import json
import os
import random
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] / "html" / "nueva"
OUT_DIR = ROOT / "opciones"
OUT = OUT_DIR / "home-3.html"
SRC = (ROOT / "index.html").read_text(encoding="utf-8")


class ErrorDeDiseno(AssertionError):
    pass


def need(cond, msg):
    if not cond:
        raise ErrorDeDiseno(msg)


# ============================================================================ corpus de la Home (texto permitido)
class Texts(HTMLParser):
    """Nodos de texto y atributos legibles (alt, aria-label, title) fuera de script, style y svg."""
    SKIP = {"script", "style", "svg"}
    VOID = {"img", "br", "hr", "input", "meta", "link", "source", "use", "path", "col", "wbr", "circle", "line", "rect", "polygon"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip, self.nodes, self.attrs = 0, [], []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        a = dict(attrs)
        if not self.skip:
            for k in ("alt", "aria-label", "title"):
                if a.get(k):
                    self.attrs.append((tag, k, a[k]))

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            t = re.sub(r"\s+", " ", data).strip()
            if t:
                self.nodes.append(t)


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


_home = Texts()
_home.feed(SRC[SRC.index("<body>"):])
# Además del texto nodo a nodo, el texto corrido de la Home sin etiquetas (un titular con una palabra resaltada en un
# <span> sigue siendo el mismo titular)
_flat = norm(H.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<!--.*?-->", "\n", SRC[SRC.index("<body>"):], flags=re.S))))
CORPUS = "\n".join(_home.nodes + [v for _, _, v in _home.attrs] + [_flat])


def home_has(t):
    return norm(t) in CORPUS


# Dimensiones, texto alternativo y foco de cada imagen tal como las usa la Home (no se usan imágenes que la Home no tenga)
IMG = {}
for m in re.finditer(r'<img\b[^>]*>', SRC):
    tag = m.group(0)
    src = re.search(r'src="assets/img/([^"/]+)\.webp"', tag)
    if not src:
        continue
    a = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', tag))
    foc = re.search(r"--focus:\s*([^;\"]+)", a.get("style", ""))
    prev = IMG.get(src.group(1), {})
    IMG[src.group(1)] = {"w": a["width"], "h": a["height"], "alt": a.get("alt") or prev.get("alt", ""),
                         "focus": foc.group(1).strip() if foc else prev.get("focus", "50% 50%")}


def img(name, cls="", alt=None, eager=False, deco=False):
    need(name in IMG, f"la imagen {name} no está en la Home")
    d = IMG[name]
    alt = "" if deco else (d["alt"] if alt is None else alt)
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    style = "" if name.startswith("escudo-") else f' style="--focus: {d["focus"]}"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="assets/img/{name}.webp" alt="{H.escape(alt)}" width="{d["w"]}" height="{d["h"]}"{style} {load}>'


def ico(name, cls="icon"):
    need(f'id="i-{name}"' in SRC, f"el icono {name} no está en el sprite de la Home")
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def sr(t):
    return f'<span class="visually-hidden">{t}</span>'


# ============================================================================ datos de la Home (Datafactory y módulos)
TIRA = []
for m in re.finditer(r'<li class="tira__item( is-junior)?"><a class="tira__card" href="([^"]+)"><span class="visually-hidden">([^<]+)</span>'
                     r'<span class="tira__when" aria-hidden="true"><span class="tira__state">([^<]+)</span><time datetime="([^"]+)">([^<]+)</time></span>'
                     r'<span class="tira__rows" aria-hidden="true">(.*?)</span></span></a></li>', SRC):
    rows = re.findall(r'<span class="tira__row( is-win)?[^"]*"><img class="tira__crest" src="assets/img/([^".]+)\.webp"[^>]*><span class="tira__name">([^<]+)</span>'
                      r'<span class=tira__goals>(\d+)</span>', m.group(7) + "</span>")
    TIRA.append({"jr": bool(m.group(1)), "href": m.group(2), "sr": m.group(3), "state": m.group(4), "dt": m.group(5), "day": m.group(6),
                 "rows": [{"win": bool(w), "crest": c, "name": n, "goals": g} for w, c, n, g in rows]})
need(len(TIRA) == 10 and sum(t["jr"] for t in TIRA) == 1, f"la tira de la Fecha 19 cambió ({len(TIRA)} partidos)")
need(all(len(t["rows"]) == 2 for t in TIRA), "una boleta de la tira no tiene dos equipos")
FECHA = re.search(r'<h2 class="tira__title" id="tira-t">(Fecha \d+)<span class="tira__liga">([^<]+)</span>', SRC)
need(FECHA, "falta el título de la tira")

TABLA = []
for m in re.finditer(r'<tr( class="is-selected")?><td class="num pos">(?:<span[^>]*></span>)?(?:<span class="visually-hidden">[^<]*</span>)?(\d+)</td>'
                     r'<th scope="row" class="team-col"><span class="team-cell"><img class="crest crest--xs" src="assets/img/([^".]+)\.webp"[^>]*>'
                     r'<span>([^<]+)</span></span></th><td class="num">(\d+)</td><td class="num">([^<]+)</td><td class="num pts">(\d+)</td></tr>', SRC):
    TABLA.append({"jr": bool(m.group(1)), "pos": int(m.group(2)), "crest": m.group(3), "name": m.group(4), "pj": m.group(5), "dg": m.group(6), "pts": m.group(7)})
need(len(TABLA) == 20, f"la clasificación de la Home cambió ({len(TABLA)} filas)")
JR = next(r for r in TABLA if r["jr"])
need(JR["name"] == "Junior", "la fila marcada de la tabla no es Junior")
FUENTE = re.search(r'<p class="source-note">([^<]+)</p>', SRC).group(1)

PRE_JR = TIRA[[t["jr"] for t in TIRA].index(True)]
VIDEO_ID, CHANNEL = "sbECwF3dEaI", "UCm_25dALt4-r7C0wSsbaxzA"
need(f'data-video="{VIDEO_ID}" data-channel="{CHANNEL}"' in SRC, "cambió el video de la portada")

# Textos que la página compone: todos deben estar en la Home (se comprueba nodo a nodo al final)
T = dict(
    title="El refuerzo de Junior que nadie esperaba",
    dur="1:51:20",
    pj_title="Junior ganó en Pasto y se acerca a los ocho",
    pj_meta="Liga BetPlay · Fecha 19 · jue 12 nov, 8:00 p. m.",
    sched_a="De lunes a viernes, de", sched_b="10:00 a. m.", sched_c="a 12:00 m.",
    next_show="Martes 17 de noviembre, 10:00 a. m.",
    next_show_d="Con la previa de Chile vs. Colombia, que se juega ese día a las 6:00 p. m.",
    pgm_note="Horario y escaleta según el programa; títulos, duraciones y partido del martes: dato de ejemplo.",
    jf_note="Rival, fecha y hora del próximo partido, titulares y horas: dato de ejemplo.",
    sh_note="Títulos y duraciones de los Shorts: dato de ejemplo.",
    mkt_note="Nombres y datos de ejemplo.",
)
for k, v in T.items():
    need(home_has(v), f"«{v}» ya no está en la Home")
RUNDOWN = re.findall(r'<li class="pgm-row"><time class="pgm-h" datetime="([^"]+)">[^<]*</time><span class="pgm-rb"><span class="pgm-rt">([^<]+)</span>'
                     r'<span class="pgm-rd">([^<]+)</span>', SRC)
need(len(RUNDOWN) == 4, "la escaleta de la Home cambió")
ARCHIVE = re.findall(r'<a class="pgm-alink" href="([^"]+)"><time class="pgm-ad" datetime="([^"]+)">([^<]+)</time><span class="pgm-at">([^<]+)</span>'
                     r'<span class="pgm-adur"><span class="visually-hidden">Duración: </span>([^<]+)</span></a>', SRC)
need(len(ARCHIVE) == 3, "los programas anteriores de la Home cambiaron")
TM_NOTE = re.search(r'<p class="tm-note">([^<]+)</p>', SRC).group(1)

# Paquete gráfico del programa (acento)
PKG = {"pk-marino": "#09233C", "pk-hondo": "#041934", "pk-azul": "#1B5A83", "pk-celeste": "#2B94CE"}
SEL_HEX = "#FCD116"


# ============================================================================ piezas
def dots(cols=6, rows=4, gap=16, r=2, cls="h3-dots"):
    w, h = (cols - 1) * gap + 2 * r, (rows - 1) * gap + 2 * r
    c = "".join(f'<circle cx="{r + x * gap}" cy="{r + y * gap}" r="{r}"/>' for y in range(rows) for x in range(cols))
    return f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false" fill="var(--pk-celeste)">{c}</svg>'


RINGS = ('<svg class="h3-rings" width="56" height="56" viewBox="0 0 112 112" aria-hidden="true" focusable="false" fill="none" stroke="var(--pk-celeste)" stroke-width="2">'
         '<circle cx="56" cy="56" r="54"/><circle cx="56" cy="56" r="36"/><circle cx="56" cy="56" r="18"/></svg>')
DIAG = ('<svg class="h3-diag" width="64" height="32" viewBox="0 0 64 32" aria-hidden="true" focusable="false" fill="none" stroke="var(--pk-celeste)" stroke-width="2">'
        + "".join(f'<line x1="{x}" y1="32" x2="{x + 32}" y2="0"/>' for x in (0, 12, 24)) + "</svg>")


def torn(n=64, depth=7.0, seed=33):
    """Canto rasgado de la casa, arriba y abajo de la banda del programa (clip-path, sin imagen)."""
    r = random.Random(seed)
    top = [f"{100 * i / n:.2f}% {round(r.uniform(.2, depth), 1)}px" for i in range(n + 1)]
    bot = [f"{100 * i / n:.2f}% calc(100% - {round(r.uniform(.2, depth), 1)}px)" for i in range(n, -1, -1)]
    return "polygon(" + ", ".join(top + bot) + ")"


def head(hid, text, action="", sq="", level="h2"):
    mark = f'<span class="h3-sq{(" " + sq) if sq else ""}" aria-hidden="true"></span>' if sq is not None else ""
    return (f'<div class="h3-head"><{level} class="h3-h2" id="{hid}">{mark}{text}</{level}>{action}</div>')


def btn_more(href, text, extra_sr=""):
    """Botón del sistema con texto que en móvil queda en círculo con el disco (components.css 6.17)."""
    return (f'<a class="btn btn--primary btn--end" href="{href}"><span class="btn__txt">{text}</span>'
            f'{sr(extra_sr) if extra_sr else ""}{ico("arrow-right")}</a>')


# ---------------------------------------------------------------- 1 · banda de marcador
def crest_or_blank(crest):
    if crest:
        return img(crest, "h3-bo__crest", deco=True)
    return '<span class="h3-bo__crest h3-bo__crest--none" aria-hidden="true"></span>'


def boleta(href, top, rows, label=None, hide_rows=False):
    """Boleta del marcador: arriba el estado y la fecha; dos filas con escudo, nombre y goles (o nada si no se ha jugado)."""
    rr = []
    for r in rows:
        goals = f'<span class="h3-bo__g">{r["goals"]}</span>' if r.get("goals") is not None else ""
        rr.append(f'<span class="h3-bo__row{" is-win" if r.get("win") else ""}">{crest_or_blank(r.get("crest"))}'
                  f'<span class="h3-bo__n">{r["name"]}</span>{goals}</span>')
    ah = ' aria-hidden="true"' if hide_rows else ""
    lab = sr(label) if label else ""
    return (f'<li class="h3-bo"><a class="h3-bo__a" href="{href}">{lab}<span class="h3-bo__top"{ah}>{top}</span>'
            f'<span class="h3-bo__rows"{ah}>{"".join(rr)}</span></a></li>')


def board():
    t = PRE_JR
    jr_last = boleta(t["href"], f'<span class="h3-bo__st">{t["state"]}</span><time datetime="{t["dt"]}">{t["day"]}</time>',
                     [dict(r, goals=r["goals"]) for r in t["rows"]], label=t["sr"], hide_rows=True)
    jr_next = boleta("partido.html", '<span class="h3-bo__st">Próximo partido</span><time datetime="2026-11-22T18:10">Domingo 22 de noviembre</time>'
                     '<span class="h3-bo__h">6:10 p. m.</span>',
                     [{"crest": "escudo-junior", "name": "Junior"}, {"crest": "escudo-millonarios", "name": "Millonarios"}])
    sel_a = boleta("partido.html", '<time datetime="2026-11-13T19:30-05:00">Vie 13 nov · 7:30 p. m.</time>',
                   [{"crest": "escudo-colombia", "name": "Colombia"}, {"crest": "escudo-peru", "name": "Perú"}])
    sel_b = boleta("seleccion.html", '<time datetime="2026-11-17T18:00">Martes 17 de noviembre</time><span class="h3-bo__h">6:00 p. m.</span>',
                   [{"crest": None, "name": "Chile"}, {"crest": "escudo-colombia", "name": "Colombia"}])
    liga = "".join(boleta(x["href"], f'<span class="h3-bo__st">{x["state"]}</span><time datetime="{x["dt"]}">{x["day"]}</time>',
                          x["rows"], label=x["sr"], hide_rows=True) for x in TIRA if not x["jr"])
    group = lambda gid, name, sub, items: (
        f'<li class="h3-g" aria-labelledby="{gid}"><p class="h3-g__l" id="{gid}"><span class="h3-g__n">{name}</span>'
        f'{f"<span class=h3-g__s>{sub}</span>" if sub else ""}</p><ol class="h3-g__list" role="list">{items}</ol></li>')
    return (
        "<!-- 1 · Banda de marcador (columna vertebral): Junior, Selección y la Fecha 19 (Datafactory). Papel blanco, filetes,\n"
        "     sin cajas. Flechas y desplazamiento: ganchos data-tira de main.js. -->\n"
        '<section class="h3-board" data-tira aria-labelledby="h3-board-t">\n'
        '  <div class="container h3-board__in">\n'
        f'    <h2 class="visually-hidden" id="h3-board-t">Todos los partidos</h2>\n'
        '    <div class="h3-board__vp" role="region" aria-label="Todos los partidos" tabindex="0" data-tira-list>\n'
        '      <ol class="h3-board__list" role="list">'
        + group("h3-g-jr", "Junior FC", "", jr_last + jr_next)
        + group("h3-g-sel", "Selección Colombia", "", sel_a + sel_b)
        + group("h3-g-liga", FECHA.group(1), FECHA.group(2), liga)
        + '</ol>\n    </div>\n'
        '    <div class="h3-board__ctl">'
        f'<button class="icon-btn" type="button" data-tira-dir="-1">{ico("caret-left")}{sr("Partidos anteriores")}</button>'
        f'<button class="icon-btn" type="button" data-tira-dir="1">{ico("caret-right")}{sr("Partidos siguientes")}</button>'
        f'<a class="link-action h3-board__all" href="datos.html#hoy">Todos los partidos{ico("caret-right", "icon icon--sm")}</a></div>\n'
        '  </div>\n</section>\n')


# ---------------------------------------------------------------- 2 · hero «Día de partido»
def hero():
    pj = PRE_JR
    loc, vis = pj["rows"]
    score = "".join(
        f'<span class="h3-score__row{" is-win" if r["win"] else ""}">{img(r["crest"], "h3-score__crest", deco=True)}'
        f'<span class="h3-score__t">{r["name"]}</span><span class="h3-score__n">{r["goals"]}</span></span>' for r in (loc, vis))
    facts = "".join(f'<li class="h3-fact"><span class="h3-fact__n">{n}</span><span class="h3-fact__l">{l}</span></li>'
                    for n, l in (("14.º", "en la tabla"), ("22", "puntos"), ("6", "pts del 8.º")))
    words = T["title"].split(" ")
    title = " ".join(f'<span class="h3-tira">{w}</span>' if w == "nadie" else w for w in words)
    archive = "".join(
        f'<li class="h3-arc__i h3-hit"><time class="h3-arc__d" datetime="{dt}">{d}</time><a class="h3-link h3-arc__t" href="{href}">{t}</a>'
        f'<span class="h3-arc__dur">{sr("Duración: ")}{dur}</span></li>' for href, dt, d, t, dur in ARCHIVE)
    top8 = [r for r in TABLA if r["pos"] <= 8] + [JR]
    cols = lambda f: "".join(f'<td class="{"is-jr" if r["jr"] else ("is-cut" if r["pos"] == 8 else "")}">{f(r)}</td>' for r in top8)
    ladder = (
        '<table class="h3-lt h3-lt--h"><caption class="visually-hidden">Tabla de posiciones</caption><tbody>'
        f'<tr class="h3-lt__pos"><th scope="row">#</th>{cols(lambda r: r["pos"])}</tr>'
        f'<tr class="h3-lt__team"><th scope="row">Equipo</th>{cols(lambda r: img(r["crest"], "h3-lt__crest", deco=True) + "<span>" + r["name"] + "</span>")}</tr>'
        f'<tr class="h3-lt__pts"><th scope="row"><abbr title="Puntos">Pts</abbr></th>{cols(lambda r: r["pts"])}</tr>'
        '</tbody></table>')
    vrows = "".join(
        f'<tr class="{"is-jr" if r["jr"] else ("is-cut" if r["pos"] == 8 else "")}"><td class="h3-lv__pos">{r["pos"]}</td>'
        f'<th scope="row"><span class="h3-lv__team">{img(r["crest"], "h3-lt__crest", deco=True)}<span>{r["name"]}</span></span></th>'
        f'<td class="h3-lv__pts">{r["pts"]}</td></tr>' for r in top8)
    ladder += ('<table class="h3-lt h3-lt--v"><caption class="visually-hidden">Tabla de posiciones</caption><thead><tr><th scope="col">#</th>'
               '<th scope="col">Equipo</th><th scope="col"><abbr title="Puntos">Pts</abbr></th></tr></thead><tbody>' + vrows + '</tbody></table>')
    tabla_link = f'<a class="link-action" href="datos.html#posiciones"><span class="btn__txt">Tabla</span>{ico("caret-right", "icon icon--sm")}</a>'
    return (
        "<!-- 2 · Hero «Día de partido», sin cajas: el partido de Junior como tablero tipográfico (rojo solo aquí dentro, .h3-jr),\n"
        "     el video del programa (16:9 verdadero, iframe al 100 %, controles nativos: main.js §8) y la clasificación. -->\n"
        '<section class="h3-hero" aria-label="Portada">\n'
        '  <div class="container h3-hero__grid">\n'
        '    <section class="h3-jr h3-match" aria-labelledby="h3-match-t" data-module="M3">\n'
        '      <p class="h3-kick"><span class="h3-sq h3-sq--jr" aria-hidden="true"></span>El partido de Junior</p>\n'
        f'      <p class="h3-match__meta"><span class="h3-state">{pj["state"]}</span><span>{T["pj_meta"]}</span></p>\n'
        f'      <p class="h3-score">{sr("Pasto 0, Junior 1")}<span class="h3-score__rows" aria-hidden="true">{score}</span></p>\n'
        f'      <h2 class="h3-match__h" id="h3-match-t"><a class="h3-link" href="partido.html">{T["pj_title"]}</a></h2>\n'
        f'      <ul class="h3-facts" role="list">{facts}</ul>\n'
        '      <div class="h3-acts">'
        f'<a class="btn btn--primary btn--jr btn--end btn--wide" href="partido.html">Ver la crónica{sr(": Pasto 0, Junior 1")}{ico("arrow-right")}</a>'
        f'<a class="link-action" href="datos.html#hoy"><span class="btn__txt">Todos los partidos de la fecha</span>{ico("caret-right", "icon icon--sm")}</a></div>\n'
        '    </section>\n'
        '    <section class="h3-show" aria-labelledby="hero-title" data-module="M1">\n'
        '      <p class="h3-kick h3-kick--pk"><span class="h3-sq h3-sq--pk" aria-hidden="true"></span>'
        f'<span class="only-fuera">Último programa</span><span class="only-aire" hidden>En vivo</span><span class="h3-kick__dur only-fuera">{sr("Duración: ")}{T["dur"]}</span></p>\n'
        f'      <div class="h3-frame" data-hero-player data-video="{VIDEO_ID}" data-channel="{CHANNEL}"><a class="h3-poster" href="video.html" data-hero-poster>'
        f'{img("js-2", "h3-poster__img", eager=True)}<span class="play play--lg">{ico("play-fill")}</span>{sr("Ver el video")}</a></div>\n'
        f'      <h2 class="h3-show__h" id="hero-title"><a class="h3-link" href="video.html">{sr("Video: ")}{title}</a></h2>\n'
        f'      <div class="h3-show__acts"><a class="link-action" href="videos.html#programas">Todos los programas{ico("arrow-right")}</a></div>\n'
        f'      <div class="h3-arc"><h3 class="h3-sub">Programas anteriores</h3><ol class="h3-arc__l" role="list">{archive}</ol></div>\n'
        '    </section>\n'
        '    <section class="h3-table" aria-labelledby="h3-l1" data-module="L1">\n'
        f'      {head("h3-l1", "Liga BetPlay", tabla_link, sq=None).replace("h3-head", "h3-head h3-head--thin", 1)}\n'
        f'      <div class="h3-ladder" role="region" aria-label="Tabla de posiciones" tabindex="0">{ladder}</div>\n'
        f'      <p class="h3-src">{FUENTE}</p>\n'
        '    </section>\n'
        '  </div>\n</section>\n')


# ---------------------------------------------------------------- 3 · Fútbol colombiano por jornada
def tl_item(when, dt, kicker, title, href, dek="", photo=None, crest=None, video=False):
    vis = ""
    if photo:
        vis = f'<span class="h3-tl__ph">{img(photo, "h3-tl__img")}</span>'
    elif crest:
        vis = f'<span class="h3-tl__cr">{img(crest, "h3-tl__crest", deco=True)}</span>'
    v = f'<span class="h3-vid" aria-hidden="true">{ico("play-fill")}</span>{sr("Video: ")}' if video else ""
    d = f'<p class="h3-tl__d">{dek}</p>' if dek else ""
    k = f'<span class="h3-tl__k">{kicker}</span>' if kicker else ""
    t = f'<time datetime="{dt}">{when}</time>' if dt else f"<span>{when}</span>"
    return (f'<li class="h3-tl__i h3-hit{" has-ph" if photo else ""}"><p class="h3-tl__when">{t}{k}</p>'
            f'<div class="h3-tl__b">{vis}<h4 class="h3-tl__h"><a class="h3-link" href="{href}">{v}{title}</a></h4>{d}</div></li>')


def futbol():
    f19 = "".join([
        tl_item("Hace 3 horas", "2026-11-06T08:00-05:00", "Análisis", "Abajo de la tabla: cuatro equipos y un descenso que ya se calcula", "articulo.html",
                "Con 15 puntos el último y 18 el 19.º, la tabla del promedio empieza a pesar más que la de la Liga.", photo="tema-fc-3"),
        tl_item("Hace 12 horas", "", "Rival de Junior", "Nacional lidera la Liga con 36 puntos: qué lo sostiene arriba", "articulo.html", crest="escudo-nacional"),
        tl_item("Ayer", "", "Liga BetPlay", "Medellín, quinto con 29 puntos: la pelea por quedar entre los ocho", "datos.html#posiciones", crest="escudo-medellin"),
        tl_item("Hace 2 días", "", "Liga BetPlay", "Fecha 19: los diez partidos del 12 al 14 de noviembre", "datos.html#resultados", crest="escudo-america"),
    ])
    f20 = "".join([
        tl_item("Hace 5 horas", "2026-11-06T06:30-05:00", "Previa", "Tolima y América se miran en la zona media: la Fecha 20 los empareja", "articulo.html",
                "Los dos llegan con rachas opuestas al sábado en Ibagué; lo que se juegan en la lucha por los cuadrangulares.", photo="tema-fc-1"),
        tl_item("Ayer", "2026-11-05", "Táctica", "Millonarios y Medellín cierran la fecha con un duelo de contrastes", "articulo.html",
                "Uno defiende de más, el otro ataca de más. El domingo se mide cuál idea rinde mejor.", photo="tema-fc-2"),
        tl_item("Mié 4 nov", "2026-11-04", "Video", "La mesa elige al técnico revelación del semestre en la Liga", "video.html", video=True),
    ])
    lane = lambda lid, n, sub, items: (
        f'<section class="h3-lane" aria-labelledby="{lid}"><h3 class="h3-lane__h" id="{lid}"><span class="h3-lane__k">Fecha</span>'
        f'<span class="h3-lane__n">{n}</span><span class="h3-lane__s">{sub}</span></h3><ol class="h3-tl" role="list">{items}</ol></section>')
    return (
        "<!-- 3 · Fútbol colombiano por jornada: dos carriles (Fecha 19, resultados; Fecha 20, previa) como líneas de tiempo -->\n"
        '<section class="container h3-sec h3-fc" aria-labelledby="t-fc" data-module="T-fc">\n'
        f'  {head("t-fc", "Fútbol colombiano", btn_more("noticias.html?tema=futbol-colombiano", "Ver todo", " de Fútbol colombiano"))}\n'
        f'  <div class="h3-lanes">{lane("h3-f19", "19", "Resultados", f19)}{lane("h3-f20", "20", "Previa", f20)}</div>\n'
        '</section>\n')


# ---------------------------------------------------------------- 4 · Junior FC
def junior():
    items = "".join([
        tl_item("Hace 6 horas", "", "Hinchada", "Barranquilla rojiblanca: el barrio que llega al estadio desde las 3:00 p. m.", "articulo.html"),
        tl_item("Hace 8 horas", "2026-11-06T12:00-05:00", "Fichajes", "Junior negocia un extremo con pasado europeo: qué está firmado y qué no", "mercado.html"),
        tl_item("Hace 9 horas", "", "Plantel", "Los once que más minutos suman en la Liga y por qué importa", "articulo.html"),
        tl_item("Hace 11 horas", "2026-11-06T09:30-05:00", "Datos", "Junior, 14.º con 22 puntos: las cuatro cifras que explican su momento", "datos.html#posiciones"),
        tl_item("Ayer", "", "Tabla", "Seis puntos del octavo: las cuentas de Junior para meterse entre los ocho", "datos.html#posiciones"),
        tl_item("15 min", "", "Hinchada", "El Metropolitano antes del clásico, en primera persona", "video.html", video=True),
    ])
    go = f'<a class="link-action" href="junior.html"><span class="btn__txt">Ir a Junior FC</span>{ico("caret-right", "icon icon--sm")}</a>'
    when = sr('<time datetime="2026-11-22T18:10">Domingo 22 de noviembre, 6:10 p. m.</time>')
    return (
        "<!-- 4 · Junior FC (rojo solo aquí dentro, .h3-jr): el próximo partido como fecha enorme, la crónica y los titulares en línea de tiempo -->\n"
        '<section class="container h3-sec h3-jr h3-club" aria-labelledby="m5" data-module="M5">\n'
        f'  {head("m5", "Junior FC", go, sq="h3-sq--jr")}\n'
        '  <div class="h3-club__grid">\n'
        '    <div class="h3-next">\n'
        '      <p class="h3-next__l">Próximo partido</p>\n'
        f'      <p class="h3-next__date">{when}<span aria-hidden="true" class="h3-next__dv">'
        '<span class="h3-next__dw">Domingo</span><span class="h3-next__d">22</span><span class="h3-next__m">de noviembre</span><span class="h3-next__h">6:10 p. m.</span></span></p>\n'
        f'      <p class="h3-next__vs">{sr("Junior contra Millonarios")}<span class="h3-next__teams" aria-hidden="true">'
        f'<span class="h3-next__tm">{img("escudo-junior", "h3-next__crest", deco=True)}<span>Junior</span></span><span class="h3-next__x">vs.</span>'
        f'<span class="h3-next__tm">{img("escudo-millonarios", "h3-next__crest", deco=True)}<span>Millonarios</span></span></span></p>\n'
        '      <p class="h3-next__venue">Estadio Metropolitano</p>\n'
        f'      <a class="btn btn--primary btn--jr btn--end btn--wide" href="partido.html">Ver la previa{sr(": Junior contra Millonarios")}{ico("arrow-right")}</a>\n'
        '      <aside class="h3-spon" aria-label="Publicidad de la sección" data-slot="banner"><p class="h3-spon__l">Publicidad</p>'
        '<a class="h3-spon__f" href="contacto.html#publicidad"><span class="h3-spon__t">Tu marca, al lado del partido de Junior</span>'
        f'<span class="h3-spon__s">320 × 100</span><span class="h3-spon__c">Cómo anunciar aquí{ico("caret-right", "icon icon--sm")}</span></a></aside>\n'
        '    </div>\n'
        '    <article class="h3-feat h3-hit">\n'
        f'      <div class="h3-feat__ph">{img("junior-trofeo-bandera", "h3-feat__img")}</div>\n'
        '      <div class="h3-feat__b"><p class="h3-tag h3-tag--jr">Crónica</p>'
        '<h3 class="h3-feat__h"><a class="h3-link" href="articulo.html">El día que Junior se coronó bicampeón: la noche en tres escenas</a></h3>'
        '<p class="h3-feat__d">El pitazo final, la vuelta olímpica y la madrugada en la calle 72: tres momentos para recordar la noche del título.</p>'
        '<p class="h3-meta"><time datetime="2026-11-05">5 nov 2026</time> · 7 min de lectura</p></div>\n'
        '    </article>\n'
        f'    <ol class="h3-tl h3-tl--grid" role="list">{items}</ol>\n'
        '  </div>\n'
        f'  <p class="h3-note">{T["jf_note"]}</p>\n'
        '</section>\n')


# ---------------------------------------------------------------- 5 · El show de las mañanas (banda del paquete gráfico)
def show():
    days = "".join(f'<li class="h3-day{" is-on" if on else ""}"><abbr title="{t}">{l}</abbr></li>' for l, t, on in (
        ("L", "lunes", 1), ("M", "martes", 1), ("M", "miércoles", 1), ("J", "jueves", 1), ("V", "viernes", 1),
        ("S", "sábado, sin programa", 0), ("D", "domingo, sin programa", 0)))
    slots = "".join(f'<li class="h3-slot"><time class="h3-slot__t" datetime="{t}">{t}</time><span class="h3-slot__h">{a}</span><span class="h3-slot__d">{b}</span></li>'
                    for t, a, b in RUNDOWN)
    all_pgm = (f'<div class="h3-pk__tools"><span class="h3-pk__marks" aria-hidden="true">{dots(8, 3, 12)}{RINGS}</span>'
               f'<a class="btn btn--secondary btn--end" href="videos.html#programas"><span class="btn__txt">Todos los programas</span>{ico("arrow-right")}</a></div>')
    return (
        "<!-- 5 · El show de las mañanas: banda marino del paquete gráfico, canto rasgado arriba y abajo; la escaleta como eje horario -->\n"
        '<section class="h3-pk" aria-labelledby="m4" data-module="M4">\n'
        '  <div class="container h3-pk__in">\n'
        f'    {head("m4", "El show de las mañanas", all_pgm, sq="h3-sq--pk")}\n'
        '    <div class="h3-pk__grid">\n'
        '      <div class="h3-pk__who">\n'
        f'        <div class="h3-pk__ph">{img("js-1", "h3-pk__img")}<p class="h3-pk__name">Con Juan Salvador Bárcena</p></div>\n'
        f'        <h3 class="h3-pk__when"><span>{T["sched_a"]}</span> <span class="h3-pk__strip">{T["sched_b"]}</span> <span>{T["sched_c"]}</span></h3>\n'
        f'        <ul class="h3-days" role="list" aria-label="Días con programa">{days}</ul>\n'
        '      </div>\n'
        '      <div class="h3-pk__how">\n'
        f'        <h3 class="h3-sub h3-sub--pk">{DIAG}Así va cada mañana</h3>\n'
        f'        <ol class="h3-axis" role="list">{slots}</ol>\n'
        '        <div class="h3-pk__rows">\n'
        f'          <div class="h3-pk__row"><h3 class="h3-sub h3-sub--pk">Próximo programa</h3><p class="h3-pk__big"><time datetime="2026-11-17T10:00">{T["next_show"]}</time></p>'
        f'<p class="h3-pk__small">{T["next_show_d"]}</p></div>\n'
        '          <div class="h3-pk__row"><h3 class="h3-sub h3-sub--pk">Dónde verlo</h3><ul class="h3-where" role="list">'
        f'<li><a class="h3-w" href="en-vivo.html"><span class="h3-w__i">{ico("monitor-play-fill")}</span><span class="h3-w__b"><span class="h3-w__t">En vivo, aquí en la web</span>'
        f'<span class="h3-w__d">Video y chat mientras está al aire</span></span>{ico("caret-right", "icon icon--sm")}</a></li>'
        f'<li><a class="h3-w" href="https://www.youtube.com/" target="_blank" rel="noopener"><span class="h3-w__i">{ico("youtube-logo")}</span><span class="h3-w__b">'
        f'<span class="h3-w__t">En YouTube</span><span class="h3-w__d">Suscríbase y reciba el aviso cuando empiece</span></span>{ico("arrow-up-right", "icon icon--sm")}'
        f'{sr(" (se abre en una pestaña nueva)")}</a></li></ul></div>\n'
        '        </div>\n'
        '      </div>\n'
        '    </div>\n'
        f'    <p class="h3-note h3-note--pk">{T["pgm_note"]}</p>\n'
        '  </div>\n</section>\n')


# ---------------------------------------------------------------- 6 · Shorts
SHORTS = [("seleccion-tecnico-zona", "0:44", 44, "Qué significa «oxigenar» una lista", ""),
          ("banderas-junior-millonarios", "0:48", 48, "Tres datos de la Fecha 19 en menos de un minuto", ""),
          ("banderas-colombia-peru", "0:33", 33, "Así se prepara la hinchada para Colombia vs. Perú", ""),
          ("seleccion-derrota", "0:19", 19, "¿Qué lateral izquierdo quieres ver?", "Pregunta del día: "),
          ("invitado-estudio", "0:36", 36, "¿Titular o suplente? El debate del extremo", "")]


def shorts():
    items = "".join(
        f'<li class="sh-item h3-sh__i"><article class="h3-sh__c h3-hit"><div class="h3-sh__ph">{img(p, "h3-sh__img", deco=True)}</div>'
        f'<p class="h3-sh__dur" aria-hidden="true">{d}</p><h3 class="h3-sh__t"><a class="h3-link" href="shorts.html">{sr("Video: " + pre)}{t}{sr(f", {s} segundos")}</a></h3>'
        f'</article></li>' for p, d, s, t, pre in SHORTS)
    segs = "".join(f'<span class="sh-seg h3-seg" style="flex-grow: {s}"></span>' for _, _, s, _, _ in SHORTS)
    tools = (f'<div class="h3-sh__tools"><div class="h3-sh__arrows"><button class="icon-btn" type="button" data-sh-prev aria-controls="sh-track">{ico("caret-left")}'
             f'{sr("Shorts anteriores")}</button><button class="icon-btn" type="button" data-sh-next aria-controls="sh-track">{ico("caret-right")}{sr("Shorts siguientes")}</button></div>'
             f'{btn_more("shorts.html", "Ver todos", " los Shorts")}</div>')
    return (
        "<!-- 6 · Shorts: carril (ganchos data-sh de main.js); la duración como cifra de tablero bajo cada pieza, sin rótulos sobre la foto -->\n"
        '<section class="container h3-sec h3-sh" aria-labelledby="s-shorts" data-module="M6" data-sh>\n'
        f'  {head("s-shorts", "Shorts", tools)}\n'
        f'  <div class="sh-viewport h3-sh__vp" id="sh-track" role="region" aria-label="Carril de Shorts, se desplaza de lado" tabindex="0"><ol class="h3-sh__track" role="list">{items}</ol></div>\n'
        f'  <div class="h3-sh__foot"><span class="h3-segs" aria-hidden="true">{segs}</span><p class="h3-sh__total">5 Shorts · 3:00 en total</p></div>\n'
        f'  <p class="h3-note">{T["sh_note"]}</p>\n'
        '</section>\n')


# ---------------------------------------------------------------- 7 · Selección | Mercado
def seleccion():
    items = "".join([
        tl_item("Hace 5 horas", "2026-11-06T15:10-05:00", "Selección", "La lista para Perú y Chile: cinco novedades y una ausencia que se discute", "articulo.html", photo="seleccion-once"),
        tl_item("Hace 10 horas", "", "Rival", "Perú, en cinco claves: cómo juega y dónde duele", "articulo.html"),
        tl_item("Hace 14 horas", "", "Selección", "Colombia vs. Perú: horario, canal y dónde verlo", "partido.html"),
        tl_item("19 min", "", "Debate", "Debate: ¿es Perú el rival ideal para esta fecha FIFA?", "video.html", video=True),
    ])
    return (
        "<!-- 7a · Selección Colombia (amarillo solo aquí dentro, .h3-sel): el próximo rival como tablero, la convocatoria y la línea de tiempo -->\n"
        '<section class="h3-sec h3-sel" aria-labelledby="m7" data-module="M7">\n'
        f'  {head("m7", "Selección Colombia", btn_more("seleccion.html", "Ir a la Selección"), sq="h3-sq--sel")}\n'
        '  <article class="h3-sel__feat h3-hit">\n'
        f'    <div class="h3-sel__ph">{img("seleccion-tecnico-retrato", "h3-sel__img")}</div>\n'
        '    <div class="h3-sel__b"><p class="h3-tag h3-tag--sel">Convocatoria</p>'
        '<h3 class="h3-sel__h"><a class="h3-link" href="articulo.html">Qué pide el técnico al medio campo para el amistoso con Perú</a></h3>'
        '<p class="h3-meta"><time datetime="2026-11-06T11:00-05:00">Hace 9 horas</time> · 5 min de lectura</p>'
        f'<p class="h3-sel__next">{img("escudo-peru", "h3-sel__crest", deco=True)}<span class="h3-sel__nx"><span class="h3-sel__nt">Vs. Perú</span>'
        '<time datetime="2026-11-13T19:30-05:00">Vie 13 nov · 7:30 p. m.</time></span></p></div>\n'
        '  </article>\n'
        f'  <ol class="h3-tl h3-tl--sel" role="list">{items}</ol>\n'
        '</section>\n')


MKT = [("Jhon Mosquera", "Medellín", "Junior", "Negociando", "talks", "2026-11-05", "Ayer", True),
       ("Kevin Arboleda", "Tolima", "Junior", "Cerrado", "closed", "2026-11-04", "Mié 4 nov", True),
       ("Mateo Sosa", "Millonarios", "Junior", "Rumor", "rumor", "2026-11-02", "Lun 2 nov", True),
       ("Yair Palacios", "América", "Medellín", "Negociando", "talks", "2026-10-30", "Vie 30 oct", False),
       ("Dylan Ortega", "Medellín", "Millonarios", "Cerrado", "closed", "2026-10-28", "Mié 28 oct", False)]


def mercado():
    rows = "".join(
        f'<tr><th scope="row"><a class="h3-link h3-mkt__p" href="mercado.html">{n}</a><span class="h3-mkt__r">{sr("Llega a Junior. " if jr else "Entre otros clubes. ")}'
        f'<span>{a}</span>{ico("arrow-right", "icon icon--sm")}{sr(" a ")}<span>{b}</span></span></th>'
        f'<td><span class="h3-st h3-st--{k}"><span class="h3-st__m" aria-hidden="true"></span>{s}</span></td>'
        f'<td class="h3-mkt__d"><time datetime="{dt}">{d}</time></td></tr>' for n, a, b, s, k, dt, d, jr in MKT)
    return (
        "<!-- 7b · Mercado de fichajes: tabla limpia (jugador y ruta, estado con forma además de texto, fecha) y la pauta lateral -->\n"
        '<section class="h3-sec h3-mkt" aria-labelledby="l4" data-module="L4">\n'
        f'  {head("l4", "Mercado de fichajes", "")}\n'
        f'  <table class="h3-mkt__t"><caption class="visually-hidden">Mercado de fichajes</caption><tbody>{rows}</tbody></table>\n'
        f'  <ol class="h3-tl h3-tl--tight" role="list">{tl_item("Ayer", "", "Fichajes", "Millonarios y Tolima, en la carrera por un delantero con pasado europeo", "mercado.html")}</ol>\n'
        f'  <div class="h3-mkt__foot"><p class="h3-note">{T["mkt_note"]}</p><a class="btn btn--primary btn--end btn--wide" href="mercado.html">Ver todo{sr(" el mercado de fichajes")}{ico("arrow-right")}</a></div>\n'
        '  <aside class="h3-ad" aria-label="Publicidad lateral" data-slot="lateral"><p class="h3-ad__l">Publicidad</p><a class="h3-ad__f" href="contacto.html#publicidad">'
        '<span class="h3-ad__t">Espacio publicitario</span><span class="h3-ad__s">300 × 250</span><span class="h3-ad__c">Cómo anunciar aquí</span></a></aside>\n'
        '</section>\n')


# ---------------------------------------------------------------- 8 · Europa | Colombianos en el exterior
def tema(tid, name, href, lead, rows):
    lp, ltag, lt, ldek, lmeta = lead
    rr = "".join(
        f'<li class="h3-row h3-hit">{img(p, "h3-row__img") if p else "<span class=h3-row__vid aria-hidden=true>" + ico("play-fill") + "</span>"}'
        f'<div class="h3-row__b"><h4 class="h3-row__h"><a class="h3-link" href="{h}">{sr("Video: ") if not p else ""}{t}</a></h4><p class="h3-meta">{m}</p></div></li>'
        for p, t, h, m in rows)
    return (
        f'<section class="h3-sec h3-tm" aria-labelledby="{tid}" data-module="{tid.upper()}">\n'
        f'  {head(tid, name, btn_more(href, "Ver todo", " de " + name))}\n'
        f'  <article class="h3-lead h3-hit">{img(lp, "h3-lead__img")}<div class="h3-lead__b"><p class="h3-tl__k">{ltag}</p>'
        f'<h3 class="h3-lead__h"><a class="h3-link" href="articulo.html">{lt}</a></h3><p class="h3-lead__d">{ldek}</p><p class="h3-meta">{lmeta}</p></div></article>\n'
        f'  <ul class="h3-rows" role="list">{rr}</ul>\n'
        '</section>\n')


def temas():
    pin = lambda p: f'<span class="h3-place">{ico("map-pin", "icon icon--sm")}{p}</span> · '
    eu = tema("t-eu", "Europa", "noticias.html?tema=europa",
              ("tema-eu-3", "Análisis", "Un grande de Inglaterra pierde el liderato: tres razones del tropiezo",
               "Una racha de cuatro partidos sin ganar y un problema de salida que el rival supo explotar.", '<time datetime="2026-11-05">Ayer</time> · 5 min de lectura'),
              [("tema-eu-1", "El clásico de España que se decide por las bandas", "articulo.html", '<time datetime="2026-11-03">Mar 3 nov</time> · 6 min de lectura'),
               ("tema-eu-2", "Qué se espera de la Champions esta semana: cinco partidos para no perderse", "articulo.html", '<time datetime="2026-11-02">Lun 2 nov</time> · 4 min de lectura'),
               (None, "Europa en diez minutos: lo que dejó el fin de semana", "video.html", f'<time datetime="2026-11-02">Lun 2 nov</time> · {sr("Duración: ")}11 min')])
    ex = tema("t-ex", "Colombianos en el exterior", "noticias.html?tema=colombianos-exterior",
              ("tema-ex-1", "Portugal", "El extremo colombiano que gana minutos en un club de Portugal",
               "Pasó de suplente a titular en tres semanas. Lo que cambió en su rol y lo que le pide el entrenador.", pin("Portugal") + '<time datetime="2026-11-05">Ayer</time> · 4 min de lectura'),
              [("tema-ex-3", "Un delantero colombiano en la liga de Brasil llega al décimo gol", "articulo.html", pin("Brasil") + '<time datetime="2026-11-04">Mié 4 nov</time> · 4 min de lectura'),
               ("tema-ex-2", "Colombianos en Europa: quién juega, quién espera y quién vuelve", "articulo.html", pin("Europa") + '<time datetime="2026-11-02">Lun 2 nov</time> · 6 min de lectura'),
               (None, "El arquero colombiano de la liga de México que se volvió especialista en penales", "video.html", pin("México") + f'<time datetime="2026-11-01">Dom 1 nov</time> · {sr("Duración: ")}12 min')])
    return ("<!-- 8 · Europa | Colombianos en el exterior: pieza principal y tres filas con filetes -->\n"
            f'<div class="container h3-pair">{eu}{ex}</div>\n<div class="container"><p class="h3-note h3-credits">{TM_NOTE}</p></div>\n')


# ============================================================================ estilos (prefijo .h3-)
TORN = torn()
CSS = '''
/* ===== Home «Marcador» (dirección 3) =====
   Retícula: 12 columnas con medianil 16 (24 desde 1024) dentro de .container (1280 + márgenes 16/24/32, el mismo
   ancho que la cápsula de la cabecera). Ritmo vertical: secciones a 48 (64 desde 1024), rótulos con filete de 2 px.
   Números de tablero: Archivo 500 condensado (ancho 75), cifras tabulares. Sin cajas en el hero; azul suave solo en
   la columna de Junior de la tabla, la pauta y el hueco de patrocinio. Rojo solo en .h3-jr; amarillo solo en .h3-sel. */
.h3-page .site-header .masthead__inner { background: var(--brand-800); }
.h3 { color: var(--gray-900); font-family: var(--font-text); }
.h3 :where(h2, h3, h4, p, ol, ul, table, figure) { margin: 0; }
.h3 :where(ol, ul) { padding: 0; list-style: none; }
.h3 a { color: inherit; text-decoration: none; }
.h3 :where(a, button, [tabindex]):focus-visible { outline: var(--focus-width) solid var(--brand-600); outline-offset: 3px; }
.h3 img { display: block; max-width: 100%; filter: none; }
.h3 .btn { color: var(--b-fg); }
.h3 .link-action { color: var(--brand-700); }
.h3-link { text-decoration-thickness: 2px; text-underline-offset: .16em; }
@media (hover: hover) and (pointer: fine) { .h3-hit:hover .h3-link, .h3-link:hover { text-decoration-line: underline; } }
.h3-hit { position: relative; }
.h3-hit .h3-link::after { content: ""; position: absolute; inset: 0; z-index: 1; }
.h3-hit:has(.h3-link:focus-visible) { outline: var(--focus-width) solid var(--brand-600); outline-offset: 4px; }
.h3-hit .h3-link:focus-visible { outline: 0; }
.h3-num, .h3-score__n, .h3-fact__n, .h3-lt__pos td, .h3-lt__pts td, .h3-lane__n, .h3-next__d, .h3-next__h, .h3-slot__t, .h3-sh__dur, .h3-bo__g, .h3-sh__total {
  font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-variant-numeric: tabular-nums lining-nums; letter-spacing: 0; }

/* Rótulos de sección: filete de tinta de 2 px, Archivo 500 */
.h3-sec { margin-top: var(--section-gap); }
.h3-head { display: flex; align-items: center; justify-content: space-between; gap: var(--space-1) var(--space-2); min-height: 64px; padding-top: var(--space-2);
  border-top: 2px solid var(--gray-900); margin-bottom: var(--space-3); }
.h3-head--thin { border-top-width: 1px; border-top-color: var(--gray-200); padding-top: var(--space-1); margin-bottom: var(--space-2); }
.h3-h2 { display: flex; align-items: center; gap: 12px; min-width: 0; font-family: var(--font-display); font-weight: var(--fw-medium);
  font-size: var(--fs-section); line-height: 1.1; letter-spacing: -.02em; }
.h3-head--thin .h3-h2 { font-size: var(--fs-title-md); letter-spacing: -.01em; }
.h3-sq { flex: none; width: 12px; height: 12px; background: var(--brand-600); }
.h3-sq--pk { background: var(--pk-celeste); }
.h3-sub { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-md); line-height: 1.2; }
.h3-kick { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 10px; font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.4; color: var(--gray-700); }
.h3-kick .h3-sq { width: 10px; height: 10px; }
.h3-kick__dur { color: var(--gray-600); font-weight: var(--fw-regular); font-variant-numeric: tabular-nums; }
.h3-meta, .h3-src, .h3-note { font-size: var(--fs-meta); line-height: 1.45; color: var(--gray-600); }
.h3-note { margin-top: var(--space-3); max-width: 72ch; }
.h3-tag { display: inline-block; padding: 3px 10px; border-radius: var(--radius-round); background: var(--brand-50); color: var(--brand-700);
  font-size: var(--fs-meta); font-weight: var(--fw-medium); line-height: 1.4; justify-self: start; }
.h3-vid { display: inline-grid; place-items: center; width: 28px; height: 28px; margin-right: 8px; vertical-align: -6px; border-radius: var(--radius-round);
  background: var(--brand-600); color: var(--white); }
.h3-vid .icon { width: 14px; height: 14px; translate: 1px 0; }

/* ===== 1 · Banda de marcador ===== */
.h3-board { padding-top: 84px; }
@media (min-width: 1024px) { .h3-board { padding-top: 96px; } }
.h3-board__in { display: flex; align-items: stretch; gap: var(--space-2); }
.h3-board__vp { position: relative; flex: 1; min-width: 0; overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none; border-block: 1px solid var(--gray-200); }
.h3-board__vp::-webkit-scrollbar { display: none; }
.h3-board__list { display: flex; width: max-content; }
.h3-g { display: flex; }
.h3-g + .h3-g { border-left: 2px solid var(--gray-900); }
.h3-g__l { display: flex; flex-direction: column; justify-content: center; gap: 2px; width: 96px; padding: 12px 12px 12px 0; font-family: var(--font-display);
  font-weight: var(--fw-medium); font-size: var(--fs-title-sm); line-height: 1.15; color: var(--gray-900); scroll-snap-align: start; }
.h3-g + .h3-g .h3-g__l { padding-left: 16px; }
.h3-g__s { font-family: var(--font-text); font-weight: var(--fw-regular); font-size: var(--fs-meta); color: var(--gray-600); }
.h3-g__list { display: flex; }
.h3-bo { border-left: 1px solid var(--gray-200); scroll-snap-align: start; }
.h3-bo__a { display: flex; flex-direction: column; gap: 6px; width: 184px; height: 100%; padding: 10px 16px 12px; }
.h3-bo__top { display: flex; flex-wrap: wrap; gap: 0 8px; min-height: 20px; font-size: var(--fs-meta); line-height: 1.4; color: var(--gray-600); }
.h3-bo__st { color: var(--gray-900); font-weight: var(--fw-medium); }
.h3-bo__h { color: var(--gray-900); font-variant-numeric: tabular-nums; }
.h3-bo__rows { display: grid; gap: 4px; margin-top: auto; }
.h3-bo__row { display: grid; grid-template-columns: 20px minmax(0, 1fr) auto; align-items: center; gap: 8px; min-height: 24px; color: var(--gray-700); font-size: var(--fs-ui); line-height: 1.2; }
.h3-bo__row.is-win { color: var(--gray-900); }
.h3-bo__crest { width: 20px; height: 20px; object-fit: contain; }
.h3-bo__crest--none { display: block; border-radius: var(--radius-round); background: var(--gray-100); }
.h3-bo__n { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.h3-bo__g { font-size: 1.5rem; line-height: 1; min-width: 1ch; text-align: right; }
@media (hover: hover) and (pointer: fine) { .h3-bo__a:hover { background: var(--gray-50); } .h3-bo__a:hover .h3-bo__n { text-decoration: underline; text-underline-offset: 3px; } }
.h3-bo__a:focus-visible { outline-offset: -2px; }
.h3-board__in { flex-wrap: wrap; }
.h3-board__vp { flex-basis: 100%; }
.h3-board__ctl { display: flex; flex-basis: 100%; justify-content: flex-end; }
.h3-board__ctl .icon-btn { display: none; }
@media (min-width: 768px) {
  .h3-board__in { flex-wrap: nowrap; }
  .h3-board__vp { flex-basis: 0; }
  .h3-board__ctl { display: grid; flex-basis: auto; grid-template-columns: auto auto; align-content: center; justify-items: end; gap: 8px; }
  .h3-board__ctl .icon-btn { display: inline-grid; }
  .h3-board__all { grid-column: 1 / -1; }
}

/* ===== 2 · Hero «Día de partido» (sin cajas) ===== */
.h3-hero { padding-top: var(--space-4); }
.h3-hero__grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--space-5) var(--grid-gap); }
.h3-match { display: grid; align-content: start; gap: var(--space-2); min-width: 0; }
.h3-match__meta { display: flex; flex-wrap: wrap; gap: 0 10px; font-size: var(--fs-meta); line-height: 1.4; color: var(--gray-600); }
.h3-state { color: var(--gray-900); font-weight: var(--fw-medium); }
.h3-score__rows { display: grid; border-top: 1px solid var(--gray-200); }
.h3-score__row { display: grid; grid-template-columns: 40px minmax(0, 1fr) auto; align-items: center; gap: var(--space-2); padding-block: 4px;
  border-bottom: 1px solid var(--gray-200); }
.h3-score__crest { width: 40px; height: 40px; object-fit: contain; }
.h3-score__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: clamp(1.5rem, 1.2rem + 1.2vw, 2.25rem); line-height: 1.1; letter-spacing: -.02em; }
.h3-score__n { font-size: clamp(4.5rem, 3.6rem + 3.6vw, 7.5rem); line-height: .86; color: var(--gray-600); }
.h3-jr .h3-score__row.is-win .h3-score__n { color: var(--junior-600); }
.h3-match__h { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: clamp(1.75rem, 1.4rem + 1.4vw, 2.5rem); line-height: 1.08;
  letter-spacing: -.02em; text-wrap: balance; }
.h3-facts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-block: 1px solid var(--gray-200); }
.h3-fact { display: grid; align-content: start; gap: 2px; padding: 12px 12px 12px 0; }
.h3-fact + .h3-fact { padding-left: 12px; border-left: 1px solid var(--gray-200); }
.h3-fact__n { font-size: clamp(2.25rem, 1.9rem + 1.4vw, 3.25rem); line-height: .95; }
.h3-fact__l { font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-700); }
.h3-acts { display: flex; align-items: center; gap: var(--space-1) var(--space-3); padding-top: var(--space-1); }
.h3-acts .btn--wide { flex: 1 1 auto; width: auto; }
@media (min-width: 768px) { .h3-acts { flex-wrap: wrap; } .h3-acts .btn--wide { flex: none; } }
.h3-jr .h3-sq--jr { background: var(--junior-600); }

.h3-show { display: grid; align-content: start; gap: var(--space-2); min-width: 0; }
/* El reproductor: 16:9 verdadero; el iframe (o la portada sin JS) al 100 %, sin recorte; controles nativos de YouTube */
.h3-frame { position: relative; }
.h3-frame > :is(iframe, .h3-poster) { position: relative; display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; border: 0; border-radius: var(--radius-media); overflow: hidden; background: var(--pk-hondo); }
.h3-poster__img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h3 .h3-poster .play { top: 50%; bottom: auto; left: 50%; translate: -50% -50%; background: var(--pk-marino); }
.h3-show__h { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: clamp(1.75rem, 1.35rem + 1.6vw, 2.75rem); line-height: 1.04;
  letter-spacing: -.02em; text-wrap: balance; }
.h3-show__h a { display: block; min-height: var(--touch-min); }
.h3-tira { padding: 0 .12em; background: var(--pk-celeste); color: var(--pk-marino); }
.h3-show__acts { display: flex; }
.h3-arc { display: grid; gap: var(--space-1); }
.h3-arc .h3-sub { font-size: var(--fs-title-sm); }
.h3-arc__l { border-top: 1px solid var(--gray-200); }
.h3-arc__i { display: grid; grid-template-columns: 88px minmax(0, 1fr) auto; align-items: baseline; gap: 4px 16px; padding: 12px 0; border-bottom: 1px solid var(--gray-200);
  font-size: var(--fs-ui); line-height: 1.4; }
.h3-arc__d { color: var(--gray-600); font-size: var(--fs-meta); }
.h3-arc__dur { font-variant-numeric: tabular-nums; color: var(--gray-600); font-size: var(--fs-meta); }

.h3-table { min-width: 0; }
.h3-ladder { position: relative; overflow-x: auto; scrollbar-width: thin; }
.h3-lt--h { display: none; width: 100%; border-collapse: collapse; }
.h3-lt--h th { width: 64px; padding: 8px 8px 8px 0; text-align: left; font-size: var(--fs-meta); font-weight: var(--fw-regular); color: var(--gray-600); }
.h3-lt--h abbr { text-decoration: none; }
.h3-lt--h td { padding: 8px; text-align: left; vertical-align: top; }
.h3-lt--h tr + tr :is(th, td) { border-top: 1px solid var(--gray-200); }
.h3-lt--h .h3-lt__pos td { font-size: 2rem; line-height: 1; color: var(--gray-600); }
.h3-lt--h .h3-lt__team td { font-size: var(--fs-meta); line-height: 1.25; }
.h3-lt--h .h3-lt__team td span { display: block; margin-top: 6px; }
.h3-lt__crest { width: 28px; height: 28px; object-fit: contain; }
.h3-lt--h .h3-lt__pts td { font-size: 2.25rem; line-height: 1; }
.h3-lt--h td.is-cut { border-right: 2px solid var(--gray-900); }
.h3-lt--h td.is-jr { background: var(--card-soft); }
.h3-lt--h .h3-lt__pos td.is-jr { border-radius: var(--radius-media) var(--radius-media) 0 0; color: var(--gray-900); }
.h3-lt--h .h3-lt__pts td.is-jr { border-radius: 0 0 var(--radius-media) var(--radius-media); }
.h3-lt--v { width: 100%; border-collapse: collapse; }
.h3-lt--v :is(th, td) { padding: 8px 8px 8px 0; border-bottom: 1px solid var(--gray-200); text-align: left; font-weight: var(--fw-regular); }
.h3-lt--v thead th { font-size: var(--fs-meta); color: var(--gray-600); }
.h3-lt--v thead th:first-child { padding-left: 8px; }
.h3-lt--v abbr { text-decoration: none; }
.h3-lt--v thead th:last-child, .h3-lv__pts { text-align: right; padding-right: 8px; }
.h3-lv__pos { width: 48px; padding-left: 8px; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1; color: var(--gray-600); font-variant-numeric: tabular-nums; }
.h3-lv__team { display: flex; align-items: center; gap: 10px; min-height: 28px; font-size: var(--fs-body); }
.h3-lv__team .h3-lt__crest { width: 24px; height: 24px; }
.h3-lv__pts { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; line-height: 1; font-variant-numeric: tabular-nums; }
.h3-lt--v tr.is-cut :is(th, td) { border-bottom: 2px solid var(--gray-900); }
.h3-lt--v tr.is-jr :is(th, td) { background: var(--card-soft); border-bottom: 0; }
.h3-lt--v tr.is-jr .h3-lv__pos { border-radius: var(--radius-media) 0 0 var(--radius-media); color: var(--gray-900); }
.h3-lt--v tr.is-jr .h3-lv__pts { border-radius: 0 var(--radius-media) var(--radius-media) 0; }
.h3-src { margin-top: var(--space-1); }

@media (min-width: 768px) {
  .h3-hero__grid { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h3-match, .h3-show, .h3-table { grid-column: 1 / -1; }
  .h3-match { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h3-match > :is(.h3-kick, .h3-match__meta) { grid-column: 1 / -1; }
  .h3-match > .h3-score { grid-column: 1; grid-row: 3 / span 2; }
  .h3-match > :is(.h3-match__h, .h3-facts, .h3-acts) { grid-column: 2; }
  .h3-acts .btn--wide { width: auto; }
}
@media (min-width: 1024px) {
  .h3-hero__grid { column-gap: var(--grid-gap-lg); row-gap: var(--space-6); }
  .h3-match { grid-column: 1 / span 5; grid-template-columns: minmax(0, 1fr); }
  .h3-match > :is(.h3-kick, .h3-match__meta, .h3-score, .h3-match__h, .h3-facts, .h3-acts) { grid-column: 1; grid-row: auto; }
  .h3-show { grid-column: 6 / span 7; }
  .h3-table { grid-column: 1 / -1; }
  .h3-lt--h { display: table; }
  .h3-lt--v { display: none; }
  .h3-lt--h th { width: 80px; }
}

/* ===== 3 · Carriles por jornada y líneas de tiempo ===== */
.h3-lanes { display: grid; gap: var(--space-5) var(--grid-gap-lg); }
.h3-lane__h { display: grid; grid-template-columns: auto 1fr; grid-template-areas: "k n" "s n"; align-items: end; column-gap: var(--space-2);
  justify-content: start; margin-bottom: var(--space-2); }
.h3-lane__k { grid-area: k; font-size: var(--fs-meta); font-weight: var(--fw-medium); color: var(--gray-600); line-height: 1.3; }
.h3-lane__s { grid-area: s; font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-md); line-height: 1.2; }
.h3-lane__n { grid-area: n; font-size: clamp(4rem, 3.4rem + 2.4vw, 6rem); line-height: .8; color: var(--brand-600); }
.h3-tl { position: relative; display: grid; }
.h3-tl__i { display: grid; grid-template-columns: 112px minmax(0, 1fr); gap: 4px var(--space-2); padding: var(--space-2) 0 var(--space-2); border-top: 1px solid var(--gray-200); }
.h3-tl__when { display: grid; align-content: start; gap: 2px; font-size: var(--fs-meta); line-height: 1.35; color: var(--gray-600); }
.h3-tl__when > :first-child { color: var(--gray-900); font-weight: var(--fw-medium); font-variant-numeric: tabular-nums; }
.h3-tl__when::before { content: ""; width: 8px; height: 8px; margin-bottom: 6px; background: var(--brand-600); }
.h3-tl__b { display: grid; align-content: start; gap: var(--space-1); min-width: 0; }
.h3-tl__h { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-md); line-height: 1.22; letter-spacing: -.01em; text-wrap: pretty; }
.h3-tl__d { font-size: var(--fs-ui); line-height: 1.5; color: var(--gray-700); }
.h3-tl__ph { display: block; border-radius: var(--radius-media); overflow: hidden; aspect-ratio: 16 / 9; background: var(--gray-100); }
.h3-tl__img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h3-tl__cr { display: none; }
@media (max-width: 599px) {
  .h3-tl__i.has-ph { grid-template-columns: minmax(0, 1fr); }
  .h3-tl__i.has-ph .h3-tl__when { grid-template-columns: auto auto 1fr; align-items: center; gap: 8px; }
  .h3-tl__i.has-ph .h3-tl__when::before { margin: 0; }
}
.h3-tl__i.has-ph .h3-tl__h { font-size: var(--fs-title-lg); }
@media (min-width: 600px) {
  .h3-tl__i:has(.h3-tl__cr) .h3-tl__b { grid-template-columns: minmax(0, 1fr) 40px; }
  .h3-tl__cr { display: block; grid-column: 2; grid-row: 1; }
  .h3-tl__crest { width: 40px; height: 40px; object-fit: contain; }
}
@media (min-width: 1024px) {
  .h3-lanes { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h3-lane:first-child { grid-column: 1 / span 7; }
  .h3-lane:last-child { grid-column: 8 / span 5; }
  .h3-lane:first-child .h3-tl__i.has-ph .h3-tl__b { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: var(--grid-gap-lg); }
  .h3-lane:first-child .h3-tl__i.has-ph .h3-tl__ph { grid-column: 2; grid-row: 1 / span 3; }
  .h3-lane:last-child .h3-tl__i.has-ph .h3-tl__b { grid-template-columns: minmax(0, 1fr) 152px; column-gap: var(--space-2); }
  .h3-lane:last-child .h3-tl__i.has-ph .h3-tl__ph { grid-column: 2; grid-row: 1 / span 3; aspect-ratio: 1 / 1; }
  .h3-lane:last-child .h3-tl__i.has-ph .h3-tl__h { font-size: var(--fs-title-md); }
}

/* ===== 4 · Junior FC ===== */
.h3-club__grid { display: grid; gap: var(--space-4) var(--grid-gap-lg); }
.h3-next { display: grid; align-content: start; gap: var(--space-2); }
.h3-next__l { font-size: var(--fs-meta); font-weight: var(--fw-medium); color: var(--gray-700); }
.h3-next__dv { display: grid; grid-template-columns: auto 1fr; grid-template-areas: "d w" "d m" "d h"; column-gap: var(--space-2); align-items: end; }
.h3-next__d { grid-area: d; font-size: clamp(6rem, 5rem + 4vw, 9rem); line-height: .78; }
.h3-jr .h3-next__d { color: var(--junior-600); }
.h3-next__dw { grid-area: w; font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-lg); line-height: 1.1; }
.h3-next__m { grid-area: m; font-size: var(--fs-ui); color: var(--gray-700); }
.h3-next__h { grid-area: h; font-size: 2rem; line-height: 1; }
.h3-next__teams { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 12px; padding-block: 12px; border-block: 1px solid var(--gray-200); }
.h3-next__tm { display: inline-flex; align-items: center; gap: 8px; font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-md); }
.h3-next__crest { width: 32px; height: 32px; object-fit: contain; }
.h3-next__x { color: var(--gray-600); font-size: var(--fs-meta); }
.h3-next__venue { font-size: var(--fs-ui); color: var(--gray-700); }
.h3-spon { display: grid; gap: 6px; margin-top: var(--space-2); }
.h3-spon__l, .h3-ad__l { font-size: var(--fs-meta); color: var(--gray-600); }
.h3-spon__f { display: grid; gap: 4px; padding: var(--space-2) var(--space-3); border-radius: var(--radius-card); background: var(--card-soft); color: var(--brand-700); }
.h3-spon__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-sm); color: var(--gray-900); }
.h3-spon__s, .h3-ad__s { font-size: var(--fs-meta); color: var(--gray-600); font-variant-numeric: tabular-nums; }
.h3-spon__c, .h3-ad__c { display: inline-flex; align-items: center; gap: 4px; min-height: var(--touch-min); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h3-feat { display: grid; gap: var(--space-2); }
.h3-feat__ph { border-radius: var(--radius-media); overflow: hidden; aspect-ratio: 3 / 2; background: var(--gray-100); }
.h3-feat__img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h3-feat__b { display: grid; align-content: start; gap: var(--space-1); }
.h3-feat__h { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-lead); line-height: 1.08; letter-spacing: -.02em; text-wrap: balance; }
.h3-feat__d { font-size: var(--fs-standfirst); line-height: 1.5; color: var(--gray-700); }
.h3-jr .h3-tag--jr { background: var(--junior-600); color: var(--white); }
.h3-jr .h3-tl__when::before { background: var(--junior-600); }
@media (min-width: 768px) {
  .h3-feat { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h3-tl--grid { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h3-tl--grid .h3-tl__i { grid-template-columns: minmax(0, 1fr); }
  .h3-next { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
  .h3-next > :is(.h3-next__l, .h3-next__date) { grid-column: 1; }
  .h3-next > :is(.h3-next__vs, .h3-next__venue, .btn, .h3-spon) { grid-column: 2; }
  .h3-next > .h3-next__vs { grid-row: 1 / span 2; align-self: end; }
  .h3-next .btn--wide { width: 100%; justify-content: space-between; }
}
@media (min-width: 1024px) {
  .h3-club__grid { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h3-next { grid-column: 1 / span 4; grid-row: 1 / span 2; grid-template-columns: minmax(0, 1fr); }
  .h3-next > :is(.h3-next__l, .h3-next__date, .h3-next__vs, .h3-next__venue, .btn, .h3-spon) { grid-column: 1; grid-row: auto; align-self: auto; }
  .h3-feat, .h3-tl--grid { grid-column: 5 / span 8; }
}

/* ===== 5 · El show de las mañanas (banda marino del paquete) ===== */
.h3-pk { margin-top: var(--section-gap); padding-block: var(--space-6); background: var(--pk-marino); color: var(--white); clip-path: TORN; }
.h3-pk__in { position: relative; }
.h3-pk :where(a, button, [tabindex]):focus-visible { outline-color: var(--white); }
.h3-pk .h3-head { border-top-color: var(--white); position: relative; z-index: 1; }
.h3-pk__tools { display: flex; align-items: center; gap: var(--space-4); }
.h3-pk__marks { display: none; align-items: center; gap: var(--space-3); }
.h3-pk__grid { display: grid; gap: var(--space-5) var(--grid-gap-lg); }
.h3-pk__who { display: grid; align-content: start; gap: var(--space-2); }
.h3-pk__ph { position: relative; border-radius: var(--radius-media); overflow: hidden; aspect-ratio: 16 / 10; background: var(--pk-hondo); }
.h3-pk__img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h3-pk__name { position: absolute; left: 12px; bottom: 12px; padding: 4px 12px; background: var(--pk-marino); color: var(--white); font-size: var(--fs-meta); font-weight: var(--fw-medium); }
.h3-pk__when { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-lg); line-height: 1.3; }
.h3-pk__strip { padding: 0 .16em; background: var(--pk-celeste); color: var(--pk-marino); white-space: nowrap; }
.h3-days { display: flex; gap: 6px; }
.h3-day { display: grid; place-items: center; width: 40px; height: 40px; border-radius: var(--radius-round); background: var(--pk-azul); color: var(--white); font-size: var(--fs-meta); }
.h3-day.is-on { background: var(--white); color: var(--pk-marino); }
.h3-day abbr { text-decoration: none; }
.h3-sub--pk { display: flex; align-items: center; gap: 12px; color: var(--white); }
.h3-diag { flex: none; width: 48px; height: 24px; }
.h3-pk__how { display: grid; align-content: start; gap: var(--space-3); }
.h3-axis { display: grid; border-top: 2px solid var(--pk-celeste); }
.h3-slot { display: grid; grid-template-columns: 72px minmax(0, 1fr); gap: 2px var(--space-2); padding: 12px 0; border-bottom: 1px solid var(--pk-azul); }
.h3-slot__t { grid-row: 1 / span 2; font-size: 2rem; line-height: 1; color: var(--pk-celeste); }
.h3-slot__h { font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.3; }
.h3-slot__d { font-size: var(--fs-meta); line-height: 1.4; color: var(--brand-100); }
.h3-pk__rows { display: grid; gap: var(--space-4); }
.h3-pk__row { display: grid; align-content: start; gap: var(--space-1); }
.h3-pk__big { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-lg); line-height: 1.2; text-wrap: balance; }
.h3-pk__small { font-size: var(--fs-ui); line-height: 1.45; color: var(--brand-100); }
.h3-where { display: grid; border-top: 1px solid var(--pk-azul); }
.h3-w { display: grid; grid-template-columns: 40px minmax(0, 1fr) auto; align-items: center; gap: 12px; min-height: 64px; padding-block: 8px; border-bottom: 1px solid var(--pk-azul); }
.h3-w__i { display: grid; place-items: center; width: 40px; height: 40px; border-radius: var(--radius-round); background: var(--pk-azul); }
.h3-w__b { display: grid; gap: 2px; }
.h3-w__t { font-size: var(--fs-body); font-weight: var(--fw-medium); }
.h3-w__d { font-size: var(--fs-meta); color: var(--brand-100); }
.h3-w > .icon { color: var(--brand-300); }
@media (hover: hover) and (pointer: fine) { .h3-w:hover .h3-w__t { text-decoration: underline; text-underline-offset: 3px; } }
.h3-note--pk { color: var(--brand-100); }
@media (min-width: 768px) {
  .h3-axis { grid-template-columns: repeat(4, minmax(0, 1fr)); }
  .h3-slot { grid-template-columns: minmax(0, 1fr); align-content: start; padding: 12px 16px 0 0; border-bottom: 0; }
  .h3-slot__t { grid-row: auto; font-size: 2.5rem; }
  .h3-pk__rows { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); }
}
@media (min-width: 1024px) {
  .h3-pk { padding-block: var(--space-10); }
  .h3-pk__marks { display: flex; }
  .h3-pk__grid { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h3-pk__who { grid-column: 1 / span 5; }
  .h3-pk__how { grid-column: 6 / span 7; }
}

/* ===== 6 · Shorts ===== */
.h3-sh__tools { display: flex; align-items: center; gap: var(--space-1); }
.h3-sh__arrows { display: flex; gap: 6px; }
.h3-sh.is-static .h3-sh__arrows { display: none; }
.h3-sh__vp { position: relative; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; margin: 0 -4px; padding: 4px; }
.h3-sh__vp::-webkit-scrollbar { display: none; }
.h3-sh__track { display: flex; gap: var(--grid-gap); }
.h3-sh__i { flex: 0 0 min(62%, 240px); scroll-snap-align: start; }
.h3-sh__c { display: grid; gap: 8px; }
.h3-sh__ph { border-radius: var(--radius-media); overflow: hidden; aspect-ratio: 9 / 16; background: var(--gray-100); }
.h3-sh__img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h3-sh__dur { font-size: 1.75rem; line-height: 1; color: var(--brand-600); }
.h3-sh__t { font-size: var(--fs-ui); font-weight: var(--fw-medium); line-height: 1.35; }
.h3-sh__foot { display: flex; align-items: center; gap: var(--space-2); margin-top: var(--space-2); }
.h3-segs { flex: 1; display: flex; gap: 4px; }
.h3-seg { flex-basis: 0; height: 4px; background: var(--brand-100); }
.h3-seg.is-on { background: var(--gray-900); }
.h3-sh__total { font-size: 1.25rem; white-space: nowrap; }
@media (min-width: 1024px) { .h3-sh__i { flex-basis: calc((100% - 4 * var(--grid-gap)) / 5); } }

/* ===== 7 · Selección | Mercado ===== */
.h3-split { display: grid; gap: 0 var(--grid-gap-lg); }
.h3-sel { --sel-300: #FCD116; }
.h3-sel .h3-sq--sel { background: var(--sel-300); }
.h3-sel .h3-tag--sel { background: var(--sel-300); color: var(--gray-900); }
.h3-sel .h3-tl__when::before { background: var(--sel-300); }
.h3-sel__feat { display: grid; gap: var(--space-2); margin-bottom: var(--space-2); }
.h3-sel__ph { border-radius: var(--radius-media); overflow: hidden; aspect-ratio: 2 / 1; background: var(--gray-100); }
.h3-sel__img { width: 100%; height: 100%; object-fit: cover; object-position: var(--focus, 50% 50%); }
.h3-sel__b { display: grid; align-content: start; gap: var(--space-1); }
.h3-sel__h { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-lg); line-height: 1.15; letter-spacing: -.01em; text-wrap: balance; }
.h3-sel__next { display: flex; align-items: center; gap: 12px; margin-top: var(--space-1); padding-top: 12px; border-top: 1px solid var(--gray-200); }
.h3-sel__crest { width: 32px; height: 40px; object-fit: contain; }
.h3-sel__nx { display: grid; font-size: var(--fs-meta); color: var(--gray-600); }
.h3-sel__nt { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-md); color: var(--gray-900); }
.h3-tl--sel .h3-tl__i.has-ph .h3-tl__b { grid-template-columns: minmax(0, 1fr) 120px; column-gap: var(--space-2); }
.h3-tl--sel .h3-tl__i.has-ph .h3-tl__ph { grid-column: 2; grid-row: 1; aspect-ratio: 4 / 3; }
.h3-tl--sel .h3-tl__i.has-ph .h3-tl__h { font-size: var(--fs-title-md); }
@media (min-width: 768px) { .h3-sel__feat { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--grid-gap-lg); } .h3-sel__ph { aspect-ratio: 4 / 3; } }

.h3-mkt__t { width: 100%; border-collapse: collapse; }
.h3-mkt__t tr { border-top: 1px solid var(--gray-200); }
.h3-mkt__t tr:last-child { border-bottom: 1px solid var(--gray-200); }
.h3-mkt__t :is(th, td) { padding: 12px 12px 12px 0; text-align: left; vertical-align: top; font-weight: var(--fw-regular); }
.h3-mkt__p { display: inline-flex; align-items: center; min-height: var(--touch-min); margin-block: -10px -4px; font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-sm); }
.h3-mkt__r { display: flex; flex-wrap: wrap; align-items: center; gap: 4px; font-size: var(--fs-meta); color: var(--gray-600); }
.h3-mkt__r .icon { color: var(--gray-600); }
.h3-mkt__d { font-size: var(--fs-meta); color: var(--gray-600); white-space: nowrap; text-align: right; padding-right: 0; }
.h3-mkt__t td.h3-mkt__d { padding-right: 0; text-align: right; }
.h3-st { display: inline-flex; align-items: center; gap: 6px; font-size: var(--fs-meta); white-space: nowrap; }
.h3-st__m { width: 10px; height: 10px; background: var(--gray-900); }
.h3-st--talks .h3-st__m { border-radius: var(--radius-round); background: var(--brand-600); }
.h3-st--rumor .h3-st__m { border-radius: var(--radius-round); background: var(--gray-200); }
.h3-tl--tight { margin-top: var(--space-2); }
.h3-mkt__foot { display: grid; gap: var(--space-2); margin-top: var(--space-2); }
.h3-mkt__foot .h3-note { margin-top: 0; }
.h3-ad { display: grid; gap: 6px; margin-top: var(--space-4); }
.h3-ad__f { display: grid; place-content: center; justify-items: center; gap: 4px; width: 100%; max-width: 300px; aspect-ratio: 300 / 250;
  border-radius: var(--radius-card); background: var(--card-soft); color: var(--brand-700); }
.h3-ad__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-sm); color: var(--gray-900); }
@media (min-width: 768px) { .h3-mkt__foot { grid-template-columns: minmax(0, 1fr) auto; align-items: center; } .h3-mkt__foot .btn--wide { width: auto; } }
@media (min-width: 1024px) {
  .h3-split { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .h3-split > .h3-sel { grid-column: 1 / span 7; }
  .h3-split > .h3-mkt { grid-column: 8 / span 5; }
}

/* ===== 8 · Europa | Exterior ===== */
.h3-pair { display: grid; gap: 0 var(--grid-gap-lg); }
.h3-lead { display: grid; gap: var(--space-2); padding-bottom: var(--space-2); }
.h3-lead__img { width: 100%; aspect-ratio: 2 / 1; object-fit: cover; object-position: var(--focus, 50% 50%); border-radius: var(--radius-media); }
.h3-lead__b { display: grid; gap: var(--space-1); }
.h3-tl__k { font-size: var(--fs-meta); color: var(--gray-600); }
.h3-lead__h { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: var(--fs-title-lg); line-height: 1.15; letter-spacing: -.01em; text-wrap: balance; }
.h3-lead__d { font-size: var(--fs-ui); line-height: 1.5; color: var(--gray-700); }
.h3-rows { border-top: 1px solid var(--gray-200); }
.h3-row { display: grid; grid-template-columns: 112px minmax(0, 1fr); gap: var(--space-2); padding-block: var(--space-2); border-bottom: 1px solid var(--gray-200); }
.h3-row__img, .h3-row__vid { width: 112px; aspect-ratio: 16 / 9; object-fit: cover; object-position: var(--focus, 50% 50%); border-radius: 12px; }
.h3-row__vid { display: grid; place-items: center; background: var(--card-soft); color: var(--brand-600); }
.h3-row__vid .icon { width: 24px; height: 24px; }
.h3-row__b { display: grid; align-content: start; gap: 4px; }
.h3-row__h { font-size: var(--fs-body); font-weight: var(--fw-medium); line-height: 1.35; }
.h3-place { display: inline-flex; align-items: center; gap: 2px; }
.h3-credits { margin-top: var(--space-4); }
@media (min-width: 1024px) { .h3-pair { grid-template-columns: repeat(2, minmax(0, 1fr)); } }

/* Pauta de cierre y pie (de la Home): rótulos a 14 px como mínimo */
.h3-page .ad-slot--cierre :is(.ad-slot__label, .ad-slot__size, .ad-slot__cta), .h3-page .site-footer :is(.ally__role, .allies__legal) { font-size: var(--fs-meta); }
'''

MOTION = '''
@media (prefers-reduced-motion: no-preference) {
  .h3-seg { transition: opacity var(--dur-base) var(--ease-out); }
  .h3 .h3-poster .play { transition: transform var(--dur-base) var(--ease-out); }
  .h3 .h3-poster:hover .play { transform: scale(1.06); }
  .h3-sh__img, .h3-feat__img, .h3-tl__img, .h3-lead__img { transition: transform var(--dur-slow) var(--ease-out); }
  .h3-hit:hover :is(.h3-sh__img, .h3-feat__img, .h3-tl__img, .h3-lead__img) { transform: scale(1.03); }
}
'''


# ============================================================================ composición
def page():
    main = ('<h1 class="visually-hidden">Portada de Habla Deportes</h1>\n<div class="h3">\n'
            + board() + hero() + futbol() + junior() + show() + shorts()
            + '<div class="container h3-split">\n' + seleccion() + mercado() + '</div>\n'
            + temas() + '</div>\n')
    m0 = SRC.index('<main id="contenido"')
    pre = SRC[:m0] + '<main id="contenido" class="site-main" tabindex="-1">\n<!-- HOME, dirección 3 «Marcador» (propuesta, gen_home_3.py): banda de marcador · hero «Día de partido» (Junior, video, tabla) ·\n     Fútbol colombiano por jornada · Junior FC · El show de las mañanas · Shorts · Selección | Mercado · Europa | Exterior -->\n'
    post = SRC[SRC.index("</main>"):]
    out = pre + main + post
    out = out.replace("<body>", '<body class="h3-page">', 1)
    out = re.sub(r"<title>.*?</title>", "<title>Home «Marcador» (opción 3)</title>", out, count=1)
    out = out.replace('<link rel="canonical" href="https://habladeportes.co/">', '<meta name="robots" content="noindex">')
    css = (CSS + MOTION).replace("TORN", TORN)
    out = out.replace("</head>", f"  <style>{css}  </style>\n</head>", 1)
    out = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', out)
    return out, main, css


# ============================================================================ comprobaciones (fallan el build)
ALLOWED_HEX = {v.upper() for v in PKG.values()} | {SEL_HEX}
BORDER_OK = re.compile(r"^(0|none|(1px|2px) solid var\(--(gray-200|gray-900|white|pk-azul|pk-celeste)\)|1px|2px)$")


def rules(css):
    flat = re.sub(r"@media[^{]*\{|@supports[^{]*\{", "", css)
    return [(s.strip(), d) for s, d in re.findall(r"([^{}]+)\{([^{}]*)\}", flat)]


def zone_ok(sel, zone):
    return all(p.strip().startswith(zone) or p.strip().startswith(".h3-page " + zone) for p in sel.split(","))


def check_css(css):
    low = css.lower()
    for bad in ("uppercase", "small-caps", "italic", "oblique", "bold", "fw-bold", "fw-black", "fw-semibold", "gradient(", "blur(", "backdrop-filter",
                "drop-shadow", "text-shadow", "box-shadow", "mix-blend", "rgba(", "hsla(", "color-mix", "#000", "font-style"):
        need(bad not in low, f"«{bad}» en el CSS")
    need(not re.search(r"[—–]", css), "raya larga en el CSS")
    for hx in re.findall(r"#[0-9A-Fa-f]{3,8}\b", css):
        need(hx.upper() in ALLOWED_HEX, f"color fuera de tokens y del paquete: {hx}")
    for sel, decl in rules(css):
        if "junior-" in decl or "btn--jr" in sel:
            need(zone_ok(sel, ".h3-jr"), f"rojo de Junior fuera de su módulo: {sel}")
        if "--sel-" in decl or SEL_HEX.lower() in decl.lower():
            need(zone_ok(sel, ".h3-sel"), f"amarillo de Selección fuera de su módulo: {sel}")
        for prop, val in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", decl):
            v = val.strip()
            need("!important" not in v, f"!important: {sel}")
            if prop == "font-weight":
                need(v in ("400", "500", "var(--fw-regular)", "var(--fw-medium)"), f"peso {v}: {sel}")
            if prop == "font-size":
                ok = (v.startswith("var(--fs-") and v != "var(--fs-label)") or (v.endswith("rem") and float(v[:-3]) >= .875) \
                    or (v.startswith("clamp(") and float(re.match(r"clamp\(([\d.]+)rem", v).group(1)) >= .875)
                need(ok, f"texto < 14 px: {sel} {v}")
            if prop.startswith("border") and "radius" not in prop and "collapse" not in prop and "spacing" not in prop:
                need(prop in ("border-top-color",) and v in ("var(--gray-200)", "var(--white)") or bool(BORDER_OK.match(v)) or prop.endswith("-width"),
                     f"borde que no es un filete neutro: {sel} {prop}: {v}")
            if "filter" in prop:
                need(prop == "filter" and v == "none", f"filtro: {sel}")
            if prop.startswith("outline"):
                need("focus" in sel or v in ("0", "none") or "var(--white)" == v, f"contorno fuera del foco: {sel}")
            if prop in ("transform", "scale", "rotate", "translate", "clip-path") and ("h3-frame" in sel or "iframe" in sel):
                raise ErrorDeDiseno(f"el reproductor se gira, escala o recorta: {sel}")
            if prop == "transition":
                need(all(p.strip().split(" ")[0] in ("transform", "opacity") for p in v.split(",")), f"transición de otra propiedad: {v}")
    outside = css.replace(MOTION, "")
    need("transition" not in outside and "animation" not in outside and "@keyframes" not in outside, "movimiento fuera del bloque con movimiento permitido")
    # El reproductor: una sola regla que lo dimensiona, 16:9 verdadero al 100 %
    scr = [d for s, d in rules(css) if s == ".h3-frame > :is(iframe, .h3-poster)"]
    need(len(scr) == 1, "falta la regla de la pantalla del reproductor")
    decl = dict((k.strip(), v.strip()) for k, v in re.findall(r"([a-z-]+)\s*:\s*([^;]+)", scr[0]))
    need(decl.get("width") == "100%" and decl.get("height") == "auto" and decl.get("aspect-ratio") == "16 / 9", f"el reproductor no es 16:9 al 100 %: {decl}")
    for s, d in rules(css):
        if ("iframe" in s or "h3-frame" in s) and s != ".h3-frame > :is(iframe, .h3-poster)" and re.search(r"(width|height|inset|aspect-ratio|padding)\s*:", d):
            raise ErrorDeDiseno(f"otra regla dimensiona el reproductor: {s}")


def check_html(out, main):
    visible = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", "", out, flags=re.S)
    need(not re.search(r"[—–]", visible), "raya larga (— o –) en la página")
    need(not re.search(r"[—–]", main), "raya larga en el marcado propio")
    for bad in ("<b>", "<b ", "<strong", "<em>", "<em ", "<i>", "<i ", "font-weight", "text-transform"):
        need(bad not in main, f"«{bad}» en el marcado")
    for st in re.findall(r'style="([^"]*)"', main):
        need(re.fullmatch(r"(--focus: [^;]+|flex-grow: \d+)", st.strip()), f"estilo en línea no permitido: {st}")
    # Una sola h1, ganchos del reproductor
    need(len(re.findall(r"<h1[\s>]", out)) == 1, "la página debe tener una sola h1")
    need(re.search(r'<div class="h3-frame" data-hero-player data-video="[^"]+" data-channel="[^"]+"><a class="h3-poster" href="[^"]+" data-hero-poster>', main),
         "la portada del video no es hija directa del reproductor (main.js §8)")
    need(main.count("data-hero-player") == 1, "más de un reproductor")
    # Rojo y amarillo solo en sus módulos
    jr_zone = re.findall(r'<section class="[^"]*\bh3-jr\b.*?</section>\n', main, flags=re.S)
    sel_zone = re.findall(r'<section class="[^"]*\bh3-sel\b.*?</section>\n', main, flags=re.S)
    rest = main
    for z in jr_zone + sel_zone:
        rest = rest.replace(z, "")
    for cls in ("btn--jr", "h3-sq--jr", "h3-tag--jr"):
        need(cls not in rest, f"«{cls}» fuera de un módulo de Junior")
    for cls in ("h3-sq--sel", "h3-tag--sel", "sel-300"):
        need(cls not in rest, f"«{cls}» fuera del módulo de Selección")
    need(len(jr_zone) == 2 and len(sel_zone) == 1, "zonas de color inesperadas")
    # Mayúsculas sostenidas en el texto visible
    tx = Texts()
    tx.feed(main)
    for n in tx.nodes:
        caps = [w for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{3,}\b", n) if w not in ("FIFA",)]  # siglas propias, no estilo
        need(not caps, f"mayúsculas sostenidas: «{n}»")
    # Todo el texto (y los textos alternativos y etiquetas) sale de la Home actual
    for n in tx.nodes:
        need(home_has(n) or re.fullmatch(r"[·\s]*", n), f"texto que no está en la Home: «{n}»")
    for tag, k, v in tx.attrs:
        need(home_has(v), f"{k} que no está en la Home: «{v}» ({tag})")
    # Fotos una sola vez (escudos y logos aparte)
    seen = {}
    for src in re.findall(r'<img[^>]+src="([^"]+)"', main):
        nm = src.rsplit("/", 1)[-1]
        if nm.startswith(("escudo-", "logo-")) or "/aliados/" in src:
            continue
        seen[nm] = seen.get(nm, 0) + 1
    for nm, c in seen.items():
        need(c == 1, f"la foto {nm} sale {c} veces")
    # Enlaces: nunca href="#"; anclas internas que existen; archivos que existen
    need('href="#"' not in out, 'hay un href="#"')
    ids = set(re.findall(r'\bid="([^"]+)"', out))
    for href in re.findall(r'\bhref="([^"]+)"', out):
        if href.startswith(("http", "mailto:", "tel:", "data:")):
            continue
        if href.startswith("#"):
            need(href[1:] in ids, f"ancla rota: {href}")
            continue
        f = (OUT_DIR / href.split("#")[0].split("?")[0]).resolve()
        need(f.exists(), f"enlace roto: {href}")
    for src in re.findall(r'\bsrc="([^"]+)"', out):
        if src.startswith(("http", "data:")):
            continue
        need((OUT_DIR / src.split("?")[0]).resolve().exists(), f"imagen o guion que no existe: {src}")
    for nm in re.findall(r'href="#i-([a-z0-9-]+)"', out):
        need(f'id="i-{nm}"' in out, f"icono {nm} sin símbolo en el sprite")


# ============================================================================ contraste (pares declarados)
HEX = {"white": "#FFFFFF", "brand-50": "#EDF2F7", "brand-100": "#D8E3ED", "brand-300": "#9FBAD3", "brand-600": "#294D6E", "brand-700": "#203E5A",
       "brand-800": "#183148", "brand-900": "#0F2133", "gray-50": "#F4F6F8", "gray-600": "#52606D", "gray-700": "#3B4856", "gray-900": "#111C27",
       "junior-600": "#C8202F", "junior-700": "#A5192A", "sel-300": SEL_HEX, **PKG}


def lum(h):
    h = h.lstrip("#")
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def cr(a, b):
    x, y = sorted((lum(HEX[a]), lum(HEX[b])))
    return (y + .05) / (x + .05)


PAIRS = [("texto", "gray-900", "white", 4.5), ("bajadas", "gray-700", "white", 4.5), ("meta", "gray-600", "white", 4.5),
         ("meta sobre hover de boleta", "gray-600", "gray-50", 4.5), ("rótulo de fecha brand-600 (cifra grande)", "brand-600", "white", 3),
         ("cifra roja de Junior (grande)", "junior-600", "white", 3), ("botón de Junior", "white", "junior-600", 4.5), ("etiqueta Crónica", "white", "junior-600", 4.5),
         ("etiqueta Convocatoria", "gray-900", "sel-300", 4.5), ("tabla: columna de Junior", "gray-900", "brand-50", 4.5), ("tabla: meta en azul suave", "gray-600", "brand-50", 4.5),
         ("pauta: enlace", "brand-700", "brand-50", 4.5), ("banda: texto", "white", "pk-marino", 4.5), ("banda: secundario", "brand-100", "pk-marino", 4.5),
         ("banda: horas celestes (grandes)", "pk-celeste", "pk-marino", 3), ("banda: palabra sobre tira celeste", "pk-marino", "pk-celeste", 4.5),
         ("titular: «nadie» sobre tira celeste", "pk-marino", "pk-celeste", 4.5), ("banda: días apagados", "white", "pk-azul", 4.5),
         ("banda: días con programa", "pk-marino", "white", 4.5), ("banda: botón secundario", "brand-700", "brand-100", 4.5),
         ("play sobre la portada", "white", "pk-marino", 4.5), ("cabecera", "white", "brand-800", 4.5), ("enlace de acción", "brand-700", "white", 4.5),
         ("Shorts: duración brand-600", "brand-600", "white", 4.5)]


# ============================================================================ medición en Chrome sin ventana
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTHS = (1440, 1024, 768, 375)
MEASURE_JS = r"""<script>
window.addEventListener('load', function () { setTimeout(function () {
  var de = document.documentElement, W = de.clientWidth, res = {vw: innerWidth, cw: W, sw: de.scrollWidth, over: [], small: [], tiny: [], low: [], frame: null};
  function vis(el) { var r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return null;
    for (var a = el; a && a !== document.body; a = a.parentElement) { var s = getComputedStyle(a);
      if (s.display === 'none' || s.visibility === 'hidden' || (s.position === 'absolute' && s.clip === 'rect(0px, 0px, 0px, 0px)') || a.hidden) return null;
      if (a.classList && (a.classList.contains('visually-hidden') || a.classList.contains('menu-sheet') || a.classList.contains('mega') || a.classList.contains('skip-link'))) return null; }
    return r; }
  function name(el) { return el.tagName.toLowerCase() + '.' + (el.className && el.className.baseVal === undefined ? el.className : '').toString().split(' ').slice(0, 2).join('.'); }
  function scrolls(el) { for (var a = el.parentElement; a && a !== document.body; a = a.parentElement) { var ox = getComputedStyle(a).overflowX; if (ox === 'auto' || ox === 'scroll' || ox === 'hidden' || ox === 'clip') return true; } return false; }
  function rgb(c) { var m = c.match(/[\d.]+/g); return m ? m.map(Number) : [0, 0, 0, 0]; }
  function L(c) { var f = function (v) { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); }
  function bg(el) { for (var a = el; a; a = a.parentElement) { var c = rgb(getComputedStyle(a).backgroundColor); if (c.length < 4 || c[3] > 0) return c; } return [255, 255, 255]; }
  var scope = document.querySelectorAll('main *, .site-header .masthead *, footer *, .ad-slot *');
  scope.forEach(function (el) {
    var r = vis(el); if (!r) return;
    if ((r.right > W + 1 || r.left < -1) && !scrolls(el)) res.over.push(name(el) + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
    var own = Array.prototype.some.call(el.childNodes, function (n) { return n.nodeType === 3 && n.textContent.trim(); });
    if (own) { var s = getComputedStyle(el), fs = parseFloat(s.fontSize);
      if (fs < 14) res.small.push(name(el) + ' ' + fs + 'px «' + el.textContent.trim().slice(0, 30) + '»');
      if (el.closest('main') && !el.closest('a.h3-poster')) { var fg = rgb(s.color), b = bg(el), l1 = L(fg), l2 = L(b), ratio = (Math.max(l1, l2) + .05) / (Math.min(l1, l2) + .05);
        var need = fs >= 24 ? 3 : 4.5; if (ratio < need - .01) res.low.push(name(el) + ' ' + ratio.toFixed(2) + ' «' + el.textContent.trim().slice(0, 24) + '»'); } }
    if (el.matches('a, button, [role=button], summary, input, select') && el.closest('main')) {
      if (r.width < 43.5 || r.height < 43.5) {
        var hit = el.closest('.h3-hit'); var hr = hit ? hit.getBoundingClientRect() : null;
        if (!(hr && hr.width >= 44 && hr.height >= 44)) res.tiny.push(name(el) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height) + ' «' + el.textContent.trim().slice(0, 24) + '»'); } }
  });
  var fr = document.querySelector('.h3-frame'), ch = fr && fr.firstElementChild;
  if (ch) { var a = fr.getBoundingClientRect(), b = ch.getBoundingClientRect(); res.frame = {tag: ch.tagName, fw: a.width, w: b.width, h: b.height}; }
  var pre = document.createElement('pre'); pre.id = 'medidas'; pre.textContent = JSON.stringify(res); document.body.appendChild(pre);
}, 300); });
</script>
"""


def measure(out):
    if os.environ.get("SIN_NAVEGADOR") == "1":
        print("aviso: medición en Chrome saltada (SIN_NAVEGADOR=1)")
        return []
    need(Path(CHROME).exists(), "no encuentro Chrome para medir (o usa SIN_NAVEGADOR=1)")
    tmp, wrap = OUT_DIR / "_medir-home-3.html", OUT_DIR / "_medir-home-3-marco.html"
    tmp.write_text(out.replace("</body>", MEASURE_JS + "</body>", 1), encoding="utf-8")
    report = []
    try:
        for w in WIDTHS:
            url = tmp.resolve().as_uri() + "?envivo=no"
            if w < 500:  # Chrome sin ventana no baja de 500 px: se mide dentro de un iframe de ese ancho
                wrap.write_text(f'<!doctype html><meta charset="utf-8"><body style="margin:0"><iframe id="f" src="{tmp.name}?envivo=no" style="width:{w}px;height:900px;border:0">'
                                '</iframe><script>var t=setInterval(function(){var d=document.getElementById("f").contentDocument;var m=d&&d.getElementById("medidas");'
                                'if(m){clearInterval(t);var p=document.createElement("pre");p.id="medidas";p.textContent=m.textContent;document.body.appendChild(p);}},100);</script>',
                                encoding="utf-8")
                url = wrap.resolve().as_uri()
            dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--no-first-run",
                                  f"--window-size={max(w, 500)},900", "--virtual-time-budget=6000", "--dump-dom", url],
                                 capture_output=True, text=True, timeout=120).stdout
            m = re.search(r'<pre id="medidas">(.*?)</pre>', dom, flags=re.S)
            need(m, f"no pude medir a {w} px")
            d = json.loads(H.unescape(m.group(1)))
            report.append((w, d))
    finally:
        for f in (tmp, wrap):
            if f.exists():
                f.unlink()
    problems = []
    for w, d in report:
        f = d["frame"]
        if d["sw"] > d["cw"]:
            problems.append(f"{w} px: desborde horizontal {d['sw']} > {d['cw']}")
        problems += [f"{w} px: fuera del ancho {x}" for x in d["over"]]
        problems += [f"{w} px: texto < 14 px {x}" for x in d["small"]]
        problems += [f"{w} px: objetivo < 44 px {x}" for x in d["tiny"]]
        problems += [f"{w} px: contraste bajo {x}" for x in d["low"]]
        if not (f and abs(f["w"] - f["fw"]) <= 1 and abs(f["w"] * 9 / 16 - f["h"]) <= 1.5):
            problems.append(f"{w} px: el reproductor no es 16:9 al 100 % {f}")
    need(not problems, "medición en Chrome:\n  " + "\n  ".join(problems))
    return report


if __name__ == "__main__":
    for where, a, b, minimum in PAIRS:
        need(cr(a, b) >= minimum, f"contraste {where}: {cr(a, b):.2f}")
    out, main, css = page()
    check_css(css)
    check_html(out, main)
    OUT.write_text(out, encoding="utf-8")
    fotos = ", ".join(sorted(set(re.findall(r"assets/img/((?!escudo-)[a-z0-9-]+)\.webp", main))))
    print(f"ok {OUT.relative_to(ROOT.parent)}  (fotos: {fotos})")
    for w, d in measure(out):
        f = d["frame"]
        print(f"  {w:>4} px: sin desborde ({d['sw']}/{d['cw']}), texto >= 14 px, objetivos >= 44 px, contraste AA; reproductor {f['tag'].lower()} {f['w']:.0f} x {f['h']:.0f} (16:9)")
    if "--tabla" in sys.argv:
        for where, a, b, minimum in PAIRS:
            print(f"  {where:44} {a:>10} sobre {b:<10} {cr(a, b):5.2f}:1 (mín. {minimum})")
