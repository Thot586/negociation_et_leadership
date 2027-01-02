import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 10, négocier, pendant : agrandir avant de partager, et la première offre.
 *
 * Sources ouvertes le 18 décembre 2026 :
 * - Petrowsky et coll. (2025) : résumé lu sur le site de l'université (90 études, 374 effets, 16 334 personnes ;
 *   avantage du premier g = 0,42 ; offre ambitieuse g = 1,14 ; ruptures g = -0,42 ; valeur ressentie par l'autre g = -0,40).
 * - Orr et Guthrie (2006) : texte lu, recherche/01-negociation-science.md (corrélation d'environ 0,5).
 * - Galinsky et Mussweiler (2001) : résumé lu par PubMed, déjà dans la fiche 7.
 * Ouvrir quand le terrain est inconnu, et la retenue en famille : avis, noté D.
 */

const gestes: Geste[] = [
  {
    id: 'tout-sur-la-table',
    texte:
      'Avant de discuter un chiffre, faire la liste de tous les sujets. Délais, qualité, garanties, horaires. Plus il y a de sujets, plus il y a d’échanges possibles.',
    court: 'Tous les sujets sur la table, avant les chiffres.',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
  },
  {
    id: 'ouvrir',
    texte:
      'Quand vous connaissez bien le terrain, faire la première offre. Ambitieuse, et défendable par une raison. En moyenne, la personne qui ouvre obtient plus.',
    court: 'Terrain connu : ouvrir, ambitieux et défendable.',
    preuve: 'A',
    sources: ['petrowsky-2025', 'orr-guthrie-2006'],
  },
  {
    id: 'contre-repere',
    texte:
      'Face au premier chiffre de l’autre, ne pas répondre dans son cadre. Revenir à votre but, et à ce que l’autre fera sans accord. Y penser annule l’avantage de son ouverture.',
    court: 'Son chiffre : revenir à mon but.',
    preuve: 'B',
    sources: ['galinsky-mussweiler-2001'],
  },
  {
    id: 'pas-extreme',
    texte:
      'Éviter l’offre extrême. Les offres ambitieuses rapportent plus, mais augmentent les ruptures. L’autre se sent aussi moins bien traité.',
    court: 'Pas d’offre extrême : plus de ruptures.',
    preuve: 'A',
    sources: ['petrowsky-2025'],
  },
  {
    id: 'terrain-inconnu',
    texte:
      'Si vous connaissez mal le terrain, poser des questions avant d’ouvrir. Un premier chiffre mal placé vous enferme.',
    court: 'Terrain inconnu : questions d’abord.',
    preuve: 'D',
    sources: ['orr-guthrie-2006'],
    vitesse: 'complet',
  },
  {
    id: 'sur-quoi',
    texte:
      'Demander sur quoi repose le chiffre de l’autre. « Qu’est-ce qui est compris dans ce prix ? » La réponse ouvre souvent d’autres sujets.',
    court: '« Sur quoi repose ce chiffre ? »',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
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
    titre: 'Agrandir avant de partager, et la première offre',
    puces: ['Négocier, pendant la rencontre.'],
    notes:
      'D’abord chercher tout ce qui peut entrer dans l’accord. Ensuite seulement, discuter les chiffres. Et savoir quoi faire du premier chiffre posé sur la table.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Le premier chiffre tire le résultat',
    puces: ['Agrandir avant de partager.', 'Le premier chiffre sert de repère : le préparer, ou s’en défendre.'],
    etapes: 2,
    notes:
      'Une méta-analyse de 2025 regroupe 90 études. Elle inclut plus de 16 000 personnes. En moyenne, la personne qui fait la première offre obtient plus. Ce premier chiffre sert de repère pour toute la suite.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Pendant la rencontre',
    puces: [puce('tout-sur-la-table'), puce('ouvrir'), puce('contre-repere'), puce('pas-extreme')],
    etapes: 4,
    notes:
      'Premier geste : lister tous les sujets avant de parler chiffres. Deuxièmement, proposer une offre ambitieuse et défendable si vous connaissez le marché. Troisièmement, face à son chiffre, retrouver votre objectif. Que fera l’autre sans accord ? Trois expériences montrent que cela annule l’avantage de son ouverture. Quatrième : pas d’offre extrême. Elle augmente les ruptures, et l’autre se sent moins bien traité.',
  },
  {
    id: 'schema',
    gabarit: 'schema',
    titre: 'Le devis de la plateforme',
    media: { type: 'illustration', ref: 'face-au-premier-chiffre' },
    notes:
      'Cas fictif. Une plateforme d’analyses propose un devis de 40 000 euros. Ana ne répond pas dans ce cadre. Elle reprend son objectif de 25 000 euros. Une autre plateforme lui propose 30 000 euros. Elle demande ce qui est compris dans le devis. L’accord se fait à 28 000 euros, pour un périmètre ajusté.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour un accord important',
    puces: [puce('terrain-inconnu'), puce('sur-quoi')],
    etapes: 2,
    notes:
      'Si le marché vous est peu familier, commencer par questionner. Avec davantage d’informations, le premier chiffre influence un peu moins. Et demandez sur quoi repose le chiffre de l’autre. La réponse ouvre souvent d’autres sujets à échanger.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'L’argent de poche',
    puces: [
      'Lou demande 60 € par mois.',
      'Contre-offre à 10 € : dispute.',
      'Question : « À quoi servira cet argent ? »',
      'Accord : 30 €, plus le pass de bus.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Lou, 16 ans, demande 60 euros par mois. Première version : Alix répond 10 euros, par principe. La dispute éclate. Seconde version : Alix demande à quoi servira cet argent. Le bus pour le lycée, et les sorties. Alix propose 30 euros de sorties et paie le pass de bus.',
  },
  {
    id: 'video-devis',
    gabarit: 'video',
    titre: 'Face au premier chiffre, pas à pas',
    media: { type: 'video', ref: 'devis-plateforme' },
    notes:
      'La vidéo dure un peu plus de deux minutes, sans son. Ana répond au devis par un autre chiffre. L’accord final reste proche du devis. Puis quatre étapes. Préparer ses repères : son but, et un autre devis. Noter le chiffre de l’autre, sans y répondre. Demander ce qui est compris dans le prix. Revenir à son but, et ajuster les sujets. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Lister les sujets d’abord.',
      'Ouvrir quand je connais le terrain.',
      'Revenir à mon but face à son chiffre.',
      'Discuter le prix seul, tout de suite.',
      'Une offre extrême.',
      'Couper la poire en deux avec son chiffre.',
    ],
    notes:
      'À faire : lister tous les sujets avant les chiffres. Ouvrir quand vous connaissez le terrain. Revenir à votre but face au chiffre de l’autre. À éviter : discuter le prix seul, tout de suite. Une offre extrême, qui fâche. Partir de son chiffre pour partager l’écart revient à accepter son repère.',
  },
];

export const fichePremiereOffre: Fiche = {
  id: 'agrandir-et-premiere-offre',
  titre: 'Agrandir avant de partager, et la première offre',
  court: 'Première offre',
  volet: 'negociation',
  phase: 'pendant',
  essentiel: {
    idee: ['D’abord agrandir ce qui peut se partager.', 'Le premier chiffre sert de repère : le préparer, ou s’en défendre.'],
    gestes,
  },
  illustration: {
    id: 'face-au-premier-chiffre',
    src: 'art/face-au-premier-chiffre.svg',
    alt: 'Cas fictif. L’axe des prix situe le devis de la plateforme d’analyses. Il atteint 40 000 euros. Ana revient à deux repères. Son but : 25 000 euros. Une autre plateforme : 30 000 euros. Elle demande ce que comprend le devis. Accord à 28 000 euros, pour un périmètre ajusté.',
    legende: 'Cas fictif. Galinsky et Mussweiler, 2001. Petrowsky et coll., 2025.',
    conclusion: 'Face au premier chiffre, revenir à son but et à ses options.',
  },
  histoire: {
    munich: 'Les échéances sont repoussées plusieurs fois, sans autre option préparée.',
    cuba: 'Le 16 octobre, le comité parle surtout d’une frappe. Le 27, cette idée a perdu du terrain.',
    sources: ['wolff-2002', 'oberloskamp-2022', 'welch-blight-1987'],
  },
  video: {
    id: 'devis-plateforme',
    src: 'videos/devis-plateforme.mp4',
    poster: 'videos/devis-plateforme.jpg',
    portrait: { src: 'videos/devis-plateforme-portrait.mp4', poster: 'videos/devis-plateforme-portrait.jpg' },
    title: 'Le devis de la plateforme : face au premier chiffre',
    // Repères recalés sur tools/art/videos/devis_plateforme.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : répondre dans le cadre du devis',
        lines: [
          'Une plateforme d’analyses envoie un devis à Ana : 40 000 euros. Son budget est de 25 000 euros.',
          'Ana répond : « C’est trop. Pouvez-vous faire 32 000 ? » La plateforme propose de couper la poire en deux : 36 000 euros. Ana accepte.',
          'Une partie de l’étude est abandonnée.',
        ],
      },
      {
        t: 32.2,
        label: 'Repères',
        title: 'Étape 1 : préparer ses repères',
        lines: ['Avant le rendez-vous, Ana note son but : 25 000 euros. Elle demande un autre devis, ailleurs : 30 000 euros.'],
      },
      {
        t: 46,
        label: 'Je note',
        title: 'Étape 2 : noter son chiffre, sans y répondre',
        lines: ['La plateforme annonce 40 000 euros. Ana : « Je note votre chiffre. » Elle ne répond pas par un autre chiffre.'],
      },
      {
        t: 60.5,
        label: 'Le contenu',
        title: 'Étape 3 : demander ce qui est compris',
        lines: [
          'Ana : « Qu’est-ce qui est compris dans ce prix ? »',
          'La plateforme détaille son offre. Elle comprend les analyses, 5 ans de stockage et un rapport complet.',
        ],
      },
      {
        t: 80.1,
        label: 'Ajuster',
        title: 'Étape 4 : revenir à son but, ajuster les sujets',
        lines: [
          'Ana : « Le stockage, mon laboratoire l’a déjà. Mon budget est de 25 000 euros. »',
          'La plateforme retire le stockage et allège le rapport : 28 000 euros.',
        ],
      },
      {
        t: 104.4,
        label: 'Après',
        title: 'Après : toutes les analyses faites',
        lines: [
          'Le devis passe de 40 000 à 28 000 euros. Toutes les analyses prévues sont faites.',
          'Le premier chiffre tire le résultat : une méta-analyse, niveau A. Penser à un autre repère annule cet avantage : trois expériences, niveau B. Les praticiens conseillent de demander ce que le prix comprend. Niveau D.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Avant une négociation avec un chiffre : un prix, un délai, un budget.',
    etapes: [
      'Lister tous les sujets avant de parler chiffres.',
      'Terrain connu : préparer une première offre ambitieuse et défendable.',
      'Si l’autre ouvre, demander : « Sur quoi repose ce chiffre ? »',
    ],
    bilan: 'Le premier chiffre a-t-il tiré l’accord vers lui ?',
  },
  lecture: [
    {
      id: 'agrandir',
      titre: 'Agrandir avant de partager',
      resume: 'Tous les sujets sur la table, avant le premier chiffre.',
      lines: [
        'Commencer par le prix limite la discussion à ce seul sujet.',
        'Chaque euro gagné par l’un est perdu par l’autre.',
        'Avec plusieurs sujets, les échanges deviennent possibles.',
        'Délais, qualité, garanties, horaires, reconnaissance.',
        'Listez-les ensemble, avant de chiffrer.',
        'Puis cherchez ce qui compte pour chacun.',
        'Ce conseil vient de [[praticien|praticiens]]. La recherche montre que les points communs passent souvent inaperçus.',
      ],
      sources: ['fisher-ury-patton-2011', 'thompson-hrebec-1996'],
    },
    {
      id: 'premiere-offre',
      titre: 'La première offre, un repère qui tire',
      resume: 'Un avantage net, et deux coûts.',
      lines: [
        'Le premier chiffre sert de repère pour la suite.',
        '**Ce que montrent les études**',
        'Une [[meta-analyse]] de 2025 regroupe 90 études. Elle inclut plus de 16 000 personnes.',
        'En moyenne, la personne qui ouvre obtient plus.',
        'Plus son offre est ambitieuse, plus le résultat l’est.',
        'Les offres ambitieuses ont deux coûts.',
        'Plus de ruptures, et l’autre se sent moins bien traité.',
        'Ces effets diminuent quand les sujets sont nombreux.',
        'Une méta-analyse antérieure relie aussi fortement le premier chiffre au résultat.',
        'Ce lien diminue un peu quand les personnes sont bien informées.',
        'Les études portent surtout sur des [[simulation|simulations]].',
      ],
      sources: ['petrowsky-2025', 'orr-guthrie-2006'],
    },
    {
      id: 'se-defendre',
      titre: 'Face au premier chiffre de l’autre',
      resume: 'Ne pas répondre dans son cadre.',
      lines: [
        'L’autre ouvre avec un chiffre loin de votre but.',
        'Par réflexe, chacun propose un chiffre, puis les 2 partagent l’écart.',
        'Le résultat se fait alors autour de son repère.',
        '**Ce que montrent les études**',
        'Dans trois expériences, la personne qui ouvre obtient plus.',
        'L’avantage disparaît quand l’autre pense à autre chose que ce chiffre.',
        'Au plan sans accord de celui qui a ouvert. Ou à son prix limite. Ou à son propre but.',
        '**En pratique**',
        'Prendre un temps : « Je note votre chiffre. »',
        'Demander sur quoi il repose.',
        'Revenir à votre but, avec sa raison.',
      ],
      sources: ['galinsky-mussweiler-2001'],
    },
    {
      id: 'relation',
      titre: 'En famille, avec un patient',
      resume: 'Pas d’ouverture extrême quand la relation dure.',
      lines: [
        'Dans une relation qui dure, une offre extrême laisse une trace.',
        'L’autre risque de se sentir moins bien traité.',
        'En famille ou avec un patient, préserver la relation compte. Une offre juste et expliquée y contribue.',
        'La méta-analyse ne porte pas sur ces situations. Ce conseil reste un avis.',
      ],
      sources: ['petrowsky-2025'],
    },
  ],
  exemples: [
    {
      id: 'devis',
      contexte: 'recherche',
      titre: 'Le devis de la plateforme',
      situation: [
        'Ana a besoin d’analyses pour une étude.',
        'Une plateforme envoie un devis : 40 000 euros.',
        'Le budget prévu est de 25 000 euros.',
      ],
      maladroit: {
        lines: [
          'Ana répond : « C’est trop. Pouvez-vous faire 32 000 ? »',
          'La plateforme : « Coupons la poire en deux, 36 000. »',
          'Ana accepte.',
        ],
        suite: ['Il faut retirer 11 000 euros ailleurs dans le budget.', 'Une partie de l’étude est abandonnée.'],
      },
      reussi: {
        lines: [
          'Avant, Ana demande un autre devis : 30 000 euros, ailleurs.',
          'Ana : « Je note votre chiffre. Qu’est-ce qui est compris ? »',
          'La plateforme détaille : analyses, stockage cinq ans, rapport complet.',
          'Ana : « Le stockage, mon laboratoire l’a déjà. Mon budget est de 25 000 euros. »',
          'Ils retirent le stockage et allègent le rapport.',
        ],
        suite: ['Accord à 28 000 euros.', 'Toutes les analyses prévues sont faites.'],
      },
      debrief: [
        'Répondre par un chiffre a gardé le devis comme repère.',
        'La question sur le contenu a ouvert d’autres sujets.',
        'Le but et l’autre devis ont servi de repères à Ana.',
      ],
    },
    {
      id: 'prestation',
      contexte: 'startup',
      titre: 'Le prix d’une formation',
      situation: [
        'Élie crée une entreprise de formation.',
        'Une clinique veut une formation pour ses équipes.',
        'Élie connaît les tarifs du marché. Une journée coûte entre 1 500 et 2 500 euros.',
      ],
      maladroit: {
        lines: [
          'Élie : « Quel est votre budget ? »',
          'La clinique : « 1 000 euros la journée. »',
          'Élie négocie autour de ce chiffre, et accepte 1 200.',
        ],
        suite: ['La formation ne couvre pas ses frais.', 'Ce prix sert ensuite de référence pour la clinique.'],
      },
      reussi: {
        lines: [
          'Élie propose « Je demande 4 400 euros pour 2 jours. Ce prix inclut un suivi à 1 mois. »',
          '« C’est le prix d’une formation avec suivi, dans la région. »',
          'La clinique : « C’est au-dessus de notre budget. »',
          'Élie : « Sans le suivi à un mois, 3 800 euros. »',
        ],
        suite: ['Accord à 4 000 euros, avec un suivi à distance.', 'Le prix couvre les frais.'],
      },
      debrief: [
        'Demander le budget a laissé l’autre poser le repère.',
        'Élie connaissait le marché. Justifier son premier chiffre a fixé un repère équitable.',
        'L’offre était ambitieuse, pas extrême : la discussion a continué.',
      ],
    },
    {
      id: 'argent-de-poche',
      contexte: 'famille',
      titre: 'L’argent de poche',
      situation: ['Lou a 16 ans.', 'Lou demande 60 euros d’argent de poche par mois.', 'Alix, son parent, trouve cela beaucoup.'],
      maladroit: {
        lines: ['Alix : « 10 euros, et c’est déjà bien. »', 'Lou : « Tu ne comprends rien ! »'],
        suite: ['La dispute éclate.', 'Le sujet revient chaque semaine.'],
      },
      reussi: {
        lines: [
          'Alix : « À quoi servira cet argent ? »',
          'Lou : « Le bus pour le lycée, et les sorties avec mes amis. »',
          'Alix : « Le pass de bus, je le paie. Pour les sorties, 30 euros par mois. »',
          'Lou : « 35 ? » Alix : « 30, et ce sera à revoir à la rentrée. »',
        ],
        suite: ['Lou accepte.', 'Le sujet revient à la rentrée, calmement.'],
      },
      debrief: [
        'Répondre 10 euros était une contre-offre extrême.',
        'La question a séparé deux sujets : le transport et les sorties.',
        'Un sujet de plus, le pass de bus, a rendu l’accord facile.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Avant les chiffres',
        faire: ['Lister tous les sujets ensemble.'],
        eviter: ['Discuter le prix seul, tout de suite.'],
      },
      {
        situation: 'Quand vous connaissez le terrain',
        faire: ['Ouvrir, avec une offre ambitieuse et sa raison.'],
        eviter: ['Demander le budget de l’autre et négocier autour.', 'Une offre extrême.'],
      },
      {
        situation: 'Face au chiffre de l’autre',
        faire: ['Demander sur quoi il repose.', 'Revenir à votre but et à vos autres options.'],
        eviter: ['Répondre par un chiffre dans son cadre.', 'Couper la poire en deux.'],
      },
    ],
  },
  diapos,
};
