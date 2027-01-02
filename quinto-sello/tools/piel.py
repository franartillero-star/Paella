"""Version 7: figuras de una sola piel. Los volumenes se funden de verdad (campo de distancias), se saca la superficie, se le ponen
   pliegues, mechones y arrugas, y cada vertice sigue a dos huesos. Sombra de contacto y cantos gastados van en el color."""
import ctypes,os,json,struct,zlib,subprocess,numpy as np
from skimage.measure import marching_cubes
import fast_simplification as FS
_A=os.path.dirname(os.path.abspath(__file__));_SO='/tmp/piel_qs.so';SAL=_A+'/../game/m3/'
if not os.path.exists(_SO) or os.path.getmtime(_SO)<os.path.getmtime(_A+'/piel.c'):subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',_SO,_A+'/piel.c','-lm'],check=True)
_L=ctypes.CDLL(_SO);_p=lambda a:a.ctypes.data_as(ctypes.c_void_p)
def campo(L,X,ids=False):
    L=np.ascontiguousarray(L,np.float32);X=np.ascontiguousarray(X,np.float32);D=np.empty(len(X),np.float32);I=np.empty(len(X),np.int32);_L.campo(_p(L),len(L),_p(X),len(X),_p(D),_p(I));return(D,I) if ids else D
def todas(L,X):
    L=np.ascontiguousarray(L,np.float32);X=np.ascontiguousarray(X,np.float32);D=np.empty((len(X),len(L)),np.float32);_L.todas(_p(L),len(L),_p(X),len(X),_p(D));return D
def ruido(X,o=3):X=np.ascontiguousarray(X,np.float32);D=np.empty(len(X),np.float32);_L.ruido(_p(X),len(X),_p(D),o);return D
# materiales: como se pinta cada uno en el juego
MAT=dict(piel=1,nar=1,ore=1,parp=1,lab=1,pie=1,pel=2,bar=2,cej=2,pes=2,cam=3,man=3,abr=3,cta=3,pau=3,cap=3,fal=3,**{'del':3},tir=3,cor=3,cha=5,pan=4,zap=5,cin=5,gua=5,sue=5,heb=6,mon=6,len=7,ojo=8,iri=8,pup=8,bri=8,blo=8,bod=1,bla_=8,gor=3,vis=5)
TELA={3,4}
MAT.update(met=6,dor=6,brz=6,bl=8,pu=8,bl_=8,vl2=8,hu=12,una=12,cri=7,rs=1,boq=13,ma=15,mc=15,tro=15,pi=11,pi2=11,lad=11,te=11,hoj1=14,hoj2=14,ve=14,vo=14,az=13,agu=13,ang=13,ang2=13,mo=13,mg=13,mg2=13,per=10,tor=10,fan=3,nar=12,ro=12,am=12,tu=12,hoj=6,fil=6,gar=6,esm=6,oro=6,esr=12,mad=15,emp=5,fle=2,jam=13)
def mat_de(m,LUZ=()):
    if m in LUZ:return 9
    return MAT.get(m[2:] if m[:2]=='h_' else m,0)
