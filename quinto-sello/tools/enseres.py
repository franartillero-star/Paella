"""Muebles de interiores y piezas de mazmorra (columnas, estalagmitas, toneles...) en el mismo atlas que los props de la calle.
   python enseres.py            -> props.png, props_a.png, props.json
   python enseres.py ver a,b,c  -> muestra"""
import props
from props import *
from props import Q
K_.update(cob=ramp('b87848',7,1.),mos=ramp('5c8c48',5,1.),cor_=ramp('e07860',6,1.),run=R('38c4b4 7cecdc e0fffa'),cri=R('3c4c9c 5c84cc 88c0ec c8ecfc ffffff'),vio=R('4c2c84 7448bc a878e4 dcb4fc fff0ff'),cue=ramp('8a6a54',7,1.),ped=ramp('8c8a94',7,1.),pdv=ramp('5c8478',7,1.),pdr=ramp('9c6654',7,1.),pdm=ramp('6c5490',7,1.),sab=ramp('f0ece4',6,.8),man=ramp('5c88b8',7,1.),ace_=R('3c4454 5c6878 8c98a8 bcc8d4 ecf4fc'),caf=ramp('5c3824',7,1.),tos=ramp('d89850',6,1.),ver_=ramp('4c9458',6,1.),lib1=ramp('b84840',4,1.),lib2=ramp('3c70a8',4,1.),lib3=ramp('50905c',4,1.),lib4=ramp('d8a848',4,1.),lib5=ramp('e8dcc4',4,.8))
LIB_=('lib1','lib2','lib3','lib4','lib5')
# ---------------------------------------------------------------- muebles
def barra(e,w,m='mad',t='caf'):
    e.grupo();e.caja((0,7,0),(w/2,7,5),m,.6);e.grupo();e.caja((0,14.6,.6),(w/2+.6,1,6.4),t,.6)
    for x in np.arange(-w/2+4,w/2-1,8):e.grupo();e.caja((x,7,5.2),(2.8,4.6,.5),t,.3)
    e.grupo();e.cap((-w/2+1,2.6,7.4),(w/2-1,2.6,7.4),.7,.7,'oro')
def vaso(e,x,y,z):e.grupo();e.cil((x,y+1.8,z),1.3,1.6,1.8,'ama',0,None,.2);e.grupo();e.cil((x,y+4,z),1.8,1.6,.7,'bla',0,None,.4)
def plato(e,x,y,z,m='tos'):e.grupo();e.cil((x,y+.4,z),2.8,3.2,.4,'bla',0,None,.2);e.grupo();e.esf((x,y+1.2,z),(1.9,1.1,1.6),m)
@pr('barra0',20,34,10,28)
def _(e):barra(e,16);vaso(e,-3,15.6,1)
@pr('barra1',20,34,10,28)
def _(e):barra(e,16);plato(e,2,15.6,1)
@pr('barra2',20,34,10,28)
def _(e):barra(e,16)
@pr('grifo',20,44,10,38)
def _(e):barra(e,16);e.grupo();e.cap((0,15,0),(0,24,0),1.8,1.6,'oro');e.grupo();e.cap((-4,24,0),(4,24,0),1.7,1.7,'oro');[(e.grupo(),e.cap((x,24,1),(x,22,4),.8,.6,'gri'),e.grupo(),e.cap((x,26,0),(x,30,1),.9,1.1,('roj','bla','ver')[int((x+3)/3)])) for x in(-3,0,3)]
@pr('mesa',30,32,15,25)
def _(e):
    e.grupo();e.cil((0,1.2,0),4,2.4,1.2,'caf',0,None,.4);e.grupo();e.cap((0,2,0),(0,11,0),1.4,1.2,'caf');e.grupo();e.cil((0,12,0),10.4,10.4,1.,'mad',0,None,.5);e.grupo();e.toro((0,12,0),10.2,.8,'caf');vaso(e,-4,13,2);vaso(e,4.5,13,-2);plato(e,1.5,13,4,'nrj')
@pr('mesa2',30,32,15,25)
def _(e):
    e.grupo();e.cil((0,6,0),9.4,10,6,'sab',0,None,.6);e.grupo();e.cil((0,12.4,0),10.4,10.4,.9,'sab',0,None,.5);e.grupo();e.cil((0,15.,0),1.6,2.2,1.8,'azu',0,None,.3);fl(e,(0,18,0),(2.6,2.2,2.4),'roj',9,4,1.);plato(e,-5,13.3,3);plato(e,5,13.3,-1,'roj')
@pr('tetera',30,34,15,27)
def _(e):
    e.grupo();e.cil((0,4,0),8.5,9.4,4,'mad',0,None,.5);e.grupo();e.cil((0,8.6,0),10,10,.7,'oro',0,None,.3);e.grupo();e.esf((0,12,0),(3.6,3.3,3.6),'ace_');e.grupo();e.cap((3,12,0),(6.4,15,1),1.,.6,'ace_');e.grupo();e.cap((0,15,0),(0,17.6,0),1.4,.5,'ace_');[(e.grupo(),e.cil((C(a)*6.6,10.8,S(a)*6.6),1.1,1.4,1.5,'ver_',0,None,.2)) for a in(.6,1.7,2.7,4.,5.3)]
