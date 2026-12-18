"""Vidéo pas à pas de la fiche 1 « Posture de départ » : un associé qui hésite.

Scénario : tools/art/videos/associe_hesite.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py, a_table.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/associe_hesite.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/associe_hesite.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from a_table import feuille, plan_table  # noqa: E402
from objets import CM, nuage  # noqa: E402
from respirer import bureau, horloge  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-associe-hesite")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "associe-hesite"

base.ETAPES = [("Avant", "Avant : répondre tout de suite"), ("Mon but", "Noter son but, puis le mettre de côté"),
               ("Silence", "Se taire trois secondes"), ("Question", "Une question avant toute proposition"),
               ("Laisser finir", "Laisser finir, sans couper")]
base.APRES = "Après : un contrat signé à deux"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"

SCENES = [
    ("affiche", 3.5, "table", 0, None, [(0, 3.5, "Comprendre, | avant de répondre.")]),
    ("avant", 10.0, "table", 0, None, [(0, 3.4, "Un client veut signer | un gros contrat. Sam hésite."),
                                       (3.4, 6.7, "Alex répond tout de suite, | avec des chiffres."),
                                       (6.7, 10.0, "Sam signe à contrecœur. | L'équipe est vite débordée.")]),
    ("c1", 2.0, "feuille", 1, ("Étape 1", "Noter son but, puis le mettre de côté"), []),
    ("e1", 6.0, "feuille", 1, None, [(0, 3.0, "Avant d'en parler, | Alex note son but."), (3.0, 6.0, "Puis le met de côté, | le temps de comprendre.")]),
    ("c2", 2.0, "table", 2, ("Étape 2", "Se taire trois secondes"), []),
    ("e2", 6.5, "table", 2, None, [(0, 3.2, "Avant de répondre, | se taire trois secondes."), (3.2, 6.5, "Le silence laisse | de la place à Sam.")]),
    ("c3", 2.0, "table", 3, ("Étape 3", "Une question avant toute proposition"), []),
    ("e3", 6.5, "table", 3, None, [(0, 3.2, "Une question, | avant toute proposition."), (3.2, 6.5, "Une question ouverte : | Sam peut répondre librement.")]),
    ("c4", 2.0, "table", 4, ("Étape 4", "Laisser finir, sans couper"), []),
    ("e4", 7.5, "table", 4, None, [(0, 3.7, "Laisser finir, | sans couper."), (3.7, 7.5, "Le vrai point apparaît : | le délai.")]),
    ("apres", 6.5, "table", 5, None, [(0, 3.2, "Ils proposent au client | de livrer en dix semaines."), (3.2, 6.5, "Le client accepte. | Les deux associés signent.")]),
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
    alex = dict(sourcils="calmes", bouche="neutre", tension=False)
    sam = dict(sourcils="calmes", bouche="neutre", tension=False)
    bulles, compte, but_ecrit, but_de_cote, contrat = {}, 0, False, False, False
    if nom == "affiche":
        alex.update(bouche="sourire")
        sam.update(bouche="sourire")
        but_de_cote, contrat = True, True
    elif nom == "avant":
        if tau < 2.6:
            sam.update(sourcils="inquiets", bouche=parle if tau < 2.0 else "neutre", geste="parle")
            bulles["sam"] = "Je ne le sens pas."
        elif tau < 6.0:
            alex.update(sourcils="hauts", bouche=parle, geste="insiste")
            bulles["alex"] = "C'est trois mois de salaires. Refuser serait une erreur."
            sam.update(sourcils="fronces", bouche="serree")
        elif tau < 7.6:
            sam.update(sourcils="fronces", bouche=parle, geste="serrees")
            bulles["sam"] = "Je sais compter."
        else:
            sam.update(sourcils="inquiets", bouche="ondulee", tension=True, geste="serrees")
            alex.update(sourcils="inquiets")
    elif nom in ("c1", "e1"):
        but_ecrit = nom == "e1" and tau > 0.8
    elif nom in ("c2", "e2"):
        but_de_cote = True
        if nom == "e2":
            if tau < 2.4:
                sam.update(sourcils="inquiets", bouche=parle if tau < 2.0 else "neutre", geste="parle")
                bulles["sam"] = "Je ne le sens pas."
            else:
                compte = min(3, 1 + int((tau - 2.4) / 1.0))
                alex.update(sourcils="calmes", bouche="neutre", regard_y=0.2)
    elif nom in ("c3", "e3"):
        but_de_cote = True
        if nom == "e3":
            alex.update(sourcils="hauts", bouche=parle if tau < 2.6 else "neutre", geste="propose")
            bulles["alex"] = "Qu'est-ce qui te retient ?"
            sam.update(sourcils="hauts")
    elif nom in ("c4", "e4"):
        but_de_cote = True
        if nom == "e4":
            sam.update(sourcils="inquiets", bouche=parle if int(tau * 6) % 2 == 0 and tau < 6.5 else "neutre", geste="parle")
            bulles["sam"] = ("Le délai. Il faut livrer en six semaines." if tau < 3.7
                             else "Et l'équipe sort déjà d'un mois très chargé.")
            alex.update(sourcils="calmes", bouche="neutre")
    elif nom == "apres":
        but_de_cote, contrat = True, True
        if tau < 3.0:
            alex.update(bouche=parle, geste="propose")
            bulles["alex"] = "Proposons-lui dix semaines."
            sam.update(bouche="sourire")
        else:
            alex.update(bouche="sourire")
            sam.update(bouche="sourire")
    st.update(alex=alex, sam=sam, bulles=bulles, compte=compte, but_ecrit=but_ecrit, but_de_cote=but_de_cote, contrat=contrat)
    return st


# ====================================================================== dessin

def plan_feuille(t, fmt, st):
    """Gros plan : la feuille d'Alex, la veille ; son but écrit en une ligne."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    t.piece([(0, y0), (W, y0), (W, y1), (0, y1)], "sable", w=0.0, lisse=False, encre=False)
    if fmt.nom == "large":
        x0, x1, ya, yb, ts = 300, 980, y0 + 30, y1 - 24, 32
    else:
        x0, x1, ya, yb, ts = 40, W - 40, y0 + 60, y1 - 100, 31
    t.piece([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], "#FFFFFF", w=w * 0.8, lisse=False)
    pas = ts * 2.0
    with graine_fixe(t, 33):
        y = ya + pas
        texte(t, x0 + 28, y, "Rendez-vous avec Sam", ts, 800)
        y += pas * 1.3
        texte(t, x0 + 40, y, "Mon but :", ts, 800)
        if st["but_ecrit"]:
            for j_, l in enumerate(coupe("signer le contrat.", ts, x1 - x0 - 80 - largeur("Mon but : ", ts, 800), 600)):
                texte(t, x0 + 40 + largeur("Mon but : ", ts, 800), y + j_ * ts * 1.2, l, ts, 600, couleur=BLEU)
    stylo(t, x1 + 30 if fmt.nom == "large" else x1 - 190, yb - 40 if fmt.nom == "large" else yb + 60, 150, w)


