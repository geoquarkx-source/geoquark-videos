# GeoQuark — Guía de producción automática

Canal de videos animados de **geopolítica y ciencia/tecnología**, en español neutro para Latinoamérica.
Dueño: Baltasar. Marca: GeoQuark (logo en `tools/assets/logo_perfil.png`).

## Cuentas (Windsor.ai)
- Instagram: cuenta `17841467897511839` (geoquark) → acción `create_video_post` (siempre `is_ai_generated: true`, `share_to_feed: true`).
- Facebook: página `1528206300373932` (GeoQuark) → acción `create_reel` (vertical 3–90 s).
- YouTube: cuenta `196005` → acción `upload_video`. **Límite del plan gratis: 1 subida por día** (se renueva a la medianoche del Pacífico = 05:00 Argentina).
- Los videos se suben primero a este repo (`videos/`) y se publican desde el link crudo:
  `https://raw.githubusercontent.com/geoquarkx-source/geoquark-videos/main/videos/<archivo>.mp4`

## Calendario
- Días alternos: **día de reel** (reel vertical en IG + FB + YouTube Shorts) y **día de video largo** (YouTube, 16:9, 3–6 min).
- Como YouTube admite 1 subida diaria: el día de reel la subida de YouTube es el Short; el día de video largo, el video largo.
- Hora de publicación: entre 18:00 y 21:00 (Argentina). No publicar varios reels en la misma hora: compiten entre sí.
- Llevar `calendario.md` al día: qué se publicó, cuándo, dónde, y el próximo tipo de día.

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

## Estilo que funciona
- Gancho en el primer segundo: pregunta o dato fuerte en texto grande + movimiento.
- Subtítulos grandes palabra por palabra, palabras clave en amarillo.
- Voz: mezcla `em_alex`+`em_santa` (archivo `tools/assets/geoquark_voice.npy`), velocidad 1.1. "GeoQuark" se escribe "GeoCuark" en el guion hablado.
- Cierre con logo + "Seguí a GeoQuark".
- Texto de la publicación: gancho + 1–2 líneas + pregunta + 3–5 hashtags (#geopolitica / #ciencia + tema + #geoquark).

## Monetización (objetivos)
- YouTube: 500 suscriptores + 3.000 h de reproducción (o 3 M de vistas de Shorts en 90 días) para el primer nivel; 1.000 + 4.000 h (o 10 M) para el completo. Los videos largos suman horas: priorizar su calidad.
- Facebook: monetización por invitación; las estrellas se habilitan con 500 seguidores.
- Instagram: no paga por vistas; crecer para acuerdos con marcas.
