/**
 * Données du mode présentation : modules, séance, diapositives, adresses, mémoire sur l'appareil.
 * Tout se calcule à partir des fiches : rien n'est écrit deux fois.
 */
import { applicationDe } from '../content/applications';
import { fiches as fichesGuide, sourceParId, vraiFaux } from '../content';
import type { Diapo, Essai, Fiche, VraiFaux } from '../content/types';
import { demoFiches } from './demo';

/** Par diapositive : 4 affirmations au plus, pour tenir à tous les formats d'écran. */
const PAR_DIAPO = 4;

/** Découpe en paquets de taille voisine : 10 donne 4, 3, 3. */
function paquets<T>(xs: T[]): T[][] {
  const n = Math.max(1, Math.ceil(xs.length / PAR_DIAPO));
  const out: T[][] = [];
  let i = 0;
  for (let k = 0; k < n; k++) {
    const t = Math.ceil((xs.length - i) / (n - k));
    out.push(xs.slice(i, i + t));
    i += t;
  }
  return out;
}

/**
 * Le vrai ou faux d'une partie, en diapositives : toutes les affirmations d'abord, puis les réponses.
 * Une affirmation garde son numéro d'un bout à l'autre. L'explication complète va dans les notes.
 */
export function ficheDeVraiFaux(q: VraiFaux): Fiche {
  const num = (i: number) => `${i + 1}.`;
  const lots = paquets(q.questions.map((x, i) => ({ x, i })));
  const suite = (k: number) => (lots.length > 1 ? ` (${k + 1} sur ${lots.length})` : '');
  const diapos: Diapo[] = [
    {
      id: 'titre',
      gabarit: 'titre',
      titre: q.titre,
      puces: [],
      notes: 'Chacun note vrai ou faux pour chaque affirmation. Les réponses viennent après toutes les affirmations.',
    },
    ...lots.map(
      (lot, k): Diapo => ({
        id: `questions-${k + 1}`,
        gabarit: 'liste',
        titre: `Vrai ou faux ?${suite(k)}`,
        puces: lot.map(({ x }) => x.affirmation),
        numeroDepart: lot[0].i + 1,
        notes: lot.map(({ x, i }) => `${num(i)} ${x.affirmation}`).join(' '),
      }),
    ),
    ...lots.map(
      (lot, k): Diapo => ({
        id: `reponses-${k + 1}`,
        gabarit: 'liste',
        titre: `Les réponses${suite(k)}`,
        puces: lot.map(({ x }) => x.court),
        numeroDepart: lot[0].i + 1,
        etapes: lot.length,
        notes: lot.map(({ x, i }) => `${num(i)} ${x.vrai ? 'Vrai' : 'Faux'}. ${x.explication.join(' ')}`).join(' '),
      }),
    ),
  ];
  return {
    id: q.id,
    titre: q.titre,
    court: q.court,
    volet: q.volet,
    phase: q.phase,
    essentiel: { idee: [], gestes: [] },
    lecture: [],
    exemples: [],
    diapos,
  };
}

/** L'exercice de la fiche, en dernière diapositive : les étapes à l'écran, le moment et le bilan dans les notes. */
function diapoEssai(e: Essai): Diapo {
  return {
    id: 'a-essayer',
    gabarit: 'liste',
    titre: 'À essayer',
    numeroDepart: 1,
    puces: e.etapes,
    notes: `${e.quand} ${e.etapes.join(' ')} Après : ${e.bilan}`.replace(/\[\[[^|\]]+\|([^\]]+)\]\]/g, '$1').replace(/\[\[([^\]]+)\]\]/g, '$1'),
  };
}

function avecApplication(f: Fiche): Fiche {
  const app = applicationDe(f);
  if (!app || f.diapos.length === 0) return f;
  const [titre, ...contenu] = f.diapos;
  const situation: Diapo = {
    id: 'situation-a-resoudre',
    gabarit: 'idee',
    titre: app.question,
    puces: [app.situation, app.objectif],
    notes: `${app.situation} ${app.question} ${app.objectif}`,
  };
  const references = app.sources.map((id) => sourceParId[id]?.texte).filter(Boolean);
  const reponse: Diapo = {
    id: 'reponse-a-la-situation',
    gabarit: 'idee',
    titre: 'Réponse à la situation',
    puces: app.reponse,
    notes: [...app.reponse, ...references].join(' '),
  };
  return {
    ...f,
    diapos: [titre, situation, ...contenu, reponse, ...(f.essai ? [diapoEssai(f.essai)] : [])],
  };
}

/** Les fiches du guide, chaque partie suivie de son vrai ou faux. */
const guide: Fiche[] = [...fichesGuide.map(avecApplication), ...vraiFaux.map(ficheDeVraiFaux)];

