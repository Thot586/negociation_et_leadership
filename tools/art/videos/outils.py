"""Les outils communs des vidéos pas à pas : polices, toile, textes, formats, étapes, cartons, sous-titres, petits objets posés.

Les polices du site (Atkinson Hyperlegible Next, Bricolage Grotesque) sont converties depuis node_modules
dans ~/.fonts au premier lancement, pour que rsvg-convert les trouve. Les personnes et le décor peint : gouache.py.
"""
from __future__ import annotations

import math
import os
import subprocess
import sys
import tempfile
from dataclasses import dataclass

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(ICI)
RACINE = os.path.dirname(os.path.dirname(ART))
sys.path.insert(0, ART)

from feutre import INK, Toile, chemin, ellipse  # noqa: E402
from objets import CM  # noqa: E402

POLICE = "Atkinson Hyperlegible Next, Arial, sans-serif"
POLICE_TITRE = "Bricolage Grotesque, Arial, sans-serif"
FONTES = os.path.expanduser("~/.fonts")
FICHIER_TEXTE = os.path.join(FONTES, "AtkinsonNext-latin.ttf")
FICHIER_TITRE = os.path.join(FONTES, "Bricolage-latin.ttf")

PAPIER = "#FFFFFF"

# ====================================================================== polices


def polices():
    """Installe les polices du site pour fontconfig (rsvg-convert) et pour la mesure des textes."""
    if os.path.exists(FICHIER_TEXTE) and os.path.exists(FICHIER_TITRE):
        return
    os.makedirs(FONTES, exist_ok=True)
    nm = os.path.join(RACINE, "node_modules", "@fontsource-variable")
    sources = [
        (os.path.join(nm, "atkinson-hyperlegible-next", "files", "atkinson-hyperlegible-next-latin-wght-normal.woff2"), FICHIER_TEXTE, None),
        (os.path.join(nm, "bricolage-grotesque", "files", "bricolage-grotesque-latin-wght-normal.woff2"), FICHIER_TITRE, "Bricolage Grotesque"),
    ]
    # Le WOFF2 se décompresse avec brotli ; sans le module Python, le zlib de Node fait le travail.
    shim = tempfile.mkdtemp()
    with open(os.path.join(shim, "brotli.py"), "w") as f:
        f.write(
            "import subprocess, tempfile, os\n"
            "def decompress(data):\n"
            "    d = tempfile.mkdtemp(); a = os.path.join(d, 'i'); b = os.path.join(d, 'o')\n"
            "    open(a, 'wb').write(data)\n"
            "    subprocess.run(['node', '-e', \"const z=require('zlib'),f=require('fs');"
            "f.writeFileSync(process.argv[2], z.brotliDecompressSync(f.readFileSync(process.argv[1])))\", a, b], check=True)\n"
            "    return open(b, 'rb').read()\n")
    code = (
        "import sys\n"
        "from fontTools.ttLib import TTFont\n"
        "src, dst, nom = sys.argv[1], sys.argv[2], sys.argv[3]\n"
        "f = TTFont(src); f.flavor = None\n"
        "if nom:\n"
        "    for r in list(f['name'].names):\n"
        "        if r.nameID in (1, 4, 16, 21):\n"
        "            f['name'].setName(nom, r.nameID, r.platformID, r.platEncID, r.langID)\n"
        "        if r.nameID in (6, 20):\n"
        "            f['name'].setName(nom.replace(' ', ''), r.nameID, r.platformID, r.platEncID, r.langID)\n"
        "f.save(dst)\n")
    env = dict(os.environ)
    try:
        import brotli  # noqa: F401
    except ImportError:
        env["PYTHONPATH"] = shim + os.pathsep + env.get("PYTHONPATH", "")
    for src, dst, nom in sources:
        subprocess.run([sys.executable, "-c", code, src, dst, nom or ""], check=True, env=env)
    subprocess.run(["fc-cache", "-f"], check=True)


_FONTES = {}


def largeur(s, taille, poids=600, titre=False):
    """Largeur d'un texte en pixels, mesurée sur la police elle-même."""
    from PIL import ImageFont
    cle = (taille, poids, titre)
    f = _FONTES.get(cle)
    if f is None:
        f = ImageFont.truetype(FICHIER_TITRE if titre else FICHIER_TEXTE, size=int(round(taille * 4)))
        try:
            axes = f.get_variation_axes()
            vals = []
            for a in axes:
                nom = a.get("name")
                nom = nom.decode() if isinstance(nom, bytes) else nom
                vals.append(poids if nom and nom.lower().startswith("w") else a.get("default", 400))
            f.set_variation_by_axes(vals)
        except Exception:
            pass
        _FONTES[cle] = f
    return f.getlength(s) / 4


