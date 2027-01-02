import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 22, contextes : entre cultures.
 *
 * Résumés PubMed lus le 18 décembre 2026 : Oyserman et coll. (2002) ; Karliner et coll. (2007) ; Flores (2005).
 * Lus pendant la recherche (recherche/04) : Taras et coll. (2010), Brett et coll. (2021), Adair et Brett (2005),
 * Aslani et coll. (2016), Gunia et coll. (2011), Oetzel et Ting-Toomey (2003).
 * Public neutre : aucun pays mis en avant, aucun lieu réel dans les cas fictifs. Aucun score de pays, aucun « les gens de ce pays sont... ».
 * Une fiche de contexte renvoie aux gestes du cycle sans les réexpliquer.
 * Relecture scientifique du 25 décembre 2026 : Taras mesure les valeurs de chaque personne ; Oetzel : la face explique peu.
 */

const gestes: Geste[] = [
  {
    id: 'hypothese',
    texte:
      'Traiter le cadre culturel comme une hypothèse. Je pose une question pour la vérifier, puis j’ajuste mon avis. Même les valeurs d’une personne prédisent faiblement ce qu’elle fait. Elles prédisent un peu mieux ses attitudes et ses émotions.',
    court: 'Supposer, vérifier, ajuster.',
    preuve: 'A',
    sources: ['taras-2010', 'oyserman-2002'],
  },
  {
    id: 'demander',
    texte:
      'Demander comment l’autre préfère avancer : « Comment préférez-vous procéder ? » Ces modèles de stratégie fonctionnent en Occident. Leur capacité prédictive reste incertaine en Asie et au Moyen-Orient.',
    court: '« Comment préférez-vous procéder ? »',
    preuve: 'D',
    sources: ['brett-2021', 'adair-brett-2005'],
  },
  {
    id: 'relation',
    texte:
      'Avec un partenaire nouveau, construire la relation avant l’offre. Une étude observe des négociateurs indiens et américains. La méfiance envers l’autre y accompagne de moins bons résultats. Le conseil lui-même n’a pas été testé.',
    court: 'La relation avant l’offre.',
    preuve: 'D',
    sources: ['gunia-2011', 'aslani-2016'],
  },
  {
    id: 'sortie',
    texte:
      'Permettre à l’autre de refuser en privé sans perdre la face. Le souci de préserver la face influence la gestion des conflits. Il explique peu les différences observées.',
    court: 'Une sortie honorable.',
    preuve: 'C',
    sources: ['oetzel-2003'],
  },
  {
    id: 'interprete',
    texte:
      'Avec un patient qui parle une autre langue : un interprète professionnel. Les interprètes improvisés, sans formation, font plus d’erreurs.',
    court: 'Un interprète professionnel.',
    preuve: 'B',
    sources: ['karliner-2007', 'flores-2005'],
  },
];

const parId = Object.fromEntries(gestes.map((g) => [g.id, g]));

/** Puce de diapositive tirée du geste : rien n'est écrit deux fois. */
const puce = (id: string) => `${parId[id].court} Preuve ${parId[id].preuve}.`;

