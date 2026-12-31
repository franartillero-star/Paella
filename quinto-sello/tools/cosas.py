"""Objetos, piezas de mazmorra, armas y efectos. Hoja unica con indice json."""
from bichos import *
from casas import MAD,HI,VEN,BL
C={}
def c(n,w=16,h=16,f=1,borde=True):
    def d(fn):
        for k in range(f):z=Pz(w,h);fn(z,k);C[n+(f'{k}' if f>1 else '')]=contorno(z.a(),O) if borde else z.a()
        return fn
    return d
CE=H('b86808 e8981c fcc840 fce48c fffbe0')
def cana(z,n): # vaso de cana: la vida
    z.g([(3,3),(12,3),(11,14),(4,14)],(190,214,230));z.g([(4,4),(11,4),(10,13),(5,13)],(60,56,84))
    if n:z.g([(4,4 if n==2 else 9),(11,4 if n==2 else 9),(10,13),(5,13)],CE[2]);z.r(9,5 if n==2 else 9,1,8 if n==2 else 4,CE[1]);z.r(5,5 if n==2 else 9,1,7 if n==2 else 4,CE[3])
    if n==2:z.r(3,1,10,4,CE[4]);z.r(4,0,3,1,CE[4]);z.r(9,0,2,1,CE[4]);z.r(3,4,3,2,CE[4])
