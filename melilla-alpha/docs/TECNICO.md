# Documentación técnica

## Motor de combate (`game/scripts/sim.gd`)
- 60 pasos por segundo, solo números enteros (1 px = 256 unidades). Todo el estado cabe en un `PackedInt32Array`: guardar es duplicarlo y comprobar es calcular su `hash`.
- Los luchadores son tablas (`game/chars/<id>.json`): cuadros, cajas de golpe, cancelaciones, proyectiles. Se generan con `tools/bake.py` a partir de `moves.py`; el ajuste de daño está en `tools/equilibrio.json`.
- `fight.gd` convierte los sucesos en imagen, sonido y vibración. `ai.gd` tiene seis niveles y rasgos por personaje.

## En línea
- `net.gd`: UDP directo entre móviles. Red local por difusión; por internet, STUN y apertura de NAT. Paquetes propios con reenvío para los mensajes importantes.
- `sig.gd`: punto de encuentro. Servicios públicos MQTT (EMQX, HiveMQ, Mosquitto) y ntfy; solo pasan mensajes cortos y cifrados para que los móviles se encuentren.
- `roll.gd`: rollback. Cada móvil calcula todo el combate y manda solo botones. Hasta 9 cuadros de marcha atrás, retardo de entrada de 1 a 4 según el ping, y espera si uno se adelanta.
- Seguridad: se compara el `hash` del estado cada 60 cuadros; si no coincide, el combate se anula. Al conectar se comprueba que las tablas de los dos sean iguales. Los datos del rival se validan.
- Cortes: aguanta 15 s sin señal y admite cambio de wifi a datos. Si no vuelve, gana quien se queda. Cerrar el juego en una igualada cuenta como derrota.
- `voz.gd`: voz cifrada de 12 kHz, apagada por defecto.
- Límite conocido: dos redes móviles con NAT estricto pueden no conectar. Haría falta un repetidor (TURN), que no se incluye.

## Generar el APK
`bash tools/export.sh` (Godot 4.7.2 con plantillas de Android, `apksigner`, `zipalign`). La clave de firma se crea en `build/` la primera vez. **Guárdala**: sin ella no se puede actualizar el juego en un móvil que ya lo tenga. No se sube al repositorio.

## Pruebas
Con `godot --headless --path game -- …`:
- `--limpio --robot=<id> --todo` (y `--fixed-fps 60` antes de `--`): recorre el arcade entero.
- `--net=host --code=ABCDEF` y `--net=join --code=ABCDEF`, con `--lag=ms --loss=0.05 --corto`: dos copias se enfrentan e imprimen el `hash` final.
- `python3 server/prueba.py`: servidor.

## Licencias
Godot (MIT). Letras: Press Start 2P, Silkscreen, Bungee y Jersey 10 (OFL, textos en `game/fonts/`). Voces generadas con SVOX Pico (Apache 2.0) y transformadas con WORLD. Música original interpretada con el banco FluidR3 (MIT).
