"""Objetos que llevan los luchadores, dibujados a mano por poligonos y pasados a pixel (paleta propia a partir del indice 160)."""
import numpy as np,cv2
from PIL import Image,ImageDraw
BASE=160
COL=['140814','7a3c18','b8682c','f0a850','ffd890', '8c1c30','d83048','ff7080', '1c5c8c','2c94d0','90e0ff', 'c8c8dc','ffffff','6c6c88', '20202c','3c3c50', '6a3c1c','a86c30','e0a860', 'e8b020','fff080', '0c6a40','1ca860', '8a5a20','d8a050','ffe0a0']
I={c:BASE+i for i,c in enumerate(COL)}
def pal(t):
    for c,i in I.items():t[i]=(*[int(c[j:j+2],16) for j in(0,2,4)],255)
    return t
Q=4
def _cv(n=160):im=Image.new('L',(n*Q,n*Q),0);return im,ImageDraw.Draw(im),n*Q/2
def bulto():
    im,d,c=_cv();q=Q;E=lambda x,y,rx,ry,k:d.ellipse([c+(x-rx)*q,c+(y-ry)*q,c+(x+rx)*q,c+(y+ry)*q],fill=I[k])
    E(0,0,31,24,'140814');E(0,0,30,23,'1c5c8c');E(-2,-3,27,19,'2c94d0');E(-6,-9,15,7,'90e0ff')
    a=np.array(im)
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];m=(a!=0)&(a!=I['140814']);X=(xx-c)/q;Y=(yy-c)/q;a[m&(np.abs(X-10+Y*Y*.012)<2.4)]=I['d83048'];a[m&(np.abs(X+12-Y*Y*.012)<2.4)]=I['d83048'];a[m&(np.abs(Y-2-X*X*.006)<2.)]=I['f0a850'];a[m&(np.abs(X-10+Y*Y*.012)>2.4)&(np.abs(X-10+Y*Y*.012)<3.2)]=I['8c1c30']
    im=Image.fromarray(a);d=ImageDraw.Draw(im);d.polygon([(c-6*q,c-23*q),(c-13*q,c-33*q),(c-3*q,c-28*q),(c+4*q,c-34*q),(c+6*q,c-23*q)],fill=I['1c5c8c']);d.polygon([(c-4*q,c-23*q),(c-9*q,c-30*q),(c-1*q,c-26*q)],fill=I['90e0ff']);return im,(0,-20)
def bate():
    im,d,c=_cv();q=Q;R=lambda x0,y0,x1,y1,k:d.rectangle([c+x0*q,c+y0*q,c+x1*q,c+y1*q],fill=I[k]);R(-3,-4,17,4,'140814');R(-2,-3,16,3,'8c1c30');R(-2,-3,16,-1,'d83048');R(16,-7,62,7,'140814');R(17,-6,61,6,'a86c30');R(17,-6,61,-1,'e0a860');R(17,2,61,3,'6a3c1c');R(40,-6,45,6,'2c94d0');return im,(0,0)
def guit():
    im,d,c=_cv();q=Q;E=lambda x,y,rx,ry,k:d.ellipse([c+(x-rx)*q,c+(y-ry)*q,c+(x+rx)*q,c+(y+ry)*q],fill=I[k]);R=lambda x0,y0,x1,y1,k:d.rectangle([c+x0*q,c+y0*q,c+x1*q,c+y1*q],fill=I[k])
    R(-8,-3,36,3,'140814');R(-7,-2,36,2,'6a3c1c');R(-7,-2,36,-1,'b8682c');R(-14,-5,-6,5,'140814');R(-13,-4,-7,4,'c8c8dc');E(42,0,14,15,'140814');E(58,0,17,19,'140814');E(42,0,13,14,'8c1c30');E(58,0,16,18,'8c1c30');E(41,-2,11,10,'d83048');E(57,-3,13,13,'d83048');E(56,-9,7,3,'ff7080');R(38,-2,62,2,'ffffff');R(60,-5,63,5,'c8c8dc');return im,(0,0)
