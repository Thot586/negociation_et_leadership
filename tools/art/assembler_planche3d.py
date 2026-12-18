"""Assemble la planche de référence 3D (rendus de planche3d.py) avec titres et légendes."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DOS = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/planche3d")
SORTIE = sys.argv[2] if len(sys.argv) > 2 else str(DOS / "planche-3d.png")
FOND = (250, 250, 249)
ENCRE = (20, 24, 24)
GRIS = (90, 96, 104)


def police(taille, gras=False):
    for nom in (["/root/.fonts/Bricolage-latin.ttf"] if gras else []) + ["/root/.fonts/AtkinsonNext-latin.ttf",
                                                                                  "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if Path(nom).exists():
            f = ImageFont.truetype(nom, taille)
            try:
                f.set_variation_by_axes([700 if gras else 450])
            except Exception:
                pass
            return f
    return ImageFont.load_default()


def image(nom, h):
    im = Image.open(DOS / f"{nom}.png").convert("RGBA")
    # le sol capte un voile d'ombre presque nul sur toute sa surface : on l'efface, sinon le cadre se devine
    r_, g_, b_, a_ = im.split()
    a_ = a_.point(lambda v: 0 if v < 10 else min(255, round((v - 10) * 255 / 245)))
    im = Image.merge("RGBA", (r_, g_, b_, a_))
    fond = Image.new("RGBA", im.size, FOND + (255,))
    fond.alpha_composite(im)
    r = h / im.height
    return fond.convert("RGB").resize((round(im.width * r), h), Image.LANCZOS)


W = 1800
planche = Image.new("RGB", (W, 2600), FOND)
d = ImageDraw.Draw(planche)
y = 50
d.text((60, y), "Personnages en 3D : planche de référence", font=police(44, True), fill=ENCRE)
y += 64
d.text((60, y), "Humains stylisés, à la couleur de leur rôle : bleu ciel pour moi, lavande pour l'autre, vert sauge et jaune pour d'autres personnes.",
       font=police(24), fill=GRIS)
y += 70


def rangee(titre, sous_titre, items, h, legende_h=40):
    global y
    d.text((60, y), titre, font=police(34, True), fill=ENCRE)
    y += 46
    if sous_titre:
        d.text((60, y), sous_titre, font=police(22), fill=GRIS)
        y += 38
    ims = [(image(n, h), lbl) for n, lbl in items]
    total = sum(i.width for i, _ in ims)
    gap = max(10, (W - 120 - total) // max(1, len(ims) - 1)) if len(ims) > 1 else 0
    x = 60
    for im, lbl in ims:
        planche.paste(im, (x, y))
        f = police(22, True)
        tw = d.textlength(lbl, font=f)
        d.text((x + (im.width - tw) / 2, y + h + 8), lbl, font=f, fill=ENCRE)
        x += im.width + gap
    y += h + legende_h + 40


rangee("1. Les expressions", "Sourcils, paupières, bouche et regard bougent ensemble.",
       [("expr-attentif", "Attentif"), ("expr-content", "Content"), ("expr-inquiet", "Inquiet"), ("expr-fache", "Fâché"),
        ("expr-surpris", "Surpris"), ("expr-triste", "Triste"), ("expr-pensif", "Pensif"), ("expr-soulage", "Soulagé")], 200)
rangee("2. Les postures, pour raconter une scène fictive",
       "Elles montrent l'état que le cas décrit. Elles ne servent pas à deviner ce que pense quelqu'un : un geste n'a pas de sens fixe.",
       [("post-ecoute", "Écoute"), ("post-tendu", "Tendu"), ("post-affirme", "Affirmé, calme"), ("post-montre", "Montre"),
        ("post-pensif", "Pensif"), ("post-abattu", "Abattu")], 420)
rangee("3. Les mains", "Doigts articulés, pouce compris.",
       [("main-ouverte", "Ouverte"), ("main-poing", "Poing"), ("main-montre", "Montre"), ("main-detendue", "Détendue"),
        ("main-poignee", "Poignée de main : l'accord")], 260)
rangee("4. La scène de base et les objets", "Chaises de réunion, table, planche à pince et téléphone, à leurs vraies mesures.",
       [("scene-face-a-face", "Deux personnes face à face"), ("objets", "Les objets")], 470)
planche = planche.crop((0, 0, W, y + 10))
planche.save(SORTIE)
print(SORTIE, planche.size)
