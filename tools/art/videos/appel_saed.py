"""Vidéo pas à pas de la fiche 18 « Équipe de soins » : un appel urgent en quatre phrases (méthode SAED).

Scénario : tools/art/videos/appel_saed.md. Outils communs : outils.py, gouache.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/appel_saed.py                   # les 2 formats, puis public/videos/
  python3 tools/art/videos/appel_saed.py --images 5,20     # images fixes à ces secondes, sans vidéo
"""
from __future__ import annotations

import os
import sys

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(ICI)
sys.path.insert(0, ART)
sys.path.insert(0, ICI)

import outils as ev  # noqa: E402
from outils import (horloge, FORMATS, PAPIER, carton, coche, coupe, graine_fixe, largeur,  # noqa: E402
                              rond, sous_titre, texte)
from feutre import ellipse  # noqa: E402
from gouache import FPS, ToileG, appel_peint, lancer, melange, meuble, tenue, une_personne  # noqa: E402
from objets import CM  # noqa: E402

NOM = "appel-saed"

ETAPES = [("Avant", "Avant : un appel sans ordre"), ("Situation", "Situation : ce qui se passe maintenant"),
          ("Antécédents", "Antécédents : ce qu'il faut savoir"), ("Évaluation", "Évaluation : ce que vous en pensez"),
          ("Demande", "Demande : quoi, et pour quand")]
APRES = "Après : Rose arrive"
CARTE = [("S", "Situation"), ("A", "Antécédents"), ("E", "Évaluation"), ("D", "Demande")]
NOTES = ["Lit 12 : crie depuis 22 h", "Arrêt du traitement : 3 jours", "Pas violent, veut partir", "Venir avant 23 h 20"]

PHRASES = {
    "e1": "Le patient du lit 12 crie depuis 22 h. Il dit qu'il ne supporte plus son traitement.",
    "e2": "Il a arrêté son traitement il y a trois jours.",
    "e3": "Il n'est pas violent, mais il veut partir.",
    "e4": "Peux-tu venir dans les vingt minutes ?",
}

