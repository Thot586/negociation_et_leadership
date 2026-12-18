"""Audit des états des contrôles : survol, inactif, contraste, et images qui suivent un clic.

Pour chaque vue et chaque thème : survole chaque contrôle visible et mesure le contraste texte sur fond ;
signale un contrôle inactif qui réagit au survol ; puis clique les bascules données et échantillonne
chaque image pendant 400 ms pour attraper un fond qui saute ou un texte qui devient illisible.

Usage :
  python3 etats.py --url http://localhost:4173/ --vues accueil,surcontrole \
    --bascules "surcontrole|.acc__btn;tableau|.board__bar .btn" --theme "theme:clair:sombre"
--theme : clé du stockage local et ses 2 valeurs, si le site retient le thème ainsi.
"""
import argparse
import os
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(__file__))
from commun import adresse, lancer  # noqa: E402

HELPERS = r"""
window.__a = (() => {
  const parse = (c) => {
    const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number);
    return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1];
  };
  const firstStop = (img) => { const m = img.match(/rgba?\([^)]+\)/g); return m ? m.map(parse) : null; };
  const over = (top, bot) => { const a = top[3]; return [top[0]*a + bot[0]*(1-a), top[1]*a + bot[1]*(1-a), top[2]*a + bot[2]*(1-a), 1]; };
  const bgOf = (el) => {
    const stack = [];
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      const s = getComputedStyle(n);
      const stops = s.backgroundImage !== 'none' ? firstStop(s.backgroundImage) : null;
      if (stops && stops.length) {
        const avg = stops.reduce((a, c) => [a[0]+c[0], a[1]+c[1], a[2]+c[2], a[3]+c[3]], [0,0,0,0]).map(v => v / stops.length);
        stack.push(avg);
        if (avg[3] >= 0.99) break;
      }
      const c = parse(s.backgroundColor);
      if (c && c[3] > 0) { stack.push(c); if (c[3] >= 0.99) break; }
    }
    const root = parse(getComputedStyle(document.documentElement).backgroundColor) || [255,255,255,1];
    let acc = root[3] > 0 ? root : [255,255,255,1];
    for (let i = stack.length - 1; i >= 0; i--) acc = over(stack[i], acc);
    return acc;
  };
  const lum = (c) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); }; return 0.2126*f(c[0]) + 0.7152*f(c[1]) + 0.0722*f(c[2]); };
  const cr = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05); };
  const textEl = (el) => {
    // le texte visible le plus profond, sinon l'élément
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let t; while ((t = w.nextNode())) { if (t.textContent.trim() && t.parentElement.getClientRects().length) return t.parentElement; }
    return el;
  };
  const state = (el) => {
    const te = textEl(el);
    const s = getComputedStyle(te);
    const fg = parse(s.color);
    const bg = bgOf(te);
    let op = 1; for (let n = te; n && n.nodeType === 1; n = n.parentElement) op *= Number(getComputedStyle(n).opacity);
    const es = getComputedStyle(el);
    return { cr: fg ? Math.round(cr(over(fg, bg), bg) * 100) / 100 : null, op: Math.round(op*100)/100,
             fg: s.color, bg: bg.map(Math.round).join(','), tf: es.transform, sh: es.boxShadow.slice(0, 40),
             bgc: es.backgroundColor, cursor: es.cursor };
  };
  const label = (el) => (el.getAttribute('aria-label') || el.textContent || el.className).trim().replace(/\s+/g, ' ').slice(0, 50);
  const list = () => {
    const els = [...document.querySelectorAll('a[href], button, summary, [role="menuitemradio"], .icon-btn')];
    return els.filter(e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && !e.closest('[hidden]'); });
  };
  return { state, label, list, bgOf, parse, lum };
})();
"""


