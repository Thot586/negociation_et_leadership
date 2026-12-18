import { fr } from '../lib/text';
import type { Position } from '../lib/resume';
import { VIEWS, VOLETS, viewById } from '../routes';
import { Icon } from './Icon';
import { fiches, vraiFaux } from '../content';

const sansBalises = (t: string) => t.replace(/\[\[([^\]|]+)\|?([^\]]*)\]\]/g, (_m, a: string, b: string) => b || a).replace(/\*\*/g, '');

const RESUMES: Record<string, string> = {
  ...Object.fromEntries(fiches.map((f) => [f.id, sansBalises(f.essentiel.idee[0] ?? '')])),
  ...Object.fromEntries(vraiFaux.map((q) => [q.id, `${q.questions.length} affirmations, vraies ou fausses.`])),
};

const resume = (id: string) => RESUMES[id] || null;

/** Accueil : le guide en une phrase, puis le sommaire par volet. */
export function Accueil({
  visited,
  reprise,
  go,
}: {
  visited: Set<string>;
  reprise: Position | null;
  go: (hash: string, opts?: { y?: number }) => void;
}) {
  const vue = reprise ? viewById[reprise.view] : undefined;
  return (
    <article className="view home" aria-labelledby="view-title">
      <header className="home__head">
        <h1 id="view-title" tabIndex={-1} className="home__title">
          Négociation et leadership
        </h1>
        <p className="home__sub">{fr('Un guide pratique pour négocier et diriger au quotidien. Il s’appuie sur la recherche et sur l’expérience de terrain.')}</p>
      </header>

      {reprise && (vue?.kind === 'fiche' || vue?.kind === 'vrai-faux') && (
        <a
          className="resume"
          href={`#${reprise.section ?? vue.id}`}
          onClick={(e) => {
            e.preventDefault();
            go(`#${reprise.section ?? vue.id}`, { y: reprise.y });
          }}
        >
          <Icon name="next" />
          <span>{fr(`Reprendre : ${vue.title}`)}</span>
        </a>
      )}

      <section className="toc" aria-label="Sommaire">
        <div className="toc__volets">
          {VOLETS.map((v, i) => {
            const vues = VIEWS.filter((x) => x.volet === v.id);
            if (!vues.length) return null;
            return (
              <div className="toc__volet" key={v.id}>
                <div className="toc__vhead">
                  <span className="toc__vnum" style={{ '--tone': `var(--tone-${v.id})` } as React.CSSProperties}>
                    {i + 1}
                  </span>
                  <h2 className="toc__vtitle">{fr(v.title)}</h2>
                </div>
                <div className="toc__list">
                  {vues.map((x) => (
                    <a className="toc-card" key={x.id} href={`#${x.id}`} style={{ '--tone': x.tone } as React.CSSProperties}>
                      <span className="toc-card__body">
                        <span className="toc-card__kicker">
                          {fr(x.kind === 'vrai-faux' ? 'Pour finir' : `Fiche ${x.num}`)}
                          {visited.has(x.id) && (
                            <span className="toc-card__seen">
                              <Icon name="check" />
                              <span className="visually-hidden">déjà vue</span>
                            </span>
                          )}
                        </span>
                        <span className="toc-card__title">{fr(x.title)}</span>
                        {resume(x.id) && <span className="toc-card__contents">{fr(resume(x.id) as string)}</span>}
                      </span>
                      <span className="toc-card__go" aria-hidden="true">
                        <Icon name="next" />
                      </span>
                    </a>
                  ))}
                </div>
              </div>
            );
          })}
        </div>
        <a className="toc-gloss" href="#glossaire">
          <Icon name="book" />
          <span>{fr('Glossaire et sources')}</span>
        </a>
      </section>
    </article>
  );
}
