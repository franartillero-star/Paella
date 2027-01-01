class_name Mini extends Control
## Cosas que hacer en los sitios: juegos cortos de un minuto. Se juega con un dedo, o con la direccion y el boton de atacar
var j:Node;var act:=false;var q:="";var mo:="";var n:=0;var pts:=0;var o:={};var ap:=false;var dp:=Vector2.ZERO;var hay:=false;var pb:=65535;var fin_:=0;var eti:="";var gan:=0
const JU:={ ## juego: [modo, titulo, que hay que hacer, puntos para ganar, duros]
patos=["patos","TIRO AL PATO","Toca los patos. Los dorados valen por tres.",9,16],dardos=["dardos","DARDOS","Toca para fijar a lo ancho y otra vez para fijar a lo alto.",70,14],cafe=["punto","EL CAFÉ PERFECTO","Toca cuando la aguja pase por lo verde.",4,10],
martillo=["punto","EL MARTILLO","Toca cuando la aguja pase por lo verde.",4,10],afeitado=["punto","UN AFEITADO SIN CORTES","Toca cuando la aguja pase por lo verde.",4,10],te=["llena","TÉ DESDE ARRIBA","Mantén pulsado para echar. Suelta en la raya dorada.",3,12],churros=["vuelta","CHURROS EN SU PUNTO","Saca cada churro cuando esté dorado. Ni crudo ni negro.",9,12],
sardinas=["vuelta","ESPETO DE SARDINAS","Saca cada sardina cuando esté dorada. Ni cruda ni negra.",9,12],compra=["cae","LA COMPRA AL VUELO","Mueve la cesta. Fruta sí, zapatos no.",14,12],baile=["ritmo","EL BAILE","Toca cada color cuando llegue a la raya.",24,14],uvas=["uvas","LAS DOCE UVAS","Una uva por campanada. Ni antes ni después.",9,20],
timbres=["simon","EL PORTERO AUTOMÁTICO","Repite los timbres en el mismo orden.",5,12],azulejos=["pares","PAREJAS DE AZULEJOS","Busca las seis parejas antes de que se acabe el tiempo.",6,14],pulso=["pulso","UN PULSO CON ABDEL","Toca lo más rápido que puedas.",1,10],pan=["vuelta","EL PAN EN SU PUNTO","Saca cada pan cuando esté dorado. Ni crudo ni negro.",9,12],croquetas=["vuelta","LAS CROQUETAS DE REMEDIOS","Saca cada croqueta cuando esté dorada. Te está mirando.",9,12],venda=["punto","LA VENDA","Toca cuando la aguja pase por lo verde. Con cuidado.",4,10],reloj=["punto","PONER EN HORA","Toca cuando la aguja pase por lo verde.",4,10],tuerca=["punto","APRETAR LA TUERCA","Toca cuando la aguja pase por lo verde.",4,10],
telas=["pares","PAREJAS DE TELAS","Busca las seis parejas antes de que se acabe el tiempo.",6,14],goteras=["cae","LAS GOTERAS DEL 3º","Que no caiga una gota al suelo. Los calcetines, mejor no.",16,12],tombola=["tombola","LA TÓMBOLA","Siempre toca. Otra cosa es el qué.",0,0]}
const CO:=[Color("e85848"),Color("f0c040"),Color("48b070"),Color("4a90d8")]
func _ready()->void:set_anchors_preset(PRESET_FULL_RECT);mouse_filter=MOUSE_FILTER_IGNORE;visible=false
func abre(k:String)->void:
	if act or not JU.has(k):return
	q=k;mo=JU[k][0];act=true;visible=true;n=0;pts=0;pb=65535;ap=false;hay=false;fin_=0;eti="";o={k=0};Snd.sfx("menu");j.mando.off();j.cambia_ocu()
	match mo:
		"patos":o.p=[];o.t=26*60;o.c=Vector2(size.x*.5,90.);o.b=14
		"dardos":o.f=0;o.x=0.;o.y=0.;o.r=3;o.d=[]
		"punto":_zona()
		"llena":o.v=[0.,0.,0.];o.i=0;o.m=[randf_range(.62,.86),randf_range(.62,.86),randf_range(.62,.86)];o.ok=[0,0,0]
		"vuelta":o.c=[];for i in 4:o.c.append([randf_range(-120.,0.),0]);o.t=40*60
		"cae":o.x=size.x*.5;o.f=[];o.t=34*60
		"ritmo":
			o.L=[];var b:=26.;var t:=150.;for i in 34:o.L.append([t,randi()%4,0]);t+=b*(1. if i%4==3 else(.5 if i%7==5 else 1.))*1.15
			o.h=0;o.r=0
		"uvas":o.L=[];for i in 12:o.L.append([170.+i*84.,0]) 
		"simon":o.s=[randi()%6];o.i=0;o.e=0;o.t=0;o.l=-1
		"pares":
			var a:=[0,0,1,1,2,2,3,3,4,4,5,5];a.shuffle();o.a=a;o.v=[];o.h=[];for i in 12:o.h.append(false)
			o.t=42*60;o.w=0;o.s=0
		"pulso":o.v=.5;o.r=0
		"tombola":o.a=0.;o.v=randf_range(.34,.52);o.p=-1
