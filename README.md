# Ruleta de Decisiones 🎡

Práctica de introducción a Python: un programa de terminal que recoge
opciones y elige una al azar con una animación de carga.

## Cómo empezar

1. Lee `enunciado/01_bloque_basico.md` y hazlo entero. Solo Python, sin librerías.
2. Cuando funcione, pasa a `enunciado/02_bloque_rich.md` y ponlo bonito.
3. Tu código va en `src/`.

Antes de tocar nada, lee `manual_git_alumno.md`: explica cómo trabajar con
este repositorio.

## Puesta en marcha

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install rich               # solo hace falta en el bloque 2
python src/ruleta.py
```

## Reglas del juego

- Trabaja siempre en tu propia rama, nunca directamente en `main`.
- Sube cambios a menudo, aunque estén a medias. Un commit por cada paso
  del enunciado que termines está bien.
- Los mensajes de commit, en presente y describiendo qué hace el cambio:
  `añade el bucle de opciones`, no `cambios` ni `asdf`.