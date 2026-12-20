# Fuentes — largo "Centros de datos de IA: a dónde viaja tu pregunta" (datos revisados el 20/12/2026)

## Energía
- AIE, Key Questions on Energy and AI (2026): centros de datos, 485 TWh en 2025 (~1,5 % de la electricidad mundial), +17 % en un año; ~950 TWh en 2030 (~3 %). Centros dedicados a IA: +50 % en 2025. Transformadores 2–3 años de espera, turbinas de gas ~5 años, conexión a la red 5–10 años en muchos lugares. Memoria de alto ancho de banda escasa al menos hasta fines de 2027. https://iea.blob.core.windows.net/assets/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf
- OpenAI, Inference Water and Energy Use (dic. 2026, muestra de julio): mediana 0,33 Wh, promedio 2,9 Wh; agua en el sitio 0,002 ml mediana / 0,97 ml promedio; agua en las centrales (EE.UU.) 0,91 / 11 ml; −27 % de energía por consulta entre marzo y julio. NO auditado; excluye fabricación, construcción y API; entrenamiento aparte. https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf · https://www.muycomputer.com/2026/12/11/openai-agua-electricidad-chatgpt/ (TV 15 s; microondas 1 min = 51 consultas)
- CUENTAS PROPIAS: 485 TWh/año = 15.379 kWh por segundo. Casa de 200 kWh/mes = 2.400 kWh/año → cada segundo = 6,4 años de una casa. México ~259 TWh y Argentina ~121 TWh de consumo (worldometers.info/es/electricidad): 485 > las dos juntas.

## Adentro
- NVIDIA Vera Rubin NVL72: 72 GPU + 36 CPU, 1,3 millones de piezas, ~1.800 kg ("como una camioneta"), 5.000 cables de cobre, más de 3 km; agua a 45 °C. https://developer.nvidia.com/blog/nvidia-vera-rubin-pod-seven-chips-five-rack-scale-systems-one-ai-supercomputer/
- GPU Rubin: 336.000 millones de transistores, hasta 50 PFLOPS (baja precisión, dato del fabricante). https://www.guru3d.com/story/nvidia-details-rubin-gpu-architecture-with-hbm4-nvlink-6-and-336-billion-transistors/  CUENTA PROPIA: 336e9/8,2e9 = 41 por persona; 50e15/8,2e9 = 6,1 M s = 70 días.
- Refrigeración: entra a 45 °C, sale a ~55 °C; jacuzzi 38–40 °C; ventiladores 85 dB; enfriar llegó a ser hasta 40 % de la electricidad. https://blogs.nvidia.com/blog/liquid-cooling-ai-factories/
- Hyperion (Meta, Luisiana): 5 GW, 11 edificios, ~1/4 de Manhattan, ~4,2 M de casas de EE.UU., 3 centrales de gas, 5.000 trabajadores temporales. https://spectrum.ieee.org/5gw-data-center
- Luz en fibra ~200.000 km/s (telegeography). CUENTA PROPIA: ida y vuelta Buenos Aires–Virginia en línea recta ~85 ms, más en la práctica; parpadeo 100–400 ms (BioNumbers).

## Agua
- Shaolei Ren (UC Riverside), preprint 7/12/2026 SIN revisión por pares: 1.451 centros de EE.UU., 394 M de litros/día en 2024 (incluye centrales) = ~157 piscinas olímpicas. Pacific Institute: de ~1.000 l a 14,8 M l por día; hasta 94 % se evapora; "problema hiperlocal". https://elperiodicodelaenergia.com/la-sed-de-la-inteligencia-artificial-los-cientificos-ponen-numeros-al-agua-que-consumen-los-centros-de-datos/
- The Dalles (Oregón): Google usó ~1/3 del agua de la ciudad en 2024 (el alcalde disputa la cobertura). https://www.opb.org/article/2026/01/15/as-googles-water-demands-grow-the-dalles-aims-to-pull-more-from-mount-hood-forest
- Enfriar con agua gasta ~10 % menos energía que con aire (Google). https://blog.google/outreach-initiatives/sustainability/our-commitment-to-climate-conscious-data-center-cooling/

