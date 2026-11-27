(()=>{
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const PHOTO_DIR = 'assets/img/fotos/';
const EXTS = ['webp','jpg','png'];

/* ---------- Sectores (menú + galería) ---------- */
const SECTORS = [
  {id:'comercio', name:'Comercio y tiendas', short:'Vende en tu local y en línea, sin perder pedidos.', items:['Página web con tu catálogo y botón de WhatsApp','Pedidos de WhatsApp e Instagram en una bandeja','Agente que responde precios y disponibilidad']},
  {id:'belleza', name:'Belleza y estética', short:'Agenda llena y menos citas olvidadas.', items:['Citas agendadas por tu agente de IA','Recordatorios automáticos el día anterior','Catálogo de servicios en tu web']},
  {id:'restaurantes', name:'Restaurantes', short:'Reservas y pedidos sin saturar al equipo.', items:['Reservas y pedidos por WhatsApp','Menú digital siempre actualizado','Respuestas rápidas en horas pico']},
  {id:'salud', name:'Salud y bienestar', short:'Pacientes atendidos y agendas en orden.', items:['Agenda y confirmación de citas','Seguimiento después de la consulta','Datos tratados según la Ley 1581']},
  {id:'inmobiliaria', name:'Inmobiliaria', short:'Cada interesado atendido al instante.', items:['Calificación de interesados 24/7','Agenda de visitas automática','Web con tus inmuebles destacados']},
  {id:'profesionales', name:'Servicios profesionales', short:'Más tiempo para tus clientes, menos para el papeleo.', items:['Web corporativa que inspira confianza','Cotizaciones preparadas por tu agente','Agenda y seguimiento con agentes de IA']},
  {id:'gimnasios', name:'Gimnasios y deporte', short:'Socios informados y renovaciones a tiempo.', items:['Recordatorios de pago y renovación','Inscripciones por WhatsApp','Clases y horarios en tu web']},
  {id:'educacion', name:'Educación', short:'Inscripciones claras y familias bien informadas.', items:['Atención a aspirantes a toda hora','Seguimiento de inscripciones','Comunicados organizados por canal']},
  {id:'veterinaria', name:'Veterinarias y pet shops', short:'Mascotas atendidas y dueños siempre informados.', items:['Citas y vacunas agendadas por WhatsApp','Recordatorios de vacunas y recompra','Atención de varias sedes en una bandeja']}
];
const sectorFile = i => 's'+String(i+1).padStart(2,'0')+'-'+SECTORS[i].id;

/* ---------- Placeholder + carga de foto real ---------- */
function setupPhoto(el){
  if(el.dataset.ready) return; el.dataset.ready=1;
  const name = el.dataset.photo, hint = el.dataset.hint||'';
  const ph = document.createElement('div'); ph.className='ph';
  ph.innerHTML = `<svg><use href="#i-person"/></svg><b>FOTO PENDIENTE</b><span>${hint}</span><code>assets/img/fotos/${name}.webp</code>`;
  el.appendChild(ph);
  let img = el.querySelector('.img'); if(!img){img=document.createElement('div');img.className='img';el.prepend(img);}
  (function tryExt(k){
    if(k>=EXTS.length) return;
    const src = PHOTO_DIR+name+'.'+EXTS[k]; const t=new Image();
    t.onload=()=>{img.style.backgroundImage=`url("${src}")`;el.classList.add('loaded')};
    t.onerror=()=>tryExt(k+1); t.src=src;
  })(0);
}

/* ---------- Galería ---------- */
const track = document.getElementById('track');
if(track){

SECTORS.forEach((s,i)=>{
  const c=document.createElement('a'); c.href='#cta'; c.className='gcard rv';
  c.innerHTML=`<div class="photo" data-photo="${sectorFile(i)}" data-hint="${s.name} · vertical ≥1000px de alto"><div class="img"></div><div class="gcap"><span class="pill p-cyan tagline">${String(i+1).padStart(2,'0')}</span><b>${s.name}</b><span>${s.short}</span></div></div>`;
  track.appendChild(c);
});
const step=()=>track.querySelector('.gcard').offsetWidth+18;
document.getElementById('galNext').onclick=()=>track.scrollBy({left:step()*2,behavior:'smooth'});
document.getElementById('galPrev').onclick=()=>track.scrollBy({left:-step()*2,behavior:'smooth'});
// arrastrar con el mouse
let drag=null;
track.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;drag={x:e.clientX,s:track.scrollLeft,moved:false};track.style.scrollSnapType='none'});
addEventListener('pointermove',e=>{if(!drag)return;const dx=e.clientX-drag.x;if(Math.abs(dx)>4)drag.moved=true;track.scrollLeft=drag.s-dx});
addEventListener('pointerup',()=>{if(!drag)return;track.style.scrollSnapType='';const m=drag.moved;drag=null;if(m){track.addEventListener('click',ev=>ev.preventDefault(),{once:true,capture:true})}});

}
/* ---------- Menú Tu negocio ---------- */
const list=document.getElementById('secList'), card=document.getElementById('secCard'), chips=document.getElementById('mChips');
function showSector(i){
  const s=SECTORS[i];
  list.querySelectorAll('.sec-btn').forEach((b,k)=>b.classList.toggle('on',k===i));
  card.innerHTML=`<div class="photo" data-photo="${sectorFile(i)}" data-hint="${s.name} · vertical"><div class="img"></div></div>
  <div class="sec-info fade-swap"><span class="eyebrow">${s.name}</span><h4>${s.short}</h4><ul>${s.items.map(x=>`<li>${x}</li>`).join('')}</ul>
  <a href="#cta" class="btn btn-primary">Agenda tu diagnóstico <svg><use href="#i-arrow"/></svg></a></div>`;
  setupPhoto(card.querySelector('.photo'));
}
SECTORS.forEach((s,i)=>{
  const b=document.createElement('button'); b.className='sec-btn'; b.innerHTML=`${s.name}<svg><use href="#i-arrow"/></svg>`;
  b.addEventListener('mouseenter',()=>showSector(i)); b.addEventListener('focus',()=>showSector(i)); b.addEventListener('click',()=>showSector(i));
  list.appendChild(b);
  const ch=document.createElement('a'); ch.className='chip'; ch.href='#cta'; ch.textContent=s.name; chips.appendChild(ch);
});
{const ex=document.createElement('a');ex.href='aplica.html';ex.className='sec-all';ex.innerHTML='Ver ejemplos por sector <svg><use href="#i-arrow"/></svg>';list.appendChild(ex)}
showSector(0);

