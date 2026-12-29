"""Escenas 3D propias para las fotos de los negocios de ejemplo.
Uso: python escenas.py <escena> <camara> <salida.png> <ancho> <alto> <muestras>   (necesita bpy, el módulo de Blender)"""
import bpy, sys, math, random
from mathutils import Vector
from math import pi, sin, cos, radians
random.seed(7)
esc, cam, sal, W, H, N = sys.argv[1], sys.argv[2], sys.argv[3], *map(int, sys.argv[4:7])
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
C = bpy.context.collection


def lin(h):
    f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)) + (1,)


def mat(color, rug=.5, metal=0, bump=0, esc_b=40, var=0, esc_v=3, color2=None, coat=0, sub=0, tipo='NOISE', estira=(1, 1, 1), det=6, trans=0, coord='Object'):
    m = bpy.data.materials.new('m'); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(color); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .08
    b.inputs['Subsurface Weight'].default_value = sub; b.inputs['Subsurface Radius'].default_value = (.02, .01, .006)
    b.inputs['Transmission Weight'].default_value = trans
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = estira
    l.new(tc.outputs[coord], mp.inputs[0])
    if color2:
        t = n.new('ShaderNodeTexNoise' if tipo == 'NOISE' else 'ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value = esc_v
        if tipo == 'NOISE': t.inputs['Detail'].default_value = det; t.inputs['Distortion'].default_value = var
        l.new(mp.outputs[0], t.inputs['Vector'])
        r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .36; r.color_ramp.elements[1].position = .66
        r.color_ramp.elements[0].color = lin(color); r.color_ramp.elements[1].color = lin(color2)
        l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs['Base Color'])
    if bump:
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = esc_b; t.inputs['Detail'].default_value = 8
        l.new(mp.outputs[0], t.inputs['Vector'])
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02
        l.new(t.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    return m


def bano(barro, esmalte, z0, onda=.03, motas='#3a2a20', rug=.18):
    """Barro mate abajo y esmalte brillante arriba, con el borde irregular del baño y motas."""
    m = mat(barro, .85, bump=.25, esc_b=60); n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']
    g = n.new('ShaderNodeNewGeometry'); x = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], x.inputs[0])
    t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 5; l.new(g.outputs['Position'], t.inputs['Vector'])
    k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY_ADD'; k.inputs[1].default_value = onda * 4; l.new(t.outputs[0], k.inputs[0]); l.new(x.outputs[2], k.inputs[2])
    c = n.new('ShaderNodeMath'); c.operation = 'GREATER_THAN'; c.inputs[1].default_value = z0 + onda * 2; l.new(k.outputs[0], c.inputs[0])
    v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 48; l.new(g.outputs['Position'], v.inputs['Vector'])
    r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin(motas); r.color_ramp.elements[1].color = lin(esmalte); r.color_ramp.elements[0].position = .1; r.color_ramp.elements[1].position = .16
    l.new(v.outputs[0], r.inputs[0])
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(c.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = lin(barro); l.new(r.outputs[0], mx.inputs[7]); l.new(mx.outputs[2], b.inputs['Base Color'])
    q = n.new('ShaderNodeMapRange'); q.inputs['To Min'].default_value = .85; q.inputs['To Max'].default_value = rug; l.new(c.outputs[0], q.inputs[0]); l.new(q.outputs[0], b.inputs['Roughness'])
    return m


def pon(o, m, liso=True):
    o.data.materials.append(m)
    if liso and o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = True
    return o


def malla(v, f, m, liso=True, sub=0):
    d = bpy.data.meshes.new('x'); d.from_pydata(v, [], f); d.update(); o = bpy.data.objects.new('x', d); C.objects.link(o); pon(o, m, liso)
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub
    return o


def torno(perfil, m, p=(0, 0, 0), seg=96, sub=2, e=1):
    v, f = [], []
    k = len(perfil)
    for i in range(seg):
        a = 2 * pi * i / seg
        for r, z in perfil: v.append((r * cos(a) * e, r * sin(a) * e, z * e))
    for i in range(seg):
        for j in range(k - 1): f.append((i * k + j, (i + 1) % seg * k + j, (i + 1) % seg * k + j + 1, i * k + j + 1))
    o = malla(v, f, m, True, sub); o.location = p
    return o


def caja(p, t, m, b=.01, rot=(0, 0, 0)):
    x, y, z = (a / 2 for a in t)
    v = [(i * x, j * y, k * z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    o = malla(v, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m, False); o.location = p; o.rotation_euler = rot
    if b: w = o.modifiers.new('b', 'BEVEL'); w.width = b; w.segments = 3
    return o


def tubo(pts, r, m, cierra=False, tipo='BEZIER'):
    c = bpy.data.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 8; c.use_fill_caps = True; c.resolution_u = 24
    s = c.splines.new('BEZIER' if tipo == 'BEZIER' else 'POLY'); P = s.bezier_points if tipo == 'BEZIER' else s.points; P.add(len(pts) - 1)
    for a, q in zip(P, pts):
        a.co = q if tipo == 'BEZIER' else (*q, 1)
        if tipo == 'BEZIER': a.handle_left_type = a.handle_right_type = 'AUTO'
    s.use_cyclic_u = cierra; o = bpy.data.objects.new('c', c); C.objects.link(o); o.data.materials.append(m); return o


def mira(o, a):
    o.rotation_euler = (Vector(a) - o.location).to_track_quat('-Z', 'Y').to_euler()


def camara(p, a, mm, f=0, foco=None):
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); C.objects.link(o); o.location = p; mira(o, a); c.lens = mm; S.camera = o
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = (Vector(foco or a) - Vector(p)).length


def area(p, a, tam, w, color='#ffffff'):
    d = bpy.data.lights.new('l', 'AREA'); d.size = tam; d.energy = w; d.color = lin(color)[:3]; o = bpy.data.objects.new('l', d); C.objects.link(o); o.location = p; mira(o, a)


def sol(ang, w, color='#fff0d8', blando=1.2):
    d = bpy.data.lights.new('l', 'SUN'); d.energy = w; d.angle = radians(blando); d.color = lin(color)[:3]; o = bpy.data.objects.new('l', d); C.objects.link(o); o.rotation_euler = tuple(map(radians, ang)); return o


def cielo(color, w):
    S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; b = S.world.node_tree.nodes['Background']; b.inputs[0].default_value = lin(color); b.inputs[1].default_value = w


def ventana(o, dist, hueco, marco, cols=2, filas=3, mov=(0, 0)):
    """Recorta el sol con el marco de una ventana colocado delante de la luz."""
    neg = mat('#000000', 1); d = (o.rotation_euler.to_matrix() @ Vector((0, 0, 1))).normalized()
    q = o.rotation_euler; X, Y = q.to_matrix() @ Vector((1, 0, 0)), q.to_matrix() @ Vector((0, 1, 0)); base = d * dist + X * mov[0] + Y * mov[1]
    w, h = hueco; T = 12
    def b(x, y, sx, sy): caja(base + X * x + Y * y, (sx, sy, .02), neg, 0, q)
    b(-(w / 2 + T / 2), 0, T, T * 2); b(w / 2 + T / 2, 0, T, T * 2); b(0, h / 2 + T / 2, w, T); b(0, -(h / 2 + T / 2), w, T)
    for i in range(1, cols): b(-w / 2 + w * i / cols, 0, marco, h)
    for i in range(1, filas): b(0, -h / 2 + h * i / filas, w, marco)


def cafeteria():
    cielo('#cfe0ff', .32)
    madera = mat('#a8683a', .38, color2='#6d3b1c', esc_v=2.2, var=1.4, estira=(1.2, 14, 1), bump=.12, esc_b=9, coat=.25)
    caja((0, 0, -.05), (6, 3.2, .1), madera, .02)
    verde = [mat(c, .16, bump=.06, esc_b=3, coat=.6) for c in ('#0d4a3b', '#0f5443', '#0b4236', '#115a48')]
    for i in range(-14, 15):
        for j in range(12): caja((i * .3 + (j % 2) * .15, 1.75 + random.uniform(-.004, .004), j * .15 + .02), (.29, .05, .14), random.choice(verde), .012, (random.uniform(-.018, .018), 0, random.uniform(-.018, .018)))
    caja((0, 1.8, 1), (10, .05, 4), mat('#d8d2c4', .9), 0)
    loza = mat('#f2ece2', .16, coat=.8, sub=.1)
    def taza(p, giro=0, r=1):
        torno([(.0, .012), (.2, .012), (.24, .02), (.46, .055), (.52, .08), (.53, .092), (.51, .092), (.44, .068), (.24, .034), (0, .03)], loza, p, e=r)
        q = (p[0], p[1], p[2] + .034 * r)
        torno([(0, 0), (.15, 0), (.17, .02), (.2, .045), (.29, .15), (.335, .29), (.345, .37), (.338, .378), (.325, .37), (.312, .29), (.27, .16), (.16, .06), (0, .05)], loza, q, e=r)
        torno([(0, .322), (.2, .322), (.315, .322), (.322, .33)], cafe, q, e=r)
        a = lambda x, z: (p[0] + (x * cos(giro)) * r, p[1] + x * sin(giro) * r, q[2] + z * r)
        tubo([a(.31, .3), a(.43, .31), a(.5, .23), a(.42, .12), a(.27, .115)], .026 * r, loza)
    cafe = mat('#4a210b', .12, coat=1); n, l = cafe.node_tree.nodes, cafe.node_tree.links
    g = n.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (3.3, 3.3, 0); mp.inputs['Location'].default_value = (.1, .06, 0)
    r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[1].position = .06, .5; e[0].color, e[1].color = lin('#6f3512'), lin('#c98a4e')
    ns = n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 9; ns.inputs['Detail'].default_value = 9
    ad = n.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .3; l.new(ns.outputs[0], ad.inputs[0]); l.new(g.outputs[1], ad.inputs[2])
    l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], g.inputs[0]); l.new(tc.outputs['Object'], ns.inputs['Vector']); l.new(ad.outputs[0], r.inputs[0]); l.new(r.outputs[0], n['Principled BSDF'].inputs['Base Color'])
    taza((.55, -.25, 0), -.5); taza((1.55, .55, 0), .3, .92)
    metal = mat('#d9d4cb', .14, 1)
    cu = [(.05, -.62, .1), (.25, -.7, .075), (.55, -.78, .05), (.8, -.8, .06)]; tubo(cu, .013, metal)
    o = torno([(0, 0), (.05, .004), (.08, .02), (.083, .026), (.05, .012), (0, .008)], metal, (-.03, -.6, .085)); o.scale = (1.5, 1, 1); o.rotation_euler = (0, .12, -.4)
    # Cruasán: rodajas que engordan hacia el centro, con escalones entre capas
    dor = mat('#c9792b', .34, color2='#7a3a10', esc_v=6, var=.6, bump=.35, esc_b=22, coat=.35, sub=.05)
    def cruasan(p, giro, e=1):
        v, f = [], []; A, B = 130, 40
        for i in range(A + 1):
            t = i / A; an = radians(200) * (t - .5); s = t * 10; d = abs(t - .5) * 2; k = s % 1 if t < .5 else 1 - s % 1; k = k / .82 if k < .82 else (1 - k) / .18
            rr = (.215 * (1 - d ** 2.1) + .035) * (.87 + .15 * (max(k, 0) ** .6))
            for j in range(B):
                b = 2 * pi * j / B; R = .42 + rr * cos(b) * .95
                v.append((R * sin(an) * 1.12, -R * cos(an) + .3, max(rr * .02, rr * .78 + rr * sin(b) * .82)))
        for i in range(A):
            for j in range(B): f.append((i * B + j, (i + 1) * B + j, (i + 1) * B + (j + 1) % B, i * B + (j + 1) % B))
        for i0 in (0, A * B): f.append(tuple(range(i0, i0 + B)))
        o = malla(v, f, dor, True, 1); o.location = p; o.rotation_euler = (0, 0, giro); o.scale = (e,) * 3
    torno([(0, .01), (.5, .01), (.68, .05), (.72, .07), (.7, .075), (.5, .035), (0, .03)], mat('#cfd9d2', .3, coat=.5, bump=.1), (-.62, .5, 0))
    cruasan((-.6, .5, .04), 2.7, .95)
    grano = mat('#3a1d0e', .32, bump=.15, esc_b=30, coat=.3)
    for _ in range(26):
        o = torno([(0, -.05), (.03, -.042), (.044, -.015), (.044, .015), (.03, .042), (0, .05)], grano, (random.gauss(-.15, .3), random.gauss(-.75, .16), .024), 20, 1); o.scale = (.62, .5, .62); o.rotation_euler = (pi / 2, 0, random.uniform(0, 6))
    torno([(0, 0), (.13, 0), (.16, .03), (.17, .3), (.11, .4), (.1, .46), (.115, .47), (.1, .475), (.08, .4), (.13, .3), (.12, .04), (0, .03)], mat('#d5562c', .3, coat=.6, bump=.1), (-1.5, .95, 0), e=1.5)
    s = sol((58, 8, -62), 7.5, '#ffdcae', .9); ventana(s, 7, (2.9, 2.6), .12, 3, 2, (.35, -.1))
    area((-2.5, -2.5, 2.4), (0, 0, 0), 2, 28, '#dbe8ff')
    {'a': lambda: camara((-.35, -3.5, 1.45), (-.32, .35, .43), 46, 2.0, (.5, -.3, .25)), 'b': lambda: camara((.45, -2.1, 1.75), (.55, -.2, .16), 62, 2.4), 'c': lambda: camara((-1.2, -1.75, 1.2), (-.6, .3, .2), 55, 2.4, (-.6, .15, .3))}[cam]()


