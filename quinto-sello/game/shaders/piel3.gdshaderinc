// Las figuras de la version 7: una piel y dos huesos por punto, gestos de la cara y lo que va suelto (pelo, faldones)
uniform sampler2D hue:filter_nearest,repeat_disable;
uniform vec4 cua=vec4(0.0,0.0,0.0,1.0); // cuadro a, cuadro b, mezcla, escala
uniform vec4 pre=vec4(0.0); // lo que hacia antes: a, b, mezcla y cuanto queda de ello
uniform vec4 sup=vec4(0.0); // el tronco va a lo suyo: a, b, mezcla y cuanto manda
uniform vec4 tor=vec4(0.0,0.0,0.0,-1.0); // giro del tronco, giro de la cabeza, inclinacion del tronco, ranura de cadera y cuello (-1: no tiene)
uniform vec4 cara=vec4(0.0); // boca abierta, parpados, cejas (1 enfado, -1 asombro), sonrisa
uniform vec2 mir=vec2(0.0); // adonde miran los ojos
uniform vec4 vai=vec4(0.0); // hacia donde se va lo que cuelga
vec4 hu(int s,vec4 q){ return mix(texelFetch(hue,ivec2(s,int(q.x+.5)),0),texelFetch(hue,ivec2(s,int(q.y+.5)),0),q.z); }
vec4 ba(int s){ vec4 a=hu(s,cua); return pre.w>.004?mix(a,hu(s,pre),pre.w):a; }
vec4 bb(int s,int t,float w){ vec4 a=ba(s); return w>.004?mix(a,ba(t),w):a; }
vec4 hb(int s,int t,float w){ vec4 a=hu(s,sup); return w>.004?mix(a,hu(t,sup),w):a; }
// VERTEX: sitio en el molde. UV.x: hueso a + parte del cuerpo (0 piernas, .45 tronco, .95 cabeza). CUSTOM0: color en 24 bits; material, hueso b, cuanto y gesto; suelto
void cuerpo(inout vec3 P,inout vec3 N,vec2 uv,vec4 k0,vec4 d1,vec4 d2){
	int kk=int(k0.y+.5),s=int(uv.x+.01)*3,t=((kk>>4)&255)*3,r=int(tor.w+.5)*3; float fr=fract(uv.x+.01)-.01,w=float((kk>>12)&127)/127.0,wt=clamp(fr*2.2223,0.0,1.0),wh=clamp((fr-.45)*2.0,0.0,1.0); bool co=tor.w>-.5; int ch=kk>>19; vec3 v=P;
	if(ch>0){
		v+=d2.xyz*cara.w;
		if(ch==1) v+=d1.xyz*cara.x; else if(ch==2) v+=d1.xyz*min(cara.y,1.0)*(1.0-.25*cara.w)+vec3(0.0,d1.w*max(-cara.z,0.0),0.0); else if(ch==3) v+=d1.xyz*max(cara.z,0.0)+vec3(0.0,d1.w*max(-cara.z,0.0),0.0); else if(ch==4) v+=vec3(d1.xy*mir,0.0);
	}
	vec4 a=bb(s,t,w),b=bb(s+1,t+1,w),c=bb(s+2,t+2,w); vec3 ca=vec3(0.0),cu=ca;
	if(co){ ca=ba(r).xyz; cu=ba(r+1).xyz; }
	if(co&&sup.w>.004){
		float k=wt*sup.w; vec3 cs=hu(r,sup).xyz,ds=ca-cs; cu=mix(cu,hu(r+1,sup).xyz+ds,sup.w);
		if(k>.004){ vec4 x=hb(s,t,w),y=hb(s+1,t+1,w),z=hb(s+2,t+2,w); x.w+=ds.x; y.w+=ds.y; z.w+=ds.z; a=mix(a,x,k); b=mix(b,y,k); c=mix(c,z,k); }
	}
	P=vec3(dot(a.xyz,v)+a.w,dot(b.xyz,v)+b.w,dot(c.xyz,v)+c.w); N=normalize(vec3(dot(a.xyz,N),dot(b.xyz,N),dot(c.xyz,N))+vec3(0.0,1e-5,0.0));
	if(co){
		if(wh>.01&&abs(tor.y)>.002){ float q=tor.y*wh,sn=sin(q),cs=cos(q); mat3 R=mat3(vec3(cs,0.0,-sn),vec3(0.0,1.0,0.0),vec3(sn,0.0,cs)); P=cu+R*(P-cu); N=R*N; }
		if(abs(tor.z)>.002){ float q=tor.z*wt,sn=sin(q),cs=cos(q); mat3 R=mat3(vec3(1.0,0.0,0.0),vec3(0.0,cs,sn),vec3(0.0,-sn,cs)); P=ca+R*(P-ca); N=R*N; }
		if(abs(tor.x)>.002){ float q=tor.x*wt,sn=sin(q),cs=cos(q); mat3 R=mat3(vec3(cs,0.0,-sn),vec3(0.0,1.0,0.0),vec3(sn,0.0,cs)); P=ca+R*(P-ca); N=R*N; }
	}
	if(k0.z>.01){ float f=k0.z*k0.z,T=m_var.x; P+=(vai.xyz+vec3(sin(T*2.3+P.y*.35+P.x*.2),.25*sin(T*3.1+P.x*.4),cos(T*1.9+P.y*.3))*(.10+.45*m_var.z))*f; }
}
