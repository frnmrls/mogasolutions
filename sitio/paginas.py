# Plantillas de cada página. Lo carga generar.py, que define SERVICIOS, ZONAS, escribe()...
BUSCA = 'Web completa de MOGA Solutions, estudio de Seseña que hace páginas web, tiendas, aplicaciones, software, automatizaciones y ciberseguridad. Portada naranja con titulares enormes y un móvil que hace una compra de ejemplo. Se navega por servicios, zonas, guías, precios y contacto.'

GENERALES = {
    'Antes de empezar': [
        ('¿Con quién voy a hablar?', 'Con la misma persona de principio a fin: quien estudia tu caso prepara el presupuesto y responde del trabajo. Si en algún proyecto hace falta otro especialista, te lo decimos antes y sigues teniendo una sola persona de contacto.'),
        ('¿La primera reunión se paga?', 'No. Sirve para saber si podemos ayudarte y si encajamos. Puede ser en tu negocio, por teléfono o por videollamada.'),
        ('No sé qué necesito. ¿Os puedo escribir igual?', 'Sí, es lo más habitual. Cuéntanos qué te está dando problemas y nosotros le ponemos nombre.'),
        ('¿Trabajáis con autónomos y negocios pequeños?', 'Sí. Hay proyectos de una página y proyectos de meses. Lo importante es que te compense.'),
        ('¿Trabajáis fuera de Seseña?', 'En persona nos movemos por La Sagra, Aranjuez, Toledo y el sur de Madrid. A distancia trabajamos con toda España.'),
    ],
    'Precio y pagos': [
        ('¿Cómo ponéis el precio?', 'Calculamos las horas de cada parte y te damos un precio cerrado y por escrito. Si algo no se puede cerrar todavía, lo separamos en una fase aparte en vez de inflar el total.'),
        ('¿Cómo se paga?', 'La mitad al empezar y la mitad al entregar. Los proyectos largos se dividen por fases, y cada una se paga cuando la has visto funcionar.'),
        ('¿Puede subir el precio a mitad de proyecto?', 'Solo si cambia lo que pides. En ese caso te decimos cuánto cuesta el cambio y decides antes de que lo hagamos.'),
        ('¿Los precios llevan IVA?', 'En los presupuestos va siempre desglosado, para que veas las dos cifras.'),
        ('¿Qué gastos quedan después?', 'Dominio y alojamiento, y según el caso correo, licencias o consumo de algún servicio. Te damos la lista con importes antes de empezar. El mantenimiento es opcional.'),
    ],
    'Plazos y cambios': [
        ('¿Cuándo empezáis?', 'Depende de lo que tengamos en marcha. Te damos una fecha real de inicio con el presupuesto.'),
        ('¿Qué necesitáis de mí?', 'Una persona que decida, los textos y fotos que tengas, los accesos y un rato cada semana para ver avances. Los plazos empiezan a contar cuando tenemos lo imprescindible.'),
        ('¿Y si no me gusta el diseño?', 'Lo ves pronto, cuando cambiarlo es barato. Cada presupuesto indica las rondas de cambios incluidas. Si la dirección no era buena, se replantea en la primera.'),
        ('¿Puedo ver cómo va el trabajo?', 'Sí. Tienes un enlace privado con la última versión y puedes abrirlo cuando quieras.'),
    ],
    'Propiedad, datos y después': [
        ('¿De quién es lo que hacéis?', 'Tuyo, cuando está pagado: diseño, código, textos y accesos. Los dominios y las cuentas se crean a tu nombre desde el principio.'),
        ('¿Me ata a vosotros?', 'No. Usamos tecnología común y dejamos documentación para que otro profesional pueda continuar.'),
        ('¿Qué pasa si algo falla después de entregar?', 'Los errores nuestros se corrigen sin coste durante el periodo de garantía que figura en el presupuesto. Los cambios nuevos se presupuestan aparte.'),
        ('¿Cómo tratáis los datos de mi empresa?', 'Accesos con doble factor, permisos mínimos y borrado al terminar. Si vamos a tratar datos personales por tu cuenta, firmamos el contrato que exige la normativa. Y si lo prefieres, un acuerdo de confidencialidad antes de hablar.'),
        ('¿Usáis inteligencia artificial?', 'Sí, como una herramienta más, y la revisión y la responsabilidad son nuestras. No metemos datos de tu empresa en ningún servicio sin acordarlo contigo.'),
    ],
}

COMPROMISOS = [
    ('Precio cerrado y por escrito', 'Con lo que entra, lo que no entra y los gastos que quedan después.'),
    ('Todo a tu nombre', 'Dominio, cuentas, diseño y código. Si un día te vas, te lo llevas.'),
    ('Ves el trabajo mientras se hace', 'Un enlace privado con la última versión, desde la primera semana.'),
    ('Seguridad desde el principio', 'Doble factor, copias, permisos mínimos y revisión antes de publicar. En todos los proyectos, también en los pequeños.'),
    ('Te decimos que no', 'Si algo no te compensa, lo oirás antes de pagar. Cada servicio tiene su apartado de cuándo no contratarlo.'),
    ('Una sola persona de contacto', 'Quien te atiende conoce el proyecto por dentro.'),
]