/* ---------- Mega-menús escritorio ---------- */
const items=[...document.querySelectorAll('[data-menu]')]; let closeT;
const open=it=>{clearTimeout(closeT);items.forEach(o=>{o.classList.toggle('active',o===it);o.querySelector('.nav-link').setAttribute('aria-expanded',o===it)});document.getElementById('hdr').classList.add('scrolled')};
const closeAll=()=>{items.forEach(o=>{o.classList.remove('active');o.querySelector('.nav-link').setAttribute('aria-expanded',false)});onScroll()};
items.forEach(it=>{
  it.addEventListener('mouseenter',()=>open(it));
  it.addEventListener('mouseleave',()=>{closeT=setTimeout(closeAll,180)});
  it.querySelector('.nav-link').addEventListener('click',()=>it.classList.contains('active')?closeAll():open(it));
  it.querySelectorAll('.mega a').forEach(a=>a.addEventListener('click',closeAll));
});
addEventListener('keydown',e=>{if(e.key==='Escape'){closeAll();hdr.classList.remove('open')}});

/* ---------- Menú móvil ---------- */
const hdr=document.getElementById('hdr'), burger=document.getElementById('burger');
burger.onclick=()=>{const o=hdr.classList.toggle('open');burger.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''};
document.querySelectorAll('.mnav .acc>button').forEach(b=>b.onclick=()=>b.parentElement.classList.toggle('on'));
document.querySelectorAll('.mnav a').forEach(a=>a.addEventListener('click',()=>{hdr.classList.remove('open');document.body.style.overflow=''}));

/* ---------- Header al hacer scroll ---------- */
function onScroll(){ if(!items.some(i=>i.classList.contains('active'))) hdr.classList.toggle('scrolled',scrollY>20) }
addEventListener('scroll',onScroll,{passive:true}); onScroll();

/* ---------- Fotos ---------- */
document.querySelectorAll('[data-photo]').forEach(setupPhoto);

