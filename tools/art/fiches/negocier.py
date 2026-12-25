"""Illustrations des fiches « Négocier » : schémas au feutre, version large et version haute.

python3 fiches/negocier.py : écrit dans src/art/ les SVG du site et dans /tmp/art/negocier/ des aperçus PNG.
Les textes des versions larges font au moins 17 px, ceux des versions hautes au moins 20 px :
une fois affichés, ils restent au-dessus de 12 px.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import socle  # noqa: E402
from feutre import Toile, ellipse  # noqa: E402
from socle import bande, boite, bulle, lignes, texte  # noqa: E402
from personnage import Personnage, Pose  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "videos"))
from a_table import pose_table, scene_table  # noqa: E402
import bd  # noqa: E402

socle.APERCU = "/tmp/art/negocier"
os.makedirs(socle.APERCU, exist_ok=True)
exporter = socle.exporter


# ------------------------------------------------------------------ fiche 6 : trois repères

def feuille(t, x0, y0, x1, y1, w=2.6):
    """Une feuille de papier au coin plié."""
    c = 34
    t.piece([(x0, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1), (x0, y1)], "sable", w=w, lisse=False)
    t.trait([(x1 - c, y0), (x1 - c, y0 + c), (x1, y0 + c)], w=2.2, lisse=False)


REPERES = [
    ("Mon but", "48 000 €", "ambitieux, défendable"),
    ("Mon seuil", "44 000 €", "en dessous, je refuse"),
    ("Sans accord", "42 000 €", "je garde mon poste, à 1 h de chez moi"),
]


def contenu_feuille(t, x, y, pas, taille):
    for k, (nom, somme, note) in enumerate(REPERES):
        yy = y + k * pas
        texte(t, x, yy, nom, taille, 800)
        texte(t, x + taille * 8.2, yy, somme, taille, 800)
        texte(t, x, yy + taille * 1.3, note, taille * 0.85, 500)


def regle(t, x0, x1, y, taille, valeurs=(41, 49), haut=True):
    """Axe des salaires, avec les repères et l'accord."""
    v0, v1 = valeurs
    X = lambda v: x0 + (v - v0) / (v1 - v0) * (x1 - x0)  # noqa: E731
    # zone d'accord possible pour Yaël : du seuil au but
    boite(t, X(44), y - 26, X(48), y + 26, "sauge", w=2.2)
    t.trait([(x0, y), (x1, y)], w=3, lisse=False)
    t.trait([(x1 - 14, y - 10), (x1 + 2, y), (x1 - 14, y + 10)], w=3, lisse=False)
    for v in range(v0 + 1, v1):
        t.trait([(X(v), y - 8), (X(v), y + 8)], w=2, lisse=False)
    marques = [(42, "peche", "Sans accord", "42 000"), (44, "jaune", "Seuil", "44 000"), (48, "ciel", "But", "48 000")]
    for v, coul, nom, somme in marques:
        t.piece(ellipse(X(v), y, 11, 11), coul, w=2.2, lisse=False)
        texte(t, X(v), y - 44, nom, taille, 800, "middle")
        texte(t, X(v), y + 52, somme, taille * 0.9, 600, "middle")
    # l'accord obtenu
    xa = X(46)
    t.trait([(xa, y - 70), (xa, y - 16)], w=3, lisse=False)
    t.trait([(xa - 9, y - 30), (xa, y - 14), (xa + 9, y - 30)], w=3, lisse=False)
    texte(t, xa, y - 80, "Accord : 46 000", taille, 800, "middle")
    texte(t, (X(44) + X(48)) / 2, y + 86, "zone acceptable pour elle", taille * 0.85, 600, "middle")
    texte(t, x0, y + 86, "en euros par an", taille * 0.85, 500)


def reperes_large():
    W, H = 1100, 640
    t = Toile(W, H, seed=41)
    texte(t, 30, 50, "Trois repères écrits avant de négocier un salaire", 30, 800)
    texte(t, 30, 84, "Cas fictif : Yaël, embauchée par une jeune entreprise.", 19, 500)
    feuille(t, 30, 120, 420, 420)
    contenu_feuille(t, 56, 176, 88, 21)
    regle(t, 490, 1060, 300, 20)
    bande(t, 30, 470, 1070, 616, "gris")
    lignes(t, 50, 508, ["Le seuil se place au-dessus de ce que donne la solution de rechange.",
                        "À 46 000 €, l'accord déçoit face au but. Face au seuil, il réussit."], 21, 700)
    texte(t, 50, 590, "But ambitieux : Zetik et Stuhlmacher, 2002. Seuil, solution de rechange : Fisher, Ury et Patton.", 17, 500)
    return t


def reperes_haute():
    W, H = 600, 1160
    t = Toile(W, H, seed=42)
    lignes(t, 24, 50, ["Trois repères écrits avant", "de négocier un salaire"], 32, 800)
    lignes(t, 24, 140, ["Cas fictif : Yaël, embauchée", "par une jeune entreprise."], 21, 500)
    feuille(t, 24, 200, 576, 500)
    REPERES_H = [("Mon but", "48 000 €", "ambitieux, défendable"), ("Mon seuil", "44 000 €", "en dessous, je refuse"),
                 ("Sans accord", "42 000 €", "mon poste, à 1 h de chez moi")]
    for k, (nom, somme, note) in enumerate(REPERES_H):
        yy = 262 + k * 92
        texte(t, 52, yy, nom, 24, 800)
        texte(t, 330, yy, somme, 24, 800)
        texte(t, 52, yy + 30, note, 21, 500)
    regle(t, 40, 560, 690, 21)
    bande(t, 24, 820, 576, 1136, "gris")
    lignes(t, 44, 860, ["Le seuil se place au-dessus", "de ce que donne la solution", "de rechange.",
                        "À 46 000 €, l'accord déçoit face", "au but. Face au seuil, il réussit."], 22, 700)
    lignes(t, 44, 1060, ["Zetik et Stuhlmacher, 2002.", "Fisher, Ury et Patton."], 20, 500)
    return t


DESC_REPERES = ("Cas fictif. Sur une feuille, trois lignes écrites avant de négocier un salaire : mon but, 48 000 euros, "
                "ambitieux et défendable ; mon seuil, 44 000 euros, en dessous je refuse ; sans accord, 42 000 euros, "
                "je garde mon poste, à une heure de chez moi. Sur un axe des salaires, la zone acceptable va du seuil au but. "
                "L'accord tombe à 46 000 euros : il déçoit face au but, il réussit face au seuil. "
                "Le seuil se place au-dessus de ce que donne la solution de rechange.")


# ------------------------------------------------------------------ fiche 7 : le plan sans accord

def jauge(t, x0, y, larg, part, taille, gauche="non", droite="oui"):
    """Jauge « je peux dire non » : une barre remplie à la part donnée."""
    boite(t, x0, y, x0 + larg, y + 30, "gris", w=2.2)
    if part > 0.02:
        boite(t, x0, y, x0 + larg * part, y + 30, "sauge", w=2.2)
    texte(t, x0, y + 30 + taille * 1.25, gauche, taille * 0.85, 500)
    texte(t, x0 + larg, y + 30 + taille * 1.25, droite, taille * 0.85, 500, "end")


def colonne(t, x0, y0, larg, titre, couleur, pistes, survie, part, taille):
    boite(t, x0, y0, x0 + larg, y0 + 64, couleur, w=2.4)
    texte(t, x0 + 20, y0 + 42, titre, taille * 1.1, 800)
    y = y0 + 110
    texte(t, x0, y, "Pistes de financement", taille * 0.9, 700)
    for k, (coul, nom) in enumerate(pistes):
        yy = y + 22 + k * 48
        t.piece(ellipse(x0 + 14, yy + 12, 11, 11), coul, w=2.2, lisse=False)
        texte(t, x0 + 36, yy + 19, nom, taille, 600)
    y = y0 + 300
    texte(t, x0, y, "Sans accord", taille * 0.9, 700)
    texte(t, x0, y + taille * 1.35, survie, taille, 600)
    y = y0 + 380
    texte(t, x0, y, "Refuser une clause injuste ?", taille * 0.9, 700)
    jauge(t, x0, y + 16, larg, part, taille, "impossible", "possible")


AVANT = [("ciel", "Le fonds A")]
APRES = [("ciel", "Le fonds A"), ("sauge", "Prêt d'honneur : 50 000 €"), ("jaune", "Fonds B et C contactés")]


def plan_large():
    W, H = 1100, 720
    t = Toile(W, H, seed=51)
    texte(t, 30, 50, "Avant de négocier, améliorer son plan sans accord", 30, 800)
    texte(t, 30, 84, "Cas fictif : Sam dirige une jeune entreprise de quatre personnes. Un seul fonds est intéressé.", 19, 500)
    colonne(t, 30, 120, 470, "Au départ", "gris", AVANT, "l'entreprise ferme dans 4 mois", 0.06, 20)
    colonne(t, 600, 120, 470, "Un mois plus tard", "sauge", APRES, "l'entreprise tient 7 mois", 0.75, 20)
    # flèche entre les colonnes
    t.trait([(514, 152), (584, 152)], w=3, lisse=False)
    t.trait([(570, 142), (586, 152), (570, 162)], w=3, lisse=False)
    bande(t, 30, 610, 1070, 700, "gris")
    texte(t, 50, 646, "Un meilleur plan sans accord permet de dire non, sans menacer.", 21, 700)
    texte(t, 50, 680, "Brett, Pinkley et Jackofsky, 1996. Magee, Galinsky et Gruenfeld, 2007.", 17, 500)
    return t


def plan_haute():
    W, H = 600, 1300
    t = Toile(W, H, seed=52)
    lignes(t, 24, 50, ["Avant de négocier,", "améliorer son plan sans accord"], 32, 800)
    lignes(t, 24, 140, ["Cas fictif : Sam, une jeune entreprise,", "un seul fonds intéressé."], 21, 500)
    colonne(t, 24, 190, 552, "Au départ", "gris", AVANT, "l'entreprise ferme dans 4 mois", 0.06, 24)
    colonne(t, 24, 690, 552, "Un mois plus tard", "sauge", APRES, "l'entreprise tient 7 mois", 0.75, 24)
    bande(t, 24, 1170, 576, 1280, "gris")
    lignes(t, 44, 1206, ["Un meilleur plan sans accord", "permet de dire non, sans menacer."], 22, 700)
    texte(t, 44, 1266, "Brett et coll., 1996. Magee et coll., 2007.", 20, 500)
    return t


DESC_PLAN = ("Cas fictif, avant et après. Au départ, Sam n'a qu'une piste de financement, le fonds A. Sans accord, "
             "l'entreprise ferme dans 4 mois : refuser une clause injuste est presque impossible. Un mois plus tard, "
             "Sam a le fonds A, un prêt d'honneur de 50 000 euros, et les fonds B et C contactés. Sans accord, "
             "l'entreprise tient 7 mois : refuser devient possible. Un meilleur plan sans accord permet de dire non, sans menacer.")


# ------------------------------------------------------------------ fiche 8 : la demande, le besoin, qui décide

def iceberg(t, cx, y_eau, larg, h_haut, h_bas, taille, demande, besoin):
    """Iceberg : la demande au-dessus de l'eau, le besoin dessous, bien plus gros. Contours anguleux de glace."""
    L, H = larg / 2, h_bas
    bas = [(cx - L * 0.34, y_eau), (cx - L * 0.62, y_eau + H * 0.12), (cx - L * 0.92, y_eau + H * 0.34),
           (cx - L * 0.84, y_eau + H * 0.52), (cx - L * 0.98, y_eau + H * 0.7), (cx - L * 0.56, y_eau + H * 0.86),
           (cx - L * 0.22, y_eau + H), (cx + L * 0.12, y_eau + H * 0.9), (cx + L * 0.5, y_eau + H * 0.94),
           (cx + L * 0.86, y_eau + H * 0.66), (cx + L * 0.78, y_eau + H * 0.44), (cx + L * 0.96, y_eau + H * 0.26),
           (cx + L * 0.6, y_eau + H * 0.08), (cx + L * 0.38, y_eau)]
    t.piece(bas, "ciel", w=2.4, lisse=False)
    # quelques arêtes de glace sous l'eau
    t.trait([(cx - L * 0.62, y_eau + H * 0.12), (cx - L * 0.5, y_eau + H * 0.3)], w=1.8, lisse=False)
    t.trait([(cx + L * 0.78, y_eau + H * 0.44), (cx + L * 0.62, y_eau + H * 0.58)], w=1.8, lisse=False)
    t.trait([(cx - L * 0.56, y_eau + H * 0.86), (cx - L * 0.4, y_eau + H * 0.74)], w=1.8, lisse=False)
    haut = [(cx - L * 0.36, y_eau + 2), (cx - L * 0.2, y_eau - h_haut * 0.55), (cx - L * 0.06, y_eau - h_haut),
            (cx + L * 0.08, y_eau - h_haut * 0.72), (cx + L * 0.2, y_eau - h_haut * 0.86), (cx + L * 0.38, y_eau + 2)]
    t.piece(haut, "gris", w=2.6, lisse=False)
    t.trait([(cx - L * 0.06, y_eau - h_haut), (cx - L * 0.02, y_eau - h_haut * 0.35)], w=1.8, lisse=False)
    # ligne d'eau, en vaguelettes
    pts = []
    x = cx - larg * 0.62
    k = 0
    while x <= cx + larg * 0.62:
        pts.append((x, y_eau + (4 if k % 2 else -4)))
        x += 22
        k += 1
    t.trait(pts, w=2.4)
    texte(t, cx - larg * 0.62, y_eau - 14, "ce qui se dit", taille * 0.85, 600)
    texte(t, cx - larg * 0.62, y_eau + 34, "ce qui compte", taille * 0.85, 600)
    lignes(t, cx, y_eau - h_haut - 50, demande, taille, 800, "middle")
    lignes(t, cx, y_eau + h_bas * 0.42, besoin, taille, 700, "middle")