def tienda():
    cielo('#ffe6d8', .5)
    pared = mat('#e2795a', .92, color2='#d96d4e', esc_v=1.5, bump=.22, esc_b=14)
    caja((0, 2, 2), (14, .1, 8), pared, 0); caja((0, 0, -.05), (14, 6, .1), pared, 0)
    bl = mat('#ee9a7a', .9, bump=.15, esc_b=20)
    caja((-.75, .55, .3), (1.5, 1.1, .6), bl, .02); caja((1.45, .75, .5), (1.2, 1, 1), bl, .02); caja((.45, .05, .12), (1.1, .9, .24), bl, .02)
    P = {'jarron': [(0, 0), (.2, 0), (.24, .02), (.36, .2), (.43, .42), (.38, .66), (.22, .84), (.12, .96), (.105, 1.12), (.15, 1.25), (.165, 1.27), (.15, 1.275), (.085, 1.12), (.1, .97), (.2, .83), (.35, .65), (.39, .42), (.2, .05), (0, .04)],
         'cuenco': [(0, 0), (.16, 0), (.18, .03), (.3, .1), (.43, .24), (.48, .38), (.47, .392), (.455, .38), (.4, .25), (.26, .13), (0, .07)],
         'botella': [(0, 0), (.21, 0), (.235, .025), (.245, .3), (.24, .55), (.17, .7), (.075, .8), (.065, 1.0), (.09, 1.06), (.095, 1.08), (.08, 1.085), (.045, 1.0), (.05, .8), (.15, .68), (.21, .54), (.21, .06), (0, .04)],
         'taza': [(0, 0), (.17, 0), (.2, .02), (.215, .2), (.2, .4), (.205, .44), (.197, .45), (.183, .44), (.18, .4), (.19, .2), (.17, .05), (0, .04)],
         'plato': [(0, 0), (.2, 0), (.22, .02), (.45, .05), (.56, .1), (.57, .112), (.55, .112), (.44, .075), (.2, .04), (0, .035)]}
    torno(P['jarron'], bano('#b9835f', '#1d3f8f', .95), (-1.0, .6, .6), e=1.02)
    torno(P['botella'], bano('#efe0cc', '#f6efe2', .3), (-.32, .5, .6), e=.86)
    torno(P['cuenco'], bano('#c18a63', '#f3e7d2', .32, motas='#6b4630'), (.45, .05, .24), e=.98)
    j = bano('#d8b394', '#175c4c', 1.32); torno(P['jarron'], j, (1.25, .8, 1.0), e=.78)
    torno(P['taza'], bano('#b9835f', '#f2b441', 1.12), (1.72, .5, 1.0), e=.8); tubo([(1.86, .44, 1.27), (1.98, .4, 1.27), (2.02, .385, 1.18), (1.96, .405, 1.08), (1.87, .435, 1.07)], .022, mat('#f2b441', .2, coat=.5))
    for i, c in enumerate(('#f3e7d2', '#1d3f8f', '#f3e7d2')): torno(P['plato'], mat(c, .2, coat=.5, bump=.05), (-.9 + i * .015, -.72, i * .06), e=.86)
    torno(P['taza'], bano('#b9835f', '#1d3f8f', .32), (-.88, -.72, .15), e=.9); tubo([(-.71, -.78, .45), (-.58, -.83, .45), (-.54, -.84, .35), (-.6, -.82, .24), (-.7, -.78, .23)], .024, mat('#1d3f8f', .2, coat=.5))
    s = sol((52, 6, 48), 5.6, '#ffe2b8', 1); ventana(s, 8, (3.6, 3.2), .13, 2, 2, (-.1, .3))
    area((-3, -3, 3), (0, 0, .5), 3, 60, '#ffe8dc')
    {'a': lambda: camara((-.55, -6.2, 1.55), (-.5, 0, .92), 50, 5), 'b': lambda: camara((-.9, -3.4, 1.35), (-.85, .3, 1.02), 58, 4, (-1, .5, 1)), 'c': lambda: camara((.2, -2.9, 1.3), (.45, .05, .42), 60, 3.4)}[cam]()


