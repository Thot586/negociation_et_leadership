"""Vidéo pas à pas de la fiche 11 « Tenir sous pression » : le client pressé, une heure précise, une réponse avec sa raison.

Scénario : tools/art/videos/client_presse.md. Outils communs : ecouter_verifier.py, respirer.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/client_presse.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/client_presse.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from a_table import SOL_DEBOUT, bureau_droit, clavier, pose_debout, pose_table  # noqa: E402
from objets import CM, chaise  # noqa: E402
from respirer import bureau, horloge  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-client-presse")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "client-presse"

base.ETAPES = [("Avant", "Avant : signer dans l'urgence"), ("Une heure", "Donner une heure précise"),
               ("Sa feuille", "Relire sa feuille"), ("À deux", "Relire à deux"), ("Sa raison", "Répondre, avec sa raison")]
base.APRES = "Après : signé, avec un plafond"
ETAPES = base.ETAPES

# Ce que montre l'écran de Sam : en-tête, heure, couleur de l'en-tête, lignes, lignes surlignées
ECRANS = {
    "mail": ("De : le client", "18:02", "peche", ["Signez ce soir,", "sinon je vais ailleurs."], ()),
    "signe": ("Contrat de service", "22:14", "gris", ["Article 7 : pénalités de retard.", "Lu et approuvé.", "Signé : Sam"], ()),
    "facture": ("De : le client", "", "peche", ["Facture : retard de 2 jours.", "Pénalité : 20 000 €."], (1,)),
    "heure": ("À : le client", "18:20", "ciel", ["Je tiens à ce contrat.", "Je vous réponds demain à 10 h."], ()),
    "clause": ("Contrat, article 7", "", "gris", ["Pénalité de retard :", "10 000 € par jour,", "sans plafond."], (1, 2)),
    "raison": ("À : le client", "10:00", "ciel", ["Tout me convient, sauf la pénalité.", "Je propose un plafond :",
                                                  "un retard ne doit pas couler l'entreprise."], ()),
    "accord": ("De : le client", "11:40", "sauge", ["D'accord pour le plafond.", "Je signe à midi."], ()),
}
FEUILLE = [("But", "un contrat de 2 ans"), ("Seuil", "une pénalité plafonnée"), ("Sans accord", "2 autres clients en vue")]

SCENES = [
    ("affiche", 3.5, "bureau", 0, None, [(0, 3.5, "Le client presse. | La décision reste à Sam.")]),
    ("avant", 10.0, "bureau", 0, None, [(0, 3.4, "18 h : le client exige | une signature ce soir."),
                                        (3.4, 6.7, "Sous pression, Sam signe | sans relire la pénalité."),
                                        (6.7, 10.0, "Trois mois plus tard, un retard | de deux jours coûte 20 000 euros.")]),
    ("c1", 2.0, "bureau", 1, ("Étape 1", "Donner une heure précise"), []),
    ("e1", 6.5, "bureau", 1, None, [(0, 3.2, "Donner une heure précise | pour répondre."),
                                    (3.2, 6.5, "Pressé, chacun raisonne | avec des raccourcis.")]),
    ("c2", 2.0, "bureau", 2, ("Étape 2", "Relire sa feuille"), []),
    ("e2", 6.5, "bureau", 2, None, [(0, 3.2, "Relire sa feuille : but, seuil, | plan sans accord."),
                                    (3.2, 6.5, "Ne pas céder | pour calmer la tension.")]),
    ("c3", 2.0, "bureau", 3, ("Étape 3", "Relire à deux"), []),
    ("e3", 7.0, "bureau", 3, None, [(0, 3.5, "Relire à deux, | avant de s'engager."),
                                    (3.5, 7.0, "L'associée repère | la clause coûteuse.")]),
    ("c4", 2.0, "bureau", 4, ("Étape 4", "Répondre, avec sa raison"), []),
    ("e4", 7.0, "bureau", 4, None, [(0, 3.5, "À 10 h, Sam répond, | comme promis."),
                                    (3.5, 7.0, "Une décision difficile, | avec sa raison.")]),
    ("apres", 6.0, "bureau", 5, None, [(0, 3.0, "Le client accepte | une pénalité plafonnée."),
                                       (3.0, 6.0, "Il signe à midi.")]),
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
    sam = dict(regard=0.6, regard_y=0.0, sourcils="calmes", bouche="neutre", tension=False, souffle=False)
    assoc = None
    bulles = {}
    ecran, heure, jour, feuille = "accord", (12, 0), "Mardi, midi", True
    if nom in ("affiche", "apres"):
        sam.update(bouche="grand_sourire" if nom == "affiche" or tau > 1.0 else "sourire")
    elif nom == "avant":
        feuille = False
        if tau < 3.4:
            ecran, heure, jour = "mail", (18, 0), "Lundi, 18 h"
            sam.update(sourcils="inquiets", bouche="serree", tension=True, geste="serrees")
        elif tau < 6.7:
            ecran, heure, jour = "signe", (22, 15), "Lundi, 22 h"
            sam.update(sourcils="inquiets", bouche=parle if tau < 5.2 else "serree", tension=True)
            if tau < 5.4:
                bulles["sam"] = "Bon, je signe."
        else:
            ecran, heure, jour = "facture", (10, 0), "Trois mois plus tard"
            sam.update(sourcils="inquiets", bouche="triste")
    elif nom in ("c1", "e1"):
        feuille = False
        ecran, heure, jour = ("mail", (18, 5), "Lundi, 18 h") if nom == "c1" or tau < 1.2 else ("heure", (18, 20), "Lundi, 18 h")
        sam.update(sourcils="calmes", bouche="neutre")
    elif nom in ("c2", "e2"):
        ecran, heure, jour = "heure", (19, 0), "Lundi, 19 h"
        crispe = nom == "c2" or tau < 3.2
        sam.update(regard=0.9, regard_y=-0.5, sourcils="inquiets" if crispe else "calmes", bouche="serree" if crispe else "neutre",
                   tension=crispe, souffle=(not crispe and tau < 5.0))
    elif nom in ("c3", "e3"):
        ecran, heure, jour = "clause", (20, 0), "Lundi, 20 h"
        assoc = dict(regard=0.7, sourcils="calmes", bouche="neutre")
        if nom == "e3":
            if tau < 3.5:
                assoc.update(sourcils="hauts", bouche=parle if tau > 0.6 else "neutre", montre=tau > 0.6)
                if tau > 0.6:
                    bulles["assoc"] = "Cette pénalité n'a pas de plafond."
            else:
                sam.update(regard=-0.6, bouche=parle if tau < 5.5 else "sourire", geste="parle")
                bulles["sam"] = "Je la discute demain."
    elif nom in ("c4", "e4"):
        ecran, heure, jour = "raison", (10, 0), "Mardi, 10 h"
        sam.update(sourcils="calmes", bouche="neutre")
    st.update(sam=sam, assoc=assoc, bulles=bulles, ecran=ecran, heure=heure, jour=jour, feuille=feuille)
    return st


# ====================================================================== dessin

def ecran(t, x0, y0, x1, y1, cle, taille, w, socle=None):
    """L'écran de Sam : en-tête coloré (qui écrit, à quelle heure), puis le message ; un pied posé sur le bureau."""
    entete, heure, couleur, lignes, surligne = ECRANS[cle]
    cx = (x0 + x1) / 2
    if socle is not None:
        t.piece([(cx - 16, y1), (cx + 16, y1), (cx + 16, socle - 8), (cx - 16, socle - 8)], "gris", w=w * 0.7, lisse=False)
        t.piece([(cx - 0.18 * (x1 - x0), socle - 10), (cx + 0.18 * (x1 - x0), socle - 10), (cx + 0.18 * (x1 - x0), socle),
                 (cx - 0.18 * (x1 - x0), socle)], "gris", w=w * 0.7, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "gris", w=w * 0.9, lisse=False)
    m = 10
    t.piece([(x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y1 - m), (x0 + m, y1 - m)], "#FFFFFF", w=w * 0.5, lisse=False)
    hb = taille * 1.9
    t.piece([(x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y0 + m + hb), (x0 + m, y0 + m + hb)], couleur, w=w * 0.5, lisse=False)
    with graine_fixe(t, 41):
        texte(t, x0 + m + 14, y0 + m + hb * 0.66, entete, taille * 0.9, 700)
        if heure:
            texte(t, x1 - m - 14, y0 + m + hb * 0.66, heure, taille * 0.9, 600, "end")
        y = y0 + m + hb + taille * 1.6
        for k_, l in enumerate(lignes):
            for sous in coupe(l, taille, x1 - x0 - 2 * m - 36, 600):
                if k_ in surligne:
                    lw = largeur(sous, taille, 700)
                    t.piece([(x0 + m + 14, y - taille * 1.0), (x0 + m + 26 + lw, y - taille * 1.0), (x0 + m + 26 + lw, y + taille * 0.34),
                             (x0 + m + 14, y + taille * 0.34)], "peche", w=1.0, lisse=False, encre=False)
                texte(t, x0 + m + 20, y, sous, taille, 700 if k_ in surligne else 600)
                y += taille * 1.32
        if cle == "signe":
            # une signature manuscrite, au feutre
            ys, xs = y + taille * 0.2, x0 + m + 24
            pts = [(xs + q * 9, ys - 10 * np.sin(q * 1.3) - (q % 3) * 2) for q in range(14)]
            t.trait(pts, w=2.0, tremble=0.4)


