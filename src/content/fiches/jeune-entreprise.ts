import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 21, contextes : dans une jeune entreprise.
 *
 * Données de Wasserman (2012), lues via la page de la Harvard Business School ; Hellmann et Wasserman (2017), lu
 * pendant la recherche (recherche/03). Ce sont des observations : aucune cause démontrée.
 * Le chiffre de 28,6 % sur les associés amis vient d'une source secondaire : il n'est pas repris.
 * Une fiche de contexte renvoie aux gestes du cycle sans les réexpliquer : le but et le seuil restent dans la fiche 6.
 * Wasserman ne sert de source qu'aux données ; les conseils sont des avis de praticiens, sans auteur attribué.
 */

const gestes: Geste[] = [
  {
    id: 'ecrit',
    texte:
      'Dès le premier mois, écrire la répartition des parts et des rôles. Préciser le temps de chacun et l’argent engagé. La plupart des équipes partagent les parts très tôt.',
    court: 'Parts, rôles, temps, argent : par écrit.',
    preuve: 'D',
    sources: ['wasserman-2012'],
  },
  {
    id: 'depart',
    texte:
      'Prévoir le départ éventuel d’un associé. Qui reprend ses parts et ses tâches ? Dans quel délai ?',
    court: 'Prévoir le départ d’un associé.',
    preuve: 'D',
    sources: [],
  },
  {
    id: 'proche',
    texte:
      'Appliquer les mêmes critères à un proche qu’aux autres candidats. Prévoir une mission écrite, un entretien et une période d’essai.',
    court: 'Un proche, les mêmes critères.',
    preuve: 'D',
    sources: [],
  },
];

const parId = Object.fromEntries(gestes.map((g) => [g.id, g]));

/** Puce de diapositive tirée du geste : rien n'est écrit deux fois. */
const puce = (id: string) => `${parId[id].court} Preuve ${parId[id].preuve}.`;

const diapos: Diapo[] = [
  {
    id: 'titre',
    gabarit: 'titre',
    titre: 'Dans une jeune entreprise',
    puces: ['Associés, proches, premiers chiffres.'],
    notes:
      'Les non-dits entre associés peuvent peser sur l’avenir d’une jeune entreprise. C’est un avis de praticiens. Les données disent surtout une chose : tout se décide très tôt.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Régler tôt ce qui sépare',
    puces: ['Les parts se partagent très tôt.', 'Écrire tôt, entre amis aussi : un avis de praticiens.'],
    etapes: 2,
    notes:
      'Les données portent sur environ 4 000 jeunes entreprises. Dès le premier mois, 73 équipes sur 100 répartissent les parts. 33 sur 100 le font à parts égales. Le partage se décide donc tôt. Des praticiens conseillent d’écrire les désaccords entre associés. Aucun essai ne teste cette pratique.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Entre associés, avec les proches',
    puces: [puce('ecrit'), puce('depart'), puce('proche')],
    etapes: 3,
    notes:
      'Préciser par écrit les parts, les rôles et le temps de chacun. Ajouter les engagements financiers. Deuxième : prévoir le départ d’un associé. Troisième : un proche se recrute avec les mêmes critères qu’un autre. Ces trois gestes sont des avis de praticiens. Avant les chiffres, les conseils sur votre état et votre objectif s’appliquent.',
  },
  {
    id: 'questions',
    gabarit: 'schema',
    titre: 'Cinq questions, le premier mois',
    media: { type: 'illustration', ref: 'questions-associes' },
    notes:
      'Les parts, les rôles, le temps, l’argent, le départ. Chaque question a une réponse écrite, signée par tous. À parts égales, la première levée de fonds valorise moins l’entreprise. Mais d’autres différences entre équipes semblent l’expliquer : aucune cause n’est démontrée.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Trois amis, trois tiers',
    puces: [
      'Trois tiers, rien d’écrit.',
      'Un an après, Paul travaille deux jours par semaine.',
      'Le premier mois : parts acquises sur quatre ans, départ prévu.',
      'Paul passe à deux jours. La règle s’applique, l’amitié tient.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Nour, Hugo et Paul créent une entreprise, à parts égales. Première version : rien n’est écrit. Un an après, Paul travaille seulement 2 jours par semaine. Il garde son tiers. La dispute casse l’amitié. Cette fois, ils rédigent un accord dès le premier mois. Les parts s’acquièrent sur 4 ans. L’accord prévoit aussi un éventuel départ. Quand Paul réduit son temps, la règle s’applique sans dispute.',
  },
  {
    id: 'video-tiers',
    gabarit: 'video',
    titre: 'Cinq réponses écrites, pas à pas',
    media: { type: 'video', ref: 'trois-tiers' },
    notes:
      'La vidéo dure environ deux minutes et demie, sans son. Trois amis se partagent l’entreprise sans rien écrire. La dispute brise leur amitié. Puis quatre étapes, le premier mois. Les parts. Les rôles. Le temps et l’argent. Le départ et le temps partiel. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Écrire le partage le premier mois.',
      'Prévoir le départ.',
      'Les mêmes critères pour un proche.',
      '« Entre amis, pas besoin d’écrit. »',
      'Partager à égalité par politesse.',
      'Embaucher un cousin sans entretien.',
    ],
    notes:
      'À faire : écrire le partage le premier mois. Prévoir le départ d’un associé. Recruter un proche avec les mêmes critères. À éviter : croire qu’entre amis, l’écrit est inutile. Partager à égalité par politesse, sans parler du temps de chacun. Embaucher un proche sans entretien.',
  },
];