def reformas():
    cielo('#dbe9ff', .45)
    yeso = mat('#f3dfc6', .92, bump=.12, esc_b=8); caja((0, 2.05, 1.5), (12, .1, 6), yeso, 0); caja((-3.6, 0, 1.5), (.1, 6, 6), yeso, 0)
    tz = [mat(c, .14, bump=.18, esc_b=5, coat=.7) for c in ('#c98a1b', '#d59a2c', '#bd7c12', '#dba53c', '#c58419')]
    for i in range(-15, 22):
        for k in range(9): caja((i * .162, 1.985 + random.uniform(-.004, .004), .99 + k * .162), (.155, .04, .155), random.choice(tz), .008, (random.uniform(-.03, .03), 0, random.uniform(-.03, .03)))
    terr = mat('#efe9df', .2, coat=.4); n, l = terr.node_tree.nodes, terr.node_tree.links
    ant = None
    for esc_t, cs in ((9, '#8a5a3c'), (13, '#3c4a4a'), (17, '#d08a5a')):
        g = n.new('ShaderNodeTexCoord'); v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = esc_t; l.new(g.outputs['Object'], v.inputs['Vector'])
        c = n.new('ShaderNodeMath'); c.operation = 'LESS_THAN'; c.inputs[1].default_value = .27; l.new(v.outputs[0], c.inputs[0])
        mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(c.outputs[0], mx.inputs[0]); mx.inputs[7].default_value = lin(cs)
        if ant: l.new(ant, mx.inputs[6])
        else: mx.inputs[6].default_value = lin('#efe9df')
        ant = mx.outputs[2]
    l.new(ant, n['Principled BSDF'].inputs['Base Color'])
    caja((.2, 1.45, .87), (7.2, 1.15, .1), terr, .012)
    roble = mat('#c89562', .5, color2='#a87242', esc_v=2, var=1.2, estira=(9, 9, .8), bump=.08, esc_b=12)
    for i in range(-46, 54): caja((.2 + i * .07, .96, .4), (.052, .05, .8), roble, .006)
    caja((.2, 1.0, .4), (7.1, .04, .8), mat('#7a4c28', .7), 0)
    lat = mat('#c99a4a', .2, 1, bump=.02)
    tubo([(.75, 1.78, .92), (.75, 1.78, 1.32), (.75, 1.72, 1.5), (.75, 1.56, 1.56), (.75, 1.4, 1.5), (.75, 1.37, 1.38)], .024, lat); torno([(0, 0), (.055, 0), (.055, .05), (.03, .06), (.03, .1), (0, .1)], lat, (.75, 1.78, .92))
    tubo([(.75, 1.78, 1.12), (.9, 1.76, 1.17)], .012, lat)
    caja((.75, 1.42, .915), (.95, .56, .012), mat('#2c2622', .3), .03); caja((.75, 1.42, .91), (1.02, .63, .016), mat('#faf6ee', .2, coat=.6), .03)
    caja((-1.35, 1.82, 1.82), (2.0, .3, .05), roble, .008)
    B = [(0, 0), (.12, 0), (.14, .02), (.24, .1), (.3, .2), (.295, .21), (.285, .2), (.22, .11), (0, .05)]
    for i, c in enumerate(('#f4eee3', '#30524a', '#f4eee3', '#b4532a')): torno(B, mat(c, .3, coat=.4, bump=.05), (-1.95 + .003 * i, 1.8, 1.845 + i * .06), e=.62)
    torno([(0, 0), (.1, 0), (.11, .02), (.11, .28), (.1, .3), (.09, .29), (.09, .03), (0, .02)], mat('#f4eee3', .4), (-1.45, 1.82, 1.845)); torno([(0, 0), (.08, 0), (.09, .02), (.09, .2), (.08, .21), (.07, .2), (.07, .03), (0, .02)], mat('#30524a', .3, coat=.4), (-1.18, 1.82, 1.845))
    hoja = mat('#3f6b35', .5, color2='#2c5228', esc_v=4, sub=.1)
    torno([(0, 0), (.13, 0), (.19, .3), (.18, .31), (.17, .29), (.12, .02), (0, .02)], mat('#b4532a', .8, bump=.2), (-2.5, 1.55, .92)); torno([(0, .27), (.17, .27)], mat('#2b1d14', 1, bump=.5), (-2.5, 1.55, .92), sub=0)
    for i in range(26):
        a = random.uniform(0, 6.3); L = random.uniform(.35, .75); inc = random.uniform(.25, 1.1); q = []; an = random.uniform(.05, .08)
        for t in range(9):
            u = t / 8; r = L * u * sin(inc) * 1.0; z = L * u * cos(inc) - .45 * (u * L) ** 2; w = an * sin(pi * min(1, u * .96 + .02)) ** .8
            q.append(((r * cos(a) - w * sin(a), r * sin(a) + w * cos(a), z + .02), (r * cos(a), r * sin(a), z), (r * cos(a) + w * sin(a), r * sin(a) - w * cos(a), z + .02)))
        v = [p for k in q for p in k]; f = [x for t in range(8) for x in ((t * 3, t * 3 + 3, t * 3 + 4, t * 3 + 1), (t * 3 + 1, t * 3 + 4, t * 3 + 5, t * 3 + 2))]
        o = malla(v, f, hoja, True, 1); o.location = (-2.5, 1.55, 1.2)
    caja((-.55, 1.6, .945), (.62, .4, .04), roble, .015); torno(B, mat('#f4eee3', .3, coat=.4), (-.62, 1.58, .965), e=.8)
    for dx, dy, dz, c in ((-.7, 1.55, 1.07, '#e8b12c'), (-.55, 1.62, 1.07, '#e8b12c'), (-.62, 1.5, 1.09, '#dfa31f')):
        torno([(0, -.09), (.02, -.08), (.05, -.05), (.066, 0), (.05, .05), (.02, .08), (0, .09)], mat(c, .4, bump=.2, esc_b=60, coat=.2), (dx, dy, dz)).rotation_euler = (1.3, .3, dx * 9)
    for x in (-.35, 1.7):
        tubo([(x, 1.2, 4), (x, 1.2, 2.55)], .006, mat('#222222', .5), tipo='POLY'); torno([(.03, .3), (.05, .29), (.07, .24), (.25, .04), (.29, 0), (.283, 0), (.24, .045), (.06, .235)], mat('#30524a', .3, coat=.5), (x, 1.2, 2.28)); torno([(0, 0), (.05, .02), (.06, .06), (.03, .11), (0, .12)], mat('#fff4dd', .3), (x, 1.2, 2.32))
    s = sol((60, 4, -52), 6.4, '#ffdfb0', .8); ventana(s, 8, (3.6, 2.5), .13, 3, 2, (.5, .55))
    area((2, -3, 3), (0, 1.4, 1), 3, 120, '#e8f0ff')
    {'a': lambda: camara((-.6, -3.7, 1.72), (-.6, 1.6, 1.5), 36), 'b': lambda: camara((1.35, -.55, 1.72), (.68, 1.6, 1.22), 48, 3.2, (.75, 1.5, 1.35)), 'c': lambda: camara((-1.25, -.7, 1.75), (-1.75, 1.8, 1.55), 44, 4)}[cam]()


