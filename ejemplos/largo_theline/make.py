"""GeoQuark — video largo: The Line / NEOM (para subir el 15/12/2026).
IDENTIDAD VISUAL DE ESTE VIDEO: "Espejo y arena"
- Paleta: tinta azul-negra + verde azulado profundo (mar Rojo de noche), arena dorada, plata espejo, coral y oro.
  (Distinta de: Luna = azul espacio/amarillo; Groenlandia = hielo y aurora.)
- Títulos de capítulo: número gigante en contorno dorado que sube sobre una LÍNEA que se dibuja de izquierda a derecha
  con un destello, nombre en Anton (tipografía alta y angosta, como torres). Títulos de escena alineados a la izquierda con
  una línea arena debajo. Chip de capítulo arriba a la derecha.
- Tarjetas: vidrio oscuro con borde en degradé espejo, franja de color a la izquierda, entrada con rebote y destello.
- Apertura: COLD OPEN 3D (vuelo rasante junto al muro espejado), sin logo ni saludo.
- Transiciones: una distinta en cada capítulo (espejo, persianas, iris, escaneo, cortes, glitch, arena, zoom).
- Fondo: degradé tinta→verde mar con dunas en capas y polvo de arena que flota.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))  # ejemplo: copiar a produccion/<fecha>-<slug>/ antes de usar
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
import numpy as np, cv2
import gq, longform2 as l2

P = dict(ink=(0.035, 0.05, 0.075), deep=(0.05, 0.16, 0.19), sand=(0.89, 0.70, 0.45), teal=(0.25, 0.80, 0.82),
         mirror=(0.86, 0.90, 0.95), coral=(1.0, 0.45, 0.38), gold=(1.0, 0.80, 0.35), white=(1, 1, 1),
         dim=(0.74, 0.80, 0.84), glass=(0.06, 0.11, 0.14), sea=(0.04, 0.14, 0.18), land=(0.33, 0.27, 0.20), green=(0.4, 0.85, 0.5))
SAND, TEAL, MIR, COR, GOLD, WH, GRN = P["sand"], P["teal"], P["mirror"], P["coral"], P["gold"], P["white"], P["green"]
SEED = 515; MUSIC_BASE = "synthwave"   # el largo anterior fue cinematic
SECTION_STYLES = ["synthwave", "cinematic", "electro", "lofi", "afro", "synthwave", "cinematic", "trap", "electro", "lofi", "cinematic", "afro", "synthwave", "cinematic"]

def L(say, vis, show=None, hl=(), section=None):
    d = dict(say=say, vis=vis, hl=list(hl))
    if show: d["show"] = show
    if section: d["section"] = section
    return d

# ---------------------------------------------------------------- mapa: coordenadas
NEOM_AREA = [(34.85, 29.35), (36.0, 29.3), (37.0, 28.6), (36.6, 27.6), (35.8, 27.2), (35.5, 27.5), (34.9, 28.1), (34.6, 28.6)]
LINE_PATH = [(35.02, 27.93), (36.6, 28.52)]
PIPE = [(49.67, 25.94), (46.5, 25.2), (42.5, 24.6), (38.06, 24.09)]
NAMES_ME = [(38.5, 21.0, "MAR ROJO", 26), (52.0, 27.4, "GOLFO PÉRSICO", 24), (44.5, 23.0, "ARABIA SAUDITA", 30), (31.0, 27.0, "EGIPTO", 24), (36.9, 30.8, "JORDANIA", 22)]

# ---------------------------------------------------------------- escenas
v_cold = dict(type="td", clip=("theline", {"shot": "fly"}), push=0.08, dim=0.35)
v_cold2 = dict(type="td", clip=("theline", {"shot": "orbit"}), dim=0.4,
               counters=[[1440, 300, 120, 500000, "US$ ", " M", "presupuesto anunciado de NEOM (2017)", 1.5, 2.5, GOLD]])
v_stop = dict(type="td", clip=("theline", {"shot": "abandon", "len": 400}), dim=0.45, stamp=("OBRAS FRENADAS", 2.0, COR))
v_menu = dict(type="menu", items=["Cómo iba a funcionar por dentro", "Su tamaño real, comparado", "Por qué la quería Arabia Saudita", "Los problemas de una ciudad en línea", "Qué se construyó de verdad", "La guerra que cambió el plan"], step=1.4, title="EN ESTE VIDEO")
v_globe = dict(type="globe", R=360, lat0=24, lon=20, spin=-1.2, overlays=[(["SAU"], SAND)], marks=[(46.7, 24.7, "Riad", GOLD)], cx=760, title="OCTUBRE DE 2017", sub="Future Investment Initiative, Riad")
v_neo = dict(type="neo", m_at=4.5, f_at=9.0)
v_map_neom = dict(type="map", view=[((42, 25), 26), ((36.0, 28.0), 9.5)], move=(0.3, 4.5), overlays=[(["SAU"], SAND)], names=NAMES_ME,
                  areas=[(NEOM_AREA, TEAL, 3.0)], marks=[(35.3, 28.3, "NEOM · 26.500 km²", TEAL, 4.0, "r")],
                  cards=[("SUPERFICIE", "≈ Bélgica", "26.500 km² (Bélgica: 30.689)", TEAL, 6.0)], cards_x=1380, cards_y=560, note="Límites aproximados")
v_map_parts = dict(type="map", view=[((36.0, 28.0), 9.5), ((35.8, 28.0), 7.0)], move=(0.2, 3), overlays=[(["SAU"], SAND)], names=NAMES_ME,
                   areas=[(NEOM_AREA, TEAL, 0.0)], marks=[(35.69, 27.35, "OXAGON · puerto", COR, 1.5, "r"), (35.4, 28.65, "TROJENA · esquí", MIR, 3.5, "r"),
                   (35.13, 27.62, "SINDALAH · isla", GOLD, 5.5, "l")], paths=[(LINE_PATH, WH, 8.0, 2.5, 8)], labels=[(1160, 410, "THE LINE", 9.5, WH)], note="Ubicaciones aproximadas")
v_ideas = dict(type="ideas", items=[("Una luna artificial", "moon", 1.0), ("Playas que brillan de noche", "beach", 2.8), ("Dinosaurios robot", "dino", 4.6)], title="LAS IDEAS MÁS LOCAS", sub="documentos de planificación publicados por el WSJ (2019)")
v_build = dict(type="td", clip=("theline", {"shot": "top", "grow": [0.5, 7.0]}), dim=0.35,
               cards=[("LARGO", "170 km", "en línea recta", GOLD, 2.0), ("ALTURA", "500 m", "dos muros paralelos", MIR, 5.0), ("ANCHO", "200 m", "patio interior", TEAL, 8.0), ("HABITANTES", "9 millones", "previstos", COR, 11.0)], cards_x=1430, cards_y=150, card_h=150)
v_cut = dict(type="td", clip=("theline", {"shot": "cut"}), dim=0.3, labels=[(520, 300, "Viviendas", GOLD, 3.0), (1150, 420, "Terrazas y parques", GRN, 6.0), (760, 640, "Escuelas y comercios", TEAL, 9.0)])
v_section = dict(type="section", walk_at=4.0, train_at=99, title="TODO EN VERTICAL", sub="esquema simplificado del diseño oficial (2022)")
v_train = dict(type="train", counters=[[1340, 760, 110, 510, "", " km/h", "velocidad promedio necesaria", 3.5, 2.5, COR]], title="DE PUNTA A PUNTA EN 20 MINUTOS")
v_sunset = dict(type="td", clip=("theline", {"shot": "sunset"}), dim=0.3,
                cards=[("AUTOS", "0", "ni calles", COR, 1.0), ("ENERGÍA", "100 %", "renovable (prometido)", GRN, 3.5), ("FACHADA", "Espejo", "para fundirse con el paisaje", MIR, 6.0)], cards_x=110, cards_y=230, card_h=150)
v_dens = dict(type="density", items=[("MANHATTAN", 28, "≈ 28.000 / km²", MIR, 1.0, 560), ("THE LINE", 265, "≈ 265.000 / km²", GOLD, 3.5, 1360)], note="cada punto = 1.000 personas por km²  ·  9 millones / 34 km²", title="EL NÚMERO QUE ASUSTA")
v_scale = dict(type="bars", items=[("Canal de Panamá", 82, "82 km", TEAL, 2.0), ("The Line", 170, "170 km", GOLD, 4.5, None, [85])], max=180, y0=420, gap=170, title="170 KILÓMETROS, ¿CUÁNTO ES?")
v_heights = dict(type="heights", items=[("Gran Torre Santiago", 300, MIR, 0.8, "tower"), ("Empire State", 381, MIR, 2.5, "empire"), ("The Line", 500, GOLD, 4.5, "line"), ("Burj Khalifa", 828, TEAL, 7.5, "needle")], sc=0.78, title="Y EN ALTURA")
v_top = dict(type="td", clip=("theline", {"shot": "top"}), dim=0.3, off=3.0,
             counters=[[960, 300, 110, 9, "", " millones", "de personas: como toda Bogotá", 7.8, 2.0, GOLD]])
v_oil = dict(type="donut", pct=54.55, col=COR, lab="del petróleo", cx=640,
             cards=[("INGRESOS DEL ESTADO 2025", "1,11 billones", "de riales", SAND, 1.0), ("DEL PETRÓLEO", "606.540 M", "de riales", COR, 2.5)], cards_x=1200, cards_y=300, title="DEPENDER DEL PETRÓLEO", sub="Ministerio de Finanzas de Arabia Saudita")
v_v2030 = dict(type="split", cols=[("VISIÓN 2030", GOLD, ["Lanzada en 2016", "Turismo, industria y tecnología", "Megaproyectos para atraer inversión"], 0.5), ("QUIÉN PAGA", TEAL, ["Fondo de Inversión Pública (PIF)", "Cerca de 1 billón de dólares", "Lo preside el príncipe heredero", "Vidriera: Expo 2030 y Mundial 2034"], 13.5)], title="EL PLAN")
v_vidriera = dict(type="td", clip=("theline", {"shot": "orbit"}), off=6.0, dim=0.45)
v_commute = dict(type="commute", circ_at=8.0, counters=[[700, 640, 120, 57, "", " km", "distancia media entre dos habitantes (línea)", 3.0, 2.5, GOLD], [1560, 470, 70, 2.9, "", " km", "", 9.0, 1.5, TEAL, 1]],
                 title="EL PROBLEMA DE LA GEOMETRÍA", sub="Complexity Science Hub (Viena), npj Urban Sustainability, 2023")
v_commute2 = dict(type="cards", cards=[("VIAJE PROMEDIO", "≈ 60 min", "según el estudio", GOLD, 0.5), ("ESTACIONES", "86 o más", "para que todos tengan una cerca", TEAL, 4.0), ("PROPUESTA", "The Circle", "medio en broma", MIR, 19.5), ("EN BICI", "≈ 20 min", "para cruzar el círculo", GRN, 31.0)], title="LO QUE CALCULARON")
v_co2 = dict(type="counter", particles=(0.7, 0.7, 0.75), items=[[960, 480, 170, 1.8, "", " Gt", "de CO₂ en vidrio, acero y hormigón (estimación)", 0.8, 2.5, COR, 1]], note="Philip Oldfield, Universidad de Nueva Gales del Sur (2022)", note_at=2.0, title="EL COSTO AMBIENTAL")
v_birds = dict(type="birds", counters=[[560, 860, 64, 2100, "", " millones", "de aves migran por esta ruta cada otoño", 2.0, 2.0, GOLD]], title="UN ESPEJO EN LA RUTA DE LAS AVES", sub="Trends in Ecology & Evolution, 2024")
v_cost = dict(type="counter", items=[[960, 400, 110, 320000, "US$ ", " M", "primera fase (2022, según el príncipe)", 0.8, 2.0, SAND], [960, 720, 150, 8.8, "US$ ", " billones", "ciudad completa, hacia 2080 (WSJ interno, 2023)", 13.5, 2.5, COR, 1]],
              note="", title="EL TERCER PROBLEMA: LA PLATA")
v_cost2 = dict(type="bars", items=[("Anuncio 2017", 500, "US$ 500.000 M", SAND, 0.5), ("Estimación 2023", 8800, "US$ 8,8 billones", COR, 2.0)], max=9200, y0=430, gap=170, title="MÁS DE 17 VECES LO ANUNCIADO")
v_dark = dict(type="map", view=[((36.2, 28.0), 9.0), ((36.0, 28.0), 7.0)], move=(0.2, 6), overlays=[(["SAU"], SAND)], names=NAMES_ME, areas=[(NEOM_AREA, COR, 1.0)],
              marks=[(35.3, 28.1, "Tierra de la tribu Huwaitat", COR, 3.0, "r")], cards=[("REUBICADOS", "6.000", "según el gobierno saudí", SAND, 6.0), ("AFECTADOS", "≈ 20.000", "otras estimaciones", COR, 9.0)], cards_x=1380, cards_y=420, note="Zona aproximada")
v_hum = dict(type="tl", events=[("2020", "Abdul Rahim al Huwaiti muere en un operativo de seguridad", COR, 0.5), ("CONDENAS", "Tres hombres de su tribu condenados a muerte", COR, 5.5), ("2024", "Un coronel exiliado habla con la BBC", SAND, 7.0)], title="LO QUE NO MUESTRAN LOS VIDEOS")
v_hum2 = dict(type="split", cols=[("ONG Y EXPERTOS DE LA ONU", COR, ["Los condenaron por resistirse al desalojo"], 0.5), ("GOBIERNO SAUDÍ", MIR, ["Los condenaron por terrorismo, no por los desalojos"], 2.5)], h=360, y=300, title="DOS VERSIONES")
v_quote = dict(type="quote", q="Quien siga resistiéndose al desalojo debe ser asesinado.", who="La orden que, según el coronel exiliado Rabih Alenezi, recibió (BBC, 2024)", note="La BBC no pudo verificarlo de forma independiente", note_at=3.0)
v_dig = dict(type="td", clip=("theline", {"shot": "abandon", "len": 400}), dim=0.35, labels=[(820, 600, "Zanja de kilómetros", SAND, 2.0), (520, 380, "Pilotes", GOLD, 5.0)])
v_marina = dict(type="td", clip=("theline", {"shot": "build", "len": 25}), dim=0.35,
                cards=[("PRIMER TRAMO", "Hidden Marina", "anunciado en febrero de 2025", GOLD, 0.8), ("MEDIDAS", "2,5 km × 500 m", "de largo y de alto", MIR, 3.5), ("PARA", "200.000+", "personas", TEAL, 6.5)], cards_x=1400, cards_y=170, card_h=150)
v_stadium = dict(type="stadium", cards=[("TRABAJADORES", "140.000+", "según NEOM (2025)", SAND, 0.8), ("ESTADIO", "46.000", "lugares, Mundial 2034", GOLD, 5.0)], cards_x=110, cards_y=230, card_w=360, card_h=150, title="UN ESTADIO COLGADO")
v_sindalah = dict(type="map", view=[((35.8, 27.9), 6.0), ((35.4, 27.7), 3.6)], move=(0.2, 4), overlays=[(["SAU"], SAND)], marks=[(35.13, 27.62, "SINDALAH", GOLD, 1.5, "r")],
                  cards=[("APERTURA", "27/10/2024", "fiesta de inauguración", GOLD, 2.5)], cards_x=1380, cards_y=560, note="Ubicación aproximada")
v_sindalah2 = dict(type="counter", items=[[600, 470, 130, 4000, "US$ ", " M", "costo de la isla (≈ 3 veces lo previsto)", 0.5, 2.0, GOLD], [1350, 470, 130, 45, "US$ ", " M", "o más, solo la fiesta", 4.5, 1.5, COR]], title="LA ISLA DE LUJO")
v_shrink = dict(type="td", clip=("theline", {"shot": "shrink", "shrink": [2.0, 6.0, 24]}), dim=0.35,
                counters=[[960, 220, 120, 170, "", " km", "largo de The Line", 0.5, 0.6, GOLD, 1, (2.4, 2.0, 6.0)]], stamp=("PRIMERA FASE: 2,4 km", 6.5, COR), stamp_y=560)
v_pizza = dict(type="pizza", at=2.0, counters=[[1350, 480, 130, 1.4, "", " %", "de lo prometido", 3.0, 2.5, COR, 1]], title="EN PIZZA SE ENTIENDE MEJOR")
v_tl = dict(type="tl", events=[("ABR 2024", "Bloomberg/WSJ: primera fase de 2,4 km para 2030", SAND, 0.3), ("NOV 2024", "Se va el director ejecutivo de NEOM", MIR, 1.5), ("JUL 2025", "El fondo soberano ordena una revisión", GOLD, 4.0), ("SEP 2025", "Según la prensa, se suspenden las obras", COR, 7.5), ("ENE 2026", "FT: el plan será «mucho más chico»", COR, 11.0)], title="EL REPLIEGUE EN CÁMARA LENTA")
v_games = dict(type="map", view=[((50, 35), 55), ((55, 35), 50)], move=(0.5, 6), overlays=[(["SAU"], SAND), (["KAZ"], MIR)],
               marks=[(35.4, 28.65, "TROJENA", SAND, 1.0, "l"), (76.9, 43.2, "ALMATY", MIR, 6.0, "r")], paths=[([(35.4, 28.65), (50, 40), (76.9, 43.2)], MIR, 5.0, 2.0, 6)], xs=[(35.4, 28.65, 3.5)],
               cards=[("JUEGOS ASIÁTICOS DE INVIERNO 2029", "Postergados", "24/1/2026", COR, 2.0), ("NUEVA SEDE", "Almaty", "decidido el 5/2/2026", MIR, 7.0)], cards_x=1300, cards_y=520, card_w=520, card_h=150)
v_tl2 = dict(type="tl", events=[("MAR 2026", "Cancelados los contratos de los túneles", COR, 0.3), ("MAY 2026", "Semafor: frenada hasta después de 2030", COR, 5.0), ("2026", "Cae un contrato de US$ 4.700 M con Webuild", SAND, 11.2), ("META 2030", "De 1,5 millones de habitantes a 100.000 como máximo", GOLD, 19.0)], title="2026: EL FRENO")
v_money = dict(type="bars", items=[("Ya gastado", 64, "US$ 64.000 M", SAND, 1.0), ("Cancelaciones", 16, "US$ 16.000 M", COR, 4.5), ("Nuevas obras", 10.7, "≈ US$ 10.700 M", TEAL, 9.5)], max=70, y0=360, gap=150, title="CANCELAR CUESTA", sub="Semafor, junio de 2026 (presupuesto 2026–2030)")
v_stad_x = dict(type="stadium", stamp=("ARCHIVADO", 1.2, COR), stamp_y=420, title="OCTUBRE DE 2026")
v_why = dict(type="cards", cards=[("COSTOS", "Enormes", "y en aumento", COR, 0.5), ("INVERSIÓN EXTRANJERA", "Baja", "menos de lo esperado", SAND, 2.0), ("DÉFICIT", "En alza", "cuentas en rojo", GOLD, 3.5)], title="¿POR QUÉ TANTO FRENO?")
v_hormuz = dict(type="map", view=[((45, 26), 30), ((53, 26.5), 14)], move=(0.5, 5), overlays=[(["SAU"], SAND), (["IRN"], (0.5, 0.52, 0.56))], names=NAMES_ME + [(54.5, 31.0, "IRÁN", 26)],
                marks=[(56.4, 26.6, "ESTRECHO DE ORMUZ", COR, 2.0, "r")], xs=[(56.4, 26.6, 4.5)],
                cards=[("ANTES DE LA GUERRA", "≈ 1/5", "del petróleo del mundo pasaba por acá", GOLD, 7.0), ("ANCHO MÍNIMO", "≈ 33 km", "", MIR, 11.0)], cards_x=110, cards_y=520, card_w=470, card_h=150, title="28 DE FEBRERO DE 2026")
v_tanker = dict(type="td", clip=("petrolero", {"shot": "blocked"}), dim=0.3, labels=[(980, 600, "Tráfico normal: cerrado", COR, 2.0)])
v_pipe = dict(type="map", view=[((44, 25), 20), ((42, 25.5), 17)], move=(0.5, 8), overlays=[(["SAU"], SAND)], names=NAMES_ME,
              marks=[(49.67, 25.94, "Campos del este", GOLD, 0.8, "r"), (38.06, 24.09, "YANBU", TEAL, 4.5, "l")], paths=[(PIPE, GOLD, 1.5, 3.5, 9)], xs=[(56.4, 26.6, 0.2)],
              cards=[("OLEODUCTO ESTE-OESTE", "1.200 km", "hasta el mar Rojo", GOLD, 5.5), ("CAPACIDAD", "≈ 7 M", "barriles por día", TEAL, 8.5)], cards_x=1380, cards_y=560, card_h=150)
v_redsea = dict(type="map", view=[((42, 25.5), 17), ((37.2, 26.5), 9)], move=(0.3, 4), overlays=[(["SAU"], SAND)], names=NAMES_ME, areas=[(NEOM_AREA, TEAL, 2.5)],
                marks=[(38.06, 24.09, "Yanbu", TEAL, 0.5, "l"), (39.17, 21.49, "Yeda", TEAL, 1.0, "l"), (35.69, 27.35, "Puerto de NEOM", GOLD, 3.0, "l")], paths=[(PIPE, GOLD, 0.0, 0.1, 7)],
                title="LA COSTA QUE AHORA VALE ORO")
v_port = dict(type="td", clip=("puerto", {"shot": "orbit"}), dim=0.25,
              cards=[("INVERSIÓN EXTRA", "≈ US$ 3.000 M", "para Oxagon (Semafor)", GOLD, 1.5), ("TERMINAL NUEVA", "1,5 M", "contenedores de 20 pies por año", TEAL, 14.0), ("DEMORA", "2027", "para el gran aumento de actividad", COR, 19.0), ("DESAFÍO", "830 km", "de Yeda y sin tren", SAND, 25.5)], cards_x=1400, cards_y=150, card_h=150)
v_deficit = dict(type="bars", items=[("Déficit 2025", 276.6, "276.600 M riales", COR, 0.8), ("Proyectado 2027", 191, "≈ 191.000 M (3,6 % del PIB)", SAND, 4.0)], max=300, y0=420, gap=170, title="LAS CUENTAS EN ROJO", sub="Ministerio de Finanzas de Arabia Saudita")
v_h2 = dict(type="td", clip=("hidrogeno", {"shot": "build"}), dim=0.25,
            cards=[("INVERSIÓN", "US$ 8.500 M", "ACWA Power, Air Products y NEOM", GOLD, 1.0), ("ENERGÍA", "≈ 4 GW", "solar y eólica", TEAL, 4.0), ("HIDRÓGENO", "600 t/día", "puesta en marcha: ago 2026", GRN, 7.0)], cards_x=1400, cards_y=170, card_h=150)
v_h2b = dict(type="td", clip=("hidrogeno", {"shot": "flow"}), dim=0.25, labels=[(480, 420, "H₂ → amoníaco (NH₃)", TEAL, 1.0)],
             cards=[("AMONÍACO", "1,2 M t", "por año, como máximo", COR, 3.0)], cards_x=1400, cards_y=560)
v_dc = dict(type="td", clip=("datacenter", {"shot": "inside"}), dim=0.25, off=0.5)
v_dc2 = dict(type="td", clip=("datacenter", {"shot": "orbit"}), dim=0.25,
             cards=[("DATAVOLT", "US$ 5.000 M", "acuerdo de 2025", GOLD, 1.0), ("POTENCIA", "1,5 GW", "campus de IA en Oxagon", TEAL, 4.0)], cards_x=1400, cards_y=170, card_h=150)
v_dc3 = dict(type="td", clip=("datacenter", {"shot": "cooling"}), dim=0.25, labels=[(700, 560, "Agua de mar para enfriar", TEAL, 1.5), (1150, 400, "Sol para la energía", GOLD, 4.0)])
v_servers = dict(type="td", clip=("theline", {"shot": "cut"}), off=4.0, dim=0.4, stamp=("¿CIUDAD PARA SERVIDORES?", 2.5, TEAL), stamp_y=480)
v_cities = dict(type="cities", items=[("Ciudad Lineal (Madrid)", "1882", "lineal", "Anillo previsto de 53 km; se hizo solo un primer tramo", SAND, 6.0),
                                       ("Brasilia", "1960", "avion", "Hecha en ~41 meses; hoy ~2,8 M en el Distrito Federal", GRN, 27.0),
                                       ("Masdar (Abu Dabi)", "2006", "masdar", "Meta: 50.000 habitantes; ~5.000 en 2023", MIR, 59.0),
                                       ("Nusantara (Indonesia)", "2022", "nusa", "Para 2027 recibió menos de 1/3 de lo pedido", COR, 70.5)], title="CIUDADES DESDE CERO")
v_lesson = dict(type="td", clip=("theline", {"shot": "sunset"}), off=6.0, dim=0.45)
v_views = dict(type="split", cols=[("A FAVOR", GRN, [("Sin proyectos audaces no hay innovación", 5.5), ("Deja puerto, hidrógeno y centros de datos", 10.0), ("Ajustar no es fracasar (el PIF dice que reprioriza)", 15.0)], 4.2),
                                   ("EN CONTRA", COR, [("Nunca tuvo sentido económico ni urbano", 22.5), ("Decenas de miles de millones en una vidriera", 26.0), ("Un costo humano demasiado alto", 29.5)], 21.5)], title="LAS DOS MIRADAS")
v_final = dict(type="td", clip=("theline", {"shot": "fly"}), off=4.0, dim=0.45)
v_recap = dict(type="recap", items=[("The Line: 9 millones de personas en 170 km. Hoy, frenada al menos hasta después de 2030.", 3.0), ("Geometría, costos y costo humano la pusieron en duda; el déficit y la guerra cambiaron las prioridades.", 11.8), ("NEOM no desaparece: puerto, hidrógeno verde y centros de datos.", 22.0)], title="EN 3 PUNTOS")
v_ask = dict(type="split", cols=[("¿SEGUIR?", GRN, [], 0.3), ("¿ACHICAR?", GOLD, [], 1.3), ("¿CANCELAR?", COR, [], 2.3)], h=200, y=380, title="SI DECIDIERAS VOS…")
v_walk = dict(type="counter", walker=True, items=[[960, 440, 190, 34, "", " horas", "caminando a 5 km/h, sin parar", 0.6, 2.2, GOLD]], note="", note_at=3.0, title="A PIE")
v_pif = dict(type="cards", cards=[("LIV GOLF", "Sin fondos", "tras ≈ US$ 5.000 M", COR, 1.0), ("MUKAAB (RIAD)", "En pausa", "el cubo gigante", SAND, 7.0), ("PRIORIDAD", "Puertos y datos", "según Semafor", TEAL, 11.0)], title="EL FONDO AJUSTA", sub="Semafor, mayo de 2026")
v_pipe2 = dict(type="map", view=[((42, 22), 22), ((42, 20), 24)], move=(0.5, 8), overlays=[(["SAU"], SAND), (["YEM"], COR)], names=NAMES_ME + [(47.5, 15.5, "YEMEN", 24)],
               paths=[(PIPE, GOLD, 0.0, 0.1, 9)], xs=[(44.5, 24.9, 1.5)], marks=[(44.5, 24.9, "Drones (sep 2026)", COR, 1.2, "c"), (44.2, 15.4, "Hutíes: «bloqueo»", COR, 8.0, "r")],
               note="Ubicaciones aproximadas")
v_electro = dict(type="electro", title="¿QUÉ ES EL HIDRÓGENO VERDE?")
v_views2 = dict(type="split", cols=[("UNA TERCERA MIRADA", GOLD, [("Menos ciudad del futuro…", 0.8), ("…más polo industrial y logístico", 3.0)], 0.3)], h=380, y=330)
v_end = dict(type="endcard")

LINES = [
    # ---- GANCHO
    L("Imaginá un espejo de ciento setenta kilómetros de largo, parado en medio del desierto. Medio kilómetro de alto. Y adentro, una ciudad para nueve millones de personas.", v_cold,
      "Imaginá un espejo de 170 kilómetros de largo, parado en medio del desierto. Medio kilómetro de alto. Y adentro, una ciudad para 9 millones de personas.", ["170", "espejo", "9", "millones"], "Intro"),
    L("Sin autos. Sin calles. Con todo a cinco minutos a pie, y un tren que la cruza de punta a punta en veinte minutos.", v_cold,
      "Sin autos. Sin calles. Con todo a 5 minutos a pie, y un tren que la cruza de punta a punta en 20 minutos.", ["autos.", "calles.", "20", "minutos."]),
    L("Así la presentó Arabia Saudita en dos mil veintidós. Se llama The Line, La Línea. Y era la joya de NEOM, un megaproyecto anunciado con quinientos mil millones de dólares.", v_cold2,
      "Así la presentó Arabia Saudita en 2022. Se llama The Line, La Línea. Y era la joya de NEOM, un megaproyecto anunciado con 500.000 millones de dólares.", ["The", "Line,", "NEOM,", "500.000"]),
    L("Hoy, a fines de dos mil veintiséis, las obras de The Line están frenadas. Se cancelaron contratos, se perdió un evento internacional, y el país va a gastar miles de millones solo en cancelar.", v_stop,
      "Hoy, a fines de 2026, las obras de The Line están frenadas. Se cancelaron contratos, se perdió un evento internacional, y el país va a gastar miles de millones solo en cancelar.", ["frenadas.", "cancelar."]),
    L("¿Qué pasó? ¿Era un delirio imposible desde el principio, o un plan audaz al que le tocó el peor momento?", v_stop, hl=["delirio", "audaz"]),
    L("En este video vamos a ver cómo iba a funcionar por dentro, qué se construyó de verdad, cuánto costó, y qué tiene que ver una guerra en el golfo Pérsico con el futuro de esta ciudad.", v_menu, hl=["dentro,", "verdad,", "guerra"]),
    L("Y al final te cuento qué queda en pie. Porque algo queda. Y es bastante inesperado.", v_menu, hl=["queda", "inesperado."]),

    # ---- 1. EL SUEÑO
    L("Empecemos por el principio. Octubre de dos mil diecisiete, en Riad. En un foro de inversores, el príncipe heredero Mohamed bin Salmán anuncia un proyecto que suena a ciencia ficción.", v_globe,
      "Empecemos por el principio. Octubre de 2017, en Riad. En un foro de inversores, el príncipe heredero Mohamed bin Salmán anuncia un proyecto que suena a ciencia ficción.", ["2017,", "Riad.", "ciencia", "ficción."], "El sueño de NEOM"),
    L("Se llama NEOM. El nombre mezcla el prefijo griego neo, que significa nuevo, con la letra eme de mustaqbal, que en árabe quiere decir futuro. O sea: nuevo futuro.", v_neo,
      "Se llama NEOM. El nombre mezcla el prefijo griego neo, que significa nuevo, con la letra M de mustaqbal, que en árabe quiere decir futuro. O sea: nuevo futuro.", ["NEOM.", "nuevo,", "futuro."]),
    L("Y el lugar es enorme: veintiséis mil quinientos kilómetros cuadrados en el noroeste del país, casi del tamaño de Bélgica, frente al mar Rojo y muy cerca de Egipto y de Jordania.", v_map_neom,
      "Y el lugar es enorme: 26.500 kilómetros cuadrados en el noroeste del país, casi del tamaño de Bélgica, frente al mar Rojo y muy cerca de Egipto y de Jordania.", ["26.500", "Bélgica,", "Rojo"]),
    L("La idea era construir desde cero una región entera: un puerto industrial, una estación de esquí en las montañas, islas de lujo… y en el centro de todo, una ciudad como nunca se había visto.", v_map_parts,
      hl=["puerto", "esquí", "islas", "ciudad"]),
    L("Algunos documentos de planificación de esa época, que publicó el Wall Street Journal en dos mil diecinueve, incluían ideas como una luna artificial, playas que brillan de noche, y hasta dinosaurios robot.", v_ideas,
      "Algunos documentos de planificación de esa época, que publicó el Wall Street Journal en 2019, incluían ideas como una luna artificial, playas que brillan de noche, y hasta dinosaurios robot.", ["luna", "artificial,", "brillan", "dinosaurios", "robot."]),
    L("Sí. Dinosaurios robot. Pero la idea que de verdad se iba a construir llegó en enero de dos mil veintiuno: The Line.", v_ideas,
      "Sí. Dinosaurios robot. Pero la idea que de verdad se iba a construir llegó en enero de 2021: The Line.", ["Dinosaurios", "The", "Line."]),
    L("Y como si fuera poco, también aparecían taxis voladores y robots para limpiar la casa. El futuro, versión deluxe.", v_ideas, hl=["taxis", "voladores", "robots"]),
    L("En julio de dos mil veintidós se mostró el diseño completo. Dos rascacielos paralelos de quinientos metros de alto, separados por un patio de doscientos metros, que corren en línea recta durante ciento setenta kilómetros, desde la costa hasta las montañas.", v_build,
      "En julio de 2022 se mostró el diseño completo. Dos rascacielos paralelos de 500 metros de alto, separados por un patio de 200 metros, que corren en línea recta durante 170 kilómetros, desde la costa hasta las montañas.", ["500", "200", "170", "kilómetros,"]),

    # ---- 2. CÓMO FUNCIONA
    L("¿Pero cómo se vive adentro de una línea? Vamos a abrirla.", v_cut, hl=["adentro", "abrirla."], section="Cómo iba a funcionar"),
    L("Según el diseño oficial, la ciudad no se organiza a lo ancho, como las nuestras, sino hacia arriba. Viviendas, oficinas, escuelas y parques, apilados en capas, unos sobre otros.", v_cut, hl=["arriba.", "capas,"]),
    L("La promesa era que todo lo que necesitás en el día, el almacén, la escuela, el médico, quede a cinco minutos caminando. Pero en vertical: ascensores en lugar de calles.", v_section,
      "La promesa era que todo lo que necesitás en el día, el almacén, la escuela, el médico, quede a 5 minutos caminando. Pero en vertical: ascensores en lugar de calles.", ["5", "minutos", "ascensores"]),
    L("Imaginá un día según el folleto: te levantás en un piso alto, bajás en ascensor a una plaza con árboles, dejás a los chicos en la escuela unos pisos más abajo, y te tomás el tren a la otra punta. Sin ver un solo auto.", v_section, hl=["folleto:", "ascensor", "árboles,", "auto."]),
    L("Para los viajes largos, un tren de alta velocidad subterráneo recorrería los ciento setenta kilómetros en solo veinte minutos.", v_train,
      "Para los viajes largos, un tren de alta velocidad subterráneo recorrería los 170 kilómetros en solo 20 minutos.", ["tren", "170", "20"]),
    L("Hacé la cuenta: para eso, el tren tendría que ir a unos quinientos diez kilómetros por hora de promedio. Hoy ningún tren comercial del mundo viaja tan rápido.", v_train,
      "Hacé la cuenta: para eso, el tren tendría que ir a unos 510 kilómetros por hora de promedio. Hoy ningún tren comercial del mundo viaja tan rápido.", ["510", "ningún"]),
    L("Nada de autos, nada de calles, cero emisiones y energía cien por ciento renovable. Y por fuera, una fachada de espejo para que la ciudad se funda con el paisaje.", v_sunset,
      "Nada de autos, nada de calles, cero emisiones y energía 100 % renovable. Y por fuera, una fachada de espejo para que la ciudad se funda con el paisaje.", ["cero", "100", "espejo"]),
    L("Todo eso en apenas treinta y cuatro kilómetros cuadrados. Y acá aparece el primer número que asusta.", v_dens,
      "Todo eso en apenas 34 kilómetros cuadrados. Y acá aparece el primer número que asusta.", ["34", "asusta."]),
    L("Nueve millones de personas en esa superficie son unas doscientas sesenta y cinco mil personas por kilómetro cuadrado. Manhattan, una de las zonas más densas del mundo, tiene unas veintiocho mil. The Line sería casi diez veces más densa que Manhattan.", v_dens,
      "9 millones de personas en esa superficie son unas 265.000 personas por kilómetro cuadrado. Manhattan, una de las zonas más densas del mundo, tiene unas 28.000. The Line sería casi 10 veces más densa que Manhattan.", ["265.000", "28.000.", "10", "veces"]),

    # ---- 3. ESCALA
    L("Hablar de ciento setenta kilómetros es fácil. Imaginarlo, no tanto. Así que vamos a ponerlo al lado de cosas que conocemos.", v_scale,
      "Hablar de 170 kilómetros es fácil. Imaginarlo, no tanto. Así que vamos a ponerlo al lado de cosas que conocemos.", ["170", "Imaginarlo,"], "El tamaño real"),
    L("El Canal de Panamá mide unos ochenta y dos kilómetros. The Line sería como dos canales de Panamá, uno detrás del otro.", v_scale,
      "El Canal de Panamá mide unos 82 kilómetros. The Line sería como dos canales de Panamá, uno detrás del otro.", ["Panamá", "82", "dos"]),
    L("Y si quisieras recorrerla caminando, de punta a punta, a paso normal y sin parar, tardarías unas treinta y cuatro horas. Casi un día y medio.", v_walk,
      "Y si quisieras recorrerla caminando, de punta a punta, a paso normal y sin parar, tardarías unas 34 horas. Casi un día y medio.", ["caminando,", "34", "horas."]),
    L("En altura, quinientos metros es más que el Empire State de Nueva York, y bastante más que la Gran Torre Santiago, el edificio más alto de Sudamérica, con trescientos metros. Eso sí, el Burj Khalifa de Dubái la sigue mirando desde arriba.", v_heights,
      "En altura, 500 metros es más que el Empire State de Nueva York, y bastante más que la Gran Torre Santiago, el edificio más alto de Sudamérica, con 300 metros. Eso sí, el Burj Khalifa de Dubái la sigue mirando desde arriba.", ["500", "Empire", "Santiago,", "Burj", "Khalifa"]),
    L("Ojo: edificios de más de quinientos metros ya existen. Hay un puñado en el mundo. Lo inédito no era la altura: era sostener esa altura durante ciento setenta kilómetros seguidos.", v_heights,
      "Ojo: edificios de más de 500 metros ya existen. Hay un puñado en el mundo. Lo inédito no era la altura: era sostener esa altura durante 170 kilómetros seguidos.", ["existen.", "inédito", "170"]),
    L("Ahora imaginá un edificio así, pero que no termina nunca. Que sigue y sigue, más allá del horizonte. Eso es The Line.", v_top, hl=["nunca.", "horizonte."]),
    L("Y nueve millones de personas es, más o menos, toda la población de una ciudad como Bogotá, metida en una franja de doscientos metros de ancho.", v_top,
      "Y 9 millones de personas es, más o menos, toda la población de una ciudad como Bogotá, metida en una franja de 200 metros de ancho.", ["9", "Bogotá,", "200"]),
    L("Y el ancho, doscientos metros, es más o menos como dos canchas de fútbol puestas una detrás de la otra. Toda la ciudad, en esa franja.", v_top,
      "Y el ancho, 200 metros, es más o menos como dos canchas de fútbol puestas una detrás de la otra. Toda la ciudad, en esa franja.", ["200", "canchas", "franja."]),

    # ---- 4. POR QUÉ
    L("La pregunta obvia es: ¿por qué un país gastaría semejante fortuna en esto? La respuesta tiene nombre: petróleo. O mejor dicho, el miedo a depender del petróleo para siempre.", v_oil,
      hl=["fortuna", "petróleo.", "miedo"], section="Por qué la querían"),
    L("En dos mil veinticinco, más de la mitad de los ingresos del Estado saudí, un cincuenta y cuatro coma cinco por ciento, vino del petróleo. Y nadie sabe cuánto petróleo va a usar el mundo dentro de treinta años.", v_oil,
      "En 2025, más de la mitad de los ingresos del Estado saudí, un 54,5 %, vino del petróleo. Y nadie sabe cuánto petróleo va a usar el mundo dentro de 30 años.", ["mitad", "54,5", "30"]),
    L("Por eso, en dos mil dieciséis, el gobierno lanzó la Visión dos mil treinta: un plan para diversificar la economía con turismo, industria, tecnología y megaproyectos que atraigan inversión y talento extranjero.", v_v2030,
      "Por eso, en 2016, el gobierno lanzó la Visión 2030: un plan para diversificar la economía con turismo, industria, tecnología y megaproyectos que atraigan inversión y talento extranjero.", ["Visión", "2030:", "diversificar"]),
    L("Y el que pone la plata es el Fondo de Inversión Pública, el fondo soberano del país, que maneja cerca de un billón de dólares y que preside el propio príncipe heredero.", v_v2030,
      "Y el que pone la plata es el Fondo de Inversión Pública, el fondo soberano del país, que maneja cerca de un billón de dólares y que preside el propio príncipe heredero.", ["Fondo", "billón"]),
    L("Y en esa misma vidriera entran otros eventos gigantes: la Exposición Universal de Riad en dos mil treinta y el Mundial de fútbol de dos mil treinta y cuatro.", v_v2030,
      "Y en esa misma vidriera entran otros eventos gigantes: la Exposición Universal de Riad en 2030 y el Mundial de fútbol de 2034.", ["Exposición", "Universal", "Mundial"]),
    L("NEOM iba a ser la vidriera de todo eso: la prueba de que Arabia Saudita podía construir el futuro. Pero desde el primer día hubo gente que hizo las cuentas. Y no le cerraban.", v_vidriera,
      hl=["vidriera", "futuro.", "cerraban."]),

    # ---- 5. LOS PROBLEMAS
    L("El primer problema es pura geometría. Lo calcularon investigadores del Complexity Science Hub de Viena, en un estudio publicado en dos mil veintitrés.", v_commute,
      "El primer problema es pura geometría. Lo calcularon investigadores del Complexity Science Hub de Viena, en un estudio publicado en 2023.", ["geometría.", "Viena,"], "Los problemas de una línea"),
    L("En una ciudad con forma de línea, si elegís a dos personas al azar, en promedio están a cincuenta y siete kilómetros de distancia. Si esa misma superficie fuera un círculo, estarían a menos de tres.", v_commute,
      "En una ciudad con forma de línea, si elegís a dos personas al azar, en promedio están a 57 kilómetros de distancia. Si esa misma superficie fuera un círculo, estarían a menos de 3.", ["57", "círculo,", "3."]),
    L("Según ese estudio, el viaje promedio rondaría una hora, y harían falta por lo menos ochenta y seis estaciones de tren para que todos tengan una cerca.", v_commute2,
      "Según ese estudio, el viaje promedio rondaría una hora, y harían falta por lo menos 86 estaciones de tren para que todos tengan una cerca.", ["hora,", "86"]),
    L("Y cada parada le suma minutos al tren. Con decenas de estaciones, cumplir la promesa de los veinte minutos se vuelve todavía más difícil.", v_commute2,
      "Y cada parada le suma minutos al tren. Con decenas de estaciones, cumplir la promesa de los 20 minutos se vuelve todavía más difícil.", ["parada", "20", "difícil."]),
    L("Es decir: la forma de línea, que es lo más espectacular del diseño, es justamente lo que lo hace menos práctico. Los autores propusieron, medio en broma, construir The Circle en lugar de The Line.", v_commute2,
      hl=["espectacular", "práctico.", "Circle"]),
    L("Un círculo de apenas seis kilómetros y medio de diámetro. Se cruza en bicicleta en unos veinte minutos, sin tren bala.", v_commute2,
      "Un círculo de apenas 6,5 kilómetros de diámetro. Se cruza en bicicleta en unos 20 minutos, sin tren bala.", ["6,5", "bicicleta", "20"]),
    L("El segundo problema es el ambiente. El arquitecto Philip Oldfield, de la Universidad de Nueva Gales del Sur, estimó que solo el vidrio, el acero y el hormigón implicarían unas uno coma ocho gigatoneladas de dióxido de carbono.", v_co2,
      "El segundo problema es el ambiente. El arquitecto Philip Oldfield, de la Universidad de Nueva Gales del Sur, estimó que solo el vidrio, el acero y el hormigón implicarían unas 1,8 gigatoneladas de dióxido de carbono.", ["ambiente.", "1,8", "gigatoneladas"]),
    L("Y hay un problema con las aves. Por esa zona pasa una de las grandes rutas migratorias entre Europa y África: unos dos mil cien millones de aves cada otoño, según una revisión científica de dos mil veinticuatro. Un muro de espejo en el medio puede ser una trampa.", v_birds,
      "Y hay un problema con las aves. Por esa zona pasa una de las grandes rutas migratorias entre Europa y África: unos 2.100 millones de aves cada otoño, según una revisión científica de 2024. Un muro de espejo en el medio puede ser una trampa.", ["aves.", "2.100", "trampa."]),
    L("NEOM respondió que las fachadas tendrían tratamientos para evitar choques, y que habría corredores naturales siguiendo las rutas de migración.", v_birds, hl=["choques,", "corredores"]),
    L("Y el tercer problema, el más grande: la plata. En dos mil veintidós, el príncipe dijo que la primera fase costaría un billón doscientos mil millones de riales: unos trescientos veinte mil millones de dólares.", v_cost,
      "Y el tercer problema, el más grande: la plata. En 2022, el príncipe dijo que la primera fase costaría 1,2 billones de riales: unos 320.000 millones de dólares.", ["plata.", "320.000"]),
    L("Pero según el Wall Street Journal, un documento interno de dos mil veintitrés estimaba que la ciudad completa costaría ocho coma ocho billones de dólares, y que no estaría terminada antes de dos mil ochenta.", v_cost,
      "Pero según el Wall Street Journal, un documento interno de 2023 estimaba que la ciudad completa costaría 8,8 billones de dólares, y que no estaría terminada antes de 2080.", ["8,8", "billones", "2080."]),
    L("Ocho coma ocho billones. Más de diecisiete veces lo que se había anunciado para todo NEOM en dos mil diecisiete.", v_cost2,
      "8,8 billones. Más de 17 veces lo que se había anunciado para todo NEOM en 2017.", ["8,8", "17", "veces"]),

    # ---- 6. COSTO HUMANO
    L("Pero antes de seguir con los números, hay una parte de esta historia que no aparece en los videos promocionales.", v_dark, hl=["promocionales."], section="El costo humano"),
    L("La zona de NEOM no estaba vacía. Ahí vive desde hace generaciones la tribu Huwaitat. El gobierno saudí dice que reubicó a unas seis mil personas, y otras estimaciones hablan de unas veinte mil afectadas.", v_dark,
      "La zona de NEOM no estaba vacía. Ahí vive desde hace generaciones la tribu Huwaitat. El gobierno saudí dice que reubicó a unas 6.000 personas, y otras estimaciones hablan de unas 20.000 afectadas.", ["vacía.", "Huwaitat.", "6.000", "20.000"]),
    L("En dos mil veinte, Abdul Rahim al Huwaiti, un hombre que se negaba públicamente a dejar su casa, murió en un operativo de las fuerzas de seguridad.", v_hum,
      "En 2020, Abdul Rahim al Huwaiti, un hombre que se negaba públicamente a dejar su casa, murió en un operativo de las fuerzas de seguridad.", ["2020,", "murió"]),
    L("Después, tres hombres de su tribu fueron condenados a muerte. Organizaciones de derechos humanos y expertos de la ONU dicen que fue por resistirse al desalojo. El gobierno saudí lo niega: afirma que fueron condenados por terrorismo.", v_hum2,
      hl=["condenados", "ONU", "niega:", "terrorismo."]),
    L("Y en dos mil veinticuatro, un coronel saudí exiliado le dijo a la BBC que le habían ordenado usar fuerza letal contra quienes no se fueran. La BBC aclaró que no pudo verificar su testimonio de forma independiente.", v_quote,
      "Y en 2024, un coronel saudí exiliado le dijo a la BBC que le habían ordenado usar fuerza letal contra quienes no se fueran. La BBC aclaró que no pudo verificar su testimonio de forma independiente.", ["BBC", "letal", "verificar"]),
    L("Son hechos que conviene tener en cuenta cuando se habla de la ciudad del futuro. Ahora sí, volvamos al desierto: ¿qué se construyó de verdad?", v_quote, hl=["hechos", "verdad?"]),

    # ---- 7. LO CONSTRUIDO
    L("Las máquinas empezaron a mover tierra en octubre de dos mil veintiuno. Y desde el espacio, las imágenes satelitales mostraron algo impresionante: una zanja recta, de kilómetros y kilómetros, cruzando el desierto.", v_dig,
      "Las máquinas empezaron a mover tierra en octubre de 2021. Y desde el espacio, las imágenes satelitales mostraron algo impresionante: una zanja recta, de kilómetros y kilómetros, cruzando el desierto.", ["2021.", "satelitales", "zanja"], "Lo que se construyó"),
    L("En febrero de dos mil veinticinco, NEOM anunció el arranque del primer tramo: Hidden Marina, el puerto escondido. Dos kilómetros y medio de largo, quinientos metros de alto, para más de doscientas mil personas.", v_marina,
      "En febrero de 2025, NEOM anunció el arranque del primer tramo: Hidden Marina, el puerto escondido. 2,5 kilómetros de largo, 500 metros de alto, para más de 200.000 personas.", ["Hidden", "Marina,", "2,5", "200.000"]),
    L("Para que te des una idea: la superficie construida de ese solo tramo, veintiún millones de metros cuadrados, es unas sesenta veces la del Burj Khalifa.", v_marina,
      "Para que te des una idea: la superficie construida de ese solo tramo, 21 millones de metros cuadrados, es unas 60 veces la del Burj Khalifa.", ["21", "60", "veces"]),
    L("Según la empresa, ya había más de ciento cuarenta mil trabajadores en el proyecto. Y ahí iba a estar uno de los estadios del Mundial de fútbol de dos mil treinta y cuatro, colgado a trescientos cincuenta metros de altura.", v_stadium,
      "Según la empresa, ya había más de 140.000 trabajadores en el proyecto. Y ahí iba a estar uno de los estadios del Mundial de fútbol de 2034, colgado a 350 metros de altura.", ["140.000", "Mundial", "350"]),
    L("Mientras tanto, NEOM inauguró su primer destino: Sindalah, una isla de lujo para yates en el mar Rojo, con una gran fiesta en octubre de dos mil veinticuatro.", v_sindalah,
      "Mientras tanto, NEOM inauguró su primer destino: Sindalah, una isla de lujo para yates en el mar Rojo, con una gran fiesta en octubre de 2024.", ["Sindalah,", "yates", "fiesta"]),
    L("La isla costó cerca de cuatro mil millones de dólares, unas tres veces lo presupuestado. Solo la fiesta habría costado al menos cuarenta y cinco millones. Y según la prensa, al año siguiente seguía cerrada al público.", v_sindalah2,
      "La isla costó cerca de 4.000 millones de dólares, unas tres veces lo presupuestado. Solo la fiesta habría costado al menos 45 millones. Y según la prensa, al año siguiente seguía cerrada al público.", ["4.000", "tres", "45", "cerrada"]),
    L("Ese fue el primer aviso: el sueño estaba saliendo mucho más caro de lo pensado. Y lo que vino después fue un repliegue en cámara lenta.", v_sindalah2, hl=["aviso:", "repliegue"]),

    # ---- 8. EL REPLIEGUE
    L("Abril de dos mil veinticuatro. Bloomberg y el Wall Street Journal informan que la primera etapa ya no sería de decenas de kilómetros, sino de dos coma cuatro kilómetros para dos mil treinta. Los funcionarios lo negaron.", v_shrink,
      "Abril de 2024. Bloomberg y el Wall Street Journal informan que la primera etapa ya no sería de decenas de kilómetros, sino de 2,4 kilómetros para 2030. Los funcionarios lo negaron.", ["2,4", "kilómetros", "negaron."], "El gran repliegue"),
    L("De ciento setenta kilómetros a dos coma cuatro. En pizza se entiende mejor: es como si te prometieran una pizza entera… y te dieran un bocado.", v_pizza,
      "De 170 kilómetros a 2,4. En pizza se entiende mejor: es como si te prometieran una pizza entera… y te dieran un bocado.", ["170", "2,4.", "pizza", "bocado."]),
    L("En noviembre de ese año se fue el director ejecutivo de NEOM. En julio de dos mil veinticinco, el fondo soberano encargó una revisión estratégica. Y en septiembre, según la prensa, las obras de The Line se suspendieron.", v_tl,
      "En noviembre de ese año se fue el director ejecutivo de NEOM. En julio de 2025, el fondo soberano encargó una revisión estratégica. Y en septiembre, según la prensa, las obras de The Line se suspendieron.", ["director", "revisión", "suspendieron."]),
    L("El nuevo director, Aiman al Mudaifer, encabezó una revisión para que NEOM costara menos. Según Semafor, con despidos y una reestructuración.", v_tl,
      hl=["Mudaifer,", "revisión", "despidos"]),
    L("En enero de dos mil veintiséis, el Financial Times informó que el príncipe ya aceptaba una versión mucho más chica, y que el diseño se estaba replanteando.", v_tl,
      "En enero de 2026, el Financial Times informó que el príncipe ya aceptaba una versión mucho más chica, y que el diseño se estaba replanteando.", ["Financial", "Times", "chica,"]),
    L("Ese mismo mes llegó un golpe muy visible: Arabia Saudita postergó los Juegos Asiáticos de Invierno de dos mil veintinueve, que iban a hacerse en Trojena, la estación de esquí de NEOM. Dos semanas después, los juegos se mudaron a Almaty, en Kazajistán.", v_games,
      "Ese mismo mes llegó un golpe muy visible: Arabia Saudita postergó los Juegos Asiáticos de Invierno de 2029, que iban a hacerse en Trojena, la estación de esquí de NEOM. Dos semanas después, los juegos se mudaron a Almaty, en Kazajistán.", ["Juegos", "Invierno", "Trojena,", "Almaty,"]),
    L("En marzo se supo que se habían cancelado los contratos de los túneles. En mayo, el medio Semafor informó que The Line quedaba frenada, al menos hasta después de dos mil treinta.", v_tl2,
      "En marzo se supo que se habían cancelado los contratos de los túneles. En mayo, el medio Semafor informó que The Line quedaba frenada, al menos hasta después de 2030.", ["túneles.", "frenada,", "2030."]),
    L("En el camino también se cayó un contrato de cuatro mil setecientos millones de dólares con la constructora Webuild, entre otros.", v_tl2,
      "En el camino también se cayó un contrato de 4.700 millones de dólares con la constructora Webuild, entre otros.", ["4.700", "Webuild,"]),
    L("Y la meta de población de NEOM para dos mil treinta, que alguna vez fue de un millón y medio de personas, bajó a cien mil como máximo.", v_tl2,
      "Y la meta de población de NEOM para 2030, que alguna vez fue de 1,5 millones de personas, bajó a 100.000 como máximo.", ["1,5", "100.000"]),
    L("Pero el dato más fuerte llegó en junio. Según Semafor, NEOM tiene presupuestados unos dieciséis mil millones de dólares solo para pagar cancelaciones de contratos hasta dos mil treinta. Y hasta ahora se gastaron unos sesenta y cuatro mil millones.", v_money,
      "Pero el dato más fuerte llegó en junio. Según Semafor, NEOM tiene presupuestados unos 16.000 millones de dólares solo para pagar cancelaciones de contratos hasta 2030. Y hasta ahora se gastaron unos 64.000 millones.", ["16.000", "cancelaciones", "64.000"]),
    L("O sea: según esos números, en los próximos años se gastaría más en cancelar proyectos que en construir otros nuevos.", v_money, hl=["cancelar", "construir"]),
    L("Y no fue solo NEOM. El fondo soberano también dejó de financiar la liga de golf LIV, después de poner unos cinco mil millones de dólares, y puso en pausa el Mukaab, un rascacielos en forma de cubo gigante que iba a levantarse en Riad.", v_pif,
      "Y no fue solo NEOM. El fondo soberano también dejó de financiar la liga de golf LIV, después de poner unos 5.000 millones de dólares, y puso en pausa el Mukaab, un rascacielos en forma de cubo gigante que iba a levantarse en Riad.", ["LIV,", "5.000", "Mukaab,", "pausa"]),
    L("Y en octubre, Reuters informó que el estadio colgante del Mundial también se archivaba en silencio.", v_stad_x, hl=["estadio", "archivaba"]),
    L("¿Por qué tanto freno? En parte, por razones de siempre: costos enormes, inversión extranjera más baja de lo esperado, y un déficit que crecía. Pero en dos mil veintiséis apareció algo más. Algo que cambió el mapa de toda la región.", v_why,
      "¿Por qué tanto freno? En parte, por razones de siempre: costos enormes, inversión extranjera más baja de lo esperado, y un déficit que crecía. Pero en 2026 apareció algo más. Algo que cambió el mapa de toda la región.", ["costos", "inversión", "déficit", "mapa"]),

    # ---- 9. EL GIRO
    L("El veintiocho de febrero de dos mil veintiséis, Estados Unidos e Israel atacaron objetivos militares en Irán. E Irán respondió cerrando el estrecho de Ormuz.", v_hormuz,
      "El 28 de febrero de 2026, Estados Unidos e Israel atacaron objetivos militares en Irán. E Irán respondió cerrando el estrecho de Ormuz.", ["Irán.", "Ormuz."], "El giro: Ormuz y el mar Rojo"),
    L("Por ese pasaje, de unos treinta y tres kilómetros de ancho en su parte más angosta, pasaba antes de la guerra cerca de una quinta parte de todo el petróleo que consume el mundo.", v_hormuz,
      "Por ese pasaje, de unos 33 kilómetros de ancho en su parte más angosta, pasaba antes de la guerra cerca de una quinta parte de todo el petróleo que consume el mundo.", ["33", "quinta", "parte"]),
    L("Desde entonces, el estrecho estuvo casi siempre cerrado al tráfico normal. Y Arabia Saudita, que exportaba la mayor parte de su crudo por ahí, tuvo que buscar otra salida.", v_tanker, hl=["cerrado", "salida."]),
    L("Es como si a tu casa le cerraran la puerta principal y tuvieras que sacar todo por la ventana del costado.", v_tanker, hl=["puerta", "ventana"]),
    L("La salida es un oleoducto de mil doscientos kilómetros que cruza el país de este a oeste, hasta el puerto de Yanbu, en el mar Rojo. Puede llevar hasta unos siete millones de barriles por día.", v_pipe,
      "La salida es un oleoducto de 1.200 kilómetros que cruza el país de este a oeste, hasta el puerto de Yanbu, en el mar Rojo. Puede llevar hasta unos 7 millones de barriles por día.", ["oleoducto", "1.200", "Yanbu,", "7"]),
    L("Pero ni esa salida es del todo segura. En septiembre, ataques con drones dañaron el oleoducto y frenaron el bombeo, con reparaciones que llevarían semanas. Y los hutíes de Yemen declararon un bloqueo contra Arabia Saudita, que amenaza también a los barcos del mar Rojo.", v_pipe2,
      hl=["drones", "oleoducto", "hutíes", "bloqueo"]),
    L("Y de repente, la costa del mar Rojo, la misma costa donde está NEOM, se volvió la puerta de salida más valiosa del reino.", v_redsea, hl=["mar", "Rojo,", "valiosa"]),
    L("Es una ironía geográfica: el lugar elegido para una ciudad de ciencia ficción terminó valiendo por algo mucho más antiguo. Estar frente al mar.", v_redsea, hl=["ironía", "mar."]),
    L("Ahí aparece la paradoja: mientras The Line se frena, el puerto de NEOM, en Oxagon, recibe más plata. Según Semafor, unos tres mil millones de dólares adicionales, porque se volvió clave para las nuevas rutas comerciales.", v_port,
      "Ahí aparece la paradoja: mientras The Line se frena, el puerto de NEOM, en Oxagon, recibe más plata. Según Semafor, unos 3.000 millones de dólares adicionales, porque se volvió clave para las nuevas rutas comerciales.", ["paradoja:", "Oxagon,", "3.000"]),
    L("Su nueva terminal está pensada para un millón y medio de contenedores al año. Eso sí, viene con demoras: el gran aumento de actividad recién se espera para dos mil veintisiete.", v_port,
      "Su nueva terminal está pensada para 1,5 millones de contenedores al año. Eso sí, viene con demoras: el gran aumento de actividad recién se espera para 2027.", ["1,5", "demoras:", "2027."]),
    L("Y tiene desafíos: está a unos ochocientos treinta kilómetros de Yeda, sin conexión de tren, y por ahora maneja apenas el cero coma tres por ciento de las importaciones del país.", v_port,
      "Y tiene desafíos: está a unos 830 kilómetros de Yeda, sin conexión de tren, y por ahora maneja apenas el 0,3 % de las importaciones del país.", ["830", "tren,", "0,3"]),
    L("Y las cuentas del reino también sienten el golpe. Dos mil veinticinco cerró con un déficit de doscientos setenta y seis mil seiscientos millones de riales, y el presupuesto de dos mil veintisiete sigue en rojo. Con ese panorama, cada rial cuenta.", v_deficit,
      "Y las cuentas del reino también sienten el golpe. 2025 cerró con un déficit de 276.600 millones de riales, y el presupuesto de 2027 sigue en rojo. Con ese panorama, cada rial cuenta.", ["déficit", "276.600", "rojo."]),

    # ---- 10. LO QUE QUEDA
    L("Entonces, ¿qué queda en pie de NEOM? Te había prometido algo inesperado. Acá va.", v_h2, hl=["queda", "inesperado."], section="Lo que queda en pie"),
    L("Primero, una planta gigante de hidrógeno verde: ocho mil quinientos millones de dólares, unos cuatro gigavatios de energía solar y eólica, y seiscientas toneladas de hidrógeno por día. En agosto de dos mil veintiséis empezó su puesta en marcha.", v_h2,
      "Primero, una planta gigante de hidrógeno verde: 8.500 millones de dólares, unos 4 gigavatios de energía solar y eólica, y 600 toneladas de hidrógeno por día. En agosto de 2026 empezó su puesta en marcha.", ["hidrógeno", "verde:", "8.500", "600"]),
    L("¿Cómo funciona? Con la electricidad del sol y del viento se separa el agua en hidrógeno y oxígeno. Eso se llama electrólisis. Y como para hacerlo no se quema petróleo ni gas, a ese hidrógeno se lo llama verde.", v_electro,
      hl=["electricidad", "hidrógeno", "oxígeno.", "electrólisis.", "verde."]),
    L("¿Para qué sirve? El hidrógeno se convierte en amoníaco, que se puede exportar en barcos y usar como fertilizante o como combustible. Hasta un millón doscientas mil toneladas por año.", v_h2b,
      "¿Para qué sirve? El hidrógeno se convierte en amoníaco, que se puede exportar en barcos y usar como fertilizante o como combustible. Hasta 1,2 millones de toneladas por año.", ["amoníaco,", "barcos", "1,2"]),
    L("Y segundo, lo más inesperado: centros de datos para inteligencia artificial.", v_dc, hl=["centros", "datos", "inteligencia", "artificial."]),
    L("En dos mil veinticinco, la empresa DataVolt firmó un acuerdo de cinco mil millones de dólares para construir en Oxagon un campus de centros de datos de uno coma cinco gigavatios.", v_dc2,
      "En 2025, la empresa DataVolt firmó un acuerdo de 5.000 millones de dólares para construir en Oxagon un campus de centros de datos de 1,5 gigavatios.", ["DataVolt", "5.000", "1,5"]),
    L("¿Por qué ahí? Porque los centros de datos generan muchísimo calor. Y NEOM tiene sol de sobra para la energía, y todo el mar Rojo al lado para enfriar.", v_dc3, hl=["calor.", "sol", "enfriar."]),
    L("Para la inteligencia artificial, la electricidad y la forma de enfriar las máquinas se volvieron recursos tan buscados como el petróleo lo fue en el siglo veinte.", v_dc3,
      "Para la inteligencia artificial, la electricidad y la forma de enfriar las máquinas se volvieron recursos tan buscados como el petróleo lo fue en el siglo XX.", ["electricidad", "enfriar", "petróleo"]),
    L("Según el Financial Times, hasta se analiza que parte de lo ya construido para The Line termine alojando centros de datos.", v_servers, hl=["construido", "centros"]),
    L("Pensalo un segundo: la ciudad diseñada para nueve millones de personas podría terminar siendo… una ciudad para servidores.", v_servers,
      "Pensalo un segundo: la ciudad diseñada para 9 millones de personas podría terminar siendo… una ciudad para servidores.", ["9", "millones", "servidores."]),

    # ---- 11. CIUDADES DESDE CERO
    L("Ahora, ¿esto es un fracaso único? En realidad, construir ciudades desde cero es una de las apuestas más difíciles de la historia. Y The Line ni siquiera es la primera línea.", v_cities,
      hl=["único?", "cero", "primera"], section="Ciudades desde cero"),
    L("En mil ochocientos ochenta y dos, el urbanista español Arturo Soria imaginó la Ciudad Lineal: una ciudad a lo largo de un tranvía. En Madrid se proyectó un anillo de cincuenta y tres kilómetros, pero se urbanizó solo un primer tramo. Hoy es una avenida que lleva su nombre.", v_cities,
      "En 1882, el urbanista español Arturo Soria imaginó la Ciudad Lineal: una ciudad a lo largo de un tranvía. En Madrid se proyectó un anillo de 53 kilómetros, pero se urbanizó solo un primer tramo. Hoy es una avenida que lleva su nombre.", ["1882,", "Ciudad", "Lineal:", "53"]),
    L("Brasilia es el caso contrario: se construyó en unos cuarenta y un meses y se inauguró en mil novecientos sesenta. Hoy en el Distrito Federal viven unos dos coma ocho millones de personas. Funcionó, aunque muchos critican que se diseñó pensando en el auto.", v_cities,
      "Brasilia es el caso contrario: se construyó en unos 41 meses y se inauguró en 1960. Hoy en el Distrito Federal viven unos 2,8 millones de personas. Funcionó, aunque muchos critican que se diseñó pensando en el auto.", ["Brasilia", "41", "2,8", "Funcionó,"]),
    L("Un detalle lindo: vista desde arriba, la parte central de Brasilia tiene forma de avión.", v_cities, hl=["avión."]),
    L("Una diferencia clave: Brasilia era la nueva capital. El gobierno se mudó, y con él llegaron miles de empleos públicos. La gente tenía una razón concreta para ir.", v_cities, hl=["capital.", "empleos", "razón"]),
    L("Masdar, en Abu Dabi, prometía ser una ciudad sin emisiones con unos cincuenta mil habitantes para dos mil dieciséis. En dos mil veintitrés vivían ahí unas cinco mil personas.", v_cities,
      "Masdar, en Abu Dabi, prometía ser una ciudad sin emisiones con unos 50.000 habitantes para 2016. En 2023 vivían ahí unas 5.000 personas.", ["Masdar,", "50.000", "5.000"]),
    L("Y Nusantara, la nueva capital de Indonesia, sigue en obra: para dos mil veintisiete recibió menos de un tercio del presupuesto que había pedido.", v_cities,
      "Y Nusantara, la nueva capital de Indonesia, sigue en obra: para 2027 recibió menos de un tercio del presupuesto que había pedido.", ["Nusantara,", "tercio"]),
    L("La lección se repite: dibujar una ciudad es fácil. Lo difícil es convencer a millones de personas de que se muden… y pagar todo hasta que lleguen.", v_lesson, hl=["dibujar", "fácil.", "convencer", "pagar"]),

    # ---- 12. LAS DOS MIRADAS
    L("Entonces, ¿The Line fue un error? Depende a quién le preguntes.", v_views, hl=["error?", "preguntes."], section="Las dos miradas"),
    L("Sus defensores dicen que sin proyectos audaces no hay innovación. Que NEOM deja infraestructura real: un puerto, hidrógeno, centros de datos. Y que ajustar un plan a la realidad no es fracasar. El propio fondo soberano dijo que no canceló proyectos, sino que reordenó prioridades.", v_views,
      hl=["defensores", "innovación.", "infraestructura", "prioridades."]),
    L("Sus críticos dicen que el diseño nunca tuvo sentido económico ni urbano, que se gastaron decenas de miles de millones en una vidriera, y que el costo humano para la gente que vivía ahí fue demasiado alto.", v_views,
      hl=["críticos", "vidriera,", "humano"]),
    L("Y hay una mirada intermedia: que NEOM termine siendo menos una ciudad del futuro y más un polo industrial y logístico. Menos espectacular, pero quizás más útil.", v_views2, hl=["intermedia:", "industrial", "útil."]),
    L("Lo que sí está claro es esto: la ciudad espejo de ciento setenta kilómetros, como se presentó en dos mil veintidós, hoy no está en construcción. Y su futuro es, como mínimo, mucho más chico.", v_final,
      "Lo que sí está claro es esto: la ciudad espejo de 170 kilómetros, como se presentó en 2022, hoy no está en construcción. Y su futuro es, como mínimo, mucho más chico.", ["170", "no", "chico."]),

    # ---- CIERRE
    L("Resumiendo en tres puntos. Uno: The Line prometía nueve millones de personas en ciento setenta kilómetros. Hoy sus obras están frenadas, al menos hasta después de dos mil treinta.", v_recap,
      "Resumiendo en tres puntos. Uno: The Line prometía 9 millones de personas en 170 kilómetros. Hoy sus obras están frenadas, al menos hasta después de 2030.", ["Uno:", "frenadas,"], "Cierre"),
    L("Dos: la geometría, los costos y el costo humano la pusieron en duda desde el principio. Y el déficit y la guerra en el golfo terminaron de cambiar las prioridades.", v_recap, hl=["Dos:", "guerra"]),
    L("Y tres: NEOM no desaparece. Se transforma: puerto, hidrógeno verde y centros de datos, en una costa que hoy vale más que nunca.", v_recap, hl=["tres:", "transforma:"]),
    L("Y ahora te pregunto a vos: si fueras el que decide, ¿seguirías construyendo The Line, la achicarías, o la cancelarías del todo? Contame en los comentarios, que los leo y respondo.", v_ask, hl=["seguirías", "achicarías,", "cancelarías", "comentarios,"]),
    L("Y si te gustó, suscribite a GeoCuark: acá explicamos lo que está cambiando el mundo.", v_end,
      "Y si te gustó, suscribite a GeoQuark: acá explicamos lo que está cambiando el mundo.", ["suscribite", "GeoQuark:"]),
]

TRANS = ["mirror", "blinds", "iris", "scan", "slice", "glitch", "sand", "zoom", "mirror", "iris", "scan", "blinds", "slice"]
OUTNAME = "GeoQuark - The Line, que paso con la ciudad espejo.mp4"

if __name__ == "__main__":
    mode = sys.argv[1]
    V = l2.Long2(LINES, HERE, P=P, seed=SEED, transitions=TRANS)
    S = V.S; T = V.total
    bounds = [0] + S[1:] + [T]
    if mode == "info":
        print(round(T / 60, 2), "min", sum(len(l["say"].split()) for l in LINES), "palabras"); print("\n".join(V.chapters()))
        for i, (a, b) in enumerate(V.groups):
            print(i, a, b, round(S[a], 1), round((S[b + 1] if b + 1 < len(S) else T) - S[a], 1), LINES[a]["vis"]["type"], [round(S[q] - S[a], 1) for q in range(a, b + 1)])
    elif mode == "stills":
        ts = [float(x) for x in sys.argv[2:]] if len(sys.argv) > 2 else [S[i] + 3 for i in range(0, len(S), 3)]
        ims = []
        for t in ts:
            im = cv2.resize(gq._apply_fx(V.frame(t), t)[..., :3], (640, 360)); cv2.putText(im, f"{t:.1f}", (8, 24), 0, 0.7, (0, 255, 255), 2); ims.append(im)
        while len(ims) % 3: ims.append(np.zeros_like(ims[0]))
        out = sys.argv[-1] if sys.argv[-1].endswith(".jpg") else os.path.join(HERE, "sheet.jpg")
        cv2.imwrite(os.path.join(HERE, "sheet.jpg"), np.vstack([np.hstack(ims[i:i + 3]) for i in range(0, len(ims), 3)]))
        print(round(T / 60, 2), "min")
    elif mode == "still":
        t = float(sys.argv[2]); cv2.imwrite(sys.argv[3], gq._apply_fx(V.frame(t), t)[..., :3])
    elif mode == "prep3d":   # pre-renderiza todos los clips 3D (se cachean)
        import longform2
        for (i, j) in (V.groups[::-1] if sys.argv[-1] == "rev" else V.groups):
            v = LINES[i]["vis"]
            if v["type"] in ("td", "inset"):
                D = (S[j + 1] if j + 1 < len(S) else T) - S[i]; model, params = v["clip"]
                print("3D", i, model, params, round(D, 1), flush=True)
                V.clip(id(v), model, D + 1.2 + v.get("off", 0), params, size=v.get("csize") if v["type"] == "inset" else None)
    elif mode == "render":
        only = set(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else None
        gq.render(V.frame, l2.W, l2.H, T, bounds, HERE, "long", only=only, crf=23, maxrate="3M")
    elif mode == "final":
        files = [os.path.join(HERE, "scenes", f"s{i:02d}.mp4") for i in range(len(bounds) - 1)]
        sec_starts = [i for i, l in enumerate(LINES) if l.get("section")]
        sfx = [("boom", S[i] - 0.1, 0.5) for i in sec_starts[1:]] + [("riser", S[i] - 1.7, 0.16) for i in sec_starts[1:]]
        sfx += [("ding", S[i] + 2.2, 0.10) for i, l in enumerate(LINES) if l["vis"].get("stamp")]
        # una sección de música por capítulo
        class TLs: pass
        tl2 = TLs(); tl2.total = V.tl.total; tl2.durs = V.tl.durs; tl2.starts = V.tl.starts
        gq.mix_audio(V.tl, os.path.join(HERE, "aud"), os.path.join(HERE, "mix.wav"), sfx=sfx, seed=SEED, style=MUSIC_BASE, section_styles=SECTION_STYLES, chapter_starts=[S[i] for i in sec_starts])
        out = os.path.join(HERE, OUTNAME)
        gq.assemble(files, os.path.join(HERE, "mix.wav"), out)
        print("MB", gq.fit_size(out, 95, height=720, two_pass=True, preset="slow", abr=112))
        json.dump(V.chapters(), open(os.path.join(HERE, "chapters.json"), "w"), ensure_ascii=False)
        print("done", T)
