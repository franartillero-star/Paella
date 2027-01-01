class_name Charla extends Node
## Los cinco hablan solos: elige la frase segun el barrio, la hora, el tiempo, la fiesta que toque, lo que acaba de pasar y lo que ya se ha dicho
var M:Mundo;var cola:=[];var act=null;var k:=0;var cal:=700;var ult:={};var ot:="";var pen:="";var pent:=0
static var dic:={} ## lo ya dicho, por temas: se guarda en el movil para no repetirse de un dia para otro
func _init(m:Mundo)->void:
	M=m
	if dic.is_empty():var g=G.lee("dichas");if g is Dictionary:dic=g
func grupo()->Array:return M.est.grupo
func _vale(ev:String,i:int)->bool:
	for q in Guion.TX.cha[ev][i].q:if not q in grupo() and q in Dat.HE:return false
	return true
func nuevas(ev:String)->Array: ## las que se pueden decir y todavia no se han dicho
	var L:Array=Guion.TX.cha.get(ev,[]);var D:Array=dic.get(ev,[]);var P:=[]
	for i in L.size():if _vale(ev,i) and not D.has(i) and not D.has(float(i)):P.append(i)
	return P
const ESP:={mata=2400,dolor=1500,caida=700,puzle=300,anda=1500,pesa=900,secos=2500,fuego=900,moto=5000,escopeta=9000,sigilo=5200,horda=6000,tras_bano=9000,tras_compra=3000,tras_moto=5000}
func pon(ev:String,ya:=false)->void: ## pide una charla de un tipo
	if act!=null or M.quieto() or not Guion.TX.cha.has(ev):return
	if not ya and M.n-int(ult.get(ev,-99999))<int(ESP.get(ev,1200)):return
	var P:=nuevas(ev)
	if P.is_empty(): ## se han dicho todas: a empezar, menos las ultimas
		var D:Array=dic.get(ev,[]);dic[ev]=D.slice(maxi(1,D.size()*2/3)) if D.size()>2 else [];P=nuevas(ev)
		if P.is_empty():return
	## mejor si habla el que llevas o le hablan a el
	var mias:=P.filter(func(i):return M.yo.h in Guion.TX.cha[ev][i].q);if mias.size()>0 and randf()<.6:P=mias
	var e:int=P[randi()%P.size()];_apunta(ev,e);_empieza(Guion.TX.cha[ev][e].l.duplicate())
	if M.manda():Net.game(["cha",ev,e])
func _apunta(ev:String,e:int)->void:
	if not dic.has(ev):dic[ev]=[]
	dic[ev].append(e);ult[ev]=M.n;sin_g+=1
	if sin_g>=6 and G.bot==null:sin_g=0;G.guarda("dichas",dic)
var sin_g:=0
func dice(ev:String,e:int)->void:if Guion.TX.cha.has(ev) and e<Guion.TX.cha[ev].size() and act==null:_apunta(ev,e);_empieza(Guion.TX.cha[ev][e].l.duplicate())
func _empieza(L:Array)->void:cola=L;_sig()
func _sig()->void:
	if cola.is_empty():act=null;cal=int(randf_range(1000,1900));return
	act=cola.pop_front();k=0;act=[act[0],act[1],act[2],maxi(110,int(act[2].length()*3.6)+40)];Snd.dice(act[0],act[2])
func jefe(t:String)->void:act=null;cola=[];pon("j_"+t,true)
func calla()->void:act=null;cola=[]
func tras(ev:String,t:=90)->void: ## ha pasado algo que merece un comentario: lo haran en cuanto haya calma
	if Guion.TX.cha.has(ev) and M.n-int(ult.get(ev,-99999))>int(ESP.get(ev,600)):pen=ev;pent=t
func nota(ev:String,h:Heroe)->void:
	if not M.manda() and ev in["mata"]:return
	if ev=="dolor" and randf()<.3 or ev=="caida" and randf()<.7 or ev=="mata" and randf()<.03:pon(ev)
func _rato()->String: ## que momento del dia es
	var h:=float(M.est.hora)
	if h<6.:return "madrugada"
	if h<11.5:return "manana"
	if h<15.5:return "mediodia"
	if h<20.:return "tarde"
	return "noche"
func temas()->Array: ## de que se puede hablar aqui y ahora, con lo que pesa cada cosa
	var L:=[["anda",2.]];var c:=int(M.est.cap)
	if c>=8:L.append(["anda2",1.])
	if c>=2 and c<9:L.append(["mohamed",.8])
	if M.map.id=="a":L.append(["alterada",3.])
	elif M.map.ciudad:
		if M.est.fl.has("tormenta") or M.lluv>.3:L.append(["lluvia",2.])
		elif M.levante>.4:L.append(["levante",3.])
		L.append([_rato(),1.6]);if Guion.TX.cha.has(M.zona_n):L.append([M.zona_n,3.])
		if Fiesta.hoy!="":L.append(["f_"+Fiesta.hoy,2.6])
	elif M.map.id=="casas" and Guion.TX.cha.has("l_"+M.sala):L.append(["l_"+M.sala,2.])
	L.append(["secos",1.]);return L
func _physics_process(_d:float)->void:
	if M.map==null or M.yo==null or M.j.pausado():return
	if act!=null:
		if M.quieto():calla();return
		k+=1;if k>act[3]:_sig()
		return
	if not M.manda() or M.quieto() or M.est.grupo.size()<2:return
	var paz:=M.jefe==null and M.cerca(M.yo.p,110.)==null
	if pen!="":
		pent-=1
		if pent<=0 and paz:var e:=pen;pen="";pon(e,true);return
		if pent<-900:pen=""
	cal-=1
	if cal<=0 and paz:
		cal=600;var L:=temas();var T_:=0.;var me:="anda"
		for x in L: ## lo que ya se ha dicho pesa casi nada hasta que le toque otra vez
			var q:=nuevas(x[0]).size();x[1]*=.06 if q==0 else clampf(q/4.,.35,1.)
			if x[0]==ot:x[1]*=.4
			T_+=x[1]
		var r:=randf()*T_
		for x in L:
			r-=x[1];if r<=0.:me=x[0];break
		ot=me;pon(me,true)
