shader_type spatial;
render_mode diffuse_lambert,specular_disabled,ambient_light_disabled;
// Astillas, cristales y cascotes sueltos: el color va en cada uno
#include "res://shaders/luz3.gdshaderinc"
varying vec3 wp; varying vec3 wn; varying flat vec4 co;
void vertex(){ co=INSTANCE_CUSTOM; wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL); }
void fragment(){ vec3 n=normalize(wn); vec3 c=lin(co.rgb); ALBEDO=sal(c*.8); EMISSION=sal(c*(sombra(wp,n)+lucecitas(wp,n)+vec3(.10,.14,.16)*max(0.0,co.a-1.0)*2.0*(1.0-.5*m_amb.w))); }