def cercles(t, cx, cy, r, taille, noms):
    """Trois cercles emboîtés : décide au centre, parle autour, concernés dehors."""
    for rr, coul in ((r, "jaune"), (r * 0.7, "menthe"), (r * 0.4, "sable")):
        t.piece(ellipse(cx, cy, rr, rr), coul, w=2.4, lisse=False)
    (r0, n0), (r1, n1), (r2, n2) = noms
    lignes(t, cx, cy - 4, [r0, n0], taille * 0.9, 800, "middle")
    lignes(t, cx, cy - r * 0.56 + 2, [r1, n1], taille * 0.85, 700, "middle")
    lignes(t, cx, cy - r * 0.87 + 2, [r2, n2], taille * 0.85, 700, "middle")


DEMANDE = ["« Pas de patient", "psychiatrique la nuit. »"]
BESOIN = ["Ne pas rester seule", "avec un patient agité.", "Savoir qui appeler."]
NOMS = [("Décide", "le chef de service"), ("Parle", "la cadre"), ("Concernés", "l'équipe de nuit")]


def autre_large():
    W, H = 1100, 700
    t = Toile(W, H, seed=61)
    texte(t, 30, 50, "Derrière la demande, un besoin. Derrière celle qui parle, qui décide.", 28, 800)
    texte(t, 30, 84, "Cas fictif : un service de médecine refuse un patient suivi en psychiatrie.", 19, 500)
    iceberg(t, 270, 290, 400, 90, 260, 20, DEMANDE, BESOIN)
    cercles(t, 800, 340, 230, 20, NOMS)
    bande(t, 30, 600, 1070, 684, "gris")
    texte(t, 50, 634, "Demander ce que la demande permet. Savoir qui décide avant de conclure.", 21, 700)
    texte(t, 50, 666, "Fisher, Ury et Patton, avis de praticiens. Thompson et Hrebec, 1996.", 17, 500)
    return t


def autre_haute():
    W, H = 600, 1360
    t = Toile(W, H, seed=62)
    lignes(t, 24, 50, ["Derrière la demande, un besoin.", "Derrière celle qui parle,", "qui décide."], 30, 800)
    lignes(t, 24, 170, ["Cas fictif : un service de médecine", "refuse un patient suivi en psychiatrie."], 21, 500)
    iceberg(t, 300, 400, 420, 90, 270, 22, DEMANDE, BESOIN)
    cercles(t, 300, 960, 250, 22, NOMS)
    bande(t, 24, 1230, 576, 1340, "gris")
    lignes(t, 44, 1266, ["Demander ce que la demande permet.", "Savoir qui décide avant de conclure."], 22, 700)
    return t


DESC_AUTRE = ("Cas fictif d'un hôpital. Un iceberg : au-dessus de l'eau, ce qui se dit, la demande de la cadre de médecine, "
              "« Pas de patient psychiatrique la nuit ». Sous l'eau, ce qui compte, son besoin : ne pas rester seule avec un "
              "patient agité, savoir qui appeler. Trois cercles emboîtés : au centre, décide, le chef de service ; autour, parle, "
              "la cadre ; dehors, concernés, l'équipe de nuit. Demander ce que la demande permet, savoir qui décide avant de conclure.")


# ------------------------------------------------------------------ fiche 9 : trois offres de même valeur

OFFRES = [
    ("A", [("Prix", "12 000 €"), ("Livraison", "2 mois"), ("Assistance", "6 mois")], False),
    ("B", [("Prix", "10 000 €"), ("Livraison", "4 mois"), ("Assistance", "6 mois")], True),
    ("C", [("Prix", "14 000 €"), ("Livraison", "2 mois"), ("Assistance", "12 mois")], False),
]


def carte_offre(t, x0, y0, larg, haut, nom, lignes_offre, choisie, taille):
    boite(t, x0, y0, x0 + larg, y0 + haut, "sauge" if choisie else "sable", w=3.2 if choisie else 2.4)
    texte(t, x0 + 20, y0 + 44, f"Offre {nom}", taille * 1.15, 800)
    for k, (cle, val) in enumerate(lignes_offre):
        yy = y0 + 92 + k * taille * 1.9
        texte(t, x0 + 20, yy, cle, taille * 0.9, 500)
        texte(t, x0 + larg - 20, yy, val, taille, 800, "end")
    if choisie:
        cx, cy = x0 + larg - 34, y0 + 34
        t.piece(ellipse(cx, cy, 20, 20), "jaune", w=2.4, lisse=False)
        t.trait([(cx - 9, cy + 1), (cx - 2, cy + 8), (cx + 10, cy - 8)], w=3, lisse=False)


def offres_large():
    W, H = 1100, 640
    t = Toile(W, H, seed=71)
    texte(t, 30, 50, "Trois offres de même valeur, un choix qui renseigne", 30, 800)
    texte(t, 30, 84, "Cas fictif : une jeune entreprise et son premier client, une clinique.", 19, 500)
    texte(t, 30, 130, "Pour l'entreprise, les trois offres se valent.", 21, 700)
    for k, (nom, lg, ch) in enumerate(OFFRES):
        carte_offre(t, 30 + k * 360, 156, 320, 216, nom, lg, ch, 20)
    texte(t, 390 + 160, 414, "Le client choisit B", 21, 800, "middle")
    bande(t, 30, 490, 1070, 618, "gris")
    lignes(t, 50, 528, ["Le client tient au prix, moins au délai.", "La suite de la discussion peut porter sur le délai."], 21, 700)
    texte(t, 50, 598, "Leonardelli et coll., 2019 : six expériences, en laboratoire. Preuve B.", 17, 500)
    return t


def offres_haute():
    W, H = 600, 1360
    t = Toile(W, H, seed=72)
    lignes(t, 24, 50, ["Trois offres de même valeur,", "un choix qui renseigne"], 32, 800)
    lignes(t, 24, 140, ["Cas fictif : une jeune entreprise", "et son premier client, une clinique."], 21, 500)
    lignes(t, 24, 220, ["Pour l'entreprise, les trois", "offres se valent."], 22, 700)
    for k, (nom, lg, ch) in enumerate(OFFRES):
        carte_offre(t, 24, 280 + k * 270, 552, 240, nom, lg, ch, 22)
    texte(t, 300, 1110, "Le client choisit B", 24, 800, "middle")
    bande(t, 24, 1140, 576, 1340, "gris")
    lignes(t, 44, 1178, ["Le client tient au prix,", "moins au délai."], 22, 700)
    lignes(t, 44, 1260, ["Leonardelli et coll., 2019.", "Six expériences. Preuve B."], 20, 500)
    return t


DESC_OFFRES = ("Cas fictif. Une jeune entreprise propose trois offres de même valeur pour elle à une clinique. "
               "Offre A : 12 000 euros, livraison en 2 mois, assistance 6 mois. Offre B : 10 000 euros, livraison en 4 mois, "
               "assistance 6 mois. Offre C : 14 000 euros, livraison en 2 mois, assistance 12 mois. Le client choisit B : "
               "il tient au prix, moins au délai. La suite de la discussion peut porter sur le délai.")


# ------------------------------------------------------------------ fiche 10 : face au premier chiffre

def axe_devis(t, x0, x1, y, taille, haute=False):
    """Axe des prix de 20 000 à 44 000 : le devis, les deux contre-repères, l'accord."""
    v0, v1 = 22, 43
    X = lambda v: x0 + (v - v0) / (v1 - v0) * (x1 - x0)  # noqa: E731
    t.trait([(x0, y), (x1, y)], w=3, lisse=False)
    t.trait([(x1 - 14, y - 10), (x1 + 2, y), (x1 - 14, y + 10)], w=3, lisse=False)
    for v in range(24, 43, 2):
        t.trait([(X(v), y - 7), (X(v), y + 7)], w=2, lisse=False)
    # le devis : repère de l'autre, en gris, au-dessus
    marques = [(40, "gris", "Devis", "40 000", -1), (25, "ciel", "Mon but", "25 000", 1),
               (30, "peche", "Autre plateforme", "30 000", -1 if haute else 1)]
    for v, coul, nom, somme, cote in marques:
        t.piece(ellipse(X(v), y, 12, 12), coul, w=2.2, lisse=False)
        if cote < 0:
            texte(t, X(v), y - 56, nom, taille, 800, "middle")
            texte(t, X(v), y - 28, somme, taille * 0.9, 600, "middle")
        else:
            texte(t, X(v), y + 44, somme, taille * 0.9, 600, "middle")
            texte(t, X(v), y + 44 + taille * 1.2, nom, taille, 800, "middle")
    # flèche de retour : du devis vers les contre-repères
    ya = y - 96
    t.trait([(X(39.5), ya), (X(29), ya)], w=3, lisse=False)
    t.trait([(X(29) + 14, ya - 10), (X(29) - 2, ya), (X(29) + 14, ya + 10)], w=3, lisse=False)
    texte(t, (X(39.5) + X(29)) / 2, ya - 14, "revenir à mes repères", taille * 0.9, 700, "middle")
    # l'accord
    xa = X(28)
    boite(t, xa - 6, y - 26, xa + 6, y + 26, "sauge", w=2.2)
    texte(t, xa, y + 44 + taille * 2.6 + 8, "Accord : 28 000", taille, 800, "middle")
    texte(t, x0, y + 44 + taille * 4.2 + 8, "en euros", taille * 0.85, 500)


def devis_large():
    W, H = 1100, 640
    t = Toile(W, H, seed=81)
    texte(t, 30, 50, "Face au premier chiffre : revenir à son but et à ses options", 30, 800)
    texte(t, 30, 84, "Cas fictif : une plateforme d'analyses envoie un devis à Ana, chercheuse.", 19, 500)
    axe_devis(t, 60, 1050, 290, 20)
    boite(t, 30, 440, 1070, 500, "sable", w=2.2)
    texte(t, 50, 478, "Ana demande : « Qu'est-ce qui est compris ? » Le stockage, elle l'a déjà : il sort du devis.", 19, 600)
    bande(t, 30, 520, 1070, 618, "gris")
    texte(t, 50, 556, "Dans la version maladroite du cas, répondre dans le cadre du devis finit à 36 000.", 21, 700)
    texte(t, 50, 596, "Galinsky et Mussweiler, 2001 : trois expériences. Preuve B.", 17, 500)
    return t


def devis_haute():
    W, H = 600, 1060
    t = Toile(W, H, seed=82)
    lignes(t, 24, 50, ["Face au premier chiffre :", "revenir à son but", "et à ses options"], 32, 800)
    lignes(t, 24, 180, ["Cas fictif : une plateforme", "d'analyses envoie un devis à Ana."], 21, 500)
    axe_devis(t, 40, 560, 440, 21, haute=True)
    boite(t, 24, 640, 576, 760, "sable", w=2.2)
    lignes(t, 44, 676, ["Ana demande ce qui est compris.", "Le stockage, elle l'a déjà :", "il sort du devis."], 21, 600)
    bande(t, 24, 790, 576, 1040, "gris")
    lignes(t, 44, 828, ["Version maladroite du cas :", "répondre dans le cadre", "du devis finit à 36 000."], 22, 700)
    lignes(t, 44, 960, ["Galinsky et Mussweiler, 2001.", "Trois expériences. Preuve B."], 20, 500)
    return t


DESC_DEVIS = ("Cas fictif. Sur un axe des prix, le devis d'une plateforme d'analyses : 40 000 euros. Une flèche revient vers "
              "les repères d'Ana : son but, 25 000 euros, et une autre plateforme, 30 000 euros. Ana demande ce qui est compris ; "
              "le stockage, qu'elle a déjà, sort du devis. Accord à 28 000 euros. Dans la version maladroite du cas, répondre dans le "
              "cadre du devis finit à 36 000 euros.")


# ------------------------------------------------------------------ fiche 11 : qui parle, qui décide

def piece_role(t, x0, y0, x1, y1, titre, couleur, role, qui, taille):
    boite(t, x0, y0, x1, y1, "gris", w=2.4)
    texte(t, x0 + 20, y0 + 36, titre, taille * 0.9, 700)
    boite(t, x0 + 20, y0 + 56, x1 - 20, y0 + 56 + taille * 3.4, couleur, w=2.4)
    texte(t, x0 + 40, y0 + 56 + taille * 1.45, role, taille * 1.1, 800)
    texte(t, x0 + 40, y0 + 56 + taille * 2.75, qui, taille, 600)


