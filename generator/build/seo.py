# -*- coding: utf-8 -*-
"""Capa SEO de Nódulo: metadata, canonical, robots, Open Graph, JSON-LD, imágenes, sitemap, robots.txt, llms.txt, 404."""
import re, json, os, glob, datetime
from PIL import Image

SITE = 'https://somosnodulo.com'          # dominio oficial previsto (cambiar solo aquí)
ORG_ID = SITE + '/#org'
EMAIL = 'noduloecosistemadigital@gmail.com'
PHONE = '+573011288232'
TODAY = datetime.date.today().isoformat()
OGIMG = SITE + '/assets/img/og-nodulo.png'
LOGO = SITE + '/assets/img/logo-nodulo.webp'
ROBOTS_IDX = 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1'

# slug: (title<=60, description<=160, tipo schema, nombre breadcrumb, keyword principal, intención)
P = {
 'index': ('Nódulo | Agentes de IA y automatización para empresas',
   'Presencia digital, automatización y agentes de IA para negocios en Colombia. Lo repetitivo, lo automatizamos; lo extraordinario, lo hace tu gente.',
   'home', 'Inicio', 'agentes de IA para empresas / automatización empresarial', 'Comercial · navegacional'),
 'paginas-web': ('Páginas webs para emprendedores y empresas | Nódulo',
   'Landing pages y webs corporativas con diseño premium para emprendedores y empresas, con portafolio de ideas y contacto por WhatsApp.',
   'service', 'Páginas web', 'páginas web para empresas / landing page', 'Comercial'),
 'tienda-virtual': ('Tienda virtual para vender en línea | Nódulo',
   'Tienda virtual con pagos seguros, gestión de pedidos y automatización de marketing para vender, cobrar y fidelizar clientes en línea.',
   'service', 'Tienda virtual', 'tienda virtual / tienda en línea', 'Comercial · transaccional'),
 'dashboards': ('Dashboards personalizados para empresas | Nódulo',
   'Dashboards que conectan la información de tu negocio y muestran tus indicadores clave en una sola pantalla, con actualización diaria y sin reportes a mano.',
   'service', 'Dashboards', 'dashboard para empresas / tablero de indicadores', 'Comercial'),
 'nodulo-conversa': ('Automatización de WhatsApp para empresas | Nódulo Conversa',
   'Bandeja unificada de WhatsApp, Instagram, Facebook y correo: cada conversación llega a la persona correcta y lo repetitivo se automatiza.',
   'service', 'Nódulo Conversa', 'automatización de WhatsApp para empresas', 'Comercial'),
 'flujos-y-procesos': ('Automatización de procesos empresariales | Nódulo',
   'Mapeamos cómo opera tu negocio y diseñamos flujos automáticos de punta a punta: agenda, seguimiento, reportes y más, cada paso con su responsable y su regla.',
   'service', 'Flujos y procesos', 'automatización de procesos empresariales', 'Comercial'),
 'soluciones-a-medida': ('Software a medida e integraciones para empresas | Nódulo',
   'Cuando ninguna herramienta se ajusta, diseñamos contigo software, módulos, integraciones y tableros hechos para la operación de tu negocio.',
   'service', 'Soluciones a medida', 'software a medida para empresas', 'Comercial'),
 'agentes-ia': ('Agentes de IA para empresas | Atención, ventas y citas',
   'Agentes de IA entrenados con la información de tu negocio: atienden, agendan, cotizan y hacen seguimiento 24/7, con supervisión humana y paso a un asesor.',
   'service', 'Agentes de IA', 'agentes de IA para empresas', 'Comercial · transaccional'),
 'oficina-virtual-3d': ('Oficina Virtual 3D con empleados de IA | Próximamente',
   'Vista previa de la Oficina Virtual 3D de Nódulo: un espacio donde verás a tus empleados de IA trabajar bajo supervisión humana. Lanzamiento en 2027.',
   'page', 'Oficina Virtual 3D', 'oficina virtual con agentes de IA', 'Informativa · lista de espera'),
 'academia': ('Academia Nódulo: cursos de IA para negocios | 2027',
   'Cursos, ebooks, videos y diplomados virtuales para usar la inteligencia artificial en tu negocio. Lanzamiento estimado: marzo de 2027.',
   'page', 'Academia', 'cursos de inteligencia artificial para negocios', 'Informativa · lista de espera'),
 'nosotros': ('Nosotros: el equipo detrás de Nódulo',
   'Conoce la misión, la visión y al equipo de Nódulo Ecosistema Digital, que lleva la IA a las pymes para que tu gente se enfoque en lo importante.',
   'about', 'Nosotros', 'Nódulo Ecosistema Digital (marca)', 'Navegacional · confianza'),
 'aplica': (None,None,'page','Aplica a tu negocio','IA y automatización por sector','Informativa · comercial'),
 'faq': (None,None,'faq','Preguntas frecuentes','preguntas sobre agentes de IA y automatización','Informativa'),
 'precios': (None,None,'page','Precios','precio páginas web / agentes de IA / CRM','Comercial · transaccional'),
 'aviso-legal': (None,None,'page','Aviso legal','—','Legal'),
 'cookies': (None,None,'page','Cookies y privacidad','—','Legal'),
 'datos': (None,None,'page','Tratamiento de datos','—','Legal'),
 'terminos': (None,None,'page','Términos y condiciones','—','Legal'),
 'login': (None,None,None,'Ingresar','—','Privada (noindex)'),
 'panel': (None,None,None,'Panel','—','Privada (noindex)'),
}
NOINDEX = {'login','panel'}
TEAM = [('Anuar Talaigua','CEO y fundador'),('Dianis Almanza','Ejecutiva comercial'),('Karina García','Líder de procesos digitales')]
SERVICE_TYPE = {'paginas-web':'Diseño de páginas web y landing pages','tienda-virtual':'Tienda virtual (comercio electrónico)','dashboards':'Dashboards e inteligencia de negocios','nodulo-conversa':'Automatización de WhatsApp y bandeja unificada de atención','flujos-y-procesos':'Automatización de procesos empresariales','soluciones-a-medida':'Desarrollo de software a medida e integraciones','agentes-ia':'Agentes de inteligencia artificial para empresas'}

