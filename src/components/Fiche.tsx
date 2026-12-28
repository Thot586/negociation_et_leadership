import { applicationDe } from '../content/applications';
import type { Fiche, Phase, Vitesse } from '../content/types';
import { useVitesse } from '../hooks/useVitesse';
import { sourceParId } from '../content';
import { Lines, fr, rich } from '../lib/text';
import { SEP, viewById } from '../routes';
import { Accordion, type OpenMap } from './Accordion';
import { Exemples } from './Exemples';
import { FaireEviter } from './FaireEviter';
import { Icon } from './Icon';
import { IllustrationFigure } from './Media';
import { Tableau } from './Tableau';
import { VideoPlayer } from './VideoPlayer';
import { MonProfil } from './MonProfil';
import { Carnet } from './Carnet';
import { Preuve, SourceLinks } from './Preuve';
import { Pager, ViewTitle } from './ViewParts';

/** Partie et étape de la fiche, avec les mêmes noms que la barre et l'accueil. */
const PHASES: Record<Phase, string> = {
  avant: 'Négocier · Avant',
  pendant: 'Négocier · Pendant',
  conclure: 'Négocier · Conclure',
  apres: 'Négocier · Après',
  transversal: 'Négocier · À chaque étape',
  socle: 'Socle',
  leadership: 'Diriger',
  contextes: 'En pratique',
  cas: 'En pratique · Cas d’école',
  progresser: 'En pratique',
};

/** Une phrase par ligne (FALC), sans couper « coll. » ni les mots du glossaire. */
function phrases(texte: string): string[] {
  return texte
    .split(/(?<=[^.]{3}[.?!](?:[\s\u00a0\u202f]?»)?)\s+(?=[«A-ZÀÂÇÉÈÊËÎÏÔÙÛÜ\[])/u)
    .map((x) => x.trim())
    .filter(Boolean);
}

/** Un auteur personne : « Nom, I. », avec sa particule en minuscules (« van Dijk, R. »). */
const PERSONNE = /((?:(?:van|von|de|der|den|du|di|da|la|le) )*[A-ZÀ-Ü][\p{L}’'-]+(?: [A-ZÀ-Ü][\p{L}’'-]+)*), (?:[A-ZÀ-Ü]\.[ -]?)+/gu;

/**
 * « Huang et coll., 2017 » à partir de la référence complète.
 * Un auteur institutionnel garde son nom entier, sans le service qui suit : « Office of the Historian, s. d. ».
 */
