shader_type canvas_item;
// Sombra tumbada de los que se mueven
uniform vec4 c=vec4(.05,.03,.16,.42);
varying float k;
void vertex(){ k=COLOR.a; }
void fragment(){ COLOR=vec4(c.rgb,step(.5,texture(TEXTURE,UV).a)*c.a*k); }
