"""Las 10 fases. Uso: phases.py salida fase... [--fast]"""
import sys
from city import *
from shapely.geometry import Polygon as Pg
SW=(1,1,1)
def palacio(s,p,H):
    # torre del reloj y dos atalayas del Palacio de la Asamblea
    x,z=97.5,-37;c=hx('ead9b0');t=hx('f7f1e2')
    s.box((x,H+5,z),(8,10,8),'stucco',c);s.box((x,H+10.2,z),(9,.6,9),'stucco',t);s.box((x,H+12.5,z),(6,4.6,6),'stucco',c);s.box((x,H+15,z),(6.8,.5,6.8),'stucco',t);s.lathe((x,H+15.2,z),[(3.,0),(2.6,1.4),(1.4,2.6),(.2,3.2),(.12,6)],'roof',(.8,.75,.7),8)
    for i in range(3):
        for k in range(3): s.box((x-2.6+2.6*i,H+4.9,z+4.05),(.5,9.4,.3),'stucco',t,dens=.4)
    n=30;s.lathe((x,H+7.6,z+4.25),[(1.5,0),(.01,.02)],'lamp',(1,.93,.75),24,ax=np.array([[1,0,0],[0,0,1],[0,-1,0]]),occ=False)
    for a in(.6,2.4): s.box((x+np.sin(a)*.4,H+7.6+np.cos(a)*.4,z+4.33),(.12,1.0,.03),'flat',(.05,)*3,dens=.2)
    s.glowball((x,H+7.6,z+4.6),(1,.8,.5),4);s.light((x,H+7.6,z+6.5),(1,.8,.5),25,14,.5,rt=False)
    for sx in(-1,1): X=x+sx*31;s.box((X,H+2,-26.),(5,4.4,5),'stucco',c);s.box((X,H+4.3,-26.),(5.7,.4,5.7),'stucco',t);s.lathe((X,H+4.5,-26.),[(2.4,0),(1.6,1.3),(.1,2.)],'roof',(.8,.75,.7),8)
    s.bulbs([(x-4.2+8.4*i/24,H+10.6,z+4.4) for i in range(25)],GOLD,.09)
