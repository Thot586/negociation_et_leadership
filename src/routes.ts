import { fiches, vraiFaux } from './content';
import type { Phase, VoletId } from './content/types';

/**
 * Le guide est découpé en vues : une vue par fiche, plus l'accueil et le glossaire.
 * L'adresse garde une ancre simple :
 * - #ecouter-et-verifier ouvre une fiche ;
 * - #ecouter-et-verifier--exemples ouvre sa sous-partie et s'y cale ;
 * - #g-ecoute-active ouvre l'entrée du glossaire.
 * Lisible partout, y compris dans un aperçu où le chemin ne change pas.
 */
export type ViewId = string;

export type View = {
  id: ViewId;
  kind: 'accueil' | 'fiche' | 'vrai-faux' | 'glossaire';
  volet?: VoletId;
  /** Numéro de la fiche dans tout le guide, à partir de 1. */
  num?: number;
  /** Étape du cycle ou famille de la fiche. */
  phase?: Phase;
  title: string;
  short: string;
  /** Couleur de la vue : un jeton, jamais une couleur en dur. */
  tone: string;
};

/**
 * Les quatre parties, avec un seul nom chacune, le même partout : barre, accueil, fiches, présentation.
 * `desc` : ce que la partie contient, en une ligne, pour l'accueil et le plan.
 */
export const VOLETS: { id: VoletId; label: string; court: string; title: string; desc: string }[] = [
  { id: 'socle', label: 'Socle', court: 'Socle', title: 'Socle', desc: 'Le stress, l’écoute, les émotions.' },
  { id: 'negociation', label: 'Négocier', court: 'Négocier', title: 'Négocier', desc: 'Avant, pendant, après une discussion qui compte.' },
  { id: 'leadership', label: 'Diriger', court: 'Diriger', title: 'Diriger', desc: 'Faire parler, faire un retour, décider, déléguer.' },
  { id: 'pratique', label: 'En pratique', court: 'En pratique', title: 'En pratique', desc: 'Patients, famille, jeune entreprise, entre cultures.' },
];

/** Étapes du cycle de négociation : nom court pour la barre, le plan et la carte de l'accueil. */
export const ETAPES: { id: 'avant' | 'pendant' | 'conclure' | 'apres'; label: string }[] = [
  { id: 'avant', label: 'Avant' },
  { id: 'pendant', label: 'Pendant' },
  { id: 'conclure', label: 'Conclure' },
  { id: 'apres', label: 'Après' },
];

export const voletParId = Object.fromEntries(VOLETS.map((v) => [v.id, v])) as Record<VoletId, (typeof VOLETS)[number]>;

const fichesTriees = VOLETS.flatMap((v) => fiches.filter((f) => f.volet === v.id));

/** Les vues d'un volet : ses fiches, puis son vrai ou faux. */
/** Numéro d'une fiche dans tout le guide, comme dans le plan : 1 à 5 pour le socle, puis la suite. */
const numero = (id: string) => fichesTriees.findIndex((f) => f.id === id) + 1;

const vuesDuVolet = (v: VoletId): View[] => {
  const fs = fichesTriees.filter((f) => f.volet === v);
  return [
    ...fs.map((f): View => ({ id: f.id, kind: 'fiche', volet: v, num: numero(f.id), phase: f.phase, title: f.titre, short: f.court, tone: `var(--tone-${v})` })),
    ...vraiFaux
      .filter((q) => q.volet === v && fs.length > 0)
      .map((q): View => ({ id: q.id, kind: 'vrai-faux', volet: v, phase: q.phase, title: q.titre, short: q.court, tone: `var(--tone-${v})` })),
  ];
};

export const VIEWS: View[] = [
  { id: 'accueil', kind: 'accueil', title: 'Accueil', short: 'Accueil', tone: 'var(--ink)' },
  ...VOLETS.flatMap((v) => vuesDuVolet(v.id)),
  { id: 'glossaire', kind: 'glossaire', title: 'Glossaire et sources', short: 'Glossaire', tone: 'var(--warn)' },
];

export const viewById: Record<string, View> = Object.fromEntries(VIEWS.map((v) => [v.id, v]));

/** Ordre de lecture : les fiches des volets avec leur vrai ou faux, puis le glossaire. */
export const ORDER: ViewId[] = VIEWS.filter((v) => v.kind === 'fiche' || v.kind === 'vrai-faux').map((v) => v.id);

export const SEP = '--';

export type Route = { view: ViewId; target: string | null };

export function parseHash(hash: string): Route {
  const id = decodeURIComponent(hash.replace(/^#/, ''));
  if (!id) return { view: 'accueil', target: null };
  if (id in viewById) return { view: id, target: null };
  if (id.startsWith('g-')) return { view: 'glossaire', target: id };
  if (id === 'sources') return { view: 'glossaire', target: 'sources' };
  const [fiche] = id.split(SEP);
  if (id.includes(SEP) && fiche in viewById) return { view: fiche, target: id };
  return { view: 'accueil', target: null };
}

export function neighbours(view: ViewId): { prev: View | null; next: View | null } {
  const i = ORDER.indexOf(view);
  if (view === 'glossaire') return { prev: ORDER.length ? viewById[ORDER[ORDER.length - 1]] : viewById.accueil, next: null };
  if (i < 0) return { prev: null, next: viewById[ORDER[0] ?? 'glossaire'] };
  return {
    prev: i > 0 ? viewById[ORDER[i - 1]] : viewById.accueil,
    next: i < ORDER.length - 1 ? viewById[ORDER[i + 1]] : viewById.glossaire,
  };
}

/** L'ancre mène-t-elle à une vue ? « #contenu » (lien d'évitement) reste une ancre ordinaire. */
export function isRouteHash(hash: string): boolean {
  const id = decodeURIComponent(hash.replace(/^#/, ''));
  if (id === '' || id in viewById || id.startsWith('g-') || id === 'sources') return true;
  return id.includes(SEP) && id.split(SEP)[0] in viewById;
}
