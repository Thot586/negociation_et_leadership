"""Vidéo pas à pas de la fiche 3 « Écouter et vérifier » : cas fictif « Une nuit chargée ».

Scénario : tools/art/videos/ecouter_verifier.md.

Fabrication image par image, sans navigateur :
- chaque image est une Toile au feutre (tools/art), exportée en SVG puis rendue en PNG par rsvg-convert ;
- 12 images par seconde ; le trait tremble un peu d'une image à l'autre (graine qui change toutes les
  2 images, sur un cycle de 3) ; une image déjà rendue n'est jamais refaite : une pose tenue réutilise
  ses 3 variantes ;
- encodage H.264 (ffmpeg, preset veryfast), MP4 et affiche JPEG, en 16:9 (1280 x 720) et en hauteur
  pour téléphone (720 x 1280, recomposée, pas recadrée).

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/ecouter_verifier.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/ecouter_verifier.py --format large   # un seul format
  python3 tools/art/videos/ecouter_verifier.py --images 5,24.5   # images fixes à ces secondes, sans vidéo

Les polices du site (Atkinson Hyperlegible Next, Bricolage Grotesque) sont converties depuis node_modules
dans ~/.fonts au premier lancement, pour que rsvg-convert les trouve.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass

import numpy as np
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

ICI = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(ICI)
RACINE = os.path.dirname(os.path.dirname(ART))
sys.path.insert(0, ART)

from feutre import INK, PASTEL, Toile, catmull, chemin, ellipse, resample  # noqa: E402
from mains import Main, _capsule, avant_bras  # noqa: E402
from personnage import Bras, Jambe, Personnage, Pose, miroir  # noqa: E402

FPS = 12
CACHE = os.path.join(tempfile.gettempdir(), "video-ecouter-verifier")
SORTIE = os.path.join(RACINE, "public", "videos")
NOM = "ecouter-verifier"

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


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def k(tau, a, b):
    """Progression adoucie de 0 à 1 entre les temps a et b."""
    return ease((tau - a) / max(b - a, 1e-6))


def mix(a, b, f):
    return a + (b - a) * f


def rond(rect, r):
    x0, y0, x1, y1 = rect
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for i in range(7):
            a = math.radians(a0 + 15 * i)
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


@dataclass
class Camera:
    """Monde en centimètres : x vers la droite, hauteur au-dessus du sol. 1 cm = 0,04 R."""
    ox: float
    sol: float
    u: float

    def X(self, x):
        return self.ox + x * self.u

    def Y(self, h):
        return self.sol - h * self.u

    def P(self, x, h):
        return V(self.X(x), self.Y(h))

    @property
    def R(self):
        return self.u / 0.04


def trait_de(R):
    """Épaisseur du contour selon la taille : elle grandit moins vite que le dessin."""
    return 1.15 + 0.045 * R


# Positions du décor et des personnes dans le couloir, en cm, par format (recomposition, pas recadrage).
# La porte de la chambre 12 est derrière Sacha ; Camille part vers la gauche, loin de cette porte.
MONDE = {
    "large": dict(tableau=(20, 120), comptoir=(175, 405), porte=548, horloge=(735, 226),
                  camille_avant=150, camille_apres=345, sacha=500),
    "portrait": dict(tableau=None, comptoir=(-60, 130), porte=285, horloge=(397, 236),
                     camille_avant=95, camille_apres=175, sacha=290),
}

# Caméras : plan large et plan rapproché.
CAMERAS = {
    ("large", "large"): Camera(ox=0, sol=590, u=40 * 0.04),
    ("large", "large_porte"): Camera(ox=0, sol=590, u=40 * 0.04),
    ("large", "rapproche"): Camera(ox=430 - 345 * 2.48, sol=425 + 5.05 * 62, u=62 * 0.04),
    ("portrait", "large"): Camera(ox=-80, sol=912, u=62 * 0.04),
    # en hauteur, un 2e plan large, côté porte : Sacha, la porte 12 et sa plaque, l'horloge
    ("portrait", "large_porte"): Camera(ox=-130 * 2.4, sol=912, u=60 * 0.04),
    ("portrait", "rapproche"): Camera(ox=-330, sol=700 + 5.05 * 72, u=72 * 0.04),
}

# ====================================================================== décor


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


def tableau_liege(t, cam, x0, x1, w):
    """Tableau d'affichage en liège (cadre, liège, feuilles punaisées) : 120 à 180 cm du sol.
    Les feuilles ne portent aucun texte lisible."""
    P = cam.P
    wf = w * 0.65
    t.piece([P(x0, 118), P(x0, 182), P(x1, 182), P(x1, 118)], "gris", w=w * 0.9, lisse=False)
    t.piece([P(x0 + 3, 121), P(x0 + 3, 179), P(x1 - 3, 179), P(x1 - 3, 121)], "sable", w=wf * 0.8, lisse=False)
    feuilles = [(x0 + 9, 172, 21, 29.7, -3), (x0 + 36, 170, 21, 29.7, 2), (x0 + 64, 168, 29.7, 21, -1), (x0 + 30, 136, 14.8, 10.5, 4)]
    for fx, fy, fl, fh, rot_ in feuilles:
        if fx + fl > x1 - 4:
            continue
        a = math.radians(rot_)
        c = P(fx + fl / 2, fy - fh / 2)

        def Q(dx, dy):
            return c + V(math.cos(a) * dx - math.sin(a) * dy, math.sin(a) * dx + math.cos(a) * dy) * cam.u
        t.piece([Q(-fl / 2, -fh / 2), Q(fl / 2, -fh / 2), Q(fl / 2, fh / 2), Q(-fl / 2, fh / 2)], "#FFFFFF", w=wf * 0.8, lisse=False)
        for j in range(3 if fh > 15 else 2):
            yy = -fh / 2 + 6 + j * 5
            t.trait([Q(-fl / 2 + 3, yy), Q(fl / 2 - 3 - 4 * (j % 2), yy)], w=wf * 0.45, lisse=False, tremble=0.05)
        t.couches.append(("encre", ellipse(*Q(0, -fh / 2 + 2), 1.1 * cam.u, 1.1 * cam.u, n=10), INK))


def horloge(t, cam, x, h, heure, minute, w):
    """Horloge murale de 32 cm : boîtier, cadran, 12 index (4 plus longs), 2 aiguilles, axe."""
    c = cam.P(x, h)
    r = 16 * cam.u
    t.piece(ellipse(*c, r, r, n=28), "gris", w=w)
    t.piece(ellipse(*c, r * 0.84, r * 0.84, n=28), "#FFFFFF", w=w * 0.6)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        d = V(math.cos(a), math.sin(a))
        lg = 0.17 if i % 3 == 0 else 0.09
        t.trait([c + d * r * 0.78, c + d * r * (0.78 - lg)], w=w * (0.75 if i % 3 == 0 else 0.5), lisse=False, tremble=0.02)
    for frac, lg, ep in (((heure % 12) / 12 + minute / 720, 0.44, 0.11), (minute / 60, 0.66, 0.07)):
        a = math.radians(frac * 360 - 90)
        d = V(math.cos(a), math.sin(a))
        n = V(-d[1], d[0])
        pts = [c - d * r * 0.1 + n * r * ep * 0.5, c + d * r * lg, c - d * r * 0.1 - n * r * ep * 0.5]
        t.couches.append(("encre", np.array(pts), INK))
    t.couches.append(("encre", ellipse(*c, r * 0.07, r * 0.07, n=10), INK))


def comptoir(t, cam, x0, x1, w):
    """Comptoir haut du poste de soins (110 cm) : plateau débordant, façade en panneaux, plinthe en retrait.
    Posés dessus : le dos d'un écran sur son pied, une pile de dossiers, un pot à stylos."""
    P = cam.P
    wf = w * 0.7
    # dos de l'écran, qui dépasse du comptoir (l'écran est tourné vers le bureau, derrière)
    ex = x0 + (x1 - x0) * 0.36
    t.piece([P(ex - 6, 110), P(ex - 6, 128), P(ex + 6, 128), P(ex + 6, 110)], "gris", w=wf, lisse=False)
    t.piece(rond((cam.X(ex - 27), cam.Y(158), cam.X(ex + 27), cam.Y(124)), 2 * cam.u), "gris", w=wf)
    t.trait([P(ex - 8, 147), P(ex + 8, 147)], w=wf * 0.6, lisse=False, tremble=0.03)
    t.trait([P(ex - 8, 143), P(ex + 8, 143)], w=wf * 0.6, lisse=False, tremble=0.03)
    # pile de 2 dossiers à plat
    dx = x0 + 30
    t.piece([P(dx, 110), P(dx, 113.5), P(dx + 34, 113.5), P(dx + 34, 110)], "ciel", w=wf * 0.8, lisse=False)
    t.piece([P(dx + 2, 113.5), P(dx + 2, 117), P(dx + 35, 117), P(dx + 35, 113.5)], "sauge", w=wf * 0.8, lisse=False)
    # pot à stylos, 2 stylos
    px = x0 + 88
    for dxs, hh in ((-1.5, 128), (2, 125)):
        t.trait([P(px + dxs, 116), P(px + dxs * 1.6, hh)], w=wf * 1.1, lisse=False, tremble=0.03)
    t.piece([P(px - 4.5, 110), P(px - 4, 121), P(px + 4, 121), P(px + 4.5, 110)], "#FFFFFF", w=wf * 0.8, lisse=False)
    # plinthe en retrait, façade, plateau
    t.piece([P(x0 + 4, 0), P(x0 + 4, 10), P(x1, 10), P(x1, 0)], "gris", w=wf, lisse=False)
    t.piece([P(x0, 10), P(x0, 106), P(x1, 106), P(x1, 10)], "sable", w=w, lisse=False)
    for xx in np.arange(x0 + 80, x1 - 10, 80):
        t.trait([P(xx, 12), P(xx, 104)], w=wf * 0.8, lisse=False, tremble=0.05)
    t.piece([P(x0 - 4, 106), P(x0 - 4, 110), P(x1 + 4, 110), P(x1 + 4, 106)], "#FFFFFF", w=wf, lisse=False)


