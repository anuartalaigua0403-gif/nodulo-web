# Nódulo · SEO maestro, crecimiento orgánico y búsqueda con IA
Versión 2.0 · 19 de noviembre de 2026 · Aplica al prototipo v0.5 (20 páginas). Reemplaza a `SEO-ESTRATEGIA.md` (v1.0, prototipo v0.20, dominio provisional nodulo.co).

Convención de este documento: **[Verificado]** = comprobado en el sitio o en una búsqueda real hecha hoy · **[Estimación]** = criterio profesional sin dato medido · **[Hipótesis]** = por validar con Search Console. No hay cifras de volumen de búsqueda: no se tuvo acceso a una herramienta de keywords y no se inventaron.

---
## A. Resumen ejecutivo
El sitio tenía buena base de contenido y estructura (un H1 por página, buena jerarquía de títulos, imágenes con ALT, diseño sin desbordes), pero casi nada de infraestructura SEO en las 11 páginas nuevas: sin canonical, sin Open Graph, sin datos estructurados, sin robots, sin sitemap, con la imagen para compartir y el favicon apuntando a archivos que no existían, y con el dominio provisional `nodulo.co` en las 8 páginas heredadas de la v0.28.

Se implementó toda la capa técnica sobre el dominio oficial previsto **https://somosnodulo.com**, sin tocar diseño, textos de marca ni funcionalidades. Lo que falta no es código: es publicar el dominio, dar de alta Search Console y Bing, crear contenido útil (recursos) y reputación externa. El posicionamiento orgánico se construye en meses y **nada de lo hecho garantiza posiciones ni menciones en buscadores con IA**.

## B. Estado inicial (hallazgos)
| # | Hallazgo | Prioridad |
|---|---|---|
| 1 | 11 de 20 páginas sin canonical, sin Open Graph/Twitter, sin JSON-LD y sin directiva robots | P0 |
| 2 | No existían `sitemap.xml`, `robots.txt` ni página 404 | P0 |
| 3 | Las metas de las páginas v0.28 apuntaban a `www.nodulo.co` y a `og-nodulo.png`, `logo-nodulo.png` y `favicon.svg`, archivos que no están en el sitio | P0 |
| 4 | 9 páginas sin la etiqueta semántica `<main>` | P1 |
| 5 | Títulos y descripciones débiles en las páginas nuevas (p. ej. «Dashboards · Nódulo», descripción de 35 caracteres en Tienda virtual); `lang="es"` sin país | P1 |
| 6 | Imágenes de fotos sin `width`/`height`, la mayoría sin `loading` ni prioridad en la imagen principal | P1 |
| 7 | El inglés se genera en el navegador con JavaScript: Google no lo indexa como páginas separadas | Decisión |
| 8 | «Aplica a tu negocio» arma casi todo su contenido con JavaScript; el HTML inicial tiene ~240 palabras y encabezados vacíos | P2 |
| 9 | `i18n.js` pesa 323 KB (102 KB comprimido) y se carga en todas las páginas aunque el visitante esté en español | P3 |
| 10 | La intro animada del inicio retrasa el elemento más grande de pantalla: 3,6 s en móvil en laboratorio | P3 (decisión de diseño) |
| 11 | La carpeta `nodo-api/` (ejemplo de servidor del chat) viajaba dentro del sitio | P1 — **resuelto**: se entrega aparte como `nodo-chat.js` |

## C. Mejoras implementadas
Todo está en el generador del sitio, para que sobreviva a cada reconstrucción.
- `build/seo.py` (nuevo): título, descripción, canonical, robots, Open Graph, Twitter, JSON-LD, favicons, `<main>`, atributos de imágenes, `sitemap.xml`, `robots.txt`, `llms.txt` y `404.html`.
- `build/build.py`: llama a la capa SEO al final de cada construcción.
- `assets/img/og-nodulo.png` (1200×630, con el logo oficial y el lema) y `favicon-32/180/512.png` (a partir del isotipo oficial).
- `lead.html`: eventos de medición `whatsapp_lead_open` y `whatsapp_lead_submit` (sin nombre ni teléfono del visitante).
- Traducciones al inglés de los nuevos títulos y descripciones (solo se ven cuando el visitante cambia a inglés).
- No se modificó la página Precios (solo su cabecera técnica), ni ningún texto visible, ni el diseño.