func _zona()->void:o.z=randf_range(.22,.78);o.an=maxf(.05,.15-.018*float(o.k));o.v=.011+.0024*float(o.k);o.a=0.;o.s=1.
func toca(e:InputEvent)->void:
	if e is InputEventScreenTouch:
		ap=e.pressed;dp=e.position
		if e.pressed:
			if dp.x>size.x-62. and dp.y<24. and n>15:cierra();return
			hay=true
	elif e is InputEventScreenDrag:dp=e.position
func cierra()->void:
	act=false;visible=false;ap=false;j.cambia_ocu()
	if j.charla:j.charla.tras("tras_mini",130)
func gana_(si:bool,tx:String)->void:
	if fin_>0:return
	fin_=1;eti=tx;Snd.sfx("victoria_c" if si else "no");var ve:=int(j.est.fl.get("mj_"+q,0)) if j.est else 0;gan=0
	if si and JU[q][4]>0:gan=maxi(2,int(JU[q][4])/(1+mini(ve,5)));if j.m.map:j.m.pide(["gana",q,gan])
	var yo:Heroe=j.m.yo
	if yo:yo.gesto("vic" if si else "que");if si and mo in["punto","llena","vuelta"]:yo.cura(6.)
func _physics_process(_d:float)->void:
	if not act:return
	n+=1;queue_redraw();var b:=G.bits();var p:=b&~pb;pb=b;var bt:=ap or b&G.ATQ>0;var to:=hay or p&G.ATQ>0;var de:=hay;hay=false
	if p&G.MEN:cierra();return
	if fin_>0:
		fin_+=1;if fin_>40 and to:cierra()
		return
	if n<40:return
	var ej:=G.eje() if not ap else Vector2.ZERO
	match mo:
		"patos":
			o.t-=1;o.c=(o.c+ej*3.4).clamp(Vector2(20,40),Vector2(size.x-20,150))
			if n%26==0:var f:=randi()%3;var s:=1. if f%2 else -1.;o.p.append([-20. if s>0. else size.x+20.,f,s*randf_range(1.1,2.1)*(1.+f*.16),randf()<.14,0])
			for x in o.p:x[0]+=x[2] if x[4]==0 else 0.;if x[4]>0:x[4]+=1
			if to and o.b>0:
				if de:o.c=dp
				o.b-=1;Snd.sfx("garbanzo");o.k=6
				for x in o.p:
					if x[4]==0 and Vector2(x[0],66.+x[1]*30.).distance_to(o.c)<15.:x[4]=1;pts+=3 if x[3] else 1;Snd.sfx("tin");break
			o.k=maxi(0,int(o.k)-1);o.p=o.p.filter(func(x):return x[4]<18 and x[0]>-40. and x[0]<size.x+40.)
			if o.t<=0 or o.b<=0 and o.k==0:gana_(pts>=JU[q][3],"%d puntos"%pts)
		"dardos":
			var v:=sin(n*(.055+.01*(3-int(o.r))));if o.f==0:o.x=v*46.
			elif o.f==1:o.y=v*46.
			if to:
				Snd.sfx("tac");o.f+=1
				if o.f==2:
					var d:=Vector2(o.x,o.y).length();var g:=50 if d<5. else(30 if d<14. else(20 if d<27. else(10 if d<42. else 0)));pts+=g;o.d.append([Vector2(o.x,o.y),g]);o.r-=1;o.f=0;Snd.sfx("lanza");n=40
					if o.r<=0:gana_(pts>=JU[q][3],"%d puntos"%pts)
		"punto":
			o.a+=o.v*o.s;if o.a>1. or o.a<0.:o.s=-o.s;o.a=clampf(o.a,0.,1.)
			if to:
				var ok:bool=absf(o.a-o.z)<o.an;pts+=int(ok);o.k+=1;Snd.sfx("tin" if ok else "no");o.u=[n,ok]
				if o.k>=6:gana_(pts>=JU[q][3],"%d de 6"%pts)
				else:_zona()
		"llena":
			var i:int=o.i
			if bt:
				o.v[i]=minf(1.08,o.v[i]+.0042+.0075*o.v[i]);o.w=true;if n%7==0:Snd.sfx("agua",-14.,1.3)
			elif o.get("w",false):
				o.w=false;if o.v[i]>.2:var d:=absf(o.v[i]-o.m[i]);o.ok[i]=1 if d<.055 else 2;pts+=int(d<.055);Snd.sfx("tin" if d<.055 else "no");o.i+=1
			if i<3 and o.v[i]>1.05:o.ok[i]=2;o.w=false;o.i+=1;Snd.sfx("chapuzon",-8.)
			if o.i>=3:gana_(pts>=JU[q][3]-1,["Todo fuera","Uno de tres","Dos de tres","Los tres, clavados"][pts])
		"vuelta":
			o.t-=1;var se:=-1
			if to:
				if de:for i in 4:if absf(dp.x-_cx(i))<26.:se=i
				if not de:se=int(o.get("s",0))
			if p&G.DER:o.s=(int(o.get("s",0))+1)%4
			if p&G.IZQ:o.s=(int(o.get("s",0))+3)%4
			for i in 4:
				var c:Array=o.c[i];c[0]+=.62+.07*i+.0002*n
				if se==i and c[0]>12.:
					var ok:bool=c[0]>104. and c[0]<150.;pts+=int(ok);c[1]=12 if ok else -12;c[0]=randf_range(-46.,-6.);Snd.sfx("come" if ok else "no")
				elif c[0]>196.:c[0]=randf_range(-46.,-6.);c[1]=-12;Snd.sfx("mecha",-8.)
				c[1]-=signi(c[1])
			if o.t<=0 or pts>=JU[q][3]+4:gana_(pts>=JU[q][3],"%d en su punto"%pts)
		"cae":
			o.t-=1;o.x=clampf(lerpf(o.x,dp.x,.3) if ap else o.x+ej.x*4.2,30.,size.x-30.)
			if n%maxi(16,34-n/120)==0:o.f.append([randf_range(40.,size.x-40.),24.,randi()%6,randf_range(1.2,1.9)+n*.0006])
			for x in o.f:
				x[1]+=x[3]
				if x[1]>142. and x[1]<152. and absf(x[0]-o.x)<22.:
					if x[2]==5:pts=maxi(0,pts-3);Snd.sfx("no")
					else:pts+=1;Snd.sfx("coge",-6.)
					x[1]=999.
			o.f=o.f.filter(func(x):return x[1]<190.)
			if o.t<=0:gana_(pts>=JU[q][3],"%d piezas"%pts)
		"ritmo":
			var ca:=-1
			if to:
				if de:ca=clampi(int((dp.x-(size.x*.5-88.))/44.),0,3)
			for z in[[G.IZQ,0],[G.ABA,1],[G.ARR,2],[G.DER,3]]:if p&z[0]:ca=z[1]
			if ca>=0:
				var m=null
				for x in o.L:if x[1]==ca and x[2]==0 and absf(x[0]-(n-40))<11.:m=x;break
				if m:m[2]=1;pts+=1;o.r+=1;Snd.sfx("palma",-4.);o.h=ca+1;o.hn=n
				else:o.r=0
			for x in o.L:if x[2]==0 and n-40>x[0]+12.:x[2]=2;o.r=0
			if n-40>o.L[-1][0]+50.:gana_(pts>=JU[q][3],"%d de %d pasos"%[pts,o.L.size()])
		"uvas":
			var t_:=n-40
			for x in o.L:if int(x[0])==t_:Snd.sfx("tin",2.,.5);o.c=n
			if to:
				var m=null
				for x in o.L:if x[1]==0 and absf(x[0]-t_)<17.:m=x;break
				if m:m[1]=1;pts+=1;Snd.sfx("come")
				else:Snd.sfx("no",-8.)
			for x in o.L:if x[1]==0 and t_>x[0]+17.:x[1]=2
			if t_>o.L[-1][0]+40.:gana_(pts>=JU[q][3],"%d uvas. ¡FELIZ AÑO!"%pts if pts>=JU[q][3] else "%d uvas y mucha tos"%pts)
		"simon":
			o.t+=1
			if o.e==0:
				var pa:int=o.t/26;o.l=o.s[pa] if pa<o.s.size() and o.t%26<17 else -1;if pa<o.s.size() and o.t%26==1:Snd.sfx("tin",-2.,.7+.13*o.s[pa])
				if pa>=o.s.size():o.e=1;o.i=0;o.t=0
			else:
				var b_:=-1;o.l=-1 if o.t>12 else o.l
				if to and de:for i in 6:if Rect2(_tb(i)-Vector2(26,14),Vector2(52,28)).has_point(dp):b_=i
				if to and not de:b_=int(o.get("c",0))
				if p&G.DER:o.c=(int(o.get("c",0))+1)%6
				if p&G.IZQ:o.c=(int(o.get("c",0))+5)%6
				if p&(G.ABA|G.ARR):o.c=(int(o.get("c",0))+3)%6
				if b_>=0:
					o.l=b_;o.t=0;Snd.sfx("tin",-2.,.7+.13*b_)
					if b_!=o.s[o.i]:Snd.sfx("no");gana_(pts>=JU[q][3],"%d pisos seguidos"%pts)
					else:
						o.i+=1
						if o.i>=o.s.size():pts+=1;o.s.append(randi()%6);o.e=0;o.t=-26;if pts>=9:gana_(true,"¡Todo el bloque despierto!")
		"pares":
			o.t-=1
			if p&G.DER:o.s=(int(o.s)+1)%12
			if p&G.IZQ:o.s=(int(o.s)+11)%12
			if p&G.ABA:o.s=(int(o.s)+6)%12
			if p&G.ARR:o.s=(int(o.s)+6)%12
			if o.w>0:
				o.w-=1;if o.w==0:o.v=[]
			elif to:
				var i:int=int(o.s);if de:i=-1;for k in 12:if Rect2(_ta(k)-Vector2(20,22),Vector2(40,44)).has_point(dp):i=k
				if i>=0 and not o.h[i] and not i in o.v:
					o.v.append(i);Snd.sfx("clic")
					if o.v.size()==2:
						if o.a[o.v[0]]==o.a[o.v[1]]:o.h[o.v[0]]=true;o.h[o.v[1]]=true;pts+=1;o.v=[];Snd.sfx("tin")
						else:o.w=38
			if pts>=6:gana_(true,"¡Todas! Y sobran %d segundos"%int(o.t/60))
			elif o.t<=0:gana_(false,"%d parejas"%pts)
		"pulso":
			o.v-=.0022+.0006*absf(sin(n*.03))*2.+n*.0000022;if to:o.v+=.021;Snd.sfx("tac",-14.,1.+o.v)
			if o.v>=1.:pts=1;gana_(true,"¡Le habéis ganado a Abdel!")
			elif o.v<=0.:gana_(false,"Abdel ni ha soltado el trapo.")
		"tombola":
			o.a+=o.v;o.v*=.987
			if o.v<.002 and o.p<0:
				var i:=posmod(int(floorf(-o.a/(TAU/8.))),8);o.p=i;var D:Array=[["Un peine. Para José no es.",0],["¡20 duros!",20],["Un pato de goma.",0],["¡8 duros!",8],["Una foto firmada de nadie.",0],["¡35 duros!",35],["Un peluche tuerto.",0],["¡12 duros!",12]][i]
				if D[1]>0:j.m.pide(["gana",q,D[1]])
				gana_(D[1]>0,D[0])
