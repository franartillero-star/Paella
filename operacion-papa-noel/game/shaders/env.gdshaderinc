// Material PBR del escenario: albedo+normal+ORM, lightmap horneado con direccion dominante, nieve y charcos.
uniform sampler2D ta:source_color,filter_linear_mipmap_anisotropic,repeat_enable;
uniform sampler2D tn:hint_normal,filter_linear_mipmap,repeat_enable;
uniform sampler2D tr:filter_linear_mipmap,repeat_enable;
uniform sampler2D lm:filter_linear,repeat_disable;
uniform sampler2D ld:filter_linear,repeat_disable;
uniform sampler2D sn:filter_linear_mipmap,repeat_enable;
global uniform float wet;global uniform float snow;global uniform vec3 tint;global uniform float gain;global uniform vec3 fill;
varying vec3 wp;varying vec3 wn;
void vertex(){wp=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;wn=NORMAL;}
vec3 bl(vec3 a,vec3 n,vec3 g,vec3 v,float ro,float mt,float ao,vec2 uv2,mat4 vm){
	vec3 L=texture(lm,uv2).rgb;L=L*L*6.*gain+fill*(.7+.3*g.y);
	vec3 d=normalize((vm*vec4(texture(ld,uv2).rgb*2.-1.,0.)).xyz);
	float r=clamp(max(dot(n,d),0.)/max(dot(g,d),.3),.25,1.7);
	vec3 h=normalize(d+v);float e=exp2(10.*(1.-ro)+1.);float sp=pow(max(dot(n,h),0.),e)*(e+8.)*.04*mix(.04+.5*pow(1.-max(dot(v,h),0.),5.),.7,mt);
	return (a*(1.-mt*.6)*r*ao+min(sp,3.)*mix(vec3(1.),a,mt))*L;}
