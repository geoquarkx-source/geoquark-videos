# Aprendizajes (actualizar en cada corrida con las estadísticas de Windsor)

## 2026-12-13 — primeros datos (Instagram, cuenta nueva, 0 seguidores)
- Túnel (40 s): alcance 80, 6 likes, tiempo medio de visualización ~9 s (≈23 % del video).
- Luna y Satélites, publicados ~1 h después y uno detrás del otro: alcance casi 0. → **No publicar varios reels juntos**; espaciar al menos 3–4 h, idealmente uno por día.
- La gente mira ~9–10 s: el gancho de los primeros 3 s es lo más importante. Probar reels más cortos (25–35 s) y poner el dato más fuerte al principio.

## Para medir en cada corrida
- Instagram: `media_reach`, `media_reel_avg_watch_time`, likes, comentarios, guardados, compartidos (`get_data` con `last_7dT`).
- Facebook (`facebook_organic`) y YouTube: vistas y retención de cada video.
- Anotar qué tema, duración y gancho tuvo cada video, y qué funcionó mejor.

## 2026-12-13 17:45 — alcance y tiempo medio (IG, caché)
- Túnel (40 s): alcance 651, 17,7 s de media → el mejor por lejos. Formato "¿Qué pasaría si...?" + dato físico extremo.
- Ormuz (geopolítica, actualidad): alcance 144, 16,6 s → buena retención para geopolítica.
- Satélites: 116, 14,3 s. Luna desaparece: 126, 10,5 s.
- Tierra deja de girar: recién publicado (sin datos todavía).
- Conclusión: el "¿qué pasaría si...?" con un número fuerte en el gancho y la geopolítica de actualidad retienen 15–18 s; seguir alternando ambos.

## 2026-12-13 ~17:30 — comparación de los 4 primeros reels (Instagram)
| Reel | Alcance | Vistas | Likes | Tiempo medio |
|---|---|---|---|---|
| Túnel (¿qué pasaría si...?) | 635 | 747 | 14 | 17,7 s |
| Ormuz (geopolítica) | 133 | 150 | 2 | 17,6 s |
| Luna (¿qué pasaría si...?) | 124 | 137 | 3 | 10,6 s |
| Satélites (ciencia) | 116 | 138 | 1 | 14,1 s |
- El formato **"¿Qué pasaría si...?" con un dato físico impactante** es el que más alcance trae (Túnel ×5 los demás).
- La **geopolítica retiene muy bien** (Ormuz igual que Túnel en tiempo medio).
- Luna retuvo poco: el gancho tardó en llegar al dato fuerte. → poner el número fuerte en los primeros 3 s, en pantalla y en la voz.
- Aplicado en los reels nuevos (Tierra, Cables, Taiwán, Agujero negro): título-pregunta desde el segundo 0, número grande animado en la primera frase, pregunta al final para comentarios, mezcla de "¿qué pasaría si?" con geopolítica/tecnología.

## 2026-12-13 23:00 — TOTALES DEL DÍA (informe nocturno n.º 1, base para comparar)
Datos de Windsor (IG desde caché, el plan no permite refrescar; YouTube Analytics todavía sin datos: minutos vistos no disponibles).

**Totales por red**
- Instagram: seguidores 2 · reels 9 · alcance (suma) 1.861 · vistas 2.160 · likes 41 · comentarios 0 · guardados 3 · compartidos 1.
- Facebook: seguidores 0 (según Windsor) · reproducciones de reels 1.587 (Cables, Taiwán y Agujero negro todavía en 0) · reacciones 19.
- YouTube: suscriptores 5 · videos 10 (Satélites en PRIVADO) · vistas totales 1.633 · likes 61 · comentarios 0 · horas de reproducción: sin dato (Analytics tarda 2–3 días).

**Por video (IG alcance/vistas/likes/tiempo medio · FB reproducciones/reacciones · YT vistas/likes)**
| Video | IG alc. | IG vistas | IG likes | IG t. medio | FB repr. | FB reac. | YT vistas | YT likes |
|---|---|---|---|---|---|---|---|---|
| Túnel | 1019 | 1194 | 21 | 17,5 s | 300 | 6 | 4 | 1 |
| Ormuz | 186 | 209 | 5 | 15,4 s | 195 | 4 | 648 | 30 |
| Luna | 143 | 158 | 4 | 10,7 s | 238 | 1 | 0 | 0 |
| Bukele | 133 | 148 | 4 | 10,5 s | 231 | 4 | 977 | 29 |
| Satélites | 118 | 142 | 1 | 14,3 s | 220 | 3 | 0 (privado) | 0 |
| Tierra | 110 | 123 | 4 | 14,5 s | 203 | 1 | 2 | 0 |
| Taiwán | 106 | 115 | 0 | 8,5 s | 0 | 0 | 0 | 0 |
| Cables | 45 | 51 | 0 | 8,3 s | 0 | 0 | 1 | 0 |
| Agujero negro | 1 | 20 | 2 | — | 0 | 0 | 0 | 0 |
| Largo Luna (YT) | — | — | — | — | — | — | 1 | 1 |

**Aprendizajes del día**
- En YouTube la **geopolítica de actualidad arrasa**: Bukele 977 y Ormuz 648 vistas (≈3–4,6 % de likes) contra 0–4 de los de ciencia. → Priorizar 2–3 reels de geopolítica por día.
- En Instagram la tasa de salteo en los primeros 3 s ronda el **43 %** en casi todos: el gancho del segundo 0 sigue siendo lo que más hay que mejorar.
- Los 3 reels de la noche (Cables, Taiwán, Agujero negro), seguidos y tarde, rindieron poco y con tiempo medio ~8 s. → Respetar el calendario de 5 reels separados.
- Cambio para el 14/12: gancho con número/polémica en pantalla desde el cuadro 1 (sin logo ni intro), reels de 30–45 s, títulos de YouTube con pregunta + emoji + #Shorts.

## 2026-12-14 — reel Groenlandia (qué mejoró respecto del anterior)
- Primer reel con objeto 3D animado (radar nuevo, reusable en tools/3d/models/radar.js), como pidió Baltasar; se reusa también como "base actual" en la línea de tiempo.
- Bug corregido: rk.bands() dibujado al final oscurecía los títulos de arriba (se veían grises). Ahora: bandas de fondo justo después del fondo y solo la banda inferior al final, debajo de los subtítulos. Usar este orden en los próximos reels.
- Comparación de escala real (Mercator vs. tamaño real con siluetas a la misma escala, ×14): recurso muy ilustrativo y barato, reusar.
- Estructura "Uno/Dos/Tres" con etiqueta numerada: deja claro el avance y da intriga para seguir mirando.
- Pendiente: el guion quedó en 54 s pese a recortarlo; para la próxima apuntar a ~120 palabras para quedar en 45 s.
- Windsor: comentarios y vistas de YouTube vinieron vacíos esta corrida (YouTube sin filas; IG caché de 16,8 h).

## 2026-12-14 — reel Canal de Panamá (qué mejoró respecto del anterior)
- Estadísticas al momento: YouTube sigue premiando geopolítica de actualidad (Bukele 1.320, Ormuz 858, Satélites 113; el resto ≤12). IG: Túnel 1.051 de alcance y 17,4 s; Ormuz 553 / 16,4 s; Groenlandia 22,9 s de tiempo medio con poco alcance aún. → Tema elegido: geopolítica latinoamericana de actualidad CON "cómo funciona" (lo que retiene en IG).
- Primera vez que se mezcla escena 3D completa (SceneClip) con segmentos 2D en el mismo reel: el 3D explica el mecanismo (esclusas), el 2D los datos (globo, mapa, grilla). Más variedad que el submarino (todo 3D) y que Groenlandia (todo 2D + un objeto).
- Vista "en corte" (cutaway) en 3D: el lado de la cámara se corta para ver los niveles de agua como escalones. Muy clara para explicar cosas con agua/fluidos; reusable.
- Nueva herramienta tools/3d/preview_scene.js: renderiza 4–6 cuadros sueltos de un modelo en segundos para encuadrar cámaras ANTES del render completo (ahorra 10+ min por vuelta).
- Cámaras con cortes duros: en P["cam"] cada clave es [t, px,py,pz, tx,ty,tz] y un "cut" al final congela el tramo anterior y salta.
- Errores evitados: no borrar la caché de la escena mientras renderiza (perdí una vuelta); bounce() nunca debe devolver 0 (cairo falla con escala 0).
- Pendiente: el guion quedó en 55 s; para el próximo, 6–7 frases y ≤110 palabras.

## 2026-12-14 — reel Deshielo (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, caché ~20 h; YT sin cambios): Túnel 1.051 alcance / 17,4 s; Ormuz 704 / 15,5 s; Bukele 417; Groenlandia 18,3 s de tiempo medio (el más alto) con poco alcance todavía. YouTube: Bukele 1.320, Ormuz 858. → Tocaba ciencia "¿qué pasaría si?" con número fuerte (lo que más alcance trae en IG), después de dos de geopolítica.
- Primer cold open donde el NÚMERO vive dentro del 3D: una etiqueta pegada al nivel del agua (anchor de SceneClip) cuenta +0 → +65 m mientras el mar sube por una regla gigante. Más claro y con más movimiento que un contador sobre fondo.
- Bookend: la misma ciudad abre (inundada) y cierra ("ya empezó", el agua en la costanera) → da sensación de historia cerrada.
- Recurso nuevo muy ilustrativo y barato: comparación con algo cotidiano en 3D (vaso con cubitos que se derriten y la línea roja del nivel que no se mueve).
- Mapa: una inundación "esquemática" se lee mejor como un TRAZO grueso a lo largo de un río (Río de la Plata → Paraná → Paraguay, Amazonas) que como círculos o manchas sueltas. Ojo con clip_preserve en un loop: intersecta los clips (Argentina ∩ Uruguay = vacío); armar un solo path y hacer clip una vez.
- Etiquetas que siguen un anchor: limitar x a la pantalla y darlas vuelta del lado izquierdo si el punto está a la derecha.
- Duración 47 s con 135 palabras (8 frases). Sigue un poco largo; probar 7 frases.

## 2026-12-14 — reel Asteroide (qué mejoró respecto del anterior)
- Estadísticas al momento (IG): Túnel 1.051 alcance / 17,3 s; Ormuz 1.044 / 12,9 s; Bukele 783; Canal 15,2 s y Groenlandia 15,8 s de tiempo medio con poco alcance aún; Submarino 8 de alcance. YouTube sin filas por Windsor. → Después de Deshielo (ciencia) y con G20 (geopolítica) en producción en otra corrida, tocaba ciencia "¿qué pasaría si?" con número fuerte + un giro de actualidad (Hera llegó en oct. 2026).
- Gancho distinto: la cámara SIGUE a la bola de fuego (param `track` del modelo) y los datos se pegan a la roca con anchor; comparación de escala Everest vs roca y velocímetro animado. Impacto con destello + temblor de pantalla (np.roll), un solo flash en todo el video.
- Bug de herramientas encontrado: el OutlineEffect dibuja contorno oscuro en TODO, también en materiales aditivos (fuego, brillos) → se ven grises/sucios. `userData.noOutline` no lo lee nadie. Arreglo: `material.userData.outlineParameters = { visible: false }` (y DoubleSide en conos/esferas aditivas). Usarlo en cualquier modelo con fuego, luces o vidrio.
- Cuerpos que orbitan + cámara cercana: usar un marco radial/tangencial del cuerpo (param `follow`) para que la cámara y la sonda queden siempre en cuadro.
- Recurso nuevo barato y muy ilustrativo: "fotos" que salen como polaroids recortadas del propio cuadro 3D (SC.frame_bgra(t) de otro instante).
- Para probar el 2D sin esperar el render 3D: variable de entorno NO3D=1 con un stub de SceneClip; el 3D se pre-renderiza en segundo plano (prerender.py) mientras tanto (~370 ms/cuadro, 46 s ≈ 9 min).
- Duración 46 s con 133 palabras (7 frases): sigue algo largo; la próxima, ≤115 palabras.
## 2026-12-14 — video largo The Line / NEOM (para el 15/12): qué mejoró respecto del largo anterior (Luna)
- Duración 20:24 (el de la Luna tenía ~10 min): 117 frases, ~3.450 palabras, 13 capítulos. Con voz a 1.04 rinden ≈ 2,8 palabras/s contando pausas → para 22 min hacen falta ~3.700 palabras.
- Motor nuevo tools/longform2.py (Long2): identidad por video (paleta P), títulos de capítulo propios, transición distinta por capítulo, chip de capítulo, banda inferior para los subtítulos, pausa extra antes de cada capítulo y 0,75 s entre frases (pedido de narración más pausada). 20 tipos de escena reusables (mapa vectorial con zoom y rutas, barras, siluetas de altura, densidad, línea vs. círculo, aves, pizza, electrólisis, cuatro ciudades, línea de tiempo, citas, dos posturas, menú, resumen…).
- 3D a pantalla completa (tipo "td") con modelos nuevos: theline (muro espejado con reflejo real Reflector, corte interior, obra abandonada, crecimiento/encogimiento), puerto, hidrogeno, datacenter, petrolero (+ _neom.js con agua, tuberías con flujo, estelas).
- Rendimiento (2 CPU): 3D a 1280×720 ≈ 0,45 s/cuadro → guardar los cuadros como .webp (render3d.js con salida "carpeta/") en vez de RGBA crudo: 40 KB vs 3,7 MB por cuadro (el crudo hubiera ocupado ~50 GB). Reflejo a media resolución = −35 % de tiempo. Renderizar 2D y 3D en paralelo (dos procesos).
- gq.tts ahora cachea por TEXTO (aud/bytext): insertar frases ya no obliga a regenerar toda la voz (antes costó ~30 min).
- Errores a evitar: (1) revisar CADA toma 3D en cuadros antes del render final: 3 tomas salieron vacías (reflejo tapando el corte, cámaras mirando a otro lado); (2) cambiar un .js de modelo invalida TODOS sus clips (la clave incluye el código) — agrupar las correcciones del modelo en una sola vuelta; (3) los comandos de más de 10 min van con nohup en segundo plano (fit_size/ffmpeg se cortan si no).
- Control de calidad: crítica en produccion/2026-12-15-the-line/critica.md (vuelta 1: 3D 5 → arreglado).

## 2026-12-14 — reel Hidrovía Paraguay-Paraná (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, caché ~13 h): Túnel 1.051 alcance / 17,3 s; Ormuz 1.046 / 12,9 s; Bukele 795 / 12,5 s; Canal de Panamá 16,2 s y Groenlandia 15,8 s de tiempo medio (los más altos después de Túnel) con poco alcance todavía; Submarino 12 de alcance / 6,6 s. YouTube y comentarios sin filas por Windsor. → Después de Asteroide (ciencia) tocaba geopolítica latinoamericana de actualidad CON "cómo funciona" (la fórmula de Canal y Groenlandia, que retienen ~16 s): cumbre de Tarija del mismo día + mecanismo del convoy y del dragado.
- Gancho nuevo tipo ECUACIÓN VISUAL ("1 CONVOY = 1.200 camiones") con las dos cosas comparadas en el MISMO plano 3D (el río y la ruta en paralelo): la comparación se ve, no solo se lee.
- Vista en corte BAJO EL AGUA (cámara a nivel del fondo, caja de agua translúcida adelante): explica sedimento → encallar → dragar mejor que una vista desde arriba. Aprendido: un bloque de "tierra" grande delante de la cámara tapa todo; poner el corte lejos del resto de la escena (x=1000) y la tierra solo DETRÁS.
- Si dos objetos se mueven en el corte (barcaza y draga) en la misma franja de x se tapan: hacer entrar la draga desde el otro lado y con otro color (azul vs rojo).
- Tiempo: modelo nuevo + 3 vueltas de 3D ≈ 7 min por render completo de la escena (290 ms/cuadro). Usar preview_scene.js para cada ajuste y renderizar completo solo con las cámaras cerradas.
- Duración 47 s con 123 palabras (7 frases). Sigue un poco largo; la próxima apuntar a ≤110 palabras.

