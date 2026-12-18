"""Vidéo pas à pas de la fiche 6 « Mon état et ce que je veux vraiment » : le salaire de Yaël, préparé en trois lignes.

Scénario : tools/art/videos/salaire_yael.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/salaire_yael.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/salaire_yael.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from respirer import bureau, horloge  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-salaire-yael")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "salaire-yael"

base.ETAPES = [("Avant", "Avant : arriver sans rien écrire"), ("Le but", "Écrire un but ambitieux"),
               ("Le seuil", "Écrire son seuil et son plan sans accord"), ("Viser", "Pendant : garder le but en tête"),
               ("Relire", "Après : relire son seuil")]
base.APRES = "Après : signer, satisfaite"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"

SCENES = [
    ("affiche", 3.5, "entretien", 0, None, [(0, 3.5, "Trois lignes écrites la veille, | pour un entretien sur le salaire.")]),
    ("avant", 10.0, "entretien", 0, None, [(0, 3.3, "Yaël n'a rien écrit. | Elle accepte la première offre."),
                                           (3.3, 6.6, "Un mois plus tard, un collègue | au même poste gagne 47 000 euros."),
                                           (6.6, 10.0, "Elle se sent piégée.")]),
    ("c1", 2.0, "feuille", 1, ("Étape 1", "Écrire un but ambitieux"), []),
    ("e1", 6.0, "feuille", 1, None, [(0, 3.0, "La veille, Yaël écrit son but."), (3.0, 6.0, "Un but ambitieux, | par écrit.")]),
    ("c2", 2.0, "feuille", 2, ("Étape 2", "Écrire son seuil et son plan sans accord"), []),
    ("e2", 7.0, "feuille", 2, None, [(0, 3.5, "Son seuil : le plus bas | qu'elle accepte."),
                                     (3.5, 7.0, "Sans accord, elle garde son poste, | à 42 000 euros.")]),
    ("c3", 2.0, "entretien", 3, ("Étape 3", "Pendant : garder le but en tête"), []),
    ("e3", 8.0, "entretien", 3, None, [(0, 4.0, "L'offre est sous son seuil. | Elle le dit."),
                                       (4.0, 8.0, "Elle garde son but en tête, | et donne ses raisons.")]),
    ("c4", 2.0, "feuille", 4, ("Étape 4", "Après : relire son seuil"), []),
    ("e4", 6.5, "feuille", 4, None, [(0, 3.2, "46 000 euros : d'abord déçue, | elle relit sa feuille."),
                                     (3.2, 6.5, "2 000 euros au-dessus | de son seuil.")]),
    ("apres", 5.0, "entretien", 5, None, [(0, 5.0, "Elle signe, satisfaite.")]),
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
    yael = dict(sourcils="calmes", bouche="neutre", tension=False)
    autre = dict(sourcils="calmes", bouche="neutre")
    bulles, autre_qui, feuille, lignes = {}, "fondatrice", True, 0
    if nom in ("affiche", "apres"):
        yael.update(bouche="sourire")
        autre.update(bouche="sourire")
        lignes = 4
    elif nom == "avant":
        feuille = False
        if tau < 3.3:
            autre.update(bouche=parle if tau < 2.0 else "sourire")
            if tau < 2.2:
                bulles["autre"] = "Je vous propose 43 000 euros."
            else:
                yael.update(bouche=parle if tau < 3.0 else "sourire")
                bulles["yael"] = "D'accord."
        else:
            autre_qui = "collegue"
            if tau < 6.6:
                autre.update(bouche=parle if tau < 5.4 else "neutre", sourcils="hauts")
                bulles["autre"] = "Moi, au même poste : 47 000."
                yael.update(sourcils="hauts", bouche="o")
            else:
                yael.update(sourcils="inquiets", bouche="triste", tension=True)
                autre.update(sourcils="inquiets")
    elif nom in ("c1", "e1"):
        lignes = 1 if (nom == "e1" and tau > 1.0) else 0
    elif nom in ("c2", "e2"):
        lignes = 1 if nom == "c2" else (2 if tau < 3.5 else 3)
    elif nom in ("c3", "e3"):
        lignes = 3
        if nom == "e3":
            if tau < 2.0:
                autre.update(bouche=parle)
                bulles["autre"] = "Je vous propose 43 000 euros."
            elif tau < 6.3:
                yael.update(sourcils="calmes", bouche=parle if tau < 5.8 else "neutre")
                bulles["yael"] = "C'est sous ce que je peux accepter. Je vise 48 000 euros, voici pourquoi."
            else:
                autre.update(bouche=parle, sourcils="hauts")
                bulles["autre"] = "Allons à 46 000."
    elif nom in ("c4", "e4"):
        lignes = 4 if (nom == "e4" and tau > 3.2) else 3
    st.update(yael=yael, autre=autre, autre_qui=autre_qui, bulles=bulles, feuille=feuille, lignes=lignes)
    return st


# ====================================================================== dessin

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


def plan_feuille(t, fmt, st):
    """Gros plan sur la feuille de Yaël, posée sur la table : trois lignes à la main, puis l'accord relu."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    t.piece([(0, y0), (W, y0), (W, y1), (0, y1)], "sable", w=0.0, lisse=False, encre=False)
    if fmt.nom == "large":
        x0, x1, ya, yb, ts = 300, 980, y0 + 30, y1 - 24, 34
    else:
        x0, x1, ya, yb, ts = 50, W - 50, y0 + 60, y1 - 60, 32
    t.piece([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], "#FFFFFF", w=w * 0.8, lisse=False)
    pas = ts * 1.9
    for k_ in range(1, int((yb - ya) / pas)):
        t.trait([(x0 + 14, ya + 20 + k_ * pas), (x1 - 14, ya + 20 + k_ * pas)], w=0.8, lisse=False, tremble=0.1)
    with graine_fixe(t, 33):
        texte(t, x0 + 30, ya + 20 + pas - 12, "Entretien de demain", ts, 800)
        items = [("But :", "48 000 €"), ("Seuil :", "44 000 €"), ("Sans accord :", "je garde mon poste.")]
        for k_, (lab, val) in enumerate(items):
            if st["lignes"] > k_:
                y = ya + 20 + (k_ + 2) * pas - 12
                texte(t, x0 + 30, y, lab, ts, 700)
                for j, sous in enumerate(coupe(val, ts, x1 - x0 - 60 - largeur(lab + " ", ts, 700), 600)):
                    texte(t, x0 + 30 + largeur(lab + " ", ts, 700), y + j * pas, sous, ts, 600, couleur=BLEU)
        if st["lignes"] >= 4:
            y = ya + 20 + (5 if fmt.nom == "large" else 6) * pas - 12
            t.piece(rond((x0 + 20, y - ts * 1.1, x1 - 20, y + ts * 1.3 + pas), 12), "sauge", w=2.0)
            texte(t, x0 + 34, y, "Accord : 46 000 €", ts, 800)
            texte(t, x0 + 34, y + pas, "2 000 € au-dessus du seuil.", ts * 0.92, 600, couleur=BLEU)
    stylo(t, x1 + 30 if fmt.nom == "large" else x1 - 190, yb - 40, 150, w)


