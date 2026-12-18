"""Personnages en 3D, humains stylisés, rendus avec Blender.

Base : le maillage, le squelette et les pondérations de MakeHuman (licence CC0, voir modeles/makehuman/LICENCE-CC0.md).
On construit dans Blender le corps, son squelette (163 os, mains et visage compris), on stylise
(tête un peu plus grosse, vêtements et cheveux en coques lisses), on pose les os, puis Cycles rend la scène.
Unités du modèle : le décimètre.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
MH = ICI / "modeles" / "makehuman"


def lire_obj(chemin=MH / "base.obj"):
    V, faces, groupes = [], [], []
    g = None
    for ligne in open(chemin):
        if ligne.startswith("v "):
            V.append([float(x) for x in ligne.split()[1:4]])
        elif ligne.startswith("g "):
            g = ligne.split()[1]
        elif ligne.startswith("f "):
            faces.append([int(x.split("/")[0]) - 1 for x in ligne.split()[1:]])
            groupes.append(g)
    return np.array(V), faces, groupes


def cible(nom):
    """Cible de forme MakeHuman (CC0) : déplacements de sommets, en décimètres."""
    idx, d = [], []
    for ligne in open(MH / "cibles" / f"{nom}.target"):
        if ligne.startswith("#") or not ligne.strip():
            continue
        a = ligne.split()
        idx.append(int(a[0]))
        d.append([float(x) for x in a[1:4]])
    return np.array(idx, int), np.array(d, float).reshape(-1, 3)


STYLE = {   # stylisation commune : grands yeux, tête plus ronde et plus jeune, nez discret
    "l-eye-scale-incr": 1.0, "r-eye-scale-incr": 1.0,
    "head-round": 0.6, "head-age-decr": 0.5, "head-scale-horiz-incr": 0.25, "head-scale-vert-incr": 0.2,
    "nose-scale-horiz-decr": 0.35, "nose-scale-vert-decr": 0.3, "nose-scale-depth-decr": 0.35,
}


class Base:
    def __init__(self, morphes=None):
        self.V, self.faces, self.groupes = lire_obj()
        for nom, w in (morphes or {}).items():
            i, d = cible(nom)
            self.V[i] += w * d
        sk = json.loads((MH / "default.mhskel").read_text())
        self.os = sk["bones"]
        self.joints = {k: self.V[v].mean(0) for k, v in sk["joints"].items()}
        self.plans = sk["planes"]
        self.poids = json.loads((MH / "default_weights.mhw").read_text())["weights"]

    def faces_de(self, *prefixes):
        return [f for f, g in zip(self.faces, self.groupes) if any(g == p or g.startswith(p) for p in prefixes)]


def mh_vers_blender(p):
    p = np.asarray(p, float)
    return np.stack([p[..., 0], -p[..., 2], p[..., 1]], axis=-1)


def creer_personnage(base: Base, nom="perso", tete=1.22, couleurs=None, cheveux=True, yeux_k=1.18):
    """Crée dans la scène Blender courante un personnage : corps, yeux, vêtements, cheveux, squelette.
    Renvoie l'objet squelette (armature)."""
    import bpy
    from mathutils import Vector
    couleurs = couleurs or {}
    VB = mh_vers_blender(base.V)

    def matiere(nom_m, rgb, rugo=0.7, sss=0.0, brillant=0.0):
        m = bpy.data.materials.new(nom_m)
        m.use_nodes = True
        b = m.node_tree.nodes.get("Principled BSDF")
        b.inputs["Base Color"].default_value = (*rgb, 1)
        b.inputs["Roughness"].default_value = rugo
        if sss:
            b.inputs["Subsurface Weight"].default_value = sss
            b.inputs["Subsurface Radius"].default_value = (1.0, 0.4, 0.25)
            b.inputs["Subsurface Scale"].default_value = 0.08
        if brillant:
            b.inputs["Coat Weight"].default_value = brillant
        return m

    def objet(nom_o, faces, mats=None, mat_par_face=None, lisse=1):
        me = bpy.data.meshes.new(nom_o)
        me.from_pydata(VB.tolist(), [], faces)
        me.update()
        ob = bpy.data.objects.new(nom_o, me)
        bpy.context.scene.collection.objects.link(ob)
        for p in me.polygons:
            p.use_smooth = True
        for m in mats or []:
            me.materials.append(m)
        if mat_par_face is not None:
            for p, k in zip(me.polygons, mat_par_face):
                p.material_index = k
        # pondérations du squelette
        for os_, lst in base.poids.items():
            vg = ob.vertex_groups.new(name=os_)
            par = {}
            for v, w in lst:
                par.setdefault(w, []).append(v)
            for w, vs in par.items():
                vg.add(vs, w, "REPLACE")
        return ob

    peau = matiere("peau", couleurs.get("peau", (0.55, 0.36, 0.25)), 0.55, sss=0.25)
    haut = matiere("haut", couleurs.get("haut", (0.48, 0.66, 0.86)), 0.8)
    bas = matiere("bas", couleurs.get("bas", (0.22, 0.25, 0.32)), 0.85)
    chaussure = matiere("chaussures", couleurs.get("chaussures", (0.93, 0.92, 0.9)), 0.6)
    poil = matiere("cheveux", couleurs.get("cheveux", (0.06, 0.045, 0.04)), 0.55)

    corps = objet(nom + "-corps", base.faces_de("body"), [peau])
    # yeux : maillage « low-poly » de MakeHuman, posé sur les sommets du corps, avec sa texture stylisée
    oeil = bpy.data.materials.new("yeux")
    oeil.use_nodes = True
    nt = oeil.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(MH / "oeil-stylise.png"))
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.08
    bsdf.inputs["Coat Weight"].default_value = 1.0
    refs, vts, fo = [], [], []
    lecture = False
    for ligne in open(MH / "low-poly.mhclo"):
        if ligne.startswith("verts"):
            lecture = True
            continue
        if lecture and ligne.strip():
            refs.append(int(ligne.split()[0]))
    for ligne in open(MH / "low-poly.obj"):
        if ligne.startswith("vt "):
            vts.append([float(x) for x in ligne.split()[1:3]])
        elif ligne.startswith("f "):
            fo.append([tuple(int(x) - 1 for x in c.split("/")[:2]) for c in ligne.split()[1:]])
    yeux = objet(nom + "-yeux", [[refs[v] for v, _ in f] for f in fo], [oeil])
    uv = yeux.data.uv_layers.new(name="uv")
    k = 0
    for f in fo:
        for _, t in f:
            uv.data[k].uv = vts[t]
            k += 1
    # vêtements : la coque « tights » de MakeHuman, partagée en haut, bas et chaussures selon la hauteur
    ft = base.faces_de("helper-tights")
    y = np.array([base.V[f].mean(0)[1] for f in ft])
    hanche = base.joints["pelvis.L____head"][1] + 0.35
    cheville = base.joints["foot.L____head"][1] + 0.1
    idx = np.where(y > hanche, 0, np.where(y > cheville, 1, 2))
    habits = objet(nom + "-habits", ft, [haut, bas, chaussure], idx)
    objets = [corps, yeux, habits]
    fb = base.faces_de("body")
    yl = base.V[[v for f in base.faces_de("helper-l-eye") for v in f]].mean(0)
    yr = base.V[[v for f in base.faces_de("helper-r-eye") for v in f]].mean(0)
    oc = (yl + yr) / 2                      # entre les yeux
    tete_w = dict(base.poids.get("head", []))
    def zone(cond):
        out = []
        for f in fb:
            P = base.V[f]
            if all(tete_w.get(v, 0) > 0.5 for v in f) and cond(P.mean(0) - oc):
                out.append(f)
        return out
    if cheveux:
        def crane(d):
            x, y, z = d
            # ligne des cheveux : haut du front devant (0,75 dm au-dessus des yeux), nuque derrière
            t = np.clip((z + 0.35) / -0.95, 0, 1)
            limite = 0.75 * (1 - t) + (-0.72) * t
            # tempes un peu dégagées, oreilles libres
            if abs(x) > 0.55 and z > -0.75:
                limite = max(limite, 0.42)
            return y > limite
        cv = objet(nom + "-cheveux", zone(crane), [poil])
        objets.append(cv)
    def sourcil(d):
        x, y, z = d
        return 0.17 < y < 0.32 and 0.09 < abs(x) < 0.52 and z > -0.25
    sc_ = objet(nom + "-sourcils", zone(sourcil), [poil])
    objets.append(sc_)
    # squelette
    arm = bpy.data.armatures.new(nom + "-os")
    ao = bpy.data.objects.new(nom + "-squelette", arm)
    bpy.context.scene.collection.objects.link(ao)
    bpy.context.view_layer.objects.active = ao
    bpy.ops.object.mode_set(mode="EDIT")
    eb = {}
    for n, d in base.os.items():
        b = arm.edit_bones.new(n)
        b.head = Vector(mh_vers_blender(base.joints[d["head"]]))
        b.tail = Vector(mh_vers_blender(base.joints[d["tail"]]))
        pl = d.get("rotation_plane")
        if pl and pl in base.plans:
            a, b_, c = (mh_vers_blender(base.joints[j]) for j in base.plans[pl])
            nrm = np.cross(np.asarray(b_) - a, np.asarray(c) - a)
            if np.linalg.norm(nrm) > 1e-9:
                b.align_roll(Vector(nrm / np.linalg.norm(nrm)))
        eb[n] = b
    for n, d in base.os.items():
        if d.get("parent"):
            eb[n].parent = eb[d["parent"]]
    bpy.ops.object.mode_set(mode="OBJECT")
    for ob in objets:
        ob.parent = ao
        mod = ob.modifiers.new("os", "ARMATURE")
        mod.object = ao
        s = ob.modifiers.new("lisse", "SUBSURF")
        s.levels = 1
        s.render_levels = 2
    # coques : un peu d'épaisseur et de volume
    d = habits.modifiers.new("epaisseur", "SOLIDIFY")
    d.thickness = 0.03
    for ob in objets:
        if ob.name.endswith("-cheveux"):
            d = ob.modifiers.new("volume", "SOLIDIFY")
            d.thickness = 0.42
            d.offset = 1.0
            ob.modifiers.move(len(ob.modifiers) - 1, 1)
        if ob.name.endswith("-sourcils"):
            d = ob.modifiers.new("volume", "SOLIDIFY")
            d.thickness = 0.05
            d.offset = 1.0
    # stylisation : tête un peu plus grosse, yeux plus grands, visage adouci
    pb = ao.pose.bones["head"]
    pb.scale = (tete, tete, tete)
    for o_ in ("eye.L", "eye.R", "orbicularis03.L", "orbicularis03.R", "orbicularis04.L", "orbicularis04.R"):
        if o_ in ao.pose.bones:
            ao.pose.bones[o_].scale = (yeux_k, yeux_k, yeux_k)
    vg = corps.vertex_groups.new(name="adoucir")
    tete_v = [v for v, w in base.poids.get("head", []) if w > 0.3]
    vg.add(tete_v, 1.0, "REPLACE")
    ls = corps.modifiers.new("adoucir", "LAPLACIANSMOOTH")
    ls.vertex_group = "adoucir"
    ls.lambda_factor = 0.6
    ls.iterations = 6
    corps.modifiers.move(len(corps.modifiers) - 1, 0)
    return ao


