"""Bichos, jefes, animales y armas de la version 7: los mismos volumenes de siempre fundidos en una piel con dos huesos por punto.
   Los que tienen cuerpo de persona (soldados, el coronel, Mohamed...) estrenan el cuerpo y la cabeza de gente7.py.
   uso: malla7.py bichos|jefes|animales|armas|gente|todo [nombres]"""
import sys,numpy as np
from multiprocessing import Pool
import malla as A_,gente7 as G7,piel as K
from malla import fauna,jefes2,figuras,F,HE,SEQ,ESC,RA,RH,LUZ,persona,V,ARM,RAMX
from piel import Gr
PI=np.pi
CL=dict(rata=dict(gr=10),gaviota=dict(bl2=10,gr=10),paloma=dict(gr=10,go=10,tu=10),gato=dict(ne=10),cucaracha=dict(ma=12,mr=12,mc=12),murcielago=dict(mo2=10,mr2=1),avispa=dict(am=10,ne=12),sabana=dict(bl2=3,az=3),recibo=dict(bl2=3),grieta=dict(pi=11),farazo=dict(sil=11,sil2=11,rok=11,rok2=11),ojo=dict(bl2=13,ir=8),gremial=dict(mo2=3),umbral=dict(umb=13,mo2=3,bl2=3),canon=dict(ma=15),reloj=dict(go=12),farolillo=dict(go=6),buzon=dict(am=12,go=6),contenedor=dict(ve=12,vo=12),estrella=dict(nar=1,am=1),percebe=dict(pct=11,pct2=1,mar=13),caracol=dict(cr=12,nar=12,ma=13),sombra=dict(osc=13),espejo=dict(),pulpo=dict(ro=1),planta=dict(ro=13,hu=12),
    gato0=0,gato1=0)
FR={}
_p0=fauna.persona
def persona_(s,q):FR['x']=(s,q);return _p0(s,q)
fauna.persona=persona_
def filas7(e):
    c=[*(getattr(e,'pt',None) or[])];p=2;o=[]
    for i,l in enumerate(e.L):
        while c and c[0][0]<=i:p=c.pop(0)[1]
        if l[1]:o.append((e.M[int(l[1])-1],[float(x) for x in l],p,np.asarray(e.HT[i] if i<len(e.HT) else np.eye(3))))
    return o
def serie7(G,S_,n):
    R=[];H=[]
    for a,t in S_:A_.HUM['x']=None;FR['x']=None;e=A_.Esc();G[n](e,a,t);R.append((filas7(e),A_.HUM['x']));H.append(FR['x'])
    return A_.cabeza(R),H
def claves(f):
    n={};o=[]
    for x in f:k=(int(x[1][0]),x[0]);i=n.get(k,0);n[k]=i+1;o.append((*k,i))
    return o
def puntos(l): # donde se mide si dos volumenes van siempre juntos
    if int(l[0])==1:a=np.array(l[20:23]);b=np.array(l[23:26]);r=max(l[16],l[17]);return np.stack([a,b,a+V(r,0,0),b+V(0,0,r),a+V(0,r,0)])
    c=np.array(l[4:7]);r=max(l[16:19]);return np.stack([c,c+V(r,0,0),c+V(0,r,0),c+V(0,0,r)])
def huesos(CU,quita=()):
    """cada volumen, del primer cuadro en que sale a todos los demas. Los que van a la par comparten hueso"""
    KS=[claves(f) for f in CU];D=[dict(zip(k,f)) for k,f in zip(KS,CU)];orden=[];vis=set()
    for k in KS:
        for x in k:
            if x not in vis:vis.add(x);orden.append(x)
    B=[];P=[];due={};b0={}
    for k in orden:
        fs=[i for i,d in enumerate(D) if k in d];
        # el molde: el cuadro 0 si esta; si ahi es diminuto, donde mas abulta
        tam=lambda i:max(D[i][k][1][16:19]) if k[0]!=1 else max(D[i][k][1][16:18])
        j=fs[0] if fs[0]==0 and tam(0)>.5*max(tam(i) for i in fs) else max(fs,key=tam);l0=D[j][k];T=np.zeros((len(CU),3,4));u=None
        for i in range(len(CU)):
            if k in D[i]:M,t=K.paso_de(l0[1],l0[3],D[i][k][1],D[i][k][3]);u=(M,t);T[i,:,:3]=M;T[i,:,3]=t
        for i in range(len(CU)):
            if k not in D[i]: # aqui no esta: encogido donde estuvo
                g=min(fs,key=lambda x:min((x-i)%len(CU),(i-x)%len(CU)));c=puntos(l0[1]).mean(0);w=T[g,:,:3]@c+T[g,:,3];T[i,:,:3]=np.eye(3)*1e-3;T[i,:,3]=w
        p=puntos(l0[1]);q=np.einsum('fij,pj->fpi',T[:,:,:3],p)+T[:,None,:,3];h=None;tol=.10+.02*max(l0[1][16:18])
        for x,(Tb) in enumerate(B):
            if P[x]==j and np.abs(np.einsum('fij,pj->fpi',Tb[:,:,:3],p)+Tb[:,None,:,3]-q).max()<tol:h=x;break
        if h is None:h=len(B);B.append(T);P.append(j)
        due[k]=h;b0[k]=(j,l0)
    return np.stack(B,1),due,b0
