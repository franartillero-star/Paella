"""Piezas de las fiestas de Melilla y de los juegos entre los cinco. 16 px = 1 casilla; frente hacia +z"""
import numpy as np
from props import *
PX=PI
def g(e):e.grupo();return e
def bola(e,c,r,m):g(e).esf(c,r,m)
def palo(e,a,b,r=1.,m='mad',r2=None):g(e).cap(a,b,r,r2 or r,m)
def caja(e,c,h,m,r=.5):g(e).caja(c,h,m,r)
def cil(e,c,r1,r2,h,m,R=None,red=.3):g(e).cil(c,r1,r2,h,m,0,R,red)
def arbol(e):
    cil(e,(0,10,0),9,7,10,'tco');cil(e,(0,3,0),24,24,3,'bla');q=rg(5)
    for i in range(7):
        y=26+i*25;r=62-i*8.4;cil(e,(0,y+6,0),r,r*.42,16,'pin',None,1.)
        n=int(r/5.2)
        for j in range(n):a=j*2*PI/n+i*.4;bola(e,(C(a)*r*.96,y-9,S(a)*r*.96),3.1,('roj','oro','azu','luz','bla')[(i+j)%5])
    for a in range(5):t=a*2*PI/5+PI/2;palo(e,(0,212,0),(C(t)*11,212+S(t)*11,0),3.2,'luz',.8)
def estrella(e):
    for a in range(8):t=a*PI/4;palo(e,(0,0,0),(C(t)*(11 if a%2==0 else 6),S(t)*(11 if a%2==0 else 6),0),1.7,'oro',.5)
    bola(e,(0,0,0),3.,'luz')
def luna(e):
    for i in range(13):t=.75+i*(2*PI-1.5)/12;bola(e,(C(t)*9,S(t)*9,0),1.1+1.6*S(i/12*PI),'luz')
    for a in range(5):t=a*2*PI/5+PI/2;palo(e,(5,1,0),(5+C(t)*4,1+S(t)*4,0),1.1,'oro',.4)
def fanal(e): # farol de Ramadan
    cil(e,(0,9,0),1.,3.4,1.6,'oro');cil(e,(0,0,0),4.4,4.4,6.,'vid');cil(e,(0,0,0),3.2,3.2,5.,'luz');cil(e,(0,-7,0),4.8,4.,1.,'oro');cil(e,(0,6.6,0),5.,3.6,1.,'oro');palo(e,(0,11,0),(0,14,0),.5,'oro')
    for i in range(6):a=i*PI/3;palo(e,(C(a)*4.6,-6,S(a)*4.6),(C(a)*4.6,6,S(a)*4.6),.6,'oro')
