shader_type spatial;
render_mode cull_back,diffuse_lambert;
#include "res://shaders/env.gdshaderinc"
void fragment(){
	vec4 t=texture(ta,UV);
	vec3 a=t.rgb*COLOR.rgb;vec3 r=texture(tr,UV).rgb;vec3 nm=texture(tn,UV).rgb*2.-1.;nm.z=sqrt(max(0.,1.-dot(nm.xy,nm.xy)));float ro=r.g;
	float up=smoothstep(.6,.95,wn.y);float s=texture(sn,wp.xz*.031).r*.62+texture(sn,wp.xz*.0093).r*.38;float k=up*smoothstep(1.02-snow,1.42-snow,s+r.r*.12-.05);a=mix(a,vec3(.80,.86,.95),k);ro=mix(ro,.75,k);nm=mix(nm,vec3((s-.5)*.6,0.,1.),k);
	float pu=up*wet*smoothstep(.50,.62,texture(sn,wp.xz*.045+.3).r)*step(wp.y,.3)*(1.-k);a*=1.-.45*max(pu,wet*.4*up);ro=mix(mix(ro,ro*.6,wet*up),.05,pu);nm=normalize(mix(nm,vec3(0.,0.,1.),pu*.95));
	vec3 g=NORMAL;if(!FRONT_FACING&&false)g=-g;vec3 n=normalize(TANGENT*nm.x+BINORMAL*nm.y+g*nm.z);
	NORMAL=n;ALBEDO=a*tint;ROUGHNESS=ro;METALLIC=r.b;SPECULAR=.5;AO=0.;AO_LIGHT_AFFECT=0.;
	EMISSION=bl(a,n,g,VIEW,ro,r.b,r.r,UV2,VIEW_MATRIX)*tint;
}
