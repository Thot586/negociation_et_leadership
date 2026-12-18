import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 23, cas d'école : Munich 1972 et Cuba 1962, côte à côte.
 *
 * Munich : Aus Politik und Zeitgeschichte 36/2022 (Oberloskamp, Riegler), page de la bpb et communiqué du gouvernement
 * fédéral lus le 18 décembre 2026, Time (2002). Les faits qui ne reposent que sur Wikipédia ne sont pas repris
 * (nombre de ravisseurs compté, noms, heures précises). Les chiffres qui divergent ne sont pas donnés.
 * Cuba : mémorandum de Robert Kennedy (FRUS, document 96), lu le 18 décembre 2026 ; Welch et Blight (1987),
 * Hershberg (1995), Sherwin (2012), White (2007), lus pendant la recherche (recherche/05).
 * Un cas historique illustre, il ne prouve pas : c'est écrit sur la page. Ton sobre, aucune cause jugée.
 */

const gestes: Geste[] = [
  {
    id: 'roles',
    texte:
      'Séparer celui qui parle et celui qui décide. À Munich, les mêmes responsables ont parlé au chef du commando, décidé, et se sont offerts comme otages.',
    court: 'Celui qui parle ne décide pas seul.',
    preuve: 'D',
    sources: ['wolff-2002', 'oberloskamp-2022'],
  },
  {
    id: 'but',
    texte:
      'Chercher ce que l’autre veut au-delà de sa demande. Le commando réclamait des prisonniers. Ses chefs attendaient aussi un écho mondial : ces Jeux étaient retransmis en direct.',
    court: 'Au-delà de la demande, le but.',
    preuve: 'D',
    sources: ['riegler-2022'],
  },
  {
    id: 'groupe',
    texte:
      'Faire délibérer un groupe, avec plusieurs options. À Cuba, le comité réuni par Kennedy discutait d’abord surtout d’une frappe. Onze jours plus tard, presque personne ne la défendait.',
    court: 'Un groupe, plusieurs options.',
    preuve: 'D',
    sources: ['welch-blight-1987'],
  },
  {
    id: 'sortie',
    texte:
      'Laisser à l’autre une issue qu’il peut défendre chez lui. À Cuba : le retrait des missiles, contre la promesse de ne pas envahir l’île. Et une assurance discrète sur les missiles américains en Turquie.',
    court: 'Une issue que l’autre peut défendre.',
    preuve: 'D',
    sources: ['frus-1962-d96', 'hershberg-1995'],
  },
  {
    id: 'apres',
    texte:
      'Après un échec, ouvrir les dossiers et réparer vite. Pour Munich, le pardon officiel de l’Allemagne est venu cinquante ans plus tard.',
    court: 'Après : ouvrir les dossiers, réparer.',
    preuve: 'D',
    sources: ['bundesregierung-2022', 'bpb-2022'],
  },
];

const parId = Object.fromEntries(gestes.map((g) => [g.id, g]));

/** Puce de diapositive tirée du geste : rien n'est écrit deux fois. */
const puce = (id: string) => `${parId[id].court} Preuve ${parId[id].preuve}.`;

