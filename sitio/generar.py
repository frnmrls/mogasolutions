#!/usr/bin/env python3
"""Genera la web de MOGA Solutions.

    python3 sitio/generar.py            → web/      lista para publicar
    python3 sitio/generar.py --vista X  → X/        enlaces con index.html, para abrirla sin servidor
"""
import html, json, re, shutil, sys, unicodedata
from datetime import date
from pathlib import Path

AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI))
import config as C

VISTA = '--vista' in sys.argv
SALIDA = Path(sys.argv[sys.argv.index('--vista') + 1]) if VISTA else AQUI.parent / 'web'
BASE = C.DOMINIO or 'https://mogasolutions.example'
INDEXAR = bool(C.DOMINIO) and C.INDEXAR
# Cabeceras que añade el alojamiento (fichero _headers de Cloudflare)
CABECERAS = '''/*
  Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://api.web3forms.com; manifest-src 'self'; form-action 'self' https://api.web3forms.com; base-uri 'none'; frame-ancestors 'none'; upgrade-insecure-requests
  Strict-Transport-Security: max-age=31536000
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()
'''
HOY = date.today().isoformat()
esc = html.escape
paginas = []

FAMILIAS = [
    ('webs', 'Webs y tiendas', 'blush'),
    ('google', 'Que te encuentren', 'naranja'),
    ('software', 'Programas y aplicaciones', 'granate'),
    ('automatizar', 'Menos trabajo a mano', 'rosa'),
    ('seguridad', 'Seguridad y soporte', 'oscuro'),
]
COLOR = {f: c for f, _, c in FAMILIAS}
CLASE_MOCK = {'web': 'm-web', 'tienda': 'm-tienda'}


# ---------- Tarifa ----------
def ancla_de(t):
    t = unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


GRUPOS, TARIFA = {}, {}
IMPORTE = re.compile(r'(\d[\d.]*) €')


def euros(n):
    e, d = f'{n:.2f}'.split('.')
    return re.sub(r'\B(?=(\d{3})+$)', '.', e) + ('' if d == '00' else ',' + d) + ' €'


def iva(t):
    """El mismo importe con IVA: «190 € y 29 €/mes» → «229,90 € y 35,09 €/mes»."""
    return IMPORTE.sub(lambda m: euros(int(m[1].replace('.', '')) * 121 / 100), t)


def con_iva(t):
    """Añade el precio con IVA detrás de cada importe de una frase."""
    return re.sub(r'\d[\d.]* €(/\w+)?', lambda m: f'{m[0]} ({iva(IMPORTE.search(m[0])[0])} con IVA)', t)


# Lo que se paga a otras empresas: importes orientativos
TERCEROS = {}
for t in re.split(r'^# ', (AQUI / 'contenido' / 'terceros.txt').read_text(), flags=re.M)[2:]:
    cab, *ls = t.strip().split('\n')
    k, n, a, b, cada = [x.strip() for x in cab.split('|')]
    d = dict(x.split(': ', 1) for x in ls)
    TERCEROS[k] = dict(id=k, n=n, a=int(a), b=int(b), cada=cada, que=d['Q'], cuanto=d.get('E') or (f'Entre {a} y {b} € {cada}' if a != b else f'Unos {a} € {cada}'))


def lee_tarifa(txt):
    for l in txt.split('\n## ')[1:]:
        cab, *fichas = re.split(r'\n# ', l.strip())
        gid, gnom = [x.strip() for x in cab.split('|')]
        GRUPOS[gid] = dict(id=gid, nombre=gnom, filas=[])
        for f in fichas:
            n, *ls = f.strip().split('\n')
            assert n not in TARIFA, n
            d = {}
            for x in ls:
                k, _, v = x.partition(': '); d.setdefault(k, []).append(v.strip())
            ops = []
            for v in d['precio']:
                tipo, precio, *et = [x.strip() for x in v.split('|')]
                assert tipo in ('desde', 'cerrado', 'mes') and (precio == 'Gratis' or IMPORTE.search(precio)), v
                o = dict(tipo=tipo, precio=precio, et=et[0] if et else '', uno=0, mes=0)
                for m in IMPORTE.finditer(precio):
                    c, resto = int(m[1].replace('.', '')), precio[m.end():]
                    if resto.startswith('/mes'): o['mes'] += c
                    elif not resto.startswith('/hora'): o['uno'] += c * (4 if resto.startswith('/equipo') else 1)
                k = 5 if 'por ordenador' in precio else 1
                o['mes'] *= k; o['alta'] = d.get('alta', [''])[0]
                if o['alta']: o['uno'] += int(IMPORTE.search(o['alta'])[1].replace('.', '')) * k
                ops.append(o)
            TARIFA[n] = dict(id=ancla_de(n), n=n, ops=ops, hace=d['hace'][0], fuera=d['fuera'][0], suma=[tuple(y.strip() for y in x.split('|')) for x in d.get('suma', [])], luego=d.get('luego', [''])[0], otros=[TERCEROS[x.strip()] for x in d.get('otros', [''])[0].split(',') if x.strip()], slugs=[x.strip() for x in d['en'][0].split(',')], lleva=d.get('lleva', [''])[0], g=gid, mas='mas' in d, grupo=d.get('grupo', [''])[0])
            GRUPOS[gid]['filas'].append(TARIFA[n])


