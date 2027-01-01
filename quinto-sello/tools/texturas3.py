"""Version 3: texturas pintadas a brochazos (256x256 periodicas, 32 px por casilla). Suelos -> gfx3/suelos.dat (columna de capas); paredes -> gfx3/muros.dat; huecos de fachada -> gfx3/huecos.dat"""
import os,sys,json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from pintor import ruido,ramp,hx
A=os.path.dirname(os.path.abspath(__file__));SAL=A+'/../game/gfx3/';N=256
def C(s):return np.array([hx(x) for x in s.split()],float)
def mapa(v,K): # valor 0..1 -> color interpolado en la escala K
    v=np.clip(v,0,.9999)*(len(K)-1);i=v.astype(int);f=(v-i)[...,None];return K[i]*(1-f)+K[np.minimum(i+1,len(K)-1)]*f
def brocha(im,seed,n,l,w,ang=None,jit=9.,al=.75,mez=5,mas=None):
    """brochazos: cada uno toma el color de un punto cercano y lo arrastra. ang: angulo fijo o None"""
    r=np.random.default_rng(seed);H=im.shape[0];o=im.copy();R=int(max(l,w)+2);yy,xx=np.mgrid[-R:R+1,-R:R+1]
    for _ in range(n):
        x,y=r.integers(0,H,2)
        if mas is not None and not mas[y,x]:continue
        a=(r.uniform(0,np.pi) if ang is None else ang+r.normal(0,.25));c,s=np.cos(a),np.sin(a);L_,W_=l*r.uniform(.5,1.2),w*r.uniform(.6,1.2);u=xx*c+yy*s;v=-xx*s+yy*c;m=(u/L_)**2+(v/W_)**2<1
        q=im[(y+int(r.integers(-mez,mez+1)))%H,(x+int(r.integers(-mez,mez+1)))%H]+r.normal(0,jit)+r.normal(0,jit*.35,3);Y,X=(y+yy[m])%H,(x+xx[m])%H;o[Y,X]=o[Y,X]*(1-al)+q*al
    return np.clip(o,0,255)
def nz(k,s,o=3):return ruido(N,k,s,o)
def manchas(im,c,k,s,u,al=.7,fe=.06): # manchas irregulares de otro color
    v=nz(k,s,4);m=np.clip((v-u)/fe,0,1)[...,None]*al;return im*(1-m)+mapa(nz(6,s+1,2),c)*m
def grietas(im,s,n,c=(38,30,40),largo=60,al=.75):
    r=np.random.default_rng(s);o=im.copy()
    for _ in range(n):
        x,y=r.uniform(0,N,2);a=r.uniform(0,6.28)
        for i in range(int(r.uniform(.4,1)*largo)):
            a+=r.normal(0,.35);x+=np.cos(a);y+=np.sin(a);Y,X=int(y)%N,int(x)%N;o[Y,X]=o[Y,X]*(1-al)+np.array(c)*al
            if r.random()<.35:o[(Y+1)%N,X]=o[(Y+1)%N,X]*(1-al*.5)+np.array(c)*al*.5
            o[(Y-1)%N,X]=np.minimum(255,o[(Y-1)%N,X]*1.05)
    return o
# ---------------------------------------------------------------- suelos
def asfalto(s=1):
    im=mapa(nz(22,s)*.6+nz(4,s+1,2)*.4,C('564c4e 625658 6c6060 786a66'));im=manchas(im,C('4c4448 58504f'),24,s+2,.62,.6);im=manchas(im,C('80726a 8a7a6e'),16,s+3,.68,.5);im=brocha(im,s,5200,6,2.2,None,5,.7);im=grietas(im,s+4,9,(44,38,44),70);r=np.random.default_rng(s)
    for _ in range(700):y,x=r.integers(0,N,2);im[y,x]*=r.choice([.8,1.16])
    return im
