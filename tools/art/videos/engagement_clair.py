"""Vidéo pas à pas de la fiche 13 « Un engagement clair » : le planning des fêtes, relu, redit et affiché.

Scénario : tools/art/videos/engagement_clair.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/engagement_clair.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/engagement_clair.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from personnage import Personnage, Pose  # noqa: E402
from respirer import bureau  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-engagement-clair")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "engagement-clair"

base.ETAPES = [("Avant", "Avant : un oui de groupe"), ("Relire", "Relire : qui fait quoi, pour quand"),
               ("Redire", "Faire redire, point par point"), ("Gêne", "Demander ce qui gêne encore"),
               ("Afficher", "Écrire, afficher, dire quand")]
base.APRES = "Après : les fêtes sans trou"
ETAPES = base.ETAPES

# Lignes du planning : (date, nom écrit, étape à partir de laquelle il est écrit)
LIGNES = [("24 nuit", "Inès", 1), ("25 nuit", "Inès", 1), ("26 nuit", "la cadre", 3), ("31 soir", "Malo", 1)]

SCENES = [
    ("affiche", 3.5, "reunion", 0, None, [(0, 3.5, "Un accord clair, | point par point.")]),
    ("avant", 8.5, "reunion", 0, None, [(0, 4.2, "En réunion, tout le monde dit oui. | Personne ne note rien."),
                                        (4.2, 8.5, "Le 24 au soir, il manque | une personne pour la nuit.")]),
    ("c1", 2.0, "reunion", 1, ("Étape 1", "Relire : qui fait quoi, pour quand"), []),
    ("e1", 6.0, "reunion", 1, None, [(0, 6.0, "Pour chaque point : | qui fait quoi, et pour quand.")]),
    ("c2", 2.0, "reunion", 2, ("Étape 2", "Faire redire, point par point"), []),
    ("e2", 7.0, "reunion", 2, None, [(0, 3.5, "Un « oui » seul ne montre pas | ce qui est compris."),
                                     (3.5, 7.0, "Chacun redit ses dates, | avec ses mots.")]),
    ("c3", 2.0, "reunion", 3, ("Étape 3", "Demander ce qui gêne encore"), []),
    ("e3", 7.0, "reunion", 3, None, [(0, 3.5, "Demander ce qui gêne encore."),
                                     (3.5, 7.0, "Le doute sur le 26 | se règle tout de suite.")]),
    ("c4", 2.0, "reunion", 4, ("Étape 4", "Écrire, afficher, dire quand"), []),
    ("e4", 6.0, "reunion", 4, None, [(0, 6.0, "Le planning est écrit, | et affiché le lendemain à 9 h.")]),
    ("apres", 6.0, "nuit", 5, None, [(0, 3.0, "Le 24 au soir, Inès est là, | comme prévu."),
                                       (3.0, 6.0, "Les fêtes se passent sans trou.")]),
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
    v = {q: dict(sourcils="calmes", bouche="neutre") for q in ("cadre", "ines", "malo")}
    bulles = {}
    ecrit, coches, affiche_ = 0, 0, False
    if nom == "avant":
        v["cadre"] = dict(sourcils="hauts", bouche=parle if tau < 2.5 else "sourire")
        bulles["cadre"] = "Parfait, c'est réglé."
        if tau > 1.8:
            bulles["ines"] = "Oui."
            bulles["malo"] = "Oui, oui."
            v["ines"] = dict(sourcils="calmes", bouche="sourire")
            v["malo"] = dict(sourcils="calmes", bouche="sourire")
    elif nom == "e1":
        v["cadre"] = dict(sourcils="hauts", bouche=parle)
        bulles["cadre"] = "Je relis. Inès : nuits du 24 et du 25. Malo : le 31 au soir."
        ecrit = 1 if tau > 1.5 else 0
    elif nom == "e2":
        ecrit = 1
        if tau < 2.4:
            v["cadre"] = dict(sourcils="hauts", bouche=parle)
            bulles["cadre"] = "Inès, tu peux me redire tes dates ?"
        elif tau < 4.8:
            v["ines"] = dict(sourcils="hauts", bouche=parle)
            bulles["ines"] = "Les nuits du 24 et du 25."
            coches = 2
        else:
            v["malo"] = dict(sourcils="hauts", bouche=parle)
            bulles["malo"] = "Moi, le 31 au soir."
            coches = 3
    elif nom == "e3":
        ecrit, coches = 1, 3
        if tau < 2.2:
            v["cadre"] = dict(sourcils="hauts", bouche=parle)
            bulles["cadre"] = "Qu'est-ce qui vous gêne encore ?"
        elif tau < 4.6:
            v["ines"] = dict(sourcils="inquiets", bouche=parle)
            bulles["ines"] = "Et la nuit du 26 ? Personne n'est noté."
        else:
            v["cadre"] = dict(sourcils="calmes", bouche=parle)
            bulles["cadre"] = "Bien vu. Je prends le 26."
            ecrit = 3
    elif nom == "e4":
        ecrit, coches = 3, 3
        v["cadre"] = dict(sourcils="calmes", bouche=parle)
        bulles["cadre"] = "Le planning sera affiché demain à 9 h."
        affiche_ = tau > 2.5
    elif nom in ("c2", "c3", "c4"):
        ecrit = {"c2": 1, "c3": 1, "c4": 3}[nom]
        coches = {"c2": 0, "c3": 3, "c4": 3}[nom]
    elif nom in ("affiche", "apres"):
        ecrit, coches, affiche_ = 3, 3, True
        v = {q: dict(sourcils="calmes", bouche="sourire") for q in ("cadre", "ines", "malo")}
    st.update(v=v, bulles=bulles, ecrit=ecrit, coches=coches, affiche_planning=affiche_)
    return st


# ====================================================================== dessin

COULEURS = {"cadre": "sable", "ines": "ciel", "malo": "sauge"}


def planning(t, x0, y0, x1, y1, ecrit, coches, support, taille, w, sol=None):
    """Le planning des fêtes : quatre lignes, les noms s'écrivent, puis se cochent quand ils sont redits.
    support : "tableau" (tableau blanc fixé au mur de la salle de réunion), "chevalet" (sur trois pieds)
    ou "mur" (feuille imprimée, punaisée)."""
    L = x1 - x0
    if support == "chevalet":
        # pieds d'abord, derrière la feuille : deux pieds avant écartés, un pied arrière
        ys = sol if sol is not None else y1 + 0.9 * (y1 - y0)
        t.trait([(x0 + 0.5 * L, y0 + 0.2 * (y1 - y0)), (x0 + 0.5 * L, ys - 0.06 * (ys - y1))], w=w * 0.8, lisse=False, tremble=0.15)
        t.trait([(x0 + 0.18 * L, y1), (x0 + 0.06 * L, ys)], w=w * 0.95, lisse=False, tremble=0.15)
        t.trait([(x1 - 0.18 * L, y1), (x1 - 0.06 * L, ys)], w=w * 0.95, lisse=False, tremble=0.15)
    if support in ("chevalet", "tableau"):
        t.piece([(x0 - 8, y0 - 8), (x1 + 8, y0 - 8), (x1 + 8, y1 + 4), (x0 - 8, y1 + 4)], "gris", w=w * 0.8, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w * 0.8, lisse=False)
    if support == "chevalet":
        # pince en haut
        t.piece([(x0 + 0.1 * L, y0 - 14), (x1 - 0.1 * L, y0 - 14), (x1 - 0.1 * L, y0 + 2), (x0 + 0.1 * L, y0 + 2)], "gris", w=w * 0.7, lisse=False)
    if support in ("chevalet", "tableau"):
        # rebord en bas, avec un feutre posé
        t.piece([(x0 - 14, y1 + 4), (x1 + 14, y1 + 4), (x1 + 14, y1 + 16), (x0 - 14, y1 + 16)], "gris", w=w * 0.7, lisse=False)
        t.piece([(x0 + 0.22 * L, y1 - 4), (x0 + 0.34 * L, y1 - 4), (x0 + 0.34 * L, y1 + 4), (x0 + 0.22 * L, y1 + 4)], "ciel", w=w * 0.5, lisse=False)
    elif support == "mur":
        for xp in (x0 + 16, x1 - 16):
            t.piece(ellipse(xp, y0 + 2, 6.5, 6.5, n=16), "peche", w=1.6)
    pas = (y1 - y0 - taille * 1.9) / 4
    with graine_fixe(t, 27):
        texte(t, x0 + 14, y0 + taille * 1.5, "Planning des fêtes", taille, 800)
        for i, (date, nom, etape) in enumerate(LIGNES):
            y = y0 + taille * 1.9 + pas * (i + 0.65)
            texte(t, x0 + 14, y, date, taille * 0.92, 600)
            xn = x0 + 14 + largeur("31 soir : ", taille * 0.92, 600)
            if ecrit >= etape:
                texte(t, xn, y, nom, taille * 0.92, 600, couleur="#1f3f8f")
            else:
                t.trait([(xn + 4, y + 3), (x1 - 40, y + 3)], w=1.0, lisse=False, tremble=0.2)
            if (i in (0, 1) and coches >= 2) or (i == 3 and coches >= 3) or (i == 2 and ecrit >= 3):
                base.coche(t, x1 - 22, y - taille * 0.3, taille * 0.6, 2.2)


def scene_reunion(t, fmt, st):
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        R, yN = 52, 400
        xs = {"cadre": 200, "ines": 470, "malo": 740}
        planning(t, 920, y0 + 150, 1220, y0 + 390, st["ecrit"], st["coches"], "tableau", 22, w)
        tb = 21
    else:
        R, yN = 50, 700
        xs = {"cadre": W * 0.18, "ines": W * 0.5, "malo": W * 0.82}
        dy = 140 if st["affiche"] else 0
        planning(t, W * 0.13, y0 + 36 + dy, W * 0.87, y0 + 296 + dy, st["ecrit"], st["coches"], "tableau", 25, w)
        tb = 23
    tours = {"cadre": 0.4, "ines": -0.1, "malo": -0.35}
    for q, x in xs.items():
        vq = st["v"][q]
        Personnage(t, x, yN, R, COULEURS[q], Pose(regard=0.6 if q == "cadre" else -0.5, sourcils=vq["sourcils"], bouche=vq["bouche"]),
                   tour=tours[q], carrure=1.05 if q == "malo" else 1.0).dessiner()
    bureau(t, 30 if fmt.nom == "large" else 20, (860 if fmt.nom == "large" else W - 20), yN + 1.75 * R, y1, w, tasse=False)
    # bulles au-dessus des têtes : la cadre sur une ligne, les deux autres côte à côte sur la suivante
    if fmt.nom == "large":
        haut0, pas_l, bord = y0 + 100, 64, 860
    else:
        haut0, pas_l, bord = y0 + 330, 70, W - 24
    lignes_b = 0
    if "cadre" in st["bulles"]:
        txt = st["bulles"]["cadre"]
        lb = min(bord - 30, largeur(txt, tb, 600) + 56)
        base.bulle_auto(t, 30, 30 + lb, haut0, (xs["cadre"], yN - 2.0 * R), COULEURS["cadre"], txt, tb, w)
        lignes_b = 1
    for q in ("ines", "malo"):
        if q in st["bulles"]:
            txt = st["bulles"][q]
            lb = min(bord - 30, largeur(txt, tb, 600) + 56)
            x0b = min(max(30, xs[q] - lb / 2), bord - lb)
            base.bulle_auto(t, x0b, x0b + lb, haut0 + lignes_b * pas_l, (xs[q], yN - 2.0 * R), COULEURS[q], txt, tb, w)


def scene_nuit(t, fmt, st):
    """Le 24 au soir : le planning est punaisé au mur du poste de soins ; Inès commence sa nuit, comme prévu."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    from respirer import horloge
    if fmt.nom == "large":
        R, yN, xi = 66, 360, 470
        planning(t, 780, y0 + 80, 1120, y0 + 330, 3, 3, "mur", 22, w)
        horloge(t, 150, y0 + 110, 46, (20, 0), w)
        with graine_fixe(t, 29):
            texte(t, 150, y0 + 186, "Le 24, 20 h", 21, 700, "middle")
        xb0, xb1 = 200, 740
    else:
        R, yN, xi = 66, 760, W * 0.5
        planning(t, W * 0.24, y0 + 230, W * 0.86, y0 + 470, 3, 3, "mur", 23, w)
        horloge(t, 90, y0 + 120, 44, (20, 0), w)
        with graine_fixe(t, 29):
            texte(t, 90, y0 + 194, "Le 24, 20 h", 22, 700, "middle")
        xb0, xb1 = 40, W - 40
    Personnage(t, xi, yN, R, "ciel", Pose(regard=0.5, sourcils="calmes", bouche="sourire"), tour=0.25).dessiner()
    bureau(t, xb0, xb1, yN + 1.75 * R, y1, w, tasse=True)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Un engagement clair", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Un engagement clair", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le planning des fêtes, dans une équipe soignante. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Un engagement", 56, 800, titre=True)
            texte(t, 36, 146, "clair", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Faire redire : étudié avec des patients, niveau C pour un accord.",
               "Qui fait quoi, pour quand : montré pour des buts personnels, niveau C.",
               "Demander ce qui gêne : une étude sur des embauches, niveau C."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Un engagement clair", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 52
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 372
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 128), (40, yb + 128)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Un « oui » seul ne suffit pas.", 27, 800)
            texte(t, 64, yb + 78, "Chacun redit ce qu'il fera, et pour quand.", 25, 500)
            texte(t, 64, yb + 110, "Puis l'accord est écrit et affiché.", 25, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 548 + j * 32, l, 23, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            planning(t, 930, 130, 1220, 340, 3, 3, "mur", 20, 2.6)
        else:
            texte(t, 36, 86, "Un engagement", 50, 800, titre=True)
            texte(t, 36, 146, "clair", 50, 800, titre=True)
            ts, y, x = 33, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Un « oui » seul ne suffit pas.", "Chacun redit, puis c'est affiché."]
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
    if plan == "reunion":
        scene_reunion(t, fmt, st)
    elif plan == "nuit":
        scene_nuit(t, fmt, st)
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


# ====================================================================== rendu

def _version():
    h = hashlib.md5()
    for f in (os.path.abspath(__file__), os.path.join(ICI, "appel_saed.py"), os.path.join(ICI, "ecouter_verifier.py"),
              os.path.join(ICI, "respirer.py"), *(os.path.join(ART, n) for n in ("feutre.py", "personnage.py"))):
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-engagement-clair-images"))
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
