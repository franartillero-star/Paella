"""Version 3: arboles, mobiliario, coches, barcos, monumentos, muebles y objetos como mallas fijas.
  game/m3/piezas.dat    json {nombre:[desplazamientos...]} + datos; superficie 0 solida (color + capa de textura o 200 si da luz), 1 hojas (recortadas)
  game/gfx3/hojas.dat   hojas, agujas, flores y palmas (gris que se tine)"""
import os,sys,json,struct,zlib,numpy as np
from PIL import Image,ImageDraw
import malla as ML,props,enseres,objetos,fiestas3
from props import *
from texturas3 import MUROS
A_=os.path.dirname(os.path.abspath(__file__));MI={n:i for i,(n,_) in enumerate(MUROS)}
TX=dict(mad='madera',tco='madera',tpa='madera',caf='madera',pie='hormi',pid='roca',hor='hormi',hor2='roca',hie='metal',gri='metal',osc='metal',tej='tela',ter='revoco',ama2='sillar',cre='revoco',mus='hoja')
VEG={'ho1','ho2','ho3','pin','pal','jac','bug','mus'}
def lum(c):return .3*c[0]+.59*c[1]+.11*c[2]
def apaga(c,k=.80,g=.94):l=lum(c);return tuple(int(max(0,min(255,(l+(v-l)*k)*g))) for v in c)
def verde(c):l=lum(c);r,g,b=apaga(c,.72,.92);return(int(min(255,r*1.0+l*.16)),int(g*.94),int(b*.66))
def colr(ram,m,f=None):
    r_=ram.get(m);r_=ram['pie'] if r_ is None else r_;c=r_[min(len(r_)-1,int(len(r_)*((.58 if m not in ML.LUZ else .7) if f is None else f)))]
    if m in ML.LUZ:return tuple(int(v) for v in c)
    return verde(c) if m in VEG-{'jac','bug'} else apaga(c)