def trozos(CU,due,b0,cl,tris,hmin=.13,bl=1.5):
    GP={}
    for k,(j,x) in b0.items():GP.setdefault((j,int(x[1][2])),[]).append((k,x))
    L=[];ar=[]
    for (j,g),X in GP.items():
        l=[x[1] for _,x in X];r=[np.sort([max(.05,v) for v in(y[16:19] if y[0]!=1 else(y[16],y[17],np.linalg.norm(np.array(y[20:23])-np.array(y[23:26]))*.5+y[16]))]) for y in l];a=sum(u[1]*u[2] for u in r);rm=min(max(u[0],.12) for u in r);R=max(u[2] for u in r);h=float(np.clip(min(rm*.55,R*.14),hmin*.6,.5))
        L.append(Gr(l,[x[0] for _,x in X],[due[k] for k,_ in X],h=h,tag=f'{j}_{g}',bl=bl,rel=any(((cl or {}).get(x[0]) or K.mat_de(x[0])) not in(6,7,8,9,12) for _,x in X)));ar.append(a**.62)
    s=sum(ar)
    for g,a in zip(L,ar):g.tris=int(max(36,tris*a/s))
    return L
def auto(CU,ram,cl,tris,esc=1.,extra=None,an=None,parte=None,hm=.13):
    B,due,b0=huesos(CU);GG=trozos(CU,due,b0,cl,tris,hm);base=dict(K.MAT);K.MAT.update(cl or {});col=lambda m:ram[m] if m in ram else ram.get('piel',ram.get('pie'))
    O=[]
    for j in {g.tag.split('_')[0] for g in GG}:O+=K.piel([g for g in GG if g.tag.split('_')[0]==j],col,None,esc=esc,LUZ=LUZ)
    K.MAT.clear();K.MAT.update(base);n=B.shape[1];hu={i:i for i in range(n)}
    if parte:
        for p in O:p['pe']=parte(p)
    return O,B,hu
def cuerpo_de(H,nom,sin): # el cuerpo de persona de un bicho o un jefe
    s=dict(H[0][0]);f='z_'+nom;F[f]=s;e,B,D=G7.molde(f,s);return s,f
# cabezas: 'lisa' (los ojos los trae el bicho), 'sin' (ni cabeza ni manos de carne) o con sus ojos encendidos
CAB=dict(soldado='lisa',artillero='lisa',armadura='lisa',maniqui='lisa',sombra='lisa',ladron='lisa',camarero='lisa',reflejo='lisa',coronel='sin',farero=(255,70,40),prisa=(255,90,200),mohamed=(190,110,255),relojero=(255,70,40))
def con_cuerpo(n,CU,H,ram,cl,tris,esc):
    """quita los volumenes del cuerpo viejo y pone el de gente7; lo demas (armas, coronas, sombras) se queda como estaba"""
    s=dict(H[0][0]);k_=CAB.get(n,'lisa');s['sincara']=int(isinstance(k_,str));f='z_'+n;F[f]=s;res=[]
    if not isinstance(k_,str):s['ojoluz']=k_
    for fr,h_ in zip(CU,H):
        cb=G7.esq(s,h_[1])[0]['cab'][1]
        o=[];k=0
        for x in fr:
            if x[0][:2]=='h_':continue
            if not isinstance(k_,str) and x[0] in('luz','vl','pu','cej','bl','pie'):
                c=puntos(x[1])[:2 if x[1][0]==1 else 1].mean(0)-cb
                if abs(c[0])<4. and abs(c[1])<3.6 and 2.5<c[2]<8:continue
            o.append(x)
        res.append(o)
    O,B,hu=auto(res,ram,cl,tris*.45,esc);Q=[h[1] for h in H];s_,O7,B7,D7,r7=G7.persona7(f,tris/16000.)
    if k_=='sin':O7=[p for p in O7 if not p.get('cab7')]
    nb=sorted({x for p in O7 for x in(*p['a'],*p['b'])});Z=G7.huesos7(s_,Q,B7,nb)[:,:-1];k=B.shape[1]
    for p in O:p['a']=np.array([('v',x) for x in p['a']]+[0],object)[:-1];p['b']=np.array([('v',x) for x in p['b']]+[0],object)[:-1]
    for p in O7:p.pop('pe',None)
    hu={('v',i):i for i in range(k)};hu.update({x:k+i for i,x in enumerate(nb)});return O+O7,np.concatenate([B,Z],1),hu