## D. Metadata por página
Dominio base: https://somosnodulo.com · Todas son `index, follow` salvo login y panel (`noindex, nofollow`).

| URL | Title | Meta description | Keyword principal | Intención |
|---|---|---|---|---|
| `/` | Nódulo \| Agentes de IA y automatización para empresas | Presencia digital, automatización y agentes de IA para negocios en Colombia. Lo repetitivo, lo automatizamos; lo extraordinario, lo hace tu gente. | agentes de IA para empresas / automatización empresarial | Comercial y navegacional |
| `/agentes-ia.html` | Agentes de IA para empresas \| Atención, ventas y citas | Agentes de IA entrenados con la información de tu negocio: atienden, agendan, cotizan y hacen seguimiento 24/7, con supervisión humana y paso a un asesor. | agentes de IA para empresas | Comercial / transaccional |
| `/nodulo-conversa.html` | Automatización de WhatsApp para empresas \| Nódulo Conversa | Bandeja unificada de WhatsApp, Instagram, Facebook y correo: cada conversación llega a la persona correcta y lo repetitivo se automatiza. | automatización de WhatsApp para empresas | Comercial |
| `/flujos-y-procesos.html` | Automatización de procesos empresariales \| Nódulo | Mapeamos cómo opera tu negocio y diseñamos flujos automáticos de punta a punta: agenda, seguimiento, reportes y más, cada paso con su responsable y su regla. | automatización de procesos empresariales | Comercial |
| `/landing-y-web.html` | Páginas web y landing pages para empresas \| Nódulo | Páginas web y landing pages que explican lo que haces, generan confianza y convierten cada visita en una conversación por WhatsApp. | páginas web para empresas / landing page | Comercial |
| `/tienda-virtual.html` | Tienda virtual para vender en línea \| Nódulo | Tienda virtual con pagos seguros, gestión de pedidos y automatización de marketing para vender, cobrar y fidelizar clientes en línea. | tienda virtual | Comercial / transaccional |
| `/dashboards.html` | Dashboards personalizados para empresas \| Nódulo | Dashboards que conectan la información de tu negocio y muestran tus indicadores clave en una sola pantalla, con actualización diaria y sin reportes a mano. | dashboard para empresas | Comercial |
| `/soluciones-a-medida.html` | Software a medida e integraciones para empresas \| Nódulo | Cuando ninguna herramienta se ajusta, diseñamos contigo software, módulos, integraciones y tableros hechos para la operación de tu negocio. | software a medida para empresas | Comercial |
| `/aplica.html` | IA y automatización por sector: ejemplos en vivo \| Nódulo | (la existente) | IA y automatización por sector | Informativa / comercial |
| `/precios.html` | Precios de páginas web, agentes de IA y CRM \| Nódulo | (la existente) | precio de páginas web / agentes de IA | Comercial / transaccional |
| `/faq.html` | Preguntas frecuentes: IA, webs y automatización \| Nódulo | (la existente) | preguntas sobre agentes de IA | Informativa |
| `/nosotros.html` | Nosotros: el equipo detrás de Nódulo | Conoce la misión, la visión y al equipo de Nódulo Ecosistema Digital, que lleva la IA a las pymes para que tu gente se enfoque en lo importante. | Nódulo Ecosistema Digital (marca) | Navegacional y de confianza |
| `/oficina-virtual-3d.html` | Oficina Virtual 3D con empleados de IA \| Próximamente | Vista previa de la Oficina Virtual 3D de Nódulo: un espacio donde verás a tus empleados de IA trabajar bajo supervisión humana. Lanzamiento en 2027. | oficina virtual con agentes de IA | Informativa (lista de espera) |
| `/academia.html` | Academia Nódulo: cursos de IA para negocios \| 2027 | Cursos, ebooks, videos y diplomados virtuales para usar la inteligencia artificial en tu negocio. Lanzamiento estimado: marzo de 2027. | cursos de inteligencia artificial para negocios | Informativa (lista de espera) |
| Legales (aviso-legal, terminos, datos, cookies) | los existentes | los existentes | — | Legal |
| `login.html`, `panel.html` | — | — | — | Privadas, `noindex` |