/* ---------- Reveal ---------- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));

/* ---------- Botones magnéticos ---------- */
if(!RM && matchMedia('(hover:hover)').matches){
  document.querySelectorAll('.magnetic').forEach(b=>{
    b.addEventListener('mousemove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});
    b.addEventListener('mouseleave',()=>b.style.transform='');
  });
  document.querySelectorAll('.pillar').forEach(p=>p.addEventListener('mousemove',e=>{const r=p.getBoundingClientRect();p.style.setProperty('--mx',e.clientX-r.left+'px');p.style.setProperty('--my',e.clientY-r.top+'px')}));
  // parallax suave en las escenas
  const vis=[...document.querySelectorAll('.scene-visual')];
  addEventListener('scroll',()=>{vis.forEach(v=>{const r=v.getBoundingClientRect();const p=(r.top+r.height/2-innerHeight/2)/innerHeight;v.querySelectorAll('.float,.n-glow').forEach((f,k)=>f.style.translate=`0 ${p*(k%2?-24:18)}px`)})},{passive:true});
}

/* ---------- Red de nodos (Por qué Nódulo) ---------- */
function nodeNet(cv,{count=42,radial=true,alpha=1}={}){
  const ctx=cv.getContext('2d'); let W,H,pts=[],raf,vis=false;
  const cols=['#3B82F6','#8B5CF6','#22D3EE'];
  function size(){const d=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;ctx.setTransform(d,0,0,d,0,0);
    pts=Array.from({length:count},(_,i)=>{const a=Math.random()*Math.PI*2,r=(radial?Math.sqrt(Math.random())*.46:Math.random()*.5)*Math.min(W,H);return{x:W/2+Math.cos(a)*r*(radial?1:2),y:H/2+Math.sin(a)*r,vx:(Math.random()-.5)*.25,vy:(Math.random()-.5)*.25,c:cols[i%3],r:1.2+Math.random()*2.2,ph:Math.random()*6}});
    if(radial) pts[0]={x:W/2,y:H/2,vx:0,vy:0,c:'#22D3EE',r:7,ph:0,core:true};}
  let mx=-999,my=-999;
  cv.parentElement.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top});
  cv.parentElement.addEventListener('pointerleave',()=>{mx=my=-999});
  function frame(t){
    ctx.clearRect(0,0,W,H);
    const R=Math.min(W,H)*.48, link=Math.min(W,H)*.22;
    for(const p of pts){ if(p.core) continue;
      p.x+=p.vx;p.y+=p.vy;
      const dx=p.x-W/2,dy=p.y-H/2,d=Math.hypot(dx,dy);
      if(radial&&d>R){p.vx-=dx/d*.02;p.vy-=dy/d*.02}
      if(!radial){if(p.x<0||p.x>W)p.vx*=-1;if(p.y<0||p.y>H)p.vy*=-1}
      const md=Math.hypot(p.x-mx,p.y-my); if(md<90){p.x+=(p.x-mx)/md*.8;p.y+=(p.y-my)/md*.8}
    }
    for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++){
      const a=pts[i],b=pts[j],d=Math.hypot(a.x-b.x,a.y-b.y); const L=(a.core||b.core)?link*1.25:link;
      if(d<L){ctx.strokeStyle=`rgba(${a.core||b.core?'59,130,246':'148,163,184'},${(1-d/L)*.38*alpha})`;ctx.lineWidth=a.core||b.core?1.2:.7;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke()}
    }
    for(const p of pts){const g=.6+.4*Math.sin(t/700+p.ph);ctx.beginPath();ctx.fillStyle=p.c;ctx.globalAlpha=alpha*g;ctx.shadowColor=p.c;ctx.shadowBlur=p.core?24:10;ctx.arc(p.x,p.y,p.r,0,7);ctx.fill()}
    ctx.globalAlpha=1;ctx.shadowBlur=0;
    if(vis&&!RM) raf=requestAnimationFrame(frame);
  }
  size(); addEventListener('resize',size); requestAnimationFrame(frame);
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;cancelAnimationFrame(raf);if(vis) raf=requestAnimationFrame(frame)}).observe(cv);
  if(RM) requestAnimationFrame(frame);
}
if(document.getElementById('netCanvas')) nodeNet(document.getElementById('netCanvas'),{count:22,radial:false,alpha:.7});
document.querySelectorAll('[data-lightnodes]').forEach(c=>nodeNet(c,{count:14,radial:false,alpha:.85}));

/* ===================== v0.2 · ALTO IMPACTO ===================== */
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const lerp=(a,b,t)=>a+(b-a)*t;
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const FINE=matchMedia('(hover:hover) and (pointer:fine)').matches;

/* ---------- Loader ---------- */
const loader=document.getElementById('loader');
function ready(){loader&&loader.classList.add('gone');document.body.classList.add('ready')}
if(RM||!loader) ready(); else setTimeout(ready,1700);

/* ---------- Split del H1 ---------- */
const h1=document.querySelector('[data-split]');
if(h1){const words=h1.textContent.trim().split(/\s+/);h1.innerHTML=words.map((w,k)=>`<span class="w"><span class="${k>=3?'hl':''}" style="--k:${k}">${w}</span></span>`).join(' ')}

/* ---------- Palabra a palabra en títulos ---------- */
document.querySelectorAll('.split-words').forEach(el=>{
  let k=0;
  const walk=n=>{[...n.childNodes].forEach(c=>{
    if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(t);return}const s=document.createElement('span');s.className='sw'+(n.classList&&n.classList.contains('grad-text')?' grad-text':'');s.style.setProperty('--k',k++);s.textContent=t;f.append(s)});c.replaceWith(f)}
    else if(c.nodeType===1) walk(c);
  })};
  walk(el);
  el.querySelectorAll('.grad-text').forEach(g=>{if(g.querySelector('.sw')) g.classList.remove('grad-text')});
  new IntersectionObserver((es,o)=>es.forEach(e=>{if(e.isIntersecting){el.classList.add('in');o.disconnect()}}),{threshold:.3}).observe(el);
});

/* ---------- Rotador de frases ---------- */
const PHR=['te encuentren.','no pierdas un mensaje.','vendas mientras descansas.','tu equipo trabaje en orden.'].map(x=>window.__nodT?window.__nodT(x):x);
const rot=document.getElementById('rotWord'); let ri=0;
const paint=t=>{rot.innerHTML=[...t].map((c,i)=>`<span class="ch" style="--c:${i};background-position:${i*4}% 0">${c===' '?'&nbsp;':c}</span>`).join('')};
if(rot){paint(PHR[0]); if(!RM) setInterval(()=>{rot.classList.add('out');setTimeout(()=>{ri=(ri+1)%PHR.length;rot.classList.remove('out');paint(PHR[ri])},420)},3200)}

