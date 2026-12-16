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


FONT_SERIF = os.path.join(ASSETS, 'fonts', 'LiberationSerif-Bold.ttf')
FONT_SANS = os.path.join(ASSETS, 'fonts', 'Inter-Bold.otf')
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
M_WALL = mat('wall', WALL, rough=0.9, spec=0.1)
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

# ---------------------------------------------------------------- the room (cutaway, open to camera at -y)
ROOM_W, ROOM_D, ROOM_H = 5.2, 4.0, 2.7
box('floor', (ROOM_W, ROOM_D, 0.02), (0, 0.6, 0.0), M_FLOOR)
box('slab', (ROOM_W + 0.3, ROOM_D + 0.2, 0.30), (0, 0.6, -0.16), M_SECTION)             # cut floor slab
box('wall_back', (ROOM_W + 0.3, 0.18, ROOM_H), (0, 0.6 + ROOM_D / 2 + 0.09, ROOM_H / 2), M_WALL)
box('wall_left', (0.18, ROOM_D + 0.2, ROOM_H), (-ROOM_W / 2 - 0.09, 0.6, ROOM_H / 2), M_WALL)
box('wall_right', (0.18, ROOM_D + 0.2, ROOM_H), (ROOM_W / 2 + 0.09, 0.6, ROOM_H / 2), M_WALL)
box('ceiling', (ROOM_W + 0.3, ROOM_D + 0.2, 0.25), (0, 0.6, ROOM_H + 0.125), M_SECTION)
# baseboard
box('base_back', (ROOM_W, 0.03, 0.10), (0, 0.6 + ROOM_D / 2 - 0.015, 0.05), M_FRAME)

# window in the back wall: cold winter blue night, mullions, sill
WX, WZ, WW, WH = -1.35, 1.55, 1.25, 1.15
WY = 0.6 + ROOM_D / 2 - 0.005
box('window_glow', (WW, 0.02, WH), (WX, WY, WZ), M_WINDOW)
for dx in (-WW / 2, 0, WW / 2):
    box('mullion_v', (0.045, 0.06, WH + 0.05), (WX + dx, WY - 0.03, WZ), M_FRAME)
for dz in (-WH / 2, 0, WH / 2):
    box('mullion_h', (WW + 0.05, 0.06, 0.045), (WX, WY - 0.03, WZ + dz), M_FRAME)
box('sill', (WW + 0.25, 0.16, 0.04), (WX, WY - 0.08, WZ - WH / 2 - 0.03), M_FRAME)
# cold window light falling into the room
bpy.ops.object.light_add(type='AREA', location=(WX, WY - 0.15, WZ))
wl = bpy.context.object; wl.data.shape = 'RECTANGLE'; wl.data.size = WW; wl.data.size_y = WH
wl.data.energy = 90; wl.data.color = (0.40, 0.58, 1.0); wl.rotation_euler = (math.radians(-90), 0, 0)  # shines into the room (-y)

# thermostat on the back wall (a cost that lives on the wall)
box('thermostat', (0.14, 0.03, 0.14), (0.95, WY - 0.02, 1.45), M_THERMO, bevel=0.01)
box('thermo_lcd', (0.08, 0.01, 0.045), (0.95, WY - 0.04, 1.47), M_LCD)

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
    box('bill', (0.22, 0.29, 0.003), (TX + 0.62, TY + 0.22, TZ + 0.002 + i * 0.004), M_PAPER, rot=(0, 0, math.radians(6 - i * 4)))
box('card', (0.086, 0.054, 0.003), (TX + 0.35, TY - 0.33, TZ + 0.0015), M_CARD, bevel=0.002, rot=(0, 0, math.radians(20)))
ps = box('paystub', (0.20, 0.10, 0.002), (TX - 0.62, TY - 0.28, TZ + 0.001), M_PAPER, rot=(0, 0, math.radians(12)))
text('NET PAY', (-0.05, 0.0, 0.002), 0.016, M_INK, rot=(0, 0, 0), font=FONT_SANS, parent=ps)
mug = cyl('mug', 0.045, 0.10, (TX - 0.70, TY + 0.25, TZ + 0.05), M_MUG)
box('bag', (0.30, 0.20, 0.38), (TX + 1.45, TY - 0.15, 0.19), M_BAG)

