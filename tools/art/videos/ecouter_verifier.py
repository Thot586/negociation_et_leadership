"""Vidéo pas à pas de la fiche 3 « Écouter et vérifier » : cas fictif « Une nuit chargée ».

Scénario : tools/art/videos/ecouter_verifier.md. Outils communs : outils.py, gouache.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/ecouter_verifier.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/ecouter_verifier.py --images 5,24.5   # images fixes à ces secondes, sans vidéo
"""
from __future__ import annotations

import math
import os
import sys
from dataclasses import dataclass

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(ICI), ICI]

from feutre import INK, ellipse  # noqa: E402
from gouache import FPS, PXM, ToileG, bulles_des_gens, lancer, meuble, une_personne  # noqa: E402
from objets import nuage  # noqa: E402
from outils import (FORMATS, POLICE, POLICE_TITRE, V, carton, coche, coupe, fr, graine_fixe, horloge, k,  # noqa: E402
                    largeur, mix, rond, sous_titre, texte)

NOM = "ecouter-verifier"

# ====================================================================== décor


@dataclass
class Camera:
    """Le mur en centimètres : x vers la droite, hauteur au-dessus du sol, u pixels par centimètre."""
    ox: float
    sol: float
    u: float

    def X(self, x):
        return self.ox + x * self.u

    def Y(self, h):
        return self.sol - h * self.u

    def P(self, x, h):
        return V(self.X(x), self.Y(h))


# Les 3 plans de chaque format, en pixels : échelle et sol des personnes, comptoir, porte et horloge, places, bulles.
# La porte de la chambre 12 est derrière Sacha ; Camille part vers la gauche, loin de cette porte.
PLANS = {
    "large": dict(
        couloir=dict(e=.235, sol=583, comptoir=300, porte=985, horloge=(66, 150, 36), camille=250, pres=560, sacha=830, haut=146, tb=22, zone=(118, 960)),
        proche=dict(e=.285, sol=583, pres=452, sacha=800, haut=78, tb=23, zone=(60, 1220))),
    "portrait": dict(
        couloir=dict(e=.290, sol=896, comptoir=214, horloge=(636, 206, 44), camille=196, pres=250, sacha=560, haut=362, tb=23, zone=(24, 696)),
        porte=dict(e=.250, sol=896, porte=444, horloge=(84, 212, 44), pres=100, sacha=312, haut=398, tb=22, zone=(24, 432)),
        proche=dict(e=.355, sol=896, pres=196, sacha=540, haut=216, tb=24, zone=(24, 696))),
}
PLANS["large"]["porte"] = PLANS["large"]["couloir"]


def porte_chambre(t, cam, x0, w, numero="12"):
    """Porte de chambre à un vantail et demi (passage d'un lit) : huisserie, semi-fixe de 30 cm,
    vantail de 90 cm, béquille et cylindre à 105 cm, 3 paumelles, plaques de protection basses,
    plaque du numéro sur le vantail. 120 x 204 cm."""
    P = cam.P
    wf = w * 0.7
    t.piece([P(x0 - 6, 0), P(x0 - 6, 210), P(x0 + 126, 210), P(x0 + 126, 0)], "gris", w=w, lisse=False)
    # semi-fixe et vantail
    t.piece([P(x0, 0), P(x0, 204), P(x0 + 30, 204), P(x0 + 30, 0)], "sable", w=wf, lisse=False)
    t.piece([P(x0 + 30, 0), P(x0 + 30, 204), P(x0 + 120, 204), P(x0 + 120, 0)], "sable", w=wf, lisse=False)
    # plaques de protection basses, en inox
    for a, b in ((x0 + 3, x0 + 27), (x0 + 33, x0 + 117)):
        t.piece([P(a, 2), P(a, 26), P(b, 26), P(b, 2)], "gris", w=wf * 0.8, lisse=False)
    # verrou du semi-fixe, en haut
    t.trait([P(x0 + 26, 188), P(x0 + 26, 198)], w=wf * 1.2, lisse=False, tremble=0.05)
    # paumelles côté droit
    for h in (24, 102, 180):
        t.piece([P(x0 + 118.5, h), P(x0 + 118.5, h + 11), P(x0 + 121.5, h + 11), P(x0 + 121.5, h)], "gris", w=wf * 0.7, lisse=False)
    # béquille : rosace, levier vers les paumelles, cylindre dessous
    t.piece(rond((cam.X(x0 + 34), cam.Y(112), cam.X(x0 + 38.5), cam.Y(94)), max(1.0, 2 * cam.u)), "#FFFFFF", w=wf * 0.8)
    lev = [P(x0 + 36, 106.2), P(x0 + 49, 106.6), P(x0 + 50.5, 105.2), P(x0 + 49, 103.4), P(x0 + 36, 103.8)]
    t.piece(lev, "#FFFFFF", w=wf * 0.8, lisse=False)
    t.couches.append(("encre", ellipse(*P(x0 + 36.2, 97.5), 1.1 * cam.u, 1.1 * cam.u, n=10), INK))
    # plaque du numéro au-dessus de la porte, visible de loin dans le couloir
    pl = (cam.X(x0 + 42), cam.Y(238), cam.X(x0 + 78), cam.Y(214))
    t.piece(rond(pl, 2 * cam.u), "#FFFFFF", w=wf)
    with graine_fixe(t, 5):
        texte(t, (pl[0] + pl[2]) / 2, pl[3] - 5.2 * cam.u, numero, 15 * cam.u, 800, "middle")


