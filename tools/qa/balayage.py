"""Balayage continu des largeurs et des hauteurs : ce qui casse entre deux tailles repères.

Une page juste à 390 et à 1440 px peut déborder à 912 px ou empiler sa barre sur 2 lignes à 1030 px.
Ce script redimensionne la fenêtre pas à pas et signale, par plage de tailles :
- débordement horizontal de la page ;
- élément qui sort de l'écran à droite ou à gauche (hors zone qui défile exprès),
  même si un `overflow-x: hidden` sur la page cache le débordement ;
- texte coupé ou tronqué par une boîte trop étroite ou trop basse ;
- contrôles qui se chevauchent ;
- barre fixe ou collée qui prend plus d'un tiers de la hauteur ;
- texte sous le minimum ;
- erreurs JavaScript.
Il repère aussi chaque rupture de mise en page (nombre de colonnes, hauteur de barre)
et garde une capture juste avant et juste après, pour regarder les transitions.

Usage :
  npx vite preview --port 4173 &
  python3 balayage.py --url http://localhost:4173/ --vues accueil,fiche-1 --sortie qa/balayage
Options :
  --de 320 --a 2560 --pas 8          largeurs balayées
  --hauteurs 568,800,1080            hauteurs utilisées pendant le balayage des largeurs
  --largeurs 360,768,1366,1920       largeurs utilisées pendant le balayage des hauteurs
  --hmin 256 --hmax 1440 --hpas 16   hauteurs balayées (256 : zoom à 400 %)
  --tactile                          balayage avec doigt et mode téléphone
  --texte-200                        texte agrandi à 200 % dans les réglages du navigateur
  --espacement                       espacements du texte de WCAG 1.4.12
  --sombre  --texte-min 19  --cible-min 44  --ignorer ".badge"  --captures 60
"""
import argparse
import os
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(__file__))
from commun import adresse, lancer  # noqa: E402

MESURE = r"""
({texteMin, cibleMin, ignorer}) => {
  const W = innerWidth, H = innerHeight;
  const styles = new Map();
  const st = (el) => { let s = styles.get(el); if (!s) { s = getComputedStyle(el); styles.set(el, s); } return s; };
  const visible = (el) => {
    const s = st(el);
    if (s.display === 'none' || s.visibility === 'hidden' || parseFloat(s.opacity) === 0) return false;
    if (el.closest('[hidden], [inert], [aria-hidden="true"], .sr-only, .visually-hidden')) return false;
    if (ignorer && el.closest(ignorer)) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const nom = (el) => {
    const t = (el.getAttribute('aria-label') || el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 32);
    const c = el.classList.length ? '.' + [...el.classList].slice(0, 2).join('.') : '';
    return `${el.tagName.toLowerCase()}${c}${t ? ' « ' + t + ' »' : ''}`;
  };
  const dansDefilement = (el) => {
    for (let p = el.parentElement; p && p !== document.body && p !== document.documentElement; p = p.parentElement) {
      const ox = st(p).overflowX;
      if (ox === 'auto' || ox === 'scroll') return true;
    }
    return false;
  };
  const r = { debord: document.documentElement.scrollWidth - W, hors: [], coupes: [], chevauchements: [], barres: [], petits: [] };

  const horsSet = new Set();
  const tous = document.body.querySelectorAll('*');
  for (const el of tous) {
    if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
    if (!visible(el)) continue;
    const s = st(el);
    const b = el.getBoundingClientRect();
    // Sort de l'écran
    if ((b.right > W + 1 || b.left < -1) && !dansDefilement(el)) {
      if (!(el.parentElement && horsSet.has(el.parentElement))) {
        horsSet.add(el);
        if (r.hors.length < 6) r.hors.push(`${nom(el)} (${Math.round(b.left)} à ${Math.round(b.right)} px)`);
      } else horsSet.add(el);
    }
    // Texte coupé
    const aTexte = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    if (aTexte) {
      const coupeX = ['hidden', 'clip'].includes(s.overflowX) && el.scrollWidth > el.clientWidth + 1;
      const coupeY = ['hidden', 'clip'].includes(s.overflowY) && el.scrollHeight > el.clientHeight + 1;
      if ((coupeX || coupeY) && r.coupes.length < 6) r.coupes.push(`${nom(el)} (${coupeX ? 'largeur' : 'hauteur'})`);
    }
    // Barre fixe ou collée trop haute
    if ((s.position === 'fixed' || s.position === 'sticky') && b.width >= W * 0.6 && b.height > H / 3 && r.barres.length < 4) {
      r.barres.push(`${nom(el)} (${Math.round(b.height)} px sur ${H})`);
    }
  }

  // Contrôles qui se chevauchent
  const sel = 'a[href], button, input:not([type=hidden]), select, textarea, summary, [role="button"], [tabindex]:not([tabindex="-1"])';
  const ctrl = [...document.querySelectorAll(sel)].filter(visible).slice(0, 250).map((el) => [el, el.getBoundingClientRect()]);
  for (let i = 0; i < ctrl.length && r.chevauchements.length < 6; i++) {
    for (let j = i + 1; j < ctrl.length; j++) {
      const [a, ra] = ctrl[i], [c, rc] = ctrl[j];
      if (a.contains(c) || c.contains(a)) continue;
      const lx = Math.min(ra.right, rc.right) - Math.max(ra.left, rc.left);
      const ly = Math.min(ra.bottom, rc.bottom) - Math.max(ra.top, rc.top);
      if (lx > 2 && ly > 2) { r.chevauchements.push(`${nom(a)} sur ${nom(c)}`); break; }
    }
  }

  // Texte sous le minimum
  const vus = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let t;
  while ((t = w.nextNode()) && r.petits.length < 6) {
    const el = t.parentElement;
    if (!el || vus.has(el) || !t.textContent.trim() || el.closest('svg, video, canvas') || !visible(el)) continue;
    vus.add(el);
    const fs = parseFloat(st(el).fontSize);
    if (fs < texteMin - 0.5) r.petits.push(`${Math.round(fs)} px « ${t.textContent.trim().slice(0, 30)} »`);
  }

  // Signature de mise en page : éléments sur la première rangée de chaque grille ou rangée flexible.
  const sig = [];
  for (const el of tous) {
    if (sig.length >= 60) break;
    const d = st(el).display;
    if (!/grid|flex/.test(d) || !visible(el)) continue;
    const enfants = [...el.children].filter(visible);
    if (enfants.length < 2) continue;
    const haut = enfants[0].getBoundingClientRect().top;
    sig.push(enfants.filter((e) => Math.abs(e.getBoundingClientRect().top - haut) < 4).length);
  }
  const barre = document.querySelector('header, nav, [role="banner"]');
  r.signature = sig.join('-') + '|' + (barre ? Math.round(barre.getBoundingClientRect().height / 12) : 0);
  return r;
}
"""

