shader_type spatial;
render_mode diffuse_lambert,specular_disabled,cull_disabled,ambient_light_disabled;
#include "res://shaders/luz3.gdshaderinc"
uniform sampler2D cls:filter_nearest,repeat_disable;
uniform vec2 org=vec2(0.0);
uniform sampler2DArray sue:filter_linear_mipmap,repeat_enable;
uniform sampler2DArray mur:filter_linear_mipmap,repeat_enable;
uniform int capa[24];
uniform vec3 ag1:source_color=vec3(.06,.17,.27); uniform vec3 ag2:source_color=vec3(.11,.31,.40); uniform vec3 ag3:source_color=vec3(.30,.54,.56);
uniform float dentro=0.0; // mazmorra
uniform vec3 pared:source_color=vec3(.42,.36,.32);
varying vec3 wp;
void vertex(){ wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
ivec2 cl(ivec2 i){ ivec2 s=textureSize(cls,0); i-=ivec2(org); return ivec2(texelFetch(cls,clamp(i,ivec2(0),s-1),0).rg*255.0+.5); }
bool dura(int k){ int c=capa[clamp(k-8,0,23)]; return k>7&&(c==1||c==2||c==7||c==10||c==11); }
bool obra(int k){ int c=capa[clamp(k-8,0,23)]; return k>7&&(c<3||c==7||c==8||c==10||c==11); }
void vota(vec2 P,out vec4 w,out ivec4 k,out ivec4 gg,out int g,out int g2,out float m,out float m2){
	ivec2 i=ivec2(floor(P)); vec2 f=P-vec2(i); ivec2 a=cl(i),b=cl(i+ivec2(1,0)),c=cl(i+ivec2(0,1)),d=cl(i+ivec2(1,1));
	w=vec4((1.0-f.x)*(1.0-f.y),f.x*(1.0-f.y),(1.0-f.x)*f.y,f.x*f.y); k=ivec4(a.x,b.x,c.x,d.x); gg=ivec4(a.y,b.y,c.y,d.y);
	vec4 s; for(int j=0;j<4;j++) s[j]=dot(w,vec4(equal(k,ivec4(k[j]))));
	g=k.x; m=s.x; for(int j=1;j<4;j++) if(s[j]>m){ m=s[j]; g=k[j]; }
	g2=g; m2=0.0; for(int j=0;j<4;j++) if(k[j]!=g&&s[j]>m2){ m2=s[j]; g2=k[j]; }
}
vec3 muro_(vec3 q,vec3 v,float h,vec3 c){ vec2 u=vec2(q.x+q.z,h); return lin(c*texture(mur,vec3(u/8.0,dentro>.5?10.0:3.0)).r*1.7); }
void fragment(){
	vec2 wb=vec2(rui(wp.xz*5.3),rui(wp.xz*5.3+37.0))-.5; ivec4 k,gg; vec4 w; int g,g2; float m,m2;
	vota(wp.xz*4.0-.5+wb*.30*(1.0-dentro),w,k,gg,g,g2,m,m2);
	if(dentro<.5&&(!obra(g)||m2>.02&&!obra(g2)||m2<.3)) { ivec4 k3,q3; vec4 w3; int h,h2; float n1,n2; vota(wp.xz*4.0-.5+wb*1.7,w3,k3,q3,h,h2,n1,n2); if(!obra(h)||!obra(g)){ w=w3;k=k3;gg=q3;g=h;g2=h2;m=n1;m2=n2; } }
	vec3 V=normalize(wp-CAMERA_POSITION_WORLD); vec3 col; vec3 em=vec3(0.0); float amb=1.0; float sol=1.0;
	if(g>7){
		float la=float(capa[g-8]); col=lin(texture(sue,vec3(wp.xz/8.0,la)).rgb); int q=capa[g-8];
		float gr=0.0; if(g!=8||dentro>.5) gr=dot(w,vec4(gg)*vec4(lessThan(gg,ivec4(128))))/127.0;
		float gran=rui(wp.xz*.13)*.5+rui(wp.xz*.41+9.0)*.5; col*=.80+.42*gran;
		if(dentro<.5){
			int mk=cl(ivec2(floor(wp.xz*4.0+wb*.12))).y; float uso=rui(wp.xz*7.0)*.6+rui(wp.xz*23.0)*.4;
			if(q==0&&mk>=128&&uso<.80) col=mix(col,mk==129?lin(vec3(.80,.62,.24)):lin(vec3(.84,.82,.76)),.80*smoothstep(.80,.56,uso));
			if(q==0&&dura(g2)&&m2>.24) col=mix(col,lin(vec3(.62,.60,.58)),.9)*(.8+.3*step(.38,m2)); // bordillo
			else if(q==0&&dura(g2)&&m2>.10) col*=.66; else if(dura(g)&&g2>7&&capa[g2-8]==0&&m2>.06) col=mix(col,lin(vec3(.74,.71,.66)),.72);
			if(g2<3&&m2>.02&&dura(g)) col*=1.16;
			col=mix(col,col*vec3(.62,.66,.40),clamp(gr*1.1,0.0,.75));
			float mj=m_var.y; if(mj>.01){ float ch=smoothstep(.56,.66,rui(wp.xz*.8)*.65+rui(wp.xz*2.7)*.35)*(q<4||q==7||q==10||q==11||q==2?1.0:.4); col*=1.0-.36*mj; em+=mix(vec3(.03,.04,.07),vec3(.16,.20,.30),1.0-m_amb.w)*ch*mj*(.5+.5*rui(wp.xz*3.0+m_var.x*vec2(.9,1.3))); col*=1.0-.4*ch*mj;
				// reflejos: la luz que esta detras se estira hacia la camara sobre el agua
				float chs=mix(.16,1.0,ch)*mj*(dura(g)?1.0:.35); vec3 R_=reflect(V,vec3(0.0,1.0,0.0)); vec2 rz=R_.xz/max(.30,R_.y); float ond=(rui(wp.xz*vec2(3.1,2.3)+m_var.x*vec2(.5,.9))-.5)*(.5+1.6*(1.0-ch)); vec3 re=vec3(0.0);
				for(int j=0;j<4;j++){ vec3 a_=texture(m_luz,(wp.xz+rz*(1.1+float(j)*1.15)+ond*vec2(R_.z,-R_.x)*1.2-m_luzr.xy)*m_luzr.zw).rgb; re+=a_*a_*a_; }
				em+=re*chs*.62+mix(vec3(.05,.07,.13),vec3(.34,.40,.50),1.0-m_amb.w)*ch*chs*.30*pow(1.0-max(0.0,-V.y),1.5); }
		}else col*=.92;
	}else if(g==5){ col=vec3(0.0); amb=0.0;
	}else{
		float hon=g==4?3.2:(dentro>.5?.55:.62); vec3 pas=V/max(.15,-V.y)*hon/6.0; vec3 q=wp; bool mu=false; float h=0.0; vec2 wj=wb*1.25*(1.0-dentro);
		for(int j=1;j<=6;j++){ vec3 r=wp+pas*float(j); int z=cl(ivec2(floor(r.xz*4.0+wj))).x; if(z>7){ int cz=capa[z-8]; if(dentro>.5||(cz!=5&&cz!=6)){ mu=true; q=r; h=-r.y; } break; } q=r; }
		if(mu){ col=muro_(q,V,h,pared)*(g==4?max(0.0,1.0-h/2.6):.85); amb=g==4?.8:1.0; sol=.35; }
		else if(g==4){ col=mix(vec3(.004,.003,.010),vec3(.02,.014,.05),rui(q.xz*.7+m_var.x*.15)); amb=.5; em=col; }
		else{
			float D=float(cl(ivec2(floor(q.xz*4.0))).y)/16.0; float t=m_var.x; float o1=rui(q.xz*1.7+vec2(t*.33,t*.21)),o2=rui(q.xz*3.9-vec2(t*.41,-t*.27)); float o=o1*.6+o2*.4;
			col=mix(lin(ag2),lin(ag1),clamp(D*.22+(o1-.5)*.5,0.0,1.0)); col=mix(col,lin(ag3),smoothstep(1.1,.0,D)*.45*(1.0-dentro));
			float es=smoothstep(.13,.0,abs(D-.34-.26*sin(t*.55+rui(q.xz*.35)*5.0))-o*.08)*step(.50,o2+.10); es=max(es,smoothstep(.22,.06,D)*step(.46,o)); es=max(es,step(.80,o)*.20*smoothstep(.0,.35,o1-.30)); col=mix(col,lin(vec3(.80,.87,.88)),es*(dentro>.5?.30:.62));
			em+=vec3(1.0,.86,.60)*step(.86,o2*.55+rui(q.xz*9.0+t*.7)*.45)*(1.0-m_amb.w)*.34+lin(ag3)*.03;
		}
	}
	col=col/(1.0+max(max(col.r,col.g),col.b)*.34);
	float fu=fuera(wp); ALBEDO=sal(col*sol*fu); EMISSION=sal((col*(m_amb.rgb+lucecitas(wp,vec3(0.0,1.0,0.0)))*amb+em)*fu);
}
