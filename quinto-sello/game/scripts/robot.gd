extends Node
## Pruebas automaticas: guiones de capturas (--foto=...) y partidas completas jugadas solas (--robot=...)
var j:Node;var L:=[];var t:=0;var b:=0;var eje:=Vector2.ZERO;var dir:="/opt/q/shots/";var R:Node=null
class Bot:
	var b:=0;var eje:=Vector2.ZERO;var mira:=Vector2.ZERO
var bo:=Bot.new();var ir:=[];var irn:=0
func _ready()->void:
	process_priority=-100
	if G.arg.has("aj"):var k_:=0;for x in String(G.arg.aj).split(","):Vista.AJ[k_]=float(x);Vista.PIM=Vista.AJ[7];Vista.PIB=Vista.AJ[8];k_+=1
	dir=G.arg.get("dir",dir)
	if G.arg.has("foto"):L=Array(String(G.arg.foto).split(";",false));dir=G.arg.get("dir",dir);G.used_touch=G.arg.has("touch")
	elif ResourceLoader.exists("res://scripts/jugador.gd"):R=load("res://scripts/jugador.gd").new();R.j=j;R.bo=bo;G.bot=bo;add_child(R)
var mudo:=false;var auto:=false
func _auto()->void: ## juega solo a las carreras, al futbito y al escondite
	var m:Mundo=j.m;if m==null or m.jue==null or m.jue.on=="" or m.jue.fin_>0:bo.eje=Vector2.ZERO;bo.b=0;return
	var J:Juegos=m.jue;var y:=m.yo;bo.b=0
	match J.on:
		"bus":if J.li:J.li.robot(bo)
		"moto":var a:=J._en(J.pro.get(y.h,0.)+1.1);bo.eje=(a[0]-y.p).normalized()
		"fut":
			if J.due==y.h:
				bo.eje=(J.meta_(0)-y.p).normalized();if m.n%50==0 or y.p.distance_to(J.meta_(0))<110. and m.n%16==0:bo.b=G.ATQ
			elif J.due!="" and J.cu_[J.due].gk and J.cu_[J.due].eq==1:bo.eje=(J.F.get_center()-y.p).normalized()
			else:bo.eje=(J.b+J.bv*6.-y.p).normalized();if m.n%24==0 and J.b.distance_to(y.p)<28.:bo.b=G.ATQ
		"esc":
			bo.eje=Vector2.ZERO
			if J.bus==y.h and J.cu<=0:
				var o=null;var d:=1e9
				for z in J.pz:if z.r==0 and z.p.distance_to(y.p)<d:d=z.p.distance_to(y.p);o=z
				if o:
					if d<24.:bo.eje=(o.p-y.p).normalized()*.3;bo.b=G.ATQ if m.n%30==0 else 0
					else:
						if m.n%40==0 or ruta.is_empty():ruta=J._camino(y.p,o.p)
						while ruta.size()>0 and ruta[0].distance_to(y.p)<10.:ruta.pop_front()
						bo.eje=(ruta[0]-y.p).normalized() if ruta.size()>0 else Vector2.ZERO