class Pieza:
    def __init__(s):s.a=[];s.h=[]
    def tri(s,P,N,C,T):s.a.append((np.asarray(P,np.float32),np.asarray(N,np.float32),np.asarray(C,np.uint8),np.asarray(T,np.int32)))
    def quad(s,P,c,l,som=1.): # a b c d antihorario visto de fuera
        P=np.array(P,np.float32);n=np.cross(P[1]-P[0],P[2]-P[0]);q=np.linalg.norm(n)
        if q<1e-7:n=np.cross(P[2]-P[0],P[3]-P[0]);q=np.linalg.norm(n)+1e-9
        s.tri(P,np.tile(n/q,(4,1)),np.tile(np.array([*(min(255,int(v*som)) for v in c),l],np.uint8),(4,1)),[(0,2,1),(0,3,2)])
    def loft(s,S_,c,l,tapas=(1,1),col=None,suave=.0): # secciones con el mismo numero de puntos, en orden antihorario vistas desde +z
        n=len(S_[0])
        for i in range(len(S_)-1):
            for j in range(n):
                k=(j+1)%n;cc=col(i,j) if col else c;cc,ll=cc if isinstance(cc[0],tuple) else(cc,l);s.quad([S_[i][j],S_[i+1][j],S_[i+1][k],S_[i][k]],cc,ll)
        for e,f in((0,tapas[0]),(-1,tapas[1])):
            if not f:continue
            P=S_[e];
            for j in range(1,n-1):q=[P[0],P[j],P[j+1],P[j+1]];s.quad(q if e else q[:2][::1] and [P[0],P[j+1],P[j],P[j]],c,l)
    def caja(s,x0,y0,z0,x1,y1,z1,c,l=0):
        q=s.quad;q([(x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)],c,l);q([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],c,l);q([(x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1)],c,l);q([(x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0)],c,l);q([(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)],c,l)
    def hoja(s,c,u,v,nom,col,N=None,rec=None): # cuadro centrado en c con semiejes u v
        c,u,v=(np.array(a,np.float32) for a in(c,u,v));P=np.array([c-u-v,c+u-v,c+u+v,c-u+v],np.float32);s.franja(P,nom,col,N,rec)
    def franja(s,P,nom,col,N=None,rec=None):
        x0,y0,x1,y1=HO[nom];r=rec or(0,0,1,1);e=.01;U=[(x0+(x1-x0)*(e+(1-2*e)*a),y1-(y1-y0)*(e+(1-2*e)*b)) for a,b in((r[0],r[1]),(r[2],r[1]),(r[2],r[3]),(r[0],r[3]))];P=np.array(P,np.float32);N=np.array(N if N is not None else(0,1,0),np.float32);N=N if N.ndim==2 else np.tile(N,(4,1))
        col=np.array(col,np.uint8);col=col if col.ndim==2 else np.tile(np.array([*col[:3],255],np.uint8),(4,1));s.h.append((P,N,col,np.array(U,np.float32)))
    def esc(s,ram,e,k=1/16.,ao=True,lod=None): # mete una escena de volumenes
        for m,l in ML.filas(e):
            P,N,E,T=ML.unidad(l);B=ML.huesos(l);c=colr(ram,m)
            if int(l[0])==1:
                a,r1,b,r2=B[0,:3],B[0,3],B[1,:3],B[1,3];d=b-a;L_=np.linalg.norm(d);d=d/L_ if L_>1e-4 else np.array((0,1.,0));u=np.cross(d,(0,1,0) if abs(d[1])<.9 else(1,0,0));u/=np.linalg.norm(u);w=np.cross(u,d);q=P[:,:1]*u+P[:,1:2]*d+P[:,2:3]*w;X=np.where((E>1.5)[:,None],b+q*r2,a+q*r1);M=q
            else:
                X=P@B[:,:3].T+B[:,3];I=np.linalg.inv(B[:,:3]);M=N@I;M/=np.linalg.norm(M,axis=1)[:,None]+1e-9
                if np.linalg.det(B[:,:3])<0:T=T[:,::-1]
            f=np.ones(len(X)) if m in ML.LUZ or not ao else .66+.34*np.clip(X[:,1]/9,0,1);f=f*(.86+.14*np.clip(M[:,1]+.6,0,1)) if m not in ML.LUZ else f
            C=np.empty((len(X),4),np.uint8);C[:,:3]=np.clip(np.array(c)*f[:,None],0,255);C[:,3]=200 if m in ML.LUZ else MI[TX.get(m,'liso')];s.tri(X*k,M,C,T)
    def junta(s):
        o=0;V_=[];N_=[];C_=[];T_=[]
        for P,N,C,T in s.a:V_.append(P);N_.append(N);C_.append(C);T_.append(T+o);o+=len(P)
        A=(np.concatenate(V_),np.concatenate(N_),np.concatenate(C_),np.concatenate(T_)) if V_ else None;B=None
        if s.h:n=len(s.h);B=tuple(np.concatenate([h[i] for h in s.h]) for i in range(4))+((np.arange(n)[:,None,None]*4+np.array([[0,2,1],[0,3,2]])).reshape(-1,3).astype(np.int32),)
        return A,B
