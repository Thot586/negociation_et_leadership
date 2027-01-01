import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 1, socle commun : la posture de départ.
 * Se taire un instant, chercher à comprendre, garder son but de côté, partir d’une trame.
 *
 * Niveaux de preuve et chiffres : recherche/11-sources-fiches-1-2.md (fiche 1), et
 * recherche/10-sources-fiche-ecouter.md pour l’écoute et les questions.
 * Les avis de praticiens, niveau D, ne figurent que dans la version complète.
 */

const gestes: Geste[] = [
  {
    id: 'laisser-finir',
    texte: 'Laisser l’autre finir son idée, sans couper. En laboratoire, une personne bien écoutée se sent plus à l’aise. Elle réfléchit à son avis sans se braquer.',
    court: 'Laisser finir, sans couper.',
    preuve: 'B',
    sources: ['itzchakov-2024', 'itzchakov-2017'],
  },
  {
    id: 'silence',
    texte:
      'Avant de répondre, se taire environ 3 secondes. Dans des négociations simulées, ces silences vont avec plus de valeur créée en commun.',
    court: 'Avant de répondre : 3 secondes de silence.',
    preuve: 'B',
    sources: ['curhan-2022'],
  },
  {
    id: 'question-avant',
    texte:
      'Poser une question avant de proposer une solution. Entre inconnus, la personne qui pose des questions est mieux appréciée. L’effet de cet ordre, question puis proposition, n’a pas été mesuré.',
    court: 'Une question avant toute proposition.',
    preuve: 'C',
    sources: ['huang-2017'],
  },
  {
    id: 'but-de-cote',
    texte:
      'Noter votre but sur une ligne. Puis le laisser de côté le temps de comprendre l’autre. Ce conseil vient de [[praticien|praticiens]].',
    court: 'Noter son but, puis le mettre de côté.',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
    vitesse: 'complet',
  },
  {
    id: 'si-alors',
    texte:
      'Préparer 1 ou 2 réactions sous la forme d’un [[plan-si-alors|plan « si… alors… »]]. Par exemple : « Si l’autre dit non, alors je demande ce qui le gêne. » Ces plans aident à passer à l’acte dans la vie de tous les jours. En négociation, ils n’ont pas été testés.',
    court: 'Prévoir 1 ou 2 « si… alors… ».',
    preuve: 'C',
    sources: ['gollwitzer-sheeran-2006'],
  },
  {
    id: 'ce-que-je-ne-vois-pas',
    texte: 'Avant de conclure, vous demander : « Qu’est-ce que je ne vois pas ? » Ce conseil vient de [[praticien|praticiens]].',
    court: '« Qu’est-ce que je ne vois pas ? »',
    preuve: 'D',
    sources: [],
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
    titre: 'Posture de départ',
    puces: ['Socle commun de la négociation et du leadership.'],
    notes:
      'Cette fiche porte sur les premières secondes d’un échange difficile. Avant de répondre, vous prenez le temps de comprendre. Ces gestes servent pour négocier comme pour diriger.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Comprendre avant de répondre',
    puces: ['Bien écouté, l’autre se braque moins.', 'Le but reste là, mis de côté.'],
    etapes: 2,
    notes:
      'Une personne bien écoutée réfléchit à son avis sans se braquer. Des expériences le montrent, en laboratoire. Vous gardez votre but. Vous le mettez seulement de côté, le temps de comprendre l’autre.',
  },
  {
    id: 'gestes-ecouter',
    gabarit: 'liste',
    titre: 'Pendant que l’autre parle',
    puces: [puce('laisser-finir'), puce('silence'), puce('question-avant')],
    etapes: 3,
    notes:
      'Premier geste : laisser l’autre finir son idée. Les expériences sur l’écoute lui donnent le niveau B. Deuxième geste : se taire environ 3 secondes avant de répondre. Une série de 4 études d’une même équipe l’appuie, niveau B. Troisième geste : poser une question avant de proposer. Poser des questions rend plus apprécié entre inconnus. L’ordre lui-même n’a pas été testé, d’où le niveau C.',
  },
  {
    id: 'avant-de-repondre',
    gabarit: 'schema',
    titre: 'Avant de répondre',
    media: { type: 'illustration', ref: 'avant-de-repondre' },
    notes:
      'Un exemple fictif. Une collègue dit que le planning de décembre ne lui va pas. Vous la laissez finir. Vous comptez jusqu’à 3 dans votre tête. Puis vous posez une question : qu’est-ce qui compte le plus pour elle en décembre ? Votre proposition vient après. Dans 4 études en laboratoire, ces silences vont avec de meilleurs accords pour les deux.',
  },
  {
    id: 'gestes-preparer',
    gabarit: 'liste',
    titre: 'Avant la rencontre',
    puces: [puce('si-alors'), puce('but-de-cote'), puce('ce-que-je-ne-vois-pas')],
    etapes: 3,
    notes:
      'Un plan du type « si… alors… » aide à passer à l’acte. C’est très étudié pour des buts personnels, comme la santé ou les études. En négociation, ce n’est pas testé : niveau C. Noter son but, puis le mettre de côté, vient de praticiens, niveau D. La question « Qu’est-ce que je ne vois pas ? » aussi.',
  },
  {
    id: 'silence',
    gabarit: 'liste',
    titre: 'Le silence de 3 secondes',
    puces: ['Plus de valeur créée, pour les deux.', 'Aucun signe d’intimidation.', 'Statut bas : pas d’effet.'],
    etapes: 3,
    notes:
      'Dans des négociations simulées, les pauses d’au moins 3 secondes vont avec des accords meilleurs pour les deux parties. Quand les chercheurs demandent de faire des silences, le résultat s’améliore. Les données ne montrent pas que l’autre se sent intimidé. Une limite : quand les écarts de statut sont visibles, seul le silence de la personne au statut le plus haut aide. Ces 4 études viennent d’une même équipe, en laboratoire.',
  },
  {
    id: 'trame',
    gabarit: 'liste',
    titre: 'Une trame de trois lignes',
    puces: ['Mon but.', 'Ma première question.', '1 ou 2 « si… alors… ».'],
    etapes: 3,
    notes:
      'Une trame tient en trois lignes. Votre but. La première question que vous poserez. Une ou deux réactions prévues, du type : si l’autre dit non, alors je demande ce qui le gêne. Une trame laisse de la place à ce que l’autre va dire. Un plan trop détaillé en laisse peu.',
  },
  {
    id: 'cas-planning',
    gabarit: 'cas',
    titre: 'Le planning critiqué',
    puces: [
      'Réunion d’équipe : « Ce planning est injuste. »',
      'Défendre le planning : le ton monte.',
      'Laisser finir, se taire, demander.',
      'Le vrai souci : le mercredi.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. En réunion, Noa dit que le nouveau planning est injuste. Première version : Camille coupe la parole et défend son planning. Le ton monte. Noa se tait jusqu’à la fin. Seconde version : Camille laisse finir, se tait un instant, puis demande ce qui coince le plus. Noa explique : le mercredi, elle ne peut plus récupérer son enfant à l’école. Un échange de poste règle le problème.',
  },
  {
    id: 'video-associe',
    gabarit: 'video',
    titre: 'Comprendre avant de répondre, pas à pas',
    media: { type: 'video', ref: 'associe-hesite' },
    notes:
      'La vidéo dure une minute, sans son. D’abord, Alex répond tout de suite avec des chiffres, et Sam se ferme. Puis quatre étapes. Noter son but, puis le mettre de côté. Se taire trois secondes. Poser une question avant toute proposition. Laisser finir, sans couper. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Laisser finir l’idée.',
      'Se taire, puis demander.',
      'Partir d’une trame.',
      'Préparer sa réplique en écoutant.',
      'Proposer une solution tout de suite.',
      'Suivre un plan figé.',
    ],
    notes:
      'À faire : laisser l’autre finir son idée. Se taire un instant, puis poser une question. Partir d’une trame de trois lignes. À éviter : préparer sa réplique pendant que l’autre parle. Proposer une solution avant de savoir ce qui compte pour l’autre. Suivre un plan figé, qui ne laisse pas de place à l’imprévu.',
  },
  {
    id: 'conclusion',
    gabarit: 'idee',
    titre: 'Les premières secondes',
    puces: ['Se taire.', 'Demander.', 'Puis répondre.'],
    etapes: 3,
    notes:
      'Les premières secondes donnent le ton de l’échange. Se taire un instant. Poser une question. Répondre ensuite, en sachant ce qui compte pour l’autre.',
  },
];

