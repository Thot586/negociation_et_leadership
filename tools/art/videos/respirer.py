"""Vidéo pas à pas de la fiche 2 « Le stress » : respirer lentement, avec une longue expiration.

Scénario : tools/art/videos/respirer.md. Les outils communs (toile, textes, cartons, sous-titres, formats)
viennent de ecouter_verifier.py, la vidéo de la fiche 3.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/respirer.py                    # les 2 formats, puis public/videos/
  python3 tools/art/videos/respirer.py --format large     # un seul format
  python3 tools/art/videos/respirer.py --images 5,24.5    # images fixes à ces secondes, sans vidéo
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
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

import ecouter_verifier as ev  # noqa: E402
from ecouter_verifier import (FORMATS, PAPIER, ToileV, carton, coche, coupe, graine_fixe, k, largeur,  # noqa: E402
                              mix, polices, rond, sous_titre, texte)
from feutre import ellipse  # noqa: E402
from personnage import Bras, Jambe, Personnage, Pose  # noqa: E402
from a_table import bureau_droit, pose_table  # noqa: E402
from objets import CM, chaise, tasse  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-respirer")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "respirer"

ETAPES = [("Avant", "Avant : un souffle court"), ("Inspirer", "Inspirer par le nez"),
          ("Encore", "Une petite inspiration en plus"), ("Expirer", "Expirer longtemps par la bouche"),
          ("Recommencer", "Recommencer quelques minutes")]

# ====================================================================== déroulé

# (nom, durée, plan, étape, carton, sous-titres [(début, fin, texte)])
SCENES = [
    ("affiche", 3.5, "rapproche", 0, None, [(0, 3.5, "Respirer lentement, | avec une longue expiration.")]),
    ("avant", 7.5, "large", 0, None, [(0, 3.8, "Camille a une réunion difficile | à 14 h."),
                                      (3.8, 7.5, "Son souffle est court, | ses épaules montent.")]),
    ("c1", 2.0, "rapproche", 1, ("Étape 1", "Inspirer par le nez"), []),
    ("e1", 6.0, "rapproche", 1, None, [(0, 3.3, "Inspirez par le nez, | sans forcer."),
                                       (3.3, 6.0, "Le ventre se gonfle | doucement.")]),
    ("c2", 2.0, "rapproche", 2, ("Étape 2", "Une petite inspiration en plus"), []),
    ("e2", 5.5, "rapproche", 2, None, [(0, 2.8, "Ajoutez une petite inspiration, | par le nez."),
                                       (2.8, 5.5, "Deux inspirations : | c'est le soupir cyclique.")]),
    ("c3", 2.0, "rapproche", 3, ("Étape 3", "Expirer longtemps par la bouche"), []),
    ("e3", 8.5, "rapproche", 3, None, [(0, 3.5, "Soufflez lentement | par la bouche."),
                                       (3.5, 8.5, "L'expiration dure plus longtemps | que l'inspiration.")]),
    ("c4", 2.0, "rapproche", 4, ("Étape 4", "Recommencer quelques minutes"), []),
    ("e4", 19.0, "rapproche", 4, None, [(0, 6.0, "Recommencez, à votre rythme, | sans forcer."),
                                        (6.0, 12.5, "Dans un essai : 5 minutes par jour, | pendant un mois."),
                                        (12.5, 19.0, "En cas de crise de panique, | ne forcez pas.")]),
    ("apres", 7.0, "large", 5, None, [(0, 7.0, "Sur plusieurs séances, la respiration lente | réduit un peu le stress.")]),
    ("fin", 6.5, "fin", 5, None, []),
]


def debuts():
    d, t = {}, 0.0
    for nom, duree, *_ in SCENES:
        d[nom] = t
        t += duree
    return d, t


# ====================================================================== souffle

def cycle(u):
    """Un cycle complet à partir de u = 0 : inspiration 2 s, pause, petite inspiration 0,7 s,
    expiration 6 s, pause. Renvoie (niveau d'air 0..1, phase, compte)."""
    if u < 0:
        return 0.0, None, ""
    if u < 2.0:
        return 0.7 * k(u, 0, 2.0), "nez", f"Inspirer : {1 if u < 1.0 else 2}"
    if u < 2.25:
        return 0.7, None, "Inspirer : 2"
    if u < 2.95:
        return mix(0.7, 1.0, k(u, 2.25, 2.95)), "nez", "Encore un peu"
    if u < 8.95:
        e = (u - 2.95) / 6.0
        return 1.0 - e, "bouche", f"Expirer : {min(6, int(e * 6) + 1)}"
    return 0.0, None, ""


DUREE_CYCLE = 9.45


def souffle_court(tau):
    """Avant : souffle rapide et haut, environ un cycle par seconde et demie."""
    return 0.18 + 0.12 * (0.5 - 0.5 * math.cos(2 * math.pi * tau / 1.5))


def etat(i, fmt_nom):
    tau_g = i / FPS
    d, total = debuts()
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
    # état de Camille : de tendu (0) à apaisé (1)
    calme, air, phase, compte, heure = 1.0, 0.1, None, "", (14, 0)
    if nom == "affiche":
        air = 0.35
    elif nom == "avant":
        calme, heure = 0.0, (13, 55)
        air = souffle_court(tau)
    elif nom in ("c1", "c2", "c3", "c4"):
        calme = {"c1": 0.05, "c2": 0.15, "c3": 0.25, "c4": 0.35}[nom]
        air = 0.0 if nom != "c4" else 0.0
    elif nom == "e1":
        calme = mix(0.05, 0.15, tau / duree)
        u = tau - 0.6
        air, phase, compte = cycle(min(u, 2.0)) if u < 2.0 else (0.7, None, "Inspirer : 2")
        if u < 0:
            air, phase, compte = 0.0, None, ""
    elif nom == "e2":
        calme = mix(0.15, 0.25, tau / duree)
        air, phase, compte = cycle(min(tau - 0.4, 2.95))
        if tau - 0.4 >= 2.95:
            air, phase, compte = 1.0, None, "Encore un peu"
    elif nom == "e3":
        calme = mix(0.25, 0.4, tau / duree)
        u = tau - 0.6
        if u < 0:
            air, phase, compte = 1.0, None, "Encore un peu"
        else:
            air, phase, compte = cycle(2.95 + min(u, 6.0))
            if u >= 6.0:
                air, phase, compte = 0.0, None, "Expirer : 6"
    elif nom == "e4":
        u = tau - 0.2
        n = int(u // DUREE_CYCLE)
        air, phase, compte = cycle(u - n * DUREE_CYCLE) if n < 2 else (0.0, None, "")
        calme = mix(0.4, 1.0, k(tau, 0, 17.0))
    elif nom == "apres":
        calme = 1.0
        air = 0.2 + 0.25 * (0.5 - 0.5 * math.cos(2 * math.pi * tau / 8.0))
    st["camille"] = dict(calme=round(calme, 3), air=round(air, 3), phase=phase,
                         ph=round((tau * 2.2) % 1.0, 2) if phase else 0.0)
    st["compte"] = compte
    st["heure"] = heure
    st["jauge"] = plan == "rapproche" and nom not in ("affiche",)
    return st


# ====================================================================== dessin

def pose_camille(c):
    calme, air, phase = c["calme"], c["air"], c["phase"]
    hy = mix(0.27, 0.46, calme)                  # épaules hautes quand Camille est tendue
    sourcils = "fronces" if calme < 0.2 else ("inquiets" if calme < 0.6 else "calmes")
    if phase == "bouche":
        bouche = "o"
    elif phase == "nez":
        bouche = "neutre"
    else:
        bouche = "serree" if calme < 0.3 else ("neutre" if calme < 0.85 else "sourire")
    # assise de face, le dos contre le dossier, les mains posées sur les cuisses, les pieds à plat
    return Pose(regard=0.0, inclinaison=0.0, epaule_g=(-1.02, hy), epaule_d=(1.02, hy),
                ventre=0.16 * air, yeux="tirets", sourcils=sourcils, bouche=bouche, tension=calme < 0.5,
                hanche_g=(-0.5, 2.15), hanche_d=(0.5, 2.15),
                bras_g=Bras((-1.3, hy + 1.12), (-0.88, 2.42), "posee", angle_main=72, pouce=1),
                bras_d=Bras((1.3, hy + 1.12), (0.88, 2.42), "posee", angle_main=108, pouce=-1),
                jambe_g=Jambe((-0.56, 2.62), (-0.6, 3.92), 0), jambe_d=Jambe((0.56, 2.62), (0.6, 3.92), 0),
                devant=("g", "d"), cuisses_devant=True, taille_main=1.0)


def chaise_face(t, x, sol, R, w):
    """Chaise de réunion vue de face, derrière Camille : dossier jusqu'à 88 cm, assise à 45 cm, 4 pieds."""
    u = R * CM
    y_as = sol - 45 * u
    dl = 21 * u
    t.piece([(x - dl * 0.9, sol - 88 * u), (x + dl * 0.9, sol - 88 * u), (x + dl * 0.9, y_as - 6 * u), (x - dl * 0.9, y_as - 6 * u)],
            "sable", w=w * 0.7, lisse=False)
    for xx in (-0.78, 0.78):
        t.piece([(x + xx * dl - 1.5 * u, y_as - 3 * u), (x + xx * dl + 1.5 * u, y_as - 3 * u), (x + xx * dl + 1.5 * u, sol - 3 * u),
                 (x + xx * dl - 1.5 * u, sol - 3 * u)], "sable", w=w * 0.55, lisse=False)
    t.piece([(x - dl * 0.92, y_as - 4 * u), (x + dl * 0.92, y_as - 4 * u), (x + dl, y_as), (x - dl, y_as)], "sable", w=w * 0.7, lisse=False)
    t.piece([(x - dl, y_as), (x + dl, y_as), (x + dl, y_as + 3 * u), (x - dl, y_as + 3 * u)], "sable", w=w * 0.55, lisse=False)
    for xx in (-0.94, 0.94):
        t.piece([(x + xx * dl - 1.6 * u, y_as + 3 * u), (x + xx * dl + 1.6 * u, y_as + 3 * u), (x + xx * dl + 1.6 * u, sol),
                 (x + xx * dl - 1.6 * u, sol)], "sable", w=w * 0.6, lisse=False)


def camille(t, x, yN, R, c):
    Personnage(t, x, yN, R, "ciel", pose_camille(c), tour=0.0, carrure=1.0).dessiner()


def fleche(t, pts, w):
    t.trait(pts, w=w, tremble=0.08)
    (x1, y1), (x0, y0) = pts[-1], pts[-2]
    a = math.atan2(y1 - y0, x1 - x0)
    for da in (2.6, -2.6):
        t.trait([(x1, y1), (x1 + 9 * math.cos(a + da) * w / 2.4, y1 + 9 * math.sin(a + da) * w / 2.4)], w=w, lisse=False, tremble=0.05)


def air_visible(t, x, cy, R, c, w):
    """L'air se voit : deux flèches qui entrent par le nez, des traits ondulés qui sortent de la bouche."""
    ph = c["ph"]
    yn = cy + 0.22 * R
    if c["phase"] == "nez":
        f = ph
        for s in (-1, 1):
            d0 = R * (1.95 - 0.3 * f)
            pts = [(x + s * d0, yn + 0.36 * R), (x + s * (d0 - 0.3 * R), yn + 0.16 * R), (x + s * (d0 - 0.52 * R), yn + 0.08 * R)]
            fleche(t, pts, w * 0.8)
    elif c["phase"] == "bouche":
        ym = cy + 0.5 * R
        for j in range(3):
            f = (ph + j / 3) % 1.0
            x0 = x + R * (1.1 + 0.9 * f)
            y0 = ym + (j - 1) * R * 0.22
            pts = [(x0 + q * R * 0.09, y0 + R * 0.06 * math.sin(2 * math.pi * (q / 5 + f))) for q in range(7)]
            t.trait(pts, w=w * 0.75, tremble=0.1)


def bureau(t, x0, x1, y, y1, w, tasse=True):
    t.piece([(x0, y), (x1, y), (x1, y1), (x0, y1)], "sable", w=w, lisse=False)
    t.trait([(x0, y + 0.18 * (y1 - y)), (x1, y + 0.18 * (y1 - y))], w=w * 0.5, lisse=False, tremble=0.2)
    if tasse:
        # une tasse posée sur le plateau, à gauche
        h = 0.11 * (x1 - x0)
        cx, yb = x0 + 0.14 * (x1 - x0), y + 0.1 * (y1 - y)
        t.piece([(cx - 0.36 * h, yb - h), (cx + 0.36 * h, yb - h), (cx + 0.3 * h, yb), (cx - 0.3 * h, yb)], "ciel", w=w * 0.7, lisse=False)
        t.trait([(cx + 0.36 * h, yb - 0.8 * h), (cx + 0.62 * h, yb - 0.62 * h), (cx + 0.34 * h, yb - 0.3 * h)], w=w * 0.6, tremble=0.08)


def horloge(t, cx, cy, r, heure, w):
    h, m = heure
    t.piece(ellipse(cx, cy, r, r, n=40), "#FFFFFF", w=w)
    for q in range(12):
        a = q * math.pi / 6
        t.trait([(cx + 0.8 * r * math.sin(a), cy - 0.8 * r * math.cos(a)), (cx + 0.9 * r * math.sin(a), cy - 0.9 * r * math.cos(a))],
                w=w * 0.5, lisse=False, tremble=0.05)
    am = m / 60 * 2 * math.pi
    ah = ((h % 12) + m / 60) / 12 * 2 * math.pi
    t.trait([(cx, cy), (cx + 0.75 * r * math.sin(am), cy - 0.75 * r * math.cos(am))], w=w * 0.8, lisse=False, tremble=0.05)
    t.trait([(cx, cy), (cx + 0.5 * r * math.sin(ah), cy - 0.5 * r * math.cos(ah))], w=w * 1.1, lisse=False, tremble=0.05)


def porte(t, x0, x1, y0, y1, w, taille):
    t.piece([(x0 - 10, y0 - 10), (x1 + 10, y0 - 10), (x1 + 10, y1), (x0 - 10, y1)], "gris", w=w, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w, lisse=False)
    t.trait([(x0 + 0.12 * (x1 - x0), (y0 + y1) / 2 + 10), (x0 + 0.24 * (x1 - x0), (y0 + y1) / 2 + 10)], w=w * 1.3, lisse=False)
    pw = largeur("Salle de réunion", taille, 700) + 24
    cx = (x0 + x1) / 2
    t.piece([(cx - pw / 2, y0 + 30), (cx + pw / 2, y0 + 30), (cx + pw / 2, y0 + 30 + taille * 1.7), (cx - pw / 2, y0 + 30 + taille * 1.7)],
            "lavande", w=w * 0.7, lisse=False)
    texte(t, cx, y0 + 30 + taille * 1.2, "Salle de réunion", taille, 700, "middle")


def jauge(t, x, y0, y1, larg, air, compte, taille, w):
    """Jauge d'air : se remplit à l'inspiration, se vide lentement à l'expiration."""
    t.piece(rond((x, y0, x + larg, y1), larg / 2 - 1), "#FFFFFF", w=w)
    h = (y1 - y0 - 8) * max(min(air, 1.0), 0.0)
    if h > 6:
        t.aplat(rond((x + 4, y1 - 4 - h, x + larg - 4, y1 - 4), min(larg / 2 - 5, h / 2)), "ciel", lisse=True, decalage=(0, 0))
    with graine_fixe(t, 71):
        texte(t, x + larg / 2, y0 - 16, "Air", taille, 800, "middle")
        if compte:
            texte(t, x + larg / 2, y1 + taille * 1.5, compte, taille, 700, "middle")


def scene_large(t, fmt, st):
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.2
    c = st["camille"]
    if fmt.nom == "large":
        R, x, sol = 56, 300, 597
        horloge(t, 150, 190, 52, st["heure"], w)
        porte(t, 960, 1150, 130, sol, w, 19)
        texte(t, 150, 272, f"{st['heure'][0]} h {st['heure'][1]:02d}".replace(" h 00", " h"), 22, 700, "middle")
        bx0, bx1 = x + 1.3 * R, x + 7.2 * R
    else:
        R, x, sol = 60, 150, 922
        horloge(t, 110, 260, 52, st["heure"], w)
        porte(t, 520, 696, 330, sol, w, 19)
        texte(t, 110, 344, f"{st['heure'][0]} h {st['heure'][1]:02d}".replace(" h 00", " h"), 24, 700, "middle")
        bx0, bx1 = x + 1.3 * R, 500
    t.trait([(0, sol), (W, sol)], w=2.4, tremble=0.5)
    # le bureau à côté de Camille, avec sa tasse et le dossier de la réunion
    y_top, prof = bureau_droit(t, bx0, bx1, sol, R)
    u = R * CM
    tasse(t, bx0 + 0.25 * (bx1 - bx0), y_top - prof * 0.45, R)
    fx, fy = bx0 + 0.62 * (bx1 - bx0), y_top - prof * 0.45
    t.piece([(fx - 12 * u, fy - 2.4 * u), (fx + 12 * u, fy - 2.8 * u), (fx + 12 * u, fy + 1.2 * u), (fx - 12 * u, fy + 1.4 * u)], "#FFFFFF",
            w=w * 0.5, lisse=False)
    chaise(t, x - 0.1 * R, sol, R, 1)
    yN = sol - 4.2 * R
    p = pose_camille(c)
    q = pose_table("posees", regard=0.6, sourcils=p.sourcils, bouche=p.bouche, tension=p.tension)
    q.epaule_g, q.epaule_d, q.ventre = (-0.96, p.epaule_g[1] + 0.02), (1.04, p.epaule_d[1]), p.ventre
    Personnage(t, x, yN, R, "ciel", q, tour=0.55).dessiner()
    air_visible(t, x + 0.3 * R, yN - 0.88 * R, R, c, w)


def scene_rapproche(t, fmt, st):
    y0, y1 = fmt.scene
    W = fmt.W
    c = st["camille"]
    if fmt.nom == "large":
        R, x, yN = 74, W * 0.4, 330
        jx, jy0, jy1, jl, jt = W * 0.72, 150, 470, 64, 26
    else:
        R, x, yN = 82, W * 0.38, 470
        jx, jy0, jy1, jl, jt = W * 0.78, 250, 530, 64, 28
    w = max(3.2, R * 0.06)
    camille(t, x, yN, R, c)
    dl = 3.3 * R if fmt.nom == "large" else 2.95 * R
    bureau(t, x - dl, x + dl, yN + 1.75 * R, y1, w)
    air_visible(t, x, yN - 0.88 * R, R, c, w)
    if st["jauge"]:
        jauge(t, jx, jy0, jy1, jl, c["air"], st["compte"], jt, 2.6)


def barre(t, fmt, etape):
    y0, y1 = fmt.barre
    t.couches.append(("papier", np.array([(0, y0), (fmt.W, y0), (fmt.W, y1), (0, y1)]), PAPIER))
    with graine_fixe(t, 21):
        n = len(ETAPES)
        if fmt.nom == "large":
            ts = 19
            noms = [("", "Avant")] + [(str(i), nm) for i, (nm, _) in enumerate(ETAPES[1:], 1)]
            ws = [largeur(ev.fr((a + "  " if a else "") + b), ts, 700) + 34 for a, b in noms]
            gap = 12
            x = (fmt.W - sum(ws) - gap * (n - 1) - 15 * min(etape, n)) / 2
            yc = (y0 + y1) / 2 - 1
            for i, ((num, nm), wi) in enumerate(zip(noms, ws)):
                fait, cours = i < etape, i == etape
                if fait:
                    wi += 15
                t.piece(rond((x, yc - 17, x + wi, yc + 17), 15), "ciel" if cours else ("gris" if fait else "#FFFFFF"),
                        w=2.0 if cours else 1.4)
                tx = x + 17
                if fait:
                    coche(t, x + 19, yc + 1, 10, 2.2)
                    tx = x + 32
                if num:
                    texte(t, tx, yc + ts * 0.36, num, ts, 800)
                    tx += largeur(num + "  ", ts, 800)
                texte(t, tx, yc + ts * 0.36, nm, ts, 700 if cours else 500)
                x += wi + gap
        else:
            r, gap = 25, 22
            wi = [2.6 * r] + [2 * r] * (n - 1)
            x = (fmt.W - sum(wi) - gap * (n - 1)) / 2
            yc = y0 + 38
            for i in range(n):
                fait, cours = i < etape, i == etape
                t.piece(rond((x, yc - r, x + wi[i], yc + r), r - 1), "ciel" if cours else ("gris" if fait else "#FFFFFF"),
                        w=2.2 if cours else 1.5)
                cx = x + wi[i] / 2
                if fait:
                    coche(t, cx, yc + 1, 16, 2.6)
                else:
                    texte(t, cx, yc + 9, "Avant" if i == 0 else str(i), 17 if i == 0 else 26, 800, "middle")
                x += wi[i] + gap
            if etape == 0:
                lab = "Avant : un souffle court"
            elif etape < n:
                lab = f"Étape {etape} : " + ETAPES[etape][1][0].lower() + ETAPES[etape][1][1:]
            else:
                lab = "Après : un souffle plus lent"
            texte(t, fmt.W / 2, y1 - 18, lab, 26, 700, "middle")
        t.trait([(0, y1 - 1), (fmt.W, y1 - 1)], w=1.2, lisse=False, tremble=0.3)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Respirer lentement", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Respirer lentement", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Avant une réunion difficile. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Respirer", 58, 800, titre=True)
            texte(t, 36, 146, "lentement", 58, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Respiration lente : une méta-analyse de 12 essais, effet modeste, niveau A.",
               "Expiration longue, soupir cyclique : un essai exploratoire, niveau C.",
               "Juste avant une conversation : effet non mesuré."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Respirer lentement", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i, (_, nm) in enumerate(ETAPES[1:], 1):
                yy = y + (i - 1) * 52
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, nm + ".", ts, 600)
            yb = 372
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 128), (40, yb + 128)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Une expiration plus longue que l'inspiration.", 27, 800)
            texte(t, 64, yb + 78, "Sans forcer, à votre rythme.", 25, 500)
            texte(t, 64, yb + 110, "En cas de crise de panique, ne forcez pas la respiration.", 25, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 548 + j * 32, l, 23, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            camille(t, 1040, 190, 44, dict(calme=1.0, air=0.3, phase=None, ph=0.0))
            bureau(t, 1040 - 3.0 * 44, 1040 + 3.0 * 44, 190 + 1.75 * 44, 330, 2.6)
        else:
            texte(t, 36, 86, "Respirer", 52, 800, titre=True)
            texte(t, 36, 146, "lentement", 52, 800, titre=True)
            ts, y, x = 36, 226, 36
            for i, (_, nm) in enumerate(ETAPES[1:], 1):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(nm + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 18
            yb = y
            lignes = coupe("Une expiration plus longue que l'inspiration.", 33, fmt.W - 96, 800)
            autres = coupe("Sans forcer. En cas de crise de panique, ne forcez pas la respiration.", 31, fmt.W - 96, 500)
            hb = 34 + (len(lignes) + len(autres)) * 42
            t.piece([(24, yb), (fmt.W - 24, yb), (fmt.W - 24, yb + hb), (24, yb + hb)], "sauge", w=2.2, lisse=False)
            yy = yb + 48
            for l in lignes:
                texte(t, 48, yy, l, 33, 800)
                yy += 42
            for l in autres:
                texte(t, 48, yy, l, 31, 500)
                yy += 42
            y = yb + hb + 50
            for l0 in PREUVES_FIN:
                for l in coupe(l0, 30, fmt.W - 72, 600):
                    texte(t, 36, y, l, 30, 600)
                    y += 37
                y += 8
            texte(t, 36, 1250, "Cas fictif", 32, 700)


def dessiner(fmt_nom, st, graine):
    fmt = FORMATS[fmt_nom]
    t = ToileV(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "large":
        scene_large(t, fmt, st)
    elif plan == "rapproche":
        scene_rapproche(t, fmt, st)
    elif plan == "fin":
        carte_fin(t, fmt, st)
    if st.get("carton"):
        carton(t, fmt, *st["carton"])
    if plan != "fin":
        if st.get("affiche"):
            sous_titre(t, fmt, st.get("sous_titre"))
            affiche(t, fmt)
        else:
            barre(t, fmt, st["etape"])
            sous_titre(t, fmt, st.get("sous_titre"))
    return t


# ====================================================================== rendu

def _version():
    h = hashlib.md5()
    for f in (os.path.abspath(__file__), os.path.join(ICI, "ecouter_verifier.py"), os.path.join(ICI, "a_table.py"),
              *(os.path.join(ART, n) for n in ("feutre.py", "personnage.py", "objets.py"))):
        with open(f, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:10]


VERSION = _version()


def cle(fmt_nom, st, graine):
    s = json.dumps(st, sort_keys=True)
    return hashlib.md5(f"{VERSION}|{fmt_nom}|{graine}|{s}".encode()).hexdigest()[:16]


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


def graine_de(i):
    return 100 + (i // 2) % 3


def video(fmt_nom, travailleurs=2):
    polices()
    _, total = debuts()
    n = int(round(total * FPS))
    dossier = os.path.join(CACHE, fmt_nom)
    os.makedirs(dossier, exist_ok=True)
    taches, suite = {}, []
    for i in range(n):
        st = etat(i, fmt_nom)
        g = graine_de(i)
        png = os.path.join(dossier, cle(fmt_nom, st, g) + ".png")
        suite.append(png)
        taches.setdefault(png, (fmt_nom, st, g, png))
    a_faire = [tch for p, tch in taches.items() if not os.path.exists(p)]
    print(f"{fmt_nom} : {n} images, {len(taches)} différentes, {len(a_faire)} à rendre", flush=True)
    with ProcessPoolExecutor(travailleurs) as ex:
        for j, _ in enumerate(ex.map(rendre, a_faire, chunksize=4)):
            if j % 100 == 0:
                print(f"  {j}/{len(a_faire)}", flush=True)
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
    return mp4


def images(fmt_nom, temps, dossier):
    polices()
    os.makedirs(dossier, exist_ok=True)
    out = []
    for ts in temps:
        i = int(round(ts * FPS))
        png = os.path.join(dossier, f"{fmt_nom}-{ts:05.1f}.png")
        if os.path.exists(png):
            os.remove(png)
        rendre((fmt_nom, etat(i, fmt_nom), graine_de(i), png))
        out.append(png)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--format", choices=["large", "portrait", "tous"], default="tous")
    ap.add_argument("--images", help="secondes, séparées par des virgules : images fixes seulement")
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-respirer-images"))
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