def juntas(im,lx,ly,ofs,s,c,an=1,desg=.5,luz=1.09): # rejilla de losas con juntas sucias y desconchones
    y,x=np.mgrid[:N,:N];w=(nz(18,s+9,3)-.5)*3.2;X=x+w;Y=y+np.roll(w,31,0);f=(Y//ly).astype(int);X2=X+(f%2)*ofs;j=((X2%lx)<an)|((Y%ly)<an);k=((X2%lx)>=an)&((X2%lx)<an+1)|((Y%ly)>=an)&((Y%ly)<an+1);g=nz(7,s+5,3);o=im.copy();m=j&(g>.22);o[m]=o[m]*(1-.78)+np.array(c)*.78;o[k]=np.minimum(255,o[k]*luz);return o,(X2//lx).astype(int),f
def losa(s=5,K='a89678 b8a482 c6b28c d2be98',lx=42.667,ly=42.667,j=(112,92,72)):
    im=mapa(nz(26,s)*.5+nz(5,s+1,2)*.5,C(K));y,x=np.mgrid[:N,:N];r=np.random.default_rng(s);o,i_,f_=juntas(im,lx,ly,0,s,j);t=r.normal(0,1,(64,64));v=t[f_%64,i_%64][...,None];im=np.clip(im*(1+v*.045),0,255);im=brocha(im,s,3600,7,2.6,None,5,.6);im,_,_=juntas(im,lx,ly,0,s,j,2);im=manchas(im,C('8c8a50 7c8c4c'),9,s+7,.74,.55);im=grietas(im,s+4,10,(104,82,66),46,.6);return im
def adoquin(s=8,K='7c6c64 94826f a8957c b8a68c',l=16):
    y,x=np.mgrid[:N,:N];r=np.random.default_rng(s);base=mapa(nz(20,s)*.5+.25,C(K));f=y//l;X=x+(f%2)*(l//2);i=(X//l)%(N//l);t=r.normal(0,1,(N//l,N//l));cx=(X%l)-l/2+.5;cy=(y%l)-l/2+.5;d=(np.abs(cx)/(l*.5))**3+(np.abs(cy)/(l*.5))**3;im=base*(1+t[f,i][...,None]*.10);im=im*(1.10-.34*np.clip(d-.15,0,1))[...,None];im[d>.78]=im[d>.78]*.42+np.array([44,34,36])*.58;im=im*(1+np.clip(-cy/l,-.5,.5)[...,None]*.16);im=brocha(im,s,2400,3,1.6,None,5,.5,2);return manchas(im,C('70743c 7c8444'),8,s+3,.76,.5)
def tierra(s=12,K='7a5638 906840 a67c4c b88c58',pied=90):
    im=mapa(nz(24,s)*.55+nz(6,s+1,3)*.45,C(K));im=brocha(im,s,5600,6,2.6,None,7,.75);im=manchas(im,C('84803c 948c44'),14,s+6,.66,.5);r=np.random.default_rng(s)
    for _ in range(pied):y,x=r.integers(0,N,2);c=im[y,x];im[y,(x+np.arange(3))%N]=c*1.22;im[(y+1)%N,(x+np.arange(3))%N]=c*.66
    return im
def hierba(s=15,K='5c6428 747a30 8c8c38 a69c44',seca=.62):
    im=mapa(nz(26,s)*.5+nz(5,s+1,3)*.5,C(K));im=manchas(im,C('a08c3c b89c48'),20,s+2,seca,.6,.14);im=brocha(im,s,7600,5.5,1.5,-np.pi/2,9,.72,4);im=brocha(im,s+1,3200,4.5,1.2,-np.pi/2,13,.6,3);return im
def arena(s=18,K='c0a070 d0b07c dcbe8a e6cc9a'):
    im=mapa(nz(30,s)*.6+nz(5,s+1,2)*.4,C(K));y,x=np.mgrid[:N,:N];w=np.sin((y+(nz(20,s+3)-.5)*40)*2*np.pi/16);im*=(1+w*.022)[...,None];im=brocha(im,s,4200,7,1.8,.1,4,.6);r=np.random.default_rng(s)
    for _ in range(260):y,x=r.integers(0,N,2);im[y,x]*=r.choice([.72,1.12])
    return im
def roca(s=21,K='5c4c48 76625a 92796a b09680'):
    v=nz(20,s,4);g=np.hypot(nd.sobel(v,0,mode='wrap'),nd.sobel(v,1,mode='wrap'));im=mapa(v*.7+nd.sobel(v,0,mode='wrap')*-2.2+.12,C(K));im=brocha(im,s,3600,8,2.6,.5,7,.75);return grietas(im,s+4,16,(44,34,42),60,.7)
def hormigon(s=24,K='827c78 928b84 a29a90 b0a89c'):
    im=mapa(nz(28,s)*.5+nz(6,s+1,3)*.5,C(K));im=brocha(im,s,3600,9,2.4,0.,4,.6);im,_,_=juntas(im,128,64,0,s,(76,70,72),2);im=manchas(im,C('6c6260 7a6c62'),18,s+5,.68,.5);return grietas(im,s+2,7,(66,58,62),60)
def pista(s=27):return grietas(brocha(mapa(nz(26,s)*.5+nz(5,s+1,2)*.5,C('7e564a 8a6052 96695a a27664')),s,3200,7,2.2,None,5,.6),s,5)
def escombro(s=30):
    im=tierra(s,'5c4c48 74625a 8c786a a08c78',0);r=np.random.default_rng(s);i=Image.fromarray(im.astype(np.uint8));d=ImageDraw.Draw(i);K=C('a05038 b86848 b0a090 c8baa4 786c70 8c5040')
    for _ in range(210):
        x,y=r.uniform(6,N-10,2);a=r.uniform(0,3.14);l,w=r.uniform(3,9),r.uniform(2,5);c=K[r.integers(len(K))];P=[(x+np.cos(a)*u*l-np.sin(a)*v*w,y+np.sin(a)*u*l+np.cos(a)*v*w) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))];d.polygon([(p+1.6,q+2.2) for p,q in P],fill=(46,36,44));d.polygon(P,fill=tuple(int(v) for v in c));d.line([P[0],P[1]],fill=tuple(int(min(255,v*1.25)) for v in c))
    return np.array(i,float)
