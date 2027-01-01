shader_type spatial;
render_mode diffuse_lambert,specular_disabled,cull_back,ambient_light_disabled;
#include "res://shaders/luz3.gdshaderinc"
uniform sampler2D hue:filter_nearest,repeat_disable;
uniform vec4 cua=vec4(0.0,0.0,0.0,1.0); // cuadro a, cuadro b, mezcla, escala
uniform vec4 pre=vec4(0.0); // lo que hacia antes: a, b, mezcla y cuanto queda de ello
uniform vec4 sup=vec4(0.0); // el tronco va a lo suyo: a, b, mezcla y cuanto manda
uniform vec4 tor=vec4(0.0,0.0,0.0,-1.0); // giro del tronco, giro de la cabeza, inclinacion del tronco, ranura de cadera y cuello (-1: no tiene)
uniform vec4 tin=vec4(1.0); // tinte
uniform vec4 des=vec4(0.0); // destello rgb y fuerza
uniform vec4 cara=vec4(0.0); // boca abierta, parpados, cejas (1 enfado, -1 asombro), sonrisa
uniform float alfa=1.0;
uniform vec4 propia=vec4(0.0); // luz propia para los menus (w=1)
varying vec3 wp; varying vec3 wn; varying vec3 lo; varying vec4 ct; varying float pr_;
vec4 hu(int s,vec4 q){ return mix(texelFetch(hue,ivec2(s,int(q.x+.5)),0),texelFetch(hue,ivec2(s,int(q.y+.5)),0),q.z); }
vec4 ba(int s){ vec4 a=hu(s,cua); return pre.w>.004?mix(a,hu(s,pre),pre.w):a; }
void vertex(){
	int s=int(UV.x+.01)*3; float fr=fract(UV.x+.01)-.01; float wt=clamp(fr*2.2223,0.0,1.0),wh=step(.6,fr); int r=int(tor.w+.5)*3; bool co=tor.w>-.5;
	vec4 a=ba(s),b=ba(s+1),c=UV.y<.5?ba(s+2):vec4(0.0); vec3 v=VERTEX; vec3 n=NORMAL; vec3 ca=vec3(0.0),cu=ca;
	if(co){ ca=ba(r).xyz; cu=ba(r+1).xyz; }
	if(co&&sup.w>.004){
		float k=wt*sup.w; vec3 cs=hu(r,sup).xyz,ds=ca-cs; cu=mix(cu,hu(r+1,sup).xyz+ds,sup.w);
		if(k>.004){
			vec4 x=hu(s,sup),y=hu(s+1,sup),z=UV.y<.5?hu(s+2,sup):vec4(0.0);
			if(UV.y<.5){ x.w+=ds.x; y.w+=ds.y; z.w+=ds.z; }else{ x.xyz+=ds; y.xyz+=ds; }
			a=mix(a,x,k); b=mix(b,y,k); c=mix(c,z,k);
		}
	}
	if(UV.y<.5){
		if(UV.y>.05){ // los rasgos: la boca se abre y sonrie, los ojos parpadean
			vec3 cy=vec3(a.y,b.y,c.y); float ly=max(length(cy),1e-4); vec3 uy=cy/ly; vec3 d=vec3(0.0);
			if(UV.y<.15){ v.y*=max(ly,.34+cara.x*1.15)/ly; v.x*=1.0+cara.w*.45-cara.x*.10; d=uy*(cara.w*(.95*v.x*v.x-.25)-cara.x*.55); }
			else if(UV.y<.25){ float k=clamp(cara.x*1.5,0.0,1.0); v.y*=max(ly,.40*k)/ly; d=uy*(cara.x*.10)*k; }
			else v.y*=1.0-.93*cara.y;
			a.w+=d.x; b.w+=d.y; c.w+=d.z;
		}
		VERTEX=vec3(dot(a.xyz,v)+a.w,dot(b.xyz,v)+b.w,dot(c.xyz,v)+c.w);
		vec3 x=cross(b.xyz,c.xyz),y=cross(c.xyz,a.xyz),z=cross(a.xyz,b.xyz); float e=dot(a.xyz,x)<0.0?-1.0:1.0;
		NORMAL=normalize(vec3(dot(x,n),dot(y,n),dot(z,n))*e+vec3(0.0,1e-5,0.0));
	}else{
		if(fract(UV.y)>.05){ a.y+=-.95*max(cara.z,0.0)+.9*max(-cara.z,0.0)+.25*cara.w; b.y+=.35*max(cara.z,0.0)+.7*max(-cara.z,0.0); }
		vec3 d=b.xyz-a.xyz; float l=length(d); d=l>1e-4?d/l:vec3(0.0,1.0,0.0); vec3 u=abs(d.y)<.9?normalize(cross(d,vec3(0.0,1.0,0.0))):normalize(cross(d,vec3(1.0,0.0,0.0))); vec3 w=cross(u,d);
		vec3 q=u*n.x+d*n.y+w*n.z; VERTEX=(UV.y>1.5?b.xyz+q*b.w:a.xyz+q*a.w); NORMAL=q;
	}
	if(co){
		if(wh>.5&&abs(tor.y)>.002){ float q=tor.y,sn=sin(q),cs=cos(q); mat3 R=mat3(vec3(cs,0.0,-sn),vec3(0.0,1.0,0.0),vec3(sn,0.0,cs)); VERTEX=cu+R*(VERTEX-cu); NORMAL=R*NORMAL; }
		if(abs(tor.z)>.002){ float q=tor.z*wt,sn=sin(q),cs=cos(q); mat3 R=mat3(vec3(1.0,0.0,0.0),vec3(0.0,cs,sn),vec3(0.0,-sn,cs)); VERTEX=ca+R*(VERTEX-ca); NORMAL=R*NORMAL; }
		if(abs(tor.x)>.002){ float q=tor.x*wt,sn=sin(q),cs=cos(q); mat3 R=mat3(vec3(cs,0.0,-sn),vec3(0.0,1.0,0.0),vec3(sn,0.0,cs)); VERTEX=ca+R*(VERTEX-ca); NORMAL=R*NORMAL; }
	}
	lo=VERTEX; ct=CUSTOM0/255.0; VERTEX*=cua.w*.0625; wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL);
}
void fragment(){
	if(alfa<.99&&bay(FRAGCOORD.xy)>=alfa) discard;
	vec3 c=lin(ct.rgb); float h=fract(sin(dot(floor(lo*1.3+.5),vec3(12.98,78.23,37.71)))*43758.5); c*=.90+.20*h; c*=tin.rgb; c=mix(c,des.rgb,des.w);
	vec3 n=normalize(wn); float lum=1.0-ct.a;
	float ao=.62+.38*smoothstep(0.0,10.0,lo.y); bool pr=propia.w>.5; float fu=pr?1.0:fuera(wp); pr_=pr?0.0:1.0; vec3 am=pr?propia.rgb:m_amb.rgb*1.18; vec3 lu=pr?vec3(0.0):lucecitas(wp,n); ALBEDO=sal(c*fu); EMISSION=sal(fu*c*(am*(.62+.38*n.y)*ao+lu)+fu*(c*lum*1.3+des.rgb*des.w*.6));
}
void light(){ // a la sombra de una casa, luz de relleno del lado de la camara y un filo claro: que nunca se pierdan en la calle
	float a=clamp(dot(NORMAL,LIGHT),0.0,1.0)*ATTENUATION; float v=clamp(dot(NORMAL,VIEW),0.0,1.0); float r=1.0-v; r*=r*r;
	DIFFUSE_LIGHT+=(a+pr_*(1.0-a)*(.10+.16*v+.34*r*clamp(NORMAL.y+.35,0.0,1.0)))*LIGHT_COLOR/PI;
}
