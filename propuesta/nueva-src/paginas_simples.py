"""Páginas simples: Contacto y publicidad, Legales. Bloque marino con título y accesos + secciones en tarjetas.
Textos de ejemplo. Estilos en pages.css («Páginas simples»). Anclas: #nosotros, #contacto, #publicidad / #privacidad, #terminos, #cookies."""
import portada as P
from nucleo import e, escudo
from junior_pagina import _th, _sec


def _hero(h1, lede, chips, hid):
    ch = "".join(f'<li><a class="sl-chip" href="#{h}">{t}</a></li>' for t, h in chips)
    return (f'<section class="hm-blk pg-hero" style="--hm-bg: var(--pk-marino)" aria-labelledby="{hid}"><div class="container">'
            f'<h1 class="pg-h1" id="{hid}">{e(h1)}</h1><p class="pg-lede">{e(lede)}</p>'
            f'<ul class="sl-chips" role="list">{ch}</ul></div></section>')


def contacto_pagina():
    hero = _hero("Contacto y publicidad", "Escríbenos, cuéntanos tu idea o conoce cómo tu marca puede estar en el programa, en video y en la web.",
                 (("Quiénes somos", "nosotros"), ("Contacto", "contacto"), ("Publicidad", "publicidad")), "pg-h1")
    datos = (("10:00 a. m. a 12:00 m.", "El show de las mañanas, de lunes a viernes"), ("Barranquilla", "Desde el centro de la ciudad"),
             ("YouTube y web", "En vivo y en video, sin salir del sitio"))
    d = "".join(f'<li class="pg-card"><p class="pg-card__t">{e(a)}</p><p class="pg-card__d">{e(b)}</p></li>' for a, b in datos)
    nos = _sec(_th("Quiénes somos", "ct-t1") + '<div class="pg-split"><p class="pg-prose">Habla Deportes es un programa de fútbol colombiano hecho en Barranquilla, '
               'con el seguimiento de Junior y de la Selección en el centro. Conversamos, analizamos y respondemos a la hinchada, '
               'todos los días, en video y en vivo.</p>' f'<ul class="pg-cards" role="list">{d}</ul></div>', "ct-t1", "nosotros")
    campo = lambda i, t, tipo="text": (f'<div class="field"><label class="field__label" for="{i}">{t}</label>'
                                       f'<input class="field__input" id="{i}" name="{i}" type="{tipo}"></div>')
    form = ('<form class="pg-form" action="#" method="post">' + campo("c-nombre", "Nombre") + campo("c-correo", "Correo electrónico", "email") +
            '<div class="field"><label class="field__label" for="c-msg">Mensaje</label><textarea class="field__input pg-ta" id="c-msg" name="mensaje" rows="5"></textarea></div>'
            '<div><button class="btn btn--primary" type="submit">Enviar mensaje</button></div></form>')
    lados = (("Redacción", "redaccion@habladeportes.example"), ("Participa en el programa", "programa@habladeportes.example"), ("Horario de atención", "Lunes a viernes, 8:00 a. m. a 5:00 p. m."))
    l = "".join(f'<li><p class="pg-card__d">{e(a)}</p><p class="pg-card__t">{e(b)}</p></li>' for a, b in lados)
    con = _sec(_th("Contacto", "ct-t2") + f'<div class="pg-split"><div class="pg-card pg-card--form">{form}</div><ul class="pg-info" role="list">{l}</ul></div>'
               '<p class="pg-nota">Datos y correos de ejemplo para la propuesta.</p>', "ct-t2", "contacto", "jp-sec--paper")
    fm = (("En el programa", "Menciones y secciones patrocinadas dentro de El show de las mañanas."),
          ("En video", "Presentación en los programas completos y en los Shorts del canal de YouTube."),
          ("En la web", "Espacios de banner y patrocinio de secciones, siempre rotulados como publicidad."))
    f = "".join(f'<li class="pg-card"><p class="pg-card__t">{e(a)}</p><p class="pg-card__d">{e(b)}</p></li>' for a, b in fm)
    pub = _sec(_th("Publicidad", "ct-t3") + f'<ul class="pg-cards pg-cards--3" role="list">{f}</ul>'
               f'<div class="pg-cta">{P.boton("Pedir el media kit", "mailto:publicidad@habladeportes.example", colapsa=False)}</div>', "ct-t3", "publicidad")
    return f'<div class="jp pg">{hero}{nos}{con}{pub}</div>'


