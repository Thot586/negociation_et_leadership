"""Vidéo pas à pas de la fiche 16 « Donner et recevoir un retour » : un retour sur le travail, avec exigence et confiance.

Scénario : tools/art/videos/retour_travail.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/retour_travail.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/retour_travail.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from a_table import plan_table  # noqa: E402
from objets import CM  # noqa: E402
from respirer import bureau  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-retour-travail")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "retour-travail"

base.ETAPES = [("Avant", "Avant : un jugement sur la personne"), ("Un fait", "Un fait et son effet"),
               ("Exigence", "L'exigence et la confiance"), ("Demander", "Demander ce qui empêche"),
               ("Aider", "Chercher la solution ensemble")]
base.APRES = "Après : des dossiers complets"
ETAPES = base.ETAPES

REPLIQUES = {
    "e1": ("c", "Dans trois dossiers, la date du suivi manque. Le patient ne sait pas quand revenir."),
    "e2": ("c", "Je te le dis parce que j'attends beaucoup de tes dossiers, et je sais que tu peux y arriver."),
    "e3": ("c", "Qu'est-ce qui t'en empêche ?"),
    "e4": ("c", "Je te montre l'agenda partagé."),
}

SCENES = [
    ("affiche", 3.5, "bureau", 0, None, [(0, 3.5, "Un retour sur le travail, | avec exigence et confiance.")]),
    ("avant", 8.5, "bureau", 0, None, [(0, 4.2, "Trois dossiers de Rose, interne, | n'ont pas de date de suivi."),
                                       (4.2, 8.5, "Visée comme personne, | Rose se défend.")]),
    ("c1", 2.0, "bureau", 1, ("Étape 1", "Un fait et son effet"), []),
    ("e1", 6.0, "bureau", 1, None, [(0, 6.0, "Décrire un fait, | et son effet sur le travail.")]),
    ("c2", 2.0, "bureau", 2, ("Étape 2", "L'exigence et la confiance"), []),
    ("e2", 6.5, "bureau", 2, None, [(0, 3.5, "Dire l'exigence, et la confiance."),
                                    (3.5, 6.5, "Seulement si c'est vrai.")]),
    ("c3", 2.0, "bureau", 3, ("Étape 3", "Demander ce qui empêche"), []),
    ("e3", 6.5, "bureau", 3, None, [(0, 3.2, "Demander ce qui empêche."),
                                    (3.2, 6.5, "Rose dit ce qui bloque : | les créneaux introuvables.")]),
    ("c4", 2.0, "bureau", 4, ("Étape 4", "Chercher la solution ensemble"), []),
    ("e4", 6.0, "bureau", 4, None, [(0, 6.0, "La cheffe montre | l'agenda partagé.")]),
    ("apres", 6.0, "bureau", 5, None, [(0, 6.0, "Les dossiers suivants | sont complets.")]),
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
    cheffe = dict(sourcils="calmes", bouche="neutre")
    rose = dict(sourcils="calmes", bouche="neutre", tension=False)
    bulle_c, bulle_r, agenda, complet = None, None, False, False
    parle = (lambda: "parle" if int(tau * 6) % 2 == 0 else "neutre")
    if nom == "avant":
        cheffe = dict(sourcils="fronces", bouche=parle(), geste="insiste")
        bulle_c = "Tu es vraiment désorganisée."
        rose = dict(sourcils="inquiets", bouche="serree", tension=True, geste="serrees")
        if tau > 3.6:
            cheffe = dict(sourcils="fronces", bouche="serree", geste="serrees")
            rose = dict(sourcils="fronces", bouche=parle(), tension=True, geste="parle")
            bulle_r = "J'ai trop de patients !"
    elif nom in REPLIQUES:
        cheffe = dict(sourcils="hauts", bouche=parle(), geste={"e1": "montre", "e4": "montre"}.get(nom, "propose"))
        bulle_c = REPLIQUES[nom][1]
        rose = dict(sourcils="hauts", bouche="neutre", tension=False)
        if nom == "e3" and tau > 3.0:
            cheffe = dict(sourcils="hauts", bouche="neutre")
            rose = dict(sourcils="calmes", bouche=parle(), tension=False, geste="parle")
            bulle_r = "Je ne trouve pas les créneaux de consultation."
        if nom == "e4":
            agenda = True
            if tau > 3.0:
                cheffe = dict(sourcils="calmes", bouche="sourire")
                rose = dict(sourcils="calmes", bouche="sourire", tension=False)
    elif nom in ("affiche", "apres"):
        cheffe = dict(sourcils="calmes", bouche="sourire")
        rose = dict(sourcils="calmes", bouche="sourire", tension=False)
        complet = True
    elif nom in ("c1", "c2", "c3", "c4"):
        pass
    st.update(cheffe=cheffe, rose=rose, bulle_c=bulle_c, bulle_r=bulle_r, agenda=agenda, complet=complet)
    return st


# ====================================================================== dessin

def dossiers(t, x0, y0, larg, complet, taille, w):
    """Trois dossiers de sortie empilés ; sur celui du dessus, la ligne « Suivi » vide ou remplie."""
    for k_ in range(3):
        dx, dy = -k_ * 8, -k_ * 8
        t.piece([(x0 + dx, y0 + dy), (x0 + larg + dx, y0 + dy), (x0 + larg + dx, y0 + 0.62 * larg + dy),
                 (x0 + dx, y0 + 0.62 * larg + dy)], "#FFFFFF" if k_ == 2 else "sable", w=w * 0.7, lisse=False)
    x, y = x0 - 16, y0 - 16
    with graine_fixe(t, 23):
        texte(t, x + 12, y + taille * 1.3, "Dossier de sortie", taille, 700)
        texte(t, x + 12, y + taille * 2.7, "Suivi :", taille, 600)
        if complet:
            texte(t, x + 12 + largeur("Suivi : ", taille, 600), y + taille * 2.7, "le 12 janvier", taille, 600, couleur="#1f3f8f")
        else:
            t.trait([(x + 18 + largeur("Suivi : ", taille, 600), y + taille * 2.8),
                     (x + larg - 16, y + taille * 2.8)], w=1.2, lisse=False, tremble=0.2)


def ecran_agenda(t, x0, y0, x1, y1, w):
    """L'agenda partagé, sur un écran : une semaine, un créneau libre surligné."""
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "gris", w=w * 0.8, lisse=False)
    m = 8
    t.piece([(x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y1 - m), (x0 + m, y1 - m)], "#FFFFFF", w=w * 0.5, lisse=False)
    cols, rows = 5, 4
    cw, rh = (x1 - x0 - 2 * m) / cols, (y1 - y0 - 2 * m) / rows
    for c in range(1, cols):
        t.trait([(x0 + m + c * cw, y0 + m), (x0 + m + c * cw, y1 - m)], w=0.8, lisse=False, tremble=0.1)
    for r in range(1, rows):
        t.trait([(x0 + m, y0 + m + r * rh), (x1 - m, y0 + m + r * rh)], w=0.8, lisse=False, tremble=0.1)
    cx, cy = x0 + m + 2 * cw, y0 + m + 2 * rh
    t.piece([(cx + 3, cy + 3), (cx + cw - 3, cy + 3), (cx + cw - 3, cy + rh - 3), (cx + 3, cy + rh - 3)], "sauge", w=1.2, lisse=False)
    t.piece([((x0 + x1) / 2 - 10, y1), ((x0 + x1) / 2 + 10, y1), ((x0 + x1) / 2 + 16, y1 + 18), ((x0 + x1) / 2 - 16, y1 + 18)],
            "gris", w=w * 0.6, lisse=False)