@pr('taburete',18,24,9,19)
def _(e):[(e.grupo(),e.cap((x*4.2,0,z*3.4),(x*2.6,7.5,z*2.2),.8,.8,'caf')) for x in(1,-1) for z in(1,-1)];e.grupo();e.cil((0,8.6,0),5.2,5.2,1.3,'roj',0,None,.7)
@pr('silla',20,34,10,28)
def _(e):[(e.grupo(),e.cap((x*4.6,0,z*4.2),(x*4.6,8,z*4.2),.8,.8,'caf')) for x in(1,-1) for z in(1,-1)];e.grupo();e.caja((0,8.6,0),(5.6,1.1,5.2),'tos',.5);[(e.grupo(),e.cap((x*4.8,8,-4.6),(x*4.8,20,-5.4),.9,.8,'caf')) for x in(1,-1)];[(e.grupo(),e.caja((0,y,-5),(4.6,1.1,.6),'mad',.3)) for y in(13,17.4)]
def estante(e,f,h=34):
    e.grupo();e.caja((0,h/2,-3.4),(8,h/2,.8),'caf',.3);[(e.grupo(),e.caja((x*7.6,h/2,0),(.7,h/2,4),'mad',.3)) for x in(1,-1)]
    for i,y in enumerate((1,12,23,h-.6)):e.grupo();e.caja((0,y,0),(8,.8,4.2),'mad',.3);f(e,i,y+.8) if y<h-2 else 0
def libros(s):
    def f(e,i,y):
        g=rg(s*7+i);x=-6.4
        while x<6:w=g.uniform(.8,1.4);h=g.uniform(6.6,9.2);e.grupo();e.caja((x+w,y+h/2,.6+g.uniform(-.4,.4)),(w*.86,h/2,2.6),LIB_[g.integers(5)],.2);x+=w*2+.15
    return f
def botellas(s):
    def f(e,i,y):
        g=rg(s*5+i);[(e.grupo(),e.cil((x,y+2.8,1),1.5,1.5,2.8,(m:=('ver_','tos','cri','lib1','ama')[g.integers(5)]),0,None,.5),e.cap((x,y+5.4,1),(x,y+8.4,1),.8,.6,m)) for x in np.arange(-5.4,6,3.6)]
    return f
def cajas(s):
    def f(e,i,y):
        g=rg(s*9+i);[(e.grupo(),e.caja((x,y+h,.8),(2.2,h,2.4),('tos','bla','man','pie','cob')[g.integers(5)],.4)) for x,h in((-4.8,g.uniform(2,4)),(0,g.uniform(2,4)),(4.8,g.uniform(2,4)))]
    return f
def fruta(s):
    def f(e,i,y):
        m=('nrj','roj','ama','ho3','mor')[(i+s)%5];e.grupo();e.caja((0,y+1.4,1.6),(7,1.4,3),'tos',.2);[(e.grupo(),e.esf((x,y+3.4,z),1.7,m)) for x in np.arange(-5.4,6,2.7) for z in(.6,3)]
    return f
def panes(s):
    def f(e,i,y):
        g=rg(s+i);[(e.grupo(),e.esf((x,y+1.8,1.4),(2.5,1.8,2.6),'tos')) for x in(-4.8,0,4.8)] if i%2 else [(e.grupo(),e.cap((x,y+1.4,-1),(x,y+2,4),1.3,1.3,'tos')) for x in(-5.4,-2,1.6,5)]
    return f
def relojes(s):
    def f(e,i,y):
        for x in(-4.2,4.2):e.grupo();e.cil((x,y+4,1.),3.2,3.2,1.2,('oro','cob','mad')[(i+s+int(x>0))%3],0,rx(PI/2),.4);e.grupo();e.cil((x,y+4,2.3),2.4,2.4,.4,'bla',0,rx(PI/2),.1);e.grupo();e.cap((x,y+4,2.9),(x+.8,y+5.6,2.9),.35,.35,'neg')
    return f
for n,F in(('libros',libros),('botellas',botellas),('cajas',cajas),('fruta',fruta),('panes',panes),('relojes',relojes)):
    for s in(0,1):pr(f'e_{n}{s}',20,46,10,40)(lambda e,F=F,s=s:estante(e,F(s+1)))
@pr('puesto',50,46,25,38)
def _(e):
    e.grupo();e.caja((0,6,0),(22,6,7),'mad',.5);[(e.grupo(),e.caja((x*21,16,z*6),(.8,16,.8),'caf',.3)) for x in(1,-1) for z in(1,-1)]
    for i,x in enumerate((-15,-5,5,15)):e.grupo();e.caja((x,13,2),(4.6,1.2,5),'tos',.3,0,rx(.3));[(e.grupo(),e.esf((x+a,15+z*-.3,2+z),1.75,('nrj','roj','ho3','ama')[i])) for a in(-3,0,3) for z in(-2.4,.6,3.6)]
    for i in range(6):e.grupo();e.caja((-19+i*7.6,32,1),(3.8,1,9),('roj','bla')[i%2],.4,0,rx(.22));e.grupo();e.esf((-19+i*7.6,29,10),(3.7,2.2,1),('roj','bla')[i%2])
@pr('cama',36,50,18,42)
def _(e):
    e.grupo();e.caja((0,4,0),(13,4,26),'caf',.8);e.grupo();e.caja((0,9,0),(12.4,2,25),'sab',1.2);e.grupo();e.caja((0,10.4,7),(13,1.8,18.6),'man',1.2);e.grupo();e.caja((0,11.6,-10.4),(13.2,1.2,2.4),'sab',.8);e.grupo();e.esf((0,13,-18),(8.4,2.8,5),'sab');e.grupo();e.caja((0,13,-27),(14,13,1.6),'mad',.8);e.grupo();e.caja((0,6,26.4),(13.6,6,1.2),'mad',.6)
