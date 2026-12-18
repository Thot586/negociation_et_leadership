"""Vidéo pas à pas de la fiche 18 « Équipe de soins » : un appel urgent en quatre phrases (méthode SAED).

Scénario : tools/art/videos/appel_saed.md. Outils communs : ecouter_verifier.py et respirer.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/appel_saed.py                   # les 2 formats, puis public/videos/
  python3 tools/art/videos/appel_saed.py --images 5,20     # images fixes à ces secondes, sans vidéo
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

import ecouter_verifier as ev  # noqa: E402
from ecouter_verifier import (FORMATS, PAPIER, ToileV, carton, coche, coupe, graine_fixe, k, largeur,  # noqa: E402
                              polices, rond, sous_titre, texte)
from feutre import ellipse  # noqa: E402
from personnage import Bras, Personnage, Pose  # noqa: E402
from respirer import bureau, horloge  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-appel-saed")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "appel-saed"

ETAPES = [("Avant", "Avant : un appel sans ordre"), ("Situation", "Situation : ce qui se passe maintenant"),
          ("Antécédents", "Antécédents : ce qu'il faut savoir"), ("Évaluation", "Évaluation : ce que vous en pensez"),
          ("Demande", "Demande : quoi, et pour quand")]
APRES = "Après : Rose arrive"
CARTE = [("S", "Situation"), ("A", "Antécédents"), ("E", "Évaluation"), ("D", "Demande")]
NOTES = ["Lit 12 : crie depuis 22 h", "Arrêt du traitement : 3 jours", "Pas violent, veut partir", "Venir avant 23 h 20"]

PHRASES = {
    "e1": "Le patient du lit 12 crie depuis 22 h. Il dit qu'il ne supporte plus son traitement.",
    "e2": "Il a arrêté son traitement il y a trois jours.",
    "e3": "Il n'est pas violent, mais il veut partir.",
    "e4": "Peux-tu venir dans les vingt minutes ?",
}

# (nom, durée, plan, étape, carton, sous-titres)
SCENES = [
    ("affiche", 3.5, "appel", 0, None, [(0, 3.5, "Quatre phrases, | dans l'ordre.")]),
    ("avant", 9.0, "appel", 0, None, [(0, 4.2, "À 23 h, Malo appelle Rose, | interne de garde."),
                                      (4.2, 9.0, "Sans ordre, Rose doit poser | beaucoup de questions.")]),
    ("c1", 2.0, "appel", 1, ("Étape 1", "Situation : ce qui se passe maintenant"), []),
    ("e1", 6.0, "appel", 1, None, [(0, 6.0, "Situation : ce qui se passe | maintenant.")]),
    ("c2", 2.0, "appel", 2, ("Étape 2", "Antécédents : ce qu'il faut savoir"), []),
    ("e2", 5.0, "appel", 2, None, [(0, 5.0, "Antécédents : ce qu'il faut | savoir du patient.")]),
    ("c3", 2.0, "appel", 3, ("Étape 3", "Évaluation : ce que vous en pensez"), []),
    ("e3", 5.0, "appel", 3, None, [(0, 5.0, "Évaluation : ce que vous | en pensez.")]),
    ("c4", 2.0, "appel", 4, ("Étape 4", "Demande : quoi, et pour quand"), []),
    ("e4", 7.0, "appel", 4, None, [(0, 3.6, "Demande : ce que vous attendez, | et pour quand."),
                                   (3.6, 7.0, "Rose sait tout de suite | quoi faire.")]),
    ("apres", 6.0, "arrivee", 5, None, [(0, 6.0, "Rose arrive en quinze minutes, | avec ce qu'il faut.")]),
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
    ordre = ["c1", "e1", "c2", "e2", "c3", "e3", "c4", "e4"]
    coches = 0
    for j, sc in enumerate(("e1", "e2", "e3", "e4")):
        if nom in ordre and ordre.index(nom) > ordre.index(sc):
            coches = j + 1
        if nom == sc and tau > 1.6:
            coches = j + 1
    if nom in ("affiche", "apres"):
        coches = 4
    st["coches"] = coches
    st["notes"] = coches if nom not in ("avant",) else 0
    bulle_m, bulle_r = None, None
    malo = dict(sourcils="calmes", bouche="neutre", parle=False)
    rose = dict(sourcils="calmes", bouche="neutre", parle=False)
    if nom == "avant":
        malo = dict(sourcils="inquiets", bouche="ondulee", parle=True)
        bulle_m = "Allô, c'est Malo… Le patient de la 12 ne va pas bien. Il est bizarre."
        if tau > 3.0:
            rose = dict(sourcils="fronces", bouche="parle", parle=True)
            bulle_r = "Bizarre comment ? Depuis quand ? Il a pris quoi ?"
    elif nom in PHRASES:
        malo = dict(sourcils="hauts", bouche="parle", parle=True)
        bulle_m = PHRASES[nom]
        rose = dict(sourcils="hauts", bouche="neutre", parle=False)
        if nom == "e4" and tau > 3.0:
            malo = dict(sourcils="calmes", bouche="sourire", parle=False)
            rose = dict(sourcils="calmes", bouche="parle", parle=True)
            bulle_r = "J'arrive. Je prends son dossier."
    elif nom == "affiche":
        malo = dict(sourcils="calmes", bouche="sourire", parle=False)
        rose = dict(sourcils="calmes", bouche="sourire", parle=False)
    if malo["parle"]:
        malo["bouche"] = "parle" if int(tau * 6) % 2 == 0 else ("ondulee" if nom == "avant" else "neutre")
    st.update(malo=malo, rose=rose, bulle_m=bulle_m, bulle_r=bulle_r, heure=(23, 15) if nom == "apres" else (23, 0))
    return st


# ====================================================================== dessin

def pose_tel(v, cote):
    """Buste qui tient un téléphone à l'oreille, du côté cote (-1 : à gauche de l'image)."""
    b = Bras((cote * 1.55, 0.95), (cote * 0.98, -0.35), "aucune")
    p = Pose(regard=0.35 * -cote, inclinaison=4 * -cote, yeux="tirets", sourcils=v["sourcils"], bouche=v["bouche"],
             devant=("g",) if cote < 0 else ("d",))
    if cote < 0:
        p.bras_g = b
    else:
        p.bras_d = b
    return p


def telephone(t, x, yN, R, cote, w, couleur):
    """Le téléphone contre l'oreille, tenu par une main en moufle (pouce visible)."""
    hx, hy = x + cote * 0.98 * R, yN - 0.5 * R
    pts = rond((hx - 0.16 * R, hy - 0.8 * R, hx + 0.16 * R, hy + 0.08 * R), 0.08 * R)
    t.piece(pts, "gris", w=w * 0.8, lisse=False)
    t.trait([(hx - 0.07 * R, hy - 0.64 * R), (hx + 0.07 * R, hy - 0.64 * R)], w=w * 0.5, lisse=False, tremble=0.05)
    # la main : une moufle qui enveloppe le bas du téléphone, le pouce vers le haut
    t.piece(ellipse(hx, hy - 0.05 * R, 0.24 * R, 0.2 * R, n=24), couleur, w=w * 0.8)
    t.piece(ellipse(hx - cote * 0.17 * R, hy - 0.22 * R, 0.07 * R, 0.13 * R, rot=-cote * 0.4, n=16), couleur, w=w * 0.7)


