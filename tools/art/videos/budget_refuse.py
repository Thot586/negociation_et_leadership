"""Vidéo pas à pas de la fiche 5 « Empathie et affirmation de soi » : le budget refusé, comprendre sans céder.

Scénario : tools/art/videos/budget_refuse.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/budget_refuse.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/budget_refuse.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
CACHE = os.path.join(tempfile.gettempdir(), "video-budget-refuse")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "budget-refuse"

base.ETAPES = [("Avant", "Avant : comprendre, et tout céder"), ("Redire", "Redire ce que j'ai compris"),
               ("Ma limite", "Dire ma limite, dans la même réponse"), ("Possible", "Demander ce qui serait possible"),
               ("Ensemble", "Construire la solution ensemble")]
base.APRES = "Après : l'outil est prêt à l'été"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"

SCENES = [
    ("affiche", 3.5, "consult", 0, None, [(0, 3.5, "Comprendre l'autre, | sans lui céder tout.")]),
    ("avant", 10.0, "consult", 0, None, [(0, 3.4, "Le partenaire refuse | le poste d'ingénieur."),
                                         (3.4, 6.7, "« Je comprends » | glisse vers « j'accepte »."),
                                         (6.7, 10.0, "Six mois plus tard, | l'outil prévu n'existe pas.")]),
    ("c1", 2.0, "consult", 1, ("Étape 1", "Redire ce que j'ai compris"), []),
    ("e1", 7.0, "consult", 1, None, [(0, 3.5, "Kim redit la contrainte, | et vérifie."), (3.5, 7.0, "La contrainte a une date de fin.")]),
    ("c2", 2.0, "consult", 2, ("Étape 2", "Dire ma limite, dans la même réponse"), []),
    ("e2", 6.0, "consult", 2, None, [(0, 3.0, "Comprendre ne veut pas dire | donner raison."), (3.0, 6.0, "Kim dit sa limite, | sans attaquer.")]),
    ("c3", 2.0, "consult", 3, ("Étape 3", "Demander ce qui serait possible"), []),
    ("e3", 7.0, "consult", 3, None, [(0, 3.5, "Demander ce qui serait | possible pour l'autre."), (3.5, 7.0, "Un mi-temps, | à partir de septembre.")]),
    ("c4", 2.0, "feuille", 4, ("Étape 4", "Construire la solution ensemble"), []),
    ("e4", 6.5, "feuille", 4, None, [(0, 3.2, "Kim propose de financer | le début."), (3.2, 6.5, "Le poste est financé à deux.")]),
    ("apres", 5.5, "consult", 5, None, [(0, 5.5, "Le poste est pourvu. | L'outil est prêt à l'été.")]),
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
    bulles, lignes, present, date = {}, 0, True, "Mars"
    if nom in ("affiche", "apres"):
        psy.update(bouche="sourire")
        pat.update(bouche="sourire")
        date = "Juillet" if nom == "apres" else "Mars"
        lignes = 2
    elif nom == "avant":
        if tau < 3.4:
            pat.update(sourcils="inquiets", bouche=parle if tau < 2.8 else "neutre")
            bulles["pat"] = "Le poste d'ingénieur dépasse notre budget."
        elif tau < 6.7:
            psy.update(sourcils="inquiets", bouche=parle if tau < 6.0 else "neutre")
            bulles["psy"] = "Je comprends tout à fait. Le projet se fera sans ingénieur."
        else:
            present, date = False, "Septembre"
            psy.update(sourcils="inquiets", bouche="ondulee", tension=True)
    elif nom in ("c1", "e1"):
        if nom == "e1":
            if tau < 3.3:
                psy.update(sourcils="hauts", bouche=parle if tau < 2.8 else "neutre")
                bulles["psy"] = "Ce poste dépasse votre budget de cette année. C'est bien ça ?"
            else:
                pat.update(sourcils="hauts", bouche=parle if tau < 5.6 else "neutre")
                bulles["pat"] = "Oui, notre budget est gelé jusqu'en septembre."
    elif nom in ("c2", "e2"):
        if nom == "e2":
            psy.update(sourcils="calmes", bouche=parle if tau < 2.4 else "neutre")
            bulles["psy"] = "Sans ingénieur, le projet ne tient pas."
    elif nom in ("c3", "e3"):
        if nom == "e3":
            if tau < 3.3:
                psy.update(sourcils="hauts", bouche=parle if tau < 2.6 else "neutre")
                bulles["psy"] = "Qu'est-ce qui serait possible pour vous ?"
            else:
                pat.update(sourcils="calmes", bouche=parle if tau < 5.4 else "sourire")
                bulles["pat"] = "Un mi-temps, à partir de septembre."
    elif nom in ("c4", "e4"):
        lignes = 0 if nom == "c4" else (1 if tau < 3.2 else 2)
    st.update(psy=psy, pat=pat, bulles=bulles, lignes=lignes, choix=False, present=present, date=date)
    return st


# ====================================================================== dessin

def plan_feuille(t, fmt, st):
    """Gros plan : la feuille du projet, posée sur la table ; le financement du poste sur l'année, partagé en deux."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    t.piece([(0, y0), (W, y0), (W, y1), (0, y1)], "sable", w=0.0, lisse=False, encre=False)
    if fmt.nom == "large":
        x0, x1, ya, yb, ts = 230, 1050, y0 + 40, y1 - 40, 30
    else:
        x0, x1, ya, yb, ts = 40, W - 40, y0 + 80, y1 - 120, 28
    t.piece([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], "#FFFFFF", w=w * 0.8, lisse=False)
    with graine_fixe(t, 33):
        texte(t, x0 + 30, ya + ts * 1.8, "Poste d'ingénieur, à mi-temps", ts, 800)
        mois = ["mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
        gx0, gx1 = x0 + 40, x1 - 40
        pas = (gx1 - gx0) / len(mois)
        yg = ya + ts * 4.2
        for k_, m in enumerate(mois):
            texte(t, gx0 + (k_ + 0.5) * pas, yg, m, ts * 0.62, 600, "middle")
        hb = ts * 1.5
        if st["lignes"] >= 1:
            t.piece([(gx0, yg + 14), (gx0 + 6 * pas, yg + 14), (gx0 + 6 * pas, yg + 14 + hb), (gx0, yg + 14 + hb)], "ciel", w=2.0, lisse=False)
            texte(t, gx0 + 3 * pas, yg + 14 + hb * 0.68, "L'équipe de Kim", ts * 0.75, 700, "middle")
        if st["lignes"] >= 2:
            t.piece([(gx0 + 6 * pas, yg + 14), (gx1, yg + 14), (gx1, yg + 14 + hb), (gx0 + 6 * pas, yg + 14 + hb)], "peche", w=2.0, lisse=False)
            texte(t, gx0 + 8 * pas, yg + 14 + hb * 0.68, "L'université", ts * 0.75, 700, "middle")
            texte(t, x0 + 30, yg + 14 + hb + ts * 2.0, "Financé à deux, sur l'année.", ts * 0.9, 600, couleur=BLEU)
    stylo(t, x1 + 30 if fmt.nom == "large" else x1 - 190, yb - 40 if fmt.nom == "large" else yb + 70, 150, w)


def plan_consult(t, fmt, st):
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        R, yN, xp, xa = 60, 380, 330, 900
        horloge(t, 1150, y0 + 112, 34, (14, 0), w)
        with graine_fixe(t, 35):
            texte(t, 1150, y0 + 172, st["date"], 19, 700, "middle")
        tb, haut0, pas_l, zone = 22, y0 + 92, 64, (30, 1060)
        table = (130, 1150)
    else:
        R, yN, xp, xa = 58, 700, W * 0.27, W * 0.73
        if not st["affiche"]:
            horloge(t, W * 0.5, y0 + 110, 40, (14, 0), w)
            with graine_fixe(t, 35):
                texte(t, W * 0.5, y0 + 180, st["date"], 22, 700, "middle")
        tb, haut0, pas_l, zone = 23, y0 + 300, 84, (24, W - 24)
        table = (20, W - 20)
    p, q = st["psy"], st["pat"]
    Personnage(t, xp, yN, R, "ciel", Pose(regard=0.6, sourcils=p["sourcils"], bouche=p["bouche"], tension=p.get("tension", False)),
               tour=0.35).dessiner()
    if st["present"]:
        Personnage(t, xa, yN, R, "peche", Pose(regard=-0.6, sourcils=q["sourcils"], bouche=q["bouche"], tension=q.get("tension", False)),
                   tour=-0.35, carrure=1.08).dessiner()
    yt = yN + 1.75 * R
    bureau(t, table[0], table[1], yt, y1, w, tasse=False)
    rang = 0
    for k_, x, coul in (("psy", xp, "ciel"), ("pat", xa, "peche")):
        if k_ in st["bulles"]:
            txt = st["bulles"][k_]
            lb = min(zone[1] - zone[0], largeur(txt, tb, 600) + 56)
            x0b = min(max(zone[0], x - lb / 2), zone[1] - lb)
            base.bulle_auto(t, x0b, x0b + lb, haut0 + rang * pas_l, (x, yN - 2.0 * R), coul, txt, tb, w)
            rang += 1


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Empathie et affirmation de soi"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 46, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 46, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le budget refusé, dans une collaboration de recherche. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Empathie et", 52, 800, titre=True)
            texte(t, 36, 144, "affirmation de soi", 52, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Chercher ce que l'autre veut, et pourquoi : plusieurs expériences, niveau B.",
               "Dire ce que j'ai compris, puis ma limite : avis de praticiens, niveau D.",
               "Comprendre ne veut pas dire donner raison : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Empathie et affirmation de soi", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "« Je comprends » ne veut pas dire « j'accepte ».", 27, 800)
            texte(t, 64, yb + 78, "Redire la contrainte, dire sa limite, chercher ensemble.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Empathie et", 48, 800, titre=True)
            texte(t, 36, 146, "affirmation de soi", 48, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Comprendre ne veut pas", "dire donner raison."]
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-budget-refuse-images"))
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