@pr('camilla',36,48,18,40)
def _(e):
    [(e.grupo(),e.cap((x*11,0,z*22),(x*11,8,z*22),.9,.9,'ace_')) for x in(1,-1) for z in(1,-1)];e.grupo();e.caja((0,9,0),(12,1.6,25),'ace_',.6);e.grupo();e.caja((0,11.4,0),(11.6,1.6,24),'sab',1.);e.grupo();e.caja((0,12.8,8),(12,1.4,15),'ver_',1.);e.grupo();e.esf((0,14,-17),(7.6,2.4,4.6),'sab');[(e.grupo(),e.cap((-10,y,-24.4),(10,y,-24.4),.7,.7,'ace_')) for y in(14,20)];[(e.grupo(),e.cap((x*10,9,-24.4),(x*10,21,-24.4),.9,.9,'ace_')) for x in(1,-1)]
@pr('horno',22,48,11,40)
def _(e):e.grupo();e.caja((0,13,0),(9,13,7),'lad' if 'lad' in K_ else 'cob',.8);e.grupo();e.cil((0,9,7),5.4,5.4,1,'hie',0,rx(PI/2),.4);e.grupo();e.cil((0,8.4,8),4,4,.6,'glo',0,rx(PI/2),.3);e.grupo();e.caja((0,27,0),(9.8,1.4,7.8),'pie',.5);e.grupo();e.cil((0,33,-2),3,2.6,6,'cob',0,None,.5);[(e.grupo(),e.caja((x,20,7.2),(2.6,1.4,.5),'cob',.2)) for x in(-5,1,6)]
@pr('cocina',22,38,11,31)
def _(e):e.grupo();e.caja((0,8,0),(8,8,6.4),'ace_',.6);e.grupo();e.caja((0,7,6.6),(5.8,4.4,.5),'hie',.3);e.grupo();e.cap((-5,12.4,7.6),(5,12.4,7.6),.6,.6,'bla');[(e.grupo(),e.cil((x,16.6,z),2.4,2.4,.5,'neg',0,None,.2)) for x in(-3.8,3.8) for z in(-2.6,2.6)];e.grupo();e.cil((-3.6,19.4,-1),3,3.2,2.6,'cob',0,None,.4);e.grupo();e.toro((-3.6,22,-1),3.,.5,'cob')
@pr('planta_i',28,44,14,38,1)
def _(e):e.grupo();e.cil((0,4,0),3.4,4.8,4.,'ter',0,None,.5);e.grupo();e.toro((0,8,0),4.7,.9,'ter');copa(e,(0,20,0),8.6,9.4,8,'ho2',18,3,'ho3')
@pr('maceta_i',30,48,15,42,1)
def _(e):
    e.grupo();e.cil((0,4,0),3.4,4.8,4.,'tur',0,None,.5);e.grupo();e.toro((0,8,0),4.7,.9,'bla')
    for i in range(9):an=i*2*PI/9;d=V(C(an),0,S(an));h=22-(i%3)*4;e.grupo();e.cap((0,8,0),d*3+V(0,h*.7,0),1.,.9,'ho2',.4);e.cap(d*3+V(0,h*.7,0),d*9+V(0,h+3,0),1.6,.5,'ho1' if i%2 else 'ho3',.5)
@pr('mesa_reloj',34,36,17,29)
def _(e):e.grupo();e.caja((0,10,0),(13,1.2,7),'mad',.5);[(e.grupo(),e.caja((x*11.4,4.6,z*5),(1.2,4.6,1.2),'caf',.3)) for x in(1,-1) for z in(1,-1)];e.grupo();e.cil((-5,12.6,0),4.4,4.4,1.,'oro',0,None,.3);e.grupo();e.cil((-5,13.8,0),3.4,3.4,.3,'bla',0,None,.1);[(e.grupo(),e.toro((x,11.8,z),r_,.7,'cob')) for x,z,r_ in((4,2,2.4),(8,-2,1.8),(3,-3,1.6))];e.grupo();e.cap((9,11,3),(9,20,1),.7,.7,'hie');e.grupo();e.cil((8,20,2),1.6,3.4,1.8,'glo',0,rx(.6),.3)
# ---------------------------------------------------------------- mazmorras
# ---------------------------------------------------------------- los sitios nuevos de la 4.0
def latas(s):
    def f(e,i,y):
        g=rg(s*3+i*7);[(e.grupo(),e.cil((x,y+3,z),1.5,1.5,3,('roj','ama','ver_','azu','bla')[g.integers(5)],0,None,.2)) for x in np.arange(-5.8,6.4,2.9) for z in(-.4,2.8)]
    return f
def telas(s):
    def f(e,i,y):
        g=rg(s*11+i);[(e.grupo(),e.cap((-6.2,y+a,z),(6.2,y+a,z),1.7,1.7,('roj','azu','mor','tur','ama','nar','cor_','ver')[g.integers(8)])) for a,z in((1.8,2),(1.8,-1),(4.8,.6))]
    return f
def discos(s):
    def f(e,i,y):
        g=rg(s*13+i);e.grupo();e.caja((0,y+1.6,1),(7,1.6,3.2),'caf',.2);[(e.grupo(),e.caja((x,y+4.2,1.2),(.5,3.8,3),('lib1','lib2','lib3','lib4','neg','mor')[g.integers(6)],.1,0,rz(float(g.uniform(-.12,.12))))) for x in np.arange(-6.2,6.6,1.35)]
    return f