def murs(t, cam, fmt, w):
    """Sol et plinthe murale de 8 cm, sur toute la largeur."""
    x0, x1 = -50, fmt.W + 50
    yb = cam.Y(8)
    t.trait([(x0, yb), (x1, yb)], w=w * 0.45, lisse=False, tremble=0.4)
    t.trait([(x0, cam.sol), (x1, cam.sol)], w=w * 0.9, lisse=False, tremble=0.5)


# ====================================================================== presse-papiers et planning

LIGNES_PLANNING = [("21 h", "Tour : Sacha"), ("23 h", "Tour : Noa"), ("1 h 30", "Noa : libre"), ("2 h", "Pause : Noa")]


LIGNES_Y = (0.25, 0.365, 0.48, 0.685)   # hauteur de chaque ligne sur la feuille ; la note s'écrit sous la 3e
NOTE = "avec Sacha, ch. 12"
STYLO = "#1f3f8f"                        # encre de stylo bleu, pour l'ajout écrit à la main


def planchette(t, cx, cy, h, angle, w, feuille=True, lignes_texte=None, surligne=None, taille=None, note=None):
    """Presse-papiers A4 (planchette 23 x 32 cm, coins arrondis), pince à ressort (lame, charnière, anneau),
    feuille du planning. lignes_texte : texte lisible (gros plan) ; sinon, traits.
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
    ts = taille or 0
    if lignes_texte:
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
    elif feuille:
        for i in range(5):
            yy = fy0 + 0.22 * H + i * 0.14 * H
            t.trait([Q(fx0 + 0.1 * L, yy), Q(fx0 + 0.3 * L, yy)], w=wf * 0.9, lisse=False, tremble=0.05)
            t.trait([Q(fx0 + 0.38 * L, yy), Q(fx1 - 0.1 * L - (i % 2) * 0.12 * L, yy)], w=wf * 0.7, lisse=False, tremble=0.08)
    # pince : lame, charnière, anneau
    t.piece([Q(-0.22 * L, -H / 2 - 0.035 * H), Q(0.22 * L, -H / 2 - 0.035 * H), Q(0.26 * L, -H / 2 + 0.06 * H),
             Q(0.17 * L, -H / 2 + 0.12 * H), Q(-0.17 * L, -H / 2 + 0.12 * H), Q(-0.26 * L, -H / 2 + 0.06 * H)], "#FFFFFF", w=wf * 1.1, lisse=False)
    t.trait([Q(-0.2 * L, -H / 2 + 0.02 * H), Q(0.2 * L, -H / 2 + 0.02 * H)], w=wf * 0.8, lisse=False, tremble=0.04)
    t.contour(list(ellipse(*Q(0, -H / 2 - 0.06 * H), 0.07 * L, 0.035 * H, rot=a, n=14)), w=wf)
    # bout du doigt : dans la marge de droite, à mi-hauteur des lettres de la ligne
    return dict(ligne=lambda i: Q(fx1 - 0.03 * L, fy0 + LIGNES_Y[i] * H - ts * 0.32),
                bord_bas=lambda f: Q(-L / 2 + f * L, H / 2), Q=Q)


# ====================================================================== mains vues de près


class MainV(Main):
    """Main du guide, un peu plus large quand elle est petite (lisible à la taille des personnages)."""

    def __init__(self, *a, large=1.0, **kw):
        super().__init__(*a, **kw)
        self.large = large

    def T(self, q):
        q = np.asarray(q, float)
        if q.ndim == 1:
            d = self.u * q[0] * self.H + self.v * q[1] * self.H * self.large
            return self.o + V(d[0], d[1] * self.ecrase)
        return np.array([self.T(p) for p in q])

    def tient_derriere(self):
        dos = [V(0.0, -0.17), V(0.2, -0.2), V(0.44, -0.2), V(0.58, -0.12), V(0.6, 0.06), V(0.54, 0.18),
               V(0.34, 0.2), V(0.12, 0.19), V(0.0, 0.16)]
        morceaux = [Polygon(catmull(dos, closed=True, per_seg=8))]
        doigts = [[V(0.5, -0.14 + 0.095 * i), V(0.78, -0.15 + 0.095 * i), V(1.0, -0.16 + 0.1 * i)] for i in range(4)]
        for d in doigts:
            morceaux.append(_capsule(d, 0.112, 0.1))
        self._forme(morceaux)
        if self.detail:
            for d in doigts:   # jointures
                c = d[0] + V(0.03, 0)
                self.ligne([c + V(-0.02, -0.04), c + V(0.02, 0), c + V(-0.02, 0.04)], k=0.6)
            for a, b in zip(doigts, doigts[1:]):
                self.ligne([(a[0] + b[0]) / 2 + V(0.06, 0), (a[1] + b[1]) / 2, (a[2] + b[2]) / 2], k=0.8)
            self.ligne([V(0.12, -0.12), V(0.3, -0.13), V(0.42, -0.1)], k=0.5)   # tendon

    def montre2(self):
        """Index tendu, vu du côté du pouce : 2 doigts repliés visibles sous l'index (l'auriculaire est caché),
        pouce couché dessus."""
        dos = [V(0.0, -0.15), V(0.2, -0.17), V(0.42, -0.19), V(0.52, -0.16), V(0.55, 0.0), V(0.53, 0.15),
               V(0.4, 0.18), V(0.2, 0.17), V(0.0, 0.14)]
        morceaux = [Polygon(catmull(dos, closed=True, per_seg=8))]
        morceaux.append(_capsule([V(0.46, 0.1), V(0.74, 0.105), V(0.98, 0.09)], 0.125, 0.108))
        boucles = [(V(0.6, -0.02), 0.105), (V(0.55, -0.13), 0.095)]
        for c, r in boucles:
            morceaux.append(Point(*c).buffer(r, 20))
        self._forme(morceaux)
        d, n = V(1, 0), V(0, 1)
        self.plis_doigt([V(0.46, 0.1), None, V(0.98, 0.09)], d, n, 0.115, positions=(0.45, 0.74))
        self.ongle(V(0.98, 0.09) + V(0.045, 0.0), d, n, 0.108)
        for c, r in boucles:
            self.ligne([c + V(-r * 0.6, r * 0.8), c + V(r * 0.55, r * 0.85), c + V(r * 0.98, 0.0), c + V(r * 0.6, -r * 0.8)], k=0.8)
        # pouce court et large, couché sous l'index, ongle de profil (mains.Main.pouce)
        self.pouce(V(0.16, 0.06), V(0.6, -0.03), 0.44, vue="profil", dorsal=1)

    def pouce_dessus(self):
        """Pouce posé sur la face avant de la planche, depuis le bord tenu : vu de dessus, court et large."""
        self.pouce(V(0.28, 0.15), V(0.7, 0.1), 0.42, vue="dessus", dorsal=1)

    def pouce_devant(self):
        """Pouce devant l'index, vu de côté : court et large, ongle de profil."""
        self.pouce(V(0.12, 0.2), V(0.62, 0.2), 0.46, vue="profil", dorsal=1)


