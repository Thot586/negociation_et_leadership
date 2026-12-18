"""Deux personnes assises face à face à une table, corps entiers, mains sur la table.

Remplace les bustes derrière un bureau des premières vidéos. Outil commun aux vidéos
des fiches où l'échange se passe à une table (rendez-vous, entretien, consultation, réunion).

Fiche de la scène (skill details-vrais) :
- table ronde de réunion, plateau de 110 cm de diamètre à 74 cm du sol, épaisseur 3 cm,
  pied central de 8 cm, piétement en croix de 4 branches de 32 cm, patins au sol ;
- chaises de réunion, assise à 45 cm, de part et d'autre de la table ;
- chaque personne assise à une vingtaine de centimètres du bord, avant-bras posés sur le plateau,
  genoux sous le plateau, loin du pied central.

Positions en unités de R, relatives au cou, comme dans personnage.py. Une pose est écrite
tournée vers la droite (personne à gauche de la table) ; miroir() donne celle de droite.
"""
from __future__ import annotations

import numpy as np

from objets import CM, chaise
from personnage import Bras, Jambe, Personnage, Pose, assis, miroir

# hauteur du plateau sous le cou : sol à 4,2 R, plateau à 74 cm
Y_PLATEAU = 4.2 - 74 * CM
BORD = 0.78          # bout de la table, devant le cou


def V(*a):
    return np.array(a, float)


POSEE_ARRIERE = ((0.98, 0.84), (1.85, 0.8), "posee", 6, 1)
GESTES = {
    # bras avant (côté spectateur), bras arrière : coude, poignet, forme, angle de la main, côté du pouce
    "posees": (((0.66, 0.98), (1.55, 0.92), "posee", 8, 1), POSEE_ARRIERE),
    "propose": (((0.62, 0.98), (1.5, 0.7), "ouverte", -30, -1), POSEE_ARRIERE),
    "montre": (((0.66, 0.98), (1.6, 0.9), "montre", 6, 1), POSEE_ARRIERE),
    "insiste": (((0.58, 1.0), (1.42, 0.6), "montre", -16, 1), POSEE_ARRIERE),
    "serrees": (((0.62, 1.0), (1.4, 0.92), "poing", 6, 1), ((0.95, 0.86), (1.72, 0.82), "poing", 4, 1)),
    "parle": (((0.58, 1.0), (1.3, 0.58), "levee", -60, -1), POSEE_ARRIERE),
}


def pose_table(geste="posees", regard=0.8, bras_dy=0.0, jambes_courtes=False, **visage) -> Pose:
    """Assis à une table, tourné vers la droite, avant-bras sur le plateau.
    bras_dy : décalage vertical des bras (un enfant à une table d'adulte a les coudes plus hauts) ;
    jambes_courtes : les pieds d'un enfant ne touchent pas le sol."""
    (ca, pa, fa, aa, sa), (cb, pb, fb, ab, sb) = GESTES[geste]
    ca, pa = (ca[0], ca[1] + bras_dy), (pa[0], pa[1] + bras_dy)
    cb, pb = (cb[0], cb[1] + bras_dy), (pb[0], pb[1] + bras_dy)
    return Pose(regard=regard, inclinaison=4,
                epaule_g=(-0.96, 0.44), epaule_d=(1.04, 0.42),
                hanche_g=(-0.45, 2.15), hanche_d=(0.45, 2.15),
                bras_g=Bras(ca, pa, fa, angle_main=aa, pouce=sa),
                bras_d=Bras(cb, pb, fb, angle_main=ab, pouce=sb),
                jambe_g=Jambe((1.5, 2.3), (1.42, 3.4 if jambes_courtes else 3.9), 1),
                jambe_d=Jambe((1.82, 2.2), (1.86, 3.34 if jambes_courtes else 3.86), 1),
                devant=("g",), jambe_devant="g", taille_main=0.95, **visage)


