# Hero A · «Escenario de televisión»

**Concepto:** al entrar, Habla Deportes se ve como un canal encendido: el programa corre en el video sin sonido, al lado se lee qué se está diciendo ahora y debajo, qué sigue hoy.

Wireframe: `propuesta/html/nueva/opciones/portada-hero-A.html` (al final de la página hay un conmutador sin JavaScript entre «Al aire» y «Fuera del aire»).

## Qué ve el visitante en la primera vista (1440×900), en orden
1. **Cabecera real** (azul, logo, buscador, menú Inicio · Videos · Junior · FPC · Fútbol internacional · Más): 112 px.
2. **Video 16:9 (≈680×382)** que arranca solo y sin sonido. Sobre la imagen van solo la píldora roja «En vivo», el play y el control «Activar sonido». Debajo, la **barra de avance del programa** (10:00 a. m. → 12:00 m.).
3. **Columna del programa (≈400 px)**: «El show de las mañanas · Al aire desde las 10:00 a. m.», titular del tema del día (h2), botones «Ver con sonido» y «YouTube», y la **escaleta**: 4 tramos con su hora, con estado «Ya pasó», «Ahora» (rojo), «Sigue» y «Después».
4. **Qué sigue hoy**: una tira de 4 franjas con la hora y el tipo (cortes del programa, Short, video de análisis, partido Pasto vs. Junior con datos de Datafactory). Solo texto y escudos.
5. Asomo de unos 120 px de «Para ver ahora».

**Fuera del aire** (fuera de L–V, de 10:00 a. m. a 12:00 m.): el video es el último programa, con el chip «Último programa · 1:51:20». La barra cambia a «Próxima emisión: mañana, 10:00 a. m.» y la escaleta muestra la duración de cada tramo. No queda nada en rojo.

## Justificación (05-respuestas-cliente.md)
| Decisión | Preferencia del cliente que atiende |
|---|---|
| El video ocupa la mitad del primer pantallazo y suena con un clic | P1 «Ver videos» y P2 «1) Videos del programa» |
| La transmisión de YouTube se ve dentro de la web, no en un enlace | P7 «Sí, se ve dentro de la web» |
| La escaleta y «Qué sigue» dicen qué ver, como una parrilla de TV | P1 (ver videos) y P13 «Moderna» |
| La tira incluye un Short y el partido con datos | P2 «2) Shorts · 3) Resultados y datos» y P4 (resultados) |
| Voz del programa y del público en la escaleta («preguntas del público») | P13 «Cercana» y P6 (espacio de Juan Salvador) |
| Botón «YouTube» junto al principal | P5 (YouTube es su red número uno) |
| Escaleta en la columna derecha y estado «en vivo» claro | P12 (ESPN: el video y lo que está al aire mandan) |

Además respeta lo acordado: fondo blanco, azul solo en cabecera y acentos, rojo solo para «en vivo», texto fuera de la foto, una sola foto (js-2) en el hero, ninguna marca en la publicidad y un solo h1.

## Móvil (375×812)
Video a sangre (211 px) con «En vivo» y un botón de sonido redondo de 44 px. Debajo van la barra de avance, el titular (3 líneas), «Ver con sonido» a todo el ancho, solo los tramos «Ahora» y «Sigue» de la escaleta, y la tira «Qué sigue hoy», que se desliza de lado. Todo cabe por encima de la barra inferior.

## Nuevo y reutilizado
- **Reutilizado:** cabecera, barra inferior, escenario de video con autoplay silenciado y sus controles (`data-hero-player`), píldora y punto «en vivo», botones, chips y datos de Datafactory.
- **Nuevo:** columna de escaleta con estados, barra de avance, tira «Qué sigue hoy» y estado fuera del aire. Son 3 componentes pequeños.

**Esfuerzo:** medio. El escenario ya existe. Lo nuevo es la escaleta (un campo repetible en WordPress), la tira (que se arma sola con los últimos videos, Shorts y el próximo partido) y el cambio de estado según la hora de Bogotá.

## Riesgos
- **La escaleta exige disciplina diaria.** Si nadie la carga, el módulo se ve vacío. Mitigación: si está vacía, se oculta y queda solo el video.
- Mientras no hay transmisión, el hero depende de que el último programa sea reciente.
- El autoplay consume datos en móvil. Mitigación: con ahorro de datos o «reducir movimiento», se muestra la portada con play.
- Los horarios de la tira «Qué sigue» son de ejemplo: el cliente no tiene hoy una parrilla de publicación.

## Preguntas al cliente
1. ¿Quién puede cargar cada mañana la escaleta del programa (3 o 4 temas con la hora) antes de las 10:00 a. m.?
2. Fuera del aire, ¿prefieren que el hero muestre el último programa completo o el corte más visto del día?
