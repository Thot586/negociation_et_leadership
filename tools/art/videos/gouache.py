"""Les vidéos à la gouache : des personnes peintes sur des poses 3D, posées dans un décor peint ; bulles et textes sans trait noir.

Les images de `lutins/` viennent du dépôt fenohasina-village : illustrations/gouache/scenes/table_commun.py (les personnes) et
mobilier_video.py (table, chaise, fonds). Elles ont toutes la même échelle, 880 pixels par mètre, et le même repère : le point
(430, 1215) est le milieu du bassin, au sol. Une personne regarde vers la droite ; en face, elle est retournée.

    qui-geste.webp         la personne entière, visage au repos
    qui-geste-table.webp   ce qui passe par-dessus la table : mains et avant-bras
    qui-haut-*.webp        sourcils et yeux ; qui-bouche-*.webp : la bouche
    qui-geste.json, qui-mines.json, mobilier.json : la place de chaque image

Commandes d'une vidéo : voir `lancer`.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ICI = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(ICI)
RACINE = os.path.dirname(os.path.dirname(ART))
sys.path[:0] = [ART, ICI]

from outils import Rond, ToileV, graine_fixe, polices, texte  # noqa: E402
from rythme import rythme  # noqa: E402
from feutre import PASTEL, catmull  # noqa: E402

LUTINS = os.path.join(ICI, "lutins")
SORTIE = os.path.join(RACINE, "public", "videos")
FPS = 12
PAPIER, ENCRE, CORAIL = "#F7F1E6", "#3A3F4A", "#CF6247"
PXM, SOL = 880, 1215                       # pixels par mètre et ligne du sol dans les images
# Le vêtement de chaque personne : sa bulle en prend la teinte.
with open(os.path.join(LUTINS, "personnes.json")) as _f:
    TEINTES = json.load(_f)


# ====================================================================== la toile

def rvb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def hexa(c):
    return "#%02X%02X%02X" % tuple(int(round(min(max(v, 0), 255))) for v in c)


def melange(a, b, part):
    return hexa(rvb(a) * (1 - part) + rvb(b) * part)


def claire(qui):
    """La teinte de la bulle d'une personne : son vêtement, très éclairci."""
    return melange(TEINTES[qui], "#FFFFFF", .80)


class ToileG(ToileV):
    """La même toile que ToileV, sans feutre : aplats nets, bords fins de la couleur de l'aplat, traits réguliers et doux."""
    gouache = True

    def nom(self, c):
        return PASTEL.get(c, c)

    def image(self, im, x, y, l, h):
        b = io.BytesIO()
        im.save(b, "PNG", compress_level=1)
        self.couches.append(("image64", (x, y, l, h), base64.b64encode(b.getvalue()).decode()))

    def trait(self, pts, w=None, lisse=True, tremble=0, effile=None, couleur=ENCRE):
        pts = lisser(pts, False) if lisse and len(pts) > 2 else np.asarray(pts, float)
        self.couches.append(("ligne", pts, couleur, max(self.trait_w(w) * .8, .9), False))

    def contour(self, pts, w=None, depasse=0, lisse=True, tremble=0, couleur=ENCRE):
        pts = lisser(pts, True) if lisse and not isinstance(pts, Rond) else np.asarray(pts, float)
        self.couches.append(("ligne", pts, couleur, max(self.trait_w(w) * .7, .9), True))

    def aplat(self, pts, couleur, lisse=True, decalage=None):
        if couleur:
            self.couches.append(("aplat", lisser(pts, True) if lisse and not isinstance(pts, Rond) else np.asarray(pts, float), self.nom(couleur)))

    def masque(self, pts, lisse=True):
        self.couches.append(("papier", lisser(pts, True) if lisse else np.asarray(pts, float), "#FFFFFF"))

    def piece(self, pts, couleur=None, w=None, lisse=True, masque=True, encre=True, fond=None):
        c = self.nom(couleur) or "#FFFFFF"
        self.aplat(pts, c, lisse)
        if encre:
            self.contour(pts, w=w, lisse=lisse, couleur=melange(c, "#5B4A3F", .38))

    def svg_image(self):
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" width="{self.w:.0f}" height="{self.h:.0f}">',
               f'<rect width="{self.w:.0f}" height="{self.h:.0f}" fill="{PAPIER}"/>', fond_svg(self.w, self.h)]
        for genre, geo, coul, *reste in self.couches:
            if genre == "brut":
                out.append(geo)
            elif genre == "image64":
                x, y, l, h = geo
                out.append(f'<image x="{x}" y="{y}" width="{l}" height="{h}" href="data:image/png;base64,{coul}"/>')
            elif genre == "texte":
                x, y, s, taille, poids, ancre, police = geo
                out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{police}" font-size="{taille:.1f}" font-weight="{poids}" '
                           f'text-anchor="{ancre}" fill="{coul}">{s}</text>')
            elif genre == "ligne":
                w, ferme = reste
                out.append(f'<path d="{trace(geo, ferme)}" fill="none" stroke="{coul}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
            elif genre == "papier" and self.bande(geo):
                if self.cache_la_scene(geo):           # un carton : la scène s'efface, le fond peint revient, même après une feuille
                    out[2:] = [fond_svg(self.w, self.h)]
            else:
                if genre == "aplat" and self.bande(geo) and self.cache_la_scene(geo):      # une feuille en gros plan : le papier seul autour
                    out[2:] = [fond_svg(self.w, self.h, "uni-")]
                out.append(f'<path d="{trace(geo, True)}" fill="{PAPIER if genre == "papier" and coul == "#FFFFFF" and self.bande(geo) else coul}"/>')
        return "\n".join(out + ["</svg>"])

    def bande(self, geo):
        """Les bandes de papier blanc des vidéos au feutre, d'un bord à l'autre : le décor peint n'en a pas besoin."""
        g = np.asarray(geo, float)
        return np.ptp(g[:, 0]) >= self.w - 1

    def cache_la_scene(self, geo):
        g = np.asarray(geo, float)
        return np.ptp(g[:, 1]) > .5 * self.h


def lisser(pts, ferme):
    """Une courbe par les points. Un long côté droit reste droit : 2 points de plus, près de ses bouts, l'empêchent de déborder."""
    p = np.asarray(pts, float)
    q = np.vstack([p, p[:1]]) if ferme else p
    d = np.linalg.norm(np.diff(q, axis=0), axis=1)
    out, seuil = [], 3 * np.median(d)
    for a, b, l in zip(q, q[1:], d):
        out.append(a)
        if l > seuil and len(p) > 8:
            out += [a + (b - a) * .04, a + (b - a) * .96]
    return catmull(np.array(out if ferme else out + [q[-1]]), closed=ferme)


def trace(pts, ferme):
    pts = np.asarray(pts, float)
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if ferme else "")


