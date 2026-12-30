"""Hornea un luchador: dibuja todas las poses, hace el pixel art, calcula cajas y escribe atlas + tabla de movimientos.
uso: bake.py id [id...]   -> game/chars/id.png (indices), id.json"""
import sys,json,os,subprocess,colorsys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pose import *;import px,props,lib,moves as M
from PIL import Image
from multiprocessing import Pool
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/chars');PM,W,H=104,380,320;SC=.65;FX=256;T='/opt/m/bk'
def render(tag,glb,fr):
    f=f'{T}/{tag}';json.dump(dict(bones=[b for b,_ in BONES],frames=fr),open(f+'.in.json','w'));r=subprocess.run(['xvfb-run','-a','godot','--audio-driver','Dummy','--path','/opt/m/spr','--fixed-fps','60','-s','shoot.gd','--',f'/opt/m/glb/{glb}.glb',f+'.in.json',f,str(PM),str(W),str(H)],capture_output=True,text=True)
    if not os.path.exists(f+'.json'):raise SystemExit(r.stdout[-400:]+r.stderr[-800:])
    return px.load(f)
def fr(p,ex,tag,d):
    L,h=solve(p);return dict(c=tag,d=d,yaw=66,e=ex or 'serio',q=np.round(quats(L),4).tolist(),h=np.round(h,4).tolist())
def chunk(a):
    cid,i,ks,PT=a;M.build();c=M.C[cid];tag=f'{cid}_{i}';prev=None;L=[]
    for k in ks:L.append(fr(c.fr[k]['p'],c.fr[k]['e'],'x',4))
    m,A=render(tag,cid,L);r=[]
    for j,k in enumerate(ks):
        o=px.shade(A[j,0],A[j,1],PT);mt=m['f'][j];pc=None
        if c.fr[k]['pr']:pc=[float(v) for v in props.place(o,mt,c.fr[k]['pr'])]
        ys,xs=np.where(o>0);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;r.append((k,o[y0:y1,x0:x1].copy(),int(x0),int(y0),mt,pc,m['o']))
        if x0<=1 or y0<=1 or x1>=W-1 or y1>=H-1:print('CORTE',cid,k,x0,y0,x1,y1)
    del A
    for e in('.bin','.json','.in.json'):os.remove(f'{T}/{tag}{e}')
    return r
def alts(P,keep):
    K=[px.lab(np.array([int(h[i:i+2],16) for i in(0,2,4)])/255.) for h in keep];out=[P]
    for dh,ds,dv in((.42,1.,1.),(.17,.95,.72),(.68,1.1,.9)):
        Q=P.copy()
        for i,c in enumerate(P):
            l=px.lab(c)
            if min(((l-k)**2).sum() for k in K)<.004:continue
            h,s,v=colorsys.rgb_to_hsv(*c)
            if s<.18:c2=(.25,.25,.32) if v>.6 and dh==.17 else (c*np.array([1,.86,.62]) if v>.6 and dh==.42 else c)
            else:c2=colorsys.hsv_to_rgb((h+dh)%1,min(1,s*ds),min(1,v*dv))
            Q[i]=c2
        out.append(Q)
    return out
def limb(l,mt,pc,o):
    g=lambda n:np.array([mt[n][0]-o[0],o[1]-mt[n][1]]);mid=lambda a,b,t:a+(b-a)*t;D={'R':'R','L':'L'}
    if l in('RH','LH'):q=l[0];h,f=g('hand'+q),g('fore'+q);e=h+(h-f)/max(np.linalg.norm(h-f),1)*8;P=[e,mid(f,h,.45)];pad=9
    elif l=='RE':h=g('foreR');P=[h+[8,0],mid(g('chest'),h,.6)];pad=11
    elif l=='RK':h=g('shinR');P=[h+[7,3],mid(g('hips'),h,.55)];pad=12
    elif l in('RF','LF'):q=l[0];P=[g('toe'+q),g('foot'+q),mid(g('shin'+q),g('foot'+q),.35)];pad=9
    elif l=='2H':P=[g('handR'),g('handL'),mid(g('foreR'),g('handR'),.5)];pad=12
    elif l=='2F':P=[g('footR'),g('footL'),g('toeR'),g('toeL')];pad=11
    elif l=='PR':c=np.array([pc[0]-o[0],o[1]-pc[1]]) if pc else g('handR');P=[c,mid(g('foreR'),g('handR'),.6)];pad=20
    elif l=='body':P=[g('chest'),g('hips'),g('handR'),g('handL'),g('head')];pad=12
    P=np.array(P)
    if l!='body':P[:,0]=np.maximum(P[:,0],g('chest')[0])
    return [P[:,0].min()-pad,P[:,1].min()-pad,P[:,0].max()+pad,P[:,1].max()+pad]