def tes(s):
    def f(e,i,y):
        g=rg(s*17+i);[(e.grupo(),e.esf((x,y+2.6,1),(2.1,2.3,2.1),('ace_','oro','cob')[g.integers(3)]),e.cap((x,y+4.6,1),(x,y+6.4,1),.8,.3,'oro')) if g.random()<.5 else(e.grupo(),e.cil((x,y+2.6,1),1.9,1.9,2.6,('roj','ver','azu','ama')[g.integers(4)],0,None,.4)) for x in(-4.8,0,4.8)]
    return f
for n,F in(('latas',latas),('telas',telas),('discos',discos),('tes',tes)):
    for s in(0,1):pr(f'e_{n}{s}',20,46,10,40)(lambda e,F=F,s=s:estante(e,F(s+1)))
@pr('cafetera',20,44,10,38)
def _(e):
    barra(e,16);e.grupo();e.caja((0,20,-1),(7,4,4.4),'ace_',1.2);e.grupo();e.caja((0,25,-1),(7.4,1.,4.8),'roj',.6);[(e.grupo(),e.cap((x,18.6,3),(x,17.2,5.4),1.2,1.,'osc')) for x in(-3.4,3.4)];[(e.grupo(),e.cil((x,27.2,-1),1.3,1.5,1.2,'bla',0,None,.2)) for x in(-4.6,-1.5,1.6,4.7)];e.grupo();e.esf((0,21.4,3.6),1.2,'glo')
@pr('vitrina',20,40,10,34)
def _(e):
    barra(e,16);e.grupo();e.caja((0,20.6,0),(7.4,.5,5),'bla',.2);e.grupo();e.caja((0,16.4,0),(7.4,.5,5),'bla',.2);[(e.grupo(),e.esf((x,y,z),(1.7,1.1,1.5),m)) for x,y,z,m in((-4.6,17.6,2,'tos'),(-.6,17.6,2.4,'nar'),(3.8,17.6,1.6,'cob'),(-3.6,22,1.4,'cor_'),(.8,22,2.2,'tos'),(4.8,22,1.8,'bla'))];[(e.grupo(),e.caja((x*7.4,20.4,z*4.8),(.35,4.6,.35),'ace_',.1)) for x in(1,-1) for z in(1,-1)];e.grupo();e.caja((0,25,0),(7.8,.5,5.4),'ace_',.2)
@pr('freidora',24,44,12,36)
def _(e):
    e.grupo();e.caja((0,7,0),(10,7,7),'ace_',.6);e.grupo();e.cil((0,15,0),8,8.6,1.6,'hie',0,None,.4);e.grupo();e.cil((0,16.4,0),7.2,7.2,.4,'ama',0,None,.1);[(e.grupo(),e.toro((C(a)*3.6,17,S(a)*3.6),1.7,.8,'tos')) for a in(.3,2.1,3.9,5.3)];e.grupo();e.cap((-9,16,-5),(-9,30,-5),.7,.7,'hie');e.grupo();e.caja((0,30,-4),(11,1.2,5),'ace_',.5);e.grupo();e.cap((9,16,-5),(9,30,-5),.7,.7,'hie')
@pr('sacos',34,30,17,22)
def _(e):
    for x,z,m in((-9,2,'nrj'),(0,-2,'ama'),(9,2,'roj')):e.grupo();e.esf((x,5,z),(5,5.4,4.8),'tos');e.grupo();e.toro((x,9,z),3.8,1.2,'tos');e.grupo();e.esf((x,9.4,z),(3.4,2.6,3.4),m)
    e.grupo();e.esf((-3,3,7),(4,3.4,3.6),'tos');e.grupo();e.esf((-3,5.6,7),(2.8,1.8,2.6),'ver_')
@pr('puf',22,20,11,14)
def _(e):e.grupo();e.cil((0,3.4,0),7,7.4,3.4,'mor',0,None,1.6);e.grupo();e.toro((0,6.4,0),6.4,.7,'oro');e.grupo();e.esf((0,7,0),(5.6,1.6,5.6),'cor_')
@pr('sillonb',26,42,13,34)
def _(e):
    e.grupo();e.cil((0,1,0),6.4,5.6,1,'ace_',0,None,.4);e.grupo();e.cap((0,2,0),(0,8,0),1.8,1.8,'ace_');e.grupo();e.caja((0,10.6,1),(7,2.4,6.6),'roj',1.6);e.grupo();e.caja((0,19,-5.6),(6.6,7.6,1.8),'roj',1.6,0,rx(-.16));e.grupo();e.caja((0,28.6,-7),(4,2.4,1.6),'bla',1.2);[(e.grupo(),e.cap((x*8,15,-4),(x*8,15,6),1.2,1.2,'bla'),e.cap((x*8,10,0),(x*8,15,0),.9,.9,'ace_')) for x in(1,-1)];e.grupo();e.caja((0,4.6,9),(5,.8,2.4),'ace_',.4)
@pr('espejob',30,50,15,42)
def _(e):
    e.grupo();e.caja((0,13,-1),(13,1,5),'bla',.5);e.grupo();e.caja((0,27,-4.6),(11,11,.9),'oro',.6);e.grupo();e.caja((0,27,-3.6),(9.6,9.6,.4),'cri',.3);[(e.grupo(),e.cil((x,16.4,1),1.1,1.1,2.4,m,0,None,.3)) for x,m in((-9,'azu'),(-6,'ver_'),(7,'roj'),(10,'ama'))];e.grupo();e.cil((0,14.6,1),4.4,5,1,'bla',0,None,.3);[(e.grupo(),e.caja((x*11,6,-2),(1,6,3),'caf',.3)) for x in(1,-1)]
