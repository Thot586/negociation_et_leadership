"""Illustrations de la fiche 3 « Écouter et vérifier ».

python3 fiches/ecouter.py  : écrit dans src/art/ les SVG du site (classes à jetons, version large et version haute)
et dans /tmp/art/fiche3/ des aperçus PNG en clair et en sombre.
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from feutre import Toile  # noqa: E402
sys.path.insert(0, os.path.dirname(__file__))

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


# ------------------------------------------------------------------ 1. questions et appréciation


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

# ------------------------------------------------------------------ 2. teach-back, 19 études sur 20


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
    exporter(questions_large(), "questions-appreciation", "Celui qui pose plus de questions est mieux aimé", DESC_QUESTIONS)
    exporter(questions_haute(), "questions-appreciation.haut", "Celui qui pose plus de questions est mieux aimé", DESC_QUESTIONS)
    exporter(teach_back_large(), "teach-back-20-etudes", "Faire redire avec ses mots : 19 études sur 20", DESC_TEACH)
    exporter(teach_back_haute(), "teach-back-20-etudes.haut", "Faire redire avec ses mots : 19 études sur 20", DESC_TEACH)
    print("ok")
