import os as _os
R=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# -*- coding: utf-8 -*-
# Oficina Virtual 3D, Academia y Precios

# =================== OFICINA VIRTUAL 3D ===================
def box(x,y,w,h,z=26,screen=True):
    return f'<div class="box" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;--h:{z}px"><div class="t"></div><div class="f"></div><div class="s"></div><div class="f" style="bottom:auto;top:0;transform-origin:top;transform:rotateX(90deg)"></div><div class="s" style="right:auto;left:0;transform-origin:left;transform:rotateY(-90deg)"></div>{"<div class=scr></div>" if screen else ""}</div>'
DESKS=[ # zona, x,y,w,h, agente, color1,color2, desc, estado, kpi
 ('Ventas',70,80,150,80,'Agente Ventas','#3B82F6','#8B5CF6','Responde, cotiza y califica prospectos en todos los canales.','Atendiendo 3 chats','Pipeline al día'),
 ('Atención',400,80,150,80,'Agente Soporte','#22D3EE','#3B82F6','Resuelve preguntas frecuentes y escala lo que necesita criterio.','En línea','Tiempo de respuesta: segundos'),
 ('Contenido',50,290,130,90,'Agente Contenido','#8B5CF6','#3B82F6','Propone y redacta publicaciones para tus redes.','Redactando','3 borradores para aprobar'),
 ('Agenda',440,290,130,90,'Agente Agenda','#22D3EE','#8B5CF6','Agenda, confirma y recuerda citas.','Confirmando citas','Agenda de mañana lista'),
 ('Finanzas',80,480,150,80,'Agente Finanzas','#3B82F6','#22D3EE','Prepara recordatorios de pago y resume la cartera.','Revisando cartera','Reporte semanal enviado'),
 ('Supervisión',390,470,160,90,'Supervisor humano','#F8FAFC','#94A3B8','Aprueba, corrige o toma el control de una tarea en un clic.','Revisando 2 aprobaciones','Control total'),
]
scene=''
links=''
billsh=''
for k,(z,x,y,w,h,n,c1,c2,d,s,kp) in enumerate(DESKS):
    scene+=f'<div class="zone" style="left:{x-18}px;top:{y-28}px;width:{w+36}px;height:{h+50}px"><span>{z}</span></div>'
    scene+=box(x,y,w,h)
    cx,cy=x+w/2,y+h/2
    links+=f'<path d="M310 310 Q {(310+cx)/2+(20 if k%2 else -20)} {(310+cy)/2} {cx} {cy}"/>'
    human=' human' if 'humano' in n else ''
    scene+=f'<div class="agent3d" style="left:{cx}px;top:{cy}px"><i class="anc" style="--z:40px"></i></div>'
    billsh+=f'<div class="bill" data-n="{n}" data-d="{d}" data-s="{s}" data-k="{kp}"><div class="orb{human}" style="--c1:{c1};--c2:{c2};--dl:-{k*0.5}s"></div><span class="tagx"><i></i>{n}</span></div>'