def _table(t, cx, y_sol, R, diametre=110, couleur="sable", w=None):
    """Table ronde vue de face, un peu d'en haut ; renvoie le haut du plateau (bord avant) et sa demi-profondeur vue."""
    u = R * CM
    w = w or max(1.2, R * 0.07)
    wf = w * 0.7
    y_top = y_sol - 74 * u
    a = diametre / 2 * u
    b = a * 0.15
    ep = 3 * u
    yc = y_top - b
    # piétement en croix : branche gauche, droite, et celle qui vient vers le spectateur, raccourcie
    br, hb = 32 * u, 4 * u
    t.piece([V(cx - br, y_sol - hb - 2 * u), V(cx + br, y_sol - hb - 2 * u), V(cx + br, y_sol - 2 * u), V(cx - br, y_sol - 2 * u)],
            couleur, w=wf, lisse=False)
    for xx in (cx - br, cx + br):
        t.piece([V(xx - 3 * u, y_sol - 2.5 * u), V(xx + 3 * u, y_sol - 2.5 * u), V(xx + 3 * u, y_sol), V(xx - 3 * u, y_sol)],
                "gris", w=wf * 0.8, lisse=False)
    col = 4 * u
    t.piece([V(cx - col, yc + b + ep), V(cx + col, yc + b + ep), V(cx + col * 1.15, y_sol - hb - 1 * u), V(cx - col * 1.15, y_sol - hb - 1 * u)],
            couleur, w=wf, lisse=False)
    t.piece([V(cx - 5 * u, y_sol - hb - 2 * u), V(cx + 5 * u, y_sol - hb - 2 * u), V(cx + 4 * u, y_sol + 1 * u), V(cx - 4 * u, y_sol + 1 * u)],
            couleur, w=wf, lisse=False)
    # plateau : chant (moitié avant de l'ellipse, épaisse), puis dessus
    ang = np.linspace(0, np.pi, 40)
    bas = np.column_stack([cx + a * np.cos(ang), yc + b * np.sin(ang)])
    t.piece(list(bas) + list((bas + V(0, ep))[::-1]), couleur, w=wf, lisse=False)
    tour = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    t.piece(list(np.column_stack([cx + a * np.cos(tour), yc + b * np.sin(tour)])), couleur, w=w * 0.85, lisse=False)
    return y_top, b


def scene_table(t, cx, sol, R, gauche, droite, diametre=110, sur_table=None, w=None):
    """gauche, droite : dict(couleur, pose, carrure=1, taille=1, present=True) ; absent : la chaise reste vide.
    sur_table(t, x0, x1, yc, b) : dessine ce qui est posé sur le plateau (milieu yc, demi-profondeur b), sous les mains.
    Renvoie les points des têtes, pour placer les bulles."""
    u = R * CM
    hw = diametre / 2 * u
    x0, x1 = cx - hw, cx + hw

    def place(d):
        """Rayon de tête et hauteur du cou d'une personne ; echelle < 1 : un enfant, sur la même chaise d'adulte."""
        e = d.get("echelle", 1.0)
        Rp = R * e
        return Rp, (sol - 4.2 * R if e == 1.0 else sol - 45 * u - 2.4 * Rp)

    Rg, yNg = place(gauche)
    Rd, yNd = place(droite)
    xg, xd = x0 - BORD * Rg, x1 + BORD * Rd
    chaise(t, x0 - BORD * R - 0.1 * R, sol, R, 1)       # la chaise reste, même vide
    chaise(t, x1 + BORD * R + 0.1 * R, sol, R, -1)
    y_top, b = _table(t, cx, sol, R, diametre, w=w)
    if sur_table:
        sur_table(t, x0, x1, y_top - b, b)
    if gauche.get("present", True):
        Personnage(t, xg, yNg, Rg, gauche["couleur"], gauche["pose"], tour=0.55,
                   carrure=gauche.get("carrure", 1.0), taille=gauche.get("taille", 1.0)).dessiner()
    if droite.get("present", True):
        Personnage(t, xd, yNd, Rd, droite["couleur"], miroir(droite["pose"]), tour=-0.55,
                   carrure=droite.get("carrure", 1.0), taille=droite.get("taille", 1.0)).dessiner()
    return {"gauche": (xg, yNg - 2.0 * Rg), "droite": (xd, yNd - 2.0 * Rd), "x0": x0, "x1": x1, "y_top": y_top}