# ---------------------------------------------------------------- relieve propio de cada material
def relieve(X,mt,L,I,D0=None,esc=1.):
    """cuanto sale (+) o se hunde (-) la superficie en cada punto"""
    o=np.zeros(len(X),np.float32)
    for c in np.unique(mt):
        q=mt==c;Y=X[q]/esc
        if c in(3,4,5,20): # tela: arrugas grandes que caen y otras finas; el cuero, menos
            n1=ruido(Y*np.array([.42,.20,.42])+7.,2);n2=ruido(Y*np.array([.95,.55,.95])+31.,2);r1=1-abs(2*n1-1);r2=1-abs(2*n2-1)
            k=(.34,.30,.07,.0)[(3,4,5,20).index(c)];o[q]=k*((r1**3-.25)*.62+(r2**3-.22)*.42)*esc
        elif c==10:n=ruido(Y*np.array([1.5,.55,1.5]),3);o[q]=(.42*(np.abs(2*n-1)**.7)-.18)*esc # pelaje
        elif c==11:n=ruido(Y*.55+5,3);n2=ruido(Y*.9+40,2);o[q]=(.34*(n-.5)-.22*np.exp(-((n2-.5)/.035)**2))*esc # piedra con grietas
        elif c==15:n=ruido(Y*np.array([1.1,.16,1.1]),3);o[q]=.30*(np.abs(2*n-1)-.3)*esc # corteza y madera
        elif c in(13,14):o[q]=.14*(ruido(Y*.5,2)-.5)*esc
        elif c==2: # pelo: surcos a lo largo del mechon
            W=L[I[q]];cp=W[:,0]==1;a=W[:,20:23];b=W[:,23:26];u=b-a;u=u/(np.linalg.norm(u,axis=1)[:,None]+1e-6);u[~cp]=(0,1,0);ce=np.where(cp[:,None],a,W[:,4:7]);v=X[q]-ce;v=v-u*(v*u).sum(1)[:,None];e1=np.cross(u,np.array([.3,.2,1.]));e1/=np.linalg.norm(e1,axis=1)[:,None]+1e-6;e2=np.cross(u,e1)
            an=np.arctan2((v*e1).sum(1),(v*e2).sum(1));n=ruido(Y*np.array([.5,.12,.5]),2);g=np.sin(an*np.where(cp,5,26)+n*9.);o[q]=.055*g*esc+.05*(n-.5)*esc
    return o
def arruga_junta(X,L,T,esc=1.): # las mangas y perneras se arrugan donde doblan
    if len(L)<2:return np.zeros(len(X),np.float32)
    D=np.sort(todas(L,X),1);j=np.exp(-np.maximum(0,D[:,1]-D[:,0])*1.6/esc);return j*np.sin(X[:,1]*4.2/esc+ruido(X*.6/esc,2)*7)*.10*esc
# ---------------------------------------------------------------- superficie de un grupo
class Gr:
    """un trozo de piel: filas (26), material de cada fila, hueso de cada fila; fx: funcion extra sobre la distancia"""
    def __init__(s,L,M,B,h=.2,tris=900,rel=True,plano=0,fx=None,tag='',bl=1.6,nj=True):s.L=np.array(L,np.float32);s.M=M;s.B=B;s.h=h;s.tris=tris;s.rel=rel;s.fx=fx;s.tag=tag;s.bl=bl;s.nj=nj
def dist(g,X,mats,esc,fino=True):
    d,i=campo(g.L,X,True);k=g.L[:,3]>=0
    if g.fx is not None:d=g.fx(X,d,i)
    if fino and g.rel:
        c=abs(d)<1.2*esc
        if c.any():
            mt=mats[i[c]];d=d.copy();d[c]-=relieve(X[c],mt,g.L,i[c],esc=esc)
            if g.nj and np.isin(mt,(3,4)).any():
                P=g.L[(g.L[:,0]==1)&k]
                if len(P)>1:d[c]-=arruga_junta(X[c],P,None,esc)*np.isin(mt,(3,4))
    return d,i
def superficie(g,mats,esc=1.):
    L=g.L[g.L[:,3]>=0];cp=L[:,0]==1;r=np.where(cp,np.maximum(L[:,16],L[:,17]),np.maximum(np.maximum(L[:,16],L[:,17]),np.maximum(L[:,18],0)))
    r=np.where(L[:,0]==2,np.sqrt((L[:,16:19]**2).sum(1)),r);r=np.where(L[:,0]==3,np.sqrt(np.maximum(L[:,16],L[:,17])**2+L[:,18]**2)+L[:,19],r);r=np.where(L[:,0]==4,L[:,16]+L[:,17],r)
    A=np.where(cp[:,None],L[:,20:23],L[:,4:7]);B=np.where(cp[:,None],L[:,23:26],L[:,4:7]);m=.5*esc+g.h*2;lo=(np.minimum(A,B)-r[:,None]).min(0)-m;hi=(np.maximum(A,B)+r[:,None]).max(0)+m;h=g.h
    n=np.ceil((hi-lo)/h).astype(int)+1
    while np.prod(n.astype(float))>5.5e6:h*=1.15;n=np.ceil((hi-lo)/h).astype(int)+1
    ax=[lo[i]+h*np.arange(n[i],dtype=np.float32) for i in range(3)];X=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3).astype(np.float32);d,_=dist(g,X,mats,esc);V=d.reshape(n)
    if V.min()>=0 or V.max()<=0:return None
    P,T,_,_=marching_cubes(V,0.,spacing=(h,h,h));P=P.astype(np.float32)+lo.astype(np.float32);return P,T.astype(np.int32)