/* ---------- Barra de progreso + cursor ---------- */
const bar=document.createElement('div');bar.className='progress';document.body.appendChild(bar);
addEventListener('scroll',()=>{const h=document.documentElement.scrollHeight-innerHeight;bar.style.transform=`scaleX(${h>0?scrollY/h:0})`},{passive:true});
if(FINE&&!RM){
  const c=document.createElement('div');c.className='cursor';const d=document.createElement('div');d.className='cursor-dot';document.body.append(c,d);
  let x=innerWidth/2,y=innerHeight/2,cx=x,cy=y;
  addEventListener('pointermove',e=>{x=e.clientX;y=e.clientY;d.style.transform=`translate(${x}px,${y}px)`;document.body.classList.add('has-cursor')});
  document.addEventListener('pointerleave',()=>document.body.classList.remove('has-cursor'));
  (function loop(){cx=lerp(cx,x,.18);cy=lerp(cy,y,.18);c.style.transform=`translate(${cx}px,${cy}px)`;requestAnimationFrame(loop)})();
  document.addEventListener('pointerover',e=>{c.classList.toggle('big',!!e.target.closest('a,button,.gcard,.qr'))});
}

/* ---------- Campo de partículas del hero ---------- */
(function(){
  const cv=document.getElementById('heroField'); if(!cv) return;
  const ctx=cv.getContext('2d'); let W,H,P=[],mx=-9999,my=-9999,vis=true,raf;
  const cols=['59,130,246','139,92,246','34,211,238'];
  function size(){const d=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;ctx.setTransform(d,0,0,d,0,0);
    const n=Math.round(clamp(W*H/16000,30,90));P=Array.from({length:n},(_,i)=>({x:Math.random()*W,y:Math.random()*H,vx:(Math.random()-.5)*.22,vy:(Math.random()-.5)*.22,r:.6+Math.random()*1.6,c:cols[i%3],z:.4+Math.random()*.6}))}
  cv.parentElement.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top});
  cv.parentElement.addEventListener('pointerleave',()=>{mx=my=-9999});
  function f(){
    ctx.clearRect(0,0,W,H);
    const sy=scrollY*.15;
    for(const p of P){p.x+=p.vx;p.y+=p.vy;if(p.x<0)p.x=W;if(p.x>W)p.x=0;if(p.y<0)p.y=H;if(p.y>H)p.y=0}
    for(let i=0;i<P.length;i++){const a=P[i];const ay=a.y-sy*a.z;
      for(let j=i+1;j<P.length;j++){const b=P[j];const by=b.y-sy*b.z;const d=Math.hypot(a.x-b.x,ay-by);if(d<110){ctx.strokeStyle=`rgba(148,163,184,${(1-d/110)*.12})`;ctx.lineWidth=.6;ctx.beginPath();ctx.moveTo(a.x,ay);ctx.lineTo(b.x,by);ctx.stroke()}}
      const md=Math.hypot(a.x-mx,ay-my);
      if(md<170){ctx.strokeStyle=`rgba(${a.c},${(1-md/170)*.55})`;ctx.lineWidth=.8;ctx.beginPath();ctx.moveTo(a.x,ay);ctx.lineTo(mx,my);ctx.stroke()}
      ctx.beginPath();ctx.fillStyle=`rgba(${a.c},${.35+a.z*.5})`;ctx.arc(a.x,ay,a.r*(md<170?1.8:1),0,7);ctx.fill();
    }
    if(vis&&!RM) raf=requestAnimationFrame(f);
  }
  size();addEventListener('resize',size);f();
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;cancelAnimationFrame(raf);if(vis)raf=requestAnimationFrame(f)}).observe(cv);
})();

/* ---------- Constelación con inclinación 3D ---------- */
const tilt=document.querySelector('.tilt');
if(tilt&&FINE&&!RM&&document.getElementById('hero')){
  document.getElementById('hero').addEventListener('pointermove',e=>{const r=tilt.getBoundingClientRect();const dx=(e.clientX-(r.left+r.width/2))/r.width,dy=(e.clientY-(r.top+r.height/2))/r.height;tilt.style.transform=`perspective(1100px) rotateY(${dx*14}deg) rotateX(${-dy*14}deg)`});
  document.getElementById('hero').addEventListener('pointerleave',()=>tilt.style.transform='');
}

/* ---------- Marquee ---------- */
const MQ1=['Comercio','Belleza','Restaurantes','Salud','Inmobiliaria','Servicios profesionales'], MQ2=['Gimnasios','Educación','Veterinarias','Tu negocio'];
[['mq1',MQ1],['mq2',MQ2]].forEach(([id,arr])=>{const t=document.getElementById(id);if(!t)return;const html=arr.map(s=>`<span>${s}</span>`).join('');t.innerHTML=html+html+html+html});

