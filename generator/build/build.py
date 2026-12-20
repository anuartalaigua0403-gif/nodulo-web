import os as _os
R=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
#!/usr/bin/env python3
"""Genera el sitio multipágina de Nódulo (prototipo v0.5)."""
import json, os, re
B=R+'/build/'; OUT=_os.path.join(_os.path.dirname(R),'public')+'/'
P=json.load(open(B+'parts.json'))

# ---------- assets ----------
extra_icons='''
  <symbol id="i-login" viewBox="0 0 24 24"><path d="M15 3h4a2 2 0 012 2v14a2 2 0 01-2 2h-4M10 17l5-5-5-5M15 12H3" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-cart" viewBox="0 0 24 24"><path d="M3 4h2l2.2 11h11.3L21 7H6.3" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="9" cy="19.5" r="1.4" fill="currentColor"/><circle cx="17.5" cy="19.5" r="1.4" fill="currentColor"/></symbol>
  <symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></symbol>
  <symbol id="i-device" viewBox="0 0 24 24"><rect x="3" y="5" width="13" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="2.5"/><rect x="16" y="9" width="5" height="10" rx="1.5" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M6 19h7" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></symbol>
  <symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M3 19c.6-3.2 3-5 6-5s5.4 1.8 6 5M16 5.5a3 3 0 010 5.8M18 14.3c1.6.7 2.7 2.3 3 4.7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></symbol>
  <symbol id="i-plug" viewBox="0 0 24 24"><path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 01-12 0V8zM12 17v4" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-book" viewBox="0 0 24 24"><path d="M4 5.5A2.5 2.5 0 016.5 3H20v15H6.5A2.5 2.5 0 004 20.5v-15zM4 20.5A2.5 2.5 0 016.5 23H20" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/></symbol>
  <symbol id="i-play" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M10 9.5l5 2.5-5 2.5z" fill="currentColor"/></symbol>
  <symbol id="i-award" viewBox="0 0 24 24"><circle cx="12" cy="9" r="5.5" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M8.5 13.5L7 21l5-2.5 5 2.5-1.5-7.5" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/></symbol>
  <symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M12 7.5V12l3 2" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></symbol>
  <symbol id="i-bolt" viewBox="0 0 24 24"><path d="M13 3L5 13.5h6L10 21l8-10.5h-6L13 3z" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/></symbol>
  <symbol id="i-headset" viewBox="0 0 24 24"><path d="M4 14v-2a8 8 0 0116 0v2M4 14h3v5H5a1 1 0 01-1-1v-4zM20 14h-3v5h2a1 1 0 001-1v-4z" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/></symbol>
  <symbol id="i-eye" viewBox="0 0 24 24"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z" fill="none" stroke="currentColor" stroke-width="2.5"/><circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="2.5"/></symbol>
'''
SPRITE=P['sprite'].replace('<symbol id="i-N"',extra_icons+'  <symbol id="i-N"')
os.makedirs(OUT+'assets',exist_ok=True)
import json as _j
try: _DICT=_j.load(open(R+'/i18n/translations.json'))
except Exception: _DICT={}
open(OUT+'assets/i18n.js','w').write(open(R+'/i18n/runtime.js').read().replace('__DICT__',_j.dumps(_DICT,ensure_ascii=False,separators=(',',':'))))
open(OUT+'assets/nodulo.css','w').write(open(B+'base.css').read()+open(B+'pages.css').read()+open(B+'nosotros.css').read())
_b=open(B+'base.js').read().rstrip(); _i=_b.rfind('})();')
open(OUT+'assets/nodulo.js','w').write(_b[:_i]+'\n'+open(B+'pages.js').read()+'\n})();\n')

def ic(n): return f'<svg><use href="#i-{n}"/></svg>'
ARROW=ic('arrow')

