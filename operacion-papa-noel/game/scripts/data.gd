class_name Data
static func C(r:float,g:float,b:float,a:=1.)->Color: return Color(r,g,b,a)
static func ph(i:int)->Dictionary: return PH[i-1]
static var PH:=[
{id="f1",n="Plaza de España",sub="El secuestro",top=C(.012,.03,.10),hor=C(.10,.13,.26),gnd=C(.02,.03,.05),moon=C(.7,.8,1),sun=C(.62,.74,1),sun_e=.55,sun_dir=Vector3(.45,-.8,-.5),amb=C(.32,.38,.58),amb_e=.55,fog=C(.09,.12,.22),snow=.38,wet=.55,snowfall=900,gain=1.15,bulb=3.2},
{id="f2",n="Avenida Juan Carlos I",sub="La primera pandilla",top=C(.01,.015,.06),hor=C(.16,.10,.16),gnd=C(.02,.02,.03),moon=C(.9,.85,.7),sun=C(1,.80,.58),sun_e=.5,sun_dir=Vector3(-.4,-.85,-.45),amb=C(.48,.40,.44),amb_e=.5,fog=C(.17,.11,.13),snow=.16,wet=.9,snowfall=350,gain=1.1,bulb=3.3},
{id="f3",n="Parque Hernández",sub="La emboscada",top=C(.01,.04,.08),hor=C(.05,.16,.17),gnd=C(.02,.04,.03),moon=C(.7,1,.95),sun=C(.55,.85,.95),sun_e=.55,sun_dir=Vector3(.3,-.8,-.6),amb=C(.26,.44,.46),amb_e=.55,fog=C(.05,.13,.13),fog0=8.,fog1=95.,snow=.22,wet=.35,snowfall=450,gain=1.25,bulb=3.2,haze=.45},
{id="f4",n="Calles comerciales",sub="Escaparates y mamporros",top=C(.02,.01,.06),hor=C(.18,.07,.22),gnd=C(.02,.02,.03),moon=C(1,.7,.9),sun=C(1,.62,.82),sun_e=.42,sun_dir=Vector3(.5,-.85,-.35),amb=C(.48,.34,.56),amb_e=.55,fog=C(.17,.08,.20),snow=.08,wet=1.,snowfall=0,gain=1.05,bulb=3.4},
{id="f5",n="Melilla La Vieja",sub="Asalto a la fortaleza",top=C(.012,.025,.09),hor=C(.10,.12,.22),gnd=C(.03,.03,.03),moon=C(.8,.88,1),sun=C(.58,.70,1),sun_e=.75,sun_dir=Vector3(-.5,-.75,-.45),amb=C(.32,.36,.52),amb_e=.55,fog=C(.09,.11,.19),snow=.30,wet=.2,snowfall=250,gain=1.35,bulb=3.2,stars=2.,clouds=.3},
{id="f6",n="El Puerto",sub="Contenedores y barcos",top=C(.01,.03,.045),hor=C(.10,.17,.17),gnd=C(.01,.03,.04),moon=C(.8,1,.95),sun=C(.60,.95,.90),sun_e=.5,sun_dir=Vector3(.5,-.8,-.4),amb=C(.30,.44,.44),amb_e=.55,fog=C(.11,.19,.18),fog0=8.,fog1=100.,fogd=.9,snow=.05,wet=1.,snowfall=0,gain=1.8,fillk=1.1,bulb=3.2,haze=.55,seaglow=C(.12,.22,.22)},
{id="f7",n="Paseo Marítimo",sub="Amanecer a golpes",top=C(.16,.24,.48),hor=C(1.,.52,.32),gnd=C(.3,.22,.2),moon=C(1,.75,.5),sun=C(1,.66,.42),sun_e=1.5,sun_dir=Vector3(-.35,-.42,.8),amb=C(.62,.52,.60),amb_e=.8,fog=C(.80,.46,.36),fog0=30.,fog1=260.,fogd=.6,snow=.12,wet=.3,snowfall=0,gain=1.,bulb=2.6,stars=.15,clouds=.7,seaglow=C(.75,.42,.28)},
{id="f8",n="Barrio residencial",sub="Persecución bajo la ventisca",top=C(.20,.25,.33),hor=C(.42,.46,.53),gnd=C(.3,.32,.36),moon=C(.4,.45,.5),sun=C(.80,.86,1),sun_e=.65,sun_dir=Vector3(.4,-.85,-.4),amb=C(.56,.62,.74),amb_e=.85,fog=C(.40,.45,.53),fog0=6.,fog1=85.,fogd=.95,snow=.72,wet=.2,snowfall=2400,wind=1.6,gain=1.,bulb=2.8,stars=0.,clouds=1.},
{id="f9",n="Fortaleza de Krampus",sub="Los lugartenientes",top=C(.05,.006,.012),hor=C(.42,.07,.04),gnd=C(.05,.01,.01),moon=C(1,.25,.12),sun=C(1,.36,.24),sun_e=.75,sun_dir=Vector3(-.6,-.6,.5),amb=C(.50,.26,.34),amb_e=.55,fog=C(.22,.04,.035),fog0=12.,fog1=130.,snow=.20,wet=.45,snowfall=700,flake=C(1,.55,.3,.9),gain=1.7,fillk=1.,bulb=3.2,clouds=.8,sat=1.08},
{id="f10",n="Castillo de Krampus",sub="El rescate de Papá Noel",top=C(.01,.02,.03),hor=C(.04,.10,.09),gnd=C(.03,.01,.01),moon=C(.4,1,.7),sun=C(.75,.80,1),sun_e=.5,sun_dir=Vector3(.35,-.85,-.4),amb=C(.40,.36,.46),amb_e=.55,fog=C(.06,.07,.07),fog0=14.,fog1=120.,snow=.0,wet=.8,snowfall=300,gain=1.5,bulb=3.4,clouds=.6,aurora=1.},
]

