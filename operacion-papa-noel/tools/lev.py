"""Constructor de escenarios: geometria con materiales + UV2, luces, colisiones y horneado (directa + rebote) con Embree."""
import numpy as np,json,os,math,time
from PIL import Image
from shapely.geometry import Polygon,box as sbox,Point,LineString
from shapely.ops import unary_union,triangulate
from shapely import constrained_delaunay_triangles
from scipy.ndimage import gaussian_filter
from glb import GLB
TEX=os.environ.get('TEX','/opt/w/tex')
V=lambda *a:np.array(a,float)
hx=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)])/255.
def lin(c): return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
TILE=dict(stucco=4,stone=3.4,cobble=1.7,asphalt=6,sidewalk=2.2,plaza=3.6,wood=1.6,corrug=2.6,metal=2,grass=3.5,sand=5,roof=2.4,snow=4,dark=4.4,bark=1.2,water=9,flat=1)
EMI={'stain','bulb','shop','window','sign','glow','lamp'};NOLM={'bulb','glow','lamp'}
_alb={}
def albedo(m):
    if m not in _alb:
        f=f'{TEX}/{m}_a.png';_alb[m]=lin(np.array(Image.open(f).convert('RGB').resize((1,1),Image.BOX))[0,0]/255.) if os.path.exists(f) else np.ones(3)*.8
    return _alb[m]
