"""Diez escenarios de Melilla + azotea del Casero. Uso: stages.py id... -> game/fondos/<id>_{c,l,m,n,o,f}.png y <id>.json"""
import sys,os,json,time
from kit3d import *
import kit3d as K,pix,cv2
OUT='/home/user/Paella/melilla-alpha/game/fondos/';TMP='/opt/m/st/'
class St:
    def __init__(s,n,k,amb,ak,sky,seed=7):
        reset(amb,ak,seed);s.n=n;s.k=dict(c=.03,**k);s.g={l:G(l) for l in k};s.sky=sky;s.gl=[];s.an=[];s.floor=G('f');s.grade=dict(sat=1.08,con=1.08);s.haze={}
    def y(s,l):return yy(s.k[l])
    def px(s,l,x,z):k=s.k[l]*FPX;return round(W/2+x*k,1),round(HOR+(1-z)*k,1)
    def luz(s,l,x,y,z,c,e,r=60,fl=0):
        k=F/y;s.gl.append([l,round(W/2+x*k),round(HOR+(1-z)*k),r,c,fl]);lamp(x,y-.5,z,c,e)
def suelo(s,fn,y1):s.y1=y1;fn(s.floor)
def ajedrez(a,b,sz=1.,y0=4.2,y1=16,x=26,diag=False,j=.06,bor=None):
    def f(g):
        g.quad([(-60,3,-.01),(60,3,-.01),(60,120,-.01),(-60,120,-.01)],dk(a,.7))
        for i in range(int(-x/sz),int(x/sz)):
            for q in range(int((y1-y0)/sz)+1):
                c=dk(a if (i+q)%2 else b,1+R.uniform(-j,j));X=i*sz;Y=y0+q*sz;e=sz*.03
                if diag:
                    m=sz/2*.97;g.quad([(X+sz/2,Y,0),(X+sz/2+m,Y+sz/2,0),(X+sz/2,Y+sz/2+m,0),(X+sz/2-m,Y+sz/2,0)],c)
                else:g.quad([(X+e,Y+e,0),(X+sz-e,Y+e,0),(X+sz-e,Y+sz-e,0),(X+e,Y+sz-e,0)],c)
    return f
def losas(c,sx=1.2,sy=.7,y0=4.2,y1=16,x=26,j=.14,gap=.04,tex=(3.,.1),moj=None):
    def f(g):
        g.quad([(-60,3,-.01),(60,3,-.01),(60,120,-.01),(-60,120,-.01)],dk(c,.45));q=0;Y=y0
        while Y<y1:
            X=-x+(q%2)*sx*.5
            while X<x:
                w=sx*R.uniform(.8,1.2);g.quad([(X+gap/2,Y+gap/2,0),(X+w-gap/2,Y+gap/2,0),(X+w-gap/2,Y+sy-gap/2,0),(X+gap/2,Y+sy-gap/2,0)],dk(c,1+R.uniform(-j,j)),0,tex);X+=w
            Y+=sy;q+=1
        if moj:
            for _ in range(22):
                X,Y,r=R.uniform(-9,9),R.uniform(5.2,y1-1),R.uniform(.4,1.3);P=[(X+r*1.3*R.uniform(.7,1.1)*math.cos(a*.52),Y+r*.7*R.uniform(.7,1.1)*math.sin(a*.52),.004) for a in range(12)];g.quad(P,R.choice(moj),.55)
    return f
def ferry(g,x,y,k=1.):
    g.M=Matrix.Translation((x,y,0))@Matrix.Scale(k,4);g.prism([(-32,0),(30,0),(37,7),(-33,7)],0,12,'20407a');g.prism([(-33,4),(35.,4),(37,8),(-33,8)],-.1,12,'f0f0f0')
    for i,(a,b) in enumerate(((-30,26),(-28,20),(-26,14))):g.box((a+b)/2,.5,8+i*3,b-a,10,3,'f4f4f8');[g.box(a+1.6+j*2.,.4,9+i*3,1.1,.1,1.2,'ffd890',1.6) for j in range(int((b-a-2)/2))]
    g.box(8,1,17,10,8,3.4,'f4f4f8');g.box(8,.9,18.2,9,.1,1.3,'203848');g.prism([(-18,17),(-11,17),(-12,25),(-17,25)],2,5,'d83028');g.box(-14.5,1.9,21,5.4,.1,1.6,'f0f0f0');g.off()
def grua(g,x,y,k=1.,c='e07a28'):
    g.M=Matrix.Translation((x,y,0))@Matrix.Scale(k,4)
    for q in(-5,5):g.tube([(q,0,0),(q*.6,0,22)],.5,c);g.tube([(q,8,0),(q*.6,8,22)],.5,c)
    for z in(5,11,17):g.tube([(-5+z*.1,0,z),(5-z*.1,0,z+4)],.25,c);g.box(0,0,z,10-z*.18,.5,.5,c)
    g.box(0,-1,22,9,10,4,dk(c,.9));g.box(2.4,-1.2,23,3,.2,2,'ffe0a0',2.);g.tube([(0,3,26),(0,3,36)],.6,c);g.tube([(-14,3,27),(34,3,36)],.6,c);g.tube([(0,3,36),(30,3,35.2)],.2,c);g.tube([(0,3,36),(-13,3,27.5)],.2,c);g.tube([(28,3,34.5),(28,3,18)],.14,'303038');g.box(28,2.5,16.5,1.4,1.4,1.6,'e8c030')
    for i in range(12):g.tube([(-12+i*3.6,3,27.4+i*.68),(-10.2+i*3.6,3,29.2+i*.62)],.18,c)
    g.off()
def contenedor(ly,g,x,y,z,c,t,w=6.,h=2.5):
    g.box(x,y,z,w,2.4,h,c);n=int(w/.3)
    for i in range(n):g.box(x-w/2+.2+i*(w-.3)/n,y-.07,z+.14,.13,.08,h-.28,dk(c,1.2))
    for q in(0,h-.14):g.box(x,y-.1,z+q,w,.1,.14,dk(c,.6))
    for q in(-1,1):g.box(x+q*(w/2-.07),y-.1,z,.14,.1,h,dk(c,.6))
    if t:g.box(x,y-.1,z+h*.32,w*.66,.06,h*.42,dk(c,.7));text(ly,t,x,y-.18,z+h*.53,.8,'f4f0e0','Oswald.ttf',wmax=w*.6)
def muralla(g,x,y,w,h,c='c8a070',d=3,alm=True,s=.62):
    g.box(x,y,0,w,d,h,c);z=0;q=0
    while z<h-.05:
        X=x-w/2-(q%2)*s*.7
        while X<x+w/2:
            b=s*R.uniform(1.2,2.);a0,a1=max(X,x-w/2),min(X+b,x+w/2)
            if a1-a0>.1:g.box((a0+a1)/2,y-.06*R.uniform(.4,1.6),z+.02,a1-a0-.05,.12,min(s,h-z)-.05,dk(c,R.uniform(.78,1.14)))
            X+=b
        z+=s;q+=1
    if alm:
        n=int(w/1.5)
        for i in range(n):g.box(x-w/2+(i+.5)*w/n,y-.1,h,.85,1.,.9,dk(c,1.05));g.box(x-w/2+(i+.5)*w/n,y-.18,h+.9,1.,1.15,.14,c)
        g.box(x,y-.2,h-.2,w+.1,.3,.2,dk(c,1.1))
def casa(ly,g,x,y,w,h,c,ps=1,puerta='2a5a9a',z='8a8a90',on=0,s=None,pers=None):
    g.box(x,y,0,w,7,h,c,0,(1.4,.1));g.box(x,y-.05,0,w,.1,.8,z);g.box(x,y-.12,h,w+.1,.4,.22,dk(c,1.15));g.box(x,y,h+.2,w,.2,.7,dk(c,.95));r=x-w/2+1.
    g.box(r,y-.08,0,1.25,.1,2.6,dk(c,1.2));g.box(r,y-.12,0,1.,.08,2.4,puerta);[g.box(r+a*.24,y-.15,b,.34,.04,.8,dk(puerta,.7)) for a in(-1,1) for b in(.3,1.35)];g.ball(r+.4,y-.16,1.15,.05,'e0b040',6)
    n=max(1,int((w-2)/1.9))
    for i in range(n):
        q=x-w/2+2.2+(i+.5)*(w-2.4)/n;li='ffd080' if R.random()<on else None;ventana(g,q,y,1.05,1.,1.35,'f4f0e4',on=li);[g.box(q+j*.17,y-.24,1.05,.03,.03,1.35,'202028') for j in range(-3,4)]
    for p in range(ps):
        for i in range(max(1,int(w/2.2))):q=x-w/2+(i+.5)*w/max(1,int(w/2.2));ventana(g,q,y,3.35+p*3,.95,1.9,'f4f0e4',on='ffd080' if R.random()<on else None,balcon=.6 if i%2==0 else 0,pers=pers)
    if s:g.box(x+.8,y-.14,2.75,min(2.6,w*.55),.08,.45,'f4ead2');text(ly,s,x+.8,y-.2,2.97,.34,'a02828',wmax=min(2.4,w*.5))