export function citationCourte(ref: string): string {
  const auteurs = ref.split(' (')[0].trim();
  const annee = /\((\d{4})/.exec(ref)?.[1] ?? (/\(s\. d\.\)/.test(ref) ? 's. d.' : '');
  const noms = [...auteurs.matchAll(PERSONNE)];
  if (noms.length === 0 || noms[0].index !== 0) {
    const inst = auteurs.replace(/\.$/, '').split(', ')[0];
    return annee ? `${inst}, ${annee}` : inst;
  }
  const n = noms.map((m) => m[1]);
  const qui = n.length === 1 ? n[0] : n.length === 2 ? `${n[0]} et ${n[1]}` : `${n[0]} et coll.`;
  return annee ? `${qui}, ${annee}` : qui;
}

type Section = { id: string; titre: string; resume?: string; corps: React.ReactNode };

/** Une fiche : l'essentiel en haut, le détail replié derrière des titres. */
export function FicheView({ fiche, open, setOpen }: { fiche: Fiche; open: OpenMap; setOpen: (fn: (o: OpenMap) => OpenMap) => void }) {
  const v = viewById[fiche.id];
  const key = (id: string) => `${fiche.id}${SEP}${id}`;

  const [vitesse, setVitesse] = useVitesse();
  const garde = (x: { vitesse?: Vitesse }) => !x.vitesse || vitesse === 'complet' || x.vitesse === vitesse;
  const dessins = Object.fromEntries((fiche.illustrations ?? []).map((d) => [d.id, d]));
  const application = applicationDe(fiche);
  const gestes = fiche.essentiel.gestes.filter(garde);
  const lecture = fiche.lecture.filter(garde);

  const outils: Section[] = (fiche.outils ?? []).map((o) =>
    o === 'profil'
      ? { id: 'mon-profil', titre: 'Mon profil', resume: 'Dix questions, puis deux ou trois fiches pour commencer.', corps: <MonProfil /> }
      : { id: 'carnet', titre: 'Mon carnet de débriefing', resume: 'Trois questions après une négociation importante.', corps: <Carnet /> },
  );

  // Ordre fixe : les outils, les exemples, ce qu'il faut faire et éviter, les comparaisons, puis le détail.
  const sections: Section[] = [
    ...outils,
    ...(fiche.exemples.length
      ? [{ id: 'exemples', titre: 'Exemples', resume: 'Une scène maladroite, une scène réussie, puis le débriefing.', corps: <Exemples exemples={fiche.exemples} /> }]
      : []),
    ...(fiche.faireEviter
      ? [{ id: 'faire-eviter', titre: 'À faire et à éviter', resume: 'Situation par situation.', corps: <FaireEviter data={fiche.faireEviter} /> }]
      : []),
    ...(fiche.tableaux ?? []).map((t) => ({ id: `tableau-${t.id}`, titre: t.titre, corps: <Tableau data={t} /> })),
    ...lecture.map((s) => ({
      id: s.id,
      titre: s.titre,
      resume: s.resume,
      corps: (
        <>
          <Lines lines={s.lines} />
          {s.illustration && dessins[s.illustration] && <IllustrationFigure ill={dessins[s.illustration]} />}
        </>
      ),
    })),
  ];
  const allOpen = sections.every((s) => open[key(s.id)]);

  // Sources des gestes, puis celles des sections de lecture.
  const used = [
    ...new Set([...gestes.flatMap((g) => g.sources), ...lecture.flatMap((s) => s.sources ?? []), ...(fiche.histoire?.sources ?? [])]),
  ].filter(
    (i) => sourceParId[i],
  );

  return (
    <article className={`view part part--${fiche.volet}`} aria-labelledby="view-title">
      <header className="part__head">
        <span className="part__num" aria-hidden="true">
          {v.num}
        </span>
        <div>
          <span className="part__label">{PHASES[fiche.phase]}</span>
          <ViewTitle className="part__title">{fr(fiche.titre)}</ViewTitle>
          <Lines lines={fiche.essentiel.idee} className="part__lead" />
        </div>
        {fiche.diapos.length > 0 && (
          <a className="lx-touche lx-touche--petite part__present" href={`#/presenter/${fiche.id}`}>
            <Icon name="present" />
            Présenter
          </a>
        )}
      </header>

      <div className="part__body">
        {application && (
          <section className="situation-fiche lx-creux" id={key('situation')} aria-labelledby={key('question')}>
            <h2 className="fiche-h" id={key('question')}>{fr(application.question)}</h2>
            <p>{fr(application.situation)}</p>
            <p><strong>{fr(application.objectif)}</strong></p>
            <nav aria-label="Dans cette fiche">
              <a href={`#${key('gestes')}`}>Les gestes</a>
              <a href={`#${key('reponse')}`}>La réponse</a>
              {used.length > 0 && <a href={`#${key('sources')}`}>Les sources</a>}
            </nav>
          </section>
        )}
        {fiche.ouverture && (
          <div className="ouverture">
            <IllustrationFigure ill={fiche.ouverture} />
          </div>
        )}
        {fiche.essentiel.gestes.some((g) => g.vitesse) || fiche.lecture.some((x) => x.vitesse) ? (
          <div className="vitesse lx-plateau" role="group" aria-label="Version de la fiche">
            {(['court', 'complet'] as const).map((v) => (
              <button key={v} type="button" className="lx-touche lx-touche--petite vitesse__btn" aria-pressed={vitesse === v} onClick={() => setVitesse(v)}>
                {v === 'court' ? 'Court' : 'Complet'}
                <span className="vitesse__aide">{v === 'court' ? 'pour le quotidien' : 'pour un enjeu important'}</span>
              </button>
            ))}
          </div>
        ) : null}
        <section className="gestes" id={key('gestes')} aria-label="Les gestes">
          <ul className="gestes__list lx-carte lx-carte--grande">
            {gestes.map((g) => (
              <li className="geste" key={g.id}>
                <Preuve niveau={g.preuve} />
                <Lines lines={phrases(g.texte)} className="geste__txt" />
                <SourceLinks ids={g.sources} />
              </li>
            ))}
          </ul>
        </section>

        {fiche.video && (
          <section className="fiche-video" id={key('video')} aria-labelledby={`video-${fiche.id}`}>
            <h2 className="fiche-h" id={`video-${fiche.id}`}>
              <span className="fiche-h__k">Pas à pas, en vidéo</span>
              {fr(fiche.video.title)}
            </h2>
            <VideoPlayer video={fiche.video} />
          </section>
        )}

        {fiche.essai && (
          <section className="essai" id={key('essai')} aria-labelledby={`essai-${fiche.id}`}>
            <h2 className="fiche-h" id={`essai-${fiche.id}`}>
              <span className="fiche-h__k">À essayer</span>
              {fr(fiche.essai.quand.replace(/\.$/, ''))}
            </h2>
            <ol className="essai__etapes">
              {fiche.essai.etapes.map((e, i) => (
                <li key={i}>{rich(e)}</li>
              ))}
            </ol>
            <p className="essai__bilan lx-creux">
              <span className="essai__k">Après</span>
              <span>{fr(fiche.essai.bilan)}</span>
              <a href="#debriefer-et-reparer--carnet">
                <Icon name="book" />
                {fr('Le noter dans le carnet')}
              </a>
            </p>
          </section>
        )}

        {fiche.illustration && <IllustrationFigure ill={fiche.illustration} />}

        {fiche.histoire && (
          <aside className="histoire lx-creux" aria-labelledby={`histoire-${fiche.id}`}>
            <p className="histoire__t" id={`histoire-${fiche.id}`}>
              {fr('Munich 1972, Cuba 1962 : la même étape')}
            </p>
            <p className="histoire__l">
              <span className="histoire__lieu">Munich</span>
              <span>{rich(fiche.histoire.munich)}</span>
            </p>
            <p className="histoire__l">
              <span className="histoire__lieu">Cuba</span>
              <span>{rich(fiche.histoire.cuba)}</span>
            </p>
            <a className="histoire__lien" href="#munich-et-cuba">
              {fr('Fiche 23 : Munich et Cuba, côte à côte')}
            </a>
          </aside>
        )}

        <h2 className="fiche-h fiche-h--suite">{fr('Pour aller plus loin')}</h2>
        <div className="part__tools">
          <button
            type="button"
            className="lx-touche lx-touche--petite"
            onClick={() => setOpen((o) => ({ ...o, ...Object.fromEntries(sections.map((s) => [key(s.id), !allOpen])) }))}
          >
            <Icon name={allOpen ? 'collapse' : 'expand'} />
            {allOpen ? 'Tout fermer' : 'Tout ouvrir'}
          </button>
        </div>
        <div className="acc-list lx-carte">
          {sections.map((s, i) => (
            <Accordion
              key={s.id}
              id={key(s.id)}
              index={i}
              title={s.titre}
              summary={s.resume}
              open={!!open[key(s.id)]}
              onToggle={() => setOpen((o) => ({ ...o, [key(s.id)]: !o[key(s.id)] }))}
            >
              {s.corps}
            </Accordion>
          ))}
        </div>

        {application && (
          <section className="application-fiche lx-carte" id={key('reponse')} aria-labelledby={key('titre-reponse')}>
            <h2 className="fiche-h" id={key('titre-reponse')}>{fr('Réponse à la situation')}</h2>
            <details>
              <summary className="lx-touche lx-touche--petite">{fr('Voir la réponse')}</summary>
              <Lines lines={application.reponse} />
              <p>{application.sources.map((id) => sourceParId[id] && (
                <a key={id} href={`#s-${id}`}>{fr(citationCourte(sourceParId[id].texte))}</a>
              ))}</p>
            </details>
            <a href={`#${key('situation')}`} className="application-retour">Revoir la situation et le plan</a>
          </section>
        )}

        {used.length > 0 && (
          <p className="fiche-src" id={key('sources')}>
            <span className="fiche-src__t">Sources</span>
            {used.map((i) => (
              <a key={i} href={`#s-${i}`}>
                {fr(citationCourte(sourceParId[i].texte))}
              </a>
            ))}
          </p>
        )}
      </div>

      <Pager view={fiche.id} />
    </article>
  );
}

