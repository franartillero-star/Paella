# Operación: Sobrevivir a 2026

Corto de animación de 2 minutos y 40 segundos para felicitar el año 2027 al Negociado de Infraestructura (SUIGE 2 — Sevilla).
La película terminada se genera en `build/` (no se guarda en el repositorio porque pesa mucho).

## Cómo está hecha

Todo se dibuja y se compone por programa: no hay imágenes, voces grabadas ni música de terceros.

| Archivo (`herramientas/`) | Qué hace |
|---|---|
| `guion.py` | Las 49 frases, los once personajes, sus voces y sus rótulos |
| `voces.py`, `oido.py`, `tiempos.py` | Crea las voces sintéticas, comprueba que se entienden y monta el ritmo |
| `fichas11.py`, `actores.py` | Aspecto y cuerpo de cada personaje |
| `pinturas.py`, `plato.py` | Sevilla, el pasillo, la oficina y la fiesta |
| `reparto.py`, `direccion.py`, `actuacion.py` | Quién está dónde, a quién mira, qué hace y cómo mueve la boca |
| `planos.py`, `camara.py`, `cine.cpp` | Los 86 planos y el motor que los dibuja |
| `imagen.py`, `rodaje.py` | Atrezo, fuegos artificiales, confeti, desenfoque y rodaje de los 3.840 fotogramas |
| `banda.py`, `sonido.py` | Música original en tres etapas, efectos y mezcla |
| `master.py`, `revisa.py`, `oye_mezcla.py` | Títulos, montaje en 4K y control de calidad |

Usa los instrumentos y la tipografía de `../quinto-sello/`.

No aparecen escudos, insignias ni emblemas oficiales, ni datos o documentos reales.