Verificado: ningún título repetido, todos ≤ 58 caracteres, todas las descripciones de páginas indexables entre 73 y 157 caracteres.

## E. SEO técnico
| Elemento | Estado |
|---|---|
| Canonical | Una por página indexable, a la URL absoluta con `somosnodulo.com`. Coincide con el sitemap. **[Verificado]** |
| Robots | Meta robots en todas las páginas. `login` y `panel` con `noindex`. `robots.txt` permite todo y apunta al sitemap; no bloquea login/panel para que Google pueda leer su `noindex`. |
| Sitemap | `sitemap.xml` con 18 URLs (sin login ni panel), XML válido, cada URL con su canonical. **[Verificado]** |
| Datos estructurados | JSON-LD válido en sintaxis en 18 páginas: `Organization` (con fundador, correo, WhatsApp y área de servicio), `WebSite`, `WebPage`, `BreadcrumbList`, `Service` (sin precios) en las 7 páginas de solución, `AboutPage` + `Person` en Nosotros, y `FAQPage` en Preguntas frecuentes (se conservó el existente). No hay valoraciones, reseñas, direcciones, premios ni precios. Falta pasarlos por la prueba de resultados enriquecidos de Google cuando el dominio esté publicado. |
| Open Graph / Twitter | Completo, con imagen 1200×630. Falta verificar la vista previa real en WhatsApp/LinkedIn tras publicar. |
| Indexabilidad y renderizado | El HTML inicial trae el contenido en todas las páginas, salvo «Aplica a tu negocio» (ver B-8). |
| Idioma | `es-CO`. Sin `hreflang`: no existen URLs en inglés indexables, y un hreflang a páginas que no existen es un error. |
| Imágenes | Todas con ALT adecuado (decorativas con ALT vacío). Fotos con `width`/`height`, `loading="lazy"` y la primera de cada página con prioridad alta. |
| Rendimiento (laboratorio, local, sin red limitada) | CLS 0 en las 4 páginas medidas. LCP: Landing 0,5 s · Precios 0,6 s · Agentes 2,1 s · Inicio móvil 3,6 s (por la intro animada). **No es dato real de usuarios**; no se corrió Lighthouse. |
| 404 | `404.html` con diseño de marca, `noindex, follow`, enlaces desde la raíz. |

## F. Arquitectura recomendada
**Mantener tal cual:** las 7 páginas de solución, Agentes de IA, Precios, Preguntas frecuentes, Nosotros, Oficina 3D y Academia (estas dos, como lista de espera), Aplica a tu negocio y los legales.

**Reglas anti-canibalización (palabra principal por página):** «agentes de IA» → `/agentes-ia`; «automatización de WhatsApp» → `/nodulo-conversa`; «automatización de procesos» → `/flujos-y-procesos`; «precio…» → `/precios`; «qué es / cómo funciona…» → recursos (a crear), nunca las páginas comerciales. El inicio compite por la marca y por la categoría general, no por las de cada solución.

**Equivalencias con la propuesta de rutas del encargo:** `/automatizacion-whatsapp` = `nodulo-conversa`; `/automatizacion-empresarial` = `flujos-y-procesos`; `/soluciones/*` = las 7 páginas actuales. No se crean duplicados.

**Recomendadas, por decidir (no se crearon):**
1. **Recursos / artículos** (P2): el mayor vacío. Ver sección H.
2. **Sectores como páginas estáticas** (P2): hoy viven dentro de «Aplica» con JavaScript. Crear páginas solo para 2 o 3 sectores con casos de uso originales (clínicas y consultorios, restaurantes, inmobiliarias), nunca por cambiar el nombre del sector.
3. **Contacto** (P2): una página con propósito claro (WhatsApp con el formulario previo) y esquema `ContactPage`.
4. **Inglés indexable** (P3): páginas estáticas bajo `/en/` con contenido adaptado, y ahí sí `hreflang`. Hoy el inglés sirve a quien ya entró, no a Google.

