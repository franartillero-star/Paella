class_name Cosa extends Ent
## Piezas fijas: cofres, bloques, puertas, palancas, placas, carteles, puertas de casas…
var s:=0;var c:=Vector2i.ZERO;var a:=1;var b:=1;var d:={};var k:=0;var des:=Vector2.ZERO;var clave:="";var sala:="";var mov:=0;var esc:=false;var ini:=Vector2i.ZERO;var cont:=0;var fl:=0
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
func dib(ci:CanvasItem)->void:
	var o:=Vector2(c.x*16,c.y*16)+des;var m:=o+Vector2(8,8);var C:=Color(0,0,0) if fl>3 else Color.WHITE
	match t:
		"puerta":
			if s==1:return
			var l:String=d.l;var kk:String={k="pt_madera",v="pt_verja",j="pt_jefe",g="pt_grieta",s="pt_sellada"}[d.k]
			if l in["N","S"]:cosa(ci,kk,o+Vector2(16,16))
			else:
				if d.k=="g":cosa(ci,kk,o+Vector2(16,16))
				else:cosa(ci,kk,o+Vector2(16,16))
		"roca","olla","mata":
			if s==0:cosa(ci,t if t!="mata" or M.map.id!="a" else "mata_a",m,false,C)
		"rocon":if s==0:cosa(ci,"rocon",o+Vector2(16,16),false,C)
		"bloque":cosa(ci,"bloque",m)
		"bloqueg":cosa(ci,"bloqueg",o+Vector2(16,16))
		"placa","prisa":cosa(ci,t+str(mini(s,1)),m)
		"gemela":
			cosa(ci,"placa%d"%mini(s,1),m);var g:=.5+.5*sin(M.n*.08);ci.draw_rect(Rect2(o-Vector2(1,1),Vector2(18,18)),Color(1,.8,.3,.35+.5*g) if s==0 else Color(.4,1,.7,.9),false,1.)
		"placag":cosa(ci,"placag%d"%mini(s,1),o+Vector2(16,16))
		"inter":cosa(ci,"inter%d"%mini(s,1),m)
		"palanca":cosa(ci,"inter%d"%mini(s,1),m);cosa(ci,"gota2" if s==0 else "marca",m+Vector2(0,-14+sin(n*.1)*2))
		"antorcha":cosa(ci,"antorcha%d"%(4 if s==0 else int(n/6.)%4),m+Vector2(0,-4))
		"cristal":cosa(ci,"cristal%d"%mini(s,1),m)
		"ojo":ci.draw_texture_rect_region(G.tex("bichos"),Rect2((m+Vector2(-12,-14)).round(),Vector2(24,24)),Rect2(int(Bicho.IX.get("ojo",0))*24,(0 if k>20 else 1)*24,24,24),Color(1.4,.8,.8) if k<18 and M.sala==sala else Color.WHITE)
		"poste":cosa(ci,"poste",m)
		"molino":cosa(ci,"poste",m);cosa(ci,"molino%d"%(int(n/(3. if s else 40.))%4),m+Vector2(0,-9))
		"portal":cosa(ci,"portal%d"%(int(n/6.)%4),m,false,Color(1,1,1,.9) if d.k=="1" else(Color(1,.8,.6,.9) if d.k=="2" else Color(.7,1,.6,.9)))
		"raiz":
			if s==0:
				ci.draw_line(o+Vector2(2,14),o+Vector2(7,3),Color("6c3c20"),3.);ci.draw_line(o+Vector2(8,15),o+Vector2(11,4),Color("8c5830"),3.);ci.draw_line(o+Vector2(1,8),o+Vector2(15,11),Color("a06834"),3.);ci.draw_line(o+Vector2(14,2),o+Vector2(9,13),Color("6c3c20"),2.)
			elif s==2:cosa(ci,"fuego%d"%(int(n/4.)%3),m)
		"rendija":ci.draw_rect(Rect2(o,Vector2(16,16)),Color("0c0618"));ci.draw_rect(Rect2(o,Vector2(4,16)),Color("7c5c94"));ci.draw_rect(Rect2(o+Vector2(12,0),Vector2(4,16)),Color("5c4070"));cosa(ci,"flecha",m+Vector2(0,sin(n*.1)*2),false,Color(.8,.5,1,.8))
		"cofre":
			if s==2:return
			var g:bool=d.k in["C","D"]
			if d.k in["d","D"] and k>0:cosa(ci,"humo%d"%clampi(3-int(k/6.),0,3),m)
			cosa(ci,("cofron" if g else "cofre")+str(mini(s,1)),m+Vector2(0,-3 if g else 0))
			if g and s==0 and n%50<5:cosa(ci,"chispa1",m+Vector2(6,-8))
		"cartel":cosa(ci,"cartel",m)
		"pinchos":cosa(ci,"pinchos%d"%int(M.pin),m)
		"llama":cosa(ci,"lanzallamas",m)
		"entrada":
			if s==0:
				if d.g=="y":for i in 5:ci.draw_line(o+Vector2(i*7,30),o+Vector2(26-i*4,2+i%2*3),Color("6c3c20") if i%2 else Color("a06834"),3.)
				else:cosa(ci,"rocon" if d.g=="g" else "pt_sellada",o+Vector2(a*8,b*8+2))
		"casa":
			ci.draw_rect(Rect2(o+Vector2(1,-8),Vector2(a*16-2,24)),Color("180c20"));ci.draw_rect(Rect2(o+Vector2(3,-6),Vector2(a*16-6,22)),Color("ffd878"));ci.draw_rect(Rect2(o+Vector2(a*8-1,-6),Vector2(2,22)),Color("a86830"));ci.draw_rect(Rect2(o+Vector2(3,8),Vector2(a*16-6,1)),Color("a86830"))
			var K:=Color(d.get("col","c83c3c"))
			for i in a*4:ci.draw_rect(Rect2(o+Vector2(i*4-1,-14),Vector2(4,6)),K if i%2 else Color("f8f0e0"))
			ci.draw_rect(Rect2(o+Vector2(-1,-15),Vector2(a*16+2,2)),K.darkened(.4))
		"banco":cosa(ci,"hoguera%d"%(int(n/8.)%2),m)
