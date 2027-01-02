class_name Guion
## La historia, las misiones, las tiendas y los premios
static var TX:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/textos.json"))
static var LU:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/lugares.json"))
const CAP:=["","LA NOCHE DEL SELLO","LOS SÍMBOLOS PERDIDOS","LA MELILLA OCULTA","EL PUERTO OLVIDADO","LOS SECRETOS DE LA FORTALEZA","LA CIUDAD AL OTRO LADO","LA TRAICIÓN","LOS CINCO GUARDIANES","EL ORIGEN DEL QUINTO SELLO","EL ÚLTIMO UMBRAL"]
const GS:={sal=["¡Buenas!","¡Hombre, tú por aquí!","¡Feliz año!","¡Adiós, adiós!","¡Ay, qué alegría!","¿Nos conocemos?"],ris=["Jajaja, ¿de qué nos reímos?","¡Calla, que me da!","Ya están los cinco.","¡Ay, qué risa más tonta!"],bai=["¡Olé!","¡Eso es arte, hombre!","¡Que no decaiga!","Ni en la Feria, vamos.","Dale ahí, dale."],que=["A mí no me mires.","Di que sí, hijo.","Eso, en ventanilla.","Pues anda que yo…"],ind=["¿Dónde?","Allí no hay na.","Eso lleva así desde el 97.","¿El qué? ¿Eso?"],chc=["¡Choca!","¡Míralos, qué apañados!"]}
const NOM:={fran="FRAN",jose="JOSÉ POLISIA",joserra="JOSERRA",nacho="NACHO",joaquin="JOAQUÍN",mohamed="MOHAMED",karim="KARIM",anselmo="DON ANSELMO",abuela="DOÑA REMEDIOS",yamina="YAMINA",abdel="ABDEL",raquel="RAQUEL",vijay="VIJAY",samuel="DON SAMUEL",pescador="EL PESCADOR",legion="EL LEGIONARIO",chaval="CHAVAL",chavala="CHAVALA",senor="UN SEÑOR AL SOL",taxista="TAXISTA",enfermera="ENFERMERA",N="",colono="EL QUE LLEGÓ EN BARCO",panadera="LA PANADERA",nina="LA NIÑA DE LA TIZA",sereno="EL SERENO",torero="EL DE LA TARDE DEL 47",aguador="EL AGUADOR",paco="PACO",encarni="ENCARNI",mimuna="MIMUNA",hamed="HAMED",pepe="PEPE, EL BARBERO",toni="TOÑI",marga="MARGA",salomon="SALOMÓN",pura="DOÑA PURA",loli="LOLI",piston="EL PISTÓN",nora="NORA",dani="DANI",yas="YASMINA",ruben="RUBÉN"}
const SP:Dictionary={}
## pasos de la historia: capitulo, objetivo, mapa, sitio, tipo, clave, escena al cumplirlo, premios
const H:=[
[1,"Una noche tranquila en el bar.","casas","bar","intro","","intro",["espada1","escopeta"]],
[1,"¡Se han llevado el jamón! A la calle.","casas","bar","calle","","calle1",["fl:tormenta"]],
[1,"¡Que no se escape con el jamón! Va hacia la Plaza de España.","r","fuente_","zona","70","apagon",["sombras"]],
[1,"¡Vuestras propias sombras! Defendeos.","r","fuente_","lucha","","apagon2",[]],
[1,"Busca a don Anselmo en el Archivo, en Melilla la Vieja.","r","archivo","habla","anselmo","archivo1",["escudo1"]],
[1,"Entra en los Aljibes de las Peñuelas, en la Vieja.","r","d1","maz","d1","d1_entra",[]],
[1,"Encuentra el Sello del Agua.","d1","","jefe","anguila","sello1",["sello1","-fl:tormenta","cap:2"]],
[2,"Ve al Parque Hernández.","r","d2","zona","100","parque",[]],
[2,"Quema las raíces con el farol y baja.","r","d2","maz","d2","d2_entra",[]],
[2,"Encuentra el Sello del Pan.","d2","","jefe","ficus","sello2",["sello2"]],
[2,"Alguien os espera en el templete del parque.","r","kiosco","zona","64","mohamed1",["cap:3"]],
[3,"Pídele explicaciones a don Anselmo en el Archivo.","r","archivo","habla","anselmo","brujula",["torcida"]],
[3,"Usa la Brújula Torcida en la calle.","r","","dim","a","otra",[]],
[3,"Entra en las Cuevas del Conventico.","r","d3","maz","d3","d3_entra",[]],
[3,"Encuentra el Sello de la Pólvora.","d3","","jefe","canon","sello3",["sello3","cap:4"]],
[4,"Habla con el pescador del puerto.","r","n:pescador","habla","pescador","pescador1",["espada2"]],
[4,"Cruza a la otra Melilla y busca el vapor en el puerto seco.","a","d4","maz","d4","d4_entra",[]],
[4,"Encuentra el Sello de la Sal.","d4","","jefe","percebe","sello4",["sello4","cap:5"]],
[5,"Habla con el legionario de Victoria Grande.","r","n:legion","habla","legion","legion1",["garbancera"]],
[5,"Vuela la entrada tapiada de Victoria Grande.","r","d5","maz","d5","d5_entra",[]],
[5,"Encuentra el cuaderno del coronel.","d5","","jefe","coronel","sello5a",["espada3"]],
[5,"Visita a doña Remedios.","r","casa_abuela","habla","abuela","abuela1",["foto","cap:6"]],
[6,"Busca el mercado hundido del Real, al otro lado.","a","d6","maz","d6","d6_entra",[]],
[6,"Sigue la voz de Karim.","d6","","jefe","marea","karim1",["flotador","cap:7"]],
[7,"Ve a la casa de la Avenida, al otro lado.","a","d7","maz","d7","d7_entra",[]],
[7,"Encuentra a Mohamed y a don Anselmo.","d7","","jefe","reflejo","traicion",["-sellos","plaza","cap:8"]],
[8,"Cada uno con lo suyo: encuentra a los cinco guardianes.","r","","guard","","",["sellos","cap:9"]],
[9,"Mohamed espera en el Conventico, al otro lado.","a","d3","zona","60","origen",[]],
[9,"Baja al Umbral, bajo la Plaza de España, al otro lado.","a","d8","maz","d8","d8_entra",[]],
[9,"Detén a Mohamed.","d8","","jefe","mohamed","mohamed3",["cap:10"]],
[10,"Para el reloj de don Anselmo.","d8","","jefe","relojero","umbral1",["umbral"]],
[10,"Cierra el Umbral. A cada ojo, el amigo de su color.","d8","","jefe","umbral","final",["bar","final2"]],
[10,"Melilla está a salvo. Quedan recados, sótanos y una azotea.","r","","libre","","",[]]]
const GU:={ladron="joserra",perro="jose",toro="fran",farero="nacho",prisa="joaquin"}
const MIS:={
abdel=["Ratas con estudios","mata","rata",6,"ropa1","Abdel, junto al Mercado del Real. Las ratas salen por el Real, el Rastro y el puerto."],
yamina=["El pan no espera","pan","",2,"caja","Lleva el pan al legionario de Victoria Grande y al pescador del puerto."],
taxista=["Ocho paradas del COA","par","",8,"botas","Acércate a las paradas del COA para apuntarlas."],
raquel=["Bandera morada","mata","medusa",5,"anillo6","Las medusas pasean por el Paseo Marítimo."],
samuel=["El tercer azulejo","piez","",6,"escudo2","Los trozos brillan en el suelo: Vieja, parque, Real, Rastro, fuertes y Paseo."],
chavala=["La ruta entera","zon","",11,"duros100","Pisa las once zonas de la ciudad."],
chaval=["Patinetes sin dueño","mata","patinete",4,"guantes","Van sueltos por el centro y por el Real."],
enfermera=["Urgencias con alas","mata","murcielago",5,"nervio1","Murciélagos: en la Vieja y en los fuertes."],
vijay=["Recibos voladores","mata","recibo",5,"anillo4","Los recibos vuelan por el centro."],
senor=["Examen de melillense","quiz","",1,"duros80","Tres preguntas junto al templete del parque."],
abuela=["Un gato llamado Interventor","gato","",1,"anillo2","El gato mira palomas en el Parque Hernández."],
paco=["Cafés para llevar","lleva",["marga","salomon","pepe"],3,"caja","Un café para Marga (librería), otro para Salomón (tejidos) y otro para Pepe (barbería)."],
encarni=["Churros contrarreloj","lleva",["taxista","raquel"],2,"duros100","Tres minutos para llevar churros al taxista de la plaza y a Raquel, en el Paseo."],
mimuna=["Clientela con antenas","mata","cucaracha",5,"petmax","Cucarachas de campeonato: por el Rastro y por el Real."],
hamed=["Hierbabuena fresca","lleva",["mimuna","yamina"],2,"nervio1","Un manojo de Mimuna (ultramarinos) y otro de Yamina (panadería)."],
pepe=["Conversación de barbería","quiz","",1,"duros80","Tres preguntas en la barbería."],
toni=["Vinilos con alas","mata","gaviota",5,"duros100","Las gaviotas chulescas andan por el puerto, el Paseo y Melilla la Vieja."],
marga=["Devoluciones pendientes","lleva",["abuela","samuel","enfermera"],3,"nervio1","Tres libros: doña Remedios, Samuel el relojero y la enfermera."],
salomon=["Botones de ancla","mata","cangrejo",5,"caja","Los cangrejos pasean por el puerto y por el Paseo."],
pura=["Reunión de vecinos","lleva",["pepe","salomon","marga","toni"],4,"duros100","Avisad a Pepe, a Salomón, a Marga y a Toñi."],
nora=["El escondite más largo","lleva",["dani","yas","ruben"],3,"caja","Uno huele a libro, otra a té y otro a churros."],
loli=["Peces que no saben volver","mata","pez",4,"duros80","Andan dando saltos por el Paseo Marítimo."],
piston=["Rodaje","moto","",30,"duros100","Tres kilómetros en moto. Después, correrá más."],
olvidados=["Los olvidados","olv","",6,"nervio1","Seis vecinos de la otra Melilla quieren que alguien se acuerde de ellos."]}
const QUIZ2:=[["¿Qué viento te despeina aquí sin pedir permiso?",["La Tramontana","El Levante","El del secador"],1],["Si pides una «sombra» en el café, ¿qué te ponen?",["Un toldo","Un vaso de agua","Más leche que café"],2],["¿Quién fundó la conversación de ascensor?",["El que se quedó encerrado","El tiempo","Las dos son buenas"],2]]
const QUIZ:=[["¿Cómo le decimos aquí al quiosco?",["Carrillo","Puestecillo","Kioskón"],0],["¿Cuántos días duró el sitio de 1774 a 1775?",["Treinta","Cien","Un fin de semana"],1],["¿Qué arquitecto llenó el centro de casas modernistas?",["Gaudí","Mi cuñado","Enrique Nieto"],2]]
## solo en linea: losas gemelas. "dos": los dos a la vez encima. "guarda": uno aguanta en una losa y el otro despeja
static var PAR:Dictionary=_par() ## losas gemelas: mapa, casilla, tipo y premio
static func _par()->Dictionary:
	var o:={};var q:={g1=["r","dos","caja"],g2=["r","guarda","nervio1"],g3=["r","guarda","petmax"],g4=["r","dos","caja"],g5=["a","guarda","duros200"]}
	for k in q:var c:Array=LU.par[k];o[k]=[q[k][0],int(c[0]),int(c[1]),q[k][1],q[k][2]]
	return o
