"""Mains tirées d'un modèle 3D articulé, repassées au feutre.

Le modèle est la main générique de WebXR Input Profiles (licence MIT, voir modeles/LICENCE-main-droite.md) :
un maillage de 1 360 sommets, 25 articulations nommées comme dans la norme WebXR Hand Input.
On plie les articulations, on regarde la main par une caméra orthographique, puis on tire :
- la silhouette (contour extérieur et trous, par exemple entre pouce et index) ;
- les contours cachés à l'intérieur : là où une partie passe devant une autre (pouce devant les doigts,
  doigt devant la paume, deux doigts côte à côte), repérés entre deux pixels voisins
  dont les triangles n'ont aucun sommet commun ;
- des plis fins (paume, phalanges) et les ongles, placés sur la vraie surface.
Le résultat est donné dans le repère des mains de mains.py : origine au poignet, a vers les doigts,
b en travers, longueur de la main ouverte = 1.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
MODELE = ICI / "modeles" / "main-droite.glb"

DOIGTS = {
    "thumb": ["thumb-metacarpal", "thumb-phalanx-proximal", "thumb-phalanx-distal", "thumb-tip"],
    "index": ["index-finger-metacarpal", "index-finger-phalanx-proximal", "index-finger-phalanx-intermediate",
              "index-finger-phalanx-distal", "index-finger-tip"],
    "middle": ["middle-finger-metacarpal", "middle-finger-phalanx-proximal", "middle-finger-phalanx-intermediate",
               "middle-finger-phalanx-distal", "middle-finger-tip"],
    "ring": ["ring-finger-metacarpal", "ring-finger-phalanx-proximal", "ring-finger-phalanx-intermediate",
             "ring-finger-phalanx-distal", "ring-finger-tip"],
    "pinky": ["pinky-finger-metacarpal", "pinky-finger-phalanx-proximal", "pinky-finger-phalanx-intermediate",
              "pinky-finger-phalanx-distal", "pinky-finger-tip"],
}


def _quat_mat(q):
    x, y, z, w = q
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def rot(axe, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    x, y, z = np.asarray(axe, float) / np.linalg.norm(axe)
    return np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s],
                     [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s],
                     [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])


class Modele:
    def __init__(self, chemin=MODELE):
        from pygltflib import GLTF2
        g = GLTF2().load(str(chemin))
        blob = g.binary_blob()

        def acc(i, dtype, n):
            a = g.accessors[i]
            bv = g.bufferViews[a.bufferView]
            off = (bv.byteOffset or 0) + (a.byteOffset or 0)
            arr = np.frombuffer(blob, dtype=dtype, count=a.count * n, offset=off)
            return arr.reshape(a.count, n) if n > 1 else arr

        p = g.meshes[0].primitives[0]
        self.P = acc(p.attributes.POSITION, np.float32, 3).astype(float)
        self.J = acc(p.attributes.JOINTS_0, np.uint8, 4).astype(int)
        self.W = acc(p.attributes.WEIGHTS_0, np.float32, 4).astype(float)
        self.F = acc(p.indices, np.uint16, 1).astype(int).reshape(-1, 3)
        self.N = acc(p.attributes.NORMAL, np.float32, 3).astype(float)
        skin = g.skins[0]
        ibm = acc(skin.inverseBindMatrices, np.float32, 16).reshape(-1, 4, 4).transpose(0, 2, 1).astype(float)
        self.noms = [g.nodes[j].name for j in skin.joints]
        self.idx = {n: i for i, n in enumerate(self.noms)}
        self.IBM = ibm
        self.B = np.linalg.inv(ibm)          # matrices des articulations au repos (repère du modèle)
        # partie dominante de chaque sommet
        self.dominant = self.J[np.arange(len(self.J)), np.argmax(self.W, axis=1)]
        # bord du maillage (coupe du poignet)
        aretes = {}
        for f in self.F:
            for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
                k = (min(a, b), max(a, b))
                aretes[k] = aretes.get(k, 0) + 1
        self.bord = np.array([k for k, c in aretes.items() if c == 1])
        # capuchon plat au bout du poignet : retiré, l'avant-bras du personnage prend le relais
        T = self.P[self.F]
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        wy = self.B[self.idx["wrist"]][1, 3]
        cap = (T.mean(1)[:, 1] > wy) & (np.abs(n[:, 1]) > 0.9)
        self.F = self.F[~cap]

    def longueur(self):
        w = self.B[self.idx["wrist"]][:3, 3]
        m = self.B[self.idx["middle-finger-tip"]][:3, 3]
        return float(np.linalg.norm(m - w))

    def pose(self, plis):
        """plis : nom d'articulation -> matrice 3x3 de rotation locale (dans le repère de l'articulation).
        Renvoie les matrices posées de chaque articulation (repère du modèle)."""
        M = self.B.copy()
        for doigt, chaine in DOIGTS.items():
            parent = self.idx["wrist"]
            for nom in chaine:
                j = self.idx[nom]
                rel = np.linalg.inv(self.B[parent]) @ self.B[j]
                Mj = M[parent] @ rel
                if nom in plis:
                    R = np.eye(4)
                    R[:3, :3] = plis[nom]
                    Mj = Mj @ R
                M[j] = Mj
                parent = j
        return M

    def sommets(self, M, normales=False):
        S = M @ self.IBM
        P4 = np.c_[self.P, np.ones(len(self.P))]
        out = np.zeros((len(self.P), 3))
        nrm = np.zeros((len(self.P), 3))
        for k in range(4):
            Sk = S[self.J[:, k]]
            out += self.W[:, k:k + 1] * np.einsum("nij,nj->ni", Sk, P4)[:, :3]
            nrm += self.W[:, k:k + 1] * np.einsum("nij,nj->ni", Sk[:, :3, :3], self.N)
        if normales:
            return out, nrm / (np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12)
        return out


def souder(P, F, tol=1e-5):
    """Indices de sommets soudés par position (les coutures de texture dédoublent les sommets)."""
    cle = np.round(P / tol).astype(np.int64)
    _, inv = np.unique(cle, axis=0, return_inverse=True)
    return inv.ravel()[F]


def rasteriser(V2, Z, F, taille, marge=0.0):
    """V2 : sommets projetés (pixels), Z : profondeur (plus grand = plus près). Renvoie profondeur et triangle."""
    h, w = taille
    zb = np.full((h, w), -np.inf)
    tb = np.full((h, w), -1, int)
    bc = np.zeros((h, w, 2))
    for k, (i, j, l) in enumerate(F):
        a, b, c = V2[i], V2[j], V2[l]
        x0 = int(max(0, math.floor(min(a[0], b[0], c[0]))))
        x1 = int(min(w - 1, math.ceil(max(a[0], b[0], c[0]))))
        y0 = int(max(0, math.floor(min(a[1], b[1], c[1]))))
        y1 = int(min(h - 1, math.ceil(max(a[1], b[1], c[1]))))
        if x1 < x0 or y1 < y0:
            continue
        den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(den) < 1e-12:
            continue
        xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        l1 = ((b[1] - c[1]) * (xs - c[0]) + (c[0] - b[0]) * (ys - c[1])) / den
        l2 = ((c[1] - a[1]) * (xs - c[0]) + (a[0] - c[0]) * (ys - c[1])) / den
        l3 = 1 - l1 - l2
        dedans = (l1 >= -1e-9) & (l2 >= -1e-9) & (l3 >= -1e-9)
        if not dedans.any():
            continue
        z = l1 * Z[i] + l2 * Z[j] + l3 * Z[l]
        sub_z = zb[y0:y1 + 1, x0:x1 + 1]
        sub_t = tb[y0:y1 + 1, x0:x1 + 1]
        mieux = dedans & (z > sub_z)
        sub_z[mieux] = z[mieux]
        sub_t[mieux] = k
        sub_b = bc[y0:y1 + 1, x0:x1 + 1]
        sub_b[mieux, 0] = l1[mieux]
        sub_b[mieux, 1] = l2[mieux]
    return zb, tb, bc


def camera(lacet=0.0, tangage=0.0, roulis=0.0):
    """Rotation du repère du modèle vers celui de la vue : x à droite, y vers le bas, z vers l'œil."""
    return rot([0, 0, 1], roulis) @ rot([1, 0, 0], tangage) @ rot([0, 1, 0], lacet)