def ropa(g,x0,x1,y,z,n=8):
    g.tube([(x0,y,z),((x0+x1)/2,y,z-.18),(x1,y,z)],.02,'e0e0e0')
    for i in range(n):
        q=x0+(i+.5)*(x1-x0)/n;c=R.choice(['e84a4a','4a8ae0','f0f0f0','f0c040','58b070','d070b0','303848']);t=R.random()
        if t<.5:g.prism([(q-.3,z-.3),(q-.18,z-.12),(q+.18,z-.12),(q+.3,z-.3),(q+.18,z-.4),(q+.18,z-.95),(q-.18,z-.95),(q-.18,z-.4)],y,.04,c)
        else:g.prism([(q-.2,z-.12),(q+.2,z-.12),(q+.22,z-1.05),(q+.04,z-1.05),(q,z-.5),(q-.04,z-1.05),(q-.22,z-1.05)],y,.04,c)
def guirnalda(s,g,ly,x0,x1,y,z,n=12,cs=('ffd060','ff7a5a','7ad0ff','a0f080'),sag=.7,gl=True):
    P=[(x0+(x1-x0)*i/n,y,z-sag*math.sin(math.pi*i/n)) for i in range(n+1)];g.tube(P,.02,'20202a')
    for i,p in enumerate(P[1:-1]):
        c=cs[i%len(cs)];g.ball(p[0],y,p[2]-.12,.1,c,8,1.2,4.)
        if gl and i%2==0:a=s.px(ly,p[0],p[2]);s.gl.append([ly,a[0],a[1],16,c,1])
def sombrilla(g,x,y,c,k=1.):
    g.cyl(x,y,0,.04*k,2.5*k,'e0e0e0',6);n=12
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;r=1.5*k;g.quad([(x,y,2.6*k),(x+r*math.cos(a),y+r*math.sin(a),2.05*k),(x+r*math.cos(b),y+r*math.sin(b),2.05*k)],c if i%2 else 'f8f4ea')
def mesa(g,x,y,c='8a5a30',sillas='c83a30'):
    g.cyl(x,y,0,.05,.72,'404048',8);g.cyl(x,y,.72,.45,.05,c,16);g.cyl(x,y,0,.25,.04,'404048',10);g.cyl(x-.12,y,.77,.05,.14,'e8a030',8);g.cyl(x+.14,y-.08,.77,.05,.14,'e8a030',8)
    for q in(-1,1):
        X=x+q*.85;g.box(X,y-.2,.42,.42,.42,.05,sillas);g.box(X+q*.19,y-.2,.45,.05,.42,.5,sillas);[g.box(X+a*.17,y+b,0,.04,.04,.42,'404048') for a in(-1,1) for b in(-.18,.16)]
def tierra(g,c,z=-.02):g.quad([(-300,3,z),(300,3,z),(300,900,z),(-300,900,z)],c)
def plaza():
    s=St('plaza',dict(l=.045,m=.092,n=.42,o=.62),'90a0d8',.75,[(0,'2a6ad0'),(.35,'5a9ae8'),(.62,'b8d8f0'),(1,'f8ecd0')]);g=s.g['m'];y=s.y('m');tierra(g,'c8b090')
    # palacio: dos torres art deco, cuerpo central curvo
    C,T='ecd9b4','f8efdc';w=46;h=14.
    for i in range(23):
        a=(i-11)/11;x=a*23;d=-3.2*(1-a*a);g.box(x,y+d,0,2.2,10,h,C,0,(.4,.05));g.box(x-1.05,y+d-.3,0,.5,.6,h,T)
        if abs(a)>.27:
            for p in range(3):ventana(g,x,y+d,1.4+p*4.2,1.15,2.7,T,'35506a',arco=p==2,mold='d8c098')
        g.box(x,y+d-.5,h,2.3,1.,.6,T);g.box(x,y+d-.7,h+.6,2.4,1.2,.35,T);g.box(x,y+d-.2,h+.95,1.6,.5,.8,C)
    for q in(-1,1):
        x=q*8.2;Y=y-4.4;g.box(x,Y,0,5.4,6,20,C,0,(.4,.05));[g.box(x+j*2.5,Y-.35,0,.6,.5,20,T) for j in(-1,1)]
        for p in range(4):ventana(g,x,Y,1.6+p*4.3,1.7,2.9,T,'35506a',arco=p%2==1,mold='d8c098',balcon=.8 if p in(1,2) else 0)
        g.box(x,Y-.6,20,6.4,7,.7,T);g.box(x,Y,20.7,4.6,5,3.2,C);[g.arch(x+j*1.3,Y-.05,21,.9,2.4,'40506a',.06) for j in(-1,0,1)];g.box(x,Y-.4,23.9,5.2,5.6,.5,T);g.cyl(x,Y+2.4,24.4,2.,1.,T,12);g.ball(x,Y+2.4,25.2,1.9,'c86a38',14,1.05);g.cyl(x,Y+2.4,27,.12,3.2,'404048',6)
    g.box(0,y-4.6,0,11,5,16.4,C,0,(.4,.05));g.box(0,y-5,16.4,11.6,5.6,.7,T);g.prism([(-4,17),(4,17),(3,18.6),(1.4,20.2),(-1.4,20.2),(-3,18.6)],y-4.9,.6,T);g.cyl(0,y-5.1,18.4,1.1,.3,'f8f8f0',18,ax='y');g.box(0,y-5.25,18.4,.1,.1,.8,'202020');g.box(.25,y-5.25,18.36,.6,.1,.1,'202020')
    for i in(-1,0,1):g.arch(i*3.2,y-4.7,0,2.1,5.4,'5a3018',.1);ventana(g,i*3.2,y-4.6,7.2,1.6,3.2,T,'35506a',balcon=.8,mold='d8c098');ventana(g,i*3.2,y-4.6,12,1.5,2.6,T,'35506a',arco=True)
    g.cyl(0,y-3,20,.1,6,'c0c0c8',6);s.an.append(['bandera','m',*s.px('m',0,26)])
    for x in(-34,-28,28,34):palmera(g,x,y-7,11,1.9)
    [g.ball(x,y-9,.6,1.4,'3a7a38',8,.7,0,.15) for x in range(-44,45,3)]
    for q in(-1,1):modernista(g,q*46,y+6,22,3,'e0a878' if q<0 else 'c8b0d0')
    m=s.g['l'];montes(m,s.y('l'),16,'8aa0c0',-150,150,30,3);[m.box(x,s.y('l')-3-R.uniform(0,9),0,R.uniform(8,15),6,R.uniform(9,22),R.choice(['d8c8b8','c8b8b0','e0d0b8','b8b8c8'])) for x in range(-130,131,9)]
    n=s.g['n'];y=s.y('n')
    for i in range(-14,15):
        x=i*1.;[n.cyl(x+q*.33,y,.35,.09,.55,'f0e6d0',8,.06) for q in(-1,0,1)]
        if i%4==0:n.box(x+.5,y-.18,0,.5,.45,1.25,'f0e6d0');n.ball(x+.5,y,1.42,.22,'f0e6d0',10)
    n.box(0,y-.15,0,29,.4,.35,'e8dcc4');n.box(0,y-.17,.9,29,.42,.16,'f8f0dc')
    for x in(-9.5,-5.4,5.6,10.4):palmera(n,x,y+1.4,6.2+R.random(),1.05)
    X=2.2;n.cyl(X,y-2.2,0,1.9,.5,'e0d4c0',20);n.cyl(X,y-2.2,.42,1.75,.1,'5ab0e0',20,None,.5);n.cyl(X,y-2.2,.5,.2,1.,'e0d4c0',10);n.cyl(X,y-2.2,1.4,.2,.25,'e0d4c0',14,.8);s.an.append(['fuente','n',*s.px('n',X,1.7)])
    # quiosco de prensa
    X=-3.;n.cyl(X,y-1.6,0,1.05,2.5,'1f6a5a',8);n.box(X,y-2.72,1.,1.4,.1,1.1,'ffe0a0',1.);n.cyl(X,y-1.6,2.5,1.5,.75,'2a8a70',8,.2);n.ball(X,y-1.6,3.35,.16,'e0b040');[n.box(X-.55+i*.22,y-2.8,1.05,.18,.06,.26,R.choice(['e83a3a','3a7ae0','f0c030','f0f0f0'])) for i in range(6)];n.box(X,y-2.75,2.2,1.9,.08,.36,'f4ead2');text('n','PRENSA Y CHURROS',X,y-2.8,2.38,.27,'a02828')
    o=s.g['o'];y=s.y('o');[farola(o,x,y,3.4) for x in(-6.4,6.4)];[banco(o,x,y) for x in(-4.6,4.4)];[maceta(o,x,y-.2,1.2) for x in(-5.8,-3.3,3.2,5.7)]
    sun(48,-32,'fff0d0',4.2);suelo(s,ajedrez('d88a68','f0dcb8',.9,y1=s.y('n'),diag=False),s.y('n'));s.clouds=dict(col='fffaf0',shade='a8c4e8',y0=30,y1=230,seed=3);s.traf='m';return s
