# Despliegue en Vercel + dominio somosnodulo.com

1. En Vercel: **Add New → Project → Import** este repositorio. Framework: *Other*. Build Command: vacío. Output Directory: `public` (ya definido en `vercel.json`). Deploy.
2. **Dominio:** Project → Settings → Domains → agregar `somosnodulo.com` y `www.somosnodulo.com`.
3. En el panel DNS del hosting donde está registrado el dominio:
   - `A` · `@` → `216.198.79.1` (valor que Vercel indicó para este proyecto el 2026-11-27)
   - Opcional: agregar también `www.somosnodulo.com` en Vercel y un `CNAME` · `www` → el valor que Vercel muestre.
   (Vercel muestra los valores exactos en Settings → Domains; usa siempre esos.)
4. Esperar la propagación (minutos a horas); Vercel emite el SSL automáticamente.
5. Cada `git push` a `main` redespliega solo.

## Lista de verificación posterior
Animaciones y transiciones, portafolio deslizante, selector ES/EN, precios, formulario → WhatsApp, favicon, `sitemap.xml`, `robots.txt`, página 404.

## Estado
Proyecto Vercel `nodulo-web` (cuenta Anuar Talaigua's projects), desplegado desde `main`: https://nodulo-web.vercel.app. Dominio `somosnodulo.com` agregado; pendiente solo el registro A en el DNS.
