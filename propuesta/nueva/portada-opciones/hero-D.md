# Hero D · «La voz de Barranquilla»

**Concepto:** el hero es el programa al aire y su gente: el video arranca solo y en silencio, al lado está quién habla hoy y qué dice la tribuna, y debajo, el dial con la escaleta del día. Wireframe: `html/nueva/opciones/portada-hero-D.html` (estado de ejemplo: lunes 9 de noviembre, 10:47 a. m., al aire).

## Primera vista, en orden (1440×900: cabecera 112 px, hero hasta 782 px, asomo de 94 px)
1. **Cabecera real** (azul, logo blanco, menú) copiada de la portada actual.
2. **Video del programa** (8 columnas, 16:9): autoplay silenciado; sobre la imagen solo la píldora «En vivo», «Activar sonido» y pausa.
3. **Columna de la voz** (4 columnas, fondo blanco): «Al aire hasta las 12:00 m. · desde Barranquilla» → *El show de las mañanas* → titular del programa de hoy (h2) → bajada de una línea → **«En la mesa hoy»**: Juan Salvador y dos voces más, con monogramas en la cursiva del logo (sin fotos) → **la voz del hincha**: un mensaje leído al aire, entre comillas latinas «», con barrio y red de origen → **«Sé parte del programa»** (botón principal) y «Ver en YouTube».
4. **El dial de hoy** (bajo el video): la escaleta de 10:00 a 12:00 dibujada como la escala de un sintonizador, con la aguja en la hora actual y los cuatro tramos («Ahora», «Después», «La tribuna al aire»).
5. Asomo de «La semana del programa».

**El gesto propio:** el dial. Viene del oficio de radio y de la idea de que «el tiempo es la estructura» (`01-sistema-de-diseno.md` §2.3). Lo caribeño está en la voz y no en la decoración: hinchas con barrio (Rebolo), habla costeña en el mensaje y comillas grandes en la cursiva del logo. No lleva palmeras, ni carnaval, ni fondos azules. **El rojo solo aparece al aire:** la píldora y la aguja. Fuera del aire, la aguja pasa a tinta y se queda en 10:00 («Próximo programa: lunes, 10:00 a. m.»), y el video muestra el último programa.

## Qué preferencia del cliente atiende cada decisión (`05-respuestas-cliente.md`)
- El video abre y el programa al aire va dentro de la web: P1 «Ver videos», P2 «1) Videos del programa» y P7 «la transmisión se ve dentro de la web: Sí».
- El titular y la escaleta muestran de qué se habla hoy: P1 «Leer noticias». La noticia es lo que dice el programa.
- Personas, monogramas y el mensaje del hincha: P13 «Moderna, Cercana».
- La voz de Juan Salvador en primer plano, con enlace a su espacio y a X: P6 «Espacio propio para Juan Salvador: Sí».
- «Ver en YouTube» y el mensaje del hincha llegado por X: P5, redes YouTube, Instagram, X y Facebook.
- Titular sobre blanco y nada de texto sobre la foto: P12, ESPN y Olé, no AS.
- Junior en el titular de ejemplo: P3 «Aparte de Junior…». Junior sigue en el centro.
- Sin pauta en el hero: P8 a P11 (10 aliados y pauta). Los aliados van en el pie y la pauta genérica en sus huecos.

## Móvil (375×812)
Cabecera de 56 px → video a sangre (16:9, 211 px) → una línea «El show de las mañanas, al aire hasta las 12:00 m.» → titular de 26 px → los tres monogramas en fila («Juan Salvador y 2 voces más») → botón a todo el ancho «Sé parte del programa» → dial compacto (escala, tramo «Ahora» y tramo «Después»), que termina a los 703 px, sobre la barra inferior (747 px). La bajada, el mensaje del hincha y «Ver en YouTube» se ocultan en móvil. Medido en el navegador: sin desbordamiento horizontal ni errores de consola.

## Nuevo y reutilizado. Esfuerzo: **medio**
- **Reutilizado:** la cabecera y la barra inferior, el escenario de video con autoplay silenciado (`data-hero-player` de `main.js`), `live-pill`, `btn`, `link-action` y los tokens.
- **Nuevo:** el dial (CSS, más un cálculo en JS de la posición de la aguja con el mismo reloj que ya decide «al aire»), los monogramas de las voces, el bloque del mensaje del hincha (en WordPress: un campo que la redacción llena cuando lee un mensaje) y la ficha «En la mesa hoy» (tres campos por programa).

## Qué material necesitamos del cliente
Fotos nuevas del estudio: retratos cuadrados de cada voz del programa, que reemplazan los monogramas, y una toma amplia de la mesa. La foto de Juan Salvador se usa una sola vez y el banco de fotos está agotado. También necesitamos los nombres y roles del equipo al aire, la escaleta tipo de un programa y permiso para citar mensajes de oyentes (nombre o barrio).

## Dos preguntas al cliente
1. ¿Por dónde llegan hoy los mensajes de los oyentes al programa (WhatsApp, X, comentarios de YouTube) y quién los elige para leerlos al aire? De eso depende el botón «Sé parte del programa».
2. ¿El programa tiene una escaleta fija por tramos (por ejemplo, 10:30 Junior y 11:30 la tribuna), o cambia cada día? ¿Quién podría cargarla cada mañana?
