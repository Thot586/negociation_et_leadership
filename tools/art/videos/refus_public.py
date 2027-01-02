"""Vidéo pas à pas de la fiche 22 « Entre cultures » : le refus devant l'équipe, et la sortie honorable.

Scénario : tools/art/videos/refus_public.md. Outils communs : outils.py, gouache.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/refus_public.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/refus_public.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from outils import (feuille, FORMATS, PAPIER, carton, coupe, graine_fixe, largeur, rond,  # noqa: E402
                              sous_titre, texte)
from feutre import ellipse  # noqa: E402
from gouache import FPS, ToileG, equipe_peinte, lancer, table_peinte  # noqa: E402

NOM = "refus-public"

base.ETAPES = [("Avant", "Avant : insister devant l'équipe"), ("Accepter", "Accepter le non devant l'équipe"),
               ("En privé", "Proposer d'en reparler en privé"), ("Le frein", "Chercher le vrai frein"),
               ("Répondre", "Répondre au vrai frein")]
base.APRES = "Après : la clinique signe"
ETAPES = base.ETAPES
OFFRE = ["Logiciel de planning", "12 000 € par an", "2 h gagnées par jour"]
NON = "Non. Ce logiciel ne convient pas à ma clinique."

SCENES = [
    ("affiche", 3.5, "table", 0, None, [(0, 3.5, "Un non en public, | une suite en privé.")]),
    ("avant", 10.0, "reunion", 0, None, [(0, 3.4, "Le directeur dit non, | devant son équipe."),
                                         (3.4, 6.7, "Sam insiste, | chiffres à l'appui."),
                                         (6.7, 10.0, "Le directeur se ferme. | La clinique ne répond plus.")]),
    ("c1", 2.0, "reunion", 1, ("Étape 1", "Accepter le non devant l'équipe"), []),
    ("e1", 6.5, "reunion", 1, None, [(0, 3.2, "Le même non, | devant l'équipe."), (3.2, 6.5, "Sam ne discute pas | devant les autres.")]),
    ("c2", 2.0, "reunion", 2, ("Étape 2", "Proposer d'en reparler en privé"), []),
    ("e2", 6.5, "reunion", 2, None, [(0, 3.6, "Une sortie honorable : | en reparler en privé."), (3.6, 6.5, "Le directeur garde sa place | devant son équipe.")]),
    ("c3", 2.0, "table", 3, ("Étape 3", "Chercher le vrai frein"), []),
    ("e3", 6.5, "table", 3, None, [(0, 3.2, "Le lendemain, en privé, | une question ouverte."), (3.2, 6.5, "Le vrai frein | n'est pas le prix.")]),
    ("c4", 2.0, "table", 4, ("Étape 4", "Répondre au vrai frein"), []),
    ("e4", 6.5, "table", 4, None, [(0, 3.4, "Répondre au vrai frein."), (3.4, 6.5, "Deux jours de formation | en plus.")]),
    ("apres", 6.0, "table", 5, None, [(0, 3.0, "La clinique signe | un mois plus tard."), (3.0, 6.0, "Le directeur a gardé | sa place.")]),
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
    st = dict(plan=plan, etape=etape, carton=carton_, affiche=(nom == "affiche"), sous_titre=None, nom=nom)
    for a, b, txt in sts:
        if a <= tau < b:
            st["sous_titre"] = txt
    parle = "parle" if int(tau * 6) % 2 == 0 else "neutre"
    v = {q: dict(sourcils="calmes", bouche="neutre") for q in ("sam", "dir", "e1", "e2")}
    bulles = {}
    contrat = False
    if nom == "affiche":
        v["sam"].update(bouche="sourire")
        v["dir"].update(bouche="sourire")
        contrat = True
    elif nom == "avant":
        if tau < 3.4:
            v["dir"] = dict(sourcils="calmes", bouche=parle if tau < 2.8 else "serree", geste="parle")
            bulles["dir"] = NON
            v["sam"].update(sourcils="hauts")
        elif tau < 6.7:
            v["sam"] = dict(sourcils="hauts", bouche=parle if tau < 5.9 else "neutre", geste="montre")
            bulles["sam"] = "Regardez les chiffres : deux heures gagnées par jour !"
            v["dir"] = dict(sourcils="fronces", bouche="serree", tension=True)
            v["e1"] = dict(sourcils="hauts", bouche="ondulee")
            v["e2"] = dict(sourcils="hauts", bouche="ondulee")
        else:
            v["dir"] = dict(sourcils="fronces", bouche=parle if tau < 8.4 else "serree", tension=True, geste="parle")
            bulles["dir"] = "La réunion est terminée."
            v["sam"] = dict(sourcils="inquiets", bouche="ondulee")
            v["e1"] = dict(sourcils="inquiets", bouche="neutre")
            v["e2"] = dict(sourcils="inquiets", bouche="neutre")
    elif nom == "e1":
        if tau < 3.2:
            v["dir"] = dict(sourcils="calmes", bouche=parle if tau < 2.6 else "serree", geste="parle")
            bulles["dir"] = NON
        else:
            v["sam"] = dict(sourcils="calmes", bouche=parle if tau < 4.4 else "neutre", geste="propose")
            bulles["sam"] = "Je comprends."
    elif nom == "e2":
        if tau < 3.6:
            v["sam"] = dict(sourcils="hauts", bouche=parle if tau < 3.0 else "neutre", geste="propose")
            bulles["sam"] = "Je vous propose d'en reparler demain, tous les deux."
        else:
            v["dir"] = dict(sourcils="calmes", bouche=parle if tau < 5.0 else "sourire", geste="parle")
            bulles["dir"] = "D'accord, demain."
            v["e1"].update(bouche="sourire")
            v["e2"].update(bouche="sourire")
    elif nom == "e3":
        if tau < 3.0:
            v["sam"] = dict(sourcils="hauts", bouche=parle if tau < 2.4 else "neutre", geste="propose")
            bulles["sam"] = "Qu'est-ce qui vous retient ?"
        else:
            v["dir"] = dict(sourcils="inquiets", bouche=parle if tau < 5.8 else "neutre", geste="parle")
            bulles["dir"] = "Mon équipe n'est pas formée à ce logiciel."
    elif nom == "e4":
        if tau < 3.4:
            v["sam"] = dict(sourcils="calmes", bouche=parle if tau < 2.8 else "neutre", geste="propose")
            bulles["sam"] = "J'ajoute deux jours de formation pour votre équipe."
        else:
            v["dir"] = dict(sourcils="hauts", bouche=parle if tau < 5.2 else "sourire", geste="parle")
            bulles["dir"] = "Alors, c'est possible."
            v["sam"].update(bouche="sourire")
    elif nom == "apres":
        contrat = True
        v["sam"].update(bouche="sourire")
        if tau < 3.2:
            v["dir"] = dict(sourcils="calmes", bouche=parle if tau < 2.6 else "sourire", geste="parle")
            bulles["dir"] = "Voici le contrat signé."
        else:
            v["dir"].update(bouche="sourire")
    st.update(v=v, bulles=bulles, contrat=contrat)
    return st


# ====================================================================== dessin

QUI = dict(sam="sam", dir="directeur", e1="equipe1", e2="equipe2")


def tableau_offre(t, x0, y0, x1, y1, ts, w):
    """Le tableau blanc de la salle de réunion, avec l'offre de Sam écrite au feutre."""
    L = x1 - x0
    t.piece([(x0 - 8, y0 - 8), (x1 + 8, y0 - 8), (x1 + 8, y1 + 4), (x0 - 8, y1 + 4)], "gris", w=w * 0.8, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w * 0.8, lisse=False)
    t.piece([(x0 - 14, y1 + 4), (x1 + 14, y1 + 4), (x1 + 14, y1 + 16), (x0 - 14, y1 + 16)], "gris", w=w * 0.7, lisse=False)
    t.piece([(x0 + 0.22 * L, y1 - 4), (x0 + 0.34 * L, y1 - 4), (x0 + 0.34 * L, y1 + 4), (x0 + 0.22 * L, y1 + 4)], "ciel", w=w * 0.5, lisse=False)
    pas = (y1 - y0 - ts * 2.2) / len(OFFRE)
    with graine_fixe(t, 27):
        texte(t, x0 + 16, y0 + ts * 1.6, "Notre offre", ts * 1.15, 800)
        for k, l in enumerate(OFFRE):
            texte(t, x0 + 16, y0 + ts * 2.2 + pas * (k + 0.7), l, ts, 600, couleur="#1f3f8f")


