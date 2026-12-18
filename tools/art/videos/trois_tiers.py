"""Vidéo pas à pas de la fiche 21 « Dans une jeune entreprise » : trois amis, trois tiers, et cinq réponses écrites.

Scénario : tools/art/videos/trois_tiers.md. Outils communs : ecouter_verifier.py, appel_saed.py, a_table.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/trois_tiers.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/trois_tiers.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from ecouter_verifier import (FORMATS, PAPIER, ToileV, carton, coche, coupe, graine_fixe, largeur, polices, rond,  # noqa: E402
                              sous_titre, texte)
from feutre import ellipse  # noqa: E402
from a_table import scene_equipe  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-trois-tiers")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "trois-tiers"

base.ETAPES = [("Avant", "Avant : « Entre amis, pas besoin d'écrit »"), ("Les parts", "Les parts : qui a combien, et quand"),
               ("Les rôles", "Les rôles : qui décide quoi"), ("Temps, argent", "Le temps et l'argent de chacun"),
               ("Le départ", "Le départ et le temps partiel")]
base.APRES = "Après : la règle s'applique"
ETAPES = base.ETAPES

# Le tableau : (thème, réponse écrite, étape à partir de laquelle la réponse est écrite)
REPONSES = [("Parts", "1/3 chacun, acquis sur 4\u00a0ans", 1),
            ("Rôles", "Nour produit, Hugo ventes, Paul comptes", 2),
            ("Temps", "5 jours par semaine chacun", 3),
            ("Argent", "pas de salaire la 1re\u00a0année", 3),
            ("Départ", "si temps partiel, parts acquises moins vite", 4)]

SCENES = [
    ("affiche", 3.5, "reunion", 0, None, [(0, 3.5, "Trois amis, trois tiers, | et cinq réponses écrites.")]),
    ("avant", 10.0, "reunion", 0, None, [(0, 3.4, "Trois amis, trois tiers. | Rien n'est écrit."),
                                         (3.4, 6.7, "Un an plus tard, Paul passe | à deux jours par semaine."),
                                         (6.7, 10.0, "Il garde son tiers. | La dispute casse l'amitié.")]),
    ("c1", 2.0, "reunion", 1, ("Étape 1", "Les parts : qui a combien, et quand"), []),
    ("e1", 6.5, "reunion", 1, None, [(0, 3.2, "Le premier mois, | les parts sont écrites."), (3.2, 6.5, "Elles s'acquièrent | sur quatre ans.")]),
    ("c2", 2.0, "reunion", 2, ("Étape 2", "Les rôles : qui décide quoi"), []),
    ("e2", 6.5, "reunion", 2, None, [(0, 3.2, "Chacun dit ce qu'il décide."), (3.2, 6.5, "Et qui tranche | un désaccord.")]),
    ("c3", 2.0, "reunion", 3, ("Étape 3", "Le temps et l'argent de chacun"), []),
    ("e3", 6.5, "reunion", 3, None, [(0, 3.2, "Combien de jours | chacun travaille."), (3.2, 6.5, "Qui est payé, | et à partir de quand.")]),
    ("c4", 2.0, "reunion", 4, ("Étape 4", "Le départ et le temps partiel"), []),
    ("e4", 6.5, "reunion", 4, None, [(0, 3.2, "Prévoir un changement de vie, | avant qu'il arrive."),
                                     (3.2, 6.5, "Puis les trois signent | les cinq réponses.")]),
    ("apres", 6.0, "reunion", 5, None, [(0, 3.0, "Un an plus tard, | Paul passe à deux jours."),
                                        (3.0, 6.0, "La règle écrite s'applique. | Ils restent amis.")]),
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
    v = {q: dict(sourcils="calmes", bouche="neutre") for q in ("nour", "hugo", "paul")}
    bulles = {}
    ecrit, signe = 0, False
    if nom == "avant":
        if tau < 3.4:
            v["nour"] = dict(sourcils="hauts", bouche=parle if tau < 2.4 else "sourire", geste="propose")
            bulles["nour"] = "Un tiers chacun. Entre amis, pas besoin d'écrit."
            if tau > 1.6:
                v["hugo"] = dict(sourcils="calmes", bouche="sourire")
                v["paul"] = dict(sourcils="calmes", bouche="sourire")
                bulles["paul"] = "D'accord !"
        elif tau < 6.7:
            v["paul"] = dict(sourcils="calmes", bouche=parle if tau < 5.8 else "neutre", geste="parle")
            bulles["paul"] = "Je passe à deux jours par semaine. Je garde mon tiers."
            v["hugo"] = dict(sourcils="hauts", bouche="neutre")
            v["nour"] = dict(sourcils="inquiets", bouche="neutre")
        else:
            v["hugo"] = dict(sourcils="fronces", bouche="serree", geste="parle", tension=True)
            bulles["hugo"] = "Ce n'est pas juste !"
            v["paul"] = dict(sourcils="fronces", bouche="serree", tension=True)
            v["nour"] = dict(sourcils="inquiets", bouche="ondulee", tension=True)
    elif nom == "e1":
        ecrit = 1 if tau > 1.4 else 0
        v["nour"] = dict(sourcils="hauts", bouche=parle if tau < 4.8 else "neutre", geste="montre")
        bulles["nour"] = "Un tiers chacun, acquis sur quatre ans."
    elif nom == "e2":
        ecrit = 1
        if tau < 3.2:
            v["hugo"] = dict(sourcils="hauts", bouche=parle if tau < 2.6 else "neutre", geste="parle")
            bulles["hugo"] = "Moi, les ventes. Nour, le produit."
        else:
            ecrit = 2
            v["paul"] = dict(sourcils="hauts", bouche=parle if tau < 5.8 else "neutre", geste="parle")
            bulles["paul"] = "Moi, les comptes. Un désaccord se tranche par un vote."
    elif nom == "e3":
        ecrit = 2 if tau < 1.0 else 3
        if tau < 3.2:
            v["paul"] = dict(sourcils="hauts", bouche=parle if tau < 2.6 else "neutre", geste="parle")
            bulles["paul"] = "Cinq jours par semaine, chacun ?"
        else:
            v["nour"] = dict(sourcils="calmes", bouche=parle if tau < 5.8 else "neutre", geste="montre")
            bulles["nour"] = "Oui. Et aucun salaire la première année."
    elif nom == "e4":
        ecrit = 3
        if tau < 3.2:
            v["hugo"] = dict(sourcils="inquiets", bouche=parle if tau < 2.6 else "neutre", geste="parle")
            bulles["hugo"] = "Et si l'un des trois réduit son temps ?"
        else:
            ecrit = 4
            v["nour"] = dict(sourcils="calmes", bouche=parle if tau < 4.6 else "sourire", geste="montre")
            bulles["nour"] = "Ses parts s'acquièrent moins vite. Prêts à signer ?"
            if tau > 4.6:
                v["hugo"] = dict(sourcils="calmes", bouche="sourire")
                v["paul"] = dict(sourcils="calmes", bouche="sourire")
    elif nom in ("c2", "c3", "c4"):
        ecrit = {"c2": 1, "c3": 2, "c4": 3}[nom]
    elif nom == "affiche":
        ecrit, signe = 4, True
        v = {q: dict(sourcils="calmes", bouche="sourire") for q in ("nour", "hugo", "paul")}
    elif nom == "apres":
        ecrit, signe = 4, True
        if tau < 3.0:
            v["paul"] = dict(sourcils="calmes", bouche=parle if tau < 2.4 else "neutre", geste="parle")
            bulles["paul"] = "Je passe à deux jours par semaine."
        else:
            v["nour"] = dict(sourcils="calmes", bouche=parle if tau < 5.0 else "sourire", geste="montre")
            bulles["nour"] = "C'est prévu : tes parts s'acquièrent moins vite."
            if tau > 4.4:
                v["hugo"] = dict(sourcils="calmes", bouche="sourire")
                v["paul"] = dict(sourcils="calmes", bouche="sourire")
    st.update(v=v, bulles=bulles, ecrit=ecrit, signe=signe, questions=nom != "avant")
    return st


# ====================================================================== dessin

COULEURS = {"nour": "sauge", "hugo": "ciel", "paul": "sable"}


def signature(t, x, y, L, graine, w):
    """Une signature au feutre : quelques boucles liées, puis un trait qui souligne."""
    import math
    import random
    rnd = random.Random(graine)
    k = 3 + graine % 2
    a = L / (2 * math.pi * k) * 1.35
    hb = 0.22 * L * (0.85 + 0.3 * rnd.random())
    pts = []
    n = 70
    for i in range(n + 1):
        s_ = i / n
        ang = 2 * math.pi * k * s_
        pts.append((x + 0.12 * L + s_ * 0.72 * L - a * math.sin(ang), y - 4 - hb * (0.5 - 0.5 * math.cos(ang)) * (1 - 0.35 * s_)))
    t.trait(pts, w=w, lisse=True, tremble=0.2)
    t.trait([(x + 0.08 * L, y + 3), (x + 0.6 * L, y + 1), (x + 0.95 * L, y - 3)], w=w * 0.9, lisse=True, tremble=0.2)


def mise_en_page(ts, L):
    """Lignes de chaque réponse : le thème en gras, la réponse à la suite, puis à la ligne sur toute la largeur."""
    blocs = []
    for theme, rep, _ in REPONSES:
        lw = largeur(theme + " : ", ts, 800)
        lignes, cur, dispo = [], "", L - lw
        for m in rep.split(" "):
            essai = (cur + " " + m).strip()
            if cur and largeur(essai, ts, 600) > dispo:
                lignes.append(cur)
                cur, dispo = m, L
            else:
                cur = essai
        lignes.append(cur)
        blocs.append((lw, lignes))
    return blocs


def tableau_reponses(t, x0, y0, x1, y1, st, taille, w, support="tableau"):
    """Les cinq réponses. support « tableau » : le tableau blanc de la salle, écrit au feutre bleu étape par étape ;
    « mur » : la feuille imprimée et signée par les trois, punaisée au mur. Mise en page calculée sur les cinq réponses,
    pour que rien ne bouge quand une ligne s'ajoute."""
    L = x1 - x0
    marge = 14
    if support == "tableau":
        t.piece([(x0 - 8, y0 - 8), (x1 + 8, y0 - 8), (x1 + 8, y1 + 4), (x0 - 8, y1 + 4)], "gris", w=w * 0.8, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w * 0.8, lisse=False)
    if support == "tableau":
        t.piece([(x0 - 14, y1 + 4), (x1 + 14, y1 + 4), (x1 + 14, y1 + 16), (x0 - 14, y1 + 16)], "gris", w=w * 0.7, lisse=False)
        t.piece([(x0 + 0.22 * L, y1 - 4), (x0 + 0.34 * L, y1 - 4), (x0 + 0.34 * L, y1 + 4), (x0 + 0.22 * L, y1 + 4)], "ciel", w=w * 0.5, lisse=False)
    else:
        for xp in (x0 + 16, x1 - 16):
            t.piece(ellipse(xp, y0 + 2, 6.5, 6.5, n=16), "peche", w=1.6)
    if not st["questions"]:
        return
    ts = taille
    while True:
        blocs = mise_en_page(ts, L - 2 * marge)
        n = sum(len(lg) for _, lg in blocs)
        haut = ts * 1.9 + n * ts * 1.3 + len(blocs) * ts * 0.22 + (ts * 3.0 if support == "mur" else 0) + ts * 0.6
        if haut <= (y1 - y0) or ts <= 13:
            break
        ts -= 1
    encre = "#141818" if support == "mur" else "#1f3f8f"
    with graine_fixe(t, 27):
        y = y0 + ts * 1.5
        texte(t, x0 + marge, y, "Nos cinq réponses", ts * 1.05, 800)
        y += ts * 0.4
        for (theme, rep, etape), (lw, lignes) in zip(REPONSES, blocs):
            y += ts * 0.22
            for j, l in enumerate(lignes):
                y += ts * 1.3
                if j == 0:
                    texte(t, x0 + marge, y, theme + " :", ts, 800)
                if st["ecrit"] >= etape:
                    texte(t, x0 + marge + (lw if j == 0 else 0), y, l, ts, 600, couleur=encre)
        if support == "mur":
            ys = y1 - ts * 1.25
            pas = (L - 2 * marge) / 3
            for k, nom in enumerate(("Nour", "Hugo", "Paul")):
                xs = x0 + marge + k * pas
                if st["signe"]:
                    signature(t, xs, ys - 2, pas - 12, 41 + k, 1.5)
                t.trait([(xs, ys + 4), (xs + pas - 12, ys + 4)], w=0.8, lisse=False, tremble=0.1)
                texte(t, xs + (pas - 12) / 2, ys + 4 + ts * 0.95, nom, ts * 0.75, 600, "middle")