/* ---------- Historia caos → orden ---------- */
(function(){
  const story=document.getElementById('problema'), stage=document.getElementById('stage'), wrap=document.getElementById('bubbles'); if(!story) return;
  const CH={
    WA:`<svg viewBox="0 0 26 26" aria-label="WhatsApp"><rect width="26" height="26" rx="7" fill="#25D366"/><path d="M13 5.6a7.3 7.3 0 00-6.3 11l-1 3.8 3.9-1A7.3 7.3 0 1013 5.6z" fill="none" stroke="#fff" stroke-width="1.7" stroke-linejoin="round"/><path d="M10.3 9.4c.2-.4.6-.4.8 0l.6 1.3c.1.3 0 .5-.2.7l-.4.4c.5 1 1.3 1.8 2.3 2.3l.4-.4c.2-.2.5-.3.7-.2l1.3.6c.4.2.4.6 0 .8-.6.5-1.3.8-2 .6-2-.6-3.7-2.3-4.2-4.3-.2-.6 0-1.3.7-1.8z" fill="#fff"/></svg>`,
    IG:`<svg viewBox="0 0 26 26" aria-label="Instagram"><defs><linearGradient id="igg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FEDA75"/><stop offset=".3" stop-color="#FA7E1E"/><stop offset=".6" stop-color="#D62976"/><stop offset="1" stop-color="#4F5BD5"/></linearGradient></defs><rect width="26" height="26" rx="7" fill="url(#igg)"/><rect x="6.5" y="6.5" width="13" height="13" rx="4" fill="none" stroke="#fff" stroke-width="1.7"/><circle cx="13" cy="13" r="3.1" fill="none" stroke="#fff" stroke-width="1.7"/><circle cx="16.9" cy="9.1" r=".95" fill="#fff"/></svg>`,
    FB:`<svg viewBox="0 0 26 26" aria-label="Facebook"><rect width="26" height="26" rx="7" fill="#1877F2"/><path d="M14.3 21v-6.6h2.2l.4-2.7h-2.6v-1.7c0-.8.3-1.3 1.4-1.3h1.3V6.3c-.2 0-1.1-.1-2-.1-2 0-3.3 1.2-3.3 3.4v2.1H9.4v2.7h2.3V21z" fill="#fff"/></svg>`,
    EM:`<svg viewBox="0 0 26 26" aria-label="Correo"><rect width="26" height="26" rx="7" fill="#F8FAFC"/><rect x="5.5" y="8" width="15" height="10.5" rx="2" fill="none" stroke="#EA4335" stroke-width="1.7"/><path d="M6 9l7 5.2L20 9" fill="none" stroke="#3B82F6" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/></svg>`};
  const B=[
    {ch:'WA',from:'Cliente · 7:02 a. m.',t:'¿Tienen disponibilidad hoy?',c:[.2,.26,-3],a:['Agente IA','p-cyan']},
    {ch:'IG',from:'Instagram · 8:15 a. m.',t:'¿Precio? Me interesa',c:[.2,.38,2],a:['Ventas','p-violet']},
    {ch:'EM',from:'Correo · 9:30 a. m.',t:'Solicitud de cotización urgente',c:[.82,.45,-2],a:['Andrés','p-blue']},
    {ch:'WA',from:'Cliente · 11:48 a. m.',t:'Hola… ¿me responden por favor?',c:[.2,.51,3],a:['Laura','p-cyan']},
    {ch:'FB',from:'Facebook · 2:10 p. m.',t:'¿Hacen envíos a Medellín?',c:[.82,.2,2],a:['Agente IA','p-cyan']},
    {ch:'WA',from:'Cliente · 6:55 p. m.',t:'Quiero cambiar mi cita',c:[.82,.33,-3],a:['Agente IA','p-cyan']}
  ];
  const els=B.map((b,i)=>{const e=document.createElement('div');e.className='sb';const c=CH[b.ch];
    e.innerHTML=`<span class="ch-ic">${c}</span><span class="tx"><small>${b.from}</small><span>${b.t}</span></span><span class="asg pill ${b.a[1]}">${b.a[0]}</span><span class="unread">${[3,2,1,4,1,2][i]}</span>`;
    wrap.appendChild(e);return e});
  const frame=document.getElementById('inboxFrame'), done=document.getElementById('doneCard'), dim=story.querySelector('.stage-dim');
  const sC=story.querySelector('.s-chaos'), sO=story.querySelector('.s-order'), pend=document.getElementById('mPend'), mbar=document.getElementById('mBar'), sp=document.getElementById('storyProg');
  let p=0,vis=false,t0=performance.now();
  function prog(){const r=story.getBoundingClientRect();p=clamp(-r.top/(story.offsetHeight-innerHeight))}
  function render(now){
    const W=stage.clientWidth,H=stage.clientHeight,tt=(now-t0)/1000;
    els.forEach((e,i)=>{
      const b=B[i];
      const a=clamp((p-.34-i*.025)/.07);
      const m=ease(clamp((p-.42-i*.03)/.2));
      const oy=.27+i*.112;
      const wob=(1-m)*(RM?0:1);
      const x=lerp(b.c[0],.5,m)*W + Math.sin(tt*1.3+i*2)*4*wob;
      const bw=e.offsetWidth/2+6;const xx=clamp(x,bw,W-bw);
      const y=lerp(b.c[1],oy,m)*H + Math.cos(tt*1.1+i)*5*wob;
      const r=lerp(b.c[2],0,m)+Math.sin(tt+i)*1.5*wob;
      const s=lerp(.85,1,a);
      e.style.opacity=a;
      e.style.transform=`translate(${xx}px,${y}px) translate(-50%,-50%) rotate(${r}deg) scale(${s})`;
      e.classList.toggle('assigned',p>.6+i*.03);
    });
    const fo=clamp((p-.38)/.14);
    frame.style.opacity=fo;frame.style.transform=`scale(${lerp(.94,1,fo)})`;
    dim.style.background=`rgba(8,16,32,${fo*.45})`;
    const up=clamp(p/.38), downv=clamp((p-.45)/.35);
    const n=Math.round(47*up*(1-downv));
    pend.textContent=n; pend.classList.toggle('hot',n>0&&p<.45);
    mbar.style.width=(n/47*100)+'%'; mbar.classList.toggle('cool',p>=.45);
    sC.classList.toggle('on',p<.5); sO.classList.toggle('on',p>=.5);
    done.classList.toggle('on',p>.82);
    sp.style.width=(p*100)+'%';
  }
  function loop(now){prog();render(now);if(vis) requestAnimationFrame(loop)}
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis) requestAnimationFrame(loop)},{rootMargin:'100px 0px'}).observe(story);
  prog();render(performance.now());
})();