@pr('palob',14,44,7,38)
def _(e):
    e.grupo();e.cil((0,3,0),4,3.4,3,'ace_',0,None,.5);[(e.grupo(),e.cil((0,8+i*3.4,0),2.8,2.8,1.75,('roj','bla','azu')[i%3],0,None,.1)) for i in range(7)];e.grupo();e.esf((0,33.6,0),3.2,'glo')
@pr('gramola',28,48,14,40)
def _(e):
    e.grupo();e.caja((0,13,0),(10.4,13,6),'caf',1.4);e.grupo();e.cil((0,26,0),10.4,10.4,6,'mad',0,rx(PI/2),1.2);e.grupo();e.cil((0,26,5.6),7.8,7.8,.8,'glo',0,rx(PI/2),.3);e.grupo();e.toro((0,26,6.4),8.4,1.2,'roj',0,rx(PI/2));e.grupo();e.cil((0,26,6.8),4.4,4.4,.3,'neg',0,rx(PI/2),.1);e.grupo();e.cil((0,26,7.2),1.4,1.4,.3,'roj',0,rx(PI/2),.1);[(e.grupo(),e.caja((0,5+i*3,6.3),(7,.8,.5),('oro','nar','ama')[i%3],.2)) for i in range(3)];[(e.grupo(),e.cap((x*9,2,6),(x*9,23,6),1.1,1.1,'glo')) for x in(1,-1)];[(e.grupo(),e.esf((x,16.4,6.6),.8,('roj','ama','ver_','azu')[i])) for i,x in enumerate((-4.5,-1.5,1.5,4.5))]
@pr('cubetas',50,36,25,28)
def _(e):
    e.grupo();e.caja((0,6,0),(22,6,7),'mad',.5)
    for b in range(4):
        x0=-16.4+b*11;e.grupo();e.caja((x0,13,0),(5.2,1.6,6.4),'caf',.3);g=rg(40+b);[(e.grupo(),e.caja((x0,16,-4.6+i*1.5),(4.4,3.6,.45),('lib1','lib2','lib3','lib4','lib5','mor','neg','nar')[g.integers(8)],.1,0,rx(.22))) for i in range(7)]
@pr('maniqui',20,50,10,44)
def _(e):
    e.grupo();e.cil((0,1,0),5,4.4,1,'caf',0,None,.4);e.grupo();e.cap((0,2,0),(0,16,0),.9,.9,'caf');e.grupo();e.cap((0,17,0),(0,25,0),4.4,5.4,'tur');e.grupo();e.cap((-4.4,30,0),(4.4,30,0),2.6,2.6,'tur');e.grupo();e.cap((0,25,0),(0,31,0),5.,3.8,'tur');e.grupo();e.cap((0,33,0),(0,35.6,0),1.6,1.4,'tos');e.grupo();e.esf((0,36.6,0),1.6,'oro');e.grupo();e.cap((-4,31.6,2.6),(1,18,5),1.1,1.1,'ama')
@pr('mesat',50,32,25,24)
def _(e):
    e.grupo();e.caja((0,12,0),(22,1.2,8),'mad',.5);[(e.grupo(),e.caja((x*19,5.4,z*6),(1.3,5.4,1.3),'caf',.3)) for x in(1,-1) for z in(1,-1)];[(e.grupo(),e.cap((x-4,14.8,z),(x+4,14.8,z),1.8,1.8,m)) for x,z,m in((-15,2,'mor'),(-14,-3,'roj'),(12,3,'tur'),(14,-2,'nar'))];e.grupo();e.caja((-1,13.6,1),(6,.5,5),'cor_',.3);e.grupo();e.caja((-1,14.2,1),(6,.25,.7),'ama',.1)
@pr('buzones',34,46,17,40)
def _(e):
    e.grupo();e.caja((0,20,-2),(15,12,2.6),'mad',.5)
    for a in range(4):
        for b in range(3):e.grupo();e.caja((-10.8+a*7.2,12.6+b*7.4,1),(3,3.1,.6),'oro' if (a+b)%5 else 'cob',.3);e.grupo();e.caja((-10.8+a*7.2,13.8+b*7.4,1.8),(1.8,.4,.2),'osc',.1)
    e.grupo();e.caja((8,11,2.6),(3.,2.,.3),'bla',.1,0,rz(.5))
@pr('escalerap',52,64,26,56)
def _(e):
    for i in range(7):e.grupo();e.caja((-3+i*0,2.2+i*4.4,10-i*4.2),(19,2.2+i*.0,2.6),'bla',.4);e.grupo();e.caja((-3,2.2+i*4.4-1.8,10-i*4.2-.4),(18.6,1.2+i*1.1,2.2),'pie',.2)
    for i in range(7):e.grupo();e.cap((17,4+i*4.4,10-i*4.2),(17,15+i*4.4,10-i*4.2),.7,.7,'neg')
    e.grupo();e.cap((17,15,10),(17,41.4,-15.2),1.5,1.5,'mad');e.grupo();e.esf((17,16,11),2.4,'oro')
@pr('ruedas',26,36,13,28)
def _(e):
    for i,(x,z) in enumerate(((0,0),(.8,.5),(-.6,.2),(.2,-.6))):e.grupo();e.toro((x,2.6+i*4.8,z),6.4,2.5,'neg')
    e.grupo();e.toro((9,7,5),5.4,2.1,'neg',0,rz(1.2))