# ------------------------------------------------------------- hojas
HO=dict(ancha=(0,0,.25,.5),aguja=(.25,0,.5,.5),menuda=(.5,0,.75,.5),flor=(.75,0,1,.5),palma=(0,.5,.5,1),paja=(.5,.5,.75,1),punta=(.75,.5,1,1))
def atlas():
    S=4;im=Image.new('RGBA',(256*S,128*S),(150,150,150,0));d=ImageDraw.Draw(im);g=np.random.default_rng(5)
    def hj(cx,cy,a,l,w,v):
        c,s_=np.cos(a),np.sin(a);P=[(t*l,w*np.sin(np.pi*t**.8)) for t in np.linspace(0,1,7)];P+=[(x,-y) for x,y in P[::-1]];v=int(max(40,min(255,v)));d.polygon([((cx+x*c-y*s_)*S,(cy+x*s_+y*c)*S) for x,y in P],fill=(v,v,v,255))
    def nube(x0,y0,n,R,l,w,esp=0):
        for i in range(n):
            t=i/n;r=R*np.sqrt(1-t)*g.uniform(.55,1);a=g.uniform(0,6.28);b=a+g.uniform(-1,1);hj(x0+32+r*np.cos(a)*.8,y0+32+r*np.sin(a)*.8,b,l*g.uniform(.7,1.2),w*g.uniform(.7,1.2),92+118*t+g.uniform(-26,26))
    nube(0,0,120,27,11,3.6);nube(128,0,210,27,6.5,2.3)
    for i in range(300): # agujas
        t=i/300;a=g.uniform(0,6.28);r=24*np.sqrt(1-t)*g.uniform(.2,1);x,y=96+r*np.cos(a),32+r*np.sin(a);b=a+g.uniform(-.7,.7);v=int(86+120*t+g.uniform(-22,22));d.line([(x*S,y*S),((x+9*np.cos(b))*S,(y+9*np.sin(b))*S)],fill=(v,v,v,255),width=int(S*1.1))
    nube(192,0,70,26,7,2.4)
    for i in range(46):
        a=g.uniform(0,6.28);r=25*np.sqrt(g.random());x,y=224+r*np.cos(a),32+r*np.sin(a);q=g.uniform(2.4,3.8);[d.ellipse([(x+np.cos(b)*q*.7-q*.62)*S,(y+np.sin(b)*q*.7-q*.62)*S,(x+np.cos(b)*q*.7+q*.62)*S,(y+np.sin(b)*q*.7+q*.62)*S],fill=(int(v),)*3+(255,)) for v in(g.uniform(190,255),) for b in np.arange(0,6.28,1.57)]
    for i in range(44): # palma: nervio a lo largo de x
        t=i/43;x=4+t*116;l=27*np.sin(np.pi*min(1,.18+t*.86))**.6
        for s_ in(1,-1):v=150+50*t+g.uniform(-30,30)+(14 if s_>0 else -14);hj(x,96,s_*(1.15-.55*t)+g.uniform(-.08,.08),l*g.uniform(.86,1.05),1.7,v)
    d.line([(2*S,96*S),(122*S,96*S)],fill=(210,206,190,255),width=int(S*2))
    for i in range(38):x=160+g.uniform(-20,20);hj(x,127,-1.5708+(x-160)*.022+g.uniform(-.2,.2),g.uniform(34,60),1.5,g.uniform(110,230))
    for i in range(16):a=-1.5708+(i-7.5)*.19;hj(224,124,a,g.uniform(46,58),2.6,g.uniform(120,220))
    a=np.array(im.resize((256,128),Image.BOX));m=a[...,3]>108;c=np.array(im).reshape(128,S,256,S,4).astype(float);w=c[...,3:]/255.;rgb=(c[...,:3]*w).sum((1,3))/np.maximum(1e-6,w.sum((1,3)));o=np.zeros((128,256,4),np.uint8);o[...,:3]=rgb
    from scipy import ndimage as nd
    i=nd.distance_transform_edt(~m,return_distances=False,return_indices=True);o[...,:3]=o[...,:3][i[0],i[1]];o[...,3]=np.where(m,255,0);Image.fromarray(o).save(A_+'/../game/gfx3/hojas.dat',format='PNG',optimize=True)
PZ_=None
def copa3(e,c,rx_,ry_,rz_,m,n=22,s=1,m2=None,r0=.42,r1=.6): # en vez de bolas: un nucleo oscuro y ramilletes de hojas
    g=rg(s+77);c=V(*c);A,b=e.T[-1];cw=A@c+b;k=1/16.;nom={'pin':'aguja','ho1':'ancha','ho2':'menuda','ho3':'menuda','jac':'flor','bug':'flor'}.get(m,'ancha');R_=np.array((rx_,ry_,rz_));P_,N_,_,T_=ML.unidad([0]*16+[3.,3,3,0]);nc=np.array(colr(K_,m))*.42
    PZ_.tri((P_*R_*.66+cw)*k,N_,np.tile(np.array([*nc.astype(int),MI['hoja']],np.uint8),(len(P_),1)),T_);n=int(max(14,min(54,n*1.7)));h_=min(rx_,max(ry_,rx_*.62))
    for i in range(n):
        h=1-1.72*(i+.5)/n;q=np.sqrt(max(0,1-h*h));a=i*2.39996+g.random()*.6;d=np.array((np.cos(a)*q,h,np.sin(a)*q));f=g.uniform(.62,.86);p=cw+d*R_*f;N=d/R_;N/=np.linalg.norm(N);N=N*.8+np.array((0,.35,0));N/=np.linalg.norm(N);w=d+g.normal(0,.33,3)+np.array((0,.25,0));w/=np.linalg.norm(w);u=np.cross(w,(0,1,0) if abs(w[1])<.95 else(1,0,0));u/=np.linalg.norm(u);v=np.cross(u,w);z=g.uniform(0,6.28);u,v=u*np.cos(z)+v*np.sin(z),v*np.cos(z)-u*np.sin(z);t=g.uniform(.40,.58)*h_
        mm=m2 if m2 and g.random()<.25 else m;cl=np.array(colr(K_,mm,.62))*(.80 if mm in('jac','bug') else 1.)*g.uniform(.86,1.16)*(.62+.42*np.clip((h+.9)/1.6,0,1));PZ_.hoja(p*k,u*t*k,v*t*k,{'jac':'flor','bug':'flor'}.get(mm,nom),np.clip(cl,0,255),N)