def audit(page, base, vues, theme, issues):
    for v in vues:
        page.goto(adresse(base, v))
        page.wait_for_timeout(700)
        page.evaluate(HELPERS)
        n = page.evaluate("window.__a.list().length")
        for i in range(n):
            info = page.evaluate(f"""(() => {{ const el = window.__a.list()[{i}]; if (!el) return null;
                el.scrollIntoView({{block: 'center', inline: 'nearest'}});
                const r = el.getBoundingClientRect();
                return {{ x: r.x + r.width/2, y: r.y + r.height/2, lab: window.__a.label(el), tag: el.tagName, cls: el.className.toString().slice(0,60),
                         off: el.classList.contains('is-off') || el.disabled || el.getAttribute('aria-disabled') === 'true',
                         inIframe: false, rest: window.__a.state(el) }}; }})()""")
            if not info:
                continue
            page.mouse.move(info["x"], info["y"])
            page.wait_for_timeout(220)
            hov = page.evaluate(f"window.__a.state(window.__a.list()[{i}])")
            tag = f"[{theme}] #{v} {info['tag']}.{info['cls']} « {info['lab']} »"
            if info["off"]:
                if hov["bgc"] != info["rest"]["bgc"] or hov["tf"] != info["rest"]["tf"] or hov["sh"] != info["rest"]["sh"]:
                    issues.append(f"{tag} : inactif mais réagit au survol ({info['rest']['bgc']} -> {hov['bgc']}, {hov['tf']})")
                continue
            if hov["cr"] is not None and hov["op"] > 0.9 and hov["cr"] < 3:
                issues.append(f"{tag} : contraste au survol {hov['cr']} (repos {info['rest']['cr']}) fg {hov['fg']} bg {hov['bg']}")
            if info["rest"]["cr"] is not None and info["rest"]["op"] > 0.9 and info["rest"]["cr"] < 3:
                issues.append(f"{tag} : contraste au repos {info['rest']['cr']} fg {info['rest']['fg']} bg {info['rest']['bg']}")
            if hov["cursor"] not in ("pointer", "help", "text", "default") :
                issues.append(f"{tag} : curseur {hov['cursor']}")
        page.mouse.move(2, 2)



def bascules(page, base, cas, theme, issues):
    SAMPLE = r"""
    (sel) => new Promise((resolve) => {
      const el = document.querySelector(sel);
      if (!el) return resolve(null);
      el.scrollIntoView({block: 'center'});
      requestAnimationFrame(() => {
        const frames = []; const t0 = performance.now();
        const step = () => {
          const t = performance.now() - t0;
          const cur = document.querySelector(sel) || el;
          if (cur.isConnected) { const s = window.__a.state(cur); frames.push([Math.round(t), s.cr, s.bg, s.op]); }
          if (t < 400) requestAnimationFrame(step); else resolve(frames);
        };
        requestAnimationFrame(step);
        el.click();
      });
    })
    """
    for v, sel in cas:
        page.goto(adresse(base, v))
        page.wait_for_timeout(700)
        page.evaluate(HELPERS)
        frames = page.evaluate(SAMPLE, sel)
        if not frames:
            issues.append(f"[{theme}] #{v} {sel} : introuvable")
            continue
        low = [f for f in frames if f[1] is not None and f[3] > 0.9 and f[1] < 3]
        print(f"[{theme}] #{v} {sel} : {len(frames)} images, contraste min {min((f[1] for f in frames if f[1]), default=None)}")
        if low:
            issues.append(f"[{theme}] #{v} {sel} : {len(low)} images à contraste < 3 après clic, ex. {low[0]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:4173/")
    ap.add_argument("--vues", default="")
    ap.add_argument("--bascules", default="", help="vue|sélecteur;vue|sélecteur")
    ap.add_argument("--theme", default="", help="clé:valeur claire:valeur sombre")
    ap.add_argument("--taille", default="1440x900")
    a = ap.parse_args()
    vues = [v for v in a.vues.split(",") if v] or [""]
    cas = [tuple(c.split("|", 1)) for c in a.bascules.split(";") if "|" in c]
    w, h = (int(x) for x in a.taille.split("x"))
    issues = []
    with sync_playwright() as p:
        b = lancer(p)
        for theme in ("light", "dark"):
            ctx = b.new_context(viewport={"width": w, "height": h}, color_scheme=theme)
            page = ctx.new_page()
            page.goto(adresse(a.url, ""))
            if a.theme:
                cle, clair, sombre = a.theme.split(":")
                page.evaluate(f"localStorage.setItem('{cle}', '{clair if theme == 'light' else sombre}')")
            audit(page, a.url, vues, theme, issues)
            bascules(page, a.url, cas, theme, issues)
            ctx.close()
        b.close()
    print(f"\n{len(issues)} problème(s)")
    for x in issues:
        print(" -", x)
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
