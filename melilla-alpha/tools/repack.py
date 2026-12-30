"""Recomprime los recursos del APK (zlib 9) antes de alinear y firmar de nuevo."""
import zipfile,sys,zlib
from multiprocessing import Pool
a,b=sys.argv[1:3];Z=zipfile.ZipFile(a);O=zipfile.ZipFile(b,'w')
for i in Z.infolist():
    if i.filename.startswith('META-INF/') and i.filename.endswith(('.SF','.RSA','.MF','.EC')):continue
    d=Z.read(i);n=zipfile.ZipInfo(i.filename,(1981,1,1,1,1,2));n.external_attr=i.external_attr
    n.compress_type=zipfile.ZIP_STORED if i.filename=='resources.arsc' or i.filename.endswith(('.png','.webp')) else zipfile.ZIP_DEFLATED
    O.writestr(n,d,compresslevel=9)
O.close()
