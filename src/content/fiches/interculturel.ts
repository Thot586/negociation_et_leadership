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
      'Traiter un cadre culturel comme une hypothèse : je suppose, je vérifie par une question, j’ajuste. La culture d’un pays prédit faiblement ce que fait une personne.',
    court: 'Supposer, vérifier, ajuster.',
    preuve: 'A',
    sources: ['taras-2010', 'oyserman-2002'],
  },
  {
    id: 'demander',
    texte:
      'Demander comment l’autre préfère avancer : « Comment préférez-vous procéder ? » Les modèles de négociation occidentaux ne sont pas prouvés ailleurs.',
    court: '« Comment préférez-vous procéder ? »',
    preuve: 'D',
    sources: ['brett-2021', 'adair-brett-2005'],
  },
  {
    id: 'relation',
    texte:
      'Avec un partenaire nouveau, construire la relation avant l’offre. Dans plusieurs pays, la méfiance envers la personne va avec de moins bons accords.',
    court: 'La relation avant l’offre.',
    preuve: 'C',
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
      'Avec un patient qui parle une autre langue : un interprète professionnel. Jamais un enfant, ni un proche. Les interprètes improvisés font plus d’erreurs.',
    court: 'Un interprète professionnel, jamais un enfant.',
    preuve: 'A',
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
      'Une méta-analyse de 598 études trouve que les valeurs culturelles d’un pays prédisent faiblement ce que fait une personne. Et les modèles de négociation occidentaux prédisent les gains communs en Occident, pas en Asie, ni au Moyen-Orient. Aucune de ces études ne porte sur l’Afrique.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Cinq gestes',
    puces: [puce('hypothese'), puce('demander'), puce('relation'), puce('sortie'), puce('interprete')],
    etapes: 5,
    notes:
      'Premier geste : supposer, vérifier, ajuster. Deuxième : demander comment l’autre préfère procéder. Troisième : la relation avant l’offre, avec un partenaire nouveau. Quatrième : une sortie honorable. Cinquième, en soin : un interprète professionnel, jamais un enfant ni un proche. Seuls le premier et le dernier reposent sur des méta-analyses.',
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
      'Fihavanana : lien et solidarité, aussi pour régler les conflits.',
      'Aînés : une autorité qui dit surtout ce qu’il ne faut pas faire.',
      'Soin : 40 sur 100 commencent par un recours religieux.',
      'Aucune étude sur la négociation à Madagascar.',
    ],
    etapes: 4,
    notes:
      'Ces repères viennent d’études d’anthropologues, surtout chez les Merina des Hautes Terres, et d’une étude rétrospective de 217 patients à Antananarivo. L’île compte de nombreux groupes. Aucune étude expérimentale ne porte sur la négociation à Madagascar, ni sur la façon de dire non. Ce sont des hypothèses à vérifier avec chaque personne.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Un partenariat Lyon, Antananarivo',
    puces: [
      'Un courriel détaillé, une date limite. Puis le silence.',
      'Le silence est pris pour un accord.',
      '« Comment préférez-vous procéder ? »',
      '« Ce sera difficile en juin. » « Septembre, alors ? »',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Kim propose une étude commune à un service d’Antananarivo. Première version : un courriel détaillé avec une date limite, puis le silence, pris pour un accord. Seconde version : un premier appel pour se connaître, la question « comment préférez-vous procéder ? », puis une question de contrôle quand le docteur Rabe dit « ce sera difficile en juin ».',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Supposer, vérifier, ajuster.',
      'Une question de contrôle après un silence.',
      'Un interprète professionnel.',
      '« Les gens de ce pays sont tous… »',
      'Prendre un silence pour un oui.',
      'Faire traduire par un enfant.',
    ],
    notes:
      'À faire : supposer, vérifier, ajuster. Après un silence, poser une question de contrôle. En soin, un interprète professionnel. À éviter : les généralités sur un pays. Prendre un silence pour un oui, ou pour un non. Faire traduire un enfant.',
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
    alt: 'Schéma sans mesure : deux courbes en cloche, une bleue pour le groupe A, une rose pour le groupe B, sur une valeur comme dire les choses directement. Les moyennes des deux groupes sont différentes, mais les courbes se chevauchent largement, et les ronds qui représentent des personnes des deux groupes se mélangent. En bas : dans 598 études, la culture d’un pays prédit faiblement ce que fait une personne. Les modèles de négociation occidentaux ne sont pas prouvés en Asie ni au Moyen-Orient, et aucune de ces études ne porte sur l’Afrique.',
    legende: 'Schéma, sans mesure. Taras et coll., 2010. Brett et coll., 2021.',
    conclusion: 'Deux groupes peuvent différer en moyenne, et deux personnes se ressembler d’un groupe à l’autre.',
  },
  lecture: [
    {
      id: 'cadres',
      titre: 'Les cadres culturels, et leurs limites',
      resume: 'Des moyennes de pays, qui prédisent mal une personne.',
      lines: [
        'Des chercheurs classent les pays selon des valeurs : la hiérarchie, le groupe, le non-dit.',
        'Une [[meta-analyse]] de 598 études trouve un lien faible entre ces valeurs et ce que fait une personne.',
        'Une autre méta-analyse corrige des idées reçues.',
        'Les Américains d’origine européenne ne sont pas plus individualistes que les Afro-Américains ou les Latinos.',
        'Ils ne sont pas moins attachés au groupe que les Japonais ou les Coréens.',
        'En pratique : un cadre sert à poser une question. « La hiérarchie compte-t-elle beaucoup pour vous ? »',
      ],
      sources: ['taras-2010', 'oyserman-2002'],
    },
    {
      id: 'negocier',
      titre: 'Négocier entre cultures',
      resume: 'Des techniques prouvées en Occident, pas ailleurs.',
      lines: [
        'Une méta-analyse réunit 76 échantillons et près de 3 900 négociations.',
        'Les modèles de stratégie prédisent les gains communs en Occident.',
        'Pas en Asie de l’Est, du Sud, ni au Moyen-Orient. Aucun échantillon ne vient d’Afrique.',
        'Ces techniques ne sont donc pas prouvées partout.',
        'Une étude a filmé 236 duos : le rythme des échanges change d’une culture à l’autre.',
        'Les duos mixtes ont plus de mal à créer des gains communs.',
        'Avec une relation nouvelle, certains négociateurs commencent dur. Ce n’est pas une rupture.',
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
      resume: 'Professionnel, jamais un enfant ni un proche.',
      lines: [
        'Deux revues systématiques concordent.',
        'Avec un interprète professionnel, les soins sont meilleurs qu’avec un interprète improvisé.',
        'Ils se rapprochent de ceux des patients sans barrière de langue.',
        'Les interprètes improvisés, un proche ou un collègue, font plus d’erreurs.',
        'En santé mentale, ces erreurs peuvent avoir des conséquences sérieuses.',
        'En pratique : parler au patient, pas à l’interprète. Des phrases courtes. Faire redire.',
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
        'Chez les Merina des Hautes Terres, l’autorité des aînés et des ancêtres dit surtout ce qu’il ne faut pas faire.',
        '**En soin**',
        'À Antananarivo, une étude a revu les dossiers de 217 patients hospitalisés pour une psychose.',
        'Le premier recours était religieux pour 40 sur 100. Il était psychiatrique pour environ 32 sur 100.',
        'L’amélioration était plus lente quand le recours religieux ou traditionnel venait en premier.',
        'C’est une étude rétrospective, dans un seul centre.',
        '**Ce qui n’est pas connu**',
        'Aucune étude expérimentale ne porte sur la négociation à Madagascar.',
        'Rien de solide sur la façon de dire non, le silence ou le désaccord au travail.',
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
          '« Comment préférez-vous procéder ? » Le docteur Rabe veut en parler avec son équipe.',
          'Deux semaines plus tard : « Ce sera difficile en juin. »',
          'Kim : « Juin ne convient pas. Septembre serait-il possible ? » « Oui, septembre. »',
        ],
        suite: ['L’étude commence en septembre.', 'Les deux équipes signent ensemble.'],
      },
      debrief: [
        'Le silence n’était ni un oui ni un non : il demandait du temps.',
        '« Ce sera difficile » pouvait être un refus poli. La question de contrôle l’a vérifié.',
        'Ces façons de faire étaient des hypothèses. Les questions les ont vérifiées.',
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
