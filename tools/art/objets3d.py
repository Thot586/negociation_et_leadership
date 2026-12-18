"""Objets de scène en 3D, en mètres, d'après leurs mesures réelles (voir docs/illustrations/objets.md).

Chaise de réunion, table, planche à pince, téléphone. Formes simples, arêtes arrondies (biseau),
matières mates aux teintes de la palette du guide.
"""
from __future__ import annotations

import math

TEINTES = {   # palette du guide, en RVB linéaire approché
    "sable": (0.86, 0.76, 0.55), "bois": (0.62, 0.45, 0.28), "gris": (0.62, 0.65, 0.69),
    "metal": (0.55, 0.57, 0.6), "noir": (0.03, 0.03, 0.035), "papier": (0.95, 0.95, 0.93),
    "ciel": (0.47, 0.66, 0.87), "lavande": (0.66, 0.6, 0.86), "sauge": (0.55, 0.74, 0.6),
}


def matiere(nom, teinte, rugo=0.6, metal=0.0):
    import bpy
    if nom in bpy.data.materials:
        return bpy.data.materials[nom]
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*TEINTES.get(teinte, teinte), 1)
    b.inputs["Roughness"].default_value = rugo
    b.inputs["Metallic"].default_value = metal
    return m


def boite(nom, centre, taille, mat, biseau=0.006, parent=None):
    """Pavé aux arêtes arrondies : centre (x, y, z), taille (lx, ly, lz) en mètres."""
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=1, location=centre)
    o = bpy.context.active_object
    o.name = nom
    o.scale = taille
    bpy.ops.object.transform_apply(scale=True)
    if biseau:
        b = o.modifiers.new("biseau", "BEVEL")
        b.width = biseau
        b.segments = 3
    o.data.materials.append(mat)
    for p in o.data.polygons:
        p.use_smooth = True
    if parent:
        o.parent = parent
    return o


def tube(nom, a, b, r, mat, parent=None):
    import bpy
    from mathutils import Vector
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d.length, location=(a + b) / 2, vertices=20)
    o = bpy.context.active_object
    o.name = nom
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    o.data.materials.append(mat)
    for p in o.data.polygons:
        p.use_smooth = True
    if parent:
        o.parent = parent
    return o


def vide(nom, pos=(0, 0, 0), rot_z=0.0):
    import bpy
    e = bpy.data.objects.new(nom, None)
    bpy.context.scene.collection.objects.link(e)
    e.location = pos
    e.rotation_euler = (0, 0, math.radians(rot_z))
    return e


def chaise(pos=(0, 0, 0), rot_z=0.0, teinte="gris"):
    """Chaise de réunion : assise 45 cm du sol, 44 x 42 cm, dossier jusqu'à 86 cm, 4 pieds tubulaires
    et entretoises. Sans rotation, la personne assise regarde vers -y (dossier côté +y) ;
    rot_z = 180 : elle regarde vers +y."""
    e = vide("chaise", pos, rot_z)
    tissu = matiere("chaise-tissu", teinte, 0.85)
    acier = matiere("acier", "metal", 0.35, 1.0)
    boite("assise", (0, 0, 0.43), (0.44, 0.42, 0.045), tissu, 0.012, e)
    dos = boite("dossier", (0, 0.2, 0.69), (0.42, 0.035, 0.30), tissu, 0.012, e)
    dos.rotation_euler = (math.radians(-8), 0, 0)
    for x in (-0.19, 0.19):
        for y in (-0.18, 0.18):
            tube("pied", (x, y, 0.405), (x * 1.04, y * 1.06, 0.0), 0.011, acier, e)
        # le pied arrière remonte en montant jusqu'en haut du dossier, qui s'y appuie par devant
        tube("montant", (x, 0.18, 0.42), (x, 0.245, 0.82), 0.01, acier, e)
        tube("entretoise", (x, -0.17, 0.13), (x, 0.17, 0.13), 0.008, acier, e)
    return e


def table(pos=(0, 0, 0), rot_z=0.0, l=1.2, p=0.75, teinte="bois"):
    """Table de réunion : plateau 3 cm à 74 cm du sol, 4 pieds carrés de 5 cm, ceinture sous le plateau."""
    e = vide("table", pos, rot_z)
    bois = matiere("table-bois", teinte, 0.55)
    boite("plateau", (0, 0, 0.725), (l, p, 0.03), bois, 0.006, e)
    for x in (-l / 2 + 0.06, l / 2 - 0.06):
        for y in (-p / 2 + 0.06, p / 2 - 0.06):
            boite("pied", (x, y, 0.355), (0.05, 0.05, 0.71), bois, 0.004, e)
    boite("ceinture", (0, -p / 2 + 0.06, 0.68), (l - 0.12, 0.02, 0.07), bois, 0.003, e)
    boite("ceinture", (0, p / 2 - 0.06, 0.68), (l - 0.12, 0.02, 0.07), bois, 0.003, e)
    return e


def planche_pince(pos=(0, 0, 0), rot=(0, 0, 0)):
    """Planche à pince A4 : 32 x 23 cm, 4 mm, pince métallique en haut, feuille A4 (29,7 x 21 cm)."""
    import bpy
    e = vide("planche", pos)
    e.rotation_euler = rot
    boite("support", (0, 0, 0), (0.23, 0.32, 0.004), matiere("planche-bois", "bois", 0.6), 0.002, e)
    boite("feuille", (0, -0.012, 0.0025), (0.21, 0.297, 0.0006), matiere("papier", "papier", 0.9), 0.0, e)
    boite("pince", (0, 0.13, 0.008), (0.1, 0.035, 0.012), matiere("acier", "metal", 0.3, 1.0), 0.003, e)
    return e


def telephone(pos=(0, 0, 0), rot=(0, 0, 0)):
    """Téléphone : 15 x 7,2 x 0,8 cm, écran noir, coins arrondis."""
    e = vide("telephone", pos)
    e.rotation_euler = rot
    boite("coque", (0, 0, 0), (0.072, 0.15, 0.008), matiere("coque", "gris", 0.4), 0.003, e)
    boite("ecran", (0, 0, 0.0041), (0.066, 0.142, 0.0004), matiere("ecran", "noir", 0.1), 0.0, e)
    return e
