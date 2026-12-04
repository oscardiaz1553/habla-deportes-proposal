# Banner de partidos (M3): cuatro opciones

Páginas: `html/nueva/opciones/partidos-1.html` … `partidos-4.html` (copia del Home; solo cambia la sección M3 y un `<style>` propio).
Generador: `nueva/portada-opciones/gen_partidos_opciones.py` (lee `nueva/data-datafactory.json`, 10 partidos de la Fecha 19, Junior primero). Vuelve a correrlo si se reconstruye el Home.

Común a las cuatro: fondo blanco, sin sombra (filete de 1 px como mucho), escala brand-*, Inter 400/500, sin mayúsculas sostenidas; los números grandes van en 400 y la jerarquía sale del tamaño. Rota cada 8 s con los hooks de `main.js` §5 sin cambios (`data-carousel`, `data-slide`, `data-goto`, `data-prev/next`, `data-pause`), así que no hace falta JS extra. El marcador se lee como «Pasto 0, Junior 1» en el lector de pantalla. Publicidad: 322 × 424 a la derecha en escritorio y 320 × 100 debajo en móvil.

| # | Idea | Qué se ve |
|---|------|-----------|
| 1 | Marcador de estadio | Panel con el partido en números muy grandes, una cinta con los tres días de la fecha (el día del partido en azul, con su hora) y una fila de 10 mini boletas: cada una es un «punto» del carrusel y la activa queda resaltada. |
| 2 | Boleta gigante | Una sola boleta de papel: talón azul con el día y la hora, cuerpo con escudos de 120 px y el marcador «0 a 1», sello «Final» y, pasando la línea troquelada, el talón del patrocinador. En móvil el talón se pone arriba y la publicidad cuelga debajo. |
| 3 | Destacado + resultados | Marcador tipo TV a la izquierda: los equipos en filas, los goles a la derecha y el puesto en la tabla junto al nombre (14.º · 22 pts). A la derecha, los 10 resultados en dos columnas; cada uno se abre en el destacado. |
| 4 | Cinta de día de partidos | Bloque azul plano #294D6E con el destacado (escudos sobre disco blanco y texto blanco). Al lado van las columnas jue 12 / vie 13 / sáb 14 bajo una cinta brand-50, con abreviaturas y goles. El partido activo se pinta de azul. |

Recomendación: la **1** como base. Es la que más sube el nivel sin cambiar el formato del Home, y la fila de 10 partidos reemplaza a los puntos sin perder información. Si la tira del hero ya enseña la fecha entera, la **2** es la más propia de la marca porque continúa el lenguaje de las boletas.

Pendientes: la tira del hero y este banner muestran los mismos 10 resultados (en 1, 3 y 4 es más evidente), así que hay que decidir cuál de los dos se queda con la fecha completa. Las abreviaturas de 3 letras de la opción 4 son propias y hay que validarlas con Datafactory. Falta definir el estado «en vivo» (rojo) y «próximo» (hora en vez de marcador) con datos reales.

## Ronda 2

Las opciones 1 a 4 se rechazaron por «muy básicas». En esta ronda la sección deja de ser un widget de resultados y pasa a ser **«El partido de Junior»**, una pieza editorial al nivel del hero que no repite los 10 resultados de la tira. Todo sale de `data-datafactory.json`:
- Pasto 0, Junior 1.
- Junior queda 14.º con 22 pts y DG -1.
- El 8.º es Once Caldas con 28 pts, tras empatar 1-1.
- Antes de la fecha, Junior tenía 19 pts y DG -2, y la distancia al 8.º era de 8 puntos. Ahora es de 6.

La forma reciente no se puede sacar de los datos (solo hay una fecha), así que no se muestra.

Páginas: `html/nueva/opciones/partidos-5.html` … `partidos-8.html`. Generador: `nueva/portada-opciones/gen_partidos_r2.py`.

Común a las cuatro:
- Lenguaje Cartel: etiqueta inclinada, tira que tapa una palabra, cinta kraft sin texto, pegatinas circulares con escudos reales.
- Inter 400/500, sin mayúsculas sostenidas y sin sombras.
- El patrocinio es una pieza diseñada en brand-50, no un hueco gris: 322 × 424 a la derecha en escritorio y 320 × 100 debajo en móvil.
- Son composiciones estáticas: no hay carrusel, así que no usan main.js §5. Solo la 6 lleva un JS inline de unas 10 líneas (IntersectionObserver) para que las pegatinas caigan una vez, y no se activa con movimiento reducido.

| # | Dirección | Qué se ve |
|---|-----------|-----------|
| 5 | Póster editorial | Foto (junior-bicampeon, repetida) en duotono plano brand, sin trama, junto a un bloque azul liso. En el bloque van el titular «Junior ganó en Pasto y *se acerca* a los ocho» con tira de papel, el marcador, y tres cifras: 14.º, 22, 6 pts del 8.º. Las pegatinas de Junior y Pasto cabalgan el borde entre foto y bloque. |
| 6 | La carrera por los ocho | Un numeral «6» de afiche (Archivo condensado 800, el único gesto permitido) y una pista de puntos de 18 a 42. Cada escudo cuelga de un palo en su puntaje con su puesto. La zona de clasificación va sombreada, Junior queda solo en 22 y una llave marca «6 pts». El patrocinio se presenta como «Presenta la carrera por los ocho». |
| 7 | Antes y después | El titular «Un 1-0 en Pasto que le *quitó dos puntos* a la distancia», el partido con pegatinas y, al lado, dos columnas. «Antes de la Fecha 19» (papel con filete: 19 pts, 8 del 8.º, DG -2) frente a «Después» (bloque azul: 22, 6, -1, 14.º). |
| 8 | Collage de la fecha | Foto recortada con borde rasgado y cinta, pegatina grande de Junior, boleta troquelada pequeña con el resultado, nota pegada en brand-50 con «14.º» y la distancia, y un rótulo-enlace azul rasgado «Todos los partidos de la Fecha 19». |

Recomendación: la **6**. Es la que aporta una capa que no existe en ningún otro sitio de la página: la columna lateral ya trae la tabla, y la pista explica de un vistazo dónde está Junior respecto de los ocho. Además se actualiza sola con cada fecha. Si se quiere la pieza más emotiva al nivel del hero, la **5**.

Pendientes:
- Las cuatro repiten foto (junior-bicampeon ya sale en la página), con la regla repite=True o en duotono.
- El titular de la sección lo escribe la redacción; aquí va un ejemplo.
- La 8 queda larga en móvil (unos 1.180 px).
- Con datos en vivo, el estado «en vivo» (rojo) y «próximo partido» necesita su variante.
- El JS de la 6 habría que pasarlo a main.js si se elige.
