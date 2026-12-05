"""Componentes de la portada «Estudio» (aprobada: opciones/home-4): el programa como marca.

Bloques de color plano a todo el ancho que alternan con el papel (marino del paquete en la apertura, rojo de
Junior, azul del paquete para «El show de las mañanas», amarillo de la Selección) con el canto irregular de la
casa en cada transición; «cromos» (cards de álbum en --card-soft: ventana, titular y línea de meta) para noticias,
fichajes, capítulos y Shorts; recuadro de nombre del directo; acentos del paquete (puntos, círculos, diagonales).

Piezas reutilizables: bloque_color / bloque_papel, cabecera_bloque, cromo, recuadro_nombre, puntos, anillos,
diagonales, boton. Componentes de la portada (se llaman desde paginas/index.html): portada_apertura,
portada_hoy, portada_junior, portada_datos, portada_programa, portada_shorts, portada_seleccion, portada_temas.
Datos: datos.DF (Datafactory: tira, tabla, partido de Junior) y las fuentes únicas de componentes.py
(NOTICIAS_DIA_*); el resto son los mismos datos de ejemplo que tenía la portada.
"""
import componentes as C
from datos import DF, dia_corto, equipo, hora
from nucleo import e, escudo, icono

TITULAR_PROGRAMA = "El refuerzo de Junior que nadie esperaba"
ESCALETA = [("10:00", "Apertura y titulares", "Lo que pasó anoche y lo que se juega hoy"),
            ("10:30", "Junior en primer plano", "Análisis, plantel y la previa del próximo partido"),
            ("11:00", "Selección y mercado", "Convocatoria, rivales y fichajes"),
            ("11:30", "El debate de los oyentes", "Llamadas y mensajes al aire hasta las 12:00 m.")]
ARCHIVO = [("2026-11-13", "Vie 13 nov", "Viernes de mercado: los nombres que suenan para 2027", "1:54:02"),
           ("2026-11-12", "Jue 12 nov", "Pasto 0, Junior 1: la lectura del partido", "1:58:40"),
           ("2026-11-11", "Mié 11 nov", "Día de partido: la previa de Pasto vs. Junior", "1:49:15")]
JUNIOR_TITULARES = [("Hinchada", "articulo.html", "Barranquilla rojiblanca: el barrio que llega al estadio desde las 3:00 p. m.", "Hace 6 horas", False),
                    ("Plantel", "articulo.html", "Los once que más minutos suman en la Liga y por qué importa", "Hace 9 horas", False),
                    ("Hinchada", "video.html", "El Metropolitano antes del clásico, en primera persona", "15 min", True),
                    ("Tabla", "datos.html#posiciones", "Seis puntos del octavo: las cuentas de Junior para meterse entre los ocho", "Ayer", False)]
MERCADO = [  # estado, clase, fecha (datetime, texto), nombre, de, a (claves de equipo)
    ("Negociando", "talks", "2026-11-05", "Ayer", "Jhon Mosquera", "medellin", "junior"),
    ("Cerrado", "closed", "2026-11-04", "Mié 4 nov", "Kevin Arboleda", "tolima", "junior"),
    ("Rumor", "rumor", "2026-11-02", "Lun 2 nov", "Mateo Sosa", "millonarios", "junior"),
    ("Negociando", "talks", "2026-10-30", "Vie 30 oct", "Yair Palacios", "america", "medellin"),
    ("Cerrado", "closed", "2026-10-28", "Mié 28 oct", "Dylan Ortega", "medellin", "millonarios"),
]
# Shorts reales del canal de Habla Deportes (feed público de YouTube, UCm_25dALt4-r7C0wSsbaxzA): id, fecha y título tal como los publicó el canal (sin emojis)
SHORTS = [("lOLQC6T24H8", "2026-12-04", "¿Duvan Vergara y Agustín Martegani a Junior? ¿Solo si aprueban inscribir 30 jugadores?"),
          ("NleEjkqoSLs", "2026-12-04", "¿Cuántos cupos le quedan a Junior para contratar?"),
          ("HcG5KR-kAFg", "2026-12-03", "“No me consta, pero gusta informarme”: Jorge Bava sobre casos de indisciplina en Junior."),
          ("dCFNBQrLgAY", "2026-12-02", "“Es un paso grande (venir a Junior). Es el segundo equipo que voy a representar”: Junior Hernández."),
          ("Ep6XFP9ojgY", "2026-12-02", "“Era un deseo familiar y deportivo. Deseaba venir a Junior hace muchos años”: Brayan Rovira."),
          ("Few4MMf7ddU", "2026-12-02", "Brayan Rovira y Junior Hernández ya están en Barranquilla para ser nuevos jugadores de Junior."),
          ("k1Ow8zcKG_I", "2026-12-02", "“Interesantes. No como cuando está Junior que siempre damos el plus”: Silveira sobre cuadrangulares."),
          ("xkJ0HvT-_1g", "2026-12-01", "“No hemos hablado de nombres con respecto al arquero”: Jorge Bava sobre reforzar esa posición."),
          ("_yhpOpmffAc", "2026-12-01", "Mauro Silveira aclaró y se disculpó por su opinión sobre aterriza del helicóptero presidencial.")]
