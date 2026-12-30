# Plantillas de cada página. Lo carga generar.py, que define SERVICIOS, ZONAS, escribe()...
BUSCA = 'Web completa de MOGA Solutions, estudio de Seseña que hace páginas web, tiendas, aplicaciones, software, automatizaciones y ciberseguridad. Portada naranja con titulares enormes y un móvil que hace una compra de ejemplo. Se navega por servicios, zonas, guías, precios y contacto.'

GENERALES = {
    'Antes de empezar': [
        ('¿Con quién voy a hablar?', 'Con la misma persona de principio a fin: quien estudia tu caso prepara el presupuesto y responde del trabajo. Si en algún proyecto hace falta otro especialista, te lo decimos antes y sigues teniendo una sola persona de contacto.'),
        ('¿La primera reunión se paga?', 'No. Sirve para saber si podemos ayudarte y si encajamos. Puede ser en tu negocio, por teléfono o por videollamada.'),
        ('No sé qué necesito. ¿Os puedo escribir igual?', 'Sí, es lo más habitual. Cuéntanos qué te está dando problemas y nosotros le ponemos nombre.'),
        ('¿Trabajáis con autónomos y negocios pequeños?', 'Sí. Hay proyectos de una página y proyectos de meses. Lo importante es que te compense.'),
        ('¿Trabajáis fuera de Seseña?', 'En persona vamos a los municipios que tenemos cerca: Borox, Esquivias, Yeles, Illescas, Yuncos, Valdemoro, Ciempozuelos, San Martín de la Vega, Aranjuez, Ocaña, Pinto, Parla, Griñón, Getafe, Leganés y Fuenlabrada. A distancia trabajamos con toda España.'),
    ],
    'Precio y pagos': [
        ('¿Cómo ponéis el precio?', 'Con precio cerrado pagas lo que pone si tu caso encaja en lo descrito. «Desde» es el precio del caso más sencillo: al lado está cuánto suma cada cosa que lo hace subir, y el importe final te lo damos por escrito antes de empezar.'),
        ('¿Cómo se paga?', 'La mitad al empezar y la mitad al entregar. Los servicios mensuales, como el mantenimiento, se pagan cada mes. Los proyectos largos se dividen por fases.'),
        ('¿Puede subir el precio a mitad de proyecto?', 'Solo si cambia lo que pides. Si calculamos mal las horas, lo asumimos nosotros. Si eres tú quien pide un cambio, te decimos cuánto cuesta el cambio y decides antes de que lo hagamos.'),
        ('¿Los precios llevan IVA?', 'Ponemos primero el precio sin IVA y, entre paréntesis, con IVA. En el presupuesto también salen las dos cifras.'),
        ('¿La web se paga cada mes?', 'No. Se paga una sola vez, la mitad al empezar y la mitad al entregar, y es tuya. Solo pagas al mes si quieres el mantenimiento, que es opcional, {p:Mantenimiento básico}.'),
        ('¿Qué gastos quedan después?', 'En una web, el dominio (la dirección) y el alojamiento (el sitio donde está guardada). Si nos los dejas a nosotros, {p:Alojamiento y dominio}, y el primer año va incluido en el pack Negocio local. Si los contratas tú con otra empresa, el dominio suele costar entre 10 y 20 € al año, y el alojamiento de una web pequeña, entre 70 y 150 €. Según el caso, también el correo o algún programa. Eso lo pagas tú directamente a cada empresa. En la página de precios están los importes orientativos, y te damos los tuyos antes de empezar. El mantenimiento es opcional.'),
    ],
    'Plazos y cambios': [
        ('¿Cuándo empezáis?', 'Depende de lo que tengamos en marcha. Te damos una fecha real de inicio con el presupuesto.'),
        ('¿Qué necesitáis de mí?', 'Una persona que decida, los textos y fotos que tengas, los accesos y un rato cada semana para ver avances. Los plazos empiezan a contar cuando tenemos lo imprescindible.'),
        ('¿Y si no me gusta el diseño?', 'Lo ves pronto, cuando cambiarlo es barato. En diseño y webs entran dos rondas de cambios. Si la dirección no era buena, se replantea en la primera.'),
        ('¿Puedo ver cómo va el trabajo?', 'Sí. Tienes un enlace privado con la última versión y puedes abrirlo cuando quieras.'),
    ],
    'Propiedad, datos y después': [
        ('¿De quién es lo que hacéis?', 'Tuyo, cuando está pagado: el diseño, los textos, las claves y la propia web o programa. Los dominios y las cuentas se crean a tu nombre desde el principio.'),
        ('¿Me ata a vosotros?', 'No. Usamos herramientas conocidas y lo dejamos explicado por escrito, para que otro profesional pueda continuar.'),
        ('¿Qué pasa si algo falla después de entregar?', 'En webs y programas corregimos nuestros fallos sin coste durante un mes. Los cambios nuevos se hacen por horas o con presupuesto, siempre con tu visto bueno antes.'),
        ('¿Cómo tratáis los datos de mi empresa?', 'Entramos con contraseña y código, solo donde hace falta, y borramos lo que nos dejes al terminar. Si vamos a tratar datos personales por tu cuenta, firmamos el contrato que exige la normativa. Y si lo prefieres, un acuerdo de confidencialidad antes de hablar.'),
        ('¿Usáis inteligencia artificial?', 'Sí, como una herramienta más, y la revisión y la responsabilidad son nuestras. No metemos datos de tu empresa en ningún servicio sin acordarlo contigo.'),
    ],
}

COMPROMISOS = [
    ('Precio cerrado y por escrito', 'Con lo que entra, lo que no entra y los gastos que quedan después.'),
    ('Todo a tu nombre', 'La dirección, las cuentas, el diseño y la web. Si un día te vas, te lo llevas.'),
    ('Ves el trabajo mientras se hace', 'Un enlace privado con la última versión, desde la primera semana.'),
    ('Seguridad desde el principio', 'Copias, contraseña con código y una revisión antes de publicar. En todos los proyectos, también en los pequeños.'),
    ('Te decimos que no', 'Si algo no te compensa, lo oirás antes de pagar. Cada servicio tiene su apartado de cuándo no contratarlo.'),
    ('Una sola persona de contacto', 'Quien te atiende conoce el proyecto por dentro.'),
]