const TI:={bocata=[18,"bocata"],termo=[22,"termo"],pet=[12,"petardos"],mun=[10,"corcho"]}
const TU:={carrillo1=["caja",140],carrillo2=["nervio1",160],carrillo3=["petmax",120],carrillo4=["caja",200],carrillo5=["ropa1",120],carrillo6=["anillo3",220],patinete=["patinete",90]}
static func nueva(h:String)->Dictionary:
	return{v=1,mv=2,hero=h,act=h,act2="jose" if h!="jose" else "fran",red={},grupo=Dat.HE.duplicate(),cap=1,pas=0,fl={},inv={},eq={esp=0,esc=0,ropa=0,anillo=0},obj="",duros=0,pet=0,petmax=10,mun=24,llaves={},llavon={},plano={},bruj={},ab={},vmax=6,nmax=8,mapa="casas",x=10*16.,y=8*16.,dim="r",t=0.,hora=23.,mis={},par=[],zon=[],sal=[],vis={},ntot=0,muertes=0,vuelta=["r",0,0],entr={},quiz=0,cal={},mej={},pmej=0,dus={},rop={},mot="",vuel=1}
static func M()->Mundo:return Ent.M
static func e()->Dictionary:return Ent.M.est
static func paso()->Array:return H[mini(int(e().pas),H.size()-1)]
static func cel(m:String,k:String)->Vector2: ## sitio con nombre -> pixeles
	if k=="":return Vector2.ZERO
	if k=="fuente_":var a:Array=LU.are.fuente;return Vector2(a[0]*16+8,a[1]*16+8)
	if k.begins_with("n:"):var a:Array=LU.npc[k.substr(2)];return Vector2(a[0]*16+8,a[1]*16+12)
	if LU.casas.has(k):var a:Array=LU.casas[k];return Vector2(a[0]*16+16,a[1]*16+28)
	var s:Dictionary=Mapa.de(m).js.sitios if m in["r","a"] else {}
	if s.has(k):return Vector2(s[k][0]*16,s[k][1]*16+12)
	return Vector2.ZERO
