import type { ReactNode } from 'react';
import { fr } from '../lib/text';
import { Icon } from './Icon';

export type OpenMap = Record<string, boolean>;

const reduced = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/** Place l'en-tête de la sous-partie juste sous la barre, une fois la page redessinée. */
export function reveal(id: string, onlyIfAbove = false) {
  requestAnimationFrame(() =>
    requestAnimationFrame(() => {
      const el = document.getElementById(id);
      if (!el) return;
      const nav = document.querySelector('.nav')?.getBoundingClientRect().bottom ?? 0;
      const top = el.getBoundingClientRect().top;
      if (onlyIfAbove && top >= nav) return;
      window.scrollTo({ top: top + window.scrollY - nav - 12, behavior: reduced() ? 'instant' : 'smooth' });
    }),
  );
}

/** Sous-partie repliable : un titre qui dit ce qu'elle contient, un résumé d'une ligne, puis le détail. */
export function Accordion({
  id,
  index,
  title,
  summary,
  open,
  onToggle,
  children,
}: {
  id: string;
  index: number;
  title: string;
  summary?: string;
  open: boolean;
  onToggle: () => void;
  children: ReactNode;
}) {
  return (
    <div className="acc" id={id} data-open={open}>
      <h2 className="acc__h">
        <button type="button" className="acc__btn" id={`${id}-btn`} aria-expanded={open} aria-controls={`${id}-panel`} onClick={onToggle}>
          <span className="acc__icon" aria-hidden="true">
            <span className="acc__num">{index + 1}</span>
          </span>
          <span>
            <span className="acc__title">{fr(title)}</span>
            {summary && <span className="acc__sum">{fr(summary)}</span>}
          </span>
          <span className="acc__chev" aria-hidden="true">
            <Icon name="chevron" />
          </span>
        </button>
      </h2>
      <div className="acc__panel" id={`${id}-panel`} role="region" aria-labelledby={`${id}-btn`}>
        <div className="acc__clip">
          <div className="acc__inner">{children}</div>
        </div>
      </div>
    </div>
  );
}