# ---------- navegación ----------
SOL=[ # (col, color, objetivo, sub, [(icon,title,desc,href)])
 ('Presencia digital','c-blue','Hazte visible','Que te encuentren y confíen en ti.',[
   ('web','Páginas webs para emprendedores y empresas','Landing page y web corporativa, con portafolio de ideas.','paginas-web.html')]),
 ('Automatización','c-violet','Atiende y organiza','Ningún mensaje se queda sin respuesta.',[
   ('chat','Nódulo Conversa','WhatsApp, Instagram, Facebook y correo en un solo lugar.','nodulo-conversa.html'),
   ('flow','Flujos y procesos','Tareas repetitivas que se hacen solas.','flujos-y-procesos.html'),
   ('code','Soluciones a medida','Software pensado para cómo trabajas.','soluciones-a-medida.html')]),
 ('Agentes de IA','c-cyan','Vende 24/7','Tu equipo crece sin crecer la nómina.',[
   ('bot','Recepción y seguimiento','Responde, califica y no deja enfriar a nadie.','agentes-ia.html#recepcion'),
   ('cal','Agenda y recordatorios','Citas confirmadas mientras tú trabajas.','agentes-ia.html#agenda'),
   ('coin','Cotización y cobranza','Propuestas y recordatorios de pago a tiempo.','agentes-ia.html#cotizacion')]),
]
def header(cur=''):
    cols=''
    for col,cls,goal,sub,opts in SOL:
        o=''.join(f'<a class="m-opt" href="{h}"><span class="m-ic">{ic(i)}</span><span><b>{t}</b><small>{d}</small></span></a>' for i,t,d,h in opts)
        head=f'<a href="agentes-ia.html" style="color:inherit"><h5>{col} ›</h5></a>' if 'Agentes' in col else (f'<a href="paginas-web.html" style="color:inherit"><h5>{col} ›</h5></a>' if 'Presencia' in col else f'<h5>{col}</h5>')
        cols+=f'<div class="mega-col {cls}">{head}<div class="goal">{goal}</div><div class="goal-sub">{sub}</div>{o}</div>'
    mob=''
    for col,cls,goal,sub,opts in SOL:
        mob+=f'<div class="grp {cls}"><h6>{goal}</h6>'+''.join(f'<a class="m-opt" href="{h}"><span class="m-ic">{ic(i)}</span><span><b>{t}</b><small>{d}</small></span></a>' for i,t,d,h in opts)+'</div>'
    curc=lambda k:' current' if cur==k else ''
    return f'''<header class="hdr" id="hdr">
  <div class="wrap hdr-in">
    <a href="index.html" class="logo" aria-label="Nódulo, ir al inicio"><img class="logo-img" src="assets/img/logo-nodulo.webp" alt="Nódulo · Conecta · Automatiza · Potencia" width="165" height="46"></a>
    <nav class="nav" aria-label="Principal">
      <div class="nav-item" data-menu>
        <button class="nav-link{curc('sol')}" aria-expanded="false">Soluciones <svg class="chev"><use href="#i-chev"/></svg></button>
        <div class="mega" role="region" aria-label="Soluciones"><div class="mega-card mega-sol">{cols}
          <div class="mega-side"><span class="eyebrow">¿No sabes por dónde empezar?</span><p>En una conversación revisamos tu negocio y te decimos qué te conviene primero. Sin tecnicismos.</p><a href="#cta" class="btn btn-primary">Agenda tu diagnóstico {ARROW}</a>
          <div class="soon">Próximamente: <a href="oficina-virtual-3d.html">Oficina Virtual 3D</a> · <a href="academia.html">Academia</a> (2027)</div></div>
        </div></div>
      </div>
      <div class="nav-item" data-menu>
        <button class="nav-link" aria-expanded="false">Tu negocio <svg class="chev"><use href="#i-chev"/></svg></button>
        <div class="mega" role="region" aria-label="Tu negocio"><div class="mega-card mega-sec"><div class="sec-list" id="secList"><h5>Sectores</h5></div><div class="sec-card" id="secCard"></div></div></div>
      </div>
      <div class="nav-item"><a class="nav-link{curc('precios')}" href="precios.html">Precios</a></div>
      <div class="nav-item has-sm" data-menu>
        <button class="nav-link{' current' if cur in ('o3d','acad') else ''}" aria-expanded="false">Próximamente <span class="tag-soon">2027</span> <svg class="chev"><use href="#i-chev"/></svg></button>
        <div class="mega mega-sm" role="region" aria-label="Próximamente"><div class="mega-card mega-res"><h5 class="res-h">En desarrollo · 2027</h5><a class="m-opt" href="oficina-virtual-3d.html"><span class="m-ic">{ic("cube")}</span><span><b>Oficina Virtual 3D</b><small>Tu equipo de IA en un espacio 3D</small></span></a><a class="m-opt" href="academia.html"><span class="m-ic">{ic("cap")}</span><span><b>Academia Nódulo</b><small>Cursos y formación con IA</small></span></a></div></div>
      </div>
      <div class="nav-item"><a class="nav-link{curc('nos')}" href="nosotros.html">Nosotros</a></div>
      <div class="nav-item has-sm" data-menu>
        <button class="nav-link{curc('rec')}" aria-expanded="false">Recursos <svg class="chev"><use href="#i-chev"/></svg></button>
        <div class="mega mega-sm" role="region" aria-label="Recursos"><div class="mega-card mega-res"><h5 class="res-h">Recursos</h5><a class="m-opt" href="/blog"><span class="m-ic">{ic("book")}</span><span><b>Blog · Nódulo Insights</b><small>Guías de IA y automatización</small></span></a><a class="m-opt" href="faq.html"><span class="m-ic">{ic("book")}</span><span><b>Preguntas frecuentes</b><small>Respuestas rápidas</small></span></a><a class="m-opt" href="aplica.html"><span class="m-ic">{ic("store")}</span><span><b>Tu negocio por sector</b><small>Ejemplos en vivo</small></span></a><h5 class="res-h">Legal</h5><a class="m-opt" href="terminos.html"><span class="m-ic">{ic("shield")}</span><span><b>Términos y condiciones</b><small>Reglas de uso del sitio</small></span></a><a class="m-opt" href="datos.html"><span class="m-ic">{ic("users")}</span><span><b>Tratamiento de datos</b><small>Ley 1581 de 2012</small></span></a><a class="m-opt" href="cookies.html"><span class="m-ic">{ic("eye")}</span><span><b>Cookies y privacidad</b><small>Seguridad y cookies</small></span></a><a class="m-opt" href="aviso-legal.html"><span class="m-ic">{ic("award")}</span><span><b>Aviso legal</b><small>Propiedad intelectual</small></span></a></div></div>
      </div>
    </nav>
    <div class="hdr-cta">
      <div class="lang" data-noi18n role="group" aria-label="Language / Idioma"><button type="button" data-lang="es" aria-label="Español">ES</button><button type="button" data-lang="en" aria-label="English">EN</button></div>
      <a href="login.html" class="hdr-dash" aria-label="Ingresar al dashboard de clientes"><svg><use href="#i-login"/></svg><span>Dashboard</span></a>
    </div>
    <button class="burger" id="burger" aria-label="Abrir menú" aria-expanded="false"><span></span></button>
  </div>
  <div class="mnav" id="mnav">
    <div class="acc"><button>Soluciones <svg><use href="#i-chev"/></svg></button><div class="acc-body"><div>{mob}</div></div></div>
    <div class="acc"><button>Tu negocio <svg><use href="#i-chev"/></svg></button><div class="acc-body"><div><div class="chips" id="mChips"></div></div></div></div>
    <div class="acc"><a href="precios.html">Precios</a></div>
    <div class="acc"><button>Recursos <svg><use href="#i-chev"/></svg></button><div class="acc-body"><div><div class="grp"><a class="m-opt" href="/blog"><span class="m-ic">{ic("book")}</span><span><b>Blog · Nódulo Insights</b><small>Guías de IA y automatización</small></span></a><a class="m-opt" href="faq.html"><span class="m-ic">{ic("book")}</span><span><b>Preguntas frecuentes</b><small>Respuestas rápidas</small></span></a><a class="m-opt" href="aplica.html"><span class="m-ic">{ic("store")}</span><span><b>Tu negocio por sector</b><small>Ejemplos en vivo</small></span></a><a class="m-opt" href="terminos.html"><span class="m-ic">{ic("shield")}</span><span><b>Términos y condiciones</b><small>Reglas de uso del sitio</small></span></a><a class="m-opt" href="datos.html"><span class="m-ic">{ic("users")}</span><span><b>Tratamiento de datos</b><small>Ley 1581 de 2012</small></span></a><a class="m-opt" href="cookies.html"><span class="m-ic">{ic("eye")}</span><span><b>Cookies y privacidad</b><small>Seguridad y cookies</small></span></a><a class="m-opt" href="aviso-legal.html"><span class="m-ic">{ic("award")}</span><span><b>Aviso legal</b><small>Propiedad intelectual</small></span></a></div></div></div></div>
    <div class="acc"><button>Próximamente <span class="tag-soon">2027</span> <svg><use href="#i-chev"/></svg></button><div class="acc-body"><div><div class="grp"><a class="m-opt" href="oficina-virtual-3d.html"><span class="m-ic">{ic("cube")}</span><span><b>Oficina Virtual 3D</b><small>Tu equipo de IA en un espacio 3D</small></span></a><a class="m-opt" href="academia.html"><span class="m-ic">{ic("cap")}</span><span><b>Academia Nódulo</b><small>Cursos y formación con IA</small></span></a></div></div></div></div>
    <div class="acc"><a href="nosotros.html">Nosotros</a></div>
    <div class="lang lang-m" data-noi18n role="group" aria-label="Language / Idioma"><button type="button" data-lang="es">Español</button><button type="button" data-lang="en">English</button></div>
    <a href="#cta" class="btn btn-primary">Agenda tu diagnóstico {ARROW}</a>
    <a href="#whatsapp" class="btn btn-ghost"><svg><use href="#i-wa"/></svg> Escríbenos por WhatsApp</a>
    <a href="login.html" class="btn btn-ghost"><svg><use href="#i-login"/></svg> Ingresar al dashboard</a>
  </div>
</header>'''

