"""Kit de escenarios: geometria por piezas en Blender (cajas, arcos, palmeras, farolas, coches...), luz real y conversion a pixel art con paleta y tramado."""
import bpy,math,random,numpy as np,os,sys
from mathutils import Matrix,Vector
FPX=104.;D0=7.;F=FPX*D0;W,H=1200,440;HOR=295   # px/m en el plano de lucha, distancia, focal en px, tamano y fila del horizonte (pies en HOR+104=399)
R=random.Random(7);FONT='/opt/w/fonts/'
def hx(c):
    if not isinstance(c,str):return tuple(c)
    c=c.lstrip('#');return tuple((int(c[i:i+2],16)/255)**2.2 for i in(0,2,4))
def dk(c,k):return tuple(min(1,x*k) for x in hx(c))
def mx(a,b,t):a,b=hx(a),hx(b);return tuple(x+(y-x)*t for x,y in zip(a,b))
MT={}
def mat(c,em=0,tex=None):
    k=(tuple(round(v,4) for v in hx(c)),em,tex)
    if k in MT:return MT[k]
    m=bpy.data.materials.new('m%d'%len(MT));m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial')
    if em:
        e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*hx(c),1);e.inputs[1].default_value=em;l.new(e.outputs[0],o.inputs[0])
    else:
        d=n.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(*hx(c),1);l.new(d.outputs[0],o.inputs[0])
        if tex:
            t=n.new('ShaderNodeTexCoord');q=n.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=tex[0];q.inputs['Detail'].default_value=3;r=n.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT' if len(tex)>2 and tex[2] else 'LINEAR';r.color_ramp.elements[0].position=.38;r.color_ramp.elements[1].position=.6;r.color_ramp.elements[0].color=(*dk(c,1-tex[1]),1);r.color_ramp.elements[1].color=(*dk(c,1+tex[1]*.6),1);l.new(t.outputs['Object'],q.inputs['Vector']);l.new(q.outputs[0],r.inputs[0]);l.new(r.outputs[0],d.inputs[0])
    MT[k]=m;return m