def legales_pagina():
    hero = _hero("Legales", "Cómo cuidamos tus datos, las reglas de uso del sitio y qué cookies usamos.",
                 (("Privacidad", "privacidad"), ("Términos", "terminos"), ("Cookies", "cookies")), "lg-h1")
    sec = lambda i, t, ps, paper=False: _sec(_th(t, i + "-t") + '<div class="pg-legal">' + "".join(f'<p class="pg-prose">{e(p)}</p>' for p in ps) + '</div>',
                                              i + "-t", i, "jp-sec--paper" if paper else "")
    a = sec("privacidad", "Privacidad y datos personales", (
        "Recogemos solo los datos que nos das al escribirnos: nombre, correo y tu mensaje. Los usamos para responderte y no los compartimos con terceros.",
        "Puedes pedir en cualquier momento que consultemos, corrijamos o eliminemos tus datos escribiendo al correo de contacto."))
    b = sec("terminos", "Términos y condiciones", (
        "El contenido de Habla Deportes es de uso personal. Puedes compartir los enlaces, pero no copiar ni republicar las notas, videos o imágenes sin permiso.",
        "Los datos de partidos, tablas y estadísticas se publican como referencia y pueden cambiar mientras se actualizan."), True)
    c = sec("cookies", "Cookies", (
        "Usamos cookies necesarias para que el sitio funcione y, con tu permiso, cookies de medición para entender qué contenido te sirve.",
        "Puedes cambiar tu elección desde el aviso de cookies o desde la configuración de tu navegador."))
    nota = _sec('<p class="pg-nota">Textos de ejemplo para la propuesta: los definitivos los revisa el equipo legal de Habla Deportes.</p>', "lg-h1", "", "")
    return f'<div class="jp pg">{hero}{a}{b}{c}{nota}</div>'


def _buscador(hid, valor=""):
    v = f' value="{e(valor)}"' if valor else ""
    return ('<form class="pg-search" action="buscar.html" method="get" role="search" aria-label="Buscar en el sitio">'
            f'<label class="visually-hidden" for="{hid}">Buscar en Habla Deportes</label>'
            f'<input class="pg-search__in" id="{hid}" name="q" type="search"{v} placeholder="Equipo, jugador o tema" enterkeyhint="search">'
            '<button class="btn btn--secondary btn--on-dark" type="submit"><span class="btn__txt">Buscar</span>'
            f'{P.ico("magnifying-glass")}</button></form>')


def buscar_pagina():
    from datos import D, fecha
    notas = D["noticias_por_tema"]["notas"][:6]
    filas = "".join(
        f'<li><a class="pg-res" href="articulo.html"><span class="pg-res__tag">{e(n["etiqueta"])}</span>'
        f'<span class="pg-res__t">{e(n["titular"])}</span>'
        f'<span class="pg-res__m">{fecha(n["fecha"]).day} {P.MESES_LARGO[fecha(n["fecha"]).month - 1][:3]} · {n["lectura_min"]} min de lectura</span></a></li>'
        for n in notas)
    hero = ('<section class="hm-blk pg-hero" style="--hm-bg: var(--pk-marino)" aria-labelledby="bq-h1"><div class="container">'
            '<h1 class="pg-h1" id="bq-h1">Buscar</h1>' + _buscador("bq-q", "junior") + '</div></section>')
    res = _sec('<p class="pg-count">6 resultados de ejemplo para «junior»</p>' f'<ul class="pg-ress" role="list">{filas}</ul>'
               '<p class="pg-nota">Resultados de ejemplo para la propuesta.</p>', "bq-h1", "resultados")
    return f'<div class="jp pg">{hero}{res}</div>'


