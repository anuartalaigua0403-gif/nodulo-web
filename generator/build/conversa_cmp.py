# -*- coding: utf-8 -*-
"""Nódulo Conversa · paquetes oficiales (PDF 'Cambios en los paquetes', precios 16-nov-2026)
y tabla comparativa 'Qué trae cada paquete' (estilo Respond, colores de marca)."""

OK='ok'; NO='no'
PLANS=[('Inicial','$1.300.000','$1.800.000','Quiero Inicial','gh'),
       ('Equipo','$2.500.000','$3.200.000','Quiero Equipo','pri'),
       ('Pro','$4.000.000','$5.000.000','Quiero Pro','gh')]

# (etiqueta, tooltip, [inicial, equipo, pro], principal?, span?)
# valor: OK | NO | 'texto' | ('texto','detalle')
SECTIONS=[
 ('Tu equipo y tus canales',[
  ('Usuarios incluidos','Personas de tu equipo que atienden desde la bandeja.',['3','5','10'],1),
  ('Canales de atención','Dónde te escriben tus clientes.',[('1 a elegir','WhatsApp o Instagram'),('2 a elegir','WhatsApp, Instagram, Facebook o TikTok'),('Hasta 5 canales','a elegir')],1),
  ('Campañas publicitarias','Conversaciones que llegan desde tus anuncios.',[NO,NO,OK],1),
  ('Bandeja única de conversaciones','Todos los canales en una sola pantalla.',[OK,OK,OK],0),
 ]),
 ('Automatización con IA',[
  ('Flujos de automatización','Recorridos que responden y califican solos.',['1','3','6'],1),
  ('Agentes de IA','Asistentes que atienden las 24 horas.',['1','2','3'],1),
  ('Integraciones','Conexión con tu CRM u otras herramientas.',[('Ninguna incluida','Se agrega con la integración adicional'),'2','3'],1),
 ]),
 ('Acompañamiento',[
  ('Diagnóstico del cliente','Reunión de levantamiento: procesos de atención, canales, herramientas, usuarios y volumen de mensajes. Termina con alcance y criterios de aceptación por escrito, antes de configurar.',[OK,OK,OK],1),
  ('Capacitación','Sesiones para que tu equipo domine la plataforma.',[('2 sesiones de 1 h 30 min','1 virtual y 1 presencial')]*3,1),
  ('Soporte al mes','Horas de soporte técnico incluidas cada mes.',['3 horas','6 horas','11 horas'],1),
  ('Reporte mensual de resultados','Cómo van tus conversaciones y tu atención.',[OK,OK,OK],1),
  ('Licencia de la plataforma','La licencia de la plataforma de conversaciones va incluida.',[OK,OK,OK],0),
 ]),
 ('Condiciones',[
  ('Permanencia','Tiempo mínimo, contado desde la salida en vivo.',['6 meses','6 meses','12 meses'],1),
  ('Pago de la implementación','',[('50 % al firmar','50 % en la salida en vivo')]*3,0),
  ('Mensajes de WhatsApp (Meta)','Los cobra Meta directamente al cliente.',[('Los paga el cliente','')]*3,0),
 ]),
 ('Adicionales (opcionales)',[
  ('Usuario adicional','',['$100.000 /mes']*3,0),
  ('Agente de IA adicional','',['$450.000 /mes']*3,0),
  ('Integración adicional','',[('$600.000 + $80.000 /mes','')]*3,0),
  ('Capacitación presencial adicional','1 h 30 min.',['$300.000']*3,0),
 ]),
]

_CHECK='<svg class="ck" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10"/><path d="M5.6 10.4l3 3 5.8-6.2" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
_DASH='<svg class="ds" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 10h10" stroke-width="2" stroke-linecap="round"/></svg>'
_INFO='<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8.2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M10 9v5M10 6.2v.1" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>'