class G:
    """malla por capa: junta miles de piezas en un objeto. Ejes: x derecha, y profundidad, z arriba"""
    def __init__(s,layer):s.l=layer;s.v=[];s.f=[];s.m=[];s.mats=[];s.M=Matrix()
    def mi(s,c,em=0,tex=None):
        m=c if isinstance(c,bpy.types.Material) else mat(c,em,tex)
        if m not in s.mats:s.mats.append(m)
        return s.mats.index(m)
    def add(s,V,Fc,c,em=0,tex=None):
        i=s.mi(c,em,tex);b=len(s.v);s.v+=[tuple(s.M@Vector(v)) for v in V];s.f+=[tuple(b+k for k in f) for f in Fc];s.m+=[i]*len(Fc)
    def box(s,x,y,z,w,d,h,c,em=0,tex=None):
        """x centro, y cara delantera, z base"""
        a,b=x-w/2,x+w/2;s.add([(a,y,z),(b,y,z),(b,y+d,z),(a,y+d,z),(a,y,z+h),(b,y,z+h),(b,y+d,z+h),(a,y+d,z+h)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],c,em,tex)
    def quad(s,P,c,em=0,tex=None):s.add(P,[tuple(range(len(P)))],c,em,tex)
    def cyl(s,x,y,z,r,h,c,n=10,r2=None,em=0,ax='z',tex=None):
        r2=r if r2 is None else r2;V=[]
        for q,k in((r,0),(r2,h)):
            for i in range(n):
                a=2*math.pi*i/n;u,v=q*math.cos(a),q*math.sin(a);V.append((x+u,y+v,z+k) if ax=='z' else((x+k,y+u,z+v) if ax=='x' else(x+u,y+k,z+v)))
        s.add(V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],c,em,tex)
    def tube(s,P,r,c,n=6,em=0,r2=None):
        for i in range(len(P)-1):
            a,b=Vector(P[i]),Vector(P[i+1]);d=(b-a);L=d.length
            if L<1e-6:continue
            q=d.to_track_quat('Z','Y').to_matrix().to_4x4();q.translation=a;o=s.M;s.M=o@q;ra=r if r2 is None else r+(r2-r)*i/(len(P)-1);rb=r if r2 is None else r+(r2-r)*(i+1)/(len(P)-1);s.cyl(0,0,0,ra,L,c,n,rb,em);s.M=o
    def ball(s,x,y,z,r,c,n=10,sz=1.,em=0,j=0,tex=None):
        V=[];Fc=[];m=n//2+1
        for i in range(m+1):
            t=math.pi*i/m
            for k in range(n):
                a=2*math.pi*k/n;q=1+R.uniform(-j,j) if 0<i<m else 1;V.append((x+r*q*math.sin(t)*math.cos(a),y+r*q*math.sin(t)*math.sin(a),z+r*sz*q*math.cos(t)))
        for i in range(m):
            for k in range(n):Fc.append((i*n+k,(i+1)*n+k,(i+1)*n+(k+1)%n,i*n+(k+1)%n))
        s.add(V,Fc,c,em,tex)
    def prism(s,P,y,d,c,em=0,tex=None):
        """poligono (x,z) extruido en profundidad"""
        n=len(P);s.add([(a,y,b) for a,b in P]+[(a,y+d,b) for a,b in P],[tuple(range(n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))[::-1]],c,em,tex)
    def arch(s,x,y,z,w,h,c,d=.05,em=0,n=10,k=1.,tex=None):
        r=w/2;P=[(x-r,z),(x+r,z)]+[(x+r*math.cos(math.pi*i/n),z+h-r*k+r*k*math.sin(math.pi*i/n)) for i in range(n+1)];s.prism(P,y,d,c,em,tex)
    def rot(s,x,y,a,k=1.,z=0):s.M=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')@Matrix.Scale(k,4);return s
    def off(s):s.M=Matrix()
    def build(s):
        me=bpy.data.meshes.new(s.l);me.from_pydata(s.v,[],s.f);[me.materials.append(m) for m in s.mats];me.polygons.foreach_set('material_index',s.m);me.update();o=bpy.data.objects.new(s.l,me);bpy.context.scene.collection.objects.link(o);return o
TX=[]
def text(layer,t,x,y,z,size,c,f='Oswald.ttf',em=0,ext=.02,ry=0,rz=0,wmax=None):
    cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.font=bpy.data.fonts.load(FONT+f,check_existing=True);cu.size=size;cu.extrude=ext;cu.align_x='CENTER';cu.align_y='CENTER';o=bpy.data.objects.new('t',cu);o.data.materials.append(mat(c,em));o.location=(x,y,z);o.rotation_euler=(math.pi/2,0,rz) if not ry else (math.pi/2,ry,rz);bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    if wmax and o.dimensions.x>wmax:o.scale.x=wmax/o.dimensions.x
    TX.append((layer,o));return o
LG=[]
def lamp(x,y,z,c,e,r=.15,layers=None):
    l=bpy.data.lights.new('p','POINT');l.color=hx(c);l.energy=e;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=(x,y,z);bpy.context.scene.collection.objects.link(o);LG.append((layers,o))
def sun(rx,rz,c,e):
    l=bpy.data.lights.new('s','SUN');l.color=hx(c);l.energy=e;l.angle=.01;o=bpy.data.objects.new('s',l);o.rotation_euler=(math.radians(rx),0,math.radians(rz));bpy.context.scene.collection.objects.link(o);LG.append((None,o))
def reset(amb='8090c0',k=.6,seed=7):
    bpy.ops.wm.read_factory_settings(use_empty=True);MT.clear();TX.clear();LG.clear();R.seed(seed);S=bpy.context.scene;S.render.engine='BLENDER_EEVEE';S.render.film_transparent=True;S.view_settings.view_transform='Standard';S.render.image_settings.color_mode='RGBA'
    for a,v in(('taa_render_samples',6),('use_shadows',True),('use_raytracing',False),('shadow_ray_count',1),('shadow_step_count',4),('use_fast_gi',False),('shadow_pool_size','512')):
        try:setattr(S.eevee,a,v)
        except Exception:pass
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');o=w.node_tree.nodes.get('World Output') or w.node_tree.nodes.new('ShaderNodeOutputWorld');w.node_tree.links.new(b.outputs[0],o.inputs[0]);b.inputs[0].default_value=(*hx(amb),1);b.inputs[1].default_value=k
    c=bpy.data.cameras.new('c');c.sensor_width=36;c.lens=F/W*36;c.clip_end=2000;c.shift_y=(HOR-H/2)/W;o=bpy.data.objects.new('c',c);o.location=(0,0,1.);o.rotation_euler=(math.pi/2,0,0);S.collection.objects.link(o);S.camera=o