const diapos: Diapo[] = [
  {
    id: 'titre',
    gabarit: 'titre',
    titre: 'Entre cultures',
    puces: ['Négocier, diriger, soigner, avec une autre culture.'],
    notes:
      'Les grands cadres culturels décrivent des moyennes de pays. Ils aident à poser des questions. Ils ne disent pas qui est la personne en face.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Une hypothèse, jamais une étiquette',
    puces: ['Les valeurs culturelles disent peu de ce qu’une personne fait.', 'Supposer, vérifier, ajuster.'],
    etapes: 2,
    notes:
      'Une méta-analyse de 598 études mesure les valeurs culturelles de chaque personne. Ces valeurs prédisent peu ses actes. Elles prédisent un peu mieux ses attitudes et ses émotions. Une autre méta-analyse étudie les modèles de stratégie. Ils prédisent les gains communs en Occident. Ces prédictions ne se vérifient pas en Asie orientale ou méridionale. Elles ne se vérifient pas non plus au Moyen-Orient. Elle n’a aucun échantillon africain.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Cinq gestes',
    puces: [puce('hypothese'), puce('demander'), puce('relation'), puce('sortie'), puce('interprete')],
    etapes: 5,
    notes:
      'Premier geste : supposer, vérifier, ajuster. Deuxième : demander comment l’autre préfère procéder. Troisième : la relation avant l’offre, avec un partenaire nouveau. Quatrième : une sortie honorable. Cinquième, en soin : un interprète professionnel. Le premier repose sur des méta-analyses, le dernier sur deux revues systématiques. Les 2 suivants reposent sur des études isolées ou des avis.',
  },
  {
    id: 'moyennes',
    gabarit: 'schema',
    titre: 'Les moyennes diffèrent, les personnes se recoupent',
    media: { type: 'illustration', ref: 'moyennes-personnes' },
    notes:
      'Schéma, sans mesure. Deux groupes diffèrent en moyenne sur une valeur. Par exemple, leurs membres parlent plus ou moins directement. Les courbes se chevauchent largement. Des personnes de groupes différents se ressemblent souvent. Une personne du groupe A peut parler plus directement. La personne du groupe B peut être moins directe.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Le refus devant l’équipe',
    puces: [
      'Un non du directeur, devant toute son équipe.',
      'Insister en public : la porte se ferme.',
      '« Je vous propose d’en reparler demain, tous les deux. »',
      'En privé, le vrai frein : la formation de l’équipe.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Sam présente son offre à une clinique, à l’étranger. Le directeur dit non, devant toute son équipe. Première version : Sam insiste, chiffres à l’appui. Le directeur se ferme, et la clinique ne répond plus. Cette fois, Sam accepte le refus en public. Sam propose une discussion privée le lendemain. Le directeur explique alors son vrai frein : la formation de son équipe. Sam ajoute deux jours de formation. La clinique signe un mois plus tard.',
  },
  {
    id: 'video-refus',
    gabarit: 'video',
    titre: 'Une sortie honorable, pas à pas',
    media: { type: 'video', ref: 'refus-public' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. D’abord, Sam insiste devant l’équipe, et la clinique ne répond plus. Puis quatre étapes. Accepter le non devant l’équipe. Proposer d’en reparler en privé. Chercher le vrai frein. Répondre au vrai frein. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Supposer, vérifier, ajuster.',
      'Une question ouverte après un silence.',
      'Un interprète professionnel.',
      '« Les gens de ce pays sont tous… »',
      'Prendre un silence pour un oui.',
      'Faire traduire par un enfant.',
    ],
    notes:
      'À faire : supposer, vérifier, ajuster. Après un silence, poser une question ouverte. En soin, un interprète professionnel. À éviter : les généralités sur un pays. Prendre un silence pour un oui, ou pour un non. Faire traduire un enfant.',
  },
];

export const ficheInterculturel: Fiche = {
  id: 'entre-cultures',
  titre: 'Entre cultures',
  court: 'Entre cultures',
  volet: 'pratique',
  phase: 'contextes',
  essentiel: {
    idee: ['Un cadre culturel décrit une tendance moyenne. Il ne suffit pas pour décrire une personne.', 'Supposer, vérifier, ajuster.'],
    gestes,
  },
  illustration: {
    id: 'moyennes-personnes',
    src: 'art/moyennes-personnes.svg',
    alt: 'Deux courbes en cloche illustrent la franchise sans donner de mesures. La courbe bleu clair représente le groupe A. Chaque rond représente une personne. La courbe orange clair représente le groupe B. Chaque carré représente une personne. Les moyennes diffèrent, mais les courbes se chevauchent largement. Les ronds et les carrés se mélangent. Dans 598 études, les valeurs culturelles prédisent peu les comportements individuels. Les modèles de stratégie prédisent les gains communs en Occident. Ces prédictions ne se vérifient pas en Asie orientale ou méridionale. Elles ne se vérifient pas non plus au Moyen-Orient. Cette méta-analyse n’a aucun échantillon africain.',
    legende: 'Schéma, sans mesure. Taras et coll., 2010. Brett et coll., 2021.',
    conclusion: 'Les moyennes peuvent différer entre groupes. Deux personnes de groupes différents peuvent pourtant se ressembler.',
  },
  video: {
    id: 'refus-public',
    src: 'videos/refus-public.mp4',
    poster: 'videos/refus-public.jpg',
    portrait: { src: 'videos/refus-public-portrait.mp4', poster: 'videos/refus-public-portrait.jpg' },
    title: 'Le refus devant l’équipe : une sortie honorable',
    // Repères recalés sur tools/art/videos/refus_public.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : insister devant l’équipe',
        lines: [
          'Sam présente son offre à une clinique, à l’étranger. Le directeur : « Non. Ce logiciel ne convient pas à ma clinique. »',
          'Sam insiste devant toute l’équipe. « Les chiffres montrent 2 heures gagnées par jour ! »',
          'Le directeur se ferme. La clinique ne répond plus.',
        ],
      },
      {
        t: 30.7,
        label: 'Accepter',
        title: 'Étape 1 : accepter le non devant l’équipe',
        lines: ['Le même non, devant l’équipe.', 'Sam : « Je comprends. » Il ne discute pas devant les autres.'],
      },
      {
        t: 45,
        label: 'En privé',
        title: 'Étape 2 : proposer d’en reparler en privé',
        lines: [
          'Sam : « Je vous propose d’en reparler demain, tous les deux. » Le directeur : « D’accord, demain. »',
          'Le directeur garde sa place devant son équipe.',
        ],
      },
      {
        t: 63.2,
        label: 'Le frein',
        title: 'Étape 3 : chercher le vrai frein',
        lines: [
          'Le lendemain, en privé, Sam : « Qu’est-ce qui vous retient ? »',
          'Le directeur : « Mon équipe n’est pas formée à ce logiciel. » Le vrai frein n’est pas le prix.',
        ],
      },
      {
        t: 80,
        label: 'Répondre',
        title: 'Étape 4 : répondre au vrai frein',
        lines: ['Sam : « J’ajoute deux jours de formation pour votre équipe. »', 'Le directeur : « Alors, c’est possible. »'],
      },
      {
        t: 94.9,
        label: 'Après',
        title: 'Après : la clinique signe',
        lines: ['Un mois plus tard, le directeur : « Voici le contrat signé. »', 'Il a gardé sa place devant son équipe.'],
      },
    ],
  },
  essai: {
    quand: 'Avant de travailler avec une personne d’une autre culture.',
    etapes: [
      'Noter une hypothèse sur sa façon de faire.',
      'Demander : « Comment préférez-vous procéder ? »',
      'Ajuster selon sa réponse, pas selon l’hypothèse.',
    ],
    bilan: 'Votre hypothèse était-elle juste pour cette personne ?',
  },
  lecture: [
    {
      id: 'cadres',
      titre: 'Les cadres culturels, et leurs limites',
      resume: 'Des moyennes, qui ne disent pas qui est en face.',
      lines: [
        'Des chercheurs classent les pays selon certaines valeurs. Ils examinent notamment la hiérarchie et la place du groupe.',
        'Une [[meta-analyse]] de 598 études mesure ces valeurs chez chaque personne.',
        'Le lien entre ses valeurs et ses actes est faible.',
        'Le lien apparaît légèrement plus net avec ses attitudes et ses émotions.',
        'Une autre méta-analyse nuance des idées reçues.',
        'Dans certaines comparaisons, les Américains d’origine européenne semblent plus individualistes.',
        'Cette tendance ne se retrouve pas face aux Afro-Américains et aux Latinos.',
        'Leur attachement au groupe égale ou dépasse celui des Japonais et Coréens.',
        'Parmi les groupes asiatiques étudiés, seuls les Chinois montrent de grands écarts.',
        'En pratique : un cadre sert à poser une question. « La hiérarchie compte-t-elle beaucoup pour vous ? »',
      ],
      sources: ['taras-2010', 'oyserman-2002'],
    },
    {
      id: 'negocier',
      titre: 'Négocier entre cultures',
      resume: 'Des modèles vérifiés en Occident, pas ailleurs.',
      lines: [
        'Une méta-analyse réunit 76 échantillons et près de 3 900 négociations.',
        'Les modèles de stratégie prédisent les gains communs en Occident.',
        'Pas en Asie de l’Est, du Sud, ni au Moyen-Orient. Aucun échantillon ne vient d’Afrique.',
        'Ces modèles ne sont donc pas vérifiés partout.',
        'Une étude analyse 236 duos. Le rythme des échanges varie selon la manière de communiquer.',
        'Des [[simulation|simulations]] comparent les États-Unis, la Chine et le Qatar. Une nouvelle relation commence parfois par des stratégies plus dures.',
        'Une autre étude compare des négociateurs indiens et américains. La méfiance envers la personne va avec des résultats plus faibles.',
      ],
      sources: ['brett-2021', 'adair-brett-2005', 'aslani-2016', 'gunia-2011'],
    },
    {
      id: 'face',
      titre: 'La face, et la sortie honorable',
      resume: 'Préserver sa place et celle de l’autre.',
      vitesse: 'complet',
      lines: [
        'Une étude interroge 768 personnes dans 4 pays. Ces pays sont la Chine, l’Allemagne, le Japon et les États-Unis.',
        'En cas de conflit, chacun peut vouloir préserver sa propre image. L’image de l’autre compte aussi.',
        'Il n’en explique qu’une petite partie.',
        'En pratique : refuser en privé. Laisser à l’autre une formule pour reculer sans perdre sa place.',
        '« Je vous propose d’en reparler demain, tous les deux. »',
      ],
      sources: ['oetzel-2003'],
    },
    {
      id: 'interprete',
      titre: 'Avec un interprète',
      resume: 'Un interprète formé change la qualité des soins.',
      lines: [
        'Deux [[revue-systematique|revues systématiques]] concordent. Elles réunissent des études d’observation.',
        'Avec un interprète professionnel, les soins sont meilleurs qu’avec un interprète improvisé.',
        'Ils se rapprochent de ceux des patients sans barrière de langue.',
        'Les interprètes improvisés, sans formation, font plus d’erreurs.',
        'En santé mentale, ces erreurs peuvent avoir des conséquences sérieuses.',
        'En pratique, d’après des praticiens : parler au patient, pas à l’interprète. Des phrases courtes. Faire redire.',
        'Ne pas faire traduire un enfant : ces revues ne le mesurent pas. C’est un principe de soin.',
        'Ces études sont surtout américaines.',
      ],
      sources: ['karliner-2007', 'flores-2005'],
    },
    {
      id: 'cycle',
      titre: 'Les gestes du cycle, entre cultures',
      resume: 'Les mêmes gestes, vérifiés plus souvent.',
      lines: [
        'Écouter et vérifier : voir la fiche « Écouter et vérifier ».',
        'Comment envisager le point de vue de l’autre ? La fiche « Empathie et affirmation de soi » propose des pistes.',
        'Faire redire l’accord : voir la fiche « Un engagement clair ».',
        'Avec un patient : voir la fiche « Avec les patients ».',
      ],
      sources: [],
    },
  ],
  exemples: [
    {
      id: 'langue',
      contexte: 'patients',
      titre: 'Le fils qui traduit',
      situation: [
        'Une patiente ne parle pas français.',
        'Son fils de 12 ans l’accompagne et propose de traduire.',
      ],
      maladroit: {
        lines: ['Le psychiatre accepte. Il parle au fils.'],
        suite: ['Le fils ne traduit pas les propos de sa mère. Elle parlait de ses insomnies et de ses peurs.', 'Le traitement ne répond pas au problème.'],
      },
      reussi: {
        lines: [
          'Le psychiatre appelle un service d’interprètes professionnels, au téléphone.',
          'Il regarde la patiente, et parle par phrases courtes.',
          'À la fin, il lui demande de redire ce qui est décidé.',
        ],
        suite: ['La patiente parle de ses nuits et de ses peurs.', 'Le fils attend dans la salle voisine.'],
      },
      debrief: [
        'Un enfant ne peut pas tout traduire, ni tout entendre.',
        'L’interprète formé a laissé la patiente parler pour elle-même.',
        'Faire redire a vérifié la compréhension.',
      ],
    },
    {
      id: 'refus-public',
      contexte: 'startup',
      titre: 'Le refus devant l’équipe',
      situation: [
        'Sam présente son offre à une clinique à l’étranger.',
        'Le directeur dit non, devant toute son équipe.',
      ],
      maladroit: {
        lines: ['Sam insiste, chiffres à l’appui, devant l’équipe.'],
        suite: ['Le directeur se ferme.', 'La clinique ne répond plus.'],
      },
      reussi: {
        lines: [
          'Sam : « Je comprends. Je vous propose d’en reparler demain, tous les deux. »',
          'Le lendemain, en privé, le directeur explique son hésitation. La formation de son équipe le préoccupe.',
        ],
        suite: ['Sam ajoute deux jours de formation.', 'La clinique signe un mois plus tard.'],
      },
      debrief: [
        'Insister en public mettait en jeu la place du directeur.',
        'La sortie honorable a laissé la discussion ouverte.',
        'Le vrai frein n’était pas le prix.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Avec un interlocuteur d’une autre culture',
        faire: ['Supposer, vérifier, ajuster.', '« Comment préférez-vous procéder ? »'],
        eviter: ['« Les gens de ce pays sont tous… »', 'Un score de pays appliqué à une personne.'],
      },
      {
        situation: 'Après un silence ou un « ce sera difficile »',
        faire: ['Une question de contrôle, précise.'],
        eviter: ['Prendre un silence pour un oui, ou pour un non.'],
      },
      {
        situation: 'En soin',
        faire: ['Un interprète professionnel.', 'Demander quel recours la famille a déjà consulté, sans jugement.'],
        eviter: ['Faire traduire un enfant ou un proche.'],
      },
    ],
  },
  diapos,
};
