import bpy, math, sys, os
from mathutils import Vector

# Türkemon S01E01: original vector 2D puppet animation, built with Blender.
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ASSET_DIR = os.path.join(ROOT, "assets", "s01e01")
SCRIPT_ARGS=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
PREVIEW = "--preview" in SCRIPT_ARGS
CLIP_START = float(SCRIPT_ARGS[SCRIPT_ARGS.index("--clip")+1]) if "--clip" in SCRIPT_ARGS else None
FPS = 24
DURATION = 1/FPS if PREVIEW else (4 if CLIP_START is not None else 540)
TOTAL = int(round(DURATION * FPS))
FRAME = lambda sec: int(round(sec * FPS)) + 1
RENDER_START = FRAME(CLIP_START) if CLIP_START is not None else 1
FULL_FRAMES = 540 * FPS

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials, bpy.data.meshes, bpy.data.curves, bpy.data.cameras, bpy.data.actions):
    pass

scene = bpy.context.scene
scene.render.engine = "BLENDER_WORKBENCH"
scene.display.shading.light = "FLAT"
scene.display.shading.color_type = "MATERIAL"
scene.display.shading.show_shadows = False
scene.display.shading.show_cavity = False
scene.display.shading.show_specular_highlight = False
scene.display.render_aa = "8"
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = FPS
scene.render.fps_base = 1
scene.render.image_settings.color_mode = "RGB"
scene.render.film_transparent = False
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_depth = "8"
scene.render.image_settings.compression = 10
scene.render.filepath = os.path.join(ROOT, "tmp", "s01e01_frame.png")
scene.view_settings.view_transform = "Standard"
scene.display.shading.light = "STUDIO"
scene.world.color = (0.12, 0.15, 0.22)
scene.render.image_settings.color_mode = "RGB"
scene.frame_end = 1 if PREVIEW else FULL_FRAMES
scene.render.use_file_extension = True

def material(name, color):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*color, 1)
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m

PAL = {
    "ink": material("Ink • deep umber", (0.12,0.08,0.07)),
    "sky": material("Sky • morning", (0.52,0.77,0.85)),
    "sky2": material("Sky • chamber light", (0.20,0.27,0.32)),
    "sun": material("Sun • warm", (1.0,0.72,0.34)),
    "hill1": material("Anatolian ridge • distant", (0.66,0.52,0.39)),
    "hill2": material("Anatolian ridge • near", (0.53,0.38,0.29)),
    "stone": material("Stone • sandstone", (0.67,0.48,0.34)),
    "stone2": material("Stone • light", (0.80,0.62,0.44)),
    "darkstone": material("Stone • shadow", (0.32,0.24,0.21)),
    "ground": material("Earth • ochre", (0.71,0.52,0.32)),
    "green": material("Plant • sage", (0.34,0.48,0.31)),
    "water": material("Water • turquoise", (0.19,0.72,0.75)),
    "light": material("Light • cream", (1.0,0.89,0.64)),
    "egg": material("Egg • ivory", (0.96,0.81,0.57)),
    "turquoise": material("Egg • turquoise pattern", (0.10,0.58,0.59)),
    "copper": material("Egg • copper pattern", (0.73,0.30,0.19)),
    "duru": material("Duru • teal coat", (0.10,0.43,0.47)),
    "duru2": material("Duru • blue scarf", (0.28,0.70,0.72)),
    "ece": material("Ece • amber coat", (0.91,0.55,0.20)),
    "ece2": material("Ece • yellow scarf", (1.0,0.77,0.31)),
    "pants": material("Clothes • indigo", (0.24,0.31,0.49)),
    "skin": material("Skin • warm", (0.88,0.59,0.43)),
    "hair": material("Hair • dark brown", (0.19,0.11,0.10)),
    "hair2": material("Hair • silver", (0.72,0.73,0.68)),
    "robe": material("Hasan • robe", (0.48,0.31,0.25)),
    "beard": material("Hasan • beard", (0.57,0.43,0.32)),
    "wolf": material("Bozkurt • ice blue", (0.54,0.79,0.88)),
    "wolf2": material("Bozkurt • silver", (0.79,0.88,0.90)),
    "amber": material("Bozkurt • amber eyes", (0.98,0.59,0.13)),
    "glow": material("Egg • light", (0.39,0.85,0.89)),
    "black": material("Shadow", (0.10,0.10,0.13)),
}

