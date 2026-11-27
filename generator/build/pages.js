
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