def dossiers_sur_table(t, cx, yc, R, w):
    """Trois dossiers cartonnés posés à plat (24 x 32 cm), empilés, sur le plateau."""
    u = R * CM
    fl, fp = 24 * u, 32 * u * 0.15
    for k_ in range(3):
        dy = -k_ * 1.2 * u
        t.piece([(cx - fl / 2 + 1.5 * u, yc - fp * 0.55 + dy), (cx + fl / 2 + 1.5 * u, yc - fp * 0.6 + dy),
                 (cx + fl / 2, yc + fp * 0.5 + dy), (cx - fl / 2, yc + fp * 0.55 + dy)], "sable" if k_ < 2 else "#FFFFFF",
                w=w * 0.55, lisse=False)


def portable_sur_table(t, cx, yc, R, w):
    """Ordinateur portable ouvert, vu de côté, l'écran tourné vers Rose : socle à plat, écran incliné."""
    u = R * CM
    L, H = 32 * u, 22 * u
    t.piece([(cx - L / 2, yc - 1.5 * u), (cx + L / 2, yc - 1.5 * u), (cx + L / 2, yc), (cx - L / 2, yc)], "gris", w=w * 0.55, lisse=False)
    a = (cx - L / 2, yc - 1.5 * u)
    t.piece([a, (a[0] - 6 * u, a[1] - H), (a[0] - 4 * u, a[1] - H - 0.5 * u), (a[0] + 2 * u, a[1])], "gris", w=w * 0.55, lisse=False)


