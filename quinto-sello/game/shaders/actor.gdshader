shader_type canvas_item;
// negro puro en la modulacion = silueta blanca (golpe recibido)
varying vec4 m;
void vertex(){ m=COLOR; }
void fragment(){ vec4 t=texture(TEXTURE,UV); if(m.r+m.g+m.b<.01&&m.a>.9) COLOR=vec4(1.0,1.0,1.0,t.a); }
