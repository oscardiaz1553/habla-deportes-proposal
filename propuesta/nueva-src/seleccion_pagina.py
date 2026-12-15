"""Página Selección Colombia (T2 aplicado a la Selección): bloque amarillo hasta arriba con el próximo partido, noticias,
convocatoria resumida, partidos en tarjetas y videos. Datos de ejemplo (calendario_seleccion). Estilos en pages.css
(«Selección · página»). Anclas #convocatoria, #partidos y #noticias: las enlazan otras páginas."""
import portada as P
from datos import D, fecha, hora
from nucleo import e, escudo
from junior_pagina import _th, _sec, plantilla_jugadores, tarjeta_partido

CAL = D["calendario_seleccion"]
NOMBRES = {"colombia": "Colombia", "ecuador": "Ecuador", "uruguay": "Uruguay", "peru": "Perú", "chile": "Chile"}
CONVOCADOS = [("Porteros", 3), ("Defensas", 8), ("Medios", 7), ("Delanteros", 5)]


def _cuando(dia, h=None):
    f = fecha(dia)
    t = f'{P.DIAS_LARGO[f.weekday()].capitalize()} {f.day} de {P.MESES_LARGO[f.month - 1]}'
    return f"{t}, {hora(h)}" if h else t


def _rival(p):
    return p["visitante"] if p["local"] == "colombia" else p["local"]


def _hero():
    """Portada tipo Netflix (la misma tarjeta de Videos): bloque marino, tarjeta con la foto a la derecha disuelta hacia la izquierda,
    título, línea de ficha con el próximo partido y dos botones; abajo a la derecha, los accesos a las secciones."""
    p = CAL["proximos"][0]
    r = _rival(p)
    f = fecha(p["dia"])
    dia = f'{P.DIAS_LARGO[f.weekday()][:3].capitalize()} {f.day} {P.MESES_LARGO[f.month - 1][:3]}'
    chips = "".join(f'<li><a class="sl-chip" href="{h}">{t}</a></li>' for t, h in (("Convocatoria", "#convocatoria"), ("Partidos", "#partidos"), ("Noticias", "#noticias")))
    return ('<section class="hm-blk vd-blk sl-hero" style="--hm-bg: var(--pk-marino)" aria-labelledby="sl-h1"><div class="container"><article class="vd-card">'
            '<div class="vd-card__stage"><div class="vd-card__photo">'
            f'{P.foto("seleccion-tecnico-zona", "vd-card__img", alt="El técnico de la Selección Colombia en la zona técnica")}</div></div>'
            '<div class="vd-card__copy"><h1 class="vd-h1 sl-h1" id="sl-h1">Selección Colombia</h1>'
            f'<p class="vd-meta"><span>Próximo partido</span><span>{dia}</span><span>{e(hora(p["hora"]))}</span></p>'
            f'<p class="vd-desc">Colombia vs. {NOMBRES[r]}: la previa, la convocatoria y lo que se juega en la Fecha FIFA de noviembre.</p>'
            f'<div class="vd-acts"><a class="btn btn--secondary btn--lg btn--end" href="partido.html">Ver la previa{P.ico("arrow-right")}</a>'
            '</div></div>'
            f'<ul class="sl-chips" role="list">{chips}</ul></article></div></section>')


