"""Outils communs aux contrôles en images. Python 3 + Playwright."""
import os
import shutil

# Familles d'écrans, en pixels CSS. Pour les téléphones, la hauteur est la partie visible
# (barres du navigateur déduites), pas l'écran entier que donnent les statistiques.
# Détail et sources : references/responsive-tous-ecrans.md.
FAMILLES = {
    "tres-petits": [(320, 568), (320, 256)],
    "telephones": [(360, 640), (360, 780), (375, 667), (384, 832), (393, 659), (412, 839), (430, 739)],
    "telephones-horizontal": [(667, 375), (740, 340), (844, 390)],
    "pliables": [(344, 882), (690, 830)],
    "petites-tablettes": [(600, 960), (712, 1138)],
    "tablettes": [(768, 1024), (810, 1080), (834, 1194), (1024, 768), (1180, 820), (1366, 1024)],
    "fenetres-partagees": [(683, 700), (960, 1000), (1024, 700)],
    "portables": [(1280, 720), (1366, 625), (1366, 768), (1440, 900), (1536, 864), (1600, 900)],
    "bureau": [(1920, 1080), (1920, 1200)],
    "grands": [(2560, 1440), (3440, 1440), (3840, 2160)],
}

# Familles où l'on touche l'écran du doigt.
TACTILES = {"tres-petits", "telephones", "telephones-horizontal", "pliables", "petites-tablettes", "tablettes"}

# Matrice par défaut : au moins une taille par famille.
TAILLES = [
    (320, 568), (360, 780), (393, 659), (430, 739), (844, 390), (344, 882), (690, 830),
    (768, 1024), (1024, 768), (960, 1000), (1280, 720), (1366, 625), (1536, 864),
    (1920, 1080), (2560, 1440), (3440, 1440),
]

_FAMILLE_DE = {t: nom for nom, liste in FAMILLES.items() for t in liste}


def lancer(p):
    """Chrome du système s'il existe, sinon le Chromium de Playwright."""
    for chemin in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(chemin):
            return p.chromium.launch(executable_path=chemin)
    found = shutil.which("google-chrome") or shutil.which("chromium")
    return p.chromium.launch(executable_path=found) if found else p.chromium.launch()


def adresse(base, vue):
    base = base if base.endswith("/") else base + "/"
    return base + (f"#{vue}" if vue else "")


def tailles(texte):
    """Liste de tailles (largeur, hauteur).

    « » : matrice par défaut ; « toutes » : toutes les familles ;
    « telephones,tablettes » : ces familles ; « 390x844,1366x768 » : ces tailles.
    Les trois formes se mélangent : « pliables,1100x700 ».
    """
    if not texte:
        return list(TAILLES)
    if texte.strip() == "toutes":
        return [t for liste in FAMILLES.values() for t in liste]
    res = []
    for morceau in texte.split(","):
        morceau = morceau.strip().lower()
        if morceau in FAMILLES:
            res.extend(FAMILLES[morceau])
        elif morceau:
            res.append(tuple(int(v) for v in morceau.split("x")))
    return list(dict.fromkeys(res))


def tactile(w, h):
    """Vrai si la taille appartient à une famille tactile ; sinon, devine par la largeur."""
    famille = _FAMILLE_DE.get((w, h))
    if famille:
        return famille in TACTILES
    return w < 900


def contexte(navigateur, w, h, sombre=False, echelle=None):
    """Contexte Playwright réglé pour la taille : doigt, téléphone, densité de pixels."""
    doigt = tactile(w, h)
    telephone = doigt and min(w, h) < 600
    reglages = {
        "viewport": {"width": w, "height": h},
        "color_scheme": "dark" if sombre else "light",
        "has_touch": doigt,
        "is_mobile": telephone,
    }
    if echelle or telephone:
        reglages["device_scale_factor"] = echelle or 3
    ctx = navigateur.new_context(**reglages)
    # Le site s'ouvre en clair par défaut, quel que soit le système : le thème sombre se choisit dans la page.
    ctx.add_init_script("try { localStorage.setItem('theme', '%s'); } catch (e) {}" % ("sombre" if sombre else "clair"))
    return ctx