def feuille(t, x, yc, b, R, w, lignes=3):
    """Une feuille A4 (21 x 29,7 cm) posée à plat sur le plateau, centrée en x, avec quelques lignes écrites."""
    u = R * CM
    fl, fp = 21 * u, 29.7 * u * 0.15
    pts = [(x - fl / 2 + 1.5 * u, yc - fp * 0.55), (x + fl / 2 + 1.5 * u, yc - fp * 0.6), (x + fl / 2, yc + fp * 0.5), (x - fl / 2, yc + fp * 0.55)]
    t.piece(pts, "#FFFFFF", w=w * 0.6, lisse=False)
    for k in (-0.25, 0.05, 0.35)[:lignes]:
        t.trait([(x - fl * 0.32, yc + fp * k), (x + fl * 0.3, yc + fp * (k - 0.03))], w=w * 0.35, lisse=False, tremble=0.03)


def plan_table(t, fmt, gauche, droite, bulles, horloge_=None, sur_table=None, affiche=False, haut_bulles=None, fond=None):
    """Plan commun des vidéos : deux personnes à la table, bulles au-dessus de la tête de qui parle.
    gauche, droite : dict(couleur, sourcils, bouche, tension, geste, carrure, present).
    bulles : liste de (cote, texte), dans l'ordre d'affichage.
    horloge_ : fonction (t, x, y, r) qui dessine l'horloge, ou None.
    sur_table(t, cx, yc, b, R, w) : objets posés sur le plateau."""
    import appel_saed as base
    from ecouter_verifier import coupe, largeur
    y0, _ = fmt.scene
    W = fmt.W
    w = 3.0
    if fmt.nom == "large":
        R, sol, cx = 66, 597, W / 2
        if horloge_:
            horloge_(t, 1150, y0 + 100, 34)
        tb, haut0, pas_l, zone = 22, y0 + 58, 64, (30, W - 30)
    else:
        R, sol, cx = 74, 922, W / 2
        if horloge_ and not affiche:
            horloge_(t, W - 70, y0 + 64, 36)
        tb, haut0, pas_l, zone = 23, y0 + 150, 84, (24, W - 24)
    if haut_bulles is not None:
        haut0 = haut_bulles
    t.trait([(0, sol), (W, sol)], w=2.4, tremble=0.5)
    if fond:   # dessiné avant tout le reste : encadré de gros plan, objet au mur ; reçoit le milieu du plateau
        y_top = sol - 74 * CM * R
        fond(t, cx, y_top - 55 * CM * R * 0.15, R)

    def perso(d):
        return dict(couleur=d["couleur"], carrure=d.get("carrure", 1.0), present=d.get("present", True),
                    pose=pose_table(d.get("geste", "posees"), sourcils=d.get("sourcils", "calmes"),
                                    bouche=d.get("bouche", "neutre"), tension=d.get("tension", False)))

    tetes = scene_table(t, cx, sol, R, perso(gauche), perso(droite),
                        sur_table=(lambda t_, x0, x1, yc, b: sur_table(t_, cx, yc, b, R, w)) if sur_table else None)
    for rang, (cote, txt) in enumerate(bulles):
        x, yt = tetes[cote]
        coul = (gauche if cote == "gauche" else droite)["couleur"]
        zw = zone[1] - zone[0]
        lb = min(zw, largeur(txt, tb, 600) + 56)
        if lb >= zw:   # texte sur plusieurs lignes : lignes équilibrées, sans mot seul sur la dernière
            n = len(coupe(txt, tb, zw - 36, 600))
            while lb > 200 and len(coupe(txt, tb, lb - 8 - 36, 600)) == n:
                lb -= 8
        x0b = min(max(zone[0], x - lb / 2), zone[1] - lb)
        base.bulle_auto(t, x0b, x0b + lb, haut0 + rang * pas_l, (x, yt), coul, txt, tb, w)
    return tetes