**No se justifican todavía:** «Casos de éxito» (no hay casos reales publicables y la decisión de marca es no mostrar testimonios ni resultados), páginas por ciudad o país, y un hub `/soluciones` (el menú ya cumple esa función con 7 páginas).

## G. Estrategia de keywords
**[Verificado] Panorama de resultados (búsquedas del 19-nov-2026, sin datos de volumen):**
- «agentes de IA para empresas Colombia»: dominan notas de prensa (Vanguardia, Portafolio, Noticias RCN, Impacto TIC, Ecosistema Startup) sobre adopción y estudios (Fedesoft/Cenisoft, Salesforce). Hay pocas páginas comerciales de agencias en los primeros resultados. → Oportunidad: contenido educativo propio con enfoque pyme, que la prensa no cubre.
- «automatización de WhatsApp para empresas Colombia»: dominan plataformas y proveedores (Wati, Oversai, Botmaker, Infobip, Leadsales, Treble, Aurora Inbox). → Competencia alta en la palabra genérica; conviene competir por intención local, sector y servicio con acompañamiento, no por «plataforma».

| Cluster | Keyword principal | Secundarias y long-tail | Página objetivo | Intención | Dificultad **[Estimación]** | Prioridad |
|---|---|---|---|---|---|---|
| 1 Agentes de IA | agentes de IA para empresas | agentes de IA para negocios · implementar agentes de IA · asistente virtual con IA para empresas · agentes de IA para atención al cliente · agentes de IA para ventas | `/agentes-ia` | Comercial | Media-alta | P1 |
| 2 Automatización empresarial | automatización de procesos empresariales | automatizar procesos de una empresa · automatización de flujos de trabajo · automatización administrativa | `/flujos-y-procesos` | Comercial | Media-alta | P1 |
| 3 Automatización comercial | agentes comerciales con IA | seguimiento automatizado de clientes · automatización de cotizaciones · IA para ventas | `/agentes-ia` (+ artículos) | Comercial / informativa | Media | P2 |
| 4 Atención al cliente | atención al cliente con IA | chatbot empresarial · asistente virtual para empresas · automatizar respuestas a clientes | `/agentes-ia` y `/nodulo-conversa` | Comercial | Alta | P2 |
| 5 WhatsApp | automatización de WhatsApp para empresas | WhatsApp con IA · integrar WhatsApp con CRM · seguimiento por WhatsApp | `/nodulo-conversa` | Comercial | Alta | P1 |
| 6 Sectores | IA para clínicas / restaurantes / inmobiliarias | automatización para consultorios odontológicos · agente de IA para restaurantes | `/aplica` hoy; páginas de sector después | Comercial | Baja-media | P2 |
| 7 Presencia digital | páginas web para empresas | landing page para negocios · tienda virtual · dashboard para empresas | `/landing-y-web`, `/tienda-virtual`, `/dashboards` | Comercial / transaccional | Alta (genérico) | P2 |
| 8 Precios | precio de una página web / de un agente de IA | cuánto cuesta automatizar WhatsApp · cuánto cuesta un chatbot con IA | `/precios` + artículo | Transaccional | Media | P1 |
| 9 Futuro | oficina virtual con agentes de IA | empleados de IA · cursos de IA para negocios | `/oficina-virtual-3d`, `/academia` | Informativa | Baja | P3 |

Las palabras que no coinciden con un servicio real (por ejemplo «transformación digital» como servicio) solo aparecen en artículos, no en páginas comerciales.

## H. Plan de contenidos (priorizado, sin publicar en masa)
Meta realista: 1 a 2 artículos al mes, cada uno con autoría (Anuar o Karina), fecha y datos propios o con fuente. Ninguno puede prometer resultados ni citar clientes sin autorización.

