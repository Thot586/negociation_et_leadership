"""Vidéo pas à pas de la fiche 17 « Décider et déléguer » : la sortie du samedi, décidée en staff.

Scénario : tools/art/videos/sortie_samedi.md. Outils communs : outils.py, gouache.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/sortie_samedi.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/sortie_samedi.py --images 5,20    # images fixes à ces secondes, sans vidéo
"""
from __future__ import annotations

import os
import sys

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(ICI)
sys.path.insert(0, ART)
sys.path.insert(0, ICI)

import appel_saed as base  # noqa: E402
from outils import (horloge, FORMATS, PAPIER, carton, coupe, graine_fixe, largeur, rond,  # noqa: E402
                              sous_titre, texte)
from feutre import ellipse  # noqa: E402
from gouache import FPS, ToileG, bulles_des_gens, lancer, table_peinte, tenue, une_personne  # noqa: E402

NOM = "sortie-samedi"

base.ETAPES = [("Avant", "Avant : l'avis du médecin d'abord"), ("Écrire", "Chacun écrit son avis avant de parler"),
               ("Seul à savoir", "Demander ce que chacun est seul à savoir"), ("En dernier", "Le responsable parle en dernier"),
               ("Le patient", "Le patient garde le dernier mot")]
base.APRES = "Après : une sortie préparée"
ETAPES = base.ETAPES
EQUIPE = ("ines", "malo", "rose")

