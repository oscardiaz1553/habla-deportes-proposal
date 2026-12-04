# Cartel B · variantes B-a (más cargada) y B-b (más limpia) · ronda 3

Wireframes: `html/nueva/opciones/cartel-B-a.html` y `cartel-B-b.html`. Las dos parten de `cartel-B2.html`, que no se tocó.

## Lo que comparten (cambios respecto a B2)
- La cabecera es la real.
- El fondo es blanco puro, sin puntos, tramas ni halftone. El duotono es plano y no hay bloques de azul marino.
- El video del programa (sbECwF3dEaI) es una foto pegada que arranca sola y en silencio, con «Activar sonido» a un clic. Es el reproductor de la portada (main.js §8).
- El rojo aparece solo en vivo, todo cumple AA y hay una sola h1.
- **Nuevo: escudo original de Junior en la boleta del partido** (`escudo-junior.webp`). No está recoloreado ni recortado, conserva su proporción (36 px de ancho) y tiene aire alrededor.
- Los datos salen de `data-datafactory.json`: Pasto vs. Junior, mié 11 nov, 10:00 p. m., fecha 19; Junior 17.º con 16 pts.
- **Pasto va solo en texto.** No hay escudo oficial en el repo y no se dibujó uno. Queda pendiente pedirlo al cliente.

## B-a · «un poquito más cargada»
Es B2 con más capas, pero cada pieza sigue anclada a la retícula de 12 columnas.
- **Logo original de Habla** (`html/assets/img/LogoHablaDeportes.webp`, el azul) pegado como etiqueta de papel con cinta, girado 4°, sin deformar.
- **Nota «Hoy en la mesa»** con los escudos originales de Junior y de la Federación Colombiana, para anunciar los temas del día.
- Más cinta adhesiva sobre el recorte del presentador y sobre la tira de la hinchada.
- Se mantienen el sello «Hecho en Barranquilla», la tira rasgada de la hinchada, las formas planas y la **cinta de la escaleta**.
- Son 9 piezas de collage en escritorio. En móvil queda como B2, más el escudo en la boleta.

## B-b · «un poquito más limpia»
- **Solo dos recortes grandes:** el video, más grande (640 px y girado −1°), y el retrato de Juan Salvador en círculo (250 px).
- Una sola forma plana: el sol azul `#294D6E`, detrás del video.
- Una pegatina: «AL AIRE 10:00 a. m.».
- Se quitan el sello, el aro, la banda, la media luna, la tira de la hinchada, la cinta de la escaleta y la etiqueta del programa.
- La boleta va recta.
- El texto baja 64 px, para que el titular tenga aire y una jerarquía clara: titular, video y después el dato del partido.
- En móvil queda el video pegado, el titular, el botón y la boleta con escudo. El contenido llega hasta los 677 px.

## Verificación
| | 1440×900 | 375×812 |
|---|---|---|
| B-a | cabe; el asomo empieza en 804 px; sin scroll horizontal | cabe; contenido hasta 680 px; sin scroll horizontal |
| B-b | cabe; el asomo empieza en 804 px; sin scroll horizontal | cabe; contenido hasta 677 px; sin scroll horizontal |

## Recomendación: **B-b**
- Responde al pedido del dueño («más limpia») y a lo que pidió el cliente: una web moderna y cercana (P13), con los videos del programa primero (P2). El video gana tamaño y protagonismo.
- Es la más fácil de sostener a diario por Kathia y Sergio: solo cambian el video y el titular.
- De B-a conviene llevar **dos detalles al resto de la página**, no al hero: la cinta de la escaleta (al módulo del programa) y la nota «Hoy en la mesa» con escudos (al bloque de temas).

## Pendientes del cliente
- Escudo oficial del Deportivo Pasto (y de cualquier rival que aparezca en la boleta).
- Retratos de Juan Salvador y fotos de la hinchada sobre fondo limpio, para los recortes.
- Escaleta típica del programa.
