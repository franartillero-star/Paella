shader_type canvas_item;
// Personajes y piezas: reciben la luz del sitio. Modulacion negra = silueta blanca (golpe)
uniform sampler2D luz:filter_linear,repeat_disable,hint_default_white; uniform float dia=1.0;
varying vec4 m;
void vertex(){ m=COLOR; }
void fragment(){ vec4 t=texture(TEXTURE,UV); vec4 o=t*m; if(m.r+m.g+m.b<.01&&m.a>.9) o=vec4(1.0,1.0,1.0,step(.5,t.a)); else if(t.a>.97&&t.a<.995) o=vec4(mix(t.rgb*1.15,t.rgb*texture(luz,SCREEN_UV).rgb*2.0,dia*.8)*m.rgb,m.a); else o.rgb*=texture(luz,SCREEN_UV).rgb*2.0; COLOR=o; }
