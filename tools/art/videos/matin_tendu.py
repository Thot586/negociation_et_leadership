"""Vidéo pas à pas de la fiche 20 « En famille » : le matin tendu, repris le soir, au calme, en trois temps.

Scénario : tools/art/videos/matin_tendu.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/matin_tendu.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/matin_tendu.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from objets import tasse  # noqa: E402
from respirer import bureau, horloge  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-matin-tendu")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "matin-tendu"

base.ETAPES = [("Avant", "Avant : crier sur le moment"), ("Remarquer", "Dire ce que j'ai remarqué"),
               ("Difficile", "Demander ce qui est difficile"), ("Ensemble", "Chercher ensemble comment faire"),
               ("Merci", "Relever ce qui va bien")]
base.APRES = "Après : des matins plus calmes"
ETAPES = base.ETAPES

SCENES = [
    ("affiche", 3.5, "maison", 0, None, [(0, 3.5, "Un matin tendu, | repris le soir, au calme.")]),
    ("avant", 9.5, "maison", 0, None, [(0, 3.2, "Chaque matin, Mia, 8 ans, | est en retard pour l'école."),
                                       (3.2, 6.4, "Alix crie."),
                                       (6.4, 9.5, "Mia pleure. | Le lendemain, même retard.")]),
    ("c1", 2.0, "maison", 1, ("Étape 1", "Dire ce que j'ai remarqué"), []),
    ("e1", 6.0, "maison", 1, None, [(0, 3.0, "Le soir, au calme, | loin du moment tendu."),
                                    (3.0, 6.0, "Un fait, | sans reproche.")]),
    ("c2", 2.0, "maison", 2, ("Étape 2", "Demander ce qui est difficile"), []),
    ("e2", 7.0, "maison", 2, None, [(0, 3.5, "Demander ce qui est | difficile pour elle."),
                                    (3.5, 7.0, "La vraie difficulté apparaît.")]),
    ("c3", 2.0, "maison", 3, ("Étape 3", "Chercher ensemble comment faire"), []),
    ("e3", 7.0, "maison", 3, None, [(0, 3.5, "Chercher une solution | pour les deux."),
                                    (3.5, 7.0, "La solution vient de Mia.")]),
    ("c4", 2.0, "maison", 4, ("Étape 4", "Relever ce qui va bien"), []),
    ("e4", 6.5, "maison", 4, None, [(0, 3.2, "Le lendemain, Mia est prête | à l'heure."),
                                    (3.2, 6.5, "Alix le remarque, | précisément.")]),
    ("apres", 5.5, "maison", 5, None, [(0, 5.5, "En une semaine, | les matins se calment.")]),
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
    alix = dict(sourcils="calmes", bouche="neutre", tension=False, regard=0.6)
    mia = dict(sourcils="calmes", bouche="neutre", tension=False, regard=-0.6)
    bulles = {}
    moment, heure, cartable, affaires = "soir", (19, 30), "sol", True
    if nom in ("affiche", "apres"):
        moment, heure, cartable, affaires = "matin", (7, 50), "pret", False
        alix.update(bouche="sourire")
        mia.update(bouche="grand_sourire" if nom == "apres" else "sourire")
    elif nom == "avant":
        moment, heure = "matin", (8, 15)
        if tau < 3.2:
            mia.update(sourcils="inquiets", bouche="ondulee", regard_y=0.6, regard=0.3)
            alix.update(sourcils="fronces", bouche="serree", tension=True, geste="serrees")
        elif tau < 6.4:
            alix.update(sourcils="fronces", bouche=parle if tau < 5.6 else "serree", tension=True, geste="insiste")
            bulles["alix"] = "Tu le fais exprès ! Demain, tu te débrouilles !"
            mia.update(sourcils="inquiets", bouche="triste")
        else:
            mia.update(sourcils="inquiets", bouche="triste", larmes=True)
            alix.update(sourcils="inquiets", bouche="serree")
    elif nom in ("c1", "e1"):
        if nom == "e1":
            alix.update(sourcils="calmes", bouche=parle if tau < 2.6 else "neutre", geste="propose")
            bulles["alix"] = "J'ai remarqué que les matins sont tendus."
    elif nom in ("c2", "e2"):
        if nom == "e2":
            if tau < 3.3:
                alix.update(sourcils="hauts", bouche=parle if tau < 2.6 else "neutre", geste="propose")
                bulles["alix"] = "Qu'est-ce qui est difficile pour toi, le matin ?"
            else:
                mia.update(sourcils="inquiets", bouche=parle if tau < 5.6 else "neutre", geste="parle")
                bulles["mia"] = "Je cherche mes affaires partout."
    elif nom in ("c3", "e3"):
        if nom == "e3":
            if tau < 3.3:
                alix.update(sourcils="hauts", bouche=parle if tau < 2.8 else "neutre", geste="propose")
                bulles["alix"] = "Comment s'y prendre, pour toi et pour moi ?"
            else:
                mia.update(sourcils="hauts", bouche=parle if tau < 5.4 else "sourire", geste="parle")
                bulles["mia"] = "Je prépare mon cartable le soir !"
                cartable = "pret" if tau > 5.0 else "sol"
                affaires = tau <= 5.0
    elif nom in ("c4", "e4"):
        moment, heure, cartable, affaires = "matin", (7, 50), "pret", False
        mia.update(bouche="sourire")
        if nom == "e4" and tau >= 3.2:
            alix.update(bouche=parle if tau < 5.6 else "sourire", geste="propose")
            bulles["alix"] = "Tu étais prête à l'heure. Merci."
    st.update(alix=alix, mia=mia, bulles=bulles, moment=moment, heure=heure, cartable=cartable, affaires=affaires)
    return st


# ====================================================================== dessin

def cartable_(t, cx, yb, L, w, ouvert=False):
    """Un cartable d'écolier : corps, rabat, fermoir, poignée ; posé sur sa base."""
    h = 0.78 * L
    x0, x1 = cx - L / 2, cx + L / 2
    t.trait([(cx - 0.18 * L, yb - h - 2), (cx - 0.12 * L, yb - h - 0.2 * L), (cx + 0.12 * L, yb - h - 0.2 * L), (cx + 0.18 * L, yb - h - 2)],
            w=w * 0.9, tremble=0.1)
    t.piece(rond((x0, yb - h, x1, yb), 0.1 * L), "jaune", w=w * 0.8)
    t.piece(rond((x0 + 0.04 * L, yb - h, x1 - 0.04 * L, yb - 0.45 * h), 0.08 * L), "jaune", w=w * 0.7)
    t.piece(rond((cx - 0.08 * L, yb - 0.52 * h, cx + 0.08 * L, yb - 0.4 * h), 0.02 * L), "gris", w=w * 0.6)


