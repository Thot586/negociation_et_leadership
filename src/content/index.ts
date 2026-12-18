import { glossaire } from './glossaire';
import { sources } from './sources';
import { ficheExemple, sourcesExemple, termesExemple } from './fiche-exemple';

/** Toutes les fiches, dans l'ordre de lecture. Les vraies fiches remplaceront la fiche d'exemple. */
export const fiches = [ficheExemple];

export const tousLesTermes = [...glossaire, ...termesExemple];
export const toutesLesSources = [...sources, ...sourcesExemple];

export const termeParId = Object.fromEntries(tousLesTermes.map((t) => [t.id, t]));
export const sourceParId = Object.fromEntries(toutesLesSources.map((s) => [s.id, s]));
