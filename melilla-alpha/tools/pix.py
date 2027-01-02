"""Convierte los renders en pixel art de paleta limitada: reduce, satura, tramado ordenado y k-medias comun a todas las capas."""
import numpy as np,cv2
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16-.47
def load(p,ss):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255;a=a[...,[2,1,0,3]];h,w=a.shape[:2];al=a[...,3:];r=cv2.resize(np.concatenate([a[...,:3]*al,al],2),(w//ss,h//ss),interpolation=cv2.INTER_AREA);al=r[...,3];return r[...,:3]/np.maximum(al,1e-3)[...,None],al>.5
def grade(c,sat=1.25,con=1.1,tint=None,k=0):
    l=(c*[.3,.59,.11]).sum(-1,keepdims=True);c=l+(c-l)*sat;c=(c-.5)*con+.5
    if tint is not None:c=c*(1-k)+np.array(tint)*k
    return np.clip(c,0,1)
def sharp(c,k=.5):
    g=cv2.GaussianBlur(c.astype(np.float32),(0,0),1.);return np.clip(c+(c-g)*k,0,1)
def palette(L,n=96,seed=1):
    P=np.concatenate([c[m] for c,m in L]);r=np.random.default_rng(seed);P=P[r.choice(len(P),min(len(P),60000),False)].astype(np.float32);Q=P*[.8,1,.7];cv2.setRNGSeed(seed)
    _,_,c=cv2.kmeans(Q.astype(np.float32),n,None,(3,25,.0005),2,cv2.KMEANS_PP_CENTERS);return c/np.array([.8,1,.7])
def quant(c,m,pal,am=.075):
    from scipy.spatial import cKDTree
    h,w=c.shape[:2];d=np.tile(B,(h//4+1,w//4+1))[:h,:w,None]*am;t=cKDTree(pal*[.8,1,.7]);_,i=t.query(((c+d)*[.8,1,.7]).reshape(-1,3));o=(np.clip(pal[i],0,1)*255+.5).astype(np.uint8).reshape(h,w,3);return np.dstack([o,(m*255).astype(np.uint8)])
def sky(w,h,stops,bands=None):
    ys=np.linspace(0,1,h);xs=[s[0] for s in stops];C=np.array([[int(s[1][i:i+2],16)/255 for i in(0,2,4)] for s in stops]);a=np.stack([np.interp(ys,xs,C[:,i]) for i in range(3)],-1);return np.repeat(a[:,None],w,1).astype(np.float32)
def nubes(c,seed,y0,y1,col,k=.8,sx=5.,cut=.52,shade=None,oct=5):
    r=np.random.default_rng(seed);h,w=c.shape[:2];n=np.zeros((h,w),np.float32);a=1.;t=0
    for o in range(oct):
        s=2**o;q=r.random((int(3*s*h/w*sx)+3,int(4*s)+3)).astype(np.float32);n+=a*cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.55
    n/=t;y=np.arange(h)[:,None];v=np.clip((y-y0)/30,0,1)*np.clip((y1-y)/40,0,1);d=np.clip((n-cut)/.07,0,1)*v;d=np.floor(d*3+.5)/3
    up=np.roll(n,-7,0);li=np.clip((n-up)/.05+.5,0,1);li=np.floor(li*3)/3;A=np.array([int(col[i:i+2],16)/255 for i in(0,2,4)]);S=np.array([int(shade[i:i+2],16)/255 for i in(0,2,4)]) if shade else A*.7;cc=S+(A-S)*li[...,None];return c*(1-(d*k)[...,None])+cc*(d*k)[...,None]
