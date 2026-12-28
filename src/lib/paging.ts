/**
 * Lecture écran par écran.
 *
 * Écran suivant : le premier bloc qui n'était pas entièrement visible
 * remonte juste sous la barre. Si ce bloc commence déjà en haut de l'écran
 * (bloc plus haut que l'écran), la recherche descend dans ses enfants :
 * sous-partie, puis carte, ligne de tableau, paragraphe…
 * Aucun texte n'est donc ni sauté ni coupé sous la barre.
 *
 * Appuis rapides : le calcul part de la cible du saut en cours,
 * pas de la position atteinte pendant l'animation.
 */

const GAP = 12; // espace entre la barre et le haut du bloc
const MIN_STEP = 48; // un saut vers un bloc plus proche ne vaut pas la peine

let pending: { target: number; at: number } | null = null;

/** Ce que la barre fixe cache en haut de l'écran, mesuré par le socle : 0 quand elle défile avec la page. */
export const barreHaut = () => parseFloat(document.documentElement.style.getPropertyValue('--barre-haut')) || 0;

/** Zone lisible après le saut : sous la barre. `actuel` : bas de la barre maintenant, pour l'en-tête collant. */
function area() {
  const nav = document.querySelector<HTMLElement>('.nav');
  const actuel = nav ? Math.max(0, nav.getBoundingClientRect().bottom) : 0;
  const top = barreHaut();
  return { top, h: window.innerHeight - top, actuel };
}

// Le recouvrement reste proportionné dans une fenêtre basse.
const pas = (hauteur: number) => Math.max(1, hauteur - Math.min(64, Math.floor(hauteur / 3)));

const maxScroll = () => document.documentElement.scrollHeight - window.innerHeight;

/** Position de départ : la cible du saut en cours, s'il n'est pas fini. */
function from(): number {
  if (pending && performance.now() - pending.at < 700 && Math.abs(window.scrollY - pending.target) > 2) {
    return pending.target;
  }
  pending = null;
  return window.scrollY;
}

export const atBottom = () => from() >= maxScroll() - 4;
export const atTop = () => from() <= 4;

const smooth = (): ScrollBehavior =>
  window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth';

function scrollTo(y: number) {
  const target = Math.round(Math.max(0, Math.min(y, maxScroll())));
  pending = { target, at: performance.now() };
  window.scrollTo({ top: target, behavior: smooth() });
}

type Box = { el: Element; top: number; bottom: number };

/** Enfants visibles d'un élément, en coordonnées de page. */
function kids(el: Element): Box[] {
  const out: Box[] = [];
  for (const c of Array.from(el.children)) {
    if (!(c instanceof HTMLElement) || c.offsetParent === null) continue;
    if (getComputedStyle(c).position === 'fixed') continue;
    const r = c.getBoundingClientRect();
    if (r.height < 1) continue;
    out.push({ el: c, top: r.top + window.scrollY, bottom: r.bottom + window.scrollY });
  }
  return out;
}

/**
 * Haut du premier bloc qui dépasse la ligne `cut`, et qui commence après `line + MIN_STEP`.
 * Descend dans les enfants tant que le bloc trouvé commence trop haut.
 */
function breakAfter(root: Element, line: number, cut: number, depth = 0): Box | null {
  if (depth > 8) return null;
  // Un bloc qui commence dans le premier tiers de l'écran ferait un saut trop court :
  // la recherche continue alors dans ses enfants.
  const far = line + Math.max(MIN_STEP, (cut - line) * 0.35);
  const items = kids(root).filter((b) => !(b.el as HTMLElement).classList.contains('acc__h'));
  // Un bloc qui commence sous l’écran ne peut pas servir de repère : il ferait sauter du contenu.
  const cutItems = items.filter((b) => b.top <= cut && b.bottom > cut - 4);
  if (!cutItems.length) return null;
  const first = cutItems.reduce((a, b) => (b.top < a.top ? b : a));
  if (first.top > far) return first;
  // Le bloc commence en haut de l'écran : chercher dans ses enfants.
  const inner = breakAfter(first.el, line, cut, depth + 1);
  if (inner !== null) return inner;
  // Pas d'enfant utile : essayer le bloc suivant de même niveau.
  const next = cutItems.filter((b) => b !== first && b.top > far).sort((a, b) => a.top - b.top)[0];
  return next ?? null;
}

/** Tous les débuts de blocs, à toutes les profondeurs utiles. */
function allTops(root: Element, depth = 0, out: number[] = []): number[] {
  if (depth > 8) return out;
  for (const b of kids(root)) {
    out.push(b.top);
    if (b.bottom - b.top > 80) allTops(b.el, depth + 1, out);
  }
  return out;
}

function root(): Element {
  return document.querySelector('main') ?? document.body;
}

/** Descend d'un écran. Renvoie false si la vue est déjà en bas. */
export function pageDown(): boolean {
  if (atBottom()) return false;
  const { top, h, actuel } = area();
  const cur = from();
  const line = cur + actuel; // haut de la zone lisible maintenant, dans la page
  const cut = cur + window.innerHeight; // bas de l'écran, dans la page
  const b = breakAfter(root(), line, cut);
  const next = b && b.top - top - GAP > cur + MIN_STEP ? b.top - top - GAP : cur + pas(h);
  scrollTo(next);
  return true;
}

/** Remonte d'un écran. Renvoie false si la vue est déjà en haut. */
export function pageUp(): boolean {
  if (atTop()) return false;
  const { top, h, actuel } = area();
  const cur = from();
  const line = cur + actuel;
  // Le nouvel écran se termine là où commence l'écran actuel.
  const wanted = line - h + GAP;
  const dernier = cur + top + GAP - MIN_STEP;
  const tops = allTops(root())
    .filter((t) => t >= wanted && t <= dernier)
    .sort((a, b) => a - b);
  const next = tops.length ? tops[0] - top - GAP : cur - pas(h);
  scrollTo(next);
  return true;
}
