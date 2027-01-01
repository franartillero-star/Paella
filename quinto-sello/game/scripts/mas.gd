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
		if d[0]!="":m.muneco(d[0],Vector2(x,r.position.y+56),"vic" if on else "idl",.94)
		else:for q in 5:T.disco(m,Dat.HE[q],Vector2(x+(q-2)*w*.16,r.position.y+36+absf(q-2)*3.),w*.10,Dat.H[Dat.HE[q]].col)
		T.s(m,Dat.H[d[0]].n if d[0]!="" else "LOS CINCO",Vector2(x,r.position.y+67),co.lightened(.45),0);T.s(m,d[1],Vector2(x,r.position.y+79),T.ORO,0);T.ml(m,d[2],Vector2(x,r.position.y+91),w-20,T.CRE,0)
	if m.sel=="":m.sel="c"+L[0]
func _mejora(k:String)->void:
	j.m.pide(["mejora",k]);Snd.sfx("consigue" if Snd.st("consigue") else "secreto");j.m.hud.aviso("Aprendido: %s."%Dat.MEJ[k][1]);j.menu.cierra();if Dat.MEJ[k][0]!="":Snd.grito(Dat.MEJ[k][0],"vic")
## ------------------------------------------------------------------ cada paso
var fo:Fotos=null;var n:=0;var cola:=0;var nue:=0
func _physics_process(_d:float)->void:
	if j==null or j.m==null or j.m.map==null or not j.jugando:return
	n+=1;var m:Mundo=j.m
	if fo and j.menu.pag=="foto":fo.paso()
	if n%60==0 and not j.pausado():Informe.seg(m)
	if n%90==45 and m.yo and G.arg.get("robot","")!="historia":_album(m)
	_reto_paso(m)
func _album(m:Mundo)->void: ## cromos y premios, sin molestar en mitad de una pelea
	nue+=Album.repasa(m).size()
	if j.ocupado() or m.jefe!=null or m.arena.size()>0 or m.cerca(m.yo.p,150.)!=null or int(m.est.pas)<4 or not j.des.is_empty() or j.hud.con.size()>0:return
	if nue>0:
		var c:=Album.cuantos();j.hud.aviso("%s. Álbum: %d de %d."%["Cromo nuevo" if nue==1 else "%d cromos nuevos"%nue,c.x,c.y]);nue=0;return
	var k:=Album.premios(m)
	if k!="":j.hud.consigue("ropa3" if k.begins_with("ropa") else "patinete",Album.nombre(k),"Os espera en Pausa, MÁS, Armario.");Snd.sfx("tesoro")
## ------------------------------------------------------------------ pestana MAS de la mochila
const ENT:=[["foto","MODO FOTO","Parad el mundo, colocaos y mandadla por WhatsApp.","foto"],["reto","RETO DEL DÍA","Uno distinto cada día, en la azotea.","anillo5"],["album","ÁLBUM DE CROMOS","Sitios, vecinos, bichos, jefes y vosotros.","carta"],["ropa","ARMARIO Y GARAJE","La ropa de los cinco y la Vespino.","ropa3"],["sabe","LO APRENDIDO","Las mejoras que lleváis encima.","espada2"],["informe","INFORME DE PRUEBA","Dónde os atascáis y si va a tirones.","sello3"]]
func tab(m:Menu)->void:
	var V:=m.size;var w:=(V.x-20.)*.5;var c:=Album.cuantos() if not Album.d.is_empty() else Vector2i(0,1)
	for i in 6:
		var e:Array=ENT[i];var r:=Rect2(7+(i%2)*(w+6),25+(i/2)*48,w,43);var on:bool=m.sel=="e_"+e[0];m.W.append(["e_"+e[0],r,_entra.bind(e[0]),true])
		T.caja(m,r,Color("3c4a6c") if on else Color("27304a"),T.ORO if on else Color(.5,.45,.66,.5),5.,2.);T.brillo(m,r.grow(-1.5),.10);T.ico(m,e[3],r.position+Vector2(21,21),30.);T.s(m,e[1],r.position+Vector2(42,15),T.ORO);T.ml(m,e[2],r.position+Vector2(42,26),w-48,T.CRE)
		var x:="%d/%d"%[c.x,c.y] if e[0]=="album" else("%d sobres"%Album.d.sob if false else "");if x!="":T.s(m,x,Vector2(r.end.x-6,r.position.y+15),T.TUR,1)
	if Album.d.get("sob",0)>0:var q:=Vector2(7+35,25+48+33);m.draw_circle(q,7.,Color("d83848"));T.s(m,str(Album.d.sob),q+Vector2(0,4),Color.WHITE,0)
	if m.sel=="":m.sel="e_foto"