export const ficheJeuneEntreprise: Fiche = {
  id: 'jeune-entreprise',
  titre: 'Dans une jeune entreprise',
  court: 'Jeune entreprise',
  volet: 'pratique',
  phase: 'contextes',
  essentiel: {
    idee: ['Régler tôt, et par écrit, ce qui sépare les associés.', 'Un proche se recrute comme un autre.'],
    gestes,
  },
  illustration: {
    id: 'questions-associes',
    titre: 'Cinq questions à régler par écrit, le premier mois',
    contexte: 'Entre associés, avant le premier client ou la première [[levee-de-fonds|levée de fonds]].',
    liste: {
      numerotee: true,
      lignes: [
        { intitule: 'Les parts', texte: ['Qui a combien ?', 'Acquises sur combien de temps ?'] },
        { intitule: 'Les rôles', texte: ['Qui décide quoi ?', 'Qui tranche un désaccord ?'] },
        { intitule: 'Le temps', texte: ['Combien de jours par semaine, pour chacun ?'] },
        { intitule: 'L’argent', texte: ['Qui est payé, combien, à partir de quand ?'] },
        { intitule: 'Le départ', texte: ['Si quelqu’un part, que deviennent ses parts, ses tâches ?', 'Dans quel délai ?'] },
      ],
    },
    repere: 'Les données portent sur environ 4\u00a0000 jeunes entreprises. Dès le premier mois, 73 équipes sur 100 répartissent les parts. 33 sur 100, à parts égales. À parts égales, la première levée de fonds valorise moins l’entreprise. D’autres différences entre équipes semblent l’expliquer : pas de cause démontrée.',
    legende: 'Questions : avis de praticiens. Données : Wasserman, 2012. Hellmann et Wasserman, 2017.',
    conclusion: 'Cinq réponses écrites, le premier mois : un avis de praticiens, sans essai.',
  },
  video: {
    id: 'trois-tiers',
    src: 'videos/trois-tiers.mp4',
    poster: 'videos/trois-tiers.jpg',
    portrait: { src: 'videos/trois-tiers-portrait.mp4', poster: 'videos/trois-tiers-portrait.jpg' },
    title: 'Trois amis, trois tiers : cinq réponses écrites',
    // Repères recalés sur tools/art/videos/trois_tiers.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : « Entre amis, pas besoin d’écrit »',
        lines: [
          'Nour, Hugo et Paul créent une entreprise. Nour : « Un tiers chacun. Entre amis, pas besoin d’écrit. »',
          'Un an plus tard, Paul : « Je passe à deux jours par semaine. Je garde mon tiers. » Hugo : « Ce n’est pas juste ! »',
          'La dispute casse l’amitié.',
        ],
      },
      {
        t: 33.4,
        label: 'Les parts',
        title: 'Étape 1 : les parts, qui a combien, et quand',
        lines: [
          'Dès le premier mois, Nour écrit la répartition au tableau. Chacun acquerra son tiers sur 4 ans.',
          'Les parts s’acquièrent peu à peu, avec le temps passé dans l’entreprise.',
        ],
      },
      {
        t: 50.8,
        label: 'Les rôles',
        title: 'Étape 2 : les rôles, qui décide quoi',
        lines: [
          'Hugo : « Moi, les ventes. Nour, le produit. »',
          'Paul : « Moi, les comptes. Un désaccord se tranche par un vote. »',
        ],
      },
      {
        t: 69.5,
        label: 'Temps, argent',
        title: 'Étape 3 : le temps et l’argent de chacun',
        lines: ['Paul : « Cinq jours par semaine, chacun ? »', 'Nour : « Oui. Et aucun salaire la première année. »'],
      },
      {
        t: 90.3,
        label: 'Le départ',
        title: 'Étape 4 : le départ et le temps partiel',
        lines: [
          'Hugo : « Et si l’un des trois réduit son temps ? »',
          'Nour : « Ses parts s’acquièrent moins vite. Prêts à signer ? » Les trois signent les cinq réponses.',
        ],
      },
      {
        t: 112.9,
        label: 'Après',
        title: 'Après : la règle s’applique',
        lines: [
          'Un an plus tard, Paul : « Je passe à deux jours par semaine. »',
          'Nour : « C’est prévu : tes parts s’acquièrent moins vite. » Ils restent amis.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Avant de vous associer, ou à la prochaine réunion d’associés.',
    etapes: [
      'Écrire ensemble les parts, les rôles, le temps et l’argent.',
      'Écrire ce qui se passe si l’un des associés part.',
      'Appliquer les mêmes règles à un proche.',
    ],
    bilan: 'Un point est-il resté flou, ou évité ?',
  },
  lecture: [
    {
      id: 'donnees',
      titre: 'Ce que disent les données',
      resume: 'Les parts se partagent tôt, souvent à égalité.',
      lines: [
        'Un chercheur rassemble les données d’environ 10 000 fondateurs. Ils représentent près de 4 000 jeunes entreprises.',
        '73 équipes sur 100 partagent les parts dès le premier mois.',
        '33 sur 100 les partagent à égalité.',
        'Une autre étude regarde la première [[levee-de-fonds|levée de fonds]].',
        'Avec des parts égales, l’entreprise y est estimée moins cher.',
        'Les équipes qui partagent à égalité diffèrent aussi sur d’autres points. Rien ne prouve que le partage explique cet écart.',
        'Ces observations ne permettent pas de choisir le meilleur partage.',
      ],
      sources: ['wasserman-2012', 'hellmann-wasserman-2017'],
    },
    {
      id: 'ecrit',
      titre: 'Écrire, entre amis aussi',
      resume: 'Cinq questions, et un départ prévu.',
      lines: [
        'Les parts : qui a combien, et en combien de temps elles s’acquièrent.',
        'Des praticiens proposent d’acquérir les parts sur plusieurs années.',
        'Les rôles : qui décide quoi, qui tranche un désaccord.',
        'Combien de jours chacun travaille-t-il par semaine ? Qui recevra un salaire et à partir de quand ?',
        'Le départ : ce que deviennent les parts et les tâches.',
        'Ces conseils viennent de [[praticien|praticiens]], sans essai pour les comparer.',
        'Un écrit sur les parts engage juridiquement. Demander sa relecture à un juriste.',
      ],
      sources: [],
    },
    {
      id: 'proche',
      titre: 'Avec un proche',
      resume: 'Les mêmes critères qu’un autre candidat.',
      lines: [
        'Garder les mêmes critères pour un proche. Prévoir un entretien, une mission écrite et une période d’essai.',
        'Une personne extérieure à la famille donne son avis.',
        'Le point d’étape se fait au travail, pas à table.',
        'Ce sont des avis de praticiens, sans étude pour les comparer.',
      ],
      sources: [],
    },
    {
      id: 'cycle',
      titre: 'Les gestes du cycle, en entreprise',
      resume: 'Les mêmes gestes, avec des chiffres.',
      lines: [
        'Avant un chiffre : votre but, votre seuil, votre plan sans accord. Voir la fiche « Mon état et ce que je veux vraiment ».',
        'Un client ou un fonds annonce un premier chiffre ? La fiche sur la première offre aborde cette situation.',
        'Pour un accord : qui fait quoi, pour quand, écrit et redit. Voir la fiche « Un engagement clair ».',
        'Pour une équipe qui grandit : voir les fiches « Diriger ».',
      ],
      sources: [],
    },
  ],
  exemples: [
    {
      id: 'tiers',
      contexte: 'startup',
      titre: 'Trois amis, trois tiers',
      situation: ['Nour, Hugo et Paul, amis d’études, créent une entreprise.', 'Ils partagent les parts à égalité, sans rien écrire.'],
      maladroit: {
        lines: ['Un an après, Paul a un enfant. Il travaille seulement 2 jours par semaine.', 'Il garde son tiers.'],
        suite: ['Nour et Hugo se sentent lésés.', 'La dispute dure six mois. L’amitié ne s’en remet pas.'],
      },
      reussi: {
        lines: [
          'Le premier mois, ils écrivent leurs réponses aux cinq questions.',
          'Les parts s’acquièrent sur quatre ans. Un départ, ou un temps partiel, est prévu.',
          'Un an plus tard, Paul passe à deux jours par semaine.',
        ],
        suite: ['La règle écrite s’applique : ses parts s’acquièrent plus lentement.', 'Ils restent amis.'],
      },
      debrief: [
        'Le partage à égalité supposait un temps égal, jamais dit.',
        'L’écrit a transformé une dispute personnelle en règle connue de tous.',
        'Prévoir un changement de vie n’est pas de la méfiance.',
      ],
    },
    {
      id: 'cousin',
      contexte: 'startup',
      titre: 'Le cousin de Sam',
      situation: ['Sam cherche un commercial.', 'Son cousin Tom cherche un emploi.'],
      maladroit: {
        lines: ['Sam embauche Tom sans entretien, sans mission écrite.'],
        suite: ['Trois mois plus tard, Tom n’a signé aucun client.', 'Sam n’ose rien dire. Les repas de famille deviennent tendus.'],
      },
      reussi: {
        lines: [
          'Sam : « Je veux que tu aies ta chance, comme les autres. »',
          'L’associée de Sam reçoit Tom. Il passe le même entretien que les autres candidats.',
          'La mission est écrite : trois clients en six mois. Période d’essai de trois mois.',
        ],
        suite: ['Tom signe deux clients pendant la période d’essai.', 'Le point d’étape se fait au bureau, pas au repas de famille.'],
      },
      debrief: [
        'Sans critères, il était impossible de parler du travail sans blesser.',
        'Ici, les mêmes critères ont protégé Tom, Sam, et la famille.',
        'L’associée, extérieure à la famille, a donné un avis neutre.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Entre associés',
        faire: ['Écrire le partage le premier mois.', 'Prévoir le départ et le temps partiel.'],
        eviter: ['« Entre amis, pas besoin d’écrit. »', 'Partager à égalité sans parler du temps de chacun.'],
      },
      {
        situation: 'Avec un proche',
        faire: ['Les mêmes critères qu’un autre candidat.', 'Une mission écrite, un point d’étape au bureau.'],
        eviter: ['Embaucher sans entretien.', 'Parler du travail au repas de famille.'],
      },
      {
        situation: 'Avant un chiffre',
        faire: ['Votre but, votre seuil, votre plan sans accord.'],
        eviter: ['Improviser un prix ou un salaire.'],
      },
    ],
  },
  diapos,
};