def avenida():
    s=St('avenida',dict(l=.09,m=.2,n=.45,o=.63),'a088c0',.7,[(0,'4a5ac0'),(.4,'c87ab0'),(.7,'f8a870'),(1,'ffe0a0')],11);n=s.g['n'];y=s.y('n')
    modernista(n,-10.2,y,8.4,2,'e8a868','f8ecd0',on=.25);modernista(n,-3.9,y+.2,4.2,2,'c8587a','f8e0d0',on=.3,nw=2);modernista(n,7.9,y,9.6,2,'8ab8a8','f4ead2',on=.25);modernista(n,15,y,4.6,2,'d8b858',on=.3)
    P=[(-12.2,4.,'6a2838','ZAPATERÍA EL CALLO',None,'caja'),(-8.1,4.1,'2a5048','JOYERÍA QUILATES',('2a6a50','f4ead2'),'te'),(-3.9,4.,'7a3a20','PASTELERÍA LA ONZA',('d85a7a','fff0e0'),'fruta'),(5.4,4.4,'28406a','ULTRAMARINOS 1909',('28508a','f4ead2'),'caja'),(10.1,4.6,'5a2a58','MODAS PERCHA',('c8302c','f4ead2'),'ropa'),(15,4,'2a3a30','ÓPTICA BIZCA',None,'caja')]
    for x,w,c,t,tl,k in P:tienda(n,'n',x,y-.05,w,c,t,tol=tl,things=k)
    # calle que se abre: chaflanes en fuga
    for q in(-1,1):
        n.M=Matrix.Translation((.9+q*2.45,y+.2,0))@Matrix.Rotation(q*-1.42,4,'Z');modernista(n,-q*7.6,0,15,2,'d8906a' if q<0 else 'b0a0d0',on=.4,rem=False);n.off()
    m=s.g['m'];y2=s.y('m');tierra(m,'c89078');modernista(m,2.2,y2,10,4,'f0d8a8','fff4e0',on=.5,nw=4);[palmera(m,x,y2-5,8,1.3) for x in(-3,7)];l=s.g['l'];[modernista(l,x,s.y('l'),18,4,R.choice(['d0a0a0','c8b0c8','e0b890']),rem=False,on=.3) for x in range(-60,61,19)]
    o=s.g['o'];y=s.y('o');[farola(o,x,y,3.5,on='ffd890') for x in(-6.6,1.4,6.8)];[s.luz('o',x+q*.55,y,3.65,'ffc870',30,34) for x in(-6.6,1.4,6.8) for q in(-1,1)];banco(o,-3.9,y);banco(o,4.2,y);[maceta(o,x,y,1.3) for x in(-5.4,-2.4,2.7,5.6)]
    [s.luz('n',x,yy(.45)-1.2,1.8,'ffd890',120,70) for x in(-8,-4,5.4,10)];sun(56,48,'ffb878',3.2);suelo(s,ajedrez('b06a5a','e8c8a0',.7,y1=s.y('n')),s.y('n'));s.clouds=dict(col='ffd8b0',shade='b86a98',y0=20,y1=260,seed=9);return s
def parque():
    s=St('parque',dict(l=.09,m=.22,n=.44,o=.64),'88b8b0',.75,[(0,'3a90e0'),(.5,'88c8f0'),(1,'e8f4d8')],5);l=s.g['l'];[modernista(l,x,s.y('l'),17,4,R.choice(['e8c8a0','d8b8b0','c8d0d0']),rem=True) for x in range(-60,61,18)]
    m=s.g['m'];y=s.y('m');tierra(m,'6a9a48');[arbol(m,x,y+R.uniform(0,6),7,4.2,R.choice(['2e7a3a','3a8a34','4a8a30']),n=22) for x in range(-24,25,6)];[palmera(m,x,y-1,10,1.5) for x in(-17,-9,9,17)]
    # templete de musica
    m.cyl(0,y-6,0,4.2,1.1,'e8dcc4',12);[m.cyl(3.7*math.cos(a*.785),y-6+3.7*math.sin(a*.785),1.1,.14,4.2,'2a5a4a',8) for a in range(8)];m.cyl(0,y-6,5.3,4.9,.4,'f0e8d8',12);m.cyl(0,y-6,5.7,4.8,2.2,'c85038',12,.6);m.ball(0,y-6,8.3,.5,'e0b040');[m.box(3.6*math.cos(a*.39+3.14),y-6+3.6*math.sin(a*.39+3.14),1.1,.1,.1,1.,'2a5a4a') for a in range(9)]
    n=s.g['n'];y=s.y('n')
    for x in range(-14,15):n.ball(x,y+.3,.42,.68,mx('2a6a30','5a9a38',R.random()),9,.85,0,.14)
    for x in(-10.4,-5.2,5.4,10.6):palmera(n,x,y+1,6.4,1.12,'5a9a3a','2a6a34');n.cyl(x,y+1,0,.7,.35,'c8b898',12)
    for x in(-7.8,8.1):arbol(n,x,y+2,5.4,2.6,'4a9a38',n=20)
    n.box(-2.1,y-.9,0,.34,.34,3.1,'e8dcc4');n.box(2.1,y-.9,0,.34,.34,3.1,'e8dcc4');[n.ball(q*2.1,y-.72,3.3,.26,'e8dcc4') for q in(-1,1)];n.tube([(-2,y-.75,3.),(-1,y-.75,3.55),(0,y-.75,3.75),(1,y-.75,3.55),(2,y-.75,3.)],.06,'2a3a34');text('n','PARQUE HERNÁNDEZ',0,y-.8,3.3,.44,'f0d070')
    n.box(-4.1,y-1.4,1.1,1.1,.08,.6,'f4ead2');n.box(-4.1,y-1.3,0,.08,.08,1.2,'604028');text('n','PROHIBIDO PISAR AL CÉSPED',-4.1,y-1.45,1.4,.2,'a02828',wmax=1.)
    o=s.g['o'];y=s.y('o');[banco(o,x,y,'3a7a4a') for x in(-5.2,-2.4,2.6,5.3)];[farola(o,x,y+.3,3.3,'1c3a30') for x in(-3.8,3.9)];[maceta(o,x,y,1.3) for x in(-6.6,6.6)]
    sun(38,-28,'fff8d8',4.4)
    def fl(g):
        losas('d89868',.5,.5,y1=s.y('n'),j=.1,gap=.02,tex=None)(g)
        for _ in range(150):
            X,Y=R.uniform(-13,13),R.uniform(5,14);r=R.uniform(.12,.5);g.quad([(X+r*math.cos(a)*1.4,Y+r*math.sin(a),.004) for a in range(6)],R.choice(['8a5a58','96645a','a87058']))
    suelo(s,fl,s.y('n'));s.clouds=dict(col='ffffff',shade='a0d0f0',y0=10,y1=200,seed=21);s.an.append(['pajaros','l',600,90]);return s
