# Arquitectura

**Sitio estático multipágina.** No hay framework ni paso de compilación en Vercel: se publica `public/`.

## Generador (`generator/build/`)
- `build.py` — orquesta todo: navegación (`SOL`, mega-menú), pie, `ALL` (listado de páginas), `HIDDEN` (páginas ocultas), widget Nodo, modal de contacto, SEO.
- `pages_content.py`, `pages_content2.py`, `pages_content3.py` — contenido de cada página. `pages_content2.py` incluye `wrap28()` (envuelve las páginas v0.28 con cabecera/pie nuevos) y `foco28()` (oculta Tienda virtual/Dashboard en Precios).
- `base.css`, `pages.css`, `nosotros.css` → `public/assets/nodulo.css`. `base.js` + `pages.js` → `public/assets/nodulo.js`.
- `seo.py` — títulos, descripciones, JSON-LD, sitemap, robots, llms.txt, 404. El dominio se cambia solo en `SITE`.
- `lead.html` — modal de contacto (envía a WhatsApp +57 301 128 8232).
- `nodo_llm.js` — respuestas del chat Nodo.
- `legal_adapt.py` — script de una sola vez que adaptó las páginas legales (ya aplicado en `generator/v28/`).

## Idioma
`generator/i18n/translations.json` (clave en español → texto en inglés) y `runtime.js`. Se compilan a `public/assets/i18n.js`. El idioma se guarda en `localStorage` (`nodLang`). El inglés es del lado del cliente (sin URLs `/en`).

## Animaciones y eventos
Reveal al hacer scroll, mega-menú, portafolio deslizante de dos filas (pausa por botón/hover, inclinación 3D), laptops con flotación y destello, widget Nodo, FAQ acordeón, pestañas de Precios, selector ES/EN. Respetan `prefers-reduced-motion`.

## Imágenes
`public/assets/img/` — logos, favicons, OG, `fotos/`, `portafolio/web-w01..w07-*.webp` (1280×720, 16:9).