def personne(t, x, yN, R, couleur, v, cote, w):
    Personnage(t, x, yN, R, couleur, pose_tel(v, cote), tour=0.25 * -cote).dessiner()
    telephone(t, x, yN, R, cote, w, couleur)


def bulle(t, rect, cible, couleur, lignes, taille, w):
    x0, y0, x1, y1 = rect
    t.piece(rond(rect, 16), couleur, w=w * 0.8, lisse=False)
    cx = min(max(cible[0], x0 + 30), x1 - 30)
    t.piece([(cx - 14, y1 - 2), (cx + 14, y1 - 2), (cible[0], cible[1])], couleur, w=w * 0.8, lisse=False)
    t.couches.append(("papier", np.array([(cx - 12, y1 - 3), (cx + 12, y1 - 3), (cx + 12, y1 - 5), (cx - 12, y1 - 5)]), PAPIER))
    with graine_fixe(t, 5):
        for i, l in enumerate(lignes):
            texte(t, x0 + 18, y0 + taille * 1.25 + i * taille * 1.22, l, taille, 600)


def bulle_auto(t, x0, x1, y0, cible, couleur, s, taille, w):
    lignes = coupe(s, taille, x1 - x0 - 36, 600)
    h = taille * 0.75 + len(lignes) * taille * 1.22
    bulle(t, (x0, y0, x1, y0 + h), cible, couleur, lignes, taille, w)