def mesh_obj(name, verts, faces, mat, z=0, parent=None):
    me = bpy.data.meshes.new(name + " mesh")
    me.from_pydata([(x,y,z) for x,y in verts], [], faces)
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    if parent: ob.parent = parent
    return ob

def polygon(name, pts, mat, z=0, parent=None):
    return mesh_obj(name, pts, [tuple(range(len(pts)))], mat, z, parent)

def ellipse(name, x, y, rx, ry, mat, z=0, parent=None, n=48):
    pts = [(x + rx*math.cos(2*math.pi*i/n), y + ry*math.sin(2*math.pi*i/n)) for i in range(n)]
    return polygon(name, pts, mat, z, parent)

def stroke(name, pts, mat, width=0.035, z=0, parent=None, cyclic=False):
    cu = bpy.data.curves.new(name + " curve", "CURVE")
    cu.dimensions = "3D"
    cu.resolution_u = 2
    cu.bevel_depth = width
    cu.resolution_u = 2
    cu.bevel_resolution = 3
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts)-1)
    for p, (x,y) in zip(sp.points, pts):
        p.co = (x,y,0,1)
    sp.use_cyclic_u = cyclic
    ob = bpy.data.objects.new(name, cu)
    bpy.context.collection.objects.link(ob)
    ob.location.z = z
    ob.data.materials.append(mat)
    if parent: ob.parent = parent
    return ob

def capsule(name, p0, p1, radius, mat, parent, z=1):
    ob = stroke(name, [p0,p1], mat, radius, z, parent)
    return ob

def set_range(objects, start, end):
    # Render loop applies scene visibility directly; hide_render is not reliably
    # animatable in Blender's layered-action API.
    return

def key(obj, frame, loc=None, scale=None, rot=None):
    if loc is not None:
        obj.location = loc; obj.keyframe_insert("location", frame=frame)
    if scale is not None:
        obj.scale = scale; obj.keyframe_insert("scale", frame=frame)
    if rot is not None:
        obj.rotation_euler = rot; obj.keyframe_insert("rotation_euler", frame=frame)

def add_cycle(obj, data_path, index, before=False, after=True):
    if not obj.animation_data or not obj.animation_data.action: return
    action=obj.animation_data.action
    curves=[]
    if hasattr(action,"fcurves"):
        curves=list(action.fcurves)
    else:
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    curves.extend(list(bag.fcurves))
    for fc in curves:
        if fc.data_path==data_path and fc.array_index==index:
            mod=fc.modifiers.new("CYCLES")
            mod.mode_before="REPEAT" if before else "NONE"
            mod.mode_after="REPEAT" if after else "NONE"

def bg_base(name, base, start, end):
    objs = [polygon(name+" background", [(-8.5,-5),(8.5,-5),(8.5,5),(-8.5,5)], base, z=-5)]
    set_range(objs, start, end)
    return objs

