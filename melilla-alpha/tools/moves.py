"""Definicion de los doce luchadores: parametros, animaciones y tabla de movimientos (datos por fotogramas a 60 fps).
Secuencias: 'pose:ticks pose:ticks | activa:ticks | recuperacion:ticks'. Modificadores: pose+z.2+y.1, pose~ (a medio camino), @expresion, #objeto."""
from pose import *;import lib,copy
IDX=['sLP','sHP','sLK','sHK','cLP','cHP','cLK','cHK','jLP','jHP','jLK','jHK','fHP','grab','thF','thB','taunt','spA','spB','spC','spD','su1','su2','ult','spAH','spBH','spCH','spDH']
PX=256
class Ch:
    def __init__(s,id,stance,sc=1.,mods=None):
        s.id=id;s.S=P(BASE,**stance);s.sc=sc;s.mods=mods or {};s.fr=[];s.key={};s.an={};s.mv={};s.pj=[]
    def pose(s,tok):
        """tok: pose+mods@expr#prop -> (pose, expr, prop)"""
        import re;pr=re.search(r'#(\w+)',tok);ex=re.search(r'@(\w+)',tok);pr=pr and pr[1];ex=ex and ex[1];tok=re.sub(r'[#@]\w+','',tok)
        n=tok.split('+')[0];return lib.get(s.S,tok,**s.mods.get(n,{})),ex,pr
    def frame(s,p,ex,pr,tag=''):
        k=(tuple(np.round(np.concatenate([p[q] for q in sorted(p) if q!='f']),3)),p['f'],ex,pr)
        if k not in s.key:s.key[k]=len(s.fr);s.fr.append(dict(p=p,e=ex,pr=pr))
        return s.key[k]
    def run(s,start,toks,ex,step,first=False):
        """recorre poses y devuelve [(frame,ticks)]"""
        out=[];a=start
        for i,t in enumerate(toks):
            n,k=t.rsplit(':',1);k=int(k);half=n.split('@')[0].split('#')[0].endswith('~');b,e2,pr=s.pose(n.replace('~',''));
            if half:b=mix(a,b,.62)
            m=1 if(first and i==0) else max(1,min(k,round(k/step)));T=[k//m+(j<k%m) for j in range(m)]
            for j in range(m):
                u=(j+1)/m;u=u if m==1 else u*u*(3-2*u)*.4+u*.6;out.append([s.frame(mix(a,b,u) if u<1 else b,e2 or ex,pr),T[j]])
            a=b
        return out,a
    def anim(s,name,start,spec,ex='serio',step=4,loop=0):
        a=s.pose(start)[0];s.an[name],_=s.run(a,spec.split(),ex,step);return s
    def move(s,mid,spec,h=None,base='S',ex=('serio','grito','esfuerzo'),st=(2.6,3,3.6),**k):
        secs=[q.split() for q in spec.split('|')];a=s.pose(base)[0];an=[];hits=[];t=0;dob=len(secs)%2==0 and len(secs)>2;h=h if isinstance(h,list) else [h]*9 if h else []
        for i,q in enumerate(secs):
            act=i in(1,2) if dob else i%2==1;last=i==len(secs)-1 and i>0;r,a=s.run(a,q,ex[1] if act else ex[2] if last else ex[0],st[1] if act else st[2] if last else st[0],first=act);n=sum(x[1] for x in r)
            if act and h:hits.append(dict(copy.deepcopy(h[min(len(hits),len(h)-1)]),t0=t,t1=t+n-1))
            an+=r;t+=n
        m=dict(n=mid,an=an,tot=t,h=hits,**k)
        for q in hits:
            if 'adv' in q:v=q.pop('adv');rem=t-q['t0'];q['hs']=max(8,rem+v[0]);q['bs']=max(6,rem+v[1])
        s.mv[mid]=m;return m
def H(d,limb='RH',adv=(2,-2),lv=1,k=0,**o):
    """golpe: d dano, adv ventaja (al golpear, al bloquear), lv 1 medio 2 bajo 3 alto, k reaccion"""
    heavy=d>=55;return dict(dict(d=d,limb=limb,adv=adv,lv=lv,k=k,s=o.pop('s',int(d*1.15)),ps=9 if heavy else 6,hp=12 if heavy else 8,g=int(d*.28)+3,j=2 if heavy else 1,vx=4.,vy=13.,fx=1 if heavy else 0,sf='hh' if heavy else 'hl'),**o)
# ---------------------------------------------------------------- comunes a todos
def common(c,walk=1.,style=0,win='hu:12 hu+h.02:10 hu:10',win2='cr:14 cr+h.015:16 cr:16',intro='jr:20 pt:14 pt:26 S:12',taunt='pt@rie:10 pt+h.02@rie:12 pt@rie:14 S:8',sway=.026):
    S=c.S;I=[]
    for i in range(8):
        u=i/8*2*np.pi;p=P(S);b=np.sin(u);p['hip']=p['hip']+[0,sway*b-.004,.006*np.cos(u)];p['sp']=p['sp']+[0,-2.6*b,0];p['lh']=p['lh']+[0,sway*1.8*np.sin(u-.7),.035*np.cos(u)];p['rh']=p['rh']+[0,sway*1.5*np.sin(u-1.),.015*np.cos(u+1)];I.append([c.frame(p,'serio',None),6 if style!=1 else 4])
    c.an['idle']=I;W=[];fz=(S['lf'][2],S['rf'][2])
    for i in range(8):  # paso de lucha: los pies avanzan sin cruzarse del todo
        u=i/8*2*np.pi;p=P(S);amp=.17*walk
        for f,ph in(('lf',0),('rf',np.pi)):
            z=np.cos(u+ph)*amp;y=max(0,-np.sin(u+ph))*.085;p[f]=p[f]+[0,y,z];fr=f+'r';p[fr]=p[fr]+[0,-14*(z/amp)*(y<=.001) if f=='lf' else 26*(1-z/amp)*.5+10*(y>0),0]
        p['hip']=p['hip']+[0,.014*np.cos(2*u)-.012,0];p['hr']=p['hr']+[7*np.cos(u),0,0];p['lh']=p['lh']+[0,.015*np.cos(2*u),-.03*np.cos(u)];W.append([c.frame(p,'serio',None),5])
    c.an['walk']=W;c.an['back']=W[::-1]
    c.anim('crouch','S','C~:2 C:3',step=2).anim('stand','C','C~:1 S~:2 S:2',step=2).anim('pre','S','pj:4',step=3).anim('up','pj','ju:4 ju+h.01:10',step=4).anim('apex','ju','ja:8 ja+h-.02:8',step=4).anim('down','ja','jd:8 jd+h-.01:20',step=8).anim('land','jd','pj:3 S~:3 S:2',step=3)
    c.anim('flipF','ju','ball+y.25+r-60@esfuerzo:4 ball+y.25+r60@esfuerzo:4 ball+y.25+r150@esfuerzo:4 ball+y.25+r240@esfuerzo:4 jd:6',step=5)
    c.anim('dashF','S','df:3 df+z.03:8 S:5',step=3).anim('dashB','S','db:4 db+z-.02:8 S:4',step=3)
    c.anim('block','S','B:2 B+z-.03:30',ex='esfuerzo',step=30).anim('cblock','C','CB:2 CB+z-.03:30',ex='esfuerzo',step=30).anim('ablock','ja','AB:2 AB+z-.02:30',ex='esfuerzo',step=30)
    c.anim('hitH','S','H1:1 H1+z-.02:3 H1~:5 S:6',ex='dolor',step=3).anim('hitHH','S','H2~:2 H2:5 H2+z-.03:5 H1:6 S:6',ex='dolor',step=4).anim('hitG','S','G1:2 G1+z-.02:4 S:8',ex='dolor',step=4).anim('hitGH','S','G1:1 G2:6 G2+z-.03:6 G1:6 S:6',ex='dolor',step=5).anim('hitC','C','CH:2 CH+z-.03:6 C:8',ex='dolor',step=4)
    c.anim('air1','S','H2:2 A1:4 A1+y.02:10',ex='grito',step=4).anim('air2','A1','A2~:4 A2:6 A2+y-.02:20',ex='dolor',step=8).anim('air3','A2','A3:6 A3+y-.02:20',ex='dolor',step=8).anim('bounce','A3','D+y.10@dolor:4 D+y.03@dolor:4 D@dolor:6',step=4).anim('ground','D','D@dolor:30',step=30).anim('getup','D','U1:6 U2:6 C:4 S:6',ex='esfuerzo',step=3.2)
    c.anim('trip','S','A1+y-.2:3 A2+y-.25:6 A2+y-.35:10',ex='sorpresa',step=5)
    c.anim('dizzy','S','Z@sorpresa:8 Z+z.05+h-.02@dolor:8 Z+z.02+h-.04@sorpresa:8 Z+z-.04+h-.01@dolor:8',step=8).anim('crush','S','H2:3 h2+z-.05:6 H2+z-.06:8 Z:14 S:8',ex='dolor',step=5)
    c.anim('win1','S',win,ex='rie',step=5).anim('win2','S',win2,ex='feliz',step=6).anim('intro','S',intro,ex='serio',step=4).anim('lose','S','Z@dolor:20 G1@dolor:20',step=10)
    c.nm=dict(held=c.frame(*c.pose('held@dolor')),inv=c.frame(*c.pose('inv@sorpresa')),H2=c.frame(*c.pose('H2@dolor')),G2=c.frame(*c.pose('G2@dolor')),A1=c.frame(*c.pose('A1@grito')),A2=c.frame(*c.pose('A2@dolor')),A3=c.frame(*c.pose('A3@dolor')),D=c.frame(*c.pose('D@dolor')),Z=c.frame(*c.pose('Z@sorpresa')),H1=c.frame(*c.pose('H1@dolor')))
    c.move('taunt',taunt,ex=('rie','rie','rie'),st=(5,5,5),taunt=1)
def V(t,x,y,dx,p):return [t,int(x),int(y),dx,p]
def normals(c,k=1.,r=0,**o):
    """golpes normales. k multiplica dano; r suma recuperacion; o cambia secuencias"""
    q=lambda v:int(round(v*k))
    T=dict(
     sLP=('jabp:2 jab~:2 | jab:3 | jabp:4 S:4',H(q(30),'LH',(5,2)),{}),
     sHP=('prepR:5 cross~:3 | cross:4 | crossF:5 prepR~:4 S:7',H(q(72),'RH',(3,-3)),dict(mv=[[5,5,0],[10,0,0]])),
     sLK=('lkp:3 lk~:2 | lk:3 | lkp:5 S:5',H(q(34),'LF',(3,0)),{}),
     sHK=('mkp:6 hk~:3 | hk:4 | mk:4 hkF:6 S:8',H(q(78),'RF',(3,-5)),{}),
     cLP=('cj~:3 | cj:3 | C~:3 C:4',H(q(27),'LH',(5,2)),{}),
     cHP=('cup:4 cu~:3 | cu:5 | cu+h-.02:7 C~:5 C:6',H(q(74),'RH',(4,-9),k=2,vx=2.2,vy=15.5,aa=1),{}),
     cLK=('cl~:4 | cl:3 | cl~:4 C:5',H(q(28),'LF',(3,0),lv=2),{}),
     cHK=('swp:5 sw~:3 | sw:4 | swF:7 C~:6 C:7',H(q(68),'RF',(0,-11),lv=2,k=3),{}),
     jLP=('jp~:4 | jp:9 | ja:8',H(q(34),'RH',(9,7),lv=3),dict(air=1)),
     jHP=('jhpp:5 jhp~:2 | jhp:6 | jp:6 ja:8',H(q(66),'RH',(13,10),lv=3),dict(air=1)),
     jLK=('jk~:4 | jk:10 | ja:8',H(q(34),'LF' if 0 else 'RF',(9,7),lv=3),dict(air=1)),
     jHK=('jk~:4 jhk~:3 | jhk:7 | jk:5 ja:8',H(q(70),'RF',(13,10),lv=3),dict(air=1)),
     fHP=('hamp:12 hamM:3 | ham:4 | ham+h.02:9 S:9',H(q(70),'2H',(2,-6),lv=3),dict(mv=[[4,4.5,0],[14,0,0]])))
    for n,(sp,h,kw) in T.items():
        kw=dict(kw)
        if n in o:
            z=o[n];sp=z.get('sp',sp);h=dict(h,**z.get('h',{}));kw.update(z.get('kw',{}))
            if 'hh' in z:h=[dict(h,**u) for u in z['hh']]
        if r and n[1:] in('HP','HK') and n[0] in'sc':
            a,b=sp.rsplit(':',1);sp=f'{a}:{int(b)+r}'
        base={'s':'S','f':'S','c':'C','j':'ja'}[n[0]];heavy=n[1]=='H'
        c.move(n,sp,h,base,sf='w2' if heavy else 'w1',can=1 if n!='fHP' else 0,**kw)
def throws(c,k=1.,F=None,B=None):
    c.move('grab','gr~:3 gr:2 | gr:3 | gr+z-.04:8 S:10',None,thr=dict(t0=5,t1=7,r=78,to='thF'))
    F=F or ('gr:4 lift:8 lift+h.02:8 toss:5 toss+h.02:8 S:9',[(0,70,0,'held'),(6,46,60,'held'),(12,10,150,'A2'),(20,10,160,'A2'),(24,70,90,'A3')],26,(9.,9.),130);B=B or ('gr:4 gh:6 tossB~:6 tossB:8 S:12',[(0,68,0,'held'),(10,40,16,'A1'),(15,-30,60,'A2')],18,(-10.,10.),130)
    for n,(sp,vp,rel,v,d) in(('thF',F),('thB',B)):c.move(n,sp,None,ex=('esfuerzo','grito','furia'),st=(3.4,3,3.4),scr=dict(vp=vp,rel=rel,vx=v[0],vy=v[1],hits=[[rel,int(d*k),1]]))
def script(c,mid,spec,vp,hits,rel,v,ex=('furia','grito','furia'),st=(3.2,3,3.6),**k):
    """secuencia con el rival sujeto: vp trayectoria, hits [(t,dano,fx)]"""
    c.move(mid,spec,None,ex=ex,st=st,scr=dict(vp=vp,rel=rel,vx=v[0],vy=v[1],hits=[list(h) for h in hits]),**k)
def heavy(c,n,ds=1.18,su=2,re=4,vs=1.22,**o):
    """version fuerte de un especial: mas dano y alcance, mas compromiso"""
    m=copy.deepcopy(c.mv[n]);m['n']=n+'H';m['an'][0][1]+=su;m['an'][-1][1]+=re;m['tot']+=su+re
    for h in m['h']:h['t0']+=su;h['t1']+=su;h['d']=int(h['d']*ds);h['hs']=h.get('hs',20)+2
    sh=lambda t:t+su if t>0 else t
    for q in m.get('mv',[]):q[0]=sh(q[0]);q[1]*=vs
    for q in m.get('inv',[]):q[1]+=su
    for q in m.get('pj',[]):q[0]+=su
    if 'arm' in m:m['arm'][0]+=su;m['arm'][1]+=su
    if 'thr' in m:m['thr']['t0']+=su;m['thr']['t1']+=su;m['thr']['r']+=14
    if 'cat' in m:m['cat'][1]+=su+3
    m.update(o);c.mv[n+'H']=m
def pj(c,**k):
    """proyectil: sp sprite, vx, vy, g gravedad, life, hits, box w h, y altura"""
    c.pj.append(dict(dict(sp='onda',vx=9.,vy=0.,g=0.,life=90,n=1,w=34,h=30,y=170,x=70,d=60,s=60,hs=24,bs=18,ps=8,hp=8,gd=14,k=0,kx=5.,ky=11.,lv=1,fx=1,j=2,bo=0,st=0),**k));return len(c.pj)-1
ALL_INV=7;STRIKE=1;THROW=2;PROJ=4
C={}
def build():
    # ============================================================ FRAN
    c=Ch('fran',dict(hip=[0,.89,0],lf=[.12,0,.38],rf=[-.16,0,-.34],lh=[.05,1.36,.50],rh=[-.18,1.30,.26]));common(c,.95,win='pw:10 pw@grito:10 h2@grito:10 h2+h.03@grito:16',win2='cr:16 cr+h.015:16 cr:16',intro='cr:26 cr+h.01:14 pw@grito:12 pw@grito:20 S:10',taunt='cr@rie:8 cr+h.02@rie:10 pt@rie:16 S:8')
    c.par=dict(name='FRAN',full='FRAN',nick='La Potencia Bruta',life=1050,pow=112,df=100,wf=3.7,wb=2.8,df_=(10.,15),db_=(-9.,17),jv=22.6,jx=5.6,wt=106,st=1050,gd=100,stat=(10,6,7,5,7))
    normals(c,1.10,2,sHK=dict(sp='mkp:7 knee~:3 | knee:5 | knee+z-.05:6 S:12',h=dict(limb='RK',k=0),kw=dict(mv=[[6,7,0],[14,0,0]])),sHP=dict(sp='prepR:7 crossF~:3 | crossF:4 | crossF+z.03:6 prepR~:4 S:8',kw=dict(mv=[[6,7,0],[12,0,0]])),jHP=dict(sp='hamp+y.12:7 jhp~:2 | jhp:6 | jp:6 ja:8',h=dict(limb='2H')))
    throws(c,1.12)
    c.move('spA','prepR+z-.05:9 prepR+z-.08:3 crossF~:2 | crossF+z.06:6 | crossF:8 S:10',H(108,'RH',(4,-7),k=4,vx=9.,vy=8.,sf='hb'),mv=[[9,13,0],[19,4,0],[24,0,0]],arm=[4,16,1],trail=1,name='Derribo Exprés',vo='sp1')
    c.move('spB','upperp:5 upper~:2 | upper+y.10:4 | upperF+y.34:6 | upperF+y.10:10 pj:6 S:8',[H(80,'RH',(0,-16),k=2,vx=2.5,vy=17.,j=1,sf='hh'),H(44,'RH',(0,-16),k=2,vx=3.,vy=15.,j=1,sf='hh')],mv=[[7,3,0]],inv=[[0,8,STRIKE|THROW]],trail=1,name='Gancho de Grúa',vo='sp2')
    c.move('spC','hamp:12 hamp+h.03:4 hamM:3 | ham:5 | ham+h.02:14 S:10',H(96,'2H',(6,-4),lv=3,k=5,vy=14.,vx=3.,sf='hb'),mv=[[8,5,0],[19,0,0]],pj=[[20,pj(c,sp='grieta',vx=8.,life=20,w=46,h=40,y=30,x=110,d=40,k=3,lv=2,n=1,gd=10)]],shake=[20,10],name='Martillazo Municipal',vo='sp3')
    c.move('spD','gr~:4 gr:4 | gr+z.05:4 | gr:10 S:14',None,thr=dict(t0=8,t1=11,r=108,to='spDx',ut=1),mv=[[3,6,0],[11,0,0]],name='Abrazo del Norte',vo='sp4')
    script(c,'spDx','gr:4 hug:6 hug+h-.02@grito:7 hug+h.01@grito:7 hug+h-.02@grito:7 lift:9 lift+h.02:7 toss:4 toss+h.02:14 S:9',[(0,70,0,'held'),(8,44,14,'held'),(16,44,18,'H2'),(24,44,14,'held'),(31,44,18,'H2'),(40,8,150,'A2'),(46,10,160,'A2'),(50,64,40,'A3')],[(12,30,0),(20,30,0),(28,30,0),(52,95,3)],52,(5.,8.))
    c.move('su1','prepR:3 cross~:1 | cross:3 | jabp:2 jab~:1 | jab:3 | prepR:2 | crossF:3 | hookp:3 | hook:3 | upperp:5 upper~:2 | upper+y.12:5 | upperF+y.3:10 pj:6 S:10',[H(44,'RH',(12,-2),j=0,ps=3,hp=6),H(40,'LH',(12,-2),j=0,ps=3,hp=6),H(44,'RH',(12,-2),j=0,ps=3,hp=6),H(48,'RH',(14,-2),j=0,ps=3,hp=6),H(110,'RH',(0,-18),k=2,vx=4.,vy=18.,j=0,hp=18,sf='hb')],mv=[[0,9,0],[24,5,0],[32,0,0]],inv=[[0,5,ALL_INV]],cost=1,flash=30,trail=2,name='Orden de Derribo',vo='su1')
    c.move('su2','hamp:10 hamp+h.04:6 hamM:2 | gnd:5 | gnd+h.02:20 S:14',H(120,'2H',(10,-6),k=2,vx=3.,vy=18.,hp=16,sf='hb'),pj=[[18,pj(c,sp='grieta',vx=15.,life=46,w=70,h=90,y=60,x=120,d=70,n=3,k=2,lv=2,kx=2.5,ky=15.,gd=16,st=2,hp=6)]],inv=[[0,16,ALL_INV]],shake=[18,24],cost=2,flash=36,trail=2,name='Riff Sísmico',vo='su2')
    c.move('ult','prepR:5 gr~:4 | gr+z.12:8 | gr:14 S:14',H(20,'2H',(20,-14),j=0,sf='hh',to='ultx'),mv=[[3,17,0],[17,3,0],[22,0,0]],inv=[[0,14,ALL_INV]],cost=3,flash=46,trail=2,name='DEMOLICIÓN CONTROLADA',vo='ult')
    script(c,'ultx','gr:6 jabp:3 jab:4 prepR:4 cross:5 hookp:4 hook:5 bodyp:5 body:6 hookp:4 hook:5 upperp:8 upper+y.12:6 upperF+y.2:12 hamp+y.55:12 hamp+y.6:6 ham+y.2:4 gnd:12 pw@grito:16 S:10',[(0,84,0,'held'),(12,88,0,'H1'),(22,92,0,'H2'),(31,92,0,'H1'),(42,92,0,'G2'),(51,92,0,'H2'),(65,92,40,'A1'),(74,86,150,'A1'),(84,84,190,'A2'),(100,90,170,'A2'),(108,110,20,'A3')],[(12,34,0),(21,40,1),(30,40,1),(41,44,1),(50,40,1),(65,62,1),(107,190,3)],108,(6.,14.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    C['fran']=c
    # ============================================================ JOSERRA
    c=Ch('joserra',dict(hip=[0,.88,-.02],hr=[-46,2,0],sp=[-10,6,0],lh=[.10,1.20,.52],rh=[-.16,1.36,.30],lf=[.10,0,.32],rf=[-.14,0,-.32]));common(c,1.1,1,sway=.034,win='air@rie:10 air+h-.03@rie:8 air@rie:8 h2@grito:14',win2='gtr@rie:8 gtr2@grito:8 gtr@rie:8 gtr2@grito:8',intro='gtr@rie:12 gtr2@grito:12 gtr@rie:12 gtr2@grito:12 S:12',taunt='air@rie:10 air+h-.03@rie:8 air@rie:8 S:8')
    c.par=dict(name='JOSERRA',full='JOSERRA',nick='El Esquivador',life=970,pow=93,df=106,wf=4.5,wb=3.9,df_=(12.,13),db_=(-11.5,15),jv=23.2,jx=6.4,wt=100,st=950,gd=95,stat=(6,8,6,10,9),dbi=9)
    normals(c,.95,0,sLP=dict(sp='slapL~:3 | slapL:3 | slapL~:3 S:4'),sHP=dict(sp='backp:5 back~:3 | back:4 | back+z.02:5 S:10'),sHK=dict(sp='mkp:6 side~:3 | side:4 | side~:5 S:10'),fHP=dict(sp='axeU:13 axeD~:3 | axeD:4 | axeD+h-.02:8 S:8',h=dict(limb='RF')),cHP=dict(sp='cup:3 elbow~:3 | elbow+h-.10:4 | elbow+h-.12:7 C:9',h=dict(k=0,limb='RE',adv=(4,-4))))
    throws(c,.95,F=('gr:4 gh:5 spin1:6 spin2:6 tossB:6 tossB:8 S:10',[(0,70,0,'held'),(9,40,8,'H1'),(15,-20,20,'A1'),(21,-50,60,'A2')],23,(-9.,10.),120))
    c.move('spA','gtr:6 gtr+h-.03:5 | gtr2@grito:3 | gtr2+h.02@grito:12 gtr:6 S:9',None,pj=[[12,pj(c,sp='riff',vx=8.5,d=62,w=36,h=52,y=150,life=100,fx=3)]],name='Solo de Guitarra',vo='sp1')
    c.move('spB','upperp:3 elbow~:2 | elbow+y.14:4 | upperF+y.42:6 | upperF+y.1:10 pj:5 S:7',[H(58,'RE',(0,-16),k=2,vx=2.5,vy=16.,j=1),H(38,'RH',(0,-16),k=2,vx=3.,vy=14.,j=1)],mv=[[4,4,0]],inv=[[0,10,ALL_INV]],trail=1,name='Codo Fantasma',vo='sp2')
    c.move('spC','C:3 df+h-.18:5 ball+r-40:4 ball+r90:4 ball+r200:4 C:4 S:6',None,mv=[[2,13,0],[20,3,0],[26,0,0]],inv=[[2,20,ALL_INV]],thru=1,name='Ni Me Viste',vo='sp3')
    c.move('spD','pr:3 pr+h-.02:22 S:14',None,cat=[2,22,'spDx'],name='Contratiempo',vo='sp4')
    c.move('spDx','spin1:3 spin2:3 backp:3 | back:5 | back:8 S:8',H(118,'RH',(14,0),k=4,vx=8.,vy=9.,sf='hb'),mv=[[0,14,0],[7,0,0]],inv=[[0,14,ALL_INV]],thru=1,turn=6,trail=1)
    c.move('su1','spin1:3 | slapL:3 | jabp:2 | back:3 | spin1:3 | side:3 | jabp:2 | elbow:3 | spin2:3 spin1:2 | side+z.05:5 | side~:8 S:12',[H(36,'LH',(12,-2),j=0,ps=3,hp=5),H(38,'RH',(12,-2),j=0,ps=3,hp=5),H(40,'RF',(12,-2),j=0,ps=3,hp=5),H(38,'RE',(14,-2),j=0,ps=3,hp=5),H(105,'RF',(0,-12),k=4,vx=10.,vy=9.,j=0,hp=16,sf='hb')],mv=[[0,11,0],[22,6,0],[30,0,0]],inv=[[0,7,ALL_INV]],cost=1,flash=30,trail=2,name='Bis',vo='su1')
    c.move('su2','pr@rie:3 pr+h-.02@rie:34 S:12',None,cat=[1,36,'su2x'],inv=[[0,2,ALL_INV]],cost=2,flash=36,name='Cara B',vo='su2')
    script(c,'su2x','spin1:4 spin2:4 elbow:5 spin1:4 side:6 mkp:4 hk:6 flip1+y.1:5 flip2+y.35:5 flip3+y.3:5 jd:6 S:12',[(0,70,0,'H1'),(9,80,0,'H1'),(18,96,0,'G2'),(28,100,10,'H2'),(36,100,90,'A1'),(44,100,150,'A2')],[(9,60,1),(18,70,1),(27,70,1),(35,110,3)],46,(8.,8.))
    c.move('ult','air@rie:6 gtr:5 | gtr2+z.06@grito:7 | gtr2:16 S:14',H(20,'2H',(20,-14),j=0,sf='hh',to='ultx',rx=60),mv=[[5,18,0],[16,3,0],[22,0,0]],inv=[[0,15,ALL_INV]],cost=3,flash=46,trail=2,name='ÚLTIMO CONCIERTO',vo='ult')
    script(c,'ultx','gtr@grito:6 gtr2@grito:6 gtr@grito:6 gtr2@grito:6 gtr@grito:6 gtr2@grito:6 axeU@grito:8 axeD@grito:6 spin1:5 spin2:5 side:7 bat1#guit@grito:14 bat2#guit@grito:4 bat3#guit@grito:12 h2@grito:20 S:10',[(0,90,0,'held'),(6,92,8,'H2'),(12,92,0,'H1'),(18,92,8,'H2'),(24,92,0,'H1'),(42,92,0,'G2'),(56,100,0,'Z'),(74,100,0,'Z'),(82,120,20,'A1')],[(6,30,2),(12,30,2),(18,30,2),(24,30,2),(30,30,2),(43,60,1),(58,60,1),(76,185,3)],78,(13.,13.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    c.mv['spAH']['pj'][0][1]=pj(c,sp='riff',vx=11.5,d=72,w=36,h=52,y=150,life=90,fx=3);C['joserra']=c
    # ============================================================ NACHO
    c=Ch('nacho',dict(hip=[0,.91,-.04],hr=[-34,2,0],sp=[-4,8,0],lh=[.06,1.46,.60],rh=[-.10,1.20,.42],lw=[0,-40,0],rw=[0,-40,0],f='open',lf=[.12,0,.34],rf=[-.16,0,-.32]));common(c,.85,win='thk:16 thk+h.01:14 thk:16',win2='cr:14 cr+h.015:16 cr:16',intro='thk:26 cr:14 cr:20 S:12',taunt='thk@rie:10 thk+h.02@rie:12 thk@rie:12 S:8')
    c.par=dict(name='NACHO',full='NACHO',nick='El Muro',life=1080,pow=98,df=90,wf=3.4,wb=3.,df_=(9.,16),db_=(-9.,17),jv=22.4,jx=5.2,wt=104,st=1100,gd=140,stat=(7,5,10,6,8),gc=1)
    normals(c,1.,1,sLP=dict(sp='slapL~:4 | slapL:3 | slapL~:4 S:4'),sHP=dict(sp='palmp:6 palm1~:3 | palm1:4 | palm1+z.02:5 S:10'),sHK=dict(sp='mkp:7 mk~:3 | mk:4 | mk~:6 S:11',h=dict(ps=13)),cHP=dict(sp='cup:4 palm+h-.14~:3 | palm+h-.12:5 | palm+h-.14:7 C:9',h=dict(k=0,limb='2H',adv=(3,-3),ps=14)))
    throws(c,1.)
    c.move('spA','palmp:7 palm~:3 | palm:4 | palm:14 S:9',H(70,'2H',(2,-6),ps=13,fx=1),pj=[[11,pj(c,sp='muro',vx=0.,life=95,x=120,y=70,w=30,h=74,d=48,n=2,k=0,wall=1,hs=26,fx=5)]],refl=[4,14],name='Tabique',vo='sp1')
    c.move('spB','B:3 palmp+h-.1:4 palm+h.02~:2 | palm+y.05:4 | palm+y.08:4 | palm:12 S:9',[H(54,'2H',(6,-12),k=2,vx=3.,vy=14.,j=1),H(48,'2H',(0,-12),k=2,vx=5.,vy=15.,j=1)],inv=[[0,7,STRIKE]],arm=[7,12,2],mv=[[7,4,0],[14,0,0]],name='Andamio',vo='sp2')
    c.move('spC','B+z.02:3 pr:4 pr+h-.02:22 S:12',None,cat=[1,28,'spCx'],name='Junta de Dilatación',vo='sp3')
    c.move('spCx','palmp:4 palm~:2 | palm+z.05:5 | palm:10 S:9',H(120,'2H',(16,0),k=4,vx=10.,vy=8.,sf='hb'),mv=[[2,9,0],[8,0,0]],inv=[[0,12,ALL_INV]],trail=1)
    c.move('spD','backp:6 | back:4 | spin1:4 spin2:3 | back+z.03:4 | spin1:4 spin2:3 | back+z.05:5 | back~:8 S:12',[H(40,'RH',(14,-2),j=1,ps=4),H(40,'RH',(14,-2),j=1,ps=4),H(56,'RH',(2,-6),k=2,vx=6.,vy=11.,j=1)],mv=[[4,6,0],[28,2,0],[33,0,0]],arm=[4,28,2],trail=1,name='Hormigonera',vo='sp4')
    c.move('su1','palmp:5 palm~:3 | palm:5 | palm+z.02:20 S:12',H(90,'2H',(20,-6),k=0,hp=12),pj=[[8,pj(c,sp='muro',vx=11.,life=80,x=110,y=90,w=44,h=96,d=58,n=4,k=4,kx=8.,ky=9.,hs=30,st=2,hp=6,fx=5,gd=14)]],inv=[[0,8,ALL_INV]],shake=[8,16],cost=1,flash=30,trail=2,name='Muro de Carga',vo='su1')
    c.move('su2','cr@furia:6 pw@grito:8 pw+h.02@grito:10 S:8',None,inv=[[0,24,ALL_INV]],buf=[10,'muro',480],cost=2,flash=36,name='Obra Mayor',vo='su2')
    c.move('ult','B:4 palmp:5 | palm+z.10:7 | palm:16 S:14',H(20,'2H',(20,-14),j=0,sf='hh',to='ultx'),mv=[[4,15,0],[15,3,0],[20,0,0]],inv=[[0,16,ALL_INV]],arm=[0,20,9],cost=3,flash=46,trail=2,name='LICENCIA DE OBRA',vo='ult')
    script(c,'ultx','palm:6 palmp:4 palm1:6 slapL:6 palm1:6 slapL:6 palmp:6 palm+y.05:8 thk@rie:22 cr@rie:14 pt@grito:8 pt@grito:24 S:10',[(0,100,0,'held'),(10,104,0,'H1'),(16,106,0,'H2'),(22,108,0,'H1'),(28,110,0,'H2'),(41,124,40,'A1'),(50,190,0,'Z'),(76,190,0,'Z'),(92,190,0,'G2')],[(10,36,1),(16,36,1),(22,36,1),(28,36,1),(41,70,1),(92,60,5),(100,80,5),(108,130,5)],110,(4.,9.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    C['nacho']=c
    # ============================================================ JOSE POLISIA
    c=Ch('jose',dict(hip=[0,.86,0],hr=[-32,6,0],sp=[-4,14,0],lh=[.16,1.24,.54],rh=[-.26,1.18,.36],lf=[.18,0,.36],rf=[-.22,0,-.32]));common(c,.8,win='pw:12 pw@grito:14 hu@grito:14',win2='cr:14 cr+h.015:16 cr:16',intro='cr:24 pt@grito:12 pt@grito:22 S:12',taunt='pt@grito:10 pt+h.02@grito:14 S:8')
    c.par=dict(name='JOSÉ POLISIA',full='JOSÉ POLISIA',nick='El Tanque',life=1130,pow=110,df=92,wf=3.0,wb=2.4,df_=(8.5,17),db_=(-7.5,19),jv=21.6,jx=4.9,wt=114,st=1200,gd=120,stat=(10,4,9,3,6))
    normals(c,1.12,3,sLP=dict(sp='slapL~:5 | slapL:3 | slapL~:4 S:5'),sHP=dict(sp='hookp:8 hook~:3 | hook:5 | crossF:7 S:10',kw=dict(mv=[[8,6,0],[14,0,0]])),sHK=dict(sp='mkp:8 mk~:3 | mk+z.06:5 | mk~:7 S:11',h=dict(ps=13)),jHP=dict(sp='splash+y.05~:7 | splash+y.05:12 | ja:8',h=dict(limb='body',k=0)),cHK=dict(sp='bodyp+h-.2:7 body+h-.3~:3 | gnd:5 | gnd+h.02:8 C:11',h=dict(limb='RH')))
    throws(c,1.2)
    c.move('spA','backp:7 backp+z-.05:4 | back+z.04:9 | back:9 S:11',H(104,'RH',(4,-6),k=4,vx=9.,vy=8.,sf='hb'),mv=[[7,11.5,0],[20,3,0],[26,0,0]],arm=[5,16,1],trail=1,name='Alto Ahí',vo='sp1')
    c.move('spB','hamp:11 hamp+h.03:4 hamM:3 | ham:5 | ham+h.02:14 S:12',H(112,'2H',(6,-5),lv=3,k=5,vy=15.,vx=3.,sf='hb'),mv=[[6,5.5,0],[18,0,0]],arm=[4,17,1],shake=[18,12],name='Porrazo Reglamentario',vo='sp2')
    c.move('spC','gr~:5 gr:4 | gr+z.08:4 | gr:12 S:15',None,thr=dict(t0=9,t1=12,r=132,to='spCx',ut=1),mv=[[4,7,0],[12,0,0]],name='Al Furgón',vo='sp3')
    script(c,'spCx','gr:4 lift:9 lift+h.03@grito:16 lift+z.05@grito:6 toss+y.12:4 gnd:12 S:12',[(0,74,0,'held'),(10,6,150,'A2'),(26,6,170,'A2'),(32,20,175,'A2'),(37,70,30,'inv')],[(38,185,3)],39,(4.,9.),shake=[38,18])
    c.move('spD','pr:3 pr+h-.02:20 S:16',None,cat=[2,22,'spCx',1],name='Control Policial',vo='sp4')
    c.move('su1','pj:6 ju+y.1:3 splash+y.45:4 | splash+y.35:16 | gnd:14 S:14',H(230,'body',(0,-10),lv=3,k=5,vx=3.,vy=16.,hp=20,sf='hb'),mv=[[6,9,0],[30,0,0]],inv=[[0,12,ALL_INV]],shake=[28,20],cost=1,flash=30,trail=2,name='Redada',vo='su1')
    c.move('su2','backp:5 | back:4 | spin1:3 spin2:3 | back:4 | spin1:3 spin2:3 | back:4 | spin1:3 spin2:3 | back:4 | hamp:7 hamM:2 | ham:5 | ham+h.02:16 S:12',[H(56,'RH',(14,-2),j=0,ps=3,hp=8),H(56,'RH',(14,-2),j=0,ps=3,hp=8),H(56,'RH',(14,-2),j=0,ps=3,hp=8),H(56,'RH',(16,-2),j=0,ps=2,hp=8),H(130,'2H',(0,-12),k=5,vx=4.,vy=17.,j=0,hp=20,sf='hb')],mv=[[2,7.5,0],[42,3,0],[48,0,0]],arm=[2,44,9],inv=[[0,6,ALL_INV]],cost=2,flash=36,trail=2,name='Cordón Policial',vo='su2')
    c.move('ult','pt@grito:7 gr~:4 | gr+z.14:9 | gr:16 S:14',H(20,'2H',(20,-14),j=0,sf='hh',to='ultx'),mv=[[7,16,0],[19,3,0],[24,0,0]],inv=[[0,16,ALL_INV]],arm=[0,20,9],cost=3,flash=46,trail=2,name='DETENCIÓN PREVENTIVA',vo='ult')
    script(c,'ultx','gr:5 hug@grito:9 hug+h-.03@grito:8 lift:9 toss:4 gnd:10 gr+h-.1:8 lift:10 lift+t120@grito:7 lift+t240@grito:7 lift@grito:7 lift+t120@grito:7 lift+t240@grito:7 toss:5 pw@grito:20 S:10',[(0,80,0,'held'),(8,48,14,'held'),(18,8,150,'A2'),(27,80,10,'inv'),(38,80,0,'D'),(46,70,20,'held'),(56,4,160,'A2'),(63,-4,165,'A3'),(70,4,165,'A2'),(77,-4,165,'A3'),(84,4,165,'A2'),(90,30,150,'A2')],[(8,40,1),(16,40,1),(28,110,3),(63,40,1),(72,40,1),(81,40,1),(94,160,3)],95,(15.,13.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    C['jose']=c
    # ============================================================ JOAQUIN
    c=Ch('joaquin',dict(hip=[0,.93,.02],hr=[-46,2,0],sp=[-8,6,0],lh=[.04,1.44,.46],rh=[-.12,1.42,.24],lf=[.08,0,.26],rf=[-.12,.03,-.30],rfr=[-52,26,0]));common(c,1.15,1,sway=.036,win='hu@rie:8 hu+h.05@rie:7 hu@rie:7 h2+h.05@grito:12',win2='cr@rie:12 pt@rie:16 pt@rie:14',intro='jr:8 spin1:5 spin2:5 S:6 jab:4 cross:5 lk:5 S:10',taunt='S+h-.04@rie:6 S+h.02@rie:6 S+h-.04@rie:6 pt@rie:12 S:6')
    c.par=dict(name='JOAQUÍN',full='JOAQUÍN',nick='El Rayo',life=930,pow=88,df=110,wf=5.2,wb=4.4,df_=(14.5,11),db_=(-12.,14),jv=23.6,jx=7.2,wt=94,st=900,gd=90,stat=(5,10,5,8,8),dj=1,chain=1)
    normals(c,.90,-1,sLP=dict(sp='jab~:3 | jab:3 | jabp:3 S:3'),sLK=dict(sp='lkp:2 lk~:2 | lk:3 | lkp:4 S:4'),sHP=dict(sp='prepR:3 cross~:3 | cross:4 | cross~:5 S:8'),sHK=dict(sp='spin1:4 side~:4 | side:4 | side~:5 S:8'),fHP=dict(sp='axeU:12 axeD~:3 | axeD:4 | axeD+h-.02:7 S:7',h=dict(limb='RF')),cHP=dict(sp='flip1+h-.15~:5 | flip1:4 | flip1~:6 C:9',h=dict(limb='RF')))
    throws(c,.9,F=('gr:3 knee:4 gh:3 knee:4 gh:3 hk:6 mk:6 S:8',[(0,68,0,'held'),(5,66,0,'G2'),(9,66,0,'H1'),(12,66,0,'G2'),(20,90,20,'A1')],21,(9.,10.),60))
    c.mv['thF']['scr']['hits']=[[5,24,0],[12,24,0],[20,66,1]]
    c.move('spA','palmp:5 palm1~:3 | palm1:3 | palm1+z.02:11 S:9',None,pj=[[8,pj(c,sp='rayo',vx=13.,d=46,w=36,h=22,y=175,life=70,fx=3,hs=22,bs=15,s=40)]],name='Chispazo',vo='sp1')
    c.move('spB','flip1+h-.15~:4 | flip1+y.12:4 | flip2+y.30:5 | flip3+y.25:7 jd:5 pj:4 S:6',[H(56,'RF',(0,-14),k=2,vx=2.,vy=16.,j=1,fx=3),H(40,'RF',(0,-14),k=2,vx=3.,vy=14.,j=1,fx=3)],mv=[[3,3,0]],inv=[[0,6,STRIKE|THROW]],trail=1,name='Rayo Ascendente',vo='sp2')
    c.move('spC','df:4 | thrust+z.04:5 | thrust:6 S:8',H(66,'RH',(3,-3),fx=3),mv=[[3,24,0],[9,5,0],[13,0,0]],thru=1,trail=1,name='Cortocircuito',vo='sp3')
    c.move('spD','lkp:3 | lk:2 | lkp:1 | mk:2 | mkp:1 | lk:2 | lkp:1 | hk:2 | mkp:1 | mk:2 | mkp:2 | side:4 | side~:5 S:8',[H(20,'LF',(14,2),j=0,ps=3,hp=4),H(20,'RF',(14,2),j=0,ps=3,hp=4),H(20,'LF',(14,2),j=0,ps=3,hp=4),H(20,'RF',(14,2),j=0,ps=3,hp=4),H(20,'RF',(14,2),j=0,ps=3,hp=4),H(48,'RF',(4,-4),j=1,ps=11,hp=9,fx=3)],mv=[[0,4,0],[20,0,0]],name='Ráfaga',vo='sp4')
    c.move('su1','jab~:2 | jab:2 | prepR:1 | cross:2 | jabp:1 | jab:2 | lkp:1 | lk:2 | mkp:1 | mk:2 | prepR:1 | cross:2 | hookp:1 | hook:2 | mkp:1 | hk:2 | upperp:3 flip1:1 | flip1+y.15:4 | flip2+y.35:5 flip3+y.3:6 jd:5 S:9',[H(24,l,(12,-2),j=0,ps=2,hp=4,fx=3) for l in('LH','RH','LH','LF','RF','RH','RH','RF')]+[H(100,'RF',(0,-14),k=2,vx=3.,vy=18.,j=0,hp=16,fx=3,sf='hb')],mv=[[0,12,0],[8,7,0],[28,3,0],[32,0,0]],inv=[[0,4,ALL_INV]],cost=1,flash=30,trail=2,name='Alto Voltaje',vo='su1')
    c.move('su2','palmp:6 h2@grito:5 | h2+h.02@grito:4 | h2@grito:26 S:10',None,pj=[[11,pj(c,sp='trueno',vx=0.,life=16,x=120,y=230,w=46,h=250,d=58,n=2,k=2,kx=1.,ky=15.,fx=3,hp=6,st=2)],[18,pj(c,sp='trueno',vx=0.,life=16,x=260,y=230,w=46,h=250,d=58,n=2,k=2,kx=1.,ky=15.,fx=3,hp=6,st=2)],[25,pj(c,sp='trueno',vx=0.,life=16,x=400,y=230,w=46,h=250,d=66,n=2,k=2,kx=3.,ky=16.,fx=3,hp=8,st=2)]],inv=[[0,12,ALL_INV]],shake=[12,24],cost=2,flash=36,name='Tormenta de Levante',vo='su2')
    c.move('ult','df:4 jab~:3 | thrust+z.1:8 | thrust:14 S:12',H(20,'RH',(20,-14),j=0,sf='hh',to='ultx'),mv=[[3,24,0],[13,3,0],[18,0,0]],inv=[[0,12,ALL_INV]],cost=3,flash=46,trail=2,name='APAGÓN GENERAL',vo='ult')
    script(c,'ultx','thrust:5 jab:3 cross:3 jab:3 cross:3 lk:3 mk:3 hk:3 side:3 jab:3 cross:3 jab:3 cross:3 hook:3 lk:3 mk:3 side:4 spin1:3 spin2:3 crescent:4 flip1+y.15:4 flip2+y.45:5 flip3+y.8:6 dive+y.7@grito:8 dive@grito:5 gnd:8 hu@rie:18 S:8',[(0,90,0,'held'),(6,90,0,'H1'),(14,92,0,'H2'),(22,94,0,'G2'),(30,96,0,'H1'),(38,96,0,'H2'),(48,98,0,'G2'),(58,100,0,'H2'),(66,96,60,'A1'),(76,90,180,'A2'),(90,90,190,'A2'),(100,96,30,'A3')],[(6+i*3,14,2) for i in range(16)]+[(58,30,1),(64,60,1),(99,170,3)],101,(7.,13.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    c.mv['spAH']['pj'][0][1]=pj(c,sp='rayo',vx=17.,d=54,w=36,h=22,y=175,life=60,fx=3,hs=23,bs=15,s=45);C['joaquin']=c
    more()
    for c in C.values():
        for n in list(c.mv):
            m=c.mv[n];m.setdefault('can',0);k=c.par['pow']/100
    return C
def more():
    # ============================================================ MIMOUN
    c=Ch('mimoun',dict(hip=[0,.90,0],hr=[-50,2,0],sp=[-10,6,0],lh=[.02,1.30,.56],rh=[-.12,1.40,.26],lf=[.08,0,.30],rf=[-.12,0,-.32]));common(c,1.05,win='thk@rie:12 pt@rie:14 pt+h.02@rie:14',win2='cr@rie:14 cr+h.015@rie:16 cr@rie:16',intro='thk@rie:20 pt@rie:14 pt@rie:16 S:12',taunt='thk@rie:10 thk+h.02@rie:10 pt@rie:12 S:8')
    c.par=dict(name='MIMOUN',full='MIMOUN EL REGATE',nick='El Rey del Regateo',life=980,pow=98,df=101,wf=4.4,wb=3.6,df_=(11.5,14),db_=(-10.5,16),jv=23.,jx=6.2,wt=100,st=980,gd=100,stat=(7,8,7,7,9))
    normals(c,1.,0,sHP=dict(sp='backp:5 elbow~:2 | elbow+z.04:4 | elbow:6 S:9',h=dict(limb='RE',adv=(4,-2)),kw=dict(mv=[[4,7,0],[9,0,0]])),sHK=dict(sp='mkp:5 crescent~:4 | crescent:4 | mk:4 hkF:5 S:8'),sLP=dict(sp='slapL~:3 | slapL:3 | slapL~:3 S:4'))
    throws(c,.98)
    c.move('spA','thr1#tetera:9 thr2#tetera~:3 | thr2#tetera:3 | thr2#tetera+z.02:10 S:9',None,pj=[[12,pj(c,sp='te',vx=8.,vy=8.,g=.42,d=60,w=30,h=28,y=200,life=80,fx=4,hs=26)]],name='Té Hirviendo',vo='sp1')
    c.move('spB','mkp+h-.08:4 crescent~:3 | crescent+y.10:4 | flip1+y.25:5 | flip1+y.1:9 pj:5 S:8',[H(66,'RF',(0,-15),k=2,vx=2.5,vy=16.,j=1),H(42,'RF',(0,-15),k=2,vx=3.,vy=14.,j=1)],mv=[[4,4,0]],inv=[[0,7,STRIKE|THROW]],trail=1,name='Media Luna',vo='sp2')
    c.move('spC','pr:3 pr+h-.02:20 S:13',None,cat=[2,21,'spCx'],name='Ni Pa Ti Ni Pa Mí',vo='sp3')
    c.move('spCx','spin1:3 elbow~:2 | elbow+z.05:4 | hookp:4 | hook:5 | hook:7 S:8',[H(50,'RE',(20,0),j=0,ps=3),H(76,'RH',(4,0),k=4,vx=9.,vy=8.,sf='hb')],mv=[[0,10,0],[14,0,0]],inv=[[0,14,ALL_INV]],trail=1)
    c.move('spD','pj:5 dropk+y.12~:3 | dropk+y.22:12 | jd+y.05:5 pj:5 S:7',H(92,'2F',(2,-7),k=4,vx=9.,vy=8.,sf='hh'),mv=[[5,12.5,0],[22,4,0],[28,0,0]],inv=[[5,14,PROJ]],trail=1,name='Patada del Gurugú',vo='sp4')
    c.move('su1','slapL~:2 | slapL:3 | palmp:2 | palm1:3 | backp:2 | elbow:3 | mkp:2 | mk:3 | spin1:3 spin2:2 | crescent:4 | crescent~:4 | flip1+y.15:5 | flip1+y.1:8 pj:4 S:9',[H(34,'LH',(12,-2),j=0,ps=2,hp=5),H(36,'RH',(12,-2),j=0,ps=2,hp=5),H(38,'RE',(12,-2),j=0,ps=2,hp=5),H(38,'RF',(12,-2),j=0,ps=2,hp=5),H(44,'RF',(14,-2),j=0,ps=2,hp=6),H(92,'RF',(0,-14),k=2,vx=4.,vy=17.,j=0,hp=16,sf='hb')],mv=[[0,11,0],[22,5,0],[34,0,0]],inv=[[0,5,ALL_INV]],cost=1,flash=30,trail=2,name='Siete Hierbabuenas',vo='su1')
    c.move('su2','thr1#tetera:7 | thr2#tetera:3 | thr1#tetera:6 | thr2#tetera:3 | thr1#tetera:6 | thr2#tetera:3 | thr2:16 S:11',None,pj=[[8,pj(c,sp='te',vx=12.,vy=6.,g=.42,d=62,w=34,h=32,y=200,life=80,fx=4,st=1,hs=34,hp=8)],[17,pj(c,sp='te',vx=10.,vy=9.,g=.42,d=62,w=34,h=32,y=200,life=80,fx=4,st=1,hs=34,hp=8)],[26,pj(c,sp='tetera',vx=11.,vy=8.,g=.42,d=190,w=44,h=40,y=200,life=90,fx=4,k=2,kx=5.,ky=15.,st=1,hp=16)]],inv=[[0,9,ALL_INV]],cost=2,flash=36,name='Regateo Final',vo='su2')
    c.move('ult','thk@rie:6 slapL~:4 | slapL+z.1:7 | slapL:15 S:14',H(20,'LH',(20,-14),j=0,sf='hh',to='ultx'),mv=[[5,19,0],[16,3,0],[21,0,0]],inv=[[0,14,ALL_INV]],cost=3,flash=46,trail=2,name='LA ÚLTIMA OFERTA',vo='ult')
    script(c,'ultx','slapL:6 palm1:6 slapL:6 palm1:6 elbow:7 thk@rie:20 spin1:4 spin2:4 crescent:7 mkp:4 side:6 upperp:6 upper+y.15:7 thr1#tetera+y.1@grito:12 thr2#tetera@grito:6 thr2:12 pt@rie:16 S:10',[(0,92,0,'held'),(6,92,0,'H1'),(12,92,0,'H2'),(18,92,0,'H1'),(26,96,0,'G2'),(36,130,0,'Z'),(56,110,0,'Z'),(62,110,0,'H2'),(72,112,0,'G2'),(84,110,60,'A1'),(98,120,170,'A2'),(108,130,90,'A2')],[(6,34,0),(12,34,0),(18,34,0),(25,50,1),(59,56,1),(69,56,1),(82,60,1),(107,150,4)],110,(9.,12.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    c.mv['spAH']['pj'][0][1]=pj(c,sp='te',vx=11.5,vy=8.,g=.42,d=70,w=30,h=28,y=200,life=80,fx=4,hs=28);C['mimoun']=c
    # ============================================================ HABIBA
    c=Ch('habiba',dict(hip=[0,.86,0],hr=[-34,6,0],sp=[-4,12,0],lh=[.14,1.28,.50],rh=[-.22,1.22,.34],lf=[.16,0,.34],rf=[-.20,0,-.32]));common(c,.82,win='lift#bulto@rie:12 lift+h.03#bulto@rie:12 lift#bulto@rie:14',win2='cr:14 cr+h.015:16 cr:16',intro='lift#bulto:26 toss#bulto:6 pw@furia:16 S:12',taunt='pw@rie:8 pt@rie:16 S:8')
    c.par=dict(name='HABIBA',full='HABIBA',nick='La Porteadora',life=1100,pow=108,df=94,wf=3.3,wb=2.6,df_=(9.,16),db_=(-8.,18),jv=21.8,jx=5.,wt=112,st=1150,gd=115,stat=(9,5,9,4,7))
    normals(c,1.08,2,sLP=dict(sp='slapL~:4 | slapL:3 | slapL~:4 S:4'),sHP=dict(sp='bat1#bulto:8 bat2#bulto~:3 | bat2#bulto:4 | bat3#bulto:7 S:11',h=dict(limb='PR',ps=12),kw=dict(mv=[[8,4,0],[13,0,0]])),sHK=dict(sp='mkp:7 mk~:3 | mk:4 | mk~:7 S:10'),jHP=dict(sp='hamp+y.12#bulto:7 jhp#bulto~:3 | jhp#bulto:7 | jp:6 ja:8',h=dict(limb='PR')),fHP=dict(sp='hamp#bulto:14 hamM#bulto:3 | ham#bulto:4 | ham#bulto:9 S:11',h=dict(limb='PR')))
    throws(c,1.18)
    c.move('spA','thr1#bulto:11 thr2#bulto~:3 | thr2:3 | thr2+z.02:15 S:11',None,pj=[[14,pj(c,sp='bulto',vx=9.5,vy=6.,g=.40,d=90,w=46,h=42,y=170,life=80,fx=1,k=4,kx=8.,ky=8.,hs=28,s=95,bo=1)]],name='Bulto Va',vo='sp1')
    c.move('spB','cup#bulto:6 lift#bulto~:3 | lift#bulto+y.05:6 | lift+h.03#bulto:12 S:12',H(98,'PR',(0,-13),k=2,vx=3.,vy=17.,sf='hb'),inv=[[0,6,STRIKE]],arm=[5,14,1],name='Carga Vertical',vo='sp2')
    c.move('spC','df+h-.05:8 elbow~:3 | elbow+z.05:9 | elbow:9 S:12',H(90,'body',(3,-7),k=4,vx=9.,vy=7.,sf='hb'),mv=[[7,12,0],[21,3,0],[27,0,0]],arm=[4,20,2],trail=1,name='Aquí Paso Yo',vo='sp3')
    c.move('spD','gr~:4 gr:5 | gr+z.05:4 | gr:12 S:14',None,thr=dict(t0=9,t1=12,r=112,to='spDx',ut=1),mv=[[3,6,0],[12,0,0]],name='Porte Pagado',vo='sp4')
    script(c,'spDx','gr:4 lift:9 lift+h-.03:8 lift+h.03:8 lift+h-.03:8 toss+y.1:4 gnd:12 S:12',[(0,72,0,'held'),(10,4,140,'A2'),(18,4,132,'A2'),(26,4,142,'A2'),(34,4,132,'A2'),(40,72,24,'inv')],[(41,195,3)],42,(5.,9.),shake=[41,18])
    c.move('su1','pj:5 hamp#bulto+y.45:8 | jhp#bulto+y.25:8 | ham#bulto:5 | gnd:16 S:12',[H(70,'PR',(20,-10),lv=3,k=5,vx=1.,vy=8.,j=0,hp=8),H(180,'PR',(0,-12),k=5,vx=4.,vy=17.,j=0,hp=20,sf='hb')],mv=[[5,9.5,0],[21,2,0],[26,0,0]],inv=[[0,13,ALL_INV]],shake=[21,22],cost=1,flash=30,trail=2,name='Ochenta Kilos',vo='su1')
    c.move('su2','bat1#bulto:6 | bat2#bulto:4 | bat3#bulto:4 spin2#bulto:4 | bat2#bulto:4 | bat3#bulto:4 spin2#bulto:4 | bat2#bulto:4 | bat3#bulto:4 hamp#bulto:7 | ham#bulto:5 | gnd:16 S:12',[H(72,'PR',(18,-2),j=0,ps=3,hp=9),H(72,'PR',(18,-2),j=0,ps=3,hp=9),H(72,'PR',(18,-2),j=0,ps=3,hp=9),H(135,'PR',(0,-12),k=5,vx=4.,vy=17.,j=0,hp=20,sf='hb')],mv=[[2,8,0],[34,3,0],[44,0,0]],arm=[2,40,9],inv=[[0,7,ALL_INV]],cost=2,flash=36,trail=2,name='Doble Viaje',vo='su2')
    c.move('ult','df+h-.05@furia:7 elbow~:3 | elbow+z.12@grito:9 | elbow:15 S:14',H(20,'body',(20,-14),j=0,sf='hb',to='ultx'),mv=[[6,18,0],[19,3,0],[24,0,0]],inv=[[0,15,ALL_INV]],arm=[0,20,9],cost=3,flash=46,trail=2,name='FRONTERA CERRADA',vo='ult')
    script(c,'ultx','elbow:6 slapL@grito:6 palm1@grito:6 slapL@grito:6 gr:6 lift:9 toss:4 gnd:8 bat1#bulto@grito:9 bat2#bulto@grito:5 bat3#bulto:8 spin2#bulto:4 bat2#bulto@grito:5 bat3#bulto:6 hamp#bulto+y.4@grito:12 ham#bulto@grito:5 gnd:14 cr@serio:16 S:10',[(0,96,0,'held'),(6,96,0,'H1'),(12,96,0,'H2'),(18,96,0,'H1'),(26,70,10,'held'),(36,6,140,'A2'),(42,90,10,'inv'),(52,110,0,'Z'),(60,110,0,'G2'),(72,112,0,'Z'),(80,114,0,'H2'),(96,110,0,'Z'),(104,110,0,'D')],[(6,34,1),(12,34,1),(18,34,1),(41,80,3),(60,64,1),(76,64,1),(103,190,3)],106,(5.,15.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    c.mv['spAH']['pj'][0][1]=pj(c,sp='bulto',vx=13.,vy=6.,g=.40,d=104,w=46,h=42,y=170,life=80,fx=1,k=4,kx=9.,ky=8.,hs=28,s=105,bo=1);C['habiba']=c
    # ============================================================ JONI
    c=Ch('joni',dict(hip=[0,.90,-.02],hr=[-44,-2,0],sp=[-8,2,0],hd=[-24,-4,6],lh=[.14,1.22,.56],rh=[-.20,1.16,.34],lf=[.10,0,.32],rf=[-.14,.02,-.32],f='relax'));common(c,1.1,1,sway=.036,win='hu@rie:8 pt@rie:14 cr@rie:16',win2='jr@rie:10 pt@rie:16 pt@rie:12',intro='jr@rie:18 pt@rie:12 pt+h.02@rie:12 S:10',taunt='jr@rie:8 pt@grito:10 pt+h.02@grito:10 S:6')
    c.par=dict(name='EL JONI',full='EL JONI',nick='El Cani del Barrio',life=950,pow=94,df=105,wf=4.7,wb=3.9,df_=(13.,12),db_=(-11.,15),jv=23.4,jx=6.8,wt=97,st=930,gd=92,stat=(6,9,6,8,7),chain=1)
    normals(c,.95,0,sHP=dict(sp='hookp:4 hook~:3 | hook:4 | crossF:5 S:9'),sHK=dict(sp='spin1:4 hk~:4 | hk:4 | hkF:5 S:8'),sLK=dict(sp='mkp:3 mk~:2 | mk:3 | mkp:4 S:4',h=dict(limb='RF')),fHP=dict(sp='axeU:12 axeD~:3 | axeD:4 | axeD+h-.02:7 S:7',h=dict(limb='RF')),cHK=dict(sp='swp:4 slide~:3 | slide:5 | swF:7 C:11',kw=dict(mv=[[5,8,0],[13,0,0]])))
    throws(c,.95,F=('gr:3 gh:4 knee:4 gh:3 slapL@rie:5 mk:5 mk~:6 S:8',[(0,68,0,'held'),(8,66,0,'G2'),(15,68,0,'H1'),(21,88,14,'A1')],22,(9.,9.),60))
    c.mv['thF']['scr']['hits']=[[8,30,0],[15,20,0],[21,66,1]]
    c.move('spA','thr1:8 thr2~:3 | thr2:3 | thr2+z.02:9 S:8',None,pj=[[11,pj(c,sp='petardo',vx=7.5,vy=7.,g=.45,d=74,w=22,h=22,y=190,life=52,fx=4,k=2,kx=4.,ky=11.,hs=26,bo=1,boom=1)]],name='Petardo de los Gordos',vo='sp1')
    c.move('spB','flip1+h-.15~:4 | flip1+y.12:4 | flip2+y.28:5 | flip3+y.2:7 jd:5 pj:4 S:8',[H(60,'RF',(0,-15),k=2,vx=2.5,vy=16.,j=1),H(40,'RF',(0,-15),k=2,vx=3.,vy=14.,j=1)],mv=[[3,3.5,0]],inv=[[0,6,STRIKE|THROW]],trail=1,name='Voltereta Guapa',vo='sp2')
    c.move('spC','spin1:4 | side:4 | spin1:3 spin2:3 | crescent:4 | spin1:3 spin2:3 | side+z.04:5 | side~:6 S:9',[H(36,'RF',(16,-2),j=1,ps=3),H(36,'RF',(16,-2),j=1,ps=3),H(50,'RF',(3,-5),k=4,vx=7.,vy=9.,j=1)],mv=[[2,7.5,0],[26,2,0],[31,0,0]],trail=1,name='Caballito',vo='sp3')
    c.move('spD','swp:4 slide~:3 | slide:10 | swF:8 C:5 S:6',H(66,'RF',(2,-9),lv=2,k=3),mv=[[5,13,0],[17,3,0],[24,0,0]],trail=1,name='Derrape',vo='sp4')
    c.move('su1','mkp:2 | mk:3 | mkp:1 | hk:3 | spin1:2 | side:3 | spin1:2 spin2:2 | crescent:3 | mkp:2 | hk:3 | flip1+h-.1:4 | flip1+y.18:5 | flip2+y.4:5 flip3+y.3:5 jd:5 S:9',[H(34,'RF',(14,-2),j=0,ps=2,hp=5),H(34,'RF',(14,-2),j=0,ps=2,hp=5),H(36,'RF',(14,-2),j=0,ps=2,hp=5),H(36,'RF',(14,-2),j=0,ps=2,hp=5),H(36,'RF',(14,-2),j=0,ps=2,hp=5),H(98,'RF',(0,-14),k=2,vx=4.,vy=17.,j=0,hp=16,sf='hb')],mv=[[0,12,0],[20,6,0],[33,0,0]],inv=[[0,5,ALL_INV]],cost=1,flash=30,trail=2,name='Tubarro',vo='su1')
    c.move('su2','thr1@rie:6 | thr2@rie:3 | thr1@rie:4 | thr2@rie:3 | thr1@rie:4 | thr2@rie:3 | thr1@rie:4 | thr2@rie:3 | cr@rie:14 S:8',None,pj=[[7+i*7,pj(c,sp='petardo',vx=5.+i*3.,vy=8.,g=.45,d=74,w=26,h=26,y=190,life=60,fx=4,k=2,kx=2.,ky=14.,hs=30,bo=1,boom=1,st=1)] for i in range(4)],inv=[[0,9,ALL_INV]],cost=2,flash=36,name='Traca Final',vo='su2')
    c.move('ult','jr@rie:7 mkp:3 | mk+z.08:7 | mk:15 S:14',H(20,'RF',(20,-14),j=0,sf='hh',to='ultx'),mv=[[6,20,0],[16,3,0],[21,0,0]],inv=[[0,14,ALL_INV]],cost=3,flash=46,trail=2,name='¿QUÉ MIRAS, PRIMO?',vo='ult')
    script(c,'ultx','mk:5 hk:5 spin1:3 side:5 spin1:3 spin2:3 crescent:5 slapL@rie:5 palm1@rie:5 slapL@rie:5 jr@rie:16 pt@rie:14 thr1@rie:7 thr2@rie:5 cr@rie:18 flip1+y.1:5 flip2+y.4:5 flip3+y.3:5 jd:5 cr@rie:12 S:8',[(0,96,0,'held'),(6,96,0,'H2'),(14,98,0,'H1'),(24,98,0,'G2'),(30,92,0,'H1'),(35,92,0,'H2'),(40,92,0,'H1'),(48,130,0,'Z'),(82,150,0,'Z'),(94,150,0,'Z'),(112,130,60,'A1'),(118,130,150,'A2')],[(6,40,1),(13,40,1),(24,44,1),(29,20,0),(34,20,0),(39,20,0),(94,110,4),(113,150,1)],119,(9.,10.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    c.mv['spAH']['pj'][0][1]=pj(c,sp='petardo',vx=11.,vy=7.,g=.45,d=86,w=22,h=22,y=190,life=52,fx=4,k=2,kx=4.,ky=11.,hs=26,bo=1,boom=1);C['joni']=c
    # ============================================================ ISSA
    c=Ch('issa',dict(hip=[0,.91,.02],hr=[-42,4,0],sp=[-6,8,0],lh=[.10,1.34,.44],rh=[-.18,1.30,.22],lf=[.10,.0,.28],rf=[-.14,.02,-.30],rfr=[-52,20,0]));common(c,1.1,1,sway=.026,win='h2@rie:8 h2+h.05@rie:8 h2@rie:8 hu@rie:12',win2='cr@feliz:14 pt@feliz:14 pt@feliz:14',intro='jr:10 lkp#balon:8 lkp+h.02#balon:8 mkp#balon2:8 S:12',taunt='pt@rie:8 pt+h.02@rie:12 S:6')
    c.par=dict(name='ISSA',full='ISSA',nick='El Delantero',life=960,pow=95,df=104,wf=4.8,wb=4.,df_=(13.,13),db_=(-11.5,15),jv=25.,jx=7.2,wt=97,st=940,gd=92,stat=(6,9,6,9,8),dj=1)
    normals(c,.97,0,sHP=dict(sp='prepR:5 cross~:2 | cross:4 | cross~:5 S:9'),sHK=dict(sp='mkp:5 crescent~:3 | crescent:4 | hkF:6 S:8'),cHK=dict(sp='swp:4 slide~:3 | slide:5 | swF:7 C:11',kw=dict(mv=[[5,8,0],[13,0,0]])),jHK=dict(sp='jk~:4 dropk+y.05~:3 | dropk+y.05:7 | ja:10',h=dict(limb='2F')),fHP=dict(sp='flip1:8 flip2+y.2:7 | flip3+y.15:4 | jd:7 S:8',h=dict(limb='2F'),kw=dict(mv=[[4,6,0],[20,0,0]])))
    throws(c,.97)
    c.move('spA','mkp#balon2:7 mkp+h-.03#balon2:4 | mk:3 | mk+z.02:8 hkF:5 S:7',None,pj=[[11,pj(c,sp='balon',vx=11.5,d=64,w=28,h=28,y=130,life=90,fx=1,hs=24)]],name='Volea',vo='sp1')
    c.move('spB','pj:4 knee~:2 | knee+y.18:4 | knee+y.42:7 | ja+y.2:8 pj:4 S:7',[H(66,'RK',(0,-15),k=2,vx=2.5,vy=17.,j=1),H(40,'RK',(0,-15),k=2,vx=3.,vy=14.,j=1)],mv=[[4,5,0]],inv=[[0,7,STRIKE|THROW]],trail=1,name='Salto de Altura',vo='sp2')
    c.move('spC','C:3 ball+r-40:4 ball+r80:4 ball+r200:4 C:3 mkp:2 | side:4 | side~:6 S:8',H(60,'RF',(3,-6)),mv=[[2,12,0],[18,3,0],[24,0,0]],inv=[[2,16,PROJ|STRIKE]],thru=1,name='Regate Rodado',vo='sp3')
    c.move('spD','pj:4 ju+y.2:4 flip2+y.5:5 | flip3+y.45:7 | jd+y.15:6 pj:5 S:6',H(88,'2F',(5,-3),lv=3,k=5,vx=3.,vy=13.,sf='hh'),mv=[[4,8.5,0],[24,3,0],[29,0,0]],inv=[[4,14,THROW]],trail=1,name='Chilena',vo='sp4')
    c.move('su1','mkp:2 | mk:3 | lkp:2 | lk:3 | mkp:2 | hk:3 | spin1:2 | side:3 | pj:3 | knee+y.2:4 | flip2+y.5:5 | flip3+y.4:5 | jd+y.1:8 S:10',[H(36,'RF',(14,-2),j=0,ps=2,hp=5),H(36,'LF',(14,-2),j=0,ps=2,hp=5),H(36,'RF',(14,-2),j=0,ps=2,hp=5),H(36,'RF',(14,-2),j=0,ps=2,hp=5),H(44,'RK',(18,-6),k=2,vx=3.,vy=11.,j=0,hp=6),H(92,'2F',(0,-14),k=5,vx=6.,vy=14.,j=0,hp=16,sf='hb')],mv=[[0,12,0],[18,6,0],[36,0,0]],inv=[[0,5,ALL_INV]],cost=1,flash=30,trail=2,name='Contraataque',vo='su1')
    c.move('su2','mkp#balon2:6 | mk:3 | mkp#balon2:5 | hk:3 | mkp#balon2:6 | side:4 | side:14 S:9',None,pj=[[7,pj(c,sp='balon',vx=14.,d=70,w=30,h=30,y=70,life=90,fx=1,hs=34,st=1,lv=2)],[15,pj(c,sp='balon',vx=14.,d=70,w=30,h=30,y=180,life=90,fx=1,hs=34,st=1)],[24,pj(c,sp='balonf',vx=17.,d=170,w=40,h=40,y=150,life=90,fx=4,k=4,kx=10.,ky=10.,st=1,hp=18)]],inv=[[0,9,ALL_INV]],cost=2,flash=36,name='Hat-trick',vo='su2')
    c.move('ult','lkp#balon:6 mkp:4 | mk+z.08:7 | mk:15 S:14',H(20,'RF',(20,-14),j=0,sf='hh',to='ultx'),mv=[[6,20,0],[17,3,0],[22,0,0]],inv=[[0,15,ALL_INV]],cost=3,flash=46,trail=2,name='GOL EN EL NOVENTA',vo='ult')
    script(c,'ultx','mk:5 lk:5 mk:5 hk:5 knee:6 knee+y.2:6 flip2+y.5:5 flip3+y.4:6 jd:5 db:6 jr@serio:16 df@furia:8 mkp#balon2@furia:8 hk@grito:5 hkF:10 h2@rie:10 h2+h.05@rie:14 S:8',[(0,96,0,'held'),(5,96,0,'G2'),(10,96,0,'H1'),(15,96,0,'H2'),(24,86,10,'G2'),(30,86,60,'A1'),(38,90,120,'A2'),(44,110,20,'A3'),(54,230,0,'Z'),(92,230,0,'Z'),(98,240,0,'H2')],[(5,36,1),(10,36,1),(15,36,1),(23,44,1),(30,50,1),(42,60,3),(98,210,4)],99,(16.,10.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    c.mv['spAH']['pj'][0][1]=pj(c,sp='balon',vx=15.5,d=74,w=28,h=28,y=130,life=80,fx=1,hs=26);C['issa']=c
    # ============================================================ SAMUEL
    c=Ch('samuel',dict(hip=[0,.94,-.02],hr=[-56,0,0],sp=[-8,2,0],lh=[.02,1.36,.62],rh=[-.18,1.10,.10],lf=[.06,0,.32],rf=[-.10,0,-.30],f='point/fist',lw=[0,0,0]));common(c,.95,win='thk:14 thk+h.01:14 pt:16',win2='cr:14 cr+h.015:16 cr:16',intro='thk:26 thk+h.01:10 pt:14 S:12',taunt='thk@rie:12 thk+h.015@rie:14 pt@rie:10 S:8')
    c.par=dict(name='SAMUEL',full='SAMUEL BENARROCH',nick='El Ajedrecista',life=970,pow=100,df=102,wf=4.1,wb=3.7,df_=(11.,14),db_=(-11.5,15),jv=22.8,jx=5.8,wt=100,st=960,gd=105,stat=(7,7,7,7,10))
    normals(c,1.,0,sLP=dict(h=dict(rx=8)),sHP=dict(sp='prepR:6 thrust~:3 | thrust:4 | thrust+z-.02:7 S:10',h=dict(adv=(2,-6))),sHK=dict(sp='mkp:6 side~:4 | side:4 | side~:6 S:9'),cHP=dict(sp='cup:4 cu~:3 | cu:4 | cu+h-.02:6 C:10'),sLK=dict(sp='mkp:3 mk~:2 | mk:3 | mkp:5 S:4',h=dict(limb='RF')))
    throws(c,1.,B=('gr:4 spin1:5 spin2:5 back:6 back:8 S:10',[(0,68,0,'held'),(8,30,10,'H1'),(14,-50,0,'Z')],15,(-9.,9.),120))
    c.move('spA','thr1:7 thr2~:3 | thr2:3 | thr2+z.02:9 S:9',None,pj=[[10,pj(c,sp='peon',vx=5.5,d=60,w=30,h=44,y=120,life=150,fx=2,hs=26,bs=20)]],name='Peón Avanza',vo='sp1')
    c.move('spB','upperp:4 thrust~:2 | thrust+y.18+r-28:4 | thrust+y.42+r-34:6 | jd+y.2:8 pj:5 S:8',[H(70,'RH',(0,-15),k=2,vx=3.,vy=16.,j=1,fx=2),H(38,'RH',(0,-15),k=2,vx=3.5,vy=14.,j=1,fx=2)],mv=[[4,7,0],[18,3,0],[26,0,0]],inv=[[0,7,STRIKE|THROW]],trail=1,name='Alfil en Diagonal',vo='sp2')
    c.move('spC','db:3 pr:3 pr+h-.02:18 S:12',None,mv=[[0,-7,0],[7,0,0]],cat=[1,22,'spCx'],name='Enroque',vo='sp3')
    c.move('spCx','spin2:4 prepR:3 | thrust+z.05:5 | thrust:8 S:8',H(122,'RH',(16,0),k=4,vx=9.,vy=8.,sf='hb',fx=2),mv=[[0,15,0],[6,0,0]],inv=[[0,13,ALL_INV]],thru=1,turn=5,trail=1)
    c.move('spD','prepR+z-.06:9 thrust~:2 | thrust+z.12:5 | thrust+z.06:10 S:9',H(96,'RH',(2,-7),k=0,rx=26,ps=13,fx=2,sf='hh'),mv=[[9,17,0],[14,3,0],[18,0,0]],trail=1,name='Torre',vo='sp4')
    c.move('su1','jab~:2 | jab:3 | prepR:2 | thrust:3 | jabp:2 | jab:3 | prepR:2 | thrust:3 | mkp:2 | side:3 | prepR+z-.05:6 | thrust+z.12:5 | thrust:10 S:11',[H(32,'LH',(14,-2),j=0,ps=2,hp=5,fx=2),H(36,'RH',(14,-2),j=0,ps=2,hp=5,fx=2),H(32,'LH',(14,-2),j=0,ps=2,hp=5,fx=2),H(36,'RH',(14,-2),j=0,ps=2,hp=5,fx=2),H(38,'RF',(16,-2),j=0,ps=2,hp=5),H(108,'RH',(0,-12),k=4,vx=11.,vy=9.,j=0,hp=18,fx=2,rx=30,sf='hb')],mv=[[0,11,0],[20,5,0],[28,12,0],[35,0,0]],inv=[[0,5,ALL_INV]],cost=1,flash=30,trail=2,name='Jaque',vo='su1')
    c.move('su2','thk@serio:5 pt@grito:6 | pt@grito:4 | pt@grito:30 S:9',None,pj=[[11,pj(c,sp='torre',vx=0.,vy=-13.,x=150,y=560,life=60,w=44,h=70,d=90,n=1,k=5,kx=1.,ky=15.,st=1,hp=10,fx=5,lv=3)],[21,pj(c,sp='torre',vx=0.,vy=-13.,x=270,y=560,life=60,w=44,h=70,d=90,n=1,k=5,kx=1.,ky=15.,st=1,hp=10,fx=5,lv=3)],[31,pj(c,sp='torre',vx=0.,vy=-13.,x=390,y=560,life=60,w=44,h=70,d=120,n=1,k=5,kx=3.,ky=15.,st=1,hp=14,fx=5,lv=3)]],inv=[[0,12,ALL_INV]],shake=[44,20],cost=2,flash=36,name='Doble Torre',vo='su2')
    c.move('ult','thk@serio:7 prepR:4 | thrust+z.14:7 | thrust:15 S:14',H(20,'RH',(20,-14),j=0,sf='hh',to='ultx',fx=2,rx=16),mv=[[7,20,0],[17,3,0],[22,0,0]],inv=[[0,15,ALL_INV]],cost=3,flash=46,trail=2,name='JAQUE MATE',vo='ult')
    script(c,'ultx','thrust:6 jab:4 thrust:5 jab:4 thrust:5 mkp:3 side:6 spin2:4 back:6 thk@serio:26 pt@serio:12 prepR:6 thrust+z.05@grito:6 thrust@grito:12 thk@rie:20 S:10',[(0,100,0,'held'),(8,102,0,'H1'),(14,104,0,'H2'),(19,104,0,'H1'),(24,106,0,'H2'),(32,110,0,'G2'),(43,120,0,'H2'),(52,150,0,'Z'),(94,140,0,'Z'),(98,130,20,'H2')],[(8,30,2),(13,32,2),(18,30,2),(23,32,2),(32,50,1),(42,50,1),(97,250,2)],99,(12.,11.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    c.mv['spAH']['pj'][0][1]=pj(c,sp='peon',vx=8.5,d=70,w=30,h=44,y=120,life=110,fx=2,hs=27,bs=20);C['samuel']=c
    # ============================================================ VIJAY
    c=Ch('vijay',dict(hip=[0,.91,0],hr=[-44,2,0],sp=[-8,6,0],lh=[.08,1.44,.52],rh=[-.12,1.18,.32],lf=[.10,0,.34],rf=[-.14,0,-.32],f='open/fist',lw=[0,-30,0]));common(c,1.,win='bat1#bate@rie:10 bat2#bate@rie:6 bat3#bate@rie:14 hu@rie:12',win2='cr@rie:14 cr+h.015@rie:16 cr@rie:16',intro='cr@rie:18 bat1#bate:10 bat1#bate:14 S:12',taunt='cr@rie:10 pt@rie:14 S:8')
    c.par=dict(name='VIJAY',full='VIJAY',nick='El Rey del Críquet',life=1000,pow=100,df=100,wf=4.2,wb=3.5,df_=(11.5,14),db_=(-10.5,16),jv=23.,jx=6.1,wt=101,st=1000,gd=108,stat=(7,8,8,7,8))
    normals(c,1.,0,sLP=dict(sp='slapL~:3 | slapL:3 | slapL~:4 S:4'),sHP=dict(sp='bat1#bate:6 bat2#bate~:3 | bat2#bate:4 | bat3#bate:6 S:9',h=dict(limb='PR',adv=(2,-4))),sHK=dict(sp='mkp:6 mk~:3 | mk:4 | hkF:6 S:9'),cHP=dict(sp='cup#bate:4 upper+h-.12#bate~:3 | upper+h-.10#bate:5 | upper+h-.12#bate:7 C:10',h=dict(limb='PR')),fHP=dict(sp='hamp#bate:13 hamM#bate:3 | ham#bate:4 | ham#bate:8 S:9',h=dict(limb='PR')))
    throws(c,1.)
    c.move('spA','thr1:8 thr2~:3 | thr2:3 | thr2+z.02:9 S:8',None,pj=[[11,pj(c,sp='bola',vx=10.5,vy=4.,g=.38,d=62,w=22,h=22,y=210,life=100,fx=1,hs=25,bo=2)]],name='Bola con Efecto',vo='sp1')
    c.move('spB','bat1+h-.12#bate:5 bat2+h-.05#bate~:2 | upper+y.10#bate:5 | upperF+y.20#bate:5 | upperF#bate:9 S:9',[H(72,'PR',(0,-15),k=2,vx=3.,vy=17.,j=1),H(40,'PR',(0,-15),k=2,vx=4.,vy=14.,j=1)],mv=[[4,3,0],[14,0,0]],inv=[[0,7,STRIKE|THROW]],trail=1,name='Golpe de Seis',vo='sp2')
    c.move('spC','bat1#bate:3 bat1+h-.03#bate:20 S:12',None,cat=[2,21,'spCx'],refl=[2,21],name='Defensa de Wicket',vo='sp3')
    c.move('spCx','bat2#bate~:2 | bat2#bate+z.05:5 | bat3#bate:10 S:8',H(118,'PR',(16,0),k=4,vx=11.,vy=9.,sf='hb'),mv=[[0,9,0],[6,0,0]],inv=[[0,11,ALL_INV]],trail=1)
    c.move('spD','df:4 spin1:4 | back:4 | spin1:3 mkp:2 | side+z.04:5 | side~:6 S:9',[H(46,'RH',(18,-2),j=1,ps=3),H(58,'RF',(3,-5),k=0,j=1,ps=11)],mv=[[3,11,0],[17,4,0],[22,0,0]],trail=1,name='Paso de Bhangra',vo='sp4')
    c.move('su1','thr1:4 | thr2:2 | thr1:3 | thr2:2 | thr1:3 | thr2:2 | thr1:3 | thr2:2 | thr1:3 | thr2:2 | thr1:4 | thr2:3 | thr2:12 S:9',None,pj=[[5+i*5+(i==5),pj(c,sp='bola',vx=15.,vy=[1,3,-1,2,4,1][i]*1.,g=.12,d=34 if i<5 else 70,w=24,h=24,y=[190,150,210,120,170,180][i],life=80,fx=1,hs=30,hp=4 if i<5 else 14,k=0 if i<5 else 4,kx=9.,ky=9.,st=1)] for i in range(6)],inv=[[0,6,ALL_INV]],cost=1,flash=30,name='Over Completo',vo='su1')
    c.move('su2','bat1#bate:7 | bat2#bate:4 | bat3#bate:3 spin2#bate:4 | bat2#bate:4 | bat3#bate:3 spin2#bate:4 | bat2#bate:4 | bat1+h-.15#bate:8 | upper+y.1#bate:6 | upperF+y.1#bate:14 S:12',[H(72,'PR',(18,-2),j=0,ps=3,hp=8),H(72,'PR',(18,-2),j=0,ps=3,hp=8),H(72,'PR',(18,-2),j=0,ps=3,hp=8),H(140,'PR',(0,-14),k=2,vx=5.,vy=19.,j=0,hp=20,sf='hb')],mv=[[2,10,0],[30,4,0],[42,0,0]],inv=[[0,8,ALL_INV]],cost=2,flash=36,trail=2,name='Media Centena',vo='su2')
    c.move('ult','cr@rie:6 bat1#bate:4 | bat2#bate+z.12:7 | bat3#bate:16 S:14',H(20,'PR',(20,-14),j=0,sf='hh',to='ultx'),mv=[[6,19,0],[17,3,0],[22,0,0]],inv=[[0,15,ALL_INV]],cost=3,flash=46,trail=2,name='LIQUIDACIÓN TOTAL',vo='ult')
    script(c,'ultx','bat3#bate:6 slapL:5 cross:5 slapL:5 mkp:3 side:5 spin1:4 spin2:4 back:6 cr@rie:20 bat1#bate@serio:14 bat1+h-.03#bate@serio:8 bat2#bate@grito:5 bat3#bate@grito:14 hu@rie:18 S:10',[(0,100,0,'held'),(10,98,0,'H1'),(15,98,0,'H2'),(20,98,0,'H1'),(28,104,0,'G2'),(41,112,0,'H2'),(50,130,0,'Z'),(86,120,0,'Z'),(90,122,20,'A1')],[(10,34,0),(15,36,1),(20,34,0),(28,50,1),(41,50,1),(89,260,3)],91,(18.,16.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    c.mv['spAH']['pj'][0][1]=pj(c,sp='bola',vx=14.,vy=4.,g=.38,d=72,w=22,h=22,y=210,life=90,fx=1,hs=26,bo=2);C['vijay']=c
    # ============================================================ DON EVARISTO, EL CASERO (jefe final)
    c=Ch('casero',dict(hip=[0,.94,0],hr=[-40,-2,0],sp=[-4,0,0],hd=[-26,-6,0],lh=[.16,1.12,.44],rh=[-.22,1.08,.20],lf=[.12,0,.30],rf=[-.16,0,-.30],f='relax'));common(c,.9,win='cr@rie:12 cr+h.02@rie:10 cr@rie:10 pt@rie:14',win2='thk@rie:14 thk+h.015@rie:14 thk@rie:16',intro='jr@rie:20 cr@rie:14 pt@rie:16 S:12',taunt='cr@rie:8 cr+h.02@rie:8 pt@rie:14 S:8')
    c.par=dict(name='DON EVARISTO',full='DON EVARISTO, EL CASERO',nick='El Casero',life=1100,pow=108,df=94,wf=4.,wb=3.4,df_=(12.,14),db_=(-11.,15),jv=22.8,jx=6.,wt=108,st=1150,gd=120,stat=(9,8,9,7,8),boss=1)
    normals(c,1.05,0,sHP=dict(sp='bat1#malet:7 bat2#malet~:2 | bat2#malet:4 | bat3#malet:6 S:9',h=dict(limb='PR')),sHK=dict(sp='mkp:6 mk~:3 | mk:4 | mk~:6 S:10'),fHP=dict(sp='hamp#malet:13 hamM#malet:3 | ham#malet:4 | ham#malet:8 S:9',h=dict(limb='PR')))
    throws(c,1.1)
    c.move('spA','thr1:7 thr2~:3 | thr2:3 | thr2+z.02:9 S:8',None,pj=[[10,pj(c,sp='contrato',vx=10.5,d=68,w=34,h=30,y=170,life=90,fx=2,hs=25)]],name='Subida del Alquiler',vo='sp1')
    c.move('spB','upperp:4 upper~:2 | upper+y.12:4 | upperF+y.36:6 | upperF+y.1:9 pj:5 S:8',[H(78,'RH',(0,-15),k=2,vx=2.5,vy=17.,j=1),H(42,'RH',(0,-15),k=2,vx=3.,vy=15.,j=1)],mv=[[4,4,0]],inv=[[0,8,STRIKE|THROW]],trail=1,name='Desahucio',vo='sp2')
    c.move('spC','gr~:4 gr:4 | gr+z.05:4 | gr:11 S:13',None,thr=dict(t0=8,t1=11,r=112,to='spCx',ut=1),mv=[[3,7,0],[11,0,0]],name='Fianza',vo='sp3')
    script(c,'spCx','gr:4 hug@rie:10 hug+h-.02@rie:10 slapL@rie:6 palm:7 palm:8 S:9',[(0,72,0,'held'),(8,50,10,'held'),(18,50,14,'H2'),(26,78,0,'H1'),(33,100,20,'A1')],[(10,30,0),(20,30,0),(26,30,0),(32,80,1)],33,(10.,9.),steal=60)
    c.move('spD','df:4 mkp:4 | mk+z.06:8 | mk~:7 S:10',H(94,'RF',(3,-6),k=4,vx=10.,vy=8.,sf='hb'),mv=[[4,14,0],[15,4,0],[21,0,0]],trail=1,name='Patada a la Calle',vo='sp4')
    c.move('su1','cr@rie:6 h2@rie:5 | h2+h.02@rie:4 | h2@rie:26 S:9',None,pj=[[11+i*5,pj(c,sp='moneda',vx=0.,vy=-12.,x=90+i*70,y=560,life=60,w=36,h=40,d=52,n=1,k=0 if i<4 else 5,kx=3.,ky=13.,hs=32,st=1,hp=6,fx=2,lv=3)] for i in range(5)],inv=[[0,12,ALL_INV]],cost=1,flash=30,name='Derrama',vo='su1')
    c.move('su2','bat1#malet:6 | bat2#malet:4 | bat3#malet:3 | slapL:3 | mkp:3 | mk:3 | hookp:3 | hook:4 | hamp#malet:7 | ham#malet:5 | ham#malet:12 S:11',[H(64,'PR',(16,-2),j=0,ps=2,hp=7),H(54,'LH',(16,-2),j=0,ps=2,hp=7),H(60,'RF',(16,-2),j=0,ps=2,hp=7),H(60,'RH',(18,-2),j=0,ps=2,hp=7),H(125,'PR',(0,-12),k=5,vx=4.,vy=17.,j=0,hp=20,sf='hb')],mv=[[2,11,0],[28,4,0],[38,0,0]],inv=[[0,7,ALL_INV]],cost=2,flash=36,trail=2,name='Embargo',vo='su2')
    c.move('ult','cr@rie:7 gr~:3 | gr+z.12:8 | gr:15 S:13',H(20,'2H',(20,-14),j=0,sf='hh',to='ultx'),mv=[[6,19,0],[18,3,0],[23,0,0]],inv=[[0,15,ALL_INV]],cost=3,flash=46,trail=2,name='FIN DE CONTRATO',vo='ult')
    script(c,'ultx','gr:5 slapL@rie:5 palm1@rie:5 slapL@rie:5 palm1@rie:5 bodyp:4 body:7 cr@rie:22 pt@rie:12 bat1#malet@grito:9 bat2#malet@grito:5 bat3#malet:6 mkp:4 mk+z.05@grito:7 mk:10 cr@rie:20 S:10',[(0,92,0,'held'),(6,92,0,'H1'),(11,92,0,'H2'),(16,92,0,'H1'),(21,92,0,'H2'),(30,96,0,'G2'),(42,120,0,'Z'),(80,112,0,'Z'),(86,114,0,'H2'),(100,118,20,'A1')],[(6,26,0),(11,26,0),(16,26,0),(21,26,0),(29,60,1),(85,120,1),(99,190,3)],101,(17.,9.),cine=1)
    for n in('spA','spB','spC','spD'):heavy(c,n)
    c.mv['spAH']['pj'][0][1]=pj(c,sp='contrato',vx=14.5,d=78,w=34,h=30,y=170,life=80,fx=2,hs=26);C['casero']=c
if __name__=='__main__':
    build()
    for n,c in C.items():
        used=set(f for a in c.an.values() for f,_ in a)|set(f for m in c.mv.values() for f,_ in m['an'])|set(c.nm.values());print(n,'dibujos',len(c.fr),'usados',len(used),'movs',len(c.mv),'proy',len(c.pj))
    c=C['fran'];print({k:(m['tot'],[(h['t0'],h['t1'],h['hs'],h['bs']) for h in m['h']]) for k,m in list(c.mv.items())[:16]})