static func meta()->Array: ## [mapa, punto] adonde hay que ir
	var p:=paso()
	if p[4]=="guard":
		var L:=1e12;var o=null
		for g in GU:
			if not e().fl.has("g_"+g):var a:Array=LU.are[g];var q:=Vector2(a[0]*16+8,a[1]*16+8);if q.distance_to(M().yo.p)<L:L=q.distance_to(M().yo.p);o=q
		return ["r",o] if o!=null else []
	if int(e().pas)==2:var la_:=Arranque.lad(M());if la_:return ["r",la_.p]
	if p[2] in["r","a"] and p[3]!="":return [p[2],cel(p[2],p[3])]
	return []
## =========================================================== poblar mapas
static func puebla(m:Mundo)->void:
	var es:=m.est
	if m.map.id=="casas":
		var S:Dictionary=m.map.js.salas;var P:=func(s:String,i:String,x:float,y:float,sp:=""):
			var o:Dictionary=S[s];var pl:Dictionary=o.get("p",{});var k_:String={c_cafe_senor="2",c_cafe_chavala="3",c_churros_taxista="2",c_teteria_senor="2",c_barbero_chaval="2",c_discos_chaval="2",c_discos_chavala="3",c_libros_senor="2",c_telas_enfermera="2",c_motos_chaval="2",c_chiringo_chavala="2",c_chiringo_pescador="3",c_ultra_senor="2",c_portal_senor="3",dani="4" if s=="libros" else "4",yas="4" if s=="teteria" else "5",ruben="4" if s=="churros" else "6"}.get(i,"1")
			if pl.has(k_) and(k_!="1" or sp==""):x=pl[k_][0];y=pl[k_][1]
			if i=="mimuna":y-=.35
			var g:=Gente.new(i,sp if sp!="" else i,Vector2((int(o.x)+2+x)*16+8,(int(o.y)+2+y)*16+12));m.N.append(g)
		P.call("bar","abdel",2,1)
		if es.cap<7:P.call("archivo","anselmo",8,3)
		P.call("casa_abuela","abuela",8,3);P.call("yamina","yamina",6,2);P.call("hospital","enfermera",3,3);P.call("mercado","vijay",8,3);P.call("pena","pescador",8,1);P.call("taller","samuel",6,3)
		for g in[["cafe","paco",3,1],["churros","encarni",4,1],["ultra","mimuna",12,1],["teteria","hamed",2,1],["barbero","pepe",5,3],["discos","toni",13,4],["libros","marga",13,3],["telas","salomon",12,3],["portal","pura",11,3],["portal_real","nora",6,4],["motos","piston",13,3],["chiringo","loli",4,1]]:P.call(g[0],g[1],g[2],g[3])
		for g in[["cafe","senor",11,5],["cafe","chavala",13,5],["churros","taxista",8,4],["teteria","senor",9,5],["barbero","chaval",4,5],["discos","chaval",7,6],["discos","chavala",3,2],["libros","senor",8,5],["telas","enfermera",8,2],["motos","chaval",6,5],["chiringo","chavala",8,4],["chiringo","pescador",12,5],["ultra","senor",7,3],["portal","senor",3,6]]: ## clientela
			if Barrio.abierto(g[0],float(es.hora)) and((int(es.hora)+g[0].length())%3!=0 or g[0] in["cafe","chiringo"]):P.call(g[0],"c_%s_%s"%[g[0],g[1]],g[2],g[3],g[1])
		if es.mis.has("nora") and int(es.mis.nora.s)==1:
			for g in[["libros","dani",15,1],["teteria","yas",15,2],["churros","ruben",15,1]]:if not es.fl.has("ll_nora_"+g[1]):P.call(g[0],g[1],g[2],g[3])
		if es.mis.has("nora") and int(es.mis.nora.s)==2:P.call("portal_real","dani",8,5);P.call("portal_real","yas",9,4);P.call("portal_real","ruben",5,5)
		for s in S:
			if S[s].has("ac"):var a:Array=S[s].ac;m._pon(Fiesta.Bulto.new(Vector2(float(a[2])*16.+8.,float(a[3])*16.+8.),1,1,{ac=str(a[0]),ct=str(a[1]),libre=true}))
		if es.fl.has("fin"):P.call("bar","mohamed",9,5);P.call("bar","karim",10,5)
	if m.map.id=="r":
		for i in LU.npc:
			var a:Array=LU.npc[i];m.N.append(Gente.new(i,i,Vector2(a[0]*16+8,a[1]*16+12)))
		if es.mis.has("abuela") and int(es.mis.abuela.s)==1 and int(es.mis.abuela.n)==0:var b:=cel("r","kiosco")+Vector2(-70,50);var g:=Gente.new("gato","gato",b);m.N.append(g)
	if m.map.id=="a":
		for i in LU.npa:
			var a:Array=LU.npa[i];var g:=Gente.new(i,SP.get(i,i),Vector2(a[0]*16+8,a[1]*16+12));g.alf=.72;m.N.append(g)
	if m.map.id=="r" and int(es.pas)==10:var g:=Gente.new("mohamed","mohamed",cel("r","kiosco")+Vector2(0,26));g.habla="";m.N.append(g)
	if m.map.id=="a" and int(es.pas)==27:var g:=Gente.new("mohamed","mohamed",cel("a","d3")+Vector2(0,20));g.habla="";m.N.append(g)
	marcas(m)
static func ciudad(m:Mundo)->void:
	var id:=m.map.id;var S:Dictionary=m.map.js.sitios
	if id=="r":
		for i in LU.casas:var a:Array=LU.casas[i];m._pon(Cosa.new("casa",Vector2i(a[0],a[1]),2,1,{to=i,col=a[2],gi=a[3],off=Vector2(a[4],a[5])}))
	for i in["d1","d2","d3","d4","d5","d6","d7","d8","s1","s2","toros","faro"]:
		if not S.has(i) or(id=="a" and i in["d1","d2","d5","s1","s2","toros","faro"]):continue
		var to:String={toros="s3",faro="s4"}.get(i,i);var c:=Cosa.new("entrada",Vector2i(int(S[i][0])-1,int(S[i][1])-2),2,2,{to=to,g={d2="y",s1="y",d5="g",s2="g"}.get(i,"")})
		m._pon(c);var fis:bool=c.d.g=="" or m.ab("%s:%s"%[id,c.clave]);c.s=1 if fis and abierta(to) else 0
	for i in S:
		if i.begins_with("coa"):m._pon(Cosa.new("parada",Vector2i(int(S[i][0]),int(S[i][1])-1),1,1,{k=i}))
		if i.begins_with("carrillo"):m._pon(Cosa.new("tienda",Vector2i(int(S[i][0])-1,int(S[i][1])-2),3,2,{k=i}))
	if Net.role!="":
		for g in PAR:
			var a:Array=PAR[g]
			if a[0]==id:
				for i in 2:var c:=Cosa.new("gemela",Vector2i(a[1]+i*7,a[2]),1,1,{k=g});m._pon(c);c.s=1 if m.est.fl.has(g) else 0
	for a in LU["ban" if id=="r" else "bana"]:m._pon(Cosa.new("banco",Vector2i(a[0],a[1]),1,1,{}))
	for a in LU.cof[id]:var c:=Cosa.new("cofre",Vector2i(a[0],a[1]),1,1,{k="c",q=a[2]});m._pon(c);m._estado(c)