def _cell(v,i):
    cl='c c%d'%i
    if v==OK: return '<div class="%s" role="cell">%s<span class="sr">Incluido</span></div>'%(cl,_CHECK)
    if v==NO: return '<div class="%s" role="cell">%s<span class="sr">No incluido</span></div>'%(cl,_DASH)
    if isinstance(v,tuple):
        t,d=v
        return '<div class="%s" role="cell"><b>%s</b>%s</div>'%(cl,t,('<small>%s</small>'%d) if d else '')
    return '<div class="%s" role="cell"><b>%s</b></div>'%(cl,v)

def cards_and_extras():
    c='''<div class="cards">
    <div class="pc"><h3>Inicial</h3><p class="for">Mipyme de una sede con equipo pequeño.</p><div class="big num">$1.300.000<small> /mes</small></div><p class="sub">+ $1.800.000 de implementación</p><ul><li>3 usuarios</li><li>1 canal a elegir: WhatsApp o Instagram</li><li>1 agente de IA</li><li>Sin integraciones incluidas</li><li>Diagnóstico del cliente incluido</li><li>Permanencia de 6 meses</li></ul><a class="btn gh" href="#diagnostico">Quiero Inicial</a></div>
    <div class="pc hl"><span class="badge">Recomendado</span><h3>Equipo</h3><p class="for">Mipyme o mediana con equipo de atención.</p><div class="big num">$2.500.000<small> /mes</small></div><p class="sub">+ $3.200.000 de implementación</p><ul><li>5 usuarios</li><li>2 canales a elegir: WhatsApp, Instagram, Facebook o TikTok</li><li>2 agentes de IA</li><li>2 integraciones</li><li>Diagnóstico del cliente incluido</li><li>Permanencia de 6 meses</li></ul><a class="btn pri" href="#diagnostico">Quiero Equipo</a></div>
    <div class="pc"><h3>Pro</h3><p class="for">Mediana o grande, con varias sedes.</p><div class="big num">$4.000.000<small> /mes</small></div><p class="sub">+ $5.000.000 de implementación</p><ul><li>10 usuarios</li><li>Hasta 5 canales + campañas publicitarias</li><li>3 agentes de IA</li><li>3 integraciones</li><li>Diagnóstico del cliente incluido</li><li>Permanencia de 12 meses</li></ul><a class="btn gh" href="#diagnostico">Quiero Pro</a></div>
  </div>
  <p class="cv-note">Conversa Inicial no incluye integraciones: para conectarla con un CRM u otra herramienta, agrega la integración adicional. <a href="#cmp">Ver qué trae cada paquete ↓</a></p>
  <div class="extras">
    <div class="box"><h4>Adicionales</h4><div class="rows"><div><span>Usuario adicional</span><b>$100.000 /mes</b></div><div><span>Agente de IA adicional</span><b>$450.000 /mes</b></div><div><span>Integración adicional</span><b>$600.000 + $80.000 /mes</b></div><div><span>Capacitación presencial adicional (1 h 30 min)</span><b>$300.000</b></div></div></div>
    <div class="box"><h4>Todos los planes incluyen</h4><ul class="ul2"><li>Licencia de la plataforma de conversaciones</li><li>Diagnóstico del cliente</li><li>2 capacitaciones (1 virtual y 1 presencial)</li><li>Reporte mensual de resultados</li><li>Permanencia de 6 meses en Inicial y Equipo, y de 12 meses en Pro</li><li>Mensajes de WhatsApp (Meta) los paga el cliente</li></ul></div>
  </div>'''
    return c

