"""Objets au feutre, aux mesures de leur fiche (docs/illustrations/objets.md).

Échelle commune : 1 cm réel = 0,04 R, R étant le rayon de la tête des personnages
(carrure de 2 R pour 45 cm d'épaules ; assise à 1,75 R du sol pour 44 cm).
"""
from __future__ import annotations

import math

import numpy as np

from feutre import Toile, catmull, ellipse

CM = 0.04  # en unités de R


def V(*a):
    return np.array(a, float)


def chaise(t: Toile, x, y_sol, R, sens=1, couleur="sable", w=None):
    """Chaise de réunion de trois quarts, vue un peu d'en haut. x : milieu de l'assise ; sens +1 : face à droite.

    Fiche : assise 42 x 42 cm à 45 cm du sol, épaisseur 4 cm, dossier jusqu'à 88 cm, 4 pieds de 3 cm.
    Le dossier est du côté opposé au sens : la personne assise lui tourne le dos.
    """
    u = R * CM
    w = w or max(1.4, R * 0.08)
    wf = w * 0.8
    s = sens
    Ld = 42 * u * 0.82                    # profondeur avant-arrière, presque de profil
    Dv = V(-s * 0.32, -0.36) * 42 * u * 0.55  # largeur de l'assise, fuyante
    haut, ep, pied = 45 * u, 4 * u, 3 * u
    y_as = y_sol - haut
    NB, NF = V(x - s * Ld / 2, y_as), V(x + s * Ld / 2, y_as)
    FB, FF = NB + Dv, NF + Dv

    def barre(a, b, e, coul=couleur, ww=wf):
        d = (b - a) / max(np.linalg.norm(b - a), 1e-9)
        n = V(-d[1], d[0]) * e / 2
        t.piece([a + n, b + n, b - n, a - n], coul, w=ww, lisse=False)

    # pieds du fond (derrière)
    barre(FF + V(0, ep), FF + V(s * 0.8 * u, haut - ep * 0.2) + V(0, -0.0) - V(0, Dv[1] * 0) , pied)
    barre(FB + V(0, ep), FB + V(-s * 0.8 * u, haut), pied)
    # montants du dossier et panneau
    dos_h = (88 - 45) * u
    top_N, top_F = NB + V(-s * 4 * u, -dos_h), FB + V(-s * 4 * u, -dos_h)
    barre(FB, top_F, pied * 1.1)
    panneau = [top_N + V(0, -1 * u), top_F + V(0, -1 * u), top_F + V(s * 0.6 * u, 15 * u), top_N + V(s * 0.6 * u, 15 * u)]
    t.piece(panneau, couleur, w=w * 0.85, lisse=False)
    barre(NB, top_N + V(0, 2 * u), pied * 1.1)
    # assise : dessus et chant
    t.piece([NB, NF, FF, FB], couleur, w=w * 0.85, lisse=False)
    t.piece([NB, NF, NF + V(0, ep), NB + V(0, ep)], couleur, w=wf, lisse=False)
    t.piece([NF, FF, FF + V(0, ep), NF + V(0, ep)], couleur, w=wf, lisse=False)
    # pieds de devant (côté spectateur)
    barre(NB + V(s * 1.5 * u, ep), NB + V(-s * 0.4 * u, haut), pied)
    barre(NF + V(-s * 1.5 * u, ep), NF + V(s * 0.6 * u, haut), pied)
    return {"assise": y_as, "avant": NF}