static func abierta(d:String)->bool:
	var es:=e()
	if d in["s1","s2"]:return true
	if d=="s3":return es.fl.has("g_toro")
	if d=="s4":return es.fl.has("g_farero")
	for i in H.size():if H[i][4]=="maz" and H[i][5]==d:return int(es.pas)>=i
	return true
static func marcas(m:Mundo)->void: ## a quien le brilla la exclamacion
	var p:=paso()
	for g in m.N:
		g.marca=p[4]=="habla" and p[5]==g.id_
		if not g.marca and MIS.has(g.id_) and int(e().pas)>4 and mis_lista(g.id_)!=0:g.marca=true
		if not g.marca and int(e().pas)>4 and espera_(g.id_)!="":g.marca=true
static func mis_lista(i:String)->int: ## 0 nada, 1 se puede empezar, 2 lista para cobrar
	if i=="abuela" and int(e().cap)<6 or i=="olvidados":return 0
	if not e().mis.has(i):return 1
	var q:Dictionary=e().mis[i];return 2 if int(q.s)==1 and int(q.n)>=cuanto(i) else 0
static func cuanto(i:String)->int:return int(MIS[i][3])
static func espera_(i:String)->String: ## alguien le manda algo a este vecino? (que recado)
	for k in e().mis:
		var d:Array=MIS.get(k,[]);if d.is_empty() or d[1]!="lleva" or int(e().mis[k].s)!=1:continue
		if i in d[2] and not e().fl.has("ll_%s_%s"%[k,i]) and(k!="encarni" or int(e().mis[k].get("t",0))>0):return k
	return ""
static func segundo()->void: ## una vez por segundo: la cuenta atras de los churros
	if not e().mis.has("encarni") or int(e().mis.encarni.s)!=1 or int(e().mis.encarni.n)>=2:return
	var q:Dictionary=e().mis.encarni;var t:=int(q.get("t",0));if t<=0:return
	q.t=t-1;if t-1 in[120,60,30,10]:Snd.sfx("tac");M().hud.aviso("A los churros les quedan %d segundos."%(t-1))
	if t==1:
		if Net.role!="c":q.n=0;for k in MIS.encarni[2]:e().fl.erase("ll_encarni_"+k)
		M().hud.aviso("Se han quedado fríos. Encarni hará otra tanda.");Snd.sfx("no");marcas(M());M().toca_est()
static func rueda(m:float)->void: ## metros hechos en moto, para el rodaje
	if not e().mis.has("piston") or int(e().mis.piston.s)!=1:return
	rod+=m
	if rod>=100.:
		rod-=100.;var q:Dictionary=e().mis.piston;q.n=int(q.n)+1;M().toca_est()
		if int(q.n)%5==0 and int(q.n)<=30:avisa("Rodaje: %d metros de 3000"%(int(q.n)*100))
		if int(q.n)==30:Snd.sfx("secreto");marcas(M())
static var rod:=0.

## =========================================================== avance de la historia
static func evento(t:String,k:String)->void:
	var p:=paso()
	if p[4]==t and p[5]==k and M().manda():cumple()
static func cumple()->void:
	var m:=M();var p:=paso();var i:=int(e().pas);if e().fl.has("c%d"%i):return
	e().fl["c%d"%i]=1;var L:Array=p[7]
	if p[6]!="":m.j.escena(p[6],func():_premia(L,i))
	else:_premia(L,i)
static func _premia(L:Array,i:int)->void:
	var m:=M();var es:=e();es.pas=i+1;var cola:=[];var c2:=0
	for x in L:
		if x.begins_with("cap:"):c2=int(x.substr(4))
		elif x.begins_with("fl:"):
			es.fl[x.substr(3)]=1
			if x=="fl:tormenta":cola.append(func():Arranque.suelta(m))
		elif x.begins_with("-fl:"):es.fl.erase(x.substr(4));es.hora=8.
		elif x=="-sellos":for s in["sello1","sello2","sello3","sello4"]:es.inv.erase(s)
		elif x=="sellos":for s in["sello1","sello2","sello3","sello4"]:es.inv[s]=1
		elif x=="sombras":
			for a in 3:var b:=m.cria("sombra",m.yo.p+Vector2.from_angle(a*2.1+.5)*64);b.mision="sombras";b.con="lanza";b.par={r=70,v=110};b.hp=5.;b.mx=5.
		elif x=="plaza":cola.append(func():m.va("r",cel("r","fuente_")+Vector2(0,30)))
		elif x=="umbral":
			m.act={};var o:Dictionary=m.map.js.salas["H"];m._pon_jefe("umbral",Vector2(int(o.x)*16+160,int(o.y)*16+104),"H")
		elif x=="bar":cola.append(func():es.fl.fin=1;es.hora=22.;es.vuelta=["r",0,0];m.va("casas",Vector2(9*16+8.,9*16.)))
		elif x=="final2":cola.append(func():m.get_tree().create_timer(2.4).timeout.connect(func():m.j.escena("final2",func():es.inv.sello5=1;m.toca_est();m.j.guarda(true);Net.game(["cre"]);m.j.creditos())))
		else:da(x,m.yo,true)
	if H[i][4]=="jefe" and str(H[i][2]) in["d1","d2","d3","d4","d5","d6"]:cola.append(func():sale(m.yo,"")) ## a la calle sin deshacer el camino
	m.toca_est();marcas(m);refresca(m)
	for f in cola:f.call()
	if c2>0 and c2!=int(es.cap):es.cap=c2;Net.game(["cap",c2]);m.j.capitulo(c2);m.j.musica()
	m.j.guarda(true);m.hud.obj()
static func refresca(m:Mundo)->void: ## puertas que se abren al avanzar
	for c in m.C:
		if c.t=="entrada" and c.s==0 and c.d.g=="" and abierta(c.d.to):c.s=1;m.fx("aro",c.p+Vector2(0,-16));Net.game(["cos",m.CK.find_key(c),1,c.c.x,c.c.y,0])
static func antes(k:String)->bool: ## escena previa a un jefe. true = espera
	var id:String={mohamed="mohamed2",relojero="relojero1"}.get(k,"")
	if id=="" or e().fl.has("v_"+id):return false
	e().fl["v_"+id]=1;M().j.escena(id,Callable());return true
