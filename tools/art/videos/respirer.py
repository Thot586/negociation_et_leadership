"""Vidéo pas à pas de la fiche 2 « Le stress » : respirer lentement, avec une longue expiration.

Scénario : tools/art/videos/respirer.md. Les outils communs (toile, textes, cartons, sous-titres, formats)
viennent de ecouter_verifier.py, la vidéo de la fiche 3.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/respirer.py                    # les 2 formats, puis public/videos/
  python3 tools/art/videos/respirer.py --images 5,24.5    # images fixes à ces secondes, sans vidéo
"""
from __future__ import annotations

import math
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(ICI), ICI]

import outils as ev  # noqa: E402
from outils import (FORMATS, horloge, carton, coche, coupe, graine_fixe, k, largeur,  # noqa: E402
                              mix, rond, sous_titre, texte)
from feutre import ellipse  # noqa: E402
from gouache import FPS, ToileG, lancer, meuble, une_personne  # noqa: E402
from objets import CM, tasse  # noqa: E402

NOM = "respirer"

ETAPES = [("Avant", "Avant : un souffle court"), ("Inspirer", "Inspirer par le nez"),
          ("Encore", "Une petite inspiration en plus"), ("Expirer", "Expirer longtemps par la bouche"),
          ("Recommencer", "Recommencer quelques minutes")]

# ====================================================================== déroulé

# (nom, durée, plan, étape, carton, sous-titres [(début, fin, texte)])
SCENES = [
    ("affiche", 3.5, "rapproche", 0, None, [(0, 3.5, "Respirer lentement, | avec une longue expiration.")]),
    ("avant", 10.5, "large", 0, None, [(0, 6.0, "Camille a une réunion difficile | à 14 h."),
                                       (6.0, 10.5, "Son souffle est court, | ses épaules montent.")]),
    ("c1", 2.0, "rapproche", 1, ("Étape 1", "Inspirer par le nez"), []),
    ("e1", 9.0, "rapproche", 1, None, [(0, 5.0, "Inspirez par le nez, | sans forcer."),
                                       (5.0, 9.0, "Le ventre se gonfle | doucement.")]),
    ("c2", 2.0, "rapproche", 2, ("Étape 2", "Une petite inspiration en plus"), []),
    ("e2", 9.0, "rapproche", 2, None, [(0, 4.8, "Ajoutez une petite inspiration, | par le nez."),
                                       (4.8, 9.0, "Deux inspirations : | c'est le soupir cyclique.")]),
    ("c3", 2.0, "rapproche", 3, ("Étape 3", "Expirer longtemps par la bouche"), []),
    ("e3", 10.0, "rapproche", 3, None, [(0, 4.5, "Soufflez lentement | par la bouche."),
                                        (4.5, 10.0, "L'expiration dure | plus longtemps | que l'inspiration.")]),
    ("c4", 2.0, "rapproche", 4, ("Étape 4", "Recommencer quelques minutes"), []),
    ("e4", 19.0, "rapproche", 4, None, [(0, 6.0, "Recommencez, à votre rythme, | sans forcer."),
                                        (6.0, 12.5, "Dans un essai : | 5 minutes par jour, | pendant un mois."),
                                        (12.5, 19.0, "En cas de crise de panique, | ne forcez pas.")]),
    ("apres", 7.0, "large", 5, None, [(0, 7.0, "Sur plusieurs séances, | la respiration lente | réduit un peu le stress.")]),
    ("fin", 6.5, "fin", 5, None, []),
]
VITESSE_VRAIE = ("avant", "e1", "e2", "e3", "e4")   # le souffle garde son rythme : rythme.py n'allonge pas ces scènes


def debuts():
    d, t = {}, 0.0
    for nom, duree, *_ in SCENES:
        d[nom] = t
        t += duree
    return d, t


# ====================================================================== souffle

def cycle(u):
    """Un cycle complet à partir de u = 0 : inspiration 2 s, pause, petite inspiration 0,7 s,
    expiration 6 s, pause. Renvoie (niveau d'air 0..1, phase, compte)."""
    if u < 0:
        return 0.0, None, ""
    if u < 2.0:
        return 0.7 * k(u, 0, 2.0), "nez", f"Inspirer : {1 if u < 1.0 else 2}"
    if u < 2.25:
        return 0.7, None, "Inspirer : 2"
    if u < 2.95:
        return mix(0.7, 1.0, k(u, 2.25, 2.95)), "nez", "Encore un peu"
    if u < 8.95:
        e = (u - 2.95) / 6.0
        return 1.0 - e, "bouche", f"Expirer : {min(6, int(e * 6) + 1)}"
    return 0.0, None, ""


