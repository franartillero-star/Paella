# MELILLA A GUANTAZOS

Juego de lucha 2D uno contra uno para Android. Es un juego original: nombre, personajes, golpes, escenarios, marcador, música y voces son propios. Solo toma el aire general de las recreativas de lucha de los 90.

## Instalar en el móvil
1. Pasa `MelillaAGuantazos.apk` al móvil y ábrelo.
2. Android pedirá permiso para «instalar aplicaciones desconocidas». Acéptalo para la aplicación desde la que lo abres.
3. Necesita Android 7 o posterior y un procesador de 64 bits (arm64).
4. El micrófono solo se pide si activas la voz en una sala.

Para jugar en línea, los dos móviles deben tener la misma versión.

## Cómo se juega
- Izquierda: cruceta. Dos toques adelante, carrera; dos atrás, salto atrás. Andar hacia atrás también bloquea.
- Botones: PUÑO, PUÑO+, PATADA, PATADA+, ESPECIAL, SÚPER, BLOQUEO y AGARRE. Se recolocan en Opciones.
- ESPECIAL cambia con abajo, atrás o adelante. SÚPER gasta HERVOR: solo (nivel 1), adelante (nivel 2), abajo (definitivo).
- La lista de golpes de cada luchador está en el menú de pausa (toca el reloj).
- Funciona con mandos Bluetooth. Dos jugadores en un móvil: uno en pantalla y otro con mando, o dos mandos.

## Modos
Arcade (ocho etapas, una de ellas doble, con historia y final por personaje), versus, en línea, entrenamiento, galería. Don Evaristo se desbloquea al terminar el arcade.

## Carpetas
- `game/` proyecto de Godot 4.7: código, gráficos, música y sonidos.
- `tools/` programas que generan los gráficos, la música, las voces y el APK.
- `server/` servidor de ranking mundial y sus pruebas.
- `docs/TECNICO.md` y `docs/SERVIDOR.md`.
