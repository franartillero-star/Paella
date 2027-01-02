class_name Hud extends Node2D
# Marcador propio: barras de azulejo, reloj en estrella de ocho puntas y tetera de HERVOR para los supers
var F:Node;var dl:=[1000.,1000.];var dt:=[0,0];var ce:=[0,0];var cb:=[[0,0,0],[0,0,0]];var msg:="";var mt:=0;var ms:=0;var mc:=Color.WHITE;var sub:="";var pt:=[null,null];var exp:=[0,0];var et:=[0,0];var tag:=[["",0],["",0]];var modo:="";var ping:=-1;var aviso:=""
func setup(f:Node,ids:Array,rows:Array)->Hud:
	F=f
	for p in 2:
		var n:=StageV.Sub.new();var m:=ShaderMaterial.new();m.shader=load("res://shaders/luchador.gdshader");m.set_shader_parameter("pal",load("res://ui/r_%s_pal.png"%ids[p]));m.set_shader_parameter("row",float(rows[p]));n.material=m;n.f=_face.bind(p,FView.tx("res://ui/r_%s.png"%ids[p]));add_child(n);pt[p]=n
	return self
func say(t:String,n:int,z:=48,c:=Color.WHITE,s:="")->void:msg=t;mt=n;ms=n;mc=c;sub=s;set_meta("z",z)
func face(p:int,e:int,n:int)->void:exp[p]=e;et[p]=n
func note(p:int,t:String)->void:tag[p]=[t,70]
func vw()->float:return get_viewport_rect().size.x
func _face(n:Node2D,p:int,t:Texture2D)->void:
	var x:=6. if p==0 else vw()-6.;n.draw_set_transform(Vector2(x,8),0,Vector2(1 if p==0 else -1,1));n.draw_texture_rect_region(t,Rect2(0,0,40,36),Rect2(230*exp[p]+62,14,120,108))
func upd()->void:
	var s:PackedInt32Array=F.sim.s
	for p in 2:
		var hp:=float(s[Sim.GN+p*Sim.PN+Sim.HP]);et[p]-=1
		if et[p]<=0:exp[p]=0 if hp>250 else 3
		if dl[p]<hp:dl[p]=hp
		elif s[Sim.GN+p*Sim.PN+Sim.ST] in[Sim.S.HSTUN,Sim.S.AHIT,Sim.S.THROWN]:dt[p]=22
		elif dt[p]>0:dt[p]-=1
		else:dl[p]=move_toward(dl[p],hp,9.)
		var c:=s[Sim.GN+p*Sim.PN+Sim.CMB]
		if c>=2:cb[p]=[c,s[Sim.GN+p*Sim.PN+Sim.CDM],70];ce[p]=mini(ce[p]+1,6)
		elif cb[p][2]>0:cb[p][2]-=1
		else:ce[p]=0
		tag[p][1]=maxi(0,tag[p][1]-1);pt[p].queue_redraw()
	if mt>0:mt-=1
	queue_redraw()
func bar(p:int,x:float,y:float,w:float,h:float,k:float,a:Color,b:Color,bg:=Color("240c1c"),sk:=5.)->void: ## se vacia hacia fuera
	var X:=func(u:float)->float:return x+w*(1.-u) if p==0 else x+w*u
	for i in int(h):
		var o:=sk*(1.-i/h)*(1 if p==0 else -1);var y0:=y+i;draw_rect(Rect2(x+o,y0,w,1),bg)
		if k>0.:var q:=w*k;draw_rect(Rect2((x+w-q if p==0 else x)+o,y0,q,1),a.lerp(b,i/h))
