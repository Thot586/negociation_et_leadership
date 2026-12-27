import { tousLesTermes } from '../content';
import { Lines, fr } from '../lib/text';
import { ViewTitle } from './ViewParts';

const termes = [...tousLesTermes].sort((a, b) => a.mot.localeCompare(b.mot, 'fr', { sensitivity: 'base' }));

/** Glossaire. Un mot surligné du texte ouvre son entrée, mise en évidence. */
export function GlossaireView({ target }: { target: string | null }) {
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
            </div>
          );
        })}
      </dl>
    </article>
  );
}