def carte_saed(t, x0, y0, x1, y1, coches, taille, w):
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w * 0.8, lisse=False)
    pas = (y1 - y0) / 4
    with graine_fixe(t, 9):
        for i, (l, nm) in enumerate(CARTE):
            y = y0 + pas * i + pas * 0.62
            texte(t, x0 + 14, y, l, taille, 800)
            texte(t, x0 + 14 + taille * 1.15, y, nm, taille * 0.86, 600)
            if i < coches:
                coche(t, x1 - 20, y - taille * 0.3, taille * 0.7, 2.4)
    for i in range(1, 4):
        t.trait([(x0 + 8, y0 + pas * i), (x1 - 8, y0 + pas * i)], w=1.0, lisse=False, tremble=0.2)


def bloc_notes(t, x0, y0, x1, y1, notes, taille, w):
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "sable", w=w * 0.8, lisse=False)
    for i in range(4):
        y = y0 + (y1 - y0) * (0.25 + 0.2 * i)
        t.trait([(x0 + 8, y + 4), (x1 - 8, y + 4)], w=0.8, lisse=False, tremble=0.2)
        if i < notes:
            with graine_fixe(t, 11 + i):
                texte(t, x0 + 10, y, NOTES[i], taille, 500, couleur="#1f3f8f")


def scene_appel(t, fmt, st):
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        mid = W / 2
        t.trait([(mid, y0 + 10), (mid, y1 - 10)], w=2.0, lisse=False, tremble=0.4)
        R, yN = 60, 380
        xm, xr = 200, W - 200
        with graine_fixe(t, 13):
            texte(t, 30, y0 + 34, "Poste de soins, 23 h", 20, 700)
            texte(t, W - 30, y0 + 34, "Chambre de garde", 20, 700, "end")
        personne(t, xm, yN, R, "sauge", st["malo"], -1, w)
        personne(t, xr, yN, R, "lavande", st["rose"], 1, w)
        bureau(t, 30, mid - 30, yN + 1.75 * R, y1, w, tasse=False)
        bureau(t, mid + 30, W - 30, yN + 1.75 * R, y1, w, tasse=False)
        carte_saed(t, 330, 300, 600, 470, st["coches"], 21, w)
        bloc_notes(t, mid + 60, 360, mid + 330, 480, st["notes"], 15, w)
        tb = 21
        if st["bulle_m"]:
            bulle_auto(t, 40, mid - 40, y0 + 56, (xm + 0.4 * R, yN - 2.0 * R), "sauge", st["bulle_m"], tb, w)
        if st["bulle_r"]:
            bulle_auto(t, mid + 40, W - 40, y0 + 56, (xr - 0.4 * R, yN - 2.0 * R), "lavande", st["bulle_r"], tb, w)
    else:
        mid = (y0 + y1) / 2
        t.trait([(10, mid), (W - 10, mid)], w=2.0, lisse=False, tremble=0.4)
        R = 52
        for haut, (qui, coul, v, lab, cote) in enumerate((("malo", "sauge", st["malo"], "Poste de soins, 23 h", -1),
                                                          ("rose", "lavande", st["rose"], "Chambre de garde", 1))):
            ya, yb = (y0, mid) if haut == 0 else (mid, y1)
            yN = yb - 1.75 * R - 70
            x = W * 0.22 if cote < 0 else W * 0.78
            with graine_fixe(t, 13 + haut):
                texte(t, 24 if cote < 0 else W - 24, ya + 34, lab, 22, 700, "start" if cote < 0 else "end")
            personne(t, x, yN, R, coul, v, cote, w)
            bureau(t, 20, W - 20, yN + 1.75 * R, yb - 8, w, tasse=False)
            if cote < 0:
                carte_saed(t, W * 0.46, yN - 0.4 * R, W - 30, yN + 1.6 * R, st["coches"], 21, w)
                if st["bulle_m"]:
                    bulle_auto(t, 24, W - 24, ya + 52, (x + 0.3 * R, yN - 2.0 * R), "sauge", st["bulle_m"], 23, w)
            else:
                bloc_notes(t, 30, yN + 0.1 * R, W * 0.52, yN + 1.6 * R, st["notes"], 15, w)
                if st["bulle_r"]:
                    bulle_auto(t, 24, W - 24, ya + 52, (x - 0.3 * R, yN - 2.0 * R), "lavande", st["bulle_r"], 23, w)


def porte_poste(t, x0, x1, y0, y1, w):
    t.piece([(x0 - 10, y0 - 10), (x1 + 10, y0 - 10), (x1 + 10, y1), (x0 - 10, y1)], "gris", w=w, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w, lisse=False)


