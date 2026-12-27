import { useCallback, useEffect, useRef, useState } from 'react';
import { flushSync } from 'react-dom';
import { ORDER, isRouteHash, parseHash, type Route, type ViewId } from '../routes';

type Kind = 'load' | 'push' | 'pop';

const reduced = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

const rank = (v: ViewId) => (v === 'accueil' ? -1 : v === 'glossaire' ? 99 : v === 'sources' ? 100 : ORDER.indexOf(v));

/**
 * Navigation entre les vues, sans recharger la page.
 * - Un lien interne (#partie, #sous-partie, #g-mot) change de vue.
 * - Retour et Suivant du navigateur retrouvent la vue et la position de lecture.
 * - Le changement de vue glisse dans le sens du parcours, sauf en mouvement réduit.
 * `onEnter` est appelé avant l'affichage : il ouvre par exemple la sous-partie visée.
 */
export function useRouter(onEnter: (r: Route) => void) {
  const [route, setRoute] = useState<Route>(() => parseHash(location.hash));
  const current = useRef(route);
  const enter = useRef(onEnter);
  enter.current = onEnter;

  const commit = useCallback((next: Route, kind: Kind, y?: number) => {
    const prev = current.current;
    const sameView = prev.view === next.view;
    const apply = () => {
      flushSync(() => {
        enter.current(next);
        current.current = next;
        setRoute(next);
      });
      // Position : la sous-partie visée, la position gardée au retour, ou le haut de la vue.
      const el = next.target ? document.getElementById(next.target) : null;
      if (kind === 'pop' && typeof y === 'number') window.scrollTo({ top: y, behavior: 'instant' });
      else if (el) el.scrollIntoView({ behavior: sameView && !reduced() ? 'smooth' : 'instant', block: 'start' });
      else if (kind !== 'load' || !sameView) window.scrollTo({ top: 0, behavior: 'instant' });
      // Le lecteur d'écran annonce le titre de la nouvelle vue.
      if (!sameView && kind !== 'load') {
        document.getElementById('view-title')?.focus({ preventScroll: true });
      }
    };
    type Transition = { ready: Promise<void>; finished: Promise<void>; updateCallbackDone: Promise<void> };
    const doc = document as Document & { startViewTransition?: (cb: () => void) => Transition };
    if (!sameView && kind !== 'load' && doc.startViewTransition && !reduced()) {
      document.documentElement.dataset.dir = rank(next.view) >= rank(prev.view) ? 'next' : 'prev';
      // Avec le défilement doux, Chrome fait glisser la page pendant la transition : la position reprise au retour
      // serait perdue.
      const racine = document.documentElement;
      racine.style.scrollBehavior = 'auto';
      const t = doc.startViewTransition(apply);
      // Une transition interrompue (fenêtre redimensionnée, onglet masqué) n'est pas une erreur : la vue change quand même.
      const ignorer = () => undefined;
      t.ready.catch(ignorer);
      t.finished.catch(ignorer).finally(() => (racine.style.scrollBehavior = ''));
      t.updateCallbackDone.catch(ignorer);
    } else {
      apply();
    }
  }, []);

  const go = useCallback(
    (hash: string, opts?: { end?: boolean; y?: number }) => {
      const h = hash.startsWith('#') ? hash : `#${hash}`;
      // La position de lecture de la vue quittée est gardée dans l'historique.
      history.replaceState({ ...(history.state ?? {}), y: window.scrollY }, '');
      history.pushState({ y: 0 }, '', h);
      // `end` : arriver en bas de la vue, pour remonter écran par écran. `y` : reprendre à une position gardée.
      const retour = opts?.end ? Number.MAX_SAFE_INTEGER : opts?.y;
      commit(parseHash(h), retour === undefined ? 'push' : 'pop', retour);
    },
    [commit],
  );

  useEffect(() => {
    // Premier affichage : ouvrir et rejoindre la cible de l'adresse, une fois les polices prêtes.
    // Au retour du mode présentation, l'historique garde la position de lecture : elle est reprise.
    const garde = (history.state as { y?: number } | null)?.y;
    document.fonts.ready.then(() => requestAnimationFrame(() => commit(parseHash(location.hash), garde === undefined ? 'load' : 'pop', garde)));

    const onClick = (e: MouseEvent) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = (e.target as Element | null)?.closest?.('a');
      const href = a?.getAttribute('href');
      if (!a || !href || !href.startsWith('#') || a.target) return;
      if (href.startsWith('#/')) history.replaceState({ ...(history.state ?? {}), y: window.scrollY }, '');
      if (!isRouteHash(href)) return;
      e.preventDefault();
      go(href);
    };
    const onPop = (e: PopStateEvent) => !location.hash.startsWith('#/') && commit(parseHash(location.hash), 'pop', (e.state as { y?: number } | null)?.y);
    document.addEventListener('click', onClick);
    window.addEventListener('popstate', onPop);
    return () => {
      document.removeEventListener('click', onClick);
      window.removeEventListener('popstate', onPop);
    };
  }, [commit, go]);

  return { route, go };
}
