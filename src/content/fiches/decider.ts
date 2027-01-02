import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 17, diriger : décider et déléguer.
 *
 * Résumés PubMed lus le 18 décembre 2026 : Lu, Yuan et McLeod (2012) ; Mesmer-Magnus et DeChurch (2009) ;
 * Schulz-Hardt et coll. (2006) ; De Dreu et Weingart (2003). Lus pendant la recherche (recherche/03) :
 * Mullen et coll. (1994), Lee, Willis et Tian (2018).
 * Avis écrits avant la discussion et responsable qui parle en dernier : extensions de ces résultats, notées C.
 * Le pré-mortem n'est pas retenu ici : aucune étude ouverte ne le teste.
 */

const gestes: Geste[] = [
  {
    id: 'ecrire-avant',
    texte:
      'Avant d’en discuter, chacun écrit son avis et ses raisons. Les avis différents restent visibles. Sinon, un groupe parle surtout de ce que tous savent déjà.',
    court: 'Chacun écrit son avis avant de parler.',
    preuve: 'C',
    sources: ['lu-2012', 'schulz-hardt-2006'],
  },
  {
    id: 'seul-a-savoir',
    texte:
      'Inviter chacun à partager ses informations. « Que sais-tu que les autres ignorent sur ce patient ? » Une discussion organisée favorise ce partage. Le partage va avec de meilleures décisions.',
    court: '« Qu’est-ce que toi seul sais ? »',
    preuve: 'A',
    sources: ['lu-2012', 'mesmer-magnus-2009'],
  },
  {
    id: 'dernier',
    texte:
      'Le responsable donne son avis en dernier. Selon une méta-analyse, imposer son avis nuit aux décisions des groupes soudés. Parler en dernier prolonge ce résultat.',
    court: 'Le responsable parle en dernier.',
    preuve: 'C',
    sources: ['mullen-1994'],
  },
  {
    id: 'deleguer',
    texte:
      'Déléguer le résultat, et laisser la méthode : « Le but, c’est ceci. Tu choisis comment. Préviens-moi si la date bouge. » Davantage d’autonomie va de pair avec plus de performance et de créativité.',
    court: 'Confier le but, laisser la méthode.',
    preuve: 'A',
    sources: ['lee-willis-tian-2018'],
  },
  {
    id: 'desaccord',
    texte:
      'Garder un vrai désaccord sur la table. Dans une expérience, certains groupes partaient d’avis différents. Ils ont plus souvent trouvé la bonne solution. Même quand aucun avis de départ n’était juste.',
    court: 'Garder un vrai désaccord.',
    preuve: 'C',
    sources: ['schulz-hardt-2006'],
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
    titre: 'Décider et déléguer',
    puces: ['Diriger.'],
    notes:
      'Un groupe sait souvent plus que chacun de ses membres. Encore faut-il que chacun dise ce qu’il est seul à savoir. Et une fois la décision prise, déléguer le résultat.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Faire sortir ce que chacun sait',
    puces: ['Un groupe parle surtout de ce que tous savent.', 'Faire dire ce que chacun est seul à savoir.'],
    etapes: 2,
    notes:
      'Une méta-analyse réunit 65 études. Les groupes discutent surtout des faits connus de tous. Ils négligent souvent les informations détenues par une seule personne. Quand chacun détient une partie des faits, le groupe peine davantage. Il trouve 8 fois moins souvent la bonne solution.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Avant, pendant, après la décision',
    puces: [puce('ecrire-avant'), puce('seul-a-savoir'), puce('dernier'), puce('deleguer')],
    etapes: 4,
    notes:
      'Premier geste : chacun écrit son avis avant de parler. Deuxième : demander à chacun ce qu’il est seul à savoir. Troisième : le responsable parle en dernier. Écrire avant la réunion et parler en dernier découlent de ces études. Les chercheurs n’ont pas testé ces gestes séparément. Quatrième : déléguer le but, et laisser la méthode. Une méta-analyse de 105 échantillons soutient ce dernier geste.',
  },
  {
    id: 'seul-a-savoir',
    gabarit: 'schema',
    titre: 'Ce que chacun est seul à savoir',
    media: { type: 'illustration', ref: 'seul-a-savoir' },
    notes:
      'Cas fictif. Au staff, faut-il laisser sortir le patient du lit 7 samedi ? Tous savent qu’il va mieux. Malo, de nuit, sait qu’il dort mal. Inès sait qu’il sera seul. Rose sait qu’une prise de sang est prévue lundi. En discussion libre, ces trois faits restent tus. Avec des avis écrits et la question « qu’est-ce que toi seul sais ? », ils sortent. L’équipe propose au patient de rester jusqu’à mardi. Le patient décide.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('desaccord'), 'Conflit entre personnes : il nuit. Sur la tâche : ça dépend.'],
    etapes: 2,
    notes:
      'Préserver les désaccords réels. Les groupes aux avis initialement différents trouvent plus souvent la bonne solution. Mais ne cherchez pas le conflit pour lui-même. Une méta-analyse de 2003 associait désaccords sur la tâche et moindre performance. Une plus récente, en 2012, ne retrouve pas ce lien fort. Les résultats s’améliorent quand le désaccord porte uniquement sur la tâche.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'La page de paiement',
    puces: [
      'Sam dicte chaque étape à Léo.',
      'Léo attend les consignes : une semaine de retard.',
      '« Le but : payer en deux minutes. Tu choisis comment. »',
      'Léo propose plus simple. Livré la veille.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Sam confie à Léo la refonte de la page de paiement. Première version : Sam dicte chaque étape et vérifie tous les jours. Léo attend les consignes, et le projet prend une semaine de retard. Cette fois, Sam précise le but et la date. L’équipe choisit la méthode et prévient Sam si la date change. Léo propose une solution plus simple, livrée la veille.',
  },
  {
    id: 'video-staff',
    gabarit: 'video',
    titre: 'Décider à plusieurs, pas à pas',
    media: { type: 'video', ref: 'sortie-samedi' },
    notes:
      'La vidéo dure un peu plus de deux minutes, sans son. D’abord, le médecin donne son avis en premier, et personne ne contredit. Puis quatre étapes. Chacun écrit son avis avant de parler. Chacun dit ce qu’il est seul à savoir. Le responsable parle en dernier. Et le patient, en soins libres, garde le dernier mot. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Avis écrits avant de parler.',
      '« Qu’est-ce que toi seul sais ? »',
      'Confier le but, laisser la méthode.',
      'Donner son avis de chef en premier.',
      'Fuir tout désaccord.',
      'Dicter chaque étape.',
    ],
    notes:
      'À faire : demander les avis par écrit, avant la discussion. Demander à chacun ce qu’il est seul à savoir. Confier le but, et laisser la méthode. À éviter : donner son avis de chef en premier. Fuir tout désaccord. Dicter chaque étape à la personne qui fait le travail.',
  },
];

