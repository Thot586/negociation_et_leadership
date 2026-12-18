"""Test de la lecture écran par écran.

Appuie sur une touche jusqu'à changer de vue et vérifie, à chaque écran :
- que la page a bougé ;
- qu'aucune ligne de texte n'est coupée par le bas de la barre fixe ;
- qu'au bout de la vue, la partie suivante s'ouvre.
Puis remonte avec ← pour vérifier le chemin inverse.

Usage :
  python3 ecran_suivant.py --url http://localhost:4173/ --vue surcontrole --taille 1366x625 --ouvrir "Tout ouvrir"
"""
import argparse
import os
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(__file__))
from commun import adresse, lancer  # noqa: E402

COUPURE = r"""
(barre) => {
  const bar = document.querySelector(barre);
  const bas = bar ? bar.getBoundingClientRect().bottom : 0;
  // Les en-têtes collants sous la barre font partie de la barre.
  let limite = bas;
  for (const el of document.querySelectorAll('*')) {
    const s = getComputedStyle(el);
    if (s.position !== 'sticky') continue;
    const r = el.getBoundingClientRect();
    if (r.height && Math.abs(r.top - bas) < 3) limite = Math.max(limite, r.bottom);
  }
  const coupes = [];
  for (const el of document.querySelectorAll('main p, main li, main h1, main h2, main h3, main h4, main td, main th, main figcaption, main dt, main dd')) {
    if (el.closest('[hidden]') || !el.getClientRects().length) continue;
    for (const r of el.getClientRects()) {
      if (r.top < limite - 3 && r.bottom > limite + 3 && r.height < 80) {
        coupes.push(el.textContent.trim().replace(/\s+/g, ' ').slice(0, 50));
        break;
      }
    }
  }
  return { y: Math.round(scrollY), hash: location.hash, coupes: coupes.slice(0, 3) };
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:4173/")
    ap.add_argument("--vue", required=True)
    ap.add_argument("--taille", default="1366x625")
    ap.add_argument("--barre", default=".nav")
    ap.add_argument("--ouvrir", default="", help="texte d'un bouton à cliquer d'abord, par exemple « Tout ouvrir »")
    ap.add_argument("--max", type=int, default=60)
    ap.add_argument("--attente", type=int, default=700)
    a = ap.parse_args()
    w, h = (int(v) for v in a.taille.lower().split("x"))
    defauts = 0
    with sync_playwright() as p:
        b = lancer(p)
        page = b.new_page(viewport={"width": w, "height": h})
        page.goto(adresse(a.url, a.vue), wait_until="networkidle")
        page.wait_for_timeout(800)
        if a.ouvrir:
            page.get_by_text(a.ouvrir, exact=True).first.click()
            page.wait_for_timeout(500)
        page.evaluate("document.activeElement && document.activeElement.blur()")
        depart = page.evaluate("location.hash")
        avant = page.evaluate(COUPURE, a.barre)
        ys = [avant["y"]]
        for i in range(a.max):
            page.keyboard.press("Enter")
            page.wait_for_timeout(a.attente)
            m = page.evaluate(COUPURE, a.barre)
            if m["hash"] != depart:
                print(f"✓ partie suivante {m['hash']} après {i + 1} appuis, positions {ys}")
                break
            if m["y"] == ys[-1]:
                defauts += 1
                print(f"✗ appui {i + 1} : la page n'a pas bougé (y = {m['y']})")
            if m["coupes"]:
                defauts += 1
                print(f"✗ appui {i + 1} (y = {m['y']}) : texte coupé sous la barre : {m['coupes']}")
            ys.append(m["y"])
        else:
            defauts += 1
            print(f"✗ toujours dans {depart} après {a.max} appuis")
        # Retour : ← rouvre la vue de départ à sa fin.
        page.keyboard.press("ArrowLeft")
        page.wait_for_timeout(a.attente + 300)
        r = page.evaluate("[location.hash, Math.round(scrollY), Math.round(document.documentElement.scrollHeight - innerHeight)]")
        if r[0] == depart and abs(r[1] - r[2]) < 8:
            print(f"✓ ← rouvre {depart} à sa fin")
        else:
            defauts += 1
            print(f"✗ ← donne {r[0]} à y = {r[1]} sur {r[2]}")
        b.close()
    print(f"\n{defauts} défaut(s)")
    sys.exit(1 if defauts else 0)


if __name__ == "__main__":
    main()
