"""Version 3: las mismas figuras, ahora en 3D. Cada volumen pasa a malla y sus movimientos a una textura (3 puntos por volumen y cuadro).
   python malla.py gente|bichos|jefes|animales|cosas|todo [nombres]     -> game/m3/*.dat"""
import sys,os,json,struct,zlib,numpy as np
from multiprocessing import Pool
import figuras;figuras.RE=1
from figuras import *
import fauna,jefes2
from fauna import RA,RH,SEQ,ESC,escala
from fichas import F
from poses import anima,anima_gente,paso
A_=os.path.dirname(os.path.abspath(__file__));SAL=A_+'/../game/m3/'
LUZ={'luz','glo','fue','llm','glo2','vl','mag','glm','fan','esl','lev','qui','luz2'}
TONO=.60
# ------------------------------------------------------------- mallas unidad (y arriba)
_c={}
def esfera(nu,nv):
    k=('e',nu,nv)
    if k not in _c:
        P=[(0,1,0)];T=[]
        for j in range(1,nv):
            a=np.pi*j/nv
            for i in range(nu):b=2*np.pi*(i+.5*(j%2))/nu;P.append((np.sin(a)*np.cos(b),np.cos(a),np.sin(a)*np.sin(b)))
        P.append((0,-1,0));u=len(P)-1;q=lambda j,i:1+(j-1)*nu+i%nu
        for i in range(nu):T.append((0,q(1,i+1),q(1,i)));T.append((u,q(nv-1,i),q(nv-1,i+1)))
        for j in range(1,nv-1):
            for i in range(nu):
                a,b,c,d=q(j,i),q(j,i+1),q(j+1,i),q(j+1,i+1)
                T+=[(a,b,c),(b,d,c)] if j%2 else [(a,d,c),(a,b,d)]
        P=np.array(P,np.float32);T=np.array(T,np.int32);_c[k]=(P,P.copy(),hacia(P,P,T))
    return _c[k]
def hacia(P,N,T): # orienta los triangulos hacia fuera (Godot: frente = horario)
    n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);m=N[T].sum(1);f=(n*m).sum(1)>0;T=T.copy();T[f]=T[f][:,::-1];return T
def capsula(nu,nv): # mitad de arriba uv 2 (extremo b), mitad de abajo uv 1 (extremo a)
    k=('c',nu,nv)
    if k not in _c:
        h=max(1,nv//2);P=[(0,1,0)];E=[2]
        for s,e in((1,2),(-1,1)):
            for j in(range(1,h+1) if s>0 else range(h,0,-1)):
                a=np.pi/2*j/h
                for i in range(nu):b=2*np.pi*i/nu;P.append((np.sin(a)*np.cos(b),s*np.cos(a),np.sin(a)*np.sin(b)));E.append(e)
        P.append((0,-1,0));E.append(1);P=np.array(P,np.float32);R_=2*h;q=lambda j,i:1+j*nu+i%nu;T=[]
        for i in range(nu):T.append((0,q(0,i+1),q(0,i)));T.append((len(P)-1,q(R_-1,i),q(R_-1,i+1)))
        for j in range(R_-1):
            for i in range(nu):a,b,c,d=q(j,i),q(j,i+1),q(j+1,i),q(j+1,i+1);T+=[(a,b,c),(b,d,c)]
        T=np.array(T,np.int32);X=P+np.array([(0,1. if e==2 else -1.,0) for e in E]);_c[k]=(P,np.array(E,np.float32),hacia(X,P,T))
    return _c[k]
def cubo(ch=(0,0,0)): # caja con cantos matados (ch: fraccion por eje)
    k=('b',)+tuple(round(c,2) for c in ch)
    if k not in _c:
        P=[];N=[];T=[]
        if max(ch)<.03:
            for ax in range(3):
                for s in(1,-1):
                    o=len(P)
                    for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):p=[0,0,0];p[ax]=s;p[(ax+1)%3]=a;p[(ax+2)%3]=b;n=[0,0,0];n[ax]=s;P.append(p);N.append(n)
                    T+=[(o,o+1,o+2),(o,o+2,o+3)]
        else:
            id_={}
            for sx in(1,-1):
                for sy in(1,-1):
                    for sz in(1,-1):
                        for ax in range(3):
                            p=[sx*(1-ch[0]),sy*(1-ch[1]),sz*(1-ch[2])];p[ax]=(sx,sy,sz)[ax];n=[0,0,0];n[ax]=(sx,sy,sz)[ax];id_[sx,sy,sz,ax]=len(P);P.append(p);N.append(n)
            g=lambda s,ax:id_[(*s,ax)]
            for ax in range(3):
                for s in(1,-1):
                    q=[]
                    for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):v=[0,0,0];v[ax]=s;v[(ax+1)%3]=a;v[(ax+2)%3]=b;q.append(g(v,ax))
                    T+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
                for a in(1,-1):
                    for b in(1,-1):
                        u,w=(ax+1)%3,(ax+2)%3;v=[0,0,0];v[u]=a;v[w]=b;v1=list(v);v1[ax]=1;v2=list(v);v2[ax]=-1;T+=[(g(v1,u),g(v1,w),g(v2,w)),(g(v1,u),g(v2,w),g(v2,u))]
            for sx in(1,-1):
                for sy in(1,-1):
                    for sz in(1,-1):T.append((id_[sx,sy,sz,0],id_[sx,sy,sz,1],id_[sx,sy,sz,2]))
        P=np.array(P,np.float32);N=np.array(N,np.float32);T=np.array(T,np.int32);_c[k]=(P,N,hacia(P,N,T))
    return _c[k]
