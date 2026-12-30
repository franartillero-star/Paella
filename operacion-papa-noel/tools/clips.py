import sys
from anim import *
def add(bones,axis,deg,t0,t1,t2):
    """rotacion aditiva con envolvente ataque/recuperacion"""
    def f(L,hp,t):
        for b,ax,d in zip(bones,axis,deg):
            w=np.interp(t,[0,t0,t1,t2],[0,1,.75,0]);w=w*w*(3-2*w);L[:,BI[b]]=L[:,BI[b]]@Ro.from_rotvec(np.radians(d)*w[:,None]*np.array(dict(x=[1,0,0],y=[0,1,0],z=[0,0,1])[ax],float)).as_matrix()
        return L,hp
    return f
def drop(f,y):
    def g(L,hp,t):
        L,hp=f(L,hp,t);return L,hp
    return g
def lariat(L,hp,t):
    n=len(t);T=t/t[-1];w=np.clip(np.minimum(T/.15,(1-T)/.18),0,1);w=w*w*(3-2*w)
    for s,sg in(('L',1),('R',-1)):
        for b in('arm','fore'):
            tgt=A[b+s].T if 0 else np.eye(3)
            q=Ro.from_matrix(L[:,BI[b+s]])
            goal=Ro.from_matrix(A['arm'+s]) if b=='arm' else Ro.from_matrix(A['arm'+s].T@A['fore'+s])
            d=(q.inv()*goal).as_rotvec();L[:,BI[b+s]]=(q*Ro.from_rotvec(d*w[:,None])).as_matrix()
    a=np.radians(360*3)*(np.clip((T-.10)/.78,0,1)**1.0);L[:,0]=Ro.from_rotvec(np.c_[0*a,a,0*a]).as_matrix()@L[:,0];return L,hp
