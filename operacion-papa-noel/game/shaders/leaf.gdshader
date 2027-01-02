shader_type spatial;
render_mode cull_disabled,diffuse_lambert,specular_disabled;
#include "res://shaders/env.gdshaderinc"
void fragment(){
	vec4 t=texture(ta,UV);ALPHA=t.a;ALPHA_SCISSOR_THRESHOLD=.4;
	vec3 a=t.rgb*COLOR.rgb;vec3 r=texture(tr,UV).rgb;vec3 nm=texture(tn,UV).rgb*2.-1.;nm.z=sqrt(max(0.,1.-dot(nm.xy,nm.xy)));float ro=r.g;
	float up=smoothstep(.6,.95,wn.y);
	vec3 g=NORMAL;if(!FRONT_FACING&&true)g=-g;vec3 n=normalize(TANGENT*nm.x+BINORMAL*nm.y+g*nm.z);
	NORMAL=n;ALBEDO=a*tint;ROUGHNESS=ro;METALLIC=r.b;SPECULAR=.5;AO=0.;AO_LIGHT_AFFECT=0.;
	EMISSION=bl(a,n,g,VIEW,ro,r.b,r.r,UV2,VIEW_MATRIX)*tint;
}
