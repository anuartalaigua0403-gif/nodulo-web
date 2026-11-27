# Nódulo Ecosistema Digital · Sitio web

Sitio oficial de **Nódulo** (https://somosnodulo.com): 17 páginas estáticas en español con selector de inglés, chat "Nodo", formulario de contacto por WhatsApp, portafolio animado de webs, precios y páginas legales.

- **Publicación:** carpeta `public/` (HTML/CSS/JS estáticos, sin dependencias). Vercel la sirve tal cual (`vercel.json`).
- **Código fuente editable:** `generator/` (Python) genera `public/` — ver `docs/MANTENIMIENTO.md`.
- **Marca:** `brand/` — logos, manual de marca, colores, tipografía.
- **Manuales:** `docs/`.

## Inicio rápido

```bash
python3 generator/build/build.py     # regenera public/ desde el código fuente
python3 -m http.server 8080 --directory public   # vista previa en http://localhost:8080
```

## Estructura

```
public/            sitio listo para publicar (páginas, assets/, sitemap, robots, llms.txt)
hidden-pages/      Tienda virtual y Dashboards: ocultas en esta fase, conservadas para reactivar
generator/build/   generador de páginas, CSS/JS base, SEO, widget Nodo
generator/i18n/    traducciones ES→EN y motor de idioma
generator/v28/     páginas v0.28 originales (Precios, FAQ, Aplica, legales, login, panel)
brand/             logos, manuales PDF, brochures, tokens de color y tipografía
docs/              arquitectura, marca, despliegue, mantenimiento, SEO
vercel.json        configuración de Vercel (salida `public`, cabeceras, redirecciones)
```

## Páginas

Inicio · Páginas webs para emprendedores y empresas (con portafolio) · Nódulo Conversa · Agentes de IA · Flujos y procesos · Soluciones a medida · Oficina Virtual 3D · Academia · Precios · Nosotros · FAQ · Aplica a tu negocio · Términos · Tratamiento de datos · Cookies · Aviso legal · Login/Panel (demo) · 404.

## Notas

- El chat Nodo responde con una base de conocimiento local. La IA generativa solo funciona dentro de Claude (artefacto publicado); en somosnodulo.com usa la base local.
- El Login/Panel es una demostración visual (sin backend).
- Datos pendientes de completar en las páginas legales: ver marcas `[...]` y `docs/MANTENIMIENTO.md`.