def taller():
    cielo('#c6d8ff', .3)
    caja((0, 2.2, 2), (16, .1, 8), mat('#17458f', .8, color2='#123a7c', esc_v=1.2, bump=.2, esc_b=16), 0)
    caja((0, 2.14, .32), (16, .05, .64), mat('#e9e4da', .55, bump=.1), .01)
    caja((0, 0, -.05), (16, 6, .1), mat('#8f8b85', .42, color2='#6f6b66', esc_v=1.6, var=.7, bump=.12, esc_b=18), 0)
    goma = mat('#16161a', .55, bump=.12, esc_b=60); llanta = mat('#c9ccd2', .2, 1, coat=.5); osc = mat('#2a2b30', .4, .8); rojo = mat('#d8321e', .25, coat=.8)
    def rueda(p, rot, con=True, e=1):
        g = bpy.data.objects.new('g', None); C.objects.link(g)
        O = [torno([(.62, -.2), (.66, -.225), (.8, -.24), (.94, -.21), (.985, -.17), (1, -.1), (1, .1), (.985, .17), (.94, .21), (.8, .24), (.66, .225), (.62, .2)], goma, seg=128)]
        for i in range(60):
            a = 2 * pi * i / 60
            for z, g2 in ((-.125, .35), (0, -.3), (.125, .35)):
                o = caja((1.0 * cos(a), 1.0 * sin(a), z), (.028, .078, .098), goma, .006, (0, 0, a)); o.rotation_euler = (g2 * .5, 0, a); O.append(o)
        if con:
            O.append(torno([(.6, -.2), (.64, -.215), (.645, -.19), (.59, -.16), (.55, -.05), (.55, .12), (.6, .17), (.645, .19), (.64, .215), (.6, .2), (.57, .17), (.53, .1), (.53, -.1)], llanta))
            for i in range(5):
                for d in (-.13, .13):
                    a = 2 * pi * i / 5 + d; b = 2 * pi * i / 5 + d * .75; r0, r1 = .12, .575; v = []
                    for r, an, wi, z in ((r0, b, .055, .17), (.34, a, .04, .155), (r1, a, .05, .11)):
                        for s1, zz in ((-1, z), (1, z), (1, z - .075), (-1, z - .075)): v.append((r * cos(an) - s1 * wi * sin(an), r * sin(an) + s1 * wi * cos(an), zz))
                    f = [(0, 3, 2, 1), (8, 9, 10, 11)] + [(k + j, k + (j + 1) % 4, k + 4 + (j + 1) % 4, k + 4 + j) for k in (0, 4) for j in range(4)]
                    o = malla(v, f, llanta, False); w = o.modifiers.new('b', 'BEVEL'); w.width = .014; w.segments = 3; O.append(o)
            O.append(torno([(0, .19), (.075, .19), (.085, .18), (.17, .165), (.185, .15), (.185, .05), (0, .05)], llanta))
            O.append(torno([(.18, .0), (.45, .0), (.455, -.01), (.455, -.035), (.18, -.035)], mat('#9a9da3', .25, 1, bump=.05)))
            for i in range(5): O.append(torno([(0, .185), (.018, .185), (.02, .18), (.02, .15)], osc, (.125 * cos(2 * pi * i / 5 + .6), .125 * sin(2 * pi * i / 5 + .6), 0), 6, 0))
            O.append(caja((.36, .2, .02), (.15, .3, .1), rojo, .02, (0, 0, .5)))
        for o in O: o.parent = g
        g.location = p; g.rotation_euler = rot; g.scale = (e,) * 3
    e = .62
    for i in range(3): rueda((-1.75 + .02 * i, 1.15 - .015 * i, .149 + i * .298), (0, 0, i * .7), i == 2, e)
    rueda((.62, .55, .625), (radians(80), 0, radians(-24)), True, e)
    caja((2.35, 1.35, .62), (1.25, .75, .98), rojo, .03)
    for i in range(4): caja((2.35, .965, .27 + i * .235), (1.15, .02, .205), rojo, .012); caja((2.35, .94, .33 + i * .235), (.8, .03, .022), llanta, .008)
    caja((2.35, 1.35, 1.13), (1.3, .8, .05), osc, .02)
    for x in (1.85, 2.85): torno([(0, -.03), (.1, -.03), (.11, 0), (.1, .03), (0, .03)], goma, (x, 1.05, .11)).rotation_euler = (0, pi / 2, 0)
    q = [(.16 * cos(t * .35), .16 * sin(t * .35), t * .0043) for t in range(126)]; o = tubo(q, .026, mat('#f2b20f', .3, coat=.8), tipo='POLY'); o.location = (-.55, -.05, .17); o.rotation_euler = (0, pi / 2, .5); o.location.x = -.75
    for i, L in enumerate((.42, .5, .58)):
        o = caja((1.55 + i * .16, -.35, .02), (.036, L, .016), llanta, .006, (0, 0, .25)); 
        for s1 in (-1, 1):
            r = torno([(.024, -.014), (.05, -.014), (.054, 0), (.05, .014), (.024, .014)], llanta, (1.55 + i * .16 - s1 * L / 2 * sin(.25), -.35 + s1 * L / 2 * cos(.25), .02), 48, 1)
    s = sol((56, 6, 50), 6.6, '#ffe4bd', .9); ventana(s, 8, (4.4, 3), .14, 3, 2, (.2, .2))
    area((-3, -3, 3), (0, .5, .5), 3, 90, '#dbe6ff')
    {'a': lambda: camara((-.55, -4.7, 1.25), (-.45, .8, .78), 40, 4, (.6, .4, .6)), 'b': lambda: camara((.25, -2.2, .95), (.62, .5, .62), 62, 4), 'c': lambda: camara((-.9, -2.3, 1.35), (-1.5, 1, .72), 48, 4)}[cam]()


{'cafeteria': cafeteria, 'tienda': tienda, 'reformas': reformas, 'taller': taller}[esc]()
R = S.render; R.engine = 'CYCLES'; S.cycles.samples = N; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.max_bounces = 7; S.cycles.use_adaptive_sampling = True
R.resolution_x, R.resolution_y = W, H; R.filepath = sal; R.image_settings.file_format = 'PNG'
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .25
bpy.ops.render.render(write_still=True)
