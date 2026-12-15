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
from datos import DF, DIAS_LARGO, MESES_LARGO, dia_corto, equipo, fecha, hora, hora_iso
from nucleo import e, escudo, icono

TITULAR_PROGRAMA = "El refuerzo de Junior que nadie esperaba"
ESCALETA = [("10:00", "Apertura y titulares", "Lo que pasó anoche y lo que se juega hoy"),
            ("10:30", "Junior en primer plano", "Análisis, plantel y la previa del próximo partido"),
            ("11:00", "Selección y mercado", "Convocatoria, rivales y fichajes"),
            ("11:30", "El debate de los oyentes", "Llamadas y mensajes al aire hasta las 12:00 m.")]
# Últimos programas (canal de YouTube de Habla Deportes, feed público): clave de miniatura, fecha (datetime y texto) y titular sin emojis
ARCHIVO = [("prog-1", "2026-12-14", "Lun 14 dic", "¡Llegó Calvo y suena otro delantero! ¿Sale Paiva de Junior?"),
           ("prog-2", "2026-12-14", "Lun 14 dic", "¡Llegó el defensa central! Francisco Calvo está en Barranquilla para ser jugador de Junior"),
           ("prog-3", "2026-12-11", "Vie 11 dic", "Junior confirma refuerzos: suena un 10 desde México, del foco a Fabrizio Romano")]
MERCADO = [  # estado, clase, fecha (datetime, texto), nombre, de, a (claves de equipo)
    ("Negociando", "talks", "2026-11-05", "Ayer", "Jhon Mosquera", "medellin", "junior"),
    ("Cerrado", "closed", "2026-11-04", "Mié 4 nov", "Kevin Arboleda", "tolima", "junior"),
    ("Rumor", "rumor", "2026-11-02", "Lun 2 nov", "Mateo Sosa", "millonarios", "junior"),
    ("Negociando", "talks", "2026-10-30", "Vie 30 oct", "Yair Palacios", "america", "medellin"),
    ("Cerrado", "closed", "2026-10-28", "Mié 28 oct", "Dylan Ortega", "medellin", "millonarios"),
]
# Shorts reales del canal de Habla Deportes (feed público de YouTube, UCm_25dALt4-r7C0wSsbaxzA): id, fecha y título tal como los publicó el canal (sin emojis)
SHORTS = [("-GKltvNZE9w", "2026-12-14", "Lun 14 dic", "¿Franco Cristaldo tiene números para convencer a la hinchada de Junior?"),
          ("kUaUm_YaXdo", "2026-12-14", "Lun 14 dic", "¿Franco Cristaldo a Junior? ¿Sería un buen refuerzo?"),
          ("qjbzmkvdZuI", "2026-12-14", "Lun 14 dic", "La necesidad de Junior por contratar a un delantero para 2027"),
          ("1a5iD7dVQTI", "2026-12-14", "Lun 14 dic", "Francisco Calvo llegó a Barranquilla para ser nuevo jugador de Junior."),
          ("J-KJDLxGEhI", "2026-12-14", "Lun 14 dic", "“Vengo a un club ganador (Junior), con la expectativa de salir campeón”: Francisco Calvo."),
          ("IphJyT9VMgc", "2026-12-11", "Vie 11 dic", "¿Guillermo Paiva puede ser moneda de cambio y saldría de Junior?"),
          ("dmJakI8edBM", "2026-12-11", "Vie 11 dic", "¿Qué es mejor para Junior con Milton Giménez? ¿Comprar o pedirlo prestado?"),
          ("WaRvB-iKv3s", "2026-12-11", "Vie 11 dic", "Milton Jiménez no juega desde septiembre: ¿es buen fichaje para Junior?"),
          ("DyIOfIJnuB8", "2026-12-11", "Vie 11 dic", "¿Luis Quiñones y Duvan Vergara en Junior?: así sería el equipazo")]
