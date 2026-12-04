#!/usr/bin/env python3
"""Moodboard de referentes para el hero: html/nueva/opciones/moodboard-hero.html

Encargo (ronda 5 del hero): antes de diseñar más, una investigación real de referentes visuales de héroes y
portadas con video, en seis familias (A medios deportivos, B streaming y TV, C editoriales y programas de video,
D identidad de programa y gráficos de broadcast, E sitios galardonados 2025 y 2026, F tendencias de UI), con
una síntesis de patrones y tres direcciones posibles con croquis, para que el cliente elija antes de diseñar.

Fuentes: cada referente se verificó el 1 de diciembre de 2026 (curl o navegador). La imagen es la og:image de
la página o una imagen pública del propio sitio, enlazada directamente (no se descarga nada al repositorio).
Si una imagen no carga, la card muestra una alternativa tipográfica (script de error en <head>).

Reglas de la casa: Archivo/Inter 400 y 500, sin negritas, sin mayúsculas sostenidas, sin cursivas, sin rayas,
cards redondeadas en azul suave, cápsula marino con disco tonal, colores planos, sin sombras ni degradados.
Reutiliza tokens/base/components/pages.css y añade un <style> propio acotado a .mb. No toca la Home, nueva-src,
los CSS compartidos ni main.js.
Uso: python3 propuesta/nueva/portada-opciones/gen_moodboard_hero.py"""
import html
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "html" / "nueva" / "opciones" / "moodboard-hero.html"
V = int(time.time())

FAM = {
    "a": ("Medios deportivos", "Portadas de medios, ligas y clubes donde el video o la pieza principal manda."),
    "b": ("Streaming y TV", "Plataformas que venden video: una pieza, un catálogo y una sola acción."),
    "c": ("Editoriales y programas", "Medios y programas de video o pódcast con identidad de show."),
    "d": ("Identidad de programa", "Paquetes gráficos de transmisión, incluido el del propio programa de Habla."),
    "e": ("Sitios galardonados", "Awwwards 2025 y 2026: deporte y fútbol con portadas bien resueltas."),
    "f": ("Tendencias de UI", "Artículos y piezas recientes sobre héroes con video."),
}

