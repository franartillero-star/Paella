#!/usr/bin/env python3
"""postales.py: elige desde donde se ve mejor cada sitio conocido sin que otra casa se ponga delante (usa r_h.dat y a_h.dat)."""
import sys,json,struct,zlib,io,contextlib,numpy as np,ciudad3 as c3,monum3 as mo
from shapely.ops import unary_union
MAL={'Teatro Kursaal':20,'Monumental Cinema Sport':20,'Mercado Central':60,'Torres V Centenario':60,'Estación Marítima':60,'Hospital del Rey':60,'Mercado del Mantelete':40,'Sagrado Corazón':10} # las que tenian una casa delante, y cuanto se puede girar
def alturas(k):b=open(f'{c3.GM}{k}_h.dat','rb').read();w,h,_=struct.unpack('<III',b[:12]);return np.frombuffer(zlib.decompress(b[12:]),np.uint8).reshape(h,w)/8.
def pasa(k):
    with contextlib.redirect_stdout(io.StringIO()):S=c3.prepara(k=='a');po,_=c3.nombres(S)
    Z=alturas(k);f=f'{c3.GM}{k}.json';J=json.load(open(f));T={p[0]:p for p in c3.POS};out=[]
    for p in po:
        q=T[p[0]][2];g=None
        if isinstance(q,str):g=max(S.hito[q],key=lambda g:g.area) if q in S.hito else next((b['g'] for b in S.ed if b['n']==q),None)
        if p[0].startswith('Torres'):g=unary_union([b['g'] for b in S.ed if b['k'] in('torre',)]) or g
        if g is None or p[0] not in MAL:out.append(p+[29]);continue
        L=[]
        for h in getattr(g,'geoms',[g]):
            h=h.simplify(.5);c=np.array(h.exterior.coords);sg=1 if h.exterior.is_ccw else -1;ce=np.array(h.representative_point().coords[0]);H=max(3.,np.percentile(Z[max(0,int(ce[1])-3):int(ce[1])+4,max(0,int(ce[0])-3):int(ce[0])+4],70))
            for a,b in zip(c,c[1:]):
                l=np.hypot(*(b-a))
                if l<.8:continue
                n=np.array((b[1]-a[1],-(b[0]-a[0])))/l*sg;m=max(1,int(l/1.5));L+=[(*(a+(b-a)*(i+.5)/m+n*.8),n[0],n[1],H,l/m) for i in range(m)]
        L=np.array(L);c0=np.array(p[2:4])/16.;cerca=np.hypot(L[:,0]-c0[0],L[:,1]-c0[1])<p[5]*.75;L=L[cerca] if cerca.sum()>3 else L;mj=None
        for dg in range(-MAL[p[0]],MAL[p[0]]+1,5):
            a=np.radians(p[4]+dg);u=np.array((np.sin(a),np.cos(a)));w=np.clip(L[:,2]*u[0]+L[:,3]*u[1],0,1)*L[:,5]
            if w.sum()<1:continue
            s=np.arange(.3,34,.6);X=np.clip((L[:,None,0]+u[0]*s).astype(int),0,Z.shape[1]-1);Y=np.clip((L[:,None,1]+u[1]*s).astype(int),0,Z.shape[0]-1);D=Z[Y,X]
            for pi in(29,34,39,44,50,56):
                vis=np.mean([~(D>L[:,4:5]*fr+s*np.tan(np.radians(pi))).any(1) for fr in(.2,.45,.7,.95)],0);v=(w*vis).sum()/L[:,5].sum();no=v*(1-.006*(pi-29))-.0011*abs(dg)
                if mj is None or no>mj[0]:mj=(no,dg,pi,(w*vis).sum()/w.sum())
        _,dg,pi,vv=mj;print(k,p[0],'gira',dg,'pica',pi,'se ve %.0f%%'%(100*vv));p[4]=round(p[4]+dg,1);out.append(p+[pi])
    J['pos']=out;json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    for k in sys.argv[1:] or('r','a'):pasa(k)
