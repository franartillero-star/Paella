"""El comedor de Nochevieja: sala, balcon con Melilla la Vieja, arbol, tele, reloj, mesa puesta. Todo con los volumenes y rampas del juego."""
from actores import *
from PIL import Image,ImageDraw
GF=A+'/../../quinto-sello/game/gfx/';rg=np.random.default_rng
E3=lambda s:R(s)
MAT=dict(par=ramp('d89a5c',7,.95),mad=ramp('9a5c34',7,1.05),mao=ramp('5c3426',7,1.),caf=ramp('744428',7,1.),man=ramp('f0e6d8',7,.8),bla=ramp('f4f0f0',7,.7),roj=ramp('d03840',7,1.),ver=ramp('2f8a50',7,1.),oro=R('5c3410 8c5c18 c08c28 e8bc50 f8e090 fffcd8'),pla=R('2c3044 4c5470 7c88a8 b0bcd4 dce4f4 ffffff'),
 bur=ramp('9c2c44',7,1.05),bov=R('0c1c18 14342a 1c4c38 2c6c4c 58a078'),bot=R('1c0c18 30101c 481824 6c2830 a05058'),boa=R('3c1c0c 70340c a85c14 d88c28 f8c860'),cor_=ramp('c89058',6,1.),vin=R('300818 541024 841c34 b03048'),cav=R('a86c20 d89c38 f4cc64 ffeca0 fffce0'),cer=R('9c5410 d08418 f0ac2c ffd060'),esp=R('d8c8a8 f4ecd8 ffffff'),
 gam=ramp('f08058',7,1.),gav=ramp('f8b490',6,1.),jam=ramp('b8383c',7,1.),gra=ramp('f4c0b0',6,.9),que=ramp('f0c860',7,1.),coq=ramp('7c4a28',6,1.),pan=ramp('d89850',7,1.),mig=ramp('f4dcac',6,.9),oli=ramp('7c9038',6,1.),uva=ramp('a8c850',6,1.),cho=ramp('5c3424',6,1.),tur=ramp('e8cc98',6,1.),arr=ramp('f0b830',6,1.),neg=R('0c0a14 181622 2a2838 484a60 7c8098'),lim=ramp('f4d838',6,1.),lec=ramp('68b048',6,1.),
 ho1=ramp('2c7c48',7,1.),ho2=ramp('1f6440',7,1.),cob=ramp('b87848',7,1.),hie=R('10101c 1c1c2c 30344c 545c7c 8c98b8'),azu=ramp('2c6cb8',7,1.),tur2=ramp('28a8a0',7,1.),mor=ramp('8c50b8',7,1.),cor=ramp('e0547c',7,1.),
 l_r=R('ff5848'),l_v=R('58f078'),l_a=R('ffc848'),l_z=R('58a8ff'),l_m=R('f070ff'),lla=R('fff0a0'),fan=R('ffd488'),far=R('ffb050'),cer_=ramp('d8b890',6,.95),sue=R('402030 5c3038'),per=ramp('c8a078',6,.9))
GLO=dict(oro=(.8,0),pla=(.9,0),bov=(.9,.35),bot=(.9,.35),boa=(.9,.3),bla=(.35,0),neg=(.7,.3),roj=(.25,0),oli=(.5,0),uva=(.45,0),gam=(.35,0),jam=(.2,0),mad=(.15,0),mao=(.15,0),cob=(.7,.1),hie=(.6,0),l_r=(0,0),azu=(.4,0),tur2=(.4,0),mor=(.4,0),cor=(.4,0))
EMI=dict(l_r=1.5,l_v=1.4,l_a=1.5,l_z=1.5,l_m=1.4,lla=1.7,fan=1.25,far=1.3)
# ------------------------------------------------------------------ texturas
def tx_azulejo(): # zocalo de estrella de ocho puntas
    n=32;Y,X=np.mgrid[:n,:n]+.5;x,y=X-16,Y-16;a=np.full((n,n,3),(236,228,214),float);r1=np.maximum(abs(x),abs(y));r2=(abs(x)+abs(y))*.7071;st=np.minimum(r1,r2)
    a[st<13]=(34,92,150);a[st<11]=(240,232,216);a[st<9.4]=(214,140,48);a[st<7]=(30,128,118);a[st<4]=(240,232,216);a[np.minimum(r1,r2)<2]=(180,52,56);c=(abs(abs(x)-16)+abs(abs(y)-16));a[c<7]=(30,128,118);a[c<4.5]=(214,140,48);a[0]=a[:,0]=(150,132,124);return a/255
def tx_suelo(): # baldosa hidraulica modernista
    n=48;Y,X=np.mgrid[:n,:n]+.5;x,y=X-24,Y-24;t=np.arctan2(y,x);r=np.hypot(x,y);a=np.full((n,n,3),(150,92,74),float);a[r<21+3*C(8*t)]=(206,172,136);a[r<16+3.4*C(4*t)]=(92,58,78);a[r<11+2.6*C(8*t+PI)]=(210,160,110);a[r<6]=(148,58,60);a[r<2.6]=(230,200,150)
    q=np.hypot(abs(x)-24,abs(y)-24);a[q<11]=(92,58,78);a[q<8]=(206,172,136);a[q<4]=(148,58,60);a[0]=a[:,0]=(84,52,56);return a/255
