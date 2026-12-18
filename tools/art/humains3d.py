"""Personnages 3D stylisés : corps et coiffures de Quaternius (« Universal Base Characters », CC0,
voir modeles/quaternius/LICENCE-CC0.txt), habillés, posés et rendus avec Blender.

Les vêtements sont taillés dans le corps lui-même : on copie la peau d'une zone (buste et bras, jambes, pieds),
on la coupe net par des plans (ourlets droits), on la lisse pour effacer les muscles, puis on la décolle
de quelques millimètres. Ils suivent ainsi le squelette sans réglage. La peau cachée dessous est retirée.
Unités : le mètre. Le personnage regarde vers -y.
"""
from __future__ import annotations

import math
from pathlib import Path

ICI = Path(__file__).resolve().parent
Q = ICI / "modeles" / "quaternius"

COULEURS = {   # vêtements : teinte du rôle, en RVB linéaire
    "ciel": (0.30, 0.52, 0.80), "lavande": (0.48, 0.40, 0.75), "sauge": (0.38, 0.6, 0.45),
    "jaune": (0.85, 0.66, 0.2), "gris": (0.45, 0.48, 0.52), "pantalon": (0.12, 0.13, 0.17),
    "jean": (0.13, 0.19, 0.32), "beige": (0.62, 0.52, 0.38), "blanc": (0.85, 0.85, 0.83),
    "brun": (0.12, 0.07, 0.04), "anthracite": (0.06, 0.065, 0.075), "noir": (0.008, 0.007, 0.006), "chatain": (0.10, 0.055, 0.03),
}


def _importer(fichier):
    import bpy
    avant = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(fichier))
    return [o for o in bpy.data.objects if o not in avant]


def matiere(nom, rgb, rugo=0.8, sheen=0.0):
    import bpy
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rugo
    if sheen:
        b.inputs["Sheen Weight"].default_value = sheen
    return m