def pagina_404():
    ir = (("Portada", "index.html"), ("Junior FC", "junior.html"), ("Videos", "videos.html"), ("En vivo", "en-vivo.html"))
    ch = "".join(f'<li><a class="sl-chip" href="{h}">{t}</a></li>' for t, h in ir)
    return ('<div class="jp pg"><section class="hm-blk pg-hero pg-hero--full" style="--hm-bg: var(--pk-marino)" aria-labelledby="nf-h1"><div class="container">'
            '<h1 class="pg-h1" id="nf-h1">Esta página no existe o cambió de lugar</h1>'
            '<p class="pg-lede">Vuelve a la portada o busca por equipo, jugador o tema.</p>' + _buscador("nf-q") +
            f'<ul class="sl-chips pg-ir" role="list">{ch}</ul></div></section></div>')


def mercado_pagina():
    from datos import D, equipo, fecha
    mm = D["mercado_fichajes"]["movimientos"]
    cuenta = {k: sum(m["estado"] == k for m in mm) for k in ("Cerrado", "Negociando", "Rumor")}
    clave = {"Cerrado": "cerrado", "Negociando": "negociando", "Rumor": "rumor"}
    hero = ('<section class="hm-blk pg-hero" style="--hm-bg: var(--pk-marino)" aria-labelledby="mk-h1"><div class="container">'
            '<h1 class="pg-h1" id="mk-h1">Temporada de humo</h1>'
            '<p class="pg-lede">Rumores, negociaciones y fichajes cerrados del fútbol colombiano, con el estado de cada movimiento.</p>'
            f'<ul class="sl-chips" role="list"><li><a class="sl-chip" href="#movimientos">{len(mm)} movimientos</a></li>'
            f'<li><a class="sl-chip" href="#movimientos">{cuenta["Cerrado"]} cerrados</a></li></ul></div></section>')
    def club(k):
        if not k:
            return '<span class="mk-club mk-club--vacio">Sin destino confirmado</span>'
        q = equipo(k)
        return f'<span class="mk-club">{escudo(k, "mk-club__img")}<span>{e(q["corto"])}</span></span>'
    filas = ""
    for m in mm:
        f = fecha(m["fecha"])
        filas += (f'<li class="mk-m" data-g="{clave[m["estado"]]}"><p class="mk-m__top"><span class="mk-st mk-st--{clave[m["estado"]]}">{e(m["estado"])}</span>'
                  f'<span class="mk-m__meta">{e(m["tipo"])} · {f.day} {P.MESES_LARGO[f.month - 1][:3]}</span></p>'
                  f'<h3 class="mk-m__t">{e(m["jugador"])}</h3><p class="mk-m__n">{e(m["nota"])}</p>'
                  f'<p class="mk-route">{club(m["origen"])}<span class="mk-route__a" aria-hidden="true">{P.ico("arrow-right")}</span>'
                  f'<span class="visually-hidden">hacia</span>{club(m["destino"])}</p></li>')
    tabs = '<button class="jp-tab" type="button" data-g="todos" aria-pressed="true">Todos</button>' + "".join(
        f'<button class="jp-tab" type="button" data-g="{clave[k]}" aria-pressed="false">{n}</button>' for k, n in (("Cerrado", "Cerrados"), ("Negociando", "En negociación"), ("Rumor", "Rumores")))
    cuerpo = (_th("Movimientos", "mk-t") + f'<div class="jp-tabs" role="group" aria-label="Filtrar por estado" data-jp-tabs>{tabs}</div>'
              f'<ul class="mk-ms" role="list">{filas}</ul><p class="pg-nota">Movimientos de ejemplo, descritos por rol y sin nombres de jugadores reales.</p>')
    return f'<div class="jp pg">{hero}{_sec(cuerpo, "mk-t", "movimientos")}</div>'


REGISTRO_SIMPLES = {"mercado_pagina": mercado_pagina, "buscar_pagina": buscar_pagina, "pagina_404": pagina_404, "contacto_pagina": contacto_pagina, "legales_pagina": legales_pagina}
