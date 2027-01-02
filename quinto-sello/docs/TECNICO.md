# Documentación técnica

## Piezas del juego (`game/scripts/`)
| Archivo | Qué lleva |
|---|---|
| `juego.gd` | Arranque, pantallas, partidas guardadas, derrota, modo desafío, unión con la red |
| `mundo.gd` | El mapa en marcha: cámara, choques, golpes, puzles de sala, sucesos de red |
| `guion.gd` | Los 33 pasos de la historia, recados, premios, tiendas, puzles de pareja |
| `heroe.gd`, `bicho.gd`, `jefe.gd`, `gente.gd`, `cosa.gd`, `proy.gd` | Protagonistas, enemigos, jefes, vecinos, piezas y proyectiles |
| `dat.gd` | Tablas: personajes, 40 enemigos, 15 jefes, objetos, regiones. **Aquí se ajusta la dificultad** |
| `charla.gd`, `dlg.gd` | Conversaciones que surgen solas y escenas |
| `estudio.gd` | Grabar las voces de los cinco con el micro, limpiarlas y pasarlas de un móvil a otro |
| `snd.gd`, `voz.gd` | Música en tres capas, efectos con posición, ambiente, ecos, voces grabadas; micrófono |
| `vista.gd` | La escena en pantalla: cámara, hora del día, luces, lluvia, portada viva y ajuste automático de calidad |
| `mundo3.gd`, `m3.gd` | Ciudad y mazmorras en volumen: trozos que se cargan según andas, suelo, hierba, mobiliario. Lectura de modelos |
| `lapiz.gd` | Con lo que se dibuja todo lo que se mueve: figuras, objetos, chispas, estelas, aros, rótulos |
| `figurin.gd` | Los cinco en volumen para los menús |
| `shaders/` | Suelo, muros, figuras, hojas, hierba, chispas y el paso final de pantalla |
| `vida.gd` | La calle: tráfico, autobús, animales, patinetes. Es cosa de cada móvil: no viaja por la red |
| `cine.gd` | Escenas de la historia: planos, gestos y caras por frase (`PL`), y los dobles que actúan |
| `charla.gd` | Lo que se dicen los cinco según barrio, hora, tiempo y lo que acaban de hacer |
| `fiesta.gd` | Fechas señaladas: qué toca hoy, luces, puestos, procesión y cabalgata |
| `juegos.gd` | Carreras, futbito y escondite |
| `linea13.gd` | La persecución del autobús: por dónde va, qué ataque toca, vuelco y marcador |
| `coloso.gd` | El Faro: partes a las que se le puede dar, ataques, caída y salto desde las azoteas |
| `azotea.gd` | Subir a los tejados, saltar entre ellos y caer encima |
| `rotos.gd` | Lo que se rompe en la calle y cómo se arregla solo |
| `cabezon.gd` | Caras de cerca para diálogos y menús |
| `mini.gd` | Los juegos cortos de los locales y de los puestos |
| `arranque.gd` | Los primeros diez minutos: lo que se enseña, en qué orden y cuándo se da por sabido |
| `duo.gd` | Los diez ataques de dos en dos |
| `barrio.gd` | Horario de los vecinos y las tiendas, y cómo revive un barrio en calma |
| `mas.gd` | Pestaña MÁS: mejoras, reto del día (`RET`, `reto()`), armario, informe |
| `album.gd` | Cromos, sobres, repetidos y lo que se gana (`PRE`). Se guarda aparte, en `album.json` |
| `fotos.gd` | Modo foto: gestos, luces, marcos, captura y compartir |
| `informe.gd` | Informe de prueba. Solo escribe en el móvil |
| `net.gd`, `sig.gd` | Conexión de dos a cinco (ver `ONLINE.md`) |
| `hud.gd`, `menu.gd`, `mando.gd`, `t.gd` | Marcadores, menús, controles táctiles y letra propia |
| `robot.gd`, `jugador.gd` | Solo pruebas. No van en el APK |

