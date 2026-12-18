import type { ReactNode } from 'react';
import { fr } from '../lib/text';
import { neighbours, viewById, voletParId, type ViewId } from '../routes';
import { Icon } from './Icon';

/** Fil d'Ariane : accueil, volet, fiche. */
export function Crumbs({ view }: { view: ViewId }) {
  const v = viewById[view];
  const volet = v.volet ? voletParId[v.volet] : null;
  return (
    <nav className="crumbs" aria-label="Vous êtes ici">
      <ol>
        <li>
          <a href="#accueil">
            <Icon name="home" />
            Accueil
          </a>
        </li>
        {volet && (
          <li>
            <span>{fr(volet.label)}</span>
          </li>
        )}
        <li aria-current="page">
          <span>{fr(v.short)}</span>
        </li>
      </ol>
    </nav>
  );
}

/** Titre d'une vue : reçoit le focus au changement de vue, pour les lecteurs d'écran. */
export function ViewTitle({ children, className }: { children: ReactNode; className?: string }) {
  return (
    <h1 id="view-title" tabIndex={-1} className={className}>
      {children}
    </h1>
  );
}

/** Précédent et suivant, en bas de chaque vue. */
export function Pager({ view }: { view: ViewId }) {
  const { prev, next } = neighbours(view);
  return (
    <nav className="pager" aria-label="Changer de fiche">
      {prev ? (
        <a className="pager__card pager__card--prev" href={`#${prev.id}`}>
          <span className="pager__dir">
            <Icon name="prev" />
            Précédent
          </span>
          <span className="pager__title">{fr(prev.id === 'accueil' ? 'Accueil et sommaire' : prev.short)}</span>
        </a>
      ) : (
        <span />
      )}
      {next ? (
        <a className="pager__card pager__card--next" href={`#${next.id}`} style={{ '--tone': next.tone } as React.CSSProperties}>
          <span className="pager__dir">
            Suivant
            <Icon name="next" />
          </span>
          <span className="pager__title">{fr(next.kind === 'glossaire' ? 'Glossaire et sources' : next.title)}</span>
        </a>
      ) : (
        <span />
      )}
    </nav>
  );
}