def normales(g,P,mats,esc,e=.05):
    N=np.zeros_like(P)
    for k in range(3):a=P.copy();a[:,k]+=e*esc;b=P.copy();b[:,k]-=e*esc;N[:,k]=dist(g,a,mats,esc)[0]-dist(g,b,mats,esc)[0]
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-9)
def compacta(P,T,*A):
    u,i=np.unique(T,return_inverse=True);return(P[u],i.reshape(T.shape).astype(np.int32),*[a[u] for a in A])
def sin_motas(P,T,m=60): # fuera los pegotes sueltos de cuatro caras
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    n=len(P);e=np.concatenate([T[:,:2],T[:,1:]]);k,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),False);c=np.bincount(l[T[:,0]],minlength=k);q=c[l[T[:,0]]]>=min(m,c.max()*.5);return compacta(P,T[q])
def orienta(P,N,T): # Godot: de frente, horario
    n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);f=(n*N[T].sum(1)).sum(1)>0;T=T.copy();T[f]=T[f][:,::-1];return T
def reduce_(P,T,n):
    P=P.astype(np.float32);T=T.astype(np.int32)
    for ag in(4,7,9,10):
        if len(T)<=n*1.08:break
        P,T=FS.simplify(P,T,target_reduction=float(np.clip(1-n/len(T),0,.995)),agg=ag);P=P.astype(np.float32);T=T.astype(np.int32)
    return P,T
# ---------------------------------------------------------------- todo junto
def sombra(P,N,GG,mats,esc): # cuanto se tapa cada punto con lo que tiene cerca
    o=np.zeros(len(P),np.float32)
    for k,(h,w) in enumerate(((.5,.30),(1.1,.28),(2.2,.24),(4.,.20))):
        Q=P+N*h*esc;d=np.full(len(P),1e9,np.float32)
        for g in GG:d=np.minimum(d,campo(g.L,Q))
        o+=w*np.clip(1-d/(h*esc),0,1.4)
    return np.clip(1-o*.92,.18,1.)