FOOTER='''<footer>
  <div class="wrap">
    <div class="ft">
      <div><a href="index.html" class="logo" style="margin-bottom:18px"><img class="logo-img" src="assets/img/logo-nodulo.webp" alt="Nódulo" width="200" height="56" style="height:56px"></a><p style="max-width:300px">Ecosistema digital para negocios en Colombia: presencia digital, automatización y agentes de IA.</p></div>
      <div><h6>Presencia digital</h6><ul><li><a href="paginas-web.html">Páginas web</a></li><li><a href="precios.html">Precios</a></li></ul></div>
      <div><h6>Automatización e IA</h6><ul><li><a href="nodulo-conversa.html">Nódulo Conversa</a></li><li><a href="flujos-y-procesos.html">Flujos y procesos</a></li><li><a href="soluciones-a-medida.html">Soluciones a medida</a></li><li><a href="agentes-ia.html">Agentes de IA</a></li></ul></div>
      <div><h6>Nódulo</h6><ul><li><a href="nosotros.html">Nosotros</a></li><li><a href="oficina-virtual-3d.html">Oficina 3D · 2027</a></li><li><a href="academia.html">Academia · 2027</a></li><li><a href="aplica.html">Tu negocio por sector</a></li><li><a href="faq.html">Preguntas frecuentes</a></li><li><a href="login.html">Ingresar al dashboard</a></li></ul></div>
      <div><h6>Legal</h6><ul><li><a href="terminos.html">Términos y condiciones</a></li><li><a href="datos.html">Tratamiento de datos</a></li><li><a href="cookies.html">Cookies y privacidad</a></li><li><a href="aviso-legal.html">Aviso legal</a></li></ul></div>
    </div>
    <div class="ft-bot"><span>© 2026 Nódulo Ecosistema Digital · Todos los derechos reservados · Barranquilla, Colombia · <a href="mailto:noduloecosistemadigital@gmail.com">noduloecosistemadigital@gmail.com</a> · <a href="https://wa.me/573011288232" target="_blank" rel="noopener">301 128 8232</a></span><span class="slogan">CONECTA · AUTOMATIZA · POTENCIA</span></div>
  </div>
</footer>
'''

