"""Le rythme des vidéos pas à pas : le temps de lire, puis le geste à sa vitesse vraie.

Chaque script raconte son histoire image par image (`etat(i)`). Ici, on décide combien de temps chaque image de
l'histoire reste à l'écran. Un passage est une suite d'images qui montrent les mêmes mots. Il dure au moins :
un temps pour regarder, plus le temps de lire ses mots nouveaux. Le temps ajouté est une pause sur une image calme
du passage : les gestes, la marche et le souffle gardent leur vitesse.

Vitesse de lecture : 130 mots par minute. C'est le plafond des sous-titres éducatifs du premier niveau
(DCMP, Captioning Key, « Presentation Rate », https://dcmp.org/learn/captioningkey/601).

Commande, depuis la racine du dépôt :
  python3 tools/art/videos/rythme.py                 # la durée et les repères de chaque vidéo
  python3 tools/art/videos/rythme.py --detail NOM    # chaque passage : mots nouveaux, durée avant, durée après
  python3 tools/art/videos/rythme.py --verifie       # les repères des fiches et la durée des films suivent ce rythme
"""
from __future__ import annotations

import argparse
import functools
import glob
import importlib
import itertools
import json
import math
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(ICI), ICI]

FPS = 12
MOTS_PAR_SECONDE = 130 / 60
REGARDER = 1.0      # secondes pour regarder l'image avant de lire
RELIRE = 0.4        # part du temps pour un texte déjà vu plus tôt, qui revient
DECOR = 0.35        # part du temps pour un texte du décor (un écran, une feuille) : il se survole
ENSEMBLE = 0.9      # 2 changements séparés de moins de 0,9 s n'en font qu'un : une bulle et son sous-titre
AFFICHE = 6.0       # le titre et sa phrase
FIN = 12.0          # la dernière image reste affichée après la vidéo : inutile d'attendre plus
OUTILS = {"outils", "gouache", "rythme"}


def mots(texte):
    """Le nombre de mots à lire : la ponctuation seule ne compte pas."""
    return sum(1 for m in re.split(r"[\s\u00a0\u202f]+", texte) if re.search(r"\w", m))


def sans_chiffres(texte):
    return re.sub(r"\d+", "#", texte)


def mots_affiches(mod, st, fmt_nom="large"):
    """Les textes d'une image, hors barre d'étapes et hors nombres seuls : le compte « 1…, 2…, 3… » ne se lit pas."""
    from outils import FORMATS
    y0, y1 = FORMATS[fmt_nom].barre
    t = mod.dessiner(fmt_nom, st, 7)
    barre = st.get("plan") != "fin" and not st.get("affiche")
    return frozenset(c[1][2] for c in t.couches if c[0] == "texte" and not (barre and y0 <= c[1][1] <= y1) and not re.fullmatch(r"\d+\W*", c[1][2]))


def bouches_ouvertes(x):
    """Le nombre de personnes de l'image qui ont la bouche ouverte."""
    if isinstance(x, dict):
        return (x.get("bouche") in ("parle", "o", "ouverte")) + sum(map(bouches_ouvertes, x.values()))
    return 0


def sans_mine(x):
    """L'état sans ce qui change à chaque image et ne change aucun texte : la bouche, le souffle."""
    if isinstance(x, dict):
        return {k: sans_mine(v) for k, v in x.items() if k not in ("bouche", "air", "monte", "ph", "souffle", "inspire")}
    return x


def aplati(x):
    """Tout ce qu'un état dit, en un seul texte : le récit, les bulles, le carton."""
    if isinstance(x, str):
        return re.sub(r"[\s\u00a0\u202f|]+", " ", x).replace("’", "'") + " / "
    if isinstance(x, (list, tuple)):
        return "".join(map(aplati, x))
    if isinstance(x, dict):
        return "".join(map(aplati, x.values()))
    return ""


def dit(st):
    return aplati([v for c, v in st.items() if c in ("sous_titre", "carton") or c.startswith("bulle")])


def images(mod):
    """Les états de l'histoire, et les textes de chacun. Sous un carton, seul le carton se lit."""
    _, total = mod.debuts()
    etats = [mod.etat(i, "large") for i in range(round(total * FPS))]
    vus, textes = {}, []
    for st in etats:
        if st.get("carton"):
            textes.append(frozenset(st["carton"][1:]))
            continue
        cle = json.dumps(sans_mine(st), sort_keys=True)
        if cle not in vus:
            vus[cle] = mots_affiches(mod, st)
        textes.append(vus[cle])
    return etats, textes


