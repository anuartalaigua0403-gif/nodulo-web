KBIO="""<p>Economista con más de 5 años de experiencia en gestión administrativa, análisis financiero, inteligencia de datos y dirección de proyectos en los sectores público, privado y social.</p>
<p>En Nódulo lidera la estructuración y optimización de procesos de inteligencia artificial, integrando tecnología, automatización y análisis estratégico para transformar necesidades empresariales en soluciones inteligentes.</p>
<p>Su enfoque combina pensamiento analítico, visión estratégica y conocimiento tecnológico para impulsar la eficiencia operativa, fortalecer la toma de decisiones y generar valor en las organizaciones.</p>"""
TEAM=[('Anuar Talaigua','CEO · Fundador','anuar',None,None),
('Dianis Almanza','Ejecutiva comercial','dianis',None,None),
('Karina García','Líder de procesos digitales','karina','Líder de Procesos de Inteligencia Artificial | Economista | Analista &amp; Estratega',KBIO)]
tm=''
for i,(n,r,f,h4,bio) in enumerate(TEAM):
    fn=n.split()[0]
    body=(f'<span class="kick">Conoce a {fn}</span><h4>{h4}</h4>{bio}' if bio else f'<span class="kick">Conoce a {fn}</span><h4>{r}</h4><p class="ph">Aquí irá la breve reseña de {fn}.</p>')
    tm+=f'<article class="member rv d{i}" tabindex="0" aria-expanded="false"><div class="m-top"><img src="assets/img/fotos/equipo-{f}.webp" alt="{n}, {r}" loading="lazy" decoding="async"><div class="m-head"><h3>{n}</h3><span class="m-role">{r}</span><span class="m-more">Leer más</span></div></div><div class="m-bio">{body}</div></article>'

TEAMJS="""<script>(function(){var T=document.getElementById('team');if(!T)return;var M=[].slice.call(T.querySelectorAll('.member'));var hov=matchMedia('(hover:hover) and (min-width:981px)').matches;
function set(m,on){M.forEach(function(x){var o=(x===m)&&on;x.classList.toggle('open',o);x.setAttribute('aria-expanded',o)})}
M.forEach(function(m){m.addEventListener('click',function(){set(m,!m.classList.contains('open'))});
m.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();set(m,!m.classList.contains('open'))}});
if(hov)m.addEventListener('mouseenter',function(){set(m,true)});});
if(hov)T.addEventListener('mouseleave',function(){set(null,false)});})();</script>"""

