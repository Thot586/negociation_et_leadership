import { toutesLesSources } from '../content';
import { PREUVES, type Preuve as Niveau } from '../content/types';
import { fr } from '../lib/text';
import { Icon } from './Icon';
import { ViewTitle } from './ViewParts';

const NIVEAUX = (Object.keys(PREUVES) as Niveau[]).map((n) => ({
  n,
  liste: toutesLesSources.filter((s) => s.niveau === n).sort((a, b) => a.texte.localeCompare(b.texte, 'fr', { sensitivity: 'base' })),
}));

/** Le lecteur vient-il d'une autre vue du guide ? Une adresse ouverte directement n'a pas d'état d'historique. */
const vientDuGuide = () => typeof (history.state as { y?: number } | null)?.y === 'number';

/** Sources, par niveau de preuve puis par auteur. Un renvoi du texte ouvre sa référence, mise en évidence. */
export function SourcesView({ target }: { target: string | null }) {
  const retour = vientDuGuide();
  return (
    <article className="view" aria-labelledby="view-title">
      <ViewTitle className="view__title">Sources</ViewTitle>
      <nav className="src-nav" aria-label="Niveaux de preuve">
        {NIVEAUX.map(({ n, liste }) => (
          <button
            type="button"
            className="lx-touche lx-touche--petite chip"
            key={n}
            onClick={() => {
              const h = document.getElementById(`niveau-${n}`);
              h?.focus({ preventScroll: true });
              h?.scrollIntoView({ block: 'start' });
            }}
          >
            {fr(`${PREUVES[n].label} : ${liste.length}`)}
          </button>
        ))}
      </nav>
      {NIVEAUX.map(({ n, liste }) => (
        <section className="sources" key={n} aria-labelledby={`niveau-${n}`}>
          <h2 className="sources__title" id={`niveau-${n}`} tabIndex={-1}>
            {fr(PREUVES[n].label)}
          </h2>
          <p className="sources__detail">{fr(`${PREUVES[n].detail}.`)}</p>
          <ul className="sources__list">
            {liste.map((s) => {
              const lien = s.url ?? (s.doi ? `https://doi.org/${s.doi}` : undefined);
              const hit = target === `s-${s.id}`;
              return (
                <li key={s.id} id={`s-${s.id}`} className={hit ? 'is-target' : undefined}>
                  {s.texte}{' '}
                  {lien && (
                    <a href={lien} target="_blank" rel="noopener">
                      {fr('Lire la source')}
                      <span className="visually-hidden"> (nouvel onglet)</span>
                    </a>
                  )}
                  {hit && retour && (
                    <span className="sources__back">
                      <button type="button" className="lx-touche lx-touche--petite" onClick={() => history.back()}>
                        <Icon name="back" />
                        Revenir au texte
                      </button>
                    </span>
                  )}
                </li>
              );
            })}
          </ul>
        </section>
      ))}
    </article>
  );
}