# ====================================================================== presse-papiers et planning

LIGNES_PLANNING = [("21 h", "Tour : Sacha"), ("23 h", "Tour : Noa"), ("1 h 30", "Noa : libre"), ("2 h", "Pause : Noa")]


LIGNES_Y = (0.25, 0.365, 0.48, 0.685)   # hauteur de chaque ligne sur la feuille ; la note s'écrit sous la 3e
NOTE = "avec Sacha, ch. 12"
STYLO = "#1f3f8f"                        # encre de stylo bleu, pour l'ajout écrit à la main


def planchette(t, cx, cy, h, angle, w, lignes_texte, taille, surligne=None, note=None):
    """Presse-papiers A4 (planchette 23 x 32 cm, coins arrondis), pince à ressort (lame, charnière, anneau),
    feuille du planning.
    note : de 0 à 1, « libre » se barre et « avec Sacha, ch. 12 » s'écrit au stylo sous la ligne de 1 h 30."""
    wf = w * 0.65
    a = math.radians(angle)
    L, H = h * 23 / 32, h

    def Q(x, y):
        c, s = math.cos(a), math.sin(a)
        return V(cx + c * x - s * y, cy + s * x + c * y)

    r = 0.05 * L
    t.piece([Q(-L / 2 + r, -H / 2), Q(L / 2 - r, -H / 2), Q(L / 2, -H / 2 + r), Q(L / 2, H / 2 - r),
             Q(L / 2 - r, H / 2), Q(-L / 2 + r, H / 2), Q(-L / 2, H / 2 - r), Q(-L / 2, -H / 2 + r)], "sable", w=w, lisse=False)
    m = 0.07 * L
    fx0, fx1, fy0, fy1 = -L / 2 + m, L / 2 - m, -H / 2 + 0.08 * H, H / 2 - m
    t.piece([Q(fx0, fy0), Q(fx1, fy0), Q(fx1, fy1), Q(fx0, fy1)], "#FFFFFF", w=wf, lisse=False)
    ts = taille
    with graine_fixe(t, 11):
        ytit = fy0 + 0.13 * H
        p = Q(fx0 + 0.08 * L, ytit)
        t.couches.append(("texte", (p[0], p[1], "Nuit", ts * 1.2, 800, "start", POLICE_TITRE), INK))
        t.trait([Q(fx0 + 0.08 * L, ytit + ts * 0.45), Q(fx1 - 0.08 * L, ytit + ts * 0.45)], w=wf * 0.9, lisse=False, tremble=0.1)
        for i, (heure, quoi) in enumerate(lignes_texte):
            yy = fy0 + LIGNES_Y[i] * H
            if surligne is not None and abs(i - surligne) < 0.01:
                t.piece([Q(fx0 + 0.04 * L, yy - ts * 0.98), Q(fx1 - 0.04 * L, yy - ts * 0.98),
                         Q(fx1 - 0.04 * L, yy + ts * 0.42), Q(fx0 + 0.04 * L, yy + ts * 0.42)], "ciel", w=None, lisse=False, encre=False)
            p1, p2 = Q(fx0 + 0.08 * L, yy), Q(fx0 + 0.4 * L, yy)
            t.couches.append(("texte", (p1[0], p1[1], fr(heure), ts, 800, "start", POLICE), INK))
            t.couches.append(("texte", (p2[0], p2[1], fr(quoi), ts * 0.92, 500, "start", POLICE), INK))
            if i == 2 and note is not None and note > 0:
                # « libre » barré d'un trait de stylo, puis l'ajout écrit dessous
                debut = largeur(fr(quoi.split(":")[0] + ": "), ts * 0.92, 500)
                fin = largeur(fr(quoi), ts * 0.92, 500)
                yb = yy - ts * 0.3
                x0b = fx0 + 0.4 * L + debut - ts * 0.1
                x1b = x0b + (fin - debut + ts * 0.2) * min(1.0, note * 4)
                t.couches.append(("encre", np.array([Q(x0b, yb - 1.2), Q(x1b, yb - 1.6), Q(x1b, yb + 1.2), Q(x0b, yb + 1.6)]), STYLO))
                n = int(round(len(NOTE) * min(1.0, max(0.0, (note - 0.25) / 0.75))))
                if n:
                    pn = Q(fx0 + 0.1 * L, yy + 0.09 * H)
                    t.couches.append(("texte", (pn[0], pn[1], fr(NOTE[:n]), ts * 0.95, 600, "start", POLICE_TITRE), STYLO))
            if i < len(lignes_texte) - 1:
                yl = yy + (0.125 if i == 2 else 0.05) * H
                t.trait([Q(fx0 + 0.05 * L, yl), Q(fx1 - 0.05 * L, yl)], w=wf * 0.4, lisse=False, tremble=0.1)
    # pince : lame, charnière, anneau
    t.piece([Q(-0.22 * L, -H / 2 - 0.035 * H), Q(0.22 * L, -H / 2 - 0.035 * H), Q(0.26 * L, -H / 2 + 0.06 * H),
             Q(0.17 * L, -H / 2 + 0.12 * H), Q(-0.17 * L, -H / 2 + 0.12 * H), Q(-0.26 * L, -H / 2 + 0.06 * H)], "#FFFFFF", w=wf * 1.1, lisse=False)
    t.trait([Q(-0.2 * L, -H / 2 + 0.02 * H), Q(0.2 * L, -H / 2 + 0.02 * H)], w=wf * 0.8, lisse=False, tremble=0.04)
    t.contour(list(ellipse(*Q(0, -H / 2 - 0.06 * H), 0.07 * L, 0.035 * H, rot=a, n=14)), w=wf)
    return Q