## 2026-12-14 23:00 — TOTALES DEL DÍA (informe nocturno n.º 2; comparar con el n.º 1 del 13/12)
Datos de Windsor (IG y FB sin caché; YouTube Analytics solo trae días hasta el 12/12 → minutos vistos y horas de reproducción NO disponibles todavía; vistas/likes por video salen de la Data API).

**Totales por red (entre paréntesis, variación vs. 13/12)**
- Instagram: seguidores 2 (=) · reels 15 (+6) · alcance (suma) 4.536 (+2.675) · vistas 5.145 (+2.985) · likes 85 (+44) · comentarios 0 (=) · guardados 4 (+1) · compartidos 1 (=).
- Facebook: seguidores 1 (+1) · reproducciones de reels 3.135 (+1.548) · reacciones 22 (+3). Cables, Taiwán y Agujero negro siguen en 0 reproducciones (>24 h); Hidrovía recién publicado.
- YouTube: suscriptores 5 (=) · videos públicos 10 (Satélites ya público) · vistas totales 2.311 (+678) · likes 73 (+12) · comentarios 0 · horas: sin dato. Los 6 Shorts del 14/12 todavía no están subidos (los sube Baltasar).
- Comentarios respondidos hoy: 0 (no hubo comentarios en ninguna red).

**Por video (IG alcance/vistas/likes/t. medio/salteo 3 s · FB repr./reac./t. medio · YT vistas/likes)**
| Video | IG alc. | IG vistas | IG likes | IG t. medio | IG salteo | FB repr. | FB reac. | FB t. medio | YT vistas | YT likes |
|---|---|---|---|---|---|---|---|---|---|---|
| Túnel | 1051 | 1227 | 23 | 17,3 s | 38 % | 348 | 6 | 10,5 s | 2 | 1 |
| Ormuz | 1046 | 1171 | 12 | 12,9 s | 58 % | 218 | 4 | 8,2 s | 891 | 35 |
| Bukele | 797 | 914 | 21 | 12,4 s | 47 % | 264 | 4 | 15,0 s | 1365 | 32 |
| Luna | 362 | 402 | 5 | 10,4 s | 50 % | 257 | 1 | 6,7 s | 2 | 0 |
| Satélites | 272 | 314 | 2 | 14,4 s | 36 % | 268 | 3 | 10,0 s | 115 | 2 |
| Cables | 230 | 253 | 6 | 10,8 s | 48 % | 0 | 0 | — | 1 | 0 |
| Taiwán | 221 | 241 | 1 | 10,4 s | 43 % | 0 | 0 | — | 3 | 1 |
| Tierra | 188 | 204 | 5 | 12,7 s | 49 % | 226 | 1 | 11,1 s | 2 | 0 |
| Canal de Panamá (14/12) | 126 | 139 | 4 | 16,2 s | 37 % | 295 | 0 | 13,8 s | — | — |
| Groenlandia (14/12) | 105 | 119 | 2 | 15,5 s | 50 % | 257 | 1 | 13,4 s | — | — |
| Agujero negro | 104 | 117 | 4 | 9,2 s | 57 % | 0 | 0 | — | 0 | 1 |
| Submarino (14/12) | 23 | 26 | 0 | 7,4 s | 35 % | 284 | 0 | 6,8 s | — | — |
| Deshielo (14/12) | 9 | 9 | 0 | 13,2 s | 44 % | 285 | 1 | 10,3 s | — | — |
| Asteroide (14/12) | 2 | 4 | 0 | 3,2 s | 25 % | 433 | 1 | 6,8 s | — | — |
| Hidrovía (14/12, 22:29) | 0 | 5 | 0 | — | — | 0 | 0 | — | — | — |
| Largo Luna (YT) | — | — | — | — | — | — | — | — | 26 | 1 |

**Aprendizajes del día**
- Los reels de "cómo funciona + actualidad" (Canal 16,2 s y Groenlandia 15,5 s) son los que más retienen después de Túnel, en IG y en FB (13–14 s). La fórmula sirve: seguir.
- Instagram casi no repartió los reels del 14/12 (Deshielo 9, Asteroide 2 de alcance): publicar 6 en un día con una cuenta de 2 seguidores parece saturar la distribución. Facebook, en cambio, les dio 250–430 reproducciones a cada uno.
- Submarino (todo 3D, sin datos de actualidad) retiene poco: 7,4 s IG / 6,8 s FB. El formato "construido desde cero" necesita un gancho más fuerte en el segundo 1.
- 0 seguidores nuevos en IG con 4.500 de alcance: falta llamado a seguir en pantalla (no solo hablado) y una serie reconocible.
- YouTube sigue siendo geopolítica: Bukele 1.365 y Ormuz 891 vistas, el resto ≤115.

## 2026-12-15 — reel Sol artificial / fusión (qué mejoró respecto del anterior)
- Estadísticas al momento (IG): Túnel 1.053 de alcance / 17,3 s; Ormuz 1.049 / 12,8 s; Bukele 797 / 12,4 s; del 14/12, Canal 214 / 14,9 s, Submarino 126, Hidrovía 124 / 12,0 s, Groenlandia 110 / 16,0 s, Deshielo 54, Asteroide 14. → Después de Hidrovía (geopolítica) tocaba ciencia, pero con noticia de esta semana + número fuerte + "cómo funciona" + carrera EE.UU.–China.
- Gancho nuevo: cámara subjetiva DENTRO del objeto (movimiento desde el cuadro 1) con un reloj que corre: el número fuerte es el propio movimiento.
- Número abstracto → objeto contable: "4 millones de veces más energía" se convirtió en 1 kilo frente a un tren de 40 vagones en serpentina (entra entero en vertical). Reusar la serpentina para cualquier "equivale a N camiones/barcos/vagones".
- Con una cifra dada por una empresa: "lo anunció una empresa" en la voz y "según la empresa" en pantalla; aclarar cuando un dato es de otra prueba.
- Herramienta nueva: RANGE=a,b en tools/3d/render_scene.js + patch3d.py: si cambia solo una cámara, se vuelve a renderizar ese tramo (2 min) en vez de toda la escena (17 min a ~700 ms/cuadro).
- Etiquetas: limitar la altura a y<1365 (debajo van fuente y subtítulos) y poner fondo oscuro a la línea de fuentes (sobre fondos claros no se leía). La banda inferior se dibuja ANTES de las tarjetas.
- Portada de Instagram: thumb_offset en el momento del número completo (antes quedaba el primer cuadro, medio vacío).
- Plasma/fuego: cuerpo opaco + capas aditivas con textura de hilos; translúcido puro se ve confuso.
- Duración 48 s con ~120 palabras: sigue algo larga; la próxima, ≤105 palabras.

## 2026-12-17 — reel Danstar / Estrecho de Magallanes (qué mejoró respecto del anterior)
- Estadísticas al momento: IG → Sol artificial 1.016 de alcance, 22,8 s de tiempo medio y 36 likes, salteo 32 % (el mejor reel hasta hoy en tiempo medio y likes); Canal 250 / 15,2 s; Hidrovía 124 / 12,0 s; Deshielo 59; Asteroide 21. YouTube → Bukele 1.366, Tierra deja de girar 1.313, Luna desaparece 1.222, Ormuz 965, Agujero negro 641: la ciencia "¿qué pasaría si?" TAMBIÉN rinde en YouTube (corrige la conclusión del 14/12 de que solo funciona la geopolítica). → Después de ciencia tocaba geopolítica del día con un objeto concreto (un barco).
- Gancho: en vez de "tensión entre países" (abstracto), un OBJETO chico y simpático como protagonista ("este barquito de 50 años...") + el remate "¡y todavía ni salió!".
- Un modelo 3D con 4 DECORADOS (grupos en x=0/500/1000/1500, solo se ve uno a la vez): mucha variedad con un solo render de 9 min. El parámetro `skip` apaga el 3D en los tramos 2D y baja el promedio a ~360 ms/cuadro.
- Conflicto político hecho visible sin tomar partido: una barrera que baja con una postura, sube con la otra y termina a mitad de camino. Reusable para cualquier "A dice / B dice".
- Mapas de detalle: el 1:110m no muestra el estrecho. Con el paquete npm world-atlas (countries-10m.json) + mapa_cono_sur.py se saca cualquier región a 1:10m. Usarlo siempre que el zoom sea más chico que un país.
- Mar low-poly: sol bajo y detrás de la escena = brillo en las facetas; con sol de frente el agua se ve plana y oscura.
- El cambio del embajador argentino NO se puso: fuentes oficiales niegan que tenga relación con el barco. Ante causalidad discutida, dejarlo afuera.
- Pendiente: 139 palabras y 48 s; la próxima, ≤110 palabras. Evitar subtítulos con una palabra suelta en la segunda línea.

## 2026-12-17 — video largo "Mudarse a Marte" (para el 18/12): qué mejoró respecto de The Line
- Motor nuevo tools/longform3.py (usar este para los próximos largos; ejemplo produccion/2026-12-16-marte/make.py): (1) `w(línea, "palabra")` = segundo exacto en que se dice una palabra → etiquetas, contadores y acciones 3D entran justo ahí; (2) escenas 3D completas SceneClip en el largo (antes solo objetos); (3) título de capítulo ANTES de la voz sobre una transición que tapa toda la pantalla; (4) 6 cortes con movimiento entre escenas; (5) todo se compone directo a 720p (≈ 4× más rápido).
- 3D en lote y reanudable: tools/3d/render_jobs.js (un cuadro = un archivo; los cuadros de las hojas de prueba se reusan). 13 min de 3D a 1280x720 = 37 min con 2 procesos (100–300 ms/cuadro). tools/3d/preview_batch.js: hoja de vista previa de 37 tomas en 45 s.
- `DRY=1 python3 make.py sheet salida.jpg a b 4`: revisar TODO el video en hojas con la voz estimada, sin esperar el TTS (28 min). Probar `frame(t)` en ~10 puntos por escena antes de renderizar detecta errores en 10 s… pero revisar también el INICIO exacto de cada escena (u ≈ 0): una escala 0 de cairo cortó un render.
- BUG corregido en longform2.txt: la sombra de TODOS los textos salía azul y opaca (tupla RGBA incompleta). Los largos anteriores lo tenían.
- Ritmo: 3.300 palabras = 17 min de voz → para 20+ min hacen falta 3.500 o más. Agregar frases con clave "nuevo" no rompe la numeración del resto.
- Contar una noticia en segunda persona ("el que se muda sos vos") permite humor y ordena los datos: cada capítulo es un día del viaje.
- Tiempos de esta corrida: guiones y modelos ya hechos → 2 h en total. Si fit_size se corre con timeout, usar nohup.
- Pendiente para medir: retención vs. The Line (9MdP29IM_6o); si funciona, repetir el formato "vos sos el protagonista".

## 2026-12-17 — reel Starship vuelo 16 (qué mejoró respecto del anterior)
- Estadísticas al momento (IG): Danstar 921 de alcance / 21,8 s / 21 likes en 3 h; Sol artificial 1.016 / 22,8 s / 36 likes. Los dos mejores tiempos medios son noticia de la semana + objeto 3D protagonista + "cómo funciona". → Después de geopolítica tocaba ciencia con esa misma fórmula y una fecha cercana (domingo 20/12).
- Gancho: la acción ya está pasando en el cuadro 1 (cae) y se resuelve a los 2 s (lo agarran); sin esperar a que arranque el movimiento. Medir el salteo de 3 s contra Danstar.
- Primera paleta CLARA con tarjetas de papel (borde negro + sombra dura): mucho más contraste en celular que las tarjetas oscuras translúcidas. El texto se achica solo para no salirse de la tarjeta (st(..., maxw=850) en make.py): reusar.
- Cinco decorados en un modelo: 1.428 cuadros a ~370 ms (9 min). patch3d.py ahora acepta varios tramos: python3 patch3d.py <caché> "a,b" "c,d".
- Al encuadrar 3D con tarjeta arriba: el objeto tiene que entrar entre y=500 y y=1400 de 1920. Revisarlo en preview_scene.js ANTES del render (esta vez costó una vuelta en la escala y el despegue).
- Llamas de dibujo: 3 cuerpos opacos (naranja, amarillo, blanco) con FrontSide en un Lathe de perfil descendente para ver el núcleo; luz puntual baja (≤26) para no quemar el piso claro.
- Si un hecho es un plan, decirlo: "lo van a intentar" en la voz y "fecha prevista" en pantalla.
- Pendiente: 47 s; bajar de 110 palabras.

## 2026-12-17 — reel Sea Lion / petróleo de Malvinas (qué mejoró respecto del anterior)
- Estadísticas al momento: Danstar 1.171 de alcance / 25,9 s de tiempo medio / 22 likes (mejor tiempo medio hasta hoy); Starship 138 / 12,2 s a las 3 h. → Tocaba geopolítica, y el público respondió muy bien a Malvinas con un objeto concreto. Se siguió esa línea con OTRO tema (petróleo, ley, tribunal).
- Buscar la noticia de las últimas 24 h ANTES de cerrar el guion: la última búsqueda encontró la votación de la noche anterior y cambió el gancho de "hay petróleo" a "hasta 20 años de cárcel". Hacer siempre una búsqueda final "tema + fecha de hoy".
- Corte vertical a ESCALA REAL (1 u = 100 m): el formato 9:16 es ideal para mostrar profundidad. Reusable para minas, pozos, Fosa de las Marianas, túneles, núcleo de la Tierra.
- Dos posturas sin tomar partido: una cinchada (cada remolcador cerca de cámara cuando habla su parte, mismo tiempo y mismo tamaño). Votaciones: jueces con paletas.
- Encuadre de cortes altos: lo importante entre y=250 y y=1350 (debajo van fuente y subtítulos) y la tarjeta SALE cuando aparece la vista completa.
- Bug: T.Shape() sin moveTo inicial mete el punto (0,0) y crea una cuña gigante. Usar moveTo en el primer punto.
- Medir los silencios de cada wav da el segundo real de cada frase corta (los botones del cierre entraban antes que la voz).
- Pendiente: 52 s; la próxima, 6 frases y ≤110 palabras.

## 2026-12-17 — reel Riemann e IA (qué mejoró respecto del anterior)
- Estadísticas al momento: Danstar 1.184 de alcance / 25,8 s; Sea Lion 299 / 17,2 s a las 3 h; Starship 149 / 13,1 s; Sol artificial 1.016 / 22,8 s. YouTube: Bukele 1.370, Tierra 1.316, Luna 1.224. → Después de geopolítica tocaba ciencia, con noticia de la semana + número fuerte (un millón).
- Tema abstracto → personajes: robots, matemáticos que se caen, lector al que le crece la barba. Cada idea matemática tiene un objeto (primos = torres; ceros = pozos; "misma línea" = haces alineados).
- El relieve de la función zeta está CALCULADO (algoritmo de Borwein en riemann.js): un dibujo exacto queda más lindo que uno inventado.
- Verificar la ACTUALIZACIÓN de las notas: muchos medios repiten "250.000 páginas" y Quanta aclaró el 24/11 que era una broma. La búsqueda final del día encontró la segunda prueba (OpenAI, 12/12).
- Herramienta nueva: par3d.py (en la carpeta del reel): render 3D en bloques con 2 procesos, reanudable (1.516 cuadros en 8 min; de a uno eran ~17). Copiarlo a los próximos reels junto con patch3d.py.
- Cámara que sigue un objeto que crece: clave con [..., 0, 'top'] en riemann.js.
- Subtítulos con maxc=21: ya no quedan palabras sueltas en la segunda línea.
- Pendiente: 50 s y 130 palabras; la próxima, 6 frases y ≤110 palabras.