FC_FICHAS = [("tema-fc-1", "Previa", "articulo.html", "Tolima y América se miran en la zona media: la Fecha 20 los empareja",
              "Los dos llegan con rachas opuestas al sábado en Ibagué; lo que se juegan en la lucha por los cuadrangulares.", "2026-11-06T06:30-05:00", "Hace 5 horas", "4 min de lectura"),
             ("tema-fc-2", "Táctica", "articulo.html", "Millonarios y Medellín cierran la fecha con un duelo de contrastes",
              "Uno defiende de más, el otro ataca de más. El domingo se mide cuál idea rinde mejor.", "2026-11-05", "Ayer", "5 min de lectura"),
             (None, "Video", "video.html", "La mesa elige al técnico revelación del semestre en la Liga",
              "Tres candidatos, una votación y una discusión que se fue de las manos.", "2026-11-04", "Mié 4 nov", "24 min")]
TEMA_EU = dict(sid="t-eu", mod="T-eu", name="Europa", href="index.html#t-eu", lead="tema-eu-3", tag="Análisis",
               title=("Un grande de Inglaterra pierde el ", "liderato", ": tres razones del tropiezo"),
               dek="Una racha de cuatro partidos sin ganar y un problema de salida que el rival supo explotar.", dt="2026-11-05", when="Ayer", read="5 min de lectura", place=None,
               rows=[("tema-eu-1", "articulo.html", "El clásico de España que se decide por las bandas", None, "2026-11-03", "Mar 3 nov", "6 min de lectura"),
                     ("tema-eu-2", "articulo.html", "Qué se espera de la Champions esta semana: cinco partidos para no perderse", None, "2026-11-02", "Lun 2 nov", "4 min de lectura"),
                     (None, "video.html", "Europa en diez minutos: lo que dejó el fin de semana", None, "2026-11-02", "Lun 2 nov", "11 min")])
TEMA_EX = dict(sid="t-ex", mod="T-ex", name="Colombianos en el exterior", href="index.html#t-ex", lead="tema-ex-1", tag="Portugal",
               title=("El extremo colombiano que gana ", "minutos", " en un club de Portugal"),
               dek="Pasó de suplente a titular en tres semanas. Lo que cambió en su rol y lo que le pide el entrenador.", dt="2026-11-05", when="Ayer", read="4 min de lectura", place="Portugal",
               rows=[("tema-ex-3", "articulo.html", "Un delantero colombiano en la liga de Brasil llega al décimo gol", "Brasil", "2026-11-04", "Mié 4 nov", "4 min de lectura"),
                     ("tema-ex-2", "articulo.html", "Colombianos en Europa: quién juega, quién espera y quién vuelve", "Europa", "2026-11-02", "Lun 2 nov", "6 min de lectura"),
                     (None, "video.html", "El arquero colombiano de la liga de México que se volvió especialista en penales", "México", "2026-11-01", "Dom 1 nov", "12 min")])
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
SIGLAS = {"Pasto": "PAS", "Junior": "JUN", "Llaneros": "LLA", "Boyacá Chicó": "BOY", "Int. de Bogotá": "INT", "Santa Fe": "SFE",
          "Nacional": "NAC", "Once Caldas": "ONC", "Águilas D.": "AGU", "Medellín": "DIM", "Cúcuta": "CUC", "Jaguares": "JAG",
          "Bucaramanga": "BUC", "Fortaleza": "FOR", "Alianza": "ALI", "América": "AME", "Cali": "CAL", "Pereira": "PER",
          "Tolima": "TOL", "Millonarios": "MIL"}  # siglas de tres letras de la banda; confirmar con Datafactory


