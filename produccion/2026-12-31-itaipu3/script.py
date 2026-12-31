SPOKEN = ['¡Desde mañana, Brasil y Paraguay pagan la luz de Itaipú… sin un precio acordado!',
    'La represa es mitad de cada país, y le da a Paraguay el ochenta y siete por ciento de su luz.',
    'Hoy vence el acuerdo de dos mil veinticuatro… y Brasil no respondió en público el pedido de Paraguay.',
    'Brasil plantea bajar el precio a doce con setenta y seis dólares. Paraguay pide seguir en diecinueve con veintiocho.',
    'Paraguay dice que el precio alto le deja quinientos millones de dólares para obras sociales. Brasil, que la represa ya está pagada.',
    '¿Y lo más loco? Según el ministro paraguayo, mientras tanto cada país paga lo que cree correcto… y las cuentas, después.',
    'Pero ojo: desde dos mil veintisiete, Paraguay tiene que contratar casi el doble de potencia. Aunque baje el precio, su factura sube.',
    '¿Precio al costo, o plata para Paraguay? Te leo en los comentarios. Seguí a GeoCuark: en enero vuelven a negociar, y te cuento.']
DISPLAY = ['¡Desde mañana, Brasil y Paraguay pagan la luz de Itaipú… sin un precio acordado!',
    'La represa es mitad de cada país, y le da a Paraguay el 87 % de su luz.',
    'Hoy vence el acuerdo de 2024… y Brasil no respondió en público el pedido de Paraguay.',
    'Brasil plantea bajar el precio a 12,76 dólares. Paraguay pide seguir en 19,28.',
    'Paraguay dice que el precio alto le deja US$ 500 millones para obras sociales. Brasil, que la represa ya está pagada.',
    '¿Y lo más loco? Según el ministro paraguayo, mientras tanto cada país paga lo que cree correcto… y las cuentas, después.',
    'Pero ojo: desde 2027, Paraguay tiene que contratar casi el doble de potencia. Aunque baje el precio, su factura sube.',
    '¿Precio al costo, o plata para Paraguay? Te leo en los comentarios. Seguí a GeoQuark: en enero vuelven a negociar, y te cuento.']
NUMS = {"87": "ochenta y siete", "%": "por ciento", "2024…": "dos mil veinticuatro…", "US$": "", "12,76": "doce con setenta y seis", "19,28.": "diecinueve con veintiocho.", "500": "quinientos", "2027,": "dos mil veintisiete,"}
HL = {"mañana,": 1, "Brasil": 1, "Paraguay": 1, "Itaipú…": 1, "precio": 1, "acordado!": 1, "mitad": 1, "87": 1, "%": 1, "luz.": 1, "vence": 1, "2024…": 1, "respondió": 1, "público": 1, "12,76": 1, "19,28.": 1, "US$": 1, "500": 1, "millones": 1, "sociales.": 1, "obras": 1, "pagada.": 1, "loco?": 1, "ministro": 1, "cada": 1, "país": 1, "correcto…": 1, "después.": 1, "ojo:": 1, "2027,": 1, "doble": 1, "potencia.": 1, "factura": 1, "sube.": 1, "costo,": 1, "plata": 1, "leo": 1, "GeoQuark:": 1, "enero": 1, "cuento.": 1}
HL = set(HL)