## 2026-12-17 — reel Guantánamo (qué mejoró respecto del anterior)
- Estadísticas al momento: Danstar 1.185 de alcance / 25,7 s; Sea Lion 418 / 18,0 s; Starship 156 / 13,2 s; Riemann 108 / 9,2 s (3 h). Lo que retiene es geopolítica latinoamericana con un OBJETO concreto y algo absurdo; lo abstracto (Riemann) retiene poco. → Tocaba geopolítica: noticia del día (tropas a Guantánamo) contada desde un cheque que nadie cobra.
- Gancho: la contradicción está en la primera frase y en el cuadro 0 (cheque gigante + "EE.UU. le paga alquiler a Cuba"), que también sirve de miniatura. Medir el salteo de 3 s contra Danstar.
- Número chico hecho sorprendente: dividirlo por algo cotidiano (US$ 4.085 ÷ 16.000 canchas = 25 centavos). Reusar "por cancha / por persona / por día".
- Zoom logarítmico de cámara (clave con [..., 0, 'log'] en params.py): de 2 km de altura a una cancha sin marear. Reusable para "potencias de diez".
- País en relieve 3D real con una zona como pieza aparte que se levanta: mapa_cuba.py saca cualquier país a 1:10m (npm pack world-atlas en /tmp/wa).
- Norma legal hecha objeto: "solo termina si los dos aceptan" = candado de dos llaves.
- Medir silencios de los wav ANTES del primer render 3D; los golpes (portazos) tienen que caer al menos 0,5 s antes del corte, si no los tapa la transición.
- Ojo con fuentes que se contradicen: dos medios dicen que el alquiler es "al mes"; es al año.
- Dos renders completos de 3D (9 min cada uno): la próxima, probar las tarjetas sobre los cuadros de prev.py antes del primer render.
- Pendiente: 48,6 s y ~125 palabras; seguir bajando.

## 2026-12-18 — reel Vaca de mar / Hainiu III (qué mejoró respecto del anterior)
- Estadísticas al momento (IG): Danstar 1.194 de alcance / 25,8 s; Sea Lion 1.024 / 21,0 s; Guantánamo 181 / 14,6 s (12 h); Starship 172 / 13,1 s; Riemann 109 / 9,2 s. → Después de geopolítica tocaba ciencia/tecnología, pero NO abstracta: noticia de la semana + objeto concreto con nombre absurdo + referencia sudamericana (Aconcagua).
- El humor sale de un dato real (Hainiu = vaca de mar = manatí): buscar siempre qué significan los nombres propios. El manatí con casco funciona como personaje que acompaña.
- Duración 46 s (antes 48,6): la más corta de la serie 3D; seguir bajando hacia 40 s.
- Subtítulos sincronizados con los silencios reales del wav: warp_caps() en make.py (antes se atrasaban hasta 0,5 s en frases largas). Copiarlo a los próximos reels.
- Todas las tarjetas se probaron sobre NO3D=1 mientras corría el 3D; prev.py primero. Aun así hicieron falta 2 renders completos (5 min cada uno con par3d.py): probar las tarjetas sobre los cuadros de prev.py.
- Traducción peligrosa: "5.975 tonnes" son casi 6 toneladas, no 6.000 (un medio en español lo publicó con punto). Ojo con los decimales en inglés.
- Dos noticias del mismo día unidas sin confundirlas: aclarar en pantalla que el permiso NO está aprobado.

## 2026-12-18 — video largo "Ormuz" (para el 19/12): qué mejoró respecto de Marte
- HILO ÚNICO: un barco que cruza de noche; el indicador de arriba (SEÑAL ENCENDIDA/APAGADA) cambia con la historia y se vuelve a prender al final. Da continuidad a 15 capítulos.
- longform3 ahora acepta escenas INTERMEDIAS dentro de una frase: clave 48.5 con `at=w(48, "palabra")` → dos o tres tomas por frase larga. También suma a la caché los kits `_*.js` que importa cada modelo (antes, si se cambiaba un kit, quedaban cuadros viejos).
- Kit marino reutilizable: tools/3d/models/_orm.js (mar animado, superpetrolero, buque, helicóptero, dron, lancha, sierra, humo, luna; cielos noche/alba/día/tarde/humo) + orm_mar, orm_mapa (relieve real de Ormuz y del golfo), orm_minas, orm_geo, orm_obj, orm_tierra.
- DURACIÓN: la voz real sale ~18 % más corta que la estimada (caracteres ÷ 14,6). Para 20 min hacen falta ~19.200 caracteres de guion (~3.400 palabras).
- VOZ: con lang="es" el motor pronuncia c/z a la española ("Ormuth"). gq.tts acepta ahora lang="es-419" (o la variable GQ_LANG=es-419): pronuncia "Ormus", como en Latinoamérica. Este largo ya lo usa; el valor por defecto NO se cambió: falta que Baltasar lo escuche y decida si va en todos.
- Textos sobre fondos claros: placa oscura con borde de color (no el resplandor oscuro, que se veía como una mancha).
- Nunca dejar un gráfico vacío esperando el dato: poner la pregunta grande ("¿CUÁNTO SUBIÓ?") hasta que entra la primera barra.

## 2026-12-18 — reel Amazonas / isla Santa Rosa (qué mejoró respecto del anterior)
- Estadísticas al momento (IG): Danstar 1.194 de alcance / 25,8 s; Sol artificial 1.016 / 22,7 s; Sea Lion 1.026 / 21,2 s; Vaca de mar 898 / 16,6 s y salteo 25,5 % (el más bajo hasta hoy) en ~3 h; Guantánamo 187 / 15,1 s. → Tocaba geopolítica latinoamericana con algo concreto y absurdo (un río que "se muda") y un personaje animal en el cuadro 0, como el manatí.
- Primer reel centrado en Colombia y Perú: medir si abre público nuevo.
- Terreno vivo: hgt(x,z,m,isl) recalcula el relieve en cada cuadro (ríos, mareas, inundaciones, sequías). ~300 ms por cuadro.
- Porcentajes → 10 objetos en dos muelles y un personaje que se roba uno: se entiende sin leer. Reusar para cualquier "X de cada 10".
- Dos posturas como piezas que encajan o se separan, con el mismo tiempo para cada país.
- Etiqueta del pronóstico: "Pronóstico, no un hecho" en la fuente y "podría" en la voz.
- Que se vea agua alrededor de una isla: cámara casi cenital y palmeras chicas; de costado se confunde con la costa.
- No poner comillas a una frase que resume una postura.
- Pendiente: 47,5 s y ~135 palabras; seguir bajando. Bajo el 3D, el agua en corte necesita un color más claro que la tierra.

## 2026-12-18 — reel Falla San Ramón (qué mejoró respecto del anterior)
- Estadísticas al momento (IG): Amazonas 977 de alcance / 23,5 s y salteo 18,7 % en 2 h y media (el salteo más bajo hasta hoy); Vaca de mar 1.034 / 16,6 s / 27,6 %; Danstar 1.198 / 25,7 s; Sea Lion 1.031 / 21,2 s; Guantánamo 193 / 14,5 s / 50 %. → Lo que frena el scroll: Sudamérica + algo concreto que se mueve + un animal en el cuadro 0. Se aplicó la misma fórmula a un tema de CIENCIA (primer reel centrado en Chile con ciencia): medir.
- La transición sale del tema: la pantalla se parte por una falla (crack() en make.py, con numpy y cv2, sin costo de render). Buscar en cada reel una transición que cuente el tema.
- Carteles partidos en dos mitades que encajan: mismo gesto que la falla.
- Comparar magnitudes: dos esferas con VOLUMEN proporcional a la energía (90:1). Reusar para "X veces más" con números grandes.
- "La montaña crece" con saltos (step() con rebote) sincronizados con golpes de sonido y contador de metros.
- Perro con casco reusable: función dog() en sanramon.js.
- Cuidado con la fauna antigua: el gonfoterio estaba hace 17.000 años, no hace 8.400.
- Tema de riesgo: decir "nadie lo puede saber" y "podría"; no usar "atrasado" ni "inminente".
- Vista previa en lote (prev.py) con 12–18 tomas ANTES del render: un solo render completo + un parche de 3 tramos. Todo el reel en 45 minutos.
- Subtítulos: el último de cada frase ya no se encima con el primero de la siguiente (arreglo en make.py; copiarlo).
- Pendiente: 52 s y ~140 palabras, más largo que los anteriores; la próxima, 7 frases y ≤115 palabras.

## 2026-12-18 — reel Bolivia sin mar (qué mejoró respecto del anterior)
- Estadísticas al momento (IG): Amazonas 1.207 de alcance / 23,7 s / 27 likes (el mejor alcance de la semana); Danstar 1.198 / 25,7 s; Vaca de mar 1.038 / 16,6 s; Sea Lion 1.036 / 21,2 s; San Ramón 263 / 19,6 s en 2 h y media; Riemann 110 / 9,1 s. → Se repite la fórmula ganadora: geopolítica sudamericana + objeto concreto + contradicción absurda + animal en el cuadro 0. Primer reel centrado en Bolivia: medir.
- Contradicción en la primera frase con dos números (6.000 marinos / 0 km), y la imagen la muestra sola: un barco en tierra seca.
- Altura contada con un viaje (teleférico del mar al lago, con regla y contador): reusable para cualquier altura o profundidad.
- Mapa histórico: la franja se levanta, cambia de color y encaja en el otro país. Aclarar "esquemática" en pantalla, porque los límites de la época se discutían.
- Dos posturas: cada animal con su símbolo del mismo tamaño (ojo de buey / pergamino) y el mismo encuadre.
- Personajes reusables en bolivia.js: beast(par, s, 'llama' | 'huemul'), ship(), crowd() (marinos que marchan, instanciados).
- Guion: 7 frases y 47,9 s (antes 52 s). Primera vuelta de 3D ya casi final gracias a dos hojas de prev.py. Probar las tarjetas encima de prev.py hubiera evitado el segundo render.
- Si la sesión se corta, par3d.py retoma desde los bloques ya hechos; correrlo siempre con nohup.

## 2026-12-18 — reel Vera Rubin (qué mejoró respecto del anterior)
- Estadísticas al momento (IG): Amazonas 1.260 de alcance / 23,6 s / 30 likes; San Ramón 814 / 20,6 s / 29 likes (ciencia + Sudamérica también funciona); Vaca de mar 1.041 / 16,6 s; Bolivia 321 / 15,9 s en 3 h y media. → Tocaba ciencia: noticia de la semana + Sudamérica + objeto concreto + animal en el cuadro 0.
- Duración 43,1 s y ~115 palabras: el más corto de la serie 3D (Bolivia, 47,9 s). Medir si sube el tiempo medio relativo.
- Gancho: en vez de mostrar el telescopio, se muestra lo que VE (una pelota) y la cámara vuela 24 km hacia atrás con contador.
- Personaje real del lugar (en Cerro Pachón viven vizcachas) que aparece en casi todas las escenas con una acción distinta: da continuidad y humor. Reusable: visc() en rubin.js.
- Números hechos visibles de verdad: 400 pantallas reales y 50.000 puntos reales, no "muchos".
- Cortes dentro de la frase: advance() en make.py (la película sube un cuadro). Más variado que el corte seco, sin costo de 3D.
- _tierra.js: continentes para cualquier globo 3D.
- Fuente en pantalla según lo que se ve: "falta confirmar" aparecía sobre Plutón; separar las fuentes cuando cambia el objeto.
- Encuadre: hizo falta un segundo render completo (5 min) porque asteroides y canchas quedaban detrás del cartel. La próxima, dibujar en prev.py la zona del cartel (y 165–511) y la de subtítulos (desde 1418).
- Pendiente: subtítulos que mezclan el final de una oración con el principio de la siguiente ("CHICO. Y PARA VER UNA"); cortar siempre en el punto.

## 2026-12-19 — reel Esequibo, parte 1 (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, vistas): Amazonas 1.602; Danstar 1.414; Bolivia 1.215; San Ramón 1.177; Sea Lion 1.158; sol artificial 1.158; vaca de mar 1.137; Vera Rubin 158 en 12 h (espacio, sin conflicto: lo más bajo de la semana junto con Riemann 119 y Guantánamo 73). → Se confirma: disputa territorial sudamericana + objeto concreto + animal en el cuadro 0. Primera SERIE con "PARTE 1" y primer botón SEGUIR animado: comparar seguidores antes (3) y después.
- Intriga con un OBJETO (sobre lacrado) que abre, vuelve a mitad del video y se abre: da motivo para quedarse. Reusar en la parte 2.
- Dos posturas con una balanza que se inclina a cada lado y termina pareja: neutral y clara, reusable.
- Porcentajes: torta de 10 porciones con banderitas.
- Comparar superficies: los dos países a la misma escala en el mismo mapa.
- Carpincho cartero reusable: capy() en esequibo.js (existe en Venezuela y en Guyana).
- Subtítulos: auto_caps(..., minc=3) corta siempre en el punto; con size=56 entran 24 letras en un renglón.
- Un solo render 3D completo (6,5 min) gracias a tres hojas de prev.py. Los procesos largos, con setsid nohup y sin sleep largo en el mismo comando (se cortan a los 2 min).
- Pendiente: 52 s; la parte 2, 7 frases y ≤115 palabras.

## 2026-12-19 — video largo "Si la Tierra dejara de girar" (para el 20/12): qué mejoró respecto de Ormuz
- IMÁGENES REALES SIN BLOQUEO: la red no deja bajar de NASA, pero sí de PyPI y npm. El paquete `basemap-data` (PyPI) trae Blue Marble y ETOPO1, y `three-globe` (npm) trae luces nocturnas y topografía. Ya están en tools/3d/tex/ (tierra_dia.jpg, tierra_noche.jpg, tierra_altura.png: metros = (R*256+G)/2 − 12000). Usarlas siempre que haya un globo.
- gir_globo.js: globo realista reusable (día/noche, nubes, ciudades con `pins`, viento, Luna y mareas, campo magnético, núcleo, satélites, órbita, asteroides, y nivel del mar por latitud con `amp`). dibujos.py → `mapa(...)`: el mismo mapa real en 2D con zoom.
- Guion con CLAVES en vez de números (("w3","sección","texto")): agregar frases no obliga a renumerar; una segunda toma de la misma frase se pide con ("w3","palabra"). Las escenas van en escenas.py aparte del motor (make.py). Copiar esta estructura.
- `make.py chk` dibuja todo cada 2 cuadros y encuentra errores en 10 s; `full.py` hace hojas de 2 cuadros por escena con los tiempos reales.
- La voz real dura ~25 % menos que la estimación del modo DRY: escribir ~3.500 palabras para llegar a 20–21 min.
- Tiempos (2 CPU): voz 25 min, 3D 16,4 min de video en 64 min, composición 7 min, compresión final 15 min. Total ~2 h 45.
- Cuidado con los dibujos de manos: dedos sueltos pueden parecer un gesto ofensivo. Revisar siempre.
- Las tarjetas de longform3 tienen rótulos chicos: este make.py trae una versión más legible (método card); usarla en los próximos.

## 2026-12-19 — reel Campo de Hielo Sur (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, vistas): Amazonas 1.663; Danstar 1.414; Bolivia 1.230; San Ramón 1.184; vaca de mar 1.138; Esequibo parte 1, 151 en 3 h; Vera Rubin 168 en 14 h. → Se eligió Argentina–Chile + frontera + noticia de la semana + animal en el cuadro 0.
- Metáfora literal: "la frontera tiene un agujero" se muestra como un agujero de verdad. El gancho se entiende sin sonido.
- La línea de frontera naranja es el hilo visual: se pinta, se cae, aparece en el mapa y también es la transición.
- Dos posturas con carteles del mismo tamaño y en el mismo plano; la parte polémica, siempre con "según" o "informó".
- Cuidado con los porcentajes locales: aclarar "en esa zona" en la voz y en el cartel. Para cambiar una palabra sin repetir el 3D: generar la frase nueva y ajustar su duración con atempo (<3 %).
- prev.py ahora dibuja la zona del cartel y la línea de subtítulos: un solo render 3D completo (6,7 min), sin parches.
- Personajes reusables en hielo.js: fox() (zorro con gorro y antiparras) y hiker() (andinista o soldado con esquíes); también fitz(), qmark(), snow() con hueco.
- Para esperar un render, no usar pgrep -f dentro de bash -c: se encuentra a sí mismo y espera de más.
- Pendiente: 50,5 s; la próxima, ≤45 s.

