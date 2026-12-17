# Guion "Cómo sería mudarse a Marte". Formato: (escena, sección|None, texto).
# {pantalla|voz}: lo que se ve / lo que se dice. *palabra*: resaltada en el subtítulo.
G = [
("cold","Intro","Abrís la puerta. Del otro lado hay un desierto *rojo*, un cielo color durazno… y *nada* para respirar."),
("cold",None,"Si salís sin traje, el primer problema no es el frío. Es la *presión*: es tan baja que los gases de tu cuerpo empiezan a hacer *burbujas*. En *segundos*."),
("cold2",None,"Bienvenido a tu casa nueva. Estás en *Marte*."),
("cold2",None,"Y esto no es solo ciencia ficción. Este fin de año se abrió la *ventana* para viajar a Marte: una oportunidad que aparece cada {26|veintiséis} meses, más o menos."),
("plan",None,"Hoy te propongo algo distinto. En lugar de mirar el cohete desde afuera, el que se muda sos *vos*. Con valija, con fecha, y con todos los problemas."),
("plan",None,"Vamos a ir desde el despegue hasta el día en que tengas {110|ciento diez} *vecinos*. Y al final vas a saber *cuándo* podría pasar de verdad, y por qué hasta Elon Musk cambió la fecha."),

("orbits","La ventana","Primera pregunta: ¿*cuándo* sale el vuelo? Porque a Marte no se va cualquier día."),
("orbits",None,"La Tierra y Marte giran alrededor del Sol como dos autos en una pista. La Tierra va por el carril de adentro y tarda {365|trescientos sesenta y cinco} días. Marte va por afuera, y tarda {687|seiscientos ochenta y siete}."),
("orbits",None,"Solo cada {26|veintiséis} meses quedan bien acomodados para un viaje corto. Si perdés *esa* fecha, no esperás el próximo vuelo. Esperás más de *dos años*."),
("fobos",None,"La ventana de esta vez se abrió en noviembre de {2026|dos mil veintiséis}. ¿Y quién la aprovechó? *Japón*. En octubre lanzó la sonda {MMX|eme eme equis}, que va a intentar traer a la Tierra un pedacito de *Fobos*, una de las dos lunas de Marte."),
("gemelas",None,"También la *NASA*: sus dos sondas gemelas ESCAPADE pasaron cerca de la Tierra en noviembre, tomaron impulso, y deberían llegar a Marte en septiembre de {2027|dos mil veintisiete}."),
("ventana",None,"¿Y la nave gigante de SpaceX, la *Starship*? En {2025|dos mil veinticinco}, Elon Musk le daba un {50 %|cincuenta por ciento} de chances de salir, sin gente, en esta misma ventana. Pero esta vez no hay *ninguna* en camino."),
("ventana",None,"Así que anotá: la próxima buena fecha es entre fines de {2028|dos mil veintiocho} y principios de {2029|dos mil veintinueve}. Imaginemos que todo sale bien… y que ese día, tu asiento está *confirmado*."),

("viaje","El viaje","Día uno. La Tierra se va haciendo chiquita por la ventana. Primero es una pelota azul. Después, una bolita. Después, una *estrella* más."),
("viaje",None,"El viaje dura entre *seis* y *nueve* meses. Para comparar: a la Luna se llega en apenas unos *días*."),
("cabina",None,"Adentro no hay arriba ni abajo. Es divertido… la primera semana. Pero te va desarmando el *cuerpo*: sin ejercicio, los huesos que sostienen tu peso pierden cerca de un {1 %|uno por ciento} de densidad *por mes*."),
("cabina",None,"Por eso, en la Estación Espacial, los astronautas entrenan unas *dos horas* por día. En tu viaje, el gimnasio no es un lujo. Es lo que te va a permitir *caminar* cuando llegues."),
("comida",None,"¿Y la comida? Especialistas en alimentos espaciales hablan de guardar unos {10.000|diez mil} *kilos*, que además tienen que durar entre *tres* y *cinco* años sin echarse a perder."),
("comida",None,"Diez toneladas es más o menos lo que pesan *dos elefantes*. Dos elefantes… de comida. Y en el camino no hay supermercado."),
("radviaje",None,"Pero lo peor no se ve. Es la *radiación*. El robot Curiosity la midió durante su viaje: {1,8|uno coma ocho} milisieverts por día. Uno de los investigadores lo explicó así: es como hacerte una *tomografía* de cuerpo entero cada cinco o seis días."),
("radviaje",None,"Guardate ese dato, porque más adelante vamos a hacer la cuenta *completa*. Y no es una cuenta linda."),

("entrada","Siete minutos","Mes siete. Marte llena la ventana. Y ahora viene la parte que pone nervioso a todo el mundo: *frenar*."),
("entrada",None,"Cuando el robot Perseverance llegó a Marte, viajaba a {19.500|diecinueve mil quinientos} kilómetros por hora. Tuvo unos siete minutos para llegar a *cero*. Los ingenieros los llaman los siete minutos de *terror*."),
("atmos",None,"¿Por qué es tan difícil? Porque el aire de Marte es una *trampa*. Hay suficiente para quemarte al entrar. Pero es tan fino, que no alcanza para frenar una nave grande con un *paracaídas*, como en la Tierra."),
("pesos",None,"Y está el problema del *peso*. Lo más pesado que aterrizó en Marte es un robot de alrededor de *una* tonelada, como un auto chico. Una misión con gente tendría que bajar entre *veinte* y *cien* toneladas."),
("aterriza",None,"La idea de la Starship es caer *de panza*, usar todo el cuerpo como freno… y en el último momento, girar y encender los *motores*."),
("aterriza",None,"Suena a película, pero algo parecido ya se practica en la Tierra. En noviembre de {2026|dos mil veintiséis}, SpaceX *atrapó* por primera vez la nave con los brazos de una torre, cuando volvía de la órbita."),
("senal",None,"En Marte no hay torre. No hay pista. Y nadie puede ayudarte desde la Tierra, porque la señal tarda *varios minutos* en llegar. Cuando ellos ven que empezaste a bajar… vos ya aterrizaste. *O no*."),

("paseo","El primer paso","Día uno en Marte. Bajás la escalera. Y lo primero que sentís… es que sos *liviano*."),
("paseo",None,"La gravedad acá es el {38 %|treinta y ocho por ciento} de la terrestre. Si en tu casa pesás {70|setenta} kilos, acá la balanza marcaría unos {27|veintisiete}. Y con el mismo impulso, saltás más del *doble* de alto."),
("temp",None,"¿Hace frío? Depende… de qué parte del *cuerpo*. Un mediodía en el ecuador, según la NASA, podés tener unos {24|veinticuatro} grados en los *pies*, y cerca de *cero* en la cabeza."),
("temp",None,"Ojotas abajo, gorro de lana arriba. Pero de noche se termina el chiste: en los lugares más fríos del planeta, la temperatura puede caer a {153|ciento cincuenta y tres} grados *bajo cero*."),
("reloj",None,"El día dura casi lo mismo que el nuestro: unos {40|cuarenta} minutos *más*. Es como si todos los días pudieras apagar la alarma y seguir durmiendo. El año, en cambio, dura casi el *doble*: cumplirías años cada {687|seiscientos ochenta y siete} días."),
("ocaso",None,"Y a la tarde llega el *regalo*. En la Tierra el cielo es azul, y los atardeceres son rojos. En Marte es *al revés*: el cielo es rojizo, y cuando el Sol se esconde… se vuelve *azul*."),
("ocaso",None,"Es por el polvo: los granitos que flotan en el aire dejan pasar mejor la luz *azul* que la roja. Nadie lo vio todavía con sus propios ojos. Serías el *primero*."),
("ocaso",None,"Es hermoso. Pero lo estás mirando con un tanque de oxígeno en la espalda. Y ese tanque… *se acaba*."),

("co2","Respirar","Entonces: ¿de dónde sale el *aire*?"),
("co2",None,"El aire de Marte es {95 %|noventa y cinco por ciento} *dióxido de carbono*. O sea: el oxígeno está ahí, pero pegado al carbono. Hay que *arrancarlo*."),
("moxie",None,"Y eso ya se hizo. El Perseverance llevó a Marte una caja dorada, un poco más grande que una *tostadora*. Se llama *MOXIE*."),
("moxie",None,"Funciona en tres pasos. *Uno*: aspira el aire y le filtra el polvo. *Dos*: lo comprime y lo calienta a unos {800|ochocientos} grados. *Tres*: la electricidad separa las moléculas. De un lado sale *oxígeno*. Del otro, un gas que se descarta."),
("perro",None,"¿El resultado? Sumando {16|dieciséis} pruebas: {122|ciento veintidós} gramos de oxígeno. Lo que respira un perro *chico*… en unas diez horas."),
("perro",None,"¿Es poco? Es poquísimo. Pero fue la primera vez que fabricamos algo para respirar en *otro planeta*."),
("oxicuenta",None,"Ahora, la escala real. Una tripulación de cuatro personas necesitaría alrededor de *una* tonelada de oxígeno para respirar durante toda la misión. Pero para *volver*, el cohete necesita unas *veinticinco*. El que más oxígeno consume no sos vos: es tu *nave*."),
("oxicuenta",None,"Por eso la idea es mandar *antes* una versión gigante, sin nadie a bordo, que fabrique oxígeno como varios cientos de *árboles*. Cuando vos llegás, el tanque ya tendría que estar *lleno*."),

("impacto","Agua","Ya respirás. Ahora tenés *sed*. Y acá hay una buena noticia y una mala. La buena: en Marte hay *agua*. La mala: está congelada, y casi siempre *enterrada*."),
("impacto",None,"El {24|veinticuatro} de diciembre de {2021|dos mil veintiuno}, una roca espacial chocó contra Marte. Dejó un cráter de {150|ciento cincuenta} metros. Y alrededor, desparramados sobre el polvo rojo, quedaron bloques de *hielo*."),
("impacto",None,"Hasta ese momento, era el hielo enterrado más cerca del *ecuador* que se había encontrado. Y eso importa, porque el ecuador es la zona menos fría. Justo donde te gustaría *vivir*."),
("radar",None,"Después, un radar europeo encontró algo mucho más grande. Debajo de una región llamada Medusae Fossae, hay depósitos de hasta {3,7|tres coma siete} *kilómetros* de espesor, que parecen *hielo* mezclado con polvo."),
("radar",None,"Si se derritiera todo, alcanzaría para cubrir el planeta *entero* con una capa de entre {1,5|uno y medio} y {2,7|dos coma siete} metros de agua. Pero ojo con la letra chica: estaría bajo *cientos de metros* de polvo seco, y nadie lo perforó para *confirmarlo*."),
("tesoro",None,"Por eso, los mapas de hielo son los mapas del *tesoro* de Marte. El mismo bloque te sirve para tres cosas: agua para *tomar*, oxígeno para *respirar*, y combustible para *volver*."),
("tesoro",None,"Tanto importa, que la NASA quiere mandar a fines de {2028|dos mil veintiocho} una nave con propulsión *nuclear*, la {SR-1|ese erre uno} Freedom, con tres *helicópteros* que buscarían hielo bajo el suelo, y lugares seguros para aterrizar."),

("cupula","Tu casa","Tenés aire y tenés agua. Falta un *techo*. Y acá hay que olvidarse de las enormes cúpulas de vidrio de las películas."),
("cupula",None,"Primero, por la *presión*. Adentro hay aire que empuja hacia afuera. Afuera no hay casi nada. Tu casa es como un *globo*: todo el tiempo quiere reventar."),
("cupula",None,"Segundo, por la *radiación*. A diferencia de la Tierra, Marte no tiene un campo magnético global que lo proteja, y su atmósfera es muy fina. Un techo de vidrio es muy lindo… y muy *mala* idea."),
("base",None,"La casa real se parecería más a esto: módulos cerrados, tapados con *tierra* de Marte. Tu barrio, visto desde arriba, sería una fila de *montículos*. Más madriguera que palacio futurista."),
("cueva",None,"Y hay otra opción, que ya viene hecha: las *cuevas*. En el volcán Arsia Mons se ven siete posibles entradas, de entre {100|cien} y {250|doscientos cincuenta} metros de ancho. Son túneles que habría dejado la *lava*."),
("cueva",None,"Ponés tu casa adentro… y la montaña *entera* te hace de techo."),
("chapea",None,"¿Y cómo se vive ahí, sin poder salir a dar una vuelta? Eso ya se está ensayando. El {31|treinta y uno} de octubre de {2026|dos mil veintiséis}, cuatro voluntarios de la NASA salieron de una casa marciana *de mentira*, en Houston. Habían pasado {378|trescientos setenta y ocho} días encerrados."),
("chapea",None,"{158|Ciento cincuenta y ocho} metros cuadrados para cuatro. Comida y agua racionadas. Mensajes que tardaban hasta {22|veintidós} minutos en llegar. Y ni una sola *ventana*."),
("chapea",None,"Ahora imaginate la discusión por quién lava los *platos*… en el día trescientos."),

("dia","Un martes cualquiera","¿Cómo sería un día *normal*? Imaginemos un martes. Suena la alarma. Café. Y acá va un dato que conviene tomar *después* del café."),
("dia",None,"En la Estación Espacial ya se recupera el {98 %|noventa y ocho por ciento} del agua: la del aire, la del sudor… y la de la *orina*. En Marte harías lo mismo. El café de mañana es, en parte, el de *ayer*."),
("dia",None,"A la mañana, *reparaciones*. Filtros, bombas, juntas, cables. No hay ferretería, así que las piezas se imprimen en *{3D|tres de}*."),
("dia2",None,"Después, *afuera*. Pero salir no es abrir y listo. Hay que ponerse el traje, entrar en la esclusa, sacar el aire y recién ahí abrir la puerta. Salir a caminar es como salir a *bucear*."),
("dia2",None,"Y al volver, a *limpiarse*. El polvo de Marte es finísimo, raspa como una lija, y es *tóxico*. Es el peor enemigo de los pulmones, y se mete en *todo*."),
("dia",None,"A la noche, dos horas de *gimnasio*, la cena, y un mail de tu familia que salió de la Tierra hace un rato *largo*. Después, a dormir. Mañana es miércoles. Y el miércoles… se rompe *otra* cosa."),

("nuevo",None,"Pero no todo es reparar. Llega el domingo… y hay *turismo*. ¿El paseo obligado? El monte *Olimpo*: el volcán más alto que se conoce en todo el sistema solar."),
("nuevo",None,"Se levanta unos {25|veinticinco} kilómetros sobre las llanuras que lo rodean: casi *tres veces* el Everest. Y es tan *ancho*, unos {600|seiscientos} kilómetros, que parado arriba ni te darías cuenta. Verías una llanura apenas *inclinada*."),
("nuevo",None,"¿Preferís los cañones? Valles *Marineris* mide casi {4.000|cuatro mil} kilómetros de largo. Es más que toda la *Argentina*, de La Quiaca a Ushuaia. Y en su parte más profunda, baja más de *nueve* kilómetros."),
("nuevo",None,"Eso sí: sin hotel, sin baño, y con el aire *contado*. La foto sale increíble. La reseña… *dos* estrellas."),

("huerta","Comer","Y hablando de reseñas: ¿qué hay de *cenar*? Al principio, comida de sobre. Pero en algún momento vas a querer algo *fresco*, y para eso hace falta un invernadero."),
("huerta",None,"¿Se puede plantar en Marte? En la Universidad de Wageningen, en Países Bajos, probaron *diez* cultivos en una tierra que imita a la marciana. Crecieron tomates, quinoa, rúcula y berro."),
("papa",None,"¿Y las *papas*, como en la película? En una universidad de Estados Unidos lo intentaron… y *fracasaron*. Al mojarla, la tierra se volvía tan compacta que no las dejaba crecer. Perdón, Hollywood."),
("papa",None,"Además, hay un *veneno* escondido. El suelo de Marte tiene percloratos: unas sales tóxicas que pueden dañar la tiroides. Antes de plantar hay que *lavar* la tierra. O directamente cultivar en *agua*, sin tierra, como se hizo durante el encierro de Houston."),
("luz",None,"Y al Sol le falta fuerza: a Marte llega el {43 %|cuarenta y tres por ciento} de la energía que recibimos acá. Así que tu huerta necesitaría luces LED, y brillaría de color *violeta*."),
("luz",None,"Luces, aire, calor, agua. Todo eso tiene algo en común: necesita *electricidad*, todo el día, sin un solo corte. Y ahí aparece el peor *enemigo* de Marte."),

("tormenta","La tormenta","Día doscientos. En el horizonte aparece una pared *marrón*."),
("tormenta",None,"Una tormenta de polvo puede empezar en una región y, en pocos días, tapar el planeta *entero*. Las globales llegan cada seis u ocho años terrestres, y pueden durar *semanas*… o *meses*."),
("tormenta",None,"Pero el *viento* no te va a tirar la casa. El aire es tan fino que ni las ráfagas más fuertes voltean una nave. El problema es otro: la tormenta te apaga el *Sol*."),
("oppy",None,"Preguntale a *Opportunity*. Ese robot vivía de sus paneles solares. En junio de {2018|dos mil dieciocho}, una tormenta oscureció tanto el cielo, que dejó de cargar. Su último contacto fue el {10|diez} de junio. Y no se despertó *nunca más*."),
("reactor",None,"Por eso la NASA ya eligió cuál sería la fuente principal de energía para sus misiones con gente en Marte: un *reactor nuclear* chico. Funciona de noche. Y funciona con *tormenta*."),
("reactor",None,"Para dos personas, en una visita corta, harían falta al menos *diez* kilovatios. Para quedarse a vivir, y fabricar combustible, *cientos*. La idea sería simple: paneles para los días lindos. Átomos para los días *feos*."),

("radcuenta","Tu cuerpo","Día cuatrocientos. Toca chequeo *médico*. ¿Te acordás del dato de la radiación? Hagamos la *cuenta*."),
("radcuenta",None,"{180|Ciento ochenta} días de ida. {500|Quinientos} en el suelo. {180|Ciento ochenta} de vuelta. Total: alrededor de {1.000|mil} milisieverts. El límite de la NASA para *toda* la carrera de un astronauta… es de {600|seiscientos}."),
("radcuenta",None,"Una dosis así se asocia con un aumento de cerca de {5 %|cinco por ciento} en el riesgo de morir de cáncer. No es una sentencia. Pero ninguna agencia lo toma *a la ligera*."),
("ratones",None,"Después, los *músculos*. Un experimento con {24|veinticuatro} ratones en la Estación Espacial probó qué pasa con un *tercio* de la gravedad de la Tierra, parecida a la de Marte. Los músculos mantuvieron el tamaño… pero perdieron *fuerza*."),
("ratones",None,"¿Y un embarazo en Marte? ¿Un chico que *crece* con esa gravedad? Nadie lo sabe. Es una de las preguntas más importantes de todas, y hoy *no tiene* respuesta."),
("llamada",None,"Y está la *cabeza*. Querés hablar con tu mamá. Decís: hola. La señal puede tardar hasta {22|veintidós} minutos en llegar. Y otros {22|veintidós} en volver. Un “¿todo bien?” dura tres cuartos de *hora*."),
("llamada",None,"Y más o menos cada dos años, el Sol se mete justo *en el medio*, y durante muchos días casi no hay comunicación. Estás, literalmente, *solo*."),
("llamada",None,"¿Y si te duele una muela? Tu dentista más cercano está a varios *meses* de viaje. Y solo si la ventana está *abierta*."),

("nuevo",None,"Todo esto también se *ensayó*. Entre {2010|dos mil diez} y {2011|dos mil once}, seis voluntarios pasaron {520|quinientos veinte} días encerrados en *Moscú*, simulando un viaje a Marte completo, de ida y vuelta."),
("nuevo",None,"A *cuatro* de los seis se les alteró el sueño o les bajó el rendimiento. Uno terminó viviendo en días de {25|veinticinco} horas. Y la tripulación se movía cada vez *menos*… hasta las últimas semanas, cuando ya faltaba poco para *salir*."),
("nuevo",None,"Y eso que la nave nunca *despegó*. Imaginate la de verdad."),

("ley","¿De quién es Marte?","Ahora, la pregunta *incómoda*. Si ya vivís ahí… ¿de qué país sos? ¿Quién *manda*?"),
("ley",None,"El Tratado del Espacio, de {1967|mil novecientos sesenta y siete}, dice que *ningún país* puede apropiarse de un planeta. Podés ir, investigar, instalarte. Pero no podés clavar una bandera y decir: esto es *mío*."),
("clausula",None,"Algunos imaginan otra cosa. En {2020|dos mil veinte}, en los términos de uso de Starlink, el internet de SpaceX, apareció una cláusula *curiosa*. Decía que Marte es un planeta *libre*, y que ningún gobierno de la Tierra tiene autoridad ahí."),
("clausula",None,"Especialistas en derecho espacial responden que una empresa no puede inventar su *propia* ley: sigue atada al país que le da permiso para *despegar*."),
("carrera",None,"Y no hay un solo jugador. *China* planea lanzar la misión Tianwen-{3|tres} hacia {2028|dos mil veintiocho}, para traer rocas de Marte alrededor de {2031|dos mil treinta y uno}. El plan de *Estados Unidos* para traer las suyas quedó en *duda*. Y Japón ya está viajando a *Fobos*."),
("carrera",None,"El primero que llegue no sería el dueño. Pero elegiría el mejor *lugar*. Y ya sabés cuál es: donde esté el *hielo*."),

("ciudad","De base a ciudad","Supongamos que todo sale bien. ¿*Cuántos* tienen que ser para no depender más de la Tierra?"),
("ciudad",None,"Un investigador francés hizo la cuenta, y la publicó en Scientific Reports. El mínimo sería de unas {110|ciento diez} personas. Con menos, no alcanzan las horas del día para *arreglar* todo lo que se rompe."),
("ciudad",None,"Él mismo aclara que es un cálculo *aproximado*. Pero la idea es muy buena: sobrevivir en Marte es, más que nada, un problema de *tiempo*. Alguien repara el aire mientras otro cocina, otro cuida la huerta, y otro duerme."),
("valija",None,"SpaceX apunta mucho más alto: más de un *millón* de personas para una ciudad que se sostenga sola. Hoy, en su página, ofrece llevar carga a Marte, no antes de {2028|dos mil veintiocho}, a *cien millones* de dólares la tonelada."),
("valija",None,"A ese precio, tu valija de {20|veinte} kilos saldría *dos millones* de dólares. Elegí bien qué llevás."),
("terra",None,"¿Y convertir a Marte en otra Tierra, con mares y bosques? Un estudio apoyado por la NASA dice que hoy *no se puede*. Derretir los polos solo llevaría la presión del {0,6|cero coma seis} al {1,2 %|uno coma dos por ciento} de la terrestre."),
("terra",None,"O sea: Marte no es un plan B para *todos*. El lugar más frío de la Antártida, en pleno invierno, es un paraíso al lado de Marte. Por lo menos… tiene *aire*."),

("fechas","¿Cuándo?","Entonces, la gran pregunta: ¿*cuándo* pasa esto de verdad?"),
("fechas",None,"En {2016|dos mil dieciséis}, Elon Musk hablaba de una primera tripulación lista en {2025|dos mil veinticinco}. En febrero de {2026|dos mil veintiséis}, anunció que SpaceX iba a priorizar una ciudad en la *Luna*: dijo que se puede lograr en menos de *diez* años, contra más de *veinte* para Marte."),
("fechas",None,"Y hace unos días dio la fecha más *nueva*: aterrizar una Starship en Marte, al principio sin gente, probablemente dentro de *cinco o seis* años."),
("recarga",None,"La nave ya llegó a la *órbita*, en septiembre. Pero todavía falta demostrar algo clave: pasar *combustible* de una nave a otra, en el espacio. Para un solo viaje a Marte podrían hacer falta unas *diez* recargas. Sin eso, no hay *mudanza*."),
("miradas",None,"Hay dos maneras de mirar todo esto. Unos dicen que *vale la pena*: que una segunda casa protege a la humanidad, y que en el camino se inventan cosas útiles para la Tierra."),
("miradas",None,"Otros dicen que es demasiado caro y *peligroso*, que los robots pueden investigar sin arriesgar vidas, y que esa plata hace más falta *acá*."),
("robot",None,"Los robots, por cierto, están en su mejor momento. En octubre, el Perseverance se convirtió en el vehículo que *más* anduvo en otro mundo. ¿Su récord, después de cinco años y medio? {45|Cuarenta y cinco} *kilómetros*."),
("robot",None,"Y hace unos días, la NASA despidió a Mars Odyssey, una sonda que pasó {25|veinticinco} *años* dando vueltas a Marte. Casi todo lo que sabemos de tu casa nueva, te lo contaron *ellos*."),
("robot",None,"Así de *grande* es Marte. Y así de al *principio* estamos."),

("recap","Cierre","Resumiendo, en tres puntos. *Uno*: en el papel, vivir en Marte es *posible*. Sabemos de dónde sacar aire, agua y energía. Pero casi todo se probó en *chiquito*."),
("recap",None,"*Dos*: el límite más difícil quizás no es el cohete. Es tu *cuerpo*: la radiación, la gravedad y la distancia."),
("recap",None,"Y *tres*: primero van los robots. Para las personas, hoy, nadie tiene una fecha *firme*."),
("ask",None,"Ahora te toca a vos. Te ofrecen un pasaje a Marte, pero con una condición: puede que no *vuelvas*. ¿*Subís*, o te quedás? Contame en los comentarios, que los leo y respondo."),
("end",None,"Y si llegaste hasta acá, *suscribite* a {GeoQuark|GeoCuark}: explicamos lo que está cambiando el mundo… y lo que hay *más allá*."),
]
import re
def parse(x):
    hl = [w for m in re.findall(r"\*([^*]+)\*", x) for w in re.sub(r"\{([^|]*)\|[^}]*\}", r"\1", m).split()]
    y = x.replace("*", "")
    show = re.sub(r"\{([^|]*)\|[^}]*\}", r"\1", y); say = re.sub(r"\{[^|]*\|([^}]*)\}", r"\1", y)
    return say, show, hl
if __name__ == "__main__":
    print(len(G), sum(len(parse(g[2])[0].split()) for g in G))
    from collections import Counter; print([ (k, sum(len(parse(g[2])[0].split()) for g in G if g[0]==k)) for k in dict.fromkeys(g[0] for g in G)])