def canto(P,N,g,esc):t=.55*esc;return np.clip(1+campo(g.L,P-N*t)/t,0,1)
lin=lambda c:(np.asarray(c,float)/255.)**2.2
cod=lambda c:np.clip(c,0,1)**(1/2.2)*255.
def piel(GG,colores,mats_n,esc=1.,f=1.,tapa=True,LUZ=(),pecas=None,muestra=None):
    """GG: trozos. colores: material -> rampa. f: cuanto detalle (caras). Devuelve vertices, normales, color, hueso a, hueso b, peso b, material, hebra, trozo"""
    O=[]
    for gi,g in enumerate(GG):
        mats=np.array([mat_de(m,LUZ) for m in g.M]);s=superficie(g,mats,esc)
        if s is None:continue
        P,T=sin_motas(*s);n0=max(40,int(g.tris*f))
        if tapa: # lo que queda bien metido dentro de otro trozo no se vera nunca
            d=np.full(len(P),1e9,np.float32)
            for o in GG:
                if o is not g and o.tag!='hueco':d=np.minimum(d,campo(o.L,P))
            q=(d[T]>-.42*esc).any(1)
            if q.sum()<20:continue
            n0=max(30,int(n0*(.35+.65*q.mean())));T=T[q];P,T=compacta(P,T)
        P,T=reduce_(P,T,n0);d,i=dist(g,P,mats,esc);N=normales(g,P,mats,esc)
        for _ in range(2):P=P-N*np.clip(dist(g,P,mats,esc)[0],-.25*esc,.25*esc)[:,None]*.9 # de vuelta a la superficie buena
        d,i=dist(g,P,mats,esc);N=normales(g,P,mats,esc);T=orienta(P,N,T)
        mt=mats[i];ao=sombra(P,N,GG,mats,esc);ca=canto(P,N,g,esc);C=np.zeros((len(P),3));
        for k in set(g.M):
            q=np.array([m==k for m in g.M])[i]
            if not q.any():continue
            r=colores(k);b=lin(r[min(len(r)-1,int(len(r)*.60))]);hi=lin(r[min(len(r)-1,int(len(r)*.86))]);lo=lin(r[min(len(r)-1,int(len(r)*.28))]);a=ao[q][:,None];u=np.clip(ca[q]*1.15-.25,0,1)[:,None];c=mat_de(k,LUZ)
            n=ruido(P[q]*.35/esc+3,3)[:,None]-.5
            if c==9:x=np.tile(lin(r[min(len(r)-1,int(len(r)*.75))]),(q.sum(),1))
            else:
                x=b+(hi-b)*u*(.55 if c!=1 else .22)+(lo-b)*np.clip((.62-a)*1.5,0,.75);x=x*(1+n*(.34 if c in(3,4,5) else .14))
                x=x*(.46+.54*a) if c!=1 else x*np.concatenate([.60+.40*a,.48+.52*a,.44+.56*a],1)
            C[q]=x
        if pecas is not None:C=pecas(g,P,N,C,i)
        # huesos
        W=todas(g.L,P);W[:,g.L[:,3]<0]=1e9;w=np.exp(-np.clip((W-W.min(1)[:,None])*g.bl/esc,0,60));nb=sorted(set(g.B));S=np.stack([w[:,[x==b for x in g.B]].max(1) for b in nb],1);ix=np.argsort(-S,1);a=ix[:,0];b=ix[:,1] if len(nb)>1 else a;r_=np.arange(len(P));wa=S[r_,a];wb=S[r_,b] if len(nb)>1 else np.zeros(len(P))
        nb=np.array(nb,object);O.append(dict(v=P,n=N,t=T,c=C,a=nb[a],b=nb[b],w=wb/(wa+wb+1e-9),m=mt,tag=g.tag,gi=gi,i=i,ao=ao))
    return O
def junta(O,hu):
    """hu: nombre de hueso -> ranura"""
    V,N,C,U,K,D,E,T=[],[],[],[],[],[],[],[];o=0
    for p in O:
        n=len(p['v']);V.append(p['v']);N.append(p['n']);a=np.array([hu[x] for x in p['a']]);b=np.array([hu[x] for x in p['b']]);pe=p.get('pe',np.zeros(n))
        U.append(np.stack([a+pe,np.zeros(n)],1));c=np.zeros((n,4),np.uint8);c[:,:3]=np.round(np.clip(cod(p['c']),0,255));c[:,3]=p['m'];C.append(c)
        k=np.zeros((n,4),np.uint8);k[:,0]=b;k[:,1]=np.round(np.clip(p['w'],0,.5)*255*2*.5);k[:,2]=np.round(np.clip(p.get('suel',np.zeros(n)),0,1)*255);k[:,3]=p.get('ch',0);K.append(k);D.append(p.get('d1',np.zeros((n,3))));E.append(np.concatenate([p.get('d2',np.zeros((n,3))),np.reshape(p.get('alz',np.zeros(n)),(n,1))],1));T.append(p['t']+o);o+=n
    return dict(v=np.concatenate(V),n=np.concatenate(N),u=np.concatenate(U).astype(np.float32),c=np.concatenate(C),k=np.concatenate(K),d=np.concatenate(D),e=np.concatenate(E),t=np.concatenate(T))
