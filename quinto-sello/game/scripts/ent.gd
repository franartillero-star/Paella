class_name Ent extends RefCounted
## Cualquier cosa que vive en el mundo. p = pies en pixeles, z = altura
static var M:Mundo=null
var id:=0;var t:="";var p:=Vector2.ZERO;var z:=0.;var vz:=0.;var v:=Vector2.ZERO;var hw:=5.;var hh:=6.;var fin:=false;var n:=0;var y0:=0. ## y0: ajuste del orden de dibujo
enum{AND=1,NADA=2,VUELA=4,FANT=8,SALTO=16}
func upd()->void:pass
func son(n_:String,vol:=0.,pit:=1.,pv:=.05)->void:Snd.sfx(n_,vol,pit,pv,p)
func dib(_c:CanvasItem)->void:pass
func cabe(q:Vector2,mo:int)->bool:
	var x0:=floori((q.x-hw)/16.);var x1:=floori((q.x+hw-.01)/16.);var ya:=floori((q.y-hh)/16.);var yb:=floori((q.y-.01)/16.)
	for y in range(ya,yb+1):
		for x in range(x0,x1+1):
			if not M.pasa(x,y,mo,self):return false
	return true
## avanza resbalando por las paredes y ayudando a doblar esquinas. Devuelve los ejes en los que ha chocado
func mueve(d:Vector2,mo:=AND,ayuda:=false)->Vector2:
	var ch:=Vector2.ZERO;var L:=maxf(absf(d.x),absf(d.y));var k:=maxi(1,ceili(L/5.));var s:=d/k
	for i in k:
		if s.x!=0.:
			if cabe(p+Vector2(s.x,0),mo):p.x+=s.x
			else:
				ch.x=signf(s.x)
				if ayuda and absf(s.y)<absf(s.x)*.4:
					for e in[-1.,1.]:
						if cabe(p+Vector2(s.x,e*7.),mo) and cabe(p+Vector2(0,e*1.),mo):p.y+=e*minf(1.,absf(s.x));break
		if s.y!=0.:
			if cabe(p+Vector2(0,s.y),mo):p.y+=s.y
			else:
				ch.y=signf(s.y)
				if ayuda and absf(s.x)<absf(s.y)*.4:
					for e in[-1.,1.]:
						if cabe(p+Vector2(e*7.,s.y),mo) and cabe(p+Vector2(e*1.,0),mo):p.x+=e*minf(1.,absf(s.y));break
	return ch
static var SOM:=false;static var SV:=Vector2.ZERO ## pasada de sombras tumbadas
const OF:=[2,1,0,1,2,3,4,3];const OX:=[true,true,false,false,false,false,false,true]
var oc:=2;var umb:=0. ## octante de cara y cuanto le tapa la sombra
func octa(f:Vector2)->void: ## cambia de octante con un poco de resistencia para que no tiemble
	if f.length()<.05:return
	var a:=f.angle();if absf(angle_difference(oc*PI/4,a))>PI/8+.14:oc=wrapi(roundi(a/(PI/4)),0,8)
## una figura de una hoja: src recorte, o origen dentro del recorte
static func lam(c:CanvasItem,tx:Texture2D,src:Rect2,q:Vector2,o:Vector2,flip:=false,m:=Color.WHITE)->void:
	if SOM:
		c.draw_set_transform_matrix(Transform2D(Vector2(1,0),Vector2(-SV.x,-SV.y),q));c.draw_texture_rect_region(tx,Rect2(Vector2(o.x-src.size.x if flip else -o.x,-o.y),Vector2(-src.size.x if flip else src.size.x,src.size.y)),src,Color(1,1,1,m.a*Vista.SK));c.draw_set_transform_matrix(Transform2D.IDENTITY);return
	c.draw_texture_rect_region(tx,Rect2((q-Vector2(src.size.x-o.x if flip else o.x,o.y)).round(),Vector2(-src.size.x if flip else src.size.x,src.size.y)),src,m)
func tono(m:Color)->Color:return m if umb<.01 or m.r+m.g+m.b<.01 else Color(m.r*(1.-.36*umb),m.g*(1.-.34*umb),m.b*(1.-.18*umb),m.a)
static func cosa(c:CanvasItem,k:String,q:Vector2,flip:=false,m:=Color.WHITE,cen:=true)->void: ## dibuja una pieza de cosas.png centrada en q
	if SOM:return
	var r=Mundo.CO.get(k)
	if r==null:return
	var s:=Vector2(r[2],r[3]);var g:=Vector2(s.x-r[4] if flip else r[4],r[5]);var o:=(q-g if cen else q).round();c.draw_texture_rect_region(Mundo.TC,Rect2(o,Vector2(-s.x if flip else s.x,s.y)),Rect2(r[0],r[1],r[2],r[3]),m)
func sombra(c:CanvasItem,g:=false,k:=1.)->void:cosa(c,"sombrag" if g else "sombra",p+Vector2(0,-1),false,Color(1,1,1,k))
static func ang(a:Vector2,b:Vector2)->float:return absf(a.angle_to(b))
