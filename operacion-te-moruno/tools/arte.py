"""Portada, logotipo, fondos de menu, miniaturas, primeros planos e icono. Convierte las capas a WebP."""
import sys,os,glob;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tinta import *
from PIL import Image,ImageFilter
G='/home/user/Paella/operacion-te-moruno/game/';U=G+'ui/';R_=G+'retratos/'
def im(s,**k): return Image.fromarray(s.finish(**dict(dict(amb='ffffff',sk=0,bloom=0,grain=.03),**k)))
def frentes():
    for k in range(4):
        s=Lienzo(700,720,40+k);D='1a1626'
        if k==0:
            for i in range(9):
                a=-1.5+i*.36;P=[(330+t*46*math.sin(a),560-t*46*math.cos(a)*.8+t*t*3.0) for t in range(10)];s.line(P,9,D);[s.poly([(P[t][0],P[t][1]),(P[t][0]+q*26-10,P[t][1]+34),(P[t][0]+8,P[t][1]+6)],D,0) for t in range(2,10) for q in(-1,1)]
            s.poly([(230,560),(430,560),(400,720),(260,720)],D,0)
        elif k==1:s.rect(320,0,26,720,D,0);s.poly([(250,40),(416,40),(392,150),(274,150)],D,0);s.rect(296,600,74,120,D,0);[s.line([(20+i*52,560),(20+i*52,720)],9,D) for i in range(5)];s.line([(0,565),(260,565)],12,D)
        elif k==2:
            for x in(90,520):s.rect(x,420,74,300,D,0);s.oval(x+37,420,52,30,D,0)
            s.line([(127+t*40,470+math.sin(t/10*math.pi)*110) for t in range(11)],20,D)
        else:[s.line([(120+i*190,0),(120+i*190,170+i*40)],5,D) or s.poly([(90+i*190,200+i*40),(120+i*190,165+i*40),(150+i*190,200+i*40),(134+i*190,270+i*40),(106+i*190,270+i*40)],D,0) for i in range(3)]
        a=s.arr(s.B);i=Image.fromarray(np.dstack([np.full(a.shape[:2]+(3,),(26,22,38),np.uint8),a[...,3]])).resize((350,360)).filter(ImageFilter.GaussianBlur(2.4));i.save(G+f'fondos/frente{k}.webp',quality=80)
def pega(B,p,x,y,h,fl=False,som=None):
    I=Image.open(p).convert('RGBA');I=I.resize((int(I.width*h/I.height),int(h)),Image.LANCZOS);I=I.transpose(0) if fl else I
    if som:a=I.getchannel('A');S=Image.new('RGBA',I.size,som);S.putalpha(a);B.alpha_composite(S,(int(x)+12,int(y)+10)) if x+12>=0 else None
    x,y=int(x),int(y);cx,cy=max(0,-x),max(0,-y);B.alpha_composite(I.crop((cx,cy,I.width,I.height)),(max(0,x),max(0,y)))
def rayos(s,cx,cy,n,c,a=1.):
    for i in range(n):t=i*2*math.pi/n;s.b.drawPath(s.path([(cx,cy),(cx+3000*math.cos(t),cy+3000*math.sin(t)),(cx+3000*math.cos(t+math.pi/n),cy+3000*math.sin(t+math.pi/n))]),s.paint(c,a))
def titulo():
    s=Lienzo(2400,1080,3);s.poly([(0,0),(2400,0),(2400,1080),(0,1080)],'ff9a3a',0,0,c2='c8203a');rayos(s,1560,640,22,'ffc84a',.5);s.oval(1560,560,330,330,'ffe27a',0,n=80)
    B=im(s);m=Image.new('RGBA',(4608,700))
    for i in range(3):m.paste(Image.open(G+f'fondos/f1_m{i}.png'),(i*1536,0))
    M=np.array(m.crop((1250,0,3050,700)).resize((2400,933))).astype(np.float32);M[...,:3]=M[...,:3]*np.array([.62,.30,.42])+np.array([40,8,34]);B.alpha_composite(Image.fromarray(M.clip(0,255).astype(np.uint8)),(0,150))
    s=Lienzo(2400,1080,4);s.poly([(0,930),(2400,880),(2400,1080),(0,1080)],'2a1030',5.);B.alpha_composite(im(s))
    H=Image.open(R_+'hassan_pose.png').convert('RGBA');k=1330/H.height;H=H.resize((int(H.width*k),1330),Image.LANCZOS);h=np.array(H).astype(np.float32);l=h[...,:3].mean(-1,keepdims=True)/255;h[...,:3]=np.where(l>.42,np.array([230,40,60.]),np.array([70,8,40.]));B.alpha_composite(Image.fromarray(h.astype(np.uint8)).crop((0,0,H.width,990)),(1560-H.width//2,60))
    for n,x,h,f in(('rubio',930,800,False),('profe',1900,800,False),('rockero',1110,850,False),('tanque',1645,850,False),('veterano',1400,900,False)):
        q=R_+n+'_pose.png';w=Image.open(q);pega(B,q,x,1090-h,h,f,(30,8,34,170))
    s=Lienzo(2400,1080,5);s.poly([(0,1010),(2400,985),(2400,1080),(0,1080)],'120818',0);B.alpha_composite(im(s));B.convert('RGB').save(U+'titulo.webp',quality=90)
def logo():
    s=Lienzo(1500,700,6)
    def w(t,x,y,z,c,c2,rot=-5,f='b',ink=30):
        s.text(t,x+12,y+14,z,f,'2a0818',ink+10,rot=rot,inkc=hx('2a0818'));s.text(t,x,y,z,f,'fff6dc',ink,rot=rot,inkc=INK);F=skia.Font(TF[f],z);F.setEdging(skia.Font.Edging.kAntiAlias);W=F.measureText(t);s.b.save();s.b.rotate(rot,x,y);p=s.paint(c);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,y-z*.75),skia.Point(0,y)],[pc(c).toColor(),pc(c2).toColor()]));s.b.drawString(t,x-W/2,y,F,p);s.b.restore()
    w('MELILLA',700,250,300,'fff6d0','ffb020');s.poly([(110,312),(1330,208),(1346,312),(126,422)],'c81e32',8.);s.text('OPERACIÓN',400,364,96,'b','fff6dc',10,rot=-5);s.text('SALVAJE MERIENDA',1000,318,52,'l','ffe28a',8,rot=-5) if 0 else s.text('cinco amigos. un té. ningún acuerdo.',1000,302,42,'l','ffe28a',7,rot=-5)
    w('TÉ MORUNO',800,600,250,'b8ffc0','18a860');i=im(s,grain=0);
    O=Image.open(U+'objetos.png');import json;J=json.load(open(U+'objetos.json'));r=J['tetera'];q=O.crop((r[0],r[1],r[0]+r[2],r[1]+r[3])).resize((r[2]*2,r[3]*2),Image.LANCZOS).rotate(12,expand=True);i.alpha_composite(q,(40,480));i=i.crop(i.getbbox());i.save(U+'logo.webp',quality=92);return i