def roles_large():
    W, H = 1100, 660
    t = Toile(W, H, seed=91)
    texte(t, 30, 50, "Une personne parle, une autre décide", 30, 800)
    texte(t, 30, 84, "Cas fictif aux urgences : un patient exige de sortir tout de suite.", 19, 500)
    piece_role(t, 30, 120, 500, 420, "Dans la pièce, avec le patient", "ciel", "Parle", "l'interne", 21)
    bulle(t, 50, 270, 480, 380, "sable", "gauche")
    lignes(t, 72, 310, ["« Je dois en parler", "avant de vous répondre. »"], 20, 700)
    piece_role(t, 600, 120, 1070, 420, "Hors de la pièce", "sauge", "Décide", "la psychiatre de garde", 21)
    lignes(t, 620, 300, ["Elle voit le patient,", "puis explique sa décision."], 20, 600)
    # flèches aller et retour
    t.trait([(510, 210), (588, 210)], w=3, lisse=False)
    t.trait([(574, 200), (590, 210), (574, 220)], w=3, lisse=False)
    t.trait([(588, 330), (510, 330)], w=3, lisse=False)
    t.trait([(524, 320), (508, 330), (524, 340)], w=3, lisse=False)
    lignes(t, 549, 164, ["la", "question"], 17, 600, "middle")
    lignes(t, 549, 362, ["la", "décision"], 17, 600, "middle")
    bande(t, 30, 470, 1070, 636, "gris")
    lignes(t, 50, 508, ["La pression ne pèse plus sur une seule personne.",
                        "Devoir consulter quelqu'un donne du temps, et ce temps calme."], 21, 700)
    texte(t, 50, 612, "Nelson, 2009 : une pratique des équipes de négociation de crise. Avis de praticiens, preuve D.", 17, 500)
    return t


def roles_haute():
    W, H = 600, 1240
    t = Toile(W, H, seed=92)
    lignes(t, 24, 50, ["Une personne parle,", "une autre décide"], 32, 800)
    lignes(t, 24, 140, ["Cas fictif aux urgences : un patient", "exige de sortir tout de suite."], 21, 500)
    piece_role(t, 24, 190, 576, 500, "Dans la pièce, avec le patient", "ciel", "Parle", "l'interne", 22)
    bulle(t, 44, 346, 556, 456, "sable", "gauche")
    lignes(t, 66, 386, ["« Je dois en parler", "avant de vous répondre. »"], 22, 700)
    t.trait([(300, 530), (300, 600)], w=3, lisse=False)
    t.trait([(290, 586), (300, 602), (310, 586)], w=3, lisse=False)
    piece_role(t, 24, 620, 576, 860, "Hors de la pièce", "sauge", "Décide", "la psychiatre de garde", 22)
    lignes(t, 44, 800, ["Elle voit le patient,", "puis explique sa décision."], 21, 600)
    bande(t, 24, 900, 576, 1216, "gris")
    lignes(t, 44, 940, ["La pression ne pèse plus sur", "une seule personne. Devoir", "consulter quelqu'un donne", "du temps, et ce temps calme."], 22, 700)
    lignes(t, 44, 1110, ["Nelson, 2009. Pratique des", "équipes de crise. Preuve D."], 20, 500)
    return t


DESC_ROLES = ("Cas fictif aux urgences : un patient exige de sortir tout de suite. Dans la pièce, l'interne parle et dit : "
              "« Je dois en parler avant de vous répondre. » Hors de la pièce, la psychiatre de garde décide : elle voit le patient, "
              "puis explique sa décision. La pression ne pèse plus sur une seule personne ; devoir consulter quelqu'un donne du temps.")


# ------------------------------------------------------------------ fiche 12 : la confiance après un mensonge

def courbes_confiance(t, x0, y0, larg, haut, taille):
    """Deux courbes schématiques : erreur seule, erreur cachée par un mensonge."""
    X = lambda u: x0 + u * larg  # noqa: E731
    Y = lambda v: y0 + haut - v * haut  # noqa: E731
    # axes
    t.trait([(X(0), Y(0)), (X(0), Y(1.05))], w=3, lisse=False)
    t.trait([(X(0), Y(0)), (X(1.02), Y(0))], w=3, lisse=False)
    t.trait([(X(1.02) - 14, Y(0) - 10), (X(1.02) + 2, Y(0)), (X(1.02) - 14, Y(0) + 10)], w=3, lisse=False)
    texte(t, X(0), Y(1.05) - 14, "confiance", taille * 0.9, 700)
    texte(t, X(1.02), Y(0) + 36, "le temps", taille * 0.9, 600, "end")
    # niveau de départ, en pointillé
    u = 0.0
    while u < 1.0:
        t.trait([(X(u), Y(0.82)), (X(min(u + 0.02, 1.0)), Y(0.82))], w=1.8, lisse=False)
        u += 0.04
    texte(t, X(0.02), Y(0.82) - 12, "niveau de départ", taille * 0.8, 600)
    # moments
    for u, nom in ((0.2, "l'écart"), (0.36, "la promesse"), (0.36, "")):
        if nom:
            t.trait([(X(u), Y(0.02)), (X(u), Y(0.95))], w=1.6, lisse=False)
            texte(t, X(u) + 6, Y(0.98), nom, taille * 0.8, 600)
    texte(t, X(0.7), Y(0.06), "des actes fiables, semaine après semaine", taille * 0.8, 600, "middle")
    # courbe erreur seule (ciel)
    a = [(0, 0.82), (0.06, 0.82), (0.12, 0.82), (0.17, 0.82), (0.19, 0.74), (0.21, 0.52), (0.24, 0.48), (0.3, 0.5), (0.45, 0.64), (0.62, 0.76), (0.8, 0.81), (1.0, 0.82)]
    b = [(0.17, 0.82), (0.19, 0.7), (0.21, 0.36), (0.24, 0.3), (0.3, 0.32), (0.45, 0.42), (0.62, 0.52), (0.8, 0.57), (1.0, 0.59)]
    t.trait([(X(u), Y(v) - 3) for u, v in a], w=5)
    t.trait([(X(u), Y(v)) for u, v in b], w=5)
    # étiquettes au bout des courbes
    t.piece(ellipse(X(1.0), Y(0.82) - 3, 9, 9), "ciel", w=2.2, lisse=False)
    t.piece(ellipse(X(1.0), Y(0.59), 9, 9), "peche", w=2.2, lisse=False)
    return X, Y


def confiance_large():
    W, H = 1100, 660
    t = Toile(W, H, seed=101)
    texte(t, 30, 50, "La confiance après un écart, et après un mensonge", 30, 800)
    texte(t, 30, 84, "Schéma : le sens de l'effet, pas des mesures. Une expérience, 262 personnes.", 19, 500)
    X, Y = courbes_confiance(t, 80, 140, 700, 340, 20)
    boite(t, 820, 170, 1070, 270, "ciel", w=2.4)
    lignes(t, 840, 206, ["Des actes peu fiables :", "la confiance revient."], 19, 700)
    boite(t, 820, 300, 1070, 420, "peche", w=2.4)
    lignes(t, 840, 336, ["Un mensonge en plus :", "elle reste", "plus basse."], 19, 700)
    bande(t, 30, 530, 1070, 640, "gris")
    texte(t, 50, 568, "Même avec une promesse, des excuses et des actes fiables, la confiance trompée ne revient pas en entier.", 19, 700)
    texte(t, 50, 612, "Schweitzer, Hershey et Bradlow, 2006. Preuve C : une seule expérience, en laboratoire.", 17, 500)
    return t


def confiance_haute():
    W, H = 600, 1180
    t = Toile(W, H, seed=102)
    lignes(t, 24, 50, ["La confiance après un écart,", "et après un mensonge"], 30, 800)
    lignes(t, 24, 136, ["Schéma : le sens de l'effet,", "pas des mesures."], 21, 500)
    courbes_confiance(t, 60, 240, 480, 380, 21)
    boite(t, 24, 700, 576, 790, "ciel", w=2.4)
    lignes(t, 44, 736, ["Des actes peu fiables :", "la confiance revient."], 21, 700)
    boite(t, 24, 810, 576, 930, "peche", w=2.4)
    lignes(t, 44, 846, ["Un mensonge en plus :", "elle reste plus basse."], 21, 700)
    bande(t, 24, 960, 576, 1156, "gris")
    lignes(t, 44, 998, ["Même avec une promesse et des", "actes fiables, la confiance trompée", "ne revient pas en entier."], 21, 700)
    lignes(t, 44, 1104, ["Schweitzer et coll., 2006.", "Une expérience. Preuve C."], 20, 500)
    return t


DESC_CONFIANCE = ("Schéma de deux courbes de confiance dans le temps, sans mesures. Après des actes peu fiables, la confiance baisse puis "
                  "remonte avec des actes fiables jusqu'au niveau de départ. Avec un mensonge en plus, elle baisse "
                  "plus et remonte sans revenir au niveau de départ, même après une promesse. Une expérience, 262 personnes.")


# ------------------------------------------------------------------ fiche 13 : l'accord redit et coché

LIGNES_ACCORD = [
    ("Inès", "les nuits du 24 et du 25", "décembre", True),
    ("Malo", "le 31 au soir", "décembre", True),
    ("La cadre", "affiche le planning", "demain, 9 h", True),
    ("?", "la garde du 26", "?", False),
]


def coche(t, cx, cy, ok, r=17):
    t.piece(ellipse(cx, cy, r, r), "sauge" if ok else "peche", w=2.4, lisse=False)
    if ok:
        t.trait([(cx - 8, cy + 1), (cx - 2, cy + 7), (cx + 9, cy - 7)], w=3, lisse=False)
    else:
        texte(t, cx, cy + 8, "?", 22, 800, "middle")


def tableau_accord(t, x0, y0, cols, haut_ligne, taille):
    """Tableau qui, quoi, quand, redit. cols : abscisses des colonnes et largeur totale."""
    xq, xw, xd, xr, x1 = cols
    boite(t, x0, y0, x1, y0 + haut_ligne, "sable", w=2.4)
    for x, nom in ((xq, "Qui"), (xw, "Quoi"), (xd, "Quand"), (xr, "Redit")):
        texte(t, x, y0 + haut_ligne * 0.64, nom, taille, 800)
    for k, (qui, quoi, quand, ok) in enumerate(LIGNES_ACCORD):
        y = y0 + haut_ligne * (k + 1)
        boite(t, x0, y, x1, y + haut_ligne, "gris" if ok else "peche", w=2.0)
        texte(t, xq, y + haut_ligne * 0.62, qui, taille, 700)
        texte(t, xw, y + haut_ligne * 0.62, quoi, taille, 600)
        texte(t, xd, y + haut_ligne * 0.62, quand, taille, 600)
        coche(t, xr + 22, y + haut_ligne * 0.5, ok)


def accord_large():
    W, H = 1100, 640
    t = Toile(W, H, seed=111)
    texte(t, 30, 50, "L'accord, redit et coché avant de partir", 30, 800)
    texte(t, 30, 84, "Cas fictif : une équipe de soins décide du planning des fêtes.", 19, 500)
    tableau_accord(t, 30, 120, (50, 230, 600, 860, 1070), 66, 20)
    texte(t, 1070, 470, "Un point flou : réglé avant de partir.", 19, 700, "end")
    bande(t, 30, 500, 1070, 618, "gris")
    texte(t, 50, 538, "Chaque point dit qui fait quoi, et pour quand. Chacun redit le sien.", 21, 700)
    texte(t, 50, 596, "Talevski et coll., 2020 : faire redire. Gollwitzer et Sheeran, 2006 : plans précis. Extension à la négociation : preuve C.", 17, 500)
    return t


def accord_haute():
    W, H = 600, 1180
    t = Toile(W, H, seed=112)
    lignes(t, 24, 50, ["L'accord, redit et coché", "avant de partir"], 32, 800)
    lignes(t, 24, 140, ["Cas fictif : une équipe de soins", "décide du planning des fêtes."], 21, 500)
    y = 200
    for k, (qui, quoi, quand, ok) in enumerate(LIGNES_ACCORD):
        y0 = y + k * 170
        boite(t, 24, y0, 576, y0 + 150, "gris" if ok else "peche", w=2.2)
        texte(t, 44, y0 + 40, f"Qui : {qui}", 22, 800)
        texte(t, 44, y0 + 78, f"Quoi : {quoi}", 21, 600)
        texte(t, 44, y0 + 114, f"Quand : {quand}", 21, 600)
        coche(t, 530, y0 + 44, ok)
    texte(t, 24, 890, "Un point flou : réglé avant de partir.", 21, 700)
    bande(t, 24, 920, 576, 1156, "gris")
    lignes(t, 44, 958, ["Chaque point dit qui fait quoi,", "et pour quand. Chacun redit", "le sien."], 22, 700)
    lignes(t, 44, 1070, ["Talevski et coll., 2020.", "Gollwitzer et Sheeran, 2006."], 20, 500)
    return t