func _cx(i:int)->float:return size.x*.5+(i-1.5)*58.
func _tb(i:int)->Vector2:return Vector2(size.x*.5+(i%3-1)*62.,76.+int(i/3)*40.)
func _ta(i:int)->Vector2:return Vector2(size.x*.5+(i%6-2.5)*46.,72.+int(i/6)*52.)
func _bola(c:Vector2,r:float,m:Color)->void:draw_circle(c+Vector2(0,1.2),r,Color(0,0,0,.35));draw_circle(c,r,m.darkened(.28));draw_circle(c-Vector2(r*.10,r*.14),r*.86,m);draw_circle(c-Vector2(r*.34,r*.38),r*.24,Color(1,1,1,.55))
func _estampa(c:Vector2)->void: ## lo que se esta haciendo, arriba de la aguja
	var k:float=float(pts)/6.;var g:=Color("20202c")
	match q:
		"venda":
			draw_line(c+Vector2(-46,6),c+Vector2(34,2),Color("d89a74"),20.);draw_circle(c+Vector2(40,1),13.,Color("d89a74"))
			for i in 4:draw_line(c+Vector2(44,-8+i*5),c+Vector2(60-absf(i-1.5)*4.,-11+i*7),Color("d89a74"),5.5)
			for i in int(round(k*9.)):draw_line(c+Vector2(-36+i*7,-8),c+Vector2(-31+i*7,17),Color("f4f0e4") if i%2 else Color("e0dccc"),8.)
			if pts<6:_bola(c+Vector2(-32+k*63,-10),8.,Color("f4f0e4"))
		"reloj":
			_bola(c,25.,Color("c89030"));draw_circle(c,21.,Color("f8f0dc"))
			for i in 12:var a:=i*TAU/12.;draw_line(c+Vector2(cos(a),sin(a))*17.,c+Vector2(cos(a),sin(a))*20.,g,1.6)
			var h:=-PI*.5+k*TAU;draw_line(c,c+Vector2(cos(h),sin(h))*15.,g,2.);h=-PI*.5+k*TAU/12.+2.;draw_line(c,c+Vector2(cos(h),sin(h))*9.,g,3.);draw_circle(c,2.4,Color("b04038"))
		"tuerca":
			var a:=k*TAU*.9+(sin(n*.3)*.05 if o.has("u") and n-o.u[0]<20 else 0.);var H:=PackedVector2Array()
			for i in 6:H.append(c+Vector2(cos(a+i*TAU/6.),sin(a+i*TAU/6.))*17.)
			var v:=Vector2(cos(a+.52),sin(a+.52));draw_line(c+v*16.,c+v*74.,Color("70788c"),9.);draw_line(c+v*18.,c+v*73.,Color("a8b0c4"),4.);draw_circle(c,23.,Color("8890a4"));draw_colored_polygon(H,Color("d8a840"));draw_circle(c,8.,g);draw_arc(c,23.,0,TAU,26,Color("c4ccdc"),1.5)
		"cafe":
			draw_rect(Rect2(c+Vector2(-34,-24),Vector2(68,18)),Color("b83c34"));draw_rect(Rect2(c+Vector2(-34,-24),Vector2(68,5)),Color("e06050"));draw_rect(Rect2(c+Vector2(-8,-6),Vector2(16,6)),Color("a8b0c4"));draw_rect(Rect2(c+Vector2(-15,6),Vector2(30,18)),Color("f4f0e4"));draw_arc(c+Vector2(17,14),6.,-1.5,1.5,10,Color("f4f0e4"),2.6)
			draw_rect(Rect2(c+Vector2(-13,22-k*14.),Vector2(26,k*14.)),Color("5c3420"));draw_rect(Rect2(c+Vector2(-13,21-k*14.),Vector2(26,2.5)),Color("d8a060"));if pts<6 and n%40<26:draw_line(c+Vector2(0,0),c+Vector2(0,20),Color("6c3c20"),2.4)
		"martillo":
			draw_line(c+Vector2(0,26),c+Vector2(0,-24),Color("3c4458"),16.);for i in 6:draw_rect(Rect2(c+Vector2(-5,18-i*8),Vector2(10,6)),Color("f4c040") if i<pts else Color("20283c"))
			_bola(c+Vector2(0,-26),7.,Color("f0c040"));var z:=c+Vector2(44,16);var a:=-.5 if o.has("u") and n-o.u[0]<16 else -1.5;draw_line(z,z+Vector2(cos(a+PI),sin(a+PI))*-34.,Color("a87040"),4.);draw_circle(z+Vector2(cos(a+PI),sin(a+PI))*-34.,9.,Color("c84838"))
		"afeitado":
			_bola(c+Vector2(0,2),25.,Color("d89a74"));for i in 9:var a:=.25+i*.33;if i>=pts*1.5:draw_circle(c+Vector2(cos(a)*19.,2+sin(a)*20.),7.,Color("f8f8f4"))
			draw_line(c+Vector2(-12,-4),c+Vector2(-5,-4),g,2.4);draw_line(c+Vector2(5,-4),c+Vector2(12,-4),g,2.4);draw_arc(c+Vector2(0,7),6.,.3,2.8,8,Color("903c34"),2.);var w:=c+Vector2(34+sin(n*.06)*5.,4);draw_line(w,w+Vector2(20,16),Color("20202c"),5.);draw_line(w,w+Vector2(-6,-16),Color("c8d0e0"),5.)
