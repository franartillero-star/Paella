# Juego en pareja: cómo funciona y cómo desplegarlo

## No hay servidor que montar
Los dos móviles hablan directamente entre ellos (UDP). Solo necesitan un punto de encuentro para intercambiar direcciones, y para eso se usan servicios públicos y gratuitos.

1. **Código de sala**: seis caracteres. De él salen el identificador de la sala y la clave de cifrado; el código nunca se envía.
2. **Encuentro** (`sig.gd`): mensajes cortos y cifrados por MQTT (EMQX, HiveMQ, Mosquitto) y ntfy, todos a la vez. A la vez se busca al otro en la misma wifi.
3. **Conexión** (`net.gd`): se prueban red local, IPv6 e IPv4 con apertura de NAT (STUN de Google y Cloudflare). Gana el primer camino que conteste.
4. **Partida**: quien abre la sala lleva el mundo (enemigos, puzles, premios) y manda fotos del estado unas 20 veces por segundo; los sucesos importantes viajan con acuse de recibo y en orden. Cada uno mueve a su personaje sin esperar al otro.

Gasto medido: unos 2–5 KB por segundo sin voz.

## Cortes
- Hasta 8 s: no pasa nada, se sigue.
- Más de 8 s: quien abrió la sala continúa solo; el otro reintenta durante 90 s y al volver recibe la partida entera.
- Si uno cierra el juego, puede volver a entrar con el mismo código mientras la sala siga abierta.
- Si quien abrió la sala cierra, la partida acaba; los dos la tienen guardada y cualquiera puede abrir sala con SEGUIR.

## Voz
12 kHz, comprimida y cifrada con la clave de la sala. Apagada hasta que cada uno la enciende. No se graba nada.

## Límite conocido
Dos redes móviles con NAT muy estricto pueden no conectar entre sí. Con que uno use wifi suele bastar. Resolverlo siempre exige un repetidor (TURN), que es un servidor de pago y no se incluye.

## Montar un punto de encuentro propio (opcional)
Si algún día los servicios públicos fallan:
1. Instala Mosquitto en un servidor y activa WebSocket con certificado: `listener 8084`, `protocol websockets`, `certfile …`, `keyfile …`, `allow_anonymous true`.
2. Pon su dirección al principio de la lista `WS` de `game/scripts/sig.gd`: `wss://tu-dominio:8084/mqtt`.
3. Genera el APK de nuevo e instalad los dos la misma versión.
No guarda datos: solo reparte mensajes cifrados de unos segundos de vida.

## Clasificaciones
Las marcas de la Azotea del Tiempo y de la historia se guardan en cada móvil. No hay clasificación mundial.
