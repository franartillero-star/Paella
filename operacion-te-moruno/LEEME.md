# Melilla: Operación Té Moruno

Beat 'em up 2D para Android. Cinco amigos quieren tomarse un té; Hassan no quiere que lleguen.

- **Instalar:** copia `OperacionTeMoruno.apk` al móvil, ábrelo y acepta "instalar aplicaciones desconocidas". Android 7 o posterior, 64 bits.
- **Tocar:** palanca a la izquierda (dos toques = correr) y botones a la derecha. AGARRAR sirve para coger objetos, agarrar y lanzar rivales y levantar amigos. BLOQUEO justo al recibir el golpe = contraataque.
- **Mando Bluetooth:** X golpe, Y fuerte, A salto, B esquiva, LB bloqueo, RB agarrar, RT especial, LT ataque en equipo, START pausa, BACK/SELECT micro.

## Jugar online (de 2 a 5)
Cada uno en su móvil y con la **misma versión** del juego. Solo salen los amigos que juegan, y la dificultad se ajusta a cuántos sois (a solas, un único personaje).
1. Uno pulsa JUGAR ONLINE > CREAR SALA y manda el código con ENVIAR POR WHATSAPP.
2. Los demás: JUGAR ONLINE, escriben el código, ENTRAR, y cada uno elige amigo.
3. Quien creó la sala elige fase y pulsa EMPEZAR. En móviles distintos conviene que la cree quien tenga mejor conexión.
- **Voz:** botón del micro (sala y partida). Apagado hasta que lo pulsas; se apaga al salir del juego. Mejor con auriculares.
- Si alguien se va o se queda sin red, su personaje desaparece (unos 15 s como mucho) y los demás siguen. Si se va quien creó la sala, se acaba la partida.
- Los móviles se conectan directamente entre sí. Para encontrarse usan servicios públicos gratuitos (EMQX, HiveMQ, Mosquitto y ntfy para el código; Google y Cloudflare para averiguar la dirección), a los que solo llegan mensajes cifrados con el código. La partida y la voz no pasan por ellos. La voz va cifrada; las posiciones y los controles, no.
- Si los dos móviles van con ciertos datos móviles puede no conectar: que al menos uno use wifi.

## Carpetas
- `game/`: proyecto de Godot 4.7 (abrir `game/project.godot`). Todo el contenido del juego (golpes, rivales, oleadas, diálogos) está en `game/scripts/data.gd`.
- `tools/`: programas que generan los dibujos, la música y los sonidos, y `export.sh`, que hace el APK firmado.
- `build/`: APK y clave de firma (`temoruno.keystore`). La clave no se sube a git: guárdala, hace falta para publicar actualizaciones.

## Pruebas
```
godot --headless --fixed-fps 60 --path game -- --bot --np=2 --phase=3 --hero=rubio   # dos bots juegan la fase 3
godot --headless --fixed-fps 60 --path game -- --ctl                          # controles, menús y guardado
godot --headless --fixed-fps 60 --path game -- --mem --bot                    # memoria
godot --headless --path game -- --uni --bot2                                  # voz, cifrado y diálogos según jugadores
godot --headless --path game -- --nethost=ABCDEF --n=2 --bot2 --nosave         # sala de prueba…
godot --headless --path game -- --netjoin=ABCDEF --bot2 --nosave               # …y un invitado (--lag=60 --loss=0.05 simula mala red)
```

## Licencias
Godot (MIT) · MakeHuman (modelos CC0) · capturas de movimiento CMU Graphics Lab · FluidR3 GM (MIT) · Bangers, Oswald y Lobster (OFL). Música, dibujos, personajes y diálogos hechos para este juego.
