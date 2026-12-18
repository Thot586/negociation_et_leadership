import { useMemo } from 'react';
import { useTheme } from '../hooks/useTheme';
import { Composition } from './Composition';
import { Deck } from './Deck';
import { parsePres } from './deck';
import { PrintDeck } from './PrintDeck';
import { Speaker } from './Speaker';

/** Les écrans du mode présentation : composition, diaporama, vue orateur, impression. */
export function PresentationApp({ hash }: { hash: string }) {
  useTheme(); // applique le thème choisi, clair par défaut
  const route = useMemo(() => parsePres(hash), [hash]);
  switch (route.kind) {
    case 'composition':
      return <Composition />;
    case 'orateur':
      return <Speaker />;
    case 'imprimer':
      return <PrintDeck />;
    case 'deck':
      return <Deck key={hash} route={route} />;
  }
}