def cilindro(nu,a,b): # radio a abajo, b arriba, alto -1..1
    k=('y',nu,round(a,3),round(b,3))
    if k not in _c:
        P=[];N=[];T=[]
        for i in range(nu):
            t=2*np.pi*i/nu;c,s=np.cos(t),np.sin(t);P+=[(a*c,-1,a*s),(b*c,1,b*s)];N+=[(c,(a-b)*.5,s)]*2
        for i in range(nu):j=(i+1)%nu;T+=[(2*i,2*i+1,2*j),(2*j,2*i+1,2*j+1)]
        for r_,y in((a,-1),(b,1)):
            if r_<.04:continue
            o=len(P)
            for i in range(nu):t=2*np.pi*i/nu;P.append((r_*np.cos(t),y,r_*np.sin(t)));N.append((0,y,0))
            T+=[(o,o+i,o+i+1) for i in range(1,nu-1)]
        P=np.array(P,np.float32);N=np.array(N,np.float32);N/=np.linalg.norm(N,axis=1)[:,None];T=np.array(T,np.int32);_c[k]=(P,N,hacia(P,N,T))
    return _c[k]
def rosco(nu,nv,q): # toro de radio 1 y grosor q
    k=('t',nu,nv,round(q,3))
    if k not in _c:
        P=[];N=[];T=[]
        for i in range(nu):
            a=2*np.pi*i/nu
            for j in range(nv):b=2*np.pi*j/nv;n=(np.cos(b)*np.cos(a),np.sin(b),np.cos(b)*np.sin(a));N.append(n);P.append((np.cos(a)+q*n[0],q*n[1],np.sin(a)+q*n[2]))
        for i in range(nu):
            for j in range(nv):a,b,c,d=i*nv+j,((i+1)%nu)*nv+j,i*nv+(j+1)%nv,((i+1)%nu)*nv+(j+1)%nv;T+=[(a,b,c),(b,d,c)]
        P=np.array(P,np.float32);N=np.array(N,np.float32);_c[k]=(P,N,hacia(P,N,np.array(T,np.int32)))
    return _c[k]
FINO=False # los cinco llevan el doble de caras que los demas
def lod(r):
    if FINO:return(8,6) if r<1.15 else(12,8) if r<2.6 else(16,11) if r<7 else(20,14)
    return(6,4) if r<1.15 else(8,5) if r<2.6 else(10,7) if r<7 else(14,9)
