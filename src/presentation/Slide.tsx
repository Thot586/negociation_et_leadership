import { Fragment, type CSSProperties, type ReactNode } from 'react';
import type { Diapo, Fiche, Illustration, Video } from '../content/types';
import { Art, nomDessin } from '../components/Art';
import { Preuve } from '../components/Preuve';
import type { Preuve as NiveauPreuve } from '../content/types';
import { Icon } from '../components/Icon';
import { SceneFigure, TexteFigure } from '../components/Media';
import { fr } from '../lib/text';
import { ficheParId, moduleDe, type DiapoDeck } from './deck';

/**
 * Texte d'une diapositive : **gras** gardé, [[mot]] affiché sans lien.
 * Un lien vers le glossaire ferait quitter la présentation.
 */
export function Texte({ s }: { s: string }): ReactNode {
  // « … Preuve B. » en fin de puce : le niveau s'affiche en pastille, comme en lecture.
  const fin = /\s*Preuve ([ABCD])\.?$/.exec(s);
  if (fin) {
    return (
      <>
        <Texte s={s.slice(0, fin.index)} /> <Preuve niveau={fin[1] as NiveauPreuve} small />
      </>
    );
  }
  const morceaux = s.split(/(\*\*.+?\*\*|\[\[[a-z0-9-]+(?:\|[^\]]+)?\]\])/g);
  return (
    <>
      {morceaux.map((m, i) => {
        if (m.startsWith('**')) return <strong key={i}>{fr(m.slice(2, -2))}</strong>;
        if (m.startsWith('[[')) {
          const [id, txt] = m.slice(2, -2).split('|');
          return <Fragment key={i}>{fr(txt ?? id)}</Fragment>;
        }
        return <Fragment key={i}>{fr(m)}</Fragment>;
      })}
    </>
  );
}

/** Chemin d'une image de `public/` : relatif à la base du site. */
const chemin = (src: string) => (/^(https?:|data:|\/)/.test(src) ? src : `${import.meta.env.BASE_URL}${src}`);

type Media = { type: 'dessin'; nom: string } | { type: 'illustration'; ill: Illustration } | { type: 'video'; video: Video } | { type: 'image'; src: string };

function resoudre(fiche: Fiche, media: Diapo['media']): Media | null {
  if (!media) return null;
  if (media.type === 'illustration') {
    const ill = [fiche.ouverture, fiche.illustration, ...(fiche.illustrations ?? [])].find((i): i is Illustration => !!i && i.id === media.ref);
    if (ill) return { type: 'illustration', ill };
    // Un dessin de src/art/ désigné par son nom : il porte son propre titre et sa description.
    const nom = nomDessin(`art/${media.ref}.svg`);
    if (nom) return { type: 'dessin', nom };
    if (/[/.]/.test(media.ref)) return { type: 'image', src: media.ref };
    return null;
  }
  if (fiche.video?.id === media.ref) return { type: 'video', video: fiche.video };
  return null;
}

function Figure({ media, imprimer }: { media: Media; imprimer: boolean }) {
  if (media.type === 'image') {
    return (
      <figure className="slide__fig">
        <img className="slide__img" src={chemin(media.src)} alt="" />
      </figure>
    );
  }
  if (media.type === 'dessin') {
    return (
      <figure className="slide__fig">
        <div className="slide__art">
          <Art nom={media.nom} />
        </div>
      </figure>
    );
  }
  if (media.type === 'illustration') {
    const { ill } = media;
    // Un tableau ou une liste s'écrit en vrai texte. Une scène peinte ne porte aucun texte : les répliques se lisent à côté.
    const rendu = (t: string) => <Texte s={t} />;
    if (ill.tableau || ill.liste) return <TexteFigure ill={ill} diapo rendu={rendu} />;
    if (ill.echange) return <SceneFigure ill={ill} src={chemin(ill.src)} diapo rendu={rendu} />;
    const nom = nomDessin(ill.src);
    // Un dessin du guide porte déjà son titre, sa légende et sa conclusion : il prend la place, la légende reste pour les lecteurs d'écran.
    return (
      <figure className={`slide__fig${nom ? ' slide__fig--autonome' : ''}`}>
        <div className="slide__art">{nom ? <Art nom={nom} /> : <img className="slide__img" src={chemin(ill.src)} alt={ill.alt} />}</div>
        <figcaption className={nom ? 'visually-hidden' : 'slide__cap'}>
          <span>{fr(ill.legende)}</span>
          {ill.conclusion && <strong>{fr(ill.conclusion)}</strong>}
        </figcaption>
      </figure>
    );
  }
  const { video } = media;
  return (
    <figure className="slide__fig">
      {imprimer ? (
        <img className="slide__img" src={chemin(video.poster)} alt={video.title} />
      ) : (
        <video className="slide__video" controls playsInline preload="metadata" poster={chemin(video.poster)} src={chemin(video.src)} aria-label={video.title} />
      )}
      <figcaption className="slide__cap">
        <span>{fr(video.title)}</span>
      </figcaption>
    </figure>
  );
}