@pr('bancoh',50,42,25,34)
def _(e):
    e.grupo();e.caja((0,12,0),(22,1.4,7),'mad',.4);[(e.grupo(),e.caja((x*19,5.4,z*5),(1.5,5.4,1.5),'hie',.3)) for x in(1,-1) for z in(1,-1)];e.grupo();e.caja((0,26,-6),(22,9,.8),'mad',.3)
    for i,x in enumerate((-16,-10,-4,2,8,14)):e.grupo();e.cap((x,21,-4.6),(x,31,-4.6),.8,.7,('ace_','roj','ace_','ama','ace_','azu')[i]);e.grupo();e.esf((x,31.6,-4.6),(1.8,1.4,.8),'ace_')
    e.grupo();e.caja((-12,16,1),(5,2.6,3.4),'roj',.5);e.grupo();e.cil((9,15.6,1),3.4,3.4,2.2,'ace_',0,rz(PI/2),.4);e.grupo();e.cil((15,15.4,2),1.6,1.6,2,'ama',0,None,.3)
@pr('moto_i',40,40,20,30)
def _(e):
    [(e.grupo(),e.toro((x,6,0),4.6,1.6,'neg',0,rx(PI/2)),e.grupo(),e.cil((x,6,0),2.2,2.2,1.,'ace_',0,rx(PI/2),.3)) for x in(-11,11)];e.grupo();e.caja((-5,11,0),(7.4,3.4,2.8),'roj',1.4);e.grupo();e.cap((-11,15.6,0),(-1,15.2,0),2.2,2.,'caf');e.grupo();e.cap((3,9,0),(8,20,0),1.5,1.3,'roj');e.grupo();e.cap((8,20,0),(11,7,0),1.,1.,'ace_');e.grupo();e.cap((8,21,-5),(8,21,5),.8,.8,'osc');e.grupo();e.esf((10.4,18,0),(1.8,2,2),'glo');e.grupo();e.cil((1,5.6,0),3,3,2.2,'ace_',0,rx(PI/2),.5);e.grupo();e.cap((-1,4,2.6),(-14,4.4,2.8),.9,1.2,'ace_')
@pr('sombrilla_i',46,58,23,46)
def _(e):
    e.grupo();e.cil((0,1.6,0),5,4.4,1.6,'pie',0,None,.4);e.grupo();e.cap((0,2,0),(0,36,0),.9,.8,'bla')
    for i in range(8):a=i*PI/4;e.grupo();e.cap((C(a)*1.5,37,S(a)*1.5),(C(a)*16,31,S(a)*16),1.4,4.6,('azu','bla')[i%2])
    e.grupo();e.esf((0,38.6,0),1.4,'oro');e.grupo();e.cil((0,13,0),9.6,9.6,.9,'bla',0,None,.3);vaso(e,-4,14,2);vaso(e,4,14,-2)
@pr('cubo_i',16,24,8,18)
def _(e):e.grupo();e.cil((0,5,0),4,5.2,5,'azu',0,None,.5);e.grupo();e.toro((0,10,0),5.1,.6,'bla');e.grupo();e.cap((4,8,-2),(9,30,-6),.8,.8,'mad');e.grupo();e.esf((3.4,8,-1),(3.4,3.4,3),'sab')
@pr('nevera',22,44,11,36)
def _(e):e.grupo();e.caja((0,15,0),(9,15,7),'bla',1.);e.grupo();e.caja((0,20,7.2),(7,7,.4),'cri',.3);[(e.grupo(),e.cil((x,y,6.4),1.1,1.1,2.2,m,0,None,.3)) for x,y,m in((-4.4,16.4,'ver_'),(-1.4,16.4,'nar'),(1.6,16.4,'roj'),(4.6,16.4,'ama'),(-4.4,22.6,'azu'),(-1.4,22.6,'ver_'),(1.6,22.6,'ama'),(4.6,22.6,'nar'))];e.grupo();e.caja((0,8,7.2),(7,3,.3),'azu',.2);e.grupo();e.cap((7.6,17,8),(7.6,24,8),.5,.5,'ace_')
@pr('carretes',20,34,10,26)
def _(e):
    barra(e,16)
    for i,x in enumerate((-4.8,0,4.8)):e.grupo();e.cil((x,18.4,1),1.7,1.7,2.4,('roj','ama','tur')[i],0,None,.2);e.grupo();e.cil((x,21.2,1),2.,2.,.4,'mad',0,None,.1)
@pr('cajareg',20,40,10,32)
def _(e):barra(e,16);e.grupo();e.caja((0,18.6,0),(5.4,2.6,4.6),'cob',.6);e.grupo();e.caja((0,23,-1.6),(5,3,1.8),'cob',.6,0,rx(-.3));e.grupo();e.caja((0,23.6,.6),(3.6,1.4,.3),'glo',.2,0,rx(-.3));[(e.grupo(),e.esf((x,21.6,2.6),.8,'bla')) for x in(-3,-1,1,3)]
def columna(e,m,h=30,roto=0):
    e.grupo();e.caja((0,2,0),(7,2,7),m,.8);e.grupo();e.cil((0,h/2+3,0),4.8,4.2,h/2-1,m,0,None,.4);[(e.grupo(),e.cap((C(a)*4.5,6,S(a)*4.5),(C(a)*4.1,h,S(a)*4.1),.8,.7,m)) for a in np.arange(.2,PI*2,PI/5)]
    if not roto:e.grupo();e.toro((0,h+1,0),4.6,1.2,m);e.grupo();e.caja((0,h+4,0),(7,2,7),m,.7)
    else:e.grupo();e.esf((1,h+1,0),(3.8,2.4,3.6),m)