class Lev:
    def __init__(s,name,D=11.,LM=2048):
        s.name=name;s.D=D;s.LM=LM;s.q=[];s.lights=[];s.sol=[];s.props=[];s.meta={};s.dens=1.;s.occ=True
        s.sky=V(.02,.03,.07);s.sky2=V(.05,.05,.09);s.tris=0
    # --- primitivas: cada carta es una rejilla P[nv,nu,3] con uv, color, material
    def add(s,P,uv,mat,col=(1,1,1),dens=None,occ=None,tex=None,solid=False,flip=False):
        P=np.asarray(P,float);uv=np.asarray(uv,float)
        if flip: P=P[:,::-1];uv=uv[:,::-1]
        c=np.asarray(col,float);c=np.broadcast_to(c,P.shape) if c.ndim<3 else c
        s.q.append(dict(P=P,uv=uv,m=mat,c=c,d=s.dens if dens is None else dens,o=s.occ if occ is None else occ));s.tris+=(P.shape[0]-1)*(P.shape[1]-1)*2
        if solid: s.sol.append(P)
    def quad(s,a,b,c,d,mat,col=(1,1,1),uv=None,off=(0,0),**k):
        """a-b abajo, d-c arriba (antihorario visto de frente)"""
        a,b,c,d=map(lambda p:np.asarray(p,float),(a,b,c,d))
        if uv is None:
            t=TILE.get(mat,1);w=np.linalg.norm(b-a)/t;h=np.linalg.norm(d-a)/t;uv=(off[0],off[1],off[0]+w,off[1]+h);uv=[[(uv[0],-uv[1]),(uv[2],-uv[1])],[(uv[0],-uv[3]),(uv[2],-uv[3])]]
        elif len(np.shape(uv))==1: u0,v0,u1,v1=uv;uv=[[(u0,v1),(u1,v1)],[(u0,v0),(u1,v0)]]
        s.add([[a,b],[d,c]],uv,mat,col,**k)
    def box(s,c,size,mat,col=(1,1,1),yaw=0.,X=None,faces='xXyYzZ',**k):
        """centro c, tamano (sx,sy,sz); yaw rota en Y. faces: que caras"""
        c=np.asarray(c,float);sx,sy,sz=np.asarray(size,float)/2
        if X is None: X=V(math.cos(yaw),0,-math.sin(yaw))
        X=np.asarray(X,float);Y=V(0,1,0);Z=np.cross(X,Y);p=lambda i,j,l:c+X*sx*i+Y*sy*j+Z*sz*l
        F=dict(Z=((-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)),z=((1,-1,-1),(-1,-1,-1),(-1,1,-1),(1,1,-1)),X=((1,-1,1),(1,-1,-1),(1,1,-1),(1,1,1)),x=((-1,-1,-1),(-1,-1,1),(-1,1,1),(-1,1,-1)),Y=((-1,1,1),(1,1,1),(1,1,-1),(-1,1,-1)),y=((-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1)))
        for f in faces: s.quad(*[p(*q) for q in F[f]],mat,col,**k)
    def solidbox(s,c,size,yaw=0.):
        s.meta.setdefault('boxes',[]).append([round(float(x),3) for x in (*c,*size,yaw)])
    def lathe(s,c,prof,mat,col=(1,1,1),n=12,us=1.,vs=1.,cap=True,ax=None,**k):
        """prof: [(r,y)...] de abajo a arriba"""
        th=np.linspace(0,2*np.pi,n+1);pr=np.asarray(prof,float);c=np.asarray(c,float)
        P=np.stack([np.outer(pr[:,0],np.cos(th)),np.repeat(pr[:,1:2],n+1,1),-np.outer(pr[:,0],np.sin(th))],-1)
        if ax is not None: P=P@np.asarray(ax,float)
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))];R=pr[:,0].max();uv=np.stack(np.broadcast_arrays(th[None]*R*us/TILE.get(mat,1),-L[:,None]*vs/TILE.get(mat,1)),-1);s.add(P+c,uv,mat,col,**k)
    def ball(s,c,r,mat,col=(1,1,1),n=12,m=7,sq=1.,**k):
        a=np.linspace(-np.pi/2,np.pi/2,m);s.lathe(c,np.c_[np.cos(a)*r+1e-5,np.sin(a)*r*sq],mat,col,n,**k)
    def tube(s,pts,r,mat,col=(1,1,1),n=6,**k):
        P=np.asarray(pts,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;r=np.broadcast_to(r,len(P));u=np.cross(T,V(0,1,0));bad=np.linalg.norm(u,axis=1)<.1;u[bad]=np.cross(T[bad],V(1,0,0));u/=np.linalg.norm(u,axis=1,keepdims=True)
        for i in range(1,len(u)):
            if u[i]@u[i-1]<0:u[i]*=-1
        v=np.cross(T,u);th=np.linspace(0,2*np.pi,n+1);Q=P[:,None]+r[:,None,None]*(np.cos(th)[None,:,None]*u[:,None]+np.sin(th)[None,:,None]*v[:,None]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];t=TILE.get(mat,1);uv=np.stack(np.broadcast_arrays(th[None]*r.max()/t,-L[:,None]/t),-1);s.add(Q,uv,mat,col,**k)
    def bulbs(s,pts,cols,r=.045):
        """bombillas de navidad: octaedros emisivos; cols indice de paleta (lista rgb)"""
        for i,p in enumerate(pts):
            c=cols[i%len(cols)];a=[-np.pi/2,0,np.pi/2];ph=(i*.37)%1
            th=np.linspace(0,2*np.pi,5);P=np.stack([np.outer(np.cos(a)*r+1e-5,np.cos(th)),np.repeat(np.sin(a)[:,None]*r,5,1),-np.outer(np.cos(a)*r+1e-5,np.sin(th))],-1)+p
            s.add(P,np.full((3,5,2),ph),'bulb',c,occ=False)
    def light(s,p,col,I,R=9.,size=.25,dir=None,ang=None,rt=True,shadow=True):
        s.lights.append(dict(p=np.asarray(p,float),c=np.asarray(col,float)*I,R=R,s=size,d=None if dir is None else np.asarray(dir,float)/np.linalg.norm(dir),a=ang,rt=rt,sh=shadow))
    def poly(s,g,y,mat,col=(1,1,1),flat=True,dens=None,occ=None,solid=False,tile=None):
        """poligono horizontal (coord x,z)"""
        t=tile or TILE.get(mat,1)
        for p in (getattr(g,'geoms',None) or [g]):
            if p.is_empty or p.geom_type!='Polygon' or p.area<.02: continue
            s.q.append(dict(poly=p,y=y,m=mat,c=np.asarray(col,float),t=t,d=s.dens if dens is None else dens,o=s.occ if occ is None else occ))
    def prism(s,g,y0,y1,mat,col=(1,1,1),top=None,topcol=None,**k):
        for p in (getattr(g,'geoms',None) or [g]):
            if p.is_empty or p.geom_type!='Polygon': continue
            for r in [p.exterior]+list(p.interiors):
                c=np.array(r.coords);
                if not r.is_ccw^(r is not p.exterior): c=c[::-1]
                a=0
                for i in range(len(c)-1):
                    A,B=c[i],c[i+1];l=np.hypot(*(B-A))
                    if l>.02: s.quad((B[0],y0,B[1]),(A[0],y0,A[1]),(A[0],y1,A[1]),(B[0],y1,B[1]),mat,col,off=(-a-l,y0),**k)
                    a+=l
            s.poly(p,y1,top or mat,col if topcol is None else topcol)
    # --- empaquetado, horneado, exportacion
    def build(s,out,rays=40,workers=4,fast=False):
        t0=time.time();LM=s.LM;G=[];rects=[]
        for q in s.q:
            if 'poly' in q:
                p=q['poly'];x0,z0,x1,z1=p.bounds;tri=[np.array(t.exterior.coords)[:3] for t in constrained_delaunay_triangles(p).geoms]
                if not tri: continue
                T=np.array(tri);cr=(T[:,1,0]-T[:,0,0])*(T[:,2,1]-T[:,0,1])-(T[:,1,1]-T[:,0,1])*(T[:,2,0]-T[:,0,0]);T[cr>0]=T[cr>0][:,::-1]
                xy=T.reshape(-1,2);u,inv=np.unique(np.round(xy,4),axis=0,return_inverse=True);inv=inv.ravel();P=np.c_[u[:,0],np.full(len(u),q['y']),u[:,1]]
                w,h=x1-x0,z1-z0;W=max(2,int(math.ceil(w*s.D*q['d'])));H=max(2,int(math.ceil(h*s.D*q['d'])));fr=np.c_[(u[:,0]-x0)/max(w,1e-6),(u[:,1]-z0)/max(h,1e-6)]
                G.append(dict(P=P,N=np.tile(V(0,1,0),(len(u),1)),uv=u/q['t'],fr=fr,tri=inv.reshape(-1,3),c=np.tile(q['c'],(len(u),1)),W=W,H=H,m=q['m'],o=q['o'],kind=1,cor=np.array([[(x0,q['y'],z0),(x1,q['y'],z0)],[(x0,q['y'],z1),(x1,q['y'],z1)]]),poly=p))
            else:
                P=q['P'];nv,nu=P.shape[:2];lm=q['m'] not in NOLM
                if nv==2 and nu==2:
                    w=max(np.linalg.norm(P[0,1]-P[0,0]),np.linalg.norm(P[1,1]-P[1,0]));h=max(np.linalg.norm(P[1,0]-P[0,0]),np.linalg.norm(P[1,1]-P[0,1]));n=np.cross(P[0,1]-P[0,0],P[1,0]-P[0,0])
                    if np.linalg.norm(n)<1e-12: n=np.cross(P[1,1]-P[0,1],P[1,1]-P[1,0])
                    n/=np.linalg.norm(n)+1e-12;N=np.tile(n,(4,1));W=max(2,int(round(w*s.D*q['d'])));H=max(2,int(round(h*s.D*q['d'])));kind=0
                else:
                    du=np.gradient(P,axis=1);dv=np.gradient(P,axis=0)
                    if np.allclose(P[:,0],P[:,-1],atol=1e-4): du[:,0]=du[:,-1]=P[:,1]-P[:,-2]
                    N=np.cross(du,dv);l=np.linalg.norm(N,axis=-1,keepdims=True)
                    for r in(0,-1):
                        if l[r].max()<1e-7: k=1 if r==0 else -2;v=(P[r,0]-P[k].mean(0));v=v/(np.linalg.norm(v)+1e-9);N[r]=v;l[r]=1
                    N=(N/np.maximum(l,1e-12)).reshape(-1,3);W,H=nu,nv;kind=2
                W=min(W,LM//2);H=min(H,LM//2);i=np.arange(nv*nu).reshape(nv,nu);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();tri=np.r_[np.c_[a,b,c],np.c_[a,c,d]]
                Pf=P.reshape(-1,3);e=np.linalg.norm(np.cross(Pf[tri[:,1]]-Pf[tri[:,0]],Pf[tri[:,2]]-Pf[tri[:,0]]),axis=1);tri=tri[e>1e-9]
                fr=np.stack(np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv)),-1).reshape(-1,2)
                G.append(dict(P=Pf,N=N,uv=q['uv'].reshape(-1,2),fr=fr,tri=tri,c=q['c'].reshape(-1,3),W=W if lm else 0,H=H if lm else 0,m=q['m'],o=q['o'],kind=kind,cor=P if kind==0 else None))
        # estanterias
        area=sum(g['W']*g['H'] for g in G);sc=1.
        while True:
            for g in G: g['w']=0 if not g['W'] else (g['W'] if g['kind']==2 else max(2,int(g['W']*sc)));g['h']=0 if not g['H'] else (g['H'] if g['kind']==2 else max(2,int(g['H']*sc)))
            od=sorted([g for g in G if g['w']],key=lambda g:(-g['h'],-g['w']));x=y=r=0
            for g in od:
                if x+g['w']>LM: x=0;y+=r;r=0
                if x==0: r=g['h']
                g['x'],g['y']=x,y;x+=g['w']
            if y+r<=LM: break
            sc*=min(.97,math.sqrt(LM/(y+r))*1.005)
        # texeles
        Pt=[];Nt=[];ix=[];Al=[];Em=[];cid=[]
        em=np.zeros((LM,LM,3),np.float32);alb=np.zeros((LM,LM,3),np.float32);emt={k:lin(np.array(Image.open(f"{TEX}/{f}").convert('RGB'))/255.) for k,f in(('shop','shop_a.png'),('window','window_e.png'),('sign','sign_a.png'),('stain','stain_e.png'))}
        for g in od:
            w,h=g['w'],g['h'];fx,fy=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h))
            if g['kind']<2:
                C=g['cor'];p=C[0,0]*((1-fx)*(1-fy))[...,None]+C[0,1]*(fx*(1-fy))[...,None]+C[1,0]*((1-fx)*fy)[...,None]+C[1,1]*(fx*fy)[...,None];n=np.broadcast_to(g['N'][0],p.shape);cc=np.broadcast_to(g['c'].mean(0),p.shape)
                p=p-(p-p.mean((0,1)))*np.minimum(.04/np.maximum(np.abs(C.reshape(-1,3)-p.mean((0,1))).max(0),.05),.3)
            else: p=g['P'].reshape(h,w,3);n=g['N'].reshape(h,w,3);cc=g['c'].reshape(h,w,3)
            sl=np.s_[g['y']:g['y']+h,g['x']:g['x']+w];alb[sl]=albedo(g['m'])*lin(np.clip(cc,0,1))
            if g['m'] in emt:
                u=g['uv'].reshape(-1,2);T=emt[g['m']];uu=u[0,0]+(u[1,0]-u[0,0])*fx;vv=u[0,1]+(u[2,1]-u[0,1])*fy;em[sl]=T[(vv%1*T.shape[0]).astype(int)%T.shape[0],(uu%1*T.shape[1]).astype(int)%T.shape[1]]*cc*dict(shop=2.2,window=1.6,sign=.9,stain=1.2)[g['m']]
            Pt.append(p.reshape(-1,3));Nt.append(n.reshape(-1,3));yy,xx=np.mgrid[g['y']:g['y']+h,g['x']:g['x']+w];ix.append((yy*LM+xx).ravel())
        Pt=np.concatenate(Pt);Nt=np.concatenate(Nt);ix=np.concatenate(ix);Pt=Pt+Nt*.02
        for g in G:
            if g['w']: g['uv2']=(np.array([g['x'],g['y']])+.5+g['fr']*(np.array([g['w'],g['h']])-1))/LM
            else: g['uv2']=np.zeros((len(g['P']),2))
        print(s.name,'cartas',len(G),'tris',sum(len(g['tri']) for g in G),'texeles',len(Pt),'esc',round(sc,2),'luces',len(s.lights),round(time.time()-t0,1),flush=True)
        L,Dr=bake(s,G,Pt,Nt,ix,alb,em,LM,rays,workers);
        for g in od: # suavizado por carta
            if g['kind']<2 and g['w']>3 and g['h']>3:
                sl=np.s_[g['y']:g['y']+g['h'],g['x']:g['x']+g['w']];sg=(1.0,1.0,0);L[sl]=gaussian_filter(L[sl],sg,mode='nearest');Dr[sl]=gaussian_filter(Dr[sl],(1.5,1.5,0),mode='nearest')
        print(s.name,'horneado',round(time.time()-t0,1),flush=True)
        os.makedirs(out,exist_ok=True);r=np.random.default_rng(0).random((LM,LM,1))-.5
        Image.fromarray(np.clip(np.sqrt(np.clip(L/6.,0,1))*255+.5+r,0,255).astype(np.uint8)).save(f'{out}/{s.name}_lm.png')
        d=Dr/np.maximum(np.linalg.norm(Dr,axis=-1,keepdims=True),1e-6);Image.fromarray(np.clip((d*.5+.5)*255,0,255).astype(np.uint8)).resize((LM//2,LM//2),Image.BOX).save(f'{out}/{s.name}_ld.png')
        s.export(G,out);print(s.name,'fin',round(time.time()-t0,1),flush=True)
    def export(s,G,out,CH=26.):
        from collections import defaultdict
        B=defaultdict(list)
        for g in G: B[(g['m'],int(math.floor(g['P'][:,0].mean()/CH)))].append(g)
        o=GLB();mats={};ch=defaultdict(list)
        for (m,c),L in sorted(B.items()):
            n=0;T=[]
            for g in L: T.append(g['tri']+n);n+=len(g['P'])
            cat=lambda k:np.concatenate([g[k] for g in L])
            if m not in mats: mats[m]=o.material(name=m,pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,1]))
            col=cat('c');e=(np.abs(col).max(1,keepdims=True));col=np.c_[np.clip(col,0,1),np.ones(len(col))]
            ch[c].append(o.prim(cat('P'),cat('N'),cat('uv'),np.concatenate(T),mats[m],color=col,uv2=cat('uv2')))
        ns=[]
        for c,ps in sorted(ch.items()):
            for p in ps: o.j['meshes'].append(dict(name=f'c{c}_{o.j["materials"][p["material"]]["name"]}',primitives=[p]));ns.append(o.node(name=o.j['meshes'][-1]['name'],mesh=len(o.j['meshes'])-1))
        o.j['scenes'][0]['nodes']=ns;o.save(f'{out}/{s.name}.glb')
        m=s.meta;m['lights']=[dict(p=[round(float(x),2) for x in l['p']],c=[round(float(x),3) for x in l['c']],r=l['R']) for l in s.lights if l['rt']];m['props']=s.props;json.dump(m,open(f'{out}/{s.name}.json','w'),separators=(',',':'),ensure_ascii=False)
