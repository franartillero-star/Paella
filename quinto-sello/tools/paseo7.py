"""El recorrido del autobus que no para (7.0): una vuelta completa, Paseo Maritimo abajo y vuelta por las avenidas y el puente, siempre por calzada ancha.
Anade 'bus' a game/mapa/juegos.json sin tocar lo demas. Se lanza suelto, despues de juegos_sitios.py"""
import os
f=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'juegos_sitios.py')).read();exec(f[:f.index("s=js['sitios']")])
C=np.where(dt>=1.4,np.where(te==6,1+9./(dt**2+.4),14.+20./(dt+.5)),np.where(col==0,200.,9999.)) # por el asfalto
P=[(838,868),(853,888),(865,925),(865,968),(833,1034),(812,1090),(800,1120),(790,1140),(775,1170),(753,1215),(771,1250),(797,1298),(744,1325),(656,1353),(647,1320),(627,1205),(643,1135),(680,1060),(700,1020),(706,965),(745,915),(790,886)]
L,m=via(P,1);J=json.load(open(G+'juegos.json'));q=junto((int(L[6][0]),int(L[6][1])),2.,16,(7,18));J['bus']={'p':L,'s':list(q) if q else [int(L[6][0]),int(L[6][1])]}
json.dump(J,open(G+'juegos.json','w'),separators=(',',':'));print(len(L),'puntos',m,'m; cartel',J['bus']['s'],'ancho min',min(round(float(dt[int(y),int(x)]),1) for x,y in L))
w=[round(float(dt[int(y),int(x)]),1) for x,y in L];print('estrechos',[(i,L[i],w[i]) for i in range(len(L)) if w[i]<2.6][:20]);import sys
if len(sys.argv)>1:
    import PIL.Image as I
    im=np.zeros((H,W,3),np.uint8)+120;im[col==1]=(60,50,50);im[(col==2)|(col==3)]=(40,90,160);im[te==6]=(200,200,200);im[te==2]=(230,210,140)
    for a in L:im[int(a[1])-1:int(a[1])+1,int(a[0])-1:int(a[0])+1]=(255,0,0)
    I.fromarray(im[840:1400,600:900]).resize((900,1680),0).save(sys.argv[1])
