# -*- coding: utf-8 -*-
# Contenido de cada página. Se ejecuta dentro de build.py (usa sus helpers).

# =================== INICIO ===================
m=P['main']
a=m.index('<!-- ============ DEMO INTERACTIVA'); b=m.index('<!-- ============ POR QUÉ NÓDULO')
m=m[:a]+m[b:]
REPL=[('href="#escenas"><g class="cnode" style="transform-origin:300px 140px">','href="paginas-web.html"><g class="cnode" style="transform-origin:300px 140px">'),
 ('href="#escenas"><g class="cnode" style="transform-origin:438.6px 380px">','href="nodulo-conversa.html"><g class="cnode" style="transform-origin:438.6px 380px">'),
 ('href="#escenas"><g class="cnode" style="transform-origin:161.4px 380px">','href="agentes-ia.html"><g class="cnode" style="transform-origin:161.4px 380px">'),
 ('<a href="#demo" class="btn btn-ghost">','<a href="agentes-ia.html#demo" class="btn btn-ghost">'),
 ('<a href="#precios" class="link-arrow">Ver planes <svg><use href="#i-arrow"/></svg></a>','<a href="paginas-web.html" class="link-arrow">Conoce Presencia digital <svg><use href="#i-arrow"/></svg></a>'),
 ('<a href="#precios" class="link-arrow">Conoce Nódulo Conversa','<a href="nodulo-conversa.html" class="link-arrow">Conoce Nódulo Conversa'),
 ('<a href="#demo" class="link-arrow">Pruébalo abajo','<a href="agentes-ia.html#demo" class="link-arrow">Prueba un agente'),
 ('<span id="precios"></span>',''),
 ('<div class="soon-card rv"><span class="ic">','<a href="oficina-virtual-3d.html" class="soon-card rv"><span class="ic">'),
 ('<p>En desarrollo. Aún no está disponible.</p></div></div>','<p>En desarrollo. Aún no está disponible. Conoce cómo será →</p></div></a>'),
 ('<div class="soon-card rv d1"><span class="ic">','<a href="academia.html" class="soon-card rv d1"><span class="ic">'),
 ('<p>Cursos, ebooks y diplomados virtuales. En desarrollo.</p></div></div>','<p>Cursos, ebooks y diplomados virtuales. Conoce lo que viene →</p></div></a>'),
 ('<p class="proto-note">Bloque de referencia: en el sitio oficial se conservan las secciones de Oficina 3D y Academia de la v0.28 sin cambios.</p>',''),
]
a_=m.index('<!-- ============ MARQUEE DE SECTORES'); b_=m.index('<!-- ============ CAOS')
m=m[:a_]+m[b_:]
for x,y in REPL:
    assert x in m, x[:60]; m=m.replace(x,y)
# cta del inicio: usamos la función común
a=m.index('<!-- ============ CTA ============ -->'); b=m.index('</main>')
m=m[:a]+method()+cta()+'\n'+m[b:]
# Oficina 3D y Academia en la constelación también enlazan
m=m.replace('<g transform="translate(73 169)" class="breath">','<a href="oficina-virtual-3d.html"><g transform="translate(73 169)" class="breath">',1)
m=m.replace('<text class="node-sub" y="-32" text-anchor="middle">Oficina 3D · 2027</text></g>','<text class="node-sub" y="-32" text-anchor="middle">Oficina 3D · 2027</text></g></a>',1)
m=m.replace('<g transform="translate(300 562)" class="breath" style="animation-delay:-2s">','<a href="academia.html"><g transform="translate(300 562)" class="breath" style="animation-delay:-2s">',1)
m=m.replace('<text class="node-sub" y="-32" text-anchor="middle">Academia · 2027</text></g>','<text class="node-sub" y="-32" text-anchor="middle">Academia · 2027</text></g></a>',1)
# franja "Explora las soluciones" antes de Por qué
explore=f'''<section class="sec tight"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Explora</span><h2 class="rv d1">Cada solución tiene <span class="grad-text">su propio espacio.</span></h2><p class="rv d2 muted">Entra a la que más te interesa y mira cómo ayudaría a tu negocio.</p></div><div class="rel">{''.join(f'<a class="rcard {ar} rv" href="{h}"><span class="bi">{ic(i)}</span><b>{t}</b><span>{d}</span><span class="go">Ver solución {ARROW}</span></a>' for i,t,d,h,ar in ALL)}</div></div></section>
'''
a=m.index('<!-- ============ POR QUÉ NÓDULO ============ -->'); b=m.index('<span class="eyebrow rv">Cómo trabajamos'); b=m.rindex('<section',0,b)
m=m[:a]+explore+m[b:]
page('index.html','Nódulo · Ecosistema digital para negocios','Presencia digital, automatización y agentes de IA para cualquier negocio en Colombia.',m,loader=True)

