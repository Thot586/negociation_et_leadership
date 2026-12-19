"""Illustrations de la fiche 3 « Écouter et vérifier ».

python3 fiches/ecouter.py  : écrit dans src/art/ les SVG du site (classes à jetons, version large et version haute)
et dans /tmp/art/fiche3/ des aperçus PNG en clair et en sombre.
"""
import math
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from feutre import Toile  # noqa: E402
from mains import cadre  # noqa: E402
from objets import bulle  # noqa: E402
from personnage import Personnage, Pose  # noqa: E402
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "videos"))
import bd  # noqa: E402
from a_table import pose_table, scene_table  # noqa: E402
from socle import bulle as socle_bulle  # noqa: E402

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SORTIE_SITE = os.path.join(RACINE, "src", "art")
APERCU = "/tmp/art/fiche3"
os.makedirs(SORTIE_SITE, exist_ok=True)
os.makedirs(APERCU, exist_ok=True)

POLICE = "Atkinson Hyperlegible Next Variable, Atkinson Hyperlegible Next, Arial, sans-serif"


def texte(t, x, y, s, taille, poids=600, ancre="start"):
    t.texte(x, y, s, taille=taille, poids=poids, ancre=ancre, police=POLICE)


def lignes(t, x, y, liste, taille, poids=600, ancre="middle", inter=1.22):
    for k, s in enumerate(liste):
        texte(t, x, y + k * taille * inter, s, taille, poids, ancre)


def bande(t, x0, y0, x1, y1, couleur="sauge"):
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], couleur, w=2.2, lisse=False)


def exporter(t, nom, titre, desc):
    svg = t.svg(titre, desc, classes=True)
    svg = svg.replace('<svg ', '<svg class="illu" ', 1)
    # taille fixée par le conteneur : on retire largeur et hauteur fixes
    svg = svg.replace(f'width="{t.w:.0f}" height="{t.h:.0f}" ', "", 1)
    with open(os.path.join(SORTIE_SITE, nom + ".svg"), "w") as f:
        f.write(svg)
    for theme in ("clair", "sombre"):
        chemin = os.path.join(APERCU, f"{nom}-{theme}")
        with open(chemin + ".svg", "w") as f:
            f.write(t.svg(titre, desc, theme=theme))
        subprocess.run(["rsvg-convert", "-w", str(int(t.w)), chemin + ".svg", "-o", chemin + ".png"], check=True)


# ------------------------------------------------------------------ 1. la boucle d'écoute

VIGNETTES = [
    ("1", "L'autre raconte",
     dict(gauche=dict(regard=0.8, bouche="sourire", sourcils="hauts", inclinaison=6),
          droite=dict(regard=0.8, bouche="parle", sourcils="inquiets")),
     "droite", ["Les plannings", "changent tout", "le temps."]),
    ("2", "Je redis avec mes mots",
     dict(gauche=dict(regard=0.8, bouche="parle", sourcils="hauts", inclinaison=4),
          droite=dict(regard=0.8, bouche="neutre", sourcils="hauts", inclinaison=-6)),
     "gauche", ["Si je comprends bien,", "les changements", "de dernière minute", "vous épuisent ?"]),
    ("3", "L'autre confirme ou corrige",
     dict(gauche=dict(regard=0.8, bouche="sourire", sourcils="calmes", inclinaison=6),
          droite=dict(regard=0.8, bouche="parle", sourcils="calmes", inclinaison=-4)),
     "droite", ["Oui. Surtout", "le dimanche."]),
]


