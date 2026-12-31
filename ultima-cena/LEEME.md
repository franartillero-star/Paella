# La Última Cena del 2026

Cortometraje de 2:30 con los cinco protagonistas de *Melilla: Las Crónicas del Quinto Sello*. Todo se genera con los programas de `herramientas/`; el vídeo terminado no se guarda aquí porque pesa demasiado.

## Cómo se hace

| Paso | Programa | Qué hace |
|---|---|---|
| 1 | `guion.py` | El guion literal y la voz de cada uno |
| 2 | `voces.py`, `oido.py`, `tiempos.py` | Graba las tomas, las comprueba y elige las mejores con su minuto exacto |
| 3 | `actores.py`, `plato.py`, `cine.cpp`, `camara.py` | Los cinco actores (mismos modelos que el juego), el comedor y la cámara |
| 4 | `direccion.py`, `actuacion.py`, `planos.py` | Miradas, gestos, caras y lista de planos |
| 5 | `imagen.py`, `rodaje.py` | Tele, fuegos, confeti, desenfoque; dibuja los 3.600 fotogramas |
| 6 | `banda.py`, `sonido.py` | Música original, efectos y mezcla |
| 7 | `master.py` | Letreros, montaje a 4K y MP4 |
| Revisión | `revisa.py` (el MP4 terminado), `hojas.py`, `tira.py`, `repasa.py`, `labios.py`, `mide.py`, `oye_mezcla.py` | Muestras de imagen, saltos de manos, labios, volumen e inteligibilidad |

`CENA` indica la carpeta de trabajo y `PROC` cuántos procesos a la vez.

## Materiales de terceros

- Voces sintéticas: Supertonic 3 (pesos OpenRAIL-M, código MIT). Ninguna imita a una persona real.
- Comprobación de voces: Whisper small (MIT).
- Instrumentos: MuseScore General HQ (MIT). La composición es original.
- Letra de los rótulos: Bungee (OFL).
