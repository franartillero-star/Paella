shader_type spatial;
render_mode cull_disabled,diffuse_lambert;
#include "res://shaders/env.gdshaderinc"
uniform sampler2D te:source_color,filter_linear_mipmap;uniform float em=1.6;uniform vec2 cell=vec2(.25,.25);uniform float depth=.05;uniform float ref=1.;
void fragment(){
	vec3 vt=vec3(dot(VIEW,TANGENT),dot(VIEW,BINORMAL),max(dot(VIEW,NORMAL),.35));vec2 o=-vt.xy/vt.z*depth*cell*vec2(1.,-1.);
	vec2 c=floor(UV/cell)*cell;vec2 u=clamp(UV+o,c+cell*.015,c+cell*.985);vec3 e=texture(te,u).rgb*COLOR.rgb;
	ALBEDO=vec3(.03)*tint;ROUGHNESS=mix(.5,.07,ref);SPECULAR=.6;AO=0.;AO_LIGHT_AFFECT=0.;EMISSION=e*em*tint+bl(vec3(.03),NORMAL,NORMAL,VIEW,.12,0.,1.,UV2,VIEW_MATRIX);}