# =================== PÁGINAS WEB PARA EMPRENDEDORES Y EMPRESAS ===================
FEATS=[('web','Landing page'),('users','Web corporativa'),('wa','WhatsApp y formularios'),('search','SEO básico')]
BAR=[('spark','Diseño a tu medida','Con la identidad de tu marca'),('device','Lista para celular','Rápida en cualquier pantalla'),('search','SEO básico','Para que te encuentren'),('shield','Hosting y soporte','Dominio y copias incluidos')]
B_=f'''<section class="lhero area-blue"><div class="lh-media"><img src="assets/img/fotos/10-landing-portada.webp" alt="Emprendedora diseñando páginas web para distintos sectores"></div><div class="lh-shade"></div>
<div class="wrap lh-in"><nav class="crumbs h-in" style="--d:0"><a href="index.html">Inicio</a> <span>/</span> <a>Soluciones</a> <span>/</span> <b style="font-weight:500;color:#fff">Presencia digital</b></nav>
<span class="lh-kick h-in" style="--d:1">PRESENCIA DIGITAL · HAZTE VISIBLE</span>
<h1 class="h-in" style="--d:2">Páginas webs para <span class="grad-text">emprendedores y empresas.</span></h1>
<p class="lead h-in" style="--d:3">Landing pages y webs corporativas con diseño premium, pensadas para explicar lo que haces, generar confianza y convertir cada visita en una conversación.</p>
<div class="lh-feats h-in" style="--d:4">{''.join(f'<div class="lf"><span class="lf-ic">{ic(i)}</span><span>{t}</span></div>' for i,t in FEATS)}</div>
<div class="hero-ctas h-in" style="--d:5"><a href="#portafolio" class="btn btn-primary magnetic"><span>Ver portafolio de ideas</span> {ARROW}</a><a href="#cta" class="lh-play"><span class="pl"><svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg></span> Agenda tu diagnóstico</a></div>
</div>
<div class="wrap lh-barw h-in" style="--d:6"><div class="lh-bar">{''.join(f'<div class="lb"><span class="lb-ic">{ic(i)}</span><div><b>{t}</b><small>{d}</small></div></div>' for i,t,d in BAR)}</div></div>
</section>'''
# ---- Portafolio deslizante ----
PW=[('w01-aroma-caribe','Catering y eventos','Aroma Caribe','#d9ac4f'),('w02-natural-veneers','Laboratorio dental','Natural Veneers','#c9a227'),('w03-academia','Academia virtual','Cursos y ebooks','#f07a1a'),('w04-viajes','Agencia de viajes','Destinos y experiencias','#4c9bff'),('w05-lino-puro','Moda y tienda en línea','Lino Puro','#c9a77a'),('w06-joyeria','Joyería de alta gama','Colecciones y diseños','#e0b050'),('w07-nexfit','Gimnasio y entrenamiento','Nexfit','#ff7a1a')]
def _pwcard(k,n,t,ac,hid=False):
    return f'<figure class="pw-card" style="--ac:{ac}"><div class="pw-dev"><div class="pw-lid"><i class="pw-cam"></i><div class="pw-scr"><img src="assets/img/portafolio/web-{k}.webp" width="1280" height="720" alt="{n}" loading="lazy"><span class="pw-glare"></span></div></div><div class="pw-base"></div></div><span class="pw-gl"></span><figcaption><b>{n}</b><small>{t}</small></figcaption></figure>'
def _pwrow(items,rev=False):
    one=''.join(_pwcard(*x) for x in items)
    return f'<div class="pw-row{" rev" if rev else ""}"><div class="pw-track">{one}</div><div class="pw-track" aria-hidden="true">{one}</div></div>'
B_+=f'''<section class="sec area-blue pw" id="portafolio"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Portafolio</span><h2 class="rv d1">Así podría verse <span class="grad-text">tu página web.</span></h2><p class="rv d2 muted">Páginas web diseñadas por Nódulo para distintos sectores. Cada una se hace a la medida de la marca.</p></div></div>
<div class="pw-stage" data-pw><button type="button" class="pw-pause" aria-pressed="false" aria-label="Pausar el desplazamiento del portafolio" title="Pausar / reanudar"><svg viewBox="0 0 24 24" width="18" height="18"><path class="pa" d="M7 5v14M17 5v14" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><path class="pl" d="M8 5l11 7-11 7z" fill="currentColor"/></svg></button>
{_pwrow(PW)}{_pwrow(PW[4:]+PW[:4],True)}</div>
<div class="wrap"><p class="pw-hint rv">Pasa el cursor sobre el portafolio para detener el movimiento.</p></div></section>'''
# ---- Dos formas de empezar (un solo servicio) ----
def _way(tag,h,p,items,hot=False):
    ck=''.join(f'<li>{ic("check")}{x}</li>' for x in items)
    return f'<div class="way rv{" hot" if hot else ""}"><span class="tagp" style="position:static;display:inline-block;margin-bottom:12px">{tag}</span><h3>{h}</h3><p>{p}</p><ul class="checks">{ck}</ul></div>'
B_+=f'''<section class="sec tight area-blue"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Un solo servicio, dos formas de empezar</span><h2 class="rv d1">Elige el tamaño de web <span class="grad-text">que necesita tu negocio.</span></h2></div>
<div class="ways">{_way('LANDING PAGE','Una página enfocada en una oferta','Ideal para lanzar un producto, una campaña o captar contactos desde tus anuncios.',['Hasta 5 secciones en una sola página','Formulario y botón de WhatsApp','SEO básico y carga rápida'])}{_way('WEB CORPORATIVA','Tu empresa completa en un solo sitio','Para presentar quién eres, qué ofreces y cómo contactarte con una imagen profesional.',['Hasta 5 páginas: inicio, servicios, nosotros y contacto','Formulario, WhatsApp y mapa','SEO básico, analítica y soporte'],True)}</div></div></section>'''
B_+=benefits('area-blue','Cómo ayuda una web a tu negocio','Más que una vitrina: <span class="grad-text">tu mejor vendedor.</span>','Muchos clientes te buscan en internet antes de escribirte. Lo que encuentren decide si te contactan a ti o a otro.',[
  ('search','Te encuentran','SEO básico para que aparezcas cuando buscan lo que ofreces en tu ciudad.'),
  ('shield','Generas confianza','Una imagen profesional, clara y actual, igual de seria que tu trabajo.'),
  ('chat','Convierte visitas en clientes','WhatsApp y formularios conectados para que nadie se quede con la duda.'),
  ('device','Se ve bien en todo','Adaptada a celular, tableta y computador. Rápida y fácil de usar.')],cid='como')
# ---- Ideas por sector ----
IDEAS=[('Restaurantes','Web corporativa','Carta digital, reservas y pedidos por WhatsApp.'),('Salud y estética','Landing page','Agenda de valoración, tratamientos y preguntas frecuentes.'),('Inmobiliarias','Web corporativa','Catálogo de inmuebles y botón para agendar visitas.'),('Gimnasios','Landing page','Horarios, planes y reserva de clase de prueba.'),('Servicios profesionales','Web corporativa','Áreas de trabajo, equipo y solicitud de asesoría.'),('Veterinarias','Landing page','Servicios, línea de urgencias y recordatorio de vacunas.'),('Educación','Web corporativa','Programas, inscripción y contacto con un asesor.'),('Lanzamiento de producto','Landing page','Beneficios, ingredientes y pedido directo por WhatsApp.')]
ideas=''.join(f'<div class="idea rv"><span class="bi">{ic("spark")}</span><small>{t}</small><b>{n}</b><p>{d}</p></div>' for n,t,d in IDEAS)
B_+=f'''<section class="sec tight area-blue"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Ideas para tu sector</span><h2 class="rv d1">Qué podría llevar <span class="grad-text">tu página.</span></h2><p class="rv d2 muted">Cada negocio es distinto. Estas son ideas de partida que ajustamos contigo en el diagnóstico.</p></div><div class="ideas">{ideas}</div></div></section>'''
B_+=plans_sec('area-blue')
B_+=faq([
  ('¿Cuál elijo: landing page o web corporativa?','Si quieres promocionar una sola oferta o campaña, una landing page. Si necesitas presentar toda tu empresa, una web corporativa. En el diagnóstico te recomendamos la que mejor se ajusta.'),
  ('¿Cuánto tiempo tarda mi web?','Depende del alcance. Una landing suele estar lista en pocas semanas; te damos el cronograma en el diagnóstico.'),
  ('¿Qué incluye la mensualidad?','Hosting, dominio, copias de seguridad, soporte y pequeños cambios. La permanencia es de 6 meses.'),
  ('¿Puedo actualizar el contenido yo mismo?','Sí. Te mostramos cómo hacer cambios simples, y los pequeños ajustes están incluidos en la mensualidad.'),
  ('¿Y si necesito algo más avanzado?','Animaciones, videos, SEO profesional o integraciones pasan a la versión PRO, que se cotiza según lo que necesites.')])
