"""Vidéo pas à pas de la fiche 20 « En famille » : le matin tendu, repris le soir, au calme, en trois temps.

Scénario : tools/art/videos/matin_tendu.md. Outils communs : outils.py, gouache.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/matin_tendu.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/matin_tendu.py --images 5,20    # images fixes à ces secondes, sans vidéo
"""
from __future__ import annotations

import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(ICI), ICI]

import appel_saed as base  # noqa: E402
from outils import (horloge, FORMATS, carton, coupe, graine_fixe, largeur, rond,  # noqa: E402
                              sous_titre, texte)
from feutre import ellipse  # noqa: E402
from gouache import FPS, ToileG, lancer, table_peinte  # noqa: E402
from objets import tasse  # noqa: E402

NOM = "matin-tendu"

base.ETAPES = [("Avant", "Avant : crier sur le moment"), ("Remarquer", "Dire ce que j'ai remarqué"),
               ("Difficile", "Demander ce qui est difficile"), ("Ensemble", "Chercher ensemble comment faire"),
               ("Merci", "Relever ce qui va bien")]
base.APRES = "Après : des matins plus calmes"
ETAPES = base.ETAPES

SCENES = [
    ("affiche", 3.5, "maison", 0, None, [(0, 3.5, "Un matin tendu, | repris le soir, au calme.")]),
    ("avant", 9.5, "maison", 0, None, [(0, 3.2, "Chaque matin, Mia, 8 ans, | est en retard pour l'école."),
                                       (3.2, 6.4, "Alix crie."),
                                       (6.4, 9.5, "Mia pleure. | Le lendemain, même retard.")]),
    ("c1", 2.0, "maison", 1, ("Étape 1", "Dire ce que j'ai remarqué"), []),
    ("e1", 6.0, "maison", 1, None, [(0, 3.0, "Le soir, au calme, | loin du moment tendu."),
                                    (3.0, 6.0, "Un fait, | sans reproche.")]),
    ("c2", 2.0, "maison", 2, ("Étape 2", "Demander ce qui est difficile"), []),
    ("e2", 7.0, "maison", 2, None, [(0, 3.5, "Demander ce qui est | difficile pour elle."),
                                    (3.5, 7.0, "La vraie difficulté apparaît.")]),
    ("c3", 2.0, "maison", 3, ("Étape 3", "Chercher ensemble comment faire"), []),
    ("e3", 7.0, "maison", 3, None, [(0, 3.5, "Chercher une solution | pour les deux."),
                                    (3.5, 7.0, "La solution vient de Mia.")]),
    ("c4", 2.0, "maison", 4, ("Étape 4", "Relever ce qui va bien"), []),
    ("e4", 6.5, "maison", 4, None, [(0, 3.2, "Le lendemain, Mia est prête | à l'heure."),
                                    (3.2, 6.5, "Alix le remarque, | précisément.")]),
    ("apres", 5.5, "maison", 5, None, [(0, 5.5, "En une semaine, | les matins se calment.")]),
    ("fin", 6.5, "fin", 5, None, []),
]


def debuts():
    d, t = {}, 0.0
    for nom, duree, *_ in SCENES:
        d[nom] = t
        t += duree
    return d, t