DUREE_CYCLE = 9.45


def souffle_court(tau):
    """Avant : souffle rapide et haut, environ un cycle par seconde et demie."""
    return 0.18 + 0.12 * (0.5 - 0.5 * math.cos(2 * math.pi * tau / 1.5))


def etat(i, fmt_nom):
    tau_g = i / FPS
    d, total = debuts()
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
    # état de Camille : de tendu (0) à apaisé (1)
    calme, air, phase, compte, heure = 1.0, 0.1, None, "", (14, 0)
    if nom == "affiche":
        air = 0.35
    elif nom == "avant":
        calme, heure = 0.0, (13, 55)
        air = souffle_court(tau)
    elif nom in ("c1", "c2", "c3", "c4"):
        calme = {"c1": 0.05, "c2": 0.15, "c3": 0.25, "c4": 0.35}[nom]
        air = 0.0 if nom != "c4" else 0.0
    elif nom == "e1":
        calme = mix(0.05, 0.15, tau / duree)
        u = tau - 3.0      # le temps de lire la consigne, puis le geste
        air, phase, compte = cycle(min(u, 2.0)) if u < 2.0 else (0.7, None, "Inspirer : 2")
        if u < 0:
            air, phase, compte = 0.0, None, ""
    elif nom == "e2":
        calme = mix(0.15, 0.25, tau / duree)
        air, phase, compte = cycle(min(tau - 1.6, 2.95))
        if tau - 1.6 >= 2.95:
            air, phase, compte = 1.0, None, "Encore un peu"
    elif nom == "e3":
        calme = mix(0.25, 0.4, tau / duree)
        u = tau - 2.4
        if u < 0:
            air, phase, compte = 1.0, None, "Encore un peu"
        else:
            air, phase, compte = cycle(2.95 + min(u, 6.0))
            if u >= 6.0:
                air, phase, compte = 0.0, None, "Expirer : 6"
    elif nom == "e4":
        u = tau - 0.2
        n = int(u // DUREE_CYCLE)
        air, phase, compte = cycle(u - n * DUREE_CYCLE) if n < 2 else (0.0, None, "")
        calme = mix(0.4, 1.0, k(tau, 0, 17.0))
    elif nom == "apres":
        calme = 1.0
        air = 0.2 + 0.25 * (0.5 - 0.5 * math.cos(2 * math.pi * tau / 8.0))
    st["camille"] = camille(calme, air, phase, round((tau * 2.2) % 1.0, 2) if phase else 0.0,
                            "genoux" if nom in ("avant", "apres") else "ventre")
    st["compte"] = compte
    st["heure"] = heure
    st["jauge"] = plan == "rapproche" and nom not in ("affiche",)
    return st


# ====================================================================== dessin

def camille(calme, air, phase=None, ph=0.0, geste="ventre"):
    """Camille, de tendue (0) à apaisée (1) : la mine, les épaules, le ventre qui se gonfle, l'air qui entre et qui sort."""
    bouche = "o" if phase == "bouche" else "neutre" if phase == "nez" else "serree" if calme < 0.3 else "neutre" if calme < 0.85 else "sourire"
    monte = (1 - k(calme, 0, 0.6)) * (0.55 + 1.5 * air if geste == "genoux" else 0.55)
    return dict(qui="camille", geste=geste, sourcils="inquiets" if calme < 0.6 else "calmes", bouche=bouche,
                tension=calme < 0.5, air=round(air if geste == "ventre" else 0.35 * air, 3), monte=round(monte, 3),
                souffle=phase == "bouche", inspire=phase == "nez", ph=ph)


def porte(t, x0, x1, y0, y1, w, taille):
    """La porte de la salle de réunion : huisserie, vantail à 2 panneaux, béquille, plaque."""
    l, h = x1 - x0, y1 - y0
    t.piece([(x0 - 11, y0 - 11), (x1 + 11, y0 - 11), (x1 + 11, y1), (x0 - 11, y1)], "#D8CBB0", w=w * 0.8, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#F3ECDD", w=w * 0.8, lisse=False)
    for a, b in ((0.25, 0.50), (0.60, 0.93)):
        t.piece(rond((x0 + 0.16 * l, y0 + a * h, x1 - 0.12 * l, y0 + b * h), 4), "#EBE2CE", w=w * 0.5)
    t.piece(rond((x0 + 0.05 * l, y0 + 0.515 * h, x0 + 0.11 * l, y0 + 0.585 * h), 3), "#B9BEC4", w=w * 0.4)
    t.trait([(x0 + 0.08 * l, y0 + 0.535 * h), (x0 + 0.21 * l, y0 + 0.535 * h)], w=w * 1.9, lisse=False, couleur="#8C939B")
    pw, cx = largeur("Salle de réunion", taille, 700) + 22, (x0 + x1) / 2
    t.piece(rond((cx - pw / 2, y0 + 30, cx + pw / 2, y0 + 30 + taille * 1.7), 6), "lavande", w=w * 0.7)
    texte(t, cx, y0 + 30 + taille * 1.2, "Salle de réunion", taille, 700, "middle")


def jauge(t, x, y0, y1, larg, air, compte, taille, w):
    """Jauge d'air : se remplit à l'inspiration, se vide lentement à l'expiration."""
    t.piece(rond((x, y0, x + larg, y1), larg / 2 - 1), "#FFFFFF", w=w)
    h = (y1 - y0 - 8) * max(min(air, 1.0), 0.0)
    if h > 6:
        t.aplat(rond((x + 4, y1 - 4 - h, x + larg - 4, y1 - 4), min(larg / 2 - 5, h / 2)), "ciel", lisse=True, decalage=(0, 0))
    with graine_fixe(t, 71):
        texte(t, x + larg / 2, y0 - 16, "Air", taille, 800, "middle")
        if compte:
            texte(t, x + larg / 2, y1 + taille * 1.5, compte, taille, 700, "middle")


def scene_large(t, fmt, st):
    """La pièce : l'horloge, la porte de la salle de réunion, Camille assise près de son bureau."""
    w, c = 3.2, st["camille"]
    heure = f"{st['heure'][0]} h {st['heure'][1]:02d}".replace(" h 00", " h")
    if fmt.nom == "large":
        e, x, sol, xb, xh, yh, ts = .345, 300, 583, 652, 128, 176, 22
        porte(t, 980, 1160, 150, sol - 12, w, 19)
    else:
        e, x, sol, xb, xh, yh, ts = .42, 190, 896, 566, 104, 232, 24
        porte(t, 500, 676, 250, sol - 16, w, 19)
    horloge(t, xh, yh, 48, st["heure"], w)
    texte(t, xh, yh + 82, heure, ts, 700, "middle")
    x0, x1, yc, b = meuble(t, "bureau", xb, sol - 14, e)
    R = e * 880 / (100 * CM)
    tasse(t, x0 + 0.34 * (x1 - x0), yc, R)
    u, fx = R * CM, x0 + 0.66 * (x1 - x0)
    t.piece([(fx - 13 * u, yc + 1.0 * b), (fx - 9 * u, yc - 0.5 * b), (fx + 15 * u, yc - 0.5 * b), (fx + 13 * u, yc + 1.0 * b)], "#FFFFFF", w=w * 0.5, lisse=False)
    une_personne(t, c, x, sol, e, 1, chaise=True)


def scene_rapproche(t, fmt, st):
    """Camille seule, en grand, et la jauge d'air."""
    W, affiche_ = fmt.W, st.get("affiche")
    if fmt.nom == "large":
        e, x, sol = (.37 if affiche_ else .405), W * (.46 if affiche_ else .42), 583
        jx, jy0, jy1, jl, jt = W * 0.70, 170, 480, 64, 26
    else:
        e, x, sol = (.53 if affiche_ else .575), W * (.44 if affiche_ else .36), 900
        jx, jy0, jy1, jl, jt = W * 0.782, 250, 560, 64, 28
    une_personne(t, st["camille"], x, sol, e, 1, chaise=True)
    if st["jauge"]:
        jauge(t, jx, jy0, jy1, jl, st["camille"]["air"], st["compte"], jt, 2.6)


def barre(t, fmt, etape):
    y0, y1 = fmt.barre
    with graine_fixe(t, 21):
        n = len(ETAPES)
        if fmt.nom == "large":
            ts = 19
            noms = [("", "Avant")] + [(str(i), nm) for i, (nm, _) in enumerate(ETAPES[1:], 1)]
            ws = [largeur(ev.fr((a + "  " if a else "") + b), ts, 700) + 34 for a, b in noms]
            gap = 12
            x = (fmt.W - sum(ws) - gap * (n - 1) - 15 * min(etape, n)) / 2
            yc = (y0 + y1) / 2 - 1
            for i, ((num, nm), wi) in enumerate(zip(noms, ws)):
                fait, cours = i < etape, i == etape
                if fait:
                    wi += 15
                t.piece(rond((x, yc - 17, x + wi, yc + 17), 15), "ciel" if cours else ("gris" if fait else "#FFFFFF"),
                        w=2.0 if cours else 1.4)
                tx = x + 17
                if fait:
                    coche(t, x + 19, yc + 1, 10, 2.2)
                    tx = x + 32
                if num:
                    texte(t, tx, yc + ts * 0.36, num, ts, 800)
                    tx += largeur(num + "  ", ts, 800)
                texte(t, tx, yc + ts * 0.36, nm, ts, 700 if cours else 500)
                x += wi + gap
        else:
            r, gap = 25, 22
            wi = [2.6 * r] + [2 * r] * (n - 1)
            x = (fmt.W - sum(wi) - gap * (n - 1)) / 2
            yc = y0 + 38
            for i in range(n):
                fait, cours = i < etape, i == etape
                t.piece(rond((x, yc - r, x + wi[i], yc + r), r - 1), "ciel" if cours else ("gris" if fait else "#FFFFFF"),
                        w=2.2 if cours else 1.5)
                cx = x + wi[i] / 2
                if fait:
                    coche(t, cx, yc + 1, 16, 2.6)
                else:
                    texte(t, cx, yc + 9, "Avant" if i == 0 else str(i), 17 if i == 0 else 26, 800, "middle")
                x += wi[i] + gap
            if etape == 0:
                lab = "Avant : un souffle court"
            elif etape < n:
                lab = f"Étape {etape} : " + ETAPES[etape][1][0].lower() + ETAPES[etape][1][1:]
            else:
                lab = "Après : un souffle plus lent"
            texte(t, fmt.W / 2, y1 - 18, lab, 26, 700, "middle")
        t.trait([(0, y1 - 1), (fmt.W, y1 - 1)], w=1.2, lisse=False, tremble=0.3)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            texte(t, 48, 70, "Respirer lentement", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Respirer lentement", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Avant une réunion difficile. Cas fictif.", 22, 500)
        else:
            texte(t, 36, 82, "Respirer", 58, 800, titre=True)
            texte(t, 36, 146, "lentement", 58, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Respiration lente : une méta-analyse de 12 essais, effet modeste, niveau A.",
               "Soupir cyclique : un essai exploratoire, niveau C. L'avantage d'une expiration longue n'est pas prouvé.",
               "Juste avant une conversation : effet non mesuré."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Respirer lentement", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i, (_, nm) in enumerate(ETAPES[1:], 1):
                yy = y + (i - 1) * 52
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, nm + ".", ts, 600)
            yb = 372
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 128), (40, yb + 128)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Une expiration plus longue que l'inspiration.", 27, 800)
            texte(t, 64, yb + 78, "Sans forcer, à votre rythme.", 25, 500)
            texte(t, 64, yb + 110, "En cas de crise de panique, ne forcez pas la respiration.", 25, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 548 + j * 32, l, 23, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            une_personne(t, camille(1.0, 0.3), 1010, 356, .26, 1, chaise=True)
        else:
            texte(t, 36, 86, "Respirer", 52, 800, titre=True)
            texte(t, 36, 146, "lentement", 52, 800, titre=True)
            ts, y, x = 36, 226, 36
            for i, (_, nm) in enumerate(ETAPES[1:], 1):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(nm + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 18
            yb = y
            lignes = coupe("Une expiration plus longue que l'inspiration.", 33, fmt.W - 96, 800)
            autres = coupe("Sans forcer. En cas de crise de panique, ne forcez pas la respiration.", 31, fmt.W - 96, 500)
            hb = 34 + (len(lignes) + len(autres)) * 42
            t.piece([(24, yb), (fmt.W - 24, yb), (fmt.W - 24, yb + hb), (24, yb + hb)], "sauge", w=2.2, lisse=False)
            yy = yb + 48
            for l in lignes:
                texte(t, 48, yy, l, 33, 800)
                yy += 42
            for l in autres:
                texte(t, 48, yy, l, 31, 500)
                yy += 42
            y = yb + hb + 50
            for l0 in PREUVES_FIN:
                for l in coupe(l0, 30, fmt.W - 72, 600):
                    texte(t, 36, y, l, 30, 600)
                    y += 37
                y += 8
            texte(t, 36, 1250, "Cas fictif", 32, 700)


def dessiner(fmt_nom, st, graine):
    fmt = FORMATS[fmt_nom]
    t = ToileG(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "large":
        scene_large(t, fmt, st)
    elif plan == "rapproche":
        scene_rapproche(t, fmt, st)
    elif plan == "fin":
        carte_fin(t, fmt, st)
    if st.get("carton"):
        carton(t, fmt, *st["carton"])
    if plan != "fin":
        if st.get("affiche"):
            sous_titre(t, fmt, st.get("sous_titre"))
            affiche(t, fmt)
        else:
            barre(t, fmt, st["etape"])
            sous_titre(t, fmt, st.get("sous_titre"))
    return t


if __name__ == "__main__":
    lancer(sys.modules[__name__])
