"""Junta plato y actores y llama a la camara (cine.cpp)."""
from plato import *
import ctypes,subprocess
from scipy import ndimage as nd
SOF='/tmp/cine.so'
if not os.path.exists(SOF) or os.path.getmtime(SOF)<os.path.getmtime(A+'/cine.cpp'):subprocess.run(['g++','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',SOF+str(os.getpid()),A+'/cine.cpp'],check=True);os.replace(SOF+str(os.getpid()),SOF)
_C=ctypes.CDLL(SOF);fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
W,H=960,540
TEX.update(azulejo=tx_azulejo(),suelo=tx_suelo(),pared=tx_pared(),alfombra=tx_alfombra(),camino=tx_camino(),cuadro=tx_cuadro());CIE,DEL=tx_ciudad();TEX['ciudad']=CIE.copy();TEX['tele']=np.zeros((90,160,3))+.2
RA={q:rampas(q) for q in QUI}
ESC0=Esc2()
for q in QUI:
    for m in('bod','blo','len2','lin'):ESC0.mat(q+'.'+m)
sala(ESC0);mesa(ESC0);EST=np.array(ESC0.L,np.float32);G0=ESC0.g
def materiales(M_):
    o=np.zeros((len(M_)+1,32),np.float32)
    for i,m in enumerate(M_):
        q=m.split('.');x=o[i+1];gl=re_=em=0.;tex=-1;tm=ts=0.;pi=0.
        if len(q)==2:
            r=RA[q[0]].get(q[1]);r=RA[q[0]]['piel'] if r is None else r;k=q[1]
            if k=='len':r=R('0a0812 0e0c18 12101c 181624 201e30');gl,re_=.8,1.
            elif k in('heb','mon'):gl=.8
            elif k=='pel':gl=.16
            elif k=='blo':gl=.3
            pi=1. if k in('piel','bar') else 0.
            if k in('piel','nar','mno'):gl=.06
        elif m in TMAT:t=TMAT[m];r=R('808080 ffffff');tex=ORD.index(t[0]);tm=t[1];ts=t[2];em=t[3]
        else:r=MAT[m];gl,re_=GLO.get(m,(0,0));em=EMI.get(m,0.)
        r=np.asarray(r,float)/255;n=min(8,len(r));x[:n*3]=r[:n].ravel();x[24:]=[n,gl,re_,em,tex,tm,ts,pi]
    return o
def camara(pos,mira,fov=30,rueda_=0.):
    """fov vertical en grados"""
    p=np.asarray(pos,float);f=np.asarray(mira,float)-p;f/=np.linalg.norm(f);r=np.cross(f,V(0,1,0));r/=np.linalg.norm(r);u=np.cross(r,f)
    if rueda_:r,u=r*C(rueda_)+u*S(rueda_),u*C(rueda_)-r*S(rueda_)
    return np.r_[p,r,u,f,H/2/np.tan(np.radians(fov)/2)].astype(np.float32)
def luces(t,fue=(0,0,0),tv=(.14,.2,.32),lam=1.,ven=1.):
    k=1+.018*S(t*7.3)+.012*S(t*12.1);a=lam*k
    return np.array([[0,53,9,1.02*a,.76*a,.48*a,52,.90,.10,7],[0,38,ZB-14,.34*ven+fue[0],.42*ven+fue[1],.85*ven+fue[2],70,.9,0,14],[-34,46,86,.33*lam,.27*lam,.27*lam,110,0,.4,1],[38,34,80,.10*lam,.10*lam,.17*lam,110,0,.4,1],[0,17.,5.,.52*k*lam,.33*k*lam,.17*k*lam,24,0,.55,1],[52,40,ZB+8,*tv,34,0,.2,1],[-52,30,-24,.42,.24,.13,26,0,.3,1]],np.float32)
def ambiente(fue=(0,0,0),lam=1.):return np.array([.175*lam,.125*lam,.19*lam,.22*lam+fue[0]*.10,.185*lam+fue[1]*.10,.235*lam+fue[2]*.10,.30*lam+fue[0]*.3,.28*lam+fue[1]*.3,.42*lam+fue[2]*.3],np.float32)
def entorno(t,fue=(0,0,0)):
    def q(d,a,b,c):d=V(*d);d/=np.linalg.norm(d);u=np.cross(V(0,1,0),d);u/=np.linalg.norm(u);return [*d,*u,*np.cross(d,u),a,b,*c]
    return np.array([q((-.38,.36,.85),.16,.22,(.55+fue[0]*.5,.66+fue[1]*.5,.85+fue[2]*.5)),q((.45,.62,.60),.10,.10,(1.,.78,.45)),q((.9,.12,.35),.20,.07,(.5,.34,.2)),q((-.2,.55,-.8),.26,.4,(.18+fue[0],.24+fue[1],.42+fue[2]))],np.float32)
def rodar(e,bocas,cam,t,fue=(0,0,0),tv=(.14,.2,.32),lam=1.,S_=2,L=None):
    pr=np.concatenate([EST,np.array(e.L,np.float32)]);mt=materiales(e.M);bo=np.array(bocas,np.float32).reshape(-1,22);lz=luces(t,fue,tv,lam) if L is None else L;en=entorno(t,fue);am=ambiente(fue,lam)
    tx=[np.ascontiguousarray(TEX[k],np.float32) for k in ORD];pt=(ctypes.POINTER(ctypes.c_float)*len(tx))(*[fp(a) for a in tx]);ts=np.array([v for a in tx for v in(a.shape[1],a.shape[0])],np.int32)
    out=np.zeros((H,W,3),np.float32);dep=np.zeros((H,W),np.float32);ob=np.zeros((H,W),np.int32)
    _C.rueda(fp(pr),len(pr),W,H,fp(cam),fp(lz),len(lz),fp(mt),fp(bo),len(bo),fp(en),len(en),pt,ts.ctypes.data_as(ctypes.c_void_p),fp(am),fp(out),fp(dep),ob.ctypes.data_as(ctypes.c_void_p),S_)
    return out,dep,ob
def nueva():
    e=Esc2();e.M=list(ESC0.M);e.g=G0+1;return e
def ponactor(e,q,p):
    o=actor(e,q,p);o['boca'][-1]=e.M.index(q+'.bod')+1;return o
def base(q,**k):
    p,w=sitio(q);d=dict(pos=p,yaw=w,md=en(q,4.4,6.2,1.0),mi=en(q,-4.4,6.2,1.0),fd=('relax',(-.3,-.15,1),(0,1,0)),fi=('relax',(.3,-.15,1),(0,1,0)));R0=ry(w)
    for m in('fd','fi'):d[m]=(d[m][0],R0@V(*d[m][1]),V(0,1,0))
    d.update(k);return d
if __name__=='__main__':
    import time
    e=nueva();bo=[]
    for q in QUI:bo.append(ponactor(e,q,base(q,boca=.0 if q!='fran' else .6,son=.3,ced=.2))['boca'])
    bombillas(e,0);llamas(e,0);reloj(e,2400);CA=dict(g=camara((0,40,116),(0,32,-4),36),m=camara((-14,30,62),(2,24,-10),26),c=camara((4,27,34),(0,25.5,-14),24),d=camara((-30,28,40),(24,23,2),26))
    for k in(sys.argv[1:] or CA):
        a=time.time();o,d,b=rodar(e,bo,CA[k],0);print(k,round(time.time()-a,2),'s');Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save(f'/tmp/claude-0/s/191856514490/scratchpad/f_{k}.png')