| # | Título SEO / H1 | Keyword | Intención | Enlaza a | CTA |
|---|---|---|---|---|---|
| 1 | Qué es un agente de IA y cómo funciona en una empresa | qué es un agente de IA | Informativa | `/agentes-ia`, `/faq` | Prueba un agente |
| 2 | Agentes de IA vs. chatbots: diferencias reales | agentes de IA vs chatbots | Comparativa | `/agentes-ia`, `/nodulo-conversa` | Descubre qué puedes automatizar |
| 3 | Cómo automatizar WhatsApp en tu negocio sin perder el trato humano | automatizar WhatsApp negocio | Informativa-comercial | `/nodulo-conversa`, `/agentes-ia` | Agenda tu diagnóstico |
| 4 | 10 procesos de una pyme que puedes automatizar primero | procesos que automatizar | Informativa | `/flujos-y-procesos` | Identifica oportunidades |
| 5 | Cuánto cuesta automatizar: de qué depende el precio | cuánto cuesta automatizar | Transaccional-informativa | `/precios` | Solicita una evaluación |
| 6 | Cómo implementar IA en una pyme: guía por etapas | implementar IA en una pyme | Informativa | `/aplica`, `/flujos-y-procesos` | Analicemos tu negocio |
| 7 | Cómo conectar un agente de IA con tu CRM y tus sistemas | conectar agente IA con CRM | Informativa | `/soluciones-a-medida`, `/nodulo-conversa` | Analicemos tu negocio |
| 8 | Seguimiento automático de clientes: qué se puede hacer | seguimiento automatizado de clientes | Informativa | `/agentes-ia` | Prueba un agente |
| 9 | Errores comunes al implementar IA en una empresa | errores implementar IA | Informativa | `/faq`, `/aplica` | Agenda tu diagnóstico |
| 10 | Qué es una oficina virtual de IA | oficina virtual de IA | Informativa | `/oficina-virtual-3d` | Entérate del lanzamiento |

Cada artículo: respuesta directa en las primeras líneas, preguntas frecuentes al final, 2 a 3 enlaces internos con texto descriptivo (nunca «clic aquí») y un solo CTA. Esquemas completos de los artículos 1 a 3 se redactan cuando se apruebe el blog.

## I. Mapa de enlaces internos
- **Hoy:** las 20 páginas reciben ~18 enlaces cada una (menú y pie); no hay páginas huérfanas ni enlaces rotos **[Verificado]**. El panel solo se enlaza desde el login, a propósito.
- **Falta enlazado contextual** dentro del texto: Agentes ↔ Nódulo Conversa ↔ Flujos ↔ Soluciones a medida (hoy solo por la sección «Combínalo con otras soluciones»).
- **Cuando exista el blog:** cada artículo → 1 página comercial relevante + 1 artículo hermano; cada página comercial → 1 o 2 artículos que respondan sus dudas.
- Evitar anclas genéricas repetidas («saber más») y no superar ~5 enlaces contextuales por página.

## J. Conversión
| Página | CTA recomendado |
|---|---|
| Inicio | Agenda tu diagnóstico (principal) · Prueba un agente |
| Agentes de IA | Prueba un agente · Identifica oportunidades de automatización |
| Nódulo Conversa / Flujos | Analicemos tu negocio |
| Landing y web / Tienda / Dashboards | Agenda tu diagnóstico |
| Precios | Solicita una evaluación |
| Oficina 3D / Academia | Entérate primero del lanzamiento |

Ya está implementado el flujo WhatsApp: ventana previa con nombre e interés → mensaje listo → +57 301 128 8232, y Nodo conversa y pide esos datos. Esa ventana añade un paso; hay que medirla (ver L) y, si frena clics, hacerla opcional en las páginas legales y en el pie.

## K. Búsqueda con IA (GEO)
Sin promesas de menciones. Lo implementado y lo pendiente:
- **Hecho:** definiciones claras en las descripciones, entidad `Organization` consistente (nombre, correo, WhatsApp, fundador, lema), `Person` del equipo, `FAQPage`, estructura de títulos lógica y `llms.txt` (convención reciente, de efecto no demostrado).
- **Pendiente (lo que más pesa):** recursos con respuestas directas y datos propios; presencia consistente fuera del sitio (LinkedIn de empresa, Google Business Profile, directorios, menciones legítimas); completar `sameAs` con los perfiles reales; autoría visible en los artículos.
- No se fabrican reseñas, cifras ni «casos» para parecer más citable.