def etat(i, fmt_nom):
    tau_g = i / FPS
    d, _ = debuts()
    nom = SCENES[-1][0]
    for n, duree, *_ in SCENES:
        if tau_g < d[n] + duree:
            nom = n
            break
    _, duree, plan, etape, carton_, sts = next(s for s in SCENES if s[0] == nom)
    tau = tau_g - d[nom]
    st = dict(plan=plan, etape=etape, carton=carton_, affiche=(nom == "affiche"), sous_titre=None)
    for a, b, txt in sts:
        if a <= tau < b:
            st["sous_titre"] = txt
    parle = "parle" if int(tau * 6) % 2 == 0 else "neutre"
    alix = dict(qui="alix", sourcils="calmes", bouche="neutre")
    mia = dict(qui="mia", sourcils="calmes", bouche="neutre")
    bulles = {}
    moment, heure, cartable, affaires = "soir", (19, 30), "sol", True
    if nom in ("affiche", "apres"):
        moment, heure, cartable, affaires = "matin", (7, 50), "pret", False
        alix.update(bouche="sourire")
        mia.update(bouche="grand_sourire" if nom == "apres" else "sourire")
    elif nom == "avant":
        moment, heure = "matin", (8, 15)
        if tau < 3.2:
            mia.update(sourcils="inquiets", bouche="ondulee")
            alix.update(sourcils="fronces", bouche="serree", tension=True, geste="serrees")
        elif tau < 6.4:
            alix.update(sourcils="fronces", bouche=parle if tau < 5.6 else "serree", tension=True, geste="insiste")
            bulles["alix"] = "Tu le fais exprès ! Demain, tu te débrouilles !"
            mia.update(sourcils="inquiets", bouche="triste")
        else:
            mia.update(sourcils="inquiets", bouche="triste", larmes=True)
            alix.update(sourcils="inquiets", bouche="serree")
    elif nom in ("c1", "e1"):
        if nom == "e1":
            alix.update(sourcils="calmes", bouche=parle if tau < 2.6 else "neutre", geste="propose")
            bulles["alix"] = "J'ai remarqué que les matins sont tendus."
    elif nom in ("c2", "e2"):
        if nom == "e2":
            if tau < 3.3:
                alix.update(sourcils="hauts", bouche=parle if tau < 2.6 else "neutre", geste="propose")
                bulles["alix"] = "Qu'est-ce qui est difficile pour toi, le matin ?"
            else:
                mia.update(sourcils="inquiets", bouche=parle if tau < 5.6 else "neutre", geste="parle")
                bulles["mia"] = "Je cherche mes affaires partout."
    elif nom in ("c3", "e3"):
        if nom == "e3":
            if tau < 3.3:
                alix.update(sourcils="hauts", bouche=parle if tau < 2.8 else "neutre", geste="propose")
                bulles["alix"] = "Comment s'y prendre, pour toi et pour moi ?"
            else:
                mia.update(sourcils="hauts", bouche=parle if tau < 5.4 else "sourire", geste="parle")
                bulles["mia"] = "Je prépare mon cartable le soir !"
                cartable = "pret" if tau > 5.0 else "sol"
                affaires = tau <= 5.0
    elif nom in ("c4", "e4"):
        moment, heure, cartable, affaires = "matin", (7, 50), "pret", False
        mia.update(bouche="sourire")
        if nom == "e4" and tau >= 3.2:
            alix.update(bouche=parle if tau < 5.6 else "sourire", geste="propose")
            bulles["alix"] = "Tu étais prête à l'heure. Merci."
    st.update(alix=alix, mia=mia, bulles=bulles, moment=moment, heure=heure, cartable=cartable, affaires=affaires)
    return st


# ====================================================================== dessin

def cartable_(t, cx, yb, L, w):
    """Un cartable d'écolier, posé sur sa base : poignée, corps, rabat, 2 sangles à boucle, poche de devant."""
    h = 0.80 * L
    x0, x1, y = cx - L / 2, cx + L / 2, yb - h
    corps, rabat, cuir, metal = "#D98A5F", "#C26B45", "#8A4B30", "#E9DFC6"
    t.trait([(cx - 0.16 * L, y + 2), (cx - 0.13 * L, y - 0.13 * L), (cx + 0.13 * L, y - 0.13 * L), (cx + 0.16 * L, y + 2)], w=0.055 * L, couleur=cuir)
    t.piece(rond((x0, y, x1, yb), 0.11 * L), corps, w=w * 0.8)
    t.piece(rond((x0 + 0.13 * L, yb - 0.34 * h, x1 - 0.13 * L, yb - 0.05 * h), 0.05 * L), "#E0996F", w=w * 0.6)
    t.piece(rond((x0 - 0.01 * L, y, x1 + 0.01 * L, y + 0.55 * h), 0.11 * L), rabat, w=w * 0.8)
    t.trait([(x0 + 0.07 * L, y + 0.49 * h), (x1 - 0.07 * L, y + 0.49 * h)], w=w * 0.5, lisse=False, couleur="#DB9A78")
    for sx in (-0.24, 0.24):
        x = cx + sx * L
        t.piece([(x - 0.035 * L, y + 0.05 * h), (x + 0.035 * L, y + 0.05 * h), (x + 0.035 * L, y + 0.70 * h), (x - 0.035 * L, y + 0.70 * h)], cuir, w=w * 0.4, lisse=False)
        t.piece(rond((x - 0.055 * L, y + 0.56 * h, x + 0.055 * L, y + 0.66 * h), 0.015 * L), metal, w=w * 0.5)


