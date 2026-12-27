import type { FaireEviter as T } from '../content/types';
import { fr, rich } from '../lib/text';
import { Icon } from './Icon';

/** Tableau à faire et à éviter. En colonnes sur grand écran, une carte par situation sur téléphone. */
export function FaireEviter({ data }: { data: T }) {
  return (
    <div className="fe">
      {data.titre && <h3 className="blk-title">{fr(data.titre)}</h3>}
      <div className="fe__head" aria-hidden="true">
        <span>Situation</span>
        <span className="fe__h fe__h--do">
          <Icon name="check" />À faire
        </span>
        <span className="fe__h fe__h--dont">
          <Icon name="x" />À éviter
        </span>
      </div>
      <ul className="fe__rows">
        {data.lignes.map((l, i) => (
          <li className="fe__row lx-carte" key={i}>
            <p className="fe__sit">{rich(l.situation)}</p>
            <div className="fe__cell fe__cell--do lx-creux">
              <span className="fe__label">
                <Icon name="check" />À faire
              </span>
              <ul>
                {l.faire.map((t, k) => (
                  <li key={k}>{rich(t)}</li>
                ))}
              </ul>
            </div>
            <div className="fe__cell fe__cell--dont lx-creux lx-creux--garde">
              <span className="fe__label">
                <Icon name="x" />À éviter
              </span>
              <ul>
                {l.eviter.map((t, k) => (
                  <li key={k}>{rich(t)}</li>
                ))}
              </ul>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
}
