"""Illustrations des fiches 1, 2, 4 et 5 du socle commun : schémas et graphiques au feutre.

python3 fiches/socle.py : écrit dans src/art/ les SVG du site (version large et version haute)
et dans /tmp/art/socle/ des aperçus PNG en clair et en sombre.

Chiffres : recherche/11-sources-fiches-1-2.md et recherche/12-sources-fiches-4-5.md.
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import math  # noqa: E402

from feutre import Toile, ellipse  # noqa: E402

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SORTIE_SITE = os.path.join(RACINE, "src", "art")
APERCU = "/tmp/art/socle"
os.makedirs(SORTIE_SITE, exist_ok=True)
os.makedirs(APERCU, exist_ok=True)

POLICE = "Atkinson Hyperlegible Next Variable, Atkinson Hyperlegible Next, Arial, sans-serif"


def texte(t, x, y, s, taille, poids=600, ancre="start"):
    t.texte(x, y, s, taille=taille, poids=poids, ancre=ancre, police=POLICE)


def lignes(t, x, y, liste, taille, poids=600, ancre="start", inter=1.22):
    for k, s in enumerate(liste):
        texte(t, x, y + k * taille * inter, s, taille, poids, ancre)


def bande(t, x0, y0, x1, y1, couleur="sauge"):
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], couleur, w=2.2, lisse=False)


def boite(t, x0, y0, x1, y1, couleur, w=2.4):
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], couleur, w=w, lisse=False)


def exporter(t, nom, titre, desc):
    svg = t.svg(titre, desc, classes=True)
    svg = svg.replace('<svg ', '<svg class="illu" ', 1)
    svg = svg.replace(f'width="{t.w:.0f}" height="{t.h:.0f}" ', "", 1)
    with open(os.path.join(SORTIE_SITE, nom + ".svg"), "w") as f:
        f.write(svg)
    for theme in ("clair", "sombre"):
        chemin = os.path.join(APERCU, f"{nom}-{theme}")
        with open(chemin + ".svg", "w") as f:
            f.write(t.svg(titre, desc, theme=theme))
        subprocess.run(["rsvg-convert", "-w", str(int(t.w)), chemin + ".svg", "-o", chemin + ".png"], check=True)


# ------------------------------------------------------------------ fiche 2 : la fenêtre de tolérance

ZONES = [
    ("peche", "Trop agité", ["Voix qui monte, phrases coupées,", "cœur qui bat vite."], "D'abord redescendre."),
    ("sauge", "Prêt à réfléchir", ["J'écoute, je pèse,", "je peux changer d'avis."], "Le fond peut se discuter."),
    ("menthe", "Éteint", ["Je me tais, je me fige,", "je décroche."], "D'abord se relancer."),
]


def zones(t, x0, y0, larg, haut_zone, taille, curseur=True):
    """Trois bandes empilées, une flèche d'activation à gauche."""
    for i, (coul, titre, signes, consigne) in enumerate(ZONES):
        y = y0 + i * haut_zone
        boite(t, x0, y + 6, x0 + larg, y + haut_zone - 6, coul)
        texte(t, x0 + 22, y + taille * 1.7, titre, taille * 1.3, 800)
        lignes(t, x0 + 22, y + taille * 3.2, signes, taille, 500)
        texte(t, x0 + 22, y + haut_zone - taille * 0.9, consigne, taille, 700)
    # flèche verticale : plus d'activation vers le haut
    xa = x0 - 34
    t.trait([(xa, y0 + 3 * haut_zone - 8), (xa, y0 + 8)], w=3)
    t.trait([(xa - 10, y0 + 24), (xa, y0 + 8), (xa + 10, y0 + 24)], w=3)
    lignes(t, xa, y0 - taille * 1.6, ["plus", "agité"], taille * 0.85, 600, "middle", 1.1)
    if curseur:
        # repère « je suis ici » : une flèche sur la bande du haut
        yc = y0 + haut_zone * 0.45
        xc = x0 + larg + 16
        t.trait([(xc + 46, yc), (xc, yc)], w=3)
        t.trait([(xc + 12, yc - 10), (xc, yc), (xc + 12, yc + 10)], w=3)


def fenetre_large():
    W, H = 1000, 700
    t = Toile(W, H, seed=21)
    texte(t, 30, 50, "La fenêtre de tolérance, une carte pour se repérer", 30, 800)
    texte(t, 30, 84, "Où suis-je ? Où est l'autre ? Le fond se discute au milieu.", 19, 500)
    zones(t, 150, 130, 560, 135, 18, curseur=True)
    lignes(t, 780, 200, ["Ici, la discussion", "chauffe : une pause", "avec l'heure de reprise."], 19, 600)
    bande(t, 30, 560, 970, 680, "gris")
    lignes(t, 50, 596, ["Une image venue de la clinique. Aucune étude ne la mesure,",
                        "ses frontières ne sont pas nettes. Elle ne sert jamais à juger une personne."], 19, 600)
    texte(t, 50, 664, "Nordanger et Braarud, 2014. Preuve D : modèle clinique.", 17, 500)
    return t


