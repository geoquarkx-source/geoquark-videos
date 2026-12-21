import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = "videos/2026-12-22-fronteras.mp4"; f = "../../" + F
ch = json.load(open("chapters.json")) if os.path.exists("chapters.json") else []
d = float(subprocess.check_output(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", f])) if os.path.exists(f) else 0
desc = """Un país dueño de un kilómetro cuadrado adentro de otro país. Una isla argentina a 3,5 km de Uruguay. Una Armada con 6.000 marinos y cero kilómetros de mar. Y una frontera que en diciembre de 1978 estuvo a horas de una guerra: este 22 de diciembre se cumplen 48 años.

En este video recorremos, en animación 3D y con Hito (un mojón de frontera con patas), las 12 fronteras más absurdas de América Latina: Francia y Brasil, Martín García, el Rincón de Artigas, la isla Santa Rosa, el sur de Chile y Argentina, la "invasión por Google Maps" en Isla Portillos, la Armada de Bolivia, Tiwintza, el agujero en Campo de Hielo Sur, Quitasueño y San Andrés, Belice y el Esequibo en La Haya, y la noche del Beagle. En cada caso, las posturas de los dos países, sin tomar partido. Datos al 21/12/2026.

👇 ¿Cuál te pareció la más absurda? ¿Hay alguna frontera rara en tu país que no esté en la lista? Contame en los comentarios, que los leo y respondo.

⏱️ CAPÍTULOS
""" + "\n".join(ch) + """

📚 FUENTES PRINCIPALES
Senado de Francia, frontera con Brasil (2023): https://www.senat.fr/rap/r22-846/r22-84621.html
Presidencia de Uruguay, Timoteo Domínguez y Martín García (2019): https://www.gub.uy/presidencia/comunicacion/noticias/demarcacion-entre-timoteo-dominguez-martin-garcia-potenciara-desarrollo
Diario Uno, Martín García (16/9/2026): https://www.diariouno.com.ar/sociedad/la-isla-que-esta-rodeada-aguas-uruguay-pero-pertenece-argentina-n1596535
El Observador, territorios que disputa Uruguay (12/5/2026): https://www.elobservador.com.uy/lifestyle/fronteras-cuales-son-los-dos-territorios-que-disputa-uruguay-2026-n6043731
La Nación (Costa Rica), Google reconoce error en el mapa (2010): https://www.nacion.com/archivo/google-reconoce-error-en-mapa-que-traza-limites-en-sector-de-isla-calero/CITXOL7UJVBT7FUS2MXHXCVCMQ/story/
CIJ, fallo Costa Rica c. Nicaragua (2015): https://www.icj-cij.org/node/103994
CIJ, compensación (2018): https://api.icj-cij.org/sites/default/files/case-related/150/150-20180323-PRE-01-00-EN.pdf
CIJ, Bolivia c. Chile, resumen del fallo (2018): https://icj-cij.org/node/105706
Primicias, 30 años de la guerra del Cenepa (2025): https://primicias.ec/politica/guerra-cenepa-cumple-30-anos-son-8-datos-claves-ultimo-conflicto-armado-ecuador-88272
El Universo, desminado de Tiwintza (2018): https://www.eluniverso.com/noticias/2018/10/27/nota/7018361/desminado-km2-tiwintza-entro-recta-final
Ley 25.110, acuerdo de Hielos Continentales (1998): https://www.argentina.gob.ar/normativa/nacional/ley-25110-58471/texto
Pauta, Carabineros en Campo de Hielo Sur (13/12/2026): https://www.pauta.cl/actualidad/2026/12/13/en-medio-de-las-tensiones-con-argentina-carabineros-refuerza-la-presencia-chilena-en-campos-de-hielo-sur.html
Vanguardia, Colombia rompe relaciones con Nicaragua (15/12/2026): https://www.vanguardia.com/colombia/2026/12/15/colombia-rompe-relaciones-diplomaticas-con-cuba-y-nicaragua-y-expulsa-a-sus-embajadores/
AGN, caso Guatemala–Belice: audiencias en 2027: https://agn.gt/caso-guatemala-belice-entrara-en-etapa-de-audiencias-en-2027/
Caribbean National Weekly, Esequibo: fallo esperado a comienzos de 2027: https://www.caribbeannationalweekly.com/posts/guyana-expects-early-2027-icj-ruling-on-essequibo-border-dispute
Meganoticias, Beagle 1978 (27/8/2026): https://www.meganoticias.cl/nacional/530272-chile-argentina-guerra-beagle-1978-operacion-soberania-juan-pablo-ii-mediacion-papal.html
Diario de Cuyo, plebiscito del Beagle: https://www.diariodecuyo.com.ar/noticias/el-plebiscito-por-el-beagle-1007537.html

Mapas: Natural Earth (dominio público). Las equivalencias en canchas y comparaciones son cuentas aproximadas de GeoQuark. Animación, voz y edición hechas con ayuda de inteligencia artificial.

🔔 Suscribite para más geopolítica, ciencia y tecnología en 3D.
#Geopolitica #Fronteras #AmericaLatina"""
t = "Las 12 fronteras más absurdas de América Latina (una casi fue guerra)"
tags = ["fronteras", "fronteras raras", "fronteras absurdas", "america latina", "sudamerica", "geopolitica", "martin garcia", "rincon de artigas", "isla santa rosa", "leticia", "tiwintza", "campo de hielo sur", "quitasueño", "san andres", "belice guatemala", "esequibo", "canal beagle", "conflicto del beagle 1978", "bolivia mar", "isla portillos google maps", "guayana francesa", "geoquark"]
assert len(t) <= 70 and len(desc.encode()) < 4950 and "<" not in desc and ">" not in desc, (len(t), len(desc.encode()))
json.dump(dict(titulo=t, descripcion=desc, tags=tags, categoria=25, archivo=F, duracion=f"{int(d // 60)}:{int(d % 60):02d}", hecho_con_ia=True, resolucion="1280x720", miniatura="produccion/2026-12-21-fronteras/miniatura.jpg"), open("youtube.json", "w"), ensure_ascii=False, indent=1); print(len(t), len(desc.encode()), d)
