# Cartel C · ronda 3: C-a (más capas) y C-b (más limpio)

Las dos salen de `cartel-C2.html` y siguen las reglas de la ronda: fondo blanco puro, ninguna trama, sin bloques de azul marino, escala brand-* más un solo acento (el sol `#F2C14E` en la pegatina «vuelve al aire»), el video sbECwF3dEaI en autoplay silenciado con la perilla de sonido, el rojo solo al aire (la aguja del dial y la pegatina), contraste AA y una sola h1. Los estados se ven con `?envivo=si` y `?envivo=no`.

## C-a · «un poquito más cargada»: `html/nueva/opciones/cartel-C-a.html`
Tiene más capas de radio, pero cada una en su sitio:
- **Sello giratorio:** un sello redondo en la esquina del video («HABLA DEPORTES · BARRANQUILLA · L–V», con «10–12 a. m.» al centro). Gira solo al aire o con el sonido encendido. Con «reducir movimiento» se queda quieto.
- **Boleta del partido**, en lugar de la bajada: «Previa al aire · 11:00 a. m.», **Pasto** vs. **[escudo original de Junior] Junior**, y debajo «Mié 11 nov · 10:00 p. m. · Junior 17.º, 16 pts» (datos de `data-datafactory.json`). El escudo va sin recolorear ni recortar, a 32 px de alto con su proporción y con aire alrededor.
- Conserva todo lo de C2: ondas, rayos, la firma sonora, el dial con sus 4 tramos y el hueco de «Publicidad».
- En móvil quité «De lunes a viernes…» y el rótulo «El programa de hoy», y la firma sonora baja a 20 px para que todo quepa.

## C-b · «un poquito más limpia»: `html/nueva/opciones/cartel-C-b.html`
Tiene una sola idea: el video que suena, con titular y dial discreto.
- Quité los rayos, la firma sonora, la bajada, los tramos del dial, la pauta y las marcas de la perilla.
- Dejé solo 6 anillos finos de 1,5 px que se desvanecen.
- El dial solo muestra 10:00, 11:00, 12:00 y la aguja.
- El titular es un poco más pequeño, la sombra de la pegatina desaparece y hay más aire arriba y entre bloques.
- Jerarquía: titular de afiche → video → titular del episodio y botón → dial.

## Qué cambió respecto a C2
- C2 sumaba la firma sonora y las ondas.
- C-a añade el sello y la boleta del partido con escudo real.
- C-b recorta todo hasta quedar en video, titular y dial.
- En ambas, la perilla ya no sobresale en móvil (margen lateral de 20 px).

## Escudos y logos
Solo uso el original `escudo-junior.webp` en la boleta de C-a. El logo de Habla es el `logo-habla-blanco.webp` de la cabecera real, sin tocar. **Pendiente del cliente: el escudo oficial de Deportivo Pasto.** No está en el repositorio, así que «Pasto» va solo en texto y no lo dibujé ni lo inventé.

## Verificación (navegador)
| | 1440×900 | 375×812 |
|---|---|---|
| C-a | Asomo desde 819 px | Dial hasta 732 px (barra inferior en 747) |
| C-b | Contenido hasta 728 px, más aire | Dial hasta 680 px |

En los dos tamaños no hay scroll horizontal, el margen lateral mínimo del contenido es de 16 px y no hay errores de consola.

## Recomendación
**C-b como base, con la boleta del partido de C-a.** Responde a «más limpia» y a «moderna, cercana» (P13): una sola pieza manda, el video, y el dial cuenta la radio sin ruido. La boleta con el escudo real añade el dato que el cliente pidió en tercer lugar (P2, resultados y datos) sin cargar la vista. El sello y los rayos de C-a quedan para la página En vivo.