# ---------------------------------------------------------------- poses
FLEX = [1, 0, 0]      # axe local de flexion (le doigt se plie vers la paume pour un angle positif)
ECART = [0, 1, 0]     # axe local d'écartement


def flex(deg):
    return rot(FLEX, -deg)


def articulation(flexion=0.0, ecart=0.0, torsion=0.0):
    return rot([0, 0, 1], torsion) @ rot(ECART, ecart) @ flex(flexion)


def plis_doigts(**doigts):
    """doigts : nom -> (mcp, pip, dip[, ecart]) en degrés ; pouce : (cmc_flex, cmc_ecart, cmc_torsion, mcp, ip)."""
    plis = {}
    for nom, v in doigts.items():
        if nom == "thumb":
            cf, ce, ct, mcp, ip = v
            plis["thumb-metacarpal"] = articulation(cf, ce, ct)
            plis["thumb-phalanx-proximal"] = flex(mcp)
            plis["thumb-phalanx-distal"] = flex(ip)
            continue
        ch = DOIGTS[nom]
        mcp, pip, dip = v[:3]
        e = v[3] if len(v) > 3 else 0.0
        plis[ch[1]] = articulation(mcp, e)
        plis[ch[2]] = flex(pip)
        plis[ch[3]] = flex(dip)
    return plis


