"""Vidéo pas à pas de la fiche 22 « Entre cultures » : un partenariat Lyon, Antananarivo.

Scénario : tools/art/videos/partenariat.md. Outils communs : ecouter_verifier.py, appel_saed.py, a_table.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/partenariat.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/partenariat.py --images 5,20    # images fixes à ces secondes, sans vidéo
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(ICI)
RACINE = os.path.dirname(os.path.dirname(ART))
sys.path.insert(0, ART)
sys.path.insert(0, ICI)

import appel_saed as base  # noqa: E402
from ecouter_verifier import (FORMATS, PAPIER, ToileV, carton, coupe, graine_fixe, largeur, polices, rond,  # noqa: E402
                              sous_titre, texte)
from feutre import ellipse  # noqa: E402
from personnage import Personnage, miroir  # noqa: E402
from a_table import bureau_droit, pose_table  # noqa: E402
from objets import CM, chaise, nuage, tasse  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-partenariat")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "partenariat"

base.ETAPES = [("Avant", "Avant : un courriel, puis le silence"), ("L'appel", "Un appel, d'abord, pour se connaître"),
               ("Procéder", "Demander comment l'autre préfère avancer"), ("Question", "Une question ouverte sur « difficile »"),
               ("Ajuster", "Ajuster la date")]
base.APRES = "Après : l'étude commence en septembre"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"
# Les notes de Kim pendant les appels : (texte, étape à partir de laquelle il est écrit, barré à partir de l'étape)
NOTES = [("Appel avec le Dr Rabe", 1, 99), ("Il consulte son équipe d'abord", 2, 99),
         ("Juin difficile : pourquoi ?", 3, 99), ("Juin : équipe en formation", 4, 99), ("Septembre : début de l'étude", 4, 99)]
COURRIEL = ["À : Dr Rabe", "Objet : étude commune", "Projet joint, 3 pages.", "Réponse avant le 15 juin."]
ANNONCE = ["À : toute l'équipe de Lyon", "Objet : l'étude commune", "Elle démarre en juin."]

SCENES = [
    ("affiche", 3.5, "appel", 0, None, [(0, 3.5, "Un silence | n'est pas un accord.")]),
    ("avant", 10.0, "appel", 0, None, [(0, 3.4, "Kim envoie trois pages | et une date limite."),
                                       (3.4, 6.7, "Pas de réponse. Kim prend | le silence pour un accord."),
                                       (6.7, 10.0, "Elle annonce le projet, | sans l'accord du Dr Rabe.")]),
    ("c1", 2.0, "appel", 1, ("Étape 1", "Un appel, d'abord, pour se connaître"), []),
    ("e1", 6.5, "appel", 1, None, [(0, 3.2, "Un premier appel, | pour se présenter."), (3.2, 6.5, "Parler des patients | des deux services.")]),
    ("c2", 2.0, "appel", 2, ("Étape 2", "Demander comment l'autre préfère avancer"), []),
    ("e2", 6.5, "appel", 2, None, [(0, 3.2, "Demander comment | l'autre préfère avancer."), (3.2, 6.5, "Le Dr Rabe consulte | d'abord son équipe.")]),
    ("c3", 2.0, "appel", 3, ("Étape 3", "Une question ouverte sur « difficile »"), []),
    ("e3", 6.5, "appel", 3, None, [(0, 3.2, "« Difficile » : un refus poli, | ou un vrai problème ?"), (3.2, 6.5, "Une question ouverte | donne la réponse.")]),
    ("c4", 2.0, "appel", 4, ("Étape 4", "Ajuster la date"), []),
    ("e4", 6.5, "appel", 4, None, [(0, 3.2, "C'était un vrai problème | de date."), (3.2, 6.5, "La date change. | Le projet reste.")]),
    ("apres", 6.0, "appel", 5, None, [(0, 3.0, "L'étude commence | en septembre."), (3.0, 6.0, "Les deux équipes | signent ensemble.")]),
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
    kim = dict(sourcils="calmes", bouche="neutre")
    rabe = dict(sourcils="calmes", bouche="neutre")
    bulles, pensee = {}, None
    tel, encart, notes = True, "notes", 0
    if nom == "affiche":
        kim.update(bouche="sourire")
        rabe.update(bouche="sourire")
        notes = 5
    elif nom == "avant":
        tel = False
        if tau < 3.4:
            encart = "courriel"
            kim.update(sourcils="hauts", bouche="sourire")
        elif tau < 6.7:
            encart = "attente"
            kim.update(sourcils="hauts", bouche="neutre")
            pensee = ("rabe", "J'en parle d'abord à mon équipe.")
        else:
            encart = "annonce"
            kim.update(bouche="sourire")
            rabe.update(sourcils="fronces", bouche="serree")
            pensee = ("rabe", "Décidé sans mon équipe ?")
    elif nom in ("c1", "e1"):
        notes = 0 if nom == "c1" else 1
        if nom == "e1":
            if tau < 3.2:
                kim.update(sourcils="hauts", bouche=parle if tau < 2.6 else "sourire")
                bulles["kim"] = "Bonjour. Je voulais d'abord vous présenter mon service."
            else:
                rabe.update(bouche=parle if tau < 5.8 else "sourire")
                bulles["rabe"] = "Avec plaisir. Et parlez-moi de vos patients."
    elif nom in ("c2", "e2"):
        notes = 1 if nom == "c2" or tau < 4.0 else 2
        if nom == "e2":
            if tau < 3.2:
                kim.update(sourcils="hauts", bouche=parle if tau < 2.6 else "neutre")
                bulles["kim"] = "Comment préférez-vous procéder ?"
            else:
                rabe.update(bouche=parle if tau < 5.8 else "neutre")
                bulles["rabe"] = "J'en parle d'abord à mon équipe, à la réunion du mois."
    elif nom in ("c3", "e3"):
        notes = 2 if nom == "c3" or tau < 4.0 else 3
        if nom == "e3":
            if tau < 3.2:
                rabe.update(sourcils="inquiets", bouche=parle if tau < 2.4 else "neutre")
                bulles["rabe"] = "Ce sera difficile en juin."
            else:
                kim.update(sourcils="hauts", bouche=parle if tau < 5.6 else "neutre")
                bulles["kim"] = "Qu'est-ce qui rendrait juin difficile ?"
    elif nom in ("c4", "e4"):
        notes = 3 if nom == "c4" or tau < 2.0 else 5
        if nom == "e4":
            if tau < 3.6:
                rabe.update(bouche=parle if tau < 3.0 else "neutre")
                bulles["rabe"] = "En juin, la moitié de l'équipe part en formation. Septembre irait mieux."
            else:
                kim.update(bouche=parle if tau < 5.6 else "sourire")
                bulles["kim"] = "Alors septembre. Merci de me l'avoir dit."
                rabe.update(bouche="sourire")
    elif nom == "apres":
        notes = 5
        kim.update(bouche="sourire")
        rabe.update(bouche="sourire")
        if tau < 3.0:
            bulles["rabe"] = "Mon équipe est prête pour septembre."
            rabe.update(bouche=parle if tau < 2.4 else "sourire")
    st.update(kim=kim, rabe=rabe, bulles=bulles, pensee=pensee, tel=tel, encart=encart, notes=notes)
    return st


# ====================================================================== dessin

COUL = {"kim": "lavande", "rabe": "sauge"}


def ordinateur(t, x_bord, y_top, prof, R, cote, w):
    """Un ordinateur portable ouvert sur le bureau, vu de profil : la base à plat, l'écran incliné vers l'arrière.
    x_bord : le bord du bureau côté personne ; cote -1 : la personne est à gauche, l'écran face à elle."""
    u = R * CM
    s = -cote
    y = y_top - prof * 0.5
    xb0, xb1 = x_bord + s * 10 * u, x_bord + s * 40 * u
    t.piece([(xb0, y), (xb1, y), (xb1, y - 2 * u), (xb0, y - 2 * u)], "gris", w=w * 0.55, lisse=False)
    # l'écran : 22 cm, incliné de 15 degrés vers l'arrière, charnière au fond
    import math
    a = math.radians(15)
    hx, hy = xb1, y - 2 * u
    ex, ey = hx + s * 22 * u * math.sin(a), hy - 22 * u * math.cos(a)
    e = 1.2 * u
    t.piece([(hx, hy), (ex, ey), (ex - s * e * 1.6, ey), (hx - s * e * 1.6, hy)], "gris", w=w * 0.55, lisse=False)


