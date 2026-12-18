"""Moteur de dessin au feutre pour les illustrations du guide.

Trait d'encre presque noire à épaisseur variable, bouts arrondis, léger tremblé ;
un aplat pastel décalé par pièce ; pièces empilées de l'arrière vers l'avant :
chaque pièce masque ce qui est derrière elle (masque couleur papier), puis pose
son aplat décalé, puis son trait.

Tiré de scripts/doodle.py du skill illustrations-autonomes, réécrit pour gérer
la profondeur (un bras devant le buste cache le contour du buste).
"""
from __future__ import annotations

import math
import subprocess
from dataclasses import dataclass, field

import numpy as np
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

INK = "#141818"
PAPER = "#FFFFFF"

# Teintes du guide. Le rôle de chaque teinte est fixé une fois pour toutes.
PASTEL = {
    "gris": "#D5D8DC",      # neutre, avant, référence
    "ciel": "#B6D3F0",      # moi, le lecteur
    "peche": "#F6D2C2",     # l'autre partie, la tension
    "sauge": "#C1DECB",     # ce qui aide, l'accord
    "menthe": "#C8E6E2",    # méthode, étapes
    "lavande": "#D9D2EE",   # diriger, l'équipe
    "sable": "#EFE3C4",     # objets, décor, données neutres
    "jaune": "#F8E38A",     # un enfant, les proches
}
PASTEL_DARK = {
    "gris": "#3b4046",
    "ciel": "#2f4d72",
    "peche": "#6b3d2c",
    "sauge": "#2e5442",
    "menthe": "#2b5752",
    "lavande": "#463d68",
    "sable": "#5a4d2c",
    "jaune": "#6a5a12",
}


# ---------------------------------------------------------------- géométrie

def catmull(points, closed=False, per_seg=16):
    pts = [np.asarray(p, float) for p in points]
    if len(pts) < 3:
        return np.asarray(pts, float)
    ext = ([pts[-1]] + pts + [pts[0], pts[1]]) if closed else ([pts[0]] + pts + [pts[-1]])
    out = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for k in range(per_seg):
            t = k / per_seg
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    if not closed:
        out.append(ext[-2])
    return np.asarray(out)


def resample(pts, step):
    pts = np.asarray(pts, float)
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    s = np.concatenate([[0], np.cumsum(seg)])
    total = s[-1]
    if total < 1e-6:
        return np.repeat(pts[:1], 2, axis=0), np.array([0.0, 0.0])
    n = max(int(total / step), 2)
    si = np.linspace(0, total, n + 1)
    return np.stack([np.interp(si, s, pts[:, 0]), np.interp(si, s, pts[:, 1])], axis=1), si


def normals(pts):
    d = np.gradient(pts, axis=0)
    ln = np.linalg.norm(d, axis=1, keepdims=True)
    ln[ln < 1e-9] = 1e-9
    t = d / ln
    return np.stack([-t[:, 1], t[:, 0]], axis=1)


def ellipse(cx, cy, rx, ry, rot=0.0, a0=0.0, sweep=2 * math.pi, n=96):
    th = a0 + np.linspace(0, sweep, n, endpoint=sweep < 2 * math.pi - 1e-6)
    x, y = rx * np.cos(th), ry * np.sin(th)
    c, s = math.cos(rot), math.sin(rot)
    return np.stack([cx + c * x - s * y, cy + s * x + c * y], axis=1)


def tube(centre, w0, w1, per_seg=14):
    """Membre : contour fermé autour d'une ligne médiane, épaisseur de w0 à w1."""
    c = catmull(centre, per_seg=per_seg) if len(centre) > 2 else np.asarray(centre, float)
    c, s = resample(c, 0.8)
    n = normals(c)
    t = s / max(s[-1], 1e-9)
    w = (w0 + (w1 - w0) * t)[:, None] / 2
    left, right = c + n * w, c - n * w
    return left, right, c


def rot(v, a):
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


# ---------------------------------------------------------------- export compact

def chemin(pts, tolerance=0.18):
    """Contour en chemin SVG compact : points superflus retirés (Douglas-Peucker, écart de 0,18 px
    invisible à l'œil), une décimale, coordonnées relatives."""
    from shapely.geometry import LineString
    pts = np.asarray(pts, float)
    if len(pts) > 8:
        ferme = np.vstack([pts, pts[:1]])
        simple = np.asarray(LineString(ferme).simplify(tolerance, preserve_topology=False).coords)[:-1]
        if len(simple) >= 3:
            pts = simple
    q = np.round(pts, 1)
    out = [f"M{q[0][0]:g} {q[0][1]:g}"]
    rel = np.round(np.diff(q, axis=0), 1)
    out.append("l" + " ".join(f"{dx:g} {dy:g}" for dx, dy in rel))
    return "".join(out) + "z"