func _entra(k:String)->void:
	if k=="foto":
		if j.m.cine.on or not j.des.is_empty():Snd.sfx("no");return
		fo=Fotos.new();j.menu.abre("foto");fo.abre(j);return
	j.menu.abre(k)
func vuelve()->void: ## de una de estas paginas, a la pestana MAS (o al principio si no se esta jugando)
	if fo:fo.cierra();fo=null
	if j.jugando:j.menu.abre("mochila");j.menu.pest=5
	else:j.menu.abre("principal")
## ------------------------------------------------------------------ album
var al_p:=0;var al_s:="";var so_:=[];var so_n:=0
func p_album(m:Menu)->void:
	Album.ini();var V:=m.size;m.fondo(.94);var c:=Album.cuantos();var w:=(V.x-112.)/5.
	var L:=Album.todos().filter(func(t):return t[1]==al_p);var an:=V.x-118.;var nx:=9 if al_p!=0 else 7;var cw:=an/nx;var ch:=cw*(1.16 if al_p!=0 else .86);var y0:=42.;m.scm=maxf(0.,ceilf(float(L.size())/nx)*ch-(V.y-y0-4))
	if al_s=="" or Album.de(al_s)[1]!=al_p:al_s=L[0][0]
	for i in L.size():
		var y:=y0+(i/nx)*ch-m.scr;var r:=Rect2(5+(i%nx)*cw,y,cw-3,ch-3)
		if y<y0-ch or y>V.y:continue
		var id:String=L[i][0];Album.cromo(m,id,r,Album.tiene(id),m.sel=="c_"+id);if y>y0-4. and r.end.y<V.y+6.:m.W.append(["c_"+id,r,func():al_s=id,true])
		if int(Album.d.c.get(id,0))>1:T.s(m,"×%d"%int(Album.d.c[id]),Vector2(r.end.x-1,r.position.y+7),T.ORO,1)
	m.draw_rect(Rect2(0,0,V.x,41),Color(.050,.064,.100));m.titulo("ÁLBUM DE MELILLA");T.s(m,"%d de %d"%[c.x,c.y],Vector2(V.x-8,13),T.TUR,1)
	for i in 5:
		var r:=Rect2(4+i*w,23,w-3,14);var q:=Album.cuantos(i);m.W.append(["t%d"%i,r,func():al_p=i;al_s="";m.scr=0.,true]);T.caja(m,r,Color("5f7099") if i==al_p else Color("232b40"),T.ORO if m.sel=="t%d"%i else Color(1,1,1,.12),3.,0.);T.s(m,Album.PAG[i],Vector2(r.get_center().x,r.position.y+10.5),T.ORO if i==al_p else T.GRI,0);m.draw_rect(Rect2(r.position.x+3,r.end.y-1.8,(r.size.x-6)*q.x/maxf(1.,q.y),1.2),T.TUR)
	if m.sel.begins_with("c_"):al_s=m.sel.substr(2)
	var X:=V.x-108.;T.marco(m,Rect2(X,23,104,V.y-27),Color("20283c"));var t:=Album.de(al_s);var hay:=Album.tiene(al_s);var R:=Rect2(X+26,28,52,60) if al_p!=0 else Rect2(X+17,29,70,56)
	Album.cromo(m,al_s,R,hay);var z:=T.ml(m,t[2] if hay else "¿Quién será?" if al_p!=0 else "Por descubrir",Vector2(X+52,98),98,T.ORO,0,false,10);T.ml(m,t[3] if hay or al_p!=0 else "Paseando se encuentra.",Vector2(X+52,98+z),98,T.CRE,0,false,10)
	m.b("sob",Rect2(X+5,V.y-41,94,16),"SOBRES: %d"%Album.d.sob,_sobre,Album.d.sob>0,Color("7c4020"));m.b("cam",Rect2(X+5,V.y-23,94,15),"4 REPES POR 1 (%d)"%Album.repes(),func():var i:=Album.cambia();if i!="":al_p=Album.de(i)[1];al_s=i;Snd.sfx("tesoro"),Album.repes()>=4,Color("2c6048"))
	if m.sel=="":m.sel="sob" if Album.d.sob>0 else "t0"
	if so_.size()>0:_pinta_sobre(m)