def village(start, end, channel=False):
    objs=[]
    objs += [polygon("Morning sky", [(-8.5,-5),(8.5,-5),(8.5,5),(-8.5,5)], PAL["sky"], -5)]
    objs += [ellipse("Morning sun", -5.8,3.0,0.75,0.75,PAL["sun"],-4)]
    objs += [polygon("Far Anatolian ridge", [(-8.5,-0.8),(-6,0.8),(-4,0.1),(-1.5,1.25),(1,0.3),(4,1.0),(6.5,0.1),(8.5,0.8),(8.5,-2),(-8.5,-2)], PAL["hill1"], -3)]
    objs += [polygon("Near Anatolian ridge", [(-8.5,-1.4),(-6,-0.5),(-4.4,-1.2),(-2,-0.4),(0,-1.0),(2.3,-0.3),(4,-1.1),(6,-0.35),(8.5,-1.1),(8.5,-3),(-8.5,-3)], PAL["hill2"], -2)]
    objs += [polygon("Village earth", [(-8.5,-1.8),(8.5,-1.8),(8.5,-5),(-8.5,-5)], PAL["ground"], -1)]
    for i,(x,y,s) in enumerate([(-6.7,-1.0,1.0),(-4.2,-1.25,0.78),(5.3,-1.0,0.95),(7.0,-1.15,0.72)]):
        objs += [polygon("Stone house wall %d"%i, [(x-s,y),(x+s,y),(x+s,y+1.5*s),(x-s,y+1.5*s)], PAL["stone"], -0.3)]
        objs += [polygon("Stone house roof %d"%i, [(x-1.2*s,y+1.35*s),(x,y+2.25*s),(x+1.2*s,y+1.35*s)], PAL["darkstone"], -0.2)]
        objs += [polygon("House door %d"%i, [(x-0.2*s,y),(x+0.2*s,y),(x+0.2*s,y+0.65*s),(x-0.2*s,y+0.65*s)], PAL["robe"], -0.1)]
        objs += [ellipse("House window %d"%i,x+0.48*s,y+0.85*s,0.14*s,0.18*s,PAL["light"],-0.1)]
    if channel:
        objs += [stroke("Old stone water channel", [(-8,-1.8),(-6,-1.55),(-4,-1.65),(-2,-1.45),(0,-1.55),(2,-1.15),(4,-1.3),(6,-0.9),(8,-0.7)], PAL["stone2"],0.16,0.2)]
    for i,x in enumerate([-7.5,-3.4,3.0,7.6]):
        objs += [stroke("Sage plant %d"%i, [(x,-2.7),(x-0.15,-2.25)], PAL["green"],0.055,0.4)]
        objs += [ellipse("Sage leaf A %d"%i,x-0.25,-2.38,0.21,0.09,PAL["green"],0.4)]
        objs += [ellipse("Sage leaf B %d"%i,x+0.12,-2.23,0.18,0.08,PAL["green"],0.4)]
    set_range(objs,start,end)
    return objs