def dl(lista): return '<dl class="detalle">' + ''.join(f'<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in lista) + '</dl>'


# ---------- Inicio ----------
PROBLEMAS = [
    ('La web no trae ni una llamada', 'seo'), ('Vendemos por mensajes y se nos pierden pedidos', 'tiendas-online'), ('No salimos en el mapa cuando nos buscan', 'google-maps'),
    ('Copiamos los mismos datos en tres sitios', 'automatizaciones'), ('Los presupuestos se quedan sin llamar', 'crm-erp'), ('Nuestro Excel solo lo entiende una persona', 'software-a-medida'),
    ('Suena el teléfono y nadie puede cogerlo', 'centralitas-voz'), ('Los partes de trabajo llegan tarde y mal', 'aplicaciones-moviles'), ('Nos han entrado en la web o en el correo', 'ciberseguridad'),
    ('WordPress va lento y nadie se atreve a tocarlo', 'wordpress'), ('No sabemos quién tiene las claves del dominio', 'dominios-correo-hosting'), ('Cada vez que falla algo, llamamos a un cuñado', 'servicio-tecnico'),
]


PARADAS = [
    ('La web de {n}', 'Se entiende en cinco segundos, carga rápido y lleva a reservar, comprar o llamar.', ['paginas-web', 'tiendas-online', 'wordpress']),
    ('Cabe en la mano', 'Casi todo el mundo llega desde el móvil. Diseñamos primero esa pantalla y, si hace falta, una aplicación propia.', ['aplicaciones-moviles', 'saas']),
    ('Aparece cuando la buscan', 'Google, el mapa y las reseñas, trabajados para la gente que está cerca y quiere comprar.', ['seo', 'google-maps']),
    ('Cada venta avanza sola', 'Entra un pedido y lo demás ocurre sin copiar datos de un sitio a otro.', ['automatizaciones', 'transformacion-digital']),
    ('Contesta aunque estés liado', 'Un asistente resuelve lo de siempre por WhatsApp o por teléfono. Si se complica, te lo pasa.', ['inteligencia-artificial', 'centralitas-voz']),
    ('Y tú lo ves en una pantalla', 'Un programa hecho a la forma de trabajar de tu equipo, en lugar de seis hojas de cálculo.', ['software-a-medida', 'crm-erp']),
    ('Conectado y protegido', 'Lo revisa un ingeniero de seguridad con años en banca. Puedes empezar por una sola pieza.', ['ciberseguridad', 'servicio-tecnico', 'mantenimiento-web']),
]


def inicio(p):
    n0 = 'cafeteria'
    d0 = NEGOCIOS[n0]
    tablero = re.sub(r'·(\w+)·', lambda m: esc(d0[m[1]]), MOCKS['_tablero'])
    chips = ''.join(f'<label><input type="radio" name="negocio-demo" value="{k}"{" checked" if k == n0 else ""}><span>{esc(d["chip"])}</span></label>' for k, d in NEGOCIOS.items())
    enl = lambda s: f'<a href="{p.a("servicios/" + s + "/")}">{esc(SERVICIOS[s]["nombre"])}</a>'
    pide = f'<a class="boton pide" href="{p.a("contacto/")}">Quiero algo así</a>'
    par = ''.join(f'<div class="parada"><h2>{esc(t).replace("{n}", "<span data-t=nombre>" + esc(d0["nombre"]) + "</span>")}</h2><p>{esc(x)}</p><div class="ls">{"".join(map(enl, l))}</div>{pide if l[0] == "ciberseguridad" else ""}</div>' for t, x, l in PARADAS)
    cols = ''.join(f'<div><h3>{esc(n)}</h3>' + ''.join(enl(s['slug']) for s in DE[f]) + '</div>' for f, n, _ in FAMILIAS)
    prob = ''.join(f'<li><a href="{p.a("servicios/" + s + "/")}"><b>{esc(t)}</b><span>{esc(SERVICIOS[s]["nombre"])}</span></a></li>' for t, s in PROBLEMAS)
    fotos = ''.join(f'<i class="i-{x}{" on" if not k else ""}"></i>' for k, x in enumerate(('tb', 'cc', 'wb', 'ra', 'tc', 'wc', 'cb', 'rc')))
    ruta = ''.join(f'<button type="button"><span>{x}</span></button>' for x in ('Web', 'Móvil', 'Google', 'Pedidos', 'Asistente', 'Panel', 'Seguridad'))
    datos = json.dumps(NEGOCIOS, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f"""<section class="viaje" data-n="{n0}"><div class="escena">{tablero}
<div class="ini"><h1>La web de tu negocio y todo lo que hay detrás</h1><p>MOGA es un estudio de diseño web y software en Seseña. Elige un negocio, ponle nombre y mira cómo lo montamos.</p>
<form class="elige" data-img="{p.r('img/')}"><fieldset aria-label="Tipo de negocio">{chips}</fieldset><label class="pon" for="nombre-negocio"><span>que se llama</span><input id="nombre-negocio" maxlength="22" autocomplete="off" placeholder="{esc(d0['nombre'])}"></label><button class="boton" type="submit">Montarlo</button></form></div>
<div class="paradas">{par}</div><nav class="ruta" aria-label="Recorrido">{ruta}</nav></div></section>
<script type="application/json" id="negocios">{datos}</script>
<section class="tit-t"><h2>Webs reales, para abrir y tocar</h2><p>Lo de arriba era un ejemplo. Estas tres existen y puedes entrar en ellas.</p></section>
<div class="pila">{''.join(cartel(p, k) for k in TRABAJOS)}</div>
<section class="todo"><h2>Todo lo que hacemos</h2><div>{cols}</div></section>
<section class="pasa"><div class="fotos" aria-hidden="true">{fotos}</div><div><h2>¿Qué te está pasando?</h2><ul>{prob}</ul></div></section>
<section class="cuidado naranja"><h2>Hecho con el cuidado que exige un banco</h2><div><p>La seguridad en la nube es nuestro oficio, y lo hemos aprendido en el sector bancario, donde un permiso de más o una copia sin probar se pagan caros. Hacemos webs y programas para negocios con esa misma manera de trabajar.</p><p>Nos cuentas qué necesitas, te decimos qué haríamos y cuánto cuesta. Si algo no te hace falta, también te lo decimos.</p><div class="acc"><a class="boton" href="{p.a('quienes-somos/')}">Quiénes somos</a></div></div></section>
<section class="metodo vino"><h2>Cómo trabajamos</h2><ol><li><h3>Escuchar</h3><p>Nos cuentas qué pasa, sin tecnicismos. Mejor en tu negocio que en una sala de reuniones.</p></li><li><h3>Proponer</h3><p>Qué se hace, cuándo se entrega y cuánto cuesta. Por escrito y con las dudas resueltas.</p></li><li><h3>Construir</h3><p>Ves cada avance en un enlace privado y opinas cuando cambiar todavía es fácil.</p></li><li><h3>Cuidar</h3><p>Publicamos, te enseñamos a usarlo y seguimos pendientes si quieres que lo estemos.</p></li></ol></section>
<section class="blush"><h2>De Seseña a donde haga falta</h2><p style="margin-top:22px;font-size:21px;max-width:40em">Nos vemos en tu negocio en estos municipios y alrededores. Con el resto de España trabajamos a distancia.</p>{vias(p)}</section>
<section class="dos blanco"><div class="pega"><h2>Antes de escribirnos</h2><p><a class="enlace" href="{p.a('preguntas/')}">Todas las preguntas</a></p><p class="nota-ej">Recovain, Taxi Seseña y Relevy son webs reales. La cafetería, la tienda, la reforma, el taller y sus datos son ejemplos inventados.</p></div><div>{faqs(PORTADA_FAQ)}</div></section>
{final(p, 'Cuéntanoslo.', 'Con dos líneas basta: a qué te dedicas y qué te gustaría que funcionara mejor.', foto='cafeteria-c')}"""


PORTADA_FAQ = [GENERALES['Antes de empezar'][0], GENERALES['Antes de empezar'][2], GENERALES['Precio y pagos'][0], GENERALES['Precio y pagos'][1], GENERALES['Propiedad, datos y después'][0], GENERALES['Propiedad, datos y después'][1], GENERALES['Antes de empezar'][4]]
escribe('', 'Diseño web, software y ciberseguridad en Seseña | MOGA', 'Páginas web, tiendas online, aplicaciones y ciberseguridad para negocios de Seseña, La Sagra y el sur de Madrid. Trato directo y precio por escrito.', inicio, [ld_faq(PORTADA_FAQ)], clara=True, prioridad=1)


# ---------- Servicios ----------
MUESTRA = {'webs': 'tienda', 'google': 'maps', 'software': 'app', 'automatizar': 'flujo', 'seguridad': 'informe'}


def indice_servicios(p):
    m, _ = migas(p, [('Inicio', ''), ('Servicios', 'servicios/')])
    s = f'<section class="p-hero naranja">{m}<h1>Todo lo que podemos hacer por tu negocio</h1><p class="lead">Dieciocho servicios en cinco grupos. Cada uno tiene su página con lo que incluye, los plazos, lo que mueve el precio y cuándo no te conviene. Si no sabes cuál es el tuyo, <a href="{p.a("contacto/")}">cuéntanos qué te pasa</a>.</p></section>'
    for f, n, c in FAMILIAS:
        li = ''.join(f'<li><a href="{p.a("servicios/" + x["slug"] + "/")}"><b>{esc(x["nombre"])}</b><span>{esc(x["corto"])}</span></a></li>' for x in DE[f])
        s += f'<section id="{f}" class="{"blanco" if c == "naranja" else c}"><div><h2>{esc(n)}</h2><ul class="lista">{li}</ul></div>{mock(MUESTRA[f], True)}</section>'
    s += '<p class="nota-ej nota-i oscuro">Los negocios y los datos de las pantallas son ejemplos inventados.</p>'
    return s + final(p, '¿No está lo que buscas?', 'Pregunta igualmente. Si es digital, lo normal es que sepamos hacerlo, y si no, te diremos quién puede.')


escribe('servicios/', 'Servicios de diseño web, software y seguridad', 'Páginas web, tiendas, WordPress, SEO, aplicaciones, software a medida, automatización, inteligencia artificial, ciberseguridad y soporte.', lambda p: f'<div class="indice">{indice_servicios(p)}</div>',
        [migas(Pag('servicios/'), [('Inicio', ''), ('Servicios', 'servicios/')])[1], {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': s['nombre'], 'url': f'{BASE}/servicios/{s["slug"]}/'} for i, s in enumerate(SERVICIOS.values())]}], prioridad=.9)

# Color del lateral en la cabecera de cada servicio
PANEL = {'paginas-web': '#2c4f48', 'tiendas-online': '#1f3f94', 'wordpress': '#d99a22', 'mantenimiento-web': '#c04114', 'diseno-de-marca': '#d99a22', 'dominios-correo-hosting': '#164391', 'automatizaciones': '#164391', 'inteligencia-artificial': '#0f4a3b', 'centralitas-voz': '#c04114', 'transformacion-digital': '#0f4a3b'}
VIVOS = {'wordpress', 'ia'}
AVISO = {'wordpress': 'Pruébalo: cambia el titular o el color. El negocio es inventado.', 'ia': 'Pruébalo: pulsa una pregunta. Es una demostración con respuestas preparadas.'}

for s in SERVICIOS.values():
    d, slug, ruta = s['d'], s['slug'], f'servicios/{s["slug"]}/'
    c = COLOR[s['fam']]
    fq = d['Q']
    precio = C.PRECIOS.get(slug)

    def servicio(p, s=s, d=d, slug=slug, c=c, fq=fq, precio=precio, ruta=ruta):
        m, _ = migas(p, [('Inicio', ''), ('Servicios', 'servicios/'), (s['nombre'], ruta)])
        hv, *tipos = [uno(d, 'V')], *d['v']
        k = len(d['P'])
        guia = next((g for g in GUIAS.values() if g['serv'] == slug), None)
        lig = f'<p><a class="enlace" href="{p.a("guias/" + guia["slug"] + "/")}">{esc(uno(guia["d"], "T"))}</a></p>' if guia else ''
        aviso = AVISO.get(s['mock'], 'Los datos de la pantalla son un ejemplo inventado.')
        return f'''<section class="s-hero {c}{' lateral' if slug in PANEL else ''}"{f' style="--pan:{PANEL[slug]}"' if slug in PANEL else ''}><div>{m}<h1>{esc(uno(d, 'H'))}</h1><p class="lead">{esc(uno(d, 'L'))}</p>{f'<p class="desde">{esc(precio)}</p>' if precio else ''}<div class="acc"><a class="boton" href="{p.a('contacto/', slug)}">Pedir presupuesto</a><a class="enlace" href="#incluye">Qué incluye</a></div></div>
<div>{mock(s['mock'], True, s['mock'] in VIVOS)}<p class="nota-ej" style="margin-top:14px">{aviso}</p></div></section>
<section class="dos blanco" id="incluye"><h2>Qué incluye</h2>{dl(d['I'])}</section>
<section class="tipos vino"><h2>{esc(hv[0])}</h2><ul>{''.join(f'<li><h3>{esc(a)}</h3><p>{esc(b)}</p><em>{esc(z)}</em></li>' for a, b, z in tipos)}</ul><p class="nota-ej" style="margin-top:20px">Los plazos son orientativos. El tuyo va por escrito en el presupuesto.</p></section>
{cartel(p, CASO[slug]) if slug in CASO else ''}
<section class="{'rosa' if c == 'blush' else 'blush'}"><h2>Cómo lo hacemos</h2><ol class="pasos" style="--k:{k}">{''.join(f'<li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for a, b in d['P'])}</ol></section>
<section class="mitades"><div class="granate"><h2>Qué hace que cueste más o menos</h2><ul>{''.join(f'<li>{esc(x[0])}</li>' for x in d['E'])}</ul><p>Te damos un precio cerrado y por escrito después de la primera conversación.</p>{lig}</div><div class="naranja"><h2>Cuándo no te lo recomendamos</h2><ul>{''.join(f'<li>{esc(x[0])}</li>' for x in d['N'])}</ul></div></section>
<section class="dos blanco"><h2>Preguntas sobre {esc(s['nombre'][0].lower() + s['nombre'][1:] if not s['nombre'].startswith(('CRM', 'SaaS', 'WordPress', 'Google')) else s['nombre'])}</h2><div>{faqs(fq)}</div></section>
<section class="sigue blush"><h2>Suele ir con</h2><ul>{''.join(f'<li><a href="{p.a("servicios/" + r.strip() + "/")}"><b>{esc(SERVICIOS[r.strip()]["nombre"])}</b><span>{esc(SERVICIOS[r.strip()]["corto"])}</span></a></li>' for r in uno(d, 'R').split(','))}</ul></section>
{final(p, '¿Lo vemos con tu caso?', 'Cuéntanos a qué te dedicas y qué necesitas. Te respondemos con preguntas concretas o con un presupuesto, no con un catálogo.', slug, CIERRE[s['fam']])}'''

    oferta = {'@type': 'Service', '@id': f'{BASE}/{ruta}#servicio', 'name': s['nombre'], 'serviceType': s['nombre'], 'description': uno(d, 'L'), 'url': f'{BASE}/{ruta}', 'provider': {'@id': ID('negocio')}, 'areaServed': AREAS,
              'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': uno(d, 'V'), 'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': a, 'description': b}} for a, b, _ in d['v']]}}
    escribe(ruta, uno(d, 'T'), uno(d, 'D'), servicio, [migas(Pag(ruta), [('Inicio', ''), ('Servicios', 'servicios/'), (s['nombre'], ruta)])[1], oferta, ld_faq(fq)], clara=c in ('granate', 'oscuro'), prioridad=.8)


# ---------- Trabajos ----------
def trabajos(p):
    m, _ = migas(p, [('Inicio', ''), ('Trabajos', 'trabajos/')])
    return f'''<section class="p-hero blanco t-hero">{m}<h1>Webs reales, para abrir y tocar</h1><p class="lead">Una tienda, la web de un negocio de Seseña y una plataforma con pagos. Te enseñamos cada una por dentro y con su enlace, para que la juzgues tú.</p></section>
<div class="pila">{''.join(cartel(p, k) for k in TRABAJOS)}</div>
{final(p, '¿La siguiente es la tuya?', 'Cuéntanos a qué te dedicas y qué te gustaría que hiciera tu web.', foto='reformas-b')}'''


escribe('trabajos/', 'Trabajos: webs, tiendas y plataformas reales', 'Recovain, Taxi Seseña y Relevy: una tienda online, la web de un negocio local y una plataforma con pagos, vistas por dentro y con capturas reales.', trabajos,
        [migas(Pag('trabajos/'), [('Inicio', ''), ('Trabajos', 'trabajos/')])[1], {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t['nombre'], 'url': f'{BASE}/trabajos/{k}/'} for i, (k, t) in enumerate(TRABAJOS.items())]}], prioridad=.9)