function Puces({ puces, etape, etapes, numerotees, depart = 1 }: { puces: string[]; etape: number; etapes: number; numerotees?: boolean; depart?: number }) {
  const tout = !etapes || etape >= etapes;
  return (
    <ul className="slide__list" data-num={numerotees ? '' : undefined}>
      {puces.map((p, i) => {
        const vu = tout || i < etape;
        return (
          <li key={i} data-vu={vu} aria-hidden={vu ? undefined : true}>
            <span className="slide__mark" aria-hidden="true">
              {numerotees ? depart + i : ''}
            </span>
            <span>
              <Texte s={p} />
            </span>
          </li>
        );
      })}
    </ul>
  );
}

const GABARITS: Record<string, string> = {
  titre: 'Titre',
  idee: 'Idée',
  liste: 'Liste',
  compare: 'Comparaison',
  schema: 'Schéma',
  video: 'Vidéo',
  cas: 'Cas',
  plan: 'Plan',
};
export const nomGabarit = (s: DiapoDeck) => GABARITS[s.kind === 'plan' ? 'plan' : s.diapo.gabarit];

/** Titre affiché et lu d'une diapositive. */
export const titreDe = (s: DiapoDeck) => (s.kind === 'plan' ? (s.fin ? 'Parcours terminé' : 'Plan du parcours') : s.diapo.titre);

/** Phrases pour l'orateur : celles de la fiche, ou celles du plan général. */
export function notesDe(s: DiapoDeck): string {
  if (s.kind === 'diapo') return s.diapo.notes;
  if (s.fin) return `Dernière fiche du parcours : « ${s.fiche.titre} ».`;
  return `La fiche suivante est « ${s.fiche.titre} ». Elle fait partie de la partie « ${s.module.titre} ».`;
}

function Plan({ slide }: { slide: Extract<DiapoDeck, { kind: 'plan' }> }) {
  const fiches = slide.seance.map(ficheParId).filter((f): f is Fiche => !!f);
  const parties: { id: string; titre: string }[] = [];
  for (const f of fiches) {
    const m = moduleDe(f);
    if (!parties.some((p) => p.id === m.id)) parties.push({ id: m.id, titre: m.titre });
  }
  const iCour = slide.fin ? parties.length : parties.findIndex((p) => p.id === slide.module.id);
  const iFiche = slide.fin ? fiches.length : fiches.findIndex((f) => f.id === slide.fiche.id);
  const dePartie = fiches.map((f, i) => ({ f, i })).filter((x) => moduleDe(x.f).id === slide.module.id);
  return (
    <div className="plan">
      <div>
      <p className="plan__label plan__label--gris">Les parties</p>
      <ol className="plan__parties" aria-label="Les parties du parcours">
        {parties.map((p, i) => (
          <li key={p.id} data-etat={i < iCour ? 'fait' : i === iCour ? 'cours' : 'venir'} aria-current={i === iCour ? 'step' : undefined}>
            <span className="plan__dot" aria-hidden="true">
              {i < iCour ? <Icon name="check" /> : i + 1}
            </span>
            <span>{fr(p.titre)}</span>
            {i < iCour && <span className="visually-hidden"> (terminée)</span>}
          </li>
        ))}
      </ol>
      </div>
      <div className="plan__fiches">
        <p className="plan__label">{fr(slide.module.titre)}</p>
        <ol>
          {dePartie.map(({ f, i }) => (
            <li key={f.id} data-etat={i < iFiche ? 'fait' : i === iFiche ? 'cours' : 'venir'} aria-current={i === iFiche ? 'step' : undefined}>
              <span className="plan__dot" aria-hidden="true">
                {i < iFiche ? <Icon name="check" /> : ''}
              </span>
              <span>{fr(f.court)}</span>
              {i === iFiche && <span className="plan__next">Ensuite</span>}
            </li>
          ))}
        </ol>
      </div>
    </div>
  );
}