def url(slug): return SITE + '/' if slug=='index' else f'{SITE}/{slug}.html'
def esc(x): return x.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')

def grab(s,pat):
    m=re.search(pat,s,re.S); return m.group(1) if m else None

def org_node():
    return {"@type":"Organization","@id":ORG_ID,"name":"Nódulo Ecosistema Digital","alternateName":"Nódulo","url":SITE+'/',
      "logo":LOGO,"image":OGIMG,"slogan":"Lo repetitivo, lo automatizamos. Lo extraordinario, lo hace tu gente.",
      "description":"Soluciones digitales y de inteligencia artificial para empresas: presencia digital, automatización de procesos y agentes de IA.",
      "email":EMAIL,"telephone":PHONE,
      "contactPoint":[{"@type":"ContactPoint","contactType":"ventas y atención","telephone":PHONE,"email":EMAIL,"availableLanguage":["es","en"],"areaServed":"CO"}],
      "areaServed":{"@type":"Country","name":"Colombia"},
      "founder":{"@type":"Person","name":"Anuar Talaigua","jobTitle":"CEO y fundador"},
      "knowsAbout":["Inteligencia artificial","Agentes de IA","Automatización de procesos","WhatsApp Business","Diseño web","Landing pages","Software a medida"]}

def graph(slug,title,desc,faq_entities):
    kind=P[slug][2]; u=url(slug)
    g=[org_node(),{"@type":"WebSite","@id":SITE+'/#web',"url":SITE+'/',"name":"Nódulo Ecosistema Digital","inLanguage":"es-CO","publisher":{"@id":ORG_ID}}]
    wp={"@type":"WebPage","@id":u+'#page',"url":u,"name":title,"description":desc,"inLanguage":"es-CO","isPartOf":{"@id":SITE+'/#web'},"about":{"@id":ORG_ID},"primaryImageOfPage":OGIMG}
    if kind=='about': wp['@type']='AboutPage'
    if kind=='faq' and faq_entities: wp['@type']=['WebPage','FAQPage'];wp['mainEntity']=faq_entities
    if slug!='index':
        wp['breadcrumb']={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Inicio","item":SITE+'/'},{"@type":"ListItem","position":2,"name":P[slug][3],"item":u}]}
    g.append(wp)
    if kind=='service':
        g.append({"@type":"Service","@id":u+'#service',"name":P[slug][3],"serviceType":SERVICE_TYPE[slug],"description":desc,"url":u,"provider":{"@id":ORG_ID},"areaServed":{"@type":"Country","name":"Colombia"},"inLanguage":"es-CO"})
    if kind=='about':
        for n,r in TEAM: g.append({"@type":"Person","name":n,"jobTitle":r,"worksFor":{"@id":ORG_ID}})
    return {"@context":"https://schema.org","@graph":g}

def head_block(slug,title,desc,faq_entities):
    noidx=slug in NOINDEX
    h=[f'<title>{esc(title)}</title>',f'<meta name="description" content="{esc(desc)}">',
       f'<meta name="robots" content="{"noindex, nofollow" if noidx else ROBOTS_IDX}">']
    if not noidx:
        h+= [f'<link rel="canonical" href="{url(slug)}">',
          '<meta property="og:type" content="website">','<meta property="og:locale" content="es_CO">','<meta property="og:site_name" content="Nódulo Ecosistema Digital">',
          f'<meta property="og:title" content="{esc(title)}">',f'<meta property="og:description" content="{esc(desc)}">',f'<meta property="og:url" content="{url(slug)}">',
          f'<meta property="og:image" content="{OGIMG}">','<meta property="og:image:width" content="1200">','<meta property="og:image:height" content="630">',
          '<meta property="og:image:alt" content="Nódulo Ecosistema Digital: lo repetitivo, lo automatizamos; lo extraordinario, lo hace tu gente">',
          '<meta name="twitter:card" content="summary_large_image">',f'<meta name="twitter:title" content="{esc(title)}">',f'<meta name="twitter:description" content="{esc(desc)}">',f'<meta name="twitter:image" content="{OGIMG}">']
    h+=['<meta name="theme-color" content="#081020">',
        '<link rel="icon" href="assets/img/favicon-32.png" sizes="32x32" type="image/png">','<link rel="icon" href="assets/img/isotipo-nodulo.webp" type="image/webp">',
        '<link rel="apple-touch-icon" href="assets/img/favicon-180.png">']
    if not noidx and P[slug][2]:
        h.append('<script type="application/ld+json">'+json.dumps(graph(slug,title,desc,faq_entities),ensure_ascii=False,separators=(',',':'))+'</script>')
    return '\n'.join(h)

def fix_images(s,root):
    first=[True]
    def rep(m):
        tag=m.group(0)
        src=re.search(r'src="([^"]+)"',tag)
        if not src or 'assets/img/fotos/' not in src.group(1): return tag
        try: w,hh=Image.open(os.path.join(root,src.group(1))).size
        except Exception: return tag
        if 'width=' not in tag: tag=tag.replace('<img','<img width="%d" height="%d"'%(w,hh),1)
        if first[0]:
            first[0]=False
            if 'fetchpriority' not in tag and 'loading="lazy"' not in tag: tag=tag.replace('<img','<img fetchpriority="high"',1)
        else:
            if 'loading=' not in tag: tag=tag.replace('<img','<img loading="lazy"',1)
        if 'decoding=' not in tag: tag=tag.replace('<img','<img decoding="async"',1)
        return tag
    return re.sub(r'<img\b[^>]*>',rep,s)

def apply(root):
    done={}
    css=root+'assets/nodulo.css'
    c=open(css).read()
    if 'nod-img-ratio' not in c:
        open(css,'a').write('\n/* nod-img-ratio: width/height solo reservan espacio; la proporción real manda */\n:where(img[width][height]){height:auto}\n')

    for f in sorted(glob.glob(root+'*.html')):
        slug=os.path.basename(f)[:-5]
        if slug not in P: continue
        s=open(f).read()
        title0=grab(s,r'<title>(.*?)</title>'); desc0=grab(s,r'<meta name="description" content="(.*?)"')
        title,desc=P[slug][0] or title0, P[slug][1] or desc0
        title=title.replace('&amp;','&');desc=desc.replace('&amp;','&').replace('&quot;','"')
        faq=None
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
            try:
                d=json.loads(m.group(1))
                for n in d.get('@graph',[]):
                    t=n.get('@type'); 
                    if (isinstance(t,list) and 'FAQPage' in t) or t=='FAQPage': faq=n.get('mainEntity')
            except Exception: pass
        # limpiar
        s=re.sub(r'<script type="application/ld\+json">.*?</script>\s*','',s,flags=re.S)
        s=re.sub(r'<title>.*?</title>\s*','',s,flags=re.S)
        s=re.sub(r'<meta name="(?:description|robots|theme-color)"[^>]*>\s*','',s)
        s=re.sub(r'<meta (?:property|name)="(?:og|twitter):[^>]*>\s*','',s)
        s=re.sub(r'<link rel="(?:canonical|alternate|icon|apple-touch-icon)"[^>]*>\s*','',s)
        s=re.sub(r'<html lang="[^"]*"','<html lang="es-CO"',s,1)
        blk=head_block(slug,title,desc,faq)
        s=re.sub(r'(<meta charset="utf-8">)',r'\1\n'+blk.replace('\\','\\\\'),s,1) if '<meta charset="utf-8">' in s else s.replace('<head>','<head>\n'+blk,1)
        if '<main' not in s and '</header>' in s and '<footer' in s:
            s=s.replace('</header>','</header>\n<main id="main">',1); k=s.find('<footer'); s=s[:k]+'</main>\n'+s[k:]
        s=fix_images(s,root)
        open(f,'w').write(s); done[slug]=(title,desc)
    # sitemap
    urls=[s for s in P if s not in NOINDEX and os.path.exists(root+s+'.html')]
    order=['index','agentes-ia','nodulo-conversa','flujos-y-procesos','paginas-web','soluciones-a-medida','aplica','precios','faq','nosotros','oficina-virtual-3d','academia','aviso-legal','terminos','datos','cookies']
    urls=[u for u in order if u in urls]+[u for u in urls if u not in order]
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{url(u)}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls)+'</urlset>\n'
    open(root+'sitemap.xml','w').write(sm)
    open(root+'robots.txt','w').write(f'User-agent: *\nAllow: /\n\n# login.html y panel.html llevan noindex en la propia página (no se bloquean aquí para que Google pueda leer esa directiva).\n\nSitemap: {SITE}/sitemap.xml\n')
    open(root+'llms.txt','w').write(f"""# Nódulo Ecosistema Digital
> Soluciones digitales y de inteligencia artificial para empresas en Colombia: presencia digital, automatización de procesos y agentes de IA. Lema: «Lo repetitivo, lo automatizamos. Lo extraordinario, lo hace tu gente.»

Sitio oficial: {SITE}/ · Contacto: {EMAIL} · WhatsApp {PHONE}

## Servicios
- [Agentes de IA]({url('agentes-ia')}): agentes que atienden, agendan, cotizan y hacen seguimiento 24/7 con supervisión humana.
- [Nódulo Conversa]({url('nodulo-conversa')}): bandeja unificada de WhatsApp, Instagram, Facebook y correo.
- [Flujos y procesos]({url('flujos-y-procesos')}): automatización de procesos de punta a punta.
- [Páginas webs para emprendedores y empresas]({url('paginas-web')}), [Soluciones a medida]({url('soluciones-a-medida')}).

## Información
- [Precios]({url('precios')}) · [Preguntas frecuentes]({url('faq')}) · [Nosotros]({url('nosotros')}) · [Aplica a tu negocio]({url('aplica')})
- Próximamente (2027): [Oficina Virtual 3D]({url('oficina-virtual-3d')}) y [Academia]({url('academia')}).
""")
    return done,urls