def ficha(n):
    """Por su nombre o por cómo empieza, si no hay otra igual."""
    if n in TARIFA: return TARIFA[n]
    v = [i for k, i in TARIFA.items() if k.startswith(n)]
    assert len(v) == 1, n
    return v[0]


lee_tarifa((AQUI / 'tarifa.txt').read_text())
for i in TARIFA.values():
    suma = 0
    for x in i['lleva'].split(' + ') if i['lleva'] else []:
        k, _, n = x.rpartition(' x ')
        o = ficha(n)['ops'][0]
        suma += int(k or 1) * (o['uno'] + o['mes'])
    i['suelto'] = suma
PACKS = GRUPOS.pop('packs')['filas']
CUANTOS = {'todo': sum(len(g['filas']) for g in GRUPOS.values())}


def habla(precio):
    """«190 € y 29 €/mes» → «190 € una vez y 29 €/mes», para que nadie pague dos veces lo primero."""
    return precio.replace(' € y ', ' € una vez y ')


def precio_txt(o):
    return ('desde ' if o['tipo'] == 'desde' else '') + habla(o['precio']) + (f' ({habla(iva(o["precio"]))} con IVA)' if '€' in o['precio'] else '') + (f', más {o["alta"]} ({iva(o["alta"].replace("desde ", ""))} con IVA) una sola vez, al empezar' if o['alta'] else '')


def con_precios(t):
    """{p:Servicio} y {s:Servicio}, precio con y sin IVA; {n:todo}, número de servicios."""
    def pon(m):
        n, _, k = m[2].partition('/')
        o = ficha(n)['ops'][int(k or 1) - 1]
        x = precio_txt(o) if m[1] == 'p' else ('desde ' if o['tipo'] == 'desde' else '') + o['precio']
        return x[0].upper() + x[1:] if re.search(r'(^|[.?:] )$', t[:m.start()]) else x
    return re.sub(r'\{n:(\w+)\}', lambda m: str(CUANTOS[m[1]]), re.sub(r'\{([ps]):([^}]+)\}', pon, t))


# ---------- Contenido ----------
def bloques(fichero):
    for trozo in re.split(r'^# ', con_precios((AQUI / 'contenido' / fichero).read_text()), flags=re.M)[1:]:
        cab, _, cuerpo = trozo.partition('\n')
        yield [x.strip() for x in cab.split('|')], cuerpo.strip().split('\n')


def campos(lineas):
    d = {}
    for l in lineas:
        k, _, v = l.partition(': ')
        d.setdefault(k, []).append([p.strip() for p in v.split(' :: ')])
    return d


def uno(d, k): return d[k][0][0]


SERVICIOS = {}
for f in ('servicios-1.txt', 'servicios-2.txt', 'servicios-3.txt', 'servicios-4.txt'):
    for (slug, nombre, fam, mock), l in bloques(f):
        d = campos(l)
        SERVICIOS[slug] = dict(slug=slug, nombre=nombre, fam=fam, mock=mock, d=d, corto=uno(d, 'C'))
SERVICIOS['servicio-tecnico'] = SERVICIOS.pop('servicio-tecnico')  # al final de su grupo

# Las necesidades ordenan el menú, la portada, la página de servicios y el formulario
NECESIDADES = []
for (nid, corto, titulo, foto), l in bloques('necesidades.txt'):
    d = campos(l)
    lista = lambda k: [SERVICIOS[x.strip()] for x in d.get(k, [['']])[0][0].split(',') if x.strip()]
    NECESIDADES.append(dict(id=nid, corto=corto, titulo=titulo, foto=foto, lead=uno(d, 'L'), senales=[x[0] for x in d['S']], empieza=ficha(d['M'][0][0]), porque=d['M'][0][1], suyos=lista('P'), otros=lista('O')))
NEC = {s['slug']: n for n in NECESIDADES for s in n['suyos'] + n['otros']}
assert set(NEC) == set(SERVICIOS), set(SERVICIOS) - set(NEC)