/** En développement, des fiches d'essai complètent les fiches du guide pour vérifier tous les gabarits. */
export const fichesPresentables: Fiche[] = import.meta.env.DEV ? [...guide, ...demoFiches] : guide;

export const ficheParId = (id: string) => fichesPresentables.find((f) => f.id === id);

/* ------------------------------------------------------------------ modules */

export type Module = {
  id: string;
  titre: string;
  /** Jeton de couleur. */
  ton: string;
  accepte: (f: Fiche) => boolean;
};

const transversal = (re: RegExp) => (f: Fiche) => f.phase === 'transversal' && re.test(f.id);

/**
 * Un module par partie du plan. Les fiches de contexte, le cas d'école et la partie « progresser »
 * se reconnaissent à leur identifiant tant que le type `Fiche` n'a pas de champ pour la partie.
 */
export const MODULES: Module[] = [
  { id: 'socle', titre: 'Socle', ton: 'var(--tone-socle)', accepte: (f) => f.phase === 'socle' },
  { id: 'avant', titre: 'Négocier : avant', ton: 'var(--tone-negociation)', accepte: (f) => f.phase === 'avant' },
  { id: 'pendant', titre: 'Négocier : pendant', ton: 'var(--tone-negociation)', accepte: (f) => f.phase === 'pendant' },
  {
    id: 'conclure',
    titre: 'Conclure et après',
    ton: 'var(--tone-negociation)',
    accepte: (f) => f.phase === 'conclure' || f.phase === 'apres',
  },
  { id: 'diriger', titre: 'Diriger', ton: 'var(--tone-leadership)', accepte: (f) => f.phase === 'leadership' },
  { id: 'contextes', titre: 'Contextes', ton: 'var(--tone-pratique)', accepte: (f) => f.phase === 'contextes' },
  { id: 'cas', titre: 'Cas d’école', ton: 'var(--tone-pratique)', accepte: (f) => f.phase === 'cas' },
  { id: 'progresser', titre: 'Progresser', ton: 'var(--tone-pratique)', accepte: (f) => f.phase === 'progresser' },
  {
    id: 'contextes',
    titre: 'Contextes',
    ton: 'var(--nt)',
    accepte: transversal(/patient|famille|entreprise|interculturel|contexte/),
  },
  { id: 'cas', titre: 'Cas d’école', ton: 'var(--nt)', accepte: transversal(/munich|cuba|cas-/) },
  { id: 'progresser', titre: 'Progresser', ton: 'var(--nt)', accepte: transversal(/entrain|profil|progress|carte/) },
];

const AUTRES: Module = { id: 'autres', titre: 'Autres fiches', ton: 'var(--nt)', accepte: () => true };

export function moduleDe(f: Fiche): Module {
  return MODULES.find((m) => m.accepte(f)) ?? AUTRES;
}

/** Les modules qui ont des fiches, avec leurs fiches dans l'ordre du guide. */
export function modulesAvecFiches(): { module: Module; fiches: Fiche[] }[] {
  const res = [...MODULES, AUTRES].map((m) => ({ module: m, fiches: [] as Fiche[] }));
  for (const f of fichesPresentables) {
    const m = moduleDe(f);
    res.find((r) => r.module.id === m.id)!.fiches.push(f);
  }
  return res.filter((r) => r.fiches.length > 0);
}

/** Place d'une fiche dans le guide, pour garder l'ordre du guide quand on coche. */
const rangGuide = (id: string) => modulesAvecFiches().flatMap((r) => r.fiches).findIndex((f) => f.id === id);

/** Ajoute une fiche à la séance, avant la première fiche qui la suit dans le guide. */
export function ajouter(seance: string[], id: string): string[] {
  if (seance.includes(id)) return seance;
  const r = rangGuide(id);
  const i = seance.findIndex((x) => rangGuide(x) > r);
  return i < 0 ? [...seance, id] : [...seance.slice(0, i), id, ...seance.slice(i)];
}

/* --------------------------------------------------------------- diapositives */

export type DiapoDeck =
  | {
      kind: 'diapo';
      key: string;
      fiche: Fiche;
      diapo: Diapo;
      module: Module;
      /** Position dans la fiche, à partir de 1. */
      rang: number;
      total: number;
    }
  | {
      kind: 'plan';
      key: string;
      /** La fiche qui commence ou celle qui termine le parcours. */
      fiche: Fiche;
      module: Module;
      seance: string[];
      fin?: true;
    };

export const PLAN = 'plan';

/** Nombre de révélations d'une diapositive. */
export const etapesDe = (d: DiapoDeck) => (d.kind === 'diapo' ? (d.diapo.etapes ?? 0) : 0);