class Humain:
    def __init__(self, nom, sexe="Female", cheveux="Hair_Buns", peau="clair", couleur_cheveux="brun"):
        import bpy
        objs = _importer(Q / "corps" / f"Superhero_{sexe}_FullBody.gltf")
        self.arm = [o for o in objs if o.type == "ARMATURE"][0]
        for o in [o for o in objs if o.name.startswith("Icosphere")]:
            bpy.data.objects.remove(o)
        self.arm.name = nom
        self.corps = [o for o in self.arm.children if o.type == "MESH" and o.name.lower().startswith("superhero")][0]
        self.sourcils = [o for o in self.arm.children if o.name.startswith("Eyebrows")][0]
        self.yeux = [o for o in self.arm.children if o.name.startswith("Eyes")][0]
        self.sexe = sexe
        # teint : la texture du pack, assombrie au besoin par un filtre multiplicatif
        TEINTS = {"clair": None, "mat": (0.78, 0.66, 0.58), "fonce": (0.52, 0.38, 0.3), "tres_fonce": (0.36, 0.25, 0.19)}
        filtre = TEINTS.get(peau)
        if filtre:
            for m in self.corps.data.materials:
                nt = m.node_tree
                bsdf = nt.nodes.get("Principled BSDF")
                lien = bsdf.inputs["Base Color"].links[0] if bsdf.inputs["Base Color"].links else None
                if lien:
                    mix = nt.nodes.new("ShaderNodeMix")
                    mix.data_type = "RGBA"
                    mix.blend_type = "MULTIPLY"
                    mix.inputs[0].default_value = 1.0
                    mix.inputs[7].default_value = (*filtre, 1)
                    nt.links.new(lien.from_socket, mix.inputs[6])
                    nt.links.new(mix.outputs[2], bsdf.inputs["Base Color"])
        poil = matiere(nom + "-poil", COULEURS[couleur_cheveux], 0.62, sheen=0.0)
        poil.node_tree.nodes.get("Principled BSDF").inputs["Specular IOR Level"].default_value = 0.25
        self.sourcils.data.materials.clear()
        self.sourcils.data.materials.append(poil)
        self.cheveux = None
        if cheveux:
            for o in _importer(Q / "cheveux" / f"{cheveux}.gltf"):
                if o.type == "MESH":
                    mw = o.matrix_world.copy()
                    o.parent = self.arm
                    o.parent_type = "BONE"
                    o.parent_bone = "Head"
                    o.matrix_world = mw
                    o.data.materials.clear()
                    o.data.materials.append(poil)
                    self.cheveux = o
                else:
                    bpy.data.objects.remove(o)

    # ------------------------------------------------------------ repères
    def os_monde(self, nom, bout="head"):
        b = self.arm.data.bones[nom]
        return self.arm.matrix_world @ (b.head_local if bout == "head" else b.tail_local)

    # ------------------------------------------------------------ vêtements
    def _piece(self, nom, coupes, garder, ecart, couleur, lissage=8, epaisseur=0.004, rugo=0.85, trou=None, semelle=None,
               evase=None, ourlet=None, combler=0):
        """Copie de la peau, coupée par des plans (point, normale : on garde le côté de la normale)
        puis filtrée par garder(centre_de_face_monde)."""
        import bmesh
        import bpy
        from mathutils import Vector
        c = self.corps
        g = c.copy()
        g.data = c.data.copy()
        g.name = f"{self.arm.name}-{nom}"
        bpy.context.scene.collection.objects.link(g)
        M = c.matrix_world
        Mi = M.inverted()
        bm = bmesh.new()
        bm.from_mesh(g.data)
        # les coutures de texture dédoublent les sommets : on les soude, sinon le tissu se déchire
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        for p, n in coupes:
            po = Mi @ Vector(p)
            no = (Mi.to_3x3() @ Vector(n)).normalized()
            geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
            bmesh.ops.bisect_plane(bm, geom=geom, plane_co=po, plane_no=no, clear_inner=True)
        dehors = [f for f in bm.faces if not garder(M @ f.calc_center_median())]
        bmesh.ops.delete(bm, geom=dehors, context="FACES")
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if ourlet is not None:
            # une seule coque pour le haut et le pantalon : l'ourlet est une arête nette, pas un empilement
            z_o = ourlet[0]
            geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
            bmesh.ops.bisect_plane(bm, geom=geom, plane_co=Mi @ Vector((0, 0, z_o)), plane_no=(Mi.to_3x3() @ Vector((0, 0, 1))).normalized())
        if trou is not None:
            # encolure ronde : on retire ce qui est dans un cylindre penché vers l'avant (coupe nette ensuite)
            (cx, cy, cz), r, pente = trou
            dedans = []
            for f in bm.faces:
                q = M @ f.calc_center_median()
                dz = q.z - cz
                # devant, l'encolure descend un peu ; derrière, elle reste au ras du cou
                bas = -0.07 if q.y < cy else 0.005
                if dz > bas and math.hypot(q.x - cx, (q.y - cy) + dz * pente) < r:
                    dedans.append(f)
            bmesh.ops.delete(bm, geom=dedans, context="FACES")
            # bord de l'encolure ramené sur le cylindre : un ourlet rond et net
            Mi3 = Mi
            for v in bm.verts:
                if not v.is_boundary:
                    continue
                q = M @ v.co
                dz = q.z - cz
                if dz < -0.16:
                    continue
                ux, uy = q.x - cx, (q.y - cy) + dz * pente
                rr = math.hypot(ux, uy)
                if rr < 1e-6 or rr > r * 2.4:
                    continue
                nx, ny = cx + ux / rr * r, cy + uy / rr * r - dz * pente
                q.x, q.y = nx, ny
                if q.y > cy and dz > -0.01:
                    q.z = cz + 0.008      # derrière, le col suit une ligne nette au ras du cou
                v.co = Mi3 @ q
        # positions d'origine (avant comblement) : elles servent à savoir quelle peau est couverte
        if not hasattr(self, "_orig"):
            self._orig = {}
        self._orig[g.name] = ([M @ v.co for v in bm.verts], [M @ v.co for v in bm.verts if v.is_boundary])
        if combler:
            # le tissu passe par-dessus les creux du corps (sillon, entrejambe, dessous des seins) sans
            # rétrécir les bosses : on remplit chaque creux jusqu'à la surface lissée (fermeture morphologique)
            import numpy as np
            bm.verts.index_update()
            bm.verts.ensure_lookup_table()
            bm.normal_update()
            P = np.array([tuple(M @ v.co) for v in bm.verts])
            N = np.array([tuple((M.to_3x3() @ v.normal).normalized()) for v in bm.verts])
            voisins = [[e.other_vert(v).index for e in v.link_edges] for v in bm.verts]
            fixe = np.array([v.is_boundary for v in bm.verts])
            if ourlet is not None:   # l'ourlet ne bouge pas : il reste une couture droite
                fixe |= np.abs(P[:, 2] - ourlet[0]) < 0.02
            # lissage de Taubin (pas λ puis pas μ) : il efface les détails sans faire maigrir bras et jambes
            Sm = P.copy()
            n_v = len(voisins)
            lignes = np.repeat(np.arange(n_v), [len(vs) for vs in voisins])
            cols = np.concatenate([vs for vs in voisins if vs]) if n_v else np.zeros(0, int)
            deg = np.array([max(1, len(vs)) for vs in voisins], float)
            def moyenne(X):
                acc = np.zeros_like(X)
                np.add.at(acc, lignes, X[cols])
                return acc / deg[:, None]
            for _ in range(combler):
                for f_ in (0.5, -0.53):
                    Sm = np.where(fixe[:, None], Sm, Sm + f_ * (moyenne(Sm) - Sm))
            creux = np.einsum("ij,ij->i", Sm - P, N)
            creux = np.where(fixe, 0.0, creux)
            P2 = P + N * np.clip(creux, 0, 0.05)[:, None]
            for v, q in zip(bm.verts, P2):
                v.co = Mi @ Vector(tuple(q))
        # poids de lissage : 0 sur l'ourlet et ses deux rangs voisins, 1 ailleurs (l'ourlet reste net)
        bord = {v.index for v in bm.verts if v.is_boundary}
        anneau = set(bord)
        for _ in range(2):
            anneau |= {e.other_vert(v).index for v in bm.verts if v.index in anneau for e in v.link_edges}
        if ourlet is not None:
            # l'ourlet reste droit : ses sommets ne glissent pas pendant le lissage
            z_o = ourlet[0]
            anneau |= {v.index for v in bm.verts if abs((M @ v.co).z - z_o) < 0.012}
        if ourlet is not None:
            # arête de l'ourlet marquée : la subdivision la garde droite (une couture nette)
            pli = bm.edges.layers.float.get("crease_edge") or bm.edges.layers.float.new("crease_edge")
            for e in bm.edges:
                if all(abs((M @ v.co).z - ourlet[0]) < 1e-4 for v in e.verts):
                    e[pli] = 1.0
        interieur = [v.index for v in bm.verts if v.index not in anneau]
        bm.to_mesh(g.data)
        bm.free()
        vg = g.vertex_groups.new(name="lissage")
        vg.add(interieur, 1.0, "REPLACE")
        g.data.materials.clear()
        g.data.materials.append(matiere(g.name, COULEURS.get(couleur, couleur), rugo, sheen=0.4))
        if ourlet is not None:
            z_o, couleur_bas = ourlet
            g.data.materials.append(matiere(g.name + "-bas", COULEURS.get(couleur_bas, couleur_bas), rugo, sheen=0.3))
            for pf in g.data.polygons:
                pf.material_index = 1 if (M @ pf.center).z < z_o else 0
            # léger bourrelet le long de l'ourlet : on voit où le haut s'arrête
            vgo = g.vertex_groups.new(name="ourlet")
            for v in g.data.vertices:
                dz = (M @ v.co).z - z_o
                if -0.004 < dz < 0.016:
                    vgo.add([v.index], float(1 - abs(dz - 0.006) / 0.012) if abs(dz - 0.006) < 0.012 else 0.0, "REPLACE")
        if semelle is not None:
            g.data.materials.append(matiere(g.name + "-semelle", COULEURS.get(semelle[1], semelle[1]), 0.6))
            for pf in g.data.polygons:
                if (M @ pf.center).z < semelle[0]:
                    pf.material_index = 1
        for p in g.data.polygons:
            p.use_smooth = True
        # pile : lisser (au repos) -> décoller -> épaisseur -> squelette -> subdivision
        arm_mod = [m for m in g.modifiers if m.type == "ARMATURE"]
        for m in list(g.modifiers):
            if m.type != "ARMATURE":
                g.modifiers.remove(m)
        ls = g.modifiers.new("lisse", "SMOOTH")
        ls.iterations = lissage
        ls.factor = 0.6
        ls.vertex_group = "lissage"
        if evase is not None:
            z_ref, e_bas, hauteur = evase
            vgb = g.vertex_groups.new(name="bas")
            lis = {v.index for v in g.data.vertices for e_ in v.groups if e_.group == g.vertex_groups["lissage"].index}
            for v in g.data.vertices:
                q = M @ v.co
                t_ = min(1.0, max(0.0, (z_ref + 0.04 - q.z) / hauteur))
                if t_ > 0 and v.index in lis:
                    vgb.add([v.index], t_, "REPLACE")
            l2 = g.modifiers.new("lisse-bas", "SMOOTH")
            l2.iterations = 40
            l2.factor = 0.8
            l2.vertex_group = "bas"
        dp = g.modifiers.new("ecart", "DISPLACE")
        e_max = max(ecart, evase[1] if evase else ecart)
        dp.strength = e_max
        dp.mid_level = 0.0
        dp.direction = "NORMAL"
        if trou is not None or evase is not None:
            # près de l'encolure, le tissu colle au cou ; sous la taille, il s'évase et tombe droit
            vge = g.vertex_groups.new(name="ecart")
            for v in g.data.vertices:
                q = M @ v.co
                k = 1.0
                if trou is not None:
                    (cx, cy, cz), r, pente = trou
                    dz = q.z - cz
                    d_ = math.hypot(q.x - cx, (q.y - cy) + dz * pente) - r if dz > -0.15 else 1.0
                    k = min(1.0, 0.35 + max(d_, 0) / 0.05)
                e = ecart
                if evase is not None:
                    z_ref, e_bas, hauteur = evase
                    t_ = min(1.0, max(0.0, (z_ref - q.z) / hauteur))
                    e = ecart + (e_bas - ecart) * t_ * t_
                vge.add([v.index], float(k * e / e_max), "REPLACE")
            dp.vertex_group = "ecart"
        if ourlet is not None:
            bo = g.modifiers.new("bourrelet", "DISPLACE")
            bo.strength = 0.004
            bo.mid_level = 0.0
            bo.vertex_group = "ourlet"
            vgd = g.vertex_groups.new(name="dessus")
            for v in g.data.vertices:
                dz = (M @ v.co).z - ourlet[0]
                if dz > -1e-4:
                    vgd.add([v.index], float(min(1.0, 0.55 + dz / 0.02)), "REPLACE")
            de = g.modifiers.new("dessus", "DISPLACE")
            de.strength = 0.007
            de.mid_level = 0.0
            de.vertex_group = "dessus"
            # pantalon : jambes plus amples et lissées (ni sillon, ni entrejambe en V, ni effet legging)
            vgj = g.vertex_groups.new(name="jambes")
            for v in g.data.vertices:
                q = M @ v.co
                if q.z < ourlet[0] - 0.01:
                    vgj.add([v.index], float(min(1.0, (ourlet[0] - 0.01 - q.z) / 0.08)), "REPLACE")
            lj = g.modifiers.new("lisse-jambes", "SMOOTH")
            lj.iterations = 18
            lj.factor = 0.5
            lj.vertex_group = "jambes"
            g.modifiers.move(g.modifiers.find("lisse-jambes"), 1)
            dj = g.modifiers.new("ampleur", "DISPLACE")
            dj.strength = 0.006
            dj.mid_level = 0.0
            dj.vertex_group = "jambes"
            g.modifiers.move(g.modifiers.find("ampleur"), 2)
        so = g.modifiers.new("epaisseur", "SOLIDIFY")
        so.thickness = epaisseur
        so.offset = -1
        n_av = len(g.modifiers)
        for m in arm_mod:
            # remettre le squelette après les déformations au repos
            while g.modifiers.find(m.name) < n_av - 1:
                bpy.ops.object.modifier_move_down({"object": g}, modifier=m.name) if False else g.modifiers.move(g.modifiers.find(m.name), n_av - 1)
        sd = g.modifiers.new("lisse2", "SUBSURF")
        sd.levels = 1
        sd.render_levels = 2
        return g

    def habiller(self, haut="ciel", bas="pantalon", chaussures="anthracite", manches="longues", semelle=None):
        """Haut à manches et encolure ronde, pantalon, chaussures à semelle. Retire la peau couverte."""
        import bmesh
        from mathutils import kdtree
        z_bassin = self.os_monde("pelvis").z
        z_cou = self.os_monde("neck_01").z
        cou = self.os_monde("neck_01")
        x_poignet = abs(self.os_monde("hand_l").x)
        x_coude = abs(self.os_monde("lowerarm_l").x)
        z_cheville = self.os_monde("foot_l").z
        x_manche = x_poignet - 0.035 if manches == "longues" else (x_coude + abs(self.os_monde("upperarm_l").x)) / 2
        hem_haut = z_bassin + 0.075
        taille_pant = z_bassin + 0.09
        cheville = z_cheville + 0.008
        r_cou = 0.082 if self.sexe == "Male" else 0.072
        pieces = []
        # une seule coque, du cou aux chevilles : le haut et le pantalon ne se chevauchent jamais
        pieces.append(self._piece("tenue", [((0, 0, z_cou + 0.02), (0, 0, -1)), ((0, 0, cheville), (0, 0, 1)),
                                            ((x_manche, 0, 0), (-1, 0, 0)), ((-x_manche, 0, 0), (1, 0, 0))],
                                  lambda p: True, 0.013, haut, lissage=14,
                                  trou=((0, cou.y + 0.005, z_cou - 0.03), r_cou, 0.3), ourlet=(hem_haut, bas), combler=160))
        # le haut (au-dessus de l'ourlet) suit le bassin et pas les cuisses : assis, l'ourlet reste à la taille
        self._sans_cuisses(pieces[-1], part_devant=0.0, part_derriere=0.3, z_min=hem_haut - 0.005)
        self.chaussures(chaussures, semelle or "blanc")
        # peau couverte : rentrée de 2 cm sous les vêtements (jamais de peau qui perce le tissu),
        # en fondu vers les ourlets pour ne pas ouvrir de vide visible
        c = self.corps
        M = c.matrix_world
        arbres = []
        for g in pieces:
            pts, bords = self._orig[g.name]
            kp = kdtree.KDTree(len(pts))
            for k, q in enumerate(pts):
                kp.insert(q, k)
            kp.balance()
            kb = kdtree.KDTree(max(1, len(bords)))
            for k, q in enumerate(bords):
                kb.insert(q, k)
            kb.balance()
            arbres.append((kp, kb))
        vg = c.vertex_groups.new(name="retrait")
        pieds = []
        for v in c.data.vertices:
            q = M @ v.co
            # poids : le plus fort parmi les vêtements qui couvrent ce point (bande de recouvrement comprise)
            w = 0.0
            for kp, kb in arbres:
                if kp.find(q)[2] < 1e-4:
                    w = max(w, min(1.0, kb.find(q)[2] / 0.03))
            if q.z < z_cheville + 0.02:
                pieds.append(v.index)    # pied : rentré plus loin, dans la chaussure
                continue
            if w > 0:
                vg.add([v.index], w, "REPLACE")
        d = c.modifiers.new("retrait", "DISPLACE")
        d.strength = -0.05
        d.mid_level = 0.0
        d.direction = "NORMAL"
        d.vertex_group = "retrait"
        c.modifiers.move(c.modifiers.find("retrait"), 0)
        bm = bmesh.new()
        bm.from_mesh(c.data)
        sous = [f for f in bm.faces if all((M @ v.co).z < z_cheville + 0.012 for v in f.verts)]
        bmesh.ops.delete(bm, geom=sous, context="FACES")
        bm.to_mesh(c.data)
        bm.free()
        vp = c.vertex_groups.new(name="pieds")
        vp.add([v.index for v in c.data.vertices if (M @ v.co).z < z_cheville + 0.02], 1.0, "REPLACE")
        dpi = c.modifiers.new("pieds", "DISPLACE")
        dpi.strength = -0.05
        dpi.mid_level = 0.0
        dpi.vertex_group = "pieds"
        c.modifiers.move(c.modifiers.find("pieds"), 1)

    def chaussures(self, dessus="anthracite", semelle="blanc"):
        """Baskets modelées : une forme de chaussure (talon, cou-de-pied, bout arrondi) sur une semelle,
        attachées à l'os du pied. Le pied est rentré dedans."""
        import bmesh
        import bpy
        from mathutils import Vector
        m_dessus = matiere(self.arm.name + "-chaussure", COULEURS.get(dessus, dessus), 0.55, sheen=0.2)
        m_sem = matiere(self.arm.name + "-semelle", COULEURS.get(semelle, semelle), 0.5)
        for c in ("l", "r"):
            cheville = self.os_monde(f"foot_{c}")
            balle = self.os_monde(f"ball_{c}")
            d = Vector((balle.x - cheville.x, balle.y - cheville.y, 0)).normalized()
            n = Vector((-d.y, d.x, 0))
            talon = Vector((cheville.x, cheville.y, 0)) - d * 0.065
            L = (Vector((balle.x, balle.y, 0)) - talon).length + 0.105
            W = 0.1 if self.sexe == "Male" else 0.09
            def profil(t):   # hauteur du dessus selon la position du talon (0) à la pointe (1)
                pts = [(0, 0.09), (0.3, 0.102), (0.55, 0.082), (0.8, 0.066), (1.0, 0.05)]
                for (t0, h0), (t1, h1) in zip(pts, pts[1:]):
                    if t <= t1:
                        return h0 + (h1 - h0) * (t - t0) / (t1 - t0)
                return pts[-1][1]
            def largeur(t):
                base = W * (0.78 + 0.22 * math.sin(min(1.0, t * 1.4) * math.pi / 2))
                if t > 0.8:   # bout arrondi
                    base *= math.sqrt(max(0.05, 1 - ((t - 0.8) / 0.2) ** 2)) * 0.6 + 0.4
                return base
            bm = bmesh.new()
            nl, nw = 14, 7
            couches = (-0.004, 0.028, None)      # dessous, haut de la semelle, dessus
            grille = {}
            for i in range(nl + 1):
                t = i / nl
                for k in range(nw + 1):
                    u = k / nw * 2 - 1
                    for h_, zc in enumerate(couches):
                        z = zc if zc is not None else 0.03 + (profil(t) - 0.03) * (1 - 0.35 * u * u)
                        ww = largeur(t) * (1.04 if h_ < 2 else 1.0)
                        p = talon + d * (t * L) + n * (u * ww / 2)
                        grille[i, k, h_] = bm.verts.new((p.x, p.y, z))
            H = len(couches) - 1
            for i in range(nl):
                for k in range(nw):
                    bm.faces.new([grille[i, k, H], grille[i + 1, k, H], grille[i + 1, k + 1, H], grille[i, k + 1, H]])
                    bm.faces.new([grille[i, k, 0], grille[i, k + 1, 0], grille[i + 1, k + 1, 0], grille[i + 1, k, 0]])
            for h_ in range(H):
                for i in range(nl):
                    for k in (0, nw):
                        a0, b0 = grille[i, k, h_], grille[i + 1, k, h_]
                        a1, b1 = grille[i, k, h_ + 1], grille[i + 1, k, h_ + 1]
                        bm.faces.new([a0, b0, b1, a1] if k == 0 else [b0, a0, a1, b1])
                for i, sens in ((0, 1), (nl, -1)):
                    for k in range(nw):
                        q = [grille[i, k, h_], grille[i, k + 1, h_], grille[i, k + 1, h_ + 1], grille[i, k, h_ + 1]]
                        bm.faces.new(q if sens > 0 else q[::-1])
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            me = bpy.data.meshes.new(f"{self.arm.name}-chaussure-{c}")
            bm.to_mesh(me)
            bm.free()
            o = bpy.data.objects.new(me.name, me)
            bpy.context.scene.collection.objects.link(o)
            me.materials.append(m_dessus)
            me.materials.append(m_sem)
            for pf in me.polygons:
                pf.use_smooth = True
                if pf.center.z < 0.03:
                    pf.material_index = 1
            sd = o.modifiers.new("lisse", "SUBSURF")
            sd.levels = 2
            sd.render_levels = 3
            mw = o.matrix_world.copy()
            o.parent = self.arm
            o.parent_type = "BONE"
            o.parent_bone = f"foot_{c}"
            o.matrix_world = mw

    def _sans_cuisses(self, g, part_devant=0.3, part_derriere=0.45, z_min=None):
        """Le bas du haut suit surtout le bassin : sinon il se plie en jupe quand on s'assoit.
        Devant, il garde un peu des cuisses pour se poser sur les genoux au lieu de les traverser."""
        import numpy as np
        y_bassin = self.os_monde("pelvis").y
        noms = [n for n in ("thigh_l", "thigh_r", "calf_l", "calf_r") if n in g.vertex_groups]
        if not noms or "pelvis" not in g.vertex_groups:
            return
        gp = g.vertex_groups["pelvis"]
        ids = {g.vertex_groups[n].index: n for n in noms}
        M = g.matrix_world
        for v in g.data.vertices:
            q = M @ v.co
            if z_min is not None and q.z < z_min:
                continue
            garder = part_devant if q.y < y_bassin - 0.03 else (part_derriere if q.y > y_bassin + 0.03 else 0.0)
            total = 0.0
            for e in v.groups:
                if e.group in ids:
                    total += e.weight * (1 - garder)
                    e.weight = e.weight * garder
            if total > 0:
                gp.add([v.index], total, "ADD")

    def tourner_sur_lui(self, os_, deg):
        """Fait tourner un os sur son propre axe (pronation, supination)."""
        b = self.arm.pose.bones[os_]
        Mw = self.arm.matrix_world
        axe = (Mw @ b.tail) - (Mw @ b.head)
        self.tourner(os_, tuple(axe.normalized()), deg)

    # ------------------------------------------------------------ pose
    def tourner(self, os_, axe, deg):
        """Tourne un os autour d'un axe du monde (x : à gauche du personnage... vu de face : vers la droite
        de l'image ; y : vers l'arrière ; z : vers le haut), autour de sa tête ; les enfants suivent."""
        import bpy
        from mathutils import Matrix, Vector
        bpy.context.view_layer.update()
        pb = self.arm.pose.bones[os_]
        Mw = self.arm.matrix_world
        M = Mw @ pb.matrix
        h = M.to_translation()
        R = Matrix.Rotation(math.radians(deg), 4, Vector(axe))
        pb.matrix = Mw.inverted() @ (Matrix.Translation(h) @ R @ Matrix.Translation(-h) @ M)
        bpy.context.view_layer.update()

    def bras_le_long(self, angle=77):
        self.tourner("upperarm_l", (0, 1, 0), angle)
        self.tourner("upperarm_r", (0, 1, 0), -angle)
        # paumes tournées vers les cuisses, coudes un peu fléchis, doigts détendus
        self.tourner_sur_lui("upperarm_l", 70)
        self.tourner_sur_lui("upperarm_r", -70)
        self.tourner("lowerarm_l", (1, 0, 0), -10)
        self.tourner("lowerarm_r", (1, 0, 0), -10)


