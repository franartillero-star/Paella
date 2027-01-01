"""Vegetacion, mobiliario, coches, barcos y monumentos. atlas gfx/props.png + props.json {n:[x,y,w,h,ox,oy,vaiven]} y sombras para ciudad.py"""
from fauna import *
import fauna
Q={}
def pr(n,w,h,ox=None,oy=None,vai=0,sol=(1,1)):
    def d(f):Q[n]=(f,w,h,w//2 if ox is None else ox,h-6 if oy is None else oy,vai,sol);return f
    return d
rg=np.random.default_rng
K_=dict(ho1=ramp('4c9a40',7,1.),ho2=ramp('3a8450',7,1.),ho3=ramp('7ab048',7,1.),pin=ramp('2f7048',7,1.),pal=ramp('5aa844',7,1.05),jac=ramp('9a78d8',7,.95),bug=ramp('e0489c',7,1.),nrj=ramp('f08c28',5,1.),tco=ramp('8a6444',7,1.),tpa=ramp('a8805c',7,1.),hie=R('141c26 222e3a 364654 566a78 8ca0a8'),glo=R('f8d880 fff0b8 fffbe8'),mad=ramp('a86c3c',7,1.),pie=ramp('c8b498',7,.95),pid=ramp('a08c78',7,.95),bla=R('8c90ac b8bccc dcdee6 f4f4f4 ffffff ffffff'),cre=ramp('ecdcb8',7,1.),roj=ramp('d04038',7,1.),azu=ramp('3878c0',7,1.),ver=ramp('3c9060',7,1.),ama=ramp('ecb838',7,1.),nar=ramp('e88438',7,1.),mor=ramp('8858b8',7,1.),tur=ramp('38a8a8',7,1.),gri=ramp('9ca0b0',7,1.),osc=R('14101e 201a2c 302a3e 4a4458 6c6880'),vid=R('1c3048 2c4c6c 4a7898 86b8cc d8f0f4'),agu=R('60b8d8 a0e0f0 e0fcff ffffff'),ter=ramp('c06c48',7,1.),tej=ramp('c45c38',7,1.),oro=R('8c5c18 d09c30 f8dc78 fff8c8'),luz=R('ffd860 fff0a0 ffffff'),neg=R('0c0a14 14121c 201c2a 302c3c'),mag=RA['mag'],car=ramp('d8a878',7,1.),fue=RA['fue'],mus=ramp('6c8c50',7,1.),ros=ramp('ec94b0',7,1.),hor=ramp('b0a8a0',7,.9))
RUI={'ho1':.42,'ho2':.42,'ho3':.42,'pin':.42,'jac':.42,'bug':.45,'mus':.3}
def copa(e,c,rx_,ry_,rz_,m,n=22,s=1,m2=None,r0=.42,r1=.6):
    g=rg(s);c=V(*c);e.grupo();e.esf(c,(rx_*.72,ry_*.72,rz_*.72),m,2.)
    for i in range(n):
        h=1-2*(i+.5)/n;R_=np.sqrt(1-h*h);an=i*2.39996+g.random()*.5;p=c+V(C(an)*R_*rx_*.72,h*ry_*.70,S(an)*R_*rz_*.72);q=g.uniform(r0,r1)*min(rx_,ry_);(e.grupo() if i%3==0 else 0);e.esf(p,q,m2 if m2 and g.random()<.3 else m,1.4)
def fl(e,c,r_,m,n,s=2,cap=.9):
    g=rg(s)
    for i in range(n):h=g.uniform(-.3,1);R_=np.sqrt(1-h*h);an=g.uniform(-.4,PI+.4);e.grupo();e.esf(V(*c)+V(C(an)*R_*r_[0],h*r_[1],S(an)*R_*r_[2]),g.uniform(.8,1.3)*cap,m)
def palmera(e,s,h,cu):
    g=rg(s);p=V(0,0,0);e.grupo();n=9
    for i in range(n):q=V(cu*(i+1)**1.6/n**1.6*h*.18,(i+1)*h/n,0);e.cap(p,q,2.7-.09*i,2.2-.08*i,'tpa',.3);p=q
    e.grupo();e.esf(p+V(0,-.6,0),(3.,2.6,3.),'tco')
    for k in range(3):an=k*2.1+.5;e.grupo();e.esf(p+V(C(an)*2.6,-2.6,S(an)*2.6),1.5,'nrj')
    for i in range(13):
        an=i*2*PI/13+g.uniform(-.1,.1);el=.75 if i%2 else .15;L_=g.uniform(15,18);d=V(C(an),0,S(an));a=p;e.grupo()
        for j in range(6):
            t=(j+1)/6.;b=p+d*L_*(t*(1.05-.12*t))+V(0,el*L_*.8*t-L_*(.55+el*.55)*t*t,0);e.cap(a,b,1.6*(1-t*.55)+.35,1.6*(1-(t+.16)*.6)+.2,'pal',.5);u=np.cross(d,V(0,1,0))
            if j>0:[e.cap(b,b+u*sg*(3.4*(1-t*.55))+V(0,-2.2*(1-t*.3),0)+d*1.2,.8,.3,'pal',.6) for sg in(1,-1)]
            a=b
@pr('palmera',72,84,36,76,1)
def _(e):palmera(e,1,50,.35)
@pr('palmera2',72,72,36,64,1)
def _(e):palmera(e,5,38,-.5)
@pr('datilera',104,160,52,150,1)
def _(e):palmera(e,13,104,.10)
@pr('palmeron',72,102,36,94,1)
def _(e):palmera(e,9,66,.15)
def tronco(e,h,r_,ab=1,m='tco',ram=1):
    e.grupo();e.cap((0,0,0),(0,h,0),r_*1.25,r_*.9,m,1.)
    for s in(1,-1):e.cap((0,1.5,.4),(s*r_*2.,0,1.),r_*.8,r_*.4,m,1.)
    if ram:[e.cap((0,h*.72,0),(s*h*.42,h*1.2,0),r_*.7,r_*.45,m,1.) for s in(1,-1)]
@pr('ficus',84,86,42,78,1)
def _(e):tronco(e,22,3.6);copa(e,(0,38,0),30,21,24,'ho2',34,3,'ho1',.34,.5)
@pr('platano',68,76,34,68,1)
def _(e):tronco(e,22,2.4,m='pie');copa(e,(0,38,0),23,19,19,'ho1',28,4,'ho3',.34,.5)
@pr('naranjo',44,52,22,46,1)
def _(e):tronco(e,14,1.6,ram=0);copa(e,(0,25,0),14,12.5,13,'ho2',20,6,'ho1');fl(e,(0,25,0),(13.5,12.,13.),'nrj',13,3,1.35)
@pr('jacaranda',72,76,36,68,1)
def _(e):tronco(e,24,2.3);copa(e,(0,40,0),25,17,20,'jac',30,8,'jac',.34,.5)
@pr('pino',56,78,28,70,1)
def _(e):
    tronco(e,30,2.5,ram=0);[copa(e,(x,y,z),w,h,w*.85,'pin',16,s,'ho2',.4,.55) for x,y,z,w,h,s in((0,30,0,18,8,1),(-3,38,0,16,8,2),(2,46,0,12.5,7.5,3),(0,53,0,8,6.5,4))]
@pr('pino2',72,74,36,66,1)
def _(e):e.grupo();e.cap((0,0,0),(3,20,0),2.8,2.1,'tco',.8);e.cap((3,20,0),(-5,36,0),2.1,1.4,'tco',.8);e.cap((3,20,0),(12,35,0),1.8,1.2,'tco',.8);copa(e,(-7,41,0),18,9,14,'pin',20,5,'ho2');copa(e,(13,38,1),14,8,12,'pin',16,6,'ho2')
@pr('cipres',28,82,14,75,1)
def _(e):tronco(e,8,1.6,ram=0);[copa(e,(0,12+i*8.4,0),7.6-abs(i-2)*.9-(i>4)*1.6,7.4,7.-(i>4)*1.5,'pin',10,i+3,None,.55,.75) for i in range(7)]
@pr('arbusto',32,28,16,23)
def _(e):copa(e,(0,8,0),11,8.4,9,'ho1',18,2,'ho3')
@pr('adelfa',36,36,18,30,1)
def _(e):copa(e,(0,12,0),13,11.5,10,'ho2',20,5);fl(e,(0,12,0),(12.6,11.4,10.4),'ros',26,4,1.25)
@pr('buganvilla',44,36,22,30,1)
def _(e):copa(e,(0,11,0),17,11,10,'bug',26,9,'ho2',.4,.55)
@pr('seto',36,22,18,17,0)
def _(e):e.grupo();[e.esf((x,5.5,z),(4.6,5.4,4.4),'ho2',2.) for x in(-10,-5,0,5,10) for z in(-1.5,1.5)]
@pr('flores',32,18,16,13)
def _(e):
    e.grupo();e.caja((0,2.4,0),(12,2.4,4.2),'ter',.6);e.grupo();e.caja((0,4.7,0),(12.6,.7,4.8),'ter',.3);copa(e,(-6,6,0),6,3.6,4,'ho1',8,2);copa(e,(6,6,0),6,3.6,4,'ho1',8,3);g=rg(4)
    for i in range(18):e.grupo();e.esf((g.uniform(-10.5,10.5),g.uniform(7.6,10.),g.uniform(-3,4)),1.35,('roj','ama','ros','bla','mor')[i%5])
@pr('chumbera_p',40,36,20,30)
def _(e):
    for i,(x,y,z,w,h,a) in enumerate(((0,6,0,5,6.4,0),(-6,11,1,4.4,5.4,.6),(6,12,0,4.6,5.6,-.55),(-1,16,-1,4.4,5.4,.1),(-11,17,0,3.6,4.6,.5),(11,18,0,3.8,4.6,-.4),(4,21,0,3.4,4.2,-.2))):e.grupo();e.esf((x,y,z),(w,h,1.9),'ho3',0,rz(a));e.grupo();e.esf((x-S(a)*h,y+C(a)*h*.95,z),(1.3,1.7,1.3),'roj' if i%2 else 'ros')
@pr('pita',36,28,18,22)
def _(e):
    for i in range(12):an=i*2*PI/12+.2;d=V(C(an),0,S(an));L_=11-(i%2)*3;h=9+(i%3)*3;e.grupo();e.cap((0,1.4,0),d*L_*.55+V(0,h*.75,0),2.,1.6,'mus',.4);e.cap(d*L_*.55+V(0,h*.75,0),d*L_+V(0,h,0),1.6,.2,'mus',.4)
@pr('macetero',20,36,10,31,0)
def _(e):e.grupo();e.cil((0,4,0),3.6,4.8,4.,'pie',0,None,.5);e.grupo();e.toro((0,8,0),4.6,.9,'pie');e.grupo();e.cap((0,8,0),(0,15,0),1.,.9,'tco');copa(e,(0,20,0),6.6,6.6,6.6,'ho2',14,3,'ho1')
def farola(e,n):
    e.grupo();e.cil((0,2.2,0),3.2,2.2,2.2,'hie',0,None,.4);e.grupo();e.cap((0,4,0),(0,34,0),1.35,1.05,'hie');[(e.grupo(),e.toro((0,y,0),1.5,.75,'hie')) for y in(7,14,31)]
    L_=[(0,41)] if n==1 else([(-8,36),(8,36)] if n==2 else[(-8,34),(8,34),(0,43)])
    for x,y in L_:
        if x:e.grupo();e.cap((0,31,0),(x*.6,y-5.5,0),.8,.8,'hie',.3);e.cap((x*.6,y-5.5,0),(x,y-3.6,0),.8,.8,'hie',.3)
        else:e.grupo();e.cap((0,34,0),(0,y-3,0),1.,.9,'hie')
        e.grupo();e.cil((x,y-3.2,0),1.4,2.1,.7,'hie');e.grupo();e.cil((x,y,0),2.1,3.1,2.7,'glo',0,None,.4);e.grupo();e.cil((x,y+3.8,0),3.9,1.,1.3,'hie',0,None,.2);e.grupo();e.esf((x,y+5.8,0),.9,'hie')
@pr('farola1',18,54,9,49)
def _(e):farola(e,1)
@pr('farola2',32,50,16,45)
def _(e):farola(e,2)
@pr('farola3',32,56,16,51)
def _(e):farola(e,3)
@pr('farolav',40,66,8,61)
def _(e):e.grupo();e.cil((0,2,0),2.6,2.,2.,'gri',0,None,.4);e.grupo();e.cap((0,3,0),(0,50,0),1.4,1.,'gri',.6);e.cap((0,50,0),(8,56,0),1.,.9,'gri',1.);e.cap((8,56,0),(20,57,0),.9,.8,'gri',1.);e.grupo();e.caja((21,56.6,0),(5,1.1,2.2),'gri',.6);e.grupo();e.caja((21,55.4,0),(4,.6,1.6),'glo',.2)
@pr('semaforo',20,50,10,45)
def _(e):e.grupo();e.cap((0,0,0),(0,28,0),1.3,1.1,'osc');e.grupo();e.caja((0,34,0),(3.6,7.4,2.6),'osc',.8);[(e.grupo(),e.esf((0,y,2.6),(1.9,1.9,.8),m)) for y,m in((38.6,'roj'),(34,'neg'),(29.4,'neg'))]
@pr('banco',36,24,18,19)
def _(e):
    for x in(-10,10):e.grupo();e.cap((x,0,2.6),(x,6,2.6),.9,.9,'hie');e.cap((x,0,-2.6),(x,14,-3.8),.9,.9,'hie',.4);e.grupo();e.cap((x,8.6,-3),(x,8.6,3),.8,.8,'hie')
    for z in(-1.8,.2,2.2):e.grupo();e.caja((0,6.2,z),(12.4,.6,.8),'mad',.2)
    for y in(9.,11.4,13.8):e.grupo();e.caja((0,y,-3.4-(y-9)*.12),(12.4,.9,.6),'mad',.2)
@pr('papelera',14,20,7,16)
def _(e):e.grupo();e.cil((0,5.4,0),2.9,3.5,5.,'ver',0,None,.4);e.grupo();e.toro((0,10.6,0),3.2,.8,'hie');e.grupo();e.esf((0,10.4,0),(2.6,.5,2.6),'neg')
@pr('bolardo',10,16,5,12)
def _(e):e.grupo();e.cil((0,4,0),1.7,1.5,4.,'hie',0,None,.3);e.grupo();e.esf((0,8.6,0),1.9,'hie')
@pr('senal',18,40,9,36)
def _(e):e.grupo();e.cap((0,0,0),(0,24,0),.9,.9,'gri');e.grupo();e.cil((0,28,.4),5.4,5.4,.6,'roj',0,rx(PI/2),.2);e.grupo();e.caja((0,28,1.2),(3.6,1.1,.4),'bla',.1)
@pr('parada',56,52,28,46,0,(3,1))
def _(e):
    for x in(-22,22):e.grupo();e.cap((x,0,-5),(x,32,-5),1.1,1.1,'gri');e.grupo();e.cap((x,31.6,-5),(x,30.6,6),1.,.9,'gri')
    e.grupo();e.caja((0,18,-5.4),(21,11,.4),'vid',.2);e.grupo();e.caja((0,33,0),(25,1.1,8.6),'azu',.6);e.grupo();e.caja((0,35.4,8),(12,2.6,.6),'bla',.3);e.grupo();e.caja((0,6.4,-2),(16,.8,2.6),'mad',.3);[(e.grupo(),e.cap((x,0,-2),(x,6,-2),.8,.8,'gri')) for x in(-12,12)];e.grupo();e.caja((-16,17,-4.6),(4,7,.4),'bla',.2);e.grupo();e.caja((-16,19,-4.1),(3,3.4,.3),'nar',.1);[(e.grupo(),e.caja((x,35.6,8.8),(1.1,1.2,.2),'azu',.1)) for x in(-6,-2,2,6)]
@pr('quiosco_p',48,56,24,49,0,(2,2))
def _(e):
    e.grupo();e.cil((0,14,0),13,13,13,'ver',0,None,.6);e.grupo();e.caja((0,16,12.6),(9.5,6,1.4),'neg',.3);e.grupo();e.caja((0,10,14.5),(11,.8,3.4),'mad',.3);g=rg(2)
    for i in range(11):e.grupo();e.caja((-9+i*1.8,12.2,14+(i%2)),(1.1,1.6,.3),('roj','ama','azu','bla','ros')[int(g.integers(5))],.1,0,rx(-.4))
    e.grupo();e.cil((0,29,0),17,3,4.,'roj',0,None,.6);[(e.grupo(),e.cap((C(a)*3,33,S(a)*3),(C(a)*16.8,25.4,S(a)*16.8),.7,.8,'cre')) for a in np.arange(0,2*PI,PI/5)];e.grupo();e.esf((0,35,0),1.8,'oro')
def terraza(e,m,m2='bla'):
    e.grupo();e.cap((0,0,0),(0,32,0),.8,.8,'bla')
    for i in range(8):a=i*PI/4+PI/8;p=V(C(a)*16,27.4,S(a)*15);q=V(C(a+PI/4)*16,27.4,S(a+PI/4)*15);e.grupo();[e.cap((0,34,0),p+(q-p)*t,1.,1.5,m if i%2 else m2,1.6) for t in(.2,.5,.8)]
    e.grupo();e.cil((0,10,2),7,7,.7,'bla',0,None,.3);e.grupo();e.cap((0,1,2),(0,10,2),.9,.9,'gri')
    for x in(-13,13):e.grupo();e.caja((x,6,3),(3.2,.6,3.2),'mad',.3);e.grupo();e.caja((x+np.sign(x)*3,10,3),(.5,4.4,3.),'mad',.3);[(e.grupo(),e.cap((x+a,0,3+b_),(x+a,6,3+b_),.5,.5,'mad')) for a in(-2.6,2.6) for b_ in(-2.6,2.6)]
    e.grupo();e.cil((-2.4,12,3.4),1.1,1.2,1.4,'oro',0,None,.2);e.grupo();e.cil((2.6,11.6,1.6),1.3,1.3,.9,'roj',0,None,.2)
for i_,m_ in enumerate(('roj','azu','ama')):
    pr('terraza%d'%i_,44,50,22,42,0,(2,1))(lambda e,m_=m_:terraza(e,m_))
def puesto(e,m,g_):
    for x in(-15,15):
        for z in(-7,7):e.grupo();e.cap((x,0,z),(x,26 if z<0 else 23,z),.9,.9,'mad')
    n=8
    for i in range(n):x=-15.8+31.6*(i+.5)/n;e.grupo();e.caja((x,26,0),(2.05,.8,10),m if i%2 else 'bla',.3,0,rx(.2));e.grupo();e.esf((x,23.4,9.8),(2.,1.8,.7),m if i%2 else 'bla')
    e.grupo();e.caja((0,5,2),(15,4.6,5.6),'mad',.4);g=rg(g_)
    for i in range(4):
        x=-11.2+i*7.5;e.grupo();e.caja((x,10,3),(3.4,1.,4.6),'mad',.3,0,rx(.25));mm=('nrj','roj','ho3','ama','mor','ros')[int(g.integers(6))]
        for k in range(12):e.grupo();e.esf((x-2.2+(k%4)*1.5,11.6-(k//4)*.7,.6+(k//4)*2.2),1.05,mm)
for i_,m_ in enumerate(('roj','ver','tur','nar')):
    pr('puesto%d'%i_,44,50,22,40,0,(2,1))(lambda e,m_=m_,i_=i_:puesto(e,m_,i_+3))
@pr('cajas',30,28,15,23)
def _(e):
    for x,y,z,s_ in((-5,3.4,0,3.4),(4,3.4,1,3.4),(-1,10,0,3.2)):
        e.grupo();e.caja((x,y,z),(4.2,s_,3.8),'mad',.3);[(e.grupo(),e.caja((x,y+d,z+3.8),(4.2,.5,.3),'mad',.1)) for d in(-2.4,0,2.4)]
@pr('contenedor_b',40,34,20,28,0,(2,1))
def _(e):e.grupo();e.caja((0,9,0),(13,7.4,7),'ver',1.);e.grupo();e.caja((0,17,-.4),(13.6,1.4,7.6),'osc',.8,0,rx(.08));[(e.grupo(),e.caja((x,9,7),(.7,6,.4),'ver',.2)) for x in(-8,0,8)];[(e.grupo(),e.esf((x,1.4,z),1.4,'neg')) for x in(-10,10) for z in(-5,5)]
def coche(e,m,t='uti',taxi=0):
    # a lo largo de z (de frente); se gira para las otras vistas
    L_,W_=(24,9.4) if t=='uti' else(27,10.2);al=(8.4,15.4) if t=='uti' else(9,21)
    for x in(-W_+.4,W_-.4):
        for z in(-L_*.60,L_*.62):e.grupo();e.cil((x,3.6,z),3.7,3.7,1.3,'neg',0,rz(PI/2),.5);e.grupo();e.cil((x*1.08,3.6,z),2.,2.,1.2,'gri',0,rz(PI/2),.2)
    e.grupo();e.caja((0,6.4,0),(W_,3.6,L_),m,2.6);e.caja((0,8.6,-1),(W_*.97,2.6,L_*.93),m,2.4,1.6);e.grupo()
    if t=='uti':e.caja((0,12.6,-3),(W_*.82,4.,L_*.52),'vid',2.6);e.grupo();e.caja((0,16.,-3.6),(W_*.74,1.2,L_*.40),m,1.1);[(e.grupo(),e.cap((sx*W_*.80,10,z0),(sx*W_*.72,15.6,z1),.7,.7,m)) for sx in(1,-1) for z0,z1 in((9.4,5.6),(-15.4,-12.4),(-3,-3))]
    else:e.caja((0,15,-4),(W_*.94,6.4,L_*.80),m,2.);e.grupo();e.caja((0,16,13.6),(W_*.84,3.6,4.),'vid',1.6);[(e.grupo(),e.caja((sx*W_*.90,16.4,9),(.7,3.,4.4),'vid',.4)) for sx in(1,-1)]
    for sx in(1,-1):e.grupo();e.esf((sx*W_*.68,7.6,L_-.6),(1.9,1.4,1.),'luz');e.grupo();e.esf((sx*W_*.70,8.,-L_+.4),(1.8,1.2,.9),'roj')
    e.grupo();e.caja((0,4.4,L_),(W_*.5,.9,.6),'osc',.3);e.grupo();e.caja((0,4.6,-L_),(3.6,1.1,.5),'bla',.1)
    if taxi:e.grupo();e.caja((0,18.4,-3.6),(3.4,1.2,1.6),'ver',.4)
COL=('roj','bla','azu','gri','ama','tur','osc')
for i_,m_ in enumerate(COL):
    for v_,yw in(('f',0),('l',PI/2),('t',PI)):pr('coche%d%s'%(i_,v_),*((30,44,15,32) if v_!='l' else(60,34,30,26)),0,(1,3) if v_!='l' else(3,1))(lambda e,m_=m_,yw=yw,i_=i_:(e.pon(ry(yw)),coche(e,m_,taxi=i_==1)))
for i_,m_ in enumerate(('bla','nar')):
    for v_,yw in(('f',0),('l',PI/2),('t',PI)):pr('furgo%d%s'%(i_,v_),*((34,54,17,40) if v_!='l' else(66,42,33,33)),0,(1,3) if v_!='l' else(3,1))(lambda e,m_=m_,yw=yw:(e.pon(ry(yw)),coche(e,m_,'fur')))
def bus(e):
    for x in(-11,11):
        for z in(-24,22):e.grupo();e.cil((x,4.2,z),4.4,4.4,1.4,'neg',0,rz(PI/2),.5)
    e.grupo();e.caja((0,17,0),(12,14,38),'azu',2.);e.grupo();e.caja((0,10,0),(12.2,3,38.2),'bla',1.6);[(e.grupo(),e.caja((s_*12,21,z),(.6,5,5.2),'vid',.4)) for s_ in(1,-1) for z in(-28,-16,-4,8,20)];e.grupo();e.caja((0,20,38),(10,6.4,.7),'vid',.6);e.grupo();e.caja((0,28.6,38.2),(8,1.6,.6),'osc',.2);e.grupo();e.caja((0,28.6,38.8),(6,.8,.3),'luz',.1);[(e.grupo(),e.esf((s_*8.6,8,38),(1.8,1.6,.8),'luz')) for s_ in(1,-1)];e.grupo();e.caja((0,31.6,-6),(7,1.,14),'gri',.5)
for v_,yw in(('f',0),('l',PI/2),('t',PI)):pr('bus'+v_,*((38,84,19,62) if v_!='l' else(88,56,44,46)),0,(1,1))(lambda e,yw=yw:(e.pon(ry(yw)),bus(e)))
@pr('moto',34,28,17,23)
def _(e):e.pon(ry(PI/2-.25));[(e.grupo(),e.cil((0,3.4,z),3.5,3.5,1.,'neg',0,rz(PI/2),.4)) for z in(-8,9)];e.grupo();e.caja((0,6,-3),(2.4,2.6,6),'roj',1.4);e.cap((0,4,-1),(0,4,6),1.6,1.6,'roj',1.);e.cap((0,4,6),(0,13,5),1.8,1.5,'roj',1.);e.grupo();e.caja((0,9.4,-4),(2.,1.,5),'osc',.6);e.grupo();e.cap((-4.6,15,4),(4.6,15,4),.7,.7,'osc');e.grupo();e.esf((0,13,6.6),1.5,'luz')
@pr('patinete_p',32,30,16,25)
def _(e):e.pon(ry(PI/2-.3));[(e.grupo(),e.cil((0,2,z),2.1,2.1,.7,'neg',0,rz(PI/2),.3)) for z in(-9,9)];e.grupo();e.caja((0,3,-1),(1.8,.6,8),'tur',.3);e.grupo();e.cap((0,2.6,8.6),(0,20,5.6),.9,.8,'osc');e.grupo();e.cap((-4,20.4,5.4),(4,20.4,5.4),.7,.7,'osc');e.grupo();e.esf((0,16,7.4),1.,'luz')
def barca(e,m):
    e.grupo();[e.esf((x,2.4,0),(w,3.4,h),m,2.) for x,w,h in((-9,8,5.6),(0,9,6.6),(9,9,5.2),(15,5,3))];e.grupo();[e.esf((x,4.8,0),(w,1.6,h),'cre',1.) for x,w,h in((-9,7,4.4),(0,8,5.2),(9,7,3.8))];[(e.grupo(),e.caja((x,5.6,0),(1.,.6,4.8),'mad',.2)) for x in(-7,1,8)]
for i_,m_ in enumerate(('azu','roj','ver')):pr('barca%d'%i_,50,24,24,17)(lambda e,m_=m_:barca(e,m_))
@pr('pesquero',84,72,40,58,0,(5,2))
def _(e):
    e.grupo();[e.esf((x,3.6,0),(w,6.4,h),'azu',3.) for x,w,h in((-18,13,9),(0,16,10.6),(17,14,8.4),(28,8,4.6))];e.grupo();e.caja((0,9,0),(28,1.,8.4),'bla',.8);e.grupo();e.caja((-1,9.8,0),(25,.6,7.2),'mad',.4);e.grupo();e.caja((-13,17,0),(8,7,6),'bla',.8);e.grupo();e.caja((-13,24.6,0),(9,1.1,7),'roj',.5);[(e.grupo(),e.caja((x,18.6,6),(2.2,2.4,.4),'vid',.2)) for x in(-17,-11)];e.grupo();e.cap((6,9,0),(6,44,0),1.1,.8,'mad');e.grupo();e.cap((6,16,0),(22,32,0),.8,.7,'mad');[(e.grupo(),e.cap(p,q,.35,.35,'osc')) for p,q in(((6,43,0),(27,11,0)),((6,43,0),(-20,26,0)),((22,32,0),(6,40,0)))];e.grupo();[e.esf((x,11.6,1),(3.,1.8,3.),'nar',1.) for x in(12,16,19)]
@pr('velero',60,86,28,74,0,(2,1))
def _(e):
    e.grupo();[e.esf((x,3,0),(w,4.4,h),'bla',2.) for x,w,h in((-8,10,6),(3,12,6.4),(14,8,4.))];e.grupo();e.caja((0,6.8,0),(14,.6,4.6),'mad',.4);e.grupo();e.cap((0,6,0),(0,66,0),1.,.7,'gri');e.grupo()
    for i in range(12):y=10+i*4.4;w=(66-y)*.36;e.cap((-1.6,y,0),(-1.6-w,y+.2,.8*S(i*.4)),2.4,2.2,'bla',1.)
    e.grupo()
    for i in range(10):y=10+i*4.6;w=(58-y)*.30;e.cap((2.4,y,0),(2.4+w,y-1.,.8),2.3,1.8,'tur',1.)
@pr('contm0',68,44,34,32,0,(4,2))
def _(e):contm(e,('roj','azu'))
@pr('contm1',68,44,34,32,0,(4,2))
def _(e):contm(e,('nar','ver'))
def contm(e,M_):
    for k,m in enumerate(M_[:1]+M_[1:]):
        y=7+k*13.4;e.grupo();e.caja((0,y,0),(28-k*0,6.5,11),m,.4);[(e.grupo(),e.caja((x,y,11.1),(.7,5.6,.4),m,.1)) for x in range(-25,26,5)];e.grupo();e.caja((0,y+6.4,11),(28.2,.6,.5),m,.1)
@pr('grua',96,128,34,118,0,(3,2))
def _(e):
    for x in(-10,10):
        for z in(-7,7):e.grupo();e.cap((x,0,z),(x*.75,46,z*.75),1.8,1.6,'ama')
    for y in(14,30):e.grupo();[e.cap((-9.4,y,z),(9.4,y,z),1.,1.,'ama') for z in(-6.6,6.6)]
    for s_ in(1,-1):e.grupo();e.cap((-9.6*s_,15,6.6),(8.8*s_,30,6.2),.7,.7,'ama')
    e.grupo();e.caja((0,52,0),(11,6.4,8),'ama',.8);e.grupo();e.caja((5,53,8),(4.6,3.6,.6),'vid',.3);e.grupo();e.cap((2,56,0),(52,98,0),2.2,1.2,'ama');e.grupo();e.cap((0,60,0),(16,92,0),.7,.7,'osc');e.cap((16,92,0),(52,98,0),.5,.5,'osc');e.grupo();e.cap((50,97,0),(50,58,0),.45,.45,'osc');e.grupo();e.caja((50,55,0),(2.6,2.6,2.6),'osc',.4);e.grupo();e.caja((-12,52,0),(4,4.6,6),'gri',.6)
def sombrilla(e,m,t):
    e.grupo();e.caja((9,.4,4),(4.6,.4,9.6),t,.2);e.grupo();e.caja((9,.7,4),(1.4,.4,9.6),'bla',.1);e.grupo();e.cap((0,0,0),(-2,24,0),.8,.8,'mad')
    for i in range(8):a=i*PI/4;p=V(-2+C(a)*13,19.4,S(a)*12.6);q=V(-2+C(a+PI/4)*13,19.4,S(a+PI/4)*12.6);e.grupo();[e.cap((-2,25.6,0),p+(q-p)*u,.9,1.4,m if i%2 else 'bla',1.4) for u in(.25,.75)]
for i_,(m_,t_) in enumerate((('roj','azu'),('azu','ama'),('nar','ros'),('ver','tur'))):pr('sombrilla%d'%i_,40,40,18,30)(lambda e,m_=m_,t_=t_:sombrilla(e,m_,t_))
@pr('hamaca',34,18,17,13)
def _(e):e.grupo();e.caja((2,4,0),(9,.7,4.4),'bla',.4);e.grupo();e.caja((-9,6.6,0),(4.6,.7,4.4),'bla',.4,0,rz(-.6));[(e.grupo(),e.cap((x,0,z),(x,4,z),.6,.6,'gri')) for x in(-6,9) for z in(-3.6,3.6)]
@pr('socorrista',40,64,20,56,0,(2,1))
def _(e):
    for x in(-8,8):
        for z in(-6,6):e.grupo();e.cap((x*1.2,0,z*1.2),(x,26,z),1.,1.,'mad')
    e.grupo();e.caja((0,27,0),(11,1.,8.6),'mad',.3);e.grupo();e.caja((0,34,-3),(9,6.4,5),'bla',.6);e.grupo();e.caja((0,42,-1),(11.6,1.2,9),'roj',.5);e.grupo();e.caja((0,34,2.2),(4,3.4,.4),'vid',.2);[(e.grupo(),e.cap((-3,y,8.4+(26-y)*.12),(3,y,8.4+(26-y)*.12),.6,.6,'mad')) for y in(4,10,16,22)]
@pr('roca0',30,24,15,18)
def _(e):e.grupo();e.esf((-3,4,0),(8,6.4,6),'pid',1.,rz(.3));e.esf((5,3,2),(6,4.4,5),'pid',1.,rz(-.4))
@pr('roca1',44,36,22,28,0,(2,1))
def _(e):e.grupo();e.caja((-4,8,0),(10,8,7),'pid',3.,0,rz(.3)@ry(.5));e.grupo();e.caja((8,5,3),(7,5.6,6),'pid',2.6,0,rz(-.3)@ry(.9));e.grupo();e.esf((-10,2.6,6),(4,3,4),'pid')
@pr('canon_p',44,28,22,22,0,(2,1))
def _(e):e.grupo();e.caja((-3,4,0),(10,1.6,5),'mad',.6);e.grupo();e.cap((-10,8,0),(15,11,0),4.,2.7,'hie');e.grupo();e.toro((14,10.9,0),2.9,.9,'hie',0,rz(PI/2));[(e.grupo(),e.cil((x,3.2,z),3.2,3.2,1.,'mad',0,rx(PI/2),.3)) for x in(-9,5) for z in(-5.4,5.4)]
@pr('estatua',36,72,18,64,0,(2,1))
def _(e):
    e.grupo();e.caja((0,3,0),(12,3,9),'pie',.5);e.grupo();e.caja((0,14,0),(8.4,8.6,6.6),'pie',.6);e.grupo();e.caja((0,23,0),(9.6,1.2,7.6),'pie',.4);e.grupo();e.caja((0,14,6.8),(5,3.4,.3),'oro',.2);n0=len(e.L);import fichas;p=hum(e,ficha('estatua',**{**fichas.F['anselmo'],'gafas':None,'sincara':1,'ex':('capa',)}),{**reposo(0,4),'md':(-.6,-2.,5.),'mi':(1.,2.,3.4)})
    for l in e.L[n0:]:l[1]=e.mat('hor2');l[5]+=24;l[21]+=24;l[24]+=24
@pr('valla',36,26,18,21)
def _(e):[(e.grupo(),e.cap((x,0,0),(x,14,0),1.,1.,'gri')) for x in(-14,14)];[(e.grupo(),e.caja((0,y,0),(16,1.9,.7),'bla',.3),[(e.grupo(),e.caja((x,y,.5),(2.4,1.9,.4),'roj',.2)) for x in(-12,-3,6,15)]) for y in(6,12)];e.grupo();e.esf((-14,16,0),1.8,'nar')
@pr('fuente_p',36,34,18,27,0,(2,1))
def _(e):e.grupo();e.cil((0,3.4,0),11,12,3.4,'pie',0,None,.6);e.grupo();e.cil((0,6.6,0),10,10,.5,'agu',0,None,.2);e.grupo();e.cap((0,6,0),(0,16,0),2.,1.5,'pie');e.grupo();e.cil((0,16,0),2.4,6,1.4,'pie',0,None,.4);e.grupo();e.cil((0,17.6,0),5,5,.4,'agu',0,None,.2);[(e.grupo(),e.cap((C(a)*5.4,16.8,S(a)*5.4),(C(a)*7.,8,S(a)*7.),.6,.8,'agu')) for a in np.arange(0,2*PI,PI/3)]
@pr('puentecol',12,10,6,7)
def _(e):e.grupo();e.esf((0,1,0),1,'pie')
# ------------------------------------------------------------ monumentos (coordenadas en pixeles; base al frente)
def arco_h(e,c,r_,h,m,z,gr=2.2,her=.25,n=11): # arco de herradura con dovelas alternas
    for i in range(n):an=-her+(PI+2*her)*i/(n-1);d=V(C(an),S(an),0);e.grupo();e.caja(V(*c)+d*(r_+gr*.6),(r_*.17+.8,gr,z),m[i%2],.3,0,rz(an-PI/2))
@pr('faro',76,150,38,138,0,(3,2))
def _(e):
    e.grupo();e.cil((0,5,0),22,20,5,'pie',0,None,1.);e.grupo();e.cil((0,48,0),15.5,11.4,42,'pie',0,None,.6);[(e.grupo(),e.toro((0,y,0),15.6-(y-6)*.049,1.2,'pid')) for y in(14,34,54,74)]
    for y in(26,46,66):e.grupo();e.caja((0,y,14.6-(y-10)*.049),(1.9,3.4,1.6),'vid',.6);e.grupo();e.caja((0,y+4.4,15.-(y-10)*.049),(2.9,.8,1.2),'pid',.2)
    e.grupo();e.caja((0,9,15.6),(5,8.4,2),'pid',.6);e.grupo();e.caja((0,8,17.2),(3.6,6.8,1),'mad',.5)
    e.grupo();e.cil((0,91,0),12,16.4,2.4,'pid',0,None,.6);e.grupo();e.cil((0,94,0),16.6,16.6,1.,'pie',0,None,.4);[(e.grupo(),e.cap((C(a)*15.6,95,S(a)*15.6),(C(a)*15.6,101,S(a)*15.6),.6,.6,'hie')) for a in np.arange(0,2*PI,PI/8)];e.grupo();e.toro((0,101,0),15.6,.7,'hie');e.grupo();e.cil((0,105,0),8.4,8.4,9.6,'glo',0,None,.4);[(e.grupo(),e.cap((C(a)*8.8,95,S(a)*8.8),(C(a)*8.8,115,S(a)*8.8),.7,.7,'hie')) for a in np.arange(0,2*PI,PI/4)];e.grupo();e.esf((0,115,0),(10.6,8.4,10.6),'tej');e.grupo();e.cap((0,122,0),(0,131,0),.9,.5,'hie');e.grupo();e.esf((0,125,0),1.6,'oro')
@pr('kiosco',84,88,42,68,0,(3,2))
def _(e):
    e.grupo();e.cil((0,5,0),30,30,5,'pie',0,np.diag([1.,1.,1/.72]),.6);e.grupo();e.cil((0,10.4,0),31,31,1,'pid',0,np.diag([1.,1.,1/.72]),.3)
    for i in range(8):a=i*PI/4+PI/8;p=V(C(a)*26,0,S(a)*18.6);e.grupo();e.cap(p+V(0,11,0),p+V(0,42,0),1.3,1.1,'ver');e.grupo();e.esf(p+V(0,41,0),2.1,'oro');q=V(C(a+PI/4)*26,0,S(a+PI/4)*18.6);e.grupo();[e.cap(p+V(0,y,0),q+V(0,y,0),.7,.7,'ver') for y in((13,20) if not(PI*.3<a<PI*.62) else(44,))];[e.cap(p+(q-p)*t+V(0,13,0),p+(q-p)*t+V(0,20,0),.45,.45,'ver') for t in(.25,.5,.75)] if not(PI*.3<a<PI*.62) else 0
    e.grupo();e.cil((0,44,0),31,30,1.8,'bla',0,np.diag([1.,1.,1/.72]),.4);e.grupo();e.cil((0,51,0),31,9,6,'tej',0,np.diag([1.,1.,1/.72]),.6);[(e.grupo(),e.cap((C(a)*9,57,S(a)*6.4),(C(a)*31,46,S(a)*22.4),.8,1.,'cre')) for a in np.arange(PI/8,2*PI,PI/4)];e.grupo();e.cil((0,60,0),8,8,3.4,'ver',0,None,.4);e.grupo();e.esf((0,63,0),(9.6,6,9.),'tej');e.grupo();e.cap((0,68,0),(0,75,0),.8,.4,'oro');[(e.grupo(),e.cap((x,1.6+k*2.4,22-k*1.2+4),(x+.01,1.6+k*2.4,22-k*1.2+4),1,1,'pie')) for k in range(1) for x in(0,)];[(e.grupo(),e.caja((0,1.4+k*2.6,27-k*2.),(8,1.4,2),'pid',.2)) for k in range(4)]
@pr('fuente',92,82,46,58,0,(4,2))
def _(e):
    Z=np.diag([1.,1.,1/.66]);e.grupo();e.cil((0,3.4,0),39,40,3.6,'pie',0,Z,.8);e.grupo();e.toro((0,7.4,0),38,2.2,'pid',0,Z);e.grupo();e.cil((0,6.6,0),36,36,.7,'agu2',0,Z,.2);e.grupo();e.cil((0,11,0),7,5,7,'pie',0,None,.6);e.grupo();e.cil((0,21,0),7,19,3,'pie',0,np.diag([1.,1.,1/.8]),.8);e.grupo();e.cil((0,24,0),17,17,.7,'agu2',0,np.diag([1.,1.,1/.8]),.2);e.grupo();e.cap((0,24,0),(0,40,0),3.2,2.,'pie');e.grupo();e.cil((0,40,0),3,9.6,2.2,'pie',0,None,.5)
    for a in np.arange(0,2*PI,PI/5):p=V(C(a)*17.6,24,S(a)*14);q=V(C(a)*25,8,S(a)*17.6);m=(p+q)/2+V(C(a)*2.4,4,S(a)*1.8);e.grupo();e.cap(p,m,.9,1.1,'agu',.4);e.cap(m,q,1.1,1.4,'agu',.4);e.grupo();e.esf(q,(2.6,1.,2.),'agu')
    e.grupo();e.cap((0,42,0),(0,54,0),1.5,1.1,'agu',.5);[e.cap((0,54,0),(C(a)*6,48,S(a)*5),1.1,.8,'agu',.8) for a in np.arange(0,2*PI,PI/3)]
@pr('santiago',84,96,42,84,0,(4,2))
def _(e):
    for s_ in(1,-1):
        e.grupo();e.cil((s_*26,32,0),11.5,10.4,32,'pie',0,np.diag([1.,1.,1/.8]),.6);e.grupo();e.cil((s_*26,65,0),12.4,12.4,2,'pid',0,np.diag([1.,1.,1/.8]),.4);[(e.grupo(),e.caja((s_*26+C(a)*10.4,70,S(a)*8.4),(2.6,3.4,2.2),'pie',.4)) for a in np.arange(.3,2*PI,PI/3)];[(e.grupo(),e.caja((s_*26,y,9.),(1.,3.4,.9),'neg',.3)) for y in(22,44)];[(e.grupo(),e.toro((s_*26,y,0),11.6-(y*.017),.8,'pid',0,np.diag([1.,1.,1/.8]))) for y in(8,30,54)]
    e.grupo();e.caja((0,48,-1),(17,14,6.4),'pie',.5);[(e.grupo(),e.caja((x,66,-1),(2.6,3.2,5),'pie',.4)) for x in(-13,-4.4,4.4,13)];arco_h(e,(0,26,5.6),11,0,('pid','pie'),1.6,2.4,.1);[(e.grupo(),e.caja((s_*13.4,12,5),(2.6,13,2.2),'pid',.4)) for s_ in(1,-1)];e.grupo();e.caja((0,50,6),(7,7.4,1),'pid',.6);e.grupo();e.caja((0,51,7),(4.6,4.6,.8),'roj',.8);e.grupo();e.caja((0,51,7.8),(1.,4,.4),'oro',.2);e.caja((0,52,7.8),(3.6,1.,.4),'oro',.2)
@pr('marina',84,88,42,76,0,(4,2))
def _(e):
    [(e.grupo(),e.caja((k*25,30,0),(11,30,8),'cre',.8)) for k in(1,-1)];e.grupo();e.caja((0,49,0),(36,11,8),'cre',.8);e.grupo();e.caja((0,61,0),(38,2,9.6),'pie',.5);arco_h(e,(0,24,8.6),13,0,('pie','pid'),1.4,2.6,.05);[(e.grupo(),e.caja((s_*15.4,12,8.6),(2.8,12.6,1.6),'pie',.4)) for s_ in(1,-1)];[(e.grupo(),e.caja((s_*28,30,8.4),(3.4,28,1.4),'pie',.5)) for s_ in(1,-1)];[(e.grupo(),e.caja((x,66,0),(3.4,3.6,6),'cre',.5)) for x in(-31,-19,-7,7,19,31)];e.grupo();e.caja((0,50,8.4),(9,5.4,1),'pid',.5);e.grupo();e.esf((0,50,9.4),(4.4,4.4,1.),'azu');e.grupo();e.cap((0,46.6,10.2),(0,53.4,10.2),.6,.6,'oro');e.cap((-2.6,51.6,10.2),(2.6,51.6,10.2),.6,.6,'oro')
def portal(e,m1,m2,fondo='neg',alto=30,anc=11.4):
    e.grupo();e.caja((0,alto*.62,-1),(17,alto*.62+3,5),m1,.8);e.grupo();e.caja((0,alto*.42,4.4),(anc,alto*.42,1),fondo,.3);e.grupo();e.cil((0,alto*.84,4.4),anc,anc,1.,fondo,0,rx(PI/2),.2);arco_h(e,(0,alto*.80,5.4),anc,0,(m1,m2),1.6,2.4,.12);[(e.grupo(),e.caja((s_*(anc+2.),alto*.36,5.2),(2.2,alto*.36,1.8),m2,.4)) for s_ in(1,-1)];e.grupo();e.caja((0,alto*1.24+4,0),(19,1.8,6.6),m2,.5);[(e.grupo(),e.caja((0,.8+k*1.4,9.6-k*2),(anc+2-k,1.,1.6),m2,.2)) for k in range(2)]
@pr('d1',56,66,28,54,0,(2,2))
def _(e):portal(e,'pie','azu');e.grupo();e.esf((0,46,3),(7,5,3),'pie',.5);e.grupo();[e.cap((0,44,6),(x,38,7),1.4,.8,'agu',.6) for x in(-3,0,3)]
@pr('d2',72,80,36,68,0,(2,2))
def _(e):
    portal(e,'mus','tco','neg',28,10.6);g=rg(3)
    for s_ in(1,-1):
        p=V(s_*20,0,4);e.grupo()
        for i in range(8):q=V(s_*(20-i*1.2+3*S(i)),(i+1)*5.6,3-i*.3);e.cap(p,q,3.6-.24*i,3.4-.24*i,'tco',1.);p=q
        e.grupo();e.cap((s_*16,1,8),(s_*27,.6,10),2.4,.9,'tco',.6)
    copa(e,(0,50,0),28,12,13,'ho2',26,8,'ho1')
@pr('d3',68,60,34,48,0,(2,2))
def _(e):
    g=rg(5);e.grupo()
    for i in range(16):a=PI*(i+.5)/16;e.esf((C(a)*20+g.uniform(-2,2),S(a)*26+4,-2),(g.uniform(7,9.6),g.uniform(6,8.4),8),'pid',1.6)
    e.grupo();e.esf((0,10,5),(12.4,17,3.4),'neg');[(e.grupo(),e.esf((s_*15,4,8),(5.6,5,4),'pid')) for s_ in(1,-1)];[(e.grupo(),e.esf((x,z_,7.6),(1.6,1.4,.8),'mag')) for x,z_ in((-15,20),(16,24),(-9,32))]
@pr('d4',176,130,88,106,0,(9,4))
def _(e): # el vapor
    e.grupo();[e.esf((x,10,0),(w,19,h),'osc',6.) for x,w,h in((-50,24,17),(-24,30,21),(6,32,22),(36,30,18),(60,20,9))];e.grupo();[e.esf((x,1.4,0),(w,8,h),'roj',5.) for x,w,h in((-50,23,17.6),(-24,29,21.6),(6,31,22.6),(36,29,18.6),(58,19,9.6))];e.grupo();e.caja((0,27,0),(62,1.6,16),'bla',1.4);e.grupo();e.caja((-2,28.4,0),(56,.7,14),'mad',.4);e.grupo();e.caja((-8,36,0),(32,8,11),'bla',.8);e.grupo();e.caja((-8,45,0),(34,1.2,13),'cre',.4);e.grupo();e.caja((-2,51,0),(16,5.6,8.6),'bla',.7);e.grupo();e.caja((-2,57.4,0),(18,1.1,10),'cre',.4);[(e.grupo(),e.cil((x,37,11.2),2.4,2.4,.6,'vid',0,rx(PI/2),.2)) for x in range(-34,24,8)];[(e.grupo(),e.caja((x,51.6,8.8),(2.4,2.4,.4),'vid',.2)) for x in(-12,-4,4,10)]
    for x in(-24,4):e.grupo();e.cil((x,68,0),6.4,6.,14,'tej',0,rz(.08),.4);e.grupo();e.cil((x-.9,79,0),6.4,6.4,3.4,'neg',0,rz(.08),.3);e.grupo();e.cil((x-.3,72,0),6.6,6.6,1.6,'bla',0,rz(.08),.2)
    for x,h in((46,86),(-52,78)):e.grupo();e.cap((x,28,0),(x,h,0),1.5,.9,'mad');e.grupo();e.cap((x-8,h-14,0),(x+8,h-14,0),.8,.8,'mad')
    [(e.grupo(),e.cap(p,q,.4,.4,'osc')) for p,q in(((46,84,0),(74,28,0)),((46,84,0),(4,82,0)),((-52,76,0),(-24,82,0)),((-52,76,0),(-70,28,0)))];e.grupo();e.caja((-1,9,21.4),(12,11,2.4),'mad',.5);e.grupo();e.caja((-1,8,23.4),(8,9.6,1.),'neg',.4);e.grupo();e.caja((-1,-1,28),(8,.8,7),'mad',.3,0,rx(.16))
@pr('d5',60,66,30,54,0,(2,2))
def _(e):
    portal(e,'pid','pie');[(e.grupo(),e.caja((s_*13.6,13,8),(1.8,13,1.8),'mad',.3)) for s_ in(1,-1)];e.grupo();e.caja((0,27,8),(16.4,2.,2.),'mad',.3);e.grupo();e.cap((-13,20,8.4),(-7,26,8.4),1.2,1.2,'mad');e.cap((13,20,8.4),(7,26,8.4),1.2,1.2,'mad');[(e.grupo(),e.caja((x,46,0),(3.,3.6,5),'pid',.5)) for x in(-15,-5,5,15)];e.grupo();e.esf((9,20,10),(1.8,2.6,1.8),'luz')
@pr('d6',60,64,30,52,0,(2,2))
def _(e):portal(e,'tur','bla');[(e.grupo(),e.esf((x,47,3),(3.6,4.4,3),'tur')) for x in(-12,0,12)];g=rg(4);[(e.grupo(),e.cap((x,40,7),(x+g.uniform(-1,1),40-g.uniform(5,14),8),.9,.5,'mus',.3)) for x in(-15,-11,-5,2,7,13,16)]
@pr('d7',60,74,30,62,0,(2,2))
def _(e):portal(e,'mor','oro','vid',32,11);[(e.grupo(),e.caja((C(a)*17,42+S(a)*15,1),(1.9,4.2,.7),'vid',.3,0,rz(a-PI/2))) for a in np.arange(.25,PI,.44)];e.grupo();e.esf((0,44,3),(4,4,2),'mag')
@pr('d8',76,96,38,84,0,(2,2))
def _(e):
    portal(e,'osc','mag','mag',40,14)
    for s_ in(1,-1):e.grupo();e.caja((s_*24,22,0),(4,22,4),'osc',.6);e.grupo();e.cil((s_*24,47,0),5,1,5,'mor',0,None,.4);[(e.grupo(),e.caja((s_*24,y,4.2),(1.6,2.6,.4),'mag',.2)) for y in(12,24,36)]
    for i in range(5):a=PI*(i+.5)/5;e.grupo();e.esf((C(a)*22,42+S(a)*22,4),2.4,('roj','azu','ver','ama','mag')[i]);e.grupo();e.toro((C(a)*22,42+S(a)*22,4),3.,.8,'oro',0,rx(PI/2))
@pr('s1',68,60,34,48,0,(2,2))
def _(e):
    g=rg(8);e.grupo()
    for i in range(16):a=PI*(i+.5)/16;e.esf((C(a)*20+g.uniform(-2,2),S(a)*24+4,-2),(g.uniform(7,9.6),g.uniform(6,8.4),8),'pie',1.6)
    e.grupo();e.esf((0,9,5),(12.4,16,3.4),'neg');[(e.grupo(),e.esf((x,z_,8),(2.4,1.4,1.4),'mus')) for x,z_ in((-15,14),(15,18),(-6,28),(8,29))]
@pr('s2',68,72,34,60,0,(2,2))
def _(e):portal(e,'tej','pie');[(e.grupo(),e.cil((s_*23,22,0),7.4,6.6,22,'tej',0,None,.5)) for s_ in(1,-1)];[(e.grupo(),e.cil((s_*23,46,0),8,8,2,'pie',0,None,.4)) for s_ in(1,-1)];[(e.grupo(),e.caja((s_*23+C(a)*6.4,50,S(a)*6),(1.8,2.6,1.8),'tej',.3)) for s_ in(1,-1) for a in np.arange(0,2*PI,PI/3)]
@pr('carrillo',64,66,32,54,0,(3,2))
def _(e):
    e.grupo();e.caja((0,12,0),(22,11.4,9),'roj',.8);e.grupo();e.caja((0,12,9.2),(20,3.4,.6),'cre',.3);[(e.grupo(),e.cil((x,3.8,9),4.4,4.4,1.2,'mad',0,rx(PI/2),.3)) for x in(-14,14)];e.grupo();e.caja((0,30,-6),(21,7,1),'ama',.4);e.grupo();e.caja((0,24.4,4),(23,.9,7),'mad',.3);n=9
    for i in range(n):x=-24+48*(i+.5)/n;e.grupo();e.caja((x,40.6,1),(2.7,.9,12),'roj' if i%2 else 'bla',.3,0,rx(.16));e.grupo();e.esf((x,37.4,12.4),(2.6,2.2,.8),'roj' if i%2 else 'bla')
    [(e.grupo(),e.cap((x,24,z),(x,40,z),.8,.8,'mad')) for x in(-22,22) for z in(-6,9)];g=rg(3)
    for i in range(9):e.grupo();e.esf((-18+i*4.5,27.4,4+g.uniform(-2,3)),(1.8,2.,1.8),('nrj','ama','roj','ho3','ros')[i%5])
    e.grupo();e.caja((0,47,8),(17,4,1),'mad',.5);[(e.grupo(),e.caja((x,47,9.2),(1.4,1.8,.3),'cre',.1)) for x in(-12,-8,-4,0,4,8,12)]
@pr('ayto',190,150,95,134,0,(11,5))
def _(e):
    e.grupo();e.caja((0,30,-14),(62,30,26),'cre',1.);e.grupo();e.cil((0,30,6),30,30,30,'cre',0,np.diag([1.,1.,1/.55]),.6);e.grupo();e.caja((0,5,-13),(64,5,27),'pie',.6);e.grupo();e.cil((0,5,6),31.4,31.4,5,'pie',0,np.diag([1.,1.,1/.57]),.5)
    for y in(31,59):e.grupo();e.caja((0,y,-13.4),(63.6,1.3,27),'pie',.4);e.grupo();e.cil((0,y,6),31.6,31.6,1.3,'pie',0,np.diag([1.,1.,1/.57]),.4)
    e.grupo();e.caja((0,63,-13.4),(62,3,26),'cre',.4);e.grupo();e.cil((0,64,6),29,29,4,'cre',0,np.diag([1.,1.,1/.56]),.4)
    for x in(-56,-48,-40,40,48,56):
        for y in(19,45):e.grupo();e.caja((x,y,12.6),(2.6,6.4,.7),'vid',.4);e.grupo();e.caja((x,y-7.6,13),(3.6,.9,1.),'pie',.2);e.grupo();e.caja((x,y+7.4,13),(3.6,1.2,1.),'pid',.3)
    for i in range(7):
        a=PI*(i+.5)/7+0;
        for y in(19,45):p=V(C(a)*30,y,6+S(a)*16.6);R=ry(PI/2-a);e.grupo();e.caja(p,(3.,7.,1.),'vid',.6,0,R);e.grupo();e.caja(p-V(0,8.4,0),(4,1,1.6),'pie',.2,0,R)
    for i in range(8):a=PI*i/7;p=V(C(a)*30.6,0,6+S(a)*17.2);e.grupo();e.cap(p+V(0,10,0),p+V(0,58,0),1.5,1.4,'pie')
    e.grupo();e.caja((0,13,23.4),(6.4,13,1.6),'mad',1.);e.grupo();e.caja((0,27,24),(9,1.6,3),'pid',.4);e.grupo();e.caja((0,31,25),(10,.8,4),'hie',.2);[(e.grupo(),e.caja((0,1+k*1.6,33-k*2.6),(15-k*1.4,1.,2),'pie',.2)) for k in range(4)]
    for s_ in(1,-1):
        e.grupo();e.cil((s_*66,44,4),13.6,13.,44,'cre',0,None,.6);[(e.grupo(),e.toro((s_*66,y,4),13.4,1.2,'pie')) for y in(10,31,59,84)];[(e.grupo(),e.caja((s_*66+x,y,17-abs(x)*.22),(1.9,6.6,1.2),'vid',.5)) for x in(-6,0,6) for y in(20,46)];[(e.grupo(),e.caja((s_*66+x,73,17-abs(x)*.22),(2.,7,1.2),'neg',.6)) for x in(-6,0,6)];e.grupo();e.cil((s_*66,88,4),15,15,1.6,'pie',0,None,.4);e.grupo();e.cil((s_*66,93,4),10.4,10.,4,'cre',0,None,.5);e.grupo();e.esf((s_*66,97,4),(10.4,8.4,10.4),'tur');e.grupo();e.cap((s_*66,104,4),(s_*66,113,4),1.1,.5,'oro')
    e.grupo();e.caja((0,74,16),(9,8,3),'cre',.8);e.grupo();e.cil((0,74,19.4),6.4,6.4,.8,'bla',0,rx(PI/2),.2);e.grupo();e.cap((0,74,20.8),(0,79,20.8),.6,.5,'neg');e.cap((0,74,20.8),(3.4,72.4,20.8),.6,.5,'neg');e.grupo();e.cap((0,82,14),(0,100,14),.8,.6,'gri');e.grupo();[e.esf((3+i*2.6,96+S(i*.9)*.8,14),(1.7,3.,.8),('azu','bla','azu','bla')[i],.6) for i in range(4)]
@pr('toros',160,128,80,100,0,(9,6))
def _(e):
    Z=np.diag([1.,1.,1/.80]);e.grupo();e.cil((0,18,-20),71,70,18,'cre',0,Z,.8);e.grupo();e.cil((0,3,-20),72.6,72.6,3,'pie',0,Z,.5);e.grupo();e.cil((0,35,-20),73,73,1.8,'tej',0,Z,.5);e.grupo();e.cil((0,37,-20),68,68,.8,'pid',0,Z,.2)
    for i,(R_,m) in enumerate(((62,'pie'),(56,'pid'),(50,'pie'),(44,'pid'),(39,'roj'))):e.grupo();e.cil((0,37.6+i*.25,-20-0*i),R_,R_,.6,m,0,Z,.2)
    e.grupo();e.cil((0,39.2,-20),36,36,.6,'car',0,Z,.2);e.grupo();e.toro((0,39.8,-20),24,.7,'bla',0,Z);g=rg(5)
    for i in range(50):a=g.uniform(0,2*PI);R_=g.uniform(46,64);e.grupo();e.esf((C(a)*R_,39.6,-20+S(a)*R_*.8),1.4,('roj','ama','azu','bla','ver')[i%5])
    for i in range(15):
        a=PI*(i+.5)/15;p=V(C(a)*70.6,0,-20+S(a)*56.6);R=ry(PI/2-a)
        if abs(i-7)<1:continue
        e.grupo();e.caja(p+V(0,11,0),(4.,7,1.),'neg',.5,0,R);e.grupo();e.cil(p+V(0,18,0),4.,4.,1.,'neg',0,R@rx(PI/2),.2);e.grupo();[e.caja(p+V(0,18,0)+R@V(C(b_)*5.2,S(b_)*5.2,.4),(1.2,1.4,1.2),'roj' if k%2 else 'bla',.2,0,R@rz(b_-PI/2)) for k,b_ in enumerate(np.linspace(0,PI,7))];e.grupo();e.caja(p+V(0,28,.2),(2.6,2.,1.),'tur',.3,0,R)
    e.grupo();e.caja((0,22,38),(15,22,4),'cre',.7);e.grupo();e.caja((0,45,38),(16.4,1.6,5),'tej',.4);e.grupo();e.caja((0,12,42),(8.4,12,1),'neg',.4);arco_h(e,(0,23,42.6),8.6,0,('roj','bla'),1.4,2.4,.15);e.grupo();e.esf((0,38,42.4),(4,4,1),'oro');[(e.grupo(),e.cap((s_*15,44,38),(s_*15,54,38),.8,.6,'gri'),e.grupo(),[e.esf((s_*15+2+i*2,52+S(i),38),(1.5,2.2,.7),('roj','ama','roj')[i],.4) for i in range(3)]) for s_ in(1,-1)]
@pr('templo',100,132,50,118,0,(5,4))
def _(e):
    e.grupo();e.caja((0,22,-14),(26,22,18),'ama2',.8);e.grupo();e.caja((0,3,-10),(38,3,22),'pie',.5);e.grupo();e.caja((0,24,2),(14,26,6),'ama2',.6);e.grupo();[e.caja((0,50+i*2.4,2),(14.6-i*3.4,1.5,6.4),'pie',.4) for i in range(5)];e.grupo();e.caja((0,46,-15),(27.4,1.6,18),'tej',.5)
    e.grupo();e.cil((0,40,8.),6.6,6.6,1.,'pie',0,rx(PI/2),.4);e.grupo();e.cil((0,40,9.),5.2,5.2,.6,'vid',0,rx(PI/2),.2);[(e.grupo(),e.cap((0,40,9.8),(C(a)*5.2,40+S(a)*5.2,9.8),.5,.5,'pie')) for a in np.arange(0,2*PI,PI/4)]
    e.grupo();e.caja((0,12,8.),(8.4,12,2),'pie',.5);e.grupo();e.caja((0,9,10.),(5.,9,.8),'mad',.3);e.grupo();e.cil((0,18,10.),5.,5.,.8,'mad',0,rx(PI/2),.2);e.grupo();[e.caja((C(a)*7,18+S(a)*7,10.),(1.4,1.5,1.4),'pid',.3,0,rz(a)) for a in np.linspace(0,PI,9)]
    for s_ in(1,-1):
        e.grupo();e.caja((s_*26,36,2),(9.4,36,9.4),'ama2',.6);[(e.grupo(),e.caja((s_*26,y,2),(10.4,1.2,10.4),'pie',.4)) for y in(6,28,50,72)];[(e.grupo(),e.caja((s_*26+x,y,11.4),(1.9,h,.8),'vid' if y<56 else 'neg',.5),e.grupo(),e.cil((s_*26+x,y+h,11.4),1.9,1.9,.8,'vid' if y<56 else 'neg',0,rx(PI/2),.2)) for x in(-3.6,3.6) for y,h in((17,5),(39,5),(61,6))];e.grupo();[e.cil((s_*26,74+i*4.6,2),10.4-i*1.7,8.9-i*1.7,2.5,'tur',0,ry(PI/8),.3) for i in range(6)];e.grupo();e.cap((s_*26,100,2),(s_*26,111,2),.8,.7,'oro');e.cap((s_*26-3,107,2),(s_*26+3,107,2),.7,.7,'oro');[(e.grupo(),e.cil((s_*26+a*8.4,75,2+8),1.6,.3,3.4,'pie')) for a in(-1,1)]
    [(e.grupo(),e.caja((0,1+k*1.5,18-k*2.4),(12-k,1.,1.8),'pie',.2)) for k in range(3)]
@pr('mezquita',100,126,50,112,0,(5,4))
def _(e):
    e.grupo();e.caja((0,24,-12),(36,24,20),'bla',.8);e.grupo();e.caja((0,3,-11),(38,3,22),'pie',.5);e.grupo();e.caja((0,49,-12),(38,1.6,22),'pie',.4)
    for x in(-26,-13,13,26):e.grupo();e.caja((x,26,8.2),(3.4,8,.8),'vid',.4);e.grupo();e.cil((x,34,8.2),3.4,3.4,.8,'vid',0,rx(PI/2),.2);arco_h(e,(x,33.6,8.8),3.6,0,('azu','bla'),1.,1.5,.1,9);e.grupo();e.caja((x,16.6,9),(4.6,.9,1.2),'pie',.2)
    e.grupo();e.caja((0,16,10),(9,16,3),'pie',.5);e.grupo();e.caja((0,12,13),(5.4,12,.8),'mad',.4);e.grupo();e.cil((0,23,13),5.4,5.4,.8,'mad',0,rx(PI/2),.2);arco_h(e,(0,22.6,13.6),5.8,0,('azu','bla'),1.2,2.,.15)
    for i in range(13):e.grupo();e.caja((-36+i*6,53,8),(1.8,2.6,1.4),'bla',.6)
    e.grupo();e.cil((0,58,-12),15,15,8,'bla',0,None,.5);[(e.grupo(),e.caja((C(a)*14.8,58,-12+S(a)*14.8),(1.8,4.4,1.8),'vid',.6,0,ry(PI/2-a))) for a in np.arange(PI/10,PI,PI/5)];e.grupo();e.cil((0,67,-12),16.4,16.4,1.4,'pie',0,None,.4);e.grupo();e.esf((0,68,-12),(15.4,16.4,15.4),'tur');e.grupo();e.cap((0,84,-12),(0,94,-12),1.3,.5,'oro');e.grupo();e.esf((0,87,-12),2.2,'oro')
    for s_ in(1,-1):e.grupo();e.caja((s_*36,34,2),(5.4,34,5.4),'bla',.6);e.grupo();e.caja((s_*36,69,2),(6.8,1.6,6.8),'pie',.4);e.grupo();e.caja((s_*36,75,2),(3.8,5,3.8),'bla',.5);e.grupo();e.esf((s_*36,80,2),(4.4,4.8,4.4),'tur');e.grupo();e.cap((s_*36,84,2),(s_*36,90,2),.8,.4,'oro');[(e.grupo(),e.caja((s_*36,y,7.6),(1.4,4,.6),'vid',.5)) for y in(20,40,58)]
fauna.RA.update();K_.update(ama2=ramp('ecc890',7,.85),hor2=ramp('6c9484',7,1.),agu2=R('2c78a8 3c98c4 70c4dc c0f0f8'))
SP=dict(luz=2.,glo=2.,oro=1.4,bla=1.1)
RH['estatua']=RH.get('estatua',{})
def haz(n,S_=4,al=False):
    f,w,h,ox,oy,v,s_=Q[n];e=Esc();f(e);a,mk,_=pixela(e,{**K_,**RH.get('estatua',{})},w,h,ox,oy,0,.45,S_,peso=SP,ruido=RUI,dz=2.6);idx=[e.M.index(m)+1 for m in('glo','luz') if m in e.M];lum=np.isin(mk,idx) if idx else None;a=otra(a) if al else a;(a.__setitem__((lum&(a[...,3]>0),3),250) if idx else 0);return a,e
def sombra_de(e): # discos (x,z,alto,radio) en px de suelo
    o=[]
    for l in e.L:
        if l[0]==1:
            for k in(20,23):o.append((l[k],l[k+2],l[k+1],l[16 if k==20 else 17]))
            m=[(l[20+i]+l[23+i])/2 for i in range(3)];o.append((m[0],m[2],m[1],(l[16]+l[17])/2))
        else:rr=l[16:20];R_=max(rr[0],rr[2]) if l[0]!=4 else rr[0];o.append((l[4],l[6],l[5],R_));(o.extend([(l[4]+sx*max(0,rr[0]-rr[2]),l[6],l[5]+sy*rr[1]*.8,min(rr[0],rr[2])*1.1) for sx in(-1,-.5,0,.5,1) for sy in(-1,0,1)]) if l[0]==2 else 0);(o.extend([(l[4],l[6],l[5]+sy*rr[2]*.8,(rr[0]+rr[1])/2) for sy in(-1,-.5,.5,1)]) if l[0]==3 else 0)
    return o
def _uno(a):n,al=a;im,e=haz(n,4,al);return n,im,sombra_de(e)
def todo(al=False):
    from multiprocessing import Pool
    with Pool(4) as p:return{n:(im,s) for n,im,s in p.map(_uno,[(n,al) for n in Q],2)}
def empaca(D,W_=1024): # estantes por altura
    N=sorted(D,key=lambda n:-D[n].shape[0]);x=y=hh=0;pos={}
    for n in N:
        h,w=D[n].shape[:2]
        if x+w>W_:x=0;y+=hh+1;hh=0
        pos[n]=(x,y);x+=w+1;hh=max(hh,h)
    im=np.zeros((y+hh+1,W_,4),np.uint8)
    for n,(x,y) in pos.items():h,w=D[n].shape[:2];im[y:y+h,x:x+w]=D[n]
    return im,pos
def guarda():
    """props.png/props_a.png + props.json; ademas devuelve los discos de sombra para la ciudad"""
    import json,pickle,os;G=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/';J={};S={}
    for al in(0,1):
        D={n:v for n,v in todo(al).items()};im,pos=empaca({n:v[0] for n,v in D.items()},1024);Image.fromarray(im).save(G+('props_a.png' if al else 'props.png'),optimize=True)
        for n,(x,y) in pos.items():h,w=D[n][0].shape[:2];J[n]=[x,y,w,h,Q[n][3],Q[n][4],Q[n][5]];S[n]=D[n][1]
    json.dump(J,open(G+'props.json','w'),separators=(',',':'));pickle.dump(S,open('/tmp/sombras.pkl','wb'));print(im.shape,len(J))
if __name__=='__main__':
    import sys,json,time
    t=time.time()
    if len(sys.argv)==1:guarda()
    elif sys.argv[1]=='ver':
        N=sys.argv[2].split(',') if len(sys.argv)>2 else None;D={n:v[0] for n,v in todo().items() if N is None or n in N};im,_=empaca(D,900 if N is None else 600);print(im.shape,time.time()-t);ver(im,'/opt/q/ver.png',2)
