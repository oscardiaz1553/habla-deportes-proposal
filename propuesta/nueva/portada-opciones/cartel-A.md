# Cartel A · Cartel tipográfico

Wireframe: `propuesta/html/nueva/opciones/cartel-A.html` (http://localhost:8080/nueva/opciones/cartel-A.html · `?envivo=si` para ver el estado al aire).

**Concepto.** El hero es un afiche pegado en una pared de Barranquilla. Lo protagoniza un grito de cuatro líneas, y el programa se ve en vivo por una ventana recortada dentro de las letras.

**Qué ve el visitante y en qué orden**
1. El grito gigante: «¡LLEGÓ EL QUE / NADIE / VIO / VENIR!». La palabra clave va calada en un bloque azul.
2. La ventana con el video. Arranca solo y sin sonido, en dúo-tono azul con trama de puntos, como si fuera parte del papel.
3. La pegatina amarilla ladeada «AL AIRE 10:00 A. M.». Al aire se vuelve roja: «EN VIVO AHORA».
4. Debajo, el titular real, «Ver el programa» y el próximo partido de Junior: Pasto–Junior, mié 11 nov, 10:00 p. m.
- **Gesto propio.** Con el botón «Activar sonido», el dúo-tono se apaga y el video pasa a color: el cartel cobra vida. Responde a lo que pidió el cliente: video del programa primero (respuestas 1, 2 y 7), sentirse «moderna, cercana» (13) y la energía de Olé (12).

**Paleta (derivada de la marca)**
| Color | HEX | Uso |
|---|---|---|
| Papel hueso | `#F5F1E8` | Fondo del afiche. Es el único neutro cálido y solo vive en el hero. La página sigue en blanco |
| Tinta | `#111C27` (gray-900) | Grito y textos (15,9:1 sobre el papel) |
| Azul Habla | `#294D6E` (brand-600) | Bloque de la palabra clave, la última línea, la sombra plana de la ventana y el botón (7,8:1) |
| Azul profundo | `#0F2133` (brand-900) | Sombra del dúo-tono (el negro de la foto se imprime en este azul) |
| Trama | `#D8E3ED` (brand-100) | Halftone del fondo, que se desvanece |
| Sol | `#F2C230` | **Único acento cálido.** Solo en la pegatina del horario, con tinta encima (10,4:1). Es el sol del Caribe y el amarillo de la Selección, sin apropiarse de ningún club |
| Rojo en vivo | `#D42318` | Solo cuando el programa está al aire (pegatina y rótulo de la ventana) |

**Tipografía.** Archivo 900, ancho 68 (eje `wdth`), mayúsculas, interlineado 0,84, de 148 px en escritorio a 58 px en móvil (`min(10vw, 16vh)`). Inter queda para la bajada y la interfaz. El grito es el `h2` del hero. Hay una sola `h1`, oculta: «Portada de Habla Deportes».

**Cinco reglas para que el resto de la página «se sienta» cartel**
1. **Una palabra por módulo manda.** Cada sección tiene una sola pieza en Archivo 900 condensado mayúscula: el número de la tabla, el marcador o el nombre del Short. Lo demás va en Inter. Nunca dos gritos juntos.
2. **Bloques planos sin degradados ni sombras difusas.** La profundidad se hace con una sombra plana desplazada 12 px, en azul o tinta. Las esquinas van rectas.
3. **Dúo-tono azul para las fotos de apoyo y color para el protagonista.** Las miniaturas secundarias van en dúo-tono con trama. El video o la foto principal de cada módulo va a color, o pasa a color al interactuar.
4. **Una pegatina por vista.** Si hay una etiqueta ladeada (−4° / +2,5°), es una sola y lleva un dato de tiempo («Al aire», «Hoy 10:00 p. m.», «Faltan 3 días»). Amarilla si es horario, roja solo si es en vivo.
5. **El papel solo en los momentos.** El fondo hueso con trama y el borde dentado se reservan para el hero y para un máximo de un módulo «evento» más abajo (por ejemplo, el partido de Junior). El resto va en blanco con filetes de 1 px.

**Móvil (375×812).** Primero «¡LLEGÓ EL QUE», luego «NADIE» con la pegatina a su derecha, la ventana a sangre (16:9), «VIO VENIR!» en una línea, la bajada, el botón y el partido. Cabe sobre la barra inferior y asoma «Lo último». Sin scroll horizontal (medido: 375 = 375).

**Esfuerzo.** Bajo a medio. Es CSS puro sobre los ganchos `data-hero-*` de `main.js` §8, sin JavaScript nuevo. En WordPress, el grito sale de tres campos («línea 1», «palabra clave», «remate», cada uno de 14, 7 y 10 caracteres como máximo). Si están vacíos, se usa «EL SHOW / DE LAS / MAÑANAS». Fuente: un `<link>` extra a Archivo 900 con ancho 62–100.

**Riesgos.**
- **Texto editorial a tamaño de afiche.** Un grito largo rompe la composición: hay que imponer límites de caracteres en el CMS.
- **El dúo-tono sobre el iframe.** Usa `filter` y `mix-blend-mode: screen`. Funciona en Chrome, Safari y Firefox actuales; si no, se ve el video a color, que no es una falla grave.
- **Gráficos del propio video.** Los controles van arriba a la derecha en escritorio para no tapar los rótulos inferiores del programa. En móvil van abajo y pueden tapar parte de ese rótulo.
- **Cansancio.** El cartel funciona si es la excepción. Por eso existen las reglas 4 y 5.
- **Movimiento.** Con «reducir movimiento» no hay entrada animada ni autoplay: queda el póster en dúo-tono con play.

**Pregunta al dueño.** ¿El grito gigante lo escribe el equipo cada día para el video destacado (más vivo, exige disciplina editorial) o es fijo con el nombre del programa, «El show de las mañanas» (más estable, menos noticia)?