# ---------------------------------------------------------------- expressions
EXPRESSIONS = {
    "neutre": {},
    "attentif": {"sourire": 0.2, "hausse": 0.25},
    "content": {"sourire": 0.85, "hausse": 0.2},
    "inquiet": {"inquiet": 0.9, "triste": 0.35},
    "fache": {"fronce": 1.0, "triste": 0.25},
    "surpris": {"hausse": 1.0},
    "triste": {"triste": 0.8, "inquiet": 0.6},
    "pensif": {"fronce": 0.25, "regard_haut": 0.6, "regard_g": 0.4},
    "soulage": {"sourire": 0.45, "inquiet": 0.2},
}


def _cles(ob, defs):
    """Ajoute des clés de forme : defs = nom -> fonction(position monde, indice) -> déplacement monde (Vector)."""
    from mathutils import Vector
    if ob.data.shape_keys is None:
        ob.shape_key_add(name="Base", from_mix=False)
    M = ob.matrix_world
    Mi3 = M.to_3x3().inverted()
    base = [M @ v.co for v in ob.data.vertices]
    for nom, f in defs.items():
        k = ob.shape_key_add(name=nom, from_mix=False)
        for i, q in enumerate(base):
            d = f(q, i)
            if d is not None:
                k.data[i].co = ob.data.vertices[i].co + Mi3 @ Vector(d)


