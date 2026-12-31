class_name Efe extends Ent
## Efectos que se dibujan y desaparecen
const K:={chispa=[4,3],humo=[4,5],boom=[5,4],aro=[4,4],gota=[3,6],polvo=[4,4],zeta=[1,40],tajo=[4,3]}
var k:=0;var txt:="";var col:=Color.WHITE;var ex:=0
func _init(kind:="",q:=Vector2.ZERO,s:="",c:=Color.WHITE)->void:t=kind;p=q;txt=s;col=c;y0=12
func upd()->void:
	k+=1
	if t=="txt":p.y-=.5 if k<20 else .1;fin=k>46
	else:fin=k>=K[t][0]*K[t][1]
func dib(c:CanvasItem)->void:
	if t=="txt":T.s(c,txt,p,col,0);return
	var i:=mini(int(k/float(K[t][1])),K[t][0]-1)
	if t=="tajo":cosa(c,"tajo%d"%(ex*4+i),p);return
	cosa(c,("humo" if t=="polvo" else t)+(str(i) if t!="zeta" else ""),p,false,Color(1,1,1,.6) if t=="polvo" else col)