B_+=cta()
page('paginas-web.html','Páginas webs para emprendedores y empresas · Nódulo','Landing pages y webs corporativas con diseño premium para emprendedores y empresas.',B_,cur='sol')

# =================== TIENDA VIRTUAL ===================
TF=[('store','Tienda<br>personalizada'),('coin','Pagos<br>seguros'),('cube','Gestión<br>de pedidos'),('bolt','Marketing y<br>automatización')]
TB=[('clock','Ventas 24/7','Tu tienda nunca cierra'),('users','Clientes','Registrados y organizados'),('cart','Pedidos','Cada compra en orden'),('flow','Fidelización','Clientes que vuelven')]
B_=f'''<section class="lhero lh-shop area-blue"><div class="lh-shade"></div>
<div class="wrap lh-in lh-grid"><div class="lh-txt"><nav class="crumbs h-in" style="--d:0"><a href="index.html">Inicio</a> <span>/</span> <a>Soluciones</a> <span>/</span> <b style="font-weight:500;color:#fff">Tienda virtual</b></nav>
<span class="lh-pill h-in" style="--d:1">{ic('cart')} Tiendas virtuales</span>
<h1 class="h-in" style="--d:2">Vende en línea, automatiza y haz crecer <span class="grad-text">tu negocio.</span></h1>
<p class="lead h-in" style="--d:3">Creamos tu tienda virtual con todo lo que necesitas para vender, cobrar, gestionar pedidos y fidelizar clientes.</p>
<div class="lh-feats h-in" style="--d:4">{''.join(f'<div class="lf"><span class="lf-ic">{ic(i)}</span><span>{t}</span></div>' for i,t in TF)}</div>
<div class="hero-ctas h-in" style="--d:5"><a href="#cta" class="btn btn-primary magnetic"><span>Crear mi tienda</span> {ARROW}</a><a href="#como" class="lh-play"><span class="pl"><svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg></span> Conoce cómo funciona</a></div>
</div><div class="lh-media h-in" style="--d:2"><img src="assets/img/fotos/05-tienda.webp" alt="Emprendedora gestionando su tienda virtual" width="1672" height="941"></div></div>
<div class="wrap lh-barw h-in" style="--d:6"><div class="lh-bar">{''.join(f'<div class="lb"><span class="lb-ic">{ic(i)}</span><div><b>{t}</b><small>{d}</small></div></div>' for i,t,d in TB)}</div></div>
</section>'''
B_+=benefits('area-blue','Cómo ayuda una tienda virtual','Vende más, <span class="grad-text">sin atender uno por uno.</span>','Deja de enviar fotos y precios por chat a cada cliente: tu catálogo trabaja por ti.',[
  ('clock','Vende 24/7','Tus clientes compran de día, de noche y en festivos.'),
  ('store','Catálogo ordenado','Productos con fotos, precios, variantes y existencias claras.'),
  ('coin','Pagos en línea','Pasarela de pagos para recibir tu dinero de forma segura.'),
  ('cart','Envíos y pedidos','Cada pedido queda registrado y listo para despachar.')],cid='como')
B_+=plans_sec('area-blue','Un plan para empezar a vender','Implementación más mensualidad. Las comisiones de la pasarela de pagos las paga el negocio.',
  plan_card('Tienda virtual','Tu tienda en línea con tu marca, lista para vender.',[('Implementación desde','$6.500.000',''),('Mensualidad','$400.000','/ mes')],['Hasta 50 productos','Pagos en línea y envíos','1 capacitación virtual','Hosting, dominio y soporte'],hot=True,tag='TIENDA'),
  NOTE_PD,PRO_BOX)
B_+=faq([
  ('¿Cuántos productos puedo tener?','El plan incluye hasta 50 productos. Si necesitas más, lo cotizamos como versión PRO.'),
  ('¿Cómo recibo los pagos?','Conectamos una pasarela de pagos. Sus comisiones las paga el negocio directamente.'),
  ('¿Me enseñan a usarla?','Sí, incluye una capacitación virtual para que tú o tu equipo administren productos y pedidos.')])
B_+=cta()
page('tienda-virtual.html','Tienda virtual · Nódulo','Tienda en línea con pagos y envíos.',B_,cur='sol')