def fenetre_haute():
    W, H = 600, 1120
    t = Toile(W, H, seed=22)
    lignes(t, 24, 50, ["La fenêtre de tolérance,", "une carte pour se repérer"], 32, 800)
    lignes(t, 24, 140, ["Où suis-je ? Où est l'autre ?", "Le fond se discute au milieu."], 21, 500)
    zones(t, 110, 230, 430, 180, 21, curseur=False)
    bande(t, 24, 800, 576, 1090, "gris")
    lignes(t, 44, 840, ["Une image venue de la clinique.", "Aucune étude ne la mesure.", "Ses frontières ne sont pas nettes.",
                        "Elle ne sert jamais à juger", "une personne."], 22, 600)
    lignes(t, 44, 1040, ["Nordanger et Braarud, 2014.", "Preuve D : modèle clinique."], 20, 500)
    return t


DESC_FENETRE = ("Schéma en trois bandes empilées. En haut, trop agité : voix qui monte, phrases coupées, cœur qui bat vite ; "
                "d'abord redescendre. Au milieu, prêt à réfléchir : j'écoute, je pèse, je peux changer d'avis ; "
                "le fond peut se discuter. En bas, éteint : je me tais, je me fige, je décroche ; d'abord se relancer. "
                "Une image clinique, sans mesure, qui ne sert jamais à juger une personne.")

# ------------------------------------------------------------------ fiche 4 : quatre façons de calmer une émotion

WEBB = [
    ("Changer de point de vue", 0.45, "sauge", "petit à moyen"),
    ("Relire la situation autrement", 0.36, "sauge", "petit à moyen"),
    ("Retenir l'expression sur le visage", 0.32, "sable", "petit"),
    ("Chasser le ressenti", -0.04, "gris", "aucun effet"),
    ("Chasser ses pensées", -0.12, "gris", "aucun effet"),
]


def barres_webb(t, x_lab, x0, y0, larg, pas, taille, deux_lignes=False):
    """Barres horizontales ; zéro marqué, échelle de -0,2 à 0,5."""
    vmin, vmax = -0.2, 0.5

    def X(v):
        return x0 + (v - vmin) / (vmax - vmin) * larg

    yb = y0 + len(WEBB) * pas
    if not deux_lignes:
        t.trait([(X(0), y0 - 10), (X(0), yb)], w=2.2, tremble=0.3)
        texte(t, X(0), yb + taille * 1.3, "0", taille, 600, "middle")
    for k, (lab, v, coul, mot) in enumerate(WEBB):
        y = y0 + k * pas
        h = pas * 0.5
        if deux_lignes:
            texte(t, x_lab, y - taille * 0.55, lab, taille, 600)
        else:
            texte(t, x_lab, y + h * 0.5 + taille * 0.35, lab, taille, 600)
        a, b = sorted((X(0), X(v)))
        if b - a < 6:
            b = a + 6
        boite(t, a, y, b, y + h, coul, w=2.2)
        if deux_lignes:
            # repère du zéro limité à la barre : il ne traverse pas les libellés
            t.trait([(X(0), y), (X(0), y + h + 4)], w=2.2, tremble=0.3)
        texte(t, max(X(0), X(v)) + 12, y + h * 0.5 + taille * 0.35, mot, taille, 700)


def regulation_large():
    W, H = 1000, 640
    t = Toile(W, H, seed=41)
    texte(t, 30, 50, "Ce qui calme une émotion, en laboratoire", 30, 800)
    texte(t, 30, 84, "306 comparaisons. Effet sur l'émotion mesurée tout de suite.", 19, 500)
    barres_webb(t, 30, 460, 120, 380, 72, 18)
    bande(t, 30, 545, 970, 620)
    texte(t, 50, 577, "Chasser une émotion ne la calme pas. Changer de regard sur la situation aide un peu.", 19, 700)
    texte(t, 50, 604, "Webb, Miles et Sheeran, 2012. Preuve A : méta-analyse, émotions provoquées en laboratoire.", 17, 500)
    return t