for i in range(3):c(f'cana{i}')(lambda z,k,i=i:cana(z,i))
c('barril')(lambda z,k:(z.e(2,1,12,14,MA[2]),z.r(2,4,12,8,MA[2]),z.r(3,4,2,8,MA[3]),z.r(2,4,12,1,GR[2]),z.r(2,11,12,1,GR[2]),z.r(6,6,4,3,CE[2])))
c('duro',f=4)(lambda z,k:(z.e(8-(5,4,1,4)[k],3,(10,8,3,8)[k],10,AM[2]),z.e(8-(3,2,1,2)[k],5,(6,4,1,4)[k],6,AM[3]),z.r(7,6,1,4,AM[0]) if k!=2 else None))
c('billete')(lambda z,k:(z.r(1,4,14,8,VE[2]),z.r(2,5,12,6,VE[3]),z.e(6,5,5,6,VE[1])))
c('nervio')(lambda z,k:z.g([(9,1),(3,9),(7,9),(5,15),(13,6),(9,6)],AM[2]) or z.g([(9,1),(3,9),(7,9)],AM[4]))
c('llave')(lambda z,k:(z.e(2,2,8,8,AM[2]),z.e(4,4,4,4,O),z.l((8,8),(13,13),AM[2],2),z.r(11,13,2,2,AM[2]),z.r(13,10,2,2,AM[2])))
c('llavon')(lambda z,k:(z.e(1,1,10,10,RO[2]),z.e(4,4,4,4,O),z.l((9,9),(14,14),AM[3],2),z.r(10,13,3,2,AM[3]),z.r(13,9,2,3,AM[3]),z.p(3,3,RO[4])))
c('plano')(lambda z,k:(z.r(2,2,12,12,HU[2]),z.l((3,5),(8,8),RO[2]),z.l((8,8),(12,4),RO[2]),z.r(4,10,4,2,AZ[2]),z.r(10,9,2,3,VE[2])))
c('brujula')(lambda z,k:(z.e(1,1,14,14,AM[1]),z.e(3,3,10,10,HU[4]),z.g([(8,3),(10,8),(6,8)],RO[2]),z.g([(8,13),(10,8),(6,8)],AZ[1])))
for i,(n,P) in enumerate((('sello1',AZ),('sello2',VE),('sello3',NA),('sello4',TU),('sello5',MO))):c(n)(lambda z,k,P=P,i=i:(z.g([(8,0),(15,5),(13,14),(3,14),(1,5)],P[1]),z.g([(8,1),(14,5),(8,8)],P[3]),z.g([(8,1),(2,5),(8,8)],P[2]),z.g([(2,5),(8,8),(3,13)],P[3]),z.e(5,5,6,6,O),z.r(7,6,2,4,P[4]),z.r(6,7,4,2,P[4]) if i%2 else None))
# objetos de la bandolera
c('petardos')(lambda z,k:(z.r(3,5,4,10,RO[2]),z.r(9,5,4,10,RO[2]),z.r(6,4,4,11,RO[3]),z.r(3,8,10,2,AM[2]),z.l((8,4),(11,1),MA[3]),z.e(10,0,4,4,AM[3])))
c('chancla')(lambda z,k:(z.e(2,2,8,8,AZ[2]),z.g([(3,7),(9,4),(14,12),(10,15)],AZ[2]),z.e(9,9,6,6,AZ[1]),z.l((4,8),(6,4),RO[2],2),z.l((6,4),(10,5),RO[2],2)))
c('tirachinas')(lambda z,k:(z.l((8,15),(8,9),MA[2],3),z.l((8,9),(3,3),MA[2],2),z.l((8,9),(13,3),MA[2],2),z.l((3,3),(8,6),RO[1]),z.l((13,3),(8,6),RO[1]),z.r(7,5,3,3,GR[3])))
c('cana_p')(lambda z,k:(z.l((2,14),(12,2),MA[3],2),z.l((12,2),(13,10),HU[4]),z.r(12,10,3,2,RO[2]),z.l((14,12),(12,14),GR[3]),z.e(2,9,5,5,GR[2])))
c('farol')(lambda z,k:(z.r(5,1,6,2,GR[1]),z.g([(4,4),(12,4),(13,12),(3,12)],AM[2]),z.r(6,5,4,6,AM[4]),z.r(3,12,10,2,GR[1]),z.r(3,3,10,1,GR[1])))
c('levante')(lambda z,k:(z.l((3,15),(10,6),MA[2],2),z.e(8,1,7,7,TU[2]),z.e(10,3,3,3,TU[4]),z.l((1,4),(6,4),TU[3]),z.l((2,7),(6,7),TU[3])))
c('poniente')(lambda z,k:(z.l((3,15),(10,6),MA[2],2),z.g([(12,0),(15,4),(12,9),(8,4)],AZ[2]),z.g([(12,0),(15,4),(12,4)],AZ[4]),z.p(3,4,AZ[4]),z.p(5,7,AZ[4])))
c('torcida')(lambda z,k:(z.e(1,2,14,13,MO[1]),z.e(3,4,10,9,O),z.l((5,11),(11,5),RO[3],2),z.l((8,8),(5,11),TU[3],2),z.r(6,0,4,3,MO[2])))
c('bocata')(lambda z,k:(z.e(1,4,14,6,MA[3]),z.r(1,8,14,3,VE[2]),z.r(2,9,12,1,RO[2]),z.e(1,9,14,5,MA[2]),z.r(4,5,4,1,MA[4])))
c('termo')(lambda z,k:(z.r(5,3,6,12,RO[2]),z.r(5,3,2,12,RO[3]),z.r(6,0,4,3,GR[3]),z.r(5,8,6,2,HU[4])))
c('flotador')(lambda z,k:(z.e(1,5,14,10,AM[2]),z.e(5,8,6,4,O),z.e(9,1,6,6,AM[2]),z.r(14,4,2,2,NA[2]),z.p(12,3,O)))
c('botas')(lambda z,k:(z.r(2,3,4,8,NA[2]),z.r(2,9,6,4,NA[1]),z.r(9,3,4,8,NA[2]),z.r(9,9,6,4,NA[1]),z.r(2,13,6,1,HU[4]),z.r(9,13,6,1,HU[4])))
c('guantes')(lambda z,k:(z.r(2,4,5,7,MA[3]),z.r(2,11,5,3,RO[2]),z.r(9,4,5,7,MA[3]),z.r(9,11,5,3,RO[2]),z.r(2,2,1,3,MA[3]),z.r(4,1,1,3,MA[3]),z.r(6,2,1,3,MA[3]),z.r(9,2,1,3,MA[3]),z.r(11,1,1,3,MA[3]),z.r(13,2,1,3,MA[3])))
ESP=[(MA,'palo'),(GR,'hierro'),(AZ,'levantina'),(AM,'sello')]
for i,(P,n) in enumerate(ESP):c(f'espada{i+1}')(lambda z,k,P=P:(z.l((3,12),(13,2),P[2],3),z.l((3,11),(12,2),P[4]),z.l((2,9),(6,13),AM[1],2),z.l((1,14),(3,12),MA[1],2)))
for i,P in enumerate((MA,GR,AM)):c(f'escudo{i+1}')(lambda z,k,P=P:(z.g([(2,2),(14,2),(14,8),(8,15),(2,8)],P[1]),z.g([(3,3),(8,3),(8,13),(3,8)],P[3]),z.r(6,5,4,4,RO[2])))
for i,P in enumerate((GR,VE,AM)):c(f'ropa{i+1}')(lambda z,k,P=P:(z.g([(4,2),(12,2),(15,6),(12,7),(12,14),(4,14),(4,7),(1,6)],P[2]),z.r(5,3,2,11,P[3]),z.r(7,2,3,3,O)))
for i,P in enumerate((RO,VE,AZ,AM,MO,TU)):c(f'anillo{i+1}')(lambda z,k,P=P:(z.e(3,5,10,10,AM[2]),z.e(5,7,6,6,(0,0,0,0)),z.g([(8,0),(12,4),(8,8),(4,4)],P[2]),z.p(7,3,P[4])))
c('foto')(lambda z,k:(z.r(1,2,14,12,HU[4]),z.r(2,3,12,8,AZ[2]),[z.r(3+i*2,7,1,3,(RO,VE,NA,AM,MO)[i][2]) for i in range(5)],z.r(13,7,1,3,O)))
c('carta')(lambda z,k:(z.r(1,3,14,10,HU[3]),z.l((1,3),(8,9),HU[0]),z.l((14,3),(8,9),HU[0]),z.r(7,8,3,3,RO[2])))
c('hierba')(lambda z,k:(z.l((8,15),(8,5),VE[1]),[z.e(x,y,5,4,VE[2]) for x,y in((3,3),(8,2),(2,8),(9,7))],z.r(6,12,5,2,RO[2])))
c('pan')(lambda z,k:(z.e(1,4,14,10,MA[2]),z.e(2,3,12,8,MA[3]),z.l((5,5),(4,9),MA[1]),z.l((9,4),(8,8),MA[1])))
c('pieza')(lambda z,k:(z.g([(2,2),(13,3),(12,8),(14,13),(8,12),(3,14),(4,8)],HU[2]),z.l((4,5),(10,6),NA[1]),z.e(6,7,4,4,NA[1])))
# ---- piezas de mazmorra
def olla(z,k):z.e(2,4,12,11,NA[1]);z.e(3,4,9,9,NA[2]);z.r(4,2,8,3,NA[1]);z.r(4,2,8,1,NA[3]);z.r(3,8,10,1,HU[3]);z.r(5,6,2,2,NA[4])
c('olla')(olla)
c('mata')(lambda z,k:masa(z,1,2,14,13,VE,3,True));c('mata_a')(lambda z,k:masa(z,1,2,14,13,H('2a2050 3a2c68 4c3c80 645298 8c74b4'),3,True))
def cofre(z,k,P=MA,G=AM):
    z.r(1,6,14,9,P[1]);z.r(2,7,12,7,P[2])
    if k:z.r(1,1,14,5,P[1]);z.r(2,2,12,3,P[0]);z.r(2,6,12,3,O)
    else:z.e(1,2,14,9,P[2]);z.r(1,6,14,2,P[3]);z.r(1,8,14,1,G[1]);z.r(6,7,4,4,G[2]);z.p(7,9,O)
    z.r(1,6 if k else 4,1,10,G[1]);z.r(14,6 if k else 4,1,10,G[1])