SCENES = [
    ("affiche", 3.5, "staff", 0, None, [(0, 3.5, "Décider à plusieurs : | faire dire ce que chacun sait.")]),
    ("avant", 10.0, "staff", 0, None, [(0, 3.4, "Au staff : le patient du lit 7 | peut-il sortir samedi ?"),
                                       (3.4, 6.7, "L'avis du médecin vient d'abord. | Personne ne contredit."),
                                       (6.7, 10.0, "Dimanche, seul et sans sommeil, | il revient aux urgences.")]),
    ("c1", 2.0, "staff", 1, ("Étape 1", "Chacun écrit son avis avant de parler"), []),
    ("e1", 6.0, "staff", 1, None, [(0, 3.0, "Chacun écrit son avis, | et une raison."), (3.0, 6.0, "Les avis différents | restent visibles.")]),
    ("c2", 2.0, "staff", 2, ("Étape 2", "Demander ce que chacun est seul à savoir"), []),
    ("e2", 7.5, "staff", 2, None, [(0, 3.5, "Chacun dit ce qu'il est | seul à savoir."), (3.5, 7.5, "Trois faits utiles, connus | chacun d'une seule personne.")]),
    ("c3", 2.0, "staff", 3, ("Étape 3", "Le responsable parle en dernier"), []),
    ("e3", 6.5, "staff", 3, None, [(0, 3.2, "Le médecin donne son avis | en dernier."), (3.2, 6.5, "Son avis ne ferme plus | la discussion.")]),
    ("c4", 2.0, "chambre", 4, ("Étape 4", "Le patient garde le dernier mot"), []),
    ("e4", 7.0, "chambre", 4, None, [(0, 3.5, "Le médecin lui explique | les trois points."), (3.5, 7.0, "Le patient, en soins libres, | garde le dernier mot.")]),
    ("apres", 6.0, "chambre", 5, None, [(0, 3.0, "Il reste jusqu'à mardi, | après la prise de sang."), (3.0, 6.0, "Sa sœur rentre lundi soir : | il ne sera plus seul.")]),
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
    v = {q: dict(sourcils="calmes", bouche="neutre", tension=False) for q in ("ines", "malo", "rose", "med", "pat")}
    bulles, cartes, ecrit, jour = {}, False, False, "Vendredi, 14 h"
    if nom == "affiche":
        for q in v:
            v[q].update(bouche="sourire")
    elif nom == "avant":
        if tau < 3.4:
            v["med"].update(sourcils="hauts", bouche=parle, geste="parle")
            bulles["med"] = "Il va mieux. Je pense qu'il peut sortir. Tout le monde est d'accord ?"
        elif tau < 6.7:
            v["med"].update(bouche="sourire")
            for q in EQUIPE:
                v[q].update(bouche="neutre", regard_y=0.4)
        else:
            jour = "Dimanche"
            for q in ("ines", "malo", "rose", "med"):
                v[q].update(sourcils="inquiets", bouche="ondulee", tension=q == "med")
    elif nom in ("c1", "e1"):
        cartes = True
        if nom == "e1":
            ecrit = True
            if tau < 2.6:
                v["med"].update(sourcils="hauts", bouche=parle)
                bulles["med"] = "Chacun écrit son avis, et une raison."
            for q in EQUIPE:
                v[q].update(regard_y=0.7, regard=0.5)
    elif nom in ("c2", "e2"):
        cartes = True
        if nom == "e2":
            if tau < 2.2:
                v["med"].update(sourcils="hauts", bouche=parle, geste="parle")
                bulles["med"] = "Qu'est-ce que toi seul sais, sur ce patient ?"
            elif tau < 4.0:
                v["malo"].update(sourcils="hauts", bouche=parle, geste="parle")
                bulles["malo"] = "Il dort mal."
            elif tau < 5.8:
                v["ines"].update(sourcils="hauts", bouche=parle, geste="parle")
                bulles["ines"] = "Il sera seul ce week-end."
            else:
                v["rose"].update(sourcils="hauts", bouche=parle, geste="parle")
                bulles["rose"] = "Une prise de sang est prévue lundi."
    elif nom in ("c3", "e3"):
        cartes = True
        if nom == "e3":
            v["med"].update(sourcils="calmes", bouche=parle if tau < 4.6 else "sourire", geste="parle" if tau < 4.6 else "posees")
            bulles["med"] = "Mon avis, en dernier : en parler avec lui, avec ces trois points."
    elif nom in ("c4", "e4"):
        jour = "Vendredi, 16 h"
        if nom == "e4":
            if tau < 3.5:
                v["med"].update(sourcils="hauts", bouche=parle, geste="propose")
                bulles["med"] = "Vous dormez mal, et vous serez seul ce week-end. Qu'en pensez-vous ?"
            else:
                v["pat"].update(sourcils="calmes", bouche=parle if tau < 6.0 else "sourire", geste="parle")
                bulles["pat"] = "Je préfère rester jusqu'à mardi, après la prise de sang."
    elif nom == "apres":
        jour = "Mardi"
        v["med"].update(bouche="sourire")
        v["pat"].update(bouche="sourire")
    st.update(v=v, bulles=bulles, cartes=cartes, ecrit=ecrit, jour=jour)
    return st


# ====================================================================== dessin

QUI = dict(ines="ines", malo="malo", rose="rose", med="medecin", pat="patient")


def plan_staff(t, fmt, st):
    """Le staff : Inès, Malo et Rose assis côte à côte, le médecin assis en face d'eux ; une horloge et le jour.
    Quand ils écrivent leur avis, chacun a sa planchette sur les cuisses."""
    y0, W, w = fmt.scene[0], fmt.W, 3.0
    heure = (14, 0) if st["jour"] != "Dimanche" else (9, 0)
    if fmt.nom == "large":
        e, sol, xs = .290, 583, dict(ines=120, malo=340, rose=560, med=960)
        horloge(t, 1180, y0 + 96, 32, heure, w)
        with graine_fixe(t, 35):
            texte(t, 1180, y0 + 96 + 32 + 30, st["jour"], 19, 700, "middle")
        tb, haut0, pas_l, zone = 21, y0 + 30, 64, (24, 1100)
    else:
        e, sol, xs = .225, 896, dict(ines=66, malo=216, rose=366, med=650)
        if not st["affiche"]:
            horloge(t, W - 70, y0 + 70, 38, heure, w)
            with graine_fixe(t, 35):
                texte(t, W - 24, y0 + 70 + 38 + 32, st["jour"], 22, 700, "end")
        tb, haut0, pas_l, zone = 22, y0 + 330, 72, (24, W - 24)
    tetes = {}
    for q, x in xs.items():
        d = dict(qui=QUI[q], **st["v"][q])
        quoi = "assis" if not st["cartes"] else "ecrit" if st["ecrit"] and d["bouche"] != "parle" and not (q == "med" and "med" in st["bulles"]) else "carte"
        tetes[q] = une_personne(t, tenue(d, quoi), x, sol, e, -1 if q == "med" else 1, chaise=True)
    dits = [q for q in ("med",) + EQUIPE if q in st["bulles"]]
    bulles_des_gens(t, [(QUI[q], st["bulles"][q], tetes[q], 0 if q == "med" or "med" not in st["bulles"] else 1) for q in dits], haut0, pas_l, zone, tb)


def plan_chambre(t, fmt, st):
    """La chambre : le médecin et le patient, assis face à face à la petite table ronde."""
    def horl(t_, x, y, r):
        if fmt.nom == "large":                                  # à la même place qu'au staff, à l'écart des bulles
            x, y, r = 1180, fmt.scene[0] + 96, 32
        horloge(t_, x, y, r, (16, 0) if st["jour"] != "Mardi" else (10, 0), 3.0)
        with graine_fixe(t_, 35):
            if fmt.nom == "large":
                texte(t_, x, y + r + 30, st["jour"], 19, 700, "middle")
            else:
                texte(t_, fmt.W - 24, y + r + 34, st["jour"], 22, 700, "end")

    m, p = st["v"]["med"], st["v"]["pat"]
    bulles = [({"med": "gauche", "pat": "droite"}[k], txt) for k, txt in st["bulles"].items()]
    table_peinte(t, fmt, dict(qui="medecin", **m), dict(qui="patient", **p), bulles, horloge_=horl, affiche=st["affiche"])


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Décider à plusieurs"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "La sortie du samedi, décidée en staff. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Décider", 56, 800, titre=True)
            texte(t, 36, 144, "à plusieurs", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Faire dire ce que chacun est seul à savoir : deux méta-analyses, niveau A.",
               "Écrire avant, parler en dernier : extension de ces résultats, niveau C.",
               "Le patient en soins libres décide de sa sortie."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Décider à plusieurs", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Un groupe parle surtout de ce que tous savent déjà.", 27, 800)
            texte(t, 64, yb + 78, "Écrire avant, demander ce que chacun sait seul, parler en dernier.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Décider", 50, 800, titre=True)
            texte(t, 36, 146, "à plusieurs", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Un groupe parle surtout", "de ce que tous savent déjà."]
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
    t = ToileG(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "staff":
        plan_staff(t, fmt, st)
    elif plan == "chambre":
        plan_chambre(t, fmt, st)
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


if __name__ == "__main__":
    lancer(sys.modules[__name__])