ZONAS = {}
for (slug, nombre, prov, via), l in bloques('zonas.txt'):
    ZONAS[slug] = dict(slug=slug, nombre=nombre, prov=prov, via=via, d=campos(l))
    # P: municipios de la página, si son varios. V: páginas antiguas que ahora llevan a esta
    ZONAS[slug]['muni'] = [x.strip() for x in ZONAS[slug]['d'].get('P', [[nombre]])[0][0].split(',')]
    ZONAS[slug]['antes'] = [x.strip() for x in ZONAS[slug]['d'].get('V', [['']])[0][0].split(',') if x.strip()]

GUIAS = {}
for (slug, serv), l in bloques('guias.txt'):
    corte = next(i for i, x in enumerate(l) if x.startswith('## '))
    GUIAS[slug] = dict(slug=slug, serv=serv, d=campos(l[:corte]), cuerpo=l[corte:])

GLOSARIO = [(cab[0], re.compile('|'.join(cab[1:])), l[0]) for cab, l in list(bloques('glosario.txt'))[1:]]
EJEMPLOS = []
for (eid, titulo), l in list(bloques('ejemplos.txt'))[1:]:
    d = campos(l)
    par = lambda x: [y.strip() for y in (x[0] + '|').split('|')[:2]]
    lineas, una, mes_a, mes_12 = [], 0, 0, 0
    mes_12 += sum(ficha(x[0])['ops'][0]['uno'] for x in d.get('Y', []))
    for n, meses in map(par, d['S']):
        i = ficha(n); o = i['ops'][0]; m = int(meses or 0)
        assert bool(o['mes']) == bool(m), n
        una += o['uno']; mes_a += o['mes'] * m; mes_12 += o['mes'] * 12
        lineas.append((i, o, m))
    otros = [(TERCEROS[k], int(c)) for k, c in map(par, d.get('O', []))]
    por = lambda t, c: c * (12 if t['cada'].startswith('al mes') else 1)
    ra, rb = sum(t['a'] * por(t, c) for t, c in otros), sum(t['b'] * por(t, c) for t, c in otros)
    EJEMPLOS.append(dict(id=eid, titulo=titulo, lead=uno(d, 'L'), lineas=lineas, una=una, cuotas=mes_a, despues=mes_12, otros=[(t, c, t['a'] * por(t, c), t['b'] * por(t, c)) for t, c in otros], ra=ra, rb=rb, notas=[x[0] for x in d['A']]))

CASOS = []
for (titulo, *_), l in list(bloques('casos.txt'))[1:]:
    d = campos(l)
    n, _, k = uno(d, 'S').partition('/')
    i = ficha(n); mas = []
    for x in d['M']:
        a, _, k2 = x[0].partition('|')
        (s,) = [s for s in i['suma'] if s[0].startswith(a.strip())]
        mas.append((s[0], int(IMPORTE.search(s[1])[1].replace('.', '')), int(k2)))
    CASOS.append(dict(titulo=titulo, i=i, o=i['ops'][int(k) - 1], mas=mas, notas=[x[0] for x in d.get('A', [])]))

MOCKS = {p.stem: p.read_text() for p in (AQUI / 'pantallas').glob('*.html')}
NEGOCIOS = json.loads((AQUI / 'negocios.json').read_text())


# ---------- Utilidades ----------
class Pag:
    """Una página: sabe su ruta y escribe enlaces relativos."""
    def __init__(self, ruta): self.ruta = ruta; self.sube = '../' * ruta.count('/')
    def a(self, destino, ancla=''):
        fin = 'index.html' if VISTA else ''
        return (self.sube + destino + fin or './') + (f'#{ancla}' if ancla else '')
    def r(self, fichero): return self.sube + fichero


def mock(nombre, solo=False, vivo=False, extra=''):
    quieto = '' if vivo else ' aria-hidden="true" inert'
    return f'<div class="mock {CLASE_MOCK.get(nombre, "")} {extra}"{" data-solo" if solo else ""}{quieto}>{MOCKS[nombre]}</div>'


def faqs(lista):
    return ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in lista)


def ld_faq(lista):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in lista]}