for n,m in(('ped','ped'),('pdv','pdv'),('pdr','pdr'),('pdm','pdm')):
    pr('col_'+n,24,50,12,42)(lambda e,m=m:columna(e,m));pr('colr_'+n,24,40,12,32)(lambda e,m=m:(columna(e,m,16,1),e.grupo(),e.esf((8,2,6),(3,2.2,2.6),m),e.grupo(),e.esf((-8,1.6,5),(2.2,1.6,2),m)))
def pilar(e,m,w,d,h=20,rem='pie'):
    e.grupo();e.caja((0,h/2,0),(w,h/2,d),m,1.);e.grupo();e.caja((0,h+1,0),(w+1.2,1.6,d+1.2),m,.8);e.grupo();e.caja((0,1.6,0),(w+1,1.6,d+1),m,.6)
    for y in np.arange(6,h-1,5):e.grupo();e.caja((0,y,d-.1),(w-.6,.35,.5),'neg',.1)
@pr('estala',26,42,13,34)
def _(e):
    for x,z,h,r_ in((0,0,28,6),(-6,3,15,4),(6,2,18,4.2),(1,6,9,3.4)):e.grupo();e.cap((x,1,z),(x*.8,h,z*.8),r_,.6,'cue',1.);e.esf((x,2,z),r_*1.15,'cue',1.)
@pr('estala2',42,46,21,36)
def _(e):
    for x,z,h,r_ in((-3,-2,32,8),(-12,3,19,5.4),(8,1,25,6.6),(14,5,12,4.4),(0,8,12,5),(-7,8,8,4)):e.grupo();e.cap((x,1,z),(x*.85,h,z*.8),r_,.7,'cue',1.);e.esf((x,2,z),r_*1.15,'cue',1.)
    for x,h,z in((4,8,9),(7,6,10),(2,5,11)):e.grupo();e.cap((x,1,z),(x*1.1,h,z+.5),1.6,.3,'cri')
@pr('cristales',30,40,15,33)
def _(e):
    for x,z,h,r_,t in((0,0,24,3.6,.0),(-6,2,15,2.8,-.25),(6,2,17,3.,.25),(2,5,10,2.4,.1),(-3,6,8,2.2,-.1)):e.grupo();e.cil((x+t*h*.5,h*.42,z),r_,r_*.92,h*.42,'cri',0,rz(-t),.3);e.grupo();e.cap((x+t*h*.92,h*.82,z),(x+t*h*1.12,h,z),r_*.9,.3,'cri')
def tonel(e,x,z,y=0,m='mad'):
    e.grupo();e.cil((x,y+3.6,z),4.4,5.4,3.6,m,.3,None,.3);e.cil((x,y+10.6,z),5.4,4.4,3.6,m,.3,None,.3);[(e.grupo(),e.toro((x,y+h,z),r_,.6,'hie')) for h,r_ in((2,4.8),(7,5.5),(12.2,4.8))];e.grupo();e.cil((x,y+14.3,z),4.1,4.1,.4,'caf',0,None,.2)
@pr('tonel',20,32,10,26)
def _(e):tonel(e,0,0)
@pr('toneles',40,48,20,39)
def _(e):tonel(e,-8,0);tonel(e,8,0);tonel(e,0,-3,14.6);tonel(e,0,9)
@pr('cajas_m',40,46,20,37)
def _(e):
    for x,y,z,s_ in((-8,8,-2,8),(9,7,0,7),(-6,22,-3,6),(4,5,11,5)):
        e.grupo();e.caja((x,y,z),(s_,s_ if y>s_ else y,s_*.8),'tos',.5);[(e.grupo(),e.caja((x,y+q*(min(s_,y)-1.2),z+s_*.8),(s_,1.1,.6),'caf',.2)) for q in(1,-1)];[(e.grupo(),e.caja((x+q*(s_-1.2),y,z+s_*.8),(1.1,min(s_,y),.7),'caf',.2)) for q in(1,-1)]
@pr('raizal',44,52,22,42)
def _(e):
    g=rg(3)
    for i in range(9):
        an=i*2*PI/9;p=V(C(an)*13,0,S(an)*9);e.grupo()
        for j in range(5):q=V(C(an+j*.5)*(13-j*2.7),(j+1)*7.4,S(an+j*.5)*(9-j*1.9));e.cap(p,q,2.7-j*.3,2.4-j*.3,'tco',.8);p=q
    copa(e,(0,38,0),12,5,8,'mos',12,4,'ho1')
@pr('raiz_p',26,42,13,34)
def _(e):
    for i in range(6):
        an=i*2*PI/6;p=V(C(an)*7,0,S(an)*5.5);e.grupo()
        for j in range(4):q=V(C(an+j*.6)*(7-j*1.8),(j+1)*7,S(an+j*.6)*(5.5-j*1.3));e.cap(p,q,2.-j*.25,1.7-j*.25,'tco',.7);p=q
    e.grupo();e.esf((0,28,0),(4,2.6,3.4),'mos')