def _banda_partidos():
    """Banda de marcadores de la Fecha (Datafactory) pegada al pie de la apertura: rótulo con borde en diagonal, un partido por
    celda (escudo, sigla, marcador, estado) y flechas. Reutiliza el comportamiento de main.js («Tira de partidos»)."""
    ref = C._df_ref()
    tor = DF["torneo"]
    celdas = []
    for p in DF["partidos"]:
        loc, vis = equipo(p["local"]), equipo(p["visitante"])
        jr = "junior" in (p["local"], p["visitante"])
        final = p["estado"] == "final"
        dia = dia_corto(p["dia"], mayus=False, ref=ref)
        lector = (f'{loc["corto"]} {p["gl"]}, {vis["corto"]} {p["gv"]}, final, {dia}.' if final else
                  f'{loc["corto"]} contra {vis["corto"]}, {dia}, {hora(p["hora"])}.')
        centro = (f'{p["gl"]}<i></i>{p["gv"]}' if final else f'<time datetime="{hora_iso(p["dia"], p["hora"])}">{e(hora(p["hora"]))}</time>')
        estado = "Final" if final else e(dia)
        sg = lambda eq: SIGLAS.get(eq["corto"], eq["corto"][:3].upper())
        celdas.append(
            f'<li class="bd-i{" is-junior" if jr else ""}"><a class="bd-m" href="datos.html#hoy">'
            f'<span class="visually-hidden">{e(lector)}{" Partido de Junior." if jr else ""}</span>'
            f'<span class="bd-m__r" aria-hidden="true">{escudo(p["local"], "bd-crest")}<span class="bd-m__c">{sg(loc)}</span>'
            f'<span class="bd-m__s{" bd-m__s--hora" if not final else ""}">{centro}</span><span class="bd-m__c">{sg(vis)}</span>'
            f'{escudo(p["visitante"], "bd-crest")}</span><span class="bd-m__e" aria-hidden="true">{estado}</span></a></li>')
    flecha = lambda d, n, ic: (f'<button class="bd-arrow" type="button" data-tira-dir="{d}">{ico(ic)}<span class="visually-hidden">{n}</span></button>')
    return (f'<section class="bd" data-tira aria-labelledby="tira-t"><div class="bd__in">'
            f'<div class="bd__lab"><h2 id="tira-t">Fecha {e(str(tor["fecha"]))}</h2><p>{e(tor["nombre"])}</p></div>'
            f'<ol class="bd__l" role="list" data-tira-list>{"".join(celdas)}</ol>'
            f'<div class="bd__ctl">{flecha(-1, "Partidos anteriores", "caret-left")}{flecha(1, "Partidos siguientes", "caret-right")}'
            f'<a class="bd__all" href="datos.html#hoy">Todos los partidos</a></div></div></section>')


def portada_apertura():
    """M1 · Apertura: foto del programa a todo el ancho que se disuelve en el marino, titular centrado con la tira tras «nadie»,
    «Ver el programa» (reproduce el video o la transmisión sobre la portada, main.js §8) y la banda de marcadores de la Fecha.
    Sin JS, con ahorro de datos o en file:// el botón es un enlace a la página del video."""
    palabras = " ".join(f'<span class="hm-w{" hm-key" if w == "nadie" else ""}" style="--i:{i}"><span>{w}</span></span>'
                        for i, w in enumerate(TITULAR_PROGRAMA.split(" ")))
    prog = (
        '<div class="ho__top ho__slide ho__slide--prog is-active" data-ho-slide data-hero-player data-video="sbECwF3dEaI" data-channel="UCm_25dALt4-r7C0wSsbaxzA" '
        'role="group" aria-roledescription="diapositiva" aria-label="1 de 4">'
        f'<div class="ho__stage"><div class="ho__photo" data-hero-photo>{foto("js-2", "ho__img", prioridad=True)}</div>'
        f'<button class="btn btn--secondary ho__close" type="button" data-hero-close hidden>{ico("x")}Cerrar video</button></div>'
        '<div class="container ho__in"><div class="ho__copy">'
        f'<h2 class="hm-hero__h" id="hero-title"><a href="video.html"><span class="visually-hidden">Video: {TITULAR_PROGRAMA}</span>'
        f'<span aria-hidden="true">{palabras}</span></a></h2>'
        f'<div class="ho__acts"><a class="btn btn--secondary btn--lg ho__play" href="video.html" data-hero-play>{ico("play-fill")}<span data-hero-txt>Ver el programa</span></a>'
        f'<a class="link-action ho__yt" href="video.html">Ver en YouTube{ico("arrow-up-right", "icon icon--sm")}</a></div>'
        '</div></div></div>')
    notas = ""
    for i, (url, clave, tema, titulo, _meta) in enumerate(C.NOTICIAS_HERO, start=2):
        notas += (
            f'<div class="ho__top ho__slide ho__slide--nota" data-ho-slide role="group" aria-roledescription="diapositiva" aria-label="{i} de 4" inert>'
            f'<div class="ho__stage"><div class="ho__photo">{foto(clave, "ho__img")}</div></div>'
            f'<div class="container ho__in"><div class="ho__copy"><p class="ho__cat">{e(tema)}</p><h2 class="ho__nt">{e(titulo)}</h2>'
            f'<div class="ho__acts"><a class="btn btn--secondary btn--lg btn--end ho__play" href="{e(url)}">Leer nota{ico("arrow-right")}'
            f'<span class="visually-hidden">: {e(titulo)}</span></a></div></div></div></div>')
    puntos_nav = "".join(
        '<button class="ho__dot{}" type="button" data-ho-dot="{}" aria-label="Destacado {} de 4"{}><span></span></button>'.format(
            " is-active" if i == 0 else "", i, i + 1, ' aria-current="true"' if i == 0 else "") for i in range(4))
    nav = ('<div class="ho__nav">'
           f'<button class="ho__arr" type="button" data-ho-prev>{ico("caret-left")}<span class="visually-hidden">Destacado anterior</span></button>'
           f'<div class="ho__dots" role="group" aria-label="Elegir destacado">{puntos_nav}</div>'
           f'<button class="ho__arr" type="button" data-ho-next>{ico("caret-right")}<span class="visually-hidden">Destacado siguiente</span></button></div>')
    return (
        '<section class="hm-blk ho" data-module="M1" data-ho-car style="--hm-bg:var(--brand-900)" role="region" aria-roledescription="carrusel" aria-label="Destacados de la portada">'
        f'<div class="ho__slides">{prog}{notas}</div>{nav}'
        f'{_banda_partidos()}</section>')