static func opc_mej()->Array: ## tres para elegir: siempre las mismas hasta que se elija
	var es:=e();var L:=Dat.MEJ.keys().filter(func(k):return not es.mej.has(k) and(Dat.MEJ[k][0]=="" or Dat.MEJ[k][0] in es.grupo));var s:int=es.mej.size()*7919+int(Dat.HE.find(es.hero))*31+17;var o:=[];var de:Array=es.grupo.duplicate()
	while o.size()<3 and L.size()>0:
		s=(s*1103515245+12345)&0x7fffffff;var q:=L.filter(func(k):return Dat.MEJ[k][0]==es.act) if o.is_empty() else L.filter(func(k):return not o.any(func(x):return Dat.MEJ[x][0]==Dat.MEJ[k][0]));if q.is_empty():q=L
		var k:String=q[s/7%q.size()];o.append(k);L.erase(k)
	return o
static func mejora(k:String)->void:
	var es:=e();if int(es.pmej)<=0 or es.mej.has(k) or not Dat.MEJ.has(k):return
	es.mej[k]=1;es.pmej=int(es.pmej)-1;M().toca_est()
static func otra_mej()->void:var es:=e();if es.mej.size()+int(es.pmej)<Dat.MEJ.size():es.pmej=int(es.pmej)+1;M().toca_est()
static func jefe(b:Jefe)->void:
	var m:=M();var es:=e()
	if m.map.id=="des":return
	otra_mej()
	if b.t=="camarero":es.fl.camar2=1;es.ab.erase("J:r:camarero");da("bocata",m.yo);Snd.sfx("consigue") if Snd.st("consigue") else null;m.toca_est();return
	if b.t=="farazo":
		es.ab.erase("J:r:farazo");var v_:=int(es.fl.get("farazo",0));es.fl.farazo=v_+1;es.duros=int(es.duros)+(300 if v_==0 else 120)
		if v_==0:es.vmax=mini(40,int(es.vmax)+2);m.yo.hp=float(es.vmax)
		m.toca_est();m.hud.aviso("El Faro se ha vuelto a su sitio. Ha prometido no bajar… tanto. %d duros%s."%[300 if v_==0 else 120," y aguantas dos tragos más" if v_==0 else ""]);return
	if b.t in GU and m.map.ciudad:
		es.fl["g_"+b.t]=1;m.j.escena("g_%s2"%b.t,func():da("caja",m.yo,true);_guard())
		return
	es.vmax=mini(40,int(es.vmax)+2);m.toca_est();m.yo.hp=float(es.vmax);var p:=paso()
	if p[4]=="jefe" and p[5]==b.t:cumple()
	else:
		var pr:String={toro="anillo5",farero="ropa3"}.get(b.t,"")
		if pr!="":da(pr,m.yo)
static func _guard()->void:
	var es:=e();es.ab.erase("J:r:x");for g in GU:
		if not es.fl.has("g_"+g):M().hud.obj();return
	cumple()
static func mata(b:Bicho)->void:
	var es:=e();if b.mision=="sombras":
		var q:=0;for x in M().E.values():if x.mision=="sombras" and x!=b:q+=1
		if q==0 and paso()[4]=="lucha":es.fl.camar=1;M().toca_est() ## y ahora, el que falta
	for i in es.mis:
		var d:Array=MIS.get(i,[]);if d.is_empty() or d[1]!="mata" or d[2]!=b.t or int(es.mis[i].s)!=1:continue
		es.mis[i].n=int(es.mis[i].n)+1;M().toca_est()
		if int(es.mis[i].n)<=int(d[3]):avisa("%s: %d de %d"%[d[0],es.mis[i].n,d[3]])
		if int(es.mis[i].n)==int(d[3]):Snd.sfx("secreto");marcas(M())
static func encargo(LI:Array)->String: ## bicho que pide alguna mision y que vive en este barrio
	for i in e().mis:
		var d:Array=MIS.get(i,[]);if d.size()>2 and str(d[1])=="mata" and int(e().mis[i].s)==1 and d[2] in LI:return d[2]
	return ""
static func avisa(t:String)->void:M().hud.aviso(t);Net.game(["avi",t])
## =========================================================== conversaciones y misiones
static func habla(i:String,h:Heroe)->void:
	var m:=M();var es:=e();var p:=paso();if h==m.yo:Album.habla(i)
	if p[4]=="habla" and p[5]==i:cumple();return
	if i in["aguador","panadera","colono","nina","sereno","torero"]:
		if not es.mis.has("olvidados"):es.mis.olvidados={s=1,n=0}
		var k:="o_"+i
		if not es.fl.has(k):
			es.fl[k]=1;es.mis.olvidados.n=int(es.mis.olvidados.n)+1;m.j.escena(k,func():if int(es.mis.olvidados.n)==6:es.mis.olvidados.s=2;m.j.escena("olvidados_fin",func():da("nervio1",h);duros_(150)))
		else:m.j.escena(k,Callable())
		m.toca_est();return
	if i=="gato":
		es.mis.abuela.n=1;m.toca_est();m.j.escena("gato",func():m.N=m.N.filter(func(g):return g.id_!="gato"));return
	if int(es.pas)>4:
		if es.mis.has("yamina") and int(es.mis.yamina.s)==1 and i in["legion","pescador"] and not es.fl.has("pan_"+i):
			es.fl["pan_"+i]=1;es.mis.yamina.n=int(es.mis.yamina.n)+1;m.toca_est();m.j.escena("pan_"+i,func():marcas(m));return
		var le:=espera_(i)
		if le!="":
			es.fl["ll_%s_%s"%[le,i]]=1;es.mis[le].n=int(es.mis[le].n)+1;m.toca_est();Snd.sfx("coge")
			m.j.escena("ll_%s_%s"%[le,i],func():
				avisa("%s: %d de %d"%[MIS[le][0],int(es.mis[le].n),cuanto(le)]);marcas(m)
				if le=="nora":m.N=m.N.filter(func(g):return g.id_!=i));return
		if MIS.has(i):
			var s:=mis_lista(i)
			if i=="encarni" and es.mis.has(i) and int(es.mis[i].s)==1 and int(es.mis[i].n)<2 and int(es.mis[i].get("t",0))<=0:es.mis[i].t=180;m.toca_est()
			if i=="pepe" and(s==1 or es.mis.has(i) and int(es.mis[i].s)==1):
				es.mis[i]={s=1,n=0};m.j.escena("q_pepe_a",func():m.j.quiz(QUIZ2,func(ok:bool):
					if ok:es.mis[i].s=2;m.j.escena("q_pepe_c",func():duros_(80);marcas(m))
					else:m.j.escena("q_pepe_x",Callable())));return
			if i=="senor" and s==1 or i=="senor" and es.mis.has(i) and int(es.mis[i].s)==1:
				es.mis[i]={s=1,n=0};m.j.escena("q_senor_a",func():m.j.quiz(QUIZ,func(ok:bool):
					if ok:es.mis[i].s=2;m.j.escena("q_senor_c",func():duros_(80))
					else:m.j.escena("q_senor_x",Callable())));return
			if s==1:
				es.mis[i]={s=1,n=0};if i=="encarni":es.mis[i].t=180
				_cuenta(i);m.toca_est();m.j.escena("q_%s_a"%i,func():Snd.sfx("mision");avisa("Recado nuevo: "+MIS[i][0]);marcas(m));return
			if s==2:
				es.mis[i].s=2;if i=="piston":es.fl.moto_r=1
				m.toca_est();m.j.escena("q_%s_c"%i,func():da(MIS[i][4],h);marcas(m));return
			if es.mis.has(i) and int(es.mis[i].s)==1:m.j.escena("q_%s_b"%i,Callable());return
			if i=="senor" or i=="pepe":m.j.escena("q_%s_d"%i,Callable());return
	Net.game(["fra",i]);frase(i)
