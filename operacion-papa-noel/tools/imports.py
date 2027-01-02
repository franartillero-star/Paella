"""Ajusta los .import de Godot: compresion VRAM + mipmaps para texturas 3D, lightmaps sin comprimir en VRAM."""
import glob,re,sys
G=sys.argv[1];ch=0
def st(f,kv):
    global ch;s=o=open(f).read()
    for k,v in kv.items(): s=re.sub(rf'^{re.escape(k)}=.*$',f'{k}={v}',s,flags=re.M)
    if s!=o: open(f,'w').write(s);ch+=1
for f in glob.glob(G+'/tex/*.import'):
    n=f.split('/')[-1][:-11];k={'compress/mode':2,'mipmaps/generate':'true','detect_3d/compress_to':0,'compress/high_quality':'false'}
    if n.endswith('_n'): k['compress/normal_map']=1
    else: k['compress/normal_map']=2
    if n in('iron_a','fir_a','palm_a','sign_a'): k['process/fix_alpha_border']='true'
    st(f,k)
for f in glob.glob(G+'/levels/*.png.import'): st(f,{'compress/mode':1,'compress/lossy_quality':.92 if '_lm' in f else .75,'mipmaps/generate':'false','detect_3d/compress_to':0,'process/fix_alpha_border':'false'})
for f in glob.glob(G+'/chars/*.png.import'):
    n=f.split('/')[-1]; hero=any(h in n for h in('veterano','rockero','profe','tanque','rubio','krampus','papanoel'))
    st(f,{'compress/mode':2,'mipmaps/generate':'true','detect_3d/compress_to':0})
for f in glob.glob(G+'/levels/*.glb.import')+glob.glob(G+'/chars/*.glb.import'):
    st(f,{'meshes/generate_lods':'true','meshes/create_shadow_meshes':'true' if 'chars' in f else 'false','meshes/light_baking':0,'animation/import':'false'})
print('cambios',ch)