# ---------------------------------------------------------------- the domino chain
DW, DT, DH = 0.10, 0.035, 0.20           # domino width (y), thickness (x), height
GAP = 0.12                                # hinge-to-hinge spacing along the chain (+x)
LEAN = math.degrees(math.asin(min(1.0, (GAP - DT) / DH)))   # tips until it rests on the next one
n = len(CHAIN)
x0 = TX - ((n + 2) * GAP) / 2
CHAIN_Y = TY + 0.02
fall0, fall_dt = BEATS['chain_start'], EP.get('fall_dt', 0.55)
FACE = -DT - 0.0009                       # the broad face that looks back up the chain (-x)
ROT_FACE = (math.radians(90), 0, math.radians(-90))   # text plane facing -x, reading toward -y
LABELS, PIVS, GLOWS = [], [], []          # per domino, for the story developments
PIP_SETS = [[(0, 0)], [(-1, -1), (1, 1)], [(-1, -1), (0, 0), (1, 1)], [(-1, -1), (1, -1), (-1, 1), (1, 1)]]
for i, label in enumerate(CHAIN):
    piv = bpy.data.objects.new(f'piv{i}', None); sc.collection.objects.link(piv)
    piv.location = (x0 + i * GAP, CHAIN_Y, TZ)                # hinge on the leading bottom edge
    box(f'domino{i}', (DT, DW, DH), (-DT / 2, 0, DH / 2), M_IVORY, bevel=0.006).parent = piv
    box('div', (0.001, DW * 0.7, 0.004), (FACE, 0, DH * 0.42), M_PIP).parent = piv
    for py, pz in PIP_SETS[i % 4]:
        cyl('pip', 0.0075, 0.002, (FACE, -py * 0.022, DH * 0.21 + pz * 0.05), M_PIP,
            rot=(0, math.radians(90), 0), verts=16).parent = piv
    words = label.split(' '); LABELS.append([]); PIVS.append(piv)
    for k, w in enumerate(words[:2]):
        z = DH * (0.80 if k == 0 else 0.62) if len(words) > 1 else DH * 0.70
        LABELS[-1].append(text(w, (FACE, 0, z), 0.019 if len(w) <= 6 else (0.016 if len(w) <= 8 else 0.0135), M_INK, rot=ROT_FACE, font=FONT_SANS, parent=piv))
    glow = box('glow', (DT * 1.02, DW * 1.02, 0.006), (-DT / 2, 0, DH - 0.004), mat(f'glow{i}', IVORY, emit=0.0, emit_rgb=RED))
    glow.parent = piv
    gm = glow.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    GLOWS.append(glow.data.materials[0].node_tree.nodes['Principled BSDF'])
    t_fall = fall0 + i * fall_dt
    piv.rotation_euler = (0, 0, 0); piv.keyframe_insert('rotation_euler', frame=T(t_fall))
    piv.rotation_euler = (0, math.radians(LEAN), 0); piv.keyframe_insert('rotation_euler', frame=T(t_fall + 0.42))
    if i == n - 1:   # the last cost lies down on the book once the book is flat
        piv.keyframe_insert('rotation_euler', frame=T(fall0 + n * fall_dt + 0.15))
        piv.rotation_euler = (0, math.radians(90), 0); piv.keyframe_insert('rotation_euler', frame=T(fall0 + n * fall_dt + 0.6))
    gm.default_value = 0.0; gm.keyframe_insert('default_value', frame=T(t_fall))
    gm.default_value = 6.0; gm.keyframe_insert('default_value', frame=T(t_fall + 0.3))
    gm.default_value = 2.0; gm.keyframe_insert('default_value', frame=T(t_fall + 1.5))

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
t_book = fall0 + n * fall_dt
bpiv.rotation_euler = (0, 0, 0); bpiv.keyframe_insert('rotation_euler', frame=T(t_book))
bpiv.rotation_euler = (0, math.radians(90), 0); bpiv.keyframe_insert('rotation_euler', frame=T(t_book + 0.55))
BOOK_SLIDE = 0.13   # the hit pushes the book forward, so the last cost lies flat on the table at its edge
bpiv.keyframe_insert('location', frame=T(t_book))
bpiv.location.x += BOOK_SLIDE; bpiv.keyframe_insert('location', frame=T(t_book + 0.55))
BOOK_FLAT = Vector((bx + BOOK_T + BOOK_SLIDE + BOOK_H / 2, CHAIN_Y, TZ + BOOK_T))
# blue light on the book once it lands (blue = insight, the book)
bpy.ops.object.light_add(type='AREA', location=(BOOK_FLAT.x - 0.30, CHAIN_Y - 0.30, TZ + 0.55))
bl = bpy.context.object; bl.data.size = 0.5; bl.data.color = BLUE
bt = bpy.data.objects.new('book_target', None); sc.collection.objects.link(bt); bt.location = BOOK_FLAT
tb = bl.constraints.new('TRACK_TO'); tb.target = bt; tb.track_axis = 'TRACK_NEGATIVE_Z'; tb.up_axis = 'UP_Y'
bl.data.energy = 0; bl.data.keyframe_insert('energy', frame=T(t_book + 0.4))
bl.data.energy = 25; bl.data.keyframe_insert('energy', frame=T(t_book + 1.2))