/* ---------- Escenas apiladas ---------- */
const cards=[...document.querySelectorAll('.scard')];
function stackFx(){
  if(innerWidth<=1020){cards.forEach(c=>{c.style.transform='';c.firstElementChild.style.filter=''});return}
  cards.forEach((c,i)=>{const nx=cards[i+1];if(!nx){c.style.transform='';return}
    const top=parseFloat(getComputedStyle(c).top);const nr=nx.getBoundingClientRect();
    const k=clamp(1-(nr.top-top)/c.offsetHeight);
    c.style.transform=`scale(${1-.06*k})`;c.firstElementChild.style.filter=`brightness(${1-.45*k})`});
}
addEventListener('scroll',stackFx,{passive:true});addEventListener('resize',stackFx);stackFx();

/* ---------- Demo interactiva ---------- */
(function(){
  const chat=document.getElementById('chat'), rep=document.getElementById('replies'), log=document.getElementById('log'), st=document.getElementById('phStatus'); if(!chat) return;
  const T='9:41 p. m.'; let busy=false, timers=[];
  const IC={in:['#i-chat','#3B82F6'],ai:['#i-spark','#8B5CF6'],cal:['#i-cal','#22D3EE'],ok:['#i-check','#22D3EE'],hand:['#i-hand','#C4B5FD'],db:['#i-chart','#3B82F6']};
  const wait=ms=>new Promise(r=>timers.push(setTimeout(r,RM?0:ms)));
  const scroll=()=>chat.scrollTop=chat.scrollHeight;
  function add(cls,html){const m=document.createElement('div');m.className='msg '+cls;m.innerHTML=html;chat.appendChild(m);scroll();return m}
  function logIt(k,title,sub){const e=log.querySelector('.empty');if(e)e.remove();const li=document.createElement('li');li.style.setProperty('--c',IC[k][1]);li.innerHTML=`<span class="dot"><svg><use href="${IC[k][0]}"/></svg></span><div><b>${title}</b><small>${sub}</small></div>`;log.appendChild(li)}
  async function bot(text,who){st.textContent='escribiendo…';const t=add('bot typing','<span class="typing"><i></i><i></i><i></i></span>');await wait(950);t.remove();st.textContent='en línea';add('bot',(who?`<small style="color:var(--cyan);font-size:.7rem;display:block">${who}</small>`:'')+text+`<span class="tm">${T}</span>`)}
  function replies(list){rep.innerHTML='';list.forEach((r,i)=>{const b=document.createElement('button');b.className='qr';b.style.animationDelay=i*70+'ms';b.textContent=r[0];b.onclick=()=>{if(busy)return;go(r[0],r[1])};rep.appendChild(b)})}
  const MAIN=[['Quiero agendar una cita','cita'],['¿Cuál es su horario?','horario'],['Necesito una cotización','cotiza'],['Hablar con una persona','persona']];
  async function go(label,key){
    busy=true;rep.innerHTML='';
    if(label) add('me',label+`<span class="tm">${T}</span>`);
    if(key==='cita'){logIt('in','Mensaje recibido','WhatsApp · fuera del horario de atención');await wait(500);logIt('ai','Intención detectada','Agendar una cita');await wait(450);logIt('db','Agenda consultada','2 espacios disponibles');await bot('¡Claro! Tengo espacio mañana a las 10:00 a. m. o el jueves a las 3:30 p. m. ¿Cuál prefieres?');replies([['Jueves 3:30 p. m.','slot'],['Mañana 10:00 a. m.','slot']])}
    else if(key==='slot'){logIt('cal','Cita creada en tu agenda',label);await bot(`<span class="pill p-cyan">Cita confirmada</span><b>${label}</b>Te enviaré un recordatorio el día anterior. ¡Te esperamos!`);chat.lastElementChild.classList.add('card');await wait(350);logIt('ok','Recordatorio programado','Se enviará 24 h antes');await wait(350);logIt('db','Cliente guardado','Con su historial de conversación');replies([['Volver a empezar','reset']])}
    else if(key==='horario'){logIt('in','Mensaje recibido','WhatsApp');await wait(450);logIt('ai','Intención detectada','Información general');await wait(400);logIt('db','Respuesta desde tu información','Horarios configurados por tu negocio');await bot('Atendemos de lunes a sábado, de 8:00 a. m. a 6:00 p. m. Y por este chat te respondo a cualquier hora.');replies([MAIN[0],MAIN[3]])}
    else if(key==='cotiza'){logIt('in','Mensaje recibido','WhatsApp');await wait(450);logIt('ai','Intención detectada','Solicitud de cotización');await bot('Con gusto. Cuéntame qué producto o servicio necesitas y te preparo la cotización.');await wait(300);logIt('hand','Borrador enviado a revisión','Un asesor la aprueba antes de enviarla');await bot('Listo, ya la preparé. Un asesor la revisa y te la envía en breve.');replies([MAIN[3],['Volver a empezar','reset']])}
    else if(key==='persona'){logIt('in','Mensaje recibido','WhatsApp');await wait(450);logIt('ai','Intención detectada','Atención humana');await wait(400);logIt('hand','Conversación asignada','A Laura (Ventas), con el resumen del chat');await bot('Te conecto con alguien del equipo. Ya le dejé el resumen de tu conversación.');await wait(500);add('sys','Laura se unió a la conversación');await bot('¡Hola! Soy Laura. Ya vi lo que necesitas, ¿seguimos?','Laura · Ventas');replies([['Volver a empezar','reset']])}
    else if(key==='reset'){start();return}
    busy=false;
  }
  async function start(){timers.forEach(clearTimeout);timers=[];busy=true;chat.innerHTML='';log.innerHTML='<li class="empty">Elige una opción en el chat para ver qué hace el agente.</li>';rep.innerHTML='';
    add('sys','Hoy');await bot('¡Hola! Soy el asistente virtual de Tu negocio. ¿En qué te puedo ayudar?');replies(MAIN);busy=false}
  document.getElementById('demoReset').onclick=start;
  let started=false;
  new IntersectionObserver(es=>{if(es[0].isIntersecting&&!started){started=true;start()}},{threshold:.3}).observe(chat);
})();