FC_FICHAS = [("tema-fc-1", "Previa", "articulo.html", "Tolima y América se miran en la zona media: la Fecha 20 los empareja",
              "Los dos llegan con rachas opuestas al sábado en Ibagué; lo que se juegan en la lucha por los cuadrangulares.", "2026-11-06T06:30-05:00", "Hace 5 horas", "4 min de lectura"),
             ("tema-fc-2", "Táctica", "articulo.html", "Millonarios y Medellín cierran la fecha con un duelo de contrastes",
              "Uno defiende de más, el otro ataca de más. El domingo se mide cuál idea rinde mejor.", "2026-11-05", "Ayer", "5 min de lectura"),
             (None, "Video", "video.html", "La mesa elige al técnico revelación del semestre en la Liga",
              "Tres candidatos, una votación y una discusión que se fue de las manos.", "2026-11-04", "Mié 4 nov", "24 min")]
TEMA_EU = dict(sid="t-eu", mod="T-eu", name="Europa", href="noticias.html?tema=europa", lead="tema-eu-3", tag="Análisis",
               title=("Un grande de Inglaterra pierde el ", "liderato", ": tres razones del tropiezo"),
               dek="Una racha de cuatro partidos sin ganar y un problema de salida que el rival supo explotar.", dt="2026-11-05", when="Ayer", read="5 min de lectura", place=None,
               rows=[("tema-eu-1", "articulo.html", "El clásico de España que se decide por las bandas", None, "2026-11-03", "Mar 3 nov", "6 min de lectura"),
                     ("tema-eu-2", "articulo.html", "Qué se espera de la Champions esta semana: cinco partidos para no perderse", None, "2026-11-02", "Lun 2 nov", "4 min de lectura"),
                     (None, "video.html", "Europa en diez minutos: lo que dejó el fin de semana", None, "2026-11-02", "Lun 2 nov", "11 min")])
TEMA_EX = dict(sid="t-ex", mod="T-ex", name="Colombianos en el exterior", href="noticias.html?tema=colombianos-exterior", lead="tema-ex-1", tag="Portugal",
               title=("El extremo colombiano que gana ", "minutos", " en un club de Portugal"),
               dek="Pasó de suplente a titular en tres semanas. Lo que cambió en su rol y lo que le pide el entrenador.", dt="2026-11-05", when="Ayer", read="4 min de lectura", place="Portugal",
               rows=[("tema-ex-3", "articulo.html", "Un delantero colombiano en la liga de Brasil llega al décimo gol", "Brasil", "2026-11-04", "Mié 4 nov", "4 min de lectura"),
                     ("tema-ex-2", "articulo.html", "Colombianos en Europa: quién juega, quién espera y quién vuelve", "Europa", "2026-11-02", "Lun 2 nov", "6 min de lectura"),
                     (None, "video.html", "El arquero colombiano de la liga de México que se volvió especialista en penales", "México", "2026-11-01", "Dom 1 nov", "12 min")])
CREDITOS_FOTOS = ("Fotos de Wikimedia Commons: Remux (CC BY-SA 4.0), Ángel Páez (CC BY 4.0), Steffen Prößdorf (CC BY-SA 4.0), "
                  "Vincenzo.togni (CC BY-SA 4.0), Fra Casa (CC0), Hayden Schiff (CC BY 2.0) y jmmuguerza (CC BY-SA 3.0). "
                  "Las imágenes son ilustrativas. Notas, horas y datos de estas secciones: de ejemplo, sin nombres reales.")


# ============================================================================ piezas reutilizables
def ico(nombre, clase="icon"):
    return icono(nombre, clase)


def foto(clave, clase, alt=None, prioridad=False):
    return C.foto(clave, clase=clase, alt=alt, prioridad=prioridad)


def puntos(cols, rows, gap=16, r=2, clase="hm-dots", onda=False):
    """Rejilla de puntos del paquete (decorativa). onda=True: cada punto lleva su diagonal (--d) para la animación."""
    w, h = (cols - 1) * gap + 2 * r, (rows - 1) * gap + 2 * r
    def attr(x, y):
        return f' class="hm-dot" style="--d:{x + y}"' if onda else ""
    c = "".join(f'<circle{attr(x, y)} cx="{r + x * gap}" cy="{r + y * gap}" r="{r}"/>' for y in range(rows) for x in range(cols))
    return f'<svg class="{clase}" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false">{c}</svg>'


