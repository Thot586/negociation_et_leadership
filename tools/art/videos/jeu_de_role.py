"""Vidéo pas à pas de la fiche 24 « S'entraîner et progresser » : le refus de permission, préparé en jeu de rôle.

Scénario : tools/art/videos/jeu_de_role.md. Outils communs : ecouter_verifier.py, appel_saed.py, a_table.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/jeu_de_role.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/jeu_de_role.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from a_table import feuille, plan_table  # noqa: E402
from objets import CM  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-jeu-de-role")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "jeu-de-role"

base.ETAPES = [("Avant", "Avant : sans préparation"), ("Facile", "Commencer facile : un patient déçu"),
               ("Difficile", "Puis la colère, puis la menace de partir"), ("Retour", "Un retour après chaque essai"),
               ("Le jour venu", "Le jour venu, la vraie scène")]
base.APRES = "Après : le refus tient"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"
ESSAIS = ["1. Un patient déçu", "2. Un patient en colère", "3. Il menace de partir", "Retour après chaque essai"]

SCENES = [
    ("affiche", 3.5, "chambre", 0, None, [(0, 3.5, "Trois essais la veille, | puis la vraie scène.")]),
    ("avant", 10.0, "chambre", 0, None, [(0, 3.4, "Inès doit annoncer un refus. | Elle n'a rien préparé."),
                                         (3.4, 6.7, "Face à la colère, | Inès cède."),
                                         (6.7, 10.0, "Il croit la sortie accordée. | Le soir, la déception est pire.")]),
    ("c1", 2.0, "salle", 1, ("Étape 1", "Commencer facile : un patient déçu"), []),
    ("e1", 6.5, "salle", 1, None, [(0, 3.2, "La veille, Inès s'entraîne | avec Malo."), (3.2, 6.5, "Premier essai, le plus facile : | un patient déçu.")]),
    ("c2", 2.0, "salle", 2, ("Étape 2", "Puis la colère, puis la menace de partir"), []),
    ("e2", 6.5, "salle", 2, None, [(0, 3.2, "Puis plus difficile : la colère, | et la menace de partir."), (3.2, 6.5, "Inès écoute, | sans céder.")]),
    ("c3", 2.0, "salle", 3, ("Étape 3", "Un retour après chaque essai"), []),
    ("e3", 6.5, "salle", 3, None, [(0, 3.2, "Après chaque essai, | une minute de retour."), (3.2, 6.5, "Ce qui marche, | et ce qui change.")]),
    ("c4", 2.0, "chambre", 4, ("Étape 4", "Le jour venu, la vraie scène"), []),
    ("e4", 6.5, "chambre", 4, None, [(0, 3.2, "Le jour venu, Inès explique, | et écoute la colère."), (3.2, 6.5, "Elle propose de revoir | le médecin, demain.")]),
    ("apres", 6.0, "chambre", 5, None, [(0, 3.0, "Le refus tient. | Le patient se sent entendu."), (3.0, 6.0, "Il garde une voie : | revoir le médecin.")]),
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
    ines = dict(sourcils="calmes", bouche="neutre")
    autre = dict(sourcils="calmes", bouche="neutre")   # Malo dans la salle, le patient dans la chambre
    bulles = []
    coches = 0
    if nom == "affiche":
        ines.update(bouche="sourire")
        autre.update(bouche="sourire")
    elif nom == "avant":
        if tau < 3.4:
            autre = dict(sourcils="fronces", bouche=parle if tau < 2.6 else "serree", tension=True, geste="insiste")
            bulles.append(("droite", "Une semaine que j'attends cette sortie !"))
            ines.update(sourcils="inquiets")
        elif tau < 6.7:
            ines = dict(sourcils="inquiets", bouche=parle if tau < 5.8 else "ondulee", geste="propose")
            bulles.append(("gauche", "Bon, je vais voir ce que je peux faire."))
            autre.update(sourcils="hauts")
        else:
            autre.update(bouche="sourire")
            ines.update(sourcils="inquiets", bouche="ondulee")
    elif nom == "e1":
        if tau < 3.0:
            autre = dict(sourcils="hauts", bouche=parle if tau < 2.4 else "neutre", geste="parle")
            bulles.append(("droite", "Je joue le patient. D'abord, déçu."))
        else:
            autre.update(sourcils="inquiets", bouche="ondulee")
            ines = dict(sourcils="calmes", bouche=parle if tau < 5.8 else "neutre", geste="propose")
            bulles.append(("gauche", "Le médecin refuse la sortie. Je vous explique pourquoi."))
        coches = 1 if tau > 5.8 else 0
    elif nom == "e2":
        coches = 1
        if tau < 3.2:
            autre = dict(sourcils="fronces", bouche=parle if tau < 2.6 else "serree", tension=True, geste="insiste")
            bulles.append(("droite", "C'est injuste ! Je pars quand même !"))
        else:
            autre = dict(sourcils="fronces", bouche="serree")
            ines = dict(sourcils="calmes", bouche=parle if tau < 5.6 else "neutre", geste="propose")
            bulles.append(("gauche", "Vous êtes en colère. Je vous écoute."))
            coches = 2 if tau < 5.8 else 3
    elif nom == "e3":
        coches = 3
        if tau < 3.4:
            autre = dict(sourcils="calmes", bouche=parle if tau < 2.8 else "sourire", geste="parle")
            bulles.append(("droite", "Ton explication est claire. Propose une suite."))
        else:
            ines = dict(sourcils="hauts", bouche=parle if tau < 5.6 else "sourire")
            bulles.append(("gauche", "Revoir le médecin avec lui, demain."))
            coches = 4
    elif nom in ("c2", "c3"):
        coches = {"c2": 1, "c3": 3}[nom]
    elif nom == "e4":
        if tau < 3.0:
            autre = dict(sourcils="fronces", bouche=parle if tau < 2.4 else "serree", tension=True, geste="insiste")
            bulles.append(("droite", "C'est injuste !"))
            ines.update(sourcils="calmes")
        else:
            autre = dict(sourcils="hauts", bouche="neutre")
            ines = dict(sourcils="calmes", bouche=parle if tau < 5.8 else "neutre", geste="propose")
            bulles.append(("gauche", "Je vous entends. Je vous propose de revoir le médecin avec moi, demain."))
    elif nom == "apres":
        if tau < 3.2:
            autre = dict(sourcils="calmes", bouche=parle if tau < 2.6 else "neutre")
            bulles.append(("droite", "D'accord. Demain, avec le médecin."))
        else:
            autre.update(bouche="sourire")
            ines.update(bouche="sourire")
    st.update(ines=ines, autre=autre, bulles=bulles, coches=coches)
    return st


# ====================================================================== dessin

def fiche_essais(t, x0, y0, x1, y1, coches, ts, w):
    """La feuille de préparation d'Inès : trois essais, du plus facile au plus difficile, et le retour ; cochés au fil des essais."""
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w * 0.7, lisse=False)
    pas = (y1 - y0 - ts * 1.9) / len(ESSAIS)
    with graine_fixe(t, 37):
        texte(t, x0 + 14, y0 + ts * 1.45, "La veille : trois essais", ts * 1.05, 800)
        for k, l in enumerate(ESSAIS):
            y = y0 + ts * 1.9 + pas * (k + 0.72)
            texte(t, x0 + 14, y, l, ts, 600, couleur=BLEU)
            if coches > k:
                coche(t, x1 - 22, y - ts * 0.3, ts * 0.7, 2.2)


