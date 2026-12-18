"""Vidéo pas à pas de la fiche 7 « Si on ne s'entend pas, et le pouvoir » : un seul investisseur.

Scénario : tools/art/videos/seul_investisseur.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py, a_table.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/seul_investisseur.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/seul_investisseur.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
CACHE = os.path.join(tempfile.gettempdir(), "video-seul-investisseur")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "seul-investisseur"

base.ETAPES = [("Avant", "Avant : une seule piste"), ("Lister", "Lister ce que je ferai sans accord"),
               ("Améliorer", "Améliorer la meilleure option"), ("Ma limite", "Dire sa limite, sans menacer"),
               ("Expliquer", "Expliquer, sans brandir son plan")]
base.APRES = "Après : Sam garde la direction"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"

SCENES = [
    ("affiche", 3.5, "table", 0, None, [(0, 3.5, "Le pouvoir se prépare | avant la rencontre.")]),
    ("avant", 10.0, "table", 0, None, [(0, 3.4, "Un seul fonds veut investir, | avec une clause."),
                                       (3.4, 6.7, "La clause permet de remplacer Sam | à la direction."),
                                       (6.7, 10.0, "Sans autre piste, Sam signe. | Un an plus tard, Sam perd la direction.")]),
    ("c1", 2.0, "feuille", 1, ("Étape 1", "Lister ce que je ferai sans accord"), []),
    ("e1", 6.5, "feuille", 1, None, [(0, 3.2, "Sans accord, l'entreprise | ferme dans 4 mois."), (3.2, 6.5, "Sam liste les autres pistes.")]),
    ("c2", 2.0, "feuille", 2, ("Étape 2", "Améliorer la meilleure option"), []),
    ("e2", 7.0, "feuille", 2, None, [(0, 3.5, "Un prêt d'honneur obtenu, | deux autres fonds contactés."), (3.5, 7.0, "Sans accord, l'entreprise | tient maintenant 7 mois.")]),
    ("c3", 2.0, "table", 3, ("Étape 3", "Dire sa limite, sans menacer"), []),
    ("e3", 6.5, "table", 3, None, [(0, 3.2, "Dire sa limite, | et ce qui convient."), (3.2, 6.5, "Sans menace, | sans parler des autres fonds.")]),
    ("c4", 2.0, "table", 4, ("Étape 4", "Expliquer, sans brandir son plan"), []),
    ("e4", 7.0, "table", 4, None, [(0, 3.5, "Sam explique sa raison."), (3.5, 7.0, "Le fonds propose | une autre solution.")]),
    ("apres", 6.0, "table", 5, None, [(0, 3.0, "La clause devient un siège | d'observateur."), (3.0, 6.0, "Sam signe, | et garde la direction.")]),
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
    sam = dict(sourcils="calmes", bouche="neutre", tension=False)
    fonds = dict(sourcils="calmes", bouche="neutre", tension=False)
    bulles, lignes, contrat = {}, 0, True
    if nom == "affiche":
        sam.update(bouche="sourire")
        fonds.update(bouche="sourire")
    elif nom == "avant":
        if tau < 3.4:
            fonds.update(sourcils="hauts", bouche=parle if tau < 2.8 else "neutre", geste="montre")
            bulles["fonds"] = "Voici notre proposition, avec cette clause."
        elif tau < 6.7:
            if tau < 5.0:
                sam.update(sourcils="inquiets", bouche=parle, geste="propose")
                bulles["sam"] = "J'aimerais retirer cette clause."
            else:
                fonds.update(sourcils="calmes", bouche=parle if tau < 6.3 else "neutre", geste="insiste")
                bulles["fonds"] = "C'est notre condition."
                sam.update(sourcils="inquiets")
        else:
            sam.update(sourcils="inquiets", bouche="ondulee", tension=True, geste="serrees")
    elif nom in ("c1", "e1"):
        lignes = 0 if nom == "c1" else (1 if tau < 3.2 else 3)
    elif nom in ("c2", "e2"):
        lignes = 3 if nom == "c2" else (5 if tau < 3.5 else 6)
    elif nom in ("c3", "e3"):
        if nom == "e3":
            sam.update(sourcils="calmes", bouche=parle if tau < 4.6 else "neutre", geste="propose")
            bulles["sam"] = "Cette clause, je ne peux pas l'accepter. Le reste me convient."
            fonds.update(sourcils="hauts")
    elif nom in ("c4", "e4"):
        if nom == "e4":
            if tau < 1.4:
                fonds.update(sourcils="hauts", bouche=parle)
                bulles["fonds"] = "Pourquoi ?"
            elif tau < 4.0:
                sam.update(bouche=parle, geste="parle")
                bulles["sam"] = "Je veux mener le projet que je vous présente."
            else:
                fonds.update(sourcils="calmes", bouche=parle if tau < 6.2 else "neutre", geste="propose")
                bulles["fonds"] = "Un siège d'observateur, à la place ?"
                sam.update(sourcils="hauts")
    elif nom == "apres":
        sam.update(bouche="sourire")
        fonds.update(bouche="sourire")
        if tau < 2.6:
            sam.update(bouche=parle)
            bulles["sam"] = "D'accord. Je signe."
    st.update(sam=sam, fonds=fonds, bulles=bulles, lignes=lignes, contrat=contrat)
    return st


# ====================================================================== dessin

PLAN = [("Sans accord", "l'entreprise ferme dans 4 mois."), ("Piste 1", "un prêt d'honneur ?"), ("Piste 2", "d'autres fonds ?")]
PLAN_MIEUX = [("Prêt d'honneur", "50 000 €, obtenu."), ("Autres fonds", "deux contactés, un rendez-vous."),
              ("Sans accord", "l'entreprise tient 7 mois.")]


def plan_feuille(t, fmt, st):
    """Gros plan : la feuille de Sam, « Si le fonds dit non » : ce que Sam fera sans accord, puis les pistes améliorées."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    t.piece([(0, y0), (W, y0), (W, y1), (0, y1)], "sable", w=0.0, lisse=False, encre=False)
    if fmt.nom == "large":
        x0, x1, ya, yb, ts = 260, 1020, y0 + 30, y1 - 24, 27
    else:
        x0, x1, ya, yb, ts = 36, W - 36, y0 + 60, y1 - 100, 26
    t.piece([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], "#FFFFFF", w=w * 0.8, lisse=False)
    pas = ts * 1.75
    with graine_fixe(t, 33):
        y = ya + pas
        texte(t, x0 + 28, y, "Si le fonds dit non", ts, 800)
        n = st["lignes"]
        lignes = PLAN if n <= 3 else PLAN_MIEUX
        k = n if n <= 3 else n - 3
        for idx, (lab, val) in enumerate(lignes):
            y += pas * 1.1
            if idx < k:
                texte(t, x0 + 40, y, lab + " :", ts, 800)
                for j_, sous in enumerate(coupe(val, ts, x1 - x0 - 80 - largeur(lab + " : ", ts, 800), 600)):
                    texte(t, x0 + 40 + largeur(lab + " : ", ts, 800), y + j_ * ts * 1.2, sous, ts, 600, couleur=BLEU)
                    if j_:
                        y += ts * 1.2
    stylo(t, x1 + 30 if fmt.nom == "large" else x1 - 190, yb - 40 if fmt.nom == "large" else yb + 60, 150, w)