def feuille_mur(t, x0, y0, x1, y1, taille, w):
    """La feuille de préparation, punaisée au mur au-dessus du bureau."""
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w * 0.8, lisse=False)
    t.piece(ellipse((x0 + x1) / 2, y0 + 1, 7, 7, n=16), "peche", w=1.6)
    with graine_fixe(t, 43):
        texte(t, x0 + 14, y0 + taille * 1.7, "Ma feuille", taille, 800)
        y = y0 + taille * 3.2
        for lab, val in FEUILLE:
            texte(t, x0 + 14, y, lab + " :", taille * 0.9, 800)
            y += taille * 1.15
            for sous in coupe(val, taille * 0.9, x1 - x0 - 28, 600):
                texte(t, x0 + 14, y, sous, taille * 0.9, 600)
                y += taille * 1.15
            y += taille * 0.45


def pendule(t, cx, cy, r, st, taille, w):
    horloge(t, cx, cy, r, st["heure"], w)
    with graine_fixe(t, 45):
        texte(t, cx, cy + r + taille * 1.3, st["jour"], taille, 700, "middle")


def scene_bureau(t, fmt, st):
    """Sam assis au bout de son bureau, corps entier, face à l'écran ; l'associée debout derrière sa chaise."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        R, sol = 60, 597
        bx0, bx1 = 360, 930
        if st["feuille"]:
            feuille_mur(t, 30, y0 + 84, 276, y0 + 320, 20, w)
        pendule(t, 368, y0 + 100, 32, st, 17, w)
        tb, haut = 22, y0 + 14
        ecr = (470, y0 + 70, 890, y0 + 328, 22)
        xa = 1172
    else:
        R, sol = 56, 922
        bx0, bx1 = 30, 470
        if not st["affiche"]:
            if st["feuille"]:
                feuille_mur(t, 24, y0 + 22, 384, y0 + 318, 23, w)
            horloge(t, W - 74, y0 + 82, 44, st["heure"], w)
            with graine_fixe(t, 45):
                texte(t, W - 24, y0 + 82 + 44 + 30, st["jour"], 22, 700, "end")
        tb, haut = 23, y0 + 336
        ecr = (52, y0 + 360, 432, y0 + 586, 20)
        xa = 636
    u = R * CM
    yN = sol - 4.2 * R
    xs = bx1 + 1.3 * R
    t.trait([(0, sol), (W, sol)], w=2.4, tremble=0.5)
    if st["assoc"]:
        a_ = st["assoc"]
        bras = dict(bras_d=Bras((1.55, 0.9), (2.4, 0.45), "montre", pouce=-1)) if a_.get("montre") else {}
        Personnage(t, xa, sol - SOL_DEBOUT * R, R, "lavande",
                   miroir(pose_debout(regard=a_["regard"], sourcils=a_["sourcils"], bouche=a_["bouche"], **bras)),
                   tour=-0.45, carrure=0.95).dessiner()
    chaise(t, xs + 0.1 * R, sol, R, -1)
    y_top, prof = bureau_droit(t, bx0, bx1, sol, R)
    ecran(t, *ecr[:4], st["ecran"], ecr[4], w, socle=y_top - prof * 0.45)
    clavier(t, bx1 - 50 * u, bx1 - 6 * u, y_top - prof * 0.22, R, w)
    v = st["sam"]
    Personnage(t, xs, yN, R, "ciel",
               miroir(pose_table(v.get("geste", "posees"), regard=v["regard"], regard_y=v.get("regard_y", 0.0), sourcils=v["sourcils"],
                                 bouche=v["bouche"], tension=v.get("tension", False), souffle=v.get("souffle", False))),
               tour=-0.55).dessiner()
    rang = 0
    for q, x, coul in (("assoc", xa, "lavande"), ("sam", xs, "ciel")):
        if q in st["bulles"]:
            txt = st["bulles"][q]
            lb = largeur(txt, tb, 600) + 56
            x0b = min(max(24, x - lb / 2), W - 24 - lb)
            cible_y = (sol - SOL_DEBOUT * R if q == "assoc" else yN) - 2.0 * R
            base.bulle_auto(t, x0b, x0b + lb, haut + rang * 62, (x, cible_y), coul, txt, tb, w)
            rang += 1


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Tenir sous pression", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Tenir sous pression", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Un client pressé, dans une jeune entreprise. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Tenir sous", 56, 800, titre=True)
            texte(t, 36, 146, "pression", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Une heure précise : sous pression du temps, des accords moins bons, niveau B.",
               "Ne pas céder pour calmer : l'anxiété fait demander moins, niveau B.",
               "Une décision avec sa raison : une méta-analyse, niveau A.",
               "Relire à deux : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Tenir sous pression", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Le client presse. La décision reste à Sam.", 27, 800)
            texte(t, 64, yb + 78, "Une heure précise, sa feuille, un second regard, une raison.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 506 + j * 32, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            ecran(t, 880, 118, 1220, 330, "accord", 19, 2.6)
        else:
            texte(t, 36, 86, "Tenir sous", 50, 800, titre=True)
            texte(t, 36, 146, "pression", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Le client presse.", "La décision reste à Sam."]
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
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-client-presse-images"))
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