def plan_rdv(t, fmt, st):
    """Alex et Sam, associés, assis face à face. Sur la table : la feuille d'Alex retournée, puis le contrat.
    Pendant le silence, un nuage au-dessus d'Alex compte jusqu'à trois."""
    a, s_ = st["alex"], st["sam"]
    bulles = [({"alex": "gauche", "sam": "droite"}[k], txt) for k, txt in st["bulles"].items()]

    def sur_table(t_, cx, yc, b, R, w):
        if st["but_de_cote"]:   # la feuille du but, retournée, au bord de la table
            u = R * CM
            x = cx - 0.62 * R
            t_.piece([(x - 9 * u, yc - 0.7 * b), (x + 9 * u, yc - 0.75 * b), (x + 9 * u, yc + 0.15 * b), (x - 9 * u, yc + 0.2 * b)],
                     "gris", w=w * 0.5, lisse=False)
        if st["contrat"]:
            feuille(t_, cx + 0.2 * R, yc, b, R, w, lignes=3)

    tetes = plan_table(t, fmt, dict(couleur="ciel", **a), dict(couleur="lavande", carrure=1.04, **s_), bulles,
                       sur_table=sur_table, affiche=st["affiche"])
    if st["compte"]:
        x, y = tetes["gauche"]
        grand = fmt.nom == "large"
        rx, ry = (70, 34) if grand else (66, 32)
        cx, cy = x + (36 if grand else 60), y - (70 if grand else 64)
        nuage(t, cx, cy, rx, ry, vers=(-0.35, 1), couleur="ciel", w=2.4)
        with graine_fixe(t, 71):
            texte(t, cx, cy + 9, "… ".join(str(k) for k in range(1, st["compte"] + 1)) + ("…" if st["compte"] < 3 else ""),
                  24 if grand else 26, 800, "middle")


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Posture de départ"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Un associé qui hésite, dans une jeune entreprise. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Posture", 56, 800, titre=True)
            texte(t, 36, 144, "de départ", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Laisser finir, sans couper : des expériences, niveau B.",
               "Trois secondes de silence : des négociations simulées, niveau B.",
               "Une question avant de proposer : une étude, niveau C.",
               "Noter son but, puis le mettre de côté : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Posture de départ", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Répondre tout de suite ferme la discussion.", 27, 800)
            texte(t, 64, yb + 78, "Se taire, demander, laisser finir : le vrai point apparaît.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Posture", 50, 800, titre=True)
            texte(t, 36, 146, "de départ", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Répondre tout de suite", "ferme la discussion."]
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
    if plan == "table":
        plan_rdv(t, fmt, st)
    elif plan == "feuille":
        plan_feuille(t, fmt, st)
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
              os.path.join(ICI, "respirer.py"), os.path.join(ICI, "a_table.py"), *(os.path.join(ART, n) for n in ("feutre.py", "personnage.py"))):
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-associe-hesite-images"))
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
