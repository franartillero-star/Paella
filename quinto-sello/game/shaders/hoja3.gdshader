shader_type spatial;
render_mode diffuse_lambert_wrap,specular_disabled,cull_disabled,ambient_light_disabled;
#include "res://shaders/luz3.gdshaderinc"
uniform sampler2D hoj:filter_linear_mipmap,repeat_disable;
uniform vec4 tin=vec4(1.0);
varying vec3 wp; varying vec3 wn; varying vec3 ct;
void vertex(){ ct=CUSTOM0.rgb/255.0; wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; vec3 o=MODEL_MATRIX[3].xyz; float t=m_var.x,k=max(0.0,VERTEX.y)*.030*(.5+m_var.z); wp.xz+=vec2(sin(t*1.3+o.x*.7+o.z*.4)+.5*sin(t*3.1+wp.x*1.7+wp.y*2.0),cos(t*1.1+o.z*.6)+.5*sin(t*2.7+wp.z*1.9+wp.y))*k; VERTEX=(inverse(MODEL_MATRIX)*vec4(wp,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL); }
void fragment(){
	vec4 t=texture(hoj,UV); if(t.a<.42||tapa(wp,FRAGCOORD.xy)) discard;
	vec3 n=normalize(wn); vec3 c=lin(clamp(ct*t.r*1.72,0.0,1.0))*tin.rgb; ROUGHNESS=.45; NORMAL=normalize((VIEW_MATRIX*vec4(n,0.0)).xyz);
	float fu=fuera(wp); ALBEDO=sal(c*fu); EMISSION=sal(c*(sombra(wp,vec3(0.0,n.y,0.0))*.95+lucecitas(wp,n))*fu);
}