def cta(h='Tú pones el negocio. <span class="grad-text">Nosotros conectamos lo digital.</span>', p='Un ecosistema donde todo se conecta y fluye para hacer crecer tu negocio. En el diagnóstico revisamos cómo atiendes, vendes y te muestras hoy, y te decimos por dónde empezar.'):
    return f'''<section class="cta" id="cta"><div class="wrap"><div class="cta-box" id="ctaBox"><div class="cta-spot"></div>
<span class="eyebrow">Hablemos de tu negocio</span><h2 class="split-words">{h}</h2><p>{p}</p>
<div class="hero-ctas"><a href="#cta" class="btn btn-primary magnetic"><span>Agenda tu diagnóstico</span> {ARROW}</a><a href="#whatsapp" id="whatsapp" class="btn btn-ghost"><svg><use href="#i-wa"/></svg> Escríbenos por WhatsApp</a></div></div></div></section>'''

HIDDEN={'tienda-virtual.html','dashboards.html','oficina-virtual-3d.html','academia.html'}  # ocultas en esta fase inicial (no eliminadas)
def page(fn,title,desc,body,cur='',light=False,loader=False):
    html=f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/img/isotipo-nodulo.webp">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/nodulo.css">
<script>try{{history.scrollRestoration='manual'}}catch(e){{}}if(!location.hash){{window.scrollTo(0,0);addEventListener('load',()=>setTimeout(()=>scrollTo(0,0),0))}}</script>
</head>
<body{' class="light"' if light else ''}>
<script src="assets/i18n.js"></script>
{SPRITE}
{P['loader'] if loader else ''}
{header(cur)}
{body}
{FOOTER}
<script src="assets/nodulo.js"></script>
</body>
</html>'''
    if fn in HIDDEN:
        os.makedirs(_os.path.join(_os.path.dirname(R),'hidden-pages')+'/',exist_ok=True); open(_os.path.join(_os.path.dirname(R),'hidden-pages')+'/'+fn,'w').write(html)
    else:
        open(OUT+fn,'w').write(html)

# ---------- bloques reutilizables ----------
def phero(area,crumbs,eyebrow,h1,lead,photo,hint,floats='',ctas=None,visual=None):
    cr=' <span>/</span> '.join(f'<a href="{h}">{t}</a>' if h else f'<b style="font-weight:500;color:#fff">{t}</b>' for t,h in crumbs)
    c=ctas or f'<a href="#cta" class="btn btn-primary magnetic"><span>Agenda tu diagnóstico</span> {ARROW}</a><a href="precios.html" class="btn btn-ghost">Ver precios</a>'
    vis=visual or f'<div class="photo" data-photo="{photo}" data-hint="{hint}"><div class="img"></div></div>{floats}'
    return f'''<section class="phero {area}"><div class="wrap">