def preparer_visage(h: "Humain"):
    """Clés de forme pour la bouche, les sourcils et le regard, placées d'après le visage de chaque modèle."""
    import numpy as np
    from mathutils import Matrix, Vector
    c = h.corps
    M = c.matrix_world
    co = np.array([M @ v.co for v in c.data.vertices])
    yeux = np.array([h.yeux.matrix_world @ v.co for v in h.yeux.data.vertices])
    z_oeil = float(yeux[:, 2].mean())
    # ligne de la bouche : le creux entre les lèvres, sur l'axe du visage
    meilleur, z_m = -1, z_oeil - 0.072
    for z in np.arange(z_oeil - 0.10, z_oeil - 0.055, 0.002):
        m = (np.abs(co[:, 0]) < 0.004) & (np.abs(co[:, 2] - z) < 0.0025)
        if m.any():
            y = co[m, 1].min()
            if y > meilleur and z < z_oeil - 0.06:
                pass
    prof = []
    for z in np.arange(z_oeil - 0.10, z_oeil - 0.05, 0.002):
        m = (np.abs(co[:, 0]) < 0.004) & (np.abs(co[:, 2] - z) < 0.0025)
        if m.any():
            prof.append((z, co[m, 1].min()))
    prof = np.array(prof)
    # sous le bout du nez (le point le plus en avant), les deux lèvres avancent ; la bouche est le creux entre elles
    z_nez = float(prof[np.argmin(prof[:, 1]), 0])
    zone = prof[(prof[:, 0] < z_nez - 0.012) & (prof[:, 0] > z_nez - 0.05)]
    ys = zone[:, 1]
    minima = [k for k in range(1, len(ys) - 1) if ys[k] <= ys[k - 1] and ys[k] <= ys[k + 1]]
    if len(minima) >= 2:
        minima = sorted(minima, key=lambda k: ys[k])[:2]
        a_, b_ = sorted(minima)
        k_creux = a_ + int(np.argmax(ys[a_:b_ + 1]))
        z_m = float(zone[k_creux, 0])
    else:
        z_m = z_nez - 0.028
    y_av = float(prof[:, 1].min())
    w = 0.024 if h.sexe == "Female" else 0.026
    coins = []
    for sx in (-1, 1):
        m = (np.abs(co[:, 0] - sx * w) < 0.004) & (np.abs(co[:, 2] - z_m) < 0.004) & (co[:, 1] < y_av + 0.05)
        y_c = float(co[m, 1].min()) if m.any() else y_av + 0.015
        coins.append(np.array([sx * w, y_c, z_m]))
    h._bouche = (z_m, coins)

    def bosse(q, centre, r):
        d = np.linalg.norm(np.asarray(q) - centre)
        return math.exp(-(d / r) ** 2)

    def sourire(q, i):
        out = np.zeros(3)
        for cc in coins:
            k = bosse(q, cc, 0.015)
            if k > 0.01:
                out += k * np.array([np.sign(cc[0]) * 0.004, 0.002, 0.0085])
            j = bosse(q, cc + np.array([np.sign(cc[0]) * 0.01, 0, 0.022]), 0.016)
            if j > 0.01:
                out += j * np.array([0, -0.002, 0.0045])
        return tuple(out) if out.any() else None

    def triste(q, i):
        out = np.zeros(3)
        for cc in coins:
            k = bosse(q, cc, 0.012)
            if k > 0.01:
                out += k * np.array([-np.sign(cc[0]) * 0.002, 0.0, -0.0075])
        return tuple(out) if out.any() else None

    _cles(c, {"sourire": sourire, "triste": triste})
    # sourcils : le côté intérieur près du nez, l'extérieur vers la tempe
    sb = np.array([h.sourcils.matrix_world @ v.co for v in h.sourcils.data.vertices])
    xmax = np.abs(sb[:, 0]).max()

    def interieur(q):
        return max(0.0, 1 - abs(q[0]) / (xmax * 0.75))

    _cles(h.sourcils, {
        "hausse": lambda q, i: (0, 0.001, 0.010),
        "fronce": lambda q, i: (-np.sign(q[0]) * 0.005 * interieur(q), -0.002 * interieur(q), -0.008 * interieur(q) + 0.002 * (1 - interieur(q))),
        "inquiet": lambda q, i: (-np.sign(q[0]) * 0.0015 * interieur(q), 0, 0.010 * interieur(q) - 0.002 * (1 - interieur(q))),
    })
    # regard : chaque globe tourne autour de son centre
    ye = h.yeux
    Mw = ye.matrix_world
    pos = np.array([Mw @ v.co for v in ye.data.vertices])
    centres = {s_: pos[np.sign(pos[:, 0]) == s_].mean(0) for s_ in (-1, 1)}

    def tour(axe, deg):
        R = np.array(Matrix.Rotation(math.radians(deg), 3, Vector(axe)))
        def f(q, i):
            cc = centres[1 if q[0] >= 0 else -1]
            p = np.asarray(q) - cc
            return tuple(R @ p - p)
        return f

    _cles(ye, {"regard_g": tour((0, 0, 1), -20), "regard_d": tour((0, 0, 1), 20),
               "regard_haut": tour((1, 0, 0), 14), "regard_bas": tour((1, 0, 0), -14)})
    h._visage_pret = True


