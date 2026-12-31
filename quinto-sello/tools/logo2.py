"""Logotipo 2.0 (doble resolucion) e iconos del movil. Letra: Bungee (OFL) deformada, con bisel, sombra y sello"""
import os;from escultor import *;from PIL import ImageDraw,ImageFont,ImageFilter;from scipy import ndimage as N
A=os.path.dirname(os.path.abspath(__file__))+'/../game/';F=A+'fonts/bungee.ttf';PI=np.pi
def letra(t,tam,arco=0.,z=1.):
    f=ImageFont.truetype(F,tam*4);w=int(f.getlength(t))+40;im=Image.new('L',(w,tam*6),0);ImageDraw.Draw(im).text((20,tam),t,255,font=f);m=np.array(im)/255.;ys,xs=np.where(m>.5);m=m[ys.min()-8:ys.max()+9,xs.min()-8:xs.max()+9];h,w=m.shape
    if arco: # letras mas altas en los extremos
        o=np.zeros((h+int(arco*h)+4,w));
        for x in range(w):
            u=2*x/(w-1)-1;k=1+arco*u*u;n=int(h*k);c=m[:,x];o[:n,x]=np.interp(np.arange(n)/k,np.arange(h),c)
        o=o[::1];m=o
    return m
def baja(m):h,w=m.shape;h,w=h//4*4,w//4*4;return m[:h,:w].reshape(h//4,4,w//4,4).mean((1,3))
def dil(b,r):y,x=np.ogrid[-r:r+1,-r:r+1];return N.binary_dilation(b,x*x+y*y<=r*r+.8)
def bloque(m,cols,ex=5,cl=(255,246,190),bor=(30,10,48),bor2=(250,214,120),lado=(96,24,66)):
    """letra dorada con bisel -> rgba"""
    P=16;k=np.pad(m,P)>.5;H,W=k.shape;H+=ex;k=np.pad(k,((0,ex),(0,0)));o=np.zeros((H,W,4),np.uint8)
    def put(b,c):o[b]=(*c,255)
    e=k.copy();
    for d in range(1,ex+1):e|=des(k,d,0)
    put(dil(e,7),bor);put(dil(e,5)&~dil(e,4),(120,60,110));put(dil(e,3),bor);put(dil(k,2)|e,lado);put(dil(k,2),bor2);put(dil(k,1)&~k,(150,72,40))
    ys=np.where(k.any(1))[0];y0,y1=ys.min(),ys.max();C=np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in cols.split()],float);yy,xx=np.mgrid[:H,:W];B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47;v=np.clip((yy-y0)/(y1-y0+1.),0,1);i=np.clip(np.floor(v*(len(C)-1)+.5+B[yy%4,xx%4]*.8),0,len(C)-1).astype(int);o[k,:3]=C[i][k];d=N.distance_transform_edt(k);su=k&~des(k,2,1)&(d<3);ba=k&~des(k,-2,-1)&(d<3);o[su,:3]=cl;o[ba&~su,:3]=(o[ba&~su,:3]*.72).astype(int);r=k&(((xx+yy*1.0)%118)<9)&(v<.62);o[r&~su,:3]=np.minimum(255,o[r&~su,:3]*.45+np.array((255,255,235))*.55);return o
def sello(T,som=True): # emblema: moneda con el faro y cinco piedras
    e=Esc();S=T/100.;f=rx(PI/2);e.grupo();e.cil((0,0,0),46*S,46*S,5*S,'oro',0,f,1.5*S);e.grupo();e.toro((0,0,4*S),42*S,3.4*S,'oro',0,f);e.grupo();e.cil((0,0,3*S),38*S,38*S,3.4*S,'esm',0,f,.6*S);e.grupo();e.toro((0,0,6*S),30*S,1.1*S,'oro',0,f)
    for i in range(5):
        a=PI/2+i*2*PI/5;p=V(np.cos(a)*41*S,np.sin(a)*41*S,8*S);e.grupo();e.cil(p,8.4*S,8.4*S,3*S,'oro',0,f,1.*S);e.grupo();e.esf(p+V(0,0,2.4*S),(6*S,6*S,4*S),'g%d'%i)
    for i in range(16):a=i*PI/8+PI/16;e.grupo();e.cap(V(np.cos(a)*24*S,np.sin(a)*24*S,6.5*S),V(np.cos(a)*29*S,np.sin(a)*29*S,6.5*S),1.1*S,.5*S,'oro')
    # faro de la ciudad
    e.grupo();e.cil((0,-7*S,9*S),7*S,5*S,14*S,'fa',0,None,.5*S);[(e.grupo(),e.cil((0,(-14+k*9)*S,9*S),(6.8-k*.8)*S,(6.6-k*.8)*S,1.6*S,'ro',0,None,.2*S)) for k in range(3)];e.grupo();e.cil((0,8*S,9*S),7.6*S,7.6*S,1.3*S,'fa',0,None,.3*S);e.grupo();e.cil((0,12.6*S,9*S),4*S,4*S,3.8*S,'lu',0,None,.3*S);e.grupo();e.esf((0,17*S,9*S),(5*S,4*S,5*S),'ro');e.grupo();e.caja((0,-23*S,9*S),(12*S,3*S,5*S),'pi',1.4*S)
    for s in(1,-1):e.grupo();e.cap((s*6*S,13*S,8*S),(s*26*S,20*S,7*S),1.*S,3.4*S,'ra');e.cap((s*6*S,12.4*S,8*S),(s*27*S,8*S,7*S),1.*S,2.6*S,'ra')
    ram=dict(oro=R('5c2810 94501c c88428 f0b83c ffdc70 fff4b8'),esm=R('0c2c40 104858 186c70 249088 3cb8a0'),fa=R('84707c b8a8a4 e4d8c4 fffaec'),ro=R('5c1430 98203c d04048 f47c64'),lu=R('ffd860 fff4a8 ffffff'),ra=R('9cc890 d4ecac f8fcd0'),pi=R('4c3450 7c5c6c a88884 d0b4a0'),g0=R('6c1430 c02c40 f46c5c ffc0a8'),g1=R('143c80 2c74c8 60b4f0 c8ecff'),g2=R('14502c 2c9444 64cc60 d0f8b0'),g3=R('783c08 d07c18 f8bc40 fff0a8'),g4=R('44186c 8038b0 b874e0 ecc8ff'))
    return pixela(e,ram,int(T*1.08),int(T*1.08),T*.54,T*.54,0.,.0,4,dz=6*S,sel=.2)[0]
