"""Piezas de mazmorra, objetos y armas. Los mismos volumenes dan la pieza del mundo (cosas.png) y el icono fino de la interfaz (iconos.png, 40x40)."""
import json,os,sys
from enseres import *
import enseres
G_=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/'
OB={};IC={}
def ob(n,w,h,ox=None,oy=None,pi=.45,som=0):
    """pieza del mundo: ox,oy = punto que cae en el centro de la casilla que se le pide a cosa()"""
    def d(f):OB[n]=(f,w,h,w//2 if ox is None else ox,h//2 if oy is None else oy,pi,som);return f
    return d
def ic(n,s=1.6,yaw=0.,pi=.35,cy=0,mun=None):
    """objeto de bandolera: escena centrada en el origen, unos 10 de radio. mun: escala en el mundo (16-20 px)"""
    def d(f):IC[n]=(f,s,yaw,pi,cy,mun);return f
    return d
def escala(e,f):
    for l in e.L:
        l[3]*=f;l[4]*=f;l[5]*=f;l[6]*=f;l[16:20]=[v*f for v in l[16:20]]
        if l[0]==1:l[20:26]=[v*f for v in l[20:26]]
        if l[0]==3:pass
    return e
B4='mad'
# ================================================================ piezas del mundo
def cofre(e,ab,g=0,m='mad',a='oro'):
    w,d,h=((8.4,6.6,5) if not g else (12.6,9,7.4));e.grupo();e.caja((0,h,0),(w,h,d),m,.7);[(e.grupo(),e.caja((x*(w-1.6),h,0),(1.3,h+.3,d+.4),a,.4)) for x in(1,-1)]
    if not ab:
        e.grupo();e.cil((0,h*2,0),d,d,w,m,0,rz(PI/2),.5);[(e.grupo(),e.cil((x*(w-1.6),h*2,0),d+.4,d+.4,1.3,a,0,rz(PI/2),.3)) for x in(1,-1)];e.grupo();e.caja((0,h*2,d),(w+.2,.9,.6),a,.3);e.grupo();e.caja((0,h*2-1.6,d+.6),(2.,2.6,.8),a,.4);e.grupo();e.esf((0,h*2-2,d+1.4),.7,'neg')
        if g:[(e.grupo(),e.esf((x,h*2+4,d-1.4),1.3,k)) for x,k in((-6,'tur'),(0,'roj'),(6,'tur'))]
    else:e.grupo();e.caja((0,h*2+4,-d),(w,4.6,1.4),m,.5);[(e.grupo(),e.caja((x*(w-1.6),h*2+4,-d+.4),(1.3,4.8,1.4),a,.3)) for x in(1,-1)];e.grupo();e.caja((0,h*2,0),(w-1.6,.5,d-1.2),'neg',.2);e.grupo();e.caja((0,h*2+.2,d-.4),(w,.7,.6),a,.2)
ob('cofre0',22,24,11,15)(lambda e:cofre(e,0));ob('cofre1',22,28,11,19)(lambda e:cofre(e,1))
ob('cofron0',34,36,17,21)(lambda e:cofre(e,0,1,'vio' if 0 else 'caf'));ob('cofron1',34,40,17,25)(lambda e:cofre(e,1,1,'caf'))
def bloque(e,w,h,d,m,rem=None):
    e.grupo();e.caja((0,h,0),(w,h,d),m,1.);e.grupo();e.caja((0,h*2-.4,0),(w-2.2,.7,d-2.2),m,.4)
    for x in(1,-1):e.grupo();e.caja((x*(w-1.4),h,d-.2),(.9,h-1,.6),m,.2)
ob('bloque',20,26,10,17,.75)(lambda e:(bloque(e,7.6,6.4,7.4,'pie'),e.grupo(),e.caja((0,6.4,7.6),(3.4,3.4,.5),'cob',.4),e.grupo(),e.caja((0,13.2,0),(3,.4,3),'cob',.4,0,ry(PI/4))))
ob('bloqueg',36,44,18,28,.75)(lambda e:(bloque(e,15.4,11,15,'ped'),e.grupo(),e.caja((0,11,15.2),(7,7,.5),'pie',.4),e.grupo(),e.caja((0,22.6,0),(7,.5,7),'pie',.4,0,ry(PI/4)),[(e.grupo(),e.caja((x*12,22.6,z*12),(1.6,.8,1.6),'oro',.4)) for x in(1,-1) for z in(1,-1)]))
def roca(e,r_,s):g=rg(s);e.grupo();[e.esf((g.uniform(-.4,.4)*r_,r_*g.uniform(.45,.8),g.uniform(-.3,.4)*r_),(r_*g.uniform(.55,.85),r_*g.uniform(.5,.8),r_*g.uniform(.5,.8)),'cue',1.4) for _ in range(6)]
ob('roca',24,26,12,17)(lambda e:roca(e,8.6,2));ob('rocon',40,42,20,26)(lambda e:(roca(e,17,5),e.grupo(),e.esf((-9,4,10),(5,4,4),'cue'),e.grupo(),e.esf((9,3,12),(4,3.4,3.4),'cue')))
def placa(e,w,b,g=0):e.grupo();e.caja((0,.6,0),(w,.6,w),'hie',.3);e.grupo();e.caja((0,.4 if b else 1.8,0),(w-1.6,1.4,w-1.6),'ver_' if b else 'tos',.6);e.grupo();e.cil((0,1.9 if b else 3.3,0),w*.42,w*.42,.3,'glo2' if b else 'oro',0,None,.2)
for k in(0,1):ob(f'placa{k}',20,20,10,11,1.15)(lambda e,k=k:placa(e,7.6,k));ob(f'placag{k}',36,36,18,19,1.15)(lambda e,k=k:placa(e,15.,k))
def prisa(e,b):placa(e,7.6,b);e.grupo();e.cil((0,2.4 if b else 3.8,0),4.4,4.4,.3,'bla',0,None,.1);e.grupo();e.caja((0,2.8 if b else 4.2,-1.4),(.6,.2,1.8),'neg',.1);e.grupo();e.caja((1,2.8 if b else 4.2,0),(1.4,.2,.6),'neg',.1)
for k in(0,1):ob(f'prisa{k}',20,20,10,11,1.15)(lambda e,k=k:prisa(e,k))
def palanca(e,b):e.grupo();e.caja((0,2,0),(5.4,2,4),'ped',.6);e.grupo();e.cap((0,3,0),(5.6 if b else -5.6,13,0),.9,.9,'hie');e.grupo();e.esf((5.8 if b else -5.8,14,0),2.1,'ver_' if b else 'roj')
for k in(0,1):ob(f'inter{k}',24,28,12,20)(lambda e,k=k:palanca(e,k))
def antorcha(e,k):
    e.grupo();e.cil((0,1.4,0),4.4,3,1.4,'ped',0,None,.4);e.grupo();e.cap((0,2,0),(0,14,0),1.3,1.1,'hie');e.grupo();e.cil((0,16,0),2.4,4.6,2.2,'hie',0,None,.4);e.grupo();e.esf((0,18,0),(3.6,1.2,3.6),'caf' if k==4 else 'llm')
    if k<4:h=(9,11,10,12)[k];s=(-1,.6,1.2,-.4)[k];e.grupo();e.cap((0,18.6,0),(s*.6,18+h*.6,0),3.4,2.,'llm',1.2);e.cap((s*.6,18+h*.6,0),(s*1.4,18+h,0),2.,.4,'llm',1.2);e.grupo();e.cap((0,19,2),(s*.4,18+h*.45,2.4),1.9,.5,'glo')
K_.update(llm=R('e04818 f07820 fcac38 fcdc70'))
for k in range(5):ob(f'antorcha{k}',18,42,9,28)(lambda e,k=k:antorcha(e,k))
def cristal(e,b):m='glo2' if b else 'vio';e.grupo();e.cil((0,1.6,0),5,3.6,1.6,'ped',0,None,.4);e.grupo();e.cil((0,8,0),1.4,4.8,4,m,0,ry(.5),.2);e.grupo();e.cil((0,15.6,0),4.8,.4,3.6,m,0,ry(.5),.2)
for k in(0,1):ob(f'cristal{k}',20,34,10,25)(lambda e,k=k:cristal(e,k))
@ob('poste',16,34,8,25)
def _(e):e.grupo();e.cil((0,1.6,0),4.4,3.6,1.6,'ped',0,None,.4);e.grupo();e.cap((0,2,0),(0,18,0),2.4,2.1,'mad');[(e.grupo(),e.toro((0,y,0),2.4,.7,'oro')) for y in(7,15)];e.grupo();e.esf((0,20,0),(2.8,2.4,2.8),'oro')
def molino(e,k):
    e.grupo();e.cil((0,0,1),2.2,2.2,1.4,'oro',0,rx(PI/2),.3)
    for i in range(4):a=i*PI/2+k*PI/8;e.grupo();e.caja((C(a)*6.6,S(a)*6.6,0),(5.4,2.,.5),'bla' if i%2 else 'roj',.3,0,rz(a))
for k in range(4):ob(f'molino{k}',30,30,15,15,.1)(lambda e,k=k:molino(e,k))
@ob('cartel',22,28,11,19)
def _(e):[(e.grupo(),e.cap((x*5,0,0),(x*5,13,0),1.1,1.,'caf')) for x in(1,-1)];e.grupo();e.caja((0,11,1.2),(8.6,4.6,1.1),'tos',.6);[(e.grupo(),e.caja((x,y,2.4),(w,.5,.3),'caf',.1)) for x,y,w in((-1,13,5),(0,11,6),(-2,9,4))]
@ob('olla',20,24,10,16)
def _(e):e.grupo();e.esf((0,5.6,0),(6,5.6,6),'ter');e.grupo();e.cil((0,11,0),3.2,4,1.4,'ter',0,None,.4);e.grupo();e.toro((0,12.2,0),3.8,.8,'ter');e.grupo();e.toro((0,6.4,0),5.9,.6,'tur');e.grupo();e.toro((0,3.8,0),5.4,.5,'bla')
ob('mata',26,24,13,16)(lambda e:(copa(e,(0,6.6,0),8.6,6.8,7.4,'ho1',16,2,'ho3'),fl(e,(0,6.6,0),(8.4,6.8,7.4),'ama',7,3,.9)))
ob('mata_a',26,24,13,16)(lambda e:(copa(e,(0,6.6,0),8.6,6.8,7.4,'vio',16,2,'mor'),fl(e,(0,6.6,0),(8.4,6.8,7.4),'glo2',7,3,.9)))
def fogata(e,k):
    [(e.grupo(),e.esf((C(a)*7,1.4,S(a)*7),(2.2,1.7,2),'ped')) for a in np.arange(0,2*PI,PI/4)];[(e.grupo(),e.cap((C(a)*5,1.6,S(a)*5),(-C(a)*2,5.4,-S(a)*2),1.3,1.1,'caf')) for a in(.3,1.9,3.5,5.1)]
    h=(13,15,12,16)[k];s=(-1.2,.8,1.4,-.5)[k];e.grupo();e.cap((0,4,0),(s*.5,4+h*.55,0),4.2,2.6,'llm',1.4);e.cap((s*.5,4+h*.55,0),(s*1.6,4+h,0),2.6,.4,'llm',1.4);e.cap((-3,4,0),(-3.6-s*.3,4+h*.55,0),2.2,.4,'llm',1.);e.cap((3,4,0),(3.8-s*.3,3+h*.5,0),2.,.4,'llm',1.);e.grupo();e.cap((0,4,3),(s*.4,4+h*.4,3),2.4,.5,'glo')
for k in range(4):ob(f'hoguera{k}',28,34,14,22)(lambda e,k=k:fogata(e,k))
def tumbona(e):e.grupo();e.caja((0,5,0),(14,1.2,4.4),'mad',.4);e.grupo();e.caja((0,11,-4),(14,1.2,1),'mad',.4);e.grupo();e.caja((0,14.4,-4.4),(14,1.2,1),'mad',.4);[(e.grupo(),e.caja((x*12,5,0),(1.2,5,4),'hie',.4)) for x in(1,-1)]
ob('banco_s',36,28,18,18)(tumbona)
def pincho(e,b):
    e.grupo();e.caja((0,.5,0),(7.6,.5,7.6),'hie',.3)
    for x in(-4.4,0,4.4):
        for z in(-4.4,0,4.4):e.grupo();e.cil((x,1.1,z),1.3,1.3,.2,'neg',0,None,.1);(e.grupo(),e.cap((x,1,z),(x,9,z),1.4,.2,'ace_')) if b else 0
for k in(0,1):ob(f'pinchos{k}',20,26,10,17,.95)(lambda e,k=k:pincho(e,k))
@ob('lanzallamas',20,26,10,17)
def _(e):e.grupo();e.caja((0,6,0),(7,6,6),'hie',.8);e.grupo();e.cil((0,7,6),4,3.4,2.4,'cob',0,rx(PI/2),.4);e.grupo();e.cil((0,7,8.4),2.4,2.4,.4,'llm',0,rx(PI/2),.2);[(e.grupo(),e.esf((x*5,y,6),.8,'oro')) for x in(1,-1) for y in(2.4,10)]
# puertas: de frente (32x32, casillas 2x2) y de costado
def puerta(e,k):
    if k!='grieta':
        e.grupo();e.caja((0,13,0),(13,13,2),{'madera':'mad','verja':'hie','jefe':'pdm','sellada':'ped'}[k],.6)
        if k=='madera':[(e.grupo(),e.caja((x,13,2),(.4,12,.5),'caf',.1)) for x in(-8,-2.7,2.7,8)];[(e.grupo(),e.caja((0,y,2.2),(12.6,1.3,.6),'hie',.3)) for y in(6,20)];e.grupo();e.caja((0,13,3),(3.4,3.8,1.),'oro',.6);e.grupo();e.esf((0,13.8,4.2),1.1,'neg');e.grupo();e.caja((0,11.8,4),(.6,1.6,.4),'neg',.1)
        if k=='verja':e.L.clear();[(e.grupo(),e.cap((x,0,0),(x,26,0),1.3,1.3,'ace_'),e.grupo(),e.cap((x,26,0),(x,29,0),1.8,.2,'ace_')) for x in(-11,-6.6,-2.2,2.2,6.6,11)];[(e.grupo(),e.caja((0,y,1),(13,1.2,.8),'hie',.3)) for y in(6,20)]
        if k=='jefe':
            [(e.grupo(),e.caja((x*6.4,13,2),(5,11,.5),'pdm',.6)) for x in(1,-1)];[(e.grupo(),e.caja((x*12.6,13,1),(1.4,13.4,2.4),'oro',.4)) for x in(1,-1)];e.grupo();e.caja((0,26,1),(14,1.6,2.6),'oro',.4);e.grupo();e.esf((0,14,3),(5.4,6,2.4),'sab');[(e.grupo(),e.esf((x*2.2,15,5),(1.4,1.7,.8),'neg')) for x in(1,-1)];e.grupo();e.caja((0,9.4,4),(2.6,1.4,1),'sab',.4);[(e.grupo(),e.cap((x*4,18,3),(x*7.6,22.4,3),1.5,.3,'oro')) for x in(1,-1)]
        if k=='sellada':e.grupo();e.toro((0,13,2),7.6,1.1,'glo2',0,rx(PI/2));e.grupo();e.cil((0,13,2),3,3,.6,'glo2',0,rx(PI/2),.2);[(e.grupo(),e.caja((C(a)*10,13+S(a)*10,2),(1.6,.6,.5),'glo2',.1,0,rz(a))) for a in np.arange(0,2*PI,PI/4)]
    else:
        e.grupo();e.caja((0,13,-1),(13.6,13,2),'cue',1.4);g=rg(4);p=V(-1,26,1.6)
        for i in range(8):q=V(g.uniform(-3.5,3.5),26-(i+1)*3.2,1.6);e.grupo();e.cap(p,q,.9,.9,'neg');(e.grupo(),e.cap(q,q+V(g.choice([-1,1])*g.uniform(3,7),-g.uniform(1,4),0),.6,.2,'neg'));p=q
def lateral(e,k):
    m={'madera':'mad','verja':'hie','jefe':'pdm','sellada':'ped','grieta':'cue'}[k];e.grupo();e.caja((0,10,0),(2.6 if k!='grieta' else 6,10,24),m,.7);n_={'madera':'hie','verja':'ace_','jefe':'oro','sellada':'glo2','grieta':'neg'}[k]
    [(e.grupo(),e.caja((0,10,z),(3.,10.4,1.4),n_,.3)) for z in((-14,0,14) if k!='grieta' else ())];(e.grupo(),e.esf((0,20.4,6),(2.4,1.6,3),'oro')) if k in('madera','jefe') else 0
for k in('madera','verja','jefe','grieta','sellada'):ob('pt_'+k,36,40,18,24,.28)(lambda e,k=k:puerta(e,k));ob('pl_'+k,20,48,10,30,.62)(lambda e,k=k:lateral(e,k))
def portal(e,k):
    e.grupo();e.cil((0,.6,0),7.6,7.6,.6,'pdm',0,None,.3);e.grupo();e.toro((0,1.4,0),6.4,1.,'oro')
    for i in range(3):a=k*PI/6+i*2*PI/3;e.grupo();[e.esf((C(a+j*.35)*(5-j*.8),1.8,S(a+j*.35)*(5-j*.8)),1.4-j*.1,'glo2') for j in range(5)]
for k in range(4):ob(f'portal{k}',20,20,10,11,1.1)(lambda e,k=k:portal(e,k))
@ob('puente',16,18,8,8,1.35)
def _(e):[(e.grupo(),e.caja((x,1,0),(2.3,1,8.6),'mad',.4)) for x in(-5.4,0,5.4)];[(e.grupo(),e.caja((0,2.2,z*6),(8,.5,.8),'caf',.2)) for z in(1,-1)]
@ob('hielo',16,16,8,8,1.35)
def _(e):e.grupo();e.caja((0,1,0),(7.6,1,7.6),'cri',.8);e.grupo();e.cap((-4,2.4,-3),(1,2.4,-5),.6,.4,'bla')
@ob('marca',16,22,8,11,.2)
def _(e):e.grupo();e.cil((0,3.4,0),1.6,3.2,4.6,'glm',0,None,.5);e.grupo();e.esf((0,-4.6,0),2.1,'glm')
@ob('flecha',16,16,8,8,.2)
def _(e):e.grupo();e.cil((0,-1.4,0),.4,5,3.4,'glm',0,None,.4);e.grupo();e.caja((0,4,0),(2,2.6,1.6),'glm',.4)
@ob('bocadillo',20,18,10,9,.1)
def _(e):e.grupo();e.esf((0,1,0),(7.6,5.4,3),'bla');e.grupo();e.cap((-3,-3,0),(-5.4,-6.4,0),2.,.4,'bla');[(e.grupo(),e.esf((x,1,3),1.1,'neg')) for x in(-3.4,0,3.4)]
@ob('susto',16,20,8,10,.1)
def _(e):[(e.grupo(),e.cap((C(a)*3.4,S(a)*3.4,0),(C(a)*7,S(a)*7,0),1.1,.5,'roj')) for a in np.arange(.4,2.8,.55)]
def portico(e,c):
    e.grupo();e.caja((0,13,-1),(13,13,1.6),'pie',.5);e.grupo();e.caja((0,11,.4),(9.4,11,1.4),'mad',.4);[(e.grupo(),e.caja((x*4.6,9.4,1.8),(3.6,8,.5),'caf',.3)) for x in(1,-1)];[(e.grupo(),e.caja((x*4.6,14,2.4),(2.7,3.2,.4),'glo',.2)) for x in(1,-1)];[(e.grupo(),e.esf((x*1.4,8.4,2.8),.8,'oro')) for x in(1,-1)];e.grupo();e.caja((0,.8,4),(11,.8,4),'ped',.4)
    for i in range(6):e.grupo();e.caja((-12.5+i*5,24,5),(2.5,.9,6),(c,'bla')[i%2],.4,0,rx(.42));e.grupo();e.esf((-12.5+i*5,21.4,10.6),(2.4,1.9,.9),(c,'bla')[i%2])
    [(e.grupo(),e.caja((x*14,16,3),(1.,2,1.),'hie',.3),e.grupo(),e.esf((x*14,13,4),(1.8,2.1,1.8),'glo')) for x in(1,-1)]
for k,c in(('0','roj'),('1','azu'),('2','ver_'),('3','nrj'),('4','mor')):ob('portico'+k,40,46,20,37,.38)(lambda e,c=c:portico(e,c))
@ob('lama',24,10,12,7,.2)
def _(e):e.grupo();e.caja((0,1.9,0),(9.9,1.75,.55),'hie',.5);e.grupo();e.caja((0,.2,.25),(9.9,.35,.5),'osc',.2)
@ob('raiz',28,34,14,25)
def _(e):
    g=rg(9)
    for i in range(7):
        an=i*2*PI/7;p=V(C(an)*7,0,S(an)*6);e.grupo()
        for j in range(4):q=V(C(an+j*.7)*(7-j*1.4),(j+1)*4.4,S(an+j*.7)*(6-j*1.3));e.cap(p,q,1.9-j*.25,1.6-j*.25,'tco',.7);p=q
        e.cap(p,p+V(g.uniform(-3,3),2,3),.9,.2,'mos',.5)
@ob('rendija',24,34,12,25)
def _(e):e.grupo();[e.esf((s*8,y,0),(4.6,6,6),'cue',1.4) for s in(1,-1) for y in(4,11)];e.grupo();e.caja((0,8,-3),(4,8,1),'neg',.4)
# proyectiles y restos
ob('piedra',12,12,6,6)(lambda e:(e.grupo(),e.esf((0,0,0),(3.6,3.2,3.4),'ped')));ob('bala',14,14,7,7)(lambda e:(e.grupo(),e.esf((0,0,0),4.6,'hie')))
ob('tinta',16,16,8,8)(lambda e:(e.grupo(),e.esf((0,0,0),5,'neg'),e.grupo(),e.esf((-1.4,2,3.4),1.2,'mor')))
for k in range(3):
    ob(f'fuego{k}',16,18,8,10,.2)(lambda e,k=k:(e.grupo(),e.cap((0,-2,0),((-1,1,0)[k],3,0),4,2,'llm',1.),e.cap(((-1,1,0)[k],3,0),((-2,2,.6)[k],7,0),2,.4,'llm',1.),e.grupo(),e.cap((0,-2,3),(0,1.6,3),2,.6,'glo')))
for k in(0,1):
    ob(f'papel{k}',14,14,7,7,.3)(lambda e,k=k:(e.grupo(),e.caja((0,0,0),(4,5,.5),'bla',.3,0,rz(.4+k*1.4)),[(e.grupo(),e.caja((0,y,.8),(2.6,.4,.3),'neg',.1,0,rz(.4+k*1.4))) for y in(-1.6,1.4)]))
    ob(f'orbe{k}',16,16,8,8,.2)(lambda e,k=k:(e.grupo(),e.esf((0,0,0),4.6+k*.5,'vio'),e.grupo(),e.esf((-1.2,1.4,3.6),1.6,'bla')));ob(f'orbev{k}',16,16,8,8,.2)(lambda e,k=k:(e.grupo(),e.esf((0,0,0),4.6+k*.5,'ver_'),e.grupo(),e.esf((-1.2,1.4,3.6),1.6,'bla')))
    ob(f'hueso{k}',18,18,9,9,.2)(lambda e,k=k:(e.grupo(),e.cap((-4*C(.6+k*1.57),-4*S(.6+k*1.57),0),(4*C(.6+k*1.57),4*S(.6+k*1.57),0),1.2,1.2,'sab'),[(e.grupo(),e.esf((q*5*C(.6+k*1.57+q2*.26),q*5*S(.6+k*1.57+q2*.26),0),1.7,'sab')) for q in(1,-1) for q2 in(1,-1)]))
    ob(f'petardo{k}',14,20,7,13,.2)(lambda e,k=k:(e.grupo(),e.cil((0,0,0),2.6,2.6,4.4,'roj',0,rz(.2),.4),e.grupo(),e.toro((0,0,0),2.6,.6,'ama',0,rz(.2)),e.grupo(),e.cap((-1,4.6,0),(1.4,8,0),.5,.5,'caf'),e.grupo(),e.esf((1.6,8.6,0),1.5+k*.7,'glo')))
for k in range(4):ob(f'chanclav{k}',22,22,11,11,.2)(lambda e,k=k:chancla(e,k*PI/2))
def chancla(e,a=0.):
    q=lambda x,y,z=0:(x*C(a)-y*S(a),x*S(a)+y*C(a),z);e.grupo();e.cap(q(0,-4.6),q(0,4),3.,3.8,'azu',1.);e.grupo();e.cap(q(0,5,3),q(-3,-.4,3.6),.9,.9,'roj');e.grupo();e.cap(q(0,5,3),q(3,-.4,3.6),.9,.9,'roj')
ob('anzuelo',12,14,6,7,.2)(lambda e:(e.grupo(),e.toro((0,-1,0),2.8,.8,'ace_',0,rx(PI/2)),e.grupo(),e.cap((2.6,0,0),(2.6,5,0),.8,.8,'ace_')))
ob('zeta',14,14,7,7,.1)(lambda e:(e.grupo(),e.cap((-3,3.6,0),(3,3.6,0),.9,.9,'bla'),e.cap((3,3.6,0),(-3,-3.6,0),.9,.9,'bla'),e.cap((-3,-3.6,0),(3,-3.6,0),.9,.9,'bla')))
# ================================================================ objetos (icono + mundo)
def jarra(e,n):
    e.grupo();e.cil((0,0,0),5.4,5.8,7,'vid2' if n<2 else 'ama',0,None,.6)
    if n==1:e.grupo();e.cil((0,-3.4,0),5.6,5.8,3.7,'ama',0,None,.6)
    e.grupo();e.toro((7,-.4,0),3.2,1.,'vid2',0,rx(PI/2));[(e.grupo(),e.cil((0,y,0),6.,6.,.6,'vid2',0,None,.2)) for y in(-6.6,)]
    if n==2:e.grupo();[e.esf((x,7.6+abs(x)*-.1,z),(2.6,2.3,2.6),'bla',.8) for x,z in((-3.4,0),(0,2.4),(3.4,0),(0,-2.4),(-2,2),(2.4,1.8))];e.cap((-4.6,6,3),(-5,2.6,3.4),1.3,.9,'bla',.6);[(e.grupo(),e.cap((x,4,5.4),(x,-4,5.4),.45,.45,'glo')) for x in(-2.4,)]
K_.update(glm=R('b87820 f0b838 fcdc68 fff4b8'));K_.update(vid2=R('3a4468 5c6c94 8c9cc0 c4d4ec f0f8ff'))
for n in range(3):ic(f'cana{n}',1.75,0,.35,-1,.95)(lambda e,n=n:jarra(e,n))
ic('barril',1.5,0,.35,0,.9)(lambda e:(tonel(e,0,0,-7),))
for k in range(4):ic(f'duro{k}',1.7,k*PI/4,.2,0,.62)(lambda e:(e.grupo(),e.cil((0,0,0),8,8,1.3,'oro',0,rx(PI/2),.5),e.grupo(),e.toro((0,0,0),7.2,1.,'oro',0,rx(PI/2)),e.grupo(),e.cap((0,-3.4,1.4),(0,3.4,1.4),1.3,1.3,'ama'),e.grupo(),e.cap((0,-3.4,-1.4),(0,3.4,-1.4),1.3,1.3,'ama')))
ic('billete',1.6,.3,.5,0,.8)(lambda e:([(e.grupo(),e.caja((0,i*1.6-2,0),(9.4,.7,5),'ver_',.3)) for i in range(3)],e.grupo(),e.caja((0,1.4,0),(2.4,1.,5.3),'bla',.2)))
def rayo(e):e.grupo();e.cap((3,9,0),(-3.4,.6,0),2.2,2.2,'ama',.4);e.cap((-3.4,.6,0),(3.6,.8,0),2.,2.,'ama',.4);e.cap((3.6,.8,0),(-3,-9,0),2.2,.4,'ama',.4)
ic('nervio',1.65,0,.2,0,.8)(rayo)
def llave(e,m,g=0):
    e.grupo();e.toro((-4,4,0),4.4 if g else 3.8,1.6,m,0,rx(PI/2));e.grupo();e.cap((-1.4,1.4,0),(7,-7,0),1.5,1.5,m);e.grupo();e.cap((4.4,-4.4,0),(7,-1.8,0),1.3,1.2,m);e.grupo();e.cap((6.8,-6.8,0),(9.2,-4.4,0),1.3,1.2,m)
    if g:e.grupo();e.esf((-4,4,0),2.4,'roj');[(e.grupo(),e.esf((-4+C(a)*6.4,4+S(a)*6.4,0),1.5,m)) for a in(1.2,2.36,3.5)]
ic('llave',1.6,0,.15,0,.85)(lambda e:llave(e,'ace_'));ic('llavon',1.6,0,.15,0,.9)(lambda e:llave(e,'oro',1))
ic('plano',1.6,0,.3,0,.85)(lambda e:(e.grupo(),e.caja((0,0,0),(8,6.4,.6),'pie',.4),e.grupo(),e.cil((-8.4,0,.4),1.7,1.7,7.,'tos',0,None,.3),e.grupo(),e.cil((8.4,0,.4),1.7,1.7,7.,'tos',0,None,.3),[(e.grupo(),e.esf((x,y,1),.9,'roj')) for x,y in((-5,-3),(-2.6,-1),(.4,-1.6),(2.6,.8))],e.grupo(),e.caja((4.6,3,1),(1.8,.6,.4),'roj',.1,0,rz(.78)),e.grupo(),e.caja((4.6,3,1),(1.8,.6,.4),'roj',.1,0,rz(-.78))))
ic('brujula',1.6,0,.3,0,.85)(lambda e:(e.grupo(),e.cil((0,0,0),8.4,8.4,1.8,'oro',0,rx(PI/2),.6),e.grupo(),e.cil((0,0,1.6),6.6,6.6,.6,'bla',0,rx(PI/2),.2),e.grupo(),e.cap((0,0,2.8),(3.4,4.4,2.8),1.4,.2,'roj'),e.grupo(),e.cap((0,0,2.8),(-3.4,-4.4,2.8),1.4,.2,'azu'),e.grupo(),e.esf((0,9.6,0),1.8,'oro')))
def sello(e,m,i):
    e.grupo();e.cil((0,0,0),8.8,8.8,1.6,'oro',0,rx(PI/2)@ry(.0),.6);e.grupo();e.cil((0,0,1.6),7,7,.8,m,0,rx(PI/2),.4);[(e.grupo(),e.esf((C(a)*8.8,S(a)*8.8,.6),1.3,'oro')) for a in np.arange(PI/2,PI*2.5,2*PI/5)]
    if i==0:e.grupo();e.esf((0,-.6,2.6),(4.4,3,1.4),'tos');[(e.grupo(),e.cap((x,-1.4,3.8),(x+1,1.4,3.8),.5,.5,'bla')) for x in(-2,.2,2.2)]
    if i==1:e.grupo();e.esf((0,-1,2.6),(3.4,3.8,1.4),'bla');e.grupo();e.cap((0,2,2.8),(0,5,2.8),.7,.5,'bla')
    if i==2:e.grupo();e.esf((0,.6,2.6),(3.8,2.4,1.4),'bla');e.grupo();e.esf((0,.6,3.8),(1.7,2.,.8),'neg')
    if i==3:[(e.grupo(),e.esf((C(a)*2.8,S(a)*2.8,2.8),1.5,'bla')) for a in np.arange(0,2*PI,2*PI/5)];e.grupo();e.esf((0,0,3),1.5,'ama')
    if i==4:e.grupo();[e.cap((0,0,2.8),(C(a)*5.4,S(a)*5.4,2.8),1.8,.2,'glo',.3) for a in np.arange(PI/2,PI*2.5,2*PI/5)]
for i,m in enumerate(('azu','ver_','nrj','tur','mor')):ic(f'sello{i+1}',1.65,0,.12,0,.95)(lambda e,m=m,i=i:sello(e,m,i))
ic('petardos',1.6,0,.3,0,.8)(lambda e:([(e.grupo(),e.cil((x,-1,0),2.6,2.6,6,'roj',0,rz(x*-.03),.5)) for x in(-5,0,5)],e.grupo(),e.caja((0,-1,1.6),(7.8,1.4,2),'ama',.4),[(e.grupo(),e.cap((x,5,0),(x*.3+1,8.6,0),.6,.6,'caf')) for x in(-5,0,5)],e.grupo(),e.esf((1,9,0),1.7,'glo')))
ic('chancla',1.7,.0,.25,0,.85)(lambda e:chancla(e,-.5))
ic('tirachinas',1.65,0,.15,0,.85)(lambda e:(e.grupo(),e.cap((0,-9,0),(0,-1,0),1.8,1.7,'mad'),e.cap((0,-1,0),(-5,6,0),1.7,1.4,'mad',.6),e.cap((0,-1,0),(5,6,0),1.7,1.4,'mad',.6),e.grupo(),e.cap((-5,6,0),(0,2.4,4),.7,.7,'roj'),e.grupo(),e.cap((5,6,0),(0,2.4,4),.7,.7,'roj'),e.grupo(),e.esf((0,2.4,4.4),2.,'ped')))
ic('cana_p',1.6,0,.2,0,.85)(lambda e:(e.grupo(),e.cap((-8,-8,0),(6,9,0),1.3,.5,'mad'),e.grupo(),e.cap((6,9,0),(8,-3,0),.35,.35,'bla'),e.grupo(),e.cil((-4.4,-3,1.4),2.4,2.4,1.4,'ace_',0,rx(PI/2),.4),e.grupo(),e.esf((8,-4,0),1.7,'roj'),e.grupo(),e.cap((8,-5.6,0),(6.6,-8,0),.6,.5,'ace_')))
ic('farol',1.6,.3,.3,0,.85)(lambda e:(e.grupo(),e.cil((0,-6.8,0),5.6,5,1.2,'hie',0,None,.4),e.grupo(),e.cil((0,-1,0),4,4.4,4.6,'glo',0,None,.4),[(e.grupo(),e.cap((C(a)*4.4,-6,S(a)*4.4),(C(a)*4.4,4,S(a)*4.4),.6,.6,'hie')) for a in np.arange(.4,6.4,PI/3)],e.grupo(),e.cil((0,5.4,0),5.6,2,1.8,'hie',0,None,.4),e.grupo(),e.toro((0,8.6,0),2.4,.7,'hie',0,rx(PI/2))))
def vara(e,k):
    e.grupo();e.cap((-6,-9,0),(3,3,0),1.4,1.2,'mad')
    if k==0:[(e.grupo(),e.toro((4,4.6,0),r_,.9,'tur',0,rx(PI/2-.4)@ry(.3))) for r_ in(5,2.8)];e.grupo();e.esf((4,4.6,0),1.7,'bla')
    else:e.grupo();e.cil((4.6,1.4,0),.4,3.,3,'cri',0,rz(-.5),.2);e.grupo();e.cil((6.6,6.6,0),3,.3,3.4,'cri',0,rz(-.5),.2);[(e.grupo(),e.esf(p,.9,'bla')) for p in((-1,6,0),(8.6,0,1),(1,9,0))]
ic('levante',1.6,0,.2,0,.85)(lambda e:vara(e,0));ic('poniente',1.6,0,.2,0,.85)(lambda e:vara(e,1))
ic('torcida',1.6,0,.2,0,.85)(lambda e:(e.grupo(),e.cil((0,0,0),8.4,8.4,1.6,'vio',0,rx(PI/2),.5),e.grupo(),e.cil((0,0,1.6),6.6,6.6,.5,'neg',0,rx(PI/2),.2),e.grupo(),e.cap((-3,4.4,2.6),(3.6,-4,2.6),1.2,.4,'roj'),e.grupo(),e.cap((0,0,2.8),(-4,-3.4,2.8),1.2,.4,'glo2'),e.grupo(),e.cil((0,9.4,0),1.8,1.8,1.2,'vio',0,None,.3)))
ic('bocata',1.6,.35,.45,0,.85)(lambda e:(e.grupo(),e.cap((-6,-2.6,0),(6,-2.6,0),3.6,3.6,'tos'),e.grupo(),e.caja((0,.2,0),(8.6,.7,3.8),'ver_',.5),e.grupo(),e.caja((0,1.4,.2),(8.4,.8,3.6),'roj',.4),e.grupo(),e.cap((-6,3.4,0),(6,3.4,0),3.2,3.2,'tos'),[(e.grupo(),e.cap((x-1,6,1.6),(x+1,6,2.6),.5,.5,'bla')) for x in(-4,0,4)]))
ic('termo',1.6,0,.3,0,.85)(lambda e:(e.grupo(),e.cil((0,-2,0),4.2,4.2,6.4,'roj',0,None,.8),e.grupo(),e.cil((0,5.4,0),3.4,3.,1.4,'ace_',0,None,.4),e.grupo(),e.cil((0,8,0),3,2.6,1.6,'ace_',0,None,.6),e.grupo(),e.toro((0,-2,0),4.2,.9,'bla'),e.grupo(),e.toro((5,-1,0),2.8,.8,'ace_',0,rx(PI/2))))
ic('flotador',1.6,.2,.6,0,1.15)(lambda e:(e.grupo(),e.toro((0,-3,0),6.2,3,'ama'),[(e.grupo(),e.toro((C(a)*6.2,-3,S(a)*6.2),3.05,.5,'roj',0,ry(-a)@rx(PI/2))) for a in(.4,2,3.6,5.2)],e.grupo(),e.cap((5,-1,3),(5.6,5,4),2,1.8,'ama'),e.grupo(),e.esf((5.8,6.4,4.4),2.9,'ama'),e.grupo(),e.cap((7.6,6,6),(9.4,5.6,7),1.1,.7,'nrj'),e.grupo(),e.esf((6.6,7.4,6.8),.6,'neg')))
ic('botas',1.6,.5,.35,0,.85)(lambda e:[(e.grupo(),e.cap((x,-5,-1),(x,6,-1.4),2.7,3.,'nrj',.6),e.cap((x,-5.4,-1),(x,-5.8,5.4),2.7,2.3,'nrj',.6),e.grupo(),e.caja((x,-8.4,2),(2.9,.8,5.2),'bla',.5),e.grupo(),e.toro((x,6.6,-1.4),3,.9,'bla')) for x in(-4,4)])
ic('guantes',1.6,0,.25,0,.85)(lambda e:[(e.grupo(),e.esf((x,0,0),(3.8,4.4,2.6),'tos'),[e.cap((x+dx,2.6,0),(x+dx*1.25,7.4,0),1.2,1.1,'tos',.4) for dx in(-2.4,0,2.4)],e.cap((x-s*3,-.6,1),(x-s*5.4,2.8,1.4),1.2,1.,'tos',.4),e.grupo(),e.cil((x,-5.6,0),3,3.4,1.7,'roj',0,None,.4)) for x,s in((-5,1),(5,-1))])
def espada(e,m,g,r_):
    e.grupo();e.cap((-8.6,-8.6,0),(-4.6,-4.6,0),1.3,1.2,'caf');e.grupo();e.esf((-9.2,-9.2,0),1.7,g)
    if m=='mad':e.grupo();e.cap((-4.6,-4.6,0),(8.6,8.6,0),1.5,1.3,'mad');[(e.grupo(),e.toro((x,x,0),1.7,.5,'caf',0,rz(-PI/4))) for x in(-3,3,7)];return
    e.grupo();e.cap((-6.6,-1.6,0),(-1.6,-6.6,0),1.2,1.2,g);e.grupo();e.caja((2,2,0),(r_,7.6,.8),m,.3,0,rz(-PI/4));e.grupo();e.cap((6.6,6.6,0),(9.4,9.4,0),r_*1.,.2,m);e.grupo();e.cap((-3,-3,1),(6,6,1),.45,.3,'bla')
    if g=='glo2':e.grupo();e.esf((-4,-4,1.4),1.6,'glo2')
for i,(m,g,r_) in enumerate((('mad','caf',1.),('ace_','cob',1.8),('cri','azu',2.),('ama','glo2',2.2))):ic(f'espada{i+1}',1.55,0,.1,0,.85)(lambda e,m=m,g=g,r_=r_:espada(e,m,g,r_))
def escudo(e,m,k):
    e.grupo();e.esf((0,0,-1),(8,8.8,2.6),m);e.grupo();e.toro((0,0,0),7.8,1.1,('ace_','ace_','oro')[k],0,rx(PI/2))
    if k==0:[(e.grupo(),e.caja((x,0,1.4),(.4,7,.5),'caf',.1)) for x in(-4,0,4)];e.grupo();e.esf((0,0,2),(2.2,2.2,1.4),'ace_')
    if k==1:e.grupo();e.caja((0,0,1.6),(1.3,6.4,.7),'bla',.2);e.grupo();e.caja((0,1,1.6),(5.8,1.3,.7),'bla',.2)
    if k==2:[(e.grupo(),e.cap((0,0,2),(C(a)*5.4,S(a)*5.4,1.4),1.3,.3,'oro')) for a in np.arange(PI/2,PI*2.5,PI/4)];e.grupo();e.esf((0,0,2.4),2.4,'glo2')
for i,m in enumerate(('mad','azu','roj')):ic(f'escudo{i+1}',1.65,.25,.12,0,.85)(lambda e,m=m,i=i:escudo(e,m,i))
for i,(m,b) in enumerate((('ver_','bla'),('azu','ama'),('mor','oro'))):ic(f'ropa{i+1}',1.6,0,.12,0,.85)(lambda e,m=m,b=b:(e.grupo(),e.caja((0,-1.4,0),(5,7,2),m,1.2),[e.cap((s*4,4.6,0),(s*8.6,-.6,0),2.4,2.1,m,.8) for s in(1,-1)],[(e.grupo(),e.cap((s*8,.2,0),(s*9,-1.,0),2.3,2.2,b)) for s in(1,-1)],e.grupo(),e.toro((0,5.6,0),2.4,.8,b,0,rx(.3)),e.grupo(),e.caja((0,-2,2.),(5.,1.1,.5),b,.2)))
for i,m in enumerate(('roj','azu','ver_','ama','mor','glo2')):ic(f'anillo{i+1}',1.6,.4,.3,0,.8)(lambda e,m=m:(e.grupo(),e.toro((0,-2.4,0),5.4,1.4,'oro',0,rx(PI/2)),e.grupo(),e.cil((0,4,0),2.4,3.2,1.2,'oro',0,None,.3),e.grupo(),e.cil((0,6,0),3.4,3,1.2,m,0,None,.3),e.grupo(),e.cil((0,8,0),3,1.2,.9,m,0,None,.2)))
ic('pan',1.6,.3,.45,0,.9)(lambda e:(e.grupo(),e.esf((0,-1,0),(9,4.6,5.4),'tos'),[(e.grupo(),e.cap((x-1,3,1),(x+1.4,2.4,4),.8,.6,'pie')) for x in(-4.6,0,4.6)]))
ic('carta',1.6,.15,.3,0,.85)(lambda e:(e.grupo(),e.caja((0,0,0),(9,6,.7),'bla',.4),e.grupo(),e.cap((-8,5,1),(0,-1,1),.45,.45,'gri'),e.grupo(),e.cap((8,5,1),(0,-1,1),.45,.45,'gri'),e.grupo(),e.esf((0,-1,1.2),(2.2,2.2,.9),'roj')))
ic('foto',1.6,.1,.2,0,.85)(lambda e:(e.grupo(),e.caja((0,0,0),(7.4,8.6,.6),'bla',.3),e.grupo(),e.caja((0,1.4,.6),(5.8,5.4,.4),'azu',.1),e.grupo(),e.esf((-1.6,1.4,1.2),(1.7,2,.5),'tos'),e.grupo(),e.esf((2,1,1.2),(1.7,2,.5),'pie'),e.grupo(),e.caja((0,-2.6,1.1),(5.6,1.4,.3),'ver_',.1)))
ic('pieza',1.6,.2,.3,0,.85)(lambda e:(e.grupo(),e.cil((0,0,0),5.8,5.8,1.7,'cob',0,rx(PI/2),.4),[(e.grupo(),e.caja((C(a)*7,S(a)*7,0),(1.7,1.5,1.5),'cob',.3,0,rz(a))) for a in np.arange(0,2*PI,PI/4)],e.grupo(),e.cil((0,0,1.4),2.4,2.4,.8,'neg',0,rx(PI/2),.2)))
ic('hierba',1.6,0,.3,0,.85)(lambda e:([(e.grupo(),e.cap((0,-8,0),(C(a)*7,2+S(a)*7,0),1.1,.8,'ho2'),e.esf((C(a)*7,2+S(a)*7,0),(2.6,2.6,1.6),'ho1',.6)) for a in np.arange(.2,3.1,.55)],e.grupo(),e.toro((0,-6,0),1.7,.8,'roj')))
def _arm(n):
    def f(e):
        import figuras as fg
        K_.update({k:v for k,v in fg.ARM.items() if k not in K_});d=np.array((.0,.34,.94));fg.arma_(e,np.array((0.,-2.,-6.)),d,n,'nacho')
    return f
ic('escopeta',1.15,-1.15,.25,0,.95)(_arm(5))
ic('garbancera',1.35,-1.15,.25,0,.95)(_arm(6))
ic('corcho',1.9,.5,.4,0,.62)(lambda e:(e.grupo(),e.cil((0,0,0),3.6,4.4,5.2,'mad',0,None,.6),e.grupo(),e.toro((0,-3,0),3.7,.45,'caf')))
ic('patinete',1.35,-.9,.35,11,.8)(lambda e:([(e.grupo(),e.cil((0,2.2,z),2.4,2.4,.8,'neg',0,rz(PI/2),.3)) for z in(-10,10)],e.grupo(),e.caja((0,3.6,-1.5),(2.6,1.,9),'tur',.4),e.grupo(),e.cap((0,3,9),(0,21,6.2),1.1,1.,'hie'),e.grupo(),e.cap((-5,21.4,6.),(5,21.4,6.),1.,1.,'hie')))
SP_={**SP,'glo2':2.,'glo':1.6,'llm':1.2,'neg':1.2}
def _o(n):
    f,w,h,ox,oy,pi,som=OB[n];e=Esc();f(e);a,mk,_=pixela(e,K_,w,h,ox,oy,0,pi,4,peso=SP_,ruido=RUI,dz=2.6);idx=[e.M.index(m)+1 for m in('glo','glo2','llm') if m in e.M];(a.__setitem__((np.isin(mk,idx)&(a[...,3]>0),3),250) if idx and n not in('placa0','placag0','prisa0') else 0);return n,a
def _i(a):
    n,t=a;f,s,yaw,pi,cy,mun=IC[n];e=Esc();f(e)
    if t==0:escala(e,s);W=H=40;c=20
    else:escala(e,mun);W=H=22;c=11
    a,_,_=pixela(e,K_,W,H,c,c+(cy*s if t==0 else cy*mun),yaw,pi,5 if t==0 else 6,peso=SP_,dz=2.2 if t else 3.);return n,t,a
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:o=p.map(_o,list(OB),4);i=p.map(_i,[(n,t) for n in IC for t in(0,1) if t==0 or IC[n][5]],4)
    D={n:a for n,a in o};D.update({n:a for n,t,a in i if t==1})
    # sombras blandas y gota de agua
    for n,w,h in(('sombra',26,11),('sombrag',68,24)):
        y,x=np.mgrid[:h,:w];d=((x-w/2+.5)/(w/2))**2+((y-h/2+.5)/(h/2))**2;a=np.zeros((h,w,4),np.uint8);a[...,:3]=(14,8,34);a[...,3]=np.where(d<.55,120,np.where(d<.95,74,0));D[n]=a
    for k in range(3):
        y,x=np.mgrid[:12,:34];d=((x-16.5)/(11+k*2))**2+((y-5.5)/(3.6+k*.7))**2;a=np.zeros((12,34,4),np.uint8);m=(d<1)&(d>(.58 if k!=1 else .45));a[m]=(216,246,250,230);a[(d<.58)]=(88,176,204,90);D[f'gota{k}']=a
    im,pos=empaca(D,512);J={}
    for n,(x,y) in pos.items():
        h,w=D[n].shape[:2];J[n]=[x,y,w,h]+([OB[n][3],OB[n][4]] if n in OB else [w//2,h//2])
    Image.fromarray(im).save(G_+'cosas.png',optimize=True);json.dump(J,open(G_+'cosas.json','w'),separators=(',',':'))
    I={n:a for n,t,a in i if t==0};
    for n in('marca','flecha','bocadillo'):f,w,h,ox,oy,pi,_=OB[n];e=Esc();f(e);escala(e,1.9);I[n]=pixela(e,K_,40,40,20,20,0,pi,5,peso=SP_)[0]
    im2,pos=empaca(I,410);json.dump({n:list(map(int,p)) for n,p in pos.items()},open(G_+'iconos.json','w'),separators=(',',':'));Image.fromarray(im2).save(G_+'iconos.png',optimize=True)
    a=np.zeros((max(im.shape[0],im2.shape[0]),922+10,4),np.uint8);a[:im.shape[0],:512]=im;a[:im2.shape[0],520:930]=im2;ver(a,'/opt/q/ver.png',2);print(im.shape,im2.shape,len(J),len(I))
    viejo=set('tajo chispa boom aro humo esp'.split());import re