def affaires_(t, x0, yb, L, w):
    """Les affaires éparpillées : un cahier, une trousse, un livre, une chaussure."""
    t.piece([(x0, yb), (x0 + 0.5 * L, yb - 0.08 * L), (x0 + 0.52 * L, yb), ], "ciel", w=w * 0.6, lisse=False)
    t.piece(rond((x0 + 0.7 * L, yb - 0.14 * L, x0 + 1.15 * L, yb), 0.06 * L), "peche", w=w * 0.6)
    t.piece([(x0 + 1.3 * L, yb), (x0 + 1.3 * L, yb - 0.1 * L), (x0 + 1.8 * L, yb - 0.1 * L), (x0 + 1.8 * L, yb)], "sauge", w=w * 0.6, lisse=False)


def fenetre(t, x0, y0, x1, y1, moment, w):
    """Une fenêtre à deux battants : le jour le matin, le ciel du soir avec la lune."""
    t.piece([(x0 - 8, y0 - 8), (x1 + 8, y0 - 8), (x1 + 8, y1 + 12), (x0 - 8, y1 + 12)], "#FFFFFF", w=w * 0.8, lisse=False)
    fond = "ciel" if moment == "matin" else "lavande"
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fond, w=w * 0.7, lisse=False)
    xm = (x0 + x1) / 2
    t.trait([(xm, y0), (xm, y1)], w=w * 0.8, lisse=False, tremble=0.1)
    if moment == "matin":
        t.piece(ellipse(x0 + 0.28 * (x1 - x0), y0 + 0.32 * (y1 - y0), 0.1 * (x1 - x0), 0.1 * (x1 - x0), n=24), "jaune", w=w * 0.6)
    else:
        r = 0.09 * (x1 - x0)
        t.piece(ellipse(x1 - 0.28 * (x1 - x0), y0 + 0.3 * (y1 - y0), r, r, n=24), "jaune", w=w * 0.6)