def yy(k):return D0/k   # profundidad de un factor de parallax
def shot(path,objs,ss=2,w=W,h=H):
    S=bpy.context.scene
    for o in bpy.data.objects:
        if o.type in('MESH','FONT'):o.hide_render=o not in objs
    S.render.resolution_x=w*ss;S.render.resolution_y=h*ss;S.render.filepath=path;bpy.ops.render.render(write_still=True)
# ------------------------------------------------------------------ piezas
def ventana(g,x,y,z,w,h,marco='f0e8d8',vid='3a5a78',on=None,arco=False,balcon=0,pers=None,reja='201c28',alf=True,mold=None):
    e=2.2 if on else 0;c=on or vid
    if mold:
        (g.arch if arco else lambda *a,**k:g.box(a[0],a[1],a[2],a[3],.1,a[4],a[5]))(x,y-.1,z-.05,w+.34,h+.26,mold,.1)
    if arco:g.arch(x,y-.13,z,w+.12,h+.06,marco,.04);g.arch(x,y-.15,z,w,h,c,.03,e)
    else:g.box(x,y-.13,z,w+.12,.04,h+.06,marco);g.box(x,y-.15,z,w,.03,h,c,e)
    g.box(x,y-.19,z,.05,.04,h*.98,marco);g.box(x,y-.19,z+h*.62,w,.04,.05,marco)
    if not on:g.quad([(x-w*.42,y-.155,z+h*.2),(x-w*.2,y-.155,z+h*.2),(x+w*.1,y-.155,z+h*.58),(x-w*.12,y-.155,z+h*.58)],mx(vid,'b0d0e8',.45))
    if pers:
        for q in(-1,1):
            g.box(x+q*(w*.75+.06),y-.17,z,w*.48,.06,h*(.92 if arco else 1.),pers)
            for i in range(6):g.box(x+q*(w*.75+.06),y-.19,z+h*(.07+i*.145),w*.38,.03,.04,dk(pers,.55))
    if alf and not balcon:g.box(x,y-.3,z-.12,w+.4,.3,.1,marco)
    if balcon:
        bw=w+balcon;g.box(x,y-.62,z-.16,bw,.62,.14,marco)
        for q in(-1,1):g.box(x+q*bw*.38,y-.4,z-.4,.14,.4,.26,dk(marco,.8))
        g.box(x,y-.62,z+.92,bw,.05,.06,reja);n=int(bw/.14)
        for i in range(n+1):g.box(x-bw/2+bw*i/n,y-.61,z-.05,.035,.035,1.,reja)
        for q in(-1,1):g.box(x+q*bw/2,y-.62,z+.92,.05,.62,.06,reja);[g.box(x+q*bw/2,y-.6+j*.15,z-.05,.03,.03,1.,reja) for j in range(4)]
def cornisa(g,x,y,z,w,c,k=1.,den=True):
    for i,(d,h) in enumerate(((.18,.12),(.32,.12),(.5,.14))):g.box(x,y-d*k,z+i*.12*k,w+d*k*1.2,d*k+.3,h*k,c)
    if den:
        n=int(w/(.32*k))
        for i in range(n):g.box(x-w/2+(i+.5)*w/n,y-.26*k,z-.12*k,.14*k,.26*k,.12*k,c)