func _draw()->void:
	if not act:return
	var V:=size;draw_rect(Rect2(-60,-10,V.x+120,V.y+20),Color(.03,.03,.08,.66));var J:Array=JU[q];var K:=Rect2(V.x*.5-158,22,316,142);T.marco(self,K,Color("232b40"),T.ORO);T.h(self,J[1],Vector2(V.x*.5,15),T.ORO,0,15.)
	T.s(self,"SALIR",Vector2(V.x-8,13),Color(1,1,1,.75),1)
	match mo:
		"patos":
			draw_rect(Rect2(K.position+Vector2(4,16),Vector2(308,118)),Color("2c5a8c"));for f in 3:var y:=82.+f*30.;for i in 15:draw_circle(Vector2(K.position.x+18.+i*20.+sin(n*.04+f)*3.,y),11.,Color("2f7fb0") if f%2 else Color("3a94c4"))
			for x in o.p:
				if x[0]<K.position.x+12 or x[0]>K.end.x-12:continue
				var c:=Vector2(x[0],66.+x[1]*30.+sin(n*.1+x[0]*.05)*1.5+x[4]*2.);var m:=Color("ffd34a") if not x[3] else Color("ffb000");var s:=signf(x[2]);draw_circle(c,9.,m.darkened(.15));draw_circle(c-Vector2(0,1),8.,m);_bola(c+Vector2(s*7.,-9.),5.6,m);draw_colored_polygon(PackedVector2Array([c+Vector2(s*12,-11),c+Vector2(s*18,-8),c+Vector2(s*12,-7)]),Color("f08030"));draw_circle(c+Vector2(s*8.5,-10.5),1.2,Color.BLACK);if x[3]:draw_arc(c,13.,0,TAU,20,Color(1,1,.7,.7),1.)
			var r:float=8.+o.k;draw_arc(o.c,r,0,TAU,24,Color.WHITE,1.4);draw_line(o.c-Vector2(r+4,0),o.c-Vector2(r-4,0),Color.WHITE,1.4);draw_line(o.c+Vector2(r+4,0),o.c+Vector2(r-4,0),Color.WHITE,1.4);draw_line(o.c-Vector2(0,r+4),o.c-Vector2(0,r-4),Color.WHITE,1.4);draw_line(o.c+Vector2(0,r+4),o.c+Vector2(0,r-4),Color.WHITE,1.4)
			_pie("CORCHOS %d"%o.b,"PATOS %d"%pts,o.t/1560.)
		"dardos":
			var c:=Vector2(V.x*.5-40,92);for i in 5:draw_circle(c,[54.,42.,27.,14.,5.][i],[Color("2a2a34"),Color("e8dcc0"),Color("2c8450"),Color("e8dcc0"),Color("d03c34")][i])
			for i in 12:draw_line(c+Vector2.from_angle(i*TAU/12.)*14.,c+Vector2.from_angle(i*TAU/12.)*42.,Color(0,0,0,.3),1.)
			for d in o.d:draw_circle(c+d[0],2.6,Color("f0c040"));draw_line(c+d[0],c+d[0]+Vector2(7,-9),Color("f0f0f0"),1.6)
			if fin_==0:draw_line(c+Vector2(o.x,-54),c+Vector2(o.x,54),Color(1,.9,.3,.9),1.4);if o.f==1:draw_line(c+Vector2(-54,o.y),c+Vector2(54,o.y),Color(1,.9,.3,.9),1.4)
			for i in o.d.size():T.s(self,"Dardo %d: %d"%[i+1,o.d[i][1]],Vector2(V.x*.5+44,64+i*16),T.CRE)
			T.s(self,"Hay que llegar a %d"%J[3],Vector2(V.x*.5+44,122),T.GRI)
		"punto":
			_estampa(Vector2(V.x*.5,62))
			var R:=Rect2(V.x*.5-130,104,260,18);draw_rect(R.grow(2),Color.BLACK);draw_rect(R,Color("b04038"));draw_rect(Rect2(R.position.x+R.size.x*(o.z-o.an*1.9),R.position.y,R.size.x*o.an*3.8,18).intersection(R),Color("e0a030"));draw_rect(Rect2(R.position.x+R.size.x*(o.z-o.an),R.position.y,R.size.x*o.an*2.,18).intersection(R),Color("48b060"));draw_rect(Rect2(R.position,Vector2(260,6)),Color(1,1,1,.16))
			var x:float=R.position.x+R.size.x*o.a;draw_colored_polygon(PackedVector2Array([Vector2(x,102),Vector2(x-6,92),Vector2(x+6,92)]),Color.WHITE);draw_line(Vector2(x,102),Vector2(x,124),Color.WHITE,2.)
			if o.has("u") and n-o.u[0]<34:T.h(self,"¡CLAVADO!" if o.u[1] else "UY…",Vector2(V.x*.5+88,66),Color("80f0a0") if o.u[1] else Color("ff9080"),0,15.)
			for i in 6:draw_circle(Vector2(V.x*.5-50+i*20,141),5.,Color("48b060") if i<pts else(Color("804038") if i<o.k else Color(1,1,1,.18)))
		"llena":
			for i in 3:
				var c:=Vector2(V.x*.5+(i-1)*72.,134.);var h:=62.;var v:float=minf(1.,o.v[i]);draw_rect(Rect2(c-Vector2(17,h),Vector2(34,h)),Color(1,1,1,.14));draw_rect(Rect2(c-Vector2(15,v*h),Vector2(30,v*h)),Color("b86a20"));draw_rect(Rect2(c-Vector2(15,v*h),Vector2(30,3)),Color("f0d890"));draw_line(c-Vector2(17,h),c-Vector2(17,0),Color(1,1,1,.7),1.6);draw_line(c+Vector2(17,-h),c+Vector2(17,0),Color(1,1,1,.7),1.6);draw_line(c-Vector2(17,0),c+Vector2(17,0),Color(1,1,1,.7),2.)
				draw_line(c+Vector2(-21,-h*o.m[i]),c+Vector2(21,-h*o.m[i]),T.ORO,2.);if o.ok[i]>0:T.s(self,"BIEN" if o.ok[i]==1 else "UY",c+Vector2(0,15),Color("80f0a0") if o.ok[i]==1 else Color("ff9080"),0)
				if i==o.i and o.get("w",false):draw_line(c-Vector2(0,104),c-Vector2(0,v*h),Color("c87828"),2.6)
				if i==o.i:_bola(c-Vector2(8,106),9.,Color("b0b8c8"));draw_line(c-Vector2(2,106),c-Vector2(-2,102),Color("b0b8c8"),3.)
		"vuelta":
			draw_rect(Rect2(K.position+Vector2(20,44),Vector2(276,70)),Color("2a2226"));draw_rect(Rect2(K.position+Vector2(26,50),Vector2(264,58)),Color("c89030") if q in["churros","croquetas"] else Color("50302a"))
			for i in 4:
				var c:=Vector2(_cx(i),101.);var x:Array=o.c[i];var u:=clampf(x[0]/196.,0.,1.);var m:=Color("f0e0b0").lerp(Color("d88a28"),clampf(x[0]/118.,0.,1.)).lerp(Color("20140e"),clampf((x[0]-146.)/44.,0.,1.))
				if x[0]>0.:
					if q=="croquetas":for k in 5:draw_circle(c+Vector2(-12+k*6,0),7.,m)
					elif q=="pan":
						for k in 7:draw_circle(c+Vector2(-18+k*6,0),9.-absf(k-3.)*1.1,m)
						for k in 3:draw_line(c+Vector2(-12+k*10,-5),c+Vector2(-7+k*10,4),m.darkened(.3),1.8)
					elif q=="churros":for k in 9:var a:=k*.55;draw_circle(c+Vector2(cos(a)*15.,sin(a)*11.),5.,m)
					else:draw_colored_polygon(PackedVector2Array([c+Vector2(-20,0),c+Vector2(-6,-7),c+Vector2(12,-5),c+Vector2(20,-9),c+Vector2(18,0),c+Vector2(20,9),c+Vector2(12,5),c+Vector2(-6,7)]),m.lerp(Color("a8b8c8"),.35*(1.-u)));draw_circle(c+Vector2(-13,-1),1.4,Color.BLACK)
					if fmod(n*.05+i,1.)<.5:draw_circle(c+Vector2(randf_range(-16,16),randf_range(-10,10)),1.6,Color(1,1,.8,.6))
				draw_rect(Rect2(c.x-20,140,40,5),Color(0,0,0,.6));draw_rect(Rect2(c.x-20+40*.53,140,40*.235,5),Color("48b060"));draw_rect(Rect2(c.x-20+40*u-1,138,2,9),Color.WHITE)
				if x[1]!=0:T.s(self,"¡BIEN!" if x[1]>0 else "¡NO!",c+Vector2(0,-30),Color("80f0a0") if x[1]>0 else Color("ff9080"),0)
				if not G.used_touch and i==int(o.get("s",0)):draw_rect(Rect2(c-Vector2(27,22),Vector2(54,44)),T.ORO,false,1.4)
			_pie("EN SU PUNTO %d"%pts,"HACEN FALTA %d"%J[3],o.t/2400.)
		"cae":
			for x in o.f:
				if x[1]<50. or x[1]>150.:continue
				var c:=Vector2(x[0],x[1])
				if q=="goteras" and x[2]!=5:_bola(c,5.5,Color("60b8f0"));draw_colored_polygon(PackedVector2Array([c+Vector2(-4,-4),c+Vector2(4,-4),c+Vector2(0,-13)]),Color("60b8f0"))
				elif x[2]==5:draw_rect(Rect2(c-Vector2(9,3),Vector2(18,7)),Color("6a4030"));draw_rect(Rect2(c-Vector2(9,9),Vector2(8,8)),Color("6a4030"))
				else:_bola(c,8.,[Color("f08828"),Color("d83c34"),Color("70b840"),Color("f0d040"),Color("8848a8")][x[2]]);draw_line(c-Vector2(0,8),c-Vector2(-2,12),Color("406830"),1.8)
			var b_:=Vector2(o.x,152.)
			if q=="goteras":draw_colored_polygon(PackedVector2Array([b_+Vector2(-18,-11),b_+Vector2(18,-11),b_+Vector2(13,9),b_+Vector2(-13,9)]),Color("3c7cb8"));draw_rect(Rect2(b_+Vector2(-20,-13),Vector2(40,4)),Color("70b0e0"));draw_arc(b_+Vector2(0,-11),17.,PI,TAU,14,Color("c0c8d8"),1.4);draw_line(b_+Vector2(-11,-6),b_+Vector2(-8,6),Color(1,1,1,.35),2.5)
			else:
				draw_colored_polygon(PackedVector2Array([b_+Vector2(-22,-9),b_+Vector2(22,-9),b_+Vector2(17,8),b_+Vector2(-17,8)]),Color("b07838"))
				for i in 4:draw_line(b_+Vector2(-20+i*.8,-6+i*4),b_+Vector2(20-i*.8,-6+i*4),Color("805020"),1.)
			_pie(("GOTAS %d" if q=="goteras" else "CESTA %d")%pts,"HACEN FALTA %d"%J[3],o.t/2040.,34.)
		"ritmo":
			var x0:=V.x*.5-88.
			for i in 4:draw_rect(Rect2(x0+i*44.+1,38,42,112),Color(CO[i],.10));draw_rect(Rect2(x0+i*44.+3,134,38,8),Color(CO[i],.9 if o.h==i+1 and n-int(o.get("hn",0))<8 else .35));T.s(self,["◀","▼","▲","▶"][i] if not G.used_touch else "",Vector2(x0+i*44.+22,158),CO[i],0)
			for x in o.L:
				var y:float=138.-(x[0]-(n-40))*1.35;if y<40. or y>152. or x[2]==1:continue
				_bola(Vector2(x0+x[1]*44.+22.,y),9.,CO[x[1]] if x[2]==0 else Color(.4,.4,.45))
			T.s(self,"PASOS %d"%pts,Vector2(x0-8,60),T.CRE,1);if o.r>3:T.h(self,"x%d"%o.r,Vector2(x0+196.,62),T.ORO,-1,15.)
		"uvas":
			var c:=Vector2(V.x*.5-70,92);draw_circle(c,46.,Color("e8dcc0"));draw_arc(c,46.,0,TAU,40,T.ORO,3.);for i in 12:draw_circle(c+Vector2.from_angle(i*TAU/12.)*38.,2.,Color("303040"))
			var t_:=n-40;var h:=0;for x in o.L:h+=int(t_>=x[0])
			draw_line(c,c+Vector2(0,-30),Color("303040"),3.);draw_line(c,c+Vector2.from_angle(-PI/2.+TAU*h/12.)*36.,Color("a03030"),2.)
			if o.has("c") and n-o.c<20:draw_arc(c,46.+(n-o.c)*1.6,0,TAU,40,Color(1,.9,.5,1.-(n-o.c)/20.),2.)
			var pr:=999.;for x in o.L:if x[1]==0:pr=x[0]-t_;break
			if pr<84.:draw_arc(Vector2(V.x*.5+60,86),16.+maxf(0.,pr)*.5,0,TAU,40,Color(1,1,1,.8),1.6)
			_bola(Vector2(V.x*.5+60,86),15.,Color("90c850"));T.s(self,"%d UVAS"%pts,Vector2(V.x*.5+60,124),T.CRE,0);for i in 12:draw_circle(Vector2(V.x*.5-4+i*11.,146),3.6,Color("90c850") if o.L[i][1]==1 else(Color("804038") if o.L[i][1]==2 else Color(1,1,1,.2)))
		"simon":
			for i in 6:
				var c:=_tb(i);var on:bool=o.l==i;T.caja(self,Rect2(c-Vector2(26,15),Vector2(52,30)),Color("ffe090") if on else Color("465068"),T.ORO if on or not G.used_touch and i==int(o.get("c",0)) else Color("8894a8"));T.s(self,["1º A","1º B","2º A","2º B","3º A","ÁTICO"][i],c+Vector2(0,4),Color("2a2030") if on else T.CRE,0)
			T.s(self,"Escucha…" if o.e==0 else "Te toca",Vector2(V.x*.5,50),T.GRI if o.e==0 else Color("80f0a0"),0);T.s(self,"SEGUIDOS %d de %d"%[pts,J[3]],Vector2(V.x*.5,154),T.CRE,0)
		"pares":
			for i in 12:
				var c:=_ta(i);var ve:bool=o.h[i] or i in o.v;var R:=Rect2(c-Vector2(19,21),Vector2(38,42));T.caja(self,R,Color("f0ead8") if ve else Color("2c5a80"),Color("80f0a0") if o.h[i] else(T.ORO if not G.used_touch and i==int(o.s) else Color("dfe6ee")))
				if ve:_azulejo(c,o.a[i])
				else:for k in 4:draw_arc(c+Vector2(-9 if k%2 else 9,-9 if k<2 else 9),6.,0,TAU,12,Color(1,1,1,.25),1.)
			_pie("PAREJAS %d de 6"%pts,"",o.t/2520.)
		"pulso":
			var c:=Vector2(V.x*.5,118);var a:float=lerpf(-1.25,1.25,o.v);var m:=c+Vector2(sin(a)*46.,-cos(a)*46.);draw_rect(Rect2(c.x-110,c.y,220,8),Color("7a4a28"));draw_line(c+Vector2(-54,0),m,Color("e0a078"),12.);draw_line(c+Vector2(54,0),m,Color("c08058"),12.);_bola(m,12.,Color("d8946c"))
			T.cara(self,j.m.yo.h if j.m.yo else "fran",Vector2(c.x-128,c.y-54),34.);T.cara(self,"abdel",Vector2(c.x+94,c.y-54),34.);T.barra(self,Rect2(c.x-90,44,180,8),o.v,Color("48b060"))
		"tombola":
			var c:=Vector2(V.x*.5,94);for i in 8:
				var P:=PackedVector2Array([c]);for k in 7:P.append(c+Vector2.from_angle(o.a+(i+k/6.)*TAU/8.-PI/2.)*52.)
				draw_colored_polygon(P,[Color("c84840"),Color("e8b840"),Color("3c9060"),Color("e8e0d0"),Color("4a80c0"),Color("f09030"),Color("8858a8"),Color("d8d8e0")][i])
			_bola(c,9.,T.ORO);draw_arc(c,53.,0,TAU,40,T.ORO,3.);draw_colored_polygon(PackedVector2Array([c+Vector2(0,-46),c+Vector2(-7,-62),c+Vector2(7,-62)]),Color.WHITE)
	if n<100 and fin_==0:T.ml(self,J[2],Vector2(V.x*.5-150,172),300,T.CRE,0,true)
	if n<40:T.h(self,"¿LISTOS?",Vector2(V.x*.5,100),Color.WHITE,0,22.)
	if fin_>0:
		var a:=minf(1.,fin_/14.);T.caja(self,Rect2(V.x*.5-112,68,224,50),Color(.08,.07,.14,.94*a),T.ORO);var z_:=15.;while z_>8. and T.B.get_string_size(eti,0,-1,int(z_)).x>206.:z_-=.5
		T.h(self,eti,Vector2(V.x*.5,88),T.ORO,0,z_)
		T.s(self,("+%d DUROS"%gan if gan>0 else("¡Otra vez será!" if JU[q][4]>0 else "")),Vector2(V.x*.5,108),Color("80f0a0") if gan>0 else T.GRI,0);if fin_>40 and n%40<28:T.s(self,"Toca para salir",Vector2(V.x*.5,132),T.CRE,0)
