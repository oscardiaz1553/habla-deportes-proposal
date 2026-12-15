"""Página Videos (T5, hub de video): bloque marino hasta arriba con el último programa, «Programas completos» en tarjetas y el
carril de Shorts de la portada (embeds reales). Estilos en pages.css («Videos · página»)."""
import portada as P
from nucleo import e

ICO = P.ico
FEATURED = ARCHIVO = P.ARCHIVO
EXTRA = [("invitado-estudio", "2026-12-10", "Jue 10 dic", "El invitado del estudio habla de la lucha por los ocho: «Hay equipo para pelear arriba»")]
DURACION = "1 h 51 min"


def _externo(btn):
    return (btn.replace("</a>", '<span class="visually-hidden"> (se abre en una pestaña nueva)</span></a>', 1)
            .replace('<a class="btn', '<a target="_blank" rel="noopener" class="btn', 1))


def _portada():
    """Tarjeta grande con el último programa (foto a la derecha, disuelta hacia la izquierda; «Reproducir» abre el video en
    la misma tarjeta, main.js «Videos · portada») y, debajo, la fila de programas completos que se desliza."""
    k, dt, fecha, titulo = ARCHIVO[0]
    tarjeta = (
        '<article class="vd-card" data-vd-card data-video="sbECwF3dEaI"><div class="vd-card__stage"><div class="vd-card__photo">'
        f'{P.foto("js-2", "vd-card__img", alt="Juan Salvador Bárcena en el estudio de El show de las mañanas")}</div>'
        f'<button class="btn btn--secondary vd-card__close" type="button" data-vd-close hidden>{ICO("x")}Cerrar video</button></div>'
        '<div class="vd-card__copy"><h1 class="vd-h1" id="vd-h1">Videos</h1>'
        f'<p class="vd-meta"><span>Último programa</span><span><time datetime="{dt}">{fecha}</time></span><span>{DURACION}</span></p>'
        f'<p class="vd-desc">{e(titulo)}</p>'
        f'<div class="vd-acts"><button class="btn btn--secondary btn--lg" type="button" data-vd-play>{ICO("play-fill")}Reproducir</button>'
        + _externo(P.boton("Suscríbete en YouTube", "https://www.youtube.com/", "btn--primary btn--lg", colapsa=False, icono_="arrow-up-right"))
        + '</div></div></article>')
    progs = list(ARCHIVO[1:]) + list(EXTRA)
    li = "".join(f'<li class="vd-t"><a class="vd-t__a" href="video.html"><span class="vd-t__win">{P.foto(kk, "vd-t__img", alt="")}'
                 f'<span class="vd-play" aria-hidden="true">{ICO("play-fill")}</span></span><span class="vd-t__t">{e(t)}</span>'
                 f'<span class="vd-t__m"><time datetime="{d}">{f}</time> · {DURACION}</span></a></li>' for kk, d, f, t in progs)
    flechas = (f'<div class="vd-arrows"><button class="icon-btn icon-btn--on-dark" type="button" data-rail-prev aria-controls="vd-track">{ICO("caret-left")}<span class="visually-hidden">Programas anteriores</span></button>'
               f'<button class="icon-btn icon-btn--on-dark" type="button" data-rail-next aria-controls="vd-track">{ICO("caret-right")}<span class="visually-hidden">Programas siguientes</span></button></div>')
    fila = ('<section id="programas" class="vd-row" aria-labelledby="vd-prog" data-rail><div class="vd-row__h"><h2 class="vd-row__t" id="vd-prog">Programas completos</h2>'
            + flechas + _externo(P.boton("Más en YouTube", "https://www.youtube.com/", "btn--secondary btn--on-dark", icono_="arrow-up-right")) + '</div>'
            f'<div class="hm-shelf vd-shelf" id="vd-track" role="region" aria-label="Programas completos, se desliza de lado" tabindex="0" data-rail-track><ol class="vd-reel" role="list">{li}</ol></div></section>')
    return f'<section class="hm-blk vd-blk" style="--hm-bg: var(--pk-marino)" aria-labelledby="vd-h1"><div class="container">{tarjeta}{fila}</div></section>'


def videos_pagina():
    return f'<div class="vd">{_portada()}{P.portada_shorts().replace("<section class=", "<section id=" + chr(34) + "shorts" + chr(34) + " class=", 1)}</div>'


REGISTRO_VIDEOS = {"videos_pagina": videos_pagina}


def _short(i, vid, dt, fecha, titulo, h="h3", clase="hm-short"):
    lazy = "" if i < 3 else " loading=" + chr(34) + "lazy" + chr(34)
    return (f'<li class="{clase}"><iframe class="hm-short__frame" src="https://www.youtube-nocookie.com/embed/{vid}" '
            f'title="Short de Habla Deportes: {e(titulo)}"{lazy} allow="encrypted-media; picture-in-picture; fullscreen" '
            f'referrerpolicy="strict-origin-when-cross-origin"></iframe><p class="sh-m"><time datetime="{dt}">{fecha}</time></p>'
            f'<{h} class="sh-t">{e(titulo)}</{h}></li>')