def plaza(s=33): # rombos crema y almagra
    y,x=np.mgrid[:N,:N];a=(x+y)%64;b=(x-y)%64;im=np.where(((a<32)^(b<32))[...,None],C('d8c4a0')[0],C('c0a684')[0]);d=np.abs((x%64)-32)+np.abs((y%64)-32);im=np.where((d<13)[...,None],C('a85c44')[0],im);im=np.where(((d>=13)&(d<16))[...,None],C('7c3c34')[0],im);im=np.where((d>58)[...,None],C('5c6468')[0],im);im=im*(1+(nz(14,s)[...,None]-.5)*.22);im=brocha(im,s,2600,4,2,None,5,.5,1);im,_,_=juntas(im,32,32,0,s,(110,88,72),1);return grietas(im,s,6,(90,70,64),40,.6)
def paseo(s=36):
    y,x=np.mgrid[:N,:N];im=mapa(nz(22,s)*.5+.25,C('d0bc98 dccaa6 e6d6b4'));w=(y+10*np.sin(x*2*np.pi/64))%64;im[(w<14)]=C('b8664a')[0];im[(w>=14)&(w<17)]=C('94483a')[0];im=im*(1+(nz(10,s+1)[...,None]-.5)*.2);im=brocha(im,s,2600,4,1.8,None,5,.5,1);im,_,_=juntas(im,16,16,8,s,(128,104,84),1);return im
