"""Planche de référence des personnages en 3D : expressions, postures, mains, scène de base.

Usage : python3 planche3d.py [dossier_des_rendus] [image_finale] [echantillons]
"""
import math
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from humains3d import Humain, assis, atteindre, expression, main, orienter_main, reinitialiser, tete   # noqa: E402
from objets3d import chaise, planche_pince, table, telephone              # noqa: E402
from perso3d import camera, scene_vide                                     # noqa: E402

DOS = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/planche3d")
SORTIE = sys.argv[2] if len(sys.argv) > 2 else "/tmp/planche3d/planche-3d.png"
ECH = int(sys.argv[3]) if len(sys.argv) > 3 else 24
DOS.mkdir(parents=True, exist_ok=True)

PERSOS = {
    "camille": dict(sexe="Female", cheveux="Hair_Buns", peau="fonce", couleur_cheveux="noir", haut="ciel", bas="pantalon"),
    "sacha": dict(sexe="Male", cheveux="Hair_SimpleParted", peau="clair", couleur_cheveux="chatain", haut="lavande", bas="jean"),
    "alex": dict(sexe="Male", cheveux="Hair_Buzzed", peau="tres_fonce", couleur_cheveux="noir", haut="sauge", bas="pantalon"),
    "lea": dict(sexe="Female", cheveux="Hair_Long", peau="mat", couleur_cheveux="chatain", haut="jaune", bas="jean"),
}


def lumieres(sc, cible=(0, 0, 1.0), cle=(-1.6, -2.2, 5.0)):
    from mathutils import Vector
    for nom, pos, e, t in (("cle", cle, 900, 1.6), ("contre", (3, 3, 2.5), 300, 2), ("bouche", (3, -3.5, 1), 150, 3)):
        l = bpy.data.lights.new(nom, "AREA")
        l.energy = e
        l.size = t
        o = bpy.data.objects.new(nom, l)
        sc.collection.objects.link(o)
        o.location = pos
        o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        if nom != "cle":
            # seules les ombres de la lumière principale tombent au sol : les autres feraient un voile sombre
            for cible_, attr in ((l, "use_shadow"), (getattr(l, "cycles", None), "cast_shadow")):
                if cible_ is not None and hasattr(cible_, attr):
                    setattr(cible_, attr, False)


def personne(qui, nom=None):
    p = PERSOS[qui]
    h = Humain(nom or qui, p["sexe"], p["cheveux"], p["peau"], p["couleur_cheveux"])
    h.habiller(p["haut"], p["bas"])
    return h


def sol():
    bpy.ops.mesh.primitive_plane_add(size=30)
    bpy.context.active_object.is_shadow_catcher = True


def rendre(sc, nom):
    sc.render.filepath = str(DOS / f"{nom}.png")
    bpy.ops.render.render(write_still=True)


def z_yeux(h):
    import numpy as np
    return float(np.array([h.yeux.matrix_world @ v.co for v in h.yeux.data.vertices])[:, 2].mean())


# 1. expressions : chaque personne est chargée une fois, puis on change seulement son visage
# la frange de Camille cache ses sourcils : ses expressions passent par la bouche et le regard,
# celles qui passent surtout par les sourcils vont à Sacha
EXPR = [("attentif", "camille"), ("inquiet", "sacha"), ("content", "camille"), ("fache", "sacha"),
        ("triste", "camille"), ("surpris", "sacha"), ("soulage", "camille"), ("pensif", "sacha")]
for qui in ("camille", "sacha"):
    sc = scene_vide(340, 380, ECH)
    h = personne(qui)
    h.bras_le_long()
    zc = z_yeux(h) - 0.03
    lumieres(sc, (0, 0, zc))
    camera((0.12, -0.72, zc + 0.02), (0.0, 0, zc), focale=55)
    for ex, q in EXPR:
        if q == qui:
            expression(h, ex)
            rendre(sc, f"expr-{ex}")


# 2. postures, en pied
def posture(nom, h):
    h.bras_le_long()
    if nom == "ecoute":
        # mains jointes bien devant le ventre : les avant-bras passent devant le pull, pas dedans
        atteindre(h, "r", (0.03, -0.25, 1.02), coude=(-0.3, -0.05, 0.95))
        atteindre(h, "l", (-0.03, -0.25, 1.02), coude=(0.3, -0.05, 0.95))
        main(h, "r", "serre"); main(h, "l", "serre")
        tete(h, penche=6, incline=6)
        expression(h, "attentif")
    elif nom == "tendu":
        # tension : épaules remontées, bras raides le long du corps, poings serrés, tête un peu rentrée
        # (pas de bras croisés : on leur prête à tort un sens fixe)
        h.tourner("clavicle_l", (0, 1, 0), -9)
        h.tourner("clavicle_r", (0, 1, 0), 9)
        h.tourner("upperarm_l", (0, 1, 0), 5)
        h.tourner("upperarm_r", (0, 1, 0), -5)
        main(h, "r", "poing"); main(h, "l", "poing")
        tete(h, penche=-3)
        expression(h, "inquiet")
    elif nom == "affirme":
        # droite, épaules ouvertes, une main ouverte paume vers le haut devant elle : elle propose
        h.tourner("clavicle_l", (1, 0, 0), -4)
        h.tourner("clavicle_r", (1, 0, 0), -4)
        atteindre(h, "r", (-0.16, -0.30, 1.06), coude=(-0.32, 0.05, 0.95))
        orienter_main(h, "r", (0.25, -1, 0.05), (0, 0, 1))
        main(h, "r", "ouverte"); main(h, "l", "detendue")
        expression(h, "attentif")
    elif nom == "montre":
        atteindre(h, "r", (-0.45, -0.52, 1.33), coude=(-0.4, 0.2, 1.1))
        main(h, "r", "montre"); main(h, "l", "detendue")
        expression(h, "attentif")
    elif nom == "pensif":
        atteindre(h, "r", (-0.02, -0.16, 1.47), coude=(-0.25, -0.05, 1.0))
        atteindre(h, "l", (0.0, -0.24, 1.12), coude=(0.3, 0.0, 1.0))
        main(h, "r", "poing"); main(h, "l", "detendue")
        tete(h, penche=4, incline=-5)
        expression(h, "pensif")
    elif nom == "abattu":
        for c, s_ in (("l", 1), ("r", -1)):
            h.tourner(f"clavicle_{c}", (1, 0, 0), 10)
        h.tourner("spine_02", (1, 0, 0), 8)
        tete(h, penche=22)
        main(h, "r", "detendue"); main(h, "l", "detendue")
        expression(h, "triste")