# id, familia, nombre, url, meta, imagen (o None), relación de aspecto, alt, qué se ve, qué tomamos, qué evitamos
R = [
    # ---------------------------------------------------------------- A · medios deportivos
    dict(id="a1", f="a", name="Sky Sports Fútbol", url="https://www.skysports.com/football",
         meta="Reino Unido · portada de fútbol",
         img="https://e0.365dm.com/26/12/768x432/skysports-jason-wilcox-man-utd_7421549.png?20261201161420",
         ar="16/9", alt="Gráfico de Sky Sports con el titular sobre Jason Wilcox junto a su retrato",
         see="La nota principal es un video: botón de play grande sobre la imagen y el titular aparte, debajo, en una franja limpia.",
         take="El play se ve antes que el titular y el texto vive fuera de la imagen, así el fotograma no carga rótulos.",
         avoid="Miniaturas con el titular incrustado en mayúsculas, que duplican el titular real de la web."),
    dict(id="a2", f="a", name="Premier League", url="https://www.premierleague.com/es",
         meta="Liga · portada en español",
         img="https://resources.premierleague.pulselive.com/photo-resources/2026/12/01/e3294151-9fc1-484d-abbc-ab12f5280136/Thomas-Asante-celebrates-with-Rudoni.png?width=900",
         ar="4/3", alt="Dos jugadores del Coventry celebran un gol, foto de la pieza principal de la Premier League",
         see="La pieza principal va en una card grande de canto redondeado, foto arriba y titular grande abajo, con la columna de notas al lado.",
         take="Una sola card grande como pieza principal y una columna de apoyo a su lado, igual que nuestros paneles de 24 y 32 px.",
         avoid="El morado oscuro a pantalla completa: para Habla sería volver a la sala oscura."),
    dict(id="a3", f="a", name="Manchester City", url="https://www.mancity.com/",
         meta="Club · portada oficial",
         img="https://www.mancity.com/meta/media/ympldtw2/etihad-in-the-evening.jpg?width=900",
         ar="4/5", alt="Fachada del estadio Etihad al atardecer con el cielo azul",
         see="Titular enorme y condensado sobre un bloque marino con la foto al lado; debajo, filas de videos con el icono de play junto al título.",
         take="El titular condensado como imagen y el play pegado al título de cada video, en nuestro caso en Archivo 500 al 75 %.",
         avoid="Las mayúsculas sostenidas y el bloque marino a sangre."),
    dict(id="a4", f="a", name="LALIGA", url="https://www.laliga.com/",
         meta="Liga · portada oficial",
         img="https://assets.laliga.com/assets/2026/12/01/large/90c5daf37d2a661f4821400c79734293.jpeg",
         ar="16/9", alt="Pieza lila del premio al mejor sub 23 del mes con el jugador Fermín en primer plano",
         see="Una banda roja plana a todo el ancho y, encima, una card con la pieza gráfica del día; al lado, titular blanco y bajada.",
         take="Banda de color plano con una card redondeada encima: el color hace de escenario sin oscurecer la imagen.",
         avoid="Tres filas de navegación antes de llegar al contenido."),
    dict(id="a5", f="a", name="Win Sports", url="https://www.winsports.co/",
         meta="Colombia · canal de la liga",
         img="https://files.winsports.co/img/home.png?w=1280",
         ar="16/9", alt="Tres deportistas recortados sobre fondo naranja con el logo de Win Sports",
         see="Menú lateral, tira de marcadores arriba y un mosaico de videos con el rótulo de directo junto al reproductor.",
         take="La tira de partidos pegada al hero y el directo al lado del video; es el referente local que el lector ya conoce.",
         avoid="Cajas negras mientras carga el video: siempre debe haber póster o miniatura."),
    # ---------------------------------------------------------------- B · streaming y TV
    dict(id="b1", f="b", name="Apple TV", url="https://tv.apple.com/",
         meta="Plataforma · portada web",
         img="https://is1-ssl.mzstatic.com/image/thumb/cx6uAQf2vJTyCdq3e_Otlw/1200x675.jpg",
         ar="16/9", alt="Imagen para compartir de Apple TV: el logo sobre fondo gris oscuro",
         see="Imagen a sangre de borde a borde; abajo a la izquierda, titular, una línea, un solo botón y los puntos del carrusel.",
         take="Una sola acción clara y los puntos del carrusel como señal de que hay más programas.",
         avoid="El negro y el oscurecido sobre la imagen, que es justo lo rechazado."),
    dict(id="b2", f="b", name="Netflix", url="https://www.netflix.com/co/",
         meta="Plataforma · portada de bienvenida",
         img="https://assets.nflxext.com/ffe/siteui/vlv3/26b49bdf-9cd6-4414-aef6-c4e30cab8f78/web/MX-es-20261123-TRIFECTA-perspective_7ba2b22a-4e4b-4a89-987c-b2611e41f337_medium.jpg",
         ar="3/2", alt="Muro de pósteres de series y películas en perspectiva",
         see="Un muro de pósteres en perspectiva detrás del titular y una sola llamada a la acción.",
         take="El catálogo como textura: los programas anteriores del show pueden ser el fondo, no un video oscuro.",
         avoid="La perspectiva inclinada y el velo negro encima."),
    dict(id="b3", f="b", name="MUBI", url="https://mubi.com/",
         meta="Plataforma de cine · portada",
         img="https://assets.mubicdn.net/splash/volver.jpg",
         ar="4/5", alt="Fotograma de una mujer con un dedo bajo la nariz en un bar, colores cálidos",
         see="Un fotograma enorme y cálido, sin rótulos encima, con el logo pequeño y una sola llamada.",
         take="Elegir un fotograma con la cara y el gesto del presentador como portada, a color natural y sin texto encima.",
         avoid="Depender de un fotograma perfecto: el programa diario no siempre lo tiene."),
    dict(id="b4", f="b", name="HBO Max", url="https://www.hbomax.com/",
         meta="Plataforma · portada de suscripción",
         img="https://beam-images.warnermediacdn.com/2025-07/Splash%20Screen%20HD%20720x480.jpg?host=wbd-dotcom-drupal-prd-us-east-1.s3.amazonaws.com",
         ar="3/2", alt="Logo de HBO Max en blanco sobre fondo azul noche",
         see="Rejilla regular de pósteres a toda la pantalla con el logo, el precio y un botón en el centro.",
         take="Una rejilla regular de piezas con canto redondeado que se lee como catálogo de un vistazo.",
         avoid="El velo negro central que apaga todas las miniaturas."),
    dict(id="b5", f="b", name="ARTE", url="https://www.arte.tv/es/",
         meta="Canal cultural europeo · portada en español",
         img="https://static-cdn.arte.tv/guide/img/SHARE_DEFAULT.jpg",
         ar="1200/630", alt="Imagen de marca de ARTE: una figura hecha de partículas naranjas sobre fondo claro",
         see="Cabecera negra con el logo naranja y una imagen de marca de partículas naranjas sobre blanco.",
         take="Un solo color de acento muy reconocible sobre fondo claro; en Habla ese papel lo hace el azul de marca.",
         avoid="La pantalla de consentimiento que tapa la portada entera al llegar."),
    # ---------------------------------------------------------------- C · editoriales y programas
    dict(id="c1", f="c", name="The Verge", url="https://www.theverge.com/",
         meta="Medio de tecnología · portada",
         img="https://platform.theverge.com/wp-content/uploads/sites/2/2024/10/the_verge_social_share.png",
         ar="1200/630", alt="Logo de The Verge en blanco sobre violeta plano",
         see="La marca enorme en vertical al borde, una pieza principal grande y una columna estrecha de últimas notas con pestañas en cápsula.",
         take="Composición asimétrica: una pieza grande y una columna estrecha con la escaleta del día, con pestañas en cápsula.",
         avoid="El violeta y el contraste extremo, que no son nuestra paleta."),
    dict(id="c2", f="c", name="The Bill Simmons Podcast", url="https://www.theringer.com/podcasts/the-bill-simmons-podcast",
         meta="The Ringer · programa de video y pódcast",
         img="https://wp.theringer.com/wp-content/uploads/2024/11/cropped-Spotify_Podcast_The-Bill-Simmons-Podcast_Key-Art_3000x3000-scaled-1.jpg",
         ar="1200/630", alt="Arte del programa: ilustración del presentador y el nombre del show en letras condensadas sobre negro",
         see="El programa tiene su portada propia: el presentador, el nombre del show en letra condensada y un marco redondeado de un color.",
         take="Una portada del programa que se repite igual en todas partes: presentador, nombre del show y un marco.",
         avoid="La caricatura y el negro; lo nuestro es la foto real del set y el azul."),
    dict(id="c3", f="c", name="Men in Blazers", url="https://www.meninblazers.com/",
         meta="Medio de fútbol nacido en pódcast y video",
         img="https://a.storyblok.com/f/286286839263175/4045x4044/c873e9fbfb/miblive_rtg_podcast.png",
         ar="1/1", alt="Logo de Men in Blazers en azul y rojo sobre blanco",
         see="Un medio de fútbol que nació como programa: logo de una pieza, azul y rojo planos, y portada ordenada por shows.",
         take="Ordenar la portada por programas (el show, la radio, los especiales) y no solo por notas.",
         avoid="El tono de pódcast estadounidense; el nuestro es barranquillero."),
    dict(id="c4", f="c", name="COPA90", url="https://copa90.com/",
         meta="Cultura de fútbol en video",
         img="https://framerusercontent.com/images/ORglkM5OBOOZea1vdXK0l3xcOjI.jpg",
         ar="1200/630", alt="Foto cenital de hinchas y jugadores en círculo mirando a cámara con el logo de COPA90",
         see="Foto cenital de hinchas y jugadores en círculo con el logo encima: una marca de cultura futbolera hecha en video.",
         take="Gente real y cercana en la imagen principal: hinchas, set e invitados, no solo jugadores famosos.",
         avoid="El rojo saturado de fondo y el logo sobre la foto."),
    dict(id="c5", f="c", name="Kurzgesagt", url="https://kurzgesagt.org/",
         meta="Canal de video divulgativo",
         img="https://ksite.fra1.cdn.digitaloceanspaces.com/uploads/adcb4e992f02cc7a518dacd8ad405f0d.png",
         ar="1200/630", alt="Ilustración plana de un planeta, un cohete y estrellas con el texto We are kurzgesagt",
         see="Ilustración de colores planos, sin sombras, con estrellas y planetas y un titular grande en blanco.",
         take="Puntos y formas planas en pocos colores como textura: traduce el bokeh del programa sin degradados.",
         avoid="El fondo nocturno tan oscuro."),
    # ---------------------------------------------------------------- D · identidad de programa
    dict(id="d1", f="d", name="Habla Deportes en YouTube", url="https://www.youtube.com/@habladeportesradio",
         meta="El propio canal · paquete gráfico del directo",
         img="https://i.ytimg.com/vi/0-_uMf-ruJE/hq3.jpg",
         ar="16/9", alt="Fotograma de un directo de Habla Deportes: el video en una ventana dentro de un marco azul con puntos y líneas",
         see="En el directo, el video va en una ventana dentro de un marco azul marino con franja celeste, líneas diagonales, rejilla de puntos y círculos; el nombre va en un recuadro marino.",
         take="Nuestro propio paquete: marco azul, rejilla de puntos y ventana de video; es el punto de partida más honesto para el hero.",
         avoid="Las diagonales y los rótulos en mayúsculas, que chocan con la tipografía de la web.",
         swatches=[("#09233C", "marino del marco"), ("#041934", "marino profundo"), ("#1B5A83", "azul medio"),
                   ("#2B94CE", "celeste de la franja"), ("#FFFFFF", "líneas y puntos")]),
    dict(id="d2", f="d", name="ESPN College Football 2025", url="https://www.newscaststudio.com/2025/09/19/espn-college-football-branding-design-graphics/",
         meta="NewscastStudio · paquete gráfico, septiembre de 2025",
         img="https://www.newscaststudio.com/wp-content/uploads/2025/09/NCS_espn-college-football_2025_0104.jpg",
         ar="16/9", alt="Gráfico de transmisión del nuevo paquete de ESPN College Football",
         see="Un paquete rehecho durante dos años: marcador, gráficos de inserción y animaciones con un mismo sistema de piezas.",
         take="Pensar el hero como un sistema de piezas (rótulo, marcador, tarjeta) que también aparece en el video.",
         avoid="Biseles, brillos y texturas propias de la televisión."),
    dict(id="d3", f="d", name="Swiss Football League", url="https://www.wtvision.com/swiss-football-league-broadcast-identity-wtvision",
         meta="wTVision · identidad de transmisión 2025 y 2026",
         img="https://a.storyblok.com/f/264927/1917x1080/33b24bd1d9/sfl4.webp",
         ar="16/9", alt="Gráfico de alineación: columna azul con escudo y formación, y cuatro jugadores recortados con número y nombre",
         see="Gráfico de alineación: una columna azul plana con el escudo y la formación, y los jugadores recortados con número y nombre debajo.",
         take="Panel de color plano a un lado y personas recortadas con nombre: sirve para presentar a los invitados del día.",
         avoid="Los rótulos en mayúsculas y el estadio detrás."),
    dict(id="d4", f="d", name="NESN y el cromo coleccionable", url="https://www.sportsvideo.org/2026/03/26/nesn-sportsnet-pittsburgh-launch-new-mlb-graphics-packages-built-on-team-legacy-trading-card-motif/",
         meta="Sports Video Group · paquete gráfico, marzo de 2026",
         img="https://www.sportsvideo.org/wp-content/uploads/2026/03/Opening-Day-Title-Card-951x535.jpg",
         ar="16/9", alt="Tarjeta de inauguración con los escudos de San Diego y Boston como cromos enfrentados",
         see="Un paquete de béisbol inspirado en cromos coleccionables: escudos con textura de bordado y cartas de equipo enfrentadas.",
         take="El cromo como formato: una card con canto redondeado, número y color de equipo para el programa o el invitado del día.",
         avoid="El volumen 3D, los brillos y los biseles."),
    dict(id="d5", f="d", name="Bundesliga, marca en pantalla", url="https://www.bundesliga.com/en/bundesliga/news/brand-refresh-the-football-takes-centre-stage-16837",
         meta="DFL · renovación de marca (2021, vigente)",
         img="https://assets.bundesliga.com/tachyon/sites/2/2021/08/BUNDESLIGA-2021_OVERVIEW_EN-scaled.jpg?crop=0px,0px,2560px,1440px&fit=1200,630",
         ar="16/9", alt="Lámina del sistema de marca de la Bundesliga con colores de clubes, marcadores y alineaciones",
         see="Una lámina del sistema: colores de cada club en bloques planos, marcadores, alineaciones y piezas de transmisión en una misma rejilla.",
         take="Colores planos por equipo dentro de un sistema común: rojo de Junior y amarillo de Selección solo en sus piezas.",
         avoid="Copiar piezas de 2021: tomamos el principio, no la forma."),
    # ---------------------------------------------------------------- E · galardonados
    dict(id="e1", f="e", name="Lando Norris", url="https://www.awwwards.com/sites/lando-norris",
         meta="Awwwards · sitio del año 2025 (OFF+BRAND)",
         img="https://assets.awwwards.com/awards/submissions/2025/10/68eb96833074e144081699.jpg",
         ar="4/3", alt="Casco amarillo del piloto Lando Norris sobre fondo oscuro con líneas topográficas",
         see="El casco del piloto como único objeto sobre un fondo de líneas topográficas, con el nombre pequeño debajo.",
         take="Un solo objeto protagonista con mucho aire alrededor; en Habla, el micrófono azul del set.",
         avoid="El WebGL pesado y el fondo oscuro."),
    dict(id="e2", f="e", name="FC Porto Memorial", url="https://www.awwwards.com/sites/fc-porto-memorial",
         meta="Awwwards · sitio del día, 22 de marzo de 2026 (Significa)",
         img="https://assets.awwwards.com/awards/submissions/2026/02/69959dc307519008345011.png",
         ar="4/3", alt="Pantalla con una foto de archivo y el nombre de Jorge Nuno Pinto da Costa en tipografía serif",
         see="Foto de archivo en una pantalla con un titular sereno centrado, en un homenaje al expresidente del club.",
         take="Respeto por el archivo: fotos de época dentro de una card y un titular tranquilo, útil para efemérides de Junior.",
         avoid="El tono solemne y el fondo de memorial."),
    dict(id="e3", f="e", name="Justin Jefferson", url="https://www.awwwards.com/sites/justin-jefferson",
         meta="Awwwards · sitio del día, 7 de noviembre de 2026 (LayerTwo)",
         img="https://assets.awwwards.com/awards/submissions/2026/09/6aad95a1585a1398750089.jpg",
         ar="4/3", alt="Mosaico de cards redondeadas con el retrato del jugador, su firma, números grandes y fotos de partidos",
         see="Mosaico de cards redondeadas: retrato y firma al centro, números grandes y fotos de partidos alrededor.",
         take="Un bento de cards redondeadas con una persona al centro y números grandes: muy cerca de un hero por bloques.",
         avoid="El morado oscuro y las texturas."),
    dict(id="e4", f="e", name="United in Football", url="https://www.awwwards.com/sites/united-in-football",
         meta="Awwwards · mención honorífica, julio de 2026",
         img="https://assets.awwwards.com/awards/submissions/2026/07/6a54c9556e719202691163.jpg",
         ar="4/3", alt="Monitor con muchas fotos pequeñas de fútbol alrededor de la frase Football needs no translation",
         see="Muchas fotos pequeñas de fútbol alrededor de una sola frase en serif.",
         take="La pluralidad en una pantalla: miniaturas pequeñas alrededor de una frase corta del programa.",
         avoid="Las fotos flotando en capas, que ya se descartaron."),
    dict(id="e5", f="e", name="WC26 Player Album", url="https://www.awwwards.com/sites/wc26-unofficial-player-album",
         meta="Awwwards · mención honorífica 2026",
         img="https://assets.awwwards.com/awards/submissions/2026/06/6a1ede3a49482396983332.jpg",
         ar="4/5", alt="Jugador con camiseta naranja recortado sobre verde lima plano con el título Player Album",
         see="Jugador recortado sobre verde lima plano, titular enorme en blanco y textos en los bordes, como portada de álbum.",
         take="Color plano intenso con persona recortada y titular grande: la energía del álbum de cromos sin oscurecer nada.",
         avoid="Los textos verticales y las mayúsculas."),
    # ---------------------------------------------------------------- F · tendencias
    dict(id="f1", f="f", name="Hero con video (Enerblock)", url="https://www.awwwards.com/inspiration/hero-video-enerblock",
         meta="Awwwards · elemento de inspiración, abril de 2026",
         img="https://assets.awwwards.com/awards/element/2026/04/69eb1cbebe696791337434.jpg",
         ar="4/3", alt="Hero de producto con el video de un robot dentro de un panel y el titular a la izquierda",
         see="El video vive dentro de un panel redondeado y el titular se apoya a la izquierda, sobre el propio panel.",
         take="El video como panel de la composición y no como fondo de la página.",
         avoid="Los bloques de texto pequeño encima del video."),
    dict(id="f2", f="f", name="Video como elemento de diseño", url="https://bolt.new/blog/how-to-use-video-design-element-on-website",
         meta="Bolt · guía, 2026",
         img="https://bolt.new/public-page-assets/media/blog/framer-import/z4Dy2xM4SDzHZNmFQ4wfz7GS7Vw.webp",
         ar="16/9", alt="Portada del artículo How to use video as a design element sobre fondo azul oscuro",
         see="Cuatro recursos: titular que invierte su color, card que revela el video, texto calado y tramas de puntos sobre el video.",
         take="La trama de puntos y sus reglas: bucles de 5 a 12 segundos, sin sonido y con el contraste probado.",
         avoid="Sumar varios efectos a la vez sobre un video movido."),
    dict(id="f3", f="f", name="Reproductor flotante", url="https://docs.jwplayer.com/players/docs/player-floating-player",
         meta="JW Player · documentación",
         img="https://cdn.readme.io/og-image/create?type=docs&title=Floating%20player%20(Web)&projectTitle=Players&description=Maintain%20video%20visibility%20when%20viewers%20scroll&logoUrl=https%3A%2F%2Ffiles.readme.io%2F5241eb63fcdd70879c39548673c66b2c96a5dd1e1bd3a8936f91734359c12bd2-small-logo-jwx-inverted.png&color=%230f1a3d&variant=light",
         ar="1200/630", alt="Tarjeta de la documentación Floating player de JW Player",
         see="El reproductor se va a una esquina al bajar, vuelve a su sitio al subir y se puede cerrar.",
         take="Un mini reproductor en cápsula al hacer scroll, con cerrar y volver al video; la cápsula azul ya la tenemos.",
         avoid="Que tape contenido en móvil; mejor una cápsula baja que un recuadro."),
    dict(id="f4", f="f", name="Tendencias de landing 2026", url="https://store.muz.li/articles/landing-page-design-trends-2026",
         meta="Muzli · informe de tendencias",
         img=None, ar="4/3", alt="",
         see="Informe: la tipografía cinética pasa a ser lo normal, vuelve la maquetación editorial y el rendimiento gana peso.",
         take="Tipografía grande con movimiento contenido y una portada que carga rápido.",
         avoid="El 3D interactivo, que el propio informe prevé sobreexplotado."),
    dict(id="f5", f="f", name="Héroes de 2026", url="https://lexingtonthemes-com.pages.dev/blog/stunning-hero-sections-2026",
         meta="Lexington Themes · artículo",
         img="https://lexingtonthemes.com/OpenGraph/facebook.png",
         ar="1600/630", alt="Imagen del artículo: varias portadas de sitio en fila bajo un texto de presentación",
         see="Agrupa los héroes de 2026 en retículas editoriales, tipografía protagonista, asimetría y relatos apilados.",
         take="Que la tipografía haga el trabajo pesado y la composición sea asimétrica.",
         avoid="Las plantillas genéricas de producto."),
]
BYID = {r["id"]: r for r in R}