def anillos(clase="hm-rings", size=120):
    """Círculos concéntricos del directo (en la apertura laten como un sonar, pages.css)."""
    c = size / 2
    circ = "".join(f'<circle class="hm-ring" cx="{c:g}" cy="{c:g}" r="{c - 2 - i * (c / 3.4):.1f}"/>' for i in range(3))
    return f'<svg class="{clase}" width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true" focusable="false" fill="none" stroke-width="2">{circ}</svg>'


def diagonales(clase="hm-diag"):
    return (f'<svg class="{clase}" width="64" height="32" viewBox="0 0 64 32" aria-hidden="true" focusable="false" fill="none" stroke-width="2">'
            + "".join(f'<line x1="{x}" y1="32" x2="{x + 32}" y2="0"/>' for x in (0, 12, 24)) + "</svg>")


def cabecera_bloque(titulo, hid, accion="", clase=""):
    return f'<div class="hm-head {clase}"><h2 class="hm-h2" id="{hid}">{titulo}</h2>{accion}</div>'


def boton(texto, href, tipo="btn--primary", sr="", extra="", colapsa=True, icono_="arrow-right"):
    """Cápsula del sistema con disco; colapsa=True: en móvil queda el disco (el texto sigue siendo el nombre)."""
    t = f'<span class="btn__txt">{texto}</span>' if colapsa else texto
    s = f'<span class="visually-hidden">{sr}</span>' if sr else ""
    return f'<a class="btn {tipo} btn--end {extra}" href="{href}">{t}{s}{ico(icono_)}</a>'


def recuadro_nombre(nombre, rol, clase="", tag="p"):
    """Rótulo del directo: el nombre en caja azul y el rol en la franja celeste."""
    return f'<{tag} class="hm-lower {clase}"><span class="hm-lower__name">{e(nombre)}</span><span class="hm-lower__role">{e(rol)}</span></{tag}>'


def cromo(cuerpo, clase=""):
    """Cromo: card de álbum en --card-soft. La ventana (foto, escudo o escudos) abre el cromo, luego el titular y al pie
    la línea de meta (linea_meta). El cromo entero es el enlace: el titular lleva .hm-stretch."""
    return f'<li class="hm-cromo {clase}">{cuerpo}</li>'


def linea_meta(partes, cat=None, fin="", oculta=False):
    """Línea de meta del cromo (aprobada: opciones/cromo-categoria, alternativa c «En la línea de meta», sin número):
    categoría en azul (Inter 500) · tiempo y demás datos en gris; `fin`: el play de los capítulos, a la derecha.
    Si no cabe en una línea, cada dato baja entero y el punto medio que quedaría al inicio de la línea se recorta."""
    c = f'<span class="hm-meta__it hm-meta__cat">{cat}</span>' if cat else ""
    its = "".join(f'<span class="hm-meta__it">{x}</span>' for x in partes)
    h = ' aria-hidden="true"' if oculta else ""
    return f'<p class="hm-cromo__meta hm-meta"{h}><span class="hm-meta__txt"><span class="hm-meta__in">{c}{its}</span></span>{fin}</p>'


def bloque_color(nombre, contenido, modulo, etiqueta, acentos=""):
    """Bloque de color plano a todo el ancho con el canto irregular arriba y abajo (pages.css)."""
    return (f'<section class="hm-blk hm-{nombre}" data-module="{modulo}" aria-labelledby="{etiqueta}">{acentos}'
            f'<div class="container">{contenido}</div></section>')


# ============================================================================ componentes de la portada
def portada_apertura():
    """M1 · Apertura en el marino del paquete: reproductor 16:9 (main.js §8), recuadro del conductor, titular con la
    tira tras «nadie», botón, próximo programa y la escaleta «Así va cada mañana»."""
    palabras = " ".join(f'<span class="hm-w{" hm-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>'
                        for i, w in enumerate(TITULAR_PROGRAMA.split(" ")))
    franjas = "".join(f'<li class="hm-slot"><time class="hm-slot__t" datetime="{t}">{t}</time><span class="hm-slot__h">{a}</span><span class="hm-slot__d">{b}</span></li>'
                      for t, a, b in ESCALETA)
    return (
        '<section class="hm-blk hm-hero" data-module="M1" aria-labelledby="hero-title">'
        f'{puntos(9, 6, clase="hm-dots hm-hero__dots", onda=True)}{anillos("hm-rings hm-hero__rings", 168)}'
        '<div class="container hm-hero__grid">'
        '<div class="hm-hero__screen">'
        '<div class="hm-frame" data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA">'
        f'<a class="hm-poster" href="video.html" data-hero-poster>{foto("js-2", "hm-poster__img", prioridad=True)}'
        f'<span class="play play--lg">{ico("play-fill")}</span><span class="visually-hidden">Ver en YouTube</span></a></div></div>'
        '<div class="hm-hero__copy">'
        f'<h2 class="hm-hero__h" id="hero-title"><a href="video.html"><span class="visually-hidden">Video: {TITULAR_PROGRAMA}</span>'
        f'<span aria-hidden="true">{palabras}</span></a></h2>'
        f'<div class="hm-hero__acts"><a class="btn btn--secondary btn--lg btn--wide hm-cta" href="video.html">{ico("play-fill")}Ver en YouTube</a></div>'
        '</div>'
        f'<div class="hm-hero__strip"><h3 class="hm-hero__sh">{diagonales()}Así va cada mañana</h3>'
        f'<ol class="hm-slots" role="list">{franjas}</ol></div>'
        '</div></section>')


