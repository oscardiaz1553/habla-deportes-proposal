# Cartel C-c y C-d · dos versiones limpias del «Cartel de radio»

Las dos van sobre blanco puro, sin puntos, sin bloques de azul marino y **con un solo gesto de radio**. No llevan acento cálido: el color lo ponen el azul del logo, la tinta y el rojo, y el rojo aparece solo cuando el programa está al aire. Las dos siguen el mismo orden: **titular → video → botón**, y usan el reproductor de la portada (`main.js` §8), que arranca sin sonido y lo activa con un clic. Para ver los dos estados: `?envivo=si` / `?envivo=no`.

| | **C-c «El sintonizador»** · `html/nueva/opciones/cartel-C-c.html` | **C-d «La hora»** · `html/nueva/opciones/cartel-C-d.html` |
|---|---|---|
| Gesto | **Una sola línea de dial** de 10:00 a 12:00 m. a todo el ancho, con la aguja. Fuera del aire la aguja queda en 10:00, en tinta. Al aire marca la hora real, en rojo, y su cabeza late. | **La hora en tipografía gigante** (Archivo 900 condensada, 248 px). Fuera del aire dice «10:00 a. m.» en azul, la hora de la cita. Al aire muestra la hora real en tinta, los dos puntos laten y el rótulo pasa a rojo. |
| Video | **Rectángulo 16:9 grande** (8 de 12 columnas, unos 820 px). Es el más video-first. | **Disco con un aro azul**, como el cono de un parlante (448 px en escritorio, 248 px en móvil). |
| Composición | Va en franjas apiladas: titular, dial, y debajo el video con la columna del programa. | Va en dos columnas: a la izquierda la hora y el programa, a la derecha el disco. Hay mucho aire entre la hora y el programa. |
| Sonido | Píldora blanca sobre la esquina del video. | Píldora azul montada sobre el borde inferior del disco. |

**En las dos:**
- **Partido:** solo en escritorio. Muestra «Pasto vs. Junior · mié 11 nov · 10:00 p. m. (hora por confirmar) · Junior 17.º, 16 pts», con datos de `data-datafactory.json`.
- **Escudos:** el de Junior es el original (`escudo-junior.webp`), a 28 px, sin recolorear y con aire alrededor.
- **Pasto** va en texto porque **falta su escudo oficial, pendiente del cliente**.
- **Foto de póster:** js-1, a color. Ningún texto queda sobre el rostro.
- **Movimiento:** con «reducir movimiento» no se carga el video y no hay latidos.

## 3 reglas de estilo
1. **Un gesto por pantalla.** La radio se nota en un solo objeto: el dial o la hora. Todo lo demás es tipografía de lectura y aire.
2. **El tiempo es el dato gráfico.** Lo único que «suena» es la hora real del programa, en la aguja o en las cifras. Solo se mueve al aire y nunca con «reducir movimiento».
3. **Tres colores con un papel fijo cada uno.** El azul identifica la marca y la cita, la tinta lleva la lectura y el rojo significa «en vivo». No hay acento cálido ni sombras desplazadas.

## Riesgos
- **C-d, el disco deja ver solo el 44 % del cuadro.** Se pierden los lados del video, la marca de YouTube («Más videos») y los rótulos del video. Hay que validar con YouTube que el recorte es aceptable, y los programas deben encuadrar al presentador al centro.
- **C-d, la hora gigante compite con el h1.** La lectura empieza por el titular porque va arriba, pero la cifra es lo que más pesa. Si el dueño quiere que el nombre del programa mande, hay que bajar la cifra a unos 180 px.
- **C-c, el dial puede verse demasiado sobrio.** Fuera del aire la aguja queda quieta en el extremo. Sin al aire, el gesto es sutil.
- **Margen en móvil.** Ninguna se sale de la primera vista: el botón termina en 631 px en C-c y en 676 px en C-d al aire, y la barra inferior empieza en 747 px. Si el titular del episodio pasa de 2 líneas, C-d al aire queda justo.
- **El video en vivo** solo funciona si el canal está transmitiendo. Si no, YouTube muestra «no disponible», igual que en la portada actual.

## Recomendación
**C-c.** Es la más limpia y la más video-first: el video ocupa más del doble de área que el disco y el dial explica el horario sin palabras. Además pasa a WordPress sin fricción, con un SVG o gradientes CSS y una variable `--pos`. **C-d** es la más memorable como pieza de marca. Conviene guardar «la hora gigante» para la página `en-vivo.html` o para las redes.

Verificado a 1440×900 y 375×812: cabe en la primera vista, no hay scroll horizontal, el margen lateral es de 16 px, hay una sola h1 y la consola no muestra errores.