# ---------------------------------------------------------------- traits
def _tracer(sq):
    """Squelette (booléen) -> liste de polylignes (pixels x, y), en suivant les chemins entre bouts et nœuds."""
    H, W = sq.shape
    pts = set(zip(*np.nonzero(sq)))
    vois = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

    def nb(p):
        return [(p[0] + a, p[1] + b) for a, b in vois if (p[0] + a, p[1] + b) in pts]

    deg = {p: len(nb(p)) for p in pts}
    vus = set()
    lignes = []

    def marcher(a, b):
        chemin = [a, b]
        vus.add((a, b)); vus.add((b, a))
        prev, cur = a, b
        while deg.get(cur, 0) == 2:
            suiv = [q for q in nb(cur) if q != prev and (cur, q) not in vus]
            if not suiv:
                break
            q = suiv[0]
            vus.add((cur, q)); vus.add((q, cur))
            chemin.append(q)
            prev, cur = cur, q
        return chemin

    for p in pts:
        if deg[p] != 2:
            for q in nb(p):
                if (p, q) not in vus:
                    lignes.append(marcher(p, q))
    # boucles fermées restantes
    for p in pts:
        if deg[p] == 2:
            for q in nb(p):
                if (p, q) not in vus:
                    c = marcher(p, q)
                    lignes.append(c)
    return [np.array([[x, y] for y, x in c], float) for c in lignes if len(c) > 1]


def _lisser(c, k=3):
    if len(c) < 2 * k + 1:
        return c
    pad = np.r_[np.repeat(c[:1], k, 0), c, np.repeat(c[-1:], k, 0)]
    noyau = np.ones(2 * k + 1) / (2 * k + 1)
    return np.c_[np.convolve(pad[:, 0], noyau, "valid"), np.convolve(pad[:, 1], noyau, "valid")]


def _dp(c, eps):
    import cv2
    if len(c) < 3:
        return c
    return cv2.approxPolyDP(c.astype(np.float32).reshape(-1, 1, 2), eps, False).reshape(-1, 2).astype(float)