def farolillo(e):cil(e,(0,0,0),4.2,4.2,3.6,'luz',None,2.);cil(e,(0,4.4,0),2.4,2.4,.6,'roj');cil(e,(0,-4.4,0),2.4,2.4,.6,'roj')
def caseta(k):
    A,B=[('roj','bla'),('ver','bla'),('azu','ama'),('mor','bla')][k]
    def f(e):
        for x in(-27,27):
            for z in(-18,18):palo(e,(x,0,z),(x,46 if z>0 else 52,z),1.5,'bla')
        for i in range(9):x=-28+i*7;g(e).caja((x,52,0),(3.5,1.,22),A if i%2 else B,.3,0,rx(.16));caja(e,(x,45.,23),(3.4,3.2,.5),B if i%2 else A,.3)
        caja(e,(0,9,15),(27,9,2.5),A,.6);caja(e,(0,18.6,15.5),(28.5,1.,4.5),'mad',.4);caja(e,(0,24,-18),(27,22,.8),B,.4)
        for s in(-1,1):caja(e,(s*27,22,-4),(.7,18,13),A,.4)
        for i in range(8):bola(e,(-25+i*7.1,48.5,23.6),1.5,'luz')
        q=rg(k+3)
        if k==0: # tiro al pato
            for j in range(2):
                caja(e,(0,24+j*9,-12+j*3),(25,.8,1.5),'mad',.3)
                for i in range(6):x=-20+i*8;g(e);e.esf((x,27.4+j*9,-12+j*3),(2.6,1.9,1.6),'ama');e.esf((x+2,30.2+j*9,-12+j*3),1.5,'ama');e.cap((x+3.2,30+j*9,-12+j*3),(x+4.6,30+j*9,-12+j*3),.5,.3,'nar')
            palo(e,(-8,20.6,15),(4,21.4,18),.9,'osc');palo(e,(10,20.6,15),(20,21.4,18),.9,'osc')
        elif k==1: # dulces y algodon
            for i in range(5):x=-22+i*9;palo(e,(x,20,15),(x,28,15),.35,'bla');bola(e,(x,31,15),3.6,('bug','bla','bug','azu','bug')[i])
            for i in range(8):bola(e,(16+i%4*3.2,21+i//4*2.2,13+i%2*2),1.6,('roj','ama')[i%2])
            for j in range(2):
                for i in range(9):bola(e,(-22+i*5.4,28+j*7,-15),2.2,('ama','roj','ver','nar')[(i+j)%4])
        elif k==2: # bocadillos y pinchitos
            caja(e,(-12,21.6,14),(10,2,3.6),'osc',.5)
            for i in range(6):palo(e,(-20+i*3.2,24.2,11),(-20+i*3.2,24.4,18),.9,'ter')
            for i in range(4):g(e).cap((6+i*5,21,13),(6+i*5,21,17.6),1.7,1.7,'nar')
            for i in range(6):g(e).cil((-20+i*8,30,-14),1.6,1.2,4,'ver',0,None,.4)
        else: # tombola: peluches
            for j in range(2):
                for i in range(7):x=-21+i*7;m=('nar','bug','azu','ama','ver','tur','roj')[(i*3+j)%7];g(e);e.esf((x,25+j*11,-13),2.9,m);e.esf((x,29.6+j*11,-12.6),2.3,m);[e.esf((x+s*1.7,31.6+j*11,-12.6),.9,m) for s in(-1,1)]
            cil(e,(14,26,14),5,5,2,'oro',rx(PI/2));[palo(e,(14,26,16.4),(14+C(a*.785)*4.8,26+S(a*.785)*4.8,16.4),.4,'roj') for a in range(8)]
    return f
def chocita(k):
    def f(e):
        caja(e,(0,9,12),(22,9,2),'mad',.5);caja(e,(0,19,13),(24,1,4),'tco',.3);caja(e,(0,20,-12),(22,20,1),'mad',.5)
        for s in(-1,1):caja(e,(s*22,20,0),(1,20,12),'mad',.5);g(e).caja((s*12.5,46,0),(15,1.3,19),'roj',.4,0,rz(-s*.50));[g(e).caja((s*12.5,47.6,-15.6+j*7.8),(15.4,.9,3.95),(('roj','bla'),('ver','bla'),('azu','oro'))[k][j%2],.5,0,rz(-s*.50)) for j in range(5)]
        for i in range(9):x=-24+i*6;bola(e,(x,53.2-abs(x)*.55,20),1.5,('luz','roj','luz','ver')[i%4])
        q=rg(k)
        if k==0: # figuras y bolas
            for i in range(9):bola(e,(-19+i*4.7,21.8,13+i%2*1.6),1.9,('roj','oro','azu','ver')[i%4])
            for j in range(3):
                for i in range(6):bola(e,(-17+i*7,24+j*6,-9),2.2,('oro','roj','bla','azu')[(i+j)%4])
        elif k==1: # castanas y chocolate
            cil(e,(-10,23,12),6,7,3,'osc');[bola(e,(-10+C(a)*3.6,26.4,12+S(a)*3.6),1.5,'tco') for a in range(6)]
            for i in range(5):g(e).cil((3+i*4,21.8,13),1.4,1.7,1.8,'bla',0,None,.3);bola(e,(3+i*4,23.4,13),1.1,'tco')
        else: # turron, polvorones
            for i in range(7):caja(e,(-18+i*6,21.4,13),(2.2,1.2,2.6),('cre','tco','nar')[i%3],.4)
            for j in range(2):
                for i in range(7):caja(e,(-18+i*6,25+j*7,-9),(2.2,2.4,1.4),('roj','oro','ver')[(i+j)%3],.4)
    return f
def belen(e):
    for x in(-20,20):palo(e,(x,0,6),(x,34,6),2,'tco');palo(e,(x,0,-10),(x,28,-10),2,'tco')
    for s in(-1,1):g(e).caja((s*11,40,-2),(13.5,1.4,14),'ama',.6,0,rz(-s*.42))
    caja(e,(0,1,0),(26,1,16),'ama',.6);caja(e,(0,15,-11),(20,14,1),'mad',.4)
    for x,c,t in((-8,'tco',0),(8,'azu',1)):g(e);e.cil((x,8,0),4.6,2.6,8,c,0,None,1.2);e.esf((x,18.4,0),3.1,'cre');e.esf((x,19.2,-.8),3.4,'tco' if t==0 else 'bla')
    caja(e,(0,4,4),(4.6,2.6,3),'mad',.6);g(e).esf((0,7.4,4),(3,1.6,2),'bla');bola(e,(1.8,8.6,4),1.5,'cre')
    for x,m in((-16,'gri'),(16,'tco')):g(e);e.esf((x,7,-4),(4.6,4,6.4),m);e.esf((x*.9,11,3),2.6,m);[e.cap((x+a,0,-4+b),(x+a,6,-4+b),.9,1.1,m) for a in(-2,2) for b in(-3,3)]
    for a in range(5):t=a*2*PI/5+PI/2;palo(e,(0,54,4),(C(t)*7,54+S(t)*7,4),2,'luz',.5)
    palo(e,(7,55,3),(22,60,2),1.4,'oro',.3)
def noria(e): # solo las patas: la rueda gira aparte
    for z in(-11,11):
        for s in(-1,1):palo(e,(s*58,0,z*1.7),(0,146,z),3.2,'bla')
        palo(e,(-30,70,z*1.35),(30,70,z*1.35),1.8,'roj')
    g(e).cil((0,146,0),5,5,15,'oro',0,rx(PI/2),.6);caja(e,(0,4,0),(66,4,24),'roj',1.);caja(e,(0,9,24),(30,1.2,10),'mad',.5)
    for i in range(12):bola(e,(-60+i*11,8,24.5),1.6,'luz')
def rueda_n(e):
    for z in(-7,7):
        for R_ in(118,64):g(e).toro((0,0,z),R_,2. if R_>100 else 1.3,'roj' if R_>100 else 'bla',0,rx(PI/2))
        for i in range(8):a=i*PI/4;palo(e,(0,0,z),(C(a)*118,S(a)*118,z),1.3,'bla')
        for i in range(32):a=i*PI/16;bola(e,(C(a)*118,S(a)*118,z*1.35),2.1,'luz' if i%2 else('roj','ama','azu','ver')[i//2%4])
    for i in range(8):a=i*PI/4;palo(e,(C(a)*118,S(a)*118,-8),(C(a)*118,S(a)*118,8),1.4,'gri')
def cabina(k):
    m=('roj','ama','azu','ver')[k]
    def f(e):
        palo(e,(0,0,0),(0,-7,0),1.,'gri');g(e).cil((0,-9,0),12,3,2.2,m,0,None,.6);g(e).cil((0,-25,0),9,11,4.6,m,0,None,1.);cil(e,(0,-20,0),11.4,11.4,.9,'bla')
        for i in range(4):a=i*PI/2+.785;palo(e,(C(a)*9,-21,S(a)*9),(C(a)*9,-10,S(a)*9),.7,'bla')
    return f
def tiovivo(e):
    cil(e,(0,3,0),66,66,3,'roj');cil(e,(0,6.4,0),64,64,.6,'mad');cil(e,(0,36,0),10,10,30,'oro');
    for i in range(12):
        a=i*PI/6;b=a+PI/6;m='roj' if i%2 else 'bla'
        for t in(0,.34,.68):aa=a+t*PI/6+.08;palo(e,(C(aa)*68,66,S(aa)*68),(0,96,0),7.4,m,1.)
        bola(e,(C(a)*69,64,S(a)*69),2.3,'luz');bola(e,(C(a+.26)*69,61,S(a+.26)*69),1.8,'ama')
    bola(e,(0,100,0),5,'oro')
    for i in range(8):
        a=i*PI/4;x,z=C(a)*46,S(a)*46;u=np.array((-S(a),0,C(a)));p=np.array((x,20+4*(i%2)*2.,z));m=('bla','cre','tco','gri')[i%4];palo(e,(x,6,z),(x,66,z),1.,'oro');g(e);e.cap(p-u*7,p+u*7,5.2,5.6,m,1.);e.cap(p+u*8,p+u*13+V(0,10,0),3.4,2.8,m,1.);e.cap(p+u*13+V(0,10,0),p+u*19+V(0,7,0),2.9,2.,m,1.);g(e).cap(p+u*9+V(0,5,0),p+u*12+V(0,13,0),1.6,1.2,'tco')
        for s in(-1,1):g(e);e.cap(p+u*6*s,p+u*(6*s+5)+V(0,-10,0),1.7,1.2,m);g(e)
        g(e).esf(p+V(0,5,0),(3.6,1.8,3.6),('roj','azu','mor','ver')[i%4])
def paso(e): # trono de Semana Santa
    caja(e,(0,12,0),(25,9,39),'mor',1.);caja(e,(0,22,0),(27,2.4,41),'oro',.8);caja(e,(0,26,0),(24,2.2,38),'mad',.8);caja(e,(0,4,0),(25.4,1.,39.4),'oro',.4)
    for s in(-1,1):
        palo(e,(s*13,16,-58),(s*13,16,58),1.9,'mad')
        for i in range(7):caja(e,(s*26.2,13,-33+i*11),(.6,4.6,3.2),'oro',.8)
    q=rg(9)
    for i in range(74):a=i*2.39996;r=np.sqrt((i+.5)/74);bola(e,(C(a)*r*19,29.5+q.uniform(0,2.4)*(1-r),S(a)*r*33),2.1,('roj','bug','bla')[i%3])
    for sx in(-1,1):
        for sz in(-1,0,1):
            x,z=sx*22.,sz*34.;palo(e,(x,27,z),(x,50,z),1.1,'oro')
            for d in((0,0),(4,0),(-4,0),(0,4),(0,-4)):palo(e,(x,48,z),(x+d[0],51,z+d[1]),.7,'oro');cil(e,(x+d[0],55.4,z+d[1]),1.,1.,3.6,'bla');bola(e,(x+d[0],60.4,z+d[1]),1.3,'luz')
    caja(e,(0,66,-6),(2.7,38,2.2),'tco',.5);caja(e,(0,84,-6),(19,2.7,2.2),'tco',.5)
    for s in(-1,1):palo(e,(s*13,85.6,-3),(s*4,76,-3),1.7,'bla');palo(e,(s*13,85.,-3),(s*14,60,-3),1.9,'bla',2.6)
def carroza(k):
    m,n=[('azu','bla'),('roj','oro'),('ver','ama')][k]
    def f(e):
        caja(e,(0,12,0),(25,10,50),m,1.);caja(e,(0,23,0),(27,1.8,52),'oro',.7);caja(e,(0,3.4,0),(25.4,1.2,50.4),'oro',.4);caja(e,(0,31,-26),(20,7,18),n,1.);caja(e,(0,40,-26),(21,1.6,19),'oro',.6)
        caja(e,(0,62,-40),(10,21,2.4),m,2.);caja(e,(0,49,-32),(9,2,8),m,.9);[caja(e,(s*10.6,54,-32),(1.6,6,8),'oro',.8) for s in(-1,1)]
        for a in range(5):t=a*2*PI/5+PI/2;palo(e,(0,92,-40),(C(t)*9,92+S(t)*9,-40),2.6,'luz',.6)
        for s in(-1,1):
            for i in range(8):bola(e,(s*26.4,17,-42+i*12),2.,('luz','ama','bug','azu')[i%4])
            palo(e,(s*21,24,44),(s*21,52,44),1.4,'oro');bola(e,(s*21,55,44),3.6,'luz')
        for i in range(12):caja(e,(-16+i%4*10.6,28,4+i//4*12),(4,4,4),('roj','ama','tur','bug')[(i*5+k)%4],.8);caja(e,(-16+i%4*10.6,32.4,4+i//4*12),(1,.5,4.1),'oro',.2)
        for a in range(12):t=a*PI/6;bola(e,(C(t)*12,13,51.4+abs(S(t))*0),1.7,'luz') if a%2 else None
    return f
def mesa_if(e):
    caja(e,(0,13,0),(40,1.4,12),'bla',.5)
    for x in(-34,34):
        for z in(-8,8):palo(e,(x,0,z),(x,12,z),1.4,'mad')
    for s in(-1,1):caja(e,(0,10,s*12),(39,3,.5),'bla',.3)
    q=rg(4)
    for i in range(9):
        x=-34+i*8.5;cil(e,(x,15,-6),3.2,3.2,.5,'tur');bola(e,(x,16.3,-6),1.9,('ter','nar','ver','ama')[i%4]);cil(e,(x,15,6),3.2,3.2,.5,'azu');bola(e,(x,16.3,6),1.9,('nar','tco','roj')[i%3])
    for x in(-20,2,24):g(e);e.esf((x,18,0),(2.8,3.2,2.8),'gri');e.cap((x+2.4,18,0),(x+5.6,20.6,0),.8,.5,'gri');e.cap((x,21,0),(x,23,0),.9,.5,'gri')
    for x in(-10,13):cil(e,(x,15.2,0),4.4,4.4,.7,'oro');[bola(e,(x+C(a)*2.6,16.8,S(a)*2.6),1.3,'tco') for a in range(6)]
def porteria(e):
    for x in(-44,44):palo(e,(x,0,0),(x,38,0),1.7,'bla');palo(e,(x,0,-16),(x,38,0),.9,'gri');palo(e,(x,0,-16),(x,0,0),.9,'gri')
    palo(e,(-44,38,0),(44,38,0),1.7,'bla');palo(e,(-44,0,-16),(44,0,-16),.9,'gri')
    for i in range(12):x=-44+i*8;palo(e,(x,38,0),(x,0,-16),.28,'bla')
    for j in range(1,6):t=j/6;palo(e,(-44,38*(1-t),-16*t),(44,38*(1-t),-16*t),.28,'bla');[palo(e,(s*44,38*(1-t),-16*t),(s*44,38*(1-t),0),.28,'bla') for s in(-1,1)]
def meta(e):
    for x in(-60,60):caja(e,(x,30,0),(3.4,30,3.4),'roj',.8);caja(e,(x,2.5,0),(8,2.5,8),'osc',.8)
    for j in range(3):
        for i in range(21):caja(e,(-60+i*6,57+j*6,0),(3,3,1.6),'osc' if(i+j)%2 else 'bla',.1)
    for i in range(11):bola(e,(-60+i*12,69,1.8),1.7,'luz')
def bandera(e):
    cil(e,(0,2,0),6,5,2,'osc');palo(e,(0,0,0),(0,58,0),1.2,'bla')
    for j in range(4):
        for i in range(6):caja(e,(3+i*4,55-j*4,S(i*.9)*1.6),(2,2,.5),'osc' if(i+j)%2 else 'bla',.1)
def cono(e):cil(e,(0,1,0),6,6,1,'nar',None,.4);cil(e,(0,7,0),4.2,1.2,6,'nar');cil(e,(0,7.4,0),3.4,2.6,1.4,'bla')
def balon(e):
    g(e).esf((0,0,0),5.,'bla')
    for d in((0,1,0),(0,-1,0),(.9,.4,0),(-.9,.4,0),(.3,-.4,.85),(-.5,.3,.8),(.4,.3,-.85),(-.4,-.4,-.8)):d=np.array(d,float);d/=np.linalg.norm(d);bola(e,d*3.9,1.45,'osc')
def copa_t(e):cil(e,(0,2,0),5,5,2,'mad');cil(e,(0,6,0),1.2,1.2,3,'oro');cil(e,(0,14,0),2.4,6,5.4,'oro');[palo(e,(s*5,17,0),(s*8,14,0),.8,'oro') or palo(e,(s*8,14,0),(s*4,10,0),.8,'oro') for s in(-1,1)]
def plataf(e):
    for i in range(6):a=i*PI/3;palo(e,(C(a)*13,0,S(a)*13),(C(a)*13,1.5,S(a)*13),1.,'oro')
    cil(e,(0,1,0),15,14,1,'pid')
def farito(e): # el Faro en pequeno, para senalar donde baja
    caja(e,(0,7,0),(7,7,7),'mad',.6);caja(e,(0,14.6,0),(7.8,.8,7.8),'bla',.3);cil(e,(0,19,0),3.4,3.,4.4,'bla');cil(e,(0,24,0),3.8,3.8,.6,'bla');cil(e,(0,26.6,0),2.,2.,2.2,'luz');bola(e,(0,29.,0),2.4,'gri')
    for s in(-1,1):bola(e,(s*3,9,7),1.7,'bla');bola(e,(s*3,9,8.4),.7,'osc')
def buseto(e):
    caja(e,(0,8,0),(5.,4.,13.),'roj',.9);caja(e,(0,14,0),(4.8,3.,12.6),'bla',.9);caja(e,(0,14,0),(5.05,1.8,10.6),'osc',.3)
    for s in(-1,1):
        for z in(-8,8):palo(e,(s*4.2,4,z),(s*5.4,4,z),3.4,'osc')
        bola(e,(s*2.4,14.2,-12.6),1.9,'bla');bola(e,(s*2.4,14.2,-14.1),.8,'osc')
def maleta(k):
    def f(e):
        c=('mad','azu','roj')[k];caja(e,(0,6,0),(7.5,5.5,3.2),c,.9);palo(e,(-2.4,12,0),(2.4,12,0),.7,'osc')
        for s in(-1,1):caja(e,(s*4.4,6,0),(.9,5.7,3.5),'bla' if k else 'oro',.2)
        bola(e,(2,7,3.2),1.1,'oro')
    return f
def billete(e):caja(e,(0,0,0),(5.,.35,2.6),'bla',.1);caja(e,(-2.6,.15,0),(.8,.4,2.2),'roj',.05);caja(e,(1.2,.15,0),(2.2,.4,.4),'osc',.05)
FI=dict(f_arbol=arbol,g_billete=billete,**{f'g_maleta{k}':maleta(k) for k in range(3)},g_faro=farito,g_bus=buseto,f_estrella=estrella,f_luna=luna,f_fanal=fanal,f_farolillo=farolillo,f_belen=belen,f_noria=noria,f_rueda=rueda_n,f_tiovivo=tiovivo,f_paso=paso,f_mesa=mesa_if,g_porteria=porteria,g_meta=meta,g_bandera=bandera,g_cono=cono,g_balon=balon,g_copa=copa_t,
 **{f'f_caseta{k}':caseta(k) for k in range(4)},**{f'f_choza{k}':chocita(k) for k in range(3)},**{f'f_cabina{k}':cabina(k) for k in range(4)},**{f'f_carroza{k}':carroza(k) for k in range(3)})
LIBRE={'f_estrella','f_luna','f_fanal','f_farolillo','g_balon','f_rueda',*(f'f_cabina{k}' for k in range(4))} # las que cuelgan: sin sombra de suelo