def pose_debout(**kw) -> Pose:
    """Debout, détendu, de trois quarts vers la droite (même pose que la planche de référence)."""
    base = dict(regard=0.4,
                hanche_g=(-0.66, 2.16), hanche_d=(0.66, 2.24),
                bras_g=Bras((-1.38, 1.45), (-1.12, 2.35), "ouverte", angle_main=100, pouce=-1),
                bras_d=Bras((1.3, 1.5), (1.22, 2.42), "ouverte", angle_main=84, pouce=1),
                jambe_g=Jambe((-0.34, 3.45), (-0.5, 4.75), 1),
                jambe_d=Jambe((0.52, 3.42), (0.5, 4.72), 1),
                devant=("g",), jambe_devant="g", taille_main=1.0)
    base.update(kw)
    return Pose(**base)


SOL_DEBOUT = 5.05     # sol sous le cou, debout, chaussure comprise


def bureau_droit(t, x0, x1, y_sol, R, couleur="sable", w=None):
    """Bureau de travail vu de face, un peu d'en haut : plateau 74 cm, pieds en T rentrés de 20 cm,
    pour qu'une personne assise au bout glisse les genoux dessous sans toucher le pied.
    Renvoie le bord avant du plateau et sa profondeur vue."""
    u = R * CM
    w = w or max(1.2, R * 0.07)
    wf = w * 0.7
    y_top = y_sol - 74 * u
    prof = 70 * u * 0.22
    ep = 3 * u
    for xx in (x0 + 20 * u, x1 - 20 * u):
        t.piece([V(xx - 3 * u, y_top + ep), V(xx + 3 * u, y_top + ep), V(xx + 3 * u, y_sol - 3 * u), V(xx - 3 * u, y_sol - 3 * u)],
                couleur, w=wf, lisse=False)
        t.piece([V(xx - 7 * u, y_sol - 4 * u), V(xx + 7 * u, y_sol - 4 * u), V(xx + 8 * u, y_sol), V(xx - 8 * u, y_sol)],
                couleur, w=wf, lisse=False)
    t.piece([V(x0 + 6 * u, y_top - prof), V(x1 - 6 * u, y_top - prof), V(x1, y_top), V(x0, y_top)], couleur, w=w * 0.85, lisse=False)
    t.piece([V(x0, y_top), V(x1, y_top), V(x1, y_top + ep), V(x0, y_top + ep)], couleur, w=wf, lisse=False)
    return y_top, prof


def clavier(t, x0, x1, y, R, w):
    """Clavier posé à plat (44 x 14 cm), vu presque de face, avec ses rangées de touches."""
    u = R * CM
    h = 14 * u * 0.22 + 2 * u
    t.piece([V(x0 + 1.5 * u, y - h), V(x1 - 1.5 * u, y - h), V(x1, y), V(x0, y)], "gris", w=w * 0.55, lisse=False)
    for k in (0.35, 0.65):
        t.trait([V(x0 + 3 * u, y - h * k), V(x1 - 3 * u, y - h * k)], w=w * 0.3, lisse=False, tremble=0.02)


def pose_assis(geste="posees", **visage):
    """Assis sur une chaise, sans table, tourné vers la droite : mains sur les genoux, ou une main levée qui parle."""
    p = assis(**visage)
    p.jambe_devant = "g"
    p.taille_main = 1.0
    for b in (p.bras_g, p.bras_d):   # mains posées sur les genoux, paume vers le bas
        b.pouce = 1
    if geste == "parle":
        p.bras_g = Bras((0.25, 1.62), (1.05, 0.95), "levee", angle_main=-62, pouce=-1)
    return p


