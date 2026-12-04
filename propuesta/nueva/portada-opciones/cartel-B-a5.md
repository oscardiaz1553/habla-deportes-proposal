# Cartel B-a5: collage limpio

Archivo: `propuesta/html/nueva/opciones/cartel-B-a5.html` (parte de B-a4, que no se tocó).

## Qué cambió y por qué
- **Tres piezas pegadas, no nueve.** Quedan el video (foto pegada con dos cintas), la boleta del partido y la tira de escudos. Salen el sello «BQ», el logo pegado (ya está en la cabecera), la pegatina «Al aire» y el CSS que sobraba (formas, escaleta, duotonos, recortes).
- **Retícula 5 + 7 en dos filas.** Fila 1: texto y video, con los bordes de arriba alineados. Fila 2: boleta y escudos centrados en la misma línea. Nada flota con `position:absolute`.
- **Jerarquía:** titular, luego video, luego partido. La boleta baja a la fila de abajo y deja de competir con el botón.
- **Escudos con sentido:** ahora son enlaces («Más equipos»: Selección, Nacional, Millonarios, América, Medellín, Tolima), con el escudo original, nombre accesible y foco visible. Junior no se repite ahí porque ya está en el titular, la boleta y el menú.
- **Sin textos repetidos:** «El show de las mañanas» sale una sola vez, en la etiqueta sin «L–V». El horario pasa al pie del video: «En vivo de lunes a viernes, 10:00 a. m.».
- **Móvil:** el orden es video, etiqueta, antetítulo, titular, botón y boleta. La posición del equipo baja a su propia línea, así ningún «·» queda colgando. Sin bajada, enlace a YouTube ni escudos.

## Verificación
- 1440×900: una sola h1, sin scroll horizontal, se asoma el módulo siguiente (desde 802 px).
- 375×812: la boleta termina en 713 px, por encima de la barra inferior (747 px). Sin scroll horizontal.
- No hay guiones largos en el texto visible. Contraste: gray-600 y gray-700 sobre blanco (≥ 6,5:1) y blanco sobre brand-600 (8,8:1).

## Pendientes
- Escudo original de Pasto, que el cliente aún no ha enviado.
- Enlaces reales de las páginas de cada equipo (hoy van al buscador).
- No se ha aplicado a la portada real.