def migas(p, pasos):
    li = ''.join(f'<li><a href="{p.a(r)}">{esc(n)}</a></li>' for n, r in pasos[:-1]) + f'<li aria-current="page">{esc(pasos[-1][0])}</li>'
    ld = {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': f'{BASE}/{r}'} for i, (n, r) in enumerate(pasos)]}
    return f'<nav aria-label="Estás en"><ol class="miga">{li}</ol></nav>', ld


ID = lambda x: f'{BASE}/#{x}'
AREAS = [{'@type': 'City', 'name': m} for z in ZONAS.values() for m in z['muni']] + [{'@type': 'Country', 'name': 'España'}]


def negocio(ruta):
    n = {'@type': 'ProfessionalService', '@id': ID('negocio'), 'name': 'MOGA Solutions', 'url': BASE + '/', 'image': f'{BASE}/og/inicio.jpg',
         'logo': f'{BASE}/icono-512.png', 'description': 'Estudio de Seseña (Toledo) que hace páginas web, tiendas online, aplicaciones, software a medida, automatizaciones y ciberseguridad para negocios.',
         'address': {'@type': 'PostalAddress', 'addressLocality': 'Seseña', 'addressRegion': 'Toledo', 'addressCountry': 'ES'},
         'areaServed': AREAS, 'knowsLanguage': 'es',
         'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Servicios', 'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['nombre'], 'url': f'{BASE}/servicios/{s["slug"]}/'}} for s in SERVICIOS.values()]}}
    if ruta == 'quienes-somos/': n['founder'] = {'@id': ID('francisco')}
    if C.CORREO: n['email'] = C.CORREO
    if C.TELEFONO: n['telephone'] = C.TELEFONO
    if C.FICHA_GOOGLE: n['hasMap'] = C.FICHA_GOOGLE
    return n


def persona():
    d = {'@type': 'Person', '@id': ID('francisco'), 'name': 'Francisco Morales', 'url': f'{BASE}/quienes-somos/',
         'jobTitle': ['Ingeniero de seguridad en la nube', 'Desarrollador web'], 'worksFor': {'@id': ID('negocio')},
         'knowsAbout': ['Desarrollo web', 'Ciberseguridad', 'Seguridad en AWS', 'Automatización', 'SEO local'],
         'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'name': n, 'recognizedBy': {'@type': 'Organization', 'name': o}} for n, o in (('AWS Certified Security – Specialty', 'Amazon Web Services'), ('HashiCorp Certified: Terraform Associate', 'HashiCorp'))]}
    if C.LINKEDIN: d['sameAs'] = [C.LINKEDIN]
    return d


NAV = [('Precios', 'precios/'), ('Cómo trabajamos', 'como-trabajamos/'), ('Quiénes somos', 'quienes-somos/')]


def escribe(ruta, titulo, desc, cuerpo, ld=(), tipo='website', clara=False, indexar=True, og=None, extra_body='', fichero=None, prioridad=.7):
    p = Pag(ruta)
    if fichero == '404.html' and not VISTA: p.sube = '/'  # se sirve desde cualquier dirección que no exista
    if callable(cuerpo): cuerpo = cuerpo(p)
    cuerpo = re.sub(r'(\d) €', '\\1\u00a0€', cuerpo)
    cuerpo = re.sub(r'ISO (\d{5})', 'ISO\u00a0\\1', cuerpo)
    url = f'{BASE}/{ruta}'
    og = og or (ruta.strip('/').replace('/', '-') or 'inicio')
    t = titulo if 'MOGA' in titulo else f'{titulo} | MOGA'
    grafo = [{'@type': 'WebSite', '@id': ID('web'), 'url': BASE + '/', 'name': 'MOGA Solutions', 'inLanguage': 'es', 'publisher': {'@id': ID('negocio')}},
             negocio(ruta), *([persona()] if ruta == 'quienes-somos/' else []), {'@type': 'WebPage', '@id': url + '#pagina', 'url': url, 'name': t, 'description': desc, 'inLanguage': 'es', 'isPartOf': {'@id': ID('web')}, 'dateModified': HOY}, *ld]
    ac = lambda r: ' aria-current="page"' if ruta == r else ''
    serv = lambda s: f'<a href="{p.a("servicios/" + s["slug"] + "/")}">{esc(s["nombre"])}</a>'
    mega = ''.join(f'<div><a class="m-n" href="{p.a("servicios/", n["id"])}">{esc(n["titulo"])}</a>{"".join(map(serv, n["suyos"]))}</div>' for n in NECESIDADES[:6]) + f'<p>¿Algo no funciona? {serv(SERVICIOS["servicio-tecnico"])}</p>'
    contacto = ''.join(x for x in (f'<a href="mailto:{C.CORREO}">{C.CORREO}</a>' if C.CORREO else '', f'<a href="https://wa.me/{C.WHATSAPP}">WhatsApp</a>' if C.WHATSAPP else '', f'<a href="tel:{C.TELEFONO.replace(" ", "")}">{C.TELEFONO}</a>' if C.TELEFONO else ''))
    vista = f'<meta name="claude:search" content="{esc(BUSCA)}">\n' if VISTA and ruta == '' else ''
    fin = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{esc(t)}</title>
{vista}<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{'index, follow, max-image-preview:large' if indexar and INDEXAR else 'noindex, follow'}">
<link rel="canonical" href="{url}">
<meta name="author" content="MOGA Solutions">
<meta property="og:type" content="{tipo}"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="MOGA Solutions">
<meta property="og:title" content="{esc(titulo)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og/{og}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(titulo)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2b0713">
<link rel="icon" href="{p.r('favicon.svg')}" type="image/svg+xml"><link rel="apple-touch-icon" href="{p.r('icono-180.png')}"><link rel="manifest" href="{p.r('manifest.webmanifest')}">
<link rel="preload" href="{p.r('fonts/mona-sans-latin-wdth-normal.woff2')}" as="font" type="font/woff2" crossorigin>
{f'<link rel="preload" href="{p.r("img/cafeteria-a.webp")}" as="image">' if 'class="viaje"' in cuerpo else ''}
<link rel="stylesheet" href="{p.r('css/web.css')}">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': grafo}, ensure_ascii=False).replace('</', '<\\/')}</script>
</head>
<body data-correo="{C.CORREO}" data-whatsapp="{C.WHATSAPP}"{extra_body}>
<a class="salta" href="#contenido">Ir al contenido</a>
<header class="cab{' clara' if clara else ''}"{' style="--hc:var(--blush)"' if clara else ''}><a class="logo" href="{p.a('')}">MOGA</a>
<nav id="menu" aria-label="Principal"><div class="con-mega"><a href="{p.a('servicios/')}"{ac('servicios/')}>Servicios</a><div class="mega">{mega}</div></div>{''.join(f'<a href="{p.a(r)}"{ac(r)}>{n}</a>' for n, r in NAV)}</nav>
<a class="boton" href="{p.a('contacto/')}">Hablemos</a><button class="abre" type="button" aria-expanded="false" aria-controls="menu">Menú</button></header>
<main id="contenido">
{cuerpo}
</main>
<footer><div class="gigante" aria-hidden="true">MOGA</div>
<div class="pie"><div><b>MOGA Solutions</b><p>Webs, programas y seguridad para negocios. Desde Seseña, para La Sagra, el sur de Madrid y toda España.</p>{contacto}</div>
<div><b>Servicios</b>{''.join(f'<a href="{p.a("servicios/", n["id"])}">{esc(n["corto"])}</a>' for n in NECESIDADES)}</div>
<div class="p-zonas"><b>Zonas</b><div class="dos-c">{''.join(f'<a href="{p.a("zonas/" + z["slug"] + "/")}">{z["nombre"]}</a>' for z in ZONAS.values())}<a href="{p.a('zonas/')}">Ver el mapa</a></div></div>
<div><b>MOGA</b><a href="{p.a('quienes-somos/')}">Quiénes somos</a><a href="{p.a('como-trabajamos/')}">Cómo trabajamos</a><a href="{p.a('precios/')}">Precios</a><a href="{p.a('preguntas/')}">Preguntas frecuentes</a><a href="{p.a('guias/')}">Guías</a><a href="{p.a('contacto/')}">Contacto</a></div></div>
<div class="legal"><span>© {date.today().year} MOGA Solutions</span><a href="{p.a('aviso-legal/')}">Aviso legal</a><a href="{p.a('privacidad/')}">Privacidad</a><a href="{p.a('cookies/')}">Cookies</a></div></footer>
{BARRA(p) if 'data-t="' in cuerpo else ''}<script src="{p.r('js/web.js')}" defer></script>
{f'<script src="{p.r("js/tarifa.js")}" defer></script>' if 'data-t="' in cuerpo or 'id="tarifa"' in cuerpo else ''}
{f'<script src="{p.r("js/portada.js")}" defer></script>' if 'class="viaje"' in cuerpo else ''}
</body>
</html>
'''
    destino = SALIDA / (fichero or ruta + 'index.html')
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(fin)
    paginas.append(dict(ruta=ruta, titulo=titulo, desc=desc, indexar=indexar, og=og, prioridad=prioridad))


# Foto de cada zona, con la búsqueda que haría un vecino: (foto, búsqueda, negocio inventado, qué es)
FOTO_ZONA = {
    'sesena': ('cafeteria-c', 'desayunar en seseña', 'Café Lucera', 'Cafetería, a 300 metros'),
    'illescas': ('taller-a', 'taller de furgonetas illescas', 'Taller Vega', 'Taller para empresas y flotas'),
    'borox-esquivias-yeles': ('reformas-b', 'reformar cocina esquivias', 'Reformas Alba', 'Oficio con base en casa'),
    'yuncos': ('taller-c', 'taller mecánico yuncos', 'Taller Vega', 'Taller mecánico'),
    'leganes': ('cafeteria-b', 'cafetería en zarzaquemada', 'Café Lucera', 'Cafetería de barrio'),
    'fuenlabrada': ('tienda-a', 'jarrones al por mayor fuenlabrada', 'Casa Tinaja', 'Cerámica para tiendas y particulares'),
    'grinon-cubas-torrejon': ('reformas-a', 'reformas en griñón', 'Reformas Alba', 'Empresa de reformas'),
    'san-martin-de-la-vega': ('cafeteria-a', 'comer en san martín de la vega', 'Café Lucera', 'Cafetería con terraza'),
    'ocana': ('tienda-b', 'cerámica hecha a mano ocaña', 'Casa Tinaja', 'Taller y tienda de cerámica'),
    'valdemoro': ('reformas-a', 'reformas de pisos valdemoro', 'Reformas Alba', 'Empresa de reformas'),
    'ciempozuelos': ('tienda-c', 'cerámica ciempozuelos', 'Casa Tinaja', 'Tienda y taller de cerámica'),
    'aranjuez': ('cafeteria-a', 'desayunar en aranjuez', 'Café Lucera', 'Cafetería con terraza'),
    'pinto': ('taller-c', 'cambiar neumáticos pinto', 'Taller Vega', 'Taller mecánico'),
    'getafe': ('taller-b', 'taller mecánico getafe', 'Taller Vega', 'Taller mecánico'),
    'parla': ('reformas-c', 'reformas de baños parla', 'Reformas Alba', 'Empresa de reformas'),
}
CIERRES = ['cafeteria-c', 'tienda-b', 'taller-b', 'reformas-b', 'cafeteria-b', 'tienda-c', 'taller-c', 'reformas-c']


def ancha(f): return f'img/{f}.webp' if f.endswith('-a') else f'img/{f}-ancha.webp'


# Escena propia de cada servicio (img/s-<servicio>-alta|ancha.webp): color oscuro de su fondo y qué se ve
ESCENA = {
    'paginas-web': ('#0a231b', 'Portátil con la web de una cafetería, una taza y un lápiz'),
    'tiendas-online': ('#07173a', 'Móvil con un jarrón a la venta, cajas para enviar y un datáfono'),
    'wordpress': ('#3a2502', 'Portátil con el editor de una web junto a piezas de construcción'),
    'mantenimiento-web': ('#451402', 'Portátil con la lista de tareas de una web, una llave y un destornillador'),
    'diseno-de-marca': ('#3a2502', 'Tarjetas con un logotipo, muestras de color y un lápiz'),
    'dominios-correo-hosting': ('#07173a', 'Buzón rojo con cartas y una arroba'),
    'seo': ('#451402', 'Lupa sobre los resultados de un buscador'),
    'google-maps': ('#0a2a1c', 'Maqueta de un barrio con la chincheta de un negocio'),
    'software-a-medida': ('#2b0610', 'Pantalla con las órdenes de trabajo de un taller'),
    'crm': ('#451402', 'Fichero de madera con la ficha de un cliente'),
    'aplicaciones-moviles': ('#3a0a16', 'Dos móviles con una aplicación de avisos y partes de trabajo'),
    'saas': ('#4a1c0c', 'Pantalla con el panel de un programa por suscripción y un móvil'),
    'automatizaciones': ('#07173a', 'Engranajes que mueven una carta y un paquete'),
    'inteligencia-artificial': ('#06231a', 'Móvil con una conversación y dos bocadillos'),
    'transformacion-digital': ('#3a2502', 'Archivadores y papeles junto a una tableta con los pedidos'),
    'ciberseguridad': ('#2b0610', 'Escudo con un candado delante'),
    'servicio-tecnico': ('#0a2b27', 'Ordenador abierto y dos destornilladores'),
    'seguridad-web': ('#451402', 'Ventana de un navegador con un candado delante'),
    'seguridad-empresa': ('#3a2502', 'Caja fuerte azul y un juego de llaves'),
    'formacion-phishing': ('#04222d', 'Anzuelo que engancha un sobre'),
    'pentesting': ('#210a17', 'Portátil con una prueba de seguridad, un candado abierto y ganzúas'),
    'seguridad-nube-aws': ('#062538', 'Nube sobre un servidor protegido con un candado'),
    'normas-seguridad': ('#06231a', 'Portapapeles con un plan de cinco pasos y un extintor'),
    'defensa-proactiva': ('#062538', 'Un negocio pequeño protegido bajo una campana de cristal'),
    'iso-27001': ('#1b2130', 'Archivadores de la ISO 27001, un sello y la lista de controles'),
    'iso-42001': ('#451402', 'Procesador de inteligencia artificial y la lista de usos de una empresa'),
}
# Cierre de las páginas que no son de un servicio ni de un pueblo
CIERRE_PAG = {'servicios/': 'software-a-medida', 'precios/': 'crm', 'como-trabajamos/': 'paginas-web', 'guias/': 'dominios-correo-hosting', 'preguntas/': 'inteligencia-artificial'}


def escena(p, slug, movil, cerca='', alt=True):
    """Vertical en pantallas anchas y apaisada en móvil, o al revés."""
    f = lambda c: p.r(f'img/s-{slug}-{c}.webp')
    grande, w, h = ('alta', 1200, 1400) if movil == 'ancha' else ('ancha', 1600, 1000)
    return f'<picture><source media="(max-width:860px)" srcset="{f(movil)}"><img src="{f(grande)}" width="{w}" height="{h}" alt="{esc(ESCENA[slug][1]) if alt else ""}"{cerca or ' loading="lazy" decoding="async"'}></picture>'


def final(p, h, texto, ancla='', foto=None):
    if not foto and p.ruta in CIERRE_PAG: foto = CIERRE_PAG[p.ruta]
    if foto in ESCENA:
        return f'''<section class="final con-e" style="--c:{ESCENA[foto][0]}">{escena(p, foto, 'alta', alt=False)}<div><h2>{esc(h)}</h2><p>{esc(texto)}</p><a class="boton" href="{p.a('contacto/', ancla)}">Contar mi caso</a></div></section>'''
    f = foto or CIERRES[sum(map(ord, p.ruta)) % len(CIERRES)]
    return f'''<section class="final t-{f.split('-')[0]}"><img src="{p.r(ancha(f))}" width="1600" height="1000" alt="" loading="lazy" decoding="async"><div><h2>{esc(h)}</h2><p>{esc(texto)}</p><a class="boton" href="{p.a('contacto/', ancla)}">Contar mi caso</a></div></section>'''


def formulario(p):
    """Dos pasos. Con WEB3FORMS vacío no se envía nada: enseña el mensaje para copiarlo."""
    ops = ''.join(f'<label><input type="checkbox" name="servicio" data-s="{" ".join([n["id"]] + [s["slug"] for s in n["suyos"] + n["otros"]])}" value="{esc(n["corto"])}"><span>{esc(n["corto"])}</span></label>' for n in NECESIDADES) + '<label><input type="checkbox" name="servicio" value="No lo tengo claro"><span>No lo tengo claro</span></label>'
    envio = f' action="https://api.web3forms.com/submit" method="post"' if C.WEB3FORMS else ''
    clave = f'<input type="hidden" name="access_key" value="{esc(C.WEB3FORMS)}"><input type="hidden" name="subject" value="Consulta desde la web de MOGA"><input type="hidden" name="from_name" value="Web de MOGA Solutions">' if C.WEB3FORMS else ''
    wa = f'<a class="enlace" href="https://wa.me/{C.WHATSAPP}">Prefiero WhatsApp</a>' if C.WHATSAPP else ''
    return f'''<form id="formulario" novalidate{envio}>{clave}<label class="trampa" aria-hidden="true">No rellenes esto<input type="checkbox" name="botcheck" tabindex="-1"></label>
<ol class="marcha" aria-hidden="true"><li class="on">Qué necesitas</li><li>Cómo te contestamos</li></ol>
<div class="tf-pide" hidden></div>
<div class="paso" data-paso="1" role="group" aria-labelledby="t-p1"><h2 id="t-p1" tabindex="-1">¿En qué te ayudamos?</h2><fieldset><legend>Marca lo que quieras, o nada si no lo tienes claro.</legend><div class="opciones">{ops}</div></fieldset>
<div class="campos"><label for="mensaje">Cuéntanos qué pasa<textarea id="mensaje" name="message" rows="5" placeholder="Tengo una tienda en Valdemoro y vendo por Instagram, pero se me pierden pedidos." aria-describedby="e-mensaje"></textarea></label><p class="error" id="e-mensaje"></p></div>
<div class="envio solo-js"><button class="boton" type="button" id="seguir">Seguir</button><span>Paso 1 de 2</span></div></div>
<div class="paso" data-paso="2" role="group" aria-labelledby="t-p2"><h2 id="t-p2" tabindex="-1">¿Cómo te contestamos?</h2>
<div class="campos dos-col"><label for="nombre">Tu nombre<input id="nombre" name="name" autocomplete="name" required aria-describedby="e-nombre"></label><label for="negocio">Tu negocio, si tiene nombre<input id="negocio" name="negocio" autocomplete="organization"></label><label for="correo">Tu correo<input id="correo" name="email" type="email" autocomplete="email" required aria-describedby="e-correo"></label><label for="telefono">Tu teléfono, si prefieres que te llamemos<input id="telefono" name="telefono" type="tel" autocomplete="tel"></label></div>
<p class="error" id="e-nombre"></p><p class="error" id="e-correo"></p>
<label class="acepto"><input type="checkbox" id="acepto" name="acepta_privacidad" value="sí" required aria-describedby="e-acepto"><span>He leído la <a href="{p.a('privacidad/')}">política de privacidad</a> y quiero que me contestéis.</span></label><p class="error" id="e-acepto"></p>
<div class="envio"><button class="boton" type="submit">Enviar</button><button class="enlace solo-js" type="button" id="volver">Volver</button>{wa}</div></div>
<p id="aviso" role="status"></p>
<div class="hecho" hidden><h2 tabindex="-1"></h2><p></p><pre></pre><button class="boton" type="button" id="copiar">Copiar mensaje</button></div></form>'''


def pueblos(p, slugs=None):
    return '<ul class="pueblos">' + ''.join(f'<li><a href="{p.a("zonas/" + z + "/")}">{ZONAS[z]["nombre"]}</a></li>' for z in slugs or ZONAS) + '</ul>'


def vias(p, h='h3'):
    def linea(nombre, paradas, cl=''):
        li = ''.join(f'<a href="{p.a("zonas/" + z + "/")}"{" class=casa" if z == "sesena" else ""}>{ZONAS[z]["nombre"]}<small>{t}</small></a>' for z, t in paradas)
        return f'<div class="via{cl}" style="--k:{len(paradas)}"><b>{nombre}</b>{li}</div>'
    return '<div class="vias">' + linea('A-4', [('getafe', 'Industria y tecnología'), ('pinto', 'Empresas de servicio'), ('valdemoro', 'Clínicas y academias'), ('sesena', 'Estamos aquí'), ('aranjuez', 'Hostelería y turismo'), ('ocana', 'Comercio y bodegas')]) + linea('Sur de Madrid', [('leganes', 'Barrios y empresas'), ('fuenlabrada', 'Mayoristas y naves'), ('parla', 'Comercio de barrio'), ('grinon-cubas-torrejon', 'Servicios a domicilio'), ('ciempozuelos', 'Comercio y huerta'), ('san-martin-de-la-vega', 'Hostelería y visitas')], ' sur') + linea('CM-4010 y La Sagra', [('sesena', 'Estamos aquí'), ('borox-esquivias-yeles', 'Oficios y casas rurales'), ('illescas', 'Industria y logística'), ('yuncos', 'Talleres y comercio')], ' cm') + '</div>'


exec(con_precios((AQUI / 'paginas.py').read_text()))

# ---------- Ficheros comunes ----------
E = AQUI / 'estatico'
for sub in ('js', 'fonts', 'img', 'og'):
    if (E / sub).exists(): shutil.copytree(E / sub, SALIDA / sub, dirs_exist_ok=True)
for f in E.glob('*.*'): shutil.copy(f, SALIDA / f.name)
(SALIDA / 'css').mkdir(parents=True, exist_ok=True)
css = (E / 'css/estilos.css').read_text() + (E / 'css/pantallas.css').read_text() + (E / 'css/portada.css').read_text() + (E / 'css/tarifa.css').read_text()
(SALIDA / 'css/web.css').write_text(css)

if not VISTA:
    idx = [x for x in paginas if x['indexar']]
    (SALIDA / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{BASE}/{x["ruta"]}</loc><lastmod>{HOY}</lastmod></url>\n' for x in idx) + '</urlset>\n')
    (SALIDA / 'robots.txt').write_text('User-agent: *\nAllow: /\n' + (f'\nSitemap: {BASE}/sitemap.xml\n' if INDEXAR else ''))  # sin indexar, los buscadores tienen que poder entrar para leer el noindex
    (SALIDA / '_headers').write_text(CABECERAS + ('' if INDEXAR else '  X-Robots-Tag: noindex\n'))
    # Direcciones antiguas: Cloudflare las lleva a la página nueva
    (SALIDA / '_redirects').write_text(''.join(f'/zonas/{a}{b} /zonas/{z["slug"]}/ 301\n' for z in ZONAS.values() for a in z['antes'] for b in ('', '/')))
    (SALIDA / 'llms.txt').write_text('# MOGA Solutions\n\n> Estudio de Seseña (Toledo) que hace páginas web, tiendas online, aplicaciones, software a medida, automatizaciones y ciberseguridad para negocios. Lo dirige un ingeniero de seguridad en la nube.\n\nTrabaja en persona en Seseña, La Sagra y el sur de Madrid, y a distancia en toda España.\n\n' +
        '## Servicios\n' + ''.join(f'- [{s["nombre"]}]({BASE}/servicios/{s["slug"]}/): {uno(s["d"], "L")}\n' for s in SERVICIOS.values()) +
        '\n## Zonas\n' + ''.join(f'- [{z["nombre"]}]({BASE}/zonas/{z["slug"]}/): {uno(z["d"], "D")}\n' for z in ZONAS.values()) +
        '\n## Guías\n' + ''.join(f'- [{uno(g["d"], "T")}]({BASE}/guias/{g["slug"]}/): {uno(g["d"], "D")}\n' for g in GUIAS.values()))
print(len(paginas), 'páginas en', SALIDA)
if C.DOMINIO and not INDEXAR: print('INDEXAR está en False: la web pide a los buscadores que no la muestren')
if not C.DOMINIO: print('Falta DOMINIO en config.py: la web sale con noindex y direcciones de ejemplo')
(AQUI / '.paginas.json').write_text(json.dumps(paginas, ensure_ascii=False))
