class_name Story
# Textos del juego: torneo, historias, duelos y frases. N = narrador
const TORNEO:=[["N","Melilla. Doce kilómetros cuadrados, cuatro culturas y un solo sitio para aparcar."],["N","Don Evaristo, el Casero, ha comprado media ciudad. La otra media se la ha subido."],["casero","Vecinos, soy un hombre generoso. Organizo un torneo a guantazos."],["casero","Quien me gane, un año sin pagar alquiler. Quien pierda… lo mismo de siempre, pero con luz aparte."]]
const H:={
fran={rival="nacho",ini=[["N","A Fran le han subido el alquiler tres veces este mes. Estamos a día cuatro."],["fran","Yo no quería pegarme con nadie. Solo quería tocar la guitarra a las tres de la mañana."],["fran","Pero me ha llegado una carta certificada, y yo las cartas las contesto en persona."]],
	fin=[["N","Fran levantó el trofeo. El trofeo se partió. El suelo también."],["fran","¿Un año sin alquiler? ¡Pues monto un local de ensayo en el salón!"],["N","Al mes siguiente el edificio entero le pagaba a él para que NO tocara."],["fran","La mejor gira de mi vida. Ni un concierto y todas las noches lleno."]]},
joserra={rival="joaquin",ini=[["N","Joserra lleva seis meses esquivando al casero. Es su récord en esquivar algo con corbata."],["joserra","No es que no quiera pagar. Es que cada vez que llama, yo ya no estoy."],["joserra","Si gano el torneo, dejo de esconderme en el tendedero. Que refresca."]],
	fin=[["N","Joserra ganó sin que nadie llegara a tocarle. Tampoco le tocó fregar, ni antes ni después."],["joserra","Un año entero sin huir del casero… ¿y ahora qué hago yo por las mañanas?"],["N","Hoy da clases de evasión. Se cobra por adelantado, porque los alumnos aprenden muy rápido."],["joserra","El mejor me debe tres meses. Qué orgullo de chaval."]]},
nacho={rival="jose",ini=[["N","Nacho ha levantado con sus manos medio barrio. El Casero cobra por los dos medios."],["nacho","Yo puse esos ladrillos. Uno a uno. Y ahora resulta que me alquila mi propia pared."],["nacho","Tranquilo no significa blando. Significa que estoy contando los sacos."]],
	fin=[["N","Nacho no gastó el premio. Lo invirtió: arena, cemento y una nevera."],["nacho","He tirado el muro del Casero y he hecho un banco. De sentarse. De los otros ya hay."],["N","Hoy es el banco más largo de Melilla y cabe todo el mundo."],["nacho","Todo el mundo menos la chancla de Joserra. Esa molesta sola."]]},
jose={rival="fran",ini=[["N","José Polisia entró en el torneo por equivocación. Buscaba la cola del bocadillo."],["jose","Me han dicho que hay que tumbar a diez. ¿Los diez vienen con pan?"],["jose","Bueno. Ya que estoy de pie, cosa que no me gusta, vamos a hacerlo bien."]],
	fin=[["N","José ganó el torneo en el tiempo que otros tardan en atarse los zapatos. Él también tardó eso."],["jose","Un año sin pagar piso. Eso son… muchos bocadillos."],["N","El Ayuntamiento quiso ponerle una estatua. Se puso él, que tardaban menos."],["jose","Avisadme cuando haya que moverse. O mejor no."]]},
joaquin={rival="issa",ini=[["N","Joaquín se inscribió, calentó, dio dos vueltas a la ciudad y volvió. Aún no habían abierto la puerta."],["joaquin","¿Empezamos ya? ¿Ya? ¿Y ahora? ¡Que se me enfría el rayo!"],["joaquin","El Casero me cobra la luz. ¡A mí! ¡Si la mitad la hago yo!"]],
	fin=[["N","La final duró tan poco que hubo que repetirla para la foto."],["joaquin","¡He enchufado el barrio entero! ¡Gratis! ¡Y eso que estaba sentado!"],["N","Desde entonces, cuando se va la luz en Melilla, le dan un café a Joaquín."],["joaquin","Solo uno, ¿eh? Con dos llegamos a Málaga."]]},
mimoun={rival="vijay",ini=[["N","Mimoun nació en Melilla, como su padre y como su abuelo. Y nunca ha pagado el primer precio."],["mimoun","El Casero me pidió mil. Le ofrecí cien. Nos dimos la mano y me cobró por la mano."],["mimoun","A mí me puedes ganar en una pelea. Regateando, no ha nacido."]],
	fin=[["mimoun","Un año gratis. No me interesa. Ofrezco diez."],["casero","¿Cómo que diez?"],["mimoun","Diez años, y me llevo la azotea. Es mi última palabra. Mentira: también quiero la antena."],["N","La azotea de Mimoun es hoy el mejor mirador de la ciudad. El té lo pone él. El precio, tú."]]},
habiba={rival="casero",ini=[["N","Durante años Habiba cruzó con la casa a cuestas para que a la suya no le faltara nada."],["habiba","He cargado noventa kilos sin quejarme. Un señor con corbata no me va a pesar."],["habiba","Este fardo lleva mi vida dentro. Quien lo toque se lleva una esquina."]],
	fin=[["N","Habiba abrió el fardo delante de toda la plaza. Dentro no había mercancía."],["habiba","Las fotos de mis hijos, tres títulos universitarios y la manta de mi madre. Eso pesaba."],["N","Con el premio montó una cooperativa. Carretillas para todas y horario de oficina."],["habiba","Y el que quiera algo de mí, que lo cargue él."]]},
joni={rival="joserra",ini=[["N","El Joni hace caballitos con la moto desde los doce. La moto llegó a los dieciséis."],["joni","Primo, a mí el Casero me ha dicho que bajo la categoría del portal."],["joni","¡Pero si el portal lo pinté yo! Bueno, lo firmé. ¡Pero con cariño!"]],
	fin=[["N","El Joni ganó y no salió corriendo. Era la primera vez."],["joni","Con lo del alquiler me he sacado el grado de mecánica. Que nadie se entere, ¿eh?"],["N","Su taller arregla motos a medio barrio. A la otra media se las trucó él."],["joni","Aquí se paga cuando se puede, mi rey. Y si no, me debes una tapa."]]},
issa={rival="joaquin",ini=[["N","Issa llegó siendo un crío, con una mochila y un balón pinchado. Hoy tiene veintiuno."],["issa","Estudio por la mañana, entreno por la tarde y curro los findes. Dormir lo tengo pendiente."],["issa","No cuento mi historia para dar pena. La cuento para que me paséis el balón."]],
	fin=[["N","Issa cambió el trofeo por once pares de botas. Sobraba una bota. La lleva colgada el balón viejo."],["issa","Hemos subido de categoría. Y he aprobado Fisiología, que era más difícil que el Casero."],["N","En la grada hay una pancarta enorme. La ha pintado todo el barrio y tiene dos faltas."],["issa","Dos faltas y ninguna tarjeta. Es la mejor que he visto."]]},
samuel={rival="mimoun",ini=[["N","Samuel ve venir el golpe seis jugadas antes. La factura del Casero la vio venir hace un año."],["samuel","He leído las cuarenta páginas del contrato. La letra pequeña tiene letra pequeña."],["samuel","Mi abuela decía: discute de todo, pero discute merendando. Hoy meriendo tarde."]],
	fin=[["samuel","Jaque mate. Cláusula catorce: «El edificio pasa a quien lo aguante en pie»."],["casero","¡Eso no lo puse yo!"],["samuel","No. Lo pusiste sin leerlo. Yo, en cambio, lo escribí."],["N","Los jueves hay ajedrez en el portal. Se juega en silencio. Lo que no hay es silencio."]]},
vijay={rival="samuel",ini=[["N","La tienda de la familia de Vijay lleva tres generaciones abierta. Y a él le toca cerrar."],["vijay","Mi abuelo vendió relojes a media ciudad. El Casero es el único que llegó siempre a deshora."],["vijay","Yo iba para estrella del críquet. Aquí nadie sabe las reglas, así que nunca he perdido."]],
	fin=[["N","Vijay bateó al Casero. Cayó en el tejado de la tienda, justo encima del cartel."],["vijay","¡Seis puntos! …Da igual, luego os lo explico."],["N","La tienda sigue abierta. En el escaparate hay un bate firmado y ningún reloj parado."],["vijay","Y los domingos, críquet en la playa. Vienen cuarenta. Entienden el juego dos."]]},
casero={rival="habiba",ini=[["N","Don Evaristo empezó con una sola plaza de garaje. La alquilaba por horas. Y por ruedas."],["casero","Todos me odian y todos viven en mi casa. Eso, en mi pueblo, es una familia."],["casero","Si nadie me gana, me quedo la plaza, la fuente y las palomas. Las palomas con fianza."]],
	fin=[["N","El Casero ganó su propio torneo. Se dio la mano a sí mismo y se cobró la visita."],["casero","Enhorabuena, Evaristo. Un año sin pagarte el alquiler."],["N","Aquella noche hizo cuentas. Era la única persona de Melilla que se había salido perdiendo."],["casero","…Voy a hablar muy seriamente conmigo."]]}}
