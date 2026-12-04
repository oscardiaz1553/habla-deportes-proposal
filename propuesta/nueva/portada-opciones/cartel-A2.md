# Cartel A2 · Cartel tipográfico en blanco

Wireframe: `propuesta/html/nueva/opciones/cartel-A2.html` (`?envivo=si` muestra el estado al aire). Reemplaza a la ronda 1 (`cartel-A`), que se conserva.

**Concepto.** Un afiche de letras sobre papel blanco: el grito apilado manda y el programa se ve por una ventana recortada entre las palabras.

## Qué cambió y por qué (feedback del dueño: «fondos blancos, sin puntos»)
| Ronda 1 | A2 | Por qué |
|---|---|---|
| Papel hueso `#F5F1E8` | **Blanco `#FFFFFF`** en página y hero | Lo pidió el dueño. Además coincide con la regla del sistema («fondo siempre blanco») |
| Trama de puntos en el fondo y sobre el video | **Cero tramas**. El dúo-tono es plano: gris impreso sobre azul Habla `#294D6E` | Limpio y moderno. La foto se lee mejor y no hay moiré en móvil |
| Borde dentado de papel | Eliminado. El hero termina con aire y el filete de la sección siguiente | Sobre blanco el borde no se ve y solo sumaba ruido |
| Sombra de la ventana azul medio | **Bloque plano `brand-100` `#D8E3ED`** desplazado 16 px | Da el efecto de recorte pegado sin oscurecer el hero (sin azul marino grande) |
| — | **Filete de tinta de 2 px** sobre la bajada | La textura ahora es línea y no punto |

Se mantiene: el autoplay silenciado con «Activar sonido» (al activarlo, el dúo-tono pasa a color), el rojo solo cuando está al aire, el amarillo `#F2C230` como único acento cálido (solo en la pegatina; tinta encima 10,4:1), el contraste AA (tinta sobre blanco 17,2:1; papel sobre azul 8,8:1), una sola `h1` y los ganchos `data-hero-*` de `main.js`.

## Idea nueva: la pegatina-reloj
La pegatina amarilla deja de ser un horario fijo y **cuenta el tiempo del programa** en hora de Bogotá:
- Antes de salir: «AL AIRE EN 1 H 12 MIN».
- Al aire, en rojo: «EN VIVO · MIN 34».
- Después de las 12:00 o en fin de semana: «MAÑANA 10:00 A. M.» o «EL LUNES 10:00 A. M.».

Así el cartel cambia cada vez que se mira, como la radio. Da una razón para volver a las 10:00 y convierte el dato del cliente («la transmisión va dentro de la web») en un gesto de marca. Son 20 líneas de JavaScript en texto plano, se actualizan cada 30 s y no tienen animación: no se ven afectadas por «reducir movimiento». Sin JavaScript se lee «Al aire 10:00 a. m.».

## 5 reglas de estilo (fondo blanco, sin puntos)
1. **Una palabra manda por módulo.** Solo una pieza en Archivo 900 condensado y mayúsculas (marcador, cifra de la tabla, nombre del Short). El resto va en Inter.
2. **Color en bloques planos de la escala azul.** `brand-600` para calar la palabra clave y `brand-100` para las sombras desplazadas (16 px). No hay degradados, sombras difusas ni azul marino en superficies grandes. Las esquinas van rectas.
3. **La textura es línea.** Filetes de tinta de 2 px para abrir cada bloque y de 1 px entre ítems. Nunca puntos, tramas ni grano.
4. **Dúo-tono plano en las fotos de apoyo y color en el protagonista.** Gris sobre azul Habla, sin trama. Lo principal de cada módulo va a color o pasa a color al interactuar.
5. **Una pegatina por vista, y siempre con tiempo.** Va ladeada (−4°) y lleva un dato temporal («Al aire en…», «Faltan 3 días», «Hoy 10:00 p. m.»). Amarilla si es horario y roja solo si es en vivo.

**Móvil (375×812).** Orden: «¡LLEGÓ EL QUE», «NADIE» con la pegatina al lado, la ventana a sangre, «VIO VENIR!», el filete, la bajada, el botón y el partido. Cabe sobre la barra inferior (el hero termina en 708 de 747 px) y no hay scroll horizontal. En escritorio el hero termina en 851 de 900 px y asoma «Lo último».

**Esfuerzo.** Bajo: CSS sobre la portada actual más un script mínimo para la pegatina.

**Riesgos.**
- Sin el papel, el hero depende 100 % de la tipografía: el grito exige el límite de caracteres en el CMS (14, 7 y 10).
- La pegatina-reloj necesita que la hora del servidor o del navegador sea confiable. Los feriados se agregan como una lista.

**Pregunta al dueño.** Los días feriados sin programa, ¿la pegatina anuncia la próxima emisión o muestra un clip destacado?