# --- horneado
def _scene(tri):
    from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
    sc=rs.EmbreeScene();TriangleMesh(sc,tri.astype(np.float32));return sc
def _hash(n,k): return (np.sin(np.arange(n)*12.9898+k*78.233)*43758.5453)%1
def _direct(a):
    P,N,Ls,sc,seed=a;L=np.zeros((len(P),3),np.float32);D=np.zeros((len(P),3),np.float32);rg=np.random.default_rng(seed)
    for l in Ls:
        d=l['p']-P;q=(d*d).sum(1);k=np.nonzero(q<l['R']**2)[0]
        if not len(k): continue
        j=rg.normal(size=(len(k),3))*l['s'];d=d[k]+j;q=(d*d).sum(1);r=np.sqrt(q);dn=d/r[:,None];c=(dn*N[k]).sum(1);f=np.clip(c,0,1)/(q+.12)*np.clip(1-(q/l['R']**2)**2,0,1)**2
        if l['d'] is not None: f=f*np.clip((-(dn@l['d'])-l['a'])/(1-l['a'])*2.5,0,1)
        h=f*l['c'].max()>.0015;k=k[h];f=f[h];dn=dn[h];r=r[h]
        if not len(k): continue
        if l['sh']:
            t=sc.run(P[k].astype(np.float32),dn.astype(np.float32),dists=(r*.97).astype(np.float32),query='OCCLUDED');vis=np.asarray(t)!=0;k=k[vis];f=f[vis];dn=dn[vis]
        L[k]+=f[:,None]*l['c'];D[k]+=dn*(f*l['c'].sum())[:,None]
    return L,D
