"""Un échange en cases de bande dessinée : une case par réplique.

Dans chaque case, les deux personnes sont assises face à face à une table ronde, en corps entiers,
et la bulle de celle qui parle est posée juste au-dessus de sa tête, la pointe vers elle.
Celle qui parle a la bouche ouverte et la main levée ; l'autre écoute, mains posées.

Outil commun aux illustrations des fiches où deux manières de dire la même chose se comparent.
"""
from __future__ import annotations

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "videos"))

from PIL import ImageFont  # noqa: E402

from a_table import pose_table, scene_table  # noqa: E402
from socle import boite, bulle, lignes, texte  # noqa: E402

_POLICE = ImageFont.truetype(os.path.expanduser("~/.fonts/AtkinsonNext-latin.ttf"), 100)
try:
    _POLICE.set_variation_by_axes([700])
except Exception:  # police sans axe de graisse : la mesure reste un peu courte, la marge la couvre
    pass

NBSP = "\u00a0"


def largeur(s, taille):
    """Largeur d'une ligne en pixels, mesurée sur la police du site, en gras, avec une marge de 4 %."""
    return _POLICE.getlength(s) * taille / 100 * 1.04


def couper(mots, taille, place):
    """Recoupe une réplique pour qu'elle tienne dans la largeur donnée, sans laisser un guillemet ou un « ? » seul en début de ligne."""
    s = " ".join(mots)
    for a, b in ((" ?", NBSP + "?"), (" !", NBSP + "!"), (" :", NBSP + ":"), (" »", NBSP + "»"), ("« ", "«" + NBSP)):
        s = s.replace(a, b)
    def glouton(p):
        out, ligne = [], ""
        for mot in s.split(" "):
            essai = (ligne + " " + mot).strip()
            if ligne and largeur(essai, taille) > p:
                out.append(ligne)
                ligne = mot
            else:
                ligne = essai
        return out + [ligne]

    # lignes équilibrées : la largeur la plus étroite qui garde le même nombre de lignes, sans mot seul en bas
    n = len(glouton(place))
    bas, haut = place * 0.4, place
    for _ in range(14):
        milieu = (bas + haut) / 2
        if len(glouton(milieu)) > n:
            bas = milieu
        else:
            haut = milieu
    return glouton(haut)


def _nom(taille):
    """Taille du nom de celle ou celui qui parle : 17 px sur ordinateur, 20 px au moins sur téléphone."""
    return taille - 2 if taille >= 22 else taille * 0.85


def rayon(larg):
    """Rayon de tête qui remplit la case : deux personnes et la table tiennent dans environ 9,5 rayons."""
    return min(32, larg / 9.5)


def _visage(v, parle, muet=False):
    """Le visage d'une personne dans une case : celui de la scène, bouche qui parle ou qui écoute."""
    v = dict(v)
    tendu = v.get("sourcils") == "fronces"
    if parle and not muet:
        if v.get("bouche") not in ("ouverte", "parle"):
            v["bouche"] = "ouverte" if tendu else "parle"
    elif v.get("bouche") in ("ouverte", "parle"):
        v["bouche"] = "serree" if tendu else "neutre"
    return v


def _pose(v, parle, muet=False):
    tendu = v.get("sourcils") == "fronces"
    if parle and not muet:
        geste = "insiste" if tendu else "parle"
    else:
        geste = "serrees" if v.get("tension") else "posees"
    visage = {k: val for k, val in v.items() if k in ("sourcils", "bouche", "tension", "yeux", "joues", "sueur")}
    return pose_table(geste, regard=abs(v.get("regard", 0.8)), **visage)


def mise_en_page(x0, x1, repliques, taille, colonnes, R=None, issue=None, rang_min=0):
    """Calcule les cases : largeur, lignes de chaque bulle, hauteur de chaque rangée."""
    pad, gap = 20, 16
    larg = (x1 - x0 - 2 * pad - (colonnes - 1) * gap) / colonnes
    R = R or rayon(larg)
    place = larg - 2 * 14 - 2 * 16
    textes = [couper(mots, taille, place) for _, mots, _ in repliques]
    n = len(repliques)
    rangs = math.ceil(n / colonnes)
    haut_fig = 6.1 * R + 22
    hauts = []
    for r in range(rangs):
        hb = max(28 + taille * 0.85 + 10 + taille * 1.22 * len(textes[k]) for k in range(r * colonnes, min(n, (r + 1) * colonnes)))
        hauts.append(max(rang_min, 10 + hb + 34 + 0.5 * R + haut_fig))
    return dict(pad=pad, gap=gap, larg=larg, textes=textes, hauts=hauts, rangs=rangs, R=R)