def vieja():
    s=St('vieja',dict(l=.05,m=.16,n=.44,o=.64),'4050a0',.55,[(0,'080c30'),(.5,'1c2a68'),(.8,'4a4a90'),(1,'9a6a90')],13);l=s.g['l'];tierra(l,'24407a');[l.box(R.uniform(-160,160),R.uniform(150,320),0,R.uniform(1,6),.4,.12,'8aa0e0',1.) for _ in range(160)];montes(l,s.y('l')+150,18,'20285a',-300,300,30,8)
    m=s.g['m'];y=s.y('m');muralla(m,-16,y,26,7,'8a7068',s=1.1);muralla(m,17,y+3,20,5,'80686a',s=1.1);m.cyl(-9,y-1,0,3.2,10,'94786a',16);[m.box(-9+3*math.cos(a*.52),y-1+3*math.sin(a*.52),10,.9,.9,1.1,'94786a') for a in range(12)]
    m.cyl(12,y+3,5,1.7,9,'e8dcc8',14,1.3);m.cyl(12,y+3,14,1.9,.4,'c0b0a0',14);m.cyl(12,y+3,14.4,.9,1.7,'fff0b0',10,None,5.);m.cyl(12,y+3,16.1,1.3,1.2,'a83828',12,.1);p=s.px('m',12,15.2);s.gl.append(['m',p[0],p[1],70,'fff0b0',0]);s.an.append(['faro','m',*p])
    for x,w,h,c in((-22,5,11,'c0b0b0'),(-17,4,12.5,'b09aa8'),(-3,4.5,7,'a898b0'),(20,6,9,'b8a8a8')):m.box(x,y+4,0,w,5,h,c);[m.box(x-w/2+1+j*1.4,y+3.9,h-2.4-k*2.6,.7,.1,1.2,'ffc868' if R.random()<.6 else '30385a',2.) for j in range(int(w/1.4)) for k in range(2)]
    n=s.g['n'];y=s.y('n');muralla(n,-9.6,y,9.2,5.4,'c09468');muralla(n,10.6,y,8.8,4.6,'b88c64')
    # puerta de Santiago
    muralla(n,-1.9,y-.8,6.2,7.6,'cc9e6c',d=3);[n.box(-1.9+2.15*math.cos(math.pi*i/14),y-1.05,2.35+2.15*math.sin(math.pi*i/14),.62,.3,.62,'e0b888') for i in range(15)];[n.box(-1.9+q*2.15,y-1.05,0,.62,.3,2.4,'e0b888') for q in(-1,1)];n.arch(-1.9,y-1.,0,3.8,4.3,'140e1c',.1)
    for i in range(7):n.box(-1.9-1.5+i*.5,y-1.12,2.3,.09,.06,2.,'2a2028')
    n.prism([(-2.7,6.9),(-1.1,6.9),(-1.1,5.9),(-1.9,5.2),(-2.7,5.9)],y-1.1,.2,'e8d0a0');n.prism([(-2.45,6.7),(-1.35,6.7),(-1.35,6.),(-1.9,5.5),(-2.45,6.)],y-1.16,.1,'a83030');text('n','✦',-1.9,y-1.3,6.2,.7,'f0d060')
    casa('n',n,4.,y+.4,4.4,3.7,'e8e0e0',1,'2a5a9a',on=.8);n.ball(13.6,y-.6,.6,.7,'2e5a34',8)
    for x,z in((-4.9,3.5),(1.1,3.5),(-9.5,3.),(7.4,3.),(12.4,3.)):n.box(x,y-1.25,z,.3,.3,.5,'ffcc60',5.);n.box(x,y-1.3,z+.5,.42,.4,.1,'20181c');s.luz('n',x,y-1.5,z+.2,'ffa040',160,60,2)
    for x in(-11.5,-7.2,9.3,13):
        for i in range(24):n.ball(x+R.uniform(-.5,.5),y-.2,4.9-abs(R.gauss(0,1.2)),.16,mx('1e5a30','4a8a38',R.random()),5)
    o=s.g['o'];y=s.y('o');[caja(o,x,y,z,.7,'8a5a34') for x,z in((-6.2,0),(-5.5,0),(-5.9,.7),(6.4,0))];o.cyl(5.5,y+.3,0,.36,1.,'7a4a28',14);[o.cyl(5.5,y+.3,q,.385,.07,'30282c',14) for q in(.1,.45,.85)];o.M=Matrix.Translation((3.6,y,0));o.tube([(0,0,.5),(1.5,0,.8)],.24,'30303c',12,r2=.17);[o.cyl(.4,q*.3-.06,.36,.36,.1,'6a4428',14,ax='y') for q in(-1,1)];o.off()
    sun(50,30,'8090ff',1.3);suelo(s,losas('8a7a88',.62,.42,y1=s.y('n')-.8,j=.2,gap=.07),s.y('n')-.8);s.moon=(860,70,26,'fff4d8');s.stars=True;s.clouds=dict(col='6070b0',shade='1c2458',y0=120,y1=280,seed=4);return s
def puerto():
    s=St('puerto',dict(l=.035,m=.12,n=.43,o=.64),'8090b8',.7,[(0,'24386a'),(.45,'6a6aa0'),(.72,'e8987a'),(1,'ffdca0')],17);l=s.g['l'];tierra(l,'4a6a90');montes(l,s.y('l')+150,34,'6a5a80',-420,420,24,12);[l.box(R.uniform(-240,240),R.uniform(130,330),0,R.uniform(1,8),.5,.15,'ffd8a0',.9) for _ in range(260)]
    m=s.g['m'];y=s.y('m');tierra(m,'3e5e84');[m.box(R.uniform(-40,40),R.uniform(24,58),.0,R.uniform(.4,2.4),.12,.03,R.choice(['ffd8a0','8ab0d8']),.8) for _ in range(300)];ferry(m,-10,y,.62);text('m','FERRY «SI LLEGA»',-11,y-.3,3.7,1.7,'20407a');grua(m,18,y-6,.62);grua(m,-32,y-4,.55,'d8a030')
    [m.box(4+i*3.4,y+8,0,.5,.5,5.,'6a5a50') for i in range(9)];m.box(18,y+7.6,5,32,2,1.4,'8a7060')
    n=s.g['n'];y=s.y('n');A=[('c84a28','MELISHIP'),('2a7a8a','VACÍO, CREO'),('3a8a4a','GARBANZOS'),('d8a030','NO SACUDIR'),('7a3a8a','ALQUILERES'),('2a4a8a','ATÚN S.A.'),('a83040','FRÁGIL (O NO)')]
    for i,(x,z,k) in enumerate(((-12,0,0),(-5.8,0,1),(-12.4,2.5,2),(-6.4,2.5,3),(7.4,0,4),(13.6,0,5),(7.9,2.5,6),(-11.6,5.,5),(14,2.5,1),(8.6,5,0))):contenedor('n',n,x,y+R.uniform(0,.3),z,*A[k])
    for x in(-2,.2,2.4):n.cyl(x,y-.6,0,.24,.42,'2a2a34',10,.18);n.cyl(x,y-.6,.4,.32,.14,'2a2a34',10)
    n.box(0,y-.3,0,40,.3,.22,'e0b030');[n.box(-13+i*.9,y-.32,0,.45,.05,.22,'202028') for i in range(30)]
    n.box(1.,y+3.,0,.5,.5,0.1,'303038');n.prism([(-1.6,-.6),(3.6,-.6),(4.2,.9),(-2.,.9)],y+1.6,2,'c83830');n.box(.4,y+1.9,.9,2.,1.4,1.4,'f4f4f0');n.box(.4,y+1.85,1.4,1.6,.1,.6,'28384a');n.tube([(1.8,y+2.4,.9),(1.8,y+2.4,3.6)],.05,'d0d0d0');text('n','LA PEPA III',1.,y+1.5,.35,.6,'f4f4f0')
    for x in(-3.1,4.):n.cyl(x,y-.2,0,.08,5.8,'50586a',8);n.box(x,y-.7,5.7,.9,.6,.16,'f8f0d0',4.);s.luz('n',x,y-.9,5.5,'ffe0a0',260,60)
    o=s.g['o'];y=s.y('o');[caja(o,x,y,z,.8) for x,z in((-6.6,0),(-5.7,0),(-6.2,.8),(6.2,0))];[o.cyl(x,y,0,.32,.95,c,14) for x,c in((5.2,'2a6a9a'),(4.4,'c04030'))];[o.cyl(x,y,z,.335,.05,'202830',14) for x in(5.2,4.4) for z in(.3,.62)];[o.tube([(-3.8+.5*math.cos(a*.5)*(1-j*.12),y+.5*math.sin(a*.5)*(1-j*.12),.08+j*.12) for a in range(13)],.07,'c8a870') for j in range(3)]
    sun(62,-60,'ffc080',3.4);suelo(s,losas('8a8a94',2.6,1.6,y1=s.y('n')-.4,j=.08,gap=.05,moj=['b08a88','7a86a8','c89a80']),s.y('n')-.4);s.clouds=dict(col='ffc890',shade='7a5a88',y0=60,y1=290,seed=14);s.an+=[['gaviotas','m',600,120]];return s