core='<div class="core3d"><i class="anc" style="--z:20px"></i></div>'
billsh+='<div class="bill core" data-n="Núcleo Nódulo" data-d="Datos, memoria corporativa e integraciones: WhatsApp, redes, correo, agenda, CRM y hojas de cálculo." data-s="Conectado" data-k="Todo registrado"><img src="assets/img/isotipo-nodulo.webp" alt="Núcleo Nódulo"><span class="tagx"><i></i>Núcleo Nódulo</span></div>'
o3d=f'''<div class="o3d-stage" id="o3d" aria-label="Recreación interactiva de la Oficina Virtual 3D. Arrastra para girar.">
<div class="floor"><div class="floor-base"></div><svg class="links" viewBox="0 0 620 620">{links}</svg>{scene}{core}</div><div class="o3d-bills">{billsh}</div>
<div class="o3d-ui"><div class="o3d-info" id="o3dInfo"><b>Toca un agente</b><p>Cada empleado de IA tiene nombre, función, instrucciones, permisos y conocimiento propio. Tu equipo humano supervisa todo.</p></div><span class="o3d-hint">Arrastra para girar · Representación conceptual</span></div></div>'''
FEAT=[('cube','Espacio 3D navegable','Áreas por departamento que se recorren desde el navegador.'),('bot','Empleados de IA con rol','Nombre, función, instrucciones, permisos y conocimiento propio.'),('hand','Supervisión humana','Aprobar, corregir o tomar el control de una tarea en un clic.'),('chart','Tableros en vivo','Conversaciones, citas, ventas, tiempos y pendientes.'),('plug','Conectada a todo','WhatsApp, redes, correo, agenda, CRM y hojas de cálculo.'),('book','Memoria corporativa','Precios, políticas, catálogos y protocolos aprobados.')]
B_=f'''<section class="o3d-hero area-violet" style="position:relative;overflow:hidden"><div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div><div class="wrap" style="position:relative;z-index:2">
<nav class="crumbs h-in" style="--d:0"><a href="index.html">Inicio</a> <span>/</span> <b style="font-weight:500;color:#fff">Oficina Virtual 3D</b></nav>
<div style="text-align:center;max-width:820px;margin:0 auto">
<span class="soon-badge h-in" style="--d:1"><i></i>EN DESARROLLO · LANZAMIENTO 2027</span>
<h1 class="h-in" style="--d:2;font-size:clamp(2.4rem,5vw,4.2rem);margin:22px 0 18px;text-wrap:balance">Una oficina que trabaja <span class="grad-text">mientras tu equipo decide.</span></h1>
<p class="lead h-in" style="--d:3;color:#CBD5E1;margin:0 auto;max-width:640px">Un espacio digital en tres dimensiones donde verás, en tiempo real, a tus empleados de IA atender clientes, agendar citas, crear contenido y reportar resultados, siempre bajo la supervisión de tu equipo.</p>
<p class="h-in" style="--d:4;margin-top:14px;font-size:.86rem;color:#C4B5FD">Aún no está disponible. Esto es una vista previa de cómo será.</p></div>
<div class="h-in" style="--d:5">{o3d}</div></div></section>'''
B_+=f'''<section class="sec area-violet"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Lo que podrás hacer</span><h2 class="rv d1">Ver y dirigir el trabajo de tu IA <span class="grad-text">como nunca antes.</span></h2></div><div class="bgrid">{''.join(f'<div class="bcard rv"><span class="bi">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i,t,d in FEAT)}</div></div></section>'''
STEPS=[('1','Entra una solicitud','Por cualquier canal: WhatsApp, redes, correo o web.'),('2','El agente la ejecuta','El empleado de IA responsable la toma y la resuelve.'),('3','Escala si hace falta','Si requiere criterio humano, pasa al supervisor.'),('4','Todo queda medido','Registrado tarea por tarea en el tablero.')]
B_+=f'''<section class="sec area-violet"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Proceso de una tarea</span><h2 class="rv d1">Así fluye el trabajo <span class="grad-text">dentro de la oficina.</span></h2></div><div class="steps">{''.join(f'<div class="step"><div class="sn">{a}</div><h3>{b}</h3><p>{c}</p></div>' for a,b,c in STEPS)}</div></div></section>'''
ROWS=[('Horario','Jornada laboral','24/7'),('Escalar','Contratar y capacitar','Activar un nuevo agente'),('Control','Por percepción','Indicadores en vivo'),('Conocimiento','En cada persona','Centralizado'),('Trazabilidad','Parcial','Total, tarea por tarea')]
B_+=f'''<section class="sec tight area-violet"><div class="wrap" style="max-width:900px"><div class="sec-head"><span class="eyebrow rv">Comparación</span><h2 class="rv d1">Oficina tradicional vs. Oficina Nódulo</h2></div><div class="rv"><table class="cmp"><thead><tr><th></th><th>Tradicional</th><th>Oficina Nódulo</th></tr></thead><tbody>{''.join(f'<tr><td><b style="font-weight:600">{a}</b></td><td class="muted">{b}</td><td>{c}</td></tr>' for a,b,c in ROWS)}</tbody></table></div></div></section>'''
B_+=f'''<section class="sec area-violet"><div class="wrap" style="text-align:center;max-width:720px"><span class="soon-badge rv"><i></i>LISTA DE ESPERA</span><h2 class="rv d1" style="font-size:clamp(2rem,3.6vw,3rem);margin:18px 0 12px">Sé de los primeros <span class="grad-text">en entrar.</span></h2><p class="rv d2 muted">Déjanos tu correo y te avisamos cuando abramos la Oficina Virtual 3D.</p>
<form class="wait rv" style="margin:24px auto 0" novalidate><label for="w1">Correo</label><input id="w1" type="email" required placeholder="tu@correo.com"><button class="btn btn-primary" type="submit">Avísame</button></form><p class="wait-ok">Gracias. Te escribiremos cuando esté lista. (Prototipo: el formulario aún no envía datos.)</p></div></section>'''
B_+=cta('Mientras tanto, <span class="grad-text">empieza a conectar tu negocio.</span>','Los agentes de IA y la automatización ya están disponibles. Serán la base de tu oficina virtual.')
page('oficina-virtual-3d.html','Oficina Virtual 3D · Nódulo (2027)','Vista previa de la Oficina Virtual 3D de Nódulo: empleados de IA trabajando bajo supervisión humana. Lanzamiento 2027.',B_,cur='o3d')