def scene_bureau(t, fmt, st):
    """La cheffe et Rose, en corps entiers, assises face à face à la table ronde du bureau ;
    sur la table, les dossiers, puis l'ordinateur ; un encadré de gros plan les rend lisibles."""
    c, r = st["cheffe"], st["rose"]
    bulles = [(cote, txt) for cote, txt in (("gauche", st["bulle_c"]), ("droite", st["bulle_r"])) if txt]
    grand = fmt.nom == "large"
    w = 3.0
    if grand:
        x0, y0b, x1, y1b = 965, 236, 1252, 452
    else:
        x0, y0b, x1, y1b = fmt.W / 2 - 150, fmt.scene[0] + 12, fmt.W / 2 + 150, fmt.scene[0] + 162

    def gros_plan(t_, cx, yc, R):
        cible = (cx, yc - 4)
        depart = (x0, (y0b + y1b) / 2) if grand else ((x0 + x1) / 2, y1b)
        t_.trait([depart, cible], w=1.4, lisse=False, tremble=0.2)
        t_.piece(rond((x0, y0b, x1, y1b), 16), "#FFFFFF", w=w * 0.7)
        if st["agenda"]:
            ecran_agenda(t_, x0 + 22, y0b + 18, x1 - 22, y1b - 34, w)
        else:
            larg = min((x1 - x0) - 60, (y1b - y0b - 46) / 0.62)
            dossiers(t_, x0 + (x1 - x0 - larg) / 2 + 8, y0b + 34, larg, st["complet"], 17 if grand else 15, w)

    def sur_table(t_, cx, yc, b, R, w_):
        if st["agenda"]:
            portable_sur_table(t_, cx + 0.2 * R, yc + 0.1 * R, R, w_)
        else:
            dossiers_sur_table(t_, cx, yc, R, w_)

    plan_table(t, fmt, dict(couleur="sable", **c), dict(couleur="ciel", carrure=0.95, **r), bulles,
               sur_table=sur_table, affiche=st["affiche"], haut_bulles=None if grand else fmt.scene[0] + 178, fond=gros_plan)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Un retour sur le travail", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Un retour sur le travail", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Trois dossiers incomplets, dans un service. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Un retour sur", 56, 800, titre=True)
            texte(t, 36, 146, "le travail", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Un fait sur le travail : avis des auteurs d'une méta-analyse, niveau C.",
               "Exigence et confiance : une étude chez des collégiens, niveau C.",
               "Demander ce qui empêche, chercher ensemble : avis de praticiens."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Un retour sur le travail", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 52
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 372
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 128), (40, yb + 128)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Le travail, jamais la personne.", 27, 800)
            texte(t, 64, yb + 78, "La confiance, seulement si elle est vraie.", 25, 500)
            texte(t, 64, yb + 110, "Puis une aide concrète.", 25, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 548 + j * 32, l, 23, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            dossiers(t, 1000, 170, 200, True, 15, 2.6)
        else:
            texte(t, 36, 86, "Un retour sur", 50, 800, titre=True)
            texte(t, 36, 146, "le travail", 50, 800, titre=True)
            ts, y, x = 33, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Le travail, jamais la personne.", "La confiance, si elle est vraie.", "Puis une aide concrète."]
            hb = 34 + len(lignes) * 44
            t.piece([(24, yb), (fmt.W - 24, yb), (fmt.W - 24, yb + hb), (24, yb + hb)], "sauge", w=2.2, lisse=False)
            for j, l in enumerate(lignes):
                texte(t, 48, yb + 50 + j * 44, l, 32 if j == 0 else 30, 800 if j == 0 else 500)
            y = yb + hb + 50
            for l0 in PREUVES_FIN:
                for l in coupe(l0, 30, fmt.W - 72, 600):
                    texte(t, 36, y, l, 30, 600)
                    y += 37
                y += 8
            texte(t, 36, 1250, "Cas fictif", 32, 700)


def dessiner(fmt_nom, st, graine):
    fmt = FORMATS[fmt_nom]
    t = ToileV(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "bureau":
        scene_bureau(t, fmt, st)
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-retour-travail-images"))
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
