import { useCallback, useEffect, useMemo, useState } from 'react';
import { fiches, vraiFaux } from './content';
import { fr } from './lib/text';
import { useRouter } from './hooks/useRouter';
import { SEP, estAnnexe, neighbours, type Route } from './routes';
import { NavBar } from './components/NavBar';
import { Accueil } from './components/Accueil';
import { FicheView } from './components/Fiche';
import { VraiFauxView } from './components/VraiFaux';
import type { OpenMap } from './components/Accordion';
import { GlossaireView } from './components/Glossaire';
import { SourcesView } from './components/Sources';
import { pageDown, pageUp } from './lib/paging';
import { loadPosition, positionActuelle, savePosition, type Position } from './lib/resume';
import { isPresHash } from './presentation/deck';
import { PresentationApp } from './presentation/PresentationApp';

const VUES = 'vues';

function loadVisited(): Set<string> {
  try {
    return new Set(JSON.parse(sessionStorage.getItem(VUES) ?? '[]') as string[]);
  } catch {
    return new Set();
  }
}

const typing = (el: EventTarget | null) =>
  el instanceof HTMLElement && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT|IFRAME)$/.test(el.tagName));

function Lecture() {
  // Sous-parties ouvertes : gardées d'une vue à l'autre.
  const [open, setOpen] = useState<OpenMap>({});
  const [visited, setVisited] = useState<Set<string>>(loadVisited);
  // Fiches cochées pendant cette visite : leur coche apparaît avec une petite animation.
  const [fresh, setFresh] = useState<Set<string>>(new Set());

  const onEnter = useCallback((r: Route, avant: Route, position?: Position) => {
    if (avant.view !== r.view && avant.view !== 'accueil' && !estAnnexe(avant.view)) {
      savePosition(positionActuelle(avant.view));
    }
    if (position) {
      setOpen((o) => ({
        ...Object.fromEntries(Object.entries(o).filter(([id]) => !id.startsWith(r.view + SEP))),
        ...Object.fromEntries(position.sections.map(id => [id, true])),
      }));
    } else {
      const id = r.target;
      if (id && !estAnnexe(r.view)) setOpen((o) => ({ ...o, [id]: true }));
    }
  }, []);
  const { route, go } = useRouter(onEnter);
  // Position de la visite précédente : l'accueil propose de la reprendre, relue à chaque retour à l'accueil.
  const reprise = useMemo(loadPosition, [route.view === 'accueil']);

  // Dernière position gardée sur l'appareil : fiche, sous-partie ouverte, hauteur de lecture.
  useEffect(() => {
    if (route.view === 'accueil' || estAnnexe(route.view)) return;
    let t = 0;
    const save = () => savePosition(positionActuelle(route.view));
    const on = () => {
      window.clearTimeout(t);
      t = window.setTimeout(save, 400);
    };
    window.addEventListener('scroll', on, { passive: true });
    window.addEventListener('pagehide', save);
    return () => {
      window.clearTimeout(t);
      window.removeEventListener('scroll', on);
      window.removeEventListener('pagehide', save);
    };
  }, [route.view]);

  // Fiches vues pendant la visite, cochées dans la navigation et le sommaire.
  useEffect(() => {
    if (route.view === 'accueil' || estAnnexe(route.view)) return;
    setVisited((s) => {
      if (s.has(route.view)) return s;
      const n = new Set(s).add(route.view);
      setFresh((f) => new Set(f).add(route.view));
      try {
        sessionStorage.setItem(VUES, JSON.stringify([...n]));
      } catch {
        /* la visite n'est pas gardée : sans gravité */
      }
      return n;
    });
  }, [route.view]);

  // Lecture écran par écran, comme un diaporama.
  // Entrée, →, Espace ou Page suivante : un écran plus bas, puis la fiche suivante une fois en bas.
  // ←, Maj + Espace ou Page précédente : un écran plus haut, puis la fin de la fiche précédente.
  // Ces touches ne servent qu'à la lecture : le mode présentation aura son propre module de touches.
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || typing(e.target)) return;
      // Dans le lecteur vidéo, les touches pilotent la vidéo.
      if (e.target instanceof Element && e.target.closest('video, .vid')) return;
      if (document.fullscreenElement || document.querySelector('dialog[open]')) return;
      const t = e.target instanceof Element ? e.target : null;
      const onControl = !!t?.closest('a, button, summary, [role="button"], [role="menuitemradio"], [tabindex]:not([tabindex="-1"])');
      if (onControl) return;
      const fwd =
        e.key === 'ArrowRight' || e.key === 'PageDown' || ((e.key === 'Enter' || e.key === ' ') && !e.shiftKey);
      const back = e.key === 'ArrowLeft' || e.key === 'PageUp' || (e.key === ' ' && e.shiftKey);
      if (!fwd && !back) return;
      e.preventDefault();
      const { prev, next } = neighbours(route.view);
      if (fwd && !pageDown() && next) go(`#${next.id}`);
      if (back && !pageUp() && prev) go(`#${prev.id}`, { end: prev.id !== 'accueil' });
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [route.view, go]);

  const fiche = fiches.find((f) => f.id === route.view);
  const quiz = vraiFaux.find((q) => q.id === route.view);

  return (
    <>
      <a className="skip lx-touche lx-touche--petite" href="#contenu">
        Aller au contenu
      </a>
      <NavBar route={route} visited={visited} fresh={fresh} go={go} />
      <div className="page">
          <main id="contenu" className="wrap" tabIndex={-1}>
          {route.view === 'accueil' && <Accueil visited={visited} reprise={reprise} go={go} />}
          {fiche && <FicheView key={fiche.id} fiche={fiche} open={open} setOpen={setOpen} />}
          {quiz && <VraiFauxView key={quiz.id} quiz={quiz} open={open} setOpen={setOpen} />}
          {route.view === 'glossaire' && <GlossaireView target={route.target} />}
          {route.view === 'sources' && <SourcesView target={route.target} />}
        </main>

        <footer className="foot lx-bande lx-bande--bas">
          <div className="wrap foot__inner">
            <p className="foot__credit">{fr('Dr FENOHASINA T.J. Felicien, Psychiatre, Développeur d’application web')}</p>
            <span className="foot__links">
              <a className="foot__link" href="#glossaire">
                Glossaire
              </a>
              <a className="foot__link" href="#sources">
                Sources
              </a>
            </span>
          </div>
        </footer>
      </div>
    </>
  );
}

/** Deux modes, un seul contenu : la lecture, ou la présentation quand l'adresse commence par #/presenter. */
export function App() {
  const [hash, setHash] = useState(location.hash);
  useEffect(() => {
    const on = () => setHash(location.hash);
    window.addEventListener('hashchange', on);
    window.addEventListener('popstate', on);
    return () => {
      window.removeEventListener('hashchange', on);
      window.removeEventListener('popstate', on);
    };
  }, []);
  // « Retour » d'un écran de présentation sans vue d'avant : la page parente prend sa place, comme en lecture.
  useEffect(() => {
    const on = (e: MouseEvent) => {
      const a = (e.target as Element | null)?.closest?.('a.barre-retour');
      if (!a || e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || !isPresHash(location.hash)) return;
      e.preventDefault();
      location.replace(a.getAttribute('href') as string);
    };
    document.addEventListener('click', on);
    return () => document.removeEventListener('click', on);
  }, []);
  return isPresHash(hash) ? <PresentationApp hash={hash} /> : <Lecture />;
}
