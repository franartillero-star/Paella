"""Logotipo e iconos 3.0: laton pintado a brochazos, sol bajo calido y sombra larga azulada. Letra: Bungee (OFL)"""
import os,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,zoom
A=os.path.dirname(os.path.abspath(__file__))+'/../game/';F=A+'fonts/'
h=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)],float)/255
def nz(s,H,W,k,o=3):
    r=np.random.default_rng(s);z=np.zeros((H,W));a=1.;t=0
    for i in range(o):
        g=r.random((H//max(2,k>>i)+3,W//max(2,k>>i)+3));q=zoom(g,(max(2,k>>i)),order=1)[:H,:W];z+=a*q;t+=a;a*=.55
    return z/t
def pon(B,c,a): # B rgba, c rgb o campo, a cobertura
    a=np.clip(a,0,1);n=a+B[...,3]*(1-a);B[...,:3]=np.where(n[...,None]>1e-4,(np.broadcast_to(c,B.shape[:2]+(3,))*a[...,None]+B[...,:3]*(B[...,3]*(1-a))[...,None])/np.maximum(n,1e-4)[...,None],0);B[...,3]=n
def relieve(m,R,pot=1.): # normal de un bisel redondo de radio R
    d=edt(m>.5);z=np.sqrt(np.clip(1-(1-np.clip(d/R,0,1))**2,0,1))*R;z=gf(z,R*.12);gy,gx=np.gradient(z);n=np.stack([-gx*pot,-gy*pot,np.ones_like(z)],-1);return n/np.linalg.norm(n,axis=-1,keepdims=True)
L=np.array([-.62,-.58,.53]);L=L/np.linalg.norm(L)
def luz(n,c,esp=.5,sol=h('ffe2a4'),som=h('4a4488')):
    d=np.clip(n@L,0,1)[...,None];e=(np.clip(n@((L+[0,0,1])/np.linalg.norm(L+[0,0,1])),0,1)**26)[...,None];return np.clip(c*(som*.72+sol*1.12*d)+e*esp*sol,0,1)
def larga(m,n,dx=.86,dy=.5): # sombra arrojada: la silueta arrastrada abajo a la derecha
    o=np.zeros_like(m);H,W=m.shape
    k=0
    for i in range(0,n,2):
        x,y=int(i*dx),int(i*dy);o[y:,x:]=np.maximum(o[y:,x:],m[:H-y,:W-x]*(1-.55*i/n))
    return o
def circ(H,W,x,y,r):
    yy,xx=np.mgrid[:H,:W];return np.clip(r-np.hypot(xx-x,yy-y)+.5,0,1)
def sello(S): # medallon de S pixeles
    H=W=S;u=S/200;B=np.zeros((H,W,4));cx=cy=S/2;br=nz(5,H,W,int(9*u));br2=nz(6,H,W,int(30*u));yy,xx=np.mgrid[:H,:W]
    R=78*u;G=[(-90,'c8402c'),(-18,'8a54b0'),(54,'d89a34'),(126,'5c9440'),(198,'3c78b4')];P=[(cx+R*np.cos(np.radians(a)),cy+R*np.sin(np.radians(a)),h(c)) for a,c in G]
    ar=np.maximum(circ(H,W,cx,cy,88*u)-circ(H,W,cx,cy,68*u),0);to=ar.copy()
    for x,y,_ in P:to=np.maximum(to,circ(H,W,x,y,19*u))
    fo=circ(H,W,cx,cy,70*u);pon(B,h('100c1c'),np.clip(gf(np.maximum(to,fo),.1)+0,0,1));bo=gf((np.maximum(to,fo)>.5).astype(float),3*u);pon(B,h('100c1c'),np.clip(bo*3,0,1))
    # cielo de tarde y mar
    t=np.clip((yy-(cy-70*u))/(140*u),0,1)[...,None];ci=h('26335c')*(1-t)+h('7a5a86')*t;ci=np.where(t>.34,(h('7a5a86')*(1-(t-.34)/.3)+h('f0a050')*((t-.34)/.3)),ci);ci=np.where(t>.64,h('2c5c74')*(1-(t-.64)*1.6)+h('12283c')*((t-.64)*1.6),ci)
    ci=ci*(.86+.28*br[...,None]);re=((t[...,0]>.64)&(np.abs(xx-cx-22*u)<(9+30*br2)*u)&(nz(8,H,W,int(5*u))>.52));ci=np.where(re[...,None],ci*.5+h('ffc070')*.5,ci);pon(B,np.clip(ci,0,1),fo)
    im=Image.new('L',(W*2,H*2),0);d=ImageDraw.Draw(im);Q=lambda p:[((cx+x*u)*2,(cy+y*u)*2) for x,y in p]
    def pol(p):
        im.paste(0,(0,0,W*2,H*2));d.polygon(Q(p),fill=255);return np.array(im.resize((W,H),1),float)/255
    for s in(-1,1): # haces del faro
        a=pol([(s*3,-37),(s*74,-62),(s*74,-30),(s*3,-32)]);f=np.clip(1-np.abs(xx-cx)/(72*u),0,1)**.7;pon(B,h('ffe9a8'),a*f*.8*fo)
    ro=pol([(-34,52),(-26,30),(-10,24),(14,25),(30,33),(40,54),(20,70),(-20,70)])*fo;n=relieve(ro,10*u,1.3);n[...,0]+=(br-.5)*.9;pon(B,luz(n,h('7a6450')*(.7+.6*br2[...,None]),.1),ro)
    to_=pol([(-11,30),(-7.5,-24),(7.5,-24),(11,30)]);n=np.zeros((H,W,3));q=np.clip((xx-cx)/(11*u),-1,1);n[...,0]=q;n[...,2]=np.sqrt(1-q*q*.96);c=np.where(((yy-cy)/u+24)[...,None]%18<9,h('e8dcc4'),h('b4442c'))*(.84+.3*br[...,None]);pon(B,luz(n,c,.15),to_)
    pon(B,h('2a2430'),pol([(-12,-24),(12,-24),(11,-28),(-11,-28)]));pon(B,h('fff0b0'),pol([(-6,-28),(6,-28),(6,-40),(-6,-40)]));pon(B,h('9c3424'),pol([(-9,-40),(9,-40),(0,-52)]))
    v=larga(ar,int(9*u))*fo*(1-ar);pon(B,h('141028'),v*.55)
    n=relieve(to,9*u,1.25);n[...,0]+=(br-.5)*.55;n[...,1]+=(br2-.5)*.4;n/=np.linalg.norm(n,axis=-1,keepdims=True);c=h('b8802c')*(.72+.56*br[...,None]);de=(nz(11,H,W,int(14*u))>.66)[...,None];c=np.where(de,c*.62+h('3c6a5c')*.25,c);pon(B,luz(n,c,.75),to)
    for x,y,g in P:
        pon(B,h('1c1420'),circ(H,W,x,y,14*u));z=circ(H,W,x,y,12*u);n=np.stack([(xx-x)/(12*u),(yy-y)/(12*u),np.zeros_like(br)],-1);n[...,2]=np.sqrt(np.clip(1-n[...,0]**2-n[...,1]**2,.02,1));k=luz(n,g*(.8+.4*br[...,None]),1.2)
        k+=g*np.clip((n[...,0]+n[...,1])*.5-.1,0,1)[...,None]*.9;pon(B,np.clip(k,0,1),z)
    return B
def linea(s,t,S,arco=0.,esp=0):
    f=ImageFont.truetype(F+'Bungee.ttf' if os.path.exists(F+'Bungee.ttf') else F+[x for x in os.listdir(F) if 'ungee' in x and x.endswith('tf')][0],t);w=int(sum(f.getlength(c)+esp for c in s))+8;im=Image.new('L',(w,int(t*1.25)),0);d=ImageDraw.Draw(im);x=4
    for c in s:d.text((x,0),c,255,f);x+=f.getlength(c)+esp
    a=np.array(im,float)/255;y=np.where(a.max(1)>.3)[0];return a[y[0]:y[-1]+1]
def logo():
    W,H=1480,560;B=np.zeros((H,W,4));m=linea('QUINTO SELLO',170,1,esp=2);k=1340/m.shape[1];m=np.array(Image.fromarray((m*255).astype(np.uint8)).resize((1340,int(m.shape[0]*k*1.12)),1),float)/255
    G=np.zeros((H,W));yy0=308;G[yy0:yy0+m.shape[0],60:60+m.shape[1]]=m
    s=linea('MELILLA · LAS CRÓNICAS DEL',54,1,esp=5);s=np.array(Image.fromarray((s*255).astype(np.uint8)).resize((820,int(s.shape[0]*820/s.shape[1])),1),float)/255;T=np.zeros((H,W));x0=(W-820)//2;T[234:234+s.shape[0],x0:x0+820]=s
    me=sello(250);S=np.zeros((H,W,4));S[2:252,(W-250)//2:(W-250)//2+250]=me
    br=nz(21,H,W,10);b2=nz(22,H,W,36);des=nz(23,H,W,7)
    sil=np.maximum(G,T);hal=gf(np.clip(edt(sil<.5)<16,0,1).astype(float),5);pon(B,h('120e20'),larga(G,46)*.8);pon(B,S[...,:3],S[...,3]);pon(B,h('120e20'),np.clip(gf((edt(G<.5)<9).astype(float),1.2)*1.1,0,1));pon(B,h('120e20'),np.clip(gf((edt(T<.5)<6).astype(float),1.)*1.1,0,1))
    yy=np.mgrid[:H,:W][0];t=np.clip((yy-yy0)/m.shape[0],0,1)[...,None];c=h('f6dfa4')*(1-t)+h('d8862c')*t;c=np.where(t>.72,c*.86+h('a04424')*.14,c);c=c*(.82+.34*br[...,None]);n=relieve(G,11,1.2);n[...,0]+=(br-.5)*.5;n[...,1]+=(b2-.5)*.3;n/=np.linalg.norm(n,axis=-1,keepdims=True);k=luz(n,c,.35)
    ro=(des>.665)&(b2>.47);k=np.where(ro[...,None],k*.55+h('6c4a44')*.2,k);pon(B,np.clip(k*1.1,0,1),G)
    pon(B,np.clip(h('f0e6d0')*(.86+.22*br[...,None]),0,1),T)
    i=Image.fromarray((np.clip(B,0,1)*255).astype(np.uint8));return i.crop(i.getbbox())
def iconos():
    S=432;g=sello(int(S*.66));fr=np.zeros((S,S,4));o=(S-g.shape[0])//2;fr[o:o+g.shape[0],o:o+g.shape[0]]=g
    yy,xx=np.mgrid[:S,:S];t=(yy/S)[...,None];b=nz(31,S,S,40)[...,None];f=nz(32,S,S,12)[...,None];bg=(h('34406c')*(1-t)+h('b0763c')*t)*(.76+.5*b)*(.88+.24*f);si=larga(fr[...,3],190)[...,None]*.55;bg=bg*(1-si)+h('100c20')*si;bg=np.concatenate([np.clip(bg,0,1),np.ones((S,S,1))],-1)
    u8=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8));u8(bg).save(A+'gfx/icon_bg.png',optimize=True);u8(fr).save(A+'gfx/icon_fg.png',optimize=True);c=u8(bg);c.alpha_composite(u8(fr));c=c.crop((60,60,372,372)).resize((192,192),1)
    c.save(A+'gfx/icon192.png');c.save(A+'gfx/icon.png');m=fr.copy();l=m[...,:3].mean(2);m[...,:3]=1;m[...,3]=np.where(m[...,3]>.05,np.clip((l-.12)*1.7,.15,1)*m[...,3],0);u8(m).save(A+'gfx/icon_mono.png',optimize=True);return c
if __name__=='__main__':
    i=logo();i=i.resize((i.width*2//3,i.height*2//3),1);i.save(A+'gfx/logo.png',optimize=True);c=iconos();print(i.size);v=Image.new('RGBA',(1400,560),(70,64,90,255));v.alpha_composite(i,(20,20));v.alpha_composite(c,(1060,40));v.alpha_composite(Image.open(A+'gfx/icon_mono.png').resize((190,190)),(1060,260));v.save(sys.argv[1] if len(sys.argv)>1 else '/dev/null',format='PNG')
