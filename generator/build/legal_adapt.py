import os as _os
R=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import re
Z=R+'/v28-raw/'; O=R+'/v28/'
EMAIL='noduloecosistemadigital@gmail.com'; TEL='+57 301 128 8232'; WA='https://wa.me/573011288232'
TIT='Anuar Ferney Talaigua Almanza'; NIT='1.140.884.127-9'; DIR='Carrera 22 # 1E-127, Barranquilla'
FECHA='18 de noviembre de 2026'
mail=f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
tel=f'<a href="{WA}" target="_blank" rel="noopener">{TEL}</a>'
DRAFT_NEW=('<div class="draft" role="note" style="border-color:rgba(34,211,238,.35);background:rgba(34,211,238,.06)">'
 '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6l8-3z"/></svg>'
 f'<span>Nódulo Ecosistema Digital opera actualmente bajo la titularidad de la persona natural {TIT}, mientras se constituye la sociedad. Cuando esta se constituya, se actualizará este documento y se informará en el Sitio.</span></div>')
COPY=(f'<p><b>© 2026 Nódulo Ecosistema Digital · {TIT}. Todos los derechos reservados.</b> Nódulo se reserva de forma expresa los derechos de autor (copyright) y todos los derechos de propiedad intelectual e industrial sobre el Sitio y sus Contenidos, sin que la publicación en internet implique renuncia, cesión ni licencia de ninguno de ellos.</p>')
def common(s):
    s=re.sub(r'<div class="draft" role="note">.*?</div>',DRAFT_NEW,s,count=1,flags=re.S)
    R=[('<mark class="ph">[RAZÓN SOCIAL S.A.S.]</mark>, sociedad colombiana que actúa bajo el nombre comercial',f'{TIT}, persona natural identificada con NIT {NIT}, que actúa bajo el nombre comercial'),
       ('<mark class="ph">[RAZÓN SOCIAL S.A.S.]</mark> (Nódulo Ecosistema Digital)',f'{TIT} (Nódulo Ecosistema Digital)'),
       ('<mark class="ph">[RAZÓN SOCIAL S.A.S.]</mark>',TIT),
       ('<span>NIT</span><b><mark class="ph">[NIT]</mark></b>',f'<span>NIT</span><b>{NIT}</b>'),
       ('<span>Domicilio</span><b><mark class="ph">[DIRECCIÓN]</mark>, <mark class="ph">[CIUDAD]</mark>, Colombia</b>','<span>Domicilio</span><b>Barranquilla, Colombia</b></div><div><span>Dirección de correspondencia</span><b>'+DIR+'</b>'),
       ('<mark class="ph">[DIRECCIÓN]</mark>, <mark class="ph">[CIUDAD]</mark>',DIR),
       ('<mark class="ph">[correo de datos personales]</mark>',mail),('<mark class="ph">[correo de seguridad]</mark>',mail),
       ('<mark class="ph">[teléfono / WhatsApp]</mark>',tel),
       ('Esta política rige desde el <mark class="ph">[FECHA DE PUBLICACIÓN]</mark>. Cualquier cambio','Cualquier cambio'),
       ('<span>Vigente desde: <mark class="ph">[FECHA DE PUBLICACIÓN]</mark></span>',''),
       ('El sitio web <mark class="ph">[dominio]</mark> (el "Sitio")','Este sitio web (el "Sitio")'),
       ('<mark class="ph">[dominio]</mark>/datos','este Sitio, sección Tratamiento de datos'),
       ('<mark class="ph">[dominio]</mark>','el sitio web oficial de Nódulo'),
       ('<mark class="ph">[nombre del área o persona responsable de datos]</mark>',f'{TIT}, titular y responsable del tratamiento ({EMAIL})'),
       ('<span>Titular</span><b>',"<span>Titular</span><b>"),
    ]
    for a,b in R: s=s.replace(a,b)
    s=s.replace('Vigencia y cambios','Cambios a esta política')
    return s
def write(f,s):
    left=re.findall(r'<mark class="ph">[^<]*</mark>',s)
    if left: print(f,'PENDIENTES:',left)
    open(O+f,'w').write(s)

