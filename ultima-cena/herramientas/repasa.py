from imagen import *
CO=[int(round(a*FPS)) for a,_ in CORT];CU=[int(round(p[0]*FPS)) for p in P];ma={}
for q in QUI:
    a=[pose(q,i) for i in range(NF)]
    for k in('md','mi'):
        v=np.array([p[k] for p in a]);d=np.linalg.norm(np.diff(v,axis=0),axis=1);d[[c-1 for c in CO[1:]]]=0;j=np.where(d>2.1)[0]
        if len(j):print(q,k,'saltos',[(round((i+1)/FPS,2),round(float(d[i]),1)) for i in j[:14]])
    for k in('cy','cx','bota','tor'):
        v=np.array([p[k] for p in a]);d=abs(np.diff(v));d[[c-1 for c in CO[1:]]]=0;L_=.9 if k=='bota' else .2;j=np.where(d>L_)[0]
        if len(j):print(q,k,[(round((i+1)/FPS,2),round(float(d[i]),2)) for i in j[:10]])
    # coger y soltar la copa
    for x,y in TCO[q]:
        for t in(x,y):
            if t>120 or t<.1:continue
            i=int(np.ceil(t*FPS))-(1 if t==y else 0);p=pose(q,i);e=nueva();o=ponactor(e,q,p);sg=DIR.COPA[q];k='d' if sg>0 else 'i';c=o['m'+k];Rm=o['R'+k];ej=c-Rm[:,2]*1.0+Rm[:,1]*.55-V(0,3.1,0);h=gesto('copa',sg,0,t,q,None)[0];b=sitio(q)[0]+ry(p['yaw'])@(np.array(h)+V(-sg*1.0,-3.2,.55));b[1]=YT+.12;print(q,'copa',round(t,2),'desvio',np.round(ej-b,1),end=' | ')
    print()