def plan_rdv(t, fmt, st):
    """Sam et la personne du fonds, assises face à face ; la proposition d'investissement posée sur la table."""
    a, f = st["sam"], st["fonds"]
    bulles = [({"sam": "gauche", "fonds": "droite"}[k], txt) for k, txt in st["bulles"].items()]

    def sur_table(t_, cx, yc, b, R, w):
        if st["contrat"]:
            feuille(t_, cx + 0.3 * R, yc, b, R, w, lignes=3)

    plan_table(t, fmt, dict(couleur="ciel", **a), dict(couleur="sauge", carrure=1.06, **f), bulles,
               sur_table=sur_table, affiche=st["affiche"])


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Sans accord, et le pouvoir"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Un seul investisseur, pour une jeune entreprise. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Sans accord,", 56, 800, titre=True)
            texte(t, 36, 144, "et le pouvoir", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Une bonne solution de rechange : les négociateurs obtiennent plus, niveau C.",
               "Avec un plan solide, oser ouvrir : des expériences, niveau B.",
               "Vérifier que le plan tient vraiment : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Sans accord, et le pouvoir", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Sans autre piste, il est difficile de dire non.", 27, 800)
            texte(t, 64, yb + 78, "Sam n'a pas menacé : le plan a servi de repère, sans être brandi.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Sans accord,", 50, 800, titre=True)
            texte(t, 36, 146, "et le pouvoir", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Sans autre piste,", "il est difficile de dire non."]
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-seul-investisseur-images"))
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
