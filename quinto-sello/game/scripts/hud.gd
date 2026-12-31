class_name Hud extends Control
## Marcadores, avisos y nombres de zona
var j:Node;var M:Mundo;var tiembla:=0;var av:=[];var zo:="";var zt:=0;var zp:=false;var ca:="";var ct:=0;var jf:Jefe=null;var jv:=1.;var jt:=0;var ot:=0;var con:=[];var ct2:=0;var n:=0;var cap:="";var capt:=0;var cap_n:=0
func _ready()->void:set_anchors_preset(PRESET_FULL_RECT);mouse_filter=MOUSE_FILTER_IGNORE
func aviso(t:String)->void:
	if av.size()>0 and av[-1][0]==t:av[-1][1]=0;return
	av.append([t,0]);if av.size()>3:av.pop_front()
func zona(t:String,_a:bool)->void:zo=t;zt=0
func calle(t:String)->void:ca=t;ct=0
func jefe(b)->void:jf=b;jt=0;jv=1.
func obj()->void:ot=0
func consigue(ic:String,nm:String,tx:String)->void:con=[ic,nm,tx];ct2=0
func _physics_process(_d:float)->void:
	n+=1;zt+=1;ct+=1;jt+=1;ot+=1;ct2+=1;capt+=1
	if tiembla>0:tiembla-=1
	for a in av:a[1]+=1
	av=av.filter(func(a):return a[1]<190);queue_redraw()
