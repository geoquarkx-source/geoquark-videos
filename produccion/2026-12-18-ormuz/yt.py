import json, subprocess, sys
ch = json.load(open("chapters.json")); f = "../../videos/2026-12-19-ormuz.mp4"
d = float(subprocess.check_output(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
desc = """Es de noche y un petrolero de 330 metros apaga su señal y desaparece del mapa. Tiene que cruzar el estrecho de Ormuz: menos de 40 kilómetros de agua con minas, drones y misiles. Según Irán, hoy cruzan 2 o 3 barcos por día. Pero siguen saliendo más de 10 millones de barriles diarios. ¿Cómo? Con barcos fantasma.

En este video cruzamos con uno de ellos para entender por qué el mundo depende de este pasillo, cómo funciona una mina, cuánto cuesta el miedo, quién gana y quién pierde en América Latina, y cómo podría terminar.

👇 ¿Los estrechos del mundo tendrían que ser de todos, o de los países que tienen la costa? Contame en los comentarios, que los leo y respondo.

⏱️ CAPÍTULOS
""" + "\n".join(ch) + """

📚 FUENTES PRINCIPALES
Reuters (minas y petroleros, 17/12/2026): https://cyprus-mail.com/2026/12/17/iran-says-two-tankers-hit-mines-during-oil-transfers-as-part-of-new-hormuz-management-phase
Middle East Monitor (tránsito diario según Irán): https://www.middleeastmonitor.com/20261218-iran-says-daily-shipping-through-strait-of-hormuz-falls-from-140-vessels-to-3/
Windward (flota a oscuras y ataques): https://windward.ai/blog/how-a-new-arab-dark-fleet-keeps-hormuz-oil-flowing/ y https://windward.ai/blog/tanker-attacks-spread-beyond-the-strait-of-hormuz-to-uae-anchorages/
EIA (flujos por Ormuz): https://www.eia.gov/todayinenergy/detail.php?id=65504
AIE (pérdidas y reservas): https://www.iea.org/commentaries/how-global-oil-supplies-have-readjusted-to-help-fill-the-huge-gap-left-by-the-strait-of-hormuz-shock
Al Jazeera (cómo se limpian las minas): https://www.aljazeera.com/news/2026/6/25/how-minesweeping-in-the-strait-of-hormuz-works-a-visual-guide
National Geographic (geología): https://www.nationalgeographic.com/science/article/strait-of-hormuz-geology
CEPAL vía Infobae (América Latina): https://www.infobae.com/nicaragua/2026/07/10/la-cepal-advierte-que-nicaragua-y-honduras-sufriran-el-mayor-deterioro-comercial-por-el-alza-del-petroleo/
ONU Derechos Humanos (marinos): https://www.ohchr.org/en/press-briefing-notes/2026/07/stranded-hormuz-seafarers-abandoned-months-sea
UNCTAD (fertilizantes): https://unctad.org/news/hormuz-shipping-disruptions-raise-risks-energy-fertilizers-and-vulnerable-economies

Datos al 18 de diciembre de 2026. El barco del video es un ejemplo, no un barco real. Animación, voz y edición hechas con ayuda de inteligencia artificial.

🔔 Suscribite para más geopolítica y ciencia explicadas con animación 3D.
#Ormuz #Geopolitica #Petroleo"""
tit = "Ormuz está cerrado. ¿Por qué el petróleo sigue saliendo?"
assert len(tit) <= 70 and len(desc) < 4900 and "<" not in desc, len(desc)
json.dump(dict(titulo=tit, descripcion=desc, tags=["ormuz", "estrecho de ormuz", "iran", "estados unidos", "guerra iran 2026", "petroleo", "barcos fantasma", "petroleros", "flota fantasma", "golfo persico", "geopolitica", "minas navales", "precio del petroleo", "oleoducto arabia saudita", "oman", "bloqueo naval", "america latina petroleo", "vaca muerta", "cepal", "documental geopolitica", "animacion 3d", "geoquark"], categoria=25, archivo="videos/2026-12-19-ormuz.mp4", duracion=f"{int(d // 60)}:{int(d % 60):02d}", hecho_con_ia=True, resolucion="1280x720"), open("youtube.json", "w"), ensure_ascii=False, indent=1)
print(len(desc), d)
