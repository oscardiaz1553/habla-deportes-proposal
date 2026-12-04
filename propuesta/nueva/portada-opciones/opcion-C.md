# Opción C · Centro de partidos

**Concepto.** La portada se organiza alrededor de «lo que pasa hoy y lo que viene»: el video del programa y el próximo partido de Junior comparten el primer plano, y el calendario de la fecha y la tabla de posiciones (Datafactory) ocupan el segundo, antes de las noticias.

**A quién sirve.** Al hincha que entra a ver «¿cuándo juega Junior, cómo va la tabla?» y de paso se queda con el video. Es la opción más útil en día de partido y la más pobre si los datos no llegan completos.

Wireframe: `html/nueva/opciones/portada-C.html`.

## Justificación (cada decisión, con la respuesta del cliente que atiende)

| Decisión | Preferencia del cliente (05-respuestas) |
|---|---|
| El video del programa va a la izquierda del primer plano (7/12), con autoplay silenciado, antes que cualquier dato. | P1 «Ver videos» y P2 «1) Videos del programa». El dato no desplaza al video: lo acompaña. |
| Tarjeta oscura del partido de Junior junto al video, con posición, puntos y distancia al 8.º. | P2 «3) Resultados y datos» y P3 «Junior sigue siendo el centro». |
| Calendario de la fecha + tabla (8 primeros y Junior) justo debajo, sin pestañas. | P4 «¿Resultados y tabla de posiciones? Sí». Sube el dato a un nivel que el cliente pidió. |
| Noticias «Antes del pitazo» con 3 piezas ligadas al partido. | P1 «Leer noticias» (segunda acción, no tercera prioridad: baja a la tercera franja). |
| Carril de Shorts en ancho completo tras el programa. | P2 «2) Clips cortos». |
| Bloque «Más fútbol» con 4 columnas de texto: Selección, FPC, Europa, Colombianos afuera. | P3 alcance editorial amplio. |
| Publicidad solo genérica rotulada «Publicidad» (970×90 y 300×250); aliados solo en el pie. | P8 (10 aliados, no uno), P11 (venden patrocinio y pauta), decisión del dueño: Transelca sin confirmar. |
| Un solo azul en cabecera y acentos, fondo blanco, el banner oscuro como única excepción. | P13 «Moderna, Cercana»; P12 ESPN, Olé y Futbolred (tablas y calendarios claros, no saturados; se aleja de AS). |
| Estado «En vivo» solo si hay dato; rojo solo ahí. | P7 la transmisión se ve en la web (el «en vivo» del programa vive en el escenario de video). |

## Orden de módulos (alto aproximado)

| # | Módulo | Escritorio 1440 | Móvil 375 |
|---|---|---|---|
| C1 | Barra del día (fecha, torneo, próximo de Junior) | 56 px | 120 px |
| C2 | Primer plano: video (7 col) + tarjeta del partido (5 col). En móvil, video primero | 424 px | 330 + 300 px |
| C3 | Tablero: calendario de la Fecha 19 (10 partidos) \| tabla (8 + Junior) | 560 px | 480 + 440 px |
| C4 | «Antes del pitazo»: 3 noticias + Publicidad 970×90 | 440 px | 760 px |
| C5 | El show de las mañanas (4 videos) \| lateral «Junior en la Liga» + Publicidad 300×250 | 380 px | 900 px |
| C7 | Shorts (carril) | 380 px | 320 px |
| C8 | Más fútbol (4 columnas de texto) | 240 px | 520 px |
| — | Opinión y Comunidad (reutilizados), pie con 10 aliados | 480 px | 900 px |

Total aproximado: ~3.000 px en escritorio, ~5.500 px en móvil. El dato queda en el primer y segundo pliegue; las noticias, en el tercero.

## Qué cambia respecto a la portada actual
- La tarjeta del partido pasa de ser un banner rotativo debajo de las noticias a ser estática, al lado del video, y con datos propios (posición, puntos, distancia al 8.º, calculados con la tabla).
- Nace el **calendario completo de la fecha** en portada (hoy solo 5 próximos en el lateral).
- La tabla pasa de 5 filas laterales a 8 + Junior a media portada.
- El carrusel de noticias se sustituye por 3 piezas ligadas al partido; «Noticias por tema» se vuelve «Más fútbol».
- Se eliminan de portada: Mercado, En vivo ahora (el escenario ya cumple) y el banner rotativo.

## Nuevo vs. reutilizado
- **Reutilizado:** escenario de video, tabla (`standings`), filas de partido, tarjetas de programa, Shorts, Opinión, Comunidad, pauta, escudos.
- **Nuevo:** tarjeta estática del partido con datos derivados, calendario por fecha en dos columnas, bloque «Junior en la Liga», «Más fútbol», barra del día.

## Esfuerzo
**Medio.** Casi todo es recombinar componentes existentes; lo nuevo es el calendario, la tarjeta y la lógica de «próximo partido de Junior» (filtrar fixtures por equipo).

## Riesgos y supuestos
- **Datafactory entrega poco** (data-datafactory.json): fixtures de la Fecha 19 y tabla con solo 8 equipos + Junior. No hay estadio, canal, resultados pasados, goleadores ni marcador en vivo. Por eso la tarjeta no muestra estadio ni canal (a diferencia del spec del Centro de Partidos) y el estado «En juego/Final» queda marcado como «requiere dato».
- **El cliente dijo en P4 que no tiene proveedor.** Esta opción depende de que Datafactory se contrate y entregue la tabla completa; sin eso, la portada se ve vacía entre partidos.
- «Faltan 3 días» y «9 puntos del 8.º» se calculan, no vienen del proveedor; hay que validar la regla de desempate.
- Entre semana, sin partido, el primer plano pierde sentido: se necesita una regla (próximo partido) y contenido de relleno editorial.
- Todos los partidos de la fecha son el mismo día y hora; con más variedad el calendario necesitará agrupar por día.
- La opción desplaza noticias y Mercado: baja la señal de «medio de noticias» frente a ESPN/Olé.
- Las fotos están agotadas: los escudos y módulos de texto cargan el diseño.

## Preguntas para cerrar
1. ¿Contratan Datafactory (o dan otro proveedor) con tabla completa, resultados y, si es posible, marcador en vivo y estadio/canal? Sin eso, ¿aceptan una portada con datos parciales?
2. ¿Quieren que el partido de Junior tenga el mismo peso que el video del programa en el primer plano, o prefieren el video solo y los datos debajo?
3. ¿Mercado de fichajes y noticias de Europa/colombianos afuera deben tener lugar fijo en portada o basta con el bloque «Más fútbol» de texto?