def unidad(l): # malla de un volumen: vertices, normales, extremo (0 afin, 1 y 2 capsula), triangulos
    t=int(l[0]);p=l[16:20]
    if t==0:u,v=lod(max(p[:3]));P,N,T=esfera(u,v);return P,N,np.zeros(len(P),np.float32),T
    if t==1:
        u,v=lod(max(p[0],p[1]));P,E,T=capsula(u,2 if max(p[0],p[1])<1.15 else 4);return P,P,E,T
    if t==2:r_=max(.0,p[3]);P,N,T=cubo(tuple(min(.45,r_/max(.01,h)) if r_>.34 and h>.8 else 0. for h in p[:3]) if min(p[:3])>.9 and r_>.34 else(0,0,0));return P,N,np.zeros(len(P),np.float32),T
    if t==3:m=max(p[0],p[1],.01);P,N,T=cilindro(max(6,lod(m)[0]+(2 if m>3 else 0)),p[0]/m,p[1]/m);return P,N,np.zeros(len(P),np.float32),T
    P,N,T=rosco(max(8,lod(p[0])[0]+2),5 if p[1]>.6 else 4,min(.9,p[1]/max(.01,p[0])));return P,N,np.zeros(len(P),np.float32),T
def huesos(l): # 3 puntos de 4: filas de la matriz afin, o capsula (a,r1)(b,r2)
    t=int(l[0]);p=l[16:20]
    if t==1:return np.array([[*l[20:23],p[0]],[*l[23:26],p[1]],[0,0,0,1]],np.float32)
    M=np.linalg.inv(np.array(l[7:16],float).reshape(3,3));r_=p[3] if t==3 else 0
    e=(p[0],p[1],p[2]) if t in(0,2) else ((m:=max(p[0],p[1])+r_),p[2]+r_,m) if t==3 else(p[0],)*3
    M=M@np.diag([max(1e-3,x) for x in e]);return np.array([[*M[i],l[4+i]] for i in range(3)],np.float32)
def color(ram,m):
    r_=ram.get(m);r_=ram.get('piel',ram.get('pie')) if r_ is None else r_
    return r_[min(len(r_)-1,int(len(r_)*(TONO if m not in LUZ else .75)))]
def arma_malla(CU,ram,esc=1.,filtro=None,an=None):
    """CU: lista de cuadros, cada uno lista de filas con el material ya por nombre [(nombre,fila,parte)]. Devuelve malla y huesos.
    an: (caderas, cuellos) de cada cuadro: anade una ranura con ellos y reparte cada vertice entre piernas, tronco y cabeza"""
    sl={};FR=[];PT={}
    for L in CU:
        n={};f={}
        for x in L:
            m,l=x[0],x[1]
            if filtro and not filtro(m):continue
            k=(int(l[0]),m);i=n.get(k,0);n[k]=i+1;k=(*k,i);f[k]=l
            if k not in sl:sl[k]=len(sl);PT[k]=x[2] if len(x)>2 else 2
        FR.append(f)
    K=list(sl);B=np.zeros((len(CU),(len(K)+(1 if an else 0))*3,4),np.float32);ej={}
    for k in K:
        c=[f[k] for f in FR if k in f];ej[k]=max(c,key=lambda l:max(l[16:19]))
    for i,f in enumerate(FR):
        for k,j in sl.items():
            if k in f:B[i,j*3:j*3+3]=huesos(f[k])*1.
            else: # no esta en este cuadro: se encoge donde estaba
                g=next((FR[(i-d)%len(FR)][k] for d in range(1,len(FR)) if k in FR[(i-d)%len(FR)]),ej[k]);h=huesos(g).copy()
                if k[0]==1:h[0,3]=h[1,3]=0;h[1,:3]=h[0,:3]+(0,.01,0)
                else:h[:,:3]*=.001
                B[i,j*3:j*3+3]=h
        if an:B[i,-3,:3]=an[0][i];B[i,-2,:3]=an[1][i]
    V_=[];N_=[];U_=[];C_=[];T_=[];o=0
    for k,j in sl.items():
        P,N,E,T=unidad(ej[k]);c=color(ram,k[1]);pe=np.zeros(len(P),np.float32)
        if an: # peso del tronco: 0..0.45; la cabeza entera: 0.95
            pt=PT[k]
            if pt==2:pe[:]=.45
            elif pt==3:pe[:]=.95
            elif pt==1:
                b=B[0,j*3:j*3+3];y=(np.where(E>1.5,b[1,1],b[0,1])+P[:,1]*b[0,3]) if k[0]==1 else P@b[1,:3]+b[1,3];u=np.clip((y-an[0][0][1]+1.)/6.5,0,1);pe=(.45*u*u*(3-2*u)).astype(np.float32)
        if an: # rasgos que el juego mueve: boca .1, dientes .2, ojos .3, cejas +.1
            if k[1]=='boc' and k[0]==0:E=E+.1
            elif k[1]=='bri' and k[0]==0:E=E+(.2 if k[2]==max(q[2] for q in sl if q[:2]==(0,'bri')) else .3)
            elif k[1] in('bla_','ojo') and k[0]==0:E=E+.3
            elif k[1]=='cej':E=E+.1
        V_.append(P);N_.append(N);U_.append(np.stack([j+pe,E],1));C_.append(np.tile(np.array([*c,0 if k[1] in LUZ else 255],np.uint8),(len(P),1)));T_.append(T+o);o+=len(P)
    return dict(v=np.concatenate(V_),n=np.concatenate(N_),u=np.concatenate(U_).astype(np.float32),c=np.concatenate(C_),t=np.concatenate(T_),b=B,rz=len(K) if an else -1)