def vignette(t, x0, y0, x1, y1, num, titre, visages, qui, mots, taille, R):
    """Deux personnes assises face à face à une table ronde, en corps entiers ;
    la bulle de celle qui parle est posée juste au-dessus de sa tête, la pointe vers elle."""
    larg = x1 - x0
    place = larg - 2 * 18 - 2 * 16
    lg = bd.couper(mots, taille, place)
    hb = 18 + taille * 1.22 * len(lg) + 12
    haut_titre = 12 + taille * 1.7 + 14
    R = min(R, (y1 - y0 - haut_titre - hb - 34 - 30) / 6.1, larg / 9.5)
    sol = y1 - 14
    t.trait([(x0 + 14, sol), (x1 - 14, sol)], w=1.5, lisse=False, tremble=0.3)

    def pose(v, parle):
        geste = "parle" if parle else "posees"
        visage = {k: val for k, val in v.items() if k in ("sourcils", "bouche", "yeux", "joues")}
        return pose_table(geste, regard=abs(v.get("regard", 0.8)), **visage)

    tetes = scene_table(t, (x0 + x1) / 2, sol, R,
                        dict(couleur="ciel", pose=pose(visages["gauche"], qui == "gauche")),
                        dict(couleur="lavande", pose=pose(visages["droite"], qui == "droite"), carrure=1.1), w=2.0)
    hx, hy = tetes[qui]
    bb = hy - 30
    ba = bb - hb
    nat = max(bd.largeur(x, taille) for x in lg) + 34
    lb = min(max(nat, 120), larg - 36)
    xa = min(max(hx - lb / 2, x0 + 18), x1 - 18 - lb)
    socle_bulle(t, xa, ba, xa + lb, bb, "lavande" if qui == "droite" else "ciel", qui, r=16, w=2.1, px=hx)
    for k, ligne in enumerate(lg):
        texte(t, xa + 17, ba + 18 + taille * 0.9 + k * taille * 1.22, ligne, taille, 600)
    # numéro et titre de la vignette
    t.piece([(x0 + 14, y0 + 12), (x0 + 14 + taille * 1.7, y0 + 12), (x0 + 14 + taille * 1.7, y0 + 12 + taille * 1.7),
             (x0 + 14, y0 + 12 + taille * 1.7)], "gris", w=2.0)
    texte(t, x0 + 14 + taille * 0.85, y0 + 12 + taille * 1.25, num, taille, 800, "middle")
    texte(t, x0 + 24 + taille * 1.9, y0 + 12 + taille * 1.25, titre, taille, 700)


def fleche(t, x0, y, x1):
    t.trait([(x0, y), ((x0 + x1) / 2, y - 3), (x1, y)], w=2.4)
    t.trait([(x1 - 9, y - 8), (x1, y), (x1 - 9, y + 8)], w=2.4, lisse=False)


def boucle_large():
    W, H = 1200, 680
    t = Toile(W, H, seed=31)
    texte(t, 30, 48, "Écouter, redire avec ses mots, vérifier", 32, 800)
    y0, y1 = 78, 548
    boites = [(30, y0, 386, y1), (422, y0, 778, y1), (814, y0, 1170, y1)]
    for (x0, a, x1, b), (num, titre, vis, qui, mots) in zip(boites, VIGNETTES):
        vignette(t, x0, a, x1, b, num, titre, vis, qui, mots, 19, 36)
    for b in boites:
        cadre(t, *b, w=1.6)
    fleche(t, 390, 330, 418)
    fleche(t, 782, 330, 810)
    bande(t, 30, 570, 1170, 652)
    texte(t, 50, 604, "Redire avec ses mots, puis demander si c'est juste.", 21, 700)
    texte(t, 50, 634, "L'autre se sent compris. Ce qu'on a mal compris se corrige tout de suite.", 19, 500)
    texte(t, 1150, 634, "Cas fictif", 17, 500, "end")
    return t


def boucle_haute():
    W, H = 600, 1890
    t = Toile(W, H, seed=32)
    lignes(t, 24, 50, ["Écouter, redire", "avec ses mots, vérifier"], 34, 800, "start")
    y = 130
    hv = 480
    for k, (num, titre, vis, qui, mots) in enumerate(VIGNETTES):
        b = (24, y, 576, y + hv)
        vignette(t, *b, num, titre, vis, qui, mots, 23, 44)
        cadre(t, *b, w=1.8)
        if k < 2:
            t.trait([(300, y + hv + 6), (302, y + hv + 22), (300, y + hv + 36)], w=2.6)
            t.trait([(291, y + hv + 27), (300, y + hv + 37), (309, y + hv + 27)], w=2.6, lisse=False)
        y += hv + 44
    bande(t, 24, y - 4, 576, y + 168)
    lignes(t, 44, y + 36, ["Redire avec ses mots,", "puis demander si c'est juste."], 25, 700, "start")
    lignes(t, 44, y + 106, ["L'autre se sent compris.", "Une erreur se corrige tout de suite."], 22, 500, "start")
    texte(t, 556, y + 160, "Cas fictif", 17, 500, "end")
    return t


DESC_BOUCLE = ("Trois vignettes. 1 : l'autre dit que les plannings changent tout le temps. "
               "2 : je redis avec mes mots : si je comprends bien, les changements de dernière minute vous épuisent ? "
               "3 : l'autre confirme et précise : oui, surtout le dimanche. "
               "Redire avec ses mots puis vérifier : l'autre se sent compris et une erreur se corrige tout de suite. Cas fictif.")