def expression(h: "Humain", nom, **regard):
    if not getattr(h, "_visage_pret", False):
        preparer_visage(h)
    valeurs = dict(EXPRESSIONS.get(nom, {}))
    valeurs.update(regard)
    for ob in (h.corps, h.sourcils, h.yeux):
        if ob.data.shape_keys:
            for k in ob.data.shape_keys.key_blocks[1:]:
                k.value = valeurs.get(k.name, 0.0)


# ---------------------------------------------------------------- poses
def assis(h: "Humain", siege=(0, 0, 0.45), regard=0.0, buste=0.0, mains="cuisses"):
    """Assied le personnage : siege = point du dessus de l'assise, sous le bassin ; regard = orientation
    en degrés autour de la verticale (0 : vers -y, 180 : vers +y) ; buste > 0 penche vers l'avant."""
    import bpy
    from mathutils import Matrix, Vector
    a = h.arm
    a.rotation_mode = "XYZ"
    a.rotation_euler = (0, 0, 0)
    a.location = (0, 0, 0)
    bpy.context.view_layer.update()
    h.bras_le_long()
    for c in ("l", "r"):
        h.tourner(f"thigh_{c}", (1, 0, 0), -88)
        h.tourner(f"calf_{c}", (1, 0, 0), 86)
        h.tourner(f"foot_{c}", (1, 0, 0), 4)
    h.tourner("spine_01", (1, 0, 0), buste)
    if mains == "cuisses":
        for c, s_ in (("l", 1), ("r", -1)):
            h.tourner(f"upperarm_{c}", (1, 0, 0), -14)
            h.tourner(f"lowerarm_{c}", (1, 0, 0), -38)
            h.tourner(f"hand_{c}", (1, 0, 0), 22)
    bpy.context.view_layer.update()
    # le bassin vient sur l'assise : on descend le personnage d'autant
    bassin = a.matrix_world @ a.pose.bones["pelvis"].head
    cuisse = a.matrix_world @ a.pose.bones["thigh_l"].head
    dz = siege[2] + 0.085 - cuisse.z
    a.location = (siege[0] - bassin.x, siege[1] - bassin.y + 0.04, dz)
    a.rotation_euler = (0, 0, math.radians(regard))
    # la rotation se fait autour de l'origine de l'objet : on recentre sur le siège
    bpy.context.view_layer.update()
    b2 = a.matrix_world @ a.pose.bones["pelvis"].head
    off = Vector((siege[0], siege[1], 0)) - Vector((b2.x, b2.y, 0))
    R = Matrix.Rotation(math.radians(regard), 3, "Z")
    a.location = a.location + off + R @ Vector((0, 0.075, 0))
    bpy.context.view_layer.update()


