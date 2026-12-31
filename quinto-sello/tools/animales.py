"""Animales de la calle: gfx/vida.png (celda 40x36, filas = especie x 5 direcciones; gaviota en vuelo 8 direcciones) y vida.json"""
import json,os;from multiprocessing import Pool
from escultor import *
G=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/';PI=np.pi;S=np.sin;C=np.cos;W,H,OX,OY=40,36,20,29
RP=dict(cu=R('2c3040 4c5468 747e94 a0aabc ccd4e0'),cl=R('20443c 2c7060 5c8c94 9c84b4'),pi=R('a04838 e08058'),ne=R('14101c 2c2838'),bl=R('9ca4b4 d0d4dc f4f4f8 ffffff'),oj=R('f8a030 ffd060'))
def paloma(f):
    e=Esc();a=dict(idl=0,pic=.95,an1=.1,an2=-.05,vu0=-.25,vu1=-.25,vu2=-.25)[f];vu=f[:2]=='vu'
    e.pon(rx(a*.45),(0,4.2 if not vu else 5,0));e.grupo();e.esf((0,0,0),(2.5,2.4,4.),'cu',1.);e.esf((0,-.2,-3.4),(1.3,.8,2.6),'cu',1.);e.grupo();e.esf((0,-.1,-5.2),(1.2,.6,1.2),'ne')
    k=(0,2.9,3.2) if f!='pic' else(0,.4,5.);e.grupo();e.cap((0,.8,2.4),k,1.7,1.35,'cl',.8);e.grupo();e.esf(k,(1.6,1.6,1.7),'cu');e.grupo();e.cap((k[0],k[1]-.2,k[2]+1.4),(k[0],k[1]-.7,k[2]+2.6),.55,.3,'ne');[(e.grupo(),e.esf((s*1.3,k[1]+.3,k[2]+.7),.5,'oj')) for s in(1,-1)]
    if vu:
        z=dict(vu0=4.5,vu1=.6,vu2=-3.2)[f];[(e.grupo(),e.cap((s*1.4,1.2,.4),(s*5.4,1.2+z*.6,.2),1.5,1.4,'cu',.6),e.cap((s*5.4,1.2+z*.6,.2),(s*9.2,1.2+z,-1.8),1.4,.5,'ne',.8)) for s in(1,-1)]
    else:[(e.grupo(),e.esf((s*2.,.5,-.8),(.9,1.7,3.4),'cu'),e.grupo(),e.cap((s*2.7,.6,-1.6),(s*2.6,.2,-3.6),.5,.4,'ne')) for s in(1,-1)]
    e.fin()
    if not vu:
        d=dict(an1=1.4,an2=-1.4).get(f,0);[(e.grupo(),e.cap((s*1.1,2.4,.2),(s*1.1,.4,.4+s*d),.45,.45,'pi')) for s in(1,-1)]
    return e,RP
def cuadru(f,ram,alto,largo,gor,cab,ore,cola,hoc): # f: se0 se1 a0..a5
    e=Esc();sen=f[:2]=='se';i=int(f[-1]);ph=i*PI/3;yb=alto*.62+.4*abs(S(ph))*(not sen)
    if sen:e.grupo();e.cap((0,yb+1.6,largo*.32),(0,yb*.55,-largo*.30),gor*.92,gor*1.15,'pe',1.);cz=V(0,yb+alto*.42,largo*.44)
    else:e.grupo();e.cap((0,yb+.2,largo*.38),(0,yb,-largo*.40),gor,gor*.94,'pe',1.);cz=V(0,yb+alto*.30,largo*.62)
    for s in(1,-1):
        for z,o in((.36,0),(-.36,PI)):
            d=S(ph+o+(0 if s>0 else PI*.5))*alto*.26 if not sen else 0;lv=max(0,C(ph+o+(0 if s>0 else PI*.5)))*1. if not sen else 0
            if sen and z<0:e.grupo();e.esf((s*gor*.85,1.4,-largo*.18),(gor*.5,1.5,largo*.22),'pe',.6);continue
            e.grupo();h=V(s*gor*.55,yb,largo*z);p=V(s*gor*.6,.6+lv,largo*z+d);m=(h+p)/2+V(0,0,-.6 if z<0 else .4);e.cap(h,m,gor*.42,gor*.34,'pe',.4);e.cap(m,p,gor*.34,gor*.32,'pa',.4)
    e.grupo();e.cap((0,yb+.6,largo*.36),cz,gor*.62,gor*.6,'pe',.8);e.grupo();e.esf(cz,(cab,cab*.92,cab),'pe',.8);e.esf(cz+V(0,-cab*.32,cab*.8),(cab*.5,cab*.42,hoc),'mo',.6);e.grupo();e.esf(cz+V(0,-cab*.14,cab*.8+hoc),cab*.2,'ne')
    for s in(1,-1):
        e.grupo()
        if ore=='pun':e.cap(cz+V(s*cab*.55,cab*.5,0),cz+V(s*cab*.72,cab*1.32,0),cab*.34,cab*.08,'pe')
        else:e.cap(cz+V(s*cab*.8,cab*.45,0),cz+V(s*cab*1.12,-cab*.45,.3),cab*.36,cab*.30,'pa')
        e.grupo();e.esf(cz+V(s*cab*.40,cab*.14,cab*.86),cab*.17,'oj')
    b=S(i*PI/1.5+.4)*1.5;t=V(0,yb+(-.6 if sen else .6),-largo*.46);e.grupo();m=t+V(b*.6,cola*.45,-cola*.5) if not sen else V(gor*.8,1.,-largo*.30);z=m+V(b,cola*.6,-cola*.05) if not sen else V(gor*1.3+b*.3,1.1,largo*.10);e.cap(t,m,gor*.30,gor*.28,'pe',.6);e.cap(m,z,gor*.28,gor*.18,'pa',.6);return e,ram