def make404(root):
    s=open(root+'paginas-web.html').read()
    a=s.find('<main');b=s.find('</main>')+7
    if a<0 or b<7: return False
    main='''<main id="top"><section class="sec" style="min-height:70vh;display:flex;align-items:center"><div class="wrap" style="text-align:center;max-width:720px">
<span class="eyebrow">Error 404</span><h1 style="font-size:clamp(2rem,5vw,3.4rem);margin:14px 0">Esta página no existe, pero tu negocio sí puede avanzar.</h1>
<p class="muted" style="margin-bottom:26px">Puede que el enlace haya cambiado. Vuelve al inicio o explora lo que hacemos.</p>
<div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap"><a class="btn btn-primary" href="index.html">Ir al inicio</a><a class="btn btn-ghost" href="agentes-ia.html">Conocer los agentes de IA</a><a class="btn btn-ghost" href="precios.html">Ver precios</a></div>
</div></section></main>'''
    s=s[:a]+main+s[b:]
    s=re.sub(r'<title>.*?</title>','<title>Página no encontrada | Nódulo</title>',s,1,flags=re.S)
    s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="La página que buscas no existe. Vuelve al inicio de Nódulo.">',s,1)
    s=re.sub(r'<meta name="robots" content="[^"]*">','<meta name="robots" content="noindex, follow">',s,1)
    s=re.sub(r'<link rel="canonical"[^>]*>\s*','',s)
    s=re.sub(r'<meta (?:property|name)="(?:og|twitter):[^>]*>\s*','',s)
    s=re.sub(r'<script type="application/ld\+json">.*?</script>\s*','',s,flags=re.S)
    s=re.sub(r'(href|src)="(?!https?:|#|/|mailto:|tel:|data:|javascript:)([^"]+)"',r'\1="/\2"',s)
    open(root+'404.html','w').write(s);return True