def portada_hoy():
    """Papel · «Últimas noticias»: la principal (foto 16:9, categoría, titular grande) y cinco más en lista con miniatura, a la misma
    altura que la principal. Título de sección en tira con el borde irregular (patrón de títulos de la portada)."""
    notas = C.NOTICIAS_DIA_FOTO
    def datos(n):
        url, clave, tema, titulo, meta = n
        return url, clave, tema, titulo, meta.split(" · ")[0]
    url, clave, tema, titulo, cuando = datos(notas[0])
    principal = (f'<article class="nw-lead"><div class="nw-lead__win">{foto(clave, "nw-lead__img", prioridad=True)}</div>'
                 f'<p class="nw-c">{e(tema)}</p><h3 class="nw-lead__t"><a class="nw-a" href="{e(url)}">{e(titulo)}</a></h3><p class="nw-m">{cuando}</p></article>')
    filas = []
    for n in notas[1:6]:
        url, clave, tema, titulo, cuando = datos(n)
        filas.append(f'<li class="nw-row"><span class="nw-th">{foto(clave, "nw-th__img")}</span><div class="nw-row__b"><p class="nw-c">{e(tema)}</p>'
                     f'<h3 class="nw-row__t"><a class="nw-a" href="{e(url)}">{e(titulo)}</a></h3><p class="nw-m">{cuando}</p></div></li>')
    cab = ('<div class="th"><h2 class="th__h" id="hm-news"><span class="th__tab">Últimas noticias</span></h2><span class="th__rule" aria-hidden="true"></span></div>')
    return ('<section class="hm-paper hm-today nw" aria-labelledby="hm-news"><div class="container hm-news" data-module="M2">'
            f'{cab}<div class="nw-g">{principal}<ol class="nw-list" role="list">{"".join(filas)}</ol></div></div></section>')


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


# Próximo partido de Junior: en producción lo entrega Datafactory en el mismo formato de «partidos» (estado «programado»); la
# foto actual de la maqueta solo trae la Fecha 19 ya jugada, así que se usa este dato de ejemplo mientras no exista.
PROXIMO_JUNIOR = next((x for x in DF["partidos"] if "junior" in (x["local"], x["visitante"]) and x["estado"] != "final"), None) or {
    "local": "junior", "visitante": "millonarios", "dia": "2026-11-22", "hora": "6:10 p.m.", "estado": "programado",
    "estadio": "Estadio Metropolitano"}