/**
 * Une diapositive. Mise en page fluide : le conteneur `.slide` mesure sa propre taille (container-type: size)
 * et tout le reste s'exprime en cqw, cqh, cqmin. Aucune échelle fixe.
 */
export function SlideView({
  slide,
  etape,
  sens = 'avant',
  numero,
  total,
  imprimer = false,
  animer = false,
}: {
  slide: DiapoDeck;
  etape: number;
  sens?: 'avant' | 'arriere';
  numero: number;
  total: number;
  imprimer?: boolean;
  animer?: boolean;
}) {
  const style = { '--ton': slide.module.ton } as CSSProperties;
  const label = `Diapositive ${numero} sur ${total}`;
  if (slide.kind === 'plan') {
    return (
      <section className="slide slide--plan" style={style} role="group" aria-roledescription="diapositive" aria-label={label} data-sens={sens} data-anime={animer}>
        <div className="slide__in">
          <h2 className="slide__title" tabIndex={-1}>
            {fr(titreDe(slide))}
          </h2>
          <Plan slide={slide} />
        </div>
      </section>
    );
  }
  const d = slide.diapo;
  const media = resoudre(slide.fiche, d.media);
  const etapes = d.etapes ?? 0;
  const puces = d.puces ?? [];
  const moitie = Math.ceil(puces.length / 2);
  const kicker = d.gabarit === 'cas' && <p className="slide__kicker">Cas</p>;
  const titre = (
    <h2 className="slide__title" tabIndex={-1}>
      <Texte s={d.titre} />
    </h2>
  );
  let corps: ReactNode = null;
  switch (d.gabarit) {
    case 'titre':
      corps = puces.length > 0 && (
        <div className="slide__sub">
          {puces.map((p, i) => (
            <p key={i} data-vu={!etapes || etape >= etapes || i < etape}>
              <Texte s={p} />
            </p>
          ))}
        </div>
      );
      break;
    case 'idee':
      corps = (
        <div className="slide__idee">
          {puces[0] && (
            <p className="slide__big" data-vu={!etapes || etape >= 1}>
              <Texte s={puces[0]} />
            </p>
          )}
          {puces.length > 1 && <Puces puces={puces.slice(1)} etape={Math.max(0, etape - 1)} etapes={Math.max(0, etapes - 1)} />}
        </div>
      );
      break;
    case 'liste':
      corps = (
        <Puces
          puces={puces}
          etape={etape}
          etapes={etapes}
          numerotees={d.numeroDepart !== undefined || (etapes > 0 && puces.length <= 6)}
          depart={d.numeroDepart}
        />
      );
      break;
    case 'compare': {
      const cols: [string, string[], number][] = [
        [d.colonnes?.[0] ?? '', puces.slice(0, moitie), 0],
        [d.colonnes?.[1] ?? '', puces.slice(moitie), moitie],
      ];
      const tout = !etapes || etape >= etapes;
      corps = (
        <div className="slide__compare">
          {cols.map(([nom, liste, debut], c) => (
            <div key={c} className="slide__col" data-col={c}>
              {nom && <h3>{fr(nom)}</h3>}
              <ul className="slide__list">
                {liste.map((p, i) => {
                  const vu = tout || debut + i < etape;
                  return (
                    <li key={i} data-vu={vu} aria-hidden={vu ? undefined : true}>
                      <span className="slide__mark" aria-hidden="true" />
                      <span>
                        <Texte s={p} />
                      </span>
                    </li>
                  );
                })}
              </ul>
            </div>
          ))}
        </div>
      );
      break;
    }
    case 'cas':
      corps = (
        <div className="slide__cas">
          <Puces puces={puces} etape={etape} etapes={etapes} numerotees />
        </div>
      );
      break;
    default:
      corps = puces.length > 0 && <Puces puces={puces} etape={etape} etapes={etapes} />;
  }
  const grand = d.gabarit === 'schema' || d.gabarit === 'video';
  return (
    <section
      className={`slide slide--${d.gabarit}`}
      style={style}
      role="group"
      aria-roledescription="diapositive"
      aria-label={label}
      data-sens={sens}
      data-anime={animer}
      data-media={media ? (grand ? 'grand' : 'petit') : undefined}
      data-texte={puces.length > 0 ? '' : undefined}
    >
      <div className="slide__in">
        {kicker}
        {titre}
        <div className="slide__body">
          {corps && <div className="slide__text">{corps}</div>}
          {media && <Figure media={media} imprimer={imprimer} />}
        </div>
      </div>
    </section>
  );
}