DESC_ACCORD = ("Cas fictif. Le tableau d'accord du planning des fêtes, en colonnes : qui, quoi, quand, redit. Inès, les nuits "
               "du 24 et du 25 décembre, redit. Malo, le 31 au soir, redit. La cadre affiche le planning demain à 9 h, redit. "
               "La garde du 26 : personne n'est noté, point flou, à régler avant de partir.")


# ------------------------------------------------------------------ fiche 14 : trois questions pour débriefer

QUESTIONS_DEBRIEF = [
    ("1", "Qu'est-ce qui a marché ?", "ciel"),
    ("2", "Qu'est-ce que je change la prochaine fois ?", "jaune"),
    ("3", "Quelle règle je garde ?", "sauge"),
]


def debrief_large():
    W, H = 1100, 620
    t = Toile(W, H, seed=121)
    texte(t, 30, 50, "Trois questions pour débriefer, juste après", 30, 800)
    texte(t, 30, 84, "Quelques minutes, seul ou en équipe, après chaque négociation importante.", 19, 500)
    feuille(t, 30, 120, 700, 450)
    for k, (num, q, coul) in enumerate(QUESTIONS_DEBRIEF):
        y = 182 + k * 92
        t.piece(ellipse(80, y - 8, 24, 24), coul, w=2.4, lisse=False)
        texte(t, 80, y + 1, num, 22, 800, "middle")
        texte(t, 120, y, q, 22, 700)
        t.trait([(120, y + 30), (660, y + 30)], w=1.6, lisse=False)
    boite(t, 770, 160, 1070, 410, "sauge", w=2.4)
    lignes(t, 790, 210, ["En moyenne :", "environ 20 à 25 %", "de mieux après", "un débriefing."], 23, 800)
    lignes(t, 790, 370, ["Seul ou en équipe,", "en médecine et ailleurs."], 18, 600)
    bande(t, 30, 490, 1070, 600, "gris")
    texte(t, 50, 528, "La troisième question garde la leçon pour la prochaine fois.", 21, 700)
    texte(t, 50, 576, "Tannenbaum et Cerasoli, 2013 : 46 échantillons, 2 136 personnes. Tâches de travail, hors négociation.", 17, 500)
    return t


def debrief_haute():
    W, H = 600, 1030
    t = Toile(W, H, seed=122)
    lignes(t, 24, 50, ["Trois questions pour", "débriefer, juste après"], 32, 800)
    lignes(t, 24, 140, ["Quelques minutes, seul ou en équipe,", "après chaque négociation importante."], 21, 500)
    feuille(t, 24, 190, 576, 520)
    for k, (num, q, coul) in enumerate(QUESTIONS_DEBRIEF):
        y = 254 + k * 104
        t.piece(ellipse(70, y - 8, 24, 24), coul, w=2.4, lisse=False)
        texte(t, 70, y + 1, num, 22, 800, "middle")
        mots = q.split(" ")
        if len(q) > 26:
            coupe = len(mots) // 2
            lignes(t, 108, y, [" ".join(mots[:coupe]), " ".join(mots[coupe:])], 22, 700)
        else:
            texte(t, 108, y, q, 22, 700)
    boite(t, 24, 550, 576, 730, "sauge", w=2.4)
    lignes(t, 44, 598, ["En moyenne : environ 20 à 25 %", "de mieux après un débriefing."], 23, 800)
    lignes(t, 44, 688, ["Seul ou en équipe, en médecine", "et ailleurs."], 21, 600)
    bande(t, 24, 760, 576, 1006, "gris")
    lignes(t, 44, 800, ["La troisième question garde", "la leçon pour la prochaine fois."], 22, 700)
    lignes(t, 44, 930, ["Tannenbaum et Cerasoli, 2013.", "46 échantillons, hors négociation."], 20, 500)
    return t


DESC_DEBRIEF = ("Une fiche de débriefing en trois questions, à remplir juste après une négociation importante : qu'est-ce qui a "
                "marché ? Qu'est-ce que je change la prochaine fois ? Quelle règle je garde ? En moyenne, un débriefing améliore "
                "la performance d'environ 20 à 25 %, seul ou en équipe, d'après une méta-analyse de 46 échantillons de tâches de travail.")


def _deux(large, seed, titre, cas, scenes, bande_h, bas):
    """Deux scènes comparées en cases de bande dessinée, puis une bande de conclusion.
    large : version ordinateur et diapositive, les deux scènes côte à côte, chacune en une rangée de cases ;
    sinon version téléphone, les scènes l'une sous l'autre, deux cases par rangée.
    bas(t, x0, x1, y) : écrit la conclusion dans la bande qui commence à y."""
    if large:
        W, x0, x1, y0, taille, ecart = 1600, 30, 1570, 120, 20, 30
        n = [len(sc["repliques"]) for sc in scenes]
        dispo = x1 - x0 - ecart * (len(scenes) - 1)
        bornes, xa = [], x0
        for k in n:
            xb = xa + dispo * k / sum(n)
            bornes.append((xa, xb, k))
            xa = xb + ecart
        # les cases des deux scènes ont la même hauteur : leurs tables sont à la même ligne
        rang = max(bd.mise_en_page(a, b, sc["repliques"], taille, k)["hauts"][0] for (a, b, k), sc in zip(bornes, scenes))
        h = max(bd.hauteur(a, b, sc["repliques"], taille, k, sc["issue"], rang_min=rang) for (a, b, k), sc in zip(bornes, scenes))
        yb = y0 + h + 24
        t = Toile(W, yb + bande_h + 24, seed=seed)
        texte(t, 30, 50, titre, 30, 800)
        texte(t, 30, 84, cas, 19, 500)
        for (a, b, k), sc in zip(bornes, scenes):
            bd.scene(t, a, y0, b, sc["titre"], sc["couleur"], sc["repliques"], sc["issue"], taille, sc["duo"], k, y1=y0 + h, rang_min=rang)
    else:
        W, x0, x1, y0, taille = 600, 24, 576, 190, 22
        hs = [bd.hauteur(x0, x1, sc["repliques"], taille, 2, sc["issue"]) for sc in scenes]
        yb = y0 + sum(hs) + 24 * (len(scenes) - 1) + 24
        t = Toile(W, yb + bande_h + 24, seed=seed)
        lignes(t, 24, 50, titre, 32, 800)
        lignes(t, 24, 140, cas, 21, 500)
        y = y0
        for sc, h in zip(scenes, hs):
            bd.scene(t, x0, y, x1, sc["titre"], sc["couleur"], sc["repliques"], sc["issue"], taille, sc["duo"], 2)
            y += h + 24
    bande(t, x0, yb, x1, yb + bande_h, "gris")
    bas(t, x0, x1, yb)
    return t


# ------------------------------------------------------------------ fiche 15 : deux réunions, la même erreur

RD = 26                       # rayon de tête des deux personnes assises à la table
FENETRE = int(6.5 * RD) + 18  # hauteur de la fenêtre où elles sont assises
DUO = FENETRE + 34            # hauteur ajoutée par la fenêtre et l'espace sous elle


def _pose(visage):
    """Pose assise à la table, d'après le visage d'une réplique : qui parle a la main levée, qui insiste pointe l'index."""
    v = {k: val for k, val in visage.items() if k in ("sourcils", "bouche", "tension")}
    if visage.get("bouche") == "ouverte" or visage.get("sourcils") == "fronces" and visage.get("bouche") != "serree":
        geste = "insiste"
    elif visage.get("bouche") == "parle":
        geste = "parle"
    else:
        geste = "posees"
    return pose_table(geste, regard=abs(visage.get("regard", 0.8)), **v)


def reunion(t, x0, y0, x1, y1, titre, couleur, repliques, issue, taille, duo=None):
    """Une scène en deux temps : les deux personnes assises face à face à une table ronde, corps entiers,
    puis leurs répliques, chaque bulle pointée vers celle ou celui qui parle.
    duo : ((couleur, visage), (couleur, visage)) pour la personne de gauche et celle de droite."""
    boite(t, x0, y0, x1, y1, couleur, w=2.4)
    texte(t, x0 + 20, y0 + 38, titre, taille * 1.05, 800)
    y = y0 + 64
    tetes = None
    if duo:
        wy0, wy1 = y0 + 56, y0 + 56 + FENETRE
        boite(t, x0 + 20, wy0, x1 - 20, wy1, None, w=2.0)
        sol = wy1 - 12
        t.trait([(x0 + 34, sol), (x1 - 34, sol)], w=1.6, lisse=False, tremble=0.3)
        (cg, vg), (cd, vd) = duo
        tetes = scene_table(t, (x0 + x1) / 2, sol, RD, dict(couleur=cg, pose=_pose(vg)),
                            dict(couleur=cd, pose=_pose(vd), carrure=1.06), w=2.0)
        y = wy1 + 34
    for k, (qui, mots, coul) in enumerate(repliques):
        h = 42 + 27 * len(mots)
        cote = "gauche" if k % 2 == 0 else "droite"
        xa, xb = (x0 + 20, x1 - 60) if cote == "gauche" else (x0 + 60, x1 - 20)
        if tetes:
            bulle(t, xa, y, xb, y + h, coul, "haut-" + cote, r=16, w=2.2, px=tetes[cote][0])
        else:
            bulle(t, xa, y, xb, y + h, coul, cote, r=16, w=2.2)
        texte(t, xa + 16, y + 26, qui, taille * 0.85, 800)
        lignes(t, xa + 16, y + 26 + taille * 1.15, mots, taille, 600)
        y += h + 40
    lignes(t, x0 + 20, y1 - 26 - (len(issue) - 1) * taille * 1.22, issue, taille, 700)


# Visages : celui qui parle, celui qui écoute, dans une scène tendue ou apaisée.
TENDU_PARLE = dict(regard=0.8, bouche="ouverte", sourcils="fronces", inclinaison=-4)
TENDU_ECOUTE = dict(regard=0.8, bouche="serree", sourcils="fronces", tension=True)
FERME = dict(regard=0.6, bouche="serree", sourcils="inquiets", inclinaison=-6)
CALME_PARLE = dict(regard=0.8, bouche="parle", sourcils="hauts", inclinaison=5)
CALME_ECOUTE = dict(regard=0.8, bouche="sourire", sourcils="calmes", inclinaison=-4)


GAUCHE = [("Le médecin", ["« Des questions ? Non ? »"], "sable"), ("Inès", ["…"], "gris")]
DROITE = [("Le médecin", ["« Inès, qu'est-ce que", "je ne vois pas ? »"], "sable"),
          ("Inès", ["« La dose du lit 4", "m'inquiète. »"], "ciel"),
          ("Le médecin", ["« Merci de le dire.", "Vérifions. »"], "sable")]


def _reunions(large):
    scenes = [dict(titre="« Des questions ? » en partant", couleur="gris", repliques=GAUCHE, issue=["Le doute reste tu.", "La dose est donnée."],
                   duo=(("sable", dict(regard=0.3, bouche="parle", sourcils="calmes")), ("ciel", FERME))),
              dict(titre="Une question nominative, un merci" if large else "Une question, un merci", couleur="sauge", repliques=DROITE,
                   issue=["La dose est corrigée."], duo=(("sable", CALME_PARLE), ("ciel", dict(CALME_PARLE, sourcils="inquiets"))))]
    if large:
        def bas(t, x, x1, y):
            texte(t, x + 20, y + 34, "Inviter et remercier : ce que fait un responsable inclusif.", 21, 700)
            texte(t, x + 20, y + 64, "Nembhard et Edmondson, 2006 : 23 services de réanimation néonatale. Corrélations, preuve C.", 17, 500)
        return _deux(True, 131, "Deux réunions, la même erreur possible",
                     "Cas fictif : à la visite du matin, Inès a un doute sur une dose.", scenes, 80, bas)

    def bas(t, x, x1, y):
        lignes(t, x + 20, y + 38, ["Inviter et remercier : ce que fait", "un responsable inclusif."], 22, 700)
        lignes(t, x + 20, y + 126, ["Nembhard et Edmondson, 2006.", "Corrélations, preuve C."], 20, 500)
    return _deux(False, 132, ["Deux réunions,", "la même erreur possible"],
                 ["Cas fictif : à la visite du matin,", "Inès a un doute sur une dose."], scenes, 206, bas)


def reunions_large():
    return _reunions(True)


def reunions_haute():
    return _reunions(False)


DESC_REUNIONS = ("Cas fictif, deux réunions côte à côte. À gauche, le médecin demande « Des questions ? Non ? » en partant ; "
                 "Inès se tait, la dose est donnée. À droite, il demande : « Inès, qu'est-ce que je ne vois pas ? » Inès répond : "
                 "« La dose du lit 4 m'inquiète. » Il répond : « Merci de le dire. Vérifions. » La dose est corrigée.")


# ------------------------------------------------------------------ fiche 16 : deux retours sur le même oubli