static func frase(i:String)->void:for g in M().N:if g.id_==i:g.frase()
static func _cuenta(i:String)->void: ## misiones que miran lo que ya llevas hecho
	var es:=e();if not es.mis.has(i) or int(es.mis[i].s)!=1:return
	var a:=int(es.mis[i].n)
	match MIS[i][1]:
		"par":es.mis[i].n=es.par.size()
		"zon":es.mis[i].n=es.zon.filter(func(z):return z!="mar").size()
	if int(es.mis[i].n)!=a:avisa("%s: %d de %d"%[MIS[i][0],mini(cuanto(i),int(es.mis[i].n)),cuanto(i)]);marcas(M());M().toca_est()
static func duros_(q:int)->void:M().duros(q);Snd.sfx("duro")
## =========================================================== premios
static func da(q:String,h:Heroe,callado:=false)->void:
	if q=="cana":q="cana_p"
	var m:=M();var es:=e();var id:=m.map.id;var n:="";var x:="";var ic:=q
	if q.begins_with("duros"):
		var c:=int(q.substr(5));m.duros(c*(2 if int(es.eq.anillo)==4 else 1));n="%d duros"%c;ic="billete"
	elif q=="llave":es.llaves[id]=int(es.llaves.get(id,0))+1;n="Una llave";x="Abre una puerta de esta mazmorra."
	elif q=="llavon":es.llavon[id]=1;n="El llavón";x="La puerta grande. Detrás hay alguien esperando."
	elif q=="plano":es.plano[id]=1;n="Plano de "+str(Dat.MA[id]);x="Lo ha dibujado alguien con prisa."
	elif q=="brujula":es.bruj[id]=1;n="Brújula de mazmorra";x="Marca los cofres y al que manda aquí."
	elif q=="caja":es.vmax=mini(40,int(es.vmax)+1);n="Caja de cañas";x="Media caña más de aguante.";ic="barril"
	elif q=="nervio1":es.nmax=mini(20,int(es.nmax)+2);n="Chute de nervio";x="Más nervio para los dones.";ic="nervio"
	elif q=="petmax":es.petmax=int(es.petmax)+5;es.pet=es.petmax;n="Bolsa para petardos";x="Caben cinco más.";ic="petardos"
	elif q=="mun":es.mun=mini(99,int(es.mun)+20);n="Veinte corchos";x="De champán. Alguien ha tenido una noche mejor.";ic="corcho"
	elif q=="pet":
		if not es.inv.has("petardos"):da("duros50",h);return
		es.pet=mini(int(es.petmax),int(es.pet)+5);n="Cinco petardos";ic="petardos"
	else:
		n=Dat.IT[q][0];x=Dat.IT[q][1]
		for p in[["espada","esp"],["escudo","esc"],["ropa","ropa"],["anillo","anillo"]]:
			if q.begins_with(p[0]):
				var v:=int(q.right(1))
				if es.inv.has(q):da("duros100",h);return
				if v>int(es.eq[p[1]]) or p[1]=="anillo" and int(es.eq.anillo)==0:es.eq[p[1]]=v
		es.inv[q]=int(es.inv.get(q,0))+1
		if q=="petardos":es.pet=es.petmax
		if q in["escopeta","garbancera"]:es.mun=maxi(int(es.mun),24)
		if es.obj=="" and q in["petardos","chancla","tirachinas","cana_p","farol","levante","poniente","torcida"] or q in["escopeta","garbancera","farol","chancla","petardos","tirachinas","cana_p","poniente","levante","torcida"]:es.obj=q
	if callado and int(es.pas)<=1:x="" ## al empezar, ni una ficha: a correr
	m.toca_est();Net.game(["con",ic,n,x,h.pid if h!=m.yo else Net.pid,callado]);m.j.consigue(ic,n,x,h,callado)
static func precio(k:String)->int:return TI[k][0] if TI.has(k) else(TU[k][1] if TU.has(k) else 9999)
static func compra(k:String,h:Heroe)->void:
	var es:=e();var c:=precio(k)
	if int(es.duros)<c or TU.has(k) and es.fl.has("u_"+k):return
	M().duros(-c);Snd.sfx("compra");M().j.charla.tras("tras_compra",150)
	if TU.has(k):es.fl["u_"+k]=1;da(TU[k][0],h)
	elif k=="pet":es.pet=mini(int(es.petmax),int(es.pet)+5)
	else:es.inv[k]=mini(9,int(es.inv.get(k,0))+1)
	M().toca_est()
## =========================================================== entrar y salir
static func entra(to:String,h:Heroe)->void:
	var m:=M();var es:=e()
	if LU.casas.has(to):
		var o:Dictionary=Mapa.de("casas").js.salas[to];es.vuelta=[m.map.id,LU.casas[to][0]*16+16,LU.casas[to][1]*16+30];Snd.sfx("puerta");m.va("casas",Vector2(int(o.x)*16+160,int(o.y)*16+154));return
	var c=null;for x in m.C:if x.t=="entrada" and x.d.to==to:c=x
	if c==null:return
	if c.s==0:
		avisa({y="Raíces secas. Con fuego se quitan.",g="Tapiada. Con un petardo, no."}.get(c.d.g,"Está sellada. Todavía no toca.") if abierta(to) else "Está sellada. Todavía no toca.");Snd.sfx("no");return
	es.entr[to]=[m.map.id,c.p.x,c.p.y+14];var d:Mapa=Mapa.de(to);Snd.sfx("puerta");m.va(to,Vector2(int(d.js.ini[0])*16,int(d.js.ini[1])*16+8))
static func sale(_h:Heroe,_a:String)->void:
	var m:=M();var es:=e();if m.trans:return
	if m.map.id=="casas":
		var a:Array=LU.casas[m.sala if m.sala!="" else "bar"];m.va("r",Vector2(a[0]*16+16,a[1]*16+30))
	elif m.map.id=="des":return
	elif es.entr.has(m.map.id):var a:Array=es.entr[m.map.id];m.va(a[0],Vector2(a[1],a[2]))
	else:m.va("r",cel("r","fuente_"))
