"""Junta decorado y actores y llama a la camara (cine.cpp)."""
from plato import *
import ctypes,subprocess
from scipy import ndimage as nd
SOF='/tmp/cine_sob.so'
if not os.path.exists(SOF) or os.path.getmtime(SOF)<os.path.getmtime(A+'/cine.cpp'):subprocess.run(['g++','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',SOF+str(os.getpid()),A+'/cine.cpp'],check=True);os.replace(SOF+str(os.getpid()),SOF)
_C=ctypes.CDLL(SOF);fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float));W,H=960,540
RA={q:rampas(q) for q in QUI};PAR=('cam','pan','pel');CELDA=dict(cam=.95,pan=.95,pel=.62)
SETS={}
def set_(n): # cada decorado se levanta una vez
    if n not in SETS:e=dict(ofi=oficina,pas=pasillo,cal=calle,fie=fiesta)[n]();SETS[n]=(np.array(e.L,np.float32),list(e.M),e.g)
    return SETS[n]
def materiales(M_):
    o=np.zeros((len(M_)+1,32),np.float32)
    for i,m in enumerate(M_):
        q=m.split('.');x=o[i+1];gl=re_=em=0.;tex=-1;tm=ts=0.;pi=0.
        if len(q)==2:
            f=F[q[0]];r=RA[q[0]].get(q[1]);r=RA[q[0]]['piel'] if r is None else r;k=q[1]
            if k in('heb','mon','oro','zap'):gl=.7 if k!='zap' else .35
            elif k=='pel':gl=.16
            elif k=='blo':gl=.3
            pi=1. if k in('piel','bar') else 0.
            if k in('piel','nar','mno'):gl=.06
            if q[0]=='bernal' and k=='piel':gl=.16
            if k in PAR and ('uniforme' in f.get('ex',()) or 'camiseta' in f.get('ex',())) and k!='pel':tm=2.;ts=CELDA[k]
            if k=='pel' and f.get('canas'):tm=2.;ts=CELDA[k]
        elif m in TMAT:t=TMAT[m];r=R('808080 ffffff');tex=ORD.index(t[0]);tm=t[1];ts=t[2];em=t[3];gl,re_=GLO.get(m,(0,0))
        else:r=MAT[m];gl,re_=GLO.get(m,(0,0));em=EMI.get(m,0.)
        r=np.asarray(r,float)/255;n=min(8,len(r));x[:n*3]=r[:n].ravel();x[24:]=[n,gl,re_,em,tex,tm,ts,pi]
    return o
def camara(pos,mira,fov=30,rueda_=0.):
    p=np.asarray(pos,float);f=np.asarray(mira,float)-p;f/=np.linalg.norm(f);r=np.cross(f,V(0,1,0));r/=np.linalg.norm(r);u=np.cross(r,f)
    if rueda_:r,u=r*C(rueda_)+u*S(rueda_),u*C(rueda_)-r*S(rueda_)
    return np.r_[p,r,u,f,H/2/np.tan(np.radians(fov)/2)].astype(np.float32)
# luz: p, c, alcance, sombra, envuelve, dureza
def luces(n,t,fue=(0,0,0),pj=None):
    if n=='cal':return np.array([[-210,96,-120,1.15,.66,.34,420,.85,.25,10],[58,64,-50,.62,.44,.20,46,0,.3,3],[-14,40,-34,.5,.36,.16,46,0,.4,3],[60,30,40,.20,.17,.26,200,0,.5,1],[118,40,-30,.45,.32,.15,50,0,.4,3]],np.float32)
    if n=='pas':
        z=pj[2] if pj is not None else 0;L=[];c=[-240+38*i for i in range(9)];c.sort(key=lambda a:abs(a-z-6))
        for k,a in enumerate(c[:4]):L.append([0,48,a,.37,.355,.33,48,.80 if k<2 else 0,.28,7])
        return np.array(L+[[0,26,z+46,.34,.30,.31,80,0,.5,1],[0,40,-226,.46,.41,.35,60,0,.4,3]],np.float32)
    if n=='ofi':x=pj[0] if pj is not None else 0;return np.array([[np.clip(x*.5,-46,46),74,20,.80,.76,.70,86,.80,.24,9],[-6,56,ZB-20,1.05,.62,.34,96,.80,.05,12],[-34,46,96,.30,.28,.32,120,0,.4,1],[40,36,86,.22,.18,.18,120,0,.4,1],[0,50,-26,.30,.27,.24,70,0,.5,1]],np.float32)
    k=1+.018*S(t*7.3)+.012*S(t*12.1);return np.array([[0,58,14,.98*k,.72*k,.46*k,62,.88,.12,8],[0,46,ZB-14,.30+fue[0],.36+fue[1],.74+fue[2],80,.85,0,14],[-34,46,92,.36,.29,.27,120,0,.4,1],[40,36,86,.18,.15,.19,120,0,.4,1],[0,17.,8.,.44*k,.28*k,.14*k,34,0,.55,1],[-58,34,-20,.42,.28,.13,34,0,.3,1]],np.float32)
