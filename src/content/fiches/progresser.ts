import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 24, progresser : s'entraîner, la carte de cinq lignes, « Mon profil », le carnet de débriefing.
 *
 * Saunders et coll. (1996), Loewenstein et coll. (1999), Tannenbaum et Cerasoli (2013), Nadler et coll. (2003),
 * lus pendant la recherche ; Macnamara et coll. (2014) et Kahneman et Klein (2009), résumés PubMed lus le 18 décembre 2026.
 * « Mon profil » et le carnet restent sur l'appareil du lecteur : aucun envoi, aucun nom, aucun score, export possible.
 * Relecture scientifique du 25 décembre 2026 : Macnamara mesure la pratique faite pour progresser, pas la répétition seule.
 * Correctif de 2018 non lu : les pourcentages par domaine ne sont plus donnés.
 */

const gestes: Geste[] = [
  {
    id: 'jeu-de-role',
    texte:
      'S’entraîner en jeu de rôle, du plus facile au plus difficile, avec les gestes appris avant. Un entraînement au stress en plusieurs étapes réduit l’anxiété et améliore la performance sous pression. Un jeu de rôle avec un collègue en est une version proche, non testée seule.',
    court: 'Un jeu de rôle, du facile au difficile.',
    preuve: 'C',
    sources: ['saunders-1996'],
  },
  {
    id: 'comparer',
    texte:
      'Comparer deux cas pour en tirer une règle. Comparer, ou observer les autres, apprend plus que l’expérience seule.',
    court: 'Comparer deux cas, en tirer une règle.',
    preuve: 'B',
    sources: ['loewenstein-1999', 'nadler-2003'],
  },
  {
    id: 'carnet',
    texte:
      'Après une négociation importante, trois lignes dans le carnet : ce qui a marché, ce que je change, la règle que je garde.',
    court: 'Trois lignes dans le carnet, après.',
    preuve: 'C',
    sources: ['tannenbaum-2013'],
  },
  {
    id: 'carte',
    texte: 'Garder sur soi la carte de cinq lignes, et la relire avant une négociation importante.',
    court: 'La carte de cinq lignes, relue avant.',
    preuve: 'D',
    sources: [],
  },
  {
    id: 'pratique',
    texte:
      'L’entraînement n’explique pas tout. Même fait exprès pour progresser, il explique très peu des écarts entre professionnels. Il reste utile avec un retour sur chaque essai.',
    court: 'S’entraîner, avec un retour sur chaque essai.',
    preuve: 'A',
    sources: ['macnamara-2014', 'kahneman-klein-2009'],
    vitesse: 'complet',
  },
];

const parId = Object.fromEntries(gestes.map((g) => [g.id, g]));

/** Puce de diapositive tirée du geste : rien n'est écrit deux fois. */
const puce = (id: string) => `${parId[id].court} Preuve ${parId[id].preuve}.`;