# ====================================================================== personnages


class Perso(Personnage):
    """Personnage du guide, avec des accroches pour dessiner un objet tenu à la bonne profondeur
    et la jambe proche toujours devant."""

    def __init__(self, *a, accroches=None, **kw):
        super().__init__(*a, **kw)
        self.accroches = accroches or {}

    def _dessiner(self):
        p = self.p
        proche = "g"
        loin = "d"
        self.jambe(loin)
        self.jambe(proche)
        derriere = [c for c in ("g", "d") if c not in p.devant]
        for c in derriere:
            self.bras(c)
            if c in self.accroches:
                self.accroches[c](self)
        self.buste()
        c, a = self.tete()
        self.tete_c = c
        self.visage(c, a)
        for c in p.devant:
            self.bras(c)
            if c in self.accroches:
                self.accroches[c](self)
        return self

    def main_detaillee(self, o, ang, forme="ouverte", pouce=1, ecrase=1.0, H=None):
        H = H or self.R * 1.25
        large = 1.0 if H >= 70 else 1.0 + 0.3 * (70 - max(H, 40)) / 30
        m = MainV(self.t, o, math.degrees(ang), H, self.c, pouce=pouce, ecrase=ecrase, w=max(1.0, self.w * 0.68), large=large)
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

    def poignet(self, cote):
        b = self.p.bras_g if cote == "g" else self.p.bras_d
        return self.P(b.poignet), self.P(b.coude)


TEINTES = {"camille": "ciel", "sacha": "lavande", "noa": "sauge"}
GABARITS = {"camille": dict(carrure=1.0, taille=1.0), "sacha": dict(carrure=1.15, taille=1.07),
            "noa": dict(carrure=0.92, taille=0.95)}

# Bras, dans le repère d'une personne tournée vers la droite (g : bras proche, d : bras loin).
BRAS = {
    "bas": (Bras((-1.38, 1.45), (-1.14, 2.35), "ouverte", angle_main=100, pouce=-1),
            Bras((1.3, 1.5), (1.22, 2.42), "ouverte", angle_main=84, pouce=1)),
    "serres": (Bras((-1.0, 1.7), (0.08, 1.98), "poing", angle_main=8, pouce=-1),
               Bras((1.2, 1.62), (0.62, 1.86), "poing", angle_main=172, pouce=1)),
    # mains serrées plus bas, contre le ventre : on attend, encore tendu
    "serres_bas": (Bras((-0.92, 1.78), (0.1, 2.22), "poing", angle_main=10, pouce=-1),
                   Bras((1.15, 1.72), (0.66, 2.1), "poing", angle_main=172, pouce=1)),
    # le poing sous le menton : on réfléchit à la question
    "menton": (Bras((-1.38, 1.45), (-1.14, 2.35), "ouverte", angle_main=100, pouce=-1),
               Bras((1.15, 1.7), (0.34, 0.5), "poing", angle_main=-98, pouce=1)),
    # une main ouverte vers l'autre : on explique
    "explique": (Bras((-1.38, 1.45), (-1.14, 2.35), "ouverte", angle_main=100, pouce=-1),
                 Bras((1.48, 1.48), (2.3, 1.28), "ouverte", angle_main=-10, pouce=-1)),
}


def jambes(marche=None, ecart=0.0):
    """Jambes debout ; marche : phase de 0 à 1 du cycle de 2 pas."""
    if marche is None:
        return (Jambe((-0.34 - ecart, 3.45), (-0.5 - ecart, 4.75), 1), Jambe((0.52 + ecart, 3.42), (0.5 + ecart, 4.72), 1))
    out = []
    for hx, dec in ((-0.5, 0.0), (0.5, 0.5)):
        u = (marche + dec) % 1.0
        if u < 0.5:   # appui : le pied recule sous le corps
            s = u / 0.5
            ax, ay, lev = hx + 0.95 - 1.9 * s, 4.74, 0.0
        else:         # balancé : le pied passe devant, levé
            s = (u - 0.5) / 0.5
            e = ease(s)
            lev = math.sin(math.pi * s)
            ax, ay = hx - 0.95 + 1.9 * e, 4.74 - 0.42 * lev
        gx = (hx + ax) / 2 + 0.16 + 0.3 * lev
        gy = (2.25 + ay) / 2 - 0.05
        out.append(Jambe((gx, gy), (ax, ay), 1))
    return tuple(out)


def pose(p):
    """Pose d'une personne debout à partir de quelques réglages :
    face (+1 vers la droite, -1 vers la gauche), penche, hoche, regard, epaules (hautes), bras, marche, visage."""
    face = p.get("face", 1)
    lean, nod = p.get("penche", 0.0), p.get("hoche", 0.0)
    haut = p.get("epaules", 0.0)
    g, d = BRAS.get(p.get("bras", "bas"), BRAS["bas"])
    g = p.get("bras_g", g)
    d = p.get("bras_d", d)
    marche = p.get("marche")
    if marche is not None:   # les bras se balancent à l'opposé des jambes
        sw = math.sin(2 * math.pi * marche)
        if "bras_g" not in p:
            g = Bras((g.coude[0] - 0.18 * sw, g.coude[1]), (g.poignet[0] - 0.42 * sw, g.poignet[1] - 0.05 * abs(sw)), g.main, g.angle_main, g.pouce)
        if "bras_d" not in p:
            d = Bras((d.coude[0] + 0.18 * sw, d.coude[1]), (d.poignet[0] + 0.42 * sw, d.poignet[1] - 0.05 * abs(sw)), d.main, d.angle_main, d.pouce)
    dx = 0.12 * lean
    fr_ = p.get("frotte")
    if fr_ is not None:   # mains serrées qui bougent un peu, l'une contre l'autre
        o = 0.08 * math.sin(2 * math.pi * fr_)
        g = Bras(g.coude, (g.poignet[0] + o, g.poignet[1] - abs(o) * 0.5), g.main, g.angle_main, g.pouce)
        d = Bras(d.coude, (d.poignet[0] - o * 0.6, d.poignet[1]), d.main, d.angle_main, d.pouce)

    def dec(b):
        return Bras((b.coude[0] + dx, b.coude[1]), (b.poignet[0] + dx, b.poignet[1]), b.main, b.angle_main, b.pouce)

    jg, jd = jambes(marche, p.get("ecart", 0.0))
    q = Pose(tete=(0.24 * lean + p.get("tete_x", 0.0), -0.88 + 0.08 * nod),
             inclinaison=p.get("incl", 0.0) + 7 * lean + 4 * nod,
             regard=p.get("regard", 0.45), regard_y=p.get("regard_y", 0.0) + 0.55 * nod,
             epaule_g=(-1.02 + dx, 0.42 - 0.14 * haut), epaule_d=(1.02 + dx, 0.42 - 0.14 * haut),
             hanche_g=(-0.66, 2.16), hanche_d=(0.66, 2.24), ventre=p.get("ventre", 0.0),
             bras_g=dec(g), bras_d=dec(d), jambe_g=jg, jambe_d=jd,
             devant=p.get("devant", ("g",)),
             yeux=p.get("yeux", "tirets"), sourcils=p.get("sourcils", "calmes"), bouche=p.get("bouche", "sourire"),
             souffle=p.get("souffle", False), sueur=p.get("sueur", False), joues=p.get("joues", False))
    if face < 0:
        q = miroir(q)
    return q, 0.5 * face


