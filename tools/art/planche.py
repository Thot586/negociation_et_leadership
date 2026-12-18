"""Planche de référence des illustrations du guide : trait, teintes, personnages,
expressions, mains, postures, scène assise, objets, graphique.

python3 planche.py [dossier]  : écrit planche-clair.svg/png et planche-sombre.svg/png
"""
import sys

from feutre import Toile, PASTEL
from objets import (bulle, carnet_stylo, chaise, graphique_barres, nuage, poignee_de_main,
                    presse_papiers, table, telephone)
from personnage import Bras, Jambe, Personnage, Pose, assis, miroir

W, H = 1600, 2200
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
titre_section(y, "1. Le trait et les teintes", "Contour épais, détails plus fins ; une teinte par rôle, la même dans tout le guide.")
t.trait([(70, y + 70), (200, y + 62), (330, y + 74)], w=3.2, tremble=0.5)
t.texte(340, y + 76, "contour", taille=15, poids=500)
t.trait([(70, y + 100), (200, y + 94), (330, y + 104)], w=2.0, tremble=0.4)
t.texte(340, y + 106, "détail", taille=15, poids=500)
roles = [("ciel", "moi, le lecteur"), ("peche", "l'autre partie"), ("sauge", "accord, ce qui aide"),
         ("menthe", "méthode, étapes"), ("lavande", "équipe, proches"), ("sable", "objets, décor")]
noms = {"peche": "pêche"}
for i, (n, r) in enumerate(roles):
    x = 430 + i * 186
    t.piece([(x, y + 58), (x + 46, y + 58), (x + 46, y + 102), (x, y + 102)], n, w=2.6)
    t.texte(x + 56, y + 76, noms.get(n, n), taille=16, poids=700)
    t.texte(x + 56, y + 96, r, taille=13, poids=500)

# ---------------------------------------------------------------- B. personnages
y = 330
titre_section(y, "2. Les personnages qui reviennent", "Chacun garde sa teinte, sa carrure et sa taille d'une image à l'autre.")
R = 32
sol = y + 60 + R * 0.9 + 5.05 * R + 40
yN = sol - 5.05 * R
t.trait([(70, sol), (1530, sol)], w=2.2, tremble=0.6)
Personnage(t, 220, yN, R, "ciel", debout(bouche="sourire"), tour=0.35).dessiner()
legende(220, sol + 34, "Moi")
Personnage(t, 560, yN - R * 0.35, R, "peche",
           miroir(debout(bouche="neutre", sourcils="calmes", regard=0.3)), tour=-0.3, carrure=1.15, taille=1.07).dessiner()
legende(560, sol + 34, "L'autre partie")
Personnage(t, 900, yN + R * 0.25, R, "sauge",
           debout(bouche="sourire", ventre=0.14, regard=0.5,
                  bras_d=Bras((1.35, 1.45), (1.6, 0.85), "ouverte", angle_main=-80, pouce=-1)),
           tour=0.3, carrure=0.92, taille=0.95).dessiner()
legende(900, sol + 34, "Une collègue")
Rk = R * 0.82
Personnage(t, 1200, sol - 4.0 * Rk, Rk, "lavande",
           Pose(regard=-0.4, bouche="grand_sourire", joues=True, yeux="fermes",
                hanche_g=(-0.6, 1.75), hanche_d=(0.6, 1.75),
                bras_g=Bras((-1.4, 0.75), (-1.75, 0.0), "ouverte", angle_main=-110, pouce=1),
                bras_d=Bras((1.4, 0.75), (1.75, 0.0), "ouverte", angle_main=-70, pouce=-1),
                jambe_g=Jambe((-0.42, 2.75), (-0.5, 3.72), -1), jambe_d=Jambe((0.42, 2.75), (0.5, 3.72), -1),
                devant=("g", "d")), carrure=0.86).dessiner()
legende(1200, sol + 34, "Un enfant")
Personnage(t, 1420, yN, R, "ciel",
           miroir(debout(bouche="sourire", regard=0.2)), tour=-0.25, carrure=1.02, taille=1.02).dessiner()
