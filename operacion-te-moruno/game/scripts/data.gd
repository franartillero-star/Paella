class_name Data
## Datos del juego: fases, golpes, personajes, oleadas y textos.
const W:=7680.;const Y0:=690.;const Y1:=1030.;const M:=160.
static var PH:=[
{n="Plaza de España",sub="La quedada",tint=Color(1,.97,.93),sh=Vector2(.75,.30),amb="calle",mus="f1"},
{n="Avenida Juan Carlos I",sub="De compras y de tortas",tint=Color(1,.94,.88),sh=Vector2(.8,.30),amb="calle",mus="f2"},
{n="Parque Hernández",sub="Prohibido pisar (al prójimo)",tint=Color(1,.88,.84),sh=Vector2(.8,.32),amb="parque",mus="f3"},
{n="Calles comerciales",sub="Rebajas de dientes",tint=Color(.84,.76,1),sh=Vector2(.2,.22),amb="noche",mus="f4"},
{n="Melilla La Vieja",sub="Cinco siglos de asedio y un guía",tint=Color(.88,.86,1),sh=Vector2(-.5,.26),amb="viento",mus="f5"},
{n="El Puerto",sub="Pescado fresco y manos calientes",tint=Color(.82,.98,.98),sh=Vector2(.2,.22),amb="puerto",mus="f6"},
{n="Paseo Marítimo",sub="Amanece, que no es poco",tint=Color(1,.90,.90),sh=Vector2(.9,.34),amb="mar",mus="f7"},
{n="Barrio residencial",sub="Aquí se debe alquiler",tint=Color(1,.99,.96),sh=Vector2(.6,.24),amb="barrio",mus="f8"},
{n="El territorio de Hassan",sub="Derecho de admisión",tint=Color(.88,.76,.92),sh=Vector2(.15,.22),amb="noche",mus="f9"},
{n="La Tetería",sub="Por fin… casi",tint=Color(1,.86,.80),sh=Vector2(.1,.20),amb="teteria",mus="f10"}]
# ---- golpes: a animacion, h ventana de impacto (s de clip), d dano, k tipo (l leve, m medio, k derriba, u lanza al aire, h sujeto), r alcance (m), e cancelable desde, v velocidad, f empuje, adv avance
static var MV:={
"jab":{a="jab",h=[.09,.20],d=6.,k="l",r=.86,e=.22,v=1.25,f=60.,s="hit1"},
"cross":{a="cross",h=[.10,.21],d=7.,k="l",r=.90,e=.25,v=1.2,f=80.,s="hit1",adv=40.},
"hook":{a="hook",h=[.11,.24],d=8.,k="m",r=.86,e=.29,v=1.2,f=130.,s="hit2",adv=40.},
"body":{a="body",h=[.12,.24],d=8.,k="m",r=.82,e=.29,v=1.2,f=90.,s="hit2",adv=30.},
"upper":{a="upper",h=[.16,.32],d=12.,k="u",r=.88,e=.42,v=1.1,f=120.,s="hit3",adv=50.},
"kick":{a="kick",h=[.18,.34],d=10.,k="m",r=1.12,e=.44,v=1.2,f=190.,s="hit2",adv=40.},
"round":{a="round",h=[.22,.38],d=13.,k="k",r=1.08,e=.52,v=1.2,f=330.,s="hit3",adv=60.},
"side":{a="side",h=[.24,.40],d=12.,k="k",r=1.16,e=.52,v=1.2,f=380.,s="hit3",adv=80.},
"spin":{a="spin",h=[.36,.64],d=16.,k="k",r=1.12,e=.85,v=1.25,f=360.,s="hit3",arc=true,adv=80.},
"smash":{a="smash",h=[.46,.62],d=18.,k="k",r=1.10,e=.75,v=1.25,f=320.,s="hit3",quake=9.},
"bash":{a="bash",h=[.28,.46],d=12.,k="k",r=.98,e=.60,v=1.2,f=300.,s="hit2",adv=110.},
"lariat":{a="lariat",h=[.12,.95],d=10.,k="k",r=1.02,e=1.05,v=1.2,f=320.,s="hit3",arc=true,multi=.3,adv=260.},
"wheel":{a="wheel",h=[.24,.80],d=11.,k="m",r=.95,e=.95,v=1.35,f=230.,s="hit2",adv=330.},
"flip":{hop=400.,a="flip",h=[.24,.80],d=13.,k="k",r=1.,e=.9,v=1.3,f=330.,s="hit3",adv=300.},
"leap":{hop=470.,a="leap",h=[.30,.75],d=15.,k="k",r=1.1,e=.9,v=1.2,f=340.,s="hit3",adv=380.,quake=5.},
"claw":{a="hook",h=[.11,.24],d=9.,k="m",r=.95,e=.3,v=1.1,f=150.,s="hit2"},
"jumpkick":{hop=430.,a="jumpkick",h=[.02,.60],d=11.,k="k",r=1.02,e=.4,v=.9,f=300.,s="hit3"},
"swing":{a="swing",h=[.13,.36],d=13.,k="m",r=1.05,e=.44,v=1.15,f=200.,s="wood",wp=true,adv=50.},
"swing2":{a="swing2",h=[.20,.48],d=15.,k="k",r=1.05,e=.52,v=1.2,f=330.,s="wood",wp=true,adv=60.},
"grabthrow":{a="grab",h=[.02,.30],d=1.,k="g",r=.75,e=.3,v=1.,f=0.,s="grab",adv=120.},
"knee":{a="body",h=[.10,.24],d=9.,k="h",r=.9,e=.28,v=1.3,f=0.,s="hit2"}}
# ---- los cinco amigos (spd en px/s)
static var HERO:=["veterano","rockero","profe","tanque","rubio"]
static var CH:={
"veterano":{n="Fran",t="Equilibrio y mala leche",hp=125.,spd=300.,pw=1.05,df=1.,asp=1.,voz=.90,combo=["jab","cross","body","upper"],strong="round",dash="side",
 sp="bronca",sn="La Bronca Padre",sd="Una bronca de las de antes. La onda expansiva tumba a todo el que tenga cerca y anima al equipo.",col=Color(1,.38,.28),st=[4,3,4,3],bio="Dice que lo suyo no es la edad, es la experiencia. Las rodillas opinan otra cosa.",line="Yo ya pegaba tortas cuando esto era campo."},
"rockero":{n="Joserra",t="Ritmo y combos largos",hp=114.,spd=330.,pw=.95,df=.95,asp=1.16,voz=1.0,combo=["jab","cross","hook","kick","side"],strong="spin",dash="kick",
 sp="riff",sn="Solo de Guitarra",sd="Un acorde con los cuernos en alto: rayos y decibelios sobre cada enemigo cercano.",col=Color(.55,.45,1),st=[3,4,3,5],bio="Lleva treinta años a punto de grabar el primer disco.",line="¿Eso ha sido tu cara o el bombo?"},
"profe":{n="Nacho",t="Alcance y estrategia",hp=112.,spd=312.,pw=1.,df=.95,asp=1.05,voz=1.06,combo=["jab","kick","hook","round"],strong="side",dash="leap",
 sp="examen",sn="Examen Sorpresa",sd="Lanza una ráfaga de suspensos que buscan al enemigo por orden alfabético.",col=Color(1,.74,.18),st=[3,3,3,4],bio="Te corrige la ortografía mientras te parte la nariz.",line="Lección primera: física aplicada. A tu cara."},
"tanque":{n="José Polisia",t="Fuerza bruta",hp=155.,spd=262.,pw=1.32,df=1.3,asp=.9,voz=.78,combo=["cross","hook","bash"],strong="smash",dash="lariat",
 sp="terremoto",sn="Buffet Libre",sd="Pisotón que levanta el suelo y a quien esté encima. Recupera vida: siempre lleva algo de comer.",col=Color(.25,.85,.45),st=[5,2,5,2],bio="Habla poco porque casi siempre tiene la boca llena.",line="¿Esto se come o se pega?"},
"rubio":{n="Joaquín",t="Acrobacias y velocidad",hp=112.,spd=355.,pw=.96,df=.9,asp=1.12,voz=1.14,combo=["jab","cross","kick","spin"],strong="upper",dash="wheel",
 sp="tornado",sn="Levante en Popa",sd="Gira como el viento de levante arrastrando y golpeando todo a su paso.",col=Color(.25,.75,1),st=[3,5,2,4],bio="Organizó el plan. No reservó. No piensa admitirlo.",line="¡El pelo no! ¡En el pelo no!"}}