def plan_reunion(t, fmt, st):
    """La salle de réunion de la clinique : deux membres de l'équipe et le directeur, assis face au tableau où l'offre de Sam est
    écrite ; Sam debout de l'autre côté du tableau."""
    v = st["v"]
    equipe_peinte(t, fmt, [dict(qui=QUI[q], **v[q]) for q in ("e1", "e2", "dir")], dict(qui="sam", **v["sam"]), {QUI[q]: b for q, b in st["bulles"].items()},
                  lambda t_, *c: tableau_offre(t_, *c[:4], 24 if fmt.nom == "large" else 28, 3.0), affiche=st["affiche"])


def plan_prive(t, fmt, st):
    """Le bureau du directeur, le lendemain : Sam et le directeur assis face à face à la table ronde.
    Un mois plus tard, le contrat signé est posé sur la table."""
    grand = fmt.nom == "large"
    v = st["v"]
    bulles = [({"sam": "gauche", "dir": "droite"}[q], st["bulles"][q]) for q in ("sam", "dir") if q in st["bulles"]]

    def fond(t_, cx, yc, R):
        if st["affiche"]:
            return
        lieu = "Un mois plus tard" if st["nom"] == "apres" else "Le lendemain, en privé"
        with graine_fixe(t_, 71):
            texte(t_, 30 if grand else 24, fmt.scene[0] + 32, lieu, 20 if grand else 22, 700)

    def sur_table(t_, cx, yc, b, R, w_):
        if st["contrat"]:
            feuille(t_, cx + 0.2 * R, yc, b, R, w_, lignes=4)

    table_peinte(t, fmt, dict(qui="sam", **v["sam"]), dict(qui="directeur", **v["dir"]), bulles,
               sur_table=sur_table, affiche=st["affiche"], fond=fond)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Le refus devant l'équipe"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Une offre présentée à une clinique, à l'étranger. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Le refus", 56, 800, titre=True)
            texte(t, 36, 144, "devant l'équipe", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Le souci de la face compte dans le style de conflit, mais en explique peu : 768 personnes, niveau C.",
               "Laisser une sortie honorable, refuser en privé : niveau C.",
               "Chercher le vrai frein par une question ouverte : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Le refus devant l'équipe", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Insister en public met en jeu la place de l'autre.", 27, 800)
            texte(t, 64, yb + 78, "Accepter le non devant l'équipe, puis en reparler en privé.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Le refus", 50, 800, titre=True)
            texte(t, 36, 146, "devant l'équipe", 50, 800, titre=True)
            ts, y, x = 31, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 14
            yb = y
            lignes = ["Insister en public met", "en jeu la place de l'autre."]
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
    t = ToileG(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "reunion":
        plan_reunion(t, fmt, st)
    elif plan == "table":
        plan_prive(t, fmt, st)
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