PATTERNS = [
    ("El video va dentro de una card, no de fondo",
     "La pieza principal se presenta como una card o ventana de canto redondeado sobre papel o color, en lugar de un video a sangre con velo.",
     ["a2", "d1", "f1", "e3", "a4"]),
    ("Un color plano de marca hace de escenario",
     "Una banda o bloque de un solo color sostiene la composición; la foto conserva su color natural.",
     ["a4", "e5", "c1", "a5", "c5"]),
    ("Titular grande y condensado como imagen",
     "La tipografía hace de imagen: corta, grande y condensada, con poco texto alrededor.",
     ["a3", "a1", "e5", "f4", "f5"]),
    ("Los datos en vivo, pegados al hero",
     "Marcadores, tira de partidos o el rótulo de directo viven junto a la pieza principal, no tres pantallas más abajo.",
     ["a5", "a4", "d4", "d5"]),
    ("El programa tiene su propio paquete gráfico",
     "Marco, rótulos y tarjetas reconocibles que se repiten en el video, en las miniaturas y en la web.",
     ["d1", "d2", "d3", "c2", "c3"]),
    ("Una sola acción y el video que acompaña",
     "Un botón claro por pantalla y, al bajar, el video sigue en una esquina o se reduce a una cápsula.",
     ["b1", "b3", "b4", "f3", "b2"]),
]

