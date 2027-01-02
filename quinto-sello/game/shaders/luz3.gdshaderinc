// Luz comun de la version 3: sol calido, sombra azul violeta y un mapa de lucecitas visto desde arriba
global uniform sampler2D m_luz:filter_linear,repeat_disable;
global uniform vec4 m_luzr; // origen xz y 1/tamano
global uniform vec4 m_hoyo; // protagonista (xyz) y radio del hueco que lo deja ver
global uniform vec4 m_ojo; // direccion del protagonista a la camara
global uniform vec4 m_amb; // color de la sombra, w: noche 0..1
global uniform vec4 m_var; // x tiempo, y mojado, z viento, w niebla
global uniform vec4 m_sala; // sala en la que estamos (x z ancho fondo), ancho<0: a cielo abierto
global uniform vec4 m_cort; // z: 1 en la calle, donde las casas se ven siempre enteras
global uniform float m_otra; // 1 en la otra Melilla
global uniform sampler2D m_cie:filter_linear,repeat_disable; // cuanto cielo ve cada rincon: a ras de suelo, en el tejado y alto de alrededor (tools/cielo7.py)
global uniform vec4 m_cier; // origen xz, 1/tamano, 1 si hay
global uniform vec4 m_sol; // sol que llega al suelo (lineal) y w: fuerza
vec3 lin(vec3 c){ return c*(c*(c*.305306011+.682171111)+.012522878); }
vec3 sal(vec3 c){ c=max(c,vec3(0.0)); return mix(1.055*pow(c,vec3(.41666))-.055,c*12.92,vec3(lessThan(c,vec3(.0031308)))); } // el motor espera los colores ya codificados
vec3 lucecitas(vec3 w,vec3 n){ vec3 c=texture(m_luz,(w.xz+n.xz*.8-m_luzr.xy)*m_luzr.zw).rgb; float h=clamp(1.25-w.y*.20,.12,1.0)*(.55+.45*max(n.y,0.0)+.25*(1.0-abs(n.y))); return c*c*2.6*h; }
float cielo(vec3 w,vec3 n){ if(m_cier.w<.5) return 1.0; vec2 u=clamp((w.xz+n.xz*.9-m_cier.xy)*m_cier.z,.004,.996); float s=texture(m_cie,vec2(u.x,u.y/3.0)).r,H=max(1.0,texture(m_cie,vec2(u.x,(u.y+2.0)/3.0)).r*31.9); s=mix(s,1.0,smoothstep(0.0,H,w.y)); if(n.y>.5&&w.y>1.5) s=max(s,texture(m_cie,vec2(u.x,(u.y+1.0)/3.0)).r); return s; }
// luz de sombra: el cielo que se ve, azul, y el rebote calido del suelo soleado en las paredes
vec3 sombra(vec3 w,vec3 n){ float s=cielo(w,n); float d=s*s*(.35+.65*s); return m_amb.rgb*(.74+.26*n.y)*mix(.50,1.07,d)+m_sol.rgb*(.5-.5*n.y)*.26*exp(-w.y*.13)*s; }
float bay(vec2 p){ vec2 q=floor(mod(p,4.0)); float a=mod(q.x+q.y*2.0,4.0); return fract(dot(floor(mod(p,2.0)),vec2(.5,.75))+dot(floor(mod(p*.5,2.0)),vec2(.125,.1875))); }
bool tapa(vec3 w,vec2 f){ if(w.y<.5) return false; vec3 d=w-m_hoyo.xyz; float t=dot(d,m_ojo.xyz); if(t<.7) return false; float r=length(d-m_ojo.xyz*t); return smoothstep(m_hoyo.w,m_hoyo.w*.74,r)*smoothstep(.7,1.3,t)>bay(f)+.03; }
vec3 otra_(vec3 c){ return c*vec3(.60,.52,.72)+vec3(.05,.035,.20); } // los colores de la otra Melilla
float solo_otra(float y,float an){ return m_otra>.5&&mod(an,2.0)>.5?min(y,-.3):y; } // casas que en la otra Melilla no estan
float fuera(vec3 w){ if(m_sala.z<0.0) return 1.0; vec2 a=max(m_sala.xy-w.xz,w.xz-m_sala.xy-m_sala.zw); return 1.0-clamp(max(a.x,a.y)*1.6,0.0,1.0); }
float az(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
float rui(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(az(i),az(i+vec2(1,0)),f.x),mix(az(i+vec2(0,1)),az(i+vec2(1,1)),f.x),f.y); }
