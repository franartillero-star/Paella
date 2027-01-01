// Luz comun de la version 3: sol calido, sombra azul violeta y un mapa de lucecitas visto desde arriba
global uniform sampler2D m_luz:filter_linear,repeat_disable;
global uniform vec4 m_luzr; // origen xz y 1/tamano
global uniform vec4 m_hoyo; // protagonista (xyz) y radio del hueco que lo deja ver
global uniform vec4 m_ojo; // direccion del protagonista a la camara
global uniform vec4 m_amb; // color de la sombra, w: noche 0..1
global uniform vec4 m_var; // x tiempo, y mojado, z viento, w niebla
global uniform vec4 m_sala; // sala en la que estamos (x z ancho fondo), ancho<0: a cielo abierto
global uniform vec4 m_cort; // punto de mira (xz), cuanto se agachan las casas y pendiente de la camara
global uniform float m_otra; // 1 en la otra Melilla
vec3 lin(vec3 c){ return c*(c*(c*.305306011+.682171111)+.012522878); }
vec3 sal(vec3 c){ c=max(c,vec3(0.0)); return mix(1.055*pow(c,vec3(.41666))-.055,c*12.92,vec3(lessThan(c,vec3(.0031308)))); } // el motor espera los colores ya codificados
vec3 lucecitas(vec3 w,vec3 n){ vec3 c=texture(m_luz,(w.xz+n.xz*.8-m_luzr.xy)*m_luzr.zw).rgb; float h=clamp(1.25-w.y*.20,.12,1.0)*(.55+.45*max(n.y,0.0)+.25*(1.0-abs(n.y))); return c*c*2.6*h; }
float bay(vec2 p){ vec2 q=floor(mod(p,4.0)); float a=mod(q.x+q.y*2.0,4.0); return fract(dot(floor(mod(p,2.0)),vec2(.5,.75))+dot(floor(mod(p*.5,2.0)),vec2(.125,.1875))); }
bool tapa(vec3 w,vec2 f){ if(w.y<.5) return false; vec3 d=w-m_hoyo.xyz; float t=dot(d,m_ojo.xyz); if(t<.7) return false; float r=length(d-m_ojo.xyz*t); return smoothstep(m_hoyo.w,m_hoyo.w*.74,r)*smoothstep(.7,1.3,t)>bay(f)+.03; }
// las casas que quedan entre la camara y el protagonista se agachan: an=solar (centro, medio largo), b=medio ancho; m_cort = punto de mira, cuanto (0..1) y pendiente de la camara
vec3 otra_(vec3 c){ return c*vec3(.60,.52,.72)+vec3(.05,.035,.20); } // los colores de la otra Melilla
float agacha(inout vec3 p,vec4 an,float b2){
	float b=floor(b2*.5)/16.0; if(m_otra>.5&&mod(b2,2.0)>.5){ p.y=min(p.y,-.3); return 0.0; }
	if(b<=0.0||m_cort.z<=0.0) return 0.0;
	vec2 u=normalize(m_ojo.xz); float la=max(length(an.zw),.01); vec2 e=an.zw/la; vec2 f=vec2(-e.y,e.x); vec2 q=m_cort.xy-an.xy; float ue=dot(u,e),uf=dot(u,f);
	float de=-sign(ue)*dot(q,e)-la,df=-sign(uf)*dot(q,f)-b; float ke=smoothstep(-2.2,.2,de)*smoothstep(.16,.42,abs(ue)),kf=smoothstep(-2.2,.2,df)*smoothstep(.16,.42,abs(uf));
	float te=mix(24.0,0.42+.80*max(de,0.0)/max(abs(ue),.16)*m_cort.w,ke),tf=mix(24.0,0.42+.80*max(df,0.0)/max(abs(uf),.16)*m_cort.w,kf); float h=mix(24.0,min(te,tf),m_cort.z);
	float k=smoothstep(.0,2.5,p.y-h); if(p.y>h) p.y=h+(p.y-h)*.012; return k;
}
float fuera(vec3 w){ if(m_sala.z<0.0) return 1.0; vec2 a=max(m_sala.xy-w.xz,w.xz-m_sala.xy-m_sala.zw); return 1.0-clamp(max(a.x,a.y)*1.6,0.0,1.0); }
float az(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
float rui(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(az(i),az(i+vec2(1,0)),f.x),mix(az(i+vec2(0,1)),az(i+vec2(1,1)),f.x),f.y); }
