"""Efectos y proyectiles en pixel art (dibujo propio): fx.png + fx.json. Cada animacion: lista de [x,y,w,h,ox,oy], ticks por dibujo, bucle."""
import skia,numpy as np,math,random,json,cv2
OUT='/home/user/Paella/melilla-alpha/game/ui/';R=random.Random(3);S=4;A={}
def C(c,a=255):return skia.Color(int(c[0:2],16),int(c[2:4],16),int(c[4:6],16),a)
class L:
    def __init__(s,w,h):s.w,s.h=w,h;s.S=skia.Surface(w*S,h*S);s.c=s.S.getCanvas();s.c.scale(S,S);s.c.translate(w/2,h/2)
    def p(s,c,w=0,a=255):
        q=skia.Paint(AntiAlias=True,Color=C(c,a))
        if w:q.setStyle(skia.Paint.kStroke_Style);q.setStrokeWidth(w);q.setStrokeCap(skia.Paint.kRound_Cap);q.setStrokeJoin(skia.Paint.kRound_Join)
        return q
    def poly(s,P,c,w=0):
        q=skia.Path();q.moveTo(*P[0]);[q.lineTo(*a) for a in P[1:]]
        if not w:q.close()
        s.c.drawPath(q,s.p(c,w))
    def oval(s,x,y,rx,ry,c,w=0):s.c.drawOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),s.p(c,w))
    def rect(s,x,y,w,h,c):s.c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),s.p(c))
    def star(s,n,r0,r1,c,rot=0,x=0,y=0,sy=1.,j=0,rr=None):
        q=rr or R;P=[]
        for i in range(n*2):a=rot+math.pi*i/n;r=(r1 if i%2==0 else r0)*(1+q.uniform(-j,j));P.append((x+r*math.cos(a),y+r*math.sin(a)*sy))
        s.poly(P,c)
    def out(s,line=None):
        a=np.array(s.S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32)/255;al=a[...,3:];r=cv2.resize(np.concatenate([a[...,:3]*al,al],2),(s.w,s.h),interpolation=cv2.INTER_AREA);al=r[...,3];m=al>.5;c=r[...,:3]/np.maximum(al,1e-3)[...,None];c=np.round(np.clip(c,0,1)*15)/15;o=np.dstack([c,m]);o[~m]=0
        if line:
            d=cv2.dilate(m.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0;e=d&~m;o[e]=[*(int(line[i:i+2],16)/255 for i in(0,2,4)),1]
        return (o*255).astype(np.uint8)
def an(n,fr,t=2,loop=False):A[n]=(fr,t,loop)
# ---- impactos
def golpe(n,cols,k,N=8,pts=8,seed=1):
    f=[]
    for i in range(N):
        q=random.Random(seed);u=i/(N-1);l=L(int(150*k),int(150*k));g=math.sin(min(1,u*2.2)*math.pi/2);r=62*k*g
        for j in range(int(pts*1.6)):
            a=q.uniform(0,6.28);d=r*(.6+q.random()*.5);ln=(1-u)*22*k*q.uniform(.5,1.2)
            if u>.15:l.poly([(math.cos(a)*d,math.sin(a)*d),(math.cos(a)*(d+ln),math.sin(a)*(d+ln))],cols[1],max(.6,3.2*k*(1-u)))
        if u<.75:
            v=1-max(0,(u-.35)/.4);l.star(pts,r*.34*v,r*v,cols[2],q.random(),j=.3,rr=q);l.star(pts,r*.26*v,r*.74*v,cols[1],q.random(),j=.25,rr=q);l.star(pts,r*.2*v,r*.5*v,cols[0],q.random(),j=.2,rr=q)
        if u>.3:l.oval(0,0,r*(.7+u*.4),r*(.7+u*.4),cols[2],max(.5,4*k*(1-u)))
        f.append(l.out())
    an(n,f,2)
golpe('luz',('ffffff','ffe860','ff9020'),.62);golpe('fuerte',('ffffff','ffd840','ff5a10'),1.05,9,10,2);golpe('contra',('ffffff','ff6a6a','d01040'),1.25,10,12,3);golpe('ladrillo',('fff0d0','e0a060','a04a28'),1.,9,9,5);golpe('super',('ffffff','a0f0ff','3a6aff'),1.45,10,12,6)
f=[]
for i in range(7):
    u=i/6;l=L(120,120);g=min(1,u*2.4);v=1-max(0,(u-.35)/.65);w=9*v
    for q,(c,k) in enumerate((('3050d0',1.),('80e0ff',.7),('ffffff',.36))):
        P=[(-52*g+104*g*t,30*g-60*g*t+math.sin(t*math.pi)*-14) for t in np.linspace(0,1,12)];U=[(x,y-w*k*math.sin(t*math.pi)) for (x,y),t in zip(P,np.linspace(0,1,12))];D=[(x,y+w*k*math.sin(t*math.pi)) for (x,y),t in zip(P,np.linspace(0,1,12))];l.poly(U+D[::-1],c)
    f.append(l.out())
an('corte',f,2)
def ray(l,x0,y0,x1,y1,c,w,q,j=9,n=7):
    P=[(x0,y0)];dx,dy=x1-x0,y1-y0;d=math.hypot(dx,dy) or 1
    for i in range(1,n):t=i/n;o=q.uniform(-j,j);P.append((x0+dx*t-dy/d*o,y0+dy*t+dx/d*o))
    P.append((x1,y1))
    for k,cc in((1.,c[2]),(.55,c[1]),(.25,c[0])):l.poly(P,cc,w*k)
E3=('ffffff','a0f4ff','2a7aff')
f=[]
for i in range(8):
    q=random.Random(i);l=L(150,150);u=i/7;v=1-max(0,u-.5)*2
    for j in range(7):a=j*.9+q.random();r=70*min(1,u*3+.3);ray(l,0,0,math.cos(a)*r,math.sin(a)*r,E3,6*v+1,q)
    if u<.6:l.oval(0,0,16*v,16*v,'a0f4ff');l.oval(0,0,9*v,9*v,'ffffff')
    f.append(l.out())
an('electrico',f,2)
def llama(l,x,y,r,h,q,ph,cs=('fffbd0','ffd030','ff7a10','c02808')):
    for k,c in zip((1.,.76,.5,.27),cs[::-1]):
        P=[(x-r*k,y)]
        for i in range(9):t=(i+.5)/9;P.append((x+r*k*(2*t-1),y-h*k*(math.sin(t*math.pi)**.7)*(1 if i%2 else .62)*(1+.2*math.sin(ph+i*1.9))))
        P+=[(x+r*k,y),(x+r*k*.7,y+r*k*.45),(x,y+r*k*.6),(x-r*k*.7,y+r*k*.45)];l.poly(P,c)
f=[]
for i in range(9):
    q=random.Random(4);u=i/8;l=L(130,150);v=math.sin(min(1,u*2.5)*1.57)*(1-max(0,u-.45)*1.7)
    for j in range(6):a=j*1.05;llama(l,math.cos(a)*30*u,20+math.sin(a)*20*u-u*22,26*v+1,62*v+1,q,i*1.3+j)
    f.append(l.out())
an('fuego',f,2)
f=[]
for i in range(7):
    u=i/6;l=L(110,130);v=1-u
    for k,c in((1,'2050c0'),(.6,'70d0ff'),(.3,'ffffff')):
        P=[];Q=[]
        for t in np.linspace(-1,1,14):x=14*math.cos(t*1.4)*(1+u*1.6)-6;P.append((x+9*v*k*math.cos(t*1.5),t*48*(.7+u*.4)));Q.append((x-9*v*k*math.cos(t*1.5),t*48*(.7+u*.4)))
        l.poly(P+Q[::-1],c)
    q=random.Random(9)
    for j in range(8):a=q.uniform(-1.3,1.3);d=20+u*44;l.oval(math.cos(a)*d,math.sin(a)*d,3*v+.4,3*v+.4,'c0f0ff')
    f.append(l.out())
an('bloqueo',f,2)
f=[]
for i in range(9):
    q=random.Random(5);u=i/8;l=L(120,44)
    for j in range(9):x=(q.uniform(-20,20))*(1+u*1.9);r=q.uniform(5,11)*(1-u)*(1.2);l.oval(x,14-u*14*q.random(),r,r*.72,['e8dcc8','d0c0a8','f8f0e0'][j%3])
    f.append(l.out())
an('polvo',f,3)
f=[]
for i in range(10):
    u=i/9;l=L(230,60);r=108*(u**.6);[l.oval(0,0,r*k,r*k*.22,c,w*(1-u)+.4) for k,c,w in((1,'ffb060',7),(.95,'fff0c0',3.4))]
    q=random.Random(8)
    for j in range(16):a=q.uniform(0,6.28);x=math.cos(a)*r*.9;l.rect(x,-math.sin(u*math.pi)*24*q.random(),4*(1-u)+1,4*(1-u)+1,'8a6a50')
    f.append(l.out())
an('onda_suelo',f,2)
f=[]
for i in range(12):
    u=i/11;l=L(260,260);v=math.sin(u*math.pi)
    for k,c in((1.,'2a4ae0'),(.72,'60c0ff'),(.4,'ffffff')):l.star(4,7*v*k,124*v*k,c,u*.9);l.star(4,5*v*k,66*v*k,c,.785+u*.9)
    l.oval(0,0,110*u,110*u,'a0e0ff',5*(1-u)+.4);f.append(l.out())
an('destello',f,2)
f=[]
for i in range(6):
    l=L(40,16);a=i/6*6.28
    for j in range(3):b=a+j*2.09;x=15*math.cos(b);y=4*math.sin(b);l.star(5,1.8,4.4,'ffe040',a+j,x,y)
    f.append(l.out('5a2a10'))
an('mareo',f,4,True)
f=[]
for i in range(8):
    u=i/7;l=L(170,170);q=random.Random(6)
    for j in range(20):a=j*.314+q.random()*.2;r1=82;r0=82*(u*.8+.15*q.random());l.poly([(math.cos(a)*r1,math.sin(a)*r1),(math.cos(a)*r0,math.sin(a)*r0)],['ffe860','ffffff','ff9040'][j%3],2.2*(1-u*.6))
    f.append(l.out())
an('carga',f[::-1],3)
f=[]
for i in range(8):
    u=i/7;l=L(120,120);q=random.Random(7)
    for j in range(12):a=q.uniform(0,6.28);d=54*u*q.uniform(.5,1.1);s=q.uniform(3,8)*(1-u*.5);x,y=math.cos(a)*d,math.sin(a)*d+u*u*30;l.c.save();l.c.translate(x,y);l.c.rotate(u*300*q.random());l.rect(-s/2,-s/2,s,s*.7,['b05030','d87048','7a3420'][j%3]);l.c.restore()
    f.append(l.out('301008'))
an('cascotes',f,3)
f=[]
for i in range(9):
    u=i/8;l=L(150,150);q=random.Random(11);v=1-u**2
    for j in range(16):a=q.uniform(0,6.28);d=60*u**.5*q.uniform(.4,1.);r=24*v*q.uniform(.5,1.);l.oval(math.cos(a)*d,math.sin(a)*d,r,r,['5a4a50','ff7a20','ffc040','fff0b0'][min(3,int(q.random()*4*(1.1-u)))])
    f.append(l.out())
an('explosion',f,2)
# ---- proyectiles (miran a la derecha)
def P_(n,w,h,N,fn,t=3,line='180c14'):
    f=[]
    for i in range(N):l=L(w,h);fn(l,i,random.Random(n+str(i)));f.append(l.out(line))
    an(n,f,t,True)
def grieta(l,i,q):
    q=random.Random(i);[l.poly([(x-9,30),(x-4+q.uniform(-3,3),30-h),(x+4,30-h*.8),(x+9,30)],c) for x,h,c in((-24,18+q.random()*14,'8a5a40'),(-8,32+q.random()*12,'b07a50'),(10,44+q.random()*12,'d8a068'),(24,26+q.random()*12,'b07a50'))];[l.rect(q.uniform(-30,30),q.uniform(-30,10),4,4,'e8b880') for _ in range(6)];[l.poly([(x,30),(x+3,12+q.random()*8)],'fff0a0',2) for x in(-14,4,20)]
P_('grieta',74,64,4,grieta)
def riff(l,i,q):
    for k,c,w in((1.,'8020c0',8),(1.,'ff50c0',4.6),(1.,'fff0ff',1.8)):
        for r in(12,22,32):P=[(r*math.cos(a)-8+2*math.sin(i*1.57+a*6),r*math.sin(a)) for a in np.linspace(-1.05,1.05,10)];l.poly(P,c,w*(.6+r/60))
    l.oval(-16,8,6,4.4,'fff060');l.poly([(-11,8),(-11,-12),(-1,-8)],'fff060',2.6)
P_('riff',70,66,4,riff,3,None)
def muro(l,i,q):
    l.rect(-17,-56,34,112,'7a3a28')
    for r in range(9):
        for k in range(3):x=-17+k*13-(r%2)*6;x0,x1=max(-17,x),min(17,x+12);x1>x0 and l.rect(x0,-55+r*12.4,x1-x0,11,['c8603c','d87a50','b04a30'][(r*2+k)%3])
    l.rect(-17,-58,34,4,'e8c8a0')
P_('muro',40,122,1,muro)
def rayo(l,i,q):
    for j in range(5):a=q.uniform(0,6.28);ray(l,0,0,math.cos(a)*30,math.sin(a)*24,E3,4,q,6,5)
    l.oval(0,0,16,14,'2a7aff');l.oval(0,0,12,11,'80e8ff');l.oval(2,-1,7,7,'ffffff');l.poly([(-14,-6),(-34,-3-i%2*4),(-14,4)],'80e8ff')
P_('rayo',74,58,5,rayo,2,None)
def trueno(l,i,q):
    for _ in range(2):ray(l,q.uniform(-10,10),-130,0,128,E3,15,q,16,11)
    ray(l,0,-20,q.uniform(-26,26),100,E3,5,q,8,6);l.oval(0,124,26,6,'ffffff')
P_('trueno',70,262,4,trueno,2,None)
def te(l,i,q):
    for k,c in((1,'8a3a10'),(.74,'e07a20'),(.4,'ffd880')):l.poly([(-32,0),(-10,-13*k+math.sin(i)*2),(10,-14*k),(26,-6*k),(31,0),(26,7*k),(8,14*k),(-10,10*k)],c)
    for j in range(5):l.oval(-20-q.random()*12,q.uniform(-12,12),2.4,2.4,'ffd880')
    [l.poly([(-6+j*10,-14),(-9+j*10+2*math.sin(i+j),-22),(-5+j*10,-28)],'f0f0f0',1.8) for j in range(3)]
P_('te',76,62,4,te)
def tet(l,i,q):
    l.c.rotate(i*60);l.oval(0,3,15,13,'c8d0dc');l.oval(-3,-1,8,6,'f8fbff');l.oval(0,-10,8,4,'e8ecf4');l.oval(0,-15,3,3,'e0b040');l.poly([(13,2),(22,-6),(24,-10)],'c8d0dc',5);l.poly([(-13,-4),(-23,-2),(-20,9),(-12,9)],'e0b040',3.4)
P_('tetera',58,58,6,tet)
def bul(l,i,q):
    l.c.rotate(i*60);l.oval(0,0,24,22,'2a8ad0');l.oval(-5,-6,13,11,'6ac0f0');l.poly([(-9,-21),(-5,0),(-9,21)],'e04050',3.4);l.poly([(9,-20),(6,0),(9,20)],'e04050',3.4);l.poly([(-24,2),(0,5),(24,2)],'f0a040',3.4);l.poly([(-4,-20),(-9,-30),(0,-25),(8,-30),(5,-20)],'2a8ad0')
P_('bulto',68,68,6,bul)
def pet(l,i,q):
    l.c.rotate(i*60);l.rect(-11,-5,22,10,'d82838');l.rect(-11,-5,22,3,'ff6a6a');l.rect(-3,-5,5,10,'ffe060');l.poly([(11,0),(16,-3),(20,2)],'e8e0c0',2);l.star(5,2,7,'ffe060',i,21,2);l.star(5,1,4,'ffffff',i,21,2)
P_('petardo',56,56,6,pet)
def bal(l,i,q,fire=False):
    if fire:
        for j in range(3):P=[(-6,-15+j*3),(-30-q.random()*14,-9+j*9+q.uniform(-4,4)),(-6,15-j*3)];l.poly(P,['c82808','ff8010','ffe050'][j])
    l.c.rotate(i*60);l.oval(0,0,14,14,'f8f8f8');l.poly([(math.cos(a)*5.4,math.sin(a)*5.4) for a in np.arange(5)*1.2566],'202838');[(l.poly([(math.cos(a)*5,math.sin(a)*5),(math.cos(a)*13,math.sin(a)*13)],'202838',1.6),l.oval(math.cos(a+.63)*12,math.sin(a+.63)*12,3,3,'202838')) for a in np.arange(5)*1.2566]
P_('balon',40,40,6,bal);P_('balonf',96,48,6,lambda l,i,q:bal(l,i,q,True),2)
def peon(l,i,q):
    l.c.rotate(math.sin(i*1.05)*8);l.oval(0,-15,8,8,'f8ecd0');l.oval(-2,-17,3.4,3.4,'ffffff');l.poly([(-5,-9),(5,-9),(8,10),(-8,10)],'e8d4a8');l.rect(-8,-9,16,3,'f8ecd0');l.rect(-12,10,24,6,'f8ecd0');l.rect(-14,16,28,5,'c8a870');[l.poly([(-18,-10+j*10),(-30+i%2*4,-10+j*10)],'80c0ff',2) for j in range(3)]
P_('peon',66,56,4,peon)
def torre(l,i,q):
    l.rect(-20,-34,40,14,'50487a');[l.rect(-20+j*15,-44,10,12,'50487a') for j in range(3)];l.rect(-15,-22,30,48,'6a60a0');l.rect(-15,-22,9,48,'9088c8');l.rect(-24,26,48,8,'8078b8');l.rect(-28,34,56,10,'50487a');l.rect(-4,-8,8,16,'201830');[l.poly([(x,-54-i%2*5),(x,-68)],'c0b8ff',2) for x in(-14,0,14)]
P_('torre',64,140,2,torre)
def bola(l,i,q):
    for j in range(3):l.poly([(-8,-6+j*6),(-26-q.random()*8,-6+j*6)],['ff9060','ffffff','ff9060'][j],2)
    l.c.rotate(i*60);l.oval(0,0,9,9,'c82838');l.oval(-2,-3,4.4,3.4,'ff7070');l.poly([(-8,2),(0,4),(8,2)],'ffffff',1.6)
P_('bola',64,28,6,bola,2)
def con(l,i,q):
    s=math.cos(i*1.05);l.c.skew(.12*math.sin(i),0);l.c.scale(max(.28,abs(s)),1);l.rect(-14,-18,28,36,'fff8e0' if s>0 else 'e8d8b0')
    if s>0:l.rect(-9,-14,18,3,'c02838');[l.rect(-10,-7+j*5,20-(j%3)*4,2,'706860') for j in range(4)];l.oval(7,12,5,5,'d83040')
P_('contrato',40,44,6,con)
def mon(l,i,q):s=abs(math.cos(i*.785));l.oval(0,0,10*max(.2,s),10,'e0a020');l.oval(0,0,7.4*max(.12,s),7.4,'ffe060');s>.5 and l.poly([(3,-4),(-2,-4),(-4,0),(-2,4),(3,4)],'b07010',2)
P_('moneda',28,28,4,mon,3)
def onda(l,i,q):
    for k,c in((1.,'c02020'),(.72,'ff8a20'),(.42,'fff8b0')):l.poly([(-34*k,-20*k-2*(i%2)),(6,-44*k),(30*k,-14*k),(34*k,0),(30*k,14*k),(6,44*k),(-34*k,20*k+2*(i%2)),(-8*k,0)],c)
    [l.star(4,1.5,6,'ffffff',i+j,q.uniform(-30,10),q.uniform(-34,34)) for j in range(4)]
P_('onda',84,96,4,onda,2,None)
# ---- objetos del escenario que se rompen / vida
def cajon(l,i,q):l.rect(-19,-18,38,36,'b87a40');[l.rect(-19,-18+j*12,38,1.6,'6a3a1c') for j in range(1,3)];l.rect(-19,-18,5,36,'d8a060');l.rect(14,-18,5,36,'8a5428');l.poly([(-14,16),(14,-16)],'d8a060',4)
P_('caja',44,42,1,cajon)
def gav(l,i,q):w=[-8,-3,4,-2][i];l.poly([(-14,w),(-6,-3),(0,0),(6,-3),(14,w)],'f8f8ff',2.4);l.oval(1,1,4,2,'f8f8ff')
P_('gaviota',34,24,4,gav,6,None)
def fue(l,i,q):
    for a in np.linspace(-1,1,9):
        P=[(a*40*t,-60*t*(1-t)*2.+10*t) for t in np.linspace(0,1,9)];l.poly(P,'a0d8ff',1.6);t=((i/6)+a*.31)%1;l.oval(a*40*t,-60*t*(1-t)*2+10*t,2,2.4,'ffffff')
P_('fuente',90,76,6,fue,4,None)
def vap(l,i,q):[l.poly([(j*7+3*math.sin(i*1.05+t*4+j),18-t*34) for t in np.linspace(0,1,7)],'f0e8e0',1.6) for j in(-1,0,1)]
P_('vapor',30,44,6,vap,6,None)
def ban(l,i,q):
    for k,(a,b,c) in enumerate(((0,3,'c82028'),(3,9,'f0c030'),(9,12,'c82028'))):P=[(x,-6+a+1.8*math.sin(x*.4-i*1.05)) for x in range(0,23,2)];Q=[(x,-6+b+1.8*math.sin(x*.4-i*1.05)) for x in range(0,23,2)];l.poly(P+Q[::-1],c)
P_('bandera',50,24,6,ban,5,None)
# ---- atlas
W=1024;it=[(n,i,f) for n,(fr,_,_) in A.items() for i,f in enumerate(fr)];J={n:dict(t=t,l=int(lo),f=[None]*len(fr)) for n,(fr,t,lo) in A.items()};B=[]
for n,i,f in it:
    ys,xs=np.where(f[...,3]>0)
    if len(ys)==0:J[n]['f'][i]=[0,0,1,1,0,0];continue
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;B.append((n,i,f[y0:y1,x0:x1],int(x0-f.shape[1]//2),int(y0-f.shape[0]//2)))
B.sort(key=lambda b:-b[2].shape[0]);x=y=1;rh=0;pos=[]
for b in B:
    h,w=b[2].shape[:2]
    if x+w+1>W:x=1;y+=rh+1;rh=0
    pos.append((x,y));x+=w+1;rh=max(rh,h)
im=np.zeros((y+rh+1,W,4),np.uint8)
for b,(x,y) in zip(B,pos):h,w=b[2].shape[:2];im[y:y+h,x:x+w]=b[2];J[b[0]]['f'][b[1]]=[x,y,w,h,b[3],b[4]]
cv2.imwrite(OUT+'fx.png',im[...,[2,1,0,3]]);json.dump(J,open(OUT+'fx.json','w'),separators=(',',':'));print(im.shape,len(B))
bg=np.full((*im.shape[:2],3),(70,60,90),np.uint8);bg[im[...,3]>0]=im[...,:3][im[...,3]>0];cv2.imwrite('/opt/m/fx.png',bg[...,::-1])
