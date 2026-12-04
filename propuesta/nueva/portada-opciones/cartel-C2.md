# Cartel C2 · «Cartel de radio» en blanco (ronda 2)

**Concepto (sin cambios):** el programa de radio convertido en afiche. Las ondas salen del micrófono del video, el sonido se activa con una perilla y la escaleta es un dial con aguja. Wireframe: `html/nueva/opciones/cartel-C2.html` (`?envivo=si` / `?envivo=no`). La versión anterior queda intacta en `cartel-C.html`.

## Qué cambió y por qué (feedback del dueño: «fondos blancos, sin puntos»)
1. **El papel ahora es blanco puro `#FFFFFF`.** Antes era hueso `#F6F1E7`, y el blanco además mejora el contraste: tinta 17,2:1, azul 8,8:1, gris-600 6,5:1. El blanco es el mismo de las demás páginas, así que la portada ya no se ve como una pieza aparte.
2. **Quité todas las tramas.** Ya no hay puntos sobre el fondo ni sobre la foto. La foto de póster queda en un **dúo-tono plano**, con las sombras en azul brand-700 y las luces en blanco. Para que funcione en blanco, el póster aísla su mezcla (`isolation: isolate`).
3. **Las ondas son líneas y los rayos son formas planas.** Los anillos son trazos de 1,5 a 3 px en azul de marca. Los rayos son un abanico plano en brand-50 `#EDF2F7`, con borde nítido y sin degradado ni punteado.
4. **Sigo sin bloques de azul marino.** El azul aparece en la franja del h1, la sombra plana del video, la perilla, el botón y la nueva firma sonora.
5. **Se mantiene igual:** la perilla de sonido, el dial de 10:00 a 12:00 con la aguja roja solo al aire, el autoplay silenciado, una sola h1 y AA en todo. El único acento cálido sigue siendo el sol `#F2C14E` (tinta encima 10,3:1), solo en la pegatina «Vuelve al aire». Lo justifica que es la luz de la mañana y que nunca coincide con el rojo, porque al aire la pegatina pasa a rojo.

## La idea nueva: **la firma sonora**
Debajo de «EL SHOW DE LAS MAÑANAS» hay una forma de onda de 56 barras planas, azules con algunas en tinta. Funciona como un logotipo del sonido del programa. Fuera del aire está quieta, como una onda impresa en el afiche. Al aire, o cuando el visitante sube la perilla, las barras **suenan** (se mueven como un ecualizador). Es lo que se recuerda: el afiche «suena» cuando el programa está al aire. Sirve también como pieza de marca para cortinillas, miniaturas y redes, y en WordPress es un SVG estático más una clase CSS. Con «reducir movimiento» queda quieta.

## 5 reglas de estilo (fondo blanco, sin puntos)
1. **Papel blanco y tinta.** El fondo es siempre `#FFFFFF`. La textura la ponen la tipografía y las formas, nunca una trama.
2. **Formas planas con borde duro.** Los recuadros llevan un borde de tinta de 2 a 3 px y una sombra desplazada sin difuminar (en azul o tinta). Las esquinas son rectas, sin degradados ni puntos.
3. **Una sola pieza de afiche por pantalla.** Puede ser el titular en mayúsculas de Archivo 900, la franja ladeada o la pegatina. El resto va en tipografía de lectura.
4. **El sonido y el tiempo se dibujan.** Las ondas son líneas finas, la firma sonora son barras planas y las horas van en la escala del dial. Solo se mueven si de verdad suena algo (al aire o con sonido) y nunca con «reducir movimiento».
5. **Una foto por cartel, en dúo-tono plano** azul y blanco. El color queda para el video. Ningún texto va sobre un rostro.

## Verificación
A 1440×900 el asomo empieza a los 802 px (se ven 88 px). A 375×812 el dial termina a los 743 px, por encima de la barra inferior (747 px). No hay scroll horizontal ni errores de consola, y hay una sola h1.

## Riesgo y pregunta
En móvil el hero cabe con 4 px de margen. Si el titular del episodio pasa de 2 líneas, el dial baja más allá del primer pantallazo. Para evitarlo, el titular se limita a 2 líneas o la firma sonora se reduce a 24 px.
**Pregunta al dueño:** ¿la firma sonora puede ser un elemento fijo de la marca del programa, para usarla también en video y redes?