## Red, facturas, vecinos
- 22/7/2026, norte de Virginia: ~3.800 MW se desconectaron casi a la vez; PJM lo estabilizó en 9 minutos. https://www.datacenterknowledge.com/regulations/3-8-gw-load-drop-prompts-potential-pjm-rules
- Crane (ex Three Mile Island 1), 835 MW, objetivo 2027, contrato de 20 años con Microsoft; el accidente de 1979 fue en la unidad 2. https://gettysburgconnection.org/three-mile-island-restart-clears-environmental-review-with-2027-return-still-targeted/
- xAI, Misisipi: 27 turbinas / 495 MW según la demanda de la NAACP; la empresa dice que son móviles; el 30/10/2026 la jueza dejó avanzar el caso. https://tech-quire.com/articles/xai-naacp-clean-air-act-suit-proceeds/
- PJM: el monitor calcula US$ 29.400 M extra en 4 subastas; la defensoría de Maryland avisa US$ 10–20 más por mes desde junio de 2029. https://www.nationofchange.org/2026/12/09/an-electric-grid-auction-will-let-data-centers-further-push-up-your-bills-consumer-advocate-warns/
- A favor: Georgia, ~US$ 8,50 por mes de alivio en 2029–2031 (según el acuerdo). 3/11/2026: 41 votaciones locales en 10 estados, 40 ganó el límite (Ballotpedia, no oficial). https://www.useluminix.com/reports/industry-analysis/data-center-moratoriums-after-the-midterms
- JLARC Virginia: ~1.500 obreros en el pico, ~50 puestos fijos por edificio típico; la mayoría usa tanta agua como una oficina grande o menos. https://jlarc.virginia.gov/pdfs/summary/Rpt598Sum-1.pdf

## América Latina
- >500 centros, ~1.450 MW, menos de un tercio del norte de Virginia (4.900). https://www.eltiempo.com/mundo/latinoamerica/mitos-y-verdades-de-la-fiebre-por-los-centros-de-datos-en-america-latina-3580172
- Uruguay: Google en Canelones, operativo 17/12/2026, >US$ 850 M, aire + circuito cerrado, ~48.100 l/día, 200–250 puestos estimados. https://www.infobae.com/tecno/2026/12/19/google-puso-en-marcha-su-centro-de-datos-en-uruguay-el-segundo-de-america-latina/
- Chile, Cerrillos: 169 l/s en el proyecto original; tribunal 2024; nuevo con aire aprobado en oct. 2026 sin estudio de impacto; críticas. https://ipsnoticias.net/2026/10/google-cambia-agua-por-aire-para-enfriar-centro-de-datos-en-chile-pero-se-salta-evaluacion-de-impacto-ambiental/  (169 l/s = 14,6 M l/día)
- Querétaro: 17 centros y proyectos sobre un acuífero con déficit de 56,9 M m³/año (por todos los usos); Microsoft reportó 19 M l en un año. https://es-us.noticias.yahoo.com/quer%C3%A9taro-concentra-17-centros-datos-141635156.html · Oxfam: https://oxfam.mx/boletin-la-huella-que-dejan-las-nubes/
- Brasil, Caucaia (TikTok): hasta 300 MW, obra desde enero de 2026, energía renovable según la empresa; en nov. 2026 la justicia ordenó consultar a pueblos indígenas. https://timesbrasil.com.br/empresas-e-negocios/data-center-do-tiktok-no-ceara-como-esta-o-andamento-da-obra-no-brasil/ · https://mais.opovo.com.br/colunistas/vertical/2026/11/24/justica-determina-consulta-a-povos-indigenas-em-obra-de-data-center.html
- Argentina, Neuquén: hasta 500 MW y US$ 25.000 M, carta de intención de oct. 2025; sin contrato ni obra. https://www.baenegocios.com/politica/openai-en-la-patagonia-el-proyecto-de-usd-25-000-millones-sigue-sin-contrato/

## Dinero, memoria, espacio, soluciones
- Cinco empresas: US$ 803.000–828.000 M en 2026 (30/10/2026). https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html
- PitchBook: OpenAI quemaría ~US$ 45.000 M en 2026. https://fortune.com/2026/12/18/pitchbook-analysis-of-openai-finances-altman-sustain-without-continually-returning-to-capital-markets/
- Celulares: +15 % promedio en 4.000 modelos (Counterpoint, dic. 2026). https://wearethefrontier.org/world/2026/12/20/smartphone-prices-rise-ai-memory-shortage
- Órbita: 26 satélites de cómputo al 6/12/2026, ninguno es un centro completo; prototipo de Google 1/10/2026; FCC autorizó hasta 1 M a SpaceX (25/11/2026), primer lanzamiento buscado 3.er trim. 2027. https://satnetfacts.com/space-data-centers · ~17.000 satélites hoy: https://shattered.io/spacex-orbital-data-centers-1-million-satellites-fcc-feasibility-dec-19
- Radiadores de la Estación Espacial: 70 kW, 6 paneles de 23,3 × 3,4 m (NASA) = 475 m². https://www.nasa.gov/wp-content/uploads/2021/02/473486main_iss_atcs_overview.pdf · rack GB200 ~120 kW (IEEE).
- Espoo (Finlandia): bombas de calor en marcha (mayo de 2026); cubriría ~40 % de la calefacción de una zona de 250.000 usuarios; el calor llegaría desde 2027. https://www.datacenterdynamics.com/en/news/fortum-starts-operations-at-two-heat-pump-plants-tied-to-microsoft-district-heating-scheme/
- Centro Europeo de pronóstico: modelo con IA, ~1.000 veces menos energía por pronóstico. https://heise.de/-10294507