def portada_junior():
    """M3 + M5 · Junior: el único bloque rojo. Arriba, la noticia del último partido: marcador y titular a la izquierda
    (Datafactory) y la foto de esa misma noticia a la derecha; debajo, el próximo partido (Datafactory)."""
    p = _partido_junior()
    n = PROXIMO_JUNIOR
    rival = equipo(n["visitante"] if n["local"] == "junior" else n["local"])
    rival_k = n["visitante"] if n["local"] == "junior" else n["local"]
    loc, vis = equipo(n["local"]), equipo(n["visitante"])
    dia = fecha(n["dia"])
    cuando = f'{DIAS_LARGO[dia.weekday()].capitalize()} {dia.day} de {MESES_LARGO[dia.month - 1]}, {hora(n["hora"])}'
    marcador = (f'<span class="visually-hidden">{e(p["lector"])}</span><span class="hm-score__team" aria-hidden="true">{e(p["loc"]["corto"])}</span>'
                f'<span class="hm-score__n" aria-hidden="true">{p["gl"]}</span><span class="hm-score__sep" aria-hidden="true"></span>'
                f'<span class="hm-score__n" aria-hidden="true">{p["gv"]}</span><span class="hm-score__team" aria-hidden="true">{e(p["vis"]["corto"])}</span>')
    cab = ('<div class="th th--on-dark"><h2 class="th__h" id="m5"><span class="th__tab">Junior FC</span></h2><span class="th__rule" aria-hidden="true"></span>'
           f'{boton("Ir a Junior FC", "junior.html", "btn--secondary btn--on-dark")}</div>')
    contenido = (
        cab
        + '<div class="jf-top">'
        f'<a class="jf-photo" href="junior.html#partidos" tabindex="-1" aria-hidden="true">{foto("junior-bicampeon", "jf-photo__img", alt="")}'
        f'<span class="jf-crests"><span class="hm-sticker hm-sticker--a">{escudo("junior", "hm-sticker__img")}</span><span class="hm-sticker hm-sticker--b">{escudo(p["rival"], "hm-sticker__img")}</span></span></a>'
        '<article class="jf-match" aria-labelledby="pj-t">'
        '<p class="hm-band-jr">El partido de Junior</p>'
        f'<p class="hm-score">{marcador}</p>'
        f'<h3 class="jf-match__t" id="pj-t"><a href="junior.html#partidos">{e(p["titulo"])}</a></h3>'
        f'<p class="jf-match__m">{e(p["torneo"]["nombre"])} · Fecha {p["torneo"]["fecha"]} · {e(p["cuando"])}</p>'
        f'<ul class="hm-facts" role="list"><li><span class="hm-facts__n">{p["pos"]}.º</span><span class="hm-facts__l">en la tabla</span></li>'
        f'<li><span class="hm-facts__n">{p["pts"]}</span><span class="hm-facts__l">puntos</span></li>'
        f'<li><span class="hm-facts__n">{p["dif"]}</span><span class="hm-facts__l">pts del 8.º</span></li></ul>'
        f'<div class="jf-acts"><a class="btn btn--primary btn--on-dark btn--end" href="junior.html#partidos">Ver la crónica<span class="visually-hidden">: {e(p["lector"])}</span>{ico("arrow-right")}</a>'
        f'<a class="hm-textlink" href="datos.html#hoy">Todos los partidos de la fecha{ico("caret-right", "icon icon--sm")}</a></div></article></div>'
        '<div class="jf-next"><p class="hm-band-jr">Próximo partido</p>'
        f'<p class="jf-next__vs"><span class="visually-hidden">{e(loc["corto"])} contra {e(vis["corto"])}</span>'
        f'<span class="hm-sticker hm-sticker--sm" aria-hidden="true">{escudo("junior", "hm-sticker__img")}</span>'
        f'<span class="jf-next__x" aria-hidden="true">vs.</span>'
        f'<span class="hm-sticker hm-sticker--sm" aria-hidden="true">{escudo(rival_k, "hm-sticker__img")}</span></p>'
        f'<div class="jf-next__b"><p class="jf-next__t">Junior vs. {e(rival["corto"])}</p>'
        f'<p class="jf-next__m"><time datetime="{hora_iso(n["dia"], n["hora"])}">{cuando}</time>'
        + (f' · {e(n["estadio"])}' if n.get("estadio") else "") + '</p></div>'
        f'<a class="btn btn--primary btn--on-dark btn--end" href="junior.html#partidos">Ver la previa<span class="visually-hidden">: Junior contra {e(rival["corto"])}</span>{ico("arrow-right")}</a></div>')
    return bloque_color("jr", contenido, "M3 M5", "m5")