def comparison():
    h=['<div class="cmp" id="cmp" data-view="main">',
       '<div class="cmp-top"><div><span class="tag"><i></i>Compara los paquetes</span><h3>Qué trae cada paquete</h3><p>Lo que incluye Nódulo Conversa en cada tamaño, sin letra pequeña.</p></div>',
       '<div class="cmp-seg" role="tablist" aria-label="Vista de la comparación"><button type="button" role="tab" aria-selected="true" data-v="main">Características principales</button><button type="button" role="tab" aria-selected="false" data-v="all">Todas las funciones</button></div></div>',
       '<div class="cmp-tbl" role="table" aria-label="Qué trae cada paquete de Nódulo Conversa">',
       '<div class="cmp-hd" role="row"><div class="c lbl" role="columnheader"></div>']
    for i,(n,m,imp,cta,k) in enumerate(PLANS,1):
        rec='<span class="rb">Recomendado</span>' if i==2 else ''
        h.append('<div class="c c%d ph" role="columnheader">%s<b>%s</b><span class="pp num">%s<small> /mes</small></span><span class="pi">+ %s de implementación</span><a class="btn %s" href="#diagnostico">%s</a></div>'%(i,rec,n,m,imp,k,cta))
    h.append('</div>')
    for sn,rows in SECTIONS:
        sm=1 if any(r[3] for r in rows) else 0
        h.append('<div class="cmp-sec%s" role="rowgroup"><div class="sth" role="row"><div class="c lbl" role="columnheader">%s</div><div class="c c1"></div><div class="c c2"></div><div class="c c3"></div></div>'%(' m' if sm else '',sn))
        for lab,tip,vals,main in rows:
            t=('<button type="button" class="tip" data-tip="%s" aria-label="%s">%s</button>'%(tip,tip,_INFO)) if tip else ''
            h.append('<div class="r%s" role="row"><div class="c lbl" role="rowheader"><span>%s</span>%s</div>%s</div>'%(' m' if main else '',lab,t,''.join(_cell(v,i) for i,v in enumerate(vals,1))))
        h.append('</div>')
    h.append('</div><p class="cmp-foot">Precios en pesos colombianos. Mensualidad por anticipado, desde que el sistema funciona. Los mensajes de WhatsApp (Meta), la licencia de un CRM propio y las pasarelas de pago los paga el cliente.</p></div>')
    return '\n'.join(h)

