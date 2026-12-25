"""Vidéo pas à pas de la fiche 10 « Agrandir avant de partager, et la première offre » : le devis de la plateforme.

Scénario : tools/art/videos/devis_plateforme.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py, a_table.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/devis_plateforme.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/devis_plateforme.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from respirer import bureau, horloge  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-devis-plateforme")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "devis-plateforme"

base.ETAPES = [("Avant", "Avant : répondre dans son cadre"), ("Repères", "Préparer ses repères"),
               ("Je note", "Noter son chiffre, sans y répondre"), ("Le contenu", "Demander ce qui est compris"),
               ("Ajuster", "Revenir à son but, ajuster les sujets")]
base.APRES = "Après : toutes les analyses faites"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"
REPERES = [("Mon but", "25 000 €"), ("Autre devis", "30 000 €")]
DEVIS = [("Analyses", "22 000 €"), ("Stockage 5 ans", "9 000 €"), ("Rapport complet", "9 000 €")]

SCENES = [
    ("affiche", 3.5, "table", 0, None, [(0, 3.5, "Face au premier chiffre, | revenir à son but.")]),
    ("avant", 10.0, "table", 0, None, [(0, 3.4, "Le devis : 40 000 euros. | Le budget d'Ana : 25 000."),
                                       (3.4, 6.7, "Ana répond par un chiffre, | dans le cadre du devis."),
                                       (6.7, 10.0, "Ana accepte 36 000 euros. | Une partie de l'étude saute.")]),
    ("c1", 2.0, "feuille", 1, ("Étape 1", "Préparer ses repères"), []),
    ("e1", 6.0, "feuille", 1, None, [(0, 3.0, "Avant le rendez-vous, | Ana note son but."), (3.0, 6.0, "Elle demande un autre devis : | 30 000 euros, ailleurs.")]),
    ("c2", 2.0, "table", 2, ("Étape 2", "Noter son chiffre, sans y répondre"), []),
    ("e2", 6.5, "table", 2, None, [(0, 3.2, "Le premier chiffre | sert de repère."), (3.2, 6.5, "Ana ne répond pas | par un chiffre.")]),
    ("c3", 2.0, "table", 3, ("Étape 3", "Demander ce qui est compris"), []),
    ("e3", 7.0, "table", 3, None, [(0, 3.5, "Demander ce qui est compris | dans le prix."), (3.5, 7.0, "La réponse ouvre | d'autres sujets.")]),
    ("c4", 2.0, "table", 4, ("Étape 4", "Revenir à son but, ajuster les sujets"), []),
    ("e4", 7.0, "table", 4, None, [(0, 3.5, "Ana revient à son but, | avec sa raison."), (3.5, 7.0, "Ils retirent le stockage, | et allègent le rapport.")]),
    ("apres", 6.0, "feuille", 5, None, [(0, 3.0, "Accord à 28 000 euros."), (3.0, 6.0, "Toutes les analyses | prévues sont faites.")]),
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
    ana = dict(sourcils="calmes", bouche="neutre", tension=False)
    vend = dict(sourcils="calmes", bouche="neutre", tension=False)
    bulles, lignes, feuille, devis_sur_table, notes_sur_table = {}, 0, "reperes", True, True
    if nom == "affiche":
        ana.update(bouche="sourire")
        vend.update(bouche="sourire")
    elif nom == "avant":
        notes_sur_table = False
        if tau < 3.4:
            vend.update(sourcils="hauts", bouche=parle if tau < 2.8 else "neutre", geste="propose")
            bulles["vend"] = "Notre devis : 40 000 euros."
            ana.update(sourcils="inquiets")
        elif tau < 6.7:
            if tau < 5.0:
                ana.update(sourcils="inquiets", bouche=parle, geste="propose")
                bulles["ana"] = "C'est trop. Pouvez-vous faire 32 000 ?"
            else:
                vend.update(sourcils="hauts", bouche=parle if tau < 6.2 else "sourire", geste="parle")
                bulles["vend"] = "Coupons la poire en deux : 36 000."
                ana.update(sourcils="inquiets")
        else:
            ana.update(sourcils="inquiets", bouche="ondulee", tension=True, geste="serrees")
            vend.update(bouche="sourire")
    elif nom in ("c1", "e1"):
        lignes = 0 if nom == "c1" else (1 if tau < 3.0 else 2)
    elif nom in ("c2", "e2"):
        if nom == "e2":
            if tau < 2.6:
                vend.update(sourcils="hauts", bouche=parle, geste="propose")
                bulles["vend"] = "Notre devis : 40 000 euros."
            else:
                ana.update(bouche=parle if tau < 4.6 else "neutre", geste="montre")
                bulles["ana"] = "Je note votre chiffre."
    elif nom in ("c3", "e3"):
        if nom == "e3":
            if tau < 3.0:
                ana.update(sourcils="hauts", bouche=parle, geste="propose")
                bulles["ana"] = "Qu'est-ce qui est compris dans ce prix ?"
            else:
                vend.update(bouche=parle if tau < 6.2 else "neutre", geste="montre")
                bulles["vend"] = "Les analyses, le stockage pendant cinq ans, et un rapport complet."
    elif nom in ("c4", "e4"):
        if nom == "e4":
            if tau < 3.5:
                ana.update(bouche=parle, geste="parle")
                bulles["ana"] = "Le stockage, mon laboratoire l'a déjà. Mon budget est de 25 000 euros."
            else:
                vend.update(sourcils="calmes", bouche=parle if tau < 6.2 else "sourire", geste="propose")
                bulles["vend"] = "Sans le stockage, avec un rapport allégé : 28 000 euros."
                ana.update(bouche="sourire")
    elif nom == "apres":
        feuille = "devis"
        lignes = 1 if tau < 1.0 else 3
    st.update(ana=ana, vend=vend, bulles=bulles, lignes=lignes, feuille=feuille, notes=notes_sur_table, devis=devis_sur_table)
    return st


# ====================================================================== dessin

def barre_texte(t, x0, x1, y, ts):
    """Un trait de stylo qui barre une ligne."""
    t.trait([(x0, y - ts * 0.32), (x1, y - ts * 0.38)], w=2.4, lisse=False, tremble=0.15)


def plan_feuille(t, fmt, st):
    """Gros plan sur une feuille : les repères d'Ana, préparés la veille ; puis le devis final, corrigé au stylo."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    t.piece([(0, y0), (W, y0), (W, y1), (0, y1)], "sable", w=0.0, lisse=False, encre=False)
    if fmt.nom == "large":
        x0, x1, ya, yb, ts = 300, 980, y0 + 30, y1 - 24, 30
    else:
        x0, x1, ya, yb, ts = 40, W - 40, y0 + 60, y1 - 100, 29
    t.piece([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], "#FFFFFF", w=w * 0.8, lisse=False)
    pas = ts * 1.9
    with graine_fixe(t, 33):
        y = ya + pas
        if st["feuille"] == "reperes":
            texte(t, x0 + 28, y, "Rendez-vous avec la plateforme", ts, 800)
            for k_, (lab, val) in enumerate(REPERES):
                y += pas * 1.2
                texte(t, x0 + 40, y, lab + " :", ts, 800)
                if st["lignes"] > k_:
                    texte(t, x0 + 40 + largeur(lab + " : ", ts, 800), y, val, ts, 600, couleur=BLEU)
        else:
            texte(t, x0 + 28, y, "Devis : analyses pour l'étude", ts, 800)
            xv = x1 - 40
            for k_, (lab, val) in enumerate(DEVIS):
                y += pas
                texte(t, x0 + 40, y, lab, ts, 600)
                texte(t, xv, y, val, ts, 600, "end")
                if k_ == 1 and st["lignes"] >= 2:
                    barre_texte(t, x0 + 34, xv + 6, y, ts)
                if k_ == 2 and st["lignes"] >= 3:
                    barre_texte(t, x0 + 34, xv + 6, y, ts)
                    y += pas * 0.85
                    texte(t, x0 + 40, y, "Rapport allégé", ts, 600, couleur=BLEU)
                    texte(t, xv, y, "6 000 €", ts, 600, "end", couleur=BLEU)
            y += pas * 0.7
            t.trait([(x0 + 28, y - ts * 0.6), (x1 - 28, y - ts * 0.6)], w=1.6, lisse=False, tremble=0.15)
            y += pas * 0.4
            texte(t, x0 + 40, y, "Total", ts, 800)
            if st["lignes"] >= 3:
                texte(t, xv - largeur("28 000 €", ts, 800) - 30, y, "40 000 €", ts, 600, "end")
                barre_texte(t, xv - largeur("28 000 €", ts, 800) - 30 - largeur("40 000 €", ts, 600) - 6, xv - largeur("28 000 €", ts, 800) - 24, y, ts)
                texte(t, xv, y, "28 000 €", ts, 800, "end", couleur=BLEU)
            else:
                texte(t, xv, y, "40 000 €", ts, 800, "end")
    stylo(t, x1 + 30 if fmt.nom == "large" else x1 - 190, yb - 40 if fmt.nom == "large" else yb + 60, 150, w)