La lógica sigue siendo plana, en píxeles de juego (16 por casilla): solo la vista es en volumen. Un punto (x, y) del juego está en (x/16, altura/16, y/16) de la escena. En la ciudad una casilla son 2 m en el centro. La cámara mira girada 27° en la calle (más lo que gire) y 16° en interiores, y `vis.a_mundo()` gira la palanca para que «arriba» sea arriba en pantalla; lo que viaja por la red va ya en coordenadas del mundo.

Los edificios no se tocan nunca: ni se bajan ni se abren. Para que no tapen al protagonista, `vista.gd` consulta el plano de alturas (`Mundo3.pende`) y primero sube la cámara (solo de 54° a 63° y despacio, `PIB` y `PIM`: si cambiara más, las fachadas se verían más cortas y parecería que se encogen); si no basta y en Ajustes está puesto «Girar la cámara: ella sola» (`cfg.gir==2`; de fábrica no, porque desorienta), mira la calle que viene y planea el giro entero antes de empezarlo (`_planea`): por cada paso del camino y cada uno de 24 rumbos, lo que cuesta no ver al protagonista y lo que cuesta marear a quien mira. Solo si está encajonado sube algo más. Mientras la palanca está echada se guarda el giro con el que se empezó a andar (`a_paso`), para que el camino no se tuerza. De fábrica (`gir==0`) el rumbo solo cambia con el botón GIRAR (45°; mantenido, `recto`), las postales entran por corte y no barriendo, la persecución de la 13 solo dobla en las esquinas (`linea13._mira`) y los juegos devuelven la cámara al rumbo que tenías (`presta`, `vuelve`). Si llevas un rato tapado, late el botón GIRAR. El mapa grande y el plano redondo se dibujan con el rumbo de la cámara y una flecha (`T.flecha`, `T.cono`) hacia donde mira el jugador. Lo que aun así queda detrás de una casa se pinta como silueta (`silueta.gdshader`): tú en dorado, los tuyos en turquesa, los bichos en rojo. En las mazmorras, donde las paredes son altas y cercanas, se mantiene el hueco alrededor del jugador.

La escena se dibuja a unas 280, 350 o 400 líneas según la calidad y se amplía en píxeles enteros. Las luces de farolas, hogueras y dones van en un plano de luz de 256×256 que consultan todos los materiales: así no cuestan más por haber muchas. Solo el sol da sombra de verdad. Los menús usan una base de 320×180. 60 pasos por segundo.

La segunda vuelta (`est.vuel`) usa, si existe, la escena `<nombre>_v` de `historia.txt` en vez de la normal.

Los enemigos de la calle viven en manchas (`_brota`, `hay_mancha` en `mundo.gd`): como mucho una por cada 40 casillas, nunca en la calzada. Duermen hasta que te acercas, atacan por turnos (`max_turnos`) y se cansan si te alejas. Solo hace daño el que ataca.