POST = [("ecoute", "camille"), ("tendu", "sacha"), ("affirme", "lea"), ("montre", "alex"), ("pensif", "camille"), ("abattu", "sacha")]
for qui in ("camille", "sacha", "lea", "alex"):
    sc = scene_vide(340, 560, ECH)
    h = personne(qui)
    sol()
    # lumière haute : l'ombre reste près des pieds et ne sort pas du cadre
    lumieres(sc, (0, 0, 1.0), cle=(-0.9, -1.3, 6.5))
    camera((0.9, -3.1, 1.15), (0, 0, 0.9), focale=45)
    for nom, q in POST:
        if q == qui:
            reinitialiser(h)
            posture(nom, h)
            rendre(sc, f"post-{nom}")

# 3. mains en gros plan : la caméra vise la main elle-même
sc = scene_vide(340, 340, ECH)
h = personne("camille")
for forme in ("ouverte", "poing", "montre", "detendue"):
    reinitialiser(h)
    h.bras_le_long()
    atteindre(h, "r", (-0.18, -0.4, 1.18), coude=(-0.35, 0.05, 1.0))
    main(h, "r", forme)
    bpy.context.view_layer.update()
    p = h.arm.matrix_world @ h.arm.pose.bones["hand_r"].head
    m = h.arm.matrix_world @ h.arm.pose.bones["middle_02_r"].head
    c = (p + m) / 2
    for o in [o for o in bpy.data.objects if o.type in ("CAMERA", "LIGHT")]:
        bpy.data.objects.remove(o)
    lumieres(sc, tuple(c))
    if forme == "poing":
        # un poing se lit de face, par les phalanges repliées ; vu de dessus, on ne voit que le dos de la main
        camera((c.x + 0.06, c.y - 0.36, c.z - 0.02), tuple(c), focale=55)
    else:
        camera((c.x - 0.28, c.y - 0.3, c.z + 0.12), tuple(c), focale=55)
    rendre(sc, f"main-{forme}")

sc = scene_vide(520, 340, ECH)
a = personne("camille")
b = personne("sacha")
b.arm.rotation_mode = "XYZ"
b.arm.rotation_euler = (0, 0, math.pi)
b.arm.location = (0, -0.56, 0)
a.bras_le_long(); b.bras_le_long()
# les deux paumes se rencontrent au milieu, pouces en haut ; les doigts entourent la main de l'autre
m = (0.0, -0.28, 1.08)
atteindre(a, "r", (m[0] - 0.032, m[1] + 0.07, m[2]), coude=(-0.35, 0.05, 0.8))
atteindre(b, "r", (m[0] + 0.032, m[1] - 0.07, m[2]), coude=(0.35, -0.61, 0.8))
orienter_main(a, "r", (0, -1, -0.1), (1, 0, 0))
orienter_main(b, "r", (0, 1, -0.1), (-1, 0, 0))
main(a, "r", "poignee"); main(b, "r", "poignee")
expression(a, "content"); expression(b, "content")
lumieres(sc, m)
camera((0.75, -0.30, 1.16), (0.0, -0.28, 1.06), focale=50)
rendre(sc, "main-poignee")

# 4. scène de base : face à face, et les objets
sc = scene_vide(760, 480, ECH)
a = personne("camille")
b = personne("sacha")
chaise((0, -0.7, 0), 180)
chaise((0, 0.7, 0), 0)
assis(a, (0, -0.72, 0.45), regard=180, buste=10)
assis(b, (0, 0.72, 0.45), regard=0, buste=4)
expression(a, "attentif"); expression(b, "inquiet")
sol()
lumieres(sc, (0, 0, 0.9), cle=(-0.9, -1.3, 6.5))
camera((3.4, -1.0, 1.35), (0, 0.0, 0.64), focale=40)
rendre(sc, "scene-face-a-face")

sc = scene_vide(760, 480, ECH)
table((0, 0.1, 0))
chaise((-0.35, -0.55, 0), 180)
chaise((0.35, 0.8, 0), 0)
planche_pince((0.1, 0.05, 0.745), (0, 0, math.radians(15)))
telephone((-0.3, 0.2, 0.745), (0, 0, math.radians(-20)))
sol()
lumieres(sc, (0, 0, 0.5), cle=(-0.9, -1.3, 6.5))
camera((2.6, -2.8, 1.7), (0, 0, 0.5), focale=40)
rendre(sc, "objets")
print("rendus faits")
