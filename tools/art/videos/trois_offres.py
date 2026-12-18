"""Vidéo pas à pas de la fiche 9 « Ce qu'on peut échanger » : le premier client, trois offres de même valeur.

Scénario : tools/art/videos/trois_offres.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/trois_offres.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/trois_offres.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from a_table import pose_table, scene_table  # noqa: E402
from respirer import bureau, horloge  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-trois-offres")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "trois-offres"

base.ETAPES = [("Avant", "Avant : céder sans rien demander"), ("Priorités", "Classer ses priorités"),
               ("Trois offres", "Préparer trois offres de même valeur"), ("Son choix", "Laisser l'autre choisir"),
               ("Échanger", "Demander en retour ce qui compte")]
base.APRES = "Après : un contrat qui couvre les coûts"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"
PRIORITES = ["1. Couvrir les coûts.", "2. Une référence pour la suite.", "3. Le délai : souple."]
OFFRES = [("A", "12 000 €, livré en 2 mois."), ("B", "10 000 €, livré en 4 mois."), ("C", "14 000 €, avec un an d'assistance.")]

SCENES = [
    ("affiche", 3.5, "consult", 0, None, [(0, 3.5, "Le premier client | trouve le prix trop élevé.")]),
    ("avant", 10.0, "consult", 0, None, [(0, 3.4, "Sam baisse le prix de 20 %, | sans rien demander."),
                                         (3.4, 6.7, "Le client demande alors | une livraison plus rapide."),
                                         (6.7, 10.0, "Le contrat ne couvre | plus les coûts.")]),
    ("c1", 2.0, "feuille", 1, ("Étape 1", "Classer ses priorités"), []),
    ("e1", 6.0, "feuille", 1, None, [(0, 3.0, "Avant le rendez-vous, | Sam classe ses priorités."), (3.0, 6.0, "Ce qui compte peu : | le délai.")]),
    ("c2", 2.0, "feuille", 2, ("Étape 2", "Préparer trois offres de même valeur"), []),
    ("e2", 6.5, "feuille", 2, None, [(0, 3.2, "Trois offres, de même valeur | pour l'entreprise."), (3.2, 6.5, "Toutes couvrent les coûts.")]),
    ("c3", 2.0, "consult", 3, ("Étape 3", "Laisser l'autre choisir"), []),
    ("e3", 7.0, "consult", 3, None, [(0, 3.5, "Le client choisit B."), (3.5, 7.0, "Son choix montre ce qui compte : | le prix, plus que le délai.")]),
    ("c4", 2.0, "consult", 4, ("Étape 4", "Demander en retour ce qui compte"), []),
    ("e4", 7.0, "consult", 4, None, [(0, 3.5, "Sam demande en retour | ce qui compte pour l'entreprise."), (3.5, 7.0, "Une référence : | peu pour le client, | beaucoup pour Sam.")]),
    ("apres", 5.5, "consult", 5, None, [(0, 5.5, "Le contrat couvre les coûts. | Sam a une référence.")]),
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
    psy = dict(sourcils="calmes", bouche="neutre", tension=False)
    pat = dict(sourcils="calmes", bouche="neutre", tension=False)
    bulles, lignes, offres, present, date = {}, 0, 0, True, "Lundi"
    if nom in ("affiche", "apres"):
        psy.update(bouche="sourire")
        pat.update(bouche="sourire")
    elif nom == "avant":
        if tau < 3.4:
            psy.update(sourcils="inquiets", bouche=parle if tau < 2.8 else "neutre", geste="propose")
            bulles["psy"] = "D'accord, je baisse le prix de 20 %."
        elif tau < 6.7:
            pat.update(sourcils="hauts", bouche=parle if tau < 6.0 else "neutre", geste="parle")
            bulles["pat"] = "Et vous pouvez livrer plus vite ?"
        else:
            psy.update(sourcils="inquiets", bouche="ondulee", tension=True, geste="serrees")
            pat.update(bouche="sourire")
            bulles["psy"] = "Bon, d'accord."
    elif nom in ("c1", "e1"):
        lignes = 0 if nom == "c1" else min(3, 1 + int(tau / 1.2))
    elif nom in ("c2", "e2"):
        lignes = 3
        offres = 0 if nom == "c2" else min(3, 1 + int(tau / 1.3))
    elif nom in ("c3", "e3"):
        if nom == "e3":
            if tau < 2.4:
                psy.update(sourcils="hauts", bouche=parle, geste="propose")
                bulles["psy"] = "Voici trois offres. Laquelle vous convient ?"
            else:
                pat.update(sourcils="calmes", bouche=parle if tau < 5.0 else "sourire", geste="montre")
                bulles["pat"] = "La B : le prix compte plus que le délai."
    elif nom in ("c4", "e4"):
        if nom == "e4":
            if tau < 3.4:
                psy.update(sourcils="hauts", bouche=parle, geste="parle")
                bulles["psy"] = "Avec B, est-il possible de citer votre clinique comme référence ?"
            else:
                pat.update(bouche=parle if tau < 5.0 else "sourire", geste="propose")
                bulles["pat"] = "Oui, sans problème."
                psy.update(bouche="sourire")
    devis = nom in ("c3", "e3", "c4", "e4", "apres")
    st.update(psy=psy, pat=pat, bulles=bulles, lignes=lignes, offres=offres, choix=False, present=present, date=date, devis=devis)
    return st


# ====================================================================== dessin

def plan_feuille(t, fmt, st):
    """Gros plan : la feuille de Sam, préparée avant le rendez-vous ; ses priorités, puis trois offres de même valeur."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    t.piece([(0, y0), (W, y0), (W, y1), (0, y1)], "sable", w=0.0, lisse=False, encre=False)
    if fmt.nom == "large":
        x0, x1, ya, yb, ts = 300, 980, y0 + 30, y1 - 24, 28
    else:
        x0, x1, ya, yb, ts = 40, W - 40, y0 + 60, y1 - 100, 27
    t.piece([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], "#FFFFFF", w=w * 0.8, lisse=False)
    pas = ts * 1.75
    with graine_fixe(t, 33):
        y = ya + pas
        texte(t, x0 + 28, y, "Mes priorités", ts, 800)
        for k_, l in enumerate(PRIORITES):
            y += pas
            if st["lignes"] > k_:
                texte(t, x0 + 40, y, l, ts, 600, couleur=BLEU)
        y += pas * 1.3
        if st["lignes"] >= 3:
            texte(t, x0 + 28, y, "Trois offres", ts, 800)
        for k_, (lettre, l) in enumerate(OFFRES):
            y += pas * 1.15
            if st["offres"] > k_:
                t.piece(ellipse(x0 + 52, y - ts * 0.34, ts * 0.55, ts * 0.55, n=20), "menthe", w=1.8)
                texte(t, x0 + 52, y - ts * 0.34 + ts * 0.34, lettre, ts * 0.85, 800, "middle")
                for j, sous in enumerate(coupe(l, ts, x1 - x0 - 120, 600)):
                    texte(t, x0 + 88, y + j * ts * 1.15, sous, ts, 600, couleur=BLEU)
    stylo(t, x1 + 30 if fmt.nom == "large" else x1 - 190, yb - 40 if fmt.nom == "large" else yb + 60, 150, w)


