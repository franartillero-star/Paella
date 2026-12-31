class_name Efe extends Ent
## Efectos: particulas y estelas dibujadas al momento. bri = se suma a la luz (brillan)
const D:={chispa=14,humo=26,boom=34,aro=24,gota=26,polvo=20,zeta=40,tajo=16,txt=52,hojas=40,brillo=30,anillo=22,polvo2=30,luz=20,corazon=54,humito=34}
var k:=0;var txt:="";var col:=Color.WHITE;var ex:=0;var bri:=false;var lu:=0.;var lc:=Color(1,.8,.5);var B:=[];var giro:=0.;var se:=1.;var ra:=30.;var du:=16;var due:Heroe=null
func _init(kind:="",q:=Vector2.ZERO,s:="",c:=Color.WHITE)->void:
	t=kind;p=q;txt=s;col=c;y0=12;du=D.get(kind,20);bri=t in["chispa","boom","aro","tajo","brillo","anillo","luz"]
	match t:
		"chispa":lu=44.;for i in 9:B.append([Vector2.ZERO,Vector2.from_angle(randf()*TAU)*randf_range(1.2,3.6),randf_range(.6,1.)])
		"humo":for i in 7:B.append([Vector2(randf_range(-5,5),randf_range(-4,3)),Vector2.from_angle(randf()*TAU)*randf_range(.15,.6)+Vector2(0,-.25),randf_range(3.,6.)])
		"polvo":for i in 3:B.append([Vector2(randf_range(-4,4),randf_range(-2,1)),Vector2(randf_range(-.3,.3),-.12),randf_range(1.6,3.)])
		"humito":B.append([Vector2.ZERO,Vector2(randf_range(-.1,.1),-.22),2.2])
		"polvo2":for i in 12:var a:=TAU*i/12.;B.append([Vector2(cos(a)*8,sin(a)*5),Vector2(cos(a)*1.5,sin(a)*.95),randf_range(2.5,4.5)])
		"boom":lu=130.;lc=Color(1,.72,.38);for i in 16:B.append([Vector2.ZERO,Vector2.from_angle(randf()*TAU)*randf_range(1.,4.4)+Vector2(0,-1.2),randf_range(1.,3.)])
		"aro":lu=60.;lc=Color(.7,.95,1.);for i in 10:B.append([Vector2.from_angle(TAU*i/10.)*8.,Vector2.from_angle(TAU*i/10.)*randf_range(.7,1.4)+Vector2(0,-.4),1.])
		"gota":for i in 11:B.append([Vector2.ZERO,Vector2(randf_range(-1.6,1.6),randf_range(-3.2,-1.4)),randf_range(1.,2.)])
		"hojas":for i in 8:B.append([Vector2(randf_range(-6,6),randf_range(-8,0)),Vector2(randf_range(-1.5,1.5),randf_range(-1.8,-.4)),randf()*TAU])
		"brillo":for i in 8:B.append([Vector2(randf_range(-9,9),randf_range(-10,8)),Vector2(0,randf_range(-.7,-.2)),randf()])
func lw()->float:return 1.-float(k)/du
func upd()->void:
	k+=1;fin=k>=du
	if t=="txt":p.y-=.9*maxf(0.,1.-k/16.);return
	if t=="tajo" and due:p=due.p+Vector2(0,-13)
	for b in B:
		b[0]+=b[1]
		match t:
			"chispa":b[1]*=.84
			"humo","polvo","polvo2","humito":b[1]*=.92
			"boom":b[1]=b[1]*.93+Vector2(0,.11)
			"gota":b[1]+=Vector2(0,.24)
			"hojas":b[1]=b[1]*.95+Vector2(sin(k*.2+b[2])*.07,.07)
