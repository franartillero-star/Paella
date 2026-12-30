"""Escribe los .import: hojas de personajes en compresion de GPU (ASTC/BPTC); fondos y retratos en WebP con perdida."""
import glob,os,re
G='/home/user/Paella/operacion-te-moruno/game/'
for f in glob.glob(G+'chars/*.webp')+glob.glob(G+'fondos/*.webp')+glob.glob(G+'retratos/*.webp')+glob.glob(G+'ui/*.webp')+glob.glob(G+'ui/*.png'):
    c='/chars/' in f;k={'compress/mode':2 if c else(0 if f.endswith('.png') else 1),'compress/high_quality':'true' if c else 'false','compress/lossy_quality':.88,'mipmaps/generate':'false','process/fix_alpha_border':'true','detect_3d/compress_to':0};i=f+'.import'
    if os.path.exists(i) and 'compress/mode' in open(i).read():
        s=o=open(i).read()
        for a,b in k.items():s=re.sub(rf'^{re.escape(a)}=.*$',f'{a}={b}',s,flags=re.M)
        if s!=o:open(i,'w').write(s)
    else:open(i,'w').write('[remap]\n\nimporter="texture"\ntype="CompressedTexture2D"\n\n[deps]\n\nsource_file="res://%s"\n\n[params]\n\n'%f[len(G):]+''.join(f'{a}={b}\n' for a,b in k.items()))