@pr('coral',36,42,18,34)
def _(e):
    g=rg(5);e.grupo();e.esf((0,3,0),(12,4.4,8),'pdv')
    for i in range(11):x,z=g.uniform(-10,10),g.uniform(-5,6);h=g.uniform(10,24);m=('cor_','ros','nrj','mor')[i%4];e.grupo();e.cap((x,3,z),(x*1.15,h*.6,z),1.8,1.4,m,.6);[e.cap((x*1.15,h*.55,z),(x*1.15+s_*3.4,h,z),1.4,1.1,m,.6) for s_ in(1,-1)]
@pr('espejo_p',26,52,13,44)
def _(e):e.grupo();e.caja((0,2,0),(9,2,5),'caf',.6);e.grupo();e.esf((0,24,0),(9.4,19,1.8),'oro');e.grupo();e.esf((0,24,1.2),(7.4,16.6,1.2),'cri');e.grupo();e.esf((0,43.6,.6),(3,2.4,1.6),'oro');[(e.grupo(),e.esf((x*9,14,.6),(1.8,2.8,1.4),'oro')) for x in(1,-1)]
@pr('obelisco',26,60,13,52)
def _(e):
    e.grupo();e.caja((0,2.4,0),(8,2.4,8),'pdm',.6);e.grupo();e.cil((0,25,0),6.6,4.2,21,'pdm',0,ry(PI/4),.4);e.grupo();e.cap((0,45,0),(0,52,0),4.,.4,'pdm')
    for y,k in((13,0),(20,1),(27,0),(34,1)):e.grupo();e.caja((0,y,6.6-(y-10)*.07),((2.2,.7,.8) if k else(.8,2.2,.8)),'glo2',.2,0,None if k else rz(PI/4))
K_.update(glo2=R('38c4b4 8cf4e4 e8fffa'))
@pr('burladero',24,38,12,30)
def _(e):e.grupo();e.caja((0,11,0),(8.6,11,2),'roj',.5);e.grupo();e.caja((0,22,0),(9,1.2,2.6),'bla',.3);e.grupo();e.caja((0,12,2.1),(8.6,1.6,.6),'bla',.2);[(e.grupo(),e.caja((x*8,11,.4),(1.2,12,2.4),'caf',.3)) for x in(1,-1)]
@pr('estatua_g',26,54,13,46)
def _(e):
    e.grupo();e.caja((0,4,0),(8,4,7),'ped',.8);e.grupo();e.cil((0,17,0),5.6,4.4,9,'ped',0,None,1.);e.grupo();e.esf((0,27,0),(6.4,4,4.4),'ped');e.grupo();e.esf((0,34,0),(3.6,4.2,3.6),'ped');[(e.grupo(),e.cap((x*6.4,28,0),(x*4,18,5),1.9,1.6,'ped')) for x in(1,-1)];e.grupo();e.cap((0,9,6),(0,30,6),1.,.8,'pdr');e.grupo();e.caja((0,24,6),(3.4,.8,.9),'pdr',.3)
@pr('armas',30,40,15,32)
def _(e):e.grupo();e.caja((0,9,0),(11,1.2,2),'caf',.4);e.grupo();e.caja((0,18,0),(11,1.2,2),'caf',.4);[(e.grupo(),e.caja((x*11,11,0),(1.2,11,2.4),'mad',.4)) for x in(1,-1)];[(e.grupo(),e.cap((x,3,2),(x,27,1.4),.7,.6,'mad'),e.grupo(),e.cap((x,27,1.4),(x,32,1.4),1.5,.2,'ace_')) for x in(-7,-2.4,2.4,7)]
@pr('cuerda',22,20,11,14)
def _(e):[(e.grupo(),e.toro((0,1.4+i*2,0),6.4-i*.4,1.5,'tos')) for i in range(4)]
@pr('vasija',18,26,9,21)
def _(e):e.grupo();e.esf((0,6.4,0),(5.6,6.4,5.6),'ter');e.grupo();e.cil((0,13.4,0),2.8,3.6,1.8,'ter',0,None,.4);e.grupo();e.toro((0,15,0),3.4,.8,'ter');e.grupo();e.toro((0,7.6,0),5.5,.5,'bla')
@pr('huesos',22,18,11,13)
def _(e):e.grupo();e.esf((-3,3,0),(3.2,3,3),'sab');e.grupo();e.esf((-3,2.2,2.6),(1.8,1.2,1),'neg');[(e.grupo(),e.cap((a,1,b),(c,1.4,d),.8,.8,'sab')) for a,b,c,d in((1,3,8,0),(2,-1,8,4),(0,5,5,6))]
@pr('candelabro',18,46,9,40)
def _(e):e.grupo();e.cil((0,1.2,0),4,2.4,1.2,'oro',0,None,.3);e.grupo();e.cap((0,2,0),(0,24,0),1.,.9,'oro');e.grupo();e.cap((-5,24,0),(5,24,0),.8,.8,'oro');[(e.grupo(),e.cil((x,h+2.6,0),1.1,1.1,2.4,'sab',0,None,.2),e.grupo(),e.cap((x,h+5.6,0),(x,h+8,0),1.2,.3,'glo')) for x,h in((-5,24.4),(0,26.4),(5,24.4))]
if __name__=='__main__':
    t=time.time() if 'time' in globals() else 0
    import sys
    if len(sys.argv)==1:props.guarda()
    else:
        N=sys.argv[2].split(',') if len(sys.argv)>2 else [n for n in Q if n in open(__file__).read()]
        from multiprocessing import Pool
        with Pool(4) as p:D={n:im for n,im,_ in p.map(props._uno,[(n,False) for n in N],2)}
        im,_=empaca(D,520);print(im.shape);ver(im,'/opt/q/ver.png',3)