def fr(s):
    """Typographie française : apostrophe courbe, espaces insécables (fine avant ? et !)."""
    s = s.replace("'", "\u2019")
    for a, b in ((" ?", "\u202f?"), (" !", "\u202f!"), (" :", "\u00a0:"), ("« ", "«\u00a0"), (" »", "\u00a0»")):
        s = s.replace(a, b)
    for h in ("1 h 30", "20 h", "2 h", "3 h", "niveau B", "niveau C", "ch. 12", "chambre 12"):
        s = s.replace(h, h.replace(" ", "\u00a0"))
    return s


# ====================================================================== toile vidéo


class ToileV(Toile):
    """Toile au feutre avec export SVG en clair et éléments SVG bruts (fondu, opacité)."""

    def brut(self, s):
        self.couches.append(("brut", s, None))

    def svg_image(self):
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" '
               f'width="{self.w:.0f}" height="{self.h:.0f}">',
               f'<rect width="{self.w:.0f}" height="{self.h:.0f}" fill="{PAPIER}"/>']
        for kind, data, col in self.couches:
            if kind == "brut":
                out.append(data)
            elif kind == "texte":
                x, y, s, taille, poids, ancre, police = data
                out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{police}" font-size="{taille:.1f}" '
                           f'font-weight="{poids}" text-anchor="{ancre}" fill="{col}">{s}</text>')
            elif kind == "image3d":   # mains rendues en 3D : ombrage posé sur la teinte de la personne
                from feutre import _image3d
                out.append(_image3d(data, "autre", col, False))
            elif kind == "image":
                from feutre import _image
                out.append(_image(data, False))
            else:
                out.append(f'<path d="{chemin(data)}" fill="{col}"/>')
        out.append("</svg>")
        return "\n".join(out)


class graine_fixe:
    """Dessine avec une graine fixe : textes, barre d'étapes et cartons ne tremblent pas."""

    def __init__(self, t, g):
        self.t, self.g = t, g

    def __enter__(self):
        self.avant = self.t.rng
        self.t.rng = np.random.default_rng(self.g)

    def __exit__(self, *a):
        self.t.rng = self.avant


def V(*a):
    return np.array(a, float)


def texte(t, x, y, s, taille, poids=600, ancre="start", titre=False, couleur=INK):
    t.texte(x, y, fr(s), taille=taille, poids=poids, ancre=ancre, couleur=couleur, police=POLICE_TITRE if titre else POLICE)


def coupe(s, taille, largeur_max, poids=600, titre=False):
    """Lignes d'un texte : coupures écrites à la main avec « | », puis coupure automatique si besoin.
    Les espaces insécables de fr() gardent ensemble « 1 h 30 », « niveau C »."""
    lignes = []
    for morceau in fr(s).split("|"):
        mots = morceau.strip().split(" ")
        cur = ""
        for m in mots:
            essai = (cur + " " + m).strip()
            if cur and largeur(essai, taille, poids, titre) > largeur_max:
                lignes.append(cur)
                cur = m
            else:
                cur = essai
        if cur:
            lignes.append(cur)
    return lignes


def coupe_egale(s, taille, largeur_max, poids=600, titre=False):
    """Comme coupe(), avec des lignes de longueur voisine : jamais un mot seul sur la dernière ligne."""
    lignes = []
    for morceau in s.split("|"):
        une, l = coupe(morceau, taille, largeur_max, poids, titre), largeur_max
        while len(une) > 1 and l > 120:
            l -= 8
            essai = coupe(morceau, taille, l, poids, titre)
            if len(essai) > len(une) or max(largeur(x, taille, poids, titre) for x in essai) > l:
                break
            une = essai
        lignes += une
    return lignes


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def k(tau, a, b):
    """Progression adoucie de 0 à 1 entre les temps a et b."""
    return ease((tau - a) / max(b - a, 1e-6))


def mix(a, b, f):
    return a + (b - a) * f


class Rond(list):
    """Les points d'un rectangle à coins ronds. Ils ne se lissent pas : un lissage fait dépasser les côtés droits aux coins."""


def rond(rect, r):
    x0, y0, x1, y1 = rect
    pts = Rond()
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for i in range(13):
            a = math.radians(a0 + 7.5 * i)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


# ====================================================================== formats


@dataclass
class Format:
    nom: str
    W: int
    H: int
    barre: tuple        # zone de la barre d'étapes (y0, y1)
    scene: tuple        # zone de la scène (y0, y1)
    bande: tuple        # zone des sous-titres (y0, y1)
    st: float           # taille des sous-titres
    bt: float           # taille du texte des bulles
    sty: float          # milieu des sous-titres : au-dessus des commandes du lecteur, qui couvrent le bas de l'image


FORMATS = {
    "large": Format("large", 1280, 720, (0, 62), (62, 600), (600, 720), 33, 25, 638),
    "portrait": Format("portrait", 720, 1280, (0, 132), (132, 930), (930, 1280), 45, 34, 1060),
}