def pinta_h(H): # colores de la ficha del cuerpo
    for h in H:
        if h:return h[0]['ram']
def saca(n,pre,CU,H,ram,cl,tris,ex,baj=.38,esc=1.):
    if H[0] is not None:O,B,hu=con_cuerpo(n,CU,H,ram,cl,tris,esc)
    else:O,B,hu=auto(CU,ram,cl,tris,esc)
    return n,K.guarda7(pre+n,[K.junta(O,hu),K.junta([G7.baja(p,baj) for p in O],hu)],B,-1,ex,A_.mide([[(x[0],x[1]) for x in f] for f in CU]))
def bicho(n):CU,H=serie7(fauna.B,SEQ,n);return saca(n,'b_',CU,H,fauna.ram_de(n),CL.get(n),5200,dict(esc=ESC.get(n,1.)*.92))
def jefe(n):CU,H=serie7(jefes2.J,jefes2.SEQJ,n);return saca(n,'j_',CU,H,{**RA,**RH.get(n,{})},CL.get(n),15000,dict(esc=jefes2.ESJ[n]),.4,1.15)
def animal(n):
    import animales as A;f0=next(f for m,f,_ in A.ES if m==n);CU=[];r=None
    for f in f0:
        if n=='paloma':e,r=A.paloma(f)
        elif n=='gaviota':e,r=A.gaviota(f)
        elif n[:4]=='gato':e,r=A.cuadru(f,A.GAT[int(n[4])],10,9.5,2.5,3.1,'pun',9,.5)
        else:e,r=A.cuadru(f,A.PER[int(n[5])],14,13,3.5,3.9,'cai',8,2.6)
        CU.append(filas7(e))
    cl={m:10 for m in r if m not in('ojo','pu','bl','nar','pic','pat')};return saca(n,'v_',CU,[None],{**RA,**r},cl,2600,dict(esc=1.))
def arma(a):
    n,pre,l=a;b_=n;A=A_.anima(b_);Q=[]
    for k,v in A.items():Q+=v
    s=F[n];L=[persona(s,{a_:b for a_,b in q.items() if a_!='arma' or b[1]==0}) for q in Q];ca=[A_.ancl(e,'cadera') for e in L];cu=[A_.ancl(e,'cuello') for e in L];CW=[]
    for q in Q:
        q=dict(q);a_=q.pop('arma',None)
        if pre=='w':
            d=a_[0] if a_ else q.get('arma_d',(-.25,-.4,.88))
            if l>=5 and not(a_ and a_[1]==0):d=(.62,-.30,.72);q.pop('agarre',None)
            q['arma']=(d,l,n)
        else:q.pop('agarre',None);q['espalda']=(l,n)
        e=persona(s,q);CW.append([(e.M[int(x[1])-1],[float(y) for y in x],2,np.asarray(h)) for x,h in zip(e.L[e.ar0:e.ar1],e.HT[e.ar0:e.ar1]) if x[1]])
    ram={**s['ram'],**RAMX};O,B,hu=auto(CW,ram,None,1500,1.,parte=lambda p:np.full(len(p['v']),.45),hm=.11);Z=np.zeros((len(Q),1,3,4));Z[:,0,0,:3]=ca;Z[:,0,1,:3]=cu;B=np.concatenate([B,Z],1);return f'{pre}_{n}{l}',K.guarda7(f'{pre}_{n}{l}',[K.junta(O,hu),K.junta([G7.baja(p,.4) for p in O],hu)],B,B.shape[1]-1,{})
if __name__=='__main__':
    q=sys.argv[1] if len(sys.argv)>1 else 'todo';N=sys.argv[2].split(',') if len(sys.argv)>2 else None;T=[]
    if q in('gente','todo'):T+=[(G7.gente7,n) for n in N or [x for x in F if x[:2]!='z_']]
    if q in('jefes','todo'):T+=[(jefe,n) for n in N or jefes2.J]
    if q in('bichos','todo'):T+=[(bicho,n) for n in N or fauna.B]
    if q in('animales','todo'):T+=[(animal,n) for n in N or('paloma','gato0','gato1','gato2','perro0','perro1','gaviota')]
    if q in('armas','todo'):T+=[(arma,(h,p,l)) for h in N or HE for p in('w','e') for l in range(1,7)]
    def err(e):print('FALLO',repr(e),flush=True)
    with Pool(4) as p:
        for n,r_ in [(n,p.apply_async(f,(n,))) for f,n in T]:
            try:print(*r_.get(),flush=True)
            except Exception as e:import traceback;print('FALLO',n,repr(e),flush=True);traceback.print_exc()