# =================== DASHBOARDS ===================
dash_mock=f'''<div class="mock"><div class="mock-top"><i></i><i></i><i></i></div><div class="kpis"><div class="kpi2"><small>Ventas del mes</small><b>↑</b></div><div class="kpi2"><small>Clientes</small><b>●</b></div><div class="kpi2"><small>Pedidos</small><b>●</b></div><div class="kpi2"><small>Cartera</small><b>●</b></div></div>
<div class="chart"><svg viewBox="0 0 400 150" preserveAspectRatio="none"><defs><linearGradient id="ga" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3B82F6" stop-opacity=".45"/><stop offset="1" stop-color="#3B82F6" stop-opacity="0"/></linearGradient></defs><path d="M0 120 L50 100 L100 108 L150 80 L200 86 L250 60 L300 66 L350 38 L400 30 L400 150 L0 150Z" fill="url(#ga)"/><path class="ln" d="M0 120 L50 100 L100 108 L150 80 L200 86 L250 60 L300 66 L350 38 L400 30" fill="none" stroke="#22D3EE" stroke-width="2.5"/></svg></div>
<div class="bars2"><i style="height:45%"></i><i style="height:60%;animation-delay:-.4s"></i><i style="height:52%;animation-delay:-.8s"></i><i style="height:75%;animation-delay:-1.2s"></i><i style="height:66%;animation-delay:-1.6s"></i><i style="height:90%;animation-delay:-2s"></i><i style="height:80%;animation-delay:-2.4s"></i></div><p class="note" style="margin-top:10px">Ejemplo ilustrativo</p></div>'''
DF=[('chart','Indicadores<br>clave'),('plug','Conectado a<br>tus sistemas'),('clock','Actualización<br>diaria'),('device','Desde cualquier<br>pantalla')]
DB=[('eye','Todo a la vista','Ventas, clientes y cartera'),('clock','Datos del día','Sin armar informes a mano'),('plug','Conectado','Contable, ERP o CRM'),('chart','Informe gerencial','Para decidir con datos')]
B_=f'''<section class="lhero lh-shop area-blue"><div class="lh-shade"></div>
<div class="wrap lh-in lh-grid"><div class="lh-txt"><nav class="crumbs h-in" style="--d:0"><a href="index.html">Inicio</a> <span>/</span> <a>Soluciones</a> <span>/</span> <b style="font-weight:500;color:#fff">Dashboards</b></nav>
<span class="lh-pill h-in" style="--d:1">{ic('chart')} Dashboards</span>
<h1 class="h-in" style="--d:2">Tus números claros, <span class="grad-text">en una sola pantalla.</span></h1>
<p class="lead h-in" style="--d:3">Conectamos la información de tu negocio y la convertimos en un tablero que se actualiza solo. Sin hojas de cálculo ni reportes a mano.</p>
<div class="lh-feats h-in" style="--d:4">{''.join(f'<div class="lf"><span class="lf-ic">{ic(i)}</span><span>{t}</span></div>' for i,t in DF)}</div>
<div class="hero-ctas h-in" style="--d:5"><a href="#cta" class="btn btn-primary magnetic"><span>Quiero mi dashboard</span> {ARROW}</a><a href="#como" class="lh-play"><span class="pl"><svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg></span> Conoce cómo funciona</a></div>
</div><div class="lh-media h-in" style="--d:2"><img src="assets/img/fotos/06-dashboards.webp" alt="Gerente revisando un tablero de indicadores" width="1376" height="768"></div></div>
<div class="wrap lh-barw h-in" style="--d:6"><div class="lh-bar">{''.join(f'<div class="lb"><span class="lb-ic">{ic(i)}</span><div><b>{t}</b><small>{d}</small></div></div>' for i,t,d in DB)}</div></div>
</section>'''
B_+=benefits('area-blue','Cómo te ayuda un dashboard','Deja de dirigir <span class="grad-text">por intuición.</span>','La gerencia ve lo importante de un vistazo y toma decisiones con datos del día.',[
  ('eye','Todo a la vista','Ventas, clientes, pedidos o cartera en una sola pantalla.'),
  ('clock','Actualización diaria','Los datos llegan solos; nadie tiene que armar el informe.'),
  ('plug','Conectado a tus sistemas','Software contable, ERP, CRM o tus canales de atención.'),
  ('chart','Informe para gerencia','Indicadores claros para decidir dónde enfocar el esfuerzo.')],cid='como')
B_+=split('area-blue','Así se ve','Un tablero hecho para <span class="grad-text">tu negocio.</span>','Elegimos contigo los indicadores que importan y los mostramos de forma simple.',['1 fuente de datos incluida','Hasta 8 indicadores','Actualización diaria','Acceso desde computador o celular'],'<div class="lh-photo"><img src="assets/img/fotos/14-dashboard-panel.webp" alt="Ejemplo de dashboard de gestión con indicadores, flujo de producción y estado de casos" loading="lazy"></div>')
B_+=plans_sec('area-blue','Tu dashboard personalizado','Implementación más mensualidad.',
  plan_card('Dashboard personalizado','Tus indicadores clave conectados y actualizados.',[('Implementación desde','$3.600.000',''),('Mensualidad','$450.000','/ mes')],['1 fuente de datos','Hasta 8 indicadores','Actualización diaria'],hot=True,tag='DASHBOARD'),
  NOTE_PD+' Fuente de datos extra: $700.000.',PRO_BOX)
B_+=cta()
page('dashboards.html','Dashboards · Nódulo','Dashboards personalizados: tus indicadores en una pantalla.',B_,cur='sol')

# =================== NÓDULO CONVERSA ===================
CB=[('chat','Bandeja unificada','WhatsApp, Instagram, web y correo'),('users','Asignación inteligente','Cada caso a la persona correcta'),('bolt','Flujos automáticos','Captura, agenda y seguimiento'),('chart','Indicadores en vivo','Por sede, canal y colaborador')]
B_=f'''<section class="cvhero area-violet"><div class="cv-media"><img src="assets/img/fotos/03b-conversa.webp" alt="Automatizaciones con IA: canales conectados, captura, agenda, recordatorios, seguimiento y cobro" width="1670" height="941"></div>
<div class="wrap cv-in"><nav class="crumbs h-in" style="--d:0"><a href="index.html">Inicio</a> <span>/</span> <a>Soluciones</a> <span>/</span> <b style="font-weight:500;color:#fff">Nódulo Conversa</b></nav>
<div class="cv-grid"><div><span class="lh-pill h-in" style="--d:1">{ic('chat')} Nódulo Conversa</span>
<h1 class="h-in" style="--d:2">Todos tus canales, <span class="grad-text">una sola bandeja.</span></h1></div>
<div><p class="lead h-in" style="--d:3">WhatsApp, Instagram, Facebook y correo llegan al mismo lugar. Cada conversación va a la persona correcta y lo repetitivo se hace solo.</p>
<div class="hero-ctas h-in" style="--d:4"><a href="#cta" class="btn btn-primary magnetic"><span>Agenda tu diagnóstico</span> {ARROW}</a><a href="#como" class="lh-play"><span class="pl"><svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg></span> Conoce cómo funciona</a></div></div></div>
<div class="lh-bar h-in" style="--d:5;margin-top:40px">{''.join(f'<div class="lb"><span class="lb-ic">{ic(i)}</span><div><b>{t}</b><small>{d}</small></div></div>' for i,t,d in CB)}</div>
</div></section>'''
B_+=benefits('area-violet','Cómo te ayuda Nódulo Conversa','Atención consistente, <span class="grad-text">sin perder un mensaje.</span>','La gerencia deja de supervisar por percepción y dirige con datos.',[
  ('chat','Bandeja unificada','Todos los canales y números en un solo lugar.'),
  ('users','Asignación inteligente','Cada caso llega a la persona o agente correcto.'),
  ('eye','Supervisión','Calidad, tiempos y cumplimiento de protocolos.'),
  ('chart','Indicadores en vivo','Productividad por sede, colaborador y canal.')],cid='como')