# --- Términos
s=common(open(Z+'legal-terminos-v0.28.html').read())
old_pi=s[s.index('<h2 id="s8-h">'):]; old_pi=old_pi[:old_pi.index('</section>')]
new_pi=('<h2 id="s8-h"><em>08</em>Propiedad intelectual y derechos de autor</h2>'
 f'<p>Nódulo Ecosistema Digital y su titular, {TIT}, se reservan todos los derechos de autor (copyright) y de propiedad intelectual e industrial sobre el Sitio y sus Contenidos: marcas, nombre comercial, logotipos, isotipo, lema, diseños, textos, fotografías e imágenes, animaciones, ilustraciones, modelos 3D, demostraciones, código fuente y objeto, bases de datos, estructura y disposición del Sitio y el Manual de Marca.</p>'
 '<p>El uso del Sitio no otorga al Usuario ninguna licencia ni cesión sobre estos elementos, salvo la de visualizarlos para fines personales e informativos. Sin autorización previa y escrita de Nódulo está prohibido copiarlos, reproducirlos, distribuirlos, transformarlos, comunicarlos públicamente, comercializarlos o usarlos para entrenar o alimentar sistemas de inteligencia artificial, total o parcialmente.</p>'
 '<p>Los derechos sobre los entregables desarrollados para un Cliente se rigen por lo pactado en la propuesta o contrato respectivo. Más detalle en el <a href="aviso-legal.html">Aviso legal</a>.</p>'+COPY)
s=s.replace(old_pi,new_pi).replace('08 Propiedad intelectual','08 Propiedad intelectual y derechos de autor')
s=s.replace('>Propiedad intelectual</a>','>Propiedad intelectual y derechos de autor</a>',1)
# titular transitorio
s=s.replace('<h2 id="s2-h">',f'<p>Nódulo Ecosistema Digital es el nombre comercial bajo el cual el titular presta sus servicios mientras se constituye la sociedad que lo operará. Cuando esa sociedad se constituya, los derechos, obligaciones, signos distintivos y contenidos del Sitio podrán ser transferidos a ella, lo cual se informará en esta página.</p></section><section id="s2x" hidden></section><section id="s2"><h2 id="s2-h">',1) if False else s
write('legal-terminos-v0.28.html',s)

# --- Aviso legal
s=common(open(Z+'legal-aviso-legal-v0.28.html').read())
s=re.sub(r'<p>Matrícula mercantil:.*?</p>',f'<p>Nódulo Ecosistema Digital es el nombre comercial bajo el cual {TIT} presta sus servicios mientras se constituye la sociedad que lo operará. Cuando esa sociedad se constituya, la titularidad de los signos distintivos y de los contenidos del Sitio podrá ser transferida a ella, lo cual se informará en esta página.</p>',s,flags=re.S)
s=re.sub(r'<p>Estado del registro:.*?</p>',f'<p>El titular se reserva todos los derechos sobre estos signos, estén o no registrados, incluido el derecho de solicitar su registro ante la Superintendencia de Industria y Comercio y de ejercer las acciones que correspondan frente a su uso no autorizado.</p>',s,flags=re.S)
i=s.index('<h2 id="s4-h">'); j=s.index('</section>',i)
s=s[:j]+COPY+s[j:]
s=s.replace('Su titularidad corresponde a '+TIT+' o a sus licenciantes.','Su titularidad corresponde a '+TIT+' (Nódulo Ecosistema Digital) o a sus licenciantes, quien se reserva todos los derechos de autor (copyright) sobre ellas.')
write('legal-aviso-legal-v0.28.html',s)

for f in ['legal-tratamiento-datos-v0.28.html','legal-cookies-privacidad-v0.28.html']:
    write(f,common(open(Z+f).read()))
for f in ['recursos-preguntas-frecuentes-v0.28.html','recursos-aplica-tu-negocio-v0.28.html','dashboard-login-v0.28.html']:
    write(f,open(Z+f).read())
print('ok')