## L. Medición
| Pieza | Estado | Qué se necesita |
|---|---|---|
| Google Search Console | No configurado | Verificar `somosnodulo.com` (registro DNS o archivo) y enviar `sitemap.xml` |
| Bing Webmaster Tools | No configurado | Importar el sitio desde Search Console |
| Google Analytics 4 | No instalado (no se inventó ningún ID) | ID `G-…` y activarlo solo tras el aviso de cookies, según la política publicada |
| Eventos | **Listos** en `window.dataLayer`: `whatsapp_lead_open`, `whatsapp_lead_submit` (con los intereses elegidos, sin datos personales) | Conectar a GA4 o Tag Manager |
| Formularios | No hay formularios que envíen datos (el contacto va por WhatsApp) | — |

## M. Internacional
Colombia como base. El inglés actual es solo para el visitante. Para una expansión real (México/LatAm, España) se necesita contenido localizado, oferta pertinente, URLs propias y `hreflang` bien emparejado. No se hizo nada de eso aún, a propósito.

## N. Validación ejecutada
| Prueba | Resultado |
|---|---|
| Reconstrucción del sitio completo | OK, 20 páginas + 404 |
| JSON-LD (sintaxis) de las 18 páginas indexables | OK |
| Un título, una descripción, un robots y un canonical por página; sin duplicados; longitudes | OK |
| Sitemap: XML válido y cada URL con su canonical | OK |
| Dominio antiguo (`nodulo.co`) en el sitio | 0 apariciones |
| Enlaces y archivos internos | Sin rotos (salvo plantillas de JavaScript, que no son enlaces) |
| Un solo H1 por página | OK (el panel privado tiene varios y es `noindex`) |
| Desbordes en móvil (390) e iPad (820), español e inglés, 19 páginas | OK |
| Inglés: textos sin traducir en páginas públicas | Solo nombres propios (falsos positivos). Se detectó y se corrigió una regresión causada por mi cambio del H1 |
| 404 en móvil y escritorio, sin errores de consola | OK |
| Eventos de medición | Emitidos al abrir la ventana de WhatsApp |
| Rendimiento (laboratorio) | Ver E |
**No ejecutado:** Lighthouse/PageSpeed, prueba de resultados enriquecidos de Google, vista previa real de Open Graph, TypeScript y lint (el sitio no es Next.js, es HTML generado con Python), Git (el proyecto no está en un repositorio; no hubo commits ni despliegue).

## O. Pendientes y próximos pasos
**Decisiones tuyas:**
1. Publicar el dominio `somosnodulo.com` (con redirección de `www` al dominio sin `www`, HTTPS) y confirmar si se prefieren URL sin `.html` (si se activa en el hosting, hay que actualizar canonicals y sitemap en `seo.py`).
2. ¿Se crean ya el blog y las páginas de 2 o 3 sectores?
3. ¿Se hace el inglés indexable bajo `/en/`?
4. Perfiles de redes y de Google Business Profile para `sameAs`.

**Técnicos pendientes:**
- Desplegar `nodo-chat.js` como función del servidor (con la clave de API como variable de entorno) y activar `NODO_ENDPOINT` si se quiere el chat con IA fuera del enlace de prueba.
- «Aplica a tu negocio»: contenido estático de respaldo para el rastreo.
- Cargar `i18n.js` solo cuando el visitante elige inglés (ahorraría ~102 KB comprimidos al visitante en español); requiere pruebas.
- Revisar la intro animada del inicio en dispositivos reales (LCP de laboratorio 3,6 s).

**Orden de acción:** 1) publicar dominio + HTTPS · 2) Search Console + Bing + enviar sitemap · 3) GA4 con aviso de cookies · 4) Google Business Profile y perfiles de marca · 5) probar resultados enriquecidos y vistas previas · 6) primeros 3 artículos · 7) medir 4 a 6 semanas y ajustar títulos con datos reales de Search Console.
