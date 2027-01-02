"""Patinete electrico en cinco direcciones -> gfx/patin.png (48x48, origen 24,40)"""
from props import *
def pa(e):
    for z in(-10,10):e.grupo();e.cil((0,2.2,z),2.4,2.4,.8,'neg',0,rz(PI/2),.3);e.grupo();e.cil((0,2.2,z),1.,1.,1.,'gri',0,rz(PI/2),.2)
    e.grupo();e.caja((0,3.4,-1.5),(2.6,.8,9),'tur',.4);e.grupo();e.caja((0,4.3,-1.5),(2.,.3,8),'osc',.1);e.grupo();e.cap((0,3,9),(0,21,6.2),1.,.9,'osc');e.grupo();e.cap((-5,21.4,6.),(5,21.4,6.),.8,.8,'osc');e.grupo();e.esf((0,17,7.8),1.3,'luz');e.grupo();e.esf((0,4.4,-11),1.1,'roj')
im=np.zeros((48,240,4),np.uint8)
for d in range(5):e=Esc();pa(e);im[:,d*48:d*48+48]=pixela(e,K_,48,48,24,40,-d*PI/4,.45,4,peso=SP,dz=2.6)[0]
Image.fromarray(im).save('../game/gfx/patin.png')