def _cab_seccion(titulo, hid, href, texto, oscuro=False, sr=""):
    """Cabecera de sección: título en tira con borde irregular, línea fina y botón secundario (patrón de la portada)."""
    cls, tipo = ("th th--on-dark", "btn--secondary btn--on-dark") if oscuro else ("th", "btn--secondary")
    return (f'<div class="{cls}"><h2 class="th__h" id="{hid}"><span class="th__tab">{titulo}</span></h2><span class="th__rule" aria-hidden="true"></span>'
            f'{boton(texto, href, tipo, sr=sr)}</div>')


def portada_datos():
    """Papel · L1 Liga BetPlay (tabla Datafactory y pauta lateral) y, en un bloque marino, L4 Mercado de fichajes: cinco fichas
    con los escudos solapados, el estado, el nombre, la ruta y la fecha."""
    fichas = []
    for st, kc, dt, when, nombre, de, a in MERCADO:
        tipo = "Llega a Junior. " if a == "junior" else "Entre otros clubes. "
        fichas.append(
            f'<li class="mk-c"><div class="mk-pair" aria-hidden="true">{escudo(de, "mk-crest")}{escudo(a, "mk-crest")}</div>'
            f'<p class="mk-st mk-st--{kc}">{st}</p><h3 class="mk-n"><a class="mk-a" href="mercado.html">{nombre}</a></h3>'
            f'<p class="mk-r"><span class="visually-hidden">{tipo}</span>{e(equipo(de)["corto"])} <span aria-hidden="true">→</span>'
            f'<span class="visually-hidden"> a </span> {e(equipo(a)["corto"])}</p><p class="mk-t"><time datetime="{dt}">{when}</time></p></li>')
    liga = (
        '<div class="hm-paper hm-data ld"><div class="container">'
        f'<section class="ld-liga" aria-labelledby="l1" data-module="L1">{_cab_seccion("Liga BetPlay", "l1", "datos.html#posiciones", "Ver la tabla")}'
        f'<div class="ld-grid"><div class="ld-table">{C.tabla_posiciones("compacta", filas=20, datos="datafactory", scroll=True)}{C.fuente_datafactory()}</div>'
        f'<div class="ld-ad">{C.pauta("lateral")}</div></div></section></div></div>')
    mercado = (
        '<section class="hm-blk mk-dark" style="--hm-bg:var(--brand-900)" data-module="L4" aria-labelledby="l4"><div class="container">'
        f'{_cab_seccion("Temporada de humo", "l4", "mercado.html", "Ver todo", True)}'
        f'<ol class="mk-l mk4" role="list">{"".join(fichas)}</ol></div></section>')
    return liga + mercado


def portada_programa():
    """M4 · El show de las mañanas en el azul del paquete: título en tira, foto del programa con el recuadro del conductor,
    horario, días, dos acciones y los programas anteriores como videos con su miniatura."""
    dias = [("L", "lunes", 1), ("M", "martes", 1), ("M", "miércoles", 1), ("J", "jueves", 1), ("V", "viernes", 1), ("S", "sábado, sin programa", 0), ("D", "domingo, sin programa", 0)]
    semana = "".join(f'<li class="hm-day{" is-on" if on else ""}"><abbr title="{t}">{d}</abbr></li>' for d, t, on in dias)
    caps = "".join(
        f'<li class="pg-ep"><div class="pg-ep__win">{foto(k, "pg-ep__img", alt="")}<span class="pg-ep__play" aria-hidden="true">{ico("play-fill")}</span></div>'
        f'<p class="pg-ep__m"><time datetime="{dt}">{d}</time></p>'
        f'<h4 class="pg-ep__t"><a class="pg-ep__a" href="video.html"><span class="visually-hidden">Video: </span>{e(t)}</a></h4></li>'
        for k, dt, d, t in ARCHIVO)
    contenido = (
        _cab_seccion("El show de las mañanas", "m4", "videos.html#programas", "Todos los programas", True)
        + '<div class="pg-top">'
        f'<figure class="pg-photo">{foto("js-1", "pg-photo__img")}{recuadro_nombre("Juan Salvador Bárcena", "Con Juan Salvador Bárcena", "hm-lower--on-photo", "figcaption")}</figure>'
        '<div class="pg-info"><h3 class="hm-pgm__lead">De lunes a viernes, de <span class="hm-strip">10:00 a. m.</span> a 12:00 m.</h3>'
        f'<ul class="hm-week" role="list" aria-label="Días con programa">{semana}</ul>'
        f'<div class="pg-acts"><a class="btn btn--primary btn--on-dark btn--end" href="en-vivo.html">Ver en vivo{ico("arrow-right")}</a>'
        f'<a class="btn btn--secondary btn--on-dark btn--end" href="https://www.youtube.com/" target="_blank" rel="noopener">En YouTube{ico("arrow-up-right")}'
        '<span class="visually-hidden"> (se abre en una pestaña nueva)</span></a></div></div></div>'
        f'<h3 class="pg-sub">Programas anteriores</h3><ol class="pg-eps" role="list">{caps}</ol>')
    return bloque_color("pgm", contenido, "M4", "m4")


