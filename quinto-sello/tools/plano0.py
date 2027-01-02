"""Del plano abierto (Overture/OpenStreetMap/IGN, bajado con geo.py en $GEO) a un fichero compacto en metros con origen en la Plaza de Espana. Sale geo/plano.json.gz"""
import json,gzip,os,numpy as np
from shapely import wkt;from shapely.ops import transform
A=os.path.dirname(os.path.abspath(__file__));G=os.environ['GEO']+'/';lon0,lat0=-2.9383,35.2925;mx=111320*np.cos(np.radians(lat0));my=110950
LIM=(-2300,-3200,1180,2620)
def me(g):return transform(lambda x,y,z=None:((np.asarray(x)-lon0)*mx,(lat0-np.asarray(y))*my),g)
def rd(p):return [[round(a,1),round(b,1)] for a,b,*_ in p]
def sal(g,tol=.25):
    g=me(g).simplify(tol);o=[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type=='Polygon' and p.area>1:o.append(['p',rd(p.exterior.coords)]+[rd(i.coords) for i in p.interiors if i.length>8])
        elif p.geom_type=='LineString':o.append(['l',rd(p.coords)])
        elif p.geom_type=='Point':o.append(['c',rd(p.coords)])
    return o
def lee(n):return json.load(open(G+n+'.json'))
def den(r):
    b=me(wkt.loads(r['geometry'])).bounds;return b[2]>LIM[0] and b[0]<LIM[2] and b[3]>LIM[1] and b[1]<LIM[3]
N=lambda r:(r.get('names') or {}).get('primary');O={}
O['edif']=[dict(g=sal(wkt.loads(r['geometry']),.4),n=N(r),f=r.get('num_floors'),h=r.get('height'),c=r.get('class')) for r in lee('building') if den(r)]
O['via']=[dict(g=sal(wkt.loads(r['geometry'])),n=N(r),c=r['class'],t=r['subtype'],b=bool([f for x in(r.get('road_flags') or []) for f in(x.get('values') or []) if 'bridge' in f]),u=bool([f for x in(r.get('road_flags') or []) for f in(x.get('values') or []) if 'tunnel' in f])) for r in lee('segment') if den(r)]
for k,a in(('uso','land_use'),('agua','water'),('infra','infrastructure'),('tierra','land')):O[k]=[dict(g=sal(wkt.loads(r['geometry'])),n=N(r),c=r.get('class'),s=r.get('subtype')) for r in lee(a) if den(r)]
O['sitio']=[dict(p=rd(me(wkt.loads(r['geometry'])).coords)[0],n=N(r),c=((r.get('categories') or {}).get('primary'))) for r in lee('place') if den(r)]
gzip.open(A+'/geo/plano.json.gz','wt').write(json.dumps(O,ensure_ascii=False,separators=(',',':')));print({k:len(v) for k,v in O.items()},os.path.getsize(A+'/geo/plano.json.gz')//1024,'KB')