<nav class="crumbs h-in" style="--d:0" aria-label="Ruta">{cr}</nav>
<div class="phero-grid"><div>
<span class="eyebrow h-in" style="--d:1">{eyebrow}</span>
<h1 class="h-in" style="--d:2">{h1}</h1>
<p class="lead h-in" style="--d:3">{lead}</p>
<div class="hero-ctas small h-in" style="--d:4">{c}</div></div>
<div class="phero-visual h-in" style="--d:3">{vis}</div></div></div></section>'''

def benefits(area,eyebrow,h2,p,items,cid=''):
    cards=''.join(f'<div class="bcard rv{" d"+str(k%4) if k%4 else ""}"><span class="bnum">0{k+1}</span><span class="bi">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for k,(i,t,d) in enumerate(items))
    return f'''<section class="sec {area}"{f' id="{cid}"' if cid else ''}><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">{eyebrow}</span><h2 class="rv d1">{h2}</h2><p class="rv d2 muted">{p}</p></div><div class="bgrid">{cards}</div></div></section>'''

def plan_card(name,desc,prices,feats,hot=False,tag='',btn='Agenda tu diagnóstico'):
    pr=''.join(f'<div class="price"><small>{l}</small><span class="amt">{a}</span> <span class="per">{pe}</span></div>' for l,a,pe in prices)
    f=''.join(f'<li>{ic("check")}{x}</li>' for x in feats)
    return f'''<div class="plan rv{' hot' if hot else ''}">{f'<span class="tagp">{tag}</span>' if tag else ''}<h3>{name}</h3><p class="pdesc">{desc}</p>{pr}<ul class="checks">{f}</ul><a href="#cta" class="btn {'btn-primary' if hot else 'btn-ghost'}">{btn} {ARROW}</a></div>'''

def plans_sec(area,*args,**kw):
    return f'''<section class="sec tight {area}" id="planes"><div class="wrap"><div class="pro-box rv"><span class="bi">{ic('coin')}</span><div><b>¿Cuánto cuesta?</b><p>Consulta los planes y precios oficiales de esta solución en nuestra página de precios.</p></div><a href="precios.html" class="btn btn-primary">Ver precios {ARROW}</a></div></div></section>'''

PRO_BOX=f'''<div class="pro-box rv"><span class="bi" style="--ac:#8B5CF6;--ac2:rgba(139,92,246,.18)">{ic('spark')}</span><div><b>Versión PRO · a cotización</b><p>Animación avanzada, videos avanzados, SEO profesional, integraciones y conexiones, más páginas o productos, CRM o agente de IA.</p></div><a href="#cta" class="btn btn-ghost">Cotizar PRO</a></div>'''
NOTE_PD='Precios finales en pesos colombianos. La mensualidad incluye hosting, dominio, copias de seguridad, soporte y pequeños cambios. Permanencia de 6 meses. Implementación: 50 % al firmar y 50 % al salir en vivo.'

def method(area=''):
    S=[('CONECTA','Diagnóstico','Entendemos tu negocio, tus canales y tus procesos. Definimos la línea base.','Semanas 1–2'),
       ('DISEÑA','Arquitectura','Diseñamos la solución y tú la apruebas antes de construir.','Semanas 2–4'),
       ('AUTOMATIZA','Implementación','Construimos, conectamos y capacitamos a tu equipo.','Semanas 4–10'),
       ('POTENCIA','Acompañamiento','Medimos, ajustamos y mejoramos contigo cada mes.','Mensual')]
    st=''.join(f'<div class="step"><div class="sn">{k+1}</div><small>{a}</small><h3>{b}</h3><p>{c}</p><span class="when">{d}</span></div>' for k,(a,b,c,d) in enumerate(S))
    return f'''<section class="sec {area}"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Cómo trabajamos</span><h2 class="rv d1">Un proceso claro, <span class="grad-text">de principio a fin.</span></h2><p class="rv d2 muted">Tiempos referenciales; se ajustan al alcance de cada proyecto.</p></div><div class="steps">{st}</div></div></section>'''

def faq(items,area=''):
    d=''.join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q,a in items)
    return f'''<section class="sec {area}"><div class="wrap"><div class="sec-head"><span class="eyebrow rv">Preguntas frecuentes</span><h2 class="rv d1">Lo que nos suelen preguntar</h2></div><div class="faq">{d}</div></div></section>'''

ALL=[('web','Páginas webs para emprendedores y empresas','Landing page y web corporativa.','paginas-web.html','area-blue'),
     ('chat','Nódulo Conversa','Todos tus canales en una bandeja.','nodulo-conversa.html','area-violet'),
     ('flow','Flujos y procesos','Lo repetitivo se hace solo.','flujos-y-procesos.html','area-violet'),
     ('code','Soluciones a medida','Software para cómo trabajas.','soluciones-a-medida.html','area-violet'),
     ('bot','Agentes de IA','Atienden, agendan y cotizan 24/7.','agentes-ia.html','area-cyan')]