def ambiente(n,fue=(0,0,0)):
    if n=='cal':return np.array([.24,.16,.19,.36,.24,.27,.50,.36,.48],np.float32)
    if n=='fie':return np.array([.19,.135,.19,.24+fue[0]*.10,.195+fue[1]*.10,.235+fue[2]*.10,.32+fue[0]*.3,.29+fue[1]*.3,.42+fue[2]*.3],np.float32)
    return np.array([.23,.20,.21,.30,.28,.30,.40,.39,.44],np.float32)
def entorno(n,fue=(0,0,0)):
    def q(d,a,b,c):d=V(*d);d/=np.linalg.norm(d);u=np.cross(V(0,1,0),d);u/=np.linalg.norm(u);return [*d,*u,*np.cross(d,u),a,b,*c]
    if n=='fie':return np.array([q((-.38,.36,.85),.16,.22,(.55+fue[0]*.5,.66+fue[1]*.5,.85+fue[2]*.5)),q((.45,.62,.60),.10,.10,(1.,.78,.45)),q((.9,.12,.35),.20,.07,(.5,.34,.2)),q((-.2,.55,-.8),.26,.4,(.18+fue[0],.24+fue[1],.42+fue[2]))],np.float32)
    return np.array([q((-.38,.46,.80),.18,.12,(.8,.84,.9)),q((.5,.55,.60),.12,.10,(.7,.72,.76)),q((.05,.75,-.6),.35,.25,(.75,.62,.5))],np.float32)
def rodar(n,e,bocas,cam,t,fue=(0,0,0),S_=2,pj=None,L=None):
    pr=np.concatenate([set_(n)[0],np.array(e.L,np.float32)]) if len(e.L) else set_(n)[0];mt=materiales(e.M);bo=np.array(bocas,np.float32).reshape(-1,22);lz=luces(n,t,fue,pj) if L is None else L;en=entorno(n,fue);am=ambiente(n,fue)
    tx_=[np.ascontiguousarray(TEX[k],np.float32) for k in ORD];pt=(ctypes.POINTER(ctypes.c_float)*len(tx_))(*[fp(a) for a in tx_]);ts=np.array([v for a in tx_ for v in(a.shape[1],a.shape[0])],np.int32);out=np.zeros((H,W,3),np.float32);dep=np.zeros((H,W),np.float32);ob=np.zeros((H,W),np.int32)
    _C.rueda(fp(pr),len(pr),W,H,fp(cam),fp(lz),len(lz),fp(mt),fp(bo),len(bo),fp(en),len(en),pt,ts.ctypes.data_as(ctypes.c_void_p),fp(am),fp(out),fp(dep),ob.ctypes.data_as(ctypes.c_void_p),S_);return out,dep,ob
def nueva(n):
    l,m,g=set_(n);e=Esc2();e.M=list(m);e.g=g+1
    for q in QUI:
        for k in('bod','blo','len2','lin'):e.mat(q+'.'+k)
    return e
def ponactor(e,q,p):o=actor(e,q,p);o['boca'][-1]=e.M.index(q+'.bod')+1;return o
def base(q,x,z,w,dp=1.,**k):
    R0=ry(w);P_=V(x,0,z);y=4.9*dp;d=dict(pos=P_,yaw=w,depie=dp,md=P_+R0@V(6.2,13.2 if dp else 14.6,1.2 if dp else 6),mi=P_+R0@V(-6.2,13.2 if dp else 14.6,1.2 if dp else 6),fd=('relax',R0@V(0,-1,.2),R0@V(1,0,0)),fi=('relax',R0@V(0,-1,.2),R0@V(-1,0,0)));d.update(k);return d
if __name__=='__main__':
    import time;SC='/tmp/claude-0/s/191856514490/scratchpad/'
    k=sys.argv[1];a=time.time();n=dict(f='fie',o='ofi',p='pas',c='cal',l='fie')[k[0]];e=nueva(n);bo=[]
    if k[0]=='l':
        for i,q in enumerate(QUI[:6] if k=='l1' else QUI[6:]):bo.append(ponactor(e,q,base(q,-34+i*13.6,30,.12*(i-2),son=.3,ced=.2,boca=.5*(i%2)))['boca'])
    if n=='fie':bombillas(e,0);llamas(e,0)
    CA=dict(l1=camara((0,28,102),(0,22,0),33),l2=camara((0,28,102),(0,22,0),33),f1=camara((0,40,112),(0,30,-10),40),o1=camara((0,46,122),(0,26,-20),42),o2=camara((-20,40,40),(-60,22,-30),40),o3=camara((10,40,40),(56,22,-30),40),p1=camara((0,30,64),(0,24,-60),40),p2=camara((0,30,-170),(0,28,-262),40),c1=camara((-70,70,130),(-40,74,-420),36),c2=camara((20,40,60),(56,34,-70),40))
    o,d,b=rodar(n,e,bo,CA[k],0);print(k,round(time.time()-a,2),'s',len(set_(n)[0]));Image.fromarray((np.clip(np.nan_to_num(o),0,1)*255).astype(np.uint8)).save(SC+f'f_{k}.png')