B_+=plans_sec('area-violet','Planes de Nódulo Conversa','Mensualidad más implementación. Todos incluyen licencia de la plataforma, 2 capacitaciones (1 virtual y 1 presencial) y reporte mensual.',
  plan_card('Inicial','Para empezar a ordenar la atención.',[('Mensualidad','$1.300.000','/ mes'),('Implementación','$1.800.000','')],['3 usuarios','1 canal a elegir: WhatsApp o Instagram','1 agente de IA','Sin integraciones incluidas'])+
  plan_card('Equipo','Para equipos que atienden varios canales.',[('Mensualidad','$2.500.000','/ mes'),('Implementación','$3.200.000','')],['5 usuarios','2 canales a elegir: WhatsApp, Instagram, Facebook o TikTok','2 agentes de IA','2 integraciones'],hot=True,tag='RECOMENDADO')+
  plan_card('Pro','Operación completa con campañas.',[('Mensualidad','$4.000.000','/ mes'),('Implementación','$5.000.000','')],['10 usuarios','Hasta 5 canales + campañas publicitarias','3 agentes de IA','3 integraciones']),
  'Permanencia de 6 meses en Inicial y Equipo, y de 12 meses en Pro. Diagnóstico del cliente incluido. Los mensajes de WhatsApp (Meta) los paga el negocio. Adicionales: usuario $100.000/mes · agente de IA $450.000/mes · integración $600.000 + $80.000/mes · capacitación presencial $300.000.')
B_+=faq([
  ('¿Puedo seguir usando mi número de WhatsApp?','Sí. Conectamos tu número de WhatsApp Business a la bandeja para que todo tu equipo atienda desde ahí.'),
  ('¿Quién paga los mensajes de WhatsApp?','Los cobros de Meta por conversación los paga el negocio directamente.'),
  ('¿Incluye capacitación?','Sí, todos los planes incluyen una capacitación virtual y una presencial.')])
B_+=cta()
page('nodulo-conversa.html','Nódulo Conversa · Nódulo','Bandeja unificada de WhatsApp, Instagram, Facebook y correo para tu equipo.',B_,cur='sol')

# =================== FLUJOS Y PROCESOS ===================
pipe=''.join(f'<div class="pnode rv{" d"+str(k%4) if k%4 else ""}" style="--c:{c};--d:{k*0.9}s"><div class="pic">{ic(i)}</div><div><b>{t}</b><small>{d}</small></div></div>' for k,(i,t,d,c) in enumerate([
  ('bolt','Disparador','Mensaje, formulario o fecha clave','#3B82F6'),('flow','Reglas','Condiciones y prioridades','#6366F1'),('spark','Acción IA','Responde, clasifica o redacta','#8B5CF6'),('plug','Integración','Agenda, CRM u hoja de cálculo','#22D3EE'),('chart','Resultado','Se notifica y se mide','#22D3EE')]))
FB=[('bolt','Disparadores','Mensaje, formulario o fecha'),('users','Responsables','Cada paso con su dueño'),('clock','Tiempos','Alertas si algo se retrasa'),('chart','Trazabilidad','Todo queda medido')]
B_=f'''<section class="cvhero area-violet"><div class="cv-media"><img src="assets/img/fotos/07-flujos.webp" alt="Flujo de procesos: captación, clasificación, asignación, ejecución, seguimiento, automatización y cierre" width="1672" height="941"></div>
<div class="wrap cv-in"><nav class="crumbs h-in" style="--d:0"><a href="index.html">Inicio</a> <span>/</span> <a>Soluciones</a> <span>/</span> <b style="font-weight:500;color:#fff">Flujos y procesos</b></nav>
<div class="cv-grid"><div><span class="lh-pill h-in" style="--d:1">{ic('flow')} Flujos y procesos</span>
<h1 class="h-in" style="--d:2">Procesos que avanzan <span class="grad-text">sin que los empujes.</span></h1></div>
<div><p class="lead h-in" style="--d:3">Mapeamos cómo opera hoy tu negocio, quitamos los cuellos de botella y diseñamos flujos donde cada paso tiene un responsable, una regla y un tiempo.</p>
<div class="hero-ctas h-in" style="--d:4"><a href="#cta" class="btn btn-primary magnetic"><span>Agenda tu diagnóstico</span> {ARROW}</a><a href="#anatomia" class="lh-play"><span class="pl"><svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg></span> Ver cómo funciona</a></div></div></div>
<div class="lh-bar h-in" style="--d:5;margin-top:40px">{''.join(f'<div class="lb"><span class="lb-ic">{ic(i)}</span><div><b>{t}</b><small>{d}</small></div></div>' for i,t,d in FB)}</div>
</div></section>'''
B_+=f'''<section class="sec area-violet" id="anatomia"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Anatomía de un flujo Nódulo</span><h2 class="rv d1">De un mensaje a un resultado, <span class="grad-text">sin tareas manuales.</span></h2></div><div class="pipe">{pipe}</div></div></section>'''
B_+=benefits('area-violet','Ejemplos','Flujos que más piden <span class="grad-text">nuestros clientes.</span>','Cada flujo se diseña con la información y las reglas de tu negocio.',[
  ('cal','Agenda y recordatorios','Confirmación, recordatorio y reprogramación de citas.'),
  ('users','Seguimiento comercial','Prospectos sin respuesta, cotizaciones y recompra.'),
  ('chart','Reportes automáticos','Informes diarios o semanales para la gerencia.'),
  ('check','Bienvenida de clientes','Bienvenida, documentos y primeros pasos.'),
  ('book','Procesos administrativos','Captura de datos, control documental y alertas.'),
  ('clock','Tareas programadas','Publicaciones, respaldos y verificaciones.')])
B_+=split('area-violet','Integraciones','Tus herramientas, <span class="grad-text">hablando entre sí.</span>','Un dato se registra una vez y aparece donde se necesita. Integramos mediante API oficiales y conectores certificados.',[
  'Mensajería: WhatsApp Business, Instagram, Messenger y chat web.','Correo y agenda: Gmail, Outlook y Google Calendar.','Datos: Google Sheets, Excel y bases de datos.','Ventas y pagos: CRM, pasarelas de pago y formularios.','Sistemas propios: contable, inventarios o ERP vía API.'],
  '<div class="lh-photo"><img src="assets/img/fotos/13-flujos-seccion.webp" alt="Especialista diseñando flujos y automatizaciones" loading="lazy"></div>',rev=True)
