"""Mains détaillées au feutre : paume, quatre doigts et pouce construits, plis, ongles.

Repère local de la main droite : a va du poignet vers le bout du majeur (longueur de la main = 1),
b va en travers, côté pouce positif. La main se pose avec une origine (milieu du poignet),
un angle (direction des doigts), une taille H (poignet au bout du majeur, en pixels),
un côté du pouce (+1 ou -1) et un écrasement vertical pour une main à plat vue en perspective.

Proportions (repères d'anatomie courants, arrondis) : paume 0,55 H, majeur 0,45 H,
index et annulaire 0,41 H, auriculaire 0,33 H ; largeur aux jointures 0,48 H.
"""
from __future__ import annotations

import math

import numpy as np
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

from feutre import Toile, catmull, resample


EN_3D = True   # mains rendues en 3D (main3d.py, Blender) ; False : anciennes mains dessinées


def V(*a):
    return np.array(a, float)


def _capsule(pts, w0, w1):
    """Tube effilé de w0 à w1 le long d'une ligne (bouts ronds)."""
    c = catmull(pts, per_seg=10) if len(pts) > 2 else np.asarray(pts, float)
    c, s = resample(c, 0.012)
    t = s / max(s[-1], 1e-9)
    r = (w0 + (w1 - w0) * t) / 2
    d = [Point(*p).buffer(rr, 16) for p, rr in zip(c, r)]
    return unary_union([d[i].union(d[i + 1]).convex_hull for i in range(len(d) - 1)])


def _doigt(base, angle_deg, L, w, courbe=0.0):
    """Doigt droit ou un peu courbé : base, direction (0 = vers le bout de la main), longueur, largeur."""
    a = math.radians(angle_deg)
    d = V(math.cos(a), math.sin(a))
    n = V(-d[1], d[0])
    p0 = V(*base)
    p1 = p0 + d * L * 0.5 + n * courbe * L * 0.12
    p2 = p0 + d * L + n * courbe * L * 0.3
    return [p0, p1, p2], d, n


