shader_type spatial;
render_mode unshaded,cull_disabled,depth_draw_never,shadows_disabled,blend_mix;
// motas, humo y destellos: INSTANCE_CUSTOM.x  0 cuadrada, 1 redonda, 2 halo, 3 estrella
varying vec4 co; varying float ti;
vec3 lin(vec3 c){ return c*(c*(c*.305306011+.682171111)+.012522878); }
void vertex(){ co=COLOR; ti=INSTANCE_CUSTOM.x; }
void fragment(){ vec2 p=UV*2.0-1.0; float r=length(p); float a=co.a; vec3 c=co.rgb;
	if(ti>2.5){ float s=max(1.0-abs(p.x)*1.15-abs(p.y)*7.0,1.0-abs(p.y)*1.15-abs(p.x)*7.0); if(s<=0.0) discard; }
	else if(ti>1.5){ a*=pow(max(0.0,1.0-r),2.0); }
	else if(ti>.5){ if(r>1.0) discard; c*=p.y>.25?.78:(p.y<-.35?1.08:1.0); }
	ALBEDO=c; ALPHA=a; }
