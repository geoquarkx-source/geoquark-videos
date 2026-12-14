# Crítica — "The Line: qué pasó con la ciudad espejo" (largo 15/12/2026)

## Vuelta 0: cuadros fijos de las escenas 2D (antes del render)
Problemas encontrados y arreglados antes de renderizar:
- Globo: las etiquetas "NEOM" y "Riad" se encimaban → queda solo Riad (NEOM aparece en el mapa siguiente).
- Mapas de NEOM, Sindalah y zona Huwaitat con zoom excesivo (el mapa base de baja resolución se veía tosco) → zoom más abierto.
- Siluetas de alturas: los nombres tocaban los subtítulos → base más alta.
- Barras: la cifra larga se cortaba en el borde derecho ("US$ 8,8 bil…", "US$ 64.000 M") → si no entra, va adentro de la barra.
- Costo: los dos contadores quedaban pegados en una línea → apilados, y el segundo entra cuando se nombra.
- Línea vs. círculo: el contador "2,9 km" pisaba la leyenda del círculo → movido arriba.
- Cita del coronel: era un resumen presentado como cita → ahora es la frase que reportó la BBC, atribuida como "la orden que, según él, recibió", con la aclaración de que la BBC no pudo verificarla.
- Escenas de contador quietas (CO₂, "a pie") → humo que sube y un caminante que recorre 170 km.
- Columnas de texto chicas → letra 30 → 34.

## Vuelta 1: video final codificado (cuadros de cada toma 3D + todas las escenas)
| Criterio | Nota | Comentario |
|---|---|---|
| Gancho | 8 | Cold open 3D junto al muro espejado + "Imaginá un espejo de 170 km" desde el segundo 0; a los 27 s el contraste "hoy está frenada" con sello. |
| Retención (ritmo y reenganches) | 8 | 13 capítulos, reenganches cada 1–2 min (dinosaurios robot, pizza, Ormuz, "ciudad para servidores"), intriga abierta al inicio que se cierra en el cap. 10. |
| Legibilidad | 8 | Subtítulos grandes con banda inferior; tarjetas y títulos claros. Algunos textos de tarjetas chicos pero legibles en 1080p. |
| Movimiento / efectos | 7 | Bien en 2D; tres tomas 3D fallaban (ver abajo). |
| 3D | 5 | **Corte interior**: el reflejo tapaba el hueco y no se veía el interior. **Hidden Marina**: la cámara miraba para otro lado (solo arena). **La línea que se encoge**: la línea salía de cuadro (solo arena). El resto (vuelo, órbita, obra abandonada, atardecer, puerto, hidrógeno, centro de datos, petrolero) bien. |
| Variedad | 9 | 20 tipos de escena distintos, 7 modelos 3D, transición distinta por capítulo. |
| Ilustrativo | 8 | Cada dato con su imagen (mapas, barras, siluetas, densidad, pizza, electrólisis). |
| Sonido | 8 | Voz media −17,4 dB / pico −0,4 dB; música −15 dB bajo la voz, una sección por capítulo; boom + riser en cada capítulo, ding en los sellos. |
| Exactitud | 9 | Todo con fuente en fuentes/the-line.md; lo no confirmado se atribuye ("según Semafor", "según el FT", "la BBC no pudo verificarlo"). |
| Originalidad del estilo | 8 | Identidad "Espejo y arena" nueva (paleta, títulos Anton sobre la línea, tarjetas de vidrio). |

Los 3 más bajos: 3D (5), movimiento (7) y legibilidad (8). Arreglos:
1. theline.js: en el corte se ocultan todos los reflejos del lado de la cámara → se ve el interior en capas.
2. Hidden Marina: cámara nueva que se acerca al tramo de 2,5 km mientras se levanta.
3. Repliegue: cámara alta desde la costa; la línea se ve llegar al horizonte y se retrae hasta 2,4 km, con contador que baja de 170 a 2,4 y sello "PRIMERA FASE: 2,4 km".
Re-render de las 13 tomas de The Line y de las 40 escenas que las tocan.

## Vuelta 2: video re-renderizado (cuadros de las tomas corregidas + tiras de 8 cuadros en cada una de las 12 transiciones)
- Corte interior: se ven las capas (viviendas, terrazas, escuelas) con etiquetas. OK.
- Hidden Marina: el tramo de 2,5 km entra en cuadro y la cámara se acerca. OK.
- Repliegue: la línea llega al horizonte y se retrae hacia la costa; contador 170 → 2,4 km + sello "PRIMERA FASE: 2,4 km". OK (la toma que mejor explica el capítulo).
- "¿Ciudad para servidores?": ahora sobre el interior de la ciudad. OK.
- Transiciones: espejo, persianas, iris, escaneo, cortes, glitch, arena, zoom… cada una dura ~0,9 s, sin cuadros negros ni saltos; el título de capítulo entra limpio después.
- Codificación: con el tope de 95 MB para 20 min quedan ~500 kbps; a 1080p se veían bloques en el pasillo de servidores → entrega en 720p con dos pasadas (preset slow), mismo tamaño y mucha mejor imagen.

| Criterio | V1 | V2 |
|---|---|---|
| Gancho | 8 | 8 |
| Retención | 8 | 8 |
| Legibilidad | 8 | 8 |
| Movimiento / efectos | 7 | 8 |
| 3D | 5 | 8 |
| Variedad | 9 | 9 |
| Ilustrativo | 8 | 9 |
| Sonido | 8 | 8 |
| Exactitud | 9 | 9 |
| Originalidad del estilo | 8 | 8 |
Todo en 8 o más → listo.
