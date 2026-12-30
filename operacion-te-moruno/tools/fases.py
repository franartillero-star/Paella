"""Las diez fases: composicion de cada escenario por capas (cielo, media, principal)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tinta import *
from PIL import Image
OUT=os.environ.get('OUTF','/home/user/Paella/operacion-te-moruno/game/fondos');W=7680;MW=4608;FY=650;R=random.Random
def palacio(s,x,y,k=1.):
    """Palacio de la Asamblea: art deco, cuerpo curvo y dos torreones con cupula"""
    c,t,d='f0dcb0','fff6e2','c06a40';P=lambda X,Y,w,h,q,**o:s.rect(x+X*k,y-Y*k,w*k,h*k,q,3.,**o);s.solid([(x-520*k,y-430*k),(x+520*k,y-430*k),(x+520*k,y),(x-520*k,y)])
    P(-520,400,1040,400,c);P(-530,416,1060,20,t);P(-530,270,1060,12,t);P(-520,40,1040,40,dk(c,.6))
    for i in range(17):
        X=-490+i*60
        if abs(X+15)<130: continue
        ventana(s,x+X*k,y-385*k,30*k,92*k,frame=t,on='ffd070' if R(i).random()<.3 else None,arch=0);ventana(s,x+X*k,y-240*k,30*k,120*k,frame=t,on='ffd070' if R(i+50).random()<.4 else None,arch=.5);P(X-18,400,8,360,t)
    P(-150,480,300,480,c);P(-160,496,320,20,t);[P(-140+i*54,470,14,330,t) for i in range(6)];[ventana(s,x+(-112+i*54)*k,y-450*k,28*k,110*k,frame=t,on='ffd070') for i in range(5)];[ventana(s,x+(-112+i*54)*k,y-300*k,28*k,130*k,frame=t,on='ffd070',arch=.5) for i in range(5)]
    P(-120,560,240,66,c);P(-128,572,256,14,t);s.oval(x,y-528*k,26*k,26*k,'fffdf0',3.,em=.7);s.line([(x,y-528*k),(x,y-546*k)],3,amp=0);s.line([(x,y-528*k),(x+12*k,y-520*k)],3,amp=0)
    for sg in(-1,1):
        X=sg*250;P(X-58,640,116,240,c);P(X-68,652,136,16,t);P(X-68,470,136,12,t);[ventana(s,x+(X-40+j*32)*k,y-610*k,18*k,110*k,frame=t,arch=.5) for j in range(3)]
        s.poly([(x+(X-60)*k,y-652*k)]+[(x+(X-56*math.cos(q*math.pi/12))*k,y-(652+78*math.sin(q*math.pi/12))*k) for q in range(13)]+[(x+(X+60)*k,y-652*k)],d,3.);[s.line([(x+(X+j*22)*k,y-654*k),(x+(X+j*9)*k,y-722*k)],2.,a=.7) for j in(-1,0,1)];s.line([(x+X*k,y-728*k),(x+X*k,y-790*k)],4)
    for i in range(3):P(-90+i*66,150,48,150,'5a3420')
    P(-200,20,400,20,t);s.line([(x-130*k,y-572*k),(x-130*k,y-690*k)],4);s.poly([(x-128*k,y-688*k),(x-70*k,y-680*k),(x-66*k,y-650*k),(x-128*k,y-652*k)],'d02828',2.2);s.poly([(x-128*k,y-678*k),(x-68*k,y-671*k),(x-67*k,y-660*k),(x-128*k,y-663*k)],'ffd030',0,0)
def fuente(s,x,y,k=1.):
    for i,(rx,h,Y) in enumerate(((210,46,0),(104,30,96),(56,22,168))):
        s.oval(x,y-Y*k,rx*k,rx*.17*k,'cfc6b4',3.4);s.poly([(x-rx*k,y-Y*k),(x+rx*k,y-Y*k),(x+rx*.86*k,y-(Y-h)*k),(x-rx*.86*k,y-(Y-h)*k)],'d8cfbc',3.4);s.oval(x,y-(Y+4)*k,rx*.88*k,rx*.13*k,'4aa8d0',2.6)
        if i:s.poly([(x-16*k,y-(Y-h)*k),(x+16*k,y-(Y-h)*k),(x+24*k,y-(Y-h-54)*k),(x-24*k,y-(Y-h-54)*k)],'c8bfac',3.)
    for j in range(13):
        a=(j-6)/6;P=[(x+a*150*k*t/9,y-(176+90*(t/9)*(1-abs(a)*.3)*4*(1-t/9)*1.2-(t/9)**2*170*0)*k+(t/9)**2*150*k) for t in range(10)];s.line(P,5*k,'bfe8ff',.8,0);s.line(P,2*k,'ffffff',.9,0)
def quiosco(s,x,y,t='PRENSA Y CHUCHES',c='1f6a5a',on='ffe0a0'):
    s.rect(x,y-300,300,300,c,4.);s.rect(x+20,y-230,260,120,on,3.4,em=.9);s.light(x+150,y-170,330,on,.5);r=R(int(x))
    for i in range(13):s.rect(x+26+i*19,y-222+r.choice([0,0,6]),16,46,r.choice(['c02838','2a6ac0','f0c030','f4f0e4','3a9a5a','e06aa0']),1.8,em=.8)
    for i in range(9):s.oval(x+38+i*28,y-140,10,13,r.choice(['e04040','40b060','f0c030','f080b0']),2.,em=.8)
    s.rect(x-14,y-116,328,18,dk(c,1.35),3.4)
    for i in range(6):s.rect(x+22+i*44,y-92,38,56,r.choice(['f4f0e4','f0d0d0','d8e4f0']),2.2);s.line([(x+28+i*44,y-78),(x+54+i*44,y-78)],3);s.line([(x+28+i*44,y-66),(x+54+i*44,y-66)],1.6)
    toldo(s,x-10,y-302,320,60,('f0b830','fff4dc'));s.poly([(x-34,y-302),(x+334,y-302),(x+280,y-344),(x+20,y-344)],dk(c,.8),3.6);cartel(s,x+30,y-386,240,50,t,'fff0c8','b0202a')
def monumento(s,x,y,k=1.):
    c='d8d0c0';s.rect(x-90*k,y-40*k,180*k,40*k,c,3.4);s.rect(x-64*k,y-84*k,128*k,46*k,dk(c,.95),3.4);s.poly([(x-40*k,y-84*k),(x+40*k,y-84*k),(x+26*k,y-400*k),(x-26*k,y-400*k)],c,3.4);s.shade([(x+6*k,y-84*k),(x+40*k,y-84*k),(x+26*k,y-400*k),(x+4*k,y-400*k)],.35);s.rect(x-34*k,y-414*k,68*k,16*k,c,3.)
    b='6a5a3a';s.poly([(x-16*k,y-414*k),(x+16*k,y-414*k),(x+12*k,y-470*k),(x+22*k,y-500*k),(x+52*k,y-560*k),(x+44*k,y-566*k),(x+10*k,y-516*k),(x-12*k,y-514*k),(x-34*k,y-480*k),(x-40*k,y-486*k),(x-18*k,y-524*k),(x-12*k,y-470*k)],b,3.);s.oval(x,y-530*k,11*k,13*k,b,3.);s.poly([(x-22*k,y-88*k),(x-6*k,y-88*k),(x-4*k,y-190*k),(x-20*k,y-190*k)],b,2.6);s.oval(x-13*k,y-202*k,9*k,11*k,b,2.6)
def seto(s,x,y,w,h=60,c='2f6a34'):
    P=[(x,y)]+[(x+w*i/int(w/30),y-h-6*math.sin(i*1.7)-(i%2)*8) for i in range(int(w/30)+1)]+[(x+w,y)];s.poly(P,c,3.4,1.);r=R(int(x))
    for i in range(int(w/14)):X=x+r.uniform(8,w-8);Y=y-r.uniform(6,h);s.line([(X-6,Y+4),(X,Y),(X+7,Y+4)],2.,mix(c,'a0d060',.4) if i%3 else INK,amp=0)
def balaustrada(s,x,y,w,h=84,c='e0d4bc'):
    for i in range(int(w/38)):X=x+19+i*38;s.poly([(X-8,y-14),(X+8,y-14),(X+13,y-34),(X+6,y-h+22),(X-6,y-h+22),(X-13,y-34)],c,2.6,.3)
    s.rect(x,y-h,w,20,c,3.4);s.rect(x,y-16,w,16,dk(c,.85),3.4)
    for i in range(int(w/456)+1):X=x+i*456;s.rect(X-20,y-h-12,40,h+12,dk(c,1.03),3.4);s.oval(X,y-h-26,17,17,c,3.)
def tienda(s,x,w,c,t,sub=None,things='ropa',on='ffd890',tol=('c8302c','f4ead2'),st=None,door=True,trim='f4ead2',up=True,sc='2a1a28',tc='ffd860',num=None,neon=None,closed=False):
    """planta baja comercial con primer piso modernista asomando"""
    pared(s,x,0,w,FY,c);r=R(int(x)+w);T=232;s.rect(x,T-26,w,30,trim,3.4);s.rect(x,T+4,w,10,dk(trim,.8),2.6);s.shade([(x,T+14),(x+w,T+14),(x+w,T+30),(x,T+46)],.5);s.hatch(x+4,T+100,w-8,46,13,.7,.35);m=max(2,int(w/190));q=w/m
    if up:
        for i in range(m):
            X=x+q*(i+.5);ven=r.random()<.45
            if i%2==1 or m<3:
                s.poly([(X-q*.40,T-30),(X+q*.40,T-30),(X+q*.34,T-6),(X-q*.34,T-6)],dk(trim,.9),3.);ventana(s,X-42,6-60,84,T-52+60,frame=trim,on='ffc870' if ven else None,glass='34506c');reja(s,X-q*.40,T-112,q*.80,82,17)
                if r.random()<.5:maceta(s,X-q*.28,T-30,.55,r.choice(['e04870','f0b030','d060d0']))
            else:
                s.poly([(X-q*.36,-10),(X+q*.36,-10),(X+q*.36,T-34),(X+q*.24,T-6),(X-q*.24,T-6),(X-q*.36,T-34)],trim,3.2)
                for j in range(4):s.rect(X-q*.32+j*q*.165,14,q*.14,112,'ffc870' if ven else '3a5a78',2.6,em=.85 if ven else 0)
                s.rect(X-q*.32,136,q*.63,46,dk(c,.9),2.6);guirnalda(s,X-q*.24,158,q*.48,trim,4)
        for i in range(m+1):X=x+q*i;s.rect(max(x,X-9),0,18 if 0<i<m else 12,T-26,trim,2.6)
    dw=112;X=x+34;W=w-68-(dw+52 if door else 0);cartel(s,x+26,T+26,w-52,74,'' if neon else t,sc,tc,sub=sub if not neon else None,em=0)
    if closed: # persiana con pintadas
        s.rect(X,T+116,W,FY-T-128,'7a8088',3.6);[s.line([(X+3,T+126+i*17),(X+W-3,T+126+i*17)],2.) for i in range(int((FY-T-140)/17))];graf(s,closed,X+W/2,FY-118,min(92,W/len(closed)*2.1),r.choice(['20c0d8','f05a90','a0e030','ffb020']))
    else:
        escaparate(s,X,T+128,W,FY-T-128-54,on,things)
        if tol:toldo(s,X-10,T+104,W+20,58,tol)
    if door:puerta(s,x+w-dw-44,T+130,dw,FY-T-130,r.choice(['5a3420','2a5a4a','6a2430','2a3a60']),.5 if st!='rect' else 0,trim,num)
    X2=x+w-dw-60-52
    if r.random()<.6:X3=x+w-30;s.rect(X3-44,T+150,40,58,'8a8f90',2.6);s.line([(X3-24,T+208),(X3-24,FY-70)],5,(.3,.3,.33));s.line([(X3-38,T+166),(X3-12,T+190)],2.)
    for j in range(r.randint(1,3)):
        PX=x+r.uniform(6,24)+j*8;poster(s,PX,FY-200-j*62+r.uniform(-8,8),44,56,r.choice(['SE\nVENDE','YOGA\nBARATO','GATO\nLOCO','CLASES\nDE TÉ','¡OJO!','VOTA A\nNADIE']),'',r.choice(['e8d8a0','f0b0a0','b0d8e0','f4f0e4']))
    if r.random()<.55 and not closed:graf(s,r.choice(['TÉ O MUERTE','HASSAN MANDA','AQUÍ NO','KABILA 52','EL TAPÓN','¡FÚA!']),x+w*.36,FY-20,42,r.choice(['20b0c8','e04a80','90c820','f0902a']),r.uniform(-4,3))
    if neon:s.neon(neon[0],x+w*.5,T+76,54,neon[1]);s.text(sub or '',x+w*.5,T+95,16,'o',mix(neon[1],'ffffff',.5),em=1)
    s.cast([(x+w-6,FY),(x+w-6,60),(x+w-70,150),(x+w-70,FY)],.5)
def cables(s,x0,x1,y,n=3):
    for i in range(n):s.line([(x0+(x1-x0)*t/14,y+i*13+(60+i*16)*4*(t/14)*(1-t/14)) for t in range(15)],2.6,amp=0)
def sombras(s,xs,w=300,sl=.9): # franjas de sol duras sobre el suelo
    for x in xs:s.cast([(x,FY),(x+w,FY),(x+w+430*sl,1080),(x+430*sl,1080)],.75)
def fin(S,n,layers):
    os.makedirs(OUT,exist_ok=True)
    for k,(a,parts) in layers.items():
        w=a.shape[1]//parts
        for i in range(parts):
            q=a[:,i*w:(i+1)*w];im=Image.fromarray(q if q[...,3].min()<255 else q[...,:3]);im.save(f'{OUT}/f{n}_{k}{i}.png',compress_level=1)
    main=layers['p'][0]
def capas(n,sky,mid,main,mh=700): fin(None,n,dict(c=(sky,1),m=(mid[:mh],3),p=(main,4)))
# ============================================================== 1. PLAZA DE ESPANA (tarde)
def f1():
    c=cielo(2496,720,['4a8ad0','8ab8e0','ffe0b0','ffc890'],clouds=[(400,250,560,'fff4e4','e8b8a0'),(1250,170,700,'fff4e4','e8b8a0'),(2100,290,600,'fff4e4','f0b898')]).finish(amb='ffffff',sk=0,bloom=0,grain=.02,opaque=True)
    m=Lienzo(MW,1080,1);y=640
    m.rect(-10,560,MW+20,200,'6a9a4a',0,0)
    edificio(m,40,y-20,420,4,'e8c49a',fh=112,name='BANCO',style='clas');edificio(m,470,y-20,520,4,'f0b89a',fh=116,name='CASA MELUL',dome=(.12,58,'b8683c'));edificio(m,1010,y-20,430,3,'f3e3bd',fh=128,name='CASINO',style='clas',shop=False)
    palacio(m,2150,y-10,.80);edificio(m,2760,y-20,470,4,'f0c8b0',fh=112,name='CAFE');edificio(m,3240,y-20,560,4,'d8dcc0',fh=116,dome=(.88,54,'4a8a8a'));edificio(m,3820,y-20,420,5,'f0d8a0',fh=106);edificio(m,4250,y-20,380,4,'e8a890',fh=112)
    for x in(60,980,1430,1500,2790,3230,4240):palmera(m,x,y+6,330,.62)
    m.rect(-10,y-22,MW+20,30,'8a8488',3.);seto(m,1540,y+20,1200,34);[farola(m,x,y+14,250,False) for x in(700,1200,3000,3600)]
    for x,q in((220,'e8e4da'),(900,'2a6ab0'),(3050,'c83028'),(3900,'e0b020')):coche(m,x,y+36,q,.62,q=='e8e4da')
    mid=m.finish(amb='b8b0c8',sun='ffd8a0',sk=.56,emk=.72,bloom=.2)
    s=Lienzo(W,1080,2);suelo(s,FY,'damero','d8c8b0','b8886e');bordillo(s,FY-4,20,'d8ccb4')
    for i in range(0,W,1536):
        if i not in(3072,):balaustrada(s,i+260,FY,912)
    fuente(s,3840,FY+18,1.15);monumento(s,6420,FY,1.0)
    for x in(130,1330,2700,3260,4420,5000,5760,7100):palmera(s,x,FY+2,560,1.05)
    for x in(560,2100,4760,6900):farola(s,x,FY+2,540,False)
    quiosco(s,1560,FY);quiosco(s,5180,FY,'CHURROS FRÍOS','b03838')
    for x in(720,2380,4560,6000,7280):banco(s,x,FY+4)
    for x in(1010,2660,4980,6250):papelera(s,x,FY+4)
    for x in(300,1160,3080,4300,5650,6700,7520):maceta(s,x,FY+2,1.1,R(x).choice(['e04870','f0b030','e87040']))
    cartel(s,2000-140,120,280,56,'PLAZA DE ESPAÑA','2a5a9a','ffffff');s.line([(1890,176),(1890,FY)],9,(.2,.2,.24));s.line([(2110,176),(2110,FY)],9,(.2,.2,.24))
    poster(s,1880,300,120,150,'SE BUSCA\nPERRO','(o gato, da igual)');poster(s,2010,320,90,130,'TÉ\nMORUNO','a 2 km de hostias')
    sombras(s,range(-200,W,820),260);main=s.finish(amb='a8a0c4',amb2='9a90b8',sun='ffcc88',sk=.70,fy=FY,emk=.78,bloom=.25,sat=1.12);capas(1,c,mid,main)
# ============================================================== 2. AVENIDA JUAN CARLOS I (tarde dorada)
def f2():
    c=cielo(2496,720,['5a7ac8','b0a0c8','ffc890','ffa860'],clouds=[(700,200,620,'ffe8d0','e89a80'),(1800,140,760,'ffe8d0','e89a80')]).finish(amb='ffffff',sk=0,bloom=0,grain=.02,opaque=True)
    m=Lienzo(MW,1080,3);y=640;x=0;N=[('LA RECONQUISTA','e07a4a',(.5,60,'3a7a7a')),('CASA TORTOSA','f4d0a0',(.12,56,'b8683c')),('EL TELEGRAMA','f0e4c8',None),('LOS CRISTALES','b8d8c8',(.88,54,'3a6a9a')),('ÓPTICA','f0b8b0',None),('EL ACUEDUCTO','e8d080',None),('CÁMARA','c8d0e8',(.5,52,'b8683c')),('FARMACIA','f0c090',None)]
    for i,(t,q,d) in enumerate(N):w=[620,560,500,600,520,640,580,560][i];edificio(m,x,y,w,[4,5,4,5,4,4,5,4][i],q,fh=108,name=t,dome=d);x+=w+4
    [farola(m,x,y+16,240,False) for x in range(300,MW,700)];m.rect(-10,y-2,MW+20,60,'b8a898',3.);mid=m.finish(amb='a898c0',sun='ffc080',sk=.56,emk=.78,bloom=.25)
    s=Lienzo(W,1080,4);suelo(s,FY,'onda','d0b698','9a6458');bordillo(s,846,24)
    s.b.save();s.b.clipRect(skia.Rect.MakeLTRB(0,870,W,1080));suelo(s,870,'asfalto','6a6470');s.b.restore()
    for i in range(0,W,360):s.poly([(i,968),(i+190,968),(i+202,984),(i+12,984)],'f0ead8',0,1.)
    T=[(0,820,'f0c08a','MODAS PAQUITA','Tallas para todos menos para ti','ropa',('c8302c','f4ead2')),(830,700,'e88a6a','PANADERÍA LA MIGA','Pan de ayer a precio de mañana','pan',('d89020','fff4dc')),(1540,760,'a8d0c0','GESTORÍA LÍO','Perdemos sus papeles','oro',None),(2640,800,'f4dca8','JOYERÍA EL QUILATE','Compro oro y excusas','oro',('2a4a8a','f4ead2')),(3450,720,'e8a0a0','ZAPATERÍA JUANETE','Si aprieta es que es bueno','ropa',('1f6a4a','f4ead2')),(4180,860,'c0c8e8','CAFETERÍA EL SABLAZO','Terraza con suplemento por mirar','bar',('b82a2a','fff4dc')),(5400,760,'f0b878','ELECTRO MANOLO','Roto o por romper','tech',('2a6a8a','f4ead2')),(6170,720,'d8e0b8','FARMACIA','Tiritas al por mayor','tech',None),(6900,790,'f0a890','ULTRAMARINOS PEPA','Hay de todo. Mal, pero hay','pan',('c8302c','f4ead2'))]
    for i,(x,w,q,t,sb,th,tol) in enumerate(T):tienda(s,x,w,q,t,sb,th,tol=tol,num=7+i*4)
    for x in(2310,5050):palmera(s,x+150,FY+2,560,1.05);cables(s,x-10,x+350,60)
    for x in(420,1500,2600,3420,4160,5380,6150,6880):farola(s,x,FY+70,560,True,k=.35)
    for x in(1000,3000,5700,7100):banco(s,x,FY+40)
    for x in(300,2330,4100,6560):papelera(s,x,FY+34)
    for x in(800,2420,2560,5060,5330,7650):maceta(s,x,FY+26,1.2,'e04870')
    sombras(s,range(100,W,900),340);main=s.finish(amb='9a8cb8',amb2='8a7ab0',sun='ffb870',sk=.72,fy=FY,emk=.82,bloom=.3,sat=1.12);capas(2,c,mid,main)
# ============================================================== 3. PARQUE HERNANDEZ (atardecer entre arboles)
def f3():
    c=cielo(2496,720,['3a5aa0','8a7ab8','f0987a','ffb070'],sun=(1700,470,60,'ffd080'),clouds=[(600,260,700,'f8c0a8','c87a80'),(1500,180,600,'f8c0a8','c87a80')]).finish(amb='ffffff',sk=0,bloom=0,grain=.02,opaque=True)
    m=Lienzo(MW,1080,5);y=640;r=R(5)
    for x in range(-60,MW,560):edificio(m,x,y-30,r.choice([420,480]),4,r.choice(['e8c49a','f0b89a','d8dcc0','f0d8a0']),fh=100)
    m.rect(-10,y-60,MW+20,130,'4a7a3a',0,0)
    for x in range(40,MW,250):(palmera if (x//250)%3 else arbol)(m,x,y-4,r.uniform(380,470),.72)
    seto(m,-10,y+20,MW+20,60);gx=2300;m.solid([(gx-150,300),(gx+150,300),(gx+150,y),(gx-150,y)])
    m.poly([(gx-170,430),(gx,320),(gx+170,430)],'b04838',3.4);[m.rect(gx-150+i*72,430,12,190,'f4ead2',3.) for i in range(5)];m.rect(gx-170,y-24,340,34,'e0d4bc',3.4);m.oval(gx,312,9,14,'e8c050',2.6);mid=m.finish(amb='7a80a8',sun='ffb070',sk=.55)
    s=Lienzo(W,1080,6);suelo(s,FY,'losa','d8a878','b87a58');s.rect(-10,FY-46,W+20,50,'3f7a38',3.4)
    for x in range(0,W,960):
        if x!=3840:seto(s,x+40,FY,860,78)
    def verja(x): # puerta del parque
        for q in(x,x+430):s.rect(q-34,150,68,FY-150,'e8d4b0',4.);s.rect(q-46,136,92,22,'f4e6c8',3.4);s.oval(q,112,26,26,'f4e6c8',3.4);[flor(s,q,240+j*110,18) for j in range(3)]
        s.poly([(x+34,190)]+[(x+34+362*t/12,190-110*math.sin(t/12*math.pi)) for t in range(13)]+[(x+396,190),(x+396,250)]+[(x+396-362*t/12,250-90*math.sin(t/12*math.pi)) for t in range(13)],'1c2a2a',3.);s.text('PARQUE HERNÁNDEZ',x+215,180,44,'l','ffd870',5)
        for j in range(12):
            if not 3<j<8:s.line([(x+48+j*31,250),(x+48+j*31,FY)],5,(.08,.12,.12))
    verja(300);verja(6900)
    for i,x in enumerate(range(960,6800,440)):
        (palmera if i%3 else arbol)(s,x,FY+2,560 if i%3 else 600,1.08 if i%3 else 1.35)
    for x in(1180,2060,2940,4700,5580,6460):farola(s,x,FY+6,520,True,k=.55)
    for x in(1290,2180,3300,4280,5160,6040):banco(s,x,FY+6,c='2f7a4a')
    fuente(s,3740,FY+16,.85);quiosco(s,4820,FY,'HELADOS EL COSTRA','2a6aa0','fff0c0');quiosco(s,2480,FY,'GLOBOS Y PIPAS','a83a6a')
    for x in(1100,2010,3440,4600,5900,6700):maceta(s,x,FY+2,1.2,R(x).choice(['f0b030','e04870','d060d0']))
    for x in(1560,3140,5480):papelera(s,x,FY+6)
    cartel(s,1700,440,230,74,'NO PISAR','f4e6c0','b0202a',sub='(ni al césped ni al prójimo)');s.line([(1815,514),(1815,FY)],8,(.3,.2,.12));cartel(s,5700,440,230,74,'PATOS','f4e6c0','1c5a3a',sub='muerden y con razón');s.line([(5815,514),(5815,FY)],8,(.3,.2,.12))
    r=R(9)
    for i in range(170):x,Y=r.uniform(0,W),r.uniform(FY+20,1060);s.poly([(x,Y),(x+13,Y-6),(x+25,Y),(x+12,Y+6)],r.choice(['e0902a','c86030','a8b040']),1.8,0)
    for x in range(-100,W,420):s.cast([(x+r.uniform(0,120)+q*60*math.cos(t*.5),FY+90+q*70+40*math.sin(t*.5)) for t in range(13) for q in(1,)],.8)
    sombras(s,range(0,W,700),200);main=s.finish(amb='7e84b4',amb2='6a6aa4',sun='ffa860',sk=.78,fy=FY,emk=.95,bloom=.45,sat=1.12);capas(3,c,mid,main)
# ---------------------------------------------------------------- piezas de noche, puerto y muralla
def muralla(s,x,y,w,h,c='c89a62',alm=True,seed=1):
    s.rect(x,y,w,h,c,4.);r=R(seed);Y=y+6;j=0
    while Y<y+h-10:
        H=r.uniform(38,56);X=x-r.uniform(0,60)
        while X<x+w:
            L=r.uniform(60,130);a,b=max(X,x+2),min(X+L,x+w-2)
            if b-a>14 and r.random()<.72:s.rect(a+3,Y+3,b-a-6,min(H,y+h-Y)-6,mix(c,r.choice(['8a6238','e8c088','a87a4a','d0a878']),r.uniform(.15,.55)),2.2,1.8)
            X+=L
        Y+=H;j+=1
    if alm:
        for i in range(int(w/104)):X=x+i*104+8;s.rect(X,y-54,66,58,mix(c,'e8c088',.2),3.4);s.rect(X-5,y-62,76,12,mix(c,'fff0d0',.3),2.8)
    for i in range(int(w/330)):X=x+r.uniform(30,w-60);s.line([(X,y+r.uniform(20,90))]+[(X+r.uniform(-24,24),y+100+k*40) for k in range(int(h/70))],2.6,'4a7a34',.9);[s.oval(X+r.uniform(-26,26),y+80+k*24,9,7,'4f8a3a',1.8) for k in range(8)]
def arco(s,x,y,w,h,c='d8b078',dentro='1a1020'):
    q=[(x,y)]+[(x,y-h+w/2)]+[(x+w/2-w/2*math.cos(t*math.pi/16),y-h+w/2-w/2*math.sin(t*math.pi/16)) for t in range(1,16)]+[(x+w,y-h+w/2),(x+w,y)];s.poly(q,dentro,4.)
    for t in range(13):
        a0,a1=t*math.pi/13,(t+1)*math.pi/13;f=lambda a,R_:(x+w/2-R_*math.cos(a),y-h+w/2-R_*math.sin(a));s.poly([f(a0,w/2),f(a1,w/2),f(a1,w/2+38),f(a0,w/2+38)],c if t%2 else dk(c,.85),3.)
def faro(s,x,y,k=1.):
    c='c8a070';s.solid([(x-90*k,y-250*k),(x+90*k,y-250*k),(x+90*k,y),(x-90*k,y)]);muralla(s,x-120*k,y-150*k,240*k,150*k,'b88a58',False,3);s.rect(x-80*k,y-230*k,160*k,84*k,'5a5458',3.4);[ventana(s,x+(-58+i*46)*k,y-212*k,24*k,46*k,frame='c8a070',on='ffc870') for i in range(3)]
    s.poly([(x-34*k,y-230*k),(x+34*k,y-230*k),(x+25*k,y-430*k),(x-25*k,y-430*k)],'5a5458',3.4);[s.line([(x-33*k+i*2*k,y-(250+i*38)*k),(x+33*k-i*2*k,y-(250+i*38)*k)],2.4) for i in range(5)];s.rect(x-36*k,y-442*k,72*k,12*k,c,3.);s.rect(x-22*k,y-484*k,44*k,42*k,'fff0b0',3.,em=1.);s.poly([(x-28*k,y-484*k),(x+28*k,y-484*k),(x,y-524*k)],'a03a30',3.);s.light(x,y-464*k,420*k,'ffe8a0',1.)
def contenedor(s,x,y,w=470,h=205,c='c84a28',t='MELISHIP'):
    s.rect(x,y-h,w,h,c,4.);n=int(w/24)
    for i in range(1,n):X=x+w*i/n;s.b.drawRect(skia.Rect.MakeXYWH(X,y-h+14,w/n*.42,h-28),s.paint((.05,.02,.08),.28));s.line([(X,y-h+14),(X,y-14)],1.8,a=.7)
    s.rect(x,y-h,w,14,dk(c,.75),3.);s.rect(x,y-14,w,14,dk(c,.65),3.);[s.rect(q,y-h,14,h,dk(c,.85),3.) for q in(x,x+w-14)]
    r=R(int(x+y));[s.poly([(X,Y),(X+r.uniform(14,40),Y+4),(X+r.uniform(10,30),Y+r.uniform(20,60)),(X+4,Y+r.uniform(14,40))],'8a4a24',1.6) for X,Y in((x+r.uniform(20,w-60),y-r.uniform(60,h-20)) for _ in range(3))]
    s.text(t,x+w*.5,y-h*.40,58,'b',mix(c,'fff4e0',.85),6)
def grua(s,x,y,k=1.,c='e0702a'):
    P=lambda a,b:(x+a*k,y-b*k);L=lambda q,w=9:(s.line([P(*z) for z in q],w*k+3,INK),s.line([P(*z) for z in q],w*k,c))
    L([(-90,0),(-50,360)]);L([(90,0),(50,360)]);L([(-74,140),(74,140)]);L([(-62,250),(62,250)]);L([(-80,60),(66,250)],5);L([(80,60),(-66,250)],5);s.poly([P(-70,360),P(70,360),P(70,430),P(-70,430)],c,3.4);s.poly([P(-52,376),P(0,376),P(0,416),P(-52,416)],'ffd070',2.6,em=.9);L([(-40,430),(0,620),(300,560)]);L([(0,620),(-160,470)],5);L([(20,430),(300,560)],7);[L([(20+i*47,430+i*22),(40+i*43,612-i*9)],3) for i in range(6)];s.line([P(300,560),P(300,300)],3);s.poly([P(280,300),P(320,300),P(316,270),P(284,270)],'303038',2.6)
def ferry(s,x,y,k=1.):
    P=lambda q:[(x+a*k,y-b*k) for a,b in q];s.solid(P([(0,0),(0,120),(1200,120),(1160,0)]));s.poly(P([(0,0),(-30,130),(1260,130),(1190,0)]),'f4f4f0',4.);s.poly(P([(0,0),(-10,44),(1212,44),(1190,0)]),'1c3a7a',3.);s.poly(P([(70,130),(70,200),(1080,200),(1150,130)]),'f4f4f0',3.4);s.poly(P([(130,200),(130,262),(960,262),(1010,200)]),'f4f4f0',3.4);s.poly(P([(720,262),(720,316),(900,316),(940,262)]),'f4f4f0',3.4)
    for j,(a,b,n) in enumerate(((100,1040,26),(160,930,21))):
        for i in range(n):s.poly(P([(a+(b-a)*i/n,150+j*68),(a+(b-a)*(i+.6)/n,150+j*68),(a+(b-a)*(i+.6)/n,180+j*68),(a+(b-a)*i/n,180+j*68)]),'ffd070' if (i*7+j)%3 else '2a4060',2.,em=.9)
    s.poly(P([(300,262),(330,380),(440,380),(450,262)]),'d83028',3.4);s.poly(P([(322,340),(332,380),(440,380),(442,340)]),'202028',3.);s.text('FERRY «SI LLEGA»',x+600*k,y-76*k,46*k,'o','1c3a7a')
def mar(s,y0,y1,c='2a6a9a',c2='1a3a6a',spark='ffd8a0',n=260,seed=3):
    s.rect(-10,y0,s.w+20,y1-y0,c,0,0,c2=c2);r=R(seed)
    for i in range(n):t=r.random()**1.4;Y=y0+4+(y1-y0-8)*t;X=r.uniform(0,s.w);L=r.uniform(20,90)*(.4+t);s.line([(X,Y),(X+L*.5,Y-3*t-1),(X+L,Y)],1.5+2*t,spark if r.random()<.35 else mix(c,'ffffff',.35) if r.random()<.6 else c2,.85,0)
def neonrot(s,x,y,w,h,t,c,sub=None): s.rect(x,y,w,h,'16121e',4.);s.tube([(x+12,y+12),(x+w-12,y+12),(x+w-12,y+h-12),(x+12,y+h-12)],c,5,.35,True);s.neon(t,x+w/2,y+h*.62,min(h*.5,w/len(t)*1.75),c)
def farolillo(s,x,y,c,k=1.): s.line([(x,0),(x,y-34*k)],2.4);s.poly([(x-9*k,y-34*k),(x+9*k,y-34*k),(x+30*k,y),(x+16*k,y+34*k),(x,y+48*k),(x-16*k,y+34*k),(x-30*k,y)],c,3.,.4,em=1.);[s.line([(x+q*k,y-32*k),(x+q*2.2*k,y),(x+q*1.2*k,y+34*k)],2.) for q in(-6,0,6)];s.light(x,y,300*k,c,.62)
def mesa(s,x,y,c='a86a34'): s.oval(x,y-92,78,15,c,3.2);s.line([(x,y-80),(x,y-8)],9);s.line([(x-34,y),(x,y-12),(x+34,y)],8);s.poly([(x-16,y-98),(x+12,y-98),(x+16,y-116),(x+4,y-130),(x-8,y-130),(x-20,y-116)],'c8d0d8',2.6);s.line([(x+14,y-112),(x+30,y-124)],5,'c8d0d8');[s.rect(x+q,y-114,11,18,'e0a030',2.) for q in(34,52,-46)]
def silla(s,x,y,c='c83a30',d=1): s.line([(x-20*d,y-116),(x-20*d,y)],6,c);s.line([(x+22*d,y-54),(x+22*d,y)],6,c);s.rect(min(x-24*d,x+26*d),y-60,50,11,c,2.6);[s.line([(x-20*d,y-108+i*17),(x-14*d,y-106+i*17)],9,c) for i in range(3)]
def tendal(s,x0,x1,y):
    s.line([(x0+(x1-x0)*t/10,y+34*4*(t/10)*(1-t/10)) for t in range(11)],3);r=R(int(x0))
    for i in range(int((x1-x0)/74)):
        X=x0+36+i*74;Y=y+34*4*((X-x0)/(x1-x0))*(1-(X-x0)/(x1-x0));c=r.choice(['e84a4a','4a8ad8','f0c840','f4f0e4','6ac08a','d870b0'])
        if r.random()<.5:s.poly([(X-20,Y),(X+20,Y),(X+36,Y+20),(X+24,Y+32),(X+20,Y+26),(X+20,Y+78),(X-20,Y+78),(X-20,Y+26),(X-24,Y+32),(X-36,Y+20)],c,2.6)
        else:s.poly([(X-19,Y),(X+19,Y),(X+22,Y+84),(X+4,Y+84),(X,Y+30),(X-4,Y+84),(X-22,Y+84)],c,2.6)
# ============================================================== 4. CALLES COMERCIALES (noche de neones)
def f4():
    c=cielo(2496,720,['140f38','2c1a5a','6a2a6a','b04a6a'],stars=90,clouds=[(700,330,700,'5a2a68','3a1a50'),(1900,260,800,'5a2a68','3a1a50')]).finish(amb='ffffff',sk=0,bloom=0,grain=.02,opaque=True)
    m=Lienzo(MW,1080,7);x=0;r=R(7)
    while x<MW:w=r.choice([380,440,520]);edificio(m,x,640,w,r.choice([4,5,6]),r.choice(['b87a8a','7a7ab0','c09a78','8a6a9a','6a8aa0']),fh=106,on=.55,name=r.choice(['BAZAR','KEBAB','HOTEL','BINGO']));x+=w+3
    for x,t,q in((500,'HOTEL','ff4a7a'),(1700,'BINGO','40e0ff'),(2900,'CINE','ffd040'),(4000,'BAZAR','70ff90')):neonrot(m,x,150,220,110,t,q)
    mid=m.finish(amb='5a4a90',sk=0,bloom=.7)
    s=Lienzo(W,1080,8);suelo(s,FY,'adoquin','6a6078','4a4464');bordillo(s,FY-2,18,'8a8094')
    T=[(0,780,'7a4a7a','KARAOKE LA GALLINA','Se ruega no venir','bar',None,('KARAOKE','ff4aa0')),(790,700,'4a6a8a','MÓVILES EL PANTALLAZO','Desbloqueo de móviles y de ex','tech',None,None),(1500,720,'a8604a','DÖNER RIF','Carne de algo','bar',('d83a28','ffe8c0'),('KEBAB','ffb020')),(2480,760,'5a5a90','TATUAJES SIN PENSAR','No se hacen devoluciones','oro',None,('TATTOO','40e0ff')),(3250,640,'8a5a5a','CERRADO',None,'ropa',None,None),(3900,780,'4a7a6a','GIMNASIO MAÑANA EMPIEZO','Cuota anual, visita única','ropa',None,('GYM','80ff60')),(4960,720,'8a4a5a','SALÓN DE JUEGOS','Pierda aquí su nómina','tech',None,('ARCADE','ffe040')),(5690,700,'6a5a8a','DISCOTECA CIÁTICA','Se cierra a las 23:00 por la edad','oro',None,('CIÁTICA','ff50e0')),(6400,620,'a07a4a','CERRADO',None,'ropa',None,None),(7030,650,'4a5a8a','PELUQUERÍA EL TRASQUILÓN','Si no gusta, crece','ropa',('c03060','f4e0ea'),None)]
    for i,(x,w,q,t,sb,th,tol,nn) in enumerate(T):tienda(s,x,w,q,t,sb,th,on=R(i).choice(['ffc060','ff90b0','90d8ff','ffe090']),tol=tol,num=2+i*2,neon=nn,trim='c8b8d0',closed={4:'HASSAN',8:'TÉ GRATIS'}.get(i))
    for x in(2230,4700):
        s.rect(x,FY-140,220,140,'3a5a4a',3.6);s.rect(x-8,FY-160,236,26,'2c4438',3.4);[s.line([(x+30+i*44,FY-126),(x+30+i*44,FY-10)],3) for i in range(5)];graf(s,'FÚA',x+110,FY-44,64,'f0902a');neonrot(s,x-10,150,230,120,'24 H','ff5a4a');s.light(x+100,300,300,'ff5a4a',.4)
    for i,x in enumerate(range(200,W,900)):farola(s,x,FY+10,540,True,'ffc878',.7)
    for i in range(16):x=120+i*480;charco(s,x,FY+110+(i*97%250),220,['ff5a9a','40c0ff','ffb040'][i%3]);s.light(x,FY+110+(i*97%250),200,['ff5a9a','40c0ff','ffb040'][i%3],.5,.4)
    cables(s,-20,1500,20,4);cables(s,2400,4700,30,4);cables(s,4900,7700,24,4)
    for x in(1480,3880,5660,7010):papelera(s,x,FY+8)
    for x in(60,3260,6420):s.rect(x+520,FY-60,90,60,'a87a48',3.2);s.rect(x+540,FY-112,80,54,'b88a54',3.2)
    main=s.finish(amb='665a9c',amb2='7a70b8',sk=0,bloom=.75,fy=FY,sat=1.15);capas(4,c,mid,main)
# ============================================================== 5. MELILLA LA VIEJA (noche de luna)
def f5():
    c=cielo(2496,720,['0c1a44','1a3268','3a5a90','6a80a8'],stars=170,sun=(520,170,54,'e8f0ff'),clouds=[(1500,300,900,'3a5488','284070')]).finish(amb='ffffff',sk=0,bloom=0,grain=.02,opaque=True)
    m=Lienzo(MW,1080,9);mar(m,470,700,'24508a','142c5a','a0c8ff',420);muralla(m,-20,400,1500,300,'a87c50',True,4);muralla(m,1480,330,700,380,'b08656',True,5);muralla(m,2700,440,2000,260,'a87c50',True,6);faro(m,3560,470,1.0);edificio(m,300,410,300,2,'d8b890',fh=90,shop=False,style='liso');edificio(m,640,410,260,3,'c8a070',fh=84,shop=False,style='liso')
    m.solid([(1700,120),(1900,120),(1900,340),(1700,340)]);m.rect(1700,150,170,190,'d0a870',3.4);m.poly([(1690,150),(1785,90),(1880,150)],'a04a34',3.4);m.rect(1760,186,50,70,'241a30',3.,);m.oval(1785,214,18,22,'c8a040',2.6);m.line([(1785,90),(1785,54)],5);m.line([(1772,66),(1798,66)],5)
    mid=m.finish(amb='6a80b8',sun='a0b8f0',sk=.30,bloom=.6)
    s=Lienzo(W,1080,10);suelo(s,FY,'adoquin','a08a72','7a6858')
    muralla(s,-20,140,1500,FY-140,'b88a58',True,11);muralla(s,1480,60,560,FY-60,'c89a64',True,12);arco(s,1600,FY,320,470);s.poly([(1640,150),(1880,150),(1880,250),(1760,300),(1640,250)],'d8c8a0',3.4);s.poly([(1700,166),(1820,166),(1820,226),(1760,262),(1700,226)],'a83030',3.);s.oval(1760,206,22,26,'f0c040',2.6);s.text('PUERTA DE SANTIAGO',1760,140,40,'o','f4e0b0',5)
    s.rect(2040,FY-96,900,96,'b88a58',3.6);[s.rect(2060+i*150,FY-150,80,56,'c89a64',3.4) for i in range(6)]
    for i,(x,w,q) in enumerate(((2940,560,'e8d8c0'),(3500,480,'c87a5a'),(3980,600,'e0c890'))):
        pared(s,x,90+i*20,w,FY-90-i*20,q);s.rect(x-10,76+i*20,w+20,22,'8a4a34',3.4);puerta(s,x+60,FY-330,120,330,['2a5a7a','5a3420','2a6a4a'][i],.5,'d8b888',i*3+1);[ventana(s,x+w*.45+j*150,250,86,150,frame='d8b888',on='ffb860' if (i+j)%2 else None,arch=.3) for j in range(2)];reja(s,x+w*.45-20,340,300,70,17);maceta(s,x+w*.5,340,.7,'e04870');maceta(s,x+w*.72,FY+2,1.)
    cartel(s,3560,420,190,60,'MUSEO','f4e6c0','6a2a20',sub='de cosas viejas (como tú)');cartel(s,4300,470,240,64,'VISITA GUIADA','f4e6c0','6a2a20',sub='por Don Rodrigo, 5 € y un susto')
    muralla(s,4580,170,1300,FY-170,'b88a58',True,14);arco(s,4800,FY,200,320);arco(s,5400,FY,200,320);muralla(s,5880,20,760,FY-20,'a87c50',True,15);s.oval(6260,250,90,90,'241a30',4.);[s.line([(6260+88*math.cos(a),250+88*math.sin(a)),(6260-88*math.cos(a),250-88*math.sin(a))],6) for a in(0,1.57)]
    s.rect(6640,FY-96,1060,96,'b88a58',3.6)
    for x in(6720,7080,7440):s.poly([(x,FY-110),(x+150,FY-150),(x+156,FY-126),(x+10,FY-80)],'3a3a44',3.4);s.oval(x+20,FY-88,34,34,'5a3a20',3.4);s.oval(x+20,FY-88,8,8,'2a2020',2.);s.oval(x+4,FY-96,20,20,'2a2a34',3.)
    for x in(260,860,1420,2100,2880,4540,5120,5760,6600,7300):s.line([(x,300),(x,340)],6);s.poly([(x-20,340),(x+20,340),(x+14,390),(x-14,390)],'ffb040',3.,em=1.);s.light(x,370,460,'ffa040',.95);s.light(x,FY+130,420,'ff9a40',.55,.4)
    for x in(500,2400,5000,6900):banco(s,x,FY+8)
    graf(s,'HASSAN VA PRIMERO',900,520,74,'e04a50',-3);poster(s,430,330,120,150,'FERIA\nMEDIEVAL','sin duchas desde 1497');poster(s,5150,330,120,150,'SE ALQUILA\nTORREÓN','con fantasma incluido')
    main=s.finish(amb='6a78b0',amb2='5a68a0',sun='90a8e8',sk=.28,bloom=.6,fy=FY,sat=1.12);capas(5,c,mid,main)
# ============================================================== 6. PUERTO (madrugada brumosa)
def f6():
    c=cielo(2496,720,['0c2430','1a4450','3a7478','8aa898'],stars=40,clouds=[(600,280,900,'2c5a62','1c444e'),(1800,340,1000,'34666c','1c444e')]).finish(amb='ffffff',sk=0,bloom=0,grain=.02,opaque=True)
    m=Lienzo(MW,1080,13);mar(m,500,700,'1c5a68','0e3040','a0f0e0',380);ferry(m,300,560,.95);ferry(m,3200,548,.8)
    for i in range(11):x=1700+i*110;m.line([(x,560),(x+30,380)],9,'6a5a50');m.line([(x+60,560),(x+30,380)],9,'6a5a50')
    m.rect(1660,356,1330,30,'8a6a58',3.4);m.rect(2850,250,140,110,'7a5a4c',3.4);m.text('CARGADERO DEL MINERAL',2280,380,26,'o','f0d8b0')
    grua(m,1540,600,.8);grua(m,3080,600,.8,'d8b030');grua(m,4350,600,.8);mid=m.finish(amb='5a8a90',sun='a0e0d0',sk=.25,bloom=.6)
    s=Lienzo(W,1080,14);suelo(s,FY,'losa','74787a','585e66');s.rect(-10,FY-22,W+20,26,'e0b020',3.4);[s.poly([(i*80,FY-22),(i*80+40,FY-22),(i*80+20,FY+4),(i*80-20,FY+4)],'202028',0,0) for i in range(W//80+1)]
    C=[('c84a28','MELISHIP'),('2a6a9a','ATÚN S.A.'),('3a8a5a','TETERAS'),('d8a020','FRÁGIL (O NO)'),('8a3a6a','NO ABRIR'),('5a6a7a','VACÍO, CREO')];r=R(4);x=60
    for i in range(12):
        if i in(3,7):x+=560
        n=r.choice([2,3,3]);
        for j in range(n):q=C[(i*2+j*3)%6];contenedor(s,x+(j%2)*26,FY-j*205,470,205,*q)
        x+=510
    for x in(1620,1840):s.poly([(x-30,FY),(x+30,FY),(x+24,FY-60),(x+36,FY-78),(x-36,FY-78),(x-24,FY-60)],'3a3a44',3.4)
    s.poly([(3680,FY+4),(3700,FY-150),(3800,FY-190),(4100,FY-190),(4180,FY+4)],'2a7a9a',4.);s.rect(3800,FY-330,180,142,'f4f0e4',3.6);s.rect(3820,FY-310,140,60,'ffd070',3.,em=.9);s.text('LA PEPA II',3930,FY-90,56,'l','ffffff',5);s.line([(3890,FY-330),(3890,FY-560)],7);s.line([(3890,FY-540),(4150,FY-190)],3);s.light(3890,FY-280,300,'ffd070',.6)
    grua(s,7250,FY,1.15)
    for x in(520,1700,2900,3640,4700,5800,6900):farola(s,x,FY+14,560,True,'c0ffe0' if x%200 else 'ffd890',.75)
    for x in(1560,3560,4240,6800):[s.oval(x+q,FY-12-w,42,14,'a87848',3.) for q,w in((0,0),(4,18),(-3,36))]
    for x in(1960,4360,5420,7080):s.rect(x,FY-92,120,92,'a8763c',3.4);s.line([(x,FY-92),(x+120,FY)],5,'7a5028');s.line([(x+120,FY-92),(x,FY)],5,'7a5028');s.text('PESCADO',x+60,FY-38,26,'o','3a2010')
    for i in range(12):charco(s,300+i*640,FY+120+(i*83%240),260,'4a9a98')
    cartel(s,1660,330,260,84,'PROHIBIDO','ffe040','202028',sub='(lo que sea que estés pensando)');s.line([(1790,414),(1790,FY)],9);0
    main=s.finish(amb='5e8a92',amb2='4a7480',sun='a0e0d0',sk=.22,bloom=.6,fy=FY,sat=1.1);capas(6,c,mid,main)
# ============================================================== 7. PASEO MARITIMO (amanecer)
def f7():
    c=cielo(2496,720,['3a4a9a','9a6ab0','ff8a80','ffd080'],sun=(1300,480,80,'ffe090'),clouds=[(500,240,760,'ffb0a0','c8708a'),(1900,200,820,'ffb0a0','c8708a'),(1250,330,520,'ffc8a0','e08a80')]).finish(amb='ffffff',sk=0,bloom=0,grain=.02,opaque=True)
    m=Lienzo(MW,1080,15);mar(m,470,640,'e08a78','4a5a9a','fff0c0',520)
    m.poly([(-10,476),(200,440),(520,424),(900,450),(1200,476)],'6a4a78',3.);m.poly([(3300,476),(3700,410),(4100,380),(4620,430),(4620,476)],'6a4a78',3.);faro(m,3980,420,.35)
    for i in range(6):m.poly([(700+i*560,520+(i%2)*20),(790+i*560,520+(i%2)*20),(776+i*560,540+(i%2)*20),(716+i*560,540+(i%2)*20)],['f4f0e4','c83a30','2a5a9a'][i%3],2.6);m.poly([(744+i*560,516+(i%2)*20),(744+i*560,430+(i%2)*20),(790+i*560,510+(i%2)*20)],'fff8ea',2.6)
    m.rect(-10,600,MW+20,110,'e8c08a',3.);r=R(2)
    for i in range(22):
        x=90+i*210;q=r.choice(['e84a4a','2a8ad0','f0c030','40a070']);m.line([(x,680),(x,570)],5);m.poly([(x-70,584)]+[(x-70+140*t/8,584-46*math.sin(t/8*math.pi)) for t in range(9)]+[(x+70,584)],q,2.8);m.poly([(x-22,584),(x,538),(x+22,584)],'fff4e0',2.2,0);m.poly([(x+30,672),(x+110,672),(x+120,650),(x+30,660)],r.choice(['f4f0e4','ffa0a0','a0d8f0']),2.4)
    mid=m.finish(amb='b88ab0',sun='ffc080',sk=.55,bloom=.3)
    s=Lienzo(W,1080,16);suelo(s,FY,'onda','e0b890','b87870');bordillo(s,FY-4,20,'e0c8a8')
    for x in range(0,W,480):
        if x%1920<1440:s.rect(x+20,FY-92,440,14,'f4f0e4',3.4);s.rect(x+20,FY-50,440,10,'f4f0e4',3.);[s.rect(x+20+j*108,FY-104,14,104,'f4f0e4',3.) for j in range(5)]
    for i,(x,t,sb,c1) in enumerate(((1460,'CHIRINGUITO EL ERIZO','Pescaíto y puntos de sutura',('2a8ab0','fff4dc')),(5280,'HELADERÍA CEREBRO HELADO','Sabor a elegir, dolor garantizado',('e05a80','fff4dc')))):
        s.rect(x,190,620,FY-190,'c88a4a',4.);[s.line([(x,190+j*38),(x+620,190+j*38)],2.2) for j in range(1,12)];s.rect(x+40,300,540,190,'ffd890',3.6,em=.75);r=R(i)
        for j in range(6):s.oval(x+85+j*90,410,20,24,r.choice(['e0b090','a87048']),2.8,em=.75) if j%2 else [s.rect(x+60+j*90+k*17,330,12,56,r.choice(['2a7a3a','c03028','e0b030','f0f0f0']),2.,em=.75) for k in range(4)]
        s.rect(x+20,490,580,26,'8a5428',3.6);toldo(s,x-10,250,640,66,c1);cartel(s,x+40,120,540,92,t,'fff4dc','c0302a',sub=sb)
    for i,x in enumerate(range(240,W,610)):
        if not(1300<x<2200 or 5100<x<6000):palmera(s,x,FY+2,570,1.1)
    for x in(560,2360,3500,4560,6300,7400):farola(s,x,FY+4,540,False)
    for x in(820,2700,3900,6500):banco(s,x,FY+4,c='2a7a9a')
    for x in(2240,2460,6060):mesa(s,x,FY+22);silla(s,x-110,FY+22,'2a8ab0');silla(s,x+110,FY+22,'2a8ab0',-1)
    for x in(1180,3240,4860,7100):papelera(s,x,FY+4)
    cartel(s,3060,380,260,84,'PLAYA','2a8ab0','ffffff',sub='Medusas: hoy sí');s.line([(3190,464),(3190,FY)],9);s.poly([(4200,FY),(4230,FY-300),(4290,FY-300),(4320,FY)],'f4f0e4',3.4);s.rect(4180,FY-420,160,120,'e84a3a',3.6);s.text('SOCORRO',4260,FY-346,36,'b','ffffff',4)
    sombras(s,range(-100,W,620),200,1.2);main=s.finish(amb='b48cb8',amb2='a07ab0',sun='ffb878',sk=.62,fy=FY,sat=1.12,emk=.85,bloom=.3);capas(7,c,mid,main)
# ============================================================== 8. BARRIO RESIDENCIAL (mediodia de levante)
def f8():
    c=cielo(2496,720,['3a90c8','7ac0dc','d8e8d0','f0e0b0'],clouds=[(400,200,620,'ffffff','c8dce0'),(1500,260,800,'ffffff','c8dce0')]).finish(amb='ffffff',sk=0,bloom=0,grain=.02,opaque=True)
    m=Lienzo(MW,1080,17);m.poly([(-10,420),(500,250),(1100,180),(1700,260),(2500,220),(3300,300),(4000,240),(4620,340),(4620,700),(-10,700)],'9a9a88',3.);r=R(8);x=0
    for row in(0,1):
        x=-60*row
        while x<MW:w=r.choice([210,250,300]);edificio(m,x,520+row*140,w,r.choice([2,3,3]),r.choice(['f0a878','f4e0b0','a8d0d8','f0b8b8','d8e0a8','fff4e0','c8b0d8']),fh=88,style='liso',shop=False,on=.05,shut=r.choice([None,'2a7a5a','2a5a9a','8a4a2a']));m.oval(x+w*.6,520+row*140-r.choice([200,280]),26,30,'c8d0d8',2.6) if r.random()<.35 else None;x+=w-6
    mid=m.finish(amb='b0b8d0',sun='fff0c8',sk=.5)
    s=Lienzo(W,1080,18);suelo(s,FY,'losa','c8b8a0','a89888');s.b.save();s.b.clipRect(skia.Rect.MakeLTRB(0,860,W,1080));suelo(s,860,'asfalto','7a7478');s.b.restore();bordillo(s,836,26)
    H=['f0a070','a8d8d0','f8e8c0','f0a8b0','b8c8f0','e8d080','fff0dc','d8a0c8'];x=0;i=0
    while x<W:
        w=[560,480,620,520][i%4];q=H[i%8];gap=i%4==3
        pared(s,x,30+(i%3)*30,w,FY-30-(i%3)*30,q);s.rect(x-6,20+(i%3)*30,w+12,18,'f4ead2',3.4);puerta(s,x+44,FY-326,118,326,['2a5a9a','2a7a5a','8a3a2a','5a3420'][i%4],[0,.5][i%2],'f4ead2',i*2+3)
        ventana(s,x+w*.56,FY-300,110,150,frame='f4ead2',glass='2c4a60',shut=['2a7a5a','2a5a9a','8a4a2a'][i%3]);reja(s,x+w*.56-8,FY-300,126,150,18);ventana(s,x+70,90,90,130,frame='f4ead2',shut=None);ventana(s,x+w*.58,90,90,130,frame='f4ead2',arch=.3);reja(s,x+w*.58-40,176,170,66,16);maceta(s,x+w*.58+45,176,.6,'e04870')
        if i%3==0:s.rect(x+w*.30,120,86,60,'d8dce0',3.);s.oval(x+w*.30+34,150,22,22,'8a9098',2.6)
        if i%4==1:graf(s,['¡PÁGAME!','EL CASERO VIGILA','SE ALQUILA ALMA','AY MI LUMBAGO'][i//4%4],x+w*.5,FY-24,46,'e04a50')
        s.shade([(x,38+(i%3)*30),(x+w,38+(i%3)*30),(x+w,58+(i%3)*30),(x,80+(i%3)*30)],.42);s.cast([(x+w,FY),(x+w,120),(x+w-80,210),(x+w-80,FY)],.5);x+=w
        if gap:tendal(s,x,x+330,200);tendal(s,x,x+330,330);palmera(s,x+170,FY,470,.9);x+=330
        i+=1
    r=R(6)
    for x in(300,2700,5200):s.poly([(x,FY),(x+200,FY),(x+200,FY-60),(x+134,FY-60),(x+134,FY-30),(x,FY-30)],'d0c4b0',3.4)
    for x in(900,2100,3500,4700,6300,7300):maceta(s,x,FY+6,1.2,r.choice(['e04870','f0b030','d060d0','f0f0f0']))
    for x in(1300,3900,6700):s.rect(x,FY-150,96,150,'3a8a5a',3.6);s.rect(x-6,FY-166,108,22,'2a6a44',3.4);s.text('VIDRIO',x+48,FY-80,26,'o','ffffff')
    for x in(1700,4300,7000):silla(s,x,FY+30,'f4f0e4');silla(s,x+120,FY+30,'f4f0e4',-1);mesa(s,x+60,FY+32,'f4f0e4')
    cables(s,-20,W+20,30,3);coche(s,3000,FY+60,'e8e4da',.9);coche(s,5700,FY+60,'3a7ac0',.9)
    sombras(s,range(100,W,1000),380,.7);main=s.finish(amb='a8a8c8',amb2='9a98bc',sun='ffeab8',sk=.62,fy=FY,sat=1.12);capas(8,c,mid,main)
# ============================================================== 9. EL TERRITORIO DE HASSAN (callejon nocturno con lluvia)
def f9():
    c=cielo(2496,720,['140a1e','32102e','6a1a34','a83a30'],stars=20,clouds=[(500,300,900,'4a1430','2c0c24'),(1700,240,900,'4a1430','2c0c24')]).finish(amb='ffffff',sk=0,bloom=0,grain=.02,opaque=True)
    m=Lienzo(MW,1080,19);x=0;r=R(19)
    while x<MW:w=r.choice([300,380,460]);edificio(m,x,640,w,r.choice([4,5,6]),r.choice(['5a3a4a','4a3a5a','6a4a44']),fh=104,style=r.choice(['liso','mod']),on=.4,shop=False);x+=w+2
    for x in(420,2050,3700):neonrot(m,x,110,420,170,'HASSAN','ff3040')
    mid=m.finish(amb='4a3460',sk=0,bloom=.8)
    s=Lienzo(W,1080,20);suelo(s,FY,'adoquin','564a5e','3a3448')
    x=0;i=0
    while x<W:
        w=[900,760,840,700][i%4];q=['6a3c3c','4a3c58','5c4a3c','3c4a58'][i%4];s.rect(x,0,w,FY,q,3.6);r=R(i)
        for yy in range(0,FY,30):
            for xx in range(0,w,74):
                if r.random()<.5:s.rect(x+xx+(yy//30%2)*37+2,yy+2,68,25,mix(q,r.choice(['8a5a4a','2a2030','a07060']),r.uniform(.1,.4)),1.8,.8) if xx+(yy//30%2)*37+70<w else None
        k=i%5
        if k==0:
            s.rect(x+120,210,520,FY-210,'20182a',4.);[s.line([(x+124,230+j*21),(x+636,230+j*21)],3,'4a4258') for j in range(20)];graf(s,'HASSAN',x+380,470,170,'ff3a4a',-5);neonrot(s,x+140,50,480,130,'CLUB HASSAN','ff3040')
        elif k==1:
            puerta(s,x+80,FY-340,150,340,'7a1a28',0,'c89030');s.tube([(x+58,FY),(x+58,FY-366),(x+252,FY-366),(x+252,FY)],'ffb020',6,.5);neonrot(s,x+320,170,360,120,'BILLAR','40ff90');escaparate(s,x+330,340,340,220,'ff9a50','bar')
        elif k==2:
            s.poly([(x+100,60),(x+720,60),(x+740,80),(x+740,430),(x+80,430),(x+80,80)],'1c1424',4.);s.oval(x+260,270,92,112,'bd8a5e',4.);s.poly([(x+160,240),(x+170,150),(x+262,120),(x+352,156),(x+360,250),(x+330,190),(x+200,190)],'120c14',3.4);s.poly([(x+186,300),(x+260,400),(x+334,300),(x+300,330),(x+220,330)],'120c14',3.);[s.rect(x+q,240,56,26,'0c0a10',3.) for q in(196,268)];s.line([(x+250,248),(x+272,248)],6);s.poly([(x+226,334),(x+296,326),(x+280,350),(x+240,352)],'fffaf0',2.6);s.text('HASSAN',x+560,200,110,'b','ffd040',9);s.text('ES EL MEJOR',x+560,270,52,'b','ffffff',6);s.text('firmado: Hassan',x+560,340,42,'l','ff8090',4);[s.light(x+q,70,300,'ffd890',.6) for q in(180,420,660)]
        elif k==3:
            s.rect(x+60,FY-190,250,190,'2c5444',4.);s.rect(x+46,FY-220,278,34,'20402f',4.);[s.line([(x+90+j*46,FY-170),(x+90+j*46,FY-14)],3) for j in range(5)];graf(s,'TÉ O MUERTE',x+480,360,84,'40d0c0',-7);[s.line([(x+400,120+j*70),(x+640,120+j*70)],8,(.16,.13,.2)) for j in range(6)];[s.line([(x+q,100),(x+q,520)],9,(.16,.13,.2)) for q in(400,640)]
        else:
            [ventana(s,x+80+j*190,120,110,180,frame='7a6a70',on='ff8040' if j%2 else None,glass='241c34') for j in range(3)];tendal(s,x+40,x+w-40,340);neonrot(s,x+200,430,260,100,'ABIERTO','ff60c0')
        s.shade([(x+w-60,0),(x+w,0),(x+w,FY),(x+w-60,FY)],.45);s.hatch(x+w-150,0,92,FY,14,.8,.4);x+=w;i+=1
    for x in(700,2300,3950,5400,7000):farola(s,x,FY+12,540,True,'ffb060',.75)
    for i in range(18):x=90+i*430;q=['ff4050','ffb040','40e0a0'][i%3];charco(s,x,FY+90+(i*113%280),260,q);s.light(x,FY+90+(i*113%280),230,q,.55,.4)
    for x in(1620,3300,6120):[s.rect(x+q,FY-w,h,g,'9a6c3c',3.4) for q,w,h,g in((0,90,120,90),(130,70,90,70),(30,160,100,70))]
    for x in(2900,4700,6900):s.oval(x,FY-6,48,14,'3a3a40',3.);s.poly([(x-46,FY-6),(x-40,FY-130),(x+40,FY-130),(x+46,FY-6)],'8a4a28',3.4);[s.line([(x-44,FY-q),(x+44,FY-q)],5) for q in(40,90)];s.poly([(x-34,FY-126),(x-20,FY-190),(x-6,FY-150),(x+6,FY-214),(x+18,FY-156),(x+34,FY-126)],'ff9020',2.6,em=1.);s.poly([(x-16,FY-126),(x,FY-176),(x+16,FY-126)],'ffe060',0,em=1.);s.light(x,FY-150,420,'ff8020',1.)
    cables(s,-20,W+20,10,5);main=s.finish(amb='7c6090',amb2='9080b4',sk=0,bloom=.85,fy=FY,sat=1.15);capas(9,c,mid,main)
# ============================================================== 10. LA TETERIA (interior)
def f10():
    w10=W;c=cielo(2496,720,['1a1040','3a1a50','5a2a50','7a3a40'],stars=60).finish(amb='ffffff',sk=0,bloom=0,opaque=True);m=Lienzo(MW,1080,21)
    m.rect(-10,0,MW+20,700,'8a3a34',0,0);r=R(3)
    for i in range(16):x=i*300;arco(m,x+50,640,200,440,'d8a860','3a1a2a');farolillo(m,x+150,250,['ffb040','ff6040','40d0c0'][i%3],.8);m.rect(x+90,560,120,80,'2a7a7a' if i%2 else 'a83a4a',3.);m.rect(x+80,530,140,34,'d8a030',3.)
    mid=m.finish(amb='7a5a78',sk=0,bloom=.7);s=Lienzo(W,1080,22);suelo(s,FY,'damero','b8885c','6a3a34')
    def zel(x,y,w,h): # alicatado
        s.rect(x,y,w,h,'e8dcc0',3.);q=46
        for i in range(int(w/q)):
            for j in range(int(h/q)):
                X=x+(i+.5)*q;Y=y+(j+.5)*q;P=[(X+(20 if t%2==0 else 9)*math.cos(t*math.pi/8),Y+(20 if t%2==0 else 9)*math.sin(t*math.pi/8)) for t in range(16)];s.poly(P,['1c6a8a','1f8a6a','c8842a'][(i+j)%3],1.8,0);s.oval(X,Y,5,5,'f4ead2',0)
    x=0;i=0
    while x<W:
        if x<1500: # calle de la teteria
            if i==0:
                tienda(s,0,760,'b87a5a','BAR LA RESACA','Abrimos cuando podemos','bar','ffb060',('8a2a3a','f4e0c0'),neon=None,trim='d8c0a8');x=760;i+=1;continue
            pared(s,x,0,840,FY,'e0b888');s.rect(x,230,840,60,'1c6a6a',4.);zel(x+30,FY-150,780,150)
            q=[(x+250,FY),(x+250,330),(x+236,300),(x+270,250)]+[(x+420-150*math.cos(t*math.pi/10),250-110*math.sin(t*math.pi/10)) for t in range(1,10)]+[(x+570,250),(x+604,300),(x+590,330),(x+590,FY)];s.poly(q,'3a1a24',5.);s.light(x+420,430,480,'ffb050',1.);cartel(s,x+150,20,540,120,'TETERÍA EL DESTINO','1c4a4a','ffd860',sub='Té moruno desde antes de que nacieras');[farolillo(s,x+z,330,'ffb040',1.1) for z in(140,700)];neonrot(s,x+610,360,190,100,'ABIERTO','40ff90');x+=840;i+=1;continue
        k=i%3;pared(s,x,0,1240,FY,['b8543c','c8784a','a84a44'][k],0,0);zel(x,FY-210,1240,210);s.rect(x,FY-228,1240,20,'5a2c1c',3.4);s.rect(x,0,1240,60,'6a341c',4.);[s.rect(x+j*62,60,34,26,'8a4a28',2.6) for j in range(20)]
        for j in range(2):
            X=x+130+j*560;q=[(X,FY-228),(X,300),(X-16,270),(X+20,220)]+[(X+170-150*math.cos(t*math.pi/10),220-100*math.sin(t*math.pi/10)) for t in range(1,10)]+[(X+320,220),(X+356,270),(X+340,300),(X+340,FY-228)];s.poly(q,'2a1428',5.);s.poly([(a+(X+170-a)*.07,b+(330-b)*.05) for a,b in q],['24184a','3a1a2a'][j],3.)
            if j==0:
                for a in range(3):s.rect(X+22,150+90*a+60,296,12,'8a5428',3.);[s.poly([(X+50+b*62-15,210+90*a),(X+50+b*62+15,210+90*a),(X+50+b*62+19,190+90*a),(X+50+b*62+6,170+90*a),(X+50+b*62-6,170+90*a),(X+50+b*62-19,190+90*a)],['d8dce4','e0b040','c87040'][(a+b)%3],2.4) for b in range(5)]
            else:s.oval(X+170,250,70,70,'d8a030',4.);[s.line([(X+170,250),(X+170+66*math.cos(a*.785),250+66*math.sin(a*.785))],4) for a in range(8)];s.oval(X+170,250,30,30,'1c6a6a',3.)
        s.rect(x+40,FY-110,420,60,['2a7a7a','a83a5a','d8902a'][k],4.);s.rect(x+20,FY-56,460,60,dk(['2a7a7a','a83a5a','d8902a'][k],.8),4.);[s.poly([(x+60+b*100,FY-108),(x+136+b*100,FY-116),(x+144+b*100,FY-56),(x+56+b*100,FY-54)],['e8b030','c83a3a','3a9a8a','f0e0c0'][(b+k)%4],3.4) for b in range(4)]
        mesa(s,x+620,FY+20,'c8842a');[s.poly([(x+q-40,FY+22),(x+q+40,FY+22),(x+q+44,FY-26),(x+q-44,FY-26)],'a83a3a',3.4) for q in(520,720)]
        s.rect(x+880,FY-190,300,192,'7a4424',4.);s.rect(x+866,FY-206,328,24,'a8663a',4.);[s.poly([(x+910+b*66-20,FY-206),(x+910+b*66+20,FY-206),(x+910+b*66+24,FY-232),(x+910+b*66+8,FY-258),(x+910+b*66-8,FY-258),(x+910+b*66-24,FY-232)],['d8dce4','e0b040'][b%2],3.) for b in range(4)]
        [farolillo(s,x+z,150+(z%3)*24,['ffb040','ff7040','40d8c8','ffd860'][(z//200+k)%4],1.15) for z in(60,320,580,840,1100)];poster(s,x+1190,300,30,40,'TÉ','') if 0 else None;x+=1240;i+=1
    r=R(12)
    for i in range(9):x=1750+i*700;P=lambda a,b:(x+a+b*.62,FY+90+b);s.poly([P(0,0),P(420,0),P(420,170),P(0,170)],['a8283a','1c5a6a','8a4a1c'][i%3],4.);s.poly([P(30,16),P(390,16),P(390,154),P(30,154)],None,3.);[s.poly([P(60+j*62,85),P(85+j*62,40),P(110+j*62,85),P(85+j*62,130)],['e8b040','f4e0c0','d8604a'][j%3],2.4) for j in range(5)];s.light(x+200,FY+170,380,'ffb050',.35,.45)
    main=s.finish(amb='846888',amb2='74587e',sk=0,bloom=.65,fy=FY,sat=1.12);capas(10,c,mid,main)
if __name__=='__main__':
    import time
    for n in sys.argv[1:]:
        t=time.time();globals()['f'+n]();print('fase',n,round(time.time()-t,1),flush=True)