def related(cur):
    c=''.join(f'<a class="rcard {a} rv" href="{h}"><span class="bi">{ic(i)}</span><b>{t}</b><span>{d}</span><span class="go">Ver solución {ARROW}</span></a>' for i,t,d,h,a in ALL if h!=cur)
    return f'''<section class="sec tight"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Todo se conecta</span><h2 class="rv d1">Combínalo con otras soluciones</h2></div><div class="rel">{c}</div></div></section>'''

SECT=[('Comercio','s01'),('Belleza','s02'),('Restaurantes','s03'),('Salud','s04'),('Inmobiliaria','s05'),('Servicios profesionales','s06'),('Gimnasios','s07'),('Educación','s08'),('Veterinarias','s09')]
def sectors(area,h2='Funciona para cualquier negocio que atienda personas'):
    ch=''.join(f'<a href="#cta">{n}</a>' for n,_ in SECT)
    return f'''<section class="sec tight {area}"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Ideal para</span><h2 class="rv d1">{h2}</h2></div><div class="sector-chips rv">{ch}</div></div></section>'''

def split(area,eyebrow,h2,p,checks,visual,rev=False,cid=''):
    ck=''.join(f'<li>{ic("check")}{x}</li>' for x in checks)
    txt=f'<div><span class="eyebrow rv">{eyebrow}</span><h2 class="rv d1" style="font-size:clamp(1.9rem,3.4vw,2.8rem);margin:14px 0 14px">{h2}</h2><p class="rv d2 muted">{p}</p><ul class="checks rv d2">{ck}</ul></div>'
    v=f'<div class="rv">{visual}</div>'
    return f'''<section class="sec {area}"{f' id="{cid}"' if cid else ''}><div class="wrap split">{v+txt if not rev else txt+v}</div></section>'''

exec(open(B+'pages_content.py').read())
exec(open(B+'pages_content3.py').read())
print('ok')
import glob as _g
for _f in _g.glob(OUT+'*.html'):
    _s=open(_f).read()
    _s=_s.replace("$('tS').textContent=d.n.toLowerCase()","$('tS').textContent=(window.__nodT?window.__nodT(d.n):d.n).toLowerCase()")
    if 'class="plat"' in _s and '</head>' in _s:
        _s=_s.replace('</head>','<style>.plat{min-width:0;flex-wrap:wrap}.plat>*{min-width:0}.grid>.card{min-width:0}.grid{min-width:0}</style></head>',1)
    if 'function nodoAnswer(q){' in _s:
        _s=_s.replace('function nodoAnswer(q){','function nodoAnswer(q){q=window.__nodPQ?window.__nodPQ(q):q;var r=__nodoAns0(q);return window.__nodPA?window.__nodPA(r):r}function __nodoAns0(q){',1)
        _s=_s.replace("function toast(t){const e=document.getElementById('toast');e.textContent=t;","function toast(t){const e=document.getElementById('toast');e.textContent=(window.__nodTM?window.__nodTM(t):t);",1)
    if "MD.querySelector('#mdD')" in _s:
        _T="(window.__nodT||function(x){return x})"
        _s=_s.replace("MD.querySelector('#mdT').textContent=T[0]","MD.querySelector('#mdT').textContent="+_T+"(T[0])")
        _s=_s.replace("MD.querySelector('#mdD').textContent=T[1]","MD.querySelector('#mdD').textContent="+_T+"(T[1])")
        _s=_s.replace("MD.querySelector('#mdCo').textContent=c.n","MD.querySelector('#mdCo').textContent="+_T+"(c.n)")
        _s=_s.replace("c.sedes.map(s=>s[0]).join(', ')","c.sedes.map(s=>"+_T+"(s[0])).join(', ')")
        _s=_s.replace("aria-label=\"${series.map(x=>x.n).join(' y ')} por mes\"","aria-label=\"${"+_T+"(series.map(x=>x.n).join(' y ')+' por mes')}\"")
    if 'function answer(text){' in _s:
        _s=_s.replace('function answer(text){','function answer(text){if(window.__nodQ)text=window.__nodQ(text);',1)
        _s=_s.replace('const BAD=[','window.__nodKB={KB:KB,SMALL:SMALL};window.__nodAns=answer;const BAD=[',1)
        _s=_s.replace("WA_TEXT='Hola, vengo del sitio web de Nódulo y quiero hablar con un asesor.';","WA_TEXT=(window.NODI18N&&NODI18N.lang()==='en')?'Hi, I came from the Nódulo website and would like to talk to an advisor.':'Hola, vengo del sitio web de Nódulo y quiero hablar con un asesor.';",1)
    _s=_s.replace('href="#whatsapp"','href="https://wa.me/573011288232" target="_blank" rel="noopener"').replace('573000000000','573011288232')
    open(_f,'w').write(_s)