def fl3(e,c,r_,m,n,s=2,cap=.9):
    g=rg(s)
    for i in range(n):h=g.uniform(-.3,1);R_=np.sqrt(1-h*h);an=g.uniform(0,2*PI);e.grupo();e.esf(V(*c)+V(C(an)*R_*r_[0],h*r_[1],S(an)*R_*r_[2])*.95,g.uniform(.8,1.15)*cap*(1.15 if m=='nrj' else 1.),m)
def palmera3(e,s,h,cu):
    g=rg(s);h*=1.12;p=V(0,0,0);n=7;k=1/16.
    for i in range(n):
        q=V(cu*(i+1)**1.6/n**1.6*h*.18,(i+1)*h/n,0);a=2.5-.12*i;PZ_.esc(K_,_u(lambda e_,p=p,q=q,a=a:e_.cap(p,q,a*1.05,a*.86,'tpa')));p=q
    PZ_.esc(K_,_u(lambda e_:(e_.esf(p+V(0,-.4,0),(3.1,2.8,3.1),'tco'),[e_.esf(p+V(C(a)*2.8,-2.6,S(a)*2.8),1.5,'nrj') for a in(.5,2.6,4.7)])),ao=False)
    for i in range(20):
        an=i*2.39996;cap_=i/20.;el=1.15-1.45*cap_;L_=g.uniform(15.5,19.5)*(1.32 if h>90 else 1.);d=V(C(an),0,S(an));u=np.cross(d,V(0,1,0));a=p+V(0,.6,0);J=5;q0=None;cc=np.array(colr(K_,'pal',.62))*g.uniform(.85,1.15)*(1.1-.45*cap_)
        for j in range(J+1):
            t=j/J;c=p+V(0,.6,0)+d*L_*(t*(1.02-.16*t))+V(0,el*L_*.62*t-L_*(.62+.18*el)*t*t,0);w=(7.2 if h>90 else 5.6)*np.sin(np.pi*min(1,.16+t*.84))**.55;pl=V(0,-w*.42,0);fila=(c+u*w+pl,c,c-u*w+pl)
            if q0 is not None:
                for l0,l1,v0,v1 in((0,1,1,.5),(1,2,.5,0)):
                    N=np.array([d*.35+V(0,.9,0)+u*(.5 if l0==0 else -.5)]*4);N/=np.linalg.norm(N,axis=1)[:,None];PZ_.franja(np.array([q0[l0],fila[l0],fila[l1],q0[l1]])*k,'palma',np.clip(cc,0,255),N,((j-1)/J,v0,j/J,v1))
            q0=fila
def _u(f):e=Esc();e.grupo();f(e);return e
for M_ in(props,enseres,objetos):
    for n,f in(('copa',copa3),('fl',fl3),('palmera',palmera3)):
        if hasattr(M_,n):setattr(M_,n,f)
# ------------------------------------------------------------- coches
def rueda(p,x,z,r=.27,w=.15):
    n=12;s=np.sign(x)
    for i in range(n):
        a,b=2*PI*i/n,2*PI*(i+1)/n;A=(r*C(a),r*S(a));B=(r*C(b),r*S(b));x0,x1=x-w/2,x+w/2;p.quad([(x0,r+A[1],z+A[0]),(x0,r+B[1],z+B[0]),(x1,r+B[1],z+B[0]),(x1,r+A[1],z+A[0])],(38,36,42),0)
        xo=x+s*w/2;q=[(xo,r,z),(xo,r+B[1],z+B[0]),(xo,r+A[1],z+A[0])];q=q if s>0 else[q[0],q[2],q[1]];p.quad([*q,q[2]],(40,38,44),0);q=[(a_[0]+s*.008,r+(a_[1]-r)*.58,z+(a_[2]-z)*.58) for a_ in q];p.quad([*q,q[2]],(150,150,158) if i%3 else(96,96,106),MI['metal'])