# (nom, durée, plan, étape, carton, sous-titres)
SCENES = [
    ("affiche", 3.5, "appel", 0, None, [(0, 3.5, "Quatre phrases, | dans l'ordre.")]),
    ("avant", 9.0, "appel", 0, None, [(0, 4.2, "À 23 h, Malo appelle Rose, | interne de garde."),
                                      (4.2, 9.0, "Sans ordre, Rose doit poser | beaucoup de questions.")]),
    ("c1", 2.0, "appel", 1, ("Étape 1", "Situation : ce qui se passe maintenant"), []),
    ("e1", 6.0, "appel", 1, None, [(0, 6.0, "Situation : ce qui se passe | maintenant.")]),
    ("c2", 2.0, "appel", 2, ("Étape 2", "Antécédents : ce qu'il faut savoir"), []),
    ("e2", 5.0, "appel", 2, None, [(0, 5.0, "Antécédents : ce qu'il faut | savoir du patient.")]),
    ("c3", 2.0, "appel", 3, ("Étape 3", "Évaluation : ce que vous en pensez"), []),
    ("e3", 5.0, "appel", 3, None, [(0, 5.0, "Évaluation : ce que vous | en pensez.")]),
    ("c4", 2.0, "appel", 4, ("Étape 4", "Demande : quoi, et pour quand"), []),
    ("e4", 7.0, "appel", 4, None, [(0, 3.6, "Demande : ce que vous attendez, | et pour quand."),
                                   (3.6, 7.0, "Rose sait tout de suite | quoi faire.")]),
    ("apres", 6.0, "arrivee", 5, None, [(0, 6.0, "Rose arrive en quinze minutes, | avec ce qu'il faut.")]),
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
    ordre = ["c1", "e1", "c2", "e2", "c3", "e3", "c4", "e4"]
    coches = 0
    for j, sc in enumerate(("e1", "e2", "e3", "e4")):
        if nom in ordre and ordre.index(nom) > ordre.index(sc):
            coches = j + 1
        if nom == sc and tau > 1.6:
            coches = j + 1
    if nom in ("affiche", "apres"):
        coches = 4
    st["coches"] = coches
    st["notes"] = coches if nom not in ("avant",) else 0
    bulle_m, bulle_r = None, None
    malo = dict(sourcils="calmes", bouche="neutre", parle=False)
    rose = dict(sourcils="calmes", bouche="neutre", parle=False)
    if nom == "avant":
        malo = dict(sourcils="inquiets", bouche="ondulee", parle=True)
        bulle_m = "Allô, c'est Malo… Le patient de la 12 ne va pas bien. Il est bizarre."
        if tau > 3.0:
            rose = dict(sourcils="fronces", bouche="parle", parle=True)
            bulle_r = "Bizarre comment ? Depuis quand ? Il a pris quoi ?"
    elif nom in PHRASES:
        malo = dict(sourcils="hauts", bouche="parle", parle=True)
        bulle_m = PHRASES[nom]
        rose = dict(sourcils="hauts", bouche="neutre", parle=False)
        if nom == "e4" and tau > 3.0:
            malo = dict(sourcils="calmes", bouche="sourire", parle=False)
            rose = dict(sourcils="calmes", bouche="parle", parle=True)
            bulle_r = "J'arrive. Je prends son dossier."
    elif nom == "affiche":
        malo = dict(sourcils="calmes", bouche="sourire", parle=False)
        rose = dict(sourcils="calmes", bouche="sourire", parle=False)
    if malo["parle"]:
        malo["bouche"] = "parle" if int(tau * 6) % 2 == 0 else ("ondulee" if nom == "avant" else "neutre")
    st.update(malo=malo, rose=rose, bulle_m=bulle_m, bulle_r=bulle_r, heure=(23, 15) if nom == "apres" else (23, 0))
    return st


# ====================================================================== dessin

ECART_TETE = 34    # pointe d'une bulle : de son bas jusqu'au-dessus de la tête de qui parle, en pixels
MARGE_TETE = 12    # une bulle reste à cette distance de toute tête dessinée


def bulle(t, rect, cible, couleur, lignes, taille, w):
    x0, y0, x1, y1 = rect
    debut = len(t.couches)
    t.piece(rond(rect, 16), couleur, w=w * 0.8, lisse=False)
    cx = min(max(cible[0], x0 + 30), x1 - 30)
    n_avant_pointe = len(t.couches)
    # la pointe s'ouvre dans la bulle : son aplat couvre le bord du bas, puis 2 traits seulement, un de chaque côté
    teinte = t.nom(couleur)
    t.aplat([(cx - 14, y1 - 2), (cx - 14, y1), (cible[0], cible[1]), (cx + 14, y1), (cx + 14, y1 - 2)], teinte, lisse=False)
    t.trait([(cx - 14, y1), (cible[0], cible[1]), (cx + 14, y1)], w=w * 0.7, lisse=False, couleur=melange(teinte, "#5B4A3F", .38))
    pointe = (n_avant_pointe, len(t.couches))
    gauche = max(18, (x1 - x0 - max(largeur(l, taille, 600) for l in lignes)) / 2)      # autant de blanc des 2 côtés du texte
    with graine_fixe(t, 5):
        for i, l in enumerate(lignes):
            texte(t, x0 + gauche, y0 + taille * 1.25 + i * taille * 1.22, l, taille, 600)
    _descendre(t, debut, pointe, rect, cible)


def _decaler(t, i0, i1, dy, pointe, cible, bas_avant):
    """Décale de dy les couches [i0, i1) d'une bulle. La pointe se resserre vers son bout,
    qui reste au-dessus de la tête de qui parle : bas_avant est le bas de la bulle avant ce décalage."""
    cy = cible[1]
    rapport = (cy - (bas_avant + dy)) / (cy - bas_avant) if abs(cy - bas_avant) > 1e-6 else 1.0
    for i in range(i0, i1):
        genre, geo, coul = t.couches[i][:3]
        reste = t.couches[i][3:]
        if genre == "texte":
            x, y, *autres = geo
            t.couches[i] = (genre, (x, y + dy, *autres), coul, *reste)
            continue
        g = np.asarray(geo, float).copy()
        if pointe[0] <= i < pointe[1]:
            g[:, 1] = np.where(g[:, 1] <= bas_avant, g[:, 1] + dy, cy + (g[:, 1] - cy) * rapport)
        else:
            g[:, 1] += dy
        t.couches[i] = (genre, g, coul, *reste)


def _descendre(t, debut, pointe, rect, cible):
    """Pose les bulles juste au-dessus de la tête de qui parle.
    Les bulles dessinées l'une après l'autre forment un groupe qui descend d'un seul bloc, sans changer leur ordre,
    jusqu'à ce que la plus basse touche presque sa tête, sans jamais recouvrir une tête dessinée.
    Toute la place se calcule avant de bouger quoi que ce soit : une bulle qui passerait un instant sous sa tête perdrait sa pointe."""
    fin = len(t.couches)
    groupe = getattr(t, "groupe_bulles", None)
    if not groupe or groupe["fin"] != debut:
        groupe = {"bulles": [], "dy": 0.0}
        t.groupe_bulles = groupe
    # une bulle du même groupe ne recouvre jamais celle d'avant : elle passe dessous, à 12 px
    x0, y0, x1, y1 = rect
    propre = 0.0
    for _, _, _, (a0, b0, a1, b1), _ in groupe["bulles"]:
        if x1 > a0 and x0 < a1:
            propre = max(propre, b1 + 12 - y0)
    avant = groupe["bulles"]
    groupe["bulles"] = [*avant, (debut, fin, pointe, (x0, y0 + propre, x1, y1 + propre), cible)]
    groupe["fin"] = fin
    dy = float("inf")
    for _, _, _, (x0, _, x1, bas), (_, cyb) in groupe["bulles"]:
        dy = min(dy, cyb - ECART_TETE - bas)
        for hx, hy, hr in getattr(t, "tetes_dessinees", []):
            if x1 > hx - hr - MARGE_TETE and x0 < hx + hr + MARGE_TETE:
                dy = min(dy, hy - hr - MARGE_TETE - bas)
    dy = max(0.0, dy)
    for i0, i1, pt, (_, _, _, bas), cib in avant:
        if abs(dy - groupe["dy"]) > 0.01:
            _decaler(t, i0, i1, dy - groupe["dy"], pt, cib, bas + groupe["dy"])
    if propre + dy > 0.01:
        _decaler(t, debut, fin, propre + dy, pointe, cible, y1)
    groupe["dy"] = dy


def bulle_auto(t, x0, x1, y0, cible, couleur, s, taille, w, equilibre=False):
    if t.h > t.w:
        # téléphone : texte des bulles 17 % plus grand, la bulle s'élargit autant autour de son milieu
        taille = round(taille * 1.17)
        lb = min(t.w - 48, (x1 - x0 - 36) * 1.17 + 36)
        x0 = min(max(24, (x0 + x1) / 2 - lb / 2), t.w - 24 - lb)
        x1 = x0 + lb
        equilibre = True
    lignes = coupe(s, taille, x1 - x0 - 36, 600)
    if equilibre and len(lignes) > 1:   # même nombre de lignes, plus étroites : pas de mot seul en dernière ligne
        n = len(lignes)
        while x1 - x0 > 200 and len(coupe(s, taille, x1 - x0 - 8 - 36, 600)) == n:
            x1 -= 8
        if cible[0] > x1 - 20:          # la bulle se rapproche de qui parle
            d = min(cible[0] - (x1 - 40), 10_000)
            x0, x1 = x0 + d, x1 + d
        lignes = coupe(s, taille, x1 - x0 - 36, 600)
    h = taille * 0.75 + len(lignes) * taille * 1.22
    bulle(t, (x0, y0, x1, y0 + h), cible, couleur, lignes, taille, w)


def carte_saed(t, x0, y0, x1, y1, coches, taille, w):
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w * 0.8, lisse=False)
    pas = (y1 - y0) / 4
    with graine_fixe(t, 9):
        for i, (l, nm) in enumerate(CARTE):
            y = y0 + pas * i + pas * 0.62
            texte(t, x0 + 14, y, l, taille, 800)
            texte(t, x0 + 14 + taille * 1.15, y, nm, taille * 0.86, 600)
            if i < coches:
                coche(t, x1 - 20, y - taille * 0.3, taille * 0.7, 2.4)
    for i in range(1, 4):
        t.trait([(x0 + 8, y0 + pas * i), (x1 - 8, y0 + pas * i)], w=1.0, lisse=False, tremble=0.2)