# ---------------------------------------------------------------- objets en 3D

def _image3d(data, cls, fill, classes, surech=2.2):
    """SVG d'un objet rendu en 3D. Pour le site (classes) : aplat de la teinte du thème, puis l'ombrage
    en gris posé en mode « produit » (la teinte suit le thème clair ou sombre). Pour un rendu fixe :
    image déjà teintée."""
    import base64

    import cv2
    A, t, om = data["A"], data["t"], data["ombrage"]
    h, w = om.shape[:2]
    # taille utile à l'écran : on réduit l'image à la résolution affichée (fois surech)
    ech = math.sqrt(abs(np.linalg.det(A)))
    k = min(1.0, ech * surech)
    nw, nh = max(2, int(round(w * k))), max(2, int(round(h * k)))
    im = cv2.resize(om, (nw, nh), interpolation=cv2.INTER_AREA) if k < 1 else om
    A2 = A * (w / nw)
    gris = 1 - (1 - im[:, :, 0].astype(float) / 255) * data.get("force", 1.0)
    alpha = im[:, :, 3]
    if classes:
        g8 = (gris * 255).astype(np.uint8)
        rgba = np.dstack([g8] * 3 + [alpha])
        fmt = ".webp"
        enc = cv2.imencode(fmt, rgba[:, :, [2, 1, 0, 3]], [cv2.IMWRITE_WEBP_QUALITY, 82])[1]
        mime = "image/webp"
    else:
        c = np.array([int(fill[1:3], 16), int(fill[3:5], 16), int(fill[5:7], 16)], float)
        rgb = np.clip(c[None, None, :] * gris[:, :, None], 0, 255).astype(np.uint8)
        enc = cv2.imencode(".png", np.dstack([rgb[:, :, ::-1], alpha]))[1]
        mime = "image/png"
    b64 = base64.b64encode(enc.tobytes()).decode()
    m = f"matrix({A2[0, 0]:.4f} {A2[1, 0]:.4f} {A2[0, 1]:.4f} {A2[1, 1]:.4f} {t[0]:.2f} {t[1]:.2f})"
    d = chemin(data["anneau"])
    fond = f'<path d="{d}" class="{cls}"/>' if classes else f'<path d="{d}" fill="{fill}"/>'
    style = ' class="ombrage3d"' if classes else ""
    return (f'<g>{fond}<image width="{nw}" height="{nh}" transform="{m}"{style} '
            f'href="data:{mime};base64,{b64}"/></g>')


def _image(data, classes, surech=2.0):
    """Rendu 3D posé tel quel : WebP pour le site, PNG pour un rendu fixe (vidéo, aperçu)."""
    import base64

    import cv2
    im = data["rgba"]
    h0, w0 = im.shape[:2]
    k = min(1.0, data["w"] * surech / w0)
    if k < 1:
        im = cv2.resize(im, (max(2, int(w0 * k)), max(2, int(h0 * k))), interpolation=cv2.INTER_AREA)
    if classes:
        enc = cv2.imencode(".webp", im, [cv2.IMWRITE_WEBP_QUALITY, 86])[1]
        mime = "image/webp"
    else:
        enc = cv2.imencode(".png", im)[1]
        mime = "image/png"
    b64 = base64.b64encode(enc.tobytes()).decode()
    return (f'<image x="{data["x"]:.1f}" y="{data["y"]:.1f}" width="{data["w"]:.1f}" height="{data["h"]:.1f}" '
            f'preserveAspectRatio="xMidYMid slice" href="data:{mime};base64,{b64}"/>')


# ---------------------------------------------------------------- toile