ARROW = ('<svg class="icon" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" '
         'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
         '<path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg>')
PLAY = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false">'
        '<path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>')


def e(s):
    return html.escape(s, quote=True)


def domain(u):
    d = u.split("//", 1)[1].split("/", 1)[0]
    return d[4:] if d.startswith("www.") else d


def link_btn(r, label="Ver referente"):
    return (f'<a class="btn btn--primary btn--sm mb-btn" href="{e(r["url"])}" target="_blank" rel="noopener noreferrer">'
            f'{ARROW}<span>{label}</span><span class="visually-hidden">: {e(r["name"])} (se abre en una pestaña nueva)</span></a>')


def card(r):
    fam = FAM[r["f"]][0]
    typ = (f'<div class="mb-type" aria-hidden="true"><span class="mb-type__name">{e(r["name"])}</span>'
           f'<span class="mb-type__dom">{e(domain(r["url"]))}</span>'
           f'<span class="mb-type__note">Sin imagen de vista previa</span></div>')
    if r["img"]:
        media = (f'<div class="mb-media" style="--ar:{r["ar"]}">'
                 f'<img src="{e(r["img"])}" alt="{e(r["alt"])}" loading="lazy" decoding="async" referrerpolicy="no-referrer">'
                 f'{typ}</div>')
    else:
        media = f'<div class="mb-media is-type" style="--ar:{r["ar"]}">{typ}</div>'
    sw = ""
    if r.get("swatches"):
        items = "".join(f'<li><span class="mb-sw__chip" style="background:{c}"></span><span>{c}</span><span class="mb-sw__lab">{e(l)}</span></li>'
                        for c, l in r["swatches"])
        sw = (f'<div class="mb-sw"><p class="mb-sw__title">Colores medidos en un fotograma del directo</p>'
              f'<ul>{items}</ul></div>')
    return f'''
      <article class="mb-card" id="ref-{r["id"]}" data-fam="{r["f"]}">
        {media}
        <div class="mb-body">
          <p class="mb-fam"><span class="mb-fam__key">{r["f"].upper()}</span>{e(fam)}</p>
          <h3 class="mb-name">{e(r["name"])}</h3>
          <p class="mb-meta">{e(r["meta"])}</p>
          <dl class="mb-notes">
            <div><dt>Qué se ve</dt><dd>{e(r["see"])}</dd></div>
            <div class="is-take"><dt>Qué podemos tomar</dt><dd>{e(r["take"])}</dd></div>
            <div><dt>Qué evitar</dt><dd>{e(r["avoid"])}</dd></div>
          </dl>{sw}
          {link_btn(r)}
        </div>
      </article>'''


def chips(ids):
    return "".join(f'<li><a class="mb-chip" href="#ref-{i}"><span class="mb-chip__key">{i.upper()}</span>{e(BYID[i]["name"])}</a></li>'
                   for i in ids)


