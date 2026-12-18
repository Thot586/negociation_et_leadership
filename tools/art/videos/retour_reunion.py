"""Vidéo pas à pas de la fiche 14 « Débriefer et réparer » : après une réunion tendue, dix minutes de retour.

Scénario : tools/art/videos/retour_reunion.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/retour_reunion.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/retour_reunion.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
CACHE = os.path.join(tempfile.gettempdir(), "video-retour-reunion")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "retour-reunion"

base.ETAPES = [("Avant", "Avant : passer à autre chose"), ("Dix minutes", "Prendre dix minutes de retour"),
               ("Écouter", "Laisser dire ce qui a blessé"), ("Le tort", "Reconnaître le tort précis"),
               ("Changer", "Dire ce qui change, puis le faire")]
base.APRES = "Après : une réunion plus courte"
ETAPES = base.ETAPES
COULEURS = {"cadre": "sable", "inf1": "ciel", "inf2": "sauge"}
BLEU = "#1f3f8f"

SCENES = [
    ("affiche", 3.5, "reunion", 0, None, [(0, 3.5, "Après une réunion tendue, | dix minutes de retour.")]),
    ("avant", 9.0, "reunion", 0, None, [(0, 3.0, "La réunion sur l'été s'est mal passée. | Le ton est monté."),
                                        (3.0, 6.0, "La cadre passe à autre chose."),
                                        (6.0, 9.0, "À la réunion suivante, | la même tension revient.")]),
    ("c1", 2.0, "reunion", 1, ("Étape 1", "Prendre dix minutes de retour"), []),
    ("e1", 7.0, "reunion", 1, None, [(0, 3.5, "Le lendemain, | dix minutes de retour."),
                                     (3.5, 7.0, "Ce qui a marché, | puis ce qui change.")]),
    ("c2", 2.0, "reunion", 2, ("Étape 2", "Laisser dire ce qui a blessé"), []),
    ("e2", 6.5, "reunion", 2, None, [(0, 3.2, "Laisser dire ce qui a blessé."),
                                     (3.2, 6.5, "Écouter, sans se défendre.")]),
    ("c3", 2.0, "reunion", 3, ("Étape 3", "Reconnaître le tort précis"), []),
    ("e3", 6.5, "reunion", 3, None, [(0, 3.2, "Reconnaître le tort précis."),
                                     (3.2, 6.5, "Sans « mais » : une excuse, | pas une justification.")]),
    ("c4", 2.0, "reunion", 4, ("Étape 4", "Dire ce qui change, puis le faire"), []),
    ("e4", 6.5, "reunion", 4, None, [(0, 3.2, "Dire ce qui change."),
                                     (3.2, 6.5, "Puis le faire, | dès la réunion suivante.")]),
    ("apres", 6.0, "reunion", 5, None, [(0, 3.0, "La réunion suivante | commence par les chiffres."),
                                        (3.0, 6.0, "Elle dure moitié moins.")]),
    ("fin", 6.5, "fin", 5, None, []),
]


def debuts():
    d, t = {}, 0.0
    for nom, duree, *_ in SCENES:
        d[nom] = t
        t += duree
    return d, t


ORDRE = ("Effectifs de l'été", [("1. Remplacements", None), ("2. Absences", None)])
RETOUR = "Retour, 10 minutes"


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
    calme = dict(sourcils="calmes", bouche="neutre", tension=False)
    v = {q: dict(calme) for q in COULEURS}
    bulles = {}
    tableau = (RETOUR, [("Ce qui a marché ?", None), ("Ce qui change ?", None)])
    if nom in ("affiche", "apres"):
        tableau = ("Effectifs de l'été", [("1. Les chiffres, envoyés hier", BLEU), ("2. Remplacements", None), ("3. Absences", None)])
        v = {q: dict(sourcils="calmes", bouche="sourire", tension=False) for q in COULEURS}
    elif nom == "avant":
        tableau = ORDRE if tau < 6.0 else ("Réunion suivante", ORDRE[1])
        v = {q: dict(sourcils="fronces", bouche="serree", tension=True) for q in COULEURS}
        if 3.0 <= tau < 6.0:
            v["cadre"] = dict(sourcils="hauts", bouche=parle if tau < 5.0 else "serree", tension=False)
            bulles["cadre"] = "C'est réglé, passons à autre chose."
    elif nom in ("c1", "e1"):
        if nom == "e1":
            if tau < 3.5:
                v["cadre"] = dict(sourcils="hauts", bouche=parle, tension=False)
                bulles["cadre"] = "Dix minutes de retour : qu'est-ce qui a marché ?"
            else:
                v["inf2"] = dict(sourcils="calmes", bouche=parle if tau < 5.5 else "sourire", tension=False)
                bulles["inf2"] = "L'accord sur les remplacements."
            if tau > 4.5:
                tableau = (RETOUR, [("Ce qui a marché ?", None), ("Les remplacements.", BLEU), ("Ce qui change ?", None)])
    elif nom in ("c2", "e2", "c3", "e3", "c4", "e4"):
        lignes = [("Ce qui a marché ?", None), ("Les remplacements.", BLEU), ("Ce qui change ?", None)]
        if nom == "e2":
            v["inf1"] = dict(sourcils="inquiets", bouche=parle if tau < 4.5 else "serree", tension=False)
            bulles["inf1"] = "Je me suis sentie accusée quand j'ai parlé des absences."
            v["cadre"] = dict(sourcils="calmes", bouche="neutre", tension=False)
        elif nom == "e3":
            v["cadre"] = dict(sourcils="inquiets", bouche=parle if tau < 4.5 else "neutre", tension=False)
            bulles["cadre"] = "Vous vous êtes sentie accusée par ma faute. Je le regrette."
            if tau > 4.5:
                v["inf1"] = dict(sourcils="calmes", bouche="sourire", tension=False)
        elif nom == "e4":
            v["cadre"] = dict(sourcils="calmes", bouche=parle if tau < 4.0 else "sourire", tension=False)
            bulles["cadre"] = "La prochaine fois : les chiffres d'abord, envoyés la veille."
            if tau > 3.0:
                lignes = lignes + [("Les chiffres d'abord, envoyés la veille.", BLEU)]
        tableau = (RETOUR, lignes)
    st.update(v=v, bulles=bulles, tableau=tableau)
    return st


# ====================================================================== dessin

def tableau_blanc(t, x0, y0, x1, y1, contenu, taille, w):
    """Le tableau blanc de la salle de réunion, fixé au mur : cadre, rebord, feutre posé."""
    titre_, lignes = contenu
    L = x1 - x0
    t.piece([(x0 - 8, y0 - 8), (x1 + 8, y0 - 8), (x1 + 8, y1 + 4), (x0 - 8, y1 + 4)], "gris", w=w * 0.8, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w * 0.8, lisse=False)
    t.piece([(x0 - 14, y1 + 4), (x1 + 14, y1 + 4), (x1 + 14, y1 + 16), (x0 - 14, y1 + 16)], "gris", w=w * 0.7, lisse=False)
    t.piece([(x0 + 0.22 * L, y1 - 4), (x0 + 0.34 * L, y1 - 4), (x0 + 0.34 * L, y1 + 4), (x0 + 0.22 * L, y1 + 4)], "ciel", w=w * 0.5, lisse=False)
    with graine_fixe(t, 27):
        texte(t, x0 + 16, y0 + taille * 1.5, titre_, taille, 800)
        y = y0 + taille * 3.0
        for l, coul in lignes:
            for sous in coupe(l, taille * 0.92, L - 40, 600):
                texte(t, x0 + (30 if coul else 16), y, sous, taille * 0.92, 600, couleur=coul or "#141818")
                y += taille * 1.3


def scene_reunion(t, fmt, st):
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        R, yN = 52, 400
        xs = {"cadre": 200, "inf1": 470, "inf2": 740}
        tableau_blanc(t, 900, y0 + 130, 1230, y0 + 400, st["tableau"], 22, w)
        tb = 21
    else:
        R, yN = 50, 700
        xs = {"cadre": W * 0.18, "inf1": W * 0.5, "inf2": W * 0.82}
        dy = 140 if st["affiche"] else 0
        tableau_blanc(t, W * 0.13, y0 + 36 + dy, W * 0.87, y0 + 296 + dy, st["tableau"], 25, w)
        tb = 23
    tours = {"cadre": 0.4, "inf1": -0.1, "inf2": -0.35}
    for q, x in xs.items():
        vq = st["v"][q]
        Personnage(t, x, yN, R, COULEURS[q], Pose(regard=0.6 if q == "cadre" else -0.5, sourcils=vq["sourcils"], bouche=vq["bouche"],
                                                  tension=vq.get("tension", False)),
                   tour=tours[q], carrure=1.05 if q == "inf2" else 1.0).dessiner()
    bureau(t, 30 if fmt.nom == "large" else 20, (860 if fmt.nom == "large" else W - 20), yN + 1.75 * R, y1, w, tasse=False)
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
    for q in ("inf1", "inf2"):
        if q in st["bulles"]:
            txt = st["bulles"][q]
            lb = min(bord - 30, largeur(txt, tb, 600) + 56)
            x0b = min(max(30, xs[q] - lb / 2), bord - lb)
            base.bulle_auto(t, x0b, x0b + lb, haut0 + lignes_b * pas_l, (xs[q], yN - 2.0 * R), COULEURS[q], txt, tb, w)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Débriefer et réparer", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Débriefer et réparer", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Après une réunion tendue, dans une équipe soignante. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Débriefer", 56, 800, titre=True)
            texte(t, 36, 146, "et réparer", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Débriefer : une méta-analyse, sur des tâches de travail, niveau C ici.",
               "Reconnaître le tort précis : une méta-analyse sur le pardon, niveau A.",
               "Dire ce qui change, puis le faire : une étude, niveau C.",
               "En équipe, un retour guidé : niveau B."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Débriefer et réparer", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Passer à autre chose laisse la tension intacte.", 27, 800)
            texte(t, 64, yb + 78, "Dix minutes de retour font apparaître la cause.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 506 + j * 32, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Débriefer", 50, 800, titre=True)
            texte(t, 36, 146, "et réparer", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Passer à autre chose", "laisse la tension intacte."]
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
    t = ToileV(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "reunion":
        scene_reunion(t, fmt, st)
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-retour-reunion-images"))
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
