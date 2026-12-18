"""Vidéo pas à pas de la fiche 15 « Autorité, influence et sécurité psychologique » : la dose qui inquiète.

Scénario : tools/art/videos/dose_inquiete.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py, a_table.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/dose_inquiete.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/dose_inquiete.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from personnage import Bras, Personnage, Pose, miroir  # noqa: E402
from a_table import SOL_DEBOUT, bureau_droit, feuille, pose_debout  # noqa: E402
from objets import CM  # noqa: E402
from respirer import bureau, horloge  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-dose-inquiete")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "dose-inquiete"

base.ETAPES = [("Avant", "Avant : « Des questions ? » en partant"), ("Inviter", "Inviter nommément qui parle peu"),
               ("Ce que j'ignore", "Dire ce que j'ignore"), ("Merci", "Remercier, avant de corriger"),
               ("Vérifier", "Vérifier ensemble")]
base.APRES = "Après : le doute arrive à temps"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"
COULEURS = {"med": "peche", "ines": "ciel", "malo": "sauge"}

SCENES = [
    ("affiche", 3.5, "visite", 0, None, [(0, 3.5, "Oser dire un doute, | en équipe.")]),
    ("avant", 10.0, "visite", 0, None, [(0, 3.4, "Visite du matin. Inès a un doute | sur une dose."),
                                        (3.4, 6.7, "Le médecin repart déjà. | Inès se tait."),
                                        (6.7, 10.0, "La dose est donnée. | Le patient fait un malaise.")]),
    ("c1", 2.0, "visite", 1, ("Étape 1", "Inviter nommément qui parle peu"), []),
    ("e1", 6.5, "visite", 1, None, [(0, 3.2, "Inviter nommément | qui parle peu."), (3.2, 6.5, "Inès a une place | pour parler.")]),
    ("c2", 2.0, "visite", 2, ("Étape 2", "Dire ce que j'ignore"), []),
    ("e2", 7.0, "visite", 2, None, [(0, 3.5, "Le médecin dit | qu'il peut se tromper."), (3.5, 7.0, "Inès dit son doute.")]),
    ("c3", 2.0, "visite", 3, ("Étape 3", "Remercier, avant de corriger"), []),
    ("e3", 6.0, "visite", 3, None, [(0, 3.0, "Remercier d'abord."), (3.0, 6.0, "Le doute devient | une aide.")]),
    ("c4", 2.0, "feuille", 4, ("Étape 4", "Vérifier ensemble"), []),
    ("e4", 6.5, "feuille", 4, None, [(0, 3.2, "Ils vérifient ensemble | la prescription."), (3.2, 6.5, "La dose est corrigée.")]),
    ("apres", 6.5, "visite", 5, None, [(0, 3.2, "La semaine suivante, Malo | signale un doute, sans attendre."),
                                       (3.2, 6.5, "Personne n'a eu besoin | de poser la question.")]),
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
    v = {q: dict(sourcils="calmes", bouche="neutre", regard=0.6) for q in COULEURS}
    bulles, corrige, lignes = {}, False, 0
    if nom == "affiche":
        for q in v:
            v[q].update(bouche="sourire")
    elif nom == "avant":
        if tau < 3.4:
            v["med"].update(sourcils="hauts", bouche=parle if tau < 2.8 else "sourire", geste="propose")
            bulles["med"] = "Des questions ? Non ? Parfait."
            v["ines"].update(sourcils="inquiets")
        elif tau < 6.7:
            v["med"].update(regard=-0.7)
            v["ines"].update(sourcils="inquiets", bouche="serree", tension=True)
        else:
            v["ines"].update(sourcils="inquiets", bouche="triste")
            v["malo"].update(sourcils="inquiets", bouche="ondulee")
            v["med"].update(sourcils="inquiets", bouche="ondulee")
    elif nom in ("c1", "e1"):
        if nom == "e1":
            v["med"].update(sourcils="hauts", bouche=parle if tau < 2.8 else "neutre", geste="propose")
            bulles["med"] = "Inès, tu connais bien ce patient."
            v["ines"].update(sourcils="hauts")
    elif nom in ("c2", "e2"):
        if nom == "e2":
            if tau < 2.6:
                v["med"].update(sourcils="hauts", bouche=parle, geste="propose")
                bulles["med"] = "Je peux me tromper. Qu'est-ce que je ne vois pas ?"
            else:
                v["ines"].update(sourcils="inquiets", bouche=parle if tau < 6.4 else "neutre", geste="propose")
                bulles["ines"] = "La dose du lit 4 m'inquiète, avec son poids."
    elif nom in ("c3", "e3"):
        if nom == "e3":
            v["med"].update(sourcils="calmes", bouche=parle if tau < 2.4 else "sourire", geste="propose")
            bulles["med"] = "Merci de le dire. Vérifions."
            v["ines"].update(bouche="sourire")
    elif nom in ("c4", "e4"):
        lignes = 3
        corrige = nom == "e4" and tau > 2.4
    elif nom == "apres":
        if tau < 3.2:
            v["malo"].update(sourcils="hauts", bouche=parle, geste="propose")
            bulles["malo"] = "J'ai un doute sur le lit 2."
        else:
            v["med"].update(bouche=parle if tau < 5.6 else "sourire", geste="propose")
            bulles["med"] = "Merci de le dire. Je vérifie avec toi."
            v["malo"].update(bouche="sourire")
    st.update(v=v, bulles=bulles, corrige=corrige, lignes=lignes)
    return st


# ====================================================================== dessin

def barre_texte(t, x0, x1, y, ts):
    t.trait([(x0, y - ts * 0.32), (x1, y - ts * 0.38)], w=2.4, lisse=False, tremble=0.15)


PRESCRIPTION = [("Patient", "lit 4"), ("Poids", "48 kg")]


def plan_feuille(t, fmt, st):
    """Gros plan : la prescription du lit 4, vérifiée ensemble ; la dose calculée pour 80 kg est corrigée pour 48 kg."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    t.piece([(0, y0), (W, y0), (W, y1), (0, y1)], "sable", w=0.0, lisse=False, encre=False)
    if fmt.nom == "large":
        x0, x1, ya, yb, ts = 300, 980, y0 + 30, y1 - 24, 31
    else:
        x0, x1, ya, yb, ts = 40, W - 40, y0 + 60, y1 - 100, 29
    t.piece([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], "#FFFFFF", w=w * 0.8, lisse=False)
    pas = ts * 1.95
    with graine_fixe(t, 33):
        y = ya + pas
        texte(t, x0 + 28, y, "Prescription", ts, 800)
        for lab, val in PRESCRIPTION:
            y += pas
            texte(t, x0 + 40, y, lab + " :", ts, 800)
            texte(t, x0 + 40 + largeur(lab + " : ", ts, 800), y, val, ts, 600)
        y += pas
        lab = "Dose calculée pour :"
        texte(t, x0 + 40, y, lab, ts, 800)
        xv = x0 + 40 + largeur(lab + " ", ts, 800)
        texte(t, xv, y, "80 kg", ts, 600)
        if st["corrige"]:
            barre_texte(t, xv - 6, xv + largeur("80 kg", ts, 600) + 6, y, ts)
            texte(t, xv + largeur("80 kg", ts, 600) + 24, y, "48 kg", ts, 800, couleur=BLEU)
            y += pas
            texte(t, x0 + 40, y, "Vérifié ensemble, dose corrigée.", ts, 600, couleur=BLEU)
    stylo(t, x1 + 30 if fmt.nom == "large" else x1 - 190, yb - 40 if fmt.nom == "large" else yb + 60, 150, w)


