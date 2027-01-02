"""Cartografia real de Melilla (Overture Maps / OpenStreetMap, ODbL) en metros locales. x=este, z=sur, origen Plaza de Espana."""
import json,math,os
from shapely.geometry import shape,Polygon,LineString,Point,box
from shapely.ops import transform
from shapely.strtree import STRtree
D=os.environ.get('OVT','/opt/w/dl');LON0,LAT0=-2.93880,35.29170;KX=111320*math.cos(math.radians(LAT0));KZ=110940
def pj(x,y,z=None): return ((x-LON0)*KX if not hasattr(x,'__len__') else [(a-LON0)*KX for a in x],(LAT0-y)*KZ if not hasattr(y,'__len__') else [(LAT0-b)*KZ for b in y])
def load(k):
    o=[]
    for r in json.load(open(f'{D}/ov_{k}.json')):
        g=transform(pj,shape(r['geometry']));o.append(dict(g=g if g.is_valid else g.buffer(0),n=(r.get('names') or {}).get('primary') if isinstance(r.get('names'),dict) else None,**{a:r.get(a) for a in('height','num_floors','class','subtype')}))
    return o
_c={}
def L(k):
    if k not in _c:_c[k]=load(k)
    return _c[k]
