import { glossaire } from './glossaire';
import { sources } from './sources';
import { ficheEcouterVerifier } from './fiches/ecouter-verifier';
import { fichePostureDepart } from './fiches/posture-depart';

/** Toutes les fiches, dans l'ordre de lecture. */
export const fiches = [fichePostureDepart, ficheEcouterVerifier];

export const tousLesTermes = glossaire;
export const toutesLesSources = sources;

export const termeParId = Object.fromEntries(tousLesTermes.map((t) => [t.id, t]));
export const sourceParId = Object.fromEntries(toutesLesSources.map((s) => [s.id, s]));