static func coa(k:String)->void:
	var m:=M();if not k in e().par or not m.map.ciudad:return
	var S:Dictionary=Mapa.de("r").js.sitios;m.va("r",Vector2(S[k][0]*16+8,S[k][1]*16+24))
static func nom_coa(k:String)->String:
	var S:Dictionary=Mapa.de("r").js.sitios;var a:Array=S[k];var mm:=Mapa.de("r");var c:=""
	for r in 8:
		for d in[Vector2i(r,0),Vector2i(-r,0),Vector2i(0,r),Vector2i(0,-r)]:if c=="":c=mm.calle(int(a[0])+d.x,int(a[1])+d.y)
	return "%s (%s)"%[c if c!="" else "Parada",Dat.RN[Dat.REG[mm.re(int(a[0]),int(a[1]))]]]
## =========================================================== cada tick
static func tick(m:Mundo)->void:
	var es:=m.est;var id:=m.map.id
	if id=="des":m.j.des_tick();return
	if m.map.ciudad:_pasean(m);Barrio.tick(m)
	if int(es.pas)<4 and not m.quieto():Arranque.mira(m)
	if m.n%15!=0 or m.quieto() or m.yo.caido():return
	if m.map.ciudad:
		for c in m.C:
			if c.t=="parada" and c.p.distance_to(m.yo.p)<60. and not c.d.k in es.par:m.pide(["parada",c.d.k]);m.hud.aviso("Parada del COA apuntada: "+nom_coa(c.d.k));Snd.sfx("mision")
	if not m.manda():return
	var p:=paso();var H2:=m.jugs().map(func(h):return h.p)
	if m.ots.size()>0 and m.map.ciudad:gemelas(m)
	match p[4]:
		"intro":if id=="casas":cumple()
		"calle":if id=="r":cumple()
		"zona":
			if int(es.pas)==2 and id=="r" and not es.fl.has("jam") and Arranque.lad(m)==null and m.n>90 and m.yo.p.distance_to(Arranque.ruta()[0])<300.:Arranque.suelta(m)
			if id==p[2]:
				for q in H2:
					if int(es.pas)==2:
						var la_:=Arranque.lad(m);if la_ and q.distance_to(cel("r","fuente_"))<210. and la_.p.distance_to(q)>260.:Arranque.ataja(la_)
						if la_ and m.n-Arranque.nac<5400:continue
					if q.distance_to(cel(p[2],p[3]))<float(p[5]) and m.arena.is_empty():cumple();break
		"maz":if id==p[5]:cumple()
		"lucha":
			var la_:=Arranque.lad(m);if la_:m.E.erase(la_.id);Net.game(["mue",la_.id,1]);es.fl.jam=1
			if es.fl.has("camar"):
				if es.fl.has("camar2"):cumple()
				elif id=="r" and m.jefe==null and m.arena.is_empty() and not m.trans and m.yo.p.distance_to(cel("r","fuente_"))<300. and m.yo.est==Heroe.LIB and not m.j.dlg.act:
					var q:=cel("r","fuente_");m.arena=[q,150.];Net.game(["are",q.x,q.y,150.]);Arranque.gri=0
					for h in m.jugs():if h.p.distance_to(q)>130.:h.p=q+Vector2(0,40)
					var sal:=func():
						es.fl.camar1=1;for h in m.jugs():h.nv=h.nmax()
						var b:=m._pon_jefe("camarero",q+Vector2(0,-46),"");b.cen=q
					if es.fl.has("camar1"):sal.call()
					else:m.j.escena("camarero1",sal)
			elif not m.E.values().any(func(b):return b.mision=="sombras") and id=="r" and m.n>60:_premia(["sombras"],int(es.pas)-1) if m.yo.p.distance_to(cel("r","fuente_"))<260 else null
		"jefe":
			if p[5]=="umbral" and id=="d8" and m.sala=="H" and m.jefe==null and not m.trans and m.n%60==0:var o:Dictionary=m.map.js.salas["H"];m._pon_jefe("umbral",Vector2(int(o.x)*16+160,int(o.y)*16+104),"H")
		"guard":
			if id=="r" and m.jefe==null and m.arena.is_empty():
				for g in GU:
					if es.fl.has("g_"+g):continue
					var a:Array=LU.are[g];var q:=Vector2(a[0]*16+8,a[1]*16+8)
					for w in H2:
						if w.distance_to(q)<52. and m.arena.is_empty():
							m.arena=[q,112.];Net.game(["are",q.x,q.y,112.])
							for h in m.jugs():if h.p.distance_to(q)>96.:h.p=q+Vector2(0,40)
							Net.game(["tel",q.x,q.y+40]);m.j.escena("g_"+g,func():var b:=m._pon_jefe(g,q+Vector2(0,-40),"");b.cen=q)
	if int(es.pmej)>0 and m.n%45==0 and m.jefe==null and m.arena.is_empty() and m.yo.est==Heroe.LIB and m.cerca(m.yo.p,170.)==null and m.j.menu.pag=="" and G.bot==null and not m.yo.pat:
		if opc_mej().is_empty():es.pmej=0
		else:m.j.menu.abre("mejora")
	if m.n%60==0:
		for i in["taxista","chavala"]:_cuenta(i)
		if es.mis.has("samuel") and int(es.mis.samuel.s)==1 and id=="r":
			for i in LU.piez.size():
				var a:Array=LU.piez[i];var q:=Vector2(a[0]*16+8,a[1]*16+10)
				for w in H2:if w.distance_to(q)<20. and not es.fl.has("z%d"%i):es.fl["z%d"%i]=1;es.mis.samuel.n=int(es.mis.samuel.n)+1;Snd.sfx("secreto");avisa("Trozo de azulejo: %d de 6"%es.mis.samuel.n);m.toca_est();marcas(m)
		if id in["s1","s2","s3","s4"] and not es.fl.has("se_"+id):es.fl["se_"+id]=1;m.j.charla.pon("secreto",true);m.hud.zona(Dat.MA[id],false);Snd.sfx("secreto")
		var h:String=es.hero;var f:=1 if es.cap>=3 and not es.fl.has("p1") else(2 if es.cap>=6 and not es.fl.has("p2") else(3 if es.fl.has("fin") and not es.fl.has("p3") else 0))
		if f>0 and m.map.ciudad and m.jefe==null and m.arena.is_empty() and m.cerca(m.yo.p,150.)==null and p[4]!="zona" and randf()<.12:
			es.fl["p%d"%f]=1;m.j.escena("p_%s%d"%[h,f],func():da(["","caja","nervio1","duros200"][f],m.yo))
		if es.fl.has("fin") and not es.fl.has("desp") and id=="r":es.fl.desp=1;m.j.escena("despues",Callable())
