import { tousLesTermes, toutesLesSources } from '../content';
import { PREUVES } from '../content/types';
import { Lines, fr } from '../lib/text';
import { Icon } from './Icon';
import { RETOUR } from './Term';
import { Crumbs, ViewTitle } from './ViewParts';

const termes = [...tousLesTermes].sort((a, b) => a.mot.localeCompare(b.mot, 'fr', { sensitivity: 'base' }));

function fromTerm(): string | null {
  try {
    return sessionStorage.getItem(RETOUR);
  } catch {
    return null;
  }
}

/** Glossaire et sources. Un mot surligné du texte ouvre son entrée, mise en évidence. */
export function GlossaireView({ target }: { target: string | null }) {
  const from = fromTerm();
  return (
    <article className="view" aria-labelledby="view-title">
      <Crumbs view="glossaire" />
      <header className="gloss-head">
        <ViewTitle className="view__title">Glossaire</ViewTitle>
      </header>

      <dl className="gloss">
        {termes.map((t) => {
          const hit = target === `g-${t.id}`;
          return (
            <div className={`gloss__item${hit ? ' is-target' : ''}`} id={`g-${t.id}`} key={t.id}>
              <dt className="gloss__term" lang={t.full === 'mot anglais' ? 'en' : undefined}>
                {fr(t.mot)}
              </dt>
              {t.full && <dd className="gloss__full">{fr(t.full)}</dd>}
              <dd className="gloss__def">
                <Lines lines={t.definition} as="div" />
              </dd>
              {hit && from === t.id && (
                <dd className="gloss__back">
                  <button
                    type="button"
                    className="btn"
                    onClick={() => {
                      try {
                        sessionStorage.removeItem(RETOUR);
                      } catch {
                        /* rien à effacer */
                      }
                      history.back();
                    }}
                  >
                    <Icon name="back" />
                    Revenir au texte
                  </button>
                </dd>
              )}
            </div>
          );
        })}
      </dl>

      <section className="sources" id="sources" aria-labelledby="sources-title">
        <h2 className="sources__title" id="sources-title">
          Sources
        </h2>
        <ul className="sources__list">
          {toutesLesSources.map((s) => {
            const lien = s.url ?? (s.doi ? `https://doi.org/${s.doi}` : undefined);
            return (
              <li key={s.id} id={`s-${s.id}`}>
                <span className="preuve preuve--small" data-preuve={s.niveau} title={PREUVES[s.niveau].detail}>
                  {s.niveau}
                </span>{' '}
                {s.texte}{' '}
                {lien && (
                  <a href={lien} target="_blank" rel="noopener">
                    {fr('Lire la source')}
                    <span className="visually-hidden"> (nouvel onglet)</span>
                  </a>
                )}
              </li>
            );
          })}
        </ul>
      </section>
    </article>
  );
}
