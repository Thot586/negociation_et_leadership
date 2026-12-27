import { useState } from 'react';
import { CONTEXTES, type Contexte, type Exemple } from '../content/types';
import { Lines, fr } from '../lib/text';
import { Icon } from './Icon';

function ExempleCard({ ex }: { ex: Exemple }) {
  const [open, setOpen] = useState(false);
  const pid = `ex-${ex.id}`;
  return (
    <div className="ex lx-carte" data-open={open} id={pid}>
      <h4 className="ex__h">
        <button type="button" className="ex__btn" aria-expanded={open} aria-controls={`${pid}-panel`} onClick={() => setOpen((o) => !o)}>
          <span className="ex__title">{fr(ex.titre)}</span>
          <span className="ex__chev" aria-hidden="true">
            <Icon name="chevron" />
          </span>
        </button>
      </h4>
      {open && (
        <div className="ex__panel" id={`${pid}-panel`}>
          <Lines lines={ex.situation} className="ex__situation" />
          <div className="ex__versions">
            <section className="ex__v ex__v--bad lx-creux lx-creux--garde" aria-labelledby={`${pid}-m`}>
              <h5 id={`${pid}-m`} className="ex__vh">
                <Icon name="x" />
                Version maladroite
              </h5>
              <Lines lines={ex.maladroit.lines} />
              <Lines lines={ex.maladroit.suite} className="ex__suite" />
            </section>
            <section className="ex__v ex__v--ok lx-creux" aria-labelledby={`${pid}-r`}>
              <h5 id={`${pid}-r`} className="ex__vh">
                <Icon name="check" />
                Version réussie
              </h5>
              <Lines lines={ex.reussi.lines} />
              <Lines lines={ex.reussi.suite} className="ex__suite" />
            </section>
          </div>
          <section className="ex__debrief lx-creux" aria-labelledby={`${pid}-d`}>
            <h5 id={`${pid}-d`} className="ex__vh">
              <Icon name="info" />
              Débriefing
            </h5>
            <Lines lines={ex.debrief} />
          </section>
        </div>
      )}
    </div>
  );
}

/** Exemples regroupés par contexte, tous repliés d'avance. */
export function Exemples({ exemples }: { exemples: Exemple[] }) {
  const ordre = Object.keys(CONTEXTES) as Contexte[];
  const groupes = ordre.map((c) => ({ c, liste: exemples.filter((e) => e.contexte === c) })).filter((g) => g.liste.length);
  return (
    <div className="ex-groups">
      {groupes.map(({ c, liste }) => (
        <section className="ex-group" key={c} aria-label={CONTEXTES[c]}>
          <h3 className="ex-group__title">{fr(CONTEXTES[c])}</h3>
          <div className="ex-list">
            {liste.map((e) => (
              <ExempleCard key={e.id} ex={e} />
            ))}
          </div>
        </section>
      ))}
    </div>
  );
}
