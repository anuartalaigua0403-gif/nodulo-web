# Despliegue en Vercel + dominio somosnodulo.com

1. En Vercel: **Add New → Project → Import** este repositorio. Framework: *Other*. Build Command: vacío. Output Directory: `public` (ya definido en `vercel.json`). Deploy.
2. **Dominio:** Project → Settings → Domains → agregar `somosnodulo.com` y `www.somosnodulo.com`.
3. En el panel DNS del hosting donde está registrado el dominio:
   - `A` · `@` → `76.76.21.21`
   - `CNAME` · `www` → `cname.vercel-dns.com`
   (Vercel muestra los valores exactos para el proyecto; usa los que indique.)
4. Esperar la propagación (minutos a horas); Vercel emite el SSL automáticamente.
5. Cada `git push` a `main` redespliega solo.

## Lista de verificación posterior
Animaciones y transiciones, portafolio deslizante, selector ES/EN, precios, formulario → WhatsApp, favicon, `sitemap.xml`, `robots.txt`, página 404.
