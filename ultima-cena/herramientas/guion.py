"""Guion de LA ULTIMA CENA DEL 2026. Cada frase: clave, quien, texto que se rotula, texto que lee la voz, velocidad."""
L=[
('f1','fran','Bueno, señores... otro año que hemos sobrevivido. Que ya tiene mérito con el personal que tengo delante.','Bueno, señores... ¡otro año que hemos sobrevivido! Que ya tiene mérito, con el personal que tengo delante.',1.12),
('p1','jose','Weio, Joaquín, ¿tú has venío a cenar o a dejar sin comida a media Melilla?','¡Weio, Joaquín! ¿Tú has venío a cenar, o a dejar sin comida a media Melilla?',1.18),
('q1','joaquin','¿Qué dises? Tú llevas comiendo desde que Franco era corneta.','¿Qué dises? ¡Tú llevas comiendo desde que Franco era corneta!',1.15),
('r1','joserra','Dejad de hablar, que entre los dos no juntáis una neurona.','Dejad de hablar, que entre los dos no juntáis una neurona.',1.12),
('n1','nacho','Están ganso... Yo no sé quién ha juntao a esta gente.','Están ganso... Yo no sé quién ha juntao a esta gente.',1.10),
('f2','fran','Joserra, tú este año has envejecío diez años. Tienes más arrugas que una pasa.','Joserra, tú este año has envejecío diez años. ¡Tienes más arrugas que una pasa!',1.18),
('r2','joserra','Y tú tienes menos pelo que una bombilla, no me toques los cojones.','¡Y tú tienes menos pelo que una bombilla! ¡No me toques los cojones!',1.15),
('p2','jose','¡Que os calléis ya! ¡Que no se puede cenar con vosotros!','¡Que os calléis ya! ¡Que no se puede cenar con vosotros!',1.15),
('n2','nacho','Míralo, el policía de la mesa. Te piso la cabesa, weio.','Míralo, el policía de la mesa. ¡Te piso la cabesa, weio!',1.12),
('q2','joaquin','Este año voy a cambiar de amigos.','Este año voy a cambiar de amigos.',1.12),
('f3','fran','No te preocupes, que tampoco te quiere nadie.','No te preocupes, que tampoco te quiere nadie.',1.10),
('q3','joaquin','A ver, coño, que quiero decir unas palabras.','¡A ver, coño, que quiero decir unas palabras!',1.12),
('n3','nacho','¡Que vienen curvas!','¡Que vienen curvas!',1.05),
('q4','joaquin','Este año me he propuesto ser mejor persona.','Este año... me he propuesto ser mejor persona.',1.05),
('r3','joserra','Pues empieza por dejar de ser tú.','Pues empieza por dejar de ser tú.',1.08),
('f4','fran','Eso no lo arregla ni un milagro de Navidad.','¡Eso no lo arregla ni un milagro de Navidad!',1.12),
('p3a','jose','Sois unos desgraciaos...','Sois unos desgraciaos...',1.02),
('p3b','jose','Pero qué bien me lo paso con vosotros.','Pero qué bien me lo paso con vosotros.',1.02),
('f5','fran','Bueno, fuera de coña... Otro año que se nos va.','Bueno, fuera de coña... Otro año que se nos va.',1.0),
('n4','nacho','Con sus cosas buenas y sus cosas malas.','Con sus cosas buenas, y sus cosas malas.',1.0),
('r4','joserra','Y con nosotros igual de tontos que siempre.','Y con nosotros, igual de tontos que siempre.',1.02),
('q5','joaquin','Pero aquí seguimos, ¿no?','Pero aquí seguimos, ¿no?',.98),
('p4','jose','Y que no falte ninguno el año que viene.','Y que no falte ninguno el año que viene.',.98),
('f6','fran','Que tengamos salud, que no nos falte el trabajo y que sigamos dando guerra muchos años.','Que tengamos salud, que no nos falte el trabajo, ¡y que sigamos dando guerra muchos años!',1.08),
('r5','joserra','Y que nos sigamos aguantando, que ya es bastante.','Y que nos sigamos aguantando, que ya es bastante.',1.10),
('n5','nacho','¡Damos un rule en 2027, cabrones!','¡Damos un rule en dos mil veintisiete, cabrones!',1.10),
('p5','jose','Pero esta vez pagáis vosotros, que estoy harto de invitar.','Pero esta vez pagáis vosotros, que estoy harto de invitar.',1.15),
('q6','joaquin','¡Qué dises! ¡Si eres más agarrao que un chotis!','¡Qué dises! ¡Si eres más agarrao que un chotis!',1.12),
]
NUM=['¡Diez!','¡Nueve!','¡Ocho!','¡Siete!','¡Seis!','¡Cinco!','¡Cuatro!','¡Tres!','¡Dos!','¡Uno!']
FEL='¡Feliz dos mil veintisiete!'
# voz de base y cambio de tamano (muestreo): mas de 1 = mas agudo
VOZ=dict(fran=(7,.985),jose=(6,.95),joserra=(8,1.03),nacho=(9,.985),joaquin=(5,1.085))
QUI=['fran','jose','joserra','nacho','joaquin']
