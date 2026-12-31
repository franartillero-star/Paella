shader_type canvas_item;
// Transiciones: 1 iris, 2 persianas, 3 cambio de dimension
uniform sampler2D pan:hint_screen_texture,filter_nearest; uniform int modo=0; uniform float k=0.0; uniform vec2 cen; uniform vec2 tam; uniform float t;
void fragment(){
	vec2 p=floor(UV*tam); vec4 o=vec4(0.0);
	if(modo==1){ float r=(1.0-k)*length(tam)*.62; float d=distance(p,cen); if(d>r) o=vec4(.03,.01,.07,1.0); else if(d>r-3.0&&k>0.0) o=vec4(.95,.75,.3,1.0); }
	else if(modo==2){ if(fract(p.y/12.0)<k) o=vec4(.03,.01,.07,1.0); }
	else if(modo==3){ float d=distance(p,cen); float w=sin(d*.22-t*16.0)*k*13.0; vec2 q=p+normalize(p-cen+.01)*w; q=floor(q/(1.0+floor(k*7.0)))*(1.0+floor(k*7.0)); vec3 c=texture(pan,(q+.5)/tam).rgb; float m=smoothstep(.0,1.0,k); c=mix(c,vec3(1.0)-c.gbr,m*step(d,k*length(tam)*.8)); o=vec4(mix(c,vec3(.45,.95,.88),max(0.0,k-.75)*3.0),1.0); }
	COLOR=o;
}