def regulation_haute():
    W, H = 600, 1080
    t = Toile(W, H, seed=42)
    lignes(t, 24, 50, ["Ce qui calme une émotion,", "en laboratoire"], 32, 800)
    lignes(t, 24, 140, ["306 comparaisons. Effet sur l'émotion", "mesurée tout de suite."], 21, 500)
    barres_webb(t, 24, 130, 250, 300, 110, 20, deux_lignes=True)
    texte(t, 24, 800, "Le trait vertical marque zéro : aucun effet.", 20, 500)
    bande(t, 24, 830, 576, 1050)
    lignes(t, 44, 870, ["Chasser une émotion ne la", "calme pas. Changer de regard", "sur la situation aide un peu."], 23, 700)
    lignes(t, 44, 990, ["Webb, Miles et Sheeran, 2012.", "Preuve A, en laboratoire."], 20, 500)
    return t


DESC_REGULATION = ("Graphique en barres horizontales, 306 comparaisons de laboratoire. Changer de point de vue sur la situation : effet petit à moyen. "
                   "Relire la situation autrement : effet petit à moyen. Retenir l'expression sur le visage : petit effet. "
                   "Chasser le ressenti ou chasser ses pensées : aucun effet. Webb, Miles et Sheeran, 2012.")

# ------------------------------------------------------------------ fiche 5 : comprendre ou ressentir

GALINSKY = [(39, "Sans", "consigne", "gris"), (54, "Ressentir ce", "qu'il vit", "peche"), (76, "Comprendre", "ce qu'il pense", "sauge")]


def barres_galinsky(t, x0, y0, larg, haut, taille):
    base = y0 + haut

    def Y(v):
        return base - v / 100 * haut

    for v in (0, 25, 50, 75, 100):
        yy = Y(v)
        t.trait([(x0, yy), (x0 + larg, yy)], w=0.9 if v else 2.2, tremble=0.3)
        texte(t, x0 - 12, yy + taille * 0.35, f"{v} %", taille, 500, "end")
    pas = larg / 3
    for i, (v, l1, l2, coul) in enumerate(GALINSKY):
        cx = x0 + pas * (i + 0.5)
        lb = pas * 0.5
        boite(t, cx - lb / 2, Y(v), cx + lb / 2, base, coul)
        texte(t, cx, Y(v) - taille * 0.6, f"{v} %", taille * 1.25, 800, "middle")
        lignes(t, cx, base + taille * 1.5, [l1, l2], taille, 600, "middle")
    return Y


def comprendre_large():
    W, H = 1000, 660
    t = Toile(W, H, seed=51)
    texte(t, 30, 50, "Comprendre ce que l'autre pense aide à conclure", 30, 800)
    texte(t, 30, 84, "Vente simulée, étudiants en école de commerce. Part des duos qui concluent un accord.", 19, 500)
    barres_galinsky(t, 110, 130, 520, 320, 18)
    lignes(t, 680, 190, ["Seul l'écart entre", "« sans consigne » et", "« comprendre » est solide."], 20, 700)
    lignes(t, 680, 300, ["L'écart entre ressentir", "et comprendre ne l'est pas."], 20, 500)
    bande(t, 30, 565, 970, 640)
    texte(t, 50, 597, "Se mettre à la place de l'autre en pensée aide à trouver un accord, dans ces simulations.", 19, 700)
    texte(t, 50, 624, "Galinsky et coll., 2008, étude 2. Preuve B : trois études d'une même équipe.", 17, 500)
    return t


def comprendre_haute():
    W, H = 600, 1100
    t = Toile(W, H, seed=52)
    lignes(t, 24, 50, ["Comprendre ce que l'autre", "pense aide à conclure"], 32, 800)
    lignes(t, 24, 140, ["Vente simulée, étudiants en école de", "commerce. Duos qui concluent un accord."], 21, 500)
    barres_galinsky(t, 100, 230, 460, 380, 20)
    lignes(t, 24, 740, ["Seul l'écart entre « sans consigne »", "et « comprendre » est solide."], 22, 700)
    bande(t, 24, 850, 576, 1070)
    lignes(t, 44, 890, ["Se mettre à la place de l'autre", "en pensée aide à trouver", "un accord, dans ces simulations."], 23, 700)
    lignes(t, 44, 1010, ["Galinsky et coll., 2008, étude 2.", "Preuve B."], 20, 500)
    return t


DESC_COMPRENDRE = ("Graphique en barres. Vente simulée entre étudiants en école de commerce : part des duos qui concluent un accord. "
                   "Sans consigne : 39 %. Consigne de ressentir ce que vit l'autre : 54 %. Consigne de comprendre ce qu'il pense : 76 %. "
                   "Seul l'écart entre sans consigne et comprendre est solide. Galinsky et coll., 2008, étude 2.")

