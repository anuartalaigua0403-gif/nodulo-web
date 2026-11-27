# -*- coding: utf-8 -*-
# =================== NOSOTROS ===================
REP=['Responder el mismo mensaje 50 veces','Copiar datos de una hoja a otra','Recordar citas una por una','Cotizar lo mismo cada día','Enviar recordatorios de pago','Reenviar la misma información','Buscar ese correo de hace dos semanas','Pasar pedidos a mano','Confirmar horarios por WhatsApp','Armar el mismo reporte cada semana']
IMP=['Cuidar a tus clientes','Tomar la gran decisión','Crear algo nuevo','Escuchar con atención','Resolver lo que nadie esperaba','Construir relaciones','Mejorar tu servicio','Soñar el siguiente paso','Dar la mano cuando importa','Hacer crecer tu negocio']
def belt(items,cls):
    h=''.join(f'<span class="chip">{t}</span>' for t in items)
    return f'<div class="belt {cls}">{h}{h}</div>'

def mv_ic(n): return f'<span class="mv-ic">{ic(n)}</span>'

PRIN=[('hand','Primero las personas','La tecnología se pone al servicio de tu equipo y de tus clientes, nunca en su lugar.'),
('person','Hablamos tu idioma','Sin tecnicismos ni letra menuda. Si no lo entiendes, no te lo vendemos.'),
('store','Pensado para pymes','Entendemos lo que es abrir temprano y hacer de todo un poco. Diseñamos a tu medida.'),
('flow','Todo conectado','Cada solución es un nodo que se conecta con las demás para que nada quede suelto.')]
pr=''.join(f'<div class="pr rv d{i%4}">{mv_ic(i_)}<h4>{t}</h4><p>{d}</p></div>' for i,(i_,t,d) in enumerate(PRIN))

KBIO="""<p>Economista con más de 5 años de experiencia en gestión administrativa, análisis financiero, inteligencia de datos y dirección de proyectos en los sectores público, privado y social.</p>
<p>En Nódulo lidera la estructuración y optimización de procesos de inteligencia artificial, integrando tecnología, automatización y análisis estratégico para transformar necesidades empresariales en soluciones inteligentes.</p>
<p>Su enfoque combina pensamiento analítico, visión estratégica y conocimiento tecnológico para impulsar la eficiencia operativa, fortalecer la toma de decisiones y generar valor en las organizaciones.</p>"""
ABIO="""<p>Cuenta con más de 8 años de experiencia en el ámbito financiero y más de 4 años en mercados financieros, acompañando el desarrollo organizacional, contable y fiscal de empresas en Colombia.</p>
<p>Desde 2020 ha orientado parte de su trayectoria hacia la tecnología y la innovación. Durante cinco años trabajó con Bitnovo (Valencia, España) y Bitsa (Niza, Francia), donde desempeñó funciones de Administrative &amp; Technical Support, adquiriendo experiencia en entornos tecnológicos, herramientas digitales y servicios financieros innovadores.</p>
<p>Hoy, su visión en Nódulo es acercar la inteligencia artificial y la tecnología a las empresas para transformar sus procesos, liberar tiempo operativo y potenciar el talento humano. Cree que la innovación tiene verdadero valor cuando mejora la vida de las personas, fortalece las organizaciones y contribuye al desarrollo de una sociedad más productiva, eficiente y conectada.</p>
<blockquote class="qt"><p>«La tecnología tiene sentido cuando nos devuelve algo que nunca debimos perder: tiempo para lo que amamos».</p><cite>— Anuar Talaigua</cite></blockquote>"""
DBIO="""<p>Profesional del derecho con enfoque en contratación, gestión jurídica y protección de la propiedad intelectual. En Nódulo contribuye al fortalecimiento legal de los proyectos, acompañando iniciativas que requieren estructura, seguridad y visión estratégica.</p>
<p>Se caracteriza por su versatilidad, creatividad y capacidad de adaptación a diferentes entornos y desafíos. Integra su conocimiento jurídico con una marcada vocación por el marketing, la comunicación y la creación de contenido, aportando nuevas perspectivas al desarrollo de estrategias y proyectos.</p>
<p>Su habilidad para conectar personas, formar equipos y promover el trabajo colaborativo impulsa una cultura organizacional creativa, dinámica y orientada a resultados.</p>"""
TEAM=[('Anuar Talaigua','CEO · Fundador','anuar','Founder &amp; CEO | Contador Público | Especialista en Tributaria',ABIO),
('Dianis Almanza','Ejecutiva comercial','dianis','Legal &amp; Creative Strategy | Abogada',DBIO),
('Karina García','Líder de procesos digitales','karina','Líder de Procesos de Inteligencia Artificial | Economista | Analista &amp; Estratega',KBIO)]
tm=''
for i,(n,r,f,h4,bio) in enumerate(TEAM):
    fn=n.split()[0]
    body=(f'<span class="kick">Conoce a {fn}</span><h4>{h4}</h4>{bio}' if bio else f'<span class="kick">Conoce a {fn}</span><h4>{r}</h4><p class="ph">Aquí irá la breve reseña de {fn}.</p>')
    tm+=f'<article class="member{" long" if bio and len(bio)>900 else ""} rv d{i}" tabindex="0" aria-expanded="false"><div class="m-top"><img src="assets/img/fotos/equipo-{f}.webp" alt="{n}, {r}" loading="lazy" decoding="async"><div class="m-head"><h3>{n}</h3><span class="m-role">{r}</span><span class="m-more">Leer más</span></div></div><div class="m-bio">{body}</div></article>'

