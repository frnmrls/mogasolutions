"""Piezas comunes de las escenas 3D: materiales, formas, luces y cámara (necesita bpy)."""
import bpy, sys, math, random
from mathutils import Vector
from math import pi, sin, cos, radians
random.seed(7)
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


def render(sal, W, H, N, exposicion=.25):
    R = S.render; R.engine = 'CYCLES'; S.cycles.samples = N; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.max_bounces = 7; S.cycles.use_adaptive_sampling = True; S.cycles.adaptive_threshold = .03
    R.resolution_x, R.resolution_y = W, H; R.filepath = sal; R.image_settings.file_format = 'PNG'
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = exposicion
    bpy.ops.render.render(write_still=True)