# ------------------------------------------------------------------ fiche 1 : avant de répondre

def bulle(t, x0, y0, x1, y1, couleur, queue="gauche", r=22, w=2.6, px=None):
    """Bulle de parole : rectangle arrondi avec sa pointe vers celle ou celui qui parle.
    queue : « gauche » ou « droite », pointe vers le bas ; « haut-gauche » ou « haut-droite », pointe vers le haut,
    quand la personne est dessinée au-dessus de la bulle ; px : abscisse de la personne visée par la pointe du haut."""
    pts = []
    def arc(cx, cy, a0, a1):
        for k in range(9):
            a = a0 + (a1 - a0) * k / 8
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    arc(x0 + r, y0 + r, math.pi, 1.5 * math.pi)
    if queue.startswith("haut"):
        c = px if px is not None else (x0 + 50 if queue == "haut-gauche" else x1 - 50)
        c = min(max(c, x0 + r + 18), x1 - r - 18)
        pts += [(c - 16, y0), (c + (-6 if queue == "haut-gauche" else 6), y0 - 30), (c + 16, y0)]
    arc(x1 - r, y0 + r, 1.5 * math.pi, 2 * math.pi)
    arc(x1 - r, y1 - r, 0, 0.5 * math.pi)
    # bord du bas, de droite à gauche, avec la pointe
    if queue in ("gauche", "droite") and px is not None:
        c = min(max(px, x0 + r + 18), x1 - r - 18)
        pts += [(c + 15, y1), (min(max(px, c - 24), c + 24), y1 + 26), (c - 15, y1)]
    elif queue == "droite":
        pts += [(x1 - 40, y1), (x1 - 12, y1 + 30), (x1 - 70, y1)]
    elif queue == "gauche":
        pts += [(x0 + 70, y1), (x0 + 12, y1 + 30), (x0 + 40, y1)]
    arc(x0 + r, y1 - r, 0.5 * math.pi, math.pi)
    t.piece(pts, couleur, w=w, lisse=False)


def compte(t, x, y, pas, rayon, taille):
    """Trois secondes comptées : trois ronds numérotés, reliés par un trait pointillé."""
    for k in range(3):
        cx = x + k * pas
        if k:
            for d in range(3):
                xa = cx - pas + rayon + 10 + d * (pas - 2 * rayon - 20) / 2.5
                t.trait([(xa, y), (xa + 6, y)], w=2.4, lisse=False)
        t.piece(ellipse(cx, y, rayon, rayon), "jaune", w=2.4, lisse=False)
        texte(t, cx, y + taille * 0.36, str(k + 1), taille, 800, "middle")


def etiquette(t, x, y, num, titre, preuve, taille, ancre="start"):
    texte(t, x, y, f"{num}. {titre}", taille, 800, ancre)
    texte(t, x, y + taille * 1.3, preuve, taille * 0.82, 500, ancre)


PAROLE_AUTRE = ["Ce planning de décembre", "ne me va pas du tout.", "J'ai déjà fait Noël l'an dernier…"]
PAROLE_MOI = ["Qu'est-ce qui compte", "le plus pour vous", "en décembre ?"]
CONCLU = ["Dans 4 études en laboratoire, ces silences vont avec",
          "de meilleurs accords pour les deux. Rien ne montre",
          "que l'autre se sente intimidé."]
LIMITE = "Limite : si les statuts sont très inégaux, seul le silence de la personne au statut le plus haut aide."
REFS = "Itzchakov et coll., 2024. Curhan et coll., 2022. Huang et coll., 2017. Cas fictif."


def avant_large():
    W, H = 1100, 640
    t = Toile(W, H, seed=31)
    texte(t, 30, 50, "Avant de répondre : laisser finir, se taire, demander", 30, 800)
    # légende des couleurs
    boite(t, 30, 78, 54, 100, "ciel", w=2)
    texte(t, 64, 96, "l'autre", 18, 600)
    boite(t, 150, 78, 174, 100, "sauge", w=2)
    texte(t, 184, 96, "vous", 18, 600)
    texte(t, 1070, 96, "Preuve : de A, la plus solide, à D, avis de praticiens.", 17, 500, "end")
    # 1. la parole de l'autre
    bulle(t, 30, 140, 380, 268, "ciel", "gauche")
    lignes(t, 52, 182, PAROLE_AUTRE, 20, 600)
    etiquette(t, 30, 336, 1, "Laisser finir", "Preuve B", 21)
    # 2. le silence
    compte(t, 470, 206, 70, 24, 22)
    etiquette(t, 540, 336, 2, "3 secondes de silence", "Preuve B", 21, "middle")
    # 3. la question
    bulle(t, 720, 140, 1070, 268, "sauge", "droite")
    lignes(t, 742, 182, PAROLE_MOI, 20, 600)
    etiquette(t, 1070, 336, 3, "Une question avant de proposer", "Preuve C", 21, "end")
    # le temps
    t.trait([(30, 400), (1060, 400)], w=3, lisse=False)
    t.trait([(1046, 390), (1062, 400), (1046, 410)], w=3, lisse=False)
    texte(t, 1062, 432, "le temps", 18, 600, "end")
    # conclusion
    bande(t, 30, 452, 1070, 616, "gris")
    lignes(t, 50, 488, CONCLU, 20, 700)
    texte(t, 50, 568, LIMITE, 17, 500)
    texte(t, 50, 598, REFS, 17, 500)
    return t