var ruta:=[]
func _physics_process(_d:float)->void:
	if mudo and j.dlg and j.dlg.act:j.dlg.salta()
	if G.arg.has("ojo") and Engine.get_physics_frames()%10==0 and j.m and j.m.yo and j.jugando:print("OJO %d %.1f %.1f %d %.2f %.2f %d %.2f"%[Engine.get_physics_frames(),rad_to_deg(j.m.vis.giro),rad_to_deg(j.m.vis.pica),int(j.m.vis.w3.oculto(j.m.yo.p)),j.m.yo.p.x/16.,j.m.yo.p.y/16.,_faltan(),.5+(j.m.yo.p-j.m.vis.ce).dot(Vector2(sin(j.m.vis.giro),cos(j.m.vis.giro)))*sin(j.m.vis.pica)/16./j.m.vis.alz])
	if G.arg.has("cada") and Engine.get_physics_frames()%int(G.arg.cada)==0:_foto(str(Engine.get_physics_frames()/int(G.arg.cada)))
	if auto:_auto()
	if L.is_empty():return
	if ir.size()>0: ## camino por puntos, para grabar paseos
		var h:Heroe=j.m.yo;var d:Vector2=ir[0]-h.p
		if d.length()<(22. if ir.size()>1 else 9.):ir.pop_front();irn=0
		else:bo.eje=d.normalized();irn+=1
		if irn>240:ir=[]
		if ir.is_empty():bo.eje=Vector2.ZERO
		RenderingServer.render_loop_enabled=true;return
	if raf.size()>0: ## rafaga de fotos mientras aporrea un boton: [cuantas, cada, botones, va, nombre, 1 mantener]
		RenderingServer.render_loop_enabled=true;var fk:=int(raf[3]);raf[3]=fk+1;bo.b=int(raf[2]) if raf[5]==1 or fk%6<3 else 0
		if raf[5]>1:bo.b=int(raf[2]) if fk<int(raf[5]) else 0
		if fk%int(raf[1])==0:_foto("%s%02d"%[raf[4],fk/int(raf[1])])
		if fk>=int(raf[0])*int(raf[1]):raf=[];bo.b=0
		return
	if t>0:
		t-=1;RenderingServer.render_loop_enabled=t<8 or not G.arg.has("foto") or G.arg.has("pinta") ## solo en pruebas con --fixed-fps: no dibuja mientras espera
		if t==0 and not auto:bo.b=0;bo.eje=Vector2.ZERO
		return
	var c:String=L.pop_front();var a:=c.substr(c.find(":")+1);var q:=a.split(",");var m:Mundo=j.m
	match c.get_slice(":",0):
		"raf":raf=[int(q[0]),int(q[1]),int(q[2]),0,q[3] if q.size()>3 else "r",int(q[4]) if q.size()>4 else 0];G.bot=bo
		"lupa":m.vis.lupa=float(a)
		"dos":m.dos=1.;m.est.mej={} if a=="" else m.est.mej
		"junto":var x:Heroe=m.de_nombre(a);if x:x.p=m.yo.p+m.yo.f.orthogonal()*18.;x.rast=[]
		"mej":for x in q:m.est.mej[x]=1
		"w":t=int(a)
		"juego":m.pide(["juego",q[0],int(q[1]),int(q[2]) if q.size()>2 else -1]);t=3
		"mini":j.mini.abre(a);t=3
		"faro":Coloso.empieza(m);if int(a)>0:m.jefe.entra=1
		"farp":var fp:=a.split(",");m.jefe.p=m.jefe.cen+Vector2(float(fp[0]),float(fp[1]));m.jefe.st=0;m.jefe.cd=900
		"farh":m.jefe.hp=m.jefe.mx*float(a)
		"fara":var fq:=m.yo.p;m.jefe._dice(a,fq)
		"jre":if m.jefe:m.jefe.rei=9;m.jefe._reparte(a)
		"proc":var c_=m.fiesta.cola[0];m.yo.p=c_.q+c_.f*float(q[0])+Vector2(-c_.f.y,c_.f.x)*float(q[1]);t=2
		"lev":m.levq=float(a);m.levante=m.levq;t=2
		"minx":j.mini.cierra()
		"locales":_locales(a)
		"auto":auto=a!="0";G.bot=bo
		"busq":var l_:Linea13=m.jue.li;print("BUS n=",m.n," on=",m.jue.on," fin=",m.jue.fin_," t=",m.jue.t," ",("hp=%.1f/%.1f S=%.1f D=%.1f V=%.3f at=%s k=%d fas=%d cae=%d par=%d yo=%.1f nv=%.1f golp=%s it=%d"%[l_.hp,l_.mx,l_.S,l_.D,l_.V,l_.at,l_.k,l_.fas,l_.cae,l_.par,m.yo.hp,m.yo.nv,l_.golp,l_.IT.size()] if l_ else str([m.jue.ti,m.jue.res,m.est.duros,m.est.vmax])))
		"bush":m.jue.li.hp=m.jue.li.mx*float(a)
		"busa":m.jue.li.ult="";m.jue.di(["ba",a,{maletas=[[0,1],[1,2]],billetes=[0.,18.],inter=[1.],freno=[]}[a]])
		"busc":m.jue.li.cd=int(a)
		"jt":m.jue.t=int(a);m.jue.cu=mini(m.jue.cu,50)
		"jup":
			var y:Heroe=m.yo;var c_:=Mapa.ce(y.p);print("JUP p=",y.p/16.," vel=",y.vel_," gas=",y.gas," der=",rad_to_deg(y.der)," eje=",bo.eje," obj=",m.jue._en(m.jue.pro.get(y.h,0.)+1.1)[0]/16.," atas=",m.jue.atas_," est=",y.est," pat=",y.pat)
			for yy in range(c_.y-6,c_.y+7):
				var s_:="";for xx in range(c_.x-10,c_.x+11):s_+="Y" if c_==Vector2i(xx,yy) else("." if m.pasa(xx,yy,1,y) else("o" if m.map.oc.has(Vector2i(xx,yy)) else "#"))
				print("   ",s_)
		"jue":print("JUE ",a," on=",m.jue.on," due=",m.jue.due," b=",m.jue.b-m.jue.F.position if m.jue.on=="fut" else Vector2.ZERO," yo=",m.yo.p-m.jue.F.position if m.jue.on=="fut" else m.yo.p," f=",m.yo.f," est=",m.yo.est," F=",m.jue.F.size," cer=",m.jue._cerca_b(1).k if m.jue.on=="fut" else ""," t=",m.jue.t," fin=",m.jue.fin_," ",m.jue.ti," res=",m.jue.res," go=",m.jue.go," pro=",m.jue.pro," lle=",m.jue.lle," bus=",m.jue.bus," pil=",m.jue.pil," duros=",m.est.duros," mini=",j.mini.pts,"/",j.mini.fin_," ",j.mini.eti)
		"s":_foto(a)
		"ranura":j.menu._ranura(int(a));t=90
		"nueva":j.nueva(a,1);t=60
		"des":j.desafio(a);t=60
		"sigue":j.continua(int(a));t=90
		"menu":j.menu.abre(q[0],q[1] if q.size()>1 else "")
		"pest":j.menu.pest=int(a);j.menu.sel=""
		"tab":j.menu.ntab=int(a)
		"sel":j.menu.sel=a
		"post":m.ve_foto(int(q[0]));m.foto.n=int(q[1]) if q.size()>1 else 0
		"gira":m.vis.gira(deg_to_rad(float(q[0])))
		"rumbo":m.vis.gira(wrapf(deg_to_rad(float(q[0])+27.)-m.vis.gm,-PI,PI))
		"mz":var o_:Mapa=Mapa.de(str(q[0]));m.va(q[0],Vector2(int(o_.js.ini[0])*16+8,int(o_.js.ini[1])*16-20));t=70
		"va":m.va(q[0],Vector2(float(q[1])*16+8,float(q[2])*16+8));t=70
		"cel":var z:Vector2=Guion.cel(q[0],q[1]);m.va(q[0],z+Vector2(0,float(q[2]) if q.size()>2 else 24.));t=70
		"maz":var o:Dictionary=Mapa.de(q[0]).js.salas[q[1]];m.va(q[0],Vector2(int(o.x)*16+160,int(o.y)*16+(float(q[2]) if q.size()>2 else 110.)));t=70
		"pas":_pas(int(a))
		"hora":m.est.hora=float(a)
		"inv":for x in q:m.est.inv[x]=1;m.est.obj=x
		"esp":m.est.eq={esp=int(a),esc=2,ropa=1,anillo=0}
		"di_":G.bot=bo;bo.eje=Vector2(float(q[0]),float(q[1]));bo.b=int(q[2]);t=int(q[3]) ## direccion en el mundo, botones y pasos
		"b":G.bot=bo;bo.eje=Vector2.ZERO;bo.b=int(q[0]);t=int(q[1])
		"e":G.bot=bo;bo.eje=Vector2(float(q[0]),float(q[1]));t=int(q[2])
		"ir":G.bot=bo;irn=0;for i in q.size()/2:ir.append(Vector2(float(q[i*2])*16.,float(q[i*2+1])*16.))
		"f":m.yo.f=Vector2(float(q[0]),float(q[1]))
		"vec":print("== hora ",m.est.hora," aforo ",Barrio.aforo(m)," gente ",m.N.filter(func(g):return not g.fijo).size()," LL ",m.vis.LL.map(func(l):return [int(l[0])/16,int(l[1])/16,l[2],l[3]])," GUI ",m.vis.GUI_.size());for g in m.N:if g.fijo:print("   ",g.id_," ",g.pl," dentro ",g.dentro," p ",Mapa.ce(g.p)," ini ",Mapa.ce(g.ini)," camino ",g.ca_.size()," marca ",g.marca," si ",g.si)
		"sinpos":for i in 40:m.est.fl["v_r"+str(i)]=1;m.est.fl["v_a"+str(i)]=1
		"barr":m.est.cal[q[0]]=int(q[1]);m.vis.visk=Vector3i(-99,-99,0)
		"hecho":for i in q:m.est.mis[i]={s=2,n=99}
		"jefe":m._pon_jefe(q[0],m.yo.p+Vector2(0,-60),m.sala)
		"criat":for i in range(1,q.size()):var b_:Bicho=m.cria(q[i],m.yo.p+Vector2.from_angle(i*1.2)*float(q[0]));b_.tej=m.map.te_en(b_.p-Vector2(0,3));b_.ini=b_.p;print("criat ",q[i]," ",b_.tej)
		"cria":for i in range(1,q.size()):m.cria(q[i],m.yo.p+Vector2.from_angle(i*1.2)*float(q[0]))
		"fila":for i in range(1,q.size()):m.cria(q[i],m.yo.p+Vector2(((i-1)%7-3)*40,-44+((i-1)/7)*40+float(q[0])))
		"pat":m.yo.pat=true
		"mir":G.bot=bo;bo.mira=Vector2(float(q[0]),float(q[1]))
		"moto":m.motos.append([m.yo.p+Vector2(0,4),float(a)]);m.yo.monta(m.motos.size()-1)
		"monta":m.yo.monta(m.moto_en(m.yo.p))
		"baja":m.yo.baja()
		"mun":m.est.mun=int(a)
		"fuego":m.yo.sen=true;m.fuego=m.yo.p+Vector2(0,-24);m.C.append(Cosa.new("banco",Mapa.ce(m.fuego)))
		"fx":m.X.append(Efe.new(q[0],m.yo.p+Vector2(float(q[1]),float(q[2])),"",Color.WHITE))
		"pro":var pr_:=Proy.new(q[0],m.yo.p+Vector2(float(q[1]),float(q[2])),Vector2(float(q[3]),float(q[4])),1.,int(q[5]));m.P.append(pr_)
		"dios":m.yo.inv=999999
		"pega":m.yo.inv=0;m.yo.dano(1.,m.yo.p+Vector2(20,0))
		"tap":_toca(int(q[0]),Vector2(float(q[1]),float(q[2])),true) ## dedo de verdad: numero, x, y (negativos: desde el otro borde)
		"mov":
			var ev:=InputEventScreenDrag.new();ev.index=int(q[0]);ev.position=_pt(Vector2(float(q[1]),float(q[2])));Input.parse_input_event(ev)
		"sol":_toca(int(q[0]),Vector2(float(q[1]),float(q[2])),false)
		"pad":var ev:=InputEventJoypadButton.new();ev.button_index=int(q[0]);ev.pressed=q[1]=="1";Input.parse_input_event(ev)
		"eje":var ev:=InputEventJoypadMotion.new();ev.axis=int(q[0]);ev.axis_value=float(q[1]);Input.parse_input_event(ev)
		"suelta":G.bot=null
		"rinde":print("rinde ",a," paso %.2f ms dibujo %.2f ms llamadas %d objetos %d memoria %d MB"%[Performance.get_monitor(Performance.TIME_PHYSICS_PROCESS)*1000,Performance.get_monitor(Performance.TIME_PROCESS)*1000,Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME),Performance.get_monitor(Performance.RENDER_TOTAL_OBJECTS_IN_FRAME),Performance.get_monitor(Performance.MEMORY_STATIC)/1048576])
		"est":print(a," p=",m.yo.p.round() if m and m.yo else 0," est=",m.yo.est if m and m.yo else 0," menu=",j.menu.pag," dlg=",j.dlg.ids," heroe=",m.yo.h if m and m.yo else "-"," musica=",Snd.estado()," sala=",Net.code," P=",Net.P.size()," jug=",Net.playing)
		"esc":j.escena(a,Callable())
		"no":j.dlg.salta()
		"sol_":m.est.fl.erase("tormenta");m.lluv=0.;m.lluq=0.;m.moja=0.
		"paz":m.gua={};m.limp={};m.E.clear();j.hud.av=[];for yy in 400:for xx in 400:m.limp["%s%d,%d"%[m.map.id,xx,yy]]=1e9
		"ges":m.gesto(a)
		"voztest":_voz()
		"cuenta":cuenta_(m.vis.w3)
		"prim":print("PRIM ",q[0]," ",RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)," llamadas ",RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME))
		"micro":j.estu.fake=Snd.st(a);j.estu.q="graba";j.estu.empieza()
		"micro?":print("estudio grabando=%s muestras=%d msg=%s hay=%s"%[j.estu.rec,j.estu.S.size(),j.estu.msg,Estudio.HAY.keys()])
		"zipa":j.estu._paquete("user://p.zip");Estudio.HAY={};print("trae ",j.estu.mete("user://p.zip")," ",j.estu.msg)
		"cal":G.cfg.cal=int(a);G.cfg.cala=false;if m:m.vis.mide()
		"pose":for h_ in[m.yo]+m.com:h_.fija=q[0] if q[0]!="0" else "";h_.fijaq=float(q[1]) if q.size()>1 else 0.
		"pul":for w in j.menu.W:if w[0]==a:j.menu.sel=a;j.menu._pulsa(w);break
		"crom":_crom(int(a))
		"vuel":m.est.vuel=int(a)
		"otra":m.est.fl.fin=1;m.est.mej.g1=1;j.guarda(true);j.lee_ranuras();j.otra_vuelta(1);t=60
		"rop":for h_ in Dat.HE:m.est.rop[h_]=int(a)
		"motc":m.est.mot=a
		"sobres":Album.ini();Album.d.sob=int(a)
		"limpia":m.foto={};j.hud.con=[];j.hud.zo="";j.hud.ot=999;j.hud.av=[];j.charla.act=null;m.E.clear()
		"cam":m.cine.fija(deg_to_rad(float(q[0])),deg_to_rad(float(q[1])),float(q[2]),float(q[3]),Vector2(float(q[4]),float(q[5])) if q.size()>5 else Vector2.ZERO)
		"quietos":for x in m.E.values():x.st=0;x.v=Vector2.ZERO
		"mudo":mudo=a=="1"
		"zoom":G.cfg.zoom=int(a)
		"cal":G.cfg.cal=int(a)
		"ot":j.menu.otab=int(a)
		"rom": ## rom:tipo[,golpe]: el mas cercano de ese tipo; "vidrio" para un escaparate
			var me_=null;var L_:=1e9
			for c_ in m.map.PZ:for x_ in m.map.PZ[c_]:if str(x_[0]).begins_with(q[0]) and not m.rom.rot.has(x_[1]) and x_[1].distance_to(m.yo.p)<L_:L_=x_[1].distance_to(m.yo.p);me_=x_[1]
			if q[0]=="vidrio":for c_ in Mundo3.vidrios().e:for x_ in Mundo3.vidrios().e[c_]:if not m.rom.vid.has(x_[5]) and x_[0].distance_to(m.yo.p)<L_:L_=x_[0].distance_to(m.yo.p);me_=x_[0]+x_[1]*6.
			if me_!=null:print("rom ",q[0]," a ",L_);if q.size()>2:m.yo.p=me_+Vector2(0,26)
			if me_!=null:m.rom.golpe(me_+Vector2(-4,3),8.,q[1] if q.size()>1 else "bomba")
		"limpav":j.hud.av=[];j.hud.ot=999 ## solo los avisos: los bichos se quedan
		"rumbos": ## que rumbo fijo de camara deja ver mejor las calles: cuanta calle queda tapada con cada uno
			var w_:=m.vis.w3;var PU:=[];var rg_:=RandomNumberGenerator.new();rg_.seed=7
			for q_ in [[735,758],[774,807],[801,852],[760,900],[848,771],[846,880],[700,760],[690,1040],[822,1000],[434,650],[820,1100],[640,700]]:
				for k_ in 260:
					var v_:=Vector2(q_[0]+rg_.randf_range(-34,34),q_[1]+rg_.randf_range(-34,34));if m.map.c(int(v_.x),int(v_.y))==0:PU.append(v_)
			for g_ in [-90,-60,-45,-35,-27,-20,-10,0,10,20,30,45,60,90,135,180]:
				var u_:=Vector2(sin(deg_to_rad(g_)),cos(deg_to_rad(g_)));var c1:=0;var c2:=0;var c3:=0
				for v_ in PU:
					var p_:float=rad_to_deg(atan(w_.pende(v_,.5,u_)));if p_>54.:c1+=1
					if p_>63.:c2+=1
					if p_>76.:c3+=1
				print("RUMBO %d  se inclina %.1f%%  mucho %.1f%%  tapado %.1f%%  (%d)"%[g_,100.*c1/PU.size(),100.*c2/PU.size(),100.*c3/PU.size(),PU.size()])
		"tapados": ## puertas y sitios de la historia que quedan detras de una casa con la camara en su sitio
			var w_:=m.vis.w3;var S_:={};for k_ in Guion.LU.casas:S_["casa "+str(k_)]=Vector2(Guion.LU.casas[k_][0]+1,Guion.LU.casas[k_][1]+2.5)
			for k_ in m.map.js.sitios:S_["sitio "+str(k_)]=Vector2(m.map.js.sitios[k_][0]+.5,m.map.js.sitios[k_][1]+1.)
			for x_ in m.N:S_["gente "+str(x_.get("k") if x_ is Object else x_)]=x_.p/16.
			for g_ in [-27,45]:
				var u_:=Vector2(sin(deg_to_rad(g_)),cos(deg_to_rad(g_)));var L_:=[]
				for k_ in S_:
					var p_:float=rad_to_deg(atan(w_.pende(S_[k_],.9,u_)));if p_>63.:L_.append("%s %d"%[k_,int(p_)])
				print("TAPADOS %d: %d de %d  %s"%[g_,L_.size(),S_.size(),L_])
		"arrastra": ## un dedo por la parte libre de la derecha, de x0 a x1 (en puntos de la interfaz)
			var mn_:Mando=j.mando;var e0_:=InputEventScreenTouch.new();e0_.index=5;e0_.pressed=true;e0_.position=Vector2(float(q[0]),float(q[2]));mn_.toque(e0_)
			for k_ in 10:var e1_:=InputEventScreenDrag.new();e1_.index=5;e1_.relative=Vector2((float(q[1])-float(q[0]))*.1,0.);e1_.position=e0_.position+e1_.relative*(k_+1);mn_.toque(e1_)
			var e2_:=InputEventScreenTouch.new();e2_.index=5;e2_.pressed=false;e2_.position=Vector2(float(q[1]),float(q[2]));mn_.toque(e2_)
		"rumbo?":print("RUMBO? ",roundi(rad_to_deg(m.vis.gm))," ",m.vis.gj)
		"denso": ## donde hay mas cosas que romper juntas (para las fotos)
			var l_:=[];for c_ in m.map.PZ:for x_ in m.map.PZ[c_]:if str(x_[0]).begins_with("puesto") or str(x_[0]).begins_with("terraza"):l_.append(x_)
			var re:=[]
			for o_ in l_:
				var s_:=0.;for c_ in m.map.PZ:if Vector2(c_*128+Vector2i(64,64)).distance_to(o_[1])<230.:for x_ in m.map.PZ[c_]:if Rotos.FR.has(x_[0]) and x_[1].distance_to(o_[1])<115.:s_+={p=3.,t=2.5,c=1.5,f=1.,b=1.}.get(str(x_[0])[0],.5)
				re.append([s_,(o_[1]/16.).round()])
			re.sort_custom(func(a_,b_):return a_[0]>b_[0]);print("DENSO ",re.slice(0,24))
		"escal": ## a la escalera mas cercana
			var L_:=1e9;var me_:=[]
			for c_ in m.map.ES:for x_ in m.map.ES[c_]:if x_[0].distance_to(m.yo.p)<L_:L_=x_[0].distance_to(m.yo.p);me_=x_
			m.yo.p=me_[0]+me_[1]*10.;m.yo.f=-me_[1];print("escal ",me_," a ",L_," -> ",m.azo.escalera(m.yo))
		"tej":var c_:=Vector2(float(q[0])*16.,float(q[1])*16.);m.yo.p=c_;m.yo.tej=m.map.te_en(c_-Vector2(0,3));print("tej ",m.yo.tej)
		"col":
			for y in range(int(q[1])-7,int(q[1])+8):print("%d "%y,"".join(range(int(q[0])-12,int(q[0])+13).map(func(x):return ".#~~oo"[mini(5,m.map.c(x,y))])),"  ",cine_(int(q[0]),y))
		"arr":print("arr p=",m.yo.p/16.," tej=",m.yo.tej," z=",m.yo.z," est=",m.yo.est," ob=",m.azo.ob," com=",m.com.map(func(x):return [x.h,x.p.distance_to(m.yo.p)as int,x.tej as int,x.est,x.ip])," np=",m.azo.np," E=",m.E.values().map(func(x):return [x.t,x.tej as int,x.p.distance_to(m.yo.p)as int]))
		"vidas":print(a," vida=",m.vida.map(func(x):return [x.t,x.sp,x.p.distance_to(m.yo.p)as int,snappedf(x.va,.1)]))
		"lin":j.dlg.i=mini(int(q[0]),j.dlg.L.size()-1);j.dlg.k=999.;j.dlg._voz();t=int(q[1]) if q.size()>1 else 50
		"ya":j.dlg.k=999.
		"rel":m.pide(["act",a])
		"plano":
			for yy in range(int(q[1]),int(q[3])+1):
				var ln:="";for xx in range(int(q[0]),int(q[2])+1):var c_:=Vector2i(xx,yy);var oc_=m.map.oc.get(c_);ln+=oc_.t[0].to_upper() if oc_!=null else("m" if m.map.c(xx,yy)==0 and m.mata_en(xx,yy) else ".~#"[mini(m.map.c(xx,yy),1)*2 if m.map.c(xx,yy)<2 else 1])
				print("%d "%yy,ln)
		"censo":
			var Z:={}
			for yy in m.map.h/Mundo.GU+1:for xx in m.map.w/Mundo.GU+1:
				var s_:=Vector2i(xx,yy);if m.hay_mancha(s_) and m.sitio_mancha(s_)!=Vector2.ZERO:var z_:String=Dat.REG[m.re_sector(s_)];Z[z_]=Z.get(z_,0)+1
			print("censo ",a," ",Z)
		"llu":m.lluv=float(a);m.lluq=float(a);m.moja=1. if float(a)>0. else 0.
		"avi":j.hud.aviso(a.replace("_"," "))
		"con":j.hud.consigue("sello1","Sello de la Sal","Prueba larga de dos líneas para ver que los letreros no se pisan entre ellos nunca.")
		"cha":
			if a.length()>1:j.charla.calla();j.charla.pon(a,true)
			else:j.charla.act=["jose",0,"Esto es una frase larga de prueba, de las que ocupan dos líneas en pantalla, primo."] if a=="1" else null
		"touch":G.used_touch=a=="1"
		"cfg":G.cfg[q[0]]=float(q[1])
		"q":get_tree().quit()
		"di":print(a," p=",m.yo.p," cel=",Mapa.ce(m.yo.p)," hp=",m.yo.hp," n=",m.n," E=",m.E.size()," N=",m.N.size()," C=",m.C.size())
	if L.is_empty() and c!="q":get_tree().quit()