# ------------------------------------------------------------------ 2. questions et appréciation


def barres_huang(t, x0, y0, larg, haut, taille):
    """Huang et coll. 2017, étude 1 : appréciation de 1 à 7, axe complet pour ne pas exagérer l'écart."""
    valeurs = [(5.31, "4 questions", "ou moins", "gris"), (5.79, "9 questions", "ou plus", "sauge")]
    base = y0 + haut

    def Y(v):
        return base - (v - 1) / 6 * haut

    for v in range(1, 8):
        yy = Y(v)
        t.trait([(x0, yy), (x0 + larg, yy)], w=0.9 if v > 1 else 2.2, tremble=0.3)
        texte(t, x0 - 12, yy + taille * 0.35, str(v), taille, 500, "end")
    pas = larg / 2
    for i, (v, l1, l2, coul) in enumerate(valeurs):
        cx = x0 + pas * (i + 0.5)
        lb = pas * 0.46
        t.piece([(cx - lb / 2, base), (cx - lb / 2, Y(v)), (cx + lb / 2, Y(v)), (cx + lb / 2, base)], coul, w=2.4, lisse=False)
        texte(t, cx, Y(v) - taille * 0.6, f"{v:.2f}".replace(".", ","), taille * 1.25, 800, "middle")
        lignes(t, cx, base + taille * 1.5, [l1, l2], taille, 600)
    return Y


def questions_large():
    W, H = 1000, 640
    t = Toile(W, H, seed=33)
    texte(t, 30, 50, "Celui qui pose plus de questions est mieux aimé", 30, 800)
    texte(t, 30, 84, "Conversations écrites entre inconnus, 398 personnes. Note d'appréciation de 1 à 7.", 19, 500)
    barres_huang(t, 110, 120, 460, 330, 18)
    # explication à droite
    x = 630
    lignes(t, x, 170, ["L'écart est réel,", "mais modeste."], 22, 700, "start")
    lignes(t, x, 250, ["Il passe par une chose :", "l'autre se sent écouté."], 20, 500, "start")
    lignes(t, x, 330, ["Les gens ne s'attendent pas", "à cet effet."], 20, 500, "start")
    bande(t, 30, 548, 970, 620)
    texte(t, 50, 580, "Poser des questions sur ce que l'autre vient de dire montre qu'on écoute.", 20, 700)
    texte(t, 50, 606, "Huang et coll., 2017, étude 1. Preuve B : quelques études, en ligne, entre inconnus.", 16, 500)
    return t


def questions_haute():
    W, H = 600, 1060
    t = Toile(W, H, seed=34)
    lignes(t, 24, 50, ["Celui qui pose plus", "de questions est mieux aimé"], 32, 800, "start")
    lignes(t, 24, 140, ["Conversations écrites entre inconnus,", "398 personnes. Note de 1 à 7."], 21, 500, "start")
    barres_huang(t, 80, 220, 470, 380, 22)
    lignes(t, 24, 710, ["L'écart est réel, mais modeste.", "Il passe par une chose :", "l'autre se sent écouté."], 23, 600, "start")
    bande(t, 24, 830, 576, 1030)
    lignes(t, 44, 870, ["Poser des questions sur ce", "que l'autre vient de dire", "montre qu'on écoute."], 24, 700, "start")
    lignes(t, 44, 975, ["Huang et coll., 2017, étude 1.", "Preuve B."], 18, 500, "start")
    return t


DESC_QUESTIONS = ("Graphique. Conversations écrites entre inconnus, 398 personnes. Note d'appréciation sur 7 : "
                  "5,31 pour celui qui pose 4 questions ou moins, 5,79 pour celui qui en pose 9 ou plus. "
                  "L'écart est réel mais modeste ; il passe par le sentiment d'être écouté. Huang et coll., 2017.")

# ------------------------------------------------------------------ 3. teach-back, 19 études sur 20


def document(t, cx, cy, h, couleur, coche):
    """Petite étude : feuille au coin plié, deux lignes, une coche ou un trait."""
    l = h * 0.76
    x0, y0 = cx - l / 2, cy - h / 2
    c = h * 0.22
    t.piece([(x0, y0), (x0 + l - c, y0), (x0 + l, y0 + c), (x0 + l, y0 + h), (x0, y0 + h)], couleur, w=1.8, lisse=False)
    t.trait([(x0 + l - c, y0), (x0 + l - c, y0 + c), (x0 + l, y0 + c)], w=1.2, lisse=False)
    for k in (0.32, 0.48):
        t.trait([(x0 + l * 0.18, y0 + h * k), (x0 + l * 0.7, y0 + h * k)], w=1.0, lisse=False, tremble=0.1)
    if coche:
        t.trait([(x0 + l * 0.22, y0 + h * 0.72), (x0 + l * 0.42, y0 + h * 0.86), (x0 + l * 0.8, y0 + h * 0.6)], w=2.4, lisse=False, tremble=0.1)
    else:
        t.trait([(x0 + l * 0.25, y0 + h * 0.75), (x0 + l * 0.75, y0 + h * 0.75)], w=2.2, lisse=False, tremble=0.1)


