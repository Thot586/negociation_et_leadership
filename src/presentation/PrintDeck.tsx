import { useEffect, useLayoutEffect, useMemo, useRef } from 'react';
import { suisLaBarre } from '../../vendor/socle/barre.js';
import { Gestes } from '../components/Gestes';
import { Icon } from '../components/Icon';
import { HASH_COMPOSITION, buildDeck, chargerSeance, fichesPresentables } from './deck';
import { SlideView } from './Slide';

/** Une diapositive par page. Sans séance choisie, toutes les fiches qui ont des diapositives. */
export function PrintDeck() {
  const deck = useMemo(() => {
    const s = chargerSeance();
    return buildDeck(s.length ? s : fichesPresentables.map((f) => f.id));
  }, []);
  const barre = useRef<HTMLElement>(null);
  useLayoutEffect(() => (barre.current ? suisLaBarre(barre.current) : undefined), []);
  useEffect(() => {
    const avant = document.title;
    document.title = 'Diapositives à imprimer';
    return () => {
      document.title = avant;
    };
  }, []);
  return (
    <div className="print-deck">
      <header className="print-deck__bar barre-fixe" ref={barre}>
        <Gestes retour={HASH_COMPOSITION} />
        <button type="button" className="lx-touche lx-touche--pleine" onClick={() => window.print()}>
          <Icon name="print" />
          Imprimer
        </button>
      </header>
      <div className="print-deck__pages">
        {deck.map((s, i) => (
          <div key={s.key} className="print-page">
            <SlideView slide={s} etape={s.kind === 'diapo' ? (s.diapo.etapes ?? 0) : 0} numero={i + 1} total={deck.length} imprimer />
          </div>
        ))}
      </div>
    </div>
  );
}