def coche3(col,tipo='uti',taxi=0,puerta=1):
    p=Pieza();c=apaga(col,.84,.92);osc=tuple(int(v*.72) for v in c);VID=(44,58,78);H=dict(uti=1.02,fur=1.62,bus=2.15)[tipo];L_=dict(uti=1.66,fur=1.95,bus=2.75)[tipo];W=dict(uti=.69,fur=.76,bus=.84)[tipo];bel=dict(uti=.68,fur=.86,bus=1.06)[tipo];y0=.16
    def sec(z,yb,wb,ym,wm,yt,wt):return[(-wb,yb,z),(wb,yb,z),(wm,yb+.12,z),(wm,ym,z),(wt,yt,z),(-wt,yt,z),(-wm,ym,z),(-wm,yb+.12,z)]
    if tipo=='uti':Z=[(-L_,.24,.52,.46,.60,.55,.55),(-L_+.10,y0,.60,.56,W-.02,.66,.62),(-1.15,y0,.62,.62,W,.72,.64),(-.2,y0,.62,.62,W,.72,.64),(.62,y0,.62,.60,W,.70,.62),(L_-.35,y0,.60,.54,W-.03,.62,.58),(L_-.06,.18,.56,.46,.62,.52,.52),(L_,.24,.50,.42,.55,.46,.46)]
    else:Z=[(-L_,.24,W-.10,bel,W-.05,bel+.06,W-.06),(-L_+.08,y0,W-.06,bel,W,bel+.06,W-.03),(L_-.45 if tipo=='fur' else L_-.1,y0,W-.06,bel,W,bel+.06,W-.03),(L_,.24,W-.10,bel-(.12 if tipo=='fur' else 0),W-.06,bel-(.06 if tipo=='fur' else -.06),W-.08)]
    p.loft([sec(*z) for z in Z],c,0,col=lambda i,j:(osc if j in(0,1,7) else c))
    # cabina: cristales con montantes y techo
    if tipo=='uti':A=[(-1.42,.64),(-1.12,.52),(.16,.52),(.74,.62)];y=(.70,H,H,.69)
    elif tipo=='fur':A=[(-L_+.04,W-.03),(-L_+.10,W-.08),(L_-.72,W-.10),(L_-.30,W-.06)];y=(bel+.05,H,H,bel)
    else:A=[(-L_+.03,W-.02),(-L_+.06,W-.05),(L_-.10,W-.05),(L_-.02,W-.02)];y=(bel+.05,H,H,bel+.05)
    def C4(i,t):return A[i][0],A[i][1],y[i]
    b=[];(zb0,wb0,yb0),(zt0,wt0,yt0),(zt1,wt1,yt1),(zb1,wb1,yb1)=[C4(i,0) for i in range(4)]
    g=VID;p.quad([(-wt0,yt0,zt0),(-wt1,yt1,zt1),(wt1,yt1,zt1),(wt0,yt0,zt0)],c if tipo!='bus' else tuple(int(v*.9+20) for v in c),0,1.04)
    lun=g if tipo!='fur' else c
    for z0,w0,y0_,z1,w1,y1,cc in((zb1,wb1,yb1,zt1,wt1,yt1,g),(zb0,wb0,yb0,zt0,wt0,yt0,lun)):
        q=[(-w0,y0_,z0),(w0,y0_,z0),(w1,y1,z1),(-w1,y1,z1)];s_=1 if z0>0 else -1;q=q if s_>0 else[q[1],q[0],q[3],q[2]];p.quad(q,c,0);P=np.array(q);m=P.mean(0);n_=np.cross(P[1]-P[0],P[2]-P[0]);n_/=np.linalg.norm(n_);p.quad((m+(P-m)*np.array((.88,.80,.80)))+n_*.012,cc,MI['liso'] if cc==g else 0)
    for s_ in(1,-1):
        q=[(s_*wb0,yb0,zb0),(s_*wt0,yt0,zt0),(s_*wt1,yt1,zt1),(s_*wb1,yb1,zb1)];q=[(q[0]),(q[3]),(q[2]),(q[1])];q=q[::-1] if s_>0 else q;q=[q[i] for i in(0,1,2,3)];p.quad(q,c,0);n=dict(uti=2,fur=1,bus=6)[tipo]
        for i in range(n):
            a,b_=(i+.06)/n,(i+.94)/n
            if tipo=='fur':a,b_=.74,.96
            f=lambda t,h:((1-h)*np.array((s_*wb0,yb0,zb0+(zb1-zb0)*t))+h*np.array((s_*wt0,yt0,zt0+(zt1-zt0)*t)))+np.array((s_*.012,0,0));q=[f(a,.14),f(b_,.14),f(b_,.86),f(a,.86)];p.quad(q[::-1] if s_>0 else q,g,0)
        for z in((-L_*.63,L_*.62)):rueda(p,s_*(W-.05),z,.27 if tipo=='uti' else .30)
        p.caja(min(s_*.34,s_*.56),.40,L_-.045,max(s_*.34,s_*.56),.54,L_+.02,(238,230,206));p.caja(min(s_*.36,s_*.58),.42,-L_-.02,max(s_*.36,s_*.58),.56,-L_+.04,(168,40,36));p.caja(s_*(W+.02)-.05,bel,zb1-.18,s_*(W+.02)+.05,bel+.12,zb1-.08,osc)
        if puerta and tipo=='uti':[p.caja(s_*W-.006,.24,z,s_*W+.006,.62,z+.018,osc) for z in(-.38,.42)]
    p.caja(-.5,.18,L_-.02,.5,.28,L_+.04,(58,56,64),MI['metal']);p.caja(-.5,.18,-L_-.04,.5,.28,-L_+.02,(58,56,64),MI['metal']);p.caja(-.17,.29,L_,.17,.37,L_+.03,(226,224,216));p.caja(-.17,.29,-L_-.03,.17,.37,-L_,(226,224,216))
    if taxi:p.caja(-.2,H,-.6,.2,H+.13,-.44,(232,226,150),200)
    if tipo=='bus':p.caja(-.55,H-.24,L_-.06,.55,H-.08,L_+.01,(248,200,90),200)
    return p