def plan_entretien(t, fmt, st):
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    coul_autre = "peche" if st["autre_qui"] == "fondatrice" else "sauge"
    if fmt.nom == "large":
        R, yN, xy, xa = 60, 380, 330, 900
        horloge(t, 1205, y0 + 112, 34, (10, 0) if st["autre_qui"] == "fondatrice" else (12, 30), w)
        tb, haut0, pas_l, zone = 22, y0 + 92, 64, (30, W - 30)
        table = (130, 1150)
    else:
        R, yN, xy, xa = 58, 700, W * 0.27, W * 0.73
        if not st["affiche"]:
            horloge(t, W * 0.5, y0 + 120, 40, (10, 0) if st["autre_qui"] == "fondatrice" else (12, 30), w)
        tb, haut0, pas_l, zone = 23, y0 + 300, 84, (24, W - 24)
        table = (20, W - 20)
    y, a = st["yael"], st["autre"]
    Personnage(t, xy, yN, R, "ciel", Pose(regard=0.6, sourcils=y["sourcils"], bouche=y["bouche"], tension=y.get("tension", False)),
               tour=0.35).dessiner()
    Personnage(t, xa, yN, R, coul_autre, Pose(regard=-0.6, sourcils=a["sourcils"], bouche=a["bouche"]),
               tour=-0.35, carrure=1.05).dessiner()
    yt = yN + 1.75 * R
    bureau(t, table[0], table[1], yt, y1, w, tasse=False)
    if st["feuille"]:   # la feuille de Yaël, posée sur la table devant elle
        fx = xy + (0.9 * R if fmt.nom == "large" else 0.6 * R)
        t.piece([(fx, yt - 4), (fx + 1.6 * R, yt - 4), (fx + 1.5 * R, yt + 0.25 * R), (fx - 0.1 * R, yt + 0.25 * R)], "#FFFFFF", w=w * 0.6, lisse=False)
    rang = 0
    for q, x, coul in (("yael", xy, "ciel"), ("autre", xa, coul_autre)):
        if q in st["bulles"]:
            txt = st["bulles"][q]
            lb = min(zone[1] - zone[0], largeur(txt, tb, 600) + 56)
            x0b = min(max(zone[0], x - lb / 2), zone[1] - lb)
            base.bulle_auto(t, x0b, x0b + lb, haut0 + rang * pas_l, (x, yN - 2.0 * R), coul, txt, tb, w)
            rang += 1


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Ce que je veux vraiment"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 46, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 46, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le salaire de Yaël, dans une jeune entreprise. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Ce que je veux", 54, 800, titre=True)
            texte(t, 36, 144, "vraiment", 54, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Un but ambitieux, écrit : des méta-analyses, niveau A.",
               "Garder le but en tête, relire le seuil après : des expériences, niveau B.",
               "Le seuil et le plan sans accord : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Ce que je veux vraiment", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Sans seuil écrit, le premier chiffre devient le repère.", 27, 800)
            texte(t, 64, yb + 78, "Trois lignes la veille : un but, un seuil, un plan sans accord.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Ce que je veux", 50, 800, titre=True)
            texte(t, 36, 146, "vraiment", 50, 800, titre=True)
            ts, y, x = 30, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Sans seuil écrit,", "le premier chiffre", "devient le repère."]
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
    if plan == "entretien":
        plan_entretien(t, fmt, st)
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-salaire-yael-images"))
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