def table(t: Toile, x0, x1, y_sol, R, couleur="sable", w=None, objets=True):
    """Table de réunion vue de face, légèrement plongeante. Plateau à 74 cm, épaisseur 3 cm."""
    u = R * CM
    w = w or max(1.2, R * 0.07)
    wf = w * 0.7
    y_top = y_sol - 74 * u
    prof = 70 * u * 0.22
    ep = 3 * u
    pied = 5 * u
    for xx in (x0 + 8 * u, x1 - 8 * u):
        t.piece([V(xx - pied / 2, y_top), V(xx + pied / 2, y_top), V(xx + pied / 2, y_sol), V(xx - pied / 2, y_sol)], couleur, w=wf, lisse=False)
    t.piece([V(x0 + 6 * u, y_top - prof), V(x1 - 6 * u, y_top - prof), V(x1, y_top), V(x0, y_top)], couleur, w=w * 0.85, lisse=False)
    t.piece([V(x0, y_top), V(x1, y_top), V(x1, y_top + ep), V(x0, y_top + ep)], couleur, w=wf, lisse=False)
    if objets:
        # feuille A4 posée à plat, vue en perspective (21 x 29,7 cm)
        fx = x0 + (x1 - x0) * 0.28
        fl, fp = 21 * u, 29.7 * u * 0.22
        t.piece([V(fx - fl / 2 + 2 * u, y_top - fp * 0.85), V(fx + fl / 2 + 2 * u, y_top - fp * 0.9),
                 V(fx + fl / 2, y_top - 2 * u), V(fx - fl / 2, y_top - 1.6 * u)], "#FFFFFF", w=wf * 0.8, lisse=False)
        for k in (0.3, 0.55):
            t.trait([V(fx - fl * 0.32, y_top - fp * (0.9 - k) - 1.8 * u), V(fx + fl * 0.3, y_top - fp * (0.92 - k) - 1.8 * u)], w=wf * 0.6, lisse=False, tremble=0.03)
        tasse(t, x0 + (x1 - x0) * 0.72, y_top - 1 * u, R, w=wf * 1.1)
    return y_top


def tasse(t: Toile, cx, y_bas, R, couleur="ciel", w=None):
    """Tasse à café : 8 cm de diamètre, 9 cm de haut, anse, bord en ellipse, café visible."""
    u = R * CM
    w = w or max(1.2, R * 0.05)
    r, h = 4 * u, 9 * u
    e = r * 0.32
    corps = [V(cx - r, y_bas - h), V(cx - r * 0.92, y_bas - e * 0.3), V(cx, y_bas + e * 0.2), V(cx + r * 0.92, y_bas - e * 0.3), V(cx + r, y_bas - h)]
    # l'anse est un anneau ouvert derrière la tasse : on voit le fond à travers
    dehors = list(ellipse(cx + r * 1.2, y_bas - h * 0.55, r * 0.46, h * 0.27, n=20, a0=math.pi))
    dedans = list(ellipse(cx + r * 1.2, y_bas - h * 0.55, r * 0.25, h * 0.15, n=20, a0=math.pi))
    t.piece(dehors + dehors[:1] + dedans[:1] + dedans[::-1], couleur, w=w * 0.8)
    t.piece(corps + list(ellipse(cx, y_bas - h, r, e, a0=math.pi, sweep=-math.pi, n=10))[::-1], couleur, w=w)
    t.piece(list(ellipse(cx, y_bas - h, r, e, n=16)), "#FFFFFF", w=w * 0.8)
    t.couches.append(("aplat", ellipse(cx, y_bas - h + e * 0.15, r * 0.78, e * 0.62, n=14), "#EFE3C4"))


def bulle(t: Toile, cx, cy, rx, ry, queue=(-1, 1), couleur=None, w=None):
    """Bulle de parole : ellipse imparfaite et pointe vers la bouche."""
    w = w or max(1.2, ry * 0.08)
    pts = list(ellipse(cx, cy, rx, ry, n=16))
    # pointe : remplace 2 points du bas du côté de la queue
    ang = math.atan2(queue[1], queue[0])
    k = int(((ang % (2 * math.pi)) / (2 * math.pi)) * 16) % 16
    base1, base2 = pts[k - 1], pts[(k + 1) % 16]
    tip = V(cx, cy) + V(math.cos(ang) * rx * 1.45, math.sin(ang) * ry * 1.75)
    pts = pts[:k] + [tip] + pts[k + 1:]
    t.piece(pts, couleur, w=w)