def patin(e):
    for z in(-10,10):e.grupo();e.cil((0,2.2,z),2.4,2.4,.8,'neg',0,rz(PI/2),.3);e.grupo();e.cil((0,2.2,z),1.,1.,1.,'gri',0,rz(PI/2),.2)
    e.grupo();e.caja((0,3.4,-1.5),(2.6,.8,9),'tur',.4);e.grupo();e.caja((0,4.3,-1.5),(2.,.3,8),'osc',.1);e.grupo();e.cap((0,3,9),(0,21,6.2),1.,.9,'osc');e.grupo();e.cap((-5,21.4,6.),(5,21.4,6.),.8,.8,'osc');e.grupo();e.esf((0,17,7.8),1.3,'luz');e.grupo();e.esf((0,4.4,-11),1.1,'roj')
def vespino(e):
    """ciclomotor de pedales: horquilla de tijera, deposito, sillin largo, portabultos y faro redondo. 24 px = 1 m"""
    for z in(-14.5,14.5):
        e.grupo();e.toro((0,6.4,z),5.3,1.25,'neg',0,rz(PI/2));e.grupo();e.toro((0,6.4,z),4.1,.34,'gri',0,rz(PI/2));e.cil((0,6.4,z),1.3,1.3,1.3,'gri',0,rz(PI/2),.2)
        for a in range(5):e.cap((0,6.4,z),(0,6.4+4.*S(a*1.257),z+4.*C(a*1.257)),.22,.2,'gri')
    e.grupo();e.cap((0,13.2,15.4),(0,11.4,19.4),1.75,1.5,'roj',.6);e.cap((0,13.2,14.6),(0,12.2,10.6),1.75,1.5,'roj',.6)
    e.grupo();e.cap((0,12.8,-14.4),(0,10.4,-20.),1.8,1.4,'roj',.6);e.cap((0,12.8,-14.4),(0,12.,-9.6),1.8,1.6,'roj',.6)
    for s_ in(1,-1):e.grupo();e.cap((s_*1.9,6.4,14.5),(s_*1.7,20.,10.2),.75,.9,'gri');e.grupo();e.cap((s_*2.,6.6,-14.5),(s_*1.9,15.6,-12.),.8,.95,'gri')
    e.grupo();e.cap((0,21.4,9.6),(0,9.8,5.4),2.1,1.9,'roj',.8);e.cap((0,9.8,5.4),(0,8.6,-4.),2.,2.3,'roj',.8);e.cap((0,8.8,-4.),(0,15.,-6.6),2.4,2.3,'roj',.8)
    e.grupo();e.esf((0,13.6,-1.4),(2.7,3.4,4.6),'roj',1.);e.grupo();e.caja((0,13.9,-1.4),(2.82,.7,3.6),'cre',.3)
    e.grupo();e.cil((0,7.,-1.),3.1,3.1,2.9,'gri',0,rz(PI/2),.5);[(e.grupo(),e.cil((0,7.,-1.+z*.0),3.3,3.3,.25,'osc',0,rz(PI/2)@np.eye(3),.1)) for z in(0,)];e.grupo();e.cap((3.,5.,-2.),(3.2,5.,-15.),1.,1.35,'gri');e.grupo();e.cap((-3.4,6.,0),(-3.4,2.6,2.6),.5,.5,'gri');e.cap((-5.,2.4,2.6),(-3.2,2.4,2.6),.7,.7,'neg')
    e.grupo();e.esf((0,18.4,-7.),(3.4,1.5,6.4),'neg',.9);e.grupo();e.cap((0,15.,-6.6),(0,17.6,-6.8),1.1,1.1,'gri')
    e.grupo();[e.cap((x,15.8,-10.),(x,15.8,-19.4),.45,.45,'gri') for x in(-2.4,0,2.4)];e.cap((-2.4,15.8,-19.4),(2.4,15.8,-19.4),.45,.45,'gri');e.grupo();e.cap((0,15.4,-14.),(0,13.2,-14.4),.6,.6,'gri')
    e.grupo();e.cap((0,20.4,9.8),(0,25.6,8.2),1.,.9,'gri');e.grupo();e.cap((-1.,25.8,8.2),(-7.4,27.,5.2),.62,.62,'gri');e.cap((1.,25.8,8.2),(7.4,27.,5.2),.62,.62,'gri');[(e.grupo(),e.cap((s_*6.,26.8,5.8),(s_*8.8,27.2,4.4),1.,1.,'neg')) for s_ in(1,-1)]
    e.grupo();e.cil((0,22.4,12.4),2.5,2.1,1.5,'gri',0,rx(PI/2),.5);e.grupo();e.cil((0,22.4,14.),2.,2.,.35,'luz',0,rx(PI/2),.2);e.grupo();e.caja((0,13.,-20.6),(1.1,.9,.5),'roj',.3);e.grupo();e.caja((0,10.2,-20.8),(2.3,1.5,.25),'bla',.2)
