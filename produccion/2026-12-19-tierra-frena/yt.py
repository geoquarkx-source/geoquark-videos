import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ch = json.load(open("chapters.json")); f = "../../videos/2026-12-20-tierra-sin-giro.mp4"
d = float(subprocess.check_output(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
desc = """Vos creés que estás quieto. Pero si estás cerca del ecuador, viajás a casi 1.700 km/h. ¿Qué pasaría si la Tierra frenara? En el primer segundo, todo lo que no está atado sigue de largo. En la primera hora, el mar se sube a las montañas. Y si frena despacio, los océanos se mudan a los polos y el Sol sale por el oeste, una sola vez por año.

Vamos minuto a minuto, con un mapa propio: calculamos a dónde iría el mar con el relieve real del planeta, y qué pasaría con Buenos Aires, Ushuaia, Quito, Lima, Ciudad de México o Cuba. Y al final, la sorpresa: la Tierra ya está frenando.

👇 Si el mundo se quedara quieto, ¿dónde vivirías: en el día eterno, en la noche o persiguiendo el atardecer? Te leo en los comentarios, que los leo y respondo.

⏱️ CAPÍTULOS
""" + "\n".join(ch) + """

📚 FUENTES PRINCIPALES
Astronomy (velocidad de giro y viento, 2026): https://www.astronomy.com/science/what-happens-if-earth-stops-rotating/
Esri, Witold Fraczek (océanos sin giro, 2010): https://www.esri.com/about/newsroom/arcuser/what-would-happen-if-earth-stopped-spinning
Scientific American (energía para frenar la Tierra): https://www.scientificamerican.com/article/if-i-stop-the-world-will-i-melt-with-you/
Randall Munroe, "What If?" (viento supersónico y la Luna): https://gizmodo.com/xkcds-creator-explains-what-would-happen-if-earth-stopp-1625068208
OMM (récord de viento): https://wmo.int/es/asu-map?map=Wind_028
NASA (hielo y duración del día): https://www.nasa.gov/science-research/earth-science/nasa-funded-studies-explain-how-climate-is-changing-earths-rotation
NASA (Venus): https://science.nasa.gov/venus/facts
JPL (terremoto de Japón): https://www.jpl.nasa.gov/news/japan-quake-may-have-shortened-earth-days-moved-axis/
BBC Science Focus (Tres Gargantas, 2026): https://www.sciencefocus.com/news/human-structures-slowing-earths-spin
Stephenson, Morrison y Hohenkerk (eclipses antiguos): https://pmc.ncbi.nlm.nih.gov/articles/PMC5247521/
ESA (invierno en la Antártida): https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/20_years_in_Antarctica
Euronews (fin del segundo intercalar, oct. 2026): https://www.euronews.com/next/2026/10/16/global-timekeeping-rules-change-leap-second-scrapped-from-2027

El botón que frena la Tierra es imaginario. Los mapas del mar, las alturas de las ciudades, el calor del viento y el error del GPS son cuentas aproximadas de GeoQuark. Texturas de la Tierra: NASA Blue Marble y luces nocturnas; relieve: NOAA ETOPO1 (dominio público). Animación, voz y edición hechas con ayuda de inteligencia artificial.

🔔 Suscribite para más ciencia y geopolítica explicadas con animación 3D.
#QuePasariaSi #Tierra #Ciencia"""
t = "¿Qué pasaría si la Tierra dejara de girar? Minuto a minuto"
tags = ["que pasaria si", "si la tierra dejara de girar", "que pasa si la tierra se detiene", "rotacion de la tierra", "la tierra", "ciencia", "fisica", "astronomia", "luna", "mareas", "oceanos", "campo magnetico", "venus", "duracion del dia", "segundo intercalar", "chimborazo", "supercontinente", "huracanes", "documental de ciencia", "animacion 3d", "geoquark"]
assert len(t) <= 70 and len(desc) < 4950 and "<" not in desc and ">" not in desc, (len(t), len(desc))
json.dump(dict(titulo=t, descripcion=desc, tags=tags, categoria=28, archivo="videos/2026-12-20-tierra-sin-giro.mp4", duracion=f"{int(d // 60)}:{int(d % 60):02d}", hecho_con_ia=True, resolucion="1280x720", miniatura="produccion/2026-12-19-tierra-frena/miniatura.jpg"), open("youtube.json", "w"), ensure_ascii=False, indent=1); print(len(t), len(desc), d)