## 2026-12-19 — reel Quitasueño (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, vistas): Amazonas 1.724; Danstar 1.414; Bolivia 1.256; San Ramón 1.185; Campo de Hielo Sur 1.173 en 2 h y media; Esequibo parte 1, 163 en 5 h y media; Vera Rubin 193. → La frontera con un dato absurdo arranca rápido; la serie "PARTE 1" con un tema histórico, no. Por eso este reel fue suelto y con el dato absurdo en la primera frase.
- Contraste de tamaños en el gancho: 1 m² contra una ciudad entera. Medir contra Hielo Sur.
- Comparar superficies: un país conocido vuela en el mapa y encaja a la misma escala (GEO + ExtrudeGeometry). Reusar para "X km²".
- Ruptura diplomática = teléfono de latas con el hilo que se corta. Se entiende sin sonido y no toma partido.
- Personajes reusables en quitasueno.js: crab() y bird() (guardabarranco); también sea() (mar animado), palm(), islet(), board() (cartel con bandera).
- Distinguir siempre zona económica de territorio: aclararlo en la etiqueta y en el texto.
- Todo en unos 35 minutos: un render completo (6 min) y dos parches de 40 s. patch3d.py necesita la ruta COMPLETA de la carpeta de caché; si falla, no seguir con make.py stills, porque vuelve a renderizar todo.
- En textos con tilde dentro de texturas 3D, dejar lugar arriba: la tilde de PANAMÁ se cortaba.
- Pendiente: 50,3 s; la próxima, 6 frases y ≤45 s.

## 2026-12-19 — reel Itaipú (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, vistas): Amazonas 1.727; Danstar 1.417; Bolivia 1.273; Campo de Hielo Sur 1.217; Quitasueño 276 en 2 h y media; Esequibo parte 1, 169 en 8 h y media. → Primer reel centrado en Paraguay, con la fórmula frontera + dato absurdo + noticia de la semana. Medir.
- Gancho de misterio: el objeto de la pelea (la catarata) desaparece en pantalla antes de los 5 s.
- Precio contado con algo de todos los días: una ducha de 10 minutos = una moneda y media. Reusable para cualquier precio de energía (kWh × 0,92).
- Cantidades reales: 380 torres, 20 turbinas (10 y 10), 10 focos. Las comparaciones de volumen, con vasos iguales y alturas proporcionales.
- Personajes reusables en itaipu.js: yac() (yacaré con sombrero pirí), tuc() (tucán con gorra), sold() (soldadito) y act() (una sola función de animación para todos).
- Etiquetas: no ponerlas en y=1335 si el objeto importante está ahí; en vasos y columnas van arriba, en y=650. Segundo renglón con tilde: tamaño máximo 148.
- par3d.py tardó 7 min; patch3d.py puede correr dos veces en paralelo sobre la misma carpeta si los tramos no mueven etiquetas. Todo en unos 35 minutos.
- Pendiente: 48,9 s; seguir bajando a 45 s o menos. YouTube: medir si el título con "quedó bajo el agua" funciona.

## 2026-12-19 — reel Telescopio chino en San Juan (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, vistas): Amazonas 1.728; Danstar 1.420; Bolivia 1.276; Campo de Hielo Sur 1.220; San Ramón 1.185; Quitasueño 540 en 6 h; Itaipú 470 en 2 h y media (arranque más rápido que Quitasueño); Vera Rubin 228; Esequibo parte 1, 170. → Tocaba ciencia/tecnología: se eligió una con conflicto latinoamericano y un detalle absurdo, no espacio "puro". Comparar contra Vera Rubin, que también era un telescopio.
- Un objeto técnico con CARA (ojos con párpados y nariz en el plato) sirve de protagonista todo el video: tele() + face() en telescopio.js. Un sombrero de espía y un birrete cuentan las dos posturas sin opinar.
- El follow tiene un motivo concreto: "mañana, la parte 2 del Esequibo" (hay que cumplirlo el 20/12 a las 9:41).
- Comparar superficies con canchas: 3 canchas de básquet ≈ un plato de 40 m (1.260 contra 1.257 m²).
- Cuando una frase es la versión de una parte, el cartel también lo dice ("según el Gobierno, un tema de papeles").
- Cifras que no coinciden entre medios (US$ 32 M o US$ 350 M): no se usaron.
- La última búsqueda encontró la propuesta FARO (octubre–noviembre), que cambió el final del guion.
- Personajes reusables: gua() (guanaco aduanero o universitario), pan() (panda con casco), agu() (águila con corbata); objetos: shoe(), razor(), plate(), crate().
- Encuadre: dejar libre y<515 (cartel) y y=1418–1462 (fuente) para textos 3D; lo marcan los recuadros de prev.py.
- Un "riser_short" antes de los 0,5 s rompe mix_audio (empieza antes de cero): usarlo desde el segundo 1.
- Todo en unos 30 minutos: render 3D completo (7,5 min), dos parches en paralelo (2 min) y armado (2 min).
- Pendiente: 47,8 s; la próxima, ≤45 s.

## 2026-12-20 — reel Esequibo, parte 2 (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, vistas): Amazonas 1.731; Danstar 1.427; Itaipú 1.286; Bolivia 1.276; Campo de Hielo Sur 1.221; San Ramón 1.185; Quitasueño 1.172; Telescopio chino 635 en 11 h y media; Esequibo parte 1, 223. → Cuatro de los cinco reels de frontera o conflicto del 18 y 19/12 pasaron los 1.100; los que no llegan son los históricos y los de ciencia pura.
- Como la parte 1 rindió poco, la parte 2 abre con un dato nuevo que se entiende sola (1 barril por habitante + "le sugirieron ceder un pedazo") y el recap va DESPUÉS del gancho, en 4 s. Comparar contra la parte 1 para decidir si las series convienen.
- "X por habitante" se muestra como un objeto que cae para cada muñequito. Reusable para deuda, armas, vacas, energía.
- Personajes y objetos reusables en esequibo2.js: person() (vecino con brazos), barrel(), sign() (cartel con palo), tijeras, sello, mazo y herradura del Consejo de Seguridad.
- Si el gancho tiene un mapa de pie, dejarlo debajo de y=560: el cartel lo tapaba.
- El golpe final de una frase necesita al menos 0,9 s antes de la transición: se adelantó el VETO y se agregó una pausa de 0,5 s.
- Todo en unos 30 minutos: dos renders 3D completos (6,5 min cada uno) y 2 min de armado.
- Pendiente: 48,8 s; la próxima, 6 frases y ≤45 s.

## 2026-12-20 — video largo "Centros de datos de IA" (para el 21/12): qué mejoró respecto de la Tierra sin giro
- Estadísticas al momento (YouTube): Bukele 1.366 vistas, Tierra sin giro (Short) 1.313, Luna desaparece 1.223, Ormuz 966; los largos casi no tienen vistas todavía (carrera a la Luna 30, The Line 2). → Para los largos, la miniatura y el título importan más que nada: probar título con pregunta cotidiana y miniatura con personaje grande.
- PROTAGONISTA 3D en todo el video: la Pregunta (O.preg() en _dc.js: walk, wave, fly, idle, susto). Da hilo, humor y escala. Para otros temas, inventar un personaje propio del tema.
- CONTADOR REAL desde el play (consumo mundial ÷ segundos): promesa al principio y respuesta al final. Reusar con cualquier dato por año (barriles, nacimientos, basura).
- Fondo CLARO de maqueta: se diferencia de los largos anteriores y todo se lee mejor con placas de color (big, chip, card, tag y cnt de este make.py; color de texto automático con fgof()).
- `ov(...)`: las superposiciones se escriben como una lista de tuplas con la palabra exacta; 100 escenas en un solo archivo corto. `one(shot, ...)` + `at(clave, palabra)` para los parámetros 3D. Copiar esto.
- Comparaciones 3D reusables en dc_obj.js: jacuzzi, asado, playa, botella, manta corta, piscinas, vasos, tele, microondas, bici/camión, enchufe, fila, soga, pelea, vías, termo, ducha, gato, acuífero, patagonia, factura, billetes. Edificios y energía en dc_edif.js (turbinas, nuclear, solar y eólica, torre de enfriamiento, barrio, obra, Finlandia).
- prev.py con 20–30 tomas a 640x360 (menos de 1 minuto) antes de escribir las escenas: solo hicieron falta retoques chicos.
- Tiempos (2 CPU): voz 25 min, 3D 41 min, composición 6 min, compresión 13 min. Total 2 h.
- Para agregar una toma cuando ya está todo renderizado: renombrar scenes/sNN.mp4 y renderizar solo las que cambian y la siguiente.
- Para esperar un proceso: pgrep -f "[m]ake.py" (con corchetes); si no, se encuentra a sí mismo.
- La fuente Space Grotesk no tiene flechas (→ ↑). Fuentes propias en tools/assets/fonts (setup.sh las instala).
- Primer cuadro: el protagonista en movimiento + título, nunca un objeto quieto.
- Pendiente: más movimiento de personas (los personajes casi no caminan) y no repetir el barrio y el edificio con aire más de 3 veces.

## 2026-12-20 — reel Zanja de Chile (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, vistas): Amazonas 1.743; Danstar 1.430; Itaipú 1.290; Bolivia 1.277; Campo de Hielo Sur 1.223; Quitasueño 1.180; Esequibo parte 2, 1.150 en menos de 3 h (la parte 1 quedó en 233); Telescopio 852; Vera Rubin 230. → Una parte 2 funciona si abre con un dato nuevo que se entiende sola. Frontera + obra en marcha + noticia del mes: se eligió la zanja.
- Giro doble: "Perú también cavó una" (humor) y "antes había minas" (sorpresa), y el dato que da escala (4 %) queda para el final.
- Porcentaje de una frontera: partirla en 25 tramos iguales y encender 1. Reusable (BOR y CUT en _zanja.js).
- Baja de una cifra: la mascota parada arriba de la columna baja como en un ascensor.
- Nunca poner en pantalla un número provisorio en la columna equivocada (2026 mostraba 8.127 antes de bajar): usar "?".
- Personajes y objetos reusables en zanja.js: vic() (vicuña con casco y ojos que se agrandan), exc() (excavadora con ciclo de cavar), truck(), strata() (corte del terreno), person() con casco.
- patch3d.py NO actualiza las etiquetas si cambia la cámara: correr después anchors.py (2 min, render chico 108x192).
- Mapas: para que entre todo entre el cartel y los subtítulos (515–1400), alejar la cámara a ~30 de alto.
- Voz en 1 min 20 s, 3D completo en 8 min, dos parches en 4 min, armado en 2 min. Corrida completa: 35 minutos.
- Pendiente: 46,4 s; seguir bajando a 45 s o menos.


## 2026-12-20 — reel Rincón de Artigas, parte 1 (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, vistas): Amazonas 1.747; Danstar 1.433; Itaipú 1.294; Zanja 1.280 en 2 h y media (arranque récord); Bolivia 1.277; Campo de Hielo Sur 1.223; Esequibo parte 2, 1.207; Quitasueño 1.181; Telescopio 997; Vera Rubin y Starship 230. → Los de frontera siguen en 1.100–1.750. Primer reel centrado en Uruguay y primera serie en la que la parte 2 cambia de lugar (una isla) en vez de seguir el mismo caso: medir si la parte 1 rinde más que la del Esequibo (233).
- La parte 2 se muestra en los últimos 2 s (la niebla se abre y aparece la isla): el motivo para seguir se ve, no solo se dice.
- Un error de mapas se explica con dos arroyos, el mismo cartel en los dos y mojones que saltan de uno al otro. Reusable para cualquier límite mal marcado.
- Cuando la fuente no dice cuántos molinos están en la zona en disputa, guion y cartel dicen "parte de esa tierra" y la fuente aclara que 72 es el parque completo.
- El primer cartel tiene que nombrar el conflicto ("frontera en disputa"), no solo el objeto.
- Personajes y objetos reusables en artigas.js: nan() (ñandú con boina, corre y duerme), turb() (aerogenerador), fan() (vecino con boina y pañuelo), sheep(), house(), almanaque con años que corren, libro con candado, niebla.
- Un terreno celeste entre dos ríos parece un lago: usar amarillo o verde.
- Todo en unos 30 minutos: 3D completo 7 min, tres parches de 1 min, armado 2 min.
- Pendiente: 47,4 s; la próxima, 6 frases y ≤45 s.

## 2026-12-20 — reel Tierras raras de Japón (qué mejoró respecto del anterior)
- Estadísticas al momento (IG, vistas): Amazonas 1.753; Zanja 1.311; Itaipú 1.297; Rincón de Artigas parte 1, 1.286 en 3 h (la parte 1 del Esequibo quedó en 233: el tema importa más que el formato de serie); Bolivia 1.277; Hielo Sur 1.223; Esequibo parte 2, 1.213; San Ramón 1.187; Quitasueño 1.181; Vaca de mar 1.141; Telescopio 1.046; Vera Rubin 230. → Se probó ciencia/tecnología CON conflicto (Japón vs. China) y número fuerte (6.000 m), como la vaca de mar (1.141). Medir contra los de frontera.
- Starship vuelo 16 despegaba justo a la hora de esta corrida: no se hizo sin el resultado. Queda en temas.md para el 21/12.
- Un mismo PERSONAJE (tanuki marinero) en los seis decorados da hilo; el rival (panda) aparece solo donde actúa China. critter() en tierrasraras.js arma los dos con el mismo esqueleto.
- Profundidad: escena en CORTE con el caño de 40 unidades, marcas cada 1.000 m pintadas en el fondo y la cámara que baja; el contador del cartel acompaña la bajada.
- Porcentaje "de cada 10": lingotes en una cinta que se vuelven rojos uno por uno (tick por lingote).
- Mapa de cualquier región en minutos: geopandas naturalearth_lowres (viene instalado) → recortar con box() → _region.js; extruir por país con colores propios.
- Transición de color plano = pantalla vacía: toda transición que tapa necesita patrón o bandas (seigaiha en la ola).
- Un objeto 3D cerca del borde del encuadre vertical queda cortado: en vertical el ancho útil es ±(distancia × 0,26) a cada lado del centro.
- Cifras que no coinciden entre fuentes (60/65/70 % de dependencia): "más de la mitad".
- Todo en unos 35 minutos: voz 1 min, 3D 5 min con 4 procesos, dos parches 2 min, render 2 min, armado 1 min.
- 44 s con 7 frases y ~105 palabras: objetivo cumplido (≤45 s).

## 2026-12-20 — REVISIÓN SEMANAL n.º 1 (14–20/12)
- Detalle y reglas nuevas en PLAYBOOK.md ("Aprendizajes de la semana 14–20/12/2026"); prioridades al principio de temas.md; datos crudos en stats/2026-12-20/.
- Reels del 14 al 20/12 (26): IG 19.931 vistas (mediana 1.098 por reel, contra 314 del 13/12) · FB 38.756 reproducciones (mediana 316, contra 228). Tiempo medio IG 18,3 s (12,2 el 13/12), FB 10,5 s (7,4).
- Seguidores: IG 3 · FB 39 (5 al empezar la semana) · YouTube 27.
- YouTube: 24 Shorts = 18.865 vistas; 5 largos = 39 vistas y 81 minutos. Los largos no despegan.
- Herramientas nuevas: tools/semana.py (ranking semanal desde los JSON de Windsor) y tools/gancho.py (hoja de los primeros 3 s con checklist; probado con Zanja y Riemann).