CSS='''<style id="cmpcss">
.pz{overflow:clip!important}
.pz .cv-note{margin:16px 0 0;padding:12px 16px;border-radius:14px;background:#F3EEFF;box-shadow:inset 0 0 0 1px rgba(124,58,237,.18);font-size:13.5px;color:#475569;line-height:1.5}
.pz .cv-note a{color:#6D4AE6;font-weight:600;white-space:nowrap}
.pz .cmp{margin-top:56px;scroll-margin-top:190px}
.pz .cmp-top{display:flex;justify-content:space-between;align-items:flex-end;gap:18px;flex-wrap:wrap;margin-bottom:20px}
.pz .cmp-top h3{font-size:clamp(1.4rem,2.6vw,2rem);margin:8px 0 0}
.pz .cmp-top p{margin:8px 0 0;color:var(--tx2);max-width:34em;line-height:1.55;font-size:14.5px}
.pz .cmp-seg{display:inline-flex;padding:4px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1px var(--line2)}
.pz .cmp-seg button{border:0;background:transparent;padding:10px 18px;border-radius:999px;font:600 13.5px/1 var(--f-ui);color:var(--tx2);cursor:pointer;transition:background .3s,color .3s}
.pz .cmp-seg button[aria-selected="true"]{background:var(--grad);color:#fff;box-shadow:0 10px 22px -12px rgba(124,58,237,.7)}
.pz .cmp-seg button:focus-visible,.pz .cmp .tip:focus-visible{outline:2px solid #3B82F6;outline-offset:2px}
.pz .cmp-tbl{background:#fff;border-radius:24px;box-shadow:inset 0 0 0 1px var(--line),0 30px 60px -40px rgba(139,92,246,.35);position:relative;overflow:clip}
.pz .cmp-hd,.pz .cmp .sth,.pz .cmp .r{display:grid;grid-template-columns:minmax(190px,1.25fr) repeat(3,minmax(0,1fr))}
.pz .cmp .c{padding:14px 16px;min-width:0}
.pz .cmp-hd{position:sticky;top:177px;z-index:6;background:#fff;border-bottom:1px solid var(--line2)}
.pz .cmp-hd .ph{display:flex;flex-direction:column;gap:3px;align-items:flex-start;padding:34px 16px 18px;position:relative}
.pz .cmp-hd .ph b{font-size:1.05rem;font-family:var(--f-mk)}
.pz .cmp-hd .pp{font:600 1.25rem/1.15 var(--f-mk);margin-top:4px}
.pz .cmp-hd .pp small{font:500 12px var(--f-ui);color:var(--tx3)}
.pz .cmp-hd .pi{font-size:11.5px;color:var(--tx3);margin-bottom:8px}
.pz .cmp-hd .btn{margin-top:auto;padding:10px 16px;font-size:13px;width:100%}
.pz .cmp .rb{position:absolute;top:9px;left:16px;font-size:9.5px;letter-spacing:.14em;font-weight:700;text-transform:uppercase;color:#fff;background:var(--grad);padding:4px 10px;border-radius:999px}
.pz .cmp .c2{background:linear-gradient(180deg,rgba(139,92,246,.07),rgba(59,130,246,.05));box-shadow:inset 1px 0 0 rgba(124,58,237,.16),inset -1px 0 0 rgba(124,58,237,.16)}
.pz .cmp-hd .c2{box-shadow:inset 1px 0 0 rgba(124,58,237,.16),inset -1px 0 0 rgba(124,58,237,.16),inset 0 3px 0 #8B5CF6}
.pz .cmp .sth .lbl{font:700 11px/1 var(--f-ui);letter-spacing:.18em;text-transform:uppercase;color:#6D4AE6;padding:26px 16px 10px;grid-column:1/-1}
.pz .cmp .sth .c1,.pz .cmp .sth .c2,.pz .cmp .sth .c3{display:none}
.pz .cmp .r{border-top:1px solid var(--line)}
.pz .cmp .r:hover .c{background-color:rgba(59,130,246,.035)}
.pz .cmp .r .lbl{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--tx);font-weight:500}
.pz .cmp .r .c:not(.lbl){display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:2px;font-size:14px;color:var(--tx)}
.pz .cmp .r .c b{font-weight:600}
.pz .cmp .r .c small{font-size:12px;color:var(--tx3);line-height:1.4}
.pz .cmp .ck{width:20px;height:20px}.pz .cmp .ck circle{fill:#3B82F6}
.pz .cmp .c2 .ck circle{fill:#7C3AED}
.pz .cmp .ds{width:20px;height:20px}.pz .cmp .ds path{stroke:#B6C0D2;fill:none}
.pz .cmp .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.pz .cmp .tip{position:relative;flex:none;border:0;background:transparent;padding:0;width:18px;height:18px;color:#94A3B8;cursor:help;display:inline-grid;place-items:center}
.pz .cmp .tip svg{width:16px;height:16px}
.pz .cmp .tip:hover,.pz .cmp .tip:focus-visible{color:#6D4AE6}
.pz .cmp .tip::after{content:attr(data-tip);position:absolute;left:50%;bottom:calc(100% + 8px);transform:translateX(-30%) translateY(4px);width:max-content;max-width:260px;padding:10px 12px;border-radius:12px;background:#081020;color:#F8FAFC;font:400 12.5px/1.45 var(--f-ui);text-align:left;opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;z-index:9;box-shadow:0 16px 32px -14px rgba(8,16,32,.5)}
.pz .cmp .tip:hover::after,.pz .cmp .tip:focus-visible::after{opacity:1;transform:translateX(-30%) translateY(0)}
.pz .cmp[data-view="main"] .r:not(.m),.pz .cmp[data-view="main"] .cmp-sec:not(.m){display:none}
.pz .cmp-foot{margin:14px 4px 0;font-size:12.5px;color:var(--tx3);line-height:1.5}
@media (max-width:780px){
 .pz .cmp{margin-top:44px;scroll-margin-top:200px}
 .pz .cmp-seg{width:100%}.pz .cmp-seg button{flex:1;padding:10px 8px;font-size:12.5px}
 .pz .cmp-hd,.pz .cmp .r{grid-template-columns:repeat(3,minmax(0,1fr))}
 .pz .cmp-hd{top:185px}
 .pz .cmp-hd .lbl{display:none}
 .pz .cmp-hd .ph{padding:28px 8px 12px}
 .pz .cmp-hd .pp{font-size:.98rem}.pz .cmp-hd .pp small{display:none}.pz .cmp-hd .pi{display:none}
 .pz .cmp-hd .btn{padding:8px 6px;font-size:12px}
 .pz .cmp .rb{top:7px;left:8px;font-size:8px;padding:3px 7px;letter-spacing:.1em}
 .pz .cmp .r .lbl{grid-column:1/-1;padding:12px 14px 2px;font-size:13px;color:var(--tx2)}
 .pz .cmp .r .c:not(.lbl){padding:4px 8px 12px;font-size:13px;align-items:center;text-align:center}
 .pz .cmp .r .c:not(.lbl) small{font-size:11px}
 .pz .cmp .sth .lbl{padding:22px 14px 8px}
 .pz .cmp .tip::after{left:0;transform:translateY(4px);max-width:230px}
 .pz .cmp .tip:hover::after,.pz .cmp .tip:focus-visible::after{transform:translateY(0)}
}
@media (prefers-reduced-motion:reduce){.pz .cmp *{transition:none!important}}
</style>'''