def personne(t, qui, x, yN, R, p, w):
    """Dessine une personne ; p['tient'] : presse-papiers tenu ('ventre' devant soi, 'cote' le long du corps)."""
    q, tour = pose(p)
    acc = {}
    tient = p.get("tient")
    face = p.get("face", 1)
    if tient == "ventre":
        # main droite : bras proche quand la personne regarde vers la droite
        acc["g"] = lambda s: planche_ventre(s, face, w)
    elif tient == "cote":
        acc["d" if face < 0 else "g"] = lambda s: planche_cote(s, "d" if face < 0 else "g", face, w)
    s = Perso(t, x, yN, R, TEINTES[qui], q, trait=w, tour=tour, accroches=acc, **GABARITS[qui])
    s.dessiner()
    return s


def planche_ventre(s, face, w):
    """Presse-papiers tenu devant le ventre, la main agrippe le bord proche, doigts sur la face avant."""
    R = s.R
    poi, cou = s.poignet("g")
    h = R * 32 * 0.04 * 1.0
    cx = poi[0] + face * R * 0.62
    cy = poi[1] - R * 0.38
    planchette(s.t, cx, cy, h, -7 * face, w * 0.75)
    ang = 0 if face > 0 else 180
    s.main_detaillee(poi, math.radians(ang - 12 * face), "posee", pouce=-face)


def planche_cote(s, cote, face, w):
    """Presse-papiers porté le long du corps, tenu par le bord du haut."""
    R = s.R
    poi, cou = s.poignet(cote)
    h = R * 32 * 0.04
    planchette(s.t, poi[0] + face * R * 0.05, poi[1] + h * 0.52, h, 4 * face, w * 0.75)
    s.main_detaillee(poi, math.radians(90), "posee", pouce=face)


def y_cou(sol, R, qui, extra=0.0):
    tl = GABARITS[qui]["taille"]
    return sol - (4.75 * tl + 0.30) * R + extra


# ====================================================================== bulles, nuage


def bulle_vers(t, fmt, texte_, qui, tete, R, cote, taille, w, zone, obstacles=()):
    """Bulle de parole au-dessus de la tête, pointe vers la bouche, teinte de qui parle.
    cote : +1 la bulle part vers la droite de la tête, -1 vers la gauche."""
    x0, y0, x1, y1 = zone

    def mesure(part, libres=False):
        # libres : les coupures écrites à la main sont pour la largeur d'origine ; plus étroit, le texte se recoupe seul
        if libres:
            # coupé phrase par phrase, chaque phrase en lignes équilibrées : la plus étroite largeur qui garde son nombre de lignes
            import re as _re
            lignes = []
            for phrase in _re.split(r"(?<=[.?!])\s+", texte_.replace(" | ", " ").replace("|", " ")):
                ls = coupe(phrase, taille, fmt.W * part, 600)
                n, bas, haut = len(ls), fmt.W * part * 0.35, fmt.W * part
                for _ in range(12):
                    milieu = (bas + haut) / 2
                    if len(coupe(phrase, taille, milieu, 600)) > n:
                        bas = milieu
                    else:
                        haut = milieu
                lignes += coupe(phrase, taille, haut, 600)
        else:
            lignes = coupe(texte_, taille, fmt.W * part, 600)
        tw = max(largeur(fr(l), taille, 600) for l in lignes)
        th = len(lignes) * taille * 1.22
        rx, ry = tw / 2 * 1.38 + taille * 0.55, th / 2 * 1.38 + taille * 0.5
        cx = tete[0] + cote * (rx * 0.55 + R * 0.4)
        cy = tete[1] - R * 1.55 - ry
        return lignes, th, rx, ry, min(max(cx, x0 + rx + 8), x1 - rx - 8), max(cy, y0 + ry + 8)

    def libre_(x, y, rx, ry):
        return all(not (x + rx > o[0] - 8 and x - rx < o[2] + 8 and y + ry > o[1] - 8 and y - ry < o[3] + 8) for o in obstacles)

    lignes, th, rx, ry, cx, cy = mesure(0.4 if fmt.nom == "large" else 0.78)
    if obstacles and not libre_(cx, cy, rx, ry):
        # la bulle reste juste au-dessus de la tête : plus étroite, à côté de l'objet du décor qui la gênait
        essais_ = [(p_, lib) for p_ in ((0.32, 0.26, 0.22, 0.18) if fmt.nom == "large" else (0.62, 0.5, 0.42, 0.34, 0.28)) for lib in (False, True)]
        retenus = []
        for part, lib in essais_:
            l2, th2, rx2, ry2, cx2, cy2 = mesure(part, libres=lib)
            places = [cx2] + [min(max(x, x0 + rx2 + 8), x1 - rx2 - 8) for o in obstacles for x in (o[2] + 10 + rx2, o[0] - 10 - rx2)]
            bonnes = [x for x in places if libre_(x, cy2, rx2, ry2) and x - rx2 < tete[0] + 0.9 * R and x + rx2 > tete[0] - 0.9 * R]
            if bonnes:
                lw = [largeur(fr(l), taille, 600) for l in l2]
                # une ligne bien plus courte que les autres se lit mal, sauf si elle finit une phrase
                fin = lambda l: fr(l).rstrip(" \u00a0\u202f»").endswith((".", "?", "!", "…"))
                courtes = sum(1 for v, l in zip(lw, l2) if v < 0.6 * max(lw) and not fin(l))
                x_ = min(bonnes, key=lambda x: abs(x - cx2))
                retenus.append((courtes, len(l2), lib, abs(x_ - cx2), (l2, th2, rx2, ry2, cy2, x_)))
        if retenus:
            lignes, th, rx, ry, cy, cx = min(retenus, key=lambda r: r[:4])[4]

    # la bulle s'écarte des objets du décor (horloge, plaque) sans les toucher : la place libre la plus proche
    def libre(x, y):
        return libre_(x, y, rx, ry)

    if obstacles and not libre(cx, cy):
        xs_ = [cx] + [x for o in obstacles for x in (o[2] + 10 + rx, o[0] - 10 - rx)]
        ys_ = [cy, y0 + ry + 6] + [o[1] - 12 - ry for o in obstacles]
        essais = [(min(max(x, x0 + rx + 6), x1 - rx - 6), max(y, y0 + ry + 6)) for x in xs_ for y in ys_]
        bons = [q for q in essais if libre(*q)]
        if bons:
            cx, cy = min(bons, key=lambda q: abs(q[0] - cx) + 1.5 * abs(q[1] - cy))

        else:   # sinon, la place qui recouvre le moins le décor
            def recouvre(q):
                x, y = q
                return sum(max(0, min(x + rx, o[2]) - max(x - rx, o[0])) * max(0, min(y + ry, o[3]) - max(y - ry, o[1])) for o in obstacles)
            cx, cy = min(essais, key=recouvre)
    cible = V(tete[0] + cote * R * 0.25, tete[1] - R * 1.12)
    c = V(cx, cy)
    d = cible - c
    ang = math.atan2(d[1] / ry, d[0] / rx)
    base = [c + V(rx * math.cos(ang + s), ry * math.sin(ang + s)) * 0.92 for s in (-0.2, 0.2)]
    geo = unary_union([Polygon(ellipse(cx, cy, rx, ry, n=64)), Polygon([base[0], cible, base[1], c])]).buffer(0)
    ring = np.asarray(geo.exterior.coords)
    ring, _ = resample(ring, 3.0)
    t.piece(ring[:-1], TEINTES[qui], w=w, lisse=False)
    with graine_fixe(t, 3):
        for i, l in enumerate(lignes):
            texte(t, cx, cy - th / 2 + taille * 0.92 + i * taille * 1.22, l, taille, 600, "middle")
    return (cx - rx, cy - ry, cx + rx, cy + ry)