def dl(lista): return '<dl class="detalle">' + ''.join(f'<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in lista) + '</dl>'


# ---------- Piezas de la tarifa ----------
TIPO = {'desde': 'Desde', 'cerrado': 'Precio cerrado', 'mes': 'Cuota mensual'}


def importe(o, tipo=True):
    """El precio sin IVA y, debajo, con IVA."""
    g = '€' in o['precio']
    t = IMPORTE.sub(lambda m: f'<b>{m[1]} €</b>', esc(o['precio'])).replace(' y <b>', ' <small>una vez</small> y <b>') if g else f'<b>{esc(o["precio"])}</b>'
    cab = f'<small>{TIPO[o["tipo"]]}</small> ' if tipo and g else ''
    return f'<span class="tf-e">{cab}<span>{t}</span>{f" <small>({iva(o["precio"])} con IVA)</small>" if g else ""}{f" <small class=tf-alta>Y una sola vez, al empezar,<br>{o["alta"]} ({iva(o["alta"].replace("desde ", ""))} con IVA)</small>" if o["alta"] else ""}</span>'


def datos_t(i): return [[i['n'], o['uno'], o['mes'], int(o['tipo'] == 'desde' or o['alta'].startswith('desde')), o['precio'] + (f' y {o["alta"]} una sola vez, al empezar' if o['alta'] else ''), o['et']] for o in i['ops']]


def fuera_t(i): return 'Qué no entra o lo sube' if re.search(r'[Ss]ube|presupuesta|más,', i['fuera']) else 'Qué no entra'


def en_linea(t): return t['cuanto'][0].lower() + t['cuanto'][1:] if t['cuanto'].startswith(('Entre', 'Unos', 'Alrededor', 'Hay', 'Depende', 'A veces', 'Pone')) else t['cuanto']


def aparte(i):
    """Lo que se paga a otras empresas, con su importe orientativo."""
    return '' if not i['otros'] else '<div class="tf-ap"><dt>Qué pagas aparte, a otras empresas</dt><dd><ul>' + ''.join(f'<li><b>{esc(t["n"])}:</b> {esc(en_linea(t))}.</li>' for t in i['otros']) + (f'<li>O te llevamos nosotros los dos por {con_iva(ficha("Alojamiento y dominio")["ops"][0]["precio"])}.</li>' if TERCEROS['alojamiento'] in i['otros'] else '') + '</ul></dd></div>'


def luego(i): return f'<div class="tf-ap"><dt>Y cuando acaba el año</dt><dd>{esc(con_iva(i["luego"]))}.</dd></div>' if i['luego'] else ''


def en_pack(i):
    if i['luego']: return f'<details class="tf-otros"><summary>Qué pagas después del primer año</summary><p>{esc(con_iva(i["luego"]))}.</p></details>' + ''.join(f'<p class="tf-no"><b>{esc(a)}:</b> {esc(con_iva(b))} más.</p>' for a, b in i['suma'])
    return '' if not i['otros'] else f'<details class="tf-otros"><summary>Qué pagas aparte, a otras empresas</summary><ul>{"".join(f"<li><b>{esc(t['n'])}:</b> {esc(en_linea(t))}.</li>" for t in i["otros"])}</ul></details>'


def anade(i, abierto=False):
    """Lo que sube un precio «desde», con su importe."""
    return '' if not i['suma'] else f'<details class="tf-sum"{" open" if abierto else ""}><summary>Cuánto sube si pides más</summary><table><tbody>' + ''.join(f'<tr><th scope="row">{esc(a)}</th><td>{esc(con_iva(b))}</td></tr>' for a, b in i['suma']) + '</tbody></table></details>'


def fila(i, abierto=False):
    ops = ''
    if len(i['ops']) > 1:
        ops = f'<fieldset class="tf-ops"><legend class="oculto">Opciones de {esc(i["n"])}</legend>' + ''.join(f'''<label><input type="radio" name="op-{i['id']}" value="{k}"{'' if k else ' checked'}><span>{esc(o['et'])}</span>{importe(o, o['tipo'] == 'desde')}</label>''' for k, o in enumerate(i['ops'])) + '</fieldset>'
    return f'''<li data-v="{esc(json.dumps(datos_t(i), ensure_ascii=False))}"><label class="tf-f"><input type="checkbox" data-t="{i['id']}"><b class="tf-x">{esc(i['n'])}</b>{importe(i['ops'][0])}</label>{ops}<dl class="tf-d"><div><dt>Qué hacemos por ese precio</dt><dd>{esc(i['hace'])}.</dd></div><div><dt>{fuera_t(i)}</dt><dd>{esc(con_iva(i['fuera']))}.</dd></div>{aparte(i)}{luego(i)}</dl>{anade(i, abierto)}</li>'''


def BARRA(p): return f'''<div class="tf-barra" data-ir="{p.a('contacto/')}" role="region" aria-label="Lo que has marcado" hidden><p role="status"></p><button type="button" class="tf-quita">Vaciar</button><a class="boton" href="{p.a('contacto/')}">Pedir esto</a></div>
'''


def plegado(filas, titulo):
    return f'<details class="tf-mas"><summary>{titulo}<small>{", ".join(esc(i["n"].split(" (")[0]) for i in filas)}</small></summary><ul class="tf-l">{"".join(map(fila, filas))}</ul></details>' if filas else ''


def packs(p, h='h3'):
    return '<ul class="tf-packs">' + ''.join(f'''<li class="{c}"><{h}>{esc(i['n'])}</{h}><p>{esc(i['hace'])}.</p><p class="tf-no"><b>No entra:</b> {esc(i['fuera'][0].lower() + i['fuera'][1:])}.</p>{en_pack(i)}<div>{importe(i['ops'][0])}<small>{'Por separado, ' + euros(i['suelto']) if i['suelto'] > i['ops'][0]['uno'] else ''}</small></div><a class="boton" href="{p.a('contacto/', 'pide=' + i['id'])}" aria-label="Pedir el pack {esc(i['n'])}">Pedir este pack</a></li>''' for i, c in zip(PACKS, ('naranja', 'blush', 'granate'))) + '</ul>'


PRUEBAS = [
    ('Revisión', 'Revisión completa de tu web', 'Miramos si tu web está bien configurada, si carga rápido y si Google la entiende.', 'Para casi cualquier negocio.', 'blush'),
    ('Auditoría', 'Auditoría de seguridad web', 'Buscamos fallos en una web pública y comprobamos que son reales.', 'Para quien quiere saber por dónde podrían entrar.', 'naranja'),
    ('Prueba de ataque', 'Prueba de ataque', 'Intentamos entrar como lo haría un atacante. Los técnicos lo llaman pentesting.', 'Para aplicaciones con usuarios o datos delicados.', 'granate'),
]


def tres_pruebas(p):
    li = ''.join(f'''<li class="{c}"><h3>{a}</h3><p>{b}</p><p class="tf-no">{q}</p><div>{importe(ficha(n)['ops'][0])}</div><a class="boton" href="{p.a('contacto/', 'pide=' + ficha(n)['id'])}">Pedir {a.lower()}</a></li>''' for a, n, b, q, c in PRUEBAS)
    return f'<section class="tf-inicio blanco"><div class="tf-cab"><h2>¿Revisión, auditoría o prueba de ataque?</h2><p>Suenan parecido y no son lo mismo. Si dudas, empieza por el chequeo gratuito y te decimos cuál te toca.</p></div><ul class="tf-packs">{li}</ul></section>'


def dos_planes(p):
    li = ''.join(f'''<li class="{c}"><h3>{esc(i['n'])}</h3><p>{esc(i['hace'])}.</p><p class="tf-no"><b>No entra:</b> {esc(i['fuera'][0].lower() + i['fuera'][1:])}.</p>{en_pack(i)}<div>{importe(i['ops'][0])}</div><a class="boton" href="{p.a('contacto/', 'pide=' + i['id'])}">Pedir este plan</a></li>''' for i, c in ((ficha('Prevención esencial'), 'blush'), (ficha('Prevención completa'), 'naranja')))
    return f'<section class="tf-inicio blanco" id="planes"><div class="tf-cab"><h2>Dos planes para adelantarte</h2><p>Para un negocio de hasta 10 equipos. Las licencias son lo que cobra el fabricante de cada programa: las pagas tú directamente y te damos el importe por escrito antes de empezar. Sin permanencia: se avisa con 30 días.</p></div><ul class="tf-packs dos-p">{li}</ul></section>'



def rango(a, b, k=1):
    a, b = round(a * k), round(b * k)
    return euros(a) if a == b else f'de {euros(a)[:-2]} a {euros(b)}'


def ejemplos(p, solo=None):
    """Presupuestos completos: lo nuestro, lo de otras empresas y el total del primer año."""
    def tr(n, a, b, k='', unos=''):
        return f'<tr{f" class={k}" if k else ""}><th scope="row">{n}</th><td>{unos}{rango(a, b)}</td><td>{unos}{rango(a, b, 1.21) if a != b or unos else euros(a * 1.21)}</td></tr>'

    def hoja(e):
        lin = ''
        for i, o, m in e['lineas']:
            pack = 'Pack ' if i in PACKS else ''
            if o['uno']: lin += tr(f'{pack}{esc(i["n"].split(" (")[0].split(",")[0])}{"<small>una sola vez, al empezar</small>" if m else ""}', o['uno'], o['uno'])
            if m: lin += tr(f'{esc(i["n"])}<small>{m} meses, a {euros(o["mes"])}</small>', o['mes'] * m, o['mes'] * m)
        ot = ''.join(tr(f'{esc(t["n"])}{f"<small>para {c} {"ordenadores" if "ordenador" in t["cada"] else "personas"}</small>" if c > 1 else ""}', a, b, unos='unos ' if a == b else '') for t, c, a, b in e['otros'])
        nos = e['una'] + e['cuotas']
        con_alta = any(o['alta'] for i, o, m in e['lineas'])
        una = f'{con_iva(euros(e["una"]))} una sola vez, al empezar.' if con_alta else f'La mitad al empezar, {con_iva(euros(e["una"] / 2)) if e["una"] % 2 == 0 else euros(e["una"] / 2) + f" ({euros(e['una'] * .605)} con IVA)"}, y la otra mitad al entregar.' if e['una'] else ''
        men = next((f'Y {con_iva(euros(o["mes"]) + "/mes")}.' for i, o, m in e['lineas'] if m), '')
        d2 = e['despues']
        return f'''<article class="presu" id="ej-{e['id']}"><h3>{esc(e['titulo'])}</h3><p>{esc(e['lead'])}</p>
<table><thead><tr><td></td><th scope="col">Sin IVA</th><th scope="col">Con IVA</th></tr></thead>
<tbody><tr class="cab-h"><th colspan="3" scope="rowgroup">Nos paga a nosotros</th></tr>{lin}</tbody>
{f'<tbody><tr class="cab-h"><th colspan="3" scope="rowgroup">Paga a otras empresas el primer año, aproximado</th></tr>{ot}</tbody>' if ot else ''}
<tfoot>{tr('Total del primer año', nos + e['ra'], nos + e['rb'], 'tot', 'unos ' if e['ra'] and e['ra'] == e['rb'] else '')}{tr('Cada año después', d2 + e['ra'], d2 + e['rb'], unos='unos ' if e['ra'] and e['ra'] == e['rb'] else '')}</tfoot></table>
<p><b>Cómo nos paga.</b> {una} {men}</p><ul>{''.join(f'<li>{esc(x)}</li>' for x in e['notas'])}</ul></article>'''
    return f'''<section class="vino hojas" id="ejemplos"><h2>Cuatro presupuestos completos</h2><p class="lead">Los negocios son inventados y los precios son los nuestros. Así verías el tuyo: qué nos pagas a nosotros, qué pagas a otras empresas y cuánto suma el primer año.</p><div>{''.join(map(hoja, EJEMPLOS))}</div></section>'''


def casos(p):
    def uno_(c):
        i, o = c['i'], c['o']
        cu = o['mes']
        fil = [(f'{i["n"].split(" (")[0]}{", " + o["et"][0].lower() + o["et"][1:].split(", o ")[0] if o["et"] else ""}', o['uno'])] + [(f'{a}{f" ({k} veces)" if k > 1 else ""}', v * k) for a, v, k in c['mas']]
        tot = sum(v for _, v in fil)
        ot = ' '.join(f'{t["n"]}: {en_linea(t)}.' for t in i['otros'])
        return f'''<details><summary>{esc(c['titulo'])}<small>{euros(tot)} ({euros(tot * 1.21)} con IVA){f" y {con_iva(euros(cu) + '/mes')}" if cu else ""}</small></summary><table><thead><tr><td></td><th scope="col">Sin IVA</th><th scope="col">Con IVA</th></tr></thead><tbody>{''.join(f'<tr><th scope="row">{esc(a)}</th><td>{euros(v)}</td><td>{euros(v * 1.21)}</td></tr>' for a, v in fil)}</tbody><tfoot><tr><th scope="row">Total, una sola vez</th><td>{euros(tot)}</td><td>{euros(tot * 1.21)}</td></tr>{f'<tr><th scope="row">Y cada mes</th><td>{euros(cu)}</td><td>{euros(cu * 1.21)}</td></tr>' if cu else ''}</tfoot></table>{f'<p><b>Aparte, a otras empresas.</b> {esc(ot)}</p>' if ot else ''}{''.join(f'<p>{esc(x)}</p>' for x in c['notas'])}</details>'''
    return f'''<section class="dos blush casos" id="desde"><div class="pega"><h2>¿Y si pone «desde»?</h2><p>Partes del caso más sencillo y sumas solo lo que necesites. En cada servicio está la lista con el precio de cada añadido. Aquí tienes seis casos inventados, ya sumados.</p><ul class="reglas"><li><b>Si calculamos mal las horas,</b> lo asumimos nosotros.</li><li><b>Si cambias de idea,</b> te decimos el precio del cambio y decides antes de hacerlo.</li><li><b>Si no aparece en la lista,</b> recibes un precio cerrado por escrito.</li><li><b>Si algo no te hace falta,</b> te lo decimos y no lo incluimos.</li></ul></div><div>{''.join(map(uno_, CASOS))}</div></section>'''


def terceros(p):
    li = ''.join(f'<div><dt>{esc(t["n"])}</dt><dd><b>{esc(t["cuanto"])}.</b> {esc(t["que"])}</dd></div>' for t in TERCEROS.values())
    return f'''<section class="dos blanco" id="aparte"><div class="pega"><h2>Lo que no cobramos nosotros</h2><p>Una web o un programa necesita cosas que venden otras empresas. Las pagas tú directamente, a tu nombre, y no nos llevamos comisión.</p><p>Si tu web la hacemos nosotros y tiene hasta 5 páginas, también podemos llevar el dominio y el alojamiento por {con_iva(ficha('Alojamiento y dominio')['ops'][0]['precio'])}.</p><p>Son importes orientativos sin IVA, consultados en diciembre de 2026. Los tuyos te los damos antes de empezar.</p></div><dl class="detalle">{li}</dl></section>'''


def palabras(p, texto):
    """Las palabras técnicas que salen en una página, explicadas."""
    v = [(n, x) for n, rx, x in GLOSARIO if rx.search(texto)]
    return f'<section class="dos blanco voces"><div class="pega"><h2>Palabras que salen en esta página</h2><p>Si alguna otra no se entiende, dínoslo. Es fallo nuestro.</p></div>{dl(v)}</section>' if v else ''


# Servicios que ganan con vernos: enseñan los municipios. Los demás se hacen igual para toda España.
EN_PERSONA = {'paginas-web', 'google-maps', 'seo', 'diseno-de-marca', 'servicio-tecnico', 'formacion-phishing', 'transformacion-digital', 'ciberseguridad', 'seguridad-empresa'}
DE_SEGURIDAD = {'ciberseguridad', 'seguridad-empresa', 'seguridad-web', 'pentesting', 'defensa-proactiva', 'formacion-phishing', 'normas-seguridad', 'seguridad-nube-aws', 'iso-27001', 'iso-42001'}
def donde(p, slug):
    seg = f' Si tu empresa está en el sur de Madrid o en La Sagra, mira <a href="{p.a("zonas/ciberseguridad/")}">qué revisamos en persona</a>.' if slug in DE_SEGURIDAD else ''
    if slug in EN_PERSONA:
        return f'<section class="cerca blanco"><h2>También en persona</h2><p>Estamos en Seseña y nos acercamos a tu negocio en estos municipios. En el resto de España trabajamos por videollamada.{seg}</p>{pueblos(p)}</section>'
    return f'<section class="cerca blanco"><h2>En toda España</h2><p>Este trabajo se hace a distancia, con videollamadas y un enlace para ver cómo va.{seg or f""" Si estás <a href="{p.a("zonas/")}">cerca de Seseña</a>, también podemos vernos en tu negocio."""}</p></section>'


# ---------- Inicio ----------
def necesidades(p):
    """Las seis puertas de la portada. «Algo no funciona» va debajo, en una línea."""
    li = ''.join(f'''<li style="--c:{ESCENA[n['foto']][0]}"><a href="{p.a('servicios/', n['id'])}"><img src="{p.r(f"img/s-{n['foto']}-alta.webp")}" width="1200" height="1400" alt="" loading="lazy" decoding="async"><div><h3>{esc(n['titulo'])}</h3><p>{esc(n['lead'])}</p></div></a></li>''' for n in NECESIDADES[:6])
    x = NECESIDADES[6]
    return f'''<section class="nec blanco" id="necesitas"><h2>¿Qué necesitas?</h2><ul>{li}</ul><p class="nec-a"><b>¿Algo no funciona?</b> {esc(x['lead'])} <a class="enlace" href="{p.a('servicios/servicio-tecnico/')}">Servicio técnico</a></p></section>'''


PARADAS = [
    ('La web de {n}', 'Se entiende en cinco segundos, carga rápido y lleva a reservar, comprar o llamar.', ['paginas-web', 'tiendas-online', 'wordpress']),
    ('Cabe en la mano', 'Casi todo el mundo llega desde el móvil. Diseñamos primero esa pantalla y, si hace falta, una aplicación propia.', ['aplicaciones-moviles', 'saas']),
    ('Aparece cuando la buscan', 'Google, el mapa y las reseñas, trabajados para la gente que está cerca y quiere comprar.', ['seo', 'google-maps']),
    ('Cada venta avanza sola', 'Entra un pedido y lo demás ocurre sin copiar datos de un sitio a otro.', ['automatizaciones', 'transformacion-digital']),
    ('Contesta aunque estés liado', 'Un asistente resuelve lo de siempre en la web o por WhatsApp. Si se complica, te lo pasa.', ['inteligencia-artificial']),
    ('Y tú lo ves en una pantalla', 'Un programa hecho a la forma de trabajar de tu equipo, en lugar de seis hojas de cálculo.', ['software-a-medida', 'crm']),
    ('Conectado y protegido', 'Lo revisa un ingeniero de seguridad con años en banca. Puedes empezar por una sola cosa.', ['ciberseguridad', 'servicio-tecnico', 'mantenimiento-web']),
]


def inicio(p):
    n0 = 'cafeteria'
    d0 = NEGOCIOS[n0]
    tablero = re.sub(r'·(\w+)·', lambda m: esc(d0[m[1]]), MOCKS['_tablero'])
    chips = ''.join(f'<label><input type="radio" name="negocio-demo" value="{k}"{" checked" if k == n0 else ""}><span>{esc(d["chip"])}</span></label>' for k, d in NEGOCIOS.items())
    enl = lambda s: f'<a href="{p.a("servicios/" + s + "/")}">{esc(SERVICIOS[s]["nombre"])}</a>'
    pide = f'<a class="boton pide" href="{p.a("contacto/")}">Quiero algo así</a>'
    par = ''.join(f'<div class="parada"><h2>{esc(t).replace("{n}", "<span data-t=nombre>" + esc(d0["nombre"]) + "</span>")}</h2><p>{esc(x)}</p><div class="ls">{"".join(map(enl, l))}</div>{pide if l[0] == "ciberseguridad" else ""}</div>' for t, x, l in PARADAS)
    ruta = ''.join(f'<button type="button"><span>{x}</span></button>' for x in ('Web', 'Móvil', 'Google', 'Pedidos', 'Asistente', 'Panel', 'Seguridad'))
    datos = json.dumps(NEGOCIOS, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f"""<section class="viaje" data-n="{n0}"><div class="escena">{tablero}
<div class="ini"><h1>La web de tu negocio y todo lo que hay detrás</h1><p>MOGA es un estudio de desarrollo web, software y ciberseguridad. Elige un negocio, ponle nombre y mira cómo lo montamos.</p>
<form class="elige" data-img="{p.r('img/')}"><fieldset aria-label="Tipo de negocio">{chips}</fieldset><label class="pon" for="nombre-negocio"><span>que se llama</span><input id="nombre-negocio" maxlength="22" autocomplete="off" placeholder="{esc(d0['nombre'])}"></label><button class="boton" type="submit">Montarlo</button></form></div>
<div class="paradas">{par}</div><nav class="ruta" aria-label="Recorrido">{ruta}</nav></div></section>
<script type="application/json" id="negocios">{datos}</script>
{necesidades(p)}
<section class="tf-inicio blanco"><div class="tf-cab"><h2>Precios que puedes mirar antes de llamar</h2><p>Tres packs para empezar. Cada uno dice qué se hace por ese precio y qué queda fuera. El resto de servicios está en la tarifa, ordenado por lo que necesitas.</p><p class="tf-enl"><a class="enlace" href="{p.a('precios/')}">Ver todos los precios</a> <a class="enlace" href="{p.a('precios/', 'ejemplos')}">Ver presupuestos de ejemplo</a></p></div>{packs(p)}</section>
<section class="cuidado blush"><h2>Hecho con el cuidado que exige un banco</h2><div><p>La seguridad en la nube es nuestro oficio, y lo hemos aprendido en el sector bancario, donde un permiso de más o una copia sin probar se pagan caros. Hacemos webs y programas para negocios con esa misma manera de trabajar.</p><p>Nos cuentas qué necesitas, te decimos qué haríamos y cuánto cuesta. Si algo no te hace falta, también te lo decimos.</p><div class="acc"><a class="boton" href="{p.a('quienes-somos/')}">Quiénes somos</a></div></div></section>
<section class="metodo vino"><h2>Cómo trabajamos</h2><ol><li><h3>Escuchar</h3><p>Nos cuentas qué pasa, sin tecnicismos. Mejor en tu negocio que en una sala de reuniones.</p></li><li><h3>Proponer</h3><p>Qué se hace, cuándo se entrega y cuánto cuesta. Por escrito y con las dudas resueltas.</p></li><li><h3>Construir</h3><p>Ves cada avance en un enlace privado y opinas cuando cambiar todavía es fácil.</p></li><li><h3>Cuidar</h3><p>Publicamos, te enseñamos a usarlo y seguimos pendientes si quieres que lo estemos.</p></li></ol></section>
<section class="blush"><h2>De Seseña a donde haga falta</h2><p style="margin-top:22px;font-size:21px;max-width:40em">Nos vemos en tu negocio en estos municipios y alrededores. Con el resto de España trabajamos a distancia.</p>{vias(p)}</section>
<section class="dos blanco"><div class="pega"><h2>Antes de escribirnos</h2><p><a class="enlace" href="{p.a('preguntas/')}">Todas las preguntas</a></p><p class="nota-ej">Los negocios y los datos de las pantallas son ejemplos inventados.</p></div><div>{faqs(PORTADA_FAQ)}</div></section>
{final(p, 'Cuéntanoslo.', 'Con dos líneas basta: a qué te dedicas y qué te gustaría que funcionara mejor.', foto='cafeteria-c')}"""


PORTADA_FAQ = [GENERALES['Antes de empezar'][0], GENERALES['Antes de empezar'][2], GENERALES['Precio y pagos'][0], GENERALES['Precio y pagos'][1], GENERALES['Propiedad, datos y después'][0], GENERALES['Propiedad, datos y después'][1], GENERALES['Antes de empezar'][4]]
escribe('', 'Diseño web, software y ciberseguridad en Seseña | MOGA', 'Páginas web, tiendas online, aplicaciones y ciberseguridad para negocios de Seseña, La Sagra y el sur de Madrid. Trato directo y precio por escrito.', inicio, [ld_faq(PORTADA_FAQ)], clara=True, prioridad=1)


# ---------- Servicios ----------
def precio_de(x):
    """El precio más bajo de un servicio, para las listas. «Desde», si tiene más de uno."""
    if x['slug'] == 'crm': return ficha('Programa a medida')['ops'][1]
    v = [i for i in TARIFA.values() if i not in PACKS and i['slugs'][0] == x['slug'] and i['ops'][0]['precio'] != 'Gratis']
    if not v: return None
    if x['slug'] in ('paginas-web', 'defensa-proactiva', 'iso-27001', 'normas-seguridad'): v = [i for i in v if not i['mas']]  # sin extras ni piezas sueltas
    o = min((i['ops'][0] for i in v), key=lambda o: o['mes'] if o['tipo'] == 'mes' else o['uno'])
    return o if len(v) == 1 or o['tipo'] == 'mes' and x['slug'] != 'defensa-proactiva' else {**o, 'tipo': 'desde'}


def indice_servicios(p):
    m, _ = migas(p, [('Inicio', ''), ('Servicios', 'servicios/')])
    va = ''.join(f'<li><a href="#{n["id"]}">{esc(n["titulo"])}</a></li>' for n in NECESIDADES)
    s = f'<section class="p-hero naranja">{m}<h1>¿Qué necesita tu negocio?</h1><p class="lead">Elige lo que más se parezca a tu caso. Verás qué podemos hacer, por dónde empezar y cuánto cuesta.</p><ul class="va">{va}</ul></section>'
    for k, n in enumerate(NECESIDADES):
        def li(x):
            o = precio_de(x)
            return f'<li><a href="{p.a("servicios/" + x["slug"] + "/")}"><b>{esc(x["nombre"])}</b><span>{esc(x["corto"])}</span>{importe(o) if o else ""}</a></li>'
        i = n['empieza']
        otros = f'<p class="ot">También hacemos: {", ".join(f"""<a href="{p.a("servicios/" + x["slug"] + "/")}">{esc(x["nombre"])}</a>""" for x in n["otros"])}</p>' if n['otros'] else ''
        s += f'''<section id="{n['id']}" class="puerta {'blanco' if k % 2 else 'blush'}"><div class="lado-f">{escena(p, n['foto'], 'ancha', alt=False)}</div><div><h2>{esc(n['titulo'])}</h2><p class="lead">{esc(n['lead'])}</p><ul class="se">{"".join(f"<li>{esc(x)}</li>" for x in n['senales'])}</ul><ul class="lista">{"".join(map(li, n['suyos']))}</ul>{otros}
<div class="emp"><p><b>Si no sabes por dónde empezar: {esc(i['n'].split(' (')[0])}.</b> {esc(n['porque'])}</p>{importe(i['ops'][0])}<a class="boton" href="{p.a('contacto/', 'pide=' + i['id'])}">Pedirlo</a></div></div></section>'''
    return s + final(p, '¿No está lo que buscas?', 'Pregunta igualmente. Si es digital, lo normal es que sepamos hacerlo, y si no, te diremos quién puede.')


escribe('servicios/', 'Servicios de diseño web, software y seguridad', 'Páginas web, tiendas, WordPress, SEO, aplicaciones, software a medida, automatización, inteligencia artificial, ciberseguridad y soporte.', lambda p: f'<div class="indice">{indice_servicios(p)}</div>',
        [migas(Pag('servicios/'), [('Inicio', ''), ('Servicios', 'servicios/')])[1], {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': s['nombre'], 'url': f'{BASE}/servicios/{s["slug"]}/'} for i, s in enumerate(SERVICIOS.values())]}], prioridad=.9)

# Color del lateral en la cabecera de cada servicio
PANEL = {'paginas-web': '#2c4f48', 'tiendas-online': '#1f3f94', 'wordpress': '#d99a22', 'mantenimiento-web': '#c04114', 'diseno-de-marca': '#d99a22', 'dominios-correo-hosting': '#164391', 'automatizaciones': '#164391', 'inteligencia-artificial': '#0f4a3b', 'transformacion-digital': '#0f4a3b', 'seguridad-web': '#c04114', 'seguridad-empresa': '#164391', 'formacion-phishing': '#d99a22', 'normas-seguridad': '#0f4a3b', 'iso-27001': '#164391', 'iso-42001': '#c04114', 'defensa-proactiva': '#164391'}
VIVOS = {'wordpress', 'ia'}
AVISO = {'wordpress': 'Pruébalo: cambia el titular o el color. El negocio es inventado.', 'ia': 'Pruébalo: pulsa una pregunta. Es una demostración con respuestas preparadas.'}


def oferta_ld(i, k=0):
    o = i['ops'][k]
    m = IMPORTE.search(o['precio'])
    e = {'@type': 'UnitPriceSpecification', 'priceCurrency': 'EUR', 'minPrice' if o['tipo'] == 'desde' else 'price': int(m[1].replace('.', '')) if m else 0, 'valueAddedTaxIncluded': False}
    if m and o['precio'][m.end():].startswith('/'): e['unitText'] = o['precio'][m.end() + 1:]
    return {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': i['n'] + (f' ({o["et"]})' if o['et'] else ''), 'description': i['hace']}, 'priceSpecification': e}


for s in SERVICIOS.values():
    d, slug, ruta = s['d'], s['slug'], f'servicios/{s["slug"]}/'
    c = COLOR[s['fam']]
    fq = d['Q']
    precio = [i for g in GRUPOS.values() for i in g['filas'] if slug in i['slugs']]

    def servicio(p, s=s, d=d, slug=slug, c=c, fq=fq, precio=precio, ruta=ruta):
        m, _ = migas(p, [('Inicio', ''), ('Servicios', 'servicios/'), (s['nombre'], ruta)])
        tipos = d.get('v', [])
        primero = precio[0]
        nombre, opcion = ('Gestión de clientes', primero['ops'][1]) if slug == 'crm' else (primero['n'], primero['ops'][0])
        desde_t = 'El primer chequeo es gratis' if opcion['precio'] == 'Gratis' else f'{esc(nombre)}: {precio_txt(opcion)}'
        suyos = [i for i in PACKS if slug in i['slugs']] + precio
        pro = slug == 'defensa-proactiva'
        frentes = [x for n in NECESIDADES if n['id'] in ('proteger', 'certificado') for x in n['suyos'] + n['otros'] if x is not s] if slug == 'ciberseguridad' else []
        # A la vista, lo propio de esta página. Lo que es de otra va plegado.
        mios = [i for i in suyos if i in PACKS or i['slugs'][0] == slug] if not pro else [i for i in PACKS if slug in i['slugs']]
        if len(mios) < 2 and not pro and slug in ('wordpress', 'ciberseguridad', 'crm', 'normas-seguridad', 'transformacion-digital'): mios = suyos
        if not mios: mios = suyos
        resto = [i for i in suyos if i not in mios and not (pro and i['n'].startswith('Prevención'))]
        nec = NEC[slug]
        guia = next((g for g in GUIAS.values() if g['serv'] == slug), None)
        lig = f'<p><a class="enlace" href="{p.a("guias/" + guia["slug"] + "/")}">{esc(uno(guia["d"], "T"))}</a></p>' if guia else ''
        aviso = AVISO.get(s['mock'], 'Los datos de la pantalla son un ejemplo inventado.')
        return f'''<section class="s-hero {c}{' lateral' if slug in PANEL else ''}"{f' style="--pan:{PANEL[slug]}"' if slug in PANEL else ''}><div>{m}<h1>{esc(uno(d, 'H'))}</h1><p class="lead">{esc(uno(d, 'L'))}</p><p class="desde">{desde_t}</p><div class="acc">{f'<a class="boton" href="{p.a("contacto/", "pide=chequeo-gratuito")}">Pide tu chequeo gratuito</a><a class="enlace" href="#planes">Ver planes y precios</a>' if pro else f'<a class="boton" href="{p.a("contacto/", slug)}">Pedir presupuesto</a><a class="enlace" href="#precios">Ver precios</a>'}</div></div>
<div>{mock(s['mock'], True, s['mock'] in VIVOS)}<p class="nota-ej" style="margin-top:14px">{aviso}</p></div></section>
<section class="llevas" style="--c:{ESCENA[slug][0]}"><div><h2>Qué te llevas</h2><ul>{''.join(f'<li>{esc(x[0])}</li>' for x in d['G'])}</ul></div><div><h2>Qué puedes esperar</h2><ul>{''.join(f'<li>{esc(x[0])}</li>' for x in d['F'])}</ul></div></section>
<section class="hechura blush"><div class="lado-f">{escena(p, slug, 'ancha')}</div><div><h2>Cómo lo hacemos</h2><ol class="pasos en-v">{''.join(f'<li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>' for a, b in d['P'])}</ol></div></section>
{f'''<section class="sigue blush"><h2>Elige por dónde empezar</h2><ul>{"".join(f'<li><a href="{p.a("servicios/" + x["slug"] + "/")}"><b>{esc(x["nombre"])}</b><span>{esc(x["corto"])}</span></a></li>' for x in frentes)}</ul></section>''' if frentes else ''}{dos_planes(p) if pro else ''}<section class="dos {'blush' if pro else 'blanco'} tf-serv" id="precios"><div class="pega"><h2>{'Antes, lo básico' if pro else 'Qué se hace por cada precio'}</h2><p>{'Correo, cuentas y copias van antes que lo demás. Si ya los tienes, puedes contratar un plan o cualquiera de sus piezas. ' if pro else 'Con precio cerrado pagas lo que pone si tu caso encaja en lo descrito. ' if any(o['tipo'] == 'cerrado' for i in suyos for o in i['ops']) else ''}{'«Desde» es el caso más sencillo. Debajo está cuánto suma cada cosa, y tu precio va por escrito antes de empezar.' if any(o['tipo'] == 'desde' for i in suyos for o in i['ops']) else ''}</p><p><a class="enlace" href="{p.a('precios/', nec['id'])}">Ver toda la tarifa</a><br><a class="enlace" href="{p.a('precios/', 'ejemplos')}">Ver presupuestos de ejemplo</a></p></div><div><ul class="tf-l">{''.join(fila(i, True) for i in mios)}</ul>{plegado(resto, 'Cada protección, por separado' if pro else 'También te puede servir')}</div></section>
{tres_pruebas(p) if slug in ('ciberseguridad', 'seguridad-web', 'pentesting') else ''}<section class="dos {'blanco' if slug in ('defensa-proactiva', 'ciberseguridad', 'seguridad-web', 'pentesting') else 'blush'}" id="incluye"><div class="pega"><h2>Qué sabemos hacer</h2><p>Lo que entra en cada precio está más arriba. Si necesitas algo que no sale allí, te lo presupuestamos antes.</p></div>{dl(d['I'])}</section>
{'' if not tipos else f'''<section class="tipos vino"><h2>{esc(uno(d, 'V'))}</h2><ul>{''.join(f'<li><h3>{esc(a)}</h3><p>{esc(b)}</p><em>{esc(z)}</em></li>' for a, b, z in tipos)}</ul>{'' if pro else '<p class="nota-ej" style="margin-top:20px">Los plazos son orientativos. El tuyo va por escrito en el presupuesto.</p>'}</section>'''}
<section class="mitades"><div class="granate"><h2>Qué hace que cueste más o menos</h2><ul>{''.join(f'<li>{esc(x[0])}</li>' for x in d['E'])}</ul><p>Antes de empezar tienes el precio final por escrito.</p>{lig}</div><div class="naranja"><h2>Cuándo no te lo recomendamos</h2><ul>{''.join(f'<li>{esc(x[0])}</li>' for x in d['N'])}</ul></div></section>
<section class="dos blanco"><h2>Preguntas sobre {esc(s['nombre'][0].lower() + s['nombre'][1:] if not s['nombre'].startswith(('CRM', 'SaaS', 'WordPress', 'Google')) else s['nombre'])}</h2><div>{faqs(fq)}</div></section>
{palabras(p, ' '.join(y for k in 'HLGFIVvPENQ' for x in d.get(k, []) for y in x) + ' '.join(i['n'] + i['hace'] + i['fuera'] + ' '.join(t['n'] for t in i['otros']) for i in mios))}
<section class="sigue blush"><h2>Suele ir con</h2><ul>{''.join(f'<li><a href="{p.a("servicios/" + r.strip() + "/")}"><b>{esc(SERVICIOS[r.strip()]["nombre"])}</b><span>{esc(SERVICIOS[r.strip()]["corto"])}</span></a></li>' for r in uno(d, 'R').split(','))}</ul></section>
{donde(p, slug)}
{final(p, '¿Lo vemos con tu caso?', 'Cuéntanos a qué te dedicas y qué necesitas. Te respondemos con preguntas concretas o con un presupuesto.', slug, slug)}'''

    oferta = {'@type': 'Service', '@id': f'{BASE}/{ruta}#servicio', 'name': s['nombre'], 'serviceType': s['nombre'], 'description': uno(d, 'L'), 'url': f'{BASE}/{ruta}', 'provider': {'@id': ID('negocio')}, 'areaServed': AREAS,
              'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Precios', 'itemListElement': [oferta_ld(i, k) for i in precio for k in range(len(i['ops']))]}}
    escribe(ruta, uno(d, 'T'), uno(d, 'D'), servicio, [migas(Pag(ruta), [('Inicio', ''), ('Servicios', 'servicios/'), (s['nombre'], ruta)])[1], oferta, ld_faq(fq)], clara=c in ('granate', 'oscuro'), prioridad=.8)


# ---------- Quiénes somos ----------
def quien(p):
    m, _ = migas(p, [('Inicio', ''), ('Quiénes somos', 'quienes-somos/')])
    return f'''<section class="persona naranja" style="padding-top:120px"><img src="{p.r('img/francisco-860.webp')}" width="860" height="1302" alt="Francisco Morales, fundador de MOGA Solutions" fetchpriority="high"><div>{m}<h1 style="font-size:clamp(46px,6.6vw,128px)">Soy Francisco Morales</h1><p>Soy ingeniero de seguridad y desarrollador web en Seseña. MOGA Solutions es mi manera de llevar a negocios de aquí el cuidado con el que se trabaja en sitios donde un fallo sale muy caro.</p>
<dl class="datos-p"><div><dt>Desde 2021</dt><dd>Seguridad en la nube y desarrollo seguro en el sector bancario</dd></div><div><dt>Antes</dt><dd>Sistemas y soporte técnico en una empresa de protección de marcas en internet</dd></div><div><dt>Certificaciones</dt><dd>AWS Certified Security – Specialty, sobre seguridad en la nube de Amazon<br>HashiCorp Certified: Terraform Associate, sobre cambios revisables en la nube</dd></div><div><dt>Base</dt><dd>Seseña, Toledo</dd></div></dl>
{f'<a class="enlace" href="{C.LINKEDIN}" rel="me">Mi perfil en LinkedIn</a>' if C.LINKEDIN else ''}</div></section>
<section class="dos blanco"><h2>Qué cambia que la web te la haga alguien de seguridad</h2>{dl([
        ('Permisos justos', 'En mi trabajo reviso quién puede acceder a qué. En tu web hago lo mismo: cada persona con su usuario y solo con lo que necesita.'),
        ('Se revisa antes', 'Los fallos se buscan antes de publicar, no cuando llega el aviso. También en las piezas que hacen otros, que es por donde se cuelan muchos.'),
        ('Las copias se prueban', 'Una copia vale cuando alguien la ha restaurado. Yo la restauro.'),
        ('Todo queda montado por escrito', 'Queda apuntado cómo está hecho todo, así que otra persona puede revisarlo, repetirlo o continuarlo.'),
        ('El correo no se suplanta', 'Preparo tu correo para que nadie pueda mandar facturas falsas con tu nombre tan fácilmente.'),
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
CONDICIONES = [
    ('Si nos equivocamos al calcular', 'Si calculamos mal las horas, lo asumimos nosotros. Tú pagas el precio que aceptaste por escrito.'),
    ('Pago', 'La mitad al empezar y la mitad al entregar. Los servicios mensuales, como el mantenimiento, se pagan cada mes.'),
    ('Plazos', 'Una página en 7 días y hasta 5 páginas en 15, desde que tenemos tus textos y fotos. La ficha de Google, de 3 a 5 días de trabajo nuestro. Si es nueva, después hay que esperar a que Google la verifique, y ese plazo no depende de nosotros.'),
    ('Cambios fuera de lo descrito', 'Se hacen por horas o con presupuesto, siempre con tu visto bueno antes.'),
    ('Costes de otros proveedores', 'Te decimos cuánto son antes de contratar nada, y quedan a tu nombre.'),
    ('Mantenimiento sin permanencia', 'Puedes dejarlo cuando quieras.'),
    ('Webs hechas por otros', 'Antes de empezar el mantenimiento hace falta la revisión completa, {p:Revisión completa de tu web}.'),
    ('Pruebas de seguridad', 'Solo en sistemas tuyos y con autorización firmada. Ninguna prueba garantiza que no exista ningún fallo.'),
    ('Aviso a tu plantilla', 'Antes de poner controles en los ordenadores o en internet hay que informar a la plantilla. Te damos un texto base para que lo revise tu asesoría.'),
    ('Licencias', 'Es lo que cobra el fabricante por usar su programa. Van aparte y a tu nombre, y te damos el importe por escrito antes de empezar.'),
    ('Confidencialidad', 'Lo que nos cuentes se usa para el trabajo contratado y nada más.'),
]
def grupo(p, g):
    n = next(x for x in NECESIDADES if x['id'] == g['id'])
    enl = ''.join(f'<a href="{p.a("servicios/" + x["slug"] + "/")}">{esc(x["nombre"])}</a>' for x in n['suyos'])
    filas = [i for i in PACKS if i['grupo'] == g['id']] + g['filas']
    return f'<section class="tf-g" id="{g["id"]}" data-g="{g["id"]}"><div><h3>{esc(n["titulo"])}</h3><p>{enl}</p></div><div><ul class="tf-l">{"".join(fila(i) for i in filas if not i["mas"])}</ul>{plegado([i for i in filas if i["mas"]], "También hacemos")}</div></section>'


def precios(p):
    m, _ = migas(p, [('Inicio', ''), ('Precios', 'precios/')])
    chips = ''.join(f'<label><input type="radio" name="tf-grupo" value="{k}"><span>{n}</span></label>' for k, n in [(x['id'], x['corto']) for x in NECESIDADES] + [('', 'Todo')])
    return f'''<section class="p-hero blanco tf-hero">{m}<h1>Todos los precios, a la vista</h1><p class="lead">Elige qué necesitas y mira qué se hace por cada precio y qué queda fuera. Verás primero el importe sin IVA y, entre paréntesis, con IVA.</p><p class="acc"><a class="boton" href="#tarifa-completa">Buscar un precio</a><a class="enlace" href="#ejemplos">Ver presupuestos de ejemplo</a></p></section>
<section class="blush tf-todo" id="tarifa-completa"><h2>¿Qué necesitas?</h2><dl class="tf-clave"><div><dt>Precio cerrado</dt><dd>Es lo que pagas si tu caso encaja en lo descrito.</dd></div><div><dt>Desde</dt><dd>Es el precio del caso más sencillo, y el tuyo puede ser más alto. Debajo está cuánto suma cada cosa que lo hace subir. Tienes la cifra final por escrito antes de decir que sí.</dd></div><div><dt>Cuota mensual</dt><dd>Se paga cada mes mientras lo quieras. Algunas llevan además un pago al empezar, y está escrito debajo del precio.</dd></div><div><dt>Con IVA y sin IVA</dt><dd>Lo que sale de tu cuenta es el importe con IVA, el que va entre paréntesis. Si eres empresa o autónomo, pregunta a tu gestoría si puedes recuperarlo.</dd></div></dl>
<div class="tf-busca" hidden><label class="tf-q"><span>Buscar</span><input type="search" id="tf-q" placeholder="correo, tienda, copias…" autocomplete="off"></label><fieldset class="opciones"><legend class="oculto">Grupo</legend>{chips}</fieldset></div>
<p class="tf-nada" role="status"></p>{''.join(grupo(p, g) for g in GRUPOS.values())}</section>
{ejemplos(p)}
{casos(p)}
{terceros(p)}
<section class="tf-inicio blanco"><div class="tf-cab"><h2>Packs que salen mejor que por separado</h2><p>Lo que casi todos los negocios pequeños necesitan primero, junto y con un solo precio.</p></div>{packs(p)}</section>
<section class="dos blush"><h2>Condiciones para todos</h2>{dl(CONDICIONES)}</section>
<section class="mitades"><div class="vino"><h2>Cómo pagar menos por lo mismo</h2><ul><li>Trae los textos y las fotos preparados.</li><li>Empieza por la parte que más dinero o tiempo te devuelva.</li><li>Decide quién aprueba, y que sea una persona.</li><li>Usa un programa del mercado cuando cubra casi todo. Te diremos cuál.</li></ul></div><div class="naranja"><h2>Lo que no ofrecemos</h2><ul><li>Vigilancia humana las 24 horas ni urgencias garantizadas.</li><li>Emitir certificados oficiales. Te preparamos para la ISO y los firma una entidad acreditada.</li><li>Dominios a nuestro nombre.</li><li>Comisiones ocultas por los programas que te recomendamos.</li></ul></div></section>
<section class="dos blanco"><h2>Dudas sobre dinero</h2><div>{faqs(GENERALES['Precio y pagos'])}</div></section>
{palabras(p, ' '.join(i['n'] + ' ' + i['hace'] + ' ' + i['fuera'] + ' ' + ' '.join(t['n'] + ' ' + t['que'] for t in i['otros']) for i in TARIFA.values()))}
{final(p, '¿No sabes qué marcar?', 'Cuéntanos qué te pasa y te decimos qué servicio es, cuánto cuesta y si te compensa.')}'''


escribe('precios/', 'Precios de páginas web, software y ciberseguridad', 'Tarifa completa de MOGA: webs por {s:Web de una página}, tiendas, SEO, programas y ciberseguridad. Qué se hace por cada precio y qué queda fuera.', precios, [migas(Pag('precios/'), [('Inicio', ''), ('Precios', 'precios/')])[1], ld_faq(GENERALES['Precio y pagos']), {'@type': 'OfferCatalog', 'name': 'Tarifa de MOGA Solutions', 'itemListElement': [oferta_ld(i, k) for g in GRUPOS.values() for i in g['filas'] for k in range(len(i['ops']))]}], prioridad=.9)


# ---------- Zonas ----------
def zonas(p):
    m, _ = migas(p, [('Inicio', ''), ('Zonas', 'zonas/')])
    return f'''<section class="p-hero blush">{m}<h1>Cerca, para poder ir a verlo</h1><p class="lead">Estamos en Seseña. En estos municipios podemos reunirnos en tu negocio, ver el problema delante y volver si hace falta. Elige el tuyo y te contamos qué hacemos allí. Si estás más lejos, trabajamos a distancia con toda España.</p>{vias(p)}<p class="nota-ej" style="margin-top:44px">Esquema de carreteras, no está a escala. Si tu pueblo no sale, pregúntanos: si nos pilla cerca, también vamos.</p></section>
<section class="mitades"><div class="vino"><h2>Mejor en persona</h2><p>En estos municipios podemos ir a tu negocio.</p><ul><li>Servicio técnico: ordenadores, wifi, redes y copias.</li><li>Ver la red y los equipos en una revisión de seguridad.</li><li>Formación para tu equipo.</li><li>La primera reunión, si prefieres vernos.</li></ul><p><a class="enlace" href="{p.a('zonas/ciberseguridad/')}">Ciberseguridad para empresas de la zona</a></p></div><div class="naranja"><h2>Desde cualquier sitio</h2><p>Esto lo hacemos igual para toda España.</p><ul><li>Páginas web y tiendas online.</li><li>Programas a medida, aplicaciones y automatizaciones.</li><li>Pruebas de seguridad de webs, aplicaciones y nube.</li><li>Preparación de la ISO 27001 y la ISO 42001.</li></ul></div></section>
<section class="dos blanco"><h2>Qué ganas con alguien de la zona</h2>{dl([('Vemos el problema delante', 'Cómo entra un pedido en el almacén o por qué no llega la wifi al fondo no se entiende en una videollamada.'), ('Conocemos a tu clientela', 'Sabemos que en Seseña se dice «El Quiñón» y que a mucha gente le pilla mejor Valdemoro que Toledo. Eso acaba en la web y Google lo agradece.'), ('Respuesta presencial', 'Para equipos, redes y arranques difíciles, vamos.'), ('Y si estás lejos', 'Trabajamos igual por videollamada. La mayor parte de una web o un programa se hace a distancia.')])}</section>
{final(p, '¿Quedamos en tu negocio?', 'Dinos en qué pueblo estás y qué necesitas.')}'''


escribe('zonas/', 'Diseño web en La Sagra y el sur de Madrid', 'Trabajamos en persona en Seseña, Valdemoro, Pinto, Getafe, Leganés, Fuenlabrada, Parla, Aranjuez, Illescas y pueblos de alrededor. Elige el tuyo.', zonas, [migas(Pag('zonas/'), [('Inicio', ''), ('Zonas', 'zonas/')])[1]])

for z in ZONAS.values():
    d, ruta = z['d'], f'zonas/{z["slug"]}/'

    def zona(p, z=z, d=d, ruta=ruta):
        m, _ = migas(p, [('Inicio', ''), ('Zonas', 'zonas/'), (z['nombre'], ruta)])
        x = d['X']
        foto, busca, neg, que = FOTO_ZONA[z['slug']]
        return f'''<section class="z-hero t-{foto.split('-')[0]}"><img src="{p.r(ancha(foto))}" width="1600" height="1000" alt="" fetchpriority="high"><div>{m}<h1>{esc(uno(d, 'H'))}</h1><p class="lead">{esc(uno(d, 'L'))}</p><div class="acc"><a class="boton" href="{p.a('contacto/')}">Pedir presupuesto</a><a class="enlace" href="{p.a('servicios/')}">Todos los servicios</a></div></div>
<div class="z-busca" aria-hidden="true"><span class="senal">{esc(z['nombre'])}</span><p class="caja-z"><svg viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6"/></svg><span>{esc(busca)}</span></p><p class="res-z"><b>{esc(neg)}</b><span>{esc(que)}</span>{'' if z['slug'] == 'ciberseguridad' else '<span>Abierto ahora</span>'}</p></div></section>
<section class="razones blanco" style="--k:{len(x)}">{''.join(f'<div><h2>{esc(a)}</h2><p>{esc(b)}</p></div>' for a, b in x)}</section>
<section class="sigue vino"><h2>{"Por dónde empezar" if z["slug"] == "ciberseguridad" else "Lo que más encaja en " + esc(z["nombre"])}</h2><ul>{''.join(f'<li><a href="{p.a("servicios/" + a + "/")}"><b>{esc(SERVICIOS[a]["nombre"])}</b><span>{esc(b)}</span></a></li>' for a, b in d['S'])}</ul></section>
<section class="dos blush"><h2>Preguntas {'de empresas de la zona' if z['slug'] == 'ciberseguridad' else 'desde ' + esc(z['nombre'])}</h2><div>{faqs(d['Q'] + [GENERALES['Precio y pagos'][0]])}</div></section>
<section class="cerca blanco"><h2>También cerca</h2>{pueblos(p, [r.strip() for r in uno(d, 'R').split(',')])}</section>
{final(p, '¿Empezamos por el chequeo gratis?' if z['slug'] == 'ciberseguridad' else f'¿Tienes un negocio en {z["nombre"]}?', 'Cuéntanos qué haces y qué te gustaría que funcionara mejor. La primera conversación es gratis.', foto=foto)}'''

    ld = {'@type': 'Service', 'name': 'Ciberseguridad para empresas' if z['slug'] == 'ciberseguridad' else f'Diseño web y soluciones digitales en {z["nombre"]}', 'provider': {'@id': ID('negocio')}, 'description': uno(d, 'L'), 'url': f'{BASE}/{ruta}', 'areaServed': [{'@type': 'City', 'name': n, 'containedInPlace': {'@type': 'AdministrativeArea', 'name': z['prov']}} for n in z['muni']]}
    escribe(ruta, uno(d, 'T'), uno(d, 'D'), zona, [migas(Pag(ruta), [('Inicio', ''), ('Zonas', 'zonas/'), (z['nombre'], ruta)])[1], ld, ld_faq(d['Q'])], clara=True)


# ---------- Guías ----------
# Cada guía lleva la escena de su servicio, salvo las que repetirían
FOTO_GUIA = {'comparar-presupuestos-web': 'crm'}


def guias(p):
    m, _ = migas(p, [('Inicio', ''), ('Guías', 'guias/')])
    return f'''<section class="p-hero granate">{m}<h1>Guías para decidir con criterio</h1><p class="lead">Lo que le contaríamos a un amigo antes de contratar una web, cambiar de proveedor o automatizar algo. Puedes usarlas con nosotros o con quien quieras.</p></section>
<section class="blanco"><ul class="lista con-foto" style="margin-top:0">{''.join(f'<li><a href="{p.a("guias/" + g["slug"] + "/")}"><img src="{p.r("img/s-" + FOTO_GUIA.get(g["slug"], g["serv"]) + ".webp")}" width="700" height="700" alt="" loading="lazy" decoding="async"><b>{esc(uno(g["d"], "T"))}</b><span>{esc(uno(g["d"], "D"))}</span></a></li>' for g in GUIAS.values())}</ul></section>
{final(p, '¿Te ha quedado una duda?', 'Escríbela tal cual. Si la pregunta es buena, acabará en una guía.')}'''


escribe('guias/', 'Guías de webs, seguridad y automatización', 'Guías prácticas y sin tecnicismos: cuánto cuesta una web, comparar presupuestos, dominio y correo, Google Maps, automatización y seguridad para pymes.', guias, [migas(Pag('guias/'), [('Inicio', ''), ('Guías', 'guias/')])[1]], clara=True)


def cuerpo_guia(lineas):
    s, enlista = '', False
    for l in lineas:
        if l.startswith('- '):
            if not enlista: s += '<ul>'; enlista = True
            s += f'<li>{esc(l[2:])}</li>'; continue
        if enlista: s += '</ul>'; enlista = False
        if l.startswith('## '): s += f'<h2 id="{ancla_de(l[3:])}">{esc(l[3:])}</h2>'
        elif l.strip(): s += f'<p>{esc(l)}</p>'
    return s + ('</ul>' if enlista else '')


for g in GUIAS.values():
    d, ruta = g['d'], f'guias/{g["slug"]}/'

    def guia(p, g=g, d=d, ruta=ruta):
        m, _ = migas(p, [('Inicio', ''), ('Guías', 'guias/'), (uno(d, 'T'), ruta)])
        s = SERVICIOS[g['serv']]
        lista = list(GUIAS.values()); n = lista.index(g); otras = [lista[(n + k) % len(lista)] for k in (1, 2, 3)]
        return f'''<article><section class="g-hero blush"><div>{m}<h1>{esc(uno(d, 'T'))}</h1><p class="lead">{esc(uno(d, 'L'))}</p></div>{escena(p, FOTO_GUIA.get(g['slug'], g['serv']), 'ancha', ' fetchpriority="high"')}</section>
<section class="blanco guia"><nav class="sumario" aria-labelledby="sum"><b id="sum">En esta guía</b><ol>{''.join(f'<li><a href="#{ancla_de(l[3:])}">{esc(l[3:])}</a></li>' for l in g['cuerpo'] if l.startswith('## '))}</ol></nav><div class="texto">{cuerpo_guia(g['cuerpo'])}<div class="firma"><p>Escrito por MOGA. <a href="{p.a('quienes-somos/')}">Quiénes somos</a>.<br>Si quieres que lo hagamos nosotros, mira <a href="{p.a('servicios/' + s['slug'] + '/')}">{esc(s['nombre'])}</a>.</p></div></div></section></article>
<section class="sigue blush"><h2>Otras guías</h2><ul>{''.join(f'<li><a href="{p.a("guias/" + o["slug"] + "/")}"><b>{esc(uno(o["d"], "T"))}</b><span>{esc(uno(o["d"], "D"))}</span></a></li>' for o in otras)}</ul></section>
{final(p, '¿Lo aplicamos a tu caso?', 'Cuéntanos en qué punto estás y te decimos por dónde empezaríamos.', s['slug'], FOTO_GUIA.get(g['slug'], s['slug']))}'''

    escribe(ruta, uno(d, 'T'), uno(d, 'D'), guia, [migas(Pag(ruta), [('Inicio', ''), ('Guías', 'guias/'), (uno(d, 'T'), ruta)])[1], {'@type': 'Article', 'headline': uno(d, 'T'), 'description': uno(d, 'D'), 'author': {'@id': ID('negocio')}, 'publisher': {'@id': ID('negocio')}, 'datePublished': HOY, 'dateModified': HOY, 'inLanguage': 'es', 'image': f'{BASE}/og/guias-{g["slug"]}.jpg', 'mainEntityOfPage': f'{BASE}/{ruta}'}], tipo='article')


# ---------- Preguntas y contacto ----------
def preguntas(p):
    m, _ = migas(p, [('Inicio', ''), ('Preguntas frecuentes', 'preguntas/')])
    col = ['blanco', 'blush', 'blanco', 'blush']
    return f'''<section class="p-hero naranja">{m}<h1>Preguntas que nos harías en un café</h1><p class="lead">Las generales están aquí. Las de cada servicio, en su página: <a href="{p.a('servicios/')}">elige el tuyo</a>.</p></section>''' + ''.join(f'<section class="dos {c}"><h2>{esc(t)}</h2><div>{faqs(l)}</div></section>' for (t, l), c in zip(GENERALES.items(), col)) + final(p, '¿La tuya no está?', 'Escríbela y te contesta una persona.')


escribe('preguntas/', 'Preguntas frecuentes', 'Precios, pagos, plazos, cambios, propiedad del código y datos: respuestas claras antes de contratar a MOGA Solutions.', preguntas, [migas(Pag('preguntas/'), [('Inicio', ''), ('Preguntas frecuentes', 'preguntas/')])[1], ld_faq([q for l in GENERALES.values() for q in l])])


def contacto(p):
    m, _ = migas(p, [('Inicio', ''), ('Contacto', 'contacto/')])
    return f'''<section class="p-hero contacto naranja">{m}<h1>¿Qué te gustaría que funcionara mejor?</h1><p class="lead">Con dos líneas basta para empezar: a qué te dedicas y qué te está dando problemas.</p>{formulario(p)}<script type="application/json" id="tarifa">{json.dumps({i['id']: datos_t(i) for i in TARIFA.values()}, ensure_ascii=False, separators=(',', ':'))}</script></section>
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