def portada_hoy():
    """Papel · Tira de la Fecha (Datafactory) y «Últimas noticias» como cromos (fuente única NOTICIAS_DIA_*)."""
    con_foto = {t[1] for t in C.NOTICIAS_DIA_FOTO}
    items = []
    for url, clave, tema, titulo, meta in C.NOTICIAS_DIA_FOTO + C.NOTICIAS_DIA_ESCUDO:
        cuando = meta.split(" · ")[0]
        ventana = (f'<div class="hm-cromo__win">{foto(clave, "hm-cromo__img")}</div>' if clave in con_foto else
                   f'<div class="hm-cromo__win hm-cromo__win--crest">{escudo(clave, "hm-cromo__crest")}</div>')
        items.append(cromo(f'{ventana}<h3 class="hm-cromo__t"><a class="hm-stretch" href="{e(url)}">{e(titulo)}</a></h3>'
                           f'{linea_meta([cuando], cat=e(tema))}', "hm-cromo--news"))
    accion = f'<a class="link-action" href="noticias.html"><span class="btn__txt">Ver todas las noticias</span>{ico("arrow-right")}</a>'
    return (
        '<section class="hm-paper hm-today" aria-labelledby="hm-news">'
        f'<div class="container hm-tira" id="partidos-fecha">{C.tira_partidos("datafactory")}</div>'
        '<div class="container hm-news" data-module="M2">'
        f'{cabecera_bloque("Últimas noticias", "hm-news", accion)}'
        f'<div class="hm-shelf" role="region" aria-label="Últimas noticias" tabindex="0" data-rail-track><ol class="hm-album" role="list">{"".join(items)}</ol></div>'
        '</div></section>')


def _partido_junior():
    """Datos del último partido de Junior (Datafactory), como en el póster anterior."""
    p = next(x for x in DF["partidos"] if "junior" in (x["local"], x["visitante"]))
    tor = DF["torneo"]
    tabla = {f["equipo"]: f for f in DF["tabla"]}
    jr, octavo = tabla["junior"], next(f for f in DF["tabla"] if f["pos"] == 8)
    loc, vis = equipo(p["local"]), equipo(p["visitante"])
    rival_k = p["local"] if p["visitante"] == "junior" else p["visitante"]
    rival = equipo(rival_k)
    gj, gr = (p["gv"], p["gl"]) if p["visitante"] == "junior" else (p["gl"], p["gv"])
    de_visita = p["visitante"] == "junior"
    if gj > gr:
        titulo = f'Junior ganó {"en" if de_visita else "ante"} {rival["corto"]} y se acerca a los ocho'
    elif gj < gr:
        titulo = f'Junior cayó con {rival["corto"]} y se aleja de los ocho'
    else:
        titulo = f'Junior empató con {rival["corto"]} y sigue lejos de los ocho'
    cuando = f'{dia_corto(p["dia"], ref=C._df_ref(), mayus=False)}, {hora(p["hora"]).replace(" ", chr(160))}'
    return dict(loc=loc, vis=vis, gl=p["gl"], gv=p["gv"], rival=rival_k, titulo=titulo, cuando=cuando, torneo=tor,
                lector=f'{loc["corto"]} {p["gl"]}, {vis["corto"]} {p["gv"]}', pos=jr["pos"], pts=jr["pts"], dif=octavo["pts"] - jr["pts"])