## 2026-12-20 — reel Chile y Argentina, rehenes mutuos (qué mejoró respecto del anterior)
- Tema elegido con la regla nueva: "un contra claro" + algo absurdo en la primera frase ("para ir a su propio sur, pasa por el otro país"), con dos países que ya rindieron (Danstar 1.433, Hielo Sur 1.223, Zanja 1.311). Hook de actualidad: proyecto "Chile x Chile" del 3/12/2026.
- Un solo objeto protagonista desde el cuadro 0 (camión de juguete con pingüino chofer) y el país nombrado en el cartel; checklist de tools/gancho.py cumplida.
- Mapa 3D real recortado de _sudamerica.js con shapely en un minuto (_rehenes.js); rutas como TubeGeometry que se dibujan con setDrawRange y camiones que las siguen con getPointAt.
- Escena en corte (túnel): todo lo que tapa tiene que quedar DETRÁS de z=0 (cajas de 1,6 de profundidad centradas en z=−0,8), si no el objeto de adentro no se ve. Y cámara que sigue al camión, no plano general de 10 unidades (en vertical queda chico).
- La patente del cierre se dibujaba debajo de la tarjeta final y se leía "GEOQUARK" dos veces: los carteles del último tramo llevan b=TEND.
- Solo 2 núcleos en esta corrida: 3D completo en 6 min con 4 procesos; parche de 3 decorados + anclas 6 min; render 3 min.
- 44,6 s con 7 frases y ~120 palabras.
- Comentarios: hoy 6 respondidos (3 a las 12:41, 3 a las 21:41). Uno pidió "qué IA usás": respuesta honesta.


## 2026-12-21 — reel Antena china de Neuquén, PARTE 1 (qué mejoró respecto del anterior)
- Tema con la regla nueva: "un contra" (China vs. EE.UU. en suelo argentino) + noticia de la semana (acuerdo espacial Argentina–EE.UU. del 15/12 que no toca la antena) + hermano del telescopio de San Juan (1.054). Primera serie que cambia de país en la parte 2 (Neuquén → Chancay).
- Exactitud: "nadie la supervisa" era más fuerte que la fuente (el gobierno dice que CONAE, Enacom y Neuquén controlan); se cambió a "el informe denuncia que no hay supervisión" y se rehízo la voz ANTES del render 3D (los tiempos dependen de la voz). Revisar cada frase contra la fuente antes de lanzar par3d.
- Personaje nuevo: piche (armadillo) con auriculares y antenita = "el que escucha". Sobre una piedra en el cuadro 0, así la cara queda arriba de los subtítulos; si la cámara sube en el gancho, el personaje baja y queda tapado.
- Cartel tipo pantalla de radar: la primera línea chica choca con el radar y las barras si pasa de ~620 px; maxw=620.
- Transición nueva BARRIDO DE RADAR (sector que gira 360° con grilla) y glitch de bandas dentro de la frase (numpy roll por franjas).
- Comparación de superficie: 200 ha = 280 canchas de 105×68 m en una grilla 20×14 que brota en ondas desde el centro.
- Tiempos con 2 núcleos: voz 1 min, 3D 7–8 min con 4 procesos (dos veces), render 3 min, armado 1 min.
- Pendiente: 48 s (7 frases, ~125 palabras); la próxima, ~105 palabras para quedar en 45 s.

## 2026-12-21 — video largo "Las 12 fronteras más absurdas de América Latina" (para el 22/12): qué mejoró respecto de los centros de datos
- Tema elegido con la regla de la revisión semanal: versión larga de los reels que mejor rindieron (fronteras y conflictos de Latinoamérica) + gancho de calendario (22/12 = 48 años de la noche del Beagle). Primer largo en formato RANKING (cuenta regresiva 12 → 1): da un motivo claro para quedarse hasta el final ("la n.º 1 casi termina en guerra").
- REUSAR REELS EN EL LARGO: produccion/2026-12-21-fronteras/reuse.py toma el params.py de un reel con duraciones falsas, corta la lista de cámaras en tramos (cada 'cut') y devuelve los parámetros del tramo con `off` = su inicio. En make.py: `scr(clave, "2026-12-19-hielo", tramo, duración, o=ov(...))`. 45 tomas de 8 reels (Artigas, Amazonas, Rehenes, Bolivia, Hielo, Quitasueño, Esequibo 1 y 2) se ven bien en apaisado sin tocar los modelos (fov 50 vertical muestra más decorado a los costados). rprev.py hace la hoja de todos los tramos de un reel en 1 minuto.
- Modelo nuevo tools/3d/models/fr.js: HITO (mojón con ojos, patas y franja con los colores de cada frontera; hito() + hAnim() + hPath() para que camine o salte por una ruta) y siete decorados: mapa de América Latina en relieve (_latam.js: Natural Earth 1:50m vía el paquete npm world-atlas + topojson-client; incluye Centroamérica, Belice y la Guayana Francesa) con nombres de países, pines numerados y países que suben; Tiwintza (cerca de 1 km², obelisco, escritura, cuna, 852 minas); Martín García (banco de arena que crece y se pega); Portillos (laptop con mapa y ERROR, tropas, bolsa de dólares); Oyapoque (puente atirantado, barrera, euro, cohete); Beagle (3 islas, flotas, paloma, amanecer); Corte de La Haya (palacio, mazo, Belice partido, balanza).
- Fuente nueva tools/assets/fonts/BitterAtlas-Black.ttf: instancia estática (wght 900) de la Bitter variable, hecha con fontTools.instancer. Con cairo "toy" (FONT_WEIGHT_NORMAL) las fuentes variables salen en su peso más fino: hay que crear la instancia.
- VOZ EN PARALELO: gq.tts usa un solo núcleo (100 %). voz2.py llena la caché aud/bytext de atrás hacia adelante en el otro núcleo: la voz tardó la mitad.
- Exactitud: revisar cada frase contra el texto completo de la fuente, no solo contra el resumen: "sin tratado, sin firma" era falso (el tratado de 1973 ya preveía la unión de Martín García y Timoteo Domínguez).
- Bandera de Ecuador SIEMPRE con escudo (sin él es la de Colombia).

## 2026-12-21 — reel Chile y Malvinas (qué mejoró respecto del anterior)
- Tema sacado de un comentario de IG (pedido del 17/12) y con dos países que ya rindieron (Malvinas 1.158, Danstar 1.414): "un contra" (Chile neutral que ayuda a Inglaterra) + algo prohibido/absurdo (aviones pintados con colores de otro país). Medir si un tema pedido por la audiencia trae más comentarios.
- Exactitud en historia sensible: cada afirmación atribuida en voz o en la etiqueta de fuente (Edwards, Matthei, Balza, Thatcher); se descartó el "radar apagado el 8 de junio" porque solo aparece en resúmenes sin fuente directa.
- Personaje nuevo: cóndor con binoculares (alas = esferas aplastadas; las alas en caja se veían como tablas). Avión de juguete con librea intercambiable (u.liv('uk'|'cl')) + lluvia de pintura en tres colores = efecto "lo pintaron" en un cuadro.
- Transición nueva TACHONES (franjas negras de documento censurado desde lados alternos) y cartel EXPEDIENTE con sello que golpea.
- Mapa: Malvinas de cono_sur.json (sealion) a _malchi.js en un paso; el radar chico del mapa sin su cono 3D (u.beam.visible = s > .5) y un sector plano que barre.
- Parche de cámara sin re-render completo: patch3d.py con dos tramos (gancho y carta) en ~2 min.
- Tiempos con 2 núcleos: voz 1 min, 3D completo 5 min con 4 procesos, parche 2 min, render 3 min, armado 1 min. 44,2 s con 7 frases y ~120 palabras.
- Comentarios 21/12 12:41: 3 respondidos; salteados 2 con insultos.
- Tiempos (2 CPU): voz 50 min (25 con dos procesos), 3D 19 min de video en 85 min con 2 procesos (≈ 0,3 s por cuadro; los tramos de amazonas.js, 0,7–0,9 s), composición 9 min, mezcla y compresión 17 min. Total ≈ 3 h.
- Para no perder el 3D: después de lanzar el render completo, los cambios van solo en escenas.py (parámetros de una escena = se re-renderiza solo esa). Un cambio en el .js del modelo invalida TODAS sus tomas.
- Las pantallas 2D tienen que tener algo desde el primer cuadro (dos casos con 2–3 s vacíos esperando la palabra clave).

## 2026-12-21 — reel Isla Brasilera, PARTE 2 de Uruguay–Brasil (qué mejoró respecto del anterior)
- Parte 2 con la regla 4: el gancho se entiende solo (lugar + conflicto: "ISLA BRASILERA: 1 HABITANTE, 2 DUEÑOS") y el recap de la parte 1 va a los 5,4 s (mapa con el Rincón y el ñandú, paneo a la isla). La primera versión del cartel ("1 SOLO HABITANTE") no tenía conflicto: tools/gancho.py lo marcó y se cambió con un re-render de solo la escena 0.
- Un solo decorado grande (el río) usado en 4 frases con eventos distintos (bandera que cae, aro en la boca, río que se ilumina, candado, incendio, barcos, bote, atardecer) + 2 decorados chicos: menos modelado y el espectador reconoce el lugar. Algo nuevo cada 2–3 s igual.
- Rollo que se despliega sin deformar el texto: mover texture.repeat.y/offset.y junto con la escala del plano.
- Árboles: en escena con casa + personaje, nada de árboles entre la cámara y el protagonista (en la primera prueba los tapaban del todo).
- Fuente con discrepancia (1964 vs 1965) → el guion dice "más de 40 años".
- Tiempos con 2 núcleos: voz 1 min, 3D 5,5 min con 4 procesos, render 3 min, final 1 min. 45,3 s con 7 frases y ~138 palabras.

## 2026-12-23 — reel Campo de Hielo Sur, PARTE 2 (qué mejoró respecto del anterior)
- Parte 2 disparada por noticia (BioBio 22/12) de un tema que ya rindió (parte 1: 1.220 en IG). El gancho junta lo absurdo (Argentina lo SUBIÓ A REDES ella misma) con el conflicto; tools/gancho.py marcó que en 0–3 s faltaba el conflicto en el cartel → "PATRULLA EN HIELO EN DISPUTA" con re-render solo de la escena 0.
- Objeto protagonista nuevo para noticias que salen de redes: CELULAR 3D con la publicación dibujada en canvas (foto, corazón, PUBLICADO) + corazones 3D extruidos que suben. Carteles = notificación push y transición = scroll del feed: el formato visual cuenta la noticia.
- Modelo nuevo copiando el encabezado de hielo.js (utilidades, zorro, andinista, nieve, mapa) en un paso con Python: el zorro de la parte 1 vuelve como hilo de la serie.
- Error a evitar: cámara a la altura de una roca del decorado = mancha marrón 2 s. Mirar SIEMPRE la hoja completa antes del render; arreglado con patch3d (solo la frase) + anchors.py.
- Contador de año: gq.fmt pone punto de miles (1.986); para años, str(round()).
- Tiempos con 2 núcleos: voz 1 min, 3D 6 min con 4 procesos (≈1 s por cuadro por proceso), parche 2 min ×2, render 3 min, final 1 min. 47,8 s con 7 frases y ~120 palabras.
- Hoy 4 corridas arrancaron juntas (15:25–15:43): cada una eligió otro tema por la regla de "en producción", pero conviene revisar el disparador de las tareas programadas (gasta 4 reels de golpe).

## 2026-12-23 — reel Chancay, PARTE 2 de "China en Sudamérica" (qué mejoró respecto del anterior)
- Parte 2 que cambia de país (Neuquén → Perú) con el recap en la frase 2 (antena + piche de noche) y el gancho autosuficiente: lugar nombrado ("CHANCAY, PERÚ: UN PUERTO CHINO") + a los 2,3 s el conflicto con EE.UU.
- Personaje nuevo: PELÍCANO peruano con gorra de capitán (pelican() en chancay.js), sobre un pilote EN EL AGUA delante del barco: en el muelle quedaba tapado por los contenedores del barco. Grúa pórtico reusable crane() con ciclo de carga, ship() portacontenedores, scanner() y truck() con "rayos X".
- Globo nuevo con Natural Earth 1:110m (tools/3d/models/_world110.js, generado con world-atlas en /tmp; LAND + PERU/CHINA/USA). Pos en la esfera de three: u=(lon+180)/360, v=(90−lat)/180 → x=−R·cos(2πu)·sin(πv), y=R·cos(πv), z=R·sin(2πu)·sin(πv); rotation.y positiva muestra más al oeste. Ruta como TubeGeometry con setDrawRange.
- Cartel nuevo PUERTA DE CONTENEDOR (chapa corrugada + barras de cierre), etiqueta tipo precinto con hilo, transición CONTENEDORES que cruzan desde lados alternos y LÁSER DE ESCÁNER dentro de la frase.
- Vista previa con prev.py ANTES del render completo: encontró 6 problemas de cámara (mazo y banderas fuera de cuadro, lupa fuera de cuadro, escáneres invisibles, plano de la plata vacío). Un patch3d de 2 tramos + anchors.py arregló los últimos sin re-render total.
- CUIDADO: hoy arrancaron 4 corridas casi a la vez; al hacer push con conflicto en videos/shorts/index.json, rehacer la lista desde la versión remota y agregar la entrada propia (nunca pisar las de otros).
- Tiempos con 2 núcleos: voz 1 min, 3D 7,5 min con 4 procesos, parche 3 min, render 4 min, final 1 min. 50,2 s con 8 frases y ~125 palabras: largo; la próxima, 7 frases.

## 2026-12-23 — reel Tiwintza, Ecuador dueño de 1 km² en Perú (qué mejoró respecto del anterior)
- Tema de la serie fija "Fronteras raras" sacado del largo de fronteras (que casi no tuvo vistas en YouTube): la investigación ya estaba en fuentes/fronteras-largo.md → investigación en 5 minutos. Reusar así los otros temas del largo (Martín García, Portillos, Oyapoque).
- Modelo nuevo tools/3d/models/tiwintza.js: tres decorados elegidos POR TIEMPO (P.shots [[t,'J'|'M'|'C']]) con cámaras relativas al decorado activo; así un solo SceneClip cambia de escena sin que se vean los otros decorados de fondo. Reusa hito() y la loma del km² de fr.js.
- Comparación de superficie + dato en el mismo decorado: 140 canchas (grilla 10 × 14, 1 unidad = 100 m) que brotan en ondas y después 852 minas con InstancedMesh (6 por cancha) que se desactivan en ola; la última sube girando. Un decorado sirve para dos frases.
- Gancho: la primera cámara estaba demasiado cerca (Hito cortado, sin el km²); abrir lo suficiente para ver personaje + bandera + cerco desde el cuadro 0.
- gq.fmt pone separador de miles: para AÑOS usar str(round(...)) ("1.995" quedaba mal).
- Hoy arrancaron 4 corridas a la vez: chequear en calendario.md el estilo y la SEMILLA de música de los otros reels del día antes del final (Chancay ya usaba seed 431 y Hielo 2 lofi → cambié a trap 441 con solo rehacer el final, 1 min).
- Tiempos con 2 núcleos: voz 1 min, 3D 8 min con 4 procesos (≈1,2 s por cuadro por proceso), render 3 min, final 1 min. 45,9 s con 7 frases y ~135 palabras.

## 2026-12-23 — reel Brasil y las tierras raras, PARTE 1 de "Tierras raras de Latinoamérica" (qué mejoró respecto del anterior)
- Tema que estaba abandonado desde el 21/12 y con 4 corridas arrancando a la vez: se eligió por ser ciencia/tecnología con un "contra" claro (Brasil vs. EE.UU.) y algo absurdo (la única mina que produce ya es de una empresa de EE.UU.). Serie nueva para empujar seguidores.
- Personajes nuevos reusables: capibara minera con casco y linterna (Brasil) y águila de aduana con gorra (EE.UU.); camión volcador de juguete; pepitas facetadas emisivas (nug()).
- Mina a cielo abierto con terrazas = anillos (RingGeometry) + paredes CylinderGeometry abiertas con BackSide: barato y se lee al instante.
- Comparación de reservas con losas (1 losa = 2 M t) que crecen; la torre de Brasil se cubre de plantas = "casi sin explotar".
- Errores atrapados: gq.fmt redondea a entero (37,5 → 38): para decimales, formatear a mano. Carteles 3D entre la cámara y el protagonista: la cámara los atraviesa al moverse; ponerlos DETRÁS del protagonista.
- Con 2 núcleos: voz 1 min, 3D 7 min con 4 procesos, parche 1,5 min, render 3,5 min, final 1 min. 50,4 s con 8 frases y ~125 palabras: largo; volver a ~110 palabras.
- 4 corridas en simultáneo (15:25–15:45): se coordinaron por calendario.md con 50 min entre publicaciones; esta quedó para las ~18:27.

