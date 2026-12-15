"""Página Junior FC (T2, hub de equipo): bloque rojo con el próximo partido, noticias, partidos en tarjetas, plantilla con
filtro por posición, clasificación y videos. Datos de ejemplo (data-ejemplo.json) y de Datafactory. Estilos en pages.css
(«Junior FC · página»); filtro de la plantilla en main.js. Anclas #partidos y #plantilla: las enlazan otras páginas."""
import portada as P
import componentes as C
from datos import D, equipo, fecha, hora
from nucleo import e, escudo

SIL = ('<svg class="jp-j__sil" viewBox="0 0 120 150" aria-hidden="true" focusable="false"><circle cx="60" cy="52" r="26" fill="currentColor"/>'
       '<path d="M10 150c0-34 22-54 50-54s50 20 50 54z" fill="currentColor"/></svg>')
GRUPOS = [("porteros", "Porteros", ("Portero",)), ("defensas", "Defensas", ("Central", "Lateral derecho", "Lateral izquierdo")),
          ("medios", "Medios", ("Volante", "Volante mixto", "Volante creativo", "Volante de contención")),
          ("delanteros", "Delanteros", ("Extremo", "Extremo derecho", "Extremo izquierdo", "Delantero", "Centro delantero"))]


def _th(titulo, hid, href=None, texto=None):
    b = P.boton(texto, href, "btn--secondary") if href else ""
    return (f'<div class="th"><h2 class="th__h" id="{hid}"><span class="th__tab">{e(titulo)}</span></h2>'
            f'<span class="th__rule" aria-hidden="true"></span>{b}</div>')


def _sec(inner, hid, ancla="", clase=""):
    a = f' id="{ancla}"' if ancla else ""
    return f'<section{a} class="jp-sec {clase}" aria-labelledby="{hid}"><div class="container">{inner}</div></section>'


def proximo_partido(club, rival, etiqueta, cuando, href="junior.html#partidos"):
    """Tarjeta del próximo partido de la portada de un equipo (plantilla compartida con la Selección)."""
    return (f'<div class="jf-next jp-next"><p class="hm-band-jr">Próximo partido</p><p class="jf-next__vs"><span class="visually-hidden">{e(etiqueta)}</span>'
            f'<span class="hm-sticker hm-sticker--sm" aria-hidden="true">{escudo(club, "hm-sticker__img")}</span><span class="jf-next__x" aria-hidden="true">vs.</span>'
            f'<span class="hm-sticker hm-sticker--sm" aria-hidden="true">{escudo(rival, "hm-sticker__img")}</span></p>'
            f'<div class="jf-next__b"><p class="jf-next__t">{e(etiqueta)}</p><p class="jf-next__m">{cuando}</p></div>'
            f'<a class="btn btn--primary btn--on-dark btn--end" href="{href}">Ver la previa{P.ico("arrow-right")}</a></div>')


def hero_equipo(bloque, club, titulo, lede, enlaces, proximo, hid):
    """PLANTILLA de portada de equipo: bloque de color hasta arriba con escudo, h1, línea de resumen, tres botones y la tarjeta del próximo partido.
    bloque: «hm-jr» (rojo) o «hm-sel» (amarillo); enlaces: [(texto, href)]."""
    nav = "".join(P.boton(t, h, "btn--primary btn--on-dark", colapsa=False) for t, h in enlaces)
    return (f'<section class="hm-blk {bloque} jp-hero" aria-labelledby="{hid}"><div class="container"><div class="jp-hero__g"><div class="jp-hero__t">'
            f'<span class="hm-sticker hm-sticker--lg">{escudo(club, "hm-sticker__img")}</span>'
            f'<h1 class="jp-h1" id="{hid}">{e(titulo)}</h1><p class="jp-lede">{lede}</p>'
            f'<div class="jp-hero__nav">{nav}</div></div>{proximo}</div></div></section>')