## deja la partida como si se hubieran hecho n pasos
func _pas(n:int,otra:={})->void:
	var e:Dictionary=j.m.est if otra.is_empty() else otra
	for i in n:
		for x in Guion.H[i][7]:
			if x.begins_with("cap:"):e.cap=int(x.substr(4))
			elif x.begins_with("fl:"):e.fl[x.substr(3)]=1
			elif x.begins_with("-fl:"):e.fl.erase(x.substr(4))
			elif Dat.IT.has(x):
				e.inv[x]=1
				for p in[["espada","esp"],["escudo","esc"]]:if x.begins_with(p[0]):e.eq[p[1]]=int(x.right(1))
	e.pas=n;e.fl.c0=1;e.hora=11.
var raf:=[]
func _crom(pa:=0)->void: ## los dibujos de los cromos: cada figura en su casilla (lo monta tools/cromos.py)
	var V:=SubViewport.new();V.size=Vector2i(224,224);V.own_world_3d=true;V.transparent_bg=true;V.render_target_update_mode=SubViewport.UPDATE_ALWAYS;add_child(V)
	var c:=Camera3D.new();c.projection=Camera3D.PROJECTION_ORTHOGONAL;V.add_child(c);var l:=DirectionalLight3D.new();V.add_child(l);l.look_at_from_position(Vector3.ZERO,Vector3(.75,-.75,-.9));l.light_color=Color(1.,.90,.62);l.light_energy=1.25
	var x:=MeshInstance3D.new();V.add_child(x);var sh:Shader=load("res://shaders/figura.gdshader");DirAccess.make_dir_recursive_absolute(dir)
	j.m.vis.vp.render_target_update_mode=SubViewport.UPDATE_DISABLED;var nu_:=0
	for t in Album.todos():
		nu_+=1;if t[1]==0 or nu_%3!=pa:continue
		var i:String=t[0];var nm:=i;var pose:="idl"
		if t[1]==1:nm="p_"+i.substr(2)
		elif t[1]==4:nm="p_"+i.substr(2).left(-1)+("" if i.right(1)=="0" else "_"+i.right(1));pose=["idl","vic","sal","ris","gua"][int(i.right(1))]
		if M3.lee(nm).is_empty():print("sin figura ",i," ",nm);continue
		var d:=M3.lee(nm);x.mesh=d.m;var m_:=ShaderMaterial.new();m_.shader=sh;m_.set_shader_parameter("hue",d.t);m_.set_shader_parameter("propia",Vector4(.24,.26,.52,1.));x.material_override=m_;x.rotation.y=.45
		if t[1] in[1,4]:var A:=Anim.new().de(nm);A.pon(pose,2.,true,0.);m_.set_shader_parameter("cua",Vector4(A.fa.x,A.fa.y,0.,d.esc));m_.set_shader_parameter("tor",Vector4(0,0,0,A.rz))
		else:m_.set_shader_parameter("cua",Vector4(0,0,0,d.esc));m_.set_shader_parameter("tor",Vector4(0,0,0,-1))
		c.size=9.;c.look_at_from_position(Vector3(0,4.5,12),Vector3(0,1.2,0));c.force_update_transform();x.force_update_transform();l.force_update_transform();for k in 2:RenderingServer.force_draw(false)
		var q:=V.get_texture().get_image().get_used_rect();if q.size.x<2:
			for fr in[3,6,9]:
				m_.set_shader_parameter("cua",Vector4(fr,fr,0,d.esc));c.force_update_transform();x.force_update_transform();l.force_update_transform();for k in 2:RenderingServer.force_draw(false)
				q=V.get_texture().get_image().get_used_rect();if q.size.x>=2:break
			if q.size.x<2:print("vacio ",i," ",d.nc," ",d.esc," ",d.alto);continue
		var s:=9./224.;var me:=Vector2(q.get_center())-Vector2(112,112);var b:=c.global_transform.basis;var z:float=maxf(q.size.x,q.size.y)*s*1.12
		if t[1] in[1,4]:z*=.62;me.y-=q.size.y*.20 ## a las personas, de medio cuerpo
		c.size=z;c.position+=b.x*me.x*s-b.y*me.y*s;c.force_update_transform();x.force_update_transform();l.force_update_transform();for k in 2:RenderingServer.force_draw(false)
		V.get_texture().get_image().save_png(dir+"cr_"+i+".png")
	x.visible=false;var o:=MeshInstance3D.new();V.add_child(o);o.rotation.y=-1.15;o.force_update_transform() ## la Vespino, de cada color
	for i in 6:
		o.mesh=M3.pieza("vespino%s"%("" if i==0 else str(i)));c.size=3.3;c.look_at_from_position(Vector3(0,4.5,12),Vector3(0,1.0,0));c.force_update_transform();x.force_update_transform();l.force_update_transform();for k in 2:RenderingServer.force_draw(false)
		V.get_texture().get_image().save_png(dir+"cr_m%d.png"%i)
	var fi:=FileAccess.open(dir+"cr_ids.txt",FileAccess.WRITE);fi.store_string("\n".join(Album.todos().map(func(t):return t[0])));fi.close()
	print("CROMOS HECHOS");get_tree().quit()
