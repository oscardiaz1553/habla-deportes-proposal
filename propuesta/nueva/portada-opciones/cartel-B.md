# Cartel B · Collage de recortes

**Concepto.** El programa como un collage pegado en una pared de barrio: el video es una foto pegada con cinta y, alrededor, recortes del presentador y de la hinchada sobre formas planas azules. Todo encaja en la retícula de 12 columnas.

Wireframe: `html/nueva/opciones/cartel-B.html`

## Qué ve el visitante, en orden (1440×900)
1. La cabecera real, igual que en la portada.
2. En las 7 columnas de la derecha está el video del programa: una «foto pegada» girada −1,5°, con cinta en las esquinas. Arranca solo y en silencio, con el botón «Activar sonido» a la vista. La pegatina «AL AIRE 10:00 a. m.» está pegada sobre la foto.
3. En las 5 columnas de la izquierda va el titular de afiche («EL REFUERZO DE JUNIOR QUE ~~NADIE~~ ESPERABA»). La palabra clave queda en una tira de papel azul. Debajo van la bajada y «Ver el programa».
4. Alrededor del video, como decorado, van el recorte circular de Juan Salvador en duotono, la tira rasgada de la hinchada, un sol azul con trama de puntos y el sello «Hecho en Barranquilla».
5. La boleta troquelada del próximo partido: Pasto vs. Junior, mié 11 nov, 10:00 p. m., Junior 17.º con 16 pts (Datafactory).
6. Un asomo de 96 px de «La semana del programa». No hay scroll horizontal.

## Paleta (solo la marca)
| Uso | Hex | Por qué |
|---|---|---|
| Papel hueso (fondo) | `#F4F0E8` | Es el blanco cálido del cartel. La tinta da 14,9:1 y brand-600 da 7,7:1 |
| Papel de foto y boleta | `#FBF9F4` | Separa el papel pegado del fondo |
| Tinta | `#111C27` (gray-900) | Titular y texto |
| Azul del logo | `#294D6E` (brand-600) | La tira del titular, el botón, el sol y el sello |
| Duotono | `#0F2133`→`#D8E3ED` (presentador) y `#203E5A`→`#9FBAD3` (hinchada) | Son fotos de la escala brand: el Junior entra por la foto, no por la paleta |
| Banda diagonal | `#D8E3ED` (brand-100) | Forma plana |
| Pegatina | `#0F2133` con blanco y `#9FBAD3` | 16:1 y 8,1:1 |
| Cinta | kraft translúcido `rgba(226,214,186,.82)` | Es material, no color. Nunca lleva texto |
| En vivo | `#D42318` | Solo el chip del video cuando está al aire |

**Sin acento cálido.** El calor lo dan el papel hueso y la cinta, así que no hace falta coral ni amarillo.

## Tipografía y 5 reglas de composición
Los titulares van en Archivo 900, en mayúsculas, con ancho 80 %, interlineado 0,9 y tracking −0,02 em. Las etiquetas y la boleta van en Archivo 800/900. El texto y la interfaz van en Inter 400/600.
1. **Debajo del caos hay una retícula.** El texto vive en sus columnas y nunca gira. Solo se salen al canalón los adornos (cinta, sello, pegatina).
2. **Los giros son pequeños y escasos:** ±1,5° para el papel y ±3° para las etiquetas. Hay como máximo 3 piezas giradas por pantalla.
3. **Hay un solo gesto de color por bloque.** Es una tira azul que tapa una palabra o una etiqueta. El resto es tinta sobre papel.
4. **Las fotos son recortes en duotono de marca con trama de puntos.** Nunca va texto sobre un rostro. Solo el papel pegado lleva una sombra corta de contacto.
5. **Los datos van en objetos de papel** (boleta, pegatina, sello), con cifras en Archivo condensado.

## Móvil (375×812)
Primero va el video, pegado y a lo ancho, con la pegatina «AL AIRE» abajo y el recorte del presentador en la esquina. Después van el titular en 3 líneas, «Ver el programa» y la boleta compacta. El contenido llega hasta los 656 px y el asomo queda sobre la barra inferior. Se ocultan la bajada, el sello, la banda y el enlace a YouTube. No hay scroll horizontal.

## Accesibilidad y movimiento
Hay una sola h1. Lo decorativo lleva `aria-hidden`. Con «reducir movimiento» se quita la entrada «pegado» y main.js no carga el video, así que queda el póster con play. Los textos cumplen AA.

## Esfuerzo: medio
El video reutiliza tal cual el escenario de main.js §8. Lo nuevo es CSS: duotono con filtro SVG, bordes rasgados con `clip-path`, la boleta con máscara y la pegatina. En WordPress, los recortes deberían llegar ya tratados (PNG o WebP con transparencia) o usar el mismo filtro.

## Riesgos
- **Fotos.** Con el banco actual se usan solo 3 (js-1, js-2 y junior-bicampeon). Los «recortes» son círculos y tiras, no siluetas, y la «hinchada» son jugadores. Habría que pedir al cliente:
  - 3 o 4 retratos de Juan Salvador y del equipo de la mesa, sobre fondo liso para recortarlos.
  - Fotos de la hinchada en el Metropolitano (tribuna, banderas).
  - Texturas propias del programa: cortinillas y fondos.
- **Mantenimiento.** Si cada recorte se arma a mano, Kathia y Sergio no van a poder sostenerlo. Lo fijo debe ser el marco (sol, banda, sello) y lo diario solo el video y el titular.
- **Formalidad.** Se puede leer como «poco serio» frente a ESPN. El orden de la retícula y la paleta solo azul lo contienen.

## Pregunta al dueño
¿Nos pueden mandar 3 o 4 fotos de Juan Salvador y de la hinchada sobre fondo limpio, para hacer los recortes de verdad, o preferimos un collage solo de formas y del video?