## De dónde sale cada cosa
Todo se puede volver a generar (Python 3 con numpy, scipy, Pillow, pyworld):
- **Ciudad**: `plano0.py` reúne el plano real (calles, edificios, costa, árboles) en `tools/geo/plano.json.gz`, que ya va hecho. `plano.py` lo pasa a casillas (1234×1761); `casas3.py` levanta las fachadas sobre cada solar; `centro3.py` tiene la ficha de cada modelo de casa (colores, balcones, pilastras, miradores, cenefa, remate, esquina), dice cuál lleva cada edificio con nombre y reparte los demás para que dos vecinas no repitan; `monum3.py` lleva los monumentos y las casas con nombre, modelados a partir de fotos; `ciudad3.py todo` escribe las dos ciudades y las postales, y `lugares3.py` (después) coloca vecinos, cofres y puertas comprobando que se llega. Después van `alturas.py` (la altura de los tejados casilla a casilla, `*_h.dat`) y `postales.py` (elige el lado despejado de cada sitio conocido); el orden es `ciudad3.py todo`, `alturas.py`, `postales.py`, `lugares3.py`. `geo.py`, `mapa.py`, `ciudad.py` y `lugares.py` son los de las versiones anteriores.
- **Sitios de las fiestas y los juegos**: después de rehacer la ciudad, `fiestas_sitios.py` (por dónde cuelgan las luces, recorrido de la procesión, huecos para puestos) y `paseo7.py` (recorrido de la Línea 13; siempre después del siguiente) y `juegos_sitios.py` (circuitos, campo, escondites). Los modelos de fiesta están en `fiestas3.py`.
- **Mazmorras**: `salas.py` (dibujo de cada sala y su solución) y `salones.py` (muebles y adornos). Después, `pruebas/saca_sol.py`.
- **Volumen**: las figuras se describen con formas suaves en `figuras.py`, `poses.py`, `fichas.py` y `gente2.py` (personas), `fauna.py` (40 enemigos), `jefes2.py` (15 jefes) y `animales.py`; `malla.py todo` las convierte en modelos con todos sus movimientos (`game/m3/`). `piezas3.py`: árboles, coches, muebles, piezas y objetos (con `props.py`, `enseres.py`, `objetos.py`, `patin.py`). `mundo3.py todo`: la ciudad, la otra ciudad, las mazmorras y las casas.
- **Pintura**: `texturas3.py` (suelos y muros a brochazos), `huecos3.py` (ventanas, puertas y rótulos), `bustos3.py` y `retratos3.py` (los 28 retratos), `logo3.py` (logotipo e iconos), `letra.py`. Todo dibujado por estos programas: no hay fotos ni imágenes de fuera.
- **Música**: `musica.py` (partituras) con `orquesta.py` (FluidSynth y el banco MuseScore General HQ, que hay que instalar aparte: paquete `musescore-general-soundfont-lossless`; ecos y volumen con `filtros.c`). Los temas de barrio y mazmorra llevan tres capas a la vez: acompañamiento, melodía y peligro.
- **Efectos y voces**: `efectos.py`, `voces.py`. **Textos**: `textos/*.txt` → `textos.py`.

## Generar el APK
`bash tools/export.sh` (Godot 4.7.2 con plantillas de Android, `keytool`, `zipalign`, `apksigner`). La clave de firma se crea en `build/` la primera vez. **Guárdala**: sin ella no se puede actualizar el juego en un móvil que ya lo tenga. No se sube al repositorio.

## Pruebas
`bash pruebas/pruebas.sh todo`. El robot juega la historia, los recados, los sitios secretos y el modo con dos, tres y cinco copias, cortes de cobertura y mala conexión. Para una prueba suelta:

`bash pruebas/apk.sh`, después de `tools/export.sh`: saca el juego de dentro del APK y lo hace jugar. Caza lo que se queda fuera al empaquetar (ojo: los `mapa/*_t.dat` no viajan).
`godot --headless --path game --fixed-fps 60 -- --limpio --robot=historia --rapido --desde=9 --hasta=10 --heroe=nacho`

## Habla melillense
`textos/diccionario.txt` marca cada entrada: `A` cosas que se dicen en Melilla, `B` jerga joven, `C` palabras amazigh y del dariya, `D` expresiones de la pandilla (del encargo). Lo que no se ha podido confirmar en fuentes lo dice la propia entrada. Las palabras de origen amazigh o dariya deben revisarlas personas que hablen esas lenguas antes de publicar el juego.

## Licencias
- Motor Godot 4 (MIT).
- Planta de la ciudad: datos de Overture Maps Foundation y colaboradores de OpenStreetMap, licencia ODbL. Si se publica el juego hay que mantener esta mención (está en los créditos).
- Instrumentos: banco MuseScore General HQ (MIT, con partes CC0; ver `LICENCIA-MuseScore_General.txt`). La música es original.
- Letras: Jersey 20 y Bungee (SIL Open Font License; los textos van en `game/fonts/`).
- Voces sintéticas: modelo Kokoro 82M (Apache 2.0, hexgrad) y el analizador de pronunciación eSpeak NG solo como herramienta al generarlas. El timbre, el tono y la ronquera de cada personaje los pone `voces.py`. El tono de los cinco está ajustado con las medidas de una grabación de quien encargó el juego, hecha para esto; la grabación no está en el repositorio.
