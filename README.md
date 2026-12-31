# Umbral

Demo web de una inmobiliaria ficticia de residencias en Buenos Aires. HTML, CSS y JavaScript puros, sin librerías ni compilación.

**Verla en tu compu:** abrí `docs/index.html` con doble clic.

## Publicarla con GitHub Pages

1. En el repositorio: **Settings > Pages**.
2. En **Source**, elegí **Deploy from a branch**.
3. Elegí la rama `main` y la carpeta `/docs`, y guardá.

Con el plan gratuito de GitHub, Pages necesita que el repositorio sea público. Las páginas llevan `noindex` para que no aparezcan en buscadores mientras sea una demo.

## Qué hay

- `docs/`: el sitio. Inicio, `residencias.html` con filtros, seis fichas, `vender.html` y las notas.
  - `assets/css`: `tokens.css` (marca), `base.css`, `components.css`, `sections.css`.
  - `assets/js`: `main.js` (menú, selección, filtros, formularios), `umbral.js` (escena de la puerta), `inicio.js` (búsqueda, puertas, hora, barrios).
- `fuentes/`: lo que genera el sitio. `sitio.py` escribe los HTML; el resto son las escenas de Blender.

## Cambios frecuentes

No edites los HTML a mano: cambiá `fuentes/sitio.py` y corré `python3 -B fuentes/sitio.py` (necesita Pillow).

- **WhatsApp:** variable `WA`, con código de país y solo dígitos.
- **Residencias:** diccionario `CASAS`.
- **Notas:** diccionario `NOTAS`.
- **Colores y letras:** `docs/assets/css/tokens.css`.
- **Imágenes:** `fuentes/render.sh carpeta` y después `python3 fuentes/optimizar.py carpeta` (necesitan el módulo `bpy` de Blender).

## Licencias

Tipografía Kumbh Sans, SIL Open Font License (`docs/assets/fonts/LICENCIA-KumbhSans.txt`). Las imágenes son renders propios.
