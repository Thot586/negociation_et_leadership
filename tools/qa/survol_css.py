"""Cherche, dans les feuilles de style, les règles :hover écrites hors de @media (hover: hover).

Au doigt, une telle règle reste appliquée après un appui : le contrôle garde l'air survolé.
Contrôle statique, sans navigateur.

Usage : python3 survol_css.py src/styles
"""
import pathlib
import re
import sys


def regles(css):
    """Renvoie (sélecteur, contexte @media) pour chaque règle, en suivant les accolades."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    pile, tampon, out = [], "", []
    for ch in css:
        if ch == "{":
            tete = tampon.strip()
            pile.append(tete)
            if not tete.startswith("@"):
                out.append((tete, [t for t in pile[:-1] if t.startswith("@")]))
            tampon = ""
        elif ch == "}":
            if pile:
                pile.pop()
            tampon = ""
        elif ch == ";":
            tampon = ""
        else:
            tampon += ch
    return out


def main():
    racine = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "src")
    fichiers = [racine] if racine.is_file() else sorted(racine.rglob("*.css"))
    defauts = 0
    for f in fichiers:
        for sel, medias in regles(f.read_text(encoding="utf-8")):
            if ":hover" not in sel:
                continue
            if any(re.search(r"hover:\s*hover", m) for m in medias):
                continue
            defauts += 1
            print(f"✗ {f} : {sel[:90]}")
    print(f"\n{defauts} règle(s) de survol hors de @media (hover: hover)")
    sys.exit(1 if defauts else 0)


if __name__ == "__main__":
    main()