def plan_scene(t, fmt, st):
    """Deux lieux, la même table ronde. La veille, dans la salle de pause : Inès et Malo, qui joue le patient ;
    la feuille des essais en gros plan. Le jour venu, dans le bureau du service : Inès et le patient."""
    grand = fmt.nom == "large"
    w = 3.0
    salle = st["plan"] == "salle"
    droite = dict(couleur="sauge", carrure=1.06, **st["autre"]) if salle else dict(couleur="sable", **st["autre"])
    if grand:
        x0, y0b, x1, y1b = 975, 214, 1252, 392
    else:
        x0, y0b, x1, y1b = 44, fmt.scene[0] + 56, fmt.W - 44, fmt.scene[0] + 228

    def gros_plan(t_, cx, yc, R):
        with graine_fixe(t_, 71):
            lieu = "La veille, en salle de pause" if salle else ("Le jour venu" if st["etape"] >= 4 else "")
            if st["plan"] == "chambre" and st["etape"] == 0 and not st["affiche"]:
                lieu = "Le jour venu, sans préparation"
            if lieu and not st["affiche"]:
                texte(t_, 30 if grand else 24, fmt.scene[0] + 32, lieu, 20 if grand else 22, 700)
        if not salle:
            return
        cible = (cx - 0.35 * R, yc - 4)
        depart = (x0, (y0b + y1b) / 2) if grand else ((x0 + x1) / 2, y1b)
        t_.trait([depart, cible], w=1.4, lisse=False, tremble=0.2)
        t_.piece(rond((x0 - 10, y0b - 10, x1 + 10, y1b + 10), 16), "#FFFFFF", w=w * 0.7)
        fiche_essais(t_, x0 + 8, y0b + 6, x1 - 8, y1b - 6, st["coches"], 17 if grand else 20, w)

    def sur_table(t_, cx, yc, b, R, w_):
        if salle:
            feuille(t_, cx - 0.35 * R, yc, b, R, w_, lignes=4)

    plan_table(t, fmt, dict(couleur="ciel", **st["ines"]), droite, st["bulles"], sur_table=sur_table,
               affiche=st["affiche"], haut_bulles=None if grand else fmt.scene[0] + 254, fond=gros_plan)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "S'entraîner en jeu de rôle"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le refus d'une permission de sortie, dans un service de soins. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "S'entraîner", 56, 800, titre=True)
            texte(t, 36, 144, "en jeu de rôle", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Un jeu de rôle gradué : proche d'un entraînement au stress étudié, niveau C.",
               "Un retour après chaque essai : niveau C.",
               "L'entraînement seul explique peu les écarts entre professionnels : une méta-analyse, niveau A."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "S'entraîner en jeu de rôle", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Le jour venu, la scène difficile est déjà connue.", 27, 800)
            texte(t, 64, yb + 78, "Du plus facile au plus difficile, avec un retour après chaque essai.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "S'entraîner", 50, 800, titre=True)
            texte(t, 36, 146, "en jeu de rôle", 50, 800, titre=True)
            ts, y, x = 31, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 14
            yb = y
            lignes = ["La scène difficile", "est déjà connue."]
            hb = 34 + len(lignes) * 44
            t.piece([(24, yb), (fmt.W - 24, yb), (fmt.W - 24, yb + hb), (24, yb + hb)], "sauge", w=2.2, lisse=False)
            for j, l in enumerate(lignes):
                texte(t, 48, yb + 50 + j * 44, l, 32, 800)
            y = yb + hb + 46
            for l0 in PREUVES_FIN:
                for l in coupe(l0, 27, fmt.W - 72, 600):
                    texte(t, 36, y, l, 27, 600)
                    y += 34
                y += 8
            texte(t, 36, 1250, "Cas fictif", 32, 700)


def dessiner(fmt_nom, st, graine):
    fmt = FORMATS[fmt_nom]
    t = ToileV(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan in ("salle", "chambre"):
        plan_scene(t, fmt, st)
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-jeu-de-role-images"))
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