def portada_junior():
    """M3 + M5 · Junior: el único bloque rojo. Partido (Datafactory), cromo de la crónica, titulares, próximo partido y
    el patrocinio de la sección."""
    p = _partido_junior()
    lista = "".join(
        f'<li class="hm-jl"><p class="hm-jl__topic">{tp}</p><a class="hm-jl__t hm-stretch" href="{href}">'
        + (f'<span class="hm-jl__vid">{ico("play-fill")}</span><span class="visually-hidden">Video: </span>' if vid else "")
        + f'{t}</a><p class="hm-jl__m">{m}</p></li>' for tp, href, t, m, vid in JUNIOR_TITULARES)
    marcador = (f'<span class="visually-hidden">{e(p["lector"])}</span><span class="hm-score__team" aria-hidden="true">{e(p["loc"]["corto"])}</span>'
                f'<span class="hm-score__n" aria-hidden="true">{p["gl"]}</span><span class="hm-score__sep" aria-hidden="true"></span>'
                f'<span class="hm-score__n" aria-hidden="true">{p["gv"]}</span><span class="hm-score__team" aria-hidden="true">{e(p["vis"]["corto"])}</span>')
    contenido = (
        cabecera_bloque("Junior FC", "m5", boton("Ir a Junior FC", "junior.html", "btn--primary btn--on-dark", colapsa=False))
        + '<div class="hm-jr__top"><article class="hm-match" aria-labelledby="pj-t">'
        '<p class="hm-band-jr">El partido de Junior</p>'
        f'<p class="hm-score">{marcador}</p>'
        f'<h3 class="hm-match__t" id="pj-t">{e(p["titulo"])}</h3>'
        f'<p class="hm-match__m">{e(p["torneo"]["nombre"])} · Fecha {p["torneo"]["fecha"]} · {e(p["cuando"])}</p>'
        f'<ul class="hm-facts" role="list"><li><span class="hm-facts__n">{p["pos"]}.º</span><span class="hm-facts__l">en la tabla</span></li>'
        f'<li><span class="hm-facts__n">{p["pts"]}</span><span class="hm-facts__l">puntos</span></li>'
        f'<li><span class="hm-facts__n">{p["dif"]}</span><span class="hm-facts__l">pts del 8.º</span></li></ul>'
        f'<div class="hm-acts"><a class="btn btn--primary btn--on-dark btn--end btn--wide" href="partido.html">Ver la crónica<span class="visually-hidden">: {e(p["lector"])}</span>{ico("arrow-right")}</a>'
        f'<a class="hm-textlink" href="datos.html#hoy">Todos los partidos de la fecha{ico("caret-right", "icon icon--sm")}</a></div></article>'
        f'<div class="hm-jr__photo" aria-hidden="true">{foto("junior-bicampeon", "hm-jr__img", alt="")}'
        f'<span class="hm-sticker hm-sticker--a">{escudo("junior", "hm-sticker__img")}</span><span class="hm-sticker hm-sticker--b">{escudo(p["rival"], "hm-sticker__img")}</span></div></div>'
        '<div class="hm-jr__bottom">'
        '<article class="hm-cromo hm-cromo--jr">'
        f'<div class="hm-cromo__win hm-cromo__win--wide">{foto("junior-trofeo-bandera", "hm-cromo__img")}</div>'
        '<h3 class="hm-cromo__t hm-cromo__t--lg"><a class="hm-stretch" href="articulo.html">El día que Junior se coronó bicampeón: la noche en tres escenas</a></h3>'
        '<p class="hm-cromo__dek">El pitazo final, la vuelta olímpica y la madrugada en la calle 72: tres momentos para recordar la noche del título.</p>'
        + linea_meta(['<time datetime="2026-11-05">5 nov 2026</time>', "7 min de lectura"], cat="Crónica") + '</article>'
        f'<ul class="hm-jlist" role="list">{lista}</ul>'
        '<div class="hm-jr__side"><div class="hm-nextm"><p class="hm-band-jr">Próximo partido</p>'
        f'<p class="hm-nextm__vs"><span class="visually-hidden">Junior contra Millonarios</span><span class="hm-sticker hm-sticker--sm" aria-hidden="true">{escudo("junior", "hm-sticker__img")}</span>'
        f'<span class="hm-nextm__x" aria-hidden="true">vs.</span><span class="hm-sticker hm-sticker--sm" aria-hidden="true">{escudo("millonarios", "hm-sticker__img")}</span></p>'
        '<p class="hm-nextm__t">Junior vs. Millonarios</p>'
        '<p class="hm-nextm__m"><time datetime="2026-11-22T18:10">Domingo 22 de noviembre, 6:10 p. m.</time> · Estadio Metropolitano</p>'
        f'<a class="btn btn--primary btn--on-dark btn--end btn--wide" href="partido.html">Ver la previa<span class="visually-hidden">: Junior contra Millonarios</span>{ico("arrow-right")}</a></div>'
        '<aside class="hm-sponsor" aria-label="Publicidad de la sección" data-slot="banner"><p class="hm-sponsor__l">Publicidad</p>'
        '<a class="hm-sponsor__f" href="contacto.html#publicidad"><span class="hm-sponsor__lead">Tu marca, al lado del partido de Junior</span>'
        f'<span class="hm-sponsor__size">320 × 100</span><span class="hm-sponsor__cta">Cómo anunciar aquí{ico("caret-right", "icon icon--sm")}</span></a></aside></div>'
        '</div><p class="hm-note hm-note--jr">Rival, fecha y hora del próximo partido, titulares y horas: dato de ejemplo.</p>')
    return bloque_color("jr", contenido, "M3 M5", "m5", puntos(6, 4, clase="hm-dots hm-jr__dots"))


