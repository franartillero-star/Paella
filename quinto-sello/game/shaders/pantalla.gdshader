shader_type canvas_item;
// Paso final: amplia la escena en pixeles limpios, resplandor, color y vineta
uniform sampler2D mundo:filter_linear,repeat_disable; uniform vec2 tam=vec2(640.0,360.0); uniform int cal=2; uniform float rojo=0.0; uniform float raro=0.0; uniform float gris=0.0; uniform float bri=0.0; uniform vec3 tinte=vec3(1.0); uniform int dal=0; uniform float noc=0.0; uniform float foc=0.0;
vec3 lee(vec2 p,vec2 e){ vec2 i=floor(p); vec2 d=p-i-.5; vec2 r=.5-.5/e; vec2 f=(d-clamp(d,-r,r))*e+.5; return texture(mundo,(i+f)/tam).rgb; }
vec3 dalton(vec3 c){ // colores que se distinguen: lo que no se ve se pasa a lo que si
	vec3 l=vec3(dot(c,vec3(17.8824,43.5161,4.11935)),dot(c,vec3(3.45565,27.1554,3.86714)),dot(c,vec3(.0299566,.184309,1.46709)));
	if(dal==1) l.y=.494207*l.x+1.24827*l.z; else if(dal==2) l.x=2.02344*l.y-2.52581*l.z; else l.z=-.395913*l.x+.801109*l.y;
	vec3 e=c-vec3(dot(l,vec3(.0809444479,-.130504409,.116721066)),dot(l,vec3(-.0102485335,.0540193266,-.113614708)),dot(l,vec3(-.000365296938,-.00412161469,.693511405)));
	return clamp(dal<3?c+vec3(0.0,.7*e.r+e.g,.7*e.r+e.b):c+vec3(.7*e.b,.7*e.b,0.0),vec3(0.0),vec3(1.0));
}
void fragment(){
	vec2 p=UV*tam; vec2 e=max(vec2(1.0),1.0/max(fwidth(p),vec2(.0001))); vec2 v=UV-.5; vec3 c;
	if(raro>0.0){ vec2 o=v*raro*3.2*tam; c=vec3(lee(p+o,e).r,lee(p,e).g,lee(p-o,e).b); } else c=lee(p,e);
	if(cal>1){
		vec3 b=vec3(0.0); for(int i=0;i<8;i++){ float a=float(i)*.7854+.39; float r=(i%2==0?3.5:8.0)*(cal>2?tam.y/540.0:1.0); vec3 s=texture(mundo,(p+vec2(cos(a),sin(a))*r)/tam).rgb; b+=max(s-vec3(.86),vec3(0.0))*(i%2==0?1.0:.7); }
		c+=b*(.10+.22*bri+.10*noc+.10*foc);
	}
	float y=dot(c,vec3(.30,.55,.15)); c=mix(vec3(y),c,.93-gris); c=mix(c,c*c*(3.0-2.0*c),.16); c*=tinte;
	if(noc>.01){ float k=smoothstep(.04,.50,y); c*=mix(1.0,mix(.82,1.18,k),noc); c+=vec3(-.004,.002,.016)*noc*(1.0-k); } // de noche: sombras hondas y luces que mandan
	c+=mix(vec3(-.006,-.002,.020),vec3(.014,.004,-.014),smoothstep(.15,.75,y));
	float q=dot(v*vec2(1.0,.9),v*vec2(1.0,.9)); c*=1.0-q*.42; c=mix(c,vec3(.75,.05,.08),rojo*smoothstep(.10,.42,q));
	if(foc>.01) c=mix(c,c*vec3(1.10,1.03,.90)*(1.0-smoothstep(.05,.34,q)*.55),foc);
	if(dal>0) c=dalton(clamp(c,vec3(0.0),vec3(1.0)));
	COLOR=vec4(c,1.0);
}