# =================== ACADEMIA (fondo claro) ===================
FMT=[('play','Cursos','Clases prácticas en video, a tu ritmo.'),('book','Ebooks','Guías paso a paso para aplicar en tu negocio.'),('eye','Videos','Contenido corto para aprender algo nuevo hoy.'),('award','Diplomados virtuales','Programas completos con certificado.')]
TOP=[('IA para tu negocio','Desde cero: qué es, qué no es y por dónde empezar.','rgba(59,130,246,.55)'),('WhatsApp que vende','Atención, catálogo y seguimiento por chat.','rgba(34,211,238,.45)'),('Automatiza tu operación','Flujos simples que te devuelven tiempo.','rgba(139,92,246,.55)'),('Agentes de IA para pymes','Diseña, entrena y supervisa tu primer agente.','rgba(34,211,238,.45)'),('Decide con datos','Indicadores y dashboards para gerentes.','rgba(59,130,246,.55)'),('Tu marca en digital','Web, redes y contenido con propósito.','rgba(139,92,246,.55)')]
B_=phero('area-violet acad-hero',[('Inicio','index.html'),('Academia','')],'Academia Nódulo · Próximamente',
  'Aprende a trabajar <span class="grad-text">con IA en tu negocio.</span>',
  'Cursos, ebooks, videos y diplomados virtuales para dueños de negocio y equipos que quieren usar la tecnología sin complicarse. Explicado en palabras de negocio.',
  '09-academia','Persona aprendiendo en su portátil, espacio luminoso · horizontal ≥1600px',
  ctas=f'<a href="#lista" class="btn btn-primary magnetic"><span>Quiero enterarme</span> {ARROW}</a><a href="#formatos" class="btn btn-ghost">Qué vas a encontrar</a>')
B_=B_.replace('<p class="lead h-in" style="--d:3">','<span class="tag-soon h-in" style="--d:1;font-size:.72rem;padding:5px 12px">LANZAMIENTO ESTIMADO · MARZO 2027</span><p class="lead h-in" style="--d:3;margin-top:14px">',1)
B_=B_.replace('<div class="hero-ctas small h-in" style="--d:4">','<div class="count h-in" style="--d:4" id="countdown"></div><div class="hero-ctas small h-in" style="--d:5">',1)
B_+=f'''<section class="sec" id="formatos"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Formatos</span><h2 class="rv d1">Aprende como <span class="grad-text">mejor te funcione.</span></h2></div><div class="formats">{''.join(f'<div class="fmt rv d{k}"><span class="bi">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for k,(i,t,d) in enumerate(FMT))}</div></div></section>'''
B_+=f'''<section class="sec" style="padding-top:20px"><div class="wrap"><div class="sec-head left"><span class="eyebrow rv">Temas en preparación</span><h2 class="rv d1">Lo que estamos <span class="grad-text">preparando para ti.</span></h2><p class="rv d2">Los títulos y contenidos finales pueden cambiar antes del lanzamiento.</p></div><div class="topics">{''.join(f'<div class="topic rv d{k%3}" style="--tc:{c}"><small>Próximamente</small><b>{t}</b><span>{d}</span></div>' for k,(t,d,c) in enumerate(TOP))}</div></div></section>'''
B_+=f'''<section class="sec" id="lista"><div class="wrap" style="text-align:center;max-width:720px"><span class="eyebrow rv">Lista de espera</span><h2 class="rv d1" style="font-size:clamp(2rem,3.6vw,3rem);margin:16px 0 12px">Entérate primero <span class="grad-text">del lanzamiento.</span></h2><p class="rv d2">Déjanos tu correo y te avisamos cuando abramos los primeros cursos.</p>
<form class="wait rv" style="margin:24px auto 0" novalidate><label for="w2">Correo</label><input id="w2" type="email" required placeholder="tu@correo.com"><button class="btn btn-primary" type="submit">Avísame</button></form><p class="wait-ok" style="color:#6D28D9">Gracias. Te escribiremos cuando abramos. (Prototipo: el formulario aún no envía datos.)</p></div></section>'''
B_+=faq([('¿Cuándo abre la Academia?','El lanzamiento estimado es marzo de 2027. Si te inscribes en la lista de espera, te avisamos primero.'),('¿Necesito saber de tecnología?','No. Todo está pensado para dueños de negocio y equipos, explicado sin tecnicismos.'),('¿Los diplomados tienen certificado?','Sí, los diplomados virtuales incluirán certificado de finalización.')])
B_+=cta('Mientras abrimos, <span class="grad-text">te ayudamos directamente.</span>','Agenda tu diagnóstico y empieza a aplicar la IA en tu negocio desde ahora.')
page('academia.html','Academia Nódulo · Próximamente (2027)','Cursos, ebooks, videos y diplomados virtuales para trabajar con IA en tu negocio.',B_,cur='acad',light=True)