const diapos: Diapo[] = [
  {
    id: 'titre',
    gabarit: 'titre',
    titre: 'S’entraîner et progresser',
    puces: ['Jeu de rôle, carte, carnet.'],
    notes:
      'Lire un guide ne suffit pas. Les gestes s’apprennent en s’entraînant, en comparant, et en revenant sur ce qui s’est passé.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'S’entraîner, puis revenir dessus',
    puces: ['Un jeu de rôle gradué.', 'Un retour après chaque essai.'],
    etapes: 2,
    notes:
      'Une méta-analyse de 37 études montre que s’entraîner au stress réduit l’anxiété et améliore la performance sous pression. Une autre méta-analyse montre que l’entraînement n’explique pas tout : dans les métiers, il explique très peu des écarts entre personnes. Un retour sur chaque essai aide à apprendre.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Quatre façons de progresser',
    puces: [puce('jeu-de-role'), puce('comparer'), puce('carnet'), puce('carte')],
    etapes: 4,
    notes:
      'Premier geste : un jeu de rôle, du plus facile au plus difficile. Deuxième : comparer deux cas pour en tirer une règle. Troisième : trois lignes dans le carnet, après une négociation importante. Quatrième : la carte de cinq lignes, relue avant. Ce dernier geste est un aide-mémoire, sans mesure de son effet.',
  },
  {
    id: 'carte',
    gabarit: 'schema',
    titre: 'La carte de cinq lignes',
    media: { type: 'illustration', ref: 'carte-cinq-lignes' },
    notes:
      'Avant : mon état, mon but, mon seuil, mon plan sans accord. Pendant : écouter, faire redire, agrandir avant de partager. Conclure : qui fait quoi, pour quand, redit par l’autre. Après : ce qui a marché, ce que je change, réparer. Toujours : l’accepterais-je si c’était contre moi ? Sinon, je renonce.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('pratique'), '« Mon profil » : dix questions, deux ou trois fiches.'],
    etapes: 2,
    notes:
      'Répéter ne suffit pas toujours : un retour après chaque essai aide à apprendre. Et pour choisir par où commencer, « Mon profil » pose dix questions sur le stress, l’écoute et les émotions. Il propose deux ou trois fiches, sans score. Les réponses restent sur l’appareil.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Le refus de permission',
    puces: [
      'Inès doit refuser une permission de sortie.',
      'Sans préparation, elle cède à la première colère.',
      'Trois jeux de rôle avec Malo, du facile au difficile.',
      'Le refus tient, et le patient est écouté.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Inès doit annoncer à un patient que sa permission de sortie est refusée par le médecin. Première version : sans préparation, elle cède à la première colère, et promet ce qui ne dépend pas d’elle. Seconde version : elle s’entraîne avec Malo, trois fois, de plus en plus difficile. Le jour venu, elle explique la décision, écoute le patient, et propose de revoir le médecin avec lui.',
  },
  {
    id: 'video-jeu-de-role',
    gabarit: 'video',
    titre: 'S’entraîner en jeu de rôle, pas à pas',
    media: { type: 'video', ref: 'jeu-de-role' },
    notes:
      'La vidéo dure une minute, sans son. D’abord, Inès annonce un refus sans préparation, et cède à la colère. Puis quatre étapes. Commencer facile. Puis la colère, puis la menace de partir. Un retour après chaque essai. Le jour venu, la vraie scène. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Un jeu de rôle, du facile au difficile.',
      'Comparer deux cas.',
      'Trois lignes après.',
      'Compter sur l’expérience seule.',
      'Commencer par le cas le plus dur.',
      'Noter des noms dans le carnet.',
    ],
    notes:
      'À faire : un jeu de rôle gradué. Comparer deux cas pour en tirer une règle. Trois lignes après une négociation importante. À éviter : compter sur l’expérience seule. Commencer l’entraînement par le cas le plus difficile. Noter des noms de personnes dans le carnet.',
  },
];

