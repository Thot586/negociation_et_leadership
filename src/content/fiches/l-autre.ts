import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 8, négocier, avant : l'autre et ceux qui comptent.
 *
 * Sources ouvertes le 18 décembre 2026 : Thompson et Hrebec (1996), résumé (méta-analyse de 32 expériences) ;
 * Amit (2020), résumé (4 études en simulation). Le reste vient de praticiens, noté D.
 * Le cas de Munich, cité dans la synthèse pour « qui décide », attend la fiche 23 et ses sources d'historiens.
 */

const gestes: Geste[] = [
  {
    id: 'besoin-autre',
    texte:
      'Chercher le besoin derrière la demande de l’autre. « Qu’est-ce que cela vous permettrait ? » Puis vérifier ce que vous avez compris.',
    court: 'Derrière sa demande, quel besoin ?',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
  },
  {
    id: 'pas-oppose',
    texte:
      'Ne pas supposer que l’autre veut l’inverse de vous. Une partie de vos intérêts est souvent commune. Ces points communs passent souvent inaperçus, des deux côtés.',
    court: 'Ne pas supposer qu’il veut l’inverse.',
    preuve: 'A',
    sources: ['thompson-hrebec-1996'],
  },
  {
    id: 'qui-decide',
    texte:
      'Écrire qui peut dire oui, qui parle, et qui peut bloquer. Celui qui parle n’est pas toujours celui qui décide.',
    court: 'Qui décide, qui parle, qui peut bloquer ?',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011', 'combalbert-mery-2019'],
  },
  {
    id: 'consequences',
    texte:
      'Vérifier que l’autre voit ce que sa demande change pour lui. « Avec cette solution, que se passe-t-il pour votre équipe ? » Pour comprendre, jamais pour faire peur.',
    court: 'Ce que sa demande change pour lui.',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
    vitesse: 'complet',
  },
  {
    id: 'mandat',
    texte:
      'Si quelqu’un négocie pour vous, fixer ensemble limites, seuil et point d’étape. En [[simulation]], les personnes représentées se sentent moins maîtres de l’accord. Ce sentiment va avec moins de satisfaction.',
    court: 'Représenté : limites, seuil, point d’étape.',
    preuve: 'C',
    sources: ['amit-2020'],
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
    titre: 'L’autre et ceux qui comptent',
    puces: ['Négocier, avant la rencontre.'],
    notes:
      'Avant la rencontre, préparer aussi l’autre côté. Ce que l’autre veut vraiment, et qui décide vraiment.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Deux erreurs fréquentes',
    puces: ['Prendre la demande pour le besoin.', 'Prendre celui qui parle pour celui qui décide.'],
    etapes: 2,
    notes:
      'Première erreur possible, réduire les attentes de l’autre à sa demande initiale. Derrière, il y a souvent un besoin, qui accepte d’autres solutions. Seconde erreur : négocier avec la personne qui parle, sans savoir qui décide.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Avant d’entrer',
    puces: [puce('besoin-autre'), puce('pas-oppose'), puce('qui-decide')],
    etapes: 3,
    notes:
      'Premier geste : chercher le besoin derrière la demande, puis vérifier. C’est un conseil de praticiens, niveau D. Deuxième : ne pas supposer que l’autre veut l’inverse de vous. Une méta-analyse de 32 expériences révèle des points communs souvent inaperçus. Niveau A. Troisièmement, identifier qui parle, qui peut accepter et qui peut bloquer. Niveau D.',
  },
  {
    id: 'schema',
    gabarit: 'schema',
    titre: 'Le service de médecine refuse',
    media: { type: 'illustration', ref: 'demande-et-decideurs' },
    notes:
      'Un cas fictif. La psychiatrie de liaison demande un lit en médecine pour un patient. La cadre répond non. Elle craint de rester seule la nuit avec un patient agité. La cadre parle, mais le chef de service décide. L’équipe de nuit est la plus concernée.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour un accord important',
    puces: [puce('consequences'), puce('mandat')],
    etapes: 2,
    notes:
      'Vérifier que l’autre voit ce que sa demande change pour lui. Si quelqu’un vous représente, convenir ensemble des limites et du seuil. Prévoir aussi un bilan intermédiaire. Dans 2 simulations, les personnes représentées pensent moins maîtriser l’accord. Ce sentiment va avec moins de satisfaction. Deux autres études agissent sur ce sentiment : la satisfaction change.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Le lit en médecine',
    puces: [
      'Cadre : « Pas de patient psychiatrique la nuit. »',
      'Insister plus fort : le refus se durcit.',
      'Demander : « Qu’est-ce qui vous inquiète ? »',
      'Accord : un passage de l’équipe de liaison chaque soir.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. La cadre de médecine refuse un patient suivi en psychiatrie. Première version : le psychiatre insiste, le refus se durcit. Seconde version : il demande ce qui inquiète l’équipe. La réponse : rester seule la nuit avec un patient agité. Il propose un passage chaque soir de l’équipe de liaison. Il donne aussi un numéro direct. Le chef de service valide.',
  },
  {
    id: 'video-lit',
    gabarit: 'video',
    titre: 'Le besoin derrière le refus, pas à pas',
    media: { type: 'video', ref: 'lit-medecine' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. D’abord, le psychiatre conteste le refus de la cadre, et force l’admission. Puis quatre étapes. Chercher le besoin derrière la demande. Redire ce que j’ai compris. Répondre au besoin. Savoir qui peut dire oui. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Demander ce que la demande permet.',
      'Vérifier, sans deviner.',
      'Savoir qui décide.',
      'Supposer que l’autre veut l’inverse.',
      'Deviner ses motifs.',
      'Conclure avec qui ne décide pas.',
    ],
    notes:
      'À faire : demander ce que la demande permettrait à l’autre. Vérifier ce que vous avez compris. Savoir qui décide, avant de conclure. À éviter : supposer que l’autre veut l’inverse de vous. Deviner ses motifs sans les vérifier. Conclure avec une personne qui ne peut pas décider.',
  },
];

export const ficheLAutre: Fiche = {
  id: 'l-autre-et-ceux-qui-comptent',
  titre: 'L’autre et ceux qui comptent',
  court: 'L’autre',
  volet: 'negociation',
  phase: 'avant',
  essentiel: {
    idee: ['Derrière la demande de l’autre, il y a souvent un besoin.', 'Celui qui parle n’est pas toujours celui qui décide.'],
    gestes,
  },
  illustration: {
    id: 'demande-et-decideurs',
    src: 'art/demande-et-decideurs.svg',
    alt: 'Cas fictif d’un hôpital. À gauche, un iceberg. Au-dessus de l’eau figure la demande de la cadre de médecine. « Pas de patient psychiatrique la nuit. » Sous l’eau apparaissent ses besoins. Elle veut du renfort la nuit si un patient s’agite. Elle veut savoir qui appeler. À droite, 3 cercles distinguent les rôles. La cadre parle et le chef de service décide. L’équipe de nuit est concernée.',
    legende: 'Cas fictif. Fisher, Ury et Patton, avis de praticiens. Thompson et Hrebec, 1996.',
    conclusion: 'Chercher le besoin, et savoir qui décide.',
  },
  histoire: {
    munich: 'Ceux qui comptent : la police relevait de la Bavière. L’armée ne pouvait pas intervenir.',
    cuba: 'Deux lettres de Khrouchtchev. La réponse publique porte sur la première. En privé, les États-Unis annoncent aussi retirer leurs missiles de Turquie.',
    sources: ['oberloskamp-2022', 'welch-blight-1987', 'state-historian-cuba'],
  },
  video: {
    id: 'lit-medecine',
    src: 'videos/lit-medecine.mp4',
    poster: 'videos/lit-medecine.jpg',
    portrait: { src: 'videos/lit-medecine-portrait.mp4', poster: 'videos/lit-medecine-portrait.jpg' },
    title: 'Le lit en médecine : le besoin derrière le refus',
    // Repères recalés sur tools/art/videos/lit_medecine.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : contester sa demande',
        lines: [
          'Un patient suivi en psychiatrie a besoin d’un lit en médecine. La cadre de médecine : « Pas de patient psychiatrique la nuit. »',
          'Le psychiatre : « Il n’est pas dangereux, vous exagérez. » La cadre : « Ma réponse est non. »',
          'Le psychiatre force l’admission par la direction. Les deux services se fâchent.',
        ],
      },
      {
        t: 30.3,
        label: 'Le besoin',
        title: 'Étape 1 : chercher le besoin derrière la demande',
        lines: [
          'Le psychiatre : « Qu’est-ce qui vous inquiète, la nuit ? »',
          'La cadre raconte la situation. « L’an dernier, une infirmière est restée seule avec un patient agité. »',
        ],
      },
      {
        t: 49,
        label: 'Redire',
        title: 'Étape 2 : redire ce que j’ai compris',
        lines: ['Le psychiatre : « Vous craignez de rester seuls, sans savoir qui appeler. C’est ça ? » La cadre : « Oui, c’est ça. »'],
      },
      {
        t: 65.5,
        label: 'Proposer',
        title: 'Étape 3 : répondre au besoin',
        lines: [
          'Le psychiatre : « L’équipe de liaison passe chaque soir. Et voici un numéro direct. »',
          'Les deux veulent la même chose : la sécurité de la nuit.',
        ],
      },
      {
        t: 82.8,
        label: 'Qui décide',
        title: 'Étape 4 : savoir qui peut dire oui',
        lines: [
          'La cadre : « Il faut l’accord du chef de service. » Ils l’appellent ensemble.',
          'Le chef de service : « D’accord. Avec le passage du soir, je valide. »',
        ],
      },
      {
        t: 99.1,
        label: 'Après',
        title: 'Après : un accord qui tient',
        lines: [
          'Le patient est admis. L’équipe de nuit a un numéro direct.',
          'Des points communs, souvent manqués des deux côtés : une méta-analyse, niveau A. Les praticiens conseillent d’identifier le besoin réel et le décideur. Niveau D.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Avant de rencontrer une personne qui vous demande quelque chose.',
    etapes: [
      'Écrire sa demande, puis le besoin qu’elle cache peut-être.',
      'Lister qui décide, qui parle, qui peut bloquer.',
      'Pendant l’échange, vérifier ce besoin par une question.',
    ],
    bilan: 'Le besoin supposé était-il le bon ?',
  },
  lecture: [
    {
      id: 'besoin',
      titre: 'La demande et le besoin de l’autre',
      resume: 'La demande est une solution. Le besoin dit pourquoi.',
      lines: [
        'L’autre arrive souvent avec une demande précise.',
        '« Pas de patient psychiatrique la nuit. » « Je veux 50 % des parts. »',
        'Derrière, il y a un besoin : de la sécurité, de la reconnaissance, du temps.',
        'Un même besoin accepte souvent plusieurs solutions.',
        '**Trois questions**',
        '« Qu’est-ce que cela vous permettrait ? »',
        '« Qu’est-ce qui vous inquiète, dans une autre solution ? »',
        '« Qu’est-ce qui serait un bon résultat pour vous ? »',
        'Puis redire ce que vous avez compris, et le faire confirmer.',
        'Ces questions viennent de [[praticien|praticiens]]. Leur effet seul n’a pas été mesuré.',
      ],
      sources: ['fisher-ury-patton-2011'],
    },
    {
      id: 'points-communs',
      titre: 'Des points communs, souvent manqués',
      resume: 'Une méta-analyse de 32 expériences.',
      lines: [
        'Avant de négocier, beaucoup de personnes pensent que l’autre veut l’inverse.',
        'Souvent, c’est faux : une partie des intérêts est commune.',
        'Une [[meta-analyse]] réunit 32 expériences sur ce sujet.',
        'Les personnes manquent souvent ces points communs.',
        'Elles concluent alors un accord moins bon pour les deux.',
        'Cela arrive même quand elles savent que l’autre veut la même chose.',
        'Les chercheurs appellent cela un accord « perdant-perdant ».',
        'En pratique : vérifier ce que l’autre veut, point par point.',
      ],
      sources: ['thompson-hrebec-1996'],
    },
    {
      id: 'qui-compte',
      titre: 'Qui décide, qui parle, qui est concerné',
      resume: 'Trois cercles à remplir avant la rencontre.',
      lines: [
        '**Qui décide**',
        'La personne qui peut dire oui, et signer.',
        '**Qui parle**',
        'La personne en face de vous. Elle porte un message, parfois sans pouvoir décider.',
        '**Qui est concerné**',
        'Ceux qui vivront l’accord : une équipe, une famille, des clients.',
        'Ils peuvent bloquer un accord pris sans eux.',
        '**Des questions simples**',
        '« Qui d’autre doit être d’accord ? »',
        '« Qu’est-ce qui aidera votre direction à dire oui ? »',
        'Ces repères viennent de praticiens : Fisher, Ury et Patton, Combalbert et Mery.',
      ],
      sources: ['fisher-ury-patton-2011', 'combalbert-mery-2019'],
    },
    {
      id: 'mandat',
      titre: 'Négocier pour quelqu’un, ou se faire représenter',
      resume: 'Les limites et un point d’étape, fixés ensemble.',
      vitesse: 'complet',
      lines: [
        'Un associé négocie pour l’entreprise. Un collègue représente l’équipe.',
        'Quatre études en simulation portent sur ces deux rôles.',
        'Les représentants se sentent plus maîtres de l’accord que les personnes représentées.',
        'Ce sentiment va avec plus de satisfaction.',
        'En expérience, agir sur ce sentiment change la satisfaction des personnes représentées.',
        '**En pratique**',
        'Avant : fixer ensemble les limites et le seuil.',
        'Dire aussi ce qui ne se décide pas sans en reparler.',
        'Pendant : un point d’étape, avant de conclure.',
        'Ce point d’étape est un conseil de praticiens, Combalbert et Mery.',
        'Vous représentez d’autres personnes ? Annoncer d’avance ce que vous ne pouvez pas décider seul.',
      ],
      sources: ['amit-2020', 'combalbert-mery-2019'],
    },
  ],
  exemples: [
    {
      id: 'lit',
      contexte: 'equipe-soignante',
      titre: 'Le lit en médecine',
      situation: [
        'Un patient suivi en psychiatrie a besoin d’un lit en médecine.',
        'La cadre de médecine répond : « Pas de patient psychiatrique la nuit. »',
        'Le psychiatre de liaison doit trouver une solution aujourd’hui.',
      ],
      maladroit: {
        lines: [
          'Le psychiatre : « Il n’est pas dangereux, vous exagérez. »',
          'La cadre : « Ma réponse est non. »',
          'Le psychiatre appelle la direction pour forcer l’admission.',
        ],
        suite: ['Le patient est admis.', 'La nuit suivante, l’équipe appelle sans cesse. La relation entre les services se dégrade.'],
      },
      reussi: {
        lines: [
          'Le psychiatre : « Qu’est-ce qui vous inquiète, la nuit ? »',
          'La cadre raconte la situation. « L’an dernier, une infirmière est restée seule avec un patient agité. »',
          'Le psychiatre redit : « Vous craignez de rester seuls, sans savoir qui appeler. C’est ça ? »',
          'Il propose un numéro direct et une visite chaque soir. L’équipe de liaison assurerait cette visite.',
          'La cadre : « Il faut l’accord du chef de service. » Ils l’appellent ensemble.',
        ],
        suite: ['Le chef de service valide.', 'Le patient est admis, l’équipe de nuit a un numéro direct.'],
      },
      debrief: [
        'Contester la demande a durci le refus.',
        'La question a fait apparaître le besoin : ne pas rester seuls.',
        'Savoir qui décide a évité un accord qui ne tiendrait pas.',
      ],
    },
    {
      id: 'fonds',
      contexte: 'startup',
      titre: 'L’associé du fonds',
      situation: [
        'Sam rencontre un associé d’un fonds d’investissement.',
        'L’entretien est chaleureux. L’associé dit : « Pour moi, c’est oui. »',
        'Le comité du fonds doit encore voter.',
      ],
      maladroit: {
        lines: ['Sam croit l’affaire faite.', 'Sam arrête de discuter avec les deux autres fonds.'],
        suite: ['Trois semaines plus tard, le comité refuse.', 'Sam repart de zéro.'],
      },
      reussi: {
        lines: [
          'Sam : « Merci. Qui d’autre doit être d’accord ? »',
          'L’associé : « Le comité. Il regarde surtout le nombre de clients. »',
          'Sam : « Qu’est-ce qui l’aidera à dire oui ? »',
          'L’associé : « Trois lettres de clients prêts à payer. »',
          'Sam prépare les lettres, et garde le contact avec les autres fonds.',
        ],
        suite: ['Le comité vote oui.', 'Sam n’a perdu aucune autre piste.'],
      },
      debrief: [
        'L’associé parlait, le comité décidait.',
        'Deux questions ont montré ce que le décideur attendait.',
        'Garder les autres pistes a protégé Sam jusqu’à la vraie décision.',
      ],
    },
    {
      id: 'famille-patient',
      contexte: 'patients',
      titre: 'Une décision prise en famille',
      situation: [
        'Une jeune femme suivie pour une [[psychose]] va mieux.',
        'Sa sœur l’accompagne et annonce : « Elle arrête le traitement le mois prochain. »',
        'La famille veut d’abord consulter un guérisseur.',
      ],
      maladroit: {
        lines: [
          'Le psychiatre explique les risques à la sœur, longuement.',
          'La sœur hoche la tête, puis répète : « La famille a décidé. »',
        ],
        suite: ['La patiente arrête le traitement.', 'Elle rechute deux mois plus tard.'],
      },
      reussi: {
        lines: [
          'Le psychiatre demande d’abord à la patiente : « Et vous, qu’en pensez-vous ? »',
          'La patiente : « Je veux voir le guérisseur. Je ne veux pas rechuter non plus. »',
          'Le psychiatre : « Qui a pris cette décision, dans la famille ? »',
          'La sœur : « Notre oncle, l’aîné. »',
          'Le psychiatre : « Qu’est-ce qui compte pour lui ? »',
          'La sœur : « Que sa nièce guérisse, dans le respect de la tradition. »',
          'Le psychiatre demande à la patiente : « Puis-je parler à votre oncle ? »',
          'La patiente accepte, et dit ce qui peut être partagé.',
          'Le psychiatre propose un appel avec l’oncle.',
          'Ensemble, ils gardent le traitement pendant la visite au guérisseur.',
        ],
        suite: ['La patiente voit le guérisseur et continue son traitement.', 'L’oncle revient au rendez-vous suivant.'],
      },
      debrief: [
        'La sœur portait le message, l’oncle décidait.',
        'Il voulait voir sa nièce guérir dans le respect de la tradition. Le traitement restait compatible avec ce souhait.',
        'La patiente, consultée d’abord, voulait les deux.',
        'Aucune information ne part vers l’oncle sans son accord.',
        'Dans certaines familles, une décision de santé se prend à plusieurs.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Face à une demande fermée',
        faire: ['Demander ce qu’elle permettrait à l’autre.', 'Redire le besoin compris, et le faire confirmer.'],
        eviter: ['Contester la demande de front.', 'Deviner ses motifs sans les vérifier.'],
      },
      {
        situation: 'Avant de préparer vos offres',
        faire: ['Lister ce que vous voulez en commun.'],
        eviter: ['Supposer que l’autre veut l’inverse de vous.'],
      },
      {
        situation: 'Pour savoir qui décide',
        faire: ['Demander qui d’autre doit être d’accord.', 'Demander ce qui aidera le décideur à dire oui.'],
        eviter: ['Conclure avec une personne qui ne peut pas décider.', 'Oublier ceux qui vivront l’accord.'],
      },
      {
        situation: 'Quand quelqu’un vous représente',
        faire: ['Fixer ensemble les limites, le seuil et un point d’étape.'],
        eviter: ['Donner un mandat flou, sans point d’étape.'],
      },
    ],
  },
  diapos,
};