def nuage_chambre(t, cx, cy, rx, ry, vers, w, u):
    """Nuage de pensée : la porte de la chambre 12 et sa plaque."""
    from objets import nuage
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

BRAS_PLANCHE_VENTRE = Bras((-1.3, 1.52), (-0.14, 1.74), "aucune")
BRAS_PLANCHE_COTE = Bras((1.28, 1.5), (1.18, 2.3), "aucune")
BRAS_PAUME = Bras((1.45, 1.5), (1.9, 1.3), "ouverte", angle_main=-10, pouce=-1)
# Sacha montre la porte derrière soi : bras proche tendu vers l'arrière, regard par-dessus l'épaule.
BRAS_MONTRE_DERRIERE = Bras((-1.55, 0.9), (-2.2, 0.36), "montre", pouce=1)


def scene_zone(fmt):
    return (0, fmt.scene[0], fmt.W, fmt.scene[1])


def dessiner_personnes(t, cam, st, w, monde):
    tetes = {}
    for qui in st.get("ordre", list(st["personnes"])):
        p = st["personnes"][qui]
        x = cam.X(p["x"])
        yN = y_cou(cam.sol, cam.R, qui, p.get("dy", 0.0) * cam.R)
        s = personne(t, qui, x, yN, cam.R, p, w)
        tetes[qui] = s.tete_c
    return tetes


def bulles(t, fmt, st, tetes, R, w, obstacles=()):
    for qui, txt, cote in st.get("bulles", []):
        if qui in tetes:
            bulle_vers(t, fmt, txt, qui, tetes[qui], R, cote, fmt.bt, max(1.6, w * 0.8), scene_zone(fmt), obstacles)


def plan_couloir(t, fmt, st, nom_cam):
    cam = CAMERAS[(fmt.nom, nom_cam)]
    m = MONDE[fmt.nom]
    w = trait_de(cam.R)
    murs(t, cam, fmt, w)
    if m["tableau"]:
        tableau_liege(t, cam, *m["tableau"], w)
    porte_chambre(t, cam, m["porte"], w)
    hx, hh = m["horloge"]
    horloge(t, cam, hx, hh, *st.get("heure", (20, 0)), w)
    if m["comptoir"]:
        comptoir(t, cam, *m["comptoir"], w)
    tetes = dessiner_personnes(t, cam, st, w, m)
    if st.get("nuage") and "sacha" in tetes:
        c = tetes["sacha"]
        R = cam.R
        cote = -1
        nuage_chambre(t, c[0] + cote * R * 3.05, c[1] - R * 3.3, R * 1.9, R * 1.5, vers=(0.9, 1), w=max(1.5, w * 0.75), u=cam.u)
    r = 16 * cam.u
    hc = cam.P(hx, hh)
    pl0, pl1 = cam.P(m["porte"] + 42, 238), cam.P(m["porte"] + 78, 214)
    bulles(t, fmt, st, tetes, cam.R, w, obstacles=[(hc[0] - r, hc[1] - r, hc[0] + r, hc[1] + r),
                                                  (pl0[0], pl0[1], pl1[0], pl1[1])])


def plan_planning(t, fmt, st):
    """Gros plan : le planning de nuit. La main gauche de Camille tient la planche par le bord du bas,
    pouce dessus ; l'index de la main droite montre une ligne. Une main fait 19 cm, la planche 32 cm."""
    if fmt.nom == "large":
        cx, cy, h, ts, ad = 790, 322, 440, 25, 192
    else:
        cx, cy, h, ts, ad = 336, 638, 460, 28, 214
    ang = -3
    Hm = h * 19 / 32 * 0.9
    w = 2.9
    cadre = (0, fmt.scene[0], fmt.W, fmt.scene[1])
    L = h * 23 / 32
    # main gauche : tient le coin du bas, en biais ; doigts derrière la planche, pouce sur la face avant,
    # avant-bras coupé par le bas de l'image
    au = math.radians(-52 + ang)
    uu = V(math.cos(au), math.sin(au))
    a_ = math.radians(ang)
    bx, by = -L / 2 + 0.06 * L, h / 2 + 0.005 * h
    bord = V(cx + bx * math.cos(a_) - by * math.sin(a_), cy + bx * math.sin(a_) + by * math.cos(a_))
    og = bord - uu * Hm * 0.36 + V(-uu[1], uu[0]) * Hm * 0.05
    avant_bras(t, [og - uu * Hm * 1.4, og - uu * Hm * 0.04], Hm * 0.37, Hm * 0.34, "ciel", w, cadre)
    mg = MainV(t, og, math.degrees(au), Hm, "ciel", pouce=-1, w=w * 0.85)
    mg.tient_derriere()
    pl = planchette(t, cx, cy, h, ang, w, lignes_texte=LIGNES_PLANNING, surligne=st.get("surligne"), taille=ts, note=st.get("note"))
    mg.pouce_dessus()
    # main droite : l'index arrive de la droite, avant-bras coupé net par le bord
    d = st.get("doigt")
    if d is not None:
        i0 = int(math.floor(d))
        f = d - i0
        ligne = pl["ligne"]
        cible = ligne(i0) if f < 1e-6 else ligne(i0) * (1 - f) + ligne(min(i0 + 1, 3)) * f
        a2 = math.radians(ad)
        ud = V(math.cos(a2), math.sin(a2))
        vd = V(-ud[1], ud[0])
        od = cible - ud * Hm * 1.03 - vd * Hm * 0.09
        avant_bras(t, [od - ud * Hm * 1.5, od - ud * Hm * 0.04], Hm * 0.37, Hm * 0.34, "ciel", w, cadre)
        MainV(t, od, ad, Hm, "ciel", pouce=1, w=w * 0.85).montre2()
    for qui, txt, cote in st.get("bulles", []):
        bulle_horschamp(t, fmt, txt, qui, cote)


def bulle_horschamp(t, fmt, txt, qui, cote):
    """Bulle d'une personne dont seules les mains sont dans l'image : son prénom en gras en tête de bulle,
    la pointe vers le bas de l'image, où elle se tient."""
    taille = fmt.bt
    nom = {"camille": "Camille :", "sacha": "Sacha :"}[qui]
    lignes = coupe(txt, taille, fmt.W * (0.3 if fmt.nom == "large" else 0.7), 600)
    tw = max([largeur(fr(l), taille, 600) for l in lignes] + [largeur(fr(nom), taille, 800)])
    n = len(lignes) + 1
    th = n * taille * 1.22
    rx, ry = tw / 2 * 1.36 + taille * 0.55, th / 2 * 1.36 + taille * 0.5
    y0 = fmt.scene[0]
    if fmt.nom == "large":
        cx, cy = 34 + rx, y0 + 30 + ry
        cible = V(cx - rx * 0.45, cy + ry * 1.75)
    else:
        cx, cy = fmt.W / 2 - 40, y0 + 16 + ry
        cible = V(cx - rx * 0.85, cy + ry * 1.5)
    c = V(cx, cy)
    d = cible - c
    angb = math.atan2(d[1] / ry, d[0] / rx)
    base = [c + V(rx * math.cos(angb + s_), ry * math.sin(angb + s_)) * 0.92 for s_ in (-0.16, 0.16)]
    geo = unary_union([Polygon(ellipse(cx, cy, rx, ry, n=64)), Polygon([base[0], cible, base[1], c])]).buffer(0)
    ring = np.asarray(geo.exterior.coords)
    ring, _ = resample(ring, 3.0)
    t.piece(ring[:-1], TEINTES[qui], w=2.4, lisse=False)
    with graine_fixe(t, 3):
        y = cy - th / 2 + taille * 0.92
        texte(t, cx, y, nom, taille, 800, "middle")
        for i, l in enumerate(lignes):
            texte(t, cx, y + (i + 1) * taille * 1.22, l, taille, 600, "middle")


