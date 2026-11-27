# Mantenimiento

**Regenerar el sitio:** `python3 generator/build/build.py` (escribe en `public/`). Haz commit de `public/` junto con los cambios.

**Reactivar Tienda virtual / Dashboards:** quitar `tienda-virtual.html` / `dashboards.html` del conjunto `HIDDEN` en `generator/build/build.py`, volver a añadirlas al menú (`SOL`), a `ALL`, a los chips de `lead.html` y a la base de conocimiento de Nodo; en Precios, quitar `foco28` para ese bloque. El HTML original está en `hidden-pages/`.

**Añadir una web al portafolio:** imagen 16:9 a 1280×720 en `public/assets/img/portafolio/web-wNN-nombre.webp` y una fila nueva en la lista `PW` de `generator/build/pages_content.py`.

**Traducciones:** añadir la pareja español→inglés en `generator/i18n/translations.json`. Convenciones: números → `#`; encabezados con `<span>` usan `Texto <1>span</1>`.

**Precios:** el HTML base es `generator/v28/precios-oficial-v0.28.html`; los ajustes de foco están en `foco28()`.

**Pendientes:** datos legales con marcas `[...]` (dirección, ciudad, NIT) en las páginas legales; reemplazar el Login/Panel demo por uno real si se desea.

**Importante (Vercel):** el generador necesita Python con Pillow (`pip install pillow`) y NO se ejecuta en Vercel. Por eso `package.json` no tiene script `build`: Vercel solo publica `public/`. Regenera en tu computador y haz commit de `public/`.
