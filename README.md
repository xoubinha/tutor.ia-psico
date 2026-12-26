# Tutor.ia Psico

App para repasar Psicología: tarjetas con repetición espaciada, tests de 3 opciones y simulacros de examen, por asignatura y por tema.

Es una web estática: no necesita servidor propio, cuenta ni instalación de paquetes.

## Usarla en el ordenador

```sh
python3 -m http.server 8000
```

Y abre <http://localhost:8000>. Abrir `index.html` con doble clic no funciona, porque el navegador no deja cargar las preguntas así.

## Publicarla con GitHub Pages

En el repo: **Settings → Pages → Deploy from a branch → `main` y `/ (root)`**. Después se puede añadir a la pantalla de inicio del móvil y funciona sin conexión.

## Progreso

Se guarda en el navegador de cada dispositivo. Para pasarlo a otro, usa **Copia de seguridad del progreso**, al final de la pantalla Estudiar.

## Añadir o corregir preguntas

1. Edita `content/<asignatura>/<tema>.txt`. El formato está explicado en `scripts/build.py`.
2. Ejecuta `python3 scripts/build.py`, que comprueba el formato y genera `data/*.json`.

Añade las fichas nuevas al final de cada archivo: el progreso depende de su posición.

Para una asignatura nueva, crea su carpeta en `content/`, ponle prefijo en `scripts/build.py`, añade su archivo a `sw.js` y completa su entrada en `SUBJ`, dentro de `index.html`.

## Créditos

Tipografía [Figtree](https://github.com/erikdkennedy/figtree), con licencia SIL OFL (`assets/figtree-LICENSE.txt`).
