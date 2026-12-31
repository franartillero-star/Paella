"""Convierte la Melilla real (Overture Maps / OpenStreetMap, ODbL) en terreno de casillas de 6 m.
Entrada: tools/geo/*.json (ver geo.py). Salida: tools/geo/terreno.npz y nombres.json"""
import json,math,os,sys,re,numpy as np
from shapely import wkt
from PIL import Image,ImageDraw
from scipy import ndimage as nd
A=os.path.dirname(os.path.abspath(__file__));GEO=os.environ.get('GEO',A+'/geo')
MT=6.;ROT=math.radians(24);K=math.cos(math.radians(35.29))*111320;X0,Y1=-2.975,35.325
W,H=470,900;OX,OY=0,190  # recorte en casillas tras girar
def T(c):
    x=(c[0]-X0)*K;y=(Y1-c[1])*110950;return((x*math.cos(ROT)-y*math.sin(ROT))/MT-OX,(x*math.sin(ROT)+y*math.cos(ROT))/MT-OY)
L=lambda t:json.load(open(f'{GEO}/{t}.json'));nm=lambda r:(r.get('names')or{}).get('primary')
MAR,ORI,ARE,ROC,TIE,HIE,CAR,ACE,EDI,RIO,MUE,BOS,MUR,SEN,PIS,MAT,JAR,EST=range(18)
COL=[(60,110,190),(110,180,220),(245,225,160),(150,130,110),(205,180,130),(130,185,95),(95,95,105),(215,205,190),(180,90,70),(80,150,190),(165,165,170),(60,120,70),(120,90,70),(225,205,160),(90,160,120),(170,175,110),(110,200,110),(190,170,150)]
def geoms(r):
    g=wkt.loads(r['geometry']);return list(getattr(g,'geoms',[g]))