for k, t in TRABAJOS.items():
    ruta = f'trabajos/{k}/'

    def trabajo(p, k=k, t=t, ruta=ruta):
        m, _ = migas(p, [('Inicio', ''), ('Trabajos', 'trabajos/'), (t['nombre'], ruta)])
        pz = ''.join(f'<figure class="pz-t"><figcaption><h2>{esc(h)}</h2><p>{esc(x)}</p></figcaption><span class="nav-t"><img src="{p.r(f"img/trabajos/{f}.webp")}" width="{w}" height="{a}" alt="{esc(alt)}" loading="lazy" decoding="async"></span></figure>' for f, w, a, h, x, alt in t['piezas'])
        otros = ''.join(f'<li><a href="{p.a(f"trabajos/{o}/")}"><b>{esc(y["nombre"])}</b><span>{esc(y["corta"])}</span></a></li>' for o, y in TRABAJOS.items() if o != k)
        sv = ', '.join(f'<a href="{p.a(f"servicios/{x}/")}">{esc(SERVICIOS[x]["nombre"])}</a>' for x in t['servicios'])
        return f'''{cartel(p, k, m)}
<section class="blanco dentro" id="por-dentro">{pz}<p class="nota-ej">Capturas de {t['web']} del 30 de diciembre de 2026. La web puede haber cambiado desde entonces.</p></section>
<section class="en-movil" style="{tono(t)}"><div><h2>{esc(t['movil'][0])}</h2><p>{esc(t['movil'][1])}</p></div><div class="fonos">{movil_t(p, k, 1, t['moviles'][0])}{movil_t(p, k, 2, t['moviles'][1])}</div></section>
<section class="dos blanco"><div class="pega"><h2>Qué tiene</h2><p>Si buscas algo parecido, mira: {sv}.</p></div>{dl(t['tiene'])}</section>
<section class="sigue blush"><h2>Otros trabajos</h2><ul>{otros}</ul></section>
{final(p, '¿Lo vemos con tu caso?', 'Cuéntanos a qué te dedicas y qué necesitas. Con dos líneas basta para empezar.', t['servicios'][0], t['foto'])}'''

    escribe(ruta, t['t'], t['d'], trabajo, [migas(Pag(ruta), [('Inicio', ''), ('Trabajos', 'trabajos/'), (t['nombre'], ruta)])[1], {'@type': 'WebSite', 'name': t['nombre'], 'url': f'https://{t["web"]}/', 'description': t['corta'], 'subjectOf': {'@id': f'{BASE}/{ruta}#pagina'}}], clara=True, prioridad=.8)


