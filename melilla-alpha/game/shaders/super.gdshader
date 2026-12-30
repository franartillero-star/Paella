shader_type canvas_item;
// fondo de los supers: rayos que giran, tramado y color de cada luchador
uniform vec4 a:source_color=vec4(.1,.0,.2,1.);uniform vec4 b:source_color=vec4(.9,.2,.3,1.);uniform vec2 c=vec2(320.,180.);uniform float t=0.;uniform int tipo=0;
varying vec2 p;
void vertex(){p=VERTEX;}
float bay(vec2 q){ivec2 i=ivec2(q)&ivec2(3);int m[16]={0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};return float(m[i.y*4+i.x])/16.-.47;}
void fragment(){
	vec2 q=floor(p)-c;float d=length(q);float an=atan(q.y,q.x);float v;
	if(tipo==0)v=.5+.5*sin(an*14.+t*3.)-d*.0012;
	else if(tipo==1)v=.5+.5*sin(d*.09-t*9.+sin(an*5.)*1.4);
	else if(tipo==2){vec2 g=fract((q+vec2(t*26.,t*13.))/58.)-.5;float m1=max(abs(g.x),abs(g.y));float m2=(abs(g.x)+abs(g.y))*.7071;float z=min(m1,m2);v=(z<.2?.95:(z<.27?.15:(max(m1,m2)<.42?.6:.28)))+.12*sin(d*.05-t*8.);}
	else v=fract(an*3.+d*.01-t*.8);
	v=floor((v+bay(floor(p))*.22)*4.)/4.;
	COLOR=vec4(mix(a.rgb,b.rgb,clamp(v,0.,1.)),COLOR.a);
}