# ---- Nodo (carita) en TODAS las páginas, salvo el panel (que trae su propio Nodo) ----
_src=open(OUT+'faq.html').read()
_i=_src.find('<div id="nodoW">');_st=_src.rfind('<style',0,_i);_en=_src.find('</script>',_i)+9
_blk=_src[_st:_en]

import re as _re2
def _kb(_blk):
    _blk=_re2.sub(r"• \$\{L\('[^']*','Presencia digital y dashboards'\)\}: landing pages, sitios, tiendas virtuales y dashboards\.","• ${L('paginas-web.html','Presencia digital')}: páginas webs para emprendedores y empresas (landing page y web corporativa).",_blk,count=1)
    _blk=_re2.sub(r"   \{k:\['pagina web'.*?\n","   {k:['pagina web','sitio web','landing','web','pagina','web corporativa','portafolio de paginas'],a:`En ${L('paginas-web.html','Páginas webs para emprendedores y empresas')} hacemos landing pages y webs corporativas con diseño premium. En esa página encuentras un portafolio de ideas por sector. Los precios oficiales están en ${L('precios.html','Precios')}.`},\n",_blk,count=1)
    _blk=_re2.sub(r"   \{k:\['dashboard'.*?\n","   {k:['dashboard','tablero','indicadores','tienda virtual','tienda online','ecommerce','e commerce','vender en linea','software','software a medida','datos','reportes'],a:`Por ahora nos enfocamos en páginas web, automatización y agentes de IA. Si necesitas una tienda en línea, un tablero de indicadores o software más específico, cuéntanos tu caso y un asesor te orienta. Mira también ${L('soluciones-a-medida.html','Soluciones a medida')}.`},\n",_blk,count=1)
    _blk=_blk.replace('presencia digital y dashboards','páginas webs para emprendedores y empresas')
    _blk=conv_txt(_blk)
    return _blk
_blk=_kb(_blk)
assert "Por ahora nos enfocamos" in _blk and "tiendas virtuales y dashboards" not in _blk and "Páginas webs para emprendedores" in _blk
for _a,_b in [("'oficina.html'","'oficina-virtual-3d.html'"),("'linea-web.html'","'paginas-web.html'"),("'linea-agentes-ia.html'","'agentes-ia.html'"),("'linea-crm.html'","'nodulo-conversa.html'")]:
    _blk=_blk.replace("L("+_a,"L("+_b)
_blk=_blk.replace('<b>¡Hola! Soy Nodo.</b>¿Te ayudo a encontrar la solución para tu negocio?','<b>¡Hola! Soy Nodo.</b>Resuelvo tus dudas sobre Nódulo o te conecto con un asesor por WhatsApp.')
_blk=_blk.replace("setTimeout(()=>{if(!started){$('nwTip').hidden=false;mood('s-happy');setTimeout(()=>mood('s-idle'),1800);}},reduce?800:3500);","setTimeout(()=>{if(!started){$('nwTip').hidden=false;mood('s-happy');setTimeout(()=>mood('s-idle'),1800);setTimeout(()=>{$('nwTip').hidden=true},6000);}},reduce?800:1500);")
_blk=_blk.replace('Responde solo con la información de este sitio.</div>','Responde solo con la información de este sitio.</div>\n    <a class="nw-wl" href="https://wa.me/573011288232" target="_blank" rel="noopener">¿Prefieres una persona? Escríbenos por WhatsApp · +57 301 128 8232</a>',1)
_blk=_blk.replace('</style>','#nodoW .nw-wl{display:block;margin:0 14px 12px;padding:9px 12px;border-radius:12px;background:rgba(37,211,102,.14);border:1px solid rgba(37,211,102,.4);color:#86efac;font-size:12.5px;text-align:center;text-decoration:none}#nodoW .nw-wl:hover{background:rgba(37,211,102,.24)}</style>',1)
import re as _re
_a=_blk.find('  function reply(text){');_b=_blk.find('  const CH=[')
assert _a>0 and _b>_a
_blk=_blk[:_a]+open(B+'nodo_llm.js').read()+_blk[_b:]
assert 'nw-wl' in _blk and "6000" in _blk
for _f in _g.glob(OUT+'*.html'):
    if _f.endswith('panel.html'):continue
    _s=open(_f).read()
    if 'id="nodoW"' in _s:
        _i2=_s.find('<div id="nodoW">');_a2=_s.rfind('<style',0,_i2);_b2=_s.find('</script>',_i2)+9
        _s=_s[:_a2]+_blk+_s[_b2:]
    else:
        _s=_s.replace('</body>',_blk+'</body>',1)
    open(_f,'w').write(_s)

# ---- Captura de nombre e interés antes de WhatsApp (todas las páginas) ----
_lead=open(B+'lead.html').read()
for _f in _g.glob(OUT+'*.html'):
    _s=open(_f).read()
    if 'id="nlScript"' not in _s:
        _s=_s.replace('</body>',_lead+'</body>',1)
    open(_f,'w').write(_s)

