class_name Charla extends Node
## Los cinco hablan solos: elige la frase segun lo que pasa, quien va delante y lo que ya se ha dicho
var M:Mundo;var cola:=[];var act=null;var k:=0;var cal:=700;var hechas:={};var ult:={};var ot:=""
func _init(m:Mundo)->void:M=m
func grupo()->Array:return M.est.grupo
func pon(ev:String,ya:=false)->void: ## pide una charla de un tipo
	if act!=null or M.quieto() or not Guion.TX.cha.has(ev):return
	if not ya and M.n-int(ult.get(ev,-99999))<{mata=2400,dolor=1500,caida=700,puzle=300,anda=1500,pesa=900,secos=2500,fuego=900,moto=5000,escopeta=9000,sigilo=5200,horda=6000}.get(ev,1200):return
	var L:Array=Guion.TX.cha[ev];var P:=[]
	for i in L.size():
		var ok:=true
		for q in L[i].q:if not q in grupo() and q!="karim":ok=false
		if ok:P.append(i)
	if P.is_empty():return
	var nuevas:=P.filter(func(i):return not hechas.has("%s%d"%[ev,i]))
	if nuevas.is_empty():
		for i in P:hechas.erase("%s%d"%[ev,i])
		nuevas=P
	## mejor si habla el que llevas o le hablan a el
	var mias:=nuevas.filter(func(i):return M.yo.h in L[i].q);if mias.size()>0 and randf()<.75:nuevas=mias
	var e:int=nuevas[randi()%nuevas.size()];hechas["%s%d"%[ev,e]]=1;ult[ev]=M.n;_empieza(L[e].l.duplicate())
	if M.manda():Net.game(["cha",ev,e])
func dice(ev:String,e:int)->void:if Guion.TX.cha.has(ev) and e<Guion.TX.cha[ev].size() and act==null:_empieza(Guion.TX.cha[ev][e].l.duplicate())
func _empieza(L:Array)->void:cola=L;_sig()
func _sig()->void:
	if cola.is_empty():act=null;cal=int(randf_range(900,1700));return
	act=cola.pop_front();k=0;act=[act[0],act[1],act[2],maxi(110,int(act[2].length()*3.6)+40)];Snd.dice(act[0],act[2])
func jefe(t:String)->void:act=null;cola=[];pon("j_"+t,true)
func calla()->void:act=null;cola=[]
func nota(ev:String,h:Heroe)->void:
	if not M.manda() and ev in["mata"]:return
	if ev=="dolor" and randf()<.3 or ev=="caida" and randf()<.7 or ev=="mata" and randf()<.03:pon(ev)
func _physics_process(_d:float)->void:
	if M.map==null or M.yo==null or M.j.pausado():return
	if act!=null:
		if M.quieto():calla();return
		k+=1;if k>act[3]:_sig()
		return
	if not M.manda() or M.quieto() or M.est.grupo.size()<2:return
	cal-=1
	if cal<=0 and M.jefe==null and M.cerca(M.yo.p,110.)==null:
		cal=600;var L:=["anda","anda"]
		if int(M.est.cap)>=8:L.append("anda2")
		if M.est.cap>=2 and M.est.cap<9:L.append("mohamed")
		if M.map.id=="a":L.append("alterada")
		elif M.map.ciudad:
			if M.est.fl.has("tormenta"):L.append("lluvia")
			elif M.noche():L.append("noche")
			if Guion.TX.cha.has(M.zona_n):L.append(M.zona_n)
		L.append("secos");pon(L[randi()%L.size()],true)