def portada_datos():
    """Papel · L1 clasificación (Datafactory) en card suave con la pauta lateral, y L4 mercado en cromos de jugador."""
    cards = []
    for st, kc, dt, when, nombre, de, a in MERCADO:
        tipo = "Llega a Junior. " if a == "junior" else "Entre otros clubes. "
        estado = f'<span class="hm-sq hm-sq--{kc}" aria-hidden="true"></span>{st}'
        meta = linea_meta([f'<time datetime="{dt}">{when}</time>'], cat=estado)
        cards.append(cromo(
            f'<div class="hm-cromo__win hm-cromo__win--pair" aria-hidden="true">{escudo(de, "hm-pair__img")}{ico("arrow-right", "icon hm-pair__arr")}{escudo(a, "hm-pair__img")}</div>'
            f'<h3 class="hm-cromo__t hm-cromo__t--name"><a class="hm-stretch" href="mercado.html">{nombre}</a></h3>'
            f'<p class="hm-route"><span class="visually-hidden">{tipo}</span><span>{e(equipo(de)["corto"])}</span>{ico("arrow-right", "icon icon--sm")}'
            f'<span class="visually-hidden"> a </span><span>{e(equipo(a)["corto"])}</span></p>'
            + meta,
            "hm-cromo--player"))
    cards.append(cromo(f'{puntos(5, 3, clase="hm-dots hm-cta-dots")}<p class="hm-cta__note">Nombres y datos de ejemplo.</p>'
                       f'<a class="btn btn--primary btn--end btn--wide" href="mercado.html">Ver todo<span class="visually-hidden"> el mercado de fichajes</span>{ico("arrow-right")}</a>',
                       "hm-cromo--cta"))
    return (
        '<div class="hm-paper hm-data"><div class="container hm-data__grid"><div class="hm-data__rail">'
        '<section class="hm-card hm-table" aria-labelledby="l1" data-module="L1">'
        '<div class="hm-head hm-head--sm"><h2 class="hm-h2 hm-h2--sm" id="l1">Liga BetPlay</h2>'
        f'<a class="link-action" href="datos.html#posiciones">Tabla{ico("caret-right", "icon icon--sm")}</a></div>'
        f'{C.tabla_posiciones("compacta", filas=20, datos="datafactory", scroll=True)}{C.fuente_datafactory()}</section>'
        f'{C.pauta("lateral")}</div>'
        f'<section class="hm-market" aria-labelledby="l4" data-module="L4">{cabecera_bloque("Mercado de fichajes", "l4")}'
        f'<ol class="hm-players" role="list">{"".join(cards)}</ol></section></div></div>')


def portada_programa():
    """M4 · El show de las mañanas en el azul del paquete: nombre enorme, foto con el recuadro del conductor, horario,
    días, dónde verlo y los programas anteriores como cromos de capítulo."""
    dias = [("L", "lunes", 1), ("M", "martes", 1), ("M", "miércoles", 1), ("J", "jueves", 1), ("V", "viernes", 1), ("S", "sábado, sin programa", 0), ("D", "domingo, sin programa", 0)]
    semana = "".join(f'<li class="hm-day{" is-on" if on else ""}"><abbr title="{t}">{d}</abbr></li>' for d, t, on in dias)
    caps = "".join(
        f'<li class="hm-cromo hm-cromo--ep"><h4 class="hm-cromo__t hm-cromo__t--ep"><a class="hm-stretch" href="video.html">{t}</a></h4>'
        + linea_meta([f'<span class="visually-hidden">Duración: </span>{dur}'], cat=f'<time datetime="{dt}">{d}</time>',
                     fin=f'<span class="hm-ep__play" aria-hidden="true">{ico("play-fill")}</span>') + '</li>'
        for dt, d, t, dur in ARCHIVO)
    contenido = (
        cabecera_bloque("El show de las mañanas", "m4", boton("Todos los programas", "videos.html#programas", "btn--secondary"), "hm-head--xl")
        + '<div class="hm-pgm__grid">'
        f'<figure class="hm-pgm__photo">{foto("js-1", "hm-pgm__img")}{recuadro_nombre("Juan Salvador Bárcena", "Con Juan Salvador Bárcena", "hm-lower--on-photo", "figcaption")}</figure>'
        '<div class="hm-pgm__info"><h3 class="hm-pgm__lead">De lunes a viernes, de <span class="hm-strip">10:00 a. m.</span> a 12:00 m.</h3>'
        f'<ul class="hm-week" role="list" aria-label="Días con programa">{semana}</ul>'
        '<h3 class="hm-sub">Dónde verlo</h3><ul class="hm-where" role="list">'
        f'<li><a class="hm-wh" href="en-vivo.html"><span class="hm-wh__i">{ico("monitor-play-fill")}</span><span class="hm-wh__b"><span class="hm-wh__t">En vivo, aquí en la web</span>'
        f'<span class="hm-wh__d">Video y chat mientras está al aire</span></span>{ico("caret-right", "icon icon--sm")}</a></li>'
        f'<li><a class="hm-wh" href="https://www.youtube.com/" target="_blank" rel="noopener"><span class="hm-wh__i">{ico("youtube-logo")}</span><span class="hm-wh__b">'
        f'<span class="hm-wh__t">En YouTube</span><span class="hm-wh__d">Suscríbase y reciba el aviso cuando empiece</span></span>{ico("arrow-up-right", "icon icon--sm")}'
        '<span class="visually-hidden"> (se abre en una pestaña nueva)</span></a></li></ul></div></div>'
        f'<h3 class="hm-sub hm-sub--arch">Programas anteriores</h3><ol class="hm-eps" role="list">{caps}</ol>')
    return bloque_color("pgm", contenido, "M4", "m4", puntos(10, 5, clase="hm-dots hm-pgm__dots") + diagonales("hm-diag hm-pgm__diag"))