def passages(mod):
    """[(première image, image suivante, mots nouveaux, durée voulue en images, image de la pause ou None)]"""
    etats, textes = images(mod)
    n = len(etats)
    bornes = [0]
    for i in range(1, n):
        scene = any(etats[i].get(c) != etats[i - 1].get(c) for c in ("plan", "carton", "affiche"))
        if scene or (textes[i] != textes[i - 1] and i - bornes[-1] >= ENSEMBLE * FPS):
            bornes.append(i)
    bornes, sortie, deja, avant = [*bornes, n], [], set(), set()
    for i, j in itertools.pairwise(bornes):
        vus = set().union(*textes[i:j])
        # un texte qui ne change que par ses chiffres (« 18 h », « 18 h 20 ») ne se relit pas
        compteurs = {sans_chiffres(t) for t in avant - textes[j - 1] if re.search(r"\d", t)}
        nouveaux = [t for t in vus - avant if sans_chiffres(t) not in compteurs]
        nouveaux = [t for t in nouveaux if not any(x != t and x.startswith(t) for x in nouveaux)]   # une note qui s'écrit : la ligne finie
        paroles = "".join(dit(etats[p]) for p in range(i, j))
        lire = sum(mots(t) * (RELIRE if t in deja else 1) * (1 if aplati(t)[:-3].strip() in paroles else DECOR) for t in nouveaux)
        voulu = REGARDER + lire / MOTS_PAR_SECONDE if nouveaux else 0
        plafond = AFFICHE if etats[i].get("affiche") else FIN if etats[i]["plan"] == "fin" else 1e9
        if os.environ.get("MOTS"):
            print(f"{i / FPS:.1f}", sorted(nouveaux, key=len))
        if scene_de(mod, i) in getattr(mod, "VITESSE_VRAIE", ()):
            voulu = 0
        sortie.append((i, j, lire, max(j - i, round(min(voulu, plafond) * FPS)), calme(etats, textes, i, j, set(nouveaux))))
        deja |= vus
        avant = textes[j - 1]
    return sortie


def scene_de(mod, i):
    return [nom for nom, t in mod.debuts()[0].items() if t <= i / FPS + 1e-6][-1]


def stylo_pose(etat):
    """Le stylo du planning est sur la feuille tant que la note n'est pas finie."""
    return etat.get("note") is not None and etat["note"] < 1


def calme(etats, textes, i, j, nouveaux):
    """L'image de la pause : rien ne bouge. De préférence, tous les mots sont écrits, aucun stylo ne les couvre,
    les bouches sont fermées, le geste est fini."""
    def convient(p):
        voisine = p - 1 if p > i else p + 1
        return i <= voisine < j and sans_mine(etats[p]) == sans_mine(etats[voisine])
    return max(filter(convient, range(i, j)), key=lambda p: (sum(map(mots, nouveaux & textes[p])), -stylo_pose(etats[p]), -bouches_ouvertes(etats[p]), p), default=None)


@functools.cache
def _rythme(nom):
    mod = sys.modules[nom]
    suite = []
    for i, j, _, duree, pause in passages(mod):
        plus = duree - (j - i)
        if pause is None:                       # rien de calme : tout le passage ralentit
            suite += [i + k * (j - i) // duree for k in range(duree)]
        else:
            suite += [*range(i, pause + 1), *[pause] * plus, *range(pause + 1, j)]
    return suite


def rythme(mod):
    """Pour chaque image de la vidéo, l'image de l'histoire à montrer."""
    return _rythme(mod.__name__)


def reperes(mod):
    """Le début de chaque scène dans la vidéo, en secondes, et la durée totale."""
    suite, (debuts, _) = rythme(mod), mod.debuts()
    return {nom: next(k for k, i in enumerate(suite) if i >= t * FPS - 1e-6) / FPS for nom, t in debuts.items()}, len(suite) / FPS


def ecarts(mod):
    """Ce qui ne suit pas le rythme : un repère de la fiche hors du début d'une scène, un film d'une autre durée."""
    debuts, total = reperes(mod)
    racine = os.path.dirname(os.path.dirname(os.path.dirname(ICI)))
    justes, sortie = {math.ceil(t * 10 - 1e-6) / 10 for t in debuts.values()}, []
    for fiche in glob.glob(os.path.join(racine, "src", "content", "fiches", "*.ts")):
        with open(fiche, encoding="utf-8") as fh:
            _, trouve, suite = fh.read().partition(f"src: 'videos/{mod.NOM}.mp4'")
        if trouve:
            sortie += [f"{os.path.basename(fiche)} : t {t}" for t in re.findall(r"\bt: ([\d.]+),", suite.partition("\n  }")[0]) if float(t) not in justes]
    for film in (mod.NOM, mod.NOM + "-portrait"):
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                            os.path.join(racine, "public", "videos", film + ".mp4")], capture_output=True, text=True, check=True)
        if abs(float(r.stdout) - total) > 0.1:
            sortie.append(f"{film}.mp4 : {float(r.stdout):.1f} s au lieu de {total:.1f} s")
    return sortie


def modules():
    return [f[:-3] for f in sorted(os.listdir(ICI)) if f.endswith(".py") and f[:-3] not in OUTILS]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("noms", nargs="*")
    ap.add_argument("--detail", action="store_true")
    ap.add_argument("--verifie", action="store_true")
    a = ap.parse_args()
    from gouache import polices
    polices()
    fautes = []
    for nom in a.noms or modules():
        mod = importlib.import_module(nom)
        debuts, total = reperes(mod)
        print(f"{nom} : {mod.debuts()[1]:.1f} s avant, {total:.1f} s après ; " + " ; ".join(f"{k} {v:.1f}" for k, v in debuts.items()))
        if a.verifie:
            fautes += ecarts(mod)
        if a.detail:
            etats, _ = images(mod)
            for i, j, lire, duree, pause in passages(mod):
                st = etats[i]
                print(f"  {i / FPS:5.1f} s  {(j - i) / FPS:4.1f} -> {duree / FPS:4.1f} s  {lire:4.1f} mots  pause {'aucune' if pause is None else f'{pause / FPS:.1f}'}"
                      f"  {(st.get('carton') or [None, st.get('sous_titre')])[1]}")
    print(*fautes, sep="\n")
    sys.exit(bool(fautes))


if __name__ == "__main__":
    main()