def junto(m): # color en 24 bits; material, hueso b, peso y gesto en otros 22; lo suelto que va. El motor solo lee bien decimales de 4 bytes
    c,k=m['c'].astype(np.int64),m['k'].astype(np.int64);return np.stack([c[:,0]*65536+c[:,1]*256+c[:,2],c[:,3]+16*k[:,0]+4096*(k[:,1]//2)+524288*k[:,3],k[:,2]/255.],1).astype('<f4')
def guarda7(n,L,B,rz,ex=None,alto=None):
    """L: mallas de mas a menos detalle. B: cuadros x ranuras x 3 x 4. Cabecera 'QS7', mallas, ranuras, cuadros, largo del json, largo de lo demas"""
    R=[];I=[]
    for m in L:
        nv=len(m['v']);q=lambda a,k:np.round(a*k)/k
        R+=[q(m['v'],256).astype('<f4').tobytes(),q(m['n'],64).astype('<f4').tobytes(),m['u'].astype('<f4').tobytes(),junto(m).tobytes()]
        mu=bool(abs(m['d']).max()>1e-4 or abs(m['e']).max()>1e-4)
        if mu:
            R.append(np.concatenate([q(m['d'],128),q(m['e'][:,3:4],128)],1).astype('<f4').tobytes());R.append(q(m['e'][:,:3],128).astype('<f4').tobytes())
        R.append(m['t'].astype('<i4').tobytes());I.append([nv,len(m['t'])*3,int(mu)])
    F,S=B.shape[:2];R.append(B.reshape(F,S*3,4).astype('<f2').tobytes());d=b''.join(R);j=json.dumps({**(ex or {}),'rz':rz,'ma':I,**({'alto':alto} if alto else {})}).encode();z=zlib.compress(d,9)
    os.makedirs(SAL,exist_ok=True);open(SAL+n+'.dat','wb').write(b'QS7\0'+struct.pack('<4I',S,F,len(j),len(d))+j+z);return [i[1]//3 for i in I],S,F,len(z)//1024
# ---------------------------------------------------------------- huesos sacados solos de los cuadros (bichos, jefes, animales, armas)
def capR(a,b,H): # marco de un tubo: el que traia el cuerpo, doblado lo justo para apuntar de a hacia b
    d=b-a;l=np.linalg.norm(d);d=d/l if l>1e-5 else H[:,1];return d,max(l,1e-4)
def rmin(u,v):
    c=u@v;w=np.cross(u,v);s=np.linalg.norm(w)
    if s<1e-6:
        if c>0:return np.eye(3)
        x=np.cross(u,[1.,0,0]);x=x if np.linalg.norm(x)>.1 else np.cross(u,[0,0,1.]);x/=np.linalg.norm(x);return 2*np.outer(x,x)-np.eye(3)
    K=np.array([[0,-w[2],w[1]],[w[2],0,-w[0]],[-w[1],w[0],0]]);return np.eye(3)+K+K@K*((1-c)/(s*s))
def marco(l,H): # fila -> matriz afin 3x4 del volumen unidad
    t=int(l[0]);p=l[16:20]
    if t==1:
        a=np.array(l[20:23]);b=np.array(l[23:26]);return a,b,p[0],p[1]
    M=np.linalg.inv(np.array(l[7:16],float).reshape(3,3));e=(p[0],p[1],p[2]) if t in(0,2) else((m:=max(p[0],p[1])+p[3]),p[2]+p[3],m) if t==3 else(p[0],p[1],p[0]);return M@np.diag([max(1e-3,x) for x in e]),np.array(l[4:7])
def paso_de(l0,H0,l1,H1): # lo que lleva el volumen del cuadro de montaje al otro
    if int(l0[0])==1:
        a,b,r,s=marco(l0,H0);c,d,r2,s2=marco(l1,H1);u,L=capR(a,b,H0);v,M=capR(c,d,H1);R=H1@H0.T;w=R@u;R=rmin(w,v)@R;k=max(.02,(r2+s2)/max(1e-3,r+s));e=max(.02,M/L) if L>.05 else k
        A=R@(np.eye(3)*k+np.outer(u,u)*(e-k));return A,c-A@a
    A0,c0=marco(l0,H0);A1,c1=marco(l1,H1);A=A1@np.linalg.inv(A0);return A,c1-A@c0