# ---------- Quiénes somos ----------
def quien(p):
    m, _ = migas(p, [('Inicio', ''), ('Quiénes somos', 'quienes-somos/')])
    return f'''<section class="persona naranja" style="padding-top:120px"><img src="{p.r('img/francisco-860.webp')}" width="860" height="1302" alt="Francisco Morales, fundador de MOGA Solutions" fetchpriority="high"><div>{m}<h1 style="font-size:clamp(46px,6.6vw,128px)">Soy Francisco Morales</h1><p>Soy ingeniero de seguridad y desarrollador web en Seseña. MOGA Solutions es mi manera de llevar a negocios de aquí el cuidado con el que se trabaja en sitios donde un fallo sale muy caro.</p>
<dl class="datos-p"><div><dt>Desde 2021</dt><dd>Seguridad en la nube y desarrollo seguro en el sector bancario</dd></div><div><dt>Antes</dt><dd>Sistemas y soporte técnico en una empresa de protección de marcas en internet</dd></div><div><dt>Certificaciones</dt><dd>AWS Certified Security – Specialty<br>HashiCorp Certified: Terraform Associate</dd></div><div><dt>Base</dt><dd>Seseña, Toledo</dd></div></dl>
{f'<a class="enlace" href="{C.LINKEDIN}" rel="me">Mi perfil en LinkedIn</a>' if C.LINKEDIN else ''}</div></section>
<section class="dos blanco"><h2>Qué cambia que la web te la haga alguien de seguridad</h2>{dl([
        ('Permisos justos', 'En mi trabajo reviso quién puede acceder a qué. En tu web hago lo mismo: cada persona con su usuario y solo con lo que necesita.'),
        ('El código se revisa antes', 'Los fallos se buscan antes de publicar, no cuando llega el aviso. También en las piezas de terceros, que es por donde se cuelan muchos.'),
        ('Las copias se prueban', 'Una copia vale cuando alguien la ha restaurado. Yo la restauro.'),
        ('Todo queda montado por escrito', 'La infraestructura se define en ficheros, así que se puede repetir, revisar y entregar a otra persona.'),
        ('El correo no se suplanta', 'Configuro tu dominio para que nadie pueda mandar facturas falsas con tu nombre tan fácilmente.'),
        ('Sin alarmismo', 'No todo es grave. Te digo qué arreglar ya, qué puede esperar y qué no merece tu dinero.')])}</section>
<section class="frase vino"><p>{' '.join(f'<span>{w}</span>' for w in 'Prefiero pocos proyectos y conocerlos por dentro. Si me escribes, te contesto yo. Si algo falla, sabes a quién llamar.'.split())}</p></section>
<section class="dos blush"><h2>Cómo soy trabajando</h2>{dl([
        ('Pregunto mucho al principio', 'Es la parte más barata del proyecto y la que evita rehacer cosas.'),
        ('Hablo claro', 'Si uso una sigla, te la explico. Si no sé algo, lo digo y lo averiguo.'),
        ('Enseño pronto', 'Prefiero que veas algo a medio hacer y me corrijas que darte una sorpresa al final.'),
        ('Digo que no', 'Hay encargos que no te convienen, o que otra persona hará mejor. Te lo cuento y te oriento.')])}</section>
{final(p, '¿Nos tomamos un café?', 'Si estás en Seseña o cerca, me acerco. Si no, una videollamada de media hora nos sirve igual.')}'''