## 2026-12-23 — reel Guatemala–Belice, la carretera de 1859 (qué mejoró respecto del anterior)
- Tema sacado otra vez del largo de fronteras (fuentes/fronteras-largo.md sección 6) + un dato absurdo nuevo (la carretera del art. VII y la cuenta de £50.000 de 1934): investigación en ~10 min.
- Personajes nuevos por país con aves nacionales: QUETZAL (Guatemala) y TUCÁN (Belice), bird(par,'Q'|'T') + bAnim (pull, shake, flap, up, angry). El "tira y afloja" con sogas (setRope entre dos Vector3) muestra el reclamo sin texto.
- Errores atrapados en prev.py antes del render: Guatemala del mismo azul que el mar (no usar azul para países en mapas con agua), árboles entre la cámara y el camino (en decorados de "camino", árboles solo del lado de atrás y arbustos bajos adelante), y el derrumbe del camino visto de costado no se entendía: cámara A LO LARGO del camino, detrás del personaje.
- patch3d solo de la frase 3 (~2 min) en vez de re-render total.
- Ojo: el timeout de 2 min del shell corta los comandos largos (patch3d se cortó): todo lo que dure más, con nohup en segundo plano.
- Con 2 núcleos: voz 1 min, 3D 9 min con 4 procesos, parche 3,5 min, render 3,5 min, final 1 min. 49,8 s con 7 frases y ~120 palabras.

## 2026-12-24 — reel Penco, PARTE 2 de "Tierras raras de Latinoamérica" (qué mejoró respecto del anterior)
- Gancho con "un pueblo votó NO y la aprobaron igual" (algo injusto/absurdo + lugar nombrado en el cartel desde el cuadro 0: "PENCO, CHILE: ¡EL 99 % DIJO NO!"). Contador animado en el cartel del gancho = MAL (a los 0,7 s mostraba "0 %"): en el gancho el número va fijo.
- Personaje nuevo por país: PUDÚ (Chile) con cartel de protesta; pudu()/pAnim()/placard() en penco.js, reusable para cualquier reel de Chile. El cartel conviene colgarlo del cuerpo, no del brazo (con el brazo se iba de costado).
- Papeletas que caen: usar lookAt(cámara) en planos con texto; si giran, se leen al revés ("ON").
- Comparación de votos con grilla de 100 papeletas (99 NO, 1 SÍ): se entiende sola. Expedientes que caen de a uno con X = "lo intentó 5 veces".
- prev.py antes del render atrapó: pudú cortado en el cuadro 0, folders chicos y abajo, barco sin el muelle de EE.UU. Después del render completo, patch3d de 2 frases (~3 min) + anchors.py.
- Con 2 núcleos: voz 1 min, 3D 7,5 min con 4 procesos, parche 3 min, render 3 min, final 1 min. 50,4 s con 8 frases y ~120 palabras: sigue largo; la próxima, 7 frases.

## 2026-12-24 — reel Danstar PARTE 2, la cumbre de energía suspendida (qué mejoró respecto del anterior)
- Parte 2 disparada por noticia de un tema top (Danstar 1.414 en IG): buscar "<tema> + noticia de la semana" encontró dos giros nuevos (cumbre de Vaca Muerta suspendida + embargo judicial) en 10 min.
- Personaje nuevo por país: HORNERO (Argentina) con pañuelo celeste y blanco, hornero()/hAnim() en danstar2.js; junto al pudú (Chile) arman la pareja AR–CL reusable.
- Montañas de fondo con conos: pasar sh=false a mesh() (sin sombras) o salen rayadas (acné de sombra).
- prev.py otra vez atrapó lo grave antes del render (barco fuera de cuadro en el gancho, cámara dentro de la montaña, pudú tapado). Con prev bien hecho no hizo falta patch3d.
- Pendiente para el gancho: barcos vistos de costado y bajos (a la altura del agua), no desde arriba; con la cubierta de frente no se entiende que es un barco.
- Tiempos con 2 núcleos: voz 1 min (x2 por recorte), 3D 10 min con 4 procesos, render 4 min, final 1 min. 51,2 s con 7 frases y ~125 palabras: todavía largo, apuntar a ~110.

## 2026-12-24 — reel Guantánamo PARTE 2, los marines (qué mejoró respecto del anterior)
- Parte 2 de un top de Facebook (Guantánamo 7.248) disparada por la agenda de EFE del día ("EE.UU. aumenta la actividad militar cerca de Cuba"): buscar en las agendas de Infobae/EFE del día da noticias LatAm frescas en 2 búsquedas.
- Tema militar delicado: se contaron los hechos con fuente y quién dice qué (Pentágono "rutina", Cuba "negocia sin presión", demócratas en contra), sin opinar; cierre con pregunta abierta "¿rutina o algo más?".
- Personajes nuevos por país: TOCORORO (Cuba) y ÁGUILA con gorra militar (EE.UU.); lancha de desembarco, helicóptero, Pentágono (cilindro de 5 lados + patio) y Capitolio reusables en guantanamo2.js.
- En 9:16 el ancho visible a 15 u de distancia es ~8 u: para el gancho con dos protagonistas (lancha + personaje) hubo que alejar la cámara a ~20 u y poner al personaje ENTRE la lancha y la cámara pero a un costado, de frente (de espaldas no sirve).
- Carteles 3D grandes (PENTÁGONO, CONGRESO) chocan con la tarjeta de arriba o el subtítulo: si la tarjeta ya lo dice, no hace falta el cartel 3D.
- patch3d en paralelo: copiar primero la caché a la carpeta nueva (a mano) y después lanzar 2 patch3d con tramos distintos; así 4 tramos en ~3 min.
- Con 2 núcleos: voz 2 min (×2 por recorte del guion de 151 a 136 palabras), 3D 7 min con 4 procesos, 2 rondas de patch 3+2 min, render 4 min, final 1 min. 46,2 s con 7 frases: buena duración.

## 2026-12-24 — reel Minas en la frontera de Chile, PARTE 1 de "Fronteras minadas" (qué mejoró respecto del anterior)
- Tema de la lista priorizada (n.º 2, hermano de la Zanja) con gancho de número fuerte + giro ("sacó 180.000… y todavía quedan") y lugar en el cartel desde el cuadro 0. Serie nueva porque los 3 reels anteriores del día eran partes 2.
- Investigación en ~10 min: El Dínamo (incidente y datos técnicos) + CNN Chile (panorama regional, que da la parte 2) + NTN24/MercoPress (cifras oficiales). Cuando dos fuentes no coinciden (¿hubo un muerto?), el dato no va.
- 194 parcelas con InstancedMesh (4 mallas, matrices por cuadro): barato y se ve "muchos" al instante. En vistas desde arriba, sacar las montañas del decorado (tapaban todo).
- Números en el cartel: fijos (194, 160 kg); los contadores van en etiquetas chicas (≈ 179.815 MINAS SACADAS), así nunca se lee "0".
- Sello 3D que choca con el cartel de arriba: ponerlo ADELANTE del protagonista (más cerca de la cámara) y más chico, no más arriba.
- Tiempos con 2 núcleos: voz 1 min, 3D 5 min con 4 procesos, 2 parches de ~30 s, render 4 min, final 1 min. 47,9 s con 7 frases y ~125 palabras.
- Ojo: `make.py render` necesita la lista explícita de escenas (0,2,4,6 y 1,3,5), no "0,2,4..".

## 2026-12-24 — reel Google y el agua de Uruguay (qué mejoró respecto del anterior)
- Tecnología con conflicto y país (regla del 21/12): noticia de la semana (se prendió el 17/12) + la polémica vieja que le da el "contra" (Google vs. uruguayos en la sequía) + giro con dato poco conocido (la celulosa usa 16 veces más). Investigación en 3 búsquedas.
- Personaje nuevo por país: TERO (Uruguay) con tero()/tAnim() en googleuy.js; se suma a pudú (CL), hornero (AR), capibara (BR), tocororo (CU), quetzal/tucán.
- Ojo con nombres de variables: en make.py, las claves de tiempo (globals().update(X)) pisaban colores (CEL, RED) → usar claves de tiempo que no choquen con la paleta (CELU, RPU).
- Pantalla de "video" genérica: un rectángulo rojo con triángulo blanco es el logo de una plataforma; usar otro color/forma.
- En 9:16 los decorados anchos no entran: armarlos en PROFUNDIDAD (lo grande atrás, lo que se compara adelante) y no a lo ancho.
- Agua de una piscina/tanque: el plano del agua tiene que estar por encima del borde o no se ve desde arriba.
- Tiempos con 2 núcleos: voz 1 min, 3D 4,5 min con 4 procesos, 1 parche de 2 min, render 5 min, final 1 min. 42,9 s con 7 frases y ~117 palabras: buena duración.

## 2026-12-25 — reel Beagle 1978, PARTE 1 (qué mejoró respecto del anterior)
- Gancho con fecha del calendario: Navidad + aniversario (la crisis del Beagle fue el 22/12/1978). Tema de la lista priorizada (rivalidad Argentina–Chile) sin necesitar noticia del día; serie nueva porque las series abiertas tenían su parte 2 en otra franja.
- Investigación en 4 búsquedas: BioBioChile (aniversario) + Wikipedia en inglés (Operation Soberanía y Beagle Channel arbitration, con horas y fechas del plan). Cuando las fuentes no coinciden en la hora de la vuelta (18:30 vs. "6 h antes"), el guion dice "a horas".
- Decorado con mar de olas REALES (PlaneGeometry 70×50 con vértices animados + computeVertexNormals por cuadro): barato y los barcos se sacuden siguiendo la ola (derivada de la altura). Reusable para cualquier tormenta.
- Personajes con accesorios de ocasión (gorro de Papá Noel con santa(), gorra militar con cap()) sobre el hornero y el pudú: la misma pareja AR–CL se ve nueva.
- prev.py antes del render atrapó el gancho flojo (buques lejos, personajes chicos). En 9:16 dos barcos proa con proa entran si se ven en V hacia la cámara y la cámara está a ~9 u.
- Tiempos con 2 núcleos: voz 1 min, 3D 6 min con 4 procesos, patch3d de 2 tramos 2 min, render 2 min, final 10 s. 46,5 s con 7 frases y ~125 palabras.

## 2026-12-25 — reel Fronteras minadas PARTE 2, Ecuador–Perú (qué mejoró respecto del anterior)
- Las mejores cifras salen de los informes oficiales al tratado de Ottawa (Art. 7, publicados en apminebanconvention.org, año siguiente) + Mine Action Review: dan minas destruidas, restantes, zonas y plazos con fecha. El giro ("en 2025 Ecuador no sacó ni una") estaba en el informe, no en la prensa.
- Bandera de Ecuador sin escudo = bandera de Colombia: dibujar siempre un escudo simple en el centro.
- Personajes nuevos por país: CÓNDOR (Ecuador) y GALLITO DE LAS ROCAS (Perú) en cenepa.js (condor(), gallito(), bAnim, hat()). Selva barata: jungle() con 3 InstancedMesh (tronco + 2 copas) y treesOn() para poner árboles sobre conos.
- En vistas de paisaje, no poner árboles entre la cámara y la acción: tapan todo en 9:16. Carteles 3D (RÍO CENEPA) lejos de la franja de subtítulos.
- Un cambio de estado (calendario 2009 → 2027) tiene que pasar ANTES de un paneo rápido, o no se ve. Revisar con prev.py el cuadro justo antes del corte.
- Tema triste (muerte en el desminado): solo lo que dice la fuente, niebla que se cierra + bandera a media asta y lazo de luto, sin mostrar el choque.
- Tiempos con 2 núcleos: voz 1 min, 3D 6 min con 4 procesos, patch3d de 3 tramos ~4 min, render 4 min, final 1 min. 49,9 s con 7 frases y ~136 palabras: largo; apuntar a ~115.

## 2026-12-25 — reel Silala (qué mejoró respecto del anterior)
- Día de Navidad sin noticias LatAm frescas con conflicto: se usó la serie fija "Fronteras raras" con un caso cerrado pero absurdo (un país que dice que un río no es un río + un juez que dice que el fallo no decide nada). Investigación en 4 búsquedas (CIJ, Al Jazeera, Univ. de Navarra, Wikipedia); el año de la concesión no coincidía entre fuentes → "hace un siglo".
- Stats al elegir: los reels del 21–24/12 de LatAm con conflicto siguen en 1.100–1.400 vistas; Beagle parte 1 (fecha histórica) arrancó con skip 0,53 a las 3 h → evitar ganchos "históricos" sin objeto ni conflicto actual en el cuadro 0.
- Nuevo: locomotora de vapor que se arma por piezas (lista loco[] con caída escalonada) y agua que corre con ribbon() (CatmullRom + textura con offset); los dos baratos y reusables.
- prev.py antes del render atrapó: llama cortada por el borde y el cartel ¿RÍO? fuera de cuadro en el gancho, letreros del mapa negros (word sin fondo necesita transparent:true), río del mapa tapado por la extrusión (subir el tubo por encima del relieve). Después del render 3D, patch3d de 3 tramos en paralelo (~3 min).
- Tiempos con 2 núcleos: voz 1,5 min, 3D 7 min con 4 procesos, patch 3 min, render 4 min, final 1,5 min. 45,8 s con 7 frases y ~135 palabras.

## 2026-12-25 — reel Isla Portillos (qué mejoró respecto del anterior)
- Elección con datos: Silala (Fronteras raras, caso cerrado pero absurdo) iba 1.249 vistas con skip 0,25 en 3 h, mientras Beagle (histórico sin conflicto actual) quedó en 258 y skip 0,53 → otra "frontera rara" con un absurdo en la primera frase (una invasión con excusa de Google Maps a un país sin ejército). Investigación en 6 búsquedas/lecturas: resumen oficial de la CIJ (fecha del dragado, 3 km², votos), blog de Google (2,7 km), Swissinfo y Semanario Universidad (monto y pago).
- Exactitud: el gobierno de Nicaragua no culpó oficialmente a Google; lo dijo el jefe del dragado → el guion dice "la excusa fue un mapa" y después aclara quién lo dijo.
- Personajes nuevos por país: PEREZOSO (Costa Rica) y GUARDABARRANCO (Nicaragua) en portillos.js, más soldaditos de juguete verdes sin cara (sirven para cualquier "militares en la frontera").
- Cartel nuevo = notificación de celular: encaja con temas de mapas/tecnología y se lee muy bien.
- Ojo JS: `x = plane(...).rotation.x = ...` guarda un número, no el objeto (rompió el render 3D a la mitad). Y si par3d falla, matar los node que quedan corriendo antes de relanzar.
- Ojo en anims: zAnim/gAnim fijan position.y → para personajes sobre un podio usar la opción base.
- Tiempos con 2 núcleos: voz 1,5 min (x2 por recorte), 3D 21 min con 4 procesos (8 decorados con selva instanciada: más lento que los anteriores), patch 2 tramos ~5 min, render 4 min, final 1 min. 51,7 s con 8 frases y ~140 palabras: largo; volver a 7 frases y ~120 palabras.

## 2026-12-25 — reel Itaipú, vence el precio (qué mejoró respecto del anterior)
- Tema con fecha concreta cerca (31/12) + decisión unilateral reciente (ANEEL 16/12) + giro con precedente (2022, "hecho consumado"): actualidad LatAm con un "contra" claro sin necesitar noticia del día. Investigación en 5 búsquedas/lecturas; cuidado con las fechas falsas de las barras laterales de Última Hora (la nota "30 % menos" era de 2025 y la de "hecho consumado", de 2022).
- Exactitud: no mezclar la tarifa de ANEEL (repasse 17,66 → 12,76) con el CUSE del acuerdo (19,28); el guion da el porcentaje y no compara cifras de distinta base.
- Nuevo: cartel FACTURA DE LUZ (ticket dentado), CORTINA DE AGUA como transición, focos instanciados con setColorAt para un "87 de 100", dam() y tower()/setTower() reusables en itaipu2.js.
- prev.py atrapó: sello visible 0,02 s por tiempos mal elegidos (marcar los eventos sobre la palabra que los dice, no sobre la frase siguiente) y un fallTo con t0 equivocado. Después del render 3D, patch3d de 3 tramos (~3 min) para cámaras que dejaban el objeto bajo los subtítulos: si el objeto queda bajo, BAJAR el punto de mira.
- patch3d: el último tramo no puede usar TOTAL (no está en globals); pasar el número.
- Tiempos con 2 núcleos: voz 1 min (x2 por recorte de 50,6 a 43,8 s), 3D 7 min con 4 procesos, patch 3 tramos ~4 min, render 4 min, final 1 min. 47,3 s con 7 frases y ~125 palabras.

