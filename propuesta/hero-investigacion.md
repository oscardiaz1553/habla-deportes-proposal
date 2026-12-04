# Hero de la Home: investigación (ronda 3)

Revisión hecha el 18 de noviembre de 2026, con el navegador a 1440 × 900 (y The Verge también a 800 px), para las cuatro opciones `html/nueva/opciones/hero-v2-1..4.html`. Solo anoto lo que vi en pantalla o leí en la página; donde un banner de cookies tapaba parte de la portada, lo digo.

## Referencias revisadas

| # | Sitio | Lo que hace en la primera pantalla | Qué se adopta aquí |
|---|---|---|---|
| 1 | The Verge, https://www.theverge.com/ | La marca va enorme y en vertical al borde izquierdo, junto a una foto principal muy grande. A la derecha, una columna estrecha de últimas notas con miniaturas. Usa un solo color de acento (violeta) en botones y pestañas. | Composición asimétrica (una pieza enorme y una columna estrecha), un solo color de acento, tipografía como imagen. Opciones 3 y 4. |
| 2 | Premier League, https://www.premierleague.com/en/ | Una cinta de noticias en movimiento bajo la cabecera. Debajo, una retícula modular: noticia principal grande con el titular encima de la foto, lista de notas con miniatura y un panel de partidos. Las piezas tienen canto redondeado. | Cinta de datos en movimiento (opción 4) y retícula modular de piezas redondeadas (opción 2). |
| 3 | OneFootball, https://onefootball.com/en/home | Barra negra con llamada a su TV y botón «Watch now». La noticia principal va en una tarjeta grande y redondeada: foto a la izquierda y texto a la derecha, sobre fondo gris claro. | Tarjetas de canto redondeado y fondo gris muy claro para separar piezas sin filetes (opción 2). |
| 4 | Bleacher Report, https://bleacherreport.com/ | Arriba, una fila de marcadores. Debajo, una retícula de piezas sobre fondo oscuro y una columna de titulares numerados. Las cookies tapaban parte. | Confirma el orden «primero el contenido, los marcadores justo debajo o justo encima», como nuestra tira de partidos. |
| 5 | Marca, https://www.marca.com/ | Dos filas de navegación y una banda de resultados de la Copa del Rey antes de la foto principal. Las cookies tapaban la portada. | Contraejemplo: con tanta navegación encima, la foto principal empieza a media pantalla. Evitamos poner nada entre la cabecera y el hero. |
| 6 | ESPN Colombia, https://www.espn.com.co/ (redirige desde espn.com) | Tres columnas: menú lateral a la izquierda, noticia principal con foto grande al centro y lista de titulares a la derecha. | Patrón clásico de portal: es justo lo que queremos superar. Sirve de contraste. |
| 7 | Sky Sports, https://www.skysports.com/football | La noticia principal es un video: gran botón de play sobre la imagen y el titular al lado, en una tarjeta blanca. | El video manda en la primera pantalla y se ve como video (play claro, titular aparte). Opciones 3 y 4. |
| 8 | Inter, https://www.inter.it/en | Foto a sangre del estadio. Encima, en la parte baja, un bloque azul de marca a todo el ancho con un titular enorme en blanco, condensado. | Bloque de color de marca a sangre con titular enorme en blanco (opción 4). Nosotros lo hacemos sin mayúsculas y en peso 500. |
| 9 | Apple TV, https://tv.apple.com/ | Toda la primera pantalla es imagen: un muro de pósteres a sangre. Abajo a la izquierda, sobre un oscurecido, va el titular, una línea de texto y el botón. | Video a sangre con el texto superpuesto abajo a la izquierda, sobre un degradado (opción 1). |
| 10 | DAZN, https://www.dazn.com/es-ES/welcome | En el navegador solo cargó la pantalla de inicio con el logo. Leída la página como texto: banners de imagen a todo el ancho con titular, una línea de texto y un botón. | Mismo patrón que Apple TV: imagen a todo el ancho, titular y un solo botón (opción 1). |
| 11 | The Pudding, https://pudding.cool/ | Retícula de tarjetas, cada una con fondo de color plano (rojo, mostaza), número de entrega y fecha arriba, y título grande debajo. | Bloques de color plano con paleta acotada y metadatos pequeños sobre la pieza (opciones 2 y 4). |
| 12 | Awwwards, sitios de deporte, https://www.awwwards.com/websites/sports/ | Galería de sitios premiados: portadas de foto o video a sangre, tipografía grande y mucho fondo oscuro o de color plano. | Confirma la foto o el video a sangre con tipografía grande como lenguaje vigente del sector (opción 1). |

Godly (https://godly.website/) redirigía a recent.design, una galería genérica de diseño. No la uso como referencia.

## Tendencias (2025-2026) y cómo las usamos

Fuentes de tendencias: [StudioMeyer, «Webdesign trends 2026: reality check»](https://studiomeyer.io/en/blog/webdesign-trends-2026-reality-check), además de los resultados de búsqueda de [line25](https://line25.com/articles/web-design-trends-2026/), [DesignRush](https://www.designrush.com/agency/website-design-development/trends/web-design-trends) y [Bubble](https://bubble.io/blog/web-design-trends/). Son blogs de agencias y de herramientas: las tomo como señal, no como prueba.

- **Bento grid**: es la tendencia más repetida. StudioMeyer la da por consolidada para ordenar prioridades, pero no para textos largos. Aquí: la opción 2, con solo seis piezas.
- **Tipografía cinética**: StudioMeyer la limita al hero y pide que el texto se lea sin animación. Aquí: el titular entra palabra por palabra, cada una desde su propia máscara. Solo se mueve con `transform`, sin reflujo, y queda quieto con «reducir movimiento».
- **Tipografía variable a gran escala**: Archivo se carga con eje de anchura 75 a 100. El titular usa 75 % (condensado) y un tamaño grande, siempre en peso 500. El impacto viene del tamaño y del espacio.
- **Video a sangre con titular encima**: es el lenguaje de Apple TV y DAZN. Aquí, en la opción 1, el video se recorta como «cover» con unidades de contenedor (`cqw` y `cqh`), sin JavaScript.
- **Animación ligada al scroll** (CSS `animation-timeline: scroll()`): parallax leve en la opción 1, solo si el navegador lo soporta (`@supports`) y solo con movimiento permitido.
- **Cinta de datos (marquee)**: la de la Premier League. En la opción 4 lleva botón para detenerla (WCAG 2.2.2) y se para al pasar el ratón o al enfocarla. Con «reducir movimiento» queda quieta.
- **Estantes horizontales con scroll-snap**: el patrón de las plataformas de video. En la opción 3, con flechas accesibles y una barra de avance.
- **Bloque de color de marca con paleta acotada** (Inter, The Pudding): en la opción 4, solo brand-600, blanco y brand-100/300.

## Descartado a propósito

Glassmorfismo (StudioMeyer lo limita a navegación y modales), 3D/WebGL (costo sin retorno en un medio de noticias), cursores personalizados (no ayudan en móvil y complican la accesibilidad) y modo oscuro completo (la regla del sitio es azul sobre papel blanco). La opción 1 usa un degradado oscuro solo sobre el video, para que el texto se lea.
