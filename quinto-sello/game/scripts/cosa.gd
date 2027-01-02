class_name Cosa extends Ent
## Piezas fijas: cofres, bloques, puertas, palancas, placas, carteles, puertas de casas…
var s:=0;var c:=Vector2i.ZERO;var a:=1;var b:=1;var d:={};var k:=0;var des:=Vector2.ZERO;var clave:="";var sala:="";var mov:=0;var esc:=false;var ini:=Vector2i.ZERO;var cont:=0;var fl:=0;var per:=0.
const ALTO:=["puerta","roca","rocon","bloque","bloqueg","olla","mata","cofre","antorcha","cristal","ojo","poste","inter","palanca","cartel","raiz","rendija","entrada","casa","tienda","banco","llama","molino"]
func _init(kind:="",q:=Vector2i.ZERO,w:=1,alt:=1,x:={})->void:t=kind;c=q;ini=q;a=w;b=alt;d=x;_pos();clave="%d,%d"%[q.x,q.y]
func _pos()->void:p=Vector2(c.x*16+a*8,c.y*16+b*16)
func casillas()->Array:
	var o:=[]
	for y in b:for x in a:o.append(c+Vector2i(x,y))
	return o
func ocupa()->void:for q in casillas():if not M.map.oc.has(q) or t in ALTO:M.map.oc[q]=self
func libera()->void:for q in casillas():if M.map.oc.get(q)==self:M.map.oc.erase(q)
func solida(mo:int,e:Ent)->bool:
	match t:
		"puerta":return s==0
		"roca","rocon","raiz","olla","mata":return s==0 and not mo&SALTO if t!="rocon" else s==0
		"cofre":return s!=2
		"bloque","bloqueg","antorcha","cristal","ojo","inter","palanca","cartel","tienda","banco","llama":return not(mo&(SALTO|VUELA)) or t in["bloqueg"]
		"poste","molino":return not mo&(SALTO|VUELA)
		"entrada","casa":return s==0
		"rendija":return not(e is Heroe and(e.h=="joaquin" and e.est==Heroe.DON or cabe_en(e)))
	return false
func cabe_en(e:Ent)->bool:return e.p.x+e.hw>c.x*16 and e.p.x-e.hw<c.x*16+16 and e.p.y>c.y*16 and e.p.y-e.hh<c.y*16+16
func upd()->void:
	n+=1;if fl>0:fl-=1
	if des!=Vector2.ZERO:des=des.move_toward(Vector2.ZERO,1.4)
	if k>0:k-=1
	if t=="casa" and per>=0.: ## la persiana de la tienda
		var q_:=0. if Barrio.abierto(str(d.to),float(M.est.hora)) or M.est.mis.has(Barrio.DU.get(d.to,"-")) and Guion.paso()[5]==Barrio.DU[d.to] else 1.
		if n<4:per=q_
		elif per!=q_:
			var ce_:=p.distance_to(M.yo.p)<260. and M.n>60
			if ce_ and(per==0. or per==1.):Snd.sfx("puerta",-10.);M.texto("¡Abrimos!" if q_==0. else "¡Hasta mañana!",p+Vector2(0,-50),Color("fff0c8"))
			per=move_toward(per,q_,.014)