# ---------------------------------------------------------------- mains et bras
DOIGTS = ("index", "middle", "ring", "pinky")
FORMES_MAIN = {   # flexions (degrés) des 3 phalanges de chaque doigt, puis du pouce
    "ouverte": ({d: (4, 6, 4) for d in DOIGTS}, (0, 5, 5)),
    "detendue": ({"index": (14, 22, 10), "middle": (18, 26, 12), "ring": (22, 30, 14), "pinky": (26, 34, 16)}, (10, 12, 10)),
    "poing": ({d: (85, 95, 60) for d in DOIGTS}, (30, 40, 40)),
    "montre": ({"index": (2, 4, 2), "middle": (85, 95, 60), "ring": (88, 95, 60), "pinky": (90, 95, 60)}, (30, 30, 25)),
    "posee": ({d: (8, 10, 6) for d in DOIGTS}, (5, 8, 5)),
    "serre": ({d: (45, 55, 30) for d in DOIGTS}, (15, 15, 10)),
}


def main(h: "Humain", cote, forme="detendue"):
    """Pose les doigts d'une main (cote : "l" ou "r") ; flexion autour de l'axe X local de chaque phalange."""
    import bpy
    doigts, pouce = FORMES_MAIN[forme]
    for d, angles in doigts.items():
        for k, a_ in enumerate(angles, 1):
            pb = h.arm.pose.bones[f"{d}_0{k}_{cote}"]
            pb.rotation_mode = "XYZ"
            pb.rotation_euler = (math.radians(a_), 0, 0)
    for k, a_ in enumerate(pouce, 1):
        pb = h.arm.pose.bones[f"thumb_0{k}_{cote}"]
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (math.radians(a_), 0, 0)
    bpy.context.view_layer.update()