# ---------------------------------------------------------------- croquis de las tres direcciones
SK1 = f'''
        <div class="sk sk--plato" role="img" aria-label="Croquis de la dirección Plató azul: panel azul con rejilla de puntos, ventana de video redondeada, rótulo del invitado y capítulos del programa">
          <svg class="sk-dots" aria-hidden="true" focusable="false"><defs><pattern id="skdots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="2" fill="#9FBAD3"/></pattern></defs><rect width="100%" height="100%" fill="url(#skdots)"/></svg>
          <div class="sk-p1__text">
            <span class="sk-tag">El show de las mañanas · hoy</span>
            <span class="sk-h">Titular del programa de hoy</span>
            <span class="sk-cta"><span class="sk-cta__disc">{PLAY}</span>Ver el programa</span>
          </div>
          <div class="sk-p1__video">
            <span class="sk-win">{PLAY}<span>Ventana de video</span></span>
            <span class="sk-lower">Rótulo del invitado</span>
          </div>
          <ol class="sk-p1__chap">
            <li>0:00 Apertura</li><li>12:40 Junior</li><li>31:05 Selección</li><li>48:20 Llamadas</li>
          </ol>
        </div>'''

SK2 = f'''
        <div class="sk sk--bento" role="img" aria-label="Croquis de la dirección Escaleta en bento: card grande de video y cards azul suave con titular, capítulos, invitado, radio y próximo programa">
          <span class="sk-b sk-b--video"><span class="sk-play">{PLAY}</span><span>Video del programa</span></span>
          <span class="sk-b sk-b--title"><span class="sk-h">Titular de hoy</span><span class="sk-small">Fecha y duración</span></span>
          <span class="sk-b sk-b--chap"><span class="sk-small">Hoy en el programa</span><span class="sk-lines"><span></span><span></span><span></span><span></span></span></span>
          <span class="sk-b sk-b--guest"><span class="sk-avatar"></span><span class="sk-small">Invitado</span></span>
          <span class="sk-b sk-b--radio"><span class="sk-small">Radio en vivo</span></span>
          <span class="sk-b sk-b--next"><span class="sk-small">Mañana, 6:00</span></span>
        </div>'''

SK3 = f'''
        <div class="sk sk--cromo" role="img" aria-label="Croquis de la dirección El cromo del día: card tipo cromo con número, ventana de video y nombre, cromos pequeños al lado y mini reproductor en cápsula">
          <div class="sk-c3__card">
            <span class="sk-c3__band"><span>N.º 214</span><span>Martes 1 de diciembre</span></span>
            <span class="sk-win sk-win--light">{PLAY}<span>Video dentro del cromo</span></span>
            <span class="sk-h sk-h--ink">Titular del programa</span>
          </div>
          <div class="sk-c3__side">
            <span class="sk-small">Cromos del día</span>
            <span class="sk-c3__mini"><span></span><span></span><span></span></span>
            <span class="sk-pill"><span class="sk-cta__disc">{PLAY}</span>Mini reproductor al bajar</span>
          </div>
        </div>'''

DIRECTIONS = [
    ("1", "Plató azul",
     "El hero se viste con el paquete gráfico del programa: un panel azul de marca con la rejilla de puntos del directo, "
     "el video en una ventana redondeada como en la emisión, el rótulo del invitado en un recuadro y los capítulos del día "
     "debajo. Es un panel sobre papel blanco, en azul de marca y no marino, sin velo ni negro: la portada se reconoce "
     "como «el programa» porque usa su misma piel.",
     "Lo propio del show (puntos, ventana, rótulo) llevado a la web en colores planos.",
     SK1, ["d1", "d3", "f1", "c5", "f2", "a5"]),
    ("2", "Escaleta en bento",
     "La portada como la escaleta del programa: una card grande con el video y, alrededor, cards azul suave con el "
     "titular del día en grande, los capítulos con su minuto, el invitado, la radio en vivo y el próximo programa. Todo "
     "sobre papel blanco, en las cards que ya están aprobadas. El lector entiende qué trae el show antes de darle play.",
     "Información útil del programa en bloques, sin escenografía.",
     SK2, ["e3", "a2", "c1", "b4", "f5", "c3"]),
    ("3", "El cromo del día",
     "Cada programa es un cromo del álbum: una card redondeada con número de edición y fecha en una banda de color "
     "plano, el video dentro del marco y el titular debajo. Al lado, cromos pequeños de invitados o temas. Al bajar, el "
     "cromo se reduce a la cápsula azul flotante y el video sigue sonando. Juega con el álbum de cromos que todo hincha "
     "conoce, con energía y sin oscuridad.",
     "Un objeto coleccionable y alegre, recto y sin capas inclinadas.",
     SK3, ["d4", "e5", "d5", "c4", "f3", "b1"]),
]