def paseo():
    s=St('paseo',dict(l=.03,m=.17,n=.44,o=.64),'b078a8',.75,[(0,'5a2a80'),(.35,'d04a78'),(.62,'ff8a50'),(.85,'ffd060'),(1,'fff0a0')],19);l=s.g['l'];tierra(l,'c85a78');[l.box(R.gauss(20,75),R.uniform(90,330),0,R.uniform(1,10),.6,.15,R.choice(['ffe080','ff9a60','ffd0a0']),1.6) for _ in range(420)];montes(l,s.y('l')+140,30,'70386a',-460,-60,18,6)
    m=s.g['m'];y=s.y('m');tierra(m,'c05c78');m.quad([(-80,18,.01),(80,18,.01),(80,33,.01),(-80,31,.01)],'f0b878');m.quad([(-80,31,.02),(80,33,.02),(80,34.2,.02),(-80,32.4,.02)],'fff0e0');[m.box(R.uniform(-45,45),R.uniform(36,90),.02,R.uniform(.5,4),.2,.04,R.choice(['ffd890','ff9870','a84870']),1.) for _ in range(300)]
    for i in range(9):sombrilla(m,-20+i*5+R.uniform(-1,1),26+R.uniform(-3,3),R.choice(['e83a3a','2a7ad0','f0b020','2a9a5a']),1.15)
    for x,c in((-14,'f4f4f0'),(9,'ffd8a0'),(26,'f4f4f0')):m.prism([(x-1.8,.2),(x+1.8,.2),(x+2.4,1),(x-2.2,1)],70,1,'7a3040');m.prism([(x,1.2),(x,8),(x+2.6,1.4)],70,.1,c);m.prism([(x-.2,1.2),(x-.2,7),(x-2,1.4)],70,.1,c)
    m.box(-7,24,0,1.4,1.4,2.6,'f0f0e8');m.box(-7,23.6,2.6,2.4,2.2,1.7,'d83a30');m.box(-7,23.4,4.3,2.8,2.6,.16,'f0f0e8');text('m','SOCORRO',-7,23.4,3.5,.7,'f8f8f0')
    n=s.g['n'];y=s.y('n');n.box(0,y,0,60,.5,.5,'f0dcc8');n.box(0,y,1.05,60,.12,.1,'f8f0e8');n.box(0,y,.75,60,.08,.06,'f8f0e8');[n.box(-14+i*1.1,y,.4,.12,.12,.75,'f8f0e8') for i in range(26)]
    for x in(-9.6,-4.2,4.4,9.8):palmera(n,x,y+.8,6.2+R.random()*.7,1.1,'6a7a30','3a4a30','8a5040')
    X=8.;n.box(X,y-1.6,0,5.4,2.4,1.1,'c87a40');[n.box(X-2.5+i*.36,y-1.64,0,.05,.05,1.1,'7a4420') for i in range(15)];n.box(X,y-1.7,1.1,5.7,1.,.1,'f0c890');n.box(X,y-.2,1.1,5.2,.1,2.2,'5a2a28');[n.cyl(X+q*2.6,y-1.6,1.1,.08,2.4,'7a4420',8) for q in(-1,1)];toldo(n,X,y-1.4,3.3,5.6,'2a8ab0','fff0d8',.6,.5);n.box(X,y-1.5,3.7,4.6,.12,.75,'f8ecd0');text('n','CHIRINGUITO EL ERIZO',X,y-1.6,4.08,.5,'b03040',wmax=4.2);[n.cyl(X-2+i*.42,y-.4,1.7,.07,.4,R.choice(['3a9a5a','e0a030','c84040','f0f0f0']),8,.03) for i in range(11)];s.luz('n',X,y-1.2,2.6,'ffc060',160,60)
    X=-7.;n.box(X,y-1.3,1.5,1.8,.1,.7,'2a6ab0');n.box(X,y-1.2,0,.1,.1,1.6,'404048');text('n','MAR »  LEVANTE: SÍ',X,y-1.4,1.85,.28,'f8f8f0',wmax=1.6)
    o=s.g['o'];y=s.y('o');[banco(o,x,y,'2a6ab0','f0f0f0') for x in(-4.8,3.2)];[farola(o,x,y+.2,3.4,'f0e8e0','fff0b0') for x in(-2.2,6.)];mesa(o,5.,y-.2,sillas='2a8ab0');sombrilla(o,-6.8,y,'e84a3a',.95)
    sun(70,152,'ffb070',3.);sun(55,30,'ffa080',1.1)
    def fl(g):
        g.quad([(-60,3,-.01),(60,3,-.01),(60,s.y('n')+.1,-.01),(-60,s.y('n')+.1,-.01)],'e8a890')
        for q in range(16):
            Y=4.4+q*.75;P=[(-20+i*.5,Y+.2*math.sin(i*.5*1.6+q*.8)) for i in range(81)]
            for a,b in zip(P,P[1:]):g.quad([(a[0],a[1],0),(b[0],b[1],0),(b[0],b[1]+.36,0),(a[0],a[1]+.36,0)],'a83a58' if q%2 else '6a3a78')
    suelo(s,fl,s.y('n'));s.moon=(700,238,44,'fff8c0');s.clouds=dict(col='ffb060',shade='a03878',y0=20,y1=210,seed=31);return s
def real():
    s=St('real',dict(l=.06,m=.18,n=.47,o=.64),'90a0c8',.75,[(0,'4a90d8'),(.5,'a8d0e8'),(1,'f8f0d8')],23);l=s.g['l'];montes(l,s.y('l')+20,30,'9a9080',-190,190,26,18);C=['f0e0c8','e8c0a0','c8dce8','f0c8c8','d8e8c8','f0dc98']
    [l.box(x+R.uniform(-2,2),s.y('l')-R.uniform(0,16),0,R.uniform(7,12),6,R.uniform(7,20),R.choice(C)) for x in range(-110,111,8)]
    m=s.g['m'];y=s.y('m');tierra(m,'a89c90');x=-28
    while x<28:
        w=R.uniform(4.5,7);casa('m',m,x+w/2,y+R.uniform(0,3),w,R.choice([6.6,9.6,9.4]),R.choice(C),R.choice([1,2]),R.choice(['2a7a4a','2a5a9a','a03830']))
        m.cyl(x+w*.7,y+2,9.2,.05,2,'404048',6);[m.box(x+w*.7,y+2,10.2+i*.3,1.2-i*.2,.04,.04,'404048') for i in range(3)];m.cyl(x+w*.3,y+1,9.3,.55,1.1,'3a6a9a',12);x+=w
    n=s.g['n'];y=s.y('n');L=[(-12.4,5.2,6.6,'f0b888','2a5a9a',None),(-7.4,4.6,6.2,'9ad0c8','c04030','BAR EL PENALTI'),(-2.9,4.2,6.9,'f4ead0','2a7a4a',None),(5.6,4.8,6.3,'e898a0','2a5a9a','PELUQUERÍA PELÁEZ'),(10.6,5,6.8,'c0c8f0','8a4a28',None),(15.2,4.,6.4,'f0d880','2a7a4a',None)]
    for x,w,h,c,p,t in L:casa('n',n,x,y,w,h,c,1,p,s=t,pers=R.choice(['2a7a4a','2a5a9a','8a4a28']))
    n.box(1.2,y+4,0,4,.3,3.,'d8c8b0',0,(1.5,.2));text('n','SE VENDE GOL',1.25,y+3.95,1.7,.62,'d83a5a',f='Bangers-Regular.ttf');palmera(n,1.6,y+6,7,1.1);ropa(n,-.7,3.1,y+1,4.9,7);ropa(n,-9.6,-5.2,y-.7,6.2,8);ropa(n,8.2,13,y-.7,6.3,8)
    for x in(-10.6,4.2,12.2):n.box(x,y-.35,4.9,.9,.35,.6,'e8e8e8');n.cyl(x-.15,y-.37,5.2,.22,.03,'50505a',12,ax='y')
    n.rot(-9.2,y-2.6,0);coche(n,'f0f0ec');n.rot(10.4,y-2.6,0);coche(n,'2a6ab8','furgo');n.off();text('n','REFORMAS «YA MAÑANA»',9.6,y-2.7,1.2,.3,'f8f0d0',wmax=2.4)
    o=s.g['o'];y=s.y('o');o.box(-6.,y-.3,0,1.3,.9,1.15,'3a8a4a');o.box(-6.,y-.35,1.15,1.4,1.,.14,'2a6a38');[o.cyl(-6.+q*.5,y-.3,0,.12,.12,'202020',8,ax='y') for q in(-1,1)];mesa(o,-3.6,y-.1,'f0f0f0','f0f0f0');mesa(o,4.4,y-.1,'f0f0f0','f0f0f0');[maceta(o,x,y,1.2) for x in(2.4,6.3)];o.ball(-2.,y-.3,.16,.16,'f0f0f0',10)
    sun(42,-40,'fff0d0',4.3)
    def fl(g):
        losas('c8b8a8',.6,.6,y0=11.4,y1=s.y('n'),j=.07)(g);g.quad([(-60,3,-.005),(60,3,-.005),(60,11.4,-.005),(-60,11.4,-.005)],'6a6a78',0,(4,.12));g.box(0,11.3,0,60,.22,.1,'d8ccc0')
        for i in range(-12,12):g.quad([(i*2.4,8.4,.002),(i*2.4+1.3,8.4,.002),(i*2.4+1.3,8.62,.002),(i*2.4,8.62,.002)],'f0ead8')
        g.cyl(1.4,6.4,-.1,.42,.104,'4a4a54',18);g.cyl(1.4,6.4,-.1,.34,.106,'5a5a66',18)
    suelo(s,fl,s.y('n'));s.clouds=dict(col='ffffff',shade='b0c8e0',y0=10,y1=180,seed=41);s.traf='o2';return s
