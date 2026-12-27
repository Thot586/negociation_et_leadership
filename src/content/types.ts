/**
 * Types des contenus du guide.
 *
 * Un contenu s'écrit une fois, dans une fiche, et s'affiche en deux modes :
 * - lecture : le texte complet, en facile à lire et à comprendre (FALC) ;
 * - présentation : des diapositives en style télégraphique, avec les phrases complètes dans les notes.
 *
 * Syntaxe des textes :
 * - **mot** : gras ;
 * - [[id]] ou [[id|texte affiché]] : mot du glossaire, surligné, avec sa définition au survol.
 * Une phrase par chaîne : chaque phrase s'affiche sur sa propre ligne.
 *
 * Les identifiants sont stables et lisibles (`avant-ce-que-je-veux`) : ils servent d'adresse
 * et ne changent pas quand on réordonne les fiches.
 */

/** Niveau de preuve d'un geste. */
export type Preuve = 'A' | 'B' | 'C' | 'D';

export const PREUVES: Record<Preuve, { label: string; detail: string }> = {
  A: { label: 'Preuve A', detail: 'Au moins une méta-analyse, ou une revue systématique d’essais' },
  B: { label: 'Preuve B', detail: 'Plusieurs études concordantes, ou une revue d’études d’observation' },
  C: { label: 'Preuve C', detail: 'Une étude isolée, des observations, ou un résultat étendu à une autre situation' },
  D: { label: 'Preuve D', detail: 'Avis de praticiens, principe, ou cas historique' },
};

/** Les 3 volets du guide, dans l'ordre de la barre : négociation, socle commun, leadership. */
export type VoletId = 'negociation' | 'socle' | 'leadership' | 'pratique';

/** Étape du cycle de négociation, ou famille de fiches hors cycle. */
export type Phase = 'avant' | 'pendant' | 'conclure' | 'apres' | 'transversal' | 'socle' | 'leadership' | 'contextes' | 'cas' | 'progresser';

/** Contextes des exemples. */
export type Contexte = 'equipe-soignante' | 'startup' | 'famille' | 'patients' | 'recherche' | 'interculturel';

export const CONTEXTES: Record<Contexte, string> = {
  'equipe-soignante': 'Équipe soignante',
  startup: 'Jeune entreprise',
  famille: 'Famille',
  patients: 'Patients',
  recherche: 'Collaboration de recherche',
  interculturel: 'Entre cultures',
};

/**
 * Les deux vitesses de lecture : version courte pour le quotidien, version complète pour les accords importants.
 * Sur un geste ou une section : absent, le contenu figure dans les deux versions ;
 * 'complet', seulement dans la version complète ; 'court', seulement dans la version courte.
 * Un contenu ne s'écrit qu'une fois : l'interrupteur « Court / Complet » filtre, il ne réécrit rien.
 */
export type Vitesse = 'court' | 'complet';

/** Un geste : ce qu'on fait, avec son niveau de preuve et ses sources. */
export type Geste = {
  id: string;
  /** Texte complet de la lecture, en FALC, avec [[glossaire]]. */
  texte: string;
  /** Version télégraphique pour la diapositive, 12 mots au plus. À écrire à la main. */
  court: string;
  preuve: Preuve;
  /** Identifiants de `sources.ts`. */
  sources: string[];
  /** Absent : les deux vitesses. */
  vitesse?: Vitesse;
};

/** Une version d'une scène : la maladroite ou la réussie. */
export type Version = {
  /** La scène, une phrase par ligne. */
  lines: string[];
  /** Ce qui se passe ensuite. */
  suite: string[];
};

/** Un exemple, replié d'avance, avec sa version maladroite, sa version réussie et son débriefing. Les cas sont fictifs. */
export type Exemple = {
  id: string;
  contexte: Contexte;
  titre: string;
  situation: string[];
  maladroit: Version;
  reussi: Version;
  debrief: string[];
};

/** Tableau à faire et à éviter : en colonnes sur grand écran, en cartes sur téléphone. */
export type FaireEviter = {
  titre?: string;
  lignes: { situation: string; faire: string[]; eviter: string[] }[];
};

/** Une réplique : ce que fait la personne, puis ses mots. Sans mots quand elle se tait. */
export type Replique = { geste: string; mots?: string };