/* ---------- Tilt en tarjetas ---------- */
if(FINE&&!RM){
  const tiltEl=(el,amt)=>{el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect();const dx=(e.clientX-r.left)/r.width-.5,dy=(e.clientY-r.top)/r.height-.5;el.style.transform=`perspective(900px) rotateY(${dx*amt}deg) rotateX(${-dy*amt}deg) translateY(-4px)`});el.addEventListener('pointerleave',()=>el.style.transform='')};
  document.querySelectorAll('.gcard .photo').forEach(p=>tiltEl(p,12));
  document.querySelectorAll('.tiltc').forEach(p=>tiltEl(p,8));
  const box=document.getElementById('ctaBox');
  box&&box.addEventListener('pointermove',e=>{const r=box.getBoundingClientRect();box.style.setProperty('--sx',e.clientX-r.left+'px');box.style.setProperty('--sy',e.clientY-r.top+'px')});
}



/* ===================== PÁGINAS INTERNAS ===================== */
/* brillo que sigue el cursor en tarjetas de beneficios */
document.querySelectorAll('.bcard').forEach(c=>c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();c.style.setProperty('--mx',e.clientX-r.left+'px');c.style.setProperty('--my',e.clientY-r.top+'px')}));

/* pasos de metodología: se encienden al entrar */
(function(){const st=[...document.querySelectorAll('.step')];if(!st.length)return;
  const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const i=st.indexOf(e.target);setTimeout(()=>e.target.classList.add('in'),RM?0:i*220);o.unobserve(e.target)}}),{threshold:.4});st.forEach(s=>o.observe(s))})();

/* Formato COP */
const cop=n=>'$'+Math.round(n).toLocaleString('es-CO');

/* Arma tu plan · Agentes de IA (precios oficiales 2026) */
(function(){
  const box=document.getElementById('builder'); if(!box) return;
  const btns=[...box.querySelectorAll('.ag')], mens=document.getElementById('bMen'), imp=document.getElementById('bImp'), sav=document.getElementById('bSave'), cnt=document.getElementById('bCount');
  const T={1:[650000,600000],2:[1100000,1000000],3:[1500000,1450000]};
  function calc(){
    const n=btns.filter(b=>b.getAttribute('aria-pressed')==='true').length;
    let m=0,i=0,s='';
    if(n>=1&&n<=3){[m,i]=T[n]} else if(n>3){m=T[3][0]+300000*(n-3);i=T[3][1]+450000*(n-3)}
    if(n===2) s='Ahorras 15 %'; if(n>=3) s=n===3?'Mejor valor · ahorras 23 %':'Mejor valor + agentes extra';
    cnt.textContent=n===0?'Elige al menos un agente':(n+(n===1?' agente':' agentes'));
    mens.textContent=n?cop(m):'—'; imp.textContent=n?cop(i):'—'; sav.textContent=s; sav.style.visibility=s?'visible':'hidden';
  }
  btns.forEach(b=>b.addEventListener('click',()=>{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')==='true'?'false':'true');calc()}));
  calc();
})();

/* Pestañas · Precios */
(function(){
  const tabs=[...document.querySelectorAll('.tab[data-tab]')].filter(t=>document.getElementById(t.dataset.tab)); if(!tabs.length) return;
  function sel(t){tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);document.getElementById(x.dataset.tab).classList.toggle('on',on)});history.replaceState(null,'','#'+t.dataset.tab)}
  tabs.forEach(t=>t.addEventListener('click',()=>sel(t)));
  const h=location.hash.slice(1); const t=tabs.find(x=>x.dataset.tab===h); if(t) sel(t);
})();