func _foto(n:String)->void:
	await RenderingServer.frame_post_draw
	var i:=get_viewport().get_texture().get_image();DirAccess.make_dir_recursive_absolute(dir);i.save_png(dir+n+".png")

func _pt(p:Vector2)->Vector2:
	var V:Vector2=get_viewport().get_visible_rect().size;if p.x<0:p.x+=V.x
	if p.y<0:p.y+=V.y
	return get_viewport().get_screen_transform()*p
func _toca(i:int,p:Vector2,on:bool)->void:var ev:=InputEventScreenTouch.new();ev.index=i;ev.position=_pt(p);ev.pressed=on;Input.parse_input_event(ev)

func _faltan()->int: ## trozos de ciudad que entran en el cuadro y aun no estan puestos
	var w:Mundo3=j.m.vis.w3;var F:=w.cam.get_frustum();var n:=0
	for y in w.nt.y:for x in w.nt.x:
		var q:=Vector2i(x,y)
		if w.ix[(y*w.nt.x+x)*3+1]==0 or Vector2(x*32.+16.-w.cen.x,y*32.+16.-w.cen.z).length()>110.:continue
		var a:=Vector3(x*32.,0,y*32.);var ok:=true
		for p in F:
			var v:=Vector3(a.x if p.normal.x>0 else a.x+32.,0. if p.normal.y>0 else 14.,a.z if p.normal.z>0 else a.z+32.)
			if p.is_point_over(v):ok=false;break
		if ok and(not w.tro.has(q) or w.tro[q]!=null and w.reb.any(func(r):return r[0]==w.tro[q])):n+=1
	return n