def shorts_pagina():
    """Página Shorts (T6): bloque marino hasta arriba con título, acciones y el último Short en grande; debajo, en papel, el resto en cuadrícula."""
    vid, dt, fecha, titulo = P.SHORTS[0]
    yt = _externo(P.boton("Suscríbete en YouTube", "https://www.youtube.com/", "btn--primary btn--on-dark", colapsa=False, icono_="arrow-up-right"))
    hero = ('<section class="hm-blk vd-blk sp-hero" style="--hm-bg: var(--pk-marino)" aria-labelledby="sp-h1"><div class="container"><div class="sp-hero__g"><div class="sp-hero__t">'
            '<h1 class="vd-h1" id="sp-h1">Shorts</h1><p class="sp-lede">Goles, datos y debates del programa en menos de un minuto.</p>'
            f'<p class="vd-meta"><span>Último Short</span><span><time datetime="{dt}">{fecha}</time></span></p><p class="vd-desc">{e(titulo)}</p>'
            f'<div class="vd-acts">{yt}{P.boton("Programas completos", "videos.html#programas", "btn--secondary btn--on-dark", colapsa=False)}</div></div>'
            f'<div class="sp-hero__v"><iframe class="hm-short__frame" src="https://www.youtube-nocookie.com/embed/{vid}" title="Short de Habla Deportes: {e(titulo)}" '
            'allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe></div></div></div></section>')
    resto = "".join(_short(i + 1, *x, h="h3") for i, x in enumerate(P.SHORTS[1:]))
    grid = ('<section class="sp-more" aria-labelledby="sp-mas"><div class="container"><div class="th"><h2 class="th__h" id="sp-mas"><span class="th__tab">Más Shorts</span></h2>'
            f'<span class="th__rule" aria-hidden="true"></span></div><ul class="sp-grid" role="list">{resto}</ul></div></section>')
    return f'<div class="sp">{hero}{grid}</div>'


REGISTRO_VIDEOS["shorts_pagina"] = shorts_pagina


CAPITULOS = [("0:00", "Arranque y lo que pasó anoche"), ("14:20", "La previa de Junior vs. Nacional"), ("42:05", "La lista de la Selección para Perú y Chile"),
             ("1:08:30", "Mercado: el delantero que busca Junior"), ("1:35:10", "Cierre y preguntas de la audiencia")]


def video_pagina():
    """Video individual (T7): bloque marino con el reproductor a 16:9 hasta arriba; debajo, en papel, ficha del video a la izquierda
    (título, fecha, acciones, descripción y capítulos) y los siguientes programas a la derecha."""
    k, dt, fecha, titulo = ARCHIVO[0]
    reproductor = ('<div class="vp-player"><iframe class="vp-player__frame" src="https://www.youtube-nocookie.com/embed/sbECwF3dEaI?rel=0&amp;hl=es" '
                   f'title="Video: {e(titulo)}" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>')
    hero = (f'<section class="hm-blk vd-blk vp-hero" style="--hm-bg: var(--pk-marino)" aria-label="Reproductor"><div class="container">'
            f'<a class="link-action link-action--on-dark vp-back" href="videos.html#programas">{ICO("caret-left")}Programas completos</a>{reproductor}</div></section>')
    acc = (_externo(P.boton("Ver en YouTube", "https://www.youtube.com/", "btn--primary", colapsa=False, icono_="arrow-up-right"))
           + P.boton("Más programas", "videos.html#programas", "btn--secondary", colapsa=False))
    caps = "".join(f'<li class="vp-c"><span class="vp-c__t">{t}</span><span class="vp-c__n">{e(n)}</span></li>' for t, n in CAPITULOS)
    ficha = ('<article class="vp-info"><p class="hm-band-jr vp-tag">El show de las mañanas</p>'
             f'<h1 class="vp-h1" id="vp-h1">{e(titulo)}</h1><p class="vp-meta"><time datetime="{dt}">{fecha}</time> · {DURACION}</p>'
             f'<div class="vp-acts">{acc}</div>'
             '<p class="vp-desc">Con Juan Salvador Bárcena: lo que pasó anoche, la previa de la noche y lo que se juega Junior en el mercado. '
             'Texto de ejemplo; la descripción real viene del video de YouTube.</p>'
             f'<h2 class="vp-h2">Capítulos</h2><ol class="vp-cs" role="list">{caps}</ol></article>')
    sig = "".join(f'<li class="vp-n"><a class="vp-n__a" href="video.html"><span class="vp-n__win">{P.foto(kk, "vp-n__img", alt="")}</span>'
                  f'<span class="vp-n__b"><span class="vp-n__t">{e(t)}</span><span class="vp-n__m"><time datetime="{d}">{f}</time> · {DURACION}</span></span></a></li>'
                  for kk, d, f, t in list(ARCHIVO[1:]) + list(EXTRA))
    lateral = f'<aside class="vp-side" aria-labelledby="vp-sig"><h2 class="vp-h2" id="vp-sig">Siguientes programas</h2><ul class="vp-ns" role="list">{sig}</ul></aside>'
    return f'<div class="vp">{hero}<section class="vp-body"><div class="container vp-body__g">{ficha}{lateral}</div></section></div>'


REGISTRO_VIDEOS["video_pagina"] = video_pagina
