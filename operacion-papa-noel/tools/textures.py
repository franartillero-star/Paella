"""Materiales PBR repetibles generados por procedimiento (albedo, normal, ORM)."""
import numpy as np, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
O=sys.argv[1] if len(sys.argv)>1 else '/opt/w/tex';os.makedirs(O,exist_ok=True)
FN=os.environ.get('FONTS','/opt/w/fonts')
def N(n,f,seed=0,oct=5,sl=1.0,an=(1,1)):
    """ruido fractal periodico por FFT; f=frecuencia base"""
    r=np.random.default_rng(seed);k=np.fft.fftfreq(n)*n;kx,ky=np.meshgrid(k*an[0],k*an[1]);q=np.hypot(kx,ky);A=np.where(q>0,1/np.maximum(q,1)**(1+sl*.5),0)*(1-np.exp(-(q/f)**2))*np.exp(-(q/(f*2**oct))**2);x=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*A).real;x=(x-x.mean())/x.std();return np.clip(x*.18+.5,0,1)
hx=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)])/255.
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def mix(a,b,t): return a*(1-t[...,None])+b*t[...,None]
def nrm(h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s;n=np.stack([-dx,dy,np.ones_like(h)],-1);return n/np.linalg.norm(n,axis=-1,keepdims=True)*.5+.5
def im(a): return Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
def save(name,c,h,rough,metal=0.,s=60.,ao=None,alpha=None):
    n=c.shape[0];rough=np.broadcast_to(rough,h.shape);metal=np.broadcast_to(metal,h.shape);ao=np.clip(1-(gf(h,n/90,mode='wrap')-h)*3,0,1) if ao is None else ao
    a=im(c)
    if alpha is not None: a.putalpha(im(alpha))
    a.save(f'{O}/{name}_a.png');im(nrm(h,s)).save(f'{O}/{name}_n.png');im(np.stack([ao,rough,metal],-1)).resize((max(256,n//2),)*2,Image.LANCZOS).save(f'{O}/{name}_r.png')
def full(n,c): return np.tile(hx(c),(n,n,1))
def grid(n,nx,ny,shift=0,jit=None,seed=0):
    y,x=np.mgrid[0:n,0:n]/n;j=np.floor(y*ny).astype(int);u=x*nx+ (j%2)*shift;i=np.floor(u).astype(int)%nx;fu=u-np.floor(u);fv=y*ny-j;r=np.random.default_rng(seed).random((ny,nx,4));return i,j%ny,fu,fv,r[j%ny,i]
def main():
    n=1024;a=N(n,6,1);b=N(n,60,2);c=N(n,3,3)
    # estuco (blanco, se tinta por vertice)
    st=np.clip(c*1.3-.15,0,1);col=full(n,'f2efe8')*(.86+.14*a+.10*(b-.5))[...,None];col=mix(col,hx('b8a890'),ss(.60,.82,c)*.35);dr=N(n,8,9,4,1.,(1,.08));col*=(1-.12*ss(.55,.8,dr))[...,None];save('stucco',col,b*.35+a*.3,.88,s=5)
    # sillar de piedra de Melilla la Vieja
    i,j,u,v,r=grid(n,5,8,.5,seed=4);wx=(N(n,8,5)-.5)*.10;d=np.minimum(np.minimum(u,1-u)*1.6,np.minimum(v,1-v))+wx*.6;m=ss(.02,.10,d);h=m*(.55+.25*r[...,0])+a*.28*m+b*.12;col=mix(full(n,'7d6a4c'),hx('c9ab78'),m*(.55+.45*a));col=mix(col,hx('a88552'),r[...,1]*.45*m);col=mix(col,hx('8f8a78'),ss(.6,.8,c)*.4);col*=(.80+.35*r[...,2]*m+.2*(b-.5))[...,None];save('stone',col,h,.92,s=16)
    # adoquin
    i,j,u,v,r=grid(n,8,14,.5,seed=5);d=np.minimum(np.minimum(u,1-u)*1.7,np.minimum(v,1-v))+(N(n,14,6)-.5)*.12;m=ss(.03,.20,d);h=m**.6*(.7+.25*r[...,0])+a*.1;col=mix(full(n,'2f2c2a'),hx('78706a'),m*(.7+.3*a))*(.75+.4*r[...,1])[...,None];save('cobble',col,h,.42+.4*(1-m)*.6+.2*a,s=14)
    # asfalto
    g=N(n,180,7,3,.2);col=full(n,'55565a')*(.65+.45*g+.25*(a-.5))[...,None];cr=np.exp(-(np.abs(N(n,4,8)-.5)/.004)**2)*.6;col*=(1-cr*.5)[...,None];save('asphalt',col,g*.35-cr*.2,.62+.25*a,s=7)
    # losa de acera (baldosa melillense gris con cenefa) y plaza
    i,j,u,v,r=grid(n,4,4,seed=8);d=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));m=ss(.012,.035,d);q=((u*4).astype(int)+(v*4).astype(int))%2;sm=np.minimum(np.abs(u*4%1-.5),np.abs(v*4%1-.5));p2=ss(.42,.47,np.maximum(np.abs(u*4%1-.5),np.abs(v*4%1-.5)));h=m*.6-p2*.10*m+b*.12;col=mix(full(n,'55524d'),hx('a8a296'),m)*(.82+.22*r[...,0]+.2*(a-.5)-.10*p2)[...,None];save('sidewalk',col,h,.55+.25*a,s=10)
    i,j,u,v,r=grid(n,6,6,seed=9);d=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));m=ss(.010,.03,d);chk=((i+j)%2);col=np.where(chk[...,None]>0,hx('c9b9a0'),hx('9c5a48'));k=(i%6==0)|(j%6==0);col=np.where(k[...,None],hx('6b655e'),col);col=mix(full(n,'4a4640'),col,m)*(.80+.25*r[...,1]+.25*(a-.5))[...,None];save('plaza',col,m*.5+b*.08,.40+.3*a,s=10)
    # madera, metal corrugado, metal liso, cesped, arena, tierra, tejas, nieve, agua
    i,j,u,v,r=grid(n,1,8,seed=10);w=N(n,10,11,6,.8,(.10,1.6));m=ss(.01,.05,np.minimum(v,1-v));col=mix(full(n,'5a3a22'),hx('b0804e'),np.clip(w*1.2-.1,0,1))*(.7+.45*r[...,0]*m)[...,None]*(.35+.65*m)[...,None];save('wood',col,m*.5+w*.3,.72,s=9)
    y,x=np.mgrid[0:n,0:n]/n;t=(x*16)%1;pr=ss(.05,.25,t)-ss(.55,.75,t);ru=ss(.60,.78,c+.18*(b-.5)+.10*y);col=full(n,'e8e8e8')*(.72+.2*pr+.15*(a-.5))[...,None];col=mix(col,hx('7a3a1c'),ru*.85);save('corrug',col,pr*1.2+ru*b*.2,.45+.4*ru,.35*(1-ru),s=14)
    col=full(n,'d8d8da')*(.8+.2*a+.12*(b-.5))[...,None];save('metal',col,b*.1,.35+.2*a,.30,s=3)
    g=N(n,90,12,4,.5,(1,.45));col=mix(full(n,'1e3414'),hx('5f8a34'),np.clip(g*1.4-.2,0,1))*(.75+.5*a)[...,None];save('grass',col,g*.8,.95,s=10)
    rp=np.sin((y*22+(N(n,3,13)-.5)*2.2)*2*np.pi)*.5+.5;col=mix(full(n,'b89a68'),hx('e4cfa0'),np.clip(.4*rp+.6*b,0,1))*(.85+.25*a)[...,None];save('sand',col,rp*.4+b*.25,.95,s=8)
    i,j,u,v,r=grid(n,10,8,seed=14);cu=np.sin(np.pi*u);col=mix(full(n,'5a2414'),hx('c8683c'),cu*(.6+.4*v))*(.7+.45*r[...,0])[...,None];save('roof',col,cu*.8+v*.5,.85,s=14)
    col=full(n,'eef4fc')*(.9+.12*a)[...,None];save('snow',col,a*.8+b*.2,.6+.3*b,s=9)
    w1=N(n,7,15,4,.6);save('water',mix(full(n,'0a2432'),hx('1c5060'),w1),w1*1.2+N(n,24,16,3,.6)*.4,.08+.08*a,s=22)
    # roca del castillo de Krampus
    i,j,u,v,r=grid(n,4,7,.5,seed=17);d=np.minimum(np.minimum(u,1-u)*1.5,np.minimum(v,1-v))+(N(n,9,18)-.5)*.16;m=ss(.02,.12,d);cr=np.exp(-(np.abs(N(n,5,19)-.5)/.008)**2);col=mix(full(n,'1c171c'),hx('857888'),m*(.5+.5*a))*(.65+.55*r[...,0])[...,None];h=m*(.6+.3*r[...,1])+a*.35-cr*.3;save('dark',col,h,.7+.2*a,s=18)
    # follaje de abeto (alfa) y hoja de palmera
    S=512
    def leaf():
        m=Image.new('RGBA',(S,S),(30,60,28,0));d=ImageDraw.Draw(m);rg=np.random.default_rng(3)
        for k in range(900):
            x=rg.uniform(0,S);y=rg.uniform(0,S);a_=rg.normal(-1.57,.75);l=rg.uniform(28,60);g=rg.uniform(.45,1.25);c=(int(38*g),int(86*g),int(40*g),255)
            for ox in(-S,0,S): d.line([x+ox,y,x+ox+np.cos(a_)*l,y+np.sin(a_)*l],fill=c,width=int(rg.integers(3,6)))
        return m
    f=leaf();f.save(f'{O}/fir_a.png');al=np.array(f)[...,3]/255.;im(nrm(gf(al+N(S,30,4)*.6,1),3)).save(f'{O}/fir_n.png');im(np.stack([.6+.4*N(S,8,3),np.full((S,S),.85),np.zeros((S,S))],-1)).resize((256,256)).save(f'{O}/fir_r.png')
    m=Image.new('RGBA',(S,S),(60,90,40,0));d=ImageDraw.Draw(m);rg=np.random.default_rng(5)
    for k in range(74):
        t=k/74;y=S*(.02+.94*t);w=S*.47*np.sin(np.pi*min(1,.12+t*.95))**.6
        for sg in(-1,1): g=rg.uniform(.7,1.25);d.polygon([(S/2,y-4),(S/2+sg*w,y+S*.13*(.6+t)),(S/2,y+5)],fill=(int(62*g),int(104*g),int(44*g),255))
    d.line([S/2,0,S/2,S],fill=(140,130,70,255),width=8);m.save(f'{O}/palm_a.png');al=np.array(m)[...,3]/255.;im(nrm(gf(al,2),3)).save(f'{O}/palm_n.png');im(np.stack([np.ones((S,S)),np.full((S,S),.6),np.zeros((S,S))],-1)).resize((256,256)).save(f'{O}/palm_r.png')
    # corteza de palmera
    i,j,u,v,r=grid(512,6,10,.5,seed=20);sh=1-np.abs(u-.5)*2;k=ss(0,.5,sh-v*.8+.3);save('bark',mix(np.tile(hx('3c2c1e'),(512,512,1)),hx('9c7c58'),k*(.5+.5*N(512,20,3))),k*.9,.93,s=14)
    # reja de balcon modernista (alfa)
    W=512;m=Image.new('L',(W,W),0);d=ImageDraw.Draw(m);
    for y0,w in((14,20),(70,8),(W-20,16)): d.rectangle([0,y0-w//2,W,y0+w//2],fill=255)
    for k in range(8): x=k*64+32;d.rectangle([x-4,14,x+4,W-16],fill=255)
    for k in range(4):
        cx=k*128+64;d.arc([cx-46,180,cx+46,272],0,360,fill=255,width=8);d.arc([cx-28,276,cx+28,332],0,360,fill=255,width=7);d.arc([cx-28,120,cx+28,176],0,360,fill=255,width=7);d.ellipse([cx-10,216,cx+10,236],fill=255);d.arc([cx-60,360,cx,420],180,60,fill=255,width=7);d.arc([cx,360,cx+60,420],120,360,fill=255,width=7)
    al=np.array(m)/255.;save('iron',np.tile(hx('1c1c20'),(W,W,1)),gf(al,2),.45,.6,s=3,alpha=al)
    facades(n);signs();stain()
def facades(n):
    """atlas de interiores: 4x4 ventanas (dia/noche) y 4x2 escaparates; emision en _e"""
    rg=np.random.default_rng(7);S=1024;a=Image.new('RGB',(S,S));e=Image.new('RGB',(S,S));da=ImageDraw.Draw(a);de=ImageDraw.Draw(e);c=S//4
    for k in range(16):
        x,y=(k%4)*c,(k//4)*c;lit=k%4!=3;warm=[(255,196,110),(255,170,80),(255,214,150),(180,210,255)][rg.integers(0,4)]
        g=Image.new('RGB',(c,c),(20,24,34));d=ImageDraw.Draw(g);ge=Image.new('RGB',(c,c),(3,4,7));dd=ImageDraw.Draw(ge)
        if lit:
            f=np.linspace(1,.45,c)[:,None,None]*np.array(warm)/255*.9;ge=im(np.broadcast_to(f,(c,c,3)));dd=ImageDraw.Draw(ge)
            cur=[(150,40,40),(210,190,150),(60,90,120),(180,140,70)][rg.integers(0,4)]
            for sg in(0,1):
                for q in range(9): xx=(q*9 if sg==0 else c-9*(q+1));sh=.55+.45*np.sin(q*1.9);dd.rectangle([xx,0,xx+9,c],fill=tuple(int(v*sh*.8) for v in cur))
            t=rg.integers(0,4)
            if t==0: # arbol de navidad
                cx=c//2;[dd.polygon([(cx,c*.30+q*26),(cx-26-q*13,c*.52+q*36),(cx+26+q*13,c*.52+q*36)],fill=(18,70,30)) for q in range(4)];[dd.ellipse([cx+dx-4,yy-4,cx+dx+4,yy+4],fill=[(255,60,50),(255,220,80),(90,160,255)][q%3]) for q,(dx,yy) in enumerate(((-10,130),(12,150),(-22,172),(20,186),(0,200),(-34,214),(36,222)))]
            elif t==1: dd.rectangle([c*.36,c*.45,c*.64,c],fill=(40,25,20));dd.ellipse([c*.43,c*.30,c*.57,c*.47],fill=(40,25,20))
            elif t==2: dd.rectangle([c*.3,c*.55,c*.8,c*.62],fill=(90,50,25));dd.rectangle([c*.4,c*.35,c*.46,c*.55],fill=(255,240,200))
        g=Image.blend(g,ge,.35);a.paste(g,(x,y));e.paste(ge,(x,y))
    a.save(f'{O}/window_a.png');e.save(f'{O}/window_e.png')
    a=Image.new('RGB',(S*2,S));w,h=S//2,S//2
    names=['JUGUETES','DULCES','MODA','LIBRERIA','JOYERIA','PANADERIA','MUSICA','BAZAR'];
    for k in range(8):
        x,y=(k%4)*w,(k//4)*h;base=[(255,190,110),(255,150,120),(230,220,255),(255,205,130),(200,225,255),(255,180,90),(180,120,255),(255,170,150)][k];gr=np.linspace(1,.55,h)[:,None,None]*np.array(base)/255;g=im(np.broadcast_to(gr,(h,w,3)).copy()*.85);d=ImageDraw.Draw(g)
        for s in range(3): yy=int(h*(.34+.23*s));d.rectangle([10,yy,w-10,yy+7],fill=(90,55,30))
        for s in range(3):
            yy=int(h*(.34+.23*s));xx=16
            while xx<w-50:
                bw=int(rg.integers(18,46));bh=int(rg.integers(28,84));cc=tuple(int(v) for v in rg.choice([[200,40,40],[40,120,70],[240,200,70],[60,90,170],[240,240,235],[170,60,130],[230,130,50]]))
                t=k
                if t==0 and rg.random()<.5: d.ellipse([xx,yy-bh*.6,xx+bw,yy],fill=cc);d.ellipse([xx+bw*.2,yy-bh*.6-bw*.5,xx+bw*.8,yy-bh*.6+4],fill=cc)
                elif t==1: d.rectangle([xx,yy-bh*.5,xx+bw,yy],fill=cc);d.ellipse([xx,yy-bh*.5-8,xx+bw,yy-bh*.5+8],fill=(255,240,230))
                elif t==2: d.polygon([(xx+bw/2,yy-bh),(xx+bw,yy-bh*.55),(xx+bw*.8,yy),(xx+bw*.2,yy),(xx,yy-bh*.55)],fill=cc)
                elif t==6: d.ellipse([xx,yy-bw,xx+bw,yy],fill=cc);d.rectangle([xx+bw*.42,yy-bw-bh*.6,xx+bw*.58,yy-bw],fill=(70,40,20))
                else: d.rectangle([xx,yy-bh*.7,xx+bw,yy],fill=cc);d.line([xx+bw/2,yy-bh*.7,xx+bw/2,yy],fill=(255,230,150),width=4)
                xx+=bw+int(rg.integers(6,16))
        for q in range(18): xx=q*w/17;yy=12+10*np.sin(q*1.1)**2;d.ellipse([xx-5,yy-5,xx+5,yy+5],fill=[(255,90,70),(120,255,140),(255,230,120),(120,180,255)][q%4])
        a.paste(g,(x,y))
    a.save(f'{O}/shop_a.png')
SG=['JUGUETERÍA','CHURRERÍA','MODAS AVENIDA','LIBRERÍA','JOYERÍA','PANADERÍA','MÚSICA Y DISCOS','BAZAR','FARMACIA','CAFÉ CENTRAL','ZAPATERÍA','HOTEL','PELUQUERÍA','TAPAS Y PINCHOS','MERCADO','FELIZ NAVIDAD','CINE NACIONAL','ESTACIÓN MARÍTIMA','MELILLA','CASTAÑAS ASADAS','TURRONES','CHOCOLATE','POLVORONES','CASINO MILITAR']
def stain():
    W,H=512,640;P=np.random.default_rng(4).random((240,2))*[W,H];from scipy.spatial import cKDTree;y,x=np.mgrid[0:H,0:W];d,i=cKDTree(P).query(np.c_[x.ravel(),y.ravel()],k=2);e=((d[:,1]-d[:,0])<5).reshape(H,W);i=i[:,0].reshape(H,W);r=np.random.default_rng(2).random(240)
    c=P[i];u=(c[...,0]-W/2)/(W/2);v=c[...,1]/H;tree=(np.abs(u)<(v-.18)*.62)&(v>.18)&(v<.82);pal=np.array([hx('c01828'),hx('e8a020'),hx('2a4ac0'),hx('7a28a8')]);col=pal[(r[i]*4).astype(int)]*.8;col[tree]=(hx('20a050')*(.6+.7*r[i])[...,None])[tree];star=np.hypot(u*W/H*.8,v-.14)<.07;col[star]=hx('ffe070');col*=(.55+.6*r[i])[...,None];col[e]=.01
    ar=(y<H*.35)&(np.hypot((x-W/2)/(W/2),(y-H*.35)/(H*.35))>1);fr=(x<14)|(x>W-14)|(y>H-14)|(np.abs(x-W/2)<5)|ar;col[fr]=.012;im(col).resize((512,512)).save(f'{O}/stain_e.png')
def signs():
    W,H=1024,2048;a=Image.new('RGB',(W,H),(20,20,24));d=ImageDraw.Draw(a);h=H//24;fs=[f'{FN}/Oswald.ttf',f'{FN}/Lobster-Regular.ttf',f'{FN}/Bangers-Regular.ttf',f'{FN}/MountainsofChristmas-Bold.ttf'];bg=[(120,14,24),(20,60,44),(24,34,70),(30,26,24),(150,96,20),(70,20,70)]
    for i,t in enumerate(SG):
        b=bg[i%6];d.rectangle([0,i*h,W,(i+1)*h-1],fill=b);d.rectangle([6,i*h+5,W-7,(i+1)*h-7],outline=(236,196,110),width=3);f=ImageFont.truetype(fs[(i*7)%4],56);w=d.textlength(t,font=f);bb=d.textbbox((0,0),t,font=f);d.text(((W-w)/2,i*h+(h-(bb[3]-bb[1]))/2-bb[1]),t,font=f,fill=(255,236,190))
    a.save(f'{O}/sign_a.png')
if __name__=='__main__': main()