def build():
    order = []
    groups = {k: [r for r in R if r["f"] == k] for k in FAM}
    for i in range(max(len(v) for v in groups.values())):
        for k in FAM:
            if i < len(groups[k]):
                order.append(groups[k][i])
    cards = "".join(card(r) for r in order)

    filt = ['<li><button class="mb-filter" type="button" data-filter="all" aria-pressed="true">Todas '
            f'<span class="mb-filter__n">{len(R)}</span></button></li>']
    for k, (name, _) in FAM.items():
        filt.append(f'<li><button class="mb-filter" type="button" data-filter="{k}" aria-pressed="false">'
                    f'<span class="mb-fam__key">{k.upper()}</span>{e(name)} <span class="mb-filter__n">{len(groups[k])}</span></button></li>')
    fam_notes = "".join(f'<li><span class="mb-fam__key">{k.upper()}</span><span><span class="mb-legend__name">{e(n)}.</span> {e(d)}</span></li>'
                        for k, (n, d) in FAM.items())

    pats = "".join(f'''
        <li class="mb-pat">
          <span class="mb-pat__n">{i}</span>
          <h3 class="mb-pat__t">{e(t)}</h3>
          <p>{e(d)}</p>
          <p class="mb-pat__lab">Lo vemos en</p>
          <ul class="mb-chips">{chips(ids)}</ul>
        </li>''' for i, (t, d, ids) in enumerate(PATTERNS, 1))

    dirs = "".join(f'''
      <article class="mb-dir" id="direccion-{n}">
        <div class="mb-dir__text">
          <p class="mb-dir__n">Dirección {n}</p>
          <h3 class="mb-dir__t">{e(t)}</h3>
          <p>{e(p)}</p>
          <p class="mb-dir__key"><span>Idea central.</span> {e(k)}</p>
          <p class="mb-pat__lab">Se apoya en</p>
          <ul class="mb-chips">{chips(ids)}</ul>
        </div>
        <figure class="mb-dir__sk">{sk}
          <figcaption>Croquis esquemático: cajas y rótulos, no es un diseño.</figcaption>
        </figure>
      </article>''' for n, t, p, k, sk, ids in DIRECTIONS)

    page = f'''<!doctype html>
<html lang="es-CO" data-page="moodboard">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Referentes para el hero: moodboard</title>
  <meta name="description" content="Investigación de referentes visuales para el hero de la Home de Habla Deportes: 30 referentes en seis familias, patrones y tres direcciones.">
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#0F2133">
  <link rel="icon" href="data:,">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="../assets/css/tokens.css?v={V}">
  <link rel="stylesheet" href="../assets/css/base.css?v={V}">
  <link rel="stylesheet" href="../assets/css/components.css?v={V}">
  <link rel="stylesheet" href="../assets/css/pages.css?v={V}">
  <script>
    /* Imagen que no carga: la card pasa a su alternativa tipográfica */
    document.addEventListener('error', function (ev) {{
      var t = ev.target;
      if (t && t.tagName === 'IMG' && t.closest && t.closest('.mb-media')) t.closest('.mb-media').classList.add('is-fallback');
    }}, true);
  </script>
  <style>
{CSS}
  </style>
</head>
<body class="mb">
  <a class="mb-skip" href="#referentes">Saltar a los referentes</a>
  <header class="mb-head">
    <div class="mb-wrap">
      <p class="mb-kicker"><img src="../assets/img/logo-habla-blanco.webp" alt="Habla Deportes" width="96" height="24" class="mb-logo"><span>Portada · ronda 5 del hero · 1 de diciembre de 2026</span></p>
      <h1 class="mb-h1">Referentes para el hero</h1>
      <p class="mb-lead">Antes de diseñar otra portada, reunimos 30 referentes reales de héroes con video en seis familias, cada uno con lo que podemos tomar y lo que conviene evitar.<br>
      Al final hay seis patrones y tres direcciones con croquis: elige una y, con eso, diseñamos.</p>
      <ul class="mb-legend">{fam_notes}</ul>
    </div>
  </header>

  <nav class="mb-bar" aria-label="Filtrar referentes por familia">
    <div class="mb-wrap">
      <ul class="mb-filters">{"".join(filt)}</ul>
      <p class="mb-status" role="status" aria-live="polite">Mostrando {len(R)} referentes</p>
    </div>
  </nav>

  <main>
    <section class="mb-wrap mb-sec" id="referentes" aria-labelledby="t-ref">
      <h2 class="mb-h2 visually-hidden" id="t-ref">Referentes</h2>
      <div class="mb-grid">{cards}
      </div>
    </section>

    <section class="mb-wrap mb-sec" id="patrones" aria-labelledby="t-pat">
      <h2 class="mb-h2" id="t-pat">Patrones que se repiten</h2>
      <p class="mb-sub">Lo que aparece una y otra vez en las referencias, más allá del estilo de cada una.</p>
      <ol class="mb-pats">{pats}
      </ol>
    </section>

    <section class="mb-wrap mb-sec" id="direcciones" aria-labelledby="t-dir">
      <h2 class="mb-h2" id="t-dir">Tres direcciones posibles para el hero de Habla</h2>
      <p class="mb-sub">Las tres parten de papel blanco y de lo ya aprobado (barra en cápsula azul, botones cápsula, paneles redondeados, cards azul suave, tira irregular) y se alejan de las salas oscuras, el cine, las capas inclinadas y la sala prolija.</p>
      <div class="mb-dirs">{dirs}
      </div>
    </section>

    <footer class="mb-wrap mb-foot">
      <p>Referentes verificados el 1 de diciembre de 2026. Cada imagen se enlaza desde el propio sitio (su imagen para compartir o una imagen pública) y puede cambiar o dejar de cargar; si no carga, la card muestra el nombre y el dominio. Son referencias de inspiración: no se copian.</p>
    </footer>
  </main>

  <script>
    (function () {{
      var btns = document.querySelectorAll('.mb-filter');
      var cards = document.querySelectorAll('.mb-card');
      var status = document.querySelector('.mb-status');
      btns.forEach(function (b) {{
        b.addEventListener('click', function () {{
          var f = b.getAttribute('data-filter'), n = 0;
          btns.forEach(function (x) {{ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }});
          cards.forEach(function (c) {{
            var on = f === 'all' || c.getAttribute('data-fam') === f;
            c.hidden = !on; if (on) n++;
          }});
          status.textContent = 'Mostrando ' + n + ' referentes' + (f === 'all' ? '' : ' de la familia ' + f.toUpperCase());
        }});
      }});
    }})();
  </script>
</body>
</html>
'''
    for bad in ("—", "–", "<b>", "<strong>", "<em>", "<i>"):
        assert bad not in page, f"carácter o etiqueta no permitida: {bad!r}"
    OUT.write_text(page, encoding="utf-8")
    print(f"escrito {OUT.relative_to(HERE.parents[2])} ({len(R)} referentes)")