def bloc_notes(t, x0, y0, x1, y1, notes, taille, w):
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "sable", w=w * 0.8, lisse=False)
    for i in range(4):
        y = y0 + (y1 - y0) * (0.25 + 0.2 * i)
        t.trait([(x0 + 8, y + 4), (x1 - 8, y + 4)], w=0.8, lisse=False, tremble=0.2)
        if i < notes:
            with graine_fixe(t, 11 + i):
                texte(t, x0 + 10, y, NOTES[i], taille, 500, couleur="#1f3f8f")


def bloc_sur_table(t, x0, x1, yc, b, R, part=.5):
    """Le bloc-notes posé sur le bureau. Rend son milieu : l'encadré y mène."""
    x, u = x0 + part * (x1 - x0), R * CM
    t.piece([(x - 10 * u, yc - 2 * u), (x + 10 * u, yc - 2.4 * u), (x + 10 * u, yc + 1 * u), (x - 10 * u, yc + 1.2 * u)], "sable", w=1.5, lisse=False)
    return x, yc


def scene_appel(t, fmt, st):
    """Écran partagé : Malo au poste de soins, la carte affichée au mur au-dessus de son bureau ;
    Rose dans la chambre de garde, qui note sur un bloc posé sur son bureau (gros plan dans un encadré)."""
    w, grand = 3.0, fmt.nom == "large"
    encadre = []

    def carte(t_, x0, x1, y):
        if grand:
            carte_saed(t_, x0 + 70, y - 148, x1, y - 6, st["coches"], 20, w)
        else:                                                # au bout du bureau : la bulle prend tout le haut
            with graine_fixe(t_, 13):
                texte(t_, fmt.W - 26, y - 38, "Poste de soins, 23 h", 21, 700, "end")
            carte_saed(t_, 458, y - 22, fmt.W - 26, y + 130, st["coches"], 20, w)

    def gros_plan(t_, x0, x1, y):
        xb = x0 + .424 * (x1 - x0)                           # le bloc-notes, peint après sur le bureau
        x0, x1 = (x0, x1 - 70) if grand else (36, x1 - 96)
        encadre.extend((x0, y - (146 if grand else 136), x1, y - (6 if grand else 14)))
        t_.trait([(xb - 6, y - 14), (xb, y + (46 if grand else 36))], w=1.4, lisse=False)
        t_.piece(rond(encadre, 16), "#FFFFFF", w=w * 0.7)
        bloc_notes(t_, x0 + 16, encadre[1] + 12, x1 - 16, encadre[3] - 10, st["notes"], 15 if grand else 16, w)

    bulles = {q: b for q, b in (("malo", st["bulle_m"]), ("rose", st["bulle_r"])) if b}
    appel_peint(t, fmt, dict(qui="malo", **st["malo"]), dict(qui="rose", **st["rose"]), ("Poste de soins, 23 h" if grand else "", "Chambre de garde"), bulles,
                (None, lambda t_, x0, x1, yc, b, R: bloc_sur_table(t_, x0, x1, yc, b, R, .44)), (carte, gros_plan), affiche=st["affiche"], marge=60)