/* Lista de espera (prototipo: no envía datos) */
document.querySelectorAll('form.wait').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();if(!f.checkValidity()){f.reportValidity();return}f.classList.add('done');f.querySelector('button').textContent='¡Listo!';f.querySelectorAll('input').forEach(i=>i.disabled=true)}));

/* Cuenta regresiva aproximada Academia (marzo 2027) */
(function(){const c=document.getElementById('countdown');if(!c)return;
  const end=new Date('2027-03-01T08:00:00-05:00');
  function tick(){let d=Math.max(0,end-new Date());const D=Math.floor(d/864e5);d-=D*864e5;const H=Math.floor(d/36e5);d-=H*36e5;const M=Math.floor(d/6e4);
    c.innerHTML=`<div><b>${D}</b><small>días</small></div><div><b>${H}</b><small>horas</small></div><div><b>${M}</b><small>min</small></div>`}
  tick();setInterval(tick,30000)})();

/* Oficina Virtual 3D · escena interactiva */
(function(){
  const stage=document.getElementById('o3d'); if(!stage) return;
  const floor=stage.querySelector('.floor'); let rz=-38, drag=null, auto=!RM, last=performance.now();
  const set=v=>{rz=v;floor.style.setProperty('--rz',rz+'deg');stage.style.setProperty('--rz',rz+'deg')};
  stage.addEventListener('pointerdown',e=>{drag={x:e.clientX,r:rz};auto=false;stage.setPointerCapture(e.pointerId)});
  stage.addEventListener('pointermove',e=>{if(drag) set(drag.r+(e.clientX-drag.x)*.35)});
  stage.addEventListener('pointerup',()=>{drag=null;setTimeout(()=>auto=!RM,2500)});
  const ancs=[...stage.querySelectorAll('.anc')], bl=[...stage.querySelectorAll('.o3d-bills .bill')];
  function place(){const sr=stage.getBoundingClientRect();ancs.forEach((a,i)=>{const r=a.getBoundingClientRect();const b=bl[i];if(!b)return;b.style.left=(r.left-sr.left)+'px';b.style.top=(r.top-sr.top)+'px';b.style.zIndex=Math.round(r.top)})}
  (function loop(t){if(auto&&!drag) set(rz+(t-last)*.004);last=t;place();requestAnimationFrame(loop)})(last);
  const info=document.getElementById('o3dInfo');
  const bills=[...stage.querySelectorAll('.o3d-bills .bill')];
  function show(b){bills.forEach(x=>x.classList.toggle('sel',x===b));info.innerHTML=`<b>${b.dataset.n}</b><p>${b.dataset.d}</p><div class="st"><span class="pill p-cyan">${b.dataset.s}</span><span class="pill p-violet">${b.dataset.k}</span></div>`}
  bills.forEach(b=>{b.addEventListener('click',e=>{e.stopPropagation();show(b)});b.addEventListener('pointerdown',e=>e.stopPropagation())});
  set(-38);
})();

/* Sub-navegación de Agentes: resalta la sección visible */
(function(){const links=[...document.querySelectorAll('.subnav a')];if(!links.length)return;
  const secs=links.map(a=>document.querySelector(a.getAttribute('href'))).filter(Boolean);
  const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}}),{rootMargin:'-45% 0px -50% 0px'});
  secs.forEach(s=>o.observe(s))})();

/* anclas internas: desplazamiento suave (también dentro del archivo único) */
document.addEventListener('click',function(e){if(e.defaultPrevented)return;var a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;var id=a.getAttribute('href').slice(1);if(!id||id==='whatsapp')return;var t=document.getElementById(id);if(t){e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'})}});

/* Portafolio de webs: botón pausar/reanudar */
(function(){var st=document.querySelector('[data-pw]');if(!st)return;var b=st.querySelector('.pw-pause');if(!b)return;
b.addEventListener('click',function(){var p=st.classList.toggle('paused');b.setAttribute('aria-pressed',p?'true':'false');b.setAttribute('aria-label',p?'Reanudar el desplazamiento del portafolio':'Pausar el desplazamiento del portafolio')});})();

/* Portafolio: inclinación 3D al pasar el cursor */
(function(){var st=document.querySelector('[data-pw]');if(!st||!matchMedia('(hover:hover)').matches)return;
st.addEventListener('pointermove',function(e){var c=e.target.closest&&e.target.closest('.pw-card');if(!c)return;var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.setProperty('--ry',(x*14).toFixed(2)+'deg');c.style.setProperty('--rx',(-y*10).toFixed(2)+'deg')});
st.addEventListener('pointerout',function(e){var c=e.target.closest&&e.target.closest('.pw-card');if(c&&!c.contains(e.relatedTarget)){c.style.setProperty('--ry','0deg');c.style.setProperty('--rx','0deg')}});})();

})();