def plan_visages(t, fmt, st):
    """Gros plan des visages : têtes et épaules."""
    if fmt.nom == "large":
        R, xc, xs, yN = 118, 452, 842, 492
    else:
        R, xc, xs, yN = 96, 190, 530, 748
    w = trait_de(R) * 0.9
    tetes = {}
    for qui, x in (("camille", xc), ("sacha", xs)):
        p = dict(st["personnes"][qui])
        q, tour = pose(dict(p, bras="bas"))
        q.bras_g = q.bras_d = None
        q.jambe_g = q.jambe_d = None
        s = Perso(t, x, yN - (0.25 * R if qui == "sacha" else 0), R, TEINTES[qui], q, trait=w, tour=tour, **GABARITS[qui])
        s.dessiner()
        tetes[qui] = s.tete_c
    bulles(t, fmt, st, tetes, R * 0.8, w)


# ====================================================================== habillage : barre, sous-titres, cartons

ETAPES = [("Avant", "Version 1 : rassurer tout de suite"), ("Écouter", "Écouter sans couper"), ("Redire", "Redire avec ses mots"),
          ("Demander", "Demander si c'est juste"), ("Ajuster", "Laisser l'autre corriger, puis ajuster"),
          ("Faire redire", "Faire redire ce qui est convenu")]


def coche(t, x, y, s, w):
    t.trait([(x - 0.5 * s, y), (x - 0.12 * s, y + 0.38 * s), (x + 0.55 * s, y - 0.45 * s)], w=w, lisse=False, tremble=0.05)


def barre(t, fmt, etape):
    y0, y1 = fmt.barre
    t.couches.append(("papier", np.array([(0, y0), (fmt.W, y0), (fmt.W, y1), (0, y1)]), PAPIER))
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


def sous_titre(t, fmt, s):
    y0, y1 = fmt.bande
    t.couches.append(("papier", np.array([(0, y0), (fmt.W, y0), (fmt.W, fmt.H), (0, fmt.H)]), PAPIER))
    if not s:
        return
    with graine_fixe(t, 31):
        ts = fmt.st
        if fmt.nom == "large":
            lignes = coupe(s.replace("|", " "), ts, fmt.W - 120, 600)
        else:
            lignes = coupe(s, ts, fmt.W - 56, 600)
        inter = ts * 1.28
        yb = fmt.sty - (len(lignes) - 1) * inter / 2 + ts * 0.36
        for i, l in enumerate(lignes):
            texte(t, fmt.W / 2, yb + i * inter, l, ts, 600, "middle")


def carton(t, fmt, num, titre_):
    y0, y1 = fmt.scene
    t.couches.append(("papier", np.array([(0, y0), (fmt.W, y0), (fmt.W, y1), (0, y1)]), PAPIER))
    with graine_fixe(t, 41):
        tt = 52 if fmt.nom == "large" else 50
        lignes = coupe(titre_, tt, fmt.W * (0.8 if fmt.nom == "large" else 0.84), 800, titre=True)
        lt = largeur(fr(num), 26, 700) + 40
        yc = (y0 + y1) / 2 - (len(lignes) - 1) * tt * 0.6
        rect = (fmt.W / 2 - lt / 2, yc - 92, fmt.W / 2 + lt / 2, yc - 46)
        t.piece(rond(rect, 22), "ciel", w=2.2)
        texte(t, fmt.W / 2, yc - 60, num, 26, 700, "middle")
        for i, l in enumerate(lignes):
            texte(t, fmt.W / 2, yc + 10 + i * tt * 1.18, l, tt, 800, "middle", titre=True)


def affiche(t, fmt):
    """Bandeau de l'affiche, à la place de la barre d'étapes."""
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Écouter et vérifier", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Écouter et vérifier", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Une nuit chargée dans le service. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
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
            vign = (905, 1110, 36, 380)
        else:
            texte(t, 36, 86, "Écouter,", 52, 800, titre=True)
            texte(t, 36, 146, "puis vérifier", 52, 800, titre=True)
            ts, y, x = 37, 226, 36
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
            vign = (395, 590, 29, 1212) if y < 1010 else None
        if vign:
            xc, xs, R, sol = vign
            t.trait([(xc - 3.2 * R, sol), (xs + 3.4 * R, sol)], w=2.2, lisse=False, tremble=0.5)
            pc = st["personnes"]["camille"]
            ps = st["personnes"]["sacha"]
            personne(t, "camille", xc, y_cou(sol, R, "camille"), R, pc, trait_de(R))
            sacha = personne(t, "sacha", xs, y_cou(sol, R, "sacha"), R, ps, trait_de(R))


# ====================================================================== scénario

def oscille(tau, a, b, n=2):
    """Hochement de tête : n allers-retours entre a et b."""
    if tau < a or tau > b:
        return 0.0
    return 0.5 * (1 - math.cos(2 * math.pi * n * (tau - a) / (b - a)))


def parle(tau, a, b):
    """Bouche qui s'ouvre et se ferme pendant la parole (2 images ouvertes, 1 fermée)."""
    if a <= tau <= b:
        return "parle" if int((tau - a) * FPS) % 3 != 2 else "neutre"
    return None


def parle_inquiet(tau, a, b):
    """Parler en restant inquiet : petite bouche ronde, puis bouche ondulée (pas de sourire)."""
    if a <= tau <= b:
        return "o" if int((tau - a) * FPS) % 3 != 2 else "ondulee"
    return None


def parle_calme(tau, a, b):
    """Parler sans sourire : petite bouche ronde, puis bouche droite."""
    if a <= tau <= b:
        return "o" if int((tau - a) * FPS) % 3 != 2 else "neutre"
    return None


# Camille écoute : sourcils levés, bouche neutre, tête un peu penchée vers Sacha. Elle ne sourit pas
# pendant que Sacha dit son inquiétude.
CAMILLE = dict(face=1, regard=0.6, bouche="neutre", sourcils="hauts", incl=6, tient="ventre", bras_g=BRAS_PLANCHE_VENTRE)
CAMILLE_PART = dict(face=-1, regard=-1.3, bouche="sourire", sourcils="calmes", tient="cote", bras_d=BRAS_PLANCHE_COTE)
SACHA_INQ = dict(face=-1, bras="serres", devant=("d", "g"), epaules=1.0, sourcils="inquiets", bouche="ondulee", sueur=True, regard=0.45)
SACHA_CALME = dict(face=-1, bras="bas", epaules=0.0, sourcils="calmes", bouche="sourire", regard=0.45)

PAS = 95.0  # cm par cycle de 2 pas


def avec(base, **kw):
    d = dict(base)
    d.update({k_: v for k_, v in kw.items() if v is not None})
    return d


def sc_affiche(tau, fmt):
    m = MONDE[fmt]
    return dict(plan="large", affiche=True, etape=None, sous_titre="5 étapes pour vérifier|ce que vous avez compris.", heure=(20, 0),
                personnes={"camille": avec(CAMILLE_PART, x=m["camille_avant"], bouche="neutre", sourcils="hauts"),
                           "sacha": avec(SACHA_INQ, x=m["sacha"])})


def sc_avant(tau, fmt):
    m = MONDE[fmt]
    x0 = m["camille_avant"]
    pers = {}
    if tau < 6.2:
        pers["camille"] = avec(CAMILLE_PART, x=x0, bouche=parle(tau, 4.0, 6.0) or ("neutre" if tau < 3.8 else "sourire"))
    else:
        x = x0 - 110 * (tau - 6.2)
        if x > -110:
            pers["camille"] = avec(CAMILLE_PART, x=x, regard=0.45, bouche="neutre", marche=((x0 - x) / PAS) % 1.0)
    if tau < 6.8:
        pers["sacha"] = avec(SACHA_INQ, x=m["sacha"], bouche=parle_inquiet(tau, 0.6, 3.6), frotte=tau / 1.4)
    else:
        f = k(tau, 6.8, 7.6)
        pers["sacha"] = avec(SACHA_INQ, x=m["sacha"], bouche="serree", regard_y=0.9 * f, incl=-9 * f, sueur=False, regard=0.45 - 0.35 * f)
    bul = []
    if 0.5 <= tau < 3.8:
        bul.append(("sacha", "Je ne sais pas|comment tenir cette nuit.", -1))
    if 3.8 <= tau < 6.4:
        bul.append(("camille", "Ne vous inquiétez pas,|ça va aller.", 1))
    st = "À 20 h, Sacha parle à Camille,|qui encadre l'équipe." if tau < 3.6 else (
        "Camille rassure vite,|puis s'en va." if tau < 7.6 else "Sacha se tait :|son vrai souci reste caché.")
    return dict(plan="large", etape=0, personnes=pers, bulles=bul, nuage=tau >= 8.0, sous_titre=st, heure=(20, 0))


