class_name Dat
## Tablas del juego
const HE:=["fran","jose","joserra","nacho","joaquin"]
const REG:=["mar","vieja","centro","parque","puerto","paseo","real","rastro","fuertes","acantilados","rio","cabrerizas"]
const RN:={mar="Mar de Alborán",vieja="Melilla la Vieja",centro="Centro modernista",parque="Parque Hernández",puerto="Puerto",paseo="Paseo Marítimo",real="Barrio del Real",rastro="El Rastro",fuertes="Fuertes exteriores",acantilados="Acantilados de Aguadú",rio="Río de Oro",cabrerizas="Cabrerizas"}
const RA:={mar="Mar sin fondo",vieja="La Vieja que recuerda",centro="Centro del revés",parque="Parque que respira",puerto="Puerto seco",paseo="Paseo sin mar",real="El Real hundido",rastro="Rastro de nadie",fuertes="Fuertes que vigilan",acantilados="Filo del mundo",rio="Río de polvo",cabrerizas="Cabrerizas en sombra"}
## fuerza, velocidad, aguante (menos = mejor), ticks por golpe, color, nombre, clase, don, texto del don
static var H:={
fran=dict_h(1.35,82,1.,15,"e05038","FRAN","Guerrero","MAZAZO","Rompe rocas grandes y deja sentado al que pille. Pégale a algo gordo y ya."),
jose=dict_h(1.2,66,.6,18,"4878d8","JOSÉ POLISIA","Coloso","EMPUJÓN","Arrolla sin despeinarse y empuja bloques de dos por dos. Llegar, llega. Cuándo, ya veremos."),
joserra=dict_h(1.,92,1.,13,"38b070","JOSERRA","Escurridizo","ESCAQUEO","Rueda por encima de trampas y huecos. Si le atacan mientras rueda, devuelve el doble."),
nacho=dict_h(.95,80,.75,14,"e0a030","NACHO","Guardián","PARAPETO","Escudo por los cuatro lados: frena llamas y devuelve los disparos hacia donde apuntes."),
joaquin=dict_h(.85,108,1.1,9,"b060e0","JOAQUÍN","Rayo","ESPRINT","Corre como si le fueran a cobrar. Se cuela por rendijas y llega a las placas con prisa.")}
static func dict_h(a:float,v:float,d:float,t:int,c:String,n:String,k:String,o:String,x:String)->Dictionary:return{atk=a,vel=v,def=d,t=t,col=Color(c),n=n,k=k,don=o,txt=x}
const ESP:=[0.,2.,3.2,4.8,7.]
## golpes de cada uno: [pose, pasos, primer y ultimo paso en que da, avance, alcance de mas, arco, dano, empuje, tipo, dibujo de la estela]
const GO:={
fran=[["a1",21,7,14,1.7,7.,1.9,1.55,5.,"tajo","h"],["a2",25,10,18,2.4,8.,1.6,2.5,8.,"remate","v"],["a3",28,13,21,2.2,11.,1.9,3.1,9.5,"remate","v"]],
jose=[["a1",20,7,15,1.2,10.,2.8,1.1,4.,"tajo","h"],["a2",17,5,11,3.3,2.,1.5,1.,7.,"empujon",""],["a3",25,8,17,1.7,9.,1.9,2.1,12.5,"lanza","h"]],
joserra=[["a1",11,2,7,.6,2.,1.4,1.,2.2,"tajo","h"],["a2",13,2,8,1.2,6.,2.4,.9,2.6,"tajo","h"],["a3",13,2,8,4.6,4.,7.,1.15,2.,"tajo","t"],["a4",21,4,17,1.4,9.,7.,2.1,7.5,"remate","o"]],
nacho=[["a1",14,3,9,2.,0.,1.5,.85,5.5,"escudazo",""],["a2",13,3,8,1.6,12.,.8,1.25,2.6,"tajo","t"],["a3",20,4,13,1.5,7.,1.7,2.15,8.,"remate","u"]],
joaquin=[["a1",7,1,5,1.5,3.,1.1,.85,1.2,"tajo","t"],["a2",7,1,5,1.5,3.,1.1,.85,1.2,"tajo","t"],["a3",7,1,5,1.5,3.,1.1,.85,1.2,"tajo","t"],["a4",7,1,5,1.7,3.,1.1,.9,1.4,"tajo","t"],["a5",16,4,12,4.2,8.,1.1,2.2,7.5,"remate","t"]]}
static func golpes(h:String,m:Dictionary)->Array: ## los suyos, con lo que haya aprendido
	var L:Array=GO[h]
	if h=="fran" and not m.has("f1"):return L.slice(0,2)
	if h=="joaquin" and m.has("q2"):return L.slice(0,4)+L.slice(0,2)+L.slice(4)
	return L