class Rendu:
    """Une main posée, vue par une caméra ; traits tirés en pixels puis ramenés au repère de la main."""

    def __init__(self, modele: Modele, plis, R, echelle=1100, pouce_ref="thumb-phalanx-proximal"):
        import cv2
        m = modele
        self.m = m
        base = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], float)   # vue de dos, doigts vers le haut
        Rv = R @ base
        M = m.pose(plis)
        P, N = m.sommets(M, normales=True)
        P, N = P @ Rv.T, N @ Rv.T
        self.N = N
        L = m.longueur()
        s = echelle / L
        xy = P[:, :2] * s
        decal = xy.min(0) - 30
        xy -= decal
        self.xy, self.z, self.s, self.decal, self.Rv, self.M = xy, P[:, 2], s, decal, Rv, M
        h, w = int(xy[:, 1].max() + 30), int(xy[:, 0].max() + 30)
        self.zb, self.tb, self.bc = rasteriser(xy, P[:, 2], m.F, (h, w))
        self.taille = (h, w)
        # repère de la main : origine au poignet, a vers la jointure du majeur, b vers le pouce
        def proj(nom):
            p = M[m.idx[nom]][:3, 3] @ Rv.T
            return p[:2] * s - decal
        o = proj("wrist")
        u = proj("middle-finger-phalanx-proximal") - o
        u /= np.linalg.norm(u)
        v = np.array([-u[1], u[0]])
        if (proj(pouce_ref) - o) @ v < 0:
            v = -v
        self.o, self.u, self.v = o, u, v
        self.proj = proj

    def repere(self, c):
        """Pixels -> repère de la main (unités : longueur de la main ouverte)."""
        d = np.asarray(c, float) - self.o
        return np.c_[d @ self.u, d @ self.v] / self.echelle_px

    @property
    def echelle_px(self):
        return self.s * self.m.longueur()

    def traits(self, plis_fins=True):
        import cv2
        from skimage.morphology import skeletonize
        m = self.m
        tb = self.tb
        dedans = tb >= 0
        # 1. silhouette, avec les trous (entre pouce et index par exemple)
        cs, hier = cv2.findContours(dedans.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        sil = []
        for c, hh in zip(cs, hier[0]):
            c = c.reshape(-1, 2).astype(float)
            if len(c) < 12 or abs(cv2.contourArea(c.astype(np.float32))) < 60:
                continue
            sil.append((_lisser(c, 3), hh[3] >= 0))
        # 2. contours intérieurs : voisins dont les triangles n'ont aucun sommet commun
        FW = souder(m.P, m.F)
        par_sommet = {}
        for k, f in enumerate(FW):
            for v in f:
                par_sommet.setdefault(v, []).append(k)
        proches = set()
        for lst in par_sommet.values():
            for i in lst:
                for j in lst:
                    proches.add(i * 100000 + j)
        bord = np.zeros_like(dedans)
        for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
            a = tb[max(0, -dy):tb.shape[0] - max(0, dy), max(0, -dx):tb.shape[1] - max(0, dx)]
            b = tb[max(0, dy):, max(0, dx):][:a.shape[0], :a.shape[1]] if dx >= 0 else tb[dy:, :tb.shape[1] + dx][:a.shape[0], :a.shape[1]]
            if dx < 0:
                a = tb[:tb.shape[0] - dy, -dx:]
                b = tb[dy:, :tb.shape[1] + dx]
            diff = (a >= 0) & (b >= 0) & (a != b)
            ys, xs = np.nonzero(diff)
            cle = a[ys, xs] * 100000 + b[ys, xs]
            loin = np.array([c not in proches for c in cle], bool) if len(cle) else np.zeros(0, bool)
            ys, xs = ys[loin], xs[loin]
            oy, ox = max(0, -dy), max(0, -dx)
            # on marque le pixel le plus loin des deux : le trait reste sur le bord de la partie de devant
            za = self.zb[ys + oy, xs + ox]
            zbb = self.zb[ys + oy + dy, xs + ox + dx]
            loin_a = za < zbb
            bord[(ys + oy)[loin_a], (xs + ox)[loin_a]] = True
            bord[(ys + oy + dy)[~loin_a], (xs + ox + dx)[~loin_a]] = True
        # contours lisses (méthode de Hertzmann et Zorin) : là où la normale interpolée devient rasante,
        # dans chaque triangle ; on ne garde que les morceaux visibles (test de profondeur)
        g = self.N[:, 2]
        tol = 0.0016 * self.s
        h, w = dedans.shape
        for f in m.F:
            gv = g[f]
            if (gv > 0).all() or (gv < 0).all():
                continue
            pts = []
            for a, b in ((0, 1), (1, 2), (2, 0)):
                ga, gb = gv[a], gv[b]
                if (ga > 0) != (gb > 0):
                    t_ = ga / (ga - gb)
                    pa = np.r_[self.xy[f[a]], self.z[f[a]] * self.s]
                    pb = np.r_[self.xy[f[b]], self.z[f[b]] * self.s]
                    pts.append(pa + (pb - pa) * t_)
            if len(pts) != 2:
                continue
            p0, p1 = pts
            n_ = int(max(2, np.linalg.norm(p1[:2] - p0[:2]) + 1))
            for t_ in np.linspace(0, 1, n_):
                q = p0 + (p1 - p0) * t_
                x, y = int(q[0]), int(q[1])
                if 0 <= x < w and 0 <= y < h and dedans[y, x] and q[2] >= self.zb[y, x] * self.s - tol:
                    bord[y, x] = True
        bord = cv2.dilate(bord.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        bord &= dedans
        # on ne garde pas ce qui longe la silhouette (déjà tracée)
        sil_px = np.zeros_like(dedans, np.uint8)
        for c, _ in sil:
            cv2.polylines(sil_px, [c.astype(np.int32).reshape(-1, 1, 2)], True, 1, 7)
        bord &= sil_px == 0
        sq = skeletonize(bord)
        inter = [_lisser(c, 3) for c in _tracer(sq)]
        inter = [c for c in inter if np.linalg.norm(np.diff(c, axis=0), axis=1).sum() > self.echelle_px * 0.03]
        return sil, inter


    def ombres(self, lumiere=(-0.55, -0.7, 0.45), seuil=0.12, contact=0.012):
        """Ombre propre (la face qui tourne le dos à la lumière) et ombre de contact (sous un doigt posé),
        en un seul ton, lissé comme un coup de feutre. Renvoie des anneaux en pixels."""
        import cv2
        m = self.m
        dedans = self.tb >= 0
        L = np.asarray(lumiere, float)
        L /= np.linalg.norm(L)
        ys, xs = np.nonzero(dedans)
        f = m.F[self.tb[ys, xs]]
        b1, b2 = self.bc[ys, xs, 0], self.bc[ys, xs, 1]
        n = self.N[f[:, 0]] * b1[:, None] + self.N[f[:, 1]] * b2[:, None] + self.N[f[:, 2]] * (1 - b1 - b2)[:, None]
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        lum = np.full(dedans.shape, 1.0)
        lum[ys, xs] = n @ L
        ombre = dedans & (lum < seuil)
        # contact : un pixel nettement derrière ses voisins proches est dans l'ombre de ce qui passe devant
        z = np.where(dedans, self.zb * self.s, -1e9).astype(np.float32)
        r = max(3, int(self.echelle_px * 0.035))
        haut = cv2.dilate(z, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
        ombre |= dedans & ((haut - z) > contact * self.echelle_px) & ((haut - z) < 0.2 * self.echelle_px)
        # lisser : formes souples, sans miettes
        k = max(3, int(self.echelle_px * 0.012)) | 1
        o = cv2.GaussianBlur(ombre.astype(np.float32), (k * 2 + 1, k * 2 + 1), 0) > 0.5
        o &= dedans
        cs, _ = cv2.findContours(o.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        aire_min = (self.echelle_px * 0.03) ** 2
        return [_lisser(c.reshape(-1, 2).astype(float), 4) for c in cs if cv2.contourArea(c) > aire_min]


# ---------------------------------------------------------------- rendu 3D (Blender)
def rendre_blender(r: "Rendu", chemin_png, echantillons=48, subdiv=2, lumiere=(4.2, 1.1, 0.3), cacher=None):
    """Rend la main posée avec Blender (Cycles, processeur) sur la même grille de pixels que r :
    maillage lissé (subdivision), matière blanche mate, lumière douce venue d'en haut à gauche.
    Le résultat est une carte d'ombrage en gris (1 = pleine lumière) avec transparence,
    qu'on multiplie ensuite par la teinte pastel du personnage."""
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = echantillons
    sc.cycles.use_denoising = True
    sc.view_settings.view_transform = "Standard"
    sc.render.film_transparent = True
    h, w = r.taille
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.resolution_percentage = 100
    # géométrie en pixels : x à droite, y vers le haut (Blender), z vers l'œil
    m = r.m
    V3 = np.c_[r.xy[:, 0], h - r.xy[:, 1], r.z * r.s]
    FW = souder(m.P, m.F)
    # sommets soudés pour un maillage fermé et lisse
    idx, inv = np.unique(FW.ravel(), return_inverse=True)
    pos = np.zeros((len(idx), 3))
    pos[inv] = V3[m.F.ravel()]
    faces = inv.reshape(-1, 3)
    me = bpy.data.meshes.new("main")
    me.from_pydata(pos.tolist(), [], faces.tolist())
    me.update()
    ob = bpy.data.objects.new("main", me)
    sc.collection.objects.link(ob)
    for p in me.polygons:
        p.use_smooth = True
    if subdiv:
        mod = ob.modifiers.new("lisse", "SUBSURF")
        mod.levels = subdiv
        mod.render_levels = subdiv
    mat = bpy.data.materials.new("peau")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.82, 0.82, 0.82, 1)
    bsdf.inputs["Roughness"].default_value = 0.75
    me.materials.append(mat)
    # caméra orthographique alignée sur la grille
    cam = bpy.data.cameras.new("cam")
    cam.type = "ORTHO"
    cam.ortho_scale = max(w, h)
    cam.clip_start, cam.clip_end = 1, 1e5
    co = bpy.data.objects.new("cam", cam)
    sc.collection.objects.link(co)
    co.location = (w / 2, h / 2, float(V3[:, 2].max()) + 2000)
    sc.camera = co
    # lumières : principale en haut à gauche devant, douce ; contre-jour léger ; ciel gris
    def soleil(nom, direction, force, angle=0.35):
        import mathutils
        l = bpy.data.lights.new(nom, "SUN")
        l.energy = force
        l.angle = angle
        lo = bpy.data.objects.new(nom, l)
        sc.collection.objects.link(lo)
        d = mathutils.Vector(direction).normalized()
        lo.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    soleil("cle", (-0.55, 0.7, 0.6), lumiere[0])        # vers la lumière : en haut à gauche, devant
    soleil("contre", (0.7, -0.2, -0.4), lumiere[1], 0.6)
    monde = bpy.data.worlds.new("monde")
    monde.use_nodes = True
    monde.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
    monde.node_tree.nodes["Background"].inputs[1].default_value = lumiere[2]
    sc.world = monde
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.render.filepath = str(chemin_png)
    if cacher is not None:
        # même scène, un second objet caché à l'œil mais présent : il masque et porte ombre
        V2_, F2_ = cacher
        me2 = bpy.data.meshes.new("autre")
        me2.from_pydata(V2_.tolist(), [], F2_.tolist())
        me2.update()
        ob2 = bpy.data.objects.new("autre", me2)
        sc.collection.objects.link(ob2)
        for p in me2.polygons:
            p.use_smooth = True
        if subdiv:
            mo2 = ob2.modifiers.new("lisse", "SUBSURF")
            mo2.levels = subdiv
            mo2.render_levels = subdiv
        trou = bpy.data.materials.new("trou")
        trou.use_nodes = True
        nt = trou.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        hold = nt.nodes.new("ShaderNodeHoldout")
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(hold.outputs[0], out.inputs[0])
        me2.materials.append(trou)
    bpy.ops.render.render(write_still=True)
    return chemin_png


# ---------------------------------------------------------------- poses retenues et fabrication
OUVERTE = dict(index=(5, 6, 3, -8), middle=(4, 6, 3), ring=(6, 7, 3, 6), pinky=(8, 8, 4, 12), thumb=(0, -10, 0, 5, 5))
POSES = {
    # nom : (plis, caméra en degrés autour de l'axe vertical, côté positif de b)
    "poing": (dict(index=(85, 108, 72), middle=(88, 110, 72), ring=(90, 110, 72), pinky=(92, 110, 72),
                   thumb=(50, 25, 0, 50, 30)), 170, "pouce"),
    "montre": (dict(index=(4, 6, 2), middle=(88, 108, 70), ring=(90, 110, 70), pinky=(92, 110, 70),
                    thumb=(60, 30, -10, 40, 30)), 60, "dos"),
    "detendue": (dict(index=(22, 32, 12, -4), middle=(24, 34, 13), ring=(26, 36, 14, 3), pinky=(28, 38, 15, 6),
                      thumb=(40, -10, 0, 20, 20)), 75, "pouce"),
    "paume": (OUVERTE, 180, "pouce"),
    "dos": (OUVERTE, 0, "pouce"),
}
DOSSIER = ICI / "mains3d"


def fabriquer(noms=None, echelle=520, echantillons=64):
    """Rend chaque pose avec Blender et range, pour chacune, une carte d'ombrage (PNG gris + transparence)
    et son repère (JSON) dans mains3d/."""
    import cv2
    DOSSIER.mkdir(exist_ok=True)
    m = Modele()
    for nom in noms or POSES:
        plis, lacet, cote = POSES[nom]
        r = Rendu(m, plis_doigts(**plis), rot([0, 1, 0], lacet), echelle=echelle)
        if cote == "dos":   # b positif du côté du dos de la main
            d = r.M[m.idx["wrist"]][:3, 1] @ r.Rv.T
            d2 = d[:2] / (np.linalg.norm(d[:2]) + 1e-12)
            if d2 @ r.v < 0:
                r.v = -r.v
        brut = DOSSIER / f"{nom}.brut.png"
        rendre_blender(r, brut, echantillons=echantillons)
        im = cv2.imread(str(brut), cv2.IMREAD_UNCHANGED).astype(float) / 255
        brut.unlink()
        a = im[:, :, 3]
        g = im[:, :, :3].mean(2)
        g = np.clip(g / np.percentile(g[a > 0.9], 96), 0, 1) ** 1.25
        # le poignet s'arrête un peu avant l'articulation : l'avant-bras du personnage prend le relais
        hh, ww = a.shape
        ys, xs = np.mgrid[0:hh, 0:ww]
        aa = ((xs - r.o[0]) * r.u[0] + (ys - r.o[1]) * r.u[1]) / r.echelle_px
        a = a * np.clip((aa + 0.012) / 0.012, 0, 1)
        # recadrage
        yy, xx = np.nonzero(a > 0.01)
        y0, y1, x0, x1 = max(0, yy.min() - 2), yy.max() + 3, max(0, xx.min() - 2), xx.max() + 3
        g, a = g[y0:y1, x0:x1], a[y0:y1, x0:x1]
        png = np.dstack([(g * 255).astype(np.uint8)] * 3 + [(a * 255).astype(np.uint8)])
        cv2.imwrite(str(DOSSIER / f"{nom}.png"), png)
        # silhouette (pour l'aplat de couleur sous l'ombrage)
        cs, _ = cv2.findContours((a > 0.5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        c = max(cs, key=cv2.contourArea).reshape(-1, 2).astype(float)
        c = _dp(_lisser(c, 2), 0.6)
        meta = dict(origine=(r.o - [x0, y0]).tolist(), u=r.u.tolist(), v=r.v.tolist(), echelle=r.echelle_px,
                    taille=[int(x1 - x0), int(y1 - y0)], silhouette=np.round(c, 1).tolist())
        (DOSSIER / f"{nom}.json").write_text(json.dumps(meta))
        print(nom, png.shape)


# ---------------------------------------------------------------- poignée de main
def _soude_blender(m, xy, z, s, h):
    V3 = np.c_[xy[:, 0], h - xy[:, 1], z * s]
    FW = souder(m.P, m.F)
    idx, inv = np.unique(FW.ravel(), return_inverse=True)
    pos = np.zeros((len(idx), 3))
    pos[inv] = V3[m.F.ravel()]
    return pos, inv.reshape(-1, 3)


SERRE = dict(index=(38, 55, 25, -2), middle=(40, 58, 26), ring=(42, 60, 27, 2), pinky=(44, 62, 28, 4),
             thumb=(10, 0, 0, 15, 10))


def poignee_3d(plis=SERRE, incl=18.0, ecart_z=0.028, decal_y=0.0, decal_x=0.4, echelle=520, echantillons=64, voir=None):
    """Deux mains droites qui se serrent, vues de côté. Main A (à gauche, devant) : on voit son dos,
    doigts vers la droite et un peu vers le bas ; main B (à droite, derrière) : paume tournée vers nous,
    contre la paume de A. Chaque main est rendue à part, l'autre restant présente pour masquer et faire ombre."""
    import cv2
    from types import SimpleNamespace
    m = Modele()
    L = m.longueur()
    M = m.pose(plis_doigts(**plis))
    P = m.sommets(M)
    base = np.array([[0, -1, 0], [0, 0, -1], [1, 0, 0]], float)   # modèle -> monde : doigts +X, pouce +Y, dos +Z
    # centre de la paume : entre poignet et jointure du majeur ; surface de la paume : côté -x du modèle
    w_ = M[m.idx["wrist"]][:3, 3]
    k_ = M[m.idx["middle-finger-phalanx-proximal"]][:3, 3]
    centre = (w_ + k_) / 2
    pres = np.linalg.norm(P - centre, axis=1) < 0.03
    centre_paume = centre.copy()
    centre_paume[0] = P[pres, 0].min()
    def place(R, t):
        return (P - centre_paume) @ (R @ base).T + t, ((np.c_[w_] .T - centre_paume) @ (R @ base).T + t)[0]
    RA = rot([0, 0, 1], -incl)
    RB = rot([0, 0, 1], incl) @ rot([0, 1, 0], 180)
    PA, poignetA = place(RA, np.array([0, 0, 0.0]))
    PB, poignetB = place(RB, np.array([decal_x * L, decal_y * L, -ecart_z]))
    s = echelle / L
    def px(Q):
        return np.c_[Q[:, 0] * s, -Q[:, 1] * s]
    tout = np.r_[px(PA), px(PB)]
    decal = tout.min(0) - 30
    h, w = (tout.max(0) - decal + 30).astype(int)[::-1]
    sorties = {}
    for nom, Pv, Po, poignet in (("A", PA, PB, poignetA), ("B", PB, PA, poignetB)):
        xy = px(Pv) - decal
        xo = px(Po) - decal
        r = SimpleNamespace(m=m, xy=xy, z=Pv[:, 2], s=s, taille=(h, w))
        cache = _soude_blender(m, xo, Po[:, 2], s, h)
        brut = Path(voir or "/tmp") / f"poignee-{nom}.brut.png"
        rendre_blender(r, brut, echantillons=echantillons, cacher=cache)
        im = cv2.imread(str(brut), cv2.IMREAD_UNCHANGED).astype(float) / 255
        sorties[nom] = (im, (np.r_[poignet[0], -poignet[1]] * s - decal))
    # même normalisation pour les deux mains
    ref = max(np.percentile(im[:, :, :3].mean(2)[im[:, :, 3] > 0.9], 96) for im, _ in sorties.values())
    origine = (np.array([0.0, 0.0]) - decal)   # centre de la paume de A
    meta = dict(origine=origine.tolist(), echelle=s * L, mains={})
    DOSSIER.mkdir(exist_ok=True)
    for nom, (im, poignet) in sorties.items():
        a = im[:, :, 3]
        g = np.clip(im[:, :, :3].mean(2) / ref, 0, 1) ** 1.25
        # coupe au poignet, en fondu, perpendiculaire à l'avant-bras
        dirx = (origine - poignet)
        dirx /= np.linalg.norm(dirx)
        ys, xs = np.mgrid[0:h, 0:w]
        aa = ((xs - poignet[0]) * dirx[0] + (ys - poignet[1]) * dirx[1]) / (s * L)
        a = a * np.clip((aa + 0.012) / 0.012, 0, 1)
        png = np.dstack([(g * 255).astype(np.uint8)] * 3 + [(a * 255).astype(np.uint8)])
        cv2.imwrite(str(DOSSIER / f"poignee-{nom}.png"), png)
        cs, _ = cv2.findContours((a > 0.5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        c = max(cs, key=cv2.contourArea).reshape(-1, 2).astype(float)
        c = _dp(_lisser(c, 2), 0.6)
        meta["mains"][nom] = dict(poignet=poignet.tolist(), silhouette=np.round(c, 1).tolist())
    meta["taille"] = [int(w), int(h)]
    (DOSSIER / "poignee.json").write_text(json.dumps(meta))
    return meta