def nuage(t: Toile, cx, cy, rx, ry, vers=(-1, 1), couleur=None, w=None):
    """Nuage de pensée : bord en festons et 2 petites bulles vers la tête."""
    w = w or max(1.2, ry * 0.07)
    n = 11
    pts = []
    for i in range(n):
        a0 = 2 * math.pi * i / n
        a1 = 2 * math.pi * (i + 1) / n
        for k in range(7):
            a = a0 + (a1 - a0) * k / 6
            bump = math.sin(math.pi * k / 6) * 0.14
            pts.append(V(cx + rx * (1 + bump) * math.cos(a), cy + ry * (1 + bump * 1.2) * math.sin(a)))
    t.piece(pts, couleur, w=w, lisse=False)
    d = V(*vers) / np.linalg.norm(vers)
    p1 = V(cx, cy) + d * V(rx * 1.3, ry * 1.45)
    p2 = V(cx, cy) + d * V(rx * 1.62, ry * 2.0)
    t.piece(ellipse(*p1, ry * 0.2, ry * 0.17, n=12), couleur, w=w * 0.8)
    t.piece(ellipse(*p2, ry * 0.12, ry * 0.1, n=10), couleur, w=w * 0.7)


def presse_papiers(t: Toile, cx, cy, h, angle=-6, couleur="sable", w=None):
    """Planchette A4 (23 x 32 cm) avec pince à ressort, feuille, lignes et cases cochées."""
    w = w or max(1.2, h * 0.03)
    wf = w * 0.65
    a = math.radians(angle)
    L, H = h * 23 / 32, h

    def Q(x, y):
        c, s = math.cos(a), math.sin(a)
        return V(cx + c * x - s * y, cy + s * x + c * y)

    r = 0.05 * L
    t.piece([Q(-L / 2 + r, -H / 2), Q(L / 2 - r, -H / 2), Q(L / 2, -H / 2 + r), Q(L / 2, H / 2 - r),
             Q(L / 2 - r, H / 2), Q(-L / 2 + r, H / 2), Q(-L / 2, H / 2 - r), Q(-L / 2, -H / 2 + r)], couleur, w=w, lisse=False)
    m = 0.07 * L
    t.piece([Q(-L / 2 + m, -H / 2 + 0.1 * H), Q(L / 2 - m, -H / 2 + 0.1 * H), Q(L / 2 - m, H / 2 - m), Q(-L / 2 + m, H / 2 - m)], "#FFFFFF", w=wf, lisse=False)
    # lignes et cases
    for i in range(4):
        yy = -H / 2 + 0.3 * H + i * 0.15 * H
        bx = -L / 2 + 0.18 * L
        cs = 0.07 * H
        t.contour([Q(bx, yy - cs / 2), Q(bx + cs, yy - cs / 2), Q(bx + cs, yy + cs / 2), Q(bx, yy + cs / 2)], w=wf * 0.9, lisse=False)
        if i < 3:
            t.trait([Q(bx + cs * 0.15, yy), Q(bx + cs * 0.45, yy + cs * 0.35), Q(bx + cs * 1.1, yy - cs * 0.6)], w=wf, lisse=False, tremble=0.05)
        t.trait([Q(bx + cs * 1.7, yy), Q(L / 2 - 0.16 * L - (i % 2) * 0.12 * L, yy)], w=wf * 0.8, lisse=False, tremble=0.08)
    # pince : lame large, charnière, anneau
    t.piece([Q(-0.22 * L, -H / 2 - 0.035 * H), Q(0.22 * L, -H / 2 - 0.035 * H), Q(0.26 * L, -H / 2 + 0.06 * H),
             Q(0.17 * L, -H / 2 + 0.12 * H), Q(-0.17 * L, -H / 2 + 0.12 * H), Q(-0.26 * L, -H / 2 + 0.06 * H)], "#FFFFFF", w=wf * 1.1, lisse=False)
    t.trait([Q(-0.2 * L, -H / 2 + 0.02 * H), Q(0.2 * L, -H / 2 + 0.02 * H)], w=wf * 0.8, lisse=False, tremble=0.04)
    t.contour(list(ellipse(*Q(0, -H / 2 - 0.06 * H), 0.07 * L, 0.035 * H, rot=a, n=14)), w=wf)