@lru_cache(None)
def fond_svg(w, h, sorte=""):
    b = io.BytesIO()
    Image.open(os.path.join(LUTINS, f"fond-{sorte}{'large' if w > h else 'portrait'}.webp")).convert("RGB").save(b, "PNG", compress_level=1)
    return f'<image x="0" y="0" width="{w:.0f}" height="{h:.0f}" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'


# ====================================================================== les personnes

@lru_cache(None)
def places(nom):
    with open(os.path.join(LUTINS, nom + ".json")) as f:
        return json.load(f)


@lru_cache(256)
def lutin(nom, boite, L, H, e):
    """Une image rangée sur une page L x H, réduite à l'échelle e, couleurs déjà multipliées par la transparence."""
    im = Image.new("RGBA", (L, H))
    im.paste(Image.open(os.path.join(LUTINS, nom + ".webp")).convert("RGBA"), tuple(int(v) for v in boite[:2]))
    a = np.asarray(im.convert("RGBa").resize((int(round(L * e)), int(round(H * e))), Image.LANCZOS), np.float32) / 255
    a.setflags(write=False)
    return a


def poser(page, a, part=1.0):
    page *= 1 - a[..., 3:] * part
    page += a * part


def flou(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def teinte_(couleur, a):
    """Un voile d'une couleur, de transparence `a` (hauteur, largeur, 1)."""
    return np.dstack([np.broadcast_to(rvb(couleur).astype(np.float32) / 255, (*a.shape[:2], 3)) * a, a])


def personne(d, L, H, e):
    """(l'image entière, la part au-dessus de la table) d'une personne : geste, mine, et le geste d'avant qui s'efface."""
    qui, geste = d["qui"], d.get("geste", "posees")
    avant, part = d.get("avant") or (geste, 1.0)
    out = []
    for quoi in ("image", "table"):
        suffixe = "" if quoi == "image" else "-table"
        if quoi not in places(f"{qui}-{geste}"):             # debout, ou assis sans table : rien ne passe devant
            continue
        a = lutin(f"{qui}-{geste}{suffixe}", tuple(places(f"{qui}-{geste}")[quoi]), L, H, e)
        if avant != geste and quoi in places(f"{qui}-{avant}"):
            a = a * part + lutin(f"{qui}-{avant}{suffixe}", tuple(places(f"{qui}-{avant}")[quoi]), L, H, e) * (1 - part)
        out.append(a.copy())
    famille = places(f"{qui}-{geste}").get("famille", "")
    if famille == "marche":                                  # en marchant, elle garde la mine peinte avec elle
        return out
    m = places(f"{qui}-{famille}mines")
    yeux = "fermes" if d.get("yeux") in ("fermes",) or d.get("cligne") else "ouverts"
    sourcils = d.get("sourcils", "calmes")
    if yeux == "fermes" and sourcils in ("hauts", "un_haut"):
        sourcils = "calmes"
    for piece in (f"haut-{sourcils}-{yeux}", f"bouche-{d.get('bouche', 'neutre')}"):
        if piece in m:
            poser(out[0], lutin(f"{qui}-{famille}{piece}", tuple(m[piece]), L, H, e))
    if d.get("hoche"):                                       # la tête descend un peu, le cou se tasse
        menton = places(f"{qui}-{geste}")["tete"][1] + 84
        u = np.clip((menton + 55 - np.arange(out[0].shape[0], dtype=np.float32)[:, None] / e) / 75, 0, 1)
        out[0] = glisser(out[0], 11 * d["hoche"] * e * np.broadcast_to(u * u * (3 - 2 * u), out[0].shape[:2]), 0)
    return out


def image_de(page):
    """La page en image à fond transparent."""
    a = page[..., 3:]
    c = np.dstack([np.clip(page[..., :3] / np.maximum(a, 1e-4), 0, 1) * (a > 0), a])
    return Image.fromarray((np.clip(c, 0, 1) * 255 + .5).astype(np.uint8), "RGBA")


def ombre_au_sol(page, e, sol, *ellipses):
    """Les ombres au sol, en pixels des lutins : (milieu, demi-largeur, demi-hauteur)."""
    h, l = page.shape[:2]
    im = Image.new("L", (l, h), 0)
    d = ImageDraw.Draw(im)
    for x, rx, ry in ellipses:
        d.ellipse(((x - rx) * e, (sol - ry) * e, (x + rx) * e, (sol + ry) * e), fill=255)
    poser(page, teinte_("#5F8294", flou(np.asarray(im, np.float32) / 255, 9 * e)[..., None] * .42))


def mains_dessus(page, mains, plateau, e):
    """L'ombre des mains sur le plateau, puis les mains."""
    a = np.roll(flou(mains[..., 3], 6 * e), int(round(7 * e)), 0)[..., None] * .35 * plateau[..., 3:]
    poser(page, teinte_("#6B4A2E", a))
    poser(page, mains)


def depasse(qui):
    """Ce qui dépasse du haut de la page, un chignon : sa boîte, ou rien."""
    return tuple(places(f"{qui}-dessus")["image"]) if os.path.exists(os.path.join(LUTINS, f"{qui}-dessus.json")) else None


def poser_dessus(t, d, e, gx, gy, L, sens):
    """Pose le chignon au ras de l'image, dont le haut est en gy."""
    b = depasse(d["qui"]) if d.get("present", True) else None
    if b:
        l, h = (b[2] - b[0]) * e, -b[1] * e
        im = Image.open(os.path.join(LUTINS, f"{d['qui']}-dessus.webp")).convert("RGBA").resize((round(l * 2), round(h * 2)), Image.LANCZOS)
        t.image(im if sens > 0 else im.transpose(Image.FLIP_LEFT_RIGHT), gx + (b[0] if sens > 0 else L - b[2]) * e, gy + b[1] * e, l, h)


def sommet(d, e, gx, gy, L, sens):
    """(x, haut, rayon) de la tête à l'écran : la bulle y mène, les traits de tension l'entourent."""
    pl = places(f"{d['qui']}-{d.get('geste', 'posees')}")
    x, y, k, _ = pl["tete"]
    haut = pl["image"][1] if pl.get("famille") != "debout" or d.get("geste") != "debout_montre_haut" else y - 190 * k
    haut = (depasse(d["qui"]) or (0, haut))[1]
    x = x if sens > 0 else L - x
    return gx + x * e, gy + haut * e, (y + 84 * k - haut) / 2 * e


# Le geste demandé par un script (« parle », « montre ») et l'image qui le montre, selon la tenue de la personne.
TENUES = dict(table={}, assis=dict(posees="genoux", parle="explique", propose="explique", montre="explique", serrees="genoux"),
              carte=dict(posees="carte", parle="carte", propose="carte"), ecrit=dict(posees="ecrit", parle="carte", propose="carte"),
              tel=dict(posees="telephone"),
              debout=dict(posees="debout", parle="debout_parle", propose="debout_propose", montre="debout_montre", montre_haut="debout_montre_haut", serrees="debout_serrees"))


def tenue(d, quoi):
    """Les mêmes réglages, avec les gestes de cette tenue."""
    v = TENUES[quoi]
    d = dict(d, geste=v.get(d.get("geste", "posees"), d.get("geste", "posees")))
    if d.get("avant"):
        d["avant"] = (v.get(d["avant"][0], d["avant"][0]), d["avant"][1])
    return d


PAS = ("debout_marche1", "debout", "debout_marche2", "debout")   # un cycle de 2 pas


def une_personne(t, d, x, sol, e, sens=1, chaise=False):
    """Une personne seule, debout ou assise, le bassin en x, les pieds sur `sol` ; sens -1 : tournée vers la gauche.
    d["marche"], de 0 à 1 : où elle en est de ses 2 pas. Rend (x, haut) de sa tête."""
    if d.get("marche") is not None:
        d = dict(d, geste=PAS[int(d["marche"] * 4) % 4], avant=None)
    pl = places(f"{d['qui']}-{d.get('geste', 'posees')}")
    y_sol = pl.get("sol", SOL)
    L, H = 1120, y_sol + 95
    page = np.zeros((int(round(H * e)), int(round(L * e)), 4), np.float32)
    ombre_au_sol(page, e, y_sol, (445, 320, 44) if chaise else (440, 190, 34))
    if chaise:
        poser(page, lutin("chaise", tuple(places("mobilier")["chaise"]), L, H, e))
    corps = personne(d, L, H, e)[0]
    poser(page, respirer(corps, d, e) if "air" in d else corps)
    gx, gy = round(x - (430 if sens > 0 else L - 430) * e), round(sol - y_sol * e)
    t.image(image_de(page if sens > 0 else page[:, ::-1]), gx, gy, page.shape[1], page.shape[0])
    return marque_tete(t, d, sommet(d, e, gx, gy, L, sens), sens)


def glisser(a, dx, axe):
    """L'image décalée de dx pixels le long d'un axe, dx changeant d'un point à l'autre."""
    n = a.shape[axe]
    rang = np.arange(n, dtype=np.float32).reshape((-1, 1) if axe == 0 else (1, -1))
    s = np.clip(rang - dx, 0, n - 1.001)
    i = s.astype(int)
    f = (s - i)[..., None]
    return np.take_along_axis(a, i[..., None], axe) * (1 - f) + np.take_along_axis(a, i[..., None] + 1, axe) * f


def respirer(a, d, e):
    """Une personne assise qui respire : d["air"], de 0 à 1, pousse le ventre vers l'avant ; d["monte"], de 0 à 1, lève les épaules."""
    y, x = np.mgrid[:a.shape[0], :a.shape[1]].astype(np.float32) / e
    doux = lambda u: np.clip(u, 0, 1) ** 2 * (3 - 2 * np.clip(u, 0, 1))
    ventre = 24 * d["air"] * np.exp(-((y - 590) / 88) ** 2) * doux((x - 330) / 190) * doux((690 - x) / 110)
    epaules = -16 * d.get("monte", 0) * doux((y - 222) / 50) * doux((520 - y) / 200)
    return glisser(glisser(a, ventre * e, 1), epaules * e, 0)


def marque_tete(t, d, s, sens):
    t.tetes_dessinees = [*getattr(t, "tetes_dessinees", []), (s[0], s[1] + s[2], s[2])]
    if d.get("tension"):
        tension(t, s[0], s[1] + s[2], s[2], -sens)
    if d.get("souffle"):                                       # l'air qui sort, devant la bouche, et qui avance
        x, y, r, f = s[0] + sens * s[2] * .90, s[1] + s[2] * 1.60, s[2], .5 * d.get("ph", 0)
        for k, dy in enumerate((-.20, .02, .24)):
            t.trait([(x + sens * r * (u + f), y + r * (dy * (1 + (u + f) * .5) + .05 * np.sin(6 * u + k))) for u in np.linspace(.05, .62 - .1 * (k != 1), 7)], w=3.0, couleur="#7FA9C4")
    if d.get("larmes"):                                        # 2 larmes sur la joue
        for u, v in ((.20, 1.42), (.27, 1.68)):
            x, y, r = s[0] + sens * s[2] * u, s[1] + s[2] * v, s[2] * .066
            t.aplat([(x, y - 1.7 * r), (x + .75 * r, y - .2 * r), (x + .6 * r, y + .75 * r), (x, y + r), (x - .6 * r, y + .75 * r), (x - .75 * r, y - .2 * r)], "#6FA8CC")
    if d.get("inspire"):                                       # l'air qui entre par le nez : 2 flèches courtes
        r, f = s[2], .35 * d.get("ph", 0)
        for dy0, dy1 in ((.72, .36), (1.10, .62)):
            x1, x0 = s[0] + sens * r * (1.06 - f * .5), s[0] + sens * r * (1.72 - f)
            y0_, y1_ = s[1] + r * (1.0 + dy0 - .10 * f), s[1] + r * (1.0 + dy1)
            t.trait([(x0, y0_), (x1, y1_)], w=3.0, lisse=False, couleur="#7FA9C4")
            a = np.arctan2(y1_ - y0_, x1 - x0)
            t.trait([(x1 + .16 * r * np.cos(a + k), y1_ + .16 * r * np.sin(a + k)) for k in (2.5,)] + [(x1, y1_)] + [(x1 + .16 * r * np.cos(a - 2.5), y1_ + .16 * r * np.sin(a - 2.5))], w=3.0, lisse=False, couleur="#7FA9C4")
    return s[0], s[1]


def au_bureau(t, d, x, sol, e, sens=1, sur_bureau=None):
    """Une personne assise au bout de son bureau. sur_bureau(t, x0, x1, yc, b, R) dessine ce qui est posé dessus, sous ses mains :
    x0 < x1, les bouts du plateau à l'écran, yc son milieu, b sa demi-profondeur, R l'unité des objets dessinés (100 cm = R x 100 CM)."""
    from objets import CM
    mb = places("mobilier")
    L, H = 2060, 1310
    page = np.zeros((int(round(H * e)), int(round(L * e)), 4), np.float32)
    ombre_au_sol(page, e, SOL, (445, 320, 44), (1560, 330, 40))
    poser(page, lutin("chaise", tuple(mb["chaise"]), L, H, e))
    corps = personne(d, L, H, e)
    bureau = lutin("bureau", tuple(mb["bureau"]), L, H, e)
    poser(page, corps[0])
    poser(page, bureau)
    gx, gy = round(x - (430 if sens > 0 else L - 430) * e), round(sol - SOL * e)
    coins = np.array(mb["bureau_dessus"]) * e
    if sens < 0:
        coins[:, 0] = L * e - coins[:, 0]
    dessus = page if sur_bureau is None else np.zeros_like(page)
    if sur_bureau is not None:
        t.image(image_de(page if sens > 0 else page[:, ::-1]), gx, gy, page.shape[1], page.shape[0])
        y0, y1 = coins[:, 1].min(), coins[:, 1].max()
        sur_bureau(t, gx + coins[:, 0].min(), gx + coins[:, 0].max(), gy + (y0 + y1) / 2, (y1 - y0) / 2, e * PXM / (100 * CM))
    if len(corps) > 1:
        mains_dessus(dessus, corps[1], bureau, e)
    t.image(image_de(dessus if sens > 0 else dessus[:, ::-1]), gx, gy, page.shape[1], page.shape[0])
    return marque_tete(t, d, sommet(d, e, gx, gy, L, sens), sens)


def meuble(t, nom, x, sol, e, sens=1):
    """Le bureau ou le comptoir seul, son milieu en x. Rend (x0, x1, yc, b) de son dessus, comme pour `au_bureau`."""
    mb = places("mobilier")
    L, H = 2060, 1310
    page = np.zeros((int(round(H * e)), int(round(L * e)), 4), np.float32)
    coins = np.array(mb[nom + "_dessus"]) * e
    milieu, demi = (coins[:, 0].min() + coins[:, 0].max()) / 2, np.ptp(coins[:, 0]) / 2
    ombre_au_sol(page, e, mb[nom][3] - 12, (milieu / e, demi / e * .96, 36))
    poser(page, lutin(nom, tuple(mb[nom]), L, H, e))
    if sens < 0:
        page, milieu = page[:, ::-1], L * e - milieu
    gx, gy = round(x - milieu), round(sol - SOL * e)
    t.image(image_de(page), gx, gy, page.shape[1], page.shape[0])
    y0, y1 = coins[:, 1].min(), coins[:, 1].max()
    return gx + milieu - demi, gx + milieu + demi, gy + (y0 + y1) / 2, (y1 - y0) / 2


def bulles_des_gens(t, liste, haut0, pas, zone, tb, equilibre=False, pose=None, marge=44):
    """liste : (qui, texte, (x, haut de sa tête)[, rang]), une ligne par bulle : elles ne se recouvrent pas.
    pose : sur le téléphone, la bulle se pose à cette distance au-dessus de la tête, quel que soit son nombre de lignes.
    marge : plus grande, une bulle garde son nombre de lignes quand son texte grossit sur le téléphone."""
    import appel_saed as base
    from outils import coupe, largeur
    for i, (qui, txt, (x, yt), *r) in enumerate(liste):
        zw = zone[1] - zone[0]
        lb = min(zw, largeur(txt, tb, 600) + 56)
        if lb >= zw:
            n = len(coupe(txt, tb, zw - 36, 600))
            while lb > 200 and len(coupe(txt, tb, lb - marge, 600)) == n:
                lb -= 8
        x0 = min(max(zone[0], x - lb / 2), zone[1] - lb)
        haut = haut0 + (r[0] if r else i) * pas
        if t.h > t.w:
            ts = round(tb * 1.17)                            # les mêmes tailles que bulle_auto sur un téléphone
            hb = ts * (.75 + 1.22 * len(coupe(txt, ts, min(t.w - 48, (lb - 36) * 1.17 + 36) - 36, 600)))
            if pose is not None:
                haut = yt - pose - hb
            elif len(liste) == 1:                            # la pointe se voit toujours : 16 pixels au moins
                haut = min(haut, yt - 6 - 16 - hb)
        base.bulle_auto(t, x0, x0 + lb, haut, (x, yt - 6), claire(qui), txt, tb, 3.0, equilibre=equilibre)


# ====================================================================== à table, en réunion

def table_peinte(t, fmt, gauche, droite, bulles, horloge_=None, sur_table=None, affiche=False, haut_bulles=None, pas_bulles=None, fond=None):
    """Deux personnes face à face à la table ronde. gauche, droite : leurs réglages (`qui`, geste, bouche, sourcils, present) ;
    bulles : [(côté, texte)] ; sur_table(t, x, yc, b, R, w) dessine ce qui est posé sur la table. Rend {côté: (x, haut) de la tête}."""
    from objets import CM
    mb = places("mobilier")
    L, H = int(round(2 * mb["milieu_table"][0])), 1310          # le milieu du plateau au milieu de la page
    y0, W = fmt.scene[0], fmt.W
    if fmt.nom == "large":
        e, sol, tb, haut0, pas_l, zone = .325, 583, 22, y0 + 10, 54, (30, W - 30)
        if horloge_:
            horloge_(t, 1140, y0 + 106, 34)
    else:
        e, sol, tb, haut0, pas_l, zone = .378, 896, 23, y0 + 130, 84, (24, W - 24)
        if horloge_ and not affiche:
            horloge_(t, W - 86, y0 + 74, 36)
    haut0, pas_l = haut_bulles if haut_bulles is not None else haut0, pas_bulles or pas_l
    l, h = int(round(L * e)), int(round(H * e))
    gx, gy = round(W / 2 - l / 2), round(sol - SOL * e)
    yc, R = gy + mb["milieu_table"][1] * e, e * PXM / (100 * CM)
    if fond:
        fond(t, W / 2, yc, R)
    page = np.zeros((h, l, 4), np.float32)
    cx, cy = mb["pied_table"]
    ombre_au_sol(page, e, SOL, (430 + 20, 325, 46), (L - 450, 325, 46))
    ombre_au_sol(page, e, cy + 16, (cx + 5, 295, 36))
    chaise, table = lutin("chaise", tuple(mb["chaise"]), L, H, e), lutin("table", tuple(mb["table"]), L, H, e)
    poser(page, chaise)
    poser(page, chaise[:, ::-1])
    cotes = (("gauche", gauche, 1), ("droite", droite, -1))
    gens = [[x[:, ::sens] for x in personne(d, L, H, e)] for _, d, sens in cotes if d.get("present", True)]
    for entier, _ in gens:
        poser(page, entier)
    poser(page, table)
    dessus = page if not sur_table else np.zeros_like(page)
    for _, mains in gens:
        mains_dessus(dessus, mains, table, e)
    for _, d, sens in cotes:
        poser_dessus(t, d, e, gx, gy, L, sens)
    t.image(image_de(page), gx, gy, l, h)
    if sur_table:
        demi = (max(y for _, y in mb["plateau"]) - min(y for _, y in mb["plateau"])) / 2
        sur_table(t, W / 2, yc, demi * e, R, 2.6)
        t.image(image_de(dessus), gx, gy, l, h)
    tetes = {}
    for cote, d, sens in cotes:
        s = sommet(d, e, gx, gy, L, sens)
        tetes[cote] = marque_tete(t, d, s, sens) if d.get("present", True) else s[:2]
    bulles_des_gens(t, [((gauche if cote == "gauche" else droite)["qui"], txt, tetes[cote]) for cote, txt in bulles], haut0, pas_l, zone, tb)
    return tetes


def equipe_peinte(t, fmt, assis, debout, bulles, tableau, affiche=False, tableau_haut=False):
    """Une réunion : des personnes assises, tournées vers le tableau et vers la personne debout, qui le montre.
    assis : réglages des personnes, de gauche à droite ; debout : ceux de la personne debout ; chacun avec `qui`.
    tableau(t, x0, y0, x1, y1, taille) dessine le tableau, plus grand si tableau_haut ; bulles : {qui: texte}."""
    y0, W, n = fmt.scene[0], fmt.W, len(assis)
    if fmt.nom == "large":
        e, sol, tb, haut0, pas_l, zone = (.285, 583, 21, y0 + 12, 56, (24, W - 24)) if n < 3 else (.270, 583, 21, y0 + 12, 56, (24, W - 24))
        xs = [150, 372] if n < 3 else [104, 274, 444]
        xd, tab = 1120, ((566, y0 + 176, 884, y0 + 410, 21) if n < 3 else (620, y0 + 176, 900, y0 + 396, 21))
    else:
        e, sol, tb, haut0, pas_l, zone = .235 if n < 3 else .225, 896, 23, 0, 0, (24, W - 24)
        xs = [88, 268] if n < 3 else [74, 214, 354]
        dy = 130 if affiche else 0
        xd, tab = 604, (W * .13, y0 + 22 + dy, W * .87, y0 + 244 + dy, 24)
    if tableau_haut and fmt.nom == "large":
        tab = (tab[0] - 6, y0 + 132, tab[2] + 6, y0 + 442, 19)
    tableau(t, *tab)
    tetes = {}
    for d, x in zip(assis, xs):
        tetes[d["qui"]] = une_personne(t, tenue(d, "assis"), x, sol, e, 1, chaise=True)
    d = dict(debout)
    if fmt.nom != "large":                                      # le tableau est au-dessus : le bras se lève vers lui
        haut = lambda g: "montre_haut" if g == "montre" else g
        d = dict(d, geste=haut(d.get("geste", "posees")), **({"avant": (haut(d["avant"][0]), d["avant"][1])} if d.get("avant") else {}))
    tetes[d["qui"]] = une_personne(t, tenue(d, "debout"), xd, sol, e, -1)
    dits = [q for q in (d["qui"], *(a["qui"] for a in assis)) if q in bulles]
    if fmt.nom == "large":
        for q in dits:                                          # la bulle d'une personne assise s'arrête avant le tableau
            bulles_des_gens(t, [(q, bulles[q], tetes[q], 0 if q == d["qui"] or d["qui"] not in bulles else 1)], haut0, pas_l,
                            zone if q == d["qui"] else (zone[0], tab[0] - 22), tb)
    else:                                                       # chaque bulle au-dessus de sa tête ; celle d'une personne assise s'arrête avant l'autre
        for q in dits:
            bulles_des_gens(t, [(q, bulles[q], tetes[q])], 0, 0, zone if q == d["qui"] else (24, 462), tb, pose=30)
    return tetes


def appel_peint(t, fmt, gauche, droite, lieux, bulles, bureaux, murs=(None, None), affiche=False, marge=44):
    """Un appel, l'écran partagé en 2 : chacun à son bureau, le téléphone à l'oreille, côte à côte ou l'un sous l'autre.
    lieux : les 2 noms de lieu, en haut, ou au bout du bureau sur le téléphone, où la bulle prend tout le haut ; bulles : {qui: texte} ;
    bureaux[i](t, x0, x1, yc, b, R) : ce qui est posé sur le bureau ; murs[i](t, x0, x1, y) : ce qui se voit au-dessus, jusqu'à y.
    affiche : le titre prend le haut de l'image, les lieux descendent."""
    from outils import coupe_egale
    (y0, y1), W, grand = fmt.scene, fmt.W, fmt.nom == "large"
    for i, (d, sens) in enumerate(((gauche, 1), (droite, -1))):
        d = tenue(d, "tel")
        if grand:
            e, tb, mid, sol, ya = .285, 21, W / 2, 583, y0
            x, zone = (104, (24, mid - 24)) if i == 0 else (W - 104, (mid + 24, W - 24))
        else:
            e, tb, mid = .220, 22, (y0 + y1) / 2
            ya, sol = (y0, mid - 18) if i == 0 else (mid, y1 - 18)
            x, zone = (84, (24, W - 24)) if i == 0 else (W - 84, (24, W - 24))
        if i == 0:
            t.trait([(mid, y0 + 10), (mid, y1 - 10)] if grand else [(14, mid), (W - 14, mid)], w=1.8, lisse=False, couleur="#9DB0A6")
        with graine_fixe(t, 13 + i):
            if grand:
                texte(t, 30 if i == 0 else W - 30, ya + (98 if affiche else 32), lieux[i], 20, 700, "start" if i == 0 else "end")
            else:
                lignes = coupe_egale(lieux[i], 22, 190, 700) if lieux[i] else []
                for j, l in enumerate(lignes):
                    texte(t, W - 30 if i == 0 else 30, sol - 74 + (j - len(lignes) / 2) * 27, l, 22, 700, "end" if i == 0 else "start")
        if murs[i]:
            bords = sorted((x + sens * .30 * PXM * e, x + sens * 1.72 * PXM * e))
            murs[i](t, *bords, sol - 795 * e)
        tete = au_bureau(t, d, x, sol, e, sens, bureaux[i])
        if d["qui"] in bulles:
            bulles_des_gens(t, [(d["qui"], bulles[d["qui"]], tete)], ya + (46 if grand else 8), 0, zone, tb, equilibre=True, marge=marge)


def tension(t, x, y, r, sens):
    """3 traits courts derrière la tête : la personne est tendue."""
    for a in (200, 225, 250):
        a = np.radians(a)
        u = np.array((-np.cos(a) * sens, np.sin(a)))
        t.trait([(x + u[0] * r * 1.22, y + u[1] * r * 1.22), (x + u[0] * r * 1.52, y + u[1] * r * 1.52)], w=4.2, lisse=False, couleur=CORAIL)


# ====================================================================== le film

def vivants(st):
    """Les personnes de l'état d'une image, par leur nom : au premier rang, dans `v` ou dans `personnes`."""
    out = {}
    for rang in (st, st.get("v"), st.get("personnes")):
        if isinstance(rang, dict):
            out.update({k: d for k, d in rang.items() if isinstance(d, dict) and "bouche" in d})
    return out


def animer(mod, i, fmt_nom, montre=None):
    """L'état de l'image i de l'histoire, avec ce qui fait vivre les personnes : un clignement, et 3 images pour passer d'un
    geste au suivant. `montre` : le numéro de l'image dans la vidéo, pour que les yeux clignent aussi pendant une pause."""
    montre = i if montre is None else montre
    st = mod.etat(i, fmt_nom)
    for cle, d in vivants(st).items():
        if (montre + 23 * (sum(map(ord, cle)) % 3)) % 47 < 2:
            d["cligne"] = True
        for k in (1, 2, 3):
            if i < k:
                break
            s = mod.etat(i - k, fmt_nom)
            v = vivants(s).get(cle)
            if s.get("plan") != st.get("plan") or s.get("carton") or v is None:
                break
            if v.get("geste", "posees") != d.get("geste", "posees"):
                d["avant"] = (v.get("geste", "posees"), k / 4)
                break
    return st


def version(mod):
    h = hashlib.md5()
    for f in [mod.__file__, *(os.path.join(ICI, n) for n in ("gouache.py", "outils.py", "appel_saed.py")), os.path.join(ART, "objets.py"),
              *sorted(os.path.join(LUTINS, n) for n in os.listdir(LUTINS))]:
        with open(f, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:10]


def rendre(tache):
    """Une image de la vidéo. `tache` : (module, format, état, chemin)."""
    nom, fmt_nom, st, png = tache
    if os.path.exists(png):
        return png
    t = sys.modules[nom].dessiner(fmt_nom, st, 7)
    tmp = png[:-4] + ".tmp.png"
    subprocess.run(["rsvg-convert", "--unlimited", "-o", tmp], input=t.svg_image().encode(), check=True)
    os.replace(tmp, png)
    return png


def video(mod, fmt_nom, travailleurs=3):
    suite_histoire, v = rythme(mod), version(mod)
    n = len(suite_histoire)
    dossier = os.path.join(tempfile.gettempdir(), "videos-gouache", mod.NOM, fmt_nom)
    os.makedirs(dossier, exist_ok=True)
    taches, suite = {}, []
    for montre, i in enumerate(suite_histoire):
        st = animer(mod, i, fmt_nom, montre)
        png = os.path.join(dossier, hashlib.md5(f"{v}|{json.dumps(st, sort_keys=True)}".encode()).hexdigest()[:16] + ".png")
        suite.append(png)
        taches.setdefault(png, (mod.__name__, fmt_nom, st, png))
    print(f"{mod.NOM} {fmt_nom} : {n} images, {len(taches)} différentes", flush=True)
    with ProcessPoolExecutor(travailleurs) as ex:
        list(ex.map(rendre, taches.values(), chunksize=4))
    seq = dossier + "-suite"
    shutil.rmtree(seq, ignore_errors=True)
    os.makedirs(seq)
    for i, png in enumerate(suite):
        os.link(png, os.path.join(seq, f"{i:05d}.png"))
    base = os.path.join(SORTIE, mod.NOM + ("" if fmt_nom == "large" else "-portrait"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(seq, "%05d.png"), "-c:v", "libx264",
                    "-preset", "slow", "-crf", "23", "-pix_fmt", "yuv420p", "-tune", "animation", "-movflags", "+faststart", base + ".tmp.mp4"], check=True)
    os.replace(base + ".tmp.mp4", base + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", suite[0], "-q:v", "3", base + ".jpg"], check=True)
    print(f"  {base}.mp4 ({os.path.getsize(base + '.mp4') / 1e6:.1f} Mo)", flush=True)


def lancer(mod):
    """La ligne de commande d'une vidéo, depuis la racine du dépôt :
      python3 tools/art/videos/<nom>.py                     les 2 formats, puis public/videos/
      python3 tools/art/videos/<nom>.py --images 5,20       images fixes à ces secondes, sans vidéo"""
    ap = argparse.ArgumentParser()
    ap.add_argument("--format", choices=["large", "portrait", "tous"], default="tous")
    ap.add_argument("--images", help="secondes, séparées par des virgules : images fixes seulement")
    ap.add_argument("--dossier", default=os.path.join(tempfile.gettempdir(), "videos-gouache-images"))
    a = ap.parse_args()
    polices()
    for f in ["large", "portrait"] if a.format == "tous" else [a.format]:
        if not a.images:
            video(mod, f)
            continue
        os.makedirs(a.dossier, exist_ok=True)
        for ts in map(float, a.images.split(",")):
            png = os.path.join(a.dossier, f"{mod.NOM}-{f}-{ts:05.1f}.png")
            if os.path.exists(png):
                os.remove(png)
            print(rendre((mod.__name__, f, animer(mod, rythme(mod)[int(round(ts * FPS))], f, int(round(ts * FPS))), png)))
