/* Nódulo · traducción ES → EN (idioma original: español de Colombia). */
(function(){
if(window.NODI18N)return;
var DICT=__DICT__;
var SKIP={SCRIPT:1,STYLE:1,NOSCRIPT:1,TEXTAREA:1};
var CLIMB={A:1,B:1,STRONG:1,EM:1,I:1,U:1,MARK:1,SMALL:1,SPAN:1,SUP:1,SUB:1,ABBR:1,CITE:1,CODE:1,TIME:1};
var ATTRS=['placeholder','aria-label','title','alt','data-n','data-d','data-s','data-k','data-tip','data-label','data-t','data-ph','data-words','value'];
var LANG='es';
function readLang(){
  try{if(window.__LANG)return window.__LANG}catch(e){}
  try{var v=localStorage.getItem('nodLang');if(v)return v}catch(e){}
  try{var m=/(?:^|;)nodlang:(es|en)/.exec(window.name||'');if(m)return m[1]}catch(e){}
  return 'es';
}
LANG=readLang();
function saveLang(l){
  try{localStorage.setItem('nodLang',l)}catch(e){}
  try{window.name=(window.name||'').replace(/(^|;)nodlang:(es|en)/g,'')+';nodlang:'+l}catch(e){}
}
function hasText(n){return n.nodeType===3&&/\S/.test(n.nodeValue)}
function directText(el){for(var c=el.firstChild;c;c=c.nextSibling)if(hasText(c))return true;return false}
function inSkip(el){for(;el&&el.nodeType===1;el=el.parentNode){var t=el.tagName.toUpperCase();if(SKIP[t]===1||(el.hasAttribute&&el.hasAttribute('data-noi18n')))return true}return false}
function unitFor(tn){
  var x=tn.parentNode;
  while(x&&x.parentNode&&x.parentNode.nodeType===1&&CLIMB[x.tagName.toUpperCase()]&&directText(x.parentNode)&&x.parentNode.tagName.toUpperCase()!=='BODY')x=x.parentNode;
  return x;
}
var NUMRE=/<\/?\d+\/?>|\d+(?:[.,]\d+)*/g;
function normNums(s){var nums=[];var k=s.replace(NUMRE,function(m){if(m.charAt(0)==='<')return m;nums.push(m);return '#'});return {key:k,nums:nums}}
function tpl(el){
  var nodes=[],out='';
  (function walk(n){
    for(var c=n.firstChild;c;c=c.nextSibling){
      if(c.nodeType===3){out+=c.nodeValue}
      else if(c.nodeType===1){
        var i=nodes.length+1;nodes.push(c);
        var t=c.tagName.toUpperCase();
        if(t==='BR'||t==='SVG'||t==='IMG'||t==='INPUT'||!c.firstChild){out+='<'+i+'/>'}
        else{out+='<'+i+'>';walk(c);out+='</'+i+'>'}
      }
    }
  })(el);
  var nn=normNums(out.replace(/\s+/g,' ').trim());
  return {key:nn.key,nums:nn.nums,nodes:nodes};
}
function fmtNum(n){
  if(/^\d{1,3}(\.\d{3})+$/.test(n))return n.replace(/\./g,',');
  if(/^\d+,\d{1,2}$/.test(n))return n.replace(',','.');
  return n;
}
function lookup(key){var v=DICT[key];return v===undefined?null:v}
function fillNums(s,nums){var i=0;return s.replace(/#/g,function(){var n=nums[i++];return n===undefined?'#':fmtNum(n)})}
function rebuild(el,en,t){
  var frag=document.createDocumentFragment(),stack=[frag];
  var parts=en.split(/(<\d+\/>|<\d+>|<\/\d+>)/);
  var used={};
  /* números: se reparten en orden de aparición */
  var ni=0;
  parts.forEach(function(p){
    if(!p)return;
    var m;
    if(m=/^<(\d+)\/>$/.exec(p)){var nd=t.nodes[+m[1]-1];if(nd)stack[stack.length-1].appendChild(nd)}
    else if(m=/^<(\d+)>$/.exec(p)){var nd2=t.nodes[+m[1]-1];if(nd2){while(nd2.firstChild)nd2.removeChild(nd2.firstChild);stack[stack.length-1].appendChild(nd2);stack.push(nd2)}else stack.push(stack[stack.length-1])}
    else if(/^<\/\d+>$/.test(p)){if(stack.length>1)stack.pop()}
    else{
      var txt=p.replace(/#/g,function(){var n=t.nums[ni++];return n===undefined?'#':fmtNum(n)});
      stack[stack.length-1].appendChild(document.createTextNode(txt));
    }
  });
  while(el.firstChild)el.removeChild(el.firstChild);
  el.appendChild(frag);
}
function collect(root){
  var units=[],seen=new Set();
  var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),n,tns=[];
  while(n=w.nextNode())if(hasText(n))tns.push(n);
  tns.forEach(function(tn){
    var p=tn.parentNode;if(!p||p.nodeType!==1||inSkip(p))return;
    var u=unitFor(tn);if(seen.has(u))return;
    for(var a=u.parentNode;a&&a.nodeType===1;a=a.parentNode)if(seen.has(a))return;
    seen.add(u);units.push(u);
  });
  return units;
}
function attrsOf(root){
  var out=[];
  var list=root.nodeType===1?[root].concat([].slice.call(root.querySelectorAll('*'))):[];
  list.forEach(function(el){
    if(inSkip(el))return;
    for(var i=0;i<ATTRS.length;i++){var a=ATTRS[i];if(!el.hasAttribute(a))continue;var v=el.getAttribute(a);
      if(a==='value'&&!/^(submit|button)$/i.test(el.getAttribute('type')||''))continue;
      if(/[A-Za-zÁÉÍÓÚáéíóúñÑ¿¡]{2,}/.test(v))out.push({el:el,attr:a,val:v});}
  });
  return out;
}
function translate(root){
  if(LANG!=='en')return;
  root=root||document.body;if(!root)return;
  var jobs=collect(root).map(function(u){var t=tpl(u);return {u:u,t:t,en:lookup(t.key)}});
  jobs.forEach(function(j){ if(j.en!==null&&j.en!==j.t.key)rebuild(j.u,j.en,j.t); });
  attrsOf(root).forEach(function(o){
    var nn=normNums(o.val.replace(/\s+/g,' ').trim());var en=lookup(nn.key);
    if(en!==null){var i=0;o.el.setAttribute(o.attr,en.replace(/#/g,function(){var x=nn.nums[i++];return x===undefined?'#':fmtNum(x)}))}
  });
}
function translateHead(){
  if(LANG!=='en')return;
  var nn=normNums((document.title||'').trim());var en=lookup(nn.key);if(en)document.title=fillNums(en,nn.nums);
  var m=document.querySelector('meta[name=description]');
  if(m){var k=normNums(m.getAttribute('content')||'');var e2=lookup(k.key);if(e2)m.setAttribute('content',fillNums(e2,k.nums))}
  document.documentElement.setAttribute('lang',LANG);
}
function t(s){ /* traducir una cadena suelta (texto plano) */
  if(LANG!=='en'||!s)return s;var nn=normNums(String(s).replace(/\s+/g,' ').trim());var en=lookup(nn.key);return en===null?s:fillNums(en,nn.nums);
}
var pending=new Set(),sched=false,busy=false,obs=null;
function flush(){
  sched=false;if(LANG!=='en')return;busy=true;
  var items=[];pending.forEach(function(x){items.push(x)});pending.clear();
  items.forEach(function(x){if(x.isConnected!==false)translate(x)});
  busy=false;
}
function queue(n){
  if(busy||LANG!=='en')return;
  var el=n.nodeType===1?n:n.parentNode;if(!el||el.nodeType!==1)return;
  pending.add(el);if(!sched){sched=true;(window.queueMicrotask||function(f){Promise.resolve().then(f)})(flush)}
}
function watch(){
  if(LANG!=='en'||obs||!window.MutationObserver)return;
  obs=new MutationObserver(function(ms){
    if(busy)return;
    ms.forEach(function(m){
      if(m.type==='childList')m.addedNodes.forEach(queue);
      else if(m.type==='characterData')queue(m.target);
    });
  });
  obs.observe(document.documentElement,{childList:true,subtree:true,characterData:true});
}
function setLang(l){
  saveLang(l);
  if(window.parent&&window.parent!==window){try{window.parent.postMessage({nodLang:l},'*')}catch(e){}}
  if(window.parent&&window.parent!==window){window.__LANG=l;return}
  location.reload();
}
function markSwitch(){
  document.querySelectorAll('[data-lang]').forEach(function(b){
    var on=b.getAttribute('data-lang')===LANG;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
}
document.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('[data-lang]');if(!b)return;
  e.preventDefault();var l=b.getAttribute('data-lang');if(l!==LANG)setLang(l);
});
window.NODI18N={lang:function(){return LANG},t:t,translate:translate,collect:collect,tpl:tpl,dict:DICT,attrs:attrsOf,set:setLang};
window.__nodT=t;
/* Nodo (chat): entender preguntas en inglés añadiendo las palabras clave equivalentes en español */
var EN2ES=[
 [/\bwhat do(es)? (you|your company|nodulo) do\b|\b(what is|who are you guys|who are|what do you do|about)\b.*\b(nodulo|you|company)\b|\bcompany\b|\bnodulo\b/,'que es nodulo quienes son que hacen empresa nodulo'],
 [/\b(solutions?|services?|offer|products?|portfolio|lines)\b/,'soluciones servicios que ofrecen productos'],
 [/\b(web ?sites?|web ?pages?|landings?|webs?)\b/,'pagina web sitio web landing web corporativa'],
 [/\b(online stores?|e-?commerce|stores?|shops?|sell online|selling online)\b/,'tienda virtual tienda online ecommerce vender en linea'],
 [/\b(dashboards?|metrics|indicators|reports?|data|custom software)\b/,'dashboard tablero indicadores reportes datos software a medida'],
 [/\b(crm|inbox|customer (service|support)|follow[- ]?up|automation|automate|conversa|branches|locations)\b/,'crm atencion al cliente bandeja seguimiento automatizacion automatizar conversa nodulo conversa sedes'],
 [/\b(ai|artificial intelligence|chatbots?|bots?|agents?|virtual assistant|reception|collections?)\b/,'agente agentes inteligencia artificial ia chatbot bot asistente virtual nodulo agentes recepcion cobranza'],
 [/\b(price|prices|pricing|how much|cost|costs|fee|fees|quote|budget|rates?)\b/,'precio precios cuanto cuesta cuanto vale costo tarifa cotizacion presupuesto'],
 [/\b(plans?|packages?|bundles?|combos?)\b/,'plan planes combo paquete'],
 [/\b(monthly|one[- ]time|how (do|to) (i )?pay|payment|pay|installments?)\b/,'mensual mensualidad pago unico una sola vez como se paga forma de pago'],
 [/\b(vat|iva|tax|taxes)\b/,'iva incluye iva impuesto impuestos'],
 [/\b(get started|start|begin|first step|book|schedule|appointment|meeting|diagnostic)\b/,'diagnostico empezar comenzar primer paso agendar agenda cita reunion'],
 [/\b(how long|timeline|time|weeks?|ready|deadline|duration|delivery)\b/,'cuanto tarda tiempo tiempos demora semanas plazo duracion'],
 [/\b(method|methodology|how do you work|process|steps)\b/,'metodologia como trabajan proceso pasos metodo'],
 [/\b(office|3d|virtual office|metaverse)\b/,'oficina oficina virtual 3d oficina 3d'],
 [/\b(academy|courses?|ebooks?|diploma|training|learn|videos?)\b/,'academia curso cursos ebook diplomado capacitacion aprender video'],
 [/\b(industry|sector|my business|restaurants?|clinics?|dentist(ry)?|vet(erinar(y|ian))?|barber|beauty|lawyers?|accountants?|real estate|gym|school)\b/,'sector mi negocio restaurante clinica odontologia veterinaria barberia belleza abogado contador inmobiliaria gimnasio academia'],
 [/\b(log ?in|sign ?in|my account|access|portal|password|client dashboard)\b/,'dashboard clientes login ingresar iniciar sesion mi cuenta acceso portal contrasena'],
 [/\b(personal data|privacy|data protection|my data|security|cookies)\b/,'datos personales privacidad proteccion de datos mis datos seguridad cookies habeas data'],
 [/\b(terms|conditions|legal|intellectual property|copyright)\b/,'terminos condiciones aviso legal legal propiedad intelectual'],
 [/\b(faq|questions?|doubts?)\b/,'preguntas frecuentes faq dudas'],
 [/\b(where|location|city|address|remote|in[- ]person|colombia|barranquilla|bogota)\b/,'donde estan ubicacion ciudad direccion presencial remoto colombia barranquilla bogota'],
 [/\b(contact|phone|number|email|call|reach|write to you)\b/,'contacto contactar telefono numero correo email llamar'],
 [/\b(combine|just one|only one|one solution|by parts|one node)\b/,'combinar empezar con uno un solo nodo solo una solucion por partes'],
 [/\b(know (it is|it'?s) (an )?ai|transparen(t|cy)|human (oversight|supervis\w+)|escalate|supervision)\b/,'clientes sabran saben que es ia transparencia humano supervisa escala supervision'],
 [/\b(minimum (term|commitment)|commitment|contract|cancel|lock[- ]?in)\b/,'permanencia contrato minimo meses de contrato cancelar'],
 [/\b(business|erp|integrat\w*|migrat\w*|accounting software|several systems|custom)\b/,'business nodulo business erp integrar sistema contable varios sistemas software contable integracion migracion a la medida'],
 [/\b(whatsapp fees?|meta|extra costs?|third[- ]part(y|ies)|payment gateway|commission)\b/,'whatsapp meta tarifas de whatsapp costos adicionales terceros pasarela comision'],
 [/\b(hello|hi|hey|good (morning|afternoon|evening)|greetings)\b/,'hola buenas saludos'],
 [/\b(thanks|thank you|great|perfect|awesome|excellent)\b/,'gracias muchas gracias genial perfecto excelente'],
 [/\b(bye|goodbye|see you|later)\b/,'chao adios hasta luego nos vemos'],
 [/\b(who are you|your name|are you (a )?(human|robot|bot|real|ai))\b/,'quien eres como te llamas tu nombre eres humano eres una persona eres un robot eres ia eres real'],
 [/\b(how are you|how'?s it going)\b/,'como estas como vas'],
 [/\b(advisor|adviser|human|real person|talk to (someone|a person)|representative)\b/,'asesor humano persona real hablar con alguien representante'],
 [/\b(idiot|stupid|shit|fuck|damn|useless|trash)\b/,'idiota estupido mierda inutil basura']
];
function qEs(text){
  if(LANG!=='en'||!text)return text;
  var low=String(text).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9\s'-]/g,' ');
  var extra=[];EN2ES.forEach(function(r){if(r[0].test(low))extra.push(r[1])});
  return extra.length?text+' '+extra.join(' '):text;
}
window.__nodQ=qEs;
/* Panel: toasts con partes dinámicas y asistente Nodo del panel (preguntas y respuestas con datos) */
function tm(s){
  if(LANG!=='en'||!s)return s;var e=t(s);if(e!==s)return e;var m;
  if(m=/^Abriría la configuración de (.+)\.$/.exec(s))return 'Would open the settings of '+t(m[1])+'.';
  if(m=/^Abriría (.+) en una pestaña nueva, con inicio de sesión único\.$/.exec(s))return 'Would open '+t(m[1])+' in a new tab, with single sign-on.';
  if(m=/^Se enviaría una invitación por correo para un nuevo usuario de (.+)\.$/.exec(s))return 'An email invitation would be sent to a new user of '+t(m[1])+'.';
  if(m=/^Mesa (.+?) (reservada|disponible)\.$/.exec(s))return 'Table '+m[1]+(m[2]==='reservada'?' reserved.':' available.');
  return s;
}
window.__nodTM=tm;
var PQ=[
 [/\b(sell|sold|sale|sales|revenue|invoice\w*|billed)\b/,' ventas vendi '],
 [/\b(restock|re-?order|inventory|stock|run(ning)? out|out of)\b/,' reponer stock '],
 [/\b(payable|pay|supplier|vendor|debt|owe)\b/,' pagar proveedor deuda '],
 [/\b(tax|taxes|due|deadline|vat|withholding)\b/,' impuestos vencen '],
 [/\b(expense|expenses|purchase|purchases|spend|spent|cost)\b/,' gastos compras '],
 [/\b(hello|hi|hey|good (morning|afternoon|evening))\b/,' hola ']
];
function pq(q){if(LANG!=='en')return q;var low=String(q).toLowerCase(),x=[];PQ.forEach(function(r){if(r[0].test(low))x.push(r[1])});return x.length?q+' '+x.join(' '):q}
function enNum(s){return s.replace(/\d{1,3}(?:\.\d{3})+(?!\d)/g,function(m){return m.replace(/\./g,',')}).replace(/(\d),(\d{1,2})(?!\d)/g,'$1.$2')}
var MES={ene:'Jan',feb:'Feb',mar:'Mar',abr:'Apr',may:'May',jun:'Jun',jul:'Jul',ago:'Aug',sep:'Sep',oct:'Oct',nov:'Nov',dic:'Dec',septiembre:'September',octubre:'October',noviembre:'November'};
function mes(x){return x.replace(/\b(\d\d) (ene|feb|mar|abr|may|jun|jul|ago|sep|oct|nov|dic)\b/g,function(m,d,a){return MES[a]+' '+d}).replace(/vs (septiembre|octubre)/g,function(m,a){return 'vs '+MES[a]})}
function pa(r){var o=pa0(r);return o===r?r:mes(o)}
function pa0(r){
  if(LANG!=='en'||!r)return r;var e=t(r);if(e!==r)return e;var m,i;
  if(m=/^En octubre (.+?) vendió <b>(.+?)<\/b> \((.+?)\)\. El producto más vendido fue <b>(.+?)<\/b>\.$/.exec(r))return enNum('In October '+t(m[1])+' sold <b>'+m[2]+'</b> ('+m[3]+'). The best-selling product was <b>'+t(m[4])+'</b>.');
  if(m=/^Hay <b>(\d+)<\/b> productos bajo el mínimo en (.+?): (.+)\.$/.exec(r))return 'There are <b>'+m[1]+'</b> products below the minimum at '+t(m[2])+': '+m[3].split(', ').map(function(x){return t(x)}).join(', ')+'.';
  if(m=/^Tienes <b>(.+?)<\/b> en cuentas por pagar\. La más próxima: (.+?), (.+?), vence el (.+?)\.$/.exec(r))return enNum('You have <b>'+m[1]+'</b> in accounts payable. The next one due: '+t(m[2])+', '+m[3]+', due '+m[4]+'.');
  if(m=/^El próximo vencimiento es <b>(.+?)<\/b> de (.+?), el (\d+) de noviembre\.$/.exec(r))return 'The next due date is <b>'+t(m[1])+'</b> for '+t(m[2])+', on November '+m[3]+'.';
  if(m=/^En octubre las compras fueron <b>(.+?)<\/b> y los gastos <b>(.+?)<\/b>\.$/.exec(r))return enNum('In October purchases were <b>'+m[1]+'</b> and expenses <b>'+m[2]+'</b>.');
  return r;
}
window.__nodPQ=pq;window.__nodPA=pa;


translateHead();translate(document.body);markSwitch();watch();
document.addEventListener('DOMContentLoaded',function(){translateHead();translate(document.body);markSwitch()});
})();
