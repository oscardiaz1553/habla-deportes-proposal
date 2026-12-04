# Cartel B-c y B-d · Dos collages limpios sobre blanco

Wireframes: `html/nueva/opciones/cartel-B-c.html` y `cartel-B-d.html`. Las dos parten de la vía B («Collage de recortes»), con fondo blanco puro, sin puntos ni tramas y con la cabecera real. Usan el mismo reproductor de la portada (main.js §8): autoplay silenciado, «Activar sonido» a un clic, y póster con play si está activado «reducir movimiento» o no hay JS.

## Qué distingue a cada una
| | **B-c · Un recorte, una forma** | **B-d · Tablero de tres piezas** |
|---|---|---|
| Composición | Asimétrica y editorial. A la izquierda, un arco alto con el presentador (4 col.). A la derecha, el titular y el video, que monta 30 px sobre el arco. | Ortogonal. El titular ocupa todo el ancho arriba (8 col.) y la bajada con el CTA va al lado (4 col.). Debajo, tres piezas alineadas a la retícula: video (7), retrato (3) y boleta vertical (2). |
| La única forma | Un sol `#294D6E` detrás del arco | Una franja `#D8E3ED` a sangre que hace de riel del tablero |
| Foto | Duotono plano de marca (`#0F2133` → `#D8E3ED`) | Color natural, documental |
| Giros | Solo el video (−1°) | Video recto. Retrato +1,5° y boleta −1,5° |
| Partido | Una línea bajo el recorte, con el escudo de Junior | Boleta vertical troquelada, con el escudo de Junior |
| Móvil | Titular → video → ficha (arco pequeño y quién conduce) → CTA → partido. Termina en 674 px. | Titular → video → CTA → retrato y boleta lado a lado. Termina en 716 px (la barra inferior empieza en 747). |

Medido en el navegador. A 1440×900 todo cabe antes de 830 px y asoma el bloque siguiente. A 375×812 no hay scroll horizontal y hay ≥16 px de margen lateral. Hay una sola h1 y el texto nunca va sobre un rostro.

## 3 reglas de estilo que se desprenden
1. **Pocas piezas y una sola forma.** Como máximo tres objetos pegados por pantalla y una forma plana de la escala brand. El aire blanco es parte del diseño, no un hueco por llenar.
2. **El papel se nota en el borde, no en la textura.** La profundidad viene de un filete `#DCE2E8`, una sombra de contacto y la cinta kraft, que es el único acento cálido porque es material. El rojo queda solo para «En vivo».
3. **Los escudos se usan originales, intactos y con aire.** Nunca se recolorean ni se recortan, y siempre llevan su nombre al lado. Si un club no tiene escudo oficial en el repo, su nombre va solo en texto.

## Riesgos
- **Escudo de Pasto: pendiente del cliente.** No está en el repo. Mientras tanto va solo en texto, lo que deja la boleta desequilibrada (un escudo frente a un nombre). Hay que pedir el oficial.
- **Hora del partido sin confirmar** (Datafactory): sale como «10:00 p. m. (hora por confirmar)».
- **B-c depende de un buen retrato.** El duotono disimula el fondo cargado del estudio, pero un recorte real (sin fondo) mejoraría mucho la pieza.
- **B-d en móvil va justo** (31 px antes de la barra inferior). Un titular de 4 líneas empujaría la boleta bajo el pliegue, así que en WordPress hay que limitar el titular a 70 caracteres.

## Fotos que pediríamos
1. Retrato de Juan Salvador de medio cuerpo, sobre fondo liso o recortado (PNG con transparencia), en vertical y con 2 o 3 gestos (sorpresa, análisis, risa).
2. Una foto horizontal de la mesa completa del programa, para el retrato de B-d en los días con invitado.
3. El escudo oficial del Deportivo Pasto (y en general, el de todos los rivales de la fecha).

## Recomendación: **B-c**
Es la más limpia y la que más se diferencia. Tiene una jerarquía evidente (titular → video → CTA), la marca vive en un solo gesto (el sol azul) y la persona del programa queda en primer plano sin competir con el video. B-d es más informativa y más fácil de llevar a WordPress (tres bloques en una retícula), pero se acerca más a un portal ordenado que a un cartel.