const CARG:={fran="MOLINETE",jose="PISOTÓN",joserra="CULEBREO",nacho="TAPA VA",joaquin="MIL MANOS"}
## mejoras a elegir: de quien (vacio: de todos), nombre, que hace
const MEJ:={
f1=["fran","Bis, bis","Fran pega un golpe más: un martillazo saltando."],f2=["fran","Mazazo con eco","El mazazo abre una grieta que sigue recto y se lleva lo que pille."],f3=["fran","Cabezota","Mientras pega no le cortan el golpe, y todo le duele la mitad."],
j1=["jose","Manos largas","José lanza a los bichos más lejos, y lo que tocan se cae."],j2=["jose","Tren de cercanías","El empujón llega el doble de lejos."],j3=["jose","Desayuno fuerte","Cada ocho bichos tumbados por José, media caña."],
r1=["joserra","Visto y no visto","Después de una esquiva o un escaqueo, el primer golpe vale doble."],r2=["joserra","Hoy no me pillas","La contra de Joserra dura más y devuelve nervio."],r3=["joserra","Culebra larga","El culebreo cargado pasa por seis en vez de por tres."],
n1=["nacho","Tapa con púas","El que le pega al escudo de Nacho se pincha."],n2=["nacho","Cabemos todos","El parapeto cubre también a los que estén pegados."],n3=["nacho","Rebote largo","La tapa lanzada rebota en seis en vez de en tres."],
q1=["joaquin","Sin frenos","El esprint gasta la mitad de nervio."],q2=["joaquin","Siete de una","Dos golpes más antes de la estocada."],q3=["joaquin","Suela caliente","El esprint deja brasas por donde pasa."],
g1=["","Uña y carne","La fuerza de dos se llena mucho antes."],g2=["","Uno para dos","Cada ataque de dos cura una caña a los dos."],g3=["","Pulmones nuevos","El golpe cargado sale antes para los cinco."]}
## ataques de dos: nombre, como va, grito de cada uno
const DUO:={
"fran+jose":["LA CARGA DEL BAR","carga"],"fran+joserra":["PARTIDA DE BOLOS","bolo"],"nacho+fran":["YO TE CUBRO","cubre"],"fran+joaquin":["DUETO ELÉCTRICO","ondas"],"jose+joserra":["EL TIOVIVO","giro"],
"jose+nacho":["LA MURALLA","carga"],"jose+joaquin":["ALLÁ VA JOAQUÍN","lanza"],"joserra+nacho":["CARAMBOLA","cadena"],"joserra+joaquin":["VISTO Y NO VISTO","cadena"],"nacho+joaquin":["TRAMPOLÍN","caida"]}
static func duo(a:String,b:String)->String:
	for k in DUO:if k==a+"+"+b or k==b+"+"+a:return k
	return ""