def stylo(t, x, y, L):
    """Un stylo bleu, la pointe en (x, y), tenu comme pour écrire."""
    a = math.radians(-52)
    u, n = V(math.cos(a), math.sin(a)), V(-math.sin(a), math.cos(a))
    o, e = V(x, y), .045 * L
    t.piece([o, o + u * .10 * L + n * e * .7, o + u * .10 * L - n * e * .7], "gris", w=1.6, lisse=False)
    t.piece([o + u * .10 * L + n * e, o + u * .96 * L + n * e, o + u * .96 * L - n * e, o + u * .10 * L - n * e], "#5E7FC4", w=1.8, lisse=False)
    t.piece([o + u * .62 * L + n * e * 1.25, o + u * L + n * e * 1.25, o + u * L - n * e * 1.25, o + u * .62 * L - n * e * 1.25], "#3C5C9E", w=1.8, lisse=False)


def nuage_chambre(t, cx, cy, rx, ry, vers, w, u):
    """Nuage de pensée : la porte de la chambre 12 et sa plaque."""
    nuage(t, cx, cy, rx, ry, vers=vers, couleur="lavande", w=w)
    s = ry * 1.35 / 240
    x0, yb = cx - 60 * s, cy + ry * 0.72
    t.piece([(x0 - 5 * s, yb), (x0 - 5 * s, yb - 209 * s), (x0 + 125 * s, yb - 209 * s), (x0 + 125 * s, yb)], "gris", w=w * 0.7, lisse=False)
    t.piece([(x0, yb), (x0, yb - 204 * s), (x0 + 120 * s, yb - 204 * s), (x0 + 120 * s, yb)], "sable", w=w * 0.6, lisse=False)
    t.trait([(x0 + 30 * s, yb), (x0 + 30 * s, yb - 204 * s)], w=w * 0.45, lisse=False, tremble=0.05)
    t.trait([(x0 + 38 * s, yb - 105 * s), (x0 + 52 * s, yb - 105 * s)], w=w * 0.6, lisse=False, tremble=0.03)
    pl = (x0 + 30 * s, yb - 262 * s, x0 + 90 * s, yb - 216 * s)
    t.piece(rond(pl, 4 * s), "#FFFFFF", w=w * 0.6)
    with graine_fixe(t, 7):
        texte(t, (pl[0] + pl[2]) / 2, pl[3] - 10 * s, "12", 30 * s, 800, "middle")


# ====================================================================== plans