def comercial():
    s=St('comercial',dict(l=.09,m=.22,n=.46,o=.64),'5038a0',.6,[(0,'0a0620'),(.6,'2a1250'),(1,'702a70')],29);l=s.g['l'];y=s.y('l')
    for x in range(-64,65,11):h=R.uniform(14,34);l.box(x,y+R.uniform(0,8),0,9.4,8,h,R.choice(['2a2050','3a2258','20284e']));[l.box(x-3.6+i*1.5,y-.1,2+j*3,.8,.1,1.4,R.choice(['ffd070','70c8ff','ff90c0']),2.) for i in range(6) for j in range(int(h/3)-1) if R.random()<.45]
    m=s.g['m'];y=s.y('m');tierra(m,'3a3058')
    for x,c in((-19,'3a2a60'),(-9.4,'2a2c60'),(9,'402858'),(18.6,'2a2858')):modernista(m,x,y,9,3,c,'6a5a90',on=.6,pers=None,orn='7a6aa0')
    for x,z,t,c in((-14,8,'HOTEL','ff4a90'),(12.6,9,'BINGO','40e0ff'),(0,5.6,'CINE','ffd040')):m.box(x,y-1.6,z-1.1,.35+len(t)*1.05,.3,2.2,'141020');text('m',t,x,y-1.8,z,1.7,c,'Bangers-Regular.ttf',3.);p=s.px('m',x,z);s.gl.append(['m',p[0],p[1],60,c,1])
    m.box(0,y+4,0,9,4,4.4,'1a1430');m.box(0,y+3.9,.6,7,.1,2.8,'ffd890',1.2)
    n=s.g['n'];y=s.y('n');P=[(-12.6,4.8,'BAZAR MIL Y PICO','ff4a7a','caja','ffe0a0'),(-7.6,4.8,'MÓVILES EL PANTALLAZO','40d8ff','te','c0f0ff'),(-2.7,4.6,'KEBAB CUM LAUDE','ffc030','fruta','ffd880'),(3.,4.6,'TELAS TITÁN','b070ff','ropa','ffd0ff'),(7.9,4.8,'ELECTRÓNICA CHISPAZO','50ffa0','caja','d0ffe0'),(12.9,4.8,'PERFUMES OLÉ','ff70d0','te','ffd0f0')]
    for x,w,t,c,k,on in P:
        n.box(x,y,0,w,5,8.6,R.choice(['3a2c5a','2e3058','44305a']),0,(1.,.12));tienda(n,'n',x,y-.06,w,'241a38',t,on,None,things=k,neon=c,em=1.5);[ventana(n,x+q*1.2,y,5.1,1.,1.7,'5a4a7a',on='ffd080' if R.random()<.5 else None,balcon=.4) for q in(-1,1)];s.luz('n',x,y-1.4,3.2,c,150,70,1);s.luz('n',x-.4,y-1.6,1.6,on,120,50)
        n.box(x,y-.3,3.95,w-.2,.06,.07,c,4.);n.box(x,y-.3,3.02,w-.2,.06,.05,c,4.)
    for i in range(3):n.tube([(-14,y-.6,6.6+i*.4),(0,y-.6,6.1+i*.4),(14,y-.6,6.7+i*.4)],.025,'100c18')
    n.box(.2,y-1.4,1.2,.9,.12,1.8,'101018');n.box(.2,y-1.45,1.3,.75,.06,1.6,'ff5a40',2.);text('n','¡LIQUIDO!',.2,y-1.6,2.3,.3,'fff0c0',em=3.,wmax=.7);text('n','(OTRA VEZ)',.2,y-1.6,1.8,.2,'fff0c0',em=3.,wmax=.7);n.box(.2,y-1.35,0,.12,.1,1.3,'303040')
    o=s.g['o'];y=s.y('o');[farola(o,x,y+.2,3.6,'181420','ffe0b0') for x in(-5.9,5.9)];[s.luz('o',x+q*.55,y,3.75,'ffd0a0',30,34) for x in(-5.9,5.9) for q in(-1,1)];[caja(o,x,y,z,.62,'c09058') for x,z in((-3.9,0),(-3.25,0),(-3.6,.62),(3.7,0))];o.box(2.9,y,0,.7,.6,1.7,'c82838');o.box(2.9,y-.05,.6,.54,.06,.95,'ffe8d0',2.);[o.box(2.72+i*.12,y-.09,.7+j*.3,.08,.04,.2,R.choice(['e83a3a','3ac060','3a80e0','f0c030'])) for i in range(4) for j in range(3)]
    sun(40,20,'6070ff',.9);suelo(s,losas('4a4266',1.1,.7,y1=s.y('n'),j=.12,gap=.04,moj=['ff4a90','40c8ff','ffb040','a060ff','40e0a0']),s.y('n'));s.stars=True;s.clouds=dict(col='6a3a88',shade='241048',y0=60,y1=280,seed=51);return s
def calles():
    s=St('calles',dict(l=.12,m=.24,n=.46,o=.66),'7060a0',.65,[(0,'101a50'),(.5,'4a3a88'),(.85,'d8705a'),(1,'ffb060')],37);C=['e8d0b0','e0a880','c8b8d0','d8c090','e8b8a8']
    l=s.g['l'];[casa('l',l,x,s.y('l')+R.uniform(0,3),6,R.uniform(8,13),R.choice(C),2,on=.7) for x in range(-40,41,6)];l.cyl(4,s.y('l')+4,0,2.2,17,'e0c8a0',4);l.cyl(4,s.y('l')+4,17,2.6,.8,'f0dcb8',4);l.cyl(4,s.y('l')+4,17.8,1.5,3,'e0c8a0',4);l.ball(4,s.y('l')+4,21.4,1.,'3a8a70',12)
    m=s.g['m'];y=s.y('m');tierra(m,'8a7480');[casa('m',m,x,y,5.6,8.4,R.choice(C),2,R.choice(['2a7a6a','2a5a9a','8a3a28']),on=.7) for x in(-20,-14,-8,8.4,14.4,20.4)];[ropa(m,-5,5.5,y+i*2,6.4+i*.8,9) for i in range(2)]
    n=s.g['n'];y=s.y('n')
    for x,c in((-12.6,'e0b088'),(-7.6,'d8c8b0'),(6.8,'e8c0a8'),(11.9,'c8c0d8')):casa('n',n,x,y,5,6.6,c,1,R.choice(['2a7a6a','2a5a9a','8a3a28']),on=.8)
    # casas laterales en fuga y arco del callejon
    for q in(-1,1):n.M=Matrix.Translation((-.4+q*3.7,y+.1,0))@Matrix.Rotation(q*-1.36,4,'Z');casa('n',n,q*4,0,8,7,'d8a878' if q<0 else 'c8b0a0',1,on=.9);n.off()
    n.box(-.4,y+1.4,4.6,8,1.2,3.2,'d8b890',0,(1.2,.1));n.prism([(-4.4,4.7)]+[(-.4+4*math.cos(math.pi*(1-i/12)),3.4+1.6*math.sin(math.pi*i/12)) for i in range(13)]+[(3.6,4.7)],y+1.4,1.2,'e8cca0');ventana(n,-.4,y+1.4,5.4,1.1,1.6,on='ffd080',balcon=.6,pers='2a7a6a')
    # puestos del zoco
    def puesto(x,c,tp):
        Y=y-1.6;[n.cyl(x+q*1.35,Y,0,.05,2.6,'6a4020',6) for q in(-1,1)];toldo(n,x,Y+.4,2.45,3.,c,'f8ecd0',1.1,.55);n.box(x,Y,0,2.8,.9,.85,'8a5a30');n.box(x,Y-.06,.72,2.9,.1,.16,c)
        for i in range(6):
            q=x-1.15+i*.46
            if tp==0:n.cyl(q,Y+.2,.85,.2,.12,'c8a070',10);n.cyl(q,Y+.2,.95,.19,.3,R.choice(['e8a020','c83a20','e8c840','7a8a30','a85a28']),10,.01)
            elif tp==1:[n.ball(q+j*.1,Y+.1+j*.1,.93+a*.12,.09,R.choice(['f08a20','e03a28','7ab03a','f0d040']),7) for j in(-1,0,1) for a in(0,1)]
            else:n.box(q,Y+.2,.85,.4,.3,.12*(1+i%3),R.choice(['c83a60','2a7ab0','e0a030','5a9a50','8a4aa0']));n.prism([(q-.2,2.4),(q+.2,2.4),(q+.2,1.45),(q-.2,1.45)],Y+.35,.03,R.choice(['c83a60','2a7ab0','e0a030','5a9a50','8a4aa0']))
        n.ball(x,Y+.1,2.2,.12,'ffd070',8,1.2,5.);s.luz('n',x,Y-.2,2.1,'ffb050',130,52,2)
    puesto(-9.8,'2a7a6a',0);puesto(-5.9,'c8402c',1);puesto(5.6,'2a5a9a',2);puesto(9.6,'c88a20',0)
    for i in range(3):guirnalda(s,n,'n',-13+i*8.5,-4.5+i*8.5,y-.9,5.6,13)
    o=s.g['o'];y=s.y('o')
    for x,c in((-6.2,'e8a020'),(-5.4,'c83a20'),(5.6,'7a8a30'),(6.4,'e8c840')):o.cyl(x,y,0,.32,.55,'c8a878',12,.38);o.cyl(x,y,.55,.35,.42,c,12,.02);[o.cyl(x,y,z,.36+z*.05,.04,'a88858',12) for z in(.2,.4)]
    for x in(-3.6,3.6):o.cyl(x,y+.2,0,.3,.7,'b86a40',12,.42);o.cyl(x,y+.2,.7,.42,.3,'b86a40',12,.2);o.cyl(x,y+.2,1.,.2,.12,'c87a50',12,.26)
    sun(60,-30,'a080ff',1.);suelo(s,losas('a08a88',.5,.36,y1=s.y('n'),j=.2,gap=.06),s.y('n'));s.stars=True;s.clouds=dict(col='c86a80',shade='3a2a70',y0=100,y1=290,seed=61);return s