def porte_poste(t, x0, x1, y0, y1, w):
    t.piece([(x0 - 10, y0 - 10), (x1 + 10, y0 - 10), (x1 + 10, y1), (x0 - 10, y1)], "gris", w=w, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w, lisse=False)
    # poignée, à 105 cm du sol environ
    yp = y1 - (y1 - y0) * 0.48
    t.piece(rond((x0 + 14, yp - 5, x0 + 44, yp + 5), 4), "gris", w=w * 0.6)


def scene_arrivee(t, fmt, st):
    """23 h 15 : Rose arrive au poste de soins ; Malo l'accueille, debout. Le bloc-notes de Rose,
    rempli pendant l'appel, est posé sur le bureau ; l'encadré le rend lisible."""
    y0, W, w = fmt.scene[0], fmt.W, 3.0
    if fmt.nom == "large":
        e, sol, xm, xr, xh, ts = .280, 583, 350, 930, 130, 22
        porte_poste(t, 1010, 1196, y0 + 62, sol - 8, w)
        enc, yh = (516, y0 + 140, 764, y0 + 290), y0 + 110
    else:
        e, sol, xm, xr, xh, ts = .255, 896, W * .15, W * .86, 110, 24
        porte_poste(t, W * .62, W * .92, y0 + 150, sol - 8, w)
        enc, yh = (W * .235, y0 + 220, W * .795, y0 + 366), y0 + 110
    horloge(t, xh, yh, 50, st["heure"], w)
    with graine_fixe(t, 17):
        texte(t, xh, yh + 82, "23 h 15", ts, 700, "middle")
    x0, x1, yc, b = meuble(t, "bureau", (xm + xr) / 2, sol, e)
    bloc = (x0 + (x1 - x0) * .5, yc)
    t.trait([((enc[0] + enc[2]) / 2, enc[3]), bloc], w=1.4, lisse=False)
    t.piece(rond(enc, 16), "#FFFFFF", w=w * 0.7)
    bloc_notes(t, enc[0] + 14, enc[1] + 12, enc[2] - 14, enc[3] - 12, 4, 15 if fmt.nom == "large" else 16, w)
    bloc_sur_table(t, x0, x1, yc, b, e * 880 / (100 * CM))
    une_personne(t, tenue(dict(qui="malo", sourcils="calmes", bouche="sourire"), "debout"), xm, sol, e, 1)
    une_personne(t, tenue(dict(qui="rose", sourcils="hauts", bouche="neutre"), "debout"), xr, sol, e, -1)


