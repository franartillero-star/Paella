"""Vecinos que miran la pelea: 9 personas corrientes, 4 dibujos de animo y 4 de animar -> ui/gente.png + gente.json"""
import sys;from cast3 import *;import cast3 as Q
sano=lambda V,C_:V
def base(n,seed,tall,skin,fem=0,age=.3,wt=.5,**k):return mk(n,seed,tall,skin,.45,wt,fem,sano,age=age,head=1.1,hands=1.2,**k)
def tp(c1,c2=None):return lambda x:(lambda P,arm,at,u,v,f,X:layer(x,c1,(f&(X<.10),c2 or c1)))(*B(x))
def abuelo():
    c=base('abuelo',41,1.70,'e0a884',age=.8,wt=.6,sleeve=1.9,brow=dict(col='c8c8c8',thick=1.4),hair=('8a8a90','b8b8c0','e8e8f0'),shoes=dict(col='5a3a28'),paint=dict(top=tp('8a9a78','6a7a58'),pants=pants('6a6058'),capp=solid('4a4a58')));dress(c,1.9,.03,baggy=.03);c.scalp(lo=6.9,off=.02,noise_amp=0);p,_=c.headpt(0,8.0,.1,front=False);c.ball(p,.12,R_HAT,'head','capp',sq=(1.,.4,1.15));return c
def senora():
    c=base('senora',42,1.62,'e8b494',1,.6,.75,sleeve=1.1,lips='c03048',hair=('5a2a20','8a4030','c06a48'),shoes=dict(col='c03048'),paint=dict(top=tp('3a78c0','2a5898'),skirt=skirtf(['3a78c0'],'f0e0a0'),pants=pants('e8b494')));dress(c,1.1,.03);c.skirt(c.J['hips'][1]+.12,.55,R_SK,'skirt',flare=.12,folds=5,amp=.02,front_open=.0);c.scalp(lo=6.8,off=lambda P:.04+.05*smooth_step(7.2,8.,P[:,1]),noise_amp=0);return c
def panuelo():
    c=base('panuelo',43,1.64,'cc9468',1,.4,.55,sleeve=1.95,lips='a84848',hair=('1c1210',)*3,shoes=dict(col='3a3a48'),paint=dict(top=tp('6a3a78','8a5a98'),skirt=skirtf(['6a3a78'],'d8a840'),pants=pants('3a2a48'),hoodp=solid('e8d0a0')));dress(c,1.95,.035);c.skirt(c.J['hips'][1]+.12,.85,R_SK,'skirt',flare=.10,folds=6,amp=.02,front_open=.0);headscarf(c);return c
def chaval():
    c=base('chaval',44,1.52,'c08050',age=.12,wt=.3,sleeve=.5,hair=('140c0c','2c1c18','4a3028'),shoes=dict(col='e83030',sole='ffffff'),paint=dict(top=tp('f0d030','e83030'),pants=pants('2a4a8a')));dress(c,.5,.03,shorts=-3.2,baggy=.05);c.scalp(lo=7.,off=.03,noise_amp=0);return c
def camarero():
    c=base('camarero',45,1.78,'d8a078',wt=.45,sleeve=1.95,brow=dict(col='1a1010',thick=1.5),hair=('140c0c','2c1c18','4a3028'),beardhair=('1a1010','2a1a18','3a2a28'),shoes=dict(col='1a1a20'),paint=dict(top=tp('f4f4f4','c8c8d8'),skirt=skirtf(['2a2a38'],'2a2a38'),pants=pants('1a1a24')));dress(c,1.95,.02);c.skirt(c.J['hips'][1]+.06,.5,R_SK,'skirt',flare=.04,folds=3,front_open=.0);c.scalp(lo=7.,off=.015,noise_amp=0);fbeard(c,40,.01,.008,.02);return c
def moderna():
    c=base('moderna',46,1.70,'f0c0a0',1,.2,.35,sleeve=.4,lips='e04070',hair=('a03a68','e060a0','ffb0d8'),shoes=dict(col='202028',sole='ffffff'),paint=dict(top=tp('202028','ff5a90'),pants=pants('4a6ab0')));dress(c,.4,.015);mane(c,.24,.03,.01,1.6,.004,61);c.glasses('round',.030,('1c1c24',.05,0),('2a2a40',.3,.2),.005);return c
def currante():
    c=base('currante',47,1.76,'b07848',wt=.6,sleeve=1.0,stubble='2a1a14',hair=('140c0c','2c1c18','4a3028'),shoes=dict(col='7a5028'),paint=dict(top=tp('f08020','f0e040'),pants=pants('3a4a6a'),capp=solid('f0c020')));dress(c,1.,.03,baggy=.02);p,_=c.headpt(0,7.95,0.,front=False);c.ball(p,.135,R_HAT,'head','capp',sq=(1.,.62,1.1));return c