def atteindre(h: "Humain", cote, cible, coude=None, angle_pole=None):
    """Bras qui va chercher un point du monde (cinématique inverse sur bras et avant-bras) ;
    coude : point vers lequel le coude part (par défaut, en arrière et vers l'extérieur)."""
    import bpy
    from mathutils import Vector
    nom = f"{h.arm.name}-cible-{cote}"
    e = bpy.data.objects.get(nom) or bpy.data.objects.new(nom, None)
    if e.name not in bpy.context.scene.collection.objects:
        bpy.context.scene.collection.objects.link(e)
    e.location = cible
    pb = h.arm.pose.bones[f"lowerarm_{cote}"]
    for c in list(pb.constraints):
        pb.constraints.remove(c)
    ik = pb.constraints.new("IK")
    ik.target = e
    ik.chain_count = 2
    if coude is not None:
        p = bpy.data.objects.get(nom + "-coude") or bpy.data.objects.new(nom + "-coude", None)
        if p.name not in bpy.context.scene.collection.objects:
            bpy.context.scene.collection.objects.link(p)
        p.location = coude
        ik.pole_target = p
        ik.pole_angle = math.radians(angle_pole if angle_pole is not None else (-90 if cote == "r" else 90))
    bpy.context.view_layer.update()


def tete(h: "Humain", penche=0.0, tourne=0.0, incline=0.0):
    """penche > 0 : vers l'avant ; tourne > 0 : vers sa gauche ; incline > 0 : oreille vers l'épaule gauche."""
    h.tourner("neck_01", (1, 0, 0), penche * 0.5)
    h.tourner("Head", (1, 0, 0), penche * 0.5)
    h.tourner("Head", (0, 0, 1), tourne)
    h.tourner("Head", (0, 1, 0), -incline)


def reinitialiser(h: "Humain"):
    """Remet le squelette au repos (sans contraintes) pour enchaîner une autre pose sans recharger le personnage."""
    import bpy
    from mathutils import Quaternion, Vector
    for pb in h.arm.pose.bones:
        for c in list(pb.constraints):
            pb.constraints.remove(c)
        pb.location = Vector((0, 0, 0))
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = Quaternion((1, 0, 0, 0))
        pb.rotation_euler = (0, 0, 0)
        pb.scale = Vector((1, 1, 1))
    h.arm.location = (0, 0, 0)
    h.arm.rotation_mode = "XYZ"
    h.arm.rotation_euler = (0, 0, 0)
    bpy.context.view_layer.update()


def montrer(h: "Humain", visible=True):
    for o in [h.arm] + list(h.arm.children_recursive):
        o.hide_render = not visible