def barre(t, fmt, etape):
    y0, y1 = fmt.barre
    t.couches.append(("papier", np.array([(0, y0), (fmt.W, y0), (fmt.W, y1), (0, y1)]), PAPIER))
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
            lab = ETAPES[etape][1] if etape < n else APRES
            if etape > 0 and etape < n:
                lab = f"Étape {etape} : " + lab
            texte(t, fmt.W / 2, y1 - 18, lab, 24, 700, "middle")
        t.trait([(0, y1 - 1), (fmt.W, y1 - 1)], w=1.2, lisse=False, tremble=0.3)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Un appel en quatre phrases", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Un appel en quatre phrases", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "La méthode SAED, de nuit, dans un service. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 228), (0, 228)]), PAPIER))
            texte(t, 36, 82, "Un appel en", 56, 800, titre=True)
            texte(t, 36, 146, "quatre phrases", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Méthode SAED : une revue de 11 études, preuve modérée au mieux, niveau B.",
               "Surtout pour les appels d'infirmier à médecin.",
               "En psychiatrie, très peu d'études : c'est une extension."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Un appel en quatre phrases", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i, (_, nm) in enumerate(ETAPES[1:], 1):
                yy = y + (i - 1) * 52
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 372
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 128), (40, yb + 128)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Quatre phrases, dans cet ordre.", 27, 800)
            texte(t, 64, yb + 78, "La demande dit quoi, et pour quand.", 25, 500)
            texte(t, 64, yb + 110, "L'autre sait tout de suite quoi faire.", 25, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 548 + j * 32, l, 23, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            carte_saed(t, 960, 130, 1210, 300, 4, 22, 2.6)
        else:
            texte(t, 36, 86, "Un appel en", 50, 800, titre=True)
            texte(t, 36, 146, "quatre phrases", 50, 800, titre=True)
            ts, y, x = 33, 222, 36
            for i, (_, nm) in enumerate(ETAPES[1:], 1):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Quatre phrases, dans cet ordre.", "La demande dit quoi, et pour quand."]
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
    t = ToileG(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "appel":
        scene_appel(t, fmt, st)
    elif plan == "arrivee":
        scene_arrivee(t, fmt, st)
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