def scene_maison(t, fmt, st):
    """La cuisine : Alix et Mia assises face à face à la table ronde ; Mia, 8 ans, sur une chaise d'adulte,
    les pieds qui ne touchent pas le sol, les coudes plus haut sur la table."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        R, sol, cx = 62, 597, 560
        fenetre(t, 980, y0 + 92, 1200, y0 + 270, st["moment"], w)
        horloge(t, 870, y0 + 158, 34, st["heure"], w)
        tb, haut0, pas_l, zone = 22, y0 + 58, 64, (30, 940)
        xc, Lc = 1080, 120
    else:
        R, sol, cx = 70, 922, 330
        if not st["affiche"]:
            fenetre(t, W * 0.58, y0 + 30, W * 0.92, y0 + 230, st["moment"], w)
            horloge(t, W * 0.22, y0 + 100, 40, st["heure"], w)
        tb, haut0, pas_l, zone = 23, y0 + 280, 70, (24, W - 24)
        xc, Lc = W - 50, 66
    t.trait([(0, sol), (W, sol)], w=2.4, tremble=0.5)
    a, m = st["alix"], st["mia"]
    tetes = scene_table(
        t, cx, sol, R,
        dict(couleur="ciel", pose=pose_table(a.get("geste", "posees"), regard=a["regard"], sourcils=a["sourcils"], bouche=a["bouche"],
                                              tension=a.get("tension", False))),
        dict(couleur="jaune", echelle=0.76, carrure=0.9,
             pose=pose_table(m.get("geste", "posees"), regard=-m["regard"], regard_y=m.get("regard_y", 0.0), sourcils=m["sourcils"],
                             bouche=m["bouche"], sueur=m.get("larmes", False), bras_dy=-0.36, jambes_courtes=True)),
        sur_table=(lambda t_, x0, x1, yc, b: tasse(t_, x0 + 0.42 * (x1 - x0), yc + 0.1 * b, R)) if st["moment"] == "matin" else None)
    # le cartable : par terre, ouvert, le matin d'avant ; prêt près de la porte une fois préparé la veille
    if st["cartable"] == "pret":
        cartable_(t, xc, sol - 2, Lc, w)
    elif st["affaires"]:
        if fmt.nom == "large":
            affaires_(t, 900, sol - 2, 90, w)
            cartable_(t, 1160, sol - 2, 90, w)
        else:
            cartable_(t, xc, sol - 2, Lc, w)
    for rang, (q, cote, coul) in enumerate((q_, c_, k_) for q_, c_, k_ in (("alix", "gauche", "ciel"), ("mia", "droite", "jaune"))
                                           if q_ in st["bulles"]):
        txt = st["bulles"][q]
        x, yt = tetes[cote]
        lb = min(zone[1] - zone[0], largeur(txt, tb, 600) + 56)
        x0b = min(max(zone[0], x - lb / 2), zone[1] - lb)
        base.bulle_auto(t, x0b, x0b + lb, haut0 + rang * pas_l, (x, yt), coul, txt, tb, w)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "En famille", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("En famille", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le matin tendu, avec Mia, 8 ans. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "En famille", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 120, 36 + lw, 164), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 150, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 150, "Cas fictif", 24, 500)


PREUVES_FIN = ["Les trois temps : un essai, avec des enfants de 7 à 14 ans qui s'opposent souvent, niveau C.",
               "Relever ce qui va bien : une méta-analyse des programmes pour les parents, niveau A."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "En famille", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Crier sur le moment ajoute de la tension.", 27, 800)
            texte(t, 64, yb + 78, "Au calme, la vraie difficulté apparaît, et la solution vient de l'enfant.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 520 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            cartable_(t, 1130, 330, 120, 2.6)
        else:
            texte(t, 36, 86, "En famille", 50, 800, titre=True)
            ts, y, x = 32, 172, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Crier sur le moment", "ajoute de la tension."]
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
    if plan == "maison":
        scene_maison(t, fmt, st)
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-matin-tendu-images"))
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