def chamber(start,end,close=False):
    objs=[]
    objs += [polygon("Underground chamber", [(-8.5,-5),(8.5,-5),(8.5,5),(-8.5,5)], PAL["sky2"], -5)]
    objs += [polygon("Stone chamber wall", [(-8,-4.3),(8,-4.3),(8,4.2),(-8,4.2)], PAL["stone"], -3)]
    objs += [polygon("Left chamber shadow", [(-8,-4.3),(-4,-4.3),(-4,4.2),(-8,4.2)], PAL["darkstone"], -2.8)]
    # Arched doorway at right, built from smooth sampled points.
    arc=[(3.3+1.35*math.cos(math.pi*i/40),-2.6+2.8*math.sin(math.pi*i/40)) for i in range(41)]
    objs += [stroke("Old stone doorway arch",arc,PAL["stone2"],0.12,-2.4)]
    objs += [polygon("Dark passage",[(3.35,-2.7),(6.0,-2.7),(6.0,0.2),(5.7,1.25),(4.8,1.8),(3.8,1.25)],PAL["black"],-2.6)]
    for i in range(8):
        y=-3.7+i*0.92
        objs += [stroke("Masonry joint left %d"%i,[(-7.8,y),(-3.9,y)],PAL["darkstone"],0.018,-2.1)]
        objs += [stroke("Masonry joint right %d"%i,[(0.8,y),(7.8,y)],PAL["darkstone"],0.018,-2.1)]
    for x in [-6.3,-4.8,0.9,2.1,6.4]:
        objs += [stroke("Masonry upright",[(x,-4.1),(x,3.9)],PAL["darkstone"],0.018,-2.1)]
    objs += [polygon("Chamber floor", [(-8,-3.0),(8,-3.0),(8,-4.4),(-8,-4.4)], PAL["darkstone"], -1.8)]
    objs += [polygon("Raised stone egg plinth", [(-1.2,-2.9),(1.2,-2.9),(1.0,-3.65),(-1.0,-3.65)], PAL["stone2"],0)]
    # egg puppet, patterned with independent moving light.
    eggroot=bpy.data.objects.new("Egg rig • scale and pulse",None)
    bpy.context.collection.objects.link(eggroot)
    eggroot.location=(0,-1.8,0.6)
    eo=[ellipse("Ivory egg",0,0,0.92,1.32,PAL["egg"],0.65,eggroot)]
    eo += [stroke("Egg motif • wave 1",[(-0.63,0.47),(-0.30,0.66),(0.02,0.52),(0.30,0.70),(0.61,0.50)],PAL["turquoise"],0.055,0.72,eggroot)]
    eo += [stroke("Egg motif • wave 2",[(-0.66,-0.05),(-0.31,0.15),(0.0,-0.02),(0.34,0.18),(0.64,-0.02)],PAL["turquoise"],0.055,0.72,eggroot)]
    eo += [stroke("Egg motif • wave 3",[(-0.52,-0.62),(-0.20,-0.43),(0.12,-0.62),(0.43,-0.44)],PAL["copper"],0.05,0.72,eggroot)]
    for x,y in [(-0.42,0.92),(0.42,0.37),(-0.38,-0.25),(0.38,-0.88)]:
        eo += [stroke("Egg star",[(x-0.10,y),(x+0.10,y)],PAL["copper"],0.035,0.73,eggroot),
               stroke("Egg star",[(x,y-0.10),(x,y+0.10)],PAL["copper"],0.035,0.73,eggroot)]
    set_range(eo,start,end)
    if not close:
        for f in range(FRAME(start),FRAME(end),FPS*3):
            val=1.0+0.025*math.sin(f/FPS*1.2)
            key(eggroot,f,scale=(val,val,val))
    else:
        key(eggroot,FRAME(start),loc=(0,-1.5,0.6),scale=(1.35,1.55,1.35))
        key(eggroot,FRAME(end),loc=(0,-1.5,0.6),scale=(1.45,1.65,1.45))
    # Warm ray from the old water opening.
    objs += [polygon("Warm light beam",[(5.3,1.1),(5.8,1.1),(1.7,-3.2),(1.2,-3.2)],PAL["light"],-0.4)]
    set_range(objs,start,end)
    return objs + eo + [eggroot], eggroot

