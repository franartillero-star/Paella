class_name Mas extends Node
## La 6.0: mejoras a elegir, reto del dia, album de cromos, ropa y motos, e informe de prueba. Las paginas las pinta aqui; los botones son los del Menu
var j:Node
## ------------------------------------------------------------------ mejoras
func p_mejora(m:Menu)->void:
	var M:Mundo=j.m;var L:=Guion.opc_mej();m.fondo(.80);var V:=m.size;var k:=1.-pow(1.-minf(1.,m.n/16.),3.)
	if L.is_empty():m.cierra();return
	T.h(m,"HABÉIS APRENDIDO ALGO",Vector2(V.x*.5,20),T.ORO,0,13.);T.s(m,"Quedaos con una. Las otras ya volverán.",Vector2(V.x*.5,33),T.CRE,0)
	var w:=minf(132.,(V.x-24.)/3.)
	for i in L.size():
		var d:Array=Dat.MEJ[L[i]];var co:Color=Dat.H[d[0]].col if d[0]!="" else Color("c04890");var x:=V.x*.5+(i-(L.size()-1)*.5)*w;var on:bool=m.sel=="c"+L[i];var r:=Rect2(x-w*.5+3,42+(1.-k)*(30.+i*26.)-(3. if on else 0.),w-6,V.y-54)
		T.marco(m,r,co.darkened(.50 if on else .66),T.ORO if on else Color("8a90a8"));m.W.append(["c"+L[i],r,_mejora.bind(L[i]),m.n>14])
		if d[0]!="":m.muneco(d[0],Vector2(x,r.position.y+62),"vic" if on else "idl",1.02)
		else:for q in 5:T.disco(m,Dat.HE[q],Vector2(x+(q-2)*w*.16,r.position.y+36+absf(q-2)*3.),w*.10,Dat.H[Dat.HE[q]].col)
		T.s(m,Dat.H[d[0]].n if d[0]!="" else "LOS CINCO",Vector2(x,r.position.y+73),co.lightened(.45),0);T.s(m,d[1],Vector2(x,r.position.y+86),T.ORO,0);T.ml(m,d[2],Vector2(x,r.position.y+99),w-20,T.CRE,0)
	if m.sel=="":m.sel="c"+L[0]
func _mejora(k:String)->void:
	j.m.pide(["mejora",k]);Snd.sfx("consigue" if Snd.st("consigue") else "secreto");j.m.hud.aviso("Aprendido: %s."%Dat.MEJ[k][1]);j.menu.cierra();if Dat.MEJ[k][0]!="":Snd.grito(Dat.MEJ[k][0],"vic")