func _sobre()->void:so_=Album.sobre();so_n=0;Snd.sfx("abre");j.menu.sel="ya"
func _pinta_sobre(m:Menu)->void: ## tres cromos que se dan la vuelta uno detras de otro
	so_n+=1;var V:=m.size;m.W=[];m.draw_rect(Rect2(Vector2.ZERO,V),Color(.02,.03,.06,.82));T.h(m,"¡SOBRE!",Vector2(V.x*.5,24),T.ORO,0,14.)
	for i in so_.size():
		var k:=clampf((so_n-14.-i*22.)/16.,0.,1.);var s:=absf(cos(k*PI));var w:=78.;var h:=92. if Album.de(so_[i][0])[1]!=0 else 74.;var q:=Vector2(V.x*.5+(i-1)*94.,84.);var r:=Rect2(q.x-w*.5*maxf(.03,s),q.y-h*.5,w*maxf(.03,s),h)
		if k<.5:
			T.caja(m,r,Color("7c2c3c"),T.ORO,4.,2.);if s>.5:T.ico(m,"sello5",q,30.)
		else:
			Album.cromo(m,so_[i][0],r,true,so_[i][1])
			if k>=1.:T.s(m,"¡NUEVO!" if so_[i][1] else "Repe",Vector2(q.x,q.y-h*.5-4),T.TUR if so_[i][1] else T.GRI,0);T.ml(m,Album.de(so_[i][0])[2],Vector2(q.x,142),92,T.CRE,0)
		if so_n==22+i*22:Snd.sfx("tesoro" if so_[i][1] else "tac",-4.)
	m.b("ya",Rect2(V.x*.5-45,V.y-20,90,16),"ABRIR OTRO" if Album.d.sob>0 else "AL ÁLBUM",func():if so_n<70:return
	elif Album.d.sob>0:_sobre()
	else:al_p=Album.de(so_[0][0])[1];al_s=so_[0][0];so_=[],true,Color("7c4020"))
