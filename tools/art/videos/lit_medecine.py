"""Vidéo pas à pas de la fiche 8 « L'autre et ceux qui comptent » : le lit en médecine.

Scénario : tools/art/videos/lit_medecine.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py, a_table.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/lit_medecine.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/lit_medecine.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
import math  # noqa: E402
from a_table import feuille, plan_table  # noqa: E402
from objets import CM  # noqa: E402
from respirer import bureau, horloge  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-lit-medecine")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "lit-medecine"

base.ETAPES = [("Avant", "Avant : contester sa demande"), ("Le besoin", "Chercher le besoin derrière la demande"),
               ("Redire", "Redire ce que j'ai compris"), ("Proposer", "Répondre au besoin"),
               ("Qui décide", "Savoir qui peut dire oui")]
base.APRES = "Après : un accord qui tient"
ETAPES = base.ETAPES

SCENES = [
    ("affiche", 3.5, "table", 0, None, [(0, 3.5, "Derrière un refus, | un besoin.")]),
    ("avant", 10.0, "table", 0, None, [(0, 3.4, "Un patient suivi en psychiatrie | a besoin d'un lit en médecine."),
                                       (3.4, 6.7, "Le psychiatre conteste. | La cadre refuse."),
                                       (6.7, 10.0, "Il force l'admission par la direction. | Les deux services se fâchent.")]),
    ("c1", 2.0, "table", 1, ("Étape 1", "Chercher le besoin derrière la demande"), []),
    ("e1", 7.0, "table", 1, None, [(0, 3.5, "Chercher ce qui inquiète | derrière le refus."), (3.5, 7.0, "Un souvenir précis apparaît.")]),
    ("c2", 2.0, "table", 2, ("Étape 2", "Redire ce que j'ai compris"), []),
    ("e2", 6.5, "table", 2, None, [(0, 3.2, "Redire le besoin, | avec ses mots."), (3.2, 6.5, "Puis vérifier.")]),
    ("c3", 2.0, "table", 3, ("Étape 3", "Répondre au besoin"), []),
    ("e3", 6.5, "table", 3, None, [(0, 3.2, "Une proposition | qui répond au besoin."), (3.2, 6.5, "Les deux veulent la même chose : | la sécurité de la nuit.")]),
    ("c4", 2.0, "table", 4, ("Étape 4", "Savoir qui peut dire oui"), []),
    ("e4", 7.0, "table", 4, None, [(0, 3.5, "Savoir qui peut | dire oui."), (3.5, 7.0, "Ils appellent ensemble | le chef de service.")]),
    ("apres", 6.0, "table", 5, None, [(0, 3.0, "Le patient est admis."), (3.0, 6.0, "L'équipe de nuit a | un numéro direct.")]),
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
    cadre = dict(sourcils="calmes", bouche="neutre", tension=False)
    bulles, telephone_, chef, numero = {}, False, None, False
    if nom == "affiche":
        psy.update(bouche="sourire")
        cadre.update(bouche="sourire")
        numero = True
    elif nom == "avant":
        if tau < 3.4:
            cadre.update(sourcils="fronces", bouche=parle if tau < 2.8 else "serree", geste="parle")
            bulles["cadre"] = "Pas de patient psychiatrique la nuit."
        elif tau < 6.7:
            if tau < 5.0:
                psy.update(sourcils="fronces", bouche=parle, geste="insiste")
                bulles["psy"] = "Il n'est pas dangereux, vous exagérez."
            else:
                cadre.update(sourcils="fronces", bouche=parle if tau < 6.2 else "serree", geste="serrees")
                bulles["cadre"] = "Ma réponse est non."
                psy.update(sourcils="fronces")
        else:
            psy.update(sourcils="fronces", bouche="serree", tension=True, geste="serrees")
            cadre.update(sourcils="fronces", bouche="serree", tension=True)
    elif nom in ("c1", "e1"):
        if nom == "e1":
            if tau < 2.8:
                psy.update(sourcils="hauts", bouche=parle, geste="propose")
                bulles["psy"] = "Qu'est-ce qui vous inquiète, la nuit ?"
            else:
                cadre.update(sourcils="inquiets", bouche=parle if tau < 6.4 else "neutre", geste="parle")
                bulles["cadre"] = "L'an dernier, une infirmière est restée seule avec un patient agité."
    elif nom in ("c2", "e2"):
        if nom == "e2":
            if tau < 4.4:
                psy.update(sourcils="hauts", bouche=parle, geste="propose")
                bulles["psy"] = "Vous craignez de rester seuls, sans savoir qui appeler. C'est ça ?"
            else:
                cadre.update(sourcils="calmes", bouche=parle if tau < 5.6 else "neutre")
                bulles["cadre"] = "Oui, c'est ça."
    elif nom in ("c3", "e3"):
        numero = nom == "e3"
        if nom == "e3":
            psy.update(sourcils="calmes", bouche=parle if tau < 4.4 else "neutre", geste="montre")
            bulles["psy"] = "L'équipe de liaison passe chaque soir. Et voici un numéro direct."
            cadre.update(bouche="sourire" if tau > 4.0 else "neutre")
    elif nom in ("c4", "e4"):
        numero = True
        if nom == "e4":
            if tau < 2.8:
                cadre.update(sourcils="hauts", bouche=parle, geste="parle")
                bulles["cadre"] = "Il faut l'accord du chef de service."
            else:
                telephone_ = True
                chef = "D'accord. Avec le passage du soir, je valide."
                psy.update(regard_y=0.5)
                cadre.update(regard_y=0.5, bouche="sourire" if tau > 5.6 else "neutre")
    elif nom == "apres":
        numero = True
        psy.update(bouche="sourire")
        cadre.update(bouche="sourire")
    st.update(psy=psy, cadre=cadre, bulles=bulles, telephone_=telephone_, chef=chef, numero=numero)
    return st


# ====================================================================== dessin

def telephone_a_plat(t, cx, yc, R, w):
    """Un téléphone posé à plat sur la table, haut-parleur allumé : petites ondes au-dessus."""
    u = R * CM
    L, P = 8 * u, 16 * u * 0.15
    t.piece([(cx - L / 2, yc - P / 2), (cx + L / 2, yc - P / 2 - 0.4 * u), (cx + L / 2 + 0.6 * u, yc + P / 2), (cx - L / 2 + 0.6 * u, yc + P / 2 + 0.4 * u)],
            "gris", w=w * 0.55, lisse=False)
    for k in range(3):
        r = (5 + 4 * k) * u
        pts = [(cx + r * math.cos(a), yc - 3 * u - r * 0.6 * math.sin(a)) for a in np.linspace(0.5, math.pi - 0.5, 8)]
        t.trait(pts, w=w * 0.4, lisse=False, tremble=0.03)


def plan_rdv(t, fmt, st):
    """Le bureau de la cadre de médecine : le psychiatre de liaison et la cadre, assis face à face.
    Le numéro direct, sur une feuille, puis le téléphone posé à plat, sur haut-parleur."""
    a, c = st["psy"], st["cadre"]
    bulles = [({"psy": "gauche", "cadre": "droite"}[k], txt) for k, txt in st["bulles"].items()]
    pos = {}

    def sur_table(t_, cx, yc, b, R, w):
        if st["numero"]:
            feuille(t_, cx - 0.45 * R, yc, b, R, w, lignes=2)
        if st["telephone_"]:
            telephone_a_plat(t_, cx + 0.35 * R, yc + 0.1 * b, R, w)
            pos["tel"] = (cx + 0.35 * R, yc - 0.2 * R)

    plan_table(t, fmt, dict(couleur="ciel", **a), dict(couleur="sable", carrure=1.02, **c), bulles,
               sur_table=sur_table, affiche=st["affiche"])
    if st["chef"] and "tel" in pos:
        from ecouter_verifier import largeur as lg
        grand = fmt.nom == "large"
        tb = 22 if grand else 23
        lb = min(fmt.W - 48, lg(st["chef"], tb, 600) + 56)
        x0b = min(max(24, pos["tel"][0] - lb / 2), fmt.W - 24 - lb)
        y0b = fmt.scene[0] + (58 if grand else 280)
        base.bulle_auto(t, x0b, x0b + lb, y0b, pos["tel"], "gris", st["chef"], tb, 3.0, equilibre=True)
        with graine_fixe(t, 73):
            texte(t, x0b + 4, y0b - 10, "Le chef de service, au téléphone", 17 if grand else 19, 700)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "L'autre et ceux qui comptent"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le lit en médecine, entre deux services. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "L'autre et ceux", 56, 800, titre=True)
            texte(t, 36, 144, "qui comptent", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Des points communs, souvent manqués des deux côtés : une méta-analyse, niveau A.",
               "Chercher le besoin derrière la demande : avis de praticiens, niveau D.",
               "Savoir qui décide, qui parle, qui peut bloquer : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "L'autre et ceux qui comptent", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Contester la demande durcit le refus.", 27, 800)
            texte(t, 64, yb + 78, "Chercher le besoin, puis savoir qui peut dire oui.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "L'autre et ceux", 50, 800, titre=True)
            texte(t, 36, 146, "qui comptent", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Contester la demande", "durcit le refus."]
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-lit-medecine-images"))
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