def plan_rdv(t, fmt, st):
    """Ana et la personne de la plateforme, assises face à face ; sur la table, le devis et les notes d'Ana."""
    a, v = st["ana"], st["vend"]
    bulles = [({"ana": "gauche", "vend": "droite"}[k], txt) for k, txt in st["bulles"].items()]

    def sur_table(t_, cx, yc, b, R, w):
        if st["notes"]:
            feuille(t_, cx - 0.8 * R, yc + 0.05 * b, b, R, w, lignes=2)
        if st["devis"]:
            feuille(t_, cx + 0.55 * R, yc - 0.15 * b, b, R, w, lignes=3)

    plan_table(t, fmt, dict(couleur="ciel", **a), dict(couleur="sauge", carrure=1.06, **v), bulles,
               sur_table=sur_table, affiche=st["affiche"])


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "La première offre"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le devis d'une plateforme d'analyses, pour une étude. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "La première", 56, 800, titre=True)
            texte(t, 36, 144, "offre", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Le premier chiffre tire le résultat : une méta-analyse, niveau A.",
               "Penser à un autre repère annule cet avantage : trois expériences, niveau B.",
               "Demander ce qui est compris dans le prix : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Face au premier chiffre", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Répondre par un chiffre garde son devis comme repère.", 27, 800)
            texte(t, 64, yb + 78, "Noter son chiffre, demander ce qu'il comprend, revenir à son but.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Face au premier", 50, 800, titre=True)
            texte(t, 36, 146, "chiffre", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Répondre par un chiffre", "garde son devis comme repère."]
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-devis-plateforme-images"))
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