def _hero():
    pj = P._partido_junior()
    nxt = P.PROXIMO_JUNIOR
    riv = nxt["visitante"] if nxt["local"] == "junior" else nxt["local"]
    rival = equipo(riv)
    f = fecha(nxt["dia"])
    cuando = f'{P.DIAS_LARGO[f.weekday()].capitalize()} {f.day} de {P.MESES_LARGO[f.month - 1]}, {hora(nxt["hora"])} · {e(nxt.get("estadio", ""))}'
    return hero_equipo("hm-jr", "junior", "Junior FC", f'{pj["pos"]}.º en la Liga BetPlay con {pj["pts"]} puntos.',
                       (("Partidos", "#partidos"), ("Plantilla", "#plantilla"), ("Mercado", "mercado.html")),
                       proximo_partido("junior", riv, f'Junior vs. {rival["corto"]}', cuando), "jp-h1")


def _noticias():
    items = [("mercado.html", "junior-plantel-trofeo", "Fichajes", "Junior negocia un extremo con pasado europeo: qué está firmado y qué no", "Hace 8 horas"),
             ("datos.html#posiciones", "junior-trofeo-bandera", "Datos", "Junior, 14.º con 22 puntos: las cuatro cifras que explican su momento", "Hace 11 horas"),
             ("articulo.html", "junior-escudo-bandera", "Junior", "La hinchada también juega: el ambiente que espera al equipo en el Metropolitano", "Ayer"),
             ("articulo.html", "junior-bicampeon", "Junior", "Del título a pelear por los ocho: qué le cambió al equipo este semestre", "Hace 3 horas")]

    def row(it):
        u, k, t, ti, c = it
        return (f'<li class="nw-row"><span class="nw-th">{P.foto(k, "nw-th__img")}</span><div class="nw-row__b"><p class="nw-c">{e(t)}</p>'
                f'<h3 class="nw-row__t"><a class="nw-a" href="{u}">{e(ti)}</a></h3><p class="nw-m">{c}</p></div></li>')
    u, k, t, ti, c = items[0]
    pri = (f'<article class="nw-lead"><div class="nw-lead__win">{P.foto(k, "nw-lead__img")}</div><p class="nw-c">{e(t)}</p>'
           f'<h3 class="nw-lead__t"><a class="nw-a" href="{u}">{e(ti)}</a></h3><p class="nw-m">{c}</p></article>')
    cuerpo = _th("Noticias de Junior", "jp-news", "junior.html#noticias", "Más noticias") + f'<div class="nw-g">{pri}<ol class="nw-list" role="list">{"".join(row(i) for i in items[1:])}</ol></div>'
    return _sec(cuerpo, "jp-news", "noticias")


def tarjeta_partido(p, pasado, club="junior", rotulo=None):
    """Tarjeta de partido (plantilla compartida con la Selección). club: clave del equipo de la página."""
    loc, vis = equipo(p["local"]), equipo(p["visitante"])
    f = fecha(p["dia"])
    cuando = f'{P.DIAS_LARGO[f.weekday()][:3].capitalize()} {f.day} {P.MESES_LARGO[f.month - 1][:3]}'
    if pasado:
        gano = (p["local"] == club and p["gl"] > p["gv"]) or (p["visitante"] == club and p["gv"] > p["gl"])
        emp = p["gl"] == p["gv"]
        est, k = ("Ganó", "g") if gano else ("Empató", "e") if emp else ("Perdió", "p")
        gl, gv, cls = str(p["gl"]), str(p["gv"]), "jp-t"
        pie = f'<span class="jp-t__tag jp-t__tag--{k}">{est}</span>'
    else:
        gl = gv = ""
        cls = "jp-t jp-t--next"
        pie = f'<span class="jp-t__tag jp-t__tag--n">{e(p["hora"])}</span>'

    def eq(k, nm, g):
        return f'<span class="jp-t__r">{escudo(k, "jp-t__c")}<span class="jp-t__n">{e(nm)}</span><span class="jp-t__s">{g}</span></span>'
    return (f'<li class="{cls}"><a class="jp-t__a" href="junior.html#partidos"><span class="jp-t__top"><span>{rotulo or "Fecha " + str(p["fecha"])}</span><span>{cuando}</span></span>'
            f'<span class="jp-t__vs">{eq(p["local"], loc["corto"], gl)}{eq(p["visitante"], vis["corto"], gv)}</span>{pie}</a></li>')