def senor():
    c=base('senor',48,1.74,'c89060',wt=.8,age=.6,sleeve=1.95,brow=dict(col='6a6060',thick=1.4),beard=dict(col='b8b0a8',den=1.),beardhair=('8a8480','b8b0a8','e8e0d8'),hair=('5a5450','8a8480','b8b0a8'),shoes=dict(col='e0c040',sole='8a6020'),paint=dict(top=tp('f0e8d8','c8b890'),skirt=skirtf(['f0e8d8'],'c8b890'),pants=pants('e8dcc8'),capp=solid('a03030')));dress(c,1.95,.035);c.skirt(c.J['hips'][1]+.12,.8,R_SK,'skirt',flare=.08,folds=5,front_open=.0);fbeard(c,160,.02,.01,.012);p,_=c.headpt(0,8.08,-.1,front=False);c.ball(p,.10,R_HAT,'head','capp',sq=(1.,.7,1.));return c
def turista():
    c=base('turista',49,1.84,'f8b8a0',wt=.65,sleeve=.8,hair=('c88a40','f0c060','ffe8a0'),beardhair=('c88a40','f0c060','ffe8a0'),shoes=dict(col='a87848'),sock=('ffffff',-5.6,'ffffff'),paint=dict(top=lambda x:openvest(x,'e84a4a',None,.2,'fff0c0',pat=leafs(['ffffff','ffe040','40c0a0'])),pants=pants('d8c090')));dress(c,.8,.03,shorts=-3.4,baggy=.05);c.scalp(lo=7.,off=.03,noise_amp=0);fbeard(c,60,.01,.008,.02);return c
GN=[abuelo,senora,panuelo,chaval,camarero,moderna,currante,senor,turista]
if __name__=='__main__':
    import os,json,cv2;from PIL import Image
    ids=sys.argv[1:] or [f.__name__ for f in GN]
    if os.environ.get('GLB'):
        for f in GN:
            if f.__name__ in ids:f().finish(f'/opt/m/glb/{f.__name__}.glb',512);print(f.__name__,flush=True)
    else:
        import retratos as RT,bake as bk;from pose import *;import px
        V=lambda *a:np.array(a,float);rows=[];J={}
        rel=dict(hip=V(0,.97,0),hr=V(-24,0,0),sp=V(0,2,0),hd=V(0,0,0),lf=V(.13,0,.03),rf=V(-.13,0,-.03),lfr=V(6,0,0),rfr=V(-20,0,0),lk=V(.2,.1,1),rk=V(-.2,.1,1),lw=V(0,0,0),rw=V(0,0,0),f='relax')
        S=[dict(lh=V(.28,.92,.08),rh=V(-.28,.92,.08)),dict(lh=V(.27,.92,.09),rh=V(-.27,.92,.09),hip=V(0,.955,0)),dict(lh=V(.10,1.20,.30),rh=V(-.10,1.20,.28)),dict(lh=V(.05,1.22,.30),rh=V(-.05,1.22,.28),hip=V(0,.955,0)),dict(lh=V(.32,1.86,.12),rh=V(-.30,1.20,.2),f='fist'),dict(lh=V(.30,2.0,.10),rh=V(-.30,1.3,.2),f='fist',hip=V(0,.99,0)),dict(lh=V(.32,1.96,.05),rh=V(-.32,1.96,.05),f='fist'),dict(lh=V(.30,2.06,.05),rh=V(-.30,2.06,.05),f='fist',hip=V(0,.99,0))];EX=['calma','calma','habla','calma','rie','rie','rie','grito']
        for n in ids:
            fs=[bk.fr({**BASE,**rel,**p},e,'x%d'%i,3) for i,(p,e) in enumerate(zip(S,EX))]
            for q in fs:q['yaw']=20
            m,A=RT.render2('g_'+n,n,fs,0.,50,70,118);P,t=px.palette(A);R_=px.ramp(P);rows.append(np.concatenate([R_[px.shade(A[i,0],A[i,1],(P,t))] for i in range(8)],1));J[n]=len(rows)-1;print(n,flush=True)
        im=np.concatenate(rows,0);Image.fromarray(im).save(RT.UI+'gente.png');json.dump(dict(ids=ids,w=70,h=118,oy=94),open(RT.UI+'gente.json','w'));Image.fromarray(im).resize((im.shape[1]*2,im.shape[0]*2),0).save('/opt/m/gente.png')