## ------------------------------------------------------------------ armario y garaje
var ar_h:="";var ar_t:=0
func p_ropa(m:Menu)->void:
	Album.ini();var V:=m.size;m.fondo(.94);m.titulo("ARMARIO Y GARAJE");var M:Mundo=j.m;var e:Dictionary=M.est;if ar_h=="":ar_h=M.yo.h
	for i in 5:
		var h:String=Dat.HE[i];var r:=Rect2(6+i*47,24,44,66);m.W.append(["h"+h,r,func():ar_h=h;ar_t=0,true]);T.marco(m,r,Dat.H[h].col.darkened(.35 if ar_h==h and ar_t==0 else .66),T.ORO if ar_h==h and ar_t==0 or m.sel=="h"+h else Color("717b95"));m.muneco(h,Vector2(r.get_center().x,r.end.y-6),"vic" if m.sel=="h"+h else "idl",.92)
	var g:=Rect2(244,24,V.x-250,66);m.W.append(["moto",g,func():ar_t=1,true]);T.marco(m,g,Color("3a4a66") if ar_t==1 else Color("232b40"),T.ORO if ar_t==1 or m.sel=="moto" else Color("717b95"));_moto(m,int(float(e.mot) if str(e.mot)!="" else 0.),Rect2(g.position+Vector2(4,-1),g.size-Vector2(8,9)));T.s(m,"LA VESPINO",Vector2(g.get_center().x,g.end.y-5),T.CRE,0)
	var t:=ar_t;var N:Array=Album.ROP if t==0 else Album.MOT;var k0:="ropa" if t==0 else "mot";var pu:=int(e.rop.get(ar_h,0)) if t==0 else int(float(e.mot) if str(e.mot)!="" else 0.);T.s(m,("Hoy %s va…"%str(Dat.H[ar_h].n).capitalize()) if t==0 else "La Vespino, de color…",Vector2(8,103),T.ORO)
	var w:=(V.x-12.)/3.
	for i in N.size():
		var k:="%s%d"%[k0,i];var hay:=Album.hay(k);var r:=Rect2(6+(i%3)*w,107+(i/3)*36,w-4,34);m.W.append(["x%d"%i,r,_ponte.bind(t,i,hay),true]);var on:=pu==i
		T.caja(m,r,Color("2c6048") if on else(Color("2f3a56") if hay else Color("1b2131")),T.ORO if m.sel=="x%d"%i else Color(1,1,1,.14),4.,1.);T.s(m,N[i],r.position+Vector2(7,12),T.ORO if hay else T.GRI)
		if hay:T.s(m,"Puesta" if on else "Ponérsela" if t==0 else "Elegir",r.position+Vector2(7,24),T.CRE,-1,false)
		else:var q:=mini(Album.lleva(k,M),Album.hace(k));m.draw_rect(Rect2(r.position.x+7,r.end.y-3.5,(r.size.x-14),1.6),Color(1,1,1,.12));m.draw_rect(Rect2(r.position.x+7,r.end.y-3.5,(r.size.x-14)*q/maxf(1.,Album.hace(k)),1.6),T.TUR);T.s(m,"%d/%d"%[q,Album.hace(k)],Vector2(r.end.x-6,r.position.y+12),T.TUR,1);T.ml(m,Album.PRE[k][1],r.position+Vector2(7,21),w-16,T.GRI,-1,false,9)
	if m.sel=="":m.sel="h"+ar_h
func _ponte(t:int,i:int,hay:bool)->void:
	if not hay:Snd.sfx("no",-6.);return
	j.m.pide(["rop",ar_h,i] if t==0 else ["mot",i]);Snd.sfx("mision");if t==0:Snd.grito(ar_h,"ris" if i>0 else "sal")
func _moto(m:Menu,i:int,r:Rect2)->void:
	if Album.TX==null and ResourceLoader.exists("res://gfx/cromos.webp"):Album.TX=load("res://gfx/cromos.webp")
	if Album.TX:var k:int=Album.todos().size()+i;var s:=minf(r.size.x,r.size.y*1.25);m.draw_texture_rect_region(Album.TX,Rect2(r.get_center()-Vector2(s*.5,s*.46),Vector2(s,s)),Rect2(Vector2(k%Album.CO,k/Album.CO)*Album.CE,Album.CE))