TEAMJS="""<script>(function(){var T=document.getElementById('team');if(!T)return;var M=[].slice.call(T.querySelectorAll('.member'));var hov=matchMedia('(hover:hover) and (min-width:981px)').matches;
function set(m,on){M.forEach(function(x){var o=(x===m)&&on;x.classList.toggle('open',o);x.setAttribute('aria-expanded',o)})}
M.forEach(function(m){m.addEventListener('click',function(){set(m,!m.classList.contains('open'))});
m.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();set(m,!m.classList.contains('open'))}});
if(hov)m.addEventListener('mouseenter',function(){set(m,true)});});
if(hov)T.addEventListener('mouseleave',function(){set(null,false)});})();</script>"""


B_=f'''<section class="nos-hero area-violet"><div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div><div class="wrap" style="position:relative;z-index:2">
<span class="eyebrow h-in" style="--d:0">Nosotros</span>
<h1 class="lema" aria-label="Lo repetitivo, lo automatizamos. Lo extraordinario, lo hace tu gente." data-noaria><span class="g"><span class="ln"><span class="w" style="--i:0">Lo repetitivo,</span></span><span class="ln"><span class="w hl a" style="--i:3">lo automatizamos.</span></span></span><span class="g"><span class="ln"><span class="w" style="--i:8">Lo extraordinario,</span></span><span class="ln"><span class="w hl b" style="--i:11">lo hace tu gente.</span></span></span></h1>
<div class="lema-link h-in" style="--d:17" aria-hidden="true"><i></i><b></b><i></i></div>
<p class="nos-lead h-in" style="--d:22">Somos <b style="color:#fff;font-weight:600">Nódulo Ecosistema Digital</b>. Llevamos la inteligencia artificial a otro nivel para que tu negocio deje de gastar horas en lo mismo de todos los días y tu gente recupere el tiempo para lo que de verdad importa.</p>
<div class="hero-ctas h-in" style="--d:26"><a href="#equipo" class="btn btn-primary magnetic"><span>Conoce al equipo</span> {ARROW}</a><a href="#whatsapp" class="btn btn-ghost"><svg><use href="#i-wa"/></svg> Hablemos</a></div>
</div>
<div class="belt-cap h-in" style="--d:30;margin-top:60px"><span class="c1">Lo repetitivo · en automático</span><span class="c2">Lo importante · en manos de tu gente</span></div>
<div class="belts h-in" style="--d:32;margin-top:0" aria-hidden="true">{belt(REP,'a')}{belt(IMP,'b')}</div>
</section>

<section class="nos-story sec"><div class="wrap">
<span class="eyebrow rv">Por qué existimos</span>
<h2 class="rv d1">Detrás de cada pyme hay alguien que <span class="grad-text">no se rinde.</span></h2>
<p class="rv d2">Alguien que abre temprano, contesta mensajes a las once de la noche y hace de todo un poco: vende, atiende, cobra, agenda y, cuando queda tiempo, sueña con crecer.</p>
<p class="rv d2">A ti no te faltan ganas. <b>Te falta tiempo.</b> Y gran parte de ese tiempo se va en tareas que se repiten una y otra vez y que una máquina puede hacer sin cansarse.</p>
<p class="rv d3">Por eso nació Nódulo: para que la inteligencia artificial deje de ser cosa de grandes empresas y se convierta en el mejor compañero de tu equipo. <b>La IA hace lo repetitivo. Tu gente hace lo que nadie más puede hacer.</b></p>
</div></section>

<section class="sec area-violet"><div class="wrap">
<div class="sec-head"><span class="eyebrow rv">Hacia dónde vamos</span><h2 class="rv d1">Misión y visión</h2></div>
<div class="mv">
<article class="mv-card m rv">{mv_ic('bolt')}<span class="mv-n">Nuestra misión</span>
<h3>Que lo repetitivo ocurra solo y tu gente haga lo importante.</h3>
<p>Llevar la inteligencia artificial a las pequeñas y medianas empresas de forma sencilla, cercana y a su medida. Automatizamos la atención, las ventas, las citas y los procesos del día a día para que cada persona de tu equipo se dedique a cuidar clientes, crear, decidir y hacer crecer lo que construyó con tanto esfuerzo.</p></article>
<article class="mv-card v rv d1">{mv_ic('eye')}<span class="mv-n">Nuestra visión</span>
<h3>Que ningún negocio tenga que elegir entre crecer y tener tiempo para vivir.</h3>
<p>Ser el aliado digital de las pymes de Colombia y Latinoamérica: un ecosistema donde la inteligencia artificial trabaja en equipo con las personas, no en su lugar, y donde cada emprendedor puede competir con las grandes empresas sin perder lo que lo hace único: su gente.</p></article>
</div></div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><span class="eyebrow rv">Un nuevo reparto del trabajo</span><h2 class="rv d1">Cada uno en lo que mejor sabe hacer</h2></div>
<div class="duo rv">
<div class="duo-col a"><h3>Lo repetitivo, lo automatizamos</h3><p>Lo que se repite, lo hace la tecnología.</p><ul><li>{ic('check')}Responder preguntas frecuentes a cualquier hora</li><li>{ic('check')}Agendar, confirmar y recordar citas</li><li>{ic('check')}Cotizar, dar seguimiento y recordar pagos</li><li>{ic('check')}Organizar datos, reportes y tareas</li></ul></div>
<div class="duo-mid"><span>{ic('arrow')}</span></div>
<div class="duo-col b"><h3>Lo extraordinario, lo hace tu gente</h3><p>Lo que requiere criterio y corazón, lo hacen las personas.</p><ul><li>{ic('check')}Cuidar y entender a cada cliente</li><li>{ic('check')}Tomar las decisiones que mueven el negocio</li><li>{ic('check')}Crear, innovar y mejorar tu servicio</li><li>{ic('check')}Supervisar y aprobar lo que hace la IA</li></ul></div>
</div></div></section>

<section class="sec area-violet"><div class="wrap">
<div class="sec-head"><span class="eyebrow rv">Cómo pensamos</span><h2 class="rv d1">Lo que nos mueve</h2></div>
<div class="pr-grid">{pr}</div></div></section>

<section class="sec" id="equipo"><div class="wrap">
<div class="sec-head"><span class="eyebrow rv">El equipo</span><h2 class="rv d1">Las personas detrás de <span class="grad-text">Nódulo</span></h2><p class="rv d2 muted" style="max-width:640px;margin-top:14px">Un equipo cercano que se sienta contigo, entiende tu negocio y te acompaña desde el primer día.</p></div>
<div class="crew" id="team">{tm}</div></div></section>{TEAMJS}
'''
B_+=cta('Trabajemos <span class="grad-text">juntos.</span>','Cuéntanos qué te quita tiempo hoy. En el diagnóstico revisamos cómo atiendes, vendes y te muestras, y te decimos por dónde empezar a automatizar.')
page('nosotros.html','Nosotros · Nódulo Ecosistema Digital','Lo repetitivo, lo automatizamos. Lo extraordinario, lo hace tu gente. Conoce la misión, la visión y el equipo de Nódulo.',B_,cur='nos')