def sc_carton(num, titre_, etape):
    return lambda tau, fmt: dict(plan="carton", carton=(num, titre_), etape=etape, sous_titre=None)


def sc_e1(tau, fmt):
    m = MONDE[fmt]
    x0, x1 = m["camille_avant"], m["camille_apres"]
    sacha = avec(SACHA_INQ, x=m["sacha"], bouche=parle_inquiet(tau, 0.2, 4.4), frotte=tau / 1.3)
    bul = [("sacha", "Je ne sais pas|comment tenir cette nuit.", -1)] if 0.2 <= tau < 5.0 else []
    st = "Camille s'arrête|et se tourne vers Sacha." if tau < 2.6 else "Camille écoute jusqu'au bout,|sans couper."
    if tau < 2.6:
        if tau < 0.6:
            cam = avec(CAMILLE_PART, x=x0, bouche="neutre", sourcils="hauts")
        elif tau < 0.7:
            cam = dict(face=0, x=x0, regard=0.0, bouche="neutre", sourcils="hauts", tient="cote", bras_g=BRAS_PLANCHE_COTE)
        else:
            a, b = 0.9, 2.4
            x = x0 if tau < a else (x1 if tau >= b else mix(x0, x1, (tau - a) / (b - a)))
            marche = ((x - x0) / PAS) % 1.0 if a <= tau < b else None
            cam = avec(CAMILLE, x=x, incl=0, marche=marche)
        return dict(plan="large", etape=1, personnes={"camille": cam, "sacha": sacha}, bulles=bul, sous_titre=st, heure=(20, 0))
    cam = avec(CAMILLE, x=x1, penche=0.3, hoche=oscille(tau, 2.9, 4.3, 2))
    return dict(plan="rapproche", etape=1, personnes={"camille": cam, "sacha": sacha}, bulles=bul, sous_titre=st, heure=(20, 0))


def sc_e2(tau, fmt):
    m = MONDE[fmt]
    cam = avec(CAMILLE, x=m["camille_apres"], penche=0.3 + 0.5 * k(tau, 0.0, 0.5), bouche=parle_calme(tau, 0.3, 3.2))
    sacha = avec(SACHA_INQ, x=m["sacha"], bras="serres_bas", bouche="neutre", sueur=False, epaules=0.7,
                 hoche=oscille(tau, 2.8, 3.6, 1) * 0.6)
    bul = [("camille", "Si je comprends bien,|cette nuit vous paraît|trop chargée.", 1)] if tau >= 0.3 else []
    return dict(plan="rapproche", etape=2, personnes={"camille": cam, "sacha": sacha}, bulles=bul,
                sous_titre="Camille redit avec ses mots|ce que Sacha ressent.")


def sc_e3(tau, fmt):
    m = MONDE[fmt]
    paume = tau >= 0.25
    cam = avec(CAMILLE, x=m["camille_apres"], penche=0.5, incl=6 + 4 * k(tau, 0.1, 0.5),
               bras_d=BRAS_PAUME if paume else None, devant=("g", "d") if paume else None,
               bouche=parle_calme(tau, 0.3, 2.4))
    pense = tau > 1.9
    sacha = avec(SACHA_INQ, x=m["sacha"], bras="menton" if pense else "serres_bas", devant=("d", "g"),
                 bouche="moue" if pense else "neutre", sueur=False, epaules=0.6,
                 sourcils="un_haut" if pense else "inquiets", regard_y=-0.3 if pense else 0.0)
    bul = [("camille", "C'est bien ça ?|C'est le nombre|de patients ?", 1)] if tau >= 0.3 else []
    return dict(plan="rapproche", etape=3, personnes={"camille": cam, "sacha": sacha}, bulles=bul,
                sous_titre="Camille demande|si c'est juste.")


def sc_e4(tau, fmt):
    m = MONDE[fmt]
    st = "Sacha corrige : le souci,|c'est un patient précis." if tau < 4.4 else "Camille ajuste le planning :|Noa aidera Sacha à 1 h 30."
    if tau < 4.4:
        montre = 0.3 <= tau < 2.7
        sacha = avec(SACHA_INQ, x=m["sacha"], bouche=parle_inquiet(tau, 0.2, 4.2) or "neutre", sueur=False, epaules=0.5,
                     bras="bas" if montre else "serres_bas", bras_g=BRAS_MONTRE_DERRIERE if montre else None,
                     devant=("g",) if montre else ("d", "g"), sourcils="inquiets",
                     regard=-1.4 if 0.5 <= tau < 2.0 else 0.45)
        regarde_porte = 0.9 <= tau < 2.3
        cam = avec(CAMILLE, x=m["camille_apres"], incl=0 if regarde_porte else 6,
                   regard=1.2 if regarde_porte else 0.6, regard_y=-0.4 if regarde_porte else 0.0,
                   hoche=oscille(tau, 3.0, 4.1, 2))
        bul = []
        if 0.2 <= tau < 2.6:
            bul.append(("sacha", "Pas vraiment. Le souci,|c'est le patient|de la chambre 12.", -1))
        elif tau >= 2.6:
            bul.append(("sacha", "Il se lève seul la nuit.|Il peut tomber.", -1))
        return dict(plan="large_porte", etape=4, personnes={"camille": cam, "sacha": sacha}, bulles=bul, sous_titre=st, heure=(20, 5))
    if tau < 8.4:
        bul = [("camille", "Noa peut venir|vous aider à 1 h 30.", -1)] if tau >= 4.7 else []
        return dict(plan="planning", etape=4, doigt=2.0 if tau >= 4.6 else None, surligne=2 if tau >= 5.0 else None,
                    note=round(k(tau, 5.6, 6.8), 2) if tau >= 5.6 else None, bulles=bul, sous_titre=st)
    # Sacha soulagé : épaules qui descendent, sourcils qui se détendent, léger sourire
    f = k(tau, 8.4, 9.0)
    sacha = avec(SACHA_CALME, x=m["sacha"], epaules=0.5 * (1 - f), bouche="sourire" if f > 0.5 else "neutre",
                 sourcils="calmes" if f > 0.5 else "inquiets", hoche=oscille(tau, 8.9, 9.7, 1) * 0.7)
    cam = avec(CAMILLE, x=m["camille_apres"], bouche="sourire" if tau > 9.0 else "neutre")
    return dict(plan="rapproche", etape=4, personnes={"camille": cam, "sacha": sacha}, sous_titre=st)


def sc_e5(tau, fmt):
    m = MONDE[fmt]
    st = ("Camille demande à Sacha|de redire le plan." if tau < 3.0 else
          "Sacha redit le plan|avec ses mots." if tau < 6.0 else
          "Camille corrige|l'erreur d'heure." if tau < 9.0 else "Sacha redit|le bon plan.")
    if tau < 6.0:
        if tau < 3.0:
            cam = avec(CAMILLE, x=m["camille_apres"], penche=0.3, bras_d=BRAS_PAUME if tau > 0.2 else None,
                       devant=("g", "d") if tau > 0.2 else None, bouche=parle_calme(tau, 0.2, 2.7))
            sacha = avec(SACHA_CALME, x=m["sacha"], bouche="neutre", sourcils="calmes")
            bul = [("camille", "Pour vérifier,|vous pouvez me redire|le plan ?", 1)] if tau >= 0.2 else []
        else:
            cam = avec(CAMILLE, x=m["camille_apres"], sourcils="un_haut" if tau > 4.6 else "hauts")
            sacha = avec(SACHA_CALME, x=m["sacha"], bras="explique", devant=("g", "d"), bouche=parle(tau, 3.1, 5.4) or "sourire")
            bul = [("sacha", "Noa vient m'aider|à 2 h, pour|la chambre 12.", -1)] if tau >= 3.1 else []
        return dict(plan="rapproche", etape=5, personnes={"camille": cam, "sacha": sacha}, bulles=bul, sous_titre=st)
    if tau < 9.0:
        d = 3.0 - k(tau, 6.3, 7.0)
        bul = [("camille", "Non, à 1 h 30,|avant sa pause de 2 h.", -1)] if tau >= 6.4 else []
        return dict(plan="planning", etape=5, doigt=round(d, 2), surligne=2 if tau >= 7.0 else None, note=1.0,
                    bulles=bul, sous_titre=st)
    cam = avec(CAMILLE, x=0, sourcils="calmes", bouche="sourire", regard=0.6, hoche=oscille(tau, 10.5, 11.4, 2))
    sacha = avec(SACHA_CALME, x=0, bouche=parle(tau, 9.1, 10.5) or "grand_sourire", regard=0.6)
    bul = [("sacha", "D'accord : Noa vient|m'aider à 1 h 30,|avant sa pause.", 1)] if tau >= 9.05 else []
    return dict(plan="visages", etape=5, personnes={"camille": cam, "sacha": sacha}, bulles=bul, sous_titre=st)