func _d(c:CanvasItem,q:Vector2,s:float,m:Color)->void:c.draw_rect(Rect2((q-Vector2(s,s)*.5).round(),Vector2(maxf(1.,roundf(s)),maxf(1.,roundf(s)))),m)
func dib(c:CanvasItem)->void:
	if SOM:return
	var u:=float(k)/du;var a:=1.-u
	match t:
		"txt":T.s(c,txt,p+Vector2(0,-2. if k<4 else 0.),Color(col.r,col.g,col.b,minf(1.,a*3.)),0)
		"tajo":_tajo(c)
		"chispa":
			if k<5:
				var r:float=[15.,19.,12.,6.,3.][k];for i in 4:var w:=Vector2.from_angle(i*PI/2+giro+.4);c.draw_colored_polygon(PackedVector2Array([p+w*r,p+w.orthogonal()*2.4,p-w.orthogonal()*2.4]),col*Color(1,.96,.8))
				c.draw_circle(p,5.-k*.8,Color.WHITE)
			for b in B:c.draw_line((p+b[0]).round(),(p+b[0]-b[1]*2.6).round(),Color(col.r,col.g*.86,col.b*.5,a*b[2]),1.)
		"corazon":
			var q:=(p+Vector2(sin(k*.13+p.x)*3.,-k*.45)).round();var m:=Color(1,.36,.45,minf(1.,a*2.5));for w in[[Rect2(-4,-3,3,3),m],[Rect2(1,-3,3,3),m],[Rect2(-4,-2,8,2),m],[Rect2(-3,0,6,1),m],[Rect2(-2,1,4,1),m],[Rect2(-1,2,2,1),m],[Rect2(-3,-2,1,1),Color(1,.85,.88,m.a)]]:c.draw_rect(Rect2(q+w[0].position,w[0].size),w[1])
		"humito":c.draw_circle(p+B[0][0],2.+u*4.,Color(.8,.8,.86,.34*a))
		"humo","polvo","polvo2":
			for b in B:
				var s:float=b[2]*(.6+u*1.1)*(1.-maxf(0.,u-.6)*2.);if s<.6:continue
				var q:Vector2=(p+b[0]).round();var g:=Color(.93,.90,.95,.62*a+.12)*col if t=="humo" else Color(.88,.80,.68,.55*a)
				c.draw_circle(q+Vector2(0,1),s,Color(g.r*.66,g.g*.62,g.b*.78,g.a));c.draw_circle(q,s*.88,g)
		"boom":
			if k<7:c.draw_circle(p,10.+k*4.2,Color(1,.95,.75,1.-k*.1));c.draw_circle(p,6.+k*2.6,Color.WHITE)
			c.draw_arc(p,14.+u*46.,0,TAU,40,Color(1,.65,.25,a*.8),3.*a+.5)
			for b in B:var m:=Color(1,.9,.5).lerp(Color(.9,.2,.1),u);m.a=minf(1.,a*1.6);_d(c,p+b[0],b[2]*(1.6-u),m)
		"aro":
			c.draw_arc(p,6.+sqrt(u)*30.,0,TAU,36,Color(col.r*.8,col.g,col.b,a),2.);c.draw_arc(p,3.+u*20.,0,TAU,30,Color(col.r*.7,col.g*.9,col.b,a*.5),1.)
			for b in B:_d(c,p+b[0],1.6,Color(1,1,1,a))
		"anillo":c.draw_arc(p,4.+sqrt(u)*ra,0,TAU,40,Color(col.r,col.g,col.b,a),2.)
		"gota":
			c.draw_set_transform(p,0.,Vector2(1.,.5));c.draw_arc(Vector2.ZERO,3.+u*17.,0,TAU,26,Color(.85,.97,1.,a*.8),1.5);c.draw_set_transform(Vector2.ZERO)
			for b in B:if b[0].y<2.:_d(c,p+b[0],b[2],Color(.80,.95,1.,minf(1.,a*1.6)))
		"hojas":for b in B:var q:Vector2=(p+b[0]).round();c.draw_rect(Rect2(q,Vector2(3,2) if int(k*.3+b[2])%2 else Vector2(2,3)),[Color("6cb048"),Color("94c850"),Color("3c8440")][int(b[2]*9)%3]*Color(1,1,1,minf(1.,a*2.)))
		"brillo":for b in B:var h:=sin(clampf(u*1.6-b[2]*.6,0.,1.)*PI);if h>.05:var q:Vector2=(p+b[0]).round();c.draw_line(q-Vector2(h*3,0),q+Vector2(h*3,0),col,1.);c.draw_line(q-Vector2(0,h*3),q+Vector2(0,h*3),col,1.)
		"zeta":cosa(c,"zeta",p+Vector2(sin(k*.12)*3,-k*.4),false,Color(1,1,1,a))
func _tajo(c:CanvasItem)->void: ## media luna que barre y se deshace
	var v:=clampf(float(k)/(du*.55),0.,1.);v=1.-(1.-v)*(1.-v);var ap:=1.30 if not ex else 2.6;var a1:=giro-ap*se;var a2:=giro+(-ap+2.*ap*v)*se;var d:=clampf(1.-(float(k)-du*.4)/(du*.6),0.,1.);if d<=0.:return
	var co:=lerpf(a1,a2,1.-d);var N:=14;var P:=PackedVector2Array();var Q:=PackedVector2Array();var K_:=PackedColorArray();var esc:=Vector2(1.,.80)
	for i in N+1:
		var h:=float(i)/N;var an:=lerpf(co,a2,h);var g:=sin(h*PI*.62+.10)*ra*.42*(.4+.6*d);var w:=Vector2.from_angle(an)
		P.append(p+w*(ra+3.)*esc);Q.append(p+w*maxf(4.,ra+3.-g)*esc);K_.append(Color(col.r,col.g,col.b,h*h*.95*d))
	for i in N:
		if P[i].distance_squared_to(P[i+1])<.3:continue
		c.draw_primitive(PackedVector2Array([P[i],P[i+1],Q[i+1],Q[i]]),PackedColorArray([K_[i],K_[i+1],Color(K_[i+1].r*.5,K_[i+1].g*.6,K_[i+1].b,0.),Color(K_[i].r*.5,K_[i].g*.6,K_[i].b,0.)]),PackedVector2Array([Vector2.ZERO,Vector2.ZERO,Vector2.ZERO,Vector2.ZERO]))
	c.draw_polyline(P,Color(1,1,1,.85*d),1.)