def plan_couloir(t, fmt, st, plan):
    m = PLANS[fmt.nom][plan]
    e, sol = m["e"], m["sol"]
    if m.get("porte"):
        porte_chambre(t, Camera(m["porte"], sol - 14, e * PXM / 100), 0, 2.4)
    if m.get("horloge") and not st.get("affiche"):
        horloge(t, *m["horloge"], st.get("heure", (20, 0)), 2.6)
    if m.get("comptoir"):
        meuble(t, "comptoir", m["comptoir"], sol - 20, e)
    tetes = {q: une_personne(t, p, p["x"], sol, e, p["sens"]) for q, p in st["personnes"].items()}
    if st.get("nuage"):
        x, y = tetes["sacha"]
        r = .17 * PXM * e
        nuage_chambre(t, x - r * 4.6, max(y - r * .6, fmt.scene[0] + r * 2.4), r * 2.5, r * 2.0, vers=(.9, 1), w=2.2, u=1)
    bulles_des_gens(t, [(q, txt, tetes[q], 0) for q, txt in st.get("bulles", [])], m["haut"], 0, m["zone"], m["tb"])


def plan_planning(t, fmt, st):
    """Gros plan : le planning de nuit sur sa planchette, et le stylo de Camille."""
    cx, cy, h, ts = (800, 332, 470, 27) if fmt.nom == "large" else (352, 630, 500, 30)
    Q = planchette(t, cx, cy, h, -2, 2.6, LIGNES_PLANNING, ts, surligne=st.get("surligne"), note=st.get("note"))
    n = st.get("note")
    L = h * 23 / 32
    if n is not None and n < 1:                                  # il barre « libre », puis il écrit la note
        y2 = -h / 2 + .08 * h + LIGNES_Y[2] * h
        f = max(0.0, (n - .25) / .75)
        fx0 = -.43 * L
        p = Q(fx0 + .40 * L + largeur("Noa : ", ts * .92, 500) + min(1, n * 4) * largeur("libre", ts * .92, 500), y2 - .3 * ts) if n < .25 else \
            Q(fx0 + .1 * L + largeur(NOTE[:int(round(len(NOTE) * f))], ts * .95, 600), y2 + .09 * h)
        stylo(t, *p, .34 * h)
    import appel_saed as base
    from gouache import claire
    for qui, txt in st.get("bulles", []):
        x0, x1, y = (48, 440, 150) if fmt.nom == "large" else (30, 560, fmt.scene[0] + 24)
        base.bulle_auto(t, x0, x1, y, (x0 + 60, y + (190 if fmt.nom == "large" else 150)), claire(qui), txt, 25 if fmt.nom == "large" else 24, 3.0)


# ====================================================================== habillage : barre, affiche, dernière image

ETAPES = [("Avant", "Version 1 : rassurer tout de suite"), ("Écouter", "Écouter sans couper"), ("Redire", "Redire avec ses mots"),
          ("Demander", "Demander si c'est juste"), ("Ajuster", "Laisser l'autre corriger, puis ajuster"),
          ("Faire redire", "Faire redire ce qui est convenu")]


def barre(t, fmt, etape):
    y0, y1 = fmt.barre
    with graine_fixe(t, 21):
        if fmt.nom == "large":
            ts = 19
            noms = [("", "Avant")] + [(str(i), n) for i, (n, _) in enumerate(ETAPES[1:], 1)]
            ws = [largeur(fr((a + "  " if a else "") + b), ts, 700) + 34 for a, b in noms]
            gap = 12
            x = (fmt.W - sum(ws) - gap * (len(ws) - 1) - 15 * min(etape, len(ws))) / 2
            yc = (y0 + y1) / 2 - 1
            for i, ((num, nom), wi) in enumerate(zip(noms, ws)):
                fait, cours = i < etape, i == etape
                if fait:
                    wi += 15
                rect = (x, yc - 17, x + wi, yc + 17)
                t.piece(rond(rect, 15), "ciel" if cours else ("gris" if fait else "#FFFFFF"), w=2.0 if cours else 1.4)
                tx = x + 17
                if fait:
                    coche(t, x + 19, yc + 1, 10, 2.2)
                    tx = x + 32
                if num:
                    texte(t, tx, yc + ts * 0.36, num, ts, 800)
                    tx += largeur(num + "  ", ts, 800)
                texte(t, tx, yc + ts * 0.36, nom, ts, 700 if cours else 500)
                x += wi + gap
        else:
            n = len(ETAPES)
            r = 25
            gap = 22
            wi = [2.6 * r] + [2 * r] * (n - 1)
            x = (fmt.W - sum(wi) - gap * (n - 1)) / 2
            yc = y0 + 38
            for i in range(n):
                fait, cours = i < etape, i == etape
                rect = (x, yc - r, x + wi[i], yc + r)
                t.piece(rond(rect, r - 1), "ciel" if cours else ("gris" if fait else "#FFFFFF"), w=2.2 if cours else 1.5)
                cx = x + wi[i] / 2
                if fait:
                    coche(t, cx, yc + 1, 16, 2.6)
                else:
                    texte(t, cx, yc + 9, "Avant" if i == 0 else str(i), 17 if i == 0 else 26, 800, "middle")
                x += wi[i] + gap
            if etape == 0:
                lab = "Version 1 : rassurer vite"
            elif etape < n:
                lab = f"Étape {etape} : " + ETAPES[etape][1][0].lower() + ETAPES[etape][1][1:]
            else:
                lab = "Les 5 étapes"
            texte(t, fmt.W / 2, y1 - 18, lab, 26, 700, "middle")
        t.trait([(0, y1 - 1), (fmt.W, y1 - 1)], w=1.2, lisse=False, tremble=0.3)


