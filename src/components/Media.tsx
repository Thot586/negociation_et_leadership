import type { Illustration as I } from '../content/types';
import { fr, rich } from '../lib/text';

/** Illustration autonome : l'image, sa légende, sa conclusion. */
export function IllustrationFigure({ ill }: { ill: I }) {
  return (
    <figure className="fig">
      <img src={ill.src} alt={ill.alt} loading="lazy" />
      <figcaption>
        <span className="fig__cap">{fr(ill.legende)}</span>
        {ill.conclusion && <strong className="fig__concl">{rich(ill.conclusion)}</strong>}
      </figcaption>
    </figure>
  );
}