const IT:={
escopeta=["Escopeta de corchos","De la caseta de tiro. Se ganó un peluche y se quedó el arma. Arrastra el botón para apuntar; al borde, dispara."],
garbancera=["Garbancera del legionario","Dispara garbanzos. Del puchero del cuartel. Nadie los echó de menos."],
petardos=["Petardos del año pasado","Humedecidos, ilegales y con la mecha corta. Como el grupo."],
chancla=["Chancla voladora","Vuelve siempre. Tecnología de madre, siglos de desarrollo."],
tirachinas=["Tirachinas del coronel","Requisado en 1893. Todavía apunta mejor que Joserra al baño."],
cana_p=["Caña de pescar","Se engancha a los postes de madera y te arrastra. También pesca bichos."],
farol=["Farol de aguador","Enciende antorchas y quema raíces. No sirve para asar pinchitos. Ya lo hemos probado."],
levante=["Bastón de Levante","Sopla. Mueve molinos, empuja bichos y vuelve locos a los peinados."],
poniente=["Bastón de Poniente","Hiela el agua delante de ti. Cruza ligero, que esto no es Groenlandia."],
torcida=["Brújula Torcida","No señala el norte. Señala la otra Melilla. Úsala en la calle."],
patinete=["Patinete de tercera mano","Púlsalo en la calle y a correr. Frena regular. El timbre no va; grita tú."],bocata=["Bocata de calamares","Recupera cuatro cañas. El pan es de ayer. Los calamares, ni idea."],
termo=["Termo de té","Recupera todo el nervio. Lleva media bolsa de azúcar."],
flotador=["Flotador de patito","Para cruzar el agua. La dignidad, en la orilla."],
botas=["Zapatillas de rebajas","Corres más. La izquierda suena."],
guantes=["Guantes de obra","Pegas más fuerte. Son de Nacho; no preguntes por el olor."],
espada1=["Palo de fregona","El arma de un héroe con el bar recién fregado."],espada2=["Sable del desván","Cortaba cabezas. Ahora corta, y ya es mucho."],espada3=["Levantina","Forjada con viento. Pesa como una multa."],espada4=["Filo del Quinto Sello","Corta hasta lo que se ha olvidado."],
escudo1=["Tapa de olla exprés","Para piedras. Huele a lentejas."],escudo2=["Señal de prohibido","Para casi todo, menos los patinetes."],escudo3=["Rodela de Rostrogordo","Para balas de cañón. Y a los pesados."],
ropa1=["Chándal gordo","Algodón de 1994. Indestructible."],ropa2=["Coraza de cangrejo","Duele menos. Pica más."],ropa3=["Capote del farero","Con esto no te mata ni el IBI."],
anillo1=["Anillo del mal genio","Pegas un cuarto más."],anillo2=["Anillo de la abuela","Recuperas cañas poco a poco. Come algo, hijo."],anillo3=["Anillo de la cafeína","El nervio vuelve el doble de rápido."],anillo4=["Anillo del usurero","Doble de duros. Triple de remordimientos."],anillo5=["Anillo del ruedo","Los golpes cargados salen antes."],anillo6=["Anillo de nácar","Aguantas más y te llueven los objetos."],
sello1=["Sello del Agua","Del aguador. Está siempre húmedo."],sello2=["Sello del Pan","De la panadera. Cruje."],sello3=["Sello de la Pólvora","Del artillero. Mejor no acercarlo al farol."],sello4=["Sello de la Sal","Del pescador. Sabe a lo que parece."],sello5=["Quinto Sello","No era una cosa. Nunca fue una cosa."],
foto=["Foto con seis niños","Vosotros cinco, en el 99. Y un hueco con zapatillas."],carta=["Carta sin remite","Huele a archivo."],hierba=["Hierbabuena de Yamina","Dice que sin esto no hay té ni hay nada."],pan=["Pan de Yamina","Todavía quema."],pieza=["Trozo de cerámica","Encaja con otro. Como vosotros, a golpes."]}
## conducta de los cuarenta bichos: nombre, vida, dano, velocidad, conducta, parametros
const B:={
rata=["Rata de callejón",4,1,46,"lanza",{r=70,v=130}],gaviota=["Gaviota chulesca",5,1,60,"pica",{r=100,v=165}],paloma=["Paloma sin vergüenza",3,1,55,"bombardea",{}],gato=["Gato con antecedentes",6,1,50,"salta",{r=84,v=150,h=16}],
cucaracha=["Cucaracha de campeonato",3,1,85,"zigzag",{}],avispa=["Avispa del parque",4,1,62,"vuela",{}],cangrejo=["Cangrejo con prisa",6,1,64,"lado",{}],medusa=["Medusa de agosto",5,1,24,"electrica",{}],
pez=["Pez fuera del agua",4,1,40,"salta",{r=120,v=90,h=20}],charco=["Charco con carácter",6,1,32,"divide",{}],erizo=["Erizo de mar y de malas",8,1,22,"puas",{n=8}],pulpo=["Pulpo de oficina",7,1,36,"dispara",{k="tinta",r=120,c=95}],
caracol=["Caracol del Rif",9,1,16,"concha",{}],planta=["Planta que no riegas",6,1,0,"torreta",{k="piedra",n=1,r=120,c=90}],chumbera=["Chumbera rencorosa",7,1,26,"puas",{n=5}],hoja=["Hoja en modo hacha",4,1,75,"gira",{}],
raiz=["Raíz inoportuna",6,1,0,"entierra",{}],murcielago=["Murciélago de mina",3,1,72,"vuela",{}],farolillo=["Farolillo suelto",6,1,34,"dispara",{k="fuego",r=110,c=110}],fantasma=["Fantasma tímido",6,1,46,"timido",{}],
sabana=["Sábana del tendedero",5,1,58,"vuela",{}],soldado=["Soldado sin relevo",8,1,42,"lanza",{r=90,v=140}],artillero=["Artillero de permiso",8,1,34,"bomba",{r=110,c=130}],armadura=["Armadura vacía",15,2,30,"escudo",{}],
gargola=["Gárgola de cornisa",11,2,85,"estatua",{}],maniqui=["Maniquí de escaparate",8,1,78,"mirame",{}],espejo=["Espejo ofendido",8,1,52,"imita",{}],reloj=["Despertador furioso",7,2,62,"explota",{}],
candil=["Candil andante",6,1,34,"rastro",{}],buzon=["Buzón con hambre",9,1,0,"torreta",{k="papel",n=3,r=130,c=110}],cono=["Cono de obra eterna",7,1,40,"rebota",{v=135}],contenedor=["Contenedor habitado",14,1,30,"escupe",{k="rata",m=2}],
patinete=["Patinete sin dueño",6,1,30,"rebota",{v=185}],recibo=["Recibo de la luz",5,1,66,"ladron",{}],sombra=["Sombra prestada",7,1,58,"teleporta",{}],ladrona=["La que se lleva el jamón",99,0,90,"huye",{}],ojo=["Ojo de escalera",8,1,30,"dispara",{k="orbe",r=140,c=85}],
grieta=["Grieta con ideas",12,1,0,"escupe",{k="sombra",m=2}],estrella=["Estrella de mal fondo",7,1,72,"gira",{}],gremial=["Agremiado del Umbral",9,1,34,"mago",{}],ladrillo=["Ladrillo de los de antes",14,2,30,"aplasta",{v=200}]}
const RB:={vieja=["gaviota","gato","paloma","murcielago"],centro=["paloma","rata","patinete","recibo","buzon","cono"],parque=["avispa","planta","hoja","paloma"],puerto=["gaviota","cangrejo","rata","contenedor"],paseo=["cangrejo","medusa","gaviota","pez"],real=["rata","cucaracha","patinete","contenedor","cono"],rastro=["rata","gato","cucaracha","buzon"],fuertes=["chumbera","avispa","soldado","murcielago"],acantilados=["chumbera","gaviota","erizo","caracol"],rio=["rata","charco","caracol","avispa"],cabrerizas=["chumbera","gato","ladrillo","cono"],mar=["gaviota"]}
const RBA:={vieja=["fantasma","soldado","gargola","sombra"],centro=["maniqui","espejo","reloj","ojo"],parque=["raiz","hoja","grieta","planta"],puerto=["pulpo","estrella","erizo","sombra"],paseo=["estrella","medusa","ojo","farolillo"],real=["charco","pulpo","sabana","gremial"],rastro=["sabana","candil","sombra","gremial"],fuertes=["armadura","artillero","fantasma","gargola"],acantilados=["ojo","grieta","sombra","caracol"],rio=["candil","reloj","sombra","raiz"],cabrerizas=["ladrillo","gargola","ojo","gremial"],mar=["sombra"]}
## jefes: nombre, apodo, vida, dano, musica
const J:={
camarero=["EL CAMARERO QUE NUNCA VIENE","Lleváis pidiendo desde las diez.",34,1.,"j_g_jose"],
anguila=["LA MADRE DEL ALJIBE","Lleva abajo desde 1571. Y con hambre.",85,1.,"j_anguila"],ficus=["EL FICUS QUE VINO A QUEDARSE","Lo plantaron en una maceta. Craso error.",130,1.5,"j_ficus"],canon=["EL SITIADOR","Nadie le ha dicho que el sitio acabó.",170,2.,"j_canon"],percebe=["CAPITÁN PERCEBE","Agarrado al cargo desde la botadura.",210,2.,"j_percebe"],
coronel=["EL CORONEL SIN CABEZA","La cabeza la tiene. No la lleva puesta.",290,2.5,"j_coronel"],marea=["LA MAREA","Sube. Y no pide permiso.",340,3.,"j_marea"],reflejo=["LA DUEÑA DEL ESPEJO","Vive en la planta que no existe.",390,3.,"j_reflejo"],
ladron=["EL COBRADOR DE FAROLAS","La luz sube cada mes. Él la baja.",270,2.5,"j_g_joserra"],perro=["CANCERBERO DEL CONTENEDOR","Tres cabezas y ninguna está vacunada.",310,3.,"j_g_jose"],toro=["EL RECUERDO DEL TORO","No quiere pelea. Quiere que te apartes.",320,3.,"j_g_fran"],farero=["EL FARERO QUE NO DUERME","Ciento veintiún escalones de insomnio.",310,3.,"j_g_nacho"],prisa=["LA PRISA","Siempre llega antes que tú. No sabe a dónde.",290,3.,"j_g_joaquin"],
farazo=["EL FARO QUE SE LEVANTÓ","Doce metros de piedra y ni un rato de descanso.",430,2.5,"j_umbral"],
mohamed=["MOHAMED","El sexto de la foto.",470,3.,"j_mohamed"],relojero=["DON ANSELMO, EL RELOJERO","Siempre son las 3:17.",280,2.6,"j_relojero"],umbral=["EL UMBRAL","Todo lo que Melilla olvidó, mirándote.",800,3.3,"j_umbral"]}
## la gramola: [cancion, titulo, donde suena y a que suena]
const GRA:=[["f_navidad","Villancico del levante","Navidad · campanillas y zambomba"],["f_feria","Farolillos de San Lorenzo","Feria · por sevillanas"],["f_santa","Paso por la Avenida","Semana Santa · tambor y corneta"],["f_ramadan","Harira a las ocho","Ramadán y Aíd · laúd y darbuka"],["centro","La Avenida de paseo","Centro · de siempre"],["centro2","Escaparates apagados","Centro · swing con saxo"],["parque","Domingo en el Hernández","Parque · de siempre"],["parque2","Bajo el ficus","Parque · reggae sin prisa"],["vieja","Cuesta de la Florentina","Melilla la Vieja · de siempre"],["vieja2","Las once en el aljibe","Melilla la Vieja · guitarra y chelo"],["puerto","Sale el melillero","Puerto · de siempre"],["puerto2","Cubierta con resaca","Puerto · giga de acordeón"],["paseo","Paseo abajo","Paseo Marítimo · de siempre"],["paseo2","Chiringuito","Paseo Marítimo · cumbia"],["real","Portales del Real","Barrio del Real · de siempre"],["real2","Rock del Real","Barrio del Real · rock del sur"],["rastro","Puestos y regateo","El Rastro · de siempre"],["rastro2","Té con hierbabuena","El Rastro · trance de patio"],["fuertes","Ronda de guardia","Fuertes · de siempre"],["fuertes2","Los cien días","Fuertes · galope con coro"],["acantilados","Aguadú","Acantilados · de siempre"],["acantilados2","Curvas de Aguadú","Acantilados · surf"],["rio","El Río de Oro","Río · de siempre"],["rio2","Caña, rana y cascos","Río · casero, con piano eléctrico"],["cabrerizas","Cuesta arriba","Cabrerizas · de siempre"],["cabrerizas2","El barrio con luces","Cabrerizas · sintetizadores"],
	["moto","Vespino a fondo","En la moto · rocanrol"],["noche","Las cinco de la mañana","De madrugada · piano solo"],["bar","Barra llena","En los bares · pachanga"],["tienda","Ultramarinos","En las tiendas · hilo musical"],["casa","La casa de siempre","En las casas"],["tormenta","Levante fuerte","La tormenta"],["alterada","La otra Melilla","La Melilla alterada"],["desafio","La azotea del tiempo","El desafío"],["secreto","Cuartos cerrados","Sitios escondidos"],["d_agua","Los aljibes","Mazmorra 1"],["d_raices","Raíces","Mazmorra 2"],["d_cueva","Las cuevas del Conventico","Mazmorra 3"],["d_barco","El barco","Mazmorra 4"],["d_fuerte","El fuerte","Mazmorra 5"],["d_hundida","La ciudad hundida","Mazmorra 6"],["d_espejo","El espejo","Mazmorra 7"],["d_sello","El Quinto Sello","Mazmorra final"],["titulo","Los cinco al fuego","La portada"],["creditos","Hasta otra","Los créditos"]]
const TEMA:={aljibe="d_agua",raices="d_raices",cueva="d_cueva",barco="d_barco",fuerte="d_fuerte",inundada="d_hundida",espejo="d_espejo",sello="d_sello",arena="secreto",faro="secreto",casa="casa"}
const LUZ:={aljibe=Color(.62,.72,.84),raices=Color(.78,.82,.66),cueva=Color(.72,.62,.62),barco=Color(.70,.68,.80),fuerte=Color(.76,.68,.66),inundada=Color(.58,.76,.88),espejo=Color(.80,.68,.88),sello=Color(.60,.54,.80),arena=Color(1,.94,.84),faro=Color(.78,.82,.92),casa=Color(1,.95,.88)}
const MA:={d1="Aljibes de las Peñuelas",d2="Las Raíces del Parque",d3="Cuevas del Conventico",d4="El Vapor Que No Salió",d5="Minas de Victoria Grande",d6="El Mercado Sumergido",d7="La Casa Que Sobra",d8="El Último Umbral",s1="Cueva de Aguadú",s2="Fuerte de Rostrogordo",s3="El Ruedo de los Recuerdos",s4="El Faro",r="Melilla",a="La otra Melilla",casas="Interior",des="La Azotea del Tiempo"}
