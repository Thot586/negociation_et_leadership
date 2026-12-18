import type { Fiche, Phase } from '../content/types';
import { sourceParId } from '../content';
import { Lines, fr, rich } from '../lib/text';
import { SEP, viewById } from '../routes';
import { Accordion, reveal, type OpenMap } from './Accordion';
import { Exemples } from './Exemples';
import { FaireEviter } from './FaireEviter';
import { Icon } from './Icon';
import { IllustrationFigure } from './Media';
import { Tableau } from './Tableau';
import { VideoPlayer } from './VideoPlayer';
import { Preuve, SourceLinks } from './Preuve';
import { Crumbs, Pager, ViewTitle } from './ViewParts';

const PHASES: Record<Phase, string> = {
  avant: 'Avant la négociation',
  pendant: 'Pendant la négociation',
  conclure: 'Conclure',
  apres: 'Après la négociation',
  transversal: 'À chaque étape',
  socle: 'Socle commun',
  leadership: 'Leadership',
};

type Section = { id: string; titre: string; resume?: string; corps: React.ReactNode };

/** Une fiche : l'essentiel en haut, le détail replié derrière des titres. */
export function FicheView({ fiche, open, setOpen }: { fiche: Fiche; open: OpenMap; setOpen: (fn: (o: OpenMap) => OpenMap) => void }) {
  const v = viewById[fiche.id];
  const key = (id: string) => `${fiche.id}${SEP}${id}`;

  const sections: Section[] = [
    ...fiche.lecture.map((s) => ({ id: s.id, titre: s.titre, resume: s.resume, corps: <Lines lines={s.lines} /> })),
    ...(fiche.exemples.length
      ? [{ id: 'exemples', titre: 'Exemples', resume: 'Une scène maladroite, une scène réussie, puis le débriefing.', corps: <Exemples exemples={fiche.exemples} /> }]
      : []),
    ...(fiche.faireEviter
      ? [{ id: 'faire-eviter', titre: 'À faire et à éviter', resume: 'Situation par situation.', corps: <FaireEviter data={fiche.faireEviter} /> }]
      : []),
    ...(fiche.tableaux ?? []).map((t) => ({ id: `tableau-${t.id}`, titre: t.titre, corps: <Tableau data={t} /> })),
    ...(fiche.video ? [{ id: 'video', titre: fiche.video.title, resume: 'Pas à pas, en images.', corps: <VideoPlayer video={fiche.video} /> }] : []),
  ];
  const allOpen = sections.every((s) => open[key(s.id)]);

  const used = [...new Set(fiche.essentiel.gestes.flatMap((g) => g.sources))].filter((i) => sourceParId[i]);

  return (
    <article className={`view part part--${fiche.volet}`} aria-labelledby="view-title">
      <Crumbs view={fiche.id} />
      <header className="part__head">
        <span className="part__num" aria-hidden="true">
          {v.num}
        </span>
        <div>
          <span className="part__label">{PHASES[fiche.phase]}</span>
          <ViewTitle className="part__title">{fr(fiche.titre)}</ViewTitle>
          <Lines lines={fiche.essentiel.idee} className="part__lead" />
        </div>
        <button type="button" className="btn btn--quiet part__present" disabled aria-disabled="true">
          <Icon name="present" />
          Présenter
        </button>
      </header>

      <div className="part__body">
        <section className="gestes" aria-label="Les gestes">
          <ul className="gestes__list">
            {fiche.essentiel.gestes.map((g) => (
              <li className="geste" key={g.id}>
                <Preuve niveau={g.preuve} />
                <p className="geste__txt">{rich(g.texte)}</p>
                <SourceLinks ids={g.sources} />
              </li>
            ))}
          </ul>
        </section>

        {fiche.illustration && <IllustrationFigure ill={fiche.illustration} />}

        <div className="part__tools">
          <button
            type="button"
            className="btn btn--quiet"
            onClick={() => setOpen((o) => ({ ...o, ...Object.fromEntries(sections.map((s) => [key(s.id), !allOpen])) }))}
          >
            <Icon name={allOpen ? 'collapse' : 'expand'} />
            {allOpen ? 'Tout fermer' : 'Tout ouvrir'}
          </button>
        </div>
        <div className="acc-list">
          {sections.map((s, i) => (
            <Accordion
              key={s.id}
              id={key(s.id)}
              index={i}
              title={s.titre}
              summary={s.resume}
              open={!!open[key(s.id)]}
              onToggle={() => {
                const opening = !open[key(s.id)];
                // Une seule sous-partie ouverte à la fois : les autres se ferment.
                setOpen((o) => ({
                  ...o,
                  ...Object.fromEntries(sections.map((x) => [key(x.id), false])),
                  [key(s.id)]: opening,
                }));
                // L'écran se cale sur la sous-partie ouverte. À la fermeture, son titre reste visible.
                reveal(key(s.id), !opening);
              }}
            >
              {s.corps}
            </Accordion>
          ))}
        </div>

        {used.length > 0 && (
          <p className="fiche-src">
            <span className="fiche-src__t">Sources</span>
            {used.map((i) => (
              <a key={i} href="#sources">
                {fr(sourceParId[i].texte.split('(')[0].trim())}
              </a>
            ))}
          </p>
        )}
      </div>

      <Pager view={fiche.id} />
    </article>
  );
}