def modernista(g,x,y,w,pisos,c,trim='f6ead0',base=4.2,on=0.,pers='3a6a58',nw=None,rem=True,orn='e8c890',tex=(1.2,.08),ph=3.5):
    """fachada modernista melillense: bajos altos, miradores, balcones, molduras y remate ondulado"""
    h=base+pisos*ph;g.box(x,y,0,w,8,h,c,0,tex);nw=nw or max(2,round(w/2.6));sw=w/nw
    for i in range(nw+1):g.box(x-w/2+i*sw,y-.14,base,.36,.2,h-base,trim)
    for p in range(pisos):
        z=base+p*ph;g.box(x,y-.2,z-.1,w+.2,.24,.2,trim)
        for i in range(nw):
            q=x-w/2+(i+.5)*sw;li=['ffd080','ffb860','ffe8b0'][R.randrange(3)] if R.random()<on else None
            ventana(g,q,y,z+.5,1.05,2.2,trim,'2e4860',li,arco=(p%2==0),balcon=.7 if(p+i)%2==0 else .3,pers=pers if (i+p)%3 else None,mold=orn)
            g.ball(q,y-.12,z+2.98,.16,trim,8);[g.box(q+j*.34,y-.14,z+2.9,.2,.1,.1,trim) for j in(-1,1)]
    cornisa(g,x,y,h,w,trim)
    if rem:
        P=[(x-w/2,h+.3)]
        for i in range(41):t=i/40;P.append((x-w/2+w*t,h+.75+.35*abs(math.sin(t*math.pi*nw))+1.0*math.exp(-((t-.5)/.13)**2)))
        P.append((x+w/2,h+.3));g.prism(P,y-.05,.3,trim);g.cyl(x,y-.12,h+1.15,.42,.1,orn,14,ax='y');g.cyl(x,y-.16,h+1.15,.26,.1,c,12,ax='y')
        for i in range(nw+1):q=x-w/2+i*sw;g.box(q,y-.15,h+.3,.34,.4,1.2,trim);g.ball(q,y+.05,h+1.72,.22,trim,8)
    return h
def toldo(g,x,y,z,w,a='c8302c',b='f4ead2',d=1.3,h=.7):
    n=max(4,int(w/.34))
    for i in range(n):
        x0,x1=x-w/2+w*i/n,x-w/2+w*(i+1)/n;c=a if i%2 else b;g.quad([(x0,y-d,z),(x1,y-d,z),(x1,y,z+h),(x0,y,z+h)],c);g.quad([(x0,y-d,z-.26),(x1,y-d,z-.26),(x1,y-d,z),(x0,y-d,z)],dk(c,.82))
def tienda(g,ly,x,y,w,c,t,on='ffe0a0',tol=None,sub=None,tc='fff0c0',things='caja',em=1.1,h=4.,sf='Bangers-Regular.ttf',neon=None):
    g.box(x,y-.05,0,w,.1,h,c);g.box(x,y-.22,h-.95,w-.1,.2,.8,dk(c,.45));text(ly,t,x,y-.26,h-.55,.62,neon or tc,sf,2.2 if neon else .0,wmax=w-.5)
    dw=1.1;vw=w-dw-.7;vx=x-w/2+.25+vw/2;g.box(vx,y-.1,.55,vw+.12,.06,2.2,dk(c,.35));g.box(vx,y-.13,.62,vw,.04,2.06,on,em);g.box(x+w/2-.2-dw/2,y-.12,0,dw,.06,2.75,dk(c,.3));g.box(x+w/2-.2-dw/2,y-.15,.9,dw-.3,.04,1.7,on,em*.7);n=max(3,int(vw/.42));P=['c83a30','2a6ab0','e8b030','3a8a4a','8a3a8a','f0e8d8','303040','e0702a']
    for i in range(n):
        q=vx-vw/2+(i+.5)*vw/n;k=R.choice(P)
        if things=='ropa':g.prism([(q-.2,1.95),(q-.13,2.1),(q+.13,2.1),(q+.2,1.95),(q+.13,1.85),(q+.13,1.2),(q-.13,1.2),(q-.13,1.85)],y-.17,.04,k);g.box(q,y-.17,.62,.24,.04,.3,R.choice(P))
        elif things=='te':
            for z in(.62,1.25,1.9):g.box(q,y-.19,z,.3,.06,.04,'5a3018');g.ball(q,y-.22,z+.16,.11,R.choice(['d8dee8','e0b040','c88030']),8)
        elif things=='fruta':[g.ball(q+j*.12,y-.3,.75+a*.12,.09,k,6) for j in(-1,0,1) for a in(0,1)];g.box(q,y-.45,.5,.4,.3,.22,'8a5a2a')
        else:[g.box(q,y-.19,z,R.uniform(.16,.3),.06,R.uniform(.2,.42),R.choice(P)) for z in(.62,1.25,1.9)]
    for z in(1.22,1.87):
        if things in('caja',):g.box(vx,y-.2,z,vw,.08,.04,dk(c,.4))
    if tol:toldo(g,x,y-.2,h-1.05,w-.1,*tol)
