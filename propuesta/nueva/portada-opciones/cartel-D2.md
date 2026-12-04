# Cartel D2 · La boleta de la fecha, en blanco y sin tramas

**Concepto:** el partido de la fecha como boleta de estadio, impresa en blanco con filete de tinta, al lado del programa de hoy. El talón no es adorno: se arranca para agendar el partido.
Wireframe: `html/nueva/opciones/cartel-D2.html`. Hay versión previa en `cartel-D.html`. Estado de ejemplo: lunes 9 de noviembre, 12:40 p. m.

## Qué cambió y por qué (feedback del dueño: «fondos blancos, sin puntos»)
| Antes (D) | Ahora (D2) | Por qué |
|---|---|---|
| Hero en hueso `#F5F1E8` | **Blanco puro `#FFFFFF`** en la página y el hero | Lo pidió el dueño. Además vuelve a la regla del sistema («fondo siempre blanco») |
| Sombra de la boleta hecha con trama de puntos azules | **Bloque plano brand-600** desplazado 14 px | Conserva la profundidad de «papel pegado» sin textura |
| Boleta blanca sobre hueso | Boleta blanca con **filete de tinta de 3 px** | Se distingue del fondo blanco sin usar sombra |
| Trama sobre el póster, el escudo y la esquina del hero | **Sin ninguna.** El póster usa un dúo-tono plano (brand-800 → blanco) | Cero punteado en fondos, boleta y fotos |
| Perforaciones punteadas en el borde y línea discontinua | **Dos semicírculos recortados** y línea de troquel continua en tinta | Se lee como troquel y no como trama |
| Asomo con recuadros de borde discontinuo | Recuadros grises planos | Lo mismo |

Se conserva la hora gigante, los datos reales de Datafactory (fecha 19, Junior 17.º con 16 pts, a 9 del 8.º), el video con autoplay silenciado y «Activar sonido» a un clic, y una sola h1. El contraste ahora es mejor: tinta 17,2:1, brand-600 8,8:1 y gris de meta 6,5:1 sobre blanco. El único acento cálido sigue siendo el sol `#F0B429`, solo en la cinta del video y en la pegatina «A 9 puntos del 8.º», con tinta encima (9,6:1).

## La idea nueva: «Arranca el talón»
El talón ahora tiene una acción real, el botón **«Agéndalo»**. Al pasar el puntero o al enfocarlo, el talón se separa unos píxeles por el troquel, como si se arrancara. Al pulsarlo se descarga el partido en un archivo de calendario (`.ics`) con la hora oficial. El sitio queda en el calendario del hincha el día del partido. En WordPress, el mismo bloque arma el `.ics` con el JSON de datos, así que no hay que mantenerlo a mano. Con «reducir movimiento» el talón no se mueve, pero la acción funciona igual.
Es la fecha numerada que se lleva el hincha, y deja abierta una serie coleccionable: «tus boletas de la temporada».

## 5 reglas de estilo (fondo blanco, sin puntos)
1. **La profundidad es plana:** un objeto impreso se separa del blanco con filete de tinta de 2–3 px y un bloque azul desplazado. Nunca con sombra difusa ni con trama.
2. **El dato se grita y el contexto se susurra:** cifras y nombres en Archivo 900 gigante y en mayúsculas; al lado, Inter de 14–16 px.
3. **Lo ladeado es lo pegado:** solo las pegatinas y los sellos se giran (±3–8°) y la boleta apenas (−0,8°). El texto corrido y los videos van rectos.
4. **El color es plano y entra en bloques:** escala azul en bloques de equipo, cifras y botones, y sol solo en una pegatina por vista. No hay degradados, texturas ni fondos de color en la página. Los bloques azules no superan el tamaño de un escudo.
5. **La foto es dúo-tono limpio o color real, y nunca lleva texto encima:** las pegatinas van en las esquinas, lejos de los rostros.

## Comportamiento y estados (sin cambios respecto a D)
- **Móvil:** primero el video a sangre, después el titular en 2 líneas y la boleta compacta. El talón es una franja con «Agéndalo» y «Previa y datos». Verificado: el hero termina en el px 703 y la barra inferior empieza en el 747, sin scroll horizontal.
- **Escritorio:** el hero termina en el px 779 y el asomo deja ver unos 100 px.
- **Partido en vivo:** el marcador reemplaza a la hora y aparece la pegatina roja «En vivo 67'».
- **Sin partido:** queda una «boleta usada», con sello «Jugado» y el resultado.

## Riesgos y pregunta
- La hora «10:00 p. m.» se repite en todos los partidos de Datafactory y hay que confirmarla antes de imprimirla gigante y meterla en un calendario.
- Pasto no tiene escudo, así que lleva un monograma de marca.
- **Pregunta al dueño:** ¿el «Agéndalo» debe quedarse en el archivo de calendario o prefieren que lleve a un recordatorio por WhatsApp o redes, que exigiría gestionar suscriptores?