# a small model house at the end of the table: "a first home", pushed further away by the chain
hx = bx + BOOK_T + 0.20     # near the book, so it has room to slide away down the table (story: move_away)
house = bpy.data.objects.new('house', None); sc.collection.objects.link(house)
house.location = (hx, CHAIN_Y + 0.28, TZ)
box('house_body', (0.12, 0.12, 0.09), (0, 0, 0.045), M_HOUSE).parent = house
bpy.ops.mesh.primitive_cone_add(radius1=0.10, depth=0.07, vertices=4, location=(0, 0, 0.125),
                                rotation=(0, 0, math.radians(45)))
roof = bpy.context.object; roof.data.materials.append(M_ROOF); roof.parent = house
M_HOUSE_WIN = mat('house_win', (1.0, 0.75, 0.40), emit=4.0)
box('house_window', (0.035, 0.002, 0.03), (0.02, -0.061, 0.05), M_HOUSE_WIN).parent = house
box('house_door', (0.025, 0.002, 0.05), (-0.03, -0.061, 0.025), M_ROOF).parent = house

# ---------------------------------------------------------------- 3D storytelling (Sam, Dec 16)
# The narration builds the world: every development the voice mentions happens on screen, on its word.
# Each episode lists them in episodes.json "story" as {"at": seconds, "do": action, ..., "say": the words it shows}.
AMBER = (1.0, 0.55, 0.08)    # warning (WORLD.md palette)


def key_scale(ob, f, v):
    ob.scale = (v, v, v); ob.keyframe_insert('scale', frame=f)


