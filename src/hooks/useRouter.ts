import { useCallback, useEffect, useRef, useState } from 'react';
import { flushSync } from 'react-dom';
import { ORDER, isRouteHash, parseHash, type Route, type ViewId } from '../routes';
import { cibleReprise, type Position } from '../lib/resume';

type Kind = 'load' | 'push' | 'pop';
type LienLu = { href: string; rang: number };
type Reprise = { y?: number; lien?: LienLu; lecture?: Position };

const reduced = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

const rank = (v: ViewId) => (v === 'accueil' ? -1 : v === 'glossaire' ? 99 : v === 'sources' ? 100 : ORDER.indexOf(v));
const liensDuTexte = (href: string) =>
  [...document.querySelectorAll<HTMLAnchorElement>('main a[href]')].filter((a) => a.getAttribute('href') === href);

/**
 * Navigation entre les vues, sans recharger la page.
 * - Un lien interne (#partie, #sous-partie, #g-mot) change de vue.
 * - Retour et Suivant du navigateur retrouvent la vue et la position de lecture.
 * - Le changement de vue glisse dans le sens du parcours, sauf en mouvement réduit.
 * `onEnter` est appelé avant l'affichage : il ouvre par exemple la sous-partie visée.
 */
export function useRouter(onEnter: (r: Route, avant: Route, lecture?: Position) => void) {
  const [route, setRoute] = useState<Route>(() => parseHash(location.hash));
  const current = useRef(route);
  const enter = useRef(onEnter);
  enter.current = onEnter;

  const commit = useCallback((next: Route, kind: Kind, reprise?: Reprise) => {
    const prev = current.current;
    const sameView = prev.view === next.view;
    const lecture = reprise?.lecture?.view === next.view ? reprise.lecture : undefined;
    const apply = () => {
      flushSync(() => {
        enter.current(next, prev, lecture);
        current.current = next;
        setRoute(next);
      });
      // Position : la sous-partie visée, la position gardée au retour, ou le haut de la vue.
      const el = next.target ? document.getElementById(next.target) : null;
      if (kind === 'pop' && typeof reprise?.y === 'number') window.scrollTo({ top: reprise.y, behavior: 'instant' });
      else if (el) el.scrollIntoView({ behavior: 'instant', block: 'start' });
      else if (kind !== 'load' || !sameView) window.scrollTo({ top: 0, behavior: 'instant' });
      if (kind === 'load') return;
      const retour = reprise?.lien;
      // Reprendre à l'appel exact, même si plusieurs liens mènent à la même référence.
      const appel = retour ? liensDuTexte(retour.href)[retour.rang] : null;
      const titre = el?.querySelector<HTMLElement>('.acc__btn') ?? el?.querySelector<HTMLElement>('h2, dt');
      const cible = lecture
        ? cibleReprise(el) ?? document.getElementById('contenu')
        : appel ?? titre ?? el ?? document.getElementById('view-title');
      if (!cible) return;
      if (cible.tabIndex < 0) cible.tabIndex = -1;
      cible.focus({ preventScroll: true });
    };
    type Transition = { ready: Promise<void>; finished: Promise<void>; updateCallbackDone: Promise<void> };
    const doc = document as Document & { startViewTransition?: (cb: () => void) => Transition };
    if (!sameView && kind !== 'load' && doc.startViewTransition && !reduced()) {
      document.documentElement.dataset.dir = rank(next.view) >= rank(prev.view) ? 'next' : 'prev';
      const t = doc.startViewTransition(apply);
      // Une transition interrompue (fenêtre redimensionnée, onglet masqué) n'est pas une erreur : la vue change quand même.
      const ignorer = () => undefined;
      t.ready.catch(ignorer);
      t.finished.catch(ignorer);
      t.updateCallbackDone.catch(ignorer);
    } else {
      apply();
    }
  }, []);

  const go = useCallback(
    (hash: string, opts?: { end?: boolean; lien?: LienLu; lecture?: Position }) => {
      const h = hash.startsWith('#') ? hash : `#${hash}`;
      // La position de lecture de la vue quittée est gardée dans l'historique.
      history.replaceState({ ...(history.state ?? {}), y: window.scrollY, lien: opts?.lien }, '');
      history.pushState({ y: 0 }, '', h);
      // Reprendre à la hauteur mémorisée, ou arriver en bas pour remonter écran par écran.
      const retour = opts?.end ? Number.MAX_SAFE_INTEGER : opts?.lecture?.y;
      commit(parseHash(h), retour === undefined ? 'push' : 'pop', { y: retour, lecture: opts?.lecture });
    },
    [commit],
  );

  useEffect(() => {
    // Premier affichage : ouvrir et rejoindre la cible de l'adresse, une fois les polices prêtes.
    // Au retour du mode présentation, l'historique garde la position de lecture : elle est reprise.
    let active = true;
    const garde = history.state as Reprise | null;
    const initiale = location.hash;
    const restauration = history.scrollRestoration;
    history.scrollRestoration = 'manual';
    document.fonts.ready.then(() => requestAnimationFrame(() => {
      if (active && location.hash === initiale)
        commit(parseHash(initiale), garde?.y === undefined ? 'load' : 'pop', garde ?? undefined);
    }));

    const onClick = (e: MouseEvent) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = (e.target as Element | null)?.closest?.('a');
      const href = a?.getAttribute('href');
      if (!a || !href || !href.startsWith('#') || a.target) return;
      if (a.matches('.skip')) {
        e.preventDefault();
        const contenu = document.getElementById('contenu');
        contenu?.focus({ preventScroll: true });
        contenu?.scrollIntoView();
        return;
      }
      if (href.startsWith('#/')) history.replaceState({ ...(history.state ?? {}), y: window.scrollY }, '');
      if (!isRouteHash(href)) return;
      e.preventDefault();
      const rang = liensDuTexte(href).indexOf(a);
      go(href, rang < 0 ? undefined : { lien: { href, rang } });
    };
    const onPop = (e: PopStateEvent) => {
      if (isRouteHash(location.hash))
        commit(parseHash(location.hash), 'pop', (e.state as Reprise | null) ?? undefined);
    };
    document.addEventListener('click', onClick);
    window.addEventListener('popstate', onPop);
    return () => {
      active = false;
      history.scrollRestoration = restauration;
      document.removeEventListener('click', onClick);
      window.removeEventListener('popstate', onPop);
    };
  }, [commit, go]);

  return { route, go };
}
