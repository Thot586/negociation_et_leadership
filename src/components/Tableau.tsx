import type { Tableau as T } from '../content/types';
import { Lines, fr } from '../lib/text';
import { Icon } from './Icon';

/**
 * Tableau de comparaison responsive.
 * Grand écran : un vrai tableau, en-têtes de colonnes et de lignes.
 * Téléphone : une carte par ligne, chaque case garde l'intitulé de sa colonne.
 */
export function Tableau({ data }: { data: T }) {
  // Cases d'une ligne : sur téléphone, le nom de la colonne et la valeur tiennent côte à côte.
  const court = data.lignes.every((l) => l.cellules.every((c) => c.length <= 1 && (c[0] ?? '').length <= 30));
  return (
    <div className={court ? 'cmp cmp--court' : 'cmp'}>
      <table className="cmp__table">
        <caption className="visually-hidden">{fr(data.titre)}</caption>
        <thead>
          <tr>
            <th scope="col">{fr(data.coin)}</th>
            {data.colonnes.map((c) => (
              <th scope="col" key={c}>
                {fr(c)}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.lignes.map((l) => (
            <tr key={l.intitule}>
              <th scope="row">
                {fr(l.intitule)}
                {l.note && (
                  <span className="cmp__note">
                    <Icon name="alert" />
                    <span>{fr(l.note)}</span>
                  </span>
                )}
              </th>
              {l.cellules.map((c, i) => (
                <td key={i} data-label={data.colonnes[i]}>
                  <span className="cmp__label" aria-hidden="true">
                    {fr(data.colonnes[i])}
                  </span>
                  <Lines lines={c} as="div" />
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
