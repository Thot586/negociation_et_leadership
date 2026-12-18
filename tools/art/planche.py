"""Planche de référence des illustrations du guide : trait, teintes, personnages,
expressions, mains, postures, scène assise, objets, graphique.

python3 planche.py [dossier]  : écrit planche-clair.svg/png et planche-sombre.svg/png
"""
import sys

from feutre import Toile, PASTEL
from objets import (bulle, carnet_stylo, chaise, graphique_barres, nuage, poignee_de_main,
                    presse_papiers, table, telephone)
from personnage import Bras, Jambe, Personnage, Pose, assis, miroir

W, H = 1600, 2220
t = Toile(W, H, seed=21)


def titre_section(y, texte, sous=""):
    t.texte(60, y, texte, taille=26, poids=800)
    if sous:
        t.texte(60, y + 26, sous, taille=16, poids=500)


def legende(x, y, texte, taille=16):
    for k, ligne in enumerate(texte.split("\n")):
        t.texte(x, y + k * (taille + 4), ligne, taille=taille, poids=600, ancre="middle")


def debout(**kw):
    """Debout, détendu, de trois quarts vers la droite."""
    base = dict(regard=0.4,
                hanche_g=(-0.66, 2.16), hanche_d=(0.66, 2.24),
                bras_g=Bras((-1.38, 1.45), (-1.12, 2.35), "ouverte", angle_main=100, pouce=-1),
                bras_d=Bras((1.3, 1.5), (1.22, 2.42), "ouverte", angle_main=84, pouce=1),
                jambe_g=Jambe((-0.34, 3.45), (-0.5, 4.75), 1),
                jambe_d=Jambe((0.52, 3.42), (0.5, 4.72), 1),
                devant=("g",))
    base.update(kw)
    return Pose(**base)


t.texte(60, 64, "Planche de référence des illustrations", taille=38, poids=800)
t.texte(60, 96, "Guide Négociation et leadership. Trait de feutre noir, un aplat pastel décalé, personnages ronds et neutres.", taille=18, poids=500)

# ---------------------------------------------------------------- A. trait et teintes
y = 150
titre_section(y, "1. Le trait et les teintes", "Contour épais, détails plus fins. Une teinte par rôle, la même dans tout le guide.")
t.trait([(70, y + 82), (200, y + 74), (330, y + 86)], w=3.2, tremble=0.5)
t.texte(340, y + 88, "contour", taille=15, poids=500)
t.trait([(70, y + 126), (200, y + 120), (330, y + 130)], w=2.0, tremble=0.4)
t.texte(340, y + 132, "détail", taille=15, poids=500)
roles = [("ciel", "moi"), ("lavande", "l'autre partie"), ("sauge", "une collègue ; l'accord"), ("jaune", "un enfant, les proches"),
         ("peche", "tension, alerte"), ("sable", "objets, décor"), ("gris", "neutre, étapes, point de départ")]
