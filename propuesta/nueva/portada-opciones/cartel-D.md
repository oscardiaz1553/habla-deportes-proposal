# Cartel D · «Cartel de partido · entrada de estadio»

**Concepto:** el partido de la fecha impreso como boleta de estadio, pegada sobre papel hueso junto al programa de hoy. Lo hablamos a las 10 de la mañana y se juega a las 10 de la noche.
Wireframe: `html/nueva/opciones/cartel-D.html`. Estado de ejemplo: lunes 9 de noviembre, 12:40 p. m., con el programa ya emitido.

## Qué ve el visitante y en qué orden
- **Escritorio (1440×900):** cabecera real (112 px) → **boleta** (7/12, ladeada −0,8°) → **el programa de hoy** (5/12) → asomo de «Los programas de la semana» (≈100 px).
  - **La boleta:** sello «Liga BetPlay 2026-II» y numeración, **Pasto vs. Junior** con escudos grandes en bloques (es el h2), **«Miércoles 11 nov · 10:00 p. m.»** con la hora gigante, **la raya**: 20 casillas con los 8 que clasifican en azul y Junior marcado en el 17.º, más la pegatina «A 9 puntos del 8.º». Al lado va el talón troquelado, con el sello «Fecha 19», el código de barras y el enlace «Previa y datos».
  - **El programa de hoy:** el video arranca solo y en silencio, con «Activar sonido» visible. Lleva la pegatina «Al aire 10:00 a. m.» y dos tiras de cinta. Debajo van el titular del programa en mayúsculas de afiche y el botón «Ver el programa completo».
- **Móvil (375×812):** primero el video, a sangre (manda el video). Debajo, el titular en 2 líneas y la boleta compacta: duelo en una fila, hora de 56 px, la raya y el talón como franja inferior tras el troquel. Todo cabe entre la cabecera y la barra inferior: el hero termina en el px 697 y la barra empieza en el 747. No hay scroll horizontal (verificado).

## Paleta (solo marca + papel)
| Uso | Hex | Por qué |
|---|---|---|
| Papel del hero | `#F5F1E8` hueso | Es el «cartel pegado» sin pintar la página de azul. Sobre él, la tinta da 16,4:1 y el brand-600 7,9:1 |
| Boleta | `#FFFFFF` | Papel de imprenta |
| Tinta | `#111C27` (gray-900) | Texto, sellos y filete |
| Bloque y hora | `#294D6E` (brand-600, azul del logo) | El bloque de Pasto, la hora gigante, los 8 que clasifican y la trama de imprenta |
| Bloque Junior y trama | `#D8E3ED` / `#9FBAD3` (brand-100/300) | Fondo del escudo y puntos, siempre sin texto encima |
| Dúo-tono del póster | `#183148` → `#F5F1E8` | Las sombras en brand-800 y las luces en hueso |
| **Acento cálido único** | `#F0B429` sol | Va en **solo dos sitios**: la cinta y la pegatina del dato (tinta encima, 9,6:1). Es el sol de Barranquilla, el amarillo de un afiche de barrio. Nunca en botones, enlaces ni texto |
| En vivo | `#D42318` | Solo cuando algo está en vivo: la pegatina o el minuto |

## Tipografía y 5 reglas de composición
Archivo 900 en mayúsculas, apretada (−0,03 em), con eje de ancho: 72 en la hora y 80–92 en los titulares. Inter en el texto, la meta y los botones. **Ojo:** `tokens.css` solo carga Archivo hasta 800, así que habría que añadir el 900.
1. **Una pieza impresa por bloque:** cada módulo es un objeto de papel (boleta, recorte, pegatina), no una tarjeta con sombra. Para la profundidad se usa una trama de puntos desplazada, no un `box-shadow`.
2. **El dato se grita y la frase se susurra:** cifras y nombres en Archivo 900 gigante; el contexto en Inter de 14–16 px al lado.
3. **Lo ladeado es lo pegado:** solo las pegatinas y los sellos se giran (±3–8°) y la boleta apenas (−0,8°). El texto corrido y los videos van siempre rectos.
4. **Nada de texto sobre rostros:** las pegatinas van en las esquinas, y el dúo-tono y la trama son solo imagen.
5. **El azul entra en bloques, nunca en fondos:** la página es hueso o blanca, y el azul de marca solo aparece en bloques de equipo, en cifras y en la trama.

## Estados
- **Partido en vivo:** la hora se cambia por el marcador gigante (por ejemplo, «1–0»), la pegatina dice «En vivo 67'» en rojo y el sello del talón pasa a «En juego». El enlace lleva al partido.
- **Programa al aire (L–V, 10:00–12:00):** con `data-aire="si"`, `main.js` carga la transmisión del canal y la pegatina se vuelve roja con «En vivo».
- **Sin partido próximo:** la boleta muestra el último resultado como **«boleta usada»**: el talón aparece arrancado, con el sello «Jugado» y el marcador. Si tampoco hay resultado, queda la raya con la tabla y el texto «Próxima fecha por confirmar».
- **Reducir movimiento, ahorro de datos o sin JS:** no se carga el iframe y queda el póster en dúo-tono con trama y botón de play. Sin animaciones propias.

## Esfuerzo
Medio, unas 2–3 jornadas en WordPress. La boleta es un bloque de plantilla que se llena con el JSON de datos (partido, fecha, posición y puntos del 8.º), y el escenario de video ya existe. Lo que más cuesta es la máscara del troquel y los tres estados.

## Riesgos
- **Hora:** Datafactory marca «10:00 p. m.» en *todos* los partidos de la fecha, lo que parece un valor por defecto. Hay que confirmarla antes de imprimirla gigante.
- **Pasto no tiene escudo** en el banco, así que se resolvió con un **monograma de marca**: una «P» en la cursiva del logo, blanca sobre azul. Si llega el escudo oficial, entra en su bloque igual que el de Junior.
- No se muestran estadio ni canal porque la fuente no los trae.
- Rompe dos reglas de `01-sistema-de-diseno.md` («sin dúo-tono azul» y «página siempre blanca»). Es a propósito, porque así lo pide la dirección Cartel, pero solo en el hero.
- La foto del programa es una sola (js-2), y cuando el video reproduce, el dúo-tono queda oculto.

## Qué preferencia del cliente atiende (`05-respuestas-cliente.md`)
- **P1 y P2:** en móvil, el video del programa va primero y arranca solo.
- **P2.3 y P4:** resultados y tabla, contados como afiche y no como tabla.
- **P7:** la transmisión se ve dentro de la web.
- **P13:** «moderna, cercana», con el tono de barrio y la cinta.
- **P12:** los titulares van fuera de la foto, como en ESPN y Olé.

## Pregunta al dueño
¿La boleta debe seguir **siempre a Junior** (su próximo partido, aunque el más importante de la fecha sea otro) o puede pasar a **la Selección** cuando haya Eliminatorias?