def pose_cadre(geste="posees", **visage):
    """La cadre debout près du tableau, tournée vers l'équipe (vers la gauche une fois en miroir).
    montre : le bras proche tendu vers le tableau, derrière elle ; propose : la main ouverte vers l'équipe."""
    bras = {}
    if geste == "montre":
        bras["bras_g"] = Bras((-1.6, 0.95), (-2.25, 0.66), "montre", angle_main=192, pouce=1)
    elif geste == "montre_haut":   # le tableau est au-dessus : le bras se lève vers lui
        bras["bras_g"] = Bras((-1.4, 0.5), (-1.3, -0.5), "montre", angle_main=-78, pouce=1)
    elif geste == "propose":
        bras["bras_d"] = Bras((1.45, 1.35), (2.1, 0.95), "ouverte", angle_main=-30, pouce=-1)
        bras["devant"] = ("d", "g")
    return pose_debout(**visage, **bras)


def scene_equipe(t, fmt, v, bulles, couleurs, noms, tableau):
    """Deux personnes assises face au tableau blanc, la troisième debout à côté du tableau.
    noms : (assis à gauche, assis au milieu, debout). v[nom] : sourcils, bouche, tension, geste.
    tableau(t) dessine le tableau ; bulles : {nom: texte}, celle de qui est debout sur la première ligne."""
    import appel_saed as base
    from ecouter_verifier import coupe, largeur
    y0, _ = fmt.scene
    W = fmt.W
    w = 3.0
    a1, a2, deb = noms
    if fmt.nom == "large":
        R, sol = 54, 597
        xs = {a1: 290, a2: 540, deb: 800}
        tb, haut0, pas_l, zone = 21, y0 + 60, 64, (24, W - 24)
    else:
        R, sol = 52, 922
        xs = {a1: 112, a2: 330, deb: 590}
        tb, haut0, pas_l, zone = 23, y0 + 330, 70, (24, W - 24)
    tableau(t)
    t.trait([(0, sol), (W, sol)], w=2.4, tremble=0.5)
    yN_assis, yN_debout = sol - 4.2 * R, sol - SOL_DEBOUT * R
    for q in (a1, a2):
        chaise(t, xs[q] - 0.1 * R, sol, R, 1)
        vq = v[q]
        Personnage(t, xs[q], yN_assis, R, couleurs[q],
                   pose_assis(vq.get("geste", "posees"), regard=0.9, sourcils=vq["sourcils"], bouche=vq["bouche"],
                              tension=vq.get("tension", False)),
                   tour=0.5, carrure=1.06 if q == a2 else 1.0, taille=1.04 if q == a2 else 1.0).dessiner()
    vc = v[deb]
    geste = vc.get("geste", "posees")
    if geste == "montre" and fmt.nom != "large":
        geste = "montre_haut"
    Personnage(t, xs[deb], yN_debout, R, couleurs[deb],
               miroir(pose_cadre(geste, regard=vc.get("regard", 0.6), sourcils=vc["sourcils"], bouche=vc["bouche"],
                                 tension=vc.get("tension", False))),
               tour=-0.45).dessiner()
    for q in (deb, a1, a2):
        if q not in bulles:
            continue
        rang = 0 if q == deb or deb not in bulles else 1
        txt = bulles[q]
        yt = (yN_debout if q == deb else yN_assis) - 2.0 * R
        zw = zone[1] - zone[0]
        lb = min(zw, largeur(txt, tb, 600) + 56)
        if lb >= zw:
            n = len(coupe(txt, tb, zw - 36, 600))
            while lb > 200 and len(coupe(txt, tb, lb - 44, 600)) == n:
                lb -= 8
        x0b = min(max(zone[0], xs[q] - lb / 2), zone[1] - lb)
        base.bulle_auto(t, x0b, x0b + lb, haut0 + rang * pas_l, (xs[q], yt), couleurs[q], txt, tb, w)
