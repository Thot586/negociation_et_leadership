import { useId, type ReactNode } from 'react';
import type { Illustration as I, IllustrationImage, IllustrationListe, IllustrationTableau, Replique } from '../content/types';
import { fr, rich } from '../lib/text';
import { Art, nomDessin } from './Art';
import { Icon } from './Icon';
import { Tableau } from './Tableau';

/**
 * Où s'affiche la figure. Dans la page : avec son titre et son repère, les mots du glossaire en lien.
 * Dans une diapositive : la diapositive porte déjà le titre, et `rendu` écrit les textes sans lien.
 */
type Place = { diapo?: boolean; rendu?: (s: string) => ReactNode };

/** Titre et phrase de contexte, au-dessus de la figure. */
function Tete({ ill, diapo, rendu = rich }: { ill: I } & Place) {
  return (
    <>
      {!diapo && ill.titre && <p className="fig__t">{fr(ill.titre)}</p>}
      {ill.contexte && <p className="fig__ctx">{rendu(ill.contexte)}</p>}
    </>
  );
}

/** Sous la figure : la conclusion, le repère, la légende. */
function Pied({ ill, sansRepere, rendu = rich }: { ill: I; sansRepere?: boolean } & Place) {
  return (
    <figcaption>
      {ill.conclusion && <strong className="fig__concl">{rendu(ill.conclusion)}</strong>}
      {!sansRepere && ill.repere && <span className="fig__repere">{rendu(ill.repere)}</span>}
      <span className="fig__cap">{fr(ill.legende)}</span>
    </figcaption>
  );
}

function Repliques({ lignes, nom }: { lignes: Replique[]; nom?: string }) {
  return (
    <ol className="scene__e" aria-labelledby={nom}>
      {lignes.map((e, i) => (
        <li key={i}>
          <div className="scene__r">
            <strong>{fr(e.geste)}</strong> {e.mots && <span>{fr(e.mots)}</span>}
          </div>
        </li>
      ))}
    </ol>
  );
}

/**
 * Une scène peinte, et ses répliques en vrai texte. Avec une autre façon, celle-ci vient d'abord, en texte seul.
 * L'ordre du document est celui du téléphone : l'autre façon, l'image, la façon peinte.
 */
export function SceneFigure({ ill, src = ill.src, diapo, rendu }: { ill: IllustrationImage; src?: string } & Place) {
  const id = useId();
  const { autre } = ill;
  // À partir de 4 répliques peintes, le texte prend de la hauteur : l'image lui laisse un peu de largeur.
  const longue = (ill.echange?.length ?? 0) >= 4;
  const forme = `${autre ? ' scene--deux' : ''}${longue ? ' scene--longue' : ''}`;
  return (
    <figure className={`${diapo ? 'slide__fig slide__scene' : 'fig scene'}${forme}`}>
      <Tete ill={ill} diapo={diapo} rendu={rendu} />
      <div className="scene__c">
        {autre && (
          <div className="scene__f scene__f--autre">
            <p className="scene__ft" id={`${id}autre`}>
              <Icon name="x" />
              <span>{fr(autre.titre)}</span>
            </p>
            <Repliques lignes={autre.echange} nom={`${id}autre`} />
            <p className="scene__suite">{fr(autre.suite)}</p>
          </div>
        )}
        <img src={src} alt={ill.alt} width={1500} height={1000} loading={diapo ? undefined : 'lazy'} />
        <div className={`scene__f scene__f--peinte${autre ? ` fond-carte${diapo ? '' : ' lx-carte'}` : ''}`}>
          {ill.titreEchange && (
            <p className="scene__ft" id={`${id}peinte`}>
              <Icon name="check" />
              <span>{fr(ill.titreEchange)}</span>
              {autre && <span className="scene__sur">Sur l’image</span>}
            </p>
          )}
          <Repliques lignes={ill.echange ?? []} nom={ill.titreEchange ? `${id}peinte` : undefined} />
          {ill.suite && <p className="scene__suite">{fr(ill.suite)}</p>}
        </div>
      </div>
      <Pied ill={ill} sansRepere={diapo} rendu={rendu} />
    </figure>
  );
}

/** Un tableau ou une liste en vrai texte : il grandit, se copie et se lit à voix haute. */
export function TexteFigure({ ill, diapo, rendu = rich }: { ill: IllustrationTableau | IllustrationListe } & Place) {
  let corps: ReactNode;
  if (ill.tableau) {
    corps = <Tableau data={{ id: ill.id, titre: ill.titre, ...ill.tableau }} />;
  } else if (ill.liste.numerotee) {
    corps = (
      <ol className={`liste liste--num fond-carte${diapo ? '' : ' lx-carte'}`} aria-label={fr(ill.titre)}>
        {ill.liste.lignes.map((l, i) => (
          <li key={i} data-intitule={l.intitule ? '' : undefined}>
            {l.intitule && <strong className="liste__k">{fr(l.intitule)}</strong>}
            <div className="liste__v">
              {l.texte.map((t, k) => (
                <span key={k}>{rendu(t)} </span>
              ))}
              {l.note && <span className="liste__note">{rendu(l.note)}</span>}
            </div>
          </li>
        ))}
      </ol>
    );
  } else {
    corps = (
      <dl className={`liste liste--def fond-carte${diapo ? '' : ' lx-carte'}`}>
        {ill.liste.lignes.map((l, i) => (
          <div key={i}>
            <dt className="liste__k">{fr(l.intitule ?? '')}</dt>
            <dd className="liste__v">
              {l.texte.map((t, k) => (
                <span key={k}>{rendu(t)} </span>
              ))}
            </dd>
          </div>
        ))}
      </dl>
    );
  }
  return (
    <figure className={diapo ? 'slide__fig slide__tf' : 'fig fig--texte'}>
      <Tete ill={ill} diapo={diapo} rendu={rendu} />
      {corps}
      <Pied ill={ill} rendu={rendu} />
    </figure>
  );
}

/** Illustration autonome : l'image, le tableau ou la liste, sa légende, sa conclusion. */
export function IllustrationFigure({ ill }: { ill: I }) {
  if (ill.tableau || ill.liste) return <TexteFigure ill={ill} />;
  if (ill.echange) return <SceneFigure ill={ill} />;
  return (
    <figure className="fig">
      {nomDessin(ill.src) ? (
        <Art nom={nomDessin(ill.src)!} />
      ) : (
        <img src={ill.src} alt={ill.alt} loading="lazy" />
      )}
      <figcaption>
        <span className="fig__cap">{fr(ill.legende)}</span>
        {ill.conclusion && <strong className="fig__concl">{rich(ill.conclusion)}</strong>}
      </figcaption>
    </figure>
  );
}