def teteria():
    s=St('teteria',dict(m=.3,n=.46,o=.66),'a05840',.7,[(0,'200a10'),(1,'501a18')],43)
    m=s.g['m'];y=s.y('m');m.box(0,y,0,60,1,12,'8a3028',0,(1.,.14));[(m.arch(x,y-.1,0,2.6,5.4,'e0a850',.12),m.arch(x,y-.2,0,2.1,5.,'2a1030',.12),m.box(x,y-.3,1.6,1.7,.1,2.,'ffb050',.8),[m.box(x-.8+i*.4,y-.35,1.6,.06,.06,2.2,'8a5020') for i in range(5)]) for x in range(-16,17,4)]
    n=s.g['n'];y=s.y('n');Z=['1a6a8a','f0e0c0','c84a30','e0a830','2a8a60']
    def herr(x,w,h,c,Y,ri=None):
        r=w*.62;P=[(x-w/2,0),(x+w/2,0)]
        for i in range(17):a=-.35+(math.pi+.7)*i/16;P.append((x+r*math.cos(a),h-r+r*math.sin(a)))
        n.prism(P,Y,.12,c)
    # pared con tres grandes arcos de herradura
    W0='c87838'
    for x0,x1 in((-14,-8.9),(-4.3,-2.3),(2.3,4.3),(8.9,14)):n.box((x0+x1)/2,y,0,x1-x0,.6,9,W0,0,(1.4,.12))
    for cx in(-6.6,0,6.6):
        r=2.55
        for i in range(24):
            a0,a1=math.pi*i/24,math.pi*(i+1)/24;p,q=(cx+r*math.cos(a0),2.7+r*math.sin(a0)),(cx+r*math.cos(a1),2.7+r*math.sin(a1));n.prism([p,(p[0],9),(q[0],9),q],y,.6,W0,0,(1.4,.12))
        for i in range(21):
            a=-.25+(math.pi+.5)*i/20;x,z=cx+2.5*math.cos(a),2.7+2.5*math.sin(a);n.M=Matrix.Translation((x,y-.16,z))@Matrix.Rotation(-(a-math.pi/2),4,'Y');n.box(0,0,-.05,.42,.3,.62,'f0dcb0' if i%2 else 'a83828');n.off()
        for q in(-1,1):n.cyl(cx+q*2.32,y-.05,0,.2,1.9,'f0e4cc',12);n.box(cx+q*2.32,y-.35,1.9,.6,.6,.25,'e0b050');n.box(cx+q*2.32,y-.3,0,.56,.56,.22,'e0b050')
    n.box(0,y-.02,5.9,30,.06,.7,'1a4a5a');[n.prism([(x,5.95),(x+.28,6.25),(x,6.55),(x-.28,6.25)],y-.08,.05,Z[abs(int(x*2))%5]) for x in np.arange(-14,14,.62)];[n.box(0,y-.08,z,30,.08,.08,'e0b050') for z in(5.85,6.6)]
    for x0,x1 in((-14,-9.4),(-3.9,-2.7),(2.7,3.9),(9.4,14)):
        N=int((x1-x0)/.3)
        for i in range(N):
            for j in range(5):n.box(x0+(i+.5)*(x1-x0)/N,y-.06,j*.3,.28,.05,.28,Z[(i*2+j*3)%5]);n.box(x0+(i+.5)*(x1-x0)/N,y-.09,j*.3+.09,.1,.04,.1,Z[(i+j)%5])
        n.box((x0+x1)/2,y-.1,1.5,x1-x0,.1,.1,'e0b050')
    for x in(-11.6,11.6):
        for k in range(3):n.box(x,y-.4,2.1+k*.75,3.2,.4,.07,'5a3018');[(n.ball(x-1.3+i*.44,y-.25,2.32+k*.75,.14,c:=R.choice(['d8dee8','e0b040','b87333']),10),n.cyl(x-1.3+i*.44,y-.25,2.44+k*.75,.05,.12,c,6,.01)) for i in range(7)]
    text('n','TETERÍA EL ÚLTIMO SORBO',0,y-.25,5.3+1.7,.0001 or .8,'ffd070')
    n.box(0,y-.3,6.75,7.2,.1,.95,'3a1420');text('n','EL ÚLTIMO SORBO',0,y-.4,7.22,.8,'ffd070',em=1.6)
    for x,c,z in((-9.2,'ff9a40',4.6),(-6.6,'40d0d0',4.9),(-3.3,'ff5a50',4.4),(0,'ffc040',4.9),(3.3,'70d060',4.4),(6.6,'ff70a0',4.9),(9.2,'ff9a40',4.6)):
        Y=y-1.3;n.tube([(x,Y,9),(x,Y,z+.5)],.02,'30181c');n.cyl(x,Y,z+.2,.26,.3,c,8,.08,3.);n.cyl(x,Y,z-.25,.1,.45,c,8,.26,3.);n.cyl(x,Y,z+.17,.28,.06,'e0b050',8);n.cyl(x,Y,z+.48,.1,.1,'e0b050',8);s.luz('n',x,Y-.2,z,c,150,56,2)
    o=s.g['o'];y=s.y('o')
    for x,c in((-5.2,'a83050'),(5.2,'2a6a7a')):
        o.box(x,y+.2,0,3.,.8,.42,c);[o.box(x-1.2+i*.8,y+.5,.42,.74,.28,.5,R.choice(['e0a030','c84a30','2a8a60','8a3a80'])) for i in range(4)];o.box(x,y+.15,.36,3.1,.05,.08,'e0b050')
    for x in(-2.6,2.6):
        o.cyl(x,y,0,.3,.42,'6a3a1c',8,.24);o.cyl(x,y,.42,.62,.06,'e0b050',18);o.ball(x,y,.66,.17,'dfe4ee',12);o.cyl(x,y,.8,.07,.14,'dfe4ee',8,.01);o.tube([(x+.14,y,.62),(x+.34,y,.8)],.035,'dfe4ee',6);[o.cyl(x+q,y-.2,.48,.05,.14,'e0902a',8,.06,.5) for q in(-.38,-.24,.3)];p=s.px('o',x,1.);s.an.append(['vapor','o',*p])
    lamp(0,3,5,'ffd0a0',500);lamp(-6,6,4.5,'ffb080',300);lamp(6,6,4.5,'ffb080',300)
    def fl(g):
        ajedrez('5a2420','c89060',.62,y1=s.y('n')+3,j=.05)(g)
        for x,c in((-5.6,'a82838'),(0,'1a5a70'),(5.6,'a82838')):
            for k,(w,d,q) in enumerate(((4.6,3.2,'e0b050'),(4.4,3.,c),(3.6,2.3,'f0d8a0'),(3.4,2.1,dk(c,.7)))):g.quad([(x-w/2,8.8-d/2,.004+k*.003),(x+w/2,8.8-d/2,.004+k*.003),(x+w/2,8.8+d/2,.004+k*.003),(x-w/2,8.8+d/2,.004+k*.003)],q)
            for i in range(5):X=x-1.36+i*.68;g.quad([(X,8.1,.02),(X+.3,8.8,.02),(X,9.5,.02),(X-.3,8.8,.02)],['e0a030','f0e0c0'][i%2])
    suelo(s,fl,s.y('n'));s.clouds=None;return s
