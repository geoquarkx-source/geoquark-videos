# Crítica — ¿Y si hoy cayera el asteroide de los dinosaurios?

## Vuelta 0 (modelo 3D, vista previa con tools/3d/preview_scene.js)
- La roca no se veía (venía de frente, estela tapada) → trayectoria lateral, roca más grande y cámara que la sigue (param `track`).
- Destello del impacto quemaba todo y los efectos aditivos se veían GRISES: el OutlineEffect les dibujaba contorno (userData.noOutline no lo lee nadie). Arreglo: material.userData.outlineParameters = {visible:false} en todo lo aditivo + DoubleSide. Anotado en aprendizajes.
- Domo de polvo era una pared marrón → hongo hecho con bolitas toon (se lee como nube).
- Hera no entraba en cuadro (Dimorphos gira) → cámara y sonda en el marco radial/tangencial de Dimorphos (param `follow`).

## Vuelta 1 (hoja de cuadros con 2D + 3D)
- Gancho 8: bola de fuego cruzando el cielo con el dinosaurio mirando, pregunta arriba, "10 km de roca" pegado a la roca, Everest vs roca, velocímetro 20 km/s; impacto con destello + temblor. Fallas: la etiqueta "10 km de roca" quedaba debajo de la tarjeta del Everest; "¡BOOM!" tapado por el anillo de transición.
- Legibilidad 7: en DART las etiquetas "nave DART" y "Didymos" se encimaban con el título; en YR4 "2024 YR4"/"Tierra"/"2032" se pisaban con "Sol".
- Movimiento/efectos 8 · Variedad 9 (3D playa, globo → mapa, hongo 3D + contador, diagrama de órbitas + medidor, espacio 3D, polaroids, cierre).
- Ilustrativo 9: cada dato con su imagen (Everest, velocímetro, cráter con regla, grilla de bombas, especies tachadas, órbitas, medidor 3,1 %→0, órbita roja→turquesa).
- Exactitud 9: todo con fuente (fuentes/asteroide.md). "¿choque en 2032?" con signos de apertura.
Arreglos: etiqueta de la roca abajo a la izquierda y velocímetro más abajo; BOOM antes y más arriba; callouts de DART y Didymos reubicados (DART solo cuando está en cuadro); diagrama YR4 más chico y etiquetas separadas.

## Vuelta 2
- Gancho 8 · Legibilidad 8 · Movimiento 8 · Variedad 9 · Ilustrativo 9 · Exactitud 9. Sonido 8: voz arriba, música cinematic→trap→cinematic→lofi (seed 171), riser/boom/pops/dings en cada golpe; mean -16,7 dB, max -0,5 dB.
