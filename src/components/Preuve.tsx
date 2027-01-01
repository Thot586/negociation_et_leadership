import { PREUVES, type Preuve as P } from '../content/types';
import { sourceParId } from '../content';

/** Niveau de preuve d'un geste. Une lettre et quatre points de couleur neutre indiquent ce niveau. Le libellé complet s'affiche au survol et se lit avec un lecteur d'écran. */
export function Preuve({ niveau, small = false }: { niveau: P; small?: boolean }) {
  const p = PREUVES[niveau];
  return (
    <span className={`preuve${small ? ' preuve--small' : ''}`} data-preuve={niveau} title={p.detail}>
      <span className="preuve__l" aria-hidden="true">
        {niveau}
      </span>
      {!small && (
        <span className="preuve__m" aria-hidden="true">
          <i />
          <i />
          <i />
          <i />
        </span>
      )}
      <span className="visually-hidden">
        {p.label} : {p.detail}
      </span>
    </span>
  );
}

/** Liens vers les sources d'un geste : chacun ouvre sa référence. */
export function SourceLinks({ ids }: { ids: string[] }) {
  const known = ids.filter((i) => sourceParId[i]);
  if (!known.length) return null;
  return (
    <span className="src-links">
      {known.map((i, k) => (
        <a key={i} href={`#s-${i}`} className="src-links__a" title={sourceParId[i].texte}>
          {k + 1}
          <span className="visually-hidden"> source {sourceParId[i].texte}</span>
        </a>
      ))}
    </span>
  );
}
