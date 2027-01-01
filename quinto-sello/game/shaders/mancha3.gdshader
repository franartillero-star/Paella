shader_type spatial;
render_mode unshaded,cull_disabled,depth_draw_never,shadows_disabled,blend_mix;
// manchas de tinta y rodadas pegadas al suelo
#include "luz3.gdshaderinc"
varying vec2 d; varying vec3 w;
void vertex(){ d=INSTANCE_CUSTOM.xy; w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){
	vec2 p=UV*2.0-1.0; float a; vec3 c=vec3(.040,.018,.075);
	if(d.x>3.5){ a=(1.0-smoothstep(.5,1.0,abs(p.y)))*(1.0-smoothstep(.55,1.0,abs(p.x)))*.34; c=vec3(.03); }
	else{
		float r=length(p),g=atan(p.y,p.x),s=d.y*40.0+d.x*7.0; float b=.56+.14*sin(g*3.0+s)+.10*sin(g*5.0-s*1.7)+.09*sin(g*9.0+s*.6)+.05*sin(g*14.0+s);
		a=1.0-smoothstep(b-.05,b,r); for(int i=0;i<4;i++){ float k=s+float(i)*1.9; vec2 q=vec2(cos(k),sin(k))*(.72+.14*sin(k*3.1)); a=max(a,1.0-smoothstep(.07,.11,length(p-q)*(1.0+.5*sin(k)))); }
		if(a<.02) discard; float br=smoothstep(b-.22,b-.06,r); c=mix(c,vec3(.10,.05,.17),br*.8); a*=.84;
		vec3 l=lucecitas(w,vec3(0.0,1.0,0.0)); c*=(m_amb.rgb*2.2+l*1.4+.35); c+=vec3(.5,.45,.7)*smoothstep(.93,.99,rui(w.xz*9.0+s))*.25*(1.0-br);
	}
	ALBEDO=sal(c); ALPHA=a;
}