def rm(a,b,c,o):return dict(pe=ramp(a,6,1.1),pa=ramp(b,6,1.1),mo=ramp(c,5,1.),ne=R('1c1018 3a2430'),oj=o)
GAT=[rm('e08838','f8c070','fff0dc',R('244c24 7cd850')),rm('343040','4c4860','d8d4e0',R('5c5010 f8d840')),rm('d8d4d8','8c7468','fffaf4',R('1c4c6c 64c0e8'))];PER=[rm('b87840','8c5428','f0d8b0',R('140c14 2c1c1c')),rm('f0e8dc','5c4438','fffaf0',R('140c14 2c1c1c'))]
def gaviota(f):
    e=Esc();z=dict(g0=2.6,g1=.8,g2=-2.)[f];e.grupo();e.esf((0,0,0),(2.,1.8,5.),'bl',1.);e.esf((0,.3,4.6),(1.5,1.5,1.7),'bl',1.);e.esf((0,-.1,-5.),(1.8,.5,2.),'bl',1.);e.grupo();e.cap((0,.1,6.),(0,-.2,7.6),.6,.4,'oj')
    for s in(1,-1):e.grupo();e.cap((s*1.4,.5,.8),(s*8.,.5+z*.7,2.4),1.4,1.3,'cu2',.6);e.cap((s*8,.5+z*.7,2.4),(s*15.,.5+z,-1.6),1.3,.6,'cu2',.6);e.grupo();e.cap((s*13.4,.5+z*.95,-.6),(s*16.4,.5+z,-2.6),.8,.4,'ne')
    return e,{**RP,'cu2':R('7c8498 a8b0c0 d0d6e0 eceff4')}
AN=['se0','se1']+['a%d'%i for i in range(6)];ES=[('paloma',['idl','pic','an1','an2','vu0','vu1','vu2'],5),*[('gato%d'%i,AN,5) for i in range(3)],*[('perro%d'%i,AN,5) for i in range(2)],('gaviota',['g0','g1','g2'],8)]
def una(a):
    n,f,d=a
    if n=='paloma':e,r=paloma(f)
    elif n=='gaviota':e,r=gaviota(f);return a,pixela(e,r,W,H,OX,18,-d*PI/4,.95,4,peso={'oj':1.5,'ne':1.2},sel=.4)[0]
    elif n[:4]=='gato':e,r=cuadru(f,GAT[int(n[4])],10,9.5,2.5,3.1,'pun',9,.5)
    else:e,r=cuadru(f,PER[int(n[5])],14,13,3.5,3.9,'cai',8,2.6)
    return a,pixela(e,r,W,H,OX,OY,-d*PI/4,.45,4,peso={'oj':2.2,'ne':1.6,'pi':1.5},sel=.4)[0]
if __name__=='__main__':
    L=[(n,f,d) for n,F,D in ES for f in F for d in range(D)]
    with Pool(4) as p:o=dict(p.map(una,L,6))
    fi=sum(D for _,_,D in ES);im=np.zeros((fi*H,8*W,4),np.uint8);y=0;J={}
    for n,F,D in ES:
        J[n]=[y,len(F)]
        for d in range(D):
            for i,f in enumerate(F):im[(y+d)*H:(y+d+1)*H,i*W:i*W+W]=o[(n,f,d)]
        y+=D
    Image.fromarray(im).save(G+'vida.png',optimize=True);json.dump(J,open(G+'vida.json','w'));print(J,im.shape);k=np.concatenate([im[:H*15],np.zeros((H*15,8,4),np.uint8),im[H*15:H*30],np.zeros((H*15,8,4),np.uint8),np.concatenate([im[H*30:],np.zeros((H*15-(fi*H-H*30),8*W,4),np.uint8)])],1);b=Image.new('RGBA',(k.shape[1],k.shape[0]),(120,130,120,255));b.alpha_composite(Image.fromarray(k));b.resize((b.width*3//2,b.height*3//2),0).save('/opt/q/ver.png')
