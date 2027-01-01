"""Version 7: bordillos con volumen, pasos de cebra, lineas y tapas de alcantarilla, con los ejes y las aceras del plano de verdad"""
import numpy as np
from scipy import ndimage as nd
from skimage.measure import find_contours,approximate_polygon
from shapely.geometry import LineString
from shapely import STRtree
from plano import *
BL=(226,224,214);AM=(222,176,70);GR=(188,182,172);OS=(70,68,76);Y0=1/64.
NAT=(TIE,ARE,ROC,BOS,MAT,MAR,ORI,RIO,VAC)
def cara(o,P,n,c,m,ot):
    P=np.array(P,np.float32);k=np.cross(P[1]-P[0],P[3]-P[0])
    if k@np.array(n,np.float32)<0:P=P[::-1]
    o.an=(0.,0.,0.,0.,1.) if ot else (0.,)*5;o._una(P,c,m,0)
def plano_(o,Q_,c,ot,y=Y0,m='liso'):cara(o,[(x,y,z) for x,z in Q_],(0,1,0),c,m,ot)
def calles(o,S,Sa=None):
    s=S.sue;car=(s==CAR);f=nd.gaussian_filter(car.astype(np.float32),1.25);n0=0;hh=lambda a:(np.sin(a[0]*12.9898+a[1]*78.233)*43758.5453)%1
    def cl(x,z,t=s):return t[min(H*Q-1,max(0,int(z*Q))),min(W*Q-1,max(0,int(x*Q)))]
    otra=(lambda x,z:cl(x,z,Sa.sue)!=cl(x,z)) if Sa is not None else (lambda x,z:False);am=S.mu if False else None
    for C in find_contours(f,.5):
        if len(C)<14:continue
        C=approximate_polygon(C,.42);P=np.stack([C[:,1]+.5,C[:,0]+.5],1)/Q # casillas
        if len(P)<3:continue
        ce=np.allclose(P[0],P[-1]);d=np.diff(P,axis=0);L=np.linalg.norm(d,axis=1);d/=L[:,None]+1e-9;nn=np.stack([-d[:,1],d[:,0]],1)
        # de que lado queda la acera
        i=int(np.argmax(L));m=(P[i]+P[i+1])/2
        if cl(*(m+nn[i]*.5))==CAR:nn=-nn
        V=np.zeros_like(P);V[:-1]+=nn;V[1:]+=nn
        if ce:V[0]+=nn[-1];V[-1]+=nn[0]
        V/=np.linalg.norm(V,axis=1)[:,None]+1e-9;k=np.ones(len(P));k[:-1]=np.maximum(k[:-1],1/np.maximum(.55,(V[:-1]*nn).sum(1)));V*=k[:,None]
        for i in range(len(d)):
            if L[i]<.02:continue
            m=(P[i]+P[i+1])/2;a=m+nn[i]*.45;g=cl(*a)
            if g in NAT or g==CAR or S.ido[min(H*Q-1,int(a[1]*Q)),min(W*Q-1,int(a[0]*Q))]>0 and cl(*(m+nn[i]*.2)) in NAT:continue
            N_=max(1,int(round(L[i]/1.6)));ot=otra(*(m-nn[i]*.5))
            for j in range(N_): # piedra a piedra
                u,v=j/N_,(j+1)/N_;p,q=P[i]+(P[i+1]-P[i])*u,P[i]+(P[i+1]-P[i])*v;vp,vq=V[i]+(V[i+1]-V[i])*u,V[i]+(V[i+1]-V[i])*v;t=.90+.16*hh(p);c=tuple(int(x*t) for x in GR);h=.11;nm=(-nn[i][0],0,-nn[i][1])
                e=lambda p_,v_,f_,y:(p_[0]+v_[0]*f_,y,p_[1]+v_[1]*f_)
                cara(o,[e(p,vp,0,0),e(q,vq,0,0),e(q,vq,.03,h),e(p,vp,.03,h)],nm,tuple(int(x*.86) for x in c),'liso',ot)
                cara(o,[e(p,vp,.03,h),e(q,vq,.03,h),e(q,vq,.25,h),e(p,vp,.25,h)],(0,1,0),c,'liso',ot)
                cara(o,[e(p,vp,.25,h),e(q,vq,.25,h),e(q,vq,.34,0),e(p,vp,.34,0)],(nn[i][0],.6,nn[i][1]),c,'liso',ot);n0+=3
    en=lambda p:cl(p[0],p[1])==CAR
    # pasos de cebra
    tr=STRtree([v[0] for v in S.via]);ro=list(S.via);Zb=[];nz=0
    for r in S.D['infra']:
        if r['c']!='crossing':continue
        for g in geo(r['g']):
            p=g if g.geom_type=='Point' else g.interpolate(.5,normalized=True);j=[i for i in tr.query(p.buffer(1.4),'intersects') if ro[i][1] in ANC and ro[i][1] not in('footway','steps','path','cycleway','service','track')]
            if not j:continue
            i=min(j,key=lambda i:ro[i][0].distance(p));l,w=ro[i][0],ro[i][4]
            if l.length<2:continue
            d=l.project(p);a_,b_=l.interpolate(max(0,d-.6)),l.interpolate(min(l.length,d+.6));e=np.array([b_.x-a_.x,b_.y-a_.y]);e/=np.hypot(*e)+1e-9;h=np.array([-e[1],e[0]]);o_=np.array([(a_.x+b_.x)/2,(a_.y+b_.y)/2])
            if any((q[0]-o_[0])**2+(q[1]-o_[1])**2<5. for q in Zb):continue
            Zb.append(o_);ot=otra(*o_)
            # el ancho de verdad, hasta los dos bordillos
            an=[]
            for sg in(1,-1):
                k=0.
                while k<7. and en(o_+h*sg*(k+.12)):k+=.1
                an.append(k)
            if sum(an)<1.6 or max(an)>6.9:continue
            a0,a1=-an[1]+.22,an[0]-.22;nb=max(2,int((a1-a0+.42)/.84));pa=(a1-a0+.42)/nb
            for b in range(nb):
                y=a0+b*pa;q=[o_+e*x+h*z for x,z in((-1.05,y),(1.05,y),(1.05,y+pa*.5),(-1.05,y+pa*.5))]
                if all(en(x) for x in q):plano_(o,q,BL,ot);nz+=1
            for sg in(1,-1): # linea de detencion, en el carril que llega
                q=[o_+e*x*sg+h*z*-sg for x,z in((1.55,.18),(1.80,.18),(1.80,(a1 if sg<0 else -a0)-.05),(1.55,(a1 if sg<0 else -a0)-.05))]
                if min(an)>1.9 and all(en(x) for x in q):plano_(o,q,BL,ot);nz+=1
    Zb=np.array(Zb) if Zb else np.zeros((0,2))
    for v in S.via: # lineas del centro y tapas
        g,c,n,br,w=v
        if g.length<5 or c in('footway','path','steps','track','cycleway','pedestrian'):continue
        if c in('primary','secondary','tertiary','residential','trunk') and w>=4.3:
            for d in np.arange(2.5,g.length-3.4,2.9):
                p,q=g.interpolate(d),g.interpolate(d+1.3);p,q=np.array([p.x,p.y]),np.array([q.x,q.y]);e=(q-p)/(np.linalg.norm(q-p)+1e-9);h=np.array([-e[1],e[0]])*.075;m=(p+q)/2
                if len(Zb) and ((Zb-m)**2).sum(1).min()<5.2 or not all(en(x) for x in(p,q,m+h*26,m-h*26)):continue
                plano_(o,[p-h,q-h,q+h,p+h],BL,otra(*m));nz+=1
        for d in np.arange(6.,g.length-3.,17.):
            p=g.interpolate(d);r_=hh((p.x,p.y));p=np.array([p.x+(r_-.5)*w*.5,p.y+((r_*7)%1-.5)*w*.5])
            if r_>.62 or not en(p):continue
            ot=otra(*p);A=[p+np.array([np.cos(a),np.sin(a)])*.40 for a in np.arange(8)*np.pi/4];B=[p+(x-p)*.78 for x in A]
            for k in(0,2,4,6):plano_(o,[p,B[k],B[(k+1)%8],B[(k+2)%8]],OS,ot,2/64.)
            for k in range(8):plano_(o,[B[k],A[k],A[(k+1)%8],B[(k+1)%8]],(118,112,116),ot,2/64.)
            nz+=12
    o.an=(0.,)*5;print('bordillos',n0,'pintura',nz)