def tourner(ao, os_, axe, deg):
    """Tourne un os autour d'un axe du monde (x : vers la gauche du personnage vu de face,
    y : vers l'arrière, z : vers le haut), autour de sa tête. Les os enfants suivent."""
    import bpy
    from mathutils import Matrix, Vector
    bpy.context.view_layer.update()
    pb = ao.pose.bones[os_]
    M = pb.matrix.copy()
    h = M.to_translation()
    R = Matrix.Rotation(math.radians(deg), 4, Vector(axe))
    pb.matrix = Matrix.Translation(h) @ R @ Matrix.Translation(-h) @ M
    bpy.context.view_layer.update()


def scene_vide(largeur=900, hauteur=900, echantillons=48):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = echantillons
    sc.cycles.use_denoising = True
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Base Contrast"
    sc.render.film_transparent = True
    sc.render.resolution_x, sc.render.resolution_y = largeur, hauteur
    monde = bpy.data.worlds.new("monde")
    monde.use_nodes = True
    monde.node_tree.nodes["Background"].inputs[0].default_value = (0.92, 0.95, 1.0, 1)
    monde.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    sc.world = monde
    return sc


def lumieres(force=3.2):
    import bpy
    from mathutils import Vector

    def zone(nom, pos, cible, energie, taille):
        l = bpy.data.lights.new(nom, "AREA")
        l.energy = energie
        l.size = taille
        o = bpy.data.objects.new(nom, l)
        bpy.context.scene.collection.objects.link(o)
        o.location = pos
        d = Vector(cible) - Vector(pos)
        o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    zone("cle", (-14, -18, 22), (0, 0, 4), 2600 * force / 3.2, 10)
    zone("contre", (16, 14, 14), (0, 0, 6), 900, 8)
    zone("bouche", (12, -20, 4), (0, 0, 4), 500, 12)


def camera(pos, cible, focale=50, ortho=None):
    import bpy
    from mathutils import Vector
    c = bpy.data.cameras.new("cam")
    c.lens = focale
    c.clip_start, c.clip_end = 0.5, 500
    if ortho:
        c.type = "ORTHO"
        c.ortho_scale = ortho
    o = bpy.data.objects.new("cam", c)
    bpy.context.scene.collection.objects.link(o)
    o.location = pos
    d = Vector(cible) - Vector(pos)
    o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = o
    return o


def sol_ombre():
    """Sol invisible qui reçoit seulement l'ombre (attrape-ombre)."""
    import bpy
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -8.45))
    p = bpy.context.active_object
    p.is_shadow_catcher = True
    return p