func _voz()->void: ## graba una frase fingida con ruido de sala, la guarda, la empaqueta, la borra y la trae de vuelta
	var E_:Estudio=j.estu;var S:=PackedFloat32Array();var sr:=44100.;var z:=RandomNumberGenerator.new();z.seed=3
	for a in int(sr*3.):
		var t_:=a/sr;var v:=z.randf_range(-.004,.004)
		if t_>.8 and t_<2.1:v+=.09*sin(TAU*(140.+30.*sin(t_*9.))*t_)*(.6+.4*sin(t_*26.))+.03*sin(TAU*900.*t_)
		S.append(v)
	var x:=Estudio.limpia(S,sr);var w:=Estudio.a_wav(x);var f:Array=Estudio.frases("fran");var id:String=f[0][0];var id2:String=f[40][0];DirAccess.make_dir_recursive_absolute(Estudio.DIR)
	for k in [id,id2]:var o:=FileAccess.open("%s/%s.wav"%[Estudio.DIR,k],FileAccess.WRITE);o.store_buffer(w);o.close()
	Estudio.lee_hay();var s:=Estudio.mia(id) as AudioStreamWAV;var mx:=0.;for a in x:mx=maxf(mx,absf(a))
	print("VOZ dura ",snappedf(x.size()/24000.,.01)," pico ",snappedf(mx,.01)," suena ",s!=null and absf(s.get_length()-x.size()/24000.)<.01," hay ",Estudio.cuantas("fran"))
	E_.h="fran";var ok:bool=E_._paquete("user://p.zip");E_._borra();print("VOZ paquete ",ok," borradas ",Estudio.cuantas("fran"));var n:=E_.mete("user://p.zip");Estudio.lee_hay()
	print("VOZ traidas ",n," hay ",Estudio.cuantas("fran")," igual ",FileAccess.get_file_as_bytes("%s/%s.wav"%[Estudio.DIR,id2])==w," mensaje ",E_.msg);print("VOZ al hablar usa la mia: ",Snd.has_method("dice") and Estudio.mia(id)!=null);E_._borra();DirAccess.remove_absolute("user://p.zip")