legende(1420, sol + 34, "Moi, de l'autre côté")

# ---------------------------------------------------------------- C. expressions
y = 700
titre_section(y, "3. Les expressions", "Regard, sourcils et bouche disent l'état ; quelques traits autour de la tête pour la tension.")
exprs = [
    ("Attentif", dict(regard=0.35, inclinaison=8, bouche="sourire", sourcils="calmes")),
    ("Content", dict(bouche="grand_sourire", yeux="fermes", joues=True, sourcils="calmes")),
    ("Inquiet", dict(sourcils="inquiets", bouche="ondulee", sueur=True, regard=-0.2)),
    ("Fâché", dict(sourcils="fronces", bouche="serree", tension=True)),
    ("Surpris", dict(yeux="ronds", sourcils="hauts", bouche="o")),
    ("Triste", dict(sourcils="inquiets", bouche="triste", regard_y=0.7, inclinaison=-8)),
    ("Pensif", dict(yeux="haut", sourcils="un_haut", bouche="neutre", regard=-0.3, regard_y=-0.6)),
    ("Soulagé", dict(yeux="fermes", bouche="sourire", sourcils="hauts", inclinaison=6)),
]
Re = 38
for i, (nom, kw) in enumerate(exprs):
    x = 140 + i * 182
    Personnage(t, x, y + 140, Re, ["ciel", "sauge", "peche", "peche", "lavande", "ciel", "menthe", "sauge"][i],
               Pose(**kw)).dessiner()
t.couches.append(("papier", [(0, y + 140 + 1.25 * Re), (W, y + 140 + 1.25 * Re), (W, y + 288), (0, y + 288)], "#FFFFFF"))
for i, (nom, kw) in enumerate(exprs):
    legende(140 + i * 182, y + 240, nom)

# ---------------------------------------------------------------- D. mains
y = 990
titre_section(y, "4. Les mains", "Une moufle avec un vrai pouce, dans une position qui a un sens.")
Rm = 92
pm = Personnage(t, 0, 0, Rm, "ciel")
mains = [("Ouverte", "ouverte", -80, -1), ("Poing", "poing", -80, 1), ("Montre", "montre", -8, 1),
         ("Posée", "posee", 4, 1)]
for i, (nom, forme, ang, pouce) in enumerate(mains):
    x = 150 + i * 220
    yy = y + 175 if ang < -45 else y + 130
    x0 = x - 5 if ang < -45 else x - 70
    pm.main((x0, yy), __import__("math").radians(ang), forme, pouce)
    legende(x, y + 225, nom)
t.trait([(690, y + 154), (900, y + 153)], w=2.4, tremble=0.4)  # le genou sous la main posée
poignee_de_main(t, 1220, y + 125, 56)
legende(1220, y + 225, "Poignée de main : l'accord")