def fondo():
    s=Lienzo(2400,1080,8);s.poly([(0,0),(2400,0),(2400,1080),(0,1080)],'4a1a52',0,0,c2='1c0c30');rayos(s,1050,620,26,'7a2a60',.45);q=60
    for i in range(41):
        for j in(0,1,16,17):
            X,Y=i*q+30*(j%2),j*q+30;s.poly([(X+(26 if t%2==0 else 12)*math.cos(t*math.pi/8),Y+(26 if t%2==0 else 12)*math.sin(t*math.pi/8)) for t in range(16)],['c8842a','1f7a7a','a82a4a'][(i+j)%3],2.,0,.55)
    im(s,grain=.05).convert('RGB').save(U+'fondo.webp',quality=88)
def minis():
    for n in range(1,11):
        x={1:3000,2:4300,3:300,4:1300,5:1400,6:1300,7:1300,8:1300,9:1300,10:1900}[n];F=Image.new('RGBA',(1920,1080))
        F.paste(Image.open(G+f'fondos/f{n}_c0.png'),(0,0))
        for i in range(3):F.alpha_composite(Image.open(G+f'fondos/f{n}_m{i}.png').convert('RGBA'),(0,0)) if 0 else F.paste(q:=Image.open(G+f'fondos/f{n}_m{i}.png').convert('RGBA'),(int(i*1536-x*.4667),0),q)
        for i in range(4):q=Image.open(G+f'fondos/f{n}_p{i}.png').convert('RGBA');F.paste(q,(i*1920-x,0),q)
        F.convert('RGB').crop((260,0,1660,860)).resize((651,400),Image.LANCZOS).save(U+f'mini{n}.webp',quality=86)
def icono():
    s=Lienzo(512,512,9);s.poly([(0,0),(512,0),(512,512),(0,512)],'ffb030',0,0,c2='c81e3a');rayos(s,256,280,16,'ffe070',.6);B=im(s,grain=0);pega(B,R_+'hassan_grito.png',190,-150,620,True);pega(B,R_+'veterano_grito.png',-150,-90,640)
    import json;O=Image.open(U+'objetos.png');J=json.load(open(U+'objetos.json'));r=J['tetera'];q=O.crop((r[0],r[1],r[0]+r[2],r[1]+r[3])).resize((r[2]*2,r[3]*2),Image.LANCZOS);B.alpha_composite(q,(250,345));B.save(U+'icon.png');B.resize((192,192),Image.LANCZOS).save(U+'icon192.png')
    A=Image.new('RGBA',(432,432));A.alpha_composite(B.resize((432,432),Image.LANCZOS));A.save(U+'icon_bg.png');T=Image.new('RGBA',(432,432));T.save(U+'icon_fg.png')
    L=Image.open(U+'logo.webp');L.thumbnail((1100,700));L.save(U+'splash.png')
def webp():
    from concurrent.futures import ThreadPoolExecutor as X
    def f(p):
        i=Image.open(p);k=dict(quality=93,method=4) if '/fondos/' in p or '/retratos/' in p else dict(lossless=True,quality=60,method=2,exact=True);i.save(p[:-3]+'webp',**k)
        return p
    for p in X(4).map(f,glob.glob(G+'fondos/*.png')+glob.glob(G+'retratos/*.png')+glob.glob(G+'chars/*.png')):os.remove(p)
if __name__=='__main__':
    for n in sys.argv[1:]:globals()[n]()
