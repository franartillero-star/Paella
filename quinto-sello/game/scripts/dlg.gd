class_name Dlg extends Control
## Escenas con retrato, texto que se escribe solo y preguntas
static var CX:=_cx()
static func _cx()->Dictionary:
	var L:Array=JSON.parse_string(FileAccess.get_file_as_string("res://gfx/caras.json"));var o:={}
	for i in L.size():o[L[i]]=i
	for k in Guion.SP:o[k]=o[Guion.SP[k]]
	return o
var j:Node;var act:=false;var L:=[];var i:=0;var k:=0.;var cb:=Callable();var cola:=[];var n:=0;var pb:=0;var sal:=0;var q:={};var sel:=0;var ids:="";var dt_:=0
func _ready()->void:set_anchors_preset(PRESET_FULL_RECT);mouse_filter=MOUSE_FILTER_IGNORE
func pon(id:String,c:Callable)->void:
	if act:cola.append([id,c]);return
	if not Guion.TX.esc.has(id):
		if c.is_valid():c.call()
		return
	act=true;ids=id;L=Guion.TX.esc[id];cb=c;i=0;k=0.;n=0;sal=0;pb=65535;_voz();j.cambia_ocu()
func quiz(Q:Array,c:Callable)->void:q={Q=Q,i=0,c=c,ok=true};sel=0;act=true;L=[];n=0;pb=65535;dt_=0;j.cambia_ocu()
func _voz()->void:Snd.dice(L[i][0],L[i][2]);dt_=0
func _sig()->void:
	i+=1;k=0.
	if i>=L.size():_fin()
	else:_voz();Snd.sfx("texto",-10.)
func _fin()->void:
	act=false;L=[];Snd.calla();var c:=cb;cb=Callable();j.cambia_ocu()
	if c.is_valid():c.call()
	if not act and cola.size()>0:var x:Array=cola.pop_front();pon(x[0],x[1])
func salta()->void:
	if act and L.size()>0:_fin()
func toca(p:Vector2)->void:
	if not act:return
	if q.size()>0:
		for a in 3:if Rect2(size.x*.5-90,70+a*22,180,20).has_point(p):sel=a;_resp()
		return
	if Rect2(size.x-60,0,60,22).has_point(p) and n>20:_fin();return
	_av()
func _av()->void:
	if n<8:return
	if k<L[i][2].length():k=999.
	else:_sig()
func _resp()->void:
	var Q:Array=q.Q[q.i];if sel!=int(Q[2]):q.ok=false
	Snd.sfx("mision" if sel==int(Q[2]) else "no");q.i+=1;sel=0
	if q.i>=q.Q.size() or not q.ok:var c:Callable=q.c;var ok:bool=q.ok;q={};act=false;j.cambia_ocu();c.call(ok)
func _physics_process(_d:float)->void:
	queue_redraw()
	if not act:return
	n+=1;var b:=G.bits();var p:=b&~pb;pb=b
	if q.size()>0:
		if p&G.ABA:sel=(sel+1)%3;Snd.sfx("menu")
		if p&G.ARR:sel=(sel+2)%3;Snd.sfx("menu")
		if p&G.ATQ and n>10:_resp()
		return
	k+=.75;dt_+=1
	if int(k)%5==0 and k<L[i][2].length() and not Snd.hablando():Snd.sfx("texto",-16.,1.2)
	if p&(G.ATQ|G.ESQ|G.OBJ):_av()
	if b&(G.MEN):
		sal+=1;if sal>30:_fin()
	else:sal=0
func _draw()->void:
	if not act:return
	var V:=size
	if q.size()>0:
		var Q:Array=q.Q[q.i];draw_rect(Rect2(Vector2.ZERO,V),Color(.04,.02,.1,.6));T.marco(self,Rect2(V.x*.5-120,24,240,36));T.ml(self,Q[0],Vector2(V.x*.5-110,40),220,T.CRE)
		for a in 3:var r:=Rect2(V.x*.5-90,70+a*22,180,20);T.marco(self,r,Color("5c3c9c") if a==sel else Color("241a48"),T.ORO if a==sel else Color("7c6ca8"));T.s(self,Q[1][a],Vector2(V.x*.5,r.position.y+13),Color.WHITE,0)
		return
	var e:Array=L[i];var N_:bool=e[0]=="N";var W:=minf(V.x-12,340.);var r:=Rect2(roundf(V.x*.5-W*.5),V.y-61,W,56);T.marco(self,r,Color("1c1440") if not N_ else Color("101820"),T.ORO if not N_ else Color("6c9c98"));var x0:=r.position.x+8;var tw:=W-16
	if not N_:
		var iz:=true;var co:Color=Dat.H[e[0]].col if Dat.H.has(e[0]) else Color("3c8c84");var fx_:=r.position.x+5;draw_rect(Rect2(fx_-1,r.position.y+4-1,50,50),Color("0c0618"));draw_rect(Rect2(fx_,r.position.y+4,48,48),co.darkened(.35));for a in 6:draw_rect(Rect2(fx_,r.position.y+4+a*8,48,4),co.darkened(.42))
		var hab:bool=k<e[2].length() or Snd.hablando();var fi:=2 if e[1]==1 else(1 if hab and n%12<6 else 0);draw_texture_rect_region(G.tex("caras"),Rect2(fx_,r.position.y+4,48,48),Rect2(int(CX.get(e[0],0))*48,fi*48,48,48));x0=fx_+54;tw=W-66
		var nm:String=Guion.NOM[e[0]];var nw:=T.w(nm)+10;draw_rect(Rect2(x0-3,r.position.y-7,nw,13),Color("0c0618"));draw_rect(Rect2(x0-2,r.position.y-6,nw-2,11),co);T.s(self,nm,Vector2(x0+3,r.position.y+3),Color.WHITE)
	var t:String=e[2];var ls:=T.lines(t,tw-4);var q_:=int(k);var y:=r.position.y+17.-(3. if ls.size()>3 else 0.);var hh:=11. if ls.size()<=3 else 10.
	for l in ls:
		if q_<=0:break
		T.s(self,l.substr(0,q_),Vector2(x0,y),T.CRE if not N_ else Color("c0f0e8"),-1,false);q_-=l.length()+1;y+=hh
	if k>=t.length() and n%30<18:Ent.cosa(self,"flecha",Vector2(r.end.x-9,r.end.y-6))
	if n>40:T.s(self,"SALTAR ▶▶" if G.used_touch else "SALTAR: MENÚ",Vector2(V.x-5,13),Color(1,1,1,.6),1);if sal>0:draw_rect(Rect2(V.x-60,16,55*sal/30.,2),T.ORO)
