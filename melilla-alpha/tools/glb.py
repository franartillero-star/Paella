"""Escritor glTF binario minimo: mallas con piel, morphs, texturas y animaciones."""
import numpy as np, json, struct
class GLB:
    def __init__(s):
        s.j=dict(asset=dict(version='2.0',generator='opn-tools'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],accessors=[],bufferViews=[],materials=[],textures=[],images=[],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)],skins=[],animations=[]);s.b=bytearray()
    def view(s,data,target=None):
        while len(s.b)%4: s.b.append(0)
        v=dict(buffer=0,byteOffset=len(s.b),byteLength=len(data)); 
        if target: v['target']=target
        s.b+=data;s.j['bufferViews'].append(v);return len(s.j['bufferViews'])-1
    def acc(s,a,typ,ct=5126,target=None,mm=False,norm=False):
        dt={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[ct];a=np.ascontiguousarray(a).astype(dt)
        d=dict(bufferView=s.view(a.tobytes(),target),componentType=ct,count=len(a),type=typ)
        if mm: d['min']=[float(x) for x in np.atleast_1d(a.min(0))];d['max']=[float(x) for x in np.atleast_1d(a.max(0))]
        if norm: d['normalized']=True
        s.j['accessors'].append(d);return len(s.j['accessors'])-1
    def image(s,png,mime='image/png'):
        s.j['images'].append(dict(bufferView=s.view(png),mimeType=mime));s.j['textures'].append(dict(source=len(s.j['images'])-1,sampler=0));return len(s.j['textures'])-1
    def material(s,**k): s.j['materials'].append(k);return len(s.j['materials'])-1
    def node(s,**k): s.j['nodes'].append(k);return len(s.j['nodes'])-1
    def prim(s,pos,nrm,uv,tri,mat,joints=None,weights=None,morphs=None,color=None,uv2=None):
        at=dict(POSITION=s.acc(pos,'VEC3',mm=True,target=34962),NORMAL=s.acc(nrm,'VEC3',target=34962))
        if uv is not None: at['TEXCOORD_0']=s.acc(uv,'VEC2',target=34962)
        if uv2 is not None: at['TEXCOORD_1']=s.acc(uv2,'VEC2',target=34962)
        if color is not None: at['COLOR_0']=s.acc(np.clip(color*255+.5,0,255),'VEC4',5121,34962,norm=True)
        if joints is not None: at['JOINTS_0']=s.acc(joints,'VEC4',5123,34962);at['WEIGHTS_0']=s.acc(weights,'VEC4',target=34962)
        p=dict(attributes=at,indices=s.acc(tri.reshape(-1),'SCALAR',5125 if len(pos)>65535 else 5123,34963),material=mat)
        if morphs: p['targets']=[dict(POSITION=s.acc(m,'VEC3',mm=True,target=34962)) for m in morphs]
        return p
    def save(s,f):
        j={k:v for k,v in s.j.items() if v or k in('scene',)};j['buffers']=[dict(byteLength=len(s.b))]
        js=json.dumps(j,separators=(',',':')).encode();js+=b' '*(-len(js)%4);b=bytes(s.b)+b'\0'*(-len(s.b)%4)
        open(f,'wb').write(struct.pack('<4sII',b'glTF',2,12+8+len(js)+8+len(b))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(b),b'BIN\0')+b)
