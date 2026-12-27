import { useState } from 'react';
import type { VraiFaux } from '../content/types';
import { sourceParId } from '../content';
import { Lines, fr } from '../lib/text';
import { SEP, viewById } from '../routes';
import { Accordion, reveal, type OpenMap } from './Accordion';
import { citationCourte } from './Fiche';
import { Icon } from './Icon';
import { SourceLinks } from './Preuve';
import { Pager, ViewTitle } from './ViewParts';

type Choix = Record<string, boolean>;

const mot = (v: boolean) => (v ? 'Vrai' : 'Faux');

/** Vrai ou faux de fin de partie : les affirmations d'abord, les réponses repliées ensuite. */
export function VraiFauxView({ quiz, open, setOpen }: { quiz: VraiFaux; open: OpenMap; setOpen: (fn: (o: OpenMap) => OpenMap) => void }) {
  const [choix, setChoix] = useState<Choix>({});
  const cle = `${quiz.id}${SEP}reponses`;
  const ouvert = !!open[cle];

  const repondues = quiz.questions.filter((q) => q.id in choix);
  const justes = repondues.filter((q) => choix[q.id] === q.vrai).length;
  const nums = quiz.questions.map((q) => viewById[q.fiche]?.num).filter((n): n is number => typeof n === 'number');
  const used = [...new Set(quiz.questions.flatMap((q) => q.sources))].filter((i) => sourceParId[i]);

  return (
    <article className={`view part part--${quiz.volet} vf`} aria-labelledby="view-title">
      <header className="part__head">
        <span className="part__num" aria-hidden="true">
          ?
        </span>
        <div>
          <span className="part__label">Pour finir</span>
          <ViewTitle className="part__title">{fr(quiz.titre)}</ViewTitle>
          <p className="part__lead">
            {fr(`${quiz.questions.length} affirmations sur les fiches ${Math.min(...nums)} à ${Math.max(...nums)}.`)}
          </p>
        </div>
        <a className="lx-touche lx-touche--petite part__present" href={`#/presenter/${quiz.id}`}>
          <Icon name="present" />
          Présenter
        </a>
      </header>

      <div className="part__body">
        <ol className="vf__list">
          {quiz.questions.map((q, i) => (
            <li className="vf__q lx-carte" key={q.id}>
              <span className="vf__n" aria-hidden="true">
                {i + 1}
              </span>
              <p className="vf__aff">{fr(q.affirmation)}</p>
              <div className="vf__choix lx-plateau" role="group" aria-label={`Votre réponse à l’affirmation ${i + 1}`}>
                {[true, false].map((b) => (
                  <button
                    key={String(b)}
                    type="button"
                    className="lx-touche lx-touche--petite vf__btn"
                    data-v={b ? 'vrai' : 'faux'}
                    aria-pressed={choix[q.id] === b}
                    onClick={() =>
                      setChoix((c) => {
                        const n = { ...c };
                        if (n[q.id] === b) delete n[q.id];
                        else n[q.id] = b;
                        return n;
                      })
                    }
                  >
                    {mot(b)}
                  </button>
                ))}
              </div>
            </li>
          ))}
        </ol>

        <div className="acc-list lx-carte">
          <Accordion
            id={cle}
            index={0}
            title="Les réponses"
            summary="L’explication de chaque réponse, avec la fiche à relire."
            open={ouvert}
            onToggle={() => {
              setOpen((o) => ({ ...o, [cle]: !ouvert }));
              reveal(cle, ouvert);
            }}
          >
            {repondues.length > 0 && (
              <p className="vf__score">
                {fr(
                  repondues.length === quiz.questions.length
                    ? `Réponses justes : ${justes} sur ${quiz.questions.length}.`
                    : `Réponses justes : ${justes} sur ${repondues.length} données.`,
                )}
              </p>
            )}
            <ol className="vf__reps">
              {quiz.questions.map((q, i) => {
                const donne = q.id in choix;
                const juste = donne && choix[q.id] === q.vrai;
                const f = viewById[q.fiche];
                return (
                  <li className="vf__rep" key={q.id}>
                    <div className="vf__rep-head">
                      <span className="vf__n" aria-hidden="true">
                        {i + 1}
                      </span>
                      <span className="vf__verdict" data-v={q.vrai ? 'vrai' : 'faux'}>
                        {mot(q.vrai)}
                      </span>
                      {donne && (
                        <span className="vf__mark" data-juste={juste}>
                          <Icon name={juste ? 'check' : 'x'} />
                          {fr(juste ? 'Votre réponse est juste' : `Votre réponse : ${mot(choix[q.id])}`)}
                        </span>
                      )}
                    </div>
                    <p className="vf__rappel">{fr(q.affirmation)}</p>
                    <Lines lines={q.explication} className="vf__expl" />
                    <p className="vf__suite">
                      {f && (
                        <a href={`#${f.id}`}>
                          <Icon name="book" />
                          {fr(`Relire la fiche ${f.num} : ${f.short}`)}
                        </a>
                      )}
                      <SourceLinks ids={q.sources} />
                    </p>
                  </li>
                );
              })}
            </ol>
          </Accordion>
        </div>

        {used.length > 0 && (
          <p className="fiche-src">
            <span className="fiche-src__t">Sources</span>
            {used.map((i) => (
              <a key={i} href={`#s-${i}`}>
                {fr(citationCourte(sourceParId[i].texte))}
              </a>
            ))}
          </p>
        )}
      </div>

      <Pager view={quiz.id} />
    </article>
  );
}
