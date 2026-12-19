"""The Domino House: Wave 4 3D world for The Infinite Domino Effect (Blender 5.3, Cycles).

One reusable set (see WORLD.md): a cutaway of the household's kitchen at night. Warm lamplight
over the kitchen table, cold winter blue in the window. Every cost is a domino with its name on
it; the chain falls along the table and the last domino is the book.

Run (frames are 30 fps; render every `step` frames, compose smooths to 30 fps like RYC):
  blender -b --python domino_house.py -- <out_dir> <res_pct> <samples> <f0> <f1> <step>
Env:
  IDH_EP      episode key in episodes.json next to this file (default pilot1)
  IDH_FRAMES  comma list of exact frames to render (overrides f0/f1/step; used for stills)
  IDH_GPU=1   render on the GPU (OptiX, then CUDA); default CPU
  IDH_FMT     JPEG (default) or PNG
  IDH_SAVE    path: also save the built .blend there (for checking the set by hand)
Frames are written as <out_dir>/fNNNN.jpg, the same naming as RYC's story3d jobs.
"""
import bpy, math, os, sys, json
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get('IDH_ASSETS') or next(
    (a for a in (os.path.join(HERE, 'assets'), os.path.join(HERE, '..', 'domino-noir', 'assets')) if os.path.isdir(a)))

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
out_dir, res_pct, samples, f0, f1, step = (argv + ['out', '25', '32', '1', '1', '1'])[:6]
res_pct, samples, f0, f1, step = int(res_pct), int(samples), int(f0), int(f1), int(step)
FPS = 30
T = lambda s: int(math.floor(s * FPS + 0.5)) + 1  # seconds -> frame

EP = json.load(open(os.path.join(HERE, 'episodes.json'), encoding='utf-8'))[os.environ.get('IDH_EP', 'pilot1')]
BEATS = EP['beats']           # name -> seconds
CHAIN = EP['chain']           # domino labels, in falling order (the book comes after the last one)

# ---------------------------------------------------------------- reset
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, T(EP['length'])

# ---------------------------------------------------------------- palette (WORLD.md)
CREAM = (0.86, 0.80, 0.68)
IVORY = (0.93, 0.90, 0.82)
CHARCOAL = (0.035, 0.033, 0.032)
WOOD = (0.30, 0.17, 0.085)
WOOD_DARK = (0.16, 0.085, 0.04)
WALL = (0.62, 0.52, 0.40)
SECTION = (0.018, 0.017, 0.016)   # cut faces of the cutaway
RUST = (0.62, 0.20, 0.08)         # the cover's accent; also the "Open Immediately" stamp
RED = (0.85, 0.08, 0.05)          # money lost
BLUE = (0.25, 0.48, 1.0)          # insight / the book
NIGHT = (0.05, 0.10, 0.26)