# ---- Próximamente (Oficina Virtual 3D y Academia): desarrollo futuro, no visible al público ----
def _hide_soon(s):
    R_=re.S
    s=re.sub(r'\s*<div class="soon">Próximamente:.*?</div>(?=</div>)','',s,flags=R_)
    s=re.sub(r'\s*<div class="nav-item has-sm" data-menu>\s*<button[^>]*>Próximamente.*?<b>Academia Nódulo</b>.*?</a></div></div>\s*</div>','',s,flags=R_)
    s=re.sub(r'\s*<div class="acc"><button>Próximamente.*?<b>Academia Nódulo</b>.*?</a></div></div></div></div>','',s,flags=R_)
    s=re.sub(r'<li><a href="oficina-virtual-3d\.html">Oficina 3D · 2027</a></li><li><a href="academia\.html">Academia · 2027</a></li>','',s)
    s=re.sub(r'<div class="dd"><a href="#top"[^>]*>Próximamente.*?marzo 2027</small></span></a></div></div>','',s,flags=R_)
    s=re.sub(r'<span class="mh">PRÓXIMAMENTE</span>.*?marzo 2027</span></a>','',s,flags=R_)
    s=s.replace(' · <a href="oficina-virtual-3d.html" target="_blank" rel="noopener">Oficina Virtual 3D</a>','')
    s=re.sub(r'<a href="oficina-virtual-3d\.html"><g transform.*?</g></a>\s*','',s,flags=R_)
    s=re.sub(r'<a href="academia\.html"><g transform.*?</g></a>\s*','',s,flags=R_)
    s=s.replace(' Y estamos construyendo la Oficina Virtual 3D y la Academia Nódulo.','')
    s=s.replace("<br>• En desarrollo: ${L('oficina-virtual-3d.html','Oficina Virtual 3D')} y ${L('academia.html','Academia Nódulo')}.",'')
    s=re.sub(r"\n   \{k:\['oficina','oficina virtual'.*?\n","\n",s,flags=R_)
    s=re.sub(r"\n   \{k:\['academia','curso'.*?\n","\n",s,flags=R_)
    s=s.replace("oficina-virtual-3d.html (Oficina Virtual 3D, próximamente), academia.html (Academia, próximamente), ",'')
    s=s.replace(",'Oficina 3D','Hablar con un asesor']",",'Hablar con un asesor']")
    s=s.replace(', la Oficina 3D, la Academia o lo que necesites',' o lo que necesites')
    s=s.replace("'Precios y planes','Oficina Virtual 3D','Academia Nódulo','Otro tema'","'Precios y planes','Otro tema'")
    s=re.sub(r'<a class="cat" href="#oficina"[^>]*><i></i>Oficina Virtual 3D</a>','',s)
    s=re.sub(r'<section class="fgroup reveal" id="oficina".*?</section>','',s,flags=R_)
    def _ld(m):
        try:
            d=json.loads(m.group(2))
            if isinstance(d,dict) and 'mainEntity' in d:
                d['mainEntity']=[q for q in d['mainEntity'] if not re.search('(?i)oficina|academia',json.dumps(q,ensure_ascii=False))]
            elif isinstance(d,dict) and '@graph' in d:
                for n in d['@graph']:
                    if isinstance(n,dict) and 'mainEntity' in n: n['mainEntity']=[q for q in n['mainEntity'] if not re.search('(?i)oficina|academia',json.dumps(q,ensure_ascii=False))]
            return m.group(1)+json.dumps(d,ensure_ascii=False)+m.group(3)
        except Exception: return m.group(0)
    s=re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',_ld,s,flags=R_)
    return s
for _f in _g.glob(OUT+'*.html'):
    _s=open(_f).read(); _n=_hide_soon(_s)
    if _n!=_s: open(_f,'w').write(_n)

# ---- Número oficial único (los legales v0.28 traen el anterior) ----
for _f in _g.glob(OUT+'*.html'):
    _s=open(_f).read()
    _n=_s.replace('573043838031','573011288232').replace('+57 304 383 8031','+57 301 128 8232').replace('304 383 8031','301 128 8232').replace('3043838031','3011288232')
    if _n!=_s:open(_f,'w').write(_n)

# ---- Capa SEO (metadata, canonical, JSON-LD, imágenes, sitemap, robots, llms.txt) ----
import importlib.util as _iu
_sp=_iu.spec_from_file_location('seo',B+'seo.py');_seo=_iu.module_from_spec(_sp);_sp.loader.exec_module(_seo)
_SEO_DONE,_SEO_URLS=_seo.apply(OUT)
_seo.make404(OUT)
print('seo',len(_SEO_DONE),'páginas',len(_SEO_URLS),'en sitemap')