def main():
    S=4;ter=np.full((H,W),TIE,np.uint8)
    def mask(G,s=S,w=0,th=.5):
        im=Image.new('L',(W*s,H*s));d=ImageDraw.Draw(im)
        for g in G:
            if g.geom_type=='Polygon':
                if w==0:
                    d.polygon([(x*s,y*s) for x,y in map(T,g.exterior.coords)],fill=1)
                    for h in g.interiors:d.polygon([(x*s,y*s) for x,y in map(T,h.coords)],fill=0)
                else:d.line([(x*s,y*s) for x,y in map(T,g.exterior.coords)],fill=1,width=int(w*s),joint='curve')
            elif g.geom_type=='LineString' and w:
                p=[(x*s,y*s) for x,y in map(T,g.coords)];d.line(p,fill=1,width=max(1,int(w*s)),joint='curve');q=w*s/2
                for x,y in p:d.ellipse((x-q,y-q,x+q,y+q),fill=1)
        a=np.array(im,float).reshape(H,s,W,s).mean((1,3));return a>=th
    U,D,Wt,I,B,R=L('land_use'),L('land'),L('water'),L('infrastructure'),L('building'),L('segment')
    f=lambda Q,fn:[g for r in Q if fn(r) for g in geoms(r)]
    sea=mask(f(Wt,lambda r:r['subtype']=='ocean'),2);ter[sea]=MAR
    res=mask(f(U,lambda r:r['subtype'] in('residential','developed','education','medical','pedestrian','transportation','construction')),2);ter[res&~sea]=ACE
    ter[mask(f(D,lambda r:r['subtype'] in('shrub','grass')),2)&~sea]=MAT
    ter[mask(f(U,lambda r:r['class'] in('grass','golf_course','fairway','green','cemetery') ),2)&~sea]=HIE
    ter[mask(f(U,lambda r:r['subtype']=='park' ),2)&~sea]=HIE
    ter[mask(f(U,lambda r:r['class']=='garden' ),2)&~sea]=JAR
    ter[mask(f(D,lambda r:r['subtype']=='forest'),2)&~sea]=BOS
    ter[mask(f(U,lambda r:r['class']=='pitch'),4)]=PIS
    ter[mask(f(D,lambda r:r['subtype']=='sand' or r['class']=='beach')+f(U,lambda r:r['class']=='beach'),2)]=ARE
    pier=mask(f(I,lambda r:r['class'] in('pier','breakwater','quay')),4,0)|mask([g for g in f(I,lambda r:r['class'] in('pier','breakwater','quay')) if g.geom_type=='LineString'],4,2.4);ter[pier]=MUE
    riv=mask(f(Wt,lambda r:r['subtype']=='river'),4,0)|mask([g for g in f(Wt,lambda r:r['subtype']=='river') if g.geom_type=='LineString'],4,1.2)
    pond=mask(f(Wt,lambda r:r['subtype'] in('pond','reservoir','water') and r['class']!='swimming_pool'),4);ter[(riv|pond)&~sea]=RIO
    # edificios y calles
    WD=dict(trunk=3,primary=3,secondary=3,tertiary=3,residential=2.2,unclassified=2.2,living_street=2.2,pedestrian=2.6,service=1.6,unknown=1.6,track=1.6,footway=1.5,path=1.4,steps=1.8,cycleway=1.4)
    road=np.zeros((H,W),bool);foot=road.copy();track=road.copy();bridge=road.copy()
    for k,w in WD.items():
        G=[]
        for r in R:
            if r['subtype']!='road' or r['class']!=k:continue
            fl=str(r.get('road_flags') or '');
            if 'is_tunnel' in fl:continue
            G+=geoms(r)
        m=mask(G,4,w,.42)
        if k in('footway','path','steps','cycleway','pedestrian'):foot|=m
        elif k=='track':track|=m
        else:road|=m
    ids=np.zeros((H*2,W*2),np.int32);im=Image.fromarray(ids,'I') if False else Image.new('I',(W*2,H*2));d=ImageDraw.Draw(im);info=[None]
    for r in B:
        g=max(geoms(r),key=lambda a:a.area);p=[(x*2,y*2) for x,y in map(T,g.exterior.coords)];x=[q[0] for q in p];y=[q[1] for q in p]
        if max(x)<0 or min(x)>W*2 or max(y)<0 or min(y)>H*2:continue
        info.append(dict(n=nm(r),c=r['class'],h=r.get('height') or 0,f=r.get('num_floors') or 0,x=round(sum(x)/len(x)/2,1),y=round(sum(y)/len(y)/2,1)));d.polygon(p,fill=len(info)-1)
    big=np.array(im);ids=np.zeros((H,W),np.int32);q=big.reshape(H,2,W,2).transpose(0,2,1,3).reshape(H,W,4);cnt=(q>0).sum(2);ids=np.where(cnt>=2,q.max(2),0)
    named={i for i,b in enumerate(info) if b and b['n']}
    ids[road&~np.isin(ids,list(named))]=0;ids[foot&~np.isin(ids,list(named))]=0;ids[road]=0
    bm=ids>0;op=nd.binary_opening(bm,np.ones((3,2)))|nd.binary_opening(bm,np.ones((3,3)));ids[~op]=0
    ter[(foot)&~sea]=np.where(np.isin(ter[(foot)&~sea],(HIE,BOS,JAR,TIE,MAT)),SEN,ACE)
    ter[track&~sea]=SEN;ter[road]=CAR;ter[(foot|road)&(sea|riv)]=MUE
    wall=mask(f(I,lambda r:r['class']=='city_wall'),4,1.3,.4);ter[wall&~road&~foot]=MUR
    ter[ids>0]=EDI
    # acera alrededor de edificios
    near=nd.binary_dilation(ids>0,np.ones((3,3)))&np.isin(ter,(TIE,MAT));ter[near]=ACE
    # costa: roca o arena segun lo que hay
    land=ter!=MAR;edge=land&nd.binary_dilation(~land,np.ones((3,3)),iterations=2);ter[edge&np.isin(ter,(TIE,MAT,HIE))]=ROC
    sh=~land&nd.binary_dilation(land,np.ones((3,3)),iterations=2);ter[sh]=ORI
    # nombres de calles y sitios
    N=[''];ix={};cal=np.zeros((H,W),np.uint16);pr={'primary':3,'secondary':3,'tertiary':3}
    for r in R:
        n=nm(r)
        if r['subtype']!='road' or not n:continue
        if n not in ix:ix[n]=len(N);N.append(n)
        m=mask(geoms(r),2,3.,.4) if False else None
        im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
        for g in geoms(r):
            if g.geom_type=='LineString':d.line([T(c) for c in g.coords],fill=1,width=4)
        cal[(np.array(im)>0)&(cal==0)]=ix[n]
    P=[dict(n=nm(r),c=str(r['class']),x=round(T(geoms(r)[0].centroid.coords[0])[0],1),y=round(T(geoms(r)[0].centroid.coords[0])[1],1)) for Q in(U,I,D) for r in Q if nm(r)]
    P+=[dict(n=nm(r),c='lugar',x=round(T(geoms(r)[0].coords[0])[0],1),y=round(T(geoms(r)[0].coords[0])[1],1)) for r in L('place') if nm(r)]
    P=[p for p in P if 0<=p['x']<W and 0<=p['y']<H];arb=[[round(v,1) for v in T(g.coords[0])] for g in f(D,lambda r:r['class']=='tree') if g.geom_type=='Point']
    json.dump(dict(calles=N,edif=info,sitios=P,arboles=arb),open(GEO+'/nombres.json','w'),ensure_ascii=False)
    np.savez_compressed(GEO+'/terreno.npz',ter=ter,ids=ids,cal=cal);print({i:int((ter==i).sum()) for i in range(18)},len(info),len(N))
    im=np.array(COL,np.uint8)[ter];Image.fromarray(im).resize((W*2,H*2),0).save('/opt/q/ter.png')
if __name__=='__main__':main()