escribe('quienes-somos/', 'Quiénes somos: Francisco Morales y MOGA', 'Francisco Morales, ingeniero de seguridad en la nube con experiencia en banca y certificación AWS Security Specialty, dirige MOGA Solutions desde Seseña.', quien, [migas(Pag('quienes-somos/'), [('Inicio', ''), ('Quiénes somos', 'quienes-somos/')])[1], {'@type': 'ProfilePage', 'mainEntity': {'@id': ID('francisco')}}], tipo='profile')


# ---------- Cómo trabajamos ----------
METODO = [
    ('Escuchar', 'Una conversación de media hora, gratis. Queremos saber qué haces, qué te frena y cómo sabrías que ha funcionado. Si estás cerca, vamos a verlo.'),
    ('Proponer', 'Un documento corto con lo que haríamos, en qué orden, cuándo estaría y cuánto cuesta. Lo que no entra también sale. Sin letra pequeña que descubrir después.'),
    ('Dibujar', 'Antes de programar ves un boceto que se puede tocar. Es el momento de cambiar de idea, porque mover un dibujo lleva minutos.'),
    ('Construir', 'Trabajamos por partes pequeñas en un enlace privado. Cada semana hay algo nuevo que mirar y una lista de lo que falta.'),
    ('Probar', 'En móviles reales, con datos reales y haciendo lo que haría un cliente despistado. También probamos a romperlo: seguridad, errores y copias.'),
    ('Entregar', 'Publicamos en un día tranquilo, nunca un viernes por la tarde. Te damos accesos, una guía corta y una sesión para tu equipo.'),
    ('Cuidar', 'Corregimos lo nuestro durante la garantía. Después puedes seguir solo, llamarnos cuando haga falta o tener un plan de mantenimiento.'),
]


def como(p):
    m, _ = migas(p, [('Inicio', ''), ('Cómo trabajamos', 'como-trabajamos/')])
    return f'''<section class="p-hero blush">{m}<h1>Sabrás qué toca en cada momento</h1><p class="lead">Da igual que sea una página o un programa para toda la empresa. El recorrido es el mismo: escuchamos, lo ponemos por escrito, lo ves antes de que esté hecho y no desaparecemos al entregarlo.</p></section>
<section class="metodo vino" style="padding-top:4vh"><ol>{''.join(f'<li><h2 class="h3">{a}</h2><p>{b}</p></li>' for a, b in METODO)}</ol></section>
<section class="mitades"><div class="naranja"><h2>Lo que ponemos nosotros</h2><ul>{''.join(f'<li><strong>{a}.</strong> {b}</li>' for a, b in COMPROMISOS)}</ul></div><div class="rosa"><h2>Lo que necesitamos de ti</h2><ul><li><strong>Una persona que decida.</strong> Los proyectos con cinco opiniones y ninguna decisión se eternizan.</li><li><strong>El material que tengas.</strong> Fotos, textos, logotipo, tarifas. Si falta algo, vemos quién lo hace.</li><li><strong>Accesos.</strong> Dominio, alojamiento, programas. Te enseñamos a dárnoslos de forma segura, sin mandar contraseñas por WhatsApp.</li><li><strong>Un rato a la semana.</strong> Para mirar el avance y contestar dudas.</li><li><strong>Sinceridad.</strong> Si algo no te gusta, dilo pronto. No nos vamos a ofender.</li></ul></div></section>
<section class="dos blanco"><h2>Plazos, pagos y cambios</h2><div>{faqs(GENERALES['Precio y pagos'][1:3] + GENERALES['Plazos y cambios'])}</div></section>
{final(p, 'El primer paso es una charla.', 'Media hora, sin compromiso y sin presentación comercial.')}'''