def clips():
    c=[];a=c.append;G='14_01'
    a(build('idle',G,[(892,0),(950,1.3)],'fist',loop=True,smooth=1,root='none',face=None))
    a(build('calm','113_21',[(165,0),(292,2.4)],'relax',loop=True,smooth=1,root='none'))
    e=cycle('02_01',21,110,170);a(build('walk','02_01',[(21,0),(e,(e-21)/120)],'relax',loop=True))
    e=cycle('127_07',9,60,110);a(build('run','127_07',[(9,0),(e,(e-9)/120)],'fist',loop=True))
    e=cycle('02_03',11,60,110);a(build('jog','02_03',[(11,0),(e,(e-11)/120)],'fist',loop=True))
    e=cycle('139_29',200,100,320);a(build('sneak','139_29',[(200,0),(e,(e-200)/120/1.5)],'claw',loop=True))
    e=cycle('143_39',200,90,190);a(build('back','143_39',[(200,0),(e,(e-200)/120)],'fist',loop=True,nomove=True))
    a(build('jab','143_23',[(38,0),(63,.12),(70,.17),(98,.40)],'fist'))
    a(build('cross',G,[(2836,0),(2857,.14),(2886,.42)],'fist'))
    a(build('hook',G,[(985,0),(1005,.15),(1032,.45)],'fist'))
    a(build('upper',G,[(1590,0),(1618,.18),(1632,.30),(1652,.55)],'fist'))
    a(build('body','143_23',[(195,0),(221,.17),(255,.46)],'fist'))
    a(build('kick','135_04',[(338,0),(375,.22),(385,.30),(425,.66)],'fist'))
    a(build('round','135_07',[(76,0),(118,.24),(126,.32),(178,.70)],'fist'))
    a(build('side','135_11',[(296,0),(343,.25),(356,.36),(404,.72)],'fist',aim=('footR',345)))
    a(build('spin','88_06',[(20,0),(41,.18),(74,.50),(108,.80),(140,1.05)],'fist',ground='start',aim=('footR',68)))
    a(build('jumpkick','75_16',[(224,0),(243,.16),(252,.30),(268,.46)],'fist',ground='full'))
    a(build('jump','16_01',[(108,0),(134,.12),(156,.34)],'relax',ground='full'))
    a(build('fall','16_01',[(160,0),(174,.5)],'open',ground='full',root='none'))
    a(build('land','16_01',[(182,0),(200,.14),(240,.36)],'relax',ground='full'))
    a(build('leap','49_04',[(150,0),(206,.40),(236,.62)],'fist',ground='full'))
    a(build('roll','127_23',[(38,0),(210,.72)],'open',ground='full'))
    a(build('flip','88_01',[(22,0),(100,.78),(125,.98)],'open',ground='start'))
    a(build('wheel','49_06',[(165,0),(396,1.05)],'open',ground='full'))
    a(build('block','76_04',[(196,0),(236,.9)],'fist',loop=True,root='none'))
    a(build('crouch','139_09',[(291,0),(345,1.0)],'fist',loop=True,root='none'))
    a(build('hitA',G,[(900,0),(925,.42)],'fist',root='none',post=add(['spine','chest','neck','head','hips'],'xxxyx',[-10,-16,-20,28,-6],.07,.16,.42)))
    a(build('hitB',G,[(900,0),(925,.42)],'fist',root='none',post=add(['spine','chest','head','head','hips'],'yyyxy',[22,24,34,-14,14],.07,.16,.42)))
    a(build('hitC',G,[(900,0),(930,.50)],'fist',root='none',post=add(['spine','chest','head','thighL','thighR','shinL','shinR'],'xxxxxxx',[30,26,18,-22,-18,26,26],.09,.22,.50),ground='full'))
    a(build('stun',G,[(900,0),(945,1.3)],'relax',loop=True,root='none',post=lambda L,hp,t:(_wob(L,t),hp)))
    a(build('knock','90_18',[(74,0),(118,.34),(142,.54),(200,.95)],'open',ground='full'))
    a(build('getup','140_08',[(60,0),(300,.45),(560,1.0),(680,1.35)],'open',ground='full',facefr=1.))
    a(build('getupF','140_01',[(120,0),(330,.5),(560,1.05)],'open',ground='full',facefr=1.))
    a(build('grab','113_24',[(118,0),(134,.22)],'grip',post=_nohead))
    a(build('throw','111_33',[(690,0),(728,.14),(770,.24),(812,.36),(845,.60)],'grip'))
    a(build('bash','79_01',[(72,0),(107,.30),(131,.46),(150,.85)],'grip'))
    a(build('swing','02_08',[(182,0),(200,.14),(232,.32),(262,.62)],'grip'))
    a(build('swing2','02_08',[(1024,0),(1095,.22),(1165,.44),(1200,.72)],'grip'))
    a(build('smash','02_07',[(800,0),(845,.30),(925,.52),(990,.95)],'grip'))
    a(build('lariat',G,[(900,0),(945,1.1)],'fist',root='none',post=lariat))
    a(build('pickup','111_17',[(40,0),(166,.34),(300,.75)],'grip'))
    a(build('win_happy','79_69',[(110,0),(690,4.2)],'open',root='none'))
    a(build('win_horns','79_69',[(110,0),(690,4.2)],'horns',root='none'))
    a(build('win_maca','143_35',[(130,0),(1010,6.2)],'open',root='none'))
    a(build('win_chicken','143_34',[(40,0),(640,4.6)],'grip',root='none'))
    a(build('win_flex','79_94',[(250,0),(800,4.2)],'fist',root='none'))
    a(build('shout','79_69',[(118,0),(147,.22),(180,.9),(215,1.2)],'horns',root='none'))
    a(build('laugh','79_70',[(100,0),(650,4.0)],'open',root='none'))
    a(build('scared','79_73',[(200,0),(620,3.6)],'relax',root='none',loop=True))
    a(build('roar','79_45',[(300,0),(406,.6),(457,1.1),(530,1.6)],'claw',root='none'))
    a(build('claw','79_45',[(395,0),(457,.24),(508,.44),(560,.85)],'claw',root='none'))
    a(build('beast','79_56',[(200,0),(300,1.6)],'claw',root='none',loop=True))
    return c
def _nohead(L,hp,t):
    L[:,BI['head']]=np.eye(3);L[:,BI['neck']]=np.eye(3);return L,hp
def _wob(L,t):
    a=t/t[-1]*2*np.pi
    for b,k in(('spine',10),('chest',8),('head',16)): L[:,BI[b]]=L[:,BI[b]]@Ro.from_rotvec(np.radians(k)*np.c_[.8+.5*np.sin(a),.4*np.sin(a),np.cos(a)*.8]).as_matrix()
    return L
if __name__=='__main__':
    c=clips();export(c,sys.argv[1]);print(len(c),[(x['name'],x['n'],round(float(x['path'][-1,1]),2)) for x in c])