GAUCHE_R = [("La cheffe", ["« Tu es vraiment", "désorganisée. »"], "sable"), ("Rose", ["« J'ai trop de patients ! »"], "gris")]
DROITE_R = [("La cheffe", ["« La date du suivi manque", "dans trois dossiers. Je sais que", "tu peux y arriver. Qu'est-ce", "qui t'en empêche ? »"], "sable"),
            ("Rose", ["« Je ne trouve pas", "les créneaux. »"], "ciel"),
            ("La cheffe", ["« Je te montre", "l'agenda partagé. »"], "sable")]


def tiers(t, x0, y, larg, taille):
    """Barre des résultats : plus d'un tiers montrent une baisse."""
    boite(t, x0, y, x0 + larg, y + 28, "sauge", w=2.2)
    boite(t, x0, y, x0 + larg * 0.34, y + 28, "peche", w=2.2)
    texte(t, x0, y + 28 + taille * 1.3, "Plus d'un tiers : baisse", taille, 700)
    texte(t, x0 + larg, y + 28 + taille * 1.3, "Les autres : pas de baisse", taille, 500, "end")


def _retours(large):
    scenes = [dict(titre="Sur la personne", couleur="gris", repliques=GAUCHE_R, issue=["Rose se défend.", "L'oubli continue."],
                   duo=(("sable", TENDU_PARLE), ("ciel", TENDU_ECOUTE))),
              dict(titre="Sur le travail, avec confiance", couleur="sauge", repliques=DROITE_R,
                   issue=["Les dossiers suivants", "sont complets."], duo=(("sable", CALME_PARLE), ("ciel", CALME_ECOUTE)))]
    if large:
        def bas(t, x, x1, y):
            texte(t, x + 20, y + 36, "Un retour peut nuire. Sur 607 résultats étudiés :", 21, 700)
            tiers(t, x + 20, y + 58, x1 - x - 40, 18)
            texte(t, x + 20, y + 158, "Selon les auteurs, un retour qui vise la personne aide le moins.", 19, 600)
            texte(t, x + 20, y + 190, "Kluger et DeNisi, 1996 : méta-analyse, surtout en laboratoire. Yeager et coll., 2014 : collégiens.", 17, 500)
        return _deux(True, 141, "Deux retours sur le même oubli",
                     "Cas fictif : la date du suivi manque dans trois dossiers de Rose, interne.", scenes, 210, bas)

    def bas(t, x, x1, y):
        lignes(t, x + 20, y + 38, ["Un retour peut nuire.", "Sur 607 résultats étudiés :"], 22, 700)
        boite(t, x + 20, y + 92, x + 532, y + 120, "sauge", w=2.2)
        boite(t, x + 20, y + 92, x + 20 + 512 * 0.34, y + 120, "peche", w=2.2)
        lignes(t, x + 20, y + 156, ["Plus d'un tiers : baisse.", "Les autres : pas de baisse."], 20, 700)
        lignes(t, x + 20, y + 232, ["Kluger et DeNisi, 1996.", "Yeager et coll., 2014 : collégiens."], 20, 500)
    return _deux(False, 142, ["Deux retours", "sur le même oubli"],
                 ["Cas fictif : la date du suivi manque", "dans trois dossiers de Rose, interne."], scenes, 296, bas)


def retours_large():
    return _retours(True)


def retours_haute():
    return _retours(False)


DESC_RETOURS = ("Cas fictif, deux retours sur le même oubli : la date du suivi manque dans trois dossiers de Rose, interne. "
                "À gauche, sur la personne : « Tu es vraiment désorganisée. » Rose se défend, l'oubli continue. "
                "À droite, sur le travail, avec confiance : « La date du suivi manque dans trois dossiers. Je sais que tu peux y arriver. Qu'est-ce qui t'en empêche ? » "
                "Rose explique qu'elle ne trouve pas les créneaux, la cheffe lui montre l'agenda, les dossiers suivants sont complets. "
                "En bas : sur 607 résultats étudiés, plus d'un tiers des retours font baisser la performance.")


# ------------------------------------------------------------------ fiche 17 : ce que chacun est seul à savoir

SEULS = [("Malo seul sait :", ["Il dort mal depuis", "deux nuits."], "ciel"),
         ("Inès seule sait :", ["Il sera seul tout", "le week-end."], "peche"),
         ("Rose seule sait :", ["Une prise de sang", "est prévue lundi."], "sable")]


def seuls(t, x0, y0, larg, haut, gap, taille, colonne=False):
    for k, (qui, info, coul) in enumerate(SEULS):
        if colonne:
            xa, ya = x0, y0 + k * (haut + gap)
        else:
            xa, ya = x0 + k * (larg + gap), y0
        boite(t, xa, ya, xa + larg, ya + haut, coul, w=2.2)
        texte(t, xa + 18, ya + taille * 1.5, qui, taille, 800)
        lignes(t, xa + 18, ya + taille * 2.9, info, taille, 600)


def profil_large():
    W, H = 1100, 860
    t = Toile(W, H, seed=151)
    texte(t, 30, 50, "Ce que chacun est seul à savoir", 30, 800)
    texte(t, 30, 84, "Cas fictif : au staff, le patient du lit 7 peut-il sortir samedi ?", 19, 500)
    bande(t, 30, 110, 1070, 170, "sauge")
    texte(t, 50, 148, "Ce que tous savent : il va mieux, et il veut sortir.", 21, 700)
    seuls(t, 30, 196, 330, 120, 25, 20)
    boite(t, 30, 350, 530, 620, "gris", w=2.4)
    texte(t, 50, 390, "Discussion libre", 21, 800)
    lignes(t, 50, 436, ["La discussion tourne autour", "de ce que tous savent.", "Les trois faits restent tus."], 20, 600)
    lignes(t, 50, 568, ["Décision : sortie samedi."], 20, 800)
    boite(t, 570, 350, 1070, 620, "sauge", w=2.4)
    texte(t, 590, 390, "Avis écrits, puis une question", 21, 800)
    lignes(t, 590, 436, ["« Qu'est-ce que toi seul sais ? »", "Les trois faits sortent."], 20, 600)
    lignes(t, 590, 544, ["Proposition au patient : sortie", "mardi, après la prise de sang."], 20, 800)
    bande(t, 30, 650, 1070, 840, "gris")
    lignes(t, 50, 690, ["Quand l'information est répartie entre les membres, les groupes trouvent",
                        "huit fois moins souvent la bonne solution que s'ils avaient tout."], 21, 700)
    texte(t, 50, 784, "Partager ce que chacun est seul à savoir va avec de meilleures décisions.", 19, 600)
    texte(t, 50, 818, "Lu et coll., 2012 : méta-analyse de 65 études expérimentales.", 17, 500)
    return t


def profil_haute():
    W, H = 600, 1560
    t = Toile(W, H, seed=152)
    lignes(t, 24, 50, ["Ce que chacun", "est seul à savoir"], 32, 800)
    lignes(t, 24, 140, ["Cas fictif : au staff, le patient", "du lit 7 peut-il sortir samedi ?"], 21, 500)
    bande(t, 24, 180, 576, 270, "sauge")
    lignes(t, 44, 216, ["Ce que tous savent : il va mieux,", "et il veut sortir."], 21, 700)
    seuls(t, 24, 296, 552, 116, 16, 21, colonne=True)
    boite(t, 24, 690, 576, 900, "gris", w=2.4)
    texte(t, 44, 730, "Discussion libre", 22, 800)
    lignes(t, 44, 774, ["La discussion tourne autour", "de ce que tous savent."], 21, 600)
    texte(t, 44, 870, "Décision : sortie samedi.", 21, 800)
    boite(t, 24, 924, 576, 1170, "sauge", w=2.4)
    texte(t, 44, 964, "Avis écrits, puis une question", 22, 800)
    lignes(t, 44, 1008, ["« Qu'est-ce que toi seul sais ? »", "Les trois faits sortent."], 21, 600)
    lignes(t, 44, 1110, ["Proposition au patient : sortie", "mardi, après la prise de sang."], 21, 800)
    bande(t, 24, 1196, 576, 1536, "gris")
    lignes(t, 44, 1236, ["Quand l'information est répartie,", "les groupes trouvent huit fois",
                         "moins souvent la bonne solution", "que s'ils avaient tout."], 22, 700)
    lignes(t, 44, 1386, ["Partager ce que chacun est seul", "à savoir va avec de meilleures", "décisions."], 21, 600)
    lignes(t, 44, 1488, ["Lu et coll., 2012 : 65 études", "expérimentales."], 20, 500)
    return t


DESC_PROFIL = ("Cas fictif : au staff, le patient du lit 7 peut-il sortir samedi ? Tous savent qu'il va mieux et qu'il veut sortir. "
               "Malo seul sait qu'il dort mal depuis deux nuits. Inès seule sait qu'il sera seul tout le week-end. "
               "Rose seule sait qu'une prise de sang est prévue lundi. En discussion libre, la discussion tourne autour de ce que tous "
               "savent, et la sortie est décidée pour samedi. Avec des avis écrits, puis la question « Qu'est-ce que toi seul sais ? », "
               "les trois faits sortent : l'équipe propose au patient une sortie mardi, après la prise de sang. Quand l'information "
               "est répartie, les groupes trouvent huit fois moins souvent la bonne solution que s'ils avaient tout, d'après "
               "une méta-analyse de 65 études.")


# ------------------------------------------------------------------ fiche 18 : un appel de nuit en quatre phrases

SAED = [("S", "Situation :", ["Le patient du lit 12 crie. Il dit", "qu'il ne supporte plus son traitement."]),
        ("A", "Antécédents :", ["Il a arrêté son traitement", "il y a trois jours."]),
        ("E", "Évaluation :", ["Il n'est pas violent,", "mais il veut partir."]),
        ("D", "Demande :", ["Peux-tu venir dans", "les vingt minutes ?"])]

CRITERES = [(8, "sauge", "nettement améliorés"), (11, "ciel", "améliorés, sans calcul"),
            (6, None, "sans changement"), (1, "peche", "moins bon")]


def criteres(t, x0, y0, cote, gap, par_ligne, taille, legende_x, legende_y, inter):
    k = 0
    for n, coul, _ in CRITERES:
        for _ in range(n):
            col, lig = k % par_ligne, k // par_ligne
            x, y = x0 + col * (cote + gap), y0 + lig * (cote + gap)
            boite(t, x, y, x + cote, y + cote, coul, w=1.8)
            k += 1
    for j, (n, coul, nom) in enumerate(CRITERES):
        y = legende_y + j * inter
        boite(t, legende_x, y - taille * 0.8, legende_x + taille, y + taille * 0.2, coul, w=1.6)
        texte(t, legende_x + taille * 1.5, y, f"{n} {nom}", taille, 600)


def appel_large():
    W, H = 1100, 960
    t = Toile(W, H, seed=161)
    texte(t, 30, 50, "Un appel de nuit, en quatre phrases", 30, 800)
    texte(t, 30, 84, "Cas fictif : Malo, infirmier de nuit, appelle Rose, interne de garde.", 19, 500)
    boite(t, 30, 120, 450, 600, "gris", w=2.4)
    texte(t, 50, 160, "Sans ordre", 21, 800)
    bulle(t, 50, 190, 430, 360, "sable", "gauche", r=16, w=2.2)
    texte(t, 66, 218, "Malo", 17, 800)
    lignes(t, 66, 248, ["« Allô, c'est Malo…", "Le patient de la 12 ne va pas", "bien. Il est bizarre. Je ne", "sais pas trop… »"], 20, 600)
    lignes(t, 50, 520, ["Rose pose dix questions.", "Elle arrive une heure plus tard."], 20, 700)
    boite(t, 490, 120, 1070, 600, "sauge", w=2.4)
    texte(t, 510, 160, "En quatre phrases", 21, 800)
    for k, (lettre, titre, mots) in enumerate(SAED):
        y = 210 + k * 88
        t.piece(ellipse(530, y + 8, 22, 22), "sable", w=2.2, lisse=False)
        texte(t, 530, y + 16, lettre, 21, 800, "middle")
        texte(t, 570, y + 2, titre, 19, 800)
        lignes(t, 730, y + 2, mots, 19, 600)
    texte(t, 510, 572, "Rose arrive en quinze minutes, avec ce qu'il faut.", 20, 700)
    bande(t, 30, 630, 1070, 940, "gris")
    texte(t, 50, 668, "Ce que montrent 11 études sur cette méthode : 26 critères mesurés pour les patients", 20, 700)
    criteres(t, 50, 700, 30, 8, 13, 18, 620, 716, 32)
    texte(t, 50, 862, "Preuve modérée, surtout pour les appels d'infirmier à médecin.", 19, 600)
    texte(t, 50, 912, "Müller et coll., 2018 : revue de 11 études. Haute Autorité de santé, 2014 : guide SAED.", 17, 500)
    return t