def _partidos():
    pas = list(D["calendario_junior"]["pasados"])[-4:]
    nxt = P.PROXIMO_JUNIOR
    prox = dict(local=nxt["local"], visitante=nxt["visitante"], dia=nxt["dia"], hora=hora(nxt["hora"]), fecha=pas[-1]["fecha"] + 1)
    lis = "".join(tarjeta_partido(p, True) for p in pas) + tarjeta_partido(prox, False)
    cuerpo = (_th("Partidos", "jp-part", "datos.html#resultados", "Calendario completo")
              + f'<ul class="jp-ts" role="list" tabindex="0" aria-label="Últimos resultados y próximo partido">{lis}</ul>')
    return _sec(cuerpo, "jp-part", "partidos", "jp-sec--paper")


def plantilla_jugadores(jugadores, titulo, hid, ancla, nota, boton=None, clase=""):
    """PLANTILLA de jugadores (compartida con la Selección): filtro por posición y tarjetas con la foto sobre fondo blanco.
    jugadores: [{n, nombre, pos}]; boton: (texto, href) opcional en la tira del título."""
    def grupo(j):
        return next(k for k, _, ps in GRUPOS if j["pos"] in ps)
    tabs = '<button class="jp-tab" type="button" data-g="todos" aria-pressed="true">Todos</button>' + "".join(
        f'<button class="jp-tab" type="button" data-g="{k}" aria-pressed="false">{n}</button>' for k, n, _ in GRUPOS)
    lis = "".join(
        f'<li class="jp-j" data-g="{grupo(j)}"><span class="jp-j__win">{SIL}<span class="jp-j__n">{j["n"]}</span></span>'
        f'<span class="jp-j__nm">{e(j["nombre"])}</span><span class="jp-j__p">{e(j["pos"])}</span></li>' for j in jugadores)
    cab = _th(titulo, hid, boton[1], boton[0]) if boton else _th(titulo, hid)
    cuerpo = (cab + f'<div class="jp-tabs" role="group" aria-label="Filtrar por posición" data-jp-tabs>{tabs}</div>'
              f'<ul class="jp-js" role="list">{lis}</ul><p class="jp-note">{nota}</p>')
    return _sec(cuerpo, hid, ancla, clase)


def _plantilla():
    return plantilla_jugadores(D["plantilla_junior"], "Plantilla", "jp-plan", "plantilla",
                               "Imágenes y nombres de ejemplo: aquí irá la foto de cada jugador sobre fondo blanco.")


def _clasificacion():
    cuerpo = _th("Clasificación", "jp-tab", "datos.html#posiciones", "Tabla completa") + C.tabla_posiciones("compacta", filas=5, datos="datafactory")
    return _sec(cuerpo, "jp-tab", "", "jp-sec--paper")


def _videos():
    vs = [("prog-1", "¡Llegó Calvo y suena otro delantero! ¿Sale Paiva de Junior?", "Lun 14 dic"),
          ("prog-2", "Junior y el mercado: lo que se cierra y lo que se cae", "Vie 11 dic"),
          ("prog-3", "El análisis del partido de Junior, sin filtro", "Jue 10 dic")]
    li = "".join(f'<li class="jp-v"><a class="jp-v__a" href="video.html"><span class="jp-v__win">{P.foto(k, "jp-v__img")}<span class="jp-v__play" aria-hidden="true">{P.ico("play-fill")}</span></span>'
                 f'<span class="jp-v__t">{e(t)}</span><span class="nw-m">{d}</span></a></li>' for k, t, d in vs)
    cuerpo = _th("Videos de Junior", "jp-vid", "videos.html", "Ver todos los videos") + f'<ul class="jp-vs" role="list">{li}</ul>'
    return _sec(cuerpo, "jp-vid")


def junior_pagina():
    return f'<div class="jp">{_hero()}{_noticias()}{_partidos()}{_plantilla()}{_clasificacion()}{_videos()}</div>'


REGISTRO_JUNIOR = {"junior_pagina": junior_pagina}
