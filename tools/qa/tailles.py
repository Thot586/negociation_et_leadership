"""Matrice des familles d'écrans : débordement, texte trop petit, cibles trop petites, erreurs, captures.

Complète balayage.py, qui passe par toutes les largeurs et hauteurs intermédiaires.

Usage :
  npx vite preview --port 4173 &
  python3 tailles.py --url http://localhost:4173/ --vues accueil,reperer,tableau --sortie qa/tailles
Options : --tailles toutes | telephones,pliables | 390x844,1366x768   (vide : une taille par famille)
          --texte-min 19  --cible-min 44  --sombre
          --ignorer ".badge, .chip__num"   (éléments exclus des mesures, à justifier)
"""
import argparse
import os
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(__file__))
from commun import adresse, contexte, lancer, tailles  # noqa: E402

MESURE = r"""
({texteMin, cibleMin, ignorer}) => {
  const visible = (el) => {
    const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !el.closest('[hidden], [aria-hidden="true"], .sr-only, .visually-hidden') && !(ignorer && el.closest(ignorer));
  };
  const petits = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let t;
  while ((t = w.nextNode())) {
    const el = t.parentElement;
    if (!el || !t.textContent.trim() || !visible(el) || el.closest('svg, video, canvas')) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < texteMin - 0.5) petits.add(`${Math.round(fs)} px « ${t.textContent.trim().slice(0, 40)} »`);
  }
  const cibles = [];
  for (const el of document.querySelectorAll('a[href], button, summary, [role="button"], input, select, textarea')) {
    if (!visible(el)) continue;
    // Un lien dans une phrase suit la ligne de texte : exception admise.
    if (el.tagName === 'A' && el.closest('p, li, td, dd, figcaption') && !el.classList.length) continue;
    if (el.classList.contains('term')) continue;
    const r = el.getBoundingClientRect();
    const after = getComputedStyle(el, '::after');
    const etendu = after.content !== 'none' && after.position === 'absolute';
    if (!etendu && (r.width < cibleMin - 0.5 || r.height < cibleMin - 0.5)) {
      cibles.push(`${Math.round(r.width)}×${Math.round(r.height)} « ${(el.getAttribute('aria-label') || el.textContent || el.tagName).trim().replace(/\s+/g, ' ').slice(0, 30)} »`);
    }
  }
  return { debord: document.documentElement.scrollWidth - innerWidth, petits: [...petits].slice(0, 8), cibles: cibles.slice(0, 8) };
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:4173/")
    ap.add_argument("--vues", default="", help="ancres séparées par des virgules ; vide = page d'accueil")
    ap.add_argument("--tailles", default="")
    ap.add_argument("--sortie", default="qa/tailles")
    ap.add_argument("--texte-min", type=float, default=19)
    ap.add_argument("--cible-min", type=float, default=44)
    ap.add_argument("--sombre", action="store_true")
    ap.add_argument("--ignorer", default="", help="sélecteurs CSS exclus des mesures")
    a = ap.parse_args()
    os.makedirs(a.sortie, exist_ok=True)
    vues = [v for v in a.vues.split(",") if v] or [""]
    defauts = 0
    with sync_playwright() as p:
        b = lancer(p)
        for w, h in tailles(a.tailles):
            ctx = contexte(b, w, h, sombre=a.sombre)
            page = ctx.new_page()
            erreurs = []
            page.on("pageerror", lambda e: erreurs.append(str(e)))
            for v in vues:
                page.goto(adresse(a.url, v), wait_until="networkidle")
                page.wait_for_timeout(600)
                m = page.evaluate(MESURE, {"texteMin": a.texte_min, "cibleMin": a.cible_min, "ignorer": a.ignorer})
                nom = f"{w}x{h}_{v or 'accueil'}"
                page.screenshot(path=os.path.join(a.sortie, f"{nom}.png"))
                lignes = []
                if m["debord"] > 0:
                    lignes.append(f"débordement horizontal de {m['debord']} px")
                if m["petits"]:
                    lignes.append("texte sous le minimum : " + " ; ".join(m["petits"]))
                if m["cibles"]:
                    lignes.append("cibles trop petites : " + " ; ".join(m["cibles"]))
                if lignes:
                    defauts += 1
                    print(f"✗ {nom}")
                    for x in lignes:
                        print("   ", x)
            if erreurs:
                defauts += 1
                print(f"✗ {w}x{h} erreurs JavaScript : {erreurs[:3]}")
            ctx.close()
        b.close()
    print(f"\n{defauts} écran(s) à revoir. Captures dans {a.sortie}/")
    sys.exit(1 if defauts else 0)


if __name__ == "__main__":
    main()