def guarda(n,m,ex=None):
    """cabecera: nv, nt, ranuras, cuadros, largo del json"""
    B=m['b'].astype(np.float16);j=json.dumps(ex or {}).encode();r_=b''.join((m['v'].astype('<f4').tobytes(),m['n'].astype('<f4').tobytes(),m['u'].astype('<f4').tobytes(),m['c'].astype('<f4').tobytes(),m['t'].astype('<i4').tobytes(),B.tobytes()))
    z=zlib.compress(r_,9);os.makedirs(SAL,exist_ok=True);open(SAL+n+'.dat','wb').write(struct.pack('<6I',len(m['v']),len(m['t'])*3,B.shape[1]//3,B.shape[0],len(j),len(r_))+j+z);return len(m['v']),len(m['t']),B.shape,len(z)
def filas(e):
    pt=getattr(e,'pt',None)
    if not pt:return[(e.M[int(l[1])-1],[float(x) for x in l]) for l in e.L if l[1]]
    o=[];c=[*pt];p=0
    for i,l in enumerate(e.L):
        while c and c[0][0]<=i:p=c.pop(0)[1]
        if l[1]:o.append((e.M[int(l[1])-1],[float(x) for x in l],p))
    return o
def ancl(e,n):return[c for k,c in e.an if k==n][0]
# ------------------------------------------------------------- quien es quien
HE=('fran','jose','joserra','nacho','joaquin')
RAMX=dict(bla_=R('d8d4dc f4f2f4 ffffff'),**ARM)
def gente(n):
    global FINO
    b_=n.split('_')[0];s=F[n];h=n in HE;v=b_ in HE;FINO=v;A=anima(b_) if v else anima_gente(n);ram={**s['ram'],**RAMX};arm=set(ARM)-{'esm','esr'};Q_=[];AN={}
    for k,v in A.items():AN[k]=[len(Q_),len(v)];Q_+=v
    L=[persona(s,{a:b for a,b in q.items() if a!='arma' or b[1]==0}) for q in Q_];an=([ancl(e,'cadera') for e in L],[ancl(e,'cuello') for e in L]);CU=[filas(e) for e in L];m=arma_malla(CU,ram,an=an);ex=dict(an=AN,rz=m['rz'],paso=paso(b_));r_=guarda('p_'+n,m,ex);FINO=False
    if h:
        for l in range(1,7):
            for pre in('w','e'):
                CW=[]
                for q in Q_:
                    q=dict(q);a=q.pop('arma',None)
                    if pre=='w':
                        d=a[0] if a else q.get('arma_d',(-.25,-.4,.88))
                        if l>=5 and not(a and a[1]==0):d=(.62,-.30,.72);q.pop('agarre',None)
                        q['arma']=(d,l,n)
                    else:
                        q.pop('agarre',None);q['espalda']=(l,n)
                    e=persona(s,q);a0=q_arma(e);CW.append([(e.M[int(x[1])-1],[float(y) for y in x],2) for x in a0])
                m=arma_malla(CW,ram,an=an);guarda(f'{pre}_{n}{l}',m,dict(rz=m['rz']))
    return n,r_
def q_arma(e):return[x for x in e.L[e.ar0:e.ar1] if x[1]]
HUM={};_h0=fauna.hum
def hum_(e2,s,q):n0=len(e2.L);p=_h0(e2,s,q);HUM['x']=(n0,len(e2.L),[c for n,c in p.an if n=='cab'][0]);return p
fauna.hum=hum_;jefes2.hum=hum_
def cabeza(FR): # lo que un monstruo con cuerpo de persona lleva en la cabeza, a la medida de la cabeza nueva
    if FR[0][1] is None:return[f for f,_ in FR]
    si=set()
    def claves(f,h):
        n={};o=[]
        for i,(m,l,*_) in enumerate(f):k=(int(l[0]),m);j=n.get(k,0);n[k]=j+1;o.append(((*k,j),i>=h[1]))
        return o
    f,h=FR[0];cb=h[2]
    for (k,ex),(m,l,*_) in zip(claves(f,h),f):
        c=np.array(l[4:7]) if l[0]!=1 else(np.array(l[20:23])+np.array(l[23:26]))/2
        if ex and np.linalg.norm(c-cb)<12 and c[1]>cb[1]-4.5:si.add(k)
    for f,h in FR:
        cb=h[2]
        for (k,ex),(m,l,*_) in zip(claves(f,h),f):
            if k in si:
                z=.60
                for i in range(3):
                    for o in((4,) if l[0]!=1 else(20,23)):l[o+i]=cb[i]+(l[o+i]-cb[i])*z
                for o in((16,17) if l[0] in(1,4) else(16,17,18,19)):l[o]*=z
    return[f for f,_ in FR]
def serie(G,S_,n):
    FR=[]
    for a,t in S_:HUM['x']=None;e=Esc();G[n](e,a,t);FR.append((filas(e),HUM['x']))
    return cabeza(FR)
def mide(CU): # alto
    return max(max(l[5]+max(l[16:19]) if l[0]!=1 else max(l[21],l[24])+l[16] for _,l,*_z in f) for f in CU)
def bicho(n):CU=serie(fauna.B,SEQ,n);return n,guarda('b_'+n,arma_malla(CU,fauna.ram_de(n)),dict(esc=ESC.get(n,1.)*.92,alto=mide(CU)))
def jefe(n):CU=serie(jefes2.J,jefes2.SEQJ,n);return n,guarda('j_'+n,arma_malla(CU,{**fauna.RA,**RH.get(n,{})}),dict(esc=jefes2.ESJ[n],alto=mide(CU)))
def animal(n):
    import animales as A;F=next(f for m,f,_ in A.ES if m==n);CU=[];r=None
    for f in F:
        if n=='paloma':e,r=A.paloma(f)
        elif n=='gaviota':e,r=A.gaviota(f)
        elif n[:4]=='gato':e,r=A.cuadru(f,A.GAT[int(n[4])],10,9.5,2.5,3.1,'pun',9,.5)
        else:e,r=A.cuadru(f,A.PER[int(n[5])],14,13,3.5,3.9,'cai',8,2.6)
        CU.append(filas(e))
    return n,guarda('v_'+n,arma_malla(CU,{**RA,**r}),dict(esc=1.,alto=mide(CU)))
if __name__=='__main__':
    q=sys.argv[1] if len(sys.argv)>1 else 'todo';N=sys.argv[2].split(',') if len(sys.argv)>2 else None
    T=[]
    if q in('gente','todo'):T+=[(gente,n) for n in N or F]
    if q in('bichos','todo'):T+=[(bicho,n) for n in N or fauna.B]
    if q in('jefes','todo'):T+=[(jefe,n) for n in N or jefes2.J]
    if q in('animales','todo'):T+=[(animal,n) for n in N or('paloma','gato0','gato1','gato2','perro0','perro1','gaviota')]
    with Pool(4) as p:
        for r_ in [p.apply_async(f,(n,)) for f,n in T]:print(*r_.get())