class Main:
    def __init__(self, t: Toile, o, angle_deg, H, couleur="ciel", pouce=1, ecrase=1.0, w=None):
        self.t = t
        self.o = V(*o)
        a = math.radians(angle_deg)
        self.u = V(math.cos(a), math.sin(a))
        self.v = V(-self.u[1], self.u[0]) * pouce
        self.H = H
        self.ecrase = ecrase
        self.c = couleur
        self.w = w if w is not None else max(1.1, H * 0.032)
        self.wf = max(0.7, self.w * 0.55)
        self.detail = H >= 38           # plis et ongles seulement quand la main est assez grande

    # passage du repère de la main à la page
    def T(self, q):
        q = np.asarray(q, float)
        if q.ndim == 1:
            d = self.u * q[0] * self.H + self.v * q[1] * self.H
            return self.o + V(d[0], d[1] * self.ecrase)
        return np.array([self.T(p) for p in q])

    def _forme(self, morceaux):
        """Union des morceaux (en repère main), contour unique, masque, aplat, trait."""
        geo = unary_union(morceaux).buffer(0.004).buffer(-0.002)
        if geo.geom_type != "Polygon":
            geo = max(geo.geoms, key=lambda g: g.area)
        self.silhouette = geo
        ring = np.asarray(geo.exterior.coords)
        ring, _ = resample(ring, 0.01)
        ring = self.T(ring[:-1])
        t = self.t
        avant = t.decalage
        t.decalage = (max(0.8, self.H * 0.022), max(0.6, self.H * 0.017))
        t.masque(ring, lisse=False)
        t.aplat(ring, self.c, lisse=False)
        t.decalage = avant
        t.contour(ring, w=self.w, lisse=False, tremble=0.2)
        return geo

    def ligne(self, pts, k=1.0, lisse=True):
        self.t.trait(self.T(pts), w=self.wf * k, lisse=lisse, tremble=0.08)

    def ongle(self, bout, d, n, w):
        """Ongle vu de dessus : petit arc fermé près du bout du doigt."""
        if not self.detail:
            return
        c = bout - d * w * 0.55
        pts = [c - n * w * 0.28 - d * w * 0.25, c - n * w * 0.3 + d * w * 0.2, c + d * w * 0.34,
               c + n * w * 0.3 + d * w * 0.2, c + n * w * 0.28 - d * w * 0.25]
        self.ligne(pts + [pts[0]], k=0.75)

    def plis_doigt(self, pts, d, n, w, positions=(0.42, 0.7)):
        if not self.detail:
            return
        p0, _, p2 = pts
        L = np.linalg.norm(p2 - p0)
        for f in positions:
            c = p0 + d * L * f
            self.ligne([c - n * w * 0.28, c + d * w * 0.06, c + n * w * 0.28], k=0.65)


    # ------------------------------------------------------------ main en 3D
    def en_3d(self, nom):
        """Pose une main rendue en 3D (module main3d) à la place, à la taille et dans le sens de cette main.
        Retourne la silhouette en repère de la main."""
        import json
        from pathlib import Path

        import cv2
        dos = Path(__file__).resolve().parent / "mains3d"
        meta = json.loads((dos / f"{nom}.json").read_text())
        om = cv2.imread(str(dos / f"{nom}.png"), cv2.IMREAD_UNCHANGED)[:, :, [0, 1, 2, 3]]
        o = np.asarray(meta["origine"], float)
        u, v = np.asarray(meta["u"], float), np.asarray(meta["v"], float)
        e = meta["echelle"]
        # pixel -> repère main : (a, b) = [u ; v] (p - o) / e ; repère main -> page : self.T (linéaire + origine)
        B = np.vstack([u, v]) / e
        Lp = np.column_stack([self.u * self.H, self.v * self.H])
        Lp[1, :] *= self.ecrase
        A = Lp @ B
        t = self.o - A @ o
        anneau = np.asarray(meta["silhouette"], float) @ A.T + t
        petit = self.H < 95
        self.t.image3d(om, A, t, anneau, self.c, H=self.H, trait=self.w * 0.7 if petit else None)
        from shapely.geometry import Polygon
        ab = (np.asarray(meta["silhouette"], float) - o) @ B.T
        self.silhouette = Polygon(ab).buffer(0)
        return self.silhouette

    # ------------------------------------------------------------ pouce
    # Gabarit d'illustrateur (repère du pouce : s de la racine au bout, r vers l'ongle, en longueurs du pouce).
    # Principes : le pouce sort de la paume comme un bloc en triangle porté par le renflement de sa base ;
    # côté ongle, le bord est plat et osseux, avec un léger creux où l'ongle commence ;
    # côté paume, les coussinets font des courbes rondes, pincées au pli de l'articulation ;
    # le bout est en spatule, plus large que l'articulation ; l'ongle couvre la moitié de la dernière phalange.
    _DOS = [(0.0, 0.2), (0.18, 0.16), (0.36, 0.14), (0.52, 0.122), (0.66, 0.115), (0.72, 0.104),
            (0.82, 0.116), (0.93, 0.112), (0.985, 0.07)]
    _VENTRE = [(1.0, -0.01), (0.985, -0.09), (0.93, -0.15), (0.83, -0.172), (0.72, -0.15), (0.63, -0.128),
               (0.52, -0.15), (0.38, -0.19), (0.2, -0.26), (0.0, -0.3)]

    def pouce(self, base, vers, L, vue="profil", dorsal=1, devant=True):
        """Pouce dessiné d'après le gabarit ci-dessus. base : racine dans la paume ; vers : point visé ;
        L : longueur du pouce (repère de la main) ; vue : « profil » (vu de côté) ou « dessus » (ongle vers nous) ;
        dorsal : côté de l'ongle, +1 ou -1 autour de l'axe."""
        from feutre import PASTEL
        base = np.asarray(base, float)
        axe = np.asarray(vers, float) - base
        axe = axe / np.linalg.norm(axe)
        n = V(-axe[1], axe[0]) * dorsal

        epais = 1.4   # largeur du gabarit : un pouce est large, environ 0,4 fois sa longueur au coussinet

        def P(sr):
            return base + axe * sr[0] * L + n * sr[1] * L * epais

        if vue == "dessus":
            # vu de dessus, l'ongle au milieu : bords presque symétriques, bout en spatule
            dos = [(s_, abs(r) * 0.92 + 0.012) for s_, r in self._DOS[:-1]] + [(0.985, 0.075)]
            ventre = [(1.0, 0.0), (0.985, -0.075)] + [(s_, -(r_ * 0.92 + 0.012)) for s_, r_ in self._DOS[::-1][1:]]
        else:
            dos, ventre = self._DOS, self._VENTRE
        contour = [P(q) for q in dos + ventre]
        dense = catmull(contour, closed=True, per_seg=8)
        geo = Polygon(dense).buffer(0)
        t = self.t
        if devant:
            from shapely.geometry import box
            from shapely import affinity
            ang = math.degrees(math.atan2(axe[1], axe[0]))

            def demi(x0, x1):
                b_ = affinity.rotate(box(x0, -5, x1, 5), ang, origin=(0, 0))
                return affinity.translate(b_, base[0], base[1])

            def anneau(g):
                if g.is_empty:
                    return None
                if g.geom_type != "Polygon":
                    g = max(g.geoms, key=lambda x: x.area)
                r_ = np.asarray(g.exterior.coords)
                r_, _ = resample(r_, 0.006)
                return self.T(r_[:-1])

            sil = getattr(self, "silhouette", None)
            loin_g = geo.intersection(demi(0.3 * L, 5))
            if sil is not None:
                # tout ce qui sort de la main est une pièce posée devant (masque et aplat décalé)
                loin_g = loin_g.union(geo.difference(sil.buffer(0.004)))
                # la racine, dans la paume, prend la couleur de la main, sans liseré ; un peu au-delà du bord
                # pour couvrir le trait de la paume sous le pouce
                racine_g = geo.intersection(demi(-5, 0.42 * L)).intersection(sil.buffer(0.014))
            else:
                racine_g = geo.intersection(demi(-5, 0.42 * L))
            loin = anneau(loin_g)
            racine = anneau(racine_g.buffer(0))
            if loin is not None:
                t.masque(loin, lisse=False)
                t.aplat(loin, self.c, lisse=False, decalage=(self.H * 0.01, self.H * 0.008))
            if racine is not None:
                t.couches.append(("aplat", racine, PASTEL.get(self.c, self.c)))
        # contour, ouvert à la racine : le pouce sort de la paume
        ring = np.asarray(geo.exterior.coords)
        ring, _ = resample(ring, 0.006)
        ring = ring[:-1]
        proj = (ring - base) @ axe
        garde = proj > 0.2 * L
        sil = getattr(self, "silhouette", None)
        if sil is not None:
            from shapely.geometry import Point as Pt
            dedans = sil.buffer(-0.004)
            garde |= np.array([not dedans.contains(Pt(*q)) for q in ring])
        page = self.T(ring)
        k = int(np.argmin(garde)) if not garde.all() else 0
        morceau = []
        for i in np.roll(np.arange(len(ring)), -k):
            if garde[i]:
                morceau.append(page[i])
            elif morceau:
                if len(morceau) > 4:
                    t.trait(np.asarray(morceau), w=self.w * 0.9, lisse=False, tremble=0.12)
                morceau = []
        if len(morceau) > 4:
            t.trait(np.asarray(morceau), w=self.w * 0.9, lisse=False, tremble=0.12)
        if not self.detail:
            return
        if vue == "profil":
            # ongle : une seule ligne, du creux où il commence jusqu'au bout, juste sous le bord
            self.ligne([P((0.705, 0.1)), P((0.74, 0.07)), P((0.86, 0.072)), P((0.955, 0.055))], k=0.7)
            # pli de l'articulation, côté paume
            self.ligne([P((0.63, -0.128)), P((0.645, -0.085)), P((0.64, -0.055))], k=0.6)
        else:
            # ongle vu de dessus : base arrondie, côtés qui filent vers le bout en spatule
            self.ligne([P((0.95, -0.072)), P((0.74, -0.07)), P((0.665, -0.035)), P((0.65, 0.0)),
                        P((0.665, 0.035)), P((0.74, 0.07)), P((0.95, 0.072))], k=0.7)
            # plis du dos de l'articulation
            for r_ in (-0.03, 0.03):
                self.ligne([P((0.5, r_ - 0.03)), P((0.515, r_)), P((0.5, r_ + 0.03))], k=0.5)

    # ------------------------------------------------------------ poses
    def ouverte(self, ecart=1.0, paume=True):
        if EN_3D:
            return self.en_3d("paume" if paume else "dos")
        """Main ouverte, doigts un peu écartés, paume (ou dos) vers le spectateur."""
        doigts = [  # base, angle, longueur, largeur, courbe
            ((0.505, -0.165), -13 * ecart, 0.32, 0.098, -0.1),
            ((0.545, -0.058), -4.5 * ecart, 0.405, 0.108, -0.05),
            ((0.56, 0.05), 2 * ecart, 0.45, 0.112, 0.0),
            ((0.545, 0.157), 9 * ecart, 0.405, 0.108, 0.05),
        ]
        paume_pts = [V(0.0, -0.175), V(0.16, -0.225), V(0.4, -0.235), V(0.53, -0.215), V(0.6, -0.1), V(0.61, 0.05),
                     V(0.58, 0.2), V(0.47, 0.235), V(0.34, 0.25), V(0.2, 0.235), V(0.06, 0.2), V(0.0, 0.17)]
        morceaux = [Polygon(catmull(paume_pts, closed=True, per_seg=8))]
        geo_doigts = []
        for base, ang, L, w, cb in doigts:
            pts, d, n = _doigt(base, ang, L, w, cb)
            geo_doigts.append((pts, d, n, w))
            morceaux.append(_capsule(pts, w, w * 0.9))
        pouce = [V(0.17, 0.19), V(0.3, 0.33), V(0.43, 0.42), V(0.52, 0.45)]
        morceaux.append(_capsule(pouce, 0.15, 0.115))
        self._forme(morceaux)
        # séparations des doigts, du creux jusqu'à la jointure
        for (pa, da, na, wa), (pb, db, nb, wb) in zip(geo_doigts, geo_doigts[1:]):
            la = np.linalg.norm(pa[2] - pa[0])
            lb = np.linalg.norm(pb[2] - pb[0])
            lmin = min(la, lb)
            sep = [(pa[0] + pb[0]) / 2 + (da + db) / 2 * lmin * f for f in (0.06, 0.3, 0.52)]
            self.ligne(sep, k=0.85)
        # pouce : pli qui le sépare de la paume
        self.ligne([V(0.5, 0.33), V(0.38, 0.27), V(0.24, 0.24)], k=0.85)
        if paume:
            # plis de la paume et des doigts
            if self.detail:
                self.ligne([V(0.46, -0.2), V(0.47, -0.06), V(0.43, 0.08)], k=0.6)
                self.ligne([V(0.36, -0.2), V(0.33, -0.04), V(0.2, 0.08), V(0.08, 0.1)], k=0.6)
            for pts, d, n, w in geo_doigts:
                self.plis_doigt(pts, d, n, w)
        else:
            for pts, d, n, w in geo_doigts:
                self.ongle(pts[2], d, n, w)
                if self.detail:  # jointures du dos de la main
                    c = pts[0] + d * 0.02
                    self.ligne([c - n * w * 0.25, c + d * w * 0.15, c + n * w * 0.25], k=0.6)
            if self.detail:   # ongle du pouce, vu de dessus, en retrait du bout
                d = V(math.cos(math.radians(30)), math.sin(math.radians(30)))
                n = V(-d[1], d[0])
                c = pouce[-1] - d * 0.035
                pl = [c - d * 0.04 - n * 0.026, c + d * 0.03 - n * 0.03, c + d * 0.04, c + d * 0.03 + n * 0.03, c - d * 0.04 + n * 0.026]
                self.ligne(pl + [pl[0]], k=0.7, lisse=False)

    def poing(self):
        if EN_3D:
            return self.en_3d("poing")
        """Poing fermé, vu de face : 4 doigts repliés en rouleaux, pouce posé en travers."""
        bloc = [V(0.0, -0.18), V(0.14, -0.26), V(0.36, -0.3), V(0.6, -0.27), V(0.68, -0.12), V(0.69, 0.04),
                V(0.66, 0.2), V(0.56, 0.3), V(0.36, 0.32), V(0.14, 0.27), V(0.0, 0.18)]
        morceaux = [Polygon(catmull(bloc, closed=True, per_seg=8))]
        # jointures : 4 bosses en haut
        for b in (-0.2, -0.07, 0.065, 0.2):
            morceaux.append(Point(0.655, b).buffer(0.075, 16))
        self._forme(morceaux)
        # rouleaux des doigts repliés : 4 bandes verticales
        for b in (-0.135, 0.0, 0.135):
            self.ligne([V(0.68, b), V(0.5, b - 0.005), V(0.34, b + 0.005)], k=0.85)
        # bouts des doigts rentrés : petits arcs sous les rouleaux
        if self.detail:
            for b in (-0.2, -0.07, 0.065, 0.2):
                self.ligne([V(0.36, b - 0.05), V(0.33, b), V(0.36, b + 0.05)], k=0.6)
        # pouce en travers, par-dessus, vu de dessus
        self.pouce(V(0.2, 0.25), V(0.42, -0.02), 0.4, vue="dessus", dorsal=-1)

    def montre(self):
        if EN_3D:
            return self.en_3d("montre")
        """Index tendu, vu du côté du pouce ; les autres doigts repliés en dessous, le pouce posé sur le majeur."""
        dos = [V(0.0, -0.15), V(0.2, -0.17), V(0.42, -0.2), V(0.52, -0.18), V(0.55, 0.0), V(0.53, 0.15),
               V(0.4, 0.18), V(0.2, 0.17), V(0.0, 0.14)]
        morceaux = [Polygon(catmull(dos, closed=True, per_seg=8))]
        index_pts = [V(0.46, 0.1), V(0.74, 0.105), V(0.98, 0.09)]
        morceaux.append(_capsule(index_pts, 0.125, 0.108))
        # majeur, annulaire, auriculaire repliés : trois boucles qui dépassent sous l'index
        boucles = [(V(0.6, -0.02), 0.1), (V(0.57, -0.11), 0.092), (V(0.52, -0.18), 0.082)]
        for c, r in boucles:
            morceaux.append(Point(*c).buffer(r, 20))
        self._forme(morceaux)
        d, n = V(1, 0), V(0, 1)
        self.plis_doigt([V(0.46, 0.1), None, V(0.98, 0.09)], d, n, 0.115, positions=(0.45, 0.74))
        self.ongle(V(0.98, 0.09) + V(0.045, 0.0), d, n, 0.108)
        # bord de chaque doigt replié, avec son ongle rentré
        for c, r in boucles:
            self.ligne([c + V(-r * 0.6, r * 0.8), c + V(r * 0.55, r * 0.85), c + V(r * 0.98, 0.0), c + V(r * 0.6, -r * 0.8)], k=0.8)
        # pouce couché sur le majeur replié, sous l'index : court, large, ongle de profil
        self.pouce(V(0.16, 0.06), V(0.6, -0.03), 0.44, vue="profil", dorsal=1)

    def detendue(self):
        if EN_3D:
            return self.en_3d("detendue")
        """Main qui pend, détendue, vue du côté du pouce : doigts serrés, un peu repliés vers la paume."""
        dos = [V(0.0, -0.15), V(0.2, -0.19), V(0.44, -0.2), V(0.56, -0.13), V(0.58, 0.04), V(0.52, 0.15),
               V(0.32, 0.18), V(0.12, 0.17), V(0.0, 0.14)]
        morceaux = [Polygon(catmull(dos, closed=True, per_seg=8))]
        doigts = [[V(0.5, -0.12), V(0.72, -0.15), V(0.9, -0.22)],      # auriculaire, derrière
                  [V(0.52, -0.04), V(0.78, -0.06), V(0.97, -0.14)],     # majeur
                  [V(0.5, 0.06), V(0.76, 0.05), V(0.94, -0.03)]]        # index, devant
        for p in doigts:
            morceaux.append(_capsule(p, 0.118, 0.1))
        self._forme(morceaux)
        for a, b in zip(doigts, doigts[1:]):
            self.ligne([(a[0] + b[0]) / 2 + V(0.08, 0.0), (a[1] + b[1]) / 2, (a[2] + b[2]) / 2 - V(0.05, 0.0)], k=0.8)
        for p in doigts[1:]:
            d = (p[2] - p[1]) / np.linalg.norm(p[2] - p[1])
            n = V(-d[1], d[0])
            self.plis_doigt([p[0], None, p[2]], (p[2] - p[0]) / np.linalg.norm(p[2] - p[0]),
                            V(-(p[2] - p[0])[1], (p[2] - p[0])[0]) / np.linalg.norm(p[2] - p[0]), 0.11, positions=(0.5,))
        # pouce devant, le long de l'index : court, large, ongle de profil
        self.pouce(V(0.14, 0.15), V(0.6, 0.2), 0.44, vue="profil", dorsal=1)


