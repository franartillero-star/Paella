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
| `snd.gd`, `voz.gd` | Música en dos capas, efectos, voces grabadas; micrófono |
| `net.gd`, `sig.gd` | Conexión en pareja (ver `ONLINE.md`) |
| `hud.gd`, `menu.gd`, `mando.gd`, `t.gd` | Marcadores, menús, controles táctiles y letra propia |
| `robot.gd`, `jugador.gd` | Solo pruebas. No van en el APK |

Imagen interna de 320×180 (se ensancha según el móvil) ampliada por números enteros. 60 pasos por segundo.

## De dónde sale cada cosa
Todo se puede volver a generar (Python 3 con numpy, scipy, Pillow, pyworld):
- **Mapa**: `geo.py` descarga los datos abiertos (hacen falta internet y las bibliotecas `pyarrow` y `shapely`) y `mapa.py` los convierte: ya van hechos en `tools/geo/`, así que se puede empezar en `mundo.py`. Parten de la planta real de Melilla en casillas de 6 m; `mundo.py` levanta las dos ciudades (470×900 casillas); `lugares.py` coloca vecinos, cofres y puertas comprobando que se llega.
- **Mazmorras**: `salas.py` (dibujo de cada sala y su solución) → `mazmo.py`. Después, `pruebas/saca_sol.py`.
- **Gráficos**: `arte.py`, `casas.py`, `gente.py`, `bichos.py`, `cosas.py`, `letra.py`, `logo.py`.
- **Música**: `musica.py` (partituras) con `banda.py` (instrumentos). Los temas de ciudad y mazmorra llevan una segunda capa de percusión que entra con el peligro.
- **Efectos y voces**: `sfx.py`, `voces.py`. **Textos**: `textos/*.txt` → `textos.py`.

## Generar el APK
`bash tools/export.sh` (Godot 4.7.2 con plantillas de Android, `keytool`, `zipalign`, `apksigner`). La clave de firma se crea en `build/` la primera vez. **Guárdala**: sin ella no se puede actualizar el juego en un móvil que ya lo tenga. No se sube al repositorio.

## Pruebas
`bash pruebas/pruebas.sh todo`. El robot juega la historia, los recados, los sitios secretos y el modo en pareja con dos copias, cortes de cobertura y mala conexión. Para una prueba suelta:
`godot --headless --path game --fixed-fps 60 -- --limpio --robot=historia --rapido --desde=9 --hasta=10 --heroe=nacho`

## Habla melillense
`textos/diccionario.txt` marca cada entrada: `A` cosas que se dicen en Melilla, `B` jerga joven, `C` palabras amazigh y del dariya, `D` expresiones de la pandilla (del encargo). Lo que no se ha podido confirmar en fuentes lo dice la propia entrada. Las palabras de origen amazigh o dariya deben revisarlas personas que hablen esas lenguas antes de publicar el juego.

## Licencias
- Motor Godot 4 (MIT).
- Planta de la ciudad: datos de Overture Maps Foundation y colaboradores de OpenStreetMap, licencia ODbL. Si se publica el juego hay que mantener esta mención (está en los créditos).
- Instrumentos: banco FluidR3 GM (MIT). La música es original.
- Voces sintéticas: Piper con la voz «carlfm» (dominio público) y SVOX Pico (Apache 2.0), transformadas con WORLD.