# =================== PRECIOS: contenido oficial v0.28 tal cual + encabezado y pie del sitio actual ===================
import re as _re
def _rules(css):
    out=[];i=0;n=len(css)
    while i<n:
        k=css.find('{',i)
        if k<0: break
        sel=css[i:k].strip()
        d=1;e=k+1
        while d and e<n:
            if css[e]=='{': d+=1
            elif css[e]=='}': d-=1
            e+=1
        out.append((sel,css[k+1:e-1]));i=e
    return out
_KEYS=r'\.(lang\b|res-h|hdr|nav-item|nav-link|nav\b|mega|m-opt|m-ic|goal|sec-list|sec-btn|sec-card|sec-info|mnav|acc|burger|logo|hdr-cta|tag-soon|chev|fade-swap|chips?\b|grp|ft\b|ft-bot|slogan|progress|cursor|has-cursor)'
_GEN=r'^\.(btn|eyebrow|photo|ph|img|grad-text|muted|wrap|pill|p-cyan)'
def _scope(sel):
    res=[]
    for s in [x.strip() for x in sel.split(',')]:
        if not s or s.startswith('body.light') or s.startswith(':root') or s.startswith('*') or s.startswith('html') or s.startswith('body{'): continue
        if s.startswith('body.has-cursor'): res.append(s); continue
        if s.startswith('footer'): res.append('#nfoot'+s[6:]); continue
        if _re.match(r'^\.hdr(?![\w-])',s): res.append('#hdr'+s[4:]); continue
        if _re.match(r'^\.(progress|cursor|cursor-dot|proto-flag)\b',s): res.append(s); continue
        if _re.match(r'^\.(ft|ft-bot|slogan)\b',s): res.append('#nfoot '+s); continue
        if _re.search(_KEYS,s): res.append('#hdr '+s.replace('.nav ','.nnav ').replace('.nav{','.nnav{') if s.split()[0]!='.nav' else '#hdr .nnav'+s[4:]); continue
        if _re.match(_GEN,s): res+=['#hdr '+s,'#nfoot '+s]
    return ','.join(res)
_css=_re.sub(r'/\*.*?\*/','',open(OUT+'assets/nodulo.css').read(),flags=_re.S)
_root=_re.search(r':root\{(.*?)\}',_css,_re.S).group(1)
_sc=['#hdr,#nfoot,.progress,.cursor,.cursor-dot{'+_root+'}','#hdr,#nfoot{font-family:var(--font-b);line-height:1.6;color:var(--white)}','#hdr *,#nfoot *{box-sizing:border-box}','#hdr a,#nfoot a{color:inherit;text-decoration:none}','#hdr ul,#nfoot ul{list-style:none;margin:0;padding:0}','#hdr h5,#hdr h6,#nfoot h6{margin:0}','#hdr button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}']
for sel,body in _rules(_css):
    if sel.startswith('@media'):
        inner=[]
        for s2,b2 in _rules(body):
            sc=_scope(s2)
            if sc: inner.append(sc+'{'+b2+'}')
        if inner: _sc.append(sel+'{'+''.join(inner)+'}')
    elif sel.startswith('@keyframes swap'):
        _sc.append('@keyframes nswap'+'{'+body+'}')
    elif not sel.startswith('@'):
        sc=_scope(sel)
        if sc: _sc.append(sc+'{'+body+'}')