def poignee_poignets(cx, cy, H):
    """Poignets (page) de la poignée de main en 3D : là où les avant-bras doivent arriver."""
    import json
    from pathlib import Path
    meta = json.loads((Path(__file__).resolve().parent / "mains3d" / "poignee.json").read_text())
    o, e = np.asarray(meta["origine"]), meta["echelle"]
    return {k: V(cx, cy) + (np.asarray(v["poignet"]) - o) * H / e for k, v in meta["mains"].items()}


def poignee(t: Toile, cx, cy, H, gauche="ciel", droite="lavande", w=None, avant_bras=True):
    if EN_3D:
        import json
        from pathlib import Path

        import cv2
        dos = Path(__file__).resolve().parent / "mains3d"
        meta = json.loads((dos / "poignee.json").read_text())
        o, e = np.asarray(meta["origine"], float), meta["echelle"]
        A = np.eye(2) * H / e
        tt = V(cx, cy) - A @ o
        for nom, coul in (("B", droite), ("A", gauche)):
            om = cv2.imread(str(dos / f"poignee-{nom}.png"), cv2.IMREAD_UNCHANGED)
            anneau = np.asarray(meta["mains"][nom]["silhouette"], float) @ A.T + tt
            t.image3d(om, A, tt, anneau, coul)
        return poignee_poignets(cx, cy, H)
    """Deux mains droites qui se serrent, vues de côté, comme on les dessine d'habitude :
    la main de droite est devant, on voit son dos et ses 4 doigts qui s'enroulent sur l'autre main ;
    le pouce de la main de gauche passe par-dessus ; les deux paumes se touchent."""
    w = w or max(1.1, H * 0.032)
    wf = max(0.7, w * 0.55)

    def P(a, b):
        return V(cx + a * H, cy + b * H)

    def forme(poly, caps, couleur, ww=w, contour=True):
        morceaux = []
        if poly:
            morceaux.append(Polygon(catmull([P(*q) for q in poly], closed=True, per_seg=8)))
        for c, w0, w1 in caps:
            morceaux.append(_capsule([P(*q) for q in c], w0 * H, w1 * H))
        geo = unary_union(morceaux)
        if geo.geom_type != "Polygon":
            geo = max(geo.geoms, key=lambda g: g.area)
        ring = np.asarray(geo.exterior.coords)
        ring, _ = resample(ring, 1.2)
        ring = ring[:-1]
        avant = t.decalage
        t.decalage = (max(0.8, H * 0.02), max(0.6, H * 0.016))
        t.masque(ring, lisse=False)
        t.aplat(ring, couleur, lisse=False)
        t.decalage = avant
        if contour:
            t.contour(ring, w=ww, lisse=False, tremble=0.2)
        return geo

    def ligne(pts, k=1.0):
        t.trait([P(*q) for q in pts], w=wf * k, tremble=0.08)

    # avant-bras et main de gauche (derrière) : tranche de la main, doigts cachés sous l'autre main
    caps_g = [([(-0.95, 0.12), (-0.6, 0.05), (-0.36, 0.02)], 0.3, 0.27)] if avant_bras else []
    sil_gauche = forme([(-0.42, -0.12), (-0.2, -0.15), (0.05, -0.14), (0.24, -0.06), (0.3, 0.06), (0.24, 0.16), (0.0, 0.17), (-0.42, 0.15)],
          caps_g, gauche)
    # bouts des doigts de la main de gauche, qui dépassent derrière le poignet de droite
    forme(None, [([(0.24, 0.02), (0.33, 0.1), (0.34, 0.2)], 0.1, 0.09)], gauche, ww=w * 0.9)
    # avant-bras et main de droite (devant)
    caps_d = [([(0.95, 0.12), (0.62, 0.06), (0.4, 0.03)], 0.3, 0.27)] if avant_bras else []
    doigts = [[(0.06, -0.15), (-0.12, -0.1), (-0.2, 0.02)],
              [(0.08, -0.06), (-0.1, -0.01), (-0.16, 0.11)],
              [(0.1, 0.03), (-0.06, 0.08), (-0.1, 0.19)],
              [(0.12, 0.11), (0.0, 0.16), (-0.03, 0.25)]]
    forme([(0.46, -0.15), (0.24, -0.19), (0.06, -0.19), (0.02, 0.0), (0.06, 0.18), (0.24, 0.2), (0.46, 0.16)],
          caps_d + [(d, 0.112, 0.098) for d in doigts], droite)
    # séparations des doigts, de la jointure jusqu'au bout replié
    for a, b in zip(doigts, doigts[1:]):
        m0 = ((a[0][0] + b[0][0]) / 2, (a[0][1] + b[0][1]) / 2)
        m1 = ((a[1][0] + b[1][0]) / 2, (a[1][1] + b[1][1]) / 2)
        m2 = ((a[2][0] + b[2][0]) / 2, (a[2][1] + b[2][1]) / 2)
        ligne([m0, m1, (m1[0] * 0.3 + m2[0] * 0.7, m1[1] * 0.3 + m2[1] * 0.7)], k=0.85)

    # pouce de la main de gauche : court et large, posé sur le dos de la main de droite, vu de dessus
    m = Main(t, (cx, cy), 0, H, gauche, pouce=1, w=w)
    from shapely import affinity
    m.silhouette = affinity.scale(affinity.translate(sil_gauche, -cx, -cy), 1 / H, 1 / H, origin=(0, 0))
    m.pouce(V(-0.36, -0.04), V(0.12, -0.22), 0.48, vue="dessus", dorsal=-1)