def portada_shorts():
    """Papel · M6 Shorts: carril de embeds reales de YouTube en 9:16 (youtube-nocookie, sin autoplay; los tres primeros
    cargan de entrada y el resto en diferido), con flechas y barra de posición (main.js §6 y §6b)."""
    items = "".join(
        f'<li class="hm-short"><iframe class="hm-short__frame" src="https://www.youtube-nocookie.com/embed/{vid}" '
        f'title="Short de Habla Deportes: {e(titulo)}"{"" if i < 3 else " loading=" + chr(34) + "lazy" + chr(34)} '
        'allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe></li>'
        for i, (vid, _fecha, titulo) in enumerate(SHORTS))
    flechas = (f'<div class="hm-arrows"><button class="icon-btn" type="button" data-rail-prev aria-controls="hm-shorts-track">{ico("caret-left")}<span class="visually-hidden">Shorts anteriores</span></button>'
               f'<button class="icon-btn" type="button" data-rail-next aria-controls="hm-shorts-track">{ico("caret-right")}<span class="visually-hidden">Shorts siguientes</span></button></div>')
    herramientas = '<div class="hm-tools">' + flechas + boton("Ver todos", "shorts.html", sr=" los Shorts") + "</div>"
    return (
        '<section class="hm-paper hm-shorts" data-module="M6" aria-labelledby="s-shorts" data-rail><div class="container">'
        f'{cabecera_bloque("Shorts", "s-shorts", herramientas)}'
        '<div class="hm-shelf hm-shelf--shorts" id="hm-shorts-track" role="region" aria-label="Carril de Shorts, se desplaza de lado" tabindex="0" data-rail-track>'
        f'<ol class="hm-reel" role="list">{items}</ol></div></div></section>')


def portada_seleccion():
    """M7 · Selección Colombia: el único bloque amarillo."""
    contenido = (
        cabecera_bloque("Selección Colombia", "m7", boton("Ir a la Selección", "seleccion.html", "btn--primary"))
        + '<div class="hm-sel__grid"><article class="hm-sel__feat">'
        f'<div class="hm-sel__photo">{foto("seleccion-tecnico-retrato", "hm-sel__img")}</div>'
        '<p class="hm-tag hm-tag--sel">Convocatoria</p>'
        '<h3 class="hm-sel__t"><a class="hm-stretch" href="articulo.html">Qué pide el técnico al medio campo para el amistoso con Perú</a></h3>'
        '<p class="hm-sel__m"><time datetime="2026-11-06T11:00-05:00">Hace 9 horas</time> · 5 min de lectura</p></article>'
        '<div class="hm-sel__side">'
        f'<p class="hm-vs"><span class="hm-sticker hm-sticker--lg" aria-hidden="true">{escudo("peru", "hm-sticker__img")}</span><span class="hm-vs__t">Vs. Perú</span>'
        '<time class="hm-vs__d" datetime="2026-11-13T19:30-05:00">Vie 13 nov · 7:30 p. m.</time></p>'
        '<ul class="hm-sel__list" role="list">'
        '<li class="hm-sl"><a class="hm-sl__t hm-stretch" href="articulo.html">Perú, en cinco claves: cómo juega y dónde duele</a><span class="hm-sl__m">Rival · Hace 10 horas</span></li>'
        f'<li class="hm-sl"><a class="hm-sl__t hm-stretch" href="video.html"><span class="hm-sl__vid" aria-hidden="true">{ico("play-fill")}</span><span class="visually-hidden">Video: </span>'
        'Debate: ¿es Perú el rival ideal para esta fecha FIFA?</a><span class="hm-sl__m">Debate · 19 min</span></li></ul></div></div>')
    return bloque_color("sel", contenido, "M7", "m7", anillos("hm-rings hm-sel__rings", 140))