def tx_pared():
    g=rg(3);n=96;a=np.full((n,n,3),(214,152,96),float);k=g.random((n,n));from scipy import ndimage as nd;k=nd.gaussian_filter(k,5,mode='wrap');k=(k-k.min())/(k.max()-k.min());a*=(.93+.12*np.floor(k*4)/4)[...,None]
    for cx,cy in((24,24),(72,72)): # estarcido de palmeta
        Y,X=np.mgrid[:n,:n]+.5;x,y=X-cx,Y-cy;t=np.arctan2(y,x);r=np.hypot(x,y);m=(abs(r-(7+3*C(4*t)))<.8)|(r<1.8)|(abs(r-13)<.6)&(abs(S(4*t))>.6);a[m]=a[m]*.80
    return a/255
def tx_alfombra():
    w,h=220,150;a=np.zeros((h,w,3));a[:]=(122,34,48);Y,X=np.mgrid[:h,:w]
    d=np.minimum(np.minimum(X,w-1-X),np.minimum(Y,h-1-Y))
    for a0,b0,c in((3,6,(222,170,80)),(6,14,(36,60,96)),(14,16,(222,170,80)),(16,18,(90,22,36))):a[(d>=a0)&(d<b0)]=c
    m=(d>=7)&(d<13)&(((X+Y)//4)%3==0);a[m]=(214,196,164)
    x,y=(X-w/2),(Y-h/2);q=abs(x)*.62+abs(y);a[(abs(q-46)<1.6)|(abs(q-40)<.8)]=(222,170,80);a[(q<34)]=(36,60,96);a[(abs(q-26)<1.4)]=(222,170,80);a[q<18]=(150,48,56);a[q<8]=(222,170,80);g=(((X//9)+(Y//9))%2==0)&(q>50)&(d>20)&((X%9-4)**2+(Y%9-4)**2<5);a[g]=(198,110,70);return a/255
def tx_camino():
    w,h=200,34;a=np.zeros((h,w,3));a[:]=(176,36,52);Y,X=np.mgrid[:h,:w];a[(Y<2)|(Y>h-3)]=(232,190,96);a[(Y==4)|(Y==h-5)]=(232,190,96)
    for i in range(0,w,20):
        x,y=X-i-10,Y-h/2+.5;r=np.hypot(x,y);t=np.arctan2(y,x);a[(r<7+2*C(6*t))]=(240,224,196);a[r<4]=(176,36,52);a[r<2]=(232,190,96)
    return a/255
def tx_ciudad():
    ims=[Image.open(GF+f'portada{k}.png').convert('RGBA') for k in range(4)];W,H=760,360;L=[]
    for k,i in enumerate(ims):x=(i.width-W)//2;L.append(np.asarray(i.crop((x,0,x+W,H))).astype(float)/255)
    def noche(a,m,s):l=a[...,:3]@np.array([.3,.5,.2]);b=a[...,:3]*(1-s)+l[...,None]*s;return np.clip(b*np.array(m),0,1)
    ci=noche(L[0],(.50,.50,.86),.25);k=L[1][...,3:];ci=ci*(1-k)+noche(L[1],(.46,.48,.80),.3)*k;de=np.zeros((H,W,4))
    for i in(2,3):
        a=L[i];k=a[...,3:];lum=a[...,:3].max(-1);c=noche(a,(.74,.70,.92),.15);v=(a[...,0]>.85)&(a[...,1]>.6)&(a[...,2]<.72);c[v]=np.array([1.,.80,.42]);de[...,:3]=de[...,:3]*(1-k)+c*k;de[...,3:]=np.maximum(de[...,3:],k)
    return ci,de
def letra(s,c,px=8):
    from PIL import ImageFont;f=ImageFont.truetype(FNT,px);b=f.getbbox(s);i=Image.new('L',(b[2]+2,b[3]+2),0);ImageDraw.Draw(i).text((0,0),s,fill=255,font=f);return np.asarray(i)>110
import glob;FNT=(glob.glob(A+'/../../quinto-sello/game/**/*.ttf',recursive=True)+[''])[0]
def tx_cuadro(): # el logotipo del juego, enmarcado
    ci=np.asarray(Image.open(GF+'portada0.png').convert('RGB').crop((60,0,760,300)).resize((210,90),Image.BOX)).astype(float)/255;l=Image.open(GF+'logo.png').convert('RGBA');l=l.resize((196,67),Image.LANCZOS);a=np.asarray(l).astype(float)/255;ci[11:78,7:203]=ci[11:78,7:203]*(1-a[...,3:])+a[...,:3]*a[...,3:];return ci
TEX={};ORD=['azulejo','suelo','pared','alfombra','camino','ciudad','tele','cuadro']
MAT['nch']=R('100b35 100b35');EMI['nch']=1.
TMAT=dict(t_azu=('azulejo',1,2.6,0),t_sue=('suelo',1,2.4,0),t_par=('pared',1,2.2,0),t_alf=('alfombra',0,1,0),t_cam=('camino',0,1,0),t_ciu=('ciudad',0,1,1.),t_tel=('tele',0,1,1.12),t_cua=('cuadro',0,1,0))
# ------------------------------------------------------------------ sala
ZB=-60. # pared del fondo
def cadena(e,P_,r,m,k=.4):
    e.grupo();[e.cap(a,b,r,r,m,k) for a,b in zip(P_[:-1],P_[1:])]
def cate(a,b,c,n):a,b=V(*a),V(*b);return [a+(b-a)*t-V(0,c*4*t*(1-t),0) for t in np.linspace(0,1,n)]
def sala(e):
    c=lambda p,h,m,r=.1,k=0,**q:e.caja(p,h,m,r,k,**q)
    e.ob=20;e.fl=1
    # pared del fondo con el arco del balcon, laterales, techo y suelo
    e.grupo();c((0,40,ZB-3),(84,40,3),'t_par',.05);c((0,26,ZB-3),(18,26.,6),None,.05,-.01);e.L[-1][1]=e.L[-2][1];e.cil((0,52,ZB-3),18,18,6,None,-.01,rx(PI/2));e.L[-1][1]=e.L[-2][1]
    e.ob=21;e.grupo();c((-84,40,30),(3,40,100),'t_par',.05);e.ob=22;e.grupo();c((84,40,30),(3,40,100),'t_par',.05);e.ob=23;e.grupo();c((0,-2,30),(90,2,110),'t_sue',.05);e.ob=24;e.grupo();c((0,82,30),(90,3,110),'cer_',.05);e.ob=25;e.grupo();c((0,40,132),(90,42,2),'t_par',.05)
    e.ob=26
    for sg in(1,-1): # zocalo de azulejo y moldura
        e.grupo();c((sg*52,10,ZB+.3),(33,10,.6),'t_azu',.05);e.grupo();c((sg*52,20.6,ZB+.6),(33,.7,1.),'mao',.2)
    for sg in(1,-1):e.grupo();c((sg*80.8,10,30),(.6,10,95),'t_azu',.05);e.grupo();c((sg*80.4,20.6,30),(1.,.7,95),'mao',.2)
    e.grupo();c((0,76.5,ZB+1.2),(82,1.2,1.4),'cer_',.4);e.grupo();c((0,74.6,ZB+.7),(82,.6,.9),'oro',.2)
    for x in(-56,-28,0,28,56):e.grupo();c((x,77.5,30),(2.2,2.2,92),'mao',.3) # vigas
    e.ob=27;e.grupo();c((0,.15,8),(50,34,.2),'t_alf',.05,0,R=rx(-PI/2))
    # balcon
    e.ob=28;n=14;P_=[V(C(PI*i/n)*18.6,52+S(PI*i/n)*18.6,ZB+.4) for i in range(n+1)];cadena(e,P_,1.5,'cer_',.5);[(e.grupo(),e.cap((sg*18.6,0,ZB+.4),(sg*18.6,52,ZB+.4),1.5,1.5,'cer_')) for sg in(1,-1)];e.grupo();e.esf((0,71.6,ZB+1.),(3.4,2.6,1.8),'cer_',.5);e.esf((-3.6,70.6,ZB+1.),(2.2,1.6,1.4),'cer_',.8);e.esf((3.6,70.6,ZB+1.),(2.2,1.6,1.4),'cer_',.8)
    for x in(-17,-1.1,1.1,17):e.grupo();c((x,26,ZB-2.),(.9,26,.8),'mao',.2)
    for y in(1.6,18,36,52):e.grupo();c((0,y,ZB-2.),(17.4,.8 if y>2 else 1.6,.7),'mao',.2)
    for a in(PI*.25,PI*.5,PI*.75):e.grupo();e.cap((0,52,ZB-2),(C(a)*17,52+S(a)*17,ZB-2),.6,.6,'mao')
    e.grupo();e.caja((-3.2,24,ZB-.8),(.5,2.,.5),'oro',.3);e.grupo();e.caja((3.2,24,ZB-.8),(.5,2.,.5),'oro',.3)
    e.ob=29;e.grupo();e.cap((-40,20,ZB-20),(40,20,ZB-20),.8,.8,'hie');e.grupo();e.cap((-40,3,ZB-20),(40,3,ZB-20),.6,.6,'hie')
    for x in np.arange(-18,18.1,3.):e.grupo();e.cap((x,3,ZB-20),(x,20,ZB-20),.4,.4,'hie');e.esf((x,11.5,ZB-20),.9,'hie')
    e.ob=30;e.grupo();c((0,44,-250),(158,75,2),'t_ciu',.05);e.grupo();c((0,120,-262),(420,260,2),'nch',.05);e.grupo();c((0,-1,ZB-12),(60,1,10),'hie',.1)
    # cortinas
    for sg in(1,-1):
        e.ob=31;e.grupo();r=rg(4)
        for i in range(8):x=sg*(20.5+i*1.75);z=ZB+2.4+.7*(i%2);e.cap((x,66,z),(sg*(20.8+i*1.15),30,z+.6),1.35,1.1,'bur',.5);e.cap((sg*(20.8+i*1.15),30,z+.6),(sg*(20.4+i*1.6),2,z+.2),1.1,1.55,'bur',.5)
        e.grupo();e.cap((sg*19.4,30,ZB+4.6),(sg*30.4,30,ZB+4.4),.9,.9,'oro')
    e.ob=32;e.grupo();e.cap((-37,67.6,ZB+3.),(37,67.6,ZB+3.),.9,.9,'oro');[(e.grupo(),e.esf((sg*37.6,67.6,ZB+3.),1.8,'oro')) for sg in(1,-1)]
    # aparador con la tele, el jamon y el belen
    e.ob=33;c0=52;e.grupo();c((c0,10,ZB+7),(25,9,6.4),'mad',.6);e.grupo();c((c0,19.8,ZB+7.2),(26,1,7.4),'mao',.4);[(e.grupo(),c((c0+x,10.5,ZB+13.5),(5.2,6.4,.5),'mao',.3),e.grupo(),e.esf((c0+x+3.6,11,ZB+14.4),.7,'oro')) for x in(-18,-6,6,18)]
    e.ob=34;e.grupo();c((c0,41,ZB+2.8),(19.6,11.6,1.),'neg',.5);e.grupo();c((c0,41.2,ZB+3.5),(18.4,10.35,.6),'t_tel',.05);e.grupo();c((c0,27.,ZB+4.),(4,2.8,.8),'neg',.4)
    jamon(e,V(c0+17,21,ZB+8));belen(e,V(c0-14,20.8,ZB+8))
    # reloj de pared
    # arbol
    arbol(e,V(-58,0,-36))
    # cuadros
    e.ob=37;e.grupo();c((-46,34,ZB+.8),(14.8,7.2,1.),'oro',.5);e.grupo();c((-46,34,ZB+1.7),(13.4,5.8,.5),'t_cua',.05)
    for sg,x in((1,81),(-1,-81)):
        for z,m in((-14,'azu'),(22,'cor'),(58,'tur2')):
            e.grupo();e.caja((x-sg*.5,44,z),(.9,9,7),'oro',.4);e.grupo();e.caja((x-sg*1.,44,z),(.7,7.6,5.6),m,.2);e.grupo();e.esf((x-sg*1.8,42,z),(.5,3.4,3.4),'que');e.grupo();e.caja((x-sg*1.8,38,z),(.4,1.6,5.4),'ver',.2)
    # espumillon y guirnaldas de pino
    r=rg(9)
    for a,b,cc,m in(((-82,72,ZB+3),(-38,69,ZB+4),7,'oro'),((-38,69,ZB+4),(0,75,ZB+4),5,'roj'),((0,75,ZB+4),(38,69,ZB+4),5,'roj'),((38,69,ZB+4),(82,72,ZB+3),7,'oro')):
        P_=cate(a,b,cc,20);e.ob=38;e.grupo()
        for p,q in zip(P_[:-1],P_[1:]):e.cap(p,q,1.15,1.15,'ho1',.2);u=r.normal(size=3)*1.5;e.cap(p-u,p+u,.45,.25,m)
    for sg in(1,-1):
        for z0 in(-55,5,65):
            P_=cate((sg*79.5,71,z0),(sg*79.5,71,z0+60),7,16);e.grupo();[e.cap(p,q,1.1,1.1,'ho1',.2) for p,q in zip(P_[:-1],P_[1:])]
    e.ob=39 # lampara de forja y cristal de colores sobre la mesa
    e.fl=1;e.grupo();e.cap((0,78,2),(0,66,2),.35,.35,'oro');e.grupo();e.cil((0,64.8,2),4.6,1.2,1.6,'oro',0,None,.3);e.grupo();e.cil((0,58,2),4.4,5.4,5.2,'fan',0,None,.4);e.grupo();e.cil((0,51.6,2),2.0,4.6,1.4,'oro',0,None,.3);e.grupo();e.esf((0,49.2,2),1.1,'oro')
    for i in range(8):a=i*PI/4;e.grupo();e.cap((C(a)*4.7,52.8,2+S(a)*4.7),(C(a)*5.7,63.2,2+S(a)*5.7),.42,.42,'oro');[(e.grupo(),e.esf((C(a+PI/8)*5.1,y,2+S(a+PI/8)*5.1),1.0,('l_r','l_z','l_v','l_a')[(i+j)%4])) for j,y in enumerate((55.4,60.4))]
def jamon(e,p):
    e.ob=35;e.grupo();e.caja(p+V(0,.8,0),(7,.8,3.4),'mad',.4);e.grupo();e.cap(p+V(5.4,1,0),p+V(5.8,12.6,0),.6,.6,'pla');e.cap(p+V(4.6,12.6,0),p+V(7.,12.6,0),.7,.7,'pla');e.grupo();e.cap(p+V(-5.4,1,0),p+V(-5.4,4,0),.6,.6,'pla')
    e.grupo();e.esf(p+V(-2.6,6.6,0),(4.6,3.2,2.9),'coq',1.6,rz(.35));e.cap(p+V(0,7.6,0),p+V(5.4,12.2,0),2.3,1.,'coq',1.8);e.cap(p+V(5.4,12.2,0),p+V(8.2,14.8,0),1.,.8,'coq',.6);e.esf(p+V(8.8,15.4,0),(1.4,1.,1.),'neg',.3)
    e.grupo();e.esf(p+V(-2.2,8.1,.8),(3.4,1.9,2.4),'jam',.2,rz(.35));e.grupo();e.esf(p+V(-2.6,8.9,.5),(2.6,.9,2.),'gra',.2,rz(.35))
def belen(e,p):
    e.ob=36;e.grupo();e.caja(p+V(0,.3,0),(9,.3,5),'ver',.2);e.grupo();e.caja(p+V(0,3.4,-2.6),(4.6,3.2,.5),'mad',.2);[(e.grupo(),e.cap(p+V(sg*4.6,.4,1),p+V(sg*4.6,6.6,1),.4,.4,'caf')) for sg in(1,-1)];[(e.grupo(),e.caja(p+V(sg*2.6,7.6,-.6),(3.3,.35,2.9),'caf',.2,0,rz(-sg*.42))) for sg in(1,-1)];e.grupo();e.esf(p+V(0,10.2,.6),.9,'l_a')
    for x,z,h,m in((-1.8,.6,2.6,'azu'),(1.8,.4,2.8,'cob'),(6.4,1.,2.6,'mor'),(8.,1.6,2.5,'roj'),(-6.6,1.2,2.4,'ver')):e.grupo();e.cil(p+V(x,h*.5+.4,z),1.,.6,h*.5,m,0,None,.2);e.grupo();e.esf(p+V(x,h+1.2,z),.75,'per')
    e.grupo();e.caja(p+V(0,.9,1.4),(.9,.4,.6),'pan',.2);e.grupo();e.esf(p+V(0,1.5,1.4),.42,'per')
LUC=[]
def arbol(e,p):
    e.ob=40;e.fl=0;e.grupo();e.cil(p+V(0,3,0),4.4,5.4,3,'roj',0,None,.4);e.grupo();e.cap(p+V(0,5,0),p+V(0,14,0),1.6,1.4,'caf');r=rg(11)
    for k in range(9):
        y=11+k*5.2;R_=16.5*(1-k/9.6);e.grupo();e.cil(p+V(0,y+2.4,0),R_*.80,R_*.28,3.2,'ho2',1.2,None,.6);n=max(5,int(R_*1.1))
        for i in range(n):a=i*2*PI/n+k*.6;q=p+V(C(a)*R_*.62,y+1.4,S(a)*R_*.62);e.cap(q,p+V(C(a)*R_,y-1.6+r.uniform(-.5,.5),S(a)*R_),1.7,.55,'ho1' if i%3 else 'ho2',.9)
    MB=['roj','oro','azu','cor','pla'];
    for k in range(34):
        t=k/34;y=11+t*42;R_=16.*(1-(y-11)/50);a=k*2.399;q=p+V(C(a)*R_*.93,y,S(a)*R_*.93)
        if S(a)>-.5:e.grupo();e.esf(q,1.25,MB[k%5]);e.grupo();e.cap(q+V(0,1.1,0),q+V(0,1.6,0),.3,.3,'oro')
    e.fl=1
    for k in range(46):
        t=k/46;y=10+t*44;R_=17.*(1-(y-10)/52);a=k*1.35+.4;LUC.append((p+V(C(a)*R_*.98,y,S(a)*R_*.98),.62,k)) if S(a)>-.4 else 0
    e.grupo();c=p+V(0,60.5,0);[e.cap(c,c+V(S(i*2*PI/5)*3.6,C(i*2*PI/5)*3.6,0),1.15,.25,'l_a',.4) for i in range(5)];e.fl=0
    for x,z,h,m,m2 in((8,12,3.,'cor','oro'),(-7,13,3.8,'azu','pla'),(14,7,2.4,'ver','roj'),(1,16,2.2,'mor','oro')):e.grupo();e.caja(p+V(x,h,z),(h*1.1,h,h*.9),m,.3);e.grupo();e.caja(p+V(x,h,z),(h*.18,h*1.03,h*.93),m2,.1);e.grupo();[e.esf(p+V(x+s_*h*.35,h*2.1,z),(h*.4,h*.24,h*.25),m2,.3) for s_ in(1,-1)]
def bombillas(e,t): # guirnaldas que parpadean
    e.fl=1;e.ob=41;M_=('l_r','l_a','l_v','l_z','l_m')
    if not hasattr(bombillas,'P'):
        B=[]
        for a,b,cc in(((-82,70,ZB+5),(-38,67,ZB+6),8),((-38,67,ZB+6),(0,73,ZB+6),6),((0,73,ZB+6),(38,67,ZB+6),6),((38,67,ZB+6),(82,70,ZB+5),8)):B+=[p-V(0,1.4,0) for p in cate(a,b,cc,12)[1:-1]]
        for sg in(1,-1):
            for z0 in(-55,5,65):B+=[p-V(0,1.4,0) for p in cate((sg*78,70,z0),(sg*78,70,z0+60),8,12)[1:-1]]
        bombillas.P=[(p,.95,i) for i,p in enumerate(B)]
    for p,r,i in bombillas.P+LUC:
        on=S(t*2.6+i*1.7)+.55*S(t*1.1+i*.9);e.grupo();e.esf(p,r*(1. if on>-.5 else .72),M_[i%5] if on>-.5 else 'mao')
def reloj(e,seg):
    """seg: segundos hasta las doce (negativo despues)"""
    p=V(-46,52,ZB+1.2);e.ob=42;e.fl=1;e.grupo();e.cil(p-V(0,0,.6),8.4,8.4,.7,'mao',0,rx(PI/2),.4);e.grupo();e.toro(p+V(0,0,1.),7.4,.75,'oro',0,rx(PI/2));e.grupo();e.cil(p+V(0,0,.6),7.,7.,.6,'bla',0,rx(PI/2),.1)
    for i in range(12):a=i*PI/6;d=V(S(a),C(a),0);k=1.2 if i%3==0 else .7;e.grupo();e.cap(p+d*(6.2-k)+V(0,0,1.35),p+d*6.2+V(0,0,1.35),.26,.26,'neg')
    T=12*3600-seg;h=T/43200*2*PI;m=(T%3600)/3600*2*PI;s=np.floor(T%60)/60*2*PI
    for a,l,w,mt in((h,3.7,.42,'neg'),(m,5.6,.32,'neg'),(s,5.9,.16,'roj')):d=V(S(a),C(a),0);e.grupo();e.cap(p-d*.9+V(0,0,1.7),p+d*l+V(0,0,1.7),w,w*.7,mt)
    e.grupo();e.esf(p+V(0,0,1.9),.6,'oro')
# ------------------------------------------------------------------ mesa
YT=13.6;RX,RZ=27.,13.5;ZC=3.
SI=dict(nacho=(-33.2,4.6,1.02),joaquin=(-17.6,-13.2,.34),fran=(0,-15.6,0.),joserra=(17.6,-13.2,-.34),jose=(33.4,4.6,-1.02)) # x, z, hacia donde mira
def sitio(q):x,z,w=SI[q];return V(x,0,z),w
def en(q,u,v,y=0): # punto de la mesa delante de cada uno: u a su lado (derecha de la imagen), v hacia el centro
    p,w=sitio(q);f=V(S(w),0,C(w));l=V(C(w),0,-S(w));return p+f*v+l*u+V(0,YT+y,0)
def plato(e,p,r=3.2,m='bla'):e.grupo();e.cil(p+V(0,.25,0),r*.62,r,.25,m,0,None,.12);e.grupo();e.toro(p+V(0,.5,0),r*.92,.18,'oro' if m=='bla' else m)
def gamba(e,p,a,k=1.,m='gam'):
    e.grupo();n=6;P_=[p+ry(a)@V(C(.3+i*.62)*1.25*k,S(.3+i*.62)*.35*k+.35,S(.3+i*.62)*1.25*k-1.) for i in range(n)]
    for i in range(n-1):e.cap(P_[i],P_[i+1],(.62-.07*i)*k,(.55-.07*i)*k,m if i%2 else 'gav',.1)
    e.cap(P_[0],P_[0]+ry(a)@V(.5,.3,-.9)*k,.6*k,.25*k,m,.2);[e.cap(P_[0]+V(0,.2,0),P_[0]+ry(a)@V(1.4*s_,.9,-2.2)*k,.09,.06,'cob') for s_ in(.3,1.)];e.esf(P_[0]+ry(a)@V(.35,.45,-.35)*k,.17*k,'neg')
def botella(e,p,m,et,cap,h=1.):
    k=.80;h=h*k;e.grupo();e.cil(p+V(0,3.1*h,0),1.55*k,1.55*k,3.1*h,m,.0,None,.35);e.cap(p+V(0,6.2*h,0),p+V(0,7.6*h,0),1.3*k,.62*k,m,1.2);e.cap(p+V(0,7.6*h,0),p+V(0,9.8*h,0),.60*k,.55*k,m,.3);e.grupo();e.cil(p+V(0,3.*k,0),1.68*k,1.68*k,1.35*k,et,0,None,.1);e.grupo();e.cil(p+V(0,9.2*h,0),.74*k,.70*k,1.0*k,cap,0,None,.15)
def copa(e,p,R_=I3,liq='cav',niv=.62,tipo='flauta',sola=0):
    """p: base de la copa"""
    q=lambda *v:p+R_@V(*v);ob=e.ob;fl=e.fl;e.fl=3
    if tipo=='flauta':
        e.grupo();e.cil(q(0,.12,0),1.35,1.25,.12,'pla',0,R_,.08);e.cap(q(0,.2,0),q(0,2.5,0),.2,.22,'pla',.4);e.cil(q(0,4.9,0),.75,1.22,2.4,'pla',.5,R_,.12)
        if niv>.03:e.fl=1;e.grupo();h=2.2*niv;e.cil(q(0,2.75+h,0),.62,.62+.42*niv,h,liq,0,R_,.06);e.grupo();e.cil(q(0,2.75+2*h,0),.62+.42*niv,.6+.42*niv,.1,'esp' if liq in('cav','cer') else liq,0,R_,.05)
    else:
        e.grupo();e.cil(q(0,.12,0),1.5,1.4,.12,'pla',0,R_,.08);e.cap(q(0,.2,0),q(0,2.6,0),.2,.22,'pla',.4);e.cil(q(0,4.4,0),1.25,1.55,1.7,'pla',.9,R_,.35)
        if niv>.03:e.fl=1;e.grupo();h=1.45*niv;e.cil(q(0,3.0+h,0),1.02,1.30,h,liq,0,R_,.15)
    e.ob=ob;e.fl=fl
def tenedor(e,p,d,arriba=V(0,1,0),com=None):
    d=np.asarray(d,float);d/=np.linalg.norm(d);u=np.cross(d,arriba);u/=np.linalg.norm(u)+1e-6;e.grupo();e.cap(p-d*2.2,p+d*2.4,.24,.2,'pla');e.cap(p+d*2.4-u*.45,p+d*2.4+u*.45,.22,.22,'pla');[e.cap(p+d*2.4+u*k,p+d*4.1+u*k,.14,.1,'pla') for k in(-.45,0,.45)]
    if com:e.grupo();e.esf(p+d*4.,(.9,.8,.8),com)
def mesa(e):
    e.ob=50;e.fl=0;D_=np.diag([1.,1.,RX/RZ]);e.grupo();e.cil((0,YT-.7,ZC),RX,RX,.45,'man',0,D_,.25);e.grupo();e.cil((0,7,ZC),RX+1.3,RX+.2,6.2,'man',0,D_,.1)
    for i in range(44):a=i*2*PI/44;x,z=S(a),C(a);e.cap((x*(RX+.1),YT-1.2,ZC+z*(RZ+.1)),(x*(RX+1.6),.8,ZC+z*(RZ+1.6)),.5,1.15,'man',1.3)
    for i in range(44):a=i*2*PI/44;e.grupo() if i==0 else 0;x,z=S(a),C(a);a2=(i+1)*2*PI/44;e.cap((x*(RX+.35),YT-1.4,ZC+z*(RZ+.35)),(S(a2)*(RX+.35),YT-1.4,ZC+C(a2)*(RZ+.35)),.34,.34,'oro')
    e.grupo();e.caja((0,YT+.02,ZC+1.),(17.6,.06,3.1),'t_cam',.02,0,rx(-PI/2)@I3) if 0 else e.caja((0,YT+.02,ZC+1.),(23,3.1,.06),'t_cam',.02,0,rx(-PI/2))
    # guirnalda de pino con luces y lazos por delante del mantel
    e.ob=49;n=7;A0=[(-1.12+i*2.24/n) for i in range(n+1)];PF_=lambda a,y:V(S(a)*(RX+1.1),y,ZC+C(a)*(RZ+1.1));r=rg(31)
    for a,b in zip(A0[:-1],A0[1:]):
        P_=[PF_(a+(b-a)*u,YT-1.6-4.2*4*u*(1-u)*.8) for u in np.linspace(0,1,9)];e.grupo()
        for p,q in zip(P_[:-1],P_[1:]):e.cap(p,q,.62,.62,'ho1',.15);u=r.normal(size=3)*.8;e.cap(p-u,p+u,.28,.16,'ho2')
        for k,p in enumerate(P_[1:-1]):
            if k%2:e.grupo();e.esf(p+V(0,-.5,.5),.55,('oro','roj')[k//2%2])
            else:LUC.append((p+V(0,-.55,.6),.36,k*3+int(a*9)))
    for a in A0:p=PF_(a,YT-1.4)+V(0,0,.4);e.grupo();[e.esf(p+V(s_*1.0,.25,0),(1.05,.62,.4),'roj',.2,rz(s_*.35)) for s_ in(1,-1)];e.cap(p,p+V(-.7,-2.2,.3),.32,.42,'roj');e.cap(p,p+V(.7,-2.2,.3),.32,.42,'roj');e.grupo();e.esf(p+V(0,.1,.35),.42,'oro')
    t=lambda x,z,y=0:V(x,YT+y,ZC+z)
    # centro: fuente de gambas, paella, jamon, queso, pinchos, velas, uvas
    e.ob=51;r=rg(6);p=t(-7.6,4.6);e.grupo();e.cil(p+V(0,.35,0),3.4,5.0,.35,'pla',0,np.diag([1,1,1.35]),.15);e.grupo();e.esf(p+V(0,.7,0),(4.,.6,2.7),'lec')
    for i in range(15):a=i*2.4;q=np.sqrt(i/15);gamba(e,p+V(C(a)*3.1*q,.75+.75*(1-q),S(a)*1.9*q),a+r.uniform(-.4,.4),.92)
    e.grupo();e.esf(p+V(3.6,1.2,1.3),(.9,.8,.8),'lim');e.grupo();e.esf(p+V(-3.5,1.1,1.6),(.9,.8,.8),'lim')
    e.ob=52;p=t(7.4,4.6);e.grupo();e.cil(p+V(0,.6,0),4.6,5.1,.6,'hie',0,None,.15);e.grupo();e.cil(p+V(0,.95,0),4.6,4.7,.32,'arr',0,None,.2);[(e.grupo(),e.toro(p+V(s_*5.6,1.,0),1.,.3,'hie')) for s_ in(1,-1)]
    for i in range(40):a=i*2.399;q=np.sqrt((i+.5)/40)*4.2;e.grupo();e.esf(p+V(C(a)*q,1.28,S(a)*q),(.42,.22,.42),('arr','roj','arr','ver','cor_')[i%5])
    for i in range(6):a=i*PI/3+.3;gamba(e,p+V(C(a)*2.8,1.3,S(a)*2.8),a+PI/2,.85)
    for i in range(7):a=i*2*PI/7;e.grupo();e.esf(p+V(C(a)*3.9,1.5,S(a)*3.9),(.8,.34,.5),'neg',0,ry(-a));e.grupo();e.esf(p+V(C(a)*3.85,1.68,S(a)*3.85),(.55,.22,.32),'gam',0,ry(-a))
    e.ob=53;p=t(.2,7.6);plato(e,p,3.6,'azu')
    for i in range(13):a=i*2.4;q=np.sqrt(i/13)*2.7;e.grupo();e.esf(p+V(C(a)*q,.75+.02*i,S(a)*q),(1.25,.16,.8),'jam',0,ry(a)@rz(.12));e.grupo();e.esf(p+V(C(a)*q+.3,.86+.02*i,S(a)*q),(.8,.13,.2),'gra',0,ry(a)@rz(.12))
    e.ob=54;p=t(-16.4,3.6);e.grupo();e.caja(p+V(0,.35,0),(3.4,.35,2.5),'mad',.2,0,ry(.3));[(e.grupo(),e.caja(p+ry(.3)@V(-2.1+i*.95,1.3,.2+.2*(i%2)),(.36,.95,1.3),'que',.1,0,ry(.3)@rz(.25)),e.grupo(),e.caja(p+ry(.3)@V(-2.1+i*.95,1.3,1.6+.2*(i%2)),(.38,1.,.16),'coq',.05,0,ry(.3)@rz(.25))) for i in range(5)]
    e.ob=55;p=t(16.6,3.9);plato(e,p,3.2,'tur2') # pinchos morunos
    for i in range(5):
        a=.5+i*.28;d=V(C(a),.06,S(a));q=p+V((i-2)*.5,1.+.12*i,(2-i)*.45);e.grupo();e.cap(q-d*3.6,q+d*3.9,.12,.1,'mig');[(e.grupo(),e.caja(q+d*u,(.62,.55,.55),'coq' if j%2 else 'cob',.2,0,ry(-a+.2*j))) for j,u in enumerate((-2.1,-.8,.5,1.8))]
    e.ob=56 # velas y centro de flor de pascua
    p=t(0,.6);e.grupo();e.cil(p+V(0,.8,0),1.8,2.2,.8,'oro',0,None,.2)
    for i in range(9):a=i*2*PI/9;e.grupo();e.esf(p+V(C(a)*1.7,1.8+.3*(i%2),S(a)*1.7),(1.5,.3,.7),'roj' if i%3 else 'ho1',0,ry(-a)@rz(.35))
    for x in(-3.9,3.9):q=t(x,.2);e.grupo();e.cil(q+V(0,.3,0),1.2,.9,.3,'oro',0,None,.1);e.grupo();e.cil(q+V(0,2.2,0),.62,.58,1.9,'roj',0,None,.12)
    e.ob=57;botella(e,t(-8.9,-8.6),'bov','cav','oro',.95);botella(e,t(9.,-8.6),'bot','esp','roj',.95);botella(e,t(-24.2,-1.2),'boa','esp','oro',.82);botella(e,t(-22.4,-4.4),'bov','cav','oro');botella(e,t(24.4,-1.4),'bov','cav','oro',.95);botella(e,t(22.6,-4.6),'boa','esp','oro',.8)
    e.ob=58;p=t(-1.6,-4.6) # pan, aceitunas, turron
    p=t(-12.6,8.8);plato(e,p,2.2,'cob');[(e.grupo(),e.esf(p+V(C(i*2.4)*1.3*np.sqrt(i/9),.8+.1*(i%2),S(i*2.4)*1.3*np.sqrt(i/9)),.52,'oli')) for i in range(9)]
    p=t(12.8,9.);plato(e,p,2.6);[(e.grupo(),e.caja(p+V(-1.2+.85*(i%4),.8+.62*(i//4),.3*(i%2)),(.38,.3,1.2),('tur','cho')[i%2],.08,0,ry(.4))) for i in range(7)]
    p=t(-3.4,-4.4);e.grupo();e.cil(p+V(0,.7,0),2.0,2.6,.7,'pan',0,np.diag([.85,1,1.2]),.2);[(e.grupo(),e.esf(p+V(-1.4+i*.9,1.6,.2*(i%2)),(.95,.7,1.3),'pan',0,ry(.5)),e.grupo(),e.esf(p+V(-1.4+i*.9,2.0,.6),(.6,.35,.7),'mig',0,ry(.5))) for i in range(4)]
    # cada comensal: plato a medias, servilleta, cubiertos, cuenco de uvas
    CO=dict(fran=('jam','gam','que'),jose=('gam','pan','coq'),joserra=('que','oli','jam'),nacho=('coq','lec','arr'),joaquin=('gam','arr','gam'))
    for k,q in enumerate(QUI):
        e.ob=60+k;p=en(q,0,8.2);plato(e,p,2.9);r=rg(20+k);_,w=sitio(q)
        for i in range(8 if q!='joaquin' else 15):a=r.uniform(0,6.3);d=r.uniform(0,1.6);e.grupo();e.esf(p+V(C(a)*d,.7+(.35 if i>7 else 0),S(a)*d),V(r.uniform(.45,.8),r.uniform(.25,.42),r.uniform(.4,.65)),CO[q][i%3],0,ry(a))
        if q in('joaquin','jose'):[gamba(e,p+V(-1.+.9*i,.7+.3*(i%2),.5-.5*i),i*1.7,.8) for i in range(3 if q=='joaquin' else 2)]
        n=en(q,-3.8,8.);e.grupo();e.caja(n+V(0,.12,0),(1.1,.12,1.7),'roj',.08,0,ry(w+.2));e.grupo();e.caja(n+V(.1,.3,.2),(.9,.1,1.),'bla',.08,0,ry(w+.5))
        c=en(q,3.9,8.);f=V(S(w),0,C(w));e.grupo();e.cap(c+V(0,.2,0)-f*1.8,c+V(0,.2,0)+f*.6,.22,.22,'pla');e.cap(c+V(0,.2,0)+f*.6,c+V(0,.2,0)+f*2.,.30,.12,'pla')
        u=en(q,-3.6,11.4) if q!='fran' else en(q,-3.6,11.);e.grupo();e.cil(u+V(0,.5,0),.8,1.35,.5,'bla',0,None,.1);[(e.grupo(),e.esf(u+V(C(i*2.4)*.85*np.sqrt(i/12),1.05+.18*(i%3),S(i*2.4)*.85*np.sqrt(i/12)),.36,'uva')) for i in range(12)]
    # sillas
    for k,q in enumerate(QUI):
        e.ob=70+k;p,w=sitio(q);e.pon(ry(w),p);[(e.grupo(),e.cap((sg*4.6,0,-3.6),(sg*4.8,21.,-5.6),.8,.75,'mao'),e.grupo(),e.esf((sg*4.8,21.8,-5.7),1.,'oro')) for sg in(1,-1)];[(e.grupo(),e.caja((0,y,-4.9-.08*(y-12)),(4.6,1.1,.5),'mad',.3)) for y in(13,16.6,20)];e.grupo();e.caja((0,9.,0),(5.4,1.,4.8),'bur',.5);e.fin()
def llamas(e,t):
    e.fl=1;e.ob=80
    for i,x in enumerate((-3.9,3.9)):q=V(x,YT+4.3,ZC+.2);k=S(t*11+i*2)*.12+S(t*17.3+i)*.08;e.grupo();e.cap(q,q+V(k,1.0+.15*S(t*13+i),0),.36,.10,'lla',.3)
    e.fl=0