# ---- golpes: c clip, h ventana de impacto (s), d dano, k tipo (l ligero, m medio, k derribo, u lanzamiento), r alcance, e cancelacion, v velocidad, f empuje
static var MV:={
"jab":{c="jab",h=[.09,.18],d=6.,k="l",r=1.25,e=.24,v=1.15,f=1.2,s="hit1"},
"cross":{c="cross",h=[.10,.20],d=7.,k="l",r=1.35,e=.27,v=1.1,f=1.6,s="hit1"},
"hook":{c="hook",h=[.11,.22],d=8.,k="m",r=1.25,e=.30,v=1.1,f=2.2,s="hit2"},
"body":{c="body",h=[.12,.22],d=8.,k="m",r=1.2,e=.30,v=1.1,f=1.6,s="hit2"},
"upper":{c="upper",h=[.16,.30],d=12.,k="u",r=1.3,e=.42,v=1.,f=2.,s="hit3"},
"kick":{c="kick",h=[.18,.32],d=10.,k="m",r=1.65,e=.44,v=1.05,f=3.2,s="hit2"},
"round":{c="round",h=[.22,.36],d=13.,k="k",r=1.6,e=.52,v=1.05,f=5.,s="hit3"},
"side":{c="side",h=[.24,.38],d=12.,k="k",r=1.7,e=.52,v=1.05,f=6.,s="hit3"},
"spin":{c="spin",h=[.36,.62],d=16.,k="k",r=1.75,e=.85,v=1.1,f=6.,s="hit3",arc=200.},
"smash":{c="smash",h=[.46,.60],d=17.,k="k",r=1.6,e=.75,v=1.15,f=5.,s="hit3",quake=.25},
"bash":{c="bash",h=[.28,.44],d=12.,k="m",r=1.5,e=.60,v=1.1,f=3.,s="hit2"},
"claw":{c="claw",h=[.16,.40],d=11.,k="m",r=1.7,e=.62,v=1.1,f=3.,s="slash"},
"lariat":{c="lariat",h=[.12,.95],d=9.,k="k",r=1.6,e=1.05,v=1.1,f=5.,s="hit3",arc=360.,multi=.3,adv=2.6},
"wheel":{c="wheel",h=[.30,.80],d=11.,k="m",r=1.5,e=.95,v=1.25,f=3.5,s="hit2",adv=1.5},
"jumpkick":{c="jumpkick",h=[.05,.60],d=11.,k="k",r=1.5,e=.4,v=.85,f=5.,s="hit3"},
"swing":{c="swing",h=[.13,.34],d=13.,k="m",r=1.85,e=.44,v=1.05,f=3.4,s="wood",arc=130.},
"swing2":{c="swing2",h=[.20,.46],d=14.,k="m",r=1.85,e=.52,v=1.1,f=3.6,s="wood",arc=130.},
"wsmash":{c="smash",h=[.44,.60],d=22.,k="k",r=1.95,e=.75,v=1.2,f=6.,s="wood",quake=.15},
"knee":{c="body",h=[.10,.22],d=9.,k="h",r=1.2,e=.28,v=1.2,f=0.,s="hit2"}}
# ---- los cinco amigos
static var HERO:=["veterano","rockero","profe","tanque","rubio"]
static var CH:={
"veterano":{n="El Veterano",t="Equilibrio y carisma",hp=125.,spd=4.7,pw=1.05,df=1.,asp=1.,combo=["jab","cross","body","upper"],strong="round",dash="side",win="win_happy",
 sp="rugido",sn="Villancico Atronador",sd="Canta tan fuerte que la onda expansiva derriba a todos a su alrededor y anima al equipo.",col=Color(1,.72,.25),st=[4,3,4,3],line="¡A Papá Noel no me lo toca nadie!"},
"rockero":{n="El Rockero",t="Ritmo y combos",hp=108.,spd=5.2,pw=.95,df=.95,asp=1.16,combo=["jab","cross","hook","side"],strong="spin",dash="kick",win="win_horns",
 sp="riff",sn="Riff Infernal",sd="Un acorde con los cuernos en alto que descarga rayos sobre cada enemigo cercano.",col=Color(.65,.35,1),st=[3,4,3,5],line="¡Esto se arregla con heavy metal!"},
"profe":{n="El Profe",t="Alcance y estrategia",hp=112.,spd=4.9,pw=1.,df=.95,asp=1.05,combo=["jab","kick","hook","round"],strong="side",dash="kick",win="win_maca",
 sp="bolas",sn="Lluvia de Bolas",sd="Lanza cinco bolas de Navidad explosivas que buscan a los enemigos.",col=Color(.25,.7,1),st=[3,3,3,4],line="Según mis cálculos… vais a cobrar todos."},
"tanque":{n="El Tanque",t="Fuerza bruta",hp=155.,spd=4.1,pw=1.32,df=1.3,asp=.9,combo=["cross","hook","bash"],strong="smash",dash="bash",win="win_flex",
 sp="terremoto",sn="Terremoto de Reyes",sd="Golpea el suelo y provoca un seísmo que lanza por los aires a quien pille.",col=Color(1,.28,.18),st=[5,2,5,2],line="…"},
"rubio":{n="El Rubio",t="Acrobacias y velocidad",hp=100.,spd=5.6,pw=.96,df=.9,asp=1.12,combo=["jab","cross","kick","spin"],strong="upper",dash="side",win="win_chicken",
 sp="tornado",sn="Tornado de Levante",sd="Gira como el viento de levante arrastrando y golpeando todo a su paso.",col=Color(.3,1,.55),st=[3,5,2,4],line="¡Venga, que se enfría el chocolate!"}}
