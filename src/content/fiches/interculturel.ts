import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 22, contextes : entre cultures, avec un encadré sur Madagascar.
 *
 * Résumés PubMed lus le 18 décembre 2026 : Oyserman et coll. (2002) ; Karliner et coll. (2007) ; Flores (2005).
 * Lus pendant la recherche (recherche/04) : Taras et coll. (2010), Brett et coll. (2021), Adair et Brett (2005),
 * Aslani et coll. (2016), Gunia et coll. (2011), Oetzel et Ting-Toomey (2003), Kneitz (2022), Graeber (2023),
 * Bakohariliva et coll. (2018).
 * Aucun score de pays, aucun « les Malgaches sont... ». L'encadré Madagascar dit aussi ce qui n'est pas connu.
 * Une fiche de contexte renvoie aux gestes du cycle sans les réexpliquer.
 */

const gestes: Geste[] = [
  {
    id: 'hypothese',
    texte:
      'Traiter un cadre culturel comme une hypothèse : je suppose, je vérifie par une question, j’ajuste. La culture d’un pays prédit faiblement ce que fait une personne. Elle prédit un peu mieux ses attitudes et ses émotions.',
    court: 'Supposer, vérifier, ajuster.',
    preuve: 'A',
    sources: ['taras-2010', 'oyserman-2002'],
  },
  {
    id: 'demander',
    texte:
      'Demander comment l’autre préfère avancer : « Comment préférez-vous procéder ? » Les modèles de stratégie vérifiés en Occident ne prédisent pas les résultats en Asie ni au Moyen-Orient.',
    court: '« Comment préférez-vous procéder ? »',
    preuve: 'D',
    sources: ['brett-2021', 'adair-brett-2005'],
  },
  {
    id: 'relation',
    texte:
      'Avec un partenaire nouveau, construire la relation avant l’offre. Chez des négociateurs indiens et américains, la méfiance envers la personne va avec de moins bons résultats. Le conseil lui-même n’a pas été testé.',
    court: 'La relation avant l’offre.',
    preuve: 'D',
    sources: ['gunia-2011', 'aslani-2016'],
  },
  {
    id: 'sortie',
    texte:
      'Laisser à l’autre une sortie honorable : un refus en privé, une formule qui préserve sa place. Le souci de la face explique une grande part du style de conflit.',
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
    puces: ['Avec un encadré sur Madagascar.'],
    notes:
      'Les grands cadres culturels décrivent des moyennes de pays. Ils aident à poser des questions. Ils ne disent pas qui est la personne en face.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Une hypothèse, jamais une étiquette',
    puces: ['La culture d’un pays prédit faiblement une personne.', 'Supposer, vérifier, ajuster.'],
    etapes: 2,
    notes:
      'Une méta-analyse de 598 études trouve que les valeurs culturelles d’un pays prédisent faiblement ce que fait une personne, un peu mieux ses attitudes et ses émotions. Une autre méta-analyse trouve que les modèles de stratégie prédisent les gains communs en Occident, pas en Asie de l’Est, du Sud, ni au Moyen-Orient. Elle n’a aucun échantillon africain.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Cinq gestes',
    puces: [puce('hypothese'), puce('demander'), puce('relation'), puce('sortie'), puce('interprete')],
    etapes: 5,
    notes:
      'Premier geste : supposer, vérifier, ajuster. Deuxième : demander comment l’autre préfère procéder. Troisième : la relation avant l’offre, avec un partenaire nouveau. Quatrième : une sortie honorable. Cinquième, en soin : un interprète professionnel. Le premier repose sur des méta-analyses, le dernier sur deux revues systématiques. Le troisième et le quatrième s’appuient sur des études isolées, ou sur des avis.',
  },
  {
    id: 'moyennes',
    gabarit: 'schema',
    titre: 'Les moyennes diffèrent, les personnes se recoupent',
    media: { type: 'illustration', ref: 'moyennes-personnes' },
    notes:
      'Schéma, sans mesure. Deux groupes ont des moyennes différentes sur une valeur, par exemple dire les choses directement. Mais les courbes se chevauchent largement : beaucoup de personnes des deux groupes se ressemblent. Une personne du groupe A peut être plus directe qu’une personne du groupe B.',
  },
  {
    id: 'madagascar',
    gabarit: 'liste',
    titre: 'Encadré : Madagascar',
    puces: [
      'Fihavanana : lien, solidarité, règlement des conflits. Construit, pas figé.',
      'Chez les Merina : une autorité des aînés surtout faite d’interdits.',
      '217 patients à Antananarivo : 40 sur 100, recours religieux d’abord.',
      'Aucune étude expérimentale trouvée sur la négociation.',
    ],
    etapes: 4,
    notes:
      'Ces repères viennent d’études d’anthropologues, en partie chez les Merina, et d’une étude rétrospective de 217 patients hospitalisés pour une psychose à Antananarivo, dans un seul centre. L’île compte de nombreux groupes. Aucune étude expérimentale n’a été trouvée sur la négociation à Madagascar, ni sur la façon de dire non. Ce sont des hypothèses à vérifier avec chaque personne.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Un partenariat Lyon, Antananarivo',
    puces: [
      'Un courriel détaillé, une date limite. Puis le silence.',
      'Le silence est pris pour un accord.',
      '« Comment préférez-vous procéder ? »',
      '« Ce sera difficile en juin. » « Qu’est-ce qui rendrait juin difficile ? »',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Kim propose une étude commune à un service d’Antananarivo. Première version : un courriel détaillé avec une date limite, puis le silence, pris pour un accord. Seconde version : un premier appel pour se connaître, et la question « comment préférez-vous procéder ? ». Quand le docteur Rabe dit « ce sera difficile en juin », Kim pose une question ouverte. Elle apprend un vrai problème de date. Ce n’était pas un refus.',
  },
  {
    id: 'video-partenariat',
    gabarit: 'video',
    titre: 'Un silence n’est pas un accord, pas à pas',
    media: { type: 'video', ref: 'partenariat' },
    notes:
      'La vidéo dure une minute, sans son. D’abord, Kim prend un silence pour un accord, et annonce le projet. Puis quatre étapes. Un appel pour se connaître. Demander comment l’autre préfère avancer. Une question ouverte sur « difficile ». Ajuster la date. Cas fictif.',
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
  titre: 'Entre cultures, avec un encadré sur Madagascar',
  court: 'Entre cultures',
  volet: 'pratique',
  phase: 'contextes',
  essentiel: {
    idee: ['Un cadre culturel est une hypothèse sur une moyenne, jamais une étiquette sur une personne.', 'Supposer, vérifier, ajuster.'],
    gestes,
  },
  illustration: {
    id: 'moyennes-personnes',
    src: 'art/moyennes-personnes.svg',
    alt: 'Schéma sans mesure : deux courbes en cloche sur une valeur comme dire les choses directement. Une courbe bleu clair pour le groupe A, dont les personnes sont des ronds. Une courbe orangé clair pour le groupe B, dont les personnes sont des carrés. Les moyennes sont différentes, mais les courbes se chevauchent largement, et les ronds et les carrés se mélangent. En bas : dans 598 études, la culture d’un pays prédit faiblement ce que fait une personne. Les modèles de stratégie prédisent les gains communs en Occident, pas en Asie de l’Est, du Sud, ni au Moyen-Orient. Cette méta-analyse n’a aucun échantillon africain.',
    legende: 'Schéma, sans mesure. Taras et coll., 2010. Brett et coll., 2021.',
    conclusion: 'Deux groupes peuvent différer en moyenne, et deux personnes se ressembler d’un groupe à l’autre.',
  },
  video: {
    id: 'partenariat',
    src: 'videos/partenariat.mp4',
    poster: 'videos/partenariat.jpg',
    portrait: { src: 'videos/partenariat-portrait.mp4', poster: 'videos/partenariat-portrait.jpg' },
    title: 'Un partenariat Lyon, Antananarivo : un silence n’est pas un accord',
    // Repères recalés sur tools/art/videos/partenariat.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 3.5,
        label: 'Avant',
        title: 'Avant : un courriel, puis le silence',
        lines: [
          'Kim, chercheuse à Lyon, envoie au Dr Rabe un projet de trois pages, avec une date limite : le 15 juin.',
          'Pas de réponse. Le Dr Rabe attend la réunion de son équipe. Kim prend le silence pour un accord.',
          'Elle annonce le projet, sans l’accord du Dr Rabe. Il se demande : « Décidé sans mon équipe ? »',
        ],
      },
      {
        t: 13.5,
        label: 'L’appel',
        title: 'Étape 1 : un appel, d’abord, pour se connaître',
        lines: [
          'Kim : « Bonjour. Je voulais d’abord vous présenter mon service. »',
          'Le Dr Rabe : « Avec plaisir. Et parlez-moi de vos patients. »',
        ],
      },
      {
        t: 22,
        label: 'Procéder',
        title: 'Étape 2 : demander comment l’autre préfère avancer',
        lines: [
          'Kim : « Comment préférez-vous procéder ? »',
          'Le Dr Rabe : « J’en parle d’abord à mon équipe, à la réunion du mois. »',
        ],
      },
      {
        t: 30.5,
        label: 'Question',
        title: 'Étape 3 : une question ouverte sur « difficile »',
        lines: [
          'Après la réunion, le Dr Rabe : « Ce sera difficile en juin. » Un refus poli, ou un vrai problème ?',
          'Kim : « Qu’est-ce qui rendrait juin difficile ? »',
        ],
      },
      {
        t: 39,
        label: 'Ajuster',
        title: 'Étape 4 : ajuster la date',
        lines: [
          'Le Dr Rabe : « En juin, la moitié de l’équipe part en formation. Septembre irait mieux. »',
          'Kim : « Alors septembre. Merci de me l’avoir dit. » C’était un vrai problème de date.',
        ],
      },
      {
        t: 47.5,
        label: 'Après',
        title: 'Après : l’étude commence en septembre',
        lines: ['Le Dr Rabe : « Mon équipe est prête pour septembre. »', 'Les deux équipes signent ensemble.'],
      },
    ],
  },
  lecture: [
    {
      id: 'cadres',
      titre: 'Les cadres culturels, et leurs limites',
      resume: 'Des moyennes de pays, qui prédisent mal une personne.',
      lines: [
        'Des chercheurs classent les pays selon des valeurs, par exemple la hiérarchie ou la place du groupe.',
        'Une [[meta-analyse]] de 598 études trouve un lien faible entre ces valeurs et ce que fait une personne.',
        'Le lien est un peu plus net avec ses attitudes et ses émotions.',
        'Une autre méta-analyse corrige des idées reçues.',
        'Les Américains d’origine européenne ne sont pas plus individualistes que les Afro-Américains ou les Latinos.',
        'Ils ne sont pas moins attachés au groupe que les Japonais ou les Coréens.',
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
        'Une étude a filmé 236 duos : le rythme des échanges change selon la façon de communiquer.',
        'Les duos mixtes ont plus de mal à créer des gains communs.',
        'Dans des [[simulation|simulations]] aux États-Unis, en Chine et au Qatar, une relation nouvelle commence parfois par des stratégies plus dures. Ce n’est pas une rupture.',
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
        'Une étude a interrogé 768 étudiants, en Chine, en Allemagne, au Japon et aux États-Unis.',
        'Le souci de sa face, et de celle de l’autre, explique une grande part du style de conflit.',
        'En pratique : refuser en privé. Laisser à l’autre une formule pour reculer sans perdre sa place.',
        '« Je vous propose d’en reparler demain, tous les deux. »',
      ],
      sources: ['oetzel-2003'],
    },
    {
      id: 'interprete',
      titre: 'Avec un interprète',
      resume: 'Un professionnel, plutôt qu’un proche.',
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
      id: 'madagascar',
      titre: 'Encadré : Madagascar',
      resume: 'Ce qui est décrit, et ce qui n’est pas connu.',
      lines: [
        '**Ce que décrivent les anthropologues**',
        'Le [[fihavanana]] : une valeur de lien et de solidarité. Elle sert aussi à régler les conflits et à garder la paix.',
        'Sa forme actuelle a été construite aux XIXe et XXe siècles. Ce n’est pas une tradition figée.',
        'Chez les Merina, l’autorité des aînés et des ancêtres dit surtout ce qu’il ne faut pas faire.',
        '**En soin**',
        'À Antananarivo, une étude a revu les dossiers de 217 patients hospitalisés pour une [[psychose]].',
        'Le premier recours était religieux pour 40 sur 100. Il était psychiatrique pour environ un tiers.',
        'L’amélioration était plus lente quand le recours religieux ou traditionnel venait en premier.',
        'Ce lien ne prouve pas une cause : la gravité de la maladie peut jouer.',
        'C’est une étude rétrospective, dans un seul centre.',
        '**Ce qui n’est pas connu**',
        'Aucune étude expérimentale n’a été trouvée sur la négociation à Madagascar.',
        'Rien de solide non plus sur la façon de dire non, le silence ou le désaccord au travail.',
        'L’île compte de nombreux groupes. Ces repères sont des hypothèses à vérifier avec chaque personne.',
      ],
      sources: ['kneitz-2022', 'graeber-2023', 'bakohariliva-2018'],
    },
    {
      id: 'cycle',
      titre: 'Les gestes du cycle, entre cultures',
      resume: 'Les mêmes gestes, vérifiés plus souvent.',
      lines: [
        'Écouter et vérifier : voir la fiche « Écouter et vérifier ».',
        'Prendre le point de vue de l’autre : voir la fiche « Empathie et affirmation de soi ».',
        'Faire redire l’accord : voir la fiche « Un engagement clair ».',
        'Avec un patient : voir la fiche « Avec les patients ».',
      ],
      sources: [],
    },
  ],
  exemples: [
    {
      id: 'partenariat',
      contexte: 'interculturel',
      titre: 'Un partenariat Lyon, Antananarivo',
      situation: [
        'Kim, chercheuse à Lyon, propose une étude commune à un service d’Antananarivo.',
        'Le docteur Rabe dirige ce service.',
      ],
      maladroit: {
        lines: ['Kim envoie un courriel de trois pages, avec une date limite : le 15 juin.', 'Pas de réponse.'],
        suite: ['Kim prend le silence pour un accord, et annonce le projet.', 'Le service d’Antananarivo se sent mis devant le fait accompli.'],
      },
      reussi: {
        lines: [
          'Kim propose d’abord un appel, pour se présenter et parler des patients des deux services.',
          '« Comment préférez-vous procéder ? » Le docteur Rabe veut en parler avec son équipe, à la réunion du mois.',
          'Après la réunion : « Ce sera difficile en juin. »',
          'Kim : « Qu’est-ce qui rendrait juin difficile ? »',
          '« En juin, la moitié de l’équipe part en formation. Septembre irait mieux. »',
        ],
        suite: ['L’étude commence en septembre.', 'Les deux équipes signent ensemble.'],
      },
      debrief: [
        'Le silence n’était ni un oui ni un non : le docteur Rabe attendait la réunion de son équipe.',
        '« Ce sera difficile » pouvait être un refus poli, ou un vrai problème de date. C’était un problème de date.',
        'Une hypothèse culturelle aurait pu tromper Kim. La question ouverte a tranché.',
      ],
    },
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
        suite: ['Le fils ne traduit pas ce qui gêne sa mère : ses nuits sans sommeil, ses peurs.', 'Le traitement ne répond pas au problème.'],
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
          'Le lendemain, en privé, le directeur explique son vrai frein : la formation de son équipe.',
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