def pega(a,b,x,y):
    im=Image.fromarray(a);im.alpha_composite(Image.fromarray(b),(int(x),int(y)));return np.array(im)
def logo():
    a=bloque(baja(letra('MELILLA · LAS CRÓNICAS DEL',21)),'ffffff f4f4ff d8dcf8 b8bcec',3,(255,255,255),bor2=(150,140,220),lado=(50,30,100));b=bloque(baja(letra('QUINTO SELLO',66,.20)),'fff8c8 ffec90 ffd458 fcb03c f08838 dc5c40 b83850',8);c=bloque(baja(letra('MELILLA',15)),'f0fffc b4f4e4 6cd8c4 38a8a0',2,(255,255,255),bor2=(24,80,96),lado=(12,50,70));s=sello(150)
    W=b.shape[1]+40;H=b.shape[0]+90;o=np.zeros((H,W,4),np.uint8);al=np.zeros((H,W))
    o=pega(o,s,W/2-s.shape[1]/2,0);y,x=np.mgrid[:H,:W]
    o=pega(o,b,20,H-b.shape[0]);o=pega(o,a,W/2-a.shape[1]/2,H-b.shape[0]-a.shape[0]+26);return o
def icono():
    T=108*4;y,x=np.mgrid[:108,:108];d=np.hypot(x-53.5,y-53.5)/76;C=np.array([(140,60,140),(110,44,124),(80,30,104),(54,20,82),(34,12,62)]);B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47;an=np.arctan2(y-53.5,x-53.5);f=C[np.clip(np.floor(d*4+B[y%4,x%4]*.9+.3*((an*8/PI)%2<1)),0,4).astype(int)];fo=np.dstack([f,np.full((108,108),255)]).astype(np.uint8);s=sello(70);fr=np.zeros((108,108,4),np.uint8);fr=pega(fr,s,54-s.shape[1]/2,54-s.shape[0]/2)
    g=lambda a,n:Image.fromarray(a).resize((n,n),Image.NEAREST)
    E=sorted(k for k in os.listdir(A+'gfx') if 'icon' in k and k.endswith('.png'));print(E)
    g(fo,432).save(A+'gfx/icon_bg.png');g(fr,432).save(A+'gfx/icon_fg.png');to=np.array(Image.alpha_composite(Image.fromarray(fo),Image.fromarray(fr)))[18:90,18:90];g(to,216).resize((192,192),Image.LANCZOS).save(A+'gfx/icon192.png');m=np.array(g(fr,432));l=m[...,:3].mean(2);m[...,:3]=255;m[...,3]=np.where(m[...,3]>0,np.clip((l-40)*1.6,40,255),0);Image.fromarray(m).save(A+'gfx/icon_mono.png')
if __name__=='__main__':
    L=logo();Image.fromarray(L).save(A+'gfx/logo.png',optimize=True);icono();print(L.shape);b=Image.open('/opt/q/ver.png').convert('RGBA').resize((1400,720),Image.NEAREST);li=Image.fromarray(L).resize((int(L.shape[1]*1.),int(L.shape[0]*1.)));b.alpha_composite(li,(700-li.width//2,40));i=Image.open(A+'gfx/icon192.png').convert('RGBA');b.alpha_composite(i,(10,500));b.save('/opt/q/ver.png')