const diapos: Diapo[] = [
  {
    id: 'titre',
    gabarit: 'titre',
    titre: 'Munich 1972 et Cuba 1962',
    puces: ['Deux crises, côte à côte.'],
    notes:
      'Deux crises, l’une qui finit en drame, l’autre qui s’arrête au bord de la guerre. Elles illustrent les étapes du cycle. Un cas historique illustre : il ne prouve pas.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Les mêmes questions, deux réponses',
    puces: ['Munich : chaque étape du cycle cède.', 'Cuba : elles tiennent, avec de la chance et un secret.'],
    etapes: 2,
    notes:
      'À Munich, en septembre 1972, onze membres de l’équipe olympique d’Israël et un policier bavarois sont tués. À Cuba, en octobre 1962, les États-Unis et l’Union soviétique trouvent une issue en treize jours. Ces deux histoires sont documentées par des historiens et des archives. Elles restent des histoires : elles ne prouvent aucune méthode.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Cinq leçons',
    puces: [puce('roles'), puce('but'), puce('groupe'), puce('sortie'), puce('apres')],
    etapes: 5,
    notes:
      'Première leçon : celui qui parle ne décide pas seul. Deuxième : au-delà de la demande, chercher le but. Troisième : faire délibérer un groupe, avec plusieurs options. Quatrième : laisser à l’autre une issue qu’il peut défendre chez lui. Cinquième : après un échec, ouvrir les dossiers et réparer. Ces leçons rejoignent des résultats de recherche présentés dans les autres fiches.',
  },
  {
    id: 'tableau',
    gabarit: 'schema',
    titre: 'Point par point',
    media: { type: 'illustration', ref: 'munich-cuba' },
    notes:
      'Les mêmes cinq questions, posées aux deux crises. À Munich, les mêmes responsables parlent et décident, le but du commando n’est pas analysé, le plan B est improvisé, la promesse de départ n’est pas tenue, les dossiers sont niés. À Cuba, un groupe délibère, l’autre peut annoncer une issue chez lui, la quarantaine est ferme et réversible, et une ligne directe suit la crise.',
  },
  {
    id: 'reserves',
    gabarit: 'liste',
    titre: 'Les réserves',
    puces: ['Cuba : de la chance.', 'Cuba : une concession niée des années.', 'Munich : une commission d’historiens, cinquante ans après.'],
    etapes: 3,
    notes:
      'À Cuba, la chance a joué : un sous-marin soviétique a été près de tirer une torpille nucléaire. La concession sur la Turquie a été niée pendant des années. Pour Munich, une commission d’historiens a été annoncée en 2022. Les leçons tirées de ces cas sont des avis, pas des preuves.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'Cuba, Munich',
    colonnes: ['Comme à Cuba', 'Comme à Munich'],
    puces: [
      'Un groupe, plusieurs options.',
      'Un canal discret, un messager de confiance.',
      'Une issue que l’autre peut défendre.',
      'Les mêmes personnes parlent et décident.',
      'Une promesse impossible à tenir.',
      'Des dossiers niés après l’échec.',
    ],
    notes:
      'Comme à Cuba : un groupe qui délibère, avec plusieurs options. Un canal discret, tenu par un messager de confiance. Une issue que l’autre peut défendre chez lui. Comme à Munich, à éviter : les mêmes personnes qui parlent et décident. Une promesse impossible à tenir. Des dossiers niés après l’échec.',
  },
];