# duelos: quien habla primero, frase, respuesta
const D:={
"fran-joserra":["joserra","Fran, tú no pegas fuerte. Tú tienes una orden de derribo.","Pues quítate de la fachada."],
"fran-nacho":["fran","Nacho, con tanta defensa vas a acabar cobrando por poner muros.","Ya cobro. A ti te hago precio de amigo: el doble."],
"fran-jose":["jose","Fran, si me das en la barriga, devuelve el bocadillo.","Te lo devuelvo picado."],
"fran-joaquin":["fran","Joaquín, estate quieto cinco segundos, que me estás mareando.","¿Cinco? ¡En cinco ya te he ganado dos veces!"],
"fran-mimoun":["mimoun","Te vendo una derrota nueva, sin estrenar.","Envuélvemela, que es para regalo."],
"fran-habiba":["fran","Señora, ese bulto pesa más que mi amplificador.","Y suena mejor cuando cae, hijo."],
"fran-joni":["joni","Primo, bájame ese volumen, que me tapas el tubo de escape.","Tu escape desafina, chaval."],
"fran-issa":["issa","Con esa patada tuya no pasas ni el calentamiento.","Yo no caliento. Yo prendo."],
"fran-samuel":["samuel","He calculado tu próximo golpe. Es el mismo que el anterior.","Funciona, ¿no?"],
"fran-vijay":["vijay","¿Eso es un puño o un electrodoméstico?","Gama alta. Sin devolución."],
"joserra-nacho":["nacho","Joserra, esquivas hasta las responsabilidades.","¿Qué responsabilidades? ¿Ves? Ni las he visto."],
"joserra-jose":["joserra","José, para cuando llegues a pegarme, ya te has jubilado.","Pues te pego con la pensión."],
"joserra-joaquin":["joaquin","¡A ver si esquivas esto! ¡Y esto! ¡Y…! ¿Dónde estás?","Detrás. Llevo un rato."],
"joserra-mimoun":["mimoun","Quédate quieto y te hago descuento.","Me voy moviendo y me sale gratis."],
"joserra-habiba":["habiba","Tú te escondes detrás de una farola y aún sobras farola.","Es que no como para no hacer bulto."],
"joserra-joni":["joni","¡Eh, tú me debes veinte pavos!","¿Yo? Yo solo te debo una explicación."],
"joserra-issa":["issa","Te he visto jugar. Eres el primer portero que se aparta.","Salvé la portería. Y las costillas."],
"joserra-samuel":["samuel","En ajedrez, huir se llama tablas.","En mi casa se llama merienda."],
"joserra-vijay":["vijay","Si te toco con el bate, ¿me firmas que has estado aquí?","No firmo nada desde el alquiler."],
"nacho-jose":["jose","Vamos a chocar tú y yo. Que avisen al sismógrafo.","Avisa tú, que estás más cerca del suelo."],
"nacho-joaquin":["joaquin","¡Llevo catorce golpes y no te has enterado!","¿Ha empezado ya?"],
"nacho-mimoun":["mimoun","¿Cuánto por ese muro?","No se vende. Se come."],
"nacho-habiba":["habiba","Buen lomo. ¿Tú cargas o solo aguantas?","Señora, con usted no compito. Le abro la puerta."],
"nacho-joni":["joni","Te he firmado la pared, mi rey. De nada.","Pues ahora la firmas con la cara."],
"nacho-issa":["issa","Con una barrera como tú no hace falta portero.","Ni barrera. Conmigo hace falta un permiso de obra."],
"nacho-samuel":["samuel","Una torre no se mueve en diagonal, Nacho.","Es que yo no me muevo."],
"nacho-vijay":["vijay","Voy a lanzarte la bola más rápida de tu vida.","Tíramela, que me falta una para la obra."],
"jose-joaquin":["joaquin","¡Venga, José, que se nos va el día!","Déjalo que se vaya. Ya volverá mañana."],
"jose-mimoun":["mimoun","Por ser tú, dos teteras al precio de tres.","¿Traen pastas?"],
"jose-habiba":["habiba","¿Te ayudo a levantarte, hijo?","Si aún no me he caído, señora. Es la postura."],
"jose-joni":["joni","¡Te doy tres vueltas antes de que te gires!","A la cuarta te espero sentado."],
"jose-issa":["issa","¿Tú de qué juegas, José?","De césped."],
"jose-samuel":["samuel","Tu rey está expuesto.","Mi rey está cenando."],
"jose-vijay":["vijay","En críquet hay descanso para el té.","Haber empezado por ahí. ¿Dónde se firma?"],
"joaquin-mimoun":["joaquin","¿Cuánto cuesta esto? ¿Y esto? ¿Y aquello?","Contigo cobro por pregunta."],
"joaquin-habiba":["habiba","Niño, si te sobra energía, coge de ese lado.","¡Hecho! ¡Ya está! ¿Hay más?"],
"joaquin-joni":["joni","Yo voy a cien por hora, primo.","¿Y cuándo arrancas?"],
"joaquin-issa":["issa","Carrera hasta la portería. Quien pierda paga los batidos.","¡Ya me he bebido el mío!"],
"joaquin-samuel":["samuel","Piensa antes de mover.","¡No me da tiempo! ¡Ya he movido!"],
"joaquin-vijay":["vijay","Contigo no necesito electricidad en la tienda.","¡Ponme en el escaparate, que doy hora y todo!"],
"mimoun-habiba":["habiba","Mimoun, tú a mí no me vendes ni la hora.","A usted se la regalo. Y la llevo a casa."],
"mimoun-joni":["joni","Ponme una tetera, pero que corra.","Esta corre. Y quema."],
"mimoun-issa":["issa","Te cambio tres goles por un té.","Cuatro, y te pongo hierbabuena."],
"mimoun-samuel":["samuel","Llevamos veinte años discutiendo la misma cuenta.","Y que no se acabe, amigo. ¿Quién paga hoy?"],
"mimoun-vijay":["mimoun","Vijay, hoy cierro yo antes que tú.","Imposible. Yo no he cerrado nunca."],
"habiba-joni":["habiba","Quítate la gorra invisible cuando hables con una mayor.","Sí, señora. ¿Le llevo el fardo, señora?"],
"habiba-issa":["habiba","¿Has comido, hijo?","Dos veces, Habiba. Una por usted."],
"habiba-samuel":["samuel","He estudiado su técnica. No tiene puntos débiles.","Tengo la espalda, hijo. Pero no te la digo."],
"habiba-vijay":["vijay","Mi abuelo le guardaba siempre las cajas buenas.","Tu abuelo sí que sabía envolver. A ver tú."],
"joni-issa":["joni","Hermano, un regate y te doy la moto.","Quédate la moto. Me llevo el casco, que a ti no te sirve."],
"joni-samuel":["samuel","Has movido el caballo antes de sentarte.","¡Yo el caballito lo hago de pie!"],
"joni-vijay":["joni","¿Ese bate es original?","Y tu chándal no. Estamos en paz."],
"issa-samuel":["samuel","Tú ves el campo como yo el tablero.","Pero en el mío se suda más."],
"issa-vijay":["vijay","¿Fútbol o críquet?","Fútbol. Pero traigo a diez para lo tuyo."],
"samuel-vijay":["vijay","Te cambio un reloj por una partida.","Con tu reloj la partida acabaría en 1987."],
"fran-casero":["casero","Usted hace ruido, grietas y poca gracia.","Pues verás cuando afine."],
"joserra-casero":["casero","¡Por fin le encuentro en casa!","Es que hoy he dejado de esquivarle a usted. Hoy esquivo solo lo que me tire."],
"nacho-casero":["casero","Esa pared es mía.","Esa pared es mi primo Paco y yo un agosto entero."],
"jose-casero":["casero","Le cobro el aire que tapa.","Pues suelta el aire tú primero."],
"joaquin-casero":["casero","Los rayos van en recibo aparte.","¡Toma factura!"],
"mimoun-casero":["casero","Precio cerrado. No se negocia.","Uy. Eso es lo que dicen todos cuando empiezan a negociar."],
"habiba-casero":["casero","Señora, deje el bulto en la entrada.","Lo dejo donde usted esté de pie."],
"joni-casero":["casero","¡El portal! ¡Has firmado el portal!","Y te he puesto un corazón, malagradecido."],
"issa-casero":["casero","Tú no tienes contrato aquí.","Tengo barrio. Es para siempre y no caduca en junio."],
"samuel-casero":["casero","Mi contrato es perfecto.","Página nueve. Se ha alquilado usted a sí mismo."],
"vijay-casero":["casero","Su tienda sería un aparcamiento precioso.","Y su bigote una bayeta. Todo tiene su función."]}
const V:={
fran=["¿Ya está? Si estaba afinando.","Dile al suelo que lo siento. Al suelo.","Primero el puño, luego la canción. En ese orden.","He pedido calma. Me han traído a otro."],
joserra=["¿Has visto mi mejor golpe? Pues eso.","Me he manchado. No de ti. De llegar tarde.","Tú pegas muy bien. Lástima de puntería.","Me voy, que seguro que ahora hay que recoger."],
nacho=["Obra terminada. Se puede pasar.","Yo no te he tirado. Te has apoyado mal.","Con paciencia y cemento se arregla todo.","Vuelve cuando fragües."],
jose=["¿Quién ha dicho hora de comer?","No soy lento. Soy inevitable.","He caído encima. Es mi especialidad.","Despertadme en la final."],
joaquin=["¡Otra! ¡Otra! ¡Que ni he sudado!","Te he ganado, he merendado y he vuelto.","¿Hueles a quemado? Eres tú, ¡tranquilo!","¡Lo bueno, si breve, soy yo!"],
mimoun=["Has pagado caro. Haber preguntado.","Trato cerrado. No admito devoluciones.","El primer golpe era de muestra.","Siéntate, hombre. Un té y tan amigos."],
habiba=["Más pesa la cesta de la compra.","Levántate, hijo, que el suelo está frío.","He venido andando y me vuelvo andando.","A mí no me tumba ni el lunes."],
joni=["¡Pim, pam, pa casa, primo!","Esto lo subo ahora mismo.","No corras, que el que corre soy yo.","Te he dejado fino, fino. Sin factura."],
issa=["Gol. Y ni he celebrado.","Buen partido. Mañana te toca portería.","Caerse no es perder. Quedarse, sí.","Tengo examen a las ocho. ¿Algo más?"],
samuel=["Jaque, mate y buenas tardes.","Perdiste en la jugada tres. Te he dejado seguir por educación.","No es suerte. Es que he leído las instrucciones.","Todo peón llega lejos si nadie lo mira."],
vijay=["¡Fuera del campo! Eso son seis.","Garantía de dos años. No te cubre a ti.","Hoy cierro con caja completa.","Te explicaría la regla, pero ya da igual."],
casero=["La fianza no se devuelve.","Desperfectos: un inquilino.","Le paso la limpieza en el recibo.","Todo esto será aparcamiento."]}
const PER:=["¡Yo venía a tomar un té y he acabado en una auditoría de puñetazos!","Cuéntaselo a mi abogado. Cuando deje de girar todo.","Ha sido el levante, que me ha empujado.","Apúntamelo, que ya si eso.","Perdí, pero con muchísimo estilo."]
const ESC:={fran="avenida",joserra="parque",nacho="puerto",jose="paseo",joaquin="plaza",mimoun="teteria",habiba="calles",joni="real",issa="parque",samuel="vieja",vijay="comercial",casero="azotea"}
const BIO:={fran="Guitarrista de garaje. Dos puños y ningún botón de volumen.",joserra="Nadie sabe dónde vive. Él tampoco lo dice.",nacho="Albañil. Lo que levanta no se cae. Lo que tira, tampoco se levanta.",jose="Tranquilo hasta que se enfría la comida.",joaquin="Corre antes de saber adónde. Suele llegar.",mimoun="Melillense de tres generaciones. Convierte un puñetazo en una oferta.",habiba="Años cargando por su familia. No hay peso que la doble.",joni="Corazón enorme, chándal más grande. El barrio es suyo, dice él.",issa="Llegó de niño y hoy es delantero, estudiante y ejemplo. Lo tercero no le gusta.",samuel="Abogado de día, ajedrecista siempre. Discute con todos y no se enfada con nadie.",vijay="Tercera generación tras el mostrador. Batea lo que le echen.",casero="Dueño de media ciudad. La otra media está en trámites."}
static func duelo(a:String,b:String)->Array: ## [[quien 0/1, frase]...]
	if a==b:return[[0,"¿Y tú quién eres, con esa cara tan bonita?"],[1,"El original. Tú eres la copia sin garantía."]]
	var q:=D.get(a+"-"+b,D.get(b+"-"+a)) as Array
	if q==null or q.is_empty():return[]
	var i:=0 if q[0]==a else 1;return[[i,q[1]],[1-i,q[2]]]
static func arcade(id:String,sd:int)->Array: ## orden de rivales: [{ids, tipo}]
	var r:=RandomNumberGenerator.new();r.seed=sd;var L:=[]
	for x in Data.IDS.slice(0,11):
		if x!=id and x!=H[id].rival:L.append(x)
	for i in range(L.size()-1,0,-1):var j:=r.randi()%(i+1);var z=L[i];L[i]=L[j];L[j]=z
	var o:=[{ids=[L[0]],t="n"},{ids=[L[1]],t="n"},{ids=[L[2]],t="n"},{ids=[L[3],L[4]],t="doble"},{ids=[L[5]],t="n"},{ids=[L[6]],t="n"}]
	if H[id].rival!="casero":o.append({ids=[H[id].rival],t="rival"})
	else:o.append({ids=[L[7]],t="rival"})
	o.append({ids=["casero"],t="jefe"});return o