func _draw()->void:
	var W:=vw();var s:PackedInt32Array=F.sim.s;var cx:=W*.5;var bw:=minf(cx-78.,262.);var t:=int(F.tick)
	for p in 2:
		var o:=Sim.GN+p*Sim.PN;var sg:=1 if p==0 else -1;var x:=cx-26.-bw if p==0 else cx+26.;var hp:=s[o+Sim.HP]/1000.
		# marco de barro cocido
		T.panel(self,Rect2(x-3+(0 if p==0 else -4),12,bw+10,17),Color("3a1424"),Color("f0b848"),5)
		bar(p,x,14,bw,12,1.,Color("240c1c"),Color("140612"))
		var dk:float=dl[p]/1000.;bar(p,x,14,bw,12,dk,Color("fff0d0"),Color("ff5a40"),Color(0,0,0,0))
		var a:=Color("5af0c0");var b:=Color("0a9a8a")
		if hp<.3:a=Color("ffb040") if t%16<8 else Color("ff5030");b=Color("d01838")
		elif hp<.6:a=Color("ffe860");b=Color("e09018")
		bar(p,x,14,bw,12,hp,a,b,Color(0,0,0,0));bar(p,x,15,bw,2,hp,Color(1,1,1,.55),Color(1,1,1,.2),Color(0,0,0,0),4.4)
		# aguante de guardia: losetas
		var gg:=s[o+Sim.GG]/1000.;var n:=16;var gw:=(bw*.5)/n;var low:=gg<.34 and t%10<5
		for i in n:
			var gx:=(cx-30-(i+1)*gw) if p==0 else cx+30+i*gw;var on:=float(i)/n<gg;draw_rect(Rect2(gx,32,gw-1,4),Color("ff5a5a") if on and low else(Color("4aa8f8").lerp(Color("a0e8ff"),float(i%2)*.6) if on else Color("1a1430")))
		var gi:=Vector2(cx-37-bw*.5 if p==0 else cx+37+bw*.5,34);draw_colored_polygon(PackedVector2Array([gi+Vector2(-5,-5),gi+Vector2(5,-5),gi+Vector2(5,1),gi+Vector2(0,6),gi+Vector2(-5,1)]),Color("100818"));draw_colored_polygon(PackedVector2Array([gi+Vector2(-3,-3),gi+Vector2(3,-3),gi+Vector2(3,0),gi+Vector2(0,4),gi+Vector2(-3,0)]),Color("ff5a5a") if low else Color("70c8ff"))
		# nombre, puntos y rondas
		var nx:=(cx-32.-bw+38. if p==0 else W-(cx-32.-bw)-38.);nx=50. if p==0 else W-50.
		T.s(self,"txt",F.nom(p),Vector2(nx,45),16,Color("fff4d8"),-1 if p==0 else 1,1);T.s(self,"num","%07d"%F.pts(p),Vector2(nx,10),8,Color("ffd860"),-1 if p==0 else 1,1)
		for i in s[Sim.NEED]:
			var q:=Vector2(cx-(32+i*13)*sg,43);T.star8(self,q,6,Color("100818"));T.star8(self,q,4.5,Color("ffd040") if i<(s[Sim.W0] if p==0 else s[Sim.W1]) else Color("4a3a58"))
		draw_rect(Rect2(5 if p==0 else W-47,7,42,38),Color("f0b848"),false,1.);
		# HERVOR: tetera y tres niveles
		var sm:=s[o+Sim.SM];var lv:=sm/1000;var yb:=344.;var tq:bool=F.mando!=null and F.mando.visible;var tx:=(cx-150. if tq else 22.) if p==0 else(cx+150. if tq else W-22.);var full:=lv>=3
		_tetera(Vector2(tx,yb),sg,lv,t);var L0:=104.;var sx:=tx+24 if p==0 else tx-24-L0
		T.panel(self,Rect2(sx-2,yb-2,L0+4,9),Color("180a24"),Color("e07a30") if not full else Color("fff0a0"),3)
		for i in 3:
			var u:=clampf((sm-i*1000)/1000.,0.,1.);var ww:=L0/3.;var xx:=sx+i*ww if p==0 else sx+L0-(i+1)*ww;draw_rect(Rect2(xx+1,yb,ww-2,5),Color("38182c"))
			if u>0.:
				var c:Color=[Color("ffb040"),Color("ff7030"),Color("ff3060")][i]
				if full:c=c.lerp(Color.WHITE,.35+.35*sin(t*.3+i))
				draw_rect(Rect2(xx+1 if p==0 else xx+1+(ww-2)*(1.-u),yb,(ww-2)*u,5),c);draw_rect(Rect2(xx+1 if p==0 else xx+1+(ww-2)*(1.-u),yb,(ww-2)*u,1),c.lightened(.5))
		T.s(self,"mini","¡HIRVIENDO!" if full else "HERVOR",Vector2(sx if p==0 else sx+L0,yb-5),8,Color("fff0a0") if full and t%20<10 else Color("ffb870"),-1 if p==0 else 1,1)
		# combo
		if cb[p][2]>0:
			var k:=mini(ce[p],cb[p][2])/6.;k=minf(k,1.);var X:=lerpf(-60.,16.,k) if p==0 else lerpf(W+60.,W-16.,k);var g:=T.s(self,"tit",str(cb[p][0]),Vector2(X,112),36,Color("ffe040"),-1 if p==0 else 1,2,Color("a01030"));T.s(self,"txt","GOLPES",Vector2(X+(g+5)*sg,102),16,Color.WHITE,-1 if p==0 else 1,1);T.s(self,"mini","%d DAÑO"%cb[p][1],Vector2(X+(g+6)*sg,113),8,Color("ffb870"),-1 if p==0 else 1,1)
		if tag[p][1]>0:T.s(self,"txt",tag[p][0],Vector2(14 if p==0 else W-14,72),16,Color("ff8a70"),-1 if p==0 else 1,1)
	# reloj
	T.star8(self,Vector2(cx,24),25,Color("100818"));T.star8(self,Vector2(cx,24),23,Color("f0b848"));T.star8(self,Vector2(cx,24),20,Color("8a1c30"));var sec:=ceili(s[Sim.TM]/60.);T.s(self,"num","%02d"%mini(sec,99) if s[Sim.G17]<59000 else "∞",Vector2(cx+1,33),16,Color("fff4d8") if sec>10 or t%30<15 else Color("ff6a50"),0,1)
	T.s(self,"mini",modo,Vector2(cx,62),8,Color("ffd8a0"),0,1)
	if ping>=0:T.s(self,"mini","%d ms"%ping,Vector2(cx,72),8,Color("70ff90") if ping<90 else(Color("ffe060") if ping<170 else Color("ff6050")),0,1)
	if aviso!="":T.s(self,"txt",aviso,Vector2(cx,300),16,Color("ffb060"),0,1)
	if mt>0 and msg!="":
		var z:int=get_meta("z",48);var a:=ms-mt;var y:=170.;var k:=clampf(a/6.,0.,1.)
		while T.w("tit",msg,z)>W-30:z-=4
		if a<6:
			for i in 3:T.s(self,"tit",msg,Vector2(cx+(1.-k)*(i-1)*90,y),z,Color(mc,.4),0)
		draw_rect(Rect2(0,y-z*.82,W,z*.95),Color(.04,.02,.08,.45*k*(clampf(mt/8.,0.,1.))));T.s(self,"tit",msg,Vector2(cx,y+(8 if mt<4 else 0)),z,mc,0,3,Color("5a0c28"))
		if sub!="":T.s(self,"txt",sub,Vector2(cx,y+22),16,Color("ffe8a0"),0,1)