## 2026-12-26 — reel Beagle 1978, PARTE 2 (qué mejoró respecto del anterior)
- Parte 2 de una parte 1 floja (498 vistas, skip 0,51): se hizo igual (estaba prometida) pero con gancho de número + conflicto de identidad que funciona solo ("el 82 % de los argentinos votó que estas 3 islas son de Chile") en vez de fecha histórica; el recap va en la frase 2 y "PARTE 2" recién a los 3,3 s. Medir si el gancho con número rescata un tema histórico.
- Investigación en 4 búsquedas/lecturas (Wikipedia en inglés del referéndum y de la mediación + Los Andes 1/12/2024). El giro más fuerte (Senado 23–22) y el de las 12 millas estaban en la nota de aniversario, no en la enciclopedia. Fecha de llegada de Samoré dudosa (25 o 26/12) → no se dijo.
- Nuevo: urna con boletas que caen (planos con textura y caída en bucle), hemiciclo de 46 bancas con InstancedMesh + setColorAt para un conteo que se enciende banca por banca, balanza de dos platos, calendario de años que se dan vuelta (ocultar la hoja a los 90° o se ve el texto espejado).
- Mapa en vertical: con la cámara del lado de la tierra mirando al mar, el Atlántico queda "arriba" en la pantalla y un semicírculo de zona marítima entra entero en 9:16 (pero el mapa necesita etiquetas para leerse).
- prev.py atrapó 6 problemas antes del render (urna tapando las islas, lapiceras sobre el título del acta, recap cortado) y los stills con 2D otros 3 (etiqueta bajo el cartel, sello cortado, balanza cortada) → patch3d de 3 tramos + anchors.py. Una etiqueta 2D fija en y=1330 tapaba el "82 %" de la urna: revisar las etiquetas de abajo contra el objeto del gancho.
- Tiempos con 2 núcleos: voz 1 min, 3D 5 min con 4 procesos, patch 4 min, render 4 min, final 1 min. 47,0 s con 8 frases y ~135 palabras.

## 2026-12-26 — reel Google y el agua de Santiago, PARTE 1 de "La sed de la IA" (qué mejoró respecto del anterior)
- Elección con datos (IG 22–26/12): lo que pasó las 1.000 vistas fue LatAm con conflicto y fecha (Itaipú 1.176, Silala 1.107) y la tecnología con conflicto local (Google en Uruguay 1.063); los históricos y la parte 2 de minas quedaron en 190–440. → tecnología + agua + vecinos vs. empresa en Chile, con noticia fresca (denuncia del 17/12) y serie nueva.
- Investigación en 5 lecturas: El Desconcierto (dos notas: 25/10 y 17/12/2026) tenía casi todo; el 169 l/s se confirmó en CIPER (2020) y la fecha del fallo en BioBio. La postura de Google salió de su propio blog (agua de Aguas Andinas); siempre buscar la versión de la empresa aunque no responda a la prensa.
- Nuevo: corte de suelo con acuífero (aquifer(): caja con textura de capas en la cara frontal + banda azul que baja). Ojo: el pasto del decorado tapa el subsuelo → en el decorado del corte, el suelo solo detrás de la caja y un piso oscuro abajo.
- Nuevo cartel "medidor de agua" con caudalímetro y LEDs; transición "persiana de servidor" (lamas con LEDs desde el centro): baratas y se leen bien.
- Sellos 3D (FRENADO, DENUNCIA) cerca de la cámara tapan medio cuadro: ponerlos sobre el objeto, más chicos, y apagarlos cuando la cámara se va.
- Si una sesión de Bash se corta por tiempo, mata los procesos hijos (patch3d se cayó): correr renders largos siempre con nohup en segundo plano.
- Tiempos con 2 núcleos: voz 1 min, 3D 7,5 min con 4 procesos, patch 3 tramos ~5 min, render ~1,5 min, final 1 min. 51,7 s con 8 frases y ~145 palabras: largo; volver a ~120.

## 2026-12-26 — reel Campo de Hielo Sur, PARTE 3 (qué mejoró respecto del anterior)
- Elección con datos (IG al 26/12): las partes 2 de temas con noticia (Hielo Sur 2: 1.205; Chancay: 1.138; Danstar 2: 1.232) rinden; Google Chile parte 1 iba 467 con skip 0,23 a las 3 h. Se cumplió una promesa de cierre ("si Chile manda la nota, sale la parte 3") apenas pasó: buscar en cada corrida si se cumplió alguna promesa pendiente de calendario.md.
- Gancho con absurdo y número chico ("una carta de protesta por una caminata de 4 días") + giro verificable ("el acuerdo no habla de patrullas"), sin opinar: las dos posturas (Chile: había que avisar; Gendarmería: patrulla siempre).
- Humor visual para una idea abstracta: "el espíritu del acuerdo" = fantasmita con banda 1998 que sale del libro y se desinfla cuando la lupa encuentra "PATRULLAS: 0". Funciona mejor que un sello.
- hielo3.js se armó pegando bloques de hielo2.js, beagle2.js y googlecl.js con un script (ojo: copiar el bloque COMPLETO de cada función; faltó la última línea de hAnim y dio "Unexpected end of input"; probar con node -e "import('./x.js')").
- Solapa de sobre: girarla con rotación +x (hacia atrás); con −x la punta queda delante de la carta.
- Tiempos con 2 núcleos: voz 1 min, 3D 6 min con 4 procesos, patch 2 tramos 4 min, anchors 1,5 min, render 3 min, final 1 min. 44,2 s con 7 frases y ~120 palabras: buena duración.

## 2026-12-26 — reel Lula invita a Villarruel y no a Milei (qué mejoró respecto del anterior)
- Elección con datos (IG al 26/12): Google Chile parte 1 llegó a 1.239 (skip 0,30), Itaipú 1.293 y Silala 1.277; Belice 721, Hielo Sur 3 575 a las 3 h. → conflicto entre países de LatAm con noticia de la semana y nombres propios (Argentina–Brasil), con un "absurdo" en la primera frase (invitan a la vice y no al presidente). Tema político: hechos con fuente y las dos respuestas (Milei/Quirno), sin opinar; los presidentes son animales (hornero/carpincho), nunca personas.
- Investigación en 7 búsquedas/lecturas: Infobae (balance del 25/12) tenía la cronología; Ámbito, Perfil y Hoy Día, la invitación y las respuestas; el comercio salió de INDEC vía Perfil (cálculo propio por día). Se descartó "inédito en 200 años" (una sola fuente) y el estado del embajador argentino (versiones distintas).
- Bug nuevo: InstancedMesh (monedas, confeti) desaparece por frustum culling si las matrices se mueven lejos del origen → frustumCulled = false.
- Cuadro 0: la tarjeta 3D GRANDE y de frente, cerca de la cámara, funciona como objeto protagonista que ya cuenta el tema (INVITACIÓN · ASUNCIÓN 5 ENE).
- Cartel nuevo = tarjeta de invitación que se abre en vertical; transición ALFOMBRA ROJA; etiquetas PULSERA VIP.
- Tiempos con 2 núcleos: voz 1 min, prev 2 vueltas, 3D 8 min con 4 procesos (1.441 cuadros), stills 2 min, render 4 min, final 1 min. Sin patch3d (se corrigió todo en prev.py antes del render 3D). 47,9 s con 8 frases y ~130 palabras.
- thumb_offset en IG = 400 ms (la tarjeta de frente se ve mejor antes de que vuele).

## 2026-12-26 — reel EE.UU. bloquea a Cuba y es su principal proveedor (qué mejoró respecto del anterior)
- Elección con datos (IG al 26/12): Guantánamo (EE.UU.–Cuba) fue de lo mejor en IG y FB; tema del día de EFE con paradoja de una frase ("te bloqueo… y te vendo más que nadie") y números oficiales (Censo, EIA, Banxico). Lula–Milei iba 235 de alcance a las 3 h: medir si una paradoja económica rinde más que una interna política.
- Investigación en 4 lecturas: Portafolio/EFE (26/12) tenía cifras de ene–oct; BBC Mundo (14/10) las posturas (Depto. de Estado, Díaz-Canel, Piñón). Se evitó relación causal no dicha por las fuentes ("y México le vendió 97 % menos", no "por eso").
- Metáfora visual del gancho: cadena con boyas cruzando el estrecho + candado "EMBARGO 1962" que se abre cuando dice "y este año…": un solo objeto explica la paradoja.
- Bugs: crate() hecho con mallas sueltas dejaba las bandas flotando (hay que agruparlo); con rotation.y = +π/2 un barco que mira a +x apunta a −z (para ir hacia la cámara, −π/2); objetos cerca de la cámara (cadena, columna) tapan el cuadro: ponerlos detrás o de un solo lado.
- Tiempos con 2 núcleos: voz 1 min (x2 por recorte de 53 a 49 s), prev 3 vueltas, 3D 6,5 min x2 (se rehizo completo tras la hoja de cuadros), render 4 min, final 1 min. 49 s con 8 frases y ~120 palabras.

## 2026-12-27 — reel La sed de la IA, PARTE 2 (TikTok en Ceará) (qué mejoró respecto del anterior)
- Elección con datos (IG al 27/12): Google Chile parte 1 llegó a 1.257 → se hizo la parte 2 en la primera corrida del día (la serie más fuerte pendiente). Brasil + empresa china + agua + EE.UU. bloqueando chips: conflicto de tres lados en una sola historia.
- Investigación en 6 lecturas: Intercept Brasil (permiso 7 veces mayor y 16/21 años de emergencia), O Povo (postura del gobernador), Bloomberg vía Bloomberg Línea (chips y préstamo). Los montos en reales no coinciden entre fuentes (R$ 50.000 M/200.000 M): no se dijeron.
- Bug: un parámetro llamado "cam" en P quedó pisado por la lista de cámara (P["cam"]) y el camión nunca entraba → no usar "cam" como nombre de parámetro.
- Segunda línea del cartel en celeste o jade sobre cobalto no se lee: amarillo o crema sobre fondos oscuros.
- Nuevo: pared de calendarios que se ponen rojos con contador (16 de 21) = un dato de frecuencia hecho imagen en el gancho; molino eólico, cisterna de placa, camión cisterna, caja de agua azul, chip, banco.
- Tiempos con 2 núcleos: voz 1 min (x2 por recorte de 56 a 52 s), prev 3 vueltas, 3D 6,5 min con 4 procesos, patch 1 tramo 3,5 min, render 3 min, final 1 min. 52,7 s con 7 frases: todavía largo; apuntar a ~115 palabras.

## 2026-12-27 — reel Malvinas 2026, PARTE 1 (Burnham en Navidad) (qué mejoró respecto del anterior)
- Elección con datos (IG al 27/12): lo que pasa las 1.150 vistas sigue siendo LatAm con conflicto y nombre propio (Minas Chile 1.414, Itaipú 1.295, Silala 1.278, Google Chile 1.263, Hielo Sur 3 1.243); Malvinas ya rindió 1.158 → noticia de la semana (mensaje del 24/12) + número fuerte (1.513 a 3) + serie nueva con parte 2 prometida.
- Investigación en 6 búsquedas/lecturas: MercoPress (resumen del 26/12) dio la pista; Ámbito tenía la cita y el plan del puerto; Conclusión, la frase de Milei; el 1.513–3 se confirmó en NPR. Se evitó decir que Burnham "nombró el petróleo": el guion dice "apoyo para explotar sus recursos, justo donde avanza un proyecto de petróleo".
- Nuevo: televisor retro con pantalla de textura y barras de voz animadas (sirve para cualquier "mensaje/discurso/video" sin mostrar a la persona); pila instanciada de papeletas que crece hasta el número real; cartel PANTALLA DE VIDEO y transición CAMBIO DE CANAL.
- prev.py atrapó: marco del televisor hecho con un toroide de 4 lados (queda en rombo: usar cajas), bandera tapada por el televisor (se lo hace volar antes del dato), plataforma petrolera detrás del pueblo que parecía en tierra (ponerla en el agua con mar delante). gancho.py: el cartel del cuadro 0 decía "le habló a Malvinas" (sin conflicto) → se cambió a la cita «SEGUIRÁN SIENDO BRITÁNICAS» y se re-renderizó solo la escena 0 (render 0 + final: 3 min).
- Tiempos con 2 núcleos: voz 1 min x2, prev 4 vueltas, 3D 5,5 min x2 con 4 procesos, stills 2 min, render 2,5 min, final 1 min. 51,6 s con 7 frases y ~140 palabras: largo; apuntar a ~115.

## 2026-12-27 — reel EE.UU. vs. Colombia: ¿ataque o rescate? (qué mejoró respecto del anterior)
- Elección con datos (IG al 27/12): LatAm con conflicto entre países sigue en 1.150–1.400 (Minas Chile 1.414, Itaipú 1.295, Silala 1.278, Hielo Sur 3 1.266); Cuba–EE.UU. 703. Las dos series del día ya tenían parte publicada → video suelto con "contra" claro y absurdo de una frase (las dos versiones oficiales se contradicen sobre los mismos 3 hombres), noticia de la semana (MercoPress/EFE 22/12).
- Investigación en 4 lecturas: MercoPress (las dos versiones + WOLA + totales), Cambio (edades, Polar Chile, Tumaco), El Espectador/EFE (términos exactos del Comando Sur, conteo de WOLA al 11/12, posturas). Cada dato se atribuye a quien lo dice; "narcoterroristas" entre comillas; no se dijo quién miente.
- Formato nuevo "dos versiones": carpeta de expediente con pestaña de color por país, que entra desde el lado de ese país; el gancho es la carpeta partida en diagonal. Encaja con cualquier tema de "versiones encontradas".
- Visor de cámara (REC) en 2D para "video publicado por X" sin mostrar el video real.
- Bug: patch3d con TOTAL en el rango falla (NameError): pasar el número (ya estaba anotado; repetido).
- Tiempos con 2 núcleos: voz 1 min, prev 2 vueltas, 3D 6 min con 4 procesos, patch 1 tramo 3 min, stills 2 min, render 3 min, final 1 min. Todo en ~35 min desde el guion. 51,3 s con 8 frases y ~125 palabras.

## 2026-12-27 — reel Gripen vs. F-16: Sudamérica elige bando en el cielo (qué mejoró respecto del anterior)
- Elección: las dos series del día ya tenían parte publicada y mañana van dos partes prometidas → video suelto con "un bando contra otro" a escala continental (Suecia vs. EE.UU. eligiendo proveedores) y noticia de la semana (Brasil +16 Gripen el 18/12). Medir si defensa/armas rinde como fronteras.
- Investigación en ~8 búsquedas/lecturas: Rio Times (monitor de defensa semanal) dio la pista; The Aviationist, Breaking Defense, La Capital y El Peruano, los números. Cálculo propio del precio por avión dicho como "dividiendo cada contrato" (los contratos incluyen más que los aviones).
- Nuevo: gripen() y f16() de juguete reutilizables con parts para armar pieza por pieza; mapa de Sudamérica pintado por bandos (GEO de _sudamerica.js con SC .34 entra entero en vertical con cámara a 30 de altura); ring de boxeo como metáfora de licitación.
- prev.py atrapó: mapa demasiado cerca, balanza cortada (en vertical el ancho útil es ~±8 a 29 de distancia: achicar el objeto, no alejar la cámara), escena de Argentina vacía 3 s (los objetos tienen que estar desde el corte: arrancar la animación antes del corte).
- Bug: sfx con "riser_short" en t<0,5 rompe gq.mix_audio (empieza 0,5 s antes): no poner risers al principio.
- Tiempos con 2 núcleos: voz 1 min, modelo nuevo desde cero ~15 min, prev 4 vueltas, 3D 5,5 min con 4 procesos, patch 1 tramo 1,5 min, render 4 min, final 1 min. 47,2 s con 8 frases y ~115 palabras: buena duración.

