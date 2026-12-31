shader_type canvas_item;
// Suelo de la ciudad por trozos, con sombras que se alargan segun la hora, nubes, lluvia y agua animada
#include "res://shaders/comun.gdshaderinc"
uniform sampler2D alt:filter_linear,repeat_disable,hint_default_black; uniform vec2 tam_m=vec2(1.0); uniform vec2 sol=vec2(.8,.35); uniform float ksol=0.0; uniform vec3 csom=vec3(.50,.53,.80); uniform bool arr=false; uniform vec4 sala=vec4(0.0); uniform int cal=2;
varying vec2 wp;
void vertex(){ wp=VERTEX; }
void fragment(){
	vec4 o=texture(TEXTURE,UV); vec2 p=floor(wp)+.5; vec3 l=luces(SCREEN_UV);
	if(o.a<.1){ COLOR=vec4(0.0); }
	else if(o.a>.4&&o.a<.6){
		vec3 c=agua(p,o.r,l);
		if(cal>0&&ksol>0.0){ float s=0.0; for(int i=1;i<9;i++){ float z=float(i)*9.0; vec4 h=texture(alt,(p-sol*z)/tam_m); s=max(s,smoothstep(0.0,8.0,max(h.r,h.g)*255.0-z)); } c*=mix(vec3(1.0),csom,s*ksol*.7); }
		COLOR=vec4(c,1.0);
	}
	else if(o.a>.2&&o.a<.3){ // vacio
		float e=azar(floor(p/1.0)+floor(vec2(t*2.0,t*1.5))); float n=texture(nub,p/260.0+vec2(t*.01,t*.006)).r+texture(nub,p/140.0-vec2(t*.013,0.0)).r;
		vec3 c=mix(vec3(.045,.02,.10),vec3(.20,.09,.34),smoothstep(.8,1.35,n)); c=mix(c,vec3(.20,.42,.50),smoothstep(1.28,1.5,n)*.6); if(e>.9965) c=vec3(.7,.95,1.0);
		COLOR=vec4(c,1.0);
	}
	else {
		vec3 c=o.rgb; bool lum=o.a>.97&&o.a<.995;
		if(lum){ vec3 vi=vec3(.36,.52,.64)*(.55+dot(c,vec3(.33))*.7); COLOR=vec4(mix(c*1.12,vi*l,dia),1.0); }
		else {
			float h0=0.0; if(!arr) h0=texelFetch(alt,ivec2(p/4.0),0).r;
			if(!arr&&h0<.004){
				if(ksol>0.0&&cal>0){
					float s=0.0; int N=cal>1?16:9; float pz=cal>1?5.5:10.0;
					for(int i=0;i<N;i++){ float z=(float(i)+.35)*pz; vec4 h=texture(alt,(p-sol*z)/tam_m); s=max(s,smoothstep(0.0,7.0,max(h.r,h.g)*255.0-z)); }
					c*=mix(vec3(1.0),csom,s*ksol);
				}
				if(mojado>0.0){
					float ch=smoothstep(1.14,1.20,texture(nub,p/190.0).r+texture(nub,p/67.0+.4).r); vec3 r=c*mix(1.0,.66,mojado);
					vec3 re=luces(SCREEN_UV+vec2(sin(p.y*.4+t*3.0)*.0025,.06)); r=mix(r,r*.60+re*vec3(.13,.16,.20)+max(vec3(0.0),re-vec3(.95))*.30+vec3(.05)*step(.6,fract((p.x+p.y*3.0)/64.0+t*.05)),ch*mojado*.85);
					vec2 g=floor(p/7.0); float fa=fract(t*1.4+azar(g)*7.0); float di=distance(p,(g+.3+.4*azar(g+3.1))*7.0); if(azar(g+floor(t*1.4+azar(g)*7.0))>.86&&abs(di-fa*4.0)<.6) r+=vec3(.16)*(1.0-fa)*mojado;
					c=r;
				}
			}
			if(knub>0.0&&cal>0){ float n=texture(nub,p/1500.0+vec2(t*.0042,t*.0017)).r+.5*texture(nub,p/620.0+vec2(t*.006,0.0)).r; c*=mix(vec3(1.0),vec3(.74,.78,.90),smoothstep(.80,.98,n)*knub); }
			COLOR=vec4(c*l,1.0);
		}
	}
	if(sala.z>1.0){ vec2 q=max(sala.xy-p,p-sala.xy-sala.zw); float d=max(q.x,q.y); COLOR.rgb*=1.0-.86*smoothstep(-6.0,14.0,d); }
}