/** La façon qui échoue, en texte seul, à côté de la façon peinte. */
export type AutreFacon = { titre: string; echange: Replique[]; suite: string };

/** Ce que porte toute illustration. Elle se comprend seule : titre, légende, conclusion. */
type IllustrationCommune = {
  id: string;
  legende: string;
  conclusion?: string;
  /** Titre posé au-dessus d'une image peinte, d'un tableau ou d'une liste. */
  titre?: string;
  /** Une phrase sous le titre : qui, où, quand. */
  contexte?: string;
  /** Le chiffre ou le rappel à garder, sous la conclusion. */
  repere?: string;
};

/** Une image : un dessin ou une scène peinte. */
export type IllustrationImage = IllustrationCommune & {
  /** Chemin dans `public/` ou identifiant d'un dessin de `src/art/`. */
  src: string;
  /** Description pour les lecteurs d'écran. */
  alt: string;
  /** L'échange montré sur l'image, étape par étape. L'image peinte ne porte aucun texte. */
  echange?: Replique[];
  /** Le nom de la façon peinte, et ce qui se passe ensuite. */
  titreEchange?: string;
  suite?: string;
  autre?: AutreFacon;
  tableau?: never;
  liste?: never;
};

/** Un tableau en vrai texte, sans image. */
export type IllustrationTableau = IllustrationCommune & {
  titre: string;
  tableau: Pick<Tableau, 'coin' | 'colonnes' | 'lignes'>;
  liste?: never;
  src?: never;
  alt?: never;
};

/** Une liste en vrai texte, sans image : numérotée, ou un intitulé puis son texte. */
export type IllustrationListe = IllustrationCommune & {
  titre: string;
  liste: {
    numerotee?: boolean;
    lignes: { intitule?: string; texte: string[]; note?: string }[];
  };
  tableau?: never;
  src?: never;
  alt?: never;
};

/** Illustration facultative : une image, un tableau ou une liste. */
export type Illustration = IllustrationImage | IllustrationTableau | IllustrationListe;

/**
 * Vidéo pas à pas facultative : version 16:9 et version recomposée en hauteur pour téléphone.
 * Chaque étape a son repère dans le temps, son libellé court et son texte complet.
 */
export type Video = {
  id: string;
  src: string;
  poster: string;
  portrait?: { src: string; poster: string };
  title: string;
  steps: { t: number; label: string; title: string; lines: string[] }[];
};

/**
 * Tableau de comparaison : des colonnes, des lignes avec leur intitulé, une ou plusieurs phrases par case.
 * En colonnes sur grand écran, une carte par ligne sur téléphone, intitulés de colonnes gardés.
 */
export type Tableau = {
  id: string;
  titre: string;
  /** Intitulé de la colonne des lignes (par exemple « Situation »). */
  coin: string;
  colonnes: string[];
  /** `note` : une mention sous l'intitulé de la ligne, par exemple ce qui reste à régler. Une case vide reste vide. */
  lignes: { intitule: string; note?: string; cellules: string[][] }[];
};

/** Section de la lecture : repliée derrière un titre qui dit ce qu'elle contient. */
export type SectionLecture = {
  id: string;
  titre: string;
  resume: string;
  lines: string[];
  /** Identifiants de `sources.ts` sur lesquels s'appuie la section. */
  sources?: string[];
  /** Absent : les deux vitesses. */
  vitesse?: Vitesse;
  /** Identifiant d'un dessin de `illustrations`, montré dans la section. */
  illustration?: string;
};

/** Gabarits de diapositive du mode présentation. */
export type Gabarit = 'titre' | 'idee' | 'liste' | 'compare' | 'schema' | 'video' | 'cas';

/**
 * Diapositive : écrite à la main, jamais dérivée du texte de lecture.
 * Puces télégraphiques, phrases complètes dans les notes de l'orateur.
 *
 * Mise en page fluide : la diapositive s'adapte à chaque taille et chaque format d'écran
 * (conteneur `container-type: size`, unités `cqw`, `cqh`, `cqmin` avec `clamp()`).
 * Aucune scène fixe mise à l'échelle : le contenu s'écrit donc pour tenir à tous les ratios,
 * environ 6 lignes courtes ou 4 puces, un seul média.
 */