# ====================================================================== habillage


def coche(t, x, y, s, w):
    t.trait([(x - 0.5 * s, y), (x - 0.12 * s, y + 0.38 * s), (x + 0.55 * s, y - 0.45 * s)], w=w, lisse=False, tremble=0.05)


def sous_titre(t, fmt, s):
    y0, y1 = fmt.bande
    t.couches.append(("papier", np.array([(0, y0), (fmt.W, y0), (fmt.W, fmt.H), (0, fmt.H)]), PAPIER))
    if not s:
        return
    with graine_fixe(t, 31):
        ts = fmt.st
        if fmt.nom == "large":
            lignes = coupe_egale(s.replace("|", " "), ts, fmt.W - 120, 600)
        else:
            lignes = coupe_egale(s, ts, fmt.W - 56, 600)
        inter = ts * 1.28
        yb = fmt.sty - (len(lignes) - 1) * inter / 2 + ts * 0.36
        for i, l in enumerate(lignes):
            texte(t, fmt.W / 2, yb + i * inter, l, ts, 600, "middle")


def carton(t, fmt, num, titre_):
    y0, y1 = fmt.scene
    t.couches.append(("papier", np.array([(0, y0), (fmt.W, y0), (fmt.W, y1), (0, y1)]), PAPIER))
    with graine_fixe(t, 41):
        tt = 52 if fmt.nom == "large" else 50
        lignes = coupe_egale(titre_, tt, fmt.W * (0.8 if fmt.nom == "large" else 0.84), 800, titre=True)
        lt = largeur(fr(num), 26, 700) + 40
        yc = (y0 + y1) / 2 - (len(lignes) - 1) * tt * 0.6
        rect = (fmt.W / 2 - lt / 2, yc - 92, fmt.W / 2 + lt / 2, yc - 46)
        t.piece(rond(rect, 22), "ciel", w=2.2)
        texte(t, fmt.W / 2, yc - 60, num, 26, 700, "middle")
        for i, l in enumerate(lignes):
            texte(t, fmt.W / 2, yc + 10 + i * tt * 1.18, l, tt, 800, "middle", titre=True)


# ====================================================================== petits objets


def horloge(t, cx, cy, r, heure, w):
    h, m = heure
    t.piece(ellipse(cx, cy, r, r, n=40), "#FFFFFF", w=w)
    for q in range(12):
        a = q * math.pi / 6
        t.trait([(cx + 0.8 * r * math.sin(a), cy - 0.8 * r * math.cos(a)), (cx + 0.9 * r * math.sin(a), cy - 0.9 * r * math.cos(a))],
                w=w * 0.5, lisse=False, tremble=0.05)
    am = m / 60 * 2 * math.pi
    ah = ((h % 12) + m / 60) / 12 * 2 * math.pi
    t.trait([(cx, cy), (cx + 0.75 * r * math.sin(am), cy - 0.75 * r * math.cos(am))], w=w * 0.8, lisse=False, tremble=0.05)
    t.trait([(cx, cy), (cx + 0.5 * r * math.sin(ah), cy - 0.5 * r * math.cos(ah))], w=w * 1.1, lisse=False, tremble=0.05)


def feuille(t, x, yc, b, R, w, lignes=3):
    """Une feuille A4 (21 x 29,7 cm) posée à plat sur le plateau, centrée en x, avec quelques lignes écrites."""
    u = R * CM
    fl, fp = 21 * u, 29.7 * u * 0.15
    pts = [(x - fl / 2 + 1.5 * u, yc - fp * 0.55), (x + fl / 2 + 1.5 * u, yc - fp * 0.6), (x + fl / 2, yc + fp * 0.5), (x - fl / 2, yc + fp * 0.55)]
    t.piece(pts, "#FFFFFF", w=w * 0.6, lisse=False)
    for k in (-0.25, 0.05, 0.35)[:lignes]:
        t.trait([(x - fl * 0.32, yc + fp * k), (x + fl * 0.3, yc + fp * (k - 0.03))], w=w * 0.35, lisse=False, tremble=0.03)


def clavier(t, x0, x1, y, R, w):
    """Clavier posé à plat (44 x 14 cm), vu presque de face, avec ses rangées de touches."""
    u = R * CM
    h = 14 * u * 0.22 + 2 * u
    t.piece([V(x0 + 1.5 * u, y - h), V(x1 - 1.5 * u, y - h), V(x1, y), V(x0, y)], "gris", w=w * 0.55, lisse=False)
    for k in (0.35, 0.65):
        t.trait([V(x0 + 3 * u, y - h * k), V(x1 - 3 * u, y - h * k)], w=w * 0.3, lisse=False, tremble=0.02)