def scene_arrivee(t, fmt, st):
    """23 h 15 : Rose arrive au poste de soins, son bloc-notes à la main ; Malo l'accueille."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        R, yN = 58, 330
        horloge(t, 130, y0 + 110, 50, st["heure"], w)
        with graine_fixe(t, 17):
            texte(t, 130, y0 + 190, "23 h 15", 22, 700, "middle")
        xm, xr = 470, 820
        porte_poste(t, 930, 1130, y0 + 70, y1, w)
    else:
        R, yN = 64, 560
        horloge(t, 110, y0 + 120, 54, st["heure"], w)
        with graine_fixe(t, 17):
            texte(t, 110, y0 + 204, "23 h 15", 24, 700, "middle")
        xm, xr = W * 0.3, W * 0.72
        porte_poste(t, W * 0.58, W * 0.92, y0 + 150, y1, w)
    Personnage(t, xm, yN, R, "sauge", Pose(regard=0.7, sourcils="calmes", bouche="sourire"), tour=0.35).dessiner()
    Personnage(t, xr, yN, R, "lavande", Pose(regard=-0.7, sourcils="hauts", bouche="neutre"), tour=-0.35, carrure=0.95).dessiner()
    # le comptoir du poste de soins ; Rose y pose son bloc-notes, rempli pendant l'appel
    bureau(t, xm - 2.6 * R, xr + 2.0 * R, yN + 1.75 * R, y1, w, tasse=False)
    bloc_notes(t, xr - 1.9 * R, yN + 2.0 * R, xr + 1.9 * R, yN + 3.7 * R, 4, 15 if fmt.nom == "large" else 16, w)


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
            lab = ETAPES[etape][1] if etape < n else APRES
            if etape > 0 and etape < n:
                lab = f"Étape {etape} : " + lab
            texte(t, fmt.W / 2, y1 - 18, lab, 24, 700, "middle")
        t.trait([(0, y1 - 1), (fmt.W, y1 - 1)], w=1.2, lisse=False, tremble=0.3)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Un appel en quatre phrases", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Un appel en quatre phrases", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "La méthode SAED, de nuit, dans un service. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Un appel en", 56, 800, titre=True)
            texte(t, 36, 146, "quatre phrases", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Méthode SAED : une revue de 11 études, preuve modérée, niveau B.",
               "Surtout pour les appels d'infirmier à médecin.",
               "En psychiatrie, aucune étude lue : c'est une extension."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Un appel en quatre phrases", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i, (_, nm) in enumerate(ETAPES[1:], 1):
                yy = y + (i - 1) * 52
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 372
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 128), (40, yb + 128)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Quatre phrases, dans cet ordre.", 27, 800)
            texte(t, 64, yb + 78, "La demande dit quoi, et pour quand.", 25, 500)
            texte(t, 64, yb + 110, "L'autre sait tout de suite quoi faire.", 25, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 548 + j * 32, l, 23, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            carte_saed(t, 960, 130, 1210, 300, 4, 22, 2.6)
        else:
            texte(t, 36, 86, "Un appel en", 50, 800, titre=True)
            texte(t, 36, 146, "quatre phrases", 50, 800, titre=True)
            ts, y, x = 33, 222, 36
            for i, (_, nm) in enumerate(ETAPES[1:], 1):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Quatre phrases, dans cet ordre.", "La demande dit quoi, et pour quand."]
            hb = 34 + len(lignes) * 44
            t.piece([(24, yb), (fmt.W - 24, yb), (fmt.W - 24, yb + hb), (24, yb + hb)], "sauge", w=2.2, lisse=False)
            for j, l in enumerate(lignes):
                texte(t, 48, yb + 50 + j * 44, l, 32 if j == 0 else 30, 800 if j == 0 else 500)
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
    if plan == "appel":
        scene_appel(t, fmt, st)
    elif plan == "arrivee":
        scene_arrivee(t, fmt, st)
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
    for f in (os.path.abspath(__file__), os.path.join(ICI, "ecouter_verifier.py"), os.path.join(ICI, "respirer.py"),
              *(os.path.join(ART, n) for n in ("feutre.py", "personnage.py"))):
        with open(f, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:10]


VERSION = _version()


def cle(fmt_nom, st, graine):
    return hashlib.md5(f"{VERSION}|{fmt_nom}|{graine}|{json.dumps(st, sort_keys=True)}".encode()).hexdigest()[:16]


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
        rendre((fmt_nom, etat(i, fmt_nom), graine_de(i), png))
        out.append(png)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--format", choices=["large", "portrait", "tous"], default="tous")
    ap.add_argument("--images", help="secondes, séparées par des virgules : images fixes seulement")
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-appel-saed-images"))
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
