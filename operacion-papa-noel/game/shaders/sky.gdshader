shader_type sky;
uniform vec3 top:source_color;uniform vec3 hor:source_color;uniform vec3 gnd:source_color;uniform vec3 moon:source_color;uniform vec3 mdir;uniform float clouds=.5;uniform float stars=1.;uniform float aurora=0.;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(p);p=p*2.03+17.;a*=.5;}return s;}
void sky(){
	vec3 d=EYEDIR;float y=max(d.y,0.);vec3 c=mix(hor,top,pow(y,.45));if(d.y<0.)c=mix(hor,gnd,(1.-smoothstep(-.2,0.,d.y)));
	vec2 p=d.xz/(y+.12);float cl=smoothstep(.62-.35*clouds,.95-.2*clouds,fb(p*1.3))*smoothstep(.0,.15,d.y);
	vec2 g=floor(d.xz/(y+.35)*90.);float st=step(.9965,h(g))*h(g+3.)*smoothstep(.08,.3,d.y)*stars;c+=vec3(st)*(1.-cl);
	float m=dot(d,normalize(mdir));c+=moon*(smoothstep(.9993,.9996,m)*3.+pow(max(m,0.),220.)*.5+pow(max(m,0.),14.)*.12)*(1.-cl*.75);
	c+=aurora*vec3(.1,.9,.45)*pow(max(0.,sin(p.x*.8+fb(p*.7)*5.)),4.)*smoothstep(.1,.4,d.y)*(.35+.4*fb(p*vec2(6.,.3)));
	c=mix(c,mix(hor*1.25,moon*.25+hor,.4),cl*.7);COLOR=c;}