def pose_debout_geste(geste="posees", **visage):
    """Debout, tourné vers la droite ; propose : la main ouverte vers l'autre."""
    bras = {}
    if geste == "propose":
        bras["bras_d"] = Bras((1.45, 1.35), (2.1, 0.95), "ouverte", angle_main=-30, pouce=-1)
        bras["devant"] = ("d", "g")
    return pose_debout(**visage, **bras)


def plan_visite(t, fmt, st):
    """La visite du matin, au poste de soins : le médecin d'un côté du bureau, Inès et Malo de l'autre, debout.
    Sur le bureau, la prescription du lit 4."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        R, sol = 52, 597
        xs = {"med": 340, "ines": 900, "malo": 1080}
        bx0, bx1 = 450, 790
        tb, haut0, pas_l, zone = 21, y0 + 60, 64, (24, W - 24)
        horloge(t, 110, y0 + 190, 32, (8, 30), w)
    else:
        R, sol = 48, 922
        xs = {"med": 92, "ines": 440, "malo": 638}   # assez d'écart pour que le geste de Malo ne touche pas Inès
        bx0, bx1 = 162, 362
        tb, haut0, pas_l, zone = 22, y0 + 330, 72, (24, W - 24)
        if not st["affiche"]:
            horloge(t, W / 2, y0 + 110, 40, (8, 30), w)
    t.trait([(0, sol), (W, sol)], w=2.4, tremble=0.5)
    y_top, prof = bureau_droit(t, bx0, bx1, sol, R)
    feuille(t, (bx0 + bx1) / 2, y_top - prof * 0.45, prof / 2, R, w, lignes=3)
    yN = sol - SOL_DEBOUT * R
    ordre = ("malo", "ines", "med")
    for q in ordre:
        vq = st["v"][q]
        p = pose_debout_geste(vq.get("geste", "posees"), regard=vq.get("regard", 0.6), sourcils=vq["sourcils"],
                              bouche=vq["bouche"], tension=vq.get("tension", False))
        if q != "med":
            p = miroir(p)
        Personnage(t, xs[q], yN, R, COULEURS[q], p, tour=0.4 if q == "med" else -0.4,
                   carrure=1.06 if q == "malo" else (1.04 if q == "med" else 1.0), taille=1.04 if q == "med" else 1.0).dessiner()
    for rang, q in enumerate([q for q in ("med", "ines", "malo") if q in st["bulles"]]):
        txt = st["bulles"][q]
        zw = zone[1] - zone[0]
        lb = min(zw, largeur(txt, tb, 600) + 56)
        if lb >= zw:
            n = len(coupe(txt, tb, zw - 36, 600))
            while lb > 200 and len(coupe(txt, tb, lb - 44, 600)) == n:
                lb -= 8
        x0b = min(max(zone[0], xs[q] - lb / 2), zone[1] - lb)
        base.bulle_auto(t, x0b, x0b + lb, haut0 + rang * pas_l, (xs[q], yN - 2.0 * R), COULEURS[q], txt, tb, w)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Oser dire un doute"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "La visite du matin, dans un service de soins. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Oser dire", 56, 800, titre=True)
            texte(t, 36, 144, "un doute", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Inviter à parler, remercier : une étude dans 23 services de soins, niveau C.",
               "Dire ce que j'ignore : des études sur les responsables humbles, niveau C.",
               "Ce sont des corrélations : la cause n'est pas démontrée."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Oser dire un doute", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "« Des questions ? » en partant ne laisse pas de place au doute.", 27, 800)
            texte(t, 64, yb + 78, "Inviter, demander, remercier : le doute arrive à temps.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Oser dire", 50, 800, titre=True)
            texte(t, 36, 146, "un doute", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Inviter, demander, remercier :", "le doute arrive à temps."]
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
    if plan == "visite":
        plan_visite(t, fmt, st)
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-dose-inquiete-images"))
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