def affiche(t, fmt):
    """Bandeau de l'affiche, à la place de la barre d'étapes."""
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            texte(t, 48, 70, "Écouter et vérifier", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Écouter et vérifier", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Une nuit chargée dans le service. Cas fictif.", 22, 500)
        else:
            texte(t, 36, 82, "Écouter", 58, 800, titre=True)
            texte(t, 36, 146, "et vérifier", 58, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Écouter : plusieurs études, niveau B.",
               "Redire, puis demander : une étude, niveau C.",
               "Faire redire : étudié avec des patients, niveau C pour un accord."]


def carte_fin(t, fmt, st):
    """Dernière image : les 5 étapes, la conclusion, les niveaux de preuve en clair, cas fictif.
    Sacha redit le plan, Camille acquiesce. Les références complètes sont sur la page."""
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Écouter, puis vérifier", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i, (_, nom) in enumerate(ETAPES[1:], 1):
                yy = y + (i - 1) * 52
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, nom + ".", ts, 600)
            yb = 410
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 128), (40, yb + 128)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Vérifier dans les deux sens.", 27, 800)
            texte(t, 64, yb + 78, "Vous redites ce que vous avez compris.", 25, 500)
            texte(t, 64, yb + 110, "L'autre redit ce qui est convenu.", 25, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 584 + j * 32, l, 23, 600)
            texte(t, fmt.W - 60, 648, "Cas fictif", 23, 700, "end")
            vign = (910, 1120, .205, 396)
        else:
            texte(t, 36, 86, "Écouter,", 52, 800, titre=True)
            texte(t, 36, 146, "puis vérifier", 52, 800, titre=True)
            ts, y, x = 35, 226, 36
            for i, (_, nom) in enumerate(ETAPES[1:], 1):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(nom + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 18
            yb = y
            lignes = ["Vérifier dans les deux sens.", "Vous redites ce que vous avez compris.", "L'autre redit ce qui est convenu."]
            hb = 30 + len(lignes) * 43
            t.piece([(24, yb), (fmt.W - 24, yb), (fmt.W - 24, yb + hb), (24, yb + hb)], "sauge", w=2.2, lisse=False)
            for j, l in enumerate(lignes):
                texte(t, 48, yb + 48 + j * 43, l, 34 if j == 0 else 32, 800 if j == 0 else 500)
            y = yb + hb + 48
            for l0 in PREUVES_FIN:
                for l in coupe(l0, 32, fmt.W - 72, 600):
                    texte(t, 36, y, l, 32, 600)
                    y += 39
                y += 8
            texte(t, 36, 1250, "Cas fictif", 32, 700)
            vign = (420, 590, .15, 1246) if y < 1010 else None
        if vign:
            xc, xs, e, sol = vign
            for q, x, sens in (("camille", xc, 1), ("sacha", xs, -1)):
                une_personne(t, st["personnes"][q], x, sol, e, sens)


# ====================================================================== scénario

def oscille(tau, a, b, n=2):
    """Hochement de tête : n allers-retours entre a et b."""
    return 0.5 * (1 - math.cos(2 * math.pi * n * (tau - a) / (b - a))) if a <= tau <= b else 0.0


def dit(tau, a, b, ouverte, sinon):
    """La bouche de qui parle entre a et b : 2 images ouvertes, 1 fermée ; puis la bouche `sinon`."""
    return sinon if not a <= tau <= b else ouverte if int((tau - a) * FPS) % 3 != 2 else "ondulee" if ouverte == "o" else "neutre"


def gens(qui, x, sens, geste="posees", bouche="neutre", sourcils="calmes", **plus):
    """Une personne debout : sa place en pixels, son côté (1 : tournée vers la droite), son geste, sa mine."""
    marche = plus.pop("marche", None)
    return dict(qui=qui, x=round(x, 1), sens=sens, bouche=bouche, sourcils=sourcils, **{k_: v for k_, v in plus.items() if v},
                geste={"posees": "debout", "parle": "debout_parle", "propose": "debout_propose", "montre": "debout_montre", "serrees": "debout_serrees"}[geste],
                **({"marche": round(marche % 1, 3)} if marche is not None else {}))


def sacha_inquiet(x, **plus):
    return gens("sacha", x, -1, **{**dict(geste="serrees", bouche="ondulee", sourcils="inquiets", tension=True), **plus})


PAS_CM = 150.0        # ce que la marche avance en 2 pas


def sc_affiche(tau, fmt):
    m = PLANS[fmt]["couloir"]
    return dict(plan="couloir", affiche=True, etape=None, sous_titre="5 étapes pour vérifier|ce que vous avez compris.",
                personnes={"camille": gens("camille", m["pres"], 1, sourcils="hauts"), "sacha": sacha_inquiet(m["sacha"])})


def sc_avant(tau, fmt):
    m = PLANS[fmt]["couloir"]
    cm, x0, pers = m["e"] * PXM / 100, m["camille"], {}
    if tau < 6.2:
        pers["camille"] = gens("camille", x0, 1, "parle" if 3.8 <= tau < 6.0 else "posees", dit(tau, 4.0, 6.0, "parle", "neutre" if tau < 3.8 else "sourire"))
    else:
        loin = 115 * (tau - 6.2)
        if x0 - loin * cm > -120 * cm:
            pers["camille"] = gens("camille", x0 - loin * cm, -1, marche=loin / PAS_CM)
    se_tait = tau >= 6.8
    pers["sacha"] = sacha_inquiet(m["sacha"], bouche="serree" if se_tait else dit(tau, 0.6, 3.6, "o", "ondulee"), sourcils="inquiets",
                                  tension=not se_tait)
    bul = [("sacha", "Je ne sais pas comment tenir cette nuit.")] if 0.5 <= tau < 3.8 else []
    if 3.8 <= tau < 6.4:
        bul = [("camille", "Ne vous inquiétez pas, ça va aller.")]
    st = "À 20 h, Sacha parle à Camille,|qui encadre l'équipe." if tau < 3.6 else (
        "Camille rassure vite,|puis s'en va." if tau < 7.6 else "Sacha se tait :|son vrai souci reste caché.")
    return dict(plan="couloir", etape=0, personnes=pers, bulles=bul, nuage=tau >= 8.0, sous_titre=st)


def sc_carton(num, titre_, etape):
    return lambda tau, fmt: dict(plan="carton", carton=(num, titre_), etape=etape, sous_titre=None)


def sc_e1(tau, fmt):
    m, p = PLANS[fmt]["couloir"], PLANS[fmt]["proche"]
    bul = [("sacha", "Je ne sais pas comment tenir cette nuit.")] if 0.2 <= tau < 5.0 else []
    bouche = dit(tau, 0.2, 4.4, "o", "ondulee")
    st = "Camille s'arrête|et se tourne vers Sacha." if tau < 2.6 else "Camille écoute jusqu'au bout,|sans couper."
    if tau < 2.6:
        x0, x1, a, b = m["camille"], m["pres"], 0.9, 2.4
        x = mix(x0, x1, min(max((tau - a) / (b - a), 0), 1))
        marche = (x - x0) / (m["e"] * PXM / 100) / PAS_CM if a <= tau < b and x1 - x0 > 100 else None
        cam = gens("camille", x, -1 if tau < 0.6 else 1, sourcils="hauts", marche=marche)
        return dict(plan="couloir", etape=1, personnes={"camille": cam, "sacha": sacha_inquiet(m["sacha"], bouche=bouche)}, bulles=bul, sous_titre=st)
    cam = gens("camille", p["pres"], 1, sourcils="hauts", hoche=oscille(tau, 2.9, 4.3, 2))
    return dict(plan="proche", etape=1, personnes={"camille": cam, "sacha": sacha_inquiet(p["sacha"], bouche=bouche)}, bulles=bul, sous_titre=st)


def sc_e2(tau, fmt):
    p = PLANS[fmt]["proche"]
    cam = gens("camille", p["pres"], 1, "parle" if tau >= 0.3 else "posees", dit(tau, 0.3, 3.2, "o", "neutre").replace("ondulee", "neutre"), "hauts")
    sacha = sacha_inquiet(p["sacha"], bouche="neutre", tension=False, hoche=oscille(tau, 2.8, 3.6, 1) * 0.6)
    return dict(plan="proche", etape=2, personnes={"camille": cam, "sacha": sacha},
                bulles=[("camille", "Si je comprends bien, cette nuit vous paraît trop chargée.")] if tau >= 0.3 else [],
                sous_titre="Camille redit avec ses mots|ce que Sacha ressent.")


def sc_e3(tau, fmt):
    p = PLANS[fmt]["proche"]
    pense = tau > 1.9
    cam = gens("camille", p["pres"], 1, "propose" if tau >= 0.25 else "posees", dit(tau, 0.3, 2.4, "o", "neutre").replace("ondulee", "neutre"), "hauts")
    sacha = sacha_inquiet(p["sacha"], bouche="moue" if pense else "neutre", tension=False, sourcils="un_haut" if pense else "inquiets")
    return dict(plan="proche", etape=3, personnes={"camille": cam, "sacha": sacha},
                bulles=[("camille", "C'est bien ça ? C'est le nombre de patients ?")] if tau >= 0.3 else [], sous_titre="Camille demande|si c'est juste.")


def sc_e4(tau, fmt):
    st = "Sacha corrige : le souci,|c'est un patient précis." if tau < 4.4 else "Camille ajuste le planning :|Noa aidera Sacha à 1 h 30."
    if tau < 4.4:
        m = PLANS[fmt]["porte"]
        montre = 0.5 <= tau < 2.5
        sacha = sacha_inquiet(m["sacha"], geste="montre" if montre else "serrees", bouche=dit(tau, 0.2, 4.2, "o", "neutre"), tension=False)
        sacha["sens"] = 1 if montre else -1                       # il se tourne vers la porte pour la montrer
        cam = gens("camille", m["pres"], 1, sourcils="hauts", hoche=oscille(tau, 3.0, 4.1, 2))
        bul = [("sacha", "Pas vraiment. Le souci, c'est le patient de la chambre 12." if tau < 2.6 else "Il se lève seul la nuit. Il peut tomber.")] if tau >= 0.2 else []
        return dict(plan="porte", etape=4, personnes={"camille": cam, "sacha": sacha}, bulles=bul, sous_titre=st, heure=(20, 5))
    if tau < 8.4:
        return dict(plan="planning", etape=4, surligne=2 if tau >= 5.0 else None, note=round(k(tau, 5.6, 7.2), 2) if tau >= 5.5 else None,
                    bulles=[("camille", "Camille : Noa peut venir vous aider à 1 h 30.")] if tau >= 4.7 else [], sous_titre=st)
    p, calme = PLANS[fmt]["proche"], tau >= 8.8                   # Sacha est soulagé
    sacha = gens("sacha", p["sacha"], -1, "posees" if calme else "serrees", "sourire" if calme else "neutre", "calmes" if calme else "inquiets",
                 hoche=oscille(tau, 8.9, 9.7, 1) * 0.7)
    return dict(plan="proche", etape=4, personnes={"camille": gens("camille", p["pres"], 1, bouche="sourire" if tau > 9.0 else "neutre"), "sacha": sacha}, sous_titre=st)


def sc_e5(tau, fmt):
    p = PLANS[fmt]["proche"]
    st = ("Camille demande à Sacha|de redire le plan." if tau < 3.0 else "Sacha redit le plan|avec ses mots." if tau < 6.0 else
          "Camille corrige|l'erreur d'heure." if tau < 9.0 else "Sacha redit|le bon plan.")
    if 6.0 <= tau < 9.0:
        return dict(plan="planning", etape=5, surligne=3 if tau < 6.7 else 2, note=1.0,
                    bulles=[("camille", "Camille : Non, à 1 h 30, avant sa pause de 2 h.")] if tau >= 6.4 else [], sous_titre=st)
    if tau < 3.0:
        cam = gens("camille", p["pres"], 1, "propose" if tau > 0.2 else "posees", dit(tau, 0.2, 2.7, "parle", "neutre"), "hauts")
        sacha = gens("sacha", p["sacha"], -1)
        bul = [("camille", "Pour vérifier, vous pouvez me redire le plan ?")] if tau >= 0.2 else []
    elif tau < 6.0:
        cam = gens("camille", p["pres"], 1, sourcils="un_haut" if tau > 4.6 else "hauts")
        sacha = gens("sacha", p["sacha"], -1, "parle", dit(tau, 3.1, 5.4, "parle", "sourire"))
        bul = [("sacha", "Noa vient m'aider à 2 h, pour la chambre 12.")] if tau >= 3.1 else []
    else:
        cam = gens("camille", p["pres"], 1, bouche="sourire", hoche=oscille(tau, 10.5, 11.4, 2))
        sacha = gens("sacha", p["sacha"], -1, "parle" if tau < 10.6 else "posees", dit(tau, 9.1, 10.5, "parle", "grand_sourire"))
        bul = [("sacha", "D'accord : Noa vient m'aider à 1 h 30, avant sa pause.")]
    return dict(plan="proche", etape=5, personnes={"camille": cam, "sacha": sacha}, bulles=bul, sous_titre=st)


def sc_apres(tau, fmt):
    """Noa et Sacha arrivent devant la porte de la chambre 12."""
    m = PLANS[fmt]["porte"]
    cm = m["e"] * PXM / 100
    fin, course, duree, ecart = m["porte"] - 30 * cm, 150 if fmt == "portrait" else 250, 2.6, 92
    reste = course * (1 - min(tau / duree, 1))
    marche = (course - reste) / PAS_CM if tau < duree else None
    pers = {q: gens(q, fin - (reste + d) * cm, 1, bouche="sourire" if tau >= duree else "neutre", marche=None if marche is None else marche + dec)
            for q, d, dec in (("sacha", ecart, .5), ("noa", 0, 0))}
    return dict(plan="porte", etape=5, personnes=pers, heure=(1, 30), sous_titre="À 1 h 30, Noa et Sacha|passent voir ce patient.")


def sc_fin(tau, fmt):
    """Sacha redit le plan, Camille acquiesce de la tête."""
    return dict(plan="fin", etape=6, personnes={
        "camille": gens("camille", 0, 1, bouche="sourire", hoche=oscille(tau, 1.0, 2.6, 2) + oscille(tau, 3.6, 4.4, 1)),
        "sacha": gens("sacha", 0, -1, "parle", dit(tau, 0.4, 3.4, "parle", "sourire"))})


SCENES = [
    ("affiche", 2.0, sc_affiche),
    ("avant", 10.6, sc_avant),
    ("carton-1", 1.6, sc_carton("Version 2 · Étape 1", "Écouter sans couper", 1)),
    ("etape-1", 5.2, sc_e1),
    ("carton-2", 1.0, sc_carton("Étape 2", "Redire avec ses mots", 2)),
    ("etape-2", 3.8, sc_e2),
    ("carton-3", 1.0, sc_carton("Étape 3", "Demander si c'est juste", 3)),
    ("etape-3", 3.4, sc_e3),
    ("carton-4", 1.0, sc_carton("Étape 4", "Laisser l'autre corriger, puis ajuster", 4)),
    ("etape-4", 9.8, sc_e4),
    ("carton-5", 1.0, sc_carton("Étape 5", "Faire redire ce qui est convenu", 5)),
    ("etape-5", 11.6, sc_e5),
    ("apres", 3.4, sc_apres),
    ("fin", 5.5, sc_fin),
]


def debuts():
    t, out = 0.0, {}
    for nom, d, _ in SCENES:
        out[nom] = t
        t += d
    return out, t


def etat(i, fmt):
    """État de l'image i (12 par seconde) : tout ce qui la dessine, et rien d'autre."""
    tsec = i / FPS
    t0 = 0.0
    for nom, d, f in SCENES:
        if tsec < t0 + d - 1e-9:
            st = f(tsec - t0, fmt)
            st["scene"] = nom
            return st
        t0 += d
    st = SCENES[-1][2](0, fmt)
    st["scene"] = SCENES[-1][0]
    return st


def dessiner(fmt_nom, st, graine):
    fmt = FORMATS[fmt_nom]
    t = ToileG(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan in ("couloir", "porte", "proche"):
        plan_couloir(t, fmt, st, plan)
    elif plan == "planning":
        plan_planning(t, fmt, st)
    elif plan == "fin":
        carte_fin(t, fmt, st)
    if st.get("carton"):
        carton(t, fmt, *st["carton"])
    if plan != "fin":
        sous_titre(t, fmt, st.get("sous_titre"))
        if st.get("affiche"):
            affiche(t, fmt)
        else:
            barre(t, fmt, st["etape"])
    return t


if __name__ == "__main__":
    lancer(sys.modules[__name__])