def _gather(a):
    P,N,sc,pid2,tab,sky,sky2,rays,seed=a;n=len(P);rg=np.random.default_rng(seed);L=np.zeros((n,3),np.float32);D=np.zeros((n,3),np.float32)
    s=np.where(N[:,2]>=0,1.,-1.);A=-1/(s+N[:,2]);B=N[:,0]*N[:,1]*A;T=np.stack([1+s*N[:,0]**2*A,s*B,-s*N[:,0]],1);U=np.stack([B,s+N[:,1]**2*A,-N[:,1]],1)
    o=rg.random((n,2))
    for i in range(rays):
        u=(o[:,0]+i*.6180339887)%1;v=(i+o[:,1])/rays;r=np.sqrt(v);ph=2*np.pi*u;d=T*(r*np.cos(ph))[:,None]+U*(r*np.sin(ph))[:,None]+N*np.sqrt(1-v)[:,None]
        h=sc.run(P.astype(np.float32),d.astype(np.float32),query='INTERSECT',output=1);p=h['primID'];m=p>=0;c=np.empty((n,3),np.float32);t=np.clip(d[~m,1],0,1)[:,None];c[~m]=sky2*(1-t)+sky*t
        if m.any():
            pm=p[m];uv=pid2[pm];w=np.stack([1-h['u'][m]-h['v'][m],h['u'][m],h['v'][m]],1);q=(uv*w[...,None]).sum(1);LM=tab.shape[0];xi=np.clip((q*LM).astype(int),0,LM-1);cc=tab[xi[:,1],xi[:,0]];back=(h['Ng'][m]*d[m]).sum(1)>0;cc=np.where((uv[:,0,0]<=0)[:,None],0,cc);c[m]=cc
        L+=c;D+=d*c.sum(1)[:,None]
    return L/rays,D/rays*2