def escala(e): # un tramo de escalera de azotea: 16 px. Amarilla, para que se vea desde lejos que por ahi se sube
    for s_ in(1,-1):e.grupo();e.caja((s_*4.6,8.,3.2),(.62,8.,.5),'ama',.15);e.grupo();e.caja((s_*4.6,8.,1.4),(.4,.5,1.7),'gri',.1)
    for y in(2.,7.33,12.66):e.grupo();e.cap((-4.4,y,3.2),(4.4,y,3.2),.5,.5,'ama')
def escala_t(e): # lo de arriba: dos asas que se doblan sobre el pretil
    for s_ in(1,-1):e.grupo();e.cap((s_*4.6,0,3.2),(s_*4.6,12.,3.2),.6,.6,'ama');e.cap((s_*4.6,12.,3.2),(s_*4.6,14.6,.4),.6,.6,'ama');e.cap((s_*4.6,14.6,.4),(s_*4.6,13.4,-6.),.6,.6,'ama');e.cap((s_*4.6,13.4,-6.),(s_*4.6,0,-7.),.6,.6,'ama')
    for y in(2.,7.3):e.grupo();e.cap((-4.4,y,3.2),(4.4,y,3.2),.5,.5,'ama')
def antena(e): # la antena de la tele, con su raspa de pescado
    e.grupo();e.cil((0,1.2,0),3.4,3.,1.2,'osc',0,None,.3);e.grupo();e.cap((0,1,0),(0,34,0),.75,.6,'gri');e.grupo();e.cap((0,31.,-9),(0,31.,11),.6,.6,'gri')
    for i in range(7):e.grupo();l=7.4-i*.7;e.cap((-l,31.4,-8+i*3.),(l,31.4,-8+i*3.),.42,.42,'bla' if i%2 else 'gri')
    e.grupo();e.caja((0,24.,.9),(1.6,2.2,.9),'roj',.3);e.grupo();e.cap((0,22.,0),(4.6,2.,3.),.3,.3,'neg')