_sc.append('#hdr{z-index:5000!important;background:rgba(8,16,32,.94)!important;border-color:transparent}#hdr .fade-swap{animation:nswap .45s var(--ease)}#nfoot{background:#081020;color:var(--gray);border-top:1px solid var(--line);padding:60px 0 40px;font-size:.88rem}#nav,#mobilePanel{display:none!important}body>footer.gut{display:none!important}.areas{top:76px!important}')
SCOPED='<style id="nodulo-header">'+'\n'.join(_sc).replace('.nnav{','.nnav{')+'</style>'
LINKMAP=[('href="linea-agentes-ia.html#arma"','href="agentes-ia.html"'),('href="linea-agentes-ia.html"','href="agentes-ia.html"'),('href="linea-web.html"','href="paginas-web.html"'),('href="linea-crm.html"','href="nodulo-conversa.html"'),('href="oficina.html"','href="oficina-virtual-3d.html"'),('href="index.html#recursos"','href="faq.html"'),('href="index.html#diagnostico"','href="index.html#cta"')]

PERM_OLD='La permanencia mínima es de 12 meses en Nódulo Conversa, y de 6 meses en Nódulo Agentes y en la mensualidad de Presencia digital, contados desde la salida en vivo.'
PERM_NEW='La permanencia mínima en Nódulo Conversa es de 6 meses en los planes Inicial y Equipo y de 12 meses en el plan Pro; en Nódulo Agentes y en la mensualidad de Presencia digital es de 6 meses. Se cuenta desde la salida en vivo.'
FAQ_OLD='Sí: 12 meses en Nódulo Conversa, y 6 meses en Nódulo Agentes y en la mensualidad de Presencia digital, contados desde la salida en vivo.'
FAQ_NEW='Sí: en Nódulo Conversa son 6 meses en Inicial y Equipo y 12 meses en Pro, y 6 meses en Nódulo Agentes y en la mensualidad de Presencia digital, contados desde la salida en vivo.'
PLAN_OLD='Planes: Inicial $1.300.000/mes (implementación $1.800.000), Equipo $2.500.000/mes (implementación $3.200.000) y Pro $4.000.000/mes (implementación $5.000.000).'
PLAN_NEW='Planes: Inicial $1.300.000/mes (implementación $1.800.000; 1 canal a elegir entre WhatsApp e Instagram, 1 agente de IA, sin integraciones incluidas, que se agregan como adicional), Equipo $2.500.000/mes (implementación $3.200.000; 2 canales a elegir entre WhatsApp, Instagram, Facebook o TikTok, 2 agentes de IA y 2 integraciones) y Pro $4.000.000/mes (implementación $5.000.000; hasta 5 canales + campañas publicitarias, 3 agentes de IA y 3 integraciones). Todos incluyen diagnóstico del cliente. Usuario adicional $100.000/mes.'
def conv_txt(s):
    return s.replace(PERM_OLD,PERM_NEW).replace(FAQ_OLD,FAQ_NEW).replace(PLAN_OLD,PLAN_NEW)