CSS = r'''
/* ===== Moodboard del hero: todo acotado a .mb ===== */
.mb { background: var(--white); color: var(--gray-900); font-family: var(--font-text); font-weight: 400; }
.mb :where(h1, h2, h3, p, ul, ol, dl, dd, figure) { margin: 0; }
.mb :where(ul, ol) { padding: 0; list-style: none; }
.mb-wrap { width: 100%; max-width: var(--container); margin-inline: auto; padding-inline: var(--page-margin); box-sizing: border-box; }
@media (min-width: 600px) { .mb-wrap { padding-inline: var(--page-margin-sm); } }
@media (min-width: 1024px) { .mb-wrap { padding-inline: var(--page-margin-lg); } }
.mb :where(a, button):focus-visible { outline: var(--focus-width) solid var(--color-focus); outline-offset: 3px; }
.mb-skip { position: absolute; left: 8px; top: -60px; z-index: 30; padding: 10px 16px; border-radius: var(--radius-round); background: var(--brand-900); color: var(--white); }
.mb-skip:focus { top: 8px; }

/* Encabezado */
.mb-head { padding: var(--space-4) 0 var(--space-5); }
.mb-kicker { display: flex; flex-wrap: wrap; align-items: center; gap: 12px; font-size: var(--fs-meta); color: var(--gray-600); }
.mb-logo { height: 32px; width: auto; padding: 6px 14px; border-radius: var(--radius-round); background: var(--brand-700); box-sizing: content-box; }
.mb-h1 { margin-top: var(--space-4); font-family: var(--font-display); font-weight: 500; font-stretch: 75%; font-size: clamp(2.75rem, 1.6rem + 4.6vw, 5.5rem); line-height: .95; letter-spacing: -.02em; color: var(--brand-700); }
.mb-lead { margin-top: var(--space-3); max-width: 62ch; font-size: var(--fs-standfirst); line-height: 1.55; color: var(--gray-700); }
.mb-legend { display: grid; gap: 8px 24px; margin-top: var(--space-4); font-size: var(--fs-meta); line-height: 1.45; color: var(--gray-700); }
@media (min-width: 768px) { .mb-legend { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (min-width: 1200px) { .mb-legend { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.mb-legend li { display: flex; gap: 10px; align-items: flex-start; }
.mb-legend__name { color: var(--brand-700); font-weight: 500; }
.mb-fam__key { display: inline-grid; place-items: center; flex: none; width: 26px; height: 26px; border-radius: 50%; background: var(--brand-600); color: var(--white); font-size: var(--fs-meta); font-weight: 500; line-height: 1; }

/* Barra de filtros */
.mb-bar { position: sticky; top: 0; z-index: 20; background: var(--white); border-bottom: 1px solid var(--brand-100); }
.mb-bar .mb-wrap { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 16px; padding-block: 12px; }
.mb-filters { display: flex; gap: 8px; overflow-x: auto; max-width: 100%; padding: 4px; margin: -4px; scrollbar-width: thin; }
@media (min-width: 1024px) { .mb-filters { flex-wrap: wrap; overflow: visible; } }
.mb-filter { display: inline-flex; align-items: center; gap: 8px; min-height: var(--touch-min); padding: 0 16px 0 10px; border: 0; border-radius: var(--radius-round);
  background: var(--brand-50); color: var(--brand-700); font: 500 var(--fs-ui)/1.2 var(--font-text); white-space: nowrap; cursor: pointer;
  transition: background-color var(--dur-fast) var(--ease-out), color var(--dur-fast) var(--ease-out); }
.mb-filter[data-filter="all"] { padding-left: 16px; }
.mb-filter__n { color: var(--gray-600); }
.mb-filter[aria-pressed="true"] { background: var(--brand-900); color: var(--white); }
.mb-filter[aria-pressed="true"] .mb-filter__n { color: var(--brand-100); }
.mb-filter[aria-pressed="true"] .mb-fam__key { background: var(--brand-600); }
@media (hover: hover) and (pointer: fine) { .mb-filter:hover { background: var(--brand-100); } .mb-filter[aria-pressed="true"]:hover { background: var(--brand-800); } }
.mb-status { font-size: var(--fs-meta); color: var(--gray-600); }

/* Rejilla moodboard: columnas con alturas distintas (cada imagen con su relación de aspecto fija) */
.mb-sec { padding-top: var(--space-5); }
.mb-grid { columns: 1; column-gap: 16px; }
@media (min-width: 600px) { .mb-grid { columns: 2; } }
@media (min-width: 1024px) { .mb-grid { columns: 3; column-gap: 24px; } }
@media (min-width: 1360px) { .mb-grid { columns: 4; } }
.mb-card { break-inside: avoid; display: flex; flex-direction: column; gap: 12px; margin: 0 0 16px; padding: 10px 10px 16px; border-radius: var(--radius-card); background: var(--card-soft); scroll-margin-top: 96px; }
@media (min-width: 1024px) { .mb-card { margin-bottom: 24px; } }
.mb-card[hidden] { display: none; }
.mb-card:target { outline: 3px solid var(--brand-600); outline-offset: 3px; }
.mb-media { position: relative; aspect-ratio: var(--ar, 16/9); overflow: hidden; border-radius: var(--radius-media); background: var(--brand-100); }
.mb-media img { display: block; width: 100%; height: 100%; object-fit: cover; }
.mb-type { position: absolute; inset: 0; display: none; flex-direction: column; justify-content: flex-end; gap: 4px; padding: 16px; background: var(--brand-100); }
.mb-media.is-fallback img { display: none; }
.mb-media.is-fallback .mb-type, .mb-media.is-type .mb-type { display: flex; }
.mb-type__name { font-family: var(--font-display); font-weight: 500; font-stretch: 75%; font-size: clamp(1.75rem, 1.4rem + 1.2vw, 2.25rem); line-height: 1; letter-spacing: -.02em; color: var(--brand-700); }
.mb-type__dom { font-size: var(--fs-meta); color: var(--brand-700); }
.mb-type__note { font-size: var(--fs-meta); color: var(--gray-600); }
.mb-body { display: flex; flex-direction: column; gap: 6px; padding: 0 6px; }
.mb-fam { display: flex; align-items: center; gap: 8px; font-size: var(--fs-meta); color: var(--gray-600); }
.mb-name { margin-top: 2px; font-family: var(--font-display); font-weight: 500; font-stretch: 75%; font-size: 1.625rem; line-height: 1.05; letter-spacing: -.015em; color: var(--brand-900); }
.mb-meta { font-size: var(--fs-meta); line-height: 1.4; color: var(--gray-600); }
.mb-notes { display: grid; gap: 10px; margin-top: 8px; }
.mb-notes dt { font-size: var(--fs-meta); font-weight: 500; color: var(--brand-700); }
.mb-notes dd { margin-top: 2px; font-size: 0.9375rem; line-height: 1.5; color: var(--gray-700); }
.mb-notes .is-take { padding: 10px 12px; border-radius: 14px; background: var(--white); }
.mb-notes .is-take dd { color: var(--gray-900); }

/* Muestras de color del paquete del programa */
.mb-sw { margin-top: 8px; }
.mb-sw__title { font-size: var(--fs-meta); font-weight: 500; color: var(--brand-700); }
.mb-sw ul { display: grid; grid-template-columns: repeat(auto-fill, minmax(120px, 1fr)); gap: 8px; margin-top: 6px; }
.mb-sw li { display: grid; grid-template-columns: 28px 1fr; column-gap: 8px; align-items: center; font-size: var(--fs-meta); font-variant-numeric: var(--numeric); color: var(--gray-900); }
.mb-sw__chip { grid-row: span 2; width: 28px; height: 28px; border-radius: 50%; border: 1px solid var(--brand-100); }
.mb-sw__lab { color: var(--gray-600); }

/* Enlace al referente: cápsula marino con disco tonal (el de la Home) */
.mb .mb-btn { align-self: flex-start; margin-top: 10px; --b-h: var(--touch-min); --b-bg: var(--brand-900); --b-fg: var(--white); --b-disc: var(--brand-600); --b-disc-fg: var(--white); color: var(--b-fg); }
@media (hover: hover) and (pointer: fine) { .mb .mb-btn:hover { --b-bg: var(--brand-800); --b-fg: var(--white); } }

/* Síntesis */
.mb-h2 { font-family: var(--font-display); font-weight: 500; font-stretch: 75%; font-size: clamp(2rem, 1.5rem + 1.8vw, 3rem); line-height: 1; letter-spacing: -.02em; color: var(--brand-700); }
#patrones, #direcciones { padding-top: var(--space-8); }
.mb-sec, .mb-dir { scroll-margin-top: 132px; }
.mb-sub { margin-top: 12px; max-width: 70ch; font-size: var(--fs-body); line-height: 1.55; color: var(--gray-700); }
.mb-pats { display: grid; gap: 16px; margin-top: var(--space-4); }
@media (min-width: 768px) { .mb-pats { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (min-width: 1200px) { .mb-pats { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; } }
.mb-pat { display: flex; flex-direction: column; gap: 8px; padding: var(--space-3); border-radius: var(--radius-panel); background: var(--card-soft); }
.mb-pat__n { display: inline-grid; place-items: center; width: 40px; height: 40px; border-radius: 50%; background: var(--brand-900); color: var(--white); font-family: var(--font-display); font-stretch: 75%; font-size: 1.375rem; font-weight: 500; }
.mb-pat__t { font-family: var(--font-display); font-weight: 500; font-stretch: 75%; font-size: 1.625rem; line-height: 1.05; color: var(--brand-900); }
.mb-pat p { font-size: 0.9375rem; line-height: 1.5; color: var(--gray-700); }
.mb .mb-pat__lab { margin-top: 6px; font-size: var(--fs-meta); font-weight: 500; color: var(--brand-700); }
.mb-chips { display: flex; flex-wrap: wrap; gap: 6px; }
.mb-chip { display: inline-flex; align-items: center; gap: 8px; min-height: 36px; padding: 4px 12px 4px 4px; border-radius: var(--radius-round); background: var(--white); color: var(--brand-700); font-size: var(--fs-meta); font-weight: 500; text-decoration: none; }
.mb-chip__key { display: inline-grid; place-items: center; min-width: 28px; height: 28px; padding: 0 4px; box-sizing: border-box; border-radius: var(--radius-round); background: var(--brand-100); color: var(--brand-900); font-size: var(--fs-meta); }
@media (hover: hover) and (pointer: fine) { .mb-chip:hover { background: var(--brand-900); color: var(--white); } .mb-chip:hover .mb-chip__key { background: var(--brand-600); color: var(--white); } }

.mb-dirs { display: grid; gap: 24px; margin-top: var(--space-4); }
.mb-dir { display: grid; gap: var(--space-3); padding: var(--space-3) var(--space-2); border-radius: var(--radius-panel); background: var(--card-soft); }
@media (min-width: 600px) { .mb-dir { padding: var(--space-5); } }
@media (min-width: 1024px) { .mb-dir { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: var(--space-5); align-items: start; } }
.mb-dir__text { display: flex; flex-direction: column; gap: 10px; }
.mb-dir__n { font-size: var(--fs-meta); font-weight: 500; color: var(--brand-600); }
.mb-dir__t { font-family: var(--font-display); font-weight: 500; font-stretch: 75%; font-size: clamp(2rem, 1.6rem + 1.4vw, 2.75rem); line-height: 1; letter-spacing: -.02em; color: var(--brand-900); }
.mb-dir__text > p { font-size: var(--fs-body); line-height: 1.55; color: var(--gray-700); }
.mb-dir__key span { color: var(--brand-700); font-weight: 500; }
.mb-dir__sk { display: flex; flex-direction: column; gap: 8px; }
.mb-dir__sk figcaption { font-size: var(--fs-meta); color: var(--gray-600); }

/* ===== Croquis: cajas planas con rótulos (14 px mínimo) ===== */
.sk { position: relative; isolation: isolate; border-radius: var(--radius-card); font-size: var(--fs-meta); line-height: 1.25; }
.sk-h { font-family: var(--font-display); font-weight: 500; font-stretch: 75%; font-size: clamp(1.5rem, 1.2rem + 1.2vw, 2.25rem); line-height: 1; letter-spacing: -.02em; }
.sk-small { font-size: var(--fs-meta); }
.sk-cta { display: inline-flex; align-items: center; gap: 10px; align-self: flex-start; min-height: 44px; padding: 0 18px 0 6px; border-radius: var(--radius-round); background: var(--brand-900); color: var(--white); font-weight: 500; }
.sk-cta__disc { display: inline-grid; place-items: center; width: 32px; height: 32px; border-radius: 50%; background: var(--brand-600); color: var(--white); flex: none; }
.sk-win { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; aspect-ratio: 16/9; border-radius: 16px; background: var(--brand-900); color: var(--white); }
.sk-win svg { width: 36px; height: 36px; padding: 10px; border-radius: 50%; background: var(--brand-600); }
.sk-win--light { background: var(--brand-100); color: var(--brand-900); }

/* 1 · Plató azul */
.sk--plato { display: grid; gap: 16px; padding: 20px; overflow: hidden; background: var(--brand-600); color: var(--white); }
@media (min-width: 600px) { .sk--plato { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); padding: 28px; } }
.sk-dots { position: absolute; z-index: -1; right: 0; bottom: 0; width: 70%; height: 46%; }
.sk-p1__text { display: flex; flex-direction: column; gap: 14px; }
.sk-tag { align-self: flex-start; padding: 6px 12px; border-radius: var(--radius-round); background: var(--brand-800); }
.sk-p1__video { position: relative; display: flex; flex-direction: column; gap: 8px; }
.sk-p1__video .sk-win { border: 4px solid var(--white); }
.sk-lower { align-self: flex-start; padding: 8px 14px; border-radius: 12px; background: var(--brand-900); }
.sk-p1__chap { display: flex; flex-wrap: wrap; gap: 8px; }
@media (min-width: 600px) { .sk-p1__chap { grid-column: 1 / -1; } }
.sk-p1__chap li { padding: 8px 14px; border-radius: var(--radius-round); background: var(--white); color: var(--brand-900); }

/* 2 · Escaleta en bento */
.sk--bento { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; padding: 14px; background: var(--white); color: var(--brand-900); }
@media (min-width: 600px) { .sk--bento { grid-template-columns: repeat(4, minmax(0, 1fr)); grid-template-areas: "v v v t" "v v v t" "v v v r" "c c g n"; grid-auto-rows: minmax(72px, auto); } }
.sk-b { display: flex; flex-direction: column; justify-content: space-between; gap: 8px; padding: 14px; border-radius: 18px; background: var(--brand-50); }
.sk-b--video { grid-column: 1 / -1; align-items: center; justify-content: center; aspect-ratio: 16/9; background: var(--brand-100); }
.sk-play { display: inline-grid; place-items: center; width: 48px; height: 48px; border-radius: 50%; background: var(--brand-900); color: var(--white); }
.sk-b--title { grid-column: 1 / -1; background: var(--brand-600); color: var(--white); }
.sk-b--chap { grid-column: 1 / -1; }
@media (min-width: 600px) {
  .sk--bento .sk-b--video { grid-area: v; aspect-ratio: auto; } .sk--bento .sk-b--title { grid-area: t; } .sk--bento .sk-b--radio { grid-area: r; }
  .sk--bento .sk-b--chap { grid-area: c; } .sk--bento .sk-b--guest { grid-area: g; } .sk--bento .sk-b--next { grid-area: n; }
  .sk-b--title .sk-h { font-size: 1.5rem; }
}
.sk-lines { display: grid; gap: 6px; }
.sk-lines span { display: block; height: 8px; border-radius: 4px; background: var(--brand-100); }
.sk-lines span:nth-child(2n) { width: 80%; }
.sk-avatar { width: 36px; height: 36px; border-radius: 50%; background: var(--brand-300); }
.sk-b--radio { background: var(--brand-900); color: var(--white); }
.sk-b--next { background: var(--brand-100); }

/* 3 · El cromo del día */
.sk--cromo { display: grid; gap: 14px; padding: 16px; background: var(--white); color: var(--brand-900); }
@media (min-width: 600px) { .sk--cromo { grid-template-columns: minmax(0, 7fr) minmax(0, 4fr); padding: 22px; } }
.sk-c3__card { display: flex; flex-direction: column; gap: 12px; padding: 10px 10px 16px; border-radius: 22px; background: var(--brand-50); border: 2px solid var(--brand-600); }
.sk-c3__band { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 12px; padding: 10px 14px; border-radius: 14px; background: var(--brand-600); color: var(--white); }
.sk-h--ink { padding-inline: 6px; color: var(--brand-900); }
.sk-c3__side { display: flex; flex-direction: column; gap: 10px; }
.sk-c3__mini { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
.sk-c3__mini span { display: block; aspect-ratio: 3/4; border-radius: 12px; background: var(--brand-50); border: 2px solid var(--brand-100); }
.sk-c3__mini span:nth-child(1) { background: var(--brand-100); }
.sk-pill { display: inline-flex; align-items: center; gap: 10px; margin-top: auto; min-height: 48px; padding: 0 16px 0 8px; border-radius: var(--radius-round); background: var(--brand-800); color: var(--white); font-weight: 500; }

.mb-foot { padding-block: var(--space-8) var(--space-6); }
.mb-foot p { max-width: 75ch; font-size: var(--fs-meta); line-height: 1.5; color: var(--gray-600); }

@media (prefers-reduced-motion: reduce) { .mb-filter { transition: none; } }
'''

if __name__ == "__main__":
    build()