export const ficheMunichCuba: Fiche = {
  id: 'munich-et-cuba',
  titre: 'Munich 1972 et Cuba 1962, côte à côte',
  court: 'Munich et Cuba',
  volet: 'pratique',
  phase: 'cas',
  essentiel: {
    idee: ['Deux crises, les mêmes questions : qui décide, que veut l’autre, quelle issue lui laisser.', 'Un cas historique illustre. Il ne prouve pas.'],
    gestes,
  },
  illustration: {
    id: 'munich-cuba',
    src: 'art/munich-cuba.svg',
    alt: 'Tableau comparatif, Munich 1972 et Cuba 1962. Qui parle, qui décide ? À Munich, les mêmes ministres parlent, décident et s’offrent en otages ; à Cuba, un groupe délibère et un frère porte les messages discrets. Que veut l’autre ? À Munich, le but du commando, l’écho mondial, n’est pas analysé ; à Cuba, l’autre doit pouvoir annoncer une issue chez lui. Quel plan B ? Munich : un plan improvisé, des forces mal préparées ; Cuba : un geste ferme et réversible, la quarantaine navale. Quelle sortie pour l’autre ? Munich : une promesse de départ jamais tenue ; Cuba : la non-invasion de Cuba et une assurance discrète sur la Turquie. Et après ? Munich : dossiers niés, pardon officiel cinquante ans plus tard ; Cuba : une ligne directe entre Washington et Moscou. En bas : Cuba a aussi eu de la chance, et une concession tenue secrète des années.',
    legende: 'Oberloskamp, Riegler, 2022. Gouvernement fédéral, 2022. Welch et Blight, 1987. Kennedy, 1962. Hershberg, 1995.',
    conclusion: 'Les mêmes questions, posées tôt, changent la fin. Ces cas l’illustrent sans le prouver.',
  },
  lecture: [
    {
      id: 'munich',
      titre: 'Munich, 5 et 6 septembre 1972',
      resume: 'Une journée, et chaque étape cède.',
      lines: [
        'À l’aube du 5 septembre, huit membres de Septembre noir entrent dans le village olympique.',
        'Deux membres de l’équipe d’Israël sont tués. Neuf sont pris en otages.',
        'Les ravisseurs réclament la libération de plus de 200 prisonniers, puis un avion pour Le Caire.',
        'Les échéances sont repoussées plusieurs fois.',
        'Le soir, sur la base aérienne de Fürstenfeldbruck, l’embuscade échoue.',
        'Les neuf otages sont tués, avec un policier bavarois et cinq ravisseurs. Trois ravisseurs sont arrêtés.',
        'En mémoire des onze membres de l’équipe olympique d’Israël, et du policier tué.',
      ],
      sources: ['wolff-2002', 'bpb-2022', 'bundesregierung-2022'],
    },
    {
      id: 'munich-cycle',
      titre: 'Munich, étape par étape',
      resume: 'Préparation, rôles, but, ruse, après.',
      lines: [
        '**Avant** : ni plan de crise, ni unité spéciale, ni négociateur formé.',
        '**Ceux qui comptent** : la police relevait de la Bavière. L’armée, qui avait des tireurs entraînés, ne pouvait pas intervenir.',
        '**L’autre** : Septembre noir servait de couverture au Fatah. Ses chefs attendaient un écho mondial : environ 900 millions de spectateurs.',
        '**Pendant** : les mêmes responsables parlaient au chef du commando, décidaient, et se sont offerts comme otages.',
        '**Conclure** : une promesse de départ vers Le Caire, sans les moyens de tenir la ruse.',
        '**Après** : des dossiers longtemps niés. En 2022, le président allemand demande pardon. Un accord de 28 millions d’euros est conclu avec les familles.',
      ],
      sources: ['oberloskamp-2022', 'riegler-2022', 'wolff-2002', 'bundesregierung-2022', 'bpb-2022'],
    },
    {
      id: 'cuba',
      titre: 'Cuba, octobre 1962',
      resume: 'Treize jours, un groupe, un canal discret.',
      lines: [
        '**Un groupe** : Kennedy réunit un comité restreint, et s’absente de certaines séances.',
        'Au début, la discussion porte surtout sur une frappe. Onze jours plus tard, presque personne ne la défend.',
        '**Un geste ferme et réversible** : une quarantaine navale, sans frapper d’abord.',
        '**Ne répondre qu’à l’offre acceptable** : deux lettres de Khrouchtchev arrivent. Kennedy répond à la première, et ignore la seconde, qui ajoutait les missiles de Turquie.',
        'L’idée vient de plusieurs conseillers, pas d’un seul.',
        '**Un canal discret** : le 27 octobre, Robert Kennedy reçoit l’ambassadeur soviétique.',
        'Il demande un engagement pour le lendemain. « Ce n’est pas un ultimatum », écrit-il, « un constat ».',
        '**Une issue** : retrait des missiles, contre la promesse de ne pas envahir Cuba.',
        'Sur les missiles américains en Turquie, il dit à l’ambassadeur : « aucun marché ». Une assurance discrète est pourtant donnée, hors de l’accord public.',
        '**Après** : une ligne directe entre Washington et Moscou.',
      ],
      sources: ['welch-blight-1987', 'white-2007', 'state-historian-cuba', 'frus-1962-d96', 'hershberg-1995'],
    },
    {
      id: 'reserves',
      titre: 'Les réserves',
      resume: 'De la chance, un secret, des archives fermées.',
      lines: [
        'À Cuba, la chance a joué : un sous-marin soviétique a été près de tirer une torpille nucléaire.',
        'Un avion américain a été abattu sans ordre de Moscou. Les chefs d’état-major voulaient bombarder.',
        'La concession sur la Turquie a été niée pendant des années.',
        'Pour Munich, une commission d’historiens a été annoncée en 2022, pour revoir toutes les sources.',
        'Un cas historique illustre. Il ne prouve pas qu’une méthode marche.',
        'Les gestes de ces leçons s’appuient sur la recherche présentée dans les autres fiches.',
      ],
      sources: ['sherwin-2012', 'hershberg-1995', 'bundesregierung-2022'],
    },
    {
      id: 'cycle',
      titre: 'Les leçons, dans le cycle',
      resume: 'Où retrouver chaque leçon.',
      lines: [
        'Séparer qui parle et qui décide : voir la fiche « Tenir sous pression ».',
        'Chercher le but derrière la demande : voir la fiche « L’autre et ceux qui comptent ».',
        'Faire délibérer un groupe : voir la fiche « Décider et déléguer ».',
        'Laisser une issue honorable : voir la fiche « Entre cultures ».',
        'Après un échec, réparer : voir la fiche « Débriefer et réparer ».',
      ],
      sources: [],
    },
  ],
  exemples: [],
  faireEviter: {
    lignes: [
      {
        situation: 'Qui parle, qui décide',
        faire: ['Un groupe délibère, un messager porte la parole.'],
        eviter: ['Les mêmes personnes parlent, décident, s’exposent.'],
      },
      {
        situation: 'Ce que veut l’autre',
        faire: ['Une issue que l’autre peut annoncer chez lui.'],
        eviter: ['Ne regarder que la demande affichée.'],
      },
      {
        situation: 'Le plan B et la promesse',
        faire: ['Un geste ferme et réversible.'],
        eviter: ['Une promesse impossible à tenir.'],
      },
      {
        situation: 'Après',
        faire: ['Ouvrir les dossiers, réparer vite.'],
        eviter: ['Nier, attendre des décennies.'],
      },
    ],
  },
  diapos,
};