def appel_haute():
    W, H = 600, 1850
    t = Toile(W, H, seed=162)
    lignes(t, 24, 50, ["Un appel de nuit,", "en quatre phrases"], 32, 800)
    lignes(t, 24, 140, ["Cas fictif : Malo, infirmier de nuit,", "appelle Rose, interne de garde."], 21, 500)
    boite(t, 24, 190, 576, 560, "gris", w=2.4)
    texte(t, 44, 230, "Sans ordre", 22, 800)
    bulle(t, 44, 258, 556, 420, "sable", "gauche", r=16, w=2.2)
    texte(t, 60, 288, "Malo", 18, 800)
    lignes(t, 60, 320, ["« Allô, c'est Malo… Le patient", "de la 12 ne va pas bien. Il est", "bizarre. Je ne sais pas trop… »"], 21, 600)
    lignes(t, 44, 500, ["Rose pose dix questions.", "Elle arrive une heure plus tard."], 21, 700)
    boite(t, 24, 590, 576, 1170, "sauge", w=2.4)
    texte(t, 44, 630, "En quatre phrases", 22, 800)
    for k, (lettre, titre, mots) in enumerate(SAED):
        y = 676 + k * 112
        t.piece(ellipse(62, y + 8, 22, 22), "sable", w=2.2, lisse=False)
        texte(t, 62, y + 16, lettre, 21, 800, "middle")
        texte(t, 100, y + 2, titre, 21, 800)
        lignes(t, 100, y + 30, mots, 21, 600)
    lignes(t, 44, 1118, ["Rose arrive en quinze minutes,", "avec ce qu'il faut."], 21, 700)
    bande(t, 24, 1200, 576, 1826, "gris")
    lignes(t, 44, 1240, ["11 études sur cette méthode :", "26 critères mesurés pour les patients."], 21, 700)
    criteres(t, 44, 1300, 30, 8, 13, 20, 44, 1442, 36)
    lignes(t, 44, 1622, ["Preuve modérée, surtout pour", "les appels d'infirmier à médecin."], 21, 600)
    lignes(t, 44, 1726, ["Müller et coll., 2018.", "Haute Autorité de santé, 2014."], 20, 500)
    return t


DESC_APPEL = ("Cas fictif : Malo, infirmier de nuit, appelle Rose, interne de garde. Sans ordre : « Allô, c'est Malo… Le patient de la 12 "
              "ne va pas bien. Il est bizarre. Je ne sais pas trop… » Rose pose dix questions et arrive une heure plus tard. "
              "En quatre phrases : Situation, le patient du lit 12 crie, et dit qu'il ne supporte plus son traitement. Antécédents, il l'a arrêté "
              "il y a trois jours. Évaluation, il n'est pas violent mais veut partir. Demande, peux-tu venir dans les vingt minutes ? "
              "Rose arrive en quinze minutes. En bas : 11 études sur cette méthode ont mesuré 26 critères pour les patients : "
              "8 nettement améliorés, 11 améliorés sans calcul pour le vérifier, 6 sans changement, 1 moins bon. Preuve modérée.")


# ------------------------------------------------------------------ fiche 19 : un refus de traitement, deux réponses

GAUCHE_P = [("La psychiatre", ["« Vous devez le prendre,", "sinon vous rechuterez. »"], "sable"),
            ("Le patient", ["« Je ne le prendrai pas. »"], "gris")]
DROITE_P = [("La psychiatre", ["« Qu'est-ce qui vous gêne", "dans ce traitement ? »"], "sable"),
            ("Le patient", ["« J'ai pris dix kilos. »"], "ciel"),
            ("La psychiatre", ["« Et qu'est-ce qui compte", "pour vous, en ce moment ? »"], "sable"),
            ("Le patient", ["« Garder mon travail. »"], "ciel")]


def _refus(large):
    scenes = [dict(titre="Convaincre", couleur="gris", repliques=GAUCHE_P, issue=["Le patient défend son refus.", "Il ne revient pas."],
                   duo=(("sable", TENDU_PARLE), ("ciel", FERME))),
              dict(titre="Chercher ses raisons à lui", couleur="sauge", repliques=DROITE_P,
                   issue=["Ils comparent trois options.", "Le patient choisit."],
                   duo=(("sable", CALME_PARLE), ("ciel", CALME_ECOUTE)))]
    if large:
        def bas(t, x, x1, y):
            texte(t, x + 20, y + 38, "En médecine, 48 essais : un avantage modeste de l'entretien motivationnel.", 21, 700)
            texte(t, x + 20, y + 74, "Les gestes contraires vont avec plus de paroles qui défendent l'habitude : un lien faible.", 19, 600)
            texte(t, x + 20, y + 112, "Lundahl et coll., 2013 : 48 essais randomisés. Magill et coll., 2018 : 36 études.", 17, 500)
        return _deux(True, 171, "Un refus de traitement, deux réponses",
                     "Cas fictif : un patient veut arrêter un traitement qui le fait grossir.", scenes, 136, bas)

    def bas(t, x, x1, y):
        lignes(t, x + 20, y + 40, ["En médecine, 48 essais :", "un avantage modeste."], 22, 700)
        lignes(t, x + 20, y + 138, ["Les gestes contraires vont avec", "plus de paroles qui défendent", "l'habitude : un lien faible."], 21, 600)
        lignes(t, x + 20, y + 270, ["Lundahl et coll., 2013.", "Magill et coll., 2018."], 20, 500)
    return _deux(False, 172, ["Un refus de traitement,", "deux réponses"],
                 ["Cas fictif : un patient veut arrêter", "un traitement qui le fait grossir."], scenes, 326, bas)


def refus_large():
    return _refus(True)


def refus_haute():
    return _refus(False)


DESC_REFUS = ("Cas fictif : un patient veut arrêter un traitement qui le fait grossir. À gauche, convaincre : « Vous devez le prendre, "
              "sinon vous rechuterez. » Le patient : « Je ne le prendrai pas. » Il défend son refus, et ne revient pas. À droite, chercher "
              "ses raisons à lui : « Qu'est-ce qui vous gêne dans ce traitement ? » « J'ai pris dix kilos. » « Et qu'est-ce qui compte pour "
              "vous, en ce moment ? » « Garder mon travail. » Ils comparent trois options, et le patient choisit. En bas : en médecine, "
              "48 essais montrent un avantage modeste de l'entretien motivationnel. Les gestes contraires à cette approche vont avec "
              "plus de paroles qui défendent l'habitude : un lien faible.")


# ------------------------------------------------------------------ fiche 20 : le même désaccord, deux entrées

GAUCHE_F = [("Jo", ["« Tu ne fais jamais rien", "dans cette maison. »"], "sable"),
            ("Alix", ["« Et toi, tu crois que", "tu fais tout ? »"], "gris")]
DROITE_F = [("Jo", ["« Je suis épuisé ce soir.", "J'aimerais partager", "le rangement avec toi. »"], "sable"),
            ("Alix", ["« D'accord. Je fais la", "cuisine, tu fais le linge ? »"], "ciel")]


def _entree(large):
    scenes = [dict(titre="Une attaque", couleur="gris", repliques=GAUCHE_F, issue=["La dispute monte.", "Rien n'est rangé."],
                   duo=(("sable", TENDU_PARLE), ("ciel", TENDU_ECOUTE))),
              dict(titre="Un fait, un ressenti, une demande", couleur="sauge", repliques=DROITE_F,
                   issue=["Le partage est fait", "en cinq minutes."],
                   duo=(("sable", dict(CALME_PARLE, sourcils="inquiets")), ("ciel", CALME_ECOUTE)))]
    if large:
        def bas(t, x, x1, y):
            lignes(t, x + 20, y + 38, ["Chez 124 jeunes couples, le climat des trois premières minutes",
                                       "d'une dispute allait avec le devenir du couple, six ans plus tard."], 21, 700)
            lignes(t, x + 20, y + 106, ["Une corrélation, sans preuve de cause. Ces prédictions n'avaient pas été vérifiées",
                                        "sur d'autres couples. Un repère, jamais un verdict."], 19, 600)
            texte(t, x + 20, y + 182, "Carrère et Gottman, 1999 : 124 couples. Heyman et Slep, 2001 : la vérification sur d'autres couples.", 17, 500)
        return _deux(True, 181, "Le même désaccord, deux façons de commencer",
                     "Cas fictif : Jo et Alix, un soir, devant la maison en désordre.", scenes, 204, bas)

    def bas(t, x, x1, y):
        lignes(t, x + 20, y + 40, ["Chez 124 jeunes couples, le climat", "des trois premières minutes", "d'une dispute allait avec le devenir",
                                   "du couple, six ans plus tard."], 22, 700)
        lignes(t, x + 20, y + 192, ["Une corrélation, sans preuve", "de cause. Ces prédictions n'avaient", "pas été vérifiées sur d'autres",
                                    "couples. Un repère,", "jamais un verdict."], 21, 600)
        lignes(t, x + 20, y + 400, ["Carrère et Gottman, 1999.", "Heyman et Slep, 2001."], 20, 500)
    return _deux(False, 182, ["Le même désaccord,", "deux façons de commencer"],
                 ["Cas fictif : Jo et Alix, un soir,", "devant la maison en désordre."], scenes, 486, bas)


def entree_large():
    return _entree(True)


def entree_haute():
    return _entree(False)


DESC_ENTREE = ("Cas fictif : Jo et Alix, un soir, devant la maison en désordre. À gauche, une attaque : « Tu ne fais jamais rien dans "
               "cette maison. » Alix : « Et toi, tu crois que tu fais tout ? » La dispute monte, rien n'est rangé. À droite, un fait, un "
               "ressenti, une demande : « Je suis épuisé ce soir. J'aimerais partager le rangement avec toi. » Alix : « D'accord. Je fais "
               "la cuisine, tu fais le linge ? » Le partage est fait en cinq minutes. En bas : chez 124 jeunes couples, le climat des "
               "trois premières minutes d'une dispute allait avec le devenir du couple six ans plus tard. Une corrélation. Ces "
               "prédictions n'avaient pas été vérifiées sur d'autres couples. Un repère, jamais un verdict.")


# ------------------------------------------------------------------ fiche 21 : les questions du premier mois

QUESTIONS_ASSOCIES = [("Les parts", "Qui a combien ? Acquises sur combien de temps ?"),
                      ("Les rôles", "Qui décide quoi ? Qui tranche un désaccord ?"),
                      ("Le temps", "Combien de jours par semaine, pour chacun ?"),
                      ("L'argent", "Qui est payé, combien, à partir de quand ?"),
                      ("Le départ", "Si quelqu'un part : ses parts, ses tâches, le délai ?")]


def associes_large():
    W, H = 1100, 820
    t = Toile(W, H, seed=191)
    texte(t, 30, 50, "Cinq questions à régler par écrit, le premier mois", 30, 800)
    texte(t, 30, 84, "Entre associés, avant le premier client ou la première levée de fonds.", 19, 500)
    feuille(t, 30, 116, 1070, 560)
    for k, (titre, q) in enumerate(QUESTIONS_ASSOCIES):
        y = 172 + k * 78
        t.piece(ellipse(84, y - 8, 22, 22), "sable", w=2.2, lisse=False)
        texte(t, 84, y + 1, str(k + 1), 20, 800, "middle")
        texte(t, 124, y, titre, 22, 800)
        texte(t, 300, y, q, 21, 600)
        t.trait([(124, y + 28), (1030, y + 28)], w=1.4, lisse=False)
    bande(t, 30, 590, 1070, 800, "gris")
    lignes(t, 50, 628, ["Dans une base d'environ 4 000 jeunes entreprises, 73 équipes sur 100",
                        "partagent les parts dès le premier mois. 33 sur 100, à parts égales."], 21, 700)
    lignes(t, 50, 714, ["Avec des parts égales, l'entreprise est estimée moins cher à sa première levée de fonds.",
                        "D'autres différences entre équipes semblent l'expliquer : pas de cause démontrée."], 19, 600)
    texte(t, 50, 784, "Wasserman, 2012 : données de la Harvard Business School. Hellmann et Wasserman, 2017.", 17, 500)
    return t


def associes_haute():
    W, H = 600, 1330
    t = Toile(W, H, seed=192)
    lignes(t, 24, 50, ["Cinq questions à régler", "par écrit, le premier mois"], 32, 800)
    lignes(t, 24, 140, ["Entre associés, avant le premier", "client ou la première levée de fonds."], 21, 500)
    feuille(t, 24, 190, 576, 860)
    for k, (titre, q) in enumerate(QUESTIONS_ASSOCIES):
        y = 248 + k * 124
        t.piece(ellipse(66, y - 8, 22, 22), "sable", w=2.2, lisse=False)
        texte(t, 66, y + 1, str(k + 1), 20, 800, "middle")
        texte(t, 104, y, titre, 22, 800)
        mots = q.split(" ")
        coupe = len(mots) // 2
        lignes(t, 104, y + 32, [" ".join(mots[:coupe]), " ".join(mots[coupe:])], 20, 600)
    bande(t, 24, 890, 576, 1306, "gris")
    lignes(t, 44, 930, ["Environ 4 000 jeunes entreprises :", "73 équipes sur 100 partagent", "les parts dès le premier mois.",
                        "33 sur 100, à parts égales."], 22, 700)
    lignes(t, 44, 1110, ["À parts égales, l'entreprise est", "estimée moins cher à sa première", "levée de fonds. D'autres écarts",
                         "entre équipes semblent l'expliquer."], 21, 600)
    lignes(t, 44, 1236, ["Wasserman, 2012.", "Hellmann et Wasserman, 2017."], 20, 500)
    return t