def hauteur(x0, x1, repliques, taille, colonnes, issue, R=None, rang_min=0):
    """Hauteur totale de l'encadré : titre, cases, conclusion."""
    m = mise_en_page(x0, x1, repliques, taille, colonnes, R, rang_min=rang_min)
    n = len(repliques)
    issue_dessous = n % colonnes == 0
    return 64 + sum(m["hauts"]) + m["gap"] * (m["rangs"] - 1) + (24 + len(issue) * taille * 1.22 if issue_dessous else 0) + 24


def scene(t, x0, y0, x1, titre, couleur, repliques, issue, taille, duo, colonnes, R=None, y1=None, rang_min=0):
    """Dessine l'encadré et renvoie son bas.
    repliques : [(qui, lignes, couleur de bulle)] ; la première personne qui parle est assise à gauche.
    duo : ((couleur, visage), (couleur, visage)) des personnes de gauche et de droite, dans l'état de la scène.
    issue : lignes de conclusion, dans la case libre de la dernière rangée, ou sous les cases."""
    m = mise_en_page(x0, x1, repliques, taille, colonnes, R, rang_min=rang_min)
    R = m["R"]
    n = len(repliques)
    issue_dessous = n % colonnes == 0
    y1 = y1 or y0 + hauteur(x0, x1, repliques, taille, colonnes, issue, R)
    boite(t, x0, y0, x1, y1, couleur, w=2.4)
    texte(t, x0 + 20, y0 + 38, titre, taille * 1.05, 800)
    gauche = repliques[0][0]
    (cg, vg), (cd, vd) = duo
    y = y0 + 56
    for r in range(m["rangs"]):
        h = m["hauts"][r]
        for c in range(colonnes):
            k = r * colonnes + c
            cx0 = x0 + m["pad"] + c * (m["larg"] + m["gap"])
            cx1 = cx0 + m["larg"]
            if k >= n:
                # case libre : la conclusion s'y écrit, centrée en hauteur
                li = couper(issue, taille, m["larg"] - 16)
                hi = len(li) * taille * 1.22
                lignes(t, cx0 + 8, y + h / 2 - hi / 2 + taille * 0.9, li, taille, 700)
                continue
            qui, _, coul = repliques[k]
            l_parle = qui == gauche
            muet = repliques[k][1] == ["…"]
            boite(t, cx0, y, cx1, y + h, None, w=2.0)
            sol = y + h - 12
            t.trait([(cx0 + 12, sol), (cx1 - 12, sol)], w=1.5, lisse=False, tremble=0.3)
            tetes = scene_table(t, (cx0 + cx1) / 2, sol, R,
                                dict(couleur=cg, pose=_pose(_visage(vg, l_parle, muet), l_parle, muet)),
                                dict(couleur=cd, pose=_pose(_visage(vd, not l_parle, muet), not l_parle, muet), carrure=1.06),
                                w=1.9)
            cote = "gauche" if l_parle else "droite"
            hx, hy = tetes[cote]
            lg = m["textes"][k]
            hb = 28 + taille * 0.85 + 10 + taille * 1.22 * len(lg)
            v_parle = vg if l_parle else vd
            bb = hy - 30 - (0.5 * R if v_parle.get("tension") else 0)   # la pointe s'arrête au-dessus de la tête et de ses traits de tension
            ba = bb - hb
            # bulle à la largeur de son texte, centrée sur la tête de celle ou celui qui parle, sans sortir de la case
            nat = max([largeur(x, taille) for x in lg] + [largeur(qui, _nom(taille))]) + 34
            lb = min(max(nat, 130), cx1 - cx0 - 28)
            xa = min(max(hx - lb / 2, cx0 + 14), cx1 - 14 - lb)
            xb = xa + lb
            bulle(t, xa, ba, xb, bb, coul, cote, r=16, w=2.1, px=hx)
            texte(t, xa + 16, ba + 26, qui, _nom(taille), 800)
            lignes(t, xa + 16, ba + 26 + taille * 1.15, lg, taille, 600)
        y += h + m["gap"]
    if issue_dessous:
        lignes(t, x0 + 20, y1 - 24 - (len(issue) - 1) * taille * 1.22 - 4, issue, taille, 700)
    return y1