def seco(s=39):return hierba(s,'746030 8c7438 a88c44 c0a450',.5)
def bosque(s=42):
    im=mapa(nz(22,s)*.5+nz(5,s+1,3)*.5,C('3c4028 4c5030 605c34 786a3c'));im=brocha(im,s,6400,5,2,None,10,.75);return manchas(im,C('84683c 94743c'),12,s+4,.64,.55,.1)
def maleza(s=45):return manchas(tierra(s,'8c6030 a47034 b8823c c89648',40),C('7c8034 949038'),10,s+4,.52,.8,.1)
def tablas(s=50,K='5c4030 744e36 8c6040 a4744c',an=32,cl=1):
    y,x=np.mgrid[:N,:N];r=np.random.default_rng(s);f=y//an;t=r.normal(0,1,N//an);of=r.integers(0,N,N//an);l=128;v=nz(6,s,2);ve=np.sin((y*1.+np.sin((x+of[f])*2*np.pi/N*2)*3+v*9)*1.25)*.5+.5;im=mapa(ve*.45+.28+t[f]*.11,C(K));X=(x+of[f])%l;m=(y%an)<2;im[m]=im[m]*.34;h=X<2;im[h]=im[h]*.42;q=(y%an)==2;im[q]=np.minimum(255,im[q]*1.16);im=brocha(im,s,3000,12,1.2,0.,5,.6,2);r=np.random.default_rng(s+1)
    if cl:
        for i in range(N//an):
            for k in range(N//l):xx=(k*l-of[i])%N;[im.__setitem__(((i*an+dy)%N,(xx+dx)%N),(40,30,34)) for dy in(8,9,an-9,an-8) for dx in(6,7,-6,-7)]
    return im
def baldosa(s,K,l=32,j=(40,36,44),inc=None):
    y,x=np.mgrid[:N,:N];r=np.random.default_rng(s);M=N//l;t=r.normal(0,1,(M,M));im=mapa(np.clip(nz(16,s)*.35+nz(4,s+1,2)*.25+.2+t[y//l,x//l]*.10,0,1),C(K));a,b=x%l,y%l;im*=(1+.13*((a<3)|(b<3))-.20*((a>l-4)|(b>l-4)))[...,None]
    if inc is not None:
        d=np.abs(a-l/2+.5)+np.abs(b-l/2+.5);c=C(inc);m=((x//l+y//l)%2==0);im[m&(d<l*.20)]=c[0];im[m&(d>l*.34)&(d<l*.42)]=c[-1]
    im=brocha(im,s,2600,5,2,None,5,.5,1);im[(a<1)|(b<1)]=np.array(j);return grietas(im,s+3,9,j,50,.7)
def damas(s,a_,b_,l=32):
    y,x=np.mgrid[:N,:N];m=((x//l+y//l)%2==0);v=nz(18,s)*.5+nz(5,s+1,2)*.3+.1;im=np.where(m[...,None],mapa(v,C(a_)),mapa(v,C(b_)));a,b=x%l,y%l;im*=(1+.10*((a<2)|(b<2))-.16*((a>l-3)|(b>l-3)))[...,None];im=brocha(im,s,2000,9,1.2,.6,6,.5,1);return grietas(im,s+2,6,(60,48,70),40,.5)
def hidra(s,a_,b_,c_,tipo): # baldosa hidraulica de casa antigua
    l=32;y,x=np.mgrid[:N,:N];X,Y=np.abs(x%l-15.5),np.abs(y%l-15.5);d=X+Y;rr=np.hypot(X,Y);k=np.zeros((N,N),int);p=((x//l+y//l)%2==0)
    if tipo==0:k[(d>12)&(d<16)]=1;k[d<6]=2;k[d>25]=2;q=np.zeros_like(k);q[rr>17]=1;q[d<4]=1;k=np.where(p,k,q)
    elif tipo==1:k[(rr>10)&(rr<13.5)]=1;k[rr<5]=2;k[(X<2)&(Y<10)|(Y<2)&(X<10)]=2;k[d>26]=1
    else:k[(X>11.6)&(Y>11.6)]=1;k[d<8]=2;q=np.zeros_like(k);q[(np.abs(X-Y)<2)&(d<26)]=1;q[rr<4]=2;k=np.where(p,k,q)
    im=np.stack([C(a_)[0],C(b_)[0],C(c_)[0]])[k]*(1+(nz(14,s)[...,None]-.5)*.20);im=brocha(im,s,2200,3,1.6,None,5,.5,1);im[(x%l<1)|(y%l<1)]*=.66;return grietas(im,s+2,5,(80,66,70),40,.5)
def runas(s=70):
    im=baldosa(s,'2c2848 3a3460 484278 5a5494',64,(20,16,40));i=Image.fromarray(im.astype(np.uint8));d=ImageDraw.Draw(i);r=np.random.default_rng(s)
    for a in range(4):
        for b in range(4):
            if (a+b)%2:continue
            x,y=a*64+32,b*64+32;c=(64,150,160);d.ellipse((x-17,y-17,x+17,y+17),outline=c);k=int(r.integers(3,6));P=[(x+12*np.cos(6.283*q/k+.3),y+12*np.sin(6.283*q/k+.3)) for q in range(k)];d.polygon(P,outline=c)
    return np.array(i,float)
SUELOS=dict(asfalto=asfalto,losa=losa,adoquin=adoquin,tierra=tierra,hierba=hierba,arena=arena,roca=roca,hormigon=hormigon,pista=pista,escombro=escombro,plaza=plaza,paseo=paseo,seco=seco,bosque=bosque,maleza=maleza,jardin=lambda:hierba(48,'44602c 587434 6c8a3c 88a048',.74),
 aljibe=lambda:baldosa(52,'44605c 54746c 64867c 7a9a8c',32,(26,40,46)),raices=lambda:manchas(tierra(53,'503c2c 664c34 7c5e3e 8c6e48',60),C('486430 5c7c3a'),14,54,.5,.85,.12),cueva=lambda:roca(55,'4c3c38 62504a 7a6456 907a68'),barco=lambda:tablas(56,'5c4434 785840 92704c aa865c'),fuerte=lambda:adoquin(57,'6a5450 846a5c 9c806c ae947c',32),inundada=lambda:baldosa(58,'3c6c80 4c8094 5c94a6 78acb8',32,(28,48,70),'d08868 a85c50'),espejo=lambda:damas(59,'b8a0cc c8b4d8 d4c4e0','4c3868 5c4680 6c5494'),sello=runas,albero=lambda:arena(61,'b88848 c89854 d4a660 deb470'),faro=lambda:tablas(62,'6c5440 8c6e50 a4845e ba9a70'),
 h_bar=lambda:hidra(63,'e0ccb0','b0503c','2c7c74',0),h_yamina=lambda:hidra(64,'e0ccb0','cc8a3c','b0503c',1),h_abuela=lambda:hidra(65,'e4d4bc','44709c','b85c70',2),tarima=lambda:tablas(66,'6c4028 845030 9c6038 b07444',32),gres=lambda:baldosa(67,'8c8c86 9c9c94 acaca2 bcbcb0',32,(92,90,90)),tarimaz=lambda:tablas(68,'506470 607684 748c98 8aa0aa',32),clinica=lambda:damas(69,'c8d4d4 d4e0e0 dce8e8','88aca8 98bab4 a8c8c0'),tarimos=lambda:tablas(71,'4c2c20 603828 744632 88563e',32),
 h_cafe=lambda:hidra(72,'e4d8c4','3c4c5c','c89c48',0),h_portal=lambda:damas(73,'dcd4c8 e4dcd0 ece6dc','3a3438 463e42 52484c'),h_tet=lambda:hidra(74,'dcc8a0','2c6c70','c0603c',2),h_barb=lambda:damas(75,'e8e4dc f0ece4 f4f0ea','9c3c40 a8484a b45454'))
# ---------------------------------------------------------------- paredes: en gris medio (128 = el tinte tal cual)
def g3(v):return np.repeat(v[...,None],3,2)
def m_revoco(s=101):
    v=118+nz(40,s,4)*26;im=g3(v);im=brocha(im,s,3000,10,3.4,None,5,.6);r=np.random.default_rng(s);w=nz(9,s+2,4);m=w>.80;im[m]=im[m]*.80;e=m&~np.roll(m,1,0);im[e]*=1.3;return grietas(im,s+3,7,(74,70,78),70,.6)
def m_ladrillo(s=103): # hilada de 8 px, ladrillo de 22
    y,x=np.mgrid[:N,:N];r=np.random.default_rng(s);h=8;l=256/12;f=y//h;X=(x+(f%2)*l/2)%N;i=(X//l).astype(int)%12;t=r.normal(0,1,(32,12))[f,i];K=np.stack([118+t*13,108+t*14,104+t*13],2);m=((y%h)<2)|((X%l)<2);K[m]=(164,158,150);K[(y%h==2)&~m]*=1.1;K*=(1+(nz(20,s)[...,None]-.5)*.22);return brocha(K,s,1300,3,1.2,0.,7,.5,1)
def m_sillar(s=105):
    y,x=np.mgrid[:N,:N];r=np.random.default_rng(s);h=21.333;f=(y//h).astype(int);im=np.zeros((N,N));o=np.zeros((N,N),bool)
    for j in range(12):
        c=np.cumsum(r.integers(26,46,12));c=c[c<N-14];c=np.r_[0,c];q=f==j;k=np.searchsorted(c,x[q],'right')-1;im[q]=122+r.normal(0,11,len(c)+1)[k];o[q]|=(x[q]-c[k])<2
    o|=(y%h)<2;im+=(nz(7,s+1,3)-.5)*34;im[o]=70;im[np.roll(o,2,0)&~o]*=1.14;return brocha(g3(im),s,2200,5,2,None,5,.5,1)
def m_madera(s=107):
    y,x=np.mgrid[:N,:N];r=np.random.default_rng(s);a=21.333;f=(x//a).astype(int);t=r.normal(0,1,13)[f];v=122+t*9+np.sin((x+np.sin(y*2*np.pi/N*2+t*3)*3+nz(6,s,2)*8)*1.5)*9;v[(x%a)<1.6]=58;return brocha(g3(v),s,2200,12,1.2,np.pi/2,5,.6,1)
def m_chapa(s=109):
    y,x=np.mgrid[:N,:N];v=126+np.sin(x*2*np.pi/8)*22+(nz(30,s,3)-.5)*30;im=g3(v);im[(y%128)<2]*=.6;m=nz(12,s+2,4)>.74;im[m]=im[m]*np.array([.92,.66,.48]);return brocha(im,s,1400,7,1.2,np.pi/2,5,.5,1)
def m_teja(s=111): # y = pendiente
    y,x=np.mgrid[:N,:N];r=np.random.default_rng(s);a,b=10.667,16;f=(y//b).astype(int);i=(x//a).astype(int);u=(x%a)/a-.5;w=(y%b)/b;v=(136-np.abs(u)**2*190+r.normal(0,9,(16,25))[f,i]);v[np.abs(u)>.40]=62;v*=(.80+.30*w);v[(y%b)<2]=66;return brocha(g3(v),s,1500,4,1.4,np.pi/2,7,.5,1)
def m_azotea(s=113):
    y,x=np.mgrid[:N,:N];im=g3(118+nz(34,s,4)*24);im,_,_=juntas(im,16,16,0,s,(92,88,90),1,1.05);im=brocha(im,s,2000,9,3,None,6,.55);m=(nz(26,s+5,4)[...,None]-.62).clip(0,.2)*2.2;im=im*(1-m)+np.array([84,86,96])*m;return im
def m_grava(s=115):
    im=g3(116+nz(30,s,4)*26);r=np.random.default_rng(s);im*=r.normal(1,.09,(N,N))[...,None];im=brocha(im,s,2600,6,2.6,None,6,.55);m=(nz(34,s+5,4)[...,None]-.58).clip(0,.16)*3.;return im*(1-m)+np.array([86,90,104])*m
def m_hormi(s=117):return grietas(brocha(g3(118+nz(30,s,4)*26),s,2600,10,2.6,np.pi/2,5,.55),s,7,(78,74,80),60,.6)
def m_roca(s=119):im=roca(s,'484848 6a6a6a 8e8e8e b4b4b4');return im
def m_azulejo(s=121):
    y,x=np.mgrid[:N,:N];l=16;X,Y=np.abs(x%l-7.5),np.abs(y%l-7.5);d=X+Y;im=np.full((N,N,3),158.);im[d<4]=(112,120,150);im[(d>6)&(d<9)]=(104,128,128);im[(x%l<1)|(y%l<1)]=92;return im*(1+(nz(20,s)[...,None]-.5)*.16)
def m_metal(s=123):return brocha(g3(122+nz(20,s,3)*14),s,1800,9,1.2,0.,6,.5)
def m_tela(s=125):y,x=np.mgrid[:N,:N];return g3(124+((x+y)%4<2)*6+(nz(14,s,3)-.5)*26)
def m_rollo(s=127):y,x=np.mgrid[:N,:N];v=128+np.cos((y%8)/8*6.283)*-22;v[(y%8)<1]=70;return g3(v+(nz(24,s,3)-.5)*22)
MUROS=[('liso',lambda:brocha(g3(122+nz(20,99,3)*12),99,1500,8,2.5,None,4,.5)),('revoco',m_revoco),('ladrillo',m_ladrillo),('sillar',m_sillar),('madera',m_madera),('chapa',m_chapa),('teja',m_teja),('azotea',m_azotea),('grava',m_grava),('hormi',m_hormi),('roca',m_roca),('azulejo',m_azulejo),('metal',m_metal),('tela',m_tela),('rollo',m_rollo),('hoja',lambda:brocha(g3(104+nz(8,131,3)*52),131,4200,5,2.6,None,16,.8))]
def _u(a):
    q,n=a;f=dict(SUELOS) if q=='s' else dict(MUROS);a=np.asarray(f[n](),float);k=dict(tierra=.34,maleza=.28,seco=.14,bosque=.10,albero=.15).get(n,0.) if q=='s' else 0.;a=a*(1-k)+(a@np.array([.3,.59,.11]))[...,None]*np.array([1.04,1.,.94])*k;return n,np.clip(a,0,255).astype(np.uint8)
if __name__=='__main__':
    from multiprocessing import Pool
    os.makedirs(SAL,exist_ok=True)
    with Pool(4) as p:R_=p.map(_u,[('s',n) for n in SUELOS]+[('m',n) for n,_ in MUROS],1)
    k=len(SUELOS);S_=dict(R_[:k]);M_=dict(R_[k:])
    Image.fromarray(np.vstack([S_[n] for n in SUELOS])).save(SAL+'suelos.dat',format='WEBP',quality=90,method=5);Image.fromarray(np.vstack([M_[n] for n,_ in MUROS])).save(SAL+'muros.dat',format='WEBP',quality=90,method=5)
    json.dump(dict(suelos=list(SUELOS),muros=[n for n,_ in MUROS]),open(SAL+'capas.json','w'));print(k,{n:M_[n].mean().round() for n in M_},[os.path.getsize(SAL+f)//1024 for f in('suelos.dat','muros.dat')])
    L=list(S_.values())+list(M_.values());L+=[L[0]*0]*(-len(L)%10);i=Image.fromarray(np.vstack([np.hstack(L[a:a+10]) for a in range(0,len(L),10)]));i.resize((i.width*3//4,i.height*3//4)).save('/tmp/claude-0/s/191856514490/scratchpad/v3/tex.png')