DESC_ASSOCIES = ("Cinq questions à régler par écrit entre associés, le premier mois. Les parts : qui a combien, acquises sur combien de "
                 "temps ? Les rôles : qui décide quoi, qui tranche un désaccord ? Le temps : combien de jours par semaine pour chacun ? "
                 "L'argent : qui est payé, combien, à partir de quand ? Le départ : si quelqu'un part, que deviennent ses parts, ses "
                 "tâches, et dans quel délai ? En bas : dans une base d'environ 4 000 jeunes entreprises, 73 équipes sur 100 partagent "
                 "les parts dès le premier mois, 33 sur 100 à parts égales. À parts égales, l'entreprise est estimée moins cher à sa première levée de fonds, sans cause démontrée.")


# ------------------------------------------------------------------ fiche 22 : les moyennes diffèrent, les personnes se recoupent

import math  # noqa: E402

PERSONNES_A = [0.12, 0.2, 0.27, 0.33, 0.38, 0.44, 0.5, 0.57, 0.66]
PERSONNES_B = [0.3, 0.38, 0.45, 0.5, 0.55, 0.6, 0.66, 0.73, 0.82]


def carre(cx, cy, r):
    return [(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r), (cx - r, cy + r), (cx - r, cy - r)]


def marque(t, forme, cx, cy, coul):
    """Personne du groupe A : un rond. Du groupe B : un carré. La forme distingue, pas seulement la couleur."""
    pts = ellipse(cx, cy, 11, 11) if forme == "rond" else carre(cx, cy, 10)
    t.piece(pts, coul, w=1.8, lisse=False)


def cloches(t, x0, x1, y_base, haut, taille):
    larg = x1 - x0
    def courbe(m, sd):
        pts = []
        for k in range(61):
            u = k / 60
            pts.append((x0 + u * larg, y_base - haut * math.exp(-((u - m) ** 2) / (2 * sd * sd))))
        return pts
    for m, coul in ((0.4, "ciel"), (0.58, "peche")):
        c = courbe(m, 0.13)
        t.piece(c + [(x1, y_base), (x0, y_base)], coul, w=2.2, lisse=False, masque=False, encre=False)
    for m in (0.4, 0.58):
        t.trait(courbe(m, 0.13), w=2.4, lisse=False)
    t.trait([(x0, y_base), (x1, y_base)], w=2.4, lisse=False)
    for m in (0.4, 0.58):
        x = x0 + m * larg
        t.trait([(x, y_base - haut - 6), (x, y_base + 6)], w=1.8, lisse=False)
    for liste, coul, dy, forme in ((PERSONNES_A, "ciel", 30, "rond"), (PERSONNES_B, "peche", 60, "carre")):
        for u in liste:
            marque(t, forme, x0 + u * larg, y_base + dy, coul)
    texte(t, x0 + 0.4 * larg, y_base - haut - 16, "Moyenne A", taille, 700, "end")
    texte(t, x0 + 0.58 * larg, y_base - haut - 16, "Moyenne B", taille, 700, "start")
    yl = y_base + 112
    for k, (coul, nom, forme) in enumerate((("ciel", "Une personne du groupe A", "rond"), ("peche", "Une personne du groupe B", "carre"))):
        y = yl + k * taille * 1.6
        marque(t, forme, x0 + 11, y - taille * 0.35, coul)
        texte(t, x0 + 32, y, nom, taille, 600)
    texte(t, x1, yl, "plus direct →", taille, 600, "end")


def cultures_large():
    W, H = 1100, 800
    t = Toile(W, H, seed=201)
    texte(t, 30, 50, "Les moyennes diffèrent, les personnes se recoupent", 30, 800)
    texte(t, 30, 84, "Schéma : une valeur, par exemple dire les choses directement, dans deux groupes.", 19, 500)
    cloches(t, 60, 760, 380, 210, 19)
    boite(t, 800, 150, 1070, 420, "sable", w=2.2)
    lignes(t, 820, 200, ["Les deux groupes", "ont des moyennes", "différentes."], 20, 700)
    lignes(t, 820, 310, ["Mais beaucoup", "de personnes", "se ressemblent."], 20, 700)
    bande(t, 30, 580, 1070, 780, "gris")
    lignes(t, 50, 618, ["Dans 598 études, les valeurs d'une personne prédisent faiblement",
                        "ce qu'elle fait. Un cadre culturel est une hypothèse à vérifier."], 21, 700)
    lignes(t, 50, 704, ["Les modèles de stratégie prédisent les gains communs en Occident, pas en Asie",
                        "de l'Est, du Sud, ni au Moyen-Orient. Cette méta-analyse n'a aucun échantillon africain."], 19, 600)
    texte(t, 50, 762, "Schéma, sans mesure. Taras et coll., 2010. Brett et coll., 2021.", 17, 500)
    return t


def cultures_haute():
    W, H = 600, 1380
    t = Toile(W, H, seed=202)
    lignes(t, 24, 50, ["Les moyennes diffèrent,", "les personnes se recoupent"], 32, 800)
    lignes(t, 24, 140, ["Schéma : une valeur, par exemple dire", "les choses directement, dans deux groupes."], 21, 500)
    cloches(t, 30, 570, 450, 210, 20)
    boite(t, 24, 650, 576, 790, "sable", w=2.2)
    lignes(t, 44, 698, ["Les moyennes sont différentes.", "Mais beaucoup de personnes se ressemblent."], 21, 700)
    bande(t, 24, 820, 576, 1356, "gris")
    lignes(t, 44, 860, ["Dans 598 études, les valeurs d'une", "personne prédisent faiblement ce", "qu'elle fait : une hypothèse",
                        "à vérifier."], 22, 700)
    lignes(t, 44, 1030, ["Les modèles de stratégie vérifiés", "en Occident ne le sont pas en Asie,", "ni au Moyen-Orient.",
                         "Aucun échantillon africain."], 21, 600)
    lignes(t, 44, 1256, ["Schéma, sans mesure.", "Taras, 2010. Brett, 2021."], 20, 500)
    return t


DESC_CULTURES = ("Schéma sans mesure : deux courbes en cloche sur une valeur comme dire les choses directement. Une courbe bleu "
                 "clair pour le groupe A, dont les personnes sont des ronds. Une courbe orangé clair pour le groupe B, dont les personnes "
                 "sont des carrés. Les moyennes des deux groupes sont différentes, mais les courbes se chevauchent largement, et les ronds "
                 "et les carrés se mélangent. En bas : dans 598 études, les valeurs culturelles d'une personne prédisent faiblement ce qu'elle fait. "
                 "Les modèles de stratégie prédisent les gains communs en Occident, pas en Asie de l'Est, du Sud, ni au Moyen-Orient. "
                 "Cette méta-analyse n'a aucun échantillon africain.")


# ------------------------------------------------------------------ fiche 23 : Munich 1972 et Cuba 1962, point par point

LIGNES_CAS = [("Qui parle, qui décide ?", ["Les mêmes responsables parlent", "et décident."], ["Un comité délibère. Robert Kennedy,", "frère du président, porte un message."]),
              ("Que veut l'autre ?", ["Des prisonniers, un avion. Et ses", "chefs : un succès de propagande."], ["Deux lettres. Réponse surtout à la", "première, sans la Turquie."]),
              ("Sans accord, quel plan ?", ["Ni plan de crise, ni négociateur", "formé. Des forces mal préparées."], ["Une « quarantaine » navale :", "le mot blocus supposait la guerre."]),
              ("Quelle issue ?", ["Un départ promis : une ruse,", "sans les moyens de la mener."], ["Retrait contre non-invasion. Et une", "assurance orale sur la Turquie."]),
              ("Et après ?", ["Questions sans réponse. En 2022,", "le président demande pardon."], ["Une ligne directe entre", "Washington et Moscou."])]


def cas_large():
    W, H = 1100, 900
    t = Toile(W, H, seed=211)
    texte(t, 30, 50, "Munich 1972 et Cuba 1962, point par point", 30, 800)
    texte(t, 30, 84, "Deux crises, les mêmes questions. Un cas historique illustre : il ne prouve pas.", 19, 500)
    x_q, x_m, x_c = 30, 360, 720
    boite(t, x_m, 112, x_m + 350, 160, "peche", w=2.2)
    texte(t, x_m + 175, 145, "Munich, septembre 1972", 21, 800, "middle")
    boite(t, x_c, 112, x_c + 350, 160, "sauge", w=2.2)
    texte(t, x_c + 175, 145, "Cuba, octobre 1962", 21, 800, "middle")
    for k, (q, m, c) in enumerate(LIGNES_CAS):
        y = 200 + k * 108
        texte(t, x_q, y + 22, q, 20, 800)
        lignes(t, x_m + 12, y + 22, m, 19, 600)
        lignes(t, x_c + 12, y + 22, c, 19, 600)
        t.trait([(30, y + 78), (1070, y + 78)], w=1.4, lisse=False)
    bande(t, 30, 760, 1070, 880, "gris")
    lignes(t, 50, 796, ["Cuba a aussi eu de la chance, et un secret gardé des années. Ces cas illustrent, sans prouver."], 20, 700)
    texte(t, 50, 858, "Oberloskamp, Riegler, 2022. Gouvernement fédéral allemand, 2022. Welch et Blight, 1987. Kennedy, 1962. Hershberg, 1995.", 16.5, 500)
    return t


def cas_haute():
    W, H = 600, 2060
    t = Toile(W, H, seed=212)
    lignes(t, 24, 50, ["Munich 1972 et Cuba 1962,", "point par point"], 32, 800)
    lignes(t, 24, 140, ["Deux crises, les mêmes questions.", "Un cas historique illustre : il ne prouve pas."], 21, 500)
    y = 200
    for q, m, c in LIGNES_CAS:
        texte(t, 24, y + 8, q, 22, 800)
        boite(t, 24, y + 26, 576, y + 120, "peche", w=2.0)
        texte(t, 40, y + 54, "Munich", 20, 800)
        lignes(t, 140, y + 54, m, 20, 600)
        boite(t, 24, y + 134, 576, y + 228, "sauge", w=2.0)
        texte(t, 40, y + 162, "Cuba", 20, 800)
        lignes(t, 140, y + 162, c, 20, 600)
        y += 270
    bande(t, 24, y + 10, 576, y + 230, "gris")
    lignes(t, 44, y + 52, ["Cuba a aussi eu de la chance,", "et un secret gardé des années.", "Ces cas illustrent, sans prouver."], 22, 700)
    lignes(t, 44, y + 172, ["Oberloskamp, Riegler, 2022.", "Welch et Blight, 1987."], 20, 500)
    return t


DESC_CAS = ("Tableau, Munich en septembre 1972 et Cuba en octobre 1962, les mêmes cinq questions. Qui parle, qui décide ? Munich : "
            "les mêmes responsables parlent et décident. Cuba : un comité délibère, Robert Kennedy, frère du président, porte un message. "
            "Que veut l'autre ? Munich : des prisonniers, un avion, et pour ses chefs un succès de propagande. Cuba : deux lettres, réponse surtout "
            "à la première, la seconde ajoutait la Turquie. Sans accord, quel plan ? Munich : ni plan de crise, ni négociateur formé, des "
            "forces mal préparées. Cuba : une quarantaine navale, le mot blocus supposait la guerre. Quelle issue ? Munich : un départ "
            "promis, une ruse sans les moyens de la mener. Cuba : retrait contre non-invasion, et une assurance orale sur la Turquie. "
            "Et après ? Munich : des questions restées longtemps sans réponse, en 2022 le président demande pardon. Cuba : une ligne directe entre "
            "Washington et Moscou. En bas : Cuba a aussi eu de la chance, et un secret gardé des années. Ces cas illustrent, sans prouver.")


# ------------------------------------------------------------------ ouverture de la négociation : la frise de Munich

FRISE = [("5 sept., vers 4 h", ["Huit membres", "de Septembre noir", "entrent dans le", "village olympique."],
          "Avant", ["Ni plan de crise,", "ni négociateur", "formé."]),
         ("Le même jour", ["Deux membres de", "l'équipe d'Israël", "sont tués. Neuf sont", "pris en otages."],
          "Ceux qui comptent", ["Police de Bavière.", "L'armée ne peut", "pas intervenir."]),
         ("Les demandes", ["Plus de 200", "prisonniers, puis", "un avion. Les", "échéances reculent."],
          "Pendant", ["Les mêmes", "responsables parlent", "et décident."]),
         ("Fürstenfeldbruck", ["Les neuf otages", "sont tués, avec", "un policier et cinq", "ravisseurs."],
          "Conclure", ["Un départ promis :", "une ruse, sans les", "moyens de la mener."]),
         ("En 2022", ["Pardon du président", "allemand. Une", "commission", "d'historiens."],
          "Après", ["Des questions", "restées longtemps", "sans réponse."])]