def portada_temas():
    """Papel · Temas: Fútbol colombiano (nota principal y tres cromos), Europa y Colombianos en el exterior."""
    fichas = []
    for img, tag, href, t, d, dt, when, read in FC_FICHAS:
        ventana = (f'<div class="hm-cromo__win">{foto(img, "hm-cromo__img")}</div>' if img else
                   f'<div class="hm-cromo__win hm-cromo__win--vid" aria-hidden="true"><span class="hm-ep__play">{ico("play-fill")}</span></div>')
        sr = '<span class="visually-hidden">Video: </span>' if not img else ""
        fichas.append(cromo(f'{ventana}<h3 class="hm-cromo__t"><a class="hm-stretch" href="{href}">{sr}{t}</a></h3><p class="hm-cromo__dek">{d}</p>'
                            f'{linea_meta([f"<time datetime={chr(34)}{dt}{chr(34)}>{when}</time>", read], cat=tag)}', "hm-cromo--topic"))

    def lado(T):
        filas = []
        for img, href, t, place, dt, when, read in T["rows"]:
            th = (foto(img, "hm-row__img") if img else f'<span class="hm-row__img hm-row__img--vid" aria-hidden="true"><span class="hm-ep__play hm-ep__play--sm">{ico("play-fill")}</span></span>')
            pl = f'<span class="hm-place">{ico("map-pin", "icon icon--sm")}{place}</span> · ' if place else ""
            vid = href == "video.html"
            rd = f'<span class="visually-hidden">Duración: </span>{read}' if vid else read
            vsr = '<span class="visually-hidden">Video: </span>' if vid else ""
            filas.append(f'<li class="hm-row">{th}<div class="hm-row__b"><h3 class="hm-row__t"><a class="hm-stretch" href="{href}">'
                         f'{vsr}{t}</a></h3><p class="hm-cromo__meta">{pl}<time datetime="{dt}">{when}</time> · {rd}</p></div></li>')
        a, k, c = T["title"]
        pl = f'<span class="hm-place">{ico("map-pin", "icon icon--sm")}{T["place"]}</span> · ' if T["place"] else ""
        return (f'<section class="hm-topic" aria-labelledby="{T["sid"]}" data-module="{T["mod"]}">'
                f'{cabecera_bloque(T["name"], T["sid"], boton("Ver todo", T["href"], sr=" de " + T["name"], colapsa=len(T["name"]) > 12), "hm-head--sm")}'
                f'<article class="hm-topic__lead">{foto(T["lead"], "hm-topic__img")}<p class="hm-tag">{T["tag"]}</p>'
                f'<h3 class="hm-topic__t"><a class="hm-stretch" href="articulo.html">{a}<span class="hm-strip">{k}</span>{c}</a></h3>'
                f'<p class="hm-cromo__dek">{T["dek"]}</p><p class="hm-cromo__meta">{pl}<time datetime="{T["dt"]}">{T["when"]}</time> · {T["read"]}</p></article>'
                f'<ul class="hm-rows" role="list">{"".join(filas)}</ul></section>')
    return (
        '<div class="hm-paper hm-temas"><div class="container">'
        '<section class="hm-fc" aria-labelledby="t-fc" data-module="T-fc">'
        f'{cabecera_bloque("Fútbol colombiano", "t-fc", boton("Ver todo", "noticias.html?tema=futbol-colombiano", sr=" de Fútbol colombiano"))}'
        f'<article class="hm-fc__lead">{foto("tema-fc-3", "hm-fc__img")}<div class="hm-fc__b"><p class="hm-tag">Análisis</p>'
        '<h3 class="hm-fc__t"><a class="hm-stretch" href="articulo.html">Abajo de la tabla: cuatro equipos y un <span class="hm-strip">descenso</span> que ya se calcula</a></h3>'
        '<p class="hm-cromo__dek">Con 15 puntos el último y 18 el 19.º, la tabla del promedio empieza a pesar más que la de la Liga.</p>'
        '<p class="hm-cromo__meta"><time datetime="2026-11-06T08:00-05:00">Hace 3 horas</time> · 4 min de lectura</p></div></article>'
        f'<ul class="hm-topics" role="list">{"".join(fichas)}</ul></section>'
        f'<div class="hm-pair">{lado(TEMA_EU)}{lado(TEMA_EX)}</div>'
        f'<p class="hm-note hm-credits">{CREDITOS_FOTOS}</p></div></div>')


REGISTRO_PORTADA = {f.__name__: f for f in [portada_apertura, portada_hoy, portada_junior, portada_datos, portada_programa, portada_shorts,
                                            portada_seleccion, portada_temas]}