func ico(k:String,q:Vector2,m:=Color.WHITE)->void:Ent.cosa(self,k,q,false,m)
func _draw()->void:
	if M==null or M.yo==null or M.map==null or not j.jugando or j.menu.abierto():return
	var V:=size;var h:=M.yo;var e:=M.est
	if capt<230 and cap!="":
		var a:=clampf(minf(capt/30.,(230-capt)/30.),0,1);draw_rect(Rect2(0,V.y*.5-26,V.x,52),Color(.04,.02,.1,.86*a));draw_rect(Rect2(0,V.y*.5-26,V.x,1),Color(1,.8,.3,a));draw_rect(Rect2(0,V.y*.5+25,V.x,1),Color(1,.8,.3,a));T.s(self,"CAPÍTULO %d"%cap_n,Vector2(V.x*.5,V.y*.5-8),Color(.5,.95,.85,a),0);T.s(self,cap,Vector2(V.x*.5,V.y*.5+14),Color(1,.92,.75,a),0,true,2 if T.w(cap,2)<V.x-10 else 1)
	if j.dlg.act:return
	# retrato pequeno y canas
	draw_rect(Rect2(3,3,22,22),Color("0c0618"));draw_rect(Rect2(4,4,20,20),h.dat.col);draw_texture_rect_region(G.tex("caras"),Rect2(4,4,20,20),Rect2(int(Dlg.CX.get(h.h,0))*48+8,4,34,34))
	var vm:=int(h.vmax());var hv:=ceili(h.hp);var tr:=1 if h.hp<=2. and n%20<10 else 0
	for i in ceili(vm/2.):
		var q:=Vector2(34+(i%10)*12,9+(i/10)*13+tr*(i%2));ico("cana%d"%clampi(hv-i*2,0,2),q,Color.WHITE if i*2+1<vm else Color(1,1,1,.75))
	var y:=17+((ceili(vm/2.)-1)/10)*13;var W:=float(h.nmax())*4.;var sx:=sin(n*2.)*2 if tiembla>0 else 0.
	draw_rect(Rect2(28+sx,y,W+2,5),Color("0c0618"));draw_rect(Rect2(29+sx,y+1,W,3),Color("3c2c18"));draw_rect(Rect2(29+sx,y+1,W*clampf(h.nv/h.nmax(),0,1),3),Color("f8d048") if tiembla%6<3 else Color("ff5040"));draw_rect(Rect2(29+sx,y+1,W*clampf(h.nv/h.nmax(),0,1),1),Color("fff8c0"))
	var yy:=y+13.;ico("duro0",Vector2(11,yy));T.s(self,str(int(e.duros)),Vector2(18,yy+4));var xx:=24.+T.w(str(int(e.duros)))
	if e.inv.has("petardos"):ico("petardo0",Vector2(xx+7,yy-1));T.s(self,str(int(e.pet)),Vector2(xx+13,yy+4));xx+=20.+T.w(str(int(e.pet)))
	if int(e.llaves.get(M.map.id,0))>0:ico("llave",Vector2(xx+8,yy));T.s(self,str(int(e.llaves[M.map.id])),Vector2(xx+16,yy+4));xx+=24.
	if e.llavon.has(M.map.id):ico("llavon",Vector2(xx+8,yy))
	# relevo: quien va en la fila
	if not G.used_touch or true:
		var i:=0
		for q in e.grupo:
			if q==h.h or M.otro and q==M.otro.h:continue
			draw_rect(Rect2(3+i*11,yy+9,10,10),Color("0c0618"));draw_texture_rect_region(G.tex("caras"),Rect2(4+i*11,yy+10,8,8),Rect2(int(Dlg.CX.get(q,0))*48+10,6,30,30),Color(1,1,1,.85));i+=1
	if not G.used_touch:
		draw_rect(Rect2(V.x-24,4,20,20),Color("0c0618"));draw_rect(Rect2(V.x-23,5,18,18),Color("3c2c68"))
		if e.obj!="":ico(e.obj,Vector2(V.x-14,14));var c:=int(e.pet) if e.obj=="petardos" else int(e.inv.get(e.obj,1));if c>1 or e.obj=="petardos":T.s(self,str(c),Vector2(V.x-4,25),Color.WHITE,1)
	# lo del otro jugador
	if M.otro:
		var o:=M.otro;T.s(self,(Net.otro_nombre()),Vector2(V.x-28 if not G.used_touch else V.x-62,11),o.dat.col.lightened(.4),1);var x0:=(V.x-28 if not G.used_touch else V.x-62)-41;draw_rect(Rect2(x0,14,41,4),Color("0c0618"));draw_rect(Rect2(x0+1,15,39*clampf(o.hp/float(e.vmax),0,1),2),Color("60e090") if o.hp>2 else Color("ff5040"))
		if Net.mudo_>90:T.s(self,"RECONECTANDO…",Vector2(V.x*.5,44),Color("ff9060"),0)
	# objetivo
	if ot<330 and not M.quieto() and jf==null and M.map.id!="des":
		var a:=clampf(minf(ot/20.,(330-ot)/30.),0,1);var L:=T.lines(Guion.paso()[1],minf(210.,V.x-150));var w:=0.
		for l in L:w=maxf(w,T.w(l))
		var r:=Rect2(V.x*.5-w*.5-6,4,w+12,L.size()*11+5);if V.x<350:r.position.x=V.x-r.size.x-(60 if G.used_touch else 28)
		if r.position.x<100+vm*3 and vm>14:r.position.y=30
		draw_rect(r,Color(.06,.03,.14,.8*a));draw_rect(Rect2(r.position,Vector2(2,r.size.y)),Color(1,.8,.3,a))
		for i in L.size():T.s(self,L[i],r.position+Vector2(6,11+i*11),Color(1,.95,.82,a),-1,false)
	# zona y calle
	if zt<170 and zo!="":
		var a:=clampf(minf(zt/18.,(170-zt)/24.),0,1);var z:=2 if T.w(zo,2)<V.x-20 else 1;T.s(self,zo,Vector2(V.x*.5,V.y*.27),Color(1,.92,.7,a),0,true,z)
		var w:=T.w(zo,z)*.5;draw_rect(Rect2(V.x*.5-w,V.y*.27+4,w*2,1),Color(1,.8,.3,a))
	if ct<150 and ca!="" and zt>150 and jf==null:T.s(self,ca,Vector2(V.x*.5-(21. if G.used_touch else 0.),V.y-6),Color(1,1,1,clampf((150-ct)/30.,0,.85)),0)
	# jefe
	if jf and jf.hp>=0.:
		jv=lerpf(jv,jf.hp/jf.mx,.12);var w:=minf(180.,V.x-150);var x:=V.x*.5-w*.5;var y2:=V.y-13. if not G.used_touch else 32.
		var ds:Array=Dat.J[jf.t];T.s(self,ds[0],Vector2(V.x*.5,y2-3),Color("ffe0a0"),0);draw_rect(Rect2(x-1,y2,w+2,7),Color("0c0618"));draw_rect(Rect2(x,y2+1,w,5),Color("3c1020"));draw_rect(Rect2(x,y2+1,w*clampf(jv,0,1),5),Color("fff0c0"));draw_rect(Rect2(x,y2+1,w*clampf(jf.hp/jf.mx,0,1),5),Color("e83848"));draw_rect(Rect2(x,y2+1,w*clampf(jf.hp/jf.mx,0,1),1),Color("ff9080"))
		if jt<200:T.s(self,ds[1],Vector2(V.x*.5,y2+18 if G.used_touch else y2-15),Color(1,1,1,clampf((200-jt)/30.,0,1)),0)
		elif jt>1000 and jt%1100<200:T.s(self,Jefe.T_[jf.t].pista,Vector2(V.x*.5,V.y*.5-52),Color("80ffe0"),0)
	if M.prisa_t>0:
		var w:=80.*M.prisa_t/205.;draw_rect(Rect2(V.x*.5-41,28,82,6),Color("0c0618"));draw_rect(Rect2(V.x*.5-40,29,w,4),Color("ff9030"))
	# avisos
	for i in av.size():
		var a:Array=av[i];var al:=clampf(minf(a[1]/10.,(190-a[1])/24.),0,1);var L:=T.lines(a[0],V.x-(206 if G.used_touch else 60));var w:=0.;var cx:=V.x*.5-(21. if G.used_touch else 0.)
		for l in L:w=maxf(w,T.w(l))
		var y3:=V.y-30.-(av.size()-1-i)*17.-(L.size()-1)*11;var r:=Rect2(cx-w*.5-5,y3,w+10,L.size()*11+4);draw_rect(r,Color(.06,.03,.14,.85*al))
		for k in L.size():T.s(self,L[k],Vector2(cx,y3+11+k*11),Color(.75,1,.92,al),0,false)
	# objeto conseguido
	if ct2<190 and con.size()>0:
		var a:=clampf(minf(ct2/12.,(190-ct2)/20.),0,1);var w:=minf(250.,V.x-24);var L:=T.lines(con[2],w-40);var hh:=20.+L.size()*11;var r:=Rect2(V.x*.5-w*.5,V.y*.5+22 if not G.used_touch else 32.,w,hh);r.position.y+=(1.-a)*14;T.marco(self,r);ico(con[0],r.position+Vector2(18,hh*.5));T.s(self,con[1],r.position+Vector2(34,14),T.ORO)
		for i in L.size():T.s(self,L[i],r.position+Vector2(34,25+i*11),T.CRE,-1,false)
	# conversacion que surge sola
	var c=j.charla.act if j.charla else null
	if c!=null and jt>0 and G.cfg.sub:
		var ta:=G.used_touch;var arr:=ta and V.x<380. ## en el movil, entre la cruceta y los botones; si no cabe, arriba
		var L:=T.lines(c[2],minf(V.x-(228. if ta and not arr else 90.),230.));var w:=0.
		for l in L:w=maxf(w,T.w(l))
		w=maxf(w,T.w(Guion.NOM[c[0]]));var hh:=13.+L.size()*11;var x:=roundf(V.x*.5-(w+34)*.5);var y3:=V.y-hh-8. if jf==null or G.used_touch else V.y-hh-34.
		if av.size()>0:y3-=20.*av.size()
		if arr:y3=44.
		elif ta:x=roundf(76.+(V.x-194.-w-34.)*.5)
		var co:Color=Dat.H[c[0]].col if Dat.H.has(c[0]) else Color("60c0b0")
		draw_rect(Rect2(x-1,y3-1,w+36,hh+2),Color("0c0618"));draw_rect(Rect2(x,y3,w+34,hh),Color(.12,.08,.24,.93));draw_rect(Rect2(x,y3,2,hh),co);draw_rect(Rect2(x+4,y3+3,22,22),co);draw_texture_rect_region(G.tex("caras"),Rect2(x+4,y3+3,22,22),Rect2(int(Dlg.CX.get(c[0],0))*48+7,48*(1 if n%12<6 else 0)+3,36,36));T.s(self,Guion.NOM[c[0]],Vector2(x+30,y3+10),co.lightened(.35))
		for i in L.size():T.s(self,L[i],Vector2(x+30,y3+21+i*11),T.CRE,-1,false)
	if e.mapa=="des" and j.des.size()>0:
		T.s(self,"OLEADA %d"%j.des.ola,Vector2(V.x*.5,12),T.ORO,0);T.s(self,j.reloj(j.des.t),Vector2(V.x*.5,24),Color.WHITE,0)
	if G.used_touch and M.ctx!="" and not M.quieto():T.s(self,M.ctx,j.mando.pos_(0)+Vector2(0,-22),T.ORO,0)
	elif M.ctx!="" and not M.quieto():T.s(self,M.ctx,Vector2(V.x*.5,V.y-22 if av.is_empty() and c==null else V.y*.5+44),T.ORO,0)