def sc_apres(tau, fmt):
    m = MONDE[fmt]
    porte = m["porte"]
    if fmt == "portrait":
        # en hauteur : Noa et Sacha arrivent devant la porte de la chambre 12 (les derniers pas)
        xn = mix(porte - 70, porte - 40, k(tau, 0.0, 1.2))
        marche = ((xn - (porte - 70)) / PAS) % 1.0 if tau < 1.2 else None
        pers = {"sacha": avec(SACHA_CALME, x=xn - 78, face=1, marche=None if marche is None else (marche + 0.5) % 1.0, regard=0.45),
                "noa": avec(SACHA_CALME, x=xn, face=1, marche=marche, ventre=0.14, regard=0.45)}
    else:
        xn1 = porte - 40           # Noa arrive devant la porte
        xn0 = xn1 - 220
        xn = mix(xn0, xn1, tau / 3.4)
        xs = xn - 85
        pers = {"sacha": avec(SACHA_CALME, x=xs, face=1, marche=((xn - xn0) / PAS + 0.5) % 1.0, regard=0.45),
                "noa": avec(SACHA_CALME, x=xn, face=1, marche=((xn - xn0) / PAS) % 1.0, ventre=0.14, regard=0.45)}
    return dict(plan="large_porte", etape=5, personnes=pers, ordre=["sacha", "noa"], heure=(1, 30),
                sous_titre="À 1 h 30, Noa et Sacha|passent voir ce patient.")


def sc_fin(tau, fmt):
    """Sacha redit le plan (bouche qui parle, main ouverte), Camille acquiesce de la tête."""
    cam = avec(CAMILLE, sourcils="calmes", bouche="sourire", incl=4, hoche=oscille(tau, 1.0, 2.6, 2) + oscille(tau, 3.6, 4.4, 1))
    sacha = avec(SACHA_CALME, bras="explique", devant=("g", "d"), bouche=parle(tau, 0.4, 3.4) or "sourire")
    return dict(plan="fin", etape=6, personnes={"camille": cam, "sacha": sacha})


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


# ====================================================================== rendu


def dessiner(fmt_nom, st, graine):
    fmt = FORMATS[fmt_nom]
    t = ToileV(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan in ("large", "large_porte", "rapproche"):
        plan_couloir(t, fmt, st, plan)
    elif plan == "planning":
        plan_planning(t, fmt, st)
    elif plan == "visages":
        plan_visages(t, fmt, st)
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


def _json(o):
    if isinstance(o, Bras):
        return ["Bras", o.coude, o.poignet, o.main, o.angle_main, o.pouce]
    raise TypeError(type(o))


def _arrondi(o):
    if isinstance(o, float):
        return round(o, 3)
    if isinstance(o, dict):
        return {k_: _arrondi(v) for k_, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_arrondi(v) for v in o]
    return o


def _version():
    """Empreinte du code de dessin : une image rendue avec un ancien code n'est jamais réutilisée."""
    h = hashlib.md5()
    for f in (os.path.abspath(__file__), *(os.path.join(ART, n) for n in ("feutre.py", "personnage.py", "mains.py", "objets.py"))):
        with open(f, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:10]


VERSION = _version()


def cle(fmt_nom, st, graine):
    s = json.dumps(_arrondi(st), sort_keys=True, default=_json)
    return hashlib.md5(f"{VERSION}|{fmt_nom}|{graine}|{s}".encode()).hexdigest()[:16]


def rendre(tache):
    fmt_nom, st, graine, png = tache
    if os.path.exists(png):
        return png
    t = dessiner(fmt_nom, st, graine)
    svg = png[:-4] + ".svg"
    with open(svg, "w") as f:
        f.write(t.svg_image())
    tmp = png[:-4] + ".tmp.png"
    subprocess.run(["rsvg-convert", svg, "-o", tmp], check=True)
    os.replace(tmp, png)
    os.remove(svg)
    return png


def graine_de(i):
    return 100 + (i // 2) % 3


def video(fmt_nom, travailleurs=2):
    polices()
    _, total = debuts()
    n = int(round(total * FPS))
    dossier = os.path.join(CACHE, fmt_nom)
    os.makedirs(dossier, exist_ok=True)
    taches, suite = {}, []
    for i in range(n):
        st = etat(i, fmt_nom)
        g = graine_de(i)
        c = cle(fmt_nom, st, g)
        png = os.path.join(dossier, c + ".png")
        suite.append(png)
        taches.setdefault(png, (fmt_nom, st, g, png))
    a_faire = [tch for p, tch in taches.items() if not os.path.exists(p)]
    print(f"{fmt_nom} : {n} images, {len(taches)} différentes, {len(a_faire)} à rendre", flush=True)
    with ProcessPoolExecutor(travailleurs) as ex:
        for j, _ in enumerate(ex.map(rendre, a_faire, chunksize=4)):
            if j % 100 == 0:
                print(f"  {j}/{len(a_faire)}", flush=True)
    seq = os.path.join(CACHE, f"seq-{fmt_nom}")
    shutil.rmtree(seq, ignore_errors=True)
    os.makedirs(seq)
    for i, png in enumerate(suite):
        os.link(png, os.path.join(seq, f"{i:05d}.png"))
    os.makedirs(SORTIE, exist_ok=True)
    suffixe = "" if fmt_nom == "large" else "-portrait"
    mp4 = os.path.join(SORTIE, f"{NOM}{suffixe}.mp4")
    tmp = mp4[:-4] + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(seq, "%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-tune", "animation",
                    "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, mp4)
    jpg = os.path.join(SORTIE, f"{NOM}{suffixe}.jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", suite[0], "-q:v", "3", jpg], check=True)
    print(f"  {mp4} ({os.path.getsize(mp4) / 1e6:.1f} Mo), {jpg}", flush=True)
    return mp4


def images(fmt_nom, temps, dossier):
    polices()
    os.makedirs(dossier, exist_ok=True)
    out = []
    for ts in temps:
        i = int(round(ts * FPS))
        st = etat(i, fmt_nom)
        png = os.path.join(dossier, f"{fmt_nom}-{ts:05.1f}.png")
        if os.path.exists(png):
            os.remove(png)
        rendre((fmt_nom, st, graine_de(i), png))
        out.append(png)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--format", choices=["large", "portrait", "tous"], default="tous")
    ap.add_argument("--images", help="secondes, séparées par des virgules : images fixes seulement")
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "video-ecouter-verifier-images"))
    a = ap.parse_args()
    fmts = ["large", "portrait"] if a.format == "tous" else [a.format]
    if a.images:
        temps = [float(x) for x in a.images.split(",")]
        for f in fmts:
            for p in images(f, temps, a.dossier):
                print(p)
    else:
        debut, total = debuts()
        print("Durée", round(total, 2), "s ; début des scènes :", {k_: round(v, 2) for k_, v in debut.items()})
        for f in fmts:
            video(f)