B_+=f'''<section class="sec tight area-violet"><div class="wrap"><div class="pro-box rv"><span class="bi">{ic('flow')}</span><div><b>Precio según el proceso</b><p>Los flujos se cotizan después del diagnóstico, según los pasos e integraciones. También pueden ir incluidos en un plan de Nódulo Conversa.</p></div><a href="nodulo-conversa.html" class="btn btn-ghost">Ver Conversa</a></div></div></section>'''
B_+=cta()
page('flujos-y-procesos.html','Flujos y procesos · Nódulo','Automatizamos procesos de punta a punta: agenda, seguimiento, reportes y más.',B_,cur='sol')

# =================== SOLUCIONES A MEDIDA ===================
MF=[('search','Analizamos<br>tus procesos'),('spark','Diseñamos<br>tu solución'),('code','Desarrollamos<br>e integramos'),('hand','Implementamos y<br>acompañamos')]
MB=[('code','Software a medida','Módulos para tu operación'),('plug','Integraciones','Contable, inventarios o ERP'),('search','Consultoría digital','Hoja de ruta y prioridades'),('award','Capacitación en IA','Tu equipo listo para usarla')]
B_=f'''<section class="smhero area-violet"><div class="sm-frame h-in" style="--d:0"><img src="assets/img/fotos/12-software.webp" alt="Especialista trabajando con automatizaciones, aplicaciones y flujos" width="1376" height="768"><div class="sm-fade"></div>
<div class="sm-txt"><nav class="crumbs"><a href="index.html">Inicio</a> <span>/</span> <a>Soluciones</a> <span>/</span> <b style="font-weight:500;color:#fff">Soluciones a medida</b></nav>
<span class="lh-pill h-in" style="--d:1">{ic('code')} Software personalizado</span>
<h1 class="h-in" style="--d:2">Software pensado para <span class="grad-text">cómo trabajas tú.</span></h1>
<p class="lead h-in" style="--d:3">Cuando ninguna herramienta se ajusta a tu operación, la diseñamos contigo: módulos, integraciones y tableros que hablan el idioma de tu negocio.</p>
<div class="hero-ctas h-in" style="--d:4"><a href="#cta" class="btn btn-primary magnetic"><span>Agenda tu diagnóstico</span> {ARROW}</a><a href="#que-hacemos" class="lh-play"><span class="pl"><svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg></span> Qué hacemos</a></div></div></div>
<div class="wrap"><div class="lh-feats sm-feats h-in" style="--d:5">{''.join(f'<div class="lf"><span class="lf-ic">{ic(i)}</span><span>{t}</span></div>' for i,t in MF)}</div>
<div class="lh-bar h-in" style="--d:6">{''.join(f'<div class="lb"><span class="lb-ic">{ic(i)}</span><div><b>{t}</b><small>{d}</small></div></div>' for i,t,d in MB)}</div></div>
</section>'''
B_+=benefits('area-violet','Qué podemos construir','Lo que tu negocio necesita, <span class="grad-text">nada de más.</span>','Empiezas con lo esencial y creces por módulos.',[
  ('code','Software a medida','Módulos para registrar, controlar y consultar tu operación.'),
  ('plug','Integraciones con tus sistemas','Contable, inventarios o ERP conectados vía API.'),
  ('search','Consultoría digital','Diagnóstico de procesos, hoja de ruta y prioridades de inversión.'),
  ('award','Capacitación en IA','Formación práctica para trabajar con agentes y supervisarlos.')],cid='que-hacemos')
B_+=split('area-violet','Cómo lo construimos','Tecnología que se adapta <span class="grad-text">a tu negocio, no al revés.</span>','Mapeamos tus procesos, diseñamos la solución contigo y la conectamos con lo que ya usas.',['Diagnóstico de procesos y prioridades.','Diseño aprobado por ti antes de construir.','Integración con tus sistemas actuales.','Capacitación y acompañamiento continuo.'],'<div class="lh-photo"><img src="assets/img/fotos/08-a-medida.webp" alt="Desarrollador revisando un software personalizado" loading="lazy"></div>',rev=True)
B_+=f'''<section class="sec tight area-violet"><div class="wrap"><div class="pro-box rv"><span class="bi">{ic('code')}</span><div><b>Se cotiza según el alcance</b><p>Cada proyecto inicia con un diagnóstico. Te entregamos alcance, tiempos y valor antes de construir: tú apruebas antes de empezar.</p></div><a href="#cta" class="btn btn-ghost">Pedir diagnóstico</a></div></div></section>'''
B_+=faq([
  ('¿Cómo sé si necesito algo a medida?','En el diagnóstico revisamos si una solución existente te sirve. Solo proponemos desarrollo a medida cuando de verdad lo necesitas.'),
  ('¿Quién es dueño del desarrollo?','Lo definimos en la propuesta, junto con el soporte y la evolución del sistema.'),
  ('¿Se puede conectar con mi software contable?','Sí, siempre que tenga API o una forma segura de integración.')])
B_+=cta()
page('soluciones-a-medida.html','Soluciones a medida · Nódulo','Software, integraciones y consultoría digital hechos para tu operación.',B_,cur='sol')

# =================== AGENTES DE IA (página completa, 3 secciones) ===================
demo=P['main'][P['main'].index('<!-- ============ DEMO INTERACTIVA'):P['main'].index('<!-- ============ GALERÍA')]
def chat(lines,cap='Conversación ilustrativa'):
    h=''
    for who,txt in lines:
        if who=='me': h+=f'<div class="msg me">{txt}<span class="tm">9:41 p. m.</span></div>'
        elif who=='bot': h+=f'<div class="msg bot">{txt}<span class="tm">9:41 p. m.</span></div>'
        elif who=='sys': h+=f'<div class="msg sys">{txt}</div>'
        elif who=='card': h+=f'<div class="msg bot card">{txt}</div>'
    return f'<div class="chatmock"><div class="cm-head"><span class="ph-av"><img class="iso" src="assets/img/isotipo-nodulo.webp" alt=""></span><div><b>Tu negocio</b><small>Agente de IA · en línea</small></div></div><div class="cm-body">{h}</div><p class="note">{cap}</p></div>'