def farola(g,x,y,h=3.6,c='1c2028',on=None,brazos=2):
    g.cyl(x,y,0,.2,.5,c,10,.14);g.cyl(x,y,.5,.075,h-.5,c,8,.05)
    for q in((-1,1) if brazos==2 else (0,)):
        if q:g.tube([(x,y,h-.35),(x+q*.3,y,h-.5),(x+q*.55,y,h-.3),(x+q*.55,y,h-.05)],.035,c)
        a=x+q*.55;g.cyl(a,y,h-.05,.09,.4,on or 'f0f0e0',8,.17,4. if on else .6);g.cyl(a,y,h+.35,.22,.18,c,8,.03);g.ball(a,y,h+.56,.05,c,6)
def palmera(g,x,y,h=6.5,k=1.,c1='4a8a3a',c2='2a5a34',tr='9a7048',n=15,lean=.3):
    P=[(x+lean*(i/9)**2,y,h*i/9) for i in range(10)]
    for i in range(18):
        t=i/18;q=x+lean*t*t;g.cyl(q,y,h*t,.23*k*(1.25-.45*t),h/18*1.05,dk(tr,.8 if i%2 else 1.05),9,.17*k*(1.25-.45*t))
    X,Z=x+lean,h
    for r in range(8):a=R.uniform(0,6.28);g.ball(X+.25*math.cos(a),y+.25*math.sin(a),Z-.12,.13*k,'d88a2a',6)
    for i in range(n*2):
        a=2*math.pi*i/n+R.uniform(-.15,.15);up=R.uniform(.55,1.1) if i<n else R.uniform(-.2,.5);L=R.uniform(2.1,2.8)*k;pts=[]
        for j in range(8):t=j/7;pts.append(Vector((X+math.cos(a)*L*t*math.cos(up*.5),y+math.sin(a)*L*t*math.cos(up*.5),Z+L*(up*t-1.25*t*t))))
        sd=Vector((-math.sin(a),math.cos(a),0));c=mx(c1,c2,R.random()*.8) if i<n else dk(c2,.8)
        for j in range(7):
            p,q=pts[j],pts[j+1];w0=.42*k*math.sin(math.pi*min(1,.18+j/7));w1=.42*k*math.sin(math.pi*min(1,.18+(j+1)/7));dz=Vector((0,0,-.22*k))
            for s in(-1,1):
                m=3
                for u in range(m):
                    A=p.lerp(q,u/m);B=p.lerp(q,(u+.62)/m);ww=w0+(w1-w0)*u/m;T=(q-p)*.6;g.quad([A,B,B+sd*s*ww+dz+T,A+sd*s*ww*.96+dz+T],c)
def arbol(g,x,y,h=5,r=2.,c='3a7a34',tr='5a3a24',n=16):
    g.cyl(x,y,0,.26,h*.6,tr,8,.16);[g.tube([(x,y,h*.45),(x+q*r*.5,y,h*.75)],.09,tr) for q in(-1,1)]
    for i in range(n):a=R.uniform(0,6.28);d=R.uniform(0,r*.75);z=h+R.uniform(-.7,1.)*r*.5;g.ball(x+d*math.cos(a),y+d*math.sin(a)*.6,z,r*R.uniform(.3,.46),mx(dk(c,.7),dk(c,1.35),R.random()),8,.8,0,.2)