func _locales(uno:="")->void:
	RenderingServer.render_loop_enabled=false ## solo en pruebas con --fixed-fps
	## entra en cada sala: la actividad se abre desde alguna postura y con todos los vecinos fijos se puede hablar
	set_physics_process(false);var mal:=0;var m:Mundo=j.m
	if m.map.id!="casas":m.va("casas",Vector2(160,152));for i in 90:await get_tree().physics_frame
	m=j.m;var SA:Dictionary=m.map.js.salas
	for s in SA:
		if uno!="" and uno!="0" and not s in uno.split("+"):continue
		var o:Dictionary=SA[s];var a:Array=o.ac;m.sala=s;m.yo.p=Vector2(int(o.x)*16+160,int(o.y)*16+150)
		for i in 40:
			await get_tree().physics_frame
			while j.dlg.act:j.dlg.salta();await get_tree().physics_frame
		if m.quieto():print("  quieto: trans ",m.trans," cine ",m.cine.act if "act" in m.cine else ""," foto ",m.foto)
		var ok:=false
		for w in[Vector2(0,0),Vector2(0,1),Vector2(1,0),Vector2(-1,0),Vector2(0,-1)]:
			for d in[Vector2.UP,Vector2.DOWN,Vector2.LEFT,Vector2.RIGHT]:
				var c_:=Vector2i(int(a[2])+int(w.x),int(a[3])+int(w.y))
				if ok or m.map.c(c_.x,c_.y)!=0:continue
				m.yo.p=Vector2(c_*16)+Vector2(8,10);m.yo.f=d;m.contexto();if m.ctx==str(a[1]):ok=true
		if ok:
			m.accion(m.yo);for i in 3:await get_tree().physics_frame
			var ab:bool=j.mini.act or j.menu.abierto();print("LOCAL %s actividad=%s abre=%s"%[s,a[0],ab]);if not ab:mal+=1
			if j.mini.act:j.mini.cierra()
			if j.menu.abierto():j.menu.cierra()
			for i in 3:await get_tree().physics_frame
		else:print("LOCAL %s NO SE LLEGA A LA ACTIVIDAD"%s);mal+=1
		for g in m.N:
			var gc:=Mapa.ce(g.p)
			if gc.x<int(o.x) or gc.x>=int(o.x)+20 or gc.y<int(o.y) or gc.y>=int(o.y)+12:continue
			var si:=false
			for y in range(-3,4):for x in range(-3,4):
				var c:=gc+Vector2i(x,y)
				if si or m.map.c(c.x,c.y)!=0 or not _pie(c,o):continue
				m.yo.p=Vector2(c*16)+Vector2(8,10)
				for d in[Vector2.UP,Vector2.DOWN,Vector2.LEFT,Vector2.RIGHT]:
					m.yo.f=d;m.contexto();if m.ctx=="HABLAR" and m.ctx_o==g:si=true
			if not si:print("LOCAL %s NO SE PUEDE HABLAR CON %s"%[s,g.id_]);mal+=1
	print("LOCALES MAL=%d"%mal);set_physics_process(true)