def notebook_prop():
    nb = bpy.data.objects.new('notebook', None); sc.collection.objects.link(nb)
    box('nb_page', (0.15, 0.20, 0.006), (0, 0, 0.003), M_PAPER, bevel=0.002).parent = nb
    box('nb_spine', (0.15, 0.012, 0.008), (0, 0.096, 0.004), M_INK).parent = nb
    # the book camera looks along +x, so text runs along -y with its top toward +x
    text('$500', (0.04, 0.0, 0.0065), 0.034, M_INK, rot=(0, 0, math.radians(-90)), font=FONT_SERIF, parent=nb)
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
    elif do == 'warn':             # costs that are owed: top edges glow amber until they fall (then red)
        for i in ev['dominoes']:
            b = GLOWS[i]; col = b.inputs['Emission Color']; st_ = b.inputs['Emission Strength']
            col.default_value = (*AMBER, 1); col.keyframe_insert('default_value', frame=1)
            col.keyframe_insert('default_value', frame=T(fall0 + i * fall_dt))
            col.default_value = (*RED, 1); col.keyframe_insert('default_value', frame=T(fall0 + i * fall_dt) + 1)
            st_.default_value = 0.0; st_.keyframe_insert('default_value', frame=T(t))
            st_.default_value = 7.0; st_.keyframe_insert('default_value', frame=T(t + 0.35))
            st_.keyframe_insert('default_value', frame=T(fall0 + i * fall_dt) - 1)
    elif do == 'print_labels':     # "nobody prints what it really costs": the hidden costs print onto their dominoes
        for k, i in enumerate(ev['dominoes']):
            for lab in LABELS[i]:
                key_scale(lab, 1, 0.0); key_scale(lab, T(t + k * ev.get('dt', 0.2)), 0.0)
                key_scale(lab, T(t + k * ev.get('dt', 0.2) + 0.18), 1.0)
    elif do == 'move_away':        # the goal moves away (Ch 10): the first home slides down the table, its light goes out
        dx = min(ev.get('dx', 0.4), TX + TW / 2 - 0.09 - house.location.x)
        house.keyframe_insert('location', frame=T(t))
        house.location.x += dx; house.keyframe_insert('location', frame=T(t + ev.get('dur', 1.0)))
        e = M_HOUSE_WIN.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        e.default_value = 4.0; e.keyframe_insert('default_value', frame=T(t))
        e.default_value = 0.0; e.keyframe_insert('default_value', frame=T(t + ev.get('dur', 1.0)))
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
    'row':     (Vector((x0 - 0.55, CHAIN_Y - 0.32, TZ + 0.17)), Vector((x0 + 0.20, CHAIN_Y, TZ + 0.11)), 40),
    'row_to':  (Vector((x0 + (n - 1) * GAP * 0.55 - 0.55, CHAIN_Y - 0.32, TZ + 0.19)), None, 40),
    'follow':  (Vector((x0 - 0.15, CHAIN_Y - 0.62, TZ + 0.32)), Vector((x0 + 0.25, CHAIN_Y, TZ + 0.08)), 40),
    'follow_to': (Vector((CHAIN_END - 0.05, CHAIN_Y - 0.62, TZ + 0.32)), None, 40),
    'wide':    (Vector((0.0, -2.7, 1.30)), Vector((0.0, 0.7, 1.05)), 26),
    'book':    (Vector((BOOK_FLAT.x - 0.36, CHAIN_Y, TZ + 0.62)), BOOK_FLAT, 50),
    # low behind the book, looking down the table at the model house as it slides away ("uses up tomorrow")
    'house':   (Vector((hx - 0.55, CHAIN_Y + 0.06, TZ + 0.24)), Vector((hx + 0.15, CHAIN_Y + 0.28, TZ + 0.06)), 45),
}
PUSH = 0.10   # each shot creeps 10% toward its subject (the series' slow push)


def key_cam(loc, tgt, lens, f):
    cam.location = loc; cam.keyframe_insert('location', frame=f)
    target.location = tgt; target.keyframe_insert('location', frame=f)
    cam.data.lens = lens; cam.data.keyframe_insert('lens', frame=f)


for name, ta, tb_ in EP['camera']:     # [shot, start s, end s]; a new shot is a hard cut
    loc, tgt, lens = SHOTS[name]
    to = SHOTS.get(name + '_to')
    end_loc = to[0] if to else loc.lerp(tgt, PUSH)
    end_tgt = tgt + (end_loc - loc) if to else tgt          # a travelling shot keeps its angle
    key_cam(loc, tgt, lens, T(ta))
    key_cam(end_loc, end_tgt, lens, max(T(ta) + 1, T(tb_) - 1))
for ob in (cam, target, cam.data):
    ad = ob.animation_data
    fcs = []
    for layer in getattr(ad.action, 'layers', []):
        for strip in layer.strips:
            for cb in strip.channelbags:
                fcs += list(cb.fcurves)
    fcs += list(getattr(ad.action, 'fcurves', []) or [])
    for fc in fcs:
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
for f in frames:
    path = os.path.join(out_dir, f'f{f:04d}.{ext}')
    if os.path.exists(path):
        continue
    sc.frame_set(f)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print('frame', f, 'done', flush=True)