def carnet_stylo(t: Toile, cx, cy, h, couleur="sable", w=None):
    """Carnet fermé (14 x 21 cm) avec élastique et signet, stylo posé en biais."""
    w = w or max(1.2, h * 0.035)
    wf = w * 0.65
    L, H = h * 14 / 21, h
    r = 0.06 * L
    x0, y0 = cx - L / 2, cy - H / 2
    t.piece([V(x0 + r, y0), V(x0 + L, y0), V(x0 + L, y0 + H), V(x0 + r, y0 + H), V(x0, y0 + H - r), V(x0, y0 + r)], couleur, w=w, lisse=False)
    # tranche des pages
    t.trait([V(x0 + L + 0.0, y0 + 0.04 * H), V(x0 + L + 0.035 * L, y0 + 0.05 * H), V(x0 + L + 0.035 * L, y0 + H - 0.02 * H)], w=wf, lisse=False, tremble=0.04)
    # élastique vertical
    t.trait([V(x0 + 0.78 * L, y0 - 0.01 * H), V(x0 + 0.78 * L, y0 + H + 0.01 * H)], w=wf * 1.3, lisse=False, tremble=0.05)
    # signet qui dépasse en bas
    t.piece([V(x0 + 0.36 * L, y0 + H - 0.01 * H), V(x0 + 0.44 * L, y0 + H - 0.01 * H), V(x0 + 0.44 * L, y0 + H + 0.1 * H),
             V(x0 + 0.4 * L, y0 + H + 0.08 * H), V(x0 + 0.36 * L, y0 + H + 0.1 * H)], "peche", w=wf, lisse=False)
    # stylo : corps, agrafe, pointe
    a = math.radians(-58)
    d = V(math.cos(a), math.sin(a))
    n = V(-d[1], d[0])
    base = V(x0 + L * 1.05, y0 + H * 0.98)
    Lp, e = H * 0.95, H * 0.045
    corps = [base + n * e, base + d * Lp * 0.86 + n * e, base + d * Lp * 0.92 + n * e * 0.8,
             base + d * Lp * 0.92 - n * e * 0.8, base + d * Lp * 0.86 - n * e, base - n * e]
    t.piece(corps, "ciel", w=wf * 1.1, lisse=False)
    pointe = [base + n * e, base - n * e, base - d * Lp * 0.1]
    t.piece(pointe, "#FFFFFF", w=wf, lisse=False)
    t.trait([base + d * Lp * 0.55 + n * e * 1.5, base + d * Lp * 0.86 + n * e * 1.5], w=wf * 1.1, lisse=False, tremble=0.04)


def telephone(t: Toile, cx, cy, h, couleur="gris", w=None, messages=True):
    """Téléphone (7 x 15 cm) : coque, écran, caméra, bouton latéral, deux messages."""
    w = w or max(1.2, h * 0.03)
    wf = w * 0.65
    L, H = h * 7 / 15, h
    r = 0.16 * L
    x0, y0 = cx - L / 2, cy - H / 2
    coque = list(catmull([V(x0 + r, y0), V(x0 + L - r, y0), V(x0 + L, y0 + r), V(x0 + L, y0 + H - r),
                          V(x0 + L - r, y0 + H), V(x0 + r, y0 + H), V(x0, y0 + H - r), V(x0, y0 + r)], closed=True, per_seg=4))
    t.piece(coque, couleur, w=w, lisse=False)
    m = 0.07 * L
    t.piece([V(x0 + m, y0 + m * 1.4), V(x0 + L - m, y0 + m * 1.4), V(x0 + L - m, y0 + H - m * 1.4), V(x0 + m, y0 + H - m * 1.4)], "#FFFFFF", w=wf, lisse=False, masque=True)
    t.couches.append(("encre", ellipse(cx, y0 + m * 2.4, 0.035 * L, 0.035 * L, n=10), "#141818"))
    t.trait([V(x0 + L + 0.02 * L, y0 + 0.2 * H), V(x0 + L + 0.02 * L, y0 + 0.3 * H)], w=wf * 1.4, lisse=False, tremble=0.03)
    if messages:
        bulle(t, x0 + L * 0.42, y0 + H * 0.34, L * 0.28, H * 0.06, queue=(-1, 0.6), couleur="ciel", w=wf * 0.9)
        bulle(t, x0 + L * 0.58, y0 + H * 0.55, L * 0.28, H * 0.06, queue=(1, 0.6), couleur="peche", w=wf * 0.9)