def bake(s,G,P,N,ix,alb,em,LM,rays,workers):
    from multiprocessing import Pool
    T=[];U2=[]
    for g in G:
        if g['o'] and g['w']: T.append(g['P'][g['tri']]);U2.append(g['uv2'][g['tri']])
    T=np.concatenate(T);U2=np.concatenate(U2).astype(np.float32);n=len(P);ck=np.array_split(np.arange(n),max(workers*6,1));global _W;_W=dict(P=P.astype(np.float32),N=N.astype(np.float32),T=T,L=s.lights,U=U2,sky=s.sky,sky2=s.sky2,rays=rays)
    with Pool(workers) as p: R=p.map(_wd,[(c[0],c[-1]+1,i) for i,c in enumerate(ck)])
    Ld=np.concatenate([r[0] for r in R]);Dd=np.concatenate([r[1] for r in R]);tab=np.zeros((LM*LM,3),np.float32);tab[ix]=Ld;tab=tab.reshape(LM,LM,3)*alb+em
    tot=Ld;_W['tab']=tab
    with Pool(workers) as p: R=p.map(_wg,[(c[0],c[-1]+1,i) for i,c in enumerate(ck)])
    Li=np.concatenate([r[0] for r in R]);Di=np.concatenate([r[1] for r in R]);L=np.zeros((LM*LM,3),np.float32);D=np.zeros((LM*LM,3),np.float32);L[ix]=(Ld+Li*1.35);D[ix]=Dd+Di+N*.02;return L.reshape(LM,LM,3),D.reshape(LM,LM,3)
_S={}
def _sc():
    if 's' not in _S: _S['s']=_scene(_W['T'])
    return _S['s']
def _wd(a): i,j,k=a;L=0;D=0;R=[_direct((_W['P'][i:j],_W['N'][i:j],_W['L'],_sc(),k*10+q)) for q in range(3)];return sum(r[0] for r in R)/3,sum(r[1] for r in R)/3
def _wg(a): i,j,k=a;return _gather((_W['P'][i:j],_W['N'][i:j],_sc(),_W['U'],_W['tab'],_W['sky'],_W['sky2'],_W['rays'],k))