export type Diapo = {
  /** Stable : fixe l'adresse de la diapositive. */
  id: string;
  gabarit: Gabarit;
  titre: string;
  /** Style télégraphique, 12 mots au plus par puce. */
  puces?: string[];
  /** Nombre de révélations progressives : la diapositive montre `puces.slice(0, etape)`. */
  etapes?: number;
  /** Gabarit `liste` : puces numérotées à partir de ce nombre (vrai ou faux sur plusieurs diapositives). */
  numeroDepart?: number;
  /**
   * Gabarit `compare` : titres des deux colonnes. Les puces se répartissent en deux moitiés égales,
   * la première à gauche, la seconde à droite.
   */
  colonnes?: [string, string];
  /** `ref` : identifiant de l'illustration ou de la vidéo de la fiche. */
  media?: { type: 'illustration' | 'video'; ref: string };
  /** Phrases complètes pour l'orateur. Absentes du DOM tant qu'elles ne sont pas affichées. */
  notes: string;
};

/**
 * Un exercice court, à faire dans la vie réelle : le moment, deux ou trois étapes tirées des gestes de la fiche,
 * puis une question de bilan à noter dans le carnet. Aucune affirmation nouvelle : les gestes portent déjà leurs sources.
 */
export type Essai = {
  /** Le moment où le faire, une situation du quotidien. */
  quand: string;
  /** Deux ou trois étapes, une phrase chacune, avec [[glossaire]]. */
  etapes: string[];
  /** La question à se poser après. */
  bilan: string;
};

export type Fiche = {
  id: string;
  titre: string;
  /** Titre court, pour la barre de navigation. */
  court: string;
  volet: VoletId;
  phase: Phase;
  /** L'essentiel, visible en haut : une idée, quelques gestes. */
  essentiel: { idee: string[]; gestes: Geste[] };
  lecture: SectionLecture[];
  exemples: Exemple[];
  faireEviter?: FaireEviter;
  /** Comparaisons : chacune devient une sous-partie repliée. */
  tableaux?: Tableau[];
  illustration?: Illustration;
  /** Autres dessins de la fiche, appelés par une section de lecture (`illustration`) ou une diapositive (`media.ref`). */
  illustrations?: Illustration[];
  video?: Video;
  /** Exercice à faire dans la vie réelle, juste après la vidéo. Absent des fiches 23 (cas historique) et 24 (l'entraînement). */
  essai?: Essai;
  /** Écran d'ouverture d'une partie, avant les gestes : la frise de Munich en tête de la négociation. */
  ouverture?: Illustration;
  /**
   * Encadré de deux lignes : la même étape du cycle à Munich en 1972 et à Cuba en 1962.
   * La comparaison complète est dans la fiche 23. Un cas historique illustre, il ne prouve pas.
   */
  histoire?: { munich: string; cuba: string; sources: string[] };
  /** Outils interactifs qui restent sur l'appareil du lecteur : profil, carnet de débriefing. */
  outils?: ('profil' | 'carnet')[];
  diapos: Diapo[];
};

export type Terme = {
  id: string;
  /** Mot tel qu'il s'affiche dans le glossaire. */
  mot: string;
  /** Forme développée, ou « mot anglais ». */
  full?: string;
  /** Définition en FALC, une phrase par ligne. */
  definition: string[];
};

export type TypeSource = 'meta-analyse' | 'etude' | 'ouvrage' | 'article' | 'interculturel';

/** Référence citée. Chaque fiche renvoie à ses sources par identifiant. */
export type Source = {
  id: string;
  /** Référence complète. */
  texte: string;
  type: TypeSource;
  niveau: Preuve;
  doi?: string;
  url?: string;
};

/** Une affirmation du vrai ou faux de fin de partie. */
export type QuestionVF = {
  id: string;
  /** L'affirmation, en FALC. */
  affirmation: string;
  vrai: boolean;
  /** Version télégraphique pour la diapositive de réponse, 12 mots au plus. */
  court: string;
  /** La réponse expliquée, une phrase par ligne. */
  explication: string[];
  /** Fiche où le lecteur retrouve le sujet. */
  fiche: string;
  sources: string[];
};

/** Vrai ou faux en fin de partie : les questions d'abord, les réponses ensuite. Vrais et faux mêlés. */
export type VraiFaux = {
  id: string;
  volet: VoletId;
  phase: Phase;
  titre: string;
  court: string;
  questions: QuestionVF[];
};
