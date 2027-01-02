shader_type spatial;
render_mode blend_add,depth_draw_never,cull_disabled,ambient_light_disabled,specular_disabled,shadows_disabled;
// El aire de la calle: unas capas finas que solo se ven donde les da el sol. Entre casa y casa se dibujan los rayos.
#include "res://shaders/luz3.gdshaderinc"
uniform float den=.05;
varying vec3 wp;
void vertex(){ wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){ float t=m_var.x; float h=rui(wp.xz*.16+vec2(t*.10,wp.y*.7+t*.03))*.6+rui(wp.xz*.55-vec2(t*.21,t*.13)+wp.y)*.4; vec2 c=(wp.xz+vec2(t*.35+sin(t*.7+wp.y*3.0)*.3,t*.16))*5.0; vec2 i=floor(c); float mo=step(.994,az(i+wp.y*7.0))*smoothstep(.34,.05,length(fract(c)-.5))*(.5+.5*sin(t*2.0+az(i)*40.0));
	float bo=smoothstep(34.0,20.0,length(wp.xz-m_hoyo.xz)); ALBEDO=vec3(den*(.35+1.1*h*h)+mo*den*5.0)*bo; EMISSION=vec3(0.0); ROUGHNESS=1.0; }
void light(){ DIFFUSE_LIGHT+=ATTENUATION*LIGHT_COLOR/3.14159; }
