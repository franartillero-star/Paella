// Piezas comunes: agua, luz y mojado
uniform sampler2D luz:filter_linear,repeat_disable,hint_default_white;
uniform sampler2D nub:filter_linear,repeat_enable,hint_default_white;
uniform float t; uniform float mojado=0.0; uniform float knub=0.0; uniform float dia=1.0;
uniform vec3 a1=vec3(.07,.27,.48); uniform vec3 a2=vec3(.11,.45,.64); uniform vec3 a3=vec3(.30,.70,.80); uniform vec3 a4=vec3(.86,.98,.97);
float azar(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
vec3 luces(vec2 s){ return texture(luz,s).rgb*2.0; }
// d: profundidad que trae la casilla (0 mar abierto .. 1 espuma)
vec3 agua(vec2 p,float d,vec3 l){
	float T=floor(t*8.0)/8.0;
	vec2 q=p*vec2(1.0,1.7);
	float n1=texture(nub,q/173.0+vec2(T*.021,T*.012)).r; float n2=texture(nub,q/97.0-vec2(T*.018,-T*.026)).r;
	float w=n1+n2; // 0..2
	vec3 c=d<.15?a1:(d<.32?mix(a1,a2,.55):mix(a2,a3,.42));
	c=mix(c,c*.86,smoothstep(.92,.80,w));
	float ca=abs(n1-n2); // cauticas finas
	if(ca<.018+.02*step(.2,d)) c=mix(c,a3,d<.15?.28:.55);
	if(w>1.24) c=mix(c,a3,.35);
	float br=azar(floor(p/2.0)+floor(T*4.0)); if(br>.9965&&w>1.05) c=a4;
	if(d>.7){ float e=sin((p.x+p.y*1.4)*.22+T*2.6+n1*9.0); c=e>.15?a4:(e>-.5?mix(a3,a4,.45):a3); }
	return c*l+max(vec3(0.0),l-vec3(1.0))*smoothstep(1.0,1.3,w)*.35;
}