@dataclass
class Toile:
    w: float
    h: float
    seed: int = 7
    epaisseur: float = 3.2      # épaisseur du contour principal
    decalage: tuple = (3.0, 2.2)  # décalage de l'aplat
    couches: list = field(default_factory=list)

    def __post_init__(self):
        self.rng = np.random.default_rng(self.seed)

    # --- bruit
    def _bruit(self, s, ondes):
        out = np.zeros_like(s)
        for lam, amp in ondes:
            out += amp * np.sin(2 * math.pi * s / lam + self.rng.uniform(0, 2 * math.pi))
        return out

    # --- trait de feutre
    def _trait_poly(self, pts, w, tremble=0.35, effile=(0.62, 0.7)):
        pts, s = resample(pts, 0.6)
        if len(pts) < 2:
            return None
        n = normals(pts)
        L = s[-1]
        pts = pts + n * (self._bruit(s, [(52, 0.5), (21, 0.25), (9, 0.08)]) * tremble)[:, None]
        n = normals(pts)
        wp = w * (1 + self._bruit(s, [(70, 0.11), (27, 0.06)]))
        rampe = max(w * 2.2, 1e-3)
        a = np.clip(s / rampe, 0, 1)
        b = np.clip((L - s) / rampe, 0, 1)
        wp = wp * (effile[0] + (1 - effile[0]) * a) * (effile[1] + (1 - effile[1]) * b)
        left = pts + n * (wp[:, None] / 2)
        right = pts - n * (wp[:, None] / 2)
        poly = list(left)
        for c, r, ang in ((pts[-1], wp[-1] / 2, math.atan2(n[-1, 1], n[-1, 0]), ),):
            for k in range(1, 10):
                th = ang - math.pi * k / 10
                poly.append(c + r * np.array([math.cos(th), math.sin(th)]))
        poly += list(right[::-1])
        c, r, ang = pts[0], wp[0] / 2, math.atan2(-n[0, 1], -n[0, 0])
        for k in range(1, 10):
            th = ang - math.pi * k / 10
            poly.append(c + r * np.array([math.cos(th), math.sin(th)]))
        return np.asarray(poly)

    def trait(self, pts, w=None, lisse=True, tremble=0.35, effile=(0.62, 0.7)):
        """Trait ouvert."""
        w = self.trait_w(w)
        pts = catmull(pts) if (lisse and len(pts) > 2) else np.asarray(pts, float)
        poly = self._trait_poly(pts, w, tremble, effile)
        if poly is not None:
            self.couches.append(("encre", poly, INK))

    def trait_w(self, w):
        return self.epaisseur if w is None else w

    def contour(self, pts, w=None, depasse=0.05, lisse=True, tremble=0.35):
        """Contour fermé, tracé d'un seul geste avec un petit chevauchement au départ."""
        w = self.trait_w(w)
        dense = catmull(pts, closed=True) if lisse else np.vstack([pts, pts[:1]])
        n = len(dense)
        k = int(self.rng.integers(0, n))
        extra = max(int(n * depasse), 2)
        seq = np.concatenate([dense[k:], dense[:k], dense[k:k + extra] if k + extra <= n else dense[:extra]])
        poly = self._trait_poly(seq, w, tremble)
        if poly is not None:
            self.couches.append(("encre", poly, INK))

    def masque(self, pts, lisse=True):
        dense = catmull(pts, closed=True) if lisse else np.asarray(pts, float)
        self.couches.append(("papier", dense, PAPER))

    def aplat(self, pts, couleur, lisse=True, decalage=None):
        if couleur is None:
            return
        dx, dy = self.decalage if decalage is None else decalage
        dense = catmull(pts, closed=True) if lisse else np.asarray(pts, float)
        # coup de feutre rapide : légère déformation, décalé
        pts2 = dense + np.array([dx, dy])
        self.couches.append(("aplat", pts2, PASTEL.get(couleur, couleur)))
        return pts2, PASTEL.get(couleur, couleur)

    def image3d(self, ombrage, A, t, anneau, couleur, H=None, trait=None):
        """Objet rendu en 3D (main) : carte d'ombrage grise avec transparence (tableau h x l x 4),
        posée par l'application affine page = A @ pixel + t, sur un aplat de sa couleur (anneau en page)."""
        # petite taille : ombres adoucies pour garder la teinte lisible
        douceur = 1.0 if H is None else float(np.clip((H - 40) / 140, 0, 1))
        self.couches.append(("image3d", dict(ombrage=ombrage, A=np.asarray(A, float), t=np.asarray(t, float),
                                             anneau=np.asarray(anneau, float), force=0.45 + 0.55 * douceur),
                             PASTEL.get(couleur, couleur)))
        if trait:
            # fin contour tiré de la silhouette 3D, pour qu'une petite main se détache du corps
            self.contour(anneau, w=trait, lisse=False, tremble=0.0)

    def image(self, rgba, x, y, w, h):
        """Image en couleurs (rendu 3D d'une scène), posée dans le rectangle (x, y, w, h) de la page."""
        self.couches.append(("image", dict(rgba=rgba, x=x, y=y, w=w, h=h), PAPER))

    def piece(self, pts, couleur=None, w=None, lisse=True, masque=True, encre=True, fond=None):
        """Une pièce pleine : masque ce qui est derrière, aplat décalé, contour."""
        if masque:
            self.masque(pts, lisse)
            if fond:
                self.raccord(catmull(pts, closed=True) if lisse else np.asarray(pts, float), fond)
        f = self.aplat(pts, couleur, lisse)
        if encre:
            self.contour(pts, w=w, lisse=lisse)
        return f

    def raccord(self, shape, fond):
        """Repeint la couleur du corps sous un membre placé devant lui (pas de liseré blanc au départ)."""
        if not fond:
            return
        a = Polygon(shape).buffer(0)
        for poly, col in fond:
            inter = a.intersection(Polygon(poly).buffer(0))
            geoms = getattr(inter, "geoms", [inter])
            for g in geoms:
                if g.geom_type == "Polygon" and not g.is_empty:
                    g = g.buffer(0.7)
                    self.couches.append(("aplat", np.asarray(g.exterior.coords), col))

    def membre(self, centre, w0, w1, couleur=None, w=None, fond=None, ouvert=True, ouvert_fin=False):
        """Bras ou jambe : tube sans pli croisé au coude, racine ouverte (cachée sous le corps)."""
        c = catmull(centre, per_seg=18) if len(centre) > 2 else np.asarray(centre, float)
        c, s = resample(c, 1.6)
        t = s / max(s[-1], 1e-9)
        r = (w0 + (w1 - w0) * t) / 2
        disques = [Point(*p).buffer(rr, 24) for p, rr in zip(c, r)]
        tube_ = unary_union([disques[i].union(disques[i + 1]).convex_hull for i in range(len(disques) - 1)])
        tube_ = tube_.simplify(0.15)
        ring = np.asarray(tube_.exterior.coords)
        ring, _ = resample(ring, 1.5)   # densifier : les bords droits gardent leurs points
        ring = ring[:-1]
        self.masque(ring, lisse=False)
        self.raccord(ring, fond)
        f = self.aplat(ring, couleur, lisse=False)
        # contour ouvert : on retire ce qui touche la racine (et le bout si demandé)
        garde = np.linalg.norm(ring - c[0], axis=1) > r[0] * 1.08 if ouvert else np.ones(len(ring), bool)
        if ouvert_fin:
            garde &= np.linalg.norm(ring - c[-1], axis=1) > r[-1] * 1.08
        if garde.all():
            self.contour(ring, w=w, lisse=False)
        else:
            k = int(np.argmin(garde))  # premier point retiré
            ordre = np.roll(np.arange(len(ring)), -k)
            seq = [ring[i] for i in ordre if garde[i]]
            # découper en morceaux contigus
            morceaux, cur = [], []
            for i in ordre:
                if garde[i]:
                    cur.append(ring[i])
                elif cur:
                    morceaux.append(cur)
                    cur = []
            if cur:
                morceaux.append(cur)
            for m in morceaux:
                if len(m) > 3:
                    self.trait(np.asarray(m), w=w, lisse=False)
        return c, r, f

    # --- texte
    def texte(self, x, y, s, taille=14, poids=600, ancre="start", couleur=INK, police="Bricolage Grotesque, Atkinson Hyperlegible Next, sans-serif"):
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        self.couches.append(("texte", (x, y, s, taille, poids, ancre, police), couleur))

    # --- export
    def svg(self, titre="", desc="", theme="clair", classes=False):
        """Export SVG. theme : clair ou sombre (aperçu). classes : jetons CSS pour le site
        (encre, papier, aplat-<teinte>) au lieu des couleurs écrites en dur."""
        nom_de = {v.upper(): k for k, v in PASTEL.items()}
        sombre = theme == "sombre"
        papier = "#171B20" if sombre else PAPER

        def couleur(col):
            c = col.upper()
            if c == INK.upper():
                return ("encre", "#E4E9EE" if sombre else INK)
            if c in (PAPER.upper(), "#FFF"):
                return ("papier", papier)
            if c in nom_de:
                n = nom_de[c]
                return ("aplat-" + n, PASTEL_DARK[n] if sombre else PASTEL[n])
            return ("autre", col)

        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" '
               f'width="{self.w:.0f}" height="{self.h:.0f}" role="img">']
        if titre:
            out.append(f"<title>{titre}</title>")
        if desc:
            out.append(f"<desc>{desc}</desc>")
        if not classes:
            out.append(f'<rect width="{self.w}" height="{self.h}" fill="{papier}"/>')
        for kind, data, col in self.couches:
            cls, fill = couleur(col)
            attr = f'class="{cls}"' if classes else f'fill="{fill}"'
            if kind == "image3d":
                out.append(_image3d(data, cls, fill, classes))
                continue
            if kind == "image":
                out.append(_image(data, classes))
                continue
            if kind == "texte":
                x, y, s, taille, poids, ancre, police = data
                out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{police}" font-size="{taille}" '
                           f'font-weight="{poids}" text-anchor="{ancre}" {attr}>{s}</text>')
                continue
            d = chemin(data)
            out.append(f'<path d="{d}" {attr}/>')
        out.append("</svg>")
        return "\n".join(out)

    def save(self, chemin, largeur_px=None, titre="", desc="", theme="clair"):
        svg = self.svg(titre, desc, theme=theme)
        with open(chemin + ".svg", "w") as f:
            f.write(svg)
        if largeur_px:
            subprocess.run(["rsvg-convert", "-w", str(largeur_px), chemin + ".svg", "-o", chemin + ".png"], check=True)
        return chemin