MOTO={1:('2c5cc0','f4f4f8'),2:('2a2a32','d84040'),3:('e88ab0','fff4f0'),4:('d8a828','2c2420'),5:('3c9460','f0e0a8')} # azul, negra, rosa, dorada y verde
def gira_p(p,a):
    R=ry(a).astype(np.float32);p.a=[(P@R.T,N@R.T,C_,T) for P,N,C_,T in p.a];p.h=[(P@R.T,N@R.T,C_,U) for P,N,C_,U in p.h];return p
def una(k):
    global PZ_
    t,n=k;PZ_=Pieza();e=Esc()
    if t=='car':
        m=n[:-1];i=int(m[-1]) if m[-1].isdigit() else 0;col=[(188,66,54),(226,224,218),(72,104,148),(146,150,156),(204,166,72),(70,134,138),(58,58,70)][i] if m.startswith('coche') else[(222,220,212),(196,120,62)][i] if m.startswith('furgo') else(70,106,156);PZ_=coche3(col,'uti' if m.startswith('coche') else 'fur' if m.startswith('furgo') else 'bus',i==1 and m.startswith('coche'));gira_p(PZ_,{'f':0,'l':PI/2,'t':PI}[n[-1]]);return n,PZ_.junta()
    if t=='q':
        global K_;ram={**K_,**RH.get('estatua',{})};f=props.Q[n][0];f(e);PZ_.esc(ram,e);ar=1.22 if n in('ficus','platano','naranjo','jacaranda','pino','pino2','cipres') else 1.
        if ar!=1:PZ_.a=[(P*ar,N,C_,T) for P,N,C_,T in PZ_.a];PZ_.h=[(P*ar,N,C_,U) for P,N,C_,U in PZ_.h]
        return n,PZ_.junta()
    if t=='p':
        k_=dict(K_)
        if n.startswith('vesp') and n[7:]:k_['roj'],k_['cre']=[objetos.ramp(c_,7,1.1) for c_ in MOTO[int(n[7:])]] # las que se ganan
        dict(patin=patin,vespino=vespino,escala=escala,escala_t=escala_t,antena=antena)[n[:7] if n.startswith('vesp') else n](e);PZ_.esc(k_,e);return n,PZ_.junta()
    if t=='f':fiestas3.FI[n](e);PZ_.esc(K_,e,ao=n not in fiestas3.LIBRE);return n,PZ_.junta()
    if t=='o':objetos.OB[n][0](e);PZ_.esc(objetos.K_,e);return 'o_'+n,PZ_.junta()
    objetos.IC[n][0](e);PZ_.esc(objetos.K_,e,ao=False);mu=objetos.IC[n][5] or .85;PZ_.a=[(P*mu,N,C_,T) for P,N,C_,T in PZ_.a];return 'i_'+n,PZ_.junta()
if __name__=='__main__':
    from multiprocessing import Pool
    atlas();N=[('car' if n.startswith(('coche','furgo','bus')) else 'q',n) for n in props.Q]+[('o',n) for n in objetos.OB]+[('i',n) for n in objetos.IC]+[('p','patin'),('p','vespino'),('p','escala'),('p','escala_t'),('p','antena')]+[('p','vespino%d'%i) for i in MOTO]+[('f',n) for n in fiestas3.FI]
    with Pool(4) as p:R_=p.map(una,N,4)
    J={};bl=b'';tt=[]
    for n,(a,b) in R_:
        q=[len(bl)]
        for s_ in(a,b):
            if s_ is None:q+=[0,0];continue
            q+=[len(s_[0]),len(s_[-1])*3];bl+=b''.join(x.astype(t).tobytes() for x,t in zip(s_,('<f4','<f4','<f4','<i4') if s_ is a else('<f4','<f4','<f4','<f4','<i4')))
        P=np.concatenate([x[0] for x in(a,b) if x is not None]);q+=[round(float(v),3) for v in(*P.min(0),*P.max(0))];J[n]=q;tt.append((sum(len(x[-1]) for x in(a,b) if x is not None),n))
    z=zlib.compress(bl,9);j=json.dumps(J,separators=(',',':')).encode();open(A_+'/../game/m3/piezas.dat','wb').write(struct.pack('<III',len(j),len(z),len(bl))+j+z);tt.sort(reverse=True);print(len(J),'piezas',len(z)//1024,'KB; las mas pesadas',tt[:30],'total',sum(t for t,_ in tt))