## 27/12 21:41 — Milla 200
- Tema de Cono Sur sin noticia fresca de "país contra país": Argentina vs. flotas extranjeras (milla 200) con datos de la semana (Prefectura 18/12, Pescare 25/12) y un giro de hace un año. Medir contra los de Chile–vecino.
- gq.mix_audio falla si un efecto con preroll (riser_short) cae antes de t=0,5 s: no poner risers en el arranque.
- El cartel del gancho tiene que nombrar el país desde el cuadro 0 ("FRENTE A ARGENTINA"), no recién a los 4 s.
- YouTube: la cuota diaria de Windsor se agota a la noche; si hay comentarios de YouTube para responder, conviene hacerlo en la corrida de las 12:41.

## 31/12 09:41 — Perú F-16 y la «piconería» de Chile (cazas, parte 2)
- Elección con datos (IG al 31/12): Gripen vs. F-16 es el récord del canal (3.368, skip 0,23) → defensa/armas entre vecinos rinde; Malvinas 2026 parte 1 (552, skip 0,50) y La sed de la IA parte 2 (177) no pasaron las 1.000 → sus partes prometidas no se hicieron. 28–30/12 no hubo corridas.
- Ángulo: compra peruana + frase de un general sobre Chile ("piconería") = Perú vs. Chile con una palabra rara que da curiosidad; el giro (EE.UU. presionó y renunciaron 2 ministros) salió de una nota vieja de BioBio (23/4) que apareció en la búsqueda.
- Guion de 140 → 120 palabras para bajar de 59 a 52 s: todavía largo. Apuntar a ~105 palabras para quedar en 47 s.
- Nuevo: cartel PLAN DE VUELO (tablilla con pinza), transición PISTA, mira de radar; pudú que se pone colorado con globo ¡HMPF! (sirve para cualquier "celos/enojo" de un país).
- prev.py atrapó otra vez objetos en los bordes (en vertical a ~12 de distancia el ancho útil es ±3): poner los personajes a ≤3 del centro de la escena.
- Bug evitado: un cartel 3D del gancho que queda visible cuando la cámara vuelve a la escena del cierre (ocultarlo por tiempo).
- Tiempos con 2 núcleos: voz 1 min x3, modelo ~15 min, prev 2 vueltas, 3D 7,5 min con 3 procesos, patch 2 min, render+final ~6 min.

- 31/12 (corrida 12:41): Itaipú parte 2 con gancho de fecha ("desde mañana… sin precio") y apertura de Año Nuevo (fuegos artificiales instanciados en la escena 3D, almanaque que pasa a 1 ENERO). Novedad de formato: dato "giro" con cuenta de la factura (baja el precio pero sube la factura por +90 % de potencia). Medir contra la parte 1 (1.297). Ojo en comentarios: una respuesta de YouTube se escribió con un dato sin verificar y se reemplazó; responder solo con datos que estén en fuentes/.

## 31/12 15:41 — Argentina sin submarinos y la oferta de Brasil (submarinos, parte 1)
- Elección con datos (IG al 31/12): Perú F-16 parte 2 iba 1.488 en ~5 h y Gripen vs. F-16 es el récord (3.380): defensa entre vecinos del Cono Sur rinde → serie nueva de defensa (submarinos) con Argentina vs. Brasil y un número de contraste fuerte (0 vs. 4 + uno nuclear).
- Honestidad en pantalla: "AUTORIZAR NO ES COMPRAR" y "PROPUESTA DE JUNIO 2026 · NO HAY ACUERDO" para no exagerar lo que dicen las fuentes.
- ARA San Juan (44 muertos) mostrado con respeto: boya-memorial y 44 farolitos, sin mostrar el hundimiento.
- Nuevo: diorama del mar en corte (agua translúcida con objetos adentro) + silueta punteada = "lo que falta"; cartel PANTALLA DE SONAR, transición PING DE SONAR.
- prev.py/stills: en vertical el cartel tapa del 13 % al 28 % de la pantalla: un personaje "arriba del agua" queda tapado → ponerlo bajo el cartel (35 %+). Carteles 3D altos (ITAGUAÍ) chocan con la etiqueta de serie: no poner texto 3D arriba.
- Guion de 115 palabras = 45,7 s: la duración ideal.
- Tiempos con 2 núcleos: voz 1 min, modelo nuevo ~15 min, prev 3 vueltas, 3D 4,7 min con 3 procesos, patch 3 tramos 6 min, render ~5 min, final 1 min.

## 31/12 18:41 — Red espacial china en Latinoamérica (video suelto)
- Elección con datos (IG al 31/12 ~19 h): Perú F-16 parte 2 iba 1.734 en 8 h (defensa entre vecinos sigue arriba), Submarinos parte 1 692 en 2,5 h, Itaipú parte 2 solo 146 en 5 h (¿Año Nuevo? ¿segunda parte sin novedad visual?). Los 3 del día eran geopolítica → este fue el de ciencia/tecnología, pero con conflicto (China vs. EE.UU.) y en Latinoamérica, con noticia de 2 días (informe del Pentágono del 29/12) y un número de récord (99 lanzamientos).
- Investigación en ~7 lecturas; el informe del Pentágono no nombra sitios ni cantidades → el "11 sitios en 5 países" se atribuye al comité de la Cámara (feb. 2026) y el mapa dice "UBICACIONES ILUSTRATIVAS". En Chile se agregó el motivo oficial de la cancelación para no decir que fue solo por EE.UU.
- Nuevo: eagle() con binoculares (EE.UU. que mira, sirve para cualquier tema de vigilancia), grilla de 99 cohetes que despegan en ola (número hecho imagen), haz de puntos rojo/verde entre antena y satélite/Luna (seguimiento vs. ciencia), sello CANCELADO que cae.
- Bugs: un nombre de lista (ADV) pisó un tiempo del guion con el mismo nombre → no reusar nombres de X para listas; los materiales de ExtrudeGeometry con [top, lado] son arrays (aplanarlos antes de cambiar colores).
- prev.py/stills atraparon: carteles 3D con texto (CERRO VENTARRONES) chocan con subtítulos o con el cartel de arriba → mejor el nombre del lugar en una etiqueta 2D; etiquetas a y=610 cuando el objeto importante está en el 60–75 %.
- Tiempos con 2 núcleos: voz 1 min, modelo nuevo ~15 min, prev 3 vueltas, 3D 5,5 min con 3 procesos, patch 2 tramos ×2 (≈4 min), render ~6 min, final 1 min. 47,3 s con ~110 palabras.

## 31/12 21:41 — EE.UU. bombardeó La Habana (video suelto)
- Elección con datos (IG al 31/12 ~22 h): defensa entre vecinos sigue arriba (Perú F-16 1.837, Submarinos parte 1 1.266 en 3 h; Gripen 3.387). Los días 28–30 sin corridas dejaron sin cubrir la noticia más grande de la región (ataque de EE.UU. a La Habana del 28/12): se eligió por actualidad + paradoja de una frase ("bombardea y dice que hablan todos los días"). Medir: publicado a las 22 h de Nochevieja (esperable bajo).
- Investigación en ~8 lecturas: La Nación (32 bombas, F-35, astillero, "desde Bahía de Cochinos"), EFE (ruptura), Diario Libre/Infobae (las dos versiones del 30/12), El Ancasti/Ámbito (Brasil y México). Se descartó la cifra de heridos (fuentes distintas) y el apoyo de Colombia (una sola fuente).
- Nuevo: cable de teléfono entre dos personajes como metáfora de "hablan / no negocian" (TubeGeometry rehecha cada cuadro entre las posiciones de mundo de los tubos); F-35 de juguete; bombas en fila + boom() reutilizable; cartel CABLE URGENTE.
- prev.py atrapó: personajes en los bordes (otra vez: ±1,5 a 14 de distancia), jets que cruzaban antes de que cayeran las bombas (el vuelo tiene que durar lo que dura la frase), hojas de almanaque espejadas al girar 180° (girar 90° y ocultar).
- Tiempos con 2 núcleos: voz 1 min, modelo nuevo ~15 min, prev 2 vueltas, 3D 5 min con 3 procesos, patch 1 tramo 1 min, render ~4 min, final 1 min. Todo en ~80 min desde que empezó la corrida.

## 01/01 09:41 — Submarino nuclear de Brasil (submarinos, parte 2)
- Parte 2 prometida, hecha aunque no había stats nuevas (parte 1: 1.266 en 3 h). Gancho con paradoja ("nuclear… sin bomba atómica") y número de escala (100 m = cancha).
- Honestidad: datos de diseño en condicional ("pesaría", "podría quedarse meses"); la "presión de EE.UU." atribuida a medios brasileños; tubos de uranio a escala real (el de 0,7 % casi no se ve, y eso es el punto).
- Nuevo: BARRAS DE CONTROL como transición, PANEL DE REACTOR como cartel, tortuga que carga el submarino = "se atrasó" (sirve para cualquier proyecto demorado), chanchito que se vacía = "falta de plata".
- Bug: texturas apiladas de almanaque: la de adelante tiene que ser la PRIMERA (z invertido), si no se ve el último año desde el principio.
- Tiempos con 2 núcleos: voz 1 min, modelo nuevo ~15 min, prev 3 vueltas, 3D 5,3 min con 3 procesos, patch 1 tramo 1 min, render ~3,5 min, final 1 min. Total ~35 min desde que empezó la corrida.

## 01/01 12:41 — Un año sin Maduro (PARTE 1, serie nueva)
- Elección con datos (IG al 1/1): defensa entre vecinos arriba (Gripen 2.917 de alcance, Perú F-16 1.892, Submarinos 1 1.236, Submarino nuclear 1.147 en 3 h); Cuba de Nochevieja quedó en 180. Ya había un reel de defensa hoy → geopolítica de actualidad con "contra" clarísimo (EE.UU. vs. Venezuela) y paradoja de una frase ("se lo llevó preso… y reconoció a su vice"), en el día que EFE publicó la cronología del aniversario (3/1). Medir contra los de Cono Sur: Venezuela no es Cono Sur, pero es la noticia más grande del año en la región.
- Serie pensada para 2 días seguidos con el aniversario en el medio (parte 2 = petróleo, mañana).
- Investigación en ~6 lecturas: EFE (cronología), La Gaceta (plazo constitucional y elecciones), Wikipedia (2026 in Venezuela). Descartadas las cifras de presos (tres números distintos) y de muertos de los terremotos (920 vs. 6.509): ni una de esas va en un reel hasta confirmarlas con otra fuente.
- Personajes reales como aves inventadas: turpial (ave nacional) con banda tricolor = gobierno; turpial con gorra blanca = oposición; el preso es un muñeco genérico con banda dentro de una jaula colgada de un helicóptero (la acción del cartel se ve desde el cuadro 0).
- prev.py atrapó: helicóptero tapado por el cartel (en vertical, lo que cuelga tiene que estar entre el 30 y el 60 % de la pantalla), textos 3D detrás de columnas (poner el cartel delante, z mayor), globos que se salen por el borde con cámara cerrada (x ≤ 1 a 9 de distancia).
- Tiempos con 2 núcleos: voz 1 min, modelo nuevo ~15 min, prev 2 vueltas, 3D 6,3 min con 3 procesos, patch 1 tramo ~1 min, render ~4,5 min, final 1 min. Publicado a los ~85 min de empezar.


## 01/01 15:41 — Ley de chips EE.UU.–China (video suelto)
- Elección con datos (IG al 1/1 ~16 h): Perú F-16 2.247, Submarino nuclear 1.519, Submarinos 1 1.459, Red china 1.194; Venezuela parte 1 solo 357 en 3 h (skip 0,34) → fuera del Cono Sur rinde menos aunque sea noticia grande. Con 2 de geopolítica hoy, este fue el de tecnología con conflicto (EE.UU. vs. China) y noticia del día exacto (la ley entra en vigor el 1/1 sin firma del presidente = paradoja de una frase). Medir contra Red china (1.194).
- Investigación en ~5 lecturas: Infobae 31/12 (contenido de la ley), teleSUR 24/12 (331–0, respuesta china, 69 %), Univision 27/12 (cita de Trump a NBC, segunda fuente de la fecha). Se descartó la cita "no es necesaria" (una sola fuente, vía CBS) y se usó la de NBC, confirmada.
- Nuevo: panda = China (personaje reusable), barrera de estacionamiento como "prohibido", hemiciclo de 331 bancas que se prenden (número hecho imagen), escáner de aeropuerto = contrabando, fila de 10 imanes con 7 rojos = porcentaje.
- prev.py atrapó: en vertical el ancho visible a 11 de distancia es ±2,9 → personajes a ±4 quedan afuera (poner todo dentro de ±2,5 o alejar la cámara); toros dorados en fila se leen como "888"; sellos grandes tapan el nombre de la caja (sello chico en la esquina); dos filas de objetos iguales se tapan (cámara alta).
- Tiempos con 2 núcleos: voz 1 min, modelo nuevo ~15 min, prev 4 vueltas, 3D 5 min ×2 (se re-renderizó completo tras cambiar cámaras), render ~5 min, final 1 min.

## 01/01 18:41 — El Cristiano, Brasil–Paraguay (video suelto)
- Elección con datos (IG al 1/1 ~19 h): defensa entre vecinos sigue arriba (Perú F-16 2.278, Submarino nuclear 1.549, Submarinos 1 1.480, Itaipú 2 1.254, Red china 1.198); fuera del Cono Sur bajo (Venezuela 548 en 6 h, chips 146 en 2,5 h). Se buscó Cono Sur con objeto absurdo: un cañón hecho con campanas de iglesias que Brasil guarda hace +150 años (apareció como dato lateral en la nota de Itaipú de Istoé). Ojo: la novedad es del 4/12 (promesa de Lula), no de esta semana → medir si "absurdo + Cono Sur" alcanza sin noticia del día.
- Datos dudosos descartados: año de captura (1868 UH vs. 1870 Wikipedia) → "en la Guerra de la Triple Alianza"; 80 t de Falcón; la promesa de Lula se atribuye a Paraguay ("según Paraguay") porque no hay cita directa de Lula.
- Nuevo: pájaro campana (ave nacional de Paraguay) como personaje de Paraguay, tucán con banda verde = Brasil; campanas que se funden en el cañón (la acción del cartel desde el cuadro 0); placa de bronce con cadenas como cartel.
- prev/stills atraparon: globos 3D a y>3,5 chocan con la placa de arriba; carteles 3D con texto (MONTEVIDEO, CANCILLERÍA) a la altura de las etiquetas de abajo → no poner texto 3D en el 65–75 % de la pantalla; texto sobre fachadas con columnas: ponerlo delante de todo (z) o en el frontón.
- Tiempos con 2 núcleos: voz 1 min, modelo nuevo ~15 min, prev 2 vueltas, 3D 6 min con 3 procesos, patch 2 tramos ~5 min, render ~4 min, final 1 min. Publicado a los ~62 min de empezar.

## 01/01/2027 21:41 — Chile F-35 (Cazas parte 3)
- Defensa en Sudamérica sigue arriba en IG (Gripen 3.452, Perú F-16 2.290, submarino nuclear 1.563, submarinos AR 1.481) frente a chips EE.UU.–China (281) y Cuba (250): se eligió seguir la serie de cazas con Chile como protagonista.
- En vertical, un avión de perfil no entra entero: ponerlo a 3/4 mirando a cámara y apuntar la cámara al avión (no al centro del decorado). Un medio cilindro como techo de hangar quedó delante de todo: revisar siempre el primer preview de cada decorado.
- Cuando no hay contrato ni noticia dura, el cartel del gancho igual puede ser una acción atribuida ("SE PREPARA", dicho por la FACh) y aclarar en pantalla "no hay compra firmada".
