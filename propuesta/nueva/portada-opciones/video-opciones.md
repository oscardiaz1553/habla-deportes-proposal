# Video de la portada: cuatro opciones (wireframes)

Sustituyen la foto polaroid pegada (marco blanco, giro, cintas, sombra). Solo cambia el contenedor del video y su pie; el resto del hero (etiqueta, titular, bajada, botón, tira de partidos) queda igual. Los hooks `data-hero-*` y las clases `hero-stage__*` de main.js §8 se conservan: autoplay silenciado, «Activar sonido» y pausa funcionan en las cuatro.

Páginas: `html/nueva/opciones/video-1.html` a `video-4.html`. Vista al aire: añadir `?envivo=si`.
Se regeneran desde el Home construido con `python3 propuesta/nueva/portada-opciones/gen_video_opciones.py`.

| | Idea | Qué se ve | Tira de partidos termina en (1440x900 / 375x812) |
|---|---|---|---|
| 1 · Limpio | El video tal cual | Video recto a todo el ancho de la columna, esquinas de 4 px, sin marco ni giro. Pie de una línea: fecha y duración a la izquierda, horario del programa a la derecha (en móvil solo la fecha). | 810 / 718 |
| 2 · Pantalla de estudio | Monitor de control | Bisel azul de marca (#294D6E) de 4 px con barra de estado arriba: «Último programa», fecha y duración, horario. Al aire, la etiqueta pasa a píldora roja con punto que late y el horario se oculta. | 810 / 727 |
| 3 · Sangrado con rótulo | Rótulo de TV | El video sale hasta el borde derecho de la ventana. Un rótulo azul sólido cuelga del borde inferior izquierdo (pisa solo 16 px del video, sin tapar rostros ni los gráficos propios del video). En móvil, video de borde a borde con la banda debajo. | 810 / 745 |
| 4 · Mesa de edición | Lo que sigue | Video grande y debajo una fila de tres videos del programa (miniatura con duración y título), con «Más del programa» y la fecha del video actual. En móvil, la fila se desliza de lado. | 819 / 745 |

**Recomendación: opción 2, pantalla de estudio.** Es la única que convierte el estado del programa (último programa o en vivo) en parte del marco, sin adornos, y le da al video una presencia de marca reconocible sin rotaciones ni materiales. Además es la que mejor resuelve la altura en móvil después de la 1.

Reglas cumplidas: fondo blanco, solo escala brand-*, rojo solo para «En vivo», textos nuevos en Inter 400/500 sin mayúsculas sostenidas, sin guiones largos, enlaces de la opción 4 de 44 px o más con foco visible, sin scroll horizontal.

Pendientes
- Opción 4: los tres videos son de ejemplo (títulos y duraciones inventados); en producción saldrían de la lista de reproducción del programa. En móvil se oculta la fecha del video actual para que la tira quepa.
- Opción 3: el sangrado usa `100vw`; con barras de desplazamiento visibles (Windows) el `overflow: hidden` del hero evita el scroll horizontal, pero conviene revisarlo ahí.
- Al pasar la elegida al Home real hay que llevar el CSS a `pages.css` (sección «Portada · M1 hero») y el marcado a `nueva-src/paginas/index.html`, y retirar `.pin`, `.tape` y `.pin__cap`.
