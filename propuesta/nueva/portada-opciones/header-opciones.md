# Cabecera: 4 opciones para el estilo Cartel

Wireframes de alta fidelidad: cabecera completa con el hero Cartel B-a5 debajo, a 1440 y 375 px.
Archivos: `propuesta/html/nueva/opciones/header-1.html` … `header-4.html`.
Cada página usa el markup real de `index.html` (megamenús incluidos) con los mismos hooks `data-*` y las mismas clases funcionales. El menú móvil, el buscador (con el atajo `/`), el megamenú y el estado pegado funcionan con `main.js`. Solo la opción 4 lleva un script mínimo propio (el encogimiento).

| # | Idea | Qué se ve | Alto escritorio / pegado / móvil |
|---|------|-----------|-----------------------------------|
| 1 | Afiche en pestañas | Papel blanco y logo azul. Las secciones son pestañas de cartel en Archivo 900 condensado y mayúsculas, apoyadas sobre un filete de tinta de 2 px (el mismo que abre los módulos). Activo = pestaña azul; con el panel abierto, la pestaña se vuelve de tinta. | 114 / 50 / 58 |
| 2 | Etiqueta con cinta | Franja azul delgada solo para el buscador y las redes. El logo azul original va en una etiqueta de papel pegada con dos cintas, que cuelga sobre la fila blanca de secciones. Activo = tira azul recortada bajo la palabra. | 100 / 56 / 56 |
| 3 | Tira de papel | Masthead de periódico con el logo centrado (buscador a la izquierda, redes a la derecha; en móvil, lupa, logo y Menú). Las secciones van en una tira de papel rasgado; el activo lleva la misma tira azul que tapa «nadie» en el titular. | 112 / 48 / 56 |
| 4 | Barra única que se encoge | Una sola barra azul profundo con todo, canto inferior de papel rasgado. Al bajar se encoge (72 a 52; en móvil, 56 a 48) y las redes se van. Activo = tira de papel blanco con la palabra en azul. | 72 / 52 / 56 a 48 |

## Recomendación
**Opción 3, «Tira de papel».** Es la que mejor amarra cabecera y hero: la tira azul del ítem activo es la misma pieza del titular, la tira rasgada repite el lenguaje de recortes sin competir con la foto pegada, y el masthead centrado le da presencia de medio. Además mantiene el alto actual (112 / 48), así que no cambia nada debajo.
Alternativa si se quiere más espacio para el video: la opción 4 (72 px).

## Verificación (navegador, 1440×900 y 375×812, con 5 s de espera por la animación)
- Sin scroll horizontal en ninguna.
- El hero cabe: a 1440, la boleta termina entre 730 y 777 px y el asomo del módulo siguiente sigue visible. A 375, la boleta termina en 709 a 712 px, antes de la barra inferior (747).
- Menú móvil: abre y cierra («Menú» pasa a «Cerrar»). La hoja empieza en el borde de la cabecera. La lupa abre el campo y le pasa el foco.
- Megamenú: abre a todo el ancho bajo la barra en las 4 opciones. Estado pegado (1 a 3) y encogido (4) comprobados.
- Foco visible: azul sobre blanco y blanco sobre azul. En la etiqueta de la opción 2, anillo doble blanco y tinta.
- Objetivos táctiles de 44 px. Logo original sin deformar: azul `assets/img/LogoHablaDeportes.webp` en 1 a 3 y blanco en 4. El rojo solo aparece en el punto «en vivo».

## Pendientes
- El hover real del megamenú se probó con eventos de puntero simulados: falta pasarle un ratón de verdad.
- No se probó entre 1024 y 1279 px. En las opciones 2 y 4 se ocultan las redes en ese rango, pero la fila puede quedar justa.
- Opción 4: la cabecera es fija y el contenido lleva un relleno superior. En WordPress hay que replicar ese relleno.
- Opciones 2 y 4: la cinta y el canto rasgado son CSS (`clip-path`). Hay que validarlos en Safari iOS.
- La barra inferior móvil no cambia en ninguna opción, como se aprobó.
