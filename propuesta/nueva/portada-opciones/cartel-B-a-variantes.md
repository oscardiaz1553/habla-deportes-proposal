# Cartel B-a · 4 variantes (ronda 5)

Parten de `cartel-B-a.html` (collage cargado, fondo blanco, sin puntos, escudos originales). Misma cabecera, mismo texto y misma boleta; cambia solo cómo se organiza el collage.

| | Archivo | Idea | Piezas |
|---|---|---|---|
| B-a1 | `cartel-B-a1.html` | La misma carga, con orden | Video, presentador, sol, pegatina, nota «Hoy en la mesa», logo y cinta de escaleta, en dos filas alineadas y con giros de ±1°. Sin sello, hinchada, banda ni aro. |
| B-a2 | `cartel-B-a2.html` | Notas de la mesa | Tres notas pegadas bajo el video con los temas del día (Junior, Selección, Liga) y escudos originales. Logo y presentador arriba. |
| B-a3 | `cartel-B-a3.html` | La cinta manda | Video de 650 px y la escaleta del día como cinta ancha al pie, con hora y tema en grande. En móvil la cinta se desliza de lado. |
| B-a4 | `cartel-B-a4.html` | Álbum de pegatinas | Seis escudos originales (Junior, Colombia, Nacional, Millonarios, Medellín, Tolima) como pegatinas troqueladas, más el sello «Hecho en Barranquilla». En móvil quedan como fila de 6. |

## Verificación (1440×900 y 375×812)
- Cabe en la primera vista; sin scroll horizontal; el video mide 343 px de ancho en móvil.
- Boleta en móvil: termina en 677 px (a1, a2), 729 px (a3) y 737 px (a4); la barra inferior empieza en 747 px. A4 queda justo.
- Se corrigió un desborde de A3 en móvil: la cinta ensanchaba la columna del collage (faltaba `min-width: 0`).

## Pendientes
- Los escudos del A4 son decoración: hay que decidir si representan los equipos de la fecha, y entonces deben venir de Datafactory, o si se quitan.
- Las notas del A2 son textos de ejemplo.
- Sigue faltando el escudo oficial del Pasto y la hora del partido por confirmar.