noms = {"peche": "pêche"}
for i, (n, r) in enumerate(roles):
    x = 450 + (i % 4) * 275
    yy = y + 52 + (i // 4) * 58
    t.piece([(x, yy), (x + 44, yy), (x + 44, yy + 42), (x, yy + 42)], n, w=2.6)
    t.texte(x + 56, yy + 17, noms.get(n, n), taille=16, poids=700)
    t.texte(x + 56, yy + 37, r, taille=14, poids=500)

# ---------------------------------------------------------------- B. personnages
y = 360
titre_section(y, "2. Les personnages qui reviennent", "Chacun garde sa teinte, sa carrure et sa taille d'une image à l'autre.")
R = 32
sol = y + 60 + R * 0.9 + 5.05 * R + 40
yN = sol - 5.05 * R
t.trait([(70, sol), (1530, sol)], w=2.2, tremble=0.6)
Personnage(t, 250, yN, R, "ciel", debout(bouche="sourire", regard=0.4), tour=0.5).dessiner()
legende(250, sol + 34, "Moi")
Personnage(t, 620, yN - R * 0.35, R, "lavande",
           miroir(debout(bouche="neutre", sourcils="calmes", regard=0.4)), tour=-0.5, carrure=1.15, taille=1.07).dessiner()
legende(620, sol + 34, "L'autre partie")
Personnage(t, 990, yN + R * 0.25, R, "sauge",
           debout(bouche="sourire", ventre=0.14, regard=0.5,
                  bras_d=Bras((1.4, 1.5), (1.62, 0.8), "ouverte", angle_main=-96, pouce=1)),
           tour=0.5, carrure=0.92, taille=0.95).dessiner()
legende(990, sol + 34, "Une collègue")
Rk = R * 0.82
Personnage(t, 1330, sol - 4.0 * Rk, Rk, "jaune",
           Pose(regard=0.0, bouche="grand_sourire", joues=True, yeux="fermes",
                hanche_g=(-0.6, 1.75), hanche_d=(0.6, 1.75),
                bras_g=Bras((-1.4, 0.75), (-1.75, 0.0), "ouverte", angle_main=-110, pouce=1),
                bras_d=Bras((1.4, 0.75), (1.75, 0.0), "ouverte", angle_main=-70, pouce=-1),
                jambe_g=Jambe((-0.42, 2.75), (-0.48, 3.72), 0), jambe_d=Jambe((0.42, 2.75), (0.48, 3.72), 0),
                devant=("g", "d")), carrure=0.86).dessiner()
legende(1330, sol + 34, "Un enfant")

# ---------------------------------------------------------------- C. expressions
y = 730
titre_section(y, "3. Les expressions", "Le regard, les sourcils et la bouche disent l'état. Le petit nez montre où la personne regarde.")
exprs = [
    ("Attentif", dict(regard=0.7, inclinaison=10, bouche="sourire", sourcils="hauts")),
    ("Content", dict(bouche="grand_sourire", yeux="fermes", joues=True, sourcils="calmes")),
    ("Inquiet", dict(yeux="ronds", sourcils="inquiets", bouche="ondulee", sueur=True, regard=-0.2)),
    ("Fâché", dict(sourcils="fronces", bouche="serree", tension=True)),
    ("Surpris", dict(yeux="ronds", sourcils="hauts", bouche="o")),
    ("Triste", dict(sourcils="inquiets", bouche="triste", regard_y=0.7, inclinaison=-8)),
    ("Pensif", dict(yeux="haut", sourcils="un_haut", bouche="moue", regard=-0.6, regard_y=-0.6)),
    ("Soulagé", dict(yeux="fermes", bouche="sourire", sourcils="inquiets", souffle=True, regard=0.0, inclinaison=-8,
                     epaule_g=(-1.05, 0.55), epaule_d=(1.05, 0.55))),
]
Re = 38
for i, (nom, kw) in enumerate(exprs):
    if nom == "Pensif":   # le poing sous le menton
        kw = dict(kw, bras_d=Bras((0.95, 1.6), (0.3, 0.52), "poing", angle_main=-96, pouce=1), devant=("d",))
    Personnage(t, 140 + i * 182, y + 140, Re, "ciel", Pose(**kw)).dessiner()
t.couches.append(("papier", [(0, y + 140 + 1.25 * Re), (W, y + 140 + 1.25 * Re), (W, y + 288), (0, y + 288)], "#FFFFFF"))
for i, (nom, kw) in enumerate(exprs):
    legende(140 + i * 182, y + 240, nom)

# ---------------------------------------------------------------- D. mains
y = 1020
titre_section(y, "4. Les mains", "Une moufle avec un vrai pouce, dans une position qui a un sens.")
import math
Rm = 92
pm = Personnage(t, 0, 0, Rm, "ciel")
pm.main((140, y + 175), math.radians(-80), "ouverte", -1)
legende(150, y + 228, "Ouverte")
pm.main((345, y + 178), math.radians(-70), "poing", -1)
legende(360, y + 228, "Poing")
pm.main((500, y + 140), math.radians(-6), "montre", 1)
legende(570, y + 228, "Montre")
# main posée à plat sur une table vue d'au-dessus
t.piece([(690, y + 120), (900, y + 120), (930, y + 200), (660, y + 200)], "sable", w=2.2, lisse=False)
pm2 = Personnage(t, 0, 0, Rm * 1.05, "ciel")
t.membre([(680, y + 222), (708, y + 190), (738, y + 160)], Rm * 0.34, Rm * 0.29, "ciel", w=pm2.w * 0.9, ouvert=False)
pm2.main((735, y + 162), math.radians(-14), "ouverte", 1, ecrase=0.62)
t.couches.append(("papier", [(640, y + 201), (960, y + 201), (960, y + 260), (640, y + 260)], "#FFFFFF"))
legende(795, y + 228, "Posée à plat")
# poignée de main : deux personnes en buste
Rb = 30
cx, yb = 1230, y + 95
gauche = Pose(regard=0.6, bouche="sourire", hanche_g=(-0.6, 2.2), hanche_d=(0.6, 2.2),
              bras_g=Bras((0.6, 1.7), (1.8, 1.2), "aucune"),
              bras_d=Bras((1.15, 1.6), (1.3, 2.4), "aucune"), devant=("g",))
Personnage(t, cx - 2.05 * Rb, yb, Rb, "ciel", gauche, tour=0.3).dessiner()
droite = miroir(Pose(regard=0.6, bouche="sourire", hanche_g=(-0.6, 2.2), hanche_d=(0.6, 2.2),
                     bras_g=Bras((0.6, 1.7), (1.8, 1.2), "aucune"),
                     bras_d=Bras((1.15, 1.6), (1.3, 2.4), "aucune"), devant=("g",)))
Personnage(t, cx + 2.05 * Rb, yb, Rb, "lavande", droite, tour=-0.3, carrure=1.12).dessiner()
poignee_de_main(t, cx, yb + 1.2 * Rb, Rb * 1.15, gauche="ciel", droite="lavande", bras=False)
t.couches.append(("papier", [(cx - 200, yb + 2.15 * Rb), (cx + 200, yb + 2.15 * Rb), (cx + 200, y + 212), (cx - 200, y + 212)], "#FFFFFF"))
legende(cx, y + 228, "Poignée de main : l'accord")

# ---------------------------------------------------------------- E. postures
y = 1290
titre_section(y, "5. Les postures", "La silhouette seule dit l'état : épaules, dos, mains, tête.")
Rp = 26
solp = y + 70 + 6.1 * Rp
yp = solp - 5.05 * Rp
t.trait([(70, solp), (1530, solp)], w=2.0, tremble=0.6)
postures = [
    ("Écoute", "ciel", 0.5, Pose(regard=0.7, inclinaison=12, bouche="sourire", sourcils="hauts",
                                tete=(0.22, -0.84),
                                bras_g=Bras((-0.95, 1.65), (0.15, 2.08), "poing", angle_main=5, pouce=-1),
                                bras_d=Bras((1.15, 1.6), (0.5, 2.02), "poing", angle_main=175, pouce=1),
                                jambe_g=Jambe((-0.34, 3.45), (-0.5, 4.75), 1), jambe_d=Jambe((0.52, 3.42), (0.5, 4.72), 1),
                                devant=("g",))),
    ("Tendu", "lavande", 0.0, Pose(regard=-0.3, sourcils="fronces", bouche="serree", tension=True,
                                   epaule_g=(-0.95, 0.25), epaule_d=(0.95, 0.25),
                                   bras_g=Bras((-1.15, 1.7), (0.55, 1.05), "poing", angle_main=-30, pouce=-1),
                                   bras_d=Bras((1.15, 1.75), (-0.62, 1.35), "poing", angle_main=-150, pouce=1),
                                   jambe_g=Jambe((-0.42, 3.45), (-0.5, 4.75), 0), jambe_d=Jambe((0.42, 3.45), (0.5, 4.75), 0),
                                   devant=("d", "g"))),
    ("Affirmé, calme", "ciel", 0.5, debout(bouche="parle", sourcils="calmes", regard=0.6, inclinaison=-4,
                                          jambe_g=Jambe((-0.5, 3.45), (-0.7, 4.75), 1), jambe_d=Jambe((0.6, 3.42), (0.78, 4.72), 1),
                                          bras_g=Bras((-0.75, 1.85), (-0.05, 1.3), "posee", angle_main=-25, pouce=-1))),
    ("Montre", "sauge", 0.5, debout(regard=0.6, sourcils="hauts", bouche="parle",
                                   bras_d=Bras((1.55, 0.9), (2.4, 0.45), "montre", pouce=-1))),
    ("Pensif", "ciel", 0.0, Pose(regard=-0.5, regard_y=-0.6, yeux="haut", sourcils="un_haut", bouche="moue", inclinaison=-6,
                                 bras_g=Bras((-1.3, 1.5), (-1.12, 2.4), "ouverte", angle_main=95, pouce=-1),
                                 bras_d=Bras((1.15, 1.7), (0.32, 0.5), "poing", angle_main=-98, pouce=1),
                                 jambe_g=Jambe((-0.42, 3.45), (-0.5, 4.75), 0), jambe_d=Jambe((0.42, 3.45), (0.5, 4.75), 0),
                                 devant=("d", "g"))),
    ("Abattu", "ciel", 0.5, Pose(regard=0.2, regard_y=0.9, inclinaison=16, sourcils="inquiets", bouche="triste",
                                 tete=(0.5, -0.58), epaule_g=(-0.86, 0.66), epaule_d=(1.0, 0.7),
                                 bras_g=Bras((-0.7, 1.75), (-0.3, 2.6), "ouverte", angle_main=80, pouce=-1),
                                 bras_d=Bras((1.1, 1.8), (1.25, 2.62), "ouverte", angle_main=85, pouce=1),
                                 jambe_g=Jambe((-0.34, 3.45), (-0.45, 4.75), 1), jambe_d=Jambe((0.45, 3.45), (0.45, 4.75), 1),
                                 devant=("g",))),
]
for i, (nom, coul, tour, pose) in enumerate(postures):
    x = 150 + i * 250
    Personnage(t, x, yp, Rp, coul, pose, tour=tour).dessiner()
    legende(x + 10, solp + 30, nom)
bulle(t, 690, yp - 40, 30, 17, queue=(-0.6, 1))
# bulle de quelqu'un hors champ, qui arrive vers celui qui écoute
bulle(t, 262, yp - 18, 34, 18, queue=(-1, 0.55), couleur="lavande")

# ---------------------------------------------------------------- F. scène assise
y = 1590
titre_section(y, "6. La scène de base : deux personnes face à face", "Chaises de réunion à la même échelle. Elles se regardent. Bulle pour ce qui est dit, nuage pour ce qui est pensé.")
Rs = 30
sols = y + 70 + 6.1 * Rs
yNs = sols - 4.2 * Rs
t.trait([(70, sols), (1000, sols)], w=2.2, tremble=0.6)
xa, xb = 400, 640
chaise(t, xa - 0.1 * Rs, sols, Rs, 1)
Personnage(t, xa, yNs, Rs, "ciel", assis(1.0, bouche="sourire", sourcils="hauts", yeux="points"), tour=0.55).dessiner()
chaise(t, xb + 0.1 * Rs, sols, Rs, -1)
Personnage(t, xb, yNs, Rs, "lavande", miroir(assis(1.0, bouche="parle", sourcils="inquiets", yeux="points")),
           tour=-0.55, carrure=1.12, taille=1.05).dessiner()
bulle(t, xb + 75, yNs - 62, 46, 25, queue=(-0.55, 1))
nuage(t, xa - 85, yNs - 60, 44, 25, vers=(0.8, 1), couleur="ciel")

graphique_barres(t, 1120, y + 100, 360, 170, [2, 5, 4], ["Avant", "Juste\naprès", "Un mois\nplus tard"],
                 ["gris", "sauge", "sauge"], taille_texte=14)
t.texte(1300, y + 82, "Graphique au feutre (valeurs fictives)", taille=15, poids=600, ancre="middle")

# ---------------------------------------------------------------- G. objets
y = 1910
titre_section(y, "7. Les objets", "Dessinés d'après leur fiche : pièces et mesures vraies.")
yo = y + 150
chaise(t, 150, yo + 70, 30, 1)
legende(150, yo + 110, "Chaise")
table(t, 270, 470, yo + 70, 30)
legende(370, yo + 110, "Table")
presse_papiers(t, 610, yo, 125)
legende(610, yo + 110, "Presse-papiers")
carnet_stylo(t, 800, yo, 110)
legende(810, yo + 110, "Carnet et stylo")
telephone(t, 990, yo, 120)
legende(990, yo + 110, "Téléphone")
bulle(t, 1170, yo - 10, 62, 34, queue=(-0.5, 1))
legende(1170, yo + 110, "Bulle")
nuage(t, 1390, yo - 15, 62, 34, vers=(-0.8, 1))
legende(1390, yo + 110, "Nuage de pensée")

dossier = sys.argv[1] if len(sys.argv) > 1 else "."
for theme in ("clair", "sombre"):
    t.save(f"{dossier}/planche-{theme}", 1600, theme=theme,
           titre="Planche de référence des illustrations",
           desc="Trait, teintes, personnages, expressions, mains, postures, scène assise, objets et graphique au feutre.")
print("ok")