def scene_reunion(t, fmt, st):
    """La salle de l'entreprise : Hugo et Paul assis face au tableau blanc, Nour debout à côté.
    Dans l'affiche et un an plus tard, les réponses signées sont punaisées au mur à la place du tableau."""
    support = "mur" if st["signe"] else "tableau"
    if fmt.nom == "large":
        if support == "mur":
            tab = lambda t_: tableau_reponses(t_, 975, fmt.scene[0] + 105, 1245, fmt.scene[0] + 455, st, 19, 3.0, "mur")
        else:
            tab = lambda t_: tableau_reponses(t_, 948, fmt.scene[0] + 120, 1264, fmt.scene[0] + 430, st, 19, 3.0)
    else:
        dy = 120 if st["affiche"] else 0
        tab = lambda t_: tableau_reponses(t_, fmt.W * 0.08, fmt.scene[0] + 30 + dy, fmt.W * 0.92, fmt.scene[0] + 290 + dy,
                                          st, 23, 3.0, support)
    scene_equipe(t, fmt, st["v"], st["bulles"], COULEURS, ("hugo", "paul", "nour"), tab)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Trois amis, trois tiers", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Trois amis, trois tiers", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le partage d'une jeune entreprise, entre associés. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Trois amis,", 56, 800, titre=True)
            texte(t, 36, 146, "trois tiers", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["73 équipes sur 100 partagent les parts dès le premier mois : des observations.",
               "Les parts, les rôles, le temps, l'argent, par écrit : avis de praticiens, niveau D.",
               "Prévoir le départ d'un associé : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Trois amis, trois tiers", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Une règle écrite tôt évite une dispute plus tard.", 27, 800)
            texte(t, 64, yb + 78, "Cinq réponses, écrites et signées le premier mois.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Trois amis,", 50, 800, titre=True)
            texte(t, 36, 146, "trois tiers", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Une règle écrite tôt évite", "une dispute plus tard."]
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
              os.path.join(ICI, "respirer.py"), os.path.join(ICI, "a_table.py"), *(os.path.join(ART, n) for n in ("feutre.py", "personnage.py", "objets.py"))):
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-trois-tiers-images"))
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