# ---------------------------------------------------------------- E. postures
y = 1265
titre_section(y, "5. Les postures", "La silhouette seule dit l'état : épaules, dos, mains, tête.")
Rp = 26
solp = y + 70 + 6.1 * Rp
yp = solp - 5.05 * Rp
t.trait([(70, solp), (1530, solp)], w=2.0, tremble=0.6)
postures = [
    ("Écoute", "ciel", 0.4, Pose(regard=0.6, inclinaison=12, bouche="sourire",
                                tete=(0.18, -0.86),
                                bras_g=Bras((-0.95, 1.65), (0.15, 2.08), "poing", angle_main=5, pouce=-1),
                                bras_d=Bras((1.15, 1.6), (0.5, 2.02), "poing", angle_main=175, pouce=1),
                                jambe_g=Jambe((-0.38, 3.45), (-0.45, 4.75), 1), jambe_d=Jambe((0.42, 3.45), (0.5, 4.72), 1),
                                devant=("g",))),
    ("Tendu", "peche", 0.0, Pose(regard=-0.3, sourcils="fronces", bouche="serree", tension=True,
                                 epaule_g=(-0.95, 0.25), epaule_d=(0.95, 0.25),
                                 bras_g=Bras((-1.15, 1.7), (0.55, 1.05), "poing", angle_main=-30, pouce=-1),
                                 bras_d=Bras((1.15, 1.75), (-0.62, 1.35), "poing", angle_main=-150, pouce=1),
                                 jambe_g=Jambe((-0.4, 3.45), (-0.42, 4.75), -1), jambe_d=Jambe((0.4, 3.45), (0.42, 4.75), 1),
                                 devant=("d", "g"))),
    ("Affirmé, calme", "ciel", 0.3, debout(bouche="parle", sourcils="calmes", regard=0.5,
                                          bras_d=Bras((1.45, 1.4), (2.15, 1.25), "ouverte", angle_main=-20, pouce=-1))),
    ("Montre", "sauge", 0.3, debout(regard=0.6, sourcils="hauts", bouche="parle",
                                   bras_d=Bras((1.55, 0.9), (2.4, 0.4), "montre", pouce=-1))),
    ("Pensif", "lavande", 0.0, Pose(regard=-0.2, regard_y=-0.6, yeux="haut", sourcils="un_haut", bouche="neutre", inclinaison=-6,
                                    bras_g=Bras((-1.25, 1.5), (-1.1, 2.4), "ouverte", pouce=1),
                                    bras_d=Bras((1.5, 1.45), (0.62, 0.42), "poing", angle_main=-140, pouce=1),
                                    jambe_g=Jambe((-0.42, 3.45), (-0.5, 4.75), -1), jambe_d=Jambe((0.42, 3.45), (0.4, 4.75), -1),
                                    devant=("d", "g"))),
    ("Abattu", "peche", -0.2, Pose(regard=-0.2, regard_y=0.8, inclinaison=-10, sourcils="inquiets", bouche="triste",
                                   tete=(-0.1, -0.7), epaule_g=(-0.98, 0.6), epaule_d=(0.98, 0.6),
                                   bras_g=Bras((-1.2, 1.75), (-1.05, 2.75), "ouverte", pouce=1),
                                   bras_d=Bras((1.2, 1.75), (1.1, 2.75), "ouverte", pouce=-1),
                                   jambe_g=Jambe((-0.38, 3.45), (-0.42, 4.75), -1), jambe_d=Jambe((0.38, 3.45), (0.42, 4.75), -1),
                                   devant=("g",))),
]
for i, (nom, coul, tour, pose) in enumerate(postures):
    x = 150 + i * 250
    Personnage(t, x, yp, Rp, coul, pose, tour=tour).dessiner()
    legende(x + 10, solp + 30, nom)

# ---------------------------------------------------------------- F. scène assise
y = 1570
titre_section(y, "6. La scène de base : deux personnes face à face", "Chaises de réunion à la même échelle ; elles se regardent ; bulle et nuage de pensée.")
Rs = 30
sols = y + 70 + 6.1 * Rs
yNs = sols - 4.2 * Rs
t.trait([(70, sols), (1000, sols)], w=2.2, tremble=0.6)
chaise(t, 300 + 0.2 * Rs, sols, Rs, 1)
Personnage(t, 300, yNs, Rs, "ciel", assis(0.6, bouche="sourire", sourcils="calmes"), tour=0.55).dessiner()
chaise(t, 720 - 0.2 * Rs, sols, Rs, -1)
Personnage(t, 720, yNs, Rs, "peche", miroir(assis(0.6, bouche="parle", sourcils="inquiets")),
           tour=-0.55, carrure=1.12, taille=1.05).dessiner()
bulle(t, 620, yNs - 55, 48, 26, queue=(0.4, 1))
nuage(t, 395, yNs - 60, 46, 26, vers=(-0.6, 1), couleur="ciel")

# graphique à côté de la scène
graphique_barres(t, 1120, y + 90, 360, 170, [2, 5, 4], ["Avant", "Juste\naprès", "Un mois\nplus tard"],
                 ["gris", "sauge", "sauge"], taille_texte=14)
t.texte(1300, y + 75, "Graphique au feutre (valeurs fictives)", taille=15, poids=600, ancre="middle")

# ---------------------------------------------------------------- G. objets
y = 1890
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