def agsec(cid,num,area,icon,kicker,title,lead,agents,how,ex1,ex2,ideal):
    ag=''.join(f'<div class="agc rv"><span class="bi">{ic(i)}</span><div><b>{t}</b><p>{d}</p><ul class="mini">{"".join(f"<li>{ic(chr(99)+chr(104)+chr(101)+chr(99)+chr(107))}{x}</li>" for x in li)}</ul></div></div>' for i,t,d,li in agents)
    hw=''.join(f'<li><span class="hn">{k+1}</span><div><b>{a}</b><span>{b}</span></div></li>' for k,(a,b) in enumerate(how))
    idl=''.join(f'<span>{x}</span>' for x in ideal)
    return f'''<section class="agsec {area}" id="{cid}"><div class="wrap">
<div class="agsec-head"><span class="agnum">{num}</span><div><span class="eyebrow rv">{kicker}</span><h2 class="rv d1">{title}</h2><p class="rv d2 muted">{lead}</p></div></div>
<div class="agcards">{ag}</div>
<div class="agsplit"><div class="rv"><h3 class="h3s">Cómo funciona</h3><ol class="how">{hw}</ol><h3 class="h3s" style="margin-top:26px">Ideal para</h3><div class="ideal">{idl}</div></div>
<div class="exs"><div class="rv"><h3 class="h3s">Ejemplo</h3>{ex1}</div>{f'<div class="rv d1">{ex2}</div>' if ex2 else ''}</div></div>
</div></section>'''

SUBNAV=f'''<nav class="subnav" aria-label="Secciones de Agentes de IA"><div class="wrap"><a href="#recepcion">{ic('bot')}Recepción y seguimiento</a><a href="#agenda">{ic('cal')}Agenda y recordatorios</a><a href="#cotizacion">{ic('coin')}Cotización y cobranza</a><a href="#demo">{ic('chat')}Pruébalo</a></div></nav>'''

B_=phero('area-cyan',[('Inicio','index.html'),('Soluciones',''),('Agentes de IA','')],'Agentes de IA · Vende 24/7',
  'Un equipo que atiende, <span class="grad-text">agenda y cotiza 24/7.</span>',
  'Agentes de IA entrenados con la información real de tu negocio: servicios, precios, horarios y tono de marca. Responden en segundos y pasan la conversación a una persona cuando hace falta.',
  '04-agentes','Persona trabajando mientras le llega una cita al celular · horizontal ≥1600px',
  ctas=f'<a href="#demo" class="btn btn-primary magnetic"><span>Prueba un agente</span> {ARROW}</a><a href="precios.html" class="btn btn-ghost">Ver precios</a>')
B_+=SUBNAV
# Equipo disponible
TEAM=[('bot','Recepción','#recepcion'),('users','Seguimiento','#recepcion'),('headset','Soporte','#recepcion'),('cal','Agenda y Recordatorios','#agenda'),('book','Cotización','#cotizacion'),('coin','Cobranza','#cotizacion')]
B_+=f'''<section class="sec tight area-cyan"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Tu equipo de IA</span><h2 class="rv d1">Seis agentes, <span class="grad-text">un solo objetivo: que vendas más.</span></h2><p class="rv d2 muted">Eliges los que necesitas. Cada uno tiene una función clara, trabaja con tus reglas y comparte la información con los demás.</p></div>
<div class="team">{''.join(f'<a class="tm-card rv" href="{h}"><span class="bi">{ic(i)}</span><b>{t}</b><span class="go">Ver cómo funciona {ARROW}</span></a>' for i,t,h in TEAM)}</div></div></section>'''
# Cómo funciona un agente (general)
GEN=[('book','Lo entrenamos con tu negocio','Servicios, precios, horarios, políticas y tono de marca, aprobados por ti.'),('plug','Lo conectamos a tus canales','WhatsApp, Instagram, Facebook, web o correo, y a tu agenda o CRM.'),('bolt','Atiende y actúa','Responde, agenda, cotiza, registra y notifica en segundos.'),('hand','Una persona supervisa','Escala lo que necesita criterio humano y todo queda medido.')]
B_+=f'''<section class="sec tight area-cyan"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Cómo funciona un agente</span><h2 class="rv d1">De tu información <span class="grad-text">a una respuesta en segundos.</span></h2></div>
<div class="pipe pipe4">{''.join(f'<div class="pnode rv" style="--c:{c};--d:{k*0.9}s"><div class="pic">{ic(i)}</div><div><b>{t}</b><small>{d}</small></div></div>' for k,((i,t,d),c) in enumerate(zip(GEN,['#3B82F6','#22D3EE','#8B5CF6','#F8FAFC'])))}</div></div></section>'''.replace('repeat(5,1fr)','repeat(4,1fr)')

B_+=agsec('recepcion','01','area-cyan','bot','Recepción y seguimiento','Nadie se queda <span class="grad-text">sin respuesta.</span>',
  'El primer contacto con tu cliente, a cualquier hora. Responde con tu información aprobada, entiende qué necesita y no deja enfriar a ningún interesado.',
  [('bot','Agente de Recepción','Saluda, responde y califica a cada persona que escribe.',['Responde precios, horarios y ubicación','Identifica qué necesita el cliente','Registra el contacto en tu CRM']),
   ('users','Agente de Seguimiento','Retoma conversaciones que quedaron a medias.',['Escribe a quien no respondió','Recuerda cotizaciones pendientes','Invita a volver a comprar']),
   ('headset','Agente de Soporte','Resuelve dudas frecuentes y ayuda después de la venta.',['Preguntas frecuentes al instante','Estado de pedidos o servicios','Pasa a una persona si hace falta'])],
  [('Llega el mensaje','Por WhatsApp, Instagram, Facebook, web o correo.'),('Entiende la intención','Pregunta, compra, cita, reclamo o soporte.'),('Responde con tu información','Solo con contenido aprobado por ti.'),('Registra y hace seguimiento','Guarda el contacto y programa el siguiente paso.')],
  chat([('me','Hola, ¿cuánto vale el blanqueamiento y dónde están ubicados?'),('bot','¡Hola! Te comparto la lista de precios del blanqueamiento. Estamos en el centro, a dos cuadras del parque. ¿Quieres que te reserve una valoración?'),('me','Sí, pero esta semana no puedo'),('bot','Sin problema. Te escribo el lunes para buscar un espacio que te sirva.'),('sys','Contacto guardado · seguimiento programado para el lunes')]),
  chat([('sys','Lunes · 9:00 a. m.'),('bot','¡Hola, Laura! Quedamos en buscar un espacio para tu valoración. Tengo disponibilidad el martes en la tarde. ¿Te sirve?'),('me','¡Perfecto, el martes!')],'Seguimiento automático · ilustrativo'),
  ['Comercio','Clínicas y consultorios','Inmobiliarias','Servicios profesionales','Educación'])

