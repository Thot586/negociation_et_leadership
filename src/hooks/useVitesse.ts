import { useCallback, useState } from 'react';
import type { Vitesse } from '../content/types';

const KEY = 'vitesse';

function lire(): Vitesse {
  try {
    return localStorage.getItem(KEY) === 'complet' ? 'complet' : 'court';
  } catch {
    return 'court';
  }
}

/** Version courte (par défaut) ou complète des fiches, gardée sur l'appareil. */
export function useVitesse(): [Vitesse, (v: Vitesse) => void] {
  const [vitesse, setState] = useState<Vitesse>(lire);
  const set = useCallback((v: Vitesse) => {
    setState(v);
    try {
      if (v === 'court') localStorage.removeItem(KEY);
      else localStorage.setItem(KEY, v);
    } catch {
      /* stockage indisponible : le choix vaut pour la visite */
    }
  }, []);
  return [vitesse, set];
}
