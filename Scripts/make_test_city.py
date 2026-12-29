"""Stand-in city for deformation tests (replaced by Cesium tiles in M7).

Run in the editor: Output Log > Cmd > py "Scripts/make_test_city.py"
Re-running deletes the old TestCity actors and builds new ones. Change SEED or
the sizes below for a different city. Units: cm. The city is built around its
actors' origin, and the actors are placed at CENTRE, so it spans x = 0..20 km
(the flight direction) and y = -2..2 km.
"""
import math
import random
import unreal

SEED = 2026
HALF_X = 990000.0        # buildings extend +-9.9 km in local x ...
HALF_Y = 190000.0        # ... and +-1.9 km in local y
GROUND_X = 2000000.0     # ground plane 20 km x 4 km
GROUND_Y = 400000.0
GROUND_STEPS_X = 2500    # 8 m between ground vertices
GROUND_STEPS_Y = 500
CENTRE = unreal.Vector(1000000.0, 0, 0)   # world position of the actors
AVENUE = 2000.0          # central avenues along both axes are 40 m wide
FLOOR = 320.0            # storey height
CBD_R = 70000.0          # towers get rarer and lower away from the centre
FOLDER = '/Game/TestCity'

# sRGB 0..255; converted to linear for the Colour parameter
PALETTE = {
    'Cream': (232, 220, 190), 'Ochre': (214, 160, 70), 'Brick': (170, 80, 60),
    'PaleBlue': (150, 180, 205), 'LightGrey': (190, 190, 190), 'DarkGrey': (95, 100, 105),
    'Sage': (140, 165, 120), 'Salmon': (220, 150, 140),
}
GROUND_COLOUR = (60, 62, 64)

eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
sds = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
tools = unreal.AssetToolsHelpers.get_asset_tools()
mel = unreal.MaterialEditingLibrary


def lin(c):
    f = lambda v: (v / 255.0) ** 2.2
    return unreal.LinearColor(f(c[0]), f(c[1]), f(c[2]), 1.0)


def material_instance(name, parent, colour):
    path = FOLDER + '/' + name
    mi = unreal.load_asset(path) if unreal.EditorAssetLibrary.does_asset_exist(path) else \
        tools.create_asset(name, FOLDER, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mel.set_material_instance_parent(mi, parent)
    mel.set_material_instance_vector_parameter_value(mi, 'Colour', lin(colour))
    return mi


def dense_mesh(name, build):
    path = FOLDER + '/' + name
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        return unreal.load_asset(path)
    dm = unreal.DynamicMesh()
    build(dm)
    opts = unreal.GeometryScriptCreateNewStaticMeshAssetOptions()
    opts.enable_collision = False
    opts.enable_nanite = False
    mesh, _ = unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(dm, path, opts)
    return mesh


P = unreal.GeometryScriptPrimitiveOptions()
BASE = unreal.GeometryScriptPrimitiveOriginMode.BASE
# 1 m unit shapes, pivot at the bottom centre, subdivided so WPO can bend them
MESHES = {
    'box': lambda: dense_mesh('SM_TestBox', lambda dm: unreal.GeometryScript_Primitives.append_box(
        dm, P, unreal.Transform(), 100, 100, 100, 4, 4, 6, BASE)),
    'tower': lambda: dense_mesh('SM_TestTower', lambda dm: unreal.GeometryScript_Primitives.append_box(
        dm, P, unreal.Transform(), 100, 100, 100, 4, 4, 24, BASE)),
    'cyl': lambda: dense_mesh('SM_TestCylinder', lambda dm: unreal.GeometryScript_Primitives.append_cylinder(
        dm, P, unreal.Transform(), 50, 100, 16, 24, True, BASE)),
}


# ---------------------------------------------------------------- layout
def axis_blocks(rng, half):
    """Block intervals along one axis, mirrored around the central avenue."""
    out = []
    for sign in (1, -1):
        pos = AVENUE
        while True:
            length = rng.uniform(6000, 12000)
            if pos + length > half:
                break
            a, b = pos, pos + length
            out.append((a, b) if sign > 0 else (-b, -a))
            pos = b + rng.uniform(1400, 2400)      # street 14-24 m
    return sorted(out)


def split(a, b, rng):
    segs, p = [], a
    while b - p > 5500:
        step = rng.uniform(1500, 4000)
        segs.append((p, p + step))
        p += step
    segs.append((p, b))
    return segs


def layout(rng):
    buildings = []   # (shape, colour, x0, x1, y0, y1, height)

    def box(x0, x1, y0, y1, h):
        buildings.append(('tower' if h > 6000 else 'box', rng.randrange(len(PALETTE)), x0, x1, y0, y1, h))

    def cyl(cx, cy, r, h):
        buildings.append(('cyl', rng.randrange(len(PALETTE)), cx - r, cx + r, cy - r, cy + r, h))

    for x0, x1 in axis_blocks(rng, HALF_X):
        for y0, y1 in axis_blocks(rng, HALF_Y):
            cx, cy = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
            cbd = math.exp(-(cx * cx + cy * cy) / (CBD_R * CBD_R))
            roll = rng.random()
            if roll < 0.07:
                continue                                   # park
            if roll < 0.07 + 0.08 + 0.7 * cbd:             # towers
                if rng.random() < 0.5:
                    box(x0 + 300, x1 - 300, y0 + 300, y1 - 300, rng.uniform(800, 1500))   # podium
                nx = 1 if x1 - x0 < 9000 else 2
                ny = 1 if y1 - y0 < 9000 else 2
                cw, ch = (x1 - x0) / nx, (y1 - y0) / ny
                for i in range(nx):
                    for j in range(ny):
                        if nx * ny > 1 and rng.random() < 0.3:
                            continue
                        tx, ty = x0 + (i + 0.5) * cw, y0 + (j + 0.5) * ch
                        s = min(cw, ch) * rng.uniform(0.45, 0.75)
                        h = rng.uniform(4000, 9000) + cbd * rng.uniform(0, 20000)
                        if rng.random() < 0.3:
                            cyl(tx, ty, 0.5 * s, h)
                        else:
                            box(tx - 0.5 * s, tx + 0.5 * s, ty - 0.5 * s, ty + 0.5 * s, h)
                continue
            # perimeter block with a courtyard, like central Helsinki
            floors = lambda: (rng.randint(4, 8) + int(cbd * rng.uniform(0, 12))) * FLOOR
            d = rng.uniform(1100, 1600)
            if min(x1 - x0, y1 - y0) < 2 * d + 1000:
                box(x0, x1, y0, y1, floors())
                continue
            for ya, yb in ((y0, y0 + d), (y1 - d, y1)):
                for a, b in split(x0, x1, rng):
                    box(a, b, ya, yb, floors())
            for xa, xb in ((x0, x0 + d), (x1 - d, x1)):
                for a, b in split(y0 + d, y1 - d, rng):
                    box(xa, xb, a, b, floors())
    return buildings


# ---------------------------------------------------------------- actors
def delete_old():
    for a in eas.get_all_level_actors():
        if a.get_actor_label() in ('TestCity', 'TestCity_Ground'):
            eas.destroy_actor(a)


def add_ism(actor, root, mesh, mat, transforms, name):
    before = set(c.get_name() for c in actor.get_components_by_class(unreal.ActorComponent))
    sds.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=root, new_class=unreal.InstancedStaticMeshComponent))
    comp = [c for c in actor.get_components_by_class(unreal.InstancedStaticMeshComponent) if c.get_name() not in before][0]
    comp.rename(name)
    comp.set_static_mesh(mesh)
    comp.set_material(0, mat)
    comp.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    comp.add_instances(transforms, False)
    return comp


