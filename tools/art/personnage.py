"""Personnages au feutre, construits comme un pantin articulé.

Toutes les positions sont en unités de R (rayon de la tête), relatives au point
du cou N (haut du buste, caché par la tête). y vers le bas.

Ordre de dessin : jambe arrière, jambe avant, bras arrière, buste, tête,
visage, bras avant. Chaque pièce masque ce qui est derrière elle.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

from feutre import Toile, catmull, ellipse, rot


def V(*a):
    return np.array(a, float)


@dataclass
class Bras:
    coude: tuple
    poignet: tuple
    main: str = "ouverte"      # ouverte, poing, montre, posee, levee, aucune
    angle_main: float | None = None  # degrés ; None : dans l'axe de l'avant-bras
    pouce: int = 1             # côté du pouce : +1 ou -1 par rapport à l'axe


@dataclass
class Jambe:
    genou: tuple
    cheville: tuple
    pied: int = 1              # +1 pointe vers la droite, -1 vers la gauche


@dataclass
class Pose:
    tete: tuple = (0.0, -0.88)
    inclinaison: float = 0.0   # degrés, tête
    regard: float = 0.0        # -1 gauche, +1 droite : décale le visage
    regard_y: float = 0.0      # -1 haut, +1 bas
    epaule_g: tuple = (-1.02, 0.42)
    epaule_d: tuple = (1.02, 0.42)
    hanche_g: tuple = (-0.66, 2.2)
    hanche_d: tuple = (0.66, 2.2)
    ventre: float = 0.0
    bras_g: Bras | None = None
    bras_d: Bras | None = None
    jambe_g: Jambe | None = None
    jambe_d: Jambe | None = None
    devant: tuple = ("d",)      # bras dessinés devant le buste
    jambe_devant: str = "d"   # jambe dessinée en dernier : celle du côté spectateur
    taille_main: float = 1.25  # hauteur de la main, en R
    cuisses_devant: bool = False   # assis vu de face : les cuisses viennent vers le spectateur, devant le bas du buste
    # visage
    yeux: str = "tirets"        # tirets, points, fermes, ronds, haut
    sourcils: str = "calmes"    # calmes, hauts, fronces, inquiets, un_haut, aucun
    bouche: str = "sourire"     # sourire, grand_sourire, neutre, ouverte, o, ondulee, triste, serree, parle
    joues: bool = False
    nez: bool = True            # petit nez sur le côté quand la tête est tournée
    souffle: bool = False       # deux petits traits de souffle : soulagement
    tension: bool = False       # traits en zigzag autour de la tête
    sueur: bool = False


class Personnage:
    def __init__(self, t: Toile, x, y, R, couleur="ciel", pose: Pose | None = None, trait=None,
                 carrure=1.0, taille=1.0, tour=0.0):
        """carrure : largeur d'épaules ; taille : longueur du corps ; tour : -1 à 1, trois quarts vers la droite si > 0."""
        self.t, self.N, self.R = t, V(x, y), R
        self.carrure, self.taille, self.tour = carrure, taille, tour
        self.c = couleur
        self.p = pose or Pose()
        self.w = trait if trait is not None else max(1.4, R * 0.075)
        self.wf = self.w * 0.62  # détails intérieurs

    def P(self, q, corps=True):
        x, y = float(q[0]), float(q[1])
        if corps:
            x *= self.carrure
            if y > 0:
                y *= self.taille
            tr = self.tour
            if x * tr > 0:          # côté qui s'éloigne : raccourci
                x *= 1 - 0.32 * abs(tr)
            else:
                x *= 1 - 0.06 * abs(tr)
            x += 0.08 * tr * min(max(y, 0), 2.5) / 2.5
        return self.N + V(x, y) * self.R

    # ------------------------------------------------------------ pièces
    def buste(self):
        p, R = self.p, self.R
        sL, sR = V(*p.epaule_g), V(*p.epaule_d)
        hL, hR = V(*p.hanche_g), V(*p.hanche_d)
        v = p.ventre
        kR, kL = np.sign(sR[0]) or 1.0, np.sign(sL[0]) or -1.0
        M = lambda k, x, y: V(x * k, y)
        pts = [
            V(-0.4, 0.0), V(0.4, 0.0),
            sR + M(kR, -0.32, -0.23), sR + M(kR, 0.02, -0.12), sR + M(kR, 0.12, 0.1),
            sR + (hR - sR) * 0.5 + M(kR, v, 0), hR + M(kR, 0.06 + v * 0.6, -0.05),
            hR + M(kR, -0.06, 0.24), (hL + hR) / 2 + V(0, 0.3), hL + M(kL, -0.06, 0.24),
            hL + M(kL, 0.06 + v * 0.6, -0.05), sL + (hL - sL) * 0.5 + M(kL, v, 0),
            sL + M(kL, 0.12, 0.1), sL + M(kL, 0.02, -0.12), sL + M(kL, -0.32, -0.23),
        ]
        self.fond = [self.t.piece([self.P(q) for q in pts], self.c, w=self.w)]

    def tete(self):
        p, R = self.p, self.R
        c = self.P((p.tete[0] + 0.1 * self.tour, p.tete[1]), corps=False)
        a = math.radians(p.inclinaison)
        pts = ellipse(c[0], c[1], R * 0.99, R * 1.02, rot=a, n=14)
        # léger aplat du menton et front plus ample : moins de cercle parfait
        pts = [q + (self.t.rng.normal(0, R * 0.012, 2)) for q in pts]
        self.fond_tete = self.t.piece(pts, self.c, w=self.w)
        # la tête est notée sur la toile : les bulles des vidéos se posent au-dessus sans la recouvrir
        if not hasattr(self.t, "tetes_dessinees"):
            self.t.tetes_dessinees = []
        self.t.tetes_dessinees.append((float(c[0]), float(c[1]), R * 1.05))
        return c, a

    def visage(self, c, a):
        p, R, t = self.p, self.R, self.t
        wf = self.wf * 1.15
        g, gy = float(np.clip(p.regard + 0.7 * self.tour, -1, 1)), p.regard_y

        def L(q):  # repère du visage
            return c + rot(V(q[0] * 1.15 + g * 0.34, q[1] * 1.15 + gy * 0.08) * R, a)

        ex = 0.31
        yeux_x = (-ex + g * 0.05, ex + g * 0.05)
        # yeux
        for i, x in enumerate(yeux_x):
            if p.yeux == "tirets":
                t.trait([L((x, -0.13)), L((x + 0.01, 0.07))], w=wf * 1.25, lisse=False, tremble=0.12)
            elif p.yeux == "points":
                t.piece(ellipse(*L((x, -0.03)), R * 0.065, R * 0.08, rot=a, n=12), None, w=wf, masque=False)
                t.couches.append(("encre", ellipse(*L((x, -0.03)), R * 0.06, R * 0.075, rot=a, n=12), "#141818"))
            elif p.yeux == "ronds":
                t.contour(ellipse(*L((x, -0.04)), R * 0.11, R * 0.13, rot=a, n=16), w=wf)
                t.couches.append(("encre", ellipse(*L((x + g * 0.03, -0.02)), R * 0.045, R * 0.05, rot=a, n=10), "#141818"))
            elif p.yeux == "fermes":
                s = -1 if p.bouche in ("sourire", "grand_sourire") else 1
                t.trait([L((x - 0.1, -0.02)), L((x, -0.02 - 0.07 * s)), L((x + 0.1, -0.02))], w=wf, tremble=0.1)
            elif p.yeux == "haut":
                t.trait([L((x + 0.04, -0.2)), L((x + 0.05, -0.05))], w=wf * 1.25, lisse=False, tremble=0.1)
        # sourcils
        by = -0.33
        forms = {
            "calmes": [(-0.1, 0.0), (0.0, -0.03), (0.1, 0.0)],
            "hauts": [(-0.1, -0.06), (0.0, -0.12), (0.1, -0.07)],
            "fronces": None, "inquiets": None, "un_haut": None,
        }
        for i, x in enumerate(yeux_x):
            s = -1 if i == 0 else 1  # côté : -1 gauche, +1 droite
            if p.sourcils == "aucun":
                break
            ext = x - 0.12 * (1 if s < 0 else -1)   # bout extérieur
            inn = x + 0.12 * (1 if s < 0 else -1)   # bout côté nez
            if p.sourcils == "fronces":   # côté nez plus bas : colère
                pts = [(ext, by - 0.06), (inn, by + 0.07)]
            elif p.sourcils == "inquiets":  # côté nez plus haut : inquiétude, tristesse
                pts = [(ext, by + 0.05), (inn, by - 0.08)]
            elif p.sourcils == "un_haut":
                k = -0.1 if s > 0 else 0.0
                pts = [(x - 0.1, by + k + 0.01), (x, by + k - 0.03), (x + 0.1, by + k + 0.01)]
            else:
                pts = [(x + dx, by + dy) for dx, dy in forms[p.sourcils]]
            t.trait([L(q) for q in pts], w=wf, tremble=0.1)
        # bouche
        my = 0.4
        b = p.bouche
        if b == "sourire":
            t.trait([L((-0.2, my - 0.03)), L((0.0, my + 0.08)), L((0.2, my - 0.03))], w=wf * 1.1, tremble=0.1)
        elif b == "grand_sourire":
            arc = [L((-0.26, my - 0.06)), L((-0.12, my + 0.12)), L((0.12, my + 0.12)), L((0.26, my - 0.06))]
            pts = catmull(arc)
            shape = list(pts) + [L((0, my - 0.04))]
            t.couches.append(("aplat", np.array(shape), "#FFFFFF"))
            t.contour(shape, w=wf, lisse=False)
        elif b == "neutre":
            t.trait([L((-0.13, my + 0.02)), L((0.13, my + 0.01))], w=wf * 1.1, lisse=False, tremble=0.1)
        elif b == "parle":  # bouche en D : on parle, sans surprise
            shape = [L((-0.15, my - 0.01)), L((0.0, my - 0.02)), L((0.15, my - 0.01)), L((0.1, my + 0.1)), L((0.0, my + 0.13)), L((-0.1, my + 0.1))]
            t.couches.append(("encre", catmull(shape, closed=True), "#141818"))
        elif b == "moue":   # bouche de côté : on réfléchit
            sg = 1 if g >= 0 else -1
            t.trait([L((sg * 0.02, my + 0.05)), L((sg * 0.12, my + 0.03)), L((sg * 0.2, my - 0.02))], w=wf * 1.1, tremble=0.06)
        elif b == "ouverte":
            shape = [L(q) for q in [(-0.16, my - 0.02), (0.0, my - 0.04), (0.16, my - 0.02), (0.1, my + 0.13), (-0.1, my + 0.13)]]
            t.couches.append(("encre", catmull(shape, closed=True), "#141818"))
        elif b == "o":
            t.couches.append(("encre", ellipse(*L((0.0, my + 0.04)), R * 0.08, R * 0.11, rot=a, n=14), "#141818"))
        elif b == "ondulee":
            t.trait([L((-0.2, my + 0.03)), L((-0.1, my - 0.03)), L((0.0, my + 0.04)), L((0.1, my - 0.03)), L((0.2, my + 0.03))], w=wf, tremble=0.08)
        elif b == "triste":
            t.trait([L((-0.17, my + 0.07)), L((0.0, my - 0.02)), L((0.17, my + 0.07))], w=wf * 1.1, tremble=0.1)
        elif b == "serree":
            t.trait([L((-0.17, my + 0.06)), L((-0.12, my + 0.02)), L((0.12, my + 0.02)), L((0.17, my + 0.06))], w=wf * 1.1, tremble=0.08)
        if abs(g) > 0.25 and p.nez:
            sg = 1 if g > 0 else -1
            xn = sg * 0.36
            t.trait([L((xn, 0.02)), L((xn + sg * 0.1, 0.17)), L((xn + sg * 0.01, 0.23))], w=wf * 0.9, tremble=0.04)
        if p.souffle:   # petit nuage d'expiration à côté de la bouche : « ouf »
            sg = 1 if g >= 0 else -1
            base = c + rot(V(sg * 1.18, 0.42) * R, a)
            for dx, dy, rr in ((0.0, 0.0, 0.17), (sg * 0.24, -0.1, 0.15), (sg * 0.42, 0.04, 0.12)):
                t.piece(ellipse(*(base + V(dx, dy) * R), rr * R, rr * R * 0.85, n=12), None, w=wf * 0.8)
        if p.joues:
            for x in (-0.47, 0.47):
                t.trait([L((x - 0.07, 0.25)), L((x, 0.29)), L((x + 0.07, 0.25))], w=wf * 0.8, tremble=0.06)
        if p.tension:
            hc = c
            for ang in (-150, -115, -65, -30):
                th = math.radians(ang)
                d = V(math.cos(th), math.sin(th))
                base = hc + d * R * 1.28
                n = V(-d[1], d[0])
                zz = [base + d * R * 0.0 + n * R * 0.06, base + d * R * 0.12 - n * R * 0.06,
                      base + d * R * 0.24 + n * R * 0.06, base + d * R * 0.36 - n * R * 0.06]
                t.trait(zz, w=wf * 0.9, lisse=False, tremble=0.05)
        if p.sueur:
            s = L((0.98, -0.42))
            drop = [s + V(0, -0.14) * R, s + V(0.07, 0.02) * R, s + V(0, 0.08) * R, s + V(-0.07, 0.02) * R]
            t.piece(drop, "ciel", w=wf * 0.9)

    def bras(self, cote):
        p = self.p
        b = p.bras_g if cote == "g" else p.bras_d
        if b is None:
            return
        s = V(*(p.epaule_g if cote == "g" else p.epaule_d))
        racine = s + V(-0.2 * (np.sign(s[0]) or 1.0), 0.1)
        centre = [self.P(racine), self.P(b.coude), self.P(b.poignet)]
        R = self.R
        fond = None
        if cote in p.devant and hasattr(self, "fond"):
            fond = self.fond + ([self.fond_tete] if hasattr(self, "fond_tete") else [])
        c, r, _ = self.t.membre(centre, R * 0.46, R * 0.32, self.c, w=self.w, fond=fond, ouvert=fond is not None)
        if b.main != "aucune":
            d = c[-1] - c[-6]
            ang = math.atan2(d[1], d[0]) if b.angle_main is None else math.radians(b.angle_main)
            self.main_detaillee(c[-1] - d / np.linalg.norm(d) * R * 0.04, ang, b.main, b.pouce, H=R * p.taille_main)

    def main_detaillee(self, o, ang, forme="ouverte", pouce=1, ecrase=1.0, H=None):
        """Main à doigts (module mains) à la taille du personnage."""
        from mains import Main
        H = H or self.R * 1.25
        m = Main(self.t, o, math.degrees(ang), H, self.c, pouce=pouce, ecrase=ecrase,
                 w=max(1.0, self.w * 0.68))
        deg = math.degrees(ang) % 360
        vers_le_bas = 55 <= deg <= 125
        if forme == "poing":
            m.poing()
        elif forme == "montre":
            m.montre()
        elif forme == "levee":
            m.ouverte(ecart=0.5)
        elif forme == "posee":
            m.detendue()
        elif forme == "dos":
            m.ouverte(ecart=0.4, paume=False)
        elif forme == "ouverte" and vers_le_bas:
            m.detendue()
        else:
            m.ouverte()
        return m

    def main(self, o, ang, forme="ouverte", pouce=1, fond=None, ecrase=1.0):
        """Moufle avec un vrai pouce. o : poignet ; ang : direction des doigts ; pouce : côté du pouce.
        ecrase < 1 : main à plat sur une surface vue en perspective (hauteur réduite)."""
        R, t = self.R, self.t
        Lm, W = R * 0.74, R * 0.62
        u = V(math.cos(ang), math.sin(ang))
        v = V(-u[1], u[0]) * pouce

        def Q(a, b):
            d = u * (a * Lm) + v * (b * W)
            return o + V(d[0], d[1] * ecrase)

        wf = self.wf * 0.85
        avant = t.decalage
        t.decalage = (avant[0] * 0.6, avant[1] * 0.6)   # petite pièce : petit décalage
        try:
            self._main(Q, forme, fond, wf)
        finally:
            t.decalage = avant

    def _main(self, Q, forme, fond, wf):
        t = self.t
        if forme in ("ouverte", "levee"):
            pts = [Q(0.0, -0.38), Q(0.2, -0.48), Q(0.55, -0.52), Q(0.85, -0.44), Q(1.0, -0.22),
                   Q(1.04, 0.0), Q(0.98, 0.22), Q(0.86, 0.36), Q(0.64, 0.42), Q(0.52, 0.42),
                   Q(0.58, 0.62), Q(0.62, 0.84), Q(0.55, 0.97), Q(0.42, 0.96), Q(0.3, 0.8), Q(0.2, 0.58),
                   Q(0.06, 0.42)]
            t.piece(pts, self.c, w=self.w * 0.88, fond=fond)
            t.trait([Q(0.5, 0.4), Q(0.38, 0.36), Q(0.26, 0.4)], w=wf, tremble=0.03)
        elif forme == "posee":
            # main à plat, vue de côté : paume posée, pouce le long du bord, côté spectateur
            pts = [Q(0.0, -0.3), Q(0.25, -0.44), Q(0.6, -0.42), Q(0.9, -0.3), Q(1.06, -0.1),
                   Q(1.04, 0.14), Q(0.8, 0.22), Q(0.4, 0.24), Q(0.0, 0.3)]
            t.piece(pts, self.c, w=self.w * 0.88, fond=fond)
            t.trait([Q(0.12, 0.02), Q(0.38, -0.08), Q(0.66, -0.02), Q(0.74, 0.12)], w=wf, tremble=0.03)
        elif forme == "poing":
            pts = [Q(0.0, -0.36), Q(0.28, -0.52), Q(0.6, -0.5), Q(0.78, -0.26), Q(0.82, 0.08),
                   Q(0.72, 0.38), Q(0.42, 0.5), Q(0.14, 0.48), Q(0.0, 0.36)]
            t.piece(pts, self.c, w=self.w * 0.88, fond=fond)
            # doigts repliés : 2 plis
            t.trait([Q(0.8, -0.2), Q(0.66, -0.16)], w=wf, tremble=0.03)
            t.trait([Q(0.82, 0.0), Q(0.68, 0.02)], w=wf, tremble=0.03)
            # pouce replié par-dessus les doigts
            t.piece([Q(0.18, 0.42), Q(0.38, 0.32), Q(0.62, 0.3), Q(0.74, 0.4), Q(0.62, 0.52), Q(0.36, 0.54)], self.c, w=self.w * 0.75)
        elif forme == "montre":
            # index tendu, autres doigts repliés, pouce couché sur les doigts repliés
            pts = [Q(0.0, -0.36), Q(0.24, -0.5), Q(0.56, -0.5), Q(0.86, -0.48), Q(1.12, -0.46),
                   Q(1.24, -0.38), Q(1.22, -0.24), Q(1.1, -0.18), Q(0.8, -0.16),
                   Q(0.86, 0.08), Q(0.78, 0.3), Q(0.56, 0.44), Q(0.26, 0.48), Q(0.0, 0.36)]
            t.piece(pts, self.c, w=self.w * 0.88, fond=fond)
            t.trait([Q(0.8, -0.08), Q(0.62, -0.02), Q(0.36, 0.04)], w=wf, tremble=0.03)
            t.trait([Q(0.8, 0.18), Q(0.64, 0.24)], w=wf, tremble=0.03)

    def jambe(self, cote):
        p = self.p
        j = p.jambe_g if cote == "g" else p.jambe_d
        if j is None:
            return
        h = V(*(p.hanche_g if cote == "g" else p.hanche_d))
        centre = [self.P(h + V(-0.1 * (np.sign(h[0]) or 1.0), -0.2)), self.P(j.genou), self.P(j.cheville)]
        R = self.R
        self.t.membre(centre, R * 0.64, R * 0.46, self.c, w=self.w, ouvert=False)
        self.chaussure(self.P(j.cheville), j.pied)

    def chaussure(self, a, sens=1):
        R, t = self.R, self.t
        s = sens
        if s == 0:   # vue de face : bout rond vers le spectateur
            pts = [a + V(-0.26, -0.1) * R, a + V(0.0, -0.16) * R, a + V(0.26, -0.1) * R, a + V(0.34, 0.12) * R,
                   a + V(0.2, 0.3) * R, a + V(-0.2, 0.3) * R, a + V(-0.34, 0.12) * R]
            t.piece(pts, "#FFFFFF", w=self.w * 0.95)
            t.trait([a + V(-0.24, 0.2) * R, a + V(0.24, 0.2) * R], w=self.wf * 0.7, tremble=0.04)
            return

        def Q(x, y):
            return a + V(x * s, y) * R

        pts = [Q(-0.3, -0.12), Q(-0.05, -0.2), Q(0.22, -0.12), Q(0.58, -0.02), Q(0.78, 0.12),
               Q(0.74, 0.27), Q(0.3, 0.3), Q(-0.24, 0.29), Q(-0.36, 0.14)]
        t.piece(pts, "#FFFFFF", w=self.w * 0.95)
        t.trait([Q(-0.3, 0.2), Q(0.2, 0.22), Q(0.7, 0.2)], w=self.wf * 0.8, tremble=0.05)

    # ------------------------------------------------------------ ensemble
    def dessiner(self):
        avant = self.t.decalage
        # décalage de l'aplat proportionnel à la taille du personnage
        self.t.decalage = (max(1.2, self.R * 0.085), max(0.9, self.R * 0.065))
        try:
            self._dessiner()
        finally:
            self.t.decalage = avant
        return self

    def _dessiner(self):
        p = self.p
        derriere = [c for c in ("g", "d") if c not in p.devant]
        ordre_jambes = ("d", "g") if p.jambe_devant == "g" else ("g", "d")
        if not p.cuisses_devant:
            for c in ordre_jambes:
                self.jambe(c)
        for c in derriere:
            self.bras(c)
        self.buste()
        if p.cuisses_devant:
            for c in ordre_jambes:
                self.jambe(c)
        c, a = self.tete()
        self.visage(c, a)
        for c in p.devant:
            self.bras(c)
        return self


