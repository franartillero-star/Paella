"""Retratos de la version 3: la misma escultura, pintada con sol calido, sombra azul violeta, sombras arrojadas y pincelada. -> game/gfx/caras.png (160 px por cara). uso: retratos3.py [nombres]"""
import sys,os,json;from multiprocessing import Pool
import numpy as np;from PIL import Image
from scipy.ndimage import gaussian_filter as G_,map_coordinates as MC
from bustos3 import busto;from escultor import rinde
N_=['fran','jose','joserra','nacho','joaquin','mohamed','karim','anselmo','abuela','yamina','abdel','raquel','vijay','samuel','pescador','legion','chaval','chavala','senor','taxista','enfermera','sombra','nina','torero','aguador','panadera','colono','sereno','paco','encarni','mimuna','hamed','pepe','toni','marga','salomon','pura','loli','piston','nora','dani','yas','ruben']
G=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/';C=160;S=4;Z=C/35.
def lin(c):return np.asarray(c,float)**2.2
def ruido(h,w,sy,sx,sd):g=G_(np.random.default_rng(sd).random((h,w)),(sy,sx));g-=g.mean();return g/g.std()
PELO=('pel','bar','big','cej','pes','can');PIEL=('piel','nar','ore','parp','lab')
TONO={'nar':(1.06,.90,.86),'ore':(1.08,.90,.86),'parp':(.93,.84,.80),'lab':(.90,.60,.56)}
def pinta(nom,m):
    e,ram,_=busto(nom,m);import objetos;objetos.escala(e,Z*(1.06 if nom not in('karim','nina') else .98));W=C*S;mt,l,p,n=rinde(e,C,C,C*.47,C*.485,.44,.05,S);op=mt>0;P=np.where(op,p,p[op].max()+40*S)
    n=n/np.maximum(1e-6,np.linalg.norm(n,axis=2,keepdims=True));yy,xx=np.mgrid[0:W,0:W].astype(float)
    L=np.array([-.62,.62,.48]);L/=np.linalg.norm(L);k1=np.clip((n@L+.10)/1.10,0,1)
    som=np.zeros((W,W)) # sombras arrojadas: se camina hacia el sol sobre la profundidad
    for t in np.linspace(2.,26.,22):
        q=MC(P,[yy-L[1]*t*S,xx+L[0]*t*S],order=1,mode='nearest');d=P-(q+L[2]*t);som=np.maximum(som,np.clip((d-1.)/1.5,0,1)*np.clip((30-d)/12,0,1))
    som=G_(som,1.6);ao=np.clip(1-np.maximum(0,P-G_(P,4*S))*.055-np.maximum(0,P-G_(P,10*S))*.020,.42,1)
    A=np.zeros((W,W,3));br=np.zeros((W,W));K=len(e.M)
    ho=ruido(W,W,9,1.1,5);ho2=ruido(W,W,3,.8,6);gr=ruido(W,W,2.2,2.2,7);gr2=ruido(W,W,9,9,8)
    for k in range(K):
        q=mt==k+1
        if not q.any():continue
        nm=e.M[k];r=ram.get(nm) if nm not in TONO or nm=='lab' and nom=='sombra' else None;r=ram['piel'] if r is None else r;r=np.asarray(r,float);c=lin(r[min(len(r)-1,int(round((len(r)-1)*.62)))]/255.)
        c=c*np.array(TONO.get(nm,(1,1,1)) if nom!='sombra' else(1,1,1))
        v=1+.030*gr[q]+.05*gr2[q]
        if nm in PELO:v=1+.09*ho[q]+.07*ho2[q];br[q]=.20
        elif nm=='len':v=np.clip(.35+1.5*(1-(yy[q]-yy[q].min())/max(1,np.ptp(yy[q]))),0,2)*np.ones(q.sum());br[q]=.5;c=c*.6+np.array([.05,.07,.13])
        elif nm in('mon','ref'):br[q]=.5
        A[q]=c[None]*np.clip(v,.3,2.2)[:,None]
        if nm in PIEL:
            rd=np.exp(-(((xx[q]-W*.60)/(W*.16))**2+((yy[q]-W*.56)/(W*.10))**2));A[q]*=np.stack([1+.10*rd,1-.10*rd,1-.12*rd],1);br[q]=.10
    sol=np.array([1.52,1.16,.70]);cie=np.array([.30,.33,.66]);reb=np.array([.34,.20,.12])
    lz=sol*(k1*(1-som))[...,None]+(cie*(.58+.42*n[...,1:2])+reb*np.clip(-n[...,1:2]+.2,0,1))*ao[...,None]
    h=L+np.array([0,0,1.]);h/=np.linalg.norm(h);es=np.clip(n@h,0,1)**28*br*(1-som)
    bo=np.clip(1-n[...,2],0,1)**2.6*np.clip(n[...,0]*.8+.35,0,1);X=A*lz+sol*es[...,None]*.8+np.array([.25,.42,.95])*(bo*.34)[...,None]*(.25+A*1.6)
    # rayas de pincel: el color se arrastra un poco
    X*=(1+.05*gr+.04*ruido(W,W,1.1,5,9))[...,None];X=np.where(op[...,None],X,0);a=op.reshape(C,S,C,S).mean((1,3));X=X.reshape(C,S,C,S,3).mean((1,3))/np.maximum(a,1e-3)[...,None]
    X=X/(1+.18*X);X=np.clip(X*1.08,0,1)**(1/2.2);X=X+(X-G_(X,(1.3,1.3,0)))*.55
    B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47;X=np.floor(np.clip(X,0,1)*26+.5+B[np.arange(C)[:,None]%4,np.arange(C)%4][...,None]*.8)/26
    o=np.zeros((C,C,4),np.uint8);o[...,:3]=np.clip(X*255,0,255);o[...,3]=np.where(a>.45,255,0);return o
def _r(a):return a,pinta(*a)
if __name__=='__main__':
    if sys.argv[1:2]==['mas']: # solo los que aun no estan en la hoja
        V=json.load(open(G+'caras.json'));im=np.array(Image.open(G+'caras.png'));N=[n for n in N_ if n not in V];W=np.zeros((C*3*-(-len(N_)//14),C*14,4),np.uint8);W[:im.shape[0]]=im
        with Pool(4) as p:D=dict(p.map(_r,[(n,m) for n in N for m in range(3)],2))
        for (n,m),a in D.items():i=N_.index(n);y=(i//14*3+m)*C;W[y:y+C,i%14*C:i%14*C+C]=a
        Image.fromarray(W).save(G+'caras.png',optimize=True);json.dump(N_,open(G+'caras.json','w'));sys.exit()
    N=sys.argv[1:] or N_
    with Pool(4) as p:D=dict(p.map(_r,[(n,m) for n in N for m in range(3 if N==N_ else 2)],2))
    if N==N_:
        W=np.zeros((C*3*-(-len(N)//14),C*14,4),np.uint8)
        for (n,m),a in D.items():i=N.index(n);y=(i//14*3+m)*C;W[y:y+C,i%14*C:i%14*C+C]=a
        Image.fromarray(W).save(G+'caras.png',optimize=True);json.dump(N,open(G+'caras.json','w'))
    else:
        W=np.zeros((C*2,C*len(N),4),np.uint8)
        for (n,m),a in D.items():W[m*C:m*C+C,N.index(n)*C:N.index(n)*C+C]=a
        f=Image.new('RGBA',(C*len(N),C*2),(38,44,70,255));f.alpha_composite(Image.fromarray(W));f.resize((C*len(N)*2,C*4),0).save('/tmp/claude-0/s/191856514490/scratchpad/m.png')