static func gemelas(m:Mundo)->void: ## puzles de dos: solo los mueve quien manda
	if m.arena.size()>0 or m.jefe:return
	for g in PAR:
		var a:Array=PAR[g];if a[0]!=m.map.id or m.est.fl.has(g):continue
		var A:=Vector2(a[1]*16+8,a[2]*16+10);var B:=A+Vector2(112,0);var cen:=(A+B)*.5
		if m.jugs().filter(func(h):return h.p.distance_to(cen)<(190. if m.gem.get("g","")!=g else 280.)).size()<2:
			if m.gem.get("g","")==g:_gem_fin(m)
			continue
		if m.gem.get("g","")!=g:m.gem={g=g,k=0,ol=0};avisa("Losas gemelas: una para cada uno, a la vez." if a[3]=="dos" else "Uno que no se mueva de la losa. El otro, a repartir.")
		var P:=[false,false]
		for i in 2:
			for h in m.jugs():if not h.caido() and h.p.distance_to([A,B][i])<13.:P[i]=true
			var c:Cosa=m.CK.get("%d,%dgemela"%[a[1]+i*7,a[2]])
			if c and c.s!=int(P[i]):c.s=int(P[i]);Net.game(["cos",c.clave+c.t,c.s,c.c.x,c.c.y,0]);Snd.sfx("clic" if P[i] else "no",-6.)
		if a[3]=="dos":
			if P[0] and P[1]:m.gem.k+=1
			else:m.gem.k=0
			if m.gem.k==60:_gem_ya(m,g)
		else:
			var q:=0
			for b in m.E.values(): ## los de la losa no se van de paseo: ni huyendo ni de un empujon
				if b.mision!="gemela":continue
				q+=1;var d_:Vector2=b.p-cen
				if d_.length()>125.:
					var w_:Vector2=cen+d_.limit_length(122.)
					if b.tej<=0. and b.cabe(w_,Ent.AND):b.p=w_
					elif m.n%120==0:b.p=m.cine._libre(cen+d_.limit_length(60.));b.tej=0.
			if not P[0] and not P[1]:
				if m.gem.ol>0:m.gem.f=int(m.gem.get("f",0))+1
				if int(m.gem.get("f",0))>90:avisa("La losa se ha apagado. Otra vez.");_gem_fin(m)
			else:
				m.gem.f=0
				if q==0:
					if m.gem.ol==3:_gem_ya(m,g)
					else:
						m.gem.ol+=1;var L:Array=[["cangrejo","rata"],["medusa","recibo","rata"],["patinete","murcielago","rata","rata"]][m.gem.ol-1]
						for i in L.size():var b:=m.cria(L[i],cen+Vector2.from_angle(i*TAU/L.size()+.4)*Vector2(64,40));b.mision="gemela"
static func _gem_fin(m:Mundo)->void:
	for b in m.E.values():if b.mision=="gemela":m.E.erase(b.id);Net.game(["mue",b.id,1])
	m.gem={}
static func _gem_ya(m:Mundo,g:String)->void:
	m.est.fl[g]=1;m.gem={};m.toca_est();avisa("¡Las gemelas se abren! Eso solo se hace entre dos.")
	for i in 2:var c:Cosa=m.CK.get("%d,%dgemela"%[PAR[g][1]+i*7,PAR[g][2]]);if c:c.s=1;Net.game(["cos",c.clave+c.t,1,c.c.x,c.c.y,0])
	Snd.sfx("secreto");da(PAR[g][4],m.yo)
static func _pasean(m:Mundo)->void: ## gente de paso, solo en este movil
	if m.map.id!="r" or m.n%(14 if m.n>40 else 2)!=0:return
	m.N=m.N.filter(func(g):return g.fijo or g.p.distance_to(m.yo.p)<520.)
	var L:=m.N.filter(func(g):return not g.fijo);if L.size()>=Barrio.aforo(m) or m.arena.size()>0 or es_noche1(m):return
	var a:=randf()*TAU;var le_:=1. if m.n>40 else randf_range(.35,1.) ## al llegar, la calle ya tiene gente
	var q:=m.yo.p+m.vis.a_mundo(Vector2(cos(a)*(m.vista().x*.56+24),sin(a)*(m.vista().y*.56+34))*le_);var c:=Mapa.ce(q)
	if m.map.c(c.x,c.y)==0 and m.map.te(c.x,c.y)in[6,7,14,17,18,2] and m.pasa(c.x,c.y,1,m.yo) :
		var g:=Gente.new("",["chaval","chavala","senor","enfermera","yamina","abdel","vijay","samuel","raquel","taxista"][randi()%10],Mapa.px(c),false);g.habla="x";m.N.append(g)
static func es_noche1(m:Mundo)->bool:return m.est.fl.has("tormenta")
## =========================================================== flecha del objetivo
static func flecha(m:Mundo,e:Lapiz)->void:
	if m.quieto() or not m.map.ciudad:return
	for i in LU.piez.size():
		if m.map.id=="r" and m.est.mis.has("samuel") and int(m.est.mis.samuel.s)==1 and not m.est.fl.has("z%d"%i):var a:Array=LU.piez[i];var q0:=Vector2(a[0]*16+8,a[1]*16+8);if q0.distance_to(m.yo.p)<500.:e.obj("i_pieza",q0,10.+sin(m.n*.1)*2.,m.n*.05);e.halo(q0,10.,26.,Color(1,.85,.4,.5))
	if m.arena.size()>0:return
	var t:=meta();if t.is_empty() or t[1]==null:return
	var q:Vector2=t[1];var d:Vector2=q-m.yo.p;var co:=Color("f8d048") if t[0]==m.map.id else Color("60f0d8")
	if t[0]==m.map.id and d.length()<120.:e.obj("o_flecha",q,40.+sin(m.n*.12)*3.,m.n*.06,Color.WHITE,1.3);e.aro(q,1.,10.+3.*sin(m.n*.08),1.6,Color(co,.7),true);return
	var u:=d.normalized();var n_:=u.orthogonal();var o:=m.yo.p+u*(32.+sin(m.n*.1)*2.);var z:=1.2;var N_:=Color(.05,.02,.10,.7)
	e.tri(Lapiz.v3(o+u*11.,z),Lapiz.v3(o-u*7.+n_*9.,z),Lapiz.v3(o-u*3.,z),N_,N_,N_);e.tri(Lapiz.v3(o+u*11.,z),Lapiz.v3(o-u*3.,z),Lapiz.v3(o-u*7.-n_*9.,z),N_,N_,N_);z=1.8
	e.tri(Lapiz.v3(o+u*8.5,z),Lapiz.v3(o-u*4.8+n_*6.4,z),Lapiz.v3(o-u*1.8,z),co,co,co);e.tri(Lapiz.v3(o+u*8.5,z),Lapiz.v3(o-u*1.8,z),Lapiz.v3(o-u*4.8-n_*6.4,z),co,co.darkened(.2),co.darkened(.2))