## ------------------------------------------------------------------ lo aprendido
func p_sabe(m:Menu)->void:
	var V:=m.size;m.fondo(.94);var e:Dictionary=j.m.est;var K:=Dat.MEJ.keys();var t:=K.filter(func(k):return e.mej.has(k)).size();var w:=(V.x-14.)*.5;var h:=34.;m.scm=maxf(0.,ceilf(K.size()*.5)*h-(V.y-46));K.sort_custom(func(a,b):return int(e.mej.has(a))>int(e.mej.has(b)) if e.mej.has(a)!=e.mej.has(b) else K.find(a)<K.find(b))
	for i in K.size():
		var d:Array=Dat.MEJ[K[i]];var on:bool=e.mej.has(K[i]);var r:=Rect2(6+(i%2)*(w+2),23+(i/2)*h-m.scr,w-2,h-3)
		if r.end.y<20. or r.position.y>V.y:continue
		T.caja(m,r,(Dat.H[d[0]].col.darkened(.62) if d[0]!="" else Color("4c2440")) if on else Color("1b2131"),Color(1,1,1,.16),4.,1.)
		if d[0]!="":T.disco(m,d[0],r.position+Vector2(15,15),11.,Dat.H[d[0]].col if on else Color("3a4052"))
		else:T.ico(m,"sello5",r.position+Vector2(15,15),22.,Color.WHITE if on else Color(.4,.4,.5))
		T.s(m,d[1] if on else "Por aprender",r.position+Vector2(31,11),T.ORO if on else T.GRI);T.ml(m,d[2] if on else("Algo de %s."%str(Dat.H[d[0]].n).capitalize() if d[0]!="" else "Para los cinco."),r.position+Vector2(31,20),w-38,T.CRE if on else Color("70788c"),-1,false,9)
	m.draw_rect(Rect2(0,0,V.x,20),Color(.050,.064,.100));m.titulo("LO APRENDIDO");T.s(m,"%d de %d"%[t,K.size()],Vector2(V.x-8,13),T.TUR,1)
	if t==0 or int(e.pmej)>0:m.draw_rect(Rect2(0,V.y-23,V.x,23),Color(.050,.064,.100))
	if t==0 and int(e.pmej)==0:T.s(m,"Con cada sello y cada jefe se aprende algo.",Vector2(V.x*.5,V.y-8),T.CRE,0)
	if int(e.pmej)>0:m.b("pm",Rect2(V.x*.5-90,V.y-20,180,16),"TENÉIS %d POR ELEGIR"%int(e.pmej),func():m.abre("mejora"),true,Color("7c4020"))
	if m.sel=="":m.sel="atras"
## ------------------------------------------------------------------ informe de prueba
func p_informe(m:Menu)->void:
	var V:=m.size;m.fondo(.94);m.titulo("INFORME DE PRUEBA");var L:=Informe.lineas();var w:=(V.x-18.)*.5
	for i in L.size():
		var r:=Rect2(6+(i%2)*(w+6),23+(i/2)*57,w,54);T.caja(m,r,Color("1f273a"),Color(1,1,1,.12),4.,1.);T.s(m,L[i][0],r.position+Vector2(6,11),T.ORO);var y:=21.
		for t in L[i][1]:
			if y>50.:break
			y+=T.ml(m,"· "+t,r.position+Vector2(6,y),w-12,T.CRE,-1,false,9)
	T.ml(m,"Esto se queda en el móvil. Solo sale si lo mandáis vosotros.",Vector2(V.x*.5,146),V.x-20,T.GRI,0);var on:=int(G.cfg.get("inf",1))==1
	m.b("man",Rect2(V.x*.5-150,V.y-24,110,19),"MANDARLO",func():Fotos.comparte_texto(Informe.texto(),j),true,Color("2c6048"));m.b("apu",Rect2(V.x*.5-35,V.y-24,90,19),"APUNTAR: "+("SÍ" if on else "NO"),func():G.cfg.inf=0 if on else 1;G.save(),true);m.b("bor",Rect2(V.x*.5+60,V.y-24,90,19),"BORRARLO",func():Informe.borra();Snd.sfx("menu"),true,Color("602c3c"))
	if m.sel=="":m.sel="man"
