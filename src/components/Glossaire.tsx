import { tousLesTermes } from '../content';
import { Lines, fr } from '../lib/text';
import { Icon } from './Icon';
import { RETOUR } from './Term';
import { ViewTitle } from './ViewParts';

const termes = [...tousLesTermes].sort((a, b) => a.mot.localeCompare(b.mot, 'fr', { sensitivity: 'base' }));

function fromTerm(): string | null {
  try {
    return sessionStorage.getItem(RETOUR);
  } catch {
    return null;
  }
}

/** Glossaire. Un mot surligné du texte ouvre son entrée, mise en évidence. */
export function GlossaireView({ target }: { target: string | null }) {
  const from = fromTerm();
  return (
    <article className="view" aria-labelledby="view-title">
      <header className="gloss-head">
        <ViewTitle className="view__title">Glossaire</ViewTitle>
      </header>

      <dl className="gloss">
        {termes.map((t) => {
          const hit = target === `g-${t.id}`;
          return (
            <div className={`gloss__item lx-carte${hit ? ' is-target' : ''}`} id={`g-${t.id}`} key={t.id}>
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
                    className="lx-touche lx-touche--petite"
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
    </article>
  );
}