def tetera():
    im,d,c=_cv();q=Q;E=lambda x,y,rx,ry,k:d.ellipse([c+(x-rx)*q,c+(y-ry)*q,c+(x+rx)*q,c+(y+ry)*q],fill=I[k])
    d.polygon([(c+10*q,c+4*q),(c+24*q,c-10*q),(c+21*q,c-12*q),(c+8*q,c-6*q)],fill=I['140814']);d.polygon([(c+10*q,c+2*q),(c+22*q,c-10*q),(c+9*q,c-4*q)],fill=I['c8c8dc']);E(0,2,14,12,'140814');E(0,2,13,11,'6c6c88');E(-1,0,12,9,'c8c8dc');E(-3,-3,6,4,'ffffff');d.polygon([(c-7*q,c-8*q),(c,c-17*q),(c+7*q,c-8*q)],fill=I['140814']);d.polygon([(c-6*q,c-8*q),(c,c-15*q),(c+6*q,c-8*q)],fill=I['e8b020']);d.arc([c-24*q,c-9*q,c-8*q,c+10*q],60,300,fill=I['140814'],width=3*q);return im,(6,-4)
def malet():
    im,d,c=_cv();q=Q;R=lambda x0,y0,x1,y1,k:d.rectangle([c+x0*q,c+y0*q,c+x1*q,c+y1*q],fill=I[k]);d.arc([c-3*q,c-8*q,c+5*q,c+8*q],90,270,fill=I['140814'],width=3*q);R(1,-18,29,18,'140814');R(2,-17,28,17,'6a3c1c');R(2,-17,28,-4,'a86c30');R(2,-17,28,-14,'e0a860');R(2,-1,28,1,'140814');R(1,-9,5,-5,'fff080');R(1,5,5,9,'fff080');return im,(0,0)
def balon():
    im,d,c=_cv();q=Q;E=lambda x,y,rx,ry,k:d.ellipse([c+(x-rx)*q,c+(y-ry)*q,c+(x+rx)*q,c+(y+ry)*q],fill=I[k]);E(0,0,11,11,'140814');E(0,0,10,10,'c8c8dc');E(-1,-2,8,7,'ffffff')
    for a in range(5):t=a*1.257+.3;E(6.6*np.cos(t),6.6*np.sin(t),2.6,2.6,'20202c')
    E(0,0,3,3,'20202c');return im,(8,2)
FN=dict(bulto=bulto,bate=bate,guit=guit,tetera=tetera,malet=malet,balon=balon,balon2=balon);_c={}
RAD=dict(bulto=30,bate=20,guit=22,tetera=14,malet=16,balon=10,balon2=10)
def place(o,mt,name):
    """compone el objeto en el dibujo indexado; devuelve el centro util para la caja de golpe"""
    if name not in _c:_c[name]=FN[name]()
    im,anc=_c[name];hr=np.array(mt['handR']);hl=np.array(mt['handL']);fr=np.array(mt['foreR']);d=hr-fr;ang=np.arctan2(d[1],d[0]);p=hr.copy();rot=0;front=True;ctr=None
    if name in('bate','guit'):rot=ang-.35 if d[0]>-4 else ang+.5;ctr=hr+np.array([np.cos(rot),np.sin(rot)])*(44 if name=='bate' else 52);front=d[0]>-30
    elif name=='bulto':
        two=np.linalg.norm(hr-hl)<46;p=(hr+hl)/2 if two else hr;u=np.array([0,-1.]) if p[1]<mt['head'][1]+6 else np.array([np.cos(ang),np.sin(ang)]);p=p+u*22;ctr=p
    elif name=='malet':rot=ang;ctr=hr+np.array([np.cos(rot),np.sin(rot)])*16
    elif name=='tetera':p=hr+[7,-3];ctr=p
    elif name=='balon':p=np.array(mt['toeL'])+[8,-8];ctr=p
    elif name=='balon2':p=np.array(mt['toeR'])+[8,-6];ctr=p
    n=im.width;r=np.array(im.rotate(-np.degrees(rot),Image.NEAREST))[Q//2::Q,Q//2::Q];h=r.shape[0]//2;x0=int(round(p[0]))-h;y0=int(round(p[1]))-h
    H,W=o.shape;ys,xs=np.where(r>0);Y=ys+y0;X=xs+x0;k=(Y>=0)&(Y<H)&(X>=0)&(X<W);Y,X,v=Y[k],X[k],r[ys[k],xs[k]]
    if front:
        keep=np.ones(len(Y),bool)
        for h_ in(hr,hl):keep&=np.hypot(X-h_[0],Y-h_[1])>(5.5 if name in('bate','guit','malet','tetera') else 0)
        o[Y[keep],X[keep]]=v[keep]
    else:
        z=o[Y,X]==0;o[Y[z],X[z]]=v[z]
    return ctr if ctr is not None else p