def make_person(name, coat, scarf, x, root_y=-3.45, has_beard=False):
    root=bpy.data.objects.new(name+" • body rig",None)
    bpy.context.collection.objects.link(root)
    root.location=(x,root_y,1.2)
    parts=[]
    parts += [polygon(name+" tunic",[(-0.43,0.18),(0.43,0.18),(0.57,1.1),(0.30,1.4),(-0.30,1.4),(-0.57,1.1)],coat,1.35,root)]
    parts += [polygon(name+" scarf",[(-0.42,1.22),(0.4,1.22),(0.22,1.48),(-0.25,1.48)],scarf,1.42,root)]
    parts += [ellipse(name+" face",0,1.82,0.45,0.53,PAL["skin"],1.5,root)]
    if has_beard:
        parts += [ellipse(name+" silver hair",0,2.11,0.5,0.38,PAL["hair2"],1.56,root)]
        parts += [polygon(name+" beard",[(-0.33,1.75),(0.33,1.75),(0.22,1.22),(0,1.1),(-0.22,1.22)],PAL["beard"],1.61,root)]
    elif name=="Duru":
        parts += [ellipse(name+" hair",0,2.12,0.48,0.35,PAL["hair"],1.56,root)]
        parts += [polygon(name+" hair lock",[(-0.42,2.14),(-0.18,2.28),(0.05,2.08),(0.36,2.20),(0.42,1.98),(0.18,2.00),(-0.08,1.95)],PAL["hair"],1.60,root)]
    else:
        parts += [polygon(name+" hood",[(-0.53,1.92),(-0.48,2.24),(-0.20,2.44),(0.20,2.44),(0.48,2.24),(0.53,1.92),(0.37,1.78),(0.32,2.06),(0,2.30),(-0.32,2.06),(-0.37,1.78)],scarf,1.57,root)]
    eyeL=ellipse(name+" eye L",-0.16,1.88,0.045,0.07,PAL["ink"],1.68,root)
    eyeR=ellipse(name+" eye R",0.16,1.88,0.045,0.07,PAL["ink"],1.68,root)
    parts += [eyeL,eyeR]
    mouth=ellipse(name+" mouth",0,1.63,0.10,0.035,PAL["ink"],1.7,root)
    parts += [mouth]
    if not has_beard:
        parts += [capsule(name+" leg L",(0,0),(0,-0.65),0.13,PAL["pants"],root,1.2)]
        parts += [capsule(name+" leg R",(0,0),(0,-0.65),0.13,PAL["pants"],root,1.2)]
        parts += [ellipse(name+" boot L",-0.03,-0.50,0.23,0.12,PAL["ink"],1.23,root)]
        parts += [ellipse(name+" boot R",0.03,-0.50,0.23,0.12,PAL["ink"],1.23,root)]
    else:
        parts += [capsule(name+" robe hem L",(-0.22,0.45),(-0.5,-0.2),0.14,coat,root,1.25)]
        parts += [capsule(name+" robe hem R",(0.22,0.45),(0.5,-0.2),0.14,coat,root,1.25)]
        parts += [ellipse(name+" sandal L",-0.5,-0.23,0.21,0.10,PAL["ink"],1.26,root)]
        parts += [ellipse(name+" sandal R",0.5,-0.23,0.21,0.10,PAL["ink"],1.26,root)]
    arms=[]
    for side in [-1,1]:
        upper=capsule(name+" upper arm "+str(side),(0,0),(0,-0.48),0.14,coat,root,1.40)
        upper.location=(side*0.44,1.08,1.45)
        lower=capsule(name+" forearm "+str(side),(0,0),(0,-0.42),0.11,coat,root,1.41)
        lower.parent=upper
        lower.location=(0,-0.46,0)
        hand=ellipse(name+" hand "+str(side),0,-0.42,0.13,0.13,PAL["skin"],1.43,lower)
        arms += [upper,lower,hand]
        parts += [upper] # children follow parent during render
    for ob in parts:
        if ob.parent is None: ob.parent=root
    # The left/right limb curves are local children and rotate around shoulder pivots.
    legs=[ob for ob in parts if "leg " in ob.name]
    for leg in legs:
        leg.location=(-0.22 if "L" in leg.name else 0.22,0.23,0)
    return {"root":root,"parts":parts,"arms":arms,"legs":legs,"mouth":mouth,"eyes":[eyeL,eyeR],"name":name}

def animate_walk(actor,start,end,phase=0):
    legs=actor["legs"]
    arms=actor["arms"]
    # alternate limb swings at 12-frame intervals; true articulated walking cycle
    for f in range(FRAME(start),FRAME(end),12):
        a=0.28*math.sin((f-FRAME(start))*2*math.pi/48+phase)
        for j,leg in enumerate(legs):
            leg.rotation_euler[2]=a*(1 if j==0 else -1)
            leg.keyframe_insert("rotation_euler",index=2,frame=f)
        for j,arm in enumerate(arms[::3]):
            arm.rotation_euler[2]=-a*(1 if j==0 else -1)
            arm.keyframe_insert("rotation_euler",index=2,frame=f)

