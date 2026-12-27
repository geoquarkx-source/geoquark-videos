# GeoQuark — Guía de producción automática

Canal de videos animados de **geopolítica y ciencia/tecnología**, en español neutro para Latinoamérica.
Dueño: Baltasar. Marca: GeoQuark (logo en `tools/assets/logo_perfil.png`).

## Cuentas (Windsor.ai)
- Instagram: cuenta `17841467897511839` (geoquark) → acción `create_video_post` (siempre `is_ai_generated: true`, `share_to_feed: true`).
- Facebook: página `1528206300373932` (GeoQuark) → acción `create_reel` (vertical 3–90 s).
- YouTube: cuenta `196005` → acción `upload_video`. **Límite del plan gratis: 1 subida por día** (se renueva a la medianoche del Pacífico = 05:00 Argentina).
- Los videos se suben primero a este repo (`videos/`) y se publican desde el link crudo:
  `https://raw.githubusercontent.com/geoquarkx-source/geoquark-videos/main/videos/<archivo>.mp4`

## Calendario (pedido de Baltasar, 13/12/2026)
- **5 reels por día** en Instagram + Facebook, separados en el día (≈ 09:40, 15:40, 17:40, 19:40, 21:40 hora Argentina). Nunca dos juntos.
- **1 video largo por día en YouTube, de ~23 minutos o más** (motor `tools/longform3.py`, ejemplo `produccion/2026-12-16-marte/make.py`; antes longform.py/longform2.py). Pasar de 8 minutos habilita anuncios a mitad del video.
- YouTube con el plan gratis de Windsor admite **1 subida por día** y la usa el video largo. Los Shorts solo se suben si Baltasar pasa a un plan pago (si `upload_video` da error de cupo, no insistir y dejarlo anotado).
- Cada noche, mail a **Baltasarmcaspani@gmail.com** con estadísticas, resumen del día y el camino a la monetización.
- Llevar `calendario.md` al día: qué se publicó, cuándo, dónde, estilo de música y semilla usada.

## Cómo hacer un video
1. `bash tools/setup.sh`
2. Elegir tema de `temas.md` (o uno nuevo de actualidad). **Investigar con búsquedas web antes de escribir**: todo dato, fecha y número tiene que salir de una fuente actual. Guardar las fuentes en `fuentes/<slug>.md`.
3. Copiar el ejemplo más parecido de `ejemplos/` a `produccion/<fecha>-<slug>/make.py` y adaptar: guion (SPOKEN = lo que dice la voz, con números escritos en palabras), subtítulos (CAPS, con números en cifras), palabras resaltadas (HL) y visuales.
4. `python3 make.py stills` → revisar la hoja de cuadros; corregir superposiciones o textos cortados.
5. Render (`make.py render 0,2,4..` y `make.py render 1,3,5..` en paralelo, en segundo plano), luego `make.py final`.
6. Subir el mp4 a `videos/`, push, publicar.
7. Registrar en `calendario.md` y `aprendizajes.md`.

## Reglas de contenido (no negociables)
- Datos verificados y fechados. Si algo no se pudo confirmar, no va.
- Temas políticos: contar los hechos y **las dos posturas** (a favor / en contra) sin opinar. Terminar con una pregunta abierta para comentarios.
- Nada de imágenes de personas reales, logos de marcas ni personajes con copyright: mapas, globo, íconos y muñequitos propios.
- Siempre marcar el contenido como hecho con IA donde la plataforma lo permita.
- Variar formato y visuales entre videos (YouTube no monetiza contenido repetitivo o de plantilla).

