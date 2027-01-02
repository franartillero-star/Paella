# Servidor de ranking mundial

El juego en línea (salas, rival al azar, igualadas) **no lo necesita**. Solo hace falta para la tabla mundial. Ahora mismo no hay ninguno en marcha y el juego lo dice.

## Ponerlo en marcha
Hace falta un ordenador siempre encendido con Python 3.9 o posterior y un dominio con HTTPS.

    python3 servidor.py --escucha 127.0.0.1 --puerto 8080 --datos /var/lib/guantazos/ranking.db

Servicio de systemd (`/etc/systemd/system/guantazos.service`):

    [Unit]
    After=network.target
    [Service]
    DynamicUser=yes
    StateDirectory=guantazos
    ExecStart=/usr/bin/python3 /opt/guantazos/servidor.py --escucha 127.0.0.1 --puerto 8080 --datos /var/lib/guantazos/ranking.db
    Restart=always
    [Install]
    WantedBy=multi-user.target

Delante, un proxy con HTTPS. Con Caddy basta:

    ranking.tudominio.es {
        reverse_proxy 127.0.0.1:8080 {
            header_up X-Real-IP {remote_host}
        }
    }

No lo expongas sin proxy: `X-Real-IP` se da por buena.

## Conectar el juego
En el móvil: En línea > Ranking mundial > Servidor…, y escribir `https://ranking.tudominio.es`. Para que venga puesto, cambia `SRV` en `game/scripts/g.gd` y genera el APK.

## Qué comprueba
Un combate puntúa solo si los dos lo anunciaron y cuentan lo mismo. Si uno desaparece, a los tres minutos vale lo que dice el que se quedó. Repetir contra la misma persona da cada vez menos puntos. No vuelve a simular el combate: dos personas compinchadas podrían acordar resultados.

## Mantenimiento
- Copia de seguridad: `sqlite3 ranking.db ".backup copia.db"`.
- Estado: `GET /salud`. Tabla: `GET /ranking?n=50`.
- Guarda nombre elegido, puntos y un identificador aleatorio. Ningún dato personal.