export const ficheProgresser: Fiche = {
  id: 's-entrainer-et-progresser',
  titre: 'S’entraîner et progresser',
  court: 'Progresser',
  volet: 'pratique',
  phase: 'progresser',
  essentiel: {
    idee: ['Les gestes s’apprennent en s’entraînant, du facile au difficile.', 'Puis en revenant sur chaque essai.'],
    gestes,
  },
  outils: ['profil', 'carnet'],
  illustration: {
    id: 'carte-cinq-lignes',
    titre: 'La carte de cinq lignes',
    contexte: 'À garder sur soi, et à relire avant une négociation importante.',
    liste: {
      lignes: [
        { intitule: 'Avant', texte: ['Mon état.', 'Mon but, mon seuil, mon plan sans accord.'] },
        { intitule: 'Pendant', texte: ['Écouter, faire redire.', 'Agrandir avant de partager.'] },
        { intitule: 'Conclure', texte: ['Qui fait quoi, pour quand.', 'Redit par l’autre.'] },
        { intitule: 'Après', texte: ['Ce qui a marché, ce que je change.', 'Réparer.'] },
        { intitule: 'Toujours', texte: ['L’accepterais-je contre moi ?', 'Sinon, je renonce.'] },
      ],
    },
    legende: 'Un aide-mémoire du guide. Son effet n’a pas été mesuré.',
    conclusion: 'Cinq lignes, une par étape du cycle, et le filtre éthique.',
  },
  video: {
    id: 'jeu-de-role',
    src: 'videos/jeu-de-role.mp4',
    poster: 'videos/jeu-de-role.jpg',
    portrait: { src: 'videos/jeu-de-role-portrait.mp4', poster: 'videos/jeu-de-role-portrait.jpg' },
    title: 'S’entraîner en jeu de rôle : le refus de permission',
    // Repères recalés sur tools/art/videos/jeu_de_role.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 3.5,
        label: 'Avant',
        title: 'Avant : sans préparation',
        lines: [
          'Inès doit annoncer à un patient que sa permission de sortie est refusée. Elle n’a rien préparé.',
          'Le patient : « Une semaine que j’attends cette sortie ! » Inès cède : « Bon, je vais voir ce que je peux faire. »',
          'Le patient croit la sortie accordée. Le soir, la déception est pire.',
        ],
      },
      {
        t: 13.5,
        label: 'Facile',
        title: 'Étape 1 : commencer facile, un patient déçu',
        lines: [
          'La veille, Inès s’entraîne avec Malo. Malo : « Je joue le patient. D’abord, déçu. »',
          'Inès : « Le médecin refuse la sortie. Je vous explique pourquoi. »',
        ],
      },
      {
        t: 22,
        label: 'Difficile',
        title: 'Étape 2 : puis la colère, puis la menace de partir',
        lines: ['Malo, dans le rôle : « C’est injuste ! Je pars quand même ! »', 'Inès : « Vous êtes en colère. Je vous écoute. » Elle ne cède pas.'],
      },
      {
        t: 30.5,
        label: 'Retour',
        title: 'Étape 3 : un retour après chaque essai',
        lines: [
          'Malo sort du rôle : « Ton explication est claire. Propose une suite. »',
          'Inès retient la suite à proposer : revoir le médecin avec le patient, le lendemain.',
        ],
      },
      {
        t: 39,
        label: 'Le jour venu',
        title: 'Étape 4 : le jour venu, la vraie scène',
        lines: [
          'Le patient : « C’est injuste ! »',
          'Inès : « Je vous entends. Je vous propose de revoir le médecin avec moi, demain. »',
        ],
      },
      {
        t: 47.5,
        label: 'Après',
        title: 'Après : le refus tient',
        lines: ['Le patient : « D’accord. Demain, avec le médecin. »', 'Le refus tient. Le patient se sent entendu, et garde une voie.'],
      },
    ],
  },
  lecture: [
    {
      id: 'jeu-de-role',
      titre: 'Le jeu de rôle gradué',
      resume: 'Moins d’anxiété, plus de performance sous pression.',
      lines: [
        'Une [[meta-analyse]] réunit 37 études sur l’entraînement au stress.',
        'Apprendre des gestes, puis les essayer dans des situations de plus en plus difficiles.',
        'Cet entraînement réduit l’anxiété, et améliore la performance sous pression.',
        'En pratique : un collègue joue l’autre. D’abord calme, puis en colère, puis pressé.',
        'Après chaque essai, une minute de retour : ce qui a marché, ce qui change.',
      ],
      sources: ['saunders-1996'],
    },
    {
      id: 'comparer',
      titre: 'Comparer, observer',
      resume: 'Deux cas apprennent plus qu’un.',
      lines: [
        'Dans deux expériences, comparer deux cas a aidé à trouver une bonne stratégie.',
        'Dans l’une, des étudiants en gestion l’ont reprise près de trois fois plus souvent.',
        'En négociation, l’analogie et l’observation apprennent plus que l’expérience seule.',
        'En pratique : prendre deux négociations, une réussie et une ratée. Chercher ce qui les sépare.',
      ],
      sources: ['loewenstein-1999', 'nadler-2003'],
    },
    {
      id: 'pratique',
      titre: 'L’expérience ne suffit pas',
      resume: 'S’entraîner n’explique pas tout.',
      vitesse: 'complet',
      lines: [
        'Une méta-analyse mesure le poids de l’entraînement fait exprès pour progresser.',
        'Il explique une part des écarts dans les jeux, la musique et le sport.',
        'Il en explique très peu dans les métiers.',
        'Cela ne veut pas dire que s’entraîner est inutile.',
        'Se sentir sûr de soi ne prouve pas que l’intuition est juste.',
        'L’intuition fiable demande un retour sur ce qui s’est passé, essai après essai.',
      ],
      sources: ['macnamara-2014', 'kahneman-klein-2009'],
    },
  ],
  exemples: [
    {
      id: 'permission',
      contexte: 'equipe-soignante',
      titre: 'Le refus de permission',
      situation: [
        'Inès, infirmière, doit annoncer à un patient que sa permission de sortie est refusée.',
        'La décision vient du médecin. Le patient attendait cette sortie depuis une semaine.',
      ],
      maladroit: {
        lines: ['Inès n’a pas préparé. Le patient se met en colère.', 'Inès : « Bon, je vais voir ce que je peux faire. »'],
        suite: ['Le patient croit que la permission est accordée.', 'Le soir, la déception est plus forte encore.'],
      },
      reussi: {
        lines: [
          'La veille, Inès s’entraîne avec Malo, trois fois : un patient déçu, puis en colère, puis qui menace de partir.',
          'Le jour venu, elle explique la décision et sa raison.',
          'Elle écoute la colère du patient. Elle propose de revoir le médecin avec lui, le lendemain.',
        ],
        suite: ['Le refus tient. Le patient se sent entendu.', 'Le lendemain, il parle avec le médecin d’une prochaine date.'],
      },
      debrief: [
        'Sans préparation, la colère a fait céder Inès.',
        'Trois essais, du facile au difficile, ont préparé la vraie scène.',
        'Le patient a gardé une voie : revoir le médecin.',
      ],
    },
    {
      id: 'deux-cas',
      contexte: 'startup',
      titre: 'Deux contrats perdus',
      situation: ['Sam a perdu deux contrats ce trimestre.', 'Sam pense : « Pas de chance. »'],
      maladroit: {
        lines: ['Sam passe à la suite sans y revenir.'],
        suite: ['Un troisième contrat est perdu de la même façon.'],
      },
      reussi: {
        lines: [
          'Sam compare les deux contrats perdus avec un contrat gagné.',
          'Dans les deux échecs, le prix a été donné avant de connaître le besoin du client.',
          'Sam note la règle dans le carnet : « D’abord le besoin, ensuite le prix. »',
        ],
        suite: ['Le contrat suivant commence par trois questions sur le besoin.'],
      },
      debrief: [
        'Un cas seul ressemblait à de la malchance.',
        'Deux cas comparés ont montré une règle.',
        'La règle notée a changé le geste suivant.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Pour s’entraîner',
        faire: ['Un jeu de rôle, du facile au difficile.', 'Une minute de retour après chaque essai.'],
        eviter: ['Commencer par le cas le plus dur.', 'Répéter sans retour.'],
      },
      {
        situation: 'Pour apprendre de l’expérience',
        faire: ['Comparer deux cas, en tirer une règle.', 'Trois lignes dans le carnet.'],
        eviter: ['« Pas de chance », et passer à la suite.', 'Noter des noms de personnes.'],
      },
    ],
  },
  diapos,
};