def avant_haute():
    W, H = 600, 1250
    t = Toile(W, H, seed=32)
    lignes(t, 24, 50, ["Avant de répondre :", "laisser finir, se taire,", "demander"], 32, 800)
    boite(t, 24, 160, 48, 182, "ciel", w=2)
    texte(t, 58, 178, "l'autre", 21, 600)
    boite(t, 150, 160, 174, 182, "sauge", w=2)
    texte(t, 184, 178, "vous", 21, 600)
    lignes(t, 24, 216, ["Preuve : de A, la plus solide,", "à D, avis de praticiens."], 20, 500)
    y = 270
    bulle(t, 24, y, 440, y + 136, "ciel", "gauche")
    lignes(t, 46, y + 42, PAROLE_AUTRE, 22, 600)
    etiquette(t, 24, y + 200, 1, "Laisser finir", "Preuve B", 24)
    compte(t, 230, y + 290, 70, 26, 24)
    etiquette(t, 300, y + 366, 2, "3 secondes de silence", "Preuve B", 24, "middle")
    bulle(t, 160, y + 428, 576, y + 564, "sauge", "droite")
    lignes(t, 182, y + 470, PAROLE_MOI, 22, 600)
    etiquette(t, 576, y + 628, 3, "Une question avant de proposer", "Preuve C", 24, "end")
    bande(t, 24, y + 680, 576, 1228, "gris")
    lignes(t, 44, y + 718, ["Dans 4 études en laboratoire,", "ces silences vont avec de meilleurs", "accords pour les deux.",
                            "Rien ne montre que l'autre", "se sente intimidé."], 22, 700)
    lignes(t, 44, y + 866, ["Limite : statuts très inégaux. Seul", "aide le silence du statut le plus haut."], 20, 500)
    lignes(t, 44, y + 926, ["Itzchakov 2024, Curhan 2022,", "Huang 2017. Cas fictif."], 20, 500)
    return t


DESC_AVANT = ("Trois temps d'un échange, de gauche à droite. Une collègue dit : « Ce planning de décembre ne me va pas du tout. "
              "J'ai déjà fait Noël l'an dernier. » 1, laisser finir, preuve B. 2, trois secondes de silence, comptées 1, 2, 3, preuve B. "
              "3, une question avant de proposer : « Qu'est-ce qui compte le plus pour vous en décembre ? », preuve C. "
              "Dans 4 études en laboratoire, ces silences vont avec de meilleurs accords pour les deux, sans air d'intimidation. "
              "Limite : si les statuts sont très inégaux, seul le silence de la personne au statut le plus haut aide. Cas fictif.")


if __name__ == "__main__":
    exporter(avant_large(), "avant-de-repondre", "Avant de répondre : laisser finir, se taire, demander", DESC_AVANT)
    exporter(avant_haute(), "avant-de-repondre.haut", "Avant de répondre : laisser finir, se taire, demander", DESC_AVANT)
    exporter(fenetre_large(), "fenetre-tolerance", "La fenêtre de tolérance, une carte pour se repérer", DESC_FENETRE)
    exporter(fenetre_haute(), "fenetre-tolerance.haut", "La fenêtre de tolérance, une carte pour se repérer", DESC_FENETRE)
    exporter(regulation_large(), "calmer-emotion", "Ce qui calme une émotion, en laboratoire", DESC_REGULATION)
    exporter(regulation_haute(), "calmer-emotion.haut", "Ce qui calme une émotion, en laboratoire", DESC_REGULATION)
    exporter(comprendre_large(), "comprendre-ressentir", "Comprendre ce que l'autre pense aide à conclure", DESC_COMPRENDRE)
    exporter(comprendre_haute(), "comprendre-ressentir.haut", "Comprendre ce que l'autre pense aide à conclure", DESC_COMPRENDRE)
    print("ok")