export const fichePostureDepart: Fiche = {
  id: 'posture-de-depart',
  titre: 'Posture de départ',
  court: 'Posture de départ',
  volet: 'socle',
  phase: 'socle',
  essentiel: {
    idee: ['Avant de répondre, prenez le temps de comprendre l’autre.', 'Votre but reste là : vous le mettez seulement de côté.'],
    gestes,
  },
  illustration: {
    id: 'avant-de-repondre',
    src: 'art/avant-de-repondre.svg',
    alt: 'Trois temps d’un échange fictif. Une collègue dit que le planning de décembre ne lui va pas. 1, laisser finir. 2, trois secondes de silence. 3, une question avant de proposer : « Qu’est-ce qui compte le plus pour vous en décembre ? » Dans 4 études en laboratoire, ces silences vont avec de meilleurs accords pour les deux.',
    legende: 'Itzchakov et coll., 2024. Curhan et coll., 2022. Huang et coll., 2017. Cas fictif.',
    conclusion: '3 secondes de silence : de meilleurs accords pour les deux.',
  },
  video: {
    id: 'associe-hesite',
    src: 'videos/associe-hesite.mp4',
    poster: 'videos/associe-hesite.jpg',
    portrait: { src: 'videos/associe-hesite-portrait.mp4', poster: 'videos/associe-hesite-portrait.jpg' },
    title: 'Un associé qui hésite : comprendre avant de répondre',
    // Repères recalés sur tools/art/videos/associe_hesite.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 3.5,
        label: 'Avant',
        title: 'Avant : répondre tout de suite',
        lines: [
          'Un client veut signer un gros contrat. Sam, l’associé d’Alex, dit : « Je ne le sens pas. »',
          'Alex répond tout de suite : « C’est trois mois de salaires. Refuser serait une erreur. » Sam : « Je sais compter. »',
          'Sam signe à contrecœur. L’équipe est vite débordée.',
        ],
      },
      {
        t: 13.5,
        label: 'Mon but',
        title: 'Étape 1 : noter son but, puis le mettre de côté',
        lines: ['Avant d’en parler, Alex écrit son but : signer le contrat. Puis Alex retourne la feuille, le temps de comprendre Sam.'],
      },
      {
        t: 21.5,
        label: 'Silence',
        title: 'Étape 2 : se taire trois secondes',
        lines: ['Sam : « Je ne le sens pas. » Alex ne répond pas tout de suite. Alex compte trois secondes.'],
      },
      {
        t: 30,
        label: 'Question',
        title: 'Étape 3 : une question avant toute proposition',
        lines: ['Alex : « Qu’est-ce qui te retient ? » Une question ouverte : Sam peut répondre librement.'],
      },
      {
        t: 38.5,
        label: 'Laisser finir',
        title: 'Étape 4 : laisser finir, sans couper',
        lines: [
          'Sam : « Le délai. Il faut livrer en six semaines. Et l’équipe sort déjà d’un mois très chargé. »',
          'Alex écoute jusqu’au bout. Le vrai point apparaît : le délai.',
        ],
      },
      {
        t: 48,
        label: 'Après',
        title: 'Après : un contrat signé à deux',
        lines: [
          'Alex : « Proposons-lui dix semaines. » Le client accepte. Les deux associés signent.',
          'Laisser finir, sans couper : des expériences, niveau B. Trois secondes de silence : des négociations simulées, niveau B. Une question avant de proposer : une étude, niveau C. Noter son but, puis le mettre de côté : avis de praticiens, niveau D.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Lors de votre prochaine discussion qui compte, même petite.',
    etapes: [
      'Laisser l’autre finir, sans couper.',
      'Compter 3 secondes dans sa tête avant de répondre.',
      'Poser une question avant de proposer quoi que ce soit.',
    ],
    bilan: 'Qu’avez-vous appris de l’autre grâce à votre question ?',
  },
  lecture: [
    {
      id: 'silence',
      titre: 'Le silence de 3 secondes en pratique',
      resume: 'Compter dans sa tête, puis répondre ou poser une question.',
      lines: [
        'L’autre a fini sa phrase.',
        'Vous comptez jusqu’à 3 dans votre tête.',
        'Pendant ce temps, vous cherchez ce que l’autre veut dire.',
        'Souvent, l’autre reprend la parole et précise sa pensée.',
        'Sinon, vous posez une question ou vous répondez.',
        '**Ce que montrent les études**',
        'Une équipe a fait 4 études de négociations simulées.',
        'Les pauses d’au moins 3 secondes vont avec plus de valeur créée en commun.',
        'Les chercheurs ont aussi demandé de faire des silences.',
        'Les accords se sont alors améliorés.',
        'Le silence aide à penser plus large, au lieu de se battre pour une part fixe.',
        'Les données ne montrent pas que l’autre se sent intimidé.',
        '**Les limites**',
        'Parfois, l’un a un statut plus haut que l’autre.',
        'Dans une étude, seul le silence de la personne au statut le plus haut aide.',
        'Le silence étudié est celui de la personne qui négocie.',
        'Ces études viennent d’une seule équipe.',
      ],
      sources: ['curhan-2022'],
    },
    {
      id: 'trame',
      titre: 'Le but de la rencontre et les réactions possibles',
      resume: 'Quel est votre but ? Quelle question poser en premier ? Comment réagir selon la réponse ?',
      lines: [
        'Les points à préparer avant la rencontre',
        '1. Votre but, en une phrase.',
        '2. La première question que vous poserez.',
        '3. Une ou deux réactions prévues, sous la forme « si… alors… ».',
        '« Si l’autre se met en colère, alors je propose une pause. »',
        '« Si l’autre dit non, alors je demande ce qui le gêne. »',
        'La trame laisse de la place à ce que l’autre va dire.',
        '**Ce que montrent les études**',
        'Une [[meta-analyse]] réunit 94 tests indépendants sur les plans « si… alors… ».',
        'Préparer une réaction précise aide davantage à agir qu’une simple bonne intention.',
        'Ces études portent sur des buts personnels.',
        'En négociation, ces plans n’ont pas été testés.',
      ],
      sources: ['gollwitzer-sheeran-2006'],
    },
    {
      id: 'recherche',
      titre: 'Écouter et questionner : ce qui est mesuré',
      resume: 'Des effets réels, mesurés surtout chez des étudiants.',
      lines: [
        'Dans des expériences, des personnes très bien écoutées réfléchissent à leur avis sans se braquer.',
        'Leur avis devient un peu moins tranché.',
        'Ces expériences viennent d’une même équipe, en laboratoire.',
        'Entre inconnus, la personne qui pose des questions est mieux appréciée.',
        'Aucune de ces études ne teste l’ordre « question, puis proposition ».',
        'La fiche « Écouter et vérifier » donne le détail de ces études.',
      ],
      sources: ['itzchakov-2024', 'itzchakov-2017', 'huang-2017'],
    },
    {
      id: 'praticiens',
      titre: 'Ce qui reste un avis de praticiens',
      resume: 'Des conseils tirés de l’expérience, sans étude qui les teste.',
      lines: [
        'Ces conseils viennent de [[praticien|praticiens]] de la négociation.',
        'Leur [[niveau-de-preuve]] est D.',
        '**Mettre son but de côté**',
        'Fisher, Ury et Patton conseillent de chercher d’abord ce qui compte pour l’autre.',
        'Ensuite seulement, vous présentez ce qui compte pour vous.',
        'Pour eux, une personne écoute mieux quand elle se sent comprise.',
        'Noter votre but aide à le garder en tête pendant l’écoute.',
        '**« Qu’est-ce que je ne vois pas ? »**',
        'Cette question aide à chercher un point oublié avant de décider.',
        'Aucune étude ne la teste.',
      ],
      sources: ['fisher-ury-patton-2011'],
      vitesse: 'complet',
    },
  ],
  exemples: [
    {
      id: 'planning',
      contexte: 'equipe-soignante',
      titre: 'Le planning critiqué en réunion',
      situation: [
        'Camille encadre une équipe soignante.',
        'Camille présente le nouveau planning en réunion.',
        'Noa, infirmière, dit : « Ce planning est injuste. »',
      ],
      maladroit: {
        lines: [
          'Camille coupe la parole : « J’ai passé deux soirées dessus. »',
          '« Tout le monde a les mêmes contraintes. »',
          'Noa répond : « Alors à quoi sert cette réunion ? »',
        ],
        suite: ['Le ton monte.', 'Noa ne dit plus rien jusqu’à la fin.', 'Le problème du mercredi revient à la réunion suivante.'],
      },
      reussi: {
        lines: [
          'Camille laisse Noa finir.',
          'Camille se tait un instant.',
          'Puis Camille demande : « Qu’est-ce qui coince le plus pour vous ? »',
          'Noa : « Le mercredi. »',
          '« Je finis à 19 h, et l’école ferme à 18 h 30. »',
          'Camille redit : « Le mercredi soir, vous ne pouvez pas récupérer votre enfant. C’est bien ça ? »',
          'Noa : « Oui. Le reste me va. »',
          'Sacha propose d’échanger son mercredi contre le jeudi de Noa.',
        ],
        suite: ['Le planning change sur un seul jour.', 'La réunion continue sur le reste.'],
      },
      debrief: [
        'Défendre le planning a fermé la discussion.',
        'Le silence, puis la question, ont fait apparaître un problème précis.',
        'Le « planning injuste » cachait un seul jour.',
      ],
    },
    {
      id: 'associe',
      contexte: 'startup',
      titre: 'Un associé qui hésite',
      situation: [
        'Alex et Sam ont créé une jeune entreprise.',
        'Un premier client veut signer un gros contrat.',
        'Alex est pour.',
        'Sam hésite et dit : « Je ne le sens pas. »',
      ],
      maladroit: {
        lines: [
          'Alex répond tout de suite avec les chiffres.',
          '« C’est trois mois de salaires. »',
          '« Refuser ça serait une erreur. »',
          'Sam : « Je sais compter. »',
        ],
        suite: ['Sam signe à contrecœur.', 'Trois semaines plus tard, l’équipe est débordée.', 'Sam en veut à Alex.'],
      },
      reussi: {
        lines: [
          'Alex se tait un instant.',
          'Puis Alex demande : « Qu’est-ce qui te retient ? »',
          'Sam : « Le délai. »',
          '« Il faut livrer en six semaines. »',
          '« L’équipe sort déjà d’un mois très chargé. »',
          'Alex redit : « Le contrat te va, c’est le délai qui t’inquiète ? »',
          'Sam : « Oui. »',
          'Ils proposent au client de livrer en dix semaines.',
        ],
        suite: ['Le client accepte dix semaines.', 'Le contrat est signé par les deux associés.'],
      },
      debrief: [
        'Les chiffres répondaient à une question que Sam ne posait pas.',
        'La question ouverte a fait apparaître le vrai point : le délai.',
        'Le but d’Alex, signer, est resté là.',
        'Alex l’a seulement mis de côté le temps de comprendre.',
      ],
    },
    {
      id: 'porte',
      contexte: 'famille',
      titre: 'Une porte qui claque',
      situation: ['Eli a 14 ans.', 'Eli rentre du collège et jette son sac.',
        'Eli claque la porte de sa chambre.', 'Dom, son parent, est dans la cuisine.'],
      maladroit: {
        lines: [
          'Dom ouvre la porte : « Ici, personne ne claque les portes. »',
          '« Et ton sac ne reste pas dans l’entrée. »',
          'Eli : « Laisse-moi tranquille ! »',
        ],
        suite: ['Eli reste dans sa chambre toute la soirée.', 'Dom ne sait toujours pas ce qui s’est passé.'],
      },
      reussi: {
        lines: [
          'Dom attend quelques minutes.',
          'Dom frappe, puis s’assoit sans rien dire.',
          'Après un silence, Dom dit : « Raconte-moi, si tu veux. »',
          'Eli : « Mon meilleur ami ne me parle plus. »',
          'Dom écoute jusqu’au bout, sans conseil.',
          'Plus tard, Dom ajoute : « Et le sac, tu le ranges avant le dîner ? »',
          'Eli : « Oui. »',
        ],
        suite: ['Eli range son sac.', 'Au dîner, Eli parle de son ami.'],
      },
      debrief: [
        'Le rappel des règles est arrivé avant de comprendre.',
        'Le silence a laissé de la place à Eli.',
        'La règle du sac est restée.',
        'Elle est venue après l’écoute, pas à la place.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Pendant que l’autre parle',
        faire: ['Laisser l’autre finir son idée.', 'Chercher ce qu’il veut dire.'],
        eviter: ['Préparer sa réplique en même temps.', 'Couper pour corriger un détail.'],
      },
      {
        situation: 'Avant de répondre',
        faire: ['Se taire environ 3 secondes.', 'Poser une question avant de proposer.'],
        eviter: ['Proposer une solution tout de suite.', 'Répondre à une question que l’autre n’a pas posée.'],
      },
      {
        situation: 'Avant la rencontre',
        faire: ['Écrire une trame de trois lignes.', 'Prévoir 1 ou 2 réactions « si… alors… ».'],
        eviter: ['Écrire un plan figé, étape par étape.', 'Arriver sans savoir ce que vous voulez.'],
      },
      {
        situation: 'Quand vous avez un but précis',
        faire: ['Noter votre but, puis le mettre de côté le temps d’écouter.', 'Y revenir une fois que vous avez compris l’autre.'],
        eviter: ['Abandonner votre but pour faire plaisir.', 'Ramener chaque phrase de l’autre à votre but.'],
      },
    ],
  },
  diapos,
};
