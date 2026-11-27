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
<div class="pipe">{''.join(f'<div class="pnode rv" style="--c:{c};--d:{k*0.9}s"><div class="pic">{ic(i)}</div><div><b>{t}</b><small>{d}</small></div></div>' for k,((i,t,d),c) in enumerate(zip(GEN,['#3B82F6','#22D3EE','#8B5CF6','#F8FAFC'])))}</div></div></section>'''.replace('repeat(5,1fr)','repeat(4,1fr)')

B_+=agsec('recepcion','01','area-cyan','bot','Recepción y seguimiento','Nadie se queda <span class="grad-text">sin respuesta.</span>',
  'El primer contacto con tu cliente, a cualquier hora. Responde con tu información aprobada, entiende qué necesita y no deja enfriar a ningún interesado.',
  [('bot','Agente de Recepción','Saluda, responde y califica a cada persona que escribe.',['Responde precios, horarios y ubicación','Identifica qué necesita el cliente','Registra el contacto en tu CRM']),
   ('users','Agente de Seguimiento','Retoma conversaciones que quedaron a medias.',['Escribe a quien no respondió','Recuerda cotizaciones pendientes','Invita a volver a comprar']),
   ('headset','Agente de Soporte','Resuelve dudas frecuentes y ayuda después de la venta.',['Preguntas frecuentes al instante','Estado de pedidos o servicios','Pasa a una persona si hace falta'])],
  [('Llega el mensaje','Por WhatsApp, Instagram, Facebook, web o correo.'),('Entiende la intención','Pregunta, compra, cita, reclamo o soporte.'),('Responde con tu información','Solo con contenido aprobado por ti.'),('Registra y hace seguimiento','Guarda el contacto y programa el siguiente paso.')],
  chat([('me','Hola, ¿cuánto vale el blanqueamiento y dónde están ubicados?'),('bot','¡Hola! El blanqueamiento tiene un valor desde el que aparece en nuestro catálogo, y estamos en el centro, a dos cuadras del parque. ¿Quieres que te reserve una valoración?'),('me','Sí, pero esta semana no puedo'),('bot','Sin problema. Te escribo el lunes para buscar un espacio que te sirva.'),('sys','Contacto guardado · seguimiento programado para el lunes')]),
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
  ['Veterinarias','Salud y bienestar','Belleza y estética','Gimnasios','Talleres de servicio'])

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
