import { glossaire } from './glossaire';
import { sources } from './sources';
import { ficheEcouterVerifier } from './fiches/ecouter-verifier';
import { fichePostureDepart } from './fiches/posture-depart';
import { ficheStress } from './fiches/stress';
import { ficheEmotions } from './fiches/emotions';
import { ficheEmpathieAffirmation } from './fiches/empathie-affirmation';
import { ficheMonBut } from './fiches/mon-but';
import { ficheSansAccord } from './fiches/sans-accord';
import { ficheLAutre } from './fiches/l-autre';
import { ficheEchanger } from './fiches/echanger';
import { fichePremiereOffre } from './fiches/premiere-offre';
import { ficheSousPression } from './fiches/sous-pression';
import { ficheHonnetete } from './fiches/honnetete';
import { ficheEngagement } from './fiches/engagement';
import { ficheDebriefer } from './fiches/debriefer';
import { ficheSecuritePsychologique } from './fiches/securite-psychologique';
import { ficheRetour } from './fiches/retour';
import { ficheDecider } from './fiches/decider';
import { ficheEquipeSoins } from './fiches/equipe-soins';
import { fichePatients } from './fiches/patients';
import { ficheFamille } from './fiches/famille';
import { ficheJeuneEntreprise } from './fiches/jeune-entreprise';
import { ficheInterculturel } from './fiches/interculturel';
import { ficheMunichCuba } from './fiches/munich-cuba';
import { ficheProgresser } from './fiches/progresser';
export { vraiFaux } from './vrai-faux';

/** Toutes les fiches, dans l'ordre de lecture. */
export const fiches = [fichePostureDepart, ficheStress, ficheEcouterVerifier, ficheEmotions, ficheEmpathieAffirmation, ficheMonBut, ficheSansAccord, ficheLAutre, ficheEchanger, fichePremiereOffre, ficheSousPression, ficheHonnetete, ficheEngagement, ficheDebriefer, ficheSecuritePsychologique, ficheRetour, ficheDecider, ficheEquipeSoins, fichePatients, ficheFamille, ficheJeuneEntreprise, ficheInterculturel, ficheMunichCuba, ficheProgresser];

export const tousLesTermes = glossaire;
export const toutesLesSources = sources;

export const termeParId = Object.fromEntries(tousLesTermes.map((t) => [t.id, t]));
export const sourceParId = Object.fromEntries(toutesLesSources.map((s) => [s.id, s]));