def portada_shorts():
    """Papel · M6 Shorts: carril de embeds reales de YouTube en 9:16 (youtube-nocookie, sin autoplay; los tres primeros
    cargan de entrada y el resto en diferido), con flechas y barra de posición (main.js §6 y §6b)."""
    items = "".join(
        f'<li class="hm-short"><iframe class="hm-short__frame" src="https://www.youtube-nocookie.com/embed/{vid}" '
        f'title="Short de Habla Deportes: {e(titulo)}"{"" if i < 3 else " loading=" + chr(34) + "lazy" + chr(34)} '
        'allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe>'
        f'<p class="sh-m"><time datetime="{dt}">{fecha}</time></p><h3 class="sh-t">{e(titulo)}</h3></li>'
        for i, (vid, dt, fecha, titulo) in enumerate(SHORTS))
    flechas = (f'<div class="hm-arrows"><button class="icon-btn" type="button" data-rail-prev aria-controls="hm-shorts-track">{ico("caret-left")}<span class="visually-hidden">Shorts anteriores</span></button>'
               f'<button class="icon-btn" type="button" data-rail-next aria-controls="hm-shorts-track">{ico("caret-right")}<span class="visually-hidden">Shorts siguientes</span></button></div>')
    herramientas = '<div class="sh-tools">' + flechas + boton("Ver todos", "shorts.html", "btn--secondary", sr=" los Shorts") + "</div>"
    return (
        '<section class="hm-paper hm-shorts sh" data-module="M6" aria-labelledby="s-shorts" data-rail><div class="container">'
        f'<div class="th"><h2 class="th__h" id="s-shorts"><span class="th__tab">Shorts</span></h2><span class="th__rule" aria-hidden="true"></span>{herramientas}</div>'
        '<div class="hm-shelf hm-shelf--shorts" id="hm-shorts-track" role="region" aria-label="Carril de Shorts, se desplaza de lado" tabindex="0" data-rail-track>'
        f'<ol class="hm-reel" role="list">{items}</ol></div></div></section>')


def portada_seleccion():
    """M7 · Selección Colombia: el único bloque amarillo. Título en tira marino; un bloque marino con la foto, la nota principal y el
    próximo partido; y las dos notas de apoyo en dos columnas."""
    play = ico("play-fill")
    contenido = (
        _cab_seccion("Selección Colombia", "m7", "seleccion.html", "Ir a la Selección")
        + '<div class="se-box"><div class="se-box__ph">' + foto("seleccion-tecnico-retrato", "se-box__img") + '</div>'
        '<div class="se-box__b"><article class="se-box__a"><p class="hm-tag hm-tag--sel">Convocatoria</p>'
        '<h3 class="se-t"><a class="hm-stretch" href="articulo.html">Qué pide el técnico al medio campo para el amistoso con Perú</a></h3>'
        '<p class="se-m"><time datetime="2026-11-06T11:00-05:00">Hace 9 horas</time> · 5 min de lectura</p></article>'
        f'<p class="se-box__p"><span class="se-crest">{escudo("peru", "se-crest__img")}</span><span><b class="se-box__k">Próximo partido</b><br>'
        'Vs. Perú · <time datetime="2026-11-13T19:30-05:00">Vie 13 nov · 7:30 p. m.</time></span></p></div></div>'
        '<ul class="se-two" role="list">'
        '<li class="se-n"><a class="se-n__a hm-stretch" href="articulo.html">Perú, en cinco claves: cómo juega y dónde duele</a><span class="se-n__m">Rival · Hace 10 horas</span></li>'
        f'<li class="se-n"><a class="se-n__a hm-stretch" href="video.html"><span class="se-n__v" aria-hidden="true">{play}</span><span class="visually-hidden">Video: </span>'
        'Debate: ¿es Perú el rival ideal para esta fecha FIFA?</a><span class="se-n__m">Debate · 19 min</span></li></ul>')
    return bloque_color("sel", contenido, "M7", "m7").replace('class="hm-blk hm-sel"', 'class="hm-blk hm-sel se"', 1)


