import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = "videos/2026-12-21-centros-de-datos.mp4"; f = "../../" + F
ch = json.load(open("chapters.json")) if os.path.exists("chapters.json") else []
d = float(subprocess.check_output(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", f])) if os.path.exists(f) else 0
desc = """Escribís una pregunta, tocás enviar y en dos segundos una inteligencia artificial te contesta. En el medio, tu pregunta cruzó un océano, entró en un edificio sin ventanas, pasó por una máquina que pesa como una camioneta… y calentó agua.

Hoy la seguimos en animación 3D: del celular al chip y de vuelta. Cuánta luz gasta de verdad, si es cierto lo de la botella de agua, por qué la red eléctrica tiembla, quién paga la factura, qué pasa en Uruguay, Chile, México, Brasil y Argentina, y por qué quieren llevar los servidores al espacio.

👇 Si mañana quisieran poner un centro de datos en tu ciudad, ¿qué firmarías: sí, no o "sí, pero…"? Contame en los comentarios, que los leo y respondo.

⏱️ CAPÍTULOS
""" + "\n".join(ch) + """

📚 FUENTES PRINCIPALES
AIE, Key Questions on Energy and AI (2026): https://www.iea.org/reports/key-questions-on-energy-and-ai
OpenAI, energía y agua por consulta (dic. 2026): https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf
NVIDIA, Vera Rubin: https://developer.nvidia.com/blog/nvidia-vera-rubin-pod-seven-chips-five-rack-scale-systems-one-ai-supercomputer/
NVIDIA, refrigeración líquida: https://blogs.nvidia.com/blog/liquid-cooling-ai-factories/
IEEE Spectrum, centro de 5 GW: https://spectrum.ieee.org/5gw-data-center
Agua en EE.UU. (S. Ren y Pacific Institute): https://elperiodicodelaenergia.com/la-sed-de-la-inteligencia-artificial-los-cientificos-ponen-numeros-al-agua-que-consumen-los-centros-de-datos/
OPB, The Dalles: https://www.opb.org/article/2026/01/15/as-googles-water-demands-grow-the-dalles-aims-to-pull-more-from-mount-hood-forest
JLARC, Virginia: https://jlarc.virginia.gov/pdfs/summary/Rpt598Sum-1.pdf
Data Center Knowledge, 3.800 MW: https://www.datacenterknowledge.com/regulations/3-8-gw-load-drop-prompts-potential-pjm-rules
Infobae, Google en Uruguay: https://www.infobae.com/tecno/2026/12/19/google-puso-en-marcha-su-centro-de-datos-en-uruguay-el-segundo-de-america-latina/
IPS, Cerrillos (Chile): https://ipsnoticias.net/2026/10/google-cambia-agua-por-aire-para-enfriar-centro-de-datos-en-chile-pero-se-salta-evaluacion-de-impacto-ambiental/
El Tiempo, centros de datos en América Latina: https://www.eltiempo.com/mundo/latinoamerica/mitos-y-verdades-de-la-fiebre-por-los-centros-de-datos-en-america-latina-3580172
BAE Negocios, proyecto en la Patagonia: https://www.baenegocios.com/politica/openai-en-la-patagonia-el-proyecto-de-usd-25-000-millones-sigue-sin-contrato/
NASA, radiadores de la Estación Espacial: https://www.nasa.gov/wp-content/uploads/2021/02/473486main_iss_atcs_overview.pdf

El contador de kWh y las equivalencias en casas, piscinas y personas son cuentas aproximadas de GeoQuark. Texturas de la Tierra: NASA (dominio público). Animación, voz y edición hechas con ayuda de inteligencia artificial.

🔔 Suscribite para más tecnología, ciencia y geopolítica en 3D.
#InteligenciaArtificial #Tecnologia #CentrosDeDatos"""
t = "¿Qué pasa cuando le preguntás algo a una IA? Seguimos el viaje en 3D"
tags = ["inteligencia artificial", "centros de datos", "data center", "como funciona la inteligencia artificial", "chatgpt", "cuanta agua gasta la ia", "cuanta energia gasta la ia", "nvidia", "chips", "nube", "cables submarinos", "uruguay google", "queretaro centros de datos", "patagonia centro de datos", "chile cerrillos", "energia", "centros de datos en el espacio", "tecnologia explicada", "documental tecnologia", "animacion 3d", "geoquark"]
assert len(t) <= 70 and len(desc.encode()) < 4950 and "<" not in desc and ">" not in desc, (len(t), len(desc.encode()))
json.dump(dict(titulo=t, descripcion=desc, tags=tags, categoria=28, archivo=F, duracion=f"{int(d // 60)}:{int(d % 60):02d}", hecho_con_ia=True, resolucion="1280x720", miniatura="produccion/2026-12-20-datacenter/miniatura.jpg"), open("youtube.json", "w"), ensure_ascii=False, indent=1); print(len(t), len(desc.encode()), d)
