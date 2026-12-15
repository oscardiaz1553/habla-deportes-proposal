#!/usr/bin/env python3
"""Página Junior FC (T2, hub de equipo): tres propuestas en html/nueva/opciones/junior-a|b|c.html. Se arman sobre junior.html
(cabecera, pie y hojas reales) cambiando solo <main>. Datos de ejemplo de data-ejemplo.json y de Datafactory. No tocan el sitio.
a: bloque rojo de portada con foto, secciones de papel debajo · b: cabecera blanca con escudo, columna principal y lateral (plantilla T2 del brief)
c: bloque rojo compacto y la plantilla en cromos como protagonista."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "nueva-src"))
import nucleo  # noqa: E402
nucleo.P = nucleo.Pagina("junior", {})
import componentes as C  # noqa: E402
import portada as P  # noqa: E402
from datos import D, DF, equipo, fecha, hora  # noqa: E402
from nucleo import e, escudo  # noqa: E402

NUEVA = ROOT / "html" / "nueva"
SRC = (NUEVA / "junior.html").read_text(encoding="utf-8")
M0, M1 = SRC.index("<main"), SRC.index("</main>") + len("</main>")
ico, foto, boton = P.ico, P.foto, P.boton

pj = P._partido_junior()
NXT = P.PROXIMO_JUNIOR
RIV = NXT["visitante"] if NXT["local"] == "junior" else NXT["local"]
RIVAL = equipo(RIV)
_f = fecha(NXT["dia"])
CUANDO = f'{P.DIAS_LARGO[_f.weekday()].capitalize()} {_f.day} de {P.MESES_LARGO[_f.month - 1]}, {hora(NXT["hora"])}'


def th(titulo, hid, href=None, texto=None, oscuro=False):
    b = boton(texto, href, "btn--secondary btn--on-dark" if oscuro else "btn--secondary") if href else ""
    return (f'<div class="th{" th--on-dark" if oscuro else ""}"><h2 class="th__h" id="{hid}"><span class="th__tab">{e(titulo)}</span></h2>'
            f'<span class="th__rule" aria-hidden="true"></span>{b}</div>')


def sec(inner, hid, clase="", dentro=""):
    return f'<section class="jp-sec {clase}" aria-labelledby="{hid}"><div class="container">{inner}</div></section>'


def proximo(oscuro=True):
    cls = "jf-next jp-next" + (" jp-next--card" if oscuro else "")
    return (f'<div class="{cls}"><p class="hm-band-jr">Próximo partido</p><p class="jf-next__vs"><span class="visually-hidden">Junior contra {e(RIVAL["corto"])}</span>'
            f'<span class="hm-sticker hm-sticker--sm" aria-hidden="true">{escudo("junior", "hm-sticker__img")}</span><span class="jf-next__x" aria-hidden="true">vs.</span>'
            f'<span class="hm-sticker hm-sticker--sm" aria-hidden="true">{escudo(RIV, "hm-sticker__img")}</span></p>'
            f'<div class="jf-next__b"><p class="jf-next__t">Junior vs. {e(RIVAL["corto"])}</p><p class="jf-next__m">{CUANDO} · {e(NXT.get("estadio", ""))}</p></div>'
            f'<a class="btn btn--primary btn--on-dark btn--end" href="partido.html">Ver la previa{ico("arrow-right")}</a></div>')


def datos_rapidos():
    return (f'<ul class="hm-facts" role="list"><li><span class="hm-facts__n">{pj["pos"]}.º</span><span class="hm-facts__l">en la tabla</span></li>'
            f'<li><span class="hm-facts__n">{pj["pts"]}</span><span class="hm-facts__l">puntos</span></li>'
            f'<li><span class="hm-facts__n">{pj["dif"]}</span><span class="hm-facts__l">pts del 8.º</span></li></ul>')


def noticias(n=4, lead=True, bicampeon=True):
    items = [("mercado.html", "junior-plantel-trofeo", "Fichajes", "Junior negocia un extremo con pasado europeo: qué está firmado y qué no", "Hace 8 horas"),
             ("datos.html#posiciones", "junior-trofeo-bandera", "Datos", "Junior, 14.º con 22 puntos: las cuatro cifras que explican su momento", "Hace 11 horas"),
             ("articulo.html", "junior-escudo-bandera", "Junior", "La hinchada también juega: el ambiente que espera al equipo en el Metropolitano", "Ayer")]
    if bicampeon:
        items.append(("articulo.html", "junior-bicampeon", "Junior", "Del título a pelear por los ocho: qué le cambió al equipo este semestre", "Hace 3 horas"))
    items = items[:n]
    def row(it):
        u, k, t, ti, c = it
        return (f'<li class="nw-row"><span class="nw-th">{foto(k, "nw-th__img")}</span><div class="nw-row__b"><p class="nw-c">{e(t)}</p>'
                f'<h3 class="nw-row__t"><a class="nw-a" href="{u}">{e(ti)}</a></h3><p class="nw-m">{c}</p></div></li>')
    if lead:
        u, k, t, ti, c = items[0]
        pri = (f'<article class="nw-lead"><div class="nw-lead__win">{foto(k, "nw-lead__img")}</div><p class="nw-c">{e(t)}</p>'
               f'<h3 class="nw-lead__t"><a class="nw-a" href="{u}">{e(ti)}</a></h3><p class="nw-m">{c}</p></article>')
        return f'<div class="nw-g">{pri}<ol class="nw-list" role="list">{"".join(row(i) for i in items[1:])}</ol></div>'
    return f'<ol class="nw-list jp-list" role="list">{"".join(row(i) for i in items)}</ol>'


def fila(p, pasado):
    loc, vis = equipo(p["local"]), equipo(p["visitante"])
    d = C.dia_corto(p["dia"], mayus=False)
    centro = (f'<span class="jp-m__s"><span class="visually-hidden">Resultado: </span>{p["gl"]} - {p["gv"]}</span>' if pasado
              else f'<span class="jp-m__s jp-m__s--h">{e(p["hora"])}</span>')
    gano = pasado and ((p["local"] == "junior" and p["gl"] > p["gv"]) or (p["visitante"] == "junior" and p["gv"] > p["gl"]))
    emp = pasado and p["gl"] == p["gv"]
    est = ('<span class="jp-m__r jp-m__r--g">G</span>' if gano else '<span class="jp-m__r jp-m__r--e">E</span>' if emp else '<span class="jp-m__r">P</span>') if pasado else ""
    return (f'<li class="jp-m"><a class="jp-m__a" href="partido.html"><span class="jp-m__d">{d}<small>Fecha {p["fecha"]}</small></span>'
            f'<span class="jp-m__t"><span class="jp-m__e">{escudo(p["local"], "jp-m__c")}<span>{e(loc["corto"])}</span></span>{centro}'
            f'<span class="jp-m__e jp-m__e--v">{escudo(p["visitante"], "jp-m__c")}<span>{e(vis["corto"])}</span></span></span>{est}</a></li>')


def partidos(hid="jp-part"):
    cal = D["calendario_junior"]
    prox = "".join(fila(p, False) for p in cal["proximos"][:3])
    pas = "".join(fila(p, True) for p in list(reversed(cal["pasados"]))[:5])
    return (th("Partidos", hid, "datos.html#resultados", "Calendario completo")
            + f'<div class="jp-2"><div><h3 class="jp-h3">Próximos</h3><ul class="jp-ml" role="list">{prox}</ul></div>'
            f'<div><h3 class="jp-h3">Resultados</h3><ul class="jp-ml" role="list">{pas}</ul></div></div>')


def plantilla(hid="jp-plan", cromos=False):
    grupos = [("Porteros", ("Portero",)), ("Defensas", ("Central", "Lateral derecho", "Lateral izquierdo")),
              ("Medios", ("Volante", "Volante mixto", "Volante creativo", "Volante de contención")),
              ("Delanteros", ("Extremo", "Extremo derecho", "Extremo izquierdo", "Delantero", "Centro delantero"))]
    cols = []
    for nombre, poss in grupos:
        js = [j for j in D["plantilla_junior"] if j["pos"] in poss]
        if cromos:
            lis = "".join(f'<li class="jp-c"><span class="jp-c__n">{j["n"]}</span><span class="jp-c__b"><span class="jp-c__nm">{e(j["nombre"])}</span><span class="jp-c__p">{e(j["pos"])}</span></span></li>' for j in js)
            cols.append(f'<div class="jp-g"><h3 class="jp-h3">{nombre}</h3><ul class="jp-cs" role="list">{lis}</ul></div>')
        else:
            lis = "".join(f'<li class="jp-p"><span class="jp-p__n">{j["n"]}</span><span class="jp-p__nm">{e(j["nombre"])}</span><span class="jp-p__pos">{e(j["pos"])}</span></li>' for j in js)
            cols.append(f'<div class="jp-g"><h3 class="jp-h3">{nombre}</h3><ul class="jp-pl" role="list">{lis}</ul></div>')
    return (th("Plantilla", hid) + f'<div class="jp-grp">{"".join(cols)}</div>'
            '<p class="jp-note">Plantilla de ejemplo: nombres y dorsales ficticios para la propuesta.</p>')


def videos(hid="jp-vid"):
    vs = [("prog-1", "¡Llegó Calvo y suena otro delantero! ¿Sale Paiva de Junior?", "Lun 14 dic"),
          ("prog-2", "Junior y el mercado: lo que se cierra y lo que se cae", "Vie 11 dic"),
          ("prog-3", "El análisis del partido de Junior, sin filtro", "Jue 10 dic")]
    li = "".join(f'<li class="jp-v"><a class="jp-v__a" href="video.html"><span class="jp-v__win">{foto(k, "jp-v__img")}<span class="jp-v__play" aria-hidden="true">{ico("play-fill")}</span></span>'
                 f'<span class="jp-v__t">{e(t)}</span><span class="nw-m">{d}</span></a></li>' for k, t, d in vs)
    return th("Videos de Junior", hid, "videos.html", "Ver todos los videos") + f'<ul class="jp-vs" role="list">{li}</ul>'


def clasif_mercado():
    return (f'<div class="jp-2 jp-2--top"><div>{th("Clasificación", "jp-tab", "datos.html#posiciones", "Tabla completa")}{C.tabla_posiciones("compacta", filas=5, datos="datafactory")}</div>'
            f'<div>{th("Mercado de fichajes", "jp-mer", "mercado.html", "Ver el mercado")}<ul class="market-list" role="list">{re.search(r"<ul[^>]*>(.*)</ul>", C.mercado(), re.S).group(1) if "<ul" in C.mercado() else ""}</ul></div></div>')


def ficha():
    f = D["ficha_junior"]
    dl = "".join(f'<div><dt>{k}</dt><dd>{e(v)}</dd></div>' for k, v in (("Apodo", f["apodo"]), ("Fundación", f["fundacion"]), ("Estadio", f["estadio"]), ("Colores", f["colores"])))
    return th("El club", "jp-club") + f'<dl class="jp-dl">{dl}</dl>'


def hero_a():
    return (f'<section class="hm-blk hm-jr jp-hero" aria-labelledby="jp-h1"><div class="container"><div class="jp-hero__g"><div class="jp-hero__t">'
            f'<span class="hm-sticker hm-sticker--lg">{escudo("junior", "hm-sticker__img")}</span><p class="hm-band-jr">Liga BetPlay · Fecha {pj["torneo"]["fecha"]}</p>'
            f'<h1 class="jp-h1" id="jp-h1">Junior FC</h1><p class="jp-lede">El Tiburón de Barranquilla: partidos, plantilla, mercado y todo lo que el programa dice del equipo rojiblanco.</p>{datos_rapidos()}</div>'
            f'<div class="jp-hero__f">{foto("junior-bicampeon", "jp-hero__img")}</div></div>{proximo(True)}</div></section>')


def hero_b():
    return (f'<header class="jp-head"><div class="container"><div class="jp-head__g"><div class="jp-head__t"><span class="jp-crest">{escudo("junior", "jp-crest__img")}</span>'
            f'<div><h1 class="jp-h1 jp-h1--b" id="jp-h1">Junior FC</h1><p class="jp-lede jp-lede--b">El Tiburón · Liga BetPlay · {pj["pos"]}.º con {pj["pts"]} puntos</p></div></div>'
            f'<div class="jp-head__n">{proximo(True)}</div></div></div></header>')


def hero_c():
    return (f'<section class="hm-blk hm-jr jp-hero jp-hero--c" aria-labelledby="jp-h1"><div class="container"><div class="jp-hero__c">'
            f'<span class="hm-sticker hm-sticker--lg">{escudo("junior", "hm-sticker__img")}</span><div><h1 class="jp-h1" id="jp-h1">Junior FC</h1>'
            f'<p class="jp-lede">El Tiburón de Barranquilla · {pj["pos"]}.º con {pj["pts"]} puntos</p></div>{proximo(True)}</div></div></section>')


MAIN = '<main id="contenido" class="site-main jp" tabindex="-1">'
NEWS_TH = th("Noticias de Junior", "jp-news", "noticias.html?tema=junior", "Más noticias")
TABLA = f'{th("Clasificación", "jp-tab", "datos.html#posiciones", "Tabla completa")}{C.tabla_posiciones("compacta", filas=5, datos="datafactory")}'
MERCADO = f'{th("Mercado de fichajes", "jp-mer", "mercado.html", "Ver el mercado")}{C.mercado()}'


def tabla_hero():
    return ('<section class="jp-tc" aria-labelledby="jp-tab"><div class="jp-tc__h"><h2 class="jp-tc__t" id="jp-tab">Clasificación</h2>'
            + boton("Tabla completa", "datos.html#posiciones", "btn--secondary", colapsa=False) + '</div>'
            + C.tabla_posiciones("compacta", filas=5, datos="datafactory") + '</section>')


def hero_a2():
    nav = "".join(boton(t, h, "btn--primary btn--on-dark", colapsa=False) for t, h in (("Partidos", "#jp-part"), ("Plantilla", "#jp-plan"), ("Mercado", "mercado.html")))
    return (f'<section class="hm-blk hm-jr jp-hero" aria-labelledby="jp-h1"><div class="container"><div class="jp-hero__g"><div class="jp-hero__t">'
            f'<span class="hm-sticker hm-sticker--lg">{escudo("junior", "hm-sticker__img")}</span>'
            f'<h1 class="jp-h1" id="jp-h1">Junior FC</h1><p class="jp-lede">{pj["pos"]}.º en la Liga BetPlay con {pj["pts"]} puntos.</p>'
            f'<div class="jp-hero__nav">{nav}</div></div>{proximo(True)}</div></div></section>')


def partidos_tabla(hid="jp-part"):
    cal = D["calendario_junior"]
    prox = "".join(fila(p, False) for p in cal["proximos"][:2])
    pas = "".join(fila(p, True) for p in list(reversed(cal["pasados"]))[:3])
    izq = (th("Partidos", hid, "datos.html#resultados", "Calendario") + f'<h3 class="jp-h3">Próximos</h3><ul class="jp-ml" role="list">{prox}</ul>'
           f'<h3 class="jp-h3 jp-h3--sp">Últimos resultados</h3><ul class="jp-ml" role="list">{pas}</ul>')
    der = th("Clasificación", "jp-tab", "datos.html#posiciones", "Tabla completa") + C.tabla_posiciones("compacta", filas=5, datos="datafactory")
    return f'<div class="jp-2 jp-2--top"><div>{izq}</div><div>{der}</div></div>'


def plantilla_acc(hid="jp-plan"):
    grupos = [("Porteros", ("Portero",)), ("Defensas", ("Central", "Lateral derecho", "Lateral izquierdo")),
              ("Medios", ("Volante", "Volante mixto", "Volante creativo", "Volante de contención")),
              ("Delanteros", ("Extremo", "Extremo derecho", "Extremo izquierdo", "Delantero", "Centro delantero"))]
    out = []
    for nombre, poss in grupos:
        js = [j for j in D["plantilla_junior"] if j["pos"] in poss]
        lis = "".join(f'<li class="jp-p"><span class="jp-p__n">{j["n"]}</span><span class="jp-p__nm">{e(j["nombre"])}</span><span class="jp-p__pos">{e(j["pos"])}</span></li>' for j in js)
        out.append(f'<details class="jp-acc"><summary><span class="jp-acc__t">{nombre}</span><span class="jp-acc__n">{len(js)} jugadores</span></summary><ul class="jp-pl" role="list">{lis}</ul></details>')
    return th("Plantilla", hid) + f'<div class="jp-accs">{"".join(out)}</div><p class="jp-note">Plantilla de ejemplo: nombres y dorsales ficticios.</p>'


def tarjeta(p, pasado):
    loc, vis = equipo(p["local"]), equipo(p["visitante"])
    f = fecha(p["dia"])
    cuando = f'{P.DIAS_LARGO[f.weekday()][:3].capitalize()} {f.day} {P.MESES_LARGO[f.month - 1][:3]}'
    if pasado:
        gano = (p["local"] == "junior" and p["gl"] > p["gv"]) or (p["visitante"] == "junior" and p["gv"] > p["gl"])
        emp = p["gl"] == p["gv"]
        est, k = ("Ganó", "g") if gano else ("Empató", "e") if emp else ("Perdió", "p")
        gl, gv = str(p["gl"]), str(p["gv"])
        pie = f'<span class="jp-t__tag jp-t__tag--{k}">{est}</span>'
        cls = "jp-t"
    else:
        gl = gv = ""
        pie = f'<span class="jp-t__tag jp-t__tag--n">{e(p["hora"])}</span>'
        cls = "jp-t jp-t--next"
    def fila_eq(k, nm, g):
        return f'<span class="jp-t__r">{escudo(k, "jp-t__c")}<span class="jp-t__n">{e(nm)}</span><span class="jp-t__s">{g}</span></span>'
    return (f'<li class="{cls}"><a class="jp-t__a" href="partido.html"><span class="jp-t__top"><span>Fecha {p["fecha"]}</span><span>{cuando}</span></span>'
            f'<span class="jp-t__vs">{fila_eq(p["local"], loc["corto"], gl)}{fila_eq(p["visitante"], vis["corto"], gv)}</span>{pie}</a></li>')


def partidos_cards(hid="jp-part"):
    cal = D["calendario_junior"]
    pas = list(cal["pasados"])[-4:]
    nxt = dict(local=NXT["local"], visitante=NXT["visitante"], dia=NXT["dia"], hora=hora(NXT["hora"]), fecha=pas[-1]["fecha"] + 1)
    lis = "".join(tarjeta(p, True) for p in pas) + tarjeta(nxt, False)
    return (th("Partidos", hid, "datos.html#resultados", "Calendario completo")
            + f'<ul class="jp-ts" role="list" tabindex="0" aria-label="Últimos resultados y próximo partido">{lis}</ul>')


SIL = ('<svg class="jp-j__sil" viewBox="0 0 120 150" aria-hidden="true" focusable="false"><circle cx="60" cy="52" r="26" fill="currentColor"/>'
       '<path d="M10 150c0-34 22-54 50-54s50 20 50 54z" fill="currentColor"/></svg>')
GRUPOS = [("porteros", "Porteros", ("Portero",)), ("defensas", "Defensas", ("Central", "Lateral derecho", "Lateral izquierdo")),
          ("medios", "Medios", ("Volante", "Volante mixto", "Volante creativo", "Volante de contención")),
          ("delanteros", "Delanteros", ("Extremo", "Extremo derecho", "Extremo izquierdo", "Delantero", "Centro delantero"))]


def plantilla_cards(hid="jp-plan"):
    def grupo(j):
        return next(k for k, _, ps in GRUPOS if j["pos"] in ps)
    tabs = '<button class="jp-tab" type="button" data-g="todos" aria-pressed="true">Todos</button>' + "".join(
        f'<button class="jp-tab" type="button" data-g="{k}" aria-pressed="false">{n}</button>' for k, n, _ in GRUPOS)
    lis = "".join(
        f'<li class="jp-j" data-g="{grupo(j)}"><span class="jp-j__win">{SIL}<span class="jp-j__n">{j["n"]}</span></span>'
        f'<span class="jp-j__nm">{e(j["nombre"])}</span><span class="jp-j__p">{e(j["pos"])}</span></li>' for j in D["plantilla_junior"])
    js = ("<script>document.querySelectorAll('.jp-tabs').forEach(function(t){var l=t.parentNode.querySelector('.jp-js');t.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;"
          "t.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});"
          "l.querySelectorAll('.jp-j').forEach(function(c){c.hidden=b.dataset.g!=='todos'&&c.dataset.g!==b.dataset.g})})})</script>")
    return (th("Plantilla", hid) + f'<div class="jp-tabs" role="group" aria-label="Filtrar por posición">{tabs}</div>'
            f'<ul class="jp-js" role="list">{lis}</ul><p class="jp-note">Imágenes y nombres de ejemplo: aquí irá la foto de cada jugador sobre fondo blanco.</p>{js}')


def tabla_bloque():
    return th("Clasificación", "jp-tab", "datos.html#posiciones", "Tabla completa") + C.tabla_posiciones("compacta", filas=5, datos="datafactory")


def pagina_a():
    return (MAIN + hero_a2() + sec(NEWS_TH + noticias(4, True, True), "jp-news")
            + sec(partidos_cards(), "jp-part", "jp-sec--paper")
            + sec(plantilla_cards(), "jp-plan")
            + sec(tabla_bloque(), "jp-tab", "jp-sec--paper")
            + sec(videos(), "jp-vid") + '</main>')


def pagina_b():
    return (MAIN + hero_b() + '<div class="container jp-cols"><div class="jp-main">'
            + f'<section aria-labelledby="jp-news">{NEWS_TH}{noticias(4, False, True)}</section>'
            + f'<section aria-labelledby="jp-vid">{videos()}</section><section aria-labelledby="jp-part">{partidos()}</section>'
            + f'<section aria-labelledby="jp-plan">{plantilla()}</section></div>'
            + f'<aside class="jp-side" aria-label="Datos de Junior"><section aria-labelledby="jp-tab">{TABLA}</section>'
            + f'<section aria-labelledby="jp-mer">{MERCADO}</section><section aria-labelledby="jp-club">{ficha()}</section></aside></div></main>')


def pagina_c():
    return (MAIN + hero_c() + sec(plantilla(cromos=True), "jp-plan", "jp-sec--paper") + sec(NEWS_TH + noticias(4, True, True), "jp-news")
            + sec(partidos(), "jp-part", "jp-sec--paper") + sec(f'<div class="jp-2 jp-2--top"><div>{TABLA}</div><div>{MERCADO}</div></div>', "jp-tab")
            + sec(videos(), "jp-vid", "jp-sec--paper") + sec(ficha(), "jp-club") + '</main>')


CSS = """
.jp { --jp-gap: clamp(40px, 5vw, 72px); }
.jp-sec { padding-block: var(--jp-gap); }
.jp-sec--paper { background: var(--card-soft); }
.jp .th { margin-bottom: var(--space-5); }
.jp-h1 { margin: var(--space-2) 0 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: clamp(3rem, 8vw, 6rem); line-height: .95; color: var(--white); }
.jp-lede { margin: var(--space-2) 0 var(--space-4); max-width: 46ch; font-size: 1.125rem; color: var(--white); }
/* el rojo llega hasta arriba: la cabecera flota encima, como en la portada */
html[data-page="junior"] .site-main { padding-top: 0; }
html[data-page="junior"] .site-header .masthead__inner { background: transparent; transition: height var(--dur-base) var(--ease-out), background-color var(--dur-base) var(--ease-out); }
html[data-page="junior"] .site-header:not(.is-compact) .primary-nav__link[aria-current]::before { background: var(--brand-900); }
html[data-page="junior"] .site-header.is-compact .masthead__inner { background: var(--brand-800); }
.jp-hero { padding-block: calc(var(--space-8) + 88px) var(--space-8); }
.jp-hero__g { display: grid; gap: var(--space-5); align-items: center; }
.jp-hero__t { display: grid; justify-items: start; }
.jp-hero__img { display: block; width: 100%; aspect-ratio: 3/2; object-fit: cover; border-radius: var(--radius-card); }
.jp-hero .jp-next { margin-top: 0; grid-template-columns: minmax(0, 1fr); justify-items: start; min-width: 0; padding: var(--space-5); }
.jp-next { display: grid; gap: var(--space-3); align-items: center; }
.jp-next--card { padding: var(--space-4); border-radius: var(--radius-card); background: var(--junior-600); color: var(--white); }
.jp-next .jf-next__vs { margin: 0; }
.jp-hero__c { display: grid; gap: var(--space-4); align-items: center; }
.jp-hero--c .jp-lede { margin-bottom: 0; }
@media (min-width: 900px) {
  .jp-hero__g { grid-template-columns: 6fr 5fr; gap: var(--space-8); }
  .jp-hero__c { grid-template-columns: auto 1fr minmax(0, 520px); gap: var(--space-6); }
}
.jp-2 { display: grid; gap: var(--space-6); }
.jp-2--top { align-items: start; }
@media (min-width: 900px) { .jp-2 { grid-template-columns: 1fr 1fr; gap: var(--space-8); } }
.jp-h3 { margin: 0 0 var(--space-2); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; }
.jp-ml { display: grid; margin: 0; padding: 0; list-style: none; }
.jp-m { border-bottom: 1px solid var(--line, rgb(9 35 60 / .2)); }
.jp-m__a { display: grid; grid-template-columns: 76px 1fr auto; gap: var(--space-2); align-items: center; min-height: 64px; padding: var(--space-2) 0; color: inherit; text-decoration: none; }
.jp-m__d { display: grid; font-size: var(--fs-meta); text-transform: capitalize; } .jp-m__d small { font-size: .875rem; opacity: .8; }
.jp-m__t { display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); gap: var(--space-2); align-items: center; }
.jp-m__e { display: flex; align-items: center; gap: 8px; } .jp-m__e--v { justify-content: flex-end; flex-direction: row-reverse; }
.jp-m__c { width: 28px; height: 28px; object-fit: contain; }
.jp-m__s { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.375rem; } .jp-m__s--h { font-family: var(--font-text); font-size: .9375rem; }
.jp-m__r { display: grid; place-items: center; width: 28px; height: 28px; border-radius: 50%; background: var(--card-soft); font-size: .875rem; }
.jp-m__r--g { background: var(--brand-700); color: var(--white); }
.jp-sec--paper .jp-m__r { background: var(--white); } .jp-sec--paper .jp-m__r--g { background: var(--brand-700); }
.jp-grp { display: grid; gap: var(--space-6); }
@media (min-width: 700px) { .jp-grp { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (min-width: 1100px) { .jp-grp { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.jp-pl { display: grid; margin: 0; padding: 0; list-style: none; }
.jp-p { display: grid; grid-template-columns: 40px 1fr; align-items: baseline; gap: 4px 8px; min-height: 48px; padding: 10px 0; border-bottom: 1px solid rgb(9 35 60 / .2); }
.jp-p__n { font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.5rem; color: var(--junior-700); }
.jp-p__pos { grid-column: 2; font-size: var(--fs-meta); opacity: .85; }
.jp-cs { display: grid; gap: var(--space-1); margin: 0; padding: 0; list-style: none; }
.jp-c { display: grid; grid-template-columns: 64px 1fr; align-items: center; gap: var(--space-2); padding: 10px 14px; border-radius: var(--radius-media); background: var(--white); }
.jp-c__n { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 2.5rem; line-height: 1; color: var(--junior-700); text-align: center; }
.jp-c__b { display: grid; } .jp-c__p { font-size: var(--fs-meta); opacity: .85; }
.jp-note { margin: var(--space-4) 0 0; font-size: var(--fs-meta); }
.jp-vs { display: grid; gap: var(--space-4); margin: 0; padding: 0; list-style: none; }
@media (min-width: 700px) { .jp-vs { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.jp-v__a { display: grid; gap: var(--space-1); color: inherit; text-decoration: none; }
.jp-v__win { position: relative; display: block; overflow: hidden; border-radius: var(--radius-media); }
.jp-v__img { display: block; width: 100%; aspect-ratio: 16/9; object-fit: cover; }
.jp-v__play { position: absolute; inset: auto 12px 12px auto; display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; background: var(--brand-700); color: var(--white); }
.jp-v__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.375rem; line-height: 1.1; }
.jp-dl { display: grid; gap: var(--space-3); margin: 0; }
@media (min-width: 700px) { .jp-club .jp-dl { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.jp-dl dt { font-size: var(--fs-meta); opacity: .85; } .jp-dl dd { margin: 2px 0 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-size: 1.25rem; }
.jp-club { color: var(--white); } .jp-club .jp-dl dt, .jp-club .jp-dl dd { color: var(--white); } .jp-club { padding-block: var(--jp-gap); }

.jp-hero__nav { display: flex; flex-wrap: wrap; gap: var(--space-2); margin-top: var(--space-2); }
.jp-hero .jp-next { margin-top: 0; grid-template-columns: minmax(0, 1fr); justify-items: start; min-width: 0; padding: var(--space-5); }
.jp-hero__g > * { min-width: 0; }
.jp-h3--sp { margin-top: var(--space-5); }
.jp-accs { display: grid; border-top: 1px solid rgb(9 35 60 / .2); }
.jp-acc { border-bottom: 1px solid rgb(9 35 60 / .2); }
.jp-acc summary { display: flex; align-items: center; justify-content: space-between; gap: var(--space-3); min-height: 64px; cursor: pointer; list-style: none; }
.jp-acc summary::-webkit-details-marker { display: none; }
.jp-acc__t { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.5rem; }
.jp-acc__n { margin-left: auto; font-size: var(--fs-meta); }
.jp-acc summary::after { content: ""; flex: none; width: 10px; height: 10px; border-right: 2px solid currentColor; border-bottom: 2px solid currentColor; transform: rotate(45deg); margin: -4px 4px 0 var(--space-2); }
.jp-acc[open] summary::after { transform: rotate(225deg); margin-top: 4px; }
.jp-acc .jp-pl { padding-bottom: var(--space-3); }
@media (min-width: 700px) { .jp-acc .jp-pl { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: var(--space-6); } }
@media (min-width: 1100px) { .jp-acc .jp-pl { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.jp-acc .jp-p { grid-template-columns: 40px 1fr; } .jp-acc .jp-p__pos { grid-column: 2; }
@media (min-width: 900px) { .jp-hero__g { grid-template-columns: 1fr minmax(0, 480px); } }
.jp-m__e { min-width: 0; } .jp-m__e span:last-child { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.jp-m__s { white-space: nowrap; padding-inline: 4px; }
@media (max-width: 599px) {
  .jp-m__a { grid-template-columns: 1fr 28px; row-gap: 2px; }
  .jp-m__d { grid-column: 1 / -1; grid-auto-flow: column; justify-content: start; gap: var(--space-2); }
  .jp-m__d small { opacity: .8; }
  .jp-m__t { grid-column: 1; gap: var(--space-1); } .jp-m__r { grid-column: 2; grid-row: 2; }
}

.jp-ts { max-width: 100%; min-width: 0; display: grid; grid-auto-flow: column; grid-auto-columns: min(78%, 280px); gap: var(--space-3); margin: 0; padding: 0 0 var(--space-2); list-style: none; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: thin; }
.jp-ts > li { scroll-snap-align: start; }
@media (min-width: 1000px) { .jp-ts { grid-auto-flow: row; grid-template-columns: repeat(5, minmax(0, 1fr)); grid-auto-columns: auto; overflow: visible; } }
.jp-t__a { display: grid; gap: var(--space-4); height: 100%; padding: var(--space-4); border-radius: var(--radius-card); background: var(--white); color: inherit; text-decoration: none; }
.jp-t--next .jp-t__a { background: var(--junior-600); color: var(--white); }
.jp-t__top { display: flex; justify-content: space-between; gap: var(--space-2); font-size: var(--fs-meta); }
.jp-t__vs { display: grid; gap: var(--space-2); }
.jp-t__r { display: grid; grid-template-columns: 40px minmax(0, 1fr) auto; align-items: center; gap: var(--space-2); }
.jp-t__c { width: 40px; height: 40px; object-fit: contain; }
.jp-t__n { font-size: 1rem; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.jp-t__s { font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 2rem; line-height: 1; }
.jp-t__tag { justify-self: start; padding: 4px 12px; border-radius: 999px; font-size: .875rem; background: var(--card-soft); color: var(--brand-700); }
.jp-t__tag--g { background: var(--brand-700); color: var(--white); } .jp-t__tag--p { background: var(--junior-700); color: var(--white); }
.jp-t__tag--n { background: var(--brand-900); color: var(--white); }

.jp-tabs { display: flex; flex-wrap: wrap; gap: var(--space-2); margin-bottom: var(--space-5); }
.jp-tab { min-height: 44px; padding: 0 var(--space-3); border: 0; border-radius: 999px; background: var(--card-soft); color: var(--brand-700); font: inherit; font-size: 1rem; cursor: pointer; }
.jp-tab[aria-pressed="true"] { background: var(--brand-700); color: var(--white); }
.jp-js { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--space-3); margin: 0; padding: 0; list-style: none; }
@media (min-width: 700px) { .jp-js { grid-template-columns: repeat(4, minmax(0, 1fr)); gap: var(--space-4); } }
@media (min-width: 1100px) { .jp-js { grid-template-columns: repeat(6, minmax(0, 1fr)); } }
.jp-j { display: grid; align-content: start; gap: 2px; padding: var(--space-2); border-radius: var(--radius-card); background: var(--card-soft); }
.jp-j[hidden] { display: none; }
.jp-j__win { position: relative; display: block; aspect-ratio: 4 / 5; overflow: hidden; border-radius: var(--radius-media); background: var(--white); color: var(--brand-100); margin-bottom: var(--space-2); }
.jp-j__sil { position: absolute; inset: 14% 8% 0; width: 84%; height: 86%; }
.jp-j__n { position: absolute; top: 8px; left: 12px; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 2rem; line-height: 1; color: var(--junior-700); }
.jp-j__nm { padding-inline: var(--space-1); font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.25rem; line-height: 1.1; }
.jp-j__p { padding: 0 var(--space-1) var(--space-1); font-size: var(--fs-meta); }
.jp-narrow { max-width: 760px; }

.jp-hero__l { display: grid; gap: var(--space-5); align-content: start; min-width: 0; }
.jp-hero__g { align-items: center; }
.jp-hero__r { display: grid; gap: var(--space-3); min-width: 0; align-content: center; }
.jp-tc { padding: var(--space-4); border-radius: var(--radius-card); background: var(--white); color: var(--brand-900); }
.jp-tc__h { display: flex; align-items: center; justify-content: space-between; gap: var(--space-2); flex-wrap: wrap; margin-bottom: var(--space-2); }
.jp-tc__t { margin: 0; font-family: var(--font-display); font-weight: var(--fw-medium); font-stretch: 75%; font-size: 1.75rem; line-height: 1; color: var(--brand-700); }
/* b: cabecera blanca y dos columnas */
.jp-head { padding-block: var(--space-8) var(--space-6); }
.jp-head__g { display: grid; gap: var(--space-5); align-items: center; }
.jp-head__t { display: flex; align-items: center; gap: var(--space-4); }
.jp-crest { display: grid; place-items: center; flex: none; width: 96px; height: 96px; border-radius: 50%; background: var(--card-soft); }
.jp-crest__img { width: 68px; height: 68px; object-fit: contain; }
.jp-h1--b { color: var(--brand-700); margin: 0; font-size: clamp(2.75rem, 7vw, 4.5rem); } .jp-lede--b { color: var(--brand-700); margin: 6px 0 0; }
@media (min-width: 900px) { .jp-head__g { grid-template-columns: 1fr minmax(0, 520px); } }
.jp-cols { display: grid; gap: var(--space-8); padding-bottom: var(--jp-gap); }
.jp-main { display: grid; gap: var(--jp-gap); min-width: 0; } .jp-main > *, .jp-side > * { min-width: 0; }
.jp-side .th { flex-wrap: wrap; row-gap: var(--space-2); } .jp-side .th__rule { display: none; } .jp-side .th .btn { margin-left: auto; }
.jp-side { display: grid; gap: var(--space-8); align-content: start; }
@media (min-width: 1100px) { .jp-cols { grid-template-columns: minmax(0, 1fr) 380px; gap: var(--space-10); } .jp-main .jp-grp { grid-template-columns: repeat(2, minmax(0, 1fr)); } .jp-main .jp-2 { grid-template-columns: 1fr; } }
"""


def build(n, html):
    page = SRC[:M0] + html + SRC[M1:]
    ya = set(re.findall(r'<symbol id="i-([^"]+)"', page))
    page = re.sub(r'<svg class="icon-sprite".*?</svg>', lambda m: nucleo.sprite(ya | nucleo.P.iconos), page, count=1, flags=re.S)
    page = re.sub(r"<title>.*?</title>", f"<title>Junior FC ({n})</title>", page, count=1)
    page = page.replace('<link rel="canonical" href="https://habladeportes.co/junior/">', '<meta name="robots" content="noindex">')
    page = page.replace("</head>", f"  <style>{CSS}  </style>\n</head>", 1)
    page = re.sub(r'\b(href|src|action)="(?!#|https?:|//|data:|mailto:|tel:|\.\./|/)([^"]+)"', r'\1="../\2"', page)
    (NUEVA / "opciones" / f"junior-{n}.html").write_text(page, encoding="utf-8")
    print("ok", n, len(page))


if __name__ == "__main__":
    base = set(nucleo.P.iconos)
    for n, f in (("a", pagina_a),):
        nucleo.P = nucleo.Pagina("junior", {})
        nucleo.P.iconos |= base
        build(n, f())
