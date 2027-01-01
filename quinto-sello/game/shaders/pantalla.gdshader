shader_type canvas_item;
// Paso final: amplia la escena en pixeles limpios, resplandor, color y vineta
uniform sampler2D mundo:filter_linear,repeat_disable; uniform vec2 tam=vec2(640.0,360.0); uniform int cal=2; uniform float rojo=0.0; uniform float raro=0.0; uniform float gris=0.0; uniform float bri=0.0; uniform vec3 tinte=vec3(1.0);
vec3 lee(vec2 p,vec2 e){ vec2 i=floor(p); vec2 d=p-i-.5; vec2 r=.5-.5/e; vec2 f=(d-clamp(d,-r,r))*e+.5; return texture(mundo,(i+f)/tam).rgb; }
void fragment(){
	vec2 p=UV*tam; vec2 e=max(vec2(1.0),1.0/max(fwidth(p),vec2(.0001))); vec2 v=UV-.5; vec3 c;
	if(raro>0.0){ vec2 o=v*raro*3.2*tam; c=vec3(lee(p+o,e).r,lee(p,e).g,lee(p-o,e).b); } else c=lee(p,e);
	if(cal>1){
		vec3 b=vec3(0.0); for(int i=0;i<8;i++){ float a=float(i)*.7854+.39; float r=i%2==0?3.5:8.0; vec3 s=texture(mundo,(p+vec2(cos(a),sin(a))*r)/tam).rgb; b+=max(s-vec3(.86),vec3(0.0))*(i%2==0?1.0:.7); }
		c+=b*(.10+.22*bri);
	}
	float y=dot(c,vec3(.30,.55,.15)); c=mix(vec3(y),c,1.04-gris); c=mix(c,c*c*(3.0-2.0*c),.16); c*=tinte;
	c+=mix(vec3(-.006,-.002,.020),vec3(.014,.004,-.014),smoothstep(.15,.75,y));
	float q=dot(v*vec2(1.0,.9),v*vec2(1.0,.9)); c*=1.0-q*.42; c=mix(c,vec3(.75,.05,.08),rojo*smoothstep(.10,.42,q));
	COLOR=vec4(c,1.0);
}