def _noticias():
    items = [("articulo.html", "seleccion-tecnico-retrato", "Convocatoria", "Qué pide el técnico al medio campo para el amistoso con Perú", "Hace 9 horas"),
             ("articulo.html", "tema-fc-3", "Rival", "Perú, en cinco claves: cómo juega y dónde duele", "Hace 10 horas"),
             ("articulo.html", "seleccion-once", "Análisis", "El once posible: tres dudas que el técnico tiene que resolver", "Ayer"),
             ("articulo.html", "seleccion-gol", "Historia", "Los goles que dejó el último ciclo: cuatro jugadas para volver a ver", "Hace 2 días")]

    def row(it):
        u, k, t, ti, c = it
        return (f'<li class="nw-row"><span class="nw-th">{P.foto(k, "nw-th__img")}</span><div class="nw-row__b"><p class="nw-c">{e(t)}</p>'
                f'<h3 class="nw-row__t"><a class="nw-a" href="{u}">{e(ti)}</a></h3><p class="nw-m">{c}</p></div></li>')
    u, k, t, ti, c = items[0]
    pri = (f'<article class="nw-lead"><div class="nw-lead__win">{P.foto(k, "nw-lead__img")}</div><p class="nw-c">{e(t)}</p>'
           f'<h3 class="nw-lead__t"><a class="nw-a" href="{u}">{e(ti)}</a></h3><p class="nw-m">{c}</p></article>')
    cuerpo = _th("Noticias de la Selección", "sl-news") + f'<div class="nw-g">{pri}<ol class="nw-list" role="list">{"".join(row(i) for i in items[1:])}</ol></div>'
    return _sec(cuerpo, "sl-news", "noticias")


def _convocatoria():
    cupos = [("Portero", "Portero", 3), ("Defensa", "Central", 8), ("Medio", "Volante", 7), ("Delantero", "Delantero", 5)]
    jugadores, n = [], 0
    for etiqueta, pos, cuantos in cupos:
        for i in range(cuantos):
            n += 1
            jugadores.append({"n": n, "nombre": f"{etiqueta} {i + 1}", "pos": pos})
    return plantilla_jugadores(jugadores, "Convocatoria", "sl-conv", "convocatoria",
                               "Lista de 23 para la Fecha FIFA de noviembre. Nombres y números de ejemplo: aquí irá la lista oficial con la foto de cada jugador sobre fondo blanco.",
                               ("Ver la lista completa", "articulo.html"), "jp-sec--paper")


FOTOS_PARTIDO = {"ecuador": "seleccion-derrota", "uruguay": "tema-ex-2", "peru": "banderas-colombia-peru", "chile": "tema-ex-3"}


def _panel(i, p, pasado, activo):
    """Un partido del carrusel: cara compacta (botón que lo selecciona) y cuerpo expandido (visible solo en el activo)."""
    r = _rival(p)
    loc, vis = p["local"], p["visitante"]
    f = fecha(p["dia"])
    dia = f'{P.DIAS_LARGO[f.weekday()][:3].capitalize()} {f.day} {P.MESES_LARGO[f.month - 1][:3]}'
    torneo = p["torneo"].split(" · ")[0]
    if pasado:
        gl, gv = p["gl"], p["gv"]
        gc, gr = (gl, gv) if loc == "colombia" else (gv, gl)
        est = "Ganó" if gc > gr else "Empató" if gc == gr else "Perdió"
        extra = f"{est} · {torneo}"
        pie = P.boton("Ver el resumen", "partido.html", "btn--secondary btn--on-dark", colapsa=False)
        mini = f"{gl}-{gv}"
        nombre = f"{NOMBRES[loc]} {gl}, {NOMBRES[vis]} {gv}"
    else:
        extra = f'{e(hora(p["hora"]))} · {torneo} · {e(p["canal"])}'
        pie = P.boton("Ver la previa", "partido.html", "btn--secondary btn--on-dark", colapsa=False)
        mini = e(hora(p["hora"]))
        nombre = f"{NOMBRES[loc]} contra {NOMBRES[vis]}"
    cresta = lambda k: f'<span class="hm-sticker hm-sticker--sm" aria-hidden="true">{escudo(k, "hm-sticker__img")}</span>'
    titulo = f"{NOMBRES[loc]} {gl} - {gv} {NOMBRES[vis]}" if pasado else f"{NOMBRES[loc]} vs. {NOMBRES[vis]}"
    return (f'<li class="sl-c{" is-active" if activo else ""}" data-sl-i="{i}">'
            f'<span class="sl-c__ph" aria-hidden="true">{P.foto(FOTOS_PARTIDO[r], "sl-c__bg", alt="")}</span><span class="sl-c__ov" aria-hidden="true"></span>'
            f'<button class="sl-c__face" type="button" aria-expanded="{"true" if activo else "false"}" aria-label="{nombre}, {dia}"><span class="sl-c__dia">{dia}</span>'
            f'<span class="sl-c__mini"><span class="sl-c__s">{escudo(loc, "sl-c__c")}</span><span class="sl-c__s">{escudo(vis, "sl-c__c")}</span></span><span class="sl-c__sc">{mini}</span></button>'
            f'<div class="sl-c__body"><p class="sl-c__top"><span class="sl-c__chip">{dia}</span><span>{"Resultado" if pasado else "Próximo partido"}</span></p>'
            f'<div class="sl-c__txt"><p class="sl-c__vs">{cresta(loc)}<span class="sl-c__x" aria-hidden="true">vs.</span>{cresta(vis)}</p>'
            f'<h3 class="sl-c__h">{titulo}</h3><p class="sl-c__m">{extra}</p>{pie}</div></div><span class="sl-c__bar" aria-hidden="true"></span></li>')