def feuille_sur_table(t, cx, yc, b, R, w):
    """Le devis de Sam, une feuille A4 posée à plat (21 x 29,7 cm), trois lignes pour les trois offres."""
    u = R * 0.04
    fl, fp = 21 * u, 29.7 * u * 0.15
    x = cx + 0.1 * R
    pts = [(x - fl / 2 + 1.5 * u, yc - fp * 0.55), (x + fl / 2 + 1.5 * u, yc - fp * 0.6), (x + fl / 2, yc + fp * 0.5), (x - fl / 2, yc + fp * 0.55)]
    t.piece(pts, "#FFFFFF", w=w * 0.6, lisse=False)
    for k in (-0.25, 0.05, 0.35):
        t.trait([(x - fl * 0.32, yc + fp * k), (x + fl * 0.3, yc + fp * (k - 0.03))], w=w * 0.35, lisse=False, tremble=0.03)


def plan_consult(t, fmt, st):
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        R, sol, cx = 66, 597, W / 2
        horloge(t, 1150, y0 + 100, 34, (11, 0), w)
        tb, haut0, pas_l, zone = 22, y0 + 58, 64, (30, 1060)
    else:
        R, sol, cx = 74, 922, W / 2
        if not st["affiche"]:
            horloge(t, W - 70, y0 + 64, 36, (11, 0), w)
        tb, haut0, pas_l, zone = 23, y0 + 150, 84, (24, W - 24)
    t.trait([(0, sol), (W, sol)], w=2.4, tremble=0.5)
    p, q = st["psy"], st["pat"]
    tetes = scene_table(
        t, cx, sol, R,
        dict(couleur="ciel", pose=pose_table(p.get("geste", "posees"), sourcils=p["sourcils"], bouche=p["bouche"],
                                              tension=p.get("tension", False))),
        dict(couleur="peche", pose=pose_table(q.get("geste", "posees"), sourcils=q["sourcils"], bouche=q["bouche"],
                                               tension=q.get("tension", False)), carrure=1.08, present=st["present"]),
        sur_table=lambda t_, x0, x1, yc, b: feuille_sur_table(t_, cx, yc, b, R, w) if st.get("devis") else None)
    rang = 0
    for k_, cote, coul in (("psy", "gauche", "ciel"), ("pat", "droite", "peche")):
        if k_ in st["bulles"]:
            txt = st["bulles"][k_]
            x, yt = tetes[cote]
            lb = min(zone[1] - zone[0], largeur(txt, tb, 600) + 56)
            x0b = min(max(zone[0], x - lb / 2), zone[1] - lb)
            base.bulle_auto(t, x0b, x0b + lb, haut0 + rang * pas_l, (x, yt), coul, txt, tb, w)
            rang += 1


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Ce qui peut s'échanger"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le premier client d'une jeune entreprise. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Ce qui peut", 56, 800, titre=True)
            texte(t, 36, 144, "s'échanger", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Classer ses priorités, chercher celles de l'autre : des expériences, niveau B.",
               "Trois offres de même valeur, en même temps : six expériences, niveau B.",
               "Céder ce qui compte peu, contre ce qui compte beaucoup : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Ce qui peut s'échanger", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Céder sans rien demander appelle d'autres demandes.", 27, 800)
            texte(t, 64, yb + 78, "Le choix entre trois offres montre ce qui compte pour l'autre.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Ce qui peut", 50, 800, titre=True)
            texte(t, 36, 146, "s'échanger", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Céder sans rien demander", "appelle d'autres demandes."]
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
    if plan == "consult":
        plan_consult(t, fmt, st)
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-trois-offres-images"))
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