def foco28(s,dst):
    """Foco v0.5: oculta Tienda virtual y Dashboard (no se borran del v0.28) y unifica Presencia digital."""
    import re
    if dst=='precios.html':
        s=_re.sub(r'\n\s*<div class="pc"><h3>Tienda virtual</h3>.*?</div>(?=\n)','',s,count=1)
        s=_re.sub(r'\n\s*<div class="pc"><h3>Dashboard personalizado</h3>.*?</div>(?=\n)','',s,count=1)
        s=s.replace('<b>Presencia digital</b><small>Webs, tiendas y dashboards</small>','<b>Páginas webs</b><small>Para emprendedores y empresas</small>')
        s=s.replace('<span class="tag"><i></i>Presencia digital y dashboards</span><h2>Tu negocio en internet, desde aquí.</h2>','<span class="tag"><i></i>Páginas webs para emprendedores y empresas</span><h2>Tu negocio en internet, desde aquí.</h2>')
        s=s.replace('<div><span>Fuente de datos extra</span><b>$700.000</b></div>','')
        s=s.replace('Más páginas o productos','Más páginas o secciones')
        s=s.replace('<a class="btn pri" href="#diagnostico">Quiero esta</a></div>\n  </div>\n\n  <div class="pro">','<a class="btn pri" href="#diagnostico">Quiero esta</a></div>\n  </div>\n  <p class="pw-link"><a href="paginas-web.html#portafolio">Mira el portafolio de webs que hemos hecho →</a></p>\n\n  <div class="pro">',1)
        s=s.replace('</head>','<style>#p-web .cards{grid-template-columns:repeat(2,minmax(0,1fr));max-width:860px;margin-inline:auto}@media(max-width:640px){#p-web .cards{grid-template-columns:1fr}}.pw-link{text-align:center;margin:18px 0 0}.pw-link a{color:var(--c,#2F8FE0);font-weight:700;text-decoration:none}.pw-link a:hover{text-decoration:underline}</style>\n</head>',1)
    s=conv_txt(s)
    if dst=='precios.html':
        import conversa_cmp as _cc
        _a=s.index('<section class="pane" id="p-conv"'); _b=s.index('</section>',_a)
        _head=s[_a:s.index('<div class="cards">',_a)].replace('Una sola bandeja para WhatsApp, redes y correo, con CRM y agentes de IA que atienden las 24 horas.','Una sola bandeja para WhatsApp y redes sociales, con agentes de IA que atienden las 24 horas.')
        s=s[:_a]+_head+_cc.cards_and_extras()+'\n  '+_cc.comparison()+'\n'+s[_b:]
        s=s.replace('</head>',_cc.CSS+'</head>',1)
        _k=s.rindex('</body>'); s=s[:_k]+_cc.JS+s[_k:]
    for a,b in [('landing pages, webs, tiendas virtuales y dashboards','páginas webs para emprendedores y empresas (landing page y web corporativa)'),
                ('Webs, tiendas virtuales y dashboards','Landing page y web corporativa'),
                ('Presencia digital y dashboards','Páginas webs para emprendedores y empresas'),
                ('presencia digital y dashboards','páginas webs para emprendedores y empresas'),
                ('sitios web y tiendas, software y dashboards','páginas webs para emprendedores y empresas, software a la medida'),('"Comercio electrónico",',''),('"Dashboards"]','"Landing pages"]')]:
        _i=s.find('<div id="nodoW">')
        s=(s[:_i].replace(a,b)+s[_i:]) if _i>0 else s.replace(a,b)
    return s

def wrap28(src,dst,cur=''):
    s=open(src).read()
    hd=header(cur).replace('<nav class="nav" aria-label="Principal">','<nav class="nnav" aria-label="Principal">')
    ft=FOOTER.replace('<footer>','<footer id="nfoot">')
    if 'id="cta"' not in s and 'id="diagnostico"' not in s:
        hd=hd.replace('href="#cta"','href="index.html#cta"'); ft=ft.replace('href="#cta"','href="index.html#cta"')
    elif 'id="cta"' not in s:
        hd=hd.replace('href="#cta"','href="#diagnostico"'); ft=ft.replace('href="#cta"','href="#diagnostico"')
    s=s.replace('</head>',SCOPED+'\n<script>try{history.scrollRestoration="manual"}catch(e){}if(!location.hash){window.scrollTo(0,0);addEventListener("load",()=>setTimeout(()=>scrollTo(0,0),0))}</script>\n</head>',1)
    s=_re.sub(r'(<body[^>]*>)',r'\1<script src="assets/i18n.js"></script>',s,count=1)
    i=s.index('<header class="nav" id="nav">')
    s=s[:i]+SPRITE+'\n'+hd+'\n'+s[i:]
    k=s.rindex('</body>'); s=s[:k]+ft+'\n<script src="assets/nodulo.js"></script>\n'+s[k:]
    for x,y in LINKMAP: s=s.replace(x,y)
    s=s.replace('573000000000','573011288232')
    s=foco28(s,dst)
    open(OUT+dst,'w').write(s)
Z=R+'/v28/'
wrap28(R+'/v28/precios-oficial-v0.28.html','precios.html','precios')
for f,d in [('recursos-preguntas-frecuentes-v0.28.html','faq.html'),('recursos-aplica-tu-negocio-v0.28.html','aplica.html'),('legal-terminos-v0.28.html','terminos.html'),('legal-tratamiento-datos-v0.28.html','datos.html'),('legal-cookies-privacidad-v0.28.html','cookies.html'),('legal-aviso-legal-v0.28.html','aviso-legal.html'),('dashboard-login-v0.28.html','login.html')]:
    wrap28(Z+f,d,'rec' if d in ('faq.html','aplica.html','terminos.html','datos.html','cookies.html','aviso-legal.html') else '')
_p=open(Z+'dashboard-panel-v0.28.html').read()
_p=_re.sub(r'(<body[^>]*>)',r'\1<script src="assets/i18n.js"></script>',_p,count=1)
open(OUT+'panel.html','w').write(_p)