def talk(actor,start,duration):
    m=actor["mouth"]
    startf=FRAME(start); endf=FRAME(start+duration)
    for f in range(startf,endf,5):
        h=0.035 if ((f-startf)//5)%2==0 else 0.14
        m.scale=(1,h/0.035,1)
        m.keyframe_insert("scale",frame=f)
    m.scale=(1,1,1); m.keyframe_insert("scale",frame=endf)

def make_wolf(start,end):
    root=bpy.data.objects.new("Bozkurt • calm guardian rig",None)
    bpy.context.collection.objects.link(root)
    root.location=(4.2,-2.3,2.0)
    objs=[]
    objs += [ellipse("Bozkurt body",0,0,1.15,0.52,PAL["wolf"],2.1,root)]
    objs += [ellipse("Bozkurt silver shoulder",-0.25,0.24,0.62,0.27,PAL["wolf2"],2.2,root)]
    objs += [ellipse("Bozkurt head",0.83,0.43,0.49,0.45,PAL["wolf"],2.3,root)]
    objs += [polygon("Bozkurt ear A",[(0.52,0.72),(0.61,1.18),(0.83,0.80)],PAL["wolf2"],2.35,root)]
    objs += [polygon("Bozkurt ear B",[(0.93,0.79),(1.18,1.12),(1.20,0.64)],PAL["wolf"],2.35,root)]
    objs += [ellipse("Bozkurt muzzle",1.13,0.26,0.34,0.20,PAL["wolf2"],2.4,root)]
    objs += [ellipse("Bozkurt nose",1.42,0.29,0.09,0.07,PAL["ink"],2.45,root)]
    objs += [ellipse("Bozkurt amber eye",0.94,0.51,0.07,0.08,PAL["amber"],2.46,root)]
    objs += [ellipse("Bozkurt pupil",0.96,0.51,0.025,0.05,PAL["ink"],2.47,root)]
    # Traditional patterned collar.
    objs += [stroke("Bozkurt old patterned collar",[(0.46,0.62),(0.38,0.42),(0.40,0.18),(0.61,0.07)],PAL["copper"],0.095,2.48,root)]
    for dx in [0.43,0.52,0.60]:
        objs += [ellipse("Collar motif",dx,0.28,0.025,0.04,PAL["light"],2.5,root)]
    # Long animated tail: separate pivot, swaying in a gentle arc.
    tail=bpy.data.objects.new("Bozkurt long flowing tail • rig",None);bpy.context.collection.objects.link(tail);tail.parent=root;tail.location=(-0.95,0.10,0)
    objs += [stroke("Bozkurt tail",[(0,0),(-0.45,0.12),(-0.90,0.36),(-1.35,0.50)],PAL["wolf2"],0.22,2.0,tail)]
    for side in [-1,1]:
        leg=capsule("Bozkurt leg "+str(side),(0,0),(0,-0.54),0.16,PAL["wolf"],root,2.0);leg.location=(side*0.65,-0.28,0);objs.append(leg)
    set_range(objs,start,end)
    # root stays hidden except encounter beat
    set_range([root],start,end)
    for f in range(FRAME(start),FRAME(end),12):
        angle=0.18*math.sin((f-FRAME(start))*2*math.pi/72)
        key(tail,f,rot=(0,0,angle))
        key(root,f,loc=(4.1,-2.3+0.04*math.sin(f/FPS*1.7),2.0))
    return [root,tail] + objs

def moving_leaf(name,start,end,x,y):
    o=ellipse(name,0,0,0.20,0.075,PAL["green"],2.6)
    for f in range(FRAME(start),FRAME(end),FPS):
        t=(f-FRAME(start))/FPS
        key(o,f,loc=(x+1.0*math.cos(t*1.2),y+0.55*math.sin(t*1.2),2.6),rot=(0,0,0.5*math.sin(t*1.2)))
    set_range([o],start,end)
    return o

def room_shadow(start,end):
    o=ellipse("Quiet passing shadow",0,0,1.2,3.6,PAL["black"],0.9)
    key(o,FRAME(start),loc=(7,-0.2,0.9))
    key(o,FRAME(start+28),loc=(0.5,-0.2,0.9))
    key(o,FRAME(start+60),loc=(-7,-0.2,0.9))
    key(o,FRAME(end),loc=(-7,-0.2,0.9))
    set_range([o],start,end)
    return o

# Timeline: 7 scenes, exactly 540 seconds.
bounds=[(0,60),(60,140),(140,230),(230,320),(320,400),(400,480),(480,540)]
scene_groups=[]
for i,(a,b) in enumerate(bounds):
    start=FRAME(a); end=FRAME(b)-1
    if i==0: objs=village(start,end,False); egg=None
    elif i==1: objs=village(start,end,True); egg=None
    else: objs,egg=chamber(start,end,close=(i==6))
    scene_groups.append(objs)

# Main cast: original articulated 2D puppet rigs.
duru=make_person("Duru",PAL["duru"],PAL["duru2"],-3.7)
ece=make_person("Ece",PAL["ece"],PAL["ece2"],-1.9)
hasan=make_person("Hasan Dede",PAL["robe"],PAL["stone2"],3.7,has_beard=True)
cast=[duru,ece,hasan]
positions={
  "Duru":[(-1.8,-3.0),(-3.8,-3.0),(-3.4,-3.0),(-3.3,-3.0),(-2.4,-3.0),(-3.8,-3.0),(-3.8,-3.0)],
  "Ece":[(0.0,-3.0),(-1.9,-3.0),(-1.9,-3.0),(-1.7,-3.0),(-0.7,-3.0),(-1.9,-3.0),(-1.9,-3.0)],
  "Hasan Dede":[(3.7,-3.0),(3.6,-3.0),(3.7,-3.0),(3.7,-3.0),(3.4,-3.0),(3.7,-3.0),(3.7,-3.0)]
}
for actor in cast:
    root=actor["root"]
    name=actor["name"]
    for i,(a,b) in enumerate(bounds):
        x,y=positions[name][i]
        key(root,FRAME(a),loc=(x,y,1.2))
        key(root,FRAME(b),loc=(x+0.18,y,1.2))
    # Idle breathing + alternating blinks.
    body=next(ob for ob in actor["parts"] if "tunic" in ob.name)
    key(body,1,scale=(1,1,1));key(body,FPS*2,scale=(1,1.018,1));key(body,FPS*4,scale=(1,1,1))
    add_cycle(body,"scale",1,after=True)
    for blink in range(FPS*4, TOTAL-FPS*2, FPS*7):
        for eye in actor["eyes"]:
            eye.scale=(1,0.12,1);eye.keyframe_insert("scale",frame=blink)
            eye.keyframe_insert("scale",frame=blink+2)
            eye.scale=(1,1,1);eye.keyframe_insert("scale",frame=blink+4)
# Walk together as they approach the old channel; legs and arms swing independently.
animate_walk(duru,0,130,0)
animate_walk(ece,0,130,math.pi)
animate_walk(duru,320,400,0.7)
animate_walk(ece,320,400,2.2)

# Speech beats (dialogue continues on the audio track; mouths animate in sync with cue timings).
for actor,start,dur in [
    (ece,22,3),(hasan,39,7),(duru,85,6),(ece,103,8),
    (duru,188,5),(hasan,210,6),(ece,256,4),(duru,281,7),
    (hasan,340,6),(duru,360,5),(ece,445,4),(duru,468,5),(hasan,500,8)
]:
    talk(actor,start,dur)

# Egg appears with the old chamber; pulse the shell at its discovery and end beat.
egg_obj=next(ob for ob in bpy.data.objects if ob.name=="Egg rig • scale and pulse")
for sec in [188,220,260,275,510,515,516,517,522]:
    f=FRAME(sec)
    s=1.12 if sec in [188,220,260,275,515,517] else 1.0
    key(egg_obj,f,scale=(s,s,s))

# Wind leaves circle toward the passage; shadow moves safely behind the characters.
wind_leaves=[moving_leaf("Wind-carried leaf %d"%j,230,480,-2.2+j*0.65,-0.4+j*0.35) for j in range(3)]
shadow=room_shadow(320,400)
wolf_group=make_wolf(440,480)

# Camera moves continuously through scene compositions.
cam_data=bpy.data.cameras.new("2D camera")
cam=bpy.data.objects.new("2D camera",cam_data);bpy.context.collection.objects.link(cam)
scene.camera=cam
cam.location=(0,0,20);cam.rotation_euler=(0,0,0);cam.data.type="ORTHO";cam.data.ortho_scale=16
camera_keys=[
    (0,(0,0,16)),(60,(0.8,0.1,15.2)),(140,(0.0,0.0,15.0)),
    (230,(0,-0.05,14.0)),(320,(-0.6,0.0,14.0)),(400,(0.2,0.0,14.6)),
    (480,(1.5,0.1,13.8)),(540,(0,-0.15,9.4))
]
for sec,(x,y,scale) in camera_keys:
    key(cam,FRAME(sec),loc=(x,y,20))
    cam.data.ortho_scale=scale;cam.data.keyframe_insert("ortho_scale",frame=FRAME(sec))

# Give the final egg a held, luminous 2-short / 1-long rhythm.
for sec,val in [(514,1.0),(515,1.18),(515.2,1.0),(515.5,1.18),(515.7,1.0),(516.2,1.23),(517.0,1.0),(520,1.0)]:
    key(egg_obj,FRAME(sec),scale=(val,val,val))

scene.frame_start=1
scene.frame_end=1 if PREVIEW else FULL_FRAMES
scene.frame_set(RENDER_START)
bpy.context.preferences.filepaths.save_version=0
# Save the editable project once, beside the deliverables.
if not PREVIEW and (CLIP_START is None or CLIP_START == 0):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ASSET_DIR,"s01e01_character_animation.blend"))
# Render each full-animation frame as PNG and stream it immediately to FFmpeg.
import subprocess, pathlib
ffmpeg = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WinGet", "Packages", "BtbN.FFmpeg.LGPL_Microsoft.Winget.Source_8wekyb3d8bbwe", "ffmpeg-N-128227-g4811625b5f-win64-lgpl", "bin", "ffmpeg.exe")
if not os.path.exists(ffmpeg):
    import shutil
    ffmpeg = shutil.which("ffmpeg.exe") or shutil.which("ffmpeg")
