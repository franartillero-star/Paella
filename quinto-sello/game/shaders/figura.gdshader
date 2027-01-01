shader_type spatial;
render_mode diffuse_lambert,cull_back,ambient_light_disabled;
#include "res://shaders/luz3.gdshaderinc"
#include "res://shaders/piel3.gdshaderinc"
uniform vec4 tin=vec4(1.0); // tinte
uniform vec4 des=vec4(0.0); // destello rgb y fuerza
uniform float alfa=1.0;
uniform vec4 propia=vec4(0.0); // luz propia para los menus (w=1)
varying vec3 wp; varying vec3 wn; varying vec3 lo; varying vec3 bp; varying vec4 ct; varying flat int ma; varying float pr_; varying vec2 br;
void vertex(){
	bp=VERTEX; cuerpo(VERTEX,NORMAL,UV,CUSTOM0,CUSTOM1,CUSTOM2);
	lo=VERTEX; { int k=int(CUSTOM0.x); /* ya es entero: sumarle medio se come el azul */ ct=vec4(float(k>>16),float((k>>8)&255),float(k&255),255.0)/255.0; ma=int(CUSTOM0.y+.5)&15; } VERTEX*=cua.w*.0625; wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL);
}
void fragment(){
	if(alfa<.99&&bay(FRAGCOORD.xy)>=alfa) discard;
	vec3 c=lin(ct.rgb),n=normalize(wn); float lum=0.0; br=vec2(0.0,8.0); vec3 q=bp;
	float ce=clamp(fwidth(q.y+q.x)*1.2,0.0,1.0),de=1.0-smoothstep(.12,.45,ce); // de lejos no hay trama que valga
	if(ma==3){ vec2 t=q.xy*9.0+q.zz*4.0; c*=1.0+de*(.10*sin(t.x)*sin(t.y)+.08*(rui(q.xy*3.0+q.z)-.5)); br=vec2(.05,6.0); }
	else if(ma==4){ float t=sin((q.y*1.6+q.x+q.z)*11.0); c*=1.0+de*(.13*t+.16*(rui(q.xy*5.0+q.zz*2.0)-.5)); br=vec2(.04,6.0); }
	else if(ma==5){ c*=1.0+.22*(rui(q.xy*4.0+q.zy*1.7)-.5); br=vec2(.30,18.0); }
	else if(ma==2){ c*=1.0+de*.22*(rui(vec2((q.x+q.z*.7)*7.0,q.y*.9))-.5); br=vec2(.12,12.0); }
	else if(ma==1){ c*=1.0+de*.07*(rui(q.xy*9.0+q.z*5.0)-.5); br=vec2(.09,10.0); }
	else if(ma==6) br=vec2(.95,38.0);
	else if(ma==7){ float y=dot(n,normalize(vec3(.3,.8,.5))); c=c*.5+vec3(.05,.09,.16)*smoothstep(-.2,.9,y)+vec3(.35,.42,.5)*smoothstep(.90,.96,sin(q.x*.9+q.y*1.1+y*3.0))*.5; br=vec2(1.3,70.0); }
	else if(ma==8) br=vec2(.9,60.0);
	else if(ma==9) lum=1.0;
	else if(ma==10){ c*=1.0+de*.34*(rui(vec2((q.x+q.z*.8)*6.0,q.y*2.2+q.z))-.5); br=vec2(.10,8.0); }
	else if(ma==11){ c*=1.0+.30*(rui(q.xy*2.6+q.zz*1.9)-.5); br=vec2(.05,8.0); }
	else if(ma==12) br=vec2(.45,30.0);
	else if(ma==13){ c*=1.0+.16*(rui(q.xy*1.1+q.zz*.8)-.5); br=vec2(.95,46.0); }
	else if(ma==14){ c*=1.0+.24*(rui(q.xy*2.0+q.zy)-.5); br=vec2(.16,14.0); }
	else if(ma==15){ c*=1.0+.30*(rui(vec2((q.x+q.z)*3.4,q.y*.55))-.5); br=vec2(.08,10.0); }
	else c*=1.0+.12*(rui(q.xy*2.2+q.z*1.7)-.5);
	c*=tin.rgb; c=mix(c,des.rgb,des.w); if(propia.w<.5) c=c*(ma==1?.80:.92)/(1.0+max(max(c.r,c.g),c.b)*.42); // a pleno sol no se queman
	float ao=.66+.34*smoothstep(0.0,10.0,lo.y); bool pr=propia.w>.5; float fu=pr?1.0:fuera(wp); pr_=pr?0.0:1.0; vec3 am=pr?propia.rgb:m_amb.rgb*1.18; vec3 lu=pr?vec3(0.0):lucecitas(wp,n);
	float fr=pow(1.0-clamp(dot(NORMAL,VIEW),0.0,1.0),3.0); ALBEDO=sal(c*fu); EMISSION=sal(fu*c*(am*(.62+.38*n.y)*ao+lu)+fu*(c*lum*1.3+des.rgb*des.w*.6+am*fr*(.10+.5*br.x)*ao));
}
void light(){ // luz que envuelve, relleno del lado de la camara, filo claro y brillo de cada material
	float nl=dot(NORMAL,LIGHT),en=ma==1?.28:.12; float a=clamp((nl+en)/(1.0+en),0.0,1.0)*ATTENUATION; float v=clamp(dot(NORMAL,VIEW),0.0,1.0); float r=1.0-v; r*=r*r;
	vec3 t=ma==1?mix(vec3(1.0,.62,.50),vec3(1.0),smoothstep(0.0,.45,a)):vec3(1.0);
	DIFFUSE_LIGHT+=(a*t+pr_*(1.0-a)*(.10+.16*v+.34*r*clamp(NORMAL.y+.35,0.0,1.0)))*LIGHT_COLOR/PI;
	float h=pow(clamp(dot(NORMAL,normalize(LIGHT+VIEW)),0.0,1.0),br.y); SPECULAR_LIGHT+=h*br.x*clamp(nl*3.0,0.0,1.0)*ATTENUATION*LIGHT_COLOR*.55;
}