JS='''<script>(function(){var c=document.getElementById("cmp");if(!c)return;var b=c.querySelectorAll(".cmp-seg button");b.forEach(function(x){x.addEventListener("click",function(){c.setAttribute("data-view",x.getAttribute("data-v"));b.forEach(function(y){y.setAttribute("aria-selected",y===x?"true":"false")})})});
c.querySelectorAll(".tip").forEach(function(t){t.addEventListener("click",function(e){e.preventDefault();t.focus()})})})();</script>'''

# Traducciones EN (clave = texto ES tal cual en el HTML)
EN={
 'Mipyme de una sede con equipo pequeño.':'Small business with one location and a small team.',
 'Mipyme o mediana con equipo de atención.':'Small or mid-sized business with a service team.',
 'Mediana o grande, con varias sedes.':'Mid-sized or large business with several locations.',
 '3 usuarios':'3 users','5 usuarios':'5 users','10 usuarios':'10 users',
 '1 canal a elegir: WhatsApp o Instagram':'1 channel of your choice: WhatsApp or Instagram',
 '2 canales a elegir: WhatsApp, Instagram, Facebook o TikTok':'2 channels of your choice: WhatsApp, Instagram, Facebook or TikTok',
 'Hasta 5 canales + campañas publicitarias':'Up to 5 channels + ad campaigns',
 '1 agente de IA':'1 AI agent','2 agentes de IA':'2 AI agents','3 agentes de IA':'3 AI agents',
 'Sin integraciones incluidas':'No integrations included','2 integraciones':'2 integrations','3 integraciones':'3 integrations',
 'Diagnóstico del cliente incluido':'Client diagnosis included',
 'Permanencia de 6 meses':'6-month minimum term','Permanencia de 12 meses':'12-month minimum term',
 'Conversa Inicial no incluye integraciones: para conectarla con un CRM u otra herramienta, agrega la integración adicional.':'Conversa Inicial includes no integrations: to connect it to a CRM or another tool, add the extra integration.',
 'Ver qué trae cada paquete ↓':'See what each package includes ↓',
 'Diagnóstico del cliente':'Client diagnosis',
 'Permanencia de 6 meses en Inicial y Equipo, y de 12 meses en Pro':'6-month minimum term in Inicial and Equipo, and 12 months in Pro',
 'Compara los paquetes':'Compare the packages','Qué trae cada paquete':'What each package includes',
 'Lo que incluye Nódulo Conversa en cada tamaño, sin letra pequeña.':'What Nódulo Conversa includes at each size, no fine print.',
 'Características principales':'Key features','Todas las funciones':'All features',
 'Recomendado':'Recommended','Incluido':'Included','No incluido':'Not included',
 'Tu equipo y tus canales':'Your team and channels','Automatización con IA':'AI automation','Acompañamiento':'Support','Condiciones':'Terms','Adicionales (opcionales)':'Add-ons (optional)',
 'Usuarios incluidos':'Included users','Personas de tu equipo que atienden desde la bandeja.':'Team members who handle conversations from the inbox.',
 'Canales de atención':'Service channels','Dónde te escriben tus clientes.':'Where your customers message you.',
 '1 a elegir':'1 of your choice','WhatsApp o Instagram':'WhatsApp or Instagram','2 a elegir':'2 of your choice','WhatsApp, Instagram, Facebook o TikTok':'WhatsApp, Instagram, Facebook or TikTok','Hasta 5 canales':'Up to 5 channels','a elegir':'of your choice',
 'Campañas publicitarias':'Ad campaigns','Conversaciones que llegan desde tus anuncios.':'Conversations coming from your ads.',
 'Bandeja única de conversaciones':'Unified conversation inbox','Todos los canales en una sola pantalla.':'All channels on a single screen.',
 'Flujos de automatización':'Automation flows','Recorridos que responden y califican solos.':'Journeys that reply and qualify on their own.',
 'Agentes de IA':'AI agents','Asistentes que atienden las 24 horas.':'Assistants that serve you 24 hours a day.',
 'Integraciones':'Integrations','Conexión con tu CRM u otras herramientas.':'Connection to your CRM or other tools.',
 'Ninguna incluida':'None included','Se agrega con la integración adicional':'Add it with the extra integration',
 'Reunión de levantamiento: procesos de atención, canales, herramientas, usuarios y volumen de mensajes. Termina con alcance y criterios de aceptación por escrito, antes de configurar.':'Discovery meeting: service processes, channels, tools, users and message volume. It ends with the scope and acceptance criteria in writing, before setup.',
 'Capacitación':'Training','Sesiones para que tu equipo domine la plataforma.':'Sessions so your team masters the platform.',
 '2 sesiones de 1 h 30 min':'2 sessions of 1 h 30 min','1 virtual y 1 presencial':'1 virtual and 1 in person',
 'Soporte al mes':'Support per month','Horas de soporte técnico incluidas cada mes.':'Technical support hours included every month.',
 '3 horas':'3 hours','6 horas':'6 hours','11 horas':'11 hours',
 'Reporte mensual de resultados':'Monthly results report','Cómo van tus conversaciones y tu atención.':'How your conversations and service are doing.',
 'Licencia de la plataforma':'Platform license','La licencia de la plataforma de conversaciones va incluida.':'The conversation platform license is included.',
 'Permanencia':'Minimum term','Tiempo mínimo, contado desde la salida en vivo.':'Minimum period, counted from go-live.',
 '6 meses':'6 months','12 meses':'12 months',
 'Pago de la implementación':'Implementation payment','50 % al firmar':'50 % on signing','50 % en la salida en vivo':'50 % at go-live',
 'Mensajes de WhatsApp (Meta)':'WhatsApp messages (Meta)','Los cobra Meta directamente al cliente.':'Meta charges the client directly.','Los paga el cliente':'Paid by the client',
 'Usuario adicional':'Extra user','$100.000 /mes':'$100.000 /mo','Agente de IA adicional':'Extra AI agent','$450.000 /mes':'$450.000 /mo',
 'Integración adicional':'Extra integration','$600.000 + $80.000 /mes':'$600.000 + $80.000 /mo',
 'Capacitación presencial adicional':'Extra in-person training','1 h 30 min.':'1 h 30 min.','$300.000':'$300.000',
 'Precios en pesos colombianos. Mensualidad por anticipado, desde que el sistema funciona. Los mensajes de WhatsApp (Meta), la licencia de un CRM propio y las pasarelas de pago los paga el cliente.':'Prices in Colombian pesos. Monthly fee paid in advance, from the day the system is running. WhatsApp messages (Meta), the license of your own CRM and payment gateways are paid by the client.',
 'Quiero Inicial':'I want Inicial','Quiero Equipo':'I want Equipo','Quiero Pro':'I want Pro',
 'Vista de la comparación':'Comparison view','Qué trae cada paquete de Nódulo Conversa':'What each Nódulo Conversa package includes',
}