def build():
    base_mat = unreal.load_asset('/Game/Materials/M_WPOTest')
    building_mat = unreal.load_asset('/Game/Materials/M_TestBuildings')
    if not base_mat.get_editor_property('used_with_instanced_static_meshes'):
        base_mat.set_editor_property('used_with_instanced_static_meshes', True)
        mel.recompile_material(base_mat)
    mats = [material_instance('MI_TestCity_' + n, building_mat, c) for n, c in PALETTE.items()]
    ground_mat = material_instance('MI_TestCity_Ground', base_mat, GROUND_COLOUR)
    meshes = {k: f() for k, f in MESHES.items()}

    delete_old()
    buildings = layout(random.Random(SEED))

    ground = eas.spawn_actor_from_class(unreal.load_asset('/Game/Blueprints/BP_DensePlane').generated_class(),
                                        CENTRE)
    ground.set_actor_label('TestCity_Ground')
    ground.set_folder_path('TestCity')
    for prop, v in (('size_x', GROUND_X), ('size_y', GROUND_Y),
                    ('steps_width', GROUND_STEPS_X), ('steps_height', GROUND_STEPS_Y)):
        ground.set_editor_property(prop, v)
    ground.get_component_by_class(unreal.DynamicMeshComponent).set_material(0, ground_mat)
    ground.mark_for_mesh_rebuild(True)

    city = eas.spawn_actor_from_class(unreal.Actor, CENTRE)
    city.set_actor_label('TestCity')
    city.set_folder_path('TestCity')
    root = sds.k2_gather_subobject_data_for_instance(city)[0]
    groups = {}
    for shape, colour, x0, x1, y0, y1, h in buildings:
        t = unreal.Transform(unreal.Vector(0.5 * (x0 + x1), 0.5 * (y0 + y1), 0), unreal.Rotator(0, 0, 0),
                             unreal.Vector((x1 - x0) / 100.0, (y1 - y0) / 100.0, h / 100.0))
        groups.setdefault((shape, colour), []).append(t)
    names = list(PALETTE)
    for (shape, colour), ts in sorted(groups.items()):
        add_ism(city, root, meshes[shape], mats[colour], ts, '%s_%s' % (shape.capitalize(), names[colour]))
    return len(buildings), len(groups)


n, g = build()
unreal.log('TestCity: %d buildings in %d instanced components' % (n, g))
