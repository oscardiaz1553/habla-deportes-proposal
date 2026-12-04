# Cartel C · «Cartel de radio»

**Concepto:** el programa de radio convertido en afiche. El video va en el centro, las ondas salen del micrófono «Habla», la perilla es el botón de sonido y la escaleta es el dial con su aguja. Wireframe: `html/nueva/opciones/cartel-C.html` (`?envivo=si` / `?envivo=no` para ver los dos estados).

## Qué ve el visitante, en orden (1440×900: cabecera 112 px, hero hasta 790 px, asomo de 98 px)
1. **Pegatina ladeada:** fuera del aire, en sol, «Vuelve al aire · mañana 10:00 a. m.» (el día se calcula solo). Al aire cambia a rojo: «Al aire hasta las 12:00 m.».
2. **Titular de afiche (h1):** «EL SHOW DE / LAS MAÑANAS», en Archivo 900. «Las mañanas» va en una franja azul pegada en diagonal.
3. **El escenario:** el video arranca silenciado (último programa, o la transmisión si están al aire), dentro de un marco de tinta con una sombra plana azul. Detrás hay anillos concéntricos y rayos que salen del micrófono. Sin video (por «reducir movimiento», ahorro de datos o sin JS) queda la foto en dúo-tono azul y hueso con trama, y un botón de play.
4. **La perilla (sonido):** un botón redondo de 112 px con marcas de volumen y el rótulo «Sube el volumen». Al pulsarla gira de las 7 a las 2 en punto y las ondas empiezan a latir.
5. **El programa de hoy:** el titular del episodio (h2), una bajada con el dato real (Pasto vs. Junior, miércoles 11 de noviembre a las 10:00 p. m.; Junior 17.º con 16 puntos), el botón «Ver el programa completo» y el enlace al canal de YouTube.
6. **El dial:** la escala de 10:00 a 12:00 con números grandes, la aguja (en tinta fuera del aire y en rojo al aire) y los cuatro tramos de la escaleta. Al lado, un hueco de «Publicidad» para el patrocinio del programa.
7. **Asomo** de «La semana del programa».

## Paleta (derivada de la marca)
| Color | HEX | Uso |
|---|---|---|
| Hueso | `#F6F1E7` | El papel del afiche. La trama de puntos va encima al 10 %. Tinta 15,3:1, azul 7,8:1, gris-600 5,7:1 |
| Tinta | `#111C27` (gray-900) | Titulares, marcos, sombras planas y la aguja fuera del aire |
| Azul del logo | `#294D6E` (brand-600) | La franja del h1, la perilla, la sombra del video, los anillos y el botón |
| Azul profundo | `#203E5A` (brand-700) | Las sombras del dúo-tono |
| Azul claro | `#D8E3ED` (brand-100) | Los rayos (sunburst) |
| Sol | `#F2C14E` | **Único acento cálido.** Solo en la pegatina «vuelve al aire» (tinta encima: 10,3:1). Es la luz de la mañana en Barranquilla y nunca coincide con el rojo, porque al aire la pegatina cambia a rojo |
| Rojo en vivo | `#D42318` | Solo al aire: la pegatina, el chip del video, la aguja y «Ahora» |

No hay bloques grandes de azul marino: el azul entra en franjas, sombras, anillos y en el dúo-tono.

## Tipografía y 5 reglas de composición
Archivo 900 en mayúsculas apretadas (−0,035 em, interlineado 0,86) para el afiche. Archivo 900 condensado (wdth 82) para las horas. Archivo 900 en caja normal para los titulares. Inter para todo el texto de lectura.
1. **Una sola pieza de afiche por pantalla.** Puede ser un titular en mayúsculas, una franja ladeada o una pegatina, y el resto de la pantalla va en tipografía normal.
2. **Formas planas con sombra dura.** Los recuadros llevan un borde de tinta de 2 a 3 px y una sombra desplazada sin difuminar. Las esquinas son rectas.
3. **El tiempo se dibuja.** Horas, duraciones y minutos van en la escala del dial o en números condensados grandes. Nunca se escribe «en vivo» si no lo es.
4. **Los textos se leen sobre papel.** Las ondas y los rayos se quedan detrás. Ningún texto va sobre un rostro, y sobre la imagen solo van los chips y los controles.
5. **Una foto por cartel, en dúo-tono.** Las fotos llevan azul y hueso con trama. El color queda para el video, que es lo que «suena».

## Móvil (375×812)
El orden es pegatina → h1 en 2 líneas (40 px) → video con margen (así las ondas se ven a los lados), con la perilla de 88 px montada en la esquina → titular del episodio y botón a todo el ancho → dial compacto (sin tramos). Termina a los 729 px, por encima de la barra inferior. Se ocultan la bajada, el enlace a YouTube, la nota de escaleta y la pauta. Medido en el navegador: no hay scroll horizontal ni errores de consola, y hay una sola h1.

## Esfuerzo: **medio**
Se reutilizan la cabecera, la barra inferior, el escenario de video de `main.js` (`data-hero-player`, el reloj de «al aire»), los tokens, `btn` y `link-action`. Lo nuevo es la capa de afiche (CSS), las ondas en SVG, la perilla y el dial, que suman unas 25 líneas de JS para la aguja y el próximo día al aire. En WordPress, la escaleta y el titular del episodio son campos del programa.

## Riesgos
- Mientras carga, YouTube muestra su título encima del video unos segundos (pasa igual en la portada actual).
- El dúo-tono usa `mix-blend-mode`. Si un navegador no lo soporta, se ve la foto en gris, sin romperse.
- Hay que cuidar el estilo para que no canse: si las páginas internas repiten las mayúsculas y las ondas, pierden fuerza. Van solo en la portada y en En vivo.
- La escaleta es de ejemplo. Si nadie la carga a diario, el dial se queda solo en la escala y la aguja.

## Pregunta al dueño
¿Aceptan el amarillo «sol» como único acento cálido en la pegatina de «vuelve al aire», o prefieren que el cartel sea solo azul, hueso y tinta, y que la pegatina vaya en azul?