timeline=f'''<div class="tline"><h3 class="h3s">Recordatorios automáticos</h3><ol><li><span class="tdot"></span><div><b>Al agendar</b><span>Confirmación con fecha, hora y dirección.</span></div></li><li><span class="tdot"></span><div><b>Un día antes</b><span>Recordatorio con opción de confirmar o reprogramar.</span></div></li><li><span class="tdot"></span><div><b>Dos horas antes</b><span>Último aviso para reducir las inasistencias.</span></div></li><li><span class="tdot"></span><div><b>Después de la cita</b><span>Mensaje de seguimiento o encuesta.</span></div></li></ol></div>'''
B_+=agsec('agenda','02','area-cyan','cal','Agenda y recordatorios','Citas confirmadas <span class="grad-text">mientras tú trabajas.</span>',
  'El agente consulta tu agenda, ofrece los espacios libres, confirma la cita y envía recordatorios. Tú solo llegas a atender.',
  [('cal','Agente de Agenda','Agenda citas por chat, sin llamadas.',['Consulta tu disponibilidad real','Ofrece y reserva espacios','Funciona de noche y en festivos']),
   ('clock','Recordatorios','Reduce las citas olvidadas.',['Confirmación inmediata','Recordatorio el día anterior','Aviso pocas horas antes']),
   ('flow','Reprogramación','Cambios sin perder al cliente.',['Reprograma o cancela por chat','Libera el espacio en tu agenda','Avisa a tu equipo'])],
  [('El cliente pide una cita','Por cualquiera de tus canales.'),('Consulta tu agenda','Google Calendar, Outlook o tu agenda sectorial.'),('Confirma y registra','La cita queda en tu agenda con los datos del cliente.'),('Recuerda y confirma','Envía los recordatorios y actualiza el estado.')],
  chat([('me','Quiero una cita para mi perro, le toca la vacuna'),('bot','¡Claro! Tengo espacio mañana a las 10:00 a. m. o el jueves a las 3:30 p. m. ¿Cuál prefieres?'),('me','Jueves 3:30'),('card','<span class="pill p-cyan">Cita confirmada</span><b>Jueves · 3:30 p. m.</b>Te enviaré un recordatorio el día anterior.')]),
  timeline,
  ['Veterinarias','Salud y bienestar','Belleza y estética','Gimnasios','Servicios profesionales'])

quote=f'''<div class="qflow"><h3 class="h3s">Cotización con revisión humana</h3><div class="qsteps"><div class="qs on"><span class="bi">{ic('chat')}</span><b>Solicitud</b><small>El cliente pide precio</small></div><div class="qs on"><span class="bi">{ic('book')}</span><b>Borrador</b><small>El agente arma la cotización</small></div><div class="qs on"><span class="bi">{ic('hand')}</span><b>Revisión</b><small>Un asesor aprueba</small></div><div class="qs on"><span class="bi">{ic('check')}</span><b>Envío</b><small>Llega al cliente</small></div></div></div>'''
B_+=agsec('cotizacion','03','area-cyan','coin','Cotización y cobranza','Propuestas y pagos <span class="grad-text">a tiempo.</span>',
  'Lo que antes dependía de que alguien se acordara, ahora pasa solo: cotizaciones con tu lista de precios y recordatorios de pago amables, siempre con revisión humana.',
  [('book','Agente de Cotización','Prepara propuestas con tu lista de precios.',['Toma los datos del cliente','Arma la cotización','Un asesor la revisa antes de enviarla']),
   ('coin','Agente de Cobranza','Recordatorios de pago claros y respetuosos.',['Avisa antes del vencimiento','Envía el enlace o los datos de pago','Registra compromisos de pago']),
   ('chart','Reporte para ti','Sabes qué se cotizó y qué se cobró.',['Cotizaciones enviadas y pendientes','Pagos al día y vencidos','Alertas para tu equipo'])],
  [('Recibe la solicitud','Qué producto o servicio necesita el cliente.'),('Prepara la propuesta','Con tus precios y condiciones aprobadas.'),('Revisión humana','Un asesor aprueba antes de enviar.'),('Seguimiento y cobro','Recuerda la propuesta y el pago a tiempo.')],
  quote,
  chat([('sys','Recordatorio de pago'),('bot','Hola, Andrés. Te recordamos que tu cuota vence el viernes. Si ya pagaste, ignora este mensaje. ¿Te comparto los datos de pago?'),('me','Sí, por favor'),('bot','Listo, aquí están. Cuando pagues, envíame el comprobante y lo registro.')],'Cobranza amable · ilustrativo'),
  ['Servicios profesionales','Educación','Gimnasios','Comercio','Inmobiliarias'])

B_+=demo.replace('<section class="demo" id="demo">','<section class="demo area-cyan" id="demo">')
B_+=benefits('area-cyan','IA responsable','Tecnología con <span class="grad-text">supervisión humana.</span>','Así cuidamos a tus clientes y a tu marca.',[
  ('hand','Supervisión humana','Las decisiones sensibles las toma una persona de tu equipo.'),
  ('book','Información aprobada','Los agentes responden solo con contenido validado por ti.'),
  ('shield','Protección de datos','Tratamiento de datos personales según la Ley 1581 de 2012.'),
  ('eye','Transparencia','Tus clientes saben cuándo hablan con un asistente de IA.')])
B_+=faq([
  ('¿El cliente sabe que habla con una IA?','Sí. Por transparencia, el usuario final sabe cuándo habla con un asistente de IA.'),
  ('¿Qué pasa si el agente no sabe algo?','Responde solo con información aprobada por ti. Si no sabe, pasa la conversación a una persona de tu equipo.'),
  ('¿En qué canales funciona?','WhatsApp, Instagram, Facebook, web y correo.'),
  ('¿Puedo empezar con un solo agente?','Sí. Puedes empezar con el que más necesites y sumar otros cuando quieras.')])
B_+=cta()
page('agentes-ia.html','Agentes de IA · Nódulo','Agentes de IA de recepción, seguimiento, agenda, cotización, cobranza y soporte que trabajan 24/7.',B_,cur='sol')

exec(open(B+'pages_content2.py').read())
