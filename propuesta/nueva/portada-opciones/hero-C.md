# Hero C · Centro de partidos

**Concepto.** En la primera vista el hincha tiene a la vez el video del programa y el próximo partido de Junior con su posición en la tabla: «lo que se dice hoy y lo que se juega».

Wireframe: `html/nueva/opciones/portada-hero-C.html` (cabecera real; verificado sin scroll horizontal a 1440×900 y 375×812).

## Qué ve el visitante (orden)
1. Cabecera azul y menú (sin cambios).
2. **Video del programa** (izquierda, 7/12): autoplay silenciado, botón «Activar sonido» (un clic), etiqueta «Último programa» o «En vivo» (rojo solo en vivo). Debajo, rótulo y titular **fuera** de la imagen.
3. **Tarjeta oscura del partido de Junior** (derecha, 5/12): Pasto vs. Junior, 10:00 p. m., cuenta regresiva, y tres datos calculados con la tabla: 17.º, 16 puntos, a 9 del 8.º.
4. **«También el miércoles 11»**: 4 partidos más de la Fecha 19 con enlace a calendario y tabla.
5. Asomo (~48 px) del siguiente módulo: «Tabla de posiciones».

## Justificación (05-respuestas-cliente)
- Video primero y grande, con autoplay silenciado: P1 «Ver videos» y P2 «1) Videos del programa»; P7 la transmisión se ve dentro de la web.
- Partido y posición de Junior al lado: P2 «3) Resultados y datos» y P3 «Junior sigue siendo el centro».
- Calendario mini + enlace a tabla: P4 «¿Resultados y tabla? Sí».
- Titular fuera de la foto, esquinas rectas, un solo azul, fondo blanco: P13 «Moderna, Cercana»; P12 ESPN/Olé/Futbolred (módulos claros, sin saturar).
- Sin marca de pauta en el hero: P8 son 10 aliados, no uno; viven en el pie.

## Móvil (375×812)
Orden vertical: video 16:9 a sangre, titular, tarjeta compacta del partido (escudos de 48 px, posición/puntos/distancia en una fila). El calendario mini se oculta y queda el asomo de «Tabla de posiciones» (~60 px). Todo cabe sobre la barra inferior.

## Nuevo vs. reutilizado
- **Reutilizado:** cabecera, escenario de video (autoplay y sonido), estilos de escudos, tabla y filas de partido, banner oscuro del sistema.
- **Nuevo:** tarjeta estática de «próximo partido de Junior» con datos derivados, mini calendario del hero y la regla de «próximo partido».

## Esfuerzo
**Bajo-medio.** Recombina componentes; lo nuevo es un filtro de fixtures por equipo y tres cálculos.

## Riesgos y datos que faltan (Datafactory)
- Entrega fixtures de una fecha y tabla de solo 8 equipos + Junior; no hay estadio, canal, resultados pasados, goleadores ni marcador en vivo. La tarjeta no muestra estadio ni canal.
- El cliente respondió que **no** tiene proveedor de datos (P4): sin contrato, el hero pierde la mitad de su razón de ser.
- «Faltan 3 días» y «9 del 8.º» se calculan, no vienen del proveedor.
- Sin partido cercano, la tarjeta queda débil: se necesita regla de reemplazo (último resultado o tabla).
- Datos desactualizados rompen la confianza: exige actualización frecuente.

## Preguntas al cliente
1. ¿Contratan Datafactory u otro proveedor con tabla completa, resultados y, si se puede, marcador en vivo, estadio y canal?
2. ¿Prefieren que el partido de Junior comparta el primer plano con el video, o que el video vaya solo y los datos queden un nivel más abajo?