## ------------------------------------------------------------------ modo foto
func p_foto(m:Menu)->void:
	if fo==null:return
	var V:=m.size;var f:=fo
	if f.tx: ## ya esta hecha: se ensena
		m.fondo(.90);var a:=f.tx.get_size();var h:=V.y-40.;var w:=h*a.x/a.y;if w>V.x-20.:w=V.x-20.;h=w*a.y/a.x
		var r:=Rect2(V.x*.5-w*.5,8,w,h);m.draw_rect(r.grow(3),Color("fffaf0"));m.draw_texture_rect(f.tx,r,false)
		m.b("wa",Rect2(V.x*.5-152,V.y-24,130,19),"MANDAR POR WHATSAPP",func():Fotos.comparte_foto(f.ult,j),f.ult!="",Color("2c7048"));m.b("ot",Rect2(V.x*.5-16,V.y-24,80,19),"OTRA FOTO",func():f.tx=null;m.sel="clic",true,Color("7c4020"));m.b("fu",Rect2(V.x*.5+70,V.y-24,80,19),"SALIR",vuelve,true)
		if m.sel=="":m.sel="wa"
		return
	f.pinta(m)
	if f.dispara!=0:return
	var s:Dictionary=f.L[f.sel];var B:=[["ges","GESTO",func():s.g=(s.g+1)%Fotos.GE.size();s.q=0.],["gir","GIRAR",func():s.yaw+=PI/4.],["qui","QUITAR" if s.on else "PONER",func():s.on=not s.on],["sig","OTRO",func():f.sel=(f.sel+1)%5]]
	for i in 4:_bt(m,B[i][0],Rect2(5,V.y-84+i*20,54,17),B[i][1],B[i][2])
	T.caja(m,Rect2(5,V.y-108,86,21),Color(.06,.08,.13,.78),Color(1,1,1,.14),4.,0.);T.disco(m,s.h,Vector2(16,V.y-97.5),8.,Dat.H[s.h].col);T.s(m,Dat.H[s.h].n,Vector2(28,V.y-99),T.ORO);T.s(m,Fotos.GE[s.g][0],Vector2(28,V.y-90),T.CRE)
	var D:=[["mar","MARCO",func():f.marco=(f.marco+1)%Fotos.MA.size();f.tit=randi()%Fotos.TIT.size()],["luz","LUZ",func():f.hor=(f.hor+1)%Fotos.HO.size();m.sel="luz"],["mas","CERCA",func():f.zoom(.86)],["men","LEJOS",func():f.zoom(1.16)]]
	for i in 4:_bt(m,D[i][0],Rect2(V.x-59,V.y-84+i*20-20,54,17),D[i][1],D[i][2])
	m.b("clic",Rect2(V.x-59,V.y-24,54,20),"¡FOTO!",func():f.clic(),true,Color("a03838"));_bt(m,"atras",Rect2(5,5,40,15),"SALIR",vuelve)
	T.s(m,"Arrastra a cada uno. Fuera de ellos, gira la cámara." if f.n<420 and f.marco==0 else "",Vector2(V.x*.5,14),T.CRE,0);T.s(m,Fotos.MA[f.marco].capitalize(),Vector2(V.x-63,V.y-93),T.CRE,1)
	if m.sel=="":m.sel="clic"
func _bt(m:Menu,i:String,r:Rect2,t:String,cb:Callable)->void:
	m.W.append([i,r,cb,true]);T.caja(m,r,Color(.09,.12,.20,.80),T.ORO if m.sel==i else Color(1,1,1,.20),4.,1.);T.s(m,t,Vector2(r.get_center().x,r.get_center().y+4),T.ORO if m.sel==i else T.CRE,0)