def ph1():
    F=frame((143,-150),(143,5));s=City('f1',F,148,8.5,1);s.sky=V(.030,.050,.12);s.sky2=V(.06,.08,.16)
    s.city(floors=(4,5),over={'Palacio de la Asamblea':dict(style='palacio',floors=3,h=15,col='ead9b0',shops=False,fn=palacio),'Casino Militar':dict(floors=3,h=14,col='f3e3bd',shops=False),'Banco de España':dict(floors=4,col='e8dcc6',shops=False),'Casa Salama':dict(floors=5,col='e8c79a')},corr=sbox(-30,-10.5,180,10.5))
    c=Point(97.5,63);rd=s.roads(8);ring=c.buffer(56,64).difference(c.buffer(46,64)).intersection(sbox(-40,11,200,60));gd=c.buffer(38,64)
    s.ground([(ring,'asphalt',SW),(rd.difference(sbox(-20,-10.8,170,10.8)).intersection(sbox(-60,-60,200,11)),'asphalt',SW),(gd,'grass',SW),(sbox(-2,-9.5,152,9.5),'plaza',SW),(None,'sidewalk',SW)])
    s.fountain(97.5,40,7);[s.palm(97.5+np.cos(a)*24,42+np.sin(a)*20-4,7.5) for a in(3.4,3.9,5.5,6.0)]
    for x in(8,34,60,86,112,138): s.palm(x,-10.4,7.2)
    for x in(21,47,73,99,125): s.lamp(x,10.2);s.lamp(x+13,-10.2)
    s.fir(66,16.5,11,XM);s.box((66,.35,16.5),(5,.7,5),'wood',(.8,.2,.2));s.gift(63.4,14,1.1);s.gift(69,14.2,.9,'1c7a3c','f0e0c0');s.gift(64.6,12.6,.6,'2a50b0','ffffff')
    for x in(14,52,92,130): s.arch(x,10.6,6.6,[GOLD,ICE,XM,GOLD][x//14%4],x//14%4)
    s.strings(22,46,10.6,7,4);s.strings(100,124,10.6,7,4)
    for i,(x,sg,k) in enumerate(((28,19,0),(40,15,1),(80,20,5),(106,21,3),(118,22,1))): s.stall(x,-11.0,0,sg,['b3202a','1f6a45','c98a1e'][i%3],k)
    s.reindeer(52,12.6);s.reindeer(56,13.4);s.reindeer(100,-12.8);s.snowman(84,12);s.car(18,17,.12,'d8d8dc');s.car(120,15,-.1,'204a8a')
    for x in(4,30,56,82,108,134): s.pot(x,-9.4 if x%4 else 9.6,'fir' if x%8 else 'flor');s.bench(x+7,9.9,math.pi)
    s.box((97.5,.0,-14.5),(26,.3,4),'stone');s.box((97.5,.2,-15.5),(24,.5,2.4),'stone');s.wallend(-3);s.wallend(151);return s
def wallend(s,x,mat='wood'):
    """corte navideno del recorrido: vallas y abetos, no muros invisibles a secas"""
    n=int(s.W*2/2.6)
    for i in range(n+1): z=-s.W+i*2*s.W/n;s.fir(x,z,2.6,GOLD if i%2 else XM,star=False,dens=.6)
    s.box((x-.6*np.sign(75-x),.55,0),(.12,.9,2*s.W+2),'wood',(.9,.25,.2));s.box((x-.7*np.sign(75-x),.75,0),(.06,.16,2*s.W+2),'flat',(.95,.95,.95))
City.wallend=wallend
def ph2():
    F=frame((8-5.75,-122+6.95),(-108-5.75,-218+6.95));s=City('f2',F,148,7.6,2);s.sky=V(.02,.03,.08);s.sky2=V(.05,.05,.10)
    s.city(floors=(4,6),corr=sbox(-30,-10.4,180,10.4),garl=.75)
    s.ground([(sbox(-60,-2.8,200,2.8),'plaza',SW),(s.roads(6).difference(sbox(-60,-10.4,220,10.4)),'asphalt',SW),(None,'sidewalk',SW)])
    for i,x in enumerate(range(6,148,17)): s.arch(x,9.4,6.8,[GOLD,XM,ICE,GOLD][i%4],i%4)
    for i in range(4): s.strings(8+i*36,26+i*36,9.6,7.6,4)
    for i,x in enumerate(range(14,148,17)): s.lamp(x,-9.0 if i%2 else 9.0,I=13)
    for i,x in enumerate(range(10,148,12)): s.pot(x,8.9 if i%2 else -8.9,'fir' if i%3 else 'flor')
    s.stall(40,8.9,math.pi,19,'c98a1e',5);s.stall(92,-9.0,0,1,'b3202a',1);s.snowman(66,8.8);s.bench(74,-9,0);s.bench(118,9,math.pi);s.gift(57,-8.9,.9);s.gift(58.1,-8.7,.6,'1c7a3c','f0e0c0');s.reindeer(126,-9.);s.wallend(-3);s.wallend(151);return s
def ph3():
    F=frame((-8,-41),(-165,-20));s=City('f3',F,150,7.5,3);s.sky=V(.025,.05,.09);s.sky2=V(.05,.09,.11)
    s.city(zr=80,near=60,floors=(4,6),corr=sbox(-30,-24,185,20))
    path=unary_union([r['g'].buffer(1.6) for r in s.layer('segment') if r['class'] in('footway','path','pedestrian') and r['g'].geom_type=='LineString']);s.ground([(sbox(-20,-7,180,7),'sand',(.92,.78,.62)),(path,'sand',(.92,.78,.62)),(s.roads(8),'asphalt',SW),(sbox(-60,-24,200,22),'grass',SW),(None,'sidewalk',SW)],z=70,near=22)
    r=s.r
    for i,x in enumerate(range(3,150,9)):
        for sg in(-1,1): s.palm(x+(4 if sg>0 else 0),sg*(8.8+r.uniform(0,.5)),r.uniform(7,9.5),[GOLD,XM,ICE,GRN][(i//3)%4] if (i+(sg>0))%2 else None,16)
    for i in range(26): x=r.uniform(0,150);z=r.choice([-1,1])*r.uniform(12,20);s.palm(x,z,r.uniform(5,8),None,12) if i%3 else s.fir(x,z,r.uniform(3,6),XM if i%2 else ICE,dens=.7)
    for x in range(-2,152,6):
        for sg in(-1,1): s.hedge(x,sg*7.9,5.0)
    for i,x in enumerate(range(12,150,18)): s.lamp(x,-7.6 if i%2 else 7.6,4.2,I=15)
    s.fountain(45,-15,3.2);s.fountain(110,-15.5,3.2,(1,.3,.5));s.kiosk(78,-15.5)
    for x in(20,60,98,136): s.strings(x-9,x+9,8.6,6.4,4,XM if x%8 else GOLD)
    for i,x in enumerate((26,38,64,90,122,134)): s.bench(x,-7.2 if i%2 else 7.2,0 if i%2 else math.pi)
    s.reindeer(30,10.8,cols=GRN);s.reindeer(100,10.6,cols=ICE);s.snowman(56,-10.5,1.3);s.gift(70,-9.7,1.2);s.gift(86.5,-9.9,1.4,'5a2090','f0c84a');s.gate(-5,0,5,5,7,1.2,8,'stucco',hx('f0e4c8'),False);s.gate(154,0,5,5,7,1.2,8,'stucco',hx('f0e4c8'),False);s.wallend(-2.6);s.wallend(151.6);return s
def hedge(s,x,z,l=5.,h=.8,w=.7,yaw=0.):
    X=V(math.cos(yaw),0,-math.sin(yaw));s.box((x,h/2,z),(l,h,w),'grass',(.75,.9,.7),X=X,faces='xXYzZ');n=int(l/.45);s.bulbs([V(x,h+.03,z)+X*(-l/2+(i+.5)*l/n)+V(0,0,.36*(-1)**i) for i in range(n)],XM,.035);s.solidbox((x,h/2,z),(l,h,w),yaw)
City.hedge=hedge
def kiosk(s,x,z):
    s.lathe((x,0,z),[(4.2,0),(4.2,.8),(4.0,.85),(.01,.86)],'stone',SW,8)
    for a in np.arange(8)*np.pi/4: p=V(x+np.cos(a)*3.7,0,z+np.sin(a)*3.7);s.lathe(p,[(.12,.8),(.09,1.2),(.09,3.6),(.2,3.9)],'metal',(.85,.85,.82),8);b=V(x+np.cos(a+np.pi/4)*3.7,0,z+np.sin(a+np.pi/4)*3.7);s.quad(p+V(0,.86,0),b+V(0,.86,0),b+V(0,1.7,0),p+V(0,1.7,0),'iron',uv=(0,0,2.8,1),occ=False);t=np.linspace(0,1,9);s.bulbs([p+(b-p)*q+V(0,3.8-.25*np.sin(np.pi*q),0) for q in t],GOLD,.05)
    s.lathe((x,3.85,z),[(4.4,0),(4.4,.2),(2.6,1.2),(.6,1.9),(.5,2.5),(.05,3.4)],'roof',(.55,.75,.65),8);s.light((x,3.2,z),WARM,18,11,.4);s.solidbox((x,1,z),(7,2,7))
    # belen: figuras sencillas en el quiosco
    for i,(a,c,h) in enumerate(((-1.2,'7a4a20',1.6),(1.1,'2a50a0',1.35),(0,'e8d8b0',.35))): s.lathe((x+a,.86,z+.6),[(.36*h**.5,0),(.24*h**.5,h*.6),(.12,h*.75)],'flat',hx(c),10);s.ball((x+a,.86+h*.88,z+.6),.14*h**.3,'flat',hx('e0b090'),9,7)
City.kiosk=kiosk
def ph4():
    F=frame((-149,-144),(-10,-125));L=138;s=City('f4',F,L,5.6,4);s.sky=V(.02,.02,.07);s.sky2=V(.07,.03,.10)
    s.city(floors=(3,5),corr=sbox(-30,-7.2,L+30,7.2),garl=.8,near=30)
    s.ground([(sbox(-60,-3.,L+60,3.),'cobble',SW),(s.roads(6).difference(sbox(-60,-7.2,L+60,7.2)),'asphalt',SW),(None,'sidewalk',SW)])
    for i in range(7): s.strings(2+i*19,19+i*19,7.0,6.2,5,[XM,ICE,XM,GOLD][i%4])
    for i,x in enumerate(range(11,L,19)): s.arch(x,6.9,6.8,[XM,GOLD,ICE][i%3],(i+1)%4,I=9)
    for i,x in enumerate(range(6,L,22)): s.lamp(x,-6.5 if i%2 else 6.5,4.2,globes=1,I=9,R=10)
    for i,x in enumerate(range(16,L,14)): s.pot(x,6.4 if i%2 else -6.4,'flor' if i%2 else 'fir')
    s.car(-2-6,2,0,'404448');s.stall(72,-6.3,0,20,'1f6a45',1);s.snowman(100,6.3,.9);s.gift(45,6.4,.8);s.gift(46,6.5,.55,'2a50b0');s.wallend(-3);s.wallend(L+3);return s
def ph5():
    F=frame((285,-265),(430,-222));L=150;s=City('f5',F,L,7.5,5);s.sky=V(.030,.045,.10);s.sky2=V(.05,.06,.11);C=sbox(-30,-9,190,9)
    s.meta['sea']=0
    # murallas reales extruidas
    for r in s.layer('building',70):
        g=r['g'].difference(C);n=r['n'] or ''
        for p in getattr(g,'geoms',[g]):
            if p.geom_type!='Polygon' or p.area<12: continue
            p=p.simplify(.5);w=any(k in n for k in('Baluarte','Puerta','Torre')) or p.centroid.x<20
            if w:
                H=9.5 if 'Alto' in n or 'Puerta' in n else 13 if 'Torre' in n else 7.5;s.prism(p,0,H,'stone',SW,dens=.8);c=np.array(p.exterior.coords)
                for a,b in zip(c[:-1],c[1:]):
                    l=math.dist(a,b)
                    if l>2: s.merlons(a,b,H)
            else: s.building(p,4.4+3.45*2,3,hx(['f2ead8','e8d4b0','f6f2ea'][int(p.area)%3]),'casa',np.random.default_rng(int(p.area)),False,45,.4,-1)
    s.gate(20,0,16.6,7.4,10.4,4,16,rise=3);s.gate(100,0,16.6,7.4,10.4,5,14,rise=3);s.gate(154,0,5,5.2,9,4,14)
    s.wall((22,-15),(98,-13),6.5,1.6,torch=8);s.wall((22,14),(60,13.5),3.2,1.4);s.wall((102,-13),(152,-12),7,1.6,torch=5);s.wall((102,12.5),(150,12.5),4,1.4);s.wall((-6,-10),(18,-15),7,1.6,torch=3);s.wall((-6,10),(18,14),5,1.6)
    s.tower(60,-14.5,3.6,11);s.tower(128,-14,4.2,14);s.tower(98,-15,3.2,12.5)
    s.church(80,-33);s.light((80,9,-20),(1,.75,.45),60,26,.6,rt=False)
    s.ground([(sbox(-60,-9.5,200,9.5),'cobble',SW),(sbox(22,-40,98,40),'sand',(.72,.66,.55)),(None,'cobble',(.8,.8,.8))],z=70)
    for i,x in enumerate((30,42,54,66,78,90)): s.cannon(x,-9.2 if i%2 else 9.4,1.57 if i%2 else -1.57)
    for x in(9,33,57,81,109,126,143): s.brazier(x,8.3 if x%2 else -8.3)
    for i,x in enumerate((38,50,72,86,116,134)): s.fir(x,-11 if i%2 else 10.8,3.8,[GOLD,ICE][i%2])
    for x in(28,70,112): s.strings(x,x+24,10,6.4,5,GOLD)
    s.stall(62,10.6,math.pi,20,'b3202a',5);s.gift(47,10,1);s.palm(44,16.5,8);s.palm(118,-10.2,7,ICE);s.wallend(-4);return s
def merlons(s,a,b,H):
    a,b=np.array(a),np.array(b);l=math.dist(a,b);d=(b-a)/l;m=int(l/1.9)
    for i in range(m): q=a+d*(i+.5)*l/m;s.box((q[0],H+.42,q[1]),(1.05,.85,.5),'stone',SW,X=V(d[0],0,d[1]),faces='xXYzZ',dens=.4)
City.merlons=merlons
def church(s,x,z,c='f0e2c4'):
    c=hx(c);t=hx('fbf6ea');s.box((x,5,z),(16,10,14),'stucco',c);s.quad((x-8.4,10,z+7.4),(x+8.4,10,z+7.4),(x+8.4,13.5,z),(x-8.4,13.5,z),'roof');s.quad((x+8.4,10,z-7.4),(x-8.4,10,z-7.4),(x-8.4,13.5,z),(x+8.4,13.5,z),'roof');s.box((x,1.7,z+7.05),(2.6,3.4,.1),'wood',(.5,.3,.2));s.box((x,3.6,z+7.1),(3.6,.4,.4),'stone')
    for a in(-6,6):
        X=x+a;s.box((X,8,z+6.4),(3.8,16,3.8),'stucco',c);s.box((X,12,z+6.4),(4.3,.4,4.3),'stucco',t);s.box((X,16,z+6.4),(4.4,.5,4.4),'stucco',t);s.lathe((X,16.2,z+6.4),[(1.9,0),(1.7,1.2),(1.0,2.1),(.1,2.6),(.06,4.2)],'roof',(.6,.75,.85),12);s.quad((X-.7,12.6,z+8.33),(X+.7,12.6,z+8.33),(X+.7,15,z+8.33),(X-.7,15,z+8.33),'window',uv=(.01,.01,.24,.24));s.bulbs([(X-2.1+i*.42,16.3,z+8.7) for i in range(11)],GOLD,.08)
City.church=church
def cannon(s,x,z,yaw):
    X=V(math.cos(yaw),0,-math.sin(yaw));p=V(x,0,z);s.box(p+V(0,.35,0),(1.5,.35,.7),'wood',(.5,.33,.22),X=X);s.tube([p+V(0,.72,0)-X*.8,p+V(0,.76,0)-X*.7,p+V(0,.80,0)+X*.3,p+V(0,.86,0)+X*1.25,p+V(0,.87,0)+X*1.35],[.10,.24,.20,.15,.18],'metal',(.12,.13,.12),12);Z=np.cross(X,V(0,1,0));AX=np.stack([X,Z,np.cross(X,Z)])
    for a in(-.45,.45):
        for b in(-.4,.4): s.lathe(p+X*a+V(0,.24,0)+Z*b,[(.001,-.07),(.24,-.06),(.24,.06),(.001,.07)],'wood',(.4,.27,.18),12,ax=AX)
    s.solidbox((x,.5,z),(1.8,1,1),yaw)
City.cannon=cannon
def brazier(s,x,z,col=(1,.45,.12),I=12):
    for a in(0,2.09,4.19): s.tube([(x+np.cos(a)*.35,0,z+np.sin(a)*.35),(x+np.cos(a+.5)*.12,.9,z+np.sin(a+.5)*.12)],.03,'metal',(.1,.1,.1),5)
    s.lathe((x,.85,z),[(.12,0),(.34,.12),(.42,.34),(.36,.34),(.1,.16)],'metal',(.13,.12,.11),12);s.meta.setdefault('fires',[]).append([x,1.1,z,*col,1.6]);s.light((x,1.7,z),col,I,10,.25);s.solidbox((x,.6,z),(.7,1.2,.7))
City.brazier=brazier
def ph6():
    L=150;s=City('f6',frame((560,-60),(700,-120)),L,7.5,6);s.sky=V(.02,.045,.06);s.sky2=V(.05,.08,.08);r=s.r;s.meta['sea']=[-60,-60,220,-10.6,-1.6]
    s.ground([(sbox(-60,-10.6,220,70),'asphalt',(.95,.95,1))],z=60,near=15);s.quad((-40,-3,-10.6),(190,-3,-10.6),(190,0,-10.6),(-40,0,-10.6),'stone',(.7,.7,.7),dens=.3);s.box((75,.12,-10.3),(230,.24,.6),'stone',(.9,.85,.4))
    cs=['b03a20','1f5a8a','2a7a4a','c8901c','8a8a90','6a2a5a','c0c4c8']
    for i,x in enumerate(np.arange(-2,156,6.6)):
        for row,z in((0,10.2),(1,13.0)):
            for k in range(int(r.integers(1,4)) if row==0 else 3):
                if row==0 and i in(6,13,19): continue
                s.container(x+r.uniform(-.15,.15),k*2.62,z,cs[int(r.integers(0,7))],r.uniform(-.01,.01))
    for x,z,y in((36,-6.6,.25),(84,6.4,-.2),(118,-6.4,.1)): s.container(x,0,z,cs[int(x)%7],y)
    s.crane(30,-14+9.5+18,27);s.crane(108,-14+9.5+18,27,'2060a0')
    for i,x in enumerate(range(2,152,15)): s.lamp(x,-9.6 if i%2 else 8.3,7 if i%2 else 5.4,(1,.66,.30) if i%2 else (.6,1,.85),30 if i%2 else 14,globes=1,R=16)
    s.ship(70,-24);s.fishing(20,-15.5);s.fishing(125,-16,'b02020')
    for x in range(5,150,12): s.lathe((x,0,-9.7),[(.22,0),(.16,.1),(.15,.4),(.28,.5),(.26,.62),(.01,.66)],'metal',(.15,.15,.16),12);s.solidbox((x,.4,-9.7),(.5,.8,.5))
    for x in(14,54,96,140): s.strings(x-8,x+8,9.4,6.2,4,XM)
    for x in(50,100): s.arch(x,9.2,6.8,ICE if x==50 else XM,1)
    s.fir(76,8.6,4.5,XM);s.stall(60,8.6,math.pi,17,'1f3a6a',5);s.terminal();s.wallend(-4);s.wallend(153.5);return s
def terminal(s):
    s.box((172,7,-1),(22,14,30),'stucco',hx('d8dee4'));
    for y in(2,6,10): s.quad((160.95,y,-14),(160.95,y,12),(160.95,y+2.4,12),(160.95,y+2.4,-14),'window',uv=(0,.26,1,.49))
    s.quad((160.9,12.6,-9),(160.9,12.6,7),(160.9,13.9,7),(160.9,13.9,-9),'sign',uv=(0,17/24,1,18/24));s.light((158,13,-1),(1,.8,.6),60,20,.5,rt=False)
City.terminal=terminal
def ship(s,x,z):
    n=15;t=np.linspace(-1,1,n);hw=lambda a:7.2*(1-np.clip((a-.45)/.55,0,1)**2*.96)*(1-np.clip((-a-.9)/.1,0,1)*.1);c=[hx('f2f4f8'),hx('1c3a70')]
    for sg in(1,-1):
        P=np.array([[(x+a*46*(1+.05*(k>0)*(a>.6)),y,z+sg*hw(a)*w) for a in t] for k,(y,w) in enumerate(((-2.5,.82),(1.0,.97),(6.5,1.),(8.,1.02)))]);col=np.array([[c[1]]*n,[c[1]]*n,[c[0]]*n,[c[0]]*n]);uv=np.zeros((4,n,2));s.add(P if sg>0 else P[:,::-1],uv,'metal',col,dens=.4)
    s.poly(Pg([(x+a*46,z+hw(a)) for a in t]+[(x+a*46,z-hw(a)) for a in t[::-1]]),7.6,'wood',dens=.3)
    for k,(x0,x1,w) in enumerate(((-40,20,6.4),(-38,16,6.0),(-34,12,5.6),(-10,8,5))):
        y=7.6+k*2.9;s.box((x+(x0+x1)/2,y+1.45,z),(x1-x0,2.9,w*2),'metal',(.93,.94,.97),dens=.3);m=int((x1-x0)/2.6)
        for i in range(m): X=x+x0+(i+.5)*(x1-x0)/m;q=(i*3+k)%16;s.quad((X-.7,y+.9,z+w+.03),(X+.7,y+.9,z+w+.03),(X+.7,y+2.2,z+w+.03),(X-.7,y+2.2,z+w+.03),'window',(1,)*3,uv=((q%3)/4+.05,(q//4)/4+.02,(q%3)/4+.2,(q//4)/4+.2),dens=.2)
        s.bulbs([(x+x0+i*.9,y+2.95,z+w+.1) for i in range(int((x1-x0)/.9))],XM if k%2 else GOLD,.10)
    s.lathe((x-22,16,z),[(2.6,0),(2.2,6),(2.3,6.4),(1.9,6.4),(1.8,5)],'metal',hx('b02020'),16,dens=.3)
    for i in range(6): s.light((x-35+i*12,12,z+9),(1,.75,.45),28,18,.6,rt=False)
    P=V(x+20,10.6,z);Q=V(x+44,9,z);s.bulbs([P+(Q-P)*t_+V(0,8*(1-t_),0) for t_ in np.linspace(0,1,40)],GOLD,.12)
City.ship=ship
def fishing(s,x,z,c='2050a0'):
    n=9;t=np.linspace(-1,1,n);hw=lambda a:1.7*(1-np.clip((a-.1)/.9,0,1)**2)+.05
    for sg in(1,-1): P=np.array([[(x+a*5,y+.5*max(a,0)**2*(y>-1),z+sg*hw(a)*w) for a in t] for y,w in((-2.2,.5),(-1.2,.9),(-.1,1.05))]);s.add(P if sg>0 else P[:,::-1],np.zeros((3,n,2)),'metal',hx(c),dens=.6)
    s.poly(Pg([(x+a*5,z+hw(a)) for a in t]+[(x+a*5,z-hw(a)) for a in t[::-1]]),-.7,'wood');s.box((x-1.8,.4,z),(2.2,2.2,1.9),'metal',(.92,.92,.9));s.quad((x-2.7,.4,z+.96),(x-.9,.4,z+.96),(x-.9,1.2,z+.96),(x-2.7,1.2,z+.96),'window',uv=(.02,.02,.23,.2));s.tube([(x+.4,-.6,z),(x+.4,5,z)],.07,'wood');s.bulbs([V(x+.4,5,z)+(V(sg*4.6,-4.8,0))*q for sg in(-1,1) for q in np.linspace(0,1,18)],XM,.06);s.light((x,2.5,z+1),(1,.6,.4),9,10,.5,rt=False)
City.fishing=fishing
def ph7():
    F=frame((150,360),(95,494));L=145;s=City('f7',F,L,7.5,7);s.sky=V(.28,.24,.34);s.sky2=V(.62,.34,.24);s.meta['sea']=[-80,-120,230,-27,-.55]
    s.city(floors=(5,8),style='deco',zr=70,corr=sbox(-40,-60,190,13),near=45,garl=.5,pal=['f4f2ee','e6ecf0','f0e0c8','dfe8ea','f2d8c4'])
    s.ground([(sbox(-60,-9.2,210,9.2),'sidewalk',(1,.95,.88)),(sbox(-60,11.6,210,19),'asphalt',SW),(sbox(-60,-60,210,-9.6),'sand',SW),(None,'sidewalk',SW)],z=60)
    s.box((75,-.05,-9.5),(270,.9,.5),'stone',(1,1,1));s.quad((-60,-.9,-28),(210,-.9,-28),(210,.0,-9.7),(-60,.0,-9.7),'sand',dens=.3) if 0 else None
    for x in range(-2,150,4): s.box((x,.75,-9.5),(.10,.8,.10),'metal',(.9,.92,.95));s.tube([(x,1.12,-9.5),(x+4,1.12,-9.5)],.04,'metal',(.9,.92,.95),6);s.tube([(x,.78,-9.5),(x+4,.78,-9.5)],.025,'metal',(.9,.92,.95),5)
    s.solidbox((75,.8,-9.5),(170,1.6,.4))
    for i,x in enumerate(range(5,150,13)): s.palm(x,8.6,8,GOLD if i%2 else ICE,18);s.palm(x+6,-12.5,6,None,14) if i%2 else None
    for i,x in enumerate(range(12,150,20)): s.lamp(x,-8.7,5.6,WARM,10,globes=1)
    for x in(18,62,104,140): s.arch(x,8.8,6.6,[ICE,GOLD,XM][x%3],3 if x%4 else 0,I=8)
    r=s.r
    for i in range(16): x=r.uniform(0,150);s.umbrella(x,-r.uniform(13,22),XM[i%5])
    s.stall(34,9,math.pi,20,'2a5a9a',2);s.stall(82,9,math.pi,1,'b3202a',1);s.stall(122,9,math.pi,13,'1f6a45',5)
    for i,x in enumerate(range(24,150,18)): s.bench(x,-8.6,0);s.car(x,14.2,0,['a02020','e0e0e4','204a8a','2a2c30','c8a020'][i%5],i%3==0)
    s.snowman(50,-13,1.4);s.boat(74,-16);s.boat(116,-18,'b02020');s.reindeer(96,-12.6,cols=ICE);s.wallend(-3);s.wallend(148);return s
def umbrella(s,x,z,c):
    s.tube([(x,0,z),(x+.15,2.3,z)],.04,'wood',(.9,.8,.6),6);a=np.linspace(0,2*np.pi,9);col=np.array([[c if k%2 else (.95,.95,.95) for k in range(9)]]*2);s.add(np.array([[(x+.15+np.cos(b)*1.35,1.95,z-np.sin(b)*1.35) for b in a],[(x+.15,2.5,z)]*9]),np.zeros((2,9,2)),'flat',col)
City.umbrella=umbrella
def boat(s,x,z,c='2060b0'):
    n=9;t=np.linspace(-1,1,n);hw=lambda a:.8*(1-abs(a)**2.5)+.02
    for sg in(1,-1):
        P=np.array([[(x+a*2.4*w2,y+.35*a*a*(y>.3),z+sg*hw(a)*w) for a in t] for y,w,w2 in((.05,.45,.8),(.35,.9,.95),(.75,1.1,1.05))]);col=np.array([[(.92,.92,.9)]*n,[hx(c)]*n,[hx(c)]*n]);s.add(P if sg>0 else P[:,::-1],np.zeros((3,n,2)),'wood',col);s.add(P[:,::-1] if sg>0 else P,np.zeros((3,n,2)),'wood',(.6,.45,.3))
    s.box((x,.55,z),(.3,.05,1.4),'wood')
City.boat=boat
def ph8():
    s=City('f8',frame((-178,-651),(-264,-366)),150,5.8,8);s.sky=V(.16,.20,.27);s.sky2=V(.24,.26,.31)
    s.city(floors=(1,3),style='casa',shops=False,corr=sbox(-30,-7.6,185,7.6),garl=.75,pal=['f6f2ea','f0dfb8','cfe0ea','f2c8b0','d8e6cc','f4e6a8','e8c0c0','fbfaf6'])
    s.ground([(sbox(-60,-3.4,210,3.4),'asphalt',SW),(s.roads(6).difference(sbox(-60,-7.6,210,7.6)),'asphalt',SW),(None,'sidewalk',SW)])
    for i,x in enumerate(range(4,150,15)): s.lamp(x,-6.7 if i%2 else 6.7,5.4,(1,.76,.46),16,globes=1,wreath=i%2==0)
    for i in range(7): s.strings(4+i*20,20+i*20,7.4,5.6,4,[XM,GOLD][i%2])
    for i,(x,sg,c) in enumerate(((14,1,'a02020'),(31,-1,'e0e0e4'),(52,1,'204a8a'),(68,-1,'2a6a4a'),(88,1,'c8a020'),(107,-1,'2a2c30'),(127,1,'e0e0e4'))): s.car(x,sg*5.9,0 if sg<0 else math.pi,c,i%3==1)
    for i,x in enumerate(range(9,150,16)): s.fir(x,6.8 if i%2 else -6.8,2.4,XM);s.gift(x+1.4,6.9 if i%2 else -6.9,.5,['b01824','1c7a3c','2a50b0'][i%3])
    for x in(40,96,140): s.bin(x,6.6);s.bin(x+1.3,6.6,'c8a020')
    s.snowman(60,-6.7);s.snowman(120,-6.6,.8);s.reindeer(80,-6.9);s.wallend(-3);s.wallend(153);return s
def bin(s,x,z,c='1f6a3a'): s.box((x,.6,z),(1.15,1.1,.9),'metal',hx(c));s.box((x,1.2,z),(1.25,.12,1.0),'metal',hx(c)*.7);s.solidbox((x,.7,z),(1.2,1.4,1.))
City.bin=bin
def ph9():
    L=150;s=City('f9',None,L,7.8,9);s.sky=V(.09,.02,.025);s.sky2=V(.12,.035,.03);D=dict(mat='dark');R_=(1,.22,.05);IC=(.35,.7,1)
    s.ground([(sbox(-60,-10,210,10),'dark',(1.4,1.3,1.3)),(None,'snow',(.55,.5,.6))],z=70)
    s.gate(-4,0,5,5.4,12,4,20,**D);s.gate(50,0,17.4,7.6,11.5,4,20,rise=3,**D);s.gate(104,0,17.4,7.6,11.5,4,20,rise=3,**D);s.gate(156,0,6,7,16,5,24,**D)
    for a,b in((0,48),(52,102),(106,153)): s.wall((a,-11.5),(b,-11.5),9,2,'dark',batter=.5,torch=max(3,int((b-a)/12)));s.wall((a,11.5),(b,11.5),4.5,2,'dark',batter=.3)
    for x,z,h in((24,-14,17),(50,-15,20),(78,-14,18),(104,-16,22),(130,-14,19),(156,-17,26),(50,16,14),(104,16,14),(156,18,22),(-4,-15,16)): s.tower(x,z,3.8,h,'dark',(1.1,1,1.1),cone=9,wins=True);s.light((x,h+4,z+5),R_,40,16,.5,rt=False)
    for i,x in enumerate(range(8,150,14)):
        if x in(50,106): continue
        s.brazier(x,8.6 if i%2 else -8.6,R_ if i%3 else IC,16);s.icicle(x+6,-9.4 if i%2 else 9.2,1.5+i%3*.5)
    for x in(16,34,66,86,118,140): s.chainarch(x)
    for i,x in enumerate((28,72,94,126)): s.cage(x,8.7 if i%2 else -8.8);s.fir(x+5,-9.6 if i%2 else 9.4,4.2,RED,star=False)
    for x in(42,112): s.gift(x,-9,1.3,'1a1a1e','a01020');s.gift(x+1.4,-9.2,.9,'5a0a10','1a1a1e')
    s.castle(225,0,1.6);return s
def icicle(s,x,z,h=2.):
    r=s.r
    for i in range(7): a,q=r.uniform(0,6.28),r.uniform(0,.5);k=h*r.uniform(.4,1);l=r.uniform(-.25,.25,2)*k;P=V(x+np.cos(a)*q,0,z+np.sin(a)*q);s.tube([P,P+V(l[0]*.5,k*.5,l[1]*.5),P+V(l[0],k,l[1])],[.22*k**.5,.14*k**.5,.005],'lamp',(.02,.09,.16),5,occ=False)
    s.light((x,h*.7,z+.5),(.35,.7,1),6,8,.4);s.solidbox((x,h/2,z),(1.1,h,1.1))
City.icicle=icicle
def cage(s,x,z):
    s.box((x,.1,z),(1.8,.2,1.8),'metal',(.12,.11,.12));s.box((x,2.3,z),(1.8,.15,1.8),'metal',(.12,.11,.12))
    for i in range(7):
        for a,b in((-.85+i*.283,-.85),(-.85+i*.283,.85),(-.85,-.85+i*.283),(.85,-.85+i*.283)): s.tube([(x+a,.2,z+b),(x+a,2.25,z+b)],.035,'metal',(.18,.16,.16),5,occ=False)
    s.solidbox((x,1.2,z),(1.9,2.4,1.9))
City.cage=cage
def chainarch(s,x,W=9.,h=6.4):
    t=np.linspace(-1,1,40);P=np.array([(x,h-1.6*(1-a*a),a*W) for a in t]);s.tube(P,.06,'metal',(.2,.17,.17),5,occ=False);s.bulbs(P-V(0,.14,0),RED,.075)
    for a in(-.5,0,.5): s.light((x,h-1.6*(1-a*a)-.3,a*W),(1,.13,.06),7,9,.4,rt=a==0)
    for sg in(-1,1): s.lathe((x,0,sg*W),[(.5,0),(.34,.6),(.28,h-.4),(.42,h)],'dark',SW,8);s.solidbox((x,2,sg*W),(.9,4,.9));s.horns(V(x,h,sg*W))
City.chainarch=chainarch
def horns(s,p,k=1.):
    for sg in(-1,1): t=np.linspace(0,1,8);s.tube(np.c_[p[0]+0*t,p[1]+k*(t*1.1),p[2]+sg*k*(.12+.55*np.sin(t*2.6))],.12*k*(1-t*.95),'bark',(.5,.45,.45),7)
City.horns=horns
def castle(s,x,z,k=1.):
    for dx,dz,r,h in((0,0,9,50),(-6,-16,6,36),(-6,16,6,34),(8,-28,5,30),(8,28,5,28),(14,0,12,40)): s.tower(x+dx*k,z+dz*k,r,h*k,'dark',(1.2,1.1,1.3),cone=16*k,n=14)
    s.box((x,12*k,z),(12*k,24*k,60*k),'dark',(1.1,1,1.2),dens=.3)
    for i in range(7): s.light((x-14*k,(8+i%3*9)*k,z+(i-3)*9*k),(1,.2,.06),700,60,1,rt=False)
City.castle=castle
def ph10():
    L=96;s=City('f10',None,L,9.5,10);s.sky=V(.03,.05,.06);s.sky2=V(.05,.06,.08);RD=(1,.16,.05);GR=(.25,1,.45)
    s.ground([(sbox(-12,-2.2,68,2.2),'flat',hx('5a0a12')),(None,'dark',(1.5,1.4,1.6))],x0=-12,x1=112,z=30)
    H=15
    for sg in(-1,1): s.wall((-10,sg*17),(108,sg*17),H,2,'dark',(1.3,1.2,1.4),merlon=True);
    s.wall((-10,-17),(-10,17),H,2,'dark',(1.3,1.2,1.4));s.wall((108,17),(108,-17),H+6,2,'dark',(1.3,1.2,1.4))
    for x in range(2,96,13):
        for sg in(-1,1):
            z=sg*11.6;s.lathe((x,0,z),[(1.3,0),(1.3,.5),(1.0,.8),(.85,1.2),(.80,9),(1.2,10),(1.4,10.6),(1.4,11.2),(.01,11.3)],'dark',(1.6,1.45,1.7),14);s.solidbox((x,2.5,z),(2,5,2));s.torch((x,3.1,z-sg*1.0),RD if (x//13)%2 else GR,14,1.5);s.horns(V(x,11.2,z),1.6)
            Q=[(x,11.2,z)]+[(x+6.5-6.5*np.cos(t),11.2+3.2*np.sin(t),z) for t in np.linspace(.2,np.pi-.2,9)]+[(x+13,11.2,z)];s.tube(Q,.45,'dark',(1.4,1.3,1.5),6) if x<92 else None
            a,b=V(x+3.9,2.4,sg*15.97),V(x+9.1,2.4,sg*15.97);a,b=(a,b) if sg<0 else (b,a);U=V(0,1,0);s.quad(a,b,b+U*7,a+U*7,'stain',SW,uv=(0,0,1,1) if sg<0 else (1,0,0,1));s.light((x+6.5,5.5,sg*13.4),GR if (x//13)%2 else RD,16,13,.6)
    for x in(16,42,68): s.chandelier(x)
    s.throne(99,0);s.fir(90,-12.4,8,RED);s.fir(90,12.4,8,GRN)
    for i in range(16): s.gift(82+s.r.uniform(0,8),s.r.choice([-1,1])*s.r.uniform(10.4,14),s.r.uniform(.5,1.3),['b01824','1c7a3c','5a2090','c8901c'][i%4],yaw=s.r.uniform(0,1.5))
    for x,z in((8,13.8),(34,-14),(60,13.8),(47,14)): s.cage(x,z)
    for x,z in((21,-14.2),(73,14),(47,-14)): s.icicle(x,z,3)
    s.meta['cage']=[78,0];return s
def chandelier(s,x,y=8.2):
    th=np.linspace(0,2*np.pi,25);s.tube([(x+np.cos(t)*2.3,y,np.sin(t)*2.3) for t in th],.10,'metal',(.2,.16,.12),6,occ=False);s.bulbs([(x+np.cos(t)*2.3,y+.28,np.sin(t)*2.3) for t in th[:-1]],GOLD,.10);[s.tube([(x+np.cos(t)*2.3,y,np.sin(t)*2.3),(x,y+4,0)],.03,'metal',(.2,.16,.12),4,occ=False) for t in th[:-1:4]];s.tube([(x,y+4,0),(x,y+14,0)],.05,'metal',(.2,.16,.12),4,occ=False);s.light((x,y-.2,0),(1,.62,.28),46,17,.8)
City.chandelier=chandelier
def throne(s,x,z):
    for i in range(4): s.box((x+i*.7,.18+i*.36,z),(9-i*1.4,.36,16-i*2.6),'dark',(1.6,1.4,1.6))
    s.solidbox((x+1,.8,z),(8,1.6,15));y=1.44;s.box((x+2,y+.6,z),(2,1.2,2.6),'wood',(.35,.16,.12));s.box((x+2.9,y+2.6,z),(.5,5.2,3),'wood',(.3,.13,.10));s.box((x+2.6,y+2.6,z),(.12,3.6,2.1),'flat',hx('7a0c14'))
    for sg in(-1,1): s.box((x+1.8,y+1.45,z+sg*1.35),(2,.5,.4),'wood',(.35,.16,.12));s.horns(V(x+2.9,y+5.1,z+sg*.9),2.4);s.brazier(x-2.5,z+sg*6.6,(1,.2,.05),24)
    s.light((x-1,5,z),(1,.25,.1),30,14,.5)
City.throne=throne
P=[ph1,ph2,ph3,ph4,ph5,ph6,ph7,ph8,ph9,ph10]
if __name__=='__main__':
    out=sys.argv[1];fast='--fast' in sys.argv
    for a in sys.argv[2:]:
        if a.startswith('-'): continue
        s=P[int(a)-1]();s.D=6 if fast else 10.5;s.LM=1024 if fast else 2048;s.build(out,rays=12 if fast else 40)