# ---- quince enemigos: ai melee|fast|heavy|obj|range|team
static var EN:={
"chandal":{n="El Chándal",hp=46.,spd=3.6,pw=.75,df=1.,asp=.95,ai="melee",at=["jab","cross","hook"],pts=100,say="¿Qué miras, primo?"},
"gorrilla":{n="El Gorrilla",hp=42.,spd=3.9,pw=.7,df=1.,asp=1.,ai="team",at=["jab","kick"],pts=110,say="¡Aquí se paga por aparcar!"},
"plumas":{n="El Plumas",hp=60.,spd=3.3,pw=.8,df=1.2,asp=.9,ai="melee",at=["cross","hook","kick"],armor=.25,pts=120,say="¡Este plumas vale más que tú!"},
"especiero":{n="El Especiero",hp=48.,spd=3.4,pw=.75,df=1.,asp=1.,ai="range",at=["body","jab"],pj="especias",pts=140,say="¡Pica, pica, pica!"},
"babuchas":{n="El Babuchas",hp=44.,spd=4.6,pw=.7,df=1.,asp=1.1,ai="fast",at=["kick","side"],pj="babucha",pts=130,say="¡Que te doy con la babucha!"},
"cresta":{n="El Cresta",hp=58.,spd=4.1,pw=.85,df=1.,asp=1.1,ai="melee",at=["jab","upper","spin"],pts=150,say="¡Punk navideño no ha muerto!"},
"pingo":{n="El Pingo",hp=40.,spd=5.2,pw=.65,df=.9,asp=1.15,ai="fast",at=["jab","jumpkick","wheel"],pts=130,say="¡Cógeme si puedes!"},
"mole":{n="La Mole",hp=135.,spd=2.5,pw=1.25,df=1.4,asp=.8,ai="heavy",at=["bash","smash","lariat"],armor=.7,pts=300,say="Yo… aplastar… polvorón."},
"patines":{n="El Patines",hp=44.,spd=5.8,pw=.7,df=.9,asp=1.,ai="fast",at=["side","kick"],charge=true,pts=160,say="¡Paso, que no freno!"},
"karateka":{n="El Karateka",hp=70.,spd=4.3,pw=.95,df=1.1,asp=1.15,ai="melee",at=["kick","round","spin","side"],dodge=.35,pts=200,say="¡Cinturón de espumillón!"},
"reno_ninja":{n="El Reno Ninja",hp=62.,spd=5.4,pw=.85,df=1.,asp=1.2,ai="fast",at=["jumpkick","spin","cross"],dodge=.5,pj="estrella",pts=220,say="…"},
"currante":{n="El Currante",hp=78.,spd=3.2,pw=1.05,df=1.15,asp=.9,ai="obj",at=["swing","swing2","wsmash"],wp="llave",pts=180,say="¡A las seis acabo contigo!"},
"trapera":{n="La Trapera",hp=56.,spd=4.4,pw=.8,df=1.,asp=1.1,ai="team",at=["kick","hook","round"],buff=true,pts=190,say="Skrrt, feliz Navidad."},
"portero":{n="El Portero",hp=125.,spd=3.0,pw=1.2,df=1.35,asp=.85,ai="heavy",at=["cross","bash","grabthrow"],armor=.6,pts=320,say="Con esas zapatillas no entras."},
"petardos":{n="El Petardos",hp=46.,spd=3.9,pw=.7,df=.9,asp=1.,ai="range",at=["jab","kick"],pj="petardo",pts=170,say="¡Fuego en el cuerpo!"}}
static var BOSS:={
"turronero":{n="EL TURRONERO",sub="Maestro del turrón duro",hp=620.,spd=2.9,pw=1.2,df=1.2,asp=.9,ai="boss",at=["bash","smash","cross"],armor=.8,ph=2,pts=2000,moves=[["martillo","tabletas"],["martillo","tabletas","carga","refuerzos"]],say="¡Os voy a dejar más duros que el de Alicante!",end="Mi… receta… secreta…"},
"escarcha":{n="REINA ESCARCHA",sub="La que congela las cabalgatas",hp=640.,spd=4.2,pw=1.05,df=1.,asp=1.05,ai="boss",at=["kick","round","spin"],armor=.6,ph=2,pts=2500,moves=[["carambanos","espinas"],["carambanos","espinas","ventisca","teleport"]],say="Vuestra Navidad se acaba… bajo cero.",end="Me… derrito…"},
"percebe":{n="CAPITÁN PERCEBE",sub="Terror del Cargadero",hp=720.,spd=3.2,pw=1.2,df=1.2,asp=.95,ai="boss",at=["swing","claw","bash"],armor=.75,ph=2,pts=3000,moves=[["gancho","canon"],["gancho","canon","remolino","refuerzos"]],say="¡Al abordaje, marineros de agua dulce!",end="Que me traigan… una de percebes…"},
"carbonilla":{n="CARBONILLA",sub="El que reparte carbón",hp=600.,spd=5.4,pw=1.05,df=1.,asp=1.2,ai="boss",at=["jab","kick","spin"],armor=.45,ph=2,pts=3500,moves=[["carbones","humo"],["carbones","humo","meteoro","refuerzos"]],say="Este año… ¡carbón para todos!",end="¿Ni un… regalito…?"},
"rodolfo":{n="RODOLFO EL RENEGADO",sub="La nariz más roja del infierno",hp=860.,spd=4.0,pw=1.3,df=1.25,asp=1.,ai="boss",at=["cross","bash","round"],armor=.85,ph=3,pts=4500,moves=[["carga","pisoton"],["carga","pisoton","rayo"],["carga","rayo","meteoro","pisoton"]],say="Veinte años tirando del trineo. ¡Se acabó!",end="Solo quería… una zanahoria…"},
"krampus":{n="KRAMPUS",sub="Señor de la Navidad Oscura",hp=1350.,spd=3.7,pw=1.45,df=1.25,asp=1.,ai="boss",at=["claw","claw","smash","round"],armor=.9,ph=3,pts=10000,moves=[["cadenas","espinas"],["cadenas","meteoro","teleport","refuerzos"],["cadenas","meteoro","ventisca","carga","pisoton"]],say="¿Venís a por el viejo? ¡Os meteré a todos en mi saco!",end="La Navidad… siempre… vuelve…"}}
# ---- armas y objetos
static var WP:={"baston":{n="Bastón de caramelo",d=1.25,u=9},"barra":{n="Barra de pan",d=1.,u=5},"llave":{n="Llave inglesa",d=1.45,u=8},"abeto":{n="Abeto a cuestas",d=1.7,u=5},"sarten":{n="Paellera",d=1.5,u=9}}
static var IT:={"polvoron":{n="Polvorón",hp=20.},"churros":{n="Chocolate con churros",hp=40.},"roscon":{n="Roscón",hp=60.,en=30.},"paella":{n="¡PAELLA!",hp=999.,en=100.},"estrella":{n="Estrella de Navidad",en=60.}}
# ---- fases: arenas [x, oleadas]
static var ST:=[
[[26,[["chandal","chandal"],["gorrilla","chandal"]]],[62,[["chandal","gorrilla","gorrilla"],["plumas","chandal"]]],[98,[["pingo","chandal","gorrilla"],["plumas","pingo","chandal"]]],[130,[["chandal","gorrilla","plumas","pingo"]],"elite:plumas"]],
[[24,[["gorrilla","trapera","chandal"],["trapera","plumas"]]],[60,[["cresta","chandal","gorrilla"],["cresta","trapera","plumas"]]],[96,[["pingo","pingo","cresta"],["especiero","chandal","plumas"]]],[130,[["trapera","cresta","gorrilla","chandal"]],"elite:cresta"]],
[[24,[["pingo","pingo","babuchas"],["babuchas","especiero"]]],[58,[["especiero","especiero","cresta"],["babuchas","babuchas","pingo","trapera"]]],[94,[["mole","pingo"],["especiero","babuchas","cresta"]]],[128,[["pingo","babuchas"]],"boss:turronero"]],
[[22,[["patines","chandal","trapera"],["patines","patines","gorrilla"]]],[54,[["portero","trapera"],["cresta","patines","especiero"]]],[88,[["petardos","petardos","plumas"],["portero","patines","petardos"]]],[118,[["patines","petardos","cresta","trapera"]],"elite:portero"]],
[[34,[["babuchas","especiero","karateka"],["karateka","babuchas","especiero"]]],[62,[["mole","especiero"],["karateka","karateka","babuchas","petardos"]]],[88,[["petardos","petardos","mole"],["karateka","portero","especiero"]]],[127,[["babuchas","karateka"]],"boss:escarcha"]],
[[22,[["currante","currante"],["currante","petardos","patines"]]],[58,[["mole","currante","petardos"],["currante","reno_ninja","reno_ninja"]]],[94,[["portero","currante","petardos"],["mole","reno_ninja","currante"]]],[130,[["currante","currante"]],"boss:percebe"]],
[[24,[["patines","patines","pingo"],["reno_ninja","trapera","patines"]]],[58,[["karateka","karateka","petardos"],["mole","trapera","patines"]]],[92,[["reno_ninja","reno_ninja","especiero"],["portero","karateka","trapera","petardos"]]],[126,[["patines","trapera"]],"elite:karateka+reno_ninja"]],
[[24,[["currante","cresta","petardos"],["patines","patines","currante"]]],[60,[["mole","reno_ninja","petardos"],["karateka","currante","trapera","cresta"]]],[96,[["portero","portero"],["reno_ninja","patines","petardos","karateka"]]],[130,[["petardos","petardos"]],"boss:carbonilla"]],
[[24,[["reno_ninja","karateka","petardos"],["mole","currante","especiero"]]],[72,[["portero","mole"],["reno_ninja","reno_ninja","karateka","trapera"]]],[92,[["mole","petardos","petardos"],["portero","karateka","currante","reno_ninja"]]],[130,[["karateka","reno_ninja"]],"boss:rodolfo"]],
[[20,[["reno_ninja","karateka","currante","petardos"],["mole","portero","trapera"]]],[52,[["mole","mole","petardos"],["reno_ninja","reno_ninja","karateka","portero"]]],[72,[],"boss:krampus"]]]
static var DIA:=[ # dialogo de entrada de cada fase [quien, texto]
[["veterano","¡Se han llevado a Papá Noel delante de nuestras narices!"],["profe","Las huellas de pezuña cruzan la plaza. Es Krampus."],["tanque","A correr."]],
[["rockero","La Avenida entera llena de duendes macarras…"],["rubio","Mejor. Así entro en calor."]],
[["profe","Demasiado silencio en el Parque Hernández."],["veterano","¡Es una emboscada!"]],
[["rubio","¿Aprovechamos para las compras de última hora?"],["tanque","Primero, tortas."]],
[["veterano","Melilla La Vieja. Cinco siglos resistiendo asedios."],["rockero","Pues hoy asediamos nosotros."]],
[["profe","El trineo salió en un contenedor. ¡Registrad el puerto!"],["tanque","Yo los abro."]],
[["rubio","Amanece en el Paseo Marítimo. Qué bonito."],["veterano","Y qué cantidad de matones."]],
[["rockero","¡Los lugartenientes huyen por el barrio!"],["rubio","¡A por ellos, que nieva!"]],
[["profe","Eso antes no estaba ahí. Es la fortaleza de Krampus."],["tanque","Pues ya tiene los días contados."]],
[["veterano","Aguanta, viejo amigo. Ya estamos aquí."],["rockero","Un último bis, chavales. ¡A tope!"]]]