def portada_temas():
    """Papel · Temas: tres secciones apiladas, cada una con su portada grande (distintas entre sí) y tres notas con foto grande."""
    def nota(img, href, t, meta):
        vid = href == "video.html"
        th = foto(img, "tm-i__img") if img else f'<span class="tm-i__vid" aria-hidden="true">{ico("play-fill")}</span>'
        sr = '<span class="visually-hidden">Video: </span>' if vid else ""
        return (f'<li class="tm-i"><div class="tm-i__ph">{th}</div><div class="tm-i__b"><h4 class="tm-i__t"><a class="hm-stretch" href="{href}">{sr}{t}</a></h4>'
                f'<p class="tm-i__m">{meta}</p></div></li>')

    def tema(sid, mod, nombre, href, clase, lead, tag, titulo, meta, notas):
        return (f'<section class="tm tm--d" aria-labelledby="{sid}" data-module="{mod}">'
                f'{_cab_seccion(nombre, sid, href, "Ver todo", sr=" de " + nombre)}'
                f'<article class="tm-cv {clase}"><div class="tm-cv__ph">{foto(lead, "tm-img")}</div><div class="tm-cv__b"><p class="hm-tag">{tag}</p>'
                f'<h3 class="tm-cv__t"><a class="hm-stretch" href="articulo.html">{titulo}</a></h3><p class="hm-cromo__meta">{meta}</p></div></article>'
                f'<ul class="tm-list tm-list--3 tm-list--big" role="list">{"".join(notas)}</ul></section>')

    fc = [nota(img, href, t, f'<time datetime="{dt}">{when}</time> · {read}') for img, _tag, href, t, _dek, dt, when, read in FC_FICHAS]

    def lado(T):
        n = []
        for img, href, t, place, dt, when, read in T["rows"]:
            pl = f'{place} · ' if place else ""
            rd = f'<span class="visually-hidden">Duración: </span>{read}' if href == "video.html" else read
            n.append(nota(img, href, t, f'{pl}<time datetime="{dt}">{when}</time> · {rd}'))
        a, k, c = T["title"]
        pl = f'<span class="hm-place">{ico("map-pin", "icon icon--sm")}{T["place"]}</span> · ' if T["place"] else ""
        return a + k + c, f'{pl}<time datetime="{T["dt"]}">{T["when"]}</time> · {T["read"]}', n

    t_eu, m_eu, n_eu = lado(TEMA_EU)
    t_ex, m_ex, n_ex = lado(TEMA_EX)
    return (
        '<div class="hm-paper hm-temas"><div class="container">'
        + tema("t-fc", "T-fc", "Fútbol colombiano", "index.html#t-fc", "tm-cv--wide", "tema-fc-3", "Análisis",
               "Abajo de la tabla: cuatro equipos y un descenso que ya se calcula",
               '<time datetime="2026-11-06T08:00-05:00">Hace 3 horas</time> · 4 min de lectura', fc)
        + tema("t-eu", "T-eu", "Europa", TEMA_EU["href"], "tm-cv--wide tm-cv--rev tm-cv--azul", TEMA_EU["lead"], TEMA_EU["tag"], t_eu, m_eu, n_eu)
        + tema("t-ex", "T-ex", "Colombianos en el exterior", TEMA_EX["href"], "tm-cv--over", TEMA_EX["lead"], TEMA_EX["tag"], t_ex, m_ex, n_ex)
        + '</div></div>')


REGISTRO_PORTADA = {f.__name__: f for f in [portada_apertura, portada_hoy, portada_junior, portada_datos, portada_programa, portada_shorts,
                                            portada_seleccion, portada_temas]}
