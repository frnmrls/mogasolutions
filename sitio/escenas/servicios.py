"""Una escena propia por servicio. Las pantallas salen de pantallas.js.
Uso: python servicios.py <carpeta de pantallas> <slug> <alta|ancha> <salida.png> <ancho> <alto> <muestras>"""
from base import *
from pathlib import Path

TX, slug, cam, sal, W, H, N = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], *map(int, sys.argv[5:8])
FUENTE = bpy.data.fonts.load(str(TX / 'mona.ttf'))
A90 = pi / 2


# ---------- piezas ----------
def grupo(objs, p=(0, 0, 0), rot=(0, 0, 0), e=1):
    g = bpy.data.objects.new('g', None); C.objects.link(g)
    for o in objs:
        if o.parent is None: o.parent = g
    g.location = p; g.rotation_euler = rot; g.scale = (e,) * 3
    return g


def redondo(w, h, r, x=0, y=0, n=10):
    q = []
    for cx, cy, a in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        q += [(x + cx + r * cos(radians(a + 90 * i / n)), y + cy + r * sin(radians(a + 90 * i / n))) for i in range(n + 1)]
    return q


def circulo(r, x=0, y=0, n=64): return [(x + r * cos(2 * pi * i / n), y + r * sin(2 * pi * i / n)) for i in range(n)]