def teach_back_large():
    W, H = 1000, 600
    t = Toile(W, H, seed=35)
    texte(t, 30, 50, "Faire redire avec ses mots : 19 études sur 20 y trouvent un bénéfice", 28, 800)
    texte(t, 30, 84, "Patients à l'hôpital ou en consultation : surtout, mieux comprendre et mieux retenir les consignes.", 19, 500)
    for i in range(20):
        col, lig = i % 10, i // 10
        document(t, 80 + col * 88, 160 + lig * 112, 80, "sauge" if i < 19 else "gris", i < 19)
    texte(t, 30, 345, "19 études avec un bénéfice", 20, 700)
    texte(t, 970, 345, "1 étude sans bénéfice clair", 20, 700, "end")
    lignes(t, 30, 396, ["Limites : études de qualité surtout moyenne, très différentes entre elles.",
                        "L'effet dans la durée n'est pas prouvé."], 19, 500, "start")
    bande(t, 30, 470, 970, 576)
    texte(t, 50, 506, "Avec un patient, c'est une méthode solide. Pour un accord entre collègues,", 20, 700)
    texte(t, 50, 534, "c'est un repère à essayer : « Pour être sûr, vous pouvez me redire ce qu'on a décidé ? »", 20, 700)
    texte(t, 50, 562, "Talevski et coll., 2020, revue de 20 études. Preuve B pour les patients, C pour un accord.", 16, 500)
    return t


def teach_back_haute():
    W, H = 600, 1140
    t = Toile(W, H, seed=36)
    lignes(t, 24, 50, ["Faire redire avec ses mots :", "19 études sur 20", "y trouvent un bénéfice"], 32, 800, "start")
    lignes(t, 24, 190, ["Patients à l'hôpital ou en consultation."], 22, 500, "start")
    for i in range(20):
        col, lig = i % 5, i // 5
        document(t, 80 + col * 110, 270 + lig * 118, 92, "sauge" if i < 19 else "gris", i < 19)
    lignes(t, 24, 770, ["19 études avec un bénéfice,", "1 sans bénéfice clair."], 24, 700, "start")
    lignes(t, 24, 850, ["Limites : qualité surtout moyenne,", "effet dans la durée non prouvé."], 21, 500, "start")
    bande(t, 24, 920, 576, 1112)
    lignes(t, 44, 960, ["Avec un patient : une méthode", "solide. Pour un accord entre", "collègues : un repère à essayer."], 24, 700, "start")
    lignes(t, 44, 1062, ["Talevski et coll., 2020.", "Preuve B pour les patients."], 18, 500, "start")
    return t


DESC_TEACH = ("Vingt feuilles pour vingt études sur des patients : 19 cochées, 1 sans bénéfice clair. "
              "Faire redire avec ses mots aide à retenir les consignes et à prendre son traitement. "
              "Limites : études de qualité surtout moyenne, effet dans la durée non prouvé. "
              "Avec un patient, c'est une méthode solide ; pour un accord entre collègues, un repère à essayer. Talevski et coll., 2020.")

if __name__ == "__main__":
    exporter(boucle_large(), "boucle-ecoute", "Écouter, redire avec ses mots, vérifier", DESC_BOUCLE)
    exporter(boucle_haute(), "boucle-ecoute.haut", "Écouter, redire avec ses mots, vérifier", DESC_BOUCLE)
    exporter(questions_large(), "questions-appreciation", "Celui qui pose plus de questions est mieux aimé", DESC_QUESTIONS)
    exporter(questions_haute(), "questions-appreciation.haut", "Celui qui pose plus de questions est mieux aimé", DESC_QUESTIONS)
    exporter(teach_back_large(), "teach-back-20-etudes", "Faire redire avec ses mots : 19 études sur 20", DESC_TEACH)
    exporter(teach_back_haute(), "teach-back-20-etudes.haut", "Faire redire avec ses mots : 19 études sur 20", DESC_TEACH)
    print("ok")
