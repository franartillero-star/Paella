"""Guion de OPERACION: SOBREVIVIR A 2026. Cada frase: clave, quien, texto del guion, texto que lee la voz, velocidad, silencio antes de la frase."""
TC='mi teniente coronel'
L=[
# 1 bienvenidos a Infraestructura
('m1','matarin','Bueno, señores... Un año más. Vamos a ver si terminamos 2026 sin que se nos caiga un edificio, se pierda un expediente o me pidáis otra aplicación de inteligencia artificial.','Bueno, señores... Un año más. Vamos a ver si terminamos dos mil veintiséis sin que se nos caiga un edificio, se pierda un expediente, o me pidáis otra aplicación de inteligencia artificial.',1.20),
('b1','bernal','Mi teniente coronel, precisamente estaba desarrollando una para evitar esas tres cosas.','Mi teniente coronel, ¡precisamente estaba desarrollando una para evitar esas tres cosas!',1.24),
('m2','matarin','Paco, ¿has terminado los asuntos pendientes?','Paco, ¿has terminado los asuntos pendientes?',1.16),
('b2','bernal','Estoy desarrollando una solución integral para optimizarlo todo.','Estoy desarrollando una solución integral para optimizarlo todo.',1.20),
('m3','matarin','¿Y lo que tenías que hacer antes de optimizarlo todo?','¿Y lo que tenías que hacer antes de optimizarlo todo?',1.18),
('b3','bernal','Eso... también lo podemos automatizar.','Eso también lo podemos automatizar.',1.10),
# 2 aqui no se perdona un oficio
('r1','riano','¿Pero esto qué es? ¿Un oficio o una novela de ciencia ficción?','¿Pero esto qué es? ¿Un oficio, o una novela de ciencia ficción?',1.18),
('s1','sergio','¿Qué pasa ahora?','¿Qué pasa ahora?',1.10),
('r2','riano','¡Que han puesto el asunto donde va el cuerpo, el cuerpo donde va el asunto y no sé dónde han metido el sentido común!','¡Que han puesto el asunto donde va el cuerpo, el cuerpo donde va el asunto, y no sé dónde han metido el sentido común!',1.26),
('r3','riano','¡Que luego me toca reconstruirlo como si fuera un accidente arqueológico!','¡Que luego me toca reconstruirlo, como si fuera un accidente arqueológico!',1.24),
('s3','sergio','Venga, experto, explícanos cómo se hace.','Venga, experto, explícanos cómo se hace.',1.16),
('r4','riano','Asunto arriba, cuerpo debajo... y sentido común en todos los párrafos.','Asunto arriba, cuerpo debajo, y sentido común en todos los párrafos.',1.18),
('m4','matarin','¿Todo bien por aquí?','¿Todo bien por aquí?',1.10),
('r5','riano','Perfectamente, mi teniente coronel. Intentando mantener viva la Administración.','Perfectamente, mi teniente coronel. Intentando mantener viva la Administración.',1.20),
# 3 los dos cohetes
('o1','olivero','A ver, Pepe, ¿echamos una carrera?','A ver, Pepe, ¿echamos una carrera?',1.16),
('p1','pepe','Cuando quiera, mi comandante.','Cuando quiera, mi comandante.',1.14),
('p2','pepe','Mi comandante, los ZARPE los tramito rápido... y corriendo, todavía más.','Mi comandante, los zarpe los tramito rápido, y corriendo todavía más.',1.20),
('o2','olivero','Eso... habrá que revisarlo.','Eso habrá que revisarlo.',1.08),
('p3','pepe','Cuando quiera. Pero tendrá que alcanzarme.','Cuando quiera. Pero tendrá que alcanzarme.',1.16),
('b4','bernal','Yo no corro, entreno fuerza. Pero si queréis, os programo la carrera con inteligencia artificial.','Yo no corro, entreno fuerza. Pero si queréis, os programo la carrera con inteligencia artificial.',1.26),
('m5','matarin','Tú termina primero el programa y luego ya vemos quién corre.','Tú termina primero el programa, y luego ya vemos quién corre.',1.20),
# 4 las pausas estrategicas
('f1','pozuelo','¿Salimos un momento?','¿Salimos un momento?',1.10),
('e1','eli','Yo estaba esperando a que alguien lo dijera.','Yo estaba esperando a que alguien lo dijera.',1.18),
('r6','riano','No puedo salir ahora. Tengo que revisar este oficio.','No puedo salir ahora. Tengo que revisar este oficio.',1.18),
('r7','riano','Bueno... cinco minutos. ¡Pero que nadie me mande nada!','Bueno... cinco minutos. ¡Pero que nadie me mande nada!',1.18),
('m6','matarin','¿Y quién se ha quedado vigilando el Negociado?','¿Y quién se ha quedado vigilando el Negociado?',1.18),
('c1','bustos','Mi teniente coronel, estamos manteniendo la infraestructura... moral del equipo.','Mi teniente coronel, estamos manteniendo la infraestructura... moral del equipo.',1.20),
('i1','isaac','Y esperando a que termine de imprimirse el plano.','Y esperando a que termine de imprimirse el plano.',1.18),
# 5 el caos organizado
('a1','maria','Pabellones, dígame. No, el jacuzzi no viene en el inventario.','Pabellones, dígame. No, el yacusi no viene en el inventario.',1.24),
('a2','maria','Y el vecino que canta, tampoco.','Y el vecino que canta, tampoco.',1.16),
('x1','olivero','¡Isaac, la gotera!','¡Isaac! ¡La gotera!',1.12),
('x2','pozuelo','¡Isaac, la persiana!','¡Isaac! ¡La persiana!',1.12),
('x3','eli','¡Isaac, la caldera!','¡Isaac! ¡La caldera!',1.12),
('i2','isaac','Una pregunta... ¿cuál de todas estas cosas es la urgente?','Una pregunta... ¿cuál de todas estas cosas es la urgente?',1.20),
('c2','bustos','Todas.','Todas.',1.0),
('i3','isaac','Perfecto. Pues empezamos por la más urgente de las urgentes.','Perfecto. Pues empezamos por la más urgente de las urgentes.',1.20),
('b5','bernal','Necesitamos automatizar todo esto.','Necesitamos automatizar todo esto.',1.18),
('m7','matarin','Lo que necesitamos es que cada uno termine lo suyo antes de irse.','Lo que necesitamos es que cada uno termine lo suyo antes de irse.',1.22),
('r8','riano','¡Y que alguien aprenda a redactar!','¡Y que alguien aprenda a redactar!',1.16),
# 6 cuando termina el trabajo
('m8','matarin','Bueno, equipo. Hemos tenido obras, expedientes, carreras, oficios imposibles... y alguna que otra crisis de paciencia.','Bueno, equipo. Hemos tenido obras, expedientes, carreras, oficios imposibles... y alguna que otra crisis de paciencia.',1.18),
('a3','maria','¿Alguna?','¿Alguna?',1.0),
('s4','sergio','Una diaria.','Una diaria.',1.05),
('m9','matarin','Pero, sobre todo, un año de trabajo, de apoyo y de compañerismo.','Pero, sobre todo, un año de trabajo, de apoyo, y de compañerismo.',1.12),
# 7 feliz 2027
('o3','olivero','A ver si este año vamos todos al mismo ritmo.','A ver si este año vamos todos al mismo ritmo.',1.18),
('p4','pepe','Mientras no me pidáis que espere...','Mientras no me pidáis que espere.',1.16),
('r9','riano','Y que los oficios vengan bien hechos, por favor.','Y que los oficios vengan bien hechos, por favor.',1.20),
('f2','pozuelo','Eso sí que sería un milagro de Año Nuevo.','Eso sí que sería un milagro de Año Nuevo.',1.18),
('b6','bernal','Para 2027 ya tengo una inteligencia artificial que nos va a cambiar la vida.','Para dos mil veintisiete ya tengo una inteligencia artificial que nos va a cambiar la vida.',1.26),
('m10','matarin','Pues empieza por que nos felicite a todos.','Pues empieza por que nos felicite a todos.',1.18),
('m11','matarin','Ahora en serio. Quiero desearos a todos un feliz año. Gracias por vuestro trabajo, por vuestra ayuda y, sobre todo, por el compañerismo que tenemos.','Ahora en serio. Quiero desearos a todos un feliz año. Gracias por vuestro trabajo, por vuestra ayuda, y, sobre todo, por el compañerismo que tenemos.',1.14),
('m12','matarin','Porque al final, más allá de los empleos, los cometidos y los expedientes, lo importante es el equipo que formamos.','Porque al final, más allá de los empleos, los cometidos y los expedientes, lo importante es el equipo que formamos.',1.12),
]
VIVO={'r2':1.07,'r3':1.07,'m9':1.07,'m11':1.08,'m12':1.07,**{k:1.05 for k in('s1','m4','c2','a3','s4','x1','x2','x3','f1','p1')}}
L=[(k,q,a,b,round(v*VIVO.get(k,1.15),3)) for k,q,a,b,v in L]
FEL='¡Feliz dos mil veintisiete!'
QUI=['matarin','bernal','olivero','riano','sergio','pozuelo','bustos','pepe','maria','isaac','eli']
ROT=dict(matarin=('FCO. MATARÍN','TENIENTE CORONEL · JEFE DEL NEGOCIADO'),bernal=('PACO BERNAL','COMANDANTE · PROPIEDADES Y MEDIOAMBIENTE'),olivero=('JOSÉ OLIVERO','COMANDANTE · OBRAS Y MANTENIMIENTO'),riano=('ANTONIO RIAÑO','SUBTENIENTE · PROPIEDADES'),sergio=('SERGIO','SUBTENIENTE · PROPIEDADES'),pozuelo=('FRAN POZUELO','BRIGADA · OBRAS Y MANTENIMIENTO'),bustos=('CARLOS BUSTOS','BRIGADA · OBRAS Y MANTENIMIENTO'),pepe=('PEPE','CABO PRIMERO · EXPEDIENTES ZARPE'),maria=('MARÍA','CABO PRIMERO · PABELLONES'),isaac=('ISAAC','SOLDADO · OBRAS Y MANTENIMIENTO'),eli=('ELI','PERSONAL CIVIL · OBRAS Y MANTENIMIENTO'))
# mezcla de estilos base (0-4 mujeres, 5-9 hombres) y tamano de la voz
MEZ=dict(matarin=({7:1.},.965),bernal=({6:1.},.945),olivero=({8:1.},1.045),riano=({9:1.},1.05),sergio=({5:.55,7:.45},1.),pozuelo=({8:.5,5:.5},1.0),bustos=({6:.5,9:.5},1.11),pepe=({5:1.},.975),maria=({1:1.},1.),isaac=({5:.5,8:.5},1.12),eli=({3:1.},.97))
VOZ={q:(i,MEZ[q][1]) for i,q in enumerate(QUI)}
