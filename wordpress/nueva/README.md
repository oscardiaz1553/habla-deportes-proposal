# Habla Deportes · WordPress (diseño nuevo 2026)

Réplica en Elementor 4 atómico del prototipo `propuesta/html/nueva`. Entorno local: WordPress Studio
(`~/Studio/habla-deportes`, http://localhost:8881). Playbook: skill `wp-elementor-replica`.

## F1 · Decisiones de base
| Tema | Decisión |
|---|---|
| Editor | Elementor 4.3.1 gratuito, editor V4 atómico (sin Pro: cabecera/menú propios con e-flexbox + tema hijo) |
| Tema | Hello Elementor + hijo `hd-child` (este directorio). El hijo antiguo `../hello-elementor-child` es del diseño viejo y no se usa |
| Prefijo | `hd` (clases `hd-*`, atributos `data-hd-*`) |
| Idioma / zona | Español (es_CO), America/Bogota |
| URLs | `/%postname%/`; `blog_public=0` hasta el lanzamiento |
| Breakpoints | Móvil ≤767, Tableta ≤1023, escritorio ≥1024 (igual que `md`/`lg` del prototipo). Sin breakpoints extra |
| Contenido dinámico | CPT del plugin `habla-deportes-core` (video, partido, equipo…) en F6 |

## F2 · Fundaciones (scripts idempotentes en `scripts/`, ejecutar en orden)
1. `01-variables.php`: 26 colores, 2 fuentes y 5 medidas V4 desde `tokens.css`.
2. `02-kit.php`: breakpoints, ancho de contenedor 1280 y espacio entre widgets 0, por meta.
3. `03-clases-base.php`: 36 clases globales (tipografía, color, fondo, contenedor, card, botones). Sincroniza preview.

Ejecutar: `cd ~/Studio/habla-deportes && /Applications/Studio.app/Contents/Resources/bin/studio-cli.sh wp --user=1 eval-file <ruta>`.
Comprobar: `scripts/e4-sondeo-kit.php`, `scripts/e4-dump-clases.php`.

## Trampas encontradas
- `kit-elementor/elementor-4.3.1.zip` lleva rutas con `\`: `wp plugin install` lo rompe; se extrajo con Python.
- Un script de clases debe terminar siempre con `e4-sync-preview.php` (ya lo hace `03-`).

## F3 · Cabecera, pie y páginas
**Decisión (por defecto, hay que confirmarla):** Elementor gratuito no trae Theme Builder (no existen los tipos cabecera/pie), así que la cabecera, el megamenú, la hoja móvil, el buscador y el pie son plantillas PHP del tema hijo (`hd-child/header.php`, `footer.php`). Se regeneran desde el prototipo con `scripts/build-cabecera-pie.py` (HTML, CSS filtrado, JS de cabecera/§7 en vivo/marquesina e imágenes). No se editan a mano. Los menús no se administran en Apariencia > Menús: cambian en el prototipo y se regeneran. Si el cliente quiere editarlos en WP, hace falta Elementor Pro o un menú dinámico (decisión pendiente).

- `scripts/04-paginas.php`: crea las 13 páginas (inicio, junior, seleccion, videos, shorts, video, articulo, en-vivo, temporada-de-humo, datos, contacto, legales, buscar) y fija Inicio como portada. El 404 lo da el tema.
- Medición: todos los elementos de `.site-header` y `.site-footer` contra el prototipo a 1440, 1024, 768 y 375, con animaciones detenidas: 0 diferencias de más de 1 px (excepto los logos de aliados, que el prototipo mide en 0 por carga diferida). Hoja móvil y megamenú (con pointermove+pointerenter) probados.
- Trampas: Hello fija `max-width:1140px` y padding a `.site-header`/`.site-footer` (se anula en `style.css` con `html body:not(#hd)`); un filtro de CSS que parte selectores por coma rompe `:is(a, b)`; dos `<main>` (Hello ya pone el suyo, `#content`).

## F3 (versión final): cabecera y pie como plantillas del Theme Builder (PRO Elements)

- `scripts/05-cabecera.php`: plantilla «Cabecera Habla Deportes» (logo, `mega-menu` de Pro con un contenedor-panel por ítem, buscador). Datos de `scripts/menu-data.json` (`extraer-menu.py`). Estilo: `hd-child/assets/css/tb-cabecera.css`; JS de la cápsula compacta: `assets/js/tb-cabecera.js`.
- `scripts/06-pie.php`: plantilla «Pie Habla Deportes». Columnas, textos y logo en widgets V4; aliados (marquesina) y redes en widgets HTML. Estilo: `assets/css/tb-pie.css`.
- `header.php` y `footer.php` del hijo quedan como respaldo si no hay plantilla.
- Trampas: Pro fija `position:absolute` y colores en el menú, por eso el CSS usa `!important`; el panel debe ser `content_width: fit_to_content` o Pro calcula un ancho de pantalla completa; el pie no puede ser `<footer>` (la ubicación ya lo es).
- Plantilla de prueba #92 queda en borrador sin condiciones (borrar solo con permiso).

## F4: portada (página de inicio #79)

Estructura nativa de Elementor 4 con las clases y el CSS de la maqueta (los colores y espacios se cambian en el CSS del tema, no en el panel).

Orden de ejecución (idempotente):

1. `python3 scripts/build-portada.py [maqueta]`: extrae el fragmento `.hm` de `propuesta/html/nueva/index.html` y genera `scripts/portada-fuente.html`, `scripts/portada-clases.json`, `hd-child/assets/css/portada.css`, `hd-child/assets/js/portada.js` e iconos en `hd-child/assets/img/iconos/`.
2. `scripts/07-clases-portada.php`: crea las clases globales (vacías) para que el editor las reconozca.
3. `scripts/08-portada.php`: convierte el fragmento en el árbol atómico y lo guarda en la página de inicio; copia a `hd-child/assets/img/portada/` las imágenes que quedan dentro de widgets HTML y escribe `portada-ids.css` (estilos en línea).

Trampas resueltas:

- Elementor aplica `.elementor .e-div-block-base{padding:10px}`: todo el CSS de la maqueta se prefija con `html body .elementor`.
- Los selectores `ul/ol/li/figure` de la maqueta se reescriben a `[role=...]` porque en Elementor esos nodos son `div`.
- Los widgets HTML de V3 dentro de un contenedor llevan `display:contents` para no romper grid/flex ni el posicionamiento absoluto.
- Un `<a>` con texto suelto junto a un icono se guarda como widget HTML (el flujo en línea no se puede expresar con widgets atómicos).
- Las clases que crea `main.js` (`rail-bar`, `ho__vid`…) se incluyen aparte (`GEN` en `build-portada.py`).
- `class` se pierde en `attributes` de Elementor: los textos con spans con clase van como widget HTML.

Medición a 1440: las 9 secciones de la portada coinciden con la maqueta (951, 804, 878, 762, 567, 1123, 796, 733, 3038). A 375: coinciden salvo el hero (829 frente a 781).

### Revisión adversarial de la portada (arreglos y pendientes)

Arreglado: h1 oculto «Portada de Habla Deportes» (se inyecta en `build-portada.py`; antes se perdía porque estaba fuera de `.hm`); imagen principal del hero con `loading=eager`, `fetchpriority=high` y su alt real (filtro de salida en `hd-child/functions.php`); rutas de imágenes en widgets HTML guardadas relativas.

Pendiente o heredado:
- Al migrar a producción hay que hacer search-replace de `http://localhost:8881` en `_elementor_data` (quedan enlaces de botones y las rutas de los 16 iconos `e-svg`, que Elementor guarda absolutas).
- 95 widgets HTML (casi todos los encabezados con spans, enlaces con icono y escudos): se editan como HTML, no desde el panel de estilo.
- Abrir la página de inicio en el editor y publicar una vez (la comprobación por CLI del editor falla también en cabecera y pie, no es concluyente).
- Las páginas internas (`/datos/`, `/junior/`…) existen pero están vacías: sus anclas (`#hoy`, `#partidos`) no tienen destino hasta F5.
- Sin medir en navegador: contraste AA, objetivos táctiles de 44 px, hover y foco.

## F5: páginas internas

Mismo pipeline que la portada, con un argumento (el nombre del html de la maqueta; `mercado` se publica como `temporada-de-humo`):

```
for p in junior seleccion videos shorts video articulo en-vivo mercado datos contacto legales buscar; do python3 scripts/build-portada.py $p; done
wp --user=1 eval-file scripts/07-clases-portada.php junior seleccion videos shorts video articulo en-vivo temporada-de-humo datos contacto legales buscar
wp --user=1 eval-file scripts/08-portada.php <slug>      # una vez por página (sin slug: portada)
```

Salidas por página: `scripts/pag-<slug>-fuente.html`, `-clases.json`, `hd-child/assets/css/pag-<slug>.css` y `-ids.css`. El JS de todas las internas es uno solo (`hd-child/assets/js/paginas.js`). `functions.php` los encola por slug y fija `data-page` como en la maqueta.

Medido contra la maqueta (alturas de cada bloque, con iframes) a 1440, 768 y 375 px: las 12 páginas coinciden (diferencia máxima 1 px), y la portada sigue igual. Filtros de Junior y En vivo, pestañas de Datos y abanico de Selección probados.

Trampas nuevas (todas resueltas en `build-portada.py`):
- `.e-con::before/::after` de Elementor (posición absoluta, bloque) rompe los pseudoelementos de la maqueta: se reinician en `[data-hdp]`.
- Hello Elementor pone `label{line-height:1}`, estilos de `table td/th` y no oculta `[hidden]` con `display` de componente: reinicio añadido.
- En la maqueta `ul[role=list]{padding:0}` gana a reglas de una sola clase; aquí las listas son `div[role=list]` y los selectores `ol.x` pasan a `div.x` para conservar la misma especificidad. `dt`/`dd` llevan `role=term/definition`.
- `base.css` aporta clases (layout-split, section…) que solo usan las páginas internas.
- El JS usaba `> li`: ahora `> [role="listitem"]`.
- El CPT `video` tenía `has_archive => 'videos'` y ocupaba la URL de la página Videos: ahora `false`.

Pendiente: página 404 (plantilla del Theme Builder), formularios (contacto, buscar, boletín: F7, hoy son HTML sin envío), contenido dinámico (F6), QA adversarial de las 12 páginas, contraste de texto sobre fotos.

### QA adversarial de las internas (arreglos)

Corregidos: enlaces `datos.html?t=x` (ahora `/datos/?t=x`, el mapeo de rutas admite `?query`), formulario de Buscar (`action` remapeado a `/buscar/`), título y descripción por página (`hd-child/data/seo.json`, tomados de la maqueta; se retiran al instalar Yoast), enlace «Saltar al contenido» y `tabindex=-1` en `main`, imagen principal de Artículo y En vivo con carga prioritaria, alt de adjuntos (`scripts/09-alts-internas.php`).

Pendiente, sin cambios: URLs `localhost:8881` guardadas en `_elementor_data` (usar `wp elementor replace-urls` al migrar, el JSON lleva `\/`), formularios sin envío (F7), Google Fonts con pesos no usados (autoalojar, solo 400 y 500), `paginas.js` duplica un bloque de `cabecera.js` (idempotente), atributos `loading` repetidos en HTML crudo, `--fs-label` de 12 px heredado de la maqueta, comprobar en el editor las reglas `[hidden]`, ajustar `blog_public` al lanzar.

### 404

`python3 scripts/build-portada.py 404`, `07-clases-portada.php 404` y `08-portada.php 404`: crea la plantilla del Theme Builder «404 Habla Deportes» (#749, tipo error-404, condición 404) con el contenido de `404.html`. `functions.php` carga `pag-404.css` en `is_404()` y fija `data-page="404"`. Medida igual a la maqueta (531 px a 1440, 651 px a 375); responde 404 por curl. Pendiente: abrirla en el editor.

## F6: contenido dinámico

`hd-child/inc/dinamico.php` define `[hd_bloque b="nombre"]`: cada bloque devuelve el marcado de la maqueta con datos de WordPress. `08-portada.php` sustituye el elemento correspondiente (mapa `$DINAMICO`) por un widget Shortcode. El contenido se edita en WordPress; el diseño de las tarjetas, en el código.

| Fuente | Dónde sale |
|---|---|
| CPT `video` (importador de YouTube) | carril de shorts (portada y Videos), programa destacado y carril (Videos), rejilla (Shorts), /video/ y la ficha de cada video (plantilla «Ficha de video») |
| Entradas | noticias de portada, Junior y Selección; las tres secciones de tema; plantilla «Noticia» con más leídas y relacionadas |
| CPT `partido` (ahora con goles) | tira de marcadores, próximo partido de Junior y marcador del último |

```
wp --user=1 eval-file scripts/10-noticias-demo.php   # 25 noticias de ejemplo (_hd_demo)
wp --user=1 eval-file scripts/11-partidos-demo.php   # 10 resultados de ejemplo (_hd_demo)
wp --user=1 eval-file scripts/08-portada.php video plantilla
wp --user=1 eval-file scripts/08-portada.php articulo plantilla
```

Antes de lanzar: borrar lo marcado `_hd_demo` y los tres partidos de ejemplo del plugin.

Siguen fijos (de la maqueta): portada de destacados, tablas y Centro de datos, Temporada de humo, parrilla de En vivo, «El show de las mañanas», texto y cifras del partido de Junior, lista de partidos del lateral de la noticia, resultados de Buscar. «Lo más leído» muestra las últimas noticias (no hay contador de visitas).

## F7: formularios y búsqueda

`hd-child/inc/formularios.php`. Contacto y En vivo validan en el servidor, guardan cada mensaje en el menú «Mensajes» (solo administradores) y avisan por correo a la dirección de administración (filtro `hd_correo_mensajes`). Protección: nonce, campo trampa y máximo 5 envíos cada 10 minutos por visitante. Funcionan sin JavaScript. Buscar consulta noticias y videos; `/?s=` redirige a `/buscar/?q=`.

Probado en seco (correo interceptado). Pendiente al migrar: SMTP con remitente del dominio, prueba de entrega real, decidir el buzón de destino y cuánto tiempo se conservan los mensajes (política de datos en Legales). Con caché de página, el nonce puede caducar: excluir Contacto y En vivo.

## SEO y rendimiento

`hd-child/inc/seo.php`: descripción en noticias y videos, Open Graph, datos estructurados (Organization en portada, NewsArticle, VideoObject), imagen para compartir `data/compartir.jpg`. Fuentes solo 400 y 500 y sin las cuatro familias que añadía Elementor; sin emojis de WordPress. Portada en local: unos 500 KB en 55 peticiones tras el recorte (incluye caché del navegador; no es una medida de PageSpeed).

Las fuentes se sirven desde el tema (`hd-child/assets/fonts/`, licencia SIL OFL, descargadas de Google Fonts): Archivo e Inter, latino y latino extendido.

Pendiente: PageSpeed real en el hosting, caché y minificado allí, y al lanzar `blog_public=1` (activa `wp-sitemap.xml`, que hoy da 404 a propósito).