func _pie(a:String,b:String,t:float,y:=0.)->void:
	var V:=size;T.s(self,a,Vector2(V.x*.5-148,36.),T.CRE);T.s(self,b,Vector2(V.x*.5+148,36.),T.GRI,1);if t>=0.:T.barra(self,Rect2(V.x*.5-50,30,100,5),clampf(t,0.,1.),T.ORO)
func _azulejo(c:Vector2,k:int)->void:
	var A:Color=[Color("2c5aa0"),Color("2c8450"),Color("c84840"),Color("d89020"),Color("7848a0"),Color("2c9098")][k]
	match k:
		0:for i in 8:draw_line(c,c+Vector2.from_angle(i*TAU/8.)*14.,A,3.)
		1:for i in 4:draw_circle(c+Vector2.from_angle(i*TAU/4.)*8.,6.,A);draw_circle(c,4.,Color("f0c040"))
		2:T.rombo(self,c,15.,A);T.rombo(self,c,8.,Color("f0ead8"));T.rombo(self,c,4.,A)
		3:for i in 3:draw_arc(c,5.+i*4.5,0,TAU,24,A,2.4)
		4:for i in 6:draw_colored_polygon(PackedVector2Array([c,c+Vector2.from_angle(i*TAU/6.)*15.,c+Vector2.from_angle((i+.5)*TAU/6.)*8.]),A)
		5:for i in 4:draw_rect(Rect2(c+Vector2(-13+i%2*14,-13+i/2*14),Vector2(12,12)),A);draw_rect(Rect2(c-Vector2(4,4),Vector2(8,8)),Color("f0c040"))
