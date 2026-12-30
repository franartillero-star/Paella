shader_type spatial;
render_mode diffuse_lambert,specular_schlick_ggx;
uniform sampler2D tn:hint_normal,filter_linear_mipmap,repeat_enable;uniform vec3 deep:source_color=vec3(.02,.08,.11);uniform vec3 glow:source_color=vec3(.1,.12,.18);uniform float amp=.12;varying vec3 wp;
void vertex(){wp=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;VERTEX.y+=(sin(wp.x*.35+TIME*1.1)+sin(wp.z*.5-TIME*.9+wp.x*.13))*amp;}
void fragment(){vec3 a=texture(tn,wp.xz*.06+TIME*vec2(.012,.02)).rgb*2.-1.;vec3 b=texture(tn,wp.zx*.13-TIME*vec2(.02,.011)).rgb*2.-1.;vec3 n=normalize(vec3((a.xy+b.xy)*.55,1.));NORMAL=normalize((VIEW_MATRIX*vec4(n.x,n.z,n.y,0.)).xyz);
	float f=pow(1.-max(dot(NORMAL,VIEW),0.),4.);float fo=smoothstep(.62,.9,a.x*b.y+.5+sin(wp.z*.8+TIME)*.12);ALBEDO=deep;ROUGHNESS=.08;METALLIC=0.;SPECULAR=.9;EMISSION=deep*.5+glow*f+vec3(.5,.6,.65)*fo*.25;}