c('cofre',f=2)(cofre)
c('cofron',32,24,2)(lambda z,k:(z.r(1,9,30,14,RO[1]),z.r(3,11,26,11,RO[2]),(z.r(1,1,30,8,RO[0]),z.r(3,3,26,5,O),z.r(3,9,26,4,O)) if k else (z.e(1,1,30,14,RO[2]),z.e(4,2,20,7,RO[3]),z.r(1,8,30,2,AM[2]),z.r(13,8,6,7,AM[2]),z.r(15,11,2,3,O)),z.r(1,6,2,17,AM[1]),z.r(29,6,2,17,AM[1]),z.r(1,21,30,2,AM[1])))
c('bloque')(lambda z,k:(z.r(0,0,16,16,GR[1]),z.r(1,1,14,11,GR[3]),z.r(2,2,12,9,GR[2]),z.r(1,1,14,1,GR[4]),z.r(5,4,6,5,GR[1]),z.r(6,5,4,3,GR[3]),z.r(1,12,14,3,GR[1])))
c('bloqueg',32,32)(lambda z,k:(z.r(0,0,32,32,GR[0]),z.r(1,1,30,23,GR[3]),z.r(3,3,26,19,GR[2]),z.r(1,1,30,2,GR[4]),z.r(1,24,30,7,GR[1]),z.e(9,5,14,14,GR[1]),z.e(11,7,10,10,GR[3]),z.r(14,9,4,6,RO[2]),z.r(12,11,8,2,RO[2]),[z.r(x,26,5,3,GR[2]) for x in(3,13,23)]))
c('roca')(lambda z,k:(masa(z,1,1,14,14,H('4c4038 6c5a4a 8c7660 aa927a c8b498'),2),z.l((5,3),(8,8),O),z.l((8,8),(6,13),O),z.l((8,8),(12,10),O)))
c('rocon',32,32)(lambda z,k:(masa(z,1,2,30,29,H('4c4038 6c5a4a 8c7660 aa927a c8b498'),2),z.l((10,6),(16,15),O),z.l((16,15),(11,26),O),z.l((16,15),(25,19),O),z.l((16,15),(22,6),O)))
c('inter',f=2)(lambda z,k:(z.r(3,10,10,5,GR[1]),z.r(3,10,10,1,GR[3]),z.e(4,3,8,9,(RO,TU)[k][2]),z.e(5,4,3,3,(RO,TU)[k][4])))
c('placa',f=2)(lambda z,k:(z.r(1,1,14,14,GR[0]),z.r(2,2+k,12,12-k,GR[3-k]),z.r(2,2+k,12,1,GR[4-k]),z.r(5,5+k,6,6,AM[1+(1-k)])))
c('placag',32,32,2)(lambda z,k:(z.r(1,1,30,30,GR[0]),z.r(3,3+k,26,26-k,GR[3-k]),z.r(3,3+k,26,1,GR[4-k]),z.e(9,9+k,14,14,(RO,VE)[k][2]),z.e(12,12+k,8,8,GR[3-k])))
c('prisa',f=2)(lambda z,k:(z.r(1,1,14,14,NA[0]),z.r(2,2+k,12,12-k,NA[2] if not k else NA[1]),z.g([(5,4),(11,8),(5,12)],AM[4] if not k else AM[1])))
c('antorcha',16,24,5)(lambda z,k:(z.r(5,14,6,9,GR[1]),z.r(3,12,10,3,GR[2]),z.r(3,12,10,1,GR[4])) if k==4 else (z.r(5,14,6,9,GR[1]),z.r(3,12,10,3,GR[2]),z.g([(3,12),(13,12),(11-k%2,5),(8+(k-1)%2,0+k%3),(5,6)],NA[2]),z.g([(5,12),(11,12),(8,4+k%2)],AM[3]),z.r(7,9,2,3,AM[4])))
c('cristal',f=2)(lambda z,k:(z.r(3,12,10,3,GR[1]),z.g([(8,0),(13,5),(8,13),(3,5)],(MO,TU)[k][2]),z.g([(8,0),(13,5),(8,6)],(MO,TU)[k][4]),z.g([(8,0),(3,5),(8,6)],(MO,TU)[k][3])))
c('pinchos',f=2,borde=False)(lambda z,k:[(z.r(x,y+2,4,3,(24,18,34)),(z.g([(x,y+3),(x+3,y+3),(x+1,y-4)],GR[3]),z.l((x+1,y-3),(x+1,y+2),GR[4])) if k else z.p(x+1,y+2,GR[2])) for x in(2,9) for y in(4,11)])
c('poste')(lambda z,k:(z.r(5,3,6,12,MA[2]),z.r(5,3,2,12,MA[3]),z.e(4,1,8,5,MA[3]),z.r(4,8,8,2,AM[2]),z.r(3,14,10,2,MA[1])))
c('lanzallamas')(lambda z,k:(z.r(1,1,14,14,GR[1]),z.r(2,2,12,3,GR[3]),z.e(3,4,10,10,O),z.e(5,6,6,6,RO[2])))
c('molino',f=4)(lambda z,k:[z.g([(8,8),(8+7*np.cos(a+k*.4),8+7*np.sin(a+k*.4)),(8+6*np.cos(a+.6+k*.4),8+6*np.sin(a+.6+k*.4))],(TU[3],HU[3])[i%2]) for i,a in enumerate((0,1.57,3.14,4.71))]+[z.r(7,7,2,2,O)])
c('cartel')(lambda z,k:(z.r(7,9,2,6,MA[1]),z.r(1,2,14,8,MA[2]),z.r(1,2,14,1,MA[4]),z.r(3,5,9,1,MA[0]),z.r(3,7,6,1,MA[0])))
c('hoguera',f=2)(lambda z,k:(z.l((2,14),(13,11),MA[1],2),z.l((3,11),(13,14),MA[2],2),z.g([(3,12),(13,12),(10+k,5),(8-k,1),(5,6)],NA[2]),z.g([(5,12),(11,12),(8,6)],AM[3])))
c('portal',32,32,4)(lambda z,k:[z.e(2+i*3,2+i*3,28-i*6,28-i*6,(MO[(i+k)%4],TU[(i+k)%4])[i%2]) for i in range(5)])
c('banco_s',32,24)(lambda z,k:(z.r(2,12,28,8,MA[2]),z.r(2,12,28,2,MA[4]),z.r(4,20,3,3,MA[0]),z.r(25,20,3,3,MA[0]),z.r(12,5,8,8,HU[4]),z.r(13,7,6,1,O),z.r(13,9,5,1,O)))
# puertas: N/S 32x32, E/O 32x32 (dos casillas de hueco)
def pt(z,k,t):
    if t=='verja':[z.r(2+i*5,2,3,28,GR[2]) for i in range(6)];[z.r(2+i*5,2,1,28,GR[4]) for i in range(6)];z.r(1,8,30,3,GR[1]);z.r(1,21,30,3,GR[1])
    if t=='madera':z.r(1,1,30,30,MA[1]);[z.r(2+i*7,2,6,28,MA[2]) for i in range(4)];[z.r(2+i*7,2,1,28,MA[3]) for i in range(4)];z.r(1,7,30,3,GR[1]);z.r(1,23,30,3,GR[1]);z.r(12,12,8,8,AM[2]);z.r(15,14,2,4,O)
    if t=='jefe':z.r(1,1,30,30,RO[0]);z.r(3,3,26,26,RO[1]);z.r(15,3,2,26,O);z.e(8,7,16,16,AM[2]);z.e(11,10,10,10,RO[2]);z.r(14,12,4,6,O);[z.r(x,y,3,3,AM[3]) for x in(4,25) for y in(4,25)]
    if t=='grieta':z.l((16,3),(11,12),O,2);z.l((11,12),(18,20),O,2);z.l((18,20),(13,29),O,2);z.l((11,12),(4,15),O);z.l((18,20),(27,17),O)
    if t=='sellada':z.r(1,1,30,30,MO[0]);z.e(4,4,24,24,MO[2]);z.e(7,7,18,18,MO[0]);z.g([(16,8),(23,20),(9,20)],TU[3])