def mat(name, rgb, rough=0.55, emit=0.0, spec=0.35, emit_rgb=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = spec
    if emit or emit_rgb:
        b.inputs['Emission Color'].default_value = (*(emit_rgb or rgb), 1)
        b.inputs['Emission Strength'].default_value = emit
    return m


def wood_mat(name, base, dark, scale=(1, 14, 1)):
    m = mat(name, base, rough=0.45)
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = scale
    wave = nt.nodes.new('ShaderNodeTexWave'); wave.inputs['Scale'].default_value = 2.2
    wave.inputs['Distortion'].default_value = 1.2; wave.inputs['Detail'].default_value = 2.0
    wave.inputs['Detail Scale'].default_value = 0.6
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*dark, 1); ramp.color_ramp.elements[1].color = (*base, 1)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], wave.inputs['Vector'])
    nt.links.new(wave.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    return m


def image_mat(name, path, rough=0.5):
    m = mat(name, (1, 1, 1), rough=rough)
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(path)
    nt.links.new(tex.outputs['Color'], b.inputs['Base Color'])
    return m


def box(name, size, loc, m, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 3
        bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    return o


def cyl(name, r, h, loc, m, rot=(0, 0, 0), verts=32):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m)
    return o


def fcurves(ob):
    """an object's (or datablock's) F-curves; Blender 5 keeps them in layered actions"""
    ad = ob.animation_data
    if not ad or not ad.action:
        return []
    fcs = []
    for layer in getattr(ad.action, 'layers', []):
        for strip in layer.strips:
            for cb in strip.channelbags:
                fcs += list(cb.fcurves)
    return fcs + list(getattr(ad.action, 'fcurves', []) or [])


FONT_SERIF = os.path.join(ASSETS, 'fonts', 'LiberationSerif-Bold.ttf')
FONT_SANS = os.path.join(ASSETS, 'fonts', 'Inter-Bold.otf')
FONT_STAMP = os.path.join(ASSETS, 'fonts', 'Inter-ExtraBold.otf')   # v13: the stamped labels
INTER_W = {'GROCERIES': 5.759, 'NIGHT': 3.229, 'OUT': 2.177, 'SAVINGS': 4.559, 'FIRST': 2.87, 'HOME': 3.075}   # ems, Inter ExtraBold
_fonts = {}


def text(body, loc, size, m, rot=(math.radians(90), 0, 0), font=FONT_SERIF, align='CENTER', extrude=0.0, parent=None):
    if font not in _fonts:
        _fonts[font] = bpy.data.fonts.load(font)
    cu = bpy.data.curves.new('t_' + body[:10], 'FONT'); cu.body = body; cu.font = _fonts[font]
    cu.size = size; cu.align_x = align; cu.align_y = 'CENTER'; cu.extrude = extrude
    o = bpy.data.objects.new('t_' + body[:10], cu); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o


# ---------------------------------------------------------------- materials
M_FLOOR = wood_mat('floor', (0.34, 0.20, 0.11), (0.22, 0.12, 0.06), scale=(0.6, 3, 0.6))
M_TABLE = wood_mat('table', WOOD, WOOD_DARK, scale=(0.8, 4, 0.8))
M_SECTION = mat('section', SECTION, rough=0.9, spec=0.05)
M_IVORY = mat('ivory', IVORY, rough=0.25, spec=0.5)
M_PIP = mat('pip', CHARCOAL, rough=0.4)
M_INK = mat('ink', CHARCOAL, rough=0.6, spec=0.1)
M_PAPER = mat('paper', (0.95, 0.93, 0.87), rough=0.8, spec=0.1)
M_ENVELOPE = mat('envelope', (0.90, 0.85, 0.72), rough=0.8, spec=0.1)
M_STAMP = mat('stamp', RUST, rough=0.7, spec=0.1)
M_RED_GLOW = mat('red_glow', RED, rough=0.4, emit=0.0)   # strength keyed per domino
M_WINDOW = mat('window', NIGHT, emit=0.9)
M_FRAME = mat('frame', (0.80, 0.77, 0.70), rough=0.5)
M_SHADE = mat('shade', (0.10, 0.10, 0.09), rough=0.4, spec=0.5)
M_BULB = mat('bulb', (1.0, 0.78, 0.5), emit=25.0)
M_CARD = mat('card', (0.10, 0.18, 0.32), rough=0.3, spec=0.6)
M_MUG = mat('mug', (0.75, 0.32, 0.18), rough=0.35)
M_BAG = mat('bag', (0.62, 0.47, 0.30), rough=0.9, spec=0.05)
M_CHAIR = wood_mat('chair', (0.22, 0.12, 0.06), (0.12, 0.06, 0.03))
M_THERMO = mat('thermo', (0.92, 0.91, 0.88), rough=0.4)
M_LCD = mat('lcd', (0.55, 0.85, 0.75), emit=1.2)
M_HOUSE = mat('house', (0.80, 0.74, 0.62), rough=0.7)
M_ROOF = mat('roof', (0.45, 0.17, 0.08), rough=0.7)


def plaster_mat(name, rgb):
    """painted plaster: soft colour variation and a fine bump, so walls don't read as flat card"""
    m = mat(name, rgb, rough=0.85, spec=0.15)
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.2; nz.inputs['Detail'].default_value = 6.0
    nt.links.new(geo.outputs['Position'], nz.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*[c * 0.86 for c in rgb], 1); ramp.color_ramp.elements[1].color = (*[min(1, c * 1.08) for c in rgb], 1)
    nt.links.new(nz.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    fine = nt.nodes.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 40.0; fine.inputs['Detail'].default_value = 8.0
    nt.links.new(geo.outputs['Position'], fine.inputs['Vector'])
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.12
    nt.links.new(fine.outputs['Fac'], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


def sky_mat(name):
    """winter night sky: deep navy overhead, lighter near the rooftops, a few stars"""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (0.10, 0.17, 0.36, 1); ramp.color_ramp.elements[1].color = (0.010, 0.018, 0.055, 1)
    ramp.color_ramp.elements[0].position = 0.25; ramp.color_ramp.elements[1].position = 0.80
    nt.links.new(tc.outputs['Generated'], sep.inputs['Vector']); nt.links.new(sep.outputs['Z'], ramp.inputs['Fac'])
    st = nt.nodes.new('ShaderNodeTexVoronoi'); st.inputs['Scale'].default_value = 90.0
    sr = nt.nodes.new('ShaderNodeValToRGB'); sr.color_ramp.elements[0].position = 0.0; sr.color_ramp.elements[1].position = 0.035
    sr.color_ramp.elements[0].color = (1, 1, 1, 1); sr.color_ramp.elements[1].color = (0, 0, 0, 1)
    nt.links.new(st.outputs['Distance'], sr.inputs['Fac'])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'ADD'; mix.inputs['Factor'].default_value = 0.5
    nt.links.new(ramp.outputs['Color'], mix.inputs['A']); nt.links.new(sr.outputs['Color'], mix.inputs['B'])
    nt.links.new(mix.outputs['Result'], em.inputs['Color']); em.inputs['Strength'].default_value = 1.6
    nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
    return m


def glass_mat(name, alpha=0.07):
    m = mat(name, (0.85, 0.92, 1.0), rough=0.05, spec=0.6)
    m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = alpha
    return m


M_WALL = plaster_mat('wall', WALL)
M_GLASS = glass_mat('glass')
M_GLASSJAR = glass_mat('jar', 0.35)
M_CURTAIN = mat('curtain', (0.55, 0.22, 0.12), rough=0.95, spec=0.05)   # rust, the cover's accent
M_SKY = sky_mat('sky')
M_SILHOUETTE = mat('silhouette', (0.012, 0.014, 0.022), rough=0.9)
M_SNOW = mat('snow', (0.55, 0.62, 0.80), rough=0.9, emit=0.25, emit_rgb=(0.45, 0.55, 0.85))
M_NB_WIN = mat('nb_win', (1.0, 0.72, 0.38), emit=3.0)
M_CABINET = mat('cabinet', (0.42, 0.47, 0.40), rough=0.6, spec=0.3)     # muted sage
M_COUNTER = wood_mat('counter', (0.50, 0.33, 0.18), (0.36, 0.22, 0.11), scale=(0.8, 6, 0.8))
M_TILE = mat('tile', (0.86, 0.84, 0.78), rough=0.3, spec=0.5)
M_STEEL = mat('steel', (0.62, 0.62, 0.60), rough=0.3, spec=0.8)
M_UNDER = mat('under', (1.0, 0.80, 0.55), emit=2.5)
M_FRUIT = mat('fruit', (0.75, 0.30, 0.05), rough=0.4)
M_FRUIT2 = mat('fruit2', (0.55, 0.60, 0.12), rough=0.4)
M_FRIDGE = mat('fridge', (0.88, 0.87, 0.83), rough=0.35, spec=0.5)
M_RUG = mat('rug', (0.30, 0.12, 0.09), rough=0.95, spec=0.05)
M_RUG_EDGE = mat('rug_edge', (0.70, 0.60, 0.44), rough=0.95, spec=0.05)

# ---------------------------------------------------------------- the room (cutaway, open to camera at -y)
# v6: plaster walls with texture, a real window opening onto a snowy night street, curtains, a kitchen
# counter, upper cabinets, a fridge, a clock and a calendar, a rug under the table (fresh-eyes: "toy-like room")
ROOM_W, ROOM_D, ROOM_H = 5.2, 4.0, 2.7
BACK_Y = 0.6 + ROOM_D / 2                 # inner face of the back wall
box('floor', (ROOM_W, ROOM_D, 0.02), (0, 0.6, 0.0), M_FLOOR)
box('slab', (ROOM_W + 0.3, ROOM_D + 0.2, 0.30), (0, 0.6, -0.16), M_SECTION)             # cut floor slab
WX, WZ, WW, WH = -1.35, 1.55, 1.25, 1.15
WY = BACK_Y - 0.005
# back wall in four pieces around the window opening
bw_x0, bw_x1 = -(ROOM_W + 0.3) / 2, (ROOM_W + 0.3) / 2
wy_c = BACK_Y + 0.09
box('wall_back_l', (WX - WW / 2 - bw_x0, 0.18, ROOM_H), ((bw_x0 + WX - WW / 2) / 2, wy_c, ROOM_H / 2), M_WALL)
box('wall_back_r', (bw_x1 - (WX + WW / 2), 0.18, ROOM_H), ((WX + WW / 2 + bw_x1) / 2, wy_c, ROOM_H / 2), M_WALL)
box('wall_back_b', (WW, 0.18, WZ - WH / 2), (WX, wy_c, (WZ - WH / 2) / 2), M_WALL)
box('wall_back_t', (WW, 0.18, ROOM_H - (WZ + WH / 2)), (WX, wy_c, (ROOM_H + WZ + WH / 2) / 2), M_WALL)
box('wall_left', (0.18, ROOM_D + 0.2, ROOM_H), (-ROOM_W / 2 - 0.09, 0.6, ROOM_H / 2), M_WALL)
box('wall_right', (0.18, ROOM_D + 0.2, ROOM_H), (ROOM_W / 2 + 0.09, 0.6, ROOM_H / 2), M_WALL)
box('ceiling', (ROOM_W + 0.3, ROOM_D + 0.2, 0.25), (0, 0.6, ROOM_H + 0.125), M_SECTION)
box('base_back', (ROOM_W, 0.03, 0.10), (0, BACK_Y - 0.015, 0.05), M_FRAME)
box('base_left', (0.03, ROOM_D, 0.10), (-ROOM_W / 2 + 0.015, 0.6, 0.05), M_FRAME)

# window: frame, mullions, sill, curtains; outside, a winter night street (sky, a neighbour's house, snow)
for dx in (-WW / 2, 0, WW / 2):
    box('mullion_v', (0.045, 0.06, WH + 0.05), (WX + dx, WY - 0.03, WZ), M_FRAME)
for dz in (-WH / 2, 0, WH / 2):
    box('mullion_h', (WW + 0.05, 0.06, 0.045), (WX, WY - 0.03, WZ + dz), M_FRAME)
box('sill', (WW + 0.25, 0.16, 0.04), (WX, WY - 0.08, WZ - WH / 2 - 0.03), M_FRAME)
box('glass', (WW, 0.004, WH), (WX, BACK_Y + 0.09, WZ), M_GLASS)
for side in (-1, 1):                       # gathered curtains either side of the window
    for k in range(5):
        cyl('curtain', 0.035, WH + 0.55, (WX + side * (WW / 2 + 0.06 + k * 0.045), WY - 0.10 - (k % 2) * 0.025,
            WZ + 0.12), M_CURTAIN, verts=12)
cyl('rod', 0.012, WW + 0.75, (WX, WY - 0.10, WZ + WH / 2 + 0.38), M_SHADE, rot=(0, math.radians(90), 0))
SKY_Y = BACK_Y + 2.4
plane = box('sky', (6.0, 0.02, 4.0), (WX, SKY_Y, 1.6), M_SKY)
for hx_, hw_, hh_ in ((-2.3, 1.5, 1.25), (-0.4, 1.3, 1.45)):          # neighbours' houses, dark against the sky
    box('nb_house', (hw_, 0.6, hh_), (hx_, SKY_Y - 0.9, hh_ / 2 - 0.2), M_SILHOUETTE)
    bpy.ops.mesh.primitive_cone_add(radius1=hw_ * 0.62, depth=0.5, vertices=4, location=(hx_, SKY_Y - 0.9, hh_ - 0.2 + 0.25),
                                    rotation=(0, 0, math.radians(45)))
    rf = bpy.context.object; rf.scale = (1.0, 0.45, 1.0); rf.data.materials.append(M_SNOW)
    for wx_ in (-hw_ * 0.25, hw_ * 0.25):
        box('nb_win', (0.22, 0.01, 0.26), (hx_ + wx_, SKY_Y - 1.21, hh_ * 0.62 - 0.2), M_NB_WIN)
box('snow_ground', (8.0, 3.0, 0.05), (WX, SKY_Y - 1.2, -0.15), M_SNOW)
# cold window light falling into the room (invisible itself: the window shows the street)
bpy.ops.object.light_add(type='AREA', location=(WX, WY - 0.15, WZ))
wl = bpy.context.object; wl.data.shape = 'RECTANGLE'; wl.data.size = WW; wl.data.size_y = WH
wl.data.energy = 90; wl.data.color = (0.40, 0.58, 1.0); wl.rotation_euler = (math.radians(-90), 0, 0)  # shines into the room (-y)
wl.visible_camera = False

# thermostat and a clock between the window and the cabinets; a calendar by the window
box('thermostat', (0.14, 0.03, 0.14), (-0.30, WY - 0.02, 1.40), M_THERMO, bevel=0.01)
box('thermo_lcd', (0.08, 0.01, 0.045), (-0.30, WY - 0.04, 1.42), M_LCD)
cyl('clock', 0.16, 0.035, (-0.30, WY - 0.02, 1.95), M_THERMO, rot=(math.radians(90), 0, 0), verts=48)
cyl('clock_rim', 0.17, 0.03, (-0.30, WY - 0.01, 1.95), M_SHADE, rot=(math.radians(90), 0, 0), verts=48)
box('hand_h', (0.012, 0.004, 0.09), (-0.30 + 0.02, WY - 0.045, 1.95 + 0.035), M_INK, rot=(0, math.radians(-35), 0))
box('hand_m', (0.008, 0.004, 0.13), (-0.30 - 0.035, WY - 0.048, 1.95 + 0.045), M_INK, rot=(0, math.radians(40), 0))
cal = box('calendar', (0.34, 0.01, 0.48), (-2.30, WY - 0.01, 1.45), M_PAPER)
box('cal_head', (0.34, 0.012, 0.10), (-2.30, WY - 0.015, 1.64), M_STAMP)
for r in range(4):
    box('cal_row', (0.30, 0.013, 0.004), (-2.30, WY - 0.016, 1.52 - r * 0.075), M_INK)

# kitchen counter, upper cabinets and a fridge on the right of the back wall
CX0, CX1 = 0.10, 1.80
cw = CX1 - CX0
box('counter_base', (cw, 0.60, 0.86), ((CX0 + CX1) / 2, BACK_Y - 0.30, 0.43), M_CABINET)
box('counter_top', (cw + 0.04, 0.64, 0.04), ((CX0 + CX1) / 2, BACK_Y - 0.32, 0.88), M_COUNTER, bevel=0.005)
box('backsplash', (cw, 0.01, 0.55), ((CX0 + CX1) / 2, BACK_Y - 0.005, 1.17), M_TILE)
box('upper_cab', (cw, 0.34, 0.72), ((CX0 + CX1) / 2, BACK_Y - 0.17, 1.86), M_CABINET)
for k in range(4):
    dxk = CX0 + cw * (k + 0.5) / 4
    box('door_lo', (cw / 4 - 0.03, 0.012, 0.70), (dxk, BACK_Y - 0.605, 0.45), M_CABINET, bevel=0.004)
    box('door_up', (cw / 4 - 0.03, 0.012, 0.66), (dxk, BACK_Y - 0.345, 1.86), M_CABINET, bevel=0.004)
    box('handle', (0.012, 0.02, 0.10), (dxk + cw / 8 - 0.05, BACK_Y - 0.62, 0.70), M_STEEL)
    box('handle', (0.012, 0.02, 0.10), (dxk + cw / 8 - 0.05, BACK_Y - 0.36, 1.60), M_STEEL)
box('under_light', (cw - 0.1, 0.03, 0.01), ((CX0 + CX1) / 2, BACK_Y - 0.10, 1.495), M_UNDER)
bpy.ops.object.light_add(type='AREA', location=((CX0 + CX1) / 2, BACK_Y - 0.12, 1.48))
ul = bpy.context.object; ul.data.shape = 'RECTANGLE'; ul.data.size = cw - 0.1; ul.data.size_y = 0.06
ul.data.energy = 14; ul.data.color = (1.0, 0.72, 0.45); ul.visible_camera = False
# things on the counter: a kettle, a jar, a bowl of fruit, a stack of mail
cyl('kettle', 0.09, 0.20, (CX0 + 0.35, BACK_Y - 0.30, 1.00), M_STEEL)
cyl('jar', 0.06, 0.18, (CX0 + 0.75, BACK_Y - 0.22, 0.99), M_GLASSJAR)
cyl('bowl', 0.14, 0.06, (CX0 + 1.20, BACK_Y - 0.32, 0.93), M_MUG)
for k, (fx, fy) in enumerate(((-0.05, 0.0), (0.05, 0.03), (0.0, -0.05))):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.045, location=(CX0 + 1.20 + fx, BACK_Y - 0.32 + fy, 0.98))
    bpy.context.object.data.materials.append(M_FRUIT if k != 1 else M_FRUIT2)
FX = 2.22
box('fridge', (0.72, 0.68, 1.82), (FX, BACK_Y - 0.36, 0.91), M_FRIDGE, bevel=0.03)
box('fridge_gap', (0.70, 0.01, 0.01), (FX, BACK_Y - 0.705, 1.22), M_SHADE)
box('fridge_handle', (0.02, 0.03, 0.40), (FX - 0.28, BACK_Y - 0.72, 1.45), M_STEEL)
box('fridge_handle', (0.02, 0.03, 0.30), (FX - 0.28, BACK_Y - 0.72, 0.95), M_STEEL)
for k, (mx, mz, mc) in enumerate(((0.05, 1.55, M_PAPER), (0.18, 1.40, M_ENVELOPE), (-0.08, 1.35, M_PAPER))):
    box('fridge_note', (0.12, 0.004, 0.16), (FX + mx, BACK_Y - 0.703, mz), mc, rot=(0, math.radians(6 - 5 * k), 0))
# rug under the table
box('rug_edge', (2.6, 1.9, 0.008), (0.0, 0.55, 0.011), M_RUG_EDGE)
box('rug', (2.44, 1.74, 0.008), (0.0, 0.55, 0.013), M_RUG)

# ---------------------------------------------------------------- the kitchen table
TX, TY, TZ = 0.0, 0.55, 0.76
TW, TD = 1.9, 1.0
box('table_top', (TW, TD, 0.05), (TX, TY, TZ - 0.025), M_TABLE, bevel=0.008)
for sx in (-1, 1):
    for sy in (-1, 1):
        box('leg', (0.06, 0.06, TZ - 0.05), (TX + sx * (TW / 2 - 0.08), TY + sy * (TD / 2 - 0.08), (TZ - 0.05) / 2), M_TABLE)
# two chairs, pulled back, facing the table from the sides (the household is off-screen for now)
for sx in (-1, 1):
    cx = TX + sx * (TW / 2 + 0.35)
    box('seat', (0.45, 0.45, 0.04), (cx, TY, 0.46), M_CHAIR)
    box('back', (0.04, 0.45, 0.50), (cx + sx * 0.21, TY, 0.73), M_CHAIR)
    for lx in (-0.19, 0.19):
        for ly in (-0.19, 0.19):
            box('cleg', (0.035, 0.035, 0.44), (cx + lx, TY + ly, 0.22), M_CHAIR)

# pendant lamp over the table: warm 2700 K pool of light
LZ = 1.95
cyl('cord', 0.006, ROOM_H - LZ - 0.15, (TX, TY, (ROOM_H + LZ + 0.15) / 2), M_SHADE)
bpy.ops.mesh.primitive_cone_add(radius1=0.32, radius2=0.06, depth=0.28, location=(TX, TY, LZ), vertices=48)
shade = bpy.context.object; shade.name = 'shade'; shade.data.materials.append(M_SHADE)
sol = shade.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = 0.01
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(TX, TY, LZ - 0.10))
bpy.context.object.data.materials.append(M_BULB)
bpy.ops.object.light_add(type='SPOT', location=(TX, TY, LZ - 0.12))
lamp = bpy.context.object.data
lamp.energy = 900; lamp.color = (1.0, 0.70, 0.40); lamp.spot_size = math.radians(85); lamp.spot_blend = 0.45
lamp.shadow_soft_size = 0.08
bpy.ops.object.light_add(type='POINT', location=(TX, TY, LZ - 0.05))
bounce = bpy.context.object.data; bounce.energy = 45; bounce.color = (1.0, 0.75, 0.5); bounce.shadow_soft_size = 0.3

# ---------------------------------------------------------------- props on the table
# "Open Immediately" envelope, front and center, slides in at the start
env = box('envelope', (0.30, 0.17, 0.004), (TX - 0.18, TY - 0.30, TZ + 0.003), M_ENVELOPE, rot=(0, 0, math.radians(-8)))
st = text('OPEN IMMEDIATELY', (0.0, -0.045, 0.003), 0.026, M_STAMP, rot=(0, 0, 0), font=FONT_SANS, parent=env)
text('PAYMENT DUE', (0.0, 0.0, 0.003), 0.018, M_INK, rot=(0, 0, 0), font=FONT_SANS, parent=env)
box('address', (0.10, 0.032, 0.001), (-0.07, 0.05, 0.0025), M_PAPER).parent = env
env.location.x -= 0.9
env.keyframe_insert('location', frame=T(BEATS['letter_in']))
env.location.x += 0.9
env.keyframe_insert('location', frame=T(BEATS['letter_in'] + 1.2))

# stack of bills, a credit card, a paystub, a mug, a grocery bag on the floor by the table
for i in range(5):
    box('bill', (0.22, 0.29, 0.003), (TX - 0.38, TY + 0.31, TZ + 0.002 + i * 0.004), M_PAPER, rot=(0, 0, math.radians(6 - i * 4)))
box('card', (0.086, 0.054, 0.003), (TX + 0.35, TY - 0.33, TZ + 0.0015), M_CARD, bevel=0.002, rot=(0, 0, math.radians(20)))
ps = box('paystub', (0.20, 0.10, 0.002), (TX - 0.62, TY - 0.28, TZ + 0.001), M_PAPER, rot=(0, 0, math.radians(12)))
text('NET PAY', (-0.05, 0.0, 0.002), 0.016, M_INK, rot=(0, 0, 0), font=FONT_SANS, parent=ps)
mug = cyl('mug', 0.045, 0.10, (TX - 0.70, TY + 0.25, TZ + 0.05), M_MUG)
box('bag', (0.30, 0.20, 0.38), (TX + 1.45, TY - 0.15, 0.19), M_BAG)

# ---------------------------------------------------------------- the domino chain
# v6 (Dec 17, after fresh-eyes): bigger dominoes, wider spacing and a real topple. Each domino is pushed on
# its word, falls under gravity until it rests on the next one (about 45 deg while the next still stands),
# and once the book goes down the whole chain collapses into a shingled, fully fallen row.
DW, DT, DH = 0.14, 0.035, 0.22           # domino width (y), thickness (x), height
GAP = 0.19                                # hinge-to-hinge spacing along the chain (+x)
LEAN = math.degrees(math.asin(min(1.0, (GAP - DT) / DH)))   # resting lean on a standing neighbour (~45 deg)
n = len(CHAIN)
x0 = TX - TW / 2 + 0.07                   # leaves room down the table for the book, the notebook and the house
CHAIN_Y = TY + 0.02
fall0, fall_dt = BEATS['chain_start'], EP.get('fall_dt', 0.55)
FACE = -DT - 0.0009                       # the broad face that looks back up the chain (-x)
ROT_FACE = (math.radians(90), 0, math.radians(-90))   # text plane facing -x, reading toward -y
LABELS, PIVS, GLOWS = [], [], []          # per domino, for the story developments
PIP_SETS = [[(0, 0)], [(-1, -1), (1, 1)], [(-1, -1), (0, 0), (1, 1)], [(-1, -1), (1, -1), (-1, 1), (1, 1)]]
STAMPED = {d for ev in EP.get('story', []) if ev.get('do') == 'stamp' for d in ev.get('dominoes', [])}
for i, label in enumerate(CHAIN):
    piv = bpy.data.objects.new(f'piv{i}', None); sc.collection.objects.link(piv)
    piv.location = (x0 + i * GAP, CHAIN_Y, TZ)                # hinge on the leading bottom edge
    box(f'domino{i}', (DT, DW, DH), (-DT / 2, 0, DH / 2), M_IVORY, bevel=0.006).parent = piv
    box('div', (0.001, DW * 0.7, 0.004), (FACE, 0, DH * 0.42), M_PIP).parent = piv
    for py, pz in PIP_SETS[i % 4]:
        cyl('pip', 0.0085, 0.002, (FACE, -py * 0.026, DH * 0.21 + pz * 0.05), M_PIP,
            rot=(0, math.radians(90), 0), verts=16).parent = piv
    words = label.split(' ')[:2]; LABELS.append([]); PIVS.append(piv)
    size = min(0.030, min(DW * 0.88 / (0.66 * len(w)) for w in words))   # as big as fits the face, same size per domino
    stamped = i in STAMPED
    if stamped:   # v13 (Hub round 2, fix 4): the four stamped labels share one cap height (0.036 = the biggest that fits
        size = float(os.environ.get('IDH_STAMP_SIZE', '0.044'))   # v13c: 0.036 -> 0.044 (with the 64 mm stamp lens = +17 %, caps about 46 px) (fresh-eyes measured 38-41 px cap)  # two lines) and a long word is condensed to fit the face, so GROCERIES reads with the same weight
    for k, w in enumerate(words):
        z = DH * (0.81 if k == 0 else 0.63) if len(words) > 1 else DH * 0.72
        lab = text(w, (FACE, 0, z), size, M_INK, rot=ROT_FACE, font=FONT_STAMP if stamped else FONT_SANS, parent=piv)
        if stamped:
            wl = INTER_W.get(w, 0.62 * len(w))           # word width in ems (Inter ExtraBold, measured)
            # v13c: the stamp keys used to overwrite this, so a long word ran at full width; the keys now keep 'cx'.
            # Long words keep the width they had at 0.038 (edge to edge on the face), short words are not condensed
            lab['cx'] = min(1.0, 0.033 / size) if wl >= 4.5 else 1.0
            lab.scale = (lab['cx'], 1.0, 1.0)
            if lab['cx'] < 1.0:   # v13e (fresh-eyes v13d): condensing thinned GROCERIES' stems (7 px vs 10-11); grow its outline back
                lab.data.offset = float(os.environ.get('IDH_STAMP_BOLD', '0.0005'))
        # v10e (fresh-eyes, Dec 19): printed ink casts no shadow and shows no reflection in the glossy face;
        # the floating text plane doubled GROCERIES as the domino tipped (11.6-11.7 s)
        lab.visible_shadow = False; lab.visible_glossy = False
        LABELS[-1].append(lab)
    glow = box('glow', (DT * 1.02, DW * 1.02, 0.004), (-DT / 2, 0, DH - 0.003), mat(f'glow{i}', IVORY, emit=0.0, emit_rgb=RED))
    glow.parent = piv
    gm = glow.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    GLOWS.append(glow.data.materials[0].node_tree.nodes['Principled BSDF'])
    t_fall = fall0 + i * fall_dt
    gm.default_value = 0.0; gm.keyframe_insert('default_value', frame=1)   # v7: no red edge glow after the fall (read as neon)

# the last domino is the book: it stands at the end of the chain and falls flat, cover up
BOOK_W, BOOK_H, BOOK_T = 0.24, 0.32, 0.035      # 6x9 proportions, scaled to the table
bx = x0 + (n - 1) * GAP + (GAP - DT)            # near face exactly where the last domino's top lands
bpiv = bpy.data.objects.new('book_piv', None); sc.collection.objects.link(bpiv)
bpiv.location = (bx + BOOK_T, CHAIN_Y, TZ)
box('book', (BOOK_T, BOOK_W, BOOK_H), (-BOOK_T / 2, 0, BOOK_H / 2), M_PAPER, bevel=0.002).parent = bpiv
# cover on the -x side: it faces the chain while standing and the ceiling once the book is flat
hw, hh, cx_ = BOOK_W / 2, BOOK_H / 2, -BOOK_T - 0.0009
cover = bpy.data.meshes.new('cover')
cover.from_pydata([(cx_, hw, 0), (cx_, -hw, 0), (cx_, -hw, BOOK_H), (cx_, hw, BOOK_H)], [], [(0, 1, 2, 3)])
cover.uv_layers.new(name='UVMap')
for li, uv in zip(cover.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
    cover.uv_layers[0].data[li.index].uv = uv
co = bpy.data.objects.new('cover', cover); sc.collection.objects.link(co)
co.data.materials.append(image_mat('cover', os.path.join(ASSETS, 'book_cover.jpg'), rough=0.45))
co.parent = bpiv
BOOK_DELAY = 0.10   # v10: the book starts to tip 0.10 s after the last domino hits it (was a fixed 0.6 s wait)
t_book = fall0 + (n - 1) * fall_dt + 0.175 + BOOK_DELAY
BOOK_FALL, BOOK_SLIDE = 0.75, 0.13   # v10: a slower, readable fall (0.55 s was over before the eye found it); the hit pushes the book forward


def book_pose(t):
    """(hinge x, angle in rad) of the book at time t: it tips like a domino, accelerating, and slides a little."""
    u = min(1.0, max(0.0, (t - t_book) / BOOK_FALL))
    s = u * u * (3 - 2 * u)
    return bx + BOOK_T + BOOK_SLIDE * s, math.radians(90) * u * u


BOOK_FLAT = Vector((bx + BOOK_T + BOOK_SLIDE + BOOK_H / 2, CHAIN_Y, TZ + BOOK_T))


def rect(hx, ang, t_, h):
    """corners (x, z) of a slab of thickness t_ and height h hinged at its leading bottom edge hx, tipped ang rad toward +x"""
    c, s = math.cos(ang), math.sin(ang)
    return [(hx + x * c + z * s, -x * s + z * c) for x, z in ((-t_, 0), (0, 0), (0, h), (-t_, h))]


def overlap(a, b, eps=0.0006):
    """separating-axis test for two convex quads; touching within eps counts as apart"""
    for poly in (a, b):
        for k in range(4):
            (x1, z1), (x2, z2) = poly[k], poly[(k + 1) % 4]
            nx, nz = z1 - z2, x2 - x1
            pa = [nx * x + nz * z for x, z in a]; pb = [nx * x + nz * z for x, z in b]
            L = math.hypot(nx, nz)
            if max(pa) < min(pb) + eps * L or max(pb) < min(pa) + eps * L:
                return False
    return True


# the topple, simulated: gravity on a slab hinged at its edge, a push on its word, stopped by the next slab
G = 3 * 9.81 / (2 * DH)                  # angular acceleration factor of a thin slab tipping about its edge
KICK = 3.2                                # rad/s from the push
f_sim0, f_sim1 = T(fall0) - 1, T(t_book + 3.0)
SUB = 8
HITS = []
ang, vel = [0.0] * n, [0.0] * n
hinge = [x0 + i * GAP for i in range(n)]
for f in range(f_sim0, f_sim1 + 1):
    for sub in range(SUB):
        t = (f - 1 + sub / SUB) / FPS
        dt = 1.0 / (FPS * SUB)
        for i in reversed(range(n)):     # the far end first, so each slab sees where its neighbour is now
            t_fall = fall0 + i * fall_dt
            if t < t_fall:
                continue
            if vel[i] == 0.0 and ang[i] == 0.0:
                vel[i] = KICK
            vel[i] += G * math.sin(max(ang[i], 0.02)) * dt
            want = min(math.radians(90), ang[i] + vel[i] * dt)
            nxt = rect(*book_pose(t), BOOK_T, BOOK_H) if i == n - 1 else rect(hinge[i + 1], ang[i + 1], DT, DH)
            if overlap(rect(hinge[i], want, DT, DH), nxt):
                lo, hi = ang[i], want
                for _ in range(18):
                    mid = (lo + hi) / 2
                    if overlap(rect(hinge[i], mid, DT, DH), nxt):
                        hi = mid
                    else:
                        lo = mid
                if vel[i] > 0.5: HITS.append((round(t, 4), i, round(vel[i], 2)))   # an impact (for the taps in compose)
                want, vel[i] = lo, 0.0       # comes to rest against the next one
            elif want >= math.radians(90):
                vel[i] = 0.0                 # flat on the table
            ang[i] = want
    for i in range(n):
        PIVS[i].rotation_euler = (0, ang[i], 0); PIVS[i].keyframe_insert('rotation_euler', frame=f)
    hx_, a_ = book_pose((f - 1) / FPS)
    bpiv.location.x = hx_; bpiv.keyframe_insert('location', frame=f)
    bpiv.rotation_euler = (0, a_, 0); bpiv.keyframe_insert('rotation_euler', frame=f)
if os.environ.get('IDH_HITLOG'):
    json.dump({'hits': HITS, 't_book': t_book}, open(os.environ['IDH_HITLOG'], 'w'))
for ob in PIVS + [bpiv]:
    for fc in fcurves(ob):
        for kp in fc.keyframe_points:
            kp.interpolation = 'LINEAR'
# blue light on the book once it lands (blue = insight, the book)
bpy.ops.object.light_add(type='AREA', location=(BOOK_FLAT.x - 0.30, CHAIN_Y - 0.30, TZ + 0.55))
bl = bpy.context.object; bl.data.size = 0.5; bl.data.color = BLUE
bt = bpy.data.objects.new('book_target', None); sc.collection.objects.link(bt); bt.location = BOOK_FLAT
tb = bl.constraints.new('TRACK_TO'); tb.target = bt; tb.track_axis = 'TRACK_NEGATIVE_Z'; tb.up_axis = 'UP_Y'
bl.data.energy = 0; bl.data.keyframe_insert('energy', frame=T(t_book + 0.4))
bl.data.energy = 25; bl.data.keyframe_insert('energy', frame=T(t_book + 1.2))

# a small model house down the table: "a first home", pushed further away by the chain.
# v6: a proper little house (gable roof, chimney, lit windows and a door on the -y face that the house shot sees)
hx = bx + BOOK_T + 0.20     # near the book, so it has room to slide away down the table (story: move_away)
house = bpy.data.objects.new('house', None); sc.collection.objects.link(house)
house.location = (hx, CHAIN_Y + 0.27, TZ)
HB_W, HB_D, HB_H = 0.15, 0.12, 0.10
box('house_base', (HB_W + 0.05, HB_D + 0.06, 0.008), (0, 0, 0.004), mat('lawn', (0.20, 0.30, 0.14), rough=0.9)).parent = house
box('house_body', (HB_W, HB_D, HB_H), (0, 0, 0.008 + HB_H / 2), M_HOUSE, bevel=0.004).parent = house   # v13: softer bevel
rz = 0.008 + HB_H
rmesh = bpy.data.meshes.new('roof')
ov = 0.012
rmesh.from_pydata([(-HB_W / 2 - ov, -HB_D / 2 - ov, rz), (HB_W / 2 + ov, -HB_D / 2 - ov, rz), (HB_W / 2 + ov, 0, rz + 0.065),
                   (-HB_W / 2 - ov, 0, rz + 0.065), (-HB_W / 2 - ov, HB_D / 2 + ov, rz), (HB_W / 2 + ov, HB_D / 2 + ov, rz)], [],
                  [(0, 1, 2, 3), (3, 2, 5, 4), (0, 3, 4), (1, 5, 2), (0, 4, 5, 1)])
roof = bpy.data.objects.new('roof', rmesh); sc.collection.objects.link(roof); roof.data.materials.append(M_ROOF); roof.parent = house
gable = bpy.data.meshes.new('gable')
gable.from_pydata([(-HB_W / 2, -HB_D / 2 + 0.001, rz), (-HB_W / 2, HB_D / 2 - 0.001, rz), (-HB_W / 2, 0, rz + 0.06)], [], [(0, 1, 2)])
for sx_ in (-1, 1):
    g = bpy.data.objects.new('gable', gable if sx_ < 0 else gable.copy()); sc.collection.objects.link(g)
    g.data.materials.append(M_HOUSE); g.parent = house; g.scale = (sx_, 1, 1)
box('chimney', (0.022, 0.022, 0.05), (0.04, 0.025, rz + 0.045), M_ROOF).parent = house
M_HOUSE_WIN = mat('house_win', (1.0, 0.50, 0.15), emit=28.0)
FY = -HB_D / 2 - 0.0015
for wx_ in (-0.045, 0.045):
    box('house_window', (0.03, 0.003, 0.03), (wx_, FY, 0.008 + 0.065), M_HOUSE_WIN).parent = house
    box('win_bar', (0.003, 0.004, 0.03), (wx_, FY - 0.0005, 0.008 + 0.065), M_FRAME).parent = house
box('house_door', (0.028, 0.003, 0.05), (0.0, FY, 0.008 + 0.025), M_ROOF).parent = house
box('house_win_side', (0.003, 0.03, 0.03), (-HB_W / 2 - 0.0015, 0.0, 0.008 + 0.065), M_HOUSE_WIN).parent = house   # seen from the chain
# v13 (Hub round 2, fix 6: "add window frames, roof texture and bevels so it matches the real props")
M_TRIM = mat('house_trim', (0.93, 0.91, 0.86), rough=0.5)
M_SHINGLE = mat('shingle', (0.36, 0.13, 0.06), rough=0.8)
for wx_ in (-0.045, 0.045):          # a raised white frame and a sill round each front window
    for dz_, sz_ in ((0.0165, (0.038, 0.004, 0.004)), (-0.0165, (0.038, 0.004, 0.004))):
        box('win_frame', sz_, (wx_, FY - 0.001, 0.008 + 0.065 + dz_), M_TRIM, bevel=0.0008).parent = house
    for dx_ in (-0.0175, 0.0175):
        box('win_frame', (0.004, 0.004, 0.037), (wx_ + dx_, FY - 0.001, 0.008 + 0.065), M_TRIM, bevel=0.0008).parent = house
    box('win_sill', (0.044, 0.008, 0.004), (wx_, FY - 0.003, 0.008 + 0.065 - 0.021), M_TRIM, bevel=0.0008).parent = house
    box('win_bar_h', (0.03, 0.004, 0.003), (wx_, FY - 0.0005, 0.008 + 0.065), M_FRAME).parent = house
for dx_, sz_ in ((-0.016, (0.004, 0.004, 0.054)), (0.016, (0.004, 0.004, 0.054))):
    box('door_frame', sz_, (dx_, FY - 0.001, 0.008 + 0.027), M_TRIM, bevel=0.0008).parent = house
box('door_frame', (0.036, 0.004, 0.004), (0.0, FY - 0.001, 0.008 + 0.052), M_TRIM, bevel=0.0008).parent = house
cyl('door_knob', 0.0022, 0.004, (0.008, FY - 0.003, 0.008 + 0.024), M_FRAME, rot=(math.radians(90), 0, 0), verts=12).parent = house
box('step', (0.04, 0.012, 0.006), (0.0, FY - 0.006, 0.008 + 0.003), M_TRIM, bevel=0.001).parent = house
for sx_ in (-1, 1):                  # corner boards
    for sy_ in (-1, 1):
        box('corner', (0.004, 0.004, HB_H), (sx_ * (HB_W / 2 + 0.0005), sy_ * (HB_D / 2 + 0.0005), 0.008 + HB_H / 2), M_TRIM).parent = house
_sl = math.atan2(0.065, HB_D / 2 + ov); _run = math.hypot(0.065, HB_D / 2 + ov)
for side in (-1, 1):                 # shingle courses on both roof slopes (raised strips with a drip edge)
    for k in range(6):
        u = (k + 0.5) / 6.0
        y_ = side * (HB_D / 2 + ov) * (1 - u); z_ = rz + 0.065 * u + 0.0022
        box('shingle', (HB_W + 2 * ov + 0.002, _run / 6.0 * 0.92, 0.0025), (0, y_, z_), M_SHINGLE,
            rot=(side * _sl, 0, 0)).parent = house
box('ridge', (HB_W + 2 * ov + 0.004, 0.010, 0.006), (0, 0, rz + 0.066), M_SHINGLE, bevel=0.001).parent = house
for side in (-1, 1):
    box('fascia', (HB_W + 2 * ov + 0.004, 0.004, 0.006), (0, side * (HB_D / 2 + ov), rz - 0.001), M_TRIM).parent = house
bpy.ops.object.light_add(type='POINT', location=(0, -HB_D / 2 - 0.03, 0.07))
hl = bpy.context.object; hl.data.energy = 1.5; hl.data.color = (1.0, 0.7, 0.4); hl.data.shadow_soft_size = 0.02; hl.parent = house

# ---------------------------------------------------------------- 3D storytelling (Sam, Dec 16)
# The narration builds the world: every development the voice mentions happens on screen, on its word.
# Each episode lists them in episodes.json "story" as {"at": seconds, "do": action, ..., "say": the words it shows}.
AMBER = (1.0, 0.55, 0.08)    # warning (WORLD.md palette)


def key_scale(ob, f, v):
    cx = ob.get('cx', 1.0) if hasattr(ob, 'get') else 1.0
    ob.scale = (v * cx, v, v); ob.keyframe_insert('scale', frame=f)


def notebook_prop():
    nb = bpy.data.objects.new('notebook', None); sc.collection.objects.link(nb)
    box('nb_page', (0.15, 0.20, 0.006), (0, 0, 0.003), M_PAPER, bevel=0.002).parent = nb
    box('nb_spine', (0.15, 0.012, 0.008), (0, 0.096, 0.004), M_INK).parent = nb
    # the book camera looks along +x, so text runs along -y with its top toward +x
    if not os.environ.get('IDH_NB_NONUM'):   # v13b: the end-state tail still leaves the (unspoken) numbers off the page
        text('$500', (0.04, 0.0, 0.0065), 0.034, M_INK, rot=(0, 0, math.radians(-90)), font=FONT_SERIF, parent=nb)
    if not os.environ.get('IDH_NB_NONUM'):
        text('$70', (-0.035, 0.0, 0.0065), 0.034, mat('nb_red', RED, rough=0.6), rot=(0, 0, math.radians(-90)), font=FONT_SERIF, parent=nb)
    box('nb_rule', (0.002, 0.11, 0.001), (0.005, 0.0, 0.0062), M_INK).parent = nb
    cyl('pencil', 0.004, 0.15, (-0.06, -0.01, 0.009), mat('pencil', (0.95, 0.70, 0.15), rough=0.5), rot=(math.radians(90), 0, math.radians(8))).parent = nb
    return nb


for ev in EP.get('story', []):
    t, do = ev['at'], ev['do']
    if do == 'drop_in':            # a cost is set down on the table as it is named
        piv = PIVS[ev['domino']]; z = piv.location.z
        piv.location.z = z + 1.6; piv.keyframe_insert('location', frame=1); piv.keyframe_insert('location', frame=T(t) - 1)   # out of shot
        piv.location.z = z + 0.30; piv.keyframe_insert('location', frame=T(t))
        piv.location.z = z; piv.keyframe_insert('location', frame=T(t + 0.30))
    elif do == 'warn':             # costs that are owed: top edges glow a soft amber until they fall
        for i in ev['dominoes']:
            b = GLOWS[i]; col = b.inputs['Emission Color']; st_ = b.inputs['Emission Strength']
            col.default_value = (*AMBER, 1); col.keyframe_insert('default_value', frame=1)
            st_.default_value = 0.0; st_.keyframe_insert('default_value', frame=T(t))
            st_.default_value = 1.2; st_.keyframe_insert('default_value', frame=T(t + 0.35))   # a soft amber warning, off once it falls
            st_.keyframe_insert('default_value', frame=T(fall0 + i * fall_dt) - 1)
            st_.default_value = 0.0; st_.keyframe_insert('default_value', frame=T(fall0 + i * fall_dt) + 6)
    elif do == 'print_labels':     # "nobody prints what it really costs": the hidden costs print onto their dominoes
        for k, i in enumerate(ev['dominoes']):
            for lab in LABELS[i]:
                t0 = t + k * ev.get('dt', 0.2)          # v7: stamped on, with a little overshoot, so the print reads
                key_scale(lab, 1, 0.0); key_scale(lab, T(t0), 0.0)
                key_scale(lab, T(t0 + 0.10), 1.25); key_scale(lab, T(t0 + 0.20), 1.0)
    elif do == 'stamp':            # v9 (Hub, Dec 18): "nobody prints what it really costs" gets its own effect.
        # The faces stay blank through "nobody"; on "prints" each hidden cost is STAMPED on in rust ink (the domino
        # jolts down under the stamp), and on "costs" every stamped label flashes rust together: the punch of the beat.
        flash = ev.get('flash')
        for k, i in enumerate(ev['dominoes']):
            t0 = t + k * ev.get('dt', 0.10)
            m = mat(f'ink_stamp{i}', CHARCOAL, rough=0.6, spec=0.1, emit=0.0, emit_rgb=RUST)
            em = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            bc = m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
            for lab in LABELS[i]:
                lab.data.materials.clear(); lab.data.materials.append(m)
                key_scale(lab, 1, 0.0); key_scale(lab, T(t0), 0.0)
                key_scale(lab, T(t0 + 0.07), float(os.environ.get('IDH_STAMP_OVER', '1.10'))); key_scale(lab, T(t0 + 0.17), 1.0)   # v13e: 1.30 pushed labels past their face edges for 2-3 frames
            if ev.get('ink') == 'rust':
                # v10e (fresh-eyes, Dec 19): the emission pulses read pale salmon. Now the ink lands deep rust (a little
                # glow, no blow-out), settles to charcoal within 0.3 s, and there is one pulse per label, no second flash.
                keys = [(1, 0.0), (T(t0), 0.0), (T(t0) + 1, 0.6), (T(t0 + 0.30), 0.0)]
                for f_, c in ((1, RUST), (T(t0 + 0.12), RUST), (T(t0 + 0.30), CHARCOAL)):
                    bc.default_value = (*c, 1); bc.keyframe_insert('default_value', frame=f_)
            else:
                keys = [(1, 0.0), (T(t0), 0.0), (T(t0) + 1, 8.0), (T(t0 + 0.35), 0.0)]
                if flash:
                    keys += [(T(flash) - 1, 0.0), (T(flash) + 1, 12.0), (T(flash + 0.25), 0.0)]
            for f_, v in keys:
                em.default_value = v; em.keyframe_insert('default_value', frame=f_)
            piv = PIVS[i]; z = piv.location.z
            piv.keyframe_insert('location', frame=T(t0) - 1)
            piv.location.z = z - 0.006; piv.keyframe_insert('location', frame=T(t0) + 1)
            piv.location.z = z; piv.keyframe_insert('location', frame=T(t0 + 0.12))
    elif do == 'move_away':        # the goal moves away (Ch 10): the first home slides down the table, its lights go out
        # v7: it slides all the way to the table's edge, its lights fade out on the way, then it tips off and is gone
        dur = ev.get('dur', 1.0)
        edge_x = TX + TW / 2 + 0.03
        house.keyframe_insert('location', frame=T(t)); house.keyframe_insert('rotation_euler', frame=T(t))
        house.location.x = edge_x; house.keyframe_insert('location', frame=T(t + dur))
        house.keyframe_insert('rotation_euler', frame=T(t + dur))
        # v11b: it tips over the edge and drops out of frame fast (gravity), so the drop reads as the punch-line impact
        tip, gone = ev.get('tip', 0.30), ev.get('gone', 0.55)
        house.rotation_euler = (0, math.radians(75), 0); house.location.x = edge_x + 0.10; house.location.z = TZ - 0.12
        house.keyframe_insert('rotation_euler', frame=T(t + dur + tip)); house.keyframe_insert('location', frame=T(t + dur + tip))
        if ev.get('land'):    # v11b: it lands on its side on the floor in frame (a small bounce) and stays there
            for dt_, rot, z in ((gone, 90, 0.105), (gone + 0.08, 97, 0.125), (gone + 0.16, 90, 0.105)):
                house.rotation_euler = (0, math.radians(rot), 0); house.location.z = z
                house.location.x = edge_x + ev.get('land_dx', 0.16); house.location.y = CHAIN_Y + 0.27 + ev.get('land_dy', 0.0)
                house.keyframe_insert('rotation_euler', frame=T(t + dur + dt_)); house.keyframe_insert('location', frame=T(t + dur + dt_))
        else:
            house.rotation_euler = (0, math.radians(110), 0); house.location.x = edge_x + 0.16; house.location.z = TZ - 0.80
            house.keyframe_insert('rotation_euler', frame=T(t + dur + gone)); house.keyframe_insert('location', frame=T(t + dur + gone))
        e = M_HOUSE_WIN.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        for frac, v in ((0.15, 28.0), (0.40, 9.0), (0.60, 3.0), (0.80, 0.8), (0.95, 0.0)):
            e.default_value = v; e.keyframe_insert('default_value', frame=T(t + dur * frac))
            hl.data.energy = 1.5 * v / 28.0; hl.data.keyframe_insert('energy', frame=T(t + dur * frac))
    elif do == 'notebook':         # "a finance student": his notebook with the book's math slides in beside the book
        nb = notebook_prop(); home = Vector((BOOK_FLAT.x + ev.get('dx', 0.0), CHAIN_Y + ev.get('dy', -0.22), TZ))
        nb.location = home + Vector((0, -0.45, 0)); nb.keyframe_insert('location', frame=1); nb.keyframe_insert('location', frame=T(t))
        nb.location = home; nb.keyframe_insert('location', frame=T(t + 0.5))
    elif do == 'book_glow':        # "I wrote the book on it": the blue light on the book swells
        bl.data.keyframe_insert('energy', frame=T(t))
        bl.data.energy = ev.get('energy', 45); bl.data.keyframe_insert('energy', frame=T(t + 0.6))
    elif do == 'beat':             # a development built elsewhere in the scene (letter, chain, cover) or added in compose
        pass
    else:
        raise ValueError(f'unknown story action {do}')

# ---------------------------------------------------------------- world: winter night outside the cutaway
world = bpy.data.worlds.new('night'); sc.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.004, 0.006, 0.014, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = 1.0

# ---------------------------------------------------------------- camera: shots keyed to the beats
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 40; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.8
target = bpy.data.objects.new('target', None); sc.collection.objects.link(target)
tr = cam.constraints.new('TRACK_TO'); tr.target = target; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
cam.data.dof.focus_object = target

CHAIN_END = x0 + (n - 1) * GAP
SHOTS = {   # name -> (camera location, target location, lens)
    'letter':  (Vector((TX - 0.20, TY - 0.62, TZ + 0.50)), Vector((TX - 0.18, TY - 0.30, TZ)), 50),
    'row':     (Vector((x0 - 0.48, CHAIN_Y - 0.36, TZ + 0.22)), Vector((x0 + 0.10, CHAIN_Y, TZ + 0.11)), 40),
    'row_to':  (Vector((x0 + GAP * 1.43 - 0.48, CHAIN_Y - 0.36, TZ + 0.24)), None, 40),   # v10: shot ends at 8.06 (same drift speed)
    # v10: the stamp beat gets its own shot: high three-quarter view of dominoes 2-5, so all four stamped labels read
    # v13 (Hub round 2, fix 4): lower and longer lens, so every stamped label is >= 40 px cap height at 1080 wide
    # (measured 40-41 px in a 66 mm test) and all four sit above the caption band; was (-0.62, -0.42, 0.95) -> 2.9, 46 mm
    'stamp':   (Vector((x0 + GAP * 1.22 - 0.62, CHAIN_Y - 0.42, TZ + 0.92)), Vector((x0 + GAP * 3.32, CHAIN_Y + 0.02, TZ - 0.08)), float(os.environ.get('IDH_STAMP_LENS', '64'))),   # v13c: 67 -> 64 mm, room for bigger labels
    # v10c: the stamp shot trucks sideways instead of pushing in (a push-in carried GROCERIES under the captions)
    'stamp_to': (Vector((x0 + GAP * 1.32 - 0.62, CHAIN_Y - 0.42, TZ + 0.92)), None, float(os.environ.get('IDH_STAMP_LENS', '64'))),   # v13: a small sideways truck at the same height
    # v6: three-quarter view from behind and above, so the labels face the camera and tip up toward it as they fall
    'follow':  (Vector((x0 - 0.40, CHAIN_Y - 0.40, TZ + 0.42)), Vector((x0 + 0.02, CHAIN_Y, TZ + 0.10)), 50),
    'follow_to': (Vector((bx - 0.40, CHAIN_Y - 0.40, TZ + 0.42)), None, 50),
    # v7: high, from the start of the chain, looking down the whole fallen row into the book (a leading line for 9:16) (same look as the close-ups)
    'wide':    (Vector((x0 - 0.62, CHAIN_Y - 0.50, TZ + 0.78)), Vector((bx + 0.15, CHAIN_Y + 0.02, TZ + 0.0)), 28),
    'book':    (Vector((BOOK_FLAT.x - 0.36, CHAIN_Y, TZ + 0.62)), BOOK_FLAT, 50),
    # v6: from the front, the book in the foreground; the model house slides across the frame and its lights go out
    'house':   (Vector((hx + 0.08, CHAIN_Y - 0.30, TZ + 0.23)), Vector((hx + 0.08, CHAIN_Y + 0.27, TZ + 0.05)), 22),
    # v11b (fresh-eyes v11, punch line): the camera follows the house to the table edge and arrives (then holds) as it
    # tips, framed so its fall off the edge happens in frame on "tomorrow"; a 4th item = arrival time (s)
    'house_to': (Vector((TX + TW / 2 + 0.06, CHAIN_Y - 0.42, TZ + 0.52)), Vector((TX + TW / 2 + 0.08, CHAIN_Y + 0.40, TZ - 0.38)), 28, 19.50),
    # v13 (Hub round 2, fix 1): after the landing the camera drops in on the house on the floor (from 19.90, settled by
    # 20.30, then holds): it fills a third of the frame or more, and the blurred table edge leaves the shot
    'house_land': (Vector((TX + TW / 2 + 0.20, CHAIN_Y + 0.12, 0.62)), Vector((TX + TW / 2 + 0.13, CHAIN_Y + 0.69, 0.07)), 40, 19.90, 20.30),
}
# v13b (fresh-eyes v13b): end-state shots for the tail, so it is not a repeat of the 15 s wide angle
SHOTS['endwide'] = (Vector((bx - 0.55, CHAIN_Y - 0.40, TZ + 0.70)), Vector((bx + 0.14, CHAIN_Y + 0.02, TZ + 0.0)), 34)   # chosen (test 'h')
SHOTS['endwide_a'] = (Vector((bx + 0.55, CHAIN_Y + 0.30, TZ + 0.50)), Vector((bx - 0.40, CHAIN_Y - 0.02, TZ + 0.0)), 32)
SHOTS['endwide_b'] = (Vector(((x0 + bx) / 2 - 0.10, CHAIN_Y - 0.95, TZ + 0.42)), Vector((bx - 0.20, CHAIN_Y + 0.02, TZ + 0.02)), 30)
if os.environ.get('IDH_ENDCAM'):   # framing tests: x,y,z (from the book), tx,ty,tz (from the book), lens
    _e = [float(v) for v in os.environ['IDH_ENDCAM'].split(',')]
    SHOTS['endwide_t'] = (Vector((bx + _e[0], CHAIN_Y + _e[1], TZ + _e[2])), Vector((bx + _e[3], CHAIN_Y + _e[4], TZ + _e[5])), _e[6])
if os.environ.get('IDH_STAMP_TEST'):   # framing tests: dx,dy,dz (camera from domino 1.0), target domino index, lens
    _v = [float(v) for v in os.environ['IDH_STAMP_TEST'].split(',')]
    SHOTS['stamp'] = (Vector((x0 + GAP * 1.0 + _v[0], CHAIN_Y + _v[1], TZ + _v[2])), Vector((x0 + GAP * _v[3], CHAIN_Y + (_v[6] if len(_v) > 6 else 0.0), TZ + (_v[5] if len(_v) > 5 else 0.11))), _v[4])
if os.environ.get('IDH_FORCE_CAM'):   # v13 tail: one camera for the whole timeline (e.g. the wide on the end state)
    EP['camera'] = [[os.environ['IDH_FORCE_CAM'], 0.0, float(EP.get('length', 31.0))]]
PUSH = 0.10   # each shot creeps 10% toward its subject (the series' slow push)


def key_cam(loc, tgt, lens, f):
    cam.location = loc; cam.keyframe_insert('location', frame=f)
    target.location = tgt; target.keyframe_insert('location', frame=f)
    cam.data.lens = lens; cam.data.keyframe_insert('lens', frame=f)


for name, ta, tb_ in EP['camera']:     # [shot, start s, end s]; a new shot is a hard cut
    loc, tgt, lens = SHOTS[name]
    to = SHOTS.get(name + '_to')
    end_loc = to[0] if to else loc.lerp(tgt, PUSH)
    end_tgt = (to[1] if to[1] is not None else tgt + (end_loc - loc)) if to else tgt   # a travelling shot keeps its angle
    key_cam(loc, tgt, lens, T(ta))
    end_lens = to[2] if to and len(to) > 3 else lens        # v11b: a travelling shot can also change lens
    if to and len(to) > 3:                                   # v11b: arrive at to[3], then hold
        key_cam(end_loc, end_tgt, end_lens, T(to[3]))
    land = SHOTS.get(name + '_land')
    if land:                                                 # v13: hold, then a second move onto the landed house
        key_cam(end_loc, end_tgt, end_lens, T(land[3])); end_loc, end_tgt, end_lens = land[0], land[1], land[2]
        key_cam(end_loc, end_tgt, end_lens, T(land[4]))
    key_cam(end_loc, end_tgt, end_lens, max(T(ta) + 1, T(tb_) - 1))
# the wide shot gets a soft fill from the camera side and a little more exposure (v5 wide was dim, mean < 80/255)
bpy.ops.object.light_add(type='AREA', location=(0.4, -1.6, 2.3))
fl = bpy.context.object; fl.data.size = 2.0; fl.data.color = (1.0, 0.86, 0.70); fl.visible_camera = False
ft = bpy.data.objects.new('fill_target', None); sc.collection.objects.link(ft); ft.location = (0, 0.9, 0.9)
fc_ = fl.constraints.new('TRACK_TO'); fc_.target = ft; fc_.track_axis = 'TRACK_NEGATIVE_Z'; fc_.up_axis = 'UP_Y'
fl.data.energy = 0.0; fl.data.keyframe_insert('energy', frame=1)
for name, ta, tb_ in EP['camera']:
    if name == 'wide':
        fl.data.energy = 0.0; fl.data.keyframe_insert('energy', frame=T(ta) - 1)
        fl.data.energy = 0.0;   # v7: no fill (it made the wide look flat and pastel)
        fl.data.keyframe_insert('energy', frame=T(ta))
        fl.data.keyframe_insert('energy', frame=T(tb_) - 1)
        fl.data.energy = 0.0; fl.data.keyframe_insert('energy', frame=T(tb_))
for fc in fcurves(fl.data):
    for kp in fc.keyframe_points:
        kp.interpolation = 'CONSTANT'
# v13 (Hub round 2, fix 1): a warm key on the floor where the house lands, only in the house shot, so the landed
# house reads against the dark floor (it is the punch line)
if 'house_land' in SHOTS:
    _lt = SHOTS['house_land'][1]
    bpy.ops.object.light_add(type='SPOT', location=(_lt.x - 0.10, _lt.y - 0.35, 0.95))
    hk = bpy.context.object; hk.data.color = (1.0, 0.80, 0.58); hk.data.spot_size = math.radians(40); hk.data.spot_blend = 0.6
    hk.data.shadow_soft_size = 0.12
    hkt = bpy.data.objects.new('house_key_target', None); sc.collection.objects.link(hkt); hkt.location = _lt
    _c = hk.constraints.new('TRACK_TO'); _c.target = hkt; _c.track_axis = 'TRACK_NEGATIVE_Z'; _c.up_axis = 'UP_Y'
    hk.data.energy = 0.0; hk.data.keyframe_insert('energy', frame=1)
    for name, ta, tb_ in EP['camera']:
        if name == 'house':
            hk.data.keyframe_insert('energy', frame=T(ta) - 1)
            hk.data.energy = float(os.environ.get('IDH_HOUSE_KEY', '60')); hk.data.keyframe_insert('energy', frame=T(ta))
            hk.data.keyframe_insert('energy', frame=T(tb_) - 1)
            hk.data.energy = 0.0; hk.data.keyframe_insert('energy', frame=T(tb_))
    for fc in fcurves(hk.data):
        for kp in fc.keyframe_points:
            kp.interpolation = 'CONSTANT'
FSTOP = {'row': 4.5, 'follow': 4.0, 'house': 8.0, 'stamp': 8.0}   # deeper focus where several things must read at once
for name, ta, tb_ in EP['camera']:
    cam.data.dof.aperture_fstop = FSTOP.get(name, 2.8); cam.data.dof.keyframe_insert('aperture_fstop', frame=T(ta))
for fc in fcurves(cam.data):
    for kp in fc.keyframe_points:
        kp.interpolation = 'CONSTANT'
for ob in (cam, target, cam.data):
    for fc in fcurves(ob):
        if 'aperture' in fc.data_path:
            continue                      # focus changes on the cut, not across the shot
        for kp in fc.keyframe_points:
            kp.interpolation = 'LINEAR'

# ---------------------------------------------------------------- render settings
sc.render.engine = 'CYCLES'
cy = sc.cycles
cy.samples = samples; cy.use_denoising = True; cy.max_bounces = 6
if os.environ.get('IDH_GPU') == '1':
    prefs = bpy.context.preferences.addons['cycles'].preferences
    for backend in ('OPTIX', 'CUDA'):
        try:
            prefs.compute_device_type = backend; prefs.get_devices()
            if any(d.type == backend for d in prefs.devices):
                for d in prefs.devices:
                    d.use = d.type == backend
                cy.device = 'GPU'; break
        except Exception:
            pass
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = res_pct
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Medium High Contrast' if 'AgX - Medium High Contrast' in [
    i.identifier for i in sc.view_settings.bl_rna.properties['look'].enum_items] else 'None'
sc.view_settings.exposure = 0.0
fmt = os.environ.get('IDH_FMT', 'JPEG')
sc.render.image_settings.file_format = fmt
if fmt == 'JPEG':
    sc.render.image_settings.quality = 92

if os.environ.get('IDH_SAVE'):
    bpy.ops.wm.save_as_mainfile(filepath=os.environ['IDH_SAVE'])

frames = [int(x) for x in os.environ['IDH_FRAMES'].split(',')] if os.environ.get('IDH_FRAMES') else range(f0, f1 + 1, step)
os.makedirs(out_dir, exist_ok=True)
ext = 'jpg' if fmt == 'JPEG' else 'png'
# v10: IDH_TIMES = comma list of exact scene times in ms; each is rendered at its own (sub)frame and saved as oNNNNNN.jpg,
# so the compose can show one fresh frame per video frame where the picture is retimed (no held or blended frames)
jobs = [(int(ms), f'o{int(ms):06d}') for ms in os.environ['IDH_TIMES'].split(',')] if os.environ.get('IDH_TIMES') else [(None, f'f{f:04d}') for f in frames]
for ms, stem in jobs:
    path = os.path.join(out_dir, f'{stem}.{ext}')
    if os.path.exists(path):
        continue
    if ms is None:
        sc.frame_set(int(stem[1:]))
    else:
        x = ms / 1000.0 * FPS + 1; fi = int(math.floor(x)); sc.frame_set(fi, subframe=x - fi)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print('frame', stem, 'done', flush=True)