def affaires_(t, x0, yb, L, w):
    """Les affaires éparpillées au sol : un cahier ouvert, une trousse, 2 crayons."""
    def au_sol(x, l, p, biais):
        return [(x + biais, yb - p), (x + l + biais, yb - p), (x + l, yb), (x, yb)]
    for k, b in ((0, 0.16), (0.44, 0.10)):                       # les 2 pages du cahier
        t.piece(au_sol(x0 + k * L, 0.44 * L, 0.20 * L, b * L), "#FFFFFF", w=w * 0.6, lisse=False)
        for v in (0.25, 0.5, 0.75):
            t.trait([(x0 + (k + 0.07 + b * v) * L, yb - 0.20 * v * L), (x0 + (k + 0.36 + b * v) * L, yb - 0.20 * v * L)], w=w * 0.35, lisse=False, couleur="#9FB6CC")
    t.piece(rond((x0 + 1.12 * L, yb - 0.17 * L, x0 + 1.66 * L, yb + 0.02 * L), 0.075 * L), "#6FA08C", w=w * 0.6)
    t.trait([(x0 + 1.17 * L, yb - 0.11 * L), (x0 + 1.61 * L, yb - 0.11 * L)], w=w * 0.5, lisse=False, couleur="#DDEBE2")
    for dx, dy, c in ((1.00, 0.10, "#CF6247"), (1.72, 0.02, "#D9992E")):
        t.trait([(x0 + dx * L, yb - dy * L), (x0 + (dx + 0.20) * L, yb - (dy - 0.10) * L)], w=w * 1.6, lisse=False, couleur=c)


def fenetre(t, x0, y0, x1, y1, moment, w):
    """Une fenêtre à 2 battants sur des collines : le soleil bas le matin, la lune et 2 étoiles le soir."""
    L, H, matin = x1 - x0, y1 - y0, moment == "matin"
    ciel, loin, pres, astre = ("#CFE3EE", "#B5CFC0", "#8FB59F", "#F3CF7A") if matin else ("#4F5F8C", "#3F5470", "#33475C", "#F4E8C4")
    t.piece([(x0 - 10, y0 - 10), (x1 + 10, y0 - 10), (x1 + 10, y1 + 10), (x0 - 10, y1 + 10)], "#FBF7EE", w=w * 0.8, lisse=False)
    t.aplat([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], ciel, lisse=False)
    if matin:
        t.aplat(ellipse(x0 + 0.27 * L, y0 + 0.42 * H, 0.085 * L, 0.085 * L, n=32), astre)
    else:
        t.aplat(ellipse(x0 + 0.72 * L, y0 + 0.28 * H, 0.085 * L, 0.085 * L, n=32), astre)
        t.aplat(ellipse(x0 + 0.69 * L, y0 + 0.25 * H, 0.075 * L, 0.075 * L, n=32), ciel)
        for u, v in ((0.22, 0.22), (0.38, 0.45)):
            t.aplat(ellipse(x0 + u * L, y0 + v * H, 0.011 * L, 0.011 * L, n=12), astre)
    for c, h0, h1, h2 in ((loin, 0.66, 0.52, 0.70), (pres, 0.82, 0.78, 0.64)):
        haut = [(x0 + u * L, y0 + (h0 * (1 - u) ** 2 + 2 * h1 * u * (1 - u) + h2 * u * u) * H) for u in [i / 16 for i in range(17)]]
        t.aplat([*haut, (x1, y1), (x0, y1)], c, lisse=False)
    xm = (x0 + x1) / 2
    for bord in ((xm - 5, y0, xm + 5, y1), (x0, y0 + 0.5 * H - 3, x1, y0 + 0.5 * H + 3)):
        t.aplat([(bord[0], bord[1]), (bord[2], bord[1]), (bord[2], bord[3]), (bord[0], bord[3])], "#FBF7EE", lisse=False)
    t.contour([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], w=w * 0.5, lisse=False, couleur="#B8A98F")
    t.piece([(x0 - 20, y1 + 8), (x1 + 20, y1 + 8), (x1 + 16, y1 + 19), (x0 - 16, y1 + 19)], "#F2EBDC", w=w * 0.7, lisse=False)


