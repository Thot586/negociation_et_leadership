"""Rendus 3D des vignettes de la fiche « Écouter et vérifier » : deux personnes en buste, face à face.

Camille (bleu ciel) écoute et redit ; Sacha (lavande) raconte. Cas fictif.
Sortie : rendus3d/boucle-1.png, boucle-2.png, boucle-3.png (fond transparent).
Usage : python3 fiches/ecouter_3d.py [echantillons]
"""
import math
import sys
from pathlib import Path

import bpy

ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI))
from humains3d import Humain, atteindre, expression, main, tete   # noqa: E402
from perso3d import camera, scene_vide                            # noqa: E402

ECH = int(sys.argv[1]) if len(sys.argv) > 1 else 48
SORTIE = ICI / "rendus3d"
SORTIE.mkdir(exist_ok=True)


def lumieres(sc, cible):
    from mathutils import Vector
    for nom, pos, e, t in (("cle", (-2.2, -3.2, 3.6), 850, 2.5), ("contre", (2.6, 2.4, 2.6), 380, 2), ("bouche", (2.8, -3.2, 1.2), 160, 3)):
        l = bpy.data.lights.new(nom, "AREA")
        l.energy = e
        l.size = t
        o = bpy.data.objects.new(nom, l)
        sc.collection.objects.link(o)
        o.location = pos
        o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()


def placer(h, x, regard):
    h.arm.rotation_mode = "XYZ"
    h.arm.rotation_euler = (0, 0, math.radians(regard))
    h.arm.location = (x, 0, 0)
    bpy.context.view_layer.update()


def geste_ouvert(h, cote, x_vers):
    """Main ouverte vers l'autre, à hauteur de la taille : on explique."""
    a = h.arm
    poitrine = a.matrix_world @ a.pose.bones["spine_03"].head
    cible = (poitrine.x + x_vers * 0.3, poitrine.y - 0.12, poitrine.z - 0.28)
    coude = (poitrine.x - x_vers * 0.1, poitrine.y + 0.1, poitrine.z - 0.45)
    atteindre(h, cote, cible, coude)
    main(h, cote, "ouverte")


VIGNETTES = {
    # numéro : (expression de Camille, de Sacha, qui fait un geste, hochement de Sacha)
    1: ("attentif", "inquiet", "sacha", 0),
    2: ("attentif", "neutre", "camille", 0),
    3: ("content", "soulage", None, 10),
}

for num, (ec, es, geste, hoche) in VIGNETTES.items():
    sc = scene_vide(900, 560, ECH)
    cam = Humain("camille", "Female", "Hair_Buns", "fonce", "noir")
    cam.habiller("ciel", "pantalon")
    sac = Humain("sacha", "Male", "Hair_SimpleParted", "clair", "chatain")
    sac.habiller("lavande", "jean")
    for h in (cam, sac):
        h.bras_le_long()
        main(h, "l", "detendue")
        main(h, "r", "detendue")
    placer(cam, -0.46, 60)
    placer(sac, 0.46, -60)
    tete(cam, tourne=-18, incline=4)
    tete(sac, tourne=18, penche=hoche)
    if geste == "sacha":
        geste_ouvert(sac, "l", -1)
    elif geste == "camille":
        geste_ouvert(cam, "r", 1)
    expression(cam, ec)
    expression(sac, es)
    lumieres(sc, (0, 0, 1.45))
    camera((0.0, -2.35, 1.52), (0.0, 0, 1.38), focale=50)
    sc.render.filepath = str(SORTIE / f"boucle-{num}.png")
    bpy.ops.render.render(write_still=True)
print("ok")