def banco(g,x,y,c='7a4a28',m='202028'):
    [g.box(x,y+i*.13,.44,1.7,.1,.05,c) for i in range(3)];[g.box(x,y+.42,.62+i*.16,1.7,.05,.11,c) for i in range(2)];[g.box(x+q*.7,y,0,.08,.46,.9,m) for q in(-1,1)]
def maceta(g,x,y,k=1.,fl=('e83a4a','f0c030','e87ab0')):
    g.cyl(x,y,0,.26*k,.5*k,'b05a34',10,.38*k);[g.ball(x+R.uniform(-.34,.34)*k,y+R.uniform(-.2,.2)*k,(.6+R.uniform(0,.3))*k,.17*k,'2e6a34',6) for _ in range(8)];[g.ball(x+R.uniform(-.4,.4)*k,y-.25*k+R.uniform(-.1,.1)*k,(.62+R.uniform(0,.36))*k,.07*k,R.choice(fl),5) for _ in range(9)]
def caja(g,x,y,z=0,s=.6,c='b07a40'):
    g.box(x,y,z,s,s,s,c);[g.box(x,y-.02,z+q,s,.03,.07,dk(c,.65)) for q in(0,s-.07)];[g.box(x+q*(s/2-.035),y-.02,z,.07,.03,s,dk(c,.65)) for q in(-1,1)]
def coche(g,c='c83028',tipo='turismo',on=False):
    """mirando a la derecha, centrado en x, y delantera 0"""
    if tipo=='bus':
        g.box(0,0,.35,7.4,2.,2.5,c);g.box(0,-.02,1.45,7.1,.04,.95,'20303c' if not on else 'ffe0a0',1.2 if on else 0);[g.box(-3.3+i*1.1,-.04,1.4,.1,.05,1.05,c) for i in range(7)];g.box(0,-.03,.75,7.4,.04,.22,'f0f0f0');g.box(3.72,.2,1.3,.06,1.6,1.2,'20303c');[g.cyl(q,-.04,.42,.42,.3,'18181c',14,ax='y') for q in(-2.3,2.3)];[g.cyl(q,-.07,.42,.2,.1,'a0a0a8',10,ax='y') for q in(-2.3,2.3)];g.box(0,.1,2.85,6.9,1.8,.12,dk(c,1.2));return
    P=[(-2.1,.35),(2.1,.35),(2.15,.8),(1.95,.95),(1.05,1.02),(.5,1.5),(-.9,1.52),(-1.5,1.05),(-2.05,1.),(-2.15,.7)] if tipo!='furgo' else[(-2.2,.35),(2.2,.35),(2.25,.95),(1.9,1.1),(1.3,1.95),(-2.2,2.),(-2.25,.7)]
    g.prism(P,0,1.7,c);g.prism([(.92,1.04),(.45,1.42),(-.12,1.42),(-.12,1.04)] if tipo!='furgo' else[(1.7,1.12),(1.2,1.8),(.4,1.8),(.4,1.12)],-.02,.05,'28404e')
    if tipo!='furgo':g.prism([(-.22,1.04),(-.22,1.42),(-.82,1.42),(-1.3,1.04)],-.02,.05,'28404e')
    [g.cyl(q,-.05,.34,.36,.24,'16161a',14,ax='y') for q in(-1.35,1.35)];[g.cyl(q,-.08,.34,.2,.1,'c0c0c8',10,ax='y') for q in(-1.35,1.35)];g.box(2.12,.1,.66,.08,.3,.16,'fff0b0',2.);g.box(-2.12,.1,.7,.08,.3,.14,'e02020',1.);g.box(0,-.02,.62,4.1,.03,.05,dk(c,.6));g.box(-.17,-.03,.5,.03,.03,.9,dk(c,.6))
def montes(g,y,h,c,x0=-90,x1=90,n=40,seed=1,z=0):
    q=random.Random(seed);P=[(x0,z-5)];a=[q.uniform(.3,1) for _ in range(n+1)];a=[(a[max(0,i-1)]+a[i]*2+a[min(n,i+1)])/4 for i in range(n+1)]
    P+=[(x0+(x1-x0)*i/n,z+h*a[i]) for i in range(n+1)]+[(x1,z-5)];g.prism(P,y,1,c)