func _tetera(p:Vector2,d:int,lv:int,t:int)->void:
	var j:=Vector2(0,-1 if lv>0 and t%(12-lv*3)<3 else 0);var c:=Color("cfd6e4");p+=j;draw_circle(p,10,Color("0c0616"));draw_circle(p,8.5,c);draw_circle(p+Vector2(-2.5*d,-3),3,Color.WHITE);draw_rect(Rect2(p+Vector2(-5,-10),Vector2(10,3)),Color("e0a838"));draw_circle(p+Vector2(0,-12),2,Color("e0a838"));draw_line(p+Vector2(8*d,1),p+Vector2(15*d,-6),Color("0c0616"),5.);draw_line(p+Vector2(7*d,1),p+Vector2(14*d,-6),c,3.);draw_arc(p+Vector2(-9*d,-1),5,PI*.5,PI*1.5,8,Color("e0a838"),2.) if d>0 else draw_arc(p+Vector2(9,-1),5,-PI*.5,PI*.5,8,Color("e0a838"),2.)
	T.s(self,"num",str(lv),p+Vector2(0,5),8,Color("c01838"),0)
	for i in lv:draw_line(p+Vector2((15+i*3)*d+sin(t*.2+i)*2,-9-i*3-(t+i*7)%9),p+Vector2((16+i*3)*d+sin(t*.2+i+1)*2,-13-i*3-(t+i*7)%9),Color(1,1,1,.7),1.)
