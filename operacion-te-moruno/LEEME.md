# Melilla: Operación Té Moruno

Beat 'em up 2D para Android. Cinco amigos quieren tomarse un té; Hassan no quiere que lleguen.

- **Instalar:** copia `OperacionTeMoruno.apk` al móvil, ábrelo y acepta "instalar aplicaciones desconocidas". Android 7 o posterior, 64 bits.
- **Tocar:** palanca a la izquierda (dos toques = correr) y botones a la derecha. AGARRAR sirve para coger objetos, agarrar y lanzar rivales y levantar amigos. BLOQUEO justo al recibir el golpe = contraataque.
- **Mando Bluetooth:** X golpe, Y fuerte, A salto, B esquiva, LB bloqueo, RB agarrar, RT especial, LT ataque en equipo, START pausa.

## Carpetas
- `game/`: proyecto de Godot 4.7 (abrir `game/project.godot`). Todo el contenido del juego (golpes, rivales, oleadas, diálogos) está en `game/scripts/data.gd`.
- `tools/`: programas que generan los dibujos, la música y los sonidos, y `export.sh`, que hace el APK firmado.
- `build/`: APK y clave de firma (`temoruno.keystore`). La clave no se sube a git: guárdala, hace falta para publicar actualizaciones.

## Pruebas
```
godot --headless --fixed-fps 60 --path game -- --bot --phase=3 --hero=rubio   # un bot juega la fase 3
godot --headless --fixed-fps 60 --path game -- --ctl                          # controles, menús y guardado
godot --headless --fixed-fps 60 --path game -- --mem --bot                    # memoria
```

## Licencias
Godot (MIT) · MakeHuman (modelos CC0) · capturas de movimiento CMU Graphics Lab · FluidR3 GM (MIT) · Bangers, Oswald y Lobster (OFL). Música, dibujos, personajes y diálogos hechos para este juego.