def avant_bras(t: Toile, pts, w0, w1, couleur, w, cadre):
    """Avant-bras coupé net par le bord d'une vignette (x0, y0, x1, y1) : pas de moignon arrondi."""
    from shapely.geometry import box
    x0, y0, x1, y1 = cadre
    c = catmull(pts, per_seg=10) if len(pts) > 2 else np.asarray(pts, float)
    c, s = resample(c, 1.5)
    tt = s / max(s[-1], 1e-9)
    r = (w0 + (w1 - w0) * tt) / 2
    d = [Point(*p).buffer(rr, 20) for p, rr in zip(c, r)]
    tube = unary_union([d[i].union(d[i + 1]).convex_hull for i in range(len(d) - 1)])
    dans = tube.intersection(box(x0, y0, x1, y1))
    if dans.is_empty:
        return
    if dans.geom_type != "Polygon":
        dans = max(dans.geoms, key=lambda g: g.area)
    ring = np.asarray(dans.exterior.coords)
    ring, _ = resample(ring, 1.2)
    ring = ring[:-1]
    t.masque(ring, lisse=False)
    t.aplat(ring, couleur, lisse=False)
    # contour sans les morceaux posés sur le bord du cadre
    m = 1.0
    garde = ~((np.abs(ring[:, 0] - x0) < m) | (np.abs(ring[:, 0] - x1) < m) | (np.abs(ring[:, 1] - y0) < m) | (np.abs(ring[:, 1] - y1) < m))
    if garde.all():
        t.contour(ring, w=w, lisse=False)
        return
    k = int(np.argmin(garde))
    morceau = []
    for i in np.roll(np.arange(len(ring)), -k):
        if garde[i]:
            morceau.append(ring[i])
        else:
            if len(morceau) > 4:
                t.trait(np.asarray(morceau), w=w, lisse=False)
            morceau = []
    if len(morceau) > 4:
        t.trait(np.asarray(morceau), w=w, lisse=False)


def cadre(t: Toile, x0, y0, x1, y1, w=1.3):
    """Bord fin d'une vignette, tracé au feutre."""
    t.contour([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], w=w, lisse=False, tremble=0.25)