## ------------------------------------------------------------------ reto del dia
const RET:={gig=["GIGANTES","Pocos, pero como armarios de tres puertas."],mini=["A MILLARES","Chiquititos y por docenas. Como los sobrinos."],cris=["DE CRISTAL","Pegáis el doble. Os rompéis con nada."],tra=["TRACA FINAL","Petardos sin fondo. Y la espada vieja, por si acaso."],jef=["SOLO JEFES","Uno detrás de otro. Más flojos, pero jefes."],don=["DON A DISCRECIÓN","El nervio no se acaba. Los dones, tampoco."],rel=["A RELEVOS","En cada oleada le toca a otro. Quiera o no."],sin=["A PELO","Ni escopeta, ni petardos, ni chancla. Espada y gracias."],rap=["CON PRISA","Minuto y medio. Cada oleada regala veinte segundos."],duo=["DE DOS EN DOS","La fuerza de dos se llena sola."],osc=["SE FUE LA LUZ","La compañía dice que están en ello."]}
const MED:=["BRONCE","PLATA","ORO"];const COM:=[Color("c87c48"),Color("c8d0dc"),Color("ffd048")]
static func dia()->int:
	if G.arg.has("dia"):return int(G.arg.dia)
	var t:=Time.get_date_dict_from_system();return Fiesta._dia(t.year,t.month,t.day)
static func reto(d_:int)->Dictionary: ## el mismo para todos los moviles ese dia; los domingos, dos reglas a la vez
	var K:=RET.keys();var a:String=K[posmod(d_*7+3,K.size())];var L:=[a]
	if posmod(d_+3,7)==6:var b:String=K[posmod(d_*5+1,K.size())];if b!=a and not(a in["tra","sin"] and b in["tra","sin"]):L.append(b)
	return{dia=d_,mod=L,h=Dat.HE[posmod(d_*3+1,5)],met=[1,2,4] if "jef" in L else([2,4,6] if "rap" in L or "gig" in L or "tra" in L or "sin" in L or "cris" in L else [3,5,8])}
func p_reto(m:Menu)->void:
	Album.ini();if j.jugando:m.fondo(.94)
	else:m._cielo();m.fondo(.78)
	m.titulo("RETO DEL DÍA");var V:=m.size;var R:=reto(dia());var D:Dictionary=Album.d.ret;var H:Dictionary=Dat.H[R.h];T.marco(m,Rect2(8,26,78,V.y-34),H.col.darkened(.5));m.muneco(R.h,Vector2(47,112),"gua" if m.n%240>170 else "idl",1.45);T.s(m,"Hoy le toca a",Vector2(47,128),T.CRE,0);T.s(m,H.n.to_upper(),Vector2(47,140),T.ORO,0)
	if int(D.get("rac",0))>1:T.s(m,"%d días seguidos"%int(D.rac),Vector2(47,154),T.TUR,0)
	var X:=96.;var w:=V.x-X-8.;T.h(m," Y ".join(R.mod.map(func(k):return RET[k][0])),Vector2(X,42),T.ORO,-1,13. if R.mod.size()<2 else 9.5);var y:=55.
	for k in R.mod:y+=T.ml(m,RET[k][1],Vector2(X,y),w,T.CRE)
	var hoy:=int(D.get("dia",-1))==int(R.dia);var me:=int(D.get("med",0)) if hoy else 0
	for i in 3:
		var r:=Rect2(X+i*(w/3.),84,w/3.-5,50);var on:=me>i;T.caja(m,r,Color("2c3a30") if on else Color("1f273a"),COM[i] if on else Color(1,1,1,.14),5.,1.);var q:=Vector2(r.position.x+17,r.get_center().y);m.draw_circle(q,11.,COM[i].darkened(.35));m.draw_circle(q,9.,COM[i] if on else COM[i].darkened(.55));T.s(m,str(i+1),q+Vector2(0,4),Color(0,0,0,.6) if on else Color(1,1,1,.25),0,false);T.s(m,MED[i],Vector2(q.x+15,q.y-4),COM[i].lightened(.2));T.s(m,"Oleada %d"%R.met[i],Vector2(q.x+15,q.y+7),T.CRE);T.s(m,"%d sobre%s"%[i+1,"" if i==0 else "s"],Vector2(q.x+15,q.y+18),T.GRI)
	T.s(m,("Hoy habéis llegado a la oleada %d."%int(D.get("ola",0)) if hoy else "Mañana, otro distinto. Este se va a medianoche."),Vector2(X,147),T.CRE)
	m.b("va",Rect2(X,V.y-27,150,20),"¡A POR ÉL!" if not j.jugando else "GUARDAR Y SUBIR",_al_reto,Net.role=="",Color("7c4020"))
	if Net.role!="":T.s(m,"Solo sin conexión.",Vector2(X+156,V.y-13),T.GRI)
	if m.sel=="":m.sel="va"