def _partidos():
    """Carrusel de partidos: el seleccionado ocupa el 50 % del ancho y los demás se reparten el resto; avanza solo cada 7 s con una barra de progreso en el activo
    (se detiene con el cursor, el foco o el botón de pausa, y no arranca con movimiento reducido). main.js «Selección · partidos»."""
    todos = [(p, True) for p in CAL["pasados"]] + [(p, False) for p in CAL["proximos"]]
    activo = len(CAL["pasados"])
    lis = "".join(_panel(i, p, pas, i == activo) for i, (p, pas) in enumerate(todos))
    pausa = (f'<button class="icon-btn icon-btn--on-dark" type="button" data-sl-pause aria-pressed="false">{P.ico("pause-fill")}<span class="visually-hidden">Pausar el carrusel de partidos</span></button>')
    boton = P.boton("Eliminatorias en Datos", "datos.html?t=eliminatorias", "btn--secondary btn--on-dark")
    return ('<section id="partidos" class="hm-blk sl-part" style="--hm-bg: var(--pk-marino)" aria-labelledby="sl-part" data-sl-car><div class="container">'
            f'<div class="sl-part__h"><h2 class="sl-part__t" id="sl-part">Partidos</h2><div class="sl-part__tools">{pausa}{boton}</div></div>'
            f'<ul class="sl-cs" role="list" style="--n: {len(todos)}">{lis}</ul></div></section>')


def _videos():
    vs = [("prog-1", "La lista de la Selección, sin filtro: quién entra y quién queda por fuera", "Lun 14 dic"),
          ("prog-2", "Debate: ¿es Perú el rival ideal para esta fecha FIFA?", "Vie 11 dic"),
          ("prog-3", "El medio campo de la Selección: la duda que no se resuelve", "Jue 10 dic")]
    li = "".join(f'<li class="jp-v"><a class="jp-v__a" href="video.html"><span class="jp-v__win">{P.foto(k, "jp-v__img")}<span class="jp-v__play" aria-hidden="true">{P.ico("play-fill")}</span></span>'
                 f'<span class="jp-v__t">{e(t)}</span><span class="nw-m">{d}</span></a></li>' for k, t, d in vs)
    cuerpo = _th("Videos de la Selección", "sl-vid", "videos.html", "Ver todos los videos") + f'<ul class="jp-vs" role="list">{li}</ul>'
    return _sec(cuerpo, "sl-vid", "", "jp-sec--paper")


def seleccion_pagina():
    return f'<div class="jp sl">{_hero()}{_noticias()}{_convocatoria()}{_partidos()}{_videos()}</div>'


REGISTRO_SELECCION = {"seleccion_pagina": seleccion_pagina}