for t in('verja','madera','jefe','grieta','sellada'):c('pt_'+t,32,32,1,t!='grieta')(lambda z,k,t=t:pt(z,k,t))
# ---- efectos
c('chispa',24,24,4,False)(lambda z,k:[z.l((12+np.cos(a)*(2+k*3),12+np.sin(a)*(2+k*3)),(12+np.cos(a)*(6+k*3-(k>2)*3),12+np.sin(a)*(6+k*3-(k>2)*3)),AM[4 if i%2 else 3],2 if k<2 else 1) for i,a in enumerate(np.arange(8)*np.pi/4)]+([z.e(8,8,8,8,(255,255,255))] if k==0 else []))
c('humo',16,16,4)(lambda z,k:(masa(z,8-(4,5,6,3)[k],8-(4,6,7,4)[k],(8,10,11,6)[k],(8,10,11,6)[k],HU if k<2 else GR,k+1)))
def boom(z,k):
    r=(8,16,21,22,20)[k];P=(AM,AM,NA,RO,GR)[k]
    for i in range(9):a=i*.7+k;d=r*.55;masa(z,int(24+np.cos(a)*d-r*.4),int(24+np.sin(a)*d-r*.4),int(r*.85)+2,int(r*.85)+2,P,i+1)
    if k<3:masa(z,24-r//2,24-r//2,r,r,AM if k else HU,3)
    if k==4:z.e(12,12,24,24,(0,0,0,0))
c('boom',48,48,5)(boom)
c('aro',32,32,4,False)(lambda z,k:z.d.ellipse((16-4-k*4,16-4-k*4,15+4+k*4,15+4+k*4),outline=tuple(int(v) for v in TU[4-k//2])+(255,),width=3-k//2))
c('gota',16,16,3,False)(lambda z,k:(z.d.ellipse((7-k*3,9-k,8+k*3,11+k*2),outline=(220,244,250,255)),[z.p(8+s*(3+k*2),7-(3-k),(220,244,250)) for s in(-1,1)]))
c('fuego',f=3)(lambda z,k:(z.g([(3,13),(13,13),(12-k,6),(8+k%2,1),(4,7)],NA[2]),z.g([(5,13),(11,13),(8,5+k)],AM[3])))
c('hielo')(lambda z,k:(z.r(0,0,16,16,AZ[3]),z.r(1,1,14,13,AZ[4]),z.l((3,10),(9,3),(255,255,255)),z.l((9,12),(13,7),(255,255,255)),z.r(0,14,16,2,AZ[2])))
c('viento',24,16,3,False)(lambda z,k:[z.l((2+k*3,3+i*4),(14+k*3+i,3+i*4),TU[4 if i%2 else 3]) for i in range(3)])
c('bala')(lambda z,k:z.e(4,4,8,8,GR[1]) or z.e(5,5,3,3,GR[4]))
c('piedra')(lambda z,k:z.e(5,5,6,6,HU[1]) or z.e(6,6,2,2,HU[4]))
c('orbe',f=2)(lambda z,k:z.e(3,3,10,10,MO[2]) or z.e(5-k,5-k,5+k,5+k,MO[4]))
c('orbev',f=2)(lambda z,k:z.e(3,3,10,10,TU[2]) or z.e(5-k,5-k,5+k,5+k,TU[4]))
c('tinta')(lambda z,k:masa(z,2,3,12,10,H('100828 201448 382470 5c40a0 9070d8'),3))
c('papel',f=2)(lambda z,k:z.g([(3,4+k),(13,2),(12,12),(4,14-k)],HU[4]) or z.r(5,6,5,1,RO[2]))
c('hueso',f=2)(lambda z,k:(z.l((4,12),(12,4),HU[3],3) if k else z.r(3,7,10,3,HU[3]),[z.e(x,y,4,4,HU[4]) for x,y in(((2,11),(11,2)) if k else ((1,5),(1,8),(11,5),(11,8)))]))
c('petardo',f=2)(lambda z,k:(z.r(5,4,6,10,RO[2]),z.r(6,4,2,10,RO[3]),z.r(5,8,6,2,AM[2]),z.e(7,0,4+k,4+k,AM[4 if k else 2])))
c('chanclav',f=4)(lambda z,k:(z.im.paste(Image.fromarray(np.array(Image.fromarray(C['chancla']).rotate(-90*k))))))
c('anzuelo')(lambda z,k:(z.r(6,3,4,4,RO[2]),z.l((8,7),(8,11),GR[3]),z.l((8,12),(5,10),GR[3])))
c('zeta')(lambda z,k:(z.r(4,3,8,2,HU[4]),z.l((11,5),(4,11),HU[4],2),z.r(4,11,8,2,HU[4])))
c('susto')(lambda z,k:(z.r(6,1,4,9,RO[2]),z.r(6,12,4,3,RO[2])))
c('bocadillo')(lambda z,k:(z.e(1,2,14,9,HU[4]),z.g([(5,9),(9,9),(5,14)],HU[4]),[z.r(x,6,2,2,O) for x in(4,7,10)]))
c('flecha')(lambda z,k:(z.g([(3,3),(13,3),(8,10)],AM[3])))
c('marca')(lambda z,k:(z.r(6,1,4,8,AM[3]),z.r(6,11,4,3,AM[3])))
c('sombra',24,10,1,False)(lambda z,k:z.e(1,1,22,8,(16,8,32,110)))
c('sombrag',64,20,1,False)(lambda z,k:z.e(1,1,62,18,(16,8,32,110)))
for i,(P,n) in enumerate(ESP): # espada en 8 giros y estela
    def esp(z,k,P=P,i=i):
        a=k*np.pi/4;c0,s0=np.cos(a),np.sin(a);L=17+i;f=lambda u,v:(20+u*c0-v*s0,20+u*s0+v*c0);w=2 if i!=1 else 2.4
        z.g([f(5,-w),f(L-2,-w),f(L+1,0),f(L-2,w),f(5,w)],P[2]);z.g([f(5,-w),f(L-2,-w),f(L+1,0),f(5,0)],P[4]);z.g([f(3,-4),f(5,-4),f(5,4),f(3,4)],AM[1]);z.g([f(0,-1.2),f(3,-1.2),f(3,1.2),f(0,1.2)],MA[1])
    c(f'esp{i}_',40,40,8)(esp)
def tajo(z,k):
    q=(k//4)*np.pi/2;m=k%4
    for r in range(14,23):
        for t in np.linspace(-1.15,-1.15+(.8,1.7,2.4,2.4)[m],70):
            if t<(-1.15,-1.15,-.5,.35)[m]:continue
            th=(t+1.15)/2.4;
            if r<22-6*np.sin(np.pi*max(.05,(t+1.2)/((.8,1.7,2.4,2.4)[m]+.1))):continue
            z.p(int(24+np.cos(t+q)*r),int(24+np.sin(t+q)*r),(255,255,255) if r>19 else (190,240,250))
c('tajo',48,48,16,False)(tajo)
if __name__=='__main__':
    import os,json;OUT=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/';L=sorted(C.items(),key=lambda q:(-q[1].shape[0],-q[1].shape[1],q[0]));W=512;x=y=h=0;pos={}
    for n,a in L:
        if x+a.shape[1]>W:x=0;y+=h;h=0
        pos[n]=[x,y,a.shape[1],a.shape[0]];x+=a.shape[1];h=max(h,a.shape[0])
    im=np.zeros((y+h,W,4),np.uint8)
    for n,a in L:q=pos[n];im[q[1]:q[1]+q[3],q[0]:q[0]+q[2]]=a
    Image.fromarray(im).save(OUT+'cosas.png');json.dump(pos,open(OUT+'cosas.json','w'));print(len(C),im.shape)