escribe('como-trabajamos/', 'Cómo trabajamos, paso a paso', 'Así es un proyecto con MOGA Solutions: primera reunión gratis, propuesta por escrito, avances a la vista, pruebas, entrega y mantenimiento.', como, [migas(Pag('como-trabajamos/'), [('Inicio', ''), ('Cómo trabajamos', 'como-trabajamos/')])[1]])


# ---------- Precios ----------
def precios(p):
    m, _ = migas(p, [('Inicio', ''), ('Precios', 'precios/')])
    hay = any(C.PRECIOS.values())
    filas = ''.join(f'<tr><th><a href="{p.a("servicios/" + s["slug"] + "/")}">{esc(s["nombre"])}</a></th>{f"<td>{esc(C.PRECIOS.get(s["slug"]) or "A medida")}</td>" if hay else ""}<td>{esc(s["d"]["E"][0][0])}</td><td>{esc(s["d"]["v"][0][2])}</td></tr>' for s in SERVICIOS.values())
    return f'''<section class="p-hero rosa">{m}<h1>Precios que se entienden antes de firmar</h1><p class="lead">Te damos un precio cerrado y por escrito después de la primera conversación, que es gratis. Aquí tienes cómo lo calculamos, qué lo sube y qué gastos quedan después, para que puedas comparar con cualquiera.</p></section>
<section class="dos blanco"><h2>Qué lleva siempre el presupuesto</h2>{dl([('El precio total', 'Con el IVA desglosado y sin partidas llamadas «varios».'), ('Lo que entra', 'Páginas, pantallas, funciones, rondas de cambios y formación, una por una.'), ('Lo que no entra', 'Para que no tengas que descubrirlo tú.'), ('Lo que se paga después', 'Dominio, alojamiento, licencias y consumos, con importe y proveedor.'), ('Las fechas', 'Cuándo empezamos, cuándo entregamos y qué necesitamos para cumplirlo.'), ('La garantía', 'Qué corregimos sin coste y durante cuánto tiempo.')])}</section>
<section class="blush"><h2>Qué mueve el precio de cada servicio</h2><div class="tabla-p" style="margin-top:6vh"><table><thead><tr><th>Servicio</th>{'<th>Precio</th>' if hay else ''}<th>Lo que más pesa</th><th>Plazo del caso más sencillo</th></tr></thead><tbody>{filas}</tbody></table></div></section>
<section class="mitades"><div class="vino"><h2>Cómo pagar menos por lo mismo</h2><ul><li>Trae los textos y las fotos preparados.</li><li>Empieza por la parte que más dinero o tiempo te devuelva.</li><li>Decide quién aprueba, y que sea una persona.</li><li>Usa un programa del mercado cuando cubra casi todo. Te diremos cuál.</li></ul></div><div class="naranja"><h2>Lo que no hacemos</h2><ul><li>Cuotas que te dejan sin web si dejas de pagar.</li><li>Dominios a nuestro nombre.</li><li>Presupuestos de una línea.</li><li>Cobrar comisión por los programas que te recomendamos.</li></ul></div></section>
<section class="dos blanco"><h2>Dudas sobre dinero</h2><div>{faqs(GENERALES['Precio y pagos'])}</div></section>
{final(p, 'Pide un precio con nombre y apellidos.', 'Cuéntanos qué necesitas y te lo devolvemos por escrito, con las partes separadas.')}'''


escribe('precios/', 'Precios de páginas web, software y seguridad', 'Cómo calculamos el precio de una web, una tienda, un programa o una auditoría, qué lo hace subir o bajar y qué gastos quedan después. Todo por escrito.', precios, [migas(Pag('precios/'), [('Inicio', ''), ('Precios', 'precios/')])[1], ld_faq(GENERALES['Precio y pagos'])])


# ---------- Zonas ----------
def zonas(p):
    m, _ = migas(p, [('Inicio', ''), ('Zonas', 'zonas/')])
    return f'''<section class="p-hero blush">{m}<h1>Cerca, para poder ir a verlo</h1><p class="lead">Estamos en Seseña. En estos municipios podemos reunirnos en tu negocio, ver el problema delante y volver si hace falta. Elige el tuyo y te contamos qué hacemos allí.</p>{vias(p)}<p class="nota-ej" style="margin-top:44px">Esquema por carreteras, no está a escala. También vamos a Borox, Yeles, Numancia de la Sagra, San Martín de la Vega, Ocaña y otros pueblos cercanos.</p></section>
<section class="dos blanco"><h2>Qué ganas con alguien de la zona</h2>{dl([('Vemos el problema delante', 'Cómo entra un pedido en el almacén o por qué no llega la wifi al fondo no se entiende en una videollamada.'), ('Conocemos a tu clientela', 'Sabemos que en Seseña se dice «El Quiñón» y que a mucha gente le pilla mejor Valdemoro que Toledo. Eso acaba en la web y Google lo agradece.'), ('Respuesta presencial', 'Para equipos, redes y arranques difíciles, vamos.'), ('Y si estás lejos', 'Trabajamos igual por videollamada. La mayor parte de una web o un programa se hace a distancia.')])}</section>
{final(p, '¿Quedamos en tu negocio?', 'Dinos en qué pueblo estás y qué necesitas.')}'''


escribe('zonas/', 'Diseño web en La Sagra y el sur de Madrid', 'Trabajamos en persona en Seseña, Illescas, Esquivias, Valdemoro, Ciempozuelos, Aranjuez, Pinto, Parla, Getafe y Toledo. Elige tu municipio.', zonas, [migas(Pag('zonas/'), [('Inicio', ''), ('Zonas', 'zonas/')])[1]])

