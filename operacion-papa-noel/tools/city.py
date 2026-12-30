"""Ciudad: fachadas modernistas, mobiliario urbano y decoracion navidena sobre cartografia real."""
import numpy as np,math
from lev import *
import geo
from shapely.affinity import affine_transform
XM=[(1,.16,.10),(.15,1,.25),(1,.78,.25),(.2,.45,1),(1,.35,.8)];GOLD=[(1,.72,.32)];ICE=[(.55,.8,1),(1,1,1)];RED=[(1,.12,.06)];GRN=[(.2,1,.35)]
WARM=(1,.70,.40);PAL=['f0dfb8','e8c79a','f2e6d0','d9e4e2','e9b8a0','cfdcc4','f4efe6','e3cfa4','c9d6e6','e6a98c','f0d9a0','dcc6d0']
SHOPN=16
def frame(o,e):
    a=math.atan2(e[1]-o[1],e[0]-o[0]);c,s=math.cos(a),math.sin(a);return [c,s,-s,c,-(c*o[0]+s*o[1]),s*o[0]-c*o[1]]
class City(Lev):
    def __init__(s,name,F=None,L=150,W=7,seed=1,**k):
        super().__init__(name,**k);s.F=F;s.Lx=L;s.W=W;s.r=np.random.default_rng(seed);s.meta.update(len=L,w=W);s.fp=[]
    def layer(s,k,zr=70,xp=45):
        bb=sbox(-xp,-zr,s.Lx+xp,zr);o=[]
        for r in geo.L(k):
            g=affine_transform(r['g'],s.F)
            if g.intersects(bb): o.append(dict(r,g=g))
        return o
    # ---- suelos
    def ground(s,parts,x0=-40,x1=None,z=60,near=15):
        """parts: [(geom,mat,color)] por prioridad; el ultimo rellena todo"""
        x1=x1 or s.Lx+40;used=None
        for g,m,c in parts:
            g=(g if g is not None else sbox(x0,-z,x1,z)).intersection(sbox(x0,-z,x1,z));g=g if used is None else g.difference(used);used=g if used is None else unary_union([used,g])
            for i in range(int(math.ceil((x1-x0)/36))):
                a=x0+i*36;s.poly(g.intersection(sbox(a,-near,min(a+36,x1),near)),0,m,c,dens=1.25)
                for zz in((-z,-near),(near,z)): s.poly(g.intersection(sbox(a,zz[0],min(a+36,x1),zz[1])),0,m,c,dens=.4)
    def roads(s,w=7.,names=None,skip=('footway','steps','path','pedestrian','cycleway','track')):
        R=[r['g'].buffer((w if r['class'] not in('service','living_street') else 4)/2,cap_style='flat') for r in s.layer('segment') if r['g'].geom_type=='LineString' and r['class'] not in skip and (names is None or r['n'] in names)]
        return unary_union(R) if R else sbox(0,0,.01,.01)
    # ---- edificios reales
    def city(s,zr=62,keep=None,floors=(3,5),pal=PAL,style='modern',shops=True,over={},skip=(),near=36,garl=.6,corr=None,gate=1.5):
        corr=corr or sbox(-30,-s.W-gate,s.Lx+30,s.W+gate);B=[]
        for r in s.layer('building',zr):
            g=r['g'].difference(corr);
            for p in getattr(g,'geoms',[g]):
                if p.geom_type=='Polygon' and p.area>14: B.append((p.simplify(.4),r))
        s.fp=[b for b,_ in B]
        for i,(p,r) in enumerate(B):
            if r['n'] in skip: continue
            rg=np.random.default_rng(int(abs(p.centroid.x*37+p.centroid.y*91))%99991);o=dict(over.get(r['n'],{}));nf=o.get('floors') or int(r['num_floors'] or 0) or int(rg.integers(floors[0],floors[1]+1));nf=min(nf,9)
            if p.area<45 and 'floors' not in o:nf=1
            H=o.get('h') or (4.4+3.45*(nf-1)+.5);col=hx(o.get('col') or pal[rg.integers(0,len(pal))]);s.building(p,H,nf,col,o.get('style',style),rg,shops and o.get('shops',True),near,garl,i)
            if 'fn' in o: o['fn'](s,p,H)
    def building(s,p,H,nf,col,style,rg,shops,near,garl,i):
        c=np.array(p.exterior.coords);c=c if p.exterior.is_ccw else c[::-1];others=[b for j,b in enumerate(s.fp) if j!=i and b.distance(p)<40];trim=np.clip(col*.5+.55,0,1);det=0
        for k in range(len(c)-1):
            A,B=c[k+1],c[k];l=math.hypot(*(B-A));  # orden para normal exterior
            if l<.05: continue
            d=(B-A)/l;n=V(d[1],-d[0]);n=-n if p.contains(Point(*((A+B)/2+n*.05))) else n
            if np.cross(np.r_[d,0],np.r_[n,0])[2]<0: A,B=B,A;d=-d
            M=(A+B)/2;q=V(np.clip(M[0],0,s.Lx),np.clip(M[1],-s.W+1,s.W-1));v=q-M;dist=math.hypot(*v);vis=(v@n)/max(dist,.1)>.12 and dist<near
            if vis:
                ln=LineString([M+n*.4,q]);vis=not any(ln.intersects(o) for o in others) or dist<14
            touch=any(o.contains(Point(*(M+n*.3))) for o in others)
            if touch: 
                s.quad((A[0],0,A[1]),(B[0],0,B[1]),(B[0],H,B[1]),(A[0],H,A[1]),'stucco',col*.8,dens=.15);continue
            if vis and l>2.2: s.facade(A,B,n,H,nf,col,trim,style,rg,shops,garl);det+=1
            else: s.plain(A,B,n,H,nf,col,l if dist<70 else 0,rg)
        s.poly(p,H,'roof' if style=='casa' and p.area<400 else 'stucco',col*.55,dens=.12);s.prism(p,H-.01,H+.02,'stucco',col,dens=.1) if 0 else None
    def plain(s,A,B,n,H,nf,col,l,rg):
        s.quad((A[0],0,A[1]),(B[0],0,B[1]),(B[0],H,B[1]),(A[0],H,A[1]),'stucco',col*.9,dens=.3)
        d=(B-A)/max(np.hypot(*(B-A)),1e-6);m=int(l/3.4)
        for f in range(1,nf):
            for j in range(m):
                q=A+d*(l*(j+.5)/m)+n*.03;y=4.4+3.45*(f-1)+.6;k=rg.integers(0,16);u,v=(k%4)/4,(k//4)/4;s.quad((*(q-d*.6)[:1],y,(q-d*.6)[1]),((q+d*.6)[0],y,(q+d*.6)[1]),((q+d*.6)[0],y+1.9,(q+d*.6)[1]),((q-d*.6)[0],y+1.9,(q-d*.6)[1]),'window',(.8,)*3,uv=(u,v,u+.25,v+.25),dens=.1)
    def facade(s,A,B,n,H,nf,col,trim,style,rg,shops,garl):
        l=math.hypot(*(B-A));d=(B-A)/l;D=V(d[0],0,d[1]);N=V(n[0],0,n[1]);O=V(A[0],0,A[1]);U=V(0,1,0);P=lambda x,y,z=0.:O+D*x+U*y+N*z
        def bx(x0,x1,y0,y1,z0,z1,mat='stucco',c=trim,f='xXyYZ',**k): s.box((P(x0,y0)+P(x1,y1))/2+N*(z0+z1)/2,(x1-x0,y1-y0,z1-z0),mat,c,X=D,faces=f,**k)
        def pane(x0,x1,y0,y1,z,mat,uv,c=(1,1,1),**k): s.quad(P(x0,y0,z),P(x1,y0,z),P(x1,y1,z),P(x0,y1,z),mat,c,uv=uv,**k)
        g0=4.4 if nf>1 else H;s.quad(P(0,0),P(l,0),P(l,H),P(0,H),'stucco',col);nb=max(1,int(round(l/3.3)));w=l/nb;pal=style=='palacio';casa=style=='casa'
        bx(0,l,0,.55,0,.10,'stone',(.75,.72,.70),'xXYZ')
        # planta baja
        for j in range(nb):
            x=(j+.5)*w;sh=shops and w>2.4 and rg.random()<.78
            if sh:
                k=int(rg.integers(0,8));u,v=(k%4)/4,(k//4)/2;h=w*.42;pane(x-h,x+h,.55,2.95,.04,'shop',(u,v,u+.25,v+.5));fc=hx(['3a1f16','1f3328','24262c','5a1a1a','2a3550','6a4a26'][k%6])
                bx(x-h-.12,x-h,.0,3.05,0,.20,'wood',fc,'xXZ');bx(x+h,x+h+.12,.0,3.05,0,.20,'wood',fc,'xXZ');bx(x-h-.12,x+h+.12,2.95,3.05,0,.20,'wood',fc,'yZY');bx(x-h,x+h,.45,.57,0,.22,'wood',fc,'YZ');bx(x-.04,x+.04,.57,2.95,.02,.10,'wood',fc,'xXZ')
                t=int(rg.integers(0,SHOPN));sw=min(h,2.);bx(x-sw,x+sw,3.10,3.10+sw*.33,0,.12,'wood',fc,'xXyY');pane(x-sw,x+sw,3.10,3.10+sw*.33,.125,'sign',(0,t/24,1,(t+1)/24))
                if rg.random()<.45:
                    ac=[hx('b3202a'),hx('1f6a45'),hx('24408a'),hx('c98a1e')][int(rg.integers(0,4))];m=max(4,int(2*h/.35))
                    for q in range(m): a,b=x-h+2*h*q/m,x-h+2*h*(q+1)/m;cc=ac if q%2 else hx('efe8dc');s.quad(P(a,2.55,1.15),P(b,2.55,1.15),P(b,3.08,.13),P(a,3.08,.13),'flat',cc,dens=.5);s.quad(P(a,2.38,1.15),P(b,2.38,1.15),P(b,2.55,1.15),P(a,2.55,1.15),'flat',cc,dens=.5)
                bl=hx('ffd9a0') if k not in(2,4,6) else hx('c8b0ff' if k==6 else 'dfe8ff');s.light(P(x,1.7,.9),bl,2.6,7,.5)
            else:
                dc=hx(['4a2c18','274034','5a2020','333a44'][int(rg.integers(0,4))]);bx(x-.72,x+.72,0,2.65,0,.06,'wood',dc,'xXYZ');bx(x-.9,x-.72,0,2.8,0,.14,f='xXZY');bx(x+.72,x+.9,0,2.8,0,.14,f='xXZY');bx(x-1.0,x+1.0,2.8,3.0,0,.20);k=int(rg.integers(0,16));pane(x-.6,x+.6,2.1,2.6,.07,'window',((k%4)/4,(k//4)/4,(k%4)/4+.25,(k//4)/4+.12))
                # corona navidena
                th=np.linspace(0,2*np.pi,11);s.tube([P(x+np.cos(t)*.30,1.65+np.sin(t)*.30,.12) for t in th],.075,'fir',(1,1,1),5,occ=False);s.bulbs([P(x+np.cos(t)*.30,1.65+np.sin(t)*.30,.20) for t in th[:-1]],XM,.028)
        if nf>1: bx(0,l,g0-.42,g0-.22,0,.16);bx(0,l,g0-.22,g0-.05,0,.26)
        mir=int(rg.integers(0,nb)) if style=='modern' and nb>1 and rg.random()<.7 else -1;fh=(H-.5-g0)/max(nf-1,1);arch=rg.random()<.5;ht=min(2.35,fh-.75)
        for f in range(1,nf):
            y=g0+(f-1)*fh
            for j in range(nb):
                x=(j+.5)*w;k=int(rg.integers(0,16));uv=((k%4)/4+.01,(k//4)/4,(k%4)/4+.24,(k//4)/4+.25);ww=min(.62,w*.27);bal=(not casa and (f==1 or rg.random()<.55)) or (casa and rg.random()<.3)
                if pal: ww=.75;bal=f==1
                if j==mir: # mirador acristalado
                    a,b=x-1.25,x+1.25;bx(a,b,y-.05,y+.55,0,.85,f='xXyZ');bx(a,b,y+fh-.42,y+fh-.05,0,.90)
                    for q in range(3): qa=a+2.5*q/3;pane(qa+.07,qa+2.5/3-.07,y+.55,y+fh-.42,.80,'window',(uv[0]+.08*q,uv[1],uv[0]+.08*q+.07,uv[3]));bx(qa-.03+(.03 if q==0 else 0),qa+.07,y+.55,y+fh-.42,.70,.85,f='xXZ')
                    bx(b-.07,b,y+.55,y+fh-.42,.70,.85,f='xXZ')
                    for xs,fl in((a,0),(b,1)):
                        pa,pb=(P(xs,y+.55,0),P(xs,y+.55,.8));pa,pb=(pa,pb) if fl==0 else (pb,pa);s.quad(pa,pb,pb+U*(fh-.97),pa+U*(fh-.97),'window',uv=uv)
                    if f==nf-1: s.quad(P(a,y+fh-.05,.9),P(b,y+fh-.05,.9),P(b-.3,y+fh+.4,0),P(a+.3,y+fh+.4,0),'roof')
                    continue
                y0=y+(.08 if bal else .75);h1=y+.08+ht;pane(x-ww,x+ww,y0,h1,.03,'window',uv);wf=hx('efece4') if not casa else hx('6a4a30')
                bx(x-.035,x+.035,y0,h1,.03,.08,'flat',wf,'xXZ',dens=.5);bx(x-ww,x+ww,y0+(h1-y0)*.62,y0+(h1-y0)*.62+.06,.03,.08,'flat',wf,'yYZ',dens=.5)
                bx(x-ww-.17,x-ww,y0,h1+.02,0,.13,f='xXZ');bx(x+ww,x+ww+.17,y0,h1+.02,0,.13,f='xXZ');bx(x-ww-.24,x+ww+.24,h1,h1+.20,0,.20)
                if not casa:
                    if arch: th=np.linspace(0,np.pi,9);q=np.array([[P(x-np.cos(t)*(ww+.24)*r_,h1+.20+np.sin(t)*.34*r_,.12) for t in th] for r_ in(0.,1.)]);s.add(q[::-1],np.zeros((2,9,2)),'stucco',trim);s.ball(P(x,h1+.30,.13),.10,'stucco',trim,6,5)
                    else: s.quad(P(x-ww-.2,h1+.2,.15),P(x+ww+.2,h1+.2,.15),P(x+.01,h1+.52,.15),P(x-.01,h1+.52,.15),'stucco',trim)
                if bal:
                    e=ww+.42;bx(x-e,x+e,y-.08,y+.06,0,.72)
                    for sg in(-1,1): bx(x+sg*(e-.25)-.07,x+sg*(e-.25)+.07,y-.42,y-.08,0,.40,f='xXyZ')
                    iu=(0,0,e*2,1);kk=dict(occ=False,dens=.6);pane(x-e+.03,x+e-.03,y+.06,y+1.02,.69,'iron',iu,**kk);s.quad(P(x-e+.03,y+.06,0),P(x-e+.03,y+.06,.69),P(x-e+.03,y+1.02,.69),P(x-e+.03,y+1.02,0),'iron',uv=(0,0,.7,1),**kk);s.quad(P(x+e-.03,y+.06,.69),P(x+e-.03,y+.06,0),P(x+e-.03,y+1.02,0),P(x+e-.03,y+1.02,.69),'iron',uv=(0,0,.7,1),**kk)
                    if rg.random()<garl:
                        t=np.linspace(-e,e,10);cs=[XM,GOLD,ICE][int(rg.integers(0,3))];s.bulbs([P(x+a,y+1.0-.22*(1-abs(np.sin(np.pi*(a/e))))-.02,.78) for a in t],cs,.035);cc=np.mean(cs,0);s.light(P(x,y+.75,1.0),cc,.55,4,.5,rt=False,shadow=False)
                else: bx(x-ww-.24,x+ww+.24,y0-.12,y0,0,.24)
        if pal or style=='modern':
            for x in([j*w for j in range(nb+1)] if pal else [0,l]): a,b=max(0,x-.22),min(l,x+.22);bx(a,b,g0-.05 if nf>1 else 0,H-.35,0,.18 if not pal else .30,f='xXZ')
        for a,b,z in((.42,.22,.22),(.22,.05,.38),(.05,-.12,.50)): bx(0,l,H-a,H-b,0,z)
        if casa: return
        bx(0,l,H+.12,H+1.0,-.25,.05,f='xXYZz',c=col);bx(0,l,H+1.0,H+1.12,-.3,.12,f='xXyYZz')
        if style=='modern' and l>5:
            for x in([l/2] if l<14 else [w*.5,l/2,l-w*.5]):
                R=min(1.7,w*.5);th=np.linspace(0,np.pi,13);
                for z,fl in((.08,0),(-.25,1)): q=np.array([[P(x-np.cos(t)*R*r_,H+1.1+np.sin(t)*1.15*r_,z) for t in th] for r_ in(0.,1.)]);s.add(q[::-1] if not fl else q,np.zeros((2,13,2)),'stucco',trim)
                s.tube([P(x-np.cos(t)*R,H+1.1+np.sin(t)*1.15,-.05) for t in th],.13,'stucco',trim,6);s.ball(P(x,H+2.42,-.05),.22,'stucco',trim,8,6);s.ball(P(x,H+1.5,.08),.28,'stucco',col*.7,10,6)
        if garl>0 and rg.random()<garl:
            m=int(l/.45);cs=[XM,GOLD,ICE,GOLD][int(rg.integers(0,4))];s.bulbs([P(l*(i+.5)/m,H-.62-.20*abs(np.sin(np.pi*(i+.5)/m*nb)),.34) for i in range(m)],cs,.045);cc=np.mean(cs,0)
            for j in range(nb): s.light(P((j+.5)*w,H-.8,.8),cc,1.0,5,.5,rt=False,shadow=False)
    # ---- mobiliario
    def lamp(s,x,z,h=4.6,col=WARM,I=17,globes=3,R=13,wreath=True):
        m='metal';c=(.10,.13,.11);s.lathe((x,0,z),[(.26,0),(.26,.18),(.16,.30),(.12,.8),(.075,1.1),(.06,h-.5),(.09,h-.45),(.05,h-.3)],m,c,10,dens=.5);s.solidbox((x,1.5,z),(.4,3,.4))
        for i in range(globes):
            a=i*2*np.pi/globes;r=.55 if globes>1 else 0;p=V(x+np.cos(a)*r,h,z+np.sin(a)*r)
            if r: s.tube([(x,h-.7,z),(x+np.cos(a)*r*.6,h-.75,z+np.sin(a)*r*.6),(p[0],h-.28,p[2])],.03,m,c,5)
            s.ball(p,.19,'lamp',col,10,7,occ=False);s.lathe(p,[(.12,-.24),(.10,-.17)],m,c,8,occ=False);s.lathe(p,[(.10,.18),(.02,.32)],m,c,8,occ=False)
        s.light((x,h+.05,z),col,I,R,.25);s.glowball((x,h,z),col,1.6)
        if wreath: th=np.linspace(0,2*np.pi,15);s.tube([(x+np.cos(t)*.34,2.6+np.sin(t)*.34,z+.09) for t in th],.08,'fir',(1,1,1),5,occ=False);s.bulbs([(x+np.cos(t)*.34,2.6+np.sin(t)*.34,z+.18) for t in th[:-1:2]],GOLD,.04)
    def glowball(s,p,col,r): s.meta.setdefault('halos',[]).append([round(float(v),2) for v in(*p,*col,r)])
    def arch(s,x,W=None,h=6.2,cols=GOLD,motif=0,pillar=True,I=11.):
        """arco de luces que cruza la calle"""
        W=W or s.W+1.;c=np.array(cols);pts=[]
        t=np.linspace(-1,1,46)
        for hh,k in((h,1.1),(h-.7,.75)): pts+=[(x,hh+np.cos(a*np.pi/2)*k*1.4-(.0 if k>1 else .1),a*W) for a in t]
        for i in range(-4,5): zc=i*W/5;R=.42;pts+=[(x,h+.35+np.cos(i/5*np.pi/2)*1.0+np.sin(q)*R,zc+np.cos(q)*R) for q in np.linspace(0,2*np.pi,12,endpoint=False)]
        s.tube([(x,h+np.cos(a*np.pi/2)*1.54,a*W) for a in np.linspace(-1,1,16)],.035,'metal',(.3,.3,.3),4,occ=False);s.bulbs(pts,cols,.075)
        y0=h+2.9;th=np.linspace(0,2*np.pi,11)
        if motif==0: st=[(x,y0+np.sin(a+np.pi/2)*(1. if i%2==0 else .42)*.95,np.cos(a+np.pi/2)*(1. if i%2==0 else .42)*.95) for i,a in enumerate(th)]
        elif motif==1: st=[(x,y0+.9,0),(x,y0-.9,.8),(x,y0-.9,-.8),(x,y0+.9,0)]
        elif motif==2: st=[(x,y0+.75*np.sin(a),.75*np.cos(a)) for a in th]
        else: st=[(x,y0-.8*np.cos(a)+.25*abs(np.sin(a)),.9*np.sin(a)) for a in th]
        q=[];
        for a,b in zip(st[:-1],st[1:]): q+=[tuple(np.array(a)*(1-k)+np.array(b)*k) for k in np.linspace(0,1,8,endpoint=False)]
        s.bulbs(q,[(1,.85,.45)] if motif==0 else GRN if motif==1 else RED,.085)
        if pillar:
            for sg in(-1,1): s.tube([(x,0,sg*W),(x,h,sg*W)],.07,'metal',(.35,.35,.36),6);s.bulbs([(x+.09,.5+i*.28,sg*W) for i in range(int(h/.28))],cols,.035);s.solidbox((x,1.5,sg*W),(.3,3,.3))
        for a in(-.66,-.22,.22,.66): s.light((x,h+.3,a*W),c.mean(0),I,11,.4,rt=abs(a)<.3)
    def strings(s,x0,x1,W=None,h=5.6,n=6,cols=XM):
        W=W or s.W+1.5;x=np.linspace(x0,x1,n)
        for i in range(n-1):
            sg=1 if i%2 else -1;a,b=V(x[i],h,sg*W),V(x[i+1],h,-sg*W);t=np.linspace(0,1,26);P=a+(b-a)*t[:,None];P[:,1]-=.9*np.sin(np.pi*t);s.tube(P[::3],.012,'metal',(.1,.1,.1),3,occ=False);s.bulbs(P-V(0,.07,0),cols,.07)
            for k in(.25,.5,.75): s.light(a+(b-a)*k-V(0,.9*np.sin(np.pi*k)+.2,0),cols[int(i+k*4)%len(cols)],3.6,8,.3,rt=k==.5,shadow=False)
    def palm(s,x,z,h=7.,lights=GOLD,fr=20):
        r=s.r;ln=r.uniform(-.4,.4,2);t=np.linspace(0,1,7);P=np.c_[x+ln[0]*t**2,t*h,z+ln[1]*t**2];s.tube(P,np.interp(t,[0,.1,1],[.34,.25,.17]),'bark',(1,1,1),9,dens=.5);top=P[-1];s.solidbox((x,1.5,z),(.5,3,.5))
        for i in range(fr):
            a=i*2.399;el=.95-1.25*(i/fr);L_=r.uniform(2.3,3.0);d=V(np.cos(a),0,np.sin(a));sd=V(-d[2],0,d[0]);u=np.linspace(0,1,6);C=top+d*(np.outer(u*L_*np.cos(el*.8),1))+V(0,1,0)*((np.sin(el)*L_*u-1.35*u**2*(1.2-.4*el))[:,None]);w=.42;Q=np.stack([C-sd*w-V(0,.12,0),C+V(0,.05,0),C+sd*w-V(0,.12,0)],1);uv=np.stack(np.broadcast_arrays(np.array([[0,.5,1.]]),np.linspace(0,1,6)[:,None]),-1);s.add(Q,uv,'palm',(1,1,1)*np.ones(3)*r.uniform(.8,1.1),occ=False)
        if lights:
            m=int(h/.11);s.bulbs([(x+np.cos(i*.75)*np.interp(i/m,[0,.1,1],[.37,.28,.2])+ln[0]*(i/m)**2,i*.10+.3,z+np.sin(i*.75)*np.interp(i/m,[0,.1,1],[.37,.28,.2])+ln[1]*(i/m)**2) for i in range(m-3)],lights,.035)
            for y in(1.2,3,5): 
                if y<h: s.light((x,y,z+.0),np.mean(lights,0),2.2,6,.5,rt=y==3,shadow=False)
    def fir(s,x,z,h=3.,cols=XM,star=True,dens=1.,y=0.,snow=True):
        n=max(4,int(h*1.6));s.lathe((x,y,z),[(.05*h,0),(.02*h,h*.9)],'bark',(1,1,1),7)
        for i in range(n):
            f=i/n;y0=h*(.10+.86*f);R=h*.36*(1-f)**.85+.03;H_=h*.95/n*1.9;a=np.linspace(0,2*np.pi,15);w=1+.12*np.cos(a*7+i);P=np.array([[(x+np.cos(b)*R*q*(w[k] if q==1 else 1),y+y0+H_*(1-q)-(H_*.18 if q==1 else 0),z-np.sin(b)*R*q*(w[k] if q==1 else 1)) for k,b in enumerate(a)] for q in(1.,.55,.04)]);uv=np.array([[(k/14*R*4,v) for k in range(15)] for v in(H_*1.6,H_*.8,0.)]);s.add(P,uv,'fir',(1,1,1),occ=i%2==0)
            m=max(4,int(R*9*dens));s.bulbs([(x+np.cos(b+i)*R*.98,y+y0-H_*.10,z+np.sin(b+i)*R*.98) for b in np.linspace(0,2*np.pi,m,endpoint=False)],cols,.03+.008*h**.6)
            if h>2.5 and i%2==0 and f<.8:
                for b in np.linspace(0,2*np.pi,max(3,int(R*4)),endpoint=False): s.ball((x+np.cos(b+i*.6)*R*.86,y+y0+.06*h**.3,z+np.sin(b+i*.6)*R*.86),.035*h**.75,'metal',XM[int(b*3+i)%5],8,6,occ=False)
        if star:
            r=.09*h**.8;th=np.linspace(0,2*np.pi,11)+np.pi/2
            for sg in(1,-1): s.add(np.array([[(x,y+h*1.03+.3*r,z+sg*r*.3)]*11,[(x+np.cos(b)*r*(1 if k%2==0 else .45),y+h*1.03+.3*r+np.sin(b)*r*(1 if k%2==0 else .45),z) for k,b in enumerate(th[::sg])]])[::-1],np.zeros((2,11,2)),'lamp',(1,.8,.3),occ=False)
            s.light((x,y+h*1.05,z),(1,.8,.35),1.2*h**.8,4+h,.2,rt=h>4)
        for b in range(4): s.light((x+np.cos(b*1.57)*h*.42,y+h*.4,z+np.sin(b*1.57)*h*.42),np.mean(cols,0),.7*h**.9,3+h*1.2,.4,rt=False,shadow=False)
    def pot(s,x,z,kind='fir'):
        s.lathe((x,0,z),[(.30,0),(.42,.5),(.46,.52),(.46,.60),(.36,.60),(.3,.5)],'stone',(.8,.5,.4),10,dens=.5);s.solidbox((x,.6,z),(.8,1.2,.8))
        if kind=='fir': s.fir(x,z,1.7,GOLD,y=.45)
        else:
            r=s.r
            for i in range(26): a,q=r.uniform(0,6.28),r.uniform(0,.42);s.lathe((x+np.cos(a)*q,.62+.18*(1-q*2)+r.uniform(0,.08),z+np.sin(a)*q),[(.10,.03),(.001,0)],'flat',hx('c01020') if i%4 else hx('1f6a2c'),6,occ=False)
    def bench(s,x,z,yaw=0.):
        X=V(math.cos(yaw),0,-math.sin(yaw));Z=V(math.sin(yaw),0,math.cos(yaw));p=V(x,0,z)
        for i in range(4): s.box(p+Z*(-.18+.13*i)+V(0,.45,0),(1.8,.04,.10),'wood',(.8,.6,.45),X=X)
        for i in range(3): s.box(p-Z*(.26+.03*i)+V(0,.60+.14*i,0),(1.8,.10,.04),'wood',(.8,.6,.45),X=X)
        for q in(-.75,.75): s.box(p+X*q+V(0,.22,0),(.06,.44,.42),'metal',(.12,.12,.12),X=X)
        s.solidbox((x,.45,z),(1.8,.9,.6),yaw)
    def gift(s,x,z,a=.8,c='b01824',c2='f0c84a',y=0.,yaw=0.):
        s.box((x,y+a/2,z),(a,a,a),'flat',hx(c),yaw,faces='xXYzZ');s.box((x,y+a/2+.005,z),(a*1.02,a*1.01,a*.18),'flat',hx(c2),yaw,faces='xXYzZ');s.box((x,y+a/2+.005,z),(a*.18,a*1.01,a*1.02),'flat',hx(c2),yaw,faces='xXYzZ')
        for i in(-1,1): s.ball((x+i*a*.14,y+a*1.08,z),a*.14,'flat',hx(c2),8,5,.6)
        s.solidbox((x,y+a/2,z),(a,a,a),yaw)
    def stall(s,x,z,yaw=0.,sg=15,c='b3202a',k=1):
        """caseta de mercado navideno"""
        X=V(math.cos(yaw),0,-math.sin(yaw));Z=V(math.sin(yaw),0,math.cos(yaw));p=V(x,0,z);P=lambda a,y,b:p+X*a+V(0,y,0)+Z*b;w,d=3.2,2.0
        bx=lambda a0,a1,y0,y1,b0,b1,m,cc=(1,1,1),f='xXyYzZ',**kk:s.box((P(a0,y0,b0)+P(a1,y1,b1))/2,(a1-a0,y1-y0,b1-b0),m,cc,X=X,faces=f,**kk)
        bx(-w/2,w/2,0,1.0,d/2-.35,d/2,'wood',(.75,.5,.35));bx(-w/2,w/2,1.0,1.06,d/2-.45,d/2+.12,'wood',(.55,.35,.22));bx(-w/2,w/2,0,2.5,-d/2,-d/2+.08,'wood',(.6,.4,.28))
        for q in(-1,1): bx(q*w/2-.06,q*w/2+.06,0,2.5,-d/2,d/2,'wood',(.65,.42,.3))
        s.quad(P(-w/2+.05,1.1,-d/2+.1),P(w/2-.05,1.1,-d/2+.1),P(w/2-.05,2.35,-d/2+.1),P(-w/2+.05,2.35,-d/2+.1),'shop',uv=((k%4)/4,(k//4)/2,(k%4)/4+.25,(k//4)/2+.5))
        for sgn in(1,-1):
            q=[P(-w/2-.3,2.3,sgn*(d/2+.45)),P(w/2+.3,2.3,sgn*(d/2+.45)),P(w/2+.3,3.25,0),P(-w/2-.3,3.25,0)];q=q if sgn>0 else [q[1],q[0],q[3],q[2]];m=10
            for i in range(m): a,b=i/m,(i+1)/m;s.quad(q[0]+(q[1]-q[0])*a,q[0]+(q[1]-q[0])*b,q[3]+(q[2]-q[3])*b,q[3]+(q[2]-q[3])*a,'flat',hx(c) if i%2 else hx('efe6d6'),dens=.6)
        for q in(-1,1): a,b,c_=P(q*w/2,2.45,d/2),P(q*w/2,2.45,-d/2),P(q*w/2,3.2,0);s.quad(*( (a,b,c_,c_+V(0,.001,0)) if q>0 else (b,a,c_,c_+V(0,.001,0))),'wood',(.6,.4,.28))
        s.quad(P(-1.2,2.32,d/2+.47),P(1.2,2.32,d/2+.47),P(1.2,2.72,d/2+.47),P(-1.2,2.72,d/2+.47),'sign',uv=(0,sg/24,1,(sg+1)/24));t=np.linspace(-w/2-.3,w/2+.3,16);s.bulbs([P(a,2.24,d/2+.48) for a in t],XM,.04);r=s.r
        for i in range(9): a=-1.4+i*.35;h=r.uniform(.12,.3);bx(a-.12,a+.12,1.06,1.06+h,d/2-.3,d/2-.05,'flat',XM[i%5],dens=.4)
        s.light(P(0,2.0,.3),(1,.74,.42),5,8,.3);s.solidbox((x,1.3,z),(w+.1,2.6,d+.1),yaw)
    def car(s,x,z,yaw=0.,c='a02020',van=False):
        X=V(math.cos(yaw),0,-math.sin(yaw));Z=np.cross(X,V(0,1,0));p=V(x,0,z);L_=4.1;w=.86
        pr=[(-2.05,.35),(-2.05,.80),(-1.95,1.0),(-1.35,1.05),(-.95,1.46),(.35,1.50),(1.05,1.02),(1.85,.92),(2.05,.72),(2.05,.35)] if not van else [(-2.2,.35),(-2.2,1.0),(-2.18,1.95),(-1.9,2.05),(1.0,2.05),(1.55,1.25),(2.1,1.08),(2.2,.8),(2.2,.35)]
        pr=np.array(pr);k=[0,.0,.02,.04,.17,.17,.05,.03,.02,0][:len(pr)] if not van else [0,0,.05,.10,.10,.04,.02,0,0];col=hx(c)
        def q(i,j,zz): return p+X*pr[i,0]+V(0,pr[i,1],0)+Z*zz*(w-k[i])
        for i in range(len(pr)-1): gl=pr[i,1]>1.0 and pr[i+1,1]>1.0 and abs(pr[i+1,1]-pr[i,1])>.25;s.quad(q(i,0,1),q(i,0,-1),q(i+1,0,-1),q(i+1,0,1),'metal',(.05,.06,.08) if gl else col,dens=.7)
        for zz in(1,-1):
            for i in range(len(pr)-1):
                a,b=(q(i,0,zz),q(i+1,0,zz));a0,b0=[p+X*pr[j,0]+V(0,.35,0)+Z*zz*w for j in(i,i+1)]
                if abs(pr[i,0]-pr[i+1,0])<.02: continue
                Q=(a0,b0,b,a) if zz>0 else (b0,a0,a,b);s.quad(*Q,'metal',col,dens=.7)
            y0,y1=(1.05,1.42) if not van else (1.15,1.85);W0=[(-1.2,y0),(.85,y0),(.35,y1),(-.9,y1)] if not van else [(.35,y0),(1.4,y0),(1.0,y1),(.35,y1)];Q=[p+X*a+V(0,b,0)+Z*zz*(w-.0+.006 if b<1.2 else w-(.155 if not van else .07)) for a,b in W0];Q=Q if zz>0 else [Q[1],Q[0],Q[3],Q[2]];s.quad(*Q,'metal',(.04,.05,.07),dens=.5)
            for a in(-1.3,1.3):
                c0=p+X*a+V(0,.33,0)+Z*zz*(w-.10);AX=np.stack([X,Z*zz,np.cross(X,Z*zz)]);s.lathe(c0,[(.001,.14),(.20,.14),(.21,.12),(.30,.13),(.33,.08),(.33,-.08)],'metal',(.10,.10,.11),14,ax=AX,dens=.5);s.lathe(c0,[(.20,.125),(.001,.15)],'metal',(.6,.6,.62),10,ax=AX,dens=.5)
            s.ball(p+X*(pr[-1,0]-.05)+V(0,.70,0)+Z*zz*.62,.11,'lamp',(1,.95,.8) if s.r.random()<.2 else (.35,.35,.36),8,5,occ=False);s.ball(p+X*(pr[0,0]+.03)+V(0,.78,0)+Z*zz*.66,.08,'lamp',(.6,.03,.02),8,5,occ=False)
        s.quad(*[p+X*a+V(0,.34,0)+Z*b for a,b in((-2,-.8),(2,-.8),(2,.8),(-2,.8))],'flat',(.02,)*3,dens=.3);s.solidbox((x,.8,z),(4.2,1.6,1.8),yaw)
    def fountain(s,x,z,R=3.2,col=(.3,.6,1)):
        s.lathe((x,0,z),[(R,0),(R,.55),(R+.1,.6),(R+.1,.72),(R-.3,.72),(R-.3,.4)],'stone',(.95,.92,.88),28);s.poly(Point(x,z).buffer(R-.28),.52,'water',(.8,.95,1));s.lathe((x,.4,z),[(.5,0),(.3,.3),(.22,1.1),(.3,1.3),(1.3,1.55),(1.35,1.65),(.2,1.6),(.16,2.3),(.6,2.45),(.62,2.52),(.05,2.5),(.05,2.9)],'stone',(.95,.92,.88),18)
        s.meta.setdefault('fountains',[]).append([x,.5,z,R]);
        for a in range(6): s.light((x+np.cos(a*1.047)*R*.7,.7,z+np.sin(a*1.047)*R*.7),col,2.2,5,.3,rt=a==0)
        s.solidbox((x,.6,z),(R*1.75,1.2,R*1.75));s.solidbox((x,.6,z),(R*1.75,1.2,R*1.75),.785)
    def reindeer(s,x,z,yaw=0.,cols=GOLD,k=1.3):
        X=V(math.cos(yaw),0,-math.sin(yaw));p=V(x,0,z);T=lambda a,y:p+X*a*k+V(0,y*k,0);seg=[[(-.6,.95),(.5,1.0),(.8,1.5),(1.05,1.6),(1.15,1.45),(.75,1.25),(.55,.8),(-.55,.75),(-.6,.95)],[(-.5,.8),(-.6,.4),(-.5,0)],[(-.35,.78),(-.3,.4),(-.38,0)],[(.45,.8),(.55,.4),(.45,0)],[(.3,.8),(.25,.4),(.32,0)],[(.85,1.6),(.7,2.0),(.45,2.25)],[(.72,1.95),(.95,2.2)],[(.92,1.6),(1.05,2.0),(1.3,2.2)],[(1.03,1.95),(.85,2.15)]];pts=[]
        for q in seg:
            for a,b in zip(q[:-1],q[1:]): m=max(2,int(math.dist(a,b)/.09));pts+=[T(a[0]+(b[0]-a[0])*i/m,a[1]+(b[1]-a[1])*i/m) for i in range(m)]
        s.bulbs(pts,cols,.03);s.bulbs([T(1.17,1.52)],RED,.07);s.light(T(.2,1.),np.mean(cols,0),3,6,.5,shadow=False)
    def snowman(s,x,z,k=1.):
        w=(.95,.97,1);s.ball((x,.45*k,z),.5*k,'snow',w,14,9);s.ball((x,1.12*k,z),.36*k,'snow',w,14,9);s.ball((x,1.62*k,z),.25*k,'snow',w,12,8);s.lathe((x,1.80*k,z),[(.30*k,0),(.30*k,.03*k),(.18*k,.04*k),(.17*k,.32*k),(.001,.33*k)],'flat',(.06,.06,.07),12);s.lathe((x,1.4*k,z),[(.24*k,-.03),(.27*k,.02),(.24*k,.08)],'flat',hx('b01824'),12)
        for a in(-.09,.09): s.ball((x+a*k,1.68*k,z+.225*k),.03*k,'flat',(.02,)*3,6,5)
        s.tube([(x,1.61*k,z+.22*k),(x,1.60*k,z+.42*k)],[.04*k,.005],'flat',(1,.45,.1),6);s.solidbox((x,.9*k,z),(.9*k,1.8*k,.9*k))
    def wall(s,p,q,h=6.,t=1.4,mat='stone',col=(1,1,1),merlon=True,batter=.0,y0=0.,torch=0,sol=True):
        p,q=np.array(p,float),np.array(q,float);l=math.hypot(*(q-p));d=(q-p)/l;n=V(-d[1],d[0]);X=V(d[0],0,d[1]);
        P=lambda a,y,b:V(p[0]+d[0]*a+n[0]*b,y,p[1]+d[1]*a+n[1]*b)
        for sg in(1,-1):
            a,b=(0,l) if sg>0 else (l,0);s.quad(P(a,y0,sg*(t/2+batter)),P(b,y0,sg*(t/2+batter)),P(b,h,sg*t/2),P(a,h,sg*t/2),mat,col);s.box((p[0]+d[0]*l/2+n[0]*sg*(t/2+.06),h-.9,p[1]+d[1]*l/2+n[1]*sg*(t/2+.06)),(l,.28,.24),mat,np.array(col)*.9,X=X,faces='yYzZ')
        for a in(0,l): s.quad(*((P(a,y0,-t/2-batter),P(a,y0,t/2+batter),P(a,h,t/2),P(a,h,-t/2)) if a==0 else (P(a,y0,t/2+batter),P(a,y0,-t/2-batter),P(a,h,-t/2),P(a,h,t/2))),mat,col)
        s.quad(P(0,h,t/2),P(l,h,t/2),P(l,h,-t/2),P(0,h,-t/2),mat,col)
        if merlon:
            m=max(1,int(l/1.9))
            for i in range(m):
                for sg in(1,-1): s.box(P((i+.5)*l/m,h+.42,sg*(t/2-.22)),(1.05,.85,.44),mat,col,X=X,faces='xXYzZ',dens=.6)
        if sol: s.solidbox(P(l/2,h/2,0),(l,h,t+2*batter),-math.atan2(d[1],d[0]))
        for i in range(torch): s.torch(P((i+.5)*l/torch,2.7,t/2+batter+.12))
    def torch(s,p,col=(1,.45,.12),I=9,big=1.):
        p=np.asarray(p,float);s.lathe(p,[(.03,-.55),(.05,-.1),(.13*big,.05),(.14*big,.12),(.05,.10)],'metal',(.12,.10,.09),8);s.meta.setdefault('fires',[]).append([round(float(v),2) for v in(*(p+V(0,.12,0)),*col,big)]);s.light(p+V(0,.45,.15),col,I,10,.2)
    def tower(s,x,z,R=3.,h=11.,mat='stone',col=(1,1,1),cone=None,n=20,torch=1,wins=True):
        s.lathe((x,0,z),[(R*1.12,0),(R,h*.4),(R,h-.8),(R*1.12,h-.4),(R*1.12,h),(R*.98,h),(.01,h)],mat,col,n);m=int(R*2.6)
        for i in range(m): a=i*2*np.pi/m;s.box((x+np.cos(a)*R*1.02,h+.42,z+np.sin(a)*R*1.02),(.95,.85,.40),mat,col,X=V(-np.sin(a),0,np.cos(a)),faces='xXYzZ',dens=.6)
        if wins:
            for a in np.arange(0,6.2,1.05):
                for y in(h*.42,h*.7): d=V(np.cos(a),0,np.sin(a));X=V(np.sin(a),0,-np.cos(a));c=V(x,y,z)+d*(R*1.02);s.quad(c-X*.28,c+X*.28,c+X*.28+V(0,1.2,0),c-X*.28+V(0,1.2,0),'window',uv=(.01,.01,.24,.24),dens=.4)
        if cone: s.lathe((x,h,z),[(R*1.25,.0),(R*.5,cone*.5),(.02,cone)],'roof',col if mat!='stone' else (1,1,1),n)
        s.solidbox((x,2,z),(R*1.8,4,R*1.8));s.solidbox((x,2,z),(R*1.8,4,R*1.8),.785)
    def gate(s,x,z=0.,w=4.4,h=4.6,H=8.5,D=3.2,Wt=9.,mat='stone',col=(1,1,1),deco=True,rise=None):
        """puerta monumental con arco; la calle va en +X"""
        th=np.linspace(0,np.pi,13);r=w/2;rs=rise or r;ys=h-rs
        for sx,fl in((x-D/2,1),(x+D/2,0)):
            for sg in(-1,1):
                a,b=z+sg*r,z+sg*Wt;a,b=min(a,b),max(a,b);A,B=((b,a) if not fl else (a,b));s.quad((sx,0,A),(sx,0,B),(sx,H,B),(sx,H,A),mat,col)
            Q=np.array([[(sx,ys+np.sin(t)*rs,z+np.cos(t)*r) for t in th],[(sx,H,z+np.cos(t)*r) for t in th]]);uv=np.stack([Q[...,2]/3.4,-Q[...,1]/3.4],-1);s.add(Q if not fl else Q[:,::-1],uv if not fl else uv[:,::-1],mat,col)
            m=13
            for i in range(m-1): t=(th[i]+th[i+1])/2;s.box((sx+(.10 if not fl else -.10),ys+np.sin(t)*(rs+.28),z+np.cos(t)*(r+.28)),(.24,.52,.52),mat,np.array(col)*(1.0 if i%2 else .8),dens=.7) if deco else None
        Q=np.array([[(x+D/2,ys+np.sin(t)*rs,z+np.cos(t)*r) for t in th],[(x-D/2,ys+np.sin(t)*rs,z+np.cos(t)*r) for t in th]]);s.add(Q,np.stack([np.tile(th*r/3.4,(2,1)),Q[...,0]/3.4],-1),mat,col)
        for sg in(-1,1): a=[(x-D/2,0,z+sg*r),(x+D/2,0,z+sg*r),(x+D/2,ys,z+sg*r),(x-D/2,ys,z+sg*r)];a=a if sg<0 else [a[1],a[0],a[3],a[2]];s.quad(*a,mat,col);s.solidbox((x,H/2,z+sg*(r+Wt)/2),(D,H,Wt-r))
        s.box((x,H+.0,z),(D+.4,.35,Wt*2),mat,col)
        for i in range(int(Wt*2/1.9)):
            for sx in(-1,1): s.box((x+sx*(D/2-.2),H+.58,z-Wt+.95+i*1.9),(.42,.85,1.05),mat,col,dens=.5)
        if deco: s.box((x-D/2-.10,h+1.6,z),(.2,1.7,1.5),mat,np.array(col)*1.05);s.quad((x-D/2-.215,h+.95,z-.55),(x-D/2-.215,h+.95,z+.55),(x-D/2-.215,h+2.2,z+.45),(x-D/2-.215,h+2.2,z-.45),'flat',hx('8a1c1c'))
    def container(s,x,y,z,c,yaw=0.,L_=6.06):
        s.box((x,y+1.3,z),(L_,2.6,2.44),'corrug',hx(c),yaw);X=V(math.cos(yaw),0,-math.sin(yaw));Z=np.cross(X,V(0,1,0))
        for a in(-1,1):
            for b in(-1,1): s.box(V(x,y+1.3,z)+X*a*(L_/2-.05)+Z*b*1.2,(.16,2.64,.16),'metal',hx(c)*.7,yaw,dens=.5)
        for yy in(.08,2.55):
            for b in(-1,1): s.box(V(x,y+yy,z)+Z*b*1.22,(L_,.16,.08),'metal',hx(c)*.7,yaw,dens=.5)
        s.solidbox((x,y+1.3,z),(L_,2.6,2.44),yaw)
    def crane(s,x,z,h=26.,c='c8401c'):
        c=hx(c);
        for a in(-4,4):
            for b in(-4,4): s.box((x+a,h/2,z+b),(.7,h,.7),'metal',c,dens=.4);s.solidbox((x+a,2,z+b),(.9,4,.9))
            s.box((x+a,h*.42,z),(.5,.6,8),'metal',c,dens=.3);s.tube([(x+a,h*.42,z-4),(x+a,h,z+4)],.18,'metal',c,4)
        s.box((x,h,z),(9,1.1,9),'metal',c,dens=.3);s.box((x+2,h+2.2,z+2),(4,3.2,4),'corrug',(.9,.9,.9),dens=.3)
        for b in(-1,1): s.box((x+b,h+1,z-13),(.5,.9,38),'metal',c,dens=.3)
        s.tube([(x,h+9,z),(x,h+1.4,z-31)],.12,'metal',c,4);s.tube([(x,h+.5,z),(x,h+9,z)],.4,'metal',c,6);s.tube([(x,h+9,z),(x,h+1.4,z+5)],.12,'metal',c,4)
        for i in range(12): s.bulbs([(x+1.3,h+1.6,z-31+i*3)],RED if i%3==0 else GOLD,.14)
        s.light((x,h-1.2,z-3),(1,.72,.4),160,h+14,.6,rt=False)