/** Le plan situe chaque nouvelle fiche et clôt le parcours. */
export function buildDeck(ids: string[]): DiapoDeck[] {
  const liste = ids.map(ficheParId).filter((f): f is Fiche => !!f && f.diapos.length > 0);
  const seance = liste.map((f) => f.id);
  const out: DiapoDeck[] = [];
  liste.forEach((f) => {
    const module = moduleDe(f);
    out.push({ kind: 'plan', key: `${f.id}/${PLAN}`, fiche: f, module, seance });
    f.diapos.forEach((d, j) => out.push({ kind: 'diapo', key: `${f.id}/${d.id}`, fiche: f, diapo: d, module, rang: j + 1, total: f.diapos.length }));
  });
  const derniere = liste.at(-1);
  if (derniere) {
    out.push({
      kind: 'plan', key: `${derniere.id}/plan-fin`, fiche: derniere, module: moduleDe(derniere), seance, fin: true,
    });
  }
  return out;
}

/* ------------------------------------------------------------------ adresses */

export type PresRoute =
  | { kind: 'composition' }
  | { kind: 'deck'; fiche: string; diapo: string | null; etape: number; seul: boolean }
  | { kind: 'orateur' }
  | { kind: 'imprimer' };

export const isPresHash = (h: string) => h.startsWith('#/presenter');

export function parsePres(hash: string): PresRoute {
  const [chemin, requete = ''] = hash.replace(/^#\/presenter\/?/, '').split('?');
  const parts = chemin.split('/').filter(Boolean).map(decodeURIComponent);
  if (parts.length === 0) return { kind: 'composition' };
  if (parts[0] === 'orateur') return { kind: 'orateur' };
  if (parts[0] === 'imprimer') return { kind: 'imprimer' };
  const etape = Number.parseInt(parts[2] ?? '0', 10);
  return {
    kind: 'deck',
    fiche: parts[0],
    diapo: parts[1] ?? null,
    etape: Number.isFinite(etape) && etape > 0 ? etape : 0,
    seul: requete.split('&').includes('seul') || parts.length === 1,
  };
}

export function hashDeck(key: string, etape: number, seul: boolean): string {
  const [f, d] = key.split('/');
  return `#/presenter/${f}/${d}${etape > 0 ? `/${etape}` : ''}${seul ? '?seul' : ''}`;
}

export const HASH_COMPOSITION = '#/presenter';
export const HASH_ORATEUR = '#/presenter/orateur';
export const HASH_IMPRIMER = '#/presenter/imprimer';

/** Adresse de la présentation d'une seule fiche. */
export const hashFiche = (id: string) => `#/presenter/${id}`;

/* ------------------------------------------------- mémoire sur l'appareil */

const K_SEANCE = 'presentation-seance';
const K_REPRISE = 'presentation-reprise';

function lire<T>(k: string): T | null {
  try {
    return JSON.parse(localStorage.getItem(k) ?? 'null') as T | null;
  } catch {
    return null;
  }
}

function ecrire(k: string, v: unknown) {
  try {
    localStorage.setItem(k, JSON.stringify(v));
  } catch {
    /* stockage indisponible : la présentation continue sans mémoire */
  }
}

const estListe = (v: unknown): v is string[] => Array.isArray(v) && v.every((x) => typeof x === 'string');

export function chargerSeance(): string[] {
  const v = lire<unknown>(K_SEANCE);
  return estListe(v) ? v.filter((id) => ficheParId(id)) : [];
}

export const garderSeance = (ids: string[]) => ecrire(K_SEANCE, ids);

export type Reprise = { seance: string[]; key: string; etape: number; seul: boolean };

export function chargerReprise(): Reprise | null {
  const r = lire<Partial<Reprise>>(K_REPRISE);
  if (!r || !estListe(r.seance) || typeof r.key !== 'string') return null;
  const deck = buildDeck(r.seance);
  if (!deck.some((s) => s.key === r.key)) return null;
  return { seance: r.seance, key: r.key, etape: typeof r.etape === 'number' ? r.etape : 0, seul: !!r.seul };
}

export const garderReprise = (r: Reprise) => ecrire(K_REPRISE, r);

/** Séance et diapositive de départ pour une adresse de présentation. */
export function departDe(route: Extract<PresRoute, { kind: 'deck' }>): { seance: string[]; key: string | null; seul: boolean } {
  const stock = chargerSeance();
  const seul = route.seul || !stock.includes(route.fiche);
  const seance = seul ? [route.fiche] : stock;
  const deck = buildDeck(seance);
  const key = route.diapo ? `${route.fiche}/${route.diapo}` : null;
  const trouve = deck.find((s) => s.key === key) ?? deck.find((s) => s.fiche.id === route.fiche);
  return { seance, key: trouve?.key ?? null, seul };
}