def azotea():
    s=St('azotea',dict(l=.05,m=.13,n=.42,o=.64),'5040a0',.6,[(0,'14041c'),(.45,'5a1040'),(.75,'c83038'),(1,'ffa040')],47);l=s.g['l'];y=s.y('l');tierra(l,'5a2048');montes(l,y+140,26,'3a1040',-300,300,24,33)
    for x in range(-120,121,9):h=R.uniform(6,24);l.box(x,y+R.uniform(-8,10),-6,R.uniform(6,9),6,h+6,R.choice(['4a2050','5a2850','3a1c48']));[l.box(x-2.4+i*1.6,y-8.2,h*j/6,.7,.1,.9,'ffc060',2.4) for i in range(4) for j in range(1,6) if R.random()<.35]
    m=s.g['m'];y=s.y('m')
    for x,h,w in((-30,7,9),(-20,5,8),(-10,8,9),(1,4.6,9),(12,7.4,10),(23,5.4,9),(33,8.4,9)):modernista(m,x,y+R.uniform(0,4),w,1,R.choice(['8a4058','6a3a68','a05848']),'d8907a',base=h-3.5,on=.5,orn='c07a70')
    n=s.g['n'];y=s.y('n');n.box(0,y,0,40,.5,1.1,'c88a78',0,(1.4,.1));n.box(0,y-.08,1.1,40,.66,.14,'e8b098');[(n.box(x,y-.12,0,.7,.7,1.5,'d89a84'),n.ball(x,y+.2,1.75,.3,'d89a84',10)) for x in range(-12,13,4)]
    n.box(-8.4,y-1.2,0,4.6,3,3.4,'a86a68',0,(1.4,.1));n.box(-8.4,y-1.3,3.4,5,3.2,.2,'d89a84');n.box(-9.2,y-1.26,0,1.1,.08,2.3,'5a2a38');n.box(-7.2,y-1.26,1.1,1.3,.08,1.1,'ffc870',2.);s.luz('n',-7.2,y-2,1.6,'ffc060',140,56)
    n.box(6.6,y+.2,2.,7.6,.2,3.2,'241028');[n.box(6.6+q*3.4,y+.5,0,.2,.2,5.,'403040') for q in(-1,1)];n.box(6.6,y+.1,2.1,7.3,.1,3.,'401828');text('n','SE ALQUILA',6.6,y-.05,4.25,1.25,'ffd040','Bangers-Regular.ttf',2.8);text('n','ESTA CIUDAD',6.6,y-.05,3.25,.85,'ff5a50','Bangers-Regular.ttf',2.8);text('n','RAZÓN: EL CASERO',6.6,y-.05,2.5,.4,'f0e0d0',em=1.4);p=s.px('n',6.6,3.8);s.gl.append(['n',p[0],p[1],120,'ff7040',1])
    n.cyl(0,y-.4,0,1.,1.7,'8090a8',16);n.cyl(0,y-.4,1.7,1.05,.12,'a0b0c8',16);n.tube([(1.5,y,0),(1.5,y,5.4)],.05,'403040');[n.box(1.5,y,3.6+i*.35,1.9-i*.3,.04,.04,'403040') for i in range(5)];ropa(n,-5.6,-1.4,y-.8,3.2,7);n.box(-12.4,y-.8,0,2,1.4,1.3,'9aa0b0');n.cyl(-12.4,y-.85,.65,.45,.05,'404858',14,ax='y')
    o=s.g['o'];y=s.y('o');[maceta(o,x,y,1.4,('ffd040','ff8040')) for x in(-6.4,6.4)];o.box(-4.4,y,0,1.1,.7,.8,'5a3018');o.box(-4.4,y-.02,.35,.9,.04,.1,'e0b040');[o.box(-4.75+i*.2,y+.1,.8,.16,.22,.1*(1+i%4),'3a9a50') for i in range(5)];o.cyl(4.2,y,0,.05,.95,'e0b040',8);o.cyl(4.2,y,.95,.3,.04,'e0b040',12);o.cyl(4.2,y,.99,.08,.3,'3a7a4a',8,.05)
    sun(66,160,'ff7850',2.8);sun(50,-30,'c070ff',1.3);suelo(s,ajedrez('7a3040','b86858',.8,y1=s.y('n')),s.y('n'));s.moon=(420,215,40,'fff0a0');s.clouds=dict(col='ff7a48',shade='5a1848',y0=20,y1=250,seed=71);return s
FN=dict(plaza=plaza,avenida=avenida,parque=parque,vieja=vieja,puerto=puerto,paseo=paseo,real=real,comercial=comercial,calles=calles,teteria=teteria,azotea=azotea)
def run(n):
    t=time.time();s=FN[n]();ob={l:[g.build()] for l,g in s.g.items() if g.v};[ob.setdefault(l,[]).append(o) for l,o in TX];fo=s.floor.build();P=[];jy=int(round(HOR+F/s.y1)) # fila de union suelo-pared
    im={}
    for l,o in ob.items():shot(f'{TMP}{n}_{l}.png',o);im[l]=pix.load(f'{TMP}{n}_{l}.png',2)
    shot(f'{TMP}{n}_f.png',[fo]+[o for l in ob if l!='o' for o in ob[l]]);im['f']=pix.load(f'{TMP}{n}_f.png',2)
    sk=pix.sky(W,300,s.sky)
    if getattr(s,'stars',0):
        r=np.random.default_rng(5)
        for _ in range(260):y=int(r.integers(0,230)*r.random()**.5);x=int(r.integers(0,W));sk[y,x]=np.clip(sk[y,x]+r.uniform(.25,.9),0,1)
    if getattr(s,'moon',0):
        x,y,r,c=s.moon;c=np.array([int(c[i:i+2],16)/255 for i in(0,2,4)]);Y,X=np.mgrid[0:300,0:W];d=np.hypot(X-x,Y-y);k=np.floor(np.clip(1-(d-r)/(r*4),0,1)**2*6)/6*.5;sk=sk*(1-k[...,None])+c*k[...,None];sk[d<r]=c
        if s.n=='vieja':
            for a,b,q in((-8,-6,6),(7,5,8),(-3,11,4)):sk[np.hypot(X-x-a,Y-y-b)<q]*=.86
    if s.clouds:q=s.clouds;sk=pix.nubes(sk,q['seed'],q['y0'],q['y1'],q['col'],shade=q['shade'])
    im['c']=(sk,np.ones(sk.shape[:2],bool));hz=sk[-20:].mean((0,1));L=[]
    for l,(c,m) in im.items():
        if l in s.k and l!='c':k=s.k[l];c=c*(1-max(0,.34-k)*.9)+hz*max(0,.34-k)*.9
        c=c if l=='c' else pix.sharp(pix.grade(c,**s.grade));im[l]=(c,m);L.append((c,m))
    pal=pix.palette(L,120);J=dict(k=s.k,jy=jy,gl=[g for g in s.gl if g[0] in s.k],an=s.an,ly=[])
    for l,(c,m) in im.items():
        q=pix.quant(c,m,pal,.05)
        if l=='f':q=q[jy-1:];J['fy']=jy-1
        ys=np.where(q[...,3].any(1))[0];xs=np.where(q[...,3].any(0))[0];y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1
        if l=='f':y0,y1,x0,x1=0,q.shape[0],0,W
        cv2.imwrite(f'{OUT}{n}_{l}.png',q[y0:y1,x0:x1][...,[2,1,0,3]] if l not in 'cf' else q[y0:y1,x0:x1][...,[2,1,0]],[cv2.IMWRITE_PNG_COMPRESSION,9]);J['ly'].append([l,int(x0),int(y0)])
    json.dump(J,open(OUT+n+'.json','w'),separators=(',',':'))
    v=np.zeros((360,640,3),np.uint8)
    for l in 'clmnfo':
        if l not in im:continue
        c,m=im[l];q=pix.quant(c,m,pal,.05);
        if l=='c':q=np.vstack([q,np.repeat(q[-1:],140,0)])
        if l=='f':q[:jy-1,:,3]=0
        q=q[80:440,280:920];v[q[...,3]>0]=q[...,:3][q[...,3]>0]
    cv2.imwrite(f'{TMP}{n}_v.png',cv2.resize(v[...,::-1],None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST));print(n,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    for n in(sys.argv[1:] or FN):run(n)