ESPACEMENT = """* { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important; }
p { margin-bottom: 2em !important; }"""

LIBELLES = {
    "debord": "débordement horizontal de la page",
    "hors": "sort de l'écran",
    "coupes": "texte coupé",
    "chevauchements": "contrôles qui se chevauchent",
    "barres": "barre trop haute",
    "petits": "texte sous le minimum",
    "erreur": "erreur JavaScript",
}


class Plages:
    """Regroupe un même défaut vu à des tailles consécutives en une plage « de … à … »."""

    def __init__(self):
        self.ouvertes, self.closes = {}, []

    def pas(self, valeur, precedente, cles):
        for cle in list(self.ouvertes):
            if cle not in cles:
                self.closes.append((cle, *self.ouvertes.pop(cle)))
        for cle, detail in cles.items():
            if cle in self.ouvertes and self.ouvertes[cle][1] == precedente:
                debut, _, d = self.ouvertes[cle]
                self.ouvertes[cle] = (debut, valeur, d)
            else:
                self.ouvertes[cle] = (valeur, valeur, detail)

    def fin(self):
        for cle, v in self.ouvertes.items():
            self.closes.append((cle, *v))
        self.ouvertes = {}
        return self.closes


def attendre_rendu(page):
    page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")


def balayer(page, a, vue, etapes, fixe, sens, capt):
    """etapes : valeurs balayées ; fixe : l'autre dimension ; sens : 'largeur' ou 'hauteur'."""
    plages, prec, sig_prec, taille_prec = Plages(), None, None, None
    erreurs = []
    page.on("pageerror", lambda e: erreurs.append(str(e)[:80]))
    premier = True
    for v in etapes:
        w, h = (v, fixe) if sens == "largeur" else (fixe, v)
        page.set_viewport_size({"width": w, "height": h})
        if premier:
            page.goto(adresse(a.url, vue), wait_until="networkidle")
            if a.texte_200:
                page.add_style_tag(content="html { font-size: 200% !important; }")
            if a.espacement:
                page.add_style_tag(content=ESPACEMENT)
            page.wait_for_timeout(500)
            premier = False
        attendre_rendu(page)
        m = page.evaluate(MESURE, {"texteMin": a.texte_min, "cibleMin": a.cible_min, "ignorer": a.ignorer})
        cles = {}
        if m["debord"] > 0:
            cles[("debord", "")] = f"{m['debord']} px"
        for type_ in ("hors", "coupes", "chevauchements", "barres", "petits"):
            for d in m[type_]:
                cles[(type_, d.split(" (")[0])] = d
        while erreurs:
            cles[("erreur", erreurs.pop())] = ""
        nouvelles = [c for c in cles if c not in plages.ouvertes]
        plages.pas(v, prec, cles)
        if nouvelles and capt["n"] < a.captures:
            capt["n"] += 1
            page.screenshot(path=os.path.join(a.sortie, f"{vue or 'accueil'}_{w}x{h}_defaut.png"))
        if sig_prec is not None and m["signature"] != sig_prec and capt["n"] + 2 <= a.captures:
            capt["n"] += 2
            tw, th = taille_prec
            page.set_viewport_size({"width": tw, "height": th})
            attendre_rendu(page)
            page.screenshot(path=os.path.join(a.sortie, f"{vue or 'accueil'}_{tw}x{th}_avant-rupture.png"))
            page.set_viewport_size({"width": w, "height": h})
            attendre_rendu(page)
            page.screenshot(path=os.path.join(a.sortie, f"{vue or 'accueil'}_{w}x{h}_apres-rupture.png"))
        if sig_prec is not None and m["signature"] != sig_prec:
            capt["ruptures"].append(f"{vue or 'accueil'} : {sens} {prec} → {v} px ({'hauteur' if sens == 'largeur' else 'largeur'} {fixe})")
        sig_prec, prec, taille_prec = m["signature"], v, (w, h)
    return plages.fin()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:4173/")
    ap.add_argument("--vues", default="")
    ap.add_argument("--sortie", default="qa/balayage")
    ap.add_argument("--de", type=int, default=320)
    ap.add_argument("--a", type=int, default=2560)
    ap.add_argument("--pas", type=int, default=8)
    ap.add_argument("--hauteurs", default="568,800,1080")
    ap.add_argument("--largeurs", default="360,768,1366,1920")
    ap.add_argument("--hmin", type=int, default=256)
    ap.add_argument("--hmax", type=int, default=1440)
    ap.add_argument("--hpas", type=int, default=16)
    ap.add_argument("--tactile", action="store_true")
    ap.add_argument("--texte-200", action="store_true")
    ap.add_argument("--espacement", action="store_true")
    ap.add_argument("--sombre", action="store_true")
    ap.add_argument("--texte-min", type=float, default=19)
    ap.add_argument("--cible-min", type=float, default=44)
    ap.add_argument("--ignorer", default="")
    ap.add_argument("--captures", type=int, default=60)
    a = ap.parse_args()
    os.makedirs(a.sortie, exist_ok=True)
    vues = [v for v in a.vues.split(",") if v] or [""]
    capt = {"n": 0, "ruptures": []}
    resultats = []
    with sync_playwright() as p:
        b = lancer(p)
        ctx = b.new_context(color_scheme="dark" if a.sombre else "light",
                            has_touch=a.tactile, is_mobile=a.tactile)
        for vue in vues:
            for h in [int(x) for x in a.hauteurs.split(",") if x]:
                page = ctx.new_page()
                for r in balayer(page, a, vue, range(a.de, a.a + 1, a.pas), h, "largeur", capt):
                    resultats.append((vue, "largeur", h, r))
                page.close()
            for w in [int(x) for x in a.largeurs.split(",") if x]:
                page = ctx.new_page()
                for r in balayer(page, a, vue, range(a.hmin, a.hmax + 1, a.hpas), w, "hauteur", capt):
                    resultats.append((vue, "hauteur", w, r))
                page.close()
        ctx.close()
        b.close()

    for vue, sens, fixe, ((type_, _), debut, fin, detail) in sorted(resultats, key=lambda x: (x[0], x[1], x[2], x[3][1])):
        autre = "hauteur" if sens == "largeur" else "largeur"
        plage = f"{debut} px" if debut == fin else f"{debut} à {fin} px"
        print(f"✗ {vue or 'accueil'} · {sens} {plage} ({autre} {fixe}) : {LIBELLES[type_]} {detail}".rstrip())
    print(f"\n{len(resultats)} défaut(s). {len(capt['ruptures'])} rupture(s) de mise en page à regarder :")
    for x in capt["ruptures"][:40]:
        print("   ", x)
    print(f"Captures dans {a.sortie}/")
    sys.exit(1 if resultats else 0)


if __name__ == "__main__":
    main()