func dib(e:Lapiz)->void:
	if M.sala!="" and sala!="" and sala!=M.sala and t!="puerta":return
	var o:=Vector2(c.x*16,c.y*16)+des;var m:=o+Vector2(8,8);var C:=Color(2.4,2.3,2.1) if fl>3 else Color.WHITE
	match t:
		"puerta":
			if s==1:return
			var l:String=d.l;var kk:String={k="madera",v="verja",j="jefe",g="grieta",s="sellada"}[d.k]
			if l in["N","S"]:e.obj("o_pt_"+kk,o+Vector2(16,14 if l=="N" else 4),0.,0. if l=="N" else PI,C,1.22)
			else:e.obj("o_pt_"+kk,o+Vector2(12 if l=="O" or l=="W" else 4,16),0.,PI*.5 if l=="O" or l=="W" else -PI*.5,C,1.22)
		"roca","olla","mata":if s==0:e.obj("o_"+(t if t!="mata" or M.map.id!="a" else "mata_a"),m,0.,float((c.x*7+c.y*13)%63)*.1,C)
		"rocon":if s==0:e.obj("o_rocon",o+Vector2(16,16),0.,float(c.x%6),C)
		"bloque":e.obj("o_bloque",m,0.,0.,C)
		"bloqueg":e.obj("o_bloqueg",o+Vector2(16,16),0.,0.,C)
		"placa","prisa":e.obj("o_"+t+str(mini(s,1)),m)
		"gemela":
			e.obj("o_placa%d"%mini(s,1),m);var g:=.5+.5*sin(M.n*.08);e.aro(m,4.,11.,1.6,Color(1,.8,.3,.35+.5*g) if s==0 else Color(.4,1,.7,.9),true)
		"placag":e.obj("o_placag%d"%mini(s,1),o+Vector2(16,16))
		"inter":e.obj("o_inter%d"%mini(s,1),m,0.,0.,C)
		"palanca":e.obj("o_inter%d"%mini(s,1),m,0.,0.,C);e.obj("o_marca",m,24.+sin(n*.1)*2.,n*.05,Color(.5,.8,1.4) if s==0 else Color.WHITE)
		"antorcha":
			e.obj("o_antorcha%d"%(4 if s==0 else int(n/6.)%4),m)
			if s==1:e.halo(m,20.,40.,Color(1,.5,.18,.42+.06*sin(n*.3)))
		"cristal":
			e.obj("o_cristal%d"%mini(s,1),m,0.,0.,C)
			if s==1:e.halo(m,11.,26.,Color(.3,1.,.9,.5))
		"ojo":e.fig("b_ojo",m,0.,atan2(M.yo.p.x-m.x,M.yo.p.y-m.y) if M.yo else 0.,8 if k>20 else int(n/9.)%6,8 if k>20 else int(n/9.+1)%6,fposmod(n/9.,1.),Color(1.5,.8,.8) if k<18 and M.sala==sala else Color.WHITE)
		"poste":e.obj("o_poste",m)
		"molino":e.obj("o_poste",m);e.obj("o_molino%d"%(int(n/(3. if s else 40.))%4),m+Vector2(0,5),20.)
		"portal":
			var co:=Color(.5,.85,1.) if d.k=="1" else(Color(1,.72,.4) if d.k=="2" else Color(.6,1,.5));e.obj("o_portal%d"%(int(n/6.)%4),m);e.halo(m,6.,30.,Color(co,.5))
			for i in 7:var h:=fposmod(n*.011+i*.143,1.);e.mota(Lapiz.v3(m+Vector2.from_angle(i*2.4+n*.03)*7.,h*26.),1.8*(1.-h),Color(co,1.-h),0,true)
		"raiz":
			if s==0:e.obj("o_raiz",m,0.,float(c.x%4),C)
			elif s==2:e.obj("o_fuego%d"%(int(n/4.)%3),m,6.,0.,Color.WHITE,1.5);e.halo(m,10.,30.,Color(1,.45,.15,.6))
		"rendija":e.obj("o_rendija",m);e.obj("o_flecha",m,24.+sin(n*.1)*2.,0.,Color(.9,.6,1.4))
		"cofre":
			if s==2:return
			var g:bool=d.k in["C","D"]
			if d.k in["d","D"] and k>0:e.halo(m,10.,(18.-k*.3)*2.,Color(1,1,1,.5))
			e.obj(("o_cofron" if g else "o_cofre")+str(mini(s,1)),m,0.,0.,C,1.08)
			if s==0:var h:=n%(50 if g else 90);if h<12:e.mota(Lapiz.v3(m+Vector2(5,8),14.),7.*sin(h/12.*PI),Color(1,.95,.7),3)
		"cartel":e.obj("o_cartel",m)
		"pinchos":e.obj("o_pinchos%d"%int(M.pin),m)
		"llama":e.obj("o_lanzallamas",m)
		"entrada":
			if d.to in["s3","s4"]:e.obj("o_portico1" if d.to=="s3" else "o_portico3",o+Vector2(16,17))
			if s==0:
				if d.g=="y":for i in 2:e.obj("o_raiz",o+Vector2(8+i*16,20),0.,i*2.)
				else:e.obj("o_rocon" if d.g=="g" else "o_pt_sellada",o+Vector2(a*8,b*8+2),0.,0.,Color.WHITE,1. if d.g=="g" else 1.22)
		"casa":
			if per>.01:
				var g_:=float(d.get("gi",0.));var u_:=Vector2(sin(g_),cos(g_));var b_:Vector2=o+Vector2(a*8,2)+d.get("off",Vector2.ZERO)+u_*3.6
				for i in 6:var z_:=i*3.7+22.*(1.-per);if z_<19.5:e.obj("o_lama",b_,z_,g_)
			var K:=Color(d.get("col","c83c3c"));e.obj("o_portico%d"%(0 if K.h<.04 or K.h>.93 else(3 if K.h<.2 else(2 if K.h<.46 else(1 if K.h<.68 else 4)))),o+Vector2(a*8,2)+d.get("off",Vector2.ZERO),0.,float(d.get("gi",0.)))
			var gi:=float(d.get("gi",0.));e.obj("rot_"+str(d.get("to","")),o+Vector2(a*8,2)+d.get("off",Vector2.ZERO)+Vector2(sin(gi),cos(gi))*11.,38.,gi)
		"banco":e.obj("o_hoguera%d"%(int(n/7.)%4),m);e.halo(m,12.,54.,Color(1,.5,.2,.45+.08*sin(n*.2)));_chispas(e,m)
func _chispas(e:Lapiz,m:Vector2)->void:for i in 6:var h:=fposmod(n*.014+i*.167,1.);e.mota(Lapiz.v3(m+Vector2(sin(i*2.4+n*.04),cos(i*3.1))*5.*(1.-h*.4),12.+h*30.),1.7*(1.-h),Color(1,.6+.3*(1.-h),.2,1.-h),0,true)