def hurt(mt,o):
    g=lambda n:np.array([mt[n][0]-o[0],o[1]-mt[n][1]]);h,c,p=g('head'),g('chest'),g('hips');L=np.array([g(n) for n in('shinL','shinR','footL','footR')]);L2=L.copy();L2[:,0]=np.clip(L[:,0],p[0]-34,p[0]+34)
    b=[[h[0]-13,h[1]-8,h[0]+14,h[1]+22],[min(c[0],p[0])-19,min(c[1],p[1])-14,max(c[0],p[0])+19,max(c[1],p[1])+18],[L2[:,0].min()-8,max(0,L2[:,1].min()-10),L2[:,0].max()+9,max(p[1],L2[:,1].max())]];return [[int(round(v)) for v in q] for q in b]
def bake(cid,pool):
    M.build();c=M.C[cid];n=len(c.fr);m,A=render(cid+'_p',cid,[fr(*c.pose(t)[:2],t,2) for t in('S','upper','C','pt','spin1','spin2','inv','hk')]);P,_=px.palette(A);PT=(P,_);del A
    for e in('.bin','.json','.in.json'):os.remove(f'{T}/{cid}_p{e}')
    ks=list(range(n));N=4;R={}
    for r in pool.imap_unordered(chunk,[(cid,i,ks[i*n//(N*2):(i+1)*n//(N*2)],PT) for i in range(N*2)]):
        for q in r:R[q[0]]=q
    # atlas por estantes
    AW=3072;od=sorted(ks,key=lambda k:-R[k][1].shape[0]);x=y=1;hh=0;pos={}
    for k in od:
        h,w=R[k][1].shape
        if x+w+1>AW:x=1;y+=hh+1;hh=0
        pos[k]=(x,y);x+=w+1;hh=max(hh,h)
    at=np.zeros((((y+hh+1)+3)//4*4,AW),np.uint8)
    for k in ks:im=R[k][1];x,y=pos[k];at[y:y+im.shape[0],x:x+im.shape[1]]=im
    Image.fromarray(at,'L').save(f'{OUT}/{cid}.png',optimize=True)
    keep=json.load(open(f'/opt/m/glb/{cid}.json'))['keep'];rows=[]
    for Pq in alts(P,keep):rows.append(props.pal(px.ramp(Pq)))
    Image.fromarray(np.stack(rows)).save(f'{OUT}/{cid}_pal.png')
    F=[]
    for k in ks:
        _,im,x0,y0,mt,pc,o=R[k];x,y=pos[k];bx=hurt(mt,o);F.append([x,y,im.shape[1],im.shape[0],int(round(x0-o[0])),int(round(y0-o[1]))]+[v for b in bx for v in b]+[int(round(mt[q][i]-o[i])) for q in('handR','handL','toeR','toeL','head','chest') for i in(0,1)])
    q=lambda v:int(round(v*SC*FX));sc=lambda v:int(round(v*SC));mv=[]
    names=[n for n in M.IDX if n in c.mv]+[n for n in c.mv if n not in M.IDX];ix={n:i for i,n in enumerate(names)};assert names[:len(M.IDX)]==M.IDX,(cid,[n for n in M.IDX if n not in c.mv])
    pw=c.par['pow']/100
    for n in names:
        m=dict(c.mv[n]);seq=[f for f,k in m['an'] for _ in range(k)];d=dict(n=n,tot=len(seq),an=m['an'],nm=m.get('name',''),vo=m.get('vo',''));hs=[]
        for h in m['h']:
            B=np.array([limb(h['limb'],R[f][4],R[f][5],R[f][6]) for f in sorted(set(seq[h['t0']:h['t1']+1]))]);b=[int(B[:,0].min()),int(B[:,1].min()),int(B[:,2].max())+4+int(h.get('rx',0)*SC),int(B[:,3].max())]
            if not d.get('air') and not m.get('air'):b=[min(b[0],20),(58 if b[1]>150 else min(b[1],92)) if b[1]>58 else b[1],b[2],b[3]]
            if h.get('aa'):b[3]+=8
            if b[2]<30:b[2]=40
            hs.append(dict(t0=h['t0'],t1=h['t1'],b=b,d=int(round(h['d']*pw)),s=h['s'],hs=h['hs'],bs=h['bs'],ps=q(h['ps']),hp=h['hp'],lv=h['lv'],k=h['k'],vx=q(h['vx']),vy=q(h['vy']),g=h['g'],j=h['j'],fx=h['fx'],sf=h['sf'],to=ix[h['to']] if 'to' in h else -1))
        d['h']=hs;d['mv']=[[t,q(a),q(b)] for t,a,b in m.get('mv',[])];d['inv']=m.get('inv',[]);d['arm']=m.get('arm',[]);d['pj']=m.get('pj',[]);d['air']=m.get('air',0);d['can']=m.get('can',0);d['cost']=m.get('cost',0);d['flash']=m.get('flash',0);d['trail']=m.get('trail',0);d['thru']=m.get('thru',0);d['turn']=m.get('turn',-1);d['refl']=m.get('refl',[]);d['shake']=m.get('shake',[]);d['buf']=[m['buf'][0],1,m['buf'][2]] if 'buf' in m else [];d['steal']=m.get('steal',0);d['cine']=m.get('cine',0);d['taunt']=m.get('taunt',0);d['sf']=m.get('sf','w2' if hs else '')
        if 'thr' in m:t=m['thr'];d['thr']=[t['t0'],t['t1'],sc(t['r']),ix[t['to']],t.get('ut',0)]
        if 'cat' in m:t=m['cat'];d['cat']=[t[0],t[1],ix[t[2]],t[3] if len(t)>3 else 0]
        if 'scr' in m:s=m['scr'];d['scr']=dict(vp=[[t,q(a),q(b),c.nm[p]*0+['held','inv','H1','H2','G2','A1','A2','A3','D','Z'].index(p)] for t,a,b,p in s['vp']],rel=s['rel'],vx=q(s['vx']),vy=q(s['vy']),hits=[[t,int(round(a*pw)),f] for t,a,f in s['hits']])
        mv.append(d)
    p=dict(c.par);pr=dict(name=p['name'],full=p['full'],nick=p['nick'],stat=p['stat'],life=p['life'],df=p['df'],wf=q(p['wf']),wb=q(p['wb']),dfv=q(p['df_'][0]),dft=p['df_'][1],dbv=q(p['db_'][0]),dbt=p['db_'][1],dbi=p.get('dbi',5),jv=q(p['jv']),jx=q(p['jx']),wt=p['wt'],st=p['st'],gd=p['gd'],dj=p.get('dj',0),chain=p.get('chain',0),gc=p.get('gc',0),boss=p.get('boss',0))
    pj=[dict(sp=k['sp'],vx=q(k['vx']),vy=q(k['vy']),g=q(k['g']),life=k['life'],n=k['n'],w=sc(k['w']),h=sc(k['h']),x=sc(k['x']),y=sc(k['y']),d=int(round(k['d']*pw)),s=k['s'],hs=k['hs'],bs=k['bs'],ps=q(k['ps']),hp=k['hp'],gd=k['gd'],k=k['k'],kx=q(k['kx']),ky=q(k['ky']),lv=k['lv'],fx=k['fx'],j=k['j'],bo=k['bo'],st=k['st'],wall=k.get('wall',0),boom=k.get('boom',0)) for k in c.pj]
    pr['atk']=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'equilibrio.json'))).get(cid,100)
    json.dump(dict(id=cid,p=pr,fr=F,an=c.an,nm=[c.nm[k] for k in('held','inv','H1','H2','G2','A1','A2','A3','D','Z')],mv=mv,pj=pj),open(f'{OUT}/{cid}.json','w'),separators=(',',':'),default=lambda o:o.item());print(cid,len(ks),at.shape,os.path.getsize(f'{OUT}/{cid}.png')//1024,'KB',flush=True)
if __name__=='__main__':
    os.makedirs(T,exist_ok=True);os.makedirs(OUT,exist_ok=True)
    with Pool(4) as p:
        for c in sys.argv[1:]:bake(c,p)