## Pedidos de Baltasar del 13/12 (obligatorios desde el 14/12)
1. **La voz siempre más alta que la música.** `gq.mix_audio` ya deja la música ~15 dB por debajo de la voz (`music_db=-15`); no subir `music_level`. Si una mezcla suena tapada, bajar a `music_db=-18`.
2. **La música cambia a lo largo del video**: `gq.mix_audio` arma secciones nuevas cada 2 frases (otro estilo/patrón, con fundido). Se puede elegir el orden con `section_styles=[...]`. Para videos largos, una sección por capítulo.
3. **Narración más lenta** (velocidad 1.04, frases cortas, pausas entre ideas).
4. **3D en todos los videos**: al menos 1 objeto 3D animado por reel y varios en el largo, con `tools/gq3d.py` (three.js en Chrome, ~0,1 s por cuadro). Modelos en `tools/3d/models/` (satelite, cohete, chip). Para cada tema nuevo **crear un modelo nuevo** (barco petrolero, avión, central nuclear, astronauta, dron, tanque, estación espacial, etc.) copiando uno existente y armándolo con primitivas + texturas procedurales; revisarlo en una imagen antes de usarlo. Ejemplo: `clip = gq3d.Clip("satelite", secs=8, size=720)` y en `frame(t)`: `clip.draw(arr, t - t0, cx, cy, scale=1.1, alpha=k)` (después de pintar con cairo, antes de los subtítulos → hacer `sf.flush()` antes y `sf.mark_dirty()` después).
5. **Imágenes reales**: solo de dominio público o con licencia libre (NASA, ESA con crédito, Wikimedia Commons con licencia CC/PD), siempre con el crédito en pantalla y en la descripción. Hoy el entorno NO puede descargar de esos sitios (bloqueado por la configuración de red); si `curl -sI https://images-assets.nasa.gov/` responde 200, usarlas; si no, seguir con 3D + mapas y avisarlo en el mail.
6. **Más ilustrativos y divertidos**: algo nuevo en pantalla cada 2–4 s, cámaras que se mueven, objetos 3D que entran con dirección y peso, comparaciones visuales (escalas, “si X fuera del tamaño de…”), humor ligero en el guion.
7. **Mail nocturno**: por cada video del día (Shorts y largo) mandar **título + descripción lista para copiar en YouTube** (descripción de 2–3 líneas con gancho, pregunta para comentarios, hashtags con #Shorts en los Shorts; el largo con capítulos y fuentes) y el link de descarga.
8. **Mejorar algo cada día**: anotar en `aprendizajes.md` qué se cambió y por qué (según las estadísticas).

## Variedad de formato y estilo (pedido de Baltasar del 14/12)
- Los videos largos NO son siempre de geopolítica: alternar geopolítica de actualidad, "¿qué pasaría si...?" en versión larga, tecnología explicada (cómo funciona X), aviación/espacio y megaproyectos (ver temas.md).
- El estilo visual cambia de un video a otro: paleta de colores distinta (definirla al principio del make.py y anotarla en calendario.md; no repetir la de los últimos 3 videos), tipografía de títulos y diseño de tarjetas distintos, distintos tipos de apertura (cold open con 3D, contador, mapa que se arma, pregunta en pantalla) y distintas transiciones. Que se vea moderno: 3D, profundidad, luces, movimiento de cámara.
- Meta: que sea un video que den ganas de ver, no un template repetido.

## Comentarios y cierre de los videos (pedido de Baltasar del 14/12)
- **Frase final en TODOS los videos (reels y largos)**, dicha y escrita: una invitación corta a comentar que deje claro que se leen y se responden. Variarla, por ejemplo: "Dejame en los comentarios qué pensás, que los leo y respondo", "¿Vos qué harías? Te leo en los comentarios", "Contame abajo, que respondo los comentarios". Después, "Seguí a GeoCuark" (en el texto hablado).
- **Responder entre 5 y 10 comentarios por día en total** (sumando todas las corridas; contá en comentarios.md cuántos se respondieron hoy). Elegí los más interesantes: preguntas, ideas de temas, opiniones con algo para aportar. No respondas spam, insultos ni provocaciones.
- **Tono humano y simple**, como una persona real del canal escribiendo rápido desde el celu: frases cortas, palabras comunes, nada de lenguaje formal ni de respuestas largas o "perfectas". Ejemplos: "uy qué buena idea, la anoto para un video 🙌", "sí! y otro dato: ...", "jaja tal cual", "qué buena pregunta, mirá: ...", "gracias por verlo ❤️". Variá las respuestas (no repetir la misma fórmula), y casi siempre con algún emoji (❤️🙌🔥😂👀). No inventar experiencias personales falsas. Si alguien pregunta si es IA o si lo hace un bot, se responde con honestidad (los videos están hechos con ayuda de IA).
- Política: agradecer el aporte sin tomar partido. Datos: siempre correctos; si no estás seguro, "buena pregunta, lo investigo para otro video".
- **Corazones**: las APIs de YouTube e Instagram no permiten dar corazón/me gusta a comentarios; el corazón va como emoji en la respuesta. (Baltasar puede dar corazones a mano desde la app.)
- YouTube: reply_to_comment usa el parámetro "text"; Instagram usa "message".

## Formato "Cómo funciona, construido desde cero" (referencia que mandó Baltasar el 14/12)
Referencia: canal "Nunca Cuestionaste" (ej. Short "Un montacargas es un sube y baja con ruedas", 1,4 mil likes; otro: "Esa Cúpula de Hierro NO dispara a todos los cohetes"). Tomar la idea, no copiar.
- Gancho con una comparación simple y sorprendente ("X es básicamente un Y") o una creencia que se desmiente ("NO hace lo que pensás").
- El objeto se ARMA en 3D pieza por pieza mientras la voz explica cada parte (tools/3d/models/_util.js → reveal(parts, t)): primero lo más simple, después se agregan las piezas hasta llegar a la máquina real. Cámara que gira alrededor y se acerca a cada pieza nueva, etiqueta corta con el nombre.
- Fondo limpio, pocos colores, el objeto 3D es el protagonista todo el tiempo; al final se ve funcionando.
- Temas que encajan con GeoQuark: Cúpula de Hierro y defensa antimisiles, submarino nuclear, motor a reacción, portaaviones, reactor nuclear, misil hipersónico, satélite espía, auto autónomo, chip, cohete reutilizable, dron, tren de levitación magnética, turbina eólica, ascensor espacial.
- Usarlo seguido (2–3 reels por día) y medir contra los otros formatos.
- **Ejemplo hecho y publicado: produccion/2026-12-14-submarino/make.py** (modelo tools/3d/models/submarino.js). Herramientas:
  - `gq3d.SceneClip(modelo, secs, 1080, 1920, params)`: escena 3D COMPLETA (cielo, piso, árboles, sombras, estilo dibujo con contorno), ~0,3–0,45 s por cuadro. El modelo usa `K` = tools/3d/models/_kit.js (toon, sky, lights, world('parking'|'desert'|'ocean'|'base'), tree, orbit, reveal, ease) y devuelve `{seek(t), anchors:{nombre: Object3D}}`. Pasale los tiempos de la narración en params (cuándo arma cada pieza, cuándo pasa cada cosa) y una lista de posiciones de cámara `cam: [[t, radio, altura, ángulo, mirarY], ...]`. En vertical usá fov ~60.
  - `reelkit.top_captions(...)`: subtítulos grandes arriba, en minúscula, con contorno, palabras clave en naranja/celeste, apareciendo palabra por palabra (no dibujarlos cuando aparece la tarjeta final).
  - `reelkit.callout(ctx, x, y, "nombre", k)`: etiqueta "• nombre" con línea a un punto de la escena (x, y de `SceneClip.anchor(t, nombre)`).
  - `reelkit.watermark(ctx)`.
- Para que se vea como la referencia: objetos de juguete con piezas reconocibles (madera, metal, colores vivos), escenario simple y luminoso, cámara cerca del objeto y girando, etiquetas en cada pieza nueva.

## Publicar desde GitHub: usar el link con el hash del commit
Después de un push, el link `.../main/videos/archivo.mp4` puede tardar varios minutos en funcionar (caché de GitHub). Para publicar enseguida usá el link con el hash: `https://raw.githubusercontent.com/geoquarkx-source/geoquark-videos/<git rev-parse HEAD>/videos/archivo.mp4` y verificá con curl -sI que dé 200.

## Miniaturas (problema del 17/12: salían en negro)
Instagram y Facebook usan el primer cuadro como miniatura, y los reels arrancaban con fundido desde negro. Desde el 17/12:
- El primer cuadro tiene que mostrar el gancho: título grande + imagen fuerte (sin fundido desde negro; reelkit.fade ya no lo hace; si un make.py tiene su propio fundido de entrada, sacarlo).
- En Instagram create_video_post pasá además `thumb_offset` (en milisegundos) apuntando a un cuadro lindo del gancho, normalmente 800–1500, revisado con un still.
- Revisá el cuadro 0 del mp4 final (ffmpeg -ss 0 -frames:v 1) antes de publicar: no puede ser negro.

## Lista de Shorts para YouTube (desde el 17/12, la lee un Google Apps Script, no Claude)
Al terminar cada reel, además de la copia en videos/shorts/<Título>.mp4:
- Guardá la miniatura `videos/shorts/<Título>.jpg` (1080×1920): el cuadro del gancho más llamativo (título grande + imagen), revisado que no sea negro.
- Agregá una entrada al final de `videos/shorts/index.json` (es una lista JSON; mantené el formato): `{"fecha": "AAAA-MM-DD", "titulo": "<título completo con emoji> #Shorts", "descripcion": "<2–3 líneas + pregunta + hashtags con #Shorts>", "mp4": "videos/shorts/<Título>.mp4", "miniatura": "videos/shorts/<Título>.jpg", "prioridad": 2 si es geopolítica de actualidad, si no 1}`. Validá el JSON (python -m json.tool) antes del commit.
El script apps-script/GeoQuark.gs (instalado en la cuenta de Google de Baltasar) manda todos los días a las 10 el mail con los que falten en YouTube.

## Ahorro de límite de uso (pedido de Baltasar del 17/12)
- Los comentarios se revisan y responden solo en las corridas de las 12:41 y de las 21:41. En las demás corridas de reels, saltear el paso de comentarios.
- Trabajar eficiente: no repetir lecturas ni renders innecesarios; guardar avance con commit y push.

## Calidad antes de publicar (pedido de Baltasar del 14/12: "cantidad y calidad", la calidad manda)
Antes de publicar cada reel o video largo, revisá la hoja de cuadros fijos (y un tramo de video si hay movimiento rápido) y poné nota del 1 al 10 en:
1. Gancho (¿los primeros 3 s frenan el scroll?)  2. Se lee en el celular (textos y subtítulos)  3. Movimiento y efectos (cámara, 3D, transiciones con dirección, nada estático más de 3 s)
4. Variedad (algo nuevo cada 2–4 s, distintos tipos de escena)  5. Ilustrativo (cada dato tiene su imagen: mapa, 3D, gráfico, comparación)  6. Sonido (voz clara por encima de la música, efectos en los cortes, música que cambia)
Arreglá los 3 puntos más flojos y volvé a revisar. Solo se publica con todo en 8 o más (máximo 2 vueltas extra para no perder el horario; si no llega, anotá qué faltó en aprendizajes.md). Sin errores de datos, de ortografía ni textos cortados.

## Calidad (obligatorio en cada video)
- **Voz**: la nueva, con más onda, **a ritmo tranquilo** (Baltasar pidió el 13/12 que no sea tan rápida: el de Bukele a 1.17 era demasiado; `gq.tts` ahora usa 1.04 por defecto, no subirlo y el procesado `liven`, sin cambio de tono: el pitch-shift hace que suene a varias voces encimadas, NO usarlo). Escribir el guion con frases cortas, preguntas y exclamaciones.
- **Música distinta en cada video**: `gq.mix_audio(..., seed=<nueva>, style=<estilo>)`. Mirar en `calendario.md` las últimas semillas y estilos y no repetir el estilo del video anterior. Estilos: electro, trap, cinematic, lofi, synthwave, afro.
- **Animado**: activar siempre `gq.enable_fx(tl, W, H, caps, seed=...)` (punch-in, flashes, destellos, viñeta, grano, cámara en movimiento) y subtítulos con recuadro en la palabra actual (ya por defecto). Cada escena tiene que tener algo en movimiento.
- Revisar la hoja de cuadros fijos antes del render y escuchar/medir el audio (volumedetect: media ~ -15 dB).

## Estilo que funciona
- Gancho en el primer segundo: pregunta o dato fuerte en texto grande + movimiento.
- Subtítulos grandes palabra por palabra, palabras clave en amarillo.
- Voz: mezcla `em_alex`+`em_santa` (archivo `tools/assets/geoquark_voice.npy`), velocidad 1.17 + procesado `liven`. "GeoQuark" se escribe "GeoCuark" en el guion hablado.
- Cierre con logo + "Seguí a GeoQuark".
- Texto de la publicación: gancho + 1–2 líneas + pregunta + 3–5 hashtags (#geopolitica / #ciencia + tema + #geoquark).

## Monetización (objetivos)
- YouTube: 500 suscriptores + 3.000 h de reproducción (o 3 M de vistas de Shorts en 90 días) para el primer nivel; 1.000 + 4.000 h (o 10 M) para el completo. Los videos largos suman horas: priorizar su calidad.
- Facebook: monetización por invitación; las estrellas se habilitan con 500 seguidores.
- Instagram: no paga por vistas; crecer para acuerdos con marcas.

## Crecer en seguidores (pedido de Baltasar, 19/12)
Los reels tienen +1.000 vistas pero casi nadie sigue la cuenta (Instagram: 3 seguidores). Desde ahora:
- **Pedido de follow fuerte y con motivo** al final de cada reel, dicho y en pantalla (botón "Seguir" animado, grande, 2 s): "Seguí a GeoCuark que mañana sale la parte 2" / "Seguime que todos los días explico un conflicto nuevo". Variarlo.
- **Series "Parte 1 / Parte 2"**: más o menos 1 de cada 3 reels es parte de una serie. Si un tema da para más (los que superan 1.000 vistas: Malvinas, Amazonas/fronteras, Chile-Argentina, China tecnología), el reel termina con una intriga abierta y "parte 2 mañana". En pantalla arriba: "PARTE 1" / "PARTE 2". La parte 2 sale al día siguiente en la misma franja y empieza con un recap de 3 s. Anotar en calendario.md la serie y qué parte falta, para que la corrida siguiente la haga.
- Series fijas que se pueden repetir: "Fronteras raras de Latinoamérica", "China ya tiene…", "¿Qué pasaría si…?".
- El texto del post también pide seguir: "Seguí la cuenta para la parte 2 👉".
- **Facebook**: Meta no deja responder comentarios por Windsor (falta el permiso pages_manage_engagement). No intentarlo: los responde Baltasar a mano.

## Efectos de sonido variados (pedido de Baltasar, 19/12)
El "shh" (whoosh) igual en cada frase cansa. gq.mix_audio ahora elige solo efectos distintos (swish, click, tick, pop, blip, sparkle, slide, thump, glitch, chime, tape) en ~1 de cada 2 frases, sin repetir el anterior, y uno fuerte (boom, impact, riser corto, sweep_down, gong) en cada inicio de capítulo (pasá chapter_starts en los largos). En sfx manuales no repitas el mismo tipo dos veces seguidas; elegí el efecto según lo que pasa en pantalla (tick para contadores, thump para algo que cae, sparkle para un dato lindo, glitch para algo que falla).

## Aprendizajes de la semana 14–20/12/2026 (revisión semanal n.º 1, datos de Windsor del 20/12)
Datos guardados en `stats/2026-12-20/` (se analizan con `python3 tools/semana.py stats/2026-12-20`). Muestra chica (35 reels, 5 largos): son tendencias, no leyes.

**Lo que dicen los números**
- Instagram es "todo o nada": los reels quedan en ~1.100–1.750 vistas o se frenan en ~100–250. Lo que más los separa es el **skip rate** (cuánta gente lo pasa en el primer segundo): 0,30 de media en los que pasan las 1.000 vistas contra 0,42 en los que se frenan (correlación −0,53). El tiempo medio también ayuda (+0,54).
- **Geopolítica latinoamericana con conflicto y nombre propio** es lo que rinde: 14 reels de fronteras/conflictos en LatAm, mediana de 1.220 vistas en IG; los de ciencia pura, mediana de 272; los "¿qué pasaría si…?" del primer día, 223 (salvo Túnel).
- Facebook explota con muy pocos temas y le da igual la ciencia: los 5 que pasaron las 3.000 reproducciones (Amazonas 8.805, Guantánamo 7.248, Sea Lion 6.581, Bolivia 6.042, Zanja 3.476) son todos **"un país contra otro" + algo injusto, prohibido o absurdo** (cárcel, alquiler sin cobrar, armada sin mar, zanja, un río que se va). Su tiempo medio fue de 16,7 s contra 9 s de los demás. Esos 5 trajeron casi todos los seguidores de la página (5 → 39 en la semana).
- Los reels de ciencia en Facebook se miran 4–7 s: no despegan nunca ahí.
- La hora de publicación no mostró diferencias claras (hay buenos y malos en todas las franjas); no tocarla.
- YouTube: los Shorts sacan ~1.000 vistas cada uno (96 % por el feed de Shorts), sin importar el tema. **Los 5 videos largos suman 39 vistas y 81 minutos vistos en total**: hoy no reciben impresiones. Con 2–30 vistas no hay retención que analizar (Marte: 2 vistas; la persona media vio el 10 %).
- Los Shorts que más suscriptores trajeron fueron los del 13/12 con título corto y fuerte (Luna desaparece: 8).
- Los 3 reels de Facebook del 13/12 a la noche (Cables, Taiwán, Agujero negro) y Hidrovía tienen 1–2 reproducciones: probablemente fallaron al publicarse. Revisar siempre que el reel de Facebook tenga reproducciones a las 2 h; si tiene 0–2, avisarle a Baltasar en el mail.

**Qué se vio en los cuadros (3 mejores contra 3 peores)**
- Mejores (Amazonas, Sea Lion, Bolivia): en el cuadro 0 hay UN objeto grande que ya se entiende (delfín en el río, plataforma petrolera, llama en un barco), el cartel nombra el conflicto en 5–6 palabras ("20 AÑOS DE CÁRCEL POR ESTO", "6.000 MARINOS ¿Y SIN MAR?") y a los 3 s aparece el país o el número.
- Peores (Riemann e IA, Vera Rubin, Esequibo parte 1): fórmulas y texto chico de fondo, personajes de espaldas y el cuadro quieto 2 s (Riemann); una pelota de golf y un conejo que no dicen de qué se trata (Rubin: el telescopio recién aparece a los 3 s); "este país" sin decir cuál + "PARTE 1" encima del gancho (Esequibo 1, que quedó en 233 contra 1.216 de la parte 2).

**Reglas desde el 21/12**
1. **Más**: 3 de cada 5 reels del día son geopolítica latinoamericana con un "contra" claro (país vs. país, gobierno vs. empresa, ley vs. alguien) y algo injusto/prohibido/absurdo en la primera frase. Ver la lista priorizada al principio de `temas.md`.
2. **Ciencia solo con conflicto o con Latinoamérica**: nada de ciencia "pura" (matemática, astronomía sin país). Si es ciencia, que tenga un rival (China vs. Japón, EE.UU. vs. China) o que pase en Latinoamérica (telescopio chino en San Juan rindió 1.054; Vera Rubin, 230).
3. **Cuadro 0**: nombrar el país o el lugar en el cartel (no "este país"), un único objeto protagonista grande y moviéndose desde el cuadro 0, nada de fórmulas ni texto chico de fondo. Antes de publicar, correr `python3 tools/gancho.py videos/<reel>.mp4` y revisar la hoja con su checklist de 5 puntos (se suma a la nota de "Gancho" de la crítica).
4. **"PARTE 1" no va en el gancho**: el cartel de serie aparece después de los 3 s (o chiquito en una esquina). La parte 1 tiene que funcionar como video suelto. Seguir haciendo partes 2 solo de los temas que pasaron las 1.000 vistas.
5. **Dejar de hacer**: "¿qué pasaría si…?" de física genérica como reel (salvo que traiga un número enorme y cotidiano, como Túnel), temas sin país (Riemann, Rubin) y reels de "cómo funciona" sin conflicto.
6. **Largos de YouTube** (sin cambiar el horario ni la frecuencia): que el tema sea la versión larga de un reel que ya funcionó (fronteras raras de Latinoamérica, Malvinas/Sea Lion, Bolivia y el mar, Amazonas), con título que nombre países y un conflicto ("Las 7 fronteras más raras de Sudamérica", "Por qué Bolivia todavía tiene Armada"). En la descripción de cada Short del mismo tema, poner el link al largo, y sugerirle a Baltasar en el mail que vincule el Short al largo con "Video relacionado" desde YouTube Studio (no se hace por API).
7. Duración: seguir en ≤45 s; los reels que funcionaron tenían 44–48 s, así que la duración no es el problema, el gancho sí.

## Lo que genera comentarios (23/12)
"Chile ayudó en secreto a Inglaterra en Malvinas" juntó 10 comentarios en un día (el récord); "China tiene una antena en la Patagonia", 7. Los dos son conflictos entre países vecinos con una revelación ("en secreto", "una antena de China acá"). Más reels así: rivalidad Argentina–Chile–Bolivia–Perú–Uruguay–Brasil, potencias metidas en Sudamérica (China, EE.UU., Reino Unido), datos poco conocidos. Terminar con una pregunta de SÍ/NO que obligue a elegir bando ("¿Traición o pragmatismo?") sin que el canal opine. Cuidado: estos temas atraen insultos; no se responden, y los datos tienen que estar impecables (un usuario corrigió que fue el gobierno de Pinochet, no "Chile": decir siempre QUIÉN hizo qué).

## Aprendizajes de la semana 20–26/12/2026 (revisión semanal n.º 2, datos de Windsor del 27/12)
Datos en `stats/2026-12-27/` (`python3 tools/semana.py stats/2026-12-27` ahora imprime también semana vs. anterior y Cono Sur vs. resto). 28 reels (20–26/12) contra 31 (13–19/12). Los reels del 27/12 tienen pocas horas: no entran en la comparación.

**Lo que dicen los números**
- Las reglas del 20/12 funcionaron en Instagram: mediana por reel **1.186 vistas** (antes 314) y 21 de 28 reels pasaron las 1.000 (antes 13 de 31). Comentarios en IG: 43 (antes 8). Seguidores IG: 22 (el 19/12 eran 3).
- Facebook: reproducciones parecidas (33.078 contra 35.958) pero más parejas (mediana 544 contra 298). Explotaron solo 3: **Chile ayudó en secreto a Inglaterra en Malvinas** (6.766, 119 comentarios), **Zanja de Chile** (5.693) y **Silala** (4.431). Página: 36 → 57 seguidores en la semana (+21; la anterior +33). Los reels que traen seguidores en FB son siempre los que pasan las 2.000 reproducciones.
- **Cono Sur rinde el doble que el resto**: reels de Chile/Argentina/Bolivia/Uruguay/Brasil, mediana 1.218 en IG; Ecuador–Perú, Centroamérica y Cuba, 573. Los 3 mejores de la semana tienen a Chile peleado con un vecino.
- Los peores: Tierras raras de Brasil (409 IG / 270 FB), Fronteras minadas parte 2 Ecuador–Perú (341 / 581, skip 0,46), Nicaragua–Costa Rica por Google Maps (441 / 501). También flojos: Beagle 1978 parte 1 (511, skip 0,51) y Ecuador dueño de 1 km² en Perú (573).
- **Publicar amontonado mata los reels**: el 22/12 no salió nada y el 23/12 salieron 5 en 3,5 h (15:51 a 19:22). Los dos primeros pasaron las 1.100; los 3 siguientes quedaron en 409–721. Por franja horaria no hay diferencias cuando están separados.
- 25/12 (Navidad) bajó todo menos Silala: el feriado pesa, pero un buen tema igual funciona.
- YouTube: los Shorts siguen en ~1.000 vistas cada uno (96 % desde el feed de Shorts, 896 vistas por búsqueda). 44 Shorts publicados en la semana, 37.077 vistas, 33 suscriptores. **No se publicó ningún video largo desde el 21/12**: "Las 12 fronteras más absurdas" quedó listo (`videos/2026-12-22-fronteras.mp4`) pero no figura en YouTube. Los 6 largos suman 57 vistas y ~2,3 h vistas en total; YouTube no da curva de retención con tan pocas vistas (consulta vacía).

**Qué se vio en los cuadros (`tools/gancho.py`, 0–6 s)**
- Mejores: el cartel dice una ACCIÓN concreta y sorprendente ("¡CHILE ESTÁ CAVANDO UNA ZANJA!", "BOLIVIA DECÍA QUE… ¡NO ES UN RÍO!", "CHILE AYUDÓ A INGLATERRA") y la imagen MUESTRA esa acción desde el cuadro 0 (la excavadora cavando, la llama con el cartel ¿RÍO? ¡NO!, el cóndor con binoculares y el radar). Ojo: en Chile–Malvinas, a los 3 s dos carteles quedaron encimados ("EN SECRETCTA ARENAS"): igual rindió, pero es un error.
- Peores: en tierras raras el protagonista es una montaña de hexágonos de colores que no se reconoce como nada, y a los 6 s la pantalla es solo hexágonos; en Ecuador–Perú la frontera "minada" no se ve peligrosa (dos personajes con un cartel PAZ 1998) y a los 6 s arranca el recap de la parte 1 con el mapa de Chile; en Nicaragua hay celular, notificación, pájaro, perezoso y soldaditos a la vez (nada protagonista) y es un hecho de 2010.

**Reglas desde el 28/12**
1. **Más Cono Sur con un vecino**: de los 3 reels de geopolítica LatAm del día, al menos 2 con Chile, Argentina, Bolivia, Uruguay, Brasil o Paraguay peleados entre sí (o con el Reino Unido/China/EE.UU. metidos en la región). Ecuador, Perú, Colombia y Centroamérica solo si es noticia de la semana y con un "contra" muy claro.
2. **El cartel del cuadro 0 es una acción** ("está cavando", "ayudó en secreto", "decía que no era un río", "le cobra alquiler"), no un estado ("sigue minada", "tiene la 2.ª reserva"). Y la imagen muestra esa acción mientras pasa.
3. **El protagonista se reconoce sin leer**: nada de pilas de formas abstractas (hexágonos = "tierras raras" no se entiende). Si el tema es un material, mostrar el objeto que lo usa (un auto eléctrico, un imán, un celular) o el camión/barco que lo lleva.
4. **Partes 2: el recap va después de los 8 s y dura máx. 2 s**, chiquito en una esquina o en una frase. Del segundo 3 al 8 tiene que pasar algo NUEVO. Hacer parte 2 solo si la parte 1 pasó las 1.000 vistas en IG (Beagle 1 quedó en 511 y la parte 2 se hizo igual).
5. **Nunca dos reels a menos de ~1 h 30 min**: si una corrida se atrasó o se saltó un día, NO recuperar publicando todo junto; se publican los que entran en las franjas que quedan y el resto queda para el día siguiente. (No cambia el horario, solo evita el amontonamiento.)
6. **Historia vieja solo con gancho de hoy**: Nicaragua 2010 y Beagle 1978 rindieron poco. Un hecho histórico va solo si tiene una novedad de esta semana en la primera frase.
7. **Revisar el cuadro de los 6 s** además del gancho: `tools/gancho.py` ahora muestra 0,1 · 1 · 2 · 3 · 6 s y tiene 8 puntos (se agregaron: objeto reconocible, a los 6 s sigue la historia, sin carteles encimados en los cortes).
8. **YouTube largo**: si un largo queda "listo para subir" y al día siguiente no figura en YouTube, avisarle a Baltasar en el mail de esa noche (el de fronteras quedó sin subir desde el 22/12 y nadie lo notó). Sin largos no se suman horas: hoy el camino a las 3.000 h está parado.