func _al_reto()->void:
	if j.jugando and j.des.is_empty():j.guarda(true)
	var R:=reto(dia());var e:Dictionary=Guion.nueva(R.h);j._kit(e);if j.est.has("rop"):e.rop=j.est.rop.duplicate()
	e.mej={}
	if "cris" in R.mod:e.vmax=5
	if "sin" in R.mod or "tra" in R.mod:
		for k in["escopeta","garbancera","chancla","tirachinas","farol","levante","petardos"]:e.inv.erase(k)
		e.obj="";if "tra" in R.mod:e.inv.petardos=1;e.obj="petardos";e.eq.esp=1;e.petmax=10
	await j._lanza_des(e);j.des.mod=R.mod;j.des.ret=R;j.des.lim=90.;j.hud.aviso(" y ".join(R.mod.map(func(k):return RET[k][0])).capitalize()+".")
func mod(k:String)->bool:return not j.des.is_empty() and k in j.des.get("mod",[])
func _reto_paso(m:Mundo)->void:
	if j.des.is_empty() or not j.des.has("ret") or j.des.fin or j.ocupado():return
	if mod("tra"):m.est.pet=10
	if mod("don"):m.yo.nv=m.yo.nmax()
	if mod("duo"):m.dos=minf(1.,m.dos+.0045)
	if mod("osc"):m.apagon=30
	if mod("rap"):
		j.des.lim-=1/60.;if j.des.lim<10. and n%60==0:Snd.sfx("tac")
		if j.des.lim<=0.:j._fin_des()
func criado(b:Bicho)->void: ## cada bicho del reto, a su medida
	if mod("gig"):b.gor=1.65;b.mx*=2.6;b.hp=b.mx;b.nv*=1.2
	elif mod("mini"):b.gor=.62;b.mx*=.45;b.hp=b.mx;b.nv*=.6
func ola(m:Mundo)->void: ## al empezar cada oleada
	if int(j.des.ola)>1:
		if mod("rap"):j.des.lim+=20.;j.hud.aviso("Veinte segundos más.")
		if mod("rel"):var h:String=Dat.HE[(Dat.HE.find(m.yo.h)+1)%5];m.pide(["act",h]);j.hud.aviso("¡Ahora %s!"%Dat.H[h].n)
func acaba()->Dictionary: ## reparte medallas; devuelve lo que sale en la pantalla
	var R:Dictionary=j.des.ret;var D:Dictionary=Album.d.ret;var o:int=int(j.des.ola)-1;var me:=0
	for i in 3:if o>=int(R.met[i]):me=i+1
	var hoy:=int(D.get("dia",-1))==int(R.dia);var an:=int(D.get("med",0)) if hoy else 0;var g:=0
	if me>an:
		for i in range(an,me):g+=i+1
		Album.d.sob+=g;if an==0:D.tot=int(D.get("tot",0))+1;D.rac=int(D.get("rac",0))+1 if int(D.get("ult",-9))==int(R.dia)-1 else 1;D.ult=R.dia
		if me==3:D.oro=int(D.get("oro",0))+1
	D.ola=maxi(o,int(D.get("ola",0)) if hoy else 0);D.med=maxi(me,an);D.dia=R.dia;Album.graba();return{ola=o,t=snappedf(j.des.t,.01),pu=99,med=me,sob=g,ret=1}