if not ffmpeg: raise RuntimeError("FFmpeg executable not found")
clip_id = int(CLIP_START) if CLIP_START is not None else 0
outfile = os.path.join(ROOT, "tmp", "s01e01_vector_preview.mp4") if PREVIEW else (os.path.join(ROOT,"tmp","s01e01_clip_%d.mp4"%clip_id) if CLIP_START is not None else os.path.join(ASSET_DIR, "s01e01_episode_animation.mp4"))
cmd=[ffmpeg,"-y","-hide_banner","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-vcodec","png","-i","-","-an","-c:v","libsvtav1","-preset","13","-crf","40","-g","48","-pix_fmt","yuv420p","-movflags","+faststart",outfile]
proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
frame_path=scene.render.filepath
try:
    for f in range(RENDER_START,RENDER_START+TOTAL):
        scene.frame_set(f)
        seconds=(f-1)/FPS
        active_scene=next((i for i,(a,b) in enumerate(bounds) if a<=seconds<b),0)
        for i,group in enumerate(scene_groups):
            for ob in group: ob.hide_render=(i!=active_scene)
        for ob in wind_leaves: ob.hide_render=not (230<=seconds<480)
        shadow.hide_render=not (320<=seconds<400)
        for ob in wolf_group: ob.hide_render=not (440<=seconds<480)
        bpy.context.view_layer.update()
        bpy.ops.render.render(write_still=True)
        with open(frame_path,"rb") as fp: proc.stdin.write(fp.read())
        if f % (FPS*10) == 0: print("Rendered frames",f,"/",TOTAL,flush=True)
finally:
    proc.stdin.close()
ret=proc.wait()
if ret: raise RuntimeError("FFmpeg returned %d"%ret)


