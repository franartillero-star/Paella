shader_type canvas_item;
// Dibuja las casillas del mundo leyendo su numero en una textura. alfa 128 = agua animada, alfa 64 = vacio
uniform sampler2D idx:filter_nearest; uniform sampler2D atl:filter_nearest;
uniform vec2 cam; uniform vec2 tam; uniform int cols=64; uniform float t; uniform bool fondo=true; uniform float raro=0.0;
uniform vec3 a1=vec3(.09,.25,.47); uniform vec3 a2=vec3(.13,.40,.62); uniform vec3 a3=vec3(.27,.62,.76); uniform vec3 a4=vec3(.80,.95,.96);
float h(ivec2 p){ int n=(p.x*7349+p.y*9151)&1023; n=(n*n*13+n*37)&1023; return float(n)/1023.0; }
void fragment(){
	ivec2 s=ivec2(floor(UV*tam)); ivec2 p=ivec2(cam)+s; ivec2 c=ivec2(p.x>>4,p.y>>4); ivec2 q=ivec2(p.x&15,p.y&15);
	vec4 o=vec4(0.0); ivec2 W=textureSize(idx,0);
	if(c.x>=0&&c.y>=0&&c.x<W.x&&c.y<W.y){
		vec4 k=texelFetch(idx,c,0); int n=int(k.r*255.0+.5)+int(k.g*255.0+.5)*256;
		if(n>0||fondo) o=texelFetch(atl,ivec2((n%cols)*16+q.x,(n/cols)*16+q.y),0);
	} else if(fondo) o=vec4(.08,0.0,0.0,.5);
	if(fondo&&o.a>.4&&o.a<.6){ // agua
		float d=o.r; float T=floor(t*5.0)/5.0;
		float w=sin(float(p.x)*.19+T*1.3+sin(float(p.y)*.13+T*.7)*2.2)+sin(float(p.y)*.33-T*1.1+float(p.x)*.05);
		vec3 col=d<.15?a1:(d<.32?mix(a1,a2,.6):a2);
		if(w>1.15) col=d<.15?mix(a1,a2,.55):mix(a2,a3,.55);
		int f=int(T*5.0); if(h(ivec2(p.x>>2,(p.y+f/3)>>1))>.988&&w>.3) col=a3;
		if(d>.7){ float e=sin(float(p.x)*.45+float(p.y)*.45+T*3.0); col=e>-.2?a4:a3; }
		o=vec4(col,1.0);
	} else if(fondo&&o.a>.2&&o.a<.3){ // vacio
		ivec2 v=p+ivec2(int(t*3.0),int(t*2.0)); float e=h(ivec2(v.x,v.y)); vec3 col=mix(vec3(.05,.02,.10),vec3(.12,.05,.22),step(.55,.5+.5*sin(float(p.y+p.x)*.05+t*.6)));
		if(e>.991) col=mix(vec3(.45,.35,.75),vec3(.7,1.0,.95),step(.5,fract(t*.7+e*37.0)));
		o=vec4(col,1.0);
	}
	if(!fondo&&o.a<.9) o.a=0.0;
	COLOR=o;
}