def assis_au_bureau(t, x, sol, R, couleur, v, cote, w):
    """Assis au bout de son bureau, corps entier, les mains posées sur le bureau, sans téléphone."""
    p = pose_table("posees", regard=0.6, sourcils=v["sourcils"], bouche=v["bouche"])
    p.inclinaison = 4
    if cote > 0:
        p = miroir(p)
    yN = sol - 4.2 * R
    chaise(t, x - cote * 0.1 * R, sol, R, -cote)
    Personnage(t, x, yN, R, couleur, p, tour=-0.55 * cote).dessiner()
    return yN


def encart(t, x0, y0, x1, y1, st, ts, w):
    """Le gros plan, dans un cadre arrondi : l'écran de Kim (courriel, attente, annonce) ou son carnet de notes."""
    kind = st["encart"]
    if kind == "notes":
        t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "sable", w=w * 0.8, lisse=False)
        pas = (y1 - y0 - ts * 0.6) / 5
        with graine_fixe(t, 31):
            for i, (txt, etape, _) in enumerate(NOTES):
                y = y0 + ts * 0.3 + pas * (i + 0.72)
                t.trait([(x0 + 8, y + 5), (x1 - 8, y + 5)], w=0.8, lisse=False, tremble=0.2)
                if st["notes"] > i:
                    l = coupe(txt, ts, x1 - x0 - 22, 500)[0]
                    texte(t, x0 + 11, y, l, ts, 500, couleur=BLEU)
        return
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "gris", w=w * 0.8, lisse=False)
    m = 7
    t.piece([(x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y1 - m), (x0 + m, y1 - m)], "#FFFFFF", w=w * 0.5, lisse=False)
    lignes = COURRIEL if kind in ("courriel", "attente") else ANNONCE
    with graine_fixe(t, 32):
        y = y0 + m + ts * 1.35
        for j, l in enumerate(lignes):
            texte(t, x0 + m + 10, y, l, ts, 700 if j < 2 else 500)
            y += ts * 1.28
        if kind == "attente":
            texte(t, x1 - m - 10, y1 - m - ts * 0.5, "15 juin : pas de réponse", ts, 800, "end", couleur="#9a2f2f")
        if kind == "annonce":
            texte(t, x1 - m - 10, y1 - m - ts * 0.5, "Envoyé", ts, 800, "end", couleur=BLEU)