# ---- quince rivales. cat: rapido|pesado|tecnico|objetos|equipo
static var EN:={
"gorrilla":{n="Rachid «el Gorrilla»",cat="rapido",hp=42.,spd=300.,pw=.70,df=1.,asp=1.,voz=1.12,at=["jab","kick","side"],pts=110,say=["¡Un eurito por aparcar la cara!","¡Dale, dale, dale… quieto ahí!"],bye="Te lo rayo…"},
"patines":{n="Yusra «Patines»",cat="rapido",hp=46.,spd=400.,pw=.72,df=.9,asp=1.05,voz=1.5,at=["side","kick","round"],charge=true,pts=160,say=["¡Que no freno!","¡Paso, abuelos!"],bye="Era cuesta abajo…"},
"sombra":{n="Samir «la Sombra»",cat="rapido",hp=60.,spd=370.,pw=.85,df=1.,asp=1.2,voz=1.05,at=["jumpkick","spin","cross"],dodge=.45,pts=220,say=["No me has visto… ¿Me has visto?","Soy el silencio. ¡AAAH!"],bye="Me… habéis… visto…"},
"plumas":{n="Karim «el Plumas»",cat="pesado",hp=78.,spd=232.,pw=.95,df=1.2,asp=.9,voz=.95,at=["cross","hook","bash"],armor=.35,pts=140,say=["¡A treinta grados y sin sudar!","¡Este plumas vale más que tu coche!"],bye="Tengo… calor…"},
"mole":{n="Mimoun «la Mole»",cat="pesado",hp=135.,spd=190.,pw=1.25,df=1.4,asp=.85,voz=.66,at=["bash","smash","lariat"],armor=.7,pts=300,say=["¡Yo venía a por un bocadillo!","Mimoun aplasta. Mimoun merienda."],bye="Mimoun… siesta."},
"portero":{n="Dris «el Portero»",cat="pesado",hp=125.,spd=214.,pw=1.2,df=1.35,asp=.9,voz=.74,at=["cross","bash","grabthrow"],armor=.55,pts=320,say=["Con esas zapatillas no entras.","¿Estáis en lista? No estáis en lista."],bye="Pues… pasad…"},
"sensei":{n="Farida «la Sensei»",cat="tecnico",hp=72.,spd=300.,pw=.95,df=1.1,asp=1.15,voz=1.42,at=["kick","round","spin","side"],dodge=.25,block=.45,pts=200,say=["Dar cera. Y pulir cráneos.","Primera lección: duele."],bye="Suspensa… yo…"},
"babuchas":{n="Mustafá «Babuchas»",cat="tecnico",hp=58.,spd=320.,pw=.78,df=1.,asp=1.1,voz=1.08,at=["kick","spin","wheel"],dodge=.2,pj="zapatilla",pts=150,say=["¡Que la babucha tiene memoria!","¡Este pie lo ha visto media Melilla!"],bye="Me falta… la izquierda…"},
"chandal":{n="Jordi «el Chándal»",cat="tecnico",hp=50.,spd=290.,pw=.75,df=1.,asp=1.,voz=1.02,at=["jab","cross","hook","upper"],block=.3,pts=100,say=["¿Qué miras, primo?","Yo entreno. Tú, ¿qué?"],bye="Hoy tocaba pierna…"},
"especias":{n="Hamed «Especias»",cat="objetos",hp=52.,spd=262.,pw=.75,df=1.,asp=1.,voz=.98,at=["body","jab"],pj="especia",pts=140,say=["¡Un puñadito de comino en el ojo!","¡Pica, pica, y luego repica!"],bye="Me he… sazonado…"},
"yaya":{n="La Yaya Encarna",cat="objetos",hp=64.,spd=214.,pw=.9,df=1.,asp=1.,voz=1.62,at=["body","swing"],pj="zapatilla",pts=250,say=["¡Que te doy con la zapatilla!","¿Has merendado? ¡Pues toma!"],bye="¡Ay, mi cadera!"},
"chapuzas":{n="Paco «Chapuzas»",cat="objetos",hp=84.,spd=236.,pw=1.05,df=1.15,asp=.95,voz=.84,at=["swing","swing2","smash"],wp="llave",pj="llave",pts=180,say=["¡Esto te lo arreglo yo en un momento!","¿Factura o sin IVA?"],bye="Vuelvo el martes…"},
"cresta":{n="Toni «el Cresta»",cat="equipo",hp=60.,spd=300.,pw=.85,df=1.,asp=1.1,voz=1.1,at=["jab","upper","round"],pts=150,say=["¡El punk no ha muerto! ¡Tú sí!","¡Rodeadlos, colegas!"],bye="No hay… futuro…"},
"tapon":{n="Nayim «el Tapón»",cat="equipo",hp=44.,spd=340.,pw=.70,df=.9,asp=1.15,voz=1.36,at=["jab","body","jumpkick"],pts=130,say=["¡Baja aquí si te atreves!","¡Al tobillo, muchachos!"],bye="Desde aquí… duele igual…"},
"jefa":{n="Lola «la Jefa»",cat="equipo",hp=74.,spd=300.,pw=.92,df=1.,asp=1.1,voz=1.46,at=["kick","hook","round"],buff=true,pts=240,say=["¡A mi señal, inútiles!","¡Por los lados! ¡Los LADOS he dicho!"],bye="Con este equipo… imposible…"}}
# ---- lugartenientes y jefe final
static var BOSS:={
"churrero":{n="PEPE «EL CHURRERO»",sub="Aceite de 1987",hp=470.,spd=214.,pw=1.15,df=1.2,asp=.95,voz=.82,at=["bash","smash","cross"],armor=.8,ph=2,pts=2000,wp="",moves=[["churros","aplaste"],["churros","aceite","carga","refuerzos"]],ref=["tapon","gorrilla"],say="¡Os voy a rebozar y os voy a pasar por la freidora!",end="Y encima… se me queman…"},
"guia":{n="DON RODRIGO, GUÍA OFICIAL",sub="Turismo, historia y estocadas",hp=480.,spd=290.,pw=1.05,df=1.05,asp=1.1,voz=1.0,at=["swing","kick","swing2"],armor=.55,ph=2,pts=2500,wp="",moves=[["estocada","banderines"],["estocada","banderines","discurso","refuerzos"]],ref=["sensei","chandal"],say="¡A su derecha, la muralla! ¡A su izquierda, mi puño del siglo quince!",end="Aquí… termina… la visita. Se aceptan propinas."},
"patron":{n="EL PATRÓN CIPRIANO",sub="Lleva sin tocar tierra desde el 92",hp=540.,spd=240.,pw=1.2,df=1.2,asp=.95,voz=.72,at=["bash","swing2","smash"],armor=.75,ph=2,pts=3000,wp="atun",moves=[["ancla","atunes"],["ancla","atunes","remolino","refuerzos"]],ref=["chapuzas","tapon"],say="¡En mi puerto no se pesca, no se aparca y no se respira!",end="Me hundo… con el barco… ¿y el barco?"},
"casero":{n="DON ANSELMO, EL CASERO",sub="Cuarenta metros, todo exterior",hp=480.,spd=330.,pw=1.05,df=1.,asp=1.15,voz=1.18,at=["cross","hook","swing"],armor=.45,ph=2,pts=3500,wp="",moves=[["facturas","desahucio"],["facturas","desahucio","subida","refuerzos"]],ref=["yaya","portero"],say="¡Por pisar mi acera: fianza, dos meses y gastos de comunidad!",end="Os quedáis… sin… la fianza…"},
"primo":{n="EL PRIMO DE HASSAN",sub="Se sabe tres palabras y una es «creatina»",hp=500.,spd=262.,pw=1.3,df=1.25,asp=1.,voz=.64,at=["cross","bash","smash"],armor=.85,ph=3,pts=4500,wp="",moves=[["carga","pesas"],["carga","pesas","molinillo"],["carga","molinillo","aplaste","pose"]],ref=["mole","cresta"],say="¡CREATINA! ¡PECHO! ¡PRIMO!",end="Mañana… agujetas…"},
"hassan":{n="HASSAN",sub="Dueño del barrio (según él)",hp=860.,spd=320.,pw=1.3,df=1.2,asp=1.1,voz=.94,at=["jab","cross","hook","kick","round"],armor=.7,ph=3,pts=10000,wp="",moves=[["teteras","combo","burla"],["teteras","carga","sillas","refuerzos","burla"],["combo","teteras","remolino","aplaste","carga","rabieta"]],ref=["chandal","sombra"],say="¡En mi barrio nadie llega a esa tetería sin mi permiso!",end="¡Mi reputación no puede terminar por culpa de cinco desgraciados!"}}
static var HSAY:=["¡No sabéis con quién os estáis metiendo!","¿Cinco contra uno? ¡Esto es una falta de respeto!","¡Cuando termine con vosotros, el té lo vais a tomar con pajita!","¡Habéis cometido el mayor error de vuestra vida!","¡Cuidado con la chaqueta, que es alquilada!","¡Eso no ha dolido! ¡Mamá!","¡Soy un artista! ¡Un artista de las tortas!"]
# ---- armas y comida
static var WP:={"barra":{n="Barra de pan (de ayer)",d=1.0,u=6,r=.30},"llave":{n="Llave inglesa",d=1.35,u=9,r=.26},"tubo":{n="Tubería",d=1.3,u=10,r=.30},"paellera":{n="Paellera",d=1.5,u=9,r=.28},"sombrilla":{n="Sombrilla",d=1.15,u=9,r=.55},"chancla":{n="Chancla",d=.95,u=12,r=.10},"botella":{n="Botella de sidra",d=1.2,u=4,r=.16},"jamon":{n="Pata de jamón",d=1.7,u=7,r=.28},"atun":{n="Atún congelado",d=1.6,u=6,r=.32},"silla":{n="Silla de plástico",d=1.4,u=5,r=.35},"guitarra":{n="Guitarra eléctrica",d=1.6,u=6,r=.28}}
static var IT:={"te":{n="Té (¡de máquina!)",hp=20.},"churros":{n="Churros",hp=35.},"bocata":{n="Bocadillo",hp=45.},"pincho":{n="Pincho moruno",hp=55.},"tortilla":{n="Tortilla de patatas",hp=70.},"bandeja":{n="Merienda completa",hp=999.,en=50.},"lata":{n="Bebida energética",en=60.},"moneda":{n="Calderilla",pts=200},"cartera":{n="Cartera ajena",pts=1000},"vida":{n="Vida extra",life=1}}
# ---- fases: arenas [x de camara, oleadas, extra]
static var ST:=[
[[420,[["chandal","chandal","gorrilla"],["gorrilla","chandal","gorrilla","chandal"]]],[2050,[["gorrilla","plumas","chandal"],["tapon","tapon","chandal","gorrilla"]]],[3900,[["plumas","gorrilla","tapon","chandal"],["chandal","plumas","gorrilla","tapon"]]],[5760,[["chandal","gorrilla","tapon"]],"elite:plumas"]],
[[400,[["gorrilla","cresta","chandal"],["cresta","tapon","tapon","gorrilla"]]],[2100,[["especias","chandal","cresta"],["especias","plumas","gorrilla","tapon"]]],[3900,[["cresta","cresta","tapon","especias"],["plumas","plumas","chandal","gorrilla"]]],[5760,[["tapon","cresta","especias"]],"elite:jefa+cresta"]],
[[400,[["tapon","babuchas","chandal"],["babuchas","especias","tapon","gorrilla"]]],[2050,[["patines","patines","tapon"],["babuchas","jefa","cresta","tapon"]]],[3800,[["mole","tapon","especias"],["patines","babuchas","babuchas","cresta"]]],[5760,[["tapon","babuchas","patines"]],"boss:churrero"]],
[[400,[["patines","jefa","cresta","tapon"],["especias","yaya","plumas"]]],[2100,[["portero","cresta","jefa"],["patines","patines","babuchas","yaya"]]],[3900,[["yaya","especias","portero"],["plumas","mole","patines","tapon"]]],[5760,[["patines","jefa","cresta"]],"elite:portero+yaya"]],
[[400,[["sensei","chandal","babuchas"],["sensei","especias","sensei","babuchas"]]],[2150,[["mole","especias","babuchas"],["sensei","jefa","cresta","tapon","tapon"]]],[4000,[["portero","sensei","yaya"],["sombra","sombra","babuchas","especias"]]],[5760,[["sensei","sombra"]],"boss:guia"]],
[[400,[["chapuzas","chapuzas","gorrilla"],["chapuzas","mole","tapon","patines"]]],[2100,[["portero","chapuzas","sombra"],["sombra","sombra","yaya","chapuzas"]]],[3900,[["mole","mole","especias"],["chapuzas","sensei","jefa","cresta","tapon"]]],[5760,[["chapuzas","tapon","sombra"]],"boss:patron"]],
[[400,[["patines","patines","patines","yaya"],["sensei","sombra","babuchas","patines"]]],[2100,[["jefa","cresta","cresta","tapon"],["mole","especias","yaya","patines"]]],[3900,[["sombra","sensei","sensei","especias"],["portero","chapuzas","patines","jefa","tapon"]]],[5760,[["patines","sombra","babuchas"]],"elite:sensei+sombra+mole"]],
[[400,[["yaya","yaya","chapuzas"],["plumas","chapuzas","yaya","cresta","tapon"]]],[2100,[["portero","portero","especias"],["sombra","sensei","patines","jefa"]]],[3900,[["mole","chapuzas","yaya","babuchas"],["portero","sombra","sombra","especias","jefa"]]],[5760,[["yaya","chapuzas"]],"boss:casero"]],
[[400,[["sombra","cresta","jefa","tapon"],["mole","sensei","especias","chapuzas"]]],[2100,[["portero","portero","sombra","yaya"],["sensei","sombra","babuchas","patines"]]],[3900,[["mole","mole","chapuzas","especias"],["portero","sensei","sombra","cresta"]]],[5760,[["mole","sombra"]],"boss:primo"]],
[[300,[["portero","sensei","chapuzas","tapon"],["mole","jefa","cresta","sombra","especias"]]],[2300,[["yaya","portero","sombra","babuchas"],["mole","portero","sensei","jefa","patines"]]],[4600,[],"boss:hassan"]]]
# ---- dialogos. "yo" = heroe elegido; "a|b|c|d" = otro amigo; [quien, expresion, texto]
static var INTRO:=[["rubio","rie","¡Tarde de té, señores! Lo he organizado yo todo: una tetería, cinco sillas y cero problemas."],["profe","habla","¿Has reservado?"],["rubio","sorpresa","…He dicho cero problemas, no cero preguntas."],["veterano","grito","Joaquín, llevo tres meses esperando este té. Tres. A mi edad eso es un porcentaje."],["rockero","rie","Tranquilo, Fran, abuelo, que está aquí al lado. ¿Qué puede salir mal?"],["hassan","rie","¡JA! ¡JA! ¡Y JA!"],["tanque","sorpresa","¿Quién es el de la chaqueta de presentador de circo?"],["hassan","grito","¡HASSAN! ¡El rey de este barrio! Y hoy la tetería está cerrada… para gente fea."],["profe","habla","Estadísticamente eso te deja fuera también a ti."],["hassan","grito","¡Habéis cometido el mayor error de vuestra vida! ¡MUCHACHOS! ¡Que no lleguen ni al azúcar!"],["tanque","habla","Yo solo quería merendar."],["veterano","grito","Pues hoy meriendan hostias. ¡Vamos!"]]
static var LEAD:={ # frase propia del heroe elegido al empezar cada fase
"veterano":["Dejadme a mí, que yo a estos les doblo la edad y la mano.","En mis tiempos te pegaban y encima dabas las gracias.","Necesito un banco. Para sentarme o para estampárselo a alguien.","Tanta luz y no veo un carajo. ¿Eso es un matón o un maniquí?","Esta muralla y yo somos de la misma quinta.","Este frío me lo está cobrando la cadera a plazos.","Una noche sin dormir. A los veinte era una fiesta; ahora es un ingreso.","Aquí viví yo de joven. El casero sigue debiéndome la fianza.","Si caigo, decidle a mi mujer que fue heroico. No le digáis lo del té.","Huele a hierbabuena. O me está dando algo."],
"rockero":["¡Uno, dos, tres, y…! Nada, que no me sigue nadie, como en los conciertos.","Mira cuánta gente. Es más público del que he tenido en mi vida.","¿Oís eso? Silencio. Lo odio.","¡Neones, ruido y mala gente! Por fin, mi hábitat.","Aquí la acústica es brutal. Vuestros gritos van a sonar de lujo.","¡Rock portuario! Huele igual que mi furgoneta.","Amanecer. No lo veía despierto desde el noventa y ocho.","Barrio tranquilo. Lo arreglo en un par de compases.","Esto es un final de gira: sucio, oscuro y sin cobrar.","Último bis, chavales. Y luego, té. Qué decadencia."],
"profe":["Son seis, nosotros cinco. Quitando a los que solo estorbáis, uno.","Fachadas modernistas de principios del siglo veinte. No las manchéis de dientes.","Una emboscada en un parque. De primero de emboscadas.","«Se ruega no venir». Al menos ponen tilde donde toca.","Cinco siglos de historia y seguís empujando la puerta de tirar.","El noventa por ciento de los accidentes son en el puerto. El otro diez son mis alumnos.","Dormir es repasar. Hoy suspendemos todos.","Atentos al casero: la mitad de sus cláusulas son ilegales. La otra mitad, faltas de ortografía.","He hecho los cálculos. No os los voy a decir.","Hipótesis: hay té. Experimento: partirle la cara a Hassan."],
"tanque":["Hambre.","Ahí huele a pan. Luego. Primero esto.","He visto un puesto de churros. Que nadie me toque los churros.","Doner. Bien. Matones. Mal.","¿Un museo? ¿Se come?","Pescado gratis. Va a haber que descongelarlo a golpes.","Desayuno. Por fin una hora decente.","Aquí cocina alguien. Potaje. Seguid mi nariz.","El primo ese ocupa mucho. Me cae bien. Le voy a pegar igual.","Si no hay pastas, vuelvo a empezar."],
"rubio":["¡Todo según el plan! El plan es improvisar.","Que nadie me despeine, que esto es la calle principal.","¿Un paseíto romántico? ¿Nadie? Vale.","¡Rebajas! Digo… ¡a por ellos!","Bonita muralla. Buen fondo para mi foto de héroe.","La humedad del puerto me está encrespando el pelo. Alguien va a pagarlo.","Con esta luz estoy guapísimo. Pegadme por el otro lado.","¡Vecinas, tranquilas! ¡Ya ha llegado el guapo!","Vale, igual tenía que haber reservado. Ya está. Ya lo he dicho.","¿Veis? Os dije que llegábamos. Doce horas tarde, pero llegamos."]}
static var SCENE:=[ # resto de la entrada de cada fase
[["tanque","habla","¿Queda lejos la tetería?"],["rubio","rie","Cinco minutitos andando."]],
[["veterano","habla","¿Cinco minutitos, eh?"],["rubio","habla","Cinco minutitos míos. Yo es que ando con estilo."],["profe","habla","Llevamos veinte y hemos avanzado una avenida."]],
[["rockero","habla","¿Por qué cogemos por el parque?"],["rubio","rie","Es un atajo."],["veterano","grito","¡Un atajo es más CORTO, no más LARGO Y CON GENTE PEGANDO!"]],
[["tanque","habla","Se ha hecho de noche."],["profe","habla","El té de la tarde ya es, técnicamente, una cena."],["rockero","rie","¡Menudo plan! Y decían que hoy iba a ser un día tranquilo."]],
[["veterano","habla","¿Y ahora por qué subimos a la muralla?"],["rubio","habla","Vi una flecha que ponía «té»."],["profe","habla","Ponía «TELÉFONOS», animal."]],
[["tanque","habla","Esto es el puerto."],["rubio","habla","Bien visto. Tú antes no hablabas tanto."],["veterano","grito","¡Como sigas así, no llegamos ni al desayuno!"]],
[["profe","habla","Está amaneciendo. Llevamos doce horas para tomar un té."],["rockero","rie","¡Yo he venido a tomar té, no a hacer horas extras!"]],
[["veterano","habla","Si pasamos sin hacer ruido, el casero ni se entera."],["tanque","sorpresa","Se me ha caído una maceta."],["veterano","grito","¿¡Encima de quién!?"],["tanque","habla","Del casero."]],
[["rockero","habla","¿Cuántos carteles suyos puede tener un hombre?"],["profe","habla","Los que necesite para compensar."],["hassan","rie","¡OS OIGO! ¡Y ese cartel es de mi lado bueno!"]],
[["rubio","sorpresa","Es… es preciosa. ¡La tetería!"],["veterano","habla","Que nadie toque nada. Que nadie hable. Que nadie respire hasta que haya té."],["hassan","rie","¿Tenéis reserva?"],["profe","grito","¡LO SABÍA!"]]]
static var OUTRO:=[
[["profe","habla","Primera calle despejada. Solo quedan… no lo quiero decir."],["rubio","rie","¡Cinco minutitos!"]],
[["tanque","habla","He roto un escaparate."],["veterano","habla","Apúntalo a nombre de Hassan."]],
[["rockero","rie","El churrero, frito. Lo tenía que decir."],["tanque","habla","Me llevo los churros. Por el trauma."]],
[["profe","habla","Hemos dejado la calle hecha unas rebajas."],["rubio","habla","Todo al cincuenta por ciento. Incluidos ellos."]],
[["veterano","habla","Muy completa la visita."],["rockero","rie","Le he dado propina. En la mandíbula."]],
[["tanque","habla","El atún me lo quedo."],["profe","habla","Es un arma del delito."],["tanque","habla","Es la cena del delito."]],
[["rubio","rie","¡Mirad qué amanecer! ¿A que ha merecido la pena?"],["veterano","grito","Dadme una sola razón para no tirarlo al agua."]],
[["veterano","habla","Llevaba cuarenta años queriendo hacer eso."],["profe","habla","¿Pegar al casero?"],["veterano","rie","No subir la basura."]],
[["rockero","habla","El primo ha caído."],["tanque","habla","Le he quitado la creatina. Sabe a tiza."],["rubio","sorpresa","Ahí está… ¡LA TETERÍA!"]],
[["hassan","sorpresa","No… no puede ser… ¡La chaqueta era alquilada!"],["veterano","habla","Venga, levanta. Que alguien tiene que servir el té."]]]
static var BOSSIN:={
"churrero":[["churrero","grito","¡Quietos! ¡De este parque no sale nadie sin comprar una docena!"],["tanque","sorpresa","Yo quiero una docena."],["churrero","rie","¡Pues toma! ¡Recién salidos de la freidora!"]],
"guia":[["guia","grito","¡Señoras y señores, bienvenidos a la visita «Muere en la Muralla»!"],["profe","habla","Ese casco es del siglo dieciséis y las zapatillas, del mercadillo."],["guia","grito","¡Un respeto, que tengo carné!"]],
"patron":[["patron","grito","¿Quién ha pisado mis redes?"],["rockero","habla","Ha sido José Polisia."],["patron","grito","¡Pues os vais a ir los cinco al fondo, y sin chaleco!"]],
"casero":[["casero","grito","¿Quién de vosotros me ha tirado una maceta?"],["veterano","rie","Viene incluida en el alquiler, don Anselmo."],["casero","grito","¡A desahuciar se ha dicho!"]],
"primo":[["primo","grito","¡CREATINA!"],["profe","habla","Fascinante. Tiene músculos hasta en las orejas."],["primo","rie","¡PECHO!"],["rubio","habla","¿Alguien habla primo?"]],
"hassan":[["hassan","rie","Cinco contra mí. Pobrecitos. Vais a necesitar otros cinco."],["veterano","habla","Quítate de la puerta, payaso, que vengo con sed."],["hassan","grito","¡En mi barrio nadie llega a esa tetería sin mi permiso!"],["rubio","habla","¿Y nos das permiso?"],["hassan","sorpresa","…No me lo esperaba tan directo. ¡NO!"],["hassan","grito","¡Cuando termine con vosotros, el té lo vais a tomar con pajita!"]]}
static var BARK:={ # comentarios en combate: situacion -> lista [heroe o "" , texto]
"ko":[["","¡Levántate, que todavía no hemos pedido el té!"],["veterano","¡Estoy bien! ¡Estoy…! No estoy bien."],["rubio","¡Decidme que el pelo está intacto!"],["profe","Técnicamente… estoy inconsciente."],["rockero","Esto… con hielo… se pasa…"],["tanque","Cinco minutos. Y un bocadillo."]],
"hit":[["","¡Como me rompas la camisa, te paso la factura!"],["veterano","¡La espalda! ¡Esa es la buena!"],["rockero","¡Ese golpe ha tenido más ruido que inteligencia!"],["profe","¡Las gafas no, que son progresivas!"],["rubio","¡En la cara no, que es de lo que vivo!"],["tanque","Eso ha hecho cosquillas."]],
"kill":[["","¡Siguiente!"],["veterano","¡Y le he dado con la mano mala!"],["rockero","¡Buenas noches, Melilla!"],["profe","Suspenso. Y sin recuperación."],["rubio","¡Foto! ¿Nadie ha hecho la foto?"],["tanque","Ese ya ha merendado."],["tanque","Quedas detenido. Por pesado."]],
"boss":[["","¡Cinco contra uno y encima nos está costando!"],["veterano","¡Dadle a la rodilla! ¡A mí siempre me funciona!"],["profe","¡Tiene un punto débil: la autoestima!"],["rockero","¡Más alto y más fuerte!"],["rubio","¡Yo lo distraigo con mi belleza!"],["tanque","Es grande. Yo más."],["tanque","¡Alto, Polisia!"]],
"low":[["","¡Que alguien se deje pegar un rato, que ya me toca descanso!"],["veterano","¡Mi médico me va a matar, si no llega antes este!"],["rubio","¡Si muero, borrad mi historial!"],["tanque","Necesito… comida…"],["rockero","¡Que alguien toque algo triste!"],["profe","Mi pronóstico es… reservado."]],
"food":[["tanque","¿Te vas a acabar eso?"],["veterano","¡Eso es del suelo!"],["","¡Cinco segundos! ¡Ha estado menos de cinco segundos!"]],
"bump":[["","¡Que soy de los tuyos, animal!"],["veterano","¡Mira por dónde vas, cuatro ojos!"],["profe","¡Fuego amigo! ¡Muy poco amigo!"],["rubio","¡Cuidado con el pelo!"],["tanque","Perdón. No te había visto. Ahí abajo."]],
"team":[["","¡Los cinco a la vez! ¡Como las cañas!"]],
"weapon":[["veterano","¡Con esto le daba yo a mis hijos! Digo… nada."],["tanque","Esto se come después."],["","¡Mira qué herramienta más tonta!"],["profe","Palanca: punto de apoyo, tu cabeza."],["rockero","¡Percusión!"],["rubio","¿Combina con la camisa?"]],
"idle":[["","¿Nos movemos o esperamos a que nos sirvan aquí?"],["veterano","Si me siento, no me levanto."],["tanque","Tengo hambre."],["rockero","¿Quién lleva las llaves de la furgo?"],["rubio","¡Cinco minutitos!"],["veterano","Joaquín, dime la verdad: ¿has reservado?"],["rockero","Nacho, deja de corregir los grafitis."],["profe","El mapa dice que está cerrado temporalmente."]]}
static func bark(k:String,id:String)->String:
	var o:=[]
	for b in BARK[k]:
		if b[0]=="" or b[0]==id:o.append(b[1]);if b[0]==id:o.append(b[1])
	return o.pick_random() if o.size()>0 else ""
