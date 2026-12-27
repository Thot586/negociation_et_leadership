import { useEffect, useRef, useState } from 'react';
import { fr } from '../lib/text';
import { atBottom, pageDown } from '../lib/paging';
import { neighbours, type ViewId } from '../routes';
import { Icon } from './Icon';

/**
 * Bouton de la barre du haut : descend d'un écran.
 * En bas de la vue, il ouvre la partie suivante.
 * Même rôle que la touche Entrée ou la flèche →.
 */
export function PageStepper({ view, go }: { view: ViewId; go: (hash: string) => void }) {
  const [end, setEnd] = useState(false);
  const [nudge, setNudge] = useState(false);
  const was = useRef<boolean>(false);
  const prevView = useRef(view);
  const { next } = neighbours(view);

  useEffect(() => {
    const on = () => setEnd(atBottom());
    on();
    window.addEventListener('scroll', on, { passive: true });
    window.addEventListener('resize', on);
    const ro = new ResizeObserver(on);
    ro.observe(document.body);
    return () => {
      window.removeEventListener('scroll', on);
      window.removeEventListener('resize', on);
      ro.disconnect();
    };
  }, [view]);

  // Un petit élan quand le bouton devient « Partie suivante » (pas au changement de vue).
  useEffect(() => {
    if (prevView.current !== view) {
      prevView.current = view;
      was.current = end;
      return;
    }
    const before = was.current;
    was.current = end;
    if (before === false && end) {
      setNudge(true);
      const t = window.setTimeout(() => setNudge(false), 320);
      return () => window.clearTimeout(t);
    }
  }, [end, view]);

  if (end && !next) return null;
  const label = end && next ? `Partie suivante : ${next.short}` : 'Écran suivant';
  return (
    <button
      type="button"
      className={`lx-touche lx-touche--petite stepper${end ? ' stepper--next' : ''}${nudge ? ' is-nudge' : ''}`}
      onClick={() => {
        if (!pageDown() && next) go(`#${next.id}`);
      }}
      aria-label={label}
      title={end ? label : 'Écran suivant : touche Entrée ou →'}
    >
      <Icon name={end ? 'next' : 'chevron'} />
      <span className="stepper__label">{fr(end ? 'Partie suivante' : 'Écran suivant')}</span>
    </button>
  );
}