var pie_:={}
func _pie(c:Vector2i,o:Dictionary)->bool: ## se llega andando desde la puerta de esa sala
	var k:=Vector2i(int(o.x)+9,int(o.y)+9)
	if not pie_.has(k):
		var v:={k:1};var q:=[k]
		while q.size()>0:
			var z:Vector2i=q.pop_back()
			for d in[Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
				var w:Vector2i=z+d
				if not v.has(w) and w.x>=int(o.x) and w.x<int(o.x)+20 and w.y>=int(o.y) and w.y<int(o.y)+12 and j.m.map.c(w.x,w.y)==0:v[w]=1;q.append(w)
		pie_[k]=v
	return pie_[k].has(c)

func cine_(x:int,y:int)->String:return "%.0f"%Ent.M.map.te_al(x,y)

func cuenta_(r:Node)->void: ## triangulos de lo que esta puesto en escena, por clase
	var O:={};var w3_=Ent.M.vis.w3
	for di_ in[w3_.mm,w3_.esm]:for n_ in di_:
		if di_[n_] is MultiMeshInstance3D and di_[n_].multimesh.mesh is ArrayMesh and di_[n_].visible:
			var me_:Mesh=di_[n_].multimesh.mesh;var t_:int=me_.surface_get_array_index_len(0)/3;if t_==0:t_=me_.surface_get_array_len(0)/3
			var v_:int=di_[n_].multimesh.visible_instance_count;if v_<0:v_=di_[n_].multimesh.instance_count
			if v_*t_>1200:print("MM ",n_," ",t_," x ",v_," = ",t_*v_)
	for x in r.find_children("*","GeometryInstance3D",true,false):
		if not x.is_visible_in_tree():continue
		var me:Mesh=null;var k:=1
		if x is MeshInstance3D:me=x.mesh
		elif x is MultiMeshInstance3D and x.multimesh:me=x.multimesh.mesh;k=x.multimesh.visible_instance_count if x.multimesh.visible_instance_count>=0 else x.multimesh.instance_count
		if me==null or not me is ArrayMesh:continue
		var t:=0
		for i in me.get_surface_count():var ix:int=me.surface_get_array_index_len(i);t+=(ix if ix>0 else me.surface_get_array_len(i))/3
		var q:String=str(x.get_parent().name).rstrip("0123456789")+"/"+x.get_class()+"/"+str(x.name).rstrip("0123456789").left(24)+"/s%d"%x.cast_shadow
		if not O.has(q):O[q]=[0,0,0]
		O[q][0]+=t*k;O[q][1]+=1;O[q][2]=maxi(O[q][2],t)
	var K:=O.keys();K.sort_custom(func(a,b):return O[a][0]>O[b][0]);for q in K.slice(0,22):print("CU ",q," ",O[q])