def plan_appel(t, fmt, st):
    """Écran partagé : Kim à son bureau de Lyon, à gauche ; le Dr Rabe à son bureau d'Antananarivo, à droite.
    Avant, chacun devant son ordinateur ; ensuite, au téléphone. Le gros plan montre l'écran ou les notes de Kim."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    large = fmt.nom == "large"
    if large:
        mid = W / 2
        t.trait([(mid, y0 + 10), (mid, y1 - 10)], w=2.0, lisse=False, tremble=0.4)
        R, sol = 54, 597
        cotes = [("kim", "Lyon", -1, 262, 600, 262 - 1.3 * R, (30, mid - 30)),
                 ("rabe", "Antananarivo", 1, mid + 40, mid + 378, mid + 378 + 1.3 * R, (mid + 30, W - 30))]
        t.trait([(0, sol), (mid - 12, sol)], w=2.4, tremble=0.5)
        t.trait([(mid + 12, sol), (W, sol)], w=2.4, tremble=0.5)
        bas = {"kim": (sol, y0)}
        bas["rabe"] = (sol, y0)
        ts_b = 21
    else:
        mid = (y0 + y1) / 2
        t.trait([(10, mid), (W - 10, mid)], w=2.0, lisse=False, tremble=0.4)
        R = 42
        cotes = [("kim", "Lyon", -1, 150, W - 40, 150 - 1.3 * R, (24, W - 24)),
                 ("rabe", "Antananarivo", 1, 40, W - 150, W - 150 + 1.3 * R, (24, W - 24))]
        bas = {"kim": (mid - 10, y0), "rabe": (y1 - 10, mid)}
        ts_b = 22
    for q, lieu, cote, bx0, bx1, x, zone in cotes:
        sol, ya = bas[q]
        with graine_fixe(t, 13 if q == "kim" else 14):
            texte(t, 30 if (large and cote < 0) or (not large and cote < 0) else W - 30, ya + 34, lieu, 20 if large else 22, 700,
                  "start" if cote < 0 else "end")
        if not large:
            t.trait([(10, sol), (W - 10, sol)], w=2.2, tremble=0.5)
        y_top, prof = bureau_droit(t, bx0, bx1, sol, R)
        u = R * CM
        if q == "kim":
            ordinateur(t, bx0, y_top, prof, R, -1, w)
            tasse(t, bx0 + 0.82 * (bx1 - bx0), y_top - prof * 0.45, R, "sable")
            if large or not st["affiche"]:
                # le gros plan au-dessus du bureau, relié à l'écran ou au carnet par un cône de zoom
                if large:
                    r = (300, 204, 590, 336)
                else:
                    r = (W * 0.40, ya + 100, W - 40, ya + 210)
                ts_e = 17 if large else 15
                if st["encart"] == "notes":
                    cible = (bx0 + 0.55 * (bx1 - bx0), y_top - prof * 0.45)
                    t.piece([(cible[0] - 9 * u, cible[1] - 1.6 * u), (cible[0] + 9 * u, cible[1] - 2.0 * u), (cible[0] + 9 * u, cible[1] + 1 * u),
                             (cible[0] - 9 * u, cible[1] + 1.2 * u)], "sable", w=w * 0.5, lisse=False)
                else:
                    cible = (bx0 + 44 * u, y_top - prof * 0.5 - 13 * u)
                for xc in (r[0] + 14, r[2] - 14):
                    t.trait([(xc, r[3] + 10), cible], w=1.2, lisse=False, tremble=0.2)
                t.piece(rond((r[0] - 10, r[1] - 10, r[2] + 10, r[3] + 10), 14), "#FFFFFF", w=w * 0.7)
                encart(t, r[0], r[1], r[2], r[3], st, ts_e, w)
        else:
            ordinateur(t, bx1, y_top, prof, R, 1, w)
            fx = bx0 + 0.3 * (bx1 - bx0)
            fy = y_top - prof * 0.45
            t.piece([(fx - 12 * u, fy - 2.4 * u), (fx + 12 * u, fy - 2.8 * u), (fx + 12 * u, fy + 1.2 * u), (fx - 12 * u, fy + 1.4 * u)],
                    "#FFFFFF", w=w * 0.5, lisse=False)
        v = st[q]
        if st["tel"]:
            yN = base.assis_au_telephone(t, x, sol, R, COUL[q], v, cote, w)
        else:
            yN = assis_au_bureau(t, x, sol, R, COUL[q], v, cote, w)
        if q in st["bulles"]:
            base.bulle_auto(t, zone[0], zone[1], ya + 56, (x, yN - 2.0 * R), COUL[q], st["bulles"][q], ts_b, w, equilibre=True)
        if st["pensee"] and st["pensee"][0] == q:
            txt = st["pensee"][1]
            lw = largeur(txt, ts_b, 600)
            cx = x - 0.4 * R - lw / 2 if large else W / 2
            cx = min(max(cx, zone[0] + lw / 2 + 40), zone[1] - lw / 2 - 40)
            cy = ya + 110 if large else ya + 90
            nuage(t, cx, cy, lw / 2 + 26, ts_b * 1.3, vers=(x - cx, yN - 1.2 * R - cy), couleur="#FFFFFF", w=2.2)
            with graine_fixe(t, 35):
                texte(t, cx, cy + ts_b * 0.35, txt, ts_b, 600, "middle")


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Un partenariat"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Une étude commune entre Lyon et Antananarivo. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Un partenariat", 56, 800, titre=True)
            texte(t, 36, 144, "Lyon, Antananarivo", 40, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 180, 36 + lw, 224), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 210, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 210, "Cas fictif", 24, 500)


PREUVES_FIN = ["La culture d'un pays prédit faiblement ce que fait une personne : une méta-analyse, niveau A.",
               "Demander comment l'autre préfère avancer : avis de praticiens, niveau D.",
               "La relation avant l'offre : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Un partenariat Lyon, Antananarivo", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Un silence n'est ni un oui ni un non.", 27, 800)
            texte(t, 64, yb + 78, "Une hypothèse culturelle se vérifie par une question ouverte.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Un partenariat", 50, 800, titre=True)
            texte(t, 36, 140, "Lyon, Antananarivo", 36, 800, titre=True)
            ts, y, x = 31, 214, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 14
            yb = y
            lignes = ["Un silence n'est ni", "un oui ni un non."]
            hb = 34 + len(lignes) * 44
            t.piece([(24, yb), (fmt.W - 24, yb), (fmt.W - 24, yb + hb), (24, yb + hb)], "sauge", w=2.2, lisse=False)
            for j, l in enumerate(lignes):
                texte(t, 48, yb + 50 + j * 44, l, 32, 800)
            y = yb + hb + 46
            for l0 in PREUVES_FIN:
                for l in coupe(l0, 27, fmt.W - 72, 600):
                    texte(t, 36, y, l, 27, 600)
                    y += 34
                y += 8
            texte(t, 36, 1250, "Cas fictif", 32, 700)


def dessiner(fmt_nom, st, graine):
    fmt = FORMATS[fmt_nom]
    t = ToileV(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "appel":
        plan_appel(t, fmt, st)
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


def stylo(t, x, y, L, w):
    """Un stylo posé en biais : corps, capuchon, pointe."""
    import math
    a = math.radians(-28)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    e = 0.07 * L

    def P(s, d):
        return (x + ux * s + px * d, y + uy * s + py * d)
    t.piece([P(0, -e), P(0.78 * L, -e), P(0.78 * L, e), P(0, e)], "ciel", w=w * 0.7, lisse=False)
    t.piece([P(0.78 * L, -e), P(L, 0), P(0.78 * L, e)], "#FFFFFF", w=w * 0.7, lisse=False)
    t.piece([P(-0.02 * L, -e * 1.1), P(0.22 * L, -e * 1.1), P(0.22 * L, e * 1.1), P(-0.02 * L, e * 1.1)], "gris", w=w * 0.7, lisse=False)


# ====================================================================== rendu

def _version():
    h = hashlib.md5()
    for f in (os.path.abspath(__file__), os.path.join(ICI, "appel_saed.py"), os.path.join(ICI, "ecouter_verifier.py"),
              os.path.join(ICI, "respirer.py"), os.path.join(ICI, "a_table.py"), *(os.path.join(ART, n) for n in ("feutre.py", "personnage.py", "objets.py"))):
        with open(f, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:10]


VERSION = _version()


def rendre(tache):
    fmt_nom, st, graine, png = tache
    if os.path.exists(png):
        return png
    t = dessiner(fmt_nom, st, graine)
    svg = png[:-4] + ".svg"
    with open(svg, "w") as f:
        f.write(t.svg_image())
    tmp = png[:-4] + ".tmp.png"
    subprocess.run(["rsvg-convert", svg, "-o", tmp], check=True)
    os.replace(tmp, png)
    os.remove(svg)
    return png


def video(fmt_nom, travailleurs=2):
    polices()
    _, total = debuts()
    n = int(round(total * FPS))
    dossier = os.path.join(CACHE, fmt_nom)
    os.makedirs(dossier, exist_ok=True)
    taches, suite = {}, []
    for i in range(n):
        st = etat(i, fmt_nom)
        g = base.graine_de(i)
        cle = hashlib.md5(f"{VERSION}|{fmt_nom}|{g}|{json.dumps(st, sort_keys=True)}".encode()).hexdigest()[:16]
        png = os.path.join(dossier, cle + ".png")
        suite.append(png)
        taches.setdefault(png, (fmt_nom, st, g, png))
    a_faire = [tch for p, tch in taches.items() if not os.path.exists(p)]
    print(f"{fmt_nom} : {n} images, {len(taches)} différentes, {len(a_faire)} à rendre", flush=True)
    with ProcessPoolExecutor(travailleurs) as ex:
        list(ex.map(rendre, a_faire, chunksize=4))
    seq = os.path.join(CACHE, f"seq-{fmt_nom}")
    shutil.rmtree(seq, ignore_errors=True)
    os.makedirs(seq)
    for i, png in enumerate(suite):
        os.link(png, os.path.join(seq, f"{i:05d}.png"))
    os.makedirs(SORTIE, exist_ok=True)
    suffixe = "" if fmt_nom == "large" else "-portrait"
    mp4 = os.path.join(SORTIE, f"{NOM}{suffixe}.mp4")
    tmp = mp4[:-4] + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(seq, "%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-tune", "animation",
                    "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, mp4)
    jpg = os.path.join(SORTIE, f"{NOM}{suffixe}.jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", suite[0], "-q:v", "3", jpg], check=True)
    print(f"  {mp4} ({os.path.getsize(mp4) / 1e6:.1f} Mo), {jpg}", flush=True)


def images(fmt_nom, temps, dossier):
    polices()
    os.makedirs(dossier, exist_ok=True)
    out = []
    for ts in temps:
        i = int(round(ts * FPS))
        png = os.path.join(dossier, f"{fmt_nom}-{ts:05.1f}.png")
        if os.path.exists(png):
            os.remove(png)
        rendre((fmt_nom, etat(i, fmt_nom), base.graine_de(i), png))
        out.append(png)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--format", choices=["large", "portrait", "tous"], default="tous")
    ap.add_argument("--images", help="secondes, séparées par des virgules : images fixes seulement")
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-partenariat-images"))
    a = ap.parse_args()
    fmts = ["large", "portrait"] if a.format == "tous" else [a.format]
    if a.images:
        for f in fmts:
            for p in images(f, [float(x) for x in a.images.split(",")], a.dossier):
                print(p)
    else:
        debut, total = debuts()
        print("Durée", round(total, 2), "s ; début des scènes :", {k_: round(v, 2) for k_, v in debut.items()})
        for f in fmts:
            video(f)
