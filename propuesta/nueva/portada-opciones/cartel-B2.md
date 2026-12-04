# Cartel B2 · Collage de recortes sobre blanco (ronda 2)

**Concepto.** El programa armado como un collage limpio sobre papel blanco. El video es una foto pegada con cinta, rodeada de recortes en duotono plano, formas azules de la marca y la escaleta del día impresa en cinta adhesiva.

Wireframe: `html/nueva/opciones/cartel-B2.html`. B1 se mantiene intacta en `cartel-B.html`.

## Qué cambió y por qué (feedback del dueño: «fondos blancos, sin puntos»)
| Antes (B) | Ahora (B2) |
|---|---|
| Papel hueso `#F4F0E8` con grano | Fondo blanco puro `#FFFFFF`, sin grano (tinta 17,2:1 y brand-600 8,8:1) |
| Duotono con trama halftone | Duotono plano con filtro SVG, sin trama. Presentador de `#0F2133` a `#D8E3ED` e hinchada de `#203E5A` a `#9FBAD3` |
| Sol azul con puntos | Sol `#294D6E` liso, más una media luna `#D8E3ED` y una banda `#D8E3ED`, todas planas |
| El papel pegado se separaba del fondo por el color | Sobre blanco, el papel se separa con un filete `#DCE2E8` y una sombra suave de contacto |

Se mantiene lo que funcionaba:
- El video arranca solo y en silencio, con «Activar sonido» a un clic (main.js §8).
- El rojo aparece solo cuando hay transmisión en vivo.
- No hay bloques grandes de azul marino.
- Hay una sola h1.
- Todo el texto cumple AA y nunca va sobre un rostro.

## Idea nueva: «la cinta de la escaleta»
La escaleta del programa va impresa en una cinta adhesiva que cruza el collage en diagonal (−3°), con un trozo de cinta por franja: 10:00 Apertura · 10:30 Junior a fondo · 11:00 Selección · 11:30 La tribuna al aire.
- La franja siguiente (o la que está al aire) va en un trozo azul `#294D6E` con letra blanca.
- Fuera del aire, la cinta muestra la escaleta del próximo programa («Lun 9 nov»).

Así la radio se vuelve un objeto que se ve y que cambia cada día. Ningún medio de la competencia lo tiene, y responde a que el cliente pide «videos del programa» primero (P2) y una web «cercana» (P13). Es una lista real (`<ol>`): tinta sobre `#D8E3ED` da 13,6:1. En WordPress es un campo repetible del programa del día.

## 5 reglas de estilo (fondo blanco, sin puntos)
1. **El blanco es el papel.** Nunca hay texturas, tramas ni degradados. La profundidad viene de la superposición, de filetes `#DCE2E8` y de una sola sombra suave de contacto, que lleva solo el papel pegado.
2. **El color va en piezas planas y recortadas** (círculo, media luna, banda, tira, cinta), siempre de la escala brand. Un bloque azul fuerte por composición y nunca azul marino de fondo.
3. **Las fotos son recortes en duotono plano de marca**, en círculo o en tira rasgada. Nunca llevan texto encima.
4. **Debajo del collage hay una retícula de 12 columnas.** El texto nunca gira. El papel gira ±1,5° y las etiquetas y cintas ±3°. Hay como máximo 4 piezas giradas por pantalla.
5. **Los datos viven en objetos pegados** (boleta, pegatina, cinta, sello), con cifras en Archivo 900 condensado y el texto en Inter.

## Móvil (375×812)
Va igual que B: video pegado a lo ancho, titular en 3 líneas, botón y boleta. El contenido llega hasta los 658 px y no hay scroll horizontal. La cinta de la escaleta, el sello y las formas grandes no se muestran en el hero. La cinta pasaría como primera franja del bloque siguiente.

## Esfuerzo: medio
Es igual que B más la cinta, que es CSS y una lista. Así se quita una capa de complejidad: sin máscaras de grano ni modos de fusión.

## Riesgos
- Sobre blanco, el collage puede verse más «limpio» y menos de barrio. El carácter ahora depende de los recortes reales, así que hay que pedir retratos de Juan Salvador y fotos de la hinchada sobre fondo limpio.
- La cinta exige que alguien cargue la escaleta cada día (Kathia o Sergio).

## Pregunta al dueño
¿Nos comparten la escaleta típica del programa (franjas y horarios) para que la cinta salga con contenido real?