for z in ZONAS.values():
    d, ruta = z['d'], f'zonas/{z["slug"]}/'

    def zona(p, z=z, d=d, ruta=ruta):
        m, _ = migas(p, [('Inicio', ''), ('Zonas', 'zonas/'), (z['nombre'], ruta)])
        x = d['X']
        foto, busca, neg, que = FOTO_ZONA[z['slug']]
        return f'''<section class="z-hero t-{foto.split('-')[0]}"><img src="{p.r(ancha(foto))}" width="1600" height="1000" alt="" fetchpriority="high"><div>{m}<h1>{esc(uno(d, 'H'))}</h1><p class="lead">{esc(uno(d, 'L'))}</p><div class="acc"><a class="boton" href="{p.a('contacto/')}">Pedir presupuesto</a><a class="enlace" href="{p.a('servicios/')}">Todos los servicios</a></div></div>
<div class="z-busca" aria-hidden="true"><span class="senal">{esc(z['nombre'])}</span><p class="caja-z"><svg viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6"/></svg><span>{esc(busca)}</span></p><p class="res-z"><b>{esc(neg)}</b><span>{esc(que)}</span><span>Abierto ahora</span></p></div></section>
<section class="mitades"><div class="blanco"><h2>{esc(x[0][0])}</h2><p style="font-size:20px">{esc(x[0][1])}</p></div><div class="rosa"><h2>{esc(x[1][0])}</h2><p style="font-size:20px">{esc(x[1][1])}</p></div></section>
<section class="sigue vino"><h2>Lo que más encaja en {esc(z['nombre'])}</h2><ul>{''.join(f'<li><a href="{p.a("servicios/" + a + "/")}"><b>{esc(SERVICIOS[a]["nombre"])}</b><span>{esc(b)}</span></a></li>' for a, b in d['S'])}</ul></section>
{cartel(p, 'taxi-sesena') if z['slug'] == 'sesena' else ''}
<section class="dos blush"><h2>Preguntas desde {esc(z['nombre'])}</h2><div>{faqs(d['Q'] + [GENERALES['Precio y pagos'][0]])}<p style="margin-top:26px">También cerca: {', '.join(f'<a href="{p.a("zonas/" + r.strip() + "/")}">{ZONAS[r.strip()]["nombre"]}</a>' for r in uno(d, 'R').split(','))}.</p></div></section>
{final(p, f'¿Tienes un negocio en {z["nombre"]}?', 'Cuéntanos qué haces y qué te gustaría que funcionara mejor. La primera conversación es gratis.', foto=foto)}'''

    ld = {'@type': 'Service', 'name': f'Diseño web y soluciones digitales en {z["nombre"]}', 'provider': {'@id': ID('negocio')}, 'description': uno(d, 'L'), 'url': f'{BASE}/{ruta}', 'areaServed': {'@type': 'City', 'name': z['nombre'], 'containedInPlace': {'@type': 'AdministrativeArea', 'name': z['prov']}}}
    escribe(ruta, uno(d, 'T'), uno(d, 'D'), zona, [migas(Pag(ruta), [('Inicio', ''), ('Zonas', 'zonas/'), (z['nombre'], ruta)])[1], ld, ld_faq(d['Q'])], clara=True)


# ---------- Guías ----------
def guias(p):
    m, _ = migas(p, [('Inicio', ''), ('Guías', 'guias/')])
    return f'''<section class="p-hero granate">{m}<h1>Guías para decidir con criterio</h1><p class="lead">Lo que le contaríamos a un amigo antes de contratar una web, cambiar de proveedor o automatizar algo. Puedes usarlas con nosotros o con quien quieras.</p></section>
<section class="blanco"><ul class="lista" style="margin-top:0">{''.join(f'<li><a href="{p.a("guias/" + g["slug"] + "/")}"><b>{esc(uno(g["d"], "T"))}</b><span>{esc(uno(g["d"], "D"))}</span></a></li>' for g in GUIAS.values())}</ul></section>
{final(p, '¿Te ha quedado una duda?', 'Escríbela tal cual. Si la pregunta es buena, acabará en una guía.')}'''


escribe('guias/', 'Guías de webs, seguridad y automatización', 'Guías prácticas y sin tecnicismos: cuánto cuesta una web, comparar presupuestos, dominio y correo, Google Maps, automatización y seguridad para pymes.', guias, [migas(Pag('guias/'), [('Inicio', ''), ('Guías', 'guias/')])[1]], clara=True)


def cuerpo_guia(lineas):
    s, enlista = '', False
    for l in lineas:
        if l.startswith('- '):
            if not enlista: s += '<ul>'; enlista = True
            s += f'<li>{esc(l[2:])}</li>'; continue
        if enlista: s += '</ul>'; enlista = False
        if l.startswith('## '): s += f'<h2>{esc(l[3:])}</h2>'
        elif l.strip(): s += f'<p>{esc(l)}</p>'
    return s + ('</ul>' if enlista else '')


for g in GUIAS.values():
    d, ruta = g['d'], f'guias/{g["slug"]}/'

    def guia(p, g=g, d=d, ruta=ruta):
        m, _ = migas(p, [('Inicio', ''), ('Guías', 'guias/'), (uno(d, 'T'), ruta)])
        s = SERVICIOS[g['serv']]
        return f'''<article><section class="p-hero blush"><div>{m}</div><h1 style="font-size:clamp(38px,5.6vw,104px)">{esc(uno(d, 'T'))}</h1><p class="lead">{esc(uno(d, 'L'))}</p></section>
<section class="blanco"><div class="texto">{cuerpo_guia(g['cuerpo'])}<div class="firma"><p>Escrito por MOGA. <a href="{p.a('quienes-somos/')}">Quiénes somos</a>.<br>Si quieres que lo hagamos nosotros, mira <a href="{p.a('servicios/' + s['slug'] + '/')}">{esc(s['nombre'])}</a>.</p></div></div></section></article>
{final(p, '¿Lo aplicamos a tu caso?', 'Cuéntanos en qué punto estás y te decimos por dónde empezaríamos.', s['slug'])}'''

    escribe(ruta, uno(d, 'T'), uno(d, 'D'), guia, [migas(Pag(ruta), [('Inicio', ''), ('Guías', 'guias/'), (uno(d, 'T'), ruta)])[1], {'@type': 'Article', 'headline': uno(d, 'T'), 'description': uno(d, 'D'), 'author': {'@id': ID('negocio')}, 'publisher': {'@id': ID('negocio')}, 'datePublished': HOY, 'dateModified': HOY, 'inLanguage': 'es', 'image': f'{BASE}/og/guias-{g["slug"]}.jpg', 'mainEntityOfPage': f'{BASE}/{ruta}'}], tipo='article')


