"""Vidéo pas à pas de la fiche 12 « Honnêteté, confiance et filtre éthique » : le retard caché.

Scénario : tools/art/videos/retard_cache.md. Outils communs : outils.py, gouache.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/retard_cache.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/retard_cache.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from outils import (FORMATS, PAPIER, carton, coupe, graine_fixe, largeur, rond,  # noqa: E402
                              sous_titre, texte)
from feutre import ellipse  # noqa: E402
from gouache import FPS, ToileG, appel_peint, lancer  # noqa: E402
from outils import coche  # noqa: E402
from objets import CM, tasse  # noqa: E402

NOM = "retard-cache"

base.ETAPES = [("Avant", "Avant : « Tout avance comme prévu »"), ("Prévenir", "Prévenir tôt, sans attendre"),
               ("La cause", "Donner la cause"), ("Un plan", "Proposer un plan daté"),
               ("Tenir", "Tenir sa promesse")]
base.APRES = "Après : la clinique reste"
ETAPES = base.ETAPES
BLEU = "#1f3f8f"
CALENDRIER = ["Semaine 1 : le composant arrive.", "Semaines 2 à 4 : montage et essais.", "Fin du mois : prototype livré.",
              "Chaque vendredi : un point avec la clinique."]

SCENES = [
    ("affiche", 3.5, "appel", 0, None, [(0, 3.5, "Une mauvaise nouvelle, | dite tôt.")]),
    ("avant", 10.0, "appel", 0, None, [(0, 3.4, "Le prototype aura | un mois de retard."),
                                       (3.4, 6.7, "Sam dit que tout va bien."),
                                       (6.7, 10.0, "La clinique l'apprend ailleurs. | Elle rompt le contrat.")]),
    ("c1", 2.0, "appel", 1, ("Étape 1", "Prévenir tôt, sans attendre"), []),
    ("e1", 6.5, "appel", 1, None, [(0, 3.2, "Sam appelle le premier, | dès le problème connu."), (3.2, 6.5, "Avant que la clinique | l'apprenne ailleurs.")]),
    ("c2", 2.0, "appel", 2, ("Étape 2", "Donner la cause"), []),
    ("e2", 6.5, "appel", 2, None, [(0, 3.2, "Dire la cause, | simplement."), (3.2, 6.5, "La clinique sait | à quoi s'attendre.")]),
    ("c3", 2.0, "feuille", 3, ("Étape 3", "Proposer un plan daté"), []),
    ("e3", 6.5, "feuille", 3, None, [(0, 3.2, "Un nouveau calendrier, | daté."), (3.2, 6.5, "Et un point | chaque vendredi.")]),
    ("c4", 2.0, "feuille", 4, ("Étape 4", "Tenir sa promesse"), []),
    ("e4", 6.5, "feuille", 4, None, [(0, 3.2, "Sam appelle | chaque vendredi."), (3.2, 6.5, "La promesse tenue | renforce la confiance.")]),
    ("apres", 6.0, "appel", 5, None, [(0, 3.0, "La clinique garde | le contrat."), (3.0, 6.0, "Elle recommande Sam | à une autre clinique.")]),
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
    sam = dict(sourcils="calmes", bouche="neutre")
    cli = dict(sourcils="calmes", bouche="neutre")
    bulles, lignes, coches = {}, 0, 0
    if nom == "affiche":
        sam.update(bouche="sourire")
        cli.update(bouche="sourire")
    elif nom == "avant":
        if tau < 3.0:
            cli.update(sourcils="hauts", bouche=parle if tau < 2.4 else "neutre")
            bulles["cli"] = "Tout va bien pour le prototype ?"
            sam.update(sourcils="inquiets")
        elif tau < 6.4:
            sam.update(sourcils="inquiets", bouche=parle if tau < 5.6 else "sourire")
            bulles["sam"] = "Tout avance comme prévu."
        else:
            cli.update(sourcils="fronces", bouche="serree")
            bulles["cli"] = "Impossible de vous croire maintenant."
            sam.update(sourcils="inquiets", bouche="ondulee")
    elif nom in ("c1", "e1"):
        if nom == "e1":
            sam.update(sourcils="inquiets", bouche=parle if tau < 2.6 else "neutre")
            bulles["sam"] = "Bonjour. J'ai une mauvaise nouvelle."
            cli.update(sourcils="hauts")
    elif nom in ("c2", "e2"):
        if nom == "e2":
            sam.update(sourcils="calmes", bouche=parle if tau < 4.6 else "neutre")
            bulles["sam"] = "Un composant manque. Le prototype aura un mois de retard."
            cli.update(sourcils="inquiets")
    elif nom in ("c3", "e3"):
        lignes = 0 if nom == "c3" else min(4, 1 + int(tau))
    elif nom in ("c4", "e4"):
        lignes = 4
        coches = 0 if nom == "c4" else min(4, int(tau / 1.3) + 1)
    elif nom == "apres":
        if tau < 3.6:
            cli.update(bouche=parle if tau < 3.0 else "sourire")
            bulles["cli"] = "Merci pour ces points chaque vendredi."
        sam.update(bouche="sourire")
        cli.update(bouche="sourire" if tau >= 3.6 else cli["bouche"])
    st.update(sam=sam, cli=cli, bulles=bulles, lignes=lignes, coches=coches)
    return st


# ====================================================================== dessin

def plan_feuille(t, fmt, st):
    """Gros plan : le nouveau calendrier envoyé à la clinique ; puis les points du vendredi, cochés un à un."""
    y0, y1 = fmt.scene
    W = fmt.W
    w = 3.0
    t.piece([(0, y0), (W, y0), (W, y1), (0, y1)], "sable", w=0.0, lisse=False, encre=False)
    if fmt.nom == "large":
        x0, x1, ya, yb, ts = 260, 1020, y0 + 30, y1 - 24, 28
    else:
        x0, x1, ya, yb, ts = 36, W - 36, y0 + 60, y1 - 100, 26
    t.piece([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], "#FFFFFF", w=w * 0.8, lisse=False)
    pas = ts * 1.75
    with graine_fixe(t, 33):
        y = ya + pas
        texte(t, x0 + 28, y, "Prototype : nouveau calendrier", ts, 800)
        for k_, l in enumerate(CALENDRIER):
            y += pas * 1.05
            if st["lignes"] > k_:
                for j_, sous in enumerate(coupe(l, ts, x1 - x0 - 80, 600)):
                    texte(t, x0 + 40, y + j_ * ts * 1.2, sous, ts, 600, couleur=BLEU)
                    if j_:
                        y += ts * 1.2
        if st["coches"]:
            y += pas * 1.2
            texte(t, x0 + 40, y, "Points faits :", ts, 800)
            xc = x0 + 40 + largeur("Points faits : ", ts, 800) + 10
            for k_ in range(4):
                cx = xc + k_ * ts * 2.6
                t.piece(rond((cx, y - ts * 0.95, cx + ts * 1.6, y + ts * 0.35), 6), "#FFFFFF", w=1.8)
                if k_ < st["coches"]:
                    coche(t, cx + ts * 0.8, y - ts * 0.3, ts * 0.9, 2.6)
            with graine_fixe(t, 34):
                for k_ in range(4):
                    texte(t, xc + k_ * ts * 2.6 + ts * 0.8, y + ts * 1.25, "ven.", ts * 0.6, 600, "middle")
    stylo(t, x1 + 30 if fmt.nom == "large" else x1 - 190, yb - 40 if fmt.nom == "large" else yb + 60, 150, w)


def objets_bureau(t, x0, x1, yc, R, w, qui):
    """Ce qui situe chaque bureau : chez Sam, une tasse et le carton du prototype ; à la clinique, une tasse et un dossier."""
    u = R * CM
    if qui == "sam":
        tasse(t, x0 + 0.78 * (x1 - x0), yc, R, "sable")
        bx, by = x0 + 0.42 * (x1 - x0), yc + 1.0 * u
        t.piece([(bx - 16 * u, by), (bx + 16 * u, by), (bx + 16 * u, by - 14 * u), (bx - 16 * u, by - 14 * u)], "sable", w=w * 0.6, lisse=False)
        t.piece([(bx - 16 * u, by - 14 * u), (bx + 16 * u, by - 14 * u), (bx + 13 * u, by - 18 * u), (bx - 13 * u, by - 18 * u)], "sable",
                w=w * 0.5, lisse=False)
        t.trait([(bx - 3 * u, by - 14 * u), (bx - 2 * u, by - 18 * u)], w=w * 0.3, lisse=False, tremble=0.05)
        t.trait([(bx + 3 * u, by - 14 * u), (bx + 2 * u, by - 18 * u)], w=w * 0.3, lisse=False, tremble=0.05)
    else:
        tasse(t, x0 + 0.22 * (x1 - x0), yc, R, "lavande")
        fx = x0 + 0.55 * (x1 - x0)
        t.piece([(fx - 12 * u, yc - 2.4 * u), (fx + 12 * u, yc - 2.8 * u), (fx + 12 * u, yc + 1.2 * u), (fx - 12 * u, yc + 1.4 * u)],
                "#FFFFFF", w=w * 0.5, lisse=False)


def plan_appel(t, fmt, st):
    """Écran partagé : Sam à son bureau, à gauche ; la responsable de la clinique à son bureau, à droite. Tous deux au téléphone."""
    def pose_(qui):
        return lambda t_, x0, x1, yc, b, R: objets_bureau(t_, x0, x1, yc, R, 2.6, qui)
    appel_peint(t, fmt, dict(qui="sam", **st["sam"]), dict(qui="responsable", **st["cli"]), ("L'entreprise de Sam", "La clinique"),
                {dict(sam="sam", cli="responsable")[q]: b for q, b in st["bulles"].items()}, (pose_("sam"), pose_("cli")), affiche=st["affiche"])


def affiche(t, fmt):
    with graine_fixe(t, 51):
        titre = "Une mauvaise nouvelle"
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, titre, 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur(titre, 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Le retard d'un prototype, dans une jeune entreprise. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 228), (0, 228)]), PAPIER))
            texte(t, 36, 82, "Une mauvaise", 56, 800, titre=True)
            texte(t, 36, 144, "nouvelle", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Après un mensonge découvert, la confiance ne revient pas en entier : une expérience, niveau C.",
               "Après des actes peu fiables, des actes fiables la font revenir : même expérience.",
               "Prévenir tôt, avec la cause et un plan : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Une mauvaise nouvelle, dite tôt", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Un mensonge semble gagner du temps. Il coûte la relation.", 27, 800)
            texte(t, 64, yb + 78, "Prévenir tôt, avec la cause et un plan, puis tenir sa promesse.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Une mauvaise", 50, 800, titre=True)
            texte(t, 36, 146, "nouvelle", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Un mensonge coûte", "la relation."]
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
    if plan == "appel":
        plan_appel(t, fmt, st)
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


if __name__ == "__main__":
    lancer(sys.modules[__name__])