export const ficheDecider: Fiche = {
  id: 'decider-et-deleguer',
  titre: 'Décider et déléguer',
  court: 'Décider',
  volet: 'leadership',
  phase: 'leadership',
  essentiel: {
    idee: ['Un groupe parle surtout de ce que tous savent.', 'Inviter chacun à partager ses informations, puis confier l’objectif à l’équipe.'],
    gestes,
  },
  illustration: {
    id: 'seul-a-savoir',
    src: 'art/seul-a-savoir.svg',
    alt: 'Cas fictif : au staff, le patient du lit 7 peut-il sortir samedi ? Tous savent qu’il va mieux et qu’il veut sortir. Malo seul sait qu’il dort mal depuis deux nuits. Inès seule sait qu’il sera seul tout le week-end. Rose seule sait qu’une prise de sang est prévue lundi. En discussion libre, tous reprennent la sortie prévue samedi. Chacun la connaît déjà. Avec des avis écrits, puis la question « Qu’est-ce que toi seul sais ? », chacun apporte un fait. L’équipe propose alors une sortie mardi après la prise de sang. Elle demande son avis au patient. Une méta-analyse compare 65 études. Certains groupes disposent de toutes les informations. Ailleurs, chacun en possède seulement une partie. Ceux-ci trouvent 8 fois moins souvent la bonne solution.',
    legende: 'Cas fictif. Lu et coll., 2012.',
    conclusion: 'Une information détenue par une seule personne peut changer la décision. Encore faut-il la partager.',
  },
  video: {
    id: 'sortie-samedi',
    src: 'videos/sortie-samedi.mp4',
    poster: 'videos/sortie-samedi.jpg',
    portrait: { src: 'videos/sortie-samedi-portrait.mp4', poster: 'videos/sortie-samedi-portrait.jpg' },
    title: 'La sortie du samedi : décider à plusieurs',
    // Repères recalés sur tools/art/videos/sortie_samedi.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : l’avis du médecin d’abord',
        lines: [
          'En réunion, l’équipe examine la sortie du patient du lit 7. Peut-il sortir samedi ?',
          'Le médecin : « Il va mieux. Je pense qu’il peut sortir. Tout le monde est d’accord ? » Personne ne contredit.',
          'Dimanche, seul et sans sommeil, le patient revient aux urgences.',
        ],
      },
      {
        t: 27.5,
        label: 'Écrire',
        title: 'Étape 1 : chacun écrit son avis avant de parler',
        lines: ['Le médecin : « Chacun écrit son avis, et une raison. » Les avis différents restent visibles.'],
      },
      {
        t: 39.5,
        label: 'Seul à savoir',
        title: 'Étape 2 : demander ce que chacun est seul à savoir',
        lines: [
          'Le médecin : « Qu’est-ce que toi seul sais, sur ce patient ? »',
          'Malo : il dort mal. Inès : il sera seul ce week-end. Rose : une prise de sang est prévue lundi.',
        ],
      },
      {
        t: 66.4,
        label: 'En dernier',
        title: 'Étape 3 : le responsable parle en dernier',
        lines: ['Le médecin donne son avis en dernier. Il propose de discuter des 3 points avec le patient.'],
      },
      {
        t: 84,
        label: 'Le patient',
        title: 'Étape 4 : le patient garde le dernier mot',
        lines: [
          'Le médecin rejoint le patient. « Vous dormez mal. Vous serez seul ce week-end. Qu’en pensez-vous ? »',
          'Le patient en soins libres répond. « Je préfère rester jusqu’à mardi, après la prise de sang. »',
        ],
      },
      {
        t: 107.3,
        label: 'Après',
        title: 'Après : une sortie préparée',
        lines: [
          'Le patient reste jusqu’à mardi. Sa sœur rentre lundi soir : il ne sera plus seul.',
          'Deux méta-analyses soutiennent le partage des faits connus d’un seul membre. Niveau A. Écrire avant, parler en dernier : extension de ces résultats, niveau C.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'À la prochaine décision prise en groupe.',
    etapes: [
      'Demander à chacun d’écrire son avis avant de parler.',
      'Demander : « Qu’est-ce que toi seul sais ? »',
      'La personne qui dirige parle en dernier.',
    ],
    bilan: 'Une information nouvelle est-elle apparue ?',
  },
  lecture: [
    {
      id: 'profil-cache',
      titre: 'Ce que le groupe ne dit pas',
      resume: 'Huit fois moins de bonnes solutions quand l’information est répartie.',
      lines: [
        'Une [[meta-analyse]] réunit 65 études et plus de 3 000 groupes.',
        'Chaque membre reçoit une partie de l’information. La bonne solution demande de tout mettre en commun.',
        'Les groupes discutent surtout des faits connus de tous. Ils négligent souvent les informations détenues par une seule personne.',
        'D’autres groupes disposent de toutes les informations. Ils trouvent la bonne solution 8 fois plus souvent.',
        'Une autre méta-analyse réunit 72 études.',
        'Partager l’information va avec une meilleure performance de l’équipe.',
        'Une discussion organisée et la coopération favorisent ce partage.',
        'Dans la première synthèse, les chercheurs avaient conçu les exercices.',
      ],
      sources: ['lu-2012', 'mesmer-magnus-2009'],
    },
    {
      id: 'desaccord',
      titre: 'Un vrai désaccord aide',
      resume: 'Des avis de départ différents trouvent mieux.',
      vitesse: 'complet',
      lines: [
        'Dans une expérience, 135 groupes de 3 personnes choisissent un candidat.',
        'Dans certains groupes, tous préféraient le même mauvais candidat au départ. Presque aucun n’a trouvé le bon.',
        'Avec des avis initialement différents, les groupes réussissaient nettement plus souvent.',
        'Même quand aucun avis de départ n’était juste.',
        'La discussion était plus riche, et moins orientée.',
        'Les chercheurs n’ont pas testé l’avis écrit avant la discussion. C’est une piste pour garder les différences visibles.',
      ],
      sources: ['schulz-hardt-2006'],
    },
    {
      id: 'conflit',
      titre: 'Désaccord, conflit et cohésion',
      resume: 'Conflit sur la tâche : ça dépend. Cohésion : un risque dans certains cas.',
      vitesse: 'complet',
      lines: [
        'Une idée répandue dit qu’un conflit sur la tâche rend l’équipe meilleure.',
        'Les études ne le confirment pas en général.',
        'Le conflit entre personnes va avec une moins bonne performance.',
        'Pour le conflit sur la tâche, les résultats varient.',
        'Une méta-analyse de 2003 le liait à une moins bonne performance.',
        'En 2012, une méta-analyse de 116 études trouve un lien moins net.',
        'Le résultat est meilleur quand il reste séparé du conflit entre personnes.',
        'Une autre méta-analyse porte sur la cohésion des groupes.',
        'En moyenne, la cohésion ne change pas la qualité des décisions.',
        'Elle nuit avec un chef qui impose son avis.',
        'Attention : des avis de départ différents aident à trouver la bonne solution. Un conflit sur la tâche, en équipe, n’aide pas à coup sûr. Ce n’est pas la même chose.',
      ],
      sources: ['de-dreu-weingart-2003', 'de-wit-2012', 'mullen-1994'],
    },
    {
      id: 'deleguer',
      titre: 'Déléguer le but',
      resume: 'L’autonomie va avec plus de performance.',
      lines: [
        'Une [[meta-analyse]] réunit 105 échantillons.',
        'Un responsable qui donne de l’autonomie va avec plus de performance.',
        'L’autonomie va aussi avec davantage d’entraide et de créativité. Ce lien concerne chaque personne et l’équipe.',
        'L’effet s’ajoute à celui des autres styles de direction.',
        'La confiance, et le sentiment de maîtriser son travail, font le lien.',
        'Ce sont des corrélations.',
        'En pratique : dire le but et la date. Laisser la méthode. Dire quand être prévenu.',
      ],
      sources: ['lee-willis-tian-2018'],
    },
  ],
  exemples: [
    {
      id: 'sortie',
      contexte: 'equipe-soignante',
      titre: 'La sortie du samedi',
      situation: [
        'En réunion, l’équipe examine la sortie du patient du lit 7. Peut-il sortir samedi ?',
        'Tous savent qu’il va mieux, et qu’il veut sortir.',
        'Le patient est en soins libres. Inès, Malo et Rose savent chacun une chose que les autres ignorent.',
      ],
      maladroit: {
        lines: ['Le médecin : « Il va mieux, je pense qu’il peut sortir. Tout le monde est d’accord ? »', 'Personne ne contredit.'],
        suite: ['Le patient sort samedi.', 'Seul, sans sommeil, il revient aux urgences dimanche.'],
      },
      reussi: {
        lines: [
          'Le médecin : « Chacun écrit son avis, et une raison. »',
          '« Ensuite : qu’est-ce que toi seul sais, sur ce patient ? »',
          'Malo : il dort mal. Inès : il sera seul ce week-end. Rose : une prise de sang est prévue lundi.',
          'Le médecin donne son avis en dernier.',
          'Il explique ces 3 points au patient et sollicite son avis.',
        ],
        suite: ['Le patient choisit de rester jusqu’à mardi, après la prise de sang.', 'Sa sœur rentre lundi soir : il ne sera plus seul.'],
      },
      debrief: [
        'L’avis du médecin, donné en premier, a fermé la discussion.',
        'Les trois faits utiles n’étaient connus que d’une personne chacun.',
        'Écrire avant, puis poser la question, les a fait sortir. Le patient a gardé le dernier mot.',
      ],
    },
    {
      id: 'paiement',
      contexte: 'startup',
      titre: 'La page de paiement',
      situation: [
        'Sam confie à Léo, développeur, la refonte de la page de paiement.',
        'Elle doit être prête le 15.',
      ],
      maladroit: {
        lines: ['Sam dicte chaque étape.', 'Sam vérifie le travail tous les jours.'],
        suite: ['Léo attend les consignes avant chaque étape.', 'La page est prête avec une semaine de retard.'],
      },
      reussi: {
        lines: [
          'Sam : « Le but : qu’un client paie en moins de deux minutes. »',
          '« Tu choisis la méthode. Préviens-moi si la date du 15 bouge. »',
          'Léo propose une solution plus simple que celle de Sam.',
        ],
        suite: ['La page est prête le 14.', 'Léo présente lui-même son travail à l’équipe.'],
      },
      debrief: [
        'Dicter chaque étape a fait attendre Léo.',
        'Léo connaissait l’objectif, la date et la règle pour prévenir. Il a pu décider.',
        'La méthode de Léo était meilleure que celle prévue par Sam.',
      ],
    },
    {
      id: 'vacances',
      contexte: 'famille',
      titre: 'Les vacances d’été',
      situation: [
        'Alix et son conjoint Jo choisissent les dates des vacances. Lou, 16 ans, participe au choix.',
        'Deux semaines sont possibles : juillet ou août.',
      ],
      maladroit: {
        lines: ['Jo, d’emblée : « Moi, je pensais à août. »', 'Tout le monde suit.'],
        suite: ['Lou rate le stage de théâtre prévu en août avec ses amis.', 'Lou fait la tête pendant les vacances.'],
      },
      reussi: {
        lines: [
          'Jo : « Chacun écrit sa préférence, et ce qui compte pour lui. »',
          'Lou écrit : « Le stage de théâtre, en août. »',
          'Jo donne son avis en dernier.',
        ],
        suite: ['Les vacances ont lieu en juillet.', 'Lou part au stage en août.'],
      },
      debrief: [
        'L’avis de Jo, donné en premier, a orienté tout le monde.',
        'Lou était la seule personne à connaître le stage.',
        'Écrire avant de parler a fait apparaître cette information.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Avant la décision',
        faire: ['Chacun écrit son avis et une raison.', 'Le responsable parle en dernier.'],
        eviter: ['Donner son avis de chef en premier.', '« Tout le monde est d’accord ? »'],
      },
      {
        situation: 'Pendant la discussion',
        faire: ['« Qu’est-ce que toi seul sais ? »', 'Garder un vrai désaccord sur les faits.'],
        eviter: ['Fuir tout désaccord.', 'Laisser le désaccord devenir une dispute entre personnes.'],
      },
      {
        situation: 'Pour déléguer',
        faire: ['Dire le but et la date.', 'Dire quand être prévenu.'],
        eviter: ['Dicter chaque étape.', 'Vérifier tous les jours sans raison.'],
      },
    ],
  },
  diapos,
};