def scene_maison(t, fmt, st):
    """La cuisine : Alix et Mia assises face à face à la table ronde ; Mia, 8 ans, sur une chaise d'adulte, les pieds en l'air."""
    (y0, y1), W, w, affiche_ = fmt.scene, fmt.W, 3.0, st["affiche"]
    large = fmt.nom == "large"
    if large:
        fenetre(t, 74, y0 + 110, 264, y0 + 268, st["moment"], w)
    elif not affiche_:
        fenetre(t, 46, y0 + 26, 246, y0 + 172, st["moment"], w)
    table_peinte(t, fmt, st["alix"], st["mia"], [({"alix": "gauche", "mia": "droite"}[q], txt) for q, txt in st["bulles"].items()],
                 horloge_=lambda t_, x, y, r: horloge(t_, x, y, r, st["heure"], w), affiche=affiche_, haut_bulles=None if large else y0 + 205,
                 sur_table=(lambda t_, cx, yc, b, R, w_: tasse(t_, cx - 0.3 * R, yc + 0.35 * b, R)) if st["moment"] == "matin" else None)
    # le cartable : par terre, avec les affaires autour, le matin d'avant ; fermé et seul une fois préparé la veille
    yb, L = (592, 112) if large else (y1 - 8, 118)
    if st["affaires"]:
        affaires_(t, 958 if large else 22, yb, 92, w)
    cartable_(t, (1090 if st["cartable"] == "pret" else 1210) if large else W - 74, yb, L, w)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            texte(t, 48, 70, "En famille", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("En famille", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le matin tendu, avec Mia, 8 ans. Cas fictif.", 22, 500)
        else:
            texte(t, 36, 82, "En famille", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 120, 36 + lw, 164), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 150, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 150, "Cas fictif", 24, 500)


PREUVES_FIN = ["Les trois temps : un essai, avec des enfants de 7 à 14 ans qui s'opposent souvent, niveau C.",
               "Relever ce qui va bien : une méta-analyse des programmes pour les parents, niveau A."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "En famille", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Crier sur le moment ajoute de la tension.", 27, 800)
            texte(t, 64, yb + 78, "Au calme, la vraie difficulté apparaît, et la solution vient de l'enfant.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 520 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            cartable_(t, 1130, 330, 120, 2.6)
        else:
            texte(t, 36, 86, "En famille", 50, 800, titre=True)
            ts, y, x = 32, 172, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Crier sur le moment", "ajoute de la tension."]
            hb = 34 + len(lignes) * 44
            t.piece([(24, yb), (fmt.W - 24, yb), (fmt.W - 24, yb + hb), (24, yb + hb)], "sauge", w=2.2, lisse=False)
            for j, l in enumerate(lignes):
                texte(t, 48, yb + 50 + j * 44, l, 32, 800)
            y = yb + hb + 48
            for l0 in PREUVES_FIN:
                for l in coupe(l0, 28, fmt.W - 72, 600):
                    texte(t, 36, y, l, 28, 600)
                    y += 35
                y += 8
            texte(t, 36, 1250, "Cas fictif", 32, 700)


def dessiner(fmt_nom, st, graine):
    fmt = FORMATS[fmt_nom]
    t = ToileG(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "maison":
        scene_maison(t, fmt, st)
    elif plan == "fin":
        carte_fin(t, fmt, st)
    if st.get("carton"):
        carton(t, fmt, *st["carton"])
    if plan != "fin":
        if st.get("affiche"):
            sous_titre(t, fmt, st.get("sous_titre"))
            affiche(t, fmt)
        else:
            base.barre(t, fmt, st["etape"])
            sous_titre(t, fmt, st.get("sous_titre"))
    return t


if __name__ == "__main__":
    lancer(sys.modules[__name__])