def forma(contornos, d, m, b=.02, z=0):
    """Contornos planos en XY (el primero relleno, los demás huecos) con grosor d desde z."""
    c = bpy.data.curves.new('f', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; b = min(b, d * .49)
    c.extrude = d / 2 - b; c.bevel_depth = b; c.bevel_resolution = 4; c.offset = -b
    for q in contornos:
        s = c.splines.new('POLY'); s.points.add(len(q) - 1); s.use_cyclic_u = True
        for a, (x, y) in zip(s.points, q): a.co = (x, y, 0, 1)
    o = bpy.data.objects.new('f', c); C.objects.link(o); o.data.materials.append(m); o.location = (0, 0, z + d / 2)
    return o


def losa(w, h, d, r, m, x=0, y=0, z=0, b=.02): return forma([redondo(w, h, r, x, y)], d, m, b, z)


def imagen(f, luz=0, rug=.75):
    m = bpy.data.materials.new('i'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']
    t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(str(TX / f'{f}.png')); t.extension = 'EXTEND'
    b.inputs['Roughness'].default_value = rug
    if luz:
        b.inputs['Base Color'].default_value = (.01, .01, .01, 1); b.inputs['Roughness'].default_value = .22
        l.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = luz
    else: l.new(t.outputs[0], b.inputs['Base Color'])
    return m


def cara(w, h, r, m, x=0, y=0, z=0):
    q = redondo(w, h, max(r, .001)); d = bpy.data.meshes.new('c'); d.from_pydata([(a, b, 0) for a, b in q], [], [tuple(range(len(q)))])
    uv = d.uv_layers.new(); 
    for i, (a, b) in enumerate(q): uv.data[i].uv = (a / w + .5, b / h + .5)
    o = bpy.data.objects.new('c', d); C.objects.link(o); o.data.materials.append(m); o.location = (x, y, z); return o


def texto(t, tam, m, d=.06, p=(0, 0, 0), rot=(A90, 0, 0)):
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.font = FUENTE; c.size = tam; c.extrude = d / 2; c.bevel_depth = .008; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    o = bpy.data.objects.new('t', c); C.objects.link(o); o.data.materials.append(m); o.location = p; o.rotation_euler = rot; return o


def cil(r, h, m, p=(0, 0, 0), rot=(0, 0, 0), b=.015):
    o = torno([(0, 0), (r - b, 0), (r, b), (r, h - b), (r - b, h), (0, h)], m, p, 64, 0); o.rotation_euler = rot
    return o


def luego(o, p, rot=(0, 0, 0)):
    o.location = p; o.rotation_euler = rot; return o


def bola(r, m, p):
    k = 24; return torno([(r * sin(pi * i / k), -r * cos(pi * i / k)) for i in range(k + 1)], m, p, 48, 0)


def portatil(img, p, giro=0, e=1, inc=14, luz=1.05):
    al, ne = mat('#c4c6cc', .32, .85), mat('#17181c', .5)
    O = [losa(2.1, 1.42, .075, .1, al, b=.025), losa(1.86, .66, .012, .03, mat('#a9abb2', .4, .8), y=.22, z=.068, b=.004)]
    for f in range(5):
        k = 13 - (f == 4) * 6
        for i in range(k): 
            an = 1.8 / k; O.append(caja((-.9 + an * (i + .5), .47 - f * .124, .088), (an - .02, .104, .018), ne, .006))
    O.append(losa(.72, .42, .01, .04, mat('#b4b6bd', .3, .8), y=-.4, z=.07, b=.003))
    tapa = grupo([losa(2.1, 1.38, .045, .09, al, y=.69), losa(2.04, 1.32, .006, .07, ne, y=.69, z=.043, b=.002), cara(1.95, 1.219, .03, imagen(img, luz), y=.7, z=.053)], (0, .7, .06), (radians(90 - inc), 0, 0))
    O.append(tapa); g = grupo(O[:-1], p, (0, 0, giro), e); tapa.parent = g; return g


def movil(img, p, rot=(A90, 0, 0), e=1, color='#17181c', luz=1.05):
    return grupo([losa(.78, 1.56, .085, .125, mat(color, .25, .6, coat=.6), b=.03), losa(.745, 1.525, .004, .11, mat('#050506', .15), z=.0835, b=.001), cara(.69, 1.439, .085, imagen(img, luz), z=.0895), losa(.2, .05, .003, .024, mat('#050506', .3), y=.66, z=.09, b=.001)], p, rot, e)


def pantalla(img, p, giro=0, w=2.6, h=1.625, luz=1.05):
    al = mat('#c4c6cc', .32, .85)
    return grupo([grupo([losa(w + .1, h + .1, .09, .07, mat('#17181c', .35), b=.03), cara(w, h, .02, imagen(img, luz), z=.092)], (0, 0, .62 + h / 2), (A90 - .06, 0, 0)),
                  caja((0, .14, .42), (.34, .05, .84), al, .015), luego(losa(.95, .6, .035, .08, al, b=.012), (0, .12, 0))], p, (0, 0, giro))


def tableta(img, p, rot, w=1.9, h=1.368): return grupo([losa(w + .16, h + .16, .075, .12, mat('#17181c', .3, .5), b=.028), cara(w, h, .03, imagen(img, 1.05), z=.077)], p, rot)


def papel(img, w, h, p, rot, tabla=None):
    O = [losa(w, h, .012, .012, mat('#fffaf0', .85), b=.003), cara(w - .004, h - .004, .012, imagen(img), z=.0135)]
    return grupo(O, p, rot)


def candado(p, giro=0, e=1, cuerpo='#f2b20f', abierto=0, rot=None):
    m, ac, os = mat(cuerpo, .24, .15, coat=.8), mat('#d3d6dc', .16, 1), mat('#241316', .5)
    k = .58
    O = [luego(losa(1.16, .95, .46, .2, m, b=.07), (0, .23, .475), (A90, 0, 0)), luego(losa(.86, .65, .02, .14, mat(cuerpo, .32, .1, coat=.4), b=.008), (0, -.225, .475), (A90, 0, 0)),
         cil(.105, .03, os, (0, -.232, .54), (A90, 0, 0), .004), luego(losa(.085, .27, .03, .03, os, b=.004), (0, -.232, .4), (A90, 0, 0))]
    x = .34; z = .9 + abierto * .27
    pts = [(-x, 0, z - .12), (-x, 0, z + .22)] + [(-x * cos(pi * i / 14), 0, z + .22 + x * sin(pi * i / 14)) for i in range(1, 14)] + [(x, 0, z + .22), (x, 0, z - (.05 if abierto else .12))]
    a = tubo(pts, .085, ac, tipo='POLY'); O.append(a)
    return grupo(O, p, rot or (0, 0, giro), e)


def lupa(p, rot, e=1, color='#5b0f27'):
    ac, mg = mat('#d3d6dc', .15, 1), mat(color, .3, coat=.8)
    aro = [(.5 + .055 * cos(2 * pi * i / 20), .075 * sin(2 * pi * i / 20)) for i in range(21)]
    v = bpy.data.materials.new('v'); v.use_nodes = True; n, l = v.node_tree.nodes, v.node_tree.links
    x, t, g = n.new('ShaderNodeMixShader'), n.new('ShaderNodeBsdfTransparent'), n.new('ShaderNodeBsdfGlossy'); x.inputs[0].default_value = .07; g.inputs['Roughness'].default_value = .03
    l.new(t.outputs[0], x.inputs[1]); l.new(g.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs[0])
    vid = torno([(0, .035), (.25, .028), (.47, .006), (.47, -.006), (.25, -.028), (0, -.035)], v, sub=1)
    man = torno([(0, 0), (.05, 0), (.052, .14), (.085, .16), (.1, .3), (.105, .8), (.085, .95), (0, .97)], mg); man.location = (.54, 0, 0); man.rotation_euler = (0, A90, 0)
    return grupo([torno(aro, ac), vid, man], p, rot, e)


def sobre(p, rot, e=1, color='#fff3dd', sello='#d8401a', d=.07):
    m, o2 = mat(color, .8), mat(color, .8); w, h = 1.5, 1
    sol = forma([[(-w / 2 + .02, h / 2 - .01), (-.06, -.09), (0, -.12), (.06, -.09), (w / 2 - .02, h / 2 - .01)]], .02, o2, .006, d)
    ln = [tubo([(s * (w / 2 - .02), -h / 2 + .02, d + .002), (s * .12, .0, d + .002)], .006, mat('#d9c5a3', .9), tipo='POLY') for s in (-1, 1)]
    return grupo([losa(w, h, d, .035, m, b=.015), sol, *ln, luego(cil(.13, .035, mat(sello, .35, coat=.5)), (0, -.1, d + .012))], p, rot, e)


def engranaje(r, n, d, m, p, rot, hueco=.3):
    q = []
    for i in range(n):
        for u, k in ((0, .84), (.2, .84), (.3, 1.04), (.62, 1.04), (.72, .84)):
            a = 2 * pi * (i + u) / n; q.append((r * k * cos(a), r * k * sin(a)))
    H_ = [circulo(r * hueco * .55)] + [circulo(r * .15, r * .5 * cos(2 * pi * i / 5), r * .5 * sin(2 * pi * i / 5), 40) for i in range(5)] * (r > .55)
    return grupo([forma([q] + H_, d, m, .025)], p, rot)


def caja_carton(p, t, giro=0, et=False):
    m, ci = mat('#c08a55', .85, color2='#b27d49', esc_v=3, bump=.1, esc_b=30, estira=(1, 1, 8)), mat('#e5c48f', .35, coat=.4)
    x, y, z = t; O = [caja((0, 0, z / 2), t, m, .012), caja((0, 0, z / 2), (.16, y + .008, z + .008), ci, .003)]
    if et: O += [cara(x * .42, x * .42 * .622, .005, imagen('etiqueta'), 0, 0, 0)]; O[-1].location = (x * .26, -y / 2 - .006, z * .52); O[-1].rotation_euler = (A90, 0, 0)
    return grupo(O, p, (0, 0, giro))


def archivador(img, p, color, giro=0, inc=0, e=1):
    m = mat(color, .45, coat=.25, bump=.05, esc_b=60); O = [caja((0, 0, .8), (.42, 1.15, 1.6), m, .02), caja((0, .03, .8), (.33, 1.13, 1.54), mat('#f3ede0', .9), .004)]
    c = cara(.3, 1.125 * .82, .015, imagen(img)); c.location = (0, -.578, 1.0); c.rotation_euler = (A90, 0, 0)
    o = torno([(.05, -.01), (.075, -.01), (.08, 0), (.075, .01), (.05, .01), (.05, -.01)], mat('#d3d6dc', .15, 1), seg=40); o.location = (0, -.58, .3); o.rotation_euler = (A90, 0, 0)
    return grupo(O + [c, o, luego(cil(.052, .004, mat('#1a1010', .9), b=.001), (0, -.575, .3), (A90, 0, 0))], p, (0, inc, giro), e)


def destornillador(p, rot, color='#d8401a', e=1):
    return grupo([torno([(0, 0), (.07, .01), (.1, .06), (.095, .2), (.105, .45), (.085, .58), (.05, .62), (.05, .66), (0, .66)], mat(color, .28, coat=.8)), cil(.026, .8, mat('#d3d6dc', .18, 1), (0, 0, .64)), caja((0, 0, 1.46), (.06, .014, .1), mat('#d3d6dc', .18, 1), .003)], p, rot, e)


def taza(p, color='#f2ece2', e=1, giro=0):
    m = mat(color, .2, coat=.7); O = [torno([(0, 0), (.2, 0), (.235, .025), (.25, .25), (.25, .5), (.24, .512), (.228, .5), (.225, .25), (.2, .05), (0, .04)], m), torno([(0, .43), (.228, .43)], mat('#3a1a0a', .1, coat=1), sub=0), tubo([(.24, 0, .4), (.39, 0, .4), (.42, 0, .27), (.37, 0, .13), (.24, 0, .12)], .03, m)]
    return grupo(O, p, (0, 0, giro), e)


def lapiz(p, rot, color='#f2b20f', e=1):
    k = lambda pf, m: torno(pf, m, seg=6, sub=0)
    O = [k([(0, 0), (.045, 0), (.045, 1.3)], mat(color, .35, coat=.6)), torno([(.045, 1.3), (.016, 1.47)], mat('#e8c190', .8), sub=0), torno([(.016, 1.47), (0, 1.52)], mat('#22202a', .5), sub=0), cil(.046, .1, mat('#d3d6dc', .2, 1), (0, 0, -.1)), cil(.042, .08, mat('#e98a7a', .7), (0, 0, -.18))]
    return grupo(O, p, rot, e)


def nube(p, m, e=1):
    v = []
    for x, y, z, r in ((0, 0, .52, .52), (-.55, .02, .36, .37), (.56, 0, .4, .41), (-.95, 0, .22, .23), (.98, 0, .24, .25), (.25, -.12, .32, .34), (-.25, -.14, .3, .32), (0, .1, .3, .32)): v.append(bola(r, m, (x, y, z)))
    c = caja((0, 0, .15), (1.9, .34, .28), m, .12); v.append(c)
    bpy.context.view_layer.update()
    for o in v: o.select_set(True)
    bpy.context.view_layer.objects.active = v[0]
    for o in v:
        bpy.context.view_layer.objects.active = o
        for w in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=w.name)
    bpy.context.view_layer.objects.active = v[0]; bpy.ops.object.join(); o = v[0]
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = .025; r.use_smooth_shade = True
    s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = 14
    return grupo([o], p, (0, 0, 0), e)


def estudio(color, suelo=None, sol_=(52, 6, 46), fuerza=5.4, relleno='#fff1e4', w=70, hueco=(3.8, 3.3), mov=(0, 1.15)):
    """Fondo de un solo color con la curva entre suelo y pared, y sol que entra por una ventana."""
    cielo('#fff0e6', .5)
    m = mat(suelo or color, .85, bump=.12, esc_b=16); P = [(-9, 0), (1.6, 0)] + [(1.6 + 1.1 * sin(A90 * i / 14), 1.1 - 1.1 * cos(A90 * i / 14)) for i in range(1, 15)] + [(2.7, 9)]
    v = [(x, y, z) for y, z in P for x in (-14, 14)]; malla(v, [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(len(P) - 1)], m)
    s = sol(sol_, fuerza, '#ffe6c4', 1); ventana(s, 8, hueco, .13, 2, 2, mov)
    area((-3.4, -3.6, 3.2), (0, 0, .6), 3, w, relleno)


def peana(p, t, color): return caja((p[0], p[1], p[2] + t[2] / 2), t, mat(color, .85, bump=.12, esc_b=20), .025)


# Cuánto se acerca la cámara vertical a cada escena
CERCA = dict(paginas_web=0.95, tiendas_online=1.25, wordpress=1.0, mantenimiento_web=0.98, diseno_de_marca=0.9, dominios_correo_hosting=0.98, seo=1.16, google_maps=1.06, software_a_medida=1.3, crm=1.3, aplicaciones_moviles=1.35, saas=1.12, automatizaciones=1.1, inteligencia_artificial=1.08, transformacion_digital=1.08, ciberseguridad=1.4, servicio_tecnico=1.0, seguridad_web=1.3, seguridad_empresa=1.28, formacion_phishing=1.1, pentesting=1.05, seguridad_nube_aws=1.25, normas_seguridad=1.25, iso_27001=1.06, iso_42001=1.08)


# Cuánto se corre la apaisada para que quepa todo a la derecha del texto
CORRE = dict(paginas_web=.9, wordpress=.85, mantenimiento_web=.75, diseno_de_marca=.4, dominios_correo_hosting=.95, seo=.25, saas=.5, automatizaciones=.25, inteligencia_artificial=.5, transformacion_digital=.5, seguridad_empresa=.3,
             formacion_phishing=.3, pentesting=.9, seguridad_web=.1, iso_27001=.5, iso_42001=.6, servicio_tecnico=.1, tiendas_online=.1, google_maps=.1)


def camaras(alta, ancha):
    p, a, mm = (alta if cam == 'alta' else ancha)[:3];
    if cam == 'ancha': d = CORRE.get(slug.replace('-', '_'), 0); mm, d = (mm * .84, d - .6) if d >= .4 else (mm, d); p, a = (p[0] + d, *p[1:]), (a[0] + d, *a[1:])
    mm *= CERCA.get(slug.replace('-', '_'), 1) if cam == 'alta' else 1; camara(p, a, mm, 7, a if cam == 'alta' else (0, 0, a[2]))


# ---------- una escena por servicio ----------
ROSA, TEJA, AZUL, VERDE, OCRE, CREMA, VINO = '#e9a08a', '#d9623c', '#1d4a9c', '#125140', '#e0a02c', '#ecdcc4', '#6d1730'


def paginas_web():
    estudio('#2f6b5c'); portatil('web', (0, 0, 0), .22); taza((1.42, -.5, 0), '#f2ece2', .95, -.5); lapiz((-1.2, -1.25, .046), (0, A90, .3), '#ff5a1f', .8)
    camaras(((-.2, -6.4, 2.5), (.1, .1, .62), 50), ((-.6, -5.6, 2.0), (-.95, 0, .72), 46))


def tiendas_online():
    estudio(AZUL); caja_carton((.3, .55, 0), (1.5, 1.1, .95), -.12, True); caja_carton((.2, .6, .95), (1.0, .8, .6), .16); caja_carton((-1.1, .7, 0), (.8, .8, .6), .25)
    movil('tienda', (-.55, -.62, .73), (radians(76), 0, .16), .95)
    blanco = mat('#f4efe8', .35, coat=.5); T = [losa(.62, 1.05, .16, .09, blanco, b=.04), losa(.52, .37, .01, .03, mat('#0a0a0c', .2), y=.28, z=.158), cara(.49, .327, .02, imagen('cobro', 1.1), y=.28, z=.17)]
    for i in range(12): T.append(losa(.13, .085, .03, .025, mat(('#d8401a', '#f2b20f', '#1f7a50')[i % 3] if i > 8 else '#cfc8c0', .5), x=-.17 + (i % 3) * .17, y=-.02 - (i // 3) * .125, z=.15, b=.01))
    grupo(T, (.75, -.75, .2), (radians(28), 0, -.25), 1)
    camaras(((.1, -6.8, 2.5), (0, .1, .78), 48), ((-.4, -6, 1.9), (-1.0, 0, .8), 46))


def wordpress():
    estudio('#e3a93a'); portatil('editor', (0, .1, 0), -.18)
    for (x, y, z, w, c, g) in ((1.42, -.35, 0, .62, '#1d3f8f', .1), (1.5, -.33, .3, .5, '#ff5a1f', -.15), (1.4, -.36, .6, .56, '#125140', .2), (-1.45, -.6, 0, .55, '#7d1c2a', .3), (-1.2, -1.0, 0, .4, '#f4efe8', -.2)):
        t = [caja((0, 0, .15), (w, .42, .3), mat(c, .3, coat=.6), .03)] + [cil(.075, .06, mat(c, .3, coat=.6), (dx * w * .27, dy * .1, .295)) for dx in (-1, 1) for dy in (-1, 1)]
        grupo(t, (x, y, z), (0, 0, g))
    camaras(((.3, -6.6, 2.4), (0, .05, .66), 48), ((.2, -5.8, 2.0), (-.95, 0, .74), 45))


def mantenimiento_web():
    estudio('#cf5227'); portatil('aldia', (-.1, .15, 0), .16)
    ac = mat('#d3d6dc', .18, 1); q = [(-.05, -.62), (.05, -.62), (.065, .5)] + [(.17 * cos(radians(a)), .64 + .17 * sin(radians(a))) for a in range(-40, 62, 12)] + [(.06, .62), (-.06, .62)] + [(.17 * cos(radians(a)), .64 + .17 * sin(radians(a))) for a in range(118, 221, 12)] + [(-.065, .5)]
    grupo([forma([q], .06, ac, .015), forma([circulo(.15, 0, -.68), circulo(.075, 0, -.68, 6)], .06, ac, .012)], (1.42, -.7, .01), (0, 0, -.5), 1.15)
    destornillador((-1.35, -1.1, .09), (A90, 0, 1.9), '#1d3f8f', .85)
    engranaje(.42, 12, .16, mat('#f2b20f', .3, coat=.7), (1.55, .5, .42), (A90, 0, -.35), .5)
    camaras(((-.3, -6.6, 2.7), (0, 0, .6), 48), ((-.4, -5.8, 2.1), (-.95, 0, .72), 45))


def diseno_de_marca():
    estudio('#e3a93a')
    def tar(i, p, rot): grupo([losa(1.35, .826, .022, .03, mat('#f6e7c9', .8), b=.004), cara(1.345, .821, .03, imagen(i), z=.0235)], p, rot)
    peana((-.1, .75, 0), (1.9, .8, .55), '#d8942a')
    tar('tarjeta', (-.12, .42, 1.0), (radians(80), 0, .1)); tar('tarjeta2', (.62, -.62, .02), (0, 0, -.3)); tar('tarjeta', (.5, -.75, .05), (0, 0, .12))
    for i, c in enumerate(('#125140', '#d8401a', '#f2b20f', '#1d3f8f', '#f6e7c9', '#7d1c2a')):
        o = losa(.3, 1.15, .012, .04, mat(c, .6), y=.5, b=.003); o2 = luego(o, (-1.15, -1.05, .02 + i * .014), (0, 0, radians(48 - i * 17)))
    lapiz((1.35, -.2, .046), (0, A90, 2.0), '#d8401a', .85)
    r = mat('#f4efe8', .5); grupo([cil(.23, .62, mat('#f6e7c9', .85), (0, 0, 0)), cil(.232, .2, mat('#125140', .6), (0, 0, .2))], (1.35, .75, 0))
    camaras(((.1, -5.4, 3.9), (0, -.1, .4), 48), ((-.4, -5.2, 3.1), (-.95, -.1, .45), 44))


def dominios_correo_hosting():
    estudio(AZUL)
    ro = mat('#e0481c', .3, coat=.7); ne = mat('#200b10', .9)
    q = [(-.55, 0), (.55, 0), (.55, .55)] + [(.55 * cos(pi * i / 24), .55 + .55 * sin(pi * i / 24)) for i in range(1, 24)] + [(-.55, .55)]
    q2 = [(x * .86, .07 + y * .88) for x, y in q]
    buz = [luego(forma([q, q2], 1.5, ro, .03), (0, 0, 0), (A90, 0, 0)), luego(forma([q], .05, ro, .015), (0, .72, 0), (A90, 0, 0)), luego(forma([q2], .02, ne, .002), (0, .6, 0), (A90, 0, 0))]
    grupo(buz, (0, .35, 1.0), (0, 0, -.42)); caja((0, .4, .5), (.24, .24, 1.0), mat('#f0e6d4', .7), .02)
    b = grupo([caja((0, 0, .3), (.05, .05, .6), mat('#f2b20f', .4), .01), caja((0, -.17, .52), (.05, .32, .2), mat('#f2b20f', .4), .01)], (.72, .3, 1.3), (0, 0, -.42))
    c, s = cos(-.42), sin(-.42); f = lambda x, y: (x * c - y * s, .35 + x * s + y * c)
    for i, (x, z, r) in enumerate(((-.05, 1.28, .05), (.06, 1.42, -.08))): sobre((*f(x, -.75), z), (radians(12), r, -.42 + A90 * 0), .55, ('#fff3dd', '#ffd98a')[i])
    sobre((-1.05, -.55, .02), (0, 0, .35), .8); sobre((.95, -.75, .5), (radians(74), 0, -.2), .95, '#fff3dd', '#125140')
    texto('@', 1.0, mat('#f2b20f', .3, coat=.6), .22, (-1.2, .55, .46), (A90, 0, .15))
    camaras(((-.4, -6.6, 2.2), (0, .1, 1.02), 46), ((-.8, -6.1, 1.8), (-1.05, 0, 1.02), 43))


def seo():
    estudio('#e4653a')
    grupo([losa(2.9, .56, .16, .27, mat('#fffaf4', .35, coat=.5), b=.05), cara(2.36, .4425, .01, imagen('buscar'), x=.0, z=.162)], (0, .15, 2.02), (A90, 0, .06))
    for i, (f, z, y, x) in enumerate((('res1', 1.27, .05, -.05), ('res2', .6, .35, .06))): grupo([losa(2.5, .66, .1, .06, mat('#fffaf4' if not i else '#e2d9d2', .5), b=.03), cara(2.4, .609, .03, imagen(f), z=.102)], (x, y, z), (A90, 0, .06))
    caja((0, .5, .12), (2.9, .5, .24), mat('#c74f27', .85), .02)
    for x in (-1.0, 1.0): caja((x, .55, 1.1), (.1, .08, 2.0), mat('#c74f27', .7), .01)
    lupa((.22, -.55, 1.24), (A90 + .08, radians(52), -.1), .92)
    camaras(((-.5, -7.2, 1.8), (.05, 0, 1.16), 47), ((-1.0, -6.6, 1.7), (-1.15, 0, 1.2), 44))


def google_maps():
    estudio('#2f7a63')
    b = grupo([losa(3, 3, .16, .12, mat('#f3e9d8', .7), b=.04), cara(2.92, 2.92, .1, imagen('mapa'), z=.162)], (0, 0, 0), (0, 0, .22))
    def pin(p, c, e): 
        q = [(.36 * cos(radians(a)), .36 * sin(radians(a))) for a in range(-28, 209, 8)] + [(0, -.82)]
        grupo([forma([q, circulo(.15)], .2, mat(c, .22, coat=.9), .05, -.1)], (p[0], p[1], p[2] + .82 * e), (A90, 0, .1), e)
    pin((.12, -.25, .18), '#e8401a', 1.25); pin((-.85, .6, .18), '#1d3f8f', .62); pin((.95, .75, .18), '#f2b20f', .62)
    def casa(x, y, w, d, h, c, t, g):
        v = [(-w / 2 - .02, -d / 2 - .02, 0), (w / 2 + .02, -d / 2 - .02, 0), (0, -d / 2 - .02, w * .42), (-w / 2 - .02, d / 2 + .02, 0), (w / 2 + .02, d / 2 + .02, 0), (0, d / 2 + .02, w * .42)]
        r = malla(v, [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], mat(t, .8), False); r.location = (0, 0, h)
        grupo([caja((0, 0, h / 2), (w, d, h), mat(c, .8), .008), r, caja((0, -d / 2, h * .32), (w * .2, .02, h * .62), mat('#5b3a26', .7), .003)], (x, y, .165), (0, 0, g))
    for a in ((-.95, -.45, .34, .3, .24, '#fff6e6', '#c4522c', .3), (-.45, -.95, .3, .3, .22, '#f6d9a8', '#a8431f', .1), (.85, -.75, .36, .32, .26, '#fff6e6', '#c4522c', .2), (1.0, .05, .3, .3, .3, '#f3c7b4', '#a8431f', .3), (-.2, .85, .36, .3, .24, '#fff6e6', '#c4522c', .2), (.45, 1.0, .3, .28, .3, '#f6d9a8', '#a8431f', .3), (-1.15, .1, .28, .28, .2, '#f3c7b4', '#c4522c', .2), (.35, -1.1, .28, .28, .2, '#fff6e6', '#a8431f', .2)): casa(*a)
    for x, y in ((-1.1, -.95), (-.7, -1.15), (.75, -1.2), (1.2, -.4), (-1.2, .95), (.65, .35), (-.55, .2)): cil(.02, .12, mat('#6b4630', .9), (x, y, .16)); bola(.1, mat('#3f7a45', .8, bump=.3), (x, y, .34))
    camaras(((-.2, -6.2, 4.0), (0, -.05, .55), 46), ((-.6, -5.8, 3.4), (-1.15, -.1, .55), 42))


def software_a_medida():
    estudio(VINO); pantalla('ordenes', (0, .45, 0), .1)
    ne = mat('#ece6e0', .5); T = [losa(1.75, .62, .06, .07, mat('#d8cfc8', .5), b=.02)]
    for f in range(4):
        for i in range(12): T.append(caja((-.77 + i * .14, .2 - f * .135, .075), (.12, .115, .04), mat('#ff5a1f', .4) if (f, i) in ((3, 11), (0, 0)) else ne, .01))
    grupo(T, (-.05, -.8, 0), (.05, 0, .1)); r = bola(.16, mat('#ece6e0', .35, coat=.4), (1.2, -.72, .06)); r.scale = (.8, 1.25, .6)
    camaras(((-.4, -7.2, 2.3), (0, .1, 1.0), 46), ((-.7, -6.4, 1.9), (-1.05, .1, 1.05), 43))


def crm():
    estudio('#b8452a'); m = mat('#c89562', .5, color2='#a87242', esc_v=2, var=1.2, estira=(1.5, 9, 9), bump=.08, esc_b=12)
    O = [caja((0, 0, .04), (1.9, 1.9, .08), m, .015), caja((0, -.93, .36), (1.9, .07, .72), m, .015), caja((0, .93, .46), (1.9, .07, .92), m, .015)] + [caja((s * .93, 0, .4), (.07, 1.9, .78), m, .015) for s in (-1, 1)]
    col = ('#f4ead6', '#f2b20f', '#f4ead6', '#1d3f8f', '#f4ead6', '#125140', '#f4ead6', '#ff5a1f', '#f4ead6', '#f4ead6')
    for i in range(20):
        c = col[i % 10]; al = 1.02 if c != '#f4ead6' else .92; x = (-.55, -.18, .2, .55)[i % 4]
        o = [luego(losa(1.7, al, .014, .03, mat(c, .75), b=.003), (0, 0, al / 2 + .08), (A90, 0, 0))]
        if c != '#f4ead6': o.append(luego(losa(.42, .2, .014, .03, mat(c, .75), b=.003), (x, 0, al + .13), (A90, 0, 0)))
        grupo(o, (0, -.45 + i * .066, 0), (-.13, 0, 0))
    grupo(O, (0, 0, 0))
    papel('ficha', 1.7, 1.08, (0, -.66, .98), (radians(80), .04, 0))
    camaras(((-1.5, -6.4, 3.0), (0, -.1, .8), 48), ((-1.6, -5.6, 2.5), (-1.0, 0, .85), 43))


def aplicaciones_moviles():
    estudio('#a83a4c'); peana((-.35, .45, 0), (1.5, 1.0, .42), '#94303f'); peana((.75, -.05, 0), (1.1, .9, .16), '#94303f')
    movil('app1', (-.42, .35, 1.32), (radians(82), 0, .2), 1.2); movil('app2', (.62, -.2, 1.13), (radians(82), 0, -.12), 1.28, '#e9e4dd')
    camaras(((.1, -6.8, 1.9), (.12, .1, 1.08), 46), ((-.3, -6.2, 1.7), (-1.05, 0, 1.08), 44))


def saas():
    estudio('#e2795a'); pantalla('panel', (-.05, .5, 0), .08); movil('tienda' if 0 else 'chat', (1.32, -.55, .72), (radians(78), 0, -.2), .92)
    for i, (c, h) in enumerate((('#1d3f8f', .22), ('#f2b20f', .38), ('#125140', .56), ('#5b0f27', .8))): caja((-1.35 + i * .27, -.72, h / 2), (.22, .22, h), mat(c, .3, coat=.6), .02)
    camaras(((-.2, -7.4, 2.2), (0, .1, 1.0), 46), ((-.6, -6.6, 1.9), (-1.0, .1, 1.05), 43))


def automatizaciones():
    estudio(AZUL); R = (A90, 0, .12)
    engranaje(.85, 16, .26, mat('#ff5a1f', .28, coat=.7), (-.45, .2, 1.05), R); engranaje(.52, 10, .26, mat('#f2b20f', .28, coat=.7), (.82, .355, 1.5), (A90, radians(12), .12)); engranaje(.4, 8, .26, mat('#f4efe8', .35, coat=.5), (.62, .33, .5), (A90, radians(20), .12))
    for x, z, y in ((-.45, 1.05, .2), (.82, 1.5, .355), (.62, .5, .33)): cil(.12, .7, mat('#d3d6dc', .16, 1), (x, y + .35, z), (A90, 0, .12))
    caja((.1, .85, 1.05), (2.9, .16, 2.1), mat('#163b7e', .7), .03)
    sobre((-1.1, -.75, .3), (radians(70), 0, .25), .6); caja_carton((1.2, -.6, 0), (.6, .5, .42), -.3)
    camaras(((-.5, -7, 2.0), (.1, .1, .98), 47), ((-.9, -6.4, 1.8), (-1.0, 0, 1.05), 44))


def inteligencia_artificial():
    estudio('#17604c'); movil('chat', (.0, .1, 1.12), (radians(83), 0, .1), 1.45)
    def bocadillo(w, h, c, p, g, lado, puntos):
        q = redondo(w, h, .2); q = [a for a in q]; cola = [(lado * (w / 2 - .42), -h / 2), (lado * (w / 2 - .12), -h / 2 - .26), (lado * (w / 2 - .16), -h / 2 + .06)]
        O = [forma([q], .2, mat(c, .3, coat=.7), .06), forma([cola if lado > 0 else cola[::-1]], .2, mat(c, .3, coat=.7), .04)]
        O += [bola(.075, mat(puntos, .3, coat=.6), ((i - 1) * .24, 0, .2)) for i in range(3)]; grupo(O, p, (A90, 0, g))
    bocadillo(1.15, .66, '#ff5a1f', (1.0, -.35, 1.75), -.2, 1, '#fff6e6'); bocadillo(1.0, .58, '#f6e7c9', (-1.05, -.25, .95), .25, -1, '#125140')
    peana((0, .2, 0), (1.5, .9, .08), '#125140')
    camaras(((-.2, -6.9, 1.9), (0, 0, 1.16), 46), ((-.6, -6.3, 1.7), (-1.1, 0, 1.18), 43))


def transformacion_digital():
    estudio('#e0a02c')
    for i, (f, c) in enumerate((('l1', '#d8401a'), ('l2', '#1d3f8f'), ('l3', '#125140'), ('l4', '#8a5a10'))): archivador(f, (-1.35 + i * .45, .6, 0), c, 0, .0)
    tableta('pedidos', (.72, -.35, .8), (radians(74), 0, -.16), 1.75, 1.26)
    caja((.75, -.1, .1), (1.0, .35, .2), mat('#c98a1a', .8), .02)
    for i in range(7): luego(losa(.95, 1.25, .012, .01, mat('#fffaf0', .85), b=.003), (-1.0 + random.uniform(-.03, .03), -.75, .002 + i * .014), (0, 0, random.uniform(-.12, .12) + .2))
    camaras(((-.2, -6.8, 2.3), (-.02, .05, .82), 46), ((-.5, -6.1, 2.0), (-1.05, 0, .88), 42))


def ciberseguridad():
    estudio(VINO)
    q = [(0, 1.2), (.35, 1.02), (.95, .9), (.93, .2), (.8, -.3), (.5, -.75), (0, -1.12), (-.5, -.75), (-.8, -.3), (-.93, .2), (-.95, .9), (-.35, 1.02)]
    def suave(q, n=8):
        r = []
        for i in range(len(q)):
            a, b, c, d = (Vector(q[(i + k) % len(q)]) for k in (-1, 0, 1, 2))
            for t in range(n): t /= n; r.append(tuple(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
        return r
    s = suave(q); grupo([forma([s], .26, mat('#e0481c', .26, coat=.8), .07), forma([[(x * .82, y * .82 + .01) for x, y in s]], .05, mat('#f4d9c6', .4, coat=.5), .015, .25)], (0, .55, 1.18), (A90 - .06, 0, .1), 1.05)
    candado((.02, -.25, .3), .1, .92); peana((0, -.1, 0), (1.7, 1.1, .3), '#5a1127')
    camaras(((-.5, -6.8, 1.9), (0, .1, 1.1), 48), ((-.9, -6.1, 1.8), (-1.05, 0, 1.1), 44))


def servicio_tecnico():
    estudio('#3f8f86', None); ne, ch = mat('#f1ece4', .4, coat=.4), mat('#8f929b', .35, .9)
    O = [caja((0, .55, 1.0), (1.9, .05, 2.0), ch, .01), caja((-.93, 0, 1.0), (.05, 1.1, 2.0), ne, .01), caja((.93, 0, 1.0), (.05, 1.1, 2.0), ne, .01), caja((0, 0, 1.98), (1.9, 1.1, .05), ne, .01), caja((0, 0, .03), (1.9, 1.1, .06), ne, .01), caja((.05, .5, 1.2), (1.35, .03, 1.3), mat('#125140', .4, coat=.4), .01), caja((0, .1, .26), (1.75, .8, .38), mat('#d9d2c8', .5), .02)]
    def vent(x, z, r, c):
        g = [cil(r + .04, .01, mat('#23303f', .6), (0, 0, -.09), b=.002), torno([(r, -.06), (r + .05, -.06), (r + .05, .06), (r, .06), (r, -.06)], ne, sub=0), cil(r * .3, .1, mat(c, .4, coat=.4), (0, 0, -.05))]
        for i in range(7):
            a = 2 * pi * i / 7; g.append(caja((r * .62 * cos(a), r * .62 * sin(a), 0), (r * .72, r * .4, .012), mat(c, .4, coat=.4), .005, (.5, 0, a)))
        O.append(grupo(g, (x, .32, z), (A90, 0, 0)))
    vent(-.2, 1.42, .27, '#ff5a1f')
    for i in range(4): O.append(caja((.28 + i * .11, .4, 1.42), (.05, .16, .72), mat(('#ff5a1f', '#1d3f8f')[i % 2], .35, coat=.5), .008))
    O.append(caja((0, .2, .82), (1.4, .5, .16), mat('#1d3f8f', .3, coat=.6), .03)); 
    for i in range(6): O.append(caja((-.5 + i * .2, .25, .92), (.08, .4, .05), ch, .008))
    O.append(tubo([(.6, .3, .45), (.75, .1, .7), (.72, .2, 1.1), (.62, .42, 1.3)], .028, mat('#f2b20f', .5))); O.append(tubo([(.5, .3, .45), (.66, .0, .75), (.6, .2, 1.15), (.52, .42, 1.62)], .028, mat('#d8401a', .5)))
    grupo(O, (0, .55, 0), (0, 0, .3))
    destornillador((-.95, -.75, .1), (A90, 0, -1.15), '#d8401a', 1); destornillador((.35, -1.05, .085), (A90, 0, -1.8), '#f2b20f', .8)
    for x, y in ((1.15, -.4), (1.3, -.62), (.98, -.65)): cil(.045, .03, ch, (x, y, 0)); cil(.022, .1, ch, (x, y, .02))
    camaras(((-.7, -7, 2.5), (0, .1, .92), 47), ((-1.0, -6.3, 2.0), (-1.05, 0, 1.0), 43))


def seguridad_web():
    estudio('#d1552b')
    grupo([losa(2.7, 1.95, .14, .1, mat('#fffaf4', .4, coat=.4), b=.04), cara(2.6, .2456, .03, imagen('barra'), y=.81, z=.143), losa(2.45, .75, .03, .04, mat('#1d3f8f', .5), y=.23, z=.13, b=.01)] + [losa(.75, .55, .03, .04, mat(c, .5), x=-.85 + i * .85, y=-.55, z=.13, b=.01) for i, c in enumerate(('#f2b20f', '#125140', '#ff8a5c'))], (0, .45, 1.2), (A90 - .05, 0, .1))
    candado((.72, -.45, 0), -.12, 1.0); peana((0, .5, 0), (2.4, .7, .22), '#bb4720')
    camaras(((-.3, -7, 1.9), (.05, .1, 1.05), 47), ((-.8, -6.3, 1.8), (-1.05, 0, 1.08), 44))


def seguridad_empresa():
    estudio('#e6b04a'); az, ac, os = mat('#1d4a9c', .35, .2, coat=.6, bump=.03, esc_b=60), mat('#d3d6dc', .16, 1), mat('#12336f', .5)
    O = [caja((0, 0, .98), (1.75, 1.4, 1.75), az, .07), luego(losa(1.42, 1.42, .1, .07, az, b=.03), (0, -.68, .98), (A90, 0, 0)), luego(losa(1.5, 1.5, .02, .08, os, b=.004), (0, -.69, .98), (A90, 0, 0))]
    O += [cil(.24, .1, ac, (.18, -.77, 1.18), (A90, 0, 0)), cil(.14, .14, mat('#1b1c20', .4, .4), (.18, -.8, 1.18), (A90, 0, 0))] + [caja((.18 + .2 * sin(2 * pi * i / 12), -.872, 1.18 + .2 * cos(2 * pi * i / 12)), (.012, .01, .045), os, 0, (0, 2 * pi * i / 12, 0)) for i in range(12)]
    O += [cil(.1, .12, ac, (.18, -.77, .68), (A90, 0, 0))]
    for i in range(3): a = 2 * pi * i / 3 + .3; O.append(tubo([(.18, -.87, .68), (.18 + .27 * cos(a), -.9, .68 + .27 * sin(a))], .028, ac, tipo='POLY')); O.append(bola(.045, mat('#e0481c', .3, coat=.8), (.18 + .28 * cos(a), -.9, .68 + .28 * sin(a))))
    O += [cil(.055, .3, ac, (-.74, -.75, z)) for z in (.5, 1.2)] + [caja((x, y, .05), (.25, .25, .1), mat('#1b1c20', .6), .02) for x in (-.6, .6) for y in (-.45, .45)]
    grupo(O, (0, .45, 0), (0, 0, .3))
    la = mat('#cf9f3a', .22, 1)
    def llave(p, g, k): grupo([forma([circulo(.2), circulo(.11)], .045, la, .012), forma([[(.17, -.04), (.8, -.04), (.8, -.15), (.72, -.15), (.72, -.09), (.66, -.09), (.66, -.17), (.58, -.17), (.58, -.04), (.8, .04), (.17, .04)][:1] + [(.55, -.04), (.55, -.16), (.63, -.16), (.63, -.09), (.69, -.09), (.69, -.15), (.77, -.15), (.77, -.04), (.82, 0), (.77, .04), (.17, .04)]], .045, la, .01)], p, (0, 0, g), k)
    llave((.55, -1.05, .01), -.5, .95); llave((.6, -1.1, .06), .15, .85); ar = torno([(.17 + .014 * cos(2 * pi * i / 12), .014 * sin(2 * pi * i / 12)) for i in range(13)], ac); luego(ar, (.42, -1.08, .06), (.1, .1, 0))
    camaras(((-.4, -6.6, 2.3), (.05, 0, .88), 47), ((-.8, -6.0, 1.9), (-1.0, 0, .95), 43))


def formacion_phishing():
    estudio('#2a6f8f'); ac = mat('#dfe2e8', .12, 1)
    J = [(0, 0, 3.6), (0, 0, 2.5), (0, 0, 1.5)] + [(.36 - .36 * cos(radians(a)), 0, 1.2 - .42 * sin(radians(a))) for a in range(0, 181, 15)] + [(.72, 0, 1.42)]
    J = [(x, y, z) for x, y, z in J if z < 2.6]
    grupo([tubo(J, .062, ac, tipo='POLY'), torno([(.062, 0), (.03, .16), (0, .26)], ac, (.72, 0, 1.4), sub=0), luego(forma([[(0, 0), (.16, -.2), (.045, -.19)]], .05, ac, .012), (.69, .025, 1.5), (A90, 0, 0)), torno([(.09 + .03 * cos(2 * pi * i / 12), .03 * sin(2 * pi * i / 12)) for i in range(13)], ac, (0, 0, 0))], (-.35, -.3, .1), (0, 0, .15), 1)
    luego([o for o in C.objects if o.type == 'MESH'][-1], (0, 0, 2.6), (A90, 0, 0)); tubo([(-.35, -.3, 2.8), (-.35, -.3, 6)], .01, mat('#f4efe8', .6), tipo='POLY')
    sobre((.16, -.12, .8), (radians(84), radians(-8), .1), 1.1, '#fff3dd', '#e0481c')
    for a in ((-1.25, .55, .02, .3), (1.25, .45, .02, -.25), (1.0, -.95, .02, .5), (-1.0, -.9, .02, -.35)): sobre(a[:3], (0, 0, a[3]), .62, '#f6e7c9', '#125140')
    camaras(((-.3, -6.9, 2.3), (.02, 0, 1.12), 47), ((-.8, -6.2, 2.0), (-1.05, 0, 1.2), 44))


def pentesting():
    estudio('#54203a', fuerza=6.5, w=120); portatil('consola', (-.15, .45, 0), .18, 1.05); candado((1.12, -.62, 0), -.35, .72, '#ff5a1f', 1)
    ac = mat('#d3d6dc', .18, 1)
    for i, (x, g) in enumerate(((-1.35, .35), (-1.12, .2), (-.9, .05))): grupo([losa(.09, .55, .03, .03, mat(('#f2b20f', '#1f7a50', '#ff5a1f')[i], .4, coat=.4), b=.01), tubo([(0, .27, .015), (0, .82, .015), ((-.03, .05, -.05)[i], .92, .015)], .013, ac, tipo='POLY')], (x, -1.1, .01), (0, 0, g))
    camaras(((-.3, -6.6, 2.5), (0, 0, .66), 47), ((-.5, -5.8, 2.0), (-1.0, 0, .75), 44))


def seguridad_nube_aws():
    estudio('#3d7fae'); nube((0, .25, 1.05), mat('#fbf6ee', .6, sub=.05), 1.12)
    ne = mat('#23303f', .4, .4)
    O = []
    for i in range(3):
        O += [caja((0, 0, .16 + i * .32), (1.7, 1.0, .28), ne, .03)] + [caja((-.65 + k * .1, -.505, .16 + i * .32), (.05, .02, .15), mat('#0f1720', .6), .004) for k in range(7)]
        for k, c in enumerate(('#4fd08a', '#4fd08a', '#f2b20f')): e = mat(c, .3); e.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = lin(c); e.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.6; O.append(luego(cil(.03, .02, e, b=.004), (.42 + k * .13, -.5, .16 + i * .32), (A90, 0, 0)))
    grupo(O, (0, .3, 0), (0, 0, .12)); candado((.12, -.62, 0), .1, .95, '#ff5a1f')
    camaras(((-.4, -6.8, 1.9), (0, .1, 1.08), 47), ((-.9, -6.2, 1.8), (-1.1, 0, 1.12), 43))


def normas_seguridad():
    estudio('#1a5f4d')
    tb = [losa(1.42, 1.95, .05, .07, mat('#a8683a', .5, color2='#8a5230', esc_v=3, var=1, estira=(6, 1, 1)), b=.012), losa(1.24, 1.736, .01, .01, mat('#fffaf0', .85), y=-.05, z=.05, b=.002), cara(1.235, 1.729, .01, imagen('plan'), y=-.05, z=.062), losa(.6, .16, .05, .04, mat('#d3d6dc', .16, 1), y=.88, z=.05), cil(.07, .3, mat('#d3d6dc', .16, 1), (-.15, .95, .1), (0, A90, 0))]
    grupo(tb, (-.38, .1, 1.0), (radians(80), 0, .14), 1.05); caja((-.38, .5, .1), (1.3, .25, .2), mat('#134a3c', .85), .02)
    ro, ne = mat('#d8291a', .22, coat=.9), mat('#1b1c20', .5)
    grupo([torno([(0, 0), (.27, 0), (.3, .03), (.3, 1.05), (.27, 1.2), (.15, 1.32), (.09, 1.36), (.09, 1.42), (0, 1.42)], ro), cil(.302, .42, mat('#fff3dd', .6), (0, 0, .42)), cil(.1, .12, mat('#d3d6dc', .18, 1), (0, 0, 1.4)), caja((.16, 0, 1.58), (.5, .08, .04), ne, .012, (0, -.18, 0)), caja((.16, 0, 1.5), (.42, .07, .035), ne, .012), tubo([(-.08, 0, 1.46), (-.36, -.02, 1.4), (-.44, -.05, .95), (-.4, -.08, .5)], .038, ne), torno([(.03, 0), (.045, .02), (.075, .3), (.06, .3), (.03, .05)], ne, (-.4, -.08, .22)), torno([(.035, 0), (.05, 0), (.05, .02), (.035, .02), (.035, 0)], mat('#f2b20f', .3, 1), (.02, -.09, 1.5))], (.98, -.1, 0), (0, 0, -.5), 1)
    camaras(((-.2, -6.9, 2.0), (.1, .1, .98), 47), ((-.6, -6.2, 1.8), (-1.0, 0, 1.0), 44))


def iso_27001():
    estudio('#dfe3ea', None); 
    for i, (f, c) in enumerate((('i1', '#1d3f8f'), ('i2', '#24509f'), ('i3', '#1d3f8f'), ('i4', '#24509f'))): archivador(f, (-1.3 + i * .46, .65, 0), c, 0, 0, 1.12)
    papel('controles', 1.15, 1.61, (.98, -.35, .84), (radians(77), 0, -.14)); caja((1.0, .0, .15), (.9, .3, .3), mat('#c9cfd9', .85), .02)
    ma = mat('#a8562c', .35, color2='#7d3a1a', esc_v=3, estira=(1, 1, 5), coat=.6); grupo([torno([(0, 0), (.24, 0), (.25, .03), (.25, .12), (.2, .16), (.08, .22), (.07, .42), (.14, .56), (.15, .66), (.09, .76), (0, .78)], ma), cil(.255, .035, mat('#d8401a', .6), (0, 0, -.02))], (-.55, -.85, .02), (0, 0, 0), .95)
    candado((-1.25, -.75, 0), .3, .5)
    camaras(((-.2, -6.9, 2.3), (.0, .05, .9), 47), ((-.6, -6.2, 2.0), (-1.05, 0, .95), 43))


def iso_42001():
    estudio('#d1552b'); os, la = mat('#20222a', .35, .3, coat=.4), mat('#e0b04a', .2, 1)
    O = [losa(1.5, 1.5, .16, .08, os, b=.03), losa(1.05, 1.05, .05, .05, mat('#2f323d', .25, .5, coat=.5), z=.15, b=.015)]
    for k in range(9):
        t = -.6 + k * .15
        for s in (-1, 1): O += [caja((t, s * .82, .06), (.06, .2, .05), la, .01), caja((s * .82, t, .06), (.2, .06, .05), la, .01)]
    O.append(texto('IA', .62, mat('#ff6a30', .35, coat=.4), .06, (0, -.02, .21), (0, 0, 0)))
    grupo(O, (-.5, .1, 1.0), (radians(76), 0, .2), 1.05); caja((-.5, .5, .12), (1.2, .4, .24), mat('#bb4720', .85), .02)
    papel('usos', 1.2, 1.68, (.98, -.3, .85), (radians(77), 0, -.18)); caja((.97, .05, .14), (.8, .3, .28), mat('#bb4720', .85), .02)
    lapiz((.35, -1.1, .046), (0, A90, .15), '#f2b20f', .7)
    camaras(((-.2, -6.9, 2.1), (.12, .05, .95), 47), ((-.6, -6.2, 1.9), (-1.0, 0, .98), 43))


def defensa_proactiva():
    estudio('#2b6fa3')
    pa, te, bl = mat('#fff3dd', .7), mat('#d8401a', .45, coat=.3), mat('#f4efe8', .5)
    O = [caja((0, 0, .5), (1.2, .85, 1.0), pa, .02), caja((0, 0, 1.03), (1.3, .95, .1), te, .02), caja((-.3, -.43, .36), (.3, .03, .68), mat('#125140', .4, coat=.4), .01), caja((.2, -.43, .46), (.5, .03, .46), mat('#8fc3e0', .12, coat=.8), .01), caja((.2, -.44, .2), (.56, .08, .06), te, .01), bola(.022, mat('#f2b20f', .2, 1), (-.2, -.46, .36))]
    for i in range(8): O.append(caja((-.525 + i * .15, -.56, .82), (.148, .34, .03), te if i % 2 == 0 else bl, .006, (.5, 0, 0)))
    grupo(O, (0, .05, .2), (0, 0, .12)); cil(1.12, .2, mat('#c89562', .5, color2='#a87242', esc_v=2, var=1.2, estira=(1.5, 9, 9), coat=.3), (0, .05, 0), b=.04)
    for x, y in ((-.78, -.2), (.8, -.15)): cil(.025, .16, mat('#6b4630', .9), (x, y, .2)); bola(.14, mat('#3f7a45', .8, bump=.3), (x, y, .45))
    g = bpy.data.materials.new('g'); g.use_nodes = True; n, l = g.node_tree.nodes, g.node_tree.links
    x, t, s, w = n.new('ShaderNodeMixShader'), n.new('ShaderNodeBsdfTransparent'), n.new('ShaderNodeBsdfGlossy'), n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .22; s.inputs['Roughness'].default_value = .04; t.inputs[0].default_value = (.95, .98, 1, 1)
    l.new(w.outputs[1], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(s.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs[0])
    torno([(1.02, .2), (1.02, .9)] + [(1.02 * cos(radians(a)), .95 + 1.02 * sin(radians(a))) for a in range(6, 90, 6)] + [(0, 1.97)], g, (0, .05, 0)); bola(.1, mat('#f2b20f', .2, 1), (0, .05, 2.06))
    camaras(((-.3, -6.8, 2.1), (0, .05, 1.0), 54), ((-.8, -6.2, 1.9), (-1.1, 0, 1.04), 45))

globals()[slug.replace('-', '_')]()
render(sal, W, H, N, .42)