# ---------- Preguntas y contacto ----------
def preguntas(p):
    m, _ = migas(p, [('Inicio', ''), ('Preguntas frecuentes', 'preguntas/')])
    col = ['blanco', 'blush', 'blanco', 'blush']
    return f'''<section class="p-hero naranja">{m}<h1>Preguntas que nos harías en un café</h1><p class="lead">Las generales están aquí. Las de cada servicio, en su página: <a href="{p.a('servicios/')}">elige el tuyo</a>.</p></section>''' + ''.join(f'<section class="dos {c}"><h2>{esc(t)}</h2><div>{faqs(l)}</div></section>' for (t, l), c in zip(GENERALES.items(), col)) + final(p, '¿La tuya no está?', 'Escríbela y te contesta una persona.')


escribe('preguntas/', 'Preguntas frecuentes', 'Precios, pagos, plazos, cambios, propiedad del código y datos: respuestas claras antes de contratar a MOGA Solutions.', preguntas, [migas(Pag('preguntas/'), [('Inicio', ''), ('Preguntas frecuentes', 'preguntas/')])[1], ld_faq([q for l in GENERALES.values() for q in l])])


def contacto(p):
    m, _ = migas(p, [('Inicio', ''), ('Contacto', 'contacto/')])
    return f'''<section class="p-hero contacto naranja">{m}<h1>¿Qué te gustaría que funcionara mejor?</h1><p class="lead">Con dos líneas basta para empezar: a qué te dedicas y qué te está dando problemas.</p>{formulario(p)}</section>
<section class="blush"><h2>Qué pasa después</h2><ol class="pasos" style="--k:3"><li><h3>Te contestamos</h3><p>Con preguntas concretas o proponiendo día para hablar.</p></li><li><h3>Hablamos media hora</h3><p>En tu negocio, por teléfono o por videollamada. Gratis.</p></li><li><h3>Recibes la propuesta</h3><p>Por escrito, con precio, plazo y lo que no entra.</p></li></ol></section>'''


escribe('contacto/', 'Contacto', 'Cuéntanos qué necesita tu negocio. Primera conversación gratis, en persona en Seseña y alrededores o por videollamada.', contacto, [migas(Pag('contacto/'), [('Inicio', ''), ('Contacto', 'contacto/')])[1], {'@type': 'ContactPage', 'url': f'{BASE}/contacto/'}])


# ---------- Textos legales (borradores: faltan los datos del titular) ----------
T = C.TITULAR
dato = lambda v, n: esc(v) if v else f'<mark>{n}: pendiente</mark>'
quien_es = f'{esc(T["nombre"])}, NIF {dato(T["nif"], "NIF")}, con domicilio en {dato(T["direccion"], "dirección")} y correo {dato(C.CORREO, "correo")}'
LEGAL = {
    'aviso-legal': ('Aviso legal', f'<h2>Titular</h2><p>Esta web pertenece a {quien_es}. MOGA Solutions es su nombre comercial.</p><h2>Uso de la web</h2><p>La web informa de los servicios de MOGA Solutions y permite pedir contacto o presupuesto. Quien la visita se compromete a usarla de acuerdo con la ley y sin perjudicar su funcionamiento.</p><h2>Contenido</h2><p>Los textos, diseños, código e imágenes son de su titular o se usan con licencia. No se pueden reproducir con fines comerciales sin permiso. Las pantallas de ejemplo muestran negocios y datos inventados.</p><h2>Responsabilidad</h2><p>La información se revisa con cuidado, pero puede contener errores o quedar anticuada. Las guías son orientativas y no sustituyen al asesoramiento profesional en cada caso.</p><h2>Legislación</h2><p>Se aplica la legislación española. Para consumidores, serán competentes los juzgados de su domicilio.</p>'),
    'privacidad': ('Política de privacidad', f'<h2>Quién trata tus datos</h2><p>{quien_es}.</p><h2>Qué datos y para qué</h2><p>Con lo que nos escribas en el formulario (nombre, correo, teléfono si lo dejas, negocio y mensaje) respondemos a tu consulta y preparamos el presupuesto.</p><h2>Base legal</h2><p>La aplicación de medidas previas a un contrato que tú solicitas y, si llegas a ser cliente, el propio contrato y las obligaciones legales.</p><h2>Cuánto tiempo</h2><p>Si no contratas, borramos la conversación al cabo de un año como máximo. Si contratas, conservamos los datos durante la relación y los plazos que exige la ley.</p><h2>Con quién se comparten</h2><p>Con nadie, salvo obligación legal y los proveedores técnicos necesarios, que actúan por nuestra cuenta: el del correo, el del alojamiento y Web3Forms, el servicio que recibe el formulario y nos lo reenvía por correo. Si alguno trata datos fuera de la Unión Europea, lo hace con las garantías que exige el RGPD.</p><h2>Tus derechos</h2><p>Puedes pedir acceso, corrección, supresión, limitación, oposición o portabilidad escribiendo a {dato(C.CORREO, "correo")}. Si crees que no lo hemos hecho bien, puedes reclamar ante la Agencia Española de Protección de Datos.</p>'),
    'cookies': ('Cookies', '<h2>Esta web no usa cookies</h2><p>No instalamos cookies de análisis ni de publicidad y no cargamos nada de otras empresas: las letras, las imágenes y el código salen de este mismo sitio. El formulario solo se conecta con Web3Forms cuando pulsas Enviar. Por eso no ves un aviso de cookies.</p><p>Si algún día añadimos una herramienta que las necesite, lo explicaremos aquí y te pediremos permiso antes.</p>'),
}
for slug, (t, txt) in LEGAL.items():
    escribe(slug + '/', t, f'{t} de MOGA Solutions.', lambda p, t=t, txt=txt: f'<section class="p-hero blush"><h1>{t}</h1></section><section class="blanco"><div class="texto">{txt}</div></section>', indexar=False, og='inicio')

escribe('', 'Página no encontrada', 'Esta página no existe.', lambda p: f'<section class="p-hero naranja" style="min-height:80svh"><h1>Aquí no hay nada</h1><p class="lead">La página se ha movido o la dirección tiene una errata.</p><div class="acc"><a class="boton" href="/">Ir al inicio</a><a class="enlace" href="/servicios/">Ver servicios</a></div></section>', indexar=False, og='inicio', fichero='404.html')
paginas[:] = [x for x in paginas if x['titulo'] != 'Página no encontrada']