def poignee_de_main(t: Toile, cx, cy, R, gauche="ciel", droite="lavande", w=None, bras=True):
    """Deux avant-bras qui se rejoignent, mains serrées : l'accord.
    La main de droite est devant ; le pouce de la main de gauche passe par-dessus,
    ses doigts dépassent dessous, enroulés."""
    w = w or max(1.4, R * 0.075)
    wf = w * 0.62
    P = lambda x, y: V(cx + x * R, cy + y * R)
    if bras:
        t.membre([P(-2.4, 1.05), P(-1.5, 0.55), P(-0.7, 0.08)], R * 0.52, R * 0.4, gauche, w=w, ouvert=False)
        t.membre([P(2.4, 1.05), P(1.5, 0.55), P(0.7, 0.08)], R * 0.52, R * 0.4, droite, w=w, ouvert=False)
    # main gauche, derrière, doigts enroulés qui dépassent sous l'autre main
    t.piece([P(-0.85, -0.24), P(-0.3, -0.36), P(0.3, -0.32), P(0.5, -0.1), P(0.46, 0.38), P(0.28, 0.56),
             P(0.02, 0.52), P(-0.2, 0.34), P(-0.85, 0.32)], gauche, w=w * 0.9)
    # main droite, devant
    t.piece([P(0.85, -0.3), P(0.2, -0.38), P(-0.5, -0.34), P(-0.74, -0.14), P(-0.72, 0.16), P(-0.56, 0.32),
             P(-0.1, 0.33), P(0.85, 0.3)], droite, w=w * 0.9)
    # doigts de la main droite, repliés sur le dos de l'autre main
    for k in (-0.08, 0.1):
        t.trait([P(-0.66, k), P(-0.48, k + 0.02), P(-0.36, k + 0.05)], w=wf, tremble=0.03)
    # pouce de la main gauche, posé par-dessus
    t.piece([P(-0.66, -0.3), P(-0.3, -0.5), P(0.08, -0.5), P(0.2, -0.38), P(0.06, -0.26), P(-0.3, -0.2)], gauche, w=w * 0.85)
    t.trait([P(0.04, 0.46), P(0.18, 0.4)], w=wf, tremble=0.03)


def graphique_barres(t: Toile, x, y, larg, haut, valeurs, etiquettes, couleurs, unite="", w=2.0, maxi=None, taille_texte=13):
    """Barres au feutre : ligne de base tremblée, barres en aplat décalé, valeur au-dessus, étiquette dessous."""
    n = len(valeurs)
    maxi = maxi or max(valeurs) * 1.15
    pas = larg / n
    lb = pas * 0.56
    t.trait([V(x - 8, y + haut), V(x + larg + 8, y + haut)], w=w, tremble=0.5)
    for i, (v, e, c) in enumerate(zip(valeurs, etiquettes, couleurs)):
        cx = x + pas * (i + 0.5)
        hb = haut * v / maxi
        t.piece([V(cx - lb / 2, y + haut), V(cx - lb / 2, y + haut - hb), V(cx + lb / 2, y + haut - hb), V(cx + lb / 2, y + haut)],
                c, w=w * 0.85, lisse=False)
        t.texte(cx, y + haut - hb - 8, f"{v:g}{unite}", taille=taille_texte + 1, poids=700, ancre="middle")
        for k, ligne in enumerate(e.split("\n")):
            t.texte(cx, y + haut + 20 + k * (taille_texte + 3), ligne, taille=taille_texte, poids=500, ancre="middle")