def miroir(p: Pose) -> Pose:
    """Même pose, tournée de l'autre côté."""
    import copy
    q = copy.deepcopy(p)
    f = lambda a: (-a[0], a[1])
    q.tete, q.epaule_g, q.epaule_d = f(p.tete), f(p.epaule_g), f(p.epaule_d)
    q.hanche_g, q.hanche_d = f(p.hanche_g), f(p.hanche_d)
    q.regard, q.inclinaison = -p.regard, -p.inclinaison
    for nom in ("bras_g", "bras_d"):
        b = getattr(p, nom)
        if b:
            setattr(q, nom, Bras(f(b.coude), f(b.poignet), b.main,
                                 None if b.angle_main is None else 180 - b.angle_main, -b.pouce))
    for nom in ("jambe_g", "jambe_d"):
        j = getattr(p, nom)
        if j:
            setattr(q, nom, Jambe(f(j.genou), f(j.cheville), -j.pied))
    return q


def assis(regard=0.5, **visage) -> Pose:
    """Assis de trois quarts, tourné vers la droite, mains posées sur les genoux.
    Assise à 2,45 R sous le cou, sol à 4,2 R (chaussure comprise)."""
    return Pose(regard=regard, inclinaison=5,
                hanche_g=(-0.45, 2.15), hanche_d=(0.45, 2.15),
                bras_g=Bras((0.05, 1.7), (1.25, 1.98), "posee", angle_main=12, pouce=-1),
                bras_d=Bras((1.05, 1.5), (1.75, 1.92), "posee", angle_main=20, pouce=-1),
                jambe_g=Jambe((1.6, 2.28), (1.5, 3.9), 1),
                jambe_d=Jambe((1.9, 2.22), (1.85, 3.88), 1),
                devant=("g",), **visage)