def frise_large():
    W, H = 1200, 770
    t = Toile(W, H, seed=231)
    texte(t, 30, 50, "Munich, septembre 1972 : une prise d'otages", 30, 800)
    texte(t, 30, 84, "Cinq moments, et ce que les historiens relèvent à chaque étape.", 19, 500)
    pas, x0 = 228, 30
    t.trait([(x0 + 20, 178), (x0 + 4 * pas + 200, 178)], w=2.8, lisse=False)
    for k, (date, evt, etape, releve) in enumerate(FRISE):
        x = x0 + k * pas
        cx = x + 105
        texte(t, cx, 150, date, 19, 800, "middle")
        t.piece(ellipse(cx, 178, 10, 10), "peche", w=2.2, lisse=False)
        boite(t, x, 206, x + 210, 340, None, w=2.0)
        lignes(t, x + 14, 240, evt, 18, 600)
        boite(t, x, 362, x + 210, 500, "lavande", w=2.0)
        texte(t, x + 14, 394, etape, 18, 800)
        lignes(t, x + 14, 428, releve, 18, 600)
    texte(t, 30, 540, "En violet : ce que les historiens relèvent, étape par étape du cycle.", 18, 600)
    bande(t, 30, 566, 1170, 748, "gris")
    lignes(t, 50, 604, ["En mémoire des onze membres de l'équipe olympique d'Israël, et du policier tué."], 21, 700)
    lignes(t, 50, 646, ["Ces manques reviennent dans les fiches du cycle, avec Cuba 1962 en regard.",
                        "Un cas historique illustre : il ne prouve pas."], 19, 600)
    texte(t, 50, 726, "Oberloskamp, Riegler, 2022. Agence fédérale d'éducation civique, 2022. Gouvernement fédéral allemand, 2022. Wolff, 2002.", 15.5, 500)
    return t


def frise_haute():
    W, H = 600, 1960
    t = Toile(W, H, seed=232)
    lignes(t, 24, 50, ["Munich, septembre 1972 :", "une prise d'otages"], 32, 800)
    lignes(t, 24, 140, ["Cinq moments, et ce que les historiens", "relèvent à chaque étape."], 21, 500)
    y0, pas = 210, 272
    t.trait([(46, y0 + 6), (46, y0 + 4 * pas + 30)], w=2.8, lisse=False)
    for k, (date, evt, etape, releve) in enumerate(FRISE):
        y = y0 + k * pas
        t.piece(ellipse(46, y + 6, 11, 11), "peche", w=2.2, lisse=False)
        texte(t, 76, y + 14, date, 22, 800)
        boite(t, 76, y + 32, 576, y + 118, None, w=2.0)
        lignes(t, 92, y + 66, [" ".join(evt[:2]), " ".join(evt[2:])], 20, 600)
        boite(t, 76, y + 130, 576, y + 246, "lavande", w=2.0)
        texte(t, 92, y + 162, etape, 20, 800)
        lignes(t, 92, y + 196, [" ".join(releve[:2]), " ".join(releve[2:])] if len(releve) > 2 else [" ".join(releve)], 20, 600)
    yb = y0 + 5 * pas
    lignes(t, 24, yb + 10, ["En violet : ce que relèvent", "les historiens, étape par étape."], 20, 600)
    bande(t, 24, yb + 70, 576, yb + 360, "gris")
    lignes(t, 44, yb + 110, ["En mémoire des onze membres", "de l'équipe olympique d'Israël,", "et du policier tué."], 22, 700)
    lignes(t, 44, yb + 214, ["Un cas historique illustre :", "il ne prouve pas."], 21, 600)
    lignes(t, 44, yb + 304, ["Oberloskamp, Riegler, 2022.", "Gouvernement fédéral allemand, 2022."], 18, 500)
    return t


DESC_FRISE = ("Frise, Munich, septembre 1972, une prise d'otages, en cinq moments. Le 5 septembre, vers 4 h, huit membres de Septembre "
              "noir entrent dans le village olympique. Le même jour, deux membres de l'équipe d'Israël sont tués, neuf sont pris en "
              "otages. Les ravisseurs réclament plus de 200 prisonniers, puis un avion, et les échéances reculent. À la base de "
              "Fürstenfeldbruck, les neuf otages sont tués, avec un policier et cinq ravisseurs. En 2022, le président allemand "
              "demande pardon, et une commission d'historiens est annoncée. Sous chaque moment, ce que les historiens relèvent. Avant : "
              "ni plan de crise, ni négociateur formé. Ceux qui comptent : la police relevait de la Bavière, l'armée ne pouvait pas "
              "intervenir. Pendant : les mêmes responsables parlent et décident. Conclure : un départ promis, une ruse sans les moyens "
              "de la mener. Après : des questions restées longtemps sans réponse. En bas : en mémoire des onze membres de l'équipe olympique "
              "d'Israël, et du policier tué. Un cas historique illustre : il ne prouve pas.")


# ------------------------------------------------------------------ fiche 24 : la carte de cinq lignes

CARTE = [("Avant", "Mon état. Mon but, mon seuil, mon plan sans accord.", "sauge"),
         ("Pendant", "Écouter, faire redire. Agrandir avant de partager.", "ciel"),
         ("Conclure", "Qui fait quoi, pour quand. Redit par l'autre.", "sable"),
         ("Après", "Ce qui a marché, ce que je change. Réparer.", "peche"),
         ("Toujours", "L'accepterais-je contre moi ? Sinon, je renonce.", "lavande")]


CARTE_H = [["Mon état.", "Mon but, mon seuil, mon plan sans accord."],
           ["Écouter, faire redire.", "Agrandir avant de partager."],
           ["Qui fait quoi, pour quand.", "Redit par l'autre."],
           ["Ce qui a marché, ce que je change.", "Réparer."],
           ["L'accepterais-je contre moi ?", "Sinon, je renonce."]]


def carte_large():
    W, H = 1100, 700
    t = Toile(W, H, seed=221)
    texte(t, 30, 50, "La carte de cinq lignes", 30, 800)
    texte(t, 30, 84, "À garder sur soi, et à relire avant une négociation importante.", 19, 500)
    boite(t, 60, 120, 1040, 560, None, w=2.8)
    for k, (titre, ligne, coul) in enumerate(CARTE):
        y = 150 + k * 80
        boite(t, 90, y, 260, y + 56, coul, w=2.0)
        texte(t, 175, y + 37, titre, 22, 800, "middle")
        texte(t, 290, y + 37, ligne, 22, 600)
    bande(t, 30, 590, 1070, 680, "gris")
    texte(t, 50, 628, "Chaque ligne renvoie à une partie du guide : avant, pendant, conclure, après, le filtre éthique.", 19, 600)
    texte(t, 50, 660, "Une carte, sans mesure de son effet : un aide-mémoire.", 17, 500)
    return t


def carte_haute():
    W, H = 600, 1300
    t = Toile(W, H, seed=222)
    lignes(t, 24, 50, ["La carte", "de cinq lignes"], 32, 800)
    lignes(t, 24, 140, ["À garder sur soi, et à relire avant", "une négociation importante."], 21, 500)
    boite(t, 24, 190, 576, 1010, None, w=2.8)
    for k, (titre, ligne, coul) in enumerate(CARTE):
        y = 214 + k * 158
        boite(t, 48, y, 230, y + 50, coul, w=2.0)
        texte(t, 139, y + 34, titre, 22, 800, "middle")
        lignes(t, 48, y + 86, CARTE_H[k], 21, 600)
    bande(t, 24, 1040, 576, 1276, "gris")
    lignes(t, 44, 1080, ["Chaque ligne renvoie à une partie", "du guide : avant, pendant, conclure,", "après, le filtre éthique."], 21, 600)
    lignes(t, 44, 1206, ["Un aide-mémoire, sans mesure", "de son effet."], 20, 500)
    return t


DESC_CARTE = ("La carte de cinq lignes, à garder sur soi. Avant : mon état ; mon but, mon seuil, mon plan sans accord. Pendant : écouter, "
              "faire redire ; agrandir avant de partager. Conclure : qui fait quoi, pour quand, redit par l'autre. Après : ce qui a "
              "marché, ce que je change ; réparer. Toujours : l'accepterais-je contre moi ? Sinon, je renonce. Un aide-mémoire, sans "
              "mesure de son effet.")


if __name__ == "__main__":
    exporter(reperes_large(), "trois-reperes", "Trois repères écrits avant de négocier un salaire", DESC_REPERES)
    exporter(reperes_haute(), "trois-reperes.haut", "Trois repères écrits avant de négocier un salaire", DESC_REPERES)
    exporter(plan_large(), "plan-sans-accord", "Avant de négocier, améliorer son plan sans accord", DESC_PLAN)
    exporter(plan_haute(), "plan-sans-accord.haut", "Avant de négocier, améliorer son plan sans accord", DESC_PLAN)
    exporter(autre_large(), "demande-et-decideurs", "Derrière la demande, un besoin. Derrière celle qui parle, qui décide.", DESC_AUTRE)
    exporter(autre_haute(), "demande-et-decideurs.haut", "Derrière la demande, un besoin. Derrière celle qui parle, qui décide.", DESC_AUTRE)
    exporter(offres_large(), "trois-offres", "Trois offres de même valeur, un choix qui renseigne", DESC_OFFRES)
    exporter(offres_haute(), "trois-offres.haut", "Trois offres de même valeur, un choix qui renseigne", DESC_OFFRES)
    exporter(devis_large(), "face-au-premier-chiffre", "Face au premier chiffre : revenir à son but et à ses options", DESC_DEVIS)
    exporter(devis_haute(), "face-au-premier-chiffre.haut", "Face au premier chiffre : revenir à son but et à ses options", DESC_DEVIS)
    exporter(roles_large(), "qui-parle-qui-decide", "Une personne parle, une autre décide", DESC_ROLES)
    exporter(roles_haute(), "qui-parle-qui-decide.haut", "Une personne parle, une autre décide", DESC_ROLES)
    exporter(confiance_large(), "confiance-mensonge", "La confiance après un écart, et après un mensonge", DESC_CONFIANCE)
    exporter(confiance_haute(), "confiance-mensonge.haut", "La confiance après un écart, et après un mensonge", DESC_CONFIANCE)
    exporter(accord_large(), "accord-coche", "L'accord, redit et coché avant de partir", DESC_ACCORD)
    exporter(accord_haute(), "accord-coche.haut", "L'accord, redit et coché avant de partir", DESC_ACCORD)
    exporter(debrief_large(), "debriefing", "Trois questions pour débriefer, juste après", DESC_DEBRIEF)
    exporter(debrief_haute(), "debriefing.haut", "Trois questions pour débriefer, juste après", DESC_DEBRIEF)
    exporter(reunions_large(), "deux-reunions", "Deux réunions, la même erreur possible", DESC_REUNIONS)
    exporter(reunions_haute(), "deux-reunions.haut", "Deux réunions, la même erreur possible", DESC_REUNIONS)
    exporter(retours_large(), "deux-retours", "Deux retours sur le même oubli", DESC_RETOURS)
    exporter(retours_haute(), "deux-retours.haut", "Deux retours sur le même oubli", DESC_RETOURS)
    exporter(profil_large(), "seul-a-savoir", "Ce que chacun est seul à savoir", DESC_PROFIL)
    exporter(profil_haute(), "seul-a-savoir.haut", "Ce que chacun est seul à savoir", DESC_PROFIL)
    exporter(appel_large(), "appel-saed", "Un appel de nuit, en quatre phrases", DESC_APPEL)
    exporter(appel_haute(), "appel-saed.haut", "Un appel de nuit, en quatre phrases", DESC_APPEL)
    exporter(refus_large(), "refus-traitement", "Un refus de traitement, deux réponses", DESC_REFUS)
    exporter(refus_haute(), "refus-traitement.haut", "Un refus de traitement, deux réponses", DESC_REFUS)
    exporter(entree_large(), "deux-entrees", "Le même désaccord, deux façons de commencer", DESC_ENTREE)
    exporter(entree_haute(), "deux-entrees.haut", "Le même désaccord, deux façons de commencer", DESC_ENTREE)
    exporter(associes_large(), "questions-associes", "Cinq questions à régler par écrit, le premier mois", DESC_ASSOCIES)
    exporter(associes_haute(), "questions-associes.haut", "Cinq questions à régler par écrit, le premier mois", DESC_ASSOCIES)
    exporter(cultures_large(), "moyennes-personnes", "Les moyennes diffèrent, les personnes se recoupent", DESC_CULTURES)
    exporter(cultures_haute(), "moyennes-personnes.haut", "Les moyennes diffèrent, les personnes se recoupent", DESC_CULTURES)
    exporter(frise_large(), "frise-munich", "Munich, septembre 1972 : une prise d'otages", DESC_FRISE)
    exporter(frise_haute(), "frise-munich.haut", "Munich, septembre 1972 : une prise d'otages", DESC_FRISE)
    exporter(cas_large(), "munich-cuba", "Munich 1972 et Cuba 1962, point par point", DESC_CAS)
    exporter(cas_haute(), "munich-cuba.haut", "Munich 1972 et Cuba 1962, point par point", DESC_CAS)
    exporter(carte_large(), "carte-cinq-lignes", "La carte de cinq lignes", DESC_CARTE)
    exporter(carte_haute(), "carte-cinq-lignes.haut", "La carte de cinq lignes", DESC_CARTE)
    print("ok")
